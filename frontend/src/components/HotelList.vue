<template>
  <div class="hotel-list">
    <h2>Hotels</h2>
    <div v-if="hotels.length === 0">No hotels found.</div>
    <ul v-else>
      <li v-for="hotel in hotels" :key="hotel.id">
        <strong>{{ hotel.name }}</strong> — {{ hotel.location }}<br />
        Features: {{ hotel.features.join(', ') }}
      </li>
    </ul>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import axios from 'axios'

const hotels = ref([])

const fetchHotels = async () => {
  try {
    const response = await axios.get('http://127.0.0.1:8000/hotels/search')
    hotels.value = response.data
  } catch (error) {
    console.error('Failed to fetch hotels:', error)
  }
}

onMounted(() => {
  fetchHotels()
})
</script>

<style scoped>
.hotel-list {
  margin-top: 1rem;
}
</style>
