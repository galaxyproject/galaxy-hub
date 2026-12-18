# `/use/instances.json` and `/use/instances.csv`

Public registry of every Galaxy instance listed on [galaxyproject.org/use](https://galaxyproject.org/use/) (BRD-005, BRD-045).

| | |
|---|---|
| JSON | <https://galaxyproject.org/use/instances.json> |
| CSV | <https://galaxyproject.org/use/instances.csv> (same fields, one row per instance, `generated_at` first) |
| Schema version | `1.0.0` (in the file as `schema_version`) |
| Built by | `astro/src/pages/use/instances.json.ts` and `instances.csv.ts`, from `astro/src/utils/instances/registry.ts` |
| Refreshed | Every site build: nightly, and whenever the nightly update job's pull request is merged |
| Rules | [How server status icons work](https://galaxyproject.org/usegalaxy/status-methodology/) |

Both files include **every listed instance, including inactive ones** (`operative: false`). Search and filters on the Use page do not affect them.

**Never included:** names, GitHub handles or email addresses of instance staff, support mailboxes, or the PI-only dashboard fields (how many releases or days an instance is behind, flags, failure logs). Use `hub_url` for an instance's support links.

`/use/feed.json` is unchanged and kept for existing consumers.

## Top level (JSON)

| Field | Type | Notes |
|---|---|---|
| `schema_version` | string | Semantic version of this format. A breaking change raises the major number. |
| `generated_at` | string | ISO 8601 UTC time of the site build. |
| `docs` | string | This page. |
| `methodology` | string | The rules behind `status`, `current_release` and the tiers. |
| `count` | integer | Number of instances. |
| `instances` | array | One object per instance, sorted by title. |

## Instance fields

| Field | Type | Notes |
|---|---|---|
| `slug` | string | Folder name in `content/use/`. Stable ID. |
| `title` | string | Display name. |
| `url` | string or null | First `platform_url`, else the page `url`. |
| `hub_url` | string | The instance's Hub page. |
| `summary` | string or null | Markdown. |
| `scope` | string or null | `usegalaxy`, `general`, `domain`, `tool-publishing`, ... |
| `platform_groups` | string[] | `public-server`, `container`, `vm`, `academic-cloud`, `commercial-cloud`. |
| `country` | string or null | First `platform_location` (ISO code). |
| `tier` | string or null | From `content/usegalaxy/designations.csv`. |
| `tier_label` | string or null | For example `Tier 1: UseGalaxy server`. |
| `operative` | boolean | `false` only when `designations.csv` says `Operative=0`. |
| `in_designations` | boolean | Whether the instance has a row in `designations.csv`. |
| `status` | string | `up`, `checking`, `down`, `unknown` (no successful check recorded yet), or `not_checked` (not an instance the update job checks). |
| `status_label` | string | The wording shown on the Hub. |
| `status_shown` | boolean | Whether the Hub shows a status icon (false only for listings the update job does not check). Read it with `data_as_of`. |
| `last_checked` | string or null | ISO 8601 UTC time of the last check. |
| `data_as_of` | string or null | ISO 8601 UTC time of the last successful check. |
| `data_age_days` | integer or null | Days since `data_as_of`, at build time. |
| `data_stale` | boolean | `data_as_of` is more than 30 days old. |
| `galaxy_version` | string or null | Version reported at `/api/version`, for example `25.0.4.dev0`. |
| `current_release` | boolean | Positive-only "Current release" badge. `false` also means "unknown". |
| `tool_count` | integer or null | Distinct tool names. `null` when never updated. |
| `genome_count` | integer or null | Distinct reference genome names. `null` when never updated. |
| `join_issue` | string or null | UseGalaxy JOIN issue URL (front matter `join_issue`). |
| `access_policy` | string or null | Front matter `access_policy`. |
| `compliance` | string[] | Front matter `compliance`, for example `["GDPR"]`. |
| `status_page` | string or null | Front matter `status_page`. |
| `dispute_issue` | string or null | Issue URL while an icon is disputed. |

In the CSV, lists are joined with `; ` and booleans are `true`/`false`.

## Optional front matter on instance pages

These fields can be added to `content/use/<slug>/index.md` from the instance's JOIN issue. They are all optional; missing ones show as "Not reported".

```yaml
join_issue: "https://github.com/galaxyproject/galaxy-hub/issues/4485"
access_policy: "Free for everyone, registration required"
compliance:
  - "GDPR"
status_page: "https://status.example.org"
```

Do not add staff names, handles or emails. The JOIN issue link is the public record.
