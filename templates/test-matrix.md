# Matriz de testes — Playwright QA Architect

Adapte pré-condições, dados, endpoints, schemas e resultados esperados ao sistema real. Não marque cenário como aprovado quando não foi executado.

| ID | Cenário | Tipo | Pré-condições | Resultado esperado | Evidência | Gate |
|---|---|---|---|---|---|---|
| TC-01 | Caminho feliz principal | E2E UI | Usuário e estado válidos | Fluxo concluído e estado esperado visível | Trace/screenshot | Sim |
| TC-02 | Entrada inválida | UI/API negativo | Payload inválido | Feedback acessível ou 4xx documentado | Response/trace | Sim |
| TC-03 | Acesso anônimo | Segurança | Sem sessão/token | 401/403 conforme contrato, sem dados protegidos | Status/body sanitizado | Sim |
| TC-04 | Contrato OpenAPI | API contrato | Spec aprovada carregada | Status, tipos e campos obrigatórios compatíveis | Relatório de schema | Sim |
| TC-05 | Autorização válida | Segurança | Credencial de teste | Acesso permitido conforme política | Status e resultado | Sim |
| TC-06 | Regressão crítica | E2E/API | Fixture controlada | Comportamento aprovado preservado | Trace/report | Sim |

## Estado de execução

Registre cada caso como `PASS`, `FAIL` ou `NOT RUN`, com timestamp, ambiente, commit e referência à evidência. Nunca inclua tokens, cookies, dados pessoais ou corpos sensíveis.
