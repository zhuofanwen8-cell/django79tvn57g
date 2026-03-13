# coding:utf-8

import os
from django.urls import path
from main import users_v, config_v, schema_v
# from dj2.settings import dbName as schemaName
# URL rule list
urlpatterns = [
    path(r'users/register', users_v.users_register),
    path(r'users/login', users_v.users_login),
    path(r'users/logout', users_v.users_logout),
    path(r'users/session', users_v.users_session),
    path(r'users/page', users_v.users_page),
    path(r'users/save', users_v.users_save),
    path(r'users/info/<id_>', users_v.users_info),
    path(r'users/update', users_v.users_update),
    path(r'users/delete', users_v.users_delete),

    path(r'config/page', config_v.config_page),
    path(r'config/list', config_v.config_list),
    path(r'config/save', config_v.config_save),
    path(r'config/add', config_v.config_add),
    path(r'config/info/<id_>', config_v.config_info),
    path(r'config/detail/<id_>', config_v.config_detail),
    path(r'config/update', config_v.config_update),
    path(r'config/delete', config_v.config_delete),

]
# Main app path
mainDir = os.path.join(os.getcwd(), "main")

# Filtered files list
excludeList = [
    "schema_v.py",

    "users_v.py",
    "config_v.py",
]

# Loop through py files in current directory

view_tuple = set()
for i in os.listdir(mainDir):
    if i not in excludeList and i[-5:] == "_v.py":
        viewName = i[:-3]  # Remove .py suffix
        view_tuple.add("from main import {}".format(viewName))

# Combine into import string
import_str = '\n'.join(view_tuple)
# print(import_str)
exec(import_str)

for i in os.listdir(mainDir):
    if i not in excludeList and i[-5:] == "_v.py":
        tableName = i[:-5]
        tableName = tableName.replace(" ", "").strip()
        viewName = i[:-3]  # Remove .py suffix
        print("tableName============>", tableName, len(tableName))

        urlpatterns.extend(
            [
                path(r'{}/register'.format(tableName.lower()),
                     eval("{}.{}_register".format(viewName, tableName.lower()))),
                path(r'{}/login'.format(tableName.lower()),
                     eval("{}.{}_login".format(viewName, tableName.lower()))),
                path(r'{}/logout'.format(tableName.lower()),
                     eval("{}.{}_logout".format(viewName, tableName.lower()))),
                path(r'{}/resetPass'.format(tableName.lower()),
                     eval("{}.{}_resetPass".format(viewName, tableName.lower()))),
                path(r'{}/session'.format(tableName.lower()),
                     eval("{}.{}_session".format(viewName, tableName.lower()))),
                path(r'{}/default'.format(tableName.lower()),
                     eval("{}.{}_default".format(viewName, tableName.lower()))),
                path(r'{}/page'.format(tableName.lower()),
                     eval("{}.{}_page".format(viewName, tableName.lower()))),
                path(r'{}/autoSort'.format(tableName.lower()),
                     eval("{}.{}_autoSort".format(viewName, tableName.lower()))),

                path(r'{}/save'.format(tableName.lower()),
                     eval("{}.{}_save".format(viewName, tableName.lower()))),
                path(r'{}/add'.format(tableName.lower()),
                     eval("{}.{}_add".format(viewName, tableName.lower()))),
                path(r'{}/thumbsup/<id_>'.format(tableName.lower()),
                     eval("{}.{}_thumbsup".format(viewName, tableName.lower()))),
                path(r'{}/info/<id_>'.format(tableName.lower()),
                     eval("{}.{}_info".format(viewName, tableName.lower()))),
                path(r'{}/detail/<id_>'.format(tableName.lower()),
                     eval("{}.{}_detail".format(viewName, tableName.lower()))),
                path(r'{}/update'.format(tableName.lower()),
                     eval("{}.{}_update".format(viewName, tableName.lower()))),
                path(r'{}/delete'.format(tableName.lower()),
                     eval("{}.{}_delete".format(viewName, tableName.lower()))),
                path(r'{}/vote/<id_>'.format(tableName.lower()),
                     eval("{}.{}_vote".format(viewName, tableName.lower()))),
                path(r'{}/importExcel'.format(tableName.lower()),
                     eval("{}.{}_importExcel".format(viewName, tableName.lower()))),
                path(r'{}/autoSort2'.format(tableName.lower()),
                     eval("{}.{}_autoSort2".format(viewName, tableName.lower()))),

            ]
        )
        # Sandbox interface
        if tableName.lower() == "baoxiushenqing":
            urlpatterns.extend(
                [
                    path(r'{}/shBatch'.format(tableName.lower()),
                         eval("{}.{}_shBatch".format(viewName, tableName.lower()))),
                ]
            )
        if tableName.lower()=="jieshouweixiu":
            urlpatterns.extend(
                  [
                  path(r'{}/value/<xColumnName>/<yColumnName>/<timeStatType>'.format(tableName.lower()),
                       eval("{}.{}_value".format(viewName, tableName.lower()))),
                  path(r'{}/value/<xColumnName>/<yColumnName>'.format(tableName.lower()),
                       eval("{}.{}_o_value".format(viewName, tableName.lower()))),
                  path(r'{}/group/<columnName>'.format(tableName.lower()),
                       eval("{}.{}_group".format(viewName, tableName.lower()))),
                  path(r'{}/valueMul/<xColumnName>/<timeStatType>'.format(tableName.lower()),
                       eval("{}.{}_valueMul".format(viewName, tableName.lower()))),
                  path(r'{}/valueMul/<xColumnName>'.format(tableName.lower()),
                       eval("{}.{}_o_valueMul".format(viewName, tableName.lower()))),
                  ]
            )
        if tableName.lower() == "jieshouweixiu":
            urlpatterns.extend(
                [
                    path(r'{}/count'.format(tableName.lower()),
                         eval("{}.{}_count".format(viewName, tableName.lower()))),
                ]
            )
        if tableName.lower()=="weixiujieguo":
            urlpatterns.extend(
                  [
                  path(r'{}/value/<xColumnName>/<yColumnName>/<timeStatType>'.format(tableName.lower()),
                       eval("{}.{}_value".format(viewName, tableName.lower()))),
                  path(r'{}/value/<xColumnName>/<yColumnName>'.format(tableName.lower()),
                       eval("{}.{}_o_value".format(viewName, tableName.lower()))),
                  path(r'{}/group/<columnName>'.format(tableName.lower()),
                       eval("{}.{}_group".format(viewName, tableName.lower()))),
                  path(r'{}/valueMul/<xColumnName>/<timeStatType>'.format(tableName.lower()),
                       eval("{}.{}_valueMul".format(viewName, tableName.lower()))),
                  path(r'{}/valueMul/<xColumnName>'.format(tableName.lower()),
                       eval("{}.{}_o_valueMul".format(viewName, tableName.lower()))),
                  ]
            )
        if tableName.lower() == "weixiujieguo":
            urlpatterns.extend(
                [
                    path(r'{}/count'.format(tableName.lower()),
                         eval("{}.{}_count".format(viewName, tableName.lower()))),
                ]
            )
        if tableName.lower() == "syslog":
            urlpatterns.extend(
                [
                    path(r'{}/security'.format(tableName.lower()),
                         eval("{}.{}_security".format(viewName, tableName.lower()))),
                ]
            )
        if tableName.lower() == "newstype":
            urlpatterns.extend(
                [
                    path(r'{}/security'.format(tableName.lower()),
                         eval("{}.{}_security".format(viewName, tableName.lower()))),
                ]
            )
        if tableName.lower() == "news":
            urlpatterns.extend(
                [
                    path(r'{}/security'.format(tableName.lower()),
                         eval("{}.{}_security".format(viewName, tableName.lower()))),
                ]
            )
        if tableName.lower() == "storeup":
            urlpatterns.extend(
                [
                    path(r'{}/security'.format(tableName.lower()),
                         eval("{}.{}_security".format(viewName, tableName.lower()))),
                ]
            )
        # examrecord specific interface
        if tableName.lower() == "examrecord":
            urlpatterns.extend(
                [
                    path(r'{}/groupby'.format(tableName.lower()),
                         eval("{}.{}_groupby".format(viewName, tableName.lower()))),
                    path(r'{}/deleteRecords'.format(tableName.lower()),
                         eval("{}.{}_deleterecords".format(viewName, tableName.lower()))),
                    path(r'{}/options/num'.format(tableName.lower()),
                                 eval("{}.{}_options_num".format(viewName, tableName.lower()))),
                ]
            )

        # forum specific interface
        if tableName.lower() == "forum":
            urlpatterns.extend(
                [
                    path(r'{}/flist'.format(tableName.lower()),
                         eval("{}.{}_flist".format(viewName, tableName.lower()))),
                    path(r'{}/list/<id_>'.format(tableName.lower()),
                         eval("{}.{}_list_id".format(viewName, tableName.lower()))),
                    path(r'{}/query'.format(tableName.lower()),
                         eval("{}.{}_query".format(viewName, tableName.lower()))),
                    path(r'{}/list'.format(tableName.lower()),
                         eval("{}.{}_list".format(viewName, tableName.lower()))),
                    path(r'{}/lists'.format(tableName.lower()),
                         eval("{}.{}_lists".format(viewName, tableName.lower()))),
                ]
            )
        else:
            urlpatterns.extend(
                [
                    path(r'{}/list'.format(tableName.lower()),
                         eval("{}.{}_list".format(viewName, tableName.lower()))),
                    path(r'{}/query'.format(tableName.lower()),
                         eval("{}.{}_query".format(viewName, tableName.lower()))),
                    path(r'{}/lists'.format(tableName.lower()),
                         eval("{}.{}_lists".format(viewName, tableName.lower()))),
                ]
            )
urlpatterns.extend(
    [
        path(r'cal/<str:tableName>/<str:columnName>', schema_v.schemaName_cal),
        path(r'file/download', schema_v.schemaName_file_download),
        path(r'file/upload', schema_v.schemaName_file_upload),
        path(r'follow/<tableName>/<columnName>/<level>/<parent>', schema_v.schemaName_follow_level),
        path(r'follow/<tableName>/<columnName>', schema_v.schemaName_follow),
        path(r'location', schema_v.schemaName_location),
        path(r'matchFace', schema_v.schemaName_matchface),
        path(r'option/<tableName>/<columnName>', schema_v.schemaName_option),
        path(r'sh/<tableName>', schema_v.schemaName_sh),
        path(r'upload/<fileName>', schema_v.schemaName_upload),
        path(r'upload/<tableName>/<fileName>', schema_v.schemaName_upload_forecast),
        path(r'group/<tableName>/<columnName>', schema_v.schemaName_group_quyu),
        path(r'value/<tableName>/<xColumnName>/<yColumnName>', schema_v.schemaName_value_quyu),
        path(r'value/<tableName>/<xColumnName>/<yColumnName>/<timeStatType>', schema_v.schemaName_value_riqitj),
        path(r'spider/<tableName>', schema_v.schemaName_spider),
        path(r'encrypt/md5', schema_v.schemaName_encrypt),
    ]
)

# print(urlpatterns)
