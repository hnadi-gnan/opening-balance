{
    'name': 'Opening Balance Manager',
    'version': '1.0',
    'depends': ['account'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/opening_balance_views.xml',
        'wizard/create_move_wizard_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
}
