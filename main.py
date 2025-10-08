from browser_use import Agent, ChatGoogle, ChatOllama, ChatOpenAI
from browser_use.llm import ChatDeepSeek
from dotenv import load_dotenv
load_dotenv()
extend_system_message = """
Remember the most important rules: 
1. When performing a search task, open https://www.google.com/ first for search. 
2. Final output.
"""
# llm = ChatOllama(model="gemma3:12b-it-qat", host="http://192.168.18.14:11434")
llm = ChatDeepSeek(base_url='https://api.deepseek.com/v1',
		model='deepseek-chat',
        api_key='sk-495c383fc8f144c598442f7231387314')


agent = Agent(
    task="首先使用google 搜尋台灣高鐵的網站，查詢從台北到台中的車票價格，並挑選 10/24 晚間的車票，挑選時程最短的車票，然後將車票詳細資訊輸出。接著，使用台灣高鐵的網站購買這張車票，並將購買的流程與結果輸出。",
    llm=llm,
    # browser=Browser(use_cloud=True),  # Uses Browser-Use cloud for the browser
    		extend_system_message=extend_system_message,

)
agent.run_sync()


# curl http://192.168.18.14:11434/api/generate -d '{
#   "model": "gemma3:4b-it-qat",
#   "prompt": "peko",
#   "keep_alive": "30m"
# }'

# sk-495c383fc8f144c598442f7231387314