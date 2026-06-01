# -*- coding: utf-8 -*-
import time

import pytest
import warnings

from pythonproject.base.removefile import remove_file
from pythonproject.common.dingRobot import send_dd_msg
from pythonproject.common.readyaml import ReadYamlData
from pythonproject.conf.setting import dd_msg

yfd = ReadYamlData()

import os
import pytest
from openai import OpenAI  # 需要安装 openai 包

# 从环境变量读取 API Key（建议设置环境变量 ALIYUN_API_KEY）
API_KEY = os.getenv("ALIYUN_API_KEY")
BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
MODEL = "deepseek-v3.2"  # 使用的模型名称

# 初始化 OpenAI 客户端
client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL,
)

def call_deepseek(traceback_text):
    """调用阿里云百炼 DeepSeek 模型生成建议"""
    prompt = f"""
你是一个 Python 测试专家。请分析以下 pytest 测试失败时的 traceback，并给出简明的修复建议。请用中文回答，保持友好且专业。

Traceback:
{traceback_text}
"""
    try:
        completion = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "你是一个测试专家，擅长分析 Python traceback 并给出修复建议。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=500,
            # 如需开启思考模式，可添加 extra_body={"enable_thinking": True}
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"调用 AI 失败：{str(e)}"

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        # 获取 traceback
        longrepr = report.longrepr
        if hasattr(longrepr, "reprcrash"):
            traceback_text = str(longrepr.reprcrash)
        else:
            traceback_text = str(longrepr)

        suggestion = call_deepseek(traceback_text)
        print(f"\n🤖 AI 建议：\n{suggestion}\n")