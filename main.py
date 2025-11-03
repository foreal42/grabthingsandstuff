import pygame as pg

pg.init()

fps = 120
clock = pg.time.Clock()
display = pg.display.set_mode((700, 500))

class Player:
    def __init__(self):
        self.rect = pg.FRect(50, 50, 50, 50)
        self.velocity = 0
        self.xvelocity = 0
        self.canjump = False
        self.fat = True

    def update(self):
        self.rect.x += self.xvelocity * dt
        self.rect.y += self.velocity * dt
        self.velocity += 1600 * dt
        self.xvelocity /= 6 ** dt
        if pg.key.get_just_pressed()[pg.K_SPACE] and self.canjump == True:
            self.velocity -= 90700 * dt
            self.canjump = False
        if pg.key.get_pressed()[pg.K_d]:
            self.xvelocity += 1700 * dt
        if pg.key.get_pressed()[pg.K_a]:
            self.xvelocity -= 1700 * dt

    def render(self):
        pg.draw.rect(display, (255, 255, 255), self.rect)

class Platform:
    def __init__(self, pos):
        self.rect = pg.FRect(pos)

    def update(self, player, obbject):
        if self.rect.colliderect(obbject):
            obbject.rect.bottom = self.rect.top
            obbject.velocity = 0

        if self.rect.colliderect(player):
            if player.fat == True:
                self.rect.top = player.rect.bottom 
                player.velocity = 0
                player.canjump = True
            elif player.fat == False:
                player.rect.bottom = self.rect.top 
                player.velocity = 0
                player.canjump = True

    def render(self):
        pg.draw.rect(display, (0, 255, 0), self.rect)

class Obbject:
    def __init__(self):
        self.rect = pg.FRect(50, 50, 50, 50)
        self.xvelocity = 0
        self.velocity = 0

    def update(self):
        self.rect.x += self.xvelocity * dt
        self.rect.y += self.velocity * dt
        self.velocity += 1600 * dt

        self.updatedmousepos = pg.mouse.get_pos()
        self.updatedmouse = pg.mouse.get_pressed()
        self.boxleft = self.rect.centerx - 25
        self.boxright = self.rect.centerx + 25
        self.boxtop = self.rect.centery - 25
        self.boxbottom = self.rect.centery + 25

        if self.updatedmouse[0] and self.updatedmousepos[0] > self.boxleft and self.updatedmousepos[0] < self.boxright and self.updatedmousepos[1] > self.boxtop and self.updatedmousepos[1] < self.boxbottom:
            print("in area of effect")
            self.rect.centery = self.updatedmousepos[1]
            self.rect.centerx = self.updatedmousepos[0]
            self.xvelocity = 0
            self.velocity = 0

    def render(self):
        pg.draw.rect(display, (255, 0, 0), self.rect)

platform = []

for _ in range(1):
    platform.append(Platform((50, 400, 600, 50)))

player = Player()
object = Obbject()

run = True
while run:
    dt = clock.tick(fps) * 0.001
    display.fill((0,0,0))

    player.update()
    player.render()

    object.update()
    object.render()

    for platforms in platform:
        platforms.update(player, object)
        platforms.render()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            run = False

    pg.display.update()