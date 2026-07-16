questionss = [
    ["What is the capital of India?", "Delhi", "Mumbai", "Chennai", "Kolkata", 1],
    ["Which planet is known as the Red Planet?", "Earth", "Mars", "Jupiter", "Venus", 2],
    ["Who wrote 'Romeo and Juliet'?", "William Shakespeare", "Charles Dickens", "Jane Austen", "Mark Twain", 1],
    ["What is the largest ocean on Earth?", "Atlantic Ocean", "Indian Ocean", "Pacific Ocean", "Arctic Ocean", 3],
    ["Which programming language is primarily used for data science?", "Python", "HTML", "CSS", "SQL", 1],
    ["What is the chemical symbol for Gold?", "Ag", "Au", "Fe", "Pb", 2],
    ["How many continents are there on Earth?", "5", "6", "7", "8", 3],
    ["Which gas do plants absorb from the atmosphere?", "Oxygen", "Hydrogen", "Carbon Dioxide", "Nitrogen", 3],
    ["Who painted the Mona Lisa?", "Vincent van Gogh", "Leonardo da Vinci", "Pablo Picasso", "Michelangelo", 2],
    ["What is the square root of 144?", "10", "11", "12", "13", 3]
]
i = 0
prizes = [10,20,30,40,50,60,70,80,90,100]
for questions in questionss:
    print(questions[0])
    print("A.", questions[1])
    print("B.", questions[2])
    print("C.", questions[3])
    print("D.", questions[4])

    a = int(input("Enter your Answer:\n 1 for A:\n 2 for B:\n 3 for C:\n 4 for D:\n So, What's Your Answer?: "))
    if (questions[5]==a):
        print("Correct Answer")
    else:
        print("You LOST!!!- Try again Next Time, The answer was", questions[questions[5]])
        break
    
    print("You WON", prizes[i], "Million Rupees")
    i += 1