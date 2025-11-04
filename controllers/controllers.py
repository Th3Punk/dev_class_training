# from odoo import http


# class BdevClassTraining(http.Controller):
#     @http.route('/bdev_class_training/bdev_class_training', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/bdev_class_training/bdev_class_training/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('bdev_class_training.listing', {
#             'root': '/bdev_class_training/bdev_class_training',
#             'objects': http.request.env['bdev_class_training.bdev_class_training'].search([]),
#         })

#     @http.route('/bdev_class_training/bdev_class_training/objects/<model("bdev_class_training.bdev_class_training"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('bdev_class_training.object', {
#             'object': obj
#         })

