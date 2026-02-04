#LLM-Leveraging Large language models
import requests 
from config import HF_API_KEY1
from colorama import Fore,init,Style
init(autoreset=True)


DEFAULT_MODEL='google/pegasus-xsum'

def build_api_url(model_name):
    return f"https://router.huggingface.co/hf-inference/models/{model_name}"


def query(payload,model_name=DEFAULT_MODEL):
    api_url=build_api_url(model_name)
    headers={'Authorization' : f'Bearer {HF_API_KEY1}'}
    response=requests.post(api_url,headers=headers,json=payload)
    print('Status code :',response.status_code)
    print('Raw response :\n',response.text)
    try:
        return response.json()
    except:
        return ('ERROR!',response.text)


def summarise_text(text,min_length,max_length,model_name=DEFAULT_MODEL):
    payload={
        'inputs':text,
        'parameters':{'min_length':min_length,'max_length':max_length}
    }
    print(f'{Fore.BLUE}Forming AI summarisation using model{model_name}')
    result=query(payload,model_name=model_name)
    if isinstance(result,list) and result and 'summary_text' in result[0]:
        return result[0]['summary_text']
    else:
        print(f'{Fore.RED}ERROR! Reason : {result}')
        return None
if __name__ =='__main__':
    user=input(f'{Fore.YELLOW+Style.BRIGHT}Hello, what is your name?')
    if not user:
        user='USER'
    print(f'{Fore.CYAN}Welcome {user}. Let me summarise your text!')
    user_text=input(f'{Fore.YELLOW}Please enter the text that you want to summarise :\n')
    if not user_text:
        print(f'{Fore.RED}NO TEXT PROVIDED!')
    else:
        model_choice=input(f'{Fore.YELLOW}Model name that you want to use(press ENTER for default):\n')
        if not model_choice:
            model_choice=DEFAULT_MODEL
        print(f'{Fore.YELLOW}Choose your summarisation style:')
        print('1 --> Standard summary')
        print('2 --> Enhanced summary')
        style_choice=input(f'{Fore.YELLOW}Please enter either 1 or 2:\n')
        if style_choice=='2':
            min_length=80
            max_length=200
            print(f'{Fore.BLUE}Enhancing summarisation process!')
        else:
            min_length=50
            max_length=150
            print(f'{Fore.BLUE}Standard summarisation process')
        summary=summarise_text(user_text,min_length,max_length,model_name=model_choice)
        if summary:
            print(f'{Fore.GREEN}AI summary for {user}:\n{Style.RESET_ALL}{summary}')
        else:
            print(f'{Fore.RED}Failed to generate summary!')