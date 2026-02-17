# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    "name": "Survey Extension: Stock Barcode Validation",
    "version": "15.0.1.0.0",
    "category": "Marketing/Surveys",
    "summary": "Adds Serial Number (Barcode) validation against Stock to Surveys.",
    "author": "Kais Akram",
    "license": "LGPL-3",
    "depends": ["survey", "stock", "survey_answer_xlsx_simple"],
    "data": [
        "views/survey_survey_views.xml",
        "views/survey_question_views.xml",
        "views/survey_user_input_views.xml",
        "views/survey_question_templates.xml",
    ],
    "installable": True,
    "application": False,
}
