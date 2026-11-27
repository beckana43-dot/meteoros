import turtle
import random
import time

# Configuração da tela
tela = turtle.Screen()
tela.title("Desvie dos Meteoros")
tela.bgcolor("#141414")
tela.setup(width=400, height=500)
tela.tracer(0)

# Nave
nave = turtle.Turtle()
nave.shape("triangle")
nave.color("#00c8ff")
nave.setheading(90)
nave.penup()
nave.goto(0, -200)

# Meteoro
meteoro = turtle.Turtle()
meteoro.shape("circle")
meteoro.color("#ff6432")
meteoro.shapesize(1.5, 1.5)
meteoro.penup()
meteoro.goto(random.randint(-170, 170), 230)

# Placar
placar = turtle.Turtle()
placar.color("white")
placar.penup()
placar.hideturtle()

velocidade = 5
pontos = 0
game_over = False

# Controles
def ir_esquerda():
    if not game_over and nave.xcor() > -170:
        nave.setx(nave.xcor() - 25)

def ir_direita():
    if not game_over and nave.xcor() < 170:
        nave.setx(nave.xcor() + 25)

def reiniciar():
    global pontos, velocidade, game_over
    if game_over:
        pontos = 0
        velocidade = 5
        nave.goto(0, -200)
        meteoro.goto(random.randint(-170, 170), 230)
        game_over = False

tela.listen()
tela.onkeypress(ir_esquerda, "Left")
tela.onkeypress(ir_direita, "Right")
tela.onkeypress(reiniciar, "space")

# Loop principal
while True:
    tela.update()
    placar.clear()

    if not game_over:
        placar.goto(-180, 210)
        placar.write(f"Pontos: {pontos}", font=("Arial", 14, "bold"))
        meteoro.sety(meteoro.ycor() - velocidade)

        if meteoro.ycor() < -250:
            pontos += 1
            velocidade += 0.4
            meteoro.goto(random.randint(-170, 170), 230)

        if nave.distance(meteoro) < 28:
            game_over = True
    else:
        placar.goto(0, 0)
        placar.write(f"GAME OVER\nPontos: {pontos}\nAperte ESPAÇO", align="center", font=("Arial", 16, "bold"))

    time.sleep(0.016)