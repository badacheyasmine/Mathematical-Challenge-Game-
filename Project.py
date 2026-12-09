import random

def generate_question(level):
    if level == "1":
        a=random.randint(1,10)
        b=random.randint(1,10)
    elif level == "2":
        a=random.randint(10,50)
        b=random.randint(1,25)
    else:
        a=random.randint(20,100)
        b=random.randint(5,50)

    operator=random.choice(["+","-","*"])
    if operator=="+":
        answer= a + b
    elif operator=="-":
        answer= a-b
    else:
        answer=a*b

    question_text=f"{a}{operator}{b}"
    return question_text,answer

def get_valid_int(prompt,minval=None,maxval=None):
    while True:
        user_input=input(prompt).strip()
        try:
          value=(int(user_input))
          if minval is not None and value < minval:
              print(f"Please Can You Enter number biger than or equal {minval}")
          if maxval is not None and value > maxval:
              print(f"Please Can You Enter number less than or equal {maxval}")
          return value
        except ValueError:
            print("INVALID,Please Enter Correct Number!")

def play_game():

    print("** Mathematical Challenge Game **")

    while True:
        print("Choise The Level ! \n")
        print("1_Esay (1 To 10)")
        print("2_Medium (Up to 50)")
        print("3_Hard (Up to 100)")

        level=input("Enter level(1,2 or 3) :\n").strip()
        while level not in ["1","2","3"]:
            print("INVALIBLE!")
            level=input("Enter level (1,2 or 3) :\n").strip()

        num_question=get_valid_int("How Many Quetion? \n",1,20)
        Score=0
        Streak =0
        best_strek=0
        for i in range(1,num_question+1):
            question_text,correct_answer=generate_question(level)
            user_answer=get_valid_int(f"question{i}",{num_question},{question_text})

            if user_answer == correct_answer:
                Score+=1
                Streak+=1
                if Streak > best_strek:
                    best_strek=Streak
                    print(f"Correct_answer! Your Score is {Score}")
            else:
                Streak=0
                print(f"Incoreect_answer! The answer coreect is {correct_answer}")
        print("GAME OVER!")
        print(f"Final Score:{Score} From{num_question}")
        print(f"Best_Streak:{best_strek}")
        percentage=(Score/num_question)*100
        if percentage>=80:
            print("Excelent!")
        elif percentage>=50:
            print("Good!")
        else:
            print("Not_Bad!")



play_game()