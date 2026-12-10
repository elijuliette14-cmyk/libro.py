class libro:
    def __init__(self, titulo, autor, año_publicacion):
        self.titulo = titulo
        self.autor = autor
        self.año_publicacion = año_publicacion

    def mostrar_informacion(self):
        return f"Título: {self.titulo}, Autor: {self.autor}, Año de Publicación: {self.año_publicacion}"
        #metodos del objeto
        def mostrarinformacion(self):
            return f"Título: {self.titulo}, Autor: {self.autor}, Año de Publicación: {self.año_publicacion}"
    def prestar(self):
        return f"El libro '{self.titulo}' ha sido prestado."
    def devolver(self):
        return f"El libro '{self.titulo}' ha sido devuelto."
    def no_disponible(self):
        return f"El libro'{self.titulo}'no está disponible para préstamo."
def leer_libro(libro):
    print(libro.mostrar_informacion())
    print(libro.prestar())
    print(libro.devolver())
    creaciondeobjeto 
    if __name__ == "__main__":
        libro1 = libro("Cien Años de Soledad", "Gabriel García Márquez", 1967)
        leer_libro(libro1)
        print(libro1.mostrar_informacion())
        print(libro1.prestar())
        print(libro1.devolver())
echo "# libro.py" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/elijuliette14-cmyk/libro.py.git
git push -u origin main
