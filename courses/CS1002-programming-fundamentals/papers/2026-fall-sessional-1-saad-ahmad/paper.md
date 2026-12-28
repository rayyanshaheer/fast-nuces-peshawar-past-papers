# 2026-fall-sessional-1

# Programming for AI Lab (AL2001) – 3A

**Date:** Oct 5th 2026  
**Course Instructor:** Mr. Saad Ahmad  
**Mid Exam Fall-26**  
**Total Time (Hrs):** 2.25  
**Total Marks:** 10  
**Total Questions:** 2  

---

**Section** ________  
**Student Signature** ________  

*Do not write below this line*

---

## Attempt all the questions.

---

### Q1: A ride-hailing app charges a base fare of Rs. 30 per km. During peak hours (7-9 and 17-19, 24-hour format) a 1.5× surge multiplier applies; all other valid hours use 1.0×. Members get a further 10% discount on the final fare (use -=).

**Write:**
- `baseFare(distance_km)` → returns `distance_km * 30`.
- `surgeMultiplier(hour)` → returns 1.5 (peak), 1.0 (normal), or -1 if hour is outside 0–23. Use logical operators to check the peak ranges — no built-in containers.
- `calculateFare(distance_km, hour, is_member=False)` → returns "Invalid Distance" if `distance_km <= 0`, "Invalid Hour" if `surgeMultiplier` returns -1, otherwise the final fare (calling both functions above).

Then, using a while loop, compute the combined fare for 3 rides taken by one rider in a day. Generate each ride's `distance_km` and `hour` with `if/elif` on the loop counter (no lists). Skip any ride that returns an error string using `continue`, and print the total fare collected.

**Output:**
```
Total fare for the day: 502.5
```

---

### Q2: A tailor wants to cut a fabric roll of `total_length` meters into equal pieces of `piece_length` meters for curtains, with zero fabric wasted.

**Write:**
- `checkFabricFit(total_length, piece_length)` → True if `total_length` divides evenly by `piece_length`, else False.
- `calculatePieces(total_length, piece_length)`: if either parameter is str, return "Invalid Input"; if either parameter is 0 or negative, return None; otherwise call `checkFabricFit();` if True return the number of pieces (int), if False return "Not Possible".

---

**Department of Computer Science**  
**Fall 2026**
