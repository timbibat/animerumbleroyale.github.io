import pygame

class Fighter:
    def __init__(self, player, x, y, flip, data, sprite_sheet, animation_steps, sound, death_scream, character):
        self.player = player
        self.size = data[0]
        self.imageScale = data[1]
        self.offset = data[2]
        self.flip = flip
        self.character = character  # Store the selected character (Warrior or Wizard)
        self.animationList = self.loadImages(sprite_sheet, animation_steps)
        self.action = 0
        self.frameIndex = 0
        self.image = self.animationList[self.action][self.frameIndex]
        self.updateTime = pygame.time.get_ticks()
        self.rect = pygame.Rect((x, y, 80, 100))
        self.velY = 0
        self.running = False
        self.jump = False
        self.attacking = False
        self.attackType = 0
        self.attackCooldown = 0
        self.attackSound = sound
        self.deathSound = death_scream
        self.hit = False
        self.scream = False
        self.health = 100
        self.alive = True
        self.danger = False

    def loadImages(self, sprite_sheet, animation_steps):
        # Extract images from the sprite sheet
        animation_list = []
        for y, animation in enumerate(animation_steps):
            temp_img_list = []
            for x in range(animation):
                temp_img = sprite_sheet.subsurface(
                    x * self.size, y * self.size, self.size, self.size
                )
                temp_img = pygame.transform.scale(
                    temp_img, (self.size * self.imageScale, self.size * self.imageScale)
                )
                temp_img_list.append(temp_img)
            animation_list.append(temp_img_list)
        return animation_list

    def move(self, screenWidth, screenHeight, surface, target):
        speed = 10
        gravity = 2
        dx = 0
        dy = 0
        self.running = False

        key = pygame.key.get_pressed()

        if not self.attacking and self.alive:
            if self.player == 1:
                if key[pygame.K_a]:
                    dx = -speed
                    self.running = True
                if key[pygame.K_d]:
                    dx = speed
                    self.running = True
                if key[pygame.K_w] and not self.jump:
                    self.velY = -25
                    self.jump = True
                # Only allow V key (first skill) if character is not Zenitsu
                if (key[pygame.K_v] and self.character != "Zenitsu") or key[pygame.K_b]:
                    self.attack(surface, target)
                    # Set attackType only if the attack is actually performed
                    if key[pygame.K_v] and self.character != "Zenitsu":
                        self.attackType = 1
                    elif key[pygame.K_b]:
                        self.attackType = 2

            if self.player == 2:
                if key[pygame.K_LEFT]:
                    dx = -speed
                    self.running = True
                if key[pygame.K_RIGHT]:
                    dx = speed
                    self.running = True
                if key[pygame.K_UP] and not self.jump:
                    self.velY = -25
                    self.jump = True
                # Only allow K key (first skill) if character is not Zenitsu
                if (key[pygame.K_k] and self.character != "Zenitsu") or key[pygame.K_l]:
                    self.attack(surface, target)
                    # Set attackType only if the attack is actually performed
                    if key[pygame.K_k] and self.character != "Zenitsu":
                        self.attackType = 1
                    elif key[pygame.K_l]:
                        self.attackType = 2

        # Apply gravity
        self.velY += gravity
        dy += self.velY

        # Screen boundaries
        if self.rect.left + dx < 0:
            dx = 0
        if self.rect.right + dx > screenWidth:
            dx = 0
        if self.rect.bottom + dy > screenHeight - 110:
            self.velY = 0
            self.jump = False
            dy = 0

        # Set flip based on opponent position
        self.flip = target.rect.centerx < self.rect.centerx

        # Decrease attack cooldown
        if self.attackCooldown > 0:
            self.attackCooldown -= 1

        # Update position
        self.rect.x += dx
        self.rect.y += dy

    def update(self):
        if self.health <= 0:
            self.health = 0
            if not self.scream:
                self.deathSound.play()
                self.scream = True
            self.alive = False
            self.updateAction(6)  # Death
        elif self.hit:
            self.updateAction(5)  # Hit
        elif self.attacking:
            self.updateAction(3 if self.attackType == 1 else 4)  # Attack
        elif self.jump:
            self.updateAction(2)  # Jump
        elif self.running:
            self.updateAction(1)  # Run
        else:
            self.updateAction(0)  # Idle

        # Update danger flag
        self.danger = self.health < 30

        # Animation cooldown
        animationCooldown = 50
        self.image = self.animationList[self.action][self.frameIndex]

        # Handle animation timing
        if pygame.time.get_ticks() - self.updateTime > animationCooldown:
            self.frameIndex += 1
            self.updateTime = pygame.time.get_ticks()

        # Loop or freeze animation
        if self.frameIndex >= len(self.animationList[self.action]):
            if not self.alive:
                self.frameIndex = len(self.animationList[self.action]) - 1
            else:
                self.frameIndex = 0
                if self.action in [3, 4]:  # Attack
                    self.attacking = False
                    self.attackCooldown = 20
                if self.action == 5:  # Hit
                    self.hit = False

    def attack(self, surface, target):
        """Handle the attack logic for the selected character (Warrior or Wizard)."""
        if self.attackCooldown == 0:
            self.attacking = True
            self.attackSound.play()

            # Define fixed attack width and height for Warrior and Wizard
            if self.character == "Warrior":  # If character is Warrior
                attackWidth = 200  # Fixed width for Warrior's attack
                attackHeight = 50  # Fixed height for Warrior's attack
            elif self.character == "Wizard":  # If character is Wizard
                attackWidth = 200  # Fixed width for Wizard's attack
                attackHeight = 60  # Fixed height for Wizard's attack
            elif self.character == "Tanjiro":  # If character is Tanjiro
                attackWidth = 180  # Fixed width for Wizard's attack
                attackHeight = 60  # Fixed height for Wizard's attack
            elif self.character == "Zenitsu":  # If character is Zenitsu
                attackWidth = 200  # Fixed width for Wizard's attack
                attackHeight = 60  # Fixed height for Wizard's attack
            elif self.character == "Inosuke":  # If character is Inosuke
                attackWidth = 180  # Fixed width for Wizard's attack
                attackHeight = 60  # Fixed height for Wizard's attack
            else:
                attackWidth = 200  # Default attack width
                attackHeight = 50  # Default attack height

            # Adjust the attack hitbox position based on the character's facing direction (flip)
            attackX = self.rect.centerx - (attackWidth * self.flip)
            attackY = self.rect.y

            # Define the attack hitbox based on calculated width and height
            attacking_rect = pygame.Rect(
                attackX,
                attackY,
                attackWidth,
                attackHeight
            )

            # Check for collision with target
            if attacking_rect.colliderect(target.rect):
                target.health -= 10
                target.hit = True

    def updateAction(self, newAction):
        if newAction != self.action:
            self.action = newAction
            self.frameIndex = 0
            self.updateTime = pygame.time.get_ticks()

    def draw(self, surface):
        img = pygame.transform.flip(self.image, self.flip, False)
        surface.blit(
            img,
            (
                self.rect.x - (self.offset[0] * self.imageScale),
                self.rect.y - (self.offset[1] * self.imageScale),
            ),
        )