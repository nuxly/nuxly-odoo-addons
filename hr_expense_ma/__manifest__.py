# Copyright 2026 Nuxly
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl.html).

{
    "name": "HR expense mileage",
    "summary": "Manage mileage claims in employee expenses",
    "version": "19.0.1.7.3",
    "category": "Human Resources/Expenses",
    "website": "https://github.com/nuxly/nuxly-odoo-addons",
    "author": "Nuxly",
    "license": "AGPL-3",
    "images": ["static/description/banner.png"],
    "depends": ["hr_expense", "fleet", "google_address_autocomplete"],
    "data": [
        "security/ir.model.access.csv",
        "data/product_template_data.xml",
        "data/hr_expense_ma_fuel_type_data.xml",
        "views/product_product_views.xml",
        "views/fleet_vehicle_views.xml",
        "views/fleet_vehicle_model_views.xml",
        "views/hr_employee_views.xml",
        "views/hr_expense_ma_scale_views.xml",
        "views/hr_expense_views.xml",
        "wizards/hr_expense_ma_trip_wizard_views.xml",
    ],
    "installable": True,
    "application": False,
}
