<script setup lang="ts">
import PlatformDirectoryCard from './PlatformDirectoryCard.vue';
import PlatformDirectorySearch from './PlatformDirectorySearch.vue';
import type { Platform } from './platformDirectory';

const props = withDefaults(
  defineProps<{
    platforms: Platform[];
    // name -> platform slugs that provide that tool / reference (genome)
    toolIndex?: Record<string, string[]>;
    referenceIndex?: Record<string, string[]>;
    /** Pathname of the page the directory is on; the URL is only read and written while it matches. */
    path?: string;
    /** Page explaining each status icon (BRD-042). */
    methodologyUrl?: string;
  }>(),
  {
    toolIndex: () => ({}),
    referenceIndex: () => ({}),
    path: '/use/',
    methodologyUrl: '/usegalaxy/status-methodology/',
  }
);
</script>

<template>
  <PlatformDirectorySearch v-bind="props" v-slot="{ platforms: filteredPlatforms }">
    <ul class="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-6 m-0 p-0 list-none">
      <PlatformDirectoryCard v-for="platform in filteredPlatforms" :key="platform.slug" :platform="platform" />
    </ul>
  </PlatformDirectorySearch>
</template>
