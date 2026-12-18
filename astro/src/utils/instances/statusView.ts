/**
 * Public status rules for Use page icons (BRD-002, BRD-028, BRD-043). Browser-safe: the directory island
 * and the build-time pages share these functions, so a card and its detail page always agree.
 * The rules are described on the status methodology page (INSTANCE_METHODOLOGY_URL); change both together.
 */

export const INSTANCE_METHODOLOGY_URL = '/usegalaxy/status-methodology/';
/** Data older than this is visibly marked as old. */
export const STALE_DATA_DAYS = 30;

export type PublicState = 'up' | 'checking' | 'down' | 'unknown' | 'not_checked';

/** The public fields of content/use/<slug>/status.yml that the Hub uses. */
export interface PublicStatus {
  state: PublicState;
  lastChecked: string | null;
  lastSuccess: string | null;
  currentRelease: boolean | null;
  disputeIssue: string | null;
}

export interface StatusView {
  /** Show the status icon at all (false only when the update job does not check this listing). */
  showIcons: boolean;
  state: PublicState;
  label: string;
  description: string;
  /** ISO date the data is from (last successful update), or null. */
  dataAsOf: string | null;
  dataAgeDays: number | null;
  stale: boolean;
  /** Show the positive-only "Current release" badge. */
  currentRelease: boolean;
}

const LABELS: Record<PublicState, { label: string; description: string }> = {
  up: { label: 'Online', description: 'Answered the last nightly check.' },
  checking: {
    label: 'Being rechecked',
    description: 'Did not answer a recent check. It is checked again every night before anything changes.',
  },
  down: {
    label: 'Not responding',
    description: 'Has not answered the nightly check for over a week.',
  },
  unknown: { label: 'Not yet checked', description: 'No successful check has been recorded yet.' },
  not_checked: { label: 'Not checked', description: 'This listing is not checked automatically.' },
};

const DAY_MS = 24 * 60 * 60 * 1000;

export function daysSince(iso: string | null | undefined, now: Date): number | null {
  if (!iso) return null;
  const time = Date.parse(iso);
  if (Number.isNaN(time)) return null;
  return Math.max(0, Math.floor((now.getTime() - time) / DAY_MS));
}

export function statusView(status: PublicStatus | null | undefined, now: Date = new Date()): StatusView {
  const state: PublicState = status?.state ?? 'not_checked';
  const dataAgeDays = daysSince(status?.lastSuccess, now);
  // Icons remain visible regardless of age; the detail page reports when data was last updated.
  const showIcons = Boolean(status) && state !== 'not_checked';
  return {
    showIcons,
    state,
    ...LABELS[state],
    dataAsOf: status?.lastSuccess ?? null,
    dataAgeDays,
    stale: dataAgeDays === null ? Boolean(status) : dataAgeDays > STALE_DATA_DAYS,
    currentRelease: showIcons && status?.currentRelease === true,
  };
}

/** "12 Dec 2026" in UTC, the same at build time and in every browser. */
export function formatDataDate(iso: string | null | undefined): string {
  if (!iso) return '';
  const time = Date.parse(iso);
  if (Number.isNaN(time)) return '';
  return new Date(time).toLocaleDateString('en-GB', {
    day: 'numeric',
    month: 'short',
    year: 'numeric',
    timeZone: 'UTC',
  });
}

/** "14 Dec 2026, 01:32 UTC": the full time stamp for status badge tooltips. */
export function formatDataDateTime(iso: string | null | undefined): string {
  if (!iso) return '';
  const time = Date.parse(iso);
  if (Number.isNaN(time)) return '';
  const clock = new Date(time).toLocaleTimeString('en-GB', {
    hour: '2-digit',
    minute: '2-digit',
    hour12: false,
    timeZone: 'UTC',
  });
  return `${formatDataDate(iso)}, ${clock} UTC`;
}
