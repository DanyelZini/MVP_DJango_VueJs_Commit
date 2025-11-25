<template>
  <div class="rooms">
    <h2>Salas Disponíveis</h2>
    <button @click="logout" class="logout-btn">Sair</button>
    
    <div class="create-room">
      <input v-model="newRoomName" placeholder="Nome da sala" />
      <button @click="createRoom">Criar Sala</button>
    </div>

    <ul v-if="rooms.length">
      <li v-for="room in rooms" :key="room.id">
        <strong>{{ room.name }}</strong> - {{ room.participants.length }}/4 jogadores
        <button @click="joinRoom(room.id)" :disabled="room.participants.length >= 4">
          Entrar
        </button>
      </li>
    </ul>
    <p v-else>Nenhuma sala disponível. Crie uma!</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { useRouter } from 'vue-router';
import apiClient from '../api/axios';

const router = useRouter();
const rooms = ref([]);
const newRoomName = ref('');

const fetchRooms = async () => {
  try {
    const response = await apiClient.get('/game/rooms/');
    rooms.value = response.data;
  } catch (err) {
    console.error('Erro ao buscar salas:', err);
  }
};

const createRoom = async () => {
  if (!newRoomName.value) return;
  try {
    await apiClient.post('/game/rooms/create/', { name: newRoomName.value });
    newRoomName.value = '';
    fetchRooms();
  } catch (err) {
    alert('Erro ao criar sala');
  }
};

const joinRoom = async (roomId) => {
  try {
    await apiClient.post(`/game/rooms/${roomId}/join/`);
    fetchRooms();
    alert('Entrou na sala!');
  } catch (err) {
    alert(err.response?.data?.detail || 'Erro ao entrar na sala');
  }
};

const logout = () => {
  localStorage.removeItem('token');
  router.push('/login');
};

onMounted(fetchRooms);
</script>

<style scoped>
.rooms {
  max-width: 600px;
  margin: 50px auto;
}
.logout-btn {
  float: right;
  background: #f44336;
  color: white;
  padding: 8px 16px;
  border: none;
  cursor: pointer;
}
.create-room {
  margin: 20px 0;
}
.create-room input {
  padding: 8px;
  width: 70%;
}
.create-room button {
  padding: 8px 16px;
  background: #42b983;
  color: white;
  border: none;
  cursor: pointer;
}
ul {
  list-style: none;
  padding: 0;
}
li {
  background: #f5f5f5;
  padding: 15px;
  margin: 10px 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
li button {
  padding: 8px 16px;
  background: #2196f3;
  color: white;
  border: none;
  cursor: pointer;
}
li button:disabled {
  background: #ccc;
  cursor: not-allowed;
}
</style>
