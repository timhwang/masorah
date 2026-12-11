# The theorem: God's name across the seam of the Sabbath

The first letters of the four words יום הששי ויכלו השמים ('the sixth day. And the heavens were finished') spell יהוה. This is the four-letter proper name of God, the Tetragrammaton, which is written but not pronounced. The words run across the break between the end of the sixth day and the start of the Sabbath passage.

*Why it was proposed.* These words join the last day of making to the account of the Sabbath rest. The [Kli Yakar](https://www.sefaria.org/Kli_Yakar_on_Genesis_1.31.5), a sixteenth-century commentator, points out that their first letters spell the four-letter name of God. He reads this as the divine name set as a seal on finished creation. Reading the first letter of each word in this way is called notarikon. The theorem tests exactly this reading.

*Known or new.* A known teaching, confirmed in [Kli Yakar on Genesis 1:31:5](https://www.sefaria.org/Kli_Yakar_on_Genesis_1.31.5), which has the words: “הִזְכִּיר הַשֵּׁם שֶׁל אַרְבַּע בְּרָאשֵׁי תֵּבוֹת אֵלּוּ”

## Formal statement and proof

```
theorem : initials("יום הששי ויכלו השמים") = יהוה
by decide
```

Checked by the proof kernel of remez (kernel 3).

## The proof in plain words

```
PROVED

The claim is that the first letters of the words of “יום הששי ויכלו השמים” equals יהוה.

The left side:
  1. Start with “יום הששי ויכלו השמים”.
  2. Take the first letter of each word: יהוה.
The right side is simply יהוה.
Both sides come to יהוה, so the claim holds.

This result depends on nothing beyond the letters themselves and their standard values.
```

## Exegesis

Genesis 1 ends with God seeing all that was made as very good, and "the sixth day." Chapter 2 then opens: "And the heavens were finished," the start of the Sabbath, the seventh day of rest. Read the first letter of these four Hebrew words, yom hashishi vayechulu hashamayim, and you get Y-H-V-H. That is God's own four-letter name, written but never spoken aloud.

The [Kli Yakar](https://www.sefaria.org/Kli_Yakar_on_Genesis_1.31.5), a sixteenth-century commentator, noticed this. He wrote that the four-letter Name is hinted in these opening letters. He also spoke of God "sealing" the whole work of creation with a divine name at just this point.

Picture it. The Name is not written above creation or outside it. It is spelled out by the words themselves, and it runs across the very hinge where work stops and rest begins. The last word of making and the first word of rest belong to one Name. The Sabbath is not a gap after the work. It is where the work is signed.

For anyone who keeps the Sabbath, this is a quiet gift. Each week, stepping from the sixth day into the seventh is stepping through the letters of God's name.

**What was proved:** The first letters of the four Hebrew words "yom hashishi vayechulu hashamayim" are exactly Y-H-V-H, the four-letter name of God.

## Sources

- **[Kli Yakar on Genesis 1:31:5](https://www.sefaria.org/Kli_Yakar_on_Genesis_1.31.5).** The Kli Yakar says the four-letter name of God is hinted at in the first letters of these words. “הִזְכִּיר הַשֵּׁם שֶׁל אַרְבַּע בְּרָאשֵׁי תֵּבוֹת אֵלּוּ”
- **[Kli Yakar on Genesis 1:31:5](https://www.sefaria.org/Kli_Yakar_on_Genesis_1.31.5).** He adds that, read simply, God sealed the whole work of creation here with a divine name. “חָתַם כָּל מַעֲשֵׂה בְרֵאשִׁית”

The methods used, where R. Moshe Cordovero (the Ramak) sets them out in *Pardes Rimmonim*, Gate 30:

- `initials` (ראשי תיבות): [Pardes Rimmonim 30.8](https://www.sefaria.org/Pardes_Rimmonim_30.8)

## Record

- Passage: Genesis
- Run: 2026-12-11T14:01:56-05:00
- Models: claude-opus-5-5 (proposing, refining, exegesis), claude-opus-5-5 (judging), effort high
- Style: simple, one relation between two words; known, teachings already in the tradition
- Text: Torah, Unicode/XML Leningrad Codex, UXLC 2.6, build 27.7
- Exploration: 12 tool calls before proposing
- Library: [masorah](https://masorah.dev)
- Tokens: 128,115 in (243,614 more read from cache), 24,229 out, over 11 calls
