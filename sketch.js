let naveX;
let meteoroX, meteoroY, velocidade;
let pontos = 0;
let gameOver = false;

function setup() {
  createCanvas(400, 500);
  naveX = width / 2;
  reiniciarMeteoro();
}

function draw() {
  background(20);

  if (!gameOver) {
    // Desenha e move a nave (segue o mouse)
    naveX = constrain(mouseX, 20, width - 20);
    fill(0, 200, 255);
    triangle(naveX, 430, naveX - 20, 470, naveX + 20, 470);

    // Desenha e move o meteoro
    fill(255, 100, 50);
    ellipse(meteoroX, meteoroY, 40, 40);
    meteoroY += velocidade;

    // Verifica se desviou (pontua)
    if (meteoroY > height) {
      pontos++;
      reiniciarMeteoro();
    }

    // Verifica colisão
    let distancia = dist(naveX, 450, meteoroX, meteoroY);
    if (distancia < 35) {
      gameOver = true;
    }

    // Placar
    fill(255);
    textSize(20);
    text("Pontos: " + pontos, 20, 35);
  } else {
    // Tela de Fim de Jogo
    fill(255, 80, 80);
    textSize(32);
    textAlign(CENTER);
    text("GAME OVER", width / 2, height / 2);
    textSize(18);
    fill(255);
    text("Pontos: " + pontos + "\nClique para reiniciar", width / 2, height / 2 + 40);
  }
}

function reiniciarMeteoro() {
  meteoroX = random(20, width - 20);
  meteoroY = 0;
  velocidade = 5 + pontos * 0.5;
}

function mousePressed() {
  if (gameOver) {
    pontos = 0;
    gameOver = false;
    textAlign(LEFT);
    reiniciarMeteoro();
  }
}