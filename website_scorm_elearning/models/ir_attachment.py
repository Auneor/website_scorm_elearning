# -*- coding: utf-8 -*-
from odoo import models, fields

class IrAttachment(models.Model):
    _inherit = 'ir.attachment'

    zip_path = fields.Char("Path in zip", help="Path of the file inside the zip archive (for SCORM)")
    zip_uuid = fields.Char("Unique identifier of the zip ")

