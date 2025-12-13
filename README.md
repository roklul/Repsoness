# Repsoness

這是一個基於 Python 與 Azure OpenAI 的範例專案，旨在展示如何整合生成式 AI (GenAI) 進行進階應用開發。專案涵蓋了基本的狀態對話、Function Calling (函式呼叫) 以及 MCP (Model Context Protocol) 的整合測試。

## 功能特色

本專案包含三個主要的範例程式：

1.  **基礎多輪對話 (`app.py`)**：
    * 展示如何使用 Azure OpenAI 進行對話。
    * 利用 `previous_response_id` 實作多輪對話的狀態管理（Stateful conversation），模擬工程師職涯諮詢的情境。

2.  **Function Calling 天氣查詢 (`func_call.py`)**：
    * 定義了 `get_weather` 函式，並串接 OpenWeatherMap API。
    * 展示 LLM 如何判斷使用者意圖，自動呼叫外部函式並回傳結果（例如查詢「高雄溫度」）。

3.  **MCP 協議整合 (`mcp_call.py`)**：
    * 展示如何設定與呼叫 Model Context Protocol (MCP) Server。
    * 包含連接本地端 (`127.0.0.1/sse`) 的設定範例。

## 安裝與設定

### 1. 安裝相依套件

請確保你的環境已安裝 Python，並執行以下指令安裝所需套件：

```bash
pip install -r requirements.txt

==config.ini==
[AzureOpenAI]
API_KEY = 你的_Azure_OpenAI_Key
END_POINT = 你的_Azure_Endpoint_Url
DEPLOYMENT_NAME_GPT4o_Mini = gpt-4o-mini  # 或你的模型部署名稱

使用方式
執行基本對話測試：
python app.py

執行天氣查詢功能測試：
python func_call.py

執行 MCP 測試：
python mcp_call.py

專案結構
app.py: 基礎對話邏輯。

func_call.py: 整合 OpenWeatherMap 的 Function Calling 範例。

mcp_call.py: MCP 協議整合範例。

requirements.txt: 專案相依套件列表。
