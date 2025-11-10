// fronted/src/components/libroCard.jsx
import React from 'react';

// Se recibe el manejador de eliminación como prop
function LibroCard({ libro, onDelete }) { 
    
    // Función para manejar el clic en el botón Eliminar
    const handleDeleteClick = async () => {
        if (window.confirm(`¿Estás seguro de eliminar el libro: "${libro.titulo}"?`)) {
            try {
                // Llama a la función de eliminación del hook, pasándole el ID
                await onDelete(libro.id);
                alert(`Libro "${libro.titulo}" eliminado con éxito.`);
            } catch (error) {
                alert(`Error al eliminar: ${error.message}`);
                console.error('Error al eliminar el libro:', error);
            }
        }
    };
    
    return (
        <div className="bg-white p-4 rounded-lg shadow-lg border-l-4 border-indigo-500">
            <h3 className="text-xl font-bold text-gray-800">{libro.titulo}</h3>
            <p className="text-sm text-gray-600 mb-2">Autor: {libro.autor}</p>
            <div className="text-sm text-gray-700">
                <p>Año: {libro.anio}</p>
                <p>Género: {libro.genero}</p>
            </div>
            <div className={`mt-3 p-1 rounded text-center text-sm font-semibold ${libro.disponible ? 'bg-green-100 text-green-800' : 'bg-red-100 text-red-800'}`}>
                {libro.disponible ? 'Disponible' : 'Prestado'}
            </div>
            
            {/* NUEVO: Botón de Eliminar */}
            <button
                onClick={handleDeleteClick}
                className="mt-4 w-full bg-red-600 hover:bg-red-700 text-white font-bold py-2 px-4 rounded transition duration-150"
            >
                Eliminar
            </button>
        </div>
    );
}

export default LibroCard;