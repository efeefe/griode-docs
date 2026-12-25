# Looper, Sequenciador de Passos & Modo Aprender

Aperte **`M1`** (`SESSION` / `5`) para abrir o **Controlador de Loops** — o gravador de loops MIDI de 64 espaços, editor de cortes, sequenciador de passos e modo de aprendizado "Simon Says" (Genius) do Griode.

---

## 1. Controlador de Loops (`M1` → 1ª Tela)

Todos os **64 pads** da grade 8×8 representam **64 espaços de loop independentes**:
- **Pad cinza escuro:** Espaço vazio (nenhum loop gravado ainda).
- **Pad na cor do canal:** Loop existente (sua cor corresponde ao canal MIDI em que ele toca).
- **Piscando devagar (1× por batida):** Armado para **reprodução (`PLAY`)**.
- **Piscando rápido (2× por batida):** Armado para **gravação (`REC`)**.
- **Piscando alternado devagar/rápido:** Armado para **reprodução e gravação ao mesmo tempo** (*overdub*!).

### Controles das Setas no Controlador de Loops

| Botão | Função | Indicação de LED |
| :---: | :--- | :--- |
| **`▲` (`UP`)** | Muda o modo de toque nos pads para **`PLAY`** | Rosa forte no modo `PLAY`; pisca devagar se houver algum loop armado para tocar |
| **`▼` (`DOWN`)** | Muda o modo de toque nos pads para **`REC`** | Rosa forte no modo `REC`; pisca rápido se houver algum loop armado para gravar |
| **`◀` (`LEFT`)** | **Rebobina** todos os loops tocando/gravando para o início (`tick_in`)<br>*(Ou **segure um pad de loop + aperte `◀`** para **APAGAR** aquele loop!)* | Rosa forte enquanto algum pad está sendo segurado (indicando que apagar está pronto) |
| **`▶` (`RIGHT`)** | **Play / Pause** do transporte global do looper | Rosa forte = rodando · Rosa claro = pausado |

> **Nota Importante sobre o Modo Inicial:** Quando o Griode liga, o Controlador de Loops inicia no modo **`LEARN`** (nem `▲` nem `▼` está rosa forte). Antes de tocar nos pads para gravar ou reproduzir loops, aperte **`▼`** (`REC`) ou **`▲`** (`PLAY`) primeiro!

---

### Passo a Passo: Gravando e Tocando seu Primeiro Loop

1. Certifique-se de estar no canal/instrumento que deseja gravar (ex.: piano no Canal 1 ou bateria no Canal 2).
2. Aperte **`M1`** (`SESSION` / `5`) para abrir o **Controlador de Loops**.
3. Aperte **`▼`** (`DOWN`) para entrar no modo **`REC`**.
4. Toque em qualquer pad vazio (cinza) — ele acende na **cor do seu canal** e **pisca rápido** (armado para gravação).
5. Aperte **`◀`** (`LEFT`) para voltar ao início e depois aperte **`▶`** (`RIGHT`) para iniciar o transporte (fica rosa forte).
6. Aperte **`M2`** (`NOTE` / `USER 1` / `6`) e **toque suas notas!**
   - *(Dica: se você tiver um Launchpad Pro, acompanhe o botão lateral `Click` piscando para manter o ritmo!)*
7. Ao terminar, aperte **`M1`** para voltar ao Controlador de Loops e aperte **`▶`** (`RIGHT`) para pausar o transporte.
8. Agora mude esse loop de gravação para reprodução:
   - Ainda no modo `REC` (`▼`), toque no pad do seu loop **novamente** para **desarmar a gravação** (para de piscar rápido).
   - Aperte **`▲`** (`UP`) para entrar no modo **`PLAY`**.
   - Toque no pad do seu loop **novamente** para **armar a reprodução** (começa a piscar devagar).
   - Aperte **`◀`** (`LEFT`) para rebobinar e depois **`▶`** (`RIGHT`) para dar play!
9. **Adicione outra camada:** Mude para o Canal 2 (`M3` → `▶`), escolha um novo instrumento, volte em `M1` → `▼` (`REC`), arme *outro* pad vazio enquanto seu primeiro loop continua armado para tocar, aperte `◀` depois `▶` e grave por cima!

### Apagando um Loop

Para limpar permanentemente um espaço de loop:
1. No Controlador de Loops, **aperte e segure** o pad do loop (por menos de 1 segundo — antes de abrir o Editor de Loop).
2. Enquanto segura o pad, aperte **`◀`** (`LEFT`).
3. Solte — o pad volta para cinza escuro e é removido da reprodução/gravação.

---

## 2. Editor de Loop (Segure Qualquer Pad de Loop > 1 Segundo)

Quer **cortar o ponto de início ou fim** de um loop gravado (ou entrar no Sequenciador de Passos)?

No Controlador de Loops, **aperte e segure qualquer pad de loop por mais de 1 segundo** para abrir o **Editor de Loop** daquele loop.

### Layout Visual

Os 64 pads representam uma linha do tempo de **64 células de colcheia** (12 ticks por pad; **cada fileira de 8 pads = 1 compasso em 4/4**, lendo da esquerda para a direita, da Fileira 8 de cima até a Fileira 1 de baixo):

```text
Fil. 8 (Comp. 1):  [IN] [ · ] [ · ] [ · ] [ · ] [ · ] [ · ] [ · ]
Fil. 7 (Comp. 2):  [ · ] [ · ] [ · ] [ · ] [ · ] [ · ] [ · ] [OUT]
Fil. 6 (Comp. 3):   .     .     .     .     .     .     .     .
...
Fil. 1 (Comp. 8):   .     .     .     .     .     .     .     .
```

| Cor do Pad | Significado |
| :--- | :--- |
| **Rosa Forte** | Limites de início (`tick_in`) e fim (`tick_out`) do loop |
| **Cinza Escuro** | Célula contém notas gravadas |
| **Cor do Canal** | Cursor de reprodução ao vivo (com o transporte rodando) |
| **Preto (Apagado)** | Célula vazia |

### Editando os Limites do Loop

- **Mover o marcador de Início (`tick_in`) ou Fim (`tick_out`):**
  1. Toque no pad **rosa forte** de `tick_in` (ou `tick_out`).
  2. Toque no **novo pad de destino** onde você quer que o loop comece (ou termine).
  - *(Nota: se um loop recém-criado tem `tick_out == 0`, tocar no pad superior esquerdo `(8, 1)` arma a definição de `tick_out`, e o próximo toque define o tamanho do loop!)*
- **Ouvir notas:** Tocar em qualquer pad que não seja marcador reproduz uma prévia das notas gravadas naquela célula.

### Controles das Setas no Editor de Loop

| Botão | Ação |
| :---: | :--- |
| **`▲` (`UP`)** | Volta para o **Controlador de Loops** |
| **`▼` (`DOWN`)** | Abre o **Sequenciador de Passos** para este loop |

---

## 3. Sequenciador de Passos (`▼` a partir do Editor de Loop)

O **Sequenciador de Passos** é ideal para programar **batidas de bateria** precisas, linhas de baixo e padrões rítmicos em uma grade de 32 passos (4 compassos de colcheias).

### Como Abrir

1. No Controlador de Loops (`M1`), crie um loop no canal desejado (por exemplo, mude para um canal com bateria, aperte `▼` `REC`, toque em um pad vazio e toque novamente para desarmar a gravação — ou segure diretamente um pad de loop já existente).
2. **Segure esse pad de loop por > 1 segundo** → abre o **Editor de Loop**.
3. Se o loop ainda não tiver ponto de fim, toque em `(8, 1)` e depois em `(Fileira 7, Col 8)` (2 compassos) ou `(Fileira 8, Col 8)` (1 compasso) para definir `tick_out`!
4. Aperte **`▼`** (`DOWN`) → abre o **Sequenciador de Passos**!

### Layout Visual

A grade é dividida em **duas metades**:

```text
Fil. 8 (Comp. 1):  [●] [ ] [●] [ ] [●] [ ] [●] [ ]   ┐
Fil. 7 (Comp. 2):  [●] [ ] [●] [ ] [●] [ ] [●] [ ]   │  4 fileiras de cima: 32 passos de colcheia
Fil. 6 (Comp. 3):  [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ]   │  (4 compassos de 4/4, de cima-esq. a baixo-dir.)
Fil. 5 (Comp. 4):  [ ] [ ] [ ] [ ] [ ] [ ] [ ] [ ]   ┘
────────────────────────────────────────────────────
Fil. 4 (Seletor):  [   4 fileiras de baixo do seu Seletor de Notas / Bateria      ]
Fil. 3 (Seletor):  [   Toque em qualquer pad aqui para escolher qual peça ou      ]
Fil. 2 (Seletor):  [   nota programar (acende em rosa forte quando selecionada!)  ]
Fil. 1 (Seletor):  [                                                              ]
```

### Cores dos Passos (4 Fileiras de Cima)

| Cor | Significado |
| :--- | :--- |
| **Âmbar** | Posição atual do cursor ao vivo (enquanto o transporte toca) |
| **Rosa Forte** | A **nota/peça selecionada atualmente** está programada neste passo |
| **Branco** | *Outras* notas/peças estão programadas exatamente nesta batida |
| **Cinza Escuro** | Existem notas fora da grade dentro deste passo (de gravação ao vivo) |
| **Preto (Apagado)** | Passo vazio |

### Programando uma Batida

1. Toque em um pad nas **4 fileiras de baixo** (ex.: Bumbo em `(Fileira 1, Col 1)` no modo bateria `FOUR_EIGHT`). Você ouve o som e o pad fica **rosa forte**.
2. Toque nos pads nas **4 fileiras de cima** para ligar ou desligar o bumbo em cada passo de colcheia!
3. Toque na Caixa (`Fileira 2, Col 2`), marque nos tempos 2 e 4 (`Cols 3 e 7`), depois toque no Chimbal Fechado (`Fileira 2, Col 8`) e preencha a fileira!
4. Aperte **`▲`** (`UP`) para voltar ao Editor de Loop, aperte **`▲`** de novo para voltar ao Controlador de Loops, arme o loop no modo `PLAY` (`▲`) e aperte **`▶`** (`RIGHT`) para ouvir sua batida! *(Dica pro: se você iniciar a reprodução antes de entrar no Sequenciador de Passos, pode editar a batida ao vivo enquanto ela toca em loop!)*

---

## 4. Modo Aprender (Professor "Simon Says" / Genius) & Importando Arquivos MIDI

Criado originalmente por Jérôme para seus sobrinhos pequenos, o Griode inclui um modo interativo de aprendizado de músicas no estilo **Genius / Simon Says**:

1. **O Griode toca uma frase** da música (ex.: 2 ou 4 compassos) e acende as notas no Seletor de Notas em rosa claro para você observar onde elas ficam.
2. A grade inteira **pisca em amarelo** — sua vez!
3. **Repita a frase** no Seletor de Notas:
   - **Acertou todas as notas?** A grade **pisca em verde** e o Griode avança para a próxima frase da música!
   - **Nota errada ou demorou demais?** A grade **pisca em vermelho** e o Griode repete a mesma frase para você tentar de novo.
   - Quando a música termina (silêncio por uma frase completa), o modo Professor para automaticamente.

### Iniciando o Modo Aprender

- Ao ligar o Griode, o Controlador de Loops (`M1`) já inicia diretamente no modo **`LEARN`**.
- Basta dar um toque rápido em qualquer pad de loop existente no modo `LEARN` — o Griode muda a grade para o canal daquele loop, abre o Seletor de Notas e começa a ensinar a música!

### Importando Músicas `.mid` para o Modo Aprender (`mid2loop.py`)

O Griode inclui o utilitário de linha de comando [`mid2loop.py`](https://github.com/jpetazzo/griode/blob/master/mid2loop.py) para converter um arquivo MIDI padrão em um loop didático salvo em `state/`:

```bash
.venv/bin/python mid2loop.py <musica.mid> <fileira> <coluna> <compassos_por_frase>
```

Exemplo: importar `melody.mid` para o pad `(Fileira 1, Col 1)` do Controlador de Loops com frases de 2 compassos:
```bash
.venv/bin/python mid2loop.py melody.mid 1 1 2
```

Também há um script em lote [`mid2loop.sh`](https://github.com/jpetazzo/griode/blob/master/mid2loop.sh) que importa `songs/1.mid` até `songs/8.mid` na Fileira 1 (frases de 2 compassos) e Fileira 2 (frases de 4 compassos).

*(Notas: `mid2loop.py` atribui os loops importados ao Canal 4 (`channel = 3`) e quantiza as notas em semicolcheias (`6` ticks). Reinicie o Griode após importar para carregar os novos arquivos YAML de estado.)*

---

**Próximo:** Personalize cores de LED, resolva problemas de áudio ou hardware e inspecione a persistência em [Solução de Problemas & Personalização](solucao-de-problemas-e-personalizacao.md).
