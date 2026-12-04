# Matriz de cortes e roteiro de montagem

## Inventário de fontes

Use uma tabela com `fonte_id`, caminho relativo à raiz, papel, falante, produto, grupo de sincronização, ângulo, áudio principal, deslocamento para a referência, FPS, duração, SRT e status. Defina o sinal do deslocamento explicitamente e valide a conversão nos dois sentidos. Exemplo de convenção: se um evento aparece em 00:00:12.400 no ângulo B e em 00:00:10.000 na referência, o mesmo evento ocorre na fonte B no tempo de referência + 2,400 s.

Um ângulo alternativo pode receber vídeo de B e áudio de uma fonte de som direto. Dê um ID a cada arquivo. Identifique takes separados antes de aproveitar uma fala parecida em outro enquadramento.

## Matriz de cortes em CSV

Use UTF-8, uma linha por evento executável e uma versão por entregável quando duração ou proporção mudar. Use uma linha para cada evento adicional com tempo próprio, como B-roll ou GC, vinculada à fala por `bloco`. Marque a trilha ou a camada para permitir sobreposição intencional. Nos exemplos, `V1` contém A-roll, `A1` contém a fala, `V2` contém B-roll e `V3` contém gráficos.

```csv
id,bloco,tipo,trilha,fonte_id,falante,produto,origem_in,origem_out,seq_in,seq_out,duracao_s,texto,nota,status
C001,B01,A_ROLL,V1,A001,Ana,Produto A,00:00:12.000,00:00:16.200,00:00:00.000,00:00:04.200,4.200,,Plano principal,confirmado
C002,B01,FALA,A1,S001,Ana,Produto A,00:00:10.000,00:00:14.200,00:00:00.000,00:00:04.200,4.200,"No início, a equipe fazia tudo manualmente.",Áudio principal do mesmo take,confirmado
C003,B01,B_ROLL,V2,B003,,Produto A,00:00:03.000,00:00:05.400,00:00:01.000,00:00:03.400,2.400,,Detalhe da atividade com áudio original silenciado,confirmado
C004,B01,GC,V3,,,,,,00:00:00.400,00:00:03.200,2.800,Ana | Operações,Confirmar grafia e cargo,pendente
```

Os dados do exemplo são fictícios. Registre a convenção temporal no começo do roteiro. Na matriz, use `HH:MM:SS.mmm`, tempos de origem relativos ao início do arquivo e Out exclusivo. Se a ferramenta usar timecode absoluto ou outro formato, converta apenas na chamada. Alinhe cortes de imagem ao frame da sequência considerando o FPS efetivo. Confirme a base de tempo e o tratamento de drop-frame se houver timecode SMPTE. Use vírgula para os milissegundos dentro do SRT.

Aponte a fala literal com base no áudio ou no SRT. Deixe texto novo em uma linha de GC, narração proposta ou cartela. Marque `pendente` quando fonte, tempo ou grafia estiverem sem validação. Antes de montar, confira se In é menor que Out, se os cortes estão dentro das fontes, se a duração bate com os tempos da sequência e se não há intervalos involuntários. Calcule a duração total pelo último Out da sequência, sem somar as camadas sobrepostas.

## Roteiro de montagem em Markdown

- **Identificação.** Projeto, versão, formato, canal, proporção, FPS e duração prevista.
- **Intenção.** Assunto ou produto, público, mensagem, contexto e CTA quando aplicável. Marque inferências para revisão.
- **Blocos.** Para cada bloco, informe ID, posição aproximada, função editorial, falante, produto, fala de referência, imagem de apoio, entrada de GC e IDs da matriz.
- **Pendências.** Aponte material faltante, dúvidas de produto, trechos sem sync verificado e confirmações de texto ou imagem.
- **Ajustes.** Registre mudanças pedidas pelo usuário por versão e sincronize os IDs e tempos com a matriz.

| Tipo de peça | O que priorizar |
|---|---|
| Entrevista | Resposta compreensível no contexto. Preserve a pergunta ou recupere seu contexto quando a resposta depender dela. |
| Depoimento | Experiência e credibilidade do falante. Preserve o que a pessoa atribui à própria experiência. |
| Corte de podcast | Trecho autossuficiente, sujeito da conversa identificado, afirmação ou história com desfecho. Use as reações quando ajudarem a entender a troca. |
| Roteiro lido | Compare takes por frase ou bloco. Guarde a intenção e a ordem do roteiro quando obrigatórias. Cubra junções visíveis com outro ângulo ou imagem pertinente. |
