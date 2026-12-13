import { test, expect } from '@playwright/test';

// Smoke test that needs no server: renders inline HTML and checks it.
// Replace with tests against your app once there is one (use page.goto('/')).
test('renders a page and reacts to a click', async ({ page }) => {
  await page.setContent(`
    <h1>Hello</h1>
    <button onclick="document.querySelector('p').textContent = 'Clicked'">Click me</button>
    <p>Not clicked</p>
  `);

  await expect(page.getByRole('heading', { name: 'Hello' })).toBeVisible();
  await page.getByRole('button', { name: 'Click me' }).click();
  await expect(page.locator('p')).toHaveText('Clicked');
});
