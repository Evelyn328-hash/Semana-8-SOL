class Cliente:

    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion = self._validar_texto(identificacion, " La Identificación no puede estar vacia")
        self.nombre = self._validar_texto(nombre, " El Nombre no puede estar vacio")
        self.correo = self._validar_correo(correo)
    # @staticmethod realiza la validacion de los campos de texto, eliminando espacios en blanco y verificando que no esten vacios
    @staticmethod
    def _validar_texto(valor: str, mensaje_error: str) -> str:
        valor_limpio = valor.strip()
        if not valor_limpio:
            raise ValueError(mensaje_error)
        return valor_limpio
    
    @staticmethod
    def _validar_correo(correo: str) -> str:
        correo_limpio = correo.strip()
        if not correo_limpio:
            raise ValueError("El Correo no puede estar vacio")
        
        posicion_arroba = correo_limpio.find('@')
        if posicion_arroba == -1 or "." not in correo_limpio[posicion_arroba + 1 :]:
            raise ValueError("El Correo no es valido, debe contener un '@' y un (.)")
        return correo_limpio
    
    # Metodo para mostrar la informacion del cliente
    def mostrar_informacion(self) -> str:
        # Devuelve la informacion completa del cliente en un formato legible
        return f"Identificación: {self.identificacion}, Nombre: {self.nombre}, Correo: {self.correo}"
