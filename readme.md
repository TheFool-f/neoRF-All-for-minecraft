# neoRF-All-for-minecraft
Web for neoRF-minecraft server. Including moment/game launcher/game monitor......developing,,,,, im alone.

（存储）

论坛，
私信，
管理员游戏控制，


python, 

1. flask框架轻量服务器开发-finalwork-个人工具平台：物联网+web工具+云端文件管理+任务计划表
2. 爬虫：音乐网站资源批量爬取，下载音频文件
3. selenium + pyautogui自动化操作，刷课脚本，
4. django+sqlite游戏论坛一体服务器    
5. 人力资源管理系统，




 



# 服务器笔记：
- ## 邮箱登录
    - ~~邮箱内验证链接~~  。。。直接用验证码的形式！ 
    - 服务器生成六位验证码/通过邮箱发送到指定目的邮箱（限制发送频率和次数）
    - 前端输入验证码供后端核对

---
- ## 账号
    - 注册，登录，状态维持，注销
    - vierws：
        - 注册新账户涉及login_userprofile、auth_user(django自带)两个表
        - 
    - ### 表结构：
        - ### login_userprofile（用户信息）

            | 字段名    | 类型                      | 是否必填 | 作用说明 |
            | --------- | ------------------------- | -------- | -------- |
            | user      | OneToOneField(User)       | ✅        | 和自带User一对一绑定，一个用户对应一份资料 |
            | gender    | CharField                 | ❌可选    | 性别，可选值：M男 / F女 / O其他 |
            | bio       | TextField                 | ❌可选    | 个人简介，最多500字符 |
            | email     | EmailField                | ❌可选    | 邮箱 |
            | telephone | CharField                 | ❌可选    | 联系电话 |
            | age       | PositiveIntegerField      | ❌可选    | 年龄，默认67 |


---
- ## 私信消息
    - 聊天/游戏内消息联通app/（日志过于频繁可能需要消息队列celery+redis缓存）
---
- ## mc启动器
    - /游戏内操作（集成化功能区域）/游戏启动文件管理（mod/启动配置）
---
- ## 论坛系统：收发帖子
    - ### 表结构：
        - ### post(主帖)：

            | 字段名      | 类型                      | 是否必填 | 作用说明                                                         |
            | ----------- | ------------------------- | -------- | ---------------------------------------------------------------- |
            | id          | BigAutoField              | ✅自动    | 主键，帖子唯一 ID，Django 自动生成，不用手动写                    |
            | title       | CharField                 | ✅        | 帖子标题，比如「Django 论坛求助」，限制长度一般 200              |
            | content     | TextField                 | ✅        | 帖子正文内容，长文本（支持换行、后期可以放 html/markdown）        |
            | author      | ForeignKey(User)          | ✅        | 发帖人，关联 User 表，记录是谁发的帖子                           |
            | board       | ForeignKey(Board)         | ✅        | 所属板块（闲聊 / 技术求助…），关联板块表                         |
            | tags        | ManyToManyField(Tag)      | ❌可选    | 帖子标签，多对多（一篇帖子多个标签，一个标签多篇帖子）            |
            | view_count  | PositiveIntegerField      | ✅默认0   | 浏览次数，点开帖子就 + 1                                         |
            | is_top      | BooleanField              | ✅默认False | 是否置顶，True = 帖子排在板块最顶部（管理员操作）               |
            | is_hot      | BooleanField              | ✅默认False | 是否加精 / 精品帖，True 标记精品                               |
            | create_time | DateTimeField             | ✅        | 创建时间，发帖那一刻时间 auto_now_add=True                       |
            | update_time | DateTimeField             | ✅        | 最后修改时间，编辑帖子自动更新 auto_now=True                     |
            | is_deleted  | BooleanField              | ❌可选    | ✨软删除！推荐加上，True 代表帖子被删掉（不直接从数据库删除）     |

        - ### comment(评论)：

            | 字段名      | 类型                      | 是否必填 | 作用说明                                   |
            | ----------- | ------------------------- | -------- | ------------------------------------------ |
            | id          | BigAutoField              | ✅自动    | 评论主键 ID                                |
            | post        | ForeignKey(Post)          | ✅        | 属于哪一篇帖子，外键关联 Post              |
            | author      | ForeignKey(User)          | ✅        | 评论人，是谁发的这条回复                   |
            | content     | TextField                 | ✅        | 评论内容                                   |
            | create_time | DateTimeField             | ✅        | 评论发表时间 auto_now_add=True             |
            | is_deleted  | BooleanField              | ❌可选    | 评论软删除标记                             |

---
- aaa
---
- fajsldkfj

