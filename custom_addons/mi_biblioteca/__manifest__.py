
{
    'name': 'Mi Biblioteca',
    'version': '19.0.1.0.0',
    'summary': 'Gestión de libros',
    'author': 'Mari Carmen',
    'license': 'LGPL-3',
    'depends': ['base', 'contacts'],
    'data': [
        'security/ir.model.access.csv',
        'data/tema_data.xml',
        'views/libro_views.xml',
        'views/tema_views.xml',
        'views/prestamo_views.xml',
        'views/res_partner_views.xml',
    ],
    'application': True,
    'installable': True,
}
