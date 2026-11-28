"""Titik masuk game Bounce Ball.

Kerangka awal: membuka window Pygame dan menjalankan game loop kosong.
Tim Core & Physics melanjutkan dari sini (lihat docs/rencana-tim.md).
"""
import pygame

WIDTH, HEIGHT = 960, 540
FPS = 60


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Bounce Ball")
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        screen.fill((135, 206, 235))
        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()


if __name__ == "__main__":
    main()
