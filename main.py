# main.py

from modelos.libro import Libro
from modelos.usuario import Usuario
from servicios.biblioteca_servicio import BibliotecaServicio

print("ESTE ES MI MAIN CORRECTO")
def mostrar_menu():
    print("\n========= SISTEMA DE BIBLIOTECA DIGITAL =========")
    print("1. Añadir libro")
    print("2. Quitar libro")
    print("3. Registrar usuario")
    print("4. Dar de baja usuario")
    print("5. Prestar libro")
    print("6. Devolver libro")
    print("7. Buscar libro por título")
    print("8. Buscar libro por autor")
    print("9. Buscar libro por categoría")
    print("10. Listar libros prestados de un usuario")
    print("11. Mostrar todos los libros")
    print("12. Mostrar todos los usuarios")
    print("0. Salir")


def main():
    # Creo la instancia del servicio (aquí vive la lógica)
    biblioteca = BibliotecaServicio()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        # ==============================
        # AÑADIR LIBRO
        # ==============================
        if opcion == "1":
            titulo = input("Título: ")
            autor = input("Autor: ")
            categoria = input("Categoría: ")
            isbn = input("ISBN: ")

            libro = Libro(titulo, autor, categoria, isbn)
            biblioteca.registrar_libro(libro)

        # ==============================
        # QUITAR LIBRO
        # ==============================
        elif opcion == "2":
            isbn = input("Ingrese el ISBN del libro a eliminar: ")
            biblioteca.quitar_libro(isbn)

        # ==============================
        # REGISTRAR USUARIO
        # ==============================
        elif opcion == "3":
            nombre = input("Nombre del usuario: ")
            user_id = input("ID del usuario: ")

            usuario = Usuario(nombre, user_id)
            biblioteca.registrar_usuario(usuario)

        # ==============================
        # DAR DE BAJA USUARIO
        # ==============================
        elif opcion == "4":
            user_id = input("Ingrese el ID del usuario a eliminar: ")
            biblioteca.dar_baja_usuario(user_id)

        # ==============================
        # PRESTAR LIBRO
        # ==============================
        elif opcion == "5":
            user_id = input("ID del usuario: ")
            isbn = input("ISBN del libro: ")
            biblioteca.prestar_libro(user_id, isbn)

        # ==============================
        # DEVOLVER LIBRO
        # ==============================
        elif opcion == "6":
            user_id = input("ID del usuario: ")
            isbn = input("ISBN del libro: ")
            biblioteca.devolver_libro(user_id, isbn)

        # ==============================
        # BUSCAR POR TÍTULO
        # ==============================
        elif opcion == "7":
            titulo = input("Ingrese el título a buscar: ")
            resultados = biblioteca.buscar_por_titulo(titulo)

            if resultados:
                for libro in resultados:
                    print(libro)
            else:
                print("No se encontraron libros con ese título.")

        # ==============================
        # BUSCAR POR AUTOR
        # ==============================
        elif opcion == "8":
            autor = input("Ingrese el autor a buscar: ")
            resultados = biblioteca.buscar_por_autor(autor)

            if resultados:
                for libro in resultados:
                    print(libro)
            else:
                print("No se encontraron libros de ese autor.")

        # ==============================
        # BUSCAR POR CATEGORÍA
        # ==============================
        elif opcion == "9":
            categoria = input("Ingrese la categoría a buscar: ")
            resultados = biblioteca.buscar_por_categoria(categoria)

            if resultados:
                for libro in resultados:
                    print(libro)
            else:
                print("No se encontraron libros en esa categoría.")

        # ==============================
        # LISTAR LIBROS PRESTADOS
        # ==============================
        elif opcion == "10":
            user_id = input("Ingrese el ID del usuario: ")
            libros = biblioteca.listar_prestados_usuario(user_id)

            if libros:
                for libro in libros:
                    print(libro)
            else:
                print("El usuario no tiene libros prestados o no existe.")

        # ==============================
        # MOSTRAR TODOS LOS LIBROS
        # ==============================
        elif opcion == "11":
            biblioteca.mostrar_libros()

        # ==============================
        # MOSTRAR TODOS LOS USUARIOS
        # ==============================
        elif opcion == "12":
            biblioteca.mostrar_usuarios()

        # ==============================
        # SALIR
        # ==============================
        elif opcion == "0":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")


if __name__ == "__main__":
    main()