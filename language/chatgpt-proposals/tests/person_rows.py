"""Written contrasts only. Run directly with Python 3.10+."""
from collections import defaultdict

DENTAL = ("t", "th", "d")
CURL = ("ṭ", "ṭh", "ḍ")
LIP = ("p", "ph", "b")
JOINT = {"h": "ṁ"}
JOINT.update(dict.fromkeys("td", "n"))
JOINT.update(dict.fromkeys("ṭḍ", "ṇ"))
JOINT.update(dict.fromkeys("pb", "m"))


def forms(second):
    for a, b, unknown in zip(DENTAL, second, LIP):
        for role, consonant in (("A", a), ("B", b)):
            yield role + " heats/" + a, consonant + "uṁhuṅguk"
            yield "I heat " + role + "/" + a, verb("k", consonant)
        yield "A heats B/" + a, verb(a, b)
        yield "B heats A/" + a, verb(b, a)
        yield "A heats unknown/" + a, verb(a, unknown)


def verb(subject, obj):
    return subject + "u" + JOINT[obj[0]] + obj + "uṅguk"


def collisions(row, erase=""):
    readings = defaultdict(list)
    fold = str.maketrans(erase, "tdn"[:len(erase)])
    for label, word in forms(row):
        readings[word.translate(fold)].append(label)
    return [labels for labels in readings.values() if len(labels) > 1]


if __name__ == "__main__":
    words = dict(forms(CURL))
    assert len(words) == 21
    assert words["A heats B/t"] == "tuṇṭuṅguk"
    assert words["B heats A/t"] == "ṭuntuṅguk"
    assert words["A heats unknown/t"] == "tumpuṅguk"
    for row, erase, expected in [(CURL, "", 0), (CURL, "ṭḍ", 3),
                                 (CURL, "ṭḍṇ", 9), (DENTAL, "", 9),
                                 (LIP, "", 3)]:
        groups = collisions(row, erase)
        print("B =", row[0], "fold =", erase or "none", "ambiguous words =", len(groups))
        assert len(groups) == expected, groups
    # Giving B the lip row requires moving or dropping the unknown row.
    assert all(any("unknown" in label for label in g) for g in collisions(LIP))
