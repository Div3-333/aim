"""Independent forward and reverse tests for the proposed consonant-first infixes.
Run with Python 3.10+. One Unicode character per test segment, no dependencies.
"""
from itertools import product, combinations
from collections import Counter

C = 'gt'
V = 'aiu'
SHORT = {'ā':'a', 'ī':'i', 'ū':'u', 'ŭ':'u'}

def shorten(s):
    return ''.join(SHORT.get(x,x) for x in s)

def other(v):
    return 'i' if shorten(v) == 'a' else 'a'

def mark(x):
    return x[0] + ''.join(c * (2 if i % 2 == 0 else 1)
                          for i, c in enumerate(x[1:], 1))

def build(root, inserts):
    out = ''
    for i in range(1, len(root), 2):
        v = root[i]
        out += root[i-1]
        if i in inserts:
            out += other(v) + mark(inserts[i])
        out += v
        if i+1 in inserts:
            out += mark(inserts[i+1]) + v
    return out + root[-1]

def double(w, j):
    return j+1 < len(w) and w[j] == w[j+1]

def read_word(w):
    """Read an already segmented, legal output without knowing its root or slots."""
    root, inserts = '', {}
    j = 0
    while j < len(w)-1:
        slot = len(root)+1
        root += w[j]
        left = w[j+1]
        j += 2
        used_even = False
        while double(w,j+2):
            x = w[j:j+3]
            j += 4
            if double(w,j+1):
                x += w[j:j+2]
                j += 3
            right = w[j]
            j += 1
            even = left == right
            pos = slot + int(even)
            if used_even or pos in inserts or (not even and left != other(right)):
                raise ValueError(w)
            inserts[pos] = x
            used_even = even
            left = right
        root += left
    return root + w[-1], inserts

def words(vowels):
    for n in (1,2):
        for s in product(*([C,vowels]*n+[C])):
            yield ''.join(s)

def test():
    # Claude v3 and the alternative, restricted to a short CVC infix.
    for v in V:
        old = ['gŭtapp'+v+'k', 'g'+v+'tapp'+v+'k']
        new = [build('g'+v+'k',{i:'tap'}) for i in (1,2)]
        print(v, 'distinct after shortening:',len(set(map(shorten,old))),
              '->',len(set(map(shorten,new))))
    assert build('guk',{1:'tap'})=='gatappuk'
    assert build('guk',{2:'tap'})=='gutappuk'
    assert read_word('gatappusirruk') == ('guk',{1:'tap',2:'sir'})
    assert read_word('gutisirrak') == ('gutak',{3:'sir'})
    assert read_word('gutasirrak') == ('gutak',{4:'sir'})
    assert read_word('gatappalluk') == ('guk',{1:'tapal'})
    pool = list(words(V))
    counts = Counter()
    for root in words('aiuāīū'):
        for n in (0,1,2):
            for slots in combinations(range(1,len(root)),n):
                for args in product(pool,repeat=n):
                    ins = dict(zip(slots,args))
                    w = build(root,ins)
                    if read_word(w) != (root,ins):
                        raise ValueError(('round trip',root,ins,w))
                    # Duration loss may erase root length, never claim to recover it.
                    if read_word(shorten(w)) != (shorten(root),ins):
                        raise ValueError(('duration',root,ins,w))
                    counts[n]+=1
    print('Inflections by number of insertions:',dict(counts))
    print(sum(counts.values()),'derivations. Both round trips passed.')

if __name__ == '__main__':
    test()
