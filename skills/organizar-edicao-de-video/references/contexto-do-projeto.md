# Contexto do projeto em AGENTS.md

Crie ou atualize `AGENTS.md` na raiz da cópia de trabalho ao estruturar um projeto real. Leia o arquivo ao retomar o trabalho. Atualize o resumo quando houver uma mudança confirmada de briefing, estrutura, sequência de edição, versão de revisão ou aprovação. Use o documento como ponto de partida para retomar o projeto e mantenha o detalhamento nos documentos de produção e edição.

## Como manter os arquivos

- Leia o `AGENTS.md` existente antes de escrever. Preserve as instruções que já estiverem lá. Em um arquivo novo, escreva um único bloco de contexto. Se o arquivo já existir sem esse bloco, acrescente-o depois do conteúdo existente. Em atualizações posteriores, edite somente o bloco entre os marcadores e preserve as outras instruções e campos ainda válidos.
- Para Claude Code, crie um `CLAUDE.md` ao lado com o import `@AGENTS.md` em uma linha própria, fora de blocos de código. Se o arquivo já existir, acrescente o import apenas se ele ainda não carregar `AGENTS.md`. Preserve instruções específicas do Claude. Se os dois nomes já apontarem para o mesmo arquivo, mantenha o arranjo e edite o destino uma vez.
- Registre fatos confirmados e marque informações essenciais que ainda dependem do briefing. Use caminhos relativos à raiz para arquivos do projeto. Registre somente pastas e caminhos que existem ou marque explicitamente o que está planejado. Faça links para briefing, inventário, matriz, roteiro e fichas de aprovação conforme forem produzidos.
- Quando tiver apenas a pasta compartilhada como fonte, escreva na cópia de trabalho. Se o destino estiver inacessível ou o usuário só pedir planejamento, apresente o contexto proposto e informe que ainda falta salvá-lo na raiz. Para template vazio, deixe os campos para preencher quando houver um projeto.

## Modelo de conteúdo

```markdown
<!-- contexto-edicao-video:inicio -->
## Contexto do projeto de vídeo

- **Projeto** — [nome do projeto]
- **Sobre o projeto** — [o que está sendo apresentado, para quem e com qual objetivo]
- **Formato e entrega** — [formato editorial, canal, proporção, duração-alvo e idioma]
- **Mensagem e decisões confirmadas** — [mensagem principal, produto, falas obrigatórias, identidade e CTA conforme o briefing]
- **Estado da edição** — [etapa, sequência e versão verificada, pendências e próximo passo]

### Estrutura do projeto

| Pasta | O que está aqui |
|---|---|
| `00_Producao/` | Briefing, roteiro, referências e feedback. |
| `01_Projetos/` | Projetos editáveis do Premiere e, se usado, do After Effects. |
| `02_Footage/` | Vídeos principais e de apoio em `Originais/A_Roll/` e `Originais/B_Roll/` quando separados. |
| `03_Audio/` | Áudio separado. |
| `04_Assets/` | Identidade visual, gráficos e outros assets. |
| `05_Legendas/` | Transcrições e legendas. |
| `06_Renders_Intermediarios/` | Arquivos renderizados que voltam para a montagem. |
| `07_Exports/` | Renders de revisão, masters e entregas. |

### Referências da edição

- [Briefing, inventário, matriz e roteiro conforme existirem]
- [Projeto editável e sequência usada]
- [Render de revisão atual ou ficha da versão aprovada, conforme o estado]
<!-- contexto-edicao-video:fim -->
```

Adapte a tabela à estrutura real, incluindo a origem `Fala` e `Apoio` quando relevante. Troque os campos do modelo pelo conteúdo disponível. Num projeto com pouca informação, indique o que precisa ser confirmado e inclua os links à medida que os arquivos existirem.
