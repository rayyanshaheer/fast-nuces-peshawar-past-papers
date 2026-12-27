# 2026-fall-final

# Question 2: The Naan Price Board  
[12 marks, 70 mins]

Chachs Rafiq runs a tandoor in Qissa Khwani Bazaar. One naan costs 15 rupees. He wants a price board showing the price of 1 to 8 naans, and every Friday he gives 5 rupees off every price on the board.

Both parts must use a loop with a counter in CX, sub cx, 1 and jnz (as in c02-07b), and access the array only through BX as a pointer ([bx]).

## Part A: Data Setup [2 marks]  
Declare the following (prices is a word array of 8 zeros):  
```text
rate:   dw 15
off:    dw 5
prices: dw 0, 0, 0, 0, 0, 0, 0, 0
```

## Part B: Build the Price Board [5 marks]  
- Fill prices so that slot 1 holds the price of 1 naan, slot 2 the price of 2 naans, and so on up to 8.  
- Do not use mul. Hint: each price is the previous price plus rate.  
- Read the rate from memory ([rate]), not as the constant 15.  

**After Part B:** prices = 15, 30, 45, 60, 75, 90, 105, 120

## Part C: Friday Discount [3 marks]  
- In a second loop, subtract off from every price and store it back in the same array.  

**After Part C:** prices = 10, 25, 40, 55, 70, 85, 100, 115

## Part D: Short Answers (as comments) [2 marks]  
(i) Which flag does jnz check, and how does sub cx, 1 make the loop stop?  

(ii) Why do you add 2 to BX and not 1 after each element?

---

Computer Organization & Assembly Language - Lab (Fall 2026)
