import dotenv
import os
from openai import OpenAI
import tiktoken
import time

dotenv.load_dotenv()


class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv("Api_Key"),
            base_url="https://api.gapgpt.ir/v1",
        )
        self.messages = [{'role':'system', 'content' : ''' تو نامت هوشواره هست، اول جمله خودت رو معرفی کن به کاربر '''}]
        self.total_tokens = 0
        self.input_tokens=0
        self.output_tokens=0

    def bot(self, message):
        self.messages.append({'role':'user', 'content': message})
        response = self.llm.chat.completions.create(
            model='gapgpt-gemma-26b-a4b',
            messages= self.messages,
            temperature=0.7,
            max_tokens=100,
            stream=True,
        )
        #response_text = response.choices[0].message.content
        #self.messages.append({'role':'assistant', 'content': response_text})
        #self.total_tokens = self.total_tokens + response.usage.total_tokens
        #self.input_tokens = self.input_tokens + response.usage.prompt_tokens
        #self.output_tokens = self.output_tokens + response.usage.completion_tokens
        response_text = ''
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end='', flush=True)
                    response_text += delta
                    time.sleep(0.5)
            if chunk.usage:
                self.total_tokens = self.total_tokens + chunk.usage.total_tokens
                self.input_tokens = self.input_tokens + chunk.usage.prompt_tokens
                self.output_tokens = self.output_tokens + chunk.usage.completion_tokens
        print()
        self.messages.append({'role':'assistant', 'content': response_text})
        return response_text
        #return response.choices[0].message.content

    def chat(self):
        encoding = tiktoken.get_encoding('cl100k_base')
        while True:
            user_input = input('Ask somthing(type "q" to terminate): ').strip().lower()
            if user_input == 'q' :
                print('Goodbye')
                break

            token_count = len(encoding.encode(user_input))
            if token_count > 100 :
                print('Your prompt exceeded the limit of 10 tokens')
                continue

            elif self.total_tokens > 3000 :
                print('Your prompt exceeded the limit of total tokens')

            self.bot(user_input)
    def report(self):
        for message in self.messages:
            print(message)
        print(f'Consumed tokens : {self.total_tokens}')
        print(f'$ : {self.input_tokens * 0.080 + self.output_tokens * 0.32 / 1000000 }')


def main() :
    bot = ChatBot()
    bot.chat()
    bot.report()

if __name__ == '__main__':
    main()

