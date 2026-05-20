from mutation import substitution, insertion, deletion

seq = input("Enter the sequence you want to find mutation for: ").upper()
mut_type = input("Enter the mutation type:\n" \
"1 - substitution\n" \
"2 - insertion\n" \
"3 - deletion\n")
valid = True
for i in seq:
    if i not in "AGCT":
        valid = False
if not valid:
    print("Wrong dna sequence")
else:
    if mut_type == "1":
        substitution(seq)
    elif mut_type == "2":
        insertion(seq)
    elif mut_type == "3":
        deletion(seq)
    else:
        print("Invalid input")