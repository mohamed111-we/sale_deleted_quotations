from odoo import _, models, fields
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def unlink(self):
        for rec in self:
            if rec.state in ('sent', 'sale'):
                raise UserError(
                    _('You cannot delete a sent quotation or a confirmed sales order. You must cancel it first.'))
            else:
                rec.env['sale.order.trash'].create({
                    'name': rec.name,
                    'customer_id' : rec.partner_id.id,
                    'deleted_by' : rec.user_id.id,
                    'delete_date' : fields.Datetime.now()
                })
        return super().unlink()
