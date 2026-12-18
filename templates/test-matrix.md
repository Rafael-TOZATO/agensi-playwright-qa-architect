# Matriz de Testes — Playwright QA Architect

| ID | Cenário / Fluxo | Tipo | Pré-condições | Dados / Payload | Resultado esperado | Gate bloqueante |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| TC-01 | Caminho feliz principal | E2E UI | Usuário/estado válido | Sem segredos reais | Fluxo concluído sem erro | Sim |
| TC-02 | Falha controlada / validação | Negativo | Entrada inválida | Payload de teste | Mensagem clara e HTTP 4xx | Sim |
| TC-03 | Acesso não autorizado | Segurança | Sem sessão/token | Requisição protegida | Bloqueio (401/403) sem vazar dados | Sim |
| TC-04 | Contrato REST vs OpenAPI | API | Spec carregada | Conforme `sample-openapi.json` | Status e schema compatíveis | Sim |
