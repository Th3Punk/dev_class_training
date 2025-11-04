from odoo import api, fields, models

class CreateTrainingWizard(models.TransientModel):
    _inherit = 'bdev_training.wizard.create_training'

    is_class_training = fields.Boolean(default=False)
    room_id = fields.Many2one('bdev_class_training.room', string='Room')

    def button_save(self):
        training_ids = super().button_save()
        self.env['bdev_class_training.class_training'].create({
            'room_id': self.room_id.id,
            'training_ids': training_ids,
        })
        pass

