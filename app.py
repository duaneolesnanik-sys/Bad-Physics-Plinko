import pygame, math, random

pygame.init()
screen = pygame.display.set_mode((1000,1300))
pygame.display.set_caption("Bad-Physics Plinko")

#----------Variables----------
if True:
    #-----------Initial Functions-----------
    def text_create(font: tuple, color: str, center: tuple, text: str, text_list: list):
        """Adds text info to given list for use"""
        font1 = pygame.font.SysFont(*font)
        text1 = font1.render(text, True, color)
        textbox1 = text1.get_rect()
        textbox1.center = center
        text_list += [[text1, textbox1,[font, color, center, text]]]
    def update_text(text_list: list, text_ind: int, font = None, color = None, center = None, text = None):
        """Updates a specified piece of text with given info"""
        update = text_list[text_ind][2]
        if font:
            update[0] = font
        if color:
            update[1] = color
        if center:
            update[2] = center
        if text != None:
            update[3] = text
        temp_chang = []
        text_create(update[0], update[1], update[2], update[3], temp_chang)
        text_list[text_ind] = temp_chang[0]
    #---------------------------------------

    #----------Balls----------
    if True:
        size = 20
        go_back = 50

        balls = [
            {
                "x_pos": 500,
                "y_pos": 60,
                "prev_x": [],
                "prev_y": [],
                "deg": 180,
                "speed": 0.3,
                "color": "green",
                "drag": False
            }
        ]
    #-------------------------

    #----------Set Up----------
    if True:
        peg_size = 10
        pegs = []
        for i in range(3, 50, 6):
            pegs += [(20*i+random.randint(-55,55), x*5) for x in range(40,220,20)]

        grav = False

        control_labels = []
        text_create(("freesanbold", 30), "white", (930, 40), "S for settings", control_labels)
        text_create(("freesanbold", 30), "white", (60, 20), "R to restart", control_labels)
        text_create(("freesanbold", 30), "white", (910, 20), "N for not bettings", control_labels)


        offset = 0
        offset_max = 0

        font = pygame.font.SysFont("freesanbold", 170)
        text1 = font.render("Press B to drop", True, "white")
        textbox1 = text1.get_rect()
        textbox1.center = (500, 650)

        winner = []
        text_create(("freesanbold", 400), "white", (500,650), "0", winner)
        text_create(("freesanbold", 40), "white", (4000, 0), "W", winner)
    #--------------------------

    #----------Score Slots----------
    if True:
        peg_walls = [(x,1130) for x in [194, 398, 602, 806]]
        score_walls = [(x,1130,20,170) for x in [184, 388, 592, 796]]
        slots = []
        for slot in [1,2,3,4,5]:
            text_create(("freesanbold", 170), "white", (92+204*(slot-1), 1200), str(slot), slots)
    #-------------------------------

    #----------Settings----------
    if True:
        font = "freesanbol.ttf"
        texts = []
        text_create((font, 50), "white", (1250, 55), "Pegs", texts)
        text_create((font, 50), "white", (1750, 55), "Balls", texts)
        text_create((font, 50), "white", (1250, 450), "Field", texts)
        text_create((font, 50), "white", (1750, 450), "Peg Motion", texts)
        settings = False
        sliders = [
                ([1060, False],(1100, 100, 300, 20),[20, 250, 140]), #Peg Density
                ([1560, False], (1600, 100, 300, 20), [10,60, 20]), #Ball Size
                ([1060, False], (1100, 300, 300, 20), [5, 20, 10]), #Peg Size
                ([1060, False], (1100, 500, 300, 20), [2, 7, 5]), #Slot amount
                ([1560, False], (1600, 200, 300, 20,), [1,6,1]), #Ball amount
                ([1060, False], (1100, 600, 300, 20), [0, 1000, 0]), #offset
                ([1560, False], (1600, 600, 300, 20), [1,10,3]) #Peg Motion Speed
                ] 
        for slider in sliders:
            slider[0][0] = (slider[2][2]-slider[2][0])/(slider[2][1]-slider[2][0])*slider[1][2]+slider[1][0]-40
        checkboxes = [
        [
            [(1055, 170, 70, 70), False],
            [(1155, 170, 70, 70), True],
            [(1255, 170, 70, 70), False],
            [(1355, 170, 70, 70), False]
        ],
        [
            [(1550, 490, 70, 70), True],
            [(1650, 490, 70, 70), False],
            [(1750, 490, 70, 70), False],
            [(1850, 490, 70, 70), False]
        ]
        ]
        buttons = [
            ["circ", "red", (1950, 1250, 28)]
        ]
    #----------------------------

    #----------Bettings----------
    if True:
        bettings = False

        cool_points = 20
        bet_amount = 1

        slot_bet = [0, 0]
        confirmed_bet = [0,0]
        betting_texts = []
        text_create((font,80), "black", (1083, 130), "0", betting_texts)
        text_create((font, 80), "black", (1450, 1100), "1", betting_texts)
        text_create((font, 40), "black", (1110, 35), "Cool Points: 20", betting_texts)
        text_create((font, 40), "black", (1284, 130), "None", betting_texts)
        text_create((font, 40), "black", (1450, 1210), "Confirm Bet", betting_texts)
        
        slot_bets = [
            [
                [(1050, 170, 70, 70), True],
                [(1050, 270, 70, 70), False],
                [(1050, 370, 70, 70), False],
                [(1050, 470, 70, 70), False],
                [(1050, 570, 70, 70), False],
                [(1050, 670, 70, 70), False]
            ],
            [
                [(1250, 170, 70, 70), True]
            ]
        ]
        bet_sliders = [
            ([1060, False], (1100, 1000, 800, 20), [1, 20, 1])
        ]
        bet_buttons = [
            ["rect", "gray", (1300, 1170, 300, 80)]
        ]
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
                new_deg = ((180*sg(deg))-deg) 
            elif c1y == c2y:
                new_deg = -deg
            elif c1y < c2y :
                hit_ang = math.degrees(math.atan((c2x-c1x)/(c2y-c1y))) 
                new_deg = deg + hit_ang
                new_deg = 180 - new_deg - hit_ang
            elif c2y < c1y:
                hit_ang = math.degrees(math.atan((c1x-c2x)/(c1y-c2y))) 
                new_deg = deg + hit_ang
                new_deg = 180 - new_deg - hit_ang
            return new_deg

    def gravity(deg, speed):
        """Returns a new degree and speed based oof of given degree and speed"""
        speed_change = 0.9999682
        speed_build_up = 1.000183
        flip_deg = 180*sg(deg) - deg 
        new_deg = flip_deg*0.998969
        flip_new_deg = 180*sg(new_deg) - new_deg if deg != 0 else random.randint(1,7) * random.choice([0.1, -0.1])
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

    def speed_loss_bounce(speed, deg):
        """Returns a new speed after a ball bounces"""
        return (speed * 0.957) if abs(deg) < 177 else speed * 0.4

    def side_contact(rect, x, y, size, tol):
        """Returns True or False on whether a ball is touching the side of a rectangle"""
        return (rect[0]+rect[2]+0.5 >= x-size >= rect[0]+rect[2] or rect[0]-0.5 <= x+size <= rect[0]) and rect[1]-tol < y < rect[1]+rect[3]+tol

    def vert_contact(rect, x, y, size, tol):
        """Returns True or False on whether a ball is touching the top/bottom of a rectangle"""
        return (rect[1]+rect[3]+0.5 >= y-size >= rect[1]+rect[3] or rect[1]-0.5 <= y+size <= rect[1]) and rect[0]-tol < x < rect[0]+rect[2]+tol

    def in_area(x, y, size):
        """Returns True or False on whether a ball is within the starting area"""
        out = x-size <1 or x+size >999 or y-size <1 or y+size > 139
        return not out

    def update_pegs():
        """Updates the peg layout"""
        span = sliders[5][2][2] + 1200
        if checkboxes[0][2][1]:
            pegs = [(random.randint(35,965), random.randint(190, span-150)) for x in range(sliders[0][2][2])]
        elif checkboxes[0][1][1]:
            pegs = []
            y = sliders[0][2][2]//20
            for i in range(3, 50, 13-y):
                pegs += [(20*i+random.randint(-55,55), x*5) for x in range(40,math.floor((span-100)/5),20)]
            pegs = [(peg_size+5 if peg[0] < peg_size+5 else (995-peg_size if peg[0] > 995-peg_size else peg[0]), peg[1]) for peg in pegs]
        elif checkboxes[0][0][1]:
            pegs = []
            for p in range(1, math.floor(span/150)):
               #pegs += [(((166.5 if p%2 ==1 else 142.7)*x)//1, p*150+40) for x in ([1,2,3,4,5] if p%2 == 1 else [1,2,3,4,5,6])]
               #pegs += [((1100/(p%4+9))*x-49,p*150+40) for x in range(1,9+p%4)]
               pegs += [((1100/(p%3+7))*x-49,p*150+40) for x in range(1,7+p%3)]
        elif checkboxes[0][3][1]:
            pegs = list()
        return pegs

    def update_slots():
        """Updates the slot layout"""
        amount = sliders[3][2][2]
        offset1 = sliders[5][2][2]
        area = (1020-amount*20)//amount
        peg_walls2 = [(x,1130+offset1) for x in [x*area+10+20*(x-1) for x in range(1,amount)]]
        score_walls2 = [(x,1130+offset1,20,170) for x in [x*area+20*(x-1) for x in range(1,amount)]]
        slots2 = []
        for slot in range(1,amount+1):
            text_create(("freesanbold", 170), "white", ((area-20)/2 + (20+area)*(slot-1), 1200+offset1), str(slot), slots2)
        return peg_walls2, score_walls2, slots2

    def evaluate_bet(winning_bet, real_bet, bet_amount, current_points):
        if True in [bet != 0 for bet in real_bet]:
            for ind, bet in enumerate(real_bet):
                if bet != 0 and bet != winning_bet[ind]:
                    return -bet_amount if current_points >= bet_amount else -current_points
            return bet_amount
        return 0
#-----------------------------

#----------Game Loop----------
peg_walls, score_walls, slots = update_slots()
running = True
win = False
add_peg = [False, False, False]
loop = 0
while running:
    #----------Pygame----------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if not grav: #Settings
            if ((event.type == pygame.MOUSEBUTTONDOWN and not event.button == 2 and not event.button == 5 and not event.button == 4 and pegs == [peg1 for peg1 in pegs if not math.sqrt((event.pos[0] - peg1[0])**2 + (event.pos[1]+offset - peg1[1])**2) < peg_size]) or (add_peg[1] and event.type == pygame.MOUSEMOTION and not event.buttons[1])) and event.pos[0] < 1000 and add_peg[0] and event.pos[1] > 140:
                add_peg[1] = True
                pegs += [(event.pos[0], event.pos[1]+offset)]
            elif (event.type == pygame.MOUSEBUTTONDOWN or add_peg[2]) and add_peg[0] and event.pos[0] < 1000 and add_peg[0] and event.pos[1] > 140:
                add_peg[2] = True
                pegs = [peg1 for peg1 in pegs if not math.sqrt((event.pos[0] - peg1[0])**2 + (event.pos[1]+offset - peg1[1])**2) < peg_size]
            if event.type == pygame.MOUSEBUTTONUP:
                for ball in balls:
                    ball["drag"] = False
                add_peg[1] = False
                add_peg[2] = False
                for slider in sliders:
                    slider[0][1] = False
                for slider in bet_sliders:
                    slider[0][1] = False
            elif event.type == pygame.MOUSEMOTION and in_area(event.pos[0], event.pos[1], size):
                for ball in balls:
                    if ball["drag"]:
                        ball["x_pos"], ball["y_pos"] = event.pos
            elif pygame.key.get_just_released()[pygame.K_s]:
                screen = pygame.display.set_mode((1000, 1300) if settings else (2000, 1300))
                settings = not settings
                bettings = False
            elif pygame.key.get_just_released()[pygame.K_n]:
                screen = pygame.display.set_mode((1000, 1300) if bettings else (2000, 1300))
                bettings = not bettings
                settings = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                for ball in balls:
                    if math.sqrt((ball["x_pos"]-event.pos[0])**2 + (ball["y_pos"]-event.pos[1])**2) < size:
                        ball["drag"] = True
            if settings:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    for slider in sliders:
                        if slider[0][0] < event.pos[0] < slider[0][0]+80 and slider[1][1]-slider[1][3] < event.pos[1] < slider[1][1]-slider[1][3]+60:
                            slider[0][1] = True
                    for collection in checkboxes:
                        for collection in checkboxes:
                            for button in collection:
                                if button[0][0] < event.pos[0] < button[0][0]+button[0][2] and button[0][1] < event.pos[1] < button[0][1]+button[0][3]:
                                    for other in collection:
                                        other[1] = False
                                    button[1] = True
                                    if button == checkboxes[0][3]:
                                        pegs = update_pegs()
                                        confirmed_bet = [0,0]
                                        update_text(control_labels, 1, text = "R to restart", center= (60,20))
                                        update_text(betting_texts, 4, text = "Confirm Bet")
                                    elif button in checkboxes[0] or button in checkboxes[1]:
                                        pegs = update_pegs()
                                    add_peg = [checkboxes[0][3][1], False, False]
                    for ind, button in enumerate(buttons):
                        if button[0] == "rect" and button[2][0] < event.pos[0] < button[2][0]+button[2][2] and button[2][1] < event.pos[1] < button[2][1]+button[2][3]:
                            print("click")
                        elif button[0] == "circ" and math.sqrt((event.pos[0] - button[2][0])**2 + (event.pos[1] - button[2][1])**2) < button[2][2]:
                            if ind == 0:
                                size, balls = 20, [{"x_pos": 500, "y_pos": 60, "prev_x": [], "prev_y": [], "deg": 180, "speed": 0.3, "color": "green", "drag": False}]
                                offset, offset_max, peg_size = 0, 0, 10
                                slot_bet = 0
                                slot_bets = [[[(1050, 170, 70, 70), True],[(1050, 270, 70, 70), False],[(1050, 370, 70, 70), False],[(1050, 470, 70, 70), False],[(1050, 570, 70, 70), False],[(1050, 670, 70, 70), False]],[[(1250, 170, 70, 70), True]]]
                                sliders = [([1060, False],(1100, 100, 300, 20),[20, 250, 140]), ([1560, False], (1600, 100, 300, 20), [10,60, 20]), ([1060, False], (1100, 300, 300, 20), [5, 20, 10]), ([1060, False], (1100, 500, 300, 20), [2, 7, 5]), ([1560, False], (1600, 200, 300, 20,), [1,6,1]), ([1060, False], (1100, 600, 300, 20), [0, 1000, 0])] 
                                if True:
                                    font = "freesanbol.ttf"
                                    texts = []
                                    text_create((font, 30), "white", (930, 20), "S for settings", texts)
                                    text_create((font, 30), "white", (60, 20), "R to restart", texts)
                                    text_create((font, 50), "white", (1250, 55), "Pegs", texts)
                                    text_create((font, 50), "white", (1750, 55), "Balls", texts)
                                    text_create((font, 50), "white", (1250, 450), "Field", texts)
                                    text_create((font, 50), "white", (1750, 450), "Peg Motion", texts)
                                    sliders = [
                                            ([1060, False],(1100, 100, 300, 20),[20, 250, 140]), #Peg Density
                                            ([1560, False], (1600, 100, 300, 20), [10,60, 20]), #Ball Size
                                            ([1060, False], (1100, 300, 300, 20), [5, 20, 10]), #Peg Size
                                            ([1060, False], (1100, 500, 300, 20), [2, 7, 5]), #Wall amount
                                            ([1560, False], (1600, 200, 300, 20,), [1,6,1]), #Ball amount
                                            ([1060, False], (1100, 600, 300, 20), [0, 1000, 0]), #offset
                                            ([1560, False], (1600, 600, 300, 20), [1,10,3]) #Peg Motion Speed
                                            ] 
                                    for slider in sliders:
                                        slider[0][0] = (slider[2][2]-slider[2][0])/(slider[2][1]-slider[2][0])*slider[1][2]+slider[1][0]-40
                                    checkboxes = [
                                    [
                                        [(1055, 170, 70, 70), False],
                                        [(1155, 170, 70, 70), True],
                                        [(1255, 170, 70, 70), False],
                                        [(1355, 170, 70, 70), False]
                                    ],
                                    [
                                        [(1550, 490, 70, 70), True],
                                        [(1650, 490, 70, 70), False],
                                        [(1750, 490, 70, 70), False],
                                        [(1850, 490, 70, 70), False]
                                    ]
                                    ]
                                    buttons = [
                                        ["circ", "red", (1950, 1250, 28)]
                                    ]
                                peg_walls, score_walls, slots = update_slots()
                                pegs = update_pegs()
                elif event.type == pygame.MOUSEMOTION:
                    for ind, slider in enumerate(sliders):
                        if slider[0][1]:
                            slider[0][0] = event.pos[0] - 40 if slider[1][0] <= event.pos[0] <= slider[1][0]+slider[1][2] else (slider[1][0]-40 if event.pos[0] < slider[1][0] else slider[1][0]+slider[1][2]-40)
                            slider[2][2] = int(((slider[0][0]+40-slider[1][0])/slider[1][2] * (slider[2][1]-slider[2][0]) + slider[2][0])//1)
                            if ind == 0:
                                pegs = update_pegs()
                            elif ind == 1:
                                size = slider[2][2]
                                balls = [{"x_pos": 100, "y_pos": 60, "prev_x": [], "prev_y": [], "deg": 180, "speed": 0.3, "color": ["green","red","blue","purple","yellow", "orange"][x], "drag": False} for x in range(sliders[4][2][2])]
                                for ind, ball in enumerate(balls):
                                    ball["x_pos"] = 500 + int((ind+0.5-len(balls)/2)*(size*2+40))
                            elif ind == 2:
                                peg_size = slider[2][2]
                            elif ind == 3:
                                peg_walls, score_walls, slots = update_slots()
                                slot_bets[0] = [[(1050, 170+100*ind, 70, 70), False] for ind in range(0,slider[2][2]+1)]
                                slot_bets[0][0][1] = True
                                slot_bet[0] = 0
                            elif ind == 4:
                                balls = [{"x_pos": 100, "y_pos": 60, "prev_x": [], "prev_y": [], "deg": 180, "speed": 0.3, "color": ["green","red","blue","purple","yellow", "orange"][x], "drag": False} for x in range(slider[2][2])]
                                for ind, ball in enumerate(balls):
                                    ball["x_pos"] = 500 + int((ind+0.5-len(balls)/2)*(size*2+40))
                                slot_bets[1] = [[(1250, 170, 70, 70), True]] + [[(1250, 270+100*i, 70, 70), False] for i in range(slider[2][2]-(1 if slider[2][2] == 1 else 0))]
                            elif ind == 5:
                                offset_max = slider[2][2]
                                if offset > offset_max:
                                    offset = offset_max
                                peg_walls, score_walls, slots = update_slots()
                                pegs = update_pegs()
            elif bettings:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    for slider in bet_sliders:
                        if slider[0][0] < event.pos[0] < slider[0][0]+80 and slider[1][1]-slider[1][3] < event.pos[1] < slider[1][1]-slider[1][3]+60:
                            slider[0][1] = True
                    for collection in slot_bets:
                        for ind, button in enumerate(collection):
                            if button[0][0] < event.pos[0] < button[0][0]+button[0][2] and button[0][1] < event.pos[1] < button[0][1]+button[0][3]:
                                for other in collection:
                                    other[1] = False
                                button[1] = True
                                if button in slot_bets[0]:
                                    slot_bet[0] = ind
                                    update_text(betting_texts, 0, text=str(slot_bet[0]))
                                elif button in slot_bets[1]:
                                    slot_bet[1] = ind
                                    update_text(betting_texts, 3, text = balls[ind-1]["color"] if ind > 0 else "None")
                    for ind, button in enumerate(bet_buttons):
                        if button[0] == "rect" and button[2][0] < event.pos[0] < button[2][0]+button[2][2] and button[2][1] < event.pos[1] < button[2][1]+button[2][3]:
                            if ind == 0 and not checkboxes[0][3][1]:
                                confirmed_bet = slot_bet
                                update_text(control_labels, 1, text = "R to restart & forfeit winnings", center=(152, 20))
                                update_text(betting_texts, 4, text = "Confirmed")
                        elif button[0] == "circ" and math.sqrt((event.pos[0] - button[2][0])**2 + (event.pos[1] - button[2][1])**2) < button[2][2]:
                            print("click")
                elif event.type == pygame.MOUSEMOTION:
                    for ind, slider in enumerate(bet_sliders):
                        if slider[0][1]:
                            slider[0][0] = event.pos[0] - 40 if slider[1][0] <= event.pos[0] <= slider[1][0]+slider[1][2] else (slider[1][0]-40 if event.pos[0] < slider[1][0] else slider[1][0]+slider[1][2]-40)
                            slider[2][2] = int(((slider[0][0]+40-slider[1][0])/slider[1][2] * (slider[2][1]-slider[2][0]) + slider[2][0])//1)
                            if ind == 0:
                                bet_amount = slider[2][2]
                                update_text(betting_texts, 1, text = str(slider[2][2]))
        if event.type == pygame.MOUSEWHEEL:
            offset += event.y *-30
            if offset < 0:
                offset = 0
            elif offset > offset_max:
                offset = offset_max


        if pygame.key.get_pressed()[pygame.K_b]:
            grav = True
            screen = pygame.display.set_mode((1000,1300))
        elif pygame.key.get_pressed()[pygame.K_r]:
            grav = False
            for ind, ball in enumerate(balls):
                ball["x_pos"] = 500 + int((ind+0.5-len(balls)/2)*(size*2+40))
                ball["y_pos"] = 60
                ball["deg"] = 180
                ball["speed"] = 0.3
            cool_points += evaluate_bet([0,0], confirmed_bet, bet_amount, cool_points)
            bet_sliders[0][2][1] = cool_points
            bet_sliders[0][2][2] = 1
            bet_amount = 1
            for slider in bet_sliders:
                slider[0][0] = (slider[2][2]-slider[2][0])/(slider[2][1]-slider[2][0])*slider[1][2]+slider[1][0]-40
            update_text(betting_texts, 1, text = "1")
            confirmed_bet = [0,0]
            update_text(betting_texts, 4, text = "Confirm Bet")
            update_text(betting_texts, 2, text = f"Cool Points: {cool_points}")
            update_text(control_labels, 1, text = "R to restart", center= (60,20))
            win = False
    #--------------------------

    #----------Movement----------
    if grav:
        for ind, ball in enumerate(balls):
            x_change, y_change = movement(ball["deg"], ball["speed"])
            ball["prev_x"] += [ball["x_pos"]]
            ball["prev_y"] += [ball["y_pos"]]
            ball["x_pos"] += x_change
            ball["y_pos"] += y_change
            wr = ball["speed"] *1.3 if ball["speed"] > 0.0001 else 0.5
            backcheck = 60
            if ball["speed"] <= 0.0001 and ball["y_pos"] < 1290-size+offset_max:
                try:
                    ball["x_pos"], ball["y_pos"] =  ball["prev_x"][-1 * go_back], ball["prev_y"][-1 * go_back]
                except IndexError:
                    ball["x_pos"], ball["y_pos"] = 3000, -400
                ball["speed"], ball["deg"] = (random.randint(3,7))*0.1, ball["deg"]*-1
            elif ball["speed"] <= 0.0001 and not win:
                win = True
                win_slot = math.ceil( (ball["x_pos"]-10) / ((1020-20*(sliders[3][2][2]))//sliders[3][2][2]+20) )
                update_text(winner, 0, text = " "*(len(ball["color"])-1)+f"{win_slot}\n{ball["color"]}")
                update_text(winner, 1, center = (ball["x_pos"],ball["y_pos"]))
                winning_bet = [win_slot, ind+1]
                cool_points += evaluate_bet(winning_bet, confirmed_bet, bet_amount, cool_points)
                bet_sliders[0][2][1] = cool_points
                confirmed_bet = [0,0]
                update_text(betting_texts, 2, text = f"Cool Points: {cool_points}")
                update_text(control_labels, 1, text = "R to restart", center= (60,20))
                bet_sliders[0][2][2] = 1
                bet_amount = 1
                update_text(betting_texts, 4, text = "Confirm Bet")
                for slider in bet_sliders:
                    slider[0][0] = (slider[2][2]-slider[2][0])/(slider[2][1]-slider[2][0])*slider[1][2]+slider[1][0]-40
                update_text(betting_texts, 1, text = "1")
            elif len(ball["prev_x"]) > backcheck and ball["x_pos"] - wr < ball["prev_x"][-1*backcheck] < ball["x_pos"] + wr and ball["y_pos"] - wr < ball["prev_y"][-1*backcheck] < ball["y_pos"] + wr and not win:
                ball["x_pos"] += random.choice([-20,-15,-10,10,15,20])
                ball["y_pos"] += random.choice([-20,-15,-10,10,15,20])
                ball["x_pos"] +=  -50 if ball["x_pos"] > (1000-size) else (50 if ball["x_pos"] < size else 0)
                ball["y_pos"] +=  -50 if ball["y_pos"] > (1300-size+offset_max) else (50 if ball["y_pos"] < size else 0)
                ball["speed"], ball["deg"] = (random.randint(3,7))*0.1, ball["deg"]*-1
    #----------------------------

    #----------Peg Change----------
    if not checkboxes[1][0][1]:
        if checkboxes[1][1][1] and loop%(14-sliders[6][2][2]) == 0:
            pegs = [(peg[0]+(1 if peg[0]+peg_size < 1000 else -1*(995-peg_size)), peg[1]) for peg in pegs]
        elif checkboxes[1][2][1] and loop%(23-sliders[6][2][2]) == 0:
            pegs = [(peg[0]+(1 if loop%((23-sliders[6][2][2])*16) < (23-sliders[6][2][2])*8 else -1), peg[1]) for peg in pegs]
        elif checkboxes[1][3][1]:
            peg_x, peg_y = movement(loop%361 - 180, sliders[6][2][2]*0.05)
            pegs = [(peg[0]+peg_x, peg[1]+peg_y) for peg in pegs]
    #------------------------------

    #----------Bouncing----------
    if grav:
        for ball in balls:
            if ball["x_pos"] <= size or ball["x_pos"] >= 1000-size:
                ball["deg"] *= -1
                ball["speed"] = speed_loss_bounce(ball["speed"], ball["deg"])
            if ball["y_pos"] <= size or ball["y_pos"] >= 1300-size+offset_max:
                ball["deg"] = (180*sg(ball["deg"])) - ball["deg"]
                ball["speed"] = speed_loss_bounce(ball["speed"], ball["deg"])
            for peg in pegs:
                if contact(ball["x_pos"], ball["y_pos"], size, peg[0], peg[1], peg_size):
                    ball["deg"] = bounce(ball["deg"], ball["x_pos"], peg[0], ball["y_pos"], peg[1])
                    ball["speed"] = speed_loss_bounce(ball["speed"], ball["deg"])
            for peg in peg_walls:
                if contact(ball["x_pos"], ball["y_pos"], size, peg[0], peg[1], 10):
                    ball["deg"] = bounce(ball["deg"], ball["x_pos"], peg[0], ball["y_pos"], peg[1])
                    ball["speed"] = speed_loss_bounce(ball["speed"], ball["deg"])
            for wall in score_walls:
                if side_contact(wall, ball["x_pos"], ball["y_pos"], size, 15):
                    ball["deg"] *= -1
                    ball["speed"] = speed_loss_bounce(ball["speed"], ball["deg"])
                if vert_contact(wall, ball["x_pos"], ball["y_pos"], size, 5):
                    ball["deg"] = (180*sg(ball["deg"])) - ball["deg"]
                    ball["speed"] = speed_loss_bounce(ball["speed"], ball["deg"])
            for ball2 in balls:
                if ball != ball2 and contact(ball["x_pos"], ball["y_pos"], size, ball2["x_pos"], ball2["y_pos"], size):
                    ball["deg"] = bounce(ball["deg"], ball["x_pos"], ball2["x_pos"], ball["y_pos"], ball2["y_pos"])
                    ball["speed"] = speed_loss_bounce(ball["speed"], ball["deg"])
    #----------------------------

    #----------Gravity----------
    if grav:
        for ball in balls:
            ball["deg"], ball["speed"] = gravity(ball["deg"], ball["speed"])
    #---------------------------

    #----------Display----------
    if True:
        screen.fill("pink")
        for ball in balls:
            pygame.draw.circle(screen, ball["color"], (ball["x_pos"], ball["y_pos"]-offset), size)
        for peg in pegs:
            pygame.draw.circle(screen, "blue", (peg[0], peg[1]-offset), peg_size)
        for peg in peg_walls:
            pygame.draw.circle(screen, "blue", (peg[0], peg[1]-offset), 10)
        for wall in score_walls:
            pygame.draw.rect(screen, "blue", (wall[0], wall[1]-offset, wall[2], wall[3]))
        if not grav:
            screen.blit(text1, textbox1)
        for slot in slots:
            screen.blit(slot[0], (slot[1][0], slot[1][1]-offset, slot[1][2], slot[1][3]))
        for label in control_labels:
            screen.blit(label[0], label[1])
        if settings:
            pygame.draw.rect(screen, (70,75,85), (1000,0,1000,1300))
            for label in texts:
                screen.blit(label[0], label[1])
            for slider in sliders:
                pygame.draw.rect(screen, "black", slider[1])
                pygame.draw.rect(screen, "gray", (slider[0][0], slider[1][1] - 20, 80, 60))
            for collection in checkboxes:
                for button in collection:
                    pygame.draw.rect(screen, "black", button[0])
                    if button[1]:
                        pygame.draw.rect(screen, (60, 60, 255), (button[0][0]+20,button[0][1]+20,button[0][2]-40,button[0][3]-40))
            pygame.draw.circle(screen, "gray", (1950,1250), 40)
            for button in buttons:
                if button[0] == "rect":
                    pygame.draw.rect(screen, button[1], button[2])
                elif button[0] == "circ":
                    pygame.draw.circle(screen, button[1], (button[2][0], button[2][1]), button[2][2])
        elif bettings:
            pygame.draw.rect(screen, "yellow", (1000,0,1000,1300))
            if slot_bet:
                screen.blit(betting_texts[0][0], betting_texts[0][1])
            for collection in slot_bets:
                for button in collection:
                    pygame.draw.rect(screen, "black", button[0])
                    if button[1]:
                        pygame.draw.rect(screen, (60, 60, 255), (button[0][0]+20,button[0][1]+20,button[0][2]-40,button[0][3]-40))
            for slider in bet_sliders:
                pygame.draw.rect(screen, "black", slider[1])
                pygame.draw.rect(screen, "gray", (slider[0][0], slider[1][1] - 20, 80, 60))
            for button in bet_buttons:
                if button[0] == "rect":
                    pygame.draw.rect(screen, button[1], button[2])
                elif button[0] == "circ":
                    pygame.draw.circle(screen, button[1], (button[2][0], button[2][1]), button[2][2])
            for text in betting_texts:
                screen.blit(text[0], text[1])
        if win:
            screen.blit(winner[0][0], winner[0][1])
            screen.blit(winner[1][0], (winner[1][1][0], winner[1][1][1]-offset, winner[1][1][2], winner[1][1][3]))
        pygame.draw.rect(screen, "blue", (5, 30, 100, 20))
        pygame.draw.rect(screen, "red", (((loop%1001)//10)+5, 30, 2, 20))
        pygame.display.flip()
    #---------------------------

    loop +=1
#-----------------------------

pygame.quit()