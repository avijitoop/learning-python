# Nested List traversal using for loop
Bazarer_list = [["alu", 50], ["Piyaj", 30], ["Dim", 100], ["Murgi", 200], ["Dudh", 50,"Milk"]]
for item in Bazarer_list:
    for ChotoBazarer_list in item:
        print(ChotoBazarer_list)
    