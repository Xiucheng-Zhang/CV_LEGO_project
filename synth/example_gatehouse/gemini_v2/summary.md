| model | condition | order | hidden_state | support | counting | hallucination | all |
|---|---|---|---|---|---|---|---|
| gemini-pro-latest | video | 1.00 | 0.67 | 1.00 | 0.00 | 1.00 | 0.82 |
| gemini-pro-latest | final_frame | 0.60 | 0.00 | 0.00 | 0.00 | 1.00 | 0.36 |
| gemini-pro-latest | step_stills | 0.60 | 0.67 | 1.00 | 1.00 | 1.00 | 0.73 |
| gemini-3.8-flash | video | 1.00 | 0.67 | 1.00 | 0.00 | 1.00 | 0.82 |
| gemini-3.8-flash | final_frame | 0.40 | 0.00 | 0.00 | 0.00 | 1.00 | 0.27 |
| gemini-3.8-flash | step_stills | 1.00 | 0.67 | 1.00 | 1.00 | 1.00 | 0.91 |

| question | GT | pro…/video | pro…/final_frame | pro…/step_stills | 3.8…/video | 3.8…/final_frame | 3.8…/step_stills |
|---|---|---|---|---|---|---|---|
| p1 | yellow | yellow | yellow | yellow | yellow | yellow | yellow |
| p2 | orange | orange | red | orange | orange | red | orange |
| p3 | 3 | 3 | 1 | 3 | 3 | 1 | 3 |
| p4 | A | A | A | B | A | A | A |
| p5 | 15 | 15 | 15 | 14 | 15 | 12 | 15 |
| p6 | ['lime', 'orange', 'yellow'] | ['yellow','orange','lightgreen'] | ['yellow'] | ['yellow','orange','lightgreen'] | ['yellow','orange','green'] | ['yellow'] | ['yellow','orange','lime'] |
| p7 | 3 | 3 | 1 | 3 | 3 | 1 | 3 |
| p8 | orange | orange | none | orange | orange | none | orange |
| p9 | 7 | 8 | 5 | 2 | 2 | 0 | 2 |
| p10 | 23 | 24 | 17 | 23 | 22 | 17 | 23 |
| p11 | D | D | D | D | D | D | D |
