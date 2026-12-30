# Two ciphered letters of Charles V, 1530: a reproducible study

**English** · [Español](README.es.md)

**Part of the series [Letters in cipher, 1523-1690](https://github.com/coforfe/cartas-cifradas/blob/main/README.md).** It gathers all the letters in historical order, with [the context and the people of this one](https://github.com/coforfe/cartas-cifradas/blob/main/README.md#carta-1530).

> **Status: the key has been found and tested, and both letters can be read through.** The key was taken from the April letter alone and tested on the July letter, which had been set aside unread. A few signs remain doubtful and one date is unread. It still needs review by an expert. [The reading is here](lectura_carta_1530.en.md).

**Jump to:** [Context and people](#historical-context-and-people) · [What they say](#what-the-letters-say-in-spanish-and-english) · [The key and the system](#the-key-and-the-cipher-system) · [Recent changes](#recent-changes-and-conclusions) · [Tests](#all-tests-in-order) · [Next](#next-steps) · [Limits](#limits) · [How to reproduce](#how-to-reproduce)

## Executive summary

*Last updated: 26 December 2026, after test 3 and the commented reading.*

In 1530 Charles V wrote two letters, from Dulcet (21 April) and from Augsburg (8 July), to Pedro Fernández de Velasco, Constable of Castile; the first is also addressed to Louis de Praet. They deal with the handover of the sons of Francis I of France, hostages in Castile, in exchange for their ransom. Part is in plain Spanish and part in cipher. They are kept in the Biblioteca Nacional de España (Mss/991, ff. 457-461 and 548-549). We have looked for earlier readings and found none, without exhausting the search; archives have not been consulted.

This is a historical and linguistic study of documents almost 500 years old. "Cipher", "key" and "decipher" refer only to these sixteenth-century texts.

![Page of the April letter: three lines in Spanish and, below, two lines of letters and signs inside red boxes](docs/img/de_claro_a_cifra.jpg)

*Folio 457v. The letter speaks in clear of "the jewels and pledges, and the deeds" that the King of France is to hand over, and continues in cipher. The boxes mark two cipher lines: "… are to be received at Bayonne", "and placed in the", "chests with the money". Photo: Biblioteca Nacional de España, Mss/991, CC BY 4.0; cropped, boxes added.*

### What we know

- **What they are about.** April: how to receive, keep and ferry the ransom money to Fuenterrabía; the assay of the coin; the extensions of the deadline; where the princes wait; the troops at Bayonne. July: whether the exchange is made on the sandbank at Fuenterrabía or in the middle of the Bidasoa river, and warnings of troops on the border.
- **The system is simple:** each sign stands for one letter (two of them, for the doubles «ll» and «rr»), and the most frequent letters have two or three signs. There are also a few null signs and, in July, two signs that seem to stand for a whole word.
- **The key works on text not used to build it.** Taken from the April letter alone and sealed before looking at the July letter, it covers 61% of the July text with Spanish words. 50% was required; with the signs shuffled, 16% (test 3).
- **Both letters use the same signs.** Of 44 different signs in July, only eight, all rare, do not occur in April.
- **The reading fits what the letter says in clear:** Álvaro de Lugo, the chests, the boat, Fuenterrabía, the Duke and the Dauphin.

### What we do not know

- **Some signs** have a doubtful value, or one deduced only from the sense, marked "(?)" or in brackets. One date is still unread.
- **What the inner margin hides.** Some lines lose a letter at the end; what we put in [ ] is ours. We tried to recognise the cut signs by their shape, and it cannot be done with these photos (test 4).
- **How often the transcription is wrong.** It was made and checked by the same reader, a Claude model.

A sister project of the London letters of [1687](https://github.com/coforfe/carta-londres-1687) and [1624](https://github.com/coforfe/carta-londres-1624), the [Paris letter of 1575](https://github.com/coforfe/carta-paris-1575), the [Voynich manuscript tests](https://github.com/coforfe/voynich-decipherment-tests) and the [Libro Mudo del Sacromonte](https://github.com/coforfe/libro-mudo-sacromonte).

<!-- contexto -->
## Historical context and people

**Why it was written.** Francis I of France was captured at the battle of Pavia in 1525. To return to his kingdom he left his two eldest sons in Castile as hostages. The Peace of Cambrai, in 1529, set the ransom at two million écus.

**What was worrying them.** That France should pay in full and in good coin, that nobody should attempt a surprise attack during the exchange, and that a delay should not break the peace. The Emperor even discusses whether to make the exchange on the sandbank at Fuenterrabía or in the middle of the river. It took place on 1 July; the second letter, of 8 July, was written without knowing it.

**Who is who**

<table align="center">
<tr>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_(1500%E2%80%931558),_formerly_attributed_to_Titian_(Alte_Pinakothek,_Munich).jpg"><img src="docs/img/retratos/1530_carlos_v.jpg" width="110" alt="Portrait of Charles V"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Charles_V,_Holy_Roman_Emperor">Charles V</a></b><br>writer</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Fran%C3%A7ois_III_de_Bretagne_-_Dauphin_de_France.jpg"><img src="docs/img/retratos/1530_delfin_francisco.jpg" width="110" alt="Portrait of Francis, the Dauphin"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Francis_III_of_Brittany">Francis, the Dauphin</a></b><br>hostage</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Henry_II_of_France-Fran%C3%A7ois_Clouet_(altered).jpg"><img src="docs/img/retratos/1530_enrique_ii.jpg" width="110" alt="Portrait of Henry, the future Henry II"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Henry_II_of_France">Henry, the future Henry II</a></b><br>hostage; here, already king</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Joos_van_Cleve_003.jpg"><img src="docs/img/retratos/1530_leonor_de_austria.jpg" width="110" alt="Portrait of Eleanor of Austria"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Eleanor_of_Austria">Eleanor of Austria</a></b><br>Queen of France</sub></td>
<td align="center" valign="top" width="130"><a href="https://commons.wikimedia.org/wiki/File:Corneille_de_Lyon_-_Portrait_of_Anne_de_Montmorency.jpg"><img src="docs/img/retratos/1530_anne_de_montmorency.jpg" width="110" alt="Portrait of Anne de Montmorency"></a><br><sub><b><a href="https://en.wikipedia.org/wiki/Anne_de_Montmorency,_1st_Duke_of_Montmorency">Anne de Montmorency</a></b><br>Grand Master of France</sub></td>
</tr>
</table>

- *Writer:* **[Charles V](https://en.wikipedia.org/wiki/Charles_V,_Holy_Roman_Emperor)**, Emperor and King of Spain, travelling through Italy and Germany.
- *Recipient:* **[Pedro Fernández de Velasco](https://en.wikipedia.org/wiki/Pedro_Fern%C3%A1ndez_de_Velasco,_3rd_Duke_of_Fr%C3%ADas)**, Constable of Castile, charged with guarding and handing over the princes. The first letter is also addressed to **[Louis de Praet](https://en.wikipedia.org/wiki/Louis_of_Praet)**, the Emperor's Flemish counsellor.
- *Mentioned:* the princes **[Francis](https://en.wikipedia.org/wiki/Francis_III_of_Brittany)**, the Dauphin, and **[Henry](https://en.wikipedia.org/wiki/Henry_II_of_France)**, the future Henry II; **[Eleanor of Austria](https://en.wikipedia.org/wiki/Eleanor_of_Austria)**, the Emperor's sister and new Queen of France; **[Anne de Montmorency](https://en.wikipedia.org/wiki/Anne_de_Montmorency,_1st_Duke_of_Montmorency)**, Grand Master of France; **Álvaro de Lugo**, who receives the money; and the **[Count of Alcaudete](https://en.wikipedia.org/wiki/Mart%C3%ADn_Alonso_Fern%C3%A1ndez_de_C%C3%B3rdoba_Montemayor_y_Velasco)**, who watches the border from Pamplona.

*Each name leads to a biography, almost always on Wikipedia, and each portrait to its original. Names without a link are people for whom we have not found a biography we can be sure of.*

<details><summary><b>Portraits: artists, dates and licences</b></summary>

The portraits come from [Wikimedia Commons](https://commons.wikimedia.org/), cropped and reduced. Not all of them are from the time of the letter. Artist, date and identification are those given by Commons.

- **Charles V:** attributed to Titian, 1548. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Portrait_of_Charles_V,_Holy_Roman_Emperor,_seated_%281500%E2%80%931558%29,_formerly_attributed_to_Titian_%28Alte_Pinakothek,_Munich%29.jpg)
- **Francis, the Dauphin:** manner of Corneille de Lyon, 16th century. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Fran%C3%A7ois_III_de_Bretagne_-_Dauphin_de_France.jpg)
- **Henry, the future Henry II:** workshop of François Clouet, 1559. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Henry_II_of_France-Fran%C3%A7ois_Clouet_%28altered%29.jpg)
- **Eleanor of Austria:** Joos van Cleve, about 1530. Public domain. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Joos_van_Cleve_003.jpg)
- **Anne de Montmorency:** Corneille de Lyon, about 1533-1536. [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Corneille_de_Lyon_-_Portrait_of_Anne_de_Montmorency.jpg)

</details>

<!-- /contexto -->

## What the letters say, in Spanish and English

Some of the ciphered passages. Punctuation, accents, capitals and part of the spelling (h, b and v, n or m before p and b) are ours. "[ ]" is supplied from the sense; "(?)" is doubtful. Reading by a Claude model, not reviewed by an expert. Full text, with the parts in clear: [reading in Spanish](lectura_carta_1530.md) · [in English](lectura_carta_1530.en.md).

| Letter | Spanish | English |
|:---:|:---|:---|
| April | Álvaro de Lugo ha de recibir el dinero «desde el p[un]to que se metiere y fuere puesto en los cofres hasta la ribera del agua», donde se ha de meter «en el batel para pasarlo a Fuenterrabía». | Álvaro de Lugo is to take charge of the money «from the moment it is put and placed in the chests down to the water's edge», where it is to be loaded «onto the boat to take it across to Fuenterrabía». |
| April | «Si por parte del dicho rey de Francia se pidiere más prorrogación, que se le debe dar», pero «por tales medios que no se les dé ocasión de sospecha de rotura». | «If a further extension is asked for on behalf of the said King of France, it should be granted», but «in such a way that they are given no occasion to suspect a break». |
| April | Los príncipes «no deben en ninguna manera ser tornados atrás de donde hubieren llegado». «La cristianísima reina, pues ha llegado a Vitoria, parece que debe esperar allí.» | The princes «should on no account be taken back from where they have reached». «The Most Christian Queen, since she has reached Vitoria, should, it seems, wait there.» |
| April | El Condestable propone que «el dinero se entregase y recibiese en dos vezes, y así también los príncipes: primero el duque y después el delfín». | The Constable proposes that «the money should be handed over and received in two instalments, and the princes likewise: first the Duke and then the Dauphin». |
| April | Sobre sobornar a franceses: «los franceses no [son] tan fáciles para atraerlos por estas maneras, […] y si se entendiese [o] sintiese la materia, podría traer inconveniente». | On bribing Frenchmen: «the French are not so easy to win over by such means, […] and if the matter were understood or sensed, it could cause trouble». |
| July | Le parecen bien «los medios que procurábades», especialmente «lo de echarles la canal a la parte de Francia, y que el trueque se hiziese en el arenal de la parte de Fuenterrabía». | He approves «the means you were seeking», especially «putting the channel on the French side, and having the exchange made on the sandbank on the Fuenterrabía side». |
| July | La entrega estaba concertada «a qu[in]ze de junio», y luego la prórroga «se alargó y señaló para 27 de ju[n]io». | The handover had been agreed «for the fifteenth of June», and then the extension «was prolonged and set for 27 June». |
| July | Deja al Condestable y a Praet decidir «lo que toca al dicho punto de hazerse el trueque en el arenal o en la canal», con el parecer de «las personas que estuvieren señaladas para ir en el barco». | He leaves the Constable and Praet to settle «the matter of making the exchange on the sandbank or in the channel», with the advice of «the persons appointed to go in the boat». |
| July | Agradece «el aviso que me dais de lo que entendéis que se haze gente de guerra en esas fronteras de Francia», y que el conde de Alcaudete «no se ausente de Pamplona». | He thanks him for «the warning you give me of what you understand about men of war being raised on those frontiers of France», and asks that the Count of Alcaudete «not leave Pamplona». |

<!-- clave -->
## The key and the cipher system

**What system it is.** A **homophonic substitution**, done by hand, of the kind used by Charles V's chancery: each sign stands for one letter (two signs, for the doubles «ll» and «rr»), and the commonest letters (a, e, o, r, u…) have two or three signs so that they repeat less. There are also **nulls**, signs that mean nothing, and at least two signs that stand for a **whole word**. Spaces between words are not marked.

**What the key is.** It is a table of equivalences, not a secret word. We have not found it written down: it was **reconstructed** from the April letter alone, by searching for the table that gives Spanish, and **tested** on the July letter (test 3). Below is the edition table: the sealed one plus the rare signs and three corrections.

![Two lines of the July letter and, below in red, the letters their signs stand for and the sentence read: and that the exchange be made on the sandbank on the Fuenterrabía side](docs/img/trueque_arenal.jpg)

*Letter of 8 July, f. 548r, lines 17 and 18. Below, in red, what the signs stand for, letter by letter, and the sentence split into words. Photo: Biblioteca Nacional de España, Mss/991, CC BY 4.0; cropped, reading added.*

**1. Letter and signs.** In brackets, how many times each sign occurs in both letters. The shape of the sign, as transcribed ([protocol](analisis/protocolo_transcripcion.md), in Spanish).

| Letter | Signs |
|:---:|:---|
| **a** | `e` o with a horizontal bar (456) · `p` p (163) |
| **b** | `+` cross or t (53) |
| **c** | `8` 8 (161) · `u` u (51) |
| **d** | `3` 3 (270) · `6t` 6 with raised «t» (1) |
| **e** | `x` x (665) · `H` two strokes with a bar (258) |
| **f** | `g` 9 with a long curved tail (49) |
| **g** | `7` 7 (77) |
| **h** | `W` two circles under a bar (72) |
| **i** | `m` m (250) · `P` crossed p with o at the foot (81) |
| **l** | `q` 9 with a hook (255) |
| **ll** | `mp` linked m and p with raised o (17) |
| **m** | `R` looped p (71) |
| **n** | `L` L with raised o (378) |
| **ñ** | `S` 8 with raised «e» (2) |
| **o** | `0` o with a dot inside (292) · `#` hash sign (158) |
| **p** | `F` arch with crossed f (163) |
| **q** | `&` 8 open at the top (135) |
| **r** | `O` two circles joined by a bar (284) · `Y` y with strokes and raised o (87) |
| **rr** | `Q` dotted circle with a double cross below (10) |
| **s** | `I` I with a crossing bar (416) · `G` g with a cross above and dots (6) · `J` rare sign (5) |
| **t** | `A` A with raised o (195) |
| **u** | `M` m with raised o (165) · `N` n with raised o (148) |
| **x** | `Ln` L with raised «no» (6) |
| **y** | `D` crossed round d with raised o (92) |
| **z** | `E` struck-through e (28) |

**2. Nulls.** They almost always stand at the start or end of a cipher passage, and removing them leaves the text without gaps (inferred): `4` 4 with raised «mo» (36) · `Lt` L with raised «to» (33) · `p=` p with a doubly crossed foot (20) · `B` crossed b with o (10) · `Z` round d with L (2) · `4'` marked 4 (1).

**3. Words and numbers.** `ben` the syllable «ben» written out (2) = *the King of France* (guess from the sense) · `en` the syllable «en» written out (2) = *the Empress* (guess from the sense) · `27` the number 27 (1) = 27, in «set for 27 June» · `GT` unread number (1) = a date, unread.

**4. Notes.** `D` = y, `E` = z and `mp` = ll are edition corrections: in the sealed table they were a, d and l. `mp` = ll and `Q` = rr fit at every occurrence (17 and 10). The letter «c» is written `8` in April and almost always `u` in July. In the spelling of the period u and v, i and j, and x and j are interchangeable.

**How certain it is.** Of the 5,628 signs in both letters, 5,302 (94%) have the value of the sealed table that passed the test; 137 (2%) are the three corrections; 80 (1%) are rare signs with a probable value; 7 (under 1%) are guesses or numbers; and 102 (2%) are nulls. There are also 40 places where a sign is hidden by the margin or illegible. This measures the key, not the errors in reading each sign.

<!-- /clave -->

## Recent changes and conclusions

*Latest first. Earlier sections are kept below, as written.*

---

### Reading revised: two double letters and two sentences corrected · 26 December 2026

![Two lines of the July letter, in cipher, with their reading below in red: as for the fortification of that town and San Sebastián](docs/img/desa_villa.jpg)

*Folio 549v, lines 13 and 14. The first line ends at the margin; the second begins with «uilla». Photo: Biblioteca Nacional de España, Mss/991, CC BY 4.0; cropped, reading added.*

**In one sentence:** we compared the reading, letter by letter, with what the key gives, and corrected what did not match.

- **Two signs stand for double letters:** `mp` is «ll» and `Q` is «rr». They fit at every occurrence (17 and 10).
- **A missing name:** where we had «[…]uila», the July letter says «des[a] villa y San Sebastián», "that town and San Sebastián". It is probably Fuenterrabía (inferred): the April letter speaks in clear of fortifying both.
- **A sentence in clear that we had skipped** in April: «and all the rest is easy for the King to fulfil».
- **Two errors in the first reading:** not «He promised that he would still write to you» but «but that I would still write to you», and it is the Emperor who would write; not «nor come here» but «nor come there».
- **Changes that were not marked:** every letter we supply is now in brackets, and the reading says which spelling we have normalised.

The sealed table and the tests do not change.

---

### The key, tested on the reserved letter, and the first reading · 25 December 2026

![Five lines of the April letter, one in Spanish and four in cipher, with their reading below in red: that the money should be handed over and received in two instalments, and the princes likewise, first the Duke and then the Dauphin](docs/img/duque_y_delfin.jpg)

*Folio 460r, lines 15 to 19. At the top, in clear, "As for what you, the Constable, say seems to you a good means, that…"; then the cipher, and below, in red, its reading. Photo: Biblioteca Nacional de España, Mss/991, CC BY 4.0; cropped, reading added.*

**In one sentence:** the key of one letter has read the other, which had not been looked at.

- **Both letters were transcribed,** 5,628 signs, without any key. The July letter was copied without trying to read it.
- **First attempt failed (test 1):** the search got stuck in a false text ("ses dee ses…").
- **With a better search (test 2)** the April letter gives running Spanish. The syllable variant was not applied: its controls could not tell Spanish from shuffled signs.
- **The sealed April table reads July (test 3):** 61% coverage, against 16% with the signs shuffled.
- **Edition:** afterwards the rare signs were given values and two were corrected (`D` = y, `E` = z). That is no longer an independent test.

**Predictions that failed.** Test 1 gave no text with the method used then. Tests 2 and 3 came out as predicted.

**What cannot be claimed.** That the reading is exact letter by letter, or that we are the first to read it.

## All tests, in order

| No. | Question | Result |
|:---:|:---|:---|
| 1 | One letter per sign, with the simple search? (April) | **No text**: the search falls into a false optimum; the positive control did work |
| 2 | Letters, or letters and syllables, with a search that penalises un-Spanish letter frequencies? (April) | **Letters: yes**. Coverage 0.70; 0.50 required. The syllable variant failed its controls |
| 3 | Does the sealed April table read the reserved July letter? | **Yes**: coverage 0.61; 0.50 required, and shuffled signs give 0.16 |
| 4 | Can the signs cut by the fold be recognised by their shape? (April, 21 places) | **Not with these photos.** The person who took the test got 3 of the 10 controls right; 8 were required. Those places remain gaps |

## Next steps

1. Photos with more detail and the volume opened wider, to see the line ends hidden by the fold.
2. Review of the reading by an expert in palaeography or in the period.
3. A second, independent transcription, preferably by a person.
4. Transcribe also the clear text at the start and end of the April letter.
5. Look for the original key among those collected by W. Luo for the ciphers of Charles V and Isabella of Portugal (1530-1539), in case it matches.

## Limits

- A single transcription, made and checked by the same reader.
- The measure is indirect: how much of the text can be split into words from *Don Quixote* (1605). Spanish of 1530 was spelled differently, so the coverage of a correct text does not reach 100%.
- The two signs that seem to be whole words ("the King of France" and "the Empress") are guesses from the sense.
- The prediction was stored in the history before the result, but that history was made on the author's computer and published afterwards.
- Who each person mentioned is has been deduced from context.

## Where to read the results

| File | Contents |
|:---|:---|
| [`lectura_carta_1530.en.md`](lectura_carta_1530.en.md) | **Reading** of both letters, with notes |
| [`lectura_carta_1530.md`](lectura_carta_1530.md) | The same reading, in Spanish |
| [`informe_carta_1530.md`](informe_carta_1530.md) | Work log (Spanish): tests and decisions |
| [`resultados/transcripcion_v1_abril.txt`](resultados/transcripcion_v1_abril.txt) | The signs of the April letter, line by line |
| [`resultados/transcripcion_v1_julio.txt`](resultados/transcripcion_v1_julio.txt) | The signs of the July letter, line by line |
| [`analisis/protocolo_transcripcion.md`](analisis/protocolo_transcripcion.md) | How each sign was written (Spanish) |
| [`resultados/cortados_abril_regla.md`](resultados/cortados_abril_regla.md), [`cortados_abril_cuenta.txt`](resultados/cortados_abril_cuenta.txt) | Test 4: the rule, written beforehand, and the count (Spanish) |
| [`analisis/tabla_1530.py`](analisis/tabla_1530.py) | The sealed table used in test 3 |
| [`analisis/edicion_1530_v3.py`](analisis/edicion_1530_v3.py) | The edition table, with the later changes ([v2](analisis/edicion_1530.py), used for the first reading) |
| [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md) | Origin of the photos: URL, date, licence and SHA-256 |

## How to reproduce

You need Python 3.11 with NumPy; for the figures, also Pillow. The photos are not included: download them from the BNE viewer following [`datos/PROCEDENCIA.md`](datos/PROCEDENCIA.md). The Spanish sample is *Don Quixote* from Project Gutenberg (book 2000, plain text), also not included.

```bash
python3 -I analisis/verificar_resultados.py . comprobar
python3 -I analisis/prueba_letras_silabas.py . pg2000.txt letras carta
python3 -I analisis/prueba_reserva.py . pg2000.txt
python3 -I analisis/edicion_1530_v3.py . julio
```

The first command checks fingerprints; the second repeats the key search on April (about two minutes); the third repeats test 3; the fourth prints the July letter letter by letter. The transcription was made by a model looking at the images, so it is not repeated by a script.

## Credits

- Photographs: Biblioteca Nacional de España, *Papeles varios relativos al reinado de Carlos I*, Mss/991, images 435 to 439 and 527 to 529 ([record](https://bnedigital.bne.es/bd/es/card?id=12f2e5ee-9cc8-4d07-9702-3653c649a3ce)), CC BY 4.0.
- The hint that the letter was undeciphered comes from Cyphersolver ([entry 11983](https://cyphersolver.com/solve/11983.html)).
- Spanish sample: Miguel de Cervantes, *Don Quijote de la Mancha*, [Project Gutenberg](https://www.gutenberg.org/ebooks/2000) edition, public domain.

The analyses were written and run with the help of Claude (Anthropic) as a programming assistant.

## Licence

- **Code** (`analisis/`): [MIT](LICENSE).
- **Reports, texts, figures and results:** [CC BY 4.0](LICENSE-CC-BY-4.0.md).
- **Photographs:** Biblioteca Nacional de España, CC BY 4.0.
- **Portraits:** Wikimedia Commons, each under the licence given in [its section](#historical-context-and-people).
