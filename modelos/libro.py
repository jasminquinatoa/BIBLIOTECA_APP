# modelos/libro.py

class Libro:
    """
    Clase que representa un libro dentro del sistema de biblioteca digital.
    Pertenece a la capa de modelos y solo define los atributos del libro.
    """

    def __init__(self, titulo, autor, categoria, isbn):
        """Constructor que inicializa los datos del libro."""

        # Tupla para mantener título y autor inmutables
        self.__info = (titulo, autor)

        self.__categoria = categoria
        self.__isbn = isbn  # Identificador único

    # Getters para aplicar encapsulamiento
    def get_titulo(self):
        return self.__info[0]

    def get_autor(self):
        return self.__info[1]

    def get_categoria(self):
        return self.__categoria

    def get_isbn(self):
        return self.__isbn

    # Método para mostrar el libro de forma clara
    def __str__(self):
        return f"Título: {self.get_titulo()} | Autor: {self.get_autor()} | Categoría: {self.__categoria} | ISBN: {self.__isbn}"