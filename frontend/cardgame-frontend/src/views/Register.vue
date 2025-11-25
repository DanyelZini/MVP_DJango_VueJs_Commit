<template>
  <div class="register">
    <h2>Cadastro</h2>
    <form @submit.prevent="register">
      <input v-model="username" type="text" placeholder="Usuário" required />
      <input v-model="email" type="email" placeholder="Email (opcional)" />
      <input v-model="password" type="password" placeholder="Senha" required />
      <button type="submit">Cadastrar</button>
    </form>
    <p v-if="error" class="error">{{ error }}</p>
    <router-link to="/login">Já tem conta? Faça login</router-link>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import apiClient from '../api/axios';

const router = useRouter();
const username = ref('');
const email = ref('');
const password = ref('');
const error = ref('');

const register = async () => {
  try {
    const response = await apiClient.post('/accounts/register/', {
      username: username.value,
      email: email.value,
      password: password.value,
    });
    localStorage.setItem('token', response.data.token);
    router.push('/rooms');
  } catch (err) {
    error.value = 'Erro ao cadastrar. Tente outro usuário.';
  }
};
</script>

<style scoped>
.register {
  max-width: 400px;
  margin: 50px auto;
  padding: 20px;
}
input {
  display: block;
  width: 100%;
  margin: 10px 0;
  padding: 10px;
}
button {
  width: 100%;
  padding: 10px;
  background: #42b983;
  color: white;
  border: none;
  cursor: pointer;
}
.error {
  color: red;
}
</style>
