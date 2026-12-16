/**
 * Full public data download at /use/instances.csv (BRD-045): every listed instance, including
 * non-operative ones, public fields only. Rebuilt with the site, which publishes nightly and on
 * every merge of the update job's pull request. Search and filters on /use/ do not affect it.
 */
import { getListedCollection } from '../../utils/content';
import { toCsv } from '../../utils/instances/registry';
import { instanceRecords } from '../../utils/instances/registryData';

export async function GET() {
  const now = new Date();
  const platforms = await getListedCollection('platforms');
  const csv = toCsv(instanceRecords(platforms, now), now.toISOString().replace(/\.\d{3}Z$/, 'Z'));
  return new Response(csv, {
    headers: {
      'Content-Type': 'text/csv; charset=utf-8',
      'Content-Disposition': 'attachment; filename="galaxy-instances.csv"',
    },
  });
}
