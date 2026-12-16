import { test, expect, type Page } from '@playwright/test';

// BRD-003, BRD-041, BRD-005, BRD-045: active toggle, instance details, public data downloads.

const toggle = (page: Page) => page.locator('#platform-filter-active');
const currentRelease = (page: Page) => page.locator('#platform-filter-current-release');

async function counts(page: Page) {
  const text = (await page.locator('text=/Showing \\d+ of \\d+/').textContent()) || '';
  const match = text.match(/Showing (\d+) of (\d+)/);
  expect(match).not.toBeNull();
  return { shown: Number(match?.[1]), total: Number(match?.[2]) };
}

test.describe('Use page instance status', () => {
  test.setTimeout(90_000);

  test('all servers are shown by default and the toggle limits results to active servers', async ({ page }) => {
    await page.goto('/use/');
    await expect(toggle(page)).toBeVisible({ timeout: 60_000 });
    await expect(toggle(page)).toHaveAttribute('aria-pressed', 'false');
    await expect(toggle(page)).toContainText('Active servers only');
    const cards = page.locator('.platform-directory .grid > li');
    const activeBadges = cards.locator('span:text-is("Active")');
    await expect(cards.first()).toBeVisible();
    const before = await counts(page);
    await expect(cards).toHaveCount(before.total);

    await toggle(page).click();
    await expect(toggle(page)).toHaveAttribute('aria-pressed', 'true');
    await expect(page).toHaveURL(/\/use\/\?active=1$/);
    const after = await counts(page);
    expect(after.total).toBeLessThan(before.total);
    await expect(activeBadges).toHaveCount(after.shown);
    await expect(cards).toHaveCount(after.total);

    await page.reload();
    await expect(toggle(page)).toHaveAttribute('aria-pressed', 'true', { timeout: 60_000 });
    await toggle(page).click();
    await expect(toggle(page)).toHaveAttribute('aria-pressed', 'false');
    await expect(page).toHaveURL(/\/use\/$/);

    await page.goto('/use/?inactive=1');
    await expect(toggle(page)).toHaveAttribute('aria-pressed', 'false');
    await expect(page).toHaveURL(/\/use\/$/);
  });

  test('current release filter shows only badged instances and survives reload', async ({ page }) => {
    await page.goto('/use/');
    await expect(currentRelease(page)).toBeVisible({ timeout: 60_000 });
    const before = await counts(page);
    // The chip shows how many instances it keeps. That number is 0 wherever no status.yml
    // exists yet (CI, a fresh checkout, before the first nightly update has been merged),
    // so the test checks both cases instead of assuming real status data.
    const label = (await currentRelease(page).textContent()) || '';
    const expected = Number(label.match(/\((\d+)\)/)?.[1] ?? NaN);
    expect(Number.isNaN(expected)).toBe(false);

    await currentRelease(page).click();
    await expect(currentRelease(page)).toHaveAttribute('aria-pressed', 'true');
    await expect(page).toHaveURL(/\/use\/\?current_release=1$/);
    const after = await counts(page);
    expect(after.shown).toBe(expected);
    const cards = page.locator('.platform-directory .grid > li');
    await expect(cards).toHaveCount(after.shown);
    if (expected > 0) {
      expect(after.shown).toBeLessThanOrEqual(before.shown);
      await expect(cards.locator('li[title*="This is a current Galaxy release."]')).toHaveCount(after.shown);
    } else {
      await expect(page.getByRole('heading', { name: 'No Galaxy servers found' })).toBeVisible();
    }

    await page.reload();
    await expect(currentRelease(page)).toHaveAttribute('aria-pressed', 'true', { timeout: 60_000 });
    expect((await counts(page)).shown).toBe(after.shown);

    await page.getByRole('button', { name: 'Clear filters' }).click();
    await expect(currentRelease(page)).toHaveAttribute('aria-pressed', 'false');
    await expect(page).toHaveURL(/\/use\/$/);
  });

  test('the full data download is linked and covers every listed instance', async ({ page, request }) => {
    await page.goto('/use/');
    await expect(page.getByRole('link', { name: 'Download all data (CSV)' })).toHaveAttribute(
      'href',
      '/use/instances.csv'
    );

    const json = await (await request.get('/use/instances.json')).json();
    expect(json.schema_version).toMatch(/^\d+\.\d+\.\d+$/);
    expect(json.count).toBe(json.instances.length);
    expect(json.instances.some((s: { operative: boolean }) => !s.operative)).toBe(true);

    const csv = await (await request.get('/use/instances.csv')).text();
    const lines = csv.trim().split(/\r?\n/);
    expect(lines[0].startsWith('generated_at,slug,')).toBe(true);
    expect(lines.length - 1).toBe(json.count);
    expect(csv).not.toMatch(/mailto:|@[a-z0-9-]+\.[a-z]{2,}/i);
  });

  test('an instance page shows instance details without contact data', async ({ page }) => {
    await page.goto('/use/usegalaxy-eu/');
    const details = page.getByTestId('instance-details');
    await expect(details.getByRole('heading', { name: 'Server details' })).toBeVisible();
    await expect(details.locator('dt', { hasText: 'Status' }).first()).toBeVisible();
    await expect(details).not.toContainText(/Not reported|Not published|No JOIN issue/);
    await expect(details).not.toContainText(/@[a-z0-9-]+\.[a-z]{2,}/i);
  });
});
