# =========================================================
# SISTEMA INTEGRAL DE GESTION DE CLIENTES Y RESERVAS
# Empresa: Software FJ
# =========================================================

# =========================================================
# IMPORTACION DE LIBRERIAS
# =========================================================

from abc import ABC, abstractmethod
from datetime import datetime
import os


# =========================================================
# FUNCION PARA REGISTRAR LOGS
# =========================================================

def registrar_log(mensaje):
    """
    Esta funcion guarda eventos y errores
    en el archivo logs.txt
    """

    # Ruta para guardar logs en la misma carpeta del main.py
    ruta_logs = os.path.join(os.path.dirname(__file__), "logs.txt")

    with open(ruta_logs, "a", encoding="utf-8") as archivo:
        archivo.write(f"{datetime.now()} - {mensaje}\n")


# =========================================================
# EXCEPCIONES PERSONALIZADAS
# =========================================================

class ClienteError(Exception):
    pass


class ServicioError(Exception):
    pass


class ReservaError(Exception):
    pass


# =========================================================
# CLASE ABSTRACTA ENTIDAD
# =========================================================

class Entidad(ABC):

    @abstractmethod
    def mostrar_informacion(self):
        pass


# =========================================================
# CLASE CLIENTE
# =========================================================

class Cliente(Entidad):

    def __init__(self, nombre, identificacion, correo):

        # Encapsulamiento de atributos privados
        self.__nombre = nombre
        self.__identificacion = identificacion
        self.__correo = correo

        # Validaciones
        if not nombre.strip():
            raise ClienteError("El nombre del cliente esta vacio")

        if len(str(identificacion)) < 5:
            raise ClienteError("La identificacion es invalida")

        if "@" not in correo:
            raise ClienteError("Correo electronico invalido")

    # Metodos getter
    def get_nombre(self):
        return self.__nombre

    def get_identificacion(self):
        return self.__identificacion

    def get_correo(self):
        return self.__correo

    # Metodo heredado de la clase abstracta
    def mostrar_informacion(self):
        return f"Cliente: {self.__nombre} - ID: {self.__identificacion}"


# =========================================================
# CLASE ABSTRACTA SERVICIO
# =========================================================

class Servicio(ABC):

    def __init__(self, nombre, costo_base):

        if costo_base <= 0:
            raise ServicioError(
                "El costo del servicio debe ser mayor a cero"
            )

        self.nombre = nombre
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def descripcion(self):
        pass


# =========================================================
# SERVICIO RESERVA DE SALA
# =========================================================

class ReservaSala(Servicio):

    def __init__(self, capacidad, costo_base):

        super().__init__("Reserva de Sala", costo_base)

        self.capacidad = capacidad

    # Metodo sobrescrito
    def calcular_costo(self, horas=1, impuesto=0):

        total = self.costo_base * horas
        total += total * impuesto

        return total

    def descripcion(self):

        return f"Sala para {self.capacidad} personas"


# =========================================================
# SERVICIO ALQUILER DE EQUIPOS
# =========================================================

class AlquilerEquipo(Servicio):

    def __init__(self, tipo_equipo, costo_base):

        super().__init__("Alquiler de Equipo", costo_base)

        self.tipo_equipo = tipo_equipo

    # Metodo sobrescrito
    def calcular_costo(self, dias=1, descuento=0):

        total = self.costo_base * dias
        total -= total * descuento

        return total

    def descripcion(self):

        return f"Equipo tipo: {self.tipo_equipo}"


# =========================================================
# SERVICIO ASESORIA ESPECIALIZADA
# =========================================================

class AsesoriaEspecializada(Servicio):

    def __init__(self, area, costo_base):

        super().__init__("Asesoria Especializada", costo_base)

        self.area = area

    # Metodo sobrescrito
    def calcular_costo(self, horas=1):

        return self.costo_base * horas

    def descripcion(self):

        return f"Asesoria en el area de {self.area}"


# =========================================================
# CLASE RESERVA
# =========================================================

class Reserva:

    def __init__(self, cliente, servicio, duracion):

        # Validacion
        if duracion <= 0:
            raise ReservaError(
                "La duracion debe ser mayor a cero"
            )

        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def confirmar(self):

        self.estado = "Confirmada"

        registrar_log(
            f"Reserva confirmada para {self.cliente.get_nombre()}"
        )

    def cancelar(self):

        self.estado = "Cancelada"

        registrar_log(
            f"Reserva cancelada para {self.cliente.get_nombre()}"
        )

    def procesar_reserva(self):

        try:

            costo = self.servicio.calcular_costo(self.duracion)

            print("====================================")
            print("RESERVA PROCESADA")
            print(self.cliente.mostrar_informacion())
            print(self.servicio.descripcion())
            print(f"Duracion: {self.duracion}")
            print(f"Costo total: ${costo}")
            print(f"Estado: {self.estado}")
            print("====================================\n")

            registrar_log(
                f"Reserva procesada correctamente para {self.cliente.get_nombre()}"
            )

        except Exception as error:

            registrar_log(
                f"Error procesando reserva: {error}"
            )

            # Encadenamiento de excepciones
            raise ReservaError(
                "No fue posible procesar la reserva"
            ) from error


# =========================================================
# LISTAS PRINCIPALES
# =========================================================

clientes = []
servicios = []
reservas = []


# =========================================================
# INICIO DEL SISTEMA
# =========================================================

print("\nINICIANDO SISTEMA...\n")


# =========================================================
# OPERACION 1 - CLIENTE VALIDO
# =========================================================

try:

    cliente1 = Cliente(
        "Juan Perez",
        12345,
        "juan@gmail.com"
    )

    clientes.append(cliente1)

    registrar_log(
        "Cliente Juan registrado correctamente"
    )

except ClienteError as error:

    registrar_log(error)


# =========================================================
# OPERACION 2 - CLIENTE INVALIDO
# =========================================================

try:

    cliente2 = Cliente(
        "",
        22,
        "correo_malo"
    )

    clientes.append(cliente2)

except ClienteError as error:

    registrar_log(
        f"Error cliente invalido: {error}"
    )


# =========================================================
# OPERACION 3 - SERVICIO VALIDO
# =========================================================

try:

    sala = ReservaSala(
        20,
        100
    )

    servicios.append(sala)

    registrar_log(
        "Servicio de sala creado"
    )

except ServicioError as error:

    registrar_log(error)


# =========================================================
# OPERACION 4 - SERVICIO INVALIDO
# =========================================================

try:

    equipo = AlquilerEquipo(
        "Computador",
        -500
    )

    servicios.append(equipo)

except ServicioError as error:

    registrar_log(
        f"Error servicio invalido: {error}"
    )


# =========================================================
# OPERACION 5 - ASESORIA VALIDA
# =========================================================

try:

    asesoria = AsesoriaEspecializada(
        "Python",
        200
    )

    servicios.append(asesoria)

    registrar_log(
        "Servicio de asesoria creado"
    )

except ServicioError as error:

    registrar_log(error)


# =========================================================
# OPERACION 6 - RESERVA VALIDA
# =========================================================

try:

    reserva1 = Reserva(
        cliente1,
        sala,
        3
    )

    reservas.append(reserva1)

    reserva1.confirmar()

    reserva1.procesar_reserva()

except Exception as error:

    registrar_log(error)


# =========================================================
# OPERACION 7 - RESERVA INVALIDA
# =========================================================

try:

    reserva2 = Reserva(
        cliente1,
        asesoria,
        -1
    )

    reservas.append(reserva2)

except ReservaError as error:

    registrar_log(
        f"Error reserva invalida: {error}"
    )


# =========================================================
# OPERACION 8 - CANCELACION DE RESERVA
# =========================================================

try:

    reserva1.cancelar()

except Exception as error:

    registrar_log(error)


# =========================================================
# OPERACION 9 - TRY / EXCEPT / ELSE
# =========================================================

try:

    numero = 10 / 2

except ZeroDivisionError as error:

    registrar_log(error)

else:

    registrar_log(
        "Operacion matematica realizada correctamente"
    )


# =========================================================
# OPERACION 10 - TRY / EXCEPT / FINALLY
# =========================================================

try:

    ruta_logs = os.path.join(
        os.path.dirname(__file__),
        "logs.txt"
    )

    archivo = open(
        ruta_logs,
        "r",
        encoding="utf-8"
    )

except FileNotFoundError as error:

    registrar_log(error)

finally:

    try:
        archivo.close()

    except:
        pass


# =========================================================
# FINAL DEL SISTEMA
# =========================================================

print("EL SISTEMA FINALIZO CORRECTAMENTE")
print("Revisar archivo logs.txt para ver eventos y errores")