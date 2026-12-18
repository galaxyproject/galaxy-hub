import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { test, expect, type Page } from '@playwright/test';
import matter from 'gray-matter';

// Galaxy@Pasteur's welcome page: the bare page Galaxy embeds, and the /pasteur/ subsite home
// that renders the same inserts (content/pasteur/*.md).

const CONTENT = fileURLToPath(new URL('../../content/', import.meta.url));
const BARE = '/bare/fr/pasteur/main/';
const HOME = '/pasteur/';
const hero = (page: Page) => page.locator('section[aria-labelledby="galaxy-pasteur-hero"]');

test.describe('Galaxy@Pasteur hero on the bare page', () => {
  test('hero links keep their own colours and no prose underline', async ({ page }) => {
    await page.goto(BARE);
    // .prose a (global.css) and .prose-galaxy a (BareArticleLayout) must skip not-prose blocks.
    const cite = hero(page).getByRole('link', { name: /Cite Galaxy@Pasteur/ });
    await expect(cite).toHaveCSS('color', 'rgb(44, 49, 67)');
    await expect(cite).toHaveCSS('text-decoration-line', 'none');
    const nav = hero(page).getByRole('navigation');
    for (const link of await nav.getByRole('link').all()) {
      await expect(link).toHaveCSS('text-decoration-line', 'none');
    }
    // .prose a:hover must skip them too.
    await cite.hover();
    await expect(cite).toHaveCSS('color', 'rgb(44, 49, 67)');
    await expect(cite).toHaveCSS('text-decoration-line', 'none');
    for (const link of [
      hero(page).getByRole('link', { name: /Quick start tutorial/ }),
      ...(await nav.getByRole('link').all()),
    ]) {
      await link.hover();
      await expect(link).toHaveCSS('text-decoration-line', 'none');
    }
  });

  test('hero headings take the hero colour, not the prose heading colour', async ({ page }) => {
    await page.goto(BARE);
    // Without its own colour class, the title inherits the hero's white. BareArticleLayout's
    // .prose-galaxy heading colour must skip not-prose blocks.
    const title = hero(page).locator('#galaxy-pasteur-hero');
    await title.evaluate((element) => element.classList.remove('text-white'));
    await expect(title).toHaveCSS('color', 'rgb(255, 255, 255)');
  });

  test('hero headings get no prose border', async ({ page }) => {
    await page.goto(BARE);
    for (const heading of await hero(page).locator('h2').all()) {
      await expect(heading).toHaveCSS('border-bottom-width', '0px');
    }
  });

  test('tile links are not underlined', async ({ page }) => {
    await page.goto(BARE);
    const tile = page.locator('a.gx-tile--link').first();
    await expect(tile).toBeVisible();
    await expect(tile).toHaveCSS('text-decoration-line', 'none');
  });
});

test.describe('Galaxy@Pasteur hero on both pages', () => {
  for (const url of [BARE, HOME]) {
    test(`${url} nav border keeps its white tint, not bootstrap grey`, async ({ page }) => {
      await page.goto(url);
      const nav = hero(page).getByRole('navigation');
      await expect(nav).toHaveCSS('border-top-width', '1px');
      await expect(nav).not.toHaveCSS('border-top-color', 'rgb(222, 226, 230)');
    });

    test(`${url} button recipes from DESIGN.md are built`, async ({ page }) => {
      await page.goto(url);
      // Built by @source inline in global.css: Tailwind scans neither DESIGN.md nor content/.
      const quickStart = hero(page).getByRole('link', { name: /Quick start tutorial/ });
      await expect(quickStart).toHaveCSS('border-top-width', '2px');
      const cite = hero(page).getByRole('link', { name: /Cite Galaxy@Pasteur/ });
      await cite.hover();
      await expect(cite).toHaveCSS('background-color', 'rgb(209, 158, 0)');
    });

    test(`${url} at a glance panel stays inside the hero at 320px`, async ({ page }) => {
      await page.setViewportSize({ width: 320, height: 800 });
      await page.goto(url);
      const heroBox = await hero(page).boundingBox();
      const navBox = await hero(page).getByRole('navigation').boundingBox();
      expect(heroBox && navBox).toBeTruthy();
      expect(navBox!.x + navBox!.width).toBeLessThanOrEqual(heroBox!.x + heroBox!.width);
    });
  }

  test('/pasteur/ has a single h1', async ({ page }) => {
    await page.goto(HOME);
    await expect(page.locator('h1')).toHaveCount(1);
  });

  test('every class the Pasteur inserts use has a CSS rule', async ({ page }) => {
    // Tailwind does not scan content/, so an insert's class is only built when some scanned
    // file happens to use it. A class with no rule silently does nothing.
    const dir = path.join(CONTENT, 'pasteur');
    const classes = new Set<string>();
    for (const file of fs.readdirSync(dir).filter((name) => name.endsWith('.md'))) {
      for (const match of fs.readFileSync(path.join(dir, file), 'utf8').matchAll(/class="([^"]*)"/g)) {
        match[1]
          .split(/\s+/)
          .filter(Boolean)
          .forEach((name) => classes.add(name));
      }
    }
    classes.delete('not-prose'); // a marker read by other rules, with no rule of its own
    expect(classes.size).toBeGreaterThan(20);
    for (const url of [BARE, HOME]) {
      await page.goto(url);
      const missing = await page.evaluate(
        (names) => {
          const selectors: string[] = [];
          const walk = (rules: CSSRuleList) => {
            for (const rule of Array.from(rules)) {
              if (rule instanceof CSSStyleRule) selectors.push(rule.selectorText);
              if ('cssRules' in rule) walk((rule as CSSGroupingRule).cssRules);
            }
          };
          for (const sheet of Array.from(document.styleSheets)) walk(sheet.cssRules);
          const all = selectors.join('\n');
          const escapeRegExp = (text: string) => text.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
          // Match whole class names only, so .text-fg-strong doesn't count as a rule for text-fg.
          return names.filter((name) => !new RegExp(`\\.${escapeRegExp(CSS.escape(name))}(?![\\w\\\\-])`).test(all));
        },
        [...classes]
      );
      expect(missing, `classes with no CSS rule on ${url}`).toEqual([]);
    }
  });
});

test('not-prose links keep the prose underline outside bare pages', async ({ page }) => {
  // The bare page's not-prose guard is scoped to .bare-article; other pages keep the rule.
  await page.goto('/events/gcc2027/organizers/');
  const link = page.locator('.prose .not-prose a').first();
  await expect(link).toBeVisible();
  await expect(link).toHaveCSS('text-decoration-line', 'underline');
});

test.describe('Galaxy@Pasteur bare news and events', () => {
  // Titles of items tagged only for other subsites: they must never be listed for Pasteur.
  const otherSubsiteTitles = (collection: string) => {
    const forPasteur = new Set<string>();
    const forOthers = new Set<string>();
    const walk = (dir: string) => {
      for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
        const full = path.join(dir, entry.name);
        if (entry.isDirectory()) walk(full);
        else if (entry.name.endsWith('.md')) {
          const { data } = matter(fs.readFileSync(full, 'utf8'));
          const subsites = [data.subsites ?? []].flat().map((s: unknown) => String(s).trim().toLowerCase());
          if (!data.title || subsites.length === 0) continue;
          const pasteur = ['all', 'all-eu', 'pasteur'].some((id) => subsites.includes(id));
          (pasteur ? forPasteur : forOthers).add(String(data.title));
        }
      }
    };
    walk(path.join(CONTENT, collection));
    return [...forOthers].filter((title) => !forPasteur.has(title));
  };

  // The news table puts titles in .col-title, the events table in .col-topic.
  for (const [collection, cell] of [
    ['news', 'td.col-title a'],
    ['events', 'td.col-topic > a, td.col-topic .title-row a'],
  ]) {
    test(`/bare/pasteur/${collection}/ lists only Pasteur items`, async ({ page }) => {
      const response = await page.goto(`/bare/pasteur/${collection}/`);
      expect(response?.status()).toBe(200);
      const titles = await page.locator(cell).allTextContents();
      expect(titles.length).toBeGreaterThan(0);
      const others = new Set(otherSubsiteTitles(collection));
      expect(titles.map((title) => title.trim()).filter((title) => others.has(title))).toEqual([]);
    });
  }
});
