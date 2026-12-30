"""Hand queued picture posts to Facebook, which publishes them at the exact time. Standard library only.

python3 posting/schedule_facebook.py          schedule, replace and cancel posts
python3 posting/schedule_facebook.py --check  only test the token; posts nothing (also when every page is off)
"""
import datetime as dt, hashlib, json, os, pathlib, re, sys, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
RECORD = ROOT / "posting/scheduled.json"
GRAPH = os.environ.get("GRAPH_URL", "https://graph.facebook.com/v25.0")
RAW = f"https://raw.githubusercontent.com/{os.environ.get('GITHUB_REPOSITORY', '')}/{os.environ.get('GITHUB_SHA', 'main')}"
PERTH = dt.timezone(dt.timedelta(hours=8))
SOONEST, LATEST = 15 * 60, 28 * 86400  # Facebook takes 10 minutes to 30 days ahead
problems = []


def graph(method, path, token, **params):
    data = urllib.parse.urlencode(params)
    url = f"{GRAPH}/{path}" + (f"?{data}" if method == "GET" and data else "")
    req = urllib.request.Request(url, data=data.encode() if method == "POST" else None, method=method,
                                 headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        try:
            msg = json.load(e)["error"]["message"]
        except Exception:
            msg = "no details"
        raise RuntimeError(f"Facebook said {e.code}: {msg}") from None


def page_token(page_id, token):
    me = graph("GET", "me", token, fields="id,name")
    if me["id"] == page_id:  # the secret already is this Page's own token
        return me["name"], token
    page = graph("GET", page_id, token, fields="name,access_token")
    if not page.get("access_token"):
        raise RuntimeError(f"The token has no access to page {page_id}")
    print(f"::add-mask::{page['access_token']}")
    return page["name"], page["access_token"]


def when(slot):
    return int(dt.datetime.strptime(slot, "%Y-%m-%d %H:%M").replace(tzinfo=PERTH).timestamp())


def load(name, page, now):
    posts = {}
    for p in json.loads((ROOT / name / "queue.json").read_text(encoding="utf-8"))["posts"]:
        if p["slot"] < page["start_from"] or when(p["slot"]) <= now:
            continue
        if not re.fullmatch(r"[a-z0-9-]+", p["folder"]) or not p["title"] or p["slot"] in posts:
            raise RuntimeError(f"Bad queue entry for {p['slot']}")
        files = [f"{name}/comics/{p['folder']}/{n}.png" for n in range(1, 5)]
        h = hashlib.sha256(p["title"].encode())
        for f in files:
            h.update((ROOT / f).read_bytes())
        posts[p["slot"]] = {"title": p["title"], "files": files, "print": h.hexdigest()[:16]}
    return posts


def run_page(name, page, token, record, now):
    pid = page["page_id"]
    label, tok = page_token(pid, token)
    posts, done = load(name, page, now), record.setdefault(name, {})
    waiting = graph("GET", f"{pid}/scheduled_posts", tok, fields="id,message,scheduled_publish_time", limit=100).get("data", [])
    ids = {w["id"] for w in waiting}

    # Cancel what was removed or changed. Only posts this script made itself, and only before they are out.
    for slot, old in list(done.items()):
        if when(slot) <= now or (slot in posts and posts[slot]["print"] == old["print"]):
            continue
        if when(slot) - now < SOONEST and slot in posts:
            problems.append(f"{label} {slot}: too late to replace, the earlier version stays")
            continue
        if old["id"] in ids:
            graph("DELETE", old["id"], tok)
            print(f"{label} {slot}: cancelled {old['title']}")
            waiting = [w for w in waiting if w["id"] != old["id"]]
        del done[slot]
        save(record)

    for slot, p in sorted(posts.items()):
        t = when(slot)
        if slot in done or t - now > LATEST:
            continue
        same = [w for w in waiting if int(w["scheduled_publish_time"]) == t]
        if same:  # an earlier run lost Facebook's answer
            if same[0].get("message") != p["title"]:
                problems.append(f"{label} {slot}: another post is already scheduled then")
                continue
            post_id = same[0]["id"]
        elif t - now < SOONEST:
            problems.append(f"{label} {slot}: too late to schedule {p['title']}")
            continue
        else:
            media = [graph("POST", f"{pid}/photos", tok, url=f"{RAW}/{f}", published="false", temporary="true")["id"]
                     for f in p["files"]]
            extra = {f"attached_media[{i}]": json.dumps({"media_fbid": m}) for i, m in enumerate(media)}
            post_id = graph("POST", f"{pid}/feed", tok, message=p["title"], published="false",
                            scheduled_publish_time=t, unpublished_content_type="SCHEDULED", **extra)["id"]
        done[slot] = {"id": post_id, "title": p["title"], "print": p["print"]}
        save(record)
        print(f"{label} {slot}: scheduled {p['title']}")

    for slot in [s for s in done if when(s) < now - 14 * 86400]:
        del done[slot]


def save(record):
    RECORD.write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    token = os.environ.get("FACEBOOK_TOKEN", "").strip()
    config = json.loads((ROOT / "posting/config.json").read_text())
    check = "--check" in sys.argv or (bool(token) and not any(v["enabled"] for v in config.values()))
    active = {k: v for k, v in config.items() if check or v["enabled"]}
    if not active:
        return print("Every page is switched off. Nothing to do.")
    if not token:
        sys.exit("::error::The secret FACEBOOK_TOKEN is missing.")
    if check:
        info = graph("GET", "debug_token", token, input_token=token)["data"]
        end = info.get("expires_at", 0)
        print("::notice::Token expires:", dt.datetime.fromtimestamp(end, PERTH).strftime("%Y-%m-%d") if end else "never")
        need = {"pages_manage_posts", "pages_read_engagement", "pages_show_list"} - set(info.get("scopes", []))
        if need:
            problems.append(f"Missing permissions: {', '.join(sorted(need))}")
    record = json.loads(RECORD.read_text(encoding="utf-8")) if RECORD.exists() else {}
    now = int(os.environ.get("NOW") or dt.datetime.now().timestamp())
    for name, page in active.items():
        try:
            if check:
                print("::notice::Page found:", page_token(page["page_id"], token)[0])
            else:
                run_page(name, page, token, record, now)
        except Exception as e:
            problems.append(f"{name}: {e}")
    if not check:
        save(record)
    for p in problems:
        print(f"::error::{p}")
    sys.exit(1 if problems else 0)


main()
