from question_model import QuestionModel
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for question in question_data:
    new_question = QuestionModel(question["text"], question["answer"])
    question_bank.append(new_question)

# for i in range(0,len(question_bank)):
#         answer=input(question_bank[i].text)

#         if answer=="yes" and question_bank[i].answer=="True":
#             print("Correct!")
#         elif answer=="no" and question_bank[i].answer=="False":
#             print("Correct!")
#         else:
#             print("False")
game=True
quiz = QuizBrain(question_bank)

while game:
     answer=quiz.next_question()
     check=quiz.check_answer(answer)
     print("\n"*2)
     if check == False:
           game=False
  
 