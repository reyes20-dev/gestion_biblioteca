// src/hooks/useLibros.js
import { useEffect, useState, useCallback } from "react";
import { getLibros, createLibro, updateLibro, deleteLibro } from "../services/api"; // Importar los nuevos métodos

export function useLibros() {
  const [libros, setLibros] = useState([]);
  const [loading, setLoading] = useState(true);

  // Función para cargar/recargar los libros (hacerla reutilizable)
  const cargarLibros = useCallback(async () => {
    setLoading(true);
    try {
        const data = await getLibros();
        setLibros(data);
    } catch (error) {
        console.error("Error al cargar libros:", error);
        setLibros([]); // Limpiar en caso de error
    } finally {
        setLoading(false);
    }
  }, []); // Dependencias vacías, solo se crea una vez

  useEffect(() => {
    cargarLibros();
  }, [cargarLibros]);

  // NUEVO: Manejador para crear un libro y actualizar la lista localmente
  const handleCreateLibro = async (libroData) => {
    try {
      const nuevoLibro = await createLibro(libroData);
      // Actualizar el estado añadiendo el nuevo libro
      setLibros(prevLibros => [...prevLibros, nuevoLibro]);
      return nuevoLibro;
    } catch (error) {
      console.error("Error al crear libro:", error);
      throw error;
    }
  };

  // NUEVO: Manejador para actualizar un libro
  const handleUpdateLibro = async (id, libroData) => {
    try {
      const libroActualizado = await updateLibro(id, libroData);
      // Actualizar el estado para reflejar el cambio en la lista
      setLibros(prevLibros => 
        prevLibros.map(libro => 
            libro.id === id ? { ...libro, ...libroActualizado } : libro
        )
      );
      return libroActualizado;
    } catch (error) {
      console.error("Error al actualizar libro:", error);
      throw error;
    }
  };

  // NUEVO: Manejador para eliminar un libro
  const handleDeleteLibro = async (id) => {
    try {
      await deleteLibro(id);
      // Eliminar de la lista localmente
      setLibros(prevLibros => prevLibros.filter(libro => libro.id !== id));
      return true;
    } catch (error) {
      console.error("Error al eliminar libro:", error);
      throw error;
    }
  };

  return { 
    libros, 
    loading, 
    cargarLibros, 
    handleCreateLibro, 
    handleUpdateLibro, 
    handleDeleteLibro 
  };
}