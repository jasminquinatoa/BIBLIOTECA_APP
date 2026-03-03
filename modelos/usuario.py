# modelos/usuario.py

class Usuario:
    """
    Esta clase representa a un usuario dentro del sistema.
    Aquí solo defino sus datos, la lógica va en la capa de servicios.
    """

    def __init__(self, nombre, user_id):
        """Inicializa el nombre y el ID del usuario."""

        self.__nombre = nombre
        self.__id = user_id

        # Uso una lista para guardar los libros que el usuario tenga prestados
        self.__libros_prestados = []

    # Métodos para acceder a los datos (encapsulamiento)
    def get_nombre(self):
        return self.__nombre

    def get_id(self):
        return self.__id

    def get_libros_prestados(self):
        return self.__libros_prestados

    # Agrego un libro cuando el usuario realiza un préstamo
    def prestar_libro(self, libro):
        self.__libros_prestados.append(libro)

    # Quito el libro cuando el usuario lo devuelve
    def devolver_libro(self, libro):
        if libro in self.__libros_prestados:
            self.__libros_prestados.remove(libro)

    # Muestra información básica del usuario
    def __str__(self):
        return f"Usuario: {self.__nombre} | ID: {self.__id}"