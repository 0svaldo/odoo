# -*- coding: utf-8 -*-
# from odoo import http


# class OlcAssess(http.Controller):
#     @http.route('/olc_assess/olc_assess', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/olc_assess/olc_assess/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('olc_assess.listing', {
#             'root': '/olc_assess/olc_assess',
#             'objects': http.request.env['olc_assess.olc_assess'].search([]),
#         })

#     @http.route('/olc_assess/olc_assess/objects/<model("olc_assess.olc_assess"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('olc_assess.object', {
#             'object': obj
#         })

