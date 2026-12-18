from http.client import responses

import dotenv
import os
from openai import OpenAI


dotenv.load_dotenv()

class Analyzer:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv("Api_Key"),
            base_url="https://api.gapgpt.ir/v1",
        )
        self.messages = [
            {'role': 'system', 'content': '''تحلیل احساسات کن ببین دیدگاه مثبت بوده یا منفی یا بی سمت '''},
            {'role': 'user', 'content': ''' من عاشق فیلم هستم '''},
            {'role': 'assistant', 'content': '''مثبت '''},
            {'role': 'user', 'content': '''فیلم اشغال بود '''},
            {'role': 'assistant', 'content': '''منفی '''},
            {'role': 'user', 'content': '''فیلم نه خوب نه بد بود '''},
            {'role': 'assistant', 'content': '''بی طرف '''},
        ]

    def sentiment_analysis(self, text):
        response = self.llm.chat.completions.create(
        model = 'gapgpt-gemma-26b-a4b',
        temperature = 0.1,
        messages = [
            *self.messages,
            {'role': 'system', 'content': text},
        ],)
        return response.choices[0].message.content


def main() :
    analyzer = Analyzer()
    sentiment = analyzer.sentiment_analysis('فیلم خوبی نبود.')
    print(sentiment)


if __name__ == '__main__':
    main()

