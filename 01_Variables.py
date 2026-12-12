#Variables

my_variable = "Hello World!"
print(my_variable)

my_int_variable = 20
print(my_int_variable)

#Entero a str
my_int_to_str_variable = str(my_int_variable)
print(my_int_to_str_variable)
print(type(my_int_to_str_variable))

my_bool_variable = False 
print(my_bool_variable)

# Concatenacion de variables en un print
print(my_variable, my_int_to_str_variable, my_bool_variable)
print("Este es el valor de:", my_bool_variable)

#Funciones del sistema
"Len cuenta la cantidad de caracteres de una variable con espacios y todo"
print(len(my_int_to_str_variable)) #Longitud de la variable

#Variables en una sola linea
name, surname, age, alias = "Wenceslao", "Caceres", "24", "wennceec."
print("Me llamo:",name, surname, "Tengo:", age,"años", "Y mi alias es:",alias)

#Inputs 

name = input("Ingrese su nombre: ")
age = input("Ingrese su edad: ")

print(name)
print(age)

#Cambiamos su tipo
name = 24
age = "wence"
print(name)
print(age)
"""
El tipado de python es dinámico
"""

