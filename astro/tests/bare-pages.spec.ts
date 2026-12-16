import { test, expect } from '@playwright/test';

test.describe('Bare Pages', () => {
  test.describe('Bare Sitemap Index', () => {
    test('/bare/ lists static and dynamic bare routes', async ({ page }) => {
      const response = await page.goto('/bare/');
      expect(response?.status()).toBe(200);

      const sitemapLinks = page.locator('ul.bare-sitemap a');
      await expect(sitemapLinks.first()).toBeVisible();

      // Static bare page route from src/pages/bare
      await expect(page.locator('a[href="/bare/eu/events/"]')).toBeVisible();

      // Dynamic bare-article route from src/content/bare-articles
      await expect(page.locator('a[href="/bare/eu/usegalaxy/main/"]')).toBeVisible();

      // [subsite] page templates are expanded into one concrete route per subsite
      await expect(page.locator('a[href="/bare/eu/did-you-know/"]')).toBeVisible();

      // Embeddable ESG4Stars parts are static routes under src/pages/bare/projects
      for (const part of ['head', 'pillars', 'architecture', 'partners', 'latest/news', 'latest/events']) {
        await expect(page.locator(`a[href="/bare/projects/esg4stars/${part}/"]`)).toBeVisible();
      }

      const hrefs = await sitemapLinks.evaluateAll((links) => links.map((link) => link.getAttribute('href') || ''));
      expect(hrefs.length).toBeGreaterThan(5);
      expect(new Set(hrefs).size).toBe(hrefs.length);

      // Dynamic route templates themselves should never appear in the listing
      await expect(page.locator('a[href="/bare/[...slug]/"]')).toHaveCount(0);
    });
  });

  test.describe('EU Events', () => {
    test('/bare/eu/events/ loads with table layout', async ({ page }) => {
      const response = await page.goto('/bare/eu/events/');
      expect(response?.status()).toBe(200);

      // Insert header from /eu/events/main should render
      const insert = page.locator('.insert[data-name="/eu/events/main"]');
      await expect(insert).toBeVisible();

      // Table should have correct column headers
      const table = page.locator('table.events-table').first();
      await expect(table).toBeVisible();
      await expect(table.locator('th')).toContainText(['Date', 'Topic/Event', 'Venue/Location', 'Contact']);
    });

    test('/bare/eu/events/ has upcoming and/or recent sections', async ({ page }) => {
      await page.goto('/bare/eu/events/');

      // At least one section with a table should exist
      const sections = page.locator('section');
      const sectionCount = await sections.count();
      expect(sectionCount).toBeGreaterThan(0);

      // Section headers (inside <section>) should describe the time period
      const sectionHeading = sections.first().locator('h3');
      await expect(sectionHeading).toBeVisible();
      const text = await sectionHeading.textContent();
      expect(text).toMatch(/upcoming|recent/i);
    });

    test('/bare/eu/events/ table rows have event links', async ({ page }) => {
      await page.goto('/bare/eu/events/');

      const firstRow = page.locator('table.events-table tbody tr').first();
      if (await firstRow.isVisible()) {
        // Date column should have content
        const dateCell = firstRow.locator('td').first();
        const dateText = await dateCell.textContent();
        expect(dateText?.trim().length).toBeGreaterThan(0);

        // Topic column should have a link
        const topicLink = firstRow.locator('td').nth(1).locator('a');
        await expect(topicLink).toBeVisible();
      }
    });
  });

  test.describe('EU News', () => {
    test('/bare/eu/news/ loads with table layout', async ({ page }) => {
      const response = await page.goto('/bare/eu/news/');
      expect(response?.status()).toBe(200);

      // Insert header from /eu/news/main should render
      const insert = page.locator('.insert[data-name="/eu/news/main"]');
      await expect(insert).toBeVisible();

      // Table should have correct column headers
      const table = page.locator('table.news-table');
      await expect(table).toBeVisible();
      await expect(table.locator('th')).toContainText(['Date', 'Title', 'Tease']);
    });

    test('/bare/eu/news/ table rows have article links', async ({ page }) => {
      await page.goto('/bare/eu/news/');

      const firstRow = page.locator('table.news-table tbody tr').first();
      await expect(firstRow).toBeVisible();

      // Title column should have a link
      const titleLink = firstRow.locator('td').nth(1).locator('a');
      await expect(titleLink).toBeVisible();
    });
  });

  test.describe('FR Events', () => {
    test('/bare/fr/events/ loads with table layout', async ({ page }) => {
      const response = await page.goto('/bare/fr/events/');
      expect(response?.status()).toBe(200);

      await expect(page.getByRole('heading', { name: 'Galaxy France Events' })).toBeVisible();

      // Table should be present (may have upcoming and/or recent sections)
      const table = page.locator('table.events-table').first();
      await expect(table).toBeVisible();
      await expect(table.locator('th')).toContainText(['Date', 'Topic/Event', 'Venue/Location', 'Contact']);
    });
  });

  test.describe('FR News', () => {
    test('/bare/fr/news/ loads with table layout', async ({ page }) => {
      const response = await page.goto('/bare/fr/news/');
      expect(response?.status()).toBe(200);

      await expect(page.getByRole('heading', { name: 'Galaxy France News' })).toBeVisible();

      const table = page.locator('table.news-table');
      await expect(table).toBeVisible();
      await expect(table.locator('th')).toContainText(['Date', 'Title', 'Tease']);
    });
  });

  test.describe('EU Latest News (iframe feed)', () => {
    test('/bare/eu/latest/news/ loads with compact feed', async ({ page }) => {
      const response = await page.goto('/bare/eu/latest/news/');
      expect(response?.status()).toBe(200);

      // Should show news items
      const newsItems = page.locator('.news-item');
      await expect(newsItems.first()).toBeVisible();

      // Each news item should have a link
      const firstLink = newsItems.first().locator('a');
      await expect(firstLink).toBeVisible();

      // Should have "More news" link
      const moreLink = page.locator('.more-link');
      await expect(moreLink).toBeVisible();
      await expect(moreLink).toContainText('More news');
    });
  });

  test.describe('EU Latest Events (iframe feed)', () => {
    test('/bare/eu/latest/events/ loads with compact feed', async ({ page }) => {
      const response = await page.goto('/bare/eu/latest/events/');
      expect(response?.status()).toBe(200);

      // Should show event items or "No upcoming events"
      const feed = page.locator('.events-feed');
      await expect(feed).toBeVisible();

      // Should have "More events" link
      const moreLink = page.locator('.more-link');
      await expect(moreLink).toBeVisible();
      await expect(moreLink).toContainText('More events');
    });
  });

  test.describe('FR Latest News (iframe feed)', () => {
    test('/bare/fr/latest/news/ loads with compact feed', async ({ page }) => {
      const response = await page.goto('/bare/fr/latest/news/');
      expect(response?.status()).toBe(200);

      const newsItems = page.locator('.news-item');
      await expect(newsItems.first()).toBeVisible();

      const moreLink = page.locator('.more-link');
      await expect(moreLink).toBeVisible();
      await expect(moreLink).toContainText('More news');
    });
  });

  test.describe('FR Latest Events (iframe feed)', () => {
    test('/bare/fr/latest/events/ loads with compact feed', async ({ page }) => {
      const response = await page.goto('/bare/fr/latest/events/');
      expect(response?.status()).toBe(200);

      const feed = page.locator('.events-feed');
      await expect(feed).toBeVisible();

      const moreLink = page.locator('.more-link');
      await expect(moreLink).toBeVisible();
      await expect(moreLink).toContainText('More events');
    });
  });

  test.describe('Bare Article Pages (dynamic routes)', () => {
    test('/bare/eu/usegalaxy/main/ renders with inlined insert content', async ({ page }) => {
      const response = await page.goto('/bare/eu/usegalaxy/main/');
      expect(response?.status()).toBe(200);

      // Inlined insert content from /eu/common/data-policy should be present
      const dataPolicy = page.getByText('Our Data Policy');
      await expect(dataPolicy).toBeVisible();

      // Latest news/events feeds render inline, one card each
      const feedCards = page.locator('.latest-feeds .home-card');
      await expect(feedCards).toHaveCount(2);
    });

    test('/bare/it/usegalaxy/main/ keeps the links of the inlined elixir-it site footer', async ({ page }) => {
      const response = await page.goto('/bare/it/usegalaxy/main/');
      expect(response?.status()).toBe(200);

      const footer = page.locator('footer [data-name="/elixir-it/site-footer"]');
      await expect(footer.getByRole('link', { name: 'UseGalaxy-it' })).toHaveAttribute(
        'href',
        'https://github.com/usegalaxy-it/'
      );
      await expect(footer.getByRole('link', { name: 'Laniakea' })).toHaveAttribute(
        'href',
        'https://github.com/Laniakea-elixir-it'
      );
      await expect(footer.getByRole('link', { name: 'UseGalaxy.eu feed' })).toHaveAttribute('href', '/eu/feed.atom');

      for (const name of ['UseGalaxy-it', 'Laniakea', 'UseGalaxy.eu feed']) {
        const item = footer.getByRole('link', { name }).locator('xpath=..');
        await expect(item.locator('svg')).toHaveCount(1);
        await expect(item.locator('svg')).toHaveAttribute('width', '16');
      }
    });

    // Every bare page that carries the feeds used to pull them from
    // /bare/<subsite>/latest/* through same-origin iframes.
    const pagesWithLatestFeeds = [
      '/bare/eu/usegalaxy/main/',
      '/bare/fr/usegalaxy/main/',
      '/bare/eu/usegalaxy/metabolomics/',
      '/bare/eu/usegalaxy/proteomics/',
      '/bare/eu/usegalaxy/eirene/',
    ];

    for (const path of pagesWithLatestFeeds) {
      test(`${path} renders the latest feeds without nested iframes`, async ({ page }) => {
        let releaseImages: (() => void) | undefined;
        let imageRequested = false;
        if (path === '/bare/fr/usegalaxy/main/') {
          const imagesPending = new Promise<void>((resolve) => (releaseImages = resolve));
          await page.route('https://ifb-elixirfr.gitlab.io/**', async (route) => {
            imageRequested = true;
            await imagesPending;
            await route.abort();
          });
        }

        try {
          const response = await page.goto(path, { waitUntil: 'domcontentloaded' });
          expect(response?.status()).toBe(200);

          // Nothing should embed the site in itself.
          await expect(page.locator('iframe[src^="/bare/"]')).toHaveCount(0);

          const feeds = page.locator('.latest-feeds');
          await expect(feeds.locator('.home-card')).toHaveCount(2);
          await expect(feeds.locator('.news-item').first()).toBeVisible();
          await expect(feeds.locator('.event-item').first()).toBeVisible();
          if (releaseImages) {
            await expect.poll(() => imageRequested).toBe(true);
            expect(await page.evaluate(() => document.readyState)).toBe('interactive');
          }
        } finally {
          releaseImages?.();
          await page.unrouteAll({ behavior: 'wait' });
        }
      });
    }

    test('/bare/eu/usegalaxy/main/ keeps lead content below latest feeds', async ({ page }) => {
      await page.goto('/bare/eu/usegalaxy/main/');

      const latestFeeds = page.locator('.latest-feeds');
      await expect(latestFeeds.locator('.home-card')).toHaveCount(2);

      const feedsBox = await latestFeeds.boundingBox();
      const leadBox = await page.locator('[data-name="/eu/main1"]').boundingBox();

      expect(feedsBox).not.toBeNull();
      expect(leadBox).not.toBeNull();
      expect(leadBox!.y).toBeGreaterThanOrEqual(feedsBox!.y + feedsBox!.height - 1);
    });

    test('/bare/eu/usegalaxy/main/ hides UseGalaxy.eu launch button', async ({ page }) => {
      await page.goto('/bare/eu/usegalaxy/main/');

      await expect(page.getByRole('link', { name: 'Open UseGalaxy.eu' })).toBeHidden();
    });

    test('/bare/eu/usegalaxy/main/ keeps section buttons compact', async ({ page }) => {
      await page.goto('/bare/eu/usegalaxy/main/');

      for (const label of ['See all projects', 'Browse subdomains', 'View publications', 'Meet the team']) {
        const button = page.getByRole('link', { name: label });
        await expect(button).toBeVisible();
        await expect(button.locator('p')).toHaveCount(0);

        const box = await button.boundingBox();
        expect(box).not.toBeNull();
        expect(box!.height).toBeLessThanOrEqual(52);
      }
    });

    test('/bare/eu/usegalaxy/main/ keeps space between section images and buttons', async ({ page }) => {
      await page.goto('/bare/eu/usegalaxy/main/');

      for (const card of await page.locator('[data-name="/eu/main2"] article').all()) {
        const imageBox = await card.locator('img').boundingBox();
        const buttonBox = await card.getByRole('link').boundingBox();

        expect(imageBox).not.toBeNull();
        expect(buttonBox).not.toBeNull();
        expect(buttonBox!.y - (imageBox!.y + imageBox!.height)).toBeGreaterThanOrEqual(12);
      }
    });

    test('/bare/eu/usegalaxy/main/ has no bare layout chrome', async ({ page }) => {
      await page.goto('/bare/eu/usegalaxy/main/');

      // Bare pages should not have sidebar or footer navigation
      const sidebar = page.locator('nav.sidebar, [data-sidebar]');
      expect(await sidebar.count()).toBe(0);

      const footer = page.locator('footer nav, footer .footer-links');
      expect(await footer.count()).toBe(0);
    });
  });
});
