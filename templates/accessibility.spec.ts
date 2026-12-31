import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

/**
 * Requires @axe-core/playwright as a dev dependency.
 * Automated checks detect only a subset of accessibility issues; manual
 * keyboard and assistive-technology review remains necessary.
 */
const appURL = process.env.APP_BASE_URL;

test.describe('Accessibility baseline template', () => {
  test.skip(!appURL, 'NOT RUN: configure APP_BASE_URL and adapt page-specific expectations.');

  test('page has no automatically detectable critical or serious WCAG violations', async ({ page }) => {
    await page.goto(appURL!);
    const results = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa'])
      .analyze();

    const blocking = results.violations.filter(v => ['critical', 'serious'].includes(v.impact ?? ''));
    expect(blocking, JSON.stringify(blocking.map(v => ({
      id: v.id,
      impact: v.impact,
      description: v.description,
      nodes: v.nodes.length,
    })), null, 2)).toEqual([]);
  });

  test('primary content and page title are available', async ({ page }) => {
    await page.goto(appURL!);
    await expect(page).toHaveTitle(/\S+/);
    await expect(page.getByRole('main')).toBeVisible();
  });
});
