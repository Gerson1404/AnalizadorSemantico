
class AnalizadorSemantico:

    def __init__(self):
        self.tabla_simbolos = {}

    def declarar_variable(self, tipo, nombre):
        if nombre in self.tabla_simbolos:
            print(f"Error Semántico: La variable '{nombre}' ya fue declarada.")
        else:
            self.tabla_simbolos[nombre] = tipo
            print(f"Variable declarada -> {nombre} : {tipo}")

    def asignar_variable(self, nombre, valor):

        if nombre not in self.tabla_simbolos:
            print(f"Error Semántico: La variable '{nombre}' no está declarada.")
            return

        tipo_variable = self.tabla_simbolos[nombre]
        tipo_valor = self.obtener_tipo_valor(valor)

        if tipo_variable != tipo_valor:
            print(f"Error Semántico: No se puede asignar {tipo_valor} a {tipo_variable}")
        else:
            print(f"Asignación correcta -> {nombre} = {valor}")

    def obtener_tipo_valor(self, valor):

        try:
            int(valor)
            return "int"
        except:
            pass

        try:
            float(valor)
            return "float"
        except:
            pass

        if valor in self.tabla_simbolos:
            return self.tabla_simbolos[valor]

        return "string"

    def analizar_linea(self, linea):

        partes = linea.split()

        if len(partes) == 2:
            tipo = partes[0]
            nombre = partes[1]
            self.declarar_variable(tipo, nombre)

        elif "=" in linea:
            nombre, valor = linea.split("=")
            nombre = nombre.strip()
            valor = valor.strip()
            self.asignar_variable(nombre, valor)

        else:
            print("Sentencia no reconocida")

    def analizar_programa(self, programa):

        print("\n--- INICIO ANALISIS SEMANTICO ---\n")

        for linea in programa:
            print("Analizando:", linea)
            self.analizar_linea(linea)

        print("\nTabla de símbolos final:")
        print(self.tabla_simbolos)


def leer_archivo(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def main():
    print("Analizador Semántico - Mini Lenguaje")
    print("-----------------------------------")
    archivo = input("Ingrese el archivo de código a analizar (ej: programa.txt): ").strip()

    try:
        codigo = leer_archivo(archivo)
    except:
        print("No se pudo abrir el archivo.")
        return

    analizador = AnalizadorSemantico()
    analizador.analizar_programa(codigo)


if __name__ == "__main__":
    main()
    input("\nPresione ENTER para salir...")
