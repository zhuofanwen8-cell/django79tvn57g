# coding:utf-8

from django.http import JsonResponse

from .users_model import users
from util.codes import *
from util.auth import Auth
import util.message as mes
from dj2.settings import host,port,user,passwd,dbName,hasHadoop

def users_login(request):
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        if req_dict.get('role')!=None:
            del req_dict['role']
        
        # Create an instance of users model and call getbyparams method
        user_instance = users()
        datas = user_instance.getbyparams(req_dict)
        if not datas:
            msg['code'] = password_error_code
            msg['msg'] = mes.password_error_code
            return JsonResponse(msg)

        req_dict['id'] = datas[0].get('id')
        return Auth.authenticate(Auth, users, req_dict)


def users_register(request):
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")

        idOrErr = (users()).createbyreq(req_dict)
        if idOrErr is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = idOrErr
        else:
            msg['data'] = idOrErr
        return JsonResponse(msg)


def users_session(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg":mes.normal_code, "data": {}}

        try:
            params = request.session.get('params')
            if params and 'id' in params:
                req_dict = {"id": params.get("id")}
                user_instance = users()
                data = user_instance.getbyparams(req_dict)
                if data:
                    msg['data'] = data[0]
                else:
                    msg['code'] = 404
                    msg['msg'] = 'User not found'
            else:
                msg['code'] = 401
                msg['msg'] = 'Session expired'
        except Exception as e:
            print(f"Error in users_session: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"

        return JsonResponse(msg)


def users_logout(request):
    if request.method in ["POST", "GET"]:
        msg = {
            "msg": "Logout successful",
            "code": 0
        }

        return JsonResponse(msg)


def users_page(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,
               "data": {"currPage": 1, "totalPage": 1, "total": 1, "pageSize": 10, "list": []}}
        req_dict = request.session.get("req_dict")
        tablename = request.session.get("tablename")
        try:
            __hasMessage__ = users.__hasMessage__
        except:
            __hasMessage__ = None
        if __hasMessage__ and __hasMessage__ != "No":

            if tablename != "users":
                req_dict["userid"] = request.session.get("params").get("id")
        if tablename == "users":
            try:
                user_instance = users()
                msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
                msg['data']['pageSize'] = user_instance.page(req_dict)
            except Exception as e:
                print(f"Error in users_page: {e}")
                msg['code'] = 500
                msg['msg'] = f"Error: {str(e)}"
        else:
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize'] = [],1,0,0,10

        return JsonResponse(msg)


def users_info(request, id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        try:
            user_instance = users()
            data = user_instance.getbyid(int(id_))
            if len(data) > 0:
                msg['data'] = data[0]
            # Browse click count
            try:
                __browseClick__ = users.__browseClick__
            except:
                __browseClick__ = None

            if __browseClick__ and "clicknum" in (users()).getallcolumn():
                click_dict = {"id": int(id_), "clicknum": str(int(data[0].get("clicknum", 0)) + 1)}
                ret = user_instance.updatebyparams(click_dict)
                if ret != None:
                    msg['code'] = crud_error_code
                    msg['msg'] = ret
        except Exception as e:
            print(f"Error in users_info: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        return JsonResponse(msg)


def users_save(request):
    '''
    '''
    request.funname = __name__+"."+users_update.__name__
    request.operation = "Add Admin"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        req_dict = request.session.get("req_dict")
        if users.objects.filter(username = req_dict['username']).count()>0:
            msg['code'] = crud_error_code
            msg['msg'] = "Account already exists"
            return JsonResponse(msg)
        req_dict['role'] = 'Admin'
        idOrErr = (users()).createbyreq(req_dict)
        if idOrErr is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = idOrErr
        else:
            msg['data'] = idOrErr
        return JsonResponse(msg)


def users_update(request):
    '''
    '''
    request.funname = __name__+"."+users_update.__name__
    request.operation = "Update Admin"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        if req_dict.get("mima") and req_dict.get("password"):
            user_instance = users()
            if "mima" not in user_instance.getallcolumn():
                del req_dict["mima"]
            if "password" not in user_instance.getallcolumn():
                del req_dict["password"]
        try:
            del req_dict["clicknum"]
        except:
            pass
        try:
            user_instance = users()
            error = user_instance.updatebyparams(req_dict)
        except Exception as e:
            print(f"Error in users_update: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def users_delete(request):
    '''
    '''
    request.funname = __name__+"."+users_delete.__name__
    request.operation = "Delete Admin"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        try:
            user_instance = users()
            error = user_instance.deletes(req_dict.get("ids"))
        except Exception as e:
            print(f"Error in users_delete: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if error != None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)
