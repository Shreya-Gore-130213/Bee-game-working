import pgzrun
from random import randint

# Game window
WIDTH = 600
HEIGHT = 500

# Game variables
score = 0
game_over = False

# Create actors
bee = Actor("bee")
bee.pos = (100, 100)

flower = Actor("flower")
flower.pos = (400, 400)


def draw():
    screen.blit("background", (0, 0))

    if not game_over:
        flower.draw()
        bee.draw()

        screen.draw.text(
            "Score: " + str(score),
            color="black",
            topleft=(10, 10)
        )
    else:
        screen.fill("pink")

        screen.draw.text(
            "Time's Up!",
            center=(WIDTH / 2, 150),
            fontsize=50,
            color="red"
        )

        screen.draw.text(
            "Final Score: " + str(score),
            center=(WIDTH / 2, 220),
            fontsize=40,
            color="black"
        )


def place_flower():
    flower.x = randint(70, WIDTH - 70)
    flower.y = randint(70, HEIGHT - 70)


def time_up():
    global game_over
    game_over = True


def update():
    global score

    # Don't allow movement after game ends
    if game_over:
        return

    # Move the bee
    if keyboard.left:
        bee.x -= 2

    if keyboard.right:
        bee.x += 2

    if keyboard.up:
        bee.y -= 2

    if keyboard.down:
        bee.y += 2

    # Check if bee touches flower
    if bee.colliderect(flower):
        score += 10
        place_flower()


# Game lasts for 60 seconds
clock.schedule(time_up, 60.0)

pgzrun.go()