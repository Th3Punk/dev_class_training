from odoo import api, fields, models
from odoo.exceptions import ValidationError


class ClassTraining(models.Model):
    _name = 'bdev_class_training.class_training'
    _description = 'ClassTraining'
    _rec_name = 'title'

    start_date = fields.Datetime(string='Start Date')
    end_date = fields.Datetime(string='End Date')
    state = fields.Selection([('draft', 'Draft'), ('completed', 'Completed')], default='draft')

    room_id = fields.Many2one('bdev_class_training.room', string='Room')
    partner_ids = fields.Many2many('res.partner', string='Partners')
    trainer_id = fields.Many2one('res.partner', string='Trainer')
    competence_ids = fields.Many2many('bdev_training.competence')
    training_ids = fields.One2many('bdev_training.training', string='Trainings', readonly=True, inverse_name='class_training_id')

    title = fields.Char(string='Title', compute='_compute_title')

    def button_create(self):
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Training',
            'res_model': 'bdev_class_training.wizard.create_class_training',
            'view_mode': 'form',
            'target': 'current',
            'views': [(False, 'form')],
            # 'context': {
            #     'default_training_id': self.id,
            # },
        }

    @api.depends('room_id', 'competence_ids')
    def _compute_title(self):
        for record in self:
            record.title = f'{record.room_id.name} - {', '.join([competence.name for competence in record.competence_ids])}'

    @api.constrains('partner_ids', 'room_id')
    def _check_capacity(self):
        for record in self:
            if len(record.partner_ids) > record.room_id.capacity:
                raise ValidationError(f'A terembe maximum {record.room_id.capacity}-n férnek be.')

    @api.constrains('start_date', 'end_date', 'room_id')
    def _check_overlapping_trainings(self):
        for record in self:
            if not (record.start_date and record.end_date and record.room_id):
                continue

            domain = [
                ('room_id', '=', record.room_id.id),
                ('id', '!=', record.id),
                ('start_date', '<', record.end_date),
                ('end_date', '>', record.start_date),
            ]
            overlapping = self.search_count(domain)

            if overlapping:
                raise ValidationError(f'A {record.room_id.name} már foglalt ebben az intervallumban.')

    def button_complete(self):
        self.ensure_one()
        self.state = 'completed'
        new_training_ids = []
        for partner in self.partner_ids:
            for competence in self.competence_ids:
                new_training_ids.append(self.env['bdev_training.training'].create({
                    'training_date': self.start_date,
                    'partner_id': partner.id,
                    'competence_id': competence.id,
                    'duration': competence.default_duration,
                }).id)
        self.training_ids = new_training_ids
