first_name = "Muscab" # global scope



def move(steps):
    print("the number of steps are ",steps)
    last_name = "Omer" # local scope
    print("bye!",first_name)

move(2)
move(5)
move(9)
print(last_name)