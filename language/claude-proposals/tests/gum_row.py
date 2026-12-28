"""The persons as six rows and four columns: the fourth column is all, the gum row is the other one (28 December 2026). Runs the older tests again with exactly these 24 consonants.
Run: python3 language/claude-proposals/tests/gum_row.py verbs | words | flat | pronouns
0 4 6 8 = the gum row (one, two, many, all), & = its nasal; no nasal stands in front of a person any more. pronouns: gum consonants also in the roots and as the last consonant.
Letters as in person_rows_full.py."""
import sys
import verb as V
import person_rows_full as B
V.ROW.update(dict.fromkeys('0468&','&'))
if __name__=='__main__':
    part=sys.argv[1]
    B.PERSON[20:]=list('0468')
    if part=='pronouns':
        import pronouns as R;R.CONS=B.PERSON;R.run('pitch')
    else:B.run(part)
