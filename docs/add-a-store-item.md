# Add a New Store Item

> **Pioneer Clicker · Extension Activity**
> A step-by-step guide for adding your own clickable upgrade to the Pioneer Clicker game.

*CS 1430 · Intro to Programming in Python · University of Wisconsin-Platteville*

---

## The Big Idea

You are about to add a new clickable item to your game. The good news: you have already done this. Pete and the Store logo are both clickable items, and you wrote the code that makes them work.

Adding a third item is just **copying the same pattern**, then changing the names. Once you see the pattern, you can add a fourth, a fifth, or as many as you want.

### The four-part pattern

Every clickable item in PyGame needs these four pieces:

| # | Piece | What it does |
|---|---|---|
| 1 | **LOAD** | Read the image file from disk. |
| 2 | **RECT** | Make a rectangle that holds the image's position. |
| 3 | **CLICK** | Check if the player clicked inside that rectangle. |
| 4 | **DRAW** | Paint the image onto the screen each frame. |

> 💡 **Tip: Already done it twice**
> Look at your Pioneer Clicker code. You wrote these four pieces for Pete, then again for the Store logo. This guide adds them a third time, for your new item.

### What you will end up with

By the end of this guide, your game will have a third clickable image. When the player clicks it, something new happens. You decide what.

Some ideas to pick from:

| Item Idea | What it does |
|---|---|
| **Mega Click** | Costs 500. Adds 5 to PPC instead of 1. |
| **Reset** | Costs nothing. Sets score back to 0. |
| **Lucky Charm** | Costs 200. Doubles your current score (just once). |
| **Auto-Clicker** | Costs 1000. Adds 1 to score automatically each frame. |

*Through the rest of this guide, the example uses a Mega Click button. Once you understand the pattern, swap in any idea you like.*

---

## Step 1: Pick and prepare your image

Your new item needs a picture. You have a few options:

- **Option A: Find one online.** Search for a free PNG image. Good keywords: "PNG transparent" plus what you want. For example, "diamond PNG transparent" or "rocket PNG transparent".
- **Option B: Make one yourself.** Open Paint, GIMP, or any drawing app. Make a small picture and save it as a PNG.
- **Option C: Use what you already have.** A picture of your dog, a screenshot you cropped, anything.

### Save it correctly

Two things matter when you save your image:

| | |
|---|---|
| **Filename** | Use lowercase letters and no spaces. Good: `megaclick.png`. Bad: `Mega Click.PNG`. |
| **Folder** | Save it in the SAME folder as your `.py` file. Not Downloads. Not Desktop. The same folder. |
| **Size** | Around 100-150 pixels wide is plenty. If your image is huge, resize it before saving. |
| **Format** | Save as a `.png` file. PNG supports transparent backgrounds, which look better. |

> ⚠️ **Common bug: FileNotFoundError**
> If Python says it cannot find your file, 99% of the time the cause is one of these: (1) the file is in a different folder, (2) the filename is misspelled in your code, or (3) the file extension is wrong (`.PNG` instead of `.png` on case-sensitive systems).

**For this guide, save your image as `megaclick.png`.** If you use a different name, just remember to use that name everywhere this guide says `megaclick.png`.

---

## Step 2: Load the image

Find the section of your code where the other images get loaded. It looks like this:

```python
click_img = pygame.image.load("pete.png")
logo_img  = pygame.image.load("Store.png")
```

Add a third line right below those two:

```python
click_img = pygame.image.load("pete.png")
logo_img  = pygame.image.load("Store.png")
mega_img  = pygame.image.load("megaclick.png")   # NEW
```

### What this does

`pygame.image.load()` reads a picture file from your computer and stores it in a variable. Now Python knows about your new image and can use it.

We named the variable `mega_img`. You can pick any name you like, but stick to the same naming style as the others. `click_img` and `logo_img` both end in `_img`, so we did the same.

> 💡 **Tip: Match the pattern**
> Notice how the new line looks almost identical to the lines above it. That is the whole point. Same shape, different name. Programmers call this **pattern matching**, and it is one of the fastest ways to learn a new language.

---

## Step 3: Make a rect for the image

A rect is a rectangle that knows where your image lives on the screen. PyGame uses it to know where to draw and to check for clicks.

Find the existing rect lines:

```python
click_rect = click_img.get_rect(topleft=(150, 30))
logo_rect  = logo_img.get_rect(topleft=(180, 540))
```

Add a third line below them:

```python
click_rect = click_img.get_rect(topleft=(150, 30))
logo_rect  = logo_img.get_rect(topleft=(180, 540))
mega_rect  = mega_img.get_rect(topleft=(20, 540))   # NEW
```

### Picking a position

The two numbers in `topleft=(x, y)` are where the top-left corner of your image will sit. Remember:

| | |
|---|---|
| **x** | How far from the LEFT side of the window. 0 = far left. |
| **y** | How far from the TOP of the window. 0 = top. LARGER y = LOWER on the screen (opposite of math class). |

Your game window is 600 pixels wide and 700 tall. The store logo lives at `(180, 540)`. To put your new item NEXT TO it, we used `(20, 540)`: same y (540, so it's at the same height) but a different x (20 instead of 180, so it's further to the left).

> 💡 **Tip: Run it now to see the position**
> You can save your code and run it now. Your new item won't appear yet (we have not drawn it), but the existing game should still work. If it crashes, you have a typo somewhere in steps 2 or 3. Read the error message and check your spelling.

---

## Step 4: Make it do something when clicked

This is where you decide what your item DOES. We will use the Mega Click example: when clicked, it costs 500 score and adds 5 to PPC.

Find this section in your game loop:

```python
    if event.type == pygame.MOUSEBUTTONDOWN:
        if click_rect.collidepoint(event.pos):
            score = score + ppc

        if logo_rect.collidepoint(event.pos) and score >= cost:
            score = score - cost
            ppc   = ppc + 1
            cost  = int(cost * 1.5)
```

Add a new `if` block below the logo one:

```python
        if mega_rect.collidepoint(event.pos) and score >= 500:   # NEW
            score = score - 500    # pay 500
            ppc   = ppc + 5        # add 5 to PPC
```

### Read it line by line

| Line | What it does |
|---|---|
| **Line 1** | If the click was inside the mega rect AND score is at least 500... |
| **Line 2** | ...subtract 500 from the score (the player pays for it)... |
| **Line 3** | ...add 5 to ppc (each click is now worth 5 more points). |

> 💡 **Tip: Indentation matters**
> Python is picky about spaces at the start of lines. Your new `if` block must be indented the same as the other `if` blocks (12 spaces in). The lines INSIDE the if block must be indented MORE (16 spaces in). If your editor mixes tabs and spaces, you will get a confusing error. Use spaces only.

---

## Step 5: Draw the image on the screen

Right now, even though your code knows about the image, the player cannot see it. We need to add a draw line in the right place.

> 💡 **Key idea: ALWAYS draw vs. ONLY SOMETIMES draw**
> Pete is drawn EVERY frame because he is always visible. The store items are drawn ONLY when the player can afford them, so they go inside an `if` statement. Your new item will follow the same rule.

### Where to put it

Find the section of your code that draws everything. It looks something like this:

```python
    screen.fill((255, 255, 255))
    screen.blit(click_img, click_rect)
    # ... screen.blit lines for Score, PPC, and Upgrade text ...
    if score >= cost:
        screen.blit(logo_img, logo_rect)
```

We want our new item to ONLY show up when the player can afford it (score is at least 500). So we add a similar `if` block right under the logo one:

```python
    if score >= cost:
        screen.blit(logo_img, logo_rect)

    if score >= 500:                              # NEW
        screen.blit(mega_img, mega_rect)          # NEW
```

### What blit means

`blit` is a fancy old computer graphics word that means "paste this image right here." It takes two things: the image to paste, and the rect that says where to paste it.

> 💡 **Tip: Order matters when drawing**
> PyGame draws things in the ORDER you write them. Whatever you blit LAST appears on TOP of everything else. If your new item is hiding behind something, move its blit line LOWER in the code.

---

## Step 6: Test it

Save your file and run it. Here is what to check:

1. When you start, only Pete is visible. Your new item should NOT show up yet (you have 0 score).
2. Click Pete a bunch of times. When your score hits 100, the store logo appears.
3. Keep clicking. When your score hits 500, your NEW item appears next to the logo.
4. Click your new item. The score should drop by 500. PPC should jump up by 5.
5. Now each click of Pete should give you the new, higher PPC. Score climbs faster!

### If something does not work

| What you see | What to check |
|---|---|
| **Crash: FileNotFoundError** | Your image is not in the same folder as your `.py` file, or the filename is misspelled. |
| **New item never appears** | You forgot the `screen.blit` line, or the if condition is wrong, or you have not earned 500 score yet. |
| **New item appears in wrong place** | Change the (x, y) numbers in your `get_rect(topleft=(x, y))` call. |
| **New item shows but click does nothing** | Check that your `if` block is INDENTED correctly inside the for-event loop, not outside it. |
| **Score went negative** | You forgot the `and score >= 500` part of the if statement. Without it, the player can buy even when broke. |

---

## Stretch Goals

Got it working? Try these. Each one builds on the same pattern but pushes you a little further.

### 🟦 Easy: Make the price go up

Right now the Mega Click costs 500 every time. Add a new variable `mega_cost` that starts at 500 and goes up each time you buy (for example, `mega_cost = mega_cost + 250`). Use that variable everywhere you currently have the number 500.

### 🟦 Easy: Show the price as text

Add a new `screen.blit(font.render(...))` line that shows the Mega Click price on the screen. Copy the line that draws "Score: " and adapt it.

### 🟧 Medium: Add a third upgrade

Repeat all five steps for ANOTHER item. A Super Click that costs 2000 and adds 25 to PPC, maybe? See how fast you can do it the second time. Faster, right? You know the pattern now.

### 🟧 Medium: Cap the score

Once score reaches 1,000,000 the game shows a "You win!" message and stops accepting clicks. Hint: use a new `if` statement at the top of your event handling.

### 🟥 Hard: Sound effects

PyGame can play sounds. Look up `pygame.mixer.Sound()`. Make a sound play every time the player clicks Pete.

---

## What You Just Learned

Adding a new clickable item to a PyGame project is the same four steps every time. Once you know them, you can add as many items as you want.

| # | Step | The code |
|---|---|---|
| 1 | **LOAD the image** | `mega_img = pygame.image.load("megaclick.png")` |
| 2 | **Make a RECT for it** | `mega_rect = mega_img.get_rect(topleft=(20, 540))` |
| 3 | **Handle the CLICK** | `if mega_rect.collidepoint(event.pos) and ...` |
| 4 | **DRAW it on the screen** | `screen.blit(mega_img, mega_rect)` |

### The bigger lesson

Almost every "new feature" you will ever add to a program follows a pattern that already exists somewhere in the code. Your job as a programmer is to **find that pattern** and **copy it carefully**, changing only what needs to change.

This is not cheating. This is how professional software gets built every single day.

---

*CS 1430 · Intro to Programming in Python · University of Wisconsin-Platteville*
