import random
import string 
import requests
import os
import time
import json
from colorama import Fore,init
import datetime
from configparser import ConfigParser
import sys
import subprocess
init(autoreset=True)
__version__ = "Author: 005"
__github__= "discord.gg/dashes"
dir_path = os.path.dirname(os.path.realpath(__file__))
configur = ConfigParser()
configur.read(os.path.join(dir_path, f"config.ini"))
tokens_list = os.path.join(dir_path, f"tokens.txt")
integ_0 = 0
sys_url = "https://discord.com/api/v9/users/@me"
URL = "https://discord.com/api/v9/users/@me/pomelo-attempt"
def s_sys_h():
   if configur.getboolean("sys","MULTI_TOKEN") == True:
      return {
    "Content-Type": "Application/json",
    "Orgin": "https://discord.com/",

    "Authorization":avail_tokens(tokens_list)[integ_0]
    }
   elif configur.getboolean("sys","MULTI_TOKEN") == False:
      return{
    "Content-Type": "Application/json",
    "Orgin": "https://discord.com/",

    "Authorization":configur.get("sys","TOKEN")
    }
   else:
      return {
    "Content-Type": "Application/json",
    "Orgin": "https://discord.com/",

    "Authorization":configur.get("sys","TOKEN")
    }
def sys_c_t():
   if configur.get("sys","TOKEN") != "":
      pass
   elif configur.get("sys","TOKEN") == "" and configur.getboolean("sys","MULTI_TOKEN") == False:
        print(f"{lb}[!]{Fore.RED} No token found. You must paste your token inside the 'config.ini' file, in front of the value 'TOKEN'.")
        exit()
   elif configur.getboolean("sys","MULTI_TOKEN") == True and not avail_tokens(tokens_list)[0]:
       print(f"{lb}[!]{Fore.RED} No tokens found. You must paste your tokens inside the 'tokens.txt' file.")
       exit()
   elif configur.getboolean("sys","MULTI_TOKEN") is not True and configur.getboolean("sys","MULTI_TOKEN") is not False and configur.get("sys","TOKEN") == "":
       print(f"{lb}[!]{Fore.RED} Invalid config detected. Please re-check the config file, `config.ini` and your settings.")
       exit()
available_usernames = []
av_list = os.path.join(dir_path, f"available_usernames.txt")
sample_0 = r"_."
Lb = Fore.LIGHTBLACK_EX
Ly = Fore.LIGHTYELLOW_EX
Delay = configur.getfloat("config","default_delay")
def mainmenu():
    subprocess.run(['python', 'main.py'])
def setconf():
   global string_0
   global digits_0
   global punctuation_0
   global webhook_0
   #global multi_token_0
   global sat_string
   global sat_digits
   global sat_multi_token
   global sat_punct
   global sat_webhook
   sat_webhook = configur.get("sys","WEBHOOK_URL")
   sat_string = configur.getboolean("config","string")
   sat_digits = configur.getboolean("config","digits")
   sat_punct = configur.getboolean("config","punctuation")
   sat_multi_token = configur.getboolean("sys","MULTI_TOKEN")
   if sat_webhook =="":
      webhook_0 = False
   elif sat_webhook !="":
      webhook_0 = True
   if sat_string == True:
      string_0 = string.ascii_lowercase
   elif sat_string == False:
      string_0 = ""
   else:
      string_0 = string.ascii_lowercase
      sat_string = True
   if sat_digits == True:
      digits_0 = string.digits
   elif sat_digits == False:
      digits_0 = ""
   else:
      digits_0 = string.digits
      sat_digits = True
   if sat_punct == True:
      punctuation_0 = sample_0
   elif sat_punct == False:
      punctuation_0 = ""
   else:
      punctuation_0 = sample_0
      sat_punct = True
   if sat_punct == False and sat_digits == False and sat_string == False:
      punctuation_0 = sample_0
      digits_0 = string.digits
      string_0 = string.ascii_lowercase



lc = Fore.LIGHTCYAN_EX
y = Fore.LIGHTBLUE_EX
lb = Fore.LIGHTBLACK_EX

def main():
    sys_c_t()
    os.system(f"title {__version__} - Connected as {requests.get(sys_url,headers=s_sys_h()).json()['username']}")
    s_sys_h()
    setconf()    
    print(f"""{lb}
════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════\n{y}
                                         ,.   (   .          
                                       ("     )  )'     
                                     .; )  ' (( (" )       
                                    _"., ,._'_.,)_(..,  
                                    ███████╗ █████╗ ██    
                                    ██╔════╝██╔══██╗██║ 
                                    █████╗  ███████║██║
                                    ██╔══╝  ██╔══██║██║ 
                                    ██║     ██║  ██║██║██╗
                                    ╚═╝     ╚═╝  ╚═╝╚═╝╚═╝                                                                                  
                           {lb}   Author : {y}Fa.
                        
                           {lb}    Fai Store{y}
                           
{y}╔═══     Discord user Sniper      ═══╗  {y}╔═══            Config            ═══╗
{y}║                                    ║  {y}║                                    ║ 

{y} ({lb}01{y}) {lb}> Generate names and check           {y} ({lb}Connected as{y}) {lb}> {requests.get(sys_url,headers=s_sys_h()).json()['username']}{y}#{lc}{requests.get(sys_url,headers=s_sys_h()).json()['discriminator']}{y}
{y} ({lb}02{y}) {lb}> Check a specific list              {y} ({lb}Digits{y}) {lb}> {sat_digits}
{y} ({lb}03{y}) {lb}> Back To Main Menu                  {y} ({lb}String{y}) {lb}> {sat_string}
                                           {y} ({lb}Punctuation{y}) {lb}> {sat_punct}
                                           {y} ({lb}Multi-Token{y}) {lb}> {sat_multi_token}
                                           {y} ({lb}Webhook{y}) {lb}> {webhook_0}
                                           {y} ({lb}Delay{y}) {lb}> {Delay}
                                              
{y}║                                    ║  {y}║                                    ║
{y}╚═══                              ═══╝  {y}╚═══                              ═══╝

  {y}Discord Username's availability validator.
{lb}════════════════════════════════════════════════════════════════════════════════════════════════════════════════════════
""")
    proc0()
    
def setdelay():
   global Delay
   print(f"{lb}[!]{y} Default delay is: {Delay}s (config.ini){lb}")
   d_input = input(f"{lb}[{y}Edit Delay (Press Enter to skip){lb}]:> ")
   if d_input=="" or d_input.isspace():
      return
   else:   
    try:
      int(d_input)
      Delay = int(d_input)
    except ValueError:
      print(f"{lb}[!]{Fore.RED}Error: You must enter a valid integer. No strings.")
      setdelay()

def proc0():
    m_input = input(f"{lb}[{y}SNIPE{lb}]:> {y}").lower()
    if m_input=="exit":
        sys.exit(0)
    if m_input=="":
        proc0()
    elif m_input=="2":
        setdelay()
        opt2load()
    elif m_input=="1":
       setdelay()
       opt1load()
    elif m_input=="3":
       # setdelay()
       mainmenu()
    else:
        proc0()
def validate_names(opt, usernames):
    global available_usernames
    global integ_0
    def remove_username_from_file(username):
        list_path = os.path.join(dir_path, f"usernames.txt")
        try:
            with open(list_path, "r+") as file:
                lines = file.readlines()
                file.seek(0)
                for line in lines:
                    if line.strip() != username:
                        file.write(line)
                file.truncate()
        except FileNotFoundError:
            print(f"{lb}[!]{Fore.RED} Error: Couldn't find the list (usernames.txt). Please make sure to create a valid list file in the same directory: \n({dir_path}\\)")
            exit()
    
    if opt == 2:
        for username in usernames:
            body = {"username": username}
            time.sleep(Delay)
            endpoint = requests.post(URL, headers=s_sys_h(), json=body)
            json_endpoint = endpoint.json()
            if endpoint.status_code == 429 and sat_multi_token == True and len(avail_tokens(tokens_list)) != integ_0:
                integ_0 = (integ_0 +1) % len(avail_tokens(tokens_list))
                print(f"{lb}[!]{y} Token {integ_0} went rate limited. Using token index: {integ_0} connected as: {requests.get(sys_url,headers=s_sys_h()).json()['username']}#{requests.get(sys_url,headers=s_sys_h()).json()['discriminator']}")
            elif endpoint.status_code == 429 and sat_multi_token == False:
                sleep_time = endpoint.json()["retry_after"]
                print(f"{lb}[!]{Fore.RED} Rate limit hit. Sleeping for {sleep_time}s (Discord rate limit)")
                time.sleep(sleep_time)
            if json_endpoint.get("taken") is not None:
                if json_endpoint["taken"] is False:
                    print(f"{lb}[+]{y} '{username}' available.")
                    ch_send_webhook(username)
                    save(username)
                    # Remove username from usernames.txt if available
                    remove_username_from_file(username)
                elif json_endpoint["taken"] is True:
                    print(f"{lb}[-]{Fore.RED} '{username}' taken.")
                    # Remove username from usernames.txt if taken
                    remove_username_from_file(username)
            else:
                print(f"{lb}[?]{Fore.RED} Error validating '{username}': {endpoint.json()['message']} | DSV: Make sure you have a valid token.")
    elif opt == 1:
       body = {
           "username": usernames
       }
       endpoint = requests.post(URL, headers=s_sys_h(), json=body)
       json_endpoint = endpoint.json()
       if endpoint.status_code == 429 and len(avail_tokens(tokens_list)) != integ_0 and sat_multi_token == True:
           integ_0 = (integ_0 +1) % len(avail_tokens(tokens_list))
           print(f"{lb}[!]{y} Token {integ_0} went rate limited. Using token index: {integ_0} connected as: {requests.get(sys_url,headers=s_sys_h()).json()['username']}#{requests.get(sys_url,headers=s_sys_h()).json()['discriminator']}")
       elif endpoint.status_code == 429 and sat_multi_token == False:
         sleep_time = endpoint.json()["retry_after"]
         print(f"{lb}[!]{Fore.RED} Rate limit hit. Sleeping for {sleep_time}s (Discord rate limit)")
         time.sleep(sleep_time)
       if json_endpoint.get("taken") is not None:
           if json_endpoint["taken"] is False:
            print(f"{lb}[+]{y} '{usernames}' available.")
            ch_send_webhook(usernames)
            save(usernames)
            available_usernames.append(usernames)
           elif json_endpoint["taken"] is True:
              print(f"{lb}[-]{Fore.RED} '{usernames}' taken.")
       else:
           print(f"{lb}[?]{Fore.RED} Error validating '{usernames}': {endpoint.json()['message']} |DSV: Make sure you have a valid token.")
def avail_tokens(path):
   with open(path, 'r') as at:
        tokens = at.read().splitlines()
   return tokens
def exit():
   input(f"{y}Press Enter to exit.")
   sys.exit(0)
def checkavail(): 
   if len(available_usernames) < 1:
      print(f"{lb}[!]{Fore.RED} Error: No available usernames found.")
      exit()
   else:
      return
def opt2load():
    global av_list
    global dir_path
    list_path = os.path.join(dir_path, f"usernames.txt")
    print(f"{lb}[!]{y}Checking 'usernames.txt' for a valid list...")
    try:
     with open(list_path) as file:
      usernames = [line.strip() for line in file]
      validate_names(2,usernames)
     checkavail()
     print(f"\n{lb}[=]{y} Done. {y}{len(available_usernames)}{y} Available usernames, are saved in the following file: '{av_list}' .")
     exit()
    except FileNotFoundError:
       print(f"{lb}[!]{Fore.RED} Error: Couldn't find the list (usernames.txt). Please make sure to create a valid list file in the same directory: \n({dir_path}\\)")
       exit()
def opt1load():
   opt1_input:int = input(f"{lb}[{y}How many letters in a username{lb}]:> ")
   try:
    int(opt1_input)
    if int(opt1_input) >32 or int(opt1_input) <2:
       print(f"{lb}[!]{Fore.RED} Error: The username must contain at least 2 letters, and not more than 32 letters.")
       opt1load()
    opt2_input:int = input(f"{lb}[{y}How many usernames to generate{lb}]:> ")
    opt1func(int(opt2_input),int(opt1_input))
   except ValueError:
      print(f"{lb}[!]{Fore.RED} Error: You must enter a valid integer. No strings.")
      opt1load()
def save(content:string):
   with open(av_list, "a") as file:
        file.write(f"\n{content}")
def ch_send_webhook(val0:str):
   if webhook_0 == True:
    webhook = Discord(url=sat_webhook)
    try:
     webhook.post(
       username="Volt",
       avatar_url="https://cdn.discordapp.com/attachments/1254952670867755020/1254967598420987954/39a6ce949cdecf26ace86ee42ecc72d5.png?ex=667c13e7&is=667ac267&hm=43ef162b5b6f7d0d94f726a28428000d4f4b36cb99d2f374e788882dec883073&",
       embeds=[
    {
      "title": f"هذا اليوزر متاح الأن: \n`{val0}`",
      "timestamp": str(datetime.datetime.utcnow()),
      "footer": {
        "text": "Tool Made By : @thebrutal"
      },
      "author": {
        "name": "لقد تم إيجاد يوزر دسكورد متاح !",
        "url": "https://discord.gg/7UDpk9kUGK",
        "icon_url": "https://cdn.discordapp.com/attachments/1254952670867755020/1254967598420987954/39a6ce949cdecf26ace86ee42ecc72d5.png?ex=667c13e7&is=667ac267&hm=43ef162b5b6f7d0d94f726a28428000d4f4b36cb99d2f374e788882dec883073&"
      },
      "thumbnail": {
        "url": "https://cdn.discordapp.com/attachments/1254952670867755020/1254967598420987954/39a6ce949cdecf26ace86ee42ecc72d5.png?ex=667c13e7&is=667ac267&hm=43ef162b5b6f7d0d94f726a28428000d4f4b36cb99d2f374e788882dec883073&"
      },
      "fields": [],
      "color": 0xADD8E6
    }
  ],

    )
    except Exception as s:
       print(f"{lb}[!]{Fore.RED} Error: Something went wrong while sending the webhook request. Exception: {s} | DSV: Make sure you have a valid webhook URL")
   else:
      return
def opt1func(v1,v2):
   for i in range(v1):
    name = get_names(int(v2))
    validate_names(1,name)
    time.sleep(Delay)
   checkavail()
   print(f"\n{lb}[=]{y} Done. {y}{len(available_usernames)}{y} Available usernames, are saved in the following file: '{av_list}' .")
   exit()
def get_names(length: int) ->str:
   return ''.join(random.sample(string_0 + digits_0 + punctuation_0, length))
# Source of this class: https://github.com/10mohi6/discord-webhook-python/blob/master/discordwebhook/discordwebhook.py
class Discord:
    def __init__(self, *, url):
        self.url = url
    def post(
        self,
        *,
        content=None,
        username=None,
        avatar_url=None,
        tts=False,
        file=None,
        embeds=None,
        allowed_mentions=None
    ):
        if content is None and file is None and embeds is None:
            raise ValueError("required one of content, file, embeds")
        data = {}
        if content is not None:
            data["content"] = content
        if username is not None:
            data["username"] = username
        if avatar_url is not None:
            data["avatar_url"] = avatar_url
        data["tts"] = tts
        if embeds is not None:
            data["embeds"] = embeds
        if allowed_mentions is not None:
            data["allowed_mentions"] = allowed_mentions
        if file is not None:
            return requests.post(
                self.url, {"payload_json": json.dumps(data)}, files=file
            )
        else:
            return requests.post(
                self.url, json.dumps(data), headers={"Content-Type": "application/json"}
            )
if __name__ == "__main__":
    main()
