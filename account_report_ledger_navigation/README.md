# Account report ledger navigation

[![License: OPL-1](https://img.shields.io/badge/license-OPL--1-blue.svg)](https://www.odoo.com/documentation/19.0/legal/licenses.html#odoo-apps)

Technical name: `account_report_ledger_navigation`

## Description

This module adds **Previous account** and **Next account** buttons to the
general ledger, so that accounts can be reviewed one after the other
without going back to the trial balance each time.

The navigation goes through the accounts listed on screen:

- The accounts of the general ledger with the current filters (period,
  companies, journals, draft entries...), sorted by code.
- When a search is typed in the search bar, only the accounts this search
  shows on screen, exactly as Odoo filters the lines (an account also
  shows up when one of its journal items, or its account group, matches
  the search).
- When the general ledger is opened from the trial balance, only the
  accounts the trial balance shows on screen with its own search.

The current account is the one in the search bar, which is where Odoo
puts the account code when the ledger is opened from the trial balance.
The next ledger replaces the current one, so the breadcrumb does not
grow at every click.

Opened again from the menu, the general ledger shows all accounts and the
navigation starts from scratch, even though Odoo keeps the last options
of the report in the browser session.

**This module requires Odoo Enterprise** (it depends on
`account_reports`, licensed under OEEL-1), since that is where the
general ledger it extends lives.

## Usage

From the trial balance (optionally filtered with its search bar), open
the general ledger of an account (the **General ledger** option of the
account line), then click **Next account** or **Previous account** to
review the following or preceding account of the trial balance list.

From the general ledger menu, type a search to filter the accounts, or
none to go through all of them, then click **Next account** (first
account of the list) or **Previous account** (last one).

A message is shown when there is no account further in that direction.

## Bug Tracker

Issues are tracked on
[GitHub Issues](https://github.com/nuxly/nuxly-odoo-addons/issues).

## Credits

### Authors

- Nuxly

### Contributors

- Nuxly <https://github.com/nuxly>

### Maintainers

This module is maintained by Nuxly.

## License

This module is licensed under the
[Odoo Proprietary License v1.0](https://www.odoo.com/documentation/19.0/legal/licenses.html#odoo-apps) (OPL-1).
