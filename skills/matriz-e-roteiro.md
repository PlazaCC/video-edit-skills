# Catálogo de formatos de edição

| ID | Formato | Quando escolher | Skill de edição |
|---|---|---|---|
| `talking-heads` | Talking Heads | Entrevista, depoimento, corte de podcast ou roteiro lido, com fala como eixo da montagem. | `editar-talking-heads` |

Use este catálogo para montar o menu. Mostre o nome e exemplos curtos. Se o ambiente não puder listar skills, tente localizar somente a skill cadastrada usando o mecanismo disponível. Confirme a disponibilidade antes de delegar a montagem. Acrescente uma linha para cada novo formato com ID estável, nome, exemplos de uso e o nome exato da skill instalada. Se os agentes estiverem em plataformas diferentes, distribua a versão atualizada do assistente e da nova skill em cada ambiente.

## Organização comum

A skill `organizar-edicao-de-video` é a referência para todos os formatos. Quando ela estiver indisponível, reaproveite as pastas do projeto e use estes caminhos para material novo.

| Pasta | Material |
|---|---|
| `00_Producao` | Briefing e roteiro em `Briefing_e_Roteiro/`, referências em `Referencias/` e feedback em `Feedback_e_Aprovacoes/`. |
| `01_Projetos` | Arquivos editáveis em `Premiere/` e, se usado, `After_Effects/`. |
| `02_Footage` | Mídia original em `Originais/`, stock em `Stock_e_Arquivo/`, capturas em `Capturas_de_Tela/` e proxies em `Proxies/`. |
| `03_Audio` | Som direto, locução, trilhas e efeitos sonoros. |
| `04_Assets` | Identidade visual, imagens, gráficos, templates, fontes e LUTs. |
| `05_Legendas` | SRTs de origem em `Transcricoes/`, versões para revisão em `Em_Revisao/` e aprovadas em `Finais/`. |
| `06_Renders_Intermediarios` | Material que volta para a edição, como renders do After, cor ou mixagem. |
| `07_Exports` | Vídeos para aprovação em `Revisao/`, master em `Master/` e arquivos de entrega em `Entrega/`. |

Ao receber mídia pelo Drive sem a skill de organização disponível, trate os vídeos principais de `Fala/` como A-roll em `02_Footage/Originais/A_Roll/` e os vídeos de cobertura de `Apoio/` como B-roll em `02_Footage/Originais/B_Roll/`. Encaminhe áudio, assets e legendas para as respectivas pastas e organize uma cópia acessível ao editor.
