# Arpejador & Criador de Riffs

Cada um dos 16 canais MIDI do Griode tem seu próprio **Arpejador** independente — capaz de criar desde linhas pulsantes de baixo sintetizado dos anos 80 até grooves complexos de velocity/gate e riffs generativos dentro da escala.

Para abrir o Arpejador do canal atual:
1. Aperte **`M3`** (`DEVICE` / `USER 2` / `7`) → Seletor de Instrumentos.
2. Aperte **`M3`** **novamente** → **Arpejador**.

---

## Navegando pelas 3 Páginas do Arpejador

O Arpejador possui **3 páginas empilhadas verticalmente**. Use as setas **`▲` (`UP`)** e **`▼` (`DOWN`)** para navegar entre elas:

```text
   ▲   Página 1: ARPSETUP   — Liga/Desliga, Ordem das Notas, Modo de Motivo, Tônica, Velocidade
   │
       Página 2: VELOGATE   — Velocity por Passo, Duração (Gate), Tamanho do Padrão  (padrão)
   │
   ▼   Página 3: MOTIF      — Oitavas, Graus da Escala ou Harmonias por Passo
```

- **`▲` (`UP`) / `▼` (`DOWN`)**: Alterna entre `ARPSETUP` ↔ `VELOGATE` ↔ `MOTIF`.
- **`◀` (`LEFT`) / `▶` (`RIGHT`)**: Rola a janela de 8 colunas para esquerda/direita em `VELOGATE` e `MOTIF` (permitindo padrões com mais de 8 passos!).

---

## Página 1: `ARPSETUP` (`▲` a partir da tela padrão)

```text
Fil. 8: [ON ]  .    .    .    .    .    .    .    ← (8,1) Ligar / Desligar Arpejador
Fil. 7:  .     .    .    .    .    .    .    .
Fil. 6: [1st][Lst][Asc][Dsc][Bnc]  .    .    .    ← Ordem das Notas (Cols 1–5)
Fil. 5:  .     .    .    .    .    .    .    .
Fil. 4: [Off][Scl][Buf]  .    .    .    .    .    ← Modo de Motivo (Cols 1–3)
Fil. 3:  .     .    .    .    .    .    .    .
Fil. 2: [1st][Lst][Low][Hi ][Nxt]  .    .    .    ← Tônica da Escala (Cols 1–5)
Fil. 1: [1/4][2/3][1/8][8T][1/16][16T][32][32T]   ← Velocidade / Intervalo (pads apagados!)
```

*(Opções ativas acendem em **rosa forte**; opções inativas acendem em **rosa claro**.)*

### 1. Ligar / Desligar — `(Fileira 8, Col 1)`

Toque no pad superior esquerdo para ligar o Arpejador (**ON**, rosa forte) ou desligá-lo (**OFF**, rosa claro). Quando desligado, as notas passam direto para o FluidSynth sem alteração.

### 2. Ordem das Notas — `Fileira 6, Cols 1–5`

Define a ordem em que as notas pressionadas (seu buffer de notas) são percorridas:

| Col | Modo | Comportamento |
| :---: | :--- | :--- |
| **1** | **First (Primeira)** *(padrão)* | Notas recém-pressionadas entram na posição atual de reprodução e soam imediatamente. |
| **2** | **Last (Última)** | Novas notas são adicionadas ao final das notas já seguradas. *(Nota: possui um bug conhecido em `arpeggiator.py` ao adicionar notas com `next_note > 0` — prefira as Cols 1, 3, 4 ou 5.)* |
| **3** | **Ascending (Ascendente)** | Toca as notas pressionadas da mais grave para a mais aguda. |
| **4** | **Descending (Descendente)** | Toca as notas pressionadas da mais aguda para a mais grave. |
| **5** | **Bouncing (Vai-e-Volta)** | Arpejo em pêndulo (sobe e desce) pelas notas pressionadas. |

### 3. Modo de Motivo — `Fileira 4, Cols 1–3`

Controla o que significam as fileiras na **Página 3 (`MOTIF`)**! Este é o segredo do **Criador de Riffs** do Griode:

| Col | Modo | O Que Cada Fileira em `MOTIF` (Fileiras 1–8) Toca |
| :---: | :--- | :--- |
| **1** | **Desligado (`Disabled`)** *(padrão)* | Arpejador clássico: usa a nota atual do buffer como uma escala de 1 nota, então Fileira 1 = fundamental, Fileira 2 = **+1 oitava**, Fileira 3 = **+2 oitavas**, etc.! |
| **2** | **Escala (`Scale` — "Criador de Riffs")** | Mapeia as fileiras de motivo para a **Escala global** (do Seletor de Escalas), ancorada na nota segurada escolhida por **Tônica da Escala** (Fileira 2). Segure um único pad e o Griode toca um riff melódico completo no tom! |
| **3** | **Buffer** | Mapeia as fileiras de motivo diretamente para as **notas que você está segurando** (Fileira 1 = 1ª nota do buffer, Fileira 2 = 2ª nota, Fileira 3 = 3ª nota, subindo por oitavas ao dar a volta). |

### 4. Tônica da Escala (`Scale Key Root`) — `Fileira 2, Cols 1–5`

Quando **Modo de Motivo = Escala** (Fileira 4, Col 2) e você segura várias notas, isso decide qual nota pressionada vira a raiz da escala:

| Col | Opção | Nota Raiz Utilizada |
| :---: | :--- | :--- |
| **1** | **First** *(padrão)* | Primeira nota do buffer |
| **2** | **Last** | Última nota do buffer |
| **3** | **Lower** | Nota mais grave segurada no momento |
| **4** | **Higher** | Nota mais aguda segurada no momento |
| **5** | **Next** | Avança pelas notas seguradas a cada passo (combina arpejo + motivos em escala!) |

### 5. Velocidade / Intervalo de Passo — `Fileira 1, Cols 1–8`

> **Nota de Interface Oculta:** A Fileira 1 em `ARPSETUP` atualmente fica **apagada (escura)**, mas todos os 8 pads estão ativos e respondem ao toque!

O relógio do Griode roda a **24 ticks por semínima**. Tocar na Fileira 1 define quantos ticks passam entre cada passo do arpejador:

| Col | Ticks | Valor Musical |
| :---: | :---: | :--- |
| **1** | `24` | Semínima (`1/4`) |
| **2** | `16` | Tercina de semínima (`2/3` de tempo) |
| **3** | `12` | Colcheia (`1/8`) |
| **4** | `8` | Tercina de colcheia (`1/8T`) |
| **5** | `6` | **Semicolcheia (`1/16`) — *padrão*** |
| **6** | `4` | Tercina de semicolcheia (`1/16T`) |
| **7** | `3` | Fusa (`1/32`) |
| **8** | `2` | Tercina de fusa (`1/32T`) |

---

## Página 2: `VELOGATE` *(Tela Padrão)*

`VELOGATE` controla o **ritmo, intensidade, duração da nota e tamanho do padrão** de cada passo do arpejo (tamanho padrão = **4 passos**):

```text
Fil. 8: [V]  .   .   .   .   .   .   .   ┐
Fil. 7: [V]  .  [V]  .   .   .   .   .   │  Velocity (1–4 → MIDI 31, 62, 93, 124)
Fil. 6: [V]  .  [V]  .   .   .   .   .   │  Verde-limão = passo ativo; Cinza = pausa
Fil. 5: [V] [V] [V] [V]  .   .   .   .   ┘
Fil. 4: [G]  .   .   .   .   .   .   .   ┐
Fil. 3: [G] [G]  .  [G]  .   .   .   .   │  Gate / Duração (1–3 terços do passo)
Fil. 2: [G] [G] [G] [G]  .   .   .   .   ┘  Verde-água = passo ativo; Cinza = pausa
Fil. 1: [●] [●] [●] [●] [·] [·] [·] [·]  ←  Tamanho do padrão e cursor (rosa = tocando)
        P1  P2  P3  P4  P5  P6  P7  P8
```

- **Fileira 1 (Tamanho do Padrão & Cursor):**
  - Pads **verde brilhante** estão dentro do padrão ativo; pads **cinza** estão além do fim do padrão; o passo atual pisca em **rosa forte**.
  - **Toque em qualquer pad da Fileira 1** para ajustar imediatamente o tamanho do padrão até aquela coluna! (Quer um padrão de 8 passos? Toque em `(1, 8)`. Quer uma polirritmia hipnótica de 5 ou 7 passos? Toque em `(1, 5)` ou `(1, 7)`!)
  - Para padrões maiores que 8 passos, aperte **`▶` (`RIGHT`)** para rolar a janela e toque na Fileira 1 mais adiante.
- **Fileiras 2–4 (Gate / Duração da Nota):**
  - Toque na Fileira 2 para notas curtas *staccato* (`1/3` do passo), Fileira 3 para médias (`2/3`) ou Fileira 4 para *legato* cheio (`3/3`).
- **Fileiras 5–8 (Velocity / Acentuação):**
  - Toque da Fileira 5 (mais suave, velocity `31`) até a Fileira 8 (acento mais forte, velocity `124`) para esculpir o groove!
- **Dica de cor:** Se um passo não tiver nenhuma nota ativada na página `MOTIF` (pausa/silêncio), suas barras de Velocity e Gate escurecem para **cinza** em vez de verde.

---

## Página 3: `MOTIF` (`▼` a partir da tela padrão)

`MOTIF` permite programar **qual(is) altura(s)** disparam em cada passo do padrão:

```text
Fil. 8:  .   .   .   .   .   .   .   .   ← Grau +7 (ex.: 8º grau / +7 oitavas)
Fil. 7:  .   .   .   .   .   .   .   .   ← Grau +6
Fil. 6:  .   .   .   .   .   .   .   .   ← Grau +5
Fil. 5:  .   .   .   .   .   .   .   .   ← Grau +4 (5ª na escala)
Fil. 4:  .   .   .   .   .   .   .   .   ← Grau +3 (4ª na escala)
Fil. 3:  .   .   .   .   .   .   .   .   ← Grau +2 (3ª na escala)
Fil. 2:  .   .  [●]  .   .   .   .   .   ← Grau +1 (2ª na escala, ou +1 oitava no modo Off)
Fil. 1: [●]  .   .   .   .   .   .   .   ← Grau  0 (Tônica / Fundamental)
        P1  P2  P3  P4  P5  P6  P7  P8
```

- **Toque em qualquer pad** para ligar ou desligar aquele grau/harmonia naquele passo.
- **Coluna vazia** = pausa (silêncio naquele passo!).
- **Vários pads acesos na mesma coluna** = acorde ou intervalo simultâneo!
- Pads ativos brilham em **verde brilhante** (velocity ≥ 2) ou **cinza escuro** (velocity = 1) e piscam em **rosa forte** quando o cursor passa por eles.

---

## Receitas Práticas

### Receita 1: Linha de Baixo Sintetizado Clássica dos Anos 80 (Pulo de Oitava)

Inspirada no [Vídeo Demo #4](https://www.youtube.com/watch?v=pRFFJKflDMU) do Jérôme:

1. Abra o **Seletor de Instrumentos** (`M3`), escolha **Baixo** (`Fileira 7, Col 5`) e depois **Synth Bass 1** ou **Synth Bass 2** (`Fileira 5, Col 7` ou `8`).
2. Aperte **`M3`** novamente para abrir o **Arpejador** (página `VELOGATE`).
3. Aperte **`▲`** (`UP`) para ir até `ARPSETUP` e toque em **`(Fileira 8, Col 1)`** para ligar o Arpejador (fica rosa forte). Deixe o Modo de Motivo na Col 1 (`DISABLED` = oitavas).
4. Aperte **`▼`** (`DOWN`) duas vezes para chegar à página **`MOTIF`**.
   Por padrão, os Passos 1–4 têm a Fileira 1 acesa (`[●] [●] [●] [●]`).
5. Toque para esculpir um padrão pulsante de oitavas:
   - **Passo 1:** mantenha `Fileira 1` LIGADA (tônica grave)
   - **Passo 2:** deixe `Fileira 1` DESLIGADA (pausa)
   - **Passo 3:** desligue `Fileira 1` e ligue `Fileira 2` (+1 oitava!)
   - **Passo 4:** deixe `Fileira 1` DESLIGADA (pausa)
6. Volte para o **Seletor de Notas** (`M2`), aperte `▼` se precisar descer uma oitava e segure qualquer nota grave — baixo de oitava instantâneo estilo *Stranger Things* / disco anos 80! Segure duas ou três notas para criar uma linha completa.

### Receita 2: Criador de Riffs Generativos Sem Usar as Mãos

1. Escolha uma escala **Menor** ou **Dórica** no [Seletor de Escalas](tocando-escalas-e-bateria.md#o-seletor-de-escalas-m1--2ª-tela).
2. No Canal 1, escolha um sintetizador percussivo ou guitarra elétrica no **Seletor de Instrumentos** (`M3`).
3. Abra o **Arpejador** (`M3` novamente) → `▲` (`ARPSETUP`):
   - Ligue o Arpejador em **`(Fileira 8, Col 1)`**.
   - Ative **Modo de Motivo = Escala** em **`(Fileira 4, Col 2)`**.
   - Opcionalmente toque em **`(Fileira 1, Col 3)`** (`1/8`) ou **`(Fileira 1, Col 5)`** (`1/16`).
4. Vá para **`VELOGATE`** (`▼`) e toque em **`(Fileira 1, Col 8)`** para criar um padrão de 8 passos. Varie os valores de velocity nas Fileiras 5–8 para dar dinâmica.
5. Vá para **`MOTIF`** (`▼`) e desenhe uma melodia subindo e descendo nas Colunas 1–8 (lembre-se: Fileira 1 = tônica, Fileira 3 = 3ª, Fileira 5 = 5ª, Fileira 8 = oitava!).
6. Aperte **`M3`** mais uma vez para abrir o **Latch** e toque em **`(Fileira 7, Col 2)`** para ligar o Latch.
7. Vá para o **Seletor de Notas** (`M2`) e dê um toque em uma única nota — seu riff toca continuamente sem você precisar segurar nada! Agora mude para o **Canal 2** (`M3` → `▶`), escolha um synth lead ou bateria e improvise por cima do seu próprio riff!

---

**Próximo:** Grave loops multipista, programe batidas de bateria e experimente o Modo Aprender em [Looper, Sequenciador de Passos & Modo Aprender](looper-e-sequenciador.md).
