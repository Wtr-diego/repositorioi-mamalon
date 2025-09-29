# Creamos la clase padre
class Vehiculo:
    
    # declaramos los atributos
    def __init__(self, marca:str, modelo:str):
        self.marca = marca
        self.modelo = modelo

    # declarar los comportamientos (metodos)
    def describir(self):
        return f'Marca: {self.marca}\nModelo: {self.modelo}'


# Creamos nuestra subclase 
class Coche(Vehiculo):

    # declaramos los atributos
    def __init__(self, marca:str, modelo:str, color:str, anio:int):
        super().__init__(marca, modelo)
        self.color = color
        self.anio = anio

    # declarar los comportamientos
    def describir(self):
        print(super().describir() + f"\nColor: {self.color}\nAño: {self.anio}")


# Crear nuestros objetos

coche_1 = Coche("Toyota", "Hillux", "Rojo", 2025)
coche_2 = Coche("Nissan", "Frontier", "Blanco", 2025)

# mostrar la descripción de cada coche
coche_1.describir()
print()
coche_2.describir()

