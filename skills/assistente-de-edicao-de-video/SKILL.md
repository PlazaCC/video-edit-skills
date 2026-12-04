---
name: assistente-de-edicao-de-video
description: Use quando o usuário quiser editar um vídeo, escolher um formato, retomar uma edição ou aprovar um render. Organize o projeto, acione a skill do formato e guarde referências aprovadas.
---

# Assistente de edição de vídeo

Use [Catálogo de formatos](references/formatos.md) para escolher a skill de edição. Use [Referências aprovadas](references/referencias-aprovadas.md) para registrar, recuperar e aproveitar aprendizados de renders aprovados.

## Escolher o formato

1. Para um pedido aberto como “Quero editar um vídeo”, pergunte “Qual formato você quer editar?” e liste todos os formatos do catálogo, indicando quais oferecem montagem por skill especializada e quais oferecem planejamento guiado. Inclua “Outro formato” para receber uma descrição. Use opções selecionáveis se disponíveis ou uma lista numerada. Se a skill de um formato cadastrado não estiver acessível, indique isso ao mencioná-lo e permita planejar a peça com os materiais disponíveis.
2. Se o usuário informar um formato inequívoco, siga direto. Se disser só “Reel”, “YouTube” ou outro canal, pergunte como o vídeo é construído. Para Talking Heads, use entrevista, depoimento, corte de podcast ou roteiro lido como subtipos de um único formato.
3. Para retomar, identifique projeto e versão pelo contexto e preserve o formato já escolhido. Para “aprove esse render” ou “salve como referência”, vá direto à seção de aprovação depois de identificar a peça. Se o pedido abranger somente estruturação, acione a skill de organização diretamente.

Para um formato com planejamento guiado, siga a linha correspondente no catálogo, registre os materiais disponíveis e avance com o roteiro, storyboard ou plano de captação que couber ao briefing.

## Estruturar todo projeto antes da edição

- Para qualquer formato, identifique o nome, o local e se o projeto já existe. Registre o briefing já fornecido e reúna as informações essenciais que estiverem faltando. Em pedidos só de orientação, apresente a estrutura aplicável.
- Use a skill `organizar-edicao-de-video` como etapa comum de todos os formatos. Use-a para criar a estrutura, inventariar a mídia solta ou revisar um projeto existente. Reaproveite a estrutura e os materiais já organizados. Preserve mídia vinculada e caminhos. Se a skill estiver indisponível, use a estrutura mínima indicada no catálogo e deixe explícito o que ainda precisa ser aplicado. Se houver arquivos vinculados e não for possível verificá-los, deixe os movimentos para uma etapa verificável.
- Se a mídia vier do Google Drive, passe o link ou a cópia acessível da pasta do job para a skill de organização. Use `Fala` como pista para A-roll e `Apoio` para B-roll. Aproveite o nome da pasta do job quando nenhum nome tiver sido definido, preserve a pasta compartilhada e encaminhe à edição apenas os caminhos de trabalho verificados. Se houver só uma captura de tela, solicite o link ou a cópia antes de importar.
- Ao preparar um projeto real, use a skill de organização para salvar o assunto, o briefing e o mapa de pastas em `AGENTS.md` na raiz da cópia de trabalho. Ao retomar, leia esse arquivo primeiro e aproveite as decisões já registradas. Se a skill de organização estiver indisponível, preserve o conteúdo existente e mantenha uma seção de contexto com resumo, entrega, mapa de pastas, estado da edição e links relativos para os documentos. Para Claude Code, use um `CLAUDE.md` que importe `@AGENTS.md`, preservando instruções já existentes.
- Passe a raiz do projeto, o caminho do `AGENTS.md`, os caminhos da mídia, o inventário disponível, o briefing e as dúvidas em aberto para a skill de formato. Aproveite o que as etapas já produziram. Evite repetir perguntas, criar uma segunda raiz ou importar duas vezes os mesmos arquivos. Deixe a skill de formato detalhar o plano, a montagem, o uso dos MCPs e o render de revisão.
- Se o usuário escolher “Outro formato”, registre como a peça deve funcionar e siga com a estruturação. Proponha as etapas editoriais que puder justificar com o briefing e as referências. Cadastre o formato como opção de planejamento quando o usuário pedir. Vincule a skill especializada quando estiver disponível.

- Após a etapa editorial, atualize o estado e os links do `AGENTS.md` para o roteiro, a matriz, a sequência e o render de revisão conforme os arquivos estiverem disponíveis. Ao registrar uma aprovação, aponte para a ficha da versão aprovada.

## Registrar aprovação e recuperar referências

- Registre uma referência quando o usuário aprovar uma versão identificável, inclusive se a aprovação vier em outra conversa com o projeto ou o render indicado. Se “gostei” puder significar feedback parcial ou houver mais de uma versão possível, confirme a aprovação ou a versão com uma pergunta curta. Um render concluído continua em revisão até haver aprovação.
- Verifique a versão aprovada e salve a ficha em `00_Producao/Referencias/Aprovadas/`. Se houver um destino compartilhado configurado e acessível, registre também lá para permitir buscas em jobs futuros. Use a ficha e a convenção de nomes da referência deste pacote. Evite duplicatas ao receber a mesma aprovação de novo. Em caso de conflito, preserve o registro e confirme o que mudou.
- Use a versão aprovada como referência editorial quando o usuário solicitar ou quando uma ficha acessível for claramente pertinente a um novo job do mesmo formato. Traga somente as escolhas que servem ao briefing atual. Registre o que funcionou e trate novos padrões como propostas para evolução das skills. Incorpore alterações permanentes ao catálogo ou às instruções de edição quando o usuário pedir ou aprovar a mudança.
