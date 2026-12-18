# Use page instance update

Collects data from every Galaxy instance listed on [/use/](https://galaxyproject.org/use/) and saves it next to
each instance page in `content/use/<slug>/`. Runs nightly in `.github/workflows/update-use-instances.yml`, and the
same way on a laptop.

`content/usegalaxy/designations.csv` is only read (for tier and operative status). This code never modifies it.

## Install

```bash
pip install -r scripts/update_instances/requirements.txt
# or
conda env create -f scripts/update_instances/environment.yml && conda activate galaxy-hub-update-instances
```

## Run

```bash
python scripts/update_instances/update_instances.py                       # all operative instances, all steps
python scripts/update_instances/update_instances.py --range 6:169         # folders 6 to 169 in sorted order
python scripts/update_instances/update_instances.py --only usegalaxy-eu   # one or more folders
python scripts/update_instances/update_instances.py --steps tools         # one step (domains, tools, references, status)
python scripts/update_instances/update_instances.py --report-dir /tmp/report   # run evidence files
python scripts/update_instances/update_instances.py --help                # every option
```

`--galaxy-hub-path` defaults to the checkout the script is in.

## Files

| Module | Purpose |
|---|---|
| `update_instances.py` | Entry point: runs the steps for each instance |
| `api_requests.py` | Galaxy API requests (`/api/version`, `/api/tools`, `/api/genomes`), DNS, IP geolocation |
| `status.py` | `status.yml`: smoothing, grace period, failure log |
| `designations.py` | Reads `designations.csv` (read-only) |
| `common.py` | Shared helpers and the Galaxy release ("Current release") rule |
| `yaml_format.py` | Writes YAML in the Hub's existing layout |

## What it writes

| File | Structure | Notes |
|---|---|---|
| `tools.yml` | unchanged | Only rewritten from an instance that answered. |
| `references.yml` | unchanged | Same. |
| `domains.yml` | unchanged | `response` holds the real status code and timing. Geolocation is looked up only when the IP changes. |
| `status.yml` | **new** | Last checked/success, failure count, public status after smoothing and grace, transitions and a failure log (evidence). |

An instance that fails never fails the run and never loses its last good data. The rules are on the
[methodology page](https://galaxyproject.org/usegalaxy/status-methodology/) and in `status.py` / `common.py`.

## Current release and failed version checks

The updater reads published Galaxy releases from GitHub and selects the highest stable `X.Y.Z` tag.
Drafts, pre-releases and tags that are not stable versions are ignored. A server is marked current
only when its reported `X.Y` release line matches that tag's `X.Y` line. Patch differences are allowed.

A failed `/api/version` request, including HTTP 404 or an invalid version response, leaves the last
valid version in `domains.yml` unchanged. The nightly run still evaluates that stored version against
the latest stable release, so a badge can change when a new release line is published while a server
is down. If GitHub's release list is unavailable, the previous badge is retained.

## Limits on instance answers

Instances send data we do not control, and a lapsed instance domain can be re-registered by anyone.
So every answer is limited before anything is written:

| Limit | Value | When exceeded |
|---|---|---|
| Total time per request, body included (`--timeout`, `--tools-timeout`) | 30 s, 180 s for `/api/tools` | Step fails, last good file kept |
| Answer size (`MAX_RESPONSE_BYTES`, `MAX_TOOLS_RESPONSE_BYTES` in `common.py`) | 10 MB, 50 MB for `/api/tools` | Step fails, last good file kept |
| Number of tools / genomes (`MAX_TOOLS`, `MAX_GENOMES` in `api_requests.py`) | 25,000 each | Step fails, last good file kept |
| Text length (tool name, version, link, description, genome name, Galaxy version) | 300 / 100 / 2,000 / 1,000 / 300 / 100 characters | Text is cut, ending in "…" |

From `/api/version` only `version_major` and `version_minor` are kept. The `IPINFO_API_KEY` is sent in a
request header, never in the URL, so it cannot appear in error messages or in the run log artifact.

## Tests

```bash
python -m unittest discover -s scripts -p 'test_update_instances.py'
```
