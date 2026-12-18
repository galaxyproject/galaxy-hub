/**
 * Build-time glue: turns a platforms collection entry into a public instance record, using the
 * files written by the nightly update job, loaded by domains.ts, platformDatasets.ts and instances/status.ts.
 */
import type { CollectionEntry } from 'astro:content';
import { loadDomains } from '../domains';
import { loadReferenceNames, loadToolNames, hasReferences, hasTools } from '../platformDatasets';
import { loadStatus } from './status';
import { buildInstanceRecord, type PublicInstanceRecord, type InstancePageData } from './registry';

export function instanceRecordFor(
  platform: CollectionEntry<'platforms'>,
  now: Date = new Date()
): PublicInstanceRecord {
  const slug = platform.data.slug;
  return buildInstanceRecord(
    {
      page: platform.data as unknown as InstancePageData,
      status: loadStatus(slug),
      domains: loadDomains(slug),
      toolCount: hasTools(slug) ? loadToolNames(slug).length : null,
      genomeCount: hasReferences(slug) ? loadReferenceNames(slug).length : null,
    },
    now
  );
}

export function instanceRecords(
  platforms: CollectionEntry<'platforms'>[],
  now: Date = new Date()
): PublicInstanceRecord[] {
  return platforms
    .map((platform) => instanceRecordFor(platform, now))
    .sort((a, b) => a.title.toLowerCase().localeCompare(b.title.toLowerCase()) || a.slug.localeCompare(b.slug));
}
