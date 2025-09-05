    import pygame

# Inicializando o Pygame
pygame.init()

# Definindo o tamanho da janela
WIDHT, HEIGHT  = 800, 600
screen pygame.display.set_mode(WIDHT, HEIGHT)
pygame.display.set_caption ("Janela Simples")

# Loop principal do jogo
running  =  True
while running:
          for event in pygame.event.get():
                if event.type ==" pygame.QUIT:
                       runnning  = False

         # Atualizar a tela
         pygame.display.flip()

# Finalizar o Pygame
pygame.quit()