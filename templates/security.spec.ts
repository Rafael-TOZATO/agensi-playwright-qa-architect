import { test, expect } from '@playwright/test';

/**
 * Security regression template.
 * Set APP_BASE_URL and adapt routes/expected policy to the target application's
 * approved security requirements. Never point destructive tests at production.
 */
const appURL = process.env.APP_BASE_URL;
const protectedPath = process.env.PROTECTED_PATH ?? '/account';

test.describe('Security regression template', () => {
  test.skip(!appURL, 'NOT RUN: configure APP_BASE_URL and review target security policy.');

  test('protected route denies anonymous access or redirects to sign-in', async ({ request }) => {
    const url = new URL(protectedPath, appURL!).toString();
    const response = await request.get(url, { maxRedirects: 0 });
    expect([301, 302, 303, 307, 308, 401, 403]).toContain(response.status());
  });

  test('application does not render obvious secret material', async ({ page }) => {
    await page.goto(appURL!);
    const body = await page.locator('body').innerText();
    expect(body).not.toMatch(/-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----/i);
    expect(body).not.toMatch(/\bsk-[A-Za-z0-9]{20,}\b/);
    expect(body).not.toMatch(/\bAKIA[0-9A-Z]{16}\b/);
  });

  test('security-sensitive response headers follow the configured policy', async ({ request }) => {
    const response = await request.get(appURL!);
    const headers = response.headers();
    // Baseline recommendations; adapt to the application's documented policy.
    expect(headers['x-content-type-options']).toBe('nosniff');
    expect(headers['referrer-policy']).toBeTruthy();
  });
});
