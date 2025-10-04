import { createRouter, createWebHistory } from 'vue-router';
import LoginForm from '@/components/LoginForm.vue';
import HotelManager from '@/components/HotelManager.vue';


const routes = [
  { path: '/login', component: LoginForm },
  { path: '/manager', component: HotelManager },
  { path: '/', redirect: '/login' }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;



