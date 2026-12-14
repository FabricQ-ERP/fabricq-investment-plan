from odoo import api, fields, models


class FabricqInvestmentProject(models.Model):
    _name = 'fabricq.investment.project'
    _description = 'Investīciju projekts'
    _order = 'year_from, name'
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(string='Projekts', required=True, tracking=True)
    code = fields.Char(string='Kods')
    year_from = fields.Integer(string='No gada')
    year_to = fields.Integer(string='Līdz gadam')
    budget = fields.Float(string='Kopējais budžets, EUR')
    funding = fields.Selection([('own', 'Pašu līdzekļi'), ('eu', 'ES fondi'), ('loan', 'Aizdevums'), ('mixed', 'Jaukts')], string='Finansējums')
    user_id = fields.Many2one('res.users', string='Atbildīgais')
    state = fields.Selection([('planned', 'Plānots'), ('approved', 'Apstiprināts'), ('in_progress', 'Īstenošanā'), ('done', 'Pabeigts')], string='Statuss', default='planned')
    line_ids = fields.One2many('fabricq.investment.line', 'project_id', string='Budžets pa gadiem')
