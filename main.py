import helpers
import data

class TestUrbanRoutes:
    @classmethod
    def setup_class(cls):
        # Verificara si el servidor de UR está activo al ejecutar las pruebas
        if helpers.is_url_reachable(data.URBAN_ROUTES_URL):
            print("Conectado al servidor de Urban Routes")
        else:
            print("No se puede conectar a Urban Routes, verifica que el servidor esté encendido.")

    # Establece las direcciones de origen y destino
    def test_set_route(self):
        # Agregar en S9
        pass

    # Seleccionar la tarifa
    def test_select_plan(self):
        # Agregar en S9
        pass

    # Rellena y verifica el número de telefono
    def test_fill_phone_number(self):
        # Agregar en S9
        pass

    # Agrega y verifica la tarjeta de credito
    def test_fill_card(self):
        # Agregar en S9
        pass

    # Escribira un comentario para el conductor
    def test_comment_for_driver(self):
        # Agregar en S9
        pass

    # Incluir una manta y pañuelos
    def test_order_blanket_and_handkerchiefs(self):
        # Agregar en S9
        pass

    # Pedir 2 helados
    def test_order_2_ice_creams(self):
        for i in range(2):
            # Agregar en S9
            pass

    # Verificar que aparece el modal de búsqueda de automóvil
    def test_car_search_model_appears(self):
        # Agregar en S9
        pass