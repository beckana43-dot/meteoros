let naveX, meteoroX, meteoroY, velocidade;
let pontos = 0;
let recorde = 0;
let gameOver = false;
let estrelas = [];

function setup() {
  createCanvas(400, 500);
  naveX = width / 2;
  // Cria 40 estrelas no fundo
  for (let i = 0; i < 40; i++) {
    estrelas.push({ x: random(width), y: random(height), vel: random(1, 3) });
  }
  reiniciarMeteoro();
}

function draw() {
  background(12, 15, 30);

  // Desenha e move as estrelas
  fill(255, 255, 255, 180);
  noStroke();
  for (let e of estrelas) {
    circle(e.x, e.y, 2);
    e.y += e.vel;
    if (e.y > height) e.y = 0;
  }

  if (!gameOver) {
    // Move e desenha a nave detalhada
    naveX = constrain(mouseX, 25, width - 25);
    desenharNave(naveX, 450);

    // Move e desenha o meteoro detalhado
    desenharMeteoro(meteoroX, meteoroY);
    meteoroY += velocidade;

    // Pontuação
    if (meteoroY > height + 20) {
      pontos++;
      if (pontos > recorde) recorde = pontos;
      reiniciarMeteoro();
    }

    // Colisão
    if (dist(naveX, 450, meteoroX, meteoroY) < 35) {
      gameOver = true;
    }

    // Placar e Recorde
    fill(255);
    textSize(18);
    textAlign(LEFT);
    text("Pontos: " + pontos, 15, 30);
    textAlign(RIGHT);
    text("Recorde: " + recorde, width - 15, 30);
  } else {
    // Tela de Game Over
    fill(255, 80, 80);
    textSize(34);
    textAlign(CENTER);
    text("GAME OVER", width / 2, height / 2 - 20);
    fill(255);
    textSize(18);
    text("Pontos: " + pontos + " | Recorde: " + recorde, width / 2, height / 2 + 20);
    text("Clique para jogar novamente", width / 2, height / 2 + 55);
  }
}

function desenharNave(x, y) {
  // Propulsor (fogo)
  fill(255, 150, 0);
  triangle(x - 8, y + 20, x + 8, y + 20, x, y + random(28, 38));
  // Corpo e asas
  fill(0, 190, 255);
  triangle(x, y - 25, x - 22, y + 20, x + 22, y + 20);
  // Cabine
  fill(220, 245, 255);
  ellipse(x, y, 10, 18);
}

function desenharMeteoro(x, y) {
  fill(160, 80, 50);
  circle(x, y, 42);
  fill(110, 50, 30);
  circle(x - 8, y - 6, 10);
  circle(x + 9, y + 5, 12);
  circle(x - 3, y + 10, 7);
}

function reiniciarMeteoro() {
  meteoroX = random(25, width - 25);
  meteoroY = -20;
  velocidade = 5 + pontos * 0.5;
}

function mousePressed() {
  if (gameOver) {
    pontos = 0;
    gameOver = false;
    reiniciarMeteoro();
  }
}
