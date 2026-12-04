# glosa-aberta · claim denials in 8 million hospital stays in TISS (ANS, 2025)

*Updated on 04/12/2026.*

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24808710.svg)](https://doi.org/10.5281/zenodo.24808710) [![Technical report](https://img.shields.io/badge/technical%20report-10.5281%2Fzenodo.24810890-011E48)](https://doi.org/10.5281/zenodo.24810890)

An open, reproducible study of claim denials (*glosa*) in 8 million hospital stays from the open TISS data of ANS (Brazil), with events from 2025. Code, derived data and checkable numbers in the [repository](https://github.com/syneri-health/glosa-aberta); data snapshot in [Release v1.0.0](https://github.com/syneri-health/glosa-aberta/releases/tag/v1.0.0). The Portuguese version prevails if the two differ. Read the article that accompanies the study: [Artigo no LinkedIn](https://www.linkedin.com/pulse/o-que-8-milh%C3%B5es-de-interna%C3%A7%C3%B5es-dizem-sobre-glosa-e-n%C3%A3o-leandro-c%C3%A9sar-qjhnf) (in Portuguese).

![Bar chart (in Portuguese): the denial rate by value is 77.1% in the raw data, 12.4% without the 23,902 hospital stays (0.3%) with some item billed at about one thousand times the paid amount, 6.9% also without stays of R$ 1 million or more, and 6.6% to 7.2% with cuts between R$ 250 thousand and R$ 5 million](../assets/figures/destaque_taxa-depende-do-tratamento.png)

*The denial rate depends on how the data is treated. Denied amount divided by billed amount, 2025 hospital stays in the open TISS data. The 6.6% to 7.2% range shows sensitivity to the cut, not the true rate. Source: ANS, open TISS hospital data, files of 09/11/2026; 8,004,199 hospital stays with events from January to December 2025. Cuts defined after looking at the data. TISS coverage is incomplete; not a national estimate.*

## The question

A hospital executive asked for five things about claim denials. The volume and the average ticket of claims paid without denial and of claims paid with denial. The ABC (Pareto) curve of denied procedures and of non-denied procedures. And the same numbers by the provider's establishment type and legal nature. This study answers that request with the public ANS data: TISS hospital segment, events from January to December 2025, 972 files republished on 09/11/2026 (9 November 2026), 8,004,199 hospital stays. It also shows what that data can and cannot answer.

## Findings in 30 seconds

1. **In the raw data, the denial rate by value is 77.1%.** This is a data quality finding, not a rate.
2. **23,902 hospital stays (0.3%) with some item billed at about one thousand times the paid amount.** They account for R$ 438.4 billion of the R$ 457.6 billion denied. They were set aside, not corrected.
3. **Without them, 12.4%. With extreme-value cuts between R$ 250 thousand and R$ 5 million, 6.6% to 7.2%.** The range shows sensitivity to the cut, not the true rate. Within the 12.4%, 59.0% of the denied amount comes from 564 stays of R$ 1 million or more with denials of 99% or more. Their profile is compatible with the same scale error, but that is an inference, not proven.
4. **42.1% of hospital stays have some denial.** Among them, the median denial is 4.7% of the billed amount. 27.3% of them lose less than 1% and add up to 0.3% of the denied amount.
5. **The median billed amount is R$ 8,620 for stays paid with denial and R$ 4,396 for stays paid without denial.** This is a description, not a cause. It does not show that a claim is denied because it is larger.
6. **The data has no denial per item, no denial reason, no health plan operator, no provider and no claim origin.** So the ABC curve shows where the billed value is, not where the denial is. And the cut by establishment type exists only as a weak, secondary approximation through the municipality.

> **Note.** TISS coverage is incomplete and varies by health plan operator. Nothing here is a national estimate of denials, losses, or the performance of any operator, hospital or product. ANS flags the 2025 data as "under maintenance" on dados.gov.br, and it may be republished.

## What ANS says about this data

- In the forum of the "Procedimentos Hospitalares por UF" dataset on dados.gov.br, on 05/08/2026, ANS stated that part of the 2025 financial information sent by some operators is inconsistent, such as atypical values in `VL_ITEM_EVENTO_INFORMADO`, and suggested filtering out-of-pattern values. That answer refers to the 18/06/2026 release, not to the 09/11/2026 release used here. The reported pattern matches what was measured (inference).
- In the technical sheet of the Claim Denial Indicators Panel (PDA 057), ANS states that it does not receive the reason for denials.
- Freedom of Information (LAI) request to ANS: protocol 25072.075565/2026-75, filed on 18/11/2026: **in progress as of 04/12/2026, ANS answer due by 08/12/2026.** It asks for tabulations by claim origin, by procedure group and by establishment type, the legal basis for not identifying operators in the open TISS data, and confirmation that ANS does not receive the denial reason.

## Read more

- [Full report](../report.md): five findings, answers to the request and analyses A to H.
- [Methodology](../methodology.md) · [Limitations](../limitations.md) · [Review](../review.md) · [Adversarial reading](../adversarial-reading.md)
- [Results: where each number comes from](../results.md) · [Data dictionary](../data-dictionary.md)
- [How to reproduce and how to cite](../reproduce.md)
