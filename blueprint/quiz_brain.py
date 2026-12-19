
class QuizBrain():
       
    def __init__(self,bank):
        self.question_number=0
        self.question_list=bank
        self.score=0  
    def next_question(self):
        question=self.question_list[self.question_number]
        answer=input(f"Q{self.question_number+1}: {self.question_list[self.question_number].text} (True/False) ").strip().lower()
        return answer
#create a method that prompts the user with the next question 

# create a method that checks the users answer whether it is true/false       
    def check_answer(self,answer):
       if answer=="true" and self.question_list[self.question_number].answer=="True":
        print("Correct!")
        self.score+=1
       elif answer=="false" and self.question_list[self.question_number].answer=="False":
            print("Correct!")
            self.score+=1
       else:
        print(f"False final score: {self.score}/{len(self.question_list)}")
        return False
       self.question_number+=1
       if self.question_number>=len(self.question_list):
          print(f" Final score:{self.score}/{len(self.question_list)}")
          return False
       return True    


