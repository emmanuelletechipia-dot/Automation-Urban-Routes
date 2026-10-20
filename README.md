# URBAN ROUTES AUTOMATIZACIÓN

Proyecto de pruebas automatizadas end-to-end (E2E) para la aplicación web de movilidad **Urban Routes** automatizando el proceso de pedir un viaje, desarrollado en **Python** utilizando **Selenium WebDriver** con el siguiente proceso.
1.  Configurar ruta
2. Seleccionar tarifa de viaje
3. Introducir numero telefonico
4. Introducir metodo de pago
5. Elegir amenidades del viaje
6. Ejecutar viaje

---

## 🚀 Tecnologías y Herramientas
* **Lenguaje:** Python 3.14
* **Framework de Pruebas:** PyTest 
* **Automatización Web:** Selenium WebDriver
* **Patrón de Arquitectura:** Page Object Model (POM)
---

## Instalacion de paquetes
1. pip install PyTest 

2. pip install Selenium

## 📂 Estructura del Proyecto

El proyecto se encuentra organizado en paquetes modulares para garantizar el mantenimiento y la escalabilidad del código:

```text
urban_routes_project/
│
├── data/
│   └── data.py                 # Almacena datos de entrada (URL, direcciones, teléfonos, tarjetas, mensajes)
│
├── pages/
│   └── urban_routes_page.py    # Contiene los localizadores y métodos de interacción de la interfaz (POM)
│
├── utils/
│   └── retrieve_code.py        # Utilería para interceptar y extraer el código de confirmación SMS por red
│
└── tests/
    └── test_urban_routes.py    # Archivo principal con la suite de pruebas automáticas (del 1 al 8)
```
###  Pruebas implementadas

🧪 Casos de Prueba Implementados
La suite automatiza el flujo completo de reserva de un viaje en taxi:

Test 1 (test_1_set_route): Configura y valida las direcciones de origen ("Desde") y destino ("Hasta") generando la ruta.

Test 2 (test_2_select_comfort_tariff): Selecciona la tarifa Comfort y valida que se active correctamente.

Test 3 (test_3_select_phone_number): Introduce el número telefónico, intercepta el código SMS de confirmación mediante la utilidad de red y valida su vinculación.

Test 4 (test_4_payment_method): Agrega una tarjeta de crédito, introduce los datos de seguridad (CVV), gestiona la pérdida de enfoque para habilitar el botón, la registra y valida que el método de pago quede seleccionado.

Test 5 (test_5_message_for_driver): Escribe un mensaje personalizado para el controlador.

Test 6 (test_6_order_blanket_and_tissues): Selecciona el requerimiento de manta y pañuelos.

Test 7 (test_7_order_two_ice_creams): Solicita dos helados y verifica que el contador muestre la cantidad correcta.

Test 8 (test_8_car_search_modal_appears): Ejecuta la solicitud del taxi haciendo clic en el botón principal ("Pedir un taxi") y valida la aparición del modal de búsqueda.