9
class Cliente:
    def __init__(self, nombre, identificacion, email):
        self.nombre = self._validar_nombre(nombre)
        self.identificacion = self._validar_id(identificacion)
        self.email = email

    def _validar_nombre(self, nombre):
        if not nombre or len(nombre) < 3:
            raise ValueError("El nombre es inválido: debe tener al menos 3 caracteres.")
        return nombre

    def _validar_id(self, identificacion):
        if not str(identificacion).isdigit():
            raise ValueError("La identificación debe ser numérica.")
        return identificacion

    def __str__(self):
        return f"Cliente: {self.nombre} (ID: {self.identificacion})"
