import math
from urllib.parse import parse_qs

from PIL.ImageChops import offset
from odoo import http

from odoo.http import request
import json

def valid_response(data,status):
    response_body={
        "data":data,
    }
    return request.make_json_response(response_body,status=status)

def invalid_response(error,status):
    response_body={
        "error":error
    }
    return request.make_json_response(response_body,status=status)




class PropertyApi(http.Controller):
    # @http.route("/v1/property",methods=['POST'],type='http',auth='none',csrf=False)
    # def post_property(self):
    #     args=request.httprequest.data.decode()
    #     vals=json.loads(args)
    #     if not vals.get('name'):
    #         return request.make_json_response({
    #             "message": "Name is required",
    #         }, status=400)
    #     try:
    #         res = request.env['property'].sudo().create(vals)
    #         if res:
    #             return request.make_json_response({
    #                 "message": "Property has been created successfully",
    #                 "id": res.id,
    #                 "name": res.name,
    #             }, status=201)
    #     except Exception as error:
    #         return request.make_json_response({
    #             "message": error,
    #         }, status=400)

    @http.route("/v1/property/json", methods=['POST'], type='json', auth='none', csrf=False)
    def post_property_json(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        res=request.env['property'].sudo().create(vals)
        if res:
            return [{
                "message": "Property has been created successfully "
           }]

    @http.route("/v1/property/<int:property_id>", methods=['PUT'], type='http', auth='none', csrf=False)
    def update_property(self,property_id):
        property_id=request.env['property'].sudo().search([('id','=',property_id)])
        print(property_id)
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        print(vals)
        property_id.write(vals)
        print(property_id.garden_area)
        return request.make_json_response({
            "message": "Property has been Updated successfully",
            "id": property_id,
            "name": property_id.name,
        },status=200)

    @http.route("/v1/property/<int:property_id>", methods=['GET'], type='http', auth='none', csrf=False)
    def get_property(self, property_id):
        try:
            property_id=request.env['property'].sudo().search([('id','=',property_id)])
            if not property_id:
                return request.make_json_response({
                    "message": "There is no property match this id",
                }, status=400)

            return request.make_json_response({
                "id": property_id,
                "name": property_id.name,
                "postcode": property_id.postcode,
                "garden_area": property_id.garden_area,
            }, status=200)


        except Exception as error:
            return request.make_json_response({
                "message": error,
            }, status=400)

    @http.route("/v1/property/<int:property_id>", methods=['DELETE'], type='http', auth='none', csrf=False)
    def delete_property(self,property_id):
        try:
            property_id = request.env['property'].sudo().search([('id', '=', property_id)])
            if not property_id:
                return request.make_json_response({
                    "message": "There is no property match this id",
                }, status=400)
            property_id.unlink()

            return request.make_json_response({
                "message": "property has been deleted successfully",
            }, status=200)


        except Exception as error:
            return request.make_json_response({
                "message": error,
            }, status=400)

    @http.route("/v1/properties", methods=['GET'], type='http', auth='none', csrf=False)
    def get_property_list(self):
        try:
            params=parse_qs(request.httprequest.query_string.decode('utf-8'))
            # print(params)
            property_domain=[]
            page=offset=None
            limit=5
            if params:
                if params.get('limit'):
                    limit=int(params.get('limit')[0])
                if params.get('page'):
                    page=int(params.get('page')[0])

            if page:
                offset=(page*limit)-limit
            if params.get('state'):
                property_domain+=[('state','=',params.get('state')[0])]
            property_ids = request.env['property'].sudo().search(property_domain,offset=offset,limit=limit,order="id desc")
            property_count = request.env['property'].sudo().search_count(property_domain)
            print(property_count)
            if not property_ids:
                return request.make_json_response({
                    "message": "There are not record!",
                }, status=400)

            return request.make_json_response({
                "data": [{
                    "id": property_id.id,
                    "name": property_id.name,
                    "postcode": property_id.postcode,
                    "garden_area": property_id.garden_area,
                } for property_id in property_ids],
                "pagination_info": {
                    "page": page if page else 1,
                    "limit": limit,
                    "pages": math.ceil(property_count / limit) if limit else 1,
                    "count": property_count,
                }
            }, status=200)



        except Exception as error:
            return request.make_json_response({
                "message": error,
           }, status=400)

    @http.route("/v1/property", methods=['POST'], type='http', auth='none', csrf=False)
    def post_property(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        if not vals.get('name'):
            return request.make_json_response({
                "message": "Name is required",
            }, status=400)
        try:
            cr=request.env.cr
            columns=','.join(vals.keys())  #-->name,postcode,---
            values=','.join(['%s']*len(vals)) #---> '%s','%s',-----
            postcode = f"""insert into property ({columns}) values({values}) RETURNING id,name,postcode"""
            query= postcode
            cr.execute(query,tuple(vals.values()))
            res =cr.fetchone()
            print(res)
            # res = request.env['property'].sudo().create(vals)
            if res:
                return request.make_json_response({
                    "message": "Property has been created successfully",
                    "id": res[0],
                    "name": res[1],
                    "postcode": res[2],
                }, status=201)
        except Exception as error:
            return request.make_json_response({
                "message": error,
            }, status=400)