/**
 * Matching Use page instances to rows of content/usegalaxy/designations.csv (read-only).
 * Builds on utils/designations.ts, which loads the file.
 */
import { loadDesignations, type Designation } from '../designations';

/** Host and path of a URL or designations.csv value (no scheme, port or trailing slash), lowercased. */
export function hostAndPath(value: string): { host: string; path: string } {
  const text = value.trim().replace(/^["']|["']$/g, '');
  const withScheme = /^[a-z][a-z0-9+.-]*:\/\//i.test(text) ? text : `http://${text}`;
  try {
    const parsed = new URL(withScheme);
    return { host: parsed.hostname.toLowerCase(), path: parsed.pathname.replace(/\/+$/, '') };
  } catch {
    return { host: '', path: '' };
  }
}

/**
 * True when a designations.csv URL covers an instance URL: same host, and the CSV path (if any) equals the
 * instance path or is a parent folder of it. Same rule as scripts/update_instances/designations.py.
 */
export function designationCovers(csvUrl: string, instanceUrl: string): boolean {
  const csv = hostAndPath(csvUrl);
  const instance = hostAndPath(instanceUrl);
  if (!csv.host || csv.host !== instance.host) return false;
  if (!csv.path) return true;
  return instance.path === csv.path || instance.path.startsWith(`${csv.path}/`);
}

let designationList: Designation[] | undefined;

/**
 * The designations.csv row for an instance, tried against each of its URLs in order (platform URLs first,
 * then the page `url`). The longest matching CSV path wins, so `host/frog` beats `host`.
 */
export function matchDesignation(urls: (string | null | undefined)[]): Designation | undefined {
  designationList ??= [...loadDesignations().values()];
  for (const url of urls) {
    if (!url) continue;
    let best: Designation | undefined;
    let bestLength = -1;
    for (const row of designationList) {
      if (designationCovers(row.url, url)) {
        const length = hostAndPath(row.url).path.length;
        if (length > bestLength) {
          best = row;
          bestLength = length;
        }
      }
    }
    if (best) return best;
  }
  return undefined;
}

/** An instance is operative unless designations.csv says Operative=0 (instances missing from the CSV count as operative). */
export function isOperativeDesignation(designation: Designation | undefined): boolean {
  return !designation || designation.operative !== '0';
}

/**
 * Display names for tiers. Only Tier 1 (the UseGalaxy.* instances) has an agreed name so far; other tiers show
 * as "Tier N" until the UseGalaxy admins agree their names (see the status methodology page).
 */
export const TIER_LABELS: Record<string, string> = {
  '1': 'UseGalaxy server',
};

export function tierLabel(tier: string | null | undefined): string | null {
  if (!tier) return null;
  return TIER_LABELS[tier] ? `Tier ${tier}: ${TIER_LABELS[tier]}` : `Tier ${tier}`;
}
