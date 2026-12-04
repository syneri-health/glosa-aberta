# Summary in ten lines

*English translation of [`resumo.md`](resumo.md). If the two differ, the Portuguese version prevails.*

Descriptive study of the open TISS data from ANS, HOSPITAL segment, events from Jan to Dec/2025, files republished on 09/11/2026: 972 files, 8,004,199 hospital stay events, row count proven file by file.
The unit of measure is the hospital stay event; the claim denial (glosa) exists only at event level (no denial per item, no reason, no health plan operator, no provider), and TISS coverage is incomplete and varies by operator.
Quality: 23,902 events (0.3%) with billed amounts at an invalid scale account for R$ 438.4 billion of the R$ 457.6 billion of raw denied amount; they were set aside, not corrected, and ANS stated in the dados.gov.br forum (previous edition) that this field has inconsistencies.
Denial rate by value: 6.6% to 7.2% with extreme-value cuts from R$ 250 thousand to R$ 5 million (S1, R$ 1 million, 6.9%); without a cut, 12.4%, of which 59.0% of the denied amount comes from 564 events of R$ 1 million or more, with a profile compatible with the scale error (inference); by count, 42.1%.
Paid without denial: 3,763,396 events, mean billed amount R$ 13,201.88; paid with denial: 3,082,585 events, R$ 26,452.82 (S1: R$ 9,603.03 and R$ 20,026.22).
ABC (Pareto) curve of items in events with and without denial: the top is made of consolidated table 63 groups, operator-specific codes and packages; it measures where the billed value is, not the denial, and the composition by table changes with S1.
Item 5: establishment type and legal nature do not exist in the open data; ANS does not state the reason; no specific legal prohibition was identified (Decreto 7.724, art. 5º §2º, could support competitive confidentiality but was not invoked, and the PDA inventory flags the raw base as "confidential content"); the ecological approximation by municipality is a secondary and fragile result.
Also done: reconciliation of billed, paid and denied amounts (A), sensitivity (D), coherence with PDA 057 (E, coherence check only) and clinical dimensions (H).
Separate recalculation of ten numbers, with no divergence, and an adversarial reading that corrected the rate range and other points; G, H and D beyond the headline did not have a complete separate recalculation; there was no external peer review.
Left out: outpatient analysis (F), national loss estimate, denial reason, analysis by operator or hospital, and the effectiveness of any product; limitations in [`docs/limitations.md`](limitations.md).
