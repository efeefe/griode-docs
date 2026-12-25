# Instrumentos, Latch, Mixer & Tempo

Este guia cobre tudo no **Menu 3** (`DEVICE` / `USER 2` / `7` — Seletor de Instrumentos e Latch; o Arpejador tem seu próprio guia dedicado em [Arpejador & Criador de Riffs](arpejador.md)) e no **Menu 4** (`USER` / `MIXER` / `8` — Seletor de Cores, Faders do Mixer e Tempo/BPM).

---

## Seletor de Instrumentos (`M3` → 1ª Tela)

Aperte **`M3`** (`DEVICE` / `USER 2` / `7`) para abrir o **Seletor de Instrumentos** do seu canal MIDI atual.

### Layout Visual

A grade é dividida em duas zonas: as **5 fileiras de cima** escolhem o instrumento, e as **3 fileiras de baixo** funcionam como um mini-teclado ao vivo para você testar sons imediatamente sem sair da tela!

```text
Fil. 8 (Rosa):        [SF0 Mel][SF1 Mel][SF0 Bat][SF1 Bat] .   .   .   .   ← SoundFont & Melódico/Bateria
Fil. 7 (Âmbar):       [  1  ] [  2  ] [  3  ] [  4  ] [  5  ] [  6  ] [  7  ] [  8  ] ← Famílias GM 1–8
Fil. 6 (Âmbar):       [  9  ] [ 10  ] [ 11  ] [ 12  ] [ 13  ] [ 14  ] [ 15  ] [ 16  ] ← Famílias GM 9–16
Fil. 5 (Verde-Limão): [  1  ] [  2  ] [  3  ] [  4  ] [  5  ] [  6  ] [  7  ] [  8  ] ← Instrumento Individual
Fil. 4 (Ciano):       [ V1  ] [ V2  ] [ V3  ]  .       .       .       .       .      ← Variação / Banco
Fil. 3 (Teste):       [   3 fileiras inferiores do seu Seletor de Notas / Bateria     ]
Fil. 2 (Teste):       [   Toque nos pads aqui para ouvir o som na hora!               ]
Fil. 1 (Teste):       [                                                               ]
```

O pad selecionado em cada uma das Fileiras 8, 7/6, 5 e 4 acende em **rosa forte**.

### Como Funciona Cada Fileira

1. **Fileira 8 — Seletor de SoundFont & Melódico / Bateria:**
   O Griode separa automaticamente cada SoundFont carregado em presets **melódicos** (bancos `< 100`) e presets de **bateria** (bancos `>= 100`, ex.: banco GM 128).
   - **Com 1 SoundFont GM (`0.sf2`):** 2 pads acendem → Col 1 = `0.sf2` Melódico, Col 2 = `0.sf2` Baterias.
   - **Com 2 SoundFonts GM (`0.sf2`, `1.sf2` — padrão do `download-soundfonts.sh`):** 4 pads acendem →
     - Col 1 = `0.sf2` Melódico (GeneralUser GS)
     - Col 2 = `1.sf2` Melódico (FluidR3_GM)
     - Col 3 = `0.sf2` Baterias (GeneralUser GS)
     - Col 4 = `1.sf2` Baterias (FluidR3_GM)
   - Alternar para um pad de bateria muda automaticamente o Seletor de Notas para o modo Bateria!
2. **Fileiras 7 & 6 — Família de Instrumentos (16 Famílias General MIDI):**
   O padrão General MIDI organiza seus 128 instrumentos melódicos em **16 famílias de 8 instrumentos cada**:

   | Fileira 7 (Col 1–8) | Família | Fileira 6 (Col 1–8) | Família |
   | :---: | :--- | :---: | :--- |
   | **Col 1** | **Piano** (Acústico, Brilhante, Elétrico, Honky-tonk, Cravo, Clavinete) | **Col 1** | **Palhetas** (Saxofones, Oboé, Corne Inglês, Fagote, Clarinete) |
   | **Col 2** | **Percussão Cromática** (Celesta, Glockenspiel, Caixa de Música, Vibrafone, Marimba, Xilofone) | **Col 2** | **Sopros / Flautas** (Flautim, Flauta, Flauta Doce, Flauta de Pã, Garrafa, Shakuhachi, Assobio, Ocarina) |
   | **Col 3** | **Órgão** (Drawbar, Percussivo, Rock, Igreja, Palheta, Acordeão, Gaita) | **Col 3** | **Synth Lead** (Onda Quadrada, Dente-de-Serra, Calliope, Chiff, Charang, Voz, Quintas, Bass+Lead) |
   | **Col 4** | **Guitarra / Violão** (Nylon, Aço, Jazz, Limpa, Abafada, Overdrive, Distorção, Harmônicos) | **Col 4** | **Synth Pad** (New Age, Quente, Polysynth, Coral, Arco, Metálico, Halo, Sweep) |
   | **Col 5** | **Baixo** (Acústico, Dedilhado, Palheta, Fretless, Slap 1/2, Synth Bass 1/2) | **Col 5** | **Efeitos Synth** (Chuva, Trilha, Cristal, Atmosfera, Brilho, Goblins, Ecos, Sci-Fi) |
   | **Col 6** | **Cordas** (Violino, Viola, Violoncelo, Contrabaixo, Trêmolo, Pizzicato, Harpa, Tímpano) | **Col 6** | **Étnicos** (Sitar, Banjo, Shamisen, Koto, Kalimba, Gaita de Foles, Rabeca, Shanai) |
   | **Col 7** | **Conjunto / Orquestra** (Naipes de Cordas, Synth Strings, Coral Aahs, Vozes Oohs, Synth Choir, Orch Hit) | **Col 7** | **Percussivos** (Sininho, Agogô, Steel Drums, Woodblock, Taiko, Tom Melódico, Synth Drum) |
   | **Col 8** | **Metais** (Trompete, Trombone, Tuba, Trompete com Surdina, Trompa, Seção de Metais, Synth Brass) | **Col 8** | **Efeitos Sonoros** (Ruído de Corda, Respiração, Mar, Pássaro, Telefone, Helicóptero, Aplausos, Tiro) |

   *(Quando um banco de bateria está selecionado na Fileira 8, apenas as famílias/programas com kits de bateria existem — se você tocar um espaço vazio, o Griode cai automaticamente no primeiro kit disponível.)*
3. **Fileira 5 — Instrumento Individual (1–8):**
   Seleciona qual dos 8 instrumentos da família escolhida está ativo. (Por exemplo, Fileira 7 Col 5 = Baixo, e depois Fileira 5 Col 7 ou Col 8 = Synth Bass 1 / Synth Bass 2!)
4. **Fileira 4 — Variação / Banco:**
   Muitos SoundFonts (como o GeneralUser GS) incluem múltiplas variações de banco para certos instrumentos ou baterias. Se mais de um pad acender em ciano na Fileira 4, toque neles para explorar as variações.
5. **Fileiras 1–3 — Zona de Teste ao Vivo:**
   Toque notas ali mesmo para ouvir o instrumento selecionado sem sair do seletor!

### Controles das Setas no Seletor de Instrumentos

| Botão | Ação |
| :---: | :--- |
| **`◀` (`LEFT`)** | Muda para o **canal MIDI anterior** (até o Ch 1). Acende na cor do canal anterior. |
| **`▶` (`RIGHT`)** | Muda para o **próximo canal MIDI** (até o Ch 16). Acende na cor do próximo canal. |
| **`▲` (`UP`)** | Passa para o **instrumento anterior** sequencialmente entre todos os carregados (dá a volta). |
| **`▼` (`DOWN`)** | Passa para o **próximo instrumento** sequencialmente entre todos os carregados (dá a volta). |

*(Dica: se você tiver um terminal aberto rodando o Griode, cada troca de instrumento registra o banco, programa e nome exatos, ex.: `Channel 0 switching to instrument B1000 P38: Synth Bass 1`.)*

---

## Latch (`M3` → 3ª Tela)

O **Latch** funciona como um pedal de sustentação (*sustain*) de alternância sem usar as mãos para o canal atual — e fica ainda mais mágico combinado com o **Arpejador**!

Para abrir o Latch:
1. Aperte **`M3`** (`DEVICE` / `USER 2` / `7`) → Seletor de Instrumentos.
2. Aperte **`M3`** novamente → Arpejador.
3. Aperte **`M3`** uma terceira vez → **Latch**.

```text
Fil. 8:   .    .    .    .    .    .    .    .
Fil. 7:   .  [ON]   .    .    .    .    .    .   ← Toque em (Fil. 7, Col 2) para alternar o Latch
Fil. 1–6: (apagadas)
```

- **Rosa claro** = Latch DESLIGADO · **Rosa forte** = Latch LIGADO.
- **Quando o Latch está LIGADO:**
  - Aperte um pad no Seletor de Notas → a nota **permanece segurada** mesmo depois de tirar o dedo!
  - Aperte a **mesma nota novamente** → solta aquela nota.
  - Como o Latch fica logo antes do Arpejador na `DeviceChain` (`Looper → Latch → Arpeggiator → Synth`), você pode travar um acorde ou drone no Canal 1, deixar as mãos livres e mudar para o Canal 2 para solar por cima!
- **Desligar o Latch:** Envia automaticamente *note-off* para todas as notas travadas naquele canal, evitando notas presas.

---

## Faders do Mixer (`M4` → 2ª Tela)

O Griode possui um mixer de 16 canais para **Volume**, **Chorus** e **Reverb** (mapeados para os MIDI CCs `7`, `91` e `93` do FluidSynth).

Para abrir os Faders do Mixer:
1. Aperte **`M4`** (`USER` / `MIXER` / `8`) → Seletor de Cores.
2. Aperte **`M4`** novamente → **Faders do Mixer**.

### Layout Visual

Cada coluna representa um canal MIDI, desenhado como um gráfico de barras vertical de 8 níveis na cor daquele canal:

```text
Fil. 8 (127):  .    .   [█]   .    .    .    .    .
Fil. 7 (108):  .   [█]  [█]   .    .    .    .    .
Fil. 6  (90): [█]  [█]  [█]  [█]   .    .    .    .
Fil. 5  (72): [█]  [█]  [█]  [█]   .    .    .    .
Fil. 4  (54): [█]  [█]  [█]  [█]  [█]   .    .    .
Fil. 3  (36): [█]  [█]  [█]  [█]  [█]  [█]   .    .
Fil. 2  (18): [█]  [█]  [█]  [█]  [█]  [█]  [█]   .
Fil. 1   (0): [█]  [█]  [█]  [█]  [█]  [█]  [█]  [█]
              Ch1  Ch2  Ch3  Ch4  Ch5  Ch6  Ch7  Ch8   (aperte ▶ para Ch 9–16)
```

Toque em qualquer pad de uma coluna para definir o nível daquele canal (Fileira 1 = `0` / mudo, Fileira 8 = `127` / máximo; os padrões são Volume = `96`, Chorus = `0`, Reverb = `0`).

### Controles das Setas nos Faders do Mixer

| Botão | Ação |
| :---: | :--- |
| **`◀` (`LEFT`)** | Mostra os **Canais 1–8** |
| **`▶` (`RIGHT`)** | Mostra os **Canais 9–16** |
| **`▲` (`UP`)** | Sobe uma página de efeito: `Reverb → Chorus → Volume` |
| **`▼` (`DOWN`)** | Desce uma página de efeito: `Volume → Chorus → Reverb` |

> **Peculiaridade Conhecida:** Atualmente, `mixer.py` não impede ultrapassar a primeira ou última página. Evite apertar `▲` quando já estiver em **Volume** ou `▼` quando já estiver em **Reverb** (isso gera um `ValueError` não tratado no callback MIDI).

---

## Ajuste de Tempo / BPM (`M4` → 3ª Tela)

O andamento global controla o **Arpejador**, o **Looper**, o **Sequenciador de Passos** e o **metrônomo visual** do Launchpad Pro (padrão: **120 BPM**, faixa: **50–199 BPM**).

Para abrir o ajuste de Tempo:
1. Aperte **`M4`** (`USER` / `MIXER` / `8`) até ver dígitos luminosos gigantes (3ª tela do Menu 4).

```text
Fil. 3–7:  Visor gigante de BPM com 2 ou 3 dígitos
           (Centenas = Vermelho, Dezenas = Branco, Unidades = Azul)

Fil. 1:    [-10]   .   [ -1]   .     .   [ +1]   .   [+10]
           Col 1       Col 3             Col 6       Col 8
```

Toque nos 4 pads rosas da **Fileira 1** para ajustar o andamento:
- **Col 1:** −10 BPM
- **Col 3:** −1 BPM
- **Col 6:** +1 BPM
- **Col 8:** +10 BPM

---

## Seletor de Cores (`M4` → 1ª Tela)

A primeira tela do Menu 4 exibe um arco-íris com os índices brutos de cores LED do Launchpad (`0` até `63`, começando no canto inferior esquerdo `(1,1)` = `0` até o canto superior direito `(8,8)` = `63`).

Pressionar qualquer pad imprime `Color #<N>` no terminal — muito útil caso queira personalizar [`palette.yaml`](https://github.com/jpetazzo/griode/blob/master/palette.yaml) e visualizar como cada cor aparece de fato nos LEDs do seu hardware.

---

**Próximo:** Desbloqueie linhas de baixo dos anos 80 e melodias generativas em [Arpejador & Criador de Riffs](arpejador.md).
