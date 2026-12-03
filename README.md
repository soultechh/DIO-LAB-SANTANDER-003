# GuardAI — Especialização do DIO Agent para Cibersegurança e AppSec

Projeto desenvolvido para o desafio da **DIO**, evoluindo o repositório base [`dio-agent`](https://github.com/digitalinnovationone/dio-agent) para atuar como o **GuardAI**: um agente especialista em cibersegurança defensiva, AppSec e análise estruturada de vulnerabilidades.

> **Aviso Ético:** Todos os códigos, testes e cenários deste repositório foram executados exclusivamente em ambiente local e isolado de laboratório (VirtualBox + Kali Linux), sem uso de dados ou servidores reais.

---

## 1. Especialização Criada e Por Quê

Chats genéricos costumam entregar comandos ou respostas prontas sem entender o ambiente. A especialização **GuardAI** ensina o agente a agir como um profissional de cibersegurança:
* **Coleta o contexto antes de agir** (escopo de laboratório, exposição à internet, prevenção vs. resposta a incidente);
* **Avalia o risco em formato padronizado** (Impacto × Probabilidade = Severidade, ligado à Tríade CID);
* **Mapeia frameworks reais** (OWASP Top 10 e MITRE ATT&CK);
* **Orienta correções seguras** e validação posterior.

---

## 2. Arquivos Criados e Alterados

* **`skills/vulnerability-analysis/SKILL.md`** *(criado)* — Skill defensiva em 5 etapas com `name` e `description`, exigindo perguntas de contexto antes de propor comandos e padronizando a matriz de risco.
* **`skills/vulnerability-analysis/README.md`** *(criado)* — Documentação para humanos explicando o funcionamento e exemplos de uso da skill.
* **`agent/knowledge/security-basics.md`** *(criado)* — Base de conhecimento com vulnerabilidade, ameaça, risco, Tríade CID, consultas parametrizadas, menor privilégio e LGPD (Art. 46 e 48).
* **`agent/persona.md`** *(alterado)* — Inclusão da postura defensiva e didática do GuardAI.
* **`AGENTS.md`** *(alterado)* — Registro da base `security-basics.md` e da skill `Análise de vulnerabilidades` na tabela de skills.
* **`app.py`** *(criado e corrigido)* — Exemplo de laboratório em Python + SQLite utilizado para demonstrar a detecção e mitigação de SQL Injection com consulta parametrizada.

---

## 3. Como Rodar o Agente no Harness (Hermes)

1. Clone o repositório e abra o terminal **dentro da pasta do projeto** (para que o harness leia automaticamente o `AGENTS.md` e a skill):
   ```bash
   git clone https://github.com/soultechh/DIO-LAB-SANTANDER-003.git (https://github.com/soultechh/DIO-LAB-SANTANDER-003.git)
   cd DIO-LAB-SANTANDER-003

---

## 4. Evidências dos Testes em Laboratório

### 4.1. Carregamento da Skill e Coleta de Contexto
O agente leu automaticamente `persona.md`, `security-basics.md`, `SKILL.md` e `app.py`, e perguntou o contexto de exposição antes de sugerir qualquer alteração:

<img src="docs/images/01-guardai-contexto.png" alt="GuardAI lendo arquivos e perguntando contexto" />

### 4.2. Análise AppSec e Correção de SQL Injection
O GuardAI identificou **SQL Injection** (`OWASP A03:2021` / `MITRE ATT&CK T1190`), avaliou a Tríade CID, apontou a senha em texto puro como risco adicional e reescreveu a função `login_vulneravel` para `login_seguro` com consulta parametrizada (`?`):

<img src="docs/images/02-guardai-analise-app.png" alt="Análise e correção do código pelo GuardAI" />

### 4.3. Melhoria Aplicada — Cenário de Infraestrutura (Ubuntu)
Ao receber um cenário de servidor Ubuntu de laboratório exposto na internet, o agente aplicou o protocolo defensivo e perguntou primeiro se o caso era prevenção ou resposta a incidente antes de sugerir comandos:

<img src="docs/images/03-guardai-ubuntu.png" alt="GuardAI avaliando contexto em servidor Ubuntu" />