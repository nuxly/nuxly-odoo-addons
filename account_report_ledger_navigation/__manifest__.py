# Copyright 2026 Nuxly
# License OPL-1 (https://www.odoo.com/documentation/19.0/legal/licenses.html#odoo-apps).

{
    "name": "Account report ledger navigation",
    "summary": "Previous / next account buttons on the general ledger",
    "version": "19.0.1.1.0",
    "category": "Accounting",
    "website": "https://github.com/nuxly/nuxly-odoo-addons",
    "author": "Nuxly",
    "license": "OPL-1",
    "images": ["static/description/banner.png"],
    "depends": ["web", "account", "account_reports"],
    "assets": {
        "web.assets_backend": [
            "account_report_ledger_navigation/static/src/js/account_report_controller.esm.js",
        ],
    },
    "installable": True,
    "application": False,
}
