# Tocando Notas, Escalas & Baterias

Quando o Griode inicia, ele abre diretamente no **Seletor de Notas** (`M2`: `NOTE` / `USER 1` / `6`) em **Dó Maior (C Major)** no **Canal 1**. Este guia cobre todos os layouts de teclado, mapas de bateria e o **Seletor de Escalas**.

---

## O Seletor de Notas (`M2`)

### Legenda de Cores (Modos Melódicos)

| Cor do Pad (RGB) | Significado |
| :--- | :--- |
| **Cor do Canal** *(ex.: Vermelho no Ch 1)* | **Nota tônica (raiz)** da tonalidade/escala atual (ex.: todos os `C` em Dó Maior). |
| **Cinza / Branco** | Demais notas **pertencentes à escala atual** (como as teclas brancas do piano em Dó Maior). |
| **Apagado (Preto)** | Notas **fora da escala atual** (ainda tocáveis nos modos Cromático e Magic Tone!). |
| **Rosa Forte** | Nota atualmente **tocada por você** (todos os pads com essa mesma altura acendem juntos!). |
| **Rosa Claro** | Nota atualmente tocada neste canal pelo **Looper** ou por **outro controlador conectado**. |

### Controles das Setas no Seletor de Notas

As quatro setas acendem na cor do canal ativo e transpõem a grade:

| Botão | Ação |
| :---: | :--- |
| **`▲` (`UP`)** | Sobe a grade em **+1 oitava** (+12 semitons) |
| **`▼` (`DOWN`)** | Desce a grade em **−1 oitava** (−12 semitons) |
| **`◀` (`LEFT`)** | Desce a grade em **−1 semitom** (−1) |
| **`▶` (`RIGHT`)** | Sobe a grade em **+1 semitom** (+1) |

*(A tônica inicial padrão no canto inferior esquerdo `(Fileira 1, Col 1)` é a nota MIDI `48` = **C3**.)*

---

### Alternando os Layouts do Teclado (Aperte `M2` Novamente)

Enquanto estiver no Seletor de Notas, pressionar **`M2`** (`NOTE` / `USER 1` / `6`) novamente alterna entre três layouts melódicos:

#### 1. Layout Cromático *(Padrão)*

Uma **grade isomórfica em quartas** (exatamente como as cordas de um contrabaixo ou as cordas mais graves da guitarra/violão):
- Mover **1 pad para a direita** = **+1 semitom** (meio-tom).
- Mover **1 pad para cima** = **+5 semitons** (quarta justa).

Como os intervalos entre pads nunca mudam, **qualquer desenho de acorde ou melodia pode ser deslocado para qualquer lugar da grade** para transpor de tom!

```text
Fil. 4:  A#3  B3  [C4]  C#4  D4   D#4  E4   F4
Fil. 3:  F3   F#3  G3   G#3  A3   A#3  B3  [C4]
Fil. 2: [C3]  C#3  D3   D#3  E3   F3   F#3  G3    ← (exemplo deslocado; padrão Fil. 1 Col 1 = C3)
Fil. 1:  ...
```
Notas padrão exatas (com `root = 48 = C3` no canto inferior esquerdo `(1,1)`):
- `(Fil. 1, Col 1)` = `C3`, `(Fil. 1, Col 8)` = `G3`
- `(Fil. 2, Col 1)` = `F3`, `(Fil. 2, Col 8)` = `C4`
- `(Fil. 8, Col 8)` = `F#6` (abrangendo 3,5 oitavas!)

#### 2. Layout Diatônico ("Sem Notas Erradas")

Aperte **`M2`** uma vez a partir do Cromático para entrar no **modo Diatônico**.

- **Todas as notas fora da escala são removidas** — absolutamente todos os pads da grade pertencem à tonalidade e escala atuais!
- Mover **1 pad para a direita** = **+1 grau da escala**.
- Mover **1 pad para cima** = **+3 graus da escala** (uma quarta diatônica).
- O pad inferior esquerdo se alinha automaticamente à tônica do tom atual (ex.: `E3` se você escolher Mi Menor).

> **Dica (Improvisando sem teoria musical):** Escolha uma tonalidade e escala no Seletor de Escalas (por exemplo, **Mi Menor** ou **Lá Blues**), mude para o **modo Diatônico** e explore os pads livremente. É literalmente impossível tocar uma nota fora do tom — tornando muito fácil solar ou improvisar com outros músicos!

#### 3. Layout Magic Tone (Tonnetz / Tabela Harmônica)

Aperte **`M2`** novamente a partir do Diatônico para entrar no modo **Magic Tone (Tonnetz)**:
- Mover **1 pad para cima** = **+4 semitons** (terça maior).
- Mover **1 pad para a direita** alterna **+7 semitons** (quinta justa) e **−5 semitons** (quarta abaixo), percorrendo o Ciclo das Quintas pelas colunas (`C → G → D → A → E → B → F# → C#`).

Por que se chama "magic"? Porque **quaisquer três pads adjacentes formando um triângulo tocam uma tríade maior ou menor!**
- Triângulo `(1,1) + (2,1) + (1,2)` = **C – E – G** (Dó Maior).
- Triângulo adjacente `(2,1) + (1,2) + (2,2)` = **E – G – B** (Mi Menor).

Aperte **`M2`** mais uma vez para voltar ao modo **Cromático**.

---

### Resposta de Velocidade (Dinâmica)

Em controladores sensíveis à velocidade (como o **Launchpad Pro**), o Griode aplica uma curva suave (`63 + velocity // 2`) para que toques leves continuem claramente audíveis enquanto batidas fortes produzem acentos dinâmicos marcantes. Em controladores sem sensibilidade à velocidade (MK2, S, Mini), os pads enviam velocidade máxima (`127`).

---

## Layouts de Bateria (Drumkit)

Sempre que você seleciona um instrumento de **bateria** em um canal no [Seletor de Instrumentos](instrumentos-e-som.md#seletor-de-instrumentos-m3--1ª-tela), o Griode **alterna automaticamente** o Seletor de Notas daquele canal para o modo Bateria! Voltar para um instrumento melódico restaura automaticamente seu layout melódico.

Os pads mapeados acendem na **cor do canal**; pads não mapeados ficam apagados. Apertar **`M2`** na bateria alterna entre dois layouts nas **4 fileiras inferiores** (Fileiras 1–4):

### Layout 1: `FOUR_EIGHT` (Kit Completo 4×8 — *Padrão*)

| Fileira | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 | Col 6 | Col 7 | Col 8 |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Fil. 4** | Crash 1 *(49)* | Crash 2 *(57)* | Splash *(55)* | China *(52)* | Cúpula Ride *(53)* | Ride 2 *(59)* | Ride 1 *(51)* | — |
| **Fil. 3** | Tom Agudo *(50)* | Tom Méd-Ag *(48)* | Tom Méd-Gr *(47)* | Tom Grave *(45)* | Surdo Ag *(43)* | Surdo Gr *(41)* | — | Chimbal Ab *(46)* |
| **Fil. 2** | Caixa Elét. *(40)* | Caixa Acúst. *(38)* | Aro *(37)* | — | Palma *(39)* | Pandeiro *(54)* | — | Chimbal Fech *(42)* |
| **Fil. 1** | Bumbo 1 *(36)* | Bumbo Acúst. *(35)* | — | — | Claves *(75)* | Sino Vaca *(56)* | — | Chimbal Pé *(44)* |

*(Os números em itálico são os números de nota General MIDI de percussão.)*

### Layout 2: `FOUR_FOUR` (Kit Compacto 4×4 Estilo MPC)

Aperte **`M2`** uma vez na bateria para mudar para o layout compacto 4×4 no canto inferior esquerdo:

| Fileira | Col 1 | Col 2 | Col 3 | Col 4 |
| :---: | :--- | :--- | :--- | :--- |
| **Fil. 4** | Splash *(55)* | Crash 1 *(49)* | Sino Vaca *(56)* | Crash 2 *(57)* |
| **Fil. 3** | Surdo Gr *(41)* | Surdo Ag *(43)* | Tom Méd-Gr *(47)* | Tom Agudo *(50)* |
| **Fil. 2** | Caixa Elét. *(40)* | Caixa Acúst. *(38)* | Chimbal Ab *(46)* | Cúpula Ride *(53)* |
| **Fil. 1** | Aro *(37)* | Bumbo 1 *(36)* | Chimbal Fech *(42)* | Ride 1 *(51)* |

---

## O Seletor de Escalas (`M1` → 2ª Tela)

O Seletor de Escalas controla a **tonalidade e escala globais** compartilhadas por todos os controladores e canais (bem como pelo modo de Motivo em Escala do Arpejador).

Para abri-lo:
1. Aperte **`M1`** (`SESSION` / `5`) para entrar no Menu 1 (abre o Controlador de Loops).
2. Aperte **`M1`** **novamente** para ir ao **Seletor de Escalas**.

### Layout Visual

```text
Fil. 8 (Magenta): [C#] [D#]  .   [F#] [G#] [A#]  .    .     ← Tônica (sustenidos/bemóis)
Fil. 7 (Magenta): [C ] [D ] [E ] [F ] [G ] [A ] [B ]  .     ← Tônica (notas naturais)
Fil. 6:            .    .    .    .    .    .    .    .
Fil. 5 (Azul):    [b2] [b3]  .   [b5] [b6] [b7]  .    .     ← Intervalos customizados
Fil. 4 (Azul):    [1 ] [2 ] [3 ] [4 ] [5 ] [6 ] [7 ] [▶!]   ← Intervalos + Col 8 = Tocar escala
Fil. 3:            .    .    .    .    .    .    .    .
Fil. 2 (Verde):   [Maj][Dor][Phr][Lyd][Mix][Aeo][Loc] .     ← 7 modos gregos
Fil. 1 (Verde):   [Min][Ara][HM ][Hun][Fre][Blu] .    .     ← 6 escalas adicionais
```

As seleções ativas brilham em **rosa forte**.

### Como Usar Cada Área

1. **Escolher a Tônica / Tom (Fileiras 7–8, Magenta):**
   Organizado como um teclado de piano de uma oitava (`C D E F G A B` na Fileira 7; `C# D# _ F# G# A#` na Fileira 8). Tocar qualquer tecla reproduz aquela tônica para você ouvir e transpõe imediatamente o tom global.
2. **Escolher uma Escala ou Modo Pronto (Fileiras 1–2, Verde):**
   Toque em qualquer pad verde para selecionar uma das **13 escalas integradas**:

   **Fileira 2 — Os 7 Modos Gregos:**

   | Col | Nome | Notas (em C) | Caráter / Clima |
   | :---: | :--- | :--- | :--- |
   | **1** | **Maior (Jônio)** *(padrão)* | `C D E F G A B` | Brilhante, alegre, pop e clássico |
   | **2** | **Dórico** | `C D Eb F G A Bb` | Menor com 6ª brilhante; jazz, funk, soul |
   | **3** | **Frígio** | `C Db Eb F G Ab Bb` | Tensão sombria, espanhol / flamenco |
   | **4** | **Lídio** | `C D E F# G A B` | Sonhador, flutuante, trilhas de ficção científica |
   | **5** | **Mixolídio** | `C D E F G A Bb` | Maior com toque blues; rock, jam bands |
   | **6** | **Eólio (Menor Natural)** | `C D Eb F G Ab Bb` | Menor natural clássico; emotivo, cinematográfico |
   | **7** | **Lócrio** | `C Db Eb F Gb Ab Bb` | Tenso, dissonante, diminuto |

   **Fileira 1 — Menor Harmônica, Escalas do Mundo e Blues:**

   | Col | Nome | Notas (em C) | Caráter / Clima |
   | :---: | :--- | :--- | :--- |
   | **1** | **Menor Harmônica** (`MINOR`) | `C D Eb F G Ab B` | Menor dramática clássica / neoclássica |
   | **2** | **Árabe (Maior Harmônica Dupla)** | `C Db E F G Ab B` | Oriente Médio / flamenco |
   | **3** | **Húngara Menor** | `C D Eb F# G Ab B` | Dramática, Leste Europeu / cigana |
   | **4** | **Húngara** | `C D Eb F# G Ab Bb` | Folclore / Leste Europeu com 7ª menor |
   | **5** | **Freygish (Frígio Dominante)** | `C Db E F G Ab Bb` | Klezmer, flamenco, Oriente Médio |
   | **6** | **Blues** | `C Eb F F# G Bb` | Escala de 6 notas para solos de blues e rock |

3. **Criar ou Ajustar uma Escala Customizada (Fileiras 4–5, Azul):**
   As Fileiras 4–5 mostram quais intervalos (em relação à tônica) estão atualmente na sua escala. Toque em qualquer pad (exceto a tônica `1` em `(4, 1)`, que é sempre mantida) para adicionar ou remover aquele intervalo — a nota soa ao alternar! Quer uma escala pentatônica? Comece da Maior e desligue `4` e `7` (ou comece da Eólio e desligue `2` e `b6`).
4. **Ouvir a Escala (`Fileira 4, Col 8`, Gatilho Cinza/Verde):**
   Toque no pad mais à direita da Fileira 4 para ouvir o Griode tocar toda a escala atual da tônica até a oitava usando o instrumento do seu canal ativo.

Aperte **`M2`** (`NOTE` / `USER 1` / `6`) sempre que quiser voltar ao Seletor de Notas e tocar!

---

**Próximo:** Explore instrumentos, baterias, Latch, faders do Mixer e BPM em [Instrumentos, Latch, Mixer & Tempo](instrumentos-e-som.md).
