from analyze import analyze_protein

def translation(org,mut): 

    org_protein, org_start_found, org_stop, org_stoppos = translate(org)
    if org_start_found:
        print("Start codon found. starting translation for original sequence.")
        print("\n original protein is: ",org_protein)
        if org_stop:
            print("Stop codon found, stopping the translation for original sequence.")
    else:
        print("Start codon not found for original sequence.")
    

    mut_protein, mut_start_found, mut_stop, mut_stoppos = translate(mut)
    if mut_start_found:
        print("Start codon found. starting translation for mutated sequence.")
        print("\n mutated protein is: ",mut_protein)
        if mut_stop:
            print("Stop codon found, stopping the translation for mutated sequence.")
    else:
        print("Start codon not found for mutated sequence.")
    a = input("Do want to analyze the protein, and generate a report? (1 for yes 0 for no): ")
    if a == "1":
        analyze_protein(org_protein, mut_protein, org_stoppos, mut_stoppos)
    elif a == "0":
        return None
    else:
        print("Invalid input.")
    return org_stoppos, mut_stoppos

def translate(org):
    dictionary_codons = {"ATG": "Methionine",
                        "TAA": "Stop",
                        "TAG": "Stop",
                        "TGA": "Stop",

                        "TTT": "Phenylalanine",
                        "TTC": "Phenylalanine",

                        "TTA": "Leucine",
                        "TTG": "Leucine",
                        "CTT": "Leucine",
                        "CTC": "Leucine",
                        "CTA": "Leucine",
                        "CTG": "Leucine",

                        "ATT": "Isoleucine",
                        "ATC": "Isoleucine",
                        "ATA": "Isoleucine",

                        "GTT": "Valine",
                        "GTC": "Valine",
                        "GTA": "Valine",
                        "GTG": "Valine",

                        "TCT": "Serine",
                        "TCC": "Serine",
                        "TCA": "Serine",
                        "TCG": "Serine",
                        "AGT": "Serine",
                        "AGC": "Serine",

                        "CCT": "Proline",
                        "CCC": "Proline",
                        "CCA": "Proline",
                        "CCG": "Proline",

                        "ACT": "Threonine",
                        "ACC": "Threonine",
                        "ACA": "Threonine",
                        "ACG": "Threonine",

                        "GCT": "Alanine",
                        "GCC": "Alanine",
                        "GCA": "Alanine",
                        "GCG": "Alanine",

                        "TAT": "Tyrosine",
                        "TAC": "Tyrosine",

                        "CAT": "Histidine",
                        "CAC": "Histidine",

                        "CAA": "Glutamine",
                        "CAG": "Glutamine",

                        "AAT": "Asparagine",
                        "AAC": "Asparagine",

                        "AAA": "Lysine",
                        "AAG": "Lysine",

                        "GAT": "Aspartic Acid",
                        "GAC": "Aspartic Acid",

                        "GAA": "Glutamic Acid",
                        "GAG": "Glutamic Acid",

                        "TGT": "Cysteine",
                        "TGC": "Cysteine",

                        "TGG": "Tryptophan",

                        "CGT": "Arginine",
                        "CGC": "Arginine",
                        "CGA": "Arginine",
                        "CGG": "Arginine",
                        "AGA": "Arginine",
                        "AGG": "Arginine",

                        "GGT": "Glycine",
                        "GGC": "Glycine",
                        "GGA": "Glycine",
                        "GGG": "Glycine"
                        }
    
    translated_seq = []
    start_pos = 0
    start = False
    stop = False
    stop_pos = -1
    for i in range(0, len(org)-3+1):
        split = org[i : i + 3]
        if split == "ATG":
            start = True
            #print("Start codon found for original sequence.")
            start_pos = i
            break
    if start:
        for i in range(start_pos, len(org)-3 + 1, 3):
            split = org[i : i + 3]
            h = dictionary_codons.get(split)
            if split == "TAA" or split == "TAG" or split == "TGA":
                stop = True
                stop_pos = i
                #print("Stop codon found ending the translation for original sequence.")
                break
            else:
                translated_seq.append(h)
        #print("The translated amino acid sequence for original sequence is: ",translated_org)
    return translated_seq, start, stop, stop_pos
