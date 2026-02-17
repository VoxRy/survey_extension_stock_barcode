# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class SurveySurvey(models.Model):
    """ Inherit survey.survey to add product restriction. """
    _inherit = 'survey.survey'

    restricted_product_id = fields.Many2one(
        'product.product',
        string='Valid Product for Barcode',
        help="If set, barcode validation will only accept serial numbers of this product.")
