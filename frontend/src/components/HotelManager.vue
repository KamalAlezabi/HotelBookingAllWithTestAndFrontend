<template>
  <div class="container">
    <!-- Header: Dashboard Title and Logout -->
    <div class="header-bar">
      <h2 class="title">Hotel Manager Dashboard  </h2>

    </div>

    <!-- Hotel Listing -->
    <div>
      <h3 class="section-title">List of Hotels</h3>
      <div v-if="hotels.length === 0" class="no-hotels">No hotels found.</div>
      <div class="hotel-grid">
        <div v-for="hotel in hotels" :key="hotel.id" class="hotel-card">
          <!-- Edit Form -->
          <div v-if="editingHotel && editingHotel.id === hotel.id" class="edit-form">
            <input v-model="editForm.name" class="form-input" />
            <input v-model="editForm.location" class="form-input" />
            <input v-model="editForm.features" class="form-input" placeholder="Comma-separated features" />
            <div class="form-actions">
              <button class="btn btn-success" @click="updateHotel(hotel.id)">Save</button>
              <button class="btn btn-secondary" @click="cancelEdit">Cancel</button>
            </div>
          </div>

          <!-- Hotel Info -->
          <div v-else>
            <h4 class="hotel-name">{{ hotel.name }}</h4>
            <p><strong>Location:</strong> {{ hotel.location }}</p>
            <p><strong>Features:</strong> {{ hotel.features.join(', ') }}</p>
            <div class="form-actions">
              <button class="btn btn-warning" @click="startEdit(hotel)">Edit</button>
              <button class="btn btn-danger" @click="deleteHotel(hotel.id)">Delete</button>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Hotel Creation Form at Bottom -->
    <div class="form-card">
      <h3 class="section-title">Add New Hotel</h3>
      <form @submit.prevent="createHotel" class="hotel-form">
        <div class="form-group">
          <label class="form-label">Name:</label>
          <input v-model="newHotel.name" class="form-input" required />
        </div>

        <div class="form-group">
          <label class="form-label">Location:</label>
          <input v-model="newHotel.location" class="form-input" required />
        </div>

        <div class="form-group">
          <label class="form-label">Features:</label>
          <input v-model="newHotel.features" class="form-input" placeholder="Comma-separated" />
        </div>

        <div class="form-actions">
          <button class="btn btn-primary">Create Hotel</button>
        </div>
      </form>
    </div>
          <button class="btn-logout" @click="logout">Logout</button>

  </div>
</template>


<script>
import axios from 'axios';
const BASE_URL = 'http://127.0.0.1:8000';

export default {
  name: 'HotelManager',
  data() {
    return {
      hotels: [],
      newHotel: { name: '', location: '', features: '' },
      editingHotel: null,
      editForm: { name: '', location: '', features: '' },
    };
  },
  mounted() {
    this.fetchHotels();
  },
  methods: {
    getAuthHeaders() {
      const token = localStorage.getItem('token');
      return { Authorization: `Bearer ${token}` };
    },
    async fetchHotels() {
      try {
        const res = await axios.get(`${BASE_URL}/hotels/search`, {
          headers: this.getAuthHeaders(),
        });
        this.hotels = res.data;
      } catch (err) {
        console.error('Error fetching hotels:', err);
      }
    },
    async createHotel() {
      try {
        const hotelData = {
          name: this.newHotel.name,
          location: this.newHotel.location,
          features: this.newHotel.features.split(',').map(f => f.trim())
        };
        await axios.post(`${BASE_URL}/hotels/`, hotelData, {
          headers: this.getAuthHeaders()
        });
        this.newHotel = { name: '', location: '', features: '' };
        this.fetchHotels();
      } catch (err) {
        console.error('Error creating hotel:', err);
      }
    },

    startEdit(hotel) {
      this.editingHotel = hotel;
      this.editForm = {
        name: hotel.name,
        location: hotel.location,
        features: hotel.features.join(', ')
      };
    },
    cancelEdit() {
      this.editingHotel = null;
    },
    async updateHotel(hotelId) {
      try {
        const updatedHotel = {
          name: this.editForm.name,
          location: this.editForm.location,
          features: this.editForm.features.split(',').map(f => f.trim())
        };
        await axios.put(`${BASE_URL}/hotels/${hotelId}`, updatedHotel, {
          headers: this.getAuthHeaders()
        });
        this.editingHotel = null;
        this.fetchHotels();
      } catch (err) {
        console.error('Error updating hotel:', err);
      }
    },
logout() {
  localStorage.removeItem('token');
  this.$router.push('/login');

},

    async deleteHotel(hotelId) {
      if (confirm('Are you sure you want to delete this hotel?')) {
        try {
          await axios.delete(`${BASE_URL}/hotels/${hotelId}`, {
            headers: this.getAuthHeaders()
          });
          this.fetchHotels();
        } catch (err) {
          console.error('Error deleting hotel:', err);
        }
      }
    }
  }
};
</script>

<style scoped>
.container {
  max-width: 900px;
  margin: 0 auto;
  padding: 24px;
}

.title {
  font-size: 28px;
  font-weight: bold;
  text-align: center;
  color: #1e3a8a;
  margin-bottom: 24px;
}

.section-title {
  font-size: 20px;
  font-weight: 600;
  margin-bottom: 16px;
}

.form-card {
  background-color: #f9fafb;
  border: 1px solid #d1d5db;
  padding: 24px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.05);
  margin-bottom: 32px;
}

.hotel-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
  max-width: 400px;
  margin: 0 auto;
}

.form-group {
  display: flex;
  align-items: center;
  gap: 8px;
}

.form-label {
  width: 80px;
  text-align: right;
  font-weight: 500;
}

.form-input {
  flex: 1;
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 4px;
}

.form-actions {
  display: flex;
  justify-content: center;
  gap: 12px;
  margin-top: 12px;
}

.hotel-grid {
  display: grid;
  gap: 20px;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
}

.hotel-card {
  background-color: #fff;
  border: 1px solid #e5e7eb;
  padding: 20px;
  border-radius: 12px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.05);
}

.hotel-name {
  font-size: 20px;
  font-weight: bold;
  color: #4338ca;
}

.btn {
  padding: 8px 16px;
  border-radius: 6px;
  border: none;
  cursor: pointer;
  font-weight: 500;
}

.btn-primary {
  background-color: #2563eb;
  color: white;
}

.btn-primary:hover {
  background-color: #1d4ed8;
}

.btn-success {
  background-color: #16a34a;
  color: white;
}

.btn-success:hover {
  background-color: #15803d;
}

.btn-secondary {
  background-color: #9ca3af;
  color: white;
}

.btn-secondary:hover {
  background-color: #6b7280;
}

.btn-warning {
  background-color: #f59e0b;
  color: white;
}

.btn-warning:hover {
  background-color: #d97706;
}

.btn-danger {
  background-color: #dc2626;
  color: white;
}
.btn-logout {
  background-color: #e53e3e;
  color: white;
  padding: 8px 16px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
}
.btn-logout:hover {
  background-color: #c53030;
}
.btn-danger:hover {
  background-color: #b91c1c;
}

.no-hotels {
  color: #6b7280;
  font-style: italic;
}
</style>
