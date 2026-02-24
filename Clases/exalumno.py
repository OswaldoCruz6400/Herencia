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

class Exalumno(Alumno, Profesor):
  def __init__(self):
    super().__init__()
    self.titulo = ""
  
  def leerDatosExalumno(self):
    self.titulo= input("Titulo: ")
  
  def mostrarDatosExalumno(self):
    print(self.titulo)

#Bloque principal 
exalumno=Exalumno()
exalumno.leerDatosPersona()
exalumno.leerDatosAlumno()
exalumno.leerDatosExalumno()
exalumno.leerDatosProfesor()

exalumno.mostrarDatosPersona()
exalumno.mostrarDatosAlumno()
exalumno.mostrarDatosExalumno()
exalumno.mostrarDatosProfesor()
