from odoo import api, fields, models

class Training(models.Model):
    _inherit = 'bdev_training.training'

    class_training_id = fields.Many2one('bdev_class_training.class_training', string='Class', readonly=True)

