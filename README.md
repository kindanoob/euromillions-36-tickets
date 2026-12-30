# Two matching numbers in EuroMillions need 36 tickets

[![DOI](https://zenodo.org/badge/github/1518354905.svg)](https://doi.org/10.5281/zenodo.25800049)

In EuroMillions 5 numbers from 1 to 50 are drawn. (There are also two stars, which we ignore.) How many tickets do you need so that **every possible draw** shares at least two numbers with one of your tickets?

> **Theorem.** 36 tickets are enough, and 35 are not.

It was known that the answer lies between 30 and 36, and that 36 tickets are enough. **To our knowledge, the proof that 35 tickets are never enough is new.** In the usual notation: L(50, 5, 5, 2) = 36. Eurojackpot also draws 5 main numbers from 50, so the theorem holds there too.

In EuroMillions, two matching numbers without stars win only the smallest prize, and in Eurojackpot they win nothing. So this is a question about mathematics and not a way to earn money.

**[Read the whole proof: PROOF.md](PROOF.md)**

![The numbers 1 to 50 in four groups, and a draw with two numbers in the same group](groups.svg)

**Why 36 are enough.** Split the numbers into the groups 1–14, 15–25, 26–39 and 40–50. The tickets in `tickets.txt` contain every pair of numbers from the same group. Among 5 drawn numbers, two are in the same group.

**Why 35 are not enough.** With 35 tickets, many numbers are on at most three tickets. Take a few such numbers of which no two are on a common ticket. In the main case there are three of them. Then any two numbers that share no ticket with these three must be together on a ticket, and this uses many places. Counting rules out most cases. The rest is done by hand with the help of nine small facts about 12 to 17 numbers, which a computer search proves.

## What has been checked, and what has not

- The proof needs the computer only for nine small facts, listed in [Section 3 of the proof](PROOF.md#3-nine-computer-facts). The rest can be checked by hand.
- The nine facts were confirmed by two different methods: the search in `search.cpp` and a SAT solver in `sat_check.py`.
- `check.py` tests the 36 tickets against all 2,118,760 draws.
- **No mathematician has reviewed this work yet.** It is not formally verified.
- Searches on 28 and 30 December 2026 found no earlier proof that 35 tickets are not enough. If you know one, please open an issue and I will correct this page.

## How AI was used

This repository was developed under my direction with extensive assistance from Claude (Anthropic) and OpenAI Codex.

- **Claude** suggested the problem, found the proof and the 36 tickets listed here, wrote `check.py` and `sat_check.py`, searched for earlier work and drafted the text.
- **OpenAI Codex** checked two earlier versions line by line and confirmed the result with its own programs. It contributed the bound 7 + 2d<sub>i</sub> in Lemma 4, which replaces a faulty argument and lets the counting be done by hand, the idea behind the last part of Lemma 2, and the search program `search.cpp`, which Claude shortened. It also corrected several details of the text.
- **I** set the goal of finding a known problem of real interest and asked about covering problems. I supplied two of the main sources, Gründlingh's thesis and the MathOverflow discussion, and had both versions checked by OpenAI Codex.

I read the statement and the proof, ran the checks and looked through the code. I did not verify every step of the proof myself. I take full responsibility for this repository.

`check.py` mechanically checks the 36 tickets, the nine computer facts and the numerical bounds in the counting. It does not check the written argument that connects them. That argument is not formally verified, and no mathematician has reviewed it yet.

## What was known before

- [Füredi, Székely and Zubor](https://users.renyi.hu/~furedi/PUBS3/furedi_152_szekely_zubor_lottery.pdf) (1996) proved a general lower bound. Here it gives 30.
- [Gründlingh's thesis](https://scholar.sun.ac.za/handle/10019.1/1388) (Stellenbosch, 2004) lists the bounds 30 and 36 in Table B.2. The 36 comes from tables on the Internet, so 36 tickets were known long before this work.
- The question was asked on [MathOverflow](https://mathoverflow.net/questions/67041/how-many-elements-with-a-hamming-distance-of-3-or-less) in 2011: "The question is to find L(50,5,5,2)." An answer by Douglas Zare gives 38 and then 37 tickets. In the comments the asker reports a solution with 36, and Aaron Meyerowitz describes how to get one.
- [Cushing and Stewart](https://arxiv.org/abs/2307.12430) (2024) found how many tickets are needed for at least two matches when tickets and draws have 6 numbers from up to 70, such as 27 tickets for the lottery of the United Kingdom (59 numbers). They closed gaps in earlier work of [Bate and van Rees](https://combinatorialpress.com/jcmcc-articles/volume-028/lotto-designs/) (1998) for up to 54 numbers.

## Check it yourself

You need Python 3.8 or newer and a C++ compiler (`g++` or `clang++`). Open a terminal in this folder and run:

```
python check.py
```

It takes a few minutes and ends with `ALL CHECKS PASSED`. It tests the tickets, checks the numerical bounds and the remaining cases of the counting, and runs the search for exactly the nine facts of the proof. As a control it also runs six searches that must find something. That the search misses nothing is explained in [Section 7 of the proof](PROOF.md#7-why-the-search-misses-nothing).

`check.py` uses only the first method. The second one needs `pip install python-sat`. This checks fact 1 with 4 processor cores:

```
python sat_check.py 1 4
```

Run it for each of the facts 1 to 9. Each run must end with `PROVED`. Most take seconds or a few minutes. Fact 4 took between 20 and 35 minutes on our machines.

## Files

| File | What it is |
|---|---|
| `PROOF.md` | The theorem and its proof |
| `groups.svg`, `stars.svg` | The pictures |
| `tickets.txt` | The 36 tickets |
| `check.py` | The tests |
| `search.cpp` | The search for the nine facts, started by `check.py` |
| `sat_check.py` | The second method for the nine facts |
| `LICENSE` | Apache 2.0 |

Author: Evgenii Pavlov
