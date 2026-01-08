import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

# let_list = []
# for x in range(1, (nr_letters + 1)):
#     let_list.append(random.choice(letters))
#     x += 1
# print(let_list)

let_list = []
sym_list = []
num_list = []
for x in range(1,(nr_letters + 1)):
    let_list.append(random.choice(letters))
    x += 1
for y in range(1,(nr_symbols + 1)):
    sym_list.append(random.choice(symbols))
    y += 1
    x += 1
for z in range(1,(nr_numbers + 1)):
    num_list.append(random.choice(numbers))
    z += 1
final_list = let_list + sym_list + num_list
# print(final_list) --> this was just a check
random.shuffle(final_list)
mixed_list = final_list
# print(''.join(mixed_list))
print(f"your password is {''.join(mixed_list)}")