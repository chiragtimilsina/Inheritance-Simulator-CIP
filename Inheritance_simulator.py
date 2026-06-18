print("-------INHERITANCE SIMULATOR-------")

def monohybrid_cross(allele_father, allele_mother):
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
    if allele_father == "AABB" and allele_mother == "AABB":
        return "100% AABB"
    elif (allele_father == "AABB" and allele_mother == "AaBb") or (allele_father == "AaBb" and allele_mother == "AABB"):
        return "50% AABB, 50% AaBb"
    elif (allele_father == "AABB" and allele_mother == "aabb") or (allele_father == "aabb" and allele_mother == "AABB"):
        return "100% AaBb"
    elif allele_father == "AaBb" and allele_mother == "AaBb":
        return "25% AABB, 50% AaBb, 25% aabb"
    elif (allele_father == "AaBb" and allele_mother == "aabb") or (allele_father == "aabb" and allele_mother == "AaBb"):
        return "50% AaBb, 50% aabb"
    elif allele_father == "aabb" and allele_mother == "aabb":
        return "100% aabb"
    else:
        return "Invalid input"

allele_father = input("Enter the alleles of the father: ")
allele_mother = input("Enter the alleles of the mother: ")

pattern = input("Enter the inheritance pattern (monohybrid/dihybrid): ")
if pattern == "monohybrid":
    monohybrid_cross(allele_father, allele_mother)
    print(monohybrid_cross(allele_father, allele_mother))
elif pattern == "dihybrid":
    dihybrid_cross(allele_father, allele_mother)
    print(dihybrid_cross(allele_father, allele_mother))
else:
    print("Invalid inheritance pattern")



