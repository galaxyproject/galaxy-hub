<script setup lang="ts">
import { computed, ref, useId } from 'vue';
import { BadgeCheck, CircleCheck, CloudOff, Layers, MapPin, RefreshCw, Tag } from '@lucide/vue';
import { countryName } from '@/utils/countryName';
import { isLogoPath, platformInitials, scopeLabel } from '@/utils/platformLabels';
import { formatDataDateTime, statusView } from '@/utils/instances/statusView';
import { platformGroupLabels, type Platform } from './platformDirectory';

const props = defineProps<{ platform: Platform }>();
const now = new Date();
// The card link takes its accessible name from the card heading (see the template)
const titleId = `platform-card-title-${useId()}`;
const cardLink = ref<HTMLAnchorElement | null>(null);

// The badge bar sits above the card link so its native title tooltips receive hover.
// A click there still opens the card, like a click anywhere else on the card.
// Keyboard and screen reader users reach the page through the card link itself.
function openCard(event: MouseEvent) {
  if (event.defaultPrevented || event.button !== 0) return;
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  cardLink.value?.click();
}
const view = computed(() => statusView(props.platform.status, now));

// Tooltips on the card's badge bar: more detail than the card shows, in plain words
function statusTooltip(platform: Platform): string {
  const status = view.value;
  const checked = formatDataDateTime(platform.status?.lastChecked);
  return `${status.label}: ${status.description}${checked ? ` Last checked ${checked}.` : ''}`;
}

function versionTooltip(platform: Platform): string {
  const base = `Galaxy ${platform.galaxyVersion}, as reported by this server.`;
  return view.value.currentRelease ? `${base} This is a current Galaxy release.` : base;
}

function unique(values: (string | null | undefined)[]): string[] {
  return [...new Set(values.filter((value): value is string => Boolean(value)))];
}

function getGroupLabels(platform: Platform): string {
  return unique(platform.platforms?.map((inst) => inst.platform_group) ?? [])
    .map((group) => platformGroupLabels[group] || group)
    .join(', ');
}

function getLocationNames(platform: Platform): string {
  return unique(platform.platforms?.map((inst) => inst.platform_location) ?? [])
    .map(countryName)
    .join(', ');
}

function teaserHtml(platform: Platform): string {
  return (platform.summaryHtml ?? '').replace(/<\/?a\b[^>]*>/gi, '');
}

// Only site image paths with "logo" in them (e.g. /images/logos/...) are shown, other images are figures; a logo that fails to load falls back too
const brokenLogos = ref(new Set<string>());

function showLogo(platform: Platform): boolean {
  return isLogoPath(platform.image) && !brokenLogos.value.has(platform.slug);
}

function onLogoError(platform: Platform) {
  brokenLogos.value = new Set(brokenLogos.value).add(platform.slug);
}

function getHostname(url: string): string {
  try {
    return new URL(url).hostname;
  } catch {
    return url;
  }
}
</script>

<template>
  <li class="group relative flex flex-col">
    <!--
      One link per card. It covers the whole card but holds no text of its own, and takes its
      accessible name from the heading. A link wrapped around the whole card would have all
      card text as its visible text, which an aria-label of only the title contradicts
      (WCAG 2.5.3 Label in Name, axe label-content-name-mismatch).
    -->
    <a
      ref="cardLink"
      :href="`/${platform.slug}/`"
      :aria-labelledby="titleId"
      class="absolute inset-0 z-[1] rounded-lg focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-solid focus-visible:outline-focus focus-visible:shadow-[0_0_0_2px_var(--color-focus-inner)]"
    ></a>
    <div
      class="flex min-w-0 flex-1 flex-col rounded-lg border-1 border-line bg-surface-raised py-4 pr-4 pl-[18px] text-inherit shadow-[0_1px_2px_rgb(0_0_0/0.05)] transition-[box-shadow,border-color] duration-200 group-hover:border-chicago-300 group-hover:shadow-[0_4px_6px_rgb(0_0_0/0.08)]"
    >
      <span
        aria-hidden="true"
        class="pointer-events-none absolute top-3 bottom-3 -left-px w-[3px] scale-y-0 rounded-r-[2px] bg-galaxy-gold transition-transform duration-200 group-focus-within:scale-y-100 group-hover:scale-y-100 motion-reduce:transition-none"
      ></span>
      <div class="flex items-start gap-3">
        <img
          v-if="showLogo(platform)"
          :src="platform.image ?? undefined"
          alt=""
          width="96"
          height="40"
          loading="lazy"
          decoding="async"
          class="h-10 w-24 shrink-0 rounded-md bg-[#f3f4f6] object-contain object-left p-1"
          @error="onLogoError(platform)"
        />
        <div
          v-else
          aria-hidden="true"
          class="flex size-10 shrink-0 items-center justify-center rounded-md bg-surface-tint text-sm font-bold text-fg-brand"
        >
          {{ platformInitials(platform.title) }}
        </div>
        <div class="min-w-0 flex-1">
          <h3
            :id="titleId"
            class="text-h3 font-semibold text-fg-strong break-words group-hover:underline group-hover:decoration-galaxy-gold group-hover:decoration-2"
          >
            {{ platform.title || 'Galaxy Server' }}
          </h3>
          <div class="mt-1 flex flex-wrap items-center gap-x-2 gap-y-1">
            <span
              v-if="platform.scope"
              class="rounded-full bg-surface-tint px-2 py-0.5 text-micro font-bold text-fg-brand"
            >
              {{ scopeLabel(platform.scope) }}
            </span>
            <span v-if="getGroupLabels(platform)" class="text-meta text-fg-meta">
              {{ getGroupLabels(platform) }}
            </span>
            <span
              v-if="platform.operative === false"
              class="rounded-md border border-line px-1.5 py-0.5 text-micro font-medium text-fg-meta"
            >
              Inactive
            </span>
          </div>
        </div>
      </div>
      <p
        v-if="platform.summaryHtml"
        class="mt-[12px] text-meta text-fg-2 line-clamp-3 pb-4 mb-3"
        v-html="teaserHtml(platform)"
      ></p>
      <div
        v-if="view.showIcons || platform.tierLabel || platform.galaxyVersion"
        class="status-icons mt-auto flex flex-wrap items-center gap-2 border-t border-line pt-3 text-micro"
      >
        <ul
          v-if="view.showIcons || platform.galaxyVersion || platform.tierLabel"
          class="relative z-[2] m-0 inline-flex cursor-pointer list-none items-center divide-x divide-line rounded-[999px] border border-line p-0 py-0.5 font-medium whitespace-nowrap text-fg-2"
          :aria-label="`Status of ${platform.title}`"
          @click="openCard"
        >
          <li v-if="view.showIcons" :title="statusTooltip(platform)" class="px-2">
            <span class="inline-flex items-center gap-1" :data-status="view.state">
              <CircleCheck v-if="view.state === 'up'" :size="13" aria-hidden="true" class="text-green-700" />
              <RefreshCw v-else-if="view.state === 'checking'" :size="13" aria-hidden="true" />
              <CloudOff v-else-if="view.state === 'down'" :size="13" aria-hidden="true" />
              {{ view.label }}
            </span>
          </li>
          <li v-if="platform.galaxyVersion" :title="versionTooltip(platform)" class="px-2">
            <span class="inline-flex items-center gap-1">
              <BadgeCheck v-if="view.currentRelease" :size="13" aria-hidden="true" class="text-galaxy-primary" />
              <Tag v-else :size="13" aria-hidden="true" />
              <span class="sr-only">Galaxy </span>{{ platform.galaxyVersion }}
              <span v-if="view.currentRelease" class="sr-only">, current release</span>
            </span>
          </li>
          <li v-if="platform.tierLabel" :title="platform.tierLabel" class="px-2">
            <span class="inline-flex items-center gap-1">
              <Layers :size="13" aria-hidden="true" />
              <span aria-hidden="true">T{{ platform.tier }}</span
              ><span class="sr-only">Tier {{ platform.tier }}</span>
            </span>
          </li>
        </ul>
      </div>
      <div
        class="flex items-end justify-between gap-3 text-meta text-fg-meta"
        :class="view.showIcons || platform.tierLabel || platform.galaxyVersion ? 'pt-2' : 'mt-auto pt-3'"
      >
        <span v-if="platform.url" class="min-w-0 flex-1 truncate pl-2">{{ getHostname(platform.url) }}</span>
        <span
          v-if="getLocationNames(platform)"
          class="ml-auto flex max-w-[65%] min-w-0 items-center justify-end gap-1 text-right"
        >
          <MapPin :size="14" aria-hidden="true" class="shrink-0" />
          <span class="truncate">{{ getLocationNames(platform) }}</span>
        </span>
      </div>
    </div>
  </li>
</template>
