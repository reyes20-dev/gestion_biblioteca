// fronted/src/page/homePage.jsx
import React, { useState } from 'react';
import { useLibros } from '../hooks/useLibros';
import LibroCard from '../components/libroCard';

// Componente de formulario para agregar un libro
const LibroForm = ({ onCreate }) => {
    const [titulo, setTitulo] = useState('');
    const [autor, setAutor] = useState('');
    const [anio, setAnio] = useState('');
    const [genero, setGenero] = useState('');

    const handleSubmit = async (e) => {
        e.preventDefault();
        
        // Validación básica
        if (!titulo || !autor || !anio || !genero) {
            alert("Por favor, rellene todos los campos.");
            return;
        }

        try {
            await onCreate({
                titulo,
                autor,
                anio: parseInt(anio), // Aseguramos que sea un número
                genero,
                disponible: true // Asumimos que los libros nuevos están disponibles
            });
            
            // Limpiar formulario
            setTitulo('');
            setAutor('');
            setAnio('');
            setGenero('');
            alert(`Libro "${titulo}" creado con éxito.`);
        } catch (error) {
            alert(`Error al crear libro: ${error.message}`);
            console.error(error);
        }
    };

    return (
        <form onSubmit={handleSubmit} className="bg-gray-100 p-6 rounded-lg shadow-xl mb-8">
            <h2 className="text-2xl font-bold mb-4 text-indigo-700">Añadir Nuevo Libro</h2>
            <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                <input
                    type="text"
                    placeholder="Título"
                    value={titulo}
                    onChange={(e) => setTitulo(e.target.value)}
                    className="p-3 border border-gray-300 rounded focus:ring-indigo-500 focus:border-indigo-500"
                />
                <input
                    type="text"
                    placeholder="Autor"
                    value={autor}
                    onChange={(e) => setAutor(e.target.value)}
                    className="p-3 border border-gray-300 rounded focus:ring-indigo-500 focus:border-indigo-500"
                />
                <input
                    type="number"
                    placeholder="Año"
                    value={anio}
                    onChange={(e) => setAnio(e.target.value)}
                    className="p-3 border border-gray-300 rounded focus:ring-indigo-500 focus:border-indigo-500"
                />
                <input
                    type="text"
                    placeholder="Género"
                    value={genero}
                    onChange={(e) => setGenero(e.target.value)}
                    className="p-3 border border-gray-300 rounded focus:ring-indigo-500 focus:border-indigo-500"
                />
            </div>
            <button
                type="submit"
                className="mt-4 w-full bg-indigo-600 hover:bg-indigo-700 text-white font-bold py-3 px-4 rounded transition duration-150 shadow-md"
            >
                Guardar Libro
            </button>
        </form>
    );
};


function HomePage() {
    // Extraemos las funciones de manejo CRUD del hook
    const { libros, loading, handleCreateLibro, handleDeleteLibro } = useLibros();

    return (
        <div className="container mx-auto p-4">
            <h1 className="text-4xl font-extrabold text-center text-indigo-700 my-6">
                Gestión de Biblioteca
            </h1>

            {/* Inyectamos la función de creación al formulario */}
            <LibroForm onCreate={handleCreateLibro} /> 

            {loading && (
                <div className="text-center text-lg text-gray-500 mt-10">Cargando libros...</div>
            )}

            {!loading && libros.length === 0 && (
                <div className="text-center text-lg text-gray-500 mt-10">No hay libros en la biblioteca. ¡Agrega uno!</div>
            )}

            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6 mt-6">
                {libros.map((libro) => (
                    // Inyectamos la función de eliminación a cada tarjeta
                    <LibroCard key={libro.id} libro={libro} onDelete={handleDeleteLibro} /> 
                ))}
            </div>
        </div>
    );
}

export default HomePage;