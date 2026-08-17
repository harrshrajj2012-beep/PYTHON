name = input("enter ur name: ")
if not name.isalpha() :
    print("invalid name (only first name needed!)")
else:
    NO_of_people = int(input("enter the number of people: "))
    NO_of_children = int(input("enter the number of children (youger than the age of 12: ) "))
    NO_of_teenagers = int(input("enter the number of teenagers (12-18): "))
    NO_of_adult = int(input("enter the number of adults (18-60): "))
    NO_of_senior_citizens = int(input("enter the number of senior citizens(60+): "))

    if NO_of_people == NO_of_teenagers + NO_of_adult + NO_of_children + NO_of_senior_citizens :
        print("free to proceed")
        cost_for_children = 50 * NO_of_children
        cost_for_teenagers = 60 * NO_of_teenagers
        cost_for_adults = 80 * NO_of_adult
        cost_for_senior_citizens = 55 * NO_of_senior_citizens
        total_cost = cost_for_children + cost_for_adults + cost_for_teenagers + cost_for_senior_citizens
        print(f"Amount for children = 50 * NO of children = {cost_for_children} ")
        print(f"Amount for teenagers =  60 * NO of teenagers = {60 * NO_of_teenagers}")
        print(f"Amount for adults = 80 * NO of adult = {80 * NO_of_adult}")
        print(f"amount for senior citezins = 55 * NO of senior citizens = {55 * NO_of_senior_citizens}")
        print(f"your total bill will be : ${total_cost}")
    else: 
        print("enter correct number of people")
    
    
    

