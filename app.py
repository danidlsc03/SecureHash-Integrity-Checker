import hashlib
from flask import Flask, render_template, request

app = Flask(__name__)

# Función auxiliar para calcular el Hash SHA-256
def calcular_hash(archivo_storage):
    sha256_hash = hashlib.sha256()
    
    # Leemos el archivo en bloques de 4096 bytes para no saturar la memoria RAM
    # si subes archivos muy pesados (como películas o ISOs)
    for byte_block in iter(lambda: archivo_storage.read(4096), b""):
        sha256_hash.update(byte_block)
    
    # IMPORTANTE: Regresamos el puntero del archivo al inicio por si necesitamos leerlo de nuevo
    archivo_storage.seek(0)
    
    return sha256_hash.hexdigest()

@app.route('/', methods=['GET', 'POST'])
def index():
    resultado = None
    
    if request.method == 'POST':
        # Verificamos que se hayan subido los dos archivos
        if 'archivo1' not in request.files or 'archivo2' not in request.files:
            return render_template('index.html', error="Por favor sube ambos archivos.")
        
        file1 = request.files['archivo1']
        file2 = request.files['archivo2']
        
        if file1.filename == '' or file2.filename == '':
            return render_template('index.html', error="No seleccionaste ningún archivo.")

        # Calculamos los hashes
        hash1 = calcular_hash(file1)
        hash2 = calcular_hash(file2)
        
        # Lógica de comparación
        son_iguales = (hash1 == hash2)
        
        resultado = {
            'nombre1': file1.filename,
            'hash1': hash1,
            'nombre2': file2.filename,
            'hash2': hash2,
            'iguales': son_iguales
        }

    return render_template('index.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)