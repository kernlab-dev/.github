<script setup lang="ts">
import GreetingPanel from '../components/GreetingPanel.vue'
</script>

<template>
  <main class="page">
    <h1>KernLab</h1>
    <GreetingPanel name="kernlab" />
  </main>
</template>

<style scoped>
.page {
  max-width: 48rem;
  margin: 4rem auto;
  padding: 0 var(--space-4);
}
</style>
