# Parcial 1 – Programación Orientada a Objetos

# Facultad de Ingeniería – Universidad Nacional de Colombia


# Planteamiento del problema

# Implemente un simulador de operaciones básicas de una biblioteca universitaria, diseñando e implementando las clases y conceptos vistos en clase
# (encapsulamiento, instanciación, atributos, objetos, etc.) que considere pertinentes.

# Requerimientos funcionales (50%)

# Asegúrese de cumplir al menos con las siguientes funcionalidades:

# Registro de nuevos libros
# Registro de nuevos usuarios
# Mínimo 3 categorías de libros


class Biblioteca(): # Definimos la clase principal

    def __init__(self):
        self._libroT = ["La noche negra", "El resplandor", "El payaso"]
        self._libroR = ["Como el primer día", "Mi vida sin tí en verano", "Pequeños momentos de felicidad"]
        self._libroCF = ["Apocalipsis Z", "Siglos del ciberespacio", "Viaje a las estrellas"]
    
    @property
    def libroT(self):
        return self._libroT
    
    @libroT.setter
    def libroT(self, nuevoT):
        self._libroT.append(nuevoT)
    
    @property
    def libroR(self):
        return self._libroR
    
    @libroR.setter
    def libroR(self, nuevoR):
        self._libroR.append(nuevoR)
    
    @property
    def libroCF(self):
        return self._libroCF
    
    @libroCF.setter
    def libroCF(self, nuevoCF):
        self._libroCF.append(nuevoCF)

    def nuevo_libro(self):
        nv = input("¿Cuál libro desea implementar?  ")
        print("¿De qué genero es?")
        print("1) Terror")
        print("2) Romance")
        print("3) Ciencia ficción")

        ct = int(input("Digite el número:   "))

        if ct == 1:
            self.libroT.append(nv)
        elif ct == 2:
            self.libroR.append(nv)
        elif ct ==3:
            self.libroCF.append(nv)
        else:
            print("Seleccione una opción valida")

class Usuarios():

    def usuarios(self, nombre):
        self._nombre = []

    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, nuevo):
        self.nombre.append(nuevo)

class menú(Biblioteca, Usuarios):
    
    def __init__(self):
        Biblioteca.__init__(self)
        Usuarios.usuarios(self, None)
        print("BIENVENIDO A LA BIBLIOTECA UNIVERSITARIA!")
        print("")
        print("¿Qué desea hacer hoy?")
        print("1) Registrarme")
        print("2) Ver libros")
        print("3) Registrar un nuevo libro")
        print("4) Salir")
        sl = int(input("Digite el número:   "))

        if sl == 1:
            print("")
            print("REGISTRARME")
            print("")
            usuario = input("¿Cuál es su nombre?    ")
            print(f"Gracias por su registro {usuario}")
            self.nombre = usuario
            return menú()

        elif sl == 2:
            print("")
            print("VER LIBROS")
            print("")
            print("¿Cuál categoría desea ver?")
            print("1) Terror")
            print("2) Romance")
            print("3) Ciencia ficción")
            ct = int(input("Digite el número:   "))

            if ct == 1:
                print(self.libroT)
            elif ct == 2:
                print(self.libroR)
            elif ct == 3:
                print(self.libroCF)
            else:
                print("Seleccione una opción inválida")

        elif sl == 3:
            print("")
            print("REGISTRAR UN NUEVO LIBRO")
            print("")
            self.nuevo_libro()
        
        else:
            raise TypeError("Número invalido")
        
    def Salir(self):
        return None

m = menú()
print(m)
