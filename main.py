# Pioneer Clicker, Step 5: Prices That Grow (the Finished Game)
# Replace EVERYTHING in main.py with this whole program.
# Lines ending in NEW or CHANGED are different from Step 4.

import os
import pygame

# === SETUP ===
# Make Python look for files (images, sounds, music) in the SAME folder as this .py file.
# Without this line, you can get "FileNotFoundError: No file 'pete.png' found"
# when VS Code runs your game from a different folder.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

pygame.init()                                  # Start PyGame so we can use it
screen = pygame.display.set_mode((600, 700))   # Create a 600 by 700 pixel window
pygame.display.set_caption("Pioneer Clicker")  # Text shown in the window's title bar
font = pygame.font.Font(None, 48)              # Default font, size 48
small_font = pygame.font.Font(None, 28)
clock = pygame.time.Clock()                    # Controls how fast the loop runs

# Load Pete's picture and the Store logo (the upgrade button).
# Pete's file is 535 x 466 pixels, too big for the window, so we shrink it.
click_img = pygame.image.load("pete.png")
logo_img = pygame.image.load("Store.png")
dino_img = pygame.image.load("Designer.png")
click_img = pygame.transform.scale(click_img, (300, 261))
dino_img = pygame.transform.scale(dino_img, (100, 100))

# A "rect" is a rectangle that holds the position and size of an image.
# We use rects to know where to draw images and to detect mouse clicks.
click_rect = click_img.get_rect(topleft=(150, 30))    # Pete sits near the top
logo_rect = logo_img.get_rect(topleft=(180, 540))     # Logo sits below the text
dino_rect = dino_img.get_rect(topleft=(20, 540))      # Click to buy a dino
dino_viewport = pygame.Rect(490, 30, 100, 490)
dino_spacing = 1
dino_step = dino_img.get_height() + dino_spacing
dino_upgrade_rect = pygame.Rect(20, 630, 430, 40)

# === GAME VARIABLES ===
score = 0     # How many points the player has earned
ppc = 1       # Points Per Click, how much each click is worth
cost = 100    # How much the next upgrade costs
dino_cost = 500
dino_count = 0
dino_ppc = 1
dino_upgrade_cost = 200
dino_elapsed = 0
dino_scroll = 0

# === MAIN GAME LOOP ===
# This loop runs over and over until the player closes the window.
# Each pass through the loop is called a "frame".
running = True
while running:

    # --- Handle events (clicks, keys, closing the window) ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False                  # Player clicked the X to close the window

        if (event.type == pygame.MOUSEWHEEL
                and dino_viewport.collidepoint(pygame.mouse.get_pos())):
            content_height = dino_count * dino_step - dino_spacing
            max_scroll = max(0, content_height - dino_viewport.height)
            dino_scroll = min(
                max(dino_scroll - event.y * dino_step, 0),
                max_scroll
            )

        if event.type == pygame.MOUSEBUTTONDOWN:
            # Did the player click on Pete?
            # collidepoint checks if the mouse position is inside the rect.
            if click_rect.collidepoint(event.pos):
                score = score + ppc          # Reward the player with ppc points

            if dino_rect.collidepoint(event.pos) and score >= dino_cost:
                if dino_count == 0:
                    dino_elapsed = 0
                score = score - dino_cost
                dino_count = dino_count + 1
                content_height = dino_count * dino_step - dino_spacing
                dino_scroll = max(0, content_height - dino_viewport.height)

            if (dino_upgrade_rect.collidepoint(event.pos) and dino_count > 0
                    and score >= dino_upgrade_cost):
                score = score - dino_upgrade_cost
                dino_ppc = dino_ppc + 10
                dino_upgrade_cost = dino_upgrade_cost + 200

            # Did the player click on the logo AND have enough score to afford it?
            if logo_rect.collidepoint(event.pos) and score >= cost:
                score = score - cost         # Pay the cost
                ppc = ppc + 1                # Each click is now worth one more point
                cost = int(cost * 1.5)       # NEW: next upgrade costs 50 percent more

    frame_ms = clock.tick(60)
    if dino_count > 0:
        dino_elapsed = dino_elapsed + frame_ms
        while dino_elapsed >= 1000:
            score = score + dino_count * dino_ppc
            dino_elapsed = dino_elapsed - 1000

    # --- Draw everything to the screen ---
    # Always fill the background first, otherwise old frames stay visible.
    screen.fill((255, 255, 255))             # White. Colors are (Red, Green, Blue).

    # blit means "paste this image onto the screen at this position".
    screen.blit(click_img, click_rect)

    # font.render turns a string into a text image. Then we blit it onto the screen.
    # The True means "smooth the edges". (0, 0, 0) is black.
    screen.blit(font.render(f"Score: {score}", True, (0, 0, 0)), (200, 360))
    screen.blit(font.render(f"PPC: {ppc}", True, (0, 0, 0)), (200, 410))
    screen.blit(font.render(f"Upgrade: {cost}", True, (0, 0, 0)), (200, 460))
    screen.blit(small_font.render(f"Buy dino: {dino_cost} each", True, (0, 0, 0)), (20, 510))
    screen.blit(
        small_font.render(
            f"Dinos: {dino_count} | Earn {dino_count * dino_ppc}/sec",
            True,
            (0, 0, 0)
        ),
        (20, 679)
    )
    dino_header = small_font.render(f"Dinos: {dino_count} (wheel)", True, (0, 0, 0))
    screen.blit(dino_header, (600 - dino_header.get_width() - 5, 5))

    # Only show the logo (the upgrade button) when the player can afford it.
    if score >= cost:                                               # NEW
        screen.blit(logo_img, logo_rect)                            # CHANGED: indented
    if score >= dino_cost or dino_count > 0:
        screen.blit(dino_img, dino_rect)
    if dino_count > 0:
        button_color = (225, 225, 225) if score >= dino_upgrade_cost else (245, 245, 245)
        pygame.draw.rect(screen, button_color, dino_upgrade_rect)
        pygame.draw.rect(screen, (0, 0, 0), dino_upgrade_rect, 1)
        upgrade_label = small_font.render(
            f"Dino power +10: {dino_upgrade_cost}",
            True,
            (0, 0, 0)
        )
        screen.blit(upgrade_label, (dino_upgrade_rect.x + 8, dino_upgrade_rect.y + 8))

    pygame.draw.rect(screen, (240, 240, 240), dino_viewport)
    screen.set_clip(dino_viewport)
    first_dino = dino_scroll // dino_step
    last_dino = min(
        dino_count,
        (dino_scroll + dino_viewport.height + dino_step - 1) // dino_step
    )
    for dino_index in range(first_dino, last_dino):
        dino_y = dino_viewport.y + dino_index * dino_step - dino_scroll
        screen.blit(dino_img, (dino_viewport.x, dino_y))
    screen.set_clip(None)
    pygame.draw.rect(screen, (0, 0, 0), dino_viewport, 1)

    # Tell PyGame to actually show everything we just drew this frame.
    pygame.display.flip()

# When the loop ends, shut PyGame down cleanly.
pygame.quit()

