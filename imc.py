
"Aqui es donde obtenemos la cantidad de personas"
persona = int(input( "Indica el numero de persona: "))

# Función principal1
def main():
    # Solicitar datos al usuario
    nombre = input("¿Cómo te llamas? ")
    if not nombre:  # Verifica si está vacío
        print("Por favor, no puede dejar este campo vacío.")
        return
    apellido_paterno = input("¿Cuál es tu apellido paterno? ")
    if not apellido_paterno:  # Verifica si está vacío
        print("Por favor, no puede dejar este campo vacío.")
        return
    apellido_materno = input("¿Cuál es tu apellido materno? ")
    if not apellido_materno:  # Verifica si está vacío
        print("Por favor, no puede dejar este campo vacío.")
        return
    edad_input = input("¿Cuántos años tienes? ")
    if edad_input.isdigit():  # Verifica si la entrada es un número
        edad = int(edad_input)
    else:
        print("Por favor, ingrese un número válido.")
        return
    peso = float(input("¿Cuánto pesas en kg? "))
    if peso <= 0:
        print("Por favor, ingrese un peso válido.")
        return
    altura = float(input("¿Cuánto mides en metros? "))
    if altura <= 0:
        print("Por favor, ingrese una altura válida.")
        return

   
    # Calcular el IMC
    IMC = peso / (altura ** 2)
    # Mostrar el resultado
    print(f"{nombre}, tu IMC es: {IMC:.2f}")
    
   

        #Clasificar el IMC
    if IMC >= 0 and IMC <= 15.99 :

        print ("Delgadez severa")
    elif IMC >= 16.00 and IMC <= 16.99 :
        print ("Delgadez moderada")
    elif IMC >= 17.00 and IMC <= 18.49:
        print ("Delgadez leve")
    elif IMC >= 18.50 and IMC <= 24.99 :
        print ("Normal")
    elif IMC >= 25.00 and IMC <= 29.99:
        print ("Sobrepeso")
    elif IMC >= 30.00 and IMC <= 34.99:
        print ("obesidad leve")
    elif IMC >= 35.00 and IMC <= 39.00:
        print ("obesidad media")
    elif IMC >= 40.00:
        print ("obesidad morbida")


# Ejecutar el programa
if __name__ == "__main__":
    main()