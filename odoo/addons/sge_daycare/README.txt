2ºDAM - Sistemas de Gestión Empresarial
TAREA 14 - DELEGACIÓN DE MÓDULOS

Módulo: sge_daycare
===================

Descripción general
-------------------
Este módulo representa un servicio de guardería para empleados utilizando **delegación de módulos**
(multiherencia) en Odoo. Cada servicio de guardería:

- Hereda de **empleado** (`hr.employee`), que representa el **monitor** encargado del servicio.
- Hereda de **evento de calendario** (`calendar.event`), que representa el horario en el que el
  servicio está abierto y qué padres van a dejar a sus hijos.

La delegación permite acceder directamente a los campos de empleado y evento desde el modelo de
la guardería sin necesidad de pasar explícitamente por los campos Many2one.

Objetivos de la práctica cubiertos
----------------------------------
1) Crear un módulo nuevo para representar un servicio de guardería.
   - Se ha creado el módulo `sge_daycare`.
   - Modelo principal: `sge.daycare.service`.
   - Multiherencia mediante `_inherits`:
     * `hr.employee` → campo `employee_id` (monitor del servicio de guardería).
     * `calendar.event` → campo `event_id` (franja horaria y detalles del evento de guardería).
   - Gracias a `_inherits`, campos como `name`, `start`, `stop`, etc. del evento, así como los
     campos del empleado, son accesibles directamente desde `sge.daycare.service`.

2) Incluir además un campo descripción y un campo rango de edad para seleccionar en franjas
   de 3 años hasta los 11. (0-2, 3-5, 6-8...)
   - Campos añadidos al modelo `sge.daycare.service`:
     * `description` (Text): descripción del servicio de guardería.
     * `age_range` (Selection): rango de edad de los niños, con las opciones:
       - `0_2`  → "0 - 2 años"
       - `3_5`  → "3 - 5 años"
       - `6_8`  → "6 - 8 años"
       - `9_11` → "9 - 11 años"

3) Crear el security, los grupos y las vistas.
   - Security y grupos:
     * `security/sge_daycare_security.xml` define el grupo:
       - `group_sge_daycare_user`: "Usuario guarderia empleados", dentro de la categoría de
         Recursos Humanos.
     * `security/ir.model.access.csv` define permisos completos (lectura, escritura, creación y
       borrado) sobre el modelo `sge.daycare.service` para el grupo `group_sge_daycare_user`.

   - Vistas:
     * Vista árbol: `view_sge_daycare_service_tree`.
       - Muestra campos delegados como `name`, `employee_id`, `start`, `stop` y el campo propio
         `age_range`.
     * Vista formulario: `view_sge_daycare_service_form`.
       - Muestra:
         - `name` (nombre del servicio, delegado de `calendar.event`).
         - `employee_id` (monitor, Many2one a `hr.employee`).
         - `start` y `stop` (inicio y fin del servicio, delegados de `calendar.event`).
         - `age_range` (rango de edad).
         - `description` (descripción libre del servicio).

   - Menús y acción:
     * Acción `action_sge_daycare_service` para abrir la vista de guardería (modo `tree,form`).
     * Menú raíz `menu_sge_daycare_root` dentro de Recursos Humanos (menú `hr.menu_hr_root`).
     * Submenú `menu_sge_daycare_service` → "Servicios de guarderia", que lanza la acción
       `action_sge_daycare_service`.
     * Ambos menús están restringidos al grupo `group_sge_daycare_user`.

Ficheros principales del módulo
-------------------------------
- `__manifest__.py`
  * Metadatos del módulo, dependencias y ficheros de datos.
  * Depende de `hr` y `calendar`.
  * Carga:
    - `security/sge_daycare_security.xml`
    - `security/ir.model.access.csv`
    - `views/sge_daycare_views.xml`

- `models/daycare_service.py`
  * Define la clase `DaycareService` con `_name = 'sge.daycare.service'`.
  * Delegación (`_inherits`):
    - `hr.employee` → `employee_id` (monitor).
    - `calendar.event` → `event_id` (evento de calendario del servicio).
  * Campos propios:
    - `description` (Text): descripción del servicio de guardería.
    - `age_range` (Selection): rango de edad en tramos de 3 años hasta los 11.

- `views/sge_daycare_views.xml`
  * Vista árbol y formulario del modelo `sge.daycare.service`.
  * Acción de ventana `action_sge_daycare_service`.
  * Menús dentro de Recursos Humanos para acceder a la guardería.

- `security/sge_daycare_security.xml`
  * Define el grupo de usuarios para gestionar los servicios de guardería.

- `security/ir.model.access.csv`
  * Permisos de acceso al modelo de guardería para el grupo definido.

Instalación del módulo
----------------------
1) Copiar la carpeta `sge_daycare` dentro de la ruta de addons del servidor Odoo
   (ya se encuentra en `addons/sge_daycare`).
2) Reiniciar el servidor de Odoo.
3) Activar el modo desarrollador desde la interfaz web.
4) Ir a **Aplicaciones**, actualizar la lista de módulos.
5) Buscar "SGE Guarderia Empleados" (o por nombre técnico `sge_daycare`) e instalar el módulo.

Uso y pruebas
-------------
1) Otorgar el grupo **"Usuario guarderia empleados"** a los usuarios que vayan a gestionar el
   servicio.
2) Acceder al menú: Recursos Humanos → Guarderia → Servicios de guarderia.
3) Crear un nuevo servicio de guardería:
   - Seleccionar un empleado como **Monitor**.
   - Definir el **Nombre del servicio**, **Inicio** y **Fin** (campos de evento de calendario).
   - Elegir el **Rango de edad**.
   - Escribir una **Descripción** del servicio.
4) Guardar y revisar que los campos delegados de empleado y evento se comportan como parte del
   mismo objeto de guardería.

Este README resume la implementación realizada para la TAREA 14 - DELEGACIÓN DE MÓDULOS.
