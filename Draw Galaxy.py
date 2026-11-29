import turtle
def draw_galaxy():
    screen=turtle.Screen()
    screen.bgcolor("black")
    screen.title("Python Galaxy Spiral")
    screen.tracer(1)
    
    t=turtle.Turtle()
    t.speed(0)
    t.hideturtle()
    colors=["#4B0082","#1E90FF","#00BFFF","#8A2BE2","#FF00FF","#FFFFFF"]
    
    for i in range(500):
        t.pencolor(colors[i%6])
        t.forward(i*1.5)
        t.left(121)
        t.width(i/100+1)
        
        if i%20==0:
            t.dot(i/20,"white")
            
    screen.update()
    print("Galaxy")
    screen.exitonclick()
if __name__ == "__main__":
    draw_galaxy()    