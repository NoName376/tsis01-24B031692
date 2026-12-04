# Content, privacy and ethics

## Content inventory (kk, ru, en)
All visible strings are in `src/js/content.js` (48 keys per language, identical key sets, checked by T-16 and T-17).

| Item | kk | ru | en | Source | Owner |
| --- | --- | --- | --- | --- | --- |
| Name, role, introduction | yes | yes | yes | Written by the author's AI assistant from facts in the author's Assignment 06 report; reviewed by the author | Author |
| Education: KBTU | yes | yes | yes | Public name of the university | Author |
| Major, previous school | marked "to be added" | marked | marked | Author must supply | Author |
| Subjects: Software Engineering | yes | yes | yes | Course name and Assignment 06 | Author |
| Other subjects, interests, achievements, extracurricular, career plan | marked "to be added" | marked | marked | Author must supply | Author |
| Projects: Student Event Organizer, this site | yes | yes | yes | Author's own work (links in LICENSES.md) | Author |
| Contact and privacy text | yes | yes | yes | Generated, reviewed by the author | Author |
| Monogram `assets/monogram.svg` | n/a | n/a | n/a | Drawn for this project (letters A and B in SVG text) | Author |
| Photographs, certificates, icons | none used | none | none | n/a | n/a |

## Public / private / omitted
| Detail | Class | Note |
| --- | --- | --- |
| Full name | public | Chosen by the author |
| University (KBTU) | public | Required by the assignment |
| Course name, project names, GitHub username | public | Evidence of work |
| Student ID | omitted from the site | Used only in repository and submission files as the assignment requires |
| Major, previous school, interests, achievements | public after the author confirms | Stay marked until confirmed |
| Phone, home address, e-mail, grades, documents, private photos | omitted | Never in the site or repository |
| Names or photos of other people | omitted | No permission requested, none used |

## Permissions
No information or photograph about another person is published, so no permission was needed. If this changes, written permission must be saved before publishing.

## Risk assessment: oversharing, copyright, false claims, bias, account security
| Risk | Assessment | Control |
| --- | --- | --- |
| Oversharing | Medium: free-text fields invite details | Classification above; test T-12 scans every language for phone and e-mail patterns |
| Copyright | Low: no third-party images, fonts or scripts | LICENSES.md; CSP blocks external resources |
| False claims | Medium: an AI assistant may invent achievements | Unknown facts are not invented; they are marked until the author fills them; AC-14 fails while any marker remains |
| Bias in generated text | Low to medium: the assistant may favour English wording or stereotype translations | Author reviews kk and ru; keys and terminology are consistent across languages (T-16) |
| Account security | Medium: GitHub, InfinityFree and the vibe platform accounts | Strong unique passwords and 2FA where offered; no credentials in the repository or in submission files |

## Contact method
GitHub profile link only. No e-mail, phone or form is published, so there is no data to leak or to harvest by bots. LIMITATION: a visitor needs a GitHub account to write to the author through GitHub.
