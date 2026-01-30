import pygame, random, sys

pygame.init()

HEIGHT = 500
WIDTH = 500

screen = pygame.display.set_mode((500,500))

bg = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Bee and flower/images/background.png")
bg = pygame.transform.scale(bg,(WIDTH,HEIGHT))
screen.blit(bg,(0,0))

pygame.display.update()

class Player(pygame.sprite.Sprite):
   def __init__(self):
       super().__init__()
       self.image = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Bee and flower/images/bee.png")
       self.image = pygame.transform.scale(self.image,(100,100))
       self.rect = self.image.get_rect()
       
   def update(self,pressed_keys):
      
      if pressed_keys[pygame.K_w]:
         self.rect.move_ip(0,-5)
         
      if pressed_keys[pygame.K_s]:
         self.rect.move_ip(0,5)
         
      if pressed_keys[pygame.K_a]:
         self.rect.move_ip(-5,0)
         
      if pressed_keys[pygame.K_d]:
         self.rect.move_ip(5,0)

      if self.rect.left < 0:
         self.rect.left = 0

      if self.rect.right > 500:
         self.rect.right = 500
         
      if self.rect.top < 0:
         self.rect.top = 0

player = Player()

while True:
   for event in pygame.event.get():
      if event.type == pygame.QUIT:
         pygame.quit()
         exit(0)

   pressed_keys = pygame.key.get_pressed()
   player.update(pressed_keys)

   screen.blit(bg, (0, 0))
   screen.blit(player.image, player.rect)
   pygame.display.update()

gameover = False

class flower(pygame.sprite.Sprite):
   def __init__(self):
       super().__init__()
       self.image = pygame.image.load("/Users/amritanitin/Desktop/propython game developer/Bee and flower/images/flower.png")
       self.image = pygame.transform.scale(self.image,(100,100))
       self.rect = self.image.get_rect()


if player.rect.colliderect(flower):
   flower.x = random.randint(50, 450)
   flower.y = random.randint(50, 450)
   score += 20

screen.blit(bg, (0, 0))
screen.blit(player.image, player.rect)
screen.blit(flower_img, flower)
   
font = pygame.font.SysFont(None, 36)
text = font.render("Score = " + str(score), True, (0,0,0))
screen.blit(text, (10,10))

pygame.display.update()




