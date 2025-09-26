# -*- coding: utf-8 -*-
"""
Created on Mon Sep 22 06:14:09 2025

@author: estudiante.fing.esteban.soto

#Función Nativa: print(), input(), type(), len()
#En esta clase no se habla de la función input() para nada

#Funcion: def()
def promedio(x1,x2):
":" --> Estructura con que finaliza Python
Una funcion, no es ejecutada hasta que es invocada
#Funcion(): , Es un bloque de codigo con un nombre asociado, que recibe cero o mas argumentos como entrada

"""
 #Clase Practica 4 --> Funciones en Python
 #Codigo desarrollado por Esteban Soto

# #Ejemplo 1: una función DEMASIADO sencilla
# def mi_funcion():
#     print("Hola, ¿Como te fue en el examen del 19/09/25")

# mi_funcion()
# mi_funcion()

# #Ejemplo 2: una funcion un POCO mejorada
# def mi_funcion_2(nombre,apellido):
#     print(f"Hola {nombre} {apellido}, ¿Ya estudio para este vienres?")

# mi_funcion_2("Esteban", "Soto")
# mi_funcion_2("Michael", "Gomez")

# #Ejemplo 3: una funcion mejorada
# def mi_funcion_3(nombre,apellido):
#     """
#     Este función muestra en pantalla un saludo y te pregunta si ya estudiaste.
#     Se requiere ingresar como string el nombre y el apellido
#     """
#     print(f"Hola {nombre} {apellido}, ¿Ya estudio para este vienres?")

# mi_funcion_3("Jhon", "Soto")

# #Ejemplo 4: Funciones con datos numéricos
# def promedio():
#     """
#     Esta función estima el promedio de tres variables numéricas
#     """
#     media=(x+y+z)/3
#     print(f"El promedio entre {x}, {y} y {z} es: {media}")
    
# x=10
# y=15
# z=25
# promedio()

# #Ejemplo 5: Funciones con datos numéricos y argumentos
# def promedio(x,y,z):
#     """
#     Esta función estima el promedio de tres variables numéricas
#     """
#     media=(x+y+z)/3
#     print(f"El promedio entre {x}, {y} y {z} es: {media}")
    
# S1=promedio(10, 5, 8.5)
# print(S1)
# S2=promedio(9.8, 5, 8.5)
# print(S2)
# S3=promedio(5.8, 3.5, 2.5)
# print(S3)

# #Ejemplo 6: Funciones con datos numéricoS, argumentos Y RETURN
# def promedio(x,y,z):
#     """
#     Esta función estima el promedio de tres variables numéricas
#     """
#     media=(x+y+z)/3
#     print(f"El promedio entre {x}, {y} y {z} es: {media}")
#     return media
    
# S1=promedio(10, 5, 8.5)
# print(S1)
# S2=promedio(9.8, 5, 8.5)
# print(S2)
# S3=promedio(5.8, 3.5, 2.5)
# print(S3)

#Ejercicio en clse: Modelación Hidrologica
def modelo(a,b,c,d,e):
    """
    Una función en Python que calcule la nota final para el curso de Modelación
    Hidrológica.
    Parcial          (20%)
    Final            (20%)
    Anteproyecto     (15%)
    Entrega Final    (20%)
    Trabajo de Campo (25%)
    """
    media=(a*0.2+b*0.2+c*0.15+d*0.2+e*0.25)
    print(f"La nota final es: {media}")
    return media

modelo(5,4,3.5,2.8,5)






    
    