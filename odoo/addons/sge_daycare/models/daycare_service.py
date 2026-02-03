from odoo import fields, models


class DaycareService(models.Model):
    _name = "sge.daycare.service"
    _description = "Servicio de guarderia para empleados"

    # Delegación de atributos desde empleado (monitor) y evento (franja horaria)
    _inherits = {
        "hr.employee": "employee_id",
        "calendar.event": "event_id",
    }

    # Vínculos Many2one a los modelos delegados
    employee_id = fields.Many2one(
        "hr.employee",
        string="Monitor",
        required=True,
        ondelete="cascade",
        auto_join=True,
        index=True,
    )

    event_id = fields.Many2one(
        "calendar.event",
        string="Evento de guarderia",
        required=True,
        ondelete="cascade",
        auto_join=True,
        index=True,
    )

    # Campos propios del servicio de guardería
    description = fields.Text(string="Descripcion")

    age_range = fields.Selection(
        selection=[
            ("0_2", "0 - 2 años"),
            ("3_5", "3 - 5 años"),
            ("6_8", "6 - 8 años"),
            ("9_11", "9 - 11 años"),
        ],
        string="Rango de edad",
        required=True,
    )
