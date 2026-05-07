import os
import random
import string
from colorama import init, Fore
c = Fore.RED
y = Fore.YELLOW
b = Fore.LIGHTBLACK_EX
# Initialize colorama
init(autoreset=True)
import subprocess
def mainmenu():
    subprocess.run(['python', 'main.py'])
def load_generated_words(filename):
    try:
        with open(filename, 'r') as file:
            return set(file.read().splitlines())
    except FileNotFoundError:
        return set()

def save_generated_words(filename, generated_words):
    with open(filename, 'w') as file:
        file.write('\n'.join(generated_words))

def generate_specific_count_words(count, length, choice, filename="generated_words"):
    generated_words = load_generated_words(filename)
    words = []
    while len(words) < count:
        if choice == '1':
            num_part = ''.join(str(random.randint(0, 9)) for _ in range(length - 2))
            decimal_part = str(random.randint(0, 9))
            dot_index = random.randint(1, len(num_part))  # Random index to insert the dot
            word = num_part[:dot_index] + '.' + num_part[dot_index:] + decimal_part
        elif choice == '2':
            num_part = str(random.randint(1, 9))
            letter_part = ''.join(random.choice(string.ascii_lowercase) for _ in range(length - 2))
            word = num_part + letter_part + '.'
        elif choice == '3':
            word = ''.join(random.choice(string.ascii_lowercase + string.digits) for _ in range(length - 1)) + '.'
        else:
            print(Fore.RED + "Invalid choice.")
            return
        
        if word not in generated_words:
            words.append(word)
            generated_words.add(word)
    save_generated_words(filename, generated_words)
    return words

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_logo():
    print(f""" 
{c}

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
                                                                
                                        {b}   Author : {c}Fa.
                                        {b}    Fai Store{c}

{c}╔═══      User Generator V2       ═══╗
{c}║                                    ║ 

{c} ({b}01{c}) {b}> Generate usernames like :> 50.5 
{c} ({b}02{c}) {b}> Generate usernames like :> 2ah.   
{c} ({b}03{c}) {b}> Generate usernames like :> random.     
{c} ({b}04{c}) {b}> Back To Main Menu    

{c}║                                    ║
{c}╚═══                              ═══╝ 
    """)
def main():
    clear_screen()
    print_logo()

    choice = input(f"{c}┌──<@UserGenerator>─[~]\n└──╼ $ {b}:> {y}")
    if choice in ('1', '2', '3'):
        length = int(input(f"{c}Enter the length of each word or letters: "))
        count = int(input(f"{c}Enter the number of random words you want: "))
        random_words = generate_specific_count_words(count, length, choice)
    elif choice == '4':
        mainmenu()
    else:
        print(Fore.RED + "Invalid choice.")
        return

    filename = "usernames.txt"
    with open(filename, "w") as file:
        file.write("")  # Clearing the file content

    with open(filename, "a") as file:
        for word in random_words:
            file.write(word + '\n')

    print(Fore.MAGENTA + f"Generated random words and saved in '{filename}'")
    input("Press Enter ..")
    mainmenu()

if __name__ == "__main__":
    main()
