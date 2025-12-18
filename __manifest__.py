{
    'name': 'Deleted Sales Quotations',
    'version': '19.0.1.0',
    'category': 'Sales',
    'summary': 'Track deleted quotations with user and date',
    'description': """
        This module keeps a log of deleted sales quotations.
        It allows managers to:
        - View deleted quotations
        - Know who deleted them
        - Track deletion date
        """,
    'author': 'Mohamed Yehya',
    'website': '',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/sale_quotation_trash_views.xml',
        'views/sale_menu_views.xml',
    ],
    'installable': True,
    'application': False,
}
