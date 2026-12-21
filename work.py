import pygame
from PIL import Image
import tkinter as tk
playlist = {
play=(
    pygame.mixer.init(frequency=16000) 
    pygame.mixer.music.load("almost monday - cant slow down.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy() == True:
        continue
)
play()

play2(
    pygame.mixer.init(frequency=16000) 
    pygame.mixer.music.load("Pass a Fist.mp3")
    pygame.mixer.music.play()
    cover = pygame.display.set_mode((500, 500))
    albumcover = pygame.transform.scale(pygame.image.load("Pass a Fist - Cover.jpg"), (500,500))
    while pygame.mixer.music.get_busy() == True:
        continue
)
play2() 


def play3(
    pygame.mixer.init(frequency=16000) 
    pygame.mixer.music.load("PICKLE AND PEANUT - INTRO.mp3")
    pygame.mixer.music.play()
    cover = pygame.display.set_mode((500, 500))
    albumcover = pygame.transform.scale(pygame.image.load("PICKLE AND PEANUT - Cover.webp"), (500,500))
    while pygame.mixer.music.get_busy() == True:
        continue
)
play3()
}