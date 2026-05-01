import time
from utils.log_utils import log
from ai_model.model import Model
from openai import OpenAI
import openai


class OpenAIModel(Model):
    def __init__(self, model: str, api_key: str, base_url: str = None):
        """
        :param model: 模型名称（如 deepseek-chat / gpt-4o）
        :param api_key: API Key
        :param base_url: API 地址，不传则默认 OpenAI 官方地址
        """
        self.model = model
        client_kwargs = {"api_key": api_key}
        if base_url:
            client_kwargs["base_url"] = base_url
        self.client = OpenAI(**client_kwargs)

    def request_model(self, prompt):
        """
        请求模型的api接口
        返回两个值：1、翻译之后的文本 2、True或False 翻译是否成功
        设计思路：我们总共可以调动三次API
        """
        count = 0
        while count < 3:
            try:
                resp = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {'role': 'user', 'content': prompt}
                    ]
                )
                translation = resp.choices[0].message.content.strip()
                return translation, True
            except openai.RateLimitError as s:
                count += 1
                if count < 3:
                    log.warning('调用API连接失败，30秒后重新自动调用')
                    time.sleep(30)
                else:
                    raise Exception('已经连续调用API接口三次了，不能继续，请检查网络')
            except Exception as e:
                log.exception(e)
                return '', False
        return '', False
