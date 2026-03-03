# servicios/biblioteca_servicio.py

class BibliotecaServicio:
    """
    Esta clase maneja toda la lógica del sistema.
    Aquí controlo los libros, usuarios y préstamos.
    """

    def __init__(self):
        # Diccionario para guardar libros usando ISBN como clave
        self.__libros = {}

        # Diccionario para guardar usuarios usando ID como clave
        self.__usuarios = {}

        # Set para controlar que no se repitan IDs
        self.__ids_registrados = set()

    # =============================
    # REGISTRAR LIBRO
    # =============================
    def registrar_libro(self, libro):
        isbn = libro.get_isbn()

        if isbn in self.__libros:
            print("El libro ya está registrado.")
        else:
            self.__libros[isbn] = libro
            print("Libro registrado correctamente.")

    # =============================
    # REGISTRAR USUARIO
    # =============================
    def registrar_usuario(self, usuario):
        user_id = usuario.get_id()

        if user_id in self.__ids_registrados:
            print("El usuario ya está registrado.")
        else:
            self.__usuarios[user_id] = usuario
            self.__ids_registrados.add(user_id)
            print("Usuario registrado correctamente.")

    # =============================
    # PRESTAR LIBRO
    # =============================
    def prestar_libro(self, user_id, isbn):
        if user_id not in self.__usuarios:
            print("Usuario no encontrado.")
            return

        if isbn not in self.__libros:
            print("Libro no encontrado.")
            return

        usuario = self.__usuarios[user_id]
        libro = self.__libros[isbn]

        usuario.prestar_libro(libro)
        print("Préstamo realizado correctamente.")

    # =============================
    # DEVOLVER LIBRO
    # =============================
    def devolver_libro(self, user_id, isbn):
        if user_id not in self.__usuarios:
            print("Usuario no encontrado.")
            return

        if isbn not in self.__libros:
            print("Libro no encontrado.")
            return

        usuario = self.__usuarios[user_id]
        libro = self.__libros[isbn]

        usuario.devolver_libro(libro)
        print("Libro devuelto correctamente.")

    # =============================
    # MOSTRAR LIBROS
    # =============================
    def mostrar_libros(self):
        if not self.__libros:
            print("No hay libros registrados.")
        else:
            for libro in self.__libros.values():
                print(libro)

    # =============================
    # MOSTRAR USUARIOS
    # =============================
    def mostrar_usuarios(self):
        if not self.__usuarios:
            print("No hay usuarios registrados.")
        else:
            for usuario in self.__usuarios.values():
                print(usuario)