import requests
import time
import pytest
import os 
import uuid
from dotenv import load_dotenv

load_dotenv(override=False)

url = os.getenv("API_BASE_URL")




def post_method(url,path,headers,payload,timeout):
    fullrul = url+path
    with requests.Session() as session:
        return session.post(url=fullrul, headers=headers, json=payload, timeout=timeout)



def testcase_01():
    base_url = os.getenv("API_BASE_URL")
    token = os.getenv("TENANT_A_TOKEN")
    headers = {"Authorization": f"Bearer {token}"}
    payload = {"task_name": f"my-task-{uuid.uuid4().hex[:6]}", "size": 10}
    res = post_method(base_url, "/api/tasks", headers, payload,timeout =10)
    assert  res.status_code == 202, f"创建失败: {res.status_code} {res.text}"
    assert "task_id" in res.json()




    
