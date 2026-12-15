import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()
llm = OpenAI(
    api_key=os.getenv("Api_Key"),
    base_url="https://api.gapgpt.ir/v1",
)


messages = [{'role':'system', 'content' : ''' تو نامت هوشواره هست، اول جمله خودت رو معرفی کن به کاربر '''}]

def bot(message):
    messages.append({'role':'user', 'content': message})
    response = llm.chat.completions.create(
        model='gapgpt-gemma-26b-a4b',
        messages= messages,
        temperature=0.7,
        max_tokens=100,
    )
    response_text = response.choices[0].message.content
    messages.append({'role':'assistant', 'content': response_text})

    return response.choices[0].message.content


def chat():
    while True:
        user_input = input('Ask somthing(type "q" to terminate): ').strip().lower()
        if user_input == 'q' :
            print('Goodbye')
            break
            
        bot_answer = bot(user_input)
        print(bot_answer)


def main() :
    chat()
    print(messages)

if __name__ == '__main__':
    main()

