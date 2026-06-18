print("-------INHERITANCE SIMULATOR-------")

def monohybrid_cross(allele_father, allele_mother):
#the if conditions are accounting for all possible combinations for a monohybrid cross
    if allele_father == "AA" and allele_mother == "AA":
        return "100% AA"
    elif (allele_father == "AA" and allele_mother == "Aa") or (allele_father == "Aa" and allele_mother == "AA"):
        return "50% AA, 50% Aa"
    elif (allele_father == "AA" and allele_mother == "aa") or (allele_father == "aa" and allele_mother == "AA"):
        return "100% Aa"
    elif allele_father == "Aa" and allele_mother == "Aa":
        return "25% AA, 50% Aa, 25% aa"
    elif (allele_father == "Aa" and allele_mother == "aa") or (allele_father == "aa" and allele_mother == "Aa"):
        return "50% Aa, 50% aa"
    elif allele_father == "aa" and allele_mother == "aa":
        return "100% aa"
    else:
        return "Invalid input"

def dihybrid_cross(allele_father, allele_mother):
    pass

def codominance(allele_father, allele_mother):
    pass

def sex_linked(allele_father, allele_mother):
    pass

def epistasis(allele_father, allele_mother): 
    pass
    

allele_father = input("Enter the alleles of the father: ")
allele_mother = input("Enter the alleles of the mother: ")

pattern = input("Select inheritance type: 1. Monohybrid 2. Dihybrid 3. Codominance (e.g. ABO blood type) 4. Sex-linked (X-linked recessive) 5. Epistasis (enter 1, 2, 3 or 4) ")

if pattern == "1":
    monohybrid_cross(allele_father, allele_mother)
    print(monohybrid_cross(allele_father, allele_mother))

else:
    print("Invalid inheritance pattern")



