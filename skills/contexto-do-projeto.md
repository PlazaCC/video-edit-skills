---
name: editar-talking-heads
description: Planeje e edite talking heads no Premiere via MCP. Use para entrevistas, depoimentos, cortes de podcast e roteiros lidos. Gere SRTs, matriz de cortes, roteiro e renders de revisão.
---

# Editar Talking Heads

Conduza o trabalho do briefing ao render de aprovação. Use o Premiere para montar a sequência e o After Effects quando houver uma composição que o projeto realmente peça. Para planejar a edição, leia [Matriz de cortes e roteiro](references/matriz-e-roteiro.md). Para analisar o formato visual, consulte [Hortron e Ballet Expressão](references/referencias-visuais.md).

## 1. Nomear o projeto e definir o briefing

- Comece registrando o nome do projeto. Reaproveite o nome informado ou claramente identificado no projeto existente. Se faltar, pergunte antes de nomear as entregas ou criar o projeto. Use o mesmo nome na raiz, no Premiere e como prefixo das entregas.
- Identifique o tipo de peça, proporção, duração-alvo ou limite, assunto, público, objetivo, distribuição e versões. Registre a mensagem principal, produto ou serviço em foco, falas obrigatórias, idioma, legendas, identidade visual e CTA quando aplicável. Reaproveite o briefing e outros materiais já fornecidos. Agrupe perguntas que afetem a montagem.
- Se o pedido cobrir só o planejamento, termine com os materiais editoriais. Se abranger execução, descubra cedo quais ferramentas de Premiere e After estão conectadas e mantenha a preparação em andamento mesmo quando uma etapa de edição estiver bloqueada.

## 2. Inventariar e organizar o material

- Liste os vídeos principais (A-roll), ângulos, takes, falantes, produtos, B-roll, áudio separado, assets gráficos e legendas recebidas. Atribua um ID estável a cada fonte usada e registre caminho, duração, FPS, conteúdo provável e a relação com outras fontes. Use nomes, metadados e uma amostra curta de imagem ou áudio para classificar. Sinalize itens ambíguos.
- Distinga ângulos simultâneos do mesmo take, repetições com falas similares e gravações independentes. Agrupe ângulos só após validar a sincronização por timecode, claquete ou waveform. Escolha o áudio principal por grupo e confira o sync no começo e mais adiante em falas longas. Entre ângulos, mantenha o áudio principal contínuo. Para pessoas gravadas separadamente, registre quem fala e sobre qual produto em cada trecho. Em um render com vários produtos, marque a mudança de assunto e associe cada imagem e GC ao produto correto.
- Use `organizar-edicao-de-video` quando disponível. Para uso independente, siga os caminhos abaixo, reaproveitando a estrutura do usuário. Classifique itens incertos no inventário até confirmar o destino. Preserve nomes da mídia original, cartões completos e vínculos existentes. Antes de mover mídia já vinculada, garanta que os vínculos poderão ser validados na cópia de trabalho ou no projeto.

| Material | Destino padrão |
|---|---|
| Briefing, inventário, matriz e roteiro | `00_Producao/Briefing_e_Roteiro/` |
| Referências e feedback | `00_Producao/Referencias/` e `00_Producao/Feedback_e_Aprovacoes/` |
| A-roll e B-roll gravados | `02_Footage/Originais/`, com `A_Roll/` e `B_Roll/` se necessário |
| B-roll de stock ou arquivo e proxies | `02_Footage/Stock_e_Arquivo/` e `02_Footage/Proxies/` |
| Áudio separado e assets gráficos | `03_Audio/` e `04_Assets/` |
| SRTs fonte, em revisão e finais | `05_Legendas/Transcricoes/`, `05_Legendas/Em_Revisao/` e `05_Legendas/Finais/` |
| Projetos Premiere e After | `01_Projetos/Premiere/` e, se usado, `01_Projetos/After_Effects/` |
| Renders do After que voltam para a edição | `06_Renders_Intermediarios/After_Effects/` |
| Renders de aprovação | `07_Exports/Revisao/` |

## 3. Extrair SRTs e entender o conteúdo

- Para cada vídeo com fala usada, reaproveite o SRT recebido se estiver sincronizado, extraia a faixa de legenda embutida quando houver ou transcreva o áudio com uma ferramenta disponível. Para ângulos do mesmo take, use a transcrição do áudio principal e registre a relação e o deslocamento de cada ângulo para consultar os tempos. Se o SRT precisar ser entregue por arquivo fonte, derive e verifique a versão de cada ângulo. Para B-roll mudo, registre que não há fala a transcrever.
- Salve os SRTs de origem em `05_Legendas/Transcricoes/` com ID do clipe ou grupo e idioma, em UTF-8, com tempos relativos à fonte. Confira início, fim, sincronia, nomes próprios, produtos e termos técnicos. Identifique falantes na matriz. Se não houver áudio, SRT ou ferramenta de transcrição acessível, informe quais fontes estão pendentes e trabalhe com o material confirmado. Preserve os limites da transcrição automática e revise os trechos selecionados no áudio.
- Se o briefing e o SRT deixarem claros o produto ou assunto, a proposta e o que deve ser apresentado, siga com esse entendimento e sinalize inferências relevantes. Se estiver faltando contexto, pergunte o que está sendo apresentado, qual mensagem o público precisa levar e, quando houver mais de um produto, o que pertence a cada um. Preserve a atribuição de opiniões e as ressalvas das falas. Confirme informações de produto que mudem a mensagem ou que entrem em conflito com o briefing.

## 4. Criar e apresentar a matriz e o roteiro

- Gere uma matriz de cortes em CSV e um roteiro de montagem em Markdown, com a mesma versão, em `00_Producao/Briefing_e_Roteiro/`. Siga o modelo do pacote para identificar fonte, falante, produto, In/Out de origem, destino na sequência, duração, fala, câmera, áudio, B-roll, textos, legendas e pendências.
- Escolha uma abertura que faça sentido para a peça, organize os blocos por ideia, sustente cada fala com material disponível e encerre de acordo com o briefing. Corte repetições, erros e pausas que atrapalham a compreensão preservando intenção, contexto e naturalidade. Use B-roll para ilustrar a fala, marcar a mudança de assunto ou cobrir um corte. Faça a montagem caber no tempo sem eliminar qualificações importantes.
- Apresente os arquivos, a ordem dos blocos, a duração prevista e as decisões que precisam de retorno. Aplique ajustes solicitados nos dois arquivos antes de seguir. Respeite uma etapa de aprovação da matriz quando o usuário a pedir. Se o usuário já tiver autorizado executar após a apresentação e as decisões essenciais estiverem resolvidas, siga para a montagem.

## 5. Montar pelo MCP do Premiere e usar o After quando necessário

- Inspecione o esquema das ferramentas realmente disponíveis no MCP e confirme qual instalação, projeto e sequência serão afetados. Mapeie criação ou abertura e salvamento de projeto, importação, criação de sequência, edição de clipes e trilhas, legendas e exportação. Use operações efetivamente suportadas e confirme caminhos acessíveis ao aplicativo. Quando faltar uma capacidade, registre o bloqueio e continue as etapas independentes. Gere um arquivo de intercâmbio apenas se houver um formato compatível e base suficiente para validá-lo.
- Crie ou abra o projeto com o nome definido em `01_Projetos/Premiere/`. Preserve a montagem anterior com uma sequência versionada quando estiver revisando um projeto. Importe e confira a mídia. Configure proporção, resolução de montagem e FPS da sequência segundo a entrega. Confirme se o MCP aceita frames, segundos, ticks ou outro formato, e se os tempos da fonte partem do zero ou do timecode do clipe.
- Insira primeiro A-roll e áudio principal nos tempos previstos. Confira a primeira inserção antes de aplicar o restante. Após cada grupo de mudanças, leia ou inspecione a timeline para validar fonte, In/Out, posição e trilhas. Se uma operação falhar parcialmente, confira o que foi aplicado antes de repetir. Depois insira B-roll, gráficos, trilha, transições necessárias e legendas. Mantenha trechos sem fonte ou tempo confirmado como pendências e aplique os trechos confirmados quando a montagem parcial fizer sentido para o usuário. Gere o SRT de revisão com os tempos da sequência montada e confira a versão que será exportada.
- Use o MCP do After para composições necessárias, como animação de GC ou tratamento visual. Salve o `.aep` no lugar previsto e use Dynamic Link quando suportado e verificado. Se a ligação não estiver disponível, use um render intermediário com tamanho, FPS, duração e transparência compatíveis quando a peça pedir. Importe e confira o resultado na sequência. Se o MCP do After estiver indisponível e o efeito for opcional, monte o restante no Premiere e sinalize a pendência.

## 6. Renderizar e entregar para aprovação

- Exporte a sequência de revisão para `07_Exports/Revisao/`. Prefira MP4 H.264 com áudio AAC e resolução reduzida, preservando a proporção e o FPS da sequência. Na ausência de especificação, use como ponto de partida `720×1280` em 9:16 ou `1280×720` em 16:9, sem ampliar fontes menores. Use legendas visíveis no vídeo de revisão quando elas fizerem parte da avaliação e entregue SRT avulso se solicitado.
- Nomeie como `Projeto_9x16_REV_v001.mp4` e incremente a versão após ajustes. Se o render for assíncrono, acompanhe até concluir. Confira se o arquivo existe e abre, duração, proporção, áudio, sync, legibilidade, começo, fim e pontos de corte representativos. Se a revisão estiver parcial, diga o que ficou sem verificar.
- Se o MCP não oferecer exportação, use uma via de render disponível e verificável dentro do escopo. Se não houver, salve a montagem versionada e entregue o caminho da sequência e os parâmetros de exportação, indicando que o render está pendente.
- Entregue os caminhos do render, da matriz e do roteiro, com versão, duração e pendências. Disponibilize o render para aprovação. Envie ou publique em um destino externo somente quando houver autorização para esse destino. Registre feedback recebido e versione a próxima rodada quando solicitada.
