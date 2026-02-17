# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class SurveyQuestion(models.Model):
    """ Inherit survey.question to add barcode flag. """
    _inherit = 'survey.question'

    is_barcode_field = fields.Boolean(
        string='Is Barcode Field',
        help="If checked, this field will be validated against Serial Numbers of the product defined in Survey settings.")
