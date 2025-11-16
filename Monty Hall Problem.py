import random
go = 0
success_after_changing_decision = 0
failure_after_changing_decision = 0
while go < 100000:
    gates = ["first gate", "second gate", "third gate"]
    indexes = [0, 1, 2]


    random_right_choice_index = random.randint(0,len(gates)-1)
    right_gate = gates[random_right_choice_index]

    user_choice_index =random.choice(indexes)
    user_choice_gate = gates[user_choice_index]

    if user_choice_index == random_right_choice_index:
        indexes.remove(random_right_choice_index)
    else :
        indexes.remove(user_choice_index)
        indexes.remove(random_right_choice_index)

    removed_index = random.choice(indexes)
    removed_gate =gates[removed_index]
    gates.remove(removed_gate)

    if(user_choice_gate ==  right_gate):
        failure_after_changing_decision+=1
    else:
        success_after_changing_decision+=1
    go+=1
    print(go)

print("failure after changing", success_after_changing_decision)
print("success after changing", failure_after_changing_decision)