# POS Price & Duration Display

Display sale price and service duration in Odoo 19 Point of Sale interface.

## Features

- Service duration field on products (float, in hours)
- Duration display on POS product cards
- Duration display in order lines
- Duration on printed receipts
- Professional formatting and color coding
- Complete error handling

## Installation

1. Copy module to addons folder:
```bash
cp -r pos_price_duration_display /path/to/odoo/addons/
```

2. Restart Odoo and update apps list

3. Install module from Apps menu

## Usage

Duration will automatically display:
- On product cards in POS (colored badges)
- In order lines (with total if quantity > 1)
- On printed receipts

## Module Structure

```
pos_price_duration_display/
├── __manifest__.py
├── __init__.py
├── models/
│   ├── __init__.py
│   ├── product_template.py
│   └── pos_session.py
├── static/src/
│   ├── js/
│   │   ├── utils.js
│   │   ├── models/
│   │   │   ├── order_extension.js
│   │   │   └── orderline_extension.js
│   │   └── components/
│   │       └── product_card.js
│   ├── xml/
│   │   └── templates.xml
│   └── css/
│       └── pos_duration.css
├── views/
│   └── product_views.xml
└── README.md
```

## Duration Format Examples

| Input | Display |
|-------|---------|
| 0.25  | 15 min  |
| 0.5   | 30 min  |
| 1     | 1 hour  |
| 1.5   | 1h 30min|
| 2     | 2 hours |

## Color Coding

- **Green**: Quick service (< 30 min)
- **Orange**: Standard service (30 min - 2 hours)
- **Red**: Extended service (> 2 hours)

## Requirements

- Odoo 19.0
- Python 3.10+
- PostgreSQL 15+

## Troubleshooting

**Module not appearing:**
```bash
./odoo-bin -c odoo.conf -u base -d your_database
```

**Duration not showing:**
1. Check `service_duration` is set on product
2. Verify product is "Available in POS"
3. Restart POS session
4. Check browser console (F12) for errors

**Assets not loading:**
- Clear browser cache (Ctrl+Shift+R)
- Restart Odoo
- Check manifest 'assets' section

## License

LGPL-3

## Author

Your Company

## Version

19.0.1.0.0