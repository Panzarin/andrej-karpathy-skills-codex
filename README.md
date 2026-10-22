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

## Passo a passo: onde pedir um novo projeto

1. No computador onde este pacote está instalado, abra um chat do Codex. Pode ser um chat sem projeto, como o usado para preparar este pacote.
2. Peça: “Prepare o projeto [DEV] App XPTO” ou “Prepare o projeto [INFRA] Ambiente XPTU”.
3. Se quiser outro local, inclua o caminho: “Prepare o projeto [INFRA] Ambiente XPTU na pasta /caminho/do/projeto”.
4. Confira o caminho informado pelo agente e o arquivo AGENTS.md gerado.
5. Adicione ou abra essa pasta como projeto no aplicativo e inicie o trabalho dentro dela. A preparação da pasta não registra automaticamente um projeto na interface.
6. Para um projeto existente, abra um chat desse projeto e peça a integração do perfil às instruções existentes. No LBR, preserve suas regras de autorização, rollback e segurança.

A solicitação pode ser feita em qualquer chat local com acesso à pasta de destino e às skills instaladas. O ambiente ainda pode exigir aprovação para escrever fora do workspace. Em outro computador sem instalação, o nome do perfil sozinho não disponibiliza seu conteúdo.

## Passo a passo: instalar em outro computador com Codex

Pré-requisitos: Codex instalado, Git e Python 3 disponíveis, e autenticação do GitHub com acesso a este repositório privado. Use um terminal local. Os comandos abaixo funcionam com um clone autenticado por HTTPS; conclua a autenticação do GitHub pelo fluxo normal do seu computador, sem colar tokens no chat.

1. Clone o pacote em uma pasta de sua escolha:

```sh
git clone https://github.com/Panzarin/andrej-karpathy-skills-codex.git
cd andrej-karpathy-skills-codex
```

2. Confira o que será instalado:

```sh
python3 scripts/install_local.py --dry-run
```

3. Instale as duas skills e a base global:

```sh
python3 scripts/install_local.py
```

No Windows, se o comando disponível for o launcher do Python, use `py -3` no lugar de `python3`. O instalador utiliza CODEX_HOME quando definido; caso contrário, usa a pasta .codex do usuário. Não depende de bibliotecas Python adicionais.

4. Inicie um novo turno no Codex. Se as skills não aparecerem, reinicie o aplicativo.
5. Confirme no seletor de skills que estão disponíveis Karpathy DEV e Karpathy INFRA. Teste pedindo “Use $karpathy-guidelines para revisar este código” ou “Use $karpathy-infra para organizar o diagnóstico deste serviço”.
6. Confira a pasta padrão indicada nas instruções globais. A convenção `~/Documentos/Codex/Projetos/` foi escolhida para o computador original. Em outro sistema, informe o destino no pedido ou ajuste essa convenção às suas pastas.

Como alternativa ao terminal, baixe o ZIP do repositório privado pelo GitHub autenticado, extraia-o, abra a pasta no Codex e peça: “Leia o README, revise o instalador e instale os perfis DEV e INFRA neste computador, preservando minhas instruções existentes”. O agente poderá solicitar a aprovação exigida pelo ambiente.

O instalador não copia credenciais, permissões, arquivos dos projetos nem configurações específicas do LBR. As skills e as instruções globais são locais a cada instalação; entrar com a mesma conta não substitui esta instalação.

## Passo a passo: usar no ChatGPT sem Codex local

1. Crie ou abra um projeto do ChatGPT.
2. Escolha um dos modelos vinculados na seção “Projetos do ChatGPT”.
3. Substitua {{PROJECT_NAME}} pelo nome do projeto.
4. Cole o texto nas instruções do projeto e acrescente as particularidades daquele ambiente.
5. Inicie um chat dentro desse projeto.

Esse fluxo aplica as instruções ao contexto do projeto do ChatGPT; não instala skills locais nem concede acesso ao computador. Para outro agente GPT que não seja Codex, use os modelos como instruções no mecanismo suportado por esse agente. A compatibilidade com AGENTS.md e skills precisa ser conferida no produto utilizado.

## Atualizações e conflitos

Para obter uma nova versão do pacote, rode `git pull --ff-only` na pasta do clone e revise as mudanças antes de instalar. O instalador atual é conservador: repetir a mesma versão não duplica as instruções, mas uma skill ou bloco global com conteúdo diferente interrompe a instalação. Nesse caso, peça ao agente uma atualização com comparação, preservação das personalizações e backup; não exclua suas instruções para contornar o conflito.

Uma validação da instalação confirma presença e conteúdo dos arquivos. Avalie o comportamento nas primeiras tarefas reais; os perfis orientam o agente e não garantem ausência de erros.
