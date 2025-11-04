from odoo import api, fields, models
from odoo.exceptions import ValidationError


class CreateClassTrainingWizard(models.TransientModel):
    _name = 'bdev_class_training.wizard.create_class_training'
    _description = 'Create Class Training Wizard'
    _rec_name = 'title'

    start_date = fields.Datetime(string="Start Date", required=True)
    end_date = fields.Datetime(string="End Date", required=True)
    state = fields.Selection([('base_data', 'Base Data'), ('select_competences', 'Select Competences'), ('add_employees', 'Add Employees'), ('review', 'Review')], default='base_data', required=True)

    trainer_id = fields.Many2one('res.partner', string='Trainer', default=lambda self: self.env.user.partner_id.id)
    room_id = fields.Many2one('bdev_class_training.room', string="Room", required=True)
    partner_ids = fields.Many2many('res.partner', string='Partner', relation='bdev_class_training_partner_relation')
    competence_ids = fields.Many2many('bdev_training.competence', string='Competences', relation='bdev_class_training_competence_relation')

    room_occupancy = fields.Char(string='Room occupancy', compute='_compute_room_occupancy')
    title = fields.Char(compute='_compute_title')

    @api.depends('room_id', 'partner_ids')
    def _compute_room_occupancy(self):
        for record in self:
            record.room_occupancy = f'{len(record.partner_ids)} / {record.room_id.capacity}'

    @api.depends('room_id', 'start_date', 'end_date')
    def _compute_title(self):
        for record in self:
            record.title = f'{record.room_id.name}: {record.start_date} - {record.end_date}'

    @api.constrains('start_date', 'end_date')
    def _validate_dates(self):
        for record in self:
            if record.start_date > record.end_date:
                raise ValidationError(f'Start date must be before end date.')


    def button_save(self):
        self.ensure_one()
        self.env['bdev_class_training.class_training'].create({
            'start_date': self.start_date,
            'end_date': self.end_date,
            'state': 'draft',
            'trainer_id': self.trainer_id.id,
            'room_id': self.room_id.id,
            'partner_ids': self.partner_ids.ids,
            'competence_ids': self.competence_ids.ids,
        })
        return {
            'type': 'ir.actions.act_window',
            #'name': 'Create Training',
            'res_model': 'bdev_class_training.class_training',
            'view_mode': 'list',
            'target': 'current'
        }

    def button_discard(self):
        return {'type': 'ir.actions.act_window_close'}

    def button_next(self):
        self.ensure_one()
        match self.state:
            case 'base_data':
                self.state = 'select_competences'
            case 'select_competences':
                self.state = 'add_employees'
            case 'add_employees':
                self.state = 'review'

    def button_previous(self):
        self.ensure_one()
        match self.state:
            case 'review':
                self.state = 'add_employees'
            case 'add_employees':
                self.state = 'select_competences'
            case 'select_competences':
                self.state = 'base_data'
