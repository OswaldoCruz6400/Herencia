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

class Profesor(Persona):
  def __init__(self):
    super().__init__()
    self.clave= ""

  def leerDatosProfesor(self):
    self.clave= input("Clave:  ")

  def mostrarDatosProfesor(self):
    print(self.clave)

#Bloque principal 
profesor=Profesor()
profesor.leerDatosPersona()
profesor.leerDatosAlumno()
profesor.leerDatosProfesor()
profesor.mostrarDatosPersona()
profesor.mostrarDatosAlumno()
profesor.mostrarDatosProfesor()