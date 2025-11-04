{
    'name': "Class Training",

    'summary': "Short (1 phrase/line) summary of the module's purpose",

    'description': """
        In this module you can manage class based trainings.
    """,

    'author': "My Company",
    'website': "https://www.yourcompany.com",

    'category': 'Training',
    'version': '19.0.1',

    'depends': ['base', 'bdev_training'],

    'data': [
        'views/room.xml',
        'views/class_training.xml',
        'views/menu.xml',
        'views/bdev_training_training.xml',
        'wizards/create_class_training_wizard.xml',
        'wizards/bdev_training_create_training_wizard.xml',
        'security/ir.model.access.csv',
    ],

    'application': True,
    'installable': True,
}

