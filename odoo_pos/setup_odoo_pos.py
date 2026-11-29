#!/usr/bin/env python3
"""
Activa el módulo Punto de Venta (point_of_sale) de Odoo Community mediante
XML-RPC y crea una configuración de TPV si no existe ninguna.

Uso (en el servidor, dentro del venv si lo deseas):

    export ODOO_URL=http://localhost:8069
    export ODOO_DB=mi_base_de_datos
    export ODOO_USER=admin@ejemplo.com
    export ODOO_PASSWORD='contraseña'      # nunca la pongas en el código
    python3 setup_odoo_pos.py

Requiere solo la librería estándar de Python (xmlrpc.client).
"""

import os
import sys
import xmlrpc.client


def env(name):
    value = os.environ.get(name)
    if not value:
        sys.exit(f"Falta la variable de entorno {name}")
    return value


URL = env("ODOO_URL").rstrip("/")
DB = env("ODOO_DB")
USER = env("ODOO_USER")
PASSWORD = env("ODOO_PASSWORD")
POS_CONFIG_NAME = os.environ.get("ODOO_POS_NAME", "TPV Principal")

common = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/common")
uid = common.authenticate(DB, USER, PASSWORD, {})
if not uid:
    sys.exit("Autenticación fallida: revisa ODOO_DB, ODOO_USER y ODOO_PASSWORD")

models = xmlrpc.client.ServerProxy(f"{URL}/xmlrpc/2/object")


def call(model, method, *args, **kwargs):
    return models.execute_kw(DB, uid, PASSWORD, model, method, list(args), kwargs)


print(f"Conectado a {URL} (base '{DB}', uid {uid}, versión {common.version()['server_version']})")

# 1. Instalar el módulo point_of_sale si hace falta
module_ids = call("ir.module.module", "search", [("name", "=", "point_of_sale")])
if not module_ids:
    sys.exit("El módulo point_of_sale no aparece en esta base. Actualiza la lista de aplicaciones.")

module = call("ir.module.module", "read", module_ids, ["state"])[0]
if module["state"] == "installed":
    print("Módulo Punto de Venta: ya instalado")
else:
    print(f"Módulo Punto de Venta: estado '{module['state']}', instalando...")
    call("ir.module.module", "button_immediate_install", module_ids)
    print("Módulo Punto de Venta: instalado")

# 2. Crear una configuración de TPV si no existe ninguna
config_ids = call("pos.config", "search", [])
if config_ids:
    names = [c["name"] for c in call("pos.config", "read", config_ids, ["name"])]
    print(f"Configuraciones de TPV existentes: {', '.join(names)}")
else:
    new_id = call("pos.config", "create", {"name": POS_CONFIG_NAME})
    print(f"Creada configuración de TPV '{POS_CONFIG_NAME}' (id {new_id})")

print("Listo. Abre Odoo > Punto de Venta para empezar a usarlo.")
