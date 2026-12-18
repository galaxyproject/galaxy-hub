import { test, expect } from '@playwright/test';

test.describe('This Galactic Life & UseGalaxy Welcome Agentic Campaign', () => {
  test('/this-galactic-life/ renders Episodes 1-4 player cards, zero MP4s, and agent/UDT CTAs', async ({ page }) => {
    const errors: string[] = [];
    page.on('pageerror', (err) => errors.push(err.message));

    const response = await page.goto('/this-galactic-life/');
    expect(response?.status()).toBe(200);

    await expect(page.locator('h1.tgl-title')).toContainText('This Galactic Life');
    await expect(page.locator('.tgl-player-card')).toHaveCount(4);
    for (const ep of ['1', '2', '3', '4']) {
      await expect(page.locator(`.tgl-player-card[data-episode="${ep}"]`)).toBeVisible();
    }
    await expect(page.locator('video, source[src$=".mp4"], a[href$=".mp4"]')).toHaveCount(0);

    await expect(page.locator('a[href="/agents/"]').first()).toBeVisible();
    await expect(page.locator('a[href="/agents/orbit/"]').first()).toBeVisible();
    await expect(page.locator('a[href="/tools/user-defined-tools/"]').first()).toBeVisible();
    await expect(page.locator('a[href="https://udt-signup.galaxyproject.org/"]').first()).toBeVisible();

    expect(errors).toEqual([]);
  });

  test('/usegalaxy/welcome/ surfaces Agentic Galaxy & This Galactic Life with target="_blank" iframe-safe links', async ({
    page,
  }) => {
    await page.setViewportSize({ width: 900, height: 1100 });
    const response = await page.goto('/usegalaxy/welcome/');
    expect(response?.status()).toBe(200);

    const spotlight = page.locator('section[aria-label="Use Galaxy with AI agents"]');
    await expect(spotlight).toBeVisible();
    await expect(spotlight).toContainText('Run Galaxy from Your AI Agent');
    await expect(spotlight).toContainText('This Galactic Life');

    for (const link of await spotlight.locator('a[href]').all()) {
      await expect(link).toHaveAttribute('target', '_blank');
      await expect(link).toHaveAttribute('rel', /noopener/);
    }

    const firstSlideLink = page.locator('#welcome-carousel .carousel-slide[data-index="0"] a');
    await expect(firstSlideLink).toHaveAttribute('href', 'https://galaxyproject.org/agents/');
    await expect(firstSlideLink).toHaveAttribute('target', '_blank');
  });

  test('legacy /tools/ai-agents/ and /tools/agentic-stack/ redirect cleanly without 404s', async ({ page }) => {
    await page.goto('/tools/ai-agents/');
    await expect(page).toHaveURL(/\/agents\/$/);

    await page.goto('/tools/agentic-stack/');
    await expect(page).toHaveURL(/\/agents\/stack\/$/);
  });
});
