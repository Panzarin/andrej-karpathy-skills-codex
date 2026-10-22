# Karpathy DEV e INFRA

Dois perfis de trabalho baseados nas quatro diretivas originais: pensar antes de agir, simplicidade, mudanças cirúrgicas e execução orientada a objetivos verificáveis.

| Perfil | Skill | Aplicação |
| --- | --- | --- |
| DEV | `karpathy-guidelines` | Implementação, revisão, depuração e refatoração de software. |
| INFRA | `karpathy-infra` | Infraestrutura, troubleshooting, serviços, IaC, deploys e configurações. |

O perfil DEV preserva as quatro seções da skill de origem; acrescenta delimitação de escopo e um modelo de projeto. INFRA adapta os mesmos quatro princípios às evidências, à intervenção e à verificação operacional.

## Como usar nesta instalação local

As duas skills podem ser instaladas como skills pessoais. `GLOBAL-AGENTS.md` contém a base persistente e a seleção de perfil, destinada à integração em `$CODEX_HOME/AGENTS.md` (normalmente `~/.codex/AGENTS.md`), preservando qualquer conteúdo existente.

O instalador local não baixa nem executa código de terceiros. Confira primeiro `python3 scripts/install_local.py --dry-run` e então execute `python3 scripts/install_local.py`. Ele copia as duas skills para `$CODEX_HOME/skills`, acrescenta um bloco identificado ao `AGENTS.md` global e preserva o conteúdo anterior com backup quando necessário. Uma skill existente com conteúdo diferente causa interrupção para revisão, em vez de sobrescrita.

Depois de instaladas, estarão disponíveis no próximo turno. Se não aparecerem, reinicie o Codex e confira o seletor de skills. Para testar a invocação explicitamente:

- `Use $karpathy-guidelines para revisar este código.`
- `Use $karpathy-infra para investigar esta falha de serviço.`

Instalar somente as skills permite seleção automática pela tarefa; a base persistente garante que os quatro princípios também constem das instruções de trabalho técnico mesmo quando uma skill não for selecionada. Isso é orientação de comportamento, não garantia de execução perfeita.

## Novos projetos locais

Com a base global integrada, peça:

> Prepare o projeto [DEV] App XPTO.

ou:

> Prepare o projeto [INFRA] Ambiente XPTU.

A convenção desta instalação é preparar a pasta em `~/Documentos/Codex/Projetos/` quando você não indicar outro caminho. A preparação cria apenas a pasta e seu `AGENTS.md`; não cria uma aplicação, infraestrutura, repositório remoto ou item na interface do aplicativo. Para trabalhar nele, adicione ou abra essa pasta como projeto no Codex.

O nome serve para comunicar sua escolha ao agente durante a preparação. Renomear um projeto não reescreve suas instruções automaticamente.

## Projetos existentes, como o LBR

Peça: “Integre o perfil INFRA às instruções existentes deste projeto”.

Leia e preserve o `AGENTS.md` existente. Regras de autorização, segurança, rollback, documentação e fonte de verdade do projeto devem ser mantidas. Este pacote não modifica o LBR por si só.

## Projetos do ChatGPT

Abra o modelo correspondente, substitua `{{PROJECT_NAME}}` e cole seu conteúdo no campo de instruções do projeto:

- [Modelo DEV](.agents/skills/karpathy-guidelines/assets/project-instructions.md)
- [Modelo INFRA](.agents/skills/karpathy-infra/assets/project-instructions.md)

Esses modelos são autossuficientes e funcionam sem uma skill instalada. Adicione as regras particulares do ambiente. Configurar o Codex local não configura automaticamente sua conta no ChatGPT, outro computador ou ambientes remotos. Um link para este repositório não equivale à instalação.

## Instalação como plugin

O manifesto de compatibilidade `.codex-plugin/plugin.json` declara as duas skills em `./.agents/skills/`. O marketplace local em `.agents/plugins/marketplace.json` aponta para a raiz do pacote. Instalar como plugin disponibiliza as skills, mas a integração da base global e a configuração de projetos do ChatGPT continuam sendo etapas separadas.

Evite instalar também uma segunda cópia das mesmas skills como plugin se já estiverem instaladas como skills pessoais.

## Fontes e manutenção

- Origem das diretrizes: [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills).
- Adaptação inicial para Codex: [nguyenphutrong/andrej-karpathy-skills-codex](https://github.com/nguyenphutrong/andrej-karpathy-skills-codex).
- [Skills no Codex](https://learn.chatgpt.com/docs/build-skills).
- [Instruções persistentes](https://learn.chatgpt.com/docs/agent-configuration/agents-md).
- [Projetos no ChatGPT](https://learn.chatgpt.com/docs/projects).

Preserve atribuição e histórico. Valide cada skill com o `quick_validate.py` do `skill-creator`, confira o YAML de interface e verifique o comportamento em uso real. Uma validação sintática não comprova comportamento operacional.

Licença declarada pelo pacote de origem: MIT.
