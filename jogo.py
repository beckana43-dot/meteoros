import turtle
import random
import time

# Configuração da tela
tela = turtle.Screen()
tela.title("Desvie dos Meteoros")
tela.bgcolor("#0c0f1e")
tela.setup(width=400, height=500)
tela.tracer(0)

# Estrelas no fundo
estrelas = []
for _ in range(30):
    e = turtle.Turtle()
    e.shape("circle")
    e.color("white")
    e.shapesize(0.15, 0.15)
    e.penup()
    e.goto(random.randint(-190, 190), random.randint(-240, 240))
    estrelas.append(e)

# Nave (Corpo + Propulsor)
fogo = turtle.Turtle()
fogo.shape("triangle")
fogo.color("#ff9600")
fogo.shapesize(0.6, 0.8)
fogo.setheading(270)
fogo.penup()

nave = turtle.Turtle()
nave.shape("triangle")
nave.color("#00beff")
nave.shapesize(1.4, 1.4)
nave.setheading(90)
nave.penup()
nave.goto(0, -200)

# Meteoro e cratera
meteoro = turtle.Turtle()
meteoro.shape("circle")
meteoro.color("#a05032")
meteoro.shapesize(1.8, 1.8)
meteoro.penup()
meteoro.goto(random.randint(-170, 170), 230)

cratera = turtle.Turtle()
cratera.shape("circle")
cratera.color("#6e321e")
cratera.shapesize(0.6, 0.6)
cratera.penup()

# Placar
placar = turtle.Turtle()
placar.color("white")
placar.penup()
placar.hideturtle()

velocidade = 5
pontos = 0
recorde = 0
game_over = False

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

while True:
    tela.update()
    placar.clear()

    # Anima estrelas
    for e in estrelas:
        e.sety(e.ycor() - 2)
        if e.ycor() < -250:
            e.goto(random.randint(-190, 190), 250)

    if not game_over:
        # Atualiza posição do fogo e cratera
        fogo.goto(nave.xcor(), nave.ycor() - 18 + random.randint(-3, 2))
        cratera.goto(meteoro.xcor() - 6, meteoro.ycor() + 5)

        placar.goto(-180, 215)
        placar.write(f"Pontos: {pontos}   Recorde: {recorde}", font=("Arial", 13, "bold"))

        meteoro.sety(meteoro.ycor() - velocidade)

        if meteoro.ycor() < -250:
            pontos += 1
            if pontos > recorde:
                recorde = pontos
            velocidade += 0.4
            meteoro.goto(random.randint(-170, 170), 230)

        if nave.distance(meteoro) < 30:
            game_over = True
    else:
        placar.goto(0, 0)
        placar.write(f"GAME OVER\nPontos: {pontos} | Recorde: {recorde}\nAperte ESPAÇO", align="center", font=("Arial", 15, "bold"))

    time.sleep(0.016)
