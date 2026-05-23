# FL Studio AI Co-Producer (Gemma 4 Edition)

Este proyecto convierte a la IA en un **Arquitecto de Sonido** para FL Studio. En lugar de generar audio estático, la IA genera **Piano Roll Scripts (.pys)** que puedes ejecutar directamente dentro de FL Studio para construir melodías, ritmos y automatizaciones con control total.

## 🚀 Características
- **Generación de .pys:** La IA escribe código Python que FL Studio entiende.
- **Arquitectura Híbrida:** Tú mantienes el control de los plugins y el mixer, la IA gestiona las notas y patrones.
- **Escucha Multimodal:** Puedes enviarle renders de tu proyecto (.wav/.mp3) y la IA analizará el audio para sugerir mejoras o generar nuevos scripts de ajuste.
- **Optimizado para Hardtekk/Jumpstyle:** Incluye ejemplos base para estos géneros.

## 🛠️ Requisitos
1. **FL Studio 21 o superior** (necesario para soporte de Piano Roll Scripts).
2. **Python 3.8+** instalado localmente.
3. Una **API Key de Lightning AI** con acceso al modelo `gemma-4-31B-it`.

## 📦 Instalación
1. Clona este repositorio o descarga los archivos.
2. Instala las dependencias:
   ```bash
   pip install requests
   ```
3. Configura tu API Key:
   ```bash
   export LIGHTNING_API_KEY="tu_key_aquí"
   ```

## 🎹 Cómo usar

### 1. Generar nuevos patrones
Pide a la IA que cree una estructura:
```bash
python producer_agent.py "Crea un patrón de batería Hardtekk agresivo a 160bpm con variaciones en el cuarto compás"
```
Esto generará un archivo `generated_pattern.pys`.

### 2. Análisis de Audio (Multimodal)
Si tienes algo que no suena del todo bien:
```bash
python producer_agent.py "El bajo suena muy débil en comparación con el kick, ¿puedes ajustarlo?" "./renders/test_mix.wav"
```
La IA escuchará el audio, te dará un análisis técnico y generará `adjustment.pys` para corregirlo.

### 3. Ejecución en FL Studio
1. Copia el archivo `.pys` generado a la carpeta de scripts de FL Studio:
   - **Windows:** `Documents/Image-Line/FL Studio/Settings/Scripts/Piano roll/`
   - **macOS:** `Documents/Image-Line/FL Studio/Settings/Scripts/Piano roll/`
2. En el Piano Roll de FL Studio, haz clic en la flecha de herramientas (esquina superior izquierda) -> **Scripts** -> Selecciona tu script.

## 📂 Archivos del Proyecto
- `producer_agent.py`: El cerebro que coordina la comunicación.
- `lightning_client.py`: Cliente para la API de Lightning AI (Gemma 4).
- `docs/pys_reference.md`: Guía técnica de cómo funciona la API de scripts de FL Studio.
- `*.pys`: Scripts de ejemplo listos para usar (Hardtekk Kick, Jumpstyle Bass, etc.).

---
*Desarrollado por Jules AI para productores que quieren llevar su flujo de trabajo al siguiente nivel.*
