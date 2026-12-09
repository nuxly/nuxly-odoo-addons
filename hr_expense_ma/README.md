# HR expense mileage

[![License: AGPL-3](https://img.shields.io/badge/license-AGPL--3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0.html)

Technical name: `hr_expense_ma`

## Description

Lets employees declare business trips made with their personal vehicle in
Odoo expenses, and computes the reimbursement from an official mileage
allowance scale.

- Trip wizard: departure and arrival from home, work or any address, with
  Google address autocomplete, one way or round trip.
- Distance computed with the Google Distance Matrix API.
- Configurable scale by vehicle type (car or motorcycle), fuel type, fiscal
  power and yearly distance, with the right differential amount when the
  yearly mileage crosses a bracket.
- Yearly mileage counter per employee, kept in sync with the expense state
  and logged on the employee's chatter.

## Usage

Setup:

1. Configure the Google Places API key in the general settings.
2. In Fleet, mark the employees' vehicles as **Personal vehicle** and set
   the employee as driver.
3. Enable **Mileage allowance** on the expense product used for mileage.
4. Enter the scale in **Expenses > Configuration > Mileage allowance scale**.

Use: create an expense with the mileage product, click **Enter Mileage
Trip**, fill in the vehicle, departure and arrival, then **Apply**. The
distance and amount are filled in on the expense.

The employee's yearly counter is updated when the expense is posted in
accounting, and reverted if it goes back to draft or is refused.

## Known limitations

- A Google Maps API key is required, and its usage is billed by Google.
- No official scale is shipped: scale lines must be entered and kept up to
  date.
- A trip can only be entered on a draft expense.

## Bug Tracker

Issues are tracked on
[GitHub Issues](https://github.com/nuxly/nuxly-odoo-addons/issues).

## Credits

### Authors

- Nuxly

### Maintainers

This module is maintained by Nuxly.

## License

This module is licensed under the
[GNU Affero General Public License, version 3](https://www.gnu.org/licenses/agpl-3.0.html).
