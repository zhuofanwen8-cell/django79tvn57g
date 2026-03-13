# Database Schema Internationalization Mapping

## Table Name Mapping

| Pinyin Table Name | English Table Name | Description |
|------------------|-------------------|-------------|
| baoxiushenqing | repair_application | Repair application form |
| jieshouweixiu | repair_reception | Repair reception record |
| newstype | news_category | News category |
| shenpiyuan | approver | Approver information |
| weixiujieguo | repair_result | Repair result record |
| weixiurenyuan | repair_staff | Repair staff information |
| yonghu | user | User information |

## Field Name Mapping

### repair_application (baoxiushenqing)
| Pinyin Field | English Field | Description |
|--------------|---------------|-------------|
| baoxiu_danhao | repair_order_no | Repair order number |
| baoxiu_mingcheng | repair_name | Repair name |
| baoxiu_leixing | repair_type | Repair type |
| fengmian | cover | Cover image |
| baoxiu_didian | repair_location | Repair location |
| jinji_chengdu | urgency_level | Urgency level |
| shenqing_shijian | application_time | Application time |
| zhanghao | account | Account |
| xingming | name | Name |
| shouji | phone | Phone |
| shenpi_zhuangtai | approval_status | Approval status |
| is_shenpi | is_approved | Is approved |
| shenpi_hui覆 | approval_reply | Approval reply |

### repair_reception (jieshouweixiu)
| Pinyin Field | English Field | Description |
|--------------|---------------|-------------|
| baoxiu_danhao | repair_order_no | Repair order number |
| baoxiu_mingcheng | repair_name | Repair name |
| baoxiu_leixing | repair_type | Repair type |
| fengmian | cover | Cover image |
| baoxiu_didian | repair_location | Repair location |
| shenqing_shijian | application_time | Application time |
| zhanghao | account | Account |
| xingming | name | Name |
| shouji | phone | Phone |
| jieshou_shijian | reception_time | Reception time |
| weixiu_zhuangtai | repair_status | Repair status |
| weixiu_zhanghao | repair_account | Repair account |
| weixiu_xingming | repair_person_name | Repair person name |
| lianxi_fangshi | contact_method | Contact method |

### news_category (newstype)
| Pinyin Field | English Field | Description |
|--------------|---------------|-------------|
| fenlei_mingcheng | category_name | Category name |

### approver (shenpiyuan)
| Pinyin Field | English Field | Description |
|--------------|---------------|-------------|
| shenpi_zhanghao | approver_account | Approver account |
| mima | password | Password |
| shenpi_xingming | approver_name | Approver name |
| xingbie | gender | Gender |
| lianxi_dianhua | contact_phone | Contact phone |
| touxiang | avatar | Avatar |

### repair_result (weixiujieguo)
| Pinyin Field | English Field | Description |
|--------------|---------------|-------------|
| baoxiu_danhao | repair_order_no | Repair order number |
| baoxiu_mingcheng | repair_name | Repair name |
| baoxiu_leixing | repair_type | Repair type |
| fengmian | cover | Cover image |
| weixiu_didian | repair_location | Repair location |
| shenqing_shijian | application_time | Application time |
| zhanghao | account | Account |
| xingming | name | Name |
| shouji | phone | Phone |
| wancheng_shijian | completion_time | Completion time |
| weixiu_shichang | repair_duration | Repair duration |
| weixiu_zhanghao | repair_account | Repair account |
| weixiu_xingming | repair_person_name | Repair person name |
| lianxi_fangshi | contact_method | Contact method |
| weixiu_jieguo | repair_result | Repair result |

### repair_staff (weixiurenyuan)
| Pinyin Field | English Field | Description |
|--------------|---------------|-------------|
| weixiu_zhanghao | repair_account | Repair account |
| mima | password | Password |
| weixiu_xingming | repair_person_name | Repair person name |
| xingbie | gender | Gender |
| lianxi_fangshi | contact_method | Contact method |
| touxiang | avatar | Avatar |

### user (yonghu)
| Pinyin Field | English Field | Description |
|--------------|---------------|-------------|
| zhanghao | account | Account |
| xingming | name | Name |
| mima | password | Password |
| xingbie | gender | Gender |
| shouji | phone | Phone |
| touxiang | avatar | Avatar |

## Data Translation Guidelines

### Status Values
| Chinese Value | English Value |
|--------------|---------------|
| 已审批 | Approved |
| 已完成 | Completed |
| 已接收 | Received |
| 待审批 | Pending Approval |
| 是 | Yes |
| 否 | No |
| 男 | Male |
| 女 | Female |

### Other Common Translations
| Chinese Value | English Value |
|--------------|---------------|
| 报修单号 | Repair Order No |
| 报修名称 | Repair Name |
| 报修类型 | Repair Type |
| 报修地点 | Repair Location |
| 紧急程度 | Urgency Level |
| 申请时间 | Application Time |
| 账号 | Account |
| 姓名 | Name |
| 手机 | Phone |
| 维修账号 | Repair Account |
| 维修姓名 | Repair Person Name |
| 联系方法 | Contact Method |
| 维修结果 | Repair Result |

## Migration Strategy

1. **Backup Existing Data**: Create a complete backup of the database before making any changes
2. **Data Migration**: Transfer data from pinyin-named tables to English-named tables, translating Chinese values to English
3. **Schema Cleanup**: Remove pinyin-named tables after data migration is complete
4. **Application Updates**: Update all application code to use English table names and fields
5. **Testing**: Verify all functionality works with the new English schema

## Risk Assessment

### Potential Risks
1. **Data Loss**: Risk of data loss during migration if not properly backed up
2. **Application Breakage**: Risk of application errors if code references to pinyin tables are not updated
3. **Incomplete Translation**: Risk of inconsistent or incomplete data translation
4. **Performance Impact**: Potential performance impact during migration process

### Mitigation Strategies
1. **Comprehensive Backup**: Create multiple backups before migration
2. **Incremental Migration**: Migrate data in small batches to minimize impact
3. **Code Review**: Conduct thorough code review to identify all references to pinyin tables
4. **Testing Environment**: Test migration in a staging environment before production
5. **Rollback Plan**: Develop a detailed rollback plan in case of issues
