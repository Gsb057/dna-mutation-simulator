from translation import translation

def substitution(seq):
    position = input("Enter the position you want to change: (starting from 1): ")
    if position.isdigit():
        pos = int(position) - 1
    else:
        print("Invalid input. try again.")
        return   
    base = input("Enter the base you want to change with: ").upper()
    if base not in "AGTC" or int(position) > len(seq) or int(pos) < 0 :
        print("Invalid input please try again.")
    else:
        mut_seq = seq[:int(pos)] + base + seq[int(pos) + 1:]
        print(f"Original sequence is: {seq}")
        print(f"Mutated sequence is: {mut_seq}")
        print(f"Mutation summary: \n Substitution: \n Position: {position}\n {seq[int(pos)]} -> {base}")
        translation(seq,mut_seq)


def insertion(seq):
    position = input("Enter the position you want to change: (starting from 1): ")
    if position.isdigit():
        pos = int(position) - 1
    else:
        print("Invalid input. try again.")
        return 
    base = input("Enter the base you want to insert: ").upper()
    if base not in "AGTC" or int(position) > len(seq) or int(pos) < 0 :
        print("Invalid input please try again.")
    else:
        mut_seq = seq[:int(pos)] + base + seq[int(pos):]
        print(f"Original sequence is: {seq}")
        print(f"Mutated sequence is: {mut_seq}")
        print(f"Mutation summary: \n Insertion: \n Base {base} inserted at the position {position}")
        translation(seq,mut_seq)
        diff = abs(len(seq) - len(mut_seq))
        if (diff % 3) != 0:
            print("Frameshift mutation detected.")
       
def deletion(seq):
    position = input("Enter the position you want to change: (starting from 1): ")
    if position.isdigit():
        pos = int(position) - 1
    else:
        print("Invalid input. try again.")
        return 
    #base = input("Enter the base you want to insert: ").upper()
    if int(position) > len(seq) or int(pos) < 0 :
        print("Invalid input please try again.")
    else:
        mut_seq = seq[:int(pos)] + seq[int(pos) + 1:]
        print(f"Original sequence is: {seq}")
        print(f"Mutated sequence is: {mut_seq}")
        print(f"Mutation summary: \n Deletion: \n Position: {position}\n {seq[int(pos)]} is deleted.")
        translation(seq,mut_seq)
        diff = abs(len(seq) - len(mut_seq))
        if (diff % 3) != 0:
            print("Frameshift mutation detected.")