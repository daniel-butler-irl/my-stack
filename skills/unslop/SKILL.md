---
name: unslop
description: Cut AI tells from writing people will read. Use when writing or reviewing prose for a person, such as PR bodies, specs, tickets, reports, docs and replies. For skills and agent instruction files, use `writing-for-agents`.
---
<!-- upstream: vendor/cursor-plugins/pstack/skills/unslop @ e1cc03121a0e71129a4fb730d7c5528a0a3e43c8 -->

# Unslop

Edit text to remove AI patterns. Scan for the patterns below, then rewrite. Preserve meaning and match the intended tone.

Rule numbers are stable ids that other skills cite. A removed rule leaves a gap.

3. Cut an "-ing" clause that adds no fact, such as "highlighting..." or "ensuring...".
5. Name the source behind a claim, or cut the claim. No "experts believe".
7. Don't use AI vocabulary: additionally, crucial, delve, enhance, foster, landscape, pivotal, showcase, testament, underscore, vibrant.
8. Write "is" or "has", not "serves as", "stands as", "boasts" or "features".
9. Don't write "not just X, but Y". Say the point.
10. Use the natural number of items, not a forced three.
11. Give each thing one name and keep using it. Use its real name: the code identifier, the reader's own words or a short description, not a label you made up. Write "it", "this" or "that" only when what it points to is obvious.
12. Write "from X to Y" only when X and Y are on a real scale.
13. Don't use em dashes, en dashes, hyphens as dashes, or parentheses in their place. Use a period or a comma.
14. Use a colon only before a list or an example, never to join two halves of a sentence.
15. Don't bold every proper noun or acronym.
16. Don't start a line with a bold label and colon that the line then repeats ("**Performance:** Performance improved..."). A bold lead-in that ends in a period and adds new detail is fine.
17. Write headings in sentence case.
18. Remove decorative emojis.
19. Use straight quotes.
20. Remove chatbot phrases, such as "I hope this helps!" or "Let me know if...".
22. Don't open with praise or agreement. Answer directly.
23. Cut filler. "In order to" becomes "to", and "it is important to note that" goes.
24. Hedge once at most, with "may".
25. End on specific plans or facts, not a generic conclusion.
26. Don't use abstract metaphor nouns: substrate, wedge, vector, nexus, primitive, harness, surface, scaffolding, paradigm, ratchet, north star, flywheel. Use the concrete word.
27. Say what it does, not how it feels: name the mechanism or the number. Cut a sentence that could appear unchanged in another project's docs.
28. Keep to one idea per sentence. Split any sentence the reader has to read twice.
29. Write in the active voice. Name the actor, unless it is unknown or doesn't matter.
30. Cut adverbs, or use a stronger verb. Give the number.
31. Use the plain word: "use", not "utilize" or "leverage".
32. Use the literal phrase, not a metaphor, aphorism, figurative verb or code described as a person.
33. Write whole sentences, with their articles and verbs. Spell out arrows and abbreviations.
