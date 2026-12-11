# Contributing to the Galaxy Community Hub

The [Galaxy Community Hub](https://galaxyproject.org/) is the community and documentation website for the Galaxy Project. The site is built with [Astro](https://astro.build/) and content is written in Markdown. Anyone can contribute through GitHub.

## Quick start

Content lives in the `/content/` directory. Most pages are an `index.md` file inside a directory whose path becomes the URL. News pages are the exception: they route by frontmatter `slug`, while the filesystem layout is just for organization:

| File path                                            | URL                                                    |
| :--------------------------------------------------- | :----------------------------------------------------- |
| `content/events/2025-10-20-galaxy-workshop/index.md` | `galaxyproject.org/events/2025-10-20-galaxy-workshop/` |
| `content/news/2025/2025-01-galaxy-update/index.md`   | `galaxyproject.org/news/2025-01-galaxy-update/`        |

### Editing an existing page

The easiest way is to use the "Edit on Github" link near the bottom of any Hub page. This takes you to the source file in GitHub where you can edit it directly and submit a pull request.

### Creating a new page

In the GitHub web interface, navigate to the appropriate directory under `/content/` and click "Add file" → "Create new file". For news items, create the year bucket first, then add `your-page-name/index.md` inside it (for example `content/news/2026/2026-03-05-my-news-item/index.md`; news folders start with the date). GitHub will create the directory for you.

**News and events**: the easiest way is the [post creator](https://galaxyproject.org/hub/contributing/new/). Fill in the form and it opens the file on GitHub with the right folder and metadata. You can also copy a [template](#news-and-event-templates).

**Directory naming rules**: Use lowercase letters, numbers, and hyphens. The directory name becomes the URL slug.

```
community/galaxy-south-africa/     ✓
community/GalaxySouthAfrica/       ✗  (camelCase)
events/2025-05-06-spoc_meet/       ✗  (underscore)
```

A CI lint check enforces these rules on every PR. If your directory name doesn't match, the check will fail and tell you what to rename.

**What gets normalized automatically**: If a legacy directory has camelCase or underscores, the build normalizes it — `GalaxySouthAfrica` becomes `galaxy-south-africa`, `spoc_meet` becomes `spoc-meet`. Redirects are generated from the old name.

**Letters next to numbers are fine as-is**: `gcc2026`, `pag31`, `lkj34` are all valid and won't be split. You can also write `gcc-2026` if you prefer — it's your choice. The normalizer does not insert or remove hyphens at letter-digit boundaries.

**Date-prefixed directories** (like `2025-10-15-my-event`) keep the date prefix unchanged; only the part after the date is normalized.

**Asset file naming**: Name new images and other asset files (`.png`, `.jpg`, `.pdf`, ...) in lowercase — `keynote.jpg`, not `Keynote.jpg`. Two files whose paths differ only in case (`Keynote.jpg` and `keynote.jpg`) collide on macOS and Windows, where only one lands in the working tree and git reports a phantom modification. The content lint fails on any such case-only collision, and on newly added asset files with uppercase names. Existing uppercase files are left alone.

## Writing content

### Frontmatter

Each file starts with YAML metadata between `---` markers:

```yaml
---
title: "My Page Title"
---
```

Common fields:

| Field        | Used in      | Description                                        |
| :----------- | :----------- | :------------------------------------------------- |
| `title`      | All pages    | Page title (required)                              |
| `date`       | News, events | Publication or start date in `'YYYY-MM-DD'` format |
| `tease`      | News, events | Short description shown in listings                |
| `tags`       | All pages    | Array of tags, e.g. `[training, webinar]`          |
| `autotoc`    | All pages    | Show table of contents (default: true)             |
| `components` | All pages    | Set to `true` to enable interactive components     |

Events have additional fields:

| Field       | Description                                          |
| :---------- | :--------------------------------------------------- |
| `end`       | Last day of a multi-day event, in `'YYYY-MM-DD'` format |
| `continent` | Two-letter code: AF, AS, AU, EU, GL, NA, SA          |
| `location`  | Object with `name:` and optional `url:`              |
| `contact`   | Event contact information                            |
| `subsites`  | Array of subsites to display on, e.g. `[all]` or `[eu]` |

`all` and `global` are different. Use `all` to show a news item or event on every subsite feed. Use `global` for the root/global site only. A post tagged only with `global` will not appear on `/eu/`, `/fr/`, or other regional subsite feeds.

### News and event templates

Copy one of these, then change or delete each line. Tags must be in [`TAGS.yaml`](content/TAGS.yaml) and subsites in [`SUBSITES.yaml`](content/SUBSITES.yaml). People and funders come from the GTN files (see [Contributions metadata](#contributions-metadata-and-hall-of-fame-recognition)). The checks on your pull request say if one is missing. Keep the quotes around text and dates.

News, saved as `content/news/YYYY/YYYY-MM-DD-short-name/index.md`:

```yaml
---
title: 'Your title'
date: 'YYYY-MM-DD'
tease: 'One or two plain sentences for lists and social media.'
tags: [training]
subsites: [global]          # see "Subsites and main_subsite" below
main_subsite: global        # optional, one of your subsites
contributions:
  authorship:
    - your-github-username
  funding:                  # optional
    - deNBI
---

Your text in Markdown.
```

Event, saved as `content/events/YYYY-MM-DD-short-name/index.md`:

```yaml
---
title: 'Your event'
date: 'YYYY-MM-DD'          # first day
end: 'YYYY-MM-DD'           # last day; delete for a one-day event
tease: 'One or two plain sentences for lists and social media.'
continent: EU               # AF, AS, AU, EU, GL (online), NA or SA
location:
  name: 'City, Country'     # or 'Online'
contact: 'Name or email'
external_url: 'https://…'   # only if the event has its own website
tags: [training]
subsites: [global]
contributions:
  organisers:
    - your-github-username
---

What the event is about, in Markdown.
```

### Subsites and `main_subsite` in news and events

These two fields are easy to copy from an older item without realizing what they do. `subsites` decides which **subsite listings** show your item — for example `galaxyproject.org/eu/news/` or `/freiburg/events/`. The main `/news/` and `/events/` pages list every published item, so `subsites` never hides anything from the main site.

| `subsites`              | Item appears on                                                                                                        |
| :---------------------- | :--------------------------------------------------------------------------------------------------------------------- |
| *(omitted)*             | main `/news/` or `/events/` page only                                                                                  |
| `[global]`              | same as omitting subsites, but handled differently by feed consumers (see below)                                       |
| `[all]`                 | main news/events page and all subpages                                                                                 |
| `[all-eu]`              | main news/events page and the EU group of subpages: Europe, Freiburg, VIB (Belgium), Pasteur, ELIXIR-IT, ELIXIR-FR/IFB |
| `[eu, freiburg]`, etc.  | main news/events page and the specific news/events subpages                                                            |

Valid ids are listed in [`content/SUBSITES.yaml`](content/SUBSITES.yaml) — pick the values that match where your item belongs instead of copying them from an older item.

`main_subsite` does not affect where an item appears on the Hub, but is published to the Hub's news and events feeds.
The behavior of consumers of these feeds — most notably the Galaxy Social Assistant (see Social media below) — can be influenced by setting `main_subsite`.

**Social media**: the [galaxy-social-assistant](https://github.com/usegalaxy-eu/galaxy-social-assistant) reads the `/news/feed.json` and `/events/feed.json` feeds and posts news from the last 30 days and upcoming events to the project's social channels based on these fields.

For the exact rules of dispatching to different social media channels, see the project's [config file](https://github.com/usegalaxy-eu/galaxy-social-assistant/blob/main/config.yml).

As general rules, the Social Assistant will:

- give precedence to `main_subsite`, if it knows how to handle its value, over `subsites`.
- **ignore** items that specify neither `subsites` nor `main_subsite`.

This makes it possible to fine-tune the reach of items on social media.
One consequence of this behavior is that if you want your item to appear only on the main `/news/` and `/events/` pages on the Hub, but *also* on global social media channels, use `subsites: [global]` explicitly instead of omitting `subsites`.

### Markdown

Content is written in standard [GitHub Flavored Markdown](https://guides.github.com/features/mastering-markdown/). Prefer Markdown over raw HTML whenever possible — it's easier to maintain and renders more consistently.

### Images

Place images in the same directory as your `index.md` and reference them with relative paths:

```markdown
![Screenshot](./screenshot.png)
```

For images shared across pages, use `/images/...` paths (these are served from `content/images/`). Example: `/images/logos/galaxy_project_logo.jpg`.

Save photos as JPEG, at most 2000 px on the long edge and under 1 MB; PR checks warn above 1 MB or 2500 px and fail above 5 MB.

Tweets are not embedded. To show a post from X (Twitter), add a screenshot of it as an image, with the author and post text as alt text (see [Markdown tips](https://galaxyproject.org/hub/contributing/markdown/)).

### Contributions metadata and Hall of Fame recognition

For news and event posts, credit organisers and supporters in frontmatter using `contributions`:

```yaml
---
title: "My Event"
date: 2026-03-05
contributions:
  organisers:
    - bgruening
    - deNBI
  funding:
    - deNBI         # organisation
    - elixir-europe # organisation
    - eosc-life     # grant
    - edctp-eu      # grant
---
```

- `contributions.organisers` supports contributor and organisation IDs
- `contributions.funding` supports organisation and grant IDs, and can include multiple funders
- IDs should come from [`CONTRIBUTORS.yaml`](https://github.com/galaxyproject/training-material/blob/main/CONTRIBUTORS.yaml), [`ORGANISATIONS.yaml`](https://github.com/galaxyproject/training-material/blob/main/ORGANISATIONS.yaml), and [`GRANTS.yaml`](https://github.com/galaxyproject/training-material/blob/main/GRANTS.yaml) shared with the [GTN](https://training.galaxyproject.org/), please edit them directly in the GTN repository.

This metadata is used to build recognition on the Hub, including `/hall-of-fame/` listings and each profile's attributed news/event contributions.

### Using components

The Hub provides interactive components like icons, video embeds, and social media embeds. To use them, add `components: true` to your frontmatter:

```yaml
---
title: "My Page"
components: true
---

Check out this tool: <Icon name="laptop" />

<VegaEmbed spec="chart.json" />
```

Available components: `Icon`, `VegaEmbed`, `Mastodon`, `VideoPlayer`, `Carousel`, `Flickr`, `Supporters`, `Contacts`, `MarkdownEmbed`, `CalendarEmbed`, `Insert`.

**Important**: Files with `components: true` are processed as MDX, which means a few things that work in regular Markdown need different syntax:

- Use `{/* comment */}` instead of `<!-- comment -->`
- Avoid bare `<>` (use `&lt;&gt;`)
- Escape angle brackets before numbers like `<500` (use `&lt;500`)

The `content:lint` check will catch files where `components: true` is missing or unnecessary.

## Running locally

For previewing changes beyond what GitHub's preview offers:

```bash
git clone https://github.com/your-username/galaxy-hub.git
cd galaxy-hub
make dev
```

This starts a dev server at http://localhost:4321 with hot reload. See [astro/README.md](astro/README.md) for build, test, and lint commands.

Before opening a PR, run:

```bash
make content-lint
make validate-metadata
```

**Note**: The dev server is case-insensitive for URLs but production is case-sensitive. Always use lowercase URLs.

## Submitting changes

1. Fork the repository and create a branch
2. Make your changes
3. Submit a pull request with a description of what you changed and why

After a PR or two, maintainers will add you to the Editors group so you can commit directly.

## License

The [content](content/) of the Galaxy Hub is licensed under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0). The code is licensed under the [MIT License](LICENSE.md).
