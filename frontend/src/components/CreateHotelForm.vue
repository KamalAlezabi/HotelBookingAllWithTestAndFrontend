<template>
  <div class="max-w-md mx-auto mt-8 p-6 bg-white shadow-md rounded">
    <h2 class="text-2xl font-bold mb-4 text-center">Add New Hotel</h2>
    <form @submit.prevent="submitForm">
      <div class="mb-4">
        <label class="block font-semibold mb-1">Hotel Name:</label>
        <input v-model="form.name" type="text" class="w-full p-2 border rounded" required />
      </div>

      <div class="mb-4">
        <label class="block font-semibold mb-1">Location:</label>
        <input v-model="form.location" type="text" class="w-full p-2 border rounded" required />
      </div>

      <div class="mb-4">
        <label class="block font-semibold mb-1">Features (comma separated):</label>
        <input v-model="form.features" type="text" class="w-full p-2 border rounded" />
      </div>

      <button type="submit" class="w-full bg-blue-600 text-white p-2 rounded hover:bg-blue-700">
        Create Hotel
      </button>
    </form>

    <p v-if="success" class="mt-4 text-green-600 font-semibold">Hotel created successfully!</p>
    <p v-if="error" class="mt-4 text-red-600 font-semibold">{{ error }}</p>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { createHotel } from '@/services/hotelService';

const form = ref({
  name: '',
  location: '',
  features: '',
});

const success = ref(false);
const error = ref('');

const submitForm = async () => {
  success.value = false;
  error.value = '';

  try {
    const token = localStorage.getItem('token') || '';
    const data = {
      name: form.value.name,
      location: form.value.location,
      features: form.value.features.split(',').map(f => f.trim()),
    };
    await createHotel(data, token);
    success.value = true;
    form.value = { name: '', location: '', features: '' }; // reset
  } catch (err: any) {
    error.value = err.response?.data?.detail || 'Failed to create hotel.';
  }
};
</script>
