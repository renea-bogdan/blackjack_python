import pygame
import random
pygame.init()

SCREEN_WIDTH = 1920
SCREEN_HEIGHT = 1080;

FONT_MESAJ = pygame.font.SysFont("Arial", 48, bold=True)
FONT_SCOR = pygame.font.SysFont("Arial", 24)

screen = pygame.display.set_mode ((SCREEN_WIDTH, SCREEN_HEIGHT))

RANGURI = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
SUITE = ["R", "P", "C", "T"]
VALORI_BJ = {
    "A": 11, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6,
    "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 10, "Q": 10, "K": 10
}

class Carte:
    def __init__(self, rang, suita, intoarsa=False):
        self.rang = rang
        self.suita = suita
        self.intoarsa = intoarsa

        # încarcă sprite-ul
        self.image = pygame.image.load(f"assets2/cards/{rang}{suita}.png").convert_alpha()
        self.back_image = pygame.image.load("assets2/cards/BACK.png").convert_alpha()

    def get_valoare(self):
        return VALORI_BJ[self.rang]

    def draw(self, screen, pos):
        if self.intoarsa:
            screen.blit(self.back_image, pos)
        else:
            screen.blit(self.image, pos)

class Pachet:
    def __init__(self):
        self.carti = []  # Lista goală în care vor fi stocate obiectele Carte
        self.creeaza_pachet()
        self.amesteca()

    def creeaza_pachet(self):
        for suita in SUITE:
            for rang in RANGURI:
                self.carti.append(Carte(rang, suita)) #ia argumentul din paranteze si il adauga la sfarsitul listei la care este atasata
        
        # Odată finalizata bucla, self.carti va conține exact 52 de obiecte Carte

    def amesteca(self):
        random.shuffle(self.carti)

    def extrage_carte(self):
        if self.carti:
            return self.carti.pop()
        return None

class Mana:
    def __init__(self):
        self.carti = []  
        self.valoare = 0 
        self.nr_asi = 0  

    def adauga_carte(self, carte):
        self.carti.append(carte)

        if carte.rang == 'A':
            self.nr_asi += 1
            
        self.calculeaza_valoare()

    def calculeaza_valoare(self):
        valoare_totala = 0
        for carte in self.carti:
            valoare_totala += carte.get_valoare()

        while valoare_totala > 21 and self.nr_asi > 0: #Problema asului cu dubla valoare
            valoare_totala -= 10
            self.nr_asi -= 1
        
        self.valoare = valoare_totala

    def afiseaza_carti(self, screen, pozitie_start, este_dealer=False):
        offset_x = 0
        for i, carte in enumerate(self.carti):
            
            carte_intoarsa = carte.intoarsa
            if este_dealer and i == 0 and carte.intoarsa:
                pass 
            elif este_dealer and i == 0 and not carte.intoarsa:
                pass
            pos_carte = (pozitie_start[0] + offset_x, pozitie_start[1])
            
            carte.draw(screen, pos_carte)
            
            offset_x += 70 # Distanța dintre cărți

def afiseaza_text(text, font, culoare, x, y):
    imagine_text = font.render(text, True, culoare)
    screen.blit(imagine_text, (x, y))

def castigator():
    if mana_jucator.valoare > 21:
        mesaj_final = "BUST! AI PIERDUT!"
        afiseaza_text(mesaj_final, FONT_MESAJ, (255, 215, 0), 250, 280)
    elif mana_dealer.valoare > 21:
        mesaj_final = "DEALER BUST! AI CÂȘTIGAT!"
        afiseaza_text(mesaj_final, FONT_MESAJ, (255, 215, 0), 250, 280)
    elif mana_jucator.valoare > mana_dealer.valoare:
        mesaj_final = "AI CÂȘTIGAT!"
        afiseaza_text(mesaj_final, FONT_MESAJ, (255, 215, 0), 250, 280)
    elif mana_jucator.valoare < mana_dealer.valoare:
        mesaj_final = "DEALERUL A CÂȘTIGAT!"
        afiseaza_text(mesaj_final, FONT_MESAJ, (255, 215, 0), 250, 280)
    else:
        mesaj_final = "EGALITATE (PUSH)!"
        afiseaza_text(mesaj_final, FONT_MESAJ, (255, 215, 0), 250, 280)

def extragere():
    mana_jucator.adauga_carte(pachet.extrage_carte())
    mana_jucator.adauga_carte(pachet.extrage_carte())
    carte_ascunsa = pachet.extrage_carte()
    carte_ascunsa.intoarsa = True
    mana_dealer.adauga_carte(carte_ascunsa)
    mana_dealer.adauga_carte(pachet.extrage_carte())

pachet = Pachet();
mana_jucator = Mana();
mana_dealer = Mana();

extragere()


#print(f"Scor Jucător (inițial): {mana_jucator.valoare}")
# Scor Dealerul ar trebui să afișeze doar valoarea cărții vizibile + '?'. Vom afișa momentan doar valoarea reală
#print(f"Scor Dealer (inițial): {mana_dealer.valoare}")

POZ_DEALER = (1300, 50)
POZ_JUCATOR = (50, 550)

# Fonturi (asigură-te că ai asta)
font_butoane = pygame.font.SysFont("Arial", 30, bold=True)

# Definim butoanele ca Rect-uri
buton_hit_rect = pygame.Rect(100, 900, 200, 80)
buton_stand_rect = pygame.Rect(350, 900, 200, 80)
button_reset_rect = pygame.Rect(550, 900, 200, 80)

# Variabile de stare a jocului
game_over = False
mesaj_final= ""
run = True;


while (run):

    screen.fill((0, 100, 0)) #verde
    afiseaza_text(f"Scor Jucător: {mana_jucator.valoare}", FONT_SCOR, (255, 255, 255), 50, 180)

    mana_dealer.afiseaza_carti(screen, POZ_DEALER, este_dealer=True)
    mana_jucator.afiseaza_carti(screen, POZ_JUCATOR)

    if not game_over:
        # Buton HIT
        pygame.draw.rect(screen, (200, 0, 0), buton_hit_rect, border_radius=10)
        text_hit = font_butoane.render("HIT", True, (255, 255, 255))
        screen.blit(text_hit, (buton_hit_rect.x + 70, buton_hit_rect.y + 20))

        # Buton STAND
        pygame.draw.rect(screen, (0, 0, 200), buton_stand_rect, border_radius=10)
        text_stand = font_butoane.render("STAND", True, (255, 255, 255))
        screen.blit(text_stand, (buton_stand_rect.x + 50, buton_stand_rect.y + 20))
    else:
        # Dacă jocul e gata, arătăm toate cărțile dealerului
        for carte in mana_dealer.carti:
            carte.intoarsa = False
   
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        
        # Detectăm click-ul doar dacă jocul nu s-a terminat
        if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
            # HIT
            if buton_hit_rect.collidepoint(event.pos):
                mana_jucator.adauga_carte(pachet.extrage_carte())
                if mana_jucator.valoare > 21:
                    #print("Bust! Ai pierdut.")
                    game_over = True
            
            # STAND
            if buton_stand_rect.collidepoint(event.pos):
                game_over = True
                for carte in mana_dealer.carti:
                    carte.intoarsa = False
                
                while mana_dealer.valoare < 17:
                    mana_dealer.adauga_carte(pachet.extrage_carte())
    if game_over:
        afiseaza_text(f"Scor Dealer: {mana_dealer.valoare}", FONT_SCOR, (255, 255, 255), 50, 210)
        castigator();

        pygame.draw.rect(screen, (200, 0, 0), button_reset_rect, border_radius=10)
        text_reset = font_butoane.render("RESET", True, (255, 255, 255))
        if event.type == pygame.MOUSEBUTTONDOWN:
            # RESET
            if button_reset_rect.collidepoint(event.pos):
                game_over= False
                run= True
                pachet = Pachet()
                mana_jucator = Mana()
                mana_dealer = Mana()
                extragere()
        screen.blit(text_reset, (button_reset_rect.x + 30, button_reset_rect.y + 20))


    pygame.display.update()    

pygame.quit()


