#coding:utf-8
from django.db import models

from .model import BaseModel

from datetime import datetime



class User(BaseModel):
    __doc__ = u'''User'''
    __tablename__ = 'user'

    __loginUser__='account'


    __authTables__={}
    __authPeople__='Yes'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __loginUserColumn__='account'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='No'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    account=models.CharField ( max_length=255,null=False,unique=True, verbose_name='Account' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Name' )
    password=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Password' )
    gender=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Gender' )
    phone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Phone' )
    avatar=models.TextField   (  null=True, unique=False, verbose_name='Avatar' )
    '''
    account=VARCHAR
    name=VARCHAR
    password=VARCHAR
    gender=VARCHAR
    phone=VARCHAR
    avatar=Text
    '''
    class Meta:
        db_table = 'user'
        verbose_name = verbose_name_plural = 'User'
class RepairStaff(BaseModel):
    __doc__ = u'''RepairStaff'''
    __tablename__ = 'repair_staff'

    __loginUser__='repair_username'


    __authTables__={}
    __authPeople__='Yes'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __loginUserColumn__='repair_username'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='No'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    repair_username=models.CharField ( max_length=255,null=False,unique=True, verbose_name='Repair Account' )
    password=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Password' )
    repair_name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Repair Name' )
    gender=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Gender' )
    contact_method=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Contact Method' )
    avatar=models.TextField   (  null=True, unique=False, verbose_name='Avatar' )
    '''
    repair_username=VARCHAR
    password=VARCHAR
    repair_name=VARCHAR
    gender=VARCHAR
    contact_method=VARCHAR
    avatar=Text
    '''
    class Meta:
        db_table = 'repair_staff'
        verbose_name = verbose_name_plural = 'Repair Staff'
class Approver(BaseModel):
    __doc__ = u'''Approver'''
    __tablename__ = 'approver'

    __loginUser__='approver_username'


    __authTables__={}
    __authPeople__='Yes'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __loginUserColumn__='approver_username'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='No'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    approver_username=models.CharField ( max_length=255,null=False,unique=True, verbose_name='Approver Account' )
    password=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Password' )
    approver_name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Approver Name' )
    gender=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Gender' )
    contact_phone=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Contact Phone' )
    avatar=models.TextField   (  null=True, unique=False, verbose_name='Avatar' )
    '''
    approver_username=VARCHAR
    password=VARCHAR
    approver_name=VARCHAR
    gender=VARCHAR
    contact_phone=VARCHAR
    avatar=Text
    '''
    class Meta:
        db_table = 'approver'
        verbose_name = verbose_name_plural = 'Approver'
class RepairType(BaseModel):
    __doc__ = u'''RepairType'''
    __tablename__ = 'repair_type'



    __authTables__={}
    __authPeople__='No'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='No'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    repair_type=models.CharField ( max_length=255, null=True,unique=True, verbose_name='Repair Type' )
    '''
    repair_type=VARCHAR
    '''
    class Meta:
        db_table = 'repair_type'
        verbose_name = verbose_name_plural = 'Repair Type'
class RepairApplication(BaseModel):
    __doc__ = u'''RepairApplication'''
    __tablename__ = 'repair_application'



    __authTables__={'account':'user',}
    __authPeople__='No'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='Yes'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    repair_order_no=models.CharField ( max_length=255, null=True,unique=True, verbose_name='Repair Order No' )
    repair_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Name' )
    repair_type=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Type' )
    cover=models.TextField   (  null=True, unique=False, verbose_name='Cover' )
    repair_location=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Location' )
    urgency_level=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Urgency Level' )
    application_time=models.DateTimeField  (  null=True, unique=False, verbose_name='Application Time' )
    fault_description=models.TextField   (  null=True, unique=False, verbose_name='Fault Description' )
    account=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Account' )
    name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Name' )
    phone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Phone' )
    approval_status=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Approval Status' )
    is_approved=models.CharField ( max_length=255, null=True, unique=False,default='Pending Approval', verbose_name='Is Approved' )
    approval_reply=models.TextField   (  null=True, unique=False, verbose_name='Approval Reply' )
    '''
    repair_order_no=VARCHAR
    repair_name=VARCHAR
    repair_type=VARCHAR
    cover=Text
    repair_location=VARCHAR
    urgency_level=VARCHAR
    application_time=DateTime
    fault_description=Text
    account=VARCHAR
    name=VARCHAR
    phone=VARCHAR
    approval_status=VARCHAR
    is_approved=VARCHAR
    approval_reply=Text
    '''
    class Meta:
        db_table = 'repair_application'
        verbose_name = verbose_name_plural = 'Repair Application'
class RepairApproval(BaseModel):
    __doc__ = u'''RepairApproval'''
    __tablename__ = 'repair_approval'



    __authTables__={'account':'user','approver_account':'approver',}
    __authPeople__='No'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='No'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    repair_order_no=models.CharField ( max_length=255, null=True,unique=True, verbose_name='Repair Order No' )
    repair_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Name' )
    repair_type=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Type' )
    cover=models.TextField   (  null=True, unique=False, verbose_name='Cover' )
    repair_location=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Location' )
    urgency_level=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Urgency Level' )
    application_time=models.DateTimeField  (  null=True, unique=False, verbose_name='Application Time' )
    account=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Account' )
    name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Name' )
    phone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Phone' )
    reception_status=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Receive Status' )
    audit_time=models.DateTimeField  (  null=True, unique=False, verbose_name='Approval Time' )
    audit_result=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Approval Result' )
    audit_opinion=models.TextField   (  null=True, unique=False, verbose_name='Approval Opinion' )
    approver_username=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Approver Account' )
    approver_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Approver Name' )
    '''
    repair_order_no=VARCHAR
    repair_name=VARCHAR
    repair_type=VARCHAR
    cover=Text
    repair_location=VARCHAR
    urgency_level=VARCHAR
    application_time=DateTime
    account=VARCHAR
    name=VARCHAR
    phone=VARCHAR
    reception_status=VARCHAR
    audit_time=DateTime
    audit_result=VARCHAR
    audit_opinion=Text
    approver_username=VARCHAR
    approver_name=VARCHAR
    '''
    class Meta:
        db_table = 'repair_approval'
        verbose_name = verbose_name_plural = 'Repair Approval'
class RepairReception(BaseModel):
    __doc__ = u'''RepairReception'''
    __tablename__ = 'repair_reception'



    __authTables__={'account':'user','repair_account':'repair_staff',}
    __authPeople__='No'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='No'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    repair_order_no=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Order No' )
    repair_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Name' )
    repair_type=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Type' )
    cover=models.TextField   (  null=True, unique=False, verbose_name='Cover' )
    repair_location=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Location' )
    application_time=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Application Time' )
    account=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Account' )
    name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Name' )
    phone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Phone' )
    reception_time=models.DateTimeField  (  null=True, unique=False, verbose_name='Reception Time' )
    repair_status=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Status' )
    repair_account=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Account' )
    repair_person_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Person Name' )
    contact_method=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Contact Method' )
    '''
    repair_order_no=VARCHAR
    repair_name=VARCHAR
    repair_type=VARCHAR
    cover=Text
    repair_location=VARCHAR
    application_time=VARCHAR
    account=VARCHAR
    name=VARCHAR
    phone=VARCHAR
    reception_time=DateTime
    repair_status=VARCHAR
    repair_username=VARCHAR
    repair_person_name=VARCHAR
    contact_method=VARCHAR
    '''
    class Meta:
        db_table = 'repair_reception'
        verbose_name = verbose_name_plural = 'Repair Reception'
class RepairResult(BaseModel):
    __doc__ = u'''RepairResult'''
    __tablename__ = 'repair_result'



    __authTables__={'account':'user','repair_account':'repair_staff',}
    __authPeople__='No'#User table, the value corresponding to the table attribute loginUserColumn is the user name field, mima is the password field
    __sfsh__='No'#Table sfsh (whether to audit, "Yes" or "No") field and sfhf (audit reply) field, the background list (page) operation should have an extra "Audit" button, click "Audit" to pop up a page, including "Whether to audit" and "Audit reply", click OK to call the update interface, modify the sfsh and sfhf fields.
    __authSeparate__='No'#Background list permissions
    __thumbsUp__='No'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='No'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='No'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    __foreEndListAuth__='No'#Front desk list permission foreEndListAuth[Yes/No]; when foreEndListAuth=Yes, the brushed table adds user field userid, and the front desk list interface can only view its own records and the add interface backend assigns userid values
    __foreEndList__='No'#Table attribute [foreEndList] Front desk list: similar to the background default list page, just placed on the front desk, No: means no such page, Yes: means there is this page (no login required to view), Front login required: means there is this page and need to log in to view
    __isAdmin__='No'#Table attribute isAdmin="Yes", the user table brushed out is also an administrator, that is, page and list can view all people's exam records (also applied to other tables)
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    repair_order_no=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Order No' )
    repair_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Name' )
    repair_type=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Type' )
    cover=models.TextField   (  null=True, unique=False, verbose_name='Cover' )
    repair_location=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Location' )
    application_time=models.DateTimeField  (  null=True, unique=False, verbose_name='Application Time' )
    account=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Account' )
    name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Name' )
    phone=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Phone' )
    completion_time=models.DateTimeField  (  null=True, unique=False, verbose_name='Completion Time' )
    repair_duration=models.IntegerField  (  null=True, unique=False, verbose_name='Repair Duration' )
    repair_account=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Account' )
    repair_person_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Repair Person Name' )
    contact_method=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Contact Method' )
    repair_result=models.TextField   (  null=True, unique=False, verbose_name='Repair Result' )
    '''
    repair_order_no=VARCHAR
    repair_name=VARCHAR
    repair_type=VARCHAR
    cover=Text
    repair_location=VARCHAR
    application_time=DateTime
    account=VARCHAR
    name=VARCHAR
    phone=VARCHAR
    completion_time=DateTime
    repair_duration=Integer
    repair_username=VARCHAR
    repair_person_name=VARCHAR
    contact_method=VARCHAR
    repair_result=Text
    '''
    class Meta:
        db_table = 'repair_result'
        verbose_name = verbose_name_plural = 'Repair Result'
class Syslog(BaseModel):
    __doc__ = u'''Syslog'''
    __tablename__ = 'syslog'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    username=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Username' )
    operation=models.CharField ( max_length=255,null=False, unique=False, verbose_name='User Operation' )
    method=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Request Method' )
    params=models.TextField   (  null=True, unique=False, verbose_name='Request Parameters' )
    time=models.BigIntegerField  (  null=True, unique=False, verbose_name='Request Duration (ms)' )
    ip=models.CharField ( max_length=255, null=True, unique=False, verbose_name='IP Address' )
    '''
    username=VARCHAR
    operation=VARCHAR
    method=VARCHAR
    params=Text
    time=BigInteger
    ip=VARCHAR
    '''
    class Meta:
        db_table = 'syslog'
        verbose_name = verbose_name_plural = 'System Log'
class NewsCategory(BaseModel):
    __doc__ = u'''NewsCategory'''
    __tablename__ = 'news_category'



    __authTables__={}
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    category_name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Category Name' )
    '''
    category_name=VARCHAR
    '''
    class Meta:
        db_table = 'news_category'
        verbose_name = verbose_name_plural = 'News Category'
class News(BaseModel):
    __doc__ = u'''News'''
    __tablename__ = 'news'



    __authTables__={}
    __thumbsUp__='Yes'#Table attribute thumbsUp[Yes/No], add thumbsupnum likes and crazilynum dislikes fields
    __intelRecom__='Yes'#Intelligent recommendation function (table attribute: [intelRecom (Yes/No)], add clicktime [front-end does not display this field] field (updated when calling info/detail interface), sort and query by clicktime)
    __browseClick__='Yes'#Table attribute [browseClick: Yes/No], click field (clicknum), the backend automatically +1 when calling the info/detail interface), voting function (table attribute [vote: Yes/No], voting field (votenum), call vote interface backend votenum+1
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    title=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Title' )
    introduction=models.TextField   (  null=True, unique=False, verbose_name='Introduction' )
    category_name=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Category Name' )
    publisher=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Publisher' )
    headportrait=models.TextField   (  null=True, unique=False, verbose_name='Headportrait' )
    clicknum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='Click Count' )
    clicktime=models.DateTimeField  (auto_now=True,  null=True, unique=False, verbose_name='Recent Click Time' )
    thumbsupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='Likes' )
    crazilynum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='Dislikes' )
    storeupnum=models.IntegerField  (  null=True, unique=False,default='0', verbose_name='Collection Count' )
    picture=models.TextField   ( null=False, unique=False, verbose_name='Picture' )
    content=models.TextField   ( null=False, unique=False, verbose_name='Content' )
    '''
    title=VARCHAR
    introduction=Text
    category_name=VARCHAR
    publisher=VARCHAR
    headportrait=Text
    clicknum=Integer
    clicktime=DateTime
    thumbsupnum=Integer
    crazilynum=Integer
    storeupnum=Integer
    picture=Text
    content=Text
    '''
    class Meta:
        db_table = 'news'
        verbose_name = verbose_name_plural = 'News'
class Storeup(BaseModel):
    __doc__ = u'''Storeup'''
    __tablename__ = 'storeup'



    __authTables__={}
    __authSeparate__='Yes'#Background list permissions
    addtime = models.DateTimeField(auto_now_add=False, verbose_name=u'Creation Time')
    userid=models.BigIntegerField  ( null=False, unique=False, verbose_name='User ID' )
    refid=models.BigIntegerField  (  null=True, unique=False, verbose_name='Reference ID' )
    tablename=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Table Name' )
    name=models.CharField ( max_length=255,null=False, unique=False, verbose_name='Name' )
    picture=models.TextField   (  null=True, unique=False, verbose_name='Picture' )
    type=models.CharField ( max_length=255, null=True, unique=False,default='1', verbose_name='Type' )
    inteltype=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Recommendation Type' )
    remark=models.CharField ( max_length=255, null=True, unique=False, verbose_name='Remark' )
    '''
    userid=BigInteger
    refid=BigInteger
    tablename=VARCHAR
    name=VARCHAR
    picture=Text
    type=VARCHAR
    inteltype=VARCHAR
    remark=VARCHAR
    '''
    class Meta:
        db_table = 'storeup'
        verbose_name = verbose_name_plural = 'Collection Table'
