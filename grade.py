

def grade_computation(score: float) -> float:
    gradeDictionary = {
        1.0: (97, 100),
        1.25: (94, 96.99),
        1.5: (91, 93.99),
        1.75: (88, 90.99),
        2.0: (85, 87.99),
        2.25: (82, 84.99),
        2.5: (79, 81.99),
        2.75: (76, 78.99),
        3.0: (75, 75.99)
    }
    
    for grade, (min, max) in gradeDictionary.items():
        if min <= round(score, 2) <= max:
            return grade
    return 5.0

while True:
    try: 
        usr_input = float(input("Enter Raw Grade: "))
        if(usr_input <= 0 or usr_input > 100):
            print("Invalid Grade")
        else:
            print(f"Final Grade: {grade_computation(usr_input)}")
            break
    except ValueError:
        print("Value Error")