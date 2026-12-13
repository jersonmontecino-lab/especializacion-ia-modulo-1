from hashlib import sha256
from pathlib import Path


class RegistroDePrompts:
    def __init__(self):
        self.versiones = {}

    def registrar(self, nombre, version, texto):
        versiones = self.versiones.setdefault(nombre, {})
        if version in versiones:
            raise ValueError("La versión ya existe.")
        huella = sha256(texto.encode()).hexdigest()
        versiones[version] = {"version": version, "huella": huella, "texto": texto}
        return versiones[version]

    def ultima(self, nombre):
        versiones = self.versiones[nombre]
        return versiones[max(versiones)]


def cargar():
    registro = RegistroDePrompts()
    for numero in (1, 2):
        ruta = Path(__file__).parent / "prompts" / f"soporte_v{numero}.txt"
        registro.registrar("soporte", numero, ruta.read_text(encoding="utf8"))
    return registro


if __name__ == "__main__":
    registro = cargar()
    for entrada in registro.versiones["soporte"].values():
        print(entrada["version"], entrada["huella"])
    print("Última versión", registro.ultima("soporte")["version"])
