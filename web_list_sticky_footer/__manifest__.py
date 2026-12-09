# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

{
    "name": "Account list sticky footer",
    "summary": "Totals footer pinned at the bottom of journal item lists",
    "version": "19.0.1.0.0",
    "category": "Accounting",
    "author": "Nuxly",
    "license": "LGPL-3",
    "images": ["static/description/banner.png"],
    "depends": ["web", "account"],
    "assets": {
        "web.assets_backend": [
            "web_list_sticky_footer/static/src/js/sticky_footer.esm.js",
            "web_list_sticky_footer/static/src/scss/list_sticky_footer.scss",
        ],
    },
    "installable": True,
    "application": False,
}
