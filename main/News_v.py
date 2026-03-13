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
from .models import News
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


def news_register(request):
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        req_dict['mima'] = Common.md5(Common, req_dict.get('mima'))


        try:
            error = News.createbyreq(req_dict)
        except Exception as e:
            print(f"Error in news_register: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = "User already exists, please do not register again!"
        else:
            msg['data'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_login(request):
    if request.method in ["POST", "GET"]:
        msg = {'code': normal_code, "msg": mes.normal_code}
        req_dict = request.session.get("req_dict")
        req_dict['password'] = Common.md5(Common, req_dict.get('password'))
        try:
            datas = (News()).getbyparams(req_dict)
        except Exception as e:
            print(f"Error in news_login: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if not datas:
            msg['code'] = password_error_code
            msg['msg'] = mes.password_error_code
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        try:
            __sfsh__= News.__sfsh__
        except:
            __sfsh__=None

        if  __sfsh__=='Yes':
            if datas[0].get('sfsh')!='Yes':
                msg['code']=other_code
                msg['msg'] = "Account is locked, please contact administrator for review!"
                return JsonResponse(msg, encoder=CustomJsonEncoder)
                
        req_dict['id'] = datas[0].get('id')


        return Auth.authenticate(Auth, News, req_dict)


def news_logout(request):
    if request.method in ["POST", "GET"]:
        msg = {
            "msg": "Logout successful",
            "code": 0
        }

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def news_resetPass(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code}

        req_dict = request.session.get("req_dict")

        columns=  (News()).getallcolumn()

        try:
            __loginUserColumn__= News.__loginUserColumn__
        except:
            __loginUserColumn__=None
        username=req_dict.get(list(req_dict.keys())[0])
        if __loginUserColumn__:
            username_str=__loginUserColumn__
        else:
            username_str=username
        if 'mima' in columns:
            password_str='mima'
        else:
            password_str='password'

        init_pwd = '123456'
        init_pwd = Common.md5(Common, init_pwd)
        recordsParam = {}
        recordsParam[username_str] = req_dict.get("username")
        try:
            records=(News()).getbyparams(recordsParam)
        except Exception as e:
            print(f"Error in news_resetPass: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if len(records)<1:
            msg['code'] = 400
            msg['msg'] = 'User does not exist'
            return JsonResponse(msg, encoder=CustomJsonEncoder)

        eval('''News.objects.filter({}='{}').update({}='{}')'''.format(username_str,username,password_str,init_pwd))
        
        return JsonResponse(msg, encoder=CustomJsonEncoder)



def news_session(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg": mes.normal_code, "data": {}}

        req_dict={"id":request.session.get('params').get("id")}
        try:
            msg['data']  = (News()).getbyparams(req_dict)[0]
        except Exception as e:
            print(f"Error in news_session: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)


def news_default(request):

    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code,"msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        req_dict.update({"isdefault":"Yes"})
        try:
            data=(News()).getbyparams(req_dict)
        except Exception as e:
            print(f"Error in news_default: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if len(data)>0:
            msg['data']  = data[0]
        else:
            msg['data']  = {}
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_page(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")

        global News

        #Get all column names
        columns=  (News()).getallcolumn()

        if "vipread" in req_dict and "vipread" not in columns:
          del req_dict["vipread"]

        #Current login user's table
        tablename = request.session.get("tablename")

        '''__authSeparate__If this property is true, params add userid, backend only queries personal data''' 
        try:
            __authSeparate__=News.__authSeparate__
        except:
            __authSeparate__=None

        if __authSeparate__=="Yes":
            tablename=request.session.get("tablename")
            if tablename!="users" and 'userid' in columns and 'userid' not in req_dict:
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        #When project property hasMessage is "Yes", the system automatically generates a message board table messages, and the table property hasMessage is also set to "Yes", fields include userid (user id), username (username), content (message content), reply (reply)
        #Interface page needs to distinguish permissions, ordinary users view their own messages and reply records, administrators view all messages and reply records
        try:
            __hasMessage__=News.__hasMessage__
        except:
            __hasMessage__=None
        if  __hasMessage__=="Yes":
            tablename=request.session.get("tablename")
            if tablename!="users":
                req_dict["userid"]=request.session.get("params").get("id")

        # Determine the table property isAdmin of the current table, if true, it is an administrator table
        # When table property isAdmin="Yes", the brushed user table is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
        __isAdmin__ = None

        allModels = apps.get_app_config('main').get_models()
        for m in allModels:
            if m.__tablename__==tablename:

                try:
                    __isAdmin__ = m.__isAdmin__
                except:
                    __isAdmin__ = None
                break

        # This table also has administrator permissions
        if  __isAdmin__ == "Yes" and 'News' != 'forum' :
            if req_dict.get("userid") and 'News' != 'chat' and 'News' != 'examrecord':
                del req_dict["userid"]
        else:
            if tablename!="users" and tablename!="jdfnl" and 'News'[:7]!='discuss' and "userid" in (News()).getallcolumn():
                req_dict["userid"] = request.session.get("params").get("id")

        #When column property authTable has a value (a user table) [the column name must be consistent with the login field name of the user table], then the corresponding table has a hidden property authTable as "Yes", then when the user views the table information, they can only view their own
        try:
            __authTables__=News.__authTables__
        except:
            __authTables__=None

        if __authTables__!=None and  __authTables__!={} and __isAdmin__ == "Yes":
            for authColumn,authTable in __authTables__.items():
                if authTable==tablename:
                    params = request.session.get("params")
                    req_dict[authColumn]=params.get(authColumn)
                    username=params.get(authColumn)
                    break
        if tablename == 'yonghu':
            from .models import yonghu
            req_dict['zhanghao'] = request.session.get("params").get(yonghu.__loginUserColumn__)
            if 'userid' in req_dict.keys():
                del req_dict["userid"]
        q = Q()

        try:
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize']  = News().page(req_dict, request, q)
        except Exception as e:
            print(f"Error in news_page: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_autoSort(request):
    '''
    ．Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort query by clicktime)
Used in main information lists (such as product lists, news lists), just display the 5 most recently clicked or newly added records
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        if "clicknum"  in (News()).getallcolumn():
            req_dict['sort']='clicknum'
        elif "browseduration"  in (News()).getallcolumn():
            req_dict['sort']='browseduration'
        else:
            req_dict['sort']='clicktime'
        req_dict['order']='desc'
        try:
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize']  = News().page(req_dict)
        except Exception as e:
            print(f"Error in news_autoSort: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"

        return JsonResponse(msg, encoder=CustomJsonEncoder)

# Category list
def news_lists(request):
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":[]}
        try:
            msg['data'],_,_,_,_  = News().page({})
        except Exception as e:
            print(f"Error in news_lists: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_query(request):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        try:
            query_result = News.objects.filter(**request.session.get("req_dict")).values()
            msg['data'] = query_result[0]
        except Exception as e:

            msg['code'] = crud_error_code
            msg['msg'] = f"Error occurred: {e}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_list(request):
    '''
    Frontend pagination
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code,  "data":{"currPage":1,"totalPage":1,"total":1,"pageSize":10,"list":[]}}
        req_dict = request.session.get("req_dict")
        #Get all column names
        columns=  (News()).getallcolumn()
        if "vipread" in req_dict and "vipread" not in columns:
          del req_dict["vipread"]
        #Table attribute [foreEndList] frontend list: similar to the backend default list page, just placed on the frontend, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
        try:
            __foreEndList__=News.__foreEndList__
        except:
            __foreEndList__=None
        try:
            __foreEndListAuth__=News.__foreEndListAuth__
        except:
            __foreEndListAuth__=None

        #authSeparate
        try:
            __authSeparate__=News.__authSeparate__
        except:
            __authSeparate__=None

        if __foreEndListAuth__ =="Yes" and __authSeparate__=="Yes":
            tablename=request.session.get("tablename")
            if tablename!="users" and request.session.get("params") is not None:
                req_dict['userid']=request.session.get("params").get("id")

        tablename = request.session.get("tablename")
        if tablename == "users" and req_dict.get("userid") != None:#Check if userid column exists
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
                #Non-admin permission table, check if current table has userid field
                if "userid" in columns:
                    try:
                        pass
                    except:
                        pass
        #When column property authTable has a value (a user table) [the column name must be consistent with the login field name of the user table], then the corresponding table has a hidden property authTable as "Yes", then when the user views the table information, they can only view their own
        try:
            __authTables__=News.__authTables__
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
        
        if News.__tablename__[:7]=="discuss":
            try:
                del req_dict['userid']
            except:
                pass


        q = Q()
        try:
            news_instance = News()
            msg['data']['list'], msg['data']['currPage'], msg['data']['totalPage'], msg['data']['total'], \
            msg['data']['pageSize']  = news_instance.page(req_dict, request, q)
        except Exception as e:
            print(f"Error in news_list: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_save(request):
    '''
    Backend add
    '''
    request.funname = __name__+"."+news_save.__name__
    request.operation = "Add news"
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

        #Get all column names
        columns=  (News()).getallcolumn()
        if tablename!='users' and req_dict.get("userid")!=None and 'userid' in columns  and __isAdmin__!='Yes':
            params=request.session.get("params")
            req_dict['userid']=params.get('id')


        if 'addtime' in req_dict.keys():
            del req_dict['addtime']

        try:
            idOrErr= News.createbyreq(req_dict)
        except Exception as e:
            print(f"Error in news_save: {e}")
            msg['code'] = 500
            msg['msg'] = f"Error: {str(e)}"
        if idOrErr is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = idOrErr
        else:
            msg['data'] = idOrErr

        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_add(request):
    '''
    Frontend add
    '''
    request.funname = __name__+"."+news_add.__name__
    request.operation = "Add news"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        tablename=request.session.get("tablename")

        #Get all column names
        columns=  (News()).getallcolumn()
        try:
            __authSeparate__=News.__authSeparate__
        except:
            __authSeparate__=None

        if __authSeparate__=="Yes":
            tablename=request.session.get("tablename")
            if tablename!="users" and 'userid' in columns:
                try:
                    req_dict['userid']=request.session.get("params").get("id")
                except:
                    pass

        try:
            __foreEndListAuth__=News.__foreEndListAuth__
        except:
            __foreEndListAuth__=None

        if __foreEndListAuth__ and __foreEndListAuth__!="No":
            tablename=request.session.get("tablename")
            if tablename!="users":
                req_dict['userid']=request.session.get("params").get("id")


        if 'addtime' in req_dict.keys():
            del req_dict['addtime']
        news_instance = News()
        error= news_instance.createbyreq(req_dict)
        if error is Exception:
            msg['code'] = crud_error_code
            msg['msg'] = error
        else:
            msg['data'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_thumbsup(request,id_):
    '''
     Like: table property thumbsUp[Yes/No], brush table add thumbsupnum likes and crazilynum dislikes fields,
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        id_=int(id_)
        type_=int(req_dict.get("type",0))
        news_instance = News()
        rets=news_instance.getbyid(id_)

        update_dict={
        "id":id_,
        }
        if type_==1:#Like
            update_dict["thumbsupnum"]=int(rets[0].get('thumbsupnum'))+1
        elif type_==2:#Dislike
            update_dict["crazilynum"]=int(rets[0].get('crazilynum'))+1
        error = news_instance.updatebyparams(update_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg, encoder=CustomJsonEncoder)


def news_info(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        news_instance = News()
        data = news_instance.getbyid(int(id_))
        if len(data)>0:
            msg['data']=data[0]
            if msg['data'].__contains__("reversetime"):
                if isinstance(msg['data']['reversetime'], datetime.datetime):
                    msg['data']['reversetime'] = msg['data']['reversetime'].strftime("%Y-%m-%d %H:%M:%S")
                else:
                    if msg['data']['reversetime'] != None:
                        reversetime = datetime.datetime.strptime(msg['data']['reversetime'], '%Y-%m-%d %H:%M:%S')
                        msg['data']['reversetime'] = reversetime.strftime("%Y-%m-%d %H:%M:%S")

        #Browse click count
        try:
            __browseClick__= News.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__=="Yes"  and  "clicknum"  in (News()).getallcolumn():
            try:
                clicknum=int(data[0].get("clicknum",0))+1
            except:
                clicknum=0+1
            click_dict={"id":int(id_),"clicknum":clicknum,"clicktime":datetime.datetime.now()}
            ret=news_instance.updatebyparams(click_dict)
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_detail(request,id_):
    '''
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}

        news_instance = News()
        data = news_instance.getbyid(int(id_))
        if len(data)>0:
            msg['data']=data[0]
            if msg['data'].__contains__("reversetime"):
                if isinstance(msg['data']['reversetime'], datetime.datetime):
                    msg['data']['reversetime'] = msg['data']['reversetime'].strftime("%Y-%m-%d %H:%M:%S")
                else:
                    if msg['data']['reversetime'] != None:
                        reversetime = datetime.datetime.strptime(msg['data']['reversetime'], '%Y-%m-%d %H:%M:%S')
                        msg['data']['reversetime'] = reversetime.strftime("%Y-%m-%d %H:%M:%S")

        #Browse click count
        try:
            __browseClick__= News.__browseClick__
        except:
            __browseClick__=None

        if __browseClick__=="Yes"   and  "clicknum"  in (News()).getallcolumn():
            try:
                clicknum=int(data[0].get("clicknum",0))+1
            except:
                clicknum=0+1
            click_dict={"id":int(id_),"clicknum":clicknum,"clicktime":datetime.datetime.now()}

            ret=news_instance.updatebyparams(click_dict)
            if ret!=None:
                msg['code'] = crud_error_code
                msg['msg'] = ret
        return JsonResponse(msg, encoder=CustomJsonEncoder)

def news_update(request):
    '''
    '''
    request.funname = __name__+"."+news_update.__name__
    request.operation = "Update news"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")
        if 'clicktime' in req_dict.keys() and req_dict['clicktime']=="None":
            del req_dict['clicktime']
        if req_dict.get("mima") and "mima" not in (News()).getallcolumn() :
            del req_dict["mima"]
        if req_dict.get("password") and "password" not in (News()).getallcolumn() :
            del req_dict["password"]
        try:
            del req_dict["clicknum"]
        except:
            pass


        news_instance = News()
        error = news_instance.updatebyparams(req_dict)
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error

        return JsonResponse(msg)


def news_delete(request):
    '''
    Batch delete
    '''
    request.funname = __name__+"."+news_delete.__name__
    request.operation = "Delete news"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        news_instance = News()
        error=news_instance.deletes(req_dict.get("ids"))
        if error!=None:
            msg['code'] = crud_error_code
            msg['msg'] = error
        return JsonResponse(msg)


def news_vote(request,id_):
    '''
    Browse click count (table attribute [browseClick:Yes/No], click field (clicknum), backend automatically +1 when calling info/detail interface), voting function (table attribute [vote:Yes/No], voting field (votenum), call vote interface backend votenum+1)
Count clicks on products or news; provide news voting function
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code}


        news_instance = News()
        data= news_instance.getbyid(int(id_))
        for i in data:
            votenum=i.get('votenum')
            if votenum!=None:
                params={"id":int(id_),"votenum":votenum+1}
                error=news_instance.updatebyparams(params)
                if error!=None:
                    msg['code'] = crud_error_code
                    msg['msg'] = error
        return JsonResponse(msg)

def news_importExcel(request):
    request.funname = __name__+"."+news_importExcel.__name__
    request.operation = "Import news"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": "Success", "data": {}}

        excel_file = request.FILES.get("file", "")
        file_type = excel_file.name.split('.')[1]
        
        if file_type in ['xlsx', 'xls']:
            data = xlrd.open_workbook(filename=None, file_contents=excel_file.read())
            table = data.sheets()[0]
            rows = table.nrows
            
            try:
                for row in range(1, rows):
                    row_values = table.row_values(row)
                    req_dict = {}
                    news_instance = News()
                    news_instance.createbyreq(req_dict)
                    
            except:
                pass
                
        else:
            msg = {
                "msg": "File type error",
                "code": 500
            }
                
        return JsonResponse(msg)

def news_autoSort2(request):
    return JsonResponse({"code": 0, "msg": '',  "data":{}})


def news_shBatch(request):
    '''
    Batch review
    '''
    request.funname = __name__+"."+news_shBatch.__name__
    request.operation = "Review news"
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        req_dict = request.session.get("req_dict")

        news_instance = News()
        for id in req_dict.get("ids"):
            data = news_instance.getbyid(int(id))
            if len(data)>0:
                data=data[0]
                data['sfsh'] = req_dict.get("sfsh")
                data['shhf'] = req_dict.get("shhf")
                news_instance.updatebyparams(data)

        return JsonResponse(msg)

def news_security(request):
    '''
    Security check
    '''
    if request.method in ["POST", "GET"]:
        msg = {"code": normal_code, "msg": mes.normal_code, "data": {}}
        return JsonResponse(msg)
