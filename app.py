# app.py
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

# 1. 載入 .env 檔案中的 API Key
load_dotenv()

# 2. 初始化 OpenAI 模型 (使用高CP值的 gpt-4o-mini)
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# 3. 設計 LangChain 的 Prompt 模板
prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一位擁有十年經驗的頂級房地產代銷企劃。你的文字充滿感染力，擅長精準打動目標客群。"),
    ("user", "請為以下建案寫一則吸引人的 Facebook 廣告文案（約 150 字）。\n建案特色：{features}\n目標客群：{target_audience}")
])

# 4. 組合 Chain (將 Prompt 餵給 LLM)
chain = prompt | llm

# 5. 執行生成任務
print("🤖 正在生成房地產文案中，請稍候...\n")
response = chain.invoke({
    "features": "位於台北市中心，雙捷運交會，三房兩廳，擁有智慧家庭系統與無邊際泳池",
    "target_audience": "重視生活品質的雙薪科技業夫妻"
})

print("✨ 生成結果：")
print(response.content)