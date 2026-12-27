---
title: "Indirect counting"
source: "https://courseware.cemc.uwaterloo.ca/40/126/assignments/1065"
course: "Problem Solving and Mathematical Discovery"
---

# Indirect counting

## Written solution — Problem 129

!!! info ""

    **Problem 129**

    In a hospital, there are $7$ patients (Doc, Grumpy, Happy, Sleepy, Bashful, Sneezy, and Dopey) who need to be assigned to $3$ doctors (Huey, Dewey, and Louie). In how many ways can the patients be assigned to the doctors so that each patient is assigned to exactly one doctor and each doctor is assigned at least one patient?

??? success "Solution"

    If we impose no restrictions initially, each of the $7$ patients can be assigned to one of $3$ doctors, which means that there are $3^7$ ways to assign the patients to doctors.

    To determine the number of ways in which the patients can be assigned to doctors so that each doctor is assigned at least one patient, we subtract from $3^7$ the number of ways in which at least one doctor has $0$ patients.

    This can happen if all of the patients are assigned to one doctor. There are $3$ ways to do this (all patients assigned to Huey, all patients assigned to Dewey, or all patients assigned to Louie).

    This can also happen if all of the patients are assigned to two doctors and each of these two doctors are assigned at least one patient.

    If each of the $7$ patients are assigned to Huey and Dewey, for example, then there are $2$ choices for each patient, giving $2^7$ ways minus the $2$ ways in which all of the patients are assigned to Huey and in which all of the patients are assgined to Dewey. This gives $2^7 - 2$ ways of assigning the patients in this way.

    Similarly, there are $2^7 - 2$ ways of assigning the patients to Huey and Louie, and $2^7 - 2$ ways of assigning the patients to Dewey and Louie.

    Overall, this means that there are $3^7 - 3 - 3(2^7 - 2) = 2187 - 3 - 3(126) = 1806$ ways of assigning the patients to the doctors. $\square$

In some counting problems, counting what we need to count “directly” is either too cumbersome (there are too many cases or possibilities) or is too “slippery” (it's really difficult to actually quantify).

In such cases, counting a related set of objects can be a good solution.

Sometimes, we count the complement—the set of things that do not satisfy the given conditions—and subtract this number from the entire set in which we are working. We saw something similar in Problem 42 when we calculated the area of a non-right-angled triangle by calculating the surrounding area instead.

Sometimes we need to look at things a bit differently instead.

In either case, we are "looking at the problem differently". Let's look at some examples.

!!! info ""

    **Problem 128**

    The set $A =\{1,2\}$ has exactly four subsets: $\{\}$, $\{1\}$, $\{2\}$, and $\{1,2\}$. The four subset sums of $A$ are $0$, $1$, $2$, and $3$, respectively. The sum of the subset sums of $A$ is $0+1+2+3=6$.

    Determine, with justification, the sum of all of the subset sums of $\{1,2,3,4,5,6,7,8\}$.

## Rough work

**Question:** How many subsets does $\{1,2,3,4,5,6,7,8\}$ have?

**Answer:** It has $2^8=256$ subsets.

**Justification:** Each element is either in a given subset or not in. Since there are $8$ elements and $2$ choices for each, there are $2^8$ subsets including the empty set and the complete set.

In principle, we could write out the $256$ subsets, determine the sum inside each, and then add these sums. If this is your preferred approach, let's add two more elements to the set just for you. Is this still your preferred approach? This feels almost like a trial and error kind of way of doing this.

**Question:** How many subsets contain $1$?

**Answer:** $1$ is in $2^7$ subsets.

**Justification:** There is one choice for the number $1$ (it has to be in the subset) and two choices for each of the remaining $7$ elements.

**Extension:** Each of the $8$ elements is in $2^7 = 128$ subsets. Can you see why?

**Justification:** Use an identical argument to that for $1$.

How does this help?

**Question:** How much do the $1$s contribute to the sum of the subset sums?

**Answer:** $128 \times 1$ since the number $1$ appears in $128$ lists.

**Extension:** Each of the $8$ elements is added $128$ times when adding all of the subset sums.

Therefore, the sum of all of the subset sums is

$$
128\cdot(1+2+3+4+5+6+7+8) = 128 \cdot 36 = 4608
$$

Think about the following visual analogy. Make an imaginary chart with $256$ rows, one for each subset, and $8$ columns, one for each entry. In each row, put a number in the appropriate column if it is in that subset. The normal way to add the subset sums would be to find the sum of each row and add these sums. In our solution, we have found the sum of each column instead and then added these sums.

!!! info ""

    **Problem 129**

    In a hospital, there are $7$ patients (Doc, Grumpy, Happy, Sleepy, Bashful, Sneezy, and Dopey) who need to be assigned to $3$ doctors (Huey, Dewey, and Louie). In how many ways can the patients be assigned to the doctors so that each patient is assigned to exactly one doctor and each doctor is assigned at least one patient?

## Thinking through the problem

If we impose no restrictions initially, each of the $7$ patients can be assigned to one of $3$ doctors, which means that there are $3^7$ ways to assign the patients to doctors. This would be a lot of ways to write out.

**Question:** What is the complement of the statement “each doctor is assigned at least one patient"?

**Answer:** “At least one doctor gets zero patients.” This, as it turns out, is much easier to count.

## Narrated solution

To determine the number of ways in which the patients can be assigned to doctors so that each doctor is assigned at least one patient, we subtract from $3^7$ the number of ways in which at least one doctor has $0$ patients.

How can this happen? Either all patients go to one doctor or all patients are split between two doctors.

### Case 1: All to one doctor

There are $3$ ways to do this (all patients assigned to Huey, all patients assigned to Dewey, or all patients assigned to Louie).

### Case 2: All to two doctors

This can happen if all of the patients are assigned to two doctors and each of these two doctors are assigned at least one patient. There are a couple of wrinkles to watch for here.

If each of the $7$ patients are assigned to Huey and Dewey, for example, then there are $2$ choices for each patient, giving $2^7$ ways minus the $2$ ways in which all of the patients are assigned to Huey and in which all of the patients are assigned to Dewey (oh, we've got another complement there—this is very similar to the subset problem.).

This gives $2^7 - 2$ ways of assigning the patients in this way.

Similarly, there are $2^7 - 2$ ways of assigning the patients to Huey and Louie, and $2^7 - 2$ ways of assigning the patients to Dewey and Louie.

### Tying it all together

Overall, this means that there are $3^7 - 3 - 3(2^7 - 2) = 2187 - 3 - 3(126) = 1806$ ways of assigning the patients to the doctors. $\square$

Think a bit about whether you could do this in a direct way. This would probably be really hard.

## Written solution

See the side navigation for a formal written solution to Problem 129.

!!! info ""

    **Problem 130**

    The string $AAABBBAA$ is a string of eight letters, each of which is $A$ or $B$, that does not include the consecutive letters $ABBA$.

    The string $AAABBAAA$ is a string of eight letters, each of which is $A$ or $B$, that does include the consecutive letters $ABBA$.

    Determine, with justification, the total number of strings of eight letters, each of which is $A$ or $B$, that do not include the consecutive letters $ABBA$.

Here is another indirect counting problem. The statement "does not include" is much harder to get a grip on than "does include." So counting the complement makes sense. This problem is hard.

## Thinking through the problem

Let's look at a **simpler problem: six-letter words**.

There are $2^6=64$ words in total (two choices for each of the six positions).

If it includes $ABBA$, then it is $ABBAxy$ or $xABBAy$ or $xyABBA$, where $x$ and $y$ are unknown letters.

There are $2$ choices for each of $x$ and $y$ and $3$ configurations, so there are $12$ such words.

Therefore, $64-12=52$ words do not include $ABBA$.

What happens when the words get longer?

There is a **complicating factor** in this case.

If an eight-letter string includes the substring $ABBA$, there are $5$ possible positions in which this substring could start:

$$
ABBAxxxx,\quad xABBAxxx,\quad xxABBAxx,\quad xxxABBAx,\quad xxxxABBA
$$

There are $2$ choices for each of the remaining $4$ letters in such a string, so there are $5\cdot 2^4 = 80$ occurrences of the substring $ABBA$ among the $2^{8}=256$ strings.

Notice that I said there are $80$ occurrences of the substring, not necessarily that there are $80$ strings that contain the substring $ABBA$.

Since $ABBA$ can appear multiple times in a single string, this total will count some strings more than once.

For example, the string $ABBAABBA$ is included in both the first and fifth of these categories, so this string is counted twice in the total of $80$ instead of once.

So we must correct this total of $80$ by accounting for the strings in which $ABBA$ occurs more than once.

## Sketch of solution

<!-- -->

1.  There are $2^{8} = 256$ strings of eight letters (each of which is $A$ or $B$ because there are $2$ choices for each of the $8$ positions in the string).\
    We count the complement. We determine the number of these strings that do not include the substring $ABBA$, that is that don't include consecutive letters $ABBA$, by counting the number of strings that do include the substring $ABBA$ and subtracting this total from $256$.
2.  There are $5$ possible positions for $ABBA$: $ABBAxxxx$, $xABBAxxx$, $xxABBAxx$, $xxxABBAx$, or $xxxxABBA$.
3.  There are $2$ choices for each of the remaining $4$ letters in a word, so $5\cdot 2^4 = 80$ occurrences of the substring $ABBA$.
4.  If a string contains two copies of $ABBA$ that overlap, then it must be of one of the following forms: $ABBABBAx$ or $xABBABBA$.
5.  There are $2$ choices for the starting position of this seven-letter string, $ABBABBA$, and $2$ choices for the unknown letter, so $2 \cdot 2 = 4$ occurrences of $ABBABBA$ among all of these strings.
6.  If a string contains exactly two substrings of $ABBA$ and these do not overlap, then the string must be $ABBAABBA$.
7.  There are $4$ strings that contain exactly two overlapping substrings $ABBA$ and $1$ string that contains exactly two non-overlapping substrings $ABBA$.
8.  To get the total number of strings with one or more substrings $ABBA$, we take the total number of occurrences of $ABBA$, which is $80$, and subtract the number of strings with exactly $2$ substrings $ABBA$ since these were included twice in the original count.\
    Thus, there are $80 - 4 - 1 = 75$ strings that include at least one substring $ABBA$, and so there are $256 - 75 = 181$ strings of eight letters that do not include the substring $ABBA$.

So we tried to count the complement and in the process ran into problems with overlap. These matters are tricky to count, and we'll discuss this more in the next section.
