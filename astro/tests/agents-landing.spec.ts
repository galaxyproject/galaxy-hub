import { test, expect, type Page } from '@playwright/test';

/**
 * /agents/ -- the hosted connection only: hero with example recordings and
 * two steps. /agents/local/ -- the guides for running it on your own computer: 6
 * harness tabs (Claude Code, Codex CLI, Antigravity, Orbit, Claude Desktop,
 * Pi / Cursor / Other), each with its own steps. Old /agents/#guide-<id> links
 * go on to /agents/local/.
 */

const HARNESSES = ['orbit', 'claude-code', 'codex', 'antigravity', 'claude-desktop', 'other'];

const guidesMounted = (page: Page) =>
  expect(page.locator('[data-harness-guides]')).toHaveAttribute('data-mounted', '1');
const selectedGuide = (page: Page) => page.locator('[data-harness-guides] [data-guide-tab][aria-selected="true"]');
const visiblePanels = (page: Page) => page.locator('[data-harness-guides] [data-guide-panel]:not([hidden])');

test.describe('Agents setup pages (/agents/, /agents/local/)', () => {
  test('/agents/local/ renders 6 harness tabs, self-contained steps, and footer links', async ({ page }) => {
    const errors: string[] = [];
    page.on('pageerror', (err) => errors.push(err.message));

    const response = await page.goto('/agents/local/');
    expect(response?.status()).toBe(200);

    await expect(page.locator('h1')).toHaveCount(1);
    await expect(page.locator('h1')).toContainText('on your own computer');
    await expect(page.locator('.page-header')).toHaveCount(0);
    await expect(page.locator('[data-agent-shells]')).toHaveCount(0);
    await expect(page.locator('#table-of-contents')).toHaveCount(0);

    const guides = page.locator('[data-harness-guides]');
    await expect(guides).toBeVisible();
    await expect(guides.locator('.hstep--picker .hstep__badge')).toHaveText('1');
    await expect(guides.locator('.hstep--picker')).toContainText('Pick your agent');
    await expect(guides.getByRole('tab')).toHaveCount(HARNESSES.length);
    await expect(guides.getByRole('tab').first()).toHaveAttribute('data-guide-tab', 'orbit');
    await expect(guides.locator('.hguides__logo svg')).toHaveCount(HARNESSES.length);
    await expect(guides.locator('[data-guide-panel]')).toHaveCount(HARNESSES.length);
    await expect(visiblePanels(page)).toHaveCount(1);
    await expect(visiblePanels(page)).toHaveAttribute('data-guide-panel', 'orbit');

    // Active panel (Orbit by default) has Step 2, Step 3, Step 4 cards underneath Box 1.
    const orbitDefaultPanel = page.locator('#guide-orbit');
    await expect(orbitDefaultPanel.locator('.hstep')).toHaveCount(3);
    await expect(orbitDefaultPanel.locator('.hstep__badge')).toHaveText(['2', '3', '4']);
    await expect(orbitDefaultPanel).toContainText('Step 2');
    await expect(orbitDefaultPanel).toContainText('Step 3');
    await expect(orbitDefaultPanel).toContainText('Step 4');
    await expect(orbitDefaultPanel.locator('a[href="https://udt-signup.galaxyproject.org/"]')).toBeVisible();

    // Footer links to stack, UDT docs, and Orbit.
    for (const href of ['/agents/stack/', '/tools/user-defined-tools/', '/agents/orbit/']) {
      await expect(page.locator(`.ag-examples a[href="${href}"]`), href).toBeVisible();
    }
    await expect(page.getByRole('heading', { name: 'Get help' })).toBeVisible();
    await expect(
      page.locator(
        '.ag-band:not(.ag-band--guides) a[href="https://github.com/galaxyproject/galaxy/discussions/categories/agents-udts"]'
      )
    ).toBeVisible();
    await expect(page.locator('meta[property="og:image"]')).toHaveAttribute('content', /galaxy_logo/);

    expect(errors).toEqual([]);
  });

  test('hosted setup shows one app at a time, by mouse and keyboard, with copyable commands', async ({
    page,
    context,
  }) => {
    await page.goto('/agents/');
    const panels = page.locator('.hg-panel:visible');
    const commands = {
      'Claude Code': '/plugin marketplace add galaxyproject/galaxy-hosted-plugin',
      Codex: 'codex plugin marketplace add galaxyproject/galaxy-hosted-plugin',
      ChatGPT: 'galaxy-chatgpt',
      Grok: 'galaxyproject/galaxy-hosted-plugin#plugins/galaxy-grok',
      Other: 'https://mcp.galaxyproject.org/mcp',
    };
    await expect(panels).toHaveCount(1);
    await expect(panels).toContainText('Add marketplace');
    for (const [app, text] of Object.entries(commands)) {
      await page.getByRole('radio', { name: app, exact: true }).check();
      await expect(panels).toHaveCount(1);
      await expect(panels).toContainText(text);
    }
    await context.grantPermissions(['clipboard-read', 'clipboard-write']);
    await panels.locator('.code-copy').click();
    await expect(panels.locator('.code-copy')).toContainText('Copied');
    expect(await page.evaluate(() => navigator.clipboard.readText())).toBe('https://mcp.galaxyproject.org/mcp');
    await page.getByRole('radio', { name: 'Other', exact: true }).focus();
    await page.keyboard.press('ArrowLeft');
    await expect(page.getByRole('radio', { name: 'Grok', exact: true })).toBeChecked();
    await expect(panels).toContainText('grok plugin install');
  });

  test('hosted setup works without JavaScript', async ({ browser }) => {
    const context = await browser.newContext({ javaScriptEnabled: false });
    const page = await context.newPage();
    await page.goto('/agents/');
    await page.getByRole('radio', { name: 'Codex', exact: true }).check();
    await expect(page.locator('.hg-panel:visible')).toHaveCount(1);
    await expect(page.locator('.hg-panel:visible')).toContainText('codex plugin add galaxy-plugin');
    await page.getByRole('radio', { name: 'Run a tool' }).check();
    await expect(page.getByLabel(/812 reads/)).toBeVisible();
    await expect(page.getByLabel(/812 reads/)).toHaveAttribute('controls');
    await expect(page.locator('.hg-play')).toBeHidden();
    await context.close();
  });

  test('example recordings play in turn, pause, and open by name', async ({ page }) => {
    await page.goto('/agents/');
    const demo = page.locator('[data-hosted-demo]');
    const shown = demo.locator('video:visible');
    // Announce the end of a recording instead of waiting for it.
    const end = () => shown.dispatchEvent('ended');
    await expect(demo.getByRole('button', { name: 'Pause' })).toBeVisible();
    await expect(shown).toHaveAttribute('data-scene', 'find');
    await end();
    await expect(shown).toHaveAttribute('data-scene', 'plot');
    await expect(demo.getByRole('radio', { name: 'Read and plot' })).toBeChecked();

    await demo.getByRole('button', { name: 'Pause' }).click();
    await demo.getByRole('radio', { name: 'Run a tool' }).check();
    await end();
    await expect(shown).toHaveAttribute('data-scene', 'run');

    await demo.getByRole('button', { name: 'Play' }).click();
    await end();
    await expect(shown).toHaveAttribute('data-scene', 'find');
  });

  test('an example recording that does not load leaves its still and a Play button', async ({ page }) => {
    await page.route('**/agents/hosted/find.mp4', (route) => route.abort());
    await page.goto('/agents/');
    const demo = page.locator('[data-hosted-demo]');
    await expect(demo.getByRole('button', { name: 'Play' })).toBeVisible();
    await demo.getByRole('radio', { name: 'Read and plot' }).check();
    await expect(demo.getByLabel(/fold changes/)).toBeVisible();
  });

  test('example recordings exist, with a still each', async ({ page, request }) => {
    await page.goto('/agents/');
    const videos = page.locator('[data-hosted-demo] video');
    await expect(videos).toHaveCount(3);
    for (const video of await videos.all()) {
      for (const name of ['src', 'poster']) {
        expect((await request.get((await video.getAttribute(name))!)).ok()).toBe(true);
      }
    }
  });

  test('example recordings can be paused on a small phone', async ({ page }) => {
    await page.setViewportSize({ width: 320, height: 700 });
    await page.goto('/agents/');
    const demo = page.locator('[data-hosted-demo]');
    const button = demo.getByRole('button', { name: 'Pause' });
    await button.scrollIntoViewIfNeeded();
    const [box, card] = [await button.boundingBox(), await demo.locator('.hg-chat').boundingBox()];
    expect(box!.x + box!.width).toBeLessThanOrEqual(card!.x + card!.width);
    await button.click();
    await expect(demo.getByRole('button', { name: 'Play' })).toBeVisible();
  });

  test('example recordings stand still with reduced motion', async ({ page }) => {
    await page.emulateMedia({ reducedMotion: 'reduce' });
    await page.goto('/agents/');
    const demo = page.locator('[data-hosted-demo]');
    await expect(demo.getByRole('button', { name: 'Play' })).toBeVisible();
    await demo.getByRole('radio', { name: 'Read and plot' }).check();
    await expect(demo.getByLabel(/fold changes/)).toHaveJSProperty('paused', true);
  });

  test('/agents/ holds only the hosted setup, with one link to the local guides', async ({ page }) => {
    await page.goto('/agents/');
    await expect(page.locator('h1')).toContainText('Your Galaxy analyses, in conversation');
    await expect(page.getByRole('heading', { name: 'Connect in two steps' })).toBeVisible();
    await expect(page.locator('.hg-steps > li')).toHaveCount(2);
    await expect(page.locator('.hg-ask')).toContainText('Show my recent Galaxy histories.');
    await expect(page.locator('[data-harness-guides]')).toHaveCount(0);
    await expect(page.locator('article a[href="/agents/local/"], .hg-hero a[href="/agents/local/"]')).toHaveCount(1);
  });

  test('old guide links on /agents/ go on to the local guides', async ({ page }) => {
    await page.goto('/agents/#guide-cursor');
    await expect(page).toHaveURL(/\/agents\/local\/#guide-cursor$/);
    await expect(visiblePanels(page)).toHaveAttribute('data-guide-panel', 'other');
  });

  test('a guide deep link on a phone lands below the fixed header', async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto('/agents/local/#guide-codex');
    await guidesMounted(page);
    const guideTop = () => page.locator('#guide-codex').evaluate((el) => el.getBoundingClientRect().top);
    // The page scrolls smoothly: wait until two readings in a row agree, away from the start.
    let last = await guideTop();
    await expect(async () => {
      const previous = last;
      last = await guideTop();
      expect(last).toBe(previous);
      expect(last).toBeLessThan(844);
    }).toPass({ intervals: [200] });
    const header = await page.locator('.site-mobile-header').evaluate((el) => el.getBoundingClientRect().bottom);
    expect(last).toBeGreaterThanOrEqual(header);
  });

  test('tabs switch panels, update URL hash, and support keyboard navigation', async ({ page }) => {
    await page.goto('/agents/local/');
    await guidesMounted(page);

    const codexTab = page.locator('[data-guide-tab="codex"]');
    await codexTab.click();
    await expect(selectedGuide(page)).toHaveAttribute('data-guide-tab', 'codex');
    await expect(visiblePanels(page)).toHaveAttribute('data-guide-panel', 'codex');
    expect(new URL(page.url()).hash).toBe('#guide-codex');
    await expect(page.locator('#guide-codex')).toContainText('codex plugin marketplace add');

    await codexTab.focus();
    await page.keyboard.press('ArrowRight');
    await expect(selectedGuide(page)).toHaveAttribute('data-guide-tab', 'antigravity');
    await expect(visiblePanels(page)).toHaveAttribute('data-guide-panel', 'antigravity');
    await expect(page.locator('#guide-antigravity')).toContainText('agy plugin install');
  });

  test('deep links open exact panel and alias #guide-pi / #guide-cursor to the Other panel', async ({ page }) => {
    await page.goto('/agents/local/#guide-orbit');
    await guidesMounted(page);
    await expect(visiblePanels(page)).toHaveAttribute('data-guide-panel', 'orbit');
    const orbitPanel = page.locator('#guide-orbit');
    await expect(orbitPanel.locator('.hstep')).toHaveCount(3);
    await expect(orbitPanel).toContainText('Step 2');
    await expect(orbitPanel).toContainText('Step 3');
    await expect(orbitPanel).toContainText('Step 4');
    await expect(orbitPanel.locator('a[href="https://github.com/galaxyproject/orbit/releases/latest"]')).toBeVisible();
    await expect(orbitPanel.locator('a[href="/agents/orbit/"]').first()).toBeVisible();

    await page.goto('/agents/local/#guide-claude-desktop');
    await guidesMounted(page);
    await expect(visiblePanels(page)).toHaveAttribute('data-guide-panel', 'claude-desktop');
    await expect(page.locator('#guide-claude-desktop')).toContainText('galaxy-mcp.mcpb');

    await page.goto('/agents/local/#guide-pi');
    await guidesMounted(page);
    await expect(visiblePanels(page)).toHaveAttribute('data-guide-panel', 'other');
    await expect(selectedGuide(page)).toHaveAttribute('data-guide-tab', 'other');
    await expect(page.locator('#guide-other #pi')).toBeVisible();
  });

  test('install and verify blocks have working Copy buttons', async ({ page, context }) => {
    await context.grantPermissions(['clipboard-read', 'clipboard-write']);
    await page.goto('/agents/local/#guide-claude-code');
    const panel = page.locator('#guide-claude-code');

    await expect(panel.locator('.hguide__source a')).toHaveAttribute(
      'href',
      /agentic-plugins\/blob\/main\/docs\/claude-code\.md/
    );
    await expect(panel.locator('pre', { hasText: 'Connect to Galaxy and tell me who I am.' })).toHaveCount(1);

    const first = panel.locator('.code-block').first();
    await expect(first.locator('pre')).toContainText('/plugin marketplace add galaxyproject/agentic-plugins');
    const btn = first.locator('.code-copy');
    await expect(btn).toBeVisible();
    await btn.click();
    await expect(btn).toContainText('Copied');
    const clipboard = await page.evaluate(() => navigator.clipboard.readText());
    expect(clipboard).toBe(
      [
        '/plugin marketplace add galaxyproject/agentic-plugins',
        '/plugin install galaxy-mcp@galaxyproject',
        '/plugin install galaxy-skills@galaxyproject',
      ].join('\n')
    );
  });

  test('fits a phone viewport without horizontal scroll', async ({ page }) => {
    await page.setViewportSize({ width: 360, height: 780 });
    for (const path of ['/agents/', '/agents/local/']) {
      await page.goto(path);
      const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
      expect(overflow, path).toBeLessThanOrEqual(0);
    }
  });
});
