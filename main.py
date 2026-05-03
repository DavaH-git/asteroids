import pygame
import sys
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FONT_SIZE, TEXT_COLOR, SCORE_X, SCORE_Y, TIME_X, TIME_Y
from logger import log_state, log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

def draw_ui(screen, font, score, elapsed_time):
    minutes = int(elapsed_time // 60)
    seconds = int(elapsed_time % 60)
    time_str = f"Time: {minutes}:{seconds:02d}"
    time_surface = font.render(time_str, True, TEXT_COLOR)
    screen.blit(time_surface, (TIME_X, TIME_Y))
    score_str = f"Score: {score}"
    score_surface = font.render(score_str, True, TEXT_COLOR)
    screen.blit(score_surface, (SCORE_X, SCORE_Y))

def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    score = 0
    elapsed_time = 0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Player.containers = (updatable, drawable)
    Shot.containers =(shots, updatable, drawable)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()
    font = pygame.font.SysFont("monospace", FONT_SIZE)

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable.update(dt)

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()
                    score += 1

        screen.fill("black")
        
        for thing in drawable:
            thing.draw(screen)

        draw_ui(screen, font, score, elapsed_time)
        pygame.display.flip()
        elapsed_time += dt
        dt = clock.tick(60) / 1000
        

if __name__ == "__main__":
    main()
