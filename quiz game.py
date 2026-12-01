ques = []
q1 = {"question":"What is the Capital of India?","options":["A:Delhi","B:Mumbai","C:Kolkata","D:Bangalore"],"answer":"A"}
q2 = {"question":"Which is the longest river in India","options":["A:Kaveri","B:Yamuna","C:Ganga","D:Narmada"],"answer":"C"}
q3 ={"question":"Which is the oldest mountain in India","options":["A:Mt. Everest", "B:Aravali","C:Nilgiri","D:Kanchanjenga" ],"answer":"B"}
q4 = {"question":"which city is called as Manchester of India","options":["A:Bangalore","B:Delhi","C:Mumbai","D:Ahemdabad"],"answer":"D"}
q5 = {"question":"which city is called as Sports Capital of India","options":["A:Odisha","B:Delhi","C:Mumbai","D:Ahemdabad"],"answer":"A"}
ques.append(q1)
ques.append(q2)
ques.append(q3)
ques.append(q4)
ques.append(q5)

def display_questions(ques):
    score=0
    for i in ques:
        print(i['question'])
        for j in i['options']:
            print(j)
        print()
        user_answer = input("enter answer:").upper()
        if user_answer == i['answer']:
            print()
            print("correct")
            score = score+1
        else:
            print("incorrect")
        print()
    return score
score = display_questions(ques)

def display_result(score):
    result = score/len(ques)*100
    print("total score",score,"/",len(ques))
    print("total Questions:",len(ques))
    print("correct answers:",score)
    print("Wrong answers:",len(ques)-score)
    print("Percentage:",result,"%")
display_result(score)

