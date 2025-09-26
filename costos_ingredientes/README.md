# 📄 Extracción de Costos desde PDF - Pollos Bandidos

Este sistema te permite extraer costos de ingredientes desde tu archivo PDF y convertirlos a formato CSV y JSON para usar en el sistema de recetas.

## 📁 Archivos del Sistema

- `extraer_costos_pdf.py` - Extractor principal desde PDF
- `ingresar_costos_manual.py` - Ingreso manual de costos (alternativa)
- `requirements.txt` - Dependencias necesarias
- `costos_ingredientes.csv` - Archivo CSV generado (ordenado alfabéticamente)
- `../recetas/costos_ingredientes.json` - Archivo JSON para el sistema de recetas

## 🚀 Cómo Usar

### Opción 1: Extracción desde PDF (Recomendado)

1. **Instalar dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Colocar tu archivo PDF en esta carpeta**

3. **Ejecutar el extractor:**
   ```bash
   python extraer_costos_pdf.py
   ```

4. **Seguir las instrucciones en pantalla**

### Opción 2: Ingreso Manual (Si el PDF no funciona)

1. **Ejecutar el script manual:**
   ```bash
   python ingresar_costos_manual.py
   ```

2. **Elegir una opción:**
   - Ingresar costos uno por uno
   - Cargar desde archivo de texto simple

## 📋 Formatos Soportados

### PDF
- El PDF debe tener texto extraíble (no solo imágenes)
- Patrones reconocidos:
  - `Ingrediente $Costo`
  - `Ingrediente Costo $`
  - `Ingrediente Costo pesos`

### Archivo de Texto
Formato simple: `Ingrediente,Costo` por línea
```
pollo,8.50
arroz,2.30
cebolla,1.20
```

## 🔧 Funciones Disponibles

### Extractor PDF (`extraer_costos_pdf.py`)

1. **Extraer costos desde PDF**
   - Detecta automáticamente archivos PDF
   - Extrae texto y busca patrones de costos
   - Crea CSV y JSON automáticamente

2. **Ver ingredientes ordenados**
   - Muestra todos los ingredientes en orden alfabético
   - Formato limpio y organizado

3. **Crear JSON para sistema de recetas**
   - Convierte CSV a formato JSON
   - Listo para usar en el gestor de recetas

### Ingreso Manual (`ingresar_costos_manual.py`)

1. **Ingresar costos manualmente**
   - Entrada uno por uno
   - Validación automática de datos

2. **Cargar desde archivo de texto**
   - Formato simple CSV
   - Procesamiento automático

3. **Ver ingredientes ordenados**
   - Muestra datos en orden alfabético

## 📊 Salida Generada

### CSV (costos_ingredientes.csv)
```csv
nombre,costo_por_kg
aceite,3.50
aguacate,8.00
ajo,4.50
arroz,2.50
...
```

### JSON (../recetas/costos_ingredientes.json)
```json
{
  "aceite": {
    "costo_por_kg": 3.50,
    "fecha_actualizacion": "2025-01-27 10:30:00"
  },
  "aguacate": {
    "costo_por_kg": 8.00,
    "fecha_actualizacion": "2025-01-27 10:30:00"
  }
}
```

## 💡 Consejos para Mejor Extracción

### Si tu PDF no funciona bien:

1. **Verifica que tenga texto extraíble:**
   - Copia texto del PDF en un editor
   - Si no puedes copiar, es solo imagen

2. **Formato recomendado en PDF:**
   ```
   Pollo $8.50
   Arroz $2.30
   Cebolla $1.20
   ```

3. **Alternativa manual:**
   - Usa `ingresar_costos_manual.py`
   - Crea un archivo de texto simple
   - Formato: `ingrediente,costo`

## 🔄 Flujo de Trabajo

1. **Coloca tu PDF** en esta carpeta
2. **Ejecuta** `extraer_costos_pdf.py`
3. **Revisa** los ingredientes extraídos
4. **Usa** el sistema de recetas con tus costos reales

## 🆘 Solución de Problemas

### Error: "PyPDF2 no está instalado"
```bash
pip install PyPDF2 pandas
```

### Error: "No se encontraron ingredientes válidos"
- Verifica el formato del PDF
- Usa el ingreso manual como alternativa
- Crea un archivo de texto simple

### Error: "No se encontraron archivos PDF"
- Asegúrate de que el PDF esté en esta carpeta
- Verifica la extensión (.pdf)

## 📝 Notas Importantes

- **Orden alfabético automático:** Todos los ingredientes se ordenan alfabéticamente
- **Validación de datos:** Se verifica que los costos sean números válidos
- **Caracteres especiales:** Soporta ñ, á, é, í, ó, ú
- **Backup automático:** Se crean tanto CSV como JSON
- **Integración directa:** El JSON se guarda en la carpeta de recetas

¡Listo para usar con tu sistema de recetas de Pollos Bandidos! 🍗 