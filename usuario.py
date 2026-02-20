class Usuario:
    def __init__(self, nombre, cedula):
        self.nombre_usuario = nombre
        self.cedula_usuario = cedula
        
    def get_nombre(self):
        return self.nombre_usuario
    
    def set_nombre(self, nuevo_nombre):
        self.nombre_usuario = nuevo_nombre
        
    def get_cedula(self):
        return self.cedula_usuario
    
    def set_cedula(self, nueva_cedula):
        self.cedula_usuario = nueva_cedula
        
    def mostrar_info(self):
        info = f"Usuario: {self.nombre_usuario}, Cedula: {self.cedula_usuario}"
        return info