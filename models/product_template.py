# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError
import logging

_logger = logging.getLogger(__name__)


class ProductTemplate(models.Model):
    """Enhanced product template with service duration and validation"""
    _inherit = 'product.template'

    service_duration = fields.Float(
        string='Service Duration (hours)',
        help='Estimated time required to complete this service.\n'
             'Examples:\n'
             '  • 0.25 = 15 minutes\n'
             '  • 0.5 = 30 minutes\n'
             '  • 1.0 = 1 hour\n'
             '  • 1.5 = 1 hour 30 minutes\n'
             '  • 2.0 = 2 hours',
        digits=(16, 2),
        default=0.0,
        tracking=True,  # Track changes in chatter
    )

    service_duration_display = fields.Char(
        string='Duration (Formatted)',
        compute='_compute_service_duration_display',
        store=False,
        help='Human-readable format of service duration'
    )

    duration_category = fields.Selection([
        ('quick', 'Quick Service (< 30 min)'),
        ('standard', 'Standard Service (30 min - 2 hours)'),
        ('extended', 'Extended Service (> 2 hours)'),
    ], string='Duration Category', compute='_compute_duration_category', store=True)

    @api.depends('service_duration')
    def _compute_service_duration_display(self):
        """Compute human-readable duration format"""
        for product in self:
            duration = product.service_duration
            if duration <= 0:
                product.service_duration_display = 'Not set'
            elif duration < 1:
                minutes = int(duration * 60)
                product.service_duration_display = f'{minutes} minutes'
            elif duration == 1:
                product.service_duration_display = '1 hour'
            elif duration % 1 == 0:
                product.service_duration_display = f'{int(duration)} hours'
            else:
                hours = int(duration)
                minutes = int((duration - hours) * 60)
                product.service_duration_display = f'{hours}h {minutes}min'

    @api.depends('service_duration')
    def _compute_duration_category(self):
        """Categorize services by duration for filtering and reporting"""
        for product in self:
            if product.service_duration < 0.5:
                product.duration_category = 'quick'
            elif product.service_duration <= 2.0:
                product.duration_category = 'standard'
            else:
                product.duration_category = 'extended'

    @api.constrains('service_duration')
    def _check_service_duration(self):
        """Validate service duration with enhanced checks"""
        for product in self:
            if product.service_duration < 0:
                raise ValidationError(
                    'Service duration cannot be negative!\n'
                    'Please enter a positive value or 0 for no duration.'
                )

            # Warning for extremely long durations (more than 24 hours)
            if product.service_duration > 24:
                _logger.warning(
                    f'Product "{product.name}" (ID: {product.id}) has unusually long '
                    f'service duration: {product.service_duration} hours. '
                    f'Please verify this is correct.'
                )

            # Precision check - warn if too many decimal places
            if product.service_duration > 0:
                decimal_part = product.service_duration % 1
                if decimal_part > 0 and decimal_part < 0.01:
                    _logger.info(
                        f'Product "{product.name}": Duration precision less than 1 minute '
                        f'({product.service_duration} hours). Consider rounding.'
                    )


class ProductProduct(models.Model):
    """Enhanced product variant with service duration"""
    _inherit = 'product.product'

    service_duration = fields.Float(
        related='product_tmpl_id.service_duration',
        string='Service Duration (hours)',
        readonly=False,
        store=True,
        help='Estimated time required to complete this service'
    )

    service_duration_display = fields.Char(
        related='product_tmpl_id.service_duration_display',
        string='Duration (Formatted)',
    )

    duration_category = fields.Selection(
        related='product_tmpl_id.duration_category',
        string='Duration Category',
        store=True,
    )

    def get_duration_info(self):
        """Return complete duration information for API/RPC calls"""
        self.ensure_one()
        return {
            'duration_hours': self.service_duration,
            'duration_display': self.service_duration_display,
            'duration_category': self.duration_category,
            'duration_minutes': int(self.service_duration * 60),
        }