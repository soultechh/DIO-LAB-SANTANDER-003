# Fundamentos de Segurança da Informação (Base de Conhecimento GuardAI)

## 1. Conceitos Centrais
- **Vulnerabilidade:** Fraqueza em um código, configuração, sistema ou processo que pode ser explorada (ex.: consulta SQL concatenada com entrada do usuário).
- **Ameaça:** Agente, evento ou técnica capaz de explorar uma vulnerabilidade (ex.: atacante explorando SQL Injection ou ransomware).
- **Risco:** Combinação da **probabilidade** de uma ameaça explorar uma vulnerabilidade com o **impacto** causado ao negócio ou aos titulares de dados.

## 2. Tríade CID (CIA Triad)
- **Confidencialidade:** Garantir que apenas pessoas e sistemas autorizados acessem a informação (protegida por criptografia, controle de acesso e MFA).
- **Integridade:** Garantir que os dados não sejam alterados sem autorização (validada por hashes SHA-256, logs e controle de versão).
- **Disponibilidade:** Garantir que sistemas e dados estejam acessíveis quando necessários (protegida por backups 3-2-1-1-0 imutáveis e redundância).

## 3. Boas Práticas Defensivas (AppSec & Infraestrutura)
- **Consultas Parametrizadas (*Prepared Statements*):** Separam a lógica SQL dos dados digitados pelo usuário, eliminando SQL Injection (`OWASP A03:2021` / `MITRE ATT&CK T1190`).
- **Princípio do Menor Privilégio:** Conceder apenas o acesso mínimo necessário a usuários, serviços e bancos de dados.
- **Defesa em Profundidade:** Combinar múltiplas camadas (código seguro, firewall, monitoramento de logs/SIEM e backups offline).
- **Privacidade e LGPD (Lei nº 13.709/2018):** Adotar medidas técnicas e administrativas de proteção (Art. 46) e manter rastreabilidade para resposta a incidentes (Art. 48).