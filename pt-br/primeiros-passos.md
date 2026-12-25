# Primeiros Passos & Instalação

O Griode roda em qualquer computador **Linux** (incluindo um **Raspberry Pi**) e possui suporte parcial para **macOS**. Depois de configurado, você não precisa de ambiente gráfico nem de monitor — um Raspberry Pi sem tela (*headless*), um power bank USB e uma caixinha de som bastam para montar um instrumento completamente portátil.

---

## Requisitos

- **Computador:** PC/notebook Linux ou Raspberry Pi (Raspberry Pi OS Lite ou Desktop).
- **Python 3** (com `venv` e `pip`, ou outro gerenciador como `uv`).
- **FluidSynth** — sintetizador de software open-source que gera áudio a partir de SoundFonts.
- **Pelo menos um SoundFont (`.sf2`)** — banco de amostras de instrumentos carregado pelo FluidSynth.
- **Controlador MIDI:**
  - **Novation Launchpad Pro** — paleta RGB completa, pads sensíveis à velocidade/pressão, metrônomo visual no botão `Click`, ativação automática do Programmer Mode via SysEx.
  - **Novation Launchpad MK2** (também conhecido como Launchpad RGB) — paleta RGB completa.
  - **Novation Launchpad S** & **Launchpad Mini** — suportados usando a paleta de LEDs vermelho/verde (`RG`).
  - **Teclados MIDI Yamaha reface** — detectados automaticamente como entrada direta de teclado (veja [Solução de Problemas & Personalização](solucao-de-problemas-e-personalizacao.md#teclados-midi-externos) para adicionar outros teclados MIDI).
  - **Vários controladores ao mesmo tempo:** Você pode conectar vários Launchpads (mesmo de modelos diferentes!) e plugar/desplugar com o Griode rodando (*hotplug*).

> **Nota sobre Detecção de Portas MIDI:** O Griode identifica controladores pelo nome da porta MIDI retornado pelo `mido` (`Launchpad Pro Standalone Port`, `Launchpad MK2`, `Launchpad S`, `Launchpad Mini` ou `reface`). Isso foi testado no Linux; os nomes de portas podem variar no macOS ou Windows.

---

## Início Rápido (Debian / Ubuntu / Raspberry Pi OS)

Conecte seu Launchpad via USB e execute:

```bash
git clone https://github.com/jpetazzo/griode.git
cd griode
sudo apt-get update
sudo apt-get install -y python3-pip python3-venv python3-dev libasound2-dev libjack-dev fluidsynth curl unzip
systemctl --user mask fluidsynth.service --now
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
( cd soundfonts && ./download-soundfonts.sh )
.venv/bin/python griode.py
```

Quando o Griode iniciar:
1. O FluidSynth carrega seus SoundFont(s) e abre uma porta MIDI virtual chamada `griode`.
2. Seu Launchpad acende com um **padrão vermelho e branco (cinza)** (Dó Maior no Canal 1).
3. Pressionar os pads toca notas de piano!

Para sair do Griode com segurança, pressione `Ctrl+C`. (Um único pad rosa acende no canto inferior esquerdo `(1,1)` confirmando o encerramento.)

---

## Passo a Passo Detalhado da Instalação

### 1. Pacotes do Sistema e Ambiente Virtual Python

No Debian, Ubuntu e Raspberry Pi OS, instale os cabeçalhos de desenvolvimento necessários para compilar `python-rtmidi` junto com o FluidSynth:

```bash
sudo apt-get install python3-dev python3-venv libasound2-dev libjack-dev fluidsynth
```

Crie um ambiente virtual e instale as dependências Python do Griode (`colorama`, `mido`, `python-rtmidi`, `pyyaml`):

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

> **Importante (`python-rtmidi` vs `rtmidi`):** Se a compilação de `python-rtmidi` falhar por falta de bibliotecas de desenvolvimento, instale os pacotes `-dev` faltantes — **não** instale o pacote `rtmidi` (que é outro projeto). Eles possuem incompatibilidades sutis que geram erros crípticos em tempo de execução.

### 2. Por Que Mascarar o Serviço Padrão de Usuário do FluidSynth?

Instalar o pacote `fluidsynth` no Debian/Ubuntu costuma ativar em segundo plano uma unidade systemd de usuário chamada `fluidsynth.service`. O Griode **não** usa essa instância — ele inicia seu próprio subprocesso `fluidsynth` com parâmetros customizados (`synth.midi-bank-select=mma`, `synth.dynamic-sample-loading=1`, `synth.sample-rate=44100`, `-p griode`).

Parar e mascarar o serviço padrão economiza RAM e CPU (especialmente útil em um Raspberry Pi):

```bash
systemctl --user mask fluidsynth.service --now
```

### 3. Instalando e Gerenciando SoundFonts (`.sf2`)

SoundFonts são bancos de amostras de instrumentos usados pelo FluidSynth. Na inicialização, o Griode procura na pasta `soundfonts/` todos os arquivos que correspondem ao padrão **`?.sf2`** (um único caractere antes de `.sf2`, como `0.sf2`, `1.sf2`, `2.sf2`, `a.sf2`) e os carrega em ordem alfabética.

O script auxiliar incluído baixa dois SoundFonts General MIDI gratuitos e cria os links automaticamente:

```bash
cd soundfonts
./download-soundfonts.sh
```

Isso cria:
- `0.sf2` → `generaluser.sf2` (**GeneralUser GS v1.471** — 128 instrumentos GM, variações e kits de bateria)
- `1.sf2` → `fluidsoundfont.sf2` (**FluidR3_GM** — banco General MIDI completo)

#### Adicionando Seus Próprios SoundFonts

Você pode adicionar qualquer arquivo `.sf2` (sintetizadores retrô 8-bit, pianos Steinway, bancos orquestrais, baterias customizadas):

1. Copie seu arquivo `.sf2` para `soundfonts/` (ou qualquer local no disco).
2. Crie um link simbólico de um caractere dentro de `soundfonts/`:
   ```bash
   cd soundfonts
   ln -s meu-synth.sf2 2.sf2
   ```
3. Reinicie o Griode — seu novo SoundFont aparecerá automaticamente como novos botões na **Fileira 8** do [Seletor de Instrumentos](instrumentos-e-som.md#seletor-de-instrumentos-m3--1ª-tela)!

> **Nota:** A Fileira 8 do `InstrumentPicker` tem 8 colunas, e cada SoundFont ocupa 1 coluna (só melódico ou só bateria) ou 2 colunas (melódico e bateria). Assim, até 4 SoundFonts GM completos cabem confortavelmente na Fileira 8.

#### Onde Encontrar SoundFonts Gratuitos

- [GeneralUser GS](https://schristiancollins.com/generaluser.php)
- [Fluid SoundFont (FluidR3_GM)](https://packages.debian.org/source/sid/fluid-soundfont)
- [Musical Artifacts](https://musical-artifacts.com/) (incluindo bancos chiptune como `8bitsf.SF2`)
- [Soundfonts4U](https://sites.google.com/site/soundfonts4u/)

---

## Configurando a Saída de Áudio

O Griode permite controlar como o FluidSynth envia o áudio através de duas variáveis de ambiente:

### `GRIODE_AUDIO_DRIVER`

Define o driver de áudio passado para `fluidsynth -a <driver>` (por exemplo: `alsa`, `pulseaudio`, `pipewire`, `jack`, `coreaudio`).

Se não for definida, o Griode detecta automaticamente nesta ordem:
1. Verifica se existe um PID do PulseAudio em `/run/user/<uid>/pulse/pid` em execução → usa `pulseaudio`.
2. Caso contrário, no Linux → usa `alsa`.
3. Caso contrário, no macOS → usa `coreaudio`.

Exemplo:
```bash
GRIODE_AUDIO_DRIVER=alsa .venv/bin/python griode.py
```

### `GRIODE_ALSA_DEVICE`

Ao usar o driver `alsa`, você pode informar o nome de uma placa de som ALSA preferencial (por exemplo, uma interface de áudio USB externa):

```bash
GRIODE_ALSA_DEVICE=AI1 .venv/bin/python griode.py
```

- Se `/proc/asound/<nome>` existir na inicialização, o Griode instrui o FluidSynth a usar `plughw:<nome>`.
- Se a interface USB não estiver plugada, o Griode recorre automaticamente ao dispositivo ALSA padrão (como a saída de fone de ouvido integrada do Raspberry Pi).

Para listar os nomes das suas placas ALSA disponíveis:
```bash
find /proc/asound -maxdepth 1 -type l
# ou:
cat /proc/asound/card*/id
```

---

## Iniciando Automaticamente no Boot (Raspberry Pi / Linux)

O Griode traz dois arquivos de unidade `systemd` prontos para que seu Raspberry Pi ligue direto como um instrumento pronto para tocar, sem teclado nem tela. Certifique-se de que o Griode funciona manualmente primeiro e então escolha **uma** das opções abaixo:

### Opção 1: Serviço de Usuário (Mais Portável, Sem Precisar de Root)

Usa [`systemd-user/griode.service`](https://github.com/jpetazzo/griode/blob/master/systemd-user/griode.service), assumindo que o Griode está instalado em `~/griode` com o ambiente virtual em `~/griode/.venv`.

```bash
systemctl --user enable "$PWD/systemd-user/griode.service" --now
loginctl enable-linger "$USER"
```

Para verificar status ou logs a qualquer momento:
```bash
systemctl --user status griode
journalctl --user -u griode -f
```

### Opção 2: Serviço de Sistema (Boot Mais Rápido no Raspberry Pi)

Usa [`systemd-system/griode.service`](https://github.com/jpetazzo/griode/blob/master/systemd-system/griode.service), que inicia o mais cedo possível no boot (`DefaultDependencies=no`, aguardando apenas `udevd` e `sound.target`). Em um Raspberry Pi 3B, isso reduz o tempo de boot até o primeiro som de ~23 segundos para ~15 segundos.

1. Edite [`systemd-system/griode.service`](https://github.com/jpetazzo/griode/blob/master/systemd-system/griode.service) para confirmar que `User=`, `WorkingDirectory=` e `ExecStart=` correspondem ao seu caminho de instalação (e opcionalmente descomente `Environment=GRIODE_ALSA_DEVICE=...`).
2. Ative e inicie o serviço:
   ```bash
   sudo systemctl enable "$PWD/systemd-system/griode.service" --now
   ```

Para verificar status ou logs:
```bash
systemctl status griode
journalctl -u griode -f
```

---

## Regras `udev` Opcionais para ALSA (Raspberry Pi Headless)

Duas regras auxiliares de `udev` acompanham o repositório:

1. **Ajustar automaticamente o volume PCM do ALSA para 0 dB (máximo):**
   Útil em Raspberry Pis sem monitor onde não é prático abrir o `alsamixer`.
   ```bash
   sudo cp set-pcm-volume.rules /etc/udev/rules.d/
   ```
   Entra em vigor na próxima vez que um dispositivo de áudio USB for conectado (ou após reiniciar, para o áudio integrado).

2. **Solução de contorno de 44,1 kHz para RØDE AI-1:**
   Se você usa uma interface USB RØDE AI-1 e ouve ruído digital forte em 48/96 kHz, copie [`rode-ai-1.rules`](https://github.com/jpetazzo/griode/blob/master/rode-ai-1.rules) para `/etc/udev/rules.d/` para travá-la em 44,1 kHz ao ser detectada:
   ```bash
   sudo cp rode-ai-1.rules /etc/udev/rules.d/
   ```

---

**Próximo:** Entenda como funcionam os botões, menus e gridgets em [Conceitos Básicos & Navegação](conceitos-e-navegacao.md).
