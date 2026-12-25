# Vídeos, Palestras & Recursos

O Griode foi criado por **Jérôme Petazzoni** (`@jpetazzo`) durante seu período sabático de 2018. Tudo começou em 2 de janeiro de 2018, quando Jérôme queria que seus sobrinhos pequenos (de 5 e 8 anos) pudessem fazer música em um Novation Launchpad sem precisar de um notebook caro nem de um software DAW comercial complexo — apenas uma caixinha Raspberry Pi plug-and-play que qualquer pessoa (incluindo "quem ainda não é músico") pudesse pegar e curtir.

---

## Playlist de Tutoriais & Demonstrações no YouTube

Assista aos 4 vídeos curtos e práticos na **[Playlist do Griode no YouTube](https://www.youtube.com/playlist?list=PLBAFXs0YjviK9PzKnr3MDsRU6YAJgeH1K)** *(em inglês)*:

| # | Vídeo | O Que Mostra |
| :---: | :--- | :--- |
| **1** | **[Griode 1: making a musical instrument written in Python](https://www.youtube.com/watch?v=IkKDVlW2WPk)** | Apresentação do projeto: plugando um Novation Launchpad em um Raspberry Pi + caixinha de som portátil, tocando sons de piano e guitarra sem notebook nem DAW. |
| **2** | **[Griode 2: improvising in any scale, without knowing the notes!](https://www.youtube.com/watch?v=X6YOCXFa78E)** | Alternando do modo Cromático para o Diatônico, mudando tonalidades e escalas no Seletor de Escalas (ex.: Mi Menor) e improvisando sem nenhuma nota errada. |
| **3** | **[Griode 3: switch sounds with the instrument picker](https://www.youtube.com/watch?v=c-JjqevV-lg)** | Usando FluidSynth e SoundFonts com o Seletor de Instrumentos (demonstrado com dois Launchpads lado a lado) para escolher um som de baixo sintetizado dos anos 80. |
| **4** | **[Griode 4: the arpeggiator](https://www.youtube.com/watch?v=pRFFJKflDMU)** | Ativando o Arpejador, ajustando o tamanho do padrão e programando saltos de oitava na página Motif para tocar linhas clássicas de baixo dos anos 80 sem esforço. |

---

## Slides de Apresentação & Palestras

- **[Slides da Apresentação (Google Slides)](https://docs.google.com/presentation/d/1G0bdcSyqqoCiD4dK7tq6PZsoMaM_VVexx_n8m4kSYYE/edit#slide=id.p)** — *"Griode: a music instrument for everyone"*: a história de origem, arquitetura de eventos e gridgets, demos ao vivo (escalas, criador de riffs, looper, sequenciador de passos, modo aprender Simon-Says), lições aprendidas e ideias futuras.

### Palestras & Apresentações

- **Berlin Hack&Tell #61 ("Revolutionary May Hacks")** no c-base, Berlim — Maio de 2018 *(eleito Hack do Mês!)*
- **Linux Technologies Berlin** — Julho de 2018 ([Arquivo do Meetup](https://www.meetup.com/linux-technologies-berlin/events/252302070/))
- **Python Users Berlin (PUB)** — Abril de 2019 ([Arquivo do Meetup](https://www.meetup.com/Python-Users-Berlin-PUB/events/258989401/))
- **PyCon 2019** (Cleveland, Ohio) — Maio de 2019: Sessão interativa de pôster *"Griode: the musical instrument for not-yet-musicians"*.

### Pôster de Referência & Guia Rápido

O pôster original da PyCon 2019 foi criado por Jérôme Petazzoni e redesenhado por [Elodie Trinh](https://twitter.com/mintismycolor) para explicar em um relance como trocar instrumentos e modos. *(Nota: o link original do Google Drive presente anteriormente no `README.md` retorna HTTP 404 atualmente; para uma referência visual completa e atualizada cobrindo todos os menus, layouts e botões, veja o nosso **[Guia de Referência Rápida](referencia-rapida.md)**.)*

---

## Documentação para Desenvolvedores & Código-Fonte

Tem interesse em entender como o Griode funciona internamente ou adicionar suporte a um novo controlador MIDI ou gridget?

- **[`DESIGN.md`](https://github.com/jpetazzo/griode/blob/master/DESIGN.md)** — Visão geral da arquitetura interna: gridgets, framebuffers `Surface` / `MaskedSurface`, fluxo de mensagens (`input → looper → devicechains → latch → arpeggiator → synth`) e modelo de dados.
- **Repositório:** [github.com/jpetazzo/griode](https://github.com/jpetazzo/griode)
