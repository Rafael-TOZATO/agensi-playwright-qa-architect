import { test, expect } from '@playwright/test';

/** Template only: adapt selectors and expected messages to the target UI. */
const appURL = process.env.APP_BASE_URL;

test.describe('UI E2E resilient-locator template', () => {
  test.skip(!appURL, 'Configure APP_BASE_URL and adapt selectors to the target application.');

  test('main page exposes its primary content', async ({ page }) => {
    await page.goto(appURL!);
    await expect(page.getByRole('main')).toBeVisible();
    await expect(page.getByRole('heading').first()).toBeVisible();
  });

  test('invalid form submission displays accessible feedback', async ({ page }) => {
    await page.goto(appURL!);
    const submit = page.getByRole('button', { name: /entrar|enviar|salvar|submit/i });
    await expect(submit).toBeVisible();
    await submit.click();
    await expect(page.getByRole('alert')).toBeVisible();
  });
});
