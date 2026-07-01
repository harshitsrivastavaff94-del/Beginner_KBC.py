questions = [
    {
    "Ques":"What is the capital of India?",
    "Option":["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"], 
    "Answer":"B"
    },
    {
    "Ques":"Which planet is known as the Red Planet?",
    "Option":["A. Venus", "B. Jupiter", "C. Mars", "D. Saturn"], 
    "Answer":"C"
    },
    {
    "Ques":"Who is known as the Father of the Nation in India?",
    "Option":["A. Jawaharlal Nehru", "B. Mahatma Gandhi", "C. Sardar Patel", "D. Subhas Bose"], 
    "Answer":"B"
    },
    {
    "Ques":"How many continents are there on Earth?",
    "Option":["A. 5", "B. 6", "C. 7", "D. 8"], 
    "Answer":"C"
    },
    {
    "Ques":"Which is the largest ocean in the world?",
    "Option":["A. Atlantic", "B. Pacific", "C. Indian", "D. Arctic"],
    "Answer":"B"
    },
    {
    "Ques":"Who wrote the Indian National Anthem?",
    "Option":["A. Bankim Chandra", "B. Rabindranath Tagore", "C. Premchand", "D. Sarojini Naidu"],
    "Answer":"B"
    },
    {
    "Ques":"What is the national animal of India?",
    "Option":["A. Lion", "B. Elephant", "C. Tiger", "D. Leopard"],
    "Answer":"C"
    },
    {
    "Ques":"Which gas do plants absorb from the atmosphere?",
    "Option":["A. Oxygen", "B. Nitrogen", "C. Hydrogen", "D. Carbon Dioxide"],
    "Answer": "D"
    },
    {
    "Ques":"How many players are there in a cricket team?",
    "Option":["A. 9", "B. 10", "C. 11", "D. 12"], 
    "Answer":"C"
    },
    {
    "Ques":"Which is the smallest prime number?",
    "Option":["A. 0", "B. 1", "C. 2", "D. 3"],
    "Answer": "C"
    },
    {
    "Ques":"Who was the first President of India?",
    "Option":["A. Rajendra Prasad", "B. Nehru", "C. Abdul Kalam", "D. Radhakrishnan"],
    "Answer":"A"
    },
    {
    "Ques":"Which river is known as the Ganga of the South?",
    "Option":["A. Krishna", "B. Kaveri", "C. Godavari", "D. Narmada"], 
    "Answer":"C"
    },
    {
    "Ques":"Which is the largest desert in the world?",
    "Option":["A. Sahara", "B. Gobi", "C. Thar", "D. Kalahari"], 
    "Answer":"A"
    },
    {
    "Ques":"Who invented the telephone?",
    "Option":["A. Edison", "B. Newton", "C. Alexander Graham Bell", "D. Tesla"],
    "Answer":"C"
    },
    {
    "Ques":"Which country is known as the Land of the Rising Sun?",
    "Option":["A. China", "B. Japan", "C. Thailand", "D. Korea"],
    "Answer":"B"
    },
]   

prize_money=[1000,3000,5000,10000,20000,45000,60000,80000,100000,500000,1500000,3500000,5000000,8000000,10000000]

print("NAMASKAR ! USER MAI ADMIN KON BANEGA CAROR PATI SE AAPKA SWAGAT KARTA HU . ")

for i in range(len(questions)):
    print(questions[i]["Ques"])
    for Option in questions[i]["Option"]:
        print(Option)
    
    Answer=input("Enter your answer(A/B/C/D):").upper()
    if(Answer==questions[i]["Answer"]):
        print("Correct")
    else:
        print("Incorrect")
        break 
    print("CONGRATULATIONS!,Player you won",prize_money[i])

print("Game Over !, Thanks for playing try better next time")
