<div align="center">

# Playwright QA Architect | Automação E2E e OpenAPI

<img src="./banner-skill-github.gif" alt="Playwright QA Architect — Banner Animado" width="100%" />

[![Playwright](https://img.shields.io/badge/Playwright-TypeScript-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)](https://playwright.dev/)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.x-3178C6?style=for-the-badge&logo=typescript&logoColor=white)](https://www.typescriptlang.org/)
[![Node.js](https://img.shields.io/badge/Node.js-Local--First-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)](https://nodejs.org/)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-3.0.3-6BA539?style=for-the-badge&logo=openapiinitiative&logoColor=white)](https://swagger.io/specification/)
[![Agensi Skill](https://img.shields.io/badge/Agensi-v1.0.0-7C3AED?style=for-the-badge)](https://www.agensi.io/skills/playwright-qa-architect-automa-o-e2e-e-openapi)
[![Quality Gates](https://img.shields.io/badge/Quality%20Gates-Blocking-DC2626?style=for-the-badge)](#quality-gates-bloqueantes)
[![Security](https://img.shields.io/badge/Security-Secret%20Guards-0EA5E9?style=for-the-badge)](#guardrails-de-segurança)

**Skill para agentes de IA focada em matrizes de teste, automação resiliente em Playwright (TypeScript), validação de contratos OpenAPI e quality gates bloqueantes.**

</div>

---

## Visão Geral

O **Playwright QA Architect** estrutura planos e suítes de teste automatizados para aplicações web (UI) e APIs REST/OpenAPI, priorizando localizadores resilientes, cobertura de cenários negativos e bloqueio de regressões sem depender de APIs pagas externas.

## Estrutura do Repositório

| Caminho | Finalidade |
| :--- | :--- |
| `SKILL.md` | Diretrizes do agente, regras de segurança e critérios de bloqueio |
| `Templates/test-matrix.md` | Matriz de cobertura (caminho feliz, 4xx, 401/403 e contratos OpenAPI) |
| `Templates/api.spec.ts` | Validação de endpoints e bloqueio de rotas não autorizadas |
| `Templates/ui-flow.spec.ts` | Fluxos E2E com `getByRole`, `getByLabel` e validação de alertas |
| `examples/sample-openapi.json` | Especificação OpenAPI 3.0.3 de exemplo para checagem de contrato |
| `.gitignore` | Exclusão de artefatos de build, relatórios, cache e segredos locais |
| `banner-skill-github.gif` | Banner animado de abertura do repositório |

## Guardrails de Segurança

- Proibição de senhas, tokens, chaves de API ou segredos reais em specs e relatórios.
- Uso obrigatório de variáveis de ambiente (`process.env`).
- Isolamento de operações destrutivas (sem `DELETE` em produção ou cobranças reais).

## Quality Gates Bloqueantes

- Falha explícita em divergência de schema ou status frente ao contrato OpenAPI.
- Falha explícita se rota protegida responder fora de `401/403` sem autenticação.
- Execução local reprodutível via `npx playwright test`.

## Observação de Escopo

Este repositório registra especificamente a skill **Playwright QA Architect**. O hub/catálogo geral (`agensi-skills-hub`) permanece em repositório separado.

---

## Contatos e Perfis

<div align="center">

[![Agensi Skill](https://img.shields.io/badge/Agensi-Publica%C3%A7%C3%A3o%20da%20Skill-7C3AED?style=for-the-badge)](https://www.agensi.io/skills/playwright-qa-architect-automa-o-e2e-e-openapi)
[![Agensi Creator](https://img.shields.io/badge/Agensi-Criador-5B21B6?style=for-the-badge)](https://www.agensi.io/creators/rafael-ornelas-tozato)
[![GitHub](https://img.shields.io/badge/GitHub-Rafael--TOZATO-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/Rafael-TOZATO)
[![Tozato AI Core](https://img.shields.io/badge/Tozato%20AI%20Core-Hub-111827?style=for-the-badge)](https://tozato-ai-core.vercel.app/)
[![H-Folio](https://img.shields.io/badge/H--Folio-Portf%C3%B3lio-0F172A?style=for-the-badge)](https://h-folio-l0.vercel.app/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Rafael%20Tozato-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rafaeltozato81)
[![Medium](https://img.shields.io/badge/Medium-Artigos-12100E?style=for-the-badge&logo=medium&logoColor=white)](https://medium.com/@ornelas.tozato)
[![DEV.to](https://img.shields.io/badge/DEV.to-Comunidade-0A0A0A?style=for-the-badge&logo=devdotto&logoColor=white)](https://dev.to/rafaeltozato)
[![E-mail](https://img.shields.io/badge/E--mail-Contato-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:ornelas.tozato@gmail.com)

</div>
