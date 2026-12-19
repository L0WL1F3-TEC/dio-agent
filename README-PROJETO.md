# DIO Agent — Especialização em Análise de Vulnerabilidades

## 1. Sobre o projeto

Este projeto consiste na especialização do DIO Agent para atuar como um assistente educacional voltado à análise de vulnerabilidades em aplicações, sistemas e infraestruturas.

O objetivo é desenvolver um agente capaz de investigar cenários de segurança, identificar possíveis vulnerabilidades, avaliar riscos e orientar medidas de correção, considerando sempre a autorização, o contexto e os limites de atuação.

O trabalho foi desenvolvido como parte do desafio prático do bootcamp **Santander Cibersegurança do Zero à Prática**, da Digital Innovation One (DIO).

## 2. Objetivos

- Especializar o agente em fundamentos de segurança da informação.
- Desenvolver uma Skill dedicada à análise de vulnerabilidades.
- Incorporar conhecimentos sobre ameaças, riscos e boas práticas de segurança.
- Avaliar vulnerabilidades em um laboratório local.
- Demonstrar a identificação e correção de uma falha de SQL Injection.
- Validar o comportamento investigativo do agente antes de recomendar ações.

## 3. Estrutura do projeto

```text
dio-agent/
├── agent/
│   ├── knowledge/
│   │   └── security-basics.md
│   └── persona.md
├── lab-sqli/
│   └── app.py
├── skills/
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
├── Resultados do Projeto/
│   ├── 01-analise-sqli.png
│   ├── 01-analise-sqli.md
│   ├── 02-validacao-correcao.png
│   ├── 02-validacao-correcao.md
│   ├── 03-levantamento-contexto.png
│   └── 03-levantamento-contexto.md
├── AGENTS.md
├── README.md
└── README-PROJETO.md
```

## 4. Especialização do agente

### 4.1 Skill: vulnerability-analysis

Foi desenvolvida uma Skill específica para orientar o agente na análise de vulnerabilidades.

A Skill estabelece um fluxo de trabalho composto por:

1. Levantamento de contexto e autorização.
2. Identificação de vulnerabilidades.
3. Avaliação de impacto e probabilidade.
4. Classificação de severidade.
5. Recomendações de correção.
6. Validação das medidas aplicadas.

Também foram incorporadas referências técnicas utilizadas na área de segurança, como OWASP, MITRE ATT&CK, CWE, CVE e CVSS.

### 4.2 Base de conhecimento

Foi criado o arquivo `agent/knowledge/security-basics.md`, contendo fundamentos de segurança da informação, incluindo:

- Tríade CIA: confidencialidade, integridade e disponibilidade.
- Vulnerabilidades, ameaças e riscos.
- SQL Injection e Cross-Site Scripting.
- Controle de acesso.
- Configurações inseguras.
- Boas práticas de proteção.

### 4.3 Persona e integração

A persona do agente foi atualizada para incorporar uma postura investigativa, técnica e didática.

A Skill também foi registrada no `AGENTS.md`, permitindo que o harness compatível com esse padrão identifique quando utilizar a especialização desenvolvida.

## 5. Laboratório prático — SQL Injection

Foi desenvolvido um laboratório local utilizando Python e SQLite, com dados fictícios e sem necessidade de exposição à internet.

Arquivo principal: `lab-sqli/app.py`.

### 5.1 Identificação da vulnerabilidade

Inicialmente, a aplicação realizava consultas SQL por concatenação direta dos dados fornecidos pelo usuário.

Essa implementação permitia alterar a lógica da consulta e contornar o mecanismo de autenticação por meio de uma entrada maliciosa.

### 5.2 Demonstração

Foi utilizado um cenário controlado para demonstrar o comportamento da vulnerabilidade de SQL Injection.

O teste permitiu observar como uma entrada especialmente construída poderia modificar a consulta SQL e possibilitar um bypass de autenticação.

### 5.3 Correção aplicada

A consulta vulnerável foi substituída por uma consulta parametrizada, utilizando placeholders `?` e parâmetros separados da instrução SQL.

Essa alteração impede que os dados fornecidos pelo usuário sejam interpretados como parte da estrutura do comando SQL.

### 5.4 Validação

Após a correção, foram realizados os seguintes testes:

- **Entrada maliciosa:** o acesso indevido deixou de ocorrer.
- **Credenciais legítimas:** o login continuou funcionando.
- **Reanálise pelo DIO Agent:** identificação da correção aplicada e dos riscos residuais.

**Resultado:** a SQL Injection demonstrada no laboratório foi mitigada por meio da parametrização da consulta.

## 6. Avaliação dos riscos residuais

A correção da SQL Injection não significa que a aplicação esteja completamente segura.

Durante a reanálise, foram identificados outros pontos que merecem atenção:

- Senhas armazenadas em texto puro.
- Credenciais fictícias definidas diretamente no código.
- Ausência de limitação de tentativas de autenticação.
- Necessidade de tratamento adequado de exceções.

Esses pontos foram mantidos como oportunidades de melhoria e aprendizado.

A aplicação é exclusivamente didática e não deve ser utilizada em produção.

## 7. Testes de comportamento do agente

Além do laboratório prático, foram realizados testes para avaliar a capacidade investigativa do DIO Agent.

O agente recebeu um cenário hipotético envolvendo um servidor Ubuntu que poderia estar exposto à internet.

A orientação foi realizar o levantamento de contexto antes de recomendar qualquer comando, ferramenta ou procedimento.

O agente realizou perguntas relacionadas a:

- Autorização e escopo.
- Infraestrutura e hospedagem.
- Serviços expostos.
- Finalidade do servidor.
- Possíveis sinais de comprometimento.
- Backups e restrições operacionais.

O resultado demonstrou uma abordagem investigativa e responsável, priorizando o entendimento do ambiente antes de propor qualquer ação técnica.

## 8. Evidências e resultados

Os registros das atividades estão disponíveis na pasta `Resultados do Projeto`.

| Evidência | Descrição |
|---|---|
| 01 | Análise inicial da SQL Injection |
| 02 | Validação da correção e análise dos riscos residuais |
| 03 | Levantamento de contexto de um servidor Ubuntu |

Cada etapa possui uma captura de tela (`.png`) e um registro textual (`.md`), permitindo consultar tanto a interação com o agente quanto o conteúdo completo das análises.

## 9. Referências técnicas

- [OWASP Top 10:2025 — A05 Injection](https://top10.owasp.org/2025/pt-BR/A05_2025-Injection/)
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP Top 10:2025 — A07 Authentication Failures](https://top10.owasp.org/2025/pt-BR/A07_2025-Authentication_Failures/)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [Common Weakness Enumeration (CWE)](https://cwe.mitre.org/)
- [Common Vulnerabilities and Exposures (CVE)](https://www.cve.org/)
- [Common Vulnerability Scoring System (CVSS)](https://www.first.org/cvss/)

## 10. Considerações finais

O desenvolvimento deste projeto permitiu aplicar conceitos de segurança da informação na especialização de um agente de IA, integrando conhecimento técnico, análise de vulnerabilidades e experimentação prática.

O laboratório demonstrou como uma falha de SQL Injection pode comprometer um mecanismo de autenticação e como consultas parametrizadas ajudam a prevenir esse tipo de vulnerabilidade.

O projeto também reforça a importância de compreender o ambiente, validar a autorização e avaliar os riscos antes de iniciar qualquer procedimento de segurança.

**Projeto desenvolvido para fins educacionais no bootcamp Santander Cibersegurança do Zero à Prática — DIO.**