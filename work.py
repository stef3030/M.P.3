import pygame
def play():
    pygame.mixer.init(frequency=16000) 
    pygame.mixer.load("almost monday - cant slow down.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy() == True:
        continue

play()