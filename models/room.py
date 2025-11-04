from odoo import api, fields, models

class Room(models.Model):
    _name = 'bdev_class_training.room'
    _description = 'Class'

    name = fields.Char(required=True)
    capacity = fields.Integer()

    _check_name = models.Constraint('unique(name)', 'Room name must be unique!')
    _check_capacity = models.Constraint('CHECK(capacity > 0)', 'Capacity must be greater than 0')