from modelos.producto import Producto

class Bebida(Producto):

    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float, tamaño: str, tipo_envase: str) -> None:
        super().__init__(codigo, nombre, categoria, precio)
        self.tamaño = self._validar_texto(tamaño, "El tamaño no debe estar vacío.")
        self.tipo_envase = self._validar_texto(tipo_envase, "El tipo de envase no debe estar vacío.")

    def mostrar_informacion(self) -> str:
        return f"{super().mostrar_informacion()}, Tamaño: {self.tamaño}, Tipo de Envase: {self.tipo_envase}"
