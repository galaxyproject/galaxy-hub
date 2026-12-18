import type { CollectionEntry } from 'astro:content';
import { normalizeUrl } from '../../../utils/designations';
import { isOperativeDesignation, matchDesignation } from '../../../utils/instances/designations';
import { loadDomains } from '../../../utils/domains';

export interface MapPlatform {
  slug: string;
  title: string;
  url: string | null | undefined;
  scope: string | null | undefined;
  summary: string | null | undefined;
  platforms: any;
  image: string | null | undefined;
  domains: any[];
  path: string;
  images: Record<string, unknown>;
}

/**
 * Filter platforms to only operative ones based on designations.csv.
 * A platform is matched by any of its platform URLs (or its page url), host plus path prefix, and is
 * operative unless its row says Operative=0. Platforms missing from the CSV count as operative.
 */
export function filterOperativePlatforms(platforms: CollectionEntry<'platforms'>[]): CollectionEntry<'platforms'>[] {
  return platforms.filter((platform) => isOperativePlatform(platform));
}

export function isOperativePlatform(platform: CollectionEntry<'platforms'>): boolean {
  const urls = [...(platform.data.platforms ?? []).map((entry) => entry.platform_url), platform.data.url];
  return isOperativeDesignation(matchDesignation(urls));
}

/**
 * Transform platforms to the format expected by map components
 */
export function prepareMapPlatformData(platforms: CollectionEntry<'platforms'>[]): MapPlatform[] {
  const operativePlatforms = filterOperativePlatforms(platforms);

  return operativePlatforms.map((p) => {
    const domains = filterOverridePlatforms(p, loadDomains(p.data.slug));
    return {
      slug: p.data.slug,
      title: p.data.title || 'Galaxy Server',
      url: p.data.url,
      scope: p.data.scope,
      summary: p.data.summary,
      platforms: p.data.platforms,
      image: p.data.image,
      domains: domains,
      path: `/use/${p.data.slug.replace(/^use\//, '')}`,
      images: {},
    };
  });
}

/**
 * Override platform owner changes where Domains location mapping is present
 */
export function filterOverridePlatforms(platform: CollectionEntry<'platforms'>, domains: any[]): any[] {
  const overridesByUrl = new Map(
    (platform.data.platforms ?? [])
      .filter((entry) => entry.platform_url)
      .map((entry) => [normalizeUrl(entry.platform_url!), entry])
  );

  return domains.map((domain) => {
    const override = domain.platform_url && overridesByUrl.get(normalizeUrl(domain.platform_url));

    return override
      ? {
          ...domain,
          ...(override.platform_location ? { platform_location: override.platform_location } : {}),
          ...(override.location ? { location: { ...domain.location, ...override.location } } : {}),
        }
      : domain;
  });
}
