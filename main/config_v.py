# coding:utf-8

import logging

from django.http import JsonResponse

from .config_model import config
from util.codes import *
from util import message as mes


def config_page(request):
    '''
    Get parameter information
    :return:
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,
               "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get('req_dict', {})
        try:
            # Create an instance of the config model and call page method
            config_instance = config()
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize'] = config_instance.page(req_dict, request)
        except Exception as e:
            print(f"Error in config_page: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        return JsonResponse(msg)


def config_list(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,
               "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get("req_dict", {})

        try:
            # Create an instance of the config model and call page method
            config_instance = config()
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize'] = config_instance.page(req_dict, request)
        except Exception as e:
            print(f"Error in config_list: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"

        return JsonResponse(msg)


def config_info(request, id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        # Create an instance of the config model and call getbyid method
        config_instance = config()
        data = config_instance.getbyid(int(id_))
        if len(data) > 0:
            msg['data'] = data[0]
        return JsonResponse(msg)


def config_detail(request, id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        # Create an instance of the config model and call getbyid method
        config_instance = config()
        data = config_instance.getbyid(int(id_))
        if len(data) > 0:
            msg['data'] = data[0]
        return JsonResponse(msg)


def config_save(request):
    '''
    Create parameter information
    :return:
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        req_dict = request.session.get('req_dict', {})
        # Create an instance of the config model
        config_instance = config()
        param1 = config_instance.getbyparams(req_dict)
        if param1:
            msg['code'] = id_exist_code
            msg['msg'] = mes.id_exist_code
            return JsonResponse(msg)

        error = config_instance.createbyreq(req_dict)
        logging.warning("save_config.res=========>{}".format(error))
        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def config_add(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict", {})

        # Create an instance of the config model and call createbyreq method
        config_instance = config()
        error = config_instance.createbyreq(req_dict)
        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def config_update(request):
    '''
    Update parameter information
    :return:
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        req_dict = request.session.get('req_dict', {})

        # Create an instance of the config model and call updatebyparams method
        config_instance = config()
        config_instance.updatebyparams(req_dict)

        return JsonResponse(msg)


def config_delete(request):
    '''
    Delete parameter information
    :return:
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        req_dict = request.session.get('req_dict', {})
        # Create an instance of the config model and call deletes method
        config_instance = config()
        config_instance.deletes(req_dict.get("ids", []))

        return JsonResponse(msg)
