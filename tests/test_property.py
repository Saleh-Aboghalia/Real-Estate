from odoo import fields

from odoo.tests.common import TransactionCase

class TestProperty(TransactionCase):
    def setUp(self,*args,**kwargs):
        super(TestProperty,self).setUp()
        self.property_01_record=self.env['property'].create({
            'name':'property 1000',
            'description':'Property 1000 description',
            'postcode': '1010',
            'bedrooms': 10,
            'date_availability': fields.Date.today(),
            'expected_price':10000,
        })

    def test_01_property_value(self):
         property_id=self.property_01_record
         self.assertRecordValues(property_id,[{
             'name': 'property 1000',
             'description': 'Property 1000 description',
             'postcode': '1010',
             'bedrooms': 10,
             'date_availability': fields.Date.today(),
             'expected_price': 10000,
         }])