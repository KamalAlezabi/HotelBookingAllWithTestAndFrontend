import axios from 'axios'

const API_URL = 'http://127.0.0.1:8000/hotels'

/** 🔍 For public hotel search — no auth */
export async function searchHotels(params = {}) {
  const response = await axios.get(API_URL + '/search', { params })
  return response.data
}

/** 🏨 For manager — requires token */
export async function getHotels(token: string) {
  return axios.get(API_URL, {
    headers: { Authorization: `Bearer ${token}` }
  })
}

export async function createHotel(data: any, token: string) {
  return axios.post(API_URL, data, {
    headers: { Authorization: `Bearer ${token}` }
  })
}

export async function deleteHotel(id: number, token: string) {
  return axios.delete(`${API_URL}/${id}`, {
    headers: { Authorization: `Bearer ${token}` }
  })
}
