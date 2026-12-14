from odoo import api, fields, models


class FabricqInvestmentLine(models.Model):
    _name = 'fabricq.investment.line'
    _description = 'Investīciju budžeta rinda'
    _order = 'year'

    project_id = fields.Many2one('fabricq.investment.project', string='Projekts', required=True, ondelete='cascade')
    year = fields.Integer(string='Gads')
    amount = fields.Float(string='Plānots, EUR')
    spent = fields.Float(string='Izlietots, EUR')
