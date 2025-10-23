from astrbot.api.event import filter, AstrMessageEvent, MessageEventResult
from astrbot.api.star import Context, Star, register
from astrbot.api import logger
import numpy as np
import json
import os
import asyncio



PLUGIN_DIR=os.path.dirname(__file__)
DATA_DIR=os.path.join(PLUGIN_DIR,"data","coin.json")

@register("helloworld", "YourName", "一个简单的 Hello World 插件", "1.0.0")
class MyPlugin(Star):
    def __init__(self, context: Context):
        super().__init__(context)

    async def initialize(self):
        """可选择实现异步的插件初始化方法，当实例化该插件类之后会自动调用该方法。"""
    
    # 注册指令的装饰器。指令名为 helloworld。注册成功后，发送 `/helloworld` 就会触发这个指令，并回复 `你好, {user_name}!`
    @filter.command("创建角色")
    async def player(self,event):
        u_id=event.get_sender_id()
        data_dic={}
        with open(f"{DATA_DIR}","r",encoding="utf-8") as f:
            data_dic=json.load(f)
        
        if u_id in data_dic:
            yield event.plain_result(f"你已经拥有角色，无需重复创建哦")
        else:
            data_dic[u_id]="0"
            yield event.plain_result(f"恭喜成功创建角色")
            with open(f"{DATA_DIR}","w",encoding="utf-8") as f:
                data_j=json.dumps(data_dic,ensure_ascii=False)
                f.write(data_j)

    @filter.command("我的金币")
    async def my_coin(self,event):
        u_id=event.get_sender_id()
        data_dic={}
        with open(f"{DATA_DIR}","r",encoding="utf-8") as f:
            data_dic=json.load(f)
        
        if u_id in data_dic:
            coin=data_dic[u_id]
            yield event.plain_result(f"您现有金币{coin}枚，继续加油哦")
        else:
            yield event.plain_result(f"请先创建角色")



    @filter.command("增加金币")
    async def add_coin(self,event,m_coin:int):
        u_id=event.get_sender_id()
        data_dic={}
        with open(f"{DATA_DIR}","r",encoding="utf-8") as f:
            data_dic=json.load(f)
        
        if u_id in data_dic:
            coin=data_dic[u_id]
            s_coin=int(coin)+m_coin
            data_dic[u_id]=str(s_coin)
            with open(f"{DATA_DIR}","w",encoding="utf-8") as f:
                data_j=json.dumps(data_dic,ensure_ascii=False)
                f.write(data_j)
            yield event.plain_result(f"你已经成功增加{m_coin}金币")

        else:
            yield event.plain_result(f"请先创建角色")


    @filter.command("减少金币")
    async def del_coin(self,event,m_coin:int):
        u_id=event.get_sender_id()
        data_dic={}
        with open(f"{DATA_DIR}","r",encoding="utf-8") as f:
            data_dic=json.load(f)
        
        if u_id in data_dic:
            coin=data_dic[u_id]
            s_coin=int(coin)-m_coin
            data_dic[u_id]=str(s_coin)
            with open(f"{DATA_DIR}","w",encoding="utf-8") as f:
                data_j=json.dumps(data_dic,ensure_ascii=False)
                f.write(data_j)
            yield event.plain_result(f"你已经成功减少{m_coin}金币")

        else:
            yield event.plain_result(f"请先创建角色")
            

    @filter.permission_type(filter.PermissionType.ADMIN)
    @filter.command("删除角色")
    async def del_player(self,event,u_id:str):
        data_dic={}
        with open(f"{DATA_DIR}","r",encoding="utf-8") as f:
            data_dic=json.load(f)
        
        if u_id in data_dic:
            del data_dic[u_id]
            with open(f"{DATA_DIR}","w",encoding="utf-8") as f:
                data_j=json.dumps(data_dic,ensure_ascii=False)
                f.write(data_j)


            yield event.plain_result(f"恭喜成功删除角色")
        else:
            yield event.plain_result(f"该角色不存在")
        

        

    async def terminate(self):
        """可选择实现异步的插件销毁方法，当插件被卸载/停用时会调用。"""
