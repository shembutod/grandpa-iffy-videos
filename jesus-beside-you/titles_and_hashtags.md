# Titles, thumbnails, descriptions and hashtags
Every Reel and every picture post gets these. Based on vidIQ's published advice (checked 30 Dec 2026): a title that says what it is about and makes people curious, the main word early, under 40 characters, a one or two sentence description, 3 to 5 fitting hashtags. vidIQ writes about YouTube, so for Facebook treat it as a good guide, not proof. If a vidIQ connector is available, check keywords with it first.

## Reel
- **Title:** under 40 characters with spaces, not counting one emoji. Use "Jesus" or the pain itself in the first words. Say the wound in the person's own voice ("Jesus, I'm Worthless"), never the ending. One emoji at most at the end (vidIQ found that Shorts with an emoji in the title got more views). No hashtags, no "you won't believe", no "share or God will...".
- **Description:** sentence 1 repeats the topic in plain words and starts with the pain. Sentence 2 gives hope without giving away the last line. Then one easy question or invitation for comments. Then the verse.
- **Hashtags, exactly 5 at the end:** #Jesus #JesusBesideYou #Faith + one for the topic + #Viral. The user asked for #Viral. The topic one does the real work, so choose it with care. For a heavy story (grief, illness) use #Hope instead of #Viral.
- Heavy stories also get: "If this is you tonight, please talk to someone you trust."

## Thumbnail (every Reel)
The user's rules: **the words come from the catchy title, and the picture is a frame from the Reel where the person and Jesus are talking.** And always: **show the pain, not the healing.**
- **Picture:** the moment the PERSON says the painful line, with Jesus beside them listening. Usually line 3 or 5 in the side or front view. Tears, lowered eyes, a trembling mouth. Never a smile, a hug, a comforted face, sunlight or Jesus' answer: that is what people click to see. Both faces whole and above the strip.
- **Words:** the pain in the person's own voice, as if the viewer is saying it: "I'M TIRED OF / BEING STRONG", "NOBODY / REMEMBERS ME", "I'M AFRAID / OF TOMORROW". Start with I, I'm, My, He, She or Nobody. 2 to 6 words, taken from the title. Never words of hope, never Jesus' words, no emoji.
- **Look:** a strip of torn cream paper, line 1 dark brown, line 2 big and red. Nothing else: no arrows, circles, logos or verse. vidIQ's advice fits: a clear face with emotion, strong contrast, few bold words.
- **Make it:** `THUMB=dict(line=3, cam=(zoom, x, y), top=..., bottom=...)` in `episode.py`, then `python3 reel.py <ep> thumb`. It takes the frame itself, without captions. x and y = the middle between the two faces. From another picture: `python3 thumbnail.py picture.png out.png "LINE 1" "LINE 2" zoom x y`.
- Open the thumbnail and its `_small.jpg`: both faces visible, no chin or tears covered, words readable at that size.
- Also save it as `<name>-thumbnail.jpg` beside the video in the GitHub queue. Facebook's cover has to be set by hand.

## Picture post
- Line 1 is the catchy title: under 40 characters. Line 2: one warm sentence or question. Then 4 or 5 hashtags in the same order. Funny ones use #ChristianHumor as the topic.

## Ready for the ten main stories
**A. Tired of being strong**
Title: Jesus, I'm Tired of Being Strong 🥺
Thumbnail: I’M TIRED OF / BEING STRONG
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
Title: Jesus, I Can't Feed My Son 🥺
Thumbnail: I CAN’T FEED / MY SON
```
She told her son she had already eaten. Only Jesus saw her empty bowl.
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
Title: Jesus, I Don't Know What to Do 🥺
Thumbnail: I DON’T KNOW / WHAT TO DO
```
No words left? Jesus heard the prayer you never said out loud.
What are you sitting with tonight?

Romans 8:26

#Jesus #JesusBesideYou #Faith #PrayerWorks #Viral
```
**F. Afraid of tomorrow**
Title: Jesus, I'm Afraid of Tomorrow 🥺
Thumbnail: I’M AFRAID / OF TOMORROW
```
She told everyone she's fine. Jesus saw her hands shaking, and He will be in that room first.
What are you afraid of tomorrow?

Deuteronomy 31:8

#Jesus #JesusBesideYou #Faith #Anxiety #Viral
```
**G. Failure**
Title: My Father Called Me a Failure 💔
Thumbnail: I’M A / FAILURE
```
Some words hurt for eleven years. Jesus has something new for you to hear.
Which words do you still carry?

Hebrews 2:11

#Jesus #JesusBesideYou #Faith #YouAreEnough #Viral
```
**H. Worthless**
Title: Jesus, I'm Worthless 🥺
Thumbnail: I’M / WORTHLESS
```
People walked past him all day. Jesus stopped and called him by his name.
Write your first name. He knows it.

John 10:3

#Jesus #JesusBesideYou #Faith #YouMatter #Viral
```
**I. No one loves me**
Title: Jesus, Nobody Remembers Me 🥺
Thumbnail: NOBODY / REMEMBERS ME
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
