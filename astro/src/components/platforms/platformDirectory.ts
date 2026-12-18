import type { PublicStatus } from '@/utils/instances/statusView';

export interface Platform {
  slug: string;
  title: string;
  url?: string | null;
  scope?: string | null;
  summary?: string | null;
  /** Summary rendered to HTML at build time. */
  summaryHtml?: string;
  platforms?:
    | {
        platform_group?: string | null;
        platform_location?: string | null;
        platform_text?: string | null;
      }[]
    | null;
  image?: string | null;
  /** From designations.csv; false only for Operative=0. */
  operative?: boolean;
  tier?: string | null;
  tierLabel?: string | null;
  galaxyVersion?: string | null;
  /** From the nightly update job (status.yml); null when the listing is not checked. */
  status?: PublicStatus | null;
}

export const platformGroupLabels: Record<string, string> = {
  'public-server': 'Public Server',
  'academic-cloud': 'Academic Cloud',
  'commercial-cloud': 'Commercial Cloud',
  container: 'Container',
  vm: 'Virtual Machine',
};
