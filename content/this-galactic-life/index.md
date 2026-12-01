---
title: "This Galactic Life"
tease: "Short animated episodes about reproducible science and AI agents in Galaxy, hosted by Sam and Bam."
subsites: [global]
autotoc: false
skip_title_render: true
full_bleed: true
og_image: /images/this-galactic-life/bio_studio_hero.png
---

<style>
.tgl-page {
  --tgl-dark: var(--color-galaxy-dark, #2c3143);
  --tgl-primary: var(--color-galaxy-primary, #25537b);
  --tgl-primary-hover: #1f4465;
  --tgl-gold: var(--color-galaxy-gold, #ffd700);
  --tgl-gold-hover: #d19e00;
  --tgl-fg: #3c3c3d;
  --tgl-fg-2: #4f4e50;
  --tgl-meta: #58585a;
  --tgl-border: rgba(37, 83, 123, 0.16);
  margin: -1.5rem -1.5rem 0;
  background-color: #141925;
  background-image:
    linear-gradient(180deg, rgba(16, 21, 33, 0.78) 0%, rgba(18, 24, 38, 0.84) 50%, rgba(16, 21, 33, 0.88) 100%),
    url('/images/this-galactic-life/studio_wall_tile.png');
  background-size: auto, 680px auto;
  background-position: top center;
  padding: 3rem 1.5rem 4rem;
}
@media (min-width: 640px) {
  .tgl-page {
    margin: -1.5rem -2rem 0;
    padding: 3.5rem 2rem 4.5rem;
  }
}
.prose .tgl-page :is(h1, h2, h3, p, img) {
  margin-top: 0;
  margin-bottom: 0;
}
.tgl-container {
  max-width: 64rem;
  margin: 0 auto;
}
.tgl-hero {
  margin-bottom: 2.75rem;
}
.tgl-hero-head {
  max-width: 44rem;
  margin-bottom: 1.75rem;
}
.prose .tgl-page h1.tgl-title {
  margin: 0 0 0.75rem;
  padding: 0;
  border: 0;
  font-size: clamp(2rem, 4vw, 2.75rem);
  font-weight: 700;
  line-height: 1.15;
  letter-spacing: -0.02em;
  color: #ffffff;
}
.prose .tgl-page p.tgl-lead {
  margin: 0 0 1.25rem;
  font-size: 1.125rem;
  line-height: 1.6;
  color: #dfe2ea;
}
.tgl-hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
}
.prose .tgl-page a.tgl-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  padding: 0.55rem 1.1rem;
  border-radius: 0.375rem;
  font-size: 0.9rem;
  font-weight: 700;
  text-decoration: none;
  border: 1px solid transparent;
  transition: background-color 0.15s ease, border-color 0.15s ease, color 0.15s ease;
}
.prose .tgl-page a.tgl-btn--gold {
  background: var(--tgl-gold);
  color: var(--tgl-dark);
}
.prose .tgl-page a.tgl-btn--gold:hover {
  background: #ffe24d;
  color: var(--tgl-dark);
  text-decoration: none;
}
.prose .tgl-page a.tgl-btn--dark-outline {
  background: rgba(255, 255, 255, 0.1);
  border-color: rgba(255, 255, 255, 0.38);
  color: #ffffff;
}
.prose .tgl-page a.tgl-btn--dark-outline:hover {
  background: rgba(255, 255, 255, 0.18);
  border-color: rgba(255, 255, 255, 0.6);
  color: #ffffff;
  text-decoration: none;
}
.prose .tgl-page a.tgl-btn--primary {
  background: var(--tgl-primary);
  color: #ffffff;
}
.prose .tgl-page a.tgl-btn--primary:hover {
  background: var(--tgl-primary-hover);
  color: #ffffff;
  text-decoration: none;
}
.prose .tgl-page a.tgl-btn--outline {
  background: #ffffff;
  border-color: var(--tgl-border);
  color: var(--tgl-primary);
}
.prose .tgl-page a.tgl-btn--outline:hover {
  border-color: var(--tgl-primary);
  background: #f6f9fc;
  color: var(--tgl-primary-hover);
  text-decoration: none;
}
.tgl-hero-media {
  overflow: hidden;
  border-radius: 0.5rem;
  border: 1px solid rgba(255, 255, 255, 0.16);
  background: #0d111a;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
}
.prose .tgl-page .tgl-hero-media img {
  width: 100%;
  max-height: 440px;
  object-fit: cover;
  display: block;
  border-radius: 0;
}
.tgl-section {
  margin-top: 2.75rem;
}
.prose .tgl-page h2.tgl-section-title {
  margin: 0 0 1.25rem;
  padding: 0;
  border: 0;
  font-size: 1.5rem;
  font-weight: 700;
  line-height: 1.3;
  color: #ffffff;
}
/* Standard Galaxy Hub card surface: uniform 1px border, rounded-lg, clean shadow */
.tgl-card {
  background: #ffffff;
  border: 1px solid var(--tgl-border);
  border-radius: 0.5rem;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.2);
  overflow: hidden;
  color: var(--tgl-fg);
}
.tgl-hosts-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 1.5rem;
}
@media (min-width: 720px) {
  .tgl-hosts-grid {
    grid-template-columns: 1fr 1fr;
  }
}
.tgl-host-card {
  display: grid;
  grid-template-columns: 120px 1fr;
  align-items: center;
  gap: 1.25rem;
  padding: 1.25rem;
}
@media (max-width: 480px) {
  .tgl-host-card {
    grid-template-columns: 1fr;
  }
}
.tgl-host-portrait {
  width: 120px;
  height: 120px;
  border-radius: 0.5rem;
  object-fit: cover;
  object-position: center 20%;
  border: 1px solid var(--tgl-border);
  display: block;
}
.prose .tgl-page h3.tgl-host-name {
  margin: 0 0 0.2rem;
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--tgl-dark);
}
.prose .tgl-page p.tgl-host-role {
  margin: 0 0 0.45rem;
  font-size: 0.85rem;
  font-weight: 700;
  color: var(--tgl-primary);
}
.prose .tgl-page p.tgl-host-bio {
  margin: 0;
  font-size: 0.95rem;
  line-height: 1.55;
  color: var(--tgl-fg-2);
}
.tgl-episodes-list {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}
.tgl-episode-card {
  display: grid;
  grid-template-columns: 1fr;
}
@media (min-width: 820px) {
  .tgl-episode-card {
    grid-template-columns: 360px 1fr;
  }
}
.tgl-player-card {
  position: relative;
  aspect-ratio: 16 / 9;
  width: 100%;
  height: 100%;
  background: #0d111a;
  overflow: hidden;
}
.tgl-player-card[data-live='1'] {
  cursor: pointer;
}
.tgl-player-poster {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.tgl-player-scrim {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(13, 17, 26, 0.25) 0%, rgba(13, 17, 26, 0.15) 45%, rgba(13, 17, 26, 0.82) 100%);
  pointer-events: none;
}
.tgl-player-center {
  position: absolute;
  inset: 0;
  display: flex;
  align-items: center;
  justify-content: center;
  pointer-events: none;
}
.tgl-play-icon {
  width: 48px;
  height: 48px;
  border-radius: 999px;
  background: rgba(44, 49, 67, 0.88);
  border: 1px solid rgba(255, 255, 255, 0.35);
  display: inline-flex;
  align-items: center;
  justify-content: center;
}
.tgl-player-bottom {
  position: absolute;
  left: 0.75rem;
  right: 0.75rem;
  bottom: 0.65rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.5rem;
  font-size: 0.78rem;
  color: #f0f1f4;
  pointer-events: none;
}
.tgl-player-card iframe {
  width: 100%;
  height: 100%;
  border: 0;
  display: block;
}
.tgl-episode-body {
  padding: 1.5rem;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 0.65rem;
}
.tgl-episode-meta {
  font-size: 0.82rem;
  font-weight: 700;
  color: var(--tgl-meta);
}
.prose .tgl-page h3.tgl-episode-title {
  margin: 0;
  font-size: 1.2rem;
  font-weight: 700;
  line-height: 1.35;
  color: var(--tgl-dark);
}
.prose .tgl-page p.tgl-episode-desc {
  margin: 0;
  font-size: 0.96rem;
  line-height: 1.6;
  color: var(--tgl-fg);
}
.tgl-episode-links {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-top: 0.35rem;
}
.tgl-footer-card {
  margin-top: 2.5rem;
  padding: 1.25rem 1.5rem;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  font-size: 0.9rem;
  color: var(--tgl-fg-2);
}
.tgl-footer-card p {
  margin: 0;
  max-width: 40rem;
}
.tgl-footer-card a {
  color: var(--tgl-primary);
  font-weight: 700;
  text-decoration: underline;
  text-underline-offset: 2px;
}
.tgl-footer-card a:hover {
  color: var(--tgl-primary-hover);
  text-decoration-color: var(--tgl-gold-hover);
}
</style>

<div class="tgl-page not-prose">
<div class="tgl-container">

<section class="tgl-hero focus-scope-dark">
<div class="tgl-hero-head">
<h1 class="tgl-title">This Galactic Life</h1>
<p class="tgl-lead">
Short animated episodes about reproducible science, AI coding agents, and Galaxy—hosted by Sam and Bam.
</p>
<div class="tgl-hero-actions">
<a class="tgl-btn tgl-btn--gold" href="/agents/">Use Galaxy with an AI agent &rarr;</a>
<a class="tgl-btn tgl-btn--dark-outline" href="#episodes">Browse episodes</a>
</div>
</div>
<div class="tgl-hero-media">
<img src="/images/this-galactic-life/bio_studio_hero.png" alt="Sam and Bam at their studio microphones in front of the Bob Harris SymPerc wall" />
</div>
</section>

<section id="hosts" class="tgl-section">
<h2 class="tgl-section-title">Hosts</h2>
<div class="tgl-hosts-grid">
<article class="tgl-card tgl-host-card">
<img class="tgl-host-portrait" src="/images/this-galactic-life/sam_portrait.png" alt="Sam, the blue optimist host" />
<div>
<h3 class="tgl-host-name">Sam</h3>
<p class="tgl-host-role">The optimist</p>
<p class="tgl-host-bio">
Enthusiastic about AI agents, open workflows, and showing how Galaxy keeps every analysis transparent and reproducible.
</p>
</div>
</article>
<article class="tgl-card tgl-host-card">
<img class="tgl-host-portrait" src="/images/this-galactic-life/bam_portrait.png" alt="Bam, the yellow cynic and bullshit detector" />
<div>
<h3 class="tgl-host-name">Bam</h3>
<p class="tgl-host-role">The cynic &amp; bullshit detector</p>
<p class="tgl-host-bio">
Skeptical of black-box AI pipelines, quick to call out irreproducible results, and unimpressed until he can inspect the provenance himself.
</p>
</div>
</article>
</div>
</section>

<section id="episodes" class="tgl-section">
<h2 class="tgl-section-title">Episodes</h2>
<div class="tgl-episodes-list">

<article id="episode-1" class="tgl-card tgl-episode-card">
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" -->
<div class="tgl-player-card" data-episode="1" data-youtube-id="" data-episode-title="Episode 1: When Destination Is Unknown, Journey Is Important">
<img class="tgl-player-poster" src="/images/this-galactic-life/bio_fish_fly.png" alt="Episode 1 still: the Bruegel fish flying between Sam and Bam" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-play-icon"><svg viewBox="0 0 24 24" width="22" height="22" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg></span>
</div>
<div class="tgl-player-bottom">
<span data-premiere-label>Premiering Dec 2026 on Galaxy YouTube</span>
<span>1:17</span>
</div>
</div>
<div class="tgl-episode-body">
<div class="tgl-episode-meta">Episode 1 &middot; 1:17</div>
<h3 class="tgl-episode-title">When Destination Is Unknown, Journey Is Important</h3>
<p class="tgl-episode-desc">
When you ask an AI agent to animate a flying fish from a Bruegel painting, you already know what you want, so how the agent got there barely matters. In science, you do not know the answer ahead of time: handing the exact same dataset to an agent under two different parameter choices can produce opposite conclusions, which is why recording every step is essential.
</p>
<div class="tgl-episode-links">
<a class="tgl-btn tgl-btn--primary" href="/agents/">Connect your AI agent &rarr;</a>
<a class="tgl-btn tgl-btn--outline" data-youtube-cta="1" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">Galaxy YouTube &nearr;</a>
</div>
</div>
</article>

<article id="episode-2" class="tgl-card tgl-episode-card">
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" -->
<div class="tgl-player-card" data-episode="2" data-youtube-id="" data-episode-title="Episode 2: Why Galaxy Is So Cool — Full Provenance">
<img class="tgl-player-poster" src="/images/this-galactic-life/ep2_galaxy_step4_plot.png" alt="Episode 2 still: scatterplot and tracked Galaxy history on usegalaxy.org" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-play-icon"><svg viewBox="0 0 24 24" width="22" height="22" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg></span>
</div>
<div class="tgl-player-bottom">
<span data-premiere-label>Premiering Dec 2026 on Galaxy YouTube</span>
<span>1:25</span>
</div>
</div>
<div class="tgl-episode-body">
<div class="tgl-episode-meta">Episode 2 &middot; 1:25</div>
<h3 class="tgl-episode-title">Why Galaxy Is So Cool: Full Provenance</h3>
<p class="tgl-episode-desc">
Sam walks a skeptical Bam through a live four-step analysis on usegalaxy.org—uploading data, grouping with Datamash, computing confidence intervals, and plotting with ggplot2—to show how Galaxy automatically records every tool version, parameter, and intermediate dataset so anyone can walk back through the history and verify a result.
</p>
<div class="tgl-episode-links">
<a class="tgl-btn tgl-btn--primary" href="https://usegalaxy.org/u/aun1/h/pirates-vs-temperature" target="_blank" rel="noopener noreferrer">Explore live history &nearr;</a>
<a class="tgl-btn tgl-btn--outline" href="/agents/stack/">Agentic stack &rarr;</a>
<a class="tgl-btn tgl-btn--outline" data-youtube-cta="2" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">Galaxy YouTube &nearr;</a>
</div>
</div>
</article>

<article id="episode-3" class="tgl-card tgl-episode-card">
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" -->
<div class="tgl-player-card" data-episode="3" data-youtube-id="" data-episode-title="Episode 3: When Agents Meet Galaxy — Reproducible AI Science">
<img class="tgl-player-poster" src="/images/this-galactic-life/ep3_agy_propose.png" alt="Episode 3 still: AI coding agent proposing pinned Galaxy tools via Galaxy MCP" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-play-icon"><svg viewBox="0 0 24 24" width="22" height="22" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg></span>
</div>
<div class="tgl-player-bottom">
<span data-premiere-label>Premiering Dec 2026 on Galaxy YouTube</span>
<span>3:08</span>
</div>
</div>
<div class="tgl-episode-body">
<div class="tgl-episode-meta">Episode 3 &middot; 3:08</div>
<h3 class="tgl-episode-title">When Agents Meet Galaxy: Reproducible AI Science</h3>
<p class="tgl-episode-desc">
Connecting an AI coding agent to Galaxy through Galaxy MCP and curated skills combines autonomous speed with Galaxy&rsquo;s full provenance. Instead of improvising throwaway local scripts, the agent proposes pinned Galaxy tools, asks for confirmation, and runs the entire analysis inside a shareable Galaxy history.
</p>
<div class="tgl-episode-links">
<a class="tgl-btn tgl-btn--primary" href="/agents/">Connect your AI agent &rarr;</a>
<a class="tgl-btn tgl-btn--outline" href="/agents/orbit/">Orbit desktop app &rarr;</a>
<a class="tgl-btn tgl-btn--outline" data-youtube-cta="3" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">Galaxy YouTube &nearr;</a>
</div>
</div>
</article>

<article id="episode-4" class="tgl-card tgl-episode-card">
<!-- Drop-day 1-line edit: set data-youtube-id="YOUR_YOUTUBE_ID" -->
<div class="tgl-player-card" data-episode="4" data-youtube-id="" data-episode-title="Episode 4: Build Your Own Tool — User-Defined Tools in Galaxy">
<img class="tgl-player-poster" src="/images/this-galactic-life/ep4_agent_udt.png" alt="Episode 4 still: authoring a containerized User-Defined Tool with an AI agent" />
<div class="tgl-player-scrim" aria-hidden="true"></div>
<div class="tgl-player-center" aria-hidden="true">
<span class="tgl-play-icon"><svg viewBox="0 0 24 24" width="22" height="22" fill="#ffffff"><path d="M8 5v14l11-7z" /></svg></span>
</div>
<div class="tgl-player-bottom">
<span data-premiere-label>Premiering Dec 2026 on Galaxy YouTube</span>
<span>1:49</span>
</div>
</div>
<div class="tgl-episode-body">
<div class="tgl-episode-meta">Episode 4 &middot; 1:49</div>
<h3 class="tgl-episode-title">Build Your Own Tool: User-Defined Tools in Galaxy</h3>
<p class="tgl-episode-desc">
When Bam hits a missing-tool wall during an ATAC-seq analysis on usegalaxy.org, Sam introduces User-Defined Tools (UDTs). Once enabled on your account, you can wrap any container and command in a short YAML definition—or ask your AI agent to write and register the tool via Galaxy MCP—and run it immediately with full provenance.
</p>
<div class="tgl-episode-links">
<a class="tgl-btn tgl-btn--primary" href="https://udt-signup.galaxyproject.org/" target="_blank" rel="noopener noreferrer">Apply for UDT beta &nearr;</a>
<a class="tgl-btn tgl-btn--outline" href="/tools/user-defined-tools/">UDT documentation &rarr;</a>
<a class="tgl-btn tgl-btn--outline" data-youtube-cta="4" href="https://www.youtube.com/@GalaxyProject" target="_blank" rel="noopener noreferrer">Galaxy YouTube &nearr;</a>
</div>
</div>
</article>

</div>
</section>

<div class="tgl-card tgl-footer-card">
<p>
Studio wall background adapted from Bob Harris&rsquo;s <em>SymPerc</em> geometric tessellations (<a href="https://www.bumblebeagle.org/symperc/" target="_blank" rel="noopener noreferrer">bumblebeagle.org/symperc</a>).
</p>
<a href="/agents/">Get started with Agentic Galaxy &rarr;</a>
</div>

</div>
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
        label.textContent = 'Watch Episode ' + ep + ' on YouTube';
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
