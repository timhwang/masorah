# The theorem: Shechem spells 'your name'

The letters of שכם (Shechem, the city Jacob reaches safely at the end of his journey) rearrange into שמך (your name), the word the stranger uses when he asks Jacob 'what is your name?' during the wrestling.

*Why it was proposed.* In the wrestling, names are at stake. The stranger asks 'what is your name?', renames Jacob Israel, and Jacob in turn asks for his opponent's name (32:28-30). The word 'your name' sounds three times there. At the close of the passage Jacob arrives whole at Shechem and builds an altar that he calls 'God, the God of Israel' (33:18-20), the first time he uses his new name himself. If the city's name is made of the letters of 'your name', the place where the journey ends would carry the question asked at the river.

*Known or new.* No earlier source known for this specific proposition.

## Formal statement and proof

```
theorem : permutation(שכם, שמך) and occurs(שמך, torah("Genesis 32:28"))
by split(witness([1, 3, 2], decide), witness(4, decide))
```

Checked by the proof kernel of remez (kernel 3).

## The proof in plain words

```
PROVED

This claim has 2 parts, and all of them must hold.

Part 1. The claim is that שמך is written with exactly the letters of שכם, in another order.
  The proof gives the order in which to take the letters of שכם: 1st, 3rd, 2nd.
  That gives ש, מ, כ, which spells שמך. So the claim holds.

Part 2. The claim is that the word שמך is one of the words of Genesis 32:28.
  The proof says where: it is word 4 of Genesis 32:28.
  The word there is שמך, so the claim holds.

This result depends on:
  - the text of Genesis as it stands in this edition (UXLC 2.6, build 27.7)
```

## Exegesis

Jacob is coming home after twenty years away. The night before he meets his estranged brother, a mysterious stranger wrestles him by a river until dawn. The stranger asks, "What is your name?" Jacob answers, and the stranger renames him Israel. Later Jacob reaches the city of Shechem safe and whole. There he builds an altar and calls it "God, the God of Israel," the first time he speaks his new name himself.

The letters show something quiet here. The Hebrew for "your name," shimkha, is built from the same three letters as Shechem. The question asked in the dark at the river is written into the city where the journey ends. It is as if Jacob arrives at an answer to the question "Who are you?" He can only give that answer once he has lived through the struggle.

[Rashi](https://www.sefaria.org/Rashi_on_Genesis_17.1.3), the great medieval commentator, uses the same word when he explains Abraham's renaming. God says, "I will add a letter to your name." A name in the Torah is never only a label. It is a calling that grows into a person. Shechem invites us to see the destination itself as the place where who we have become is finally spoken aloud.

**What was proved:** The letters of Shechem (שכם) can be rearranged to spell "your name" (שמך), and that word appears in Genesis 32:28, where the stranger asks Jacob his name.

## Sources

- **[Rashi on Genesis 17:1:3](https://www.sefaria.org/Rashi_on_Genesis_17.1.3).** Rashi explains that God tells Abraham He will add a letter to his name, changing Abram into Abraham. “שֶׁאוֹסִיף לְךָ אוֹת עַל שִׁמְךָ”

The methods used, where R. Moshe Cordovero (the Ramak) sets them out in *Pardes Rimmonim*, Gate 30:

- `permutation` (בדיקת צירוף): [Pardes Rimmonim 30.1](https://www.sefaria.org/Pardes_Rimmonim_30.1)

## Record

- Passage: Genesis
- Run: 2026-12-12T00:07:52-05:00
- Models: claude-opus-5-5 (proposing, refining, exegesis), claude-opus-5-5 (judging), effort high
- Style: simple, one relation between two words; new, findings not in the tradition
- Text: Torah, Unicode/XML Leningrad Codex, UXLC 2.6, build 27.7
- Exploration: 12 tool calls before proposing
- Library: [masorah](https://masorah.dev)
- Tokens: 46,750 in (148,571 more read from cache), 24,129 out, over 10 calls
