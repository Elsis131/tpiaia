class Persona():
    def __init__(self, nombre, apellido, email, contraseña):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__email = email
        self.__contraseña = contraseña

        # tener en cuenta que la clase debe tener la mayor escalabilidad posible
        # por lo que se deben agregar atributos y métodos que permitan
        # la correcta gestión de los datos de las personas en el sistema

    # 
    # python recomienda 4 espaciados por tabulaciuón 
    # un guión bajo antes del nombre del atributo indica que es privado, esto se debe usar en los atributos de la herencia 
    # metodo str para imprimir los datos de la persona ej:
    # especificar herencia, entre parentesis en la derecha de ej: persona(paciente):
    # es importante el orden de los datos ej: nombre, apellido, email, contraseña. 
    # en el super se agrega el orden de los datos que se heredan de la clase padre. y los datos que se quieran agregar en la clase heredada
    # idea de getter y setter: corroborar si tienen permiso leer los datos o modificarlos}
    
    #composición:
    # ej: 
    # class hospital():
    #self __init__(self, nombre, direccion, listaMedicos, consultorios, ):
    # self.__consultorios = lisya[consultoriso]--se escribe igual para composicion(puede ser el unico que puede tener una lista vacia por ej, o despues se puede agregar con sus partes), agregación y uso-- NO se escribe así, solo ej
    # def listar consultorios(self):
    # def construir_consultorio(self, consultorio):
    #  