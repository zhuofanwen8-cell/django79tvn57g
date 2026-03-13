# coding:utf-8

import copy, re, time
import logging as log
import datetime
from django.db import models
from django.forms.models import model_to_dict
from django.core.paginator import Paginator
from django.db.models import ProtectedError
from django.db.models import Sum, Max, Min, Avg,Count
from django.db.models import Q

# Base model class
class BaseModel(models.Model):
    class Meta:
        abstract = True


    def __Retrieve(self, model):

        datas = model.objects.all()

        return self.to_list(datas, model)

    def retrieve(self, model):
        datas=self.__Retrieve(model)
        for i in datas:
            addtime=i.get("addtime")
            if addtime:
                addtime=str(addtime)[:19].replace("T"," ")
                i["addtime"]=addtime
        return datas

    @classmethod
    def __Page(cls, model, params, request, q):
        '''
        Table brushing dedicated
        http://ip:port/Django79tvn57g/${tableName}/page
        page: Current page
        pagesize: Number of records per page
        sort: Sort field, hardcoded here, if table brushing fails, it will crash immediately
        order: Ascending (default asc) or descending (desc)
        :param req_dict:
        :return:
        '''
        start_time = end_time  = None
        between_str=''
        paramss=copy.deepcopy(params)
        per = ""
        for k,v in paramss.items():
            if k[-5:]=='start':
                per = copy.deepcopy(k[:-5])
                start_time=copy.deepcopy(v)
                between_str = '.filter({}__range= [start_time, end_time])'.format(copy.deepcopy(k[:-5]))
                del params[k]
            if  k[-3:]=='end':
                per = copy.deepcopy(k[:-3])
                end_time=copy.deepcopy(v)
                del params[k]

        if start_time == None and end_time is not None:
            between_str = '.filter(Q({}__lte=end_time))'.format(per)
        if end_time == None and start_time is not None:
            between_str = '.filter(Q({}__gte=start_time))'.format(per)

        sort = copy.deepcopy(params.get('sort'))
        if sort is None:
            sort='id'
        order = copy.deepcopy(params.get('order'))
        page = copy.deepcopy(params.get('page')) if params.get('page') != None else 1
        limit = copy.deepcopy(params.get('limit')) if params.get('limit') != None else 99999
        try:
            del params['sort']
        except:
            pass

        try:
            del params['order']
        except:
            pass

        try:
            del params['page']
        except:
            pass

        try:
            del params['limit']
        except:
            pass

        try:
            __sort__ = model.__sort__
        except:
            __sort__ = None
        # Manually implement fuzzy search orz
        fuzzy_key, fuzzy_val,contain_str = None, None,'' 
        print(params)
        condition = {}
        for k, v in params.items():
            if "%" in str(v):
                fuzzy_key = copy.deepcopy(k)
                fuzzy_val = copy.deepcopy(v)
                fuzzy_val = fuzzy_val.replace("%", "")
                if fuzzy_key != None:
                    # del params[fuzzy_key]
                    contain_str +='.filter({}__icontains="{}")'.format(fuzzy_key,fuzzy_val)
            else:
                if copy.deepcopy(v) is not None and copy.deepcopy(v)!="":
                    print("key:", copy.deepcopy(k))
                    print("value:", copy.deepcopy(v))
                    condition[copy.deepcopy(k)] = copy.deepcopy(v)
        order_by_str=''  
        if sort != None or __sort__ != None:
            if sort == None:
                sort = __sort__
            order_sort_list = [None] * len(sort.split(","))
            for index, value in enumerate(sort.split(",")):
                if order != None and order.split(",")[index] == 'desc':
                    order_sort_list[index] = "'-{}' ".format(value)
                else:
                    order_sort_list[index] = "'{}' ".format(value)
            order_sort_str = ",".join(order_sort_list)
            order_by_str = '.order_by({})'.format(order_sort_str)

        datas = eval(
            '''model.objects.filter(**condition).filter(q){}{}{}.all()'''.format(contain_str, between_str, order_by_str))
        p = Paginator(datas, int(limit))
        try:
            p2 = p.page(int(page))
            datas = p2.object_list
        except:
            datas=[]
        pages = p.num_pages
        
        try:
            newData = cls.to_list(datas, model)
        except Exception as e:
            print(Exception, ":", e)
            newData = []

        total = p.count


        # __authTables__
        if params.get("tablename") == 'users':
            return newData, page, pages, total, limit
        newDataa = []
        if hasattr(model, "__authTables__") and model.__authTables__ != {} and request != {} and request.session.get("tablename") != 'users':
            par_keys = params.keys()
            authtables_keys = model.__authTables__.keys()
            list1 = list(set(par_keys).intersection(set(authtables_keys)))
            if len(list1) > 0 and False:
                for i in newData:
                    if i.get(list1[0]) == params.get(list1[0]):
                        newDataa.append(i)
            else:
                newDataa = newData
        else:
            newDataa = newData

        filed_list=[]
        for field in model._meta.fields:
            if  'DateTimeField' in type(field).__name__ :
                filed_list.append(field.name)

        for index,i in enumerate(newData):
            for k,v in i.items():
                if  k in filed_list :
                    newData[index][k]=str(v)[:19]

        return newDataa, page, pages, total, limit

    @classmethod
    def page(cls, params, request={}, q=Q()):
        return cls.__Page(cls, params, request, q)
    
    def page(self, params, request={}, q=Q()):
        return self.__Page(self.__class__, params, request, q)

    @classmethod
    def __GetByColumn(cls, model, columnName, new_params):
        # data1= model.query.options(load_only(column)).all()
        datas = model.objects.values(columnName).filter(**new_params).all()
        data_set = set()
        for i in datas:
            data_set.add(i.get(columnName))
        return list(data_set)

    @classmethod
    def getbyColumn(cls, columnName, new_params):
        '''
        Get the content list of a field in a table, deduplicated
        :param column:
        :return:
        '''
        return cls.__GetByColumn(cls, columnName, new_params)
    
    def getbyColumn(self, columnName, new_params):
        '''
        Get the content list of a field in a table, deduplicated
        :param column:
        :return:
        '''
        return self.__GetByColumn(self.__class__, columnName, new_params)


    def __CreateByReq(self, model, params):
        '''
        Common method to create corresponding model records based on request parameters
        :param model:
        :param params:
        :return:
        '''
        if model.__tablename__ != 'users':
            params['id'] = int(float(time.time()) * 1000)

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "bigintegerfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list:
                try:
                    params[k] = int(v)
                except:
                    params[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "integerfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list :
                try:
                    params[k] = int(v)
                except:
                    params[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "floatfield":
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list :
                try:
                    params[k] = float(v)
                except:
                    params[k] = 0.0

        column_list = []
        for col in model._meta.fields:
            if 'char' in str(col.get_internal_type()).lower():
                column_list.append(col.name)
        for k, v in params.items():
            if k in column_list and v == '':
                params[k] = ""

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "datetimefield" or str(col.get_internal_type()).lower() == "datefield":
                column_list.append(col.name)
        params_=copy.deepcopy(params)
        for k, v in params_.items():
            if k in column_list and v == '':
                del params[k]

        userid = False
        for col in model._meta.fields:
            if str(col.name) == 'userid':
                if col.null == False:
                    userid = True

        if userid == True:
            if params.get("userid") == "" or params.get("userid") == None:
                # Using a default value for userid since we can't get it from request
                params['userid'] = 1

        for col in model._meta.fields:
            if str(col.name) not in params.keys():
                if col.null == False:
                    if "VarChar" in str(col.get_internal_type()) or "Char" in str(col.get_internal_type()):
                        params[str(col.name)] = ""

        column_list = []
        for col in model._meta.fields:
            column_list.append(col.name)
        paramss={}
        for k, v in params.items():
            if k in column_list:
                paramss[k] = v
        paramss["addtime"] = datetime.datetime.now()
        m = model(**paramss)
        try:
            ret = m.save()
            return m.id
        except Exception as e:
            return "{}:{}".format(Exception, e)

    def createbyreq(self, params):
        '''
        Create corresponding model records based on request parameters
        :param params:
        :return:
        '''
        return self.__CreateByReq(self.__class__, params)

    def __GetById(self, model, id):
        '''
        Common method to get data by id
        :param id:
        :return:
        '''
        data = model.objects.filter(id=id).all()

        return self.to_list(data, model)

    def getbyid(self, id):
        '''
        Get data by id
        :param id:
        :return:
        '''
        return self.__GetById(self.__class__, id)

    @classmethod
    def __GetByParams(cls, model, params):

        try:
            __loginUser__ = model.__loginUser__
        except:
            __loginUser__ = None

        # Handle login field mapping
        if __loginUser__ != None:
            # If the frontend passes username, but the model's login field is not username, then map it
            if params.get('username') and __loginUser__ != 'username':
                params[__loginUser__] = copy.deepcopy(params.get('username'))
                # Keep the username parameter in case other places need it
            # Ensure the login field is in the parameters
            if __loginUser__ not in params and params.get('username'):
                params[__loginUser__] = copy.deepcopy(params.get('username'))
        # Handle password field
        if params.get('password'):
            # Check if the model has a password field
            model_instance = model()
            model_columns = model_instance.getallcolumn()
            if 'password' in model_columns:
                # Password field exists, use directly
                pass
            # Check if the model has a mima field
            elif 'mima' in model_columns:
                # Map to mima field
                params['mima'] = copy.deepcopy(params.get('password'))

        # Frontend passed useless parameters and wrong parameter names, modified here
        paramss = {}
        model_instance = model()
        columnList = model_instance.getallcolumn()
        for k, v in params.items():
            if k in columnList:
                paramss[k] = v

        datas_ = model.objects.filter(**paramss).all()

        return cls.to_list(datas_, model)

    @classmethod
    def getbyparams(cls, params):
        return cls.__GetByParams(cls, params)
    
    def getbyparams(self, params):
        return self.__GetByParams(self.__class__, params)

    def __GetBetweenParams(self, model, columnName, params):
        '''

        :param model:
        :param params:
        :return:
        '''
        print("__GetBetweenParams params=============>",params)
        remindstart = copy.deepcopy(params.get("remindstart"))
        remindend = copy.deepcopy(params.get("remindend"))
        try:
            del params["remindstart"]
            del params["remindend"]
            del params["type"]
        except:
            pass
        # todo check if where is valid
        if remindstart>remindend:
            datas = eval(
                "model.objects.filter(**params).filter(Q({}__lte=remindend) | Q({}__gte=remindstart)).all()".format(
                    columnName, columnName))
        else:
            datas = eval(
                "model.objects.filter(**params).filter({}__range= [remindstart, remindend]).all()".format(columnName))
        print("datas===========>",datas)
        try:
            data = [i if i.items else model_to_dict(i) for i in datas]
        except:
            try:
                data = [model_to_dict(i) for i in datas]
            except:
                data = datas

        return data

    def getbetweenparams(self, model, columnName, params):
        '''
        Regional query
        :param model:
        :param params:
        :return:
        '''

        return self.__GetBetweenParams(model, columnName, params)

    def __GetComputedByColumn(self, model, columnName):
        return model.objects.aggregate(
            sum=Sum(columnName),
            max=Max(columnName),
            min=Min(columnName),
            avg=Avg(columnName),
        )

    def getcomputedbycolumn(self, model, columnName):
        '''
        Sum, max, min, average value
        :param model:
        :param columnName:
        :return:
        '''
        return self.__GetComputedByColumn(model, columnName)

    def __GroupByColumnName(self, model, columnName, where):
        '''
        Django specifies which columns to get: values
        Count the number of occurrences of each string in values
        :param model:
        :param columnName:
        :return:
        '''
        datas = model.objects.filter(**where).values(columnName).annotate(total=Count(columnName))

        try:
            data = [model_to_dict(i) for i in datas]
        except:
            data = datas
        data = [{columnName: x.get(columnName), "total": int(x.get("total"))} for x in data]
        return data

    def groupbycolumnname(self, model, columnName, where):
        '''
        Category statistics
        :param model:
        :param params:
        :return:
        '''
        return self.__GroupByColumnName(model, columnName, where)

    def __GetValueByxyColumnName(self, model, xColumnName, yColumnName, where):
        '''
        Value-based statistics interface
        SELECT ${xColumnName}, ${yColumnName} total FROM ${tableName} order by ${yColumnName} desc limit 10
        :param model:
        :param xColumnName:
        :param yColumnName:
        :return:
        '''
        datas = model.objects.filter(**where).values(xColumnName).\
            annotate(total=Sum(yColumnName))
        try:
            data = list(datas)
        except Exception as e:
            print(Exception,":",e)
            data = datas

        return data

    def getvaluebyxycolumnname(self, model, xColumnName, yColumnName, where):
        '''

        :param model:
        :param xColumnName:
        :param yColumnName:
        :return:
        '''
        return self.__GetValueByxyColumnName(model, xColumnName, yColumnName, where)

    def __UpdateByParams(self, model, params):
        '''
        Common method to update corresponding id records based on interface parameters
        :param model:
        :param params:
        :return:
        '''
        # Check if id is present in params
        if 'id' not in params:
            return "Missing id parameter"
        
        id_ = copy.deepcopy(params['id'])
        del params['id']

        # Remove extra parameters
        column_list = self.getallcolumn(model)  # Get all field names

        newParams = {}
        for k, v in params.items():
            if k in column_list:
                ret1 = re.findall("\d{4}-\d{2}-\d{2}", str(v))
                ret2 = re.findall("\d{2}:\d{2}:\d{2}", str(v))
                if len(ret1) > 0 and  len(ret2) > 0:
                    newParams[k] ="{} {}".format( ret1[0],ret2[0])
                else:
                    newParams[k] = v

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "bigintegerfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = int(v)
                except:
                    newParams[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "integerfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list :
                try:
                    newParams[k] = int(v)
                except:
                    newParams[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "floatfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list :
                try:
                    newParams[k] = float(v)
                except:
                    newParams[k] = 0.0

        column_list = []
        for col in model._meta.fields:
            if 'char' in str(col.get_internal_type()).lower():
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list and v == '':
                newParams[k] = ""

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "datetimefield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list and v == '':
                newParams[k] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(time.time()))

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "datefield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list and v == '':
                newParams[k] = time.strftime("%Y-%m-%d", time.localtime(time.time()))

        column_list = []
        for col in model._meta.fields:
            column_list.append(col.name)
        paramss = {}
        for k, v in newParams.items():
            if k in column_list:
                paramss[k] = v
        try:
            model.objects.filter(id=int(id_)).update(
                **paramss
            )
            return None
        except Exception as e:
            print(Exception, ":", e)
            return e

    def updatebyparams(self, params):
        '''
        Update corresponding id records based on interface parameters
        :param params:
        :return:
        '''
        return self.__UpdateByParams(self.__class__, params)

    def __Deletes(self, model,ids:list):
        '''
        Delete records: First query, then delete the query results (common method)
        :param user:
        :return:
        '''
        try:
            model.objects.filter(id__in =ids).delete()
            return None
        except Exception as e:
            print(Exception, ":", e)
            return e


    def deletes(self, ids:list):
        '''
        Delete records: First query, then delete the query results
        :param user:
        :return:
        '''
        return self.__Deletes(self.__class__, ids)

    def __DeleteByParams(self, model, newParams: dict):
        '''
        Internal method for batch deletion
        :param model:
        :param params:
        :return:
        '''

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "integerfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = int(v)
                except:
                    newParams[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "bigintegerfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = int(v)
                except:
                    newParams[k] = 0

        column_list = []
        for col in model._meta.fields:
            if str(col.get_internal_type()).lower() == "floatfield":
                column_list.append(col.name)
        for k, v in newParams.items():
            if k in column_list:
                try:
                    newParams[k] = float(v)
                except:
                    newParams[k] = 0.0
        try:
            ret = model.objects.filter(**newParams).delete()
            log.info("delete===============>{}".format(ret))
            return None
        except ProtectedError:
            return str(ProtectedError)

    def deletebyparams(self, model, ids: list):
        '''
        Batch delete one or more id records based on array parameters
        :param model:
        :param params:
        :return:
        '''

        return self.__DeleteByParams(model, ids)

    @classmethod
    def to_list(cls, datas, model):
        dataList = []
        try:
            dataList = [model_to_dict(i) for i in datas]
        except Exception as e:
            print(Exception, ":", e)

        column_list= []
        try:
            for col in model._meta.fields:
                if str(col.get_internal_type()).lower() == "datetimefield":
                    column_list.append(col.name)

            for k, v in enumerate(dataList):
                for key, val in v.items():
                    if key in column_list and val:
                        dataList[k][key] = val.strftime('%Y-%m-%d %H:%M:%S')

        except:
            pass
        return dataList

    @classmethod
    def getallcolumn(cls, *args):
        """
        Get all fields of the current model
        :returns dict:
        """
        # 处理类方法调用，支持传入model参数
        if args and hasattr(args[0], '_meta'):
            model = args[0]
        else:
            model = cls
        
        column_list = []
        for col in model._meta.fields:
            column_list.append(col.name)
        return column_list
    
    def getallcolumn(self, *args):
        """
        Get all fields of the current model
        :returns dict:
        """
        column_list = []
        for col in self._meta.fields:
            column_list.append(col.name)
        return column_list
