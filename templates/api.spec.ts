import { test, expect } from '@playwright/test';

/** Template only: adapt this contract to the buyer's approved OpenAPI spec. */
const baseURL = process.env.API_BASE_URL;

test.describe('API contract and authorization template', () => {
  test.skip(!baseURL, 'Configure API_BASE_URL and adapt expected contract before execution.');

  test('health endpoint returns the documented shape', async ({ request }) => {
    const response = await request.get(new URL('/api/health', baseURL!).toString());
    expect(response.status()).toBe(200);
    const body: unknown = await response.json();
    expect(body).toEqual(expect.objectContaining({ status: 'ok' }));
    expect(typeof (body as { timestamp?: unknown }).timestamp).toBe('string');
  });

  test('protected endpoint rejects anonymous access', async ({ request }) => {
    const response = await request.get(new URL('/api/items', baseURL!).toString());
    expect([401, 403]).toContain(response.status());
  });
});
