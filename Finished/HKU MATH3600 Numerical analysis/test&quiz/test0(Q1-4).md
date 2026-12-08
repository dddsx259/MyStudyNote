# Q1
case 1: 33ab
one 3 and two distinct digit(different from 3)
$$
C(3, 1)\times P(2, 9) = 216
$$
case 2: 3aab
$$
C(3, 1)\times P(9, 2) = 216
$$
The answer is $216+216=432$

# Q2
The number of arrangements that has "AB":
$$
P(2, 2)\times \frac{P(7, 7)}{C(7, 1)} = 1440
$$
The number of arrangements that A sits both next to B and C (BAC or ABC):
$$
P(2, 2)\times \frac{P(6, 6)}{C(6, 1)} = 240
$$
The answer is $1440 - 240 = 1200$

# Q3
We assume the full house we want is "AAABB"
case1: A is from the lacking card
$$
C(12, 1)\times C(4, 2) = 72
$$
case2: B is from the lacking card
$$
C(12, 1)\times C(4, 3)\times C(3, 2) = 144
$$
case3: A and B are both from full carb
$$
P(12,2)\times C(4, 3)\times C(4, 2) = 3168
$$

The answer is $72+144+3168 = 3384$

# Q4
We assume:
+ B means two boys pair up
+ G means two girls pair up
+ M means 1 boy and 1 girl pair up(mix)
+ And we use a-f to donate 6 group of these people
  + a: The boys that only pair up with same gender
  + b: The girls that only pair up with with same gender
  + c: The boys that only pair up with with distinct gender
  + d: The girls that only pair up with with distinct gender
  + e: The boys that no requirement
  + f: The girls that no requirement

case1: 2B+2G+2M
2B: 
1. `aa`&`ee` : 1
2. `ae`: $P(2, 2) = 2$
   
2G: same as 2B, $3\ ways$ 

2M: `cd`: $P(2, 2)=2$

so the total number of case1 is:
$$
3\times3\times2 = 18
$$

case2: 1B+1G+4M
1B & 1G: only can be a/b self-pairing, only 1 ways
4M: 4boys pair with 4 girls:
$$
P(4, 4) = 4! = 24
$$

The answer is 18+24 = 42.