# Documentação do Usuário do Griode (Português Brasileiro)

Bem-vindo à documentação completa do **Griode** (*Grid + Diode*) — o instrumento musical open-source, plug-and-play, escrito em Python que transforma um Novation Launchpad (ou controlador MIDI em grade semelhante) e um computador Linux ou Raspberry Pi em um sintetizador, arpejador, looper e sequenciador de passos autônomo.

> **Feito para todo mundo — inclusive para quem ainda não é músico.**
> Você não precisa de um notebook rodando uma DAW comercial nem de formação em teoria musical para fazer música com o Griode. Escolha uma escala, escolha um som e saia tocando.

*(Prefer reading in English? See **[en/README.md](../en/README.md)**!)*

---

## Edições em PDF para Imprimir (Português Brasileiro)

### Edição Manual Completo do Usuário
- **[Manual do Usuário do Griode (PDF)](../pdf/Griode-Manual-do-Usuario.pdf)** — Manual técnico completo e ilustrado em A4, com capa, sumário e diagramas coloridos do Launchpad.
- **[Pôster de Referência Rápida (PDF)](../pdf/Griode-Poster-Referencia-Rapida.pdf)** — Pôster visual de mesa em 2 folhas A4 paisagem para imprimir e deixar ao lado do seu Launchpad.

### Edição Infantil & Iniciantes (~10 anos)
- **[Missão Teoria Musical para Crianças (PDF)](../pdf/Griode-Teoria-Musical-para-Criancas.pdf)** — Método focado em 8 fases lúdicas para ensinar os fundamentos da teoria musical (altura, ritmo, escalas, intervalos, acordes em triângulo e forma musical) para crianças que se distraem fácil — usando só 1 som de piano!
- **[Guia Musical Infantil (PDF)](../pdf/Griode-Guia-Infantil.pdf)** — Livreto ilustrado e divertido com 8 missões musicais práticas e artes coloridas do Launchpad (sem teoria musical).
- **[Pôster Musical Infantil (PDF)](../pdf/Griode-Poster-Infantil.pdf)** — Pôster visual de 2 folhas A4 paisagem feito especialmente para jovens exploradores.

*(Para regerar todos os PDFs após edições, execute `python3 scripts/build_all_pdfs.py`, ou rode qualquer script individual na pasta `scripts/`.)*

---

## Edição Infantil & Iniciantes (Markdown)

- **[Missão Teoria Musical para Crianças (~10 anos)](teoria-musical-para-criancas.md)** — Método antidistração em 8 fases de 10 minutos para ensinar fundamentos de teoria musical (altura, semitom/tom, oitavas, pulso e pausas, escalas, maior/menor, intervalos, acordes e composição de 4 acordes) usando só 1 som de piano.
- **[Guia Musical para Jovens Exploradores](guia-infantil.md)** — 8 missões práticas sem teoria musical: Tabuleiro Luminoso, Modo Mágico Sem Errar, Climas da Música, Loja de Instrumentos & Bateria, Banda de 16 Cores, Robô do Ritmo, Botão Cola, Gravador & Fábrica de Batidas, Jogo do Genius, Volume/Efeitos e Velocidade (+ recado para pais e professores).
- **[Resumo Rápido Infantil de 1 Página](guia-rapido-infantil.md)** — Consulta rápida de todos os botões e dos truques mais legais.

---

## Mapa do Manual Completo do Usuário (Markdown)

| Guia | O Que Você Vai Aprender |
| :--- | :--- |
| **[Guia de Referência Rápida](referencia-rapida.md)** | Mapa visual de uma página com todos os menus, botões e grades 8×8 — mantenha aberto enquanto toca! |
| **[Primeiros Passos & Instalação](primeiros-passos.md)** | Requisitos de hardware, instalação no Debian/Ubuntu e Raspberry Pi, SoundFonts, inicialização automática com systemd e áudio USB. |
| **[Conceitos Básicos & Navegação](conceitos-e-navegacao.md)** | Pads vs. botões redondos, gridgets, sistema de 4 menus, 16 canais MIDI, paletas de cores (RGB vs. RG), múltiplos controladores e persistência. |
| **[Tocando Notas, Escalas & Baterias](tocando-escalas-e-bateria.md)** | Teclados Cromático, Diatônico e Magic Tone (Tonnetz); layouts de Bateria; e o Seletor de Escalas (tonalidades, escalas customizadas, modos gregos e escalas exóticas). |
| **[Instrumentos, Latch, Mixer & Tempo](instrumentos-e-som.md)** | Seleção de SoundFonts e instrumentos General MIDI, teste de sons ao vivo, modo Latch (sustentação), faders de Volume/Chorus/Reverb, ajuste de BPM e Seletor de Cores. |
| **[Arpejador & Criador de Riffs](arpejador.md)** | Domine as 3 páginas do Arpejador: ordem das notas, velocidade, padrões de velocity e gate, motivos melódicos e receitas passo a passo para baixo dos anos 80 e riffs generativos. |
| **[Looper, Sequenciador de Passos & Modo Aprender](looper-e-sequenciador.md)** | Gravação e reprodução de loops, cortes no Editor de Loop, programação de batidas no Sequenciador de Passos e aprendizado de músicas no modo Genius/Simon-Says. |
| **[Solução de Problemas & Personalização](solucao-de-problemas-e-personalizacao.md)** | Logs de depuração, reset do estado YAML, personalização do `palette.yaml`, dicas de áudio e Raspberry Pi, teclados MIDI externos e peculiaridades conhecidas. |
| **[Vídeos, Palestras & Recursos](recursos.md)** | A história de Jérôme Petazzoni, índice guiado dos vídeos no YouTube, slides, palestras e documentação interna para desenvolvedores (`DESIGN.md`). |

---

## Por Onde Começar?

- **Tocando com crianças ou iniciantes sem teoria musical?** Comece pelo **[Guia Musical para Jovens Exploradores](guia-infantil.md)**!
- **Chegando agora no Griode?** Comece em [Primeiros Passos & Instalação](primeiros-passos.md) e depois leia [Conceitos Básicos & Navegação](conceitos-e-navegacao.md).
- **Já está com o Griode rodando e pronto para tocar?** Vá direto para o [Guia de Referência Rápida](referencia-rapida.md) ou [Tocando Notas, Escalas & Baterias](tocando-escalas-e-bateria.md).
- **Quer criar linhas de baixo dos anos 80 ou melodias generativas?** Vá para [Arpejador & Criador de Riffs](arpejador.md).
- **Quer gravar loops ou montar batidas de bateria?** Confira [Looper, Sequenciador de Passos & Modo Aprender](looper-e-sequenciador.md).
- **Montando um Raspberry Pi sem monitor (headless)?** Veja as seções de [systemd e áudio](primeiros-passos.md#iniciando-automaticamente-no-boot-raspberry-pi--linux) e [Solução de Problemas & Personalização](solucao-de-problemas-e-personalizacao.md).
