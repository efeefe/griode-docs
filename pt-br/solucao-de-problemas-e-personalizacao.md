# Solução de Problemas & Personalização

Este guia ajuda a depurar problemas, personalizar a paleta de cores ou a configuração de hardware do Griode, gerenciar o estado salvo e lidar com peculiaridades conhecidas.

---

## Depuração com `LOG_LEVEL`

Defina a variável de ambiente `LOG_LEVEL` para qualquer nível padrão do módulo `logging` do Python (`DEBUG`, `INFO`, `WARNING`, `ERROR` — maiúsculas ou minúsculas; o padrão é `INFO`):

```bash
LOG_LEVEL=DEBUG .venv/bin/python griode.py
```

No nível `DEBUG` (bem detalhado), o Griode registra:
- Enumeração das portas MIDI a cada segundo
- Todas as mensagens MIDI recebidas de Launchpads e teclados
- Porcentagem de uso de CPU a cada segundo
- Avaliações dos passos do Arpejador e escalas calculadas
- Cada gravação de atributo persistente em YAML

Se você executa o Griode via `systemd`, acompanhe os logs com:
```bash
# Serviço de usuário:
journalctl --user -u griode -f

# Serviço de sistema:
journalctl -u griode -f
```

---

## Resetando ou Inspecionando o Estado Salvo (`state/`)

O Griode guarda todas as configurações persistentes em arquivos **YAML** legíveis dentro da pasta [`state/`](https://github.com/jpetazzo/griode/tree/master/state), nomeados como `<NomeDaClasse>.<id>.<atributo>` (por exemplo, `Clock.None.bpm`, `Griode.None.scale`, `DeviceChain.0.instr_index`, `Loop.1,1.notes`).

- **Reset completo de fábrica:** Pare o Griode, remova os arquivos gerados dentro de `state/` (mantenha `state/README.md`) e reinicie o Griode.
- **Resetar apenas um subsistema:** Apague apenas os arquivos correspondentes (ex.: `rm state/Arpeggiator.0.*` para resetar o arpejador do Canal 1, ou `rm state/Loop.*` para limpar todos os loops).
- **Editar configurações manualmente:** Como são arquivos YAML simples, você pode inspecioná-los ou editá-los enquanto o Griode estiver parado.

---

## Personalizando Cores dos LEDs (`palette.yaml`)

Todas as cores de LED são configuradas em [`palette.yaml`](https://github.com/jpetazzo/griode/blob/master/palette.yaml) em duas seções:

1. **`PALETTES`**: Mapeia nomes legíveis de cores para números de cor de hardware nos dispositivos `RGB` (Launchpad Pro e MK2) e dispositivos `RG` (Launchpad S e Mini, com 4 níveis de intensidade para vermelho e verde).
2. **`COLORS`**: Mapeia as cores semânticas de interface do Griode (`ACTIVE`, `CHANNEL`, `INSCALE`, `PLAY`, `MENU`, `SWITCH`, `BANK`, `GROUP`, `INSTR`, `VAR`, `VELO`, `GATE`, `TRIG`, `MOTIF`, `DIGIT`, `SCALEROOT`, `SCALENOTES`, `SCALEPICK`) para listas de nomes da paleta.

**Dica:** Use o gridget **Seletor de Cores** (`M4` → 1ª tela) para visualizar as cores brutas `0`–`63` diretamente nos pads do seu Launchpad enquanto lê os números `Color #N` impressos no terminal.

---

## Problemas Comuns & Soluções

### "No soundfont could be found. Fluidsynth cannot start."

O Griode procura especificamente por arquivos que correspondam a **`soundfonts/?.sf2`** (um único caractere antes de `.sf2`, como `0.sf2`).
- Execute `( cd soundfonts && ./download-soundfonts.sh )`, ou
- Crie um link simbólico como `ln -s meufont.sf2 soundfonts/0.sf2`.
- Certifique-se de executar `griode.py` **a partir do diretório raiz do repositório** (o diretório de trabalho precisa conter `soundfonts/` e `palette.yaml`).

### Sem Saída de Áudio ou Placa de Som Errada

1. Verifique qual driver o Griode escolheu nos logs de inicialização (`Using audio driver: ...`).
2. Force o driver explicitamente se necessário:
   ```bash
   GRIODE_AUDIO_DRIVER=alsa .venv/bin/python griode.py
   # ou: pulseaudio, pipewire, jack, coreaudio
   ```
3. Para uma interface de áudio USB específica sob ALSA, descubra o nome dela via `cat /proc/asound/card*/id` e defina:
   ```bash
   GRIODE_AUDIO_DRIVER=alsa GRIODE_ALSA_DEVICE=<NomeDaPlaca> .venv/bin/python griode.py
   ```
4. Verifique o volume com `alsamixer` (ou instale [`set-pcm-volume.rules`](https://github.com/jpetazzo/griode/blob/master/set-pcm-volume.rules) em `/etc/udev/rules.d/` em um Pi headless).
5. Ao ligar em uma mesa de som ou sistema de PA, considere uma interface de áudio USB com saídas balanceadas para evitar ruído de *ground loop*.
6. **Bug de ruído na RØDE AI-1:** Instale [`rode-ai-1.rules`](https://github.com/jpetazzo/griode/blob/master/rode-ai-1.rules) em `/etc/udev/rules.d/` para manter a interface travada em 44,1 kHz.

### Launchpad Não Detectado ou Preso no Modo Note

- **Verifique os nomes das portas MIDI:** Execute:
  ```bash
  .venv/bin/python -c "import mido; print(mido.get_ioport_names())"
  ```
  O Griode detecta automaticamente portas cujo nome contenha:
  - `"Launchpad Pro Standalone Port"`
  - `"Launchpad MK2"`
  - `"Launchpad S"`
  - `"Launchpad Mini"`
  - `"reface"`
- **Launchpad Pro preso no modo Note após reconectar:** Desconecte e reconecte, ou mude manualmente para Programmer Mode (segure `Setup` → aperte o pad laranja de Programmer Mode). O Griode também intercepta a mensagem SysEx de boot do Launchpad Pro `(0, 32, 41, 2, 16, 47, 0)` e o reinicializa automaticamente.
- **Erros com `python-rtmidi`:** Confirme que você instalou `python-rtmidi` (e não `rtmidi`!). Reinstale a partir de `requirements.txt` dentro do seu ambiente virtual.

### Atualizações Lentas de LED no Raspberry Pi

O Griode já traz uma solução interna (mensagens MIDI `active_sensing` enviadas a cada tick em `launchpad.py`) para evitar atrasos de buffer na saída MIDI USB no Raspberry Pi. Se ainda vir avisos de atraso no relógio (`We're running late by ... seconds!`):
- Pare e mascare o serviço padrão `fluidsynth.service` (`systemctl --user mask fluidsynth.service --now`).
- Use SoundFonts mais leves caso a RAM esteja apertada em Pis mais antigos.
- Verifique a carga de CPU com `LOG_LEVEL=DEBUG`.

---

## Teclados MIDI Externos

O Griode inclui suporte experimental (`keyboard.py`) para conectar um teclado MIDI convencional junto com seu Launchpad. Atualmente, qualquer porta MIDI cujo nome contenha `"reface"` (como sintetizadores Yamaha reface) é detectada automaticamente e roteada direto para `devicechains[message.channel]` — usando automaticamente o instrumento FluidSynth, Latch e Arpejador daquele canal!

Para adicionar seu próprio modelo de teclado MIDI:
1. Execute `.venv/bin/python -c "import mido; print(mido.get_ioport_names())"` para ver o nome exato da porta.
2. Adicione uma condição correspondente em `detect_devices()` dentro de [`griode.py`](https://github.com/jpetazzo/griode/blob/master/griode.py) (ao lado de `if "reface" in port_name: klass = Keyboard`).

---

## Passthrough Oculto no Launchpad Pro

No Launchpad Pro, qualquer mensagem MIDI recebida no **canal MIDI 9** (`channel == 8`, indexado em 0) ignora o roteamento de gridgets do Griode e é enviada diretamente para o FluidSynth.

---

## Bugs & Peculiaridades Conhecidas

Estes são comportamentos conhecidos na base de código atual:

- **Notas seguradas ao trocar de gridget:** Se você mantiver um pad pressionado ao trocar para outro gridget, a nota continuará sustentada até ser solta ou reiniciada (em grande parte intencional).
- **Notas gravadas com duração zero:** Manter uma nota pressionada enquanto para a gravação de um loop (ou dispara um sync) pode gravar uma nota de duração zero.
- **Limites de `UP`/`DOWN` nos Faders do Mixer:** Apertar `▲` já estando em **Volume** ou `▼` já estando em **Reverb** dispara um `ValueError` não tratado em `mixer.py`. Permaneça dentro das 3 páginas (`Volume ↔ Chorus ↔ Reverb`).
- **Arpejador `NoteOrder.LAST` (Fileira 6, Col 2):** Possui um bug ao adicionar uma nota quando `next_note > 0` (`arpeggiator.py` omite o argumento da nota em `insert()`). Prefira `FIRST` (Col 1), `ASCENDING` (Col 3), `DESCENDING` (Col 4) ou `BOUNCING` (Col 5).
- **Fileira de velocidade do Arpejador apagada:** Em `ARPSETUP`, a Fileira 1 ajusta a velocidade dos passos (`1/4` até `1/32T`), mesmo com os LEDs permanecendo apagados — veja a [tabela de velocidades do Arpejador](arpejador.md#5-velocidade--intervalo-de-passo--fileira-1-cols-18).
- **Script CLI `quantize.py`:** Atualmente desativado (`NotImplemented`) porque foi escrito para o antigo backend de persistência `shelve`, antes de o Griode migrar para YAML.

---

**Próximo:** Assista às demonstrações, conheça a história do Griode e explore palestras e documentação de desenvolvimento em [Vídeos, Palestras & Recursos](recursos.md).
