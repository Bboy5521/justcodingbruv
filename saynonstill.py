import random, pyautogui, pgzrun

WIDTH, HEIGHT = pyautogui.size()
print(pyautogui.size())

ship = Actor("ship.png")
ship.pos = WIDTH / 2, HEIGHT-200
score=0
gamestate="start"
SPEED = 5 
enemies=[]
bullets=[]
def draw():
    screen.clear()
    ship.draw()
    for i in enemies:
        i.draw()
    for i in bullets:
        i.draw()
def update():
    #print(len(enemies))
    for i in bullets:
        i.y-=5
        if i.y<0:
            bullets.remove(i)
        for g in enemies:
            if i.colliderect(g):
                bullets.remove(i)
                enemies.remove(g)
    if ship.x<0:
        ship.x=WIDTH
    if ship.x>WIDTH:
        ship.x=0
    
    if keyboard.left:
        ship.x -= SPEED
    if keyboard.right:
        ship.x += SPEED
    for i in enemies:
        i.y+=5
        if i.colliderect(ship):
            enemies.remove(i)
        if i.y>HEIGHT:
            
            enemies.remove(i)
def on_key_down(key):
    if key==keys.SPACE:
        bullet= Actor("bullets")
        bullet.pos= ship.x,ship.y
        bullets.append(bullet)
def create_enemies():
    enemy= Actor("freiza")
    enemy.pos = random.randint(0,WIDTH),0
    enemies.append(enemy)
clock.schedule_interval(create_enemies,1.0)
pgzrun.go()