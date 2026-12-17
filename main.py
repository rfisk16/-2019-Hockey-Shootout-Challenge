import turtle
import random
import time
x=0
hockey = turtle.Screen()
hockey.setup(530,530)
hockey.bgpic("Newbg.png")
screen=turtle.Screen()
def go_left():
  step=1
  x=1
  hockey.clear()
  screen = turtle.Screen()
  screen.bgpic("NEWEST.png")
  goalie = turtle.Turtle()
  goalie.speed(15)
  goalie.penup()
  goalie.goto(60,160)
  trial=turtle.Turtle()
  image='NewestGoalie3.png'
  picture=turtle.Screen()
  picture.addshape(image)
  goalie.shape(image)
  skater=turtle.Turtle()
  skater.penup()
  skater.speed(100)
  skater.goto(-60,-160)
  image2='SmallerFinalSkater.png'
  picture.addshape(image2)
  skater.shape(image2)
  puck=turtle.Turtle()
  puck.penup()
  puck.speed(100)
  puck.goto(75,-226)
  def goleft():
    y=skater.ycor()
    x=skater.xcor()
    x-=50
    if skater.xcor() > -200:
      skater.goto(x,y)
  screen.onkey(goleft, 'left')
  def goright():
    y=skater.ycor()
    x=skater.xcor()
    x+=50
    if skater.xcor() < 200:
      skater.goto(x,y)
  screen.onkey(goright, 'right')
  def goforwards():
    y=skater.ycor()
    x=skater.xcor()
    y+=25
    if skater.ycor() < 70:
      skater.goto(x,y)
  screen.onkey(goforwards, 'up')
  def shoot():
    image3="TinyPuck2.png"
    picture.addshape(image3)
    puck.shape(image3)
    image4="ShootingSkater4.png"
    picture.addshape(image4)
    skater.shape(image4)
    if skater.ycor() < -100:
      num1=random.randint(1,5)
      if num1 == 1:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 2:
        puck.goto(80, 166)
        goalie.goto(-10,160)
        score=0
      if num1 == 3:
        puck.goto(-35, 230)
        score=0
      if num1 == 4:
        puck.goto(33,175)
        score=0
      if num1 == 5:
        puck.goto(-52,145)
        goalie.goto(-10,160)
        score=1
    elif skater.ycor() > -100:
      num1=random.randint(1,6)
      if num1 == 1:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 2:
        puck.goto(80, 166)
        goalie.goto(-10,160)
        score=0
      if num1 == 3:
        puck.goto(-35, 230)
        score=0
      if num1 == 4:
        puck.goto(33, 175)
        score=0
      if num1 == 5:
        puck.goto(-52,145)
        goalie.goto(-10,160)
        score=1
      if num1 == 6:
        puck.goto(-52,145)
        goalie.goto(-10,160)
        score=1
    import time
    time.sleep(2.5)
    hockey.clear()
    puck.clear()
    puck.hideturtle()
    skater.clear()
    skater.hideturtle()
    goalie.clear()
    goalie.hideturtle()
    screen.bgcolor('lightblue')
    final=turtle.Turtle()
    final.color('purple')
    final.penup()
    final.goto(-25,170)
    style=('MsSansSarif', 30, 'bold')
    if score==0: 
      final.write('Sorry, you missed the first shot.', font=style, align='center')
      final.goto(-25,50)
      final.color('green')
      final.write('SCORE: 0', font=style, align='center')
      final.goto(-25,-100)
      final.color('black')
      final.write('BETTER LUCK NEXT TIME', font=style, align='center')
    else:
      final.write('CONGRATS! You scored!', font=style, align='center')
      final.goto(-25,50)
      final.color('green')
      final.write('Time for level 2!', font=style, align='center')
      final.goto(-25,0)
      final.write('Press the left key to go on.', font=style, align='center')
      def go_left():
        step=1
        x=1
        hockey.clear()
        final.clear()
        screen = turtle.Screen()
        screen.bgpic("NEWEST.png")
        goalie2 = turtle.Turtle()
        goalie2.speed(15)
        goalie2.penup()
        goalie2.goto(-25,160)
        image='NewestGoalie2.png'
        picture=turtle.Screen()
        picture.addshape(image)
        goalie2.shape(image)
        skater2=turtle.Turtle()
        skater2.penup()
        skater2.speed(100)
        skater2.goto(-25,-160)
        image2='SmallerFinalSkater.png'
        picture.addshape(image2)
        skater2.shape(image2)
        puck2=turtle.Turtle()
        puck2.penup()
        puck2.speed(100)
        puck2.goto(75,-226)
        def goleft2():
          y=skater2.ycor()
          x=skater2.xcor()
          x-=50
          if skater2.xcor() > -200:
            skater2.goto(x,y)
        screen.onkey(goleft2, 'left')
        def goright2():
          y=skater2.ycor()
          x=skater2.xcor()
          x+=50
          if skater2.xcor() < 200:
            skater2.goto(x,y)
        screen.onkey(goright2, 'right')
        def goforward2():
          y=skater2.ycor()
          x=skater2.xcor()
          y+=25
          if skater2.ycor() < 70:
            skater2.goto(x,y)
        screen.onkey(goforward2, 'up')
        def shoot2():
          image3="TinyPuck2.png"
          picture.addshape(image3)
          puck2.shape(image3)
          image4="ShootingSkater4.png"
          picture.addshape(image4)
          skater2.shape(image4)
          if skater2.ycor() < -100:
            num1=random.randint(1,10)
            if num1 == 1:
              puck2.goto(-85, 166)
              goalie2.goto(-40,160)
              score=0
            if num1 == 2:
              puck2.goto(80, 166)
              goalie2.goto(-10,160)
              score=0
            if num1 == 3:
              puck2.goto(-35, 230)
              score=0
            if num1 == 4:
              puck2.goto(-35,230)
              score=0
            if num1 == 5:
              puck2.goto(33,175)
              score=0
            if num1 == 6:
              puck2.goto(33,175)
              score=0
            if num1 == 7:
              puck2.goto(80,166)
              goalie2.goto(-10,160)
              score=0
            if num1 == 8:
              puck2.goto(-85, 166)
              goalie2.goto(-40,160)
              score=0
            if num1 == 9:
              puck2.goto(-85, 166)
              goalie2.goto(-40,160)
              score=0
            if num1 == 10:
              puck2.goto(-52,145)
              goalie2.goto(-10,160)
              score=1
          elif skater2.ycor() > -100:
            num1=random.randint(1,7)
            if num1 == 1:
              puck2.goto(-85, 166)
              goalie2.goto(-40,160)
              score=0
            if num1 == 2:
              puck2.goto(-85, 166)
              goalie2.goto(-40,160)
              score=0
            if num1 == 3:
              puck2.goto(80, 166)
              goalie2.goto(-10,160)
              score=0
            if num1 == 4:
              puck2.goto(-35, 230)
              score=0
            if num1 == 5:
              puck2.goto(33, 175)
              score=0
            if num1 == 6:
              puck2.goto(80,166)
              goalie2.goto(-10,160)
              score=0
            if num1 == 7:
              puck2.goto(-52,145)
              goalie2.goto(-10,160)
              score=1
          import time
          time.sleep(2.5)
          hockey.clear()
          hockey.hideturtle()
          puck2.clear()
          puck2.hideturtle()
          skater2.clear()
          skater2.hideturtle()
          goalie2.clear()
          goalie2.hideturtle()
          screen.bgcolor('lightblue')
          final2=turtle.Turtle()
          final2.color('purple')
          final2.penup()
          final2.goto(-25,170)
          style=('MsSansSarif', 30, 'bold')
          if score==0: 
            final2.write('Sorry, you missed the second shot.', font=style, align='center')
            final2.goto(-25,50)
            final2.color('green')
            final2.write('You got through 1 goalie!', font=style, align='center')
            final2.goto(-25,0)
            final2.write('SCORE: 100', font=style, align='center')
            final2.goto(-25,-100)
            final2.color('black')
            final2.write('If this is a highscore, thell Ryan for credit!', font=style, align='center')
          else:
            final.write('CONGRATS! You scored!', font=style, align='center')
            final.goto(-25,50)
            final.color('green')
            final.write('Time for level 3!', font=style, align='center')
            final.goto(-25,0)
            final.write('Press the left key to go on.', font=style, align='center')
            def go_left():
              step=1
              x=1
              hockey.clear()
              final.clear()
              screen = turtle.Screen()
              screen.bgpic("NEWEST.png")
              goalie2 = turtle.Turtle()
              goalie2.speed(15)
              goalie2.penup()
              goalie2.goto(-25,160)
              image='NewestGoalie3.png'
              picture=turtle.Screen()
              picture.addshape(image)
              goalie2.shape(image)
              skater2=turtle.Turtle()
              skater2.penup()
              skater2.speed(100)
              skater2.goto(-25,-160)
              image2='SmallerFinalSkater.png'
              picture.addshape(image2)
              skater2.shape(image2)
              puck2=turtle.Turtle()
              puck2.penup()
              puck2.speed(100)
              puck2.goto(75,-226)
              def goleft3():
                y=skater2.ycor()
                x=skater2.xcor()
                x-=50
                if skater2.xcor() > -200:
                  skater2.goto(x,y)
              screen.onkey(goleft3, 'left')
              def goright3():
                y=skater2.ycor()
                x=skater2.xcor()
                x+=50
                if skater2.xcor() < 200:
                  skater2.goto(x,y)
              screen.onkey(goright3, 'right')
              def goforward3():
                y=skater2.ycor()
                x=skater2.xcor()
                y+=25
                if skater2.ycor() < 70:
                  skater2.goto(x,y)
              screen.onkey(goforward3, 'up')
              def shoot2():
                image3="TinyPuck2.png"
                picture.addshape(image3)
                puck2.shape(image3)
                image4="ShootingSkater4.png"
                picture.addshape(image4)
                skater2.shape(image4)
                if skater2.ycor() < -100:
                  num1=random.randint(1,15)
                  if num1 == 1:
                    puck2.goto(-85, 166)
                    goalie2.goto(-40,160)
                    score=0
                  if num1 == 2:
                    puck2.goto(-85, 166)
                    goalie2.goto(-40,160)
                    score=0
                  if num1 == 3:
                    puck2.goto(-85, 166)
                    goalie2.goto(-40,160)
                    score=0
                  if num1 == 4:
                    puck2.goto(80, 166)
                    goalie2.goto(-10,160)
                    score=0
                  if num1 == 5:
                    puck2.goto(80, 166)
                    goalie2.goto(-10,160)
                    score=0
                  if num1 == 6:
                    puck2.goto(80, 166)
                    goalie2.goto(-10,160)
                    score=0
                  if num1 == 7:
                    puck2.goto(-35, 230)
                    score=0
                  if num1 == 8:
                    puck2.goto(-35, 230)
                    score=0
                  if num1 == 9:
                    puck2.goto(-35, 230)
                    score=0
                  if num1 == 10:
                    puck2.goto(33,175)
                    score=0
                  if num1 == 11:
                    puck2.goto(33,175)
                    score=0
                  if num1 == 12:
                    puck2.goto(33,175)
                    score=0
                  if num1 == 13:
                    puck2.goto(80, 166)
                    goalie2.goto(-10,160)
                    score=0
                  if num1 == 14:
                    puck2.goto(80, 166)
                    goalie2.goto(-10,160)
                    score=0
                  if num1 == 15:
                    puck2.goto(-52,145)
                    goalie2.goto(-10,160)
                    score=1
                elif skater2.ycor() > -100:
                  num1=random.randint(1,10)
                  if num1 == 1:
                    puck2.goto(-85, 166)
                    goalie2.goto(-40,160)
                    score=0
                  if num1 == 2:
                    puck2.goto(-85, 166)
                    goalie2.goto(-40,160)
                    score=0
                  if num1 == 3:
                    puck2.goto(80, 166)
                    goalie2.goto(-10,160)
                    score=0
                  if num1 == 4:
                    puck2.goto(80, 166)
                    goalie2.goto(-10,160)
                    score=0
                  if num1 == 5:
                    puck2.goto(-35, 230)
                    score=0
                  if num1 == 6:
                    puck2.goto(-35, 230)
                    score=0
                  if num1 == 7:
                    puck2.goto(33, 175)
                    score=0
                  if num1 == 8:
                    puck2.goto(33, 175)
                    score=0
                  if num1 == 9:
                    puck2.goto(33,175)
                    score=1
                  if num1 == 10:
                    puck2.goto(-52,145)
                    goalie2.goto(-10,160)
                    score=1
                import time
                time.sleep(2.5)
                hockey.clear()
                hockey.hideturtle()
                puck2.clear()
                puck2.hideturtle()
                skater2.clear()
                skater2.hideturtle()
                goalie2.clear()
                goalie2.hideturtle()
                screen.bgcolor('lightblue')
                final2=turtle.Turtle()
                final2.color('purple')
                final2.penup()
                final2.goto(-25,170)
                style=('MsSansSarif', 30, 'bold')
                if score==0: 
                  final2.write('Sorry, you missed the third shot.', font=style, align='center')
                  final2.goto(-25,50)
                  final2.color('green')
                  final2.write('You got through 2 goalies! ', font=style, align='center')
                  final2.goto(-25,0)
                  final2.write('SCORE: 200', font=style, align='center')
                  final2.goto(-25,-100)
                  final2.color('black')
                  final2.write('If this is a highscore, tell Ryan for credit!', font=style, align='center')
                else:
                  final2.write('CONGRATS! YOU SCORED ALL 3 TIMES!', font=style, align='center')
                  final2.goto(-25,50)
                  final2.color('green')
                  final2.write('SCORE: 300!', font=style, align='center')
                  final2.goto(-25,-100)
                  final2.color('black')
                  final2.write('If this is a highscore, tell Ryan for credit!', font=style, align='center')
              screen.onkey(shoot2, 'down')
              screen.listen()
        screen.onkey(shoot2, 'down')
        screen.listen()
  screen.onkey(goleft, 'left')
  screen.onkey(goright, 'right')
  screen.onkey(goforwards, 'up')
  screen.onkey(shoot, 'down')
  screen.listen()
  
  
    
    
  
def go_right():
  x=2
  hockey.clear()
  screen = turtle.Screen()
  screen.bgpic("NEWEST.png")
  goalie = turtle.Turtle()
  goalie.speed(15)
  goalie.penup()
  goalie.goto(-25,160)
  image='NewestGoalie2.png'
  picture=turtle.Screen()
  picture.addshape(image)
  goalie.shape(image)
  skater = turtle.Turtle()
  skater.penup()
  skater.speed(100)
  skater.goto(-25,-160)
  image2='SmallerFinalSkater.png'
  picture.addshape(image2)
  skater.shape(image2)
  puck=turtle.Turtle()
  puck.penup()
  puck.speed(100)
  puck.goto(75,-226)
  def goleft():
    y=skater.ycor()
    x=skater.xcor()
    x-=50
    if skater.xcor() > -200:
      skater.goto(x,y)
  screen.onkey(goleft, 'left')
  def goright():
    y=skater.ycor()
    x=skater.xcor()
    x+=50
    if skater.xcor() < 200:
      skater.goto(x,y)
  screen.onkey(goright, 'right')
  def gofowards():
    y=skater.ycor()
    x=skater.xcor()
    y+=25
    if skater.ycor() < 70:
      skater.goto(x,y)
  screen.onkey(gofowards, 'up')
  def shoot():
    image3="TinyPuck2.png"
    picture.addshape(image3)
    puck.shape(image3)
    image4="ShootingSkater4.png"
    picture.addshape(image4)
    skater.shape(image4)
    if skater.ycor() < -100:
      num1=random.randint(1,7)
      if num1 == 1:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 2:
        puck.goto(80, 166)
        goalie.goto(-10,160)
        score=0
      if num1 == 3:
        puck.goto(80, 166)
        goalie.goto(-10,160)
        score=0
      if num1 == 4:
        puck.goto(-35, 230)
        score=0
      if num1 == 5:
        puck.goto(-35,230)
        score=0
      if num1 == 6:
        puck.goto(-85,166)
        goalie.goto(-40,160)
        score=0
      if num1 == 7:
        puck.goto(-52,145)
        goalie.goto(-10,160)
        score=1
    elif skater.ycor() > -100:
      num1=random.randint(1,5)
      if num1 == 1:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 2:
        puck.goto(80, 166)
        goalie.goto(-10,160)
        score=0
      if num1 == 3:
        puck.goto(-35, 230)
        score=0
      if num1 == 4:
        puck.goto(-35,230)
        score=0
      if num1 == 5:
        puck.goto(-52,145)
        goalie.goto(-10,160)
        score=1
    import time
    time.sleep(2.5)
    hockey.clear()
    hockey.hideturtle()
    puck.clear()
    puck.hideturtle()
    skater.clear()
    skater.hideturtle()
    goalie.clear()
    goalie.hideturtle()
    screen.bgcolor('lightblue')
    final=turtle.Turtle()
    final.color('purple')
    final.penup()
    final.goto(-25,170)
    style=('MsSansSarif', 30, 'bold')
    if score==0: 
      final.write('Sorry, you did not score a goal.', font=style, align='center')
      final.goto(-25,50)
      final.color('green')
      final.write('SCORE: 0', font=style, align='center')
      final.goto(-25,0)
      final.write('Multiplier x2: Final Score: 0', font=style, align='center')
      final.goto(-25,-100)
      final.color('black')
      final.write('BETTER LUCK NEXT TIME', font=style, align='center')
    else:
      final.write('CONGRATS! You scored!', font=style, align='center')
      final.goto(-25,50)
      final.color('green')
      final.write('SCORE: 100', font=style, align='center')
      final.goto(-25,0)
      final.write('Multiplier x2: Final Score: 200', font=style, align='center')
      final.color('black')
      final.goto(-25,-100)
      style=('MsSansSarif',20, 'bold')
      final.write('If this is a highscore, tell Ryan for credit!', font=style, align='center')
  screen.onkey(shoot, 'down')
  
def go_forward():
  x=3
  hockey.clear()
  screen = turtle.Screen()
  screen.bgpic("NEWEST.png")
  goalie = turtle.Turtle()
  goalie.speed(15)
  goalie.penup()
  goalie.goto(-25,160)
  image='NewestGoalie.png'
  picture=turtle.Screen()
  picture.addshape(image)
  goalie.shape(image)
  skater = turtle.Turtle()
  skater.penup()
  skater.speed(100)
  skater.goto(-25,-160)
  image2='SmallerFinalSkater.png'
  picture.addshape(image2)
  skater.shape(image2)
  puck=turtle.Turtle()
  puck.penup()
  puck.speed(100)
  puck.goto(75,-226)
  def goleft():
    y=skater.ycor()
    x=skater.xcor()
    x-=50
    if skater.xcor() > -200:
      skater.goto(x,y)
  screen.onkey(goleft, 'left')
  def goright():
    y=skater.ycor()
    x=skater.xcor()
    x+=50
    if skater.xcor() < 200:
      skater.goto(x,y)
  screen.onkey(goright, 'right')
  def gofowards():
    y=skater.ycor()
    x=skater.xcor()
    y+=25
    if skater.ycor() < 70:
      skater.goto(x,y)
  screen.onkey(gofowards, 'up')
  def shoot():
    image3="TinyPuck2.png"
    picture.addshape(image3)
    puck.shape(image3)
    image4="ShootingSkater4.png"
    picture.addshape(image4)
    skater.shape(image4)
    if skater.ycor() < -100:
      num1=random.randint(1,15)
      if num1 == 1:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 2:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 3:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 4:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 5:
        puck.goto(42,175)
        score=0
      if num1 == 6:
        puck.goto(42,175)
        score=0
      if num1 == 7:
        puck.goto(42,175)
        score=0
      if num1 == 8:
        puck.goto(80,166)
        goalie.goto(-10,160)
        score=0
      if num1 == 9:
        puck.goto(80,166)
        goalie.goto(-10,160)
        score=0
      if num1 == 10:
        puck.goto(-35,230)
        score=0
      if num1 == 11:
        puck.goto(-35,230)
        score=0
      if num1 == 12:
        puck.goto(-35,230)
        score=0
      if num1 == 13:
        puck.goto(80,166)
        goalie.goto(-10,160)
        score=0
      if num1 == 14:
        puck.goto(-35,230)
        score=0
      if num1 == 15:
        puck.goto(-52,145)
        goalie.goto(-10,160)
        score=1
    elif skater.ycor() > -100:
      num1=random.randint(1,10)
      if num1 == 1:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 2:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 3:
        puck.goto(-85, 166)
        goalie.goto(-40,160)
        score=0
      if num1 == 4:
        puck.goto(80, 166)
        goalie.goto(-10,160)
        score=0
      if num1 == 5:
        puck.goto(80,166)
        goalie.goto(-10,160)
        score=0
      if num1 == 6:
        puck.goto(42,175)
        score=0
      if num1 == 7:
        puck.goto(42,175)
        score=0
      if num1 == 8:
        puck.goto(-35,230)
        score=0
      if num1 == 9:
        puck.goto(-35,230)
        score=0
      if num1 == 10:
        puck.goto(-52,145)
        goalie.goto(-10,160)
        score=1
    import time
    time.sleep(2.5)
    hockey.clear()
    hockey.hideturtle()
    puck.clear()
    puck.hideturtle()
    goalie.clear()
    goalie.hideturtle()
    skater.clear()
    skater.hideturtle()
    screen.bgcolor('lightblue')
    final=turtle.Turtle()
    final.color('purple')
    final.penup()
    final.goto(-25,170)
    style=('MsSansSarif', 30, 'bold')
    if score==0: 
      final.write('Sorry, you did not score a goal.', font=style, align='center')
      final.goto(-25,50)
      final.color('green')
      final.write('SCORE: 0', font=style, align='center')
      final.goto(-25,0)
      final.write('Multiplier x3: Final Score: 0', font=style, align='center')
      final.goto(-25,-100)
      final.color('black')
      final.write('BETTER LUCK NEXT TIME', font=style, align='center')
    else:
      final.write('CONGRATS! You scored!', font=style, align='center')
      final.goto(-25,50)
      final.color('green')
      final.write('SCORE: 100', font=style, align='center')
      final.goto(-25,-50)
      final.write('Multiplier x3: Final Score: 300', font=style, align='center')
      final.color('black')
      final.goto(-25,-150)
      style=('MsSansSarif',20, 'bold')
      final.write('If this is a highscore, tell Ryan for credit!', font=style, align='center')
  screen.onkey(shoot, 'down')

screen.onkey(go_left, 'left')
screen.onkey(go_right, 'right')
screen.onkey(go_forward, 'up')
screen.listen()
