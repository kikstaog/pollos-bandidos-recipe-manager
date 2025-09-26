#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ingreso Manual de Costos - Pollos Bandidos
Alternativa para ingresar costos manualmente si el PDF no funciona
"""

import pandas as pd
import json
import os
from datetime import datetime

def ingresar_costos_manual():
    """
    Permite ingresar costos de ingredientes manualmente
    """
    print("🍗 INGRESO MANUAL DE COSTOS - POLLOS BANDIDOS")
    print("=" * 60)
    print("💡 Ingrese sus ingredientes y costos uno por uno")
    print("💡 Escriba 'fin' cuando termine")
    print("=" * 60)
    
    ingredientes = []
    
    while True:
        print(f"\n📝 Ingrediente #{len(ingredientes) + 1}")
        nombre = input("Nombre del ingrediente (o 'fin' para terminar): ").strip()
        
        if nombre.lower() in ['fin', 'terminar', '']:
            break
        
        try:
            costo = float(input(f"Costo por kg para {nombre}: $"))
            
            ingredientes.append({
                'nombre': nombre,
                'costo_por_kg': costo
            })
            
            print(f"✅ Agregado: {nombre} - ${costo}/kg")
            
        except ValueError:
            print("❌ Error: Ingrese un número válido para el costo")
            continue
    
    if ingredientes:
        # Crear CSV ordenado alfabéticamente
        df = pd.DataFrame(ingredientes)
        df = df.sort_values('nombre')
        
        csv_file = "costos_ingredientes.csv"
        df.to_csv(csv_file, index=False, encoding='utf-8')
        
        print(f"\n✅ CSV creado: {csv_file}")
        print(f"📊 Total de ingredientes: {len(ingredientes)}")
        
        # Crear JSON para el sistema de recetas
        costos_json = {}
        for _, fila in df.iterrows():
            costos_json[fila['nombre'].lower()] = {
                "costo_por_kg": float(fila['costo_por_kg']),
                "fecha_actualizacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        
        json_file = "../recetas/costos_ingredientes.json"
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(costos_json, f, ensure_ascii=False, indent=2)
        
        print(f"✅ JSON creado: {json_file}")
        
        # Mostrar ingredientes ordenados
        mostrar_ingredientes_ordenados(csv_file)
        
    else:
        print("❌ No se ingresaron ingredientes")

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

def cargar_desde_archivo():
    """
    Carga costos desde un archivo de texto simple
    """
    print("📄 CARGA DESDE ARCHIVO DE TEXTO")
    print("=" * 40)
    print("💡 Formato esperado: 'Ingrediente,Costo' por línea")
    print("💡 Ejemplo:")
    print("   pollo,8.50")
    print("   arroz,2.30")
    print("   cebolla,1.20")
    print("=" * 40)
    
    archivo = input("Nombre del archivo de texto: ").strip()
    
    if not os.path.exists(archivo):
        print(f"❌ No se encontró el archivo: {archivo}")
        return
    
    ingredientes = []
    
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            for linea_num, linea in enumerate(f, 1):
                linea = linea.strip()
                if linea and ',' in linea:
                    partes = linea.split(',')
                    if len(partes) >= 2:
                        nombre = partes[0].strip()
                        try:
                            costo = float(partes[1].strip())
                            ingredientes.append({
                                'nombre': nombre,
                                'costo_por_kg': costo
                            })
                        except ValueError:
                            print(f"⚠️  Línea {linea_num}: Costo inválido - {linea}")
        
        if ingredientes:
            # Crear CSV ordenado alfabéticamente
            df = pd.DataFrame(ingredientes)
            df = df.sort_values('nombre')
            
            csv_file = "costos_ingredientes.csv"
            df.to_csv(csv_file, index=False, encoding='utf-8')
            
            print(f"\n✅ CSV creado: {csv_file}")
            print(f"📊 Total de ingredientes: {len(ingredientes)}")
            
            # Crear JSON para el sistema de recetas
            costos_json = {}
            for _, fila in df.iterrows():
                costos_json[fila['nombre'].lower()] = {
                    "costo_por_kg": float(fila['costo_por_kg']),
                    "fecha_actualizacion": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            
            json_file = "../recetas/costos_ingredientes.json"
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(costos_json, f, ensure_ascii=False, indent=2)
            
            print(f"✅ JSON creado: {json_file}")
            
            # Mostrar ingredientes ordenados
            mostrar_ingredientes_ordenados(csv_file)
        else:
            print("❌ No se encontraron ingredientes válidos en el archivo")
    
    except Exception as e:
        print(f"❌ Error al leer archivo: {e}")

def menu_principal():
    """
    Menú principal
    """
    print("🍗 INGRESO DE COSTOS - POLLOS BANDIDOS")
    print("=" * 50)
    print("1. 📝 Ingresar costos manualmente")
    print("2. 📄 Cargar desde archivo de texto")
    print("3. 📋 Ver ingredientes ordenados (si existe CSV)")
    print("4. 🚪 Salir")
    
    opcion = input("\nSeleccione opción (1-4): ").strip()
    
    if opcion == '1':
        ingresar_costos_manual()
    elif opcion == '2':
        cargar_desde_archivo()
    elif opcion == '3':
        if os.path.exists("costos_ingredientes.csv"):
            mostrar_ingredientes_ordenados("costos_ingredientes.csv")
        else:
            print("❌ No se encontró el archivo CSV")
    elif opcion == '4':
        print("👋 ¡Hasta luego!")
    else:
        print("❌ Opción no válida")

if __name__ == "__main__":
    menu_principal() 