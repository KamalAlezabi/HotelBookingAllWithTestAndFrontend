<template>
  <div class="max-w-md mx-auto p-6 bg-white shadow-md rounded">
    <h2 class="text-2xl font-bold text-center mb-4">Login</h2>
    <form @submit.prevent="login" class="space-y-4">
      <div>
        <label class="block mb-1 font-medium">Username:</label>
        <input v-model="username" type="text" class="w-full p-2 border rounded" required />
      </div>
      <div>
        <label class="block mb-1 font-medium">Password:</label>
        <input v-model="password" type="password" class="w-full p-2 border rounded" required />
      </div>
      <button class="w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700">Login</button>
    </form>

    <div v-if="error" class="text-red-600 mt-4">{{ error }}</div>
  </div>
</template>

<script>
import axios from 'axios';
const BASE_URL = 'http://127.0.0.1:8000';

export default {
  name: 'LoginForm',
  data() {
    return {
      username: '',
      password: '',
      error: ''
    };
  },
  methods: {
  async login() {
    try {
      const response = await axios.post(`${BASE_URL}/auth/login`, {
        username: this.username,
        password: this.password
      });

      localStorage.setItem('token', response.data.access_token);

      console.log('Token stored:', response.data.access_token);

      this.$router.push('/manager');
    } catch (err) {
      console.error('Login failed:', err);
      this.error = 'Invalid username or password.';
    }
  }
}};
</script>

<style scoped>
input, button {
  margin-top: 4px;
}
</style>
