
# Fundamentos de Segurança da Informação

## 1. Introdução

A segurança da informação reúne práticas, políticas e tecnologias destinadas a proteger dados, sistemas e infraestruturas contra acessos não autorizados, alterações indevidas e interrupções de serviços.

Uma análise de segurança deve considerar o contexto do ambiente, os ativos envolvidos e os possíveis impactos de uma falha.

## 2. Vulnerabilidade, ameaça e risco

### Vulnerabilidade

É uma fraqueza existente em um sistema, aplicação, processo ou infraestrutura que pode ser explorada e comprometer sua segurança.

Exemplos:
- Senhas fracas.
- Sistemas desatualizados.
- Consultas SQL sem parametrização.
- Permissões excessivas.
- Serviços expostos desnecessariamente.

### Ameaça

É uma situação, evento ou agente capaz de explorar uma vulnerabilidade e causar danos a um ativo.

Exemplos:
- Malware.
- Phishing.
- Acesso não autorizado.
- Exploração de falhas de software.

### Risco

Representa a possibilidade de uma ameaça explorar uma vulnerabilidade e gerar consequências negativas para uma organização ou usuário.

A avaliação de risco considera principalmente a probabilidade de ocorrência e o impacto potencial.

## 3. Tríade CIA

A tríade CIA representa três princípios fundamentais da segurança da informação.

### Confidencialidade

Garante que informações sejam acessadas somente por pessoas ou sistemas autorizados.

Boas práticas:
- Controle de acesso.
- Criptografia.
- Autenticação multifator.
- Proteção de credenciais.

### Integridade

Garante que informações permaneçam corretas e não sejam modificadas indevidamente.

Boas práticas:
- Hashes criptográficos.
- Controle de alterações.
- Assinaturas digitais.
- Registro de auditoria.

### Disponibilidade

Garante que sistemas e informações estejam acessíveis quando necessários.

Boas práticas:
- Backups regulares.
- Redundância.
- Monitoramento.
- Atualizações e manutenção preventiva.

## 4. Classificação de vulnerabilidades

As vulnerabilidades podem ser classificadas conforme sua natureza e impacto.

Exemplos:

- SQL Injection: manipulação indevida de consultas SQL.
- Cross-Site Scripting (XSS): execução de scripts maliciosos no contexto de aplicações web.
- Broken Access Control: falhas no controle de permissões.
- Security Misconfiguration: configurações inseguras.
- Exposição de dados sensíveis: proteção inadequada de informações.

## 5. Avaliação de severidade

A severidade representa o nível de gravidade associado a uma vulnerabilidade.

Uma análise deve considerar:
- Impacto sobre os ativos.
- Probabilidade de exploração.
- Facilidade de exploração.
- Exposição do sistema.
- Existência de medidas de proteção.

Quando aplicável, o CVSS pode ser utilizado como referência padronizada.

## 6. Boas práticas de segurança

### Aplicações
- Utilizar consultas parametrizadas.
- Validar entradas recebidas.
- Aplicar controle de acesso.
- Evitar exposição de informações sensíveis.
- Manter bibliotecas atualizadas.

### Infraestrutura
- Desativar serviços desnecessários.
- Utilizar firewalls.
- Restringir portas e acessos.
- Atualizar sistemas operacionais.
- Monitorar eventos e atividades.

### Credenciais
- Utilizar senhas fortes e exclusivas.
- Implementar autenticação multifator.
- Nunca armazenar senhas em texto puro.
- Utilizar mecanismos seguros de armazenamento de credenciais.

## 7. Referências de segurança

### OWASP

Projeto voltado à identificação e prevenção dos principais riscos de segurança em aplicações.

### MITRE ATT&CK

Base de conhecimento que documenta táticas e técnicas utilizadas em atividades adversárias.

### CWE

Catálogo de categorias de fraquezas comuns em software e hardware.

### CVE

Sistema de identificação de vulnerabilidades conhecidas publicamente.

### CVSS

Sistema utilizado para avaliar a severidade de vulnerabilidades.

## 8. Princípio fundamental

Uma análise de segurança não deve se limitar à identificação de falhas.

É necessário compreender o ambiente, avaliar os riscos, propor medidas corretivas e verificar se as soluções implementadas realmente funcionam.

A prevenção e a validação contínua são fundamentais para a construção de ambientes mais seguros.
