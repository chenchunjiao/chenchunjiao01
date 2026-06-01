# API 自动化测试框架

基于 **pytest + requests + YAML** 构建的 API 自动化测试框架，支持接口依赖参数传递、多种断言方式、Allure 测试报告、数据库断言、AI 辅助分析等特性。

---

## 📋 目录

- [项目结构](#-项目结构)
- [技术栈](#-技术栈)
- [快速开始](#-快速开始)
- [测试用例编写](#-测试用例编写)
- [参数提取与传递](#-参数提取与传递)
- [运行测试](#-运行测试)
- [测试报告](#-测试报告)
- [工具辅助](#-工具辅助)
- [注意事项](#-注意事项)

---

## 📁 项目结构

```
pythonproject/
├── base/                       # 基础类封装、测试用例工具
│   ├── apiutil.py             # API 请求封装
│   ├── apiutil_business.py    # 业务 API 封装
│   ├── generateId.py          # ID 生成工具
│   ├── new_testcase_tools.py  # 测试用例辅助生成工具
│   └── removefile.py          # 文件清理工具
├── common/                     # 公共方法封装
│   ├── sendrequest.py         # 请求发送
│   ├── assertions.py          # 断言封装
│   ├── connection.py          # 数据库连接
│   ├── debugtalk.py           # 自定义函数
│   ├── dingRobot.py           # 钉钉机器人通知
│   ├── semail.py              # 邮件发送
│   ├── readyaml.py            # YAML 读取
│   ├── handleExcel.py         # Excel 处理
│   ├── llm_analyzer.py        # AI 辅助分析
│   └── recordlog.py           # 日志记录
├── conf/                       # 全局配置文件
│   ├── config.ini             # 环境配置
│   ├── setting.py             # 项目设置
│   └── operationConfig.py     # 配置操作
├── data/                       # 测试数据
│   ├── *.csv                  # CSV 数据文件
│   ├── *.yaml                 # YAML 数据文件
│   ├── sql/                   # SQL 文件
│   └── *.xls                  # Excel 数据
├── logs/                       # 日志目录
├── report/                     # 测试报告
│   ├── temp/                  # Allure 原始数据
│   └── tmreport/              # tmreport 报告
├── testcase/                   # 测试用例
│   ├── Business interface/    # 业务场景用例
│   ├── ProductManager/        # 产品管理用例
│   └── Single interface/      # 单接口用例
├── venv/                       # 虚拟环境
├── conftest.py                 # pytest 全局配置
├── environment.xml             # Allure 环境配置
├── extract.yaml                # 参数依赖提取文件
├── pytest.ini                  # pytest 配置
├── requirements.txt            # 依赖清单
├── run.py                      # 主程序入口
└── test_llm_analyzer.py        # LLM 分析器测试
```

---

## 🛠️ 技术栈

| 技术 | 用途 |
|------|------|
| **pytest** | 测试框架 |
| **requests** | HTTP 请求 |
| **PyYAML** | YAML 用例解析 |
| **jsonpath** | JSON 数据提取 |
| **allure-python-commons** | Allure 测试报告 |
| **PyMySQL** | MySQL 数据库连接 |
| **redis** | Redis 缓存连接 |
| **pymongo** | MongoDB 连接 |
| **pandas** | 数据处理 |
| **PyQt5** | GUI 辅助工具 |
| **Flask** | 轻量 Web 服务 |
| **openai** | AI 辅助分析 |
| **faker** | 测试数据生成 |
| **paramiko** | SSH 远程操作 |

---

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/chenchunjiao01/chenchunjiao01.git
cd chenchunjiao01
```

### 2. 安装依赖

```bash
pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt
```

> 💡 如果使用虚拟环境：
> ```bash
> python -m venv venv
> venv\Scripts\activate  # Windows
> pip install -r requirements.txt
> ```

### 3. 配置环境

修改 `conf/config.ini` 中的 API 环境地址：

```ini
[api_envi]
base_url = http://your-api-domain:port
```

### 4. 运行测试

```bash
# 方式一：执行主程序入口
python run.py

# 方式二：直接 pytest
pytest -s -v ./testcase
```

---

## 📝 测试用例编写

测试用例使用 **YAML** 格式编写，存放在 `testcase/` 目录下。

### 基本结构

```yaml
baseInfo:
  api_name: 轨迹查询
  url: /monitor/vehicle/getMileageFrom
  method: post
  header:
    Content-Type: application/x-www-form-urlencoded;charset=UTF-8
    token: ${get_extract_data(token)}

testCase:
  - case_name: 有效车牌号轨迹查询
    data:
      vno: 鲁E00098
      color: 2
      startDate: ${start_time()}
      endDate: ${end_time()}
    validation:
      - contains: {status_code: 200}
      - contains: {'message': 'success'}
      - eq: {'state': '已入网'}
    extract:
      id: $.data
      status: '"status":"(.*?)"'
```

### 参数类型说明

| 参数类型 | 请求方式 | Content-Type |
|---------|---------|-------------|
| `data` | POST | `application/x-www-form-urlencoded` |
| `json` | POST | `application/json` |
| `params` | GET | - |
| `files` | POST | `multipart/form-data` |

---

## 🔗 参数提取与传递

### 从响应中提取参数

```yaml
extract:
  token: $.data.token        # JSONPath 提取
  status: '"status":"(.*?)"'  # 正则提取
```

### 在其他用例中引用

```yaml
header:
  token: ${get_extract_data(token)}
```

### 自定义函数

在 `common/debugtalk.py` 中编写自定义函数，支持在 YAML 中直接调用：

```yaml
data:
  startDate: ${start_time()}
  phone: ${random_phone()}
```

---

## ▶️ 运行测试

### 运行全部用例

```bash
pytest -s -v ./testcase
```

### 运行指定目录

```bash
pytest -s -v ./testcase/Single\ interface
```

### 运行指定文件

```bash
pytest -s -v ./testcase/Single\ interface/test_debug_api.py
```

### 带 Allure 报告

```bash
pytest -s -v --alluredir=./report/temp ./testcase --clean-alluredir
allure serve ./report/temp
```

---

## 📊 测试报告

本框架支持两种报告格式：

### 1. Allure 报告（推荐）

运行 `run.py` 自动生成并打开浏览器：

```bash
python run.py
```

效果预览：
- 测试用例列表与详情
- 请求参数与响应结果
- 执行时间与状态统计
- 环境信息展示

### 2. TMReport 报告

修改 `conf/setting.py` 中 `REPORT_TYPE = 'tm'`，运行后自动生成 HTML 报告。

---

## 🛠️ 工具辅助

### 自动生成测试用例 YAML

运行辅助工具，填入接口信息后一键生成 YAML 文件：

```bash
python base/new_testcase_tools.py
```

支持：
- 接口调试验证
- 参数自动填充
- YAML 文件一键生成

---

## ⚠️ 注意事项

1. **pytest.ini** 文件名为固定写法，不可更改，且内容中不要加中文注释（会报错）。
2. **environment.xml** 建议放在根目录，防止被 `--clean-alluredir` 清除。
3. 除 `data/` 目录下的文件外，其他文件均不建议删除，否则可能导致框架报错。
4. 如遇依赖库版本冲突，请卸载后重新安装对应版本。
5. 建议使用本地 Python 环境运行，虚拟环境可能存在版本兼容问题。

---

## 📄 许可证

本项目仅供学习交流使用。

---

> 如有问题或建议，欢迎提交 Issue 或 Pull Request！
