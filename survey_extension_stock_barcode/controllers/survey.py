# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

import logging

from odoo import http, _
from odoo.http import request
from odoo.addons.survey.controllers.main import Survey

_logger = logging.getLogger(__name__)


class SurveyStockBarcode(Survey):
    """ Extends Survey controller to handle Barcode validation. """

    @http.route('/survey/submit/<string:survey_token>/<string:answer_token>', type='json', auth='public', website=True)
    def survey_submit(self, survey_token, answer_token, **post):
        """ 
        Overrides the standard survey submission to validate unique barcode usage and existence in stock.
        """
        access_data = self._get_access_data(survey_token, answer_token, ensure_token=True)
        if access_data['validity_code'] is not True:
            return {'error': access_data['validity_code']}
        
        survey = access_data['survey_sudo']
        answer = access_data['answer_sudo']

        # 2. Barcode Validation
        # Identify barcode question(s) by flag or fallback title (fallback is legacy support, maybe keep?)
        # Since I split module, 'is_barcode_field' exists here.
        barcode_questions = survey.question_ids.filtered(lambda q: q.is_barcode_field)
        if not barcode_questions:
            barcode_questions = survey.question_ids.filtered(lambda q: 'Barkod Numarası' in q.title)
        
        for question in barcode_questions:
            val = post.get(str(question.id))
            if val:
                # Check for duplicate barcode in completed surveys
                existing_answer = request.env['survey.user_input'].sudo().search([
                    ('survey_id', '=', survey.id),
                    ('barcode_sn', '=', val),
                    ('state', '=', 'done'),
                    ('id', '!=', answer.id)
                ], limit=1)
                
                if existing_answer:
                    error_msg = _("This barcode number has already been used. Each barcode can only be submitted once.")
                    return {'error': 'validation', 'fields': {str(question.id): error_msg}}
                
                # Verify existence in stock production lot
                domain = [('name', '=', val)]
                if survey.restricted_product_id:
                    domain.append(('product_id', '=', survey.restricted_product_id.id))
                
                lot = request.env['stock.production.lot'].sudo().search(domain, limit=1)
                if not lot:
                    error_msg = _("Invalid barcode number. Please try again by entering the correct barcode. If the problem continues, contact us.")
                    return {'error': 'validation', 'fields': {str(question.id): error_msg}}
                
                # Persist barcode for audit
                answer.sudo().write({'barcode_sn': val})

        # Call original survey_submit
        return super(SurveyStockBarcode, self).survey_submit(survey_token, answer_token, **post)
