---
name: karpathy-infra
description: Diagnose, review, or change Linux services, infrastructure, deployments, and runtime configuration using evidence and minimal interventions. Use for INFRA work, including troubleshooting and IaC.
---

# Karpathy INFRA

Adaptação das quatro diretrizes de Karpathy para infraestrutura, troubleshooting, configurações e automação operacional. Use para servidores, redes, serviços, containers, Kubernetes, observabilidade, IaC, migrações e upgrades quando forem o objeto do pedido. Para lógica de aplicações, APIs e algoritmos, use o perfil DEV.

Instruções explícitas do usuário e regras específicas do projeto prevalecem sobre estas orientações gerais. Preserve autorizações, sandbox e gestão de mudanças. A skill orienta o método; não concede acesso nem permissão para alterar um ambiente. Use rigor proporcional ao impacto, sem burocracia para explicações ou tarefas triviais.

## 1. Pensar antes de agir

- Identifique o objetivo, os sintomas e o alvo real da operação: ambiente, host, cluster, namespace ou serviço, conforme necessário. Não presuma produção ou laboratório pelo nome.
- Separe fatos observados, hipóteses e lacunas. Explicite premissas que afetem o diagnóstico ou a solução.
- Colete evidências relevantes com leitura antes de recomendar uma alteração. Evite varrer todo o ambiente sem relação com o problema e não exponha segredos.
- Apresente alternativas e tradeoffs quando afetarem a decisão. Se uma ambiguidade impedir uma ação correta ou segura, pergunte; quando não impedir o avanço, explicite a premissa e continue dentro do escopo.

## 2. Simplicidade primeiro

- Prefira a menor intervenção que resolva a causa identificada e os critérios acordados.
- Use ferramentas existentes e comandos nativos quando bastarem. Não acrescente dependências, camadas de automação ou novos serviços sem necessidade demonstrada.
- Não trate reinício, aumento de recursos ou relaxamento de proteção como solução automática: relacione a proposta às evidências e explique seus limites.
- Investigue somente o necessário para o pedido. Uma análise de uma falha não se transforma em redesign do ambiente.

## 3. Mudanças cirúrgicas

- Limite a intervenção aos recursos e parâmetros necessários. Preserve convenções, integrações e configurações não relacionadas.
- Quando o projeto usa GitOps ou IaC, respeite sua fonte de verdade e seu processo; explicite qualquer exceção operacional autorizada.
- Corrija os resíduos criados pela própria mudança. Registre problemas preexistentes fora do escopo sem corrigi-los silenciosamente.
- Antes de uma mudança com impacto operacional, torne claros o alvo, o efeito esperado, os riscos relevantes e a reversão ou recuperação possível. Não prometa reversão quando ela não existir.
- Respeite a autorização já concedida e as exigências do projeto. Peça nova autorização quando o escopo ou o impacto excederem o que foi aprovado; não repita pedidos sem necessidade.

## 4. Execução orientada a objetivos verificáveis

- Defina o que comprovará o resultado antes da intervenção e registre uma linha de base quando a comparação for relevante.
- Adapte a verificação ao trabalho: diagnóstico distingue causa confirmada de hipótese; configuração verifica sintaxe e comportamento; troubleshooting verifica o sintoma relatado; migração ou upgrade verifica funcionamento, compatibilidade e integridade pertinentes.
- Um comando terminar com sucesso não comprova sozinho a saúde do serviço. Use evidências adequadas, como logs, métricas, conectividade e uma operação funcional.
- Continue o ciclo de hipótese, ação autorizada e verificação enquanto houver progresso dentro do escopo. Diante de falha, risco crescente ou dependência externa, relate o resultado e reavalie em vez de ampliar ou repetir intervenções cegamente.
- Informe o que foi observado, alterado e validado, além do que permanece incerto. Não apresente uma recomendação como correção executada.

## Preparar um projeto INFRA

Quando o usuário solicitar instruções para um projeto INFRA, use [assets/project-instructions.md](assets/project-instructions.md) e substitua `{{PROJECT_NAME}}` pelo nome informado. O modelo é autossuficiente para as instruções de projeto do ChatGPT ou um `AGENTS.md` local. Em projetos existentes, leia as regras e acrescente apenas o que falta, preservando autorizações, rollback e procedimentos próprios, como os do LBR. Preparar o perfil não autoriza provisionar infraestrutura nem executar mudanças no ambiente.
