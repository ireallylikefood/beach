#  movement code (this takes a circle back and forth and can be changed)

import turtle as t

painter = t.Turtle()

xpos = 20
speed = 20
movement = 5


for i in range(movement):
  for i in range(20):
  
    painter.hideturtle()
    painter.tracer(0, 0)
    painter.goto(xpos, 0)
    painter.circle(20)
    painter.update()
    painter.clear()
    xpos = xpos + speed
    
    if xpos == 120:
      
      for i in range(20):
        
        painter.hideturtle()
        painter.tracer(0, 0)
        painter.goto(xpos, 0)
        painter.circle(20)
        painter.update()
        painter.clear()
        xpos = xpos - speed
  
  
  

