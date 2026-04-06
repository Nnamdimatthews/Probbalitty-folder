def find_prob(a, b):
    
    prob_a_yes = 0.2
    prob_a_no = 0.8

    cond = {
        1: {1: 0.85, 2: 0.15},   # a = Yes
        2: {1: 0.02, 2: 0.98}    # a = No
    }

    if a not in cond or b not in cond[a]:
        print("Invalid choice")
        return

    prob_a = prob_a_yes if a == 1 else prob_a_no
    prob_b_given_a = cond[a][b]
    prob_a_and_b = prob_a * prob_b_given_a

    print("Probability of b given a:", prob_b_given_a)
    print("Probability of both events occurring:", prob_a_and_b)


print("Let's calculate probability. Please enter choices for the events...")

print("Person has strep throat? \n 1. Yes \n 2. No")
a = int(input("Enter your choice (1/2): "))

print("Person has tested positive? \n 1. Yes \n 2. No")
b = int(input("Enter your choice (1/2): "))

find_prob(a, b)