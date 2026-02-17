# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class SurveyUserInput(models.Model):
    """ Inherit survey.user_input to store barcode. """
    _inherit = 'survey.user_input'

    barcode_sn = fields.Char(string='Tüp Barkod Numarası')
