#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Extractor de Costos desde PDF - Pollos Bandidos
Convierte datos de costos desde PDF a CSV y JSON
"""

import pandas as pd
import json
import os
from datetime import datetime
import re

def extraer_desde_pdf(ruta_pdf):
    """
    Extrae datos de costos desde un archivo PDF
    Nota: Requiere que el PDF tenga texto extraíble
    """
    try:
        import PyPDF2
        print(f"📄 Extrayendo datos desde: {ruta_pdf}")
        
        with open(ruta_pdf, 'rb') as archivo:
            lector = PyPDF2.PdfReader(archivo)
            texto_completo = ""
            
            for pagina in lector.pages:
                texto_completo += pagina.extract_text()
        
        return procesar_texto_extraido(texto_completo)
        
    except ImportError:
        print("❌ Error: PyPDF2 no está instalado")
        print("💡 Instala con: pip install PyPDF2")
        return None
    except Exception as e:
        print(f"❌ Error al leer PDF: {e}")
        return None

def procesar_texto_extraido(texto):
    """
    Procesa el texto extraído del PDF para encontrar ingredientes y costos
    """
    print("🔍 Procesando texto extraído...")
    
    # Patrones comunes para encontrar ingredientes y costos
    patrones = [
        r'([A-Za-zÁáÉéÍíÓóÚúÑñ\s]+)\s*\$?\s*([\d,]+\.?\d*)',  # Nombre $costo
        r'([A-Za-zÁáÉéÍíÓóÚúÑñ\s]+)\s*([\d,]+\.?\d*)\s*\$',  # Nombre costo $
        r'([A-Za-zÁáÉéÍíÓóÚúÑñ\s]+)\s*([\d,]+\.?\d*)\s*pesos',  # Nombre costo pesos
    ]
    
    ingredientes = []
    
    for patron in patrones:
        coincidencias = re.findall(patron, texto, re.IGNORECASE)
        for coincidencia in coincidencias:
            nombre = coincidencia[0].strip()
            costo_str = coincidencia[1].replace(',', '')
            
            # Limpiar nombre
            nombre = re.sub(r'\s+', ' ', nombre).strip()
            
            # Validar que sea un ingrediente válido
            if len(nombre) > 2 and nombre.lower() not in ['kg', 'gramos', 'pesos', 'dolares']:
                try:
                    costo = float(costo_str)
                    ingredientes.append({
                        'nombre': nombre,
                        'costo_por_kg': costo
                    })
                except ValueError:
                    continue
    
    return ingredientes

def crear_csv_desde_lista(ingredientes, archivo_salida):
    """
    Crea un archivo CSV desde la lista de ingredientes
    """
    if not ingredientes:
        print("❌ No se encontraron ingredientes válidos")
        return False
    
    # Crear DataFrame
    df = pd.DataFrame(ingredientes)
    
    # Ordenar alfabéticamente
    df = df.sort_values('nombre')
    
    # Guardar como CSV
    df.to_csv(archivo_salida, index=False, encoding='utf-8')
    
    print(f"✅ CSV creado: {archivo_salida}")
    print(f"📊 Total de ingredientes: {len(ingredientes)}")
    
    return True

def crear_json_desde_csv(archivo_csv, archivo_json):
    """
    Convierte CSV a formato JSON para el sistema de recetas
    """
    try:
        df = pd.read_csv(archivo_csv, encoding='utf-8')
        
        costos_json = {}
        for _, fila in df.iterrows():
            costos_json[fila['nombre'].lower()] = {
                "costo_por_kg": float(fila['costo_por_kg']),
                "fecha_actualizacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        
        with open(archivo_json, 'w', encoding='utf-8') as f:
            json.dump(costos_json, f, ensure_ascii=False, indent=2)
        
        print(f"✅ JSON creado: {archivo_json}")
        return True
        
    except Exception as e:
        print(f"❌ Error al crear JSON: {e}")
        return False

def mostrar_ingredientes_ordenados(archivo_csv):
    """
    Muestra los ingredientes ordenados alfabéticamente
    """
    try:
        df = pd.read_csv(archivo_csv, encoding='utf-8')
        df = df.sort_values('nombre')
        
        print("\n📋 INGREDIENTES ORDENADOS ALFABÉTICAMENTE")
        print("=" * 60)
        
        for _, fila in df.iterrows():
            print(f"{fila['nombre']:<35} ${fila['costo_por_kg']:<10}")
        
        print(f"\n📊 Total: {len(df)} ingredientes")
        
    except Exception as e:
        print(f"❌ Error al mostrar ingredientes: {e}")

def menu_principal():
    """
    Menú principal del extractor
    """
    print("🍗 EXTRACTOR DE COSTOS DESDE PDF - POLLOS BANDIDOS")
    print("=" * 60)
    
    # Verificar archivos existentes
    archivos_pdf = [f for f in os.listdir('.') if f.lower().endswith('.pdf')]
    
    if archivos_pdf:
        print("\n📄 Archivos PDF encontrados:")
        for i, archivo in enumerate(archivos_pdf, 1):
            print(f"  {i}. {archivo}")
        
        print("\nOpciones:")
        print("1. Extraer costos desde PDF")
        print("2. Ver ingredientes ordenados (si existe CSV)")
        print("3. Crear JSON para sistema de recetas")
        print("4. Salir")
        
        opcion = input("\nSeleccione opción (1-4): ").strip()
        
        if opcion == '1':
            if len(archivos_pdf) == 1:
                pdf_seleccionado = archivos_pdf[0]
            else:
                try:
                    indice = int(input(f"Seleccione PDF (1-{len(archivos_pdf)}): ")) - 1
                    pdf_seleccionado = archivos_pdf[indice]
                except (ValueError, IndexError):
                    print("❌ Selección inválida")
                    return
            
            # Extraer datos
            ingredientes = extraer_desde_pdf(pdf_seleccionado)
            if ingredientes:
                # Crear CSV
                csv_file = "costos_ingredientes.csv"
                if crear_csv_desde_lista(ingredientes, csv_file):
                    # Crear JSON
                    json_file = "../recetas/costos_ingredientes.json"
                    crear_json_desde_csv(csv_file, json_file)
        
        elif opcion == '2':
            if os.path.exists("costos_ingredientes.csv"):
                mostrar_ingredientes_ordenados("costos_ingredientes.csv")
            else:
                print("❌ No se encontró el archivo CSV")
        
        elif opcion == '3':
            if os.path.exists("costos_ingredientes.csv"):
                json_file = "../recetas/costos_ingredientes.json"
                crear_json_desde_csv("costos_ingredientes.csv", json_file)
            else:
                print("❌ Primero debe extraer los datos del PDF")
        
        elif opcion == '4':
            print("👋 ¡Hasta luego!")
            return
        
        else:
            print("❌ Opción no válida")
    
    else:
        print("\n❌ No se encontraron archivos PDF en el directorio actual")
        print("💡 Coloque su archivo PDF en esta carpeta y ejecute nuevamente")

if __name__ == "__main__":
    menu_principal() 