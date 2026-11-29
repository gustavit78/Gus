# Punto de Venta (TPV) con Odoo Community

Script para activar el módulo `point_of_sale` en tu Odoo y crear una
configuración de TPV, usando la API XML-RPC.

## Requisitos

- Odoo Community ya instalado y accesible (por ejemplo `http://localhost:8069`).
- Un usuario administrador de Odoo.
- Python 3 (no necesita librerías externas).

## Uso

```bash
export ODOO_URL=http://localhost:8069
export ODOO_DB=mi_base_de_datos
export ODOO_USER=admin@ejemplo.com
export ODOO_PASSWORD='tu_contraseña'
# opcional:
export ODOO_POS_NAME='TPV Principal'

python3 odoo_pos/setup_odoo_pos.py
```

La contraseña va solo en la variable de entorno, nunca en el código.

## Después

1. En Odoo, abre **Punto de Venta** y revisa la configuración creada.
2. Pulsa **Iniciar sesión** para abrir una sesión de caja.
3. Para que el agente de facturas registre ventas, usa la API de Odoo
   (`pos.order`) desde el conector del agente.
