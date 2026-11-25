# Referências de renders aprovados

## Escolher o destino

Salve uma ficha por entrega e versão aprovada em `00_Producao/Referencias/Aprovadas/<entrega>_<versao>.md`. Crie a subpasta quando registrar a primeira aprovação. Exemplo de nome de ficha `Reel_9x16_pt-BR_v003.md`. Preserve os arquivos de versões anteriores.

Para acumular referências entre projetos, use uma pasta compartilhada que o usuário tenha indicado e o agente possa acessar. Uma estrutura possível é `<pasta-compartilhada>/<formato-id>/<projeto-id>/<entrega>_<versao>.md`. Se o usuário quiser escolher o local uma vez para vários jobs, registre-o em um arquivo `referencias-video.yaml` na raiz do workspace comum, com uma chave `destino` que aponte para o caminho da pasta autorizada. Resolva caminhos relativos a partir desse arquivo. Quando não houver destino compartilhado configurado ou acessível, mantenha a ficha no projeto e informe onde ela ficou. Se a raiz do projeto estiver inacessível, salve a ficha no destino compartilhado configurado, quando possível, e indique que falta registrá-la no projeto. Se ambos estiverem inacessíveis, entregue a ficha ao usuário e informe que ela ainda precisa ser arquivada.

Use o repositório de referências para buscar fichas autorizadas por formato, canal ou objetivo. No registro local, prefira um caminho relativo à raiz do projeto. No registro compartilhado, use um link durável já autorizado ou um caminho acessível naquele ambiente. Se só houver um caminho local, descreva seu escopo. Caso o usuário também peça para arquivar o MP4, salve uma cópia no destino autorizado e confira o acesso. Preserve os vínculos da edição e a versão que recebeu aprovação.

## Modelo de ficha

| Campo | O que registrar |
|---|---|
| Projeto e entrega | Nome e ID estável do projeto, nome da peça, canal e idioma. |
| Formato | ID do catálogo, subtipo e objetivo. |
| Aprovação | Versão, data, quem aprovou quando informado e referência à aprovação. Se a conversa não tiver link acessível, descreva a aprovação explícita e a data quando conhecida. |
| Arquivo | Caminho ou link do render exato aprovado. Identifique revisão ou master conforme o arquivo real. |
| Especificação | Proporção, resolução, duração e FPS quando disponíveis. |
| Materiais de apoio | Caminhos do briefing, roteiro e matriz usados, quando houver. |
| Escolhas reaproveitáveis | O que a peça fez com abertura, ritmo, enquadramento, B-roll, legendas, áudio e fechamento. Registre somente decisões pertinentes e verificáveis. |
| Retorno | O que foi explicitamente elogiado, alterado ou aprovado. Atribua comentários e diferencie observações do agente. |

Verifique o arquivo ou link antes de afirmar que a referência está disponível. Se o usuário identificar com precisão a entrega e a aprovação, registre os dados confirmados e sinalize eventual acesso ao render como pendente. Antes de gravar, procure uma ficha com a mesma chave de projeto, entrega e versão no destino autorizado. Se corresponder à mesma aprovação, reutilize a ficha. Se for uma aprovação de outro arquivo, resolva a identidade da entrega ou versão antes de salvar. Informe a versão registrada e o caminho da ficha.
