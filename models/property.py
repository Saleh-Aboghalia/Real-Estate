
from odoo import models, fields,api
from odoo.exceptions import ValidationError
import requests



class Property(models.Model):
    _name = 'property'
    _description='Property'
    _inherit=['mail.thread','mail.activity.mixin']

    # ref = fields.Char(default='new',readonly=1)
    name = fields.Char(required=1)
    description = fields.Text(tracking=1)
    postcode = fields.Char()
    date_availability = fields.Date(tracking=1)
    expected_selling_date = fields.Date(tracking=1)
    is_late=fields.Boolean()
    expected_price = fields.Float()
    selling_price = fields.Float()
    diff=fields.Float(compute='_compute_diff')
    bedrooms = fields.Integer()
    livings = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection(
        [
            ('north', 'North'),
            ('south', 'South'),
            ('east', 'East'),
            ('west', 'West'),
        ],
        default='north',

    )
    owner_id=fields.Many2one('owner')
    tag_ids=fields.Many2many('tag')

    line_ids=fields.One2many('property.line','property_id')

    owner_address=fields.Char(related='owner_id.address',readonly=False)
    owner_phone=fields.Char(related='owner_id.phone')
    active = fields.Boolean(default=True)

    state=fields.Selection([
        ('draft','Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('closed', 'Closed'),
    ],default='draft')


    _sql_constraints = [
        ('unique_name', 'unique(name)', 'Name must be unique!'),
    ]

    # @api.model
    # def create(self, vals_list):
    #     res = super(Property, self).create(vals_list)
    #     if res.ref == 'new':
    #         res.ref = self.env['ir.sequence'].next_by_code('property_seq')
    #     return res

    def action_draft(self):
        for rec in self:
            rec.create_history_record(rec.state,'draft')
            rec.state='draft'

    def action_pending(self):
        for rec in self:
            rec.create_history_record(rec.state,'pending')
            # rec.state='pending'
            rec.write({
                'state':'pending',
            })

    def action_sold(self):
        for rec in self:
            rec.create_history_record(rec.state,'sold')
            rec.state='sold'


    def action_closed(self):
        for rec in self:
            rec.create_history_record(rec.state, 'closed')
            rec.state='closed'


    @api.depends('expected_price', 'selling_price')
    # depends بقدر استخدم جواها كل fields وحتي كمان ال relatiion
    def _compute_diff(self):
        for rec in self :
            rec.diff=rec.expected_price-rec.selling_price

    @api.onchange('expected_price')
    # depends بقدر استخدم جواها كل fields
    def _change_expected_price(self):
        for rec in self:
            print('inside change expected_price')
            return {
                'warning':{'title':'warning','message':'negative value.','type':'notification'}
            }

    def check_expected_selling_date(self):
        property_ids=self.search([])
        print(property_ids)
        for rec in property_ids:
            if rec.expected_selling_date and rec.expected_selling_date<fields.Date.today():
                rec.is_late=True


    def action(self):
        print(self.env['property'].search([
            '|',
            ('name','=','new258'),
            ('postcode', '=', '6466'),
        ]))

        # print(self.env)
        # print(self.env.user)
        # print(self.env.user.login)
        # print(self.env.uid)
        # print(self.env.user.name)
        # print(self.env.company)
        # print(self.env.context )

    def action_open_related_owner(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_one.owner_action')
        view_id = self.env.ref('app_one.owner_form_view').id
        action['res_id'] = self.owner_id.id
        action['views'] = [(view_id, 'form')]
        return action

    def create_history_record(self,old_state,new_state,reason=""):
        for rec in self:
            rec.env['property.history'].create({
                'user_id':rec.env.uid,
                'property_id': rec.id,
                'old_state': old_state,
                'new_state': new_state,
                'reason':reason or "",
            })

    def action_open_change_state_wizard(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_one.change_state_wizard_action')
        action['context'] = {
            'default_property_id': self.id,
        }
        return action

    def get_properties(self):
        payload=dict()
        try:
           response=requests.get('http://localhost:8069/v1/properties',data=payload)
           # print(response)
           # print(response.content)
           # print(response.status_code)

           if response.status_code==200:
               print("successFull")
           else:
               print('Fail')

        except Exception as error:
            raise ValidationError(str(error))

    def property_xlsx_report(self):
        return {
            'type':'ir.actions.act_url',
            'url':f'/property/excel/report/{self.env.context.get("active_ids")}',
            'target':'new'
        }



    # @api.constrains('bedrooms')
    # def _check_bedrooms_greater_zero(self):
    #     for rec in self:
    #         if rec.bedrooms==0:
    #             raise ValidationError('Please enter a Valid Number of Bedrooms')
    # CRUD operation
    # Create
    # @api.model_create_multi
    # def create(self, vals_list):
    #     res=super(Property,self).create(vals_list)
    #     # res=super().create(self,vals_list)
    #     # Logic
    #     print("inside create method")
    #     return res
    #search
    # @api.model
    # def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
    #     res=super(Property,self)._search( domain, offset=0, limit=None, order=None, access_rights_uid=None)
    #     print("inside search method")
    #     return res

# #     update
#     def _write(self, vals):
#         res=super(Property,self)._write( vals)
#         print("inside write method")
#         return res

#     delete
#     def unlink(self):
#         res = super(Property, self).unlink()
#         print("inside unlink method")
#         return res







class PropertyLine(models.Model):
    _name = 'property.line'

    area=fields.Float()
    description=fields.Char()
    property_id=fields.Many2one('property')


