# Assistente de edição de vídeo

Skills em português para preparar, editar e retomar projetos de vídeo com agentes de IA.

| Skill | Função |
|---|---|
| `assistente-de-edicao-de-video` | Recebe o pedido, identifica o formato, aciona as outras skills e registra renders aprovados. |
| `organizar-edicao-de-video` | Organiza o material recebido, incluindo `Fala` e `Apoio` do Drive. Documenta o contexto na raiz do projeto. |
| `editar-talking-heads` | Prepara SRTs, matriz de cortes e roteiro. Orienta a montagem no Premiere e o uso opcional do After Effects. |

## Formatos da RPR

O assistente oferece oito formatos. Talking Heads tem uma skill de montagem. Voice-over, edição simples com letterings, edição + estimulante, eventos, trend, motion a partir de PSD e motion no vídeo completo têm planejamento guiado e referências no [catálogo](skills/assistente-de-edicao-de-video/references/formatos.md).

## Instalar no Antigravity e no Claude Code

Com Git e Python 3 instalados, clone o repositório e execute o instalador na raiz.

```sh
git clone https://github.com/PlazaCC/video-edit-skills.git assistente-edicao-video
cd assistente-edicao-video
python3 install.py
```

No Windows, use `py -3 install.py`. Se você tiver baixado o ZIP do repositório, extraia e execute o instalador dentro da pasta extraída.

Sem argumentos, o instalador copia as skills para os dois aplicativos. Use `--target antigravity` ou `--target claude-code` para escolher um. Os destinos padrão são `~/.gemini/config/skills/` e `~/.claude/skills/`. Se `CLAUDE_CONFIG_DIR` estiver definido, o instalador usa a pasta `skills/` desse local. A versão anterior é preservada na pasta vizinha `skills-backups/` quando for substituída.

Para atualizar, execute na cópia clonada:

```sh
git pull --ff-only
python3 install.py
```

## Instalar no Claude.ai ou no Cowork

Gere os ZIPs individuais:

```sh
python3 install.py --zips dist
```

No Windows, use `py -3 install.py --zips dist`. Envie os três ZIPs de `dist/` em **Personalizar → Habilidades → + → Criar habilidade → Carregar uma habilidade**. Ao atualizar, gere os ZIPs de novo e atualize as skills no Claude. Comece com “Quero editar um vídeo”.

## Acrescentar um formato

Adicione a skill em `skills/nome-do-formato/SKILL.md` e cadastre o formato em `skills/assistente-de-edicao-de-video/references/formatos.md`. O instalador e o gerador de ZIPs incluem as novas pastas que contêm um `SKILL.md`.

Use o repositório para versionar as skills. Os projetos, mídias, documentos `AGENTS.md` e `CLAUDE.md` de cada job e fichas de aprovação ficam nas respectivas pastas de trabalho ou no destino compartilhado autorizado. Os MCPs do Premiere e do After Effects precisam estar configurados no ambiente que executará a edição.
