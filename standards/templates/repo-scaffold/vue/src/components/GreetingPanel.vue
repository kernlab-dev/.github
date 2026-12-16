<script setup lang="ts">
import { computed } from 'vue'
import { greet } from '../domain/greeting'

const props = withDefaults(defineProps<{ name?: string }>(), { name: 'world' })
const message = computed(() => greet(props.name))
</script>

<template>
  <p class="greeting">{{ message }}</p>
</template>

<style scoped>
.greeting {
  color: var(--color-text);
  font-size: 1.25rem;
}
</style>
