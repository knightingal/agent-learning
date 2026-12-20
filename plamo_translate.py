from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage

plamo_llm = ChatOpenAI(
    base_url="http://192.168.2.212:8080/v1",
    api_key="EMPTY",                 # 随便填，llama-server 不校验
    model="plamo-3-translate",       # 对应启动时的 --alias
    temperature=0,
    max_tokens=512,
    stop=["<|plamo:tag|>", "<|plamo:bos|>"],
    use_responses_api=False,         # 关键：防止模型名触发 Responses API 路由
    extra_body={                     # 关键：非标准参数必须走 extra_body
        "chat_template_kwargs": {
            "source_lang": "ja",
            "target_lang": "zh-hans",
        }
    },
)

def translate(source):
  resp = plamo_llm.invoke([
    HumanMessage(content=source)
  ])
  print(resp)
  return resp.content

if __name__ == "__main__":
  translate("別にいいけどね、僕だってお前のことなんて知ったことじゃないし。")


