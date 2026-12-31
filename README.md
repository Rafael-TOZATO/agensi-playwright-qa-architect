<div align="center">

# Playwright QA Architect | Automação E2E e OpenAPI

<img src="./banner-skill-github.gif" alt="Playwright QA Architect — Banner Animado" width="100%" />

[![Playwright](https://img.shields.io/badge/Playwright-TypeScript-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)](https://playwright.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Node.js](https://img.shields.io/badge/Node.js-Local--First-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-3.x-6BA539?style=for-the-badge&logo=openapiinitiative&logoColor=white)](https://swagger.io/specification/)
[![Agensi Skill](https://img.shields.io/badge/Agensi-v1.2.0-7C3AED?style=for-the-badge)](https://www.agensi.io/skills/playwright-qa-architect-automa-o-e2e-e-openapi)
[![Quality Gates](https://img.shields.io/badge/Quality%20Gates-Blocking-DC2626?style=for-the-badge)](#quality-gates-bloqueantes)
[![Security](https://img.shields.io/badge/Security-Secret%20Guards-0EA5E9?style=for-the-badge)](#guardrails-de-segurança)

**Skill para agentes de IA focada em matrizes de teste, automação resiliente em Playwright TypeScript, validação de contratos OpenAPI, segurança e acessibilidade.**

</div>

## Início rápido

O Playwright QA Architect é uma skill reutilizável com instruções e templates; não é uma aplicação independente nem um executável. Use a skill no agente de IA e execute os testes no projeto-alvo, após adaptar os exemplos aos contratos, rotas e seletores reais.

**Pré-requisitos:** Node.js e npm instalados. Para criar um projeto Playwright novo, execute no diretório do projeto:

```bash
npm init playwright@latest
npx playwright test
npx playwright show-report
```

1. No assistente de instalação, selecione **TypeScript** e instale os navegadores quando solicitado.
2. Adapte os testes gerados e os modelos deste pacote ao sistema real; configure URLs e credenciais de teste por variáveis de ambiente.
3. Execute os testes. O comando `npx playwright test` apresenta o resultado no terminal; `npx playwright show-report` abre o relatório HTML gerado.

**Projeto Playwright existente:** instale a dependência e os navegadores, se ainda não estiverem configurados:

```bash
npm install --save-dev @playwright/test
npx playwright install
npx playwright test
```

**Acessibilidade automatizada opcional:**

```bash
npm install --save-dev @axe-core/playwright
```

Os arquivos em `templates/` são exemplos de referência e exigem adaptação. Os testes de UI e API podem permanecer ignorados ou falhar até que as variáveis, endpoints, schemas, autenticação e expectativas do projeto-alvo sejam configurados. Não interprete cenários ignorados como aprovados.

## Visão geral

O Playwright QA Architect orienta a análise do projeto existente, a criação de matrizes de teste rastreáveis, a implementação de testes UI/API, a validação de contratos OpenAPI, verificações de segurança e uma baseline de acessibilidade. Os exemplos são modelos adaptáveis, não testes prontos para qualquer aplicação.

## Estrutura do repositório

| Caminho | Finalidade |
|---|---|
| `SKILL.md` | Instruções do agente, fluxo de trabalho e regras de segurança |
| `templates/test-matrix.md` | Matriz inicial de cobertura e rastreabilidade |
| `templates/api.spec.ts` | Exemplo de verificação de API e autorização |
| `templates/ui-flow.spec.ts` | Exemplo E2E com localizadores semânticos |
| `templates/security.spec.ts` | Baseline de regressão de segurança |
| `templates/accessibility.spec.ts` | Análise automatizada com axe-core |
| `templates/security-checklist.md` | Checklist de segurança baseada em risco |
| `templates/accessibility-checklist.md` | Checklist complementar de acessibilidade |
| `templates/examples/sample-openapi.json` | Contrato OpenAPI ilustrativo |
| `scripts/validate-skill-package.py` | Validação estrutural e de conteúdo do pacote |
| `scripts/test-skill-package.py` | Testes de regressão offline do pacote |
| `scripts/package-agensi-skill.py` | Geração e integridade do ZIP para a Agensi |
| `banner-skill-github.gif` | Banner animado preservado no repositório |

## Uso

1. Instale Playwright no projeto comprador conforme a stack existente.
2. Adapte URLs, rotas, schemas, autenticação, fixtures e seletores aos contratos reais.
3. Execute a matriz e os testes no ambiente de teste, nunca em produção com ações destrutivas.
4. Registre resultados PASS, FAIL e NOT RUN com evidências.
5. Revise manualmente os resultados de segurança e acessibilidade e sanitize os artefatos antes de compartilhá-los.

Comando típico, após configurar o projeto:

```bash
npx playwright test
```

## Guardrails de segurança

- Não inserir senhas, tokens, chaves ou dados pessoais reais em código e relatórios.
- Utilizar variáveis de ambiente e fixtures sintéticas.
- Isolar operações destrutivas, cobranças e exclusões em mocks ou ambientes de teste.
- Não expor headers de autorização, cookies ou corpos sensíveis nos logs.
- Não classificar checklist ou análise estática como pentest ou certificação.

## Quality gates bloqueantes

- Validar schema, tipos, campos obrigatórios e respostas conforme OpenAPI real.
- Verificar autorização sem credenciais e com credenciais de teste quando aplicável.
- Falhar quando elementos obrigatórios da UI não forem encontrados.
- Rastrear cada teste até a matriz de cobertura.
- Separar PASS, FAIL e NOT RUN com evidências.
- Validar estrutura, higiene de segredos e integridade do pacote distribuído.

## Homologação técnica e certificações

O escopo, os critérios e as evidências exigidas para homologação do pacote estão documentados em [Registro de homologação técnica](docs/HOMOLOGACAO-E-ESCOPO-DE-VALIDACAO.md). A aprovação da CI comprova somente os controles automatizados do pacote na versão e no commit avaliados. Não equivale a certificação independente, ISO, certificação oficial Playwright, pentest ou conformidade WCAG. A validação de aplicações-alvo exige execução específica e evidências próprias.

## Escopo e limitações

Esta publicação distribui uma skill e modelos reutilizáveis; não inclui aplicação hospedada, credenciais, APIs pagas ou ambiente de teste do comprador. Os templates precisam ser adaptados ao sistema-alvo. A análise automatizada de acessibilidade não substitui avaliação manual e o checklist de segurança não equivale a pentest ou certificação. A aprovação final depende da execução em ambiente autorizado e da revisão da Agensi.

## Contatos e perfis

<div align="center">

[![Agensi Skill](https://img.shields.io/badge/Agensi-Publicação%20da%20Skill-7C3AED?style=for-the-badge)](https://www.agensi.io/skills/playwright-qa-architect-automa-o-e2e-e-openapi)
[![Agensi Creator](https://img.shields.io/badge/Agensi-Criador-5B21B6?style=for-the-badge)](https://www.agensi.io/creators/rafael-ornelas-tozato)
[![GitHub](https://img.shields.io/badge/GitHub-Rafael--TOZATO-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Rafael-TOZATO)

</div>
