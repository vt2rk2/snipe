from colorama import init, Fore
import os
import requests, random, colorama, time ,sys , fade 
import threading
import json
import subprocess
r = Fore.RED
b = Fore.LIGHTBLUE_EX
lb = Fore.LIGHTBLACK_EX
y = Fore.YELLOW
def print_logo():
    colorama.deinit()
    for char in loggo:
        # time.sleep(0.001)
        sys.stdout.write(char)
        sys.stdout.flush()
loggo = fade.fire(f""" 

                                                                                  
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
                                                                
                                                      {lb}   Author : {r}Fa.
                                                      {lb}    Fai Store{r}
{r}╔═══        User Sniper V1        ═══╗
{r}║                                    ║ 

{r}          ({lb}01{r}) {lb}> User Sniper 
{r}          ({lb}02{r}) {lb}> User Generator 
{b}          ({lb}03{b}) {lb}>{b} Change theme
   
{r}║                                    ║
{r}╚═══                              ═══╝ 
    """)
def print_logo2():
    colorama.deinit()
    for char in loggo2:
        # time.sleep(0.001)
        sys.stdout.write(char)
        sys.stdout.flush()
loggo2 = fade.water(f""" 

                                                                                  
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
                                                                
                                                      {lb}   Author : {b}Fa.
                                                      {lb}    Fai Store{r}
{b}╔═══        User Sniper V1        ═══╗
{b}║                                    ║ 

{b}          ({lb}01{b}) {lb}> User Sniper 
{b}          ({lb}02{b}) {lb}> User Generator 
{r}          ({lb}03{r}) {lb}>{r} Change theme
   
{b}║                                    ║
{b}╚═══                              ═══╝ 
    """)
def cls2():
    os.system('cls' if os.name == 'nt' else 'clear')
def usersniper():
    subprocess.run(['python', 'dsv.py'])
def usergen():
    subprocess.run(['python', 'UsernameGen.py'])
def main():
    cls2()
    print_logo()
    
    
    # choice = input(f"{lb}[{r}XS4{lb}]:> {r}")
    choice = input(f"{r}┌──<@User Sniper V2>─[~]\n└──╼ $ {Fore.LIGHTBLACK_EX}:> {y}")
    
    if choice == '1':
        cls2()
        usersniper()
    if choice == '2':
        cls2()
        usergen()
    if choice == '3':
        cls2()
        main2()
    else:
        print(f"{r}Invalid choice.")
        main();
def main2():
    cls2()
    print_logo2()
    
    
    choice2 = input(f"{b}┌──<@User Sniper V2>─[~]\n└──╼ $ {Fore.LIGHTBLACK_EX}:> {y}")
    # choice2 = input(f"{lb}[{b}XS4{lb}]:> {b}")
    
    if choice2 == '1':
        cls2()
        usersniper()
    if choice2 == '2':
        cls2()
        usergen()
    if choice2 == '3':
        cls2()
        main()
    else:
        print(f"{b}Invalid choice.")
        main2();

if __name__ == '__main__':
    main()
    
