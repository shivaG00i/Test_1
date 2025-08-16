'''

 Array & String Reversal Problem –
Family Love Pairs

Problem Statement
In a family, there are several love pairs that represent strong emotional bonds:
● Mother ↔ Son
● Father ↔ Daughter
● Brother ↔ Sister
● GrandFather ↔ GrandSon
● GrandMother ↔ GrandDaughter

The family members are stored in a linear array (list of names) in random order.
Example:
["Son", "Father", "Mother", "Daughter", "GrandSon", "GrandFather",
"Sister", "Brother", "GrandMother", "GrandDaughter"]

The goal is to rearrange (reverse/group) the array such that love pairs are placed next to
each other.
For each pair:
1. Find the two members in the array.
2. Place them adjacent in the correct emotional order (e.g., Mother before Son, Father
before Daughter).
3. Return the rearranged array.
Input
● An array of strings family_members[] of size n.
● Each member belongs to exactly one love pair.
Output
● A new array where members are grouped as pairs in love order.

Example
Input
["Son", "Father", "Mother", "Daughter", "GrandSon", "GrandFather",
"Sister", "Brother", "GrandMother", "GrandDaughter"]
Output
["Mother", "Son", "Father", "Daughter", "Brother", "Sister",
"GrandFather", "GrandSon", "GrandMother", "GrandDaughter"]

'''

love_pairs = ["Son", "Father", "Mother", "Daughter", "GrandSon", "GrandFather",
              "Sister", "Brother", "GrandMother", "GrandDaughter"]


mapping = {
    "Mother": "Son",
    "Father": "Daughter",
    "Brother": "Sister",
    "GrandFather": "GrandSon",
    "GrandMother": "GrandDaughter"
}


output = []
for key, value in mapping.items():
    output.append(key)
    output.append(value)

print(output)
