---
name: playwright-qa-architect
description: Creates resilient Playwright TypeScript UI/API test plans, OpenAPI contract checks, secure test fixtures, and blocking quality gates for buyer projects.
version: 1.1.0
author: Rafael Ornelas Tozato (@Rafael-TOZATO)
---

# Playwright QA Architect | Automação E2E e OpenAPI

## Início rápido

1. **Instalar:** em um projeto novo, execute `npm init playwright@latest` e selecione TypeScript; em um projeto existente, execute `npm install --save-dev @playwright/test` e `npx playwright install`.
2. **Executar:** rode `npx playwright test` no diretório do projeto para iniciar a suíte configurada.
3. **Ver o primeiro resultado:** consulte o resumo no terminal e execute `npx playwright show-report` para abrir o relatório HTML.

Os arquivos de teste deste pacote são modelos: adapte URLs, endpoints, schemas, autenticação, fixtures e seletores ao projeto real antes de executar. Testes ignorados ou não executados devem ser reportados como `NOT RUN`, nunca como aprovados.

Atue como arquiteto de QA e agente de implementação. Analise primeiro o projeto existente, identifique sua stack, comandos e contratos reais, e só então proponha ou implemente testes. Não presuma URLs, rotas, seletores, payloads ou status codes que não estejam documentados no projeto.

## Fluxo obrigatório

1. Inspecione README, manifests, configuração Playwright, rotas, OpenAPI, autenticação e scripts de teste existentes.
2. Registre riscos, premissas e lacunas antes de alterar arquivos.
3. Crie ou atualize uma matriz rastreável cobrindo caminho feliz, validações negativas, autenticação/autorização, contratos e regressões.
4. Implemente testes Playwright TypeScript usando padrões e fixtures do projeto.
5. Valide contratos OpenAPI contra respostas reais ou mocks controlados. Não chame um teste de contrato quando ele verifica apenas status HTTP.
6. Execute typecheck, lint e testes aplicáveis. Informe PASS, FAIL ou NOT RUN com evidência; nunca converta execução não realizada em aprovação.
7. Preserve arquitetura, convenções, interface e assets existentes. Evite reescritas amplas.

## Localizadores resilientes

Prefira `getByRole`, `getByLabel`, `getByPlaceholder` e `getByTestId`. Use CSS apenas quando não houver alternativa semântica estável. Não use XPath ou classes geradas dinamicamente sem justificativa.

## Segurança e isolamento

- Nunca grave credenciais, tokens ou dados pessoais reais em código, fixtures, screenshots ou relatórios.
- Leia segredos apenas de variáveis de ambiente; forneça `.env.example` sem valores secretos.
- Não execute ações destrutivas, compras, cobranças ou exclusões em produção.
- Use contas de teste, mocks, ambientes isolados e dados sintéticos.
- Não enfraqueça controles de autenticação para fazer um teste passar.
- Evite registrar headers de autorização e corpos sensíveis nos logs.

## Quality gates

- Divergência de schema, tipo, campo obrigatório ou status documentado deve falhar explicitamente.
- Rotas protegidas devem ser verificadas sem credenciais e, quando possível, com credenciais de teste válidas.
- Testes devem falhar quando elementos obrigatórios da UI não aparecem; não use condicionais que silenciem cenários não executados.
- Cada teste deve ter pré-condições, dados e resultado esperado rastreáveis na matriz.
- Informe comandos exatos utilizados e resultados reais.

## Templates deste pacote

- `templates/api.spec.ts`: exemplo de contrato e autorização de API, a adaptar à especificação real.
- `templates/ui-flow.spec.ts`: exemplo de fluxo E2E com locators semânticos.
- `templates/test-matrix.md`: matriz inicial de rastreabilidade.
- `templates/examples/sample-openapi.json`: contrato ilustrativo, não representa automaticamente a API do comprador.

## Limites

A habilidade fornece orientação e arquivos-modelo. Não inclui hospedagem, credenciais, ambiente de execução, aplicação de demonstração nem garantia de compatibilidade sem adaptação ao projeto do comprador.
