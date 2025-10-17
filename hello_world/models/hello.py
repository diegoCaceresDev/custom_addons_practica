from odoo import models, fields


class Hello(models.Model):
    _name = 'hello.world'
    _description = 'Hello world model'

    name = fields.Char(string='Name')
