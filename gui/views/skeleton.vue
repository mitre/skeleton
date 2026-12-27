<script setup>
import { inject, onMounted, ref } from "vue";

// Sends the requests of this page, with the login of the user
const $api = inject("$api");
const plugin = ref({});
const sampleVariable = ref("");
const error = ref("");
const isBusy = ref(false);

// The button is off while a request runs, and the page says when one has failed
async function run(request) {
  isBusy.value = true;
  error.value = "";
  try {
    await request();
  } catch (failure) {
    error.value = `The request failed: ${failure.message}`;
    console.error(failure);
  } finally {
    isBusy.value = false;
  }
}

// What Caldera knows about this plugin: the name of its folder and the description from hook.py
async function readPlugin() {
  plugin.value = (await $api.get("/api/v2/plugins/skeleton")).data;
}

// A sample request to the plugin itself. app/skeleton_api.py answers it with what it got
async function sampleFunction() {
  const response = await $api.post("/api/v2/plugins/skeleton/mirror", { message: "You clicked the button!" });
  sampleVariable.value = response.data.message;
}

onMounted(() => run(readPlugin));
</script>

<template lang="pug">
.content
  h2.is-capitalized {{ plugin.name }}
  p {{ plugin.description }}
  hr
  button.button.is-primary.is-small(type="button" :disabled="isBusy" @click="run(sampleFunction)") Click Me
  p.mt-4(v-if="sampleVariable") {{ sampleVariable }}
  p.has-text-danger.mt-4(v-if="error" role="alert") {{ error }}
</template>

<style scoped>
/* The page follows the window, so nothing here has a fixed width. A line ends where it is still easy to read, and a long word is broken. */
.content > * {
  overflow-wrap: anywhere;
}
p {
  max-width: 75ch;
}
</style>
