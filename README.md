# 🛡️ SecureHash: Plataforma de Validación de Integridad SHA-256

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Flask](https://img.shields.io/badge/Framework-Flask-green)
![Security](https://img.shields.io/badge/Focus-Cybersecurity-red)

## 📋 Descripción del Proyecto
SecureHash es una herramienta de ciberseguridad diseñada para verificar la **integridad de archivos digitales**. Utilizando el algoritmo de hash criptográfico **SHA-256**, el sistema permite comparar dos archivos binarios (source vs target) para detectar cualquier modificación no autorizada, corrupción de datos o inyección de malware.

El proyecto demuestra la aplicación práctica del **"Efecto Avalancha"** en criptografía: un cambio de un solo bit en la entrada altera drásticamente el hash de salida.

## 🚀 Características Técnicas
* **Algoritmo SHA-256:** Implementación estándar de la industria para firmas digitales.
* **Procesamiento en Streaming:** Lectura de archivos por bloques (chunks) para optimizar memoria RAM con archivos grandes.
* **Interfaz Enterprise:** Dashboard moderno con feedback visual inmediato (Bootstrap 5 + CSS Custom).
* **Zero-Storage Policy:** Los archivos se procesan en memoria volátil y nunca se guardan en el disco del servidor por seguridad.

## 🛠️ Tecnologías
* **Backend:** Python 3, Flask.
* **Frontend:** HTML5, Jinja2, Bootstrap 5, JavaScript.
* **Criptografía:** Librería `hashlib` nativa.

## 📦 Instalación y Uso Local

1.  **Clonar el repositorio:**
    ```bash
    git clone [https://github.com/danidlsc03/SecureHash-Integrity-Checker.git](https://github.com/danidlsc03/SecureHash-Integrity-Checker.git)
    cd SecureHash-Integrity-Checker
    ```

2.  **Instalar dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Ejecutar el servidor:**
    ```bash
    python app.py
    ```

4.  **Acceder:**
    Abre tu navegador en `http://127.0.0.1:5000`

## 📸 Capturas de Pantalla
![alt text](image-6.png)![alt text](image-7.png)![alt text](image-8.png)
![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)![alt text](image-3.png)
![alt text](image-4.png) ![alt text](image-5.png)

---
Desarrollado para la materia de **Seguridad Informática**.