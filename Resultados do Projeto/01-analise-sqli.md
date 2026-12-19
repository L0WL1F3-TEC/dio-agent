Segue a análise de segurança de aplicação (AppSec) referente ao arquivo app.py. Nenhum arquivo foi alterado.

1. Identificação e Classificação da Vulnerabilidade
Vulnerabilidade principal: SQL Injection (SQLi) In-Band / Clássica, com exploração direta para contorno de autenticação (Authentication Bypass).
Localização no código:
Entrada não confiável: app.py#L29-L30 (usuario e senha).
Construção dinâmica vulnerável: app.py#L33-L36.
Execução da instrução adulterada: app.py#L41 (cursor.execute(consulta)).
Decisão de autenticação: app.py#L42-L45 (if resultado:).
Achados secundários observados no mesmo arquivo (relevantes para uma visão completa de AppSec):
Armazenamento de senha em texto puro na coluna senha (app.py#L10-L24).
Credenciais fixas (hardcoded) para criação do usuário inicial ('aluno' / 'senha123') — aceitável no contexto de laboratório, mas crítico se levado à produção.
Exposição da consulta SQL na saída padrão (app.py#L38-L39) e ausência de tratamento de exceções em cursor.execute(consulta).
Uso de SELECT * e validação baseada apenas no retorno de qualquer linha (fetchone()).
2. Explicação Técnica

A falha ocorre pela ausência de separação entre dados e instruções SQL. As entradas do usuário são interpoladas diretamente dentro de literais delimitados por aspas simples por meio de uma f-string:

python
consulta = (
    "SELECT * FROM usuarios "
    f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
)

Como o interpretador SQL do SQLite recebe uma única string já montada, caracteres com significado sintático na entrada (como ', -- ou operadores lógicos) encerram o contexto de dado e passam a ser executados como parte da consulta.

Exemplos de mecanismos de bypass

Fechamento de string + comentário de linha (ex.: aluno'--)

Query resultante:
sql
SELECT * FROM usuarios WHERE usuario = 'aluno'--' AND senha = ''
Em SQLite, -- comenta todo o restante da linha. A condição AND senha = ... é ignorada, permitindo autenticar como aluno sem conhecer a senha.

Tautologia lógica (ex.: ' OR '1'='1' --)

Query resultante:
sql
SELECT * FROM usuarios WHERE usuario = '' OR '1'='1' --' AND senha = ''
A condição '1'='1' torna a cláusula WHERE verdadeira para todas as linhas. Como cursor.fetchone() retorna o primeiro registro encontrado e o código verifica apenas if resultado:, o login é aprovado.
(Observação técnica de precedência: em SQL, AND tem precedência sobre OR; por isso, combinar a tautologia com -- garante o bypass mesmo quando a senha informada é inválida.)
Particularidade do driver sqlite3 do Python

No código atual, cursor.execute() aceita apenas uma instrução SQL por chamada (diferente de executescript()). Isso impede stacked queries diretas (como ; DROP TABLE usuarios;), mas não mitiga bypass de autenticação, consultas booleanas/blind ou injeção via UNION SELECT (caso o resultado passasse a ser exibido).

3. Impactos Potenciais (Tríade CIA)
Dimensão	Impacto no lab local	Impacto em aplicação real equivalente
Confidencialidade	Médio — contorna a autenticação e permite validar existência de registros no banco local.	Alto / Crítico — acesso não autorizado a contas sem credenciais e potencial enumeração/exfiltração de dados de usuarios e de outras tabelas via SQLi blind ou UNION. Somado a senhas em texto puro, compromete credenciais imediatamente.
Integridade	Baixo — cursor.execute() limita a consulta a um único SELECT, sem escrita direta no banco.	Alto — embora não execute UPDATE/DELETE diretamente nesse SELECT, o bypass de autenticação viola a integridade do controle de acesso, permitindo que o atacante aja em nome de outro usuário (ex.: primeira linha retornada por fetchone(), frequentemente uma conta privilegiada).
Disponibilidade	Baixo — uma aspa simples isolada causa sqlite3.OperationalError não tratado e encerra o script.	Médio — payloads malformados podem gerar erros 500 recorrentes; consultas custosas ou privilégios excessivos em outros fluxos/drivers podem degradar o banco ou causar perda de dados.
4. Avaliação de Probabilidade, Impacto e Severidade

É boa prática separar o risco contextual do laboratório do risco real do padrão de código caso fosse implantado em produção:

No contexto atual (script CLI local, dados fictícios, sem rede):

Probabilidade: Alta (exploração trivial, sem pré-requisitos técnicos complexos).
Impacto: Baixo (ambiente isolado, apenas dado fictício).
Severidade contextual: Baixa a Média (controlado pelo escopo de laboratório).

Em cenário real equivalente (endpoint de login web/API exposto):

Probabilidade: Alta (sem necessidade de autenticação prévia, facilmente automatizável por scanners e ferramentas).
Impacto: Alto / Crítico (bypass total de autenticação, potencial acesso a contas privilegiadas e vazamento de dados).
Severidade do achado de código: Crítica (deve bloquear promoção para produção).
5. Referências Aplicáveis
OWASP Top 10:2025:
A05:2025 – Injection (referência principal; na edição anterior era A03:2021 – Injection).
A07:2025 – Authentication Failures (secundária/correlacionada ao contorno de autenticação e uso de senhas sem proteção adequada).
CWE:
CWE-89 – Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') (primária).
CWE-287 – Improper Authentication (impacto direto de bypass).
CWE-256 – Plaintext Storage of a Password (achado secundário na tabela usuarios).
CWE-798 – Use of Hard-coded Credentials (achado secundário — credencial de seed no código).
CWE-209 – Generation of Error Message Containing Sensitive Information (achado secundário — impressão da query e exceções sem tratamento).
MITRE ATT&CK:
T1190 – Exploit Public-Facing Application: aplicável condicionalmente apenas se este padrão vulnerável estiver exposto em uma aplicação web/API acessível pela rede. (Não se aplica diretamente ao script enquanto ele roda apenas localmente em CLI.)
T1078 – Valid Accounts: aplicável em cenário pós-exploração, caso credenciais em texto puro fossem exfiltradas e reutilizadas.
6. Recomendações de Correção e Validação
Recomendações de Correção (em ordem de prioridade)

Parametrização obrigatória da consulta (correção raiz da SQLi): Substituir a f-string por placeholders (? no sqlite3), passando os valores em uma tupla separada. Assim, o driver trata as entradas estritamente como dados literais, nunca como SQL executável:

python
consulta = "SELECT id, usuario FROM usuarios WHERE usuario = ? AND senha = ?"
cursor.execute(consulta, (usuario, senha))

(Apenas referência ilustrativa — o arquivo original permanece inalterado.)

Hashing seguro de senhas (correção dos achados secundários de autenticação): Não armazenar nem comparar senhas em texto puro. Em aplicações reais, armazene um hash adaptativo com salt (como Argon2, bcrypt ou scrypt), consulte apenas por usuario e valide a senha com a função de verificação da biblioteca no código da aplicação.

Redução de superfície e higiene de erros:

Remover print(consulta) em ambientes reais (evita vazar estrutura de tabelas e colunas).
Evitar SELECT *; retornar apenas as colunas estritamente necessárias.
Tratar exceções do banco com try/except sqlite3.Error, retornando mensagem genérica ao usuário e registrando detalhes apenas em logs protegidos (sem gravar a senha).

Defesa em profundidade:

Aplicar validação de entrada por allowlist (ex.: formato e comprimento máximo de usuario) como camada complementar — nunca como substituta da parametrização.
Em SGBDs cliente/servidor (PostgreSQL, MySQL etc.), usar usuário de banco com menor privilégio necessário (sem permissão de DROP, ALTER ou leitura de outros schemas).
Externalizar credenciais de seed/admin para variáveis de ambiente ou gerenciador de segredos.
Como Validar a Mitigação
Testes funcionais positivos:
Confirmar que credenciais válidas (aluno / senha123) continuam autenticando normalmente.
Confirmar que usuário válido com senha errada e usuário inexistente são rejeitados.
Testes negativos de regressão (payloads SQLi):
Testar no campo Usuário entradas como aluno'--, ' OR '1'='1' --, ' OR 1=1 -- e uma aspa simples isolada '.
Resultado esperado: todas retornam "Usuário ou senha incorretos.", sem bypass e sem exceção sqlite3.OperationalError.
Inspeção de saída e erros:
Validar que a consulta SQL montada e eventuais stack traces não são expostos ao usuário final.
Revisão estática (SAST) e code review:
Executar analisadores estáticos em Python (como Semgrep ou Bandit) para detectar interpolações/concatenações inseguras em comandos execute().
Confirmar manualmente que todas as consultas SQL do projeto usam parâmetros (?) e não f-strings, .format() ou operador +.

Se quiser, no próximo passo posso aplicar a correção parametrizada em app.py ou te ajudar a executar os testes de validação para registrar o antes e depois no seu relatório/portfólio.