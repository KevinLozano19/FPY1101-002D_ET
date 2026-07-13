

def validar_precio(precio_min, precio_max):
    if precio_min >= 0 and precio_max >= 0 and precio_min <= precio_max:
        return True
    else:
        return False

def validar_mayor_que_cero(mensaje):
    while(True):
        try:
            valor = int(input(mensaje))
            if valor <= 0:
                print("Debe ingresar un numero mayor que cero")
            else:
                return valor
        except Exception:
            print("¡Debe ingresar numeros enteros positivos!")


def validar_str(mensaje):
    while(True):
        valor = input(mensaje)
        if len(valor) <= 0:
            print("El ingreso no puede estar vacio.")
        elif valor.strip() == "":
            print("El ingreso no puede contener solo espacios en blanco.")
        else:
            return valor


def validar_int(mensaje):
    while(True):
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("El valor no puede ser negativo.")
            else:
                return valor
        except Exception:
            print("¡Debe ingresar numeros enteros!")


def validar_calificacion(mensaje):
    while(True):
        valor = input(mensaje).upper()
        if len(valor) > 1:
            print("Debe ingresar solo un caracter ('A', 'B' o 'C')")
        elif valor.isalpha == False:
            print("Debe ingresar solo un caracter ('A', 'B' o 'C')")
        elif valor != "A" and valor != "B" and valor != "C":
            print("Debe ingresar solo un caracter ('A', 'B' o 'C')")
        else:
            return valor



def buscar_por_codigo_pelicula(codigo, peliculas):  #Retorna True si el codigo existe en el diccionario
    return codigo.upper() in peliculas  


def buscar_por_codigo_cartelera(codigo, cartelera):  
    return codigo.upper() in cartelera 


def actualizar_precio(codigo, precio_nuevo, cartelera):
    if buscar_por_codigo_cartelera(codigo, cartelera) == True:
        return True
    else:
        return False
    

'''def cupos_genero(genero, peliculas, cartelera):
    for i in peliculas:
        datos_generales = peliculas[i]
        genero_pelicula = datos_generales[1]
        if genero_pelicula == genero:'''

      

def busqueda_precio(precio_min, precio_max, peliculas, cartelera):
    peliculas_encontradas = False
    for codigo in cartelera:
        precio_pelicula = cartelera[codigo][0]
        cupos_disponible = cartelera[codigo][1]
        if precio_min <= precio_pelicula and precio_pelicula <= precio_max and cupos_disponible > 0:
            titulo  = peliculas[codigo][0]
            genero  = peliculas[codigo][1]
            duracion_min  = peliculas[codigo][2]
            calificacion = peliculas[codigo][3]
            idioma  = peliculas[codigo][4]
            es_3d  = peliculas[codigo][5]
            print(f"Titulo: {titulo} - Genero: {genero} - Duracion minima: {duracion_min} - Calificacion: {calificacion} - Idioma: {idioma} - Es 3D: {es_3d} - Precio: {precio_pelicula} - Cupos Disponibles: {cupos_disponible}.")
            peliculas_encontradas = True

    if peliculas_encontradas == False:
        print("No hay peliculas disponibles por ese rango de precio.")
        peliculas_encontradas = False


def eliminar_pelicula(codigo, peliculas, cartelera):
    pelicula_eliminar = codigo.upper()
    if buscar_por_codigo_pelicula(pelicula_eliminar, peliculas):
        del peliculas[pelicula_eliminar]
        if pelicula_eliminar in cartelera:
            del cartelera[pelicula_eliminar]
        return True
    return False




def main():

    peliculas = {
        'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
        'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
        'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
        'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
        'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
        'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
    }

    cartelera = {
        'P101': [5990, 40],
        'P102': [7990, 0],
        'P103': [4990, 25],
        'P104': [6990, 12],
        'P105': [8990, 8],
        'P106': [7490, 3],
    }

    while(True):
        print(".=== Menu principal ===.")
        print("1. Cupos por genero. \n2. Busqueda de peliculas por rango de precio. \n3. Actualizar precio de pelicula. \n4. Agregar pelicula. \n5. Eliminar pelicula. \n6. Salir.")
        print(".===========================.")

        opc = validar_int("Ingrese una opcion: ")
        
        if opc == 1: #No alcance a realizarla
            print("Opcion 1.")

        elif opc == 2:
             while(True):
                p_min = validar_int("Ingrese el precio minimo de la pelicula que quiere buscar: ")
                p_max = validar_int("Ingrese el precio maximo de la pelicula que quiere buscar: ")
                if validar_precio(p_min, p_max) == True:
                    busqueda_precio(p_min, p_max, peliculas, cartelera)
                    break
                else:
                    print("Los precios ingresados no son validos.")
                 
        elif opc == 3:
            while(True):
                codigo = validar_str("Ingrese el codigo de la pelicula: ").upper()
                if buscar_por_codigo_pelicula(codigo, peliculas) == True:
                    precio = validar_int("Ingrese el nuevo precio: ")
                    precio_actualizado = precio
                    actualizar_precio(codigo, precio_actualizado, cartelera)
                    print("Precio actualizado.")
                    break
                else:
                    print("El codigo no existe.")
                    confirmacion = validar_str("¿Desea actualizar otro precio? (s/n): ").lower()
                    if confirmacion == "s":
                        continue
                    elif confirmacion == "n":
                        break
                    else:
                        print("¡Error, ingresa s o n para confimar!")
                        
        elif opc == 4: #No alcance a terminarla
            codigo = validar_str("Ingresa el codigo de la pelicula a agregar: ")
            if buscar_por_codigo_pelicula(codigo, peliculas) == True:
                print("El codigo ya existe.")
            else:
                titulo = validar_str("Ingresa el titulo de la pelicula: ")
                genero = validar_str("Ingresa el genero: ")
                duracion_min = validar_mayor_que_cero("Ingresa la duracion: ")
                calificacion = validar_calificacion("Ingrese la calificacion ('A', 'B' o 'C'): ").upper()
                print("Pelicula ingresada.")

        elif opc == 5:
            codigo_eliminacion = validar_str("Ingrese el codigo de la pelicula que quiere eliminar: ").upper()
            if buscar_por_codigo_pelicula(codigo_eliminacion, peliculas) == True:
                eliminar_pelicula(codigo_eliminacion, peliculas, cartelera)
                print("Pelicula eliminada.")
            else:
                print("El codigo no existe")
            
        elif opc == 6:
            print("Programa finalizado.")
            break

        else:
            print("Debe seleccionar una opcion valida.")
        
main()

        
        