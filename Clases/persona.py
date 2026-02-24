class Persona(object):

  def __init__(self):
    self.nombre=""
    self.apellidos=""

  def leerDatos(self):
    self.nombre = input("Nombre:")
    self.apellidos = input("Apellidos:")

  def mostrarDatos(self):
    print(self.nombre,self.apellidos)        

persona = Persona()
persona.leerDatos()
persona.mostrarDatos()