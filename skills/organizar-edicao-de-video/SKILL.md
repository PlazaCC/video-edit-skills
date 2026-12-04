---
name: organizar-edicao-de-video
description: Estruture projetos de edição no Premiere e After Effects. Use para receber mídia do Drive (Fala e Apoio), organizar footage, áudio, assets, legendas e renders ou revisar projetos existentes.
---

# Organizar edição de vídeo

## Escolher o modo de trabalho

- Se o pedido for para planejar ou revisar, mostre a árvore ou o mapa de origem e destino.
- Se o pedido for para criar e houver acesso ao destino, crie as pastas solicitadas e confira a árvore. Use o nome e o local informados. Para um template genérico, use `CLIENTE_NOME_DO_PROJETO` como raiz. Sem acesso ao destino, entregue a árvore copiável e informe onde ela ainda precisa ser aplicada.
- Se o projeto já existir, inventarie o que estiver acessível. Identifique a função de cada arquivo pelo nome, pela pasta de origem e pelo contexto do job. Sinalize itens ambíguos, por exemplo, um MP4 que possa ser uma captura original, um render do After ou um export para revisão.

## Registrar o contexto do projeto

Ao estruturar um projeto real, escreva ou atualize o resumo em `AGENTS.md` na raiz da cópia de trabalho. Registre o que o vídeo apresenta, a entrega, a estrutura de pastas aplicada e os links para os materiais existentes. Preserve instruções anteriores. Use [Contexto do projeto](references/contexto-do-projeto.md) para manter o documento e o import em `CLAUDE.md`.

## Estrutura padrão

Conserve os oito nomes numerados para manter a ordem. Para um job simples, crie dentro deles só as subpastas com uso previsto. Inclua todas as subpastas quando o usuário pedir o template completo.

| Pasta | Subpastas do template | Conteúdo |
|---|---|---|
| `00_Producao` | `Briefing_e_Roteiro`, `Referencias`, `Feedback_e_Aprovacoes`, `Licencas_e_Autorizacoes` | Documentos de produção, referências criativas, aprovações e comprovantes de direitos. |
| `01_Projetos` | `Premiere`, `After_Effects`, `Autosaves`, `Intercambio_XML_AAF` | Projetos `.prproj` e `.aep`, salvamentos automáticos, XML e AAF. |
| `02_Footage` | `Originais`, `Stock_e_Arquivo`, `Capturas_de_Tela`, `Proxies` | Material de origem e arquivos proxy. Dentro de `Originais`, use diária, câmera e cartão quando houver vários lotes. |
| `03_Audio` | `Som_Direto`, `Locucao`, `Musicas`, `Efeitos_Sonoros` | Áudio gravado separadamente, voz, trilhas, efeitos e ambiências. |
| `04_Assets` | `Identidade_Visual`, `Imagens`, `Graficos_e_Templates`, `Fontes_e_LUTs` | Logos, fotos, artes, templates, fontes e LUTs compartilhados entre os aplicativos. |
| `05_Legendas` | `Transcricoes`, `Em_Revisao`, `Finais` | Transcrições e arquivos como `.srt` e `.vtt`. Separe por idioma quando o job tiver mais de um. |
| `06_Renders_Intermediarios` | `After_Effects`, `Cor`, `Mixagem` | Renders e arquivos processados que voltam para a edição. |
| `07_Exports` | `Revisao`, `Master`, `Entrega` | Versões de revisão, master aprovado e cópias a entregar por canal, formato ou idioma. |

- Trate `After_Effects`, `Proxies`, `Intercambio_XML_AAF`, `Cor` e `Mixagem` como opcionais no job. Para After, use `01_Projetos/After_Effects` para o `.aep` e `06_Renders_Intermediarios/After_Effects` para renders que voltam ao Premiere.
- Mantenha cache de mídia e de disco fora da raiz do projeto. Preserve os autosaves na estrutura do projeto ou no backup.
- Guarde a legenda final reutilizável em `05_Legendas/Finais`. Copie-a para `07_Exports/Entrega` quando fizer parte da entrega.
- Use nomes consistentes para arquivos novos. Exemplo de projeto `Cliente_Campanha_v003.prproj` e de export `Cliente_Campanha_9x16_pt-BR_v003.mp4`. Preserve convenções existentes se o usuário já tiver uma.

## Receber mídia do Google Drive

Quando o usuário enviar uma pasta de recebimento do Drive ou uma cópia baixada ou sincronizada, reconheça `Fala` e `Apoio` dentro da pasta do job, ignorando diferenças de maiúsculas e minúsculas. Use o nome da pasta do job como sugestão de nome quando nenhum nome tiver sido definido. Uma captura de tela serve para identificar a estrutura. Se os arquivos ainda não estiverem acessíveis, solicite o link da pasta ou o caminho da cópia de trabalho antes de prometer importação.

| Origem | Classificação inicial | Destino para novos arquivos de vídeo |
|---|---|---|
| `Fala/` | Vídeo principal ou A-roll. Identifique falantes, takes e ângulos quando o material permitir. | `02_Footage/Originais/A_Roll/` |
| `Apoio/` | Imagens de cobertura ou B-roll. | `02_Footage/Originais/B_Roll/` |

- Use a pasta de origem como pista. Classifique áudio separado em `03_Audio`, assets em `04_Assets`, legendas em `05_Legendas` e stock ou arquivo em `02_Footage/Stock_e_Arquivo`, mesmo se vierem junto. Se apenas uma pasta existir, organize o material disponível e registre o que chegou.
- Trate a pasta compartilhada como fonte. Copie os arquivos de forma autorizada para a área de trabalho do projeto e preserve a origem, as subpastas úteis, os nomes e a estrutura completa dos cartões. Registre o caminho de origem e o destino no inventário. Em uma nova ingestão, confira o inventário e o arquivo de destino antes de copiar de novo. Se houver colisão entre arquivos diferentes, preserve ambos em destinos distintos.
- Antes de encaminhar ao Premiere ou ao After, confirme que os arquivos de trabalho estão disponíveis em um caminho que o aplicativo consegue ler. Para mídias já importadas, preserve os vínculos conforme a seção de projetos existentes.

## Aplicar em um projeto existente

1. Confira os destinos antes de criar pastas ou transferir arquivos. Preserve os nomes da mídia original, a estrutura completa dos cartões e a posição relativa dos arquivos dentro de cada cartão.
2. Preserve os caminhos das mídias, proxies e projetos vinculados por padrão. Se a reorganização exigir mudar esses caminhos, identifique quais vínculos precisam ser refeitos. Execute a mudança quando estiver no escopo autorizado e houver como verificar os vínculos depois. Quando não houver como verificá-los, apresente o plano de migração ou monte a estrutura em uma cópia autorizada.
3. Reaproveite as pastas já criadas e preserve os arquivos existentes. Em caso de colisão de nomes ou classificação incerta, mantenha os arquivos na origem até identificar um destino seguro. Um arquivo marcado como final só deve ir para `Master` quando houver evidência de aprovação.
4. Confira a árvore e o resultado das transferências realizadas. Informe o caminho da raiz, os movimentos ou cópias feitos e os itens que ainda dependem de classificação ou verificação.
