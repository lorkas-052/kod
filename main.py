import cobrapad
import sdl2
import random 

karakter = None
yazi = None 
oyun_ekrani_acildi = False 
kuslar = []
altinlar = []
hiz = 0
yercekimi = 1
ziplama = -22
sayac = 0 
sayac2 = 0
sayac3 = 0
altin_sayisi = 0


cobrapad.open_screen(width=1100, height=2200, title="hello world")
cobrapad.open_audio()
button_ses = cobrapad.add.audio("button_sesi.mp3")
kanat_sesi = cobrapad.add.audio("audio_ab57d87e23.mp3")
altin_sesi = cobrapad.add.audio("coin_sesi.mp3")




def tikla(x, y):
    global hiz
    hiz = ziplama
    if oyun_ekrani_acildi == True:
    	cobrapad.play_audio(kanat_sesi,loops=0)

def oyun_ekrani():
    global karakter,yazi,oyun_bitti,sayac,oyun_ekrani_acildi,altin_sayisi,yazi1
    cobrapad.clearScreen()
    oyun_ekrani_acildi = True 
    cobrapad.play_audio(button_ses,loops=0)
    oyun_bitti = False
    sayac = 0
    cobrapad.add.background("arka_plan_resmi1.png")
    karakter = cobrapad.add.image("tavuk_karakter4.png")
    karakter.place(200, 800, 150, 150)
    yazi = cobrapad.display.text("GAME OVER",60,700,180,"red","font.ttf")
    kare1 = cobrapad.draw.Rect(40,10,60,30,"black")
    yazi1= cobrapad.display.text(f"{altin_sayisi}",45,10,30,"white","font.ttf")
    cobrapad.hide(yazi)
    cobrapad.onMouseClick(tikla)
    kuslar.clear()
    altinlar.clear()

def giris_ekrani():
    global oyun_ekrani_acildi
    cobrapad.clearScreen()
    oyun_ekrani_acildi = False
    cobrapad.screen.paint("green")
    kare = cobrapad.draw.Rect(390, 800, 300, 200, "red")
    cobrapad.buttonCreate(kare, onclick=oyun_ekrani)

giris_ekrani()

def bitis():
	game_over_sesi = cobrapad.add.audio("audio_5983c75eaf.mp3")
	cobrapad.play_audio(game_over_sesi,loops=0)
	geri_basla = cobrapad.draw.Rect(100,900,150,150,"green")
	menu_don = cobrapad.draw.Rect(800,900,150,150,"black")
	cobrapad.buttonCreate(geri_basla,onclick=oyun_ekrani)
	cobrapad.buttonCreate(menu_don,onclick=giris_ekrani)
	

oyun_bitti = False 

def kontrol():
    global hiz,karakter,oyun_bitti,yazi,dusman,sayac,sayac2,altin_sayisi,yazi1,sayac3
    if karakter is None or oyun_bitti:
        return
    hiz += yercekimi
    karakter.y += hiz
    sayac += 0.5
    sayac2 += 0.5 
    sayac3 += 0.5
    if karakter.y >= 1850:
    	hiz = 0
    	cobrapad.show(yazi)
    	oyun_bitti = True
    	bitis()
    if karakter.y <= -100:
    	hiz = 0
    	cobrapad.show(yazi)
    	oyun_bitti = True
    	bitis()
    if sayac >= 10:
    	if random.random() < 0.15:
    		y = random.randint(1,1800)
    		dusman = cobrapad.add.image("kus_resmi3.png")
    		dusman.place(1050,y,120,120)
    		dusman.moves(x=-10,y=0,speed=20)
    		kuslar.append(dusman)
    	sayac = 0
    if sayac2 >= 25:
    	if random.random() < 0.1:
    		y = random.randint(1,1800)
    		altin = cobrapad.add.image("coin.png")
    		altin.place(1050,y,140,140)
    		altin.moves(x=-10,y=0,speed=10)
    		altinlar.append(altin)
    	sayac2 = 0
    if sayac3 >= 10:
    	if random.random() < 0.18:
    		y = random.randint(1,1800)
    		dusman2 = cobrapad.add.image("kus3.png")
    		dusman2.place(1050,y,140,140)
    		dusman2.moves(x=-10,y=0,speed=25)
    	
    		kuslar.append(dusman2)
    	sayac3 = 0
    for nesne in altinlar[:]:
        if nesne.x < -200:
            cobrapad.delete(nesne)
            altinlar.remove(nesne)
        elif nesne.x <= -10:
        	cobrapad.delete(nesne)
        	altinlar.remove(nesne)
        elif cobrapad.collide(karakter, nesne):
        	
        	cobrapad.play_audio(altin_sesi,loops=0)
        	cobrapad.delete(nesne)
        	altinlar.remove(nesne)
        	altin_sayisi += 50
        	yazi1.text = f"{altin_sayisi}"
        	
        	
    		
    for kus in kuslar[:]:
        if kus.x < -200:
            cobrapad.delete(kus)
            kuslar.remove(kus)
        elif kus.x <= -10:
        	cobrapad.delete(kus)
        elif cobrapad.collide(karakter, kus):
            oyun_bitti = True
            cobrapad.show(yazi)
            bitis()
            for k in kuslar:
            	k.moves(x=0,y=0,speed=0)
     

cobrapad.run(kontrol)