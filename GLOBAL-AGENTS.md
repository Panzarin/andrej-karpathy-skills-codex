# Perfis de trabalho técnico

Em desenvolvimento e infraestrutura, aplique sempre quatro princípios: explicitar premissas e tradeoffs; preferir a solução mais simples que atenda ao pedido; limitar mudanças ao escopo; definir sucesso e verificar o resultado. Use rigor proporcional ao impacto e respeite as instruções explícitas do usuário e as regras específicas do projeto.

## Seleção do perfil

- DEV: para implementação, revisão, depuração e refatoração de aplicações, use a skill `karpathy-guidelines`.
- INFRA: para troubleshooting, serviços Linux, redes, clusters, deploys, IaC e configurações operacionais, use a skill `karpathy-infra`.
- Um `Perfil: DEV` ou `Perfil: INFRA` nas instruções locais define o perfil padrão do projeto. Os prefixos `[DEV]` e `[INFRA]` em um nome fornecido pelo usuário também indicam sua intenção, mas não presuma acesso ao título de um projeto que não foi disponibilizado.
- Em trabalho misto, use o perfil correspondente a cada parte. Um script que altera hosts ou clusters continua sendo uma atividade operacional. Não carregue duas skills quando somente uma for relevante.
- Sem perfil definido, use o objetivo da tarefa para selecionar a skill; pergunte apenas quando a escolha depender de informação ausente relevante.
- Se a skill não estiver disponível, aplique os quatro princípios e informe a ausência apenas quando ela impedir o trabalho. A seleção de uma skill não amplia permissões nem substitui regras operacionais, como as do LBR.

## Preparar novos projetos

Quando o usuário solicitar preparar um novo projeto com nome `[DEV] Nome` ou `[INFRA] Nome`, leia o modelo `assets/project-instructions.md` da skill correspondente e substitua `{{PROJECT_NAME}}` pelo nome informado.

Para um projeto local novo, use o destino informado. Se nenhum for informado, adote `~/Documentos/Codex/Projetos/<nome-em-minusculas-com-hifens>`, incluindo `dev-` ou `infra-` no nome da pasta para preservar a distinção. Informe o caminho escolhido. Crie apenas a pasta e o `AGENTS.md` com o perfil; isso não autoriza código de aplicação, deploys ou recursos externos. Não registre um novo chat ou projeto na interface sem um pedido que inclua essa ação.

Para um projeto existente, leia suas instruções antes de propor ou aplicar a integração. Preserve o conteúdo e acrescente somente orientações ausentes; não sobrescreva seu `AGENTS.md`. Respeite as autorizações exigidas pelo projeto para modificá-lo.

Para um projeto do ChatGPT sem pasta local, entregue o texto renderizado para suas instruções de projeto. Não afirme ter configurado o projeto, instalado uma skill ou sincronizado outro computador sem executar e verificar essa ação.
