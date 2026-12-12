# The theorem: 'He will see': the letter count of the 72 names

Together the 72 three-letter names of God hold 216 letters. The word יראה, '(God) will see' or 'will provide', adds up to 216, which is 3 × 72, and no other word in the story of the binding of Isaac has that value. Name 69 of the 72 is ראה, 'see', and its letters stand inside יראה.

*Why it was proposed.* In Genesis 22 God tests Abraham by asking him to offer his son Isaac. On the way Abraham tells Isaac that God will see to the lamb (22:8). After a ram is offered in Isaac's place, Abraham names the mountain 'the LORD will see' (22:14). This theorem asks whether the word at the turning point of the story carries the full letter count of the 72 names, which the Kabbalah (the Jewish mystical tradition) reads from the account of the parting of the sea. It also asks whether that word alone in the chapter carries it. If both hold, and one of the names is the root of that same word, then three separate facts would join the rescue on the mountain to the rescue at the sea.

*Known or new.* No earlier source known for this specific proposition.

## Formal statement and proof

```
theorem : hechrachi(יראה) = 3 * 72 and length(shem_72(torah("Exodus 14:19-21"))) = 216 and word(shem_72(torah("Exodus 14:19-21")), 69) = ראה and occurs(יראה, torah("Genesis 22:8")) and occurs(יראה, torah("Genesis 22:14")) and (forall w in words(torah("Genesis 22:1-19")), hechrachi(w) != 216 or w = יראה)
by split(decide, decide, decide, witness(4, decide), witness(7, decide), decide)
```

Checked by the proof kernel of remez (kernel 3).

## The proof in plain words

```
PROVED

This claim has 6 parts, and all of them must hold.

Part 1. The claim is that the ordinary value of יראה equals 3 times 72.
  The left side:
    1. Start with יראה.
    2. Add up the ordinary values of the letters: 10 + 200 + 1 + 5 = 216.
  The right side:
    1. Multiply them: 3 * 72 = 216.
  Both sides come to 216, so the claim holds.

Part 2. The claim is that the number of letters in the columns of Exodus 14:19-21 equals 216.
  The left side:
    1. Start with the text of Exodus 14:19-21: “ויסע מלאך האלהים ההלך לפני מחנה ישראל וילך מאחריהם ויסע עמוד הענן מפנ…”.
    2. Set the lines one above another, reading them forward and backward by turns, and read down each column to make a word: “והו ילי סיט עלם מהש ללה אכא כהת הזי אלד לאו ההע יזל מבה הרי הקם לאו כ…”.
    3. Count the letters: 216.
  The right side is simply 216.
  Both sides come to 216, so the claim holds.

Part 3. The claim is that word 69 of the columns of Exodus 14:19-21 equals ראה.
  The left side:
    1. Start with the text of Exodus 14:19-21: “ויסע מלאך האלהים ההלך לפני מחנה ישראל וילך מאחריהם ויסע עמוד הענן מפנ…”.
    2. Set the lines one above another, reading them forward and backward by turns, and read down each column to make a word: “והו ילי סיט עלם מהש ללה אכא כהת הזי אלד לאו ההע יזל מבה הרי הקם לאו כ…”.
    3. Take word 69: ראה.
  The right side is simply ראה.
  Both sides come to ראה, so the claim holds.

Part 4. The claim is that the word יראה is one of the words of Genesis 22:8.
  The proof says where: it is word 4 of Genesis 22:8.
  The word there is יראה, so the claim holds.

Part 5. The claim is that the word יראה is one of the words of Genesis 22:14.
  The proof says where: it is word 7 of Genesis 22:14.
  The word there is יראה, so the claim holds.

Part 6. The claim is that for every “w” among the words of Genesis 22:1-19, either the ordinary value of “w” does not equal 216; or “w” equals יראה.
  This is a claim about all 307 of the words of Genesis 22:1-19. No single example can show it, so the checker went through every one of them, and it holds each time.

This result depends on:
  - the text of Genesis and Exodus as it stands in this edition (UXLC 2.6, build 27.7)
  - columns, direction of each line: forward, backward, forward (the usual default, not stated in the claim)
  - final letters ך ם ן ף ץ: counted as 20, 40, 50, 80, 90 (the usual default, not stated in the claim)
```

## Exegesis

In Genesis 22 God tests Abraham by asking him to offer his son Isaac. On the way up the mountain Isaac asks where the lamb is, and Abraham answers that God will see to it. After a ram is caught in a thicket and offered instead, Abraham names the place 'the LORD will see.' The word at both turning points is yireh, meaning 'he will see' or 'he will provide.'

In Hebrew each letter is also a number, and a word's value is the sum of its letters. The letters of yireh add up to 216. That is exactly the number of letters in the seventy-two divine names. The Kabbalah, the Jewish mystical tradition, draws these three-letter names from the verses about the parting of the sea. No other word in the binding story has this value. And the sixty-ninth name is ra'ah, 'see,' whose letters sit inside yireh.

So the letters tie two rescues together. On the mountain a father walks forward not knowing how his son will live. At the sea a people stands trapped between water and army. In both places deliverance comes from a God who sees. Abraham's quiet trust, 'God will see,' holds in a single word the full measure of the names spoken over the sea.

**What was proved:** The word yireh ('will see'), used at Genesis 22:8 and 22:14, has the value 216, which equals the total letters of the 72 names from Exodus 14:19-21. It is the only word in Genesis 22:1-19 with that value, and the 69th name is ra'ah, 'see.'

## Sources

The methods used, where R. Moshe Cordovero (the Ramak) sets them out in *Pardes Rimmonim*, Gate 30:

- `hechrachi` (מספר הכרחי): [Pardes Rimmonim 30.8, reckoning 3](https://www.sefaria.org/Pardes_Rimmonim_30.8)
- `shem_72` (שם ע״ב): [Pardes Rimmonim 30.7](https://www.sefaria.org/Pardes_Rimmonim_30.7)

## Record

- Passage: Genesis
- Question: How are the 72 names of God related to the text of Genesis?
- Run: 2026-12-12T00:21:31-05:00
- Models: claude-opus-5-5 (proposing, refining, exegesis), claude-opus-5-5 (judging), effort high
- Style: default, no particular emphasis
- Text: Torah, Unicode/XML Leningrad Codex, UXLC 2.6, build 27.7
- Exploration: 12 tool calls before proposing
- Library: [masorah](https://masorah.dev)
- Resources: [The seventy-two names](https://github.com/timhwang/drash/blob/main/src/drash/resources/seventy-two-names.md)
- Tokens: 49,619 in (326,879 more read from cache), 42,979 out, over 13 calls
