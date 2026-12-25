# Guia de Referência Rápida do Griode

Mantenha este guia visual de uma página ao lado do seu Launchpad enquanto toca.

> **Convenção de Coordenadas:** Em todos os diagramas abaixo, a **Fileira 8** é a fileira superior de pads, a **Fileira 1** é a fileira inferior, a **Col 1** é a borda esquerda e a **Col 8** é a borda direita.

---

## 1. Botões Redondos da Fileira Superior

O Griode usa apenas os **8 botões redondos ao longo da borda superior** do seu Launchpad:

```text
  [  ▲  ] [  ▼  ] [  ◀  ] [  ▶  ]   [  M1  ] [  M2  ] [  M3  ] [  M4  ]
   CIMA    BAIXO    ESQ     DIR      MENU 1   MENU 2   MENU 3   MENU 4
```

| Modelo | `▲` `▼` `◀` `▶` | `M1` (`BUTTON_1`) | `M2` (`BUTTON_2`) | `M3` (`BUTTON_3`) | `M4` (`BUTTON_4`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Launchpad Pro** | ▲ ▼ ◀ ▶ | `SESSION` | `NOTE` | `DEVICE` | `USER` |
| **Launchpad MK2 / S** | ▲ ▼ ◀ ▶ | `SESSION` | `USER 1` | `USER 2` | `MIXER` |
| **Launchpad Mini** | `1` `2` `3` `4` | `5` | `6` | `7` | `8` |

- **Pressionar outro botão de menu (`M1`–`M4`)**: alterna para aquele menu (menu ativo = **rosa forte**, demais = **rosa claro**).
- **Pressionar o botão do menu *ativo* novamente**: avança para o próximo gridget (tela) dentro daquele menu.

---

## 2. Os 4 Menus em Um Olhar

| Botão de Menu | Gridgets (aperte novamente para alternar) | Botões de Seta (`▲` `▼` `◀` `▶`) |
| :--- | :--- | :--- |
| **`M1` — Session / 5** | 1. **Controlador de Loops** *(segure pad > 1 s → Editor de Loop → `▼` Sequenciador de Passos)*<br>2. **Seletor de Escalas** | Controlador de Loops: `▲` Modo Play · `▼` Modo Rec · `◀` Voltar *(ou Apagar pad segurado)* · `▶` Play/Pause<br>Seletor de Escalas: *(sem uso)* |
| **`M2` — Note / User 1 / 6** *(padrão ao iniciar)* | **Seletor de Notas (Teclado)** — aperte `M2` novamente para alternar layouts:<br>• Melódico: **Cromático** → **Diatônico** → **Magic Tone (Tonnetz)**<br>• Bateria: **Kit 4×8** → **Kit 4×4** | `▲` / `▼` Transpor ±1 oitava<br>`◀` / `▶` Transpor ±1 semitom |
| **`M3` — Device / User 2 / 7** | 1. **Seletor de Instrumentos**<br>2. **Arpejador** *(3 páginas: `▲`/`▼`)*<br>3. **Latch** | Seletor de Instrumentos: `◀`/`▶` Trocar canal MIDI (1–16) · `▲`/`▼` Instrumento ant./próx.<br>Arpejador: `▲`/`▼` Trocar página · `◀`/`▶` Rolar passos |
| **`M4` — User / Mixer / 8** | 1. **Seletor de Cores** (teste de paleta)<br>2. **Faders do Mixer** (Volume / Chorus / Reverb)<br>3. **Tempo (BPM)** | Faders do Mixer: `▲`/`▼` Volume ↔ Chorus ↔ Reverb · `◀` Canais 1–8 · `▶` Canais 9–16<br>BPM / Seletor de Cores: *(sem uso)* |

---

## 3. Resumo dos Layouts da Grade 8×8

### `M2`: Seletor de Notas (Tela Inicial)

- **Cromático** (isomórfico em quartas): +1 semitom à direita, +5 semitons para cima (como um baixo/guitarra).
  - **Cor do canal** = Tônica da escala · **Cinza** = Na escala · **Apagado** = Fora da escala · **Rosa forte** = Tocado por você · **Rosa claro** = Tocado pelo looper/outro Launchpad.
- **Diatônico** ("sem notas erradas!"): Apenas notas da escala! +1 grau à direita, +3 graus para cima.
- **Magic Tone (Tonnetz)**: +4 semitons (terça maior) para cima, alternando +7 / −5 semitons à direita — triângulos adjacentes formam acordes maiores e menores.
- **Bateria**: Ativado automaticamente ao escolher um kit de bateria (`4×8` ou `4×4` nas 4 fileiras de baixo).

---

### `M1` → 2ª Tela: Seletor de Escalas

```text
Fil. 8: [C#][D#][  ][F#][G#][A#][  ][  ]   ← Tônica (teclas pretas)
Fil. 7: [C ][D ][E ][F ][G ][A ][B ][  ]   ← Tônica (teclas brancas)
Fil. 6: [  ][  ][  ][  ][  ][  ][  ][  ]
Fil. 5: [b2][b3][  ][b5][b6][b7][  ][  ]   ← Alternar intervalos customizados (pretas)
Fil. 4: [1 ][2 ][3 ][4 ][5 ][6 ][7 ][▶!]   ← Alternar intervalos (brancas) · Col 8 = Ouvir escala
Fil. 3: [  ][  ][  ][  ][  ][  ][  ][  ]
Fil. 2: [Maj][Dor][Phr][Lyd][Mix][Aeo][Loc][ ]  ← 7 modos gregos
Fil. 1: [Min][Ara][HM ][Hun][Fre][Blu][   ][ ]  ← Menor Harm., Árabe, Húng.Men., Húng., Freygish, Blues
```

---

### `M3` → 1ª Tela: Seletor de Instrumentos

```text
Fil. 8: [SF0 Mel][SF1 Mel][SF0 Bat][SF1 Bat]... ← SoundFont + Melódico / Bateria
Fil. 7: [Pno][PrC][Org][Gtr][Bxo][Crd][Ens][Met] ← Famílias GM 1–8
Fil. 6: [Pal][Sop][SLd][SPd][SFx][Étn][Prc][SFX] ← Famílias GM 9–16
Fil. 5: [ 1 ][ 2 ][ 3 ][ 4 ][ 5 ][ 6 ][ 7 ][ 8 ] ← Instrumento na família
Fil. 4: [V1 ][V2 ][V3 ]...                       ← Variações / Bancos (quando houver)
Fil. 3: [   Mini-teclado de teste ao vivo (3 fileiras de baixo)   ]
Fil. 2: [   Mini-teclado de teste ao vivo (3 fileiras de baixo)   ]
Fil. 1: [   Mini-teclado de teste ao vivo (3 fileiras de baixo)   ]
```
*Setas:* `◀` / `▶` = trocar canal MIDI (1–16) · `▲` / `▼` = instrumento anterior / próximo.

---

### `M3` → 2ª Tela: Arpejador (`▲` / `▼` alterna entre 3 páginas)

**Página 1 — `ARPSETUP` (`▲` a partir da tela padrão):**
```text
Fil. 8: [ON] .   .   .   .   .   .   .     ← (8,1) Ligar / Desligar Arpejador
Fil. 7:  .   .   .   .   .   .   .   .
Fil. 6: [1st][Lst][Asc][Dsc][Bnc] .  .  .  ← Ordem das Notas
Fil. 5:  .   .   .   .   .   .   .   .
Fil. 4: [Off][Scl][Buf]  .   .   .   .  .  ← Modo de Motivo (Off=Oitavas, Scale=Riff Maker, Buffer)
Fil. 3:  .   .   .   .   .   .   .   .
Fil. 2: [1st][Lst][Low][Hi ][Nxt] .  .  .  ← Tônica da Escala (para Modo Scale)
Fil. 1: [1/4][2/3][1/8][8T][1/16][16T][32][32T] ← Velocidade (pads apagados! Col 5 = padrão 1/16)
```

**Página 2 — `VELOGATE` *(tela padrão)*:**
```text
Fileiras 5–8:  Velocity (intensidade) por passo (1 = mais suave na Fil. 5, 4 = mais forte na Fil. 8)
Fileiras 2–4:  Gate / duração da nota por passo (1 = curta na Fil. 2, 3 = cheia na Fil. 4)
Fileira 1:     Tamanho do padrão e cursor (toque em qualquer coluna para definir; ◀ / ▶ rolam)
```

**Página 3 — `MOTIF` (`▼` a partir da tela padrão):**
```text
Fileiras 1–8:  Liga/desliga graus ou harmonias por coluna (Fil. 1 = tônica/0 … Fil. 8 = +7)
               Coluna vazia = pausa · Vários pads acesos na mesma coluna = acorde/harmonia
```

---

### `M3` → 3ª Tela: Latch

- Toque em **(Fileira 7, Col 2)** para alternar Latch LIGADO (rosa forte) / DESLIGADO (rosa claro).
- Quando LIGADO, tocar uma nota a mantém pressionada; tocar a mesma nota novamente a solta. Desligar o Latch solta todas as notas presas.

---

### `M1` → 1ª Tela: Controlador de Loops

- **Setas:** `▲` = Modo Play · `▼` = Modo Record · `◀` = Rebobinar (ou **segurar pad + `◀`** = Apagar loop) · `▶` = Play / Pause.
- **Toque curto (< 1 s):**
  - Em `REC` (`▼`): arma/desarma o pad para gravação (pisca rápido).
  - Em `PLAY` (`▲`): arma/desarma o pad para reprodução (pisca devagar).
  - Padrão ao iniciar (`LEARN`): inicia o modo Professor Genius/Simon-Says em um loop existente.
- **Toque longo (> 1 s):** abre o **Editor de Loop** (toque nos marcadores rosas de início/fim para cortar; `▲` volta, `▼` abre o Sequenciador de Passos).
- **Sequenciador de Passos:** 4 fileiras de baixo escolhem nota/peça da bateria; 4 fileiras de cima = 32 passos de colcheia (4 compassos). `▲` volta ao Editor de Loop.

---

### `M4` → 2ª e 3ª Telas: Faders do Mixer & Tempo (BPM)

- **Faders do Mixer:** 8 faders verticais (Fil. 1 = 0, Fil. 8 = 127). `◀` = Canais 1–8, `▶` = Canais 9–16. `▲` / `▼` alterna entre **Volume** → **Chorus** → **Reverb**.
- **Tempo (BPM):** Visor LED gigante de 2 ou 3 dígitos (50–199 BPM). Controles na fileira inferior:
  ```text
  Fil. 1: [-10] [   ] [ -1] [   ] [   ] [ +1] [   ] [+10]
          Col 1       Col 3             Col 6       Col 8
  ```

---

### Referência de Cores dos Canais MIDI (Launchpads RGB)

| Canais 1–8 (Brilhante) | Cor | Canais 9–16 (Escuro) | Cor |
| :--- | :--- | :--- | :--- |
| **Ch 1** (padrão) | Vermelho Brilhante | **Ch 9** | Vermelho Escuro |
| **Ch 2** | Âmbar Brilhante | **Ch 10** | Âmbar Escuro |
| **Ch 3** | Amarelo Brilhante | **Ch 11** | Amarelo Escuro |
| **Ch 4** | Verde Brilhante | **Ch 12** | Verde Escuro |
| **Ch 5** | Azul Celeste Brilhante | **Ch 13** | Azul Celeste Escuro |
| **Ch 6** | Azul Brilhante | **Ch 14** | Azul Escuro |
| **Ch 7** | Orquídea Brilhante | **Ch 15** | Orquídea Escuro |
| **Ch 8** | Magenta Brilhante | **Ch 16** | Magenta Escuro |
