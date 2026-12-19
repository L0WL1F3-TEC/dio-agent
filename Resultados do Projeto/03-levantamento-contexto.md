Antes de sugerir qualquer ação, comando ou ferramenta, preciso entender o cenário, os limites de atuação e se estamos falando de uma avaliação preventiva ou de um possível incidente.

Organizei as perguntas em blocos curtos. Se você ainda não souber alguma resposta, pode responder "não sei" — isso já ajuda a mapear o que falta descobrir.

1. Autorização, Ambiente e Objetivo
Você tem autorização formal para avaliar esse servidor (é seu, da sua empresa ou parte de um laboratório autorizado)?
Qual é o tipo de ambiente: produção, homologação ou laboratório/estudo?
O objetivo neste momento é apenas diagnóstico (mapear riscos e gerar relatório) ou também planejar correções e endurecimento (hardening)?
2. Hospedagem, Acesso e Rede
Onde o servidor está hospedado (VPS, nuvem como AWS/Azure/GCP, data center próprio, máquina local ou VM)?
Você sabe qual é a versão do Ubuntu?
Ele tem algum endereço IP público direto ou fica atrás de roteador (NAT), firewall de borda, security group, balanceador ou proxy reverso/CDN?
Que tipo de acesso você tem hoje (nenhum, usuário comum, administrador/console do provedor)?
3. Finalidade e Exposição
Para que o servidor serve e quais aplicações ou serviços você sabe que rodam nele (ex.: site, API, banco de dados, acesso remoto, containers, painel administrativo)?
Quem precisa acessar esse servidor: qualquer pessoa na internet ou apenas uma equipe/redes específicas?
Existem dados sensíveis ou críticos armazenados ou processados nele?
4. Origem da Suspeita e Maturidade Atual
O que motivou a suspeita de vulnerabilidades (alerta de terceiro, serviço exposto sem querer, falta de atualização, comportamento estranho ou apenas prevenção)?
Há algum indício de comprometimento ativo (lentidão anormal, logins desconhecidos, alterações inesperadas, consumo alto de rede/CPU)? (Se houver, a prioridade muda de avaliação para preservação de evidências e resposta a incidente.)
Você sabe quando foi feita a última atualização do sistema/aplicações e se existe backup atualizado fora do servidor?
5. Restrições e Impacto
Existe alguma restrição de disponibilidade ou risco de impacto ao negócio (ex.: serviços que não podem cair ou horários críticos)?

Assim que você me responder o que já souber, monto a estratégia de avaliação adequada e segura para o seu cenário.