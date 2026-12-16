import { parse as parseYaml } from 'yaml';
import type { PublicState, PublicStatus } from './statusView';

// content/use/<slug>/status.yml, written nightly by scripts/update_instances (mirrors utils/domains.ts).
const statusFiles = import.meta.glob<string>('../../../../content/use/*/status.yml', {
  query: '?raw',
  import: 'default',
  eager: true,
});

const STATES: PublicState[] = ['up', 'checking', 'down', 'unknown'];

const statusCache: Record<string, PublicStatus> = {};
for (const [path, content] of Object.entries(statusFiles)) {
  const match = path.match(/\/use\/([^/]+)\/status\.yml$/);
  if (!match) continue;
  try {
    const data = parseYaml(content) ?? {};
    const state = data?.public?.status;
    statusCache[match[1]] = {
      state: STATES.includes(state) ? state : 'unknown',
      lastChecked: typeof data.last_checked === 'string' ? data.last_checked : null,
      lastSuccess: typeof data.last_success === 'string' ? data.last_success : null,
      currentRelease: typeof data.current_release === 'boolean' ? data.current_release : null,
      disputeIssue: typeof data?.dispute?.issue === 'string' ? data.dispute.issue : null,
    };
  } catch (e) {
    console.debug(`Failed to parse status.yml for ${match[1]}:`, e);
  }
}

/** Public status for a platform, or null when the update job does not track it. */
export function loadStatus(platformSlug: string): PublicStatus | null {
  return statusCache[platformSlug.replace(/^use\//, '')] ?? null;
}
