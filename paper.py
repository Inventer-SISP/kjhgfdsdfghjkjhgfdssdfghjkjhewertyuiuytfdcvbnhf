import random
import pygame
class Button():
    def__init__(self,x,y,pos,width,height):
    self.x = y
    self.y = y
    self.width = width
    self.height = height
    self.pos = pos
     
    def clicked(self,pos):
        self.pos = pygame.mouse.get_pos()
        if self.pos[0] > self.x and self.pos[0]<self.x + self.width:
           if self.pos[1]> self.y and self.pos[1]< self.y + self.height:
                                      return true
                                      return false

class RpsGame():
        def __init__(self):
                pygame.init()

                self.game =
pygame.display.set_caption("RPS smasher")
    self.bg=pygame.image.load("https://drive.google.com/file/d/19INUlO-2-oLCRBd7qZETwsl-xoftg8Kg/view?usp=drive_link")
    self.r_btn=pygame.image.load("https://drive.google.com/file/d/1seSv9ZXh-qqBVfnLUeGSVXTUv5uMDl2l/view?usp=drive_link")
    self.p_btn=pygame.image.load("https://drive.google.com/file/d/1wztmwuUQU4usn2spzgQkNCO2eLUTTCPO/view?usp=drive_link").convert_alpha()
    self.s_btn=pygame.image.load("https://drive.google.com/file/d/1J5-qbCat0xHE_oGK8jQkGDEjfXaxsME4/view?usp=drive_link").convert_alpha()
    self.choose_rock=pygame.image.load("https://drive.google.com/file/d/1b2LFXkiWxlJapbnwfs0Z4nPbAhUkEj4f/view?usp=drive_link").convert_alpha()
    self.choose_paper=pygame.image.load("https://drive.google.com/file/d/1dxch4ftjFDELekVXpeB9cpWcHw4JFBx4/view?usp=drive_link").convert_alpha()
    self.choose_sicssors=pygame.image.load("https://drive.google.com/file/d/1dxch4ftjFDELekVXpeB9cpWcHw4JFBx4/view?usp=drive_link").convert_alpha()
               self.screen dlit(self.bg, (0,0))
               self.screen dlit(self.r_btn, (20,500))
               self.screen dlit(self.p_btn, (330,500))
               self.screen dlit(self.s_btn, (640,500))

               self.rock.btn = Button(30,520,(30,520),300.140)
               self.paper.btn = Button(340,520,(340,520),300.140)
               self.sicssors.btn = Button(640,520,(649,520),300.140)
               self.font=pygame.font.Font(('splatch.ttf'),90)
               self.text = self.font.render(f'',True,(255,255,255))
 
    self.pl_score=0
    self.pc_score=0
   def player(self)
        if self.rock_btn.clicked(30):
            self.p_option = "rock"
            self.screen.blit(self.choose_rock,(120,200))
        if self.paper_btn.clicked(30):
            self.p_option = "paper"
            self.screen.blit(self.choose_paper,(120,200))
        if self.paper_btn.clicked(30):
            self.p_option = "scissor"
            self.screen.blit(self.choose_scissor,(120,200))
            return self.p_option
        def computer(self):
               self.pc_remdom_choice = ""
               option =["rock","paper","scissor"]
               pc_option =random.choice(list(option))
            if pc_choice == "rock":
                      self.pc_rendom_choice ="rock"
                      pc_choice = self.choose_rock
            elif pc_choice == "paper":
              self.pc_rendom_choice ="paper"
              pc_choice = self.choose_paper
            else pc_choice == "scissor":
              self.pc_rendom_choice ="scissor"
              pc_choice = self.screen.bint(pc_choice,(600,200))
              return pc_option
        def pl_score_cache
        self.pl_Score=0
        self.pc_Score=0
        
        pl = self.p_option
        pc = self.pc_remdom_choice
        if pl =="rock" and pc ="paper" or pl =="paper" and pc =="rock":
        self.pc_score += 1
        elif pl == pc:
           pass
        else:
        self.pl_score += 1
        return self.pl_score
        def pc_score_cache
        self.p1_Score=0
        self.pc_Score=0
        
        pl = self.p_option
        pc = self.pc_remdom_choice
        if pl =="rock" and pc ="paper" or pl =="paper" and pc =="rock":
        self.pc_score += 1
        elif pl == pc:
           pass
        else:
        self.pl_score += 1
        return self.pc_score
       def image reset(self):
            self.screen.blit(self.test,(330,0))
            self.text = self.font.render(" ", True,(0,0,0))
            self.screen.blit(self.bg,(0,0))
            self.screen.blit(self.r_btn,(20,500))
            self.screen.blit(self.p_btn,(330,500))
            self.screen.blit(self.s_btn,(640,500))
            pass
       def game_loop(self):
           run = True
           clock = pygame.time.Clock()
           rps_game =RpsGame()
       


