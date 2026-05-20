
def analyze_protein(org,mut, org_stop, mut_stop):
    if not org and not mut:
        print("No proteins produced.")
    elif org == mut:
        print("Same proteins.\n")
        print("Silent mutation.")
    else:
        changes = 0
        smalles = min(len(org), len(mut))
        for i in range(smalles):
            if org[i] != mut[i]:
                changes += 1

        if org_stop > mut_stop:
            print("Nonsense mutation.")
        elif len(org) != len(mut):
            print("Frameshift mutation.")
        elif changes != 0:
            print("Missense mutation.")
