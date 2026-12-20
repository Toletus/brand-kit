# Toletus · Brand Kit

Ativos de marca da Toletus: logo completo, símbolo, wordmark e folha de impressão, em SVG, PNG e PDF vetorial.

A página `index.html` é o brand system completo, com as regras de uso, os contrastes medidos e os tokens.

---

## Conceito de cor

O símbolo carrega a cor e o wordmark carrega o nome. A Toletus tem uma única cor de marca, o laranja, que funciona como sinal: é o LED que acende quando o acesso é liberado. O nome fica num neutro escuro para o símbolo ser o ponto de luz.

O neutro não é preto puro. É um **grafite** `#343336`, mais macio, que combina com o metal dos equipamentos.

| Papel | Cor | Significado |
|---|---|---|
| Laranja | `#F04C23` | energia e passagem: o sinal |
| Grafite | `#343336` | engenharia e robustez: a estrutura |
| Carbono | `#0B0B0C` | tecnologia e foco: o palco |
| Branco | `#FFFFFF` | reverso / reserva |

Regra-mãe: **o símbolo acende, a estrutura sustenta.**

---

## Estrutura

```
brand-kit/
├── index.html   Brand system (página completa)
├── logo/        Lockup completo (símbolo + wordmark), vertical e horizontal
├── wordmark/    Só o nome, sem símbolo
├── symbol/      Só o símbolo, ícone de app e favicons .ico
├── print/       PDF multipágina pronto para a gráfica
├── wallpapers/  Papéis de parede (em breve)
└── social/      Templates para redes sociais (em breve)
```

### logo/ · lockup completo

| Arquivo | Uso |
|---|---|
| `toletus-logo-vertical-fundo-claro` | Símbolo laranja sobre o nome em grafite. **Uso padrão.** |
| `toletus-logo-vertical-fundo-escuro` | Símbolo laranja sobre o nome em branco, para carbono ou foto escura. |
| `toletus-logo-horizontal-fundo-claro` | Símbolo ao lado do nome em grafite. Cabeçalhos e espaços largos. |
| `toletus-logo-horizontal-fundo-escuro` | Símbolo ao lado do nome em branco. Site, display do terminal, vídeo. |
| `toletus-logo-mono-grafite` | Tudo em grafite (1 tinta), sobre fundo claro. Laser, silk de uma cor. |
| `toletus-logo-mono-branca` | Tudo em branco (1 tinta), sobre fundo escuro ou no gabinete. |

### wordmark/ · só o nome

| Arquivo | Cor | Uso |
|---|---|---|
| `toletus-wordmark-grafite` | `#343336` | Primário, sobre fundo claro. Contraste 12.55:1. |
| `toletus-wordmark-branco` | `#FFFFFF` | Reverso, sobre carbono. Contraste 19.67:1. |
| `toletus-wordmark-laranja` | `#F04C23` | Só em peças grandes de campanha. Contraste 3.64:1 sobre branco. |

### symbol/ · só o símbolo

O símbolo isolado, sem o nome, para favicon, ícone de app, avatar e espaços reduzidos.

| Arquivo | Uso |
|---|---|
| `toletus-simbolo-cor` | Laranja. Funciona em fundo claro ou escuro. Padrão. |
| `toletus-simbolo-grafite` | Monocromático `#343336`, sobre fundo claro. |
| `toletus-simbolo-branco` | Monocromático branco, sobre fundo escuro. |
| `toletus-app-icon` | Símbolo laranja sobre carbono, com cantos arredondados (1024 px). |

Cada versão do símbolo tem um `.ico` multi-resolução (16 a 256 px). O `favicon.ico` genérico usa o ícone de app. Uso: `<link rel="icon" href="favicon.ico">`.

---

## Regras rápidas

- O logo é sempre em cor chapada: laranja, grafite ou branco. **Nunca em degradê.**
- O wordmark nunca vai em cinza claro, e em laranja só em peça grande de campanha.
- O laranja pode aparecer como luz em volta ou atrás do logo (halo ou foco de fundo sobre carbono), nunca como preenchimento em degradê.
- Em telas de operação do equipamento, o laranja cobre no máximo cerca de 10% da superfície.
- Sobre grafite, o laranja dá só 3.45:1. No gabinete, prefira a versão mono gravada a laser.

---

## Formatos

- **SVG**: vetorial, para web e telas. Fundo transparente.
- **PNG**: bitmap com transparência, 4096 px no lado maior.
- **PDF**: vetorial em curvas, para gráfica (pastas `logo/` e `wordmark/`).
- **ICO**: favicon multi-resolução, 16 a 256 px.

## Impressão

`print/toletus-folha-de-impressao.pdf` traz as 11 artes em curvas, uma por página, e a tabela de cores.

| Cor | HEX | Pantone (aprox.) | CMYK |
|---|---|---|---|
| Laranja | `#F04C23` | 172 C | 0 · 68 · 85 · 6 |
| Grafite | `#343336` | 447 C | 4 · 6 · 0 · 79 |
| Carbono | `#0B0B0C` | Black 6 C | 8 · 8 · 0 · 95 |
| Branco | `#FFFFFF` | reserva do papel | 0 · 0 · 0 · 0 |

> Os arquivos estão em RGB. Os valores de Pantone são aproximações visuais e os de CMYK são a conversão matemática direta do RGB, sem perfil ICC. Antes da tiragem, aprove o Pantone no leque físico e feche o PDF/X com o perfil da gráfica.

---

## Tokens (CSS)

```css
:root {
  /* Marca */
  --brand-orange:   #F04C23;   /* energia & passagem · o sinal */
  --brand-graphite: #343336;   /* engenharia & robustez · a estrutura */
  --brand-carbon:   #0B0B0C;   /* tecnologia & foco · o palco */
  --brand-white:    #FFFFFF;

  /* Wordmark */
  --brand-wordmark:         #343336;   /* primário · grafite */
  --brand-wordmark-reverse: #FFFFFF;   /* reverso sobre carbono */

  /* Luz: o laranja como brilho, o logo sempre sólido */
  --brand-halo: drop-shadow(0 0 28px rgb(240 76 35 / .55));
  --brand-glow: radial-gradient(rgb(240 76 35 / .55), transparent 70%);

  /* Display P3 (telas modernas) */
  --brand-orange-p3:   color(display-p3 0.8701 0.3472 0.2073);
  --brand-graphite-p3: color(display-p3 0.2032 0.2001 0.2108);

  /* Tipografia */
  --font-display: "Jura", system-ui, sans-serif;
}
```
