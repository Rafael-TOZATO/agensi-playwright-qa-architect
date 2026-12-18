import { test, expect } from '@playwright/test';

const APP_URL = process.env.APP_BASE_URL ?? 'http://localhost:5173';

test.describe('UI E2E Flow — Resilient Locators', () => {
  test('TC-01: caminho feliz principal carrega sem erros', async ({ page }) => {
    await page.goto(APP_URL);

    await expect(page.getByRole('main')).toBeVisible();
    await expect(page.getByRole('heading').first()).toBeVisible();
  });

  test('TC-02: formulário inválido exibe feedback claro ao usuário', async ({ page }) => {
    await page.goto(APP_URL);

    const submitButton = page.getByRole('button', { name: /entrar|enviar|salvar|submit/i });
    if (await submitButton.isVisible()) {
      await submitButton.click();
      await expect(page.getByRole('alert')).toBeVisible();
    }
  });
});
