---
title: "How server status icons work"
tease: "The rules, data sources and refresh rates behind the status icons on the Use Galaxy page."
draft: true
methodology_version: "0.5-draft"
---

<div class="alert alert-warning" role="alert">

**Draft for review (version 0.5-draft, December 2026).** These rules still need to be agreed with the UseGalaxy admins under the UseGalaxy charter before the icons launch. Changes to this page are recorded in its [page history](https://github.com/galaxyproject/galaxy-hub/commits/main/content/usegalaxy/status-methodology/index.md).

</div>

The [Use Galaxy](/use/) page shows a few small icons on each server card and a **Server details** block on each server's own page. This page explains what each one means, where the data comes from, and how often it is refreshed.

All icons are computed automatically. None are entered by hand.

## Reading a server card

The icons sit together at the bottom of each card, just above the server's web address and location:

| On the card | Example | Hover over it to see |
|---|---|---|
| Status | ✓ Online | What the status means and the date and time (UTC) of the last check |
| Galaxy version | 25.0 | The Galaxy version. A blue check mark before it means a [current release](#current-release); other versions have a plain tag icon. |
| Tier | T1 | The tier and its name, for example "Tier 1: UseGalaxy server" |

The card shows the server's web address and location beneath the indicators. The "Data as of" date is in **Server details** on each server's page. A card has no icons when the server is not checked automatically and has no tier.

## Where the data comes from

A scheduled job, the **nightly update**, runs every night at about 01:15 UTC. It is the script `scripts/update_instances/update_instances.py` in the [galaxy-hub repository](https://github.com/galaxyproject/galaxy-hub), run by the workflow `.github/workflows/update-use-instances.yml`. For every operative server listed on the Use page it calls three public Galaxy API endpoints:

| Endpoint | Used for |
|---|---|
| `/api/version` | Status check, response time and Galaxy version |
| `/api/tools` | Installed tools |
| `/api/genomes` | Reference genomes |

Results are saved next to each server's page in `content/use/<server>/`, in `tools.yml`, `references.yml`, `domains.yml` and `status.yml`, and published when the nightly update pull request is merged. Tier and operative status come from [`content/usegalaxy/designations.csv`](https://github.com/galaxyproject/galaxy-hub/blob/main/content/usegalaxy/designations.csv).

A server that fails a check never loses its last good data. Its version, tools, genomes and location stay as they were until a later check succeeds. A 404 or a response without a valid Galaxy version counts as a failed check.

## Status

| Icon | Rule |
|---|---|
| **Online** | The server answered the last nightly check of `/api/version`. |
| **Being rechecked** | The server did not answer a recent check. Nothing else changes yet. It is checked again every night. |
| **Not responding** | The server failed **3 nightly checks in a row**, and has stayed that way for a **7-day grace period**. |
| *(no icon)* | The listing is not a server the nightly update checks (for example a container or a cloud image). |

- One failed check never changes the icon to "Not responding".
- A server that answers again shows **Online** at the next check. Good news needs no grace period.
- The time of the last check is shown in **Server details**.
- Every failed check is recorded with its date, time and error in the server's `status.yml`, so there is evidence for every change.

## Data as of

"Data as of" is the date of the last **successful** check. The tools, genomes and version shown were collected on that date.

- **Server details** shows the last successful check date; the card omits it to keep the footer readable.
- Data more than **30 days old** is marked as old on the detail page.
- Icons are never hidden because of their age. If nightly checks stop, the detail-page date stops advancing.

## Current release

The Galaxy version shown on each card and details page is the last valid one the server reported at `/api/version`. An error, 404, or invalid version does not replace it; the server's status still reflects the failed check.

The **current release** mark is positive only: a blue check mark before the version on the card, and "(current release)" after the version in **Server details**. A server without it shows a plain tag icon and is not marked in any other way. Tick **Current release only** on the Use page to list just these servers.

The official reference is the newest **published stable GitHub release tag** in the [Galaxy release list](https://github.com/galaxyproject/galaxy/releases). Drafts, pre-releases and tags other than stable `X.Y.Z` versions are excluded. The server qualifies only when its `X.Y` release line matches that tag's `X.Y` line. Patch differences within the line are allowed; a server one release line behind, or running a preview of the next line, does not qualify.

When a server does not answer, the nightly update compares its last stored version with the latest stable tag, so its mark can change if the official release line advances. If GitHub's release list is unavailable, the previous mark is retained until a later update can check it.

## Tier and designation

The tier comes from `designations.csv`. Tier 1 servers are the UseGalaxy servers. Names for the other tiers will be added once the UseGalaxy admins agree them. Until then they show as "Tier 2", "Tier 3" and so on.

## Operative

The Use page directory shows every listed server by default, including servers marked `Operative = 0` in `designations.csv`. Turn on **Active servers only** to limit the list to active servers. The map shows only operative servers. The [full data download](/use/instances.csv) always includes every listing. Servers that are not in `designations.csv` count as operative.

## Tool and genome counts

Counts are the number of distinct tool names and reference genome names the server listed at its last successful check. A tool installed in several versions counts once.

## Disputing an icon

If you run a server and think an icon is wrong, open an issue in the [galaxy-hub repository](https://github.com/galaxyproject/galaxy-hub/issues/new) naming the server and the icon. While it is being reviewed, the server's details link to that issue. Maintainers record the issue by adding this block to the server's `status.yml`, which the nightly update keeps:

```yaml
dispute:
    issue: https://github.com/galaxyproject/galaxy-hub/issues/<number>
```

## Open data

- [`/use/instances.json`](/use/instances.json): every listed server with the public fields above, in a versioned format ([schema](https://github.com/galaxyproject/galaxy-hub/blob/main/doc/use-instances-json.md)).
- [`/use/instances.csv`](/use/instances.csv): the same data as a spreadsheet, rebuilt every day.

Neither file contains names, GitHub handles or email addresses of server staff.

## Change history

| Version | Date | Change |
|---|---|---|
| 0.5-draft | December 2026 | The directory now shows all listed servers by default; the Active servers only filter starts off. The map remains limited to operative servers. |
| 0.4-draft | December 2026 | Current release now means the same release line as the newest published stable GitHub tag. Invalid or failed version checks retain the last valid version; a failed check still uses that version when recalculating the mark. Updated the Active servers filter wording. |
| 0.3-draft | December 2026 | Removed "Data as of" from cards while retaining it on detail pages. Clarified that card status tooltips report the last check time. |
| 0.2-draft | December 2026 | Card icons are grouped in one badge bar in the card footer, with tooltips that give the full time stamp in UTC. Added the "Current release only" filter. |
| 0.1-draft | December 2026 | First draft for review by the UseGalaxy admins. |
