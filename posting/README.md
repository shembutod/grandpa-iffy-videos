# Posting from GitHub

`schedule_facebook.py` reads the queue of each page in `config.json`, uploads the pictures and asks Facebook to
publish the post at its exact time (Australia/Perth and Philippine time). Facebook does the publishing, so a slow GitHub timer does not matter.

- Runs when a queue or comic changes, and twice a day as a backup.
- `enabled: false` means the page is off. Slots before `start_from` are never touched.
- Removing or changing an entry in the queue cancels or replaces the scheduled post.
- `scheduled.json` lists what was handed to Facebook, so nothing is posted twice.
- The Facebook token is the repository secret `FACEBOOK_TOKEN`. It must never be written in a file.
