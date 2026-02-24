class Persona(object):
  def __init__(self):
    self.nombre=""
    self.apellidos=""

  def leerDatosPersona(self):
    self.nombre = input("Nombre:")
    self.apellidos = input("Apellidos:")

  def mostrarDatosPersona(self):
    print(self.nombre,self.apellidos)        

class Alumno(Persona):
  def __init__(self):
    self.cuenta=""
  
  def leerDatosAlumno(self):
    self.cuenta = input("Cuenta:")
   
  def mostrarDatosAlumno(self):
    print(self.cuenta)  

#Bloque principal 
alumno = Alumno()

alumno.leerDatosPersona()
alumno.leerDatosAlumno()
alumno.mostrarDatosPersona()
alumno.mostrarDatosAlumno()