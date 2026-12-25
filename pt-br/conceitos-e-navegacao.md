# Conceitos Básicos & Navegação

Toda a interface de usuário do Griode vive diretamente nos LEDs do seu Launchpad — não é preciso tela de computador. Assim que você entende três ideias simples (**gridgets**, **os 4 menus** e **os 16 canais MIDI**), consegue navegar por tudo usando memória muscular.

---

## Pads vs. Botões Redondos

O Griode divide o seu Launchpad em dois grupos de controles:

1. **Os 64 Pads Quadrados (grade 8×8):** A tela interativa principal — usada para tocar notas, escolher instrumentos, ajustar faders, programar arpejos ou controlar loops.
   - No **Launchpad Pro**, os pads são sensíveis à pressão/velocidade.
   - Nesta documentação, os pads são indicados como `(Fileira, Col)` onde a **Fileira 8 é a fileira de cima**, a **Fileira 1 é a fileira de baixo**, a **Col 1 é a coluna da esquerda** e a **Col 8 é a coluna da direita**.
2. **A Fileira Superior de 8 Botões Redondos:** O Griode usa apenas os **8 botões redondos da borda superior** (os botões redondos laterais e inferiores do Launchpad Pro/MK2/S/Mini não são usados como entrada, embora o Launchpad Pro pisque o botão lateral `Click` como metrônomo visual).

```text
   Botões de Cima: [ ▲ ] [ ▼ ] [ ◀ ] [ ▶ ]   [ M1 ] [ M2 ] [ M3 ] [ M4 ]
                   └── Botões de Seta ───┘   └─── Botões de Menu ──────┘

   Fil. 8 (topo)   [ . ] [ . ] [ . ] [ . ]   [ . ]  [ . ]  [ . ]  [ . ]
   Fil. 7          [ . ] [ . ] [ . ] [ . ]   [ . ]  [ . ]  [ . ]  [ . ]
   ...
   Fil. 1 (base)   [ . ] [ . ] [ . ] [ . ]   [ . ]  [ . ]  [ . ]  [ . ]
                   Col 1 Col 2 Col 3 Col 4   Col 5  Col 6  Col 7  Col 8
```

### Rótulos dos Botões nos Modelos de Launchpad

Modelos diferentes de Launchpad imprimem nomes diferentes nos 8 botões superiores, mas o Griode os mapeia exatamente pela posição:

| Posição | Nome Interno | Launchpad Pro | Launchpad MK2 / S | Launchpad Mini |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `UP` | ▲ | ▲ | `1` |
| 2 | `DOWN` | ▼ | ▼ | `2` |
| 3 | `LEFT` | ◀ | ◀ | `3` |
| 4 | `RIGHT` | ▶ | ▶ | `4` |
| 5 | `BUTTON_1` (`M1`) | `SESSION` | `SESSION` | `5` |
| 6 | `BUTTON_2` (`M2`) | `NOTE` | `USER 1` | `6` |
| 7 | `BUTTON_3` (`M3`) | `DEVICE` | `USER 2` | `7` |
| 8 | `BUTTON_4` (`M4`) | `USER` | `MIXER` | `8` |

---

## Gridgets & O Sistema de 4 Menus

Um **gridget** (*grid + widget*) é uma tela ou mini-aplicativo exibido na grade 8×8 de pads (e controlado pelas 4 setas). Apenas um gridget fica ativo por vez em cada controlador.

Os gridgets são organizados em **4 menus**, controlados por `M1`–`M4`:

- O **botão do menu ativo** acende em **rosa forte** (amarelo-esverdeado forte no Launchpad S/Mini).
- Os **outros 3 botões de menu** acendem em **rosa claro** (vermelho fraco no Launchpad S/Mini).
- **Para trocar de menu:** Aperte qualquer outro botão de menu. O Griode mostra imediatamente o último gridget ativo daquele menu.
- **Para alternar entre gridgets no mesmo menu:** Aperte o botão do menu **ativo atualmente** novamente!

### Estrutura Completa dos Menus

| Menu | Ordem dos Gridgets ao Alternar | Finalidade |
| :--- | :--- | :--- |
| **`M1`** (`SESSION` / `5`) | 1. **Controlador de Loops** *(toque longo no pad → Editor de Loop → `▼` Sequenciador de Passos)*<br>2. **Seletor de Escalas** | Gravar/tocar loops, sequenciar batidas, aprender músicas e definir tonalidade e escala globais. |
| **`M2`** (`NOTE` / `USER 1` / `6`) | **Seletor de Notas** *(abre aqui ao iniciar)*<br>Apertar `M2` novamente alterna o layout do teclado:<br>• Melódico: Cromático → Diatônico → Magic Tone (Tonnetz)<br>• Bateria: 4×8 → 4×4 | Tocar notas melódicas e kits de bateria. |
| **`M3`** (`DEVICE` / `USER 2` / `7`) | 1. **Seletor de Instrumentos**<br>2. **Arpejador** *(3 páginas com `▲`/`▼`)*<br>3. **Latch** | Design sonoro por canal: trocar canais, escolher instrumentos, arpejar e travar notas. |
| **`M4`** (`USER` / `MIXER` / `8`) | 1. **Seletor de Cores**<br>2. **Faders do Mixer** *(Volume / Chorus / Reverb)*<br>3. **Tempo (BPM)** | Mixagem global, andamento e inspeção da paleta de LEDs. |

### Botões de Seta (`▲` `▼` `◀` `▶`)

As 4 setas pertencem ao gridget que estiver na tela no momento — o comportamento muda conforme o gridget (por exemplo, transpor oitavas/semitons no Seletor de Notas, trocar canais MIDI no Seletor de Instrumentos ou controlar Play/Record/Rewind/Pause no Controlador de Loops).

---

## 16 Canais MIDI & Fluxo de Sinal

Por baixo dos panos, o Griode oferece **16 canais MIDI independentes** (numerados internamente de `0` a `15`, exibidos da esquerda para a direita como Canais `1` a `16`).

Cada canal possui sua própria **Cadeia de Dispositivos (`DeviceChain`)** (como um pedalboard de guitarra ou faixa de DAW) com seus próprios ajustes:
- **Instrumento** (SoundFont, família, instrumento, variação)
- **Latch** (ligado/desligado)
- **Arpejador** (ligado/desligado, velocidade, padrão, velocity/gate, motivo)
- **Ajustes de Mixer** (Volume, Chorus, Reverb)
- **Estado do Seletor de Notas** (nota raiz / transposição, layout melódico ou bateria)

Toda nota que você toca percorre este fluxo:

```text
  Launchpad / Teclado
          │
          ▼
       Looper  (grava notas se armado, reproduz loops ativos)
          │
          ▼
    DeviceChain [Canal 0..15]
       ├── Latch        (segura/alterna notas)
       └── Arpeggiator  (padrões rítmicos e motivos)
          │
          ▼
     FluidSynth  (gera o áudio a partir dos SoundFonts carregados)
```

### Trocando de Canal

Para mudar qual canal o seu Launchpad está controlando:
1. Aperte **`M3`** (`DEVICE` / `USER 2` / `7`) para abrir o **Seletor de Instrumentos**.
2. Aperte **`◀`** (`LEFT`) ou **`▶`** (`RIGHT`) para descer ou subir pelos Canais 1–16.
   - Repare que os botões `◀` e `▶` acendem na cor dos canais vizinhos!
3. Aperte **`M2`** (`NOTE` / `USER 1` / `6`) para tocar no canal recém-selecionado.

### Cores dos Canais

Cada canal possui uma cor característica usada no Seletor de Notas (para tônicas e setas), Seletor de Instrumentos, setas do Arpejador, Faders do Mixer e pads do Controlador de Loops:

| Canais 1–8 | Cor RGB (Pro / MK2) | Canais 9–16 | Cor RGB (Pro / MK2) |
| :---: | :--- | :---: | :--- |
| **1** | Vermelho Brilhante | **9** | Vermelho Escuro |
| **2** | Âmbar Brilhante | **10** | Âmbar Escuro |
| **3** | Amarelo Brilhante | **11** | Amarelo Escuro |
| **4** | Verde Brilhante | **12** | Verde Escuro |
| **5** | Azul Celeste Brilhante | **13** | Azul Celeste Escuro |
| **6** | Azul Brilhante | **14** | Azul Escuro |
| **7** | Orquídea Brilhante | **15** | Orquídea Escuro |
| **8** | Magenta Brilhante | **16** | Magenta Escuro |

> **Launchpad S / Mini (Paleta `RG`):** Como o Launchpad S e o Mini possuem apenas LEDs vermelhos e verdes (4 níveis de brilho cada), o Griode mapeia automaticamente as cores virtuais para tons de vermelho/âmbar/amarelo/verde definidos em [`palette.yaml`](https://github.com/jpetazzo/griode/blob/master/palette.yaml).

---

## Múltiplos Controladores & Hotplug

O Griode verifica dispositivos MIDI recém-conectados ou desconectados uma vez por segundo:

- **Hotplug:** Você pode conectar ou desconectar um Launchpad a qualquer momento sem reiniciar o Griode. (Se um Launchpad Pro demorar a inicializar e abrir no modo Note padrão, o Griode intercepta a mensagem SysEx de boot e o recoloca automaticamente em Programmer Mode.)
- **Fluxos com vários controladores:** Cada Launchpad conectado tem seu próprio menu ativo, canal ativo e transposição do Seletor de Notas! Você pode:
  - Tocar com amigos usando dois ou três Launchpads plugados no mesmo Raspberry Pi, cada pessoa em um canal e instrumento diferente, compartilhando **tonalidade, escala, tempo e looper globais**.
  - Usar dois Launchpads sozinho — por exemplo, manter o **Seletor de Notas** aberto no controlador esquerdo e o **Seletor de Instrumentos**, **Arpejador** ou **Controlador de Loops** no controlador direito!
  - Sempre que notas tocam em um canal (a partir de outro Launchpad ou do Looper), qualquer Seletor de Notas naquele mesmo canal acende os pads correspondentes em **rosa claro** para você visualizar o que está soando em tempo real.

---

## Metrônomo Visual no Launchpad Pro

No **Launchpad Pro**, o Griode pisca o botão lateral **`Click`** (CC 70) em **rosa forte** a cada semínima (uma vez por batida, de acordo com o BPM global). Isso funciona tanto como um metrônomo visual silencioso quanto como um indicador de que o Griode está rodando normalmente.

---

## Persistência Automática (`state/`)

O Griode salva automaticamente suas configurações em arquivos YAML simples dentro da pasta `state/` sempre que você altera algo — incluindo:
- Tonalidade global, escala, BPM e níveis do Mixer (Volume, Chorus, Reverb)
- Instrumento, estado do Latch e configuração do Arpejador de cada canal
- Canal selecionado e transposição/layout do Seletor de Notas de cada Launchpad
- Todos os loops gravados

Quando você reinicia o Griode (ou liga o Raspberry Pi novamente), continua exatamente de onde parou. Para restaurar os padrões de fábrica, pare o Griode e apague os arquivos em `state/` (mantenha `state/README.md`).

---

**Próximo:** Comece a fazer música em [Tocando Notas, Escalas & Baterias](tocando-escalas-e-bateria.md).
