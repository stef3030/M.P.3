import pygame
import tkinter as tk
from PIL import Image

def play():
    pygame.mixer.load("almost monday-cant slow down.mp3")
    pygame.mixer.image.load("Almost_Monday_-_Can't_Slow_Down.png")
    pygame.mixer.innit(frequency=16000)
    pygame.mixer.image.open("Almost_Monday_-_Can't_Slow_Down.png")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy() == True:
        continue
