// src/services/api.js
const API_URL = "http://127.0.0.1:8000"; // Aquí corre FastAPI

// Obtener todos los libros
export async function getLibros() {
  const res = await fetch(`${API_URL}/libros`);
  return await res.json();
}

// Buscar libro por id
export async function getLibroById(id) {
  const res = await fetch(`${API_URL}/libros/${id}`);
  if (!res.ok) {
    throw new Error('Libro no encontrado');
  }
  return await res.json();
}

// NUEVO: Crear un libro (POST)
export async function createLibro(libroData) {
  const res = await fetch(`${API_URL}/libros`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(libroData),
  });

  if (!res.ok) {
    const errorBody = await res.json();
    throw new Error(`Error al crear libro: ${errorBody.detail || res.statusText}`);
  }

  return await res.json(); // Devuelve el libro creado con su nuevo ID
}

// NUEVO: Actualizar un libro (PATCH)
export async function updateLibro(id, libroData) {
  const res = await fetch(`${API_URL}/libros/${id}`, {
    method: 'PATCH', // Usamos PATCH para enviar solo los campos modificados
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(libroData),
  });

  if (!res.ok) {
    const errorBody = await res.json();
    throw new Error(`Error al actualizar libro: ${errorBody.detail || res.statusText}`);
  }

  return await res.json(); // Devuelve el libro actualizado
}

// NUEVO: Eliminar un libro (DELETE)
export async function deleteLibro(id) {
  const res = await fetch(`${API_URL}/libros/${id}`, {
    method: 'DELETE',
  });

  if (!res.ok) {
    const errorBody = await res.json();
    throw new Error(`Error al eliminar libro: ${errorBody.detail || res.statusText}`);
  }

  return true; // Éxito (status 204 No Content)
}