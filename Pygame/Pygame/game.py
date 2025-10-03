import pygame
from pygame import mixer
from fighter import Fighter

# Initialization
mixer.init()
pygame.init()

# Screen setup (fullscreen mode)
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("Anime Royale Rumble")

# Get the actual screen dimensions
screenWidth, screenHeight = screen.get_size()

clock = pygame.time.Clock()
FPS = 60

# Colors
yellow = (255, 255, 0)
red = (255, 0, 0)
white = (255, 255, 255)
black = (0, 0, 0)

# Background music and sounds
pygame.mixer.music.load("assets/audio/Epic Battle Music No Copyright Dragon Castle by Makaisymphony  .mp3")
pygame.mixer.music.set_volume(0.5)
pygame.mixer.music.play(-1, 0.0)

sword_fx = pygame.mixer.Sound("assets/audio/sword.wav")
sword_fx.set_volume(0.3)

magic_fx = pygame.mixer.Sound("assets/audio/magic.wav")
magic_fx.set_volume(0.5)

water_fx = pygame.mixer.Sound("assets/audio/Water Splash Sound Effect.wav")
water_fx.set_volume(1)

thunder_fx = pygame.mixer.Sound("assets/audio/Thunder.wav")
thunder_fx.set_volume(1)

death = pygame.mixer.Sound("assets/audio/Untitled video - Made with Clipchamp (1).mp3")
death.set_volume(1)

# Character configurations
characters_data = [
    {
        "name": "Warrior",
        "icon": "assets/image/warrior/Sprites/Icon.png",
        "sheet": "assets/image/warrior/Sprites/warrior.png",
        "size": 162,
        "scale": 4,
        "offset": [72, 56],
        "animation_steps": [10, 8, 1, 7, 7, 3, 7],
        "sound_fx": sword_fx,  # Bind sword_fx to Warrior
        "select_sound": pygame.mixer.Sound("assets/audio/Omae Wa Mou Shindeiru Nani Sound Effect.mp3"),  # Warrior's select sound
        "select_volume": 0.7  # Set Warrior's selection sound volume to 70%
    },
    {
        "name": "Wizard",
        "icon": "assets/image/wizard/Sprites/Icon.png",
        "sheet": "assets/image/wizard/Sprites/wizard.png",
        "size": 250,
        "scale": 3,
        "offset": [112, 107],
        "animation_steps": [8, 8, 1, 8, 8, 3, 7],
        "sound_fx": magic_fx,  # Bind magic_fx to Wizard
        "select_sound": pygame.mixer.Sound("assets/audio/Levi_ OI OI OI OI mate mate.mp3"),
        "select_volume": 1500  # Set Warrior's selection sound volume to 70%
    },
    {
        "name": "Tanjiro",  # New Character 1
        "icon": "assets/image/Tanjiro/Icon.png",
        "sheet": "assets/image/Tanjiro/Tanjiro.png",
        "size": 162,
        "scale": 4,
        "offset": [72, 56],
        "animation_steps": [10, 8, 1, 7, 7, 3, 7],
        "sound_fx": water_fx,  # New character sound effect (optional)
        "select_sound": pygame.mixer.Sound("assets/audio/KAMADO TANJIRO SAYING HIS NAME - SOUND FOR EDIT [mvgn8geBUp4].mp3"),
        "select_volume": 1500  # Set Warrior's selection sound volume to 70%
    },
    {
        "name": "Inosuke",  # New Character 1
        "icon": "assets/image/Inosuke/Icon.png",
        "sheet": "assets/image/Inosuke/Inosuke.png",
        "size": 162,
        "scale": 4,
        "offset": [72, 56],
        "animation_steps": [10, 4, 1, 5, 6, 1, 6],
        "sound_fx": sword_fx,  # New character sound effect (optional)
        "select_sound": pygame.mixer.Sound("assets/audio/inosuke saying his name.mp3"),
        "select_volume": 1500  # Set Warrior's selection sound volume to 70%
    },
    {
        "name": "Zenitsu",  # New Character 1
        "icon": "assets/image/Zenitsu/Icon.png",
        "sheet": "assets/image/Zenitsu/Zenitsu.png",
        "size": 162,
        "scale": 4,
        "offset": [72, 56],
        "animation_steps": [10, 8, 1, 10, 7, 1, 7],
        "sound_fx": thunder_fx,  # New character sound effect (optional)
        "select_sound": pygame.mixer.Sound("assets/audio/ZENITSU AGATSUMA SAYING HIS NAME - KIMETSU NO YAIBA  DEMONS SLAYER.mp3"),
        "select_volume": 1500  # Set Warrior's selection sound volume to 70%
    }
]

#Background
backgrounds = [
    {"name": "Arena", "path": "assets/image/background/bgarena.jpg"},
    {"name": "Castle 1", "path": "assets/image/background/castle1.jpg"},
    {"name": "Castle 2", "path": "assets/image/background/castle2.jpg"},
    {"name": "Castle 3", "path": "assets/image/background/castle3.jpg"},
    {"name": "Castle 4", "path": "assets/image/background/castle4.jpg"},
    {"name": "Castle 5", "path": "assets/image/background/castle5.jpg"}
]


# Load assets
bgImage = pygame.image.load("assets/image/background/wisteria.jpg").convert_alpha()

# Resize and scale sprite sheets
warriorSheet = pygame.image.load("assets/image/warrior/Sprites/warrior.png").convert_alpha()
spartanSheet = pygame.image.load("assets/image/wizard/Sprites/wizard.png").convert_alpha()
spartanSheet = pygame.transform.scale(spartanSheet, (2000, 1750))

namesFont = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 40)
countdownFont = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 100)

tie_sound = pygame.mixer.Sound("assets/audio/Luminous Sword [9bLpyGlQGtg].mp3")
tie_sound.set_volume(0.5)

# Initial positions
FIGHTER_1_START_X = screenWidth // 3 - 250
FIGHTER_1_START_Y = screenHeight - 200
FIGHTER_2_START_X = screenWidth // 3 + 780
FIGHTER_2_START_Y = screenHeight - 200

# Functions
def drawText(text, font, textCol, x, y):
    img = font.render(text, True, textCol)
    screen.blit(img, (x, y))


def drawBg():
    scaledBg = pygame.transform.scale(bgImage, (screenWidth, screenHeight))
    screen.blit(scaledBg, (0, 0))

# Main Menu Functions
def draw_menu():
    """Draw the main menu with a background image and improved title design."""
    # Load and scale the background image
    pygame.mixer.music.stop()
    menu_bg = pygame.image.load("assets/image/background/wisteria.jpg").convert_alpha()
    scaled_bg = pygame.transform.scale(menu_bg, (screenWidth, screenHeight))
    screen.blit(scaled_bg, (0, 0))  # Display the background image

    # Title and button fonts
    title_font = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 100)
    button_font = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 50)

    # Title Text with Shadow
    title_text = title_font.render("Anime Royale Rumble", True, yellow)
    
    # Create an outline effect for the title text
    outline_color = (0, 0, 0)  # Black outline
    outline_offset = 4
    screen.blit(title_font.render("Anime Royale Rumble", True, outline_color), 
                (screenWidth // 2 - title_text.get_width() // 2 + outline_offset, 
                 screenHeight // 4 + outline_offset))
    
    # Title Text with the actual color
    screen.blit(title_text, (screenWidth // 2 - title_text.get_width() // 2, screenHeight // 4))

    # Optional Glow Effect: If you want to add a glowing effect
    # We can achieve a glowing effect by drawing multiple semi-transparent text layers
    glow_color = (255, 255, 0)  # Bright yellow
    glow_alpha = 100  # Light transparency for glow
    glow_surface = title_font.render("Anime Royale Rumble", True, glow_color)
    glow_surface.set_alpha(glow_alpha)
    screen.blit(glow_surface, (screenWidth // 2 - title_text.get_width() // 2, screenHeight // 4))

    # Draw buttons
    start_button = button_font.render("START", True, white)
    options_button = button_font.render("OPTIONS", True, white)
    quit_button = button_font.render("QUIT", True, white)

    start_rect = start_button.get_rect(center=(screenWidth // 2, screenHeight // 2 - 50))
    options_rect = options_button.get_rect(center=(screenWidth // 2, screenHeight // 2 + 50))
    quit_rect = quit_button.get_rect(center=(screenWidth // 2, screenHeight // 2 + 150))

    # Button shadows for better visuals
    shadow_offset = 5
    shadow_color = black
    screen.blit(button_font.render("START", True, shadow_color), (start_rect.left + shadow_offset, start_rect.top + shadow_offset))
    screen.blit(button_font.render("OPTIONS", True, shadow_color), (options_rect.left + shadow_offset, options_rect.top + shadow_offset))
    screen.blit(button_font.render("QUIT", True, shadow_color), (quit_rect.left + shadow_offset, quit_rect.top + shadow_offset))

    # Button text
    screen.blit(start_button, start_rect.topleft)
    screen.blit(options_button, options_rect.topleft)
    screen.blit(quit_button, quit_rect.topleft)

    return start_rect, options_rect, quit_rect



def options_menu():
    """Display options menu with control instructions."""
    running = True
    while running:
        menu_bg = pygame.image.load("assets/image/background/wisteria.jpg").convert_alpha()
        scaled_bg = pygame.transform.scale(menu_bg, (screenWidth, screenHeight))
        screen.blit(scaled_bg, (0, 0))  # Display the background image
        
        title_font = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 60)
        text_font = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 40)

        # Title
        title_text = title_font.render("OPTIONS", True, yellow)
        screen.blit(title_text, (screenWidth // 2 - title_text.get_width() // 2, 80))

        # Column positions for better alignment
        left_column_x = screenWidth // 4 - 100
        right_column_x = 3 * screenWidth // 4 - 250

        # Player 1 controls
        p1_text = text_font.render("Player 1 Controls:", True, white)
        screen.blit(p1_text, (left_column_x, 180))
        controls_p1 = [
            "Move Left: A",
            "Move Right: D",
            "Jump: W",
            "Attack: B",
            "Special Attack: V",
        ]
        for i, text in enumerate(controls_p1):
            control_text = text_font.render(text, True, white)
            screen.blit(control_text, (left_column_x, 230 + i * 50))

        # Player 2 controls
        p2_text = text_font.render("Player 2 Controls:", True, white)
        screen.blit(p2_text, (right_column_x, 180))
        controls_p2 = [
            "Move Left: LEFT ARROW",
            "Move Right: RIGHT ARROW",
            "Jump: UP ARROW",
            "Attack: K",
            "Special Attack: L",
        ]
        for i, text in enumerate(controls_p2):
            control_text = text_font.render(text, True, white)
            screen.blit(control_text, (right_column_x, 230 + i * 50))

        # Back button
        back_text = text_font.render("BACK", True, yellow)
        back_rect = back_text.get_rect(center=(screenWidth // 2, screenHeight - 100))
        screen.blit(back_text, back_rect.topleft)

        pygame.display.update()

        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if back_rect.collidepoint(event.pos):
                    running = False


def drawHealthBar(health, x, y):
    ratio = health / 100
    pygame.draw.rect(screen, white, (x - 5, y - 5, 410, 40))
    pygame.draw.rect(screen, red, (x, y, 400, 30))
    pygame.draw.rect(screen, yellow, (x, y, 400 * ratio, 30))

def countdown():
    for i in range(5, 0, -1):
        drawBg()
        drawText(str(i), countdownFont, yellow, screenWidth // 2 - 50, screenHeight // 2 - 100)
        pygame.display.update()
        pygame.time.delay(1000)
    drawBg()
    drawText("GO!", countdownFont, yellow, screenWidth // 2 - 100, screenHeight // 2 - 100)
    pygame.display.update()
    pygame.time.delay(1000)

def reset_fighters():
    global fighter_1, fighter_2

    # Reinitialize fighter_1 with Player 1's selected character data
    fighter_1 = Fighter(
        1,
        FIGHTER_1_START_X,
        FIGHTER_1_START_Y,
        False,
        [selected_chars[0]['size'], selected_chars[0]['scale'], selected_chars[0]['offset']],
        pygame.image.load(selected_chars[0]['sheet']).convert_alpha(),
        selected_chars[0]['animation_steps'],
        selected_chars[0]['sound_fx'],  # Correct sound effect for Player 1
        death,
        selected_chars[0]['name']
    )

    # Reinitialize fighter_2 with Player 2's selected character data
    fighter_2 = Fighter(
        2,
        FIGHTER_2_START_X,
        FIGHTER_2_START_Y,
        True,
        [selected_chars[1]['size'], selected_chars[1]['scale'], selected_chars[1]['offset']],
        pygame.image.load(selected_chars[1]['sheet']).convert_alpha(),
        selected_chars[1]['animation_steps'],
        selected_chars[1]['sound_fx'],  # Correct sound effect for Player 2
        death,
        selected_chars[1]['name']
    )


# Add these functions after existing functions, before game initialization

def character_and_place_selection(screen, screenWidth, screenHeight):
    """Display a selection screen for characters and backgrounds."""
    pygame.mixer.music.stop()  # Stop background music during character selection

    title_font = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 80)
    text_font = pygame.font.Font("assets/font/MetalMania-Regular.ttf", 40)

    player1_selected = None
    player2_selected = None
    selected_background = None

    running = True
    while running:
        menu_bg = pygame.image.load("assets/image/background/wisteria.jpg").convert_alpha()
        scaled_bg = pygame.transform.scale(menu_bg, (screenWidth, screenHeight))
        screen.blit(scaled_bg, (0, 0))  # Display the background image

        # Title
        title_text = title_font.render("Character and Place Selection", True, (255, 255, 0))
        screen.blit(title_text, (screenWidth // 2 - title_text.get_width() // 2, 50))

        # Character selection layout
        character_rects = []
        num_characters = len(characters_data)
        spacing = screenWidth // (num_characters + 1)  # Calculate even spacing

        for i, char in enumerate(characters_data):
            char_sheet = pygame.image.load(char['icon']).convert_alpha()
            scaled_char = pygame.transform.scale(char_sheet, (150, 150))  # Adjust character size for better fit

            rect_x = spacing * (i + 1) - 75  # Center character horizontally
            rect_y = screenHeight // 2 - 300
            char_rect = pygame.Rect(rect_x, rect_y, 150, 200)

            border_color = (255, 255, 0) if char == player1_selected or char == player2_selected else (255, 255, 255)
            pygame.draw.rect(screen, border_color, char_rect, 3)

            name_text = text_font.render(char['name'], True, (255, 255, 255))
            screen.blit(name_text, (rect_x + 20, rect_y + 160))

            screen.blit(scaled_char, (rect_x, rect_y))
            character_rects.append((char_rect, char))

        # Background selection layout
        background_rects = []
        num_backgrounds = len(backgrounds)
        bg_spacing = screenWidth // (num_backgrounds + 1)  # Calculate even spacing

        for i, bg in enumerate(backgrounds):
            rect_x = bg_spacing * (i + 1) - 100
            rect_y = screenHeight // 2 + 50
            bg_rect = pygame.Rect(rect_x, rect_y, 200, 100)

            bg_image = pygame.image.load(bg['path']).convert_alpha()
            bg_image = pygame.transform.scale(bg_image, (bg_rect.width, bg_rect.height))
            screen.blit(bg_image, (rect_x, rect_y))  # Place the image first

            border_color = (255, 255, 0) if bg == selected_background else (255, 255, 255)
            pygame.draw.rect(screen, border_color, bg_rect, 3)

            bg_name = text_font.render(bg['name'], True, (255, 255, 255))
            screen.blit(bg_name, (rect_x + 20, rect_y + 35))

            background_rects.append((bg_rect, bg))

        # Player selection status
        if player1_selected is None:
            p1_text = text_font.render("Player 1: Select Character", True, (255, 255, 0))
        else:
            p1_text = text_font.render(f"Player 1: {player1_selected['name']}", True, (0, 255, 0))

        if player2_selected is None:
            p2_text = text_font.render("Player 2: Select Character", True, (255, 255, 0))
        else:
            p2_text = text_font.render(f"Player 2: {player2_selected['name']}", True, (0, 255, 0))

        screen.blit(p1_text, (20, screenHeight - 150))
        screen.blit(p2_text, (screenWidth - p2_text.get_width() - 20, screenHeight - 150))

        # Start button
        if player1_selected and player2_selected and selected_background:
            start_text = text_font.render("START BATTLE", True, (0, 255, 0))
            start_rect = start_text.get_rect(center=(screenWidth // 2, screenHeight - 50))
            screen.blit(start_text, start_rect)
        else:
            start_text = text_font.render("Complete Selections", True, (128, 128, 128))
            start_rect = start_text.get_rect(center=(screenWidth // 2, screenHeight - 50))
            screen.blit(start_text, start_rect)

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None, None, None  # Exit game

            if event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = event.pos

                # Check character selection
                for rect, char in character_rects:
                    if rect.collidepoint(mouse_pos):
                        if player1_selected is None:
                            player1_selected = char
                            char['select_sound'].set_volume(char['select_volume'])  # Set the volume
                            char['select_sound'].play()  # Play the sound
                        elif player2_selected is None and char != player1_selected:
                            player2_selected = char
                            char['select_sound'].set_volume(char['select_volume'])  # Set the volume
                            char['select_sound'].play()  # Play the sound

                # Check background selection
                for rect, bg in background_rects:
                    if rect.collidepoint(mouse_pos):
                        selected_background = bg

                # Check start button
                if player1_selected and player2_selected and selected_background and start_rect.collidepoint(mouse_pos):
                    pygame.mixer.music.load("assets/audio/Epic Battle Music No Copyright Dragon Castle by Makaisymphony  .mp3")
                    pygame.mixer.music.set_volume(0.5)
                    pygame.mixer.music.play(-1, 0.0)  # Resume background music
                    return player1_selected, player2_selected, selected_background

    return None, None, None  # If loop breaks without selections


# Round timer initialization
ROUND_TIME = 120  # 120 seconds per round
round_timer = ROUND_TIME * 1000  # Convert to milliseconds
start_ticks = pygame.time.get_ticks()  # Record the start time

fighter_1_points = 0
fighter_2_points = 0

# Replace existing initialization code with this
# Modify the menu loop to include character selection
menu_running = True
while menu_running:
    start_button_rect, options_button_rect, quit_button_rect = draw_menu()
    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            menu_running = False
            run = False  # Ensure the game loop doesn't start
        if event.type == pygame.MOUSEBUTTONDOWN:
            if start_button_rect.collidepoint(event.pos):
                # Initialize selected values
                selected_chars = None  # Holds the selected characters for both players
                selected_bg = None     # Holds the selected background

                # Call the character and place selection function
                player1_selected, player2_selected, selected_bg = character_and_place_selection(screen, screenWidth, screenHeight)

                # Combine the selected characters into one list if both are chosen
                if player1_selected and player2_selected and selected_bg:
                    selected_chars = [player1_selected, player2_selected]

                    # Use the selected background
                    bgImage = pygame.image.load(selected_bg['path']).convert_alpha()
                    # Reset game state
                    fighter_1 = Fighter(
                        1,
                        FIGHTER_1_START_X,
                        FIGHTER_1_START_Y,
                        False,
                        [selected_chars[0]['size'], selected_chars[0]['scale'], selected_chars[0]['offset']],
                        pygame.image.load(selected_chars[0]['sheet']).convert_alpha(),
                        selected_chars[0]['animation_steps'],
                        selected_chars[0]['sound_fx'],  # Use character-specific sound effect
                        death,
                        selected_chars[0]['name']
                    )

                    fighter_2 = Fighter(
                        2,
                        FIGHTER_2_START_X,
                        FIGHTER_2_START_Y,
                        True,
                        [selected_chars[1]['size'], selected_chars[1]['scale'], selected_chars[1]['offset']],
                        pygame.image.load(selected_chars[1]['sheet']).convert_alpha(),
                        selected_chars[1]['animation_steps'],
                        selected_chars[1]['sound_fx'],  # Use character-specific sound effect
                        death,
                        selected_chars[1]['name']
                    )

                    
                    # Reset points and timer
                    reset_fighters()
                    fighter_1_points = 0
                    fighter_2_points = 0
                    start_ticks = pygame.time.get_ticks()

                    menu_running = False  # Exit menu
                else:
                    # If character selection is cancelled, stay in menu
                    continue
            elif options_button_rect.collidepoint(event.pos):
                options_menu()  # Go to options menu
            elif quit_button_rect.collidepoint(event.pos):
                pygame.quit()
                exit()

run = True
paused = False  # Track pause state

countdown()
while run:
    clock.tick(FPS)

    # Check if the main menu is triggered
    if paused:
        menu_running = True
        pause_time = pygame.time.get_ticks()  # Record when pause starts
        while menu_running:
            start_button_rect, options_button_rect, quit_button_rect = draw_menu()
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    menu_running = False
                    run = False
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if start_button_rect.collidepoint(event.pos):
                        menu_running = False  # Resume game
                        paused = False
                        start_ticks += pygame.time.get_ticks() - pause_time  # Adjust timer
                    elif options_button_rect.collidepoint(event.pos):
                        options_menu()  # Open options menu
                    elif quit_button_rect.collidepoint(event.pos):
                        pygame.quit()
                        exit()

        continue  # Skip the rest of the loop while in the menu

    elapsed_time = pygame.time.get_ticks() - start_ticks
    time_left = max(0, round_timer - elapsed_time) // 1000  # Time left in seconds

    drawBg()

    # Show player stats
    drawHealthBar(fighter_1.health, 20, 20)
    drawHealthBar(fighter_2.health, screenWidth - 430, 20)
    drawText("Player 1", namesFont, white, 20, 50)
    drawText("Player 2", namesFont, white, screenWidth - 155, 50)
    drawText(f"{time_left}", namesFont, red, screenWidth // 2 - 25, 20)
    drawText(f"P1 Points: {fighter_1_points}", namesFont, white, 20, 90)
    drawText(f"P2 Points: {fighter_2_points}", namesFont, white, screenWidth - 220, 90)

# Check for round end
    if time_left == 0 or not (fighter_1.alive and fighter_2.alive):
        if fighter_1.health > fighter_2.health:
            fighter_1_points += 1
        elif fighter_2.health > fighter_1.health:
            fighter_2_points += 1

        # Stop the current background music and play the tie music if the score is tied
        if fighter_1_points == fighter_2_points:
            # Stop the current background music (Epic Battle Music)
            pygame.mixer.music.stop()

            # Play the Luminous Sword sound as background
            tie_sound.play(loops=-1, maxtime=0)  # Loop the Luminous Sword sound indefinitely
        else:
            # If there's no tie, stop Luminous Sword sound and play Epic Battle Music
            tie_sound.stop()  # Stop the Luminous Sword sound

            if not pygame.mixer.music.get_busy():  # If music isn't playing already
                pygame.mixer.music.load("assets/audio/Epic Battle Music No Copyright Dragon Castle by Makaisymphony  .mp3")
                pygame.mixer.music.set_volume(0.5)
                pygame.mixer.music.play(-1, 0.0)  # Play Epic Battle Music indefinitely

        # Reset for the next round
        reset_fighters()
        start_ticks = pygame.time.get_ticks()  # Restart the timer

        # Skip countdown if game is over (3 points for any player)
        if fighter_1_points < 3 and fighter_2_points < 3:
            countdown()  # Countdown before the next round


    # Check for game winner
    if fighter_1_points == 3 or fighter_2_points == 3:
        winner = "Player 1" if fighter_1_points == 3 else "Player 2"
        drawText(f"{winner} Wins the Game!", namesFont, yellow, screenWidth // 2 - 150, screenHeight // 2 - 50)
        pygame.display.update()
        pygame.time.delay(6000)
        break

    # Move and update fighters
    fighter_1.move(screenWidth, screenHeight, screen, fighter_2)
    fighter_2.move(screenWidth, screenHeight, screen, fighter_1)

    if fighter_1.danger:
        drawText("Hala ka!", namesFont, white, screenWidth // 3 - 150, 50)  # Adjust the X position to be the same as Player 2
    if fighter_2.danger:
        drawText("Hala ka!", namesFont, white, screenWidth // 3 * 2 + 50, 50)  # Adjust the X position for Player 2 too


    fighter_1.update()
    fighter_2.update()
    fighter_1.draw(screen)
    fighter_2.draw(screen)

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:  # Press 'P' to pause
                paused = True

    pygame.display.update()

pygame.quit()