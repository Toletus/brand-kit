#!/usr/bin/env python3
"""Gera pcb/brazil-flag-silk-white.svg: a bandeira do Brasil numa tinta só, para serigrafia.

Proporções oficiais (20 x 14 módulos): retângulo cheio, losango vazado a 1,7 módulo das bordas, círculo cheio de
raio 3,5 e a faixa vazada (meio módulo, entre os arcos de raio 8 e 8,5 com centro 2 módulos à esquerda do eixo,
na borda de baixo). Sem estrelas nem lema: não saem em serigrafia de 10 mm.

O arquivo sai no formato que tools/logo.py lê (só <path> com M, L e Z absolutos e o transform em três partes),
igual ao dos logos: para usar em outra placa, basta copiar o SVG. Nenhum contorno tem furo, de propósito:
o retângulo com o losango vazado vai em duas metades. Roda com qualquer Python 3; não precisa do KiCad.
"""
import math, os

SAIDA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "brazil-flag-silk-white.svg")


def arco(c, r, p, q, meio, n=24):
    """Pontos do arco de centro c e raio r, de p a q, passando pelo ângulo `meio`."""
    d = [(math.atan2(v[1] - c[1], v[0] - c[0]) - meio + math.pi) % (2 * math.pi) - math.pi for v in (p, q)]
    return [(c[0] + r * math.cos(meio + d[0] + (d[1] - d[0]) * i / n),
             c[1] + r * math.sin(meio + d[0] + (d[1] - d[0]) * i / n)) for i in range(n + 1)]


def pedaco(R, lado):
    """Parte do círculo acima (lado=-1) do arco de raio R da faixa, ou abaixo dele (lado=+1). y cresce para baixo."""
    cx, cy, r = -2.0, 7.0, 3.5
    d = math.hypot(cx, cy); ux, uy = cx / d, cy / d
    a = (d * d + r * r - R * R) / (2 * d); h = math.sqrt(r * r - a * a)
    p, q = (a * ux - h * uy, a * uy + h * ux), (a * ux + h * uy, a * uy - h * ux)
    u = math.atan2(uy, ux)
    return arco((0, 0), r, p, q, u if lado > 0 else u + math.pi)[:-1] + arco((cx, cy), R, q, p, u + math.pi)[:-1]


metade = lambda s: [(-10, 7 * s), (10, 7 * s), (10, 0), (8.3, 0), (0, 5.3 * s), (-8.3, 0), (-10, 0)]
cont = [metade(-1), metade(1), pedaco(8.5, -1), pedaco(8.0, 1)]
caminho = lambda c: "M" + "L".join(f"{x:.3f} {y:.3f}" for x, y in c) + "Z"
with open(SAIDA, "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 14" width="200" height="140">'
            + "".join(f'<path transform="translate(0 0) scale(1) translate(10 7)" fill="#fff" d="{caminho(c)}"/>' for c in cont)
            + "</svg>\n")
print(len(cont), "contornos ->", SAIDA)
