# Titles, thumbnails, descriptions and hashtags
Every Reel and every picture post gets these. Based on vidIQ's published advice (checked 30 Dec 2026): a title that says what it is about and makes people curious, the main word early, under 40 characters, a one or two sentence description, 3 to 5 fitting hashtags. vidIQ writes about YouTube, so for Facebook treat it as a good guide, not proof. If a vidIQ connector is available, check keywords with it first.

## Reel
- **Title:** under 40 characters with spaces, not counting one emoji. Use "Jesus" or the pain itself in the first words. Say the wound or the surprise, not the ending. One emoji at most at the end (vidIQ found that Shorts with an emoji in the title got more views). No hashtags, no "you won't believe", no "share or God will...".
- **Description:** sentence 1 repeats the topic in plain words and starts with the pain. Sentence 2 gives hope without giving away the last line. Then one easy question or invitation for comments. Then the verse.
- **Hashtags, exactly 5 at the end:** #Jesus #JesusBesideYou #Faith + one for the topic + #Viral. The user asked for #Viral. The topic one does the real work, so choose it with care. For a heavy story (grief, illness) use #Hope instead of #Viral.
- Heavy stories also get: "If this is you tonight, please talk to someone you trust."

## Thumbnail (every Reel)
The user's rules: **the words come from the catchy title, and the picture is a frame from the Reel where the person and Jesus are talking.**
- **Picture:** choose a line where both faces are on screen, usually shot 4 (`front`) or shot 3 (`side`), with a mouth open and the person's pain visible. Both faces must be whole and above the strip, looking at each other if possible. If the Reel has no such shot, use the wide shot closer in.
- **Words:** shorten the title to 2 to 5 words, keep the strongest ones: "Jesus, I'm Tired of Being Strong" becomes "TIRED OF / BEING STRONG". No emoji.
- **Look:** a strip of torn cream paper, line 1 dark brown, line 2 big and red. Nothing else: no arrows, circles, logos or verse. vidIQ's advice fits: a clear face with emotion, strong contrast, few bold words.
- **Make it:** `THUMB=dict(line=3, cam=(zoom, x, y), top=..., bottom=...)` in `episode.py`, then `python3 reel.py <ep> thumb`. It takes the frame itself, without captions. x and y = the middle between the two faces. From another picture: `python3 thumbnail.py picture.png out.png "LINE 1" "LINE 2" zoom x y`.
- Open the thumbnail and its `_small.jpg`: both faces visible, no chin or tears covered, words readable at that size.
- Also save it as `<name>-thumbnail.jpg` beside the video in the GitHub queue. Facebook's cover has to be set by hand.

## Picture post
- Line 1 is the catchy title: under 40 characters. Line 2: one warm sentence or question. Then 4 or 5 hashtags in the same order. Funny ones use #ChristianHumor as the topic.

## Ready for the ten main stories
**A. Tired of being strong**
Title: Jesus, I'm Tired of Being Strong 🥺
Thumbnail: TIRED OF / BEING STRONG
```
Jesus sees you when everyone thinks you're fine. You can put it down now and let Him hold you.
When did you last let yourself cry?

Matthew 11:28

#Jesus #JesusBesideYou #Faith #TiredMom #Viral
```
**B. Cheated**
Title: Jesus, He Cheated on Me 💔
Thumbnail: HE CHEATED / ON ME
```
Being cheated on makes you ask what is wrong with you. Jesus has a different answer.
What would you tell her tonight?

Hebrews 13:5

#Jesus #JesusBesideYou #Faith #BrokenHeart #Viral
```
**C. Poor**
Title: Jesus Saw the Empty Bowl 🥺
Thumbnail: THE EMPTY / BOWL
```
She told her son she had already eaten. Jesus saw what she gave up, and He sat down with her.
Who went hungry so you could eat?

Luke 24:30

#Jesus #JesusBesideYou #Faith #MothersLove #Viral
```
**D. Exhausted**
Title: Jesus, I Missed Her Birthday 🎂
Thumbnail: I MISSED / HER BIRTHDAY
```
An exhausted father comes home too late. Jesus shows him what was waiting on the table.
Tag a father who never stops trying.

Matthew 6:34

#Jesus #JesusBesideYou #Faith #TiredDad #Viral
```
**E. Don't know what to do**
Title: When You Don't Know What to Pray 🙏
Thumbnail: DON’T KNOW / WHAT TO PRAY
```
No words left? Jesus heard the prayer you never said out loud.
What are you sitting with tonight?

Romans 8:26

#Jesus #JesusBesideYou #Faith #PrayerWorks #Viral
```
**F. Afraid of tomorrow**
Title: Jesus, I'm Afraid of Tomorrow 🥺
Thumbnail: AFRAID OF / TOMORROW
```
She told everyone she's fine. Jesus saw her hands shaking, and He will be in that room first.
What are you afraid of tomorrow?

Deuteronomy 31:8

#Jesus #JesusBesideYou #Faith #Anxiety #Viral
```
**G. Failure**
Title: My Father Called Me a Failure 💔
Thumbnail: CALLED ME / A FAILURE
```
Some words hurt for eleven years. Jesus has something new for you to hear.
Which words do you still carry?

Hebrews 2:11

#Jesus #JesusBesideYou #Faith #YouAreEnough #Viral
```
**H. Worthless**
Title: Jesus Knows Your Name 🥺
Thumbnail: JESUS KNOWS / YOUR NAME
```
People walked past him all day. Jesus stopped and called him by his name.
Write your first name. He knows it.

John 10:3

#Jesus #JesusBesideYou #Faith #YouMatter #Viral
```
**I. No one loves me**
Title: Nobody Remembered Her Birthday 🕯️
Thumbnail: NOBODY / REMEMBERED
```
One cupcake, one candle, and Jesus in the chair beside her.
Say happy birthday to someone lonely today.

Jeremiah 31:3

#Jesus #JesusBesideYou #Faith #Lonely #Viral
```
**J. Orphan**
Title: Jesus, I'm an Orphan 🥺
Thumbnail: I’M AN / ORPHAN
```
All he wanted was someone to tuck him in. Jesus stayed until he fell asleep.
Who needs this tonight?

John 14:18

#Jesus #JesusBesideYou #Faith #Orphan #Viral
```
