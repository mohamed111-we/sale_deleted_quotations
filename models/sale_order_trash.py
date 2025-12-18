from odoo import models, fields

class SaleOrderTrash(models.Model):
    _name = 'sale.order.trash'
    _description = 'Deleted Quotations'
    _order = 'delete_date desc'

    name = fields.Char("Quotation Number")
    customer_id = fields.Many2one('res.partner', string="Customer")
    deleted_by = fields.Many2one('res.users', string="Deleted By")
    delete_date = fields.Datetime(string="Delete Date")
