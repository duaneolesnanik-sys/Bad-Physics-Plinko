import pygame, math, random, time

pygame.init()
screen = pygame.display.set_mode((1000,1300))
pygame.display.set_caption("Bad-Physics Plinko")

#----------Variables----------
def text(font: tuple, color: str, center: tuple, text: str, text_list: list):
    font1 = pygame.font.SysFont(*font)
    text1 = font1.render(text, True, color)
    textbox1 = text1.get_rect()
    textbox1.center = center
    text_list += [(text1, textbox1)]

if True:
    x_pos = 500
    y_pos = 60
    size = 20

    deg  = 180
    speed = 0.3

    peg_placement = 3

    if peg_placement == 1:
        pegs = [(166,150), (333, 150), (499, 150), (666, 150), (833, 150)]
        pegs += [(142, 300), (285,300), (428, 300), (572, 300), (715, 300), (858, 300)]
        pegs += [(166,450), (333, 450), (499, 450), (666, 450), (833, 450)]
        pegs += [(142, 600), (285,600), (428, 600), (572, 600), (715, 600), (858, 600)]
        pegs += [(166,750), (333, 750), (499, 750), (666, 750), (833, 750)]
        pegs += [(142, 900), (285,900), (428, 900), (572, 900), (715, 900), (858, 900)]
        pegs += [(166,1050), (333, 1050), (499, 1050), (666, 1050), (833, 1050)]
        pegs = [(spot[0], spot[1]+40) for spot in pegs]
    elif peg_placement == 2:
        pegs = [(random.randint(35,965), random.randint(190, 1050)) for x in range(100)]
    elif peg_placement == 3:
        pegs = []
        for i in range(3, 50, 6):
            pegs += [(20*i+random.randint(-55,55), x*5) for x in range(40,220,20)]


    grav = False
    wait_time = 1.5
    consec = 0

    font = pygame.font.SysFont("freesanbold.ttf", 170)
    text1 = font.render("Press B to drop", True, "white")
    textbox1 = text1.get_rect()
    textbox1.center = (500, 650)

    #----------Score Slots----------
    pegs += [(x,1130) for x in [190, 390, 590, 790]]
    score_walls = [(x,1130,20,170) for x in [180, 380, 580, 780]]
    slots = []
    for slot in [1,2,3,4,5]:
        text(("freesanbold.ttf", 170), "white", (slot*200-110, 1200), str(slot), slots)
    #-------------------------------

    #----------Settings----------
    font = "freesanbol.ttf"
    texts = []
    text((font, 30), "white", (930, 20), "S for settings", texts)
    text((font, 30), "white", (60, 20), "R to restart", texts)
    settings = False
    sliders = [([1060, False],(1100, 100, 300, 20),[20, 250, 0]),
               ([1560, False], (1600, 100, 300, 20), [10,60, 10])]
    #----------------------------
#-----------------------------

#----------Functions----------
if True:
    def movement(deg, speed):
        """Returns x & y change based on degree of movement and speed"""
        if deg == 0 or deg == 180:
            x = 0
            y = speed * ((deg/90)-1)
        elif deg == 90 or deg == -90:
            y = 0
            x = speed * ((deg/90))
        elif deg > 90 or deg < -90:
            deg1 = (180*(deg/abs(deg)))-deg
            y = speed * math.cos(math.radians(deg1))
            x = speed *math.sin(math.radians(deg1))
        else: 
            y = -speed * math.cos(math.radians(deg))
            x = speed *math.sin(math.radians(deg))
        return x, y

    def nz(x):
        """If x is 0, returns 1, else returns x"""
        return 1-(math.ceil(abs(x)/(abs(x)+1))) + x

    def sg(x):
        """Returns +1 or -1 based off of x"""
        return (nz(x)/abs(nz(x)))

    def contact(c1x,c1y,c1r,c2x,c2y,c2r):
        """Returns a boolean value of whether or not two balls are touching"""
        if math.floor(math.sqrt((c1x-c2x)**2 + (c1y-c2y)**2)) <= c1r+c2r:
            return True
        return False

    def bounce(deg,c1x,c2x,c1y,c2y):
            """Returns the sendoff degree when the ball bounces off of a peg"""
            if c1x == c2x:
                deg = ((180*sg(deg))-deg) 
            elif c1y == c2y:
                deg = -deg
            elif c1y < c2y :
                hit_ang = math.degrees(math.atan((c2x-c1x)/(c2y-c1y))) 
                deg = deg + hit_ang
                deg = 180 - deg - hit_ang
            elif c2y < c1y:
                hit_ang = math.degrees(math.atan((c1x-c2x)/(c1y-c2y))) 
                deg = deg + hit_ang
                deg = 180 - deg - hit_ang
            return deg

    def gravity(deg, speed):
        speed_change = 0.9999682
        speed_build_up = 1.000183
        deg_change = 0.99937
        flip_deg = 180*sg(deg) - deg 
        new_deg = flip_deg*0.998969
        flip_new_deg = 180*sg(new_deg) - new_deg if deg != 0 else 0
        if -0.5<deg<0.5:
            new_speed = (speed * (speed_change)**30)
            if speed < 0.07:
                flip_new_deg = -180
                new_speed = 0.15
        elif abs(deg) <= 90:
            new_speed = speed * speed_change
        elif abs(deg) > 90:
            new_speed = speed * (2-speed_change) * speed_build_up
            if new_speed > 0.52:
                new_speed = 0.52
        return flip_new_deg, new_speed

    def speed_loss_bounce(speed):
        return (speed * 0.957) if abs(deg) < 177 else speed * 0.4

    def side_contact(rect, x, y, size, tol):
        return (rect[0]+rect[2]+0.5 >= x-size >= rect[0]+rect[2] or rect[0]-0.5 <= x+size <= rect[0]) and rect[1]-tol < y < rect[1]+rect[3]+tol

    def vert_contact(rect, x, y, size, tol):
        return (rect[1]+rect[3]+0.5 >= y-size >= rect[1]+rect[3] or rect[1]-0.5 <= y+size <= rect[1]) and rect[0]-tol < x < rect[0]+rect[2]+tol

    def in_area(x, y, size):
        out = x-size <0 or x+size >1000 or y-size <0 or y+size > 140
        return not out
#-----------------------------

#----------Game Loop----------
running = True
drag = False
while running:
    #----------Pygame----------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not grav:
            if event.type == pygame.MOUSEBUTTONDOWN and math.sqrt((x_pos-event.pos[0])**2 + (y_pos-event.pos[1])**2) < size:
                drag = True
            elif event.type == pygame.MOUSEBUTTONUP:
                drag = False
                for slider in sliders:
                    slider[0][1] = False
            elif event.type == pygame.MOUSEMOTION and drag and in_area(event.pos[0], event.pos[1], size):
                x_pos, y_pos = event.pos
            elif pygame.key.get_just_released()[pygame.K_s]:
                screen = pygame.display.set_mode((1000, 1300) if settings else (2000, 1300))
                settings = not settings
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for slider in sliders:
                    if slider[0][0] < event.pos[0] < slider[0][0]+80 and slider[1][1]-slider[1][3] < event.pos[1] < slider[1][1]-slider[1][3]+60:
                        slider[0][1] = True
            elif event.type == pygame.MOUSEMOTION:
                for ind, slider in enumerate(sliders):
                    if slider[0][1]:
                        slider[0][0] = event.pos[0] - 40 if slider[1][0] <= event.pos[0] <= slider[1][0]+slider[1][2] else (slider[1][0]-40 if event.pos[0] < slider[1][0] else slider[1][0]+slider[1][2]-40)
                        slider[2][2] = int(((slider[0][0]+40-slider[1][0])/slider[1][2] * (slider[2][1]-slider[2][0]) + slider[2][0])//1)
                        if ind == 0:
                            pegs = [(random.randint(35,965), random.randint(190, 1050)) for x in range(slider[2][2])]
                            pegs += [(x,1130) for x in [190, 390, 590, 790]]
                        elif ind == 1:
                            size = slider[2][2]



        if pygame.key.get_pressed()[pygame.K_b]:
            grav = True
            screen = pygame.display.set_mode((1000,1300))
        elif pygame.key.get_pressed()[pygame.K_r]:
            grav = False
            x_pos = 500
            y_pos = 60
            deg  = 180
            speed = 0.3

    #--------------------------

    #----------Movement----------
    if grav:
        x_change, y_change = movement(deg, speed)
        x_pos += x_change
        y_pos += y_change
        if speed <= 0.0001 and y_pos < 1290-size:
            speed, deg = (random.randint(3,7))*0.1, deg*-1
            time.sleep(wait_time)
            wait_time *= 0.4
            pygame.draw.rect(screen, "red", (0, 0, 1000, 1300))
            time.sleep(0.02)
            consec += 1
            if consec >= 15:
                x_pos += (random.randint(0,1)*2-1)*50
                y_pos += (random.randint(0,1)*2-1)*50
                if x_pos >= 1000-size:
                    x_pos -= 200
                elif x_pos <= size:
                    x_pos += 200
                if y_pos >= 1000-size:
                    y_pos -= 200
                elif y_pos <= size:
                    y_pos += 200
                wait_time = 1.5
                consec = 0
    #----------------------------

    #----------Bouncing----------
    if grav:
        if x_pos <= size or x_pos >= 1000-size:
            deg *= -1
            speed = speed_loss_bounce(speed)
        if y_pos <= size or y_pos >= 1300-size:
            deg = (180*sg(deg)) - deg
            speed = speed_loss_bounce(speed)
        for peg in pegs:
            if contact(x_pos, y_pos, size, peg[0], peg[1], 10):
                deg = bounce(deg, x_pos, peg[0], y_pos, peg[1])
                speed = speed_loss_bounce(speed)
        for wall in score_walls:
            if side_contact(wall, x_pos, y_pos, size, 15):
                deg *= -1
                speed = speed_loss_bounce(speed)
            if vert_contact(wall, x_pos, y_pos, size, 5):
                deg = (180*sg(deg)) - deg
                speed = speed_loss_bounce(speed)
    #----------------------------

    #----------Gravity----------
    if grav:
        deg, speed = gravity(deg, speed)
    #---------------------------

    #----------Display----------
    if True:
        screen.fill("pink")
        pygame.draw.circle(screen, "green", (x_pos, y_pos), size)
        pygame.draw.rect(screen, (70,75,85), (1000,0,1000,1300))
        for peg in pegs:
            pygame.draw.circle(screen, "blue", (peg[0], peg[1]), 10)
        for wall in score_walls:
            pygame.draw.rect(screen, "blue", wall)
        if not grav:
            screen.blit(text1, textbox1)
        for slot in slots:
            screen.blit(slot[0], slot[1])
        for label in texts:
            screen.blit(*label)
        for slider in sliders:
            pygame.draw.rect(screen, "black", slider[1])
            pygame.draw.rect(screen, "gray", (slider[0][0], slider[1][1] - 20, 80, 60))
        pygame.display.flip()
    #---------------------------
    # if grav:
    #     pegs = [((peg[0]+1 if peg[0] < 950 else peg[0] - 930), peg[1]) for peg in pegs]
#-----------------------------

pygame.quit()