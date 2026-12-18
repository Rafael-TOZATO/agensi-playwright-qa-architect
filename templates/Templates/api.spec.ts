import { test, expect } from '@playwright/test';

const BASE_URL = process.env.API_BASE_URL ?? 'http://localhost:3000';

test.describe('API Contract — OpenAPI Validation', () => {
  test('TC-04: GET /api/health retorna 200 e payload compatível', async ({ request }) => {
    const response = await request.get(`${BASE_URL}/api/health`);

    expect(response.status()).toBe(200);

    const body = await response.json();
    expect(body).toHaveProperty('status', 'ok');
    expect(typeof body.timestamp).toBe('string');
  });

  test('TC-03: rota protegida sem token deve bloquear acesso (401/403)', async ({ request }) => {
    const response = await request.get(`${BASE_URL}/api/items`);

    expect([401, 403]).toContain(response.status());
  });
});
