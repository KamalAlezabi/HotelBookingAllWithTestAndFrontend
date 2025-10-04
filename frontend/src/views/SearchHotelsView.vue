<template>
  <form @submit.prevent="searchHotels">
    <h2>Search for Hotels</h2>

    <input v-model="location" type="text" placeholder="Location" />

    <input v-model="checkIn" type="date" />
    <input v-model="checkOut" type="date" />

    <input v-model="features" type="text" placeholder="Features (comma separated)" />

    <button type="submit">Search</button>

    <div v-if="results.length">
      <h3>Results:</h3>
      <ul>
        <li v-for="hotel in results" :key="hotel.id">
          {{ hotel.name }} – {{ hotel.location }} – Features: {{ hotel.features.join(', ') }}
        </li>
      </ul>
    </div>
  </form>
</template>

<script>
export default {
  data() {
    return {
      location: '',
      checkIn: '',
      checkOut: '',
      features: '',
      results: []
    }
  },
  methods: {
    async searchHotels() {
      const params = new URLSearchParams();
      if (this.location) params.append("location", this.location);
      if (this.checkIn) params.append("check_in", this.checkIn);
      if (this.checkOut) params.append("check_out", this.checkOut);
      if (this.features) params.append("features", this.features);

      const response = await fetch(`http://127.0.0.1:8000/hotels/search?${params.toString()}`);
      this.results = await response.json();
    }
  }
}
</script>
