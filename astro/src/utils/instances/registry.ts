/**
 * Public registry of Galaxy instances (BRD-005, BRD-041, BRD-045).
 *
 * One record per listed instance, built at site build time from the instance page front matter,
 * designations.csv and the update job files (status.yml, domains.yml, tools.yml, references.yml).
 * The same record feeds /use/instances.json, /use/instances.csv, the directory cards and the detail page.
 *
 * Only the fields in PUBLIC_RECORD_KEYS are ever published. Contact names, handles and emails are never
 * read here: page `contacts` and `user_support` are not copied into the record.
 */
import { isOperativeDesignation, matchDesignation, tierLabel, type Designation } from './designations';
import { INSTANCE_METHODOLOGY_URL, formatDataDate, statusView, type PublicStatus } from './statusView';

export const INSTANCES_SCHEMA_VERSION = '1.0.0';
export const INSTANCES_DOCS_URL = 'https://github.com/galaxyproject/galaxy-hub/blob/main/doc/use-instances-json.md';

/** The front matter fields this module reads from an instance page. */
export interface InstancePageData {
  slug: string;
  title?: string | null;
  url?: string | null;
  summary?: string | null;
  scope?: string | null;
  platforms?:
    { platform_group?: string | null; platform_url?: string | null; platform_location?: string | null }[] | null;
  join_issue?: string | null;
  access_policy?: string | null;
  compliance?: string[] | string | null;
  status_page?: string | null;
}

export interface InstanceInputs {
  page: InstancePageData;
  status: PublicStatus | null;
  domains: { release?: { version_major?: unknown; version_minor?: unknown } }[];
  toolCount: number | null;
  genomeCount: number | null;
  /** Injected in tests; defaults to matching designations.csv. */
  designation?: Designation | undefined | null;
}

export interface PublicInstanceRecord {
  slug: string;
  title: string;
  url: string | null;
  hub_url: string;
  summary: string | null;
  scope: string | null;
  platform_groups: string[];
  country: string | null;
  tier: string | null;
  tier_label: string | null;
  operative: boolean;
  in_designations: boolean;
  status: string;
  status_label: string;
  status_shown: boolean;
  last_checked: string | null;
  data_as_of: string | null;
  data_age_days: number | null;
  data_stale: boolean;
  galaxy_version: string | null;
  current_release: boolean;
  tool_count: number | null;
  genome_count: number | null;
  join_issue: string | null;
  access_policy: string | null;
  compliance: string[];
  status_page: string | null;
  dispute_issue: string | null;
}

export const PUBLIC_RECORD_KEYS: (keyof PublicInstanceRecord)[] = [
  'slug',
  'title',
  'url',
  'hub_url',
  'summary',
  'scope',
  'platform_groups',
  'country',
  'tier',
  'tier_label',
  'operative',
  'in_designations',
  'status',
  'status_label',
  'status_shown',
  'last_checked',
  'data_as_of',
  'data_age_days',
  'data_stale',
  'galaxy_version',
  'current_release',
  'tool_count',
  'genome_count',
  'join_issue',
  'access_policy',
  'compliance',
  'status_page',
  'dispute_issue',
];

/** Keys that must never appear in any public output (checked by the tests). */
export const FORBIDDEN_KEY_PATTERN = /(contact|email|e-mail|handle|github_user|maintainer|admin_name|phone)/i;

const SITE = 'https://galaxyproject.org';

function cleanSlug(slug: string): string {
  return slug.replace(/^use\//, '').replace(/\/$/, '');
}

function unique(values: (string | null | undefined)[]): string[] {
  return [...new Set(values.filter((value): value is string => Boolean(value)))];
}

export function galaxyVersion(domains: InstanceInputs['domains']): string | null {
  const release = domains?.[0]?.release;
  if (!release?.version_major) return null;
  const parts = [release.version_major, release.version_minor].filter(
    (part) => part !== null && part !== undefined && part !== ''
  );
  return parts.map(String).join('.');
}

function httpUrl(value: string | null | undefined): string | null {
  return value && /^https?:\/\//i.test(value) ? value : null;
}

export function buildInstanceRecord(inputs: InstanceInputs, now: Date = new Date()): PublicInstanceRecord {
  const { page } = inputs;
  const slug = cleanSlug(page.slug);
  const instances = page.platforms ?? [];
  const firstUrl = instances.find((entry) => entry.platform_url)?.platform_url ?? null;
  const designation =
    inputs.designation === undefined
      ? matchDesignation([...instances.map((entry) => entry.platform_url), page.url])
      : (inputs.designation ?? undefined);
  const view = statusView(inputs.status, now);
  const compliance = Array.isArray(page.compliance) ? page.compliance : page.compliance ? [page.compliance] : [];

  return {
    slug,
    title: page.title || 'Galaxy Server',
    url: firstUrl ?? page.url ?? null,
    hub_url: `${SITE}/use/${slug}/`,
    summary: page.summary ?? null,
    scope: page.scope ?? null,
    platform_groups: unique(instances.map((entry) => entry.platform_group)),
    country: instances.find((entry) => entry.platform_location)?.platform_location ?? null,
    tier: designation?.tier || null,
    tier_label: tierLabel(designation?.tier),
    operative: isOperativeDesignation(designation),
    in_designations: Boolean(designation),
    status: view.showIcons ? view.state : 'not_checked',
    status_label: view.showIcons ? view.label : 'Not checked',
    status_shown: view.showIcons,
    last_checked: inputs.status?.lastChecked ?? null,
    data_as_of: view.dataAsOf,
    data_age_days: view.dataAgeDays,
    data_stale: view.stale,
    galaxy_version: galaxyVersion(inputs.domains),
    current_release: view.currentRelease,
    tool_count: inputs.toolCount,
    genome_count: inputs.genomeCount,
    join_issue: httpUrl(page.join_issue),
    access_policy: page.access_policy ?? null,
    compliance,
    status_page: httpUrl(page.status_page),
    dispute_issue: httpUrl(inputs.status?.disputeIssue),
  };
}

/** Only the allow-listed keys, in a fixed order. */
export function publicRecord(record: PublicInstanceRecord): PublicInstanceRecord {
  const out = {} as Record<string, unknown>;
  for (const key of PUBLIC_RECORD_KEYS) out[key] = record[key];
  return out as unknown as PublicInstanceRecord;
}

// ---------------------------------------------------------------------------------------------- CSV

export const CSV_COLUMNS: (keyof PublicInstanceRecord | 'generated_at')[] = ['generated_at', ...PUBLIC_RECORD_KEYS];

function csvCell(value: unknown): string {
  if (value === null || value === undefined) return '';
  const text = Array.isArray(value) ? value.join('; ') : String(value);
  // Neutralise spreadsheet formulas, then quote per RFC 4180.
  const safe = /^[=+\-@\t\r]/.test(text) ? `'${text}` : text;
  return /[",\n\r]/.test(safe) ? `"${safe.replace(/"/g, '""')}"` : safe;
}

export function toCsv(records: PublicInstanceRecord[], generatedAt: string): string {
  const lines = [CSV_COLUMNS.join(',')];
  for (const record of records) {
    lines.push(
      CSV_COLUMNS.map((column) => csvCell(column === 'generated_at' ? generatedAt : record[column])).join(',')
    );
  }
  return `${lines.join('\r\n')}\r\n`;
}

// ------------------------------------------------------------------------------------ detail page

export interface DetailRow {
  key: string;
  label: string;
  value: string;
  href?: string;
  /** Anchor on the methodology page that explains this row. */
  help?: string;
  muted?: boolean;
}

const NOT_REPORTED = 'Not reported';

/**
 * Rows of the "Server details" block on /use/<slug>/ (BRD-041). Omit fields without
 * reported data. Built only from the public record, so no contact data can reach the page.
 */
export function buildInstanceDetails(record: PublicInstanceRecord): DetailRow[] {
  const help = (anchor: string) => `${INSTANCE_METHODOLOGY_URL}#${anchor}`;
  const count = (value: number | null) => (value === null ? NOT_REPORTED : value.toLocaleString('en-US'));
  return [
    {
      key: 'status',
      label: 'Status',
      value: record.status_shown
        ? `${record.status_label}, last checked ${formatDataDate(record.last_checked)}`
        : record.status_label,
      help: help('status'),
      muted: !record.status_shown,
    },
    {
      key: 'data_as_of',
      label: 'Data as of',
      value: record.data_as_of
        ? `${formatDataDate(record.data_as_of)}${record.data_stale ? ' (more than 30 days old)' : ''}`
        : NOT_REPORTED,
      help: help('data-as-of'),
      muted: !record.data_as_of,
    },
    {
      key: 'galaxy_version',
      label: 'Galaxy version',
      value: record.galaxy_version
        ? `${record.galaxy_version}${record.current_release ? ' (current release)' : ''}`
        : NOT_REPORTED,
      help: help('current-release'),
      muted: !record.galaxy_version,
    },
    {
      key: 'tier',
      label: 'Tier and designation',
      value: record.tier_label ?? (record.in_designations ? NOT_REPORTED : 'Not in the UseGalaxy designations list'),
      help: help('tier-and-designation'),
      muted: !record.tier_label,
    },
    {
      key: 'operative',
      label: 'Operative',
      value: record.in_designations ? (record.operative ? 'Yes' : 'No (inactive)') : NOT_REPORTED,
      help: help('operative'),
      muted: !record.in_designations,
    },
    {
      key: 'tools',
      label: 'Tools',
      value: count(record.tool_count),
      help: help('tool-and-genome-counts'),
      muted: record.tool_count === null,
    },
    {
      key: 'genomes',
      label: 'Reference genomes',
      value: count(record.genome_count),
      help: help('tool-and-genome-counts'),
      muted: record.genome_count === null,
    },
    {
      key: 'access_policy',
      label: 'Access policy',
      value: record.access_policy ?? NOT_REPORTED,
      muted: !record.access_policy,
    },
    {
      key: 'compliance',
      label: 'Compliance standards',
      value: record.compliance.length ? record.compliance.join(', ') : NOT_REPORTED,
      muted: !record.compliance.length,
    },
    {
      key: 'status_page',
      label: 'Status page',
      value: record.status_page ?? NOT_REPORTED,
      href: record.status_page ?? undefined,
      muted: !record.status_page,
    },
    {
      key: 'join_issue',
      label: 'UseGalaxy application',
      value: record.join_issue ? 'JOIN issue on GitHub' : NOT_REPORTED,
      href: record.join_issue ?? undefined,
      muted: !record.join_issue,
    },
    ...(record.dispute_issue
      ? [
          {
            key: 'dispute',
            label: 'Disputed',
            value: 'An icon on this page is under review',
            href: record.dispute_issue,
          },
        ]
      : []),
  ].filter((row) => row.value !== NOT_REPORTED);
}
