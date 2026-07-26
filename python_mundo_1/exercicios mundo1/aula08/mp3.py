import pygame

pygame.init()
pygame.mixer.init()

# Cria uma janela pequena
screen = pygame.display.set_mode((400, 300))
pygame.display.set_caption("Vem Cá")

pygame.mixer.music.load('C:/Users/karll/Music/vem_ca.mp3')
pygame.mixer.music.play()

running = True
while running and pygame.mixer.music.get_busy():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                pygame.mixer.music.stop()
                running = False
    
    pygame.display.flip()

pygame.quit()