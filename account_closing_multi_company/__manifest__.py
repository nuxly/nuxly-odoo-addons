# Copyright 2026 Nuxly
# License OPL-1 (https://www.odoo.com/documentation/19.0/legal/licenses.html#odoo-apps).

{
    "name": "Account closing multi company",
    "summary": "Review and update accounting lock dates across several companies at once",
    "version": "19.0.3.1.2",
    "category": "Accounting",
    "website": "https://github.com/nuxly/nuxly-odoo-addons",
    "author": "Nuxly",
    "license": "OPL-1",
    "images": ["static/description/banner.png"],
    "depends": ["base", "account", "account_accountant"],
    "data": [
        "security/ir.model.access.csv",
        "views/account_change_lock_date_views.xml",
        "views/res_company_views.xml",
    ],
    "installable": True,
    "application": False,
}
