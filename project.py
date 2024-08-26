
import random
import csv
import time
import math
from pyfiglet import Figlet
import threading
import re
import os

def print_figlet(text,f):
    figlet = Figlet()
    figlet.setFont(font=f)
    print(figlet.renderText(text))



def begin_msg(b):
    if b:
        print_figlet("\t\t\t\tWelcome to The Quozz !!!!!",'big')
        print("In this game, you will have to guess the movie from a quote.\n")
        print("Before beginning, you can choose the number of questions you want to answer and the time you need between each question. Note that the more time you got to think, the less points you will win ...\n")
        print("\n\t\t\t\t\t\tLet's start!\n")

def get_parameters():
    while True :
        try:
            round = int(input("How many questions do you want to answer?\n\n"))
            temps = int(input("\nBefore beginning, how much time would you need between the questions? \nEnter 0 for no time, 5 for 5 seconds, 10 for 10 seconds and so on...\n\n"))
            if round<=0:
                print("You need to answer at least one question... ")
                raise ValueError
            if temps<0:
                print("The time is set to zero... ")
                temps = 0
            return round,temps
        except (ValueError,TypeError):
            print("\t\t\t\t\t\tPlease enter a valid number for the number of questions and the time between each question...\n\n")
            pass


def bareme():
    popularity = []
    try:
        with open("final_dataset.csv", newline='',encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                row = list(row.values())
                popularity.append(float(row[1]))
            popularity.sort()
            return popularity
    except FileNotFoundError:
        print("There is an error with the file, please check that you have the file 'final_dataset.csv' in the same directory as the game file,, please press Ctrl+D to exit the game and try again.")
    except Exception as e:
        print(f"An unexcepted error occured: {e}, please press Ctrl+D to exit the game and try again while creating the bareme")

def get_point(pop,popularity):
    try:
        if pop>popularity[len(popularity)//2]:
            return 5,'easy'
        elif pop>popularity[len(popularity)//4]:
            return 10,'medium'
        elif pop>popularity[len(popularity)//8]:
            return 15,'hard'
        elif pop>popularity[len(popularity)//20]:
            return 20,'very hard'
        else:
            return 30,'extremely hard'
    except IndexError:
        print("Problem to load the popularity of the movies, please check that the file 'final_dataset.csv' is in the same directory as the game file, please press Ctrl+D to exit the game and try again")
    except Exception as e:
        print(f"An unecxepted error occured: {e}, please press Ctrl+D to exit the game and try again while generating the point")
    return None

def get_line(csv_file,n):
    try:
        if n<0:
            raise Exception
        if not os.path.isfile(csv_file):
            raise FileNotFoundError
        with open(csv_file, newline='',encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for i,row in enumerate(reader):
                if i==n:
                    return list(row.values())
    except FileNotFoundError:
        print("There is a problem to generate a quote ... make sure you have the right dataset file in the same directory as the game file, please press Ctrl+D to exit the game and try again.")
    except Exception as e:
        print(f"An error occured: {e}, please press Ctrl+D to exit the game and try again while generating a quote.")
    return None




def get_data(file):
    step = random.randint(1,530) #there are 529 quotes
    if randomline := get_line(file,step):
        title = randomline[0]
        popularity = randomline[1]
        release_date = randomline[2].split("-")[0] #we only take the year
        overview = randomline[3]
        quote = randomline[4]
        return title, float(popularity), release_date, overview, quote
    else:
        return None

def get_hint(release_date,overview,error_row):
    if error_row == 0: pass
    elif error_row%2==0 and error_row%5==0:
        print(f"\nHINT: Here is a little hint:\n\nThe film was released in {release_date}\n")
        print(f"HINT: The overview of the movie: {overview}\n")
    elif error_row%2==0:
        print(f"\nHINT: Here is a little hint:\n\nThe film was released in {release_date}\n")
    elif error_row%5==0:
        print(f"\nHINT: The overview of the movie: {overview}\n")

#threading section :

answer = ""

def get_user_input(input_event, timeout_event):
    try:
        global answer
        answer = input()
        if not timeout_event.is_set():
            input_event.set()
    except (EOFError,KeyboardInterrupt):
        return

def timeout_function(timeout, timeout_event):
    try:
        time.sleep(timeout)
        timeout_event.set()
    except (EOFError,KeyboardInterrupt):
        return


def ask_question(temps,error_row,nb):
    global answer
    global pop_data
    try:
        title,popularity,release_date,overview,quote = get_data('final_dataset.csv')
        point, difficulty = get_point(popularity,pop_data)
        point = math.ceil(point/(temps+10**-10))*10                    #10**-10 is used to avoid division by 0
        print_figlet(f"\t Question {nb} ",'small')
        print(f"From which movie is this quote from?\t\t\t(Difficulty: {difficulty})")
        print(f'\n-> "{quote}"\n')
        get_hint(release_date,overview,error_row)
        
        #we establish two threads which means two parallel excutions of codes
        input_event = threading.Event()
        timeout_event = threading.Event()

        #start the thread to get the user input
        input_thread = threading.Thread(target=get_user_input,args=(input_event,timeout_event))
        input_thread.start()
        #start the thread to establish the timeout
        timer_thread = threading.Thread(target=timeout_function,args=(temps,timeout_event))
        timer_thread.start()


        if input_event.wait(temps):
            input_thread.join()
            # timer_thread.join() if we let this line we have to wait until the time its over at each question
            return title,popularity,release_date,overview,quote, point
        else:
            print(f"Time Out!\n")
            print("Press enter to see the title ...")
            answer = ""

        input_thread.join()
        timer_thread.join()

        return title,popularity,release_date,overview,quote, point
    except (TypeError,Exception):
        print("There is a problem to ask the question or to retrieve your answer , please press Ctrl+D or Ctrl+C to exit the game and try again.")

pop_data = bareme() #to avoid reloading the data everytime


def game(bouleen):
    global pop_data
    begin_msg(bouleen)
    result = 0
    total_points_winable = 0
    if not pop_data:
        print("There is a problem to load the popularity for the movies... , verify you have the file 'final_dataset.csv' in the same directory as the game file, and please press Ctrl+D to exit the game and try again.")
        return
    error_row = 0
    rounds,temps = get_parameters()
    for i in range(rounds):
        title,_,release_date,overview,_, point = ask_question(temps,error_row,i+1)
        total_points_winable+=point
        pattern = rf'(The film is ?:?|The movie is ?:?|This is ?:?)? ?{title}'
        if bool(re.search(pattern, answer.strip(),flags = re.IGNORECASE)):
            print("\nGood job ! You found the right answer!\n")
            print(f"You won {point} points for this question!\n")
            print("------------------------------------------------------------------------------------------------------")
            error_row = 0
            result+=point
        else:
            error_row += 1
            print(f"The right answer was '{title}'\n")
            print("------------------------------------------------------------------------------------------------------")

    print("End of the game!\n")
    print(f"You won a total of {result} points out of {total_points_winable}\n")
    print("Thank you for playing! I hope you will come to play sooner!\n")
    rebegin = input("\tDo you want to play again?(yes/no)\n").lower().strip()
    if rebegin=="yes":
        game(False)



def main():
    try:
        game(True)
        print_figlet("Goodbye! I Hope you enjoyed the game!","big")
    except(KeyboardInterrupt,EOFError):
        print("You left the game!")
    except Exception as e:
        print(f"An unexcepted error has occured: {e}, please restart the game, if the problem persists, please contact the developer.")


if __name__ == "__main__":
    main()



