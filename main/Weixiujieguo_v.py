#coding:utf-8
import base64, copy, logging, os, sys, time, xlrd, json, datetime, configparser
from django.http import JsonResponse
from django.apps import apps
import numbers
from django.db.models.aggregates import Count,Sum
from django.db.models import Case, When, IntegerField, F
from django.forms import model_to_dict
import requests
from util.CustomJSONEncoder import CustomJsonEncoder
from .models import RepairResult
from util.codes import *
from util.auth import Auth
from util.common import Common
import util.message as mes
from django.db import connection
import random
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect
from django.db.models import Q
from util.baidubce_api import BaiDuBce
from .config_model import config


def weixiujieguo_register(request):
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        req_dict['password'] = Common.md5(Common, req_dict.get('password'))

        repair_result_instance = RepairResult()
        error = repair_result_instance.createbyreq(req_dict)
        if error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = "User already exists, please do not register again!"
        else:
            msg['data'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_login(request):
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        req_dict['password'] = Common.md5(Common, req_dict.get('password'))
        repair_result_instance = RepairResult()
        datas = repair_result_instance.getbyparams(req_dict)
        if not datas:
            msg['code'] = password_error_code
            msg['msg'] = mes.password_error_code
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        try:
            __sfsh__= RepairResult.__sfsh__
        except:
            __sfsh__=None

        if  __sfsh__=='Yes':
            if datas[0].get('sfsh')!='Yes':
                msg['code']=other_code
                msg['msg'] = "Account is locked, please contact administrator for review!"
                return JsonResponse(msg, encoder=CustomJsonEncoder)
                
        req_dict['id'] = datas[0].get('id')

        return Auth.authenticate(Auth, RepairResult, req_dict)


def weixiujieguo_logout(request):
    if request.method in ["POST", "GET"]:
        msg = {
            "msg": "Logout successful",
            "code": 0
        }

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def weixiujieguo_resetPass(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code}

        req_dict = request.session.get("req_dict")

        repair_result_instance = RepairResult()
        columns=  repair_result_instance.getallcolumn()

        try:
            __loginUserColumn__= RepairResult.__loginUserColumn__
        except:
            __loginUserColumn__=None
        username=req_dict.get(list(req_dict.keys())[0])
        if __loginUserColumn__:
            username_str=__loginUserColumn__
        else:
            username_str=username
        if 'password' in columns:
            password_str='password'
        else:
            password_str='password'

        init_pwd = '123456'
        init_pwd = Common.md5(Common, init_pwd)
        recordsParam = {}
        recordsParam[username_str] = req_dict.get("username")
        records=repair_result_instance.getbyparams(recordsParam)
        if len(records)<1:
            msg['code'] = 400
            msg['msg'] = 'User does not exist'
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        eval('''RepairResult.objects.filter({}='{}').update({}='{}')'''.format(username_str,username,password_str,init_pwd))
        
        return JsonResponse(msg, encoder=CustomJsonEncoder)



def weixiujieguo_session(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg": mes.normal_code, "data": {}}

        req_dict={"id":request.session.get('params').get("id")}
        repair_result_instance = RepairResult()
        msg['data']  = repair_result_instance.getbyparams(req_dict)[0]

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def weixiujieguo_default(request):

    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        req_dict.update({"isdefault":"Yes"})
        repair_result_instance = RepairResult()
        data=repair_result_instance.getbyparams(req_dict)
        if len(data)>0:
            msg['data']  = data[0]
        else:
            msg['data']  = {}
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_page(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")

        global RepairResult

        #获取全部列名
        repair_result_instance = RepairResult()
        columns=  repair_result_instance.getallcolumn()

        if "vipread" in req_dict and "vipread" not in columns:
          del req_dict["vipread"]

        #当前登录用户所在表
        tablename = request.session.get("tablename")

        '''__authSeparate__This attribute is true, params add userid, backend only query personal data'''
        try:
            __authSeparate__=RepairResult.__authSeparate__
        except:
            __authSeparate__=None

        if __authSeparate__=="Yes":
            tablename=request.session.get("tablename")
            if tablename!="users" and 'userid' in columns and 'userid' not in req_dict:
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        #When project attribute hasMessage is "Yes", the system automatically generates the message board table messages, and the table attribute hasMessage is also set to "Yes", fields include userid (user id), username (user name), content (message content), reply (reply)
        #Interface page needs to distinguish permissions, ordinary users view their own messages and reply records, administrators view all messages and reply records
        try:
            __hasMessage__=RepairResult.__hasMessage__
        except:
            __hasMessage__=None
        if  __hasMessage__=="Yes":
            tablename=request.session.get("tablename")
            if tablename!="users":
                req_dict["userid"]=request.session.get("params").get("id")

        # Determine the table attribute isAdmin, if true, it is an administrator table
        # When table attribute isAdmin="Yes", the user table that is brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
        __isAdmin__ = None

        allModels = apps.get_app_config('main').get_models()
        for m in allModels:
            if m.__tablename__==tablename:

                try:
                    __isAdmin__ = m.__isAdmin__
                except:
                    __isAdmin__ = None
                break

        # Current table also has administrator permission table
        if  __isAdmin__ == "Yes" and 'RepairResult' != 'forum' :
            if req_dict.get("userid") and 'RepairResult' != 'chat' and 'RepairResult' != 'examrecord':
                del req_dict["userid"]
        else:
            if tablename!="users" and tablename!="jdfnl" and 'RepairResult'[:7]!='discuss' and "userid" in repair_result_instance.getallcolumn():
                req_dict["userid"] = request.session.get("params").get("id")

        #When the column attribute authTable has a value (a user table) [the column name must be consistent with the login field name of the user table], the corresponding table has a hidden attribute authTable as "Yes", then when the user views the table information, they can only view their own
        try:
            __authTables__=RepairResult.__authTables__
        except:
            __authTables__=None

        if __authTables__!=None and  __authTables__!={} and __isAdmin__ == "Yes":
            for authColumn,authTable in __authTables__.items():
                if authTable==tablename:
                    params = request.session.get("params")
                    req_dict[authColumn]=params.get(authColumn)
                    username=params.get(authColumn)
                    break
        if tablename == 'user':
            from .models import User
            req_dict['account'] = request.session.get("params").get(User.__loginUserColumn__)
            if 'userid' in req_dict.keys():
                del req_dict["userid"]
        if tablename == 'repair_staff':
            from .models import RepairStaff
            req_dict['repair_username'] = request.session.get("params").get(RepairStaff.__loginUserColumn__)
            if 'userid' in req_dict.keys():
                del req_dict["userid"]
        q = Q()

        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = repair_result_instance.page(req_dict, request, q)
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_autoSort(request):
    '''
    ．Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [frontend does not display this field] field (updated when calling info/detail interface), sort query by clicktime)
Used in main information lists (such as product lists, news lists), just display the latest 5 clicked or newly added records
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        repair_result_instance = RepairResult()
        if "clicknum"  in repair_result_instance.getallcolumn():
            req_dict['sort']='clicknum'
        elif "browseduration"  in repair_result_instance.getallcolumn():
            req_dict['sort']='browseduration'
        else:
            req_dict['sort']='clicktime'
        req_dict['order']='desc'
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = repair_result_instance.page(req_dict)

        return JsonResponse(msg, encoder=CustomJsonEncoder)

#Category list
def weixiujieguo_lists(request):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":[]}
        repair_result_instance = RepairResult()
        msg['data'],_,_,_,_  = repair_result_instance.page({})
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_query(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            query_result = RepairResult.objects.filter(**request.session.get("req_dict")).values()
            msg['data'] = query_result[0]
        except Exception as e:

            msg['code'] = crud_error_code
            msg['msg'] = f"Error occurred: {e}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_list(request):
    '''
    Frontend pagination
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        #Get all column names
        repair_result_instance = RepairResult()
        columns=  repair_result_instance.getallcolumn()
        if "vipread" in req_dict and "vipread" not in columns:
          del req_dict["vipread"]
        #Table attribute [foreEndList] frontend list: similar to the backend default list page, just placed in the frontend, No: means no such page, Yes: means there is such a page (can be viewed without login), Front need login: means there is such a page and need to login to view
        try:
            __foreEndList__=RepairResult.__foreEndList__
        except:
            __foreEndList__=None
        try:
            __foreEndListAuth__=RepairResult.__foreEndListAuth__
        except:
            __foreEndListAuth__=None

        #authSeparate
        try:
            __authSeparate__=RepairResult.__authSeparate__
        except:
            __authSeparate__=None

        if __foreEndListAuth__ =="Yes" and __authSeparate__=="Yes":
            tablename=request.session.get("tablename")
            if tablename!="users" and request.session.get("params") is not None:
                req_dict['userid']=request.session.get("params").get("id")

        tablename = request.session.get("tablename")
        if tablename == "users" and req_dict.get("userid") != None:#Judge whether userid column name exists
            del req_dict["userid"]
        else:
            __isAdmin__ = None

            allModels = apps.get_app_config('main').get_models()
            for m in allModels:
                if m.__tablename__==tablename:

                    try:
                        __isAdmin__ = m.__isAdmin__
                    except:
                        __isAdmin__ = None
                    break

            if __isAdmin__ == "Yes":
                if req_dict.get("userid"):
                    # del req_dict["userid"]
                    pass
            else:
                #Non-administrator permission table, judge whether the current table field name has userid
                if "userid" in columns:
                    try:
                        pass
                    except:
                        pass
        #When the column attribute authTable has a value (a user table) [the column name must be consistent with the login field name of the user table], the corresponding table has a hidden attribute authTable as "Yes", then when the user views the table information, they can only view their own
        try:
            __authTables__=RepairResult.__authTables__
        except:
            __authTables__=None

        if __authTables__!=None and  __authTables__!={} and __foreEndListAuth__=="Yes":
            for authColumn,authTable in __authTables__.items():
                if authTable==tablename:
                    try:
                        del req_dict['userid']
                    except:
                        pass
                    params = request.session.get("params")
                    req_dict[authColumn]=params.get(authColumn)
                    username=params.get(authColumn)
                    break
        
        if RepairResult.__tablename__[:7]=="discuss":
            try:
                del req_dict['userid']
            except:
                pass


        q = Q()
        msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
        msg['data']['pageSize']  = repair_result_instance.page(req_dict, request, q)
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_save(request):
    '''
    Backend add
    '''
    request.funname = __name__+"."+weixiujieguo_save.__name__
    request.operation = "Add repair result"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        if 'clicktime' in req_dict.keys():
            del req_dict['clicktime']
        tablename=request.session.get("tablename")
        __isAdmin__ = None
        allModels = apps.get_app_config('main').get_models()
        for m in allModels:
            if m.__tablename__==tablename:

                try:
                    __isAdmin__ = m.__isAdmin__
                except:
                    __isAdmin__ = None
                break

        #获取全部列名
        repair_result_instance = RepairResult()
        columns=  repair_result_instance.getallcolumn()
        if tablename!='users' and req_dict.get("userid")!=None and 'userid' in columns  and __isAdmin__!='是':
            params=request.session.get("params")
            req_dict['userid']=params.get('id')


        if 'addtime' in req_dict.keys():
            del req_dict['addtime']

        idOrErr= repair_result_instance.createbyreq(req_dict)
        if idOrErr is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = idOrErr
        else:
            msg['data'] = idOrErr

        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_add(request):
    '''
    Frontend add
    '''
    request.funname = __name__+"."+weixiujieguo_add.__name__
    request.operation = "Add repair result"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        tablename=request.session.get("tablename")

        #获取全部列名
        repair_result_instance = RepairResult()
        columns=  repair_result_instance.getallcolumn()
        try:
            __authSeparate__=RepairResult.__authSeparate__
        except:
            __authSeparate__=None

        if __authSeparate__=="是":
            tablename=request.session.get("tablename")
            if tablename!="users" and 'userid' in columns:
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        try:
            __foreEndListAuth__=RepairResult.__foreEndListAuth__
        except:
            __foreEndListAuth__=None

        if __foreEndListAuth__ and __foreEndListAuth__!="否":
            tablename=request.session.get("tablename")
            if tablename!="users":
                req_dict['userid']=request.session.get("params").get("id")


        if 'addtime' in req_dict.keys():
            del req_dict['addtime']
        repair_result_instance = RepairResult()
        error= repair_result_instance.createbyreq(req_dict)
        if error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['data'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_thumbsup(request,id_):
    '''
     点赞：表属性thumbsUp[是/否]，刷表新增thumbsupnum赞和crazilynum踩字段，
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        repair_result_instance = RepairResult()
        rets=repair_result_instance.getbyid(id_)

        update_dict={
        "id":id_,
        }
        if type_==1:#赞
            update_dict["thumbsupnum"]=int(rets[0].get('thumbsupnum'))+1
        elif type_==2:#踩
            update_dict["crazilynum"]=int(rets[0].get('crazilynum'))+1
        error = repair_result_instance.updatebyparams(update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def weixiujieguo_info(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        repair_result_instance = RepairResult()
        data = repair_result_instance.getbyid(int(id_))
        if len(data)>0:
            msg['data']=data[0]
            if msg['data'].__contains__("reversetime"):
                if isinstance(msg['data']['reversetime'], datetime.datetime):
                    msg['data']['reversetime'] = msg['data']['reversetime'].strftime("%Y-%m-%d %H:%M:%S")
                else:
                    if msg['data']['reversetime'] != None:
                        reversetime = datetime.datetime.strptime(msg['data']['reversetime'], '%Y-%m-%d %H:%M:%S')
                        msg['data']['reversetime'] = reversetime.strftime("%Y-%m-%d %H:%M:%S")

        #浏览点击次数
        try:
            __browseClick__= RepairResult.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__=="是"  and  "clicknum"  in repair_result_instance.getallcolumn():
            try:
                clicknum=int(data[0].get("clicknum",0))+1
            except:
                clicknum=0+1
            click_dict={"id":int(id_),"clicknum":clicknum,"clicktime":datetime.datetime.now()}
            ret=repair_result_instance.updatebyparams(click_dict)
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_detail(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        repair_result_instance = RepairResult()
        data = repair_result_instance.getbyid(int(id_))
        if len(data)>0:
            msg['data']=data[0]
            if msg['data'].__contains__("reversetime"):
                if isinstance(msg['data']['reversetime'], datetime.datetime):
                    msg['data']['reversetime'] = msg['data']['reversetime'].strftime("%Y-%m-%d %H:%M:%S")
                else:
                    if msg['data']['reversetime'] != None:
                        reversetime = datetime.datetime.strptime(msg['data']['reversetime'], '%Y-%m-%d %H:%M:%S')
                        msg['data']['reversetime'] = reversetime.strftime("%Y-%m-%d %H:%M:%S")

        #浏览点击次数
        try:
            __browseClick__= RepairResult.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__=="是"   and  "clicknum"  in repair_result_instance.getallcolumn():
            try:
                clicknum=int(data[0].get("clicknum",0))+1
            except:
                clicknum=0+1
            click_dict={"id":int(id_),"clicknum":clicknum,"clicktime":datetime.datetime.now()}

            ret=repair_result_instance.updatebyparams(click_dict)
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_update(request):
    '''
    '''
    request.funname = __name__+"."+weixiujieguo_update.__name__
    request.operation = "Update repair result"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        
        # Check if id is present in req_dict
        if 'id' not in req_dict:
            msg['code'] = 400
            msg['msg'] = "Missing id parameter"
            return JsonResponse(msg)
            
        if 'clicktime' in req_dict.keys() and req_dict['clicktime']=="None":
            del req_dict['clicktime']
        error = None
        try:
            repair_result_instance = RepairResult()
            if req_dict.get("mima") and "mima" not in repair_result_instance.getallcolumn() :
                del req_dict["mima"]
            if req_dict.get("password") and "password" not in repair_result_instance.getallcolumn() :
                del req_dict["password"]
            try:
                del req_dict["clicknum"]
            except:
                pass


            error = repair_result_instance.updatebyparams(req_dict)
        except Exception as e:
            print(f"Error in weixiujieguo_update: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg)


def weixiujieguo_delete(request):
    '''
    Batch delete
    '''
    request.funname = __name__+"."+weixiujieguo_delete.__name__
    request.operation = "Delete repair result"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        repair_result_instance = RepairResult()
        error=repair_result_instance.deletes(req_dict.get("ids"))
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def weixiujieguo_vote(request,id_):
    '''
    浏览点击次数（表属性[browseClick:是/否]，点击字段（clicknum），调用info/detail接口的时候后端自动+1）、投票功能（表属性[vote:是/否]，投票字段（votenum）,调用vote接口后端votenum+1）
统计商品或新闻的点击次数；提供新闻的投票功能
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code}


        repair_result_instance = RepairResult()
        data= repair_result_instance.getbyid(int(id_))
        for i in data:
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=repair_result_instance.updatebyparams(params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return JsonResponse(msg)

def weixiujieguo_importExcel(request):
    request.funname = __name__+"."+weixiujieguo_importExcel.__name__
    request.operation = "Import repair result"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "Success", "data": {}}

        excel_file = request.FILES.get("file", "")
        file_type = excel_file.name.split('.')[1]
        
        if file_type in ['xlsx', 'xls']:
            data = xlrd.open_workbook(filename=None, file_contents=excel_file.read())
            table = data.sheets()[0]
            rows = table.nrows
            
            try:
                repair_result_instance = RepairResult()
                for row in range(1, rows):
                    row_values = table.row_values(row)
                    req_dict = {}
                    repair_result_instance.createbyreq(req_dict)
                    
            except:
                pass
                
        else:
            msg = {
                "msg": "File type error",
                "code": 500
            }
                
        return JsonResponse(msg)

def weixiujieguo_autoSort2(request):
    return JsonResponse({"code": 0, "msg": '',  "data":{}})



def weixiujieguo_count(request):
    '''
    Total count interface
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "Success", "data": {}}
        req_dict = request.session.get("req_dict")
        where = ' where 1 = 1 '
        for key in req_dict:
            if req_dict[key] != None:
                where = where + " and key like '{0}'".format(req_dict[key])
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        if decode_str['tablename'] == 'yonghu':
            where = where + " and account ='{0}' ".format(decode_str['params']['account'])
        if decode_str['tablename'] == 'weixiurenyuan':
            where = where + " and repair_username ='{0}' ".format(decode_str['params']['repair_username'])
        
        sql = "SELECT count(*) AS count FROM repair_result {0}".format(where)
        count = 0
        cursor = connection.cursor()
        cursor.execute(sql)
        desc = cursor.description
        data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()] 
        for online_dict in data_dict:
            count = online_dict['count']
        msg['data'] = count

        return JsonResponse(msg, encoder=CustomJsonEncoder)

# （按值统计）时间统计类型
def weixiujieguo_value(request, xColumnName, yColumnName, timeStatType):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}
        where = ' where 1 = 1 '
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        if decode_str['tablename'] == 'yonghu':
            where = where + " and account ='{0}' ".format(decode_str['params']['account'])
        if decode_str['tablename'] == 'weixiurenyuan':
            where = where + " and repair_username ='{0}' ".format(decode_str['params']['repair_username'])
        sql = ''
        if timeStatType == '日':
            sql = "SELECT DATE_FORMAT({0}, '%Y-%m-%d') {0}, ROUND(sum({1}),2) total FROM repair_result {2} GROUP BY DATE_FORMAT({0}, '%Y-%m-%d')".format(xColumnName, yColumnName, where, '%Y-%m-%d')

        if timeStatType == '月':
            sql = "SELECT DATE_FORMAT({0}, '%Y-%m') {0}, ROUND(sum({1}),2) total FROM repair_result {2} GROUP BY DATE_FORMAT({0}, '%Y-%m')".format(xColumnName, yColumnName, where, '%Y-%m')

        if timeStatType == '年':
            sql = "SELECT DATE_FORMAT({0}, '%Y') {0}, ROUND(sum({1}),2) total FROM repair_result {2} GROUP BY DATE_FORMAT({0}, '%Y')".format(xColumnName, yColumnName, where, '%Y')

        L = []
        cursor = connection.cursor()
        cursor.execute(sql)
        desc = cursor.description
        data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()]
        for online_dict in data_dict:
            for key in online_dict:
                if 'datetime.datetime' in str(type(online_dict[key])):
                    online_dict[key] = online_dict[key].strftime(
                        "%Y-%m-%d %H:%M:%S")
                else:
                    pass
            L.append(online_dict)
        msg['data'] = L
        req_dict = request.session.get("req_dict")
        if "order" in req_dict:
            order = req_dict["order"]
            if order == "desc":
                msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),key=lambda x: x['total'],reverse=True)
            else:
                msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),key=lambda x: x['total'])

        if "limit" in req_dict and int(req_dict["limit"]) < len(L):
            msg['data'] = msg['data'][:int(req_dict["limit"])]
        return JsonResponse(msg, encoder=CustomJsonEncoder)

# 按值统计
def weixiujieguo_o_value(request, xColumnName, yColumnName):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}
        where = ' where 1 = 1 '
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        if decode_str['tablename'] == 'yonghu':
            where = where + " and account ='{0}' ".format(decode_str['params']['account'])
        if decode_str['tablename'] == 'weixiurenyuan':
            where = where + " and repair_username ='{0}' ".format(decode_str['params']['repair_username'])

        sql = "SELECT {0}, ROUND(sum({1}),2) AS total FROM repair_result {2} GROUP BY {0}".format(xColumnName, yColumnName, where)
        L = []
        cursor = connection.cursor()
        cursor.execute(sql)
        desc = cursor.description
        data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()]
        for online_dict in data_dict:
            for key in online_dict:
                if 'datetime.datetime' in str(type(online_dict[key])):
                    online_dict[key] = online_dict[key].strftime(
                        "%Y-%m-%d %H:%M:%S")
                else:
                    pass
            L.append(online_dict)
        msg['data'] = L
        req_dict = request.session.get("req_dict")
        if "order" in req_dict:
            order = req_dict["order"]
            if order == "desc":
                msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),key=lambda x: x['total'],reverse=True)
            else:
                msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),key=lambda x: x['total'])

        if "limit" in req_dict and int(req_dict["limit"]) < len(L):
            msg['data'] = msg['data'][:int(req_dict["limit"])]
        return JsonResponse(msg, encoder=CustomJsonEncoder)

# （按值统计）时间统计类型(多)
def weixiujieguo_valueMul(request, xColumnName, timeStatType):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": []}

        req_dict = request.session.get("req_dict")

        where = ' where 1 = 1 '
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        if decode_str['tablename'] == 'yonghu':
            where = where + " and account ='{0}' ".format(decode_str['params']['account'])
        if decode_str['tablename'] == 'weixiurenyuan':
            where = where + " and repair_username ='{0}' ".format(decode_str['params']['repair_username'])

        for item in req_dict['yColumnNameMul'].split(','):
            sql = ''
            if timeStatType == '日':
                sql = "SELECT DATE_FORMAT({0}, '%Y-%m-%d') {0}, ROUND(sum({1}),2) total FROM repair_result {2} GROUP BY DATE_FORMAT({0}, '%Y-%m-%d') LIMIT 10".format(xColumnName, item, where, '%Y-%m-%d')

            if timeStatType == '月':
                sql = "SELECT DATE_FORMAT({0}, '%Y-%m') {0}, ROUND(sum({1}),2) total FROM repair_result {2} GROUP BY DATE_FORMAT({0}, '%Y-%m') LIMIT 10".format(xColumnName, item, where, '%Y-%m')

            if timeStatType == '年':
                sql = "SELECT DATE_FORMAT({0}, '%Y') {0}, ROUND(sum({1}),2) total FROM repair_result {2} GROUP BY DATE_FORMAT({0}, '%Y') LIMIT 10".format(xColumnName, item, where, '%Y')

            L = []
            cursor = connection.cursor()
            cursor.execute(sql)
            desc = cursor.description
            data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()]
            for online_dict in data_dict:
                for key in online_dict:
                    if 'datetime.datetime' in str(type(online_dict[key])):
                        online_dict[key] = online_dict[key].strftime(
                            "%Y-%m-%d %H:%M:%S")
                    else:
                        pass
                L.append(online_dict)
            msg['data'].append(L)
        return JsonResponse(msg, encoder=CustomJsonEncoder)

# （按值统计(多)）
def weixiujieguo_o_valueMul(request, xColumnName):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": []}

        req_dict = request.session.get("req_dict")
        where = ' where 1 = 1 '
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        if decode_str['tablename'] == 'yonghu':
            where = where + " and account ='{0}' ".format(decode_str['params']['account'])
        if decode_str['tablename'] == 'weixiurenyuan':
            where = where + " and repair_username ='{0}' ".format(decode_str['params']['repair_username'])
        for item in req_dict['yColumnNameMul'].split(','):
            sql = "SELECT {0}, ROUND(sum({1}),2) AS total FROM repair_result {2} GROUP BY {0} LIMIT 10".format(xColumnName, item, where)
            L = []
            cursor = connection.cursor()
            cursor.execute(sql)
            desc = cursor.description
            data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()]
            for online_dict in data_dict:
                for key in online_dict:
                    if 'datetime.datetime' in str(type(online_dict[key])):
                        online_dict[key] = online_dict[key].strftime(
                            "%Y-%m-%d %H:%M:%S")
                    else:
                        pass
                L.append(online_dict)
            msg['data'].append(L)
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def weixiujieguo_group(request, columnName):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "成功", "data": {}}

        where = ' where 1 = 1 '
        token = request.META.get('HTTP_TOKEN')
        decode_str = eval(base64.b64decode(token).decode("utf8"))
        if decode_str['tablename'] == 'yonghu':
            where = where + " and account ='{0}' ".format(decode_str['params']['account'])
        if decode_str['tablename'] == 'weixiurenyuan':
            where = where + " and repair_username ='{0}' ".format(decode_str['params']['repair_username'])
        sql = "SELECT COUNT(*) AS total, " + columnName + " FROM repair_result " + where + " GROUP BY " + columnName
        L = []
        cursor = connection.cursor()
        cursor.execute(sql)
        desc = cursor.description
        data_dict = [dict(zip([col[0] for col in desc], row)) for row in cursor.fetchall()]
        for online_dict in data_dict:
            for key in online_dict:
                if 'datetime.datetime' in str(type(online_dict[key])):
                    online_dict[key] = online_dict[key].strftime("%Y-%m-%d")
                else:
                    pass
            L.append(online_dict)
        msg['data'] = L
        req_dict = request.session.get("req_dict")
        if "order" in req_dict:
            order = req_dict["order"]
            if order == "desc":
                msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),key=lambda x: x['total'],reverse=True)
            else:
                msg['data'] = sorted((x for x in msg['data'] if x['total'] is not None),key=lambda x: x['total'])

        if "limit" in req_dict and int(req_dict["limit"]) < len(L):
            msg['data'] = msg['data'][:int(req_dict["limit"])]
        return JsonResponse(msg, encoder=CustomJsonEncoder)









