/**
 * Public instance registry at /use/instances.json (BRD-005). Versioned schema, documented in
 * doc/use-instances-json.md. Public fields only: no contacts, no PI-only dashboard fields.
 * /use/feed.json stays as it is for existing consumers.
 */
import { getListedCollection } from '../../utils/content';
import { INSTANCES_DOCS_URL, INSTANCES_SCHEMA_VERSION, publicRecord } from '../../utils/instances/registry';
import { instanceRecords } from '../../utils/instances/registryData';
import { INSTANCE_METHODOLOGY_URL } from '../../utils/instances/statusView';

export async function GET() {
  const now = new Date();
  const platforms = await getListedCollection('platforms');
  const instances = instanceRecords(platforms, now).map(publicRecord);
  const body = {
    schema_version: INSTANCES_SCHEMA_VERSION,
    generated_at: now.toISOString().replace(/\.\d{3}Z$/, 'Z'),
    docs: INSTANCES_DOCS_URL,
    methodology: `https://galaxyproject.org${INSTANCE_METHODOLOGY_URL}`,
    count: instances.length,
    instances,
  };
  return new Response(JSON.stringify(body, null, 2), {
    headers: { 'Content-Type': 'application/json' },
  });
}
