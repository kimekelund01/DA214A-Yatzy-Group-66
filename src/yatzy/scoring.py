# the categories
cats = [
    "Ones",
    "Twos",
    "Threes",
    "Fours",
    "Fives",
    "Sixes",
    "One pair",
    "Two pairs",
    "Three of a kind",
    "Four of a kind",
    "Small straight",
    "Large straight",
    "Full house",
    "Chance",
    "Yatzy",
]


def score(c, d):  # noqa: C901
    # count the dice
    n = [0, 0, 0, 0, 0, 0, 0]
    for x in d:
        n[x] = n[x] + 1
    if c == "Ones":
        return n[1] * 1  # Remove * 1 since multiplying by 1 is redundant.
    elif c == "Twos":
        return n[2] * 2
    elif c == "Threes":
        return n[3] * 3
    elif c == "Fours":
        return n[4] * 4
    elif c == "Fives":
        return n[5] * 5
    elif c == "Sixes":
        return n[6] * 6
    elif c == "One pair":
        for v in range(1, 7):
            if n[v] >= 2:
                return v * 2
        return 0
    elif c == "Two pairs":
        p = []
        for v in range(1, 7):
            if n[v] >= 2:
                p.append(v)
            # Potential bug: 4 identical dice not allowed as two pairs in yatzy, edge case.
            if n[v] >= 4:
                p.append(v)
        if len(p) >= 2:
            return p[-1] * 2 + p[-2] * 2
        return 0
    elif c == "Three of a kind":
        for v in range(6, 0, -1):
            if n[v] >= 3:
                return v * 3
        return 0
    elif c == "Four of a kind":
        for v in range(6, 0, -1):
            if n[v] >= 4:
                return v * 4
        return 0
    elif c == "Small straight":
        if n[1] == 1 and n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1:
            return 15
        return 0
    elif c == "Large straight":
        if n[2] == 1 and n[3] == 1 and n[4] == 1 and n[5] == 1 and n[6] == 1:
            return 20
        return 0
    elif c == "Full house":
        # Potential bug: 5 identical dice not allowed as full house in yatzy, edge case.
        if 3 in n and 2 in n or 5 in n:
            return sum(d)
        return 0
    elif c == "Chance":
        return sum(d)
    elif c == "Yatzy":
        if 5 in n:
            return 50
        return 0


def bonus(u):
    # Potential bug: a score of 63 OR more should give bonus, edge case.
    if u > 63:
        return 50
    return 0


# IDENTIFIED CODE SMELLS AN THEIR LINES

# Mysterious name
# - [] Poor naming of the categories list
# - [] c parameter in score funcion
# - [] d parameter in score function
# - [] Variable named n
# - [] x variable in score() for loop
# - [] v variable on line 39
# - [] p on line 44
# - [] u as a prameter in bonus() on line 85

# Magic number
# - [] 7 on line 39, represents upper limit for dice sides
# - [] 2 on line 40, represents minimum amount of dice for pair
# - [] 4 on line 49
# - [] 2 on line 51, 52
# - [] 6 on line 56, 60, represents dice sides
# - [] 3 on line 56, 57, least amount of dice for three of a kind
# - [] 4 on line 61 and 62, least amount of dice for four of a kind
# - [] 15 on line 66, represents points for small straight
# - [] 20 on line 70, represents points for large straight
# - [] 3, 2 and 5 on line 74, represents number of identical dice
# - [] 5 on line 80, 5 identical dice for yatzy
# - [] 50 on line 81, points for yatzy
# - [] 63 on line 87, represents required total score for upper section for bonus
# - [] 50 on line 88, bonus 50 points

# Duplicated code
# - [] line 26-37, upper section
# - [] line 54-63, three and four of a kind

# Long function
# - [] Score() on line 21 - 82, several responsebilities, check condition
#      and assign scores upper and lower section

# Comments
# - [] Redundant comment after renaming of categories list
# - [] Unclear comment on line 22

# Repeated conditionals
# - [] line 26 - 37, identifies categories
# - [] Several AND operators on line 65, 69

# Primitive obsession
# - []
