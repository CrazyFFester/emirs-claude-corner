from itertools import product
names = ["красная", "жёлтая", "зелёная"]
for lit in range(3):
    says = [lit == 1, lit != 0, lit in (0, 2)]
    if sum(says) == 1:
        print("горит:", names[lit], "| правдивая табличка:", names[says.index(True)])
