# Add Background Music

> **Pioneer Clicker · Extension Activity**
> A step-by-step guide for adding music that plays while the player is in your Pioneer Clicker game.

*CS 1430 · Intro to Programming in Python · University of Wisconsin-Platteville*

---

## The Big Idea

Right now your game is silent. Adding background music makes it feel like a real polished game. The cool part: it only takes about **three lines of code**.

PyGame has a built-in tool for playing music called `pygame.mixer.music`. You will learn three commands: one to load a music file, one to start playing it, and one to control the volume.

### The three-part pattern

Background music in PyGame is built from three pieces:

| # | Piece | What it does |
|---|---|---|
| 1 | **LOAD** | Tell PyGame which music file to play. |
| 2 | **VOLUME** | Set how loud the music should be (optional but smart). |
| 3 | **PLAY** | Start playing the music. Loop it forever. |

> 💡 **Tip: Music vs. sound effects**
> PyGame splits sound into TWO categories. Music is for one long file that plays in the background (this guide). Sound effects are for short clicks, beeps, and pops (see the other guide). They use different commands. Don't mix them up!

### What you'll need before you start

| | |
|---|---|
| **A working Pioneer Clicker game** | You should already have `main.py` running. |
| **A music file** | An `.mp3`, `.ogg`, or `.wav` file you have permission to use. |
| **About 10 minutes** | It really is this fast. |

---

## Step 1: Get a music file

You need a music file to play. You have a few legal options:

**Option A: Free music websites.** These sites have music you can use in projects for free (some require credit, read the terms):

| Site | URL |
|---|---|
| Pixabay Music | `pixabay.com/music` |
| Free Music Archive | `freemusicarchive.org` |
| Incompetech (Kevin MacLeod) | `incompetech.com` |
| OpenGameArt | `opengameart.org` |

**Option B: Music you made yourself.** If you make music in GarageBand, FL Studio, or any other tool, export it as an MP3.

> ⚠️ **Warning: Don't use songs you don't own**
> Do NOT use copyrighted music (songs from Spotify, YouTube, your favorite band) in projects you might share. It is illegal and your school's network may even block your assignment. Use the free music sites listed above.

### Save it correctly

| | |
|---|---|
| **Filename** | Use lowercase, no spaces. Good: `music.mp3`. Bad: `My Cool Song!.mp3`. |
| **Folder** | Save it in the SAME folder as your `.py` file. Same folder as your image files. |
| **Format** | MP3 works great for music. OGG also works. WAV works but the files are HUGE. |
| **Length** | Under 5 minutes is best. The music will loop, so even 1 minute is fine. |

**For this guide, save your music file as `music.mp3`.**

---

## Step 2: Load the music

Find the SETUP section of your code, near the top. It looks like this:

```python
pygame.init()
screen = pygame.display.set_mode((600, 700))
font = pygame.font.Font(None, 48)
```

Add a new line right after the others to load your music file:

```python
pygame.init()
screen = pygame.display.set_mode((600, 700))
font = pygame.font.Font(None, 48)

pygame.mixer.music.load("music.mp3")    # NEW
```

### What this does

`pygame.mixer.music.load()` tells PyGame which music file you want to play. It does NOT actually start playing yet. Think of it like loading a song into Spotify but not pressing play yet.

Notice this line goes ONCE in the setup section, NOT inside the game loop. We only need to load the music one time when the game starts.

> 💡 **Tip: Recognize the pattern**
> Look at how similar this is to `pygame.image.load()` from before. Both follow the pattern `pygame.SOMETHING.load("filename")`. PyGame uses this same shape for loading lots of things.

---

## Step 3: Set the volume

By default, music plays at full volume. That is usually too loud, especially when you add sound effects later. Add a volume control:

```python
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.3)        # NEW
```

### Volume cheat sheet

| Number | What it sounds like |
|---|---|
| `0.0` | Silent. Music is muted. |
| `0.3` | Quiet background music. Good default. |
| `0.5` | Half volume. Easy to hear but not loud. |
| `1.0` | MAX volume. Will probably be too loud. |

Volume is a number between `0.0` and `1.0`. Pick something in the middle. You can adjust it later when you test the game.

> 💡 **Tip: Why 0.3 by default?**
> Background music should be quiet enough that the player can think and hear sound effects over it. Movies and video games use this trick all the time. Crank it up only if you want a really loud, intense vibe.

---

## Step 4: Play the music

Time for the magic line. Add ONE more line right below the volume:

```python
pygame.mixer.music.load("music.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)               # NEW
```

### What is the -1 for?

The number inside `play()` tells PyGame how many times to loop the music. Here's the secret:

| Number | What happens |
|---|---|
| `0` | Play the song one time, then stop. |
| `1` | Play it twice (the first time, plus 1 loop). |
| `2` | Play it three times. |
| `-1` | Loop FOREVER. Magic value, perfect for background music. |

For background music, you almost always want `-1` so it loops forever. The music will keep playing as long as the game is open.

> ⚠️ **Common bug: Music does not start**
> If you put `play()` inside the game loop by accident, it will RESTART the song every single frame. The music will sound stuck on the first half-second. Make sure `play()` is in the SETUP section, not the loop.

---

## Step 5: Test it

Save your code and run it. You should hear:

1. Music starts playing as soon as the game window opens.
2. It plays at a quiet, comfortable volume.
3. When the song ends, it loops back to the start automatically.
4. Music keeps playing while you click Pete and buy upgrades.
5. Music stops only when you close the game window.

### If something does not work

| What you see | What to check |
|---|---|
| **No sound at all** | Check your computer's volume. Then check the volume number in your code (try 0.8 to test). |
| **FileNotFoundError** | Your music file is not in the same folder as your `.py` file, or the filename is misspelled. Match exactly, including .mp3 vs .MP3. |
| **pygame.error: Couldn't open music** | The file format may not be supported. Convert your file to MP3 or OGG using a free online converter like cloudconvert.com. |
| **Music sounds chopped up or stuttering** | The music keeps restarting. You probably put `play()` inside the game loop by mistake. Move it to the setup section. |
| **Crash: pygame.error: mixer not initialized** | Make sure the music lines come AFTER `pygame.init()`, not before. |

---

## Stretch Goals

Got music playing? Try these.

### 🟦 Easy: Try different songs

Download three different music files. Try each one. Which one fits the game best? Save your favorite as `music.mp3`.

### 🟦 Easy: Adjust the volume

Try volumes from 0.1 to 1.0. Find the level that feels right. Hint: too loud is a worse problem than too quiet.

### 🟧 Medium: Pause music with a key press

Add an event handler for when the player presses the P key. Use `pygame.mixer.music.pause()` and `pygame.mixer.music.unpause()`.

### 🟧 Medium: Stop music on game over

If you have a game over condition, call `pygame.mixer.music.stop()` to silence the music when it triggers.

### 🟥 Hard: Switch songs at milestones

When the score hits 1000, switch to a new, faster song. Hint: load and play the second song in your event handling, not at the start.

---

## What You Just Learned

Adding background music to a PyGame project is three lines of code in your setup section. That's it.

| # | Step | The code |
|---|---|---|
| 1 | **LOAD the music** | `pygame.mixer.music.load("music.mp3")` |
| 2 | **Set the VOLUME** | `pygame.mixer.music.set_volume(0.3)` |
| 3 | **PLAY the music (loop forever)** | `pygame.mixer.music.play(-1)` |

### The bigger lesson

Most things in programming look harder than they are. Adding music sounded complicated, but turned out to be three lines. Many features you will want in your games and programs are like this: a small block of code, hidden behind a scary-sounding name.

When you wonder "can I add ___?", the answer is almost always yes, in fewer lines than you'd guess. Search for the feature, find the pattern, copy it, change the names.

---

*CS 1430 · Intro to Programming in Python · University of Wisconsin-Platteville*
