import { describe, expect, it } from 'vitest';
import {
  FORBIDDEN_KEY_PATTERN,
  PUBLIC_RECORD_KEYS,
  buildInstanceDetails,
  buildInstanceRecord,
  publicRecord,
  toCsv,
  type InstanceInputs,
} from './registry';
import { designationCovers, matchDesignation } from './designations';
import { statusView } from './statusView';

const NOW = new Date('2026-12-14T12:00:00Z');

function inputs(overrides: Partial<InstanceInputs> = {}): InstanceInputs {
  return {
    page: {
      slug: 'use/example',
      title: 'Example Galaxy',
      url: 'https://example.org',
      platforms: [
        { platform_group: 'public-server', platform_url: 'https://galaxy.example.org', platform_location: 'DE' },
      ],
      // Contact data on the page must never reach a public record
      ...({ contacts: [{ name: 'Jane Admin', email: 'jane@example.org', github: 'janeadmin' }] } as object),
      ...({ user_support: ['[Mail us](mailto:help@example.org)'] } as object),
      join_issue: 'https://github.com/galaxyproject/galaxy-hub/issues/4485',
      compliance: ['GDPR'],
    },
    status: {
      state: 'up',
      lastChecked: '2026-12-14T01:15:00Z',
      lastSuccess: '2026-12-14T01:15:00Z',
      currentRelease: true,
      disputeIssue: null,
    },
    domains: [{ release: { version_major: '26.1', version_minor: '2' } }],
    toolCount: 1234,
    genomeCount: 0,
    designation: { url: 'galaxy.example.org', operative: '1', tier: '1' },
    ...overrides,
  };
}

describe('statusView', () => {
  it('keeps showing icons when the last check is old; the data date shows the age', () => {
    const view = statusView(
      {
        state: 'up',
        lastChecked: '2026-12-01T00:00:00Z',
        lastSuccess: '2026-12-01T00:00:00Z',
        currentRelease: true,
        disputeIssue: null,
      },
      NOW
    );
    expect(view.showIcons).toBe(true);
    expect(view.currentRelease).toBe(true);
    expect(view.dataAgeDays).toBe(13);
    expect(view.stale).toBe(false);
  });

  it('marks data over 30 days old as stale while still showing the status', () => {
    const view = statusView(
      {
        state: 'checking',
        lastChecked: '2026-12-14T01:00:00Z',
        lastSuccess: '2026-10-01T00:00:00Z',
        currentRelease: null,
        disputeIssue: null,
      },
      NOW
    );
    expect(view.showIcons).toBe(true);
    expect(view.label).toBe('Being rechecked');
    expect(view.stale).toBe(true);
  });

  it('shows nothing for listings the update job does not track', () => {
    expect(statusView(null, NOW).showIcons).toBe(false);
  });
});

describe('buildInstanceRecord', () => {
  it('builds the public record with status, version, tier and counts', () => {
    const record = buildInstanceRecord(inputs(), NOW);
    expect(record).toMatchObject({
      slug: 'example',
      url: 'https://galaxy.example.org',
      hub_url: 'https://galaxyproject.org/use/example/',
      tier: '1',
      tier_label: 'Tier 1: UseGalaxy server',
      operative: true,
      status: 'up',
      status_shown: true,
      galaxy_version: '26.1.2',
      current_release: true,
      tool_count: 1234,
      genome_count: 0,
      data_stale: false,
    });
  });

  it('never publishes contact names, handles or emails', () => {
    const record = publicRecord(buildInstanceRecord(inputs(), NOW));
    const text = JSON.stringify(record) + toCsv([record], '2026-12-14T12:00:00Z');
    expect(text).not.toMatch(/Jane Admin|jane@example\.org|janeadmin|help@example\.org|mailto:/);
    for (const key of PUBLIC_RECORD_KEYS) expect(key).not.toMatch(FORBIDDEN_KEY_PATTERN);
    expect(Object.keys(record)).toEqual(PUBLIC_RECORD_KEYS);
  });

  it('keeps inactive instances in the record and marks them', () => {
    const record = buildInstanceRecord(
      inputs({ designation: { url: 'galaxy.example.org', operative: '0', tier: '3' } }),
      NOW
    );
    expect(record.operative).toBe(false);
  });

  it('reports an instance that is not checked without inventing a status', () => {
    const record = buildInstanceRecord(inputs({ status: null, domains: [], toolCount: null }), NOW);
    expect(record).toMatchObject({
      status: 'not_checked',
      status_shown: false,
      galaxy_version: null,
      current_release: false,
    });
  });
});

describe('buildInstanceDetails', () => {
  it('shows reported fields, including a zero count, without placeholders or contact data', () => {
    const rows = buildInstanceDetails(buildInstanceRecord(inputs({ status: null, domains: [], toolCount: null }), NOW));
    expect(rows.map((row) => row.key)).toEqual(['status', 'tier', 'operative', 'genomes', 'compliance', 'join_issue']);
    expect(rows.find((row) => row.key === 'genomes')?.value).toBe('0');
    expect(rows.find((row) => row.key === 'join_issue')?.href).toContain('/issues/4485');
    expect(rows.map((row) => row.value)).not.toContain('Not reported');
    expect(JSON.stringify(rows)).not.toMatch(/Jane Admin|jane@example\.org|janeadmin|@example\.org/);
  });

  it('omits the application row when no JOIN issue is reported', () => {
    const page = { ...inputs().page, join_issue: null, compliance: null };
    const rows = buildInstanceDetails(buildInstanceRecord(inputs({ page }), NOW));
    expect(rows.map((row) => row.key)).not.toContain('join_issue');
    expect(rows.map((row) => row.key)).not.toContain('usage');
  });
});

describe('toCsv', () => {
  it('quotes fields and neutralises spreadsheet formulas', () => {
    const record = buildInstanceRecord(
      inputs({ page: { ...inputs().page, title: '=HYPERLINK("x")', summary: 'a, "b"' } }),
      NOW
    );
    const csv = toCsv([record], '2026-12-14T12:00:00Z');
    const [header, row] = csv.trim().split('\r\n');
    expect(header.startsWith('generated_at,slug,title,')).toBe(true);
    expect(row).toContain(`"'=HYPERLINK(""x"")"`);
    expect(row).toContain('"a, ""b"""');
  });
});

describe('designation matching', () => {
  it('matches host and path prefix, longest path first', () => {
    expect(designationCovers('ab-openlab.csir.res.in/frog', 'http://ab-openlab.csir.res.in/frog/')).toBe(true);
    expect(designationCovers('ab-openlab.csir.res.in/frog', 'http://ab-openlab.csir.res.in/frogger')).toBe(false);
    expect(matchDesignation(['https://usegalaxy.eu'])?.tier).toBe('1');
    expect(matchDesignation(['http://ab-openlab.csir.res.in/frog/'])?.url).toBe('ab-openlab.csir.res.in/frog');
  });
});
