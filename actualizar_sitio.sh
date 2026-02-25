#!/bin/bash

echo "Preparando la actualización del sitio..."

# Opcional: Ejecutar el script de build localmente para verificar que funcione
cd "Habitec Haus"
python3 build_deploy.py
cd ..

echo "--------------------------------------------------------"
echo "Los archivos están listos. ¿Deseas actualizar el sitio en vivo a través de GitHub? (s/n)"
read respuesta

if [ "$respuesta" = "s" ] || [ "$respuesta" = "S" ]; then
    echo "Subiendo cambios a GitHub..."
    
    # Pide un mensaje sobre qué se actualizó
    echo "¿Qué cambios realizaste? (Ej. 'Actualizar planos C-Box y Gacetilla'):"
    read mensaje
    
    if [ -z "$mensaje" ]; then
        mensaje="Actualización del sitio web"
    fi
    
    git add .
    git commit -m "$mensaje"
    git push origin main
    
    echo "✅ ¡Cambios subidos a GitHub!"
    echo "Netlify detectará esta actualización y publicará el nuevo sitio en unos minutos automáticamente."
else
    echo "❌ Acción cancelada. No se subieron los cambios."
fi
