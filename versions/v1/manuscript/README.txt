Rank valleys and recognition of path-cover lattices: Froese and George’s questions and Brown’s two-broom counts
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0
https://creativecommons.org/licenses/by/4.0/

Build with Tectonic 0.17.0 using tectonic note.tex or run pdflatex note.tex twice.
The bibliography is inline.

Use Python 3.10 or later with assertions enabled.
python3 check.py
Each row lists the stem lengths p,q, the leaf counts h,l, the number of
compatible families, and the rank counts from zero up. The program enumerates
path partitions, checks edge extensions and compares eligible ranks with
Theorem 1. The third row is a control outside the hypotheses.

python3 intervals.py
Each row lists path counts, covers between retained vertices (numbered
from zero), family count, interval count and number of zero Möbius values.
The program checks the two-coordinate projections and Theorem 6 against
the defining recurrence for the four listed examples. The proofs in the
note cover all finite rooted bases. The linked Lean file covers the symmetric
15-element example and the negative answer to Question 1.
