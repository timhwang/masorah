# The theorem: 'Your name' three times on each side, with Shechem between

The word שמך ('your name') comes in each of the three verses of the wrestling (Genesis 32:28, 29, 30), and three more times in the single verse where God confirms the name Israel at Bethel (35:10, words 4, 8 and 15). It does not appear anywhere between them. In that gap, and only there, stands שכם (Shechem), which is spelled with the same letters: it first appears at 33:18 and last at 35:4, with none before or after inside the span.

*Why it was proposed.* Jacob's new name is given twice. The wrestler gives it at the river, and God gives it again at Bethel after the family has left Shechem. This theorem describes the shape of the whole stretch. 'Your name' sits at both ends, and the town whose letters rearrange into 'your name' fills the middle, without overlapping either end. The last mention of Shechem is the place where Jacob buries his household's foreign idols under an oak. That is the moment just before the name is confirmed. If the pattern holds, the Shechem chapter would read as the testing of the name between its giving and its confirming.

*Known or new.* No earlier source known for this specific proposition.

## Formal statement and proof

```
import "masorah/0006-shechem-spells-your-name"
theorem : permutation(שכם, שמך) and occurs(שמך, torah("Genesis 32:28")) and occurs(שמך, torah("Genesis 32:29")) and occurs(שמך, torah("Genesis 32:30")) and word(torah("Genesis 35:10"), 4) = שמך and word(torah("Genesis 35:10"), 8) = שמך and word(torah("Genesis 35:10"), 15) = שמך and (forall w in words(torah("Genesis 32:31-35:9")), w != שמך) and (forall w in words(torah("Genesis 32:23-33:17")), w != שכם) and (forall w in words(torah("Genesis 35:5-35:15")), w != שכם) and word(torah("Genesis 33:18"), 5) = שכם and word(torah("Genesis 35:4"), 21) = שכם
by split(part(shechem_spells_your_name.shechem_spells_your_name, 1), part(shechem_spells_your_name.shechem_spells_your_name, 2), witness(6, decide), witness(6, decide), decide, decide, decide, decide, decide, decide, decide, decide)
```

Checked by the proof kernel of remez (kernel 3).

The proof cites [masorah 0006, Shechem spells 'your name'](https://masorah.dev/0006-shechem-spells-your-name.html). Those parts are taken from the earlier proofs, which the kernel checked again here, and are not worked out a second time.

## The proof in plain words

```
PROVED

This claim has 12 parts, and all of them must hold.

Part 1. The claim is that שמך is written with exactly the letters of שכם, in another order.
  This is part 1 of the theorem “shechem_spells_your_name.shechem_spells_your_name”, established earlier. It is used here without being worked out again.

Part 2. The claim is that the word שמך is one of the words of Genesis 32:28.
  This is part 2 of the theorem “shechem_spells_your_name.shechem_spells_your_name”, established earlier. It is used here without being worked out again.

Part 3. The claim is that the word שמך is one of the words of Genesis 32:29.
  The proof says where: it is word 6 of Genesis 32:29.
  The word there is שמך, so the claim holds.

Part 4. The claim is that the word שמך is one of the words of Genesis 32:30.
  The proof says where: it is word 6 of Genesis 32:30.
  The word there is שמך, so the claim holds.

Part 5. The claim is that word 4 of Genesis 35:10 equals שמך.
  The left side:
    1. Start with the text of Genesis 35:10: “ויאמר לו אלהים שמך יעקב לא יקרא שמך עוד יעקב כי אם ישראל יהיה שמך ויק…”.
    2. Take word 4: שמך.
  The right side is simply שמך.
  Both sides come to שמך, so the claim holds.

Part 6. The claim is that word 8 of Genesis 35:10 equals שמך.
  The left side:
    1. Start with the text of Genesis 35:10: “ויאמר לו אלהים שמך יעקב לא יקרא שמך עוד יעקב כי אם ישראל יהיה שמך ויק…”.
    2. Take word 8: שמך.
  The right side is simply שמך.
  Both sides come to שמך, so the claim holds.

Part 7. The claim is that word 15 of Genesis 35:10 equals שמך.
  The left side:
    1. Start with the text of Genesis 35:10: “ויאמר לו אלהים שמך יעקב לא יקרא שמך עוד יעקב כי אם ישראל יהיה שמך ויק…”.
    2. Take word 15: שמך.
  The right side is simply שמך.
  Both sides come to שמך, so the claim holds.

Part 8. The claim is that for every “w” among the words of Genesis 32:31-35:9, “w” does not equal שמך.
  This is a claim about all 878 of the words of Genesis 32:31-35:9. No single example can show it, so the checker went through every one of them, and it holds each time.

Part 9. The claim is that for every “w” among the words of Genesis 32:23-33:17, “w” does not equal שכם.
  This is a claim about all 373 of the words of Genesis 32:23-33:17. No single example can show it, so the checker went through every one of them, and it holds each time.

Part 10. The claim is that for every “w” among the words of Genesis 35:5-35:15, “w” does not equal שכם.
  This is a claim about all 149 of the words of Genesis 35:5-35:15. No single example can show it, so the checker went through every one of them, and it holds each time.

Part 11. The claim is that word 5 of Genesis 33:18 equals שכם.
  The left side:
    1. Start with the text of Genesis 33:18: “ויבא יעקב שלם עיר שכם אשר בארץ כנען בבאו מפדן ארם ויחן את פני העיר”.
    2. Take word 5: שכם.
  The right side is simply שכם.
  Both sides come to שכם, so the claim holds.

Part 12. The claim is that word 21 of Genesis 35:4 equals שכם.
  The left side:
    1. Start with the text of Genesis 35:4: “ויתנו אל יעקב את כל אלהי הנכר אשר בידם ואת הנזמים אשר באזניהם ויטמן א…”.
    2. Take word 21: שכם.
  The right side is simply שכם.
  Both sides come to שכם, so the claim holds.

This result builds on these earlier theorems: shechem_spells_your_name.shechem_spells_your_name.

This result depends on:
  - the text of Genesis as it stands in this edition (UXLC 2.6, build 27.7)
```

## Exegesis

Jacob wrestles a mysterious figure all night at the river Jabbok and is told his name is now Israel. Later, after a painful stay in the town of Shechem, God repeats the new name at Bethel. The word shimkha, "your name," appears three times at the river and three times at Bethel, and nowhere in between. In that silent middle stands Shechem, whose three Hebrew letters are the letters of "your name" in another order. An earlier finding showed only the shared letters and one use of "your name." This result adds the whole shape: name, then Shechem, then name, with no overlap.

Read this way, Shechem is a test. A name received is not yet a name lived. Jacob arrives at Shechem "whole," [Kli Yakar](https://www.sefaria.org/Kli_Yakar_on_Genesis_33.18.1) says, whole in body, wealth and learning. Yet there his household is wounded. [Rashi](https://www.sefaria.org/Rashi_on_Genesis_32.23.1) says his daughter Dinah "fell into the hand of Shechem," and a [midrash](https://www.sefaria.org/Pirkei_DeRabbi_Eliezer_38.1) calls Shechem the serpent that bit Jacob as he came home. The town that spells his name scrambles it. The last mention of Shechem is where the family buries its idols under an oak. Only then does God say "your name" again. The letters suggest a name can be lost in the world and restored by letting go.

**What was proved:** The word 'your name' appears in each of Genesis 32:28–30 and three times in 35:10 but nowhere between, while Shechem, spelled with the same letters, appears only in that gap, first at 33:18 and last at 35:4.

## Sources

- **[Kli Yakar on Genesis 33:18:1](https://www.sefaria.org/Kli_Yakar_on_Genesis_33.18.1).** Kli Yakar, citing the sages, says Jacob came to Shechem complete in body, wealth and Torah learning. “שָׁלֵם בְּגוּפוֹ וּבְמָמוֹנוֹ וּבְתוֹרָתוֹ”
- **[Rashi on Genesis 32:23:1](https://www.sefaria.org/Rashi_on_Genesis_32.23.1).** Rashi says Jacob hid Dinah from Esau, was punished for it, and she fell into the hands of Shechem. “וְנָפְלָה בְּיַד שְׁכֶם”
- **[Pirkei DeRabbi Eliezer 38:1](https://www.sefaria.org/Pirkei_DeRabbi_Eliezer_38.1).** The midrash identifies the serpent that bit Jacob when he came to Canaan as Shechem son of Hamor. “זֶה שְׁכֶם בֶּן חֲמוֹר”

The methods used, where R. Moshe Cordovero (the Ramak) sets them out in *Pardes Rimmonim*, Gate 30:

- `permutation` (בדיקת צירוף): [Pardes Rimmonim 30.1](https://www.sefaria.org/Pardes_Rimmonim_30.1)

## Record

- Passage: Genesis
- Run: 2026-12-12T09:49:15-05:00
- Models: claude-opus-5-5 (proposing, refining, exegesis), claude-opus-5-5 (judging), effort high
- Style: default, no particular emphasis
- Text: Torah, Unicode/XML Leningrad Codex, UXLC 2.6, build 27.7
- Exploration: 12 tool calls before proposing
- Library: [masorah](https://masorah.dev)
- Builds on: [masorah 0006, Shechem spells 'your name'](https://masorah.dev/0006-shechem-spells-your-name.html) (cited in the proof)
- Tokens: 43,670 in (228,636 more read from cache), 43,979 out, over 11 calls
