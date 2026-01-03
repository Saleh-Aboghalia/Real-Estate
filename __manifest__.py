{
    "name": "App One",
    "author": "Saleh Ahmed",
    "category": "Tools",
    "version": "17.0.1.0",
    "depends": [
        "base","sale_management","account_accountant","mail",
    ],
    "data": [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence.xml',
        'data/data.xml',
        'views/base_menu.xml',
        'views/property_views.xml',
        'views/owner_views.xml',
        'views/tag_views.xml',
        'views/sale_order_views.xml',
        'views/account_move_views.xml',
        'views/building_views.xml',
        'views/property_history_views.xml',
        'wizard/change_state_wizard_views.xml',
        'reports/property_report.xml',


    ],
    "assets":{
        'web.assets_backend':[
            'app_one/static/src/css/property.css',
            'app_one/static/src/components/listView/listView.css',
            'app_one/static/src/components/listView/listView.js',
            'app_one/static/src/components/listView/listView.xml',
            'app_one/static/src/components/formView/formView.js',
            'app_one/static/src/components/formView/formView.css',
            'app_one/static/src/components/formView/formView.xml',
        ],
        'web.report_assets_common':['app_one/static/src/css/font.css'],
    },

    "application": True,
}
