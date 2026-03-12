import turtle
import time

ventana = turtle.Screen()
ventana.title("Juego")
ventana.bgcolor("Blue")
ventana.setup(width=600,height=600)
ventana.tracer(0)

jugador = turtle.Turtle()
jugador.shape("square")
jugador.color("green")
jugador.shapesize(stretch_wid=1, stretch_len=5)
jugador.penup()
jugador.goto(0,-230)

pelota = turtle.Turtle()
pelota.shape("circle")
pelota.color("white")
pelota.penup()
pelota.goto(0,0)
pelota.speed(4)
pelota.dx=4
pelota.dy =-4

puntuacion = 0

alerta = turtle.Turtle()
alerta.color("red")
alerta.penup()
alerta.speed(0)
alerta.goto(0,0)
alerta.hideturtle()

texto = turtle.Turtle()
texto.color("orange")
texto.penup()
texto.speed(0)
texto.goto(0,260)
texto.hideturtle()
texto.write("Puntos: 0", align="center", font = ("courier", 24, "normal"))

def mover_izquierda():
    x = jugador.xcor()
    if x > -240:
        jugador.setx(x - 40)

def mover_derecha():
    x = jugador.xcor()
    if x <240:
        jugador.setx(x + 40)

ventana.listen()
ventana.onkeypress(mover_izquierda, "Left")
ventana.onkeypress(mover_derecha, "Right")
while True:
    ventana.update()
    time.sleep(0.01)

    pelota.setx(pelota.xcor()+pelota.dx)
    pelota.sety(pelota.ycor()+pelota.dy)

    if pelota.xcor()>290 or pelota.xcor()<-290:
        pelota.dx *= -1

    if pelota.ycor()>290:
        pelota.dy *= -1

    if (pelota.ycor()> -235 and pelota.ycor()>-245) and (pelota.xcor()+55 and pelota.xcor()> jugador.xcor()- 55):
        pelota.sety(-235)
        pelota.dy *= -1
        puntuacion *= 1
        texto.clear()
        texto.write(f"Puntos: {puntuacion}" ,align="center", font= ("Arial",40,"bold"))

    if pelota.ycor() < -290:
        alerta.write("Game Over", align= "center", font=("Arial",40,"bold"))
        time.sleep(5)
        alerta.clear()
        pelota.goto(0,0)
        pelota.dy *= -1
        puntuacion = 0
        texto.clear
        texto.write("Puntos: 0", align="center", font = ("courier", 24, "normal"))