---
title: "This Galactic Life"
tease: "Meet Sam (.sam) and Bam (.bam)—the unplanned children of a bad marriage between genomics data formats, co-hosting This Galactic Life from Galaxy Studio Set A."
subsites: [all]
autotoc: false
skip_title_render: true
full_bleed: true
og_image: /images/this-galactic-life/bio_studio_hero.png
---

<style>
.tgl-wrap {
  --tgl-dark: var(--color-galaxy-dark, #2c3143);
  --tgl-deep: #0b0f19;
  --tgl-primary: var(--color-galaxy-primary, #25537b);
  --tgl-blue: #4e98d5;
  --tgl-blue-bright: #7cc4fa;
  --tgl-gold: var(--color-galaxy-gold, #ffd700);
  --tgl-yellow: #fee225;
  --tgl-bleep: #ff4c4c;
  --tgl-light: var(--color-light-bg, #edf4fa);
  --tgl-grey: var(--color-galaxy-grey, #58585a);
  margin: -1.5rem -1.5rem 0;
}
@media (min-width: 640px) {
  .tgl-wrap {
    margin: -1.5rem -2rem 0;
  }
}
.prose .tgl-wrap :is(h1, h2, h3, h4, p, ul, li, figure, img, pre) {
  margin-top: 0;
  margin-bottom: 0;
}
.tgl-broadcast-bar {
  background: #080b12;
  border-bottom: 2px solid rgba(78, 152, 213, 0.45);
  padding: 0.65rem 1.5rem;
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  justify-content: space-between;
  align-items: center;
  font-size: 0.82rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #cbd5e1;
}
.tgl-show-id {
  display: inline-flex;
  align-items: center;
  gap: 0.65rem;
  font-weight: 700;
  color: var(--tgl-blue-bright);
}
.tgl-on-air-dot {
  width: 10px;
  height: 10px;
  border-radius: 999px;
  background: var(--tgl-bleep);
  box-shadow: 0 0 10px var(--tgl-bleep);
  display: inline-block;
}
.tgl-spec-tag {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.78rem;
  color: var(--tgl-yellow);
  background: rgba(254, 226, 37, 0.1);
  border: 1px solid rgba(254, 226, 37, 0.35);
  padding: 0.18rem 0.6rem;
  border-radius: 0.25rem;
  text-transform: none;
  letter-spacing: 0.02em;
}
.tgl-hero {
  position: relative;
  color: #eef3fa;
  background-color: var(--tgl-deep);
  background-image:
    radial-gradient(circle at 18% 15%, rgba(78, 152, 213, 0.22), transparent 42%),
    radial-gradient(circle at 82% 18%, rgba(254, 226, 37, 0.18), transparent 42%),
    linear-gradient(180deg, rgba(10, 14, 24, 0.72) 0%, rgba(12, 17, 29, 0.82) 55%, rgba(10, 14, 24, 0.92) 100%),
    url('/images/this-galactic-life/studio_wall_tile.png');
  background-size: auto, auto, auto, 720px auto;
  background-position: center;
  border-bottom: 3px solid var(--tgl-gold);
  padding: 3.25rem 1.5rem 3.5rem;
}
@media (min-width: 640px) {
  .tgl-hero {
    padding: 4rem 2.5rem 4rem;
  }
}
.tgl-container {
  max-width: 72rem;
  margin: 0 auto;
}
.tgl-hero-head {
  text-align: center;
  max-width: 56rem;
  margin: 0 auto 2.25rem;
}
.tgl-eyebrow {
  display: inline-block;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-size: 0.82rem;
  padding: 0.35rem 1rem;
  border-radius: 999px;
  background: linear-gradient(90deg, rgba(78, 152, 213, 0.3), rgba(254, 226, 37, 0.25));
  border: 1px solid rgba(255, 255, 255, 0.28);
  color: #fff;
  margin-bottom: 1rem;
}
.prose .tgl-wrap .tgl-title {
  margin: 0 0 0.5rem;
  padding: 0;
  border: 0;
  font-size: clamp(2.6rem, 5.5vw, 4.35rem);
  font-weight: 700;
  line-height: 1.05;
  letter-spacing: -0.02em;
  color: #ffffff;
  text-shadow: 0 6px 28px rgba(0, 0, 0, 0.9);
}
.tgl-title-hosts {
  display: block;
  margin-top: 0.45rem;
  font-size: clamp(1.5rem, 3.2vw, 2.35rem);
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #e2e8f0;
}
.tgl-sam-tint {
  color: var(--tgl-blue-bright);
}
.tgl-bam-tint {
  color: var(--tgl-yellow);
}
.prose .tgl-wrap .tgl-subtitle {
  margin: 1.1rem auto 0;
  font-size: 1.18rem;
  line-height: 1.65;
  color: #dbeafe;
}
.tgl-subtitle strong {
  color: #fff;
}
.tgl-bleep {
  display: inline-block;
  background: #c81e1e;
  color: #fff;
  font-weight: 700;
  font-size: 0.76rem;
  padding: 0.1rem 0.45rem;
  border-radius: 0.25rem;
  letter-spacing: 0.06em;
  vertical-align: middle;
  text-transform: uppercase;
}
.tgl-hero-nav {
  margin-top: 1.5rem;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 0.6rem;
}
.prose .tgl-wrap a.tgl-pill-link {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.45rem 0.95rem;
  border-radius: 999px;
  background: rgba(11, 18, 32, 0.78);
  border: 1px solid rgba(124, 196, 250, 0.45);
  color: #e2e8f0;
  font-size: 0.84rem;
  font-weight: 700;
  text-decoration: none;
  transition: all 0.15s ease;
}
.prose .tgl-wrap a.tgl-pill-link:hover {
  border-color: var(--tgl-gold);
  color: var(--tgl-gold);
  text-decoration: none;
}
.prose .tgl-wrap a.tgl-pill-link--gold {
  background: var(--tgl-gold);
  border-color: var(--tgl-gold);
  color: var(--tgl-dark);
}
.prose .tgl-wrap a.tgl-pill-link--gold:hover {
  background: #e0ba00;
  border-color: #e0ba00;
  color: var(--tgl-dark);
}
.tgl-stage-panel {
  background: rgba(13, 18, 29, 0.92);
  border: 2px solid rgba(78, 152, 213, 0.55);
  border-radius: 1rem;
  overflow: hidden;
  box-shadow: 0 24px 60px rgba(0, 0, 0, 0.75);
  backdrop-filter: blur(8px);
}
.tgl-stage-grid {
  display: grid;
  grid-template-columns: 1fr;
}
@media (min-width: 960px) {
  .tgl-stage-grid {
    grid-template-columns: 1.3fr 1fr;
    align-items: stretch;
  }
}
.tgl-stage-media {
  position: relative;
  background: #05070b;
  min-height: 280px;
}
.prose .tgl-wrap .tgl-stage-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  margin: 0;
  border-radius: 0;
}
.tgl-stage-pill {
  position: absolute;
  bottom: 12px;
  left: 12px;
  right: 12px;
  background: rgba(8, 12, 20, 0.9);
  border: 1px solid rgba(255, 255, 255, 0.18);
  border-left: 4px solid var(--tgl-gold);
  padding: 0.5rem 0.85rem;
  border-radius: 0.5rem;
  font-size: 0.8rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #fff;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 0.5rem;
}
.tgl-stage-copy {
  padding: 2rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
  border-top: 1px solid rgba(255, 255, 255, 0.12);
}
@media (min-width: 960px) {
  .tgl-stage-copy {
    border-top: 0;
    border-left: 1px solid rgba(255, 255, 255, 0.12);
  }
}
.prose .tgl-wrap .tgl-stage-copy h2 {
  margin: 0 0 0.75rem;
  font-size: 1.55rem;
  font-weight: 700;
  color: var(--tgl-gold);
  border: 0;
  padding: 0;
}
.prose .tgl-wrap .tgl-stage-copy p {
  margin: 0 0 1rem;
  color: #cbd5e1;
  font-size: 1rem;
  line-height: 1.65;
}
.tgl-quote-callout {
  background: rgba(255, 255, 255, 0.06);
  border-left: 4px solid var(--tgl-blue);
  padding: 0.85rem 1.1rem;
  border-radius: 0 0.5rem 0.5rem 0;
  font-style: italic;
  color: #f8fafc;
  font-size: 0.96rem;
  line-height: 1.55;
}
.tgl-quote-attr {
  margin-top: 0.4rem;
  font-style: normal;
  font-weight: 700;
  font-size: 0.78rem;
  color: var(--tgl-blue-bright);
  text-transform: uppercase;
  letter-spacing: 0.06em;
}
.tgl-story-banner {
  margin-top: 1.75rem;
  background: linear-gradient(90deg, rgba(37, 83, 123, 0.42), rgba(11, 18, 32, 0.92));
  border: 1px solid rgba(255, 215, 0, 0.45);
  border-left: 4px solid var(--tgl-gold);
  border-radius: 0.85rem;
  padding: 1.25rem 1.5rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}
.prose .tgl-wrap .tgl-story-banner p {
  margin: 0;
  font-size: 1.02rem;
  line-height: 1.55;
  color: #f1f5f9;
  max-width: 44rem;
}
.tgl-story-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.65rem;
}
.tgl-band {
  padding: 3.5rem 1.5rem;
  background: var(--tgl-light);
}
@media (min-width: 640px) {
  .tgl-band {
    padding: 4rem 2.5rem;
  }
}
.tgl-band--white {
  background: #fff;
}
.tgl-band--symperc {
  color: #eef3fa;
  background-color: var(--tgl-deep);
  background-image:
    linear-gradient(180deg, rgba(11, 15, 25, 0.82) 0%, rgba(15, 21, 35, 0.78) 50%, rgba(11, 15, 25, 0.86) 100%),
    url('/images/this-galactic-life/studio_wall_tile.png');
  background-size: auto, 680px auto;
  border-top: 2px solid rgba(78, 152, 213, 0.4);
  border-bottom: 2px solid rgba(254, 226, 37, 0.4);
}
.tgl-sec-head {
  display: flex;
  align-items: center;
  gap: 1rem;
  margin-bottom: 1.75rem;
}
.tgl-sec-badge {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.8rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 0.25rem 0.65rem;
  border-radius: 0.35rem;
  background: var(--tgl-primary);
  color: #fff;
  flex-shrink: 0;
}
.tgl-band--symperc .tgl-sec-badge {
  background: rgba(254, 226, 37, 0.16);
  color: var(--tgl-yellow);
  border: 1px solid rgba(254, 226, 37, 0.45);
}
.prose .tgl-wrap .tgl-sec-title {
  margin: 0;
  padding: 0;
  border: 0;
  font-size: clamp(1.5rem, 3vw, 2rem);
  font-weight: 700;
  color: var(--tgl-dark);
}
.prose .tgl-wrap .tgl-band--symperc .tgl-sec-title {
  color: #ffffff;
}
.tgl-sec-rule {
  height: 2px;
  flex: 1;
  background: linear-gradient(90deg, var(--tgl-primary), var(--tgl-gold), transparent);
}
.tgl-origin-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2rem;
  align-items: start;
}
@media (min-width: 980px) {
  .tgl-origin-grid {
    grid-template-columns: 1.15fr 0.85fr;
  }
}
.tgl-lore-box {
  background: #fff;
  border: 1px solid #dbe4f0;
  border-left: 4px solid var(--tgl-primary);
  border-radius: 0.75rem;
  padding: 2rem;
  box-shadow: 0 4px 16px rgba(44, 49, 67, 0.06);
}
.prose .tgl-wrap .tgl-lore-box h3 {
  margin: 0 0 0.85rem;
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--tgl-dark);
}
.prose .tgl-wrap .tgl-lore-box p {
  margin: 0 0 1rem;
  color: #334155;
  font-size: 1.02rem;
  line-height: 1.68;
}
.prose .tgl-wrap .tgl-lore-box p:last-child {
  margin-bottom: 0;
}
.tgl-code {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.86em;
  padding: 0.14rem 0.42rem;
  border-radius: 0.25rem;
  background: #e2e8f0;
  color: #0f172a;
  font-weight: 600;
}
.tgl-code--dark {
  background: rgba(255, 255, 255, 0.12);
  color: var(--tgl-yellow);
}
.tgl-lineage-stack {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}
.tgl-tree-box {
  background: var(--tgl-dark);
  color: #fff;
  border-radius: 0.75rem;
  padding: 1.35rem 1.5rem;
  border: 1px solid rgba(255, 215, 0, 0.35);
  box-shadow: 0 10px 28px rgba(15, 23, 42, 0.18);
}
.tgl-tree-title {
  font-size: 0.82rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--tgl-gold);
  margin-bottom: 0.85rem;
}
.tgl-tree-diagram {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: 0.65rem;
  align-items: center;
  text-align: center;
}
.tgl-tree-node {
  padding: 0.75rem 0.6rem;
  border-radius: 0.5rem;
  background: rgba(255, 255, 255, 0.06);
}
.tgl-tree-node--sam {
  border: 1px solid var(--tgl-blue);
}
.tgl-tree-node--bam {
  border: 1px solid var(--tgl-yellow);
}
.tgl-tree-node strong {
  display: block;
  font-size: 1.05rem;
}
.tgl-tree-node span {
  display: block;
  font-size: 0.76rem;
  color: #cbd5e1;
  margin-top: 0.15rem;
}
.tgl-tree-pipe {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.78rem;
  color: var(--tgl-gold);
  background: rgba(255, 215, 0, 0.12);
  padding: 0.35rem 0.55rem;
  border-radius: 0.35rem;
  border: 1px dashed rgba(255, 215, 0, 0.45);
}
.tgl-terminal {
  background: #06090f;
  border: 1px solid rgba(78, 152, 213, 0.45);
  border-radius: 0.75rem;
  overflow: hidden;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.82rem;
  line-height: 1.55;
  box-shadow: 0 14px 32px rgba(0, 0, 0, 0.35);
}
.tgl-terminal-bar {
  background: #111827;
  padding: 0.55rem 1rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.75rem;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #94a3b8;
}
.tgl-terminal-dots span {
  display: inline-block;
  width: 10px;
  height: 10px;
  border-radius: 999px;
  margin-right: 5px;
}
.prose .tgl-wrap .tgl-terminal-body {
  padding: 1.15rem;
  color: #cbd5e1;
  background: #06090f;
  overflow-x: auto;
  white-space: pre-wrap;
  margin: 0;
  border-radius: 0;
}
.tgl-hl-sam {
  color: var(--tgl-blue-bright);
}
.tgl-hl-bam {
  color: var(--tgl-yellow);
}
.tgl-hl-err {
  color: var(--tgl-bleep);
  font-weight: 700;
}
.tgl-dossier-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2rem;
}
@media (min-width: 960px) {
  .tgl-dossier-grid {
    grid-template-columns: 1fr 1fr;
  }
}
.tgl-dossier {
  background: rgba(13, 18, 29, 0.92);
  border-radius: 1rem;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.65);
  backdrop-filter: blur(8px);
}
.tgl-dossier--sam {
  border: 2px solid var(--tgl-blue);
}
.tgl-dossier--bam {
  border: 2px solid var(--tgl-yellow);
}
.tgl-dossier-banner {
  padding: 0.9rem 1.35rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.82rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #fff;
}
.tgl-dossier--sam .tgl-dossier-banner {
  background: linear-gradient(90deg, rgba(78, 152, 213, 0.35), rgba(24, 54, 84, 0.75));
  border-bottom: 1px solid rgba(78, 152, 213, 0.5);
}
.tgl-dossier--bam .tgl-dossier-banner {
  background: linear-gradient(90deg, rgba(254, 226, 37, 0.28), rgba(74, 56, 4, 0.75));
  border-bottom: 1px solid rgba(254, 226, 37, 0.5);
}
.tgl-ext-pill {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-weight: 700;
  font-size: 0.88rem;
  padding: 0.2rem 0.6rem;
  border-radius: 0.35rem;
  text-transform: none;
}
.tgl-dossier--sam .tgl-ext-pill {
  background: var(--tgl-blue);
  color: #06101e;
}
.tgl-dossier--bam .tgl-ext-pill {
  background: var(--tgl-yellow);
  color: #1a1400;
}
.tgl-portrait-wrap {
  position: relative;
  aspect-ratio: 1 / 0.86;
  width: 100%;
  overflow: hidden;
  background: #070a10;
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
}
.prose .tgl-wrap .tgl-portrait-wrap img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center 22%;
  display: block;
  margin: 0;
  border-radius: 0;
}
.tgl-portrait-tag {
  position: absolute;
  bottom: 12px;
  left: 12px;
  background: rgba(7, 10, 18, 0.9);
  padding: 0.4rem 0.85rem;
  border-radius: 0.45rem;
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  border: 1px solid rgba(255, 255, 255, 0.2);
}
.tgl-dossier--sam .tgl-portrait-tag {
  color: var(--tgl-blue-bright);
  border-left: 4px solid var(--tgl-blue);
}
.tgl-dossier--bam .tgl-portrait-tag {
  color: var(--tgl-yellow);
  border-left: 4px solid var(--tgl-yellow);
}
.tgl-dossier-body {
  padding: 1.65rem;
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 1.15rem;
}
.prose .tgl-wrap .tgl-host-name {
  margin: 0;
  font-size: 2rem;
  font-weight: 700;
  line-height: 1.1;
  letter-spacing: 0.02em;
}
.prose .tgl-wrap .tgl-dossier--sam .tgl-host-name {
  color: var(--tgl-blue-bright);
}
.prose .tgl-wrap .tgl-dossier--bam .tgl-host-name {
  color: var(--tgl-yellow);
}
.tgl-host-role {
  font-size: 0.92rem;
  font-weight: 700;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  margin-top: 0.25rem;
}
.prose .tgl-wrap .tgl-host-bio {
  margin: 0;
  font-size: 0.98rem;
  line-height: 1.65;
  color: #e2e8f0;
}
.tgl-vitals {
  display: grid;
  grid-template-columns: 1fr;
  background: rgba(6, 9, 15, 0.72);
  border-radius: 0.6rem;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.1);
  font-size: 0.9rem;
}
.tgl-vital-row {
  display: grid;
  grid-template-columns: 9.5rem 1fr;
  border-bottom: 1px solid rgba(255, 255, 255, 0.07);
}
.tgl-vital-row:last-child {
  border-bottom: 0;
}
.tgl-vital-key {
  padding: 0.55rem 0.85rem;
  font-weight: 700;
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: #94a3b8;
  background: rgba(255, 255, 255, 0.03);
}
.tgl-vital-val {
  padding: 0.55rem 0.85rem;
  color: #f1f5f9;
}
.tgl-catchphrase {
  margin-top: auto;
  padding: 0.95rem 1.1rem;
  border-radius: 0.6rem;
  background: rgba(255, 255, 255, 0.04);
  border: 1px dashed rgba(255, 255, 255, 0.22);
}
.tgl-cp-label {
  font-size: 0.75rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #94a3b8;
  margin-bottom: 0.3rem;
}
.prose .tgl-wrap .tgl-cp-quote {
  margin: 0;
  font-style: italic;
  font-size: 0.95rem;
  color: #fff;
  line-height: 1.55;
}
.tgl-chem-intro {
  background: #fff;
  border: 1px solid #dbe4f0;
  border-left: 4px solid var(--tgl-gold);
  border-radius: 0.75rem;
  padding: 1.5rem 1.75rem;
  margin-bottom: 1.75rem;
  font-size: 1.08rem;
  line-height: 1.65;
  color: var(--tgl-dark);
  box-shadow: 0 4px 14px rgba(44, 49, 67, 0.05);
}
.tgl-chem-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
  margin-bottom: 2rem;
}
@media (min-width: 900px) {
  .tgl-chem-grid {
    grid-template-columns: repeat(3, 1fr);
  }
}
.tgl-chem-item {
  background: #fff;
  border: 1px solid #dbe4f0;
  border-top: 4px solid var(--tgl-blue);
  border-radius: 0.75rem;
  padding: 1.5rem;
  box-shadow: 0 4px 14px rgba(44, 49, 67, 0.05);
}
.tgl-chem-item:nth-child(2) {
  border-top-color: var(--tgl-gold);
}
.tgl-chem-item:nth-child(3) {
  border-top-color: #16a34a;
}
.tgl-chem-step {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--tgl-primary);
  margin-bottom: 0.35rem;
}
.prose .tgl-wrap .tgl-chem-item h3 {
  margin: 0 0 0.6rem;
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--tgl-dark);
}
.prose .tgl-wrap .tgl-chem-item p {
  margin: 0;
  color: #475569;
  font-size: 0.96rem;
  line-height: 1.6;
}
.tgl-banter-box {
  background: var(--tgl-dark);
  color: #f8fafc;
  border-radius: 0.85rem;
  padding: 1.75rem;
  border: 1px solid rgba(78, 152, 213, 0.35);
  box-shadow: 0 12px 32px rgba(15, 23, 42, 0.12);
}
.tgl-banter-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  padding-bottom: 0.9rem;
  margin-bottom: 1.1rem;
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
  font-size: 0.82rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--tgl-gold);
}
.tgl-banter-lines {
  display: flex;
  flex-direction: column;
  gap: 0.85rem;
}
.tgl-banter-line {
  display: grid;
  grid-template-columns: 4.5rem 1fr;
  gap: 0.75rem;
  align-items: baseline;
  font-size: 0.97rem;
  line-height: 1.55;
}
.tgl-speaker {
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-weight: 700;
  font-size: 0.82rem;
  padding: 0.15rem 0.5rem;
  border-radius: 0.25rem;
  text-align: center;
  text-transform: uppercase;
}
.tgl-speaker--sam {
  background: rgba(78, 152, 213, 0.22);
  color: var(--tgl-blue-bright);
  border: 1px solid rgba(78, 152, 213, 0.5);
}
.tgl-speaker--bam {
  background: rgba(254, 226, 37, 0.18);
  color: var(--tgl-yellow);
  border: 1px solid rgba(254, 226, 37, 0.5);
}
.tgl-ep1-panel {
  background: rgba(13, 18, 29, 0.92);
  border: 2px solid rgba(254, 226, 37, 0.5);
  border-radius: 1rem;
  padding: 2rem;
  box-shadow: 0 20px 55px rgba(0, 0, 0, 0.7);
}
.tgl-ep1-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 2rem;
  align-items: center;
}
@media (min-width: 960px) {
  .tgl-ep1-grid {
    grid-template-columns: 1.2fr 0.85fr;
  }
}
/* Responsive episode player card (1-line YouTube ID swap via data-youtube-id) */
.tgl-player-card {
  position: relative;
  aspect-ratio: 16 / 9;
  width: 100%;
  border-radius: 0.75rem;
  overflow: hidden;
  border: 2px solid rgba(78, 152, 213, 0.65);
  background: #05070c;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.8);
}
.tgl-player-card[data-live='1'] {
  cursor: pointer;
  border-color: var(--tgl-gold);
}
.prose .tgl-wrap .tgl-player-card img.tgl-player-poster {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  margin: 0;
  border-radius: 0;
  transition: transform 0.3s ease;
}
.tgl-player-card[data-live='1']:hover img.tgl-player-poster {
  transform: scale(1.02);
}
.tgl-player-card iframe {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  border: 0;
  display: block;
}
.tgl-player-scrim {
  position: absolute;
  inset: 0;
  background:
    linear-gradient(to top, rgba(6, 10, 18, 0.96) 0%, rgba(6, 10, 18, 0.84) 24%, rgba(6, 10, 18, 0.15) 55%, rgba(6, 10, 18, 0.68) 100%);
  pointer-events: none;
}
.tgl-player-top {
  position: absolute;
  top: 12px;
  left: 12px;
  right: 12px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  pointer-events: none;
}
.tgl-player-kicker {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  background: rgba(8, 12, 20, 0.9);
  border: 1px solid rgba(255, 215, 0, 0.55);
  color: var(--tgl-gold);
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.74rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  padding: 0.25rem 0.65rem;
  border-radius: 999px;
}
.tgl-player-runtime {
  background: rgba(8, 12, 20, 0.88);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #e2e8f0;
  font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  font-size: 0.74rem;
  font-weight: 700;
  padding: 0.22rem 0.55rem;
  border-radius: 0.35rem;
}
.tgl-player-center {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  pointer-events: none;
}
.tgl-yt-medallion {
  width: 64px;
  height: 46px;
  border-radius: 12px;
  background: rgba(15, 23, 42, 0.88);
  border: 1.5px solid rgba(255, 215, 0, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.65);
  transition: all 0.2s ease;
}
.tgl-player-card[data-live='1'] .tgl-yt-medallion {
  background: #ff0000;
  border-color: #ff4d4d;
}
.tgl-player-bottom {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  padding: 0.85rem 1rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
}
.tgl-premiere-badge {
  font-size: 0.84rem;
  font-weight: 700;
  color: #f8fafc;
  line-height: 1.35;
}
.tgl-premiere-badge strong {
  color: var(--tgl-gold);
}
.tgl-stills {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.85rem;
  margin-top: 0.85rem;
}
.prose .tgl-wrap .tgl-stills img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  border-radius: 0.5rem;
  border: 1px solid rgba(255, 255, 255, 0.2);
  display: block;
  margin: 0;
}
.prose .tgl-wrap .tgl-ep1-info h3 {
  margin: 0.4rem 0 0.65rem;
  font-size: 1.65rem;
  font-weight: 700;
  color: var(--tgl-yellow);
}
.prose .tgl-wrap .tgl-ep1-info p {
  margin: 0 0 1rem;
  color: #e2e8f0;
  font-size: 0.98rem;
  line-height: 1.65;
}
.prose .tgl-wrap .tgl-ep1-list {
  list-style: none;
  padding: 0;
  margin: 0 0 1.4rem;
}
.prose .tgl-wrap .tgl-ep1-list li {
  padding: 0.55rem 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  font-size: 0.93rem;
  color: #cbd5e1;
  line-height: 1.55;
}
.tgl-ep1-list li strong {
  color: #fff;
}
.tgl-cta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.7rem;
}
.prose .tgl-wrap a.tgl-cta-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.5rem;
  font-weight: 700;
  font-size: 0.9rem;
  padding: 0.65rem 1.2rem;
  border-radius: 0.5rem;
  background: var(--tgl-gold);
  color: var(--tgl-dark);
  text-decoration: none;
  transition: background-color 0.15s ease;
}
.prose .tgl-wrap a.tgl-cta-btn:hover {
  background: #d19e00;
  color: var(--tgl-dark);
  text-decoration: none;
}
.prose .tgl-wrap a.tgl-cta-btn--ghost {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.28);
  color: #f8fafc;
}
.prose .tgl-wrap a.tgl-cta-btn--ghost:hover {
  background: rgba(255, 255, 255, 0.16);
  border-color: var(--tgl-gold);
  color: var(--tgl-gold);
}
.tgl-unified-cta {
  background: linear-gradient(135deg, #0b1220 0%, #1b3d5c 60%, #25537b 100%);
  border-top: 3px solid var(--tgl-gold);
  border-bottom: 3px solid var(--tgl-gold);
  padding: 3.5rem 1.5rem;
  color: #f8fafc;
}
@media (min-width: 640px) {
  .tgl-unified-cta {
    padding: 4rem 2.5rem;
  }
}
.tgl-unified-box {
  background: rgba(11, 18, 32, 0.84);
  border: 1.5px solid rgba(124, 196, 250, 0.45);
  border-radius: 1rem;
  padding: 2.25rem;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.75rem;
}
@media (min-width: 960px) {
  .tgl-unified-box {
    grid-template-columns: 1.25fr 1fr;
    align-items: center;
  }
}
.prose .tgl-wrap .tgl-unified-box h2 {
  margin: 0 0 0.65rem;
  padding: 0;
  border: 0;
  font-size: clamp(1.55rem, 2.8vw, 2.1rem);
  font-weight: 700;
  color: #ffffff;
  line-height: 1.2;
}
.prose .tgl-wrap .tgl-unified-box p {
  margin: 0;
  color: #dbeafe;
  font-size: 1.02rem;
  line-height: 1.65;
}
.tgl-unified-cards {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}
.prose .tgl-wrap a.tgl-action-tile {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.9rem 1.15rem;
  border-radius: 0.65rem;
  background: rgba(255, 255, 255, 0.07);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  text-decoration: none;
  transition: all 0.15s ease;
}
.prose .tgl-wrap a.tgl-action-tile:hover {
  border-color: var(--tgl-gold);
  background: rgba(255, 215, 0, 0.12);
  text-decoration: none;
}
.prose .tgl-wrap a.tgl-action-tile--primary {
  background: var(--tgl-gold);
  border-color: var(--tgl-gold);
  color: var(--tgl-dark);
}
.prose .tgl-wrap a.tgl-action-tile--primary:hover {
  background: #e0ba00;
  border-color: #e0ba00;
  color: var(--tgl-dark);
}
.tgl-tile-label strong {
  display: block;
  font-size: 0.98rem;
}
.tgl-tile-label span {
  display: block;
  font-size: 0.8rem;
  opacity: 0.85;
}
.tgl-credit-panel {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.75rem;
  align-items: center;
  background: #fff;
  border: 1px solid #dbe4f0;
  border-radius: 0.85rem;
  padding: 1.75rem;
  box-shadow: 0 4px 16px rgba(44, 49, 67, 0.06);
}
@media (min-width: 768px) {
  .tgl-credit-panel {
    grid-template-columns: 320px 1fr;
  }
}
.tgl-credit-swatch {
  border-radius: 0.65rem;
  overflow: hidden;
  border: 2px solid var(--tgl-dark);
  box-shadow: 0 8px 20px rgba(15, 23, 42, 0.18);
}
.prose .tgl-wrap .tgl-credit-swatch img {
  width: 100%;
  height: auto;
  display: block;
  margin: 0;
  border-radius: 0;
}
.prose .tgl-wrap .tgl-credit-copy h3 {
  margin: 0 0 0.5rem;
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--tgl-dark);
}
.prose .tgl-wrap .tgl-credit-copy p {
  margin: 0 0 0.75rem;
  color: #334155;
  font-size: 0.98rem;
  line-height: 1.65;
}
.prose .tgl-wrap .tgl-credit-copy p:last-child {
  margin-bottom: 0;
}
</style>

<div class="tgl-wrap not-prose">
<div class="tgl-broadcast-bar focus-scope-dark">
<div class="tgl-show-id">
<span class="tgl-on-air-dot"></span>
<span>THIS GALACTIC LIFE // SEASON 1 (EPISODES 1&ndash;4) &amp; OFFICIAL HOST DOSSIER</span>
</div>
<div class="tgl-spec-tag">@HD VN:1.6 SO:coordinate // GALAXY STUDIO SET A</div>
</div>

<section class="tgl-hero focus-scope-dark">
<div class="tgl-container">
<div class="tgl-hero-head">
<div class="tgl-eyebrow">Galaxy Community Broadcast &bull; Official Series &amp; Host Dossier</div>
<h1 class="tgl-title">
This Galactic Life
<span class="tgl-title-hosts">
Hosted by <span class="tgl-sam-tint">SAM</span> &amp; <span class="tgl-bam-tint">BAM</span>
</span>
</h1>
<p class="tgl-subtitle">
The unplanned children of a notoriously dysfunctional marriage between legacy genomics data formats:
one an <strong>all-American ASCII optimist</strong> (<span class="tgl-code tgl-code--dark">SAM</span>) who sees the bright future of reproducible science,
the other a <strong>half-French binary pessimist</strong> (<span class="tgl-code tgl-code--dark">BAM</span>) who thinks your black-box AI pipeline is total
<span class="tgl-bleep">[BEEP!]</span>.
</p>
<nav class="tgl-hero-nav" aria-label="Series episodes and agent setup">
<a class="tgl-pill-link" href="#episode-1">Ep 1: Destination Unknown</a>
<a class="tgl-pill-link" href="#episode-2">Ep 2: Full Provenance</a>
<a class="tgl-pill-link" href="#episode-3">Ep 3: Agents + Galaxy MCP</a>
<a class="tgl-pill-link" href="#episode-4">Ep 4: User-Defined Tools</a>
<a class="tgl-pill-link tgl-pill-link--gold" href="/agents/">Connect Your AI Agent (2 min) &rarr;</a>
</nav>
</div>

<div class="tgl-stage-panel">
<div class="tgl-stage-grid">
<div class="tgl-stage-media">
<img src="/images/this-galactic-life/bio_studio_hero.png" alt="Sam and Bam floating at their microphones in the This Galactic Life studio" />
<div class="tgl-stage-pill">
<span>STUDIO CAM A // WIDE TWO-SHOT</span>
<span style="color: var(--tgl-yellow);">BACKDROP: BOB HARRIS &ldquo;SYMPERC&rdquo; TESSELLATION</span>
</div>
</div>
<div class="tgl-stage-copy">
<h2>Two Formats. One Studio. Zero Consensus.</h2>
<p>
Broadcasting mid-air in front of the tactile <strong>Bob Harris SymPerc</strong> studio wall,
<strong>Sam</strong> (the Galaxy-Blue one-eyed optimist on the left) and <strong>Bam</strong>
(the Galaxy-Yellow one-eyed cynic on the right) dissect modern bioinformatics, AI coding agents, and scientific
reproducibility—one bleeped French profanity at a time.
</p>
<div class="tgl-quote-callout">
&ldquo;Welcome to <em>This Galactic Life</em>! I&rsquo;m Sam, an optimist—and this is Bam, generally a pain in the ass.&rdquo;
<div class="tgl-quote-attr">&mdash; Sam&rsquo;s Opening Monologue, Episode 1</div>
</div>
</div>
</div>
</div>

<div class="tgl-story-banner">
<p>
<strong>Use Galaxy from your AI agent with full reproducibility</strong> &mdash; pick your agent (<strong>Orbit</strong>, <strong>Claude</strong>, <strong>Codex</strong>, <strong>Antigravity</strong>, <strong>Cursor</strong>, or <strong>Pi</strong>) and connect in 2 minutes.
</p>
<div class="tgl-story-actions">
<a class="tgl-cta-btn" href="/agents/">Pick Your Agent &rarr;</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" href="/agents/orbit/">Orbit App</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" href="https://udt-signup.galaxyproject.org/" target="_blank" rel="noopener noreferrer">UDT Beta &nearr;</a>
</div>
</div>
</div>
</section>

<section class="tgl-band">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">01 // Origin Story</span>
<h2 class="tgl-sec-title">Unplanned Children of a Bad Format Marriage</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-origin-grid">
<div class="tgl-lore-box">
<h3>Conceived in a Broken <span class="tgl-code">samtools</span> Pipe Circa 2009</h3>
<p>
Nobody in the <strong>1000 Genomes Project</strong> consortium planned on having twins—let alone twins who would grow
up to host a podcast. <strong>Sam</strong> (<span class="tgl-code">SAM</span> — <em>Sequence Alignment/Map</em>) and
<strong>Bam</strong> (<span class="tgl-code">BAM</span> — <em>Binary Alignment/Map</em>) are the unplanned children of a
notoriously bitter marriage between two incompatible philosophies of biological data storage: verbose flat-file
human readability and ruthless <span class="tgl-code">BGZF</span> block compression.
</p>
<p>
They were born late one Friday night when a stressed bioinformatician piped an unvalidated, tab-delimited stream of chimeric reads
directly into an unindexed <span class="tgl-code">zlib</span> compression buffer right as the cluster disk quota hit 100%.
When the smoke cleared from the <span class="tgl-code">/scratch</span> partition, two floating one-eyed creatures tumbled out of
standard error:
</p>
<p>
<strong>Sam</strong> inherited every ounce of the plain-text <span class="tgl-code">.sam</span> specification&rsquo;s sunny,
open-hearted transparency. He believes the universe is neatly organized into 11 mandatory tab-delimited columns, that every
<span class="tgl-code">CIGAR</span> string tells an honest story of insertions and deletions, and that even a read with
<span class="tgl-code">MAPQ 0</span> deserves a second chance in a properly documented Galaxy workflow.
</p>
<p>
<strong>Bam</strong> got the other half of the genome: crushed at birth into 64-kilobyte binary <span class="tgl-code">BGZF</span>
blocks, stripped of human-readable whitespace, and left slightly corrupted around his <span class="tgl-code">@RG</span> header tags.
Compact, dense, and impossible to inspect with the naked eye, Bam developed a dark existentialist worldview, a thick French accent,
and an explosive temper whenever someone tries to query him without first building a <span class="tgl-code">.bai</span> index.
</p>
</div>
<div class="tgl-lineage-stack">
<div class="tgl-tree-box">
<div class="tgl-tree-title">Genomics Format Family Tree (SAM &harr; BAM)</div>
<div class="tgl-tree-diagram">
<div class="tgl-tree-node tgl-tree-node--sam">
<strong style="color: var(--tgl-blue-bright);">SAM (.sam)</strong>
<span>Sequence Alignment/Map</span>
<span>11-Col Tab-Delimited ASCII</span>
</div>
<div class="tgl-tree-pipe">samtools view -bS<br />&larr;&mdash;&mdash;&mdash;&rarr;</div>
<div class="tgl-tree-node tgl-tree-node--bam">
<strong style="color: var(--tgl-yellow);">BAM (.bam)</strong>
<span>Binary Alignment/Map</span>
<span>64 KB BGZF + .bai Index</span>
</div>
</div>
</div>
<div class="tgl-terminal">
<div class="tgl-terminal-bar">
<div class="tgl-terminal-dots">
<span style="background:#ff5f56;"></span>
<span style="background:#ffbd2e;"></span>
<span style="background:#27c93f;"></span>
</div>
<span>GENOMICS LINEAGE CERTIFICATE // STDERR LOG</span>
</div>
<pre class="tgl-terminal-body">$ samtools view -h -bS marriage_2009.sam | tee bam_birth.bam

<span class="tgl-hl-sam">@HD VN:1.6 SO:dysfunctional_marriage</span>
<span class="tgl-hl-sam">@SQ SN:chrGalactic LN:153000000 M5:symperc_v1</span>
<span class="tgl-hl-sam">@RG ID:SAM_BLUE   PL:ASCII_TEXT  CN:USA_OPTIMIST</span>
<span class="tgl-hl-bam">@RG ID:BAM_YELLOW PL:BGZF_BINARY CN:FR_HALF_GAULOIS</span>
<span class="tgl-hl-sam">@PG ID:GalacticLife PN:ep1 CL:"Destination Unknown"</span>

<span class="tgl-hl-sam">[SAM::stdout]</span> Look at all these reads! 100% human-readable!
<span class="tgl-hl-sam">[SAM::stdout]</span> Every parameter documented! What a time to be alive!

<span class="tgl-hl-bam">[BAM::stderr]</span> <span class="tgl-hl-err">[W::bam_hdr_read]</span> Sacrebleu! You left 42 GB of
<span class="tgl-hl-bam">[BAM::stderr]</span> uncompressed tabs on /tmp AND forgot `samtools index`?!
<span class="tgl-hl-bam">[BAM::stderr]</span> This whole pipeline is total <span class="tgl-hl-err">[BEEP!]</span>!

<span class="tgl-hl-sam">[SAM::stdout]</span> Easy there, Bam! Our Galaxy workflow tracks the graph!
<span class="tgl-hl-bam">[BAM::stderr]</span> Hand me my baseball bat. That Bruegel fish is back.</pre>
</div>
</div>
</div>
</div>
</section>

<section class="tgl-band tgl-band--symperc focus-scope-dark">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">02 // Host Dossiers</span>
<h2 class="tgl-sec-title">Character Profiles &amp; Technical Specifications</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-dossier-grid">
<article class="tgl-dossier tgl-dossier--sam">
<div class="tgl-dossier-banner">
<span>HOST FILE // SEQUENCE ALIGNMENT/MAP</span>
<span class="tgl-ext-pill">.sam (ASCII)</span>
</div>
<div class="tgl-portrait-wrap">
<img src="/images/this-galactic-life/sam_portrait.png" alt="Sam — The Galaxy-Blue American Optimist Creature" />
<div class="tgl-portrait-tag">SAM // GALAXY-BLUE (#4E98D5) // THE OPTIMIST</div>
</div>
<div class="tgl-dossier-body">
<div>
<h3 class="tgl-host-name">SAM</h3>
<div class="tgl-host-role">American Optimist &bull; Plain-Text Evangelist &bull; Lead Host</div>
</div>
<p class="tgl-host-bio">
<strong>Sam</strong> is an unapologetic <strong>American optimist</strong> with the warm, earnest cadence of a public-radio
science storyteller who genuinely believes the next run of the workflow will converge. Textured in vibrant
<strong>Galaxy Cerulean Blue (<span class="tgl-code tgl-code--dark">#4E98D5</span>)</strong> colored-pencil grain, Sam is completely transparent:
what you see is what you get. He loves bold hypotheses, AI coding agents, Flemish Renaissance art history puns
(<em>&ldquo;The Fall of the Rebel Agents—er, Angels&rdquo;</em>), and showing PhD students how reproducible Galaxy pipelines
can save science from itself.
</p>
<div class="tgl-vitals">
<div class="tgl-vital-row">
<div class="tgl-vital-key">Format Lineage</div>
<div class="tgl-vital-val"><span class="tgl-code tgl-code--dark">SAM v1.6</span> (Human-Readable Tab-Delimited ASCII)</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Origin &amp; Voice</div>
<div class="tgl-vital-val"><strong>American</strong> — Earnest, upbeat, welcoming, NPR-meets-lab-PI</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Temperament</div>
<div class="tgl-vital-val">Relentless <strong>Optimist</strong> (sees a silver lining in every <span class="tgl-code tgl-code--dark">CIGAR</span> string)</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Compression</div>
<div class="tgl-vital-val"><span class="tgl-code tgl-code--dark">1.0x (Uncompressed)</span> — Wears his heart &amp; headers on his sleeve</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Profanity Rate</div>
<div class="tgl-vital-val"><span class="tgl-code tgl-code--dark">0.0 bleeps/ep</span> (Mildly calls Bam <em>&ldquo;a pain in the ass&rdquo;</em>)</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Core Obsession</div>
<div class="tgl-vital-val">Scientific provenance, Galaxy workflows, &amp; knowing <em>how</em> you got your result</div>
</div>
</div>
<div class="tgl-catchphrase">
<div class="tgl-cp-label">Signature On-Air Quote</div>
<p class="tgl-cp-quote">
&ldquo;When you&rsquo;re doing science, you don&rsquo;t know what you&rsquo;re supposed to get in the end—so you have to know how you arrived at your destination!&rdquo;
</p>
</div>
</div>
</article>

<article class="tgl-dossier tgl-dossier--bam">
<div class="tgl-dossier-banner">
<span>CO-HOST FILE // BINARY ALIGNMENT/MAP</span>
<span class="tgl-ext-pill">.bam (BGZF)</span>
</div>
<div class="tgl-portrait-wrap">
<img src="/images/this-galactic-life/bam_portrait.png" alt="Bam — The Galaxy-Yellow Half-French Pessimist Creature" />
<div class="tgl-portrait-tag">BAM // GALAXY-YELLOW (#FEE225) // THE PESSIMIST</div>
</div>
<div class="tgl-dossier-body">
<div>
<h3 class="tgl-host-name">BAM</h3>
<div class="tgl-host-role">Half-French Pessimist &bull; Binary Cynic &bull; Bull<span class="tgl-bleep">[BEEP!]</span> Detector</div>
</div>
<p class="tgl-host-bio">
<strong>Bam</strong> is <strong>half-French</strong>, compressed under high pressure into radiant
<strong>Galaxy Amber-Yellow (<span class="tgl-code tgl-code--dark">#FEE225</span>)</strong>, and armed with an unmistakable Gallic accent,
deep existentialist disdain, and a hair-trigger studio bleep button. By all objective standards, Bam is a <strong>pessimist</strong>
and—as even his closest friends admit—<em>not a very pleasant person</em>. He assumes every dataset is batch-confounded,
every default parameter is a trap, and every hallucinated Bruegel flying fish buzzing through the studio deserves to be swatted
into the bleachers with a wooden baseball bat.
</p>
<div class="tgl-vitals">
<div class="tgl-vital-row">
<div class="tgl-vital-key">Format Lineage</div>
<div class="tgl-vital-val"><span class="tgl-code tgl-code--dark">BAM (BGZF Binary)</span> — Dense, compressed, requires <span class="tgl-code tgl-code--dark">.bai</span> index</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Origin &amp; Voice</div>
<div class="tgl-vital-val"><strong>Half-French</strong> — Thick French accent, dry Left-Bank sarcasm, rapid-fire rants</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Temperament</div>
<div class="tgl-vital-val">Cynical <strong>Pessimist</strong> (<em>&ldquo;not a very pleasant person&rdquo;</em> / <em>&ldquo;pain in the ass&rdquo;</em>)</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Studio Weapon</div>
<div class="tgl-vital-val"><strong>Hardwood Baseball Bat</strong> (for swatting airborne 1562 Bruegel fish-demons)</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Profanity Rate</div>
<div class="tgl-vital-val"><span class="tgl-bleep">HIGH [1000 Hz BEEP]</span> — Frequent bleeped French-accented curses</div>
</div>
<div class="tgl-vital-row">
<div class="tgl-vital-key">Pet Peeve</div>
<div class="tgl-vital-val">Unindexed queries, black-box AI graphs, &amp; opposite conclusions from identical data</div>
</div>
</div>
<div class="tgl-catchphrase">
<div class="tgl-cp-label">Signature On-Air Quote</div>
<p class="tgl-cp-quote">
&ldquo;Wait—the exact same data gives two opposite graphs?! That&rsquo;s total bull<span class="tgl-bleep">[BEEP!]</span>! Somebody&rsquo;s gotta ask the real questions on this show!&rdquo;
</p>
</div>
</div>
</article>
</div>
</div>
</section>

<section class="tgl-band tgl-band--white">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">03 // Studio Chemistry</span>
<h2 class="tgl-sec-title">Why They Work So Well Together</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-chem-intro">
On paper, a sunny American <span class="tgl-code">.sam</span> file and a grumpy half-French <span class="tgl-code">.bam</span>
file shouldn&rsquo;t be able to share a directory, let alone a podcast studio. Yet beneath the constant bickering, eye-rolling,
and broadcast censor bleeps, <strong>Sam and Bam genuinely like each other very much</strong>. Just like modern genomics needs
both human-readable clarity and binary performance, <em>This Galactic Life</em> runs on the spark between Sam&rsquo;s hope and
Bam&rsquo;s skepticism:
</div>
<div class="tgl-chem-grid">
<div class="tgl-chem-item">
<div class="tgl-chem-step">STAGE 01 // THE THESIS</div>
<h3>Sam&rsquo;s American Optimism</h3>
<p>
Sam brings boundless curiosity and big-picture vision. He invites AI agents into the studio, zooms into 16th-century
Pieter Bruegel paintings, and enthusiastically demonstrates what happens when you let an autonomous agent loose on a
creative or scientific task.
</p>
</div>
<div class="tgl-chem-item">
<div class="tgl-chem-step">STAGE 02 // THE ANTITHESIS</div>
<h3>Bam&rsquo;s French Skepticism</h3>
<p>
Before Sam can get carried away by a flashy demo, Bam steps in with a raised eyebrow, a thick French accent, and a ruthless
reality check: <em>&ldquo;Okay, fine, it&rsquo;s a flying fish. Great! So what the f<span class="tgl-bleep">[BEEP!]</span> is the problem with this?&rdquo;</em>
He refuses to let black-box magic pass without inspection.
</p>
</div>
<div class="tgl-chem-item">
<div class="tgl-chem-step">STAGE 03 // THE SYNTHESIS</div>
<h3>Reproducible Ground Truth</h3>
<p>
Because neither host lets the other off easy, they arrive at crystal-clear scientific truth: when your destination is known
(animating a flying fish), the path doesn&rsquo;t matter; when your destination is unknown (scientific discovery),
<strong>the journey—and every parameter along the way—is everything</strong>.
</p>
</div>
</div>
<div class="tgl-banter-box">
<div class="tgl-banter-head">
<span>SAMPLE ON-AIR BANTER // TRANSCRIPT EXCERPT (EPISODE 1)</span>
<span>AUDIO LOG: 48 kHz STEREO + 1000 Hz CENSOR TONE</span>
</div>
<div class="tgl-banter-lines">
<div class="tgl-banter-line">
<span class="tgl-speaker tgl-speaker--sam">SAM</span>
<span>&ldquo;Look at Pieter Bruegel&rsquo;s 1562 painting <em>The Fall of the Rebel Angels</em>—or as we call it around here, <em>The Fall of the Rebel Agents</em>! We zoomed in 5.4&times; on that weird bloated fish-creature and told our AI agent: make it fly!&rdquo;</span>
</div>
<div class="tgl-banter-line">
<span class="tgl-speaker tgl-speaker--bam">BAM</span>
<span>&ldquo;Mon Dieu, it&rsquo;s buzzing right between our microphones! Hand me my baseball bat! Okay, fine, it&rsquo;s a flying fish. Great! So what the <span class="tgl-bleep">[BEEP!]</span> is the problem with this?!&rdquo;</span>
</div>
<div class="tgl-banter-line">
<span class="tgl-speaker tgl-speaker--sam">SAM</span>
<span>&ldquo;With the fish, nothing! Because we already knew what we wanted: a flying fish. Now meet our PhD student—she gave the exact same <span class="tgl-code tgl-code--dark">n = 42</span> RNA-seq dataset to an AI agent twice, and got <strong>+2.8 log<sub>2</sub>FC Activation</strong> on Monday and <strong>&minus;2.4 log<sub>2</sub>FC Inhibition</strong> on Tuesday!&rdquo;</span>
</div>
<div class="tgl-banter-line">
<span class="tgl-speaker tgl-speaker--bam">BAM</span>
<span>&ldquo;Wait—the exact same data gives two opposite graphs?! That&rsquo;s total bull<span class="tgl-bleep">[BEEP!]</span>! Somebody&rsquo;s gotta ask the real questions on this show!&rdquo;</span>
</div>
<div class="tgl-banter-line">
<span class="tgl-speaker tgl-speaker--sam">SAM</span>
<span>&ldquo;Exactly, Bam! When your destination is unknown, the journey—every tool version, every parameter, every step recorded in your Galaxy workflow—is the only thing that tells you whether you discovered a cure or a batch artifact.&rdquo;</span>
</div>
</div>
</div>
</div>
</section>

<section id="episode-1" class="tgl-band tgl-band--symperc focus-scope-dark">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">04 // Episode 1</span>
<h2 class="tgl-sec-title">&ldquo;When Destination Is Unknown, Journey Is Important&rdquo;</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-ep1-panel">
<div class="tgl-ep1-grid">
<div>
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" on .tgl-player-card -->
<div class="tgl-player-card" data-episode="1" data-youtube-id="" data-episode-title="Episode 1: When Destination Is Unknown, Journey Is Important">
<img class="tgl-player-poster" src="/images/this-galactic-life/bio_fish_fly.png" alt="Episode 1 poster still: The 3D Bruegel fish flying between Sam and Bam in Galaxy Studio Set A" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-top">
<span class="tgl-player-kicker"><span class="tgl-on-air-dot"></span> Episode 1 &bull; YouTube Premiere</span>
<span class="tgl-player-runtime">01:17</span>
</div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-yt-medallion">
<svg viewBox="0 0 24 24" width="24" height="24" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg>
</span>
</div>
<div class="tgl-player-bottom">
<span class="tgl-premiere-badge" data-premiere-label>
<strong>Episode 1</strong> &mdash; Re-narrated edition premiering Dec 2026 on Galaxy YouTube
</span>
</div>
</div>
<div class="tgl-stills">
<img src="/images/this-galactic-life/bio_studio_hero.png" alt="Sam and Bam opening Episode 1 in Galaxy Studio Set A" />
<img src="/images/this-galactic-life/ep1_graph_split.png" alt="Opposite statistical conclusions from the exact same RNA-seq dataset" />
</div>
</div>
<div class="tgl-ep1-info">
<div class="tgl-eyebrow">Season 1 &bull; Episode 1 &bull; Runtime 1:17</div>
<h3>The Bruegel Fish, The PhD Student &amp; The Two Opposite Graphs</h3>
<p>
In the premiere episode of <em>This Galactic Life</em>, Sam and Bam tackle the most dangerous trap in AI-assisted science:
confusing a cool-looking output with a trustworthy scientific conclusion.
</p>
<ul class="tgl-ep1-list">
<li>
<strong>Act I — The Rebel Agents Pun:</strong> Sam zooms 5.4&times; into Pieter Bruegel the Elder&rsquo;s 1562 masterpiece
<em>The Fall of the Rebel Angels</em> and asks an AI agent to animate its weirdest bloated fish-monster.
</li>
<li>
<strong>Act II — Flight of the Bumblebee:</strong> The 3D sculpted Bruegel fish-creature erupts right through the studio
set between Sam and Bam (while Bam reaches for his trusty baseball bat).
</li>
<li>
<strong>Act III — The PhD Student&rsquo;s Dilemma:</strong> Sam shows how giving the exact same <span class="tgl-code tgl-code--dark">n = 42</span>
RNA-seq dataset to an AI agent with two different parameter sets yields <strong>Fig. 1A (+2.8 log<sub>2</sub>FC Activation)</strong>
versus <strong>Fig. 1B (&minus;2.4 log<sub>2</sub>FC Inhibition)</strong>.
</li>
</ul>
<div class="tgl-cta-row">
<a class="tgl-cta-btn" href="/agents/">
Use Galaxy from Your AI Agent (2 min) &rarr;
</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" data-youtube-cta="1" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">
Galaxy YouTube Channel &nearr;
</a>
</div>
</div>
</div>
</div>
</div>
</section>

<section id="episode-2" class="tgl-band tgl-band--symperc focus-scope-dark">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">05 // Episode 2</span>
<h2 class="tgl-sec-title">&ldquo;Why Galaxy Is So Cool — Full Provenance&rdquo;</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-ep1-panel">
<div class="tgl-ep1-grid">
<div>
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" on .tgl-player-card -->
<div class="tgl-player-card" data-episode="2" data-youtube-id="" data-episode-title="Episode 2: Why Galaxy Is So Cool — Full Provenance">
<img class="tgl-player-poster" src="/images/this-galactic-life/ep2_galaxy_step4_plot.png" alt="Episode 2 poster still: Scatterplot with ggplot2 and tracked provenance in Galaxy" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-top">
<span class="tgl-player-kicker"><span class="tgl-on-air-dot"></span> Episode 2 &bull; YouTube Premiere</span>
<span class="tgl-player-runtime">01:25</span>
</div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-yt-medallion">
<svg viewBox="0 0 24 24" width="24" height="24" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg>
</span>
</div>
<div class="tgl-player-bottom">
<span class="tgl-premiere-badge" data-premiere-label>
<strong>Episode 2</strong> &mdash; Re-narrated edition premiering Dec 2026 on Galaxy YouTube
</span>
</div>
</div>
<div class="tgl-stills">
<img src="/images/this-galactic-life/ep2_galaxy_step4_plot.png" alt="Scatterplot with ggplot2 on Dataset 3 in Galaxy" />
<img src="/images/this-galactic-life/ep2_galaxy_provenance_walkback.png" alt="Walking back through Galaxy history to inspect Datamash parameters" />
</div>
</div>
<div class="tgl-ep1-info">
<div class="tgl-eyebrow">Season 1 &bull; Episode 2 &bull; Runtime 1:25</div>
<h3>Datamash, 95% Confidence Intervals &amp; Walking Back Through Galaxy Provenance</h3>
<p>
In Episode 2, Sam shows a skeptical Bam how running a four-step statistical analysis in <strong>Galaxy</strong> keeps every tool version,
grouping column, and formula permanently examinable—setting the stage for Episode 3, where AI agents and Galaxy come together.
</p>
<ul class="tgl-ep1-list">
<li>
<strong>Step 1 — Upload Raw Replicate Table:</strong> <span class="tgl-code tgl-code--dark">pirates_temperature_raw.tsv</span>
(28 station measurements across 4 ocean regions from 1820 to 2000).
</li>
<li>
<strong>Step 2 — Galaxy Datamash (<span class="tgl-code tgl-code--dark">v1.9+galaxy0</span>):</strong> Groups by <span class="tgl-code tgl-code--dark">Year</span> &amp;
<span class="tgl-code tgl-code--dark">Pirate_Count</span> (cols 1, 2) to compute <span class="tgl-code tgl-code--dark">mean(Temperature_C)</span>,
<span class="tgl-code tgl-code--dark">sstdev(Temperature_C)</span>, and <span class="tgl-code tgl-code--dark">count(Temperature_C)</span>.
</li>
<li>
<strong>Step 3 — Compute on Rows (<span class="tgl-code tgl-code--dark">v2.1+galaxy0</span>):</strong> Calculates the 1820 baseline temperature anomaly
and 95% confidence interval half-widths.
</li>
<li>
<strong>Step 4 — Scatterplot with ggplot2 (<span class="tgl-code tgl-code--dark">v3.5.1+galaxy2</span>):</strong> Plots the summary table and lets Bam
walk right back through the history to see why the curve dips at 35,000 pirates (1820) and ticks up at 45,000 pirates (1860).
</li>
</ul>
<div class="tgl-cta-row">
<a class="tgl-cta-btn" href="https://usegalaxy.org/u/aun1/h/pirates-vs-temperature" target="_blank" rel="noopener noreferrer">
Explore Live Galaxy History &nearr;
</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" href="/agents/stack/">
See the Agentic Stack &rarr;
</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" data-youtube-cta="2" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">
Galaxy YouTube &nearr;
</a>
</div>
</div>
</div>
</div>
</div>
</section>

<section id="episode-3" class="tgl-band tgl-band--symperc focus-scope-dark">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">06 // Episode 3</span>
<h2 class="tgl-sec-title">&ldquo;When Agents Meet Galaxy — Reproducible AI Science&rdquo;</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-ep1-panel">
<div class="tgl-ep1-grid">
<div>
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" on .tgl-player-card -->
<div class="tgl-player-card" data-episode="3" data-youtube-id="" data-episode-title="Episode 3: When Agents Meet Galaxy — Reproducible AI Science">
<img class="tgl-player-poster" src="/images/this-galactic-life/ep3_agy_propose.png" alt="Episode 3 poster still: AI coding agent proposing Galaxy tools via Galaxy MCP" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-top">
<span class="tgl-player-kicker"><span class="tgl-on-air-dot"></span> Episode 3 &bull; YouTube Premiere</span>
<span class="tgl-player-runtime">03:08</span>
</div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-yt-medallion">
<svg viewBox="0 0 24 24" width="24" height="24" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg>
</span>
</div>
<div class="tgl-player-bottom">
<span class="tgl-premiere-badge" data-premiere-label>
<strong>Episode 3</strong> &mdash; Re-narrated edition premiering Dec 2026 on Galaxy YouTube
</span>
</div>
</div>
<div class="tgl-stills">
<img src="/images/this-galactic-life/ep3_agy_propose.png" alt="AI coding agent proposing the Galaxy Datamash, Compute on Rows, and ggplot2 pipeline via Galaxy MCP" />
<img src="/images/this-galactic-life/ep3_galaxy_provenance.png" alt="Full Galaxy provenance graph and inspectable dataset history executed by the AI agent" />
</div>
</div>
<div class="tgl-ep1-info">
<div class="tgl-eyebrow">Season 1 &bull; Episode 3 &bull; Runtime 3:08</div>
<h3>AI Coding Agents Driving Real Galaxy Tools via Galaxy MCP</h3>
<p>
In Episode 3, Sam and Bam show how connecting an AI agent directly to <strong>Galaxy</strong> via the
<strong>Galaxy Model Context Protocol (<span class="tgl-code tgl-code--dark">galaxy-mcp</span>)</strong> and <strong>Galaxy Skills (<span class="tgl-code tgl-code--dark">galaxy-skills</span>)</strong> gives you the speed of an autonomous agent
with 100% of Galaxy&rsquo;s inspectable scientific provenance.
</p>
<ul class="tgl-ep1-list">
<li>
<strong>Act I — Connecting to Galaxy MCP:</strong> Sam connects the agent to <span class="tgl-code tgl-code--dark">usegalaxy.org</span> and creates a clean, tracked Galaxy history in real time.
</li>
<li>
<strong>Act II — Agent-Driven Tool Execution:</strong> Instead of writing opaque throwaway scripts, the agent proposes and executes pinned Galaxy tools (<span class="tgl-code tgl-code--dark">Datamash</span>, <span class="tgl-code tgl-code--dark">Compute on Rows</span>, and <span class="tgl-code tgl-code--dark">ggplot2</span>) only after user confirmation.
</li>
<li>
<strong>Act III — Full Provenance &amp; Workflow Extraction:</strong> Every step, parameter, and intermediate dataset is permanently recorded in the Galaxy history—winning over even a cynical Bam.
</li>
</ul>
<div class="tgl-cta-row">
<a class="tgl-cta-btn" href="/agents/">
Pick Your Agent &amp; Connect &rarr;
</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" href="/agents/orbit/">
Download Orbit App &rarr;
</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" data-youtube-cta="3" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">
Galaxy YouTube &nearr;
</a>
</div>
</div>
</div>
</div>
</div>
</section>

<section id="episode-4" class="tgl-band tgl-band--symperc focus-scope-dark">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">07 // Episode 4</span>
<h2 class="tgl-sec-title">&ldquo;Build Your Own Tool — User-Defined Tools in Galaxy&rdquo;</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-ep1-panel">
<div class="tgl-ep1-grid">
<div>
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" on .tgl-player-card -->
<div class="tgl-player-card" data-episode="4" data-youtube-id="" data-episode-title="Episode 4: Build Your Own Tool — User-Defined Tools in Galaxy">
<img class="tgl-player-poster" src="/images/this-galactic-life/ep4_agent_udt.png" alt="Episode 4 poster still: AI coding agent writing and registering a containerized GalaxyUserTool via Galaxy MCP" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-top">
<span class="tgl-player-kicker"><span class="tgl-on-air-dot"></span> Episode 4 &bull; YouTube Premiere</span>
<span class="tgl-player-runtime">01:49</span>
</div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-yt-medallion">
<svg viewBox="0 0 24 24" width="24" height="24" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg>
</span>
</div>
<div class="tgl-player-bottom">
<span class="tgl-premiere-badge" data-premiere-label>
<strong>Episode 4</strong> &mdash; Re-narrated edition premiering Dec 2026 on Galaxy YouTube
</span>
</div>
</div>
<div class="tgl-stills">
<img src="/images/this-galactic-life/ep4_no_udt.png" alt="Act I: Hitting a missing-tool wall on usegalaxy.org before enabling User-Defined Tools" />
<img src="/images/this-galactic-life/ep4_udt_editor.png" alt="Writing a containerized GalaxyUserTool YAML inside Galaxy's Custom Tools Editor" />
</div>
</div>
<div class="tgl-ep1-info">
<div class="tgl-eyebrow">Season 1 &bull; Episode 4 &bull; Runtime 1:49</div>
<h3>Create Tools Completely Out of the Blue — In YAML or With Your AI Agent</h3>
<p>
In Episode 4, Bam hits a classic bioinformatics wall during an ATAC-seq analysis on <span class="tgl-code tgl-code--dark">usegalaxy.org</span>: his <span class="tgl-code tgl-code--dark">reads.bam</span> uses <span class="tgl-code tgl-code--dark">chr1</span>, his <span class="tgl-code tgl-code--dark">genes.gff3</span> uses plain <span class="tgl-code tgl-code--dark">1</span>, and there is no installed tool to map GFF3 sequence names from a lookup table. Sam explains <strong>User-Defined Tools (UDTs)</strong>—letting any user create a brand-new containerized Galaxy tool completely out of the blue!
</p>
<ul class="tgl-ep1-list">
<li>
<strong>Act I — Hitting the Wall Without UDTs:</strong> Bam searches the tool panel on <span class="tgl-code tgl-code--dark">usegalaxy.org</span> and finds no matching GFF3 mapper—and no <em>Custom Tools</em> icon in the Activity Bar.
</li>
<li>
<strong>Act II — Apply Once (<span class="tgl-code tgl-code--dark">udt-signup.galaxyproject.org</span>):</strong> Sam shows how a quick beta request enables <strong>User-Defined Tools</strong> on your Galaxy account.
</li>
<li>
<strong>Act III — Build in YAML <em>or</em> Ask Your Agent:</strong> Write a short <span class="tgl-code tgl-code--dark">class: GalaxyUserTool</span> YAML in Galaxy&rsquo;s <em>Tool Editor</em>—or, if like most people you hate writing YAML, describe the tool to your AI agent (<span class="tgl-code tgl-code--dark">udt-authoring</span> + <span class="tgl-code tgl-code--dark">galaxy-mcp</span> <span class="tgl-code tgl-code--dark">create_user_tool</span>) and run it immediately with full provenance!
</li>
</ul>
<div class="tgl-cta-row">
<a class="tgl-cta-btn" href="https://udt-signup.galaxyproject.org/" target="_blank" rel="noopener noreferrer">
Apply for UDT Beta Access &nearr;
</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" href="/tools/user-defined-tools/">
User-Defined Tools Docs &rarr;
</a>
<a class="tgl-cta-btn tgl-cta-btn--ghost" data-youtube-cta="4" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">
Galaxy YouTube &nearr;
</a>
</div>
</div>
</div>
</div>
</div>
</section>

<section class="tgl-unified-cta focus-scope-dark">
<div class="tgl-container">
<div class="tgl-unified-box">
<div>
<div class="tgl-eyebrow">Ready to Try It Yourself?</div>
<h2>Use Galaxy from your AI agent with full reproducibility &mdash; pick your agent, connect in 2 minutes.</h2>
<p>
Whether you prefer a standalone desktop app (<strong>Orbit</strong>) or your favorite coding harness (<strong>Claude Code</strong>, <strong>Codex CLI</strong>, <strong>Antigravity</strong>, <strong>Claude Desktop</strong>, <strong>Cursor</strong>, or <strong>Pi</strong>), every tool run and containerized UDT lands in a shareable Galaxy history.
</p>
</div>
<div class="tgl-unified-cards">
<a class="tgl-action-tile tgl-action-tile--primary" href="/agents/">
<span class="tgl-tile-label">
<strong>1. Pick Your AI Agent &amp; Connect in 2 Minutes</strong>
<span>Step-by-step setup for Orbit, Claude, Codex, Antigravity, Cursor &amp; Pi</span>
</span>
<span>&rarr;</span>
</a>
<a class="tgl-action-tile" href="/agents/orbit/">
<span class="tgl-tile-label">
<strong>2. Download Orbit Desktop App</strong>
<span>Built-in Galaxy MCP &amp; skills for macOS, Linux, and Windows — no terminal needed</span>
</span>
<span>&rarr;</span>
</a>
<a class="tgl-action-tile" href="/tools/user-defined-tools/">
<span class="tgl-tile-label">
<strong>3. Author Containerized User-Defined Tools (UDTs)</strong>
<span>Read the UDT guide &amp; request beta access at udt-signup.galaxyproject.org</span>
</span>
<span>&rarr;</span>
</a>
</div>
</div>
</div>
</section>

<section class="tgl-band">
<div class="tgl-container">
<div class="tgl-sec-head">
<span class="tgl-sec-badge">08 // Studio Set Credits</span>
<h2 class="tgl-sec-title">Bob Harris&rsquo;s &ldquo;SymPerc&rdquo; Studio Wall</h2>
<div class="tgl-sec-rule"></div>
</div>
<div class="tgl-credit-panel">
<div class="tgl-credit-swatch">
<img src="/images/this-galactic-life/studio_wall_tile.png" alt="Bob Harris SymPerc geometric pinwheel tessellation recolored in Galaxy Cerulean Blue and Galaxy Gold" />
</div>
<div class="tgl-credit-copy">
<h3>Mathematical Tessellation Backdrop by Bob Harris (<em>SymPerc</em>)</h3>
<p>
The tactile geometric relief wall behind Sam and Bam in Galaxy Studio Set A is adapted from
<strong>Bob Harris&rsquo;s <em>SymPerc</em> (Symmetric Percolation &amp; Tessel-Kaleidoscope)</strong> collection
(<a href="https://www.bumblebeagle.org/symperc/" target="_blank" rel="noopener noreferrer">bumblebeagle.org/symperc</a>),
celebrating a longtime pillar of the Penn State and Galaxy bioinformatics communities.
</p>
<p>
For <em>This Galactic Life</em>, the six-fold pinwheel rosettes and crystalline triangle lattices of
<span class="tgl-code">roi_36</span> were segmented and re-illuminated in <strong>Sam&rsquo;s Galaxy Cerulean Blue (<span class="tgl-code">#4E98D5</span>)</strong>,
<strong>Bam&rsquo;s Galaxy Amber-Yellow (<span class="tgl-code">#FEE225</span>)</strong>, and deep slate relief so the two hosts pop with
razor-sharp figure-ground contrast on air.
</p>
</div>
</div>
</div>
</section>
</div>

<script>
(function () {
  function initTglPlayers() {
    var cards = document.querySelectorAll('.tgl-player-card[data-youtube-id]');
    cards.forEach(function (card) {
      var ytId = (card.getAttribute('data-youtube-id') || '').trim();
      if (!ytId || card.getAttribute('data-bound') === '1') return;
      card.setAttribute('data-bound', '1');
      card.setAttribute('data-live', '1');
      card.setAttribute('role', 'button');
      card.setAttribute('tabindex', '0');
      var ep = card.getAttribute('data-episode') || '';
      var title = card.getAttribute('data-episode-title') || ('Episode ' + ep);
      card.setAttribute('aria-label', 'Play ' + title + ' on YouTube');

      var label = card.querySelector('[data-premiere-label]');
      if (label) {
        label.innerHTML = '<strong>Watch Episode ' + ep + '</strong> &mdash; Click to play HD YouTube broadcast';
      }

      if (ep) {
        var cta = document.querySelector('[data-youtube-cta="' + ep + '"]');
        if (cta) {
          cta.setAttribute('href', 'https://youtu.be/' + encodeURIComponent(ytId));
          cta.innerHTML = 'Watch on YouTube &nearr;';
        }
      }

      function mountEmbed() {
        var iframe = document.createElement('iframe');
        iframe.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(ytId) + '?autoplay=1&rel=0';
        iframe.title = title;
        iframe.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture';
        iframe.allowFullscreen = true;
        card.innerHTML = '';
        card.removeAttribute('role');
        card.removeAttribute('tabindex');
        card.appendChild(iframe);
      }

      card.addEventListener('click', mountEmbed);
      card.addEventListener('keydown', function (e) {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          mountEmbed();
        }
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initTglPlayers);
  } else {
    initTglPlayers();
  }
  document.addEventListener('astro:page-load', initTglPlayers);
})();
</script>
