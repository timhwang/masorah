# The theorem: 'You have striven' and the wine of the stolen blessing

שרית (sarita, 'you have striven', in 'for you have striven with God and with men and prevailed', Genesis 32:29) is made of the same four letters as תירש (tirosh, 'new wine'). That word appears in Genesis 27:28, in the blessing of 'grain and new wine' that Jacob took from his brother Esau by disguise.

*Why it was proposed.* Jacob's life turns on two blessings. Years earlier he deceived his blind father Isaac and received Esau's blessing of 'the dew of heaven, the fat of the earth, plenty of grain and new wine' (Genesis 27:28). On the night at the Jabbok he wrestles with a mysterious man and refuses to let go 'unless you bless me'. He receives the name Israel 'because you have striven'. If the word for his striving is a rearrangement of the wine of the stolen blessing, the letters would suggest that the honest struggle repairs, or reshapes, what was once taken by deceit. Rearrangement of letters is the relation the Ramak, R. Moshe Cordovero, ranks highest.

*Known or new.* New: the model knows of no earlier source for it.

## Formal statement and proof

```
theorem : permutation(word(torah("Genesis 32:29"), 11), תירש) and occurs(ותירש, torah("Genesis 27:28"))
by split(witness([4, 3, 2, 1], decide), witness(10, decide))
```

Checked by the proof kernel of remez (kernel 3).

## The proof in plain words

```
PROVED

This claim has 2 parts, and all of them must hold.

Part 1. The claim is that תירש is written with exactly the letters of word 11 of Genesis 32:29, in another order.
  The proof gives the order in which to take the letters of שרית: 4th, 3rd, 2nd, 1st.
  That gives ת, י, ר, ש, which spells תירש. So the claim holds.

Part 2. The claim is that the word ותירש is one of the words of Genesis 27:28.
  The proof says where: it is word 10 of Genesis 27:28.
  The word there is ותירש, so the claim holds.

This result depends on:
  - the text of Genesis as it stands in this edition (UXLC 2.6, build 27.7)
```

## Exegesis

Genesis 32 tells of a night when Jacob, alone by the river Jabbok, wrestles a mysterious stranger until dawn. He will not let go without a blessing. He is given a new name, Israel, "for you have striven (sarita) with God and with men, and prevailed." Long before, Jacob had dressed as his brother Esau and won from their blind father Isaac a blessing of "dew of heaven, fat of the earth, plenty of grain and new wine." The Hebrew for new wine is tirosh. The letters show something striking. Sarita, "you have striven," read backward letter by letter, spells tirosh. The word for Jacob's honest struggle is the wine of the stolen blessing turned around. The blessing he once took by disguise, he now earns face to face, in his own name, at the cost of a wound. Nothing has to be thrown away. The same letters stay, set in a new order. For Rabbi Moshe Cordovero, the sixteenth-century kabbalist, rearranged letters were the closest kind of kinship between words. Read this way, repair turns what was taken around rather than erasing it. A gift seized wrongly can become a gift rightly received when we wrestle for it.

**What was proved:** The word sarita ("you have striven") in Genesis 32:29, read in reverse, spells tirosh ("new wine"), and that word appears as ve-tirosh ("and new wine") in Isaac's blessing in Genesis 27:28.

## Record

- Passage: Genesis
- Run: 2026-12-10T16:43:41-05:00
- Models: claude-opus-5-5 (proposing, refining, exegesis), claude-opus-5-5 (judging), effort high
- Preference: new findings
- Text: Torah, Unicode/XML Leningrad Codex, UXLC 2.6, build 27.7
- Library: masorah, 2 entries consulted so as not to repeat them (signed 2026-12-10T21:06:49Z)
- Tokens: 39,237 in (22,578 more read from cache), 25,484 out, over 6 calls
