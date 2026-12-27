---
title: "Lesson 1: Introducing Sequences"
source: "https://courseware.cemc.uwaterloo.ca/45/156/assignments/1205"
course: "Sequences, Series, and Financial Literacy"
---

# Lesson 1: Introducing Sequences

## Let's Start Thinking

### Making Predictions

Much of the study of mathematics involves looking for patterns. Finding patterns allows us to explain relationships and make predictions about unknown numbers.

For example, here are the first few numbers in some lists. Can you predict what number comes next?

<!-- -->

-   $9,~7,~5,~3,\dots$
-   $1,~3,~4,~7,~11,\dots$
-   $2,~10,~50,~250,\dots$

There appear to be some patterns in each of these lists.

<!-- -->

-   In $9,~7,~5,~3,\dots$, the numbers consistently decrease by $2$.
-   In $1,~3,~4,~7,~11,\dots$, a number is obtained by adding the $2$ previous numbers.
-   In $2,~10,~50,~250,\dots$, each number is $5$ times bigger than the number preceding it.

But can we be absolutely sure that these patterns continue?

Here's an even trickier question: What numbers should follow $1,~3,~2,~2,\dots$? Do we even have enough information to answer this last question?

In the next few lessons, we will be looking for patterns and making predictions for sequences of numbers like these, and representing a sequence in many different ways.

!!! abstract "Lesson goals"

    <!-- -->

    -   Express sequences numerically and graphically, using term notation.
    -   Represent sequences algebraically, using a recursion formula.
    -   Represent sequences algebraically, using a general term or function notation.
    -   Make connections between the different algebraic representations of sequences.

### Try This

A sequence of numbers is defined as follows:

<!-- -->

-   The first term is $5$.

-   The second term is $-7$.

-   Each new term, after the first two, is obtained by taking the preceding term and subtracting from it the term before it. For example:

    <!-- -->

    -   The third term is equal to the second term minus the first term (i.e., the third term is $-7-5$, or $-12$).
    -   The fourth term is equal to the third term minus the second term.

What is the $100$<sup>th</sup> term in this sequence?

## Introduction to Sequences

!!! info ""

    A sequence is an ordered list of numbers or objects.

    Each object or number in the sequence is called a term.

Here are some examples:

<!-- -->

-   These figures represent a sequence of three images.

    ![Figure 1. See adjacent alternative format.](../../../assets/cemc/sequences-series-and-financial-literacy/d94a0eef-bluedots-1.svg)

    ![Figure 2. See adjacent alternative format.](../../../assets/cemc/sequences-series-and-financial-literacy/c61afbbf-bluedots-2.svg)

    ![Figure 3. See adjacent alternative format.](../../../assets/cemc/sequences-series-and-financial-literacy/8dc3623e-bluedots-3.svg)

    In Figure 1, circles from a 3 by 3 grid where circles are missing from the following positions:

    <!-- -->

    -   Row 2 has a circle in column 2 missing.
    -   Row 3 has a circle in column 3 missing.

    In Figure 2, circles form a 5 by 5 grid where circles are missing from the following positions:

    <!-- -->

    -   Rows 2 and 3 have circles in columns 2 and 3 missing.
    -   Rows 4 and 5 have circles in columns 4 and 5 missing.

    In Figure 3, circles form a 7 by 7 grid where circles are missing from the following positions:

    <!-- -->

    -   Rows 2, 3, and 4 have circles in columns 2, 3, and 4 missing.
    -   Rows 5, 6, and 7 have circles in columns 5, 6, and 7 missing.

-   $A,~S,~L,~E,~E,~P$ and $P,~L,~E,~A,~S,~E$ represent two different sequences of six terms. Although they contain the same six letters, they represent two different sequences since order matters.

-   $1,~1,~2,~3,~5,~8,~13,\dots$ is the beginning of a famous sequence of numbers called the Fibonacci sequence. New terms are added to this sequence based on the previous terms.

!!! info ""

    Notice that a sequence is allowed to contain repeated elements. That is, the same object or number can appear more than once.

There are two types of sequences to consider:

!!! info ""

    A sequence with both a starting point (i.e., a first term) and an end point (i.e., a last term) is called a finite sequence. It is possible to count the number of terms in a finite sequence.

    A sequence that has a starting point, but does not have an end point (i.e., does not have a last term) is called an infinite sequence. This is indicated by the notation "$\ldots$" at the end of the list, and it is not possible to count the terms in this type of sequence.

**Examples**

<!-- -->

-   The sequence $A,~S,~L,~E,~E,~P$ is a finite sequence with six terms.
-   The Fibonacci sequence $1,~1,~2,~3,~5,~8,~13,\dots$ is an infinite sequence. The sequence continues beyond the numbers listed here.

### Representing Sequences

!!! info ""

    Recall

    $\mathbb{N}$ represents the set of natural numbers (that is, the set of positive, whole numbers).

    This set is defined as $\mathbb{N}=\{1,~2,~3,~4,\dots\}$.

    The notation $n \in \mathbb{N}$ means that $n$ must be a natural number (i.e., it must be one of the numbers in the above set).

The natural numbers are often referred to when discussing sequences. This is because the term number, or index, of any term in a sequence is typically a natural number.

!!! info ""

    The $n$<sup>th</sup> term in a sequence is denoted by $t_n$, where $n \in \mathbb{N}$.

    E.g., $t_1$ represents the first term in the sequence, while $t_6$ represents the sixth term.

For the Fibonacci sequence $1,~1,~2,~3,~5,~8,~13,\dots$, we have that $t_2=1$ (since the second term is $1$) and $t_7=13$ (since the seventh term is $13$).

!!! info ""

    Since each term number, $n$, is associated with only one term $t_n$, $t_n$ is a function of $n$.

Thus, a sequence of numbers can be considered as a special type of function. As with other functions, it is possible to represent a sequence of numbers with a table or with a graph.

### Example 1

!!! info ""

    Consider the sequence $1,-2,~3,-4,~5,-6,~7$. Represent this sequence with a table and a graph.

??? success "Solution"

    To create the table, let the first column represent the term number, $n$, and let the second column represent each term in the sequence, $t_n$.

    | $n$ | $t_n$ |
    | --- | --- |
    | $1$ | $1$ |
    | $2$ | $-2$ |
    | $3$ | $3$ |
    | $4$ | $-4$ |
    | $5$ | $5$ |
    | $6$ | $-6$ |
    | $7$ | $7$ |

    The term number, $n$, is the independent variable, while the corresponding term in the sequence, $t_n$, is the dependent variable. So the graph will consist of seven coordinate pairs: $(1, 1)$, $(2, -2)$, and so on. Plot these coordinates to produce the graph.

    **![The seven points are plotted on a graph. The points alternate between being above and then below the n-axis.](../../../assets/cemc/sequences-series-and-financial-literacy/e1ce445a-Example1.svg)**

    Notice that the points have not been joined and that the graph does not extend past $n=7$. This is because there are only seven terms in the sequence, and so the only possible values of $n$ are $1,~2,~3,\dots,~7$. This set of possible values of $n$ is the domain of the function, which means that no other values of $n$ should be included in the graph (for example, it is not possible to have a term number somewhere between $1$ and $2$).

### Check Your Understanding 1

#### Question — Version 1

The graph below represents the first five terms in a sequence. What is $t_2$?

![Points on the graph include (1, 10), (2, 8), (3, 6), (4, 4), and (5, 2).](../../../assets/cemc/sequences-series-and-financial-literacy/05278b08-CYU1.gif)

#### Answer — Version 1

$t_2=8$

#### Feedback — Version 1

$t_{2}$ is represented by the point on the graph where $n=2$.

![The point (2, 8) is highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/bf5e5cbd-CYU1-2.gif)

Therefore, $t_2=8$.

#### Question — Version 2

The graph below represents the first five terms in a sequence. What is $t_1$?

![The points (1, 2), (2, 4), (3, 8), (4, 16), and (5, 32) are plotted.](../../../assets/cemc/sequences-series-and-financial-literacy/66b810c2-SS1-01-CYU1-4.png)

#### Answer — Version 2

$t_1=2$

#### Feedback — Version 2

$t_{1}$ is represented by the point on the graph where $n=1$.

![The point (1, 2) is highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/ec5a5f75-SS1-01-CYU1-3.png)

Therefore, $t_1=2$.

## Recursive Sequences

We are often interested in predicting future terms in a sequence (beyond those listed), or in developing a rule that describes all the terms in the sequence. It is only possible to do this if there is an observable pattern. This pattern is often described in terms of how each term relates to the previous terms in the sequence.

Let's begin by identifying a pattern in a given sequence and, assuming that pattern continues, use this pattern to write more terms.

### Example 2

!!! info ""

    List the next three terms in each sequence:

    <!-- -->

    a.  $12,~7,~2,~-3,\dots$
    b.  $384,~-192,~96,~-48,~24,\dots$

**Solution — Part A**

Since the first four terms have been listed, we need to find $t_5$, $t_6$, and $t_7$.

We notice that the first four terms have a pattern — each term is $5$ less than the previous term in the sequence.

![The sequence starts with 12. Subtracting 5 gives 7. Subtracting 5 gives 2. Subtracting 5 gives negative 3.](../../../assets/cemc/sequences-series-and-financial-literacy/42656fc9-Sequence1-b.svg)

If this pattern continues, we need to subtract $5$ from the fourth term to find the fifth term.

$\begin{aligned}t_5&=t_4-5 \\ &= -3-5 \\ &= -8\end{aligned}$

Similarly, $t_6=-13$, and $t_7=-18$.

So, the next three terms in the sequence are $-8$, $-13$, and $-18$.

**Solution — Part B**

Here, the first five terms have been listed. We need to find $t_6$, $t_7$, and $t_8$.

We notice another pattern — this time, each term is obtained by dividing the previous term by $-2$.

For example, $-192 = \dfrac{384}{-2}$, $96=\dfrac{-192}{-2}$, and so on.

![The sequence starts with 384. Dividing by negative 2 gives negative 192. Dividing by negative 2 gives 96. Dividing by negative 2 gives negative 48. Dividing by negative 2 gives 24.](../../../assets/cemc/sequences-series-and-financial-literacy/3d85c3fa-Sequence2-b.svg)

So, if this pattern continues, we need to divide the fifth term by $-2$ to find the sixth term.

$\begin{aligned} t_6&=\dfrac{t_5}{-2} \\ &= \dfrac{24}{-2} \\ &= -12 \end{aligned}$

Similarly, $t_7=6$ and $t_8=-3$.

Thus, the next three terms in the sequence are $-12$, $6$, and $-3$.

### An Unpredictable Sequence

The number that faces up when a six-sided die is rolled repeatedly can be represented by a sequence:

$3,~4,~6,~3,~5,~4,~1,~5,~1,~3,~5,~2,~3,~1,\dots$

There is no discernible pattern in these numbers (and in fact, there shouldn't be, since the results of rolling a die should be random). This makes it impossible to predict any future terms in the sequence, or any future results of the die.

For the rest of this lesson, we will only be examining sequences that have predictable patterns.

### Recursive Sequences

In a previous example, you may have seen the following sequences.

**Sequence 1**

![The sequence is 12, 7, 2, negative 3, and so on.](../../../assets/cemc/sequences-series-and-financial-literacy/be060925-Sequence1-a.svg)

**Sequence 2**

![The sequence is 384, negative 192, 96, negative 48, 24, and so on.](../../../assets/cemc/sequences-series-and-financial-literacy/b54e94b0-Sequence2-a.svg)

Each of these sequences have patterns. And these patterns can be described in terms of how each term relates to the term immediately before it.

**Sequence 1**

Sequence 1 begins with $12$. And then each term is $5$ less than the preceding term.

![Starting with 12, subtracting 5 gives 7. Subtracting 5 gives 2. Subtracting 5 gives negative 3 and so on.](../../../assets/cemc/sequences-series-and-financial-literacy/42656fc9-Sequence1-b.svg)

**Sequence 2**

In Sequence 2, after starting with the number $384$, each subsequent term can be obtained by dividing the previous term by $- 2$.

![Start with 384. Dividing by negative 2, we get negative 192, dividing by negative 2, we get 96, dividing by negative 2 gives negative 48, dividing by negative 2 gives 24 and so on.](../../../assets/cemc/sequences-series-and-financial-literacy/3d85c3fa-Sequence2-b.svg)

Because of this, both of these sequences can be described as recursive sequences.

!!! info ""

    A recursive sequence is a sequence in which each term can be defined in relation to the previous term (or multiple previous terms). This type of sequence can be defined using a recursion formula.

    A recursion formula defines how to calculate each term $t_n$ from the previous term (or multiple previous terms). However, to use this type of formula, we need to have somewhere to start the sequence.

    Every recursion formula needs to include at least one known or given term. This is often the initial term or $t_1$.

Sometimes more than one term is provided with the formula in the case of more complicated recursive definitions. We'll see cases like this later. For now, we'll discuss how to express each of the sequences using a recursion formula.

### Example 3

!!! info ""

    Represent each sequence using a recursion formula.

    <!-- -->

    a.  $12,~7,~2,-3,\dots$
    b.  $384,-192,~96,-48,~24,\dots$

#### Solution — Part A

We noted earlier that each term, which we'll denote as $t_n$, is five less than the previous term. If we are considering the term $t_n$, the previous term has a term number that is $1$ lower. So the previous term is actually ​$t_{n-1}$.

This means that we can write the following formula indicating that term $n$ is $5$ less than the previous term.

$t_n=t_{n-1}-5$

This is an important part of the recursion formula. However, on its own, it's not enough to define the sequence. We need a starting point or a known term in the sequence.

So as part of our definition of the sequence, we'll include the initial term, term 1, which is $12$, or $t_1=12$.

All together, the sequence is defined by the following recursion formula

$t_1=12$, $t_n=t_{n-1}-5$ for $n \ge 2$.

This means that we can use the recursion formula to calculate any term except for the first term. We can check to see that this formula works for the values we already know.

For example, according this this recursion formula,

$\begin{aligned} t_2 &= t_1 - 5 \\ &= 12 -5 \\ &= 7\end{aligned}$

$7$ is in fact the second term in the sequence.

#### Solution — Part B

Recall: Represent $384,-192,~96,-48,~24,\dots$ using a recursion formula.

Earlier we saw that each term, $t_n$, is obtained by dividing the previous term, ​​​​​​$t_{n-1}$, by $-2$. From this information, we can write the formula

$t_n=\dfrac{t_{n-1}}{-2}$ or $t_n=-\dfrac{t_{n-1}}2$

Remember that we also need to define a known term in the sequence. So again, we'll include the initial term, term 1, which in this case is $384$. That is, $t_1=384$.

Altogether the sequence is defined by the following recursion formula:

$t_1=384$, $t_n=-\dfrac{t_{n-1}}2$ for $n \ge 2$

### Check Your Understanding 2

#### Question — Version 1

Represent the following sequence using a recursion formula.

$-6, -2, ~2,~6, \ldots$

<!-- -->

a.  Determine the initial term, $t_1$.
b.  State the recursion formula, $t_n$, for $n\geq 2$.

#### Answer — Version 1

<!-- -->

a.  The initial term is $t_1=-6$
b.  The recursion formula is $t_n=t_{n-1}+4$ for $n \geq 2$.

#### Feedback — Version 1

In the sequence $-6,-2,~2,~6, \ldots$ each term, $t_{n},$ is obtained by adding $4$ to the previous term, $t_{n-1}$.

Therefore, the initial term is $t_{1}=-6$ and the recursion formula is $t_{n}=t_{n-1}+4$ for $n \geq 2$.

#### Question — Version 2

Represent the following sequence using a recursion formula.

$16~384,~4096,~1024,~256, \ldots$

<!-- -->

a.  Determine the initial term, $t_1$.
b.  State the recursion formula, $t_n$, for $n\geq 2$.

#### Answer — Version 2

<!-- -->

a.  The initial term is $t_1=16~384$
b.  The recursion formula is $t_{n}=\dfrac{t_{n-1}}{4}$ for $n \geq 2$.

#### Feedback — Version 2

In the sequence $16~384,~4096,~1024,~256, \ldots$ each term, $t_{n},$ is obtained by dividing the previous term, $t_{n-1}$ by $4 .$\
Therefore, the initial term is $t_{1}=16~384$ and the recursion formula is $t_{n}=\dfrac{t_{n-1}}{4}$ for $n \geq 2$

Now let's look at a recursive sequence that is a little bit more complicated to define.

### Example 4

!!! info ""

    Write a recursion formula for the following sequence: $2,~3,~5,~9,~17,~33,\dots$

#### Solution — Option A

It is fairly straightforward to write a recursion formula if there is a constant difference between each of the terms, that is, a number that is added to or subtracted from each term to obtain the next term. Unfortunately, that's not the case here, as the difference between the first two terms, $t_2-t_1$, is $1$, while $t_3-t_2$ equals $2$.

<!-- -->

-   The difference between terms is not constant. Terms in the sequence are not obtained by adding a constant to the previous term.

We can also check if it's possible to multiply or divide each term by the same number to obtain the next term.

However, $t_2=1.5t_1$, but $t_3 \neq 1.5 t_2$. So this doesn't work either.

<!-- -->

-   Terms in this sequence are not obtained by multiplying the previous term by a constant.

This means that the recursion formula for the sequence is a little bit more complicated than others we've seen.

Even though the differences between the terms aren't constant, they may still help us to write a recursion formula.

So let's calculate each of them. The difference between the first and second terms is $1$. Similarly, the difference between the second and third terms is $2$. And the rest of the differences are $4$, $8$, and $16$.

We summarize these findings in a table:

<table>     <thead> <tr> <th>Term</th> <th>Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(17&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(16&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(33&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

It turns out that there is a pattern in these differences that we can use. Each of them is a power of $2$.

<!-- -->

-   $1$ is $2^0$.
-   $2$ is $2^1$.
-   $4$ is $2^2$, and so on.

<table> <thead> <tr> <th>Term</th> <th>Difference</th> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(1=2^0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2=2^1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4=2^2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8=2^3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(17&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(16=2^4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(33&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </thead> </table>

Let's consider how to write some of the terms in the sequence in terms of the previous term.

The second term is $1$ larger than the first term, or $t_2=t_1+1$. We can rewrite this using a power of $2$, where $t_2= t_1 + 2^0$.

Similarly, term 3 is $2$ larger than the second term. Or $t_3=t_2+2$. We can rewrite this as $t_3= t_2 + 2^1$.

We also know that $t_4=t_3+4$, which can be written as $t_4= t_3 + 2^2$.

It turns out that each term after the first can be written as a sum of the previous term and the power of $2$.

<!-- -->

-   And notice that for term 2, the exponent on the $2$ is $0$.
-   For term 3, the exponent on the $2$ is $1$.
-   And for term 4, the exponent on the $2$ is $2$.

The exponent on the $2$ is always $2$ less than the term number.

Each term after the first is the previous term, plus $2$ raised to the exponent two less than the term number ​​$(n-2)$:

$t_n=t_{n-1}+2^{n-2}$

Remember that since each term depends on the preceding term, the formula needs to include a known term.

The sequence can be defined as:

$t_1=2$, $t_n=t_{n-1}+2^{n-2}$ for $n \ge 2$

You can check this by ensuring that each term produces the correct following term. For example, substitute $t_4$ in $n=5$ to ensure that the formula gives the correct value for $t_5$.

#### Solution — Option B

Recall the sequence: $2,~3,~5,~9,~17,~33,\dots$

Checking differences is often an effective strategy. But it turns out that there is a quicker way to define the sequence if you can see it.

Notice:

$2t_1=4$, so $2t_1-1=3$, or $t_2$

$2t_2=6$, so $2t_2-1=5$, or $t_3$

$2t_3=10$, so $2t_3-1=9$, or $t_4$

Each term is one less than two times the previous term:

$t_n=2t_{n-1}-1$

Including the initial term, the sequence can be defined as $t_1=2$, $t_n=2t_{n-1}-1$ for $n \ge 2$.

Again, you may wish to check this by ensuring that each term produces the correct following term when substituted into the formula.

#### Example 4 Summary

It seems that we have found two recursion formulas that are both valid representations of the sequence $2,~3,~5,~9,~17,~33,\dots$. They both produced the first six terms of the sequence we were given. It turns out they also both produced the same value for the next term, term 7. And, in fact, both formulas represent the exact same sequence.

**Option A**

$t_1=2$, $t_n=t_{n-1}+2^{n-2}$ for $n \ge 2$.

**Option B**

$t_1=2$, $t_n=2t_{n-1}-1$ for $n \ge 2$.

However, in general, it is important to remember that even if two sequences begin with the same six terms, the rest of the terms in the sequence may not be the same. For example, it would be possible to find another recursion formula that satisfies these six terms and produces a different term 7, although the pattern may be much more difficult to find.

### Example 5

!!! info ""

    To try to stay awake for an exam, Barney drinks one cappuccino every hour for six hours (achieving the maximum recommended daily amount of caffeine). Each cappuccino contains the same amount of caffeine, and after one hour (i.e., every time he drinks a new cappuccino), some of the previous caffeine remains in his body.

    <!-- -->

    a.  The sequence $t_1=75$, $t_n=75+0.2t_{n-1}$ for $n=2,~3, \ldots,6$ represents this situation. $t_n$ represents the amount of caffeine (in mg) in Barney's body after drinking $n$ cappuccinos. Use the recursion formula to identify how much caffeine is in one cappuccino and the percentage of caffeine that remains in Barney's body after one hour.
    b.  How much caffeine is in Barney's system immediately after each of his six cappuccinos? In other words, determine all six terms in the sequence.
    c.  Represent the sequence as a graph.

**Solution — Part A**

$t_1=75$, so after the first cappuccino, there is $75$ mg of caffeine in Barney's system. This means that each cappuccino must contain $75$ mg of caffeine.

In the formula $t_n=75+0.2t_{n-1}$, the $75$ represents the $75$ mg of caffeine that is in his most recent cappuccino.

<!-- -->

-   $t_{n-1}$ represents the amount of caffeine in Barney's system after the previous cappuccino.
-   Since $0.2t_{n-1}$ represents $20 \%$ of $t_{n-1}$, it means that $20\%$ of the previous caffeine remains in Barney's body after one hour.

**Solution — Part B**

We can use the recursion formula to generate the six terms in the sequence.

We are given that $t_1=75$.

$t_2=75+0.2t_1$, so we can use $t_1=75$ to calculate $t_2$:

$$
\begin{align*}t_2&=75+0.2(75) \\ &= 75+15 \\ &= 90\end{align*}
$$

Similarly, use $t_2$ to calculate $t_3$:

$$
\begin{align*} t_3&=75 + 0.2t_2 \\ &= 75+0.2(90) \\ &= 75+18 \\ &= 93 \end{align*}
$$

Use $t_3$ to calculate $t_4$:

$$
\begin{align*} t_4&= 75+0.2t_3 \\ &= 75+0.2(93) \\ &= 75+18.6 \\ &= 93.6 \end{align*}
$$

Use $t_4$ to calculate $t_5$:

$$
\begin{align*} t_5&= 75+0.2t_4 \\ &= 75+0.2(93.6) \\ &= 75+18.72 \\ &= 93.72 \end{align*}
$$

Finally, use $t_5$ to calculate $t_6$:

$$
\begin{align*} t_6&= 75+0.2t_5 \\ &= 75+0.2(93.72) \\ &= 75+18.744 \\ &= 93.744 \end{align*}
$$

The sequence is $75,~90,~93,~93.6,~93.72,~93.744$.

These numbers represent the amount of caffeine (in mg) in Barney's system immediately after each of his six cappuccinos.

**Solution — Part C**

Graph $n$ (the term number, or number of cappuccinos) as the independent variable and $t_n$ as the dependent variable. Since the only possible values of $n$ are $n=1,~2,~3,~4,~5,~6$, we do not join the points on the graph.

![The points (1, ‌75), (2, 90), (3, 93), (4, 93.6), (5, 93.72), and (6, 93.744​).](../../../assets/cemc/sequences-series-and-financial-literacy/59aac501-Example5.svg)

We can see on the graph that the amount of caffeine in Barney's system hits a plateau (where the amount of caffeine remains close to constant). From the numbers in the sequence, we know that this plateau occurs somewhere between $93.7$ and $93.8$ mg.

In the previous example, we were able to write the terms of the sequence from the recursion formula. Let's practise this some more.

### Example 6

!!! info ""

    Write the first five terms of each sequence.

    <!-- -->

    a.  $t_1=30$, $t_n=t_{n-1}-4n$ for $n \ge 2$
    b.  $t_1=9$, $t_2=-\dfrac13$ and $t_n=(t_{n-1})(t_{n-2})$ for $n \ge 3$

**Solution — Part A**

We are given that $t_1=30$.

To calculate $t_2$, use $t_1$ and $n=2$:

$$
\begin{align*} t_2&= t_1-4(2) \\ &= 30-8 \\ &= 22 \end{align*}
$$

To calculate $t_3$, use $t_2$ and $n=3$:

$$
\begin{align*} t_3&= t_2-4(3) \\ &= 22-12 \\ &= 10 \end{align*}
$$

To calculate $t_4$, use $t_3$ and $n=4$:

$$
\begin{align*} t_4&= t_3-4(4) \\ &= 10-16 \\ &= -6 \end{align*}
$$

To calculate $t_5$, use $t_4$ and $n=5$:

$$
\begin{align*} t_5&= t_4-4(5) \\ &= -6-20 \\ &= -26 \end{align*}
$$

The first five terms are $30$, $22$, $10$, $-6$, and $-26$.

**Solution — Part B**

Notice that for this sequence, we are given two known terms. This is because $t_n$ depends on **two** of the previous terms. $t_{n-1}$ is the term that precedes $t_n$, and $t_{n-2}$ is the term that precedes $t_{n-1}$.

We are given both $t_1=9$ and $t_2=-\dfrac13$.

To calculate $t_3$, use $t_1$ and $t_2$:

$$
\begin{align*} t_3 &= (t_2)(t_1) \\ &= - \dfrac13(9) \\ &= -3 \end{align*}
$$

To calculate $t_4$, use $t_2$ and $t_3$:

$$
\begin{align*} t_4 &= (t_3)(t_2) \\ &= -3 \left(-\dfrac13\right) \\ &= 1 \end{align*}
$$

To calculate $t_5$, use $t_3$ and $t_4$

$$
\begin{align*} t_5 &= (t_4)(t_3) \\ &= 1(-3) \\ &= -3 \end{align*}
$$

The first five terms are $9$, $-\dfrac13$, $-3$, $1$, and $-3$.

### Check Your Understanding 3

#### Question — Version 1

Given $t_{1}=2$ and $t_{n}=\left(t_{n-1}\right)^{2}$ for $n \geq 2$, find $t_2$, $t_3$, and $t_{4}$

#### Answer — Version 1

<!-- -->

-   $t_2 = 4$
-   $t_3 = 16$
-   $t_4 = 256$

#### Feedback — Version 1

**Use $t_1$ to find $t_2$**

$\begin{aligned} t_{2} &=\left(t_{1}\right)^{2} \\ &=2^{2} \\ &=4 \end{aligned}$

**Use $t_2$ to find $t_3$**

$\begin{aligned} t_{3} &=\left(t_{2}\right)^{2} \\ &=4^{2} \\ &=16 \end{aligned}$

**Use $t_3$ to find $t_4$**

$\begin{aligned} t_{4} &=\left(t_{3}\right)^{2} \\ &=16^{2} \\ &=256 \end{aligned}$

#### Question — Version 2

Given $t_{1}=30$ and $t_{n}=t_{n-1}-5 n$ for $n \geq 2$, find $t_2$, $t_3$, and $t_{4}$

#### Answer — Version 2

<!-- -->

-   $t_2 = 20$
-   $t_3 = 5$
-   $t_4 = -15$

#### Feedback — Version 2

**Use $t_1$ and $n=2$ to find $t_2$**

$\begin{aligned} t_{2} &=t_{1}-5(2) \\ &=30-10 \\ &=20 \end{aligned}$

**Use $t_2$ and $n=3$ to find $t_3$**

$\begin{aligned} t_{3} &=t_{2}-5(3) \\ &=20-15 \\ &=5 \end{aligned}$

**Use $t_3$ and $n=4$ to find $t_4$**

$\begin{aligned} t_{4} &=t_{3}-5(4) \\ &=5-20 \\ &=-15 \end{aligned}$

#### Question — Version 3

Given $t_{1}=-4$ and $t_{n}=t_{n-1}+3^{n-2}$ for $n \geq 2$, find $t_2$, $t_3$, and $t_{4}$

#### Answer — Version 3

<!-- -->

-   $t_2 = -3$
-   $t_3 = 0$
-   $t_4 = 9$

#### Feedback — Version 3

**Use $t_1$ and $n=2$ to find $t_2$**

$\begin{aligned} t_{2} &=t_{1}+3^{2-2} \\ &=-4+3^{0} \\ &=-4+1 \\ &=-3 \end{aligned}$

**Use $t_2$ and $n=3$ to find $t_3$**

$\begin{aligned} t_{3} &=t_{2}+3^{3-2} \\ &=-3+3^{1} \\ &=-3+3 \\ &=0 \end{aligned}$

**Use $t_3$ and $n=4$ to find $t_4$**

$\begin{aligned} t_{4} &=t_{3}+3^{4-2} \\ &=0+3^{2} \\ &=0+9 \\ &=9 \end{aligned}$

#### Question — Version 4

Given $t_{1}=8$, $t_{2}=7$, and $t_{n}=t_{n-1}-t_{n-2}$ for $n \geq 3$, find $t_{3}$, $t_{4}$, and $t_{5}$

#### Answer — Version 4

<!-- -->

-   $t_3 = -1$
-   $t_4 = -8$
-   $t_5 = -7$

#### Feedback — Version 4

**Use $t_1$ and $t_2$ to find $t_3$**

$\begin{aligned} t_{3} &=t_{2}-t_{1} \\ &=7-8 \\ &=-1 \end{aligned}$

**Use $t_2$ and $t_3$ to find $t_4$**

$\begin{aligned} t_{4} &=t_{3}-t_{2} \\ &=-1-7 \\ &=-8 \end{aligned}$

**Use $t_3$ and $t_4$ to find $t_5$​​​​​**

$\begin{aligned} t_{5} &=t_{4}-t_{3} \\ &=-8-(-1) \\ &=-7 \end{aligned}$

Next, let's look at some more sequences that depend on two preceding terms, including the famous Fibonacci sequence.

### Example 7

!!! info ""

    The Fibonacci sequence begins with the terms $1,~1,~2,~3,~5,~8,~13, \dots$.

    <!-- -->

    a.  Determine the next three terms in the sequence.
    b.  Write a recursion formula for the sequence.

**Solution — Part A**

We are given the first seven terms. So we need to find $t_8$, $t_9$, and $t_{10}$.

You may have noticed that each term is the sum of the two preceding terms. So term $8$ can be calculated by adding term $6$ and term $7$, and so on.

$\begin{aligned} t_8 &= t_7+t_6 \\ &= 13+8 \\ &= 21 \end{aligned}$

$\begin{aligned} t_9 &= t_8 +t_7 \\ &= 21+13 \\ &= 34 \end{aligned}$

$\begin{aligned} t_{10} &= t_9 +t_8 \\ &= 34+21 \\ &= 55 \end{aligned}$

Therefore, the next three terms in the sequence are $21$, $34$, and $55$.

**Solution — Part B**

The two terms that precede $t_n$ are $t_{n-1}$ and $t_{n-2}$.

So in the Fibonacci sequence, $t_n=t_{n-1}+t_{n-2}$.

Since each term depends on **two** preceding terms, the recursive formula needs to include two known terms ($t_1$ and $t_2$).

!!! info ""

    Therefore, the Fibonacci sequence is defined recursively as $t_1=1$, $t_2=1$, $t_n=t_{n-1}+t_{n-2}$ for $n \ge 3$.

The Fibonacci sequence has a lot of interesting applications, and its numbers show up in many different contexts.

!!! info ""

    Math in Action

    The numbers found in the Fibonacci sequence (called Fibonacci numbers) are often found in nature. The number of petals on many types of flowers is a Fibonacci number, as is the number of spirals on pinecones, sunflowers, and parts of many other types of plants.

One of the flowers below has $5$ petals, while the other has $21$. Both of these numbers are found in the Fibonacci sequence.

[:material-image-outline: Figure: A flower with 5 petals (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS1/SS1-01/SS1-01-P3/5-petal-flower.jpg){ .figure-link }

<small>Source: Flower - JNemchinova/iStock/Getty Images</small>

[:material-image-outline: Figure: A daisy with 21 petals. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS1/SS1-01/SS1-01-P3/daisy.jpg){ .figure-link }

<small>Source: Daisy - malerapaso/iStock/Getty Images</small>

It is so difficult to find a four-leaf clover since most clovers have three leaves — also a number in the Fibonacci sequence.

[:material-image-outline: Figure: Lots of green clovers (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS1/SS1-01/SS1-01-P3/clovers.jpg){ .figure-link }

<small>Source: Clovers - Scacciamosche/iStock/Getty Images</small>

In one direction, this pinecone has eight spirals, while in the other there are thirteen spirals — more Fibonacci numbers!

[:material-image-outline: Figure: Pine cone with 13 spirals (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS1/SS1-01/SS1-01-P3/PineCone1.jpg){ .figure-link }

[:material-image-outline: Figure: Pine cone with 8 spirals (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS1/SS1-01/SS1-01-P3/PineCone2.jpg){ .figure-link }

<small>Source: Pine Cone - azerberber/iStock/Getty Images</small>

!!! info ""

    Did You Know?

    Try calculating the ratio of consecutive numbers in the Fibonacci sequence, $\dfrac{t_n}{t_{n-1}}$. As the term number increases, this ratio gets closer and closer to what is known as the Golden Ratio.

    The Golden Ratio is denoted by the Greek letter $\phi$ (pronounced "phi", which rhymes with "fly"). It is equal to $\dfrac{1+ \sqrt5}2$, or approximately $1.618$. Some artists and architects have purposely used this ratio in their work, believing that it produces objects that are pleasing to the eye (such as a rectangle where the ratio of its length to its width is close to the Golden Ratio).

Let's return to the Try This question from the beginning of the lesson.

### Try This Revisited

!!! info ""

    A sequence of numbers is defined as follows:

    <!-- -->

    1.  The first term is $5$.

    2.  The second term is $-7$.

    3.  Each new term, after the first two, is obtained by taking the preceding term and subtracting from it the term before it. For example:

        <!-- -->

        -   The third term is equal to the second term minus the first term.
        -   The fourth term is equal to the third term minus the second term.

    What is the $100$<sup>th</sup> term in this sequence?

??? success "Solution"

    Each of the terms and the sequence depend on the two previous terms. So it's a recursive sequence. Thus, we can define a recursion formula. Because each term depends on two preceding terms, we need to have defined two known terms. Fortunately, we have that information.

    We know that the first term is $5$ and that the second term is $-7$. That is, $t_1=5$ and $t_2=-7$.

    And from the third term on, term $n$ is obtained by subtracting the two terms that preceded, which are term $n -1$ and term $n -2$.

    Recursion formula: $t_1=5$, $t_2=-7$, $t_n=t_{n-1}-t_{n-2}$ for $n \ge 3$.

    Together with the known terms, this completes the recursion formula.

    We're asked to find the $100$<sup>th</sup> term in the sequence. Because of the way the sequence is defined, it appears that to answer this question we need to find all of the terms up to the $100$<sup>th</sup> term. This is a lot of terms to calculate by hand. So hopefully we'll be able to identify some other pattern in the sequence.

    Let's start by finding some more terms.

    $\begin{aligned}t_3 &= t_2-t_1 \\ &= -7 -5 \\ &= -12\end{aligned}$

    $\begin{aligned} t_4 &= t_3-t_2 \\ &= -12 -(-7) \\ &= -5 \end{aligned}$

    $\begin{aligned} t_5 &= t_4-t_3 \\ &= -5 -(-12) \\ &= 7 \end{aligned}$

    $\begin{aligned} t_6 &= t_5-t_4 \\ &= 7 -(-5) \\ &= 12 \end{aligned}$

    $\begin{aligned} t_7 &= t_6-t_5 \\ &= 12 -7 \\ &= 5 \end{aligned}$

    This last term, $t_7$, has the same value as $t_1$, which could mean that the sequence is repeating itself! We'll know for sure if this is true after checking the next term.

    !!! info ""

        Check:

        $\begin{aligned} t_8 &= t_7-t_6 \\ &= 5 -12 \\ &= -7 \end{aligned}$

        This is, in fact, the same as $t_2$!

    So $t_9$ will be the same as $t_3$, and so on. The rest of the sequence will repeat. This makes it significantly easier for us to find the $100$<sup>th</sup>term.

    We've now identified the sequence is $5,-7,-12,-5,~7,~12,~5,-7,-12,-5,~7,~12,\dots$

    There are only six different numbers in this sequence, so the $100$<sup>th</sup>term must be one of them. Organizing our thinking in a table may help us determine which of the six numbers is found at term 100. The headings of this table are each of the six numbers that appear in the sequence in the order that they appear. These numbers represent terms 1 to 6. They also make up the next six terms, or terms 7 to 12. And we know that they will repeat again from terms 13 to 18. The terms are always in groups of six.

    | $5$ | $-7$ | $-12$ | $-5$ | $7$ | $12$ |
    | --- | --- | --- | --- | --- | --- |
    | $t_1$ | $t_2$ | $t_3$ | $t_4$ | $t_5$ | $t_6$ |
    | $t_7$ | $t_8$ | $t_9$ | $t_{10}$ | $t_{11}$ | $t_{12}$ |
    | $t_{13}$ | $t_{14}$ | $t_{15}$ | $t_{16}$ | $t_{17}$ | $t_{18}$ |
    | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ |

    We can keep filling in this table until we reach term 100, or we can note that the term numbers in the last column of the table are always multiples of $6$. Let's try to skip ahead and think of the multiples of $6$ that are closest to $100$. Turns out that $96$ is a multiple of $6$, and so is $102$. So term $96$ and term $102$ are both $12$. We can now work backwards from term 102 to identify term 101 and term 100.

    | $5$ | $-7$ | $-12$ | $-5$ | $7$ | $12$ |
    | --- | --- | --- | --- | --- | --- |
    | $t_1$ | $t_2$ | $t_3$ | $t_4$ | $t_5$ | $t_6$ |
    | $t_7$ | $t_8$ | $t_9$ | $t_{10}$ | $t_{11}$ | $t_{12}$ |
    | $t_{13}$ | $t_{14}$ | $t_{15}$ | $t_{16}$ | $t_{17}$ | $t_{18}$ |
    | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ | $\cdots$ |
    |   |   |   |   |   | $t_{96}$ |
    |   |   |   | $t_{100}$ | $t_{101}$ | $t_{102}$ |

    The $100$<sup>th</sup> term in the sequence is $-5$.

    If the sequence had had no pattern, finding the $100$<sup>th</sup> term would have been a very long and repetitive process, unless we set up a computer program or spreadsheet to do it. For a question like this, it's better if we can directly relate each term in the sequence to its term number without having to know any of the previous terms. We'll examine this in the next section.

## The General Term of a Sequence

!!! info ""

    The general term of a sequence is an expression that is used to calculate each term, $t_n$, in a sequence directly from its term number, $n$.

The general term allows us to calculate any term in a sequence, without knowing any of the preceding terms.

### Example 8

!!! info ""

    For the sequence $t_n=\dfrac{n}{n+7}$, find $t_2$, $t_7$, and $t_{15}$.

??? success "Solution"

    $t_n=\dfrac{n}{n+7}$ is the general term of this sequence.

    To find $t_2$, substitute $n=2$:

    $$
    \begin{align*} t_2&=\dfrac{2}{2+7} \\[3px] &= \dfrac29 \end{align*}
    $$

    To find $t_7$, substitute $n=7$:

    $$
    \begin{align*} t_7&=\dfrac{7}{7+7} \\[3px] &= \dfrac7{14} \\[3px] &= \dfrac12 \end{align*}
    $$

    To find $t_{15}$, substitute $n=15$:

    $$
    \begin{align*} t_{15}&=\dfrac{15}{15+7} \\[3px] &= \dfrac{15}{22} \end{align*}
    $$

### Check Your Understanding 4

#### Question — Version 1

For the sequence $t_{n}=-3 n^{2}-6 n+47$, determine $t_{3}$.

#### Answer — Version 1

$t_3 = 2$

#### Feedback — Version 1

$\begin{aligned} t_{n} &=-3 n^{2}-6 n+47 \\ t_{3} &=-3(3)^{2}-6(3)+47 \\ &=-27-18+47 \\ &=2 \end{aligned}$

#### Question — Version 2

For the sequence $t_{n}=-\dfrac{840}{n}$, determine $t_{7}$.

#### Answer — Version 2

$t_7 = -120$

#### Feedback — Version 2

$\begin{aligned} t_{n} &=-\frac{840}{n} \\ t_{7} &=-\frac{840}{7} \\ &=-120 \end{aligned}$

#### Question — Version 3

For the sequence $t_{n}=(-6)^{n-4}$, determine $t_{6}$.

#### Answer — Version 3

$t_6=36$

#### Feedback — Version 3

$\begin{aligned} t_{n} &=(-6)^{n-4} \\ t_{6} &=(-6)^{6-4} \\ &=(-6)^{2} \\ &=36 \end{aligned}$

Let's do another example involving the general term of a sequence.

### Example 9

!!! info ""

    Determine and graph the first five terms of the sequence $t_n=7-3n$.

??? success "Solution"

    We can determine the first five terms of the sequence by substituting the term numbers 1 to 5 into the general term, $t_n=7-3n$.

    $\begin{aligned}t_1 &= 7-3(1) \\ &= 4\end{aligned}$

    $\begin{aligned} t_2 &= 7-3(2) \\ &= 1 \end{aligned}$

    $\begin{aligned} t_3 &= 7-3(3) \\ &= -2 \end{aligned}$

    $\begin{aligned} t_4 &= 7-3(4) \\ &= -5 \end{aligned}$

    $\begin{aligned} t_5 &= 7-3(5) \\ &= -8 \end{aligned}$

    These five terms produce a graph consisting of five points:

    ![Graph of (1, 4), (2, 1), (3, negative 2), (4, negative 5), (5, negative 8)](../../../assets/cemc/sequences-series-and-financial-literacy/130a9b2b-Example8.svg)

    Note that if we were to graph the entire sequence, the graph would consist of infinitely many more points.

### Comparing $t_n$ and $f(x)$

Here is a more extended look at the graph of the sequence $t_n=7-3n$. Let's compare it to the graph of the linear function **$f(x)=7-3x$**.

**Graph of $t_n=7-3n$**

![Graph of (1, 4), (2, 1), (3, negative 2), (4, negative 5), (5, negative 8), continuing to (10, negative 23).](../../../assets/cemc/sequences-series-and-financial-literacy/c58fa36b-tn-vs-f-x--1.svg)

**Graph of $f(x)=7-3x$**

![The function f of x = 7 minus 3x appears to be drawn through all the points of t sub n.](../../../assets/cemc/sequences-series-and-financial-literacy/6b1ad3ce-tn-vs-f-x--2.svg)

Both algebraic representations are almost identical. And the graphs are very similar, as well. You may notice that all of the points that lie on the graph of the sequence also lie on the graph of the line. In fact, the graph of the sequence is just a subset of the graph of the linear function, where the values of $x$ can only be positive whole numbers or natural numbers. That is, $x \in \mathbb{N}$. So, in fact, we can represent the sequence **$t_n=7-3n$** with the function $f(x)=7-3x$, as long as we restrict the domain to the natural numbers.

**Graph of $t_n=7-3n$**

![Graph of (1, 4), (2, 1), (3, negative 2), (4, negative 5), (5, negative 8), continuing to (10, negative 23).](../../../assets/cemc/sequences-series-and-financial-literacy/c58fa36b-tn-vs-f-x--1.svg)

$f(x)=7-3x$, with domain $x \in \mathbb{N}$

**Graph of $f(x)=7-3x$**

![The function f of x = 7 minus 3x is drawn through all the points.](../../../assets/cemc/sequences-series-and-financial-literacy/6b1ad3ce-tn-vs-f-x--2.svg)

Domain: $x \in \mathbb{R}$

The graph of **$f(x)=7-3x$** appears different because, for the linear function, the domain has not been restricted. It consists of all the real numbers. The other function, $f(x)=7-3x$, $x \in \mathbb{N}$, is an example of a discrete function.

### Discrete Functions

!!! info ""

    A discrete function is a function whose domain consists of a particular set of numbers that can be listed, such as the set of natural numbers $\mathbb{N}$.

    Graphs of discrete functions consist of distinct points (that are not connected).

Another example of a discrete function is the function $f(x)=2(x-1)(x-3)$, where $x \in \mathbb{N}$. Here we can see the points on its graph, which are limited to points with positive whole number values of $x$. Compare this to the graph of a function that is not discrete, the function $f(x)=2(x-1)(x-3)$, where $x \in \mathbb{R}$.

**Discrete Function**

![Points (1, 0), (2, negative 2), (3, 0), (4, 6), and (5, 16) are plotted.](../../../assets/cemc/sequences-series-and-financial-literacy/a3091cc2-Discrete-1.svg)​​​

$f(x)=2(x-1)(x-3)$, where $x \in \mathbb{N}$

**Not a Discrete Function**

![A parabola is drawn through the points (1, 0), (2, negative 2), (3, 0), (4, 6), and (5, 16).](../../../assets/cemc/sequences-series-and-financial-literacy/26eb7bd0-Discrete-2.svg)

$f(x)=2(x-1)(x-3)$, where $x \in \mathbb{R}$

All of the points on the discrete function are part of the graph of $f(x)=2(x-1)(x-3)$ as well, but a parabola is drawn through them since there are no restrictions on $x$.

### Sequences as Discrete Functions

!!! info ""

    As we saw earlier, sequences can be represented as discrete functions where $x$ represents the term number and $f(x)$ represents the corresponding term in the sequence.

    The domain of the function will be the set of natural numbers, $\mathbb{N}=\{1, 2, 3, 4, \dots \}$ (for an infinite sequence) or a sub-set of the natural numbers (for a finite sequence).

This gives us another way to represent a sequence algebraically, in addition to a recursion formula or a general term. Although the discrete function is directly related to the general term, in fact, it's quite straightforward to represent a sequence in function notation, if we already know or are given the general term, $t_n$.

To represent a sequence in function notation, given the general term, $t_n$:

<!-- -->

-   Replace $n$ with $x$ and replace $t_n$ with $f(x)$.
-   Remember to restrict the domain of $f(x)$ to the natural numbers.

For example, the sequence represented by $t_n=\dfrac n{n+7}$ can also be represented by $f(x)=\dfrac x{x+7}$, $x \in \mathbb{N}$.

### Example 10

!!! info ""

    Represent each sequence algebraically, using both a general term and function notation.

    <!-- -->

    a.  $1,~\sqrt 2,~\sqrt 3,~2,~\sqrt 5,\dots$
    b.  $5,~\dfrac52,~\dfrac53,~\dfrac54,~1,~\dfrac56,\dots$

#### Solution — Part A

To write a general term, we need to be able to relate each term directly to the term number. When looking at the numbers in the sequence, we notice that some of the terms include square roots. It would be nice to write all of the terms with the square root for consistency. And in fact, we can do this.

The first term, $1$, is equal to $\sqrt{1}$. And the fourth term, $2$, is equal to $\sqrt{4}$.

The sequence can be rewritten with these square roots included:

$\sqrt1,~\sqrt 2,~\sqrt 3,~\sqrt4,~\sqrt 5,\dots$

Each term is obtained by taking the square root of the term number. This means that the general term is

$t_n=\sqrt n$

We can also write this as the discrete function

$f(x)=\sqrt x$, where $x \in \mathbb{N}$

#### Solution — Part B

Again, we need to find a relationship between each term and the term number. In this sequence, many of the terms are fractions with a $5$ in the numerator. It turns out that we can write the other terms in this form as well.

The first term, $5$, is equal to $\dfrac{5}{1}$, and the fifth term, $1$, is equal to $\dfrac{5}{5}$.

So we can rewrite the sequence so that every term is a fraction, and we notice that the sequence can be re-written as

$\dfrac51,~\dfrac52,~\dfrac53,~\dfrac54,~\dfrac55,~\dfrac56,\dots$

Each term is $5$ divided by the term number.

The general term is

$t_n=\dfrac5n$

Using function notation, we represent this as

$f(x)=\dfrac5x$, where $x \in \mathbb{N}$

## Multiple Representations of Sequences

So far in this lesson, we have seen how to represent the terms of a sequence in a table or graph. We have also seen three different algebraic representations of a sequence: a recursion formula, a general term, or a discrete function. A recursion formula relates each term to at least one of the preceding terms, while the general term and discrete function relate each term directly to the term number.

In this part of the lesson, we will look at finding multiple algebraic representations for the same sequence, and explore how to represent the sequence in one form, when given another.

### Example 11

!!! info ""

    Represent the sequence $3,~9,~27,~81,~243,\dots$ with

    <!-- -->

    a.  a recursion formula.
    b.  a general term.
    c.  a discrete function.

**Solution —** **Part A**

Let's examine how each term in the sequence relates to the preceding term.

$9=3 \times 3$, so $t_2=3t_1$, $27=3 \times 9$, so $t_3=3t_2$, and so on.

Each term in the sequence is three times the preceding term.

Since each term depends on the preceding term, the recursion formula must provide one known term. This is most often the first term, $t_1=3$.

The recursion formula representing this sequence is: $t_1=3$, $t_n=3t_{n-1}$ for $n \ge 2$.

**Solution —** **Part B**

We can also note that each term is a power of $3$.

$t_1=3^1$, $t_2=3^2$, $t_3=3^3$, and so on.

Each term is obtained by evaluating a power of $3$, where the exponent is the term number, $n$.

So the general term is $t_n=3^n$.

**Solution —** **Part C**

The discrete function is almost identical to the general term: $f(x)=3^x$, where $x \in \mathbb{N}$.

Here's an example of a sequence whose algebraic representations are a little bit more difficult to identify.

### Example 12

!!! info ""

    Represent the sequence $0,~0,-2,-6,-12, \dots$ with a recursion formula, a general term, and a discrete function.

#### Solution — Recursion Formula

Giving the terms of the sequence a quick glance, we can see that there is no common difference or ratio. That is, the terms don't increase or decrease by the same number each time. And the terms can't be generated by multiplying or dividing the previous term by the same number every time. The relationship between a term and the preceding term is a little more complicated.

Even though the differences between the terms are not the same, there still might be a pattern in them that might help us define the sequence. So let's calculate the first differences. We can organize our thinking by entering the terms into a table where the first column is for the term number, the second is for the terms themselves, and the last is for the first differences.

<table>      <thead> <tr> <th>&#92;(n&#92;)</th> <th>&#92;(t&#95;n&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(-12&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Each of these differences is a multiple of $-2$.

$\begin{aligned} t_2&= t_1 - 0 \\ &= t_1 - 2(0) \end{aligned}$

$\begin{aligned} t_3&= t_2 -2 \\ &= t_2 -2(1) \end{aligned}$

$\begin{aligned} t_4&= t_3 -4 \\ &= t_3 - 2(2) \end{aligned}$

$\begin{aligned} t_5&= t_4 -6 \\ &= t_4 -2(3) \end{aligned}$

This is enough for us to identify a consistent pattern in the terms of the sequence.

Each term consists of the previous term, subtracted by a multiple of $2$.

<!-- -->

-   We can also see that for term two, the $2$ is multiplied by $0$.
-   For term three, the $2$ is multiplied by $1$.
-   For term four, the $2$ is multiplied by $2$.

<table> <thead> <tr> <th>&#92;(n&#92;)</th> <th>&#92;(t&#95;n&#92;)</th> <th>First Difference</th> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(0=-2(0)&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2=-2(1)&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-4=-2(2)&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-6=-2(3)&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(-12&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </thead> </table>

The $2$ is multiplied by a number that is two less than the term number ​​(​$n-2$), which is represented by the expression $n -2$.

Therefore, the recursion formula is $t_1=0$, $t_n=t_{n-1}-2(n-2)$ for $n \ge 2$.

#### Solution — General Term and Function Notation

Let's move on to the general term in the discrete function. These will both relate the term directly to its term number. So far, the connection between these two things is not necessarily obvious. However, in developing the recursion formula, we found the first differences, and found that there was a pattern in these differences.

In fact, if we calculate the second differences, we find that they're all constant at $-2$.

<table>       <thead> <tr> <th>&#92;(n&#92;) or &#92;(x&#92;)</th> <th> <p>&#92;(t&#95;n&#92;) or &#92;(f(x)&#92;)</p> </th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;({1}&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;({-2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;({-2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td rowspan="2">&#92;({-2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(-12&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

!!! info ""

    Recall

    If a function has constant second differences, the function is quadratic.

So the terms in the sequence can be represented by a discrete quadratic function, $f(x)$, where $x$ is the term number.

Since $f (x)$ is $0$ when $x =1$ and when $x =2$, the zeros of the function are ‌$1$ and ‌$2$. So, in factored form, the function is written as

$f(x)=a(x-1)(x-2)$

We can use another term to calculate to find the value of $a$. Since term 3 is $-2$, $f(3)=-2$. Substitute these values into the function and solve:

$\begin{aligned} -2 &=a(3-1)(3-2) \\ -2 &=a(2)(1) \\ -2 &=2 a \\ a &=-1 \end{aligned}$

Therefore, the function representing the sequence is $f(x)=-(x-1)(x-2)$, where $x \in \mathbb{N}$.

We can write the general term based on the discrete function. The general term is $t_n=-(n-1)(n-2)$.

### Example 13

!!! info ""

    Find a recursion formula for the sequence represented by $t_n=\dfrac32n^2+\dfrac32n-13$.

??? success "Solution"

    From the general term, we can see that the sequence can be represented by a discrete quadratic function.

    There will be no common difference between the terms, but there will be a pattern in the first differences (since the second differences will be constant).\
    To find this pattern, evaluate some of the terms in the sequence:

    $\begin{aligned} t_1&=\dfrac32(1)^2+\dfrac32(1)-13 \\ &= -10 \end{aligned}$

    $\begin{aligned} t_2&=\dfrac32(2)^2+\dfrac32(2)-13 \\ &= -4 \end{aligned}$

    $\begin{aligned} t_3&=\dfrac32(3)^2+\dfrac32(3)-13 \\ &= 5 \end{aligned}$

    $\begin{aligned} t_4&=\dfrac32(4)^2+\dfrac32(4)-13 \\ &= 17 \end{aligned}$

    The first four terms of the sequence are $-10$, $-4$, $5$, and $17$.

    To find a relationship between each term and the preceding term, we can use a table to examine the first differences:

    <table>     <thead> <tr> <th>&#92;(t&#95;n&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-10&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(17&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Each of the first differences is a multiple of $3$. So each term is obtained by adding a multiple of $3$ to the previous term.

    More specifically:

    <!-- -->

    -   $t_2$ is obtained by adding $6$ to $t_1$, so $t_2=t_1+6$, or $t_2=t_1+3(2)$.
    -   $t_3$ is obtained by adding $9$ to $t_2$, so $t_3=t_2+9$, or $t_3=t_2+3(3)$.
    -   $t_4$ is obtained by adding $12$ to $t_3$, so $t_4=t_3+12$, or $t_4=t_3+3(4)$.

    Notice that the $3$ is always multiplied by the term number!

    This means that the $n$<sup>th</sup> term ($t_n$) will be the previous term ($t_{n-1}$) plus $3n$.

    Since each term depends on one previous term, we also need to provide one known term in the recursion formula. This can be the first term: $t_1=-10$.

    So altogether, the recursion formula is: $t_1=-10$, $t_n=t_{n-1}+3n$ for $n \ge 2$.

### Example 14

!!! info ""

    Determine $t_{50}$ in the sequence $t_1=\dfrac13$, $t_n=t_{n-1}-\dfrac1{(n+1)(n+2)}$ for $n \ge 2$.

??? success "Solution"

    To find $t_{50}$ using the recursion formula, we would need to find each of the $49$ previous terms. It would be best if we could find the general term for this sequence so that we can calculate the $50$<sup>th</sup> term directly.

    To do this, evaluate the first few terms of the sequence to identify any patterns:

    We are given that $t_1=\dfrac13$.

    Use $t_1=\dfrac13$ and $n=2$ to evaluate $t_2$:

    $\begin{aligned} t_2&=t_1-\dfrac1{(2+1)(2+2)}\\ &= \dfrac13 - \dfrac1{12} \\ &= \dfrac14 \end{aligned}$

    Use $t_2=\dfrac14$ and $n=3$ to evaluate $t_3$:

    $\begin{aligned} t_3&=t_2-\dfrac1{(3+1)(3+2)}\\ &= \dfrac14 - \dfrac1{20} \\ &= \dfrac15 \end{aligned}$

    Use $t_3=\dfrac15$ and $n=4$ to evaluate $t_4$:

    $\begin{aligned} t_4&=t_3-\dfrac1{(4+1)(4+2)}\\ &= \dfrac15 - \dfrac1{30} \\ &= \dfrac16 \end{aligned}$

    We have found the first four terms of the sequence to be $\dfrac13$, $\dfrac14$, $\dfrac15$, and $\dfrac16$.

    Each term is a fraction with $1$ in the numerator, while the denominator changes depending on the term.

    In fact, the denominator is always $2$ greater than the term number, or $n+2$.

    So the general term for this sequence is $t_n=\dfrac1{n+2}$.

    (Note: It is possible to show that this formula satisfies $t_n=t_{n-1}-\dfrac1{(n+1)(n+2)}$.)

    Use the general term to evaluate $t_{50}$:

    $\begin{aligned} t_{50}&= \dfrac1{50+2} \\ &=\dfrac1{52} \end{aligned}$

### Example 15

!!! info ""

    In a previous example, we found two different recursion formulas for the sequence $2,~3,~5,~9,~17,~33,\dots$.

    <!-- -->

    -   $t_1=2$, $t_n=t_{n-1}+2^{n-2}$ for $n \ge 2$, and
    -   $t_1=2$, $t_n=2t_{n-1}-1$ for $n \ge 2$.

    Equate these two formulas and simplify to find the general term of the sequence.

??? success "Solution"

    Equating the two formulas produces the equation $t_{n-1}+2^{n-2}=2t_{n-1}-1$.

    Subtract $t_{n-1}$ from both sides of this equation:

    $2^{n-2}=t_{n-1}-1$

    Rearrange the result:

    $t_{n-1}=2^{n-2}+1$

    This formula can be used to calculate any term in the sequence.

    For example,

    $\begin{aligned} t_{2-1}&=t_1 \\&=2^{2-2}+1 \\ &= 2^0+1 \\ &= 1+1 \\ &= 2 \end{aligned}$

    This is the correct first term. \
    We can write a formula for $t_n$, instead of $t_{n-1}$, by noticing that **the exponent on the 2** is always **one less than the term number**.

    <!-- -->

    -   For $t_{n-1}$, the exponent on the $2$ is $n-2$.
    -   So for $t_n$, the exponent on the $2$ should be $n-1$.

    Therefore, the general term for the sequence is $t_n=2^{n-1}+1$.

    (It is possible to check that this formula produces all of the correct terms in the sequence.)

    Take a moment to consider why the strategy we used in this example worked. Is it always possible to find the general term this way if you have two different recursion formulas? Why or why not?

### Summary of Algebraic Representations of a Sequence

In this lesson, we discussed three different types of algebraic representations for a sequence: a recursion formula, a general term, and a discrete function. For some sequences, it is equally easy to write all three of these types of representations. For other sequences, a recursion formula is much simpler to write than a general term or discrete function, and vice-versa.

It is important to keep in mind that each type of representation has its own benefits and provides different information about the sequence. Here is a summary of some of those features:

<table> <thead> <tr> <th>Representation</th> <th>Features</th> </tr> </thead> <tbody> <tr> <td><strong>Recursion Formula</strong></td> <td> <ul> <li>Highlights the relationship between a term and at least one of the previous terms.</li> <li>The formula must include at least one known term to generate a particular sequence.</li> <li>In most cases, to evaluate a term you must have evaluated all of the previous terms.</li> </ul> </td> </tr> <tr> <td><strong>General Term</strong></td> <td> <ul> <li>Relates a term directly to its term number.</li> <li>In this form, the type of relationship (i.e., linear, quadratic, square root) is made clear.</li> <li>It is possible to evaluate any term in the sequence without knowing any of the previous terms.</li> </ul> </td> </tr> <tr> <td><strong>Discrete Function</strong></td> <td> <ul> <li>Same features as the general term.</li> <li>The domain must be restricted to the natural numbers (or a subset of the natural numbers).</li> </ul> </td> </tr> </tbody> </table>

### Check Your Understanding 5

#### Question

What are some different ways a sequence can be represented?

Match each cell in the table with the appropriate option from the options provided.

| Sequence | Recurision Formula | General Term | Discete Function |
| --- | --- | --- | --- |
| $160,~156,~152,\ldots$ | Cell 1 | Cell 2 | Cell 3 |
| $160,~152,~140,\ldots$ | Cell 4 | Cell 5 | Cell 6 |
| $160,~80,~\frac{160}{3},\ldots$ | Cell 7 | Cell 8 | Cell 9 |

**Options**

<!-- -->

a.  $t_{1}=160$, $t_{n}=t_{n-1}-4 n$ for $n \geq 2$
b.  $f(x)=\dfrac{160}{x}$, where $x \in \mathbb{N}$
c.  $f(x)=-4 x+164$, where $x \in \mathbb{N}$
d.  $t_{1}=160$, $t_{n}=t_{n-1}-\dfrac{160}{n(n-1)}$ for $n \geq 2$
e.  $t_n = \dfrac{160}{n}$
f.  $t_n = 164 - 4n$
g.  $f(x)=-2 x^{2}-2 x+164$, where $x \in \mathbb{N}$
h.  $t_{1}=160$, $t_{n}=t_{n-1}-4$ for $n \geq 2$
i.  $t_{n}=-2 n^{2}-2 n+164$

**Hints:**

<!-- -->

-   **Recursion Formula**: Consider how each term is related to the preceding term. Try evaluating $t_{2}$ using one of the recursion formulas to help you differentiate between the sequences.
-   **General Term**: Consider how each term is related to the term number. Try evaluating $t_{2}$ using one of the general terms to help you differentiate between the sequences.
-   **Discrete Function**: The discrete function is almost identical to the general term. Replace $n$ with $x$ and replace $t_{n}$ with $f(x)$ . Remember also to restrict the domain.

??? success "Answer"

    <!-- -->

    -   Cell 1: H. $t_{1}=160$, $t_{n}=t_{n-1}-4$ for $n \geq 2$
    -   Cell 2: F. $t_n = 164 - 4n$
    -   Cell 3: C. $f(x)=-4 x+164$, where $x \in \mathbb{N}$
    -   Cell 4: A. $t_{1}=160$, $t_{n}=t_{n-1}-4 n$ for $n \geq 2$
    -   Cell 5: I. $t_{n}=-2 n^{2}-2 n+164$
    -   Cell 6: G. $f(x)=-2 x^{2}-2 x+164$, where $x \in \mathbb{N}$
    -   Cell 7: D. $t_{1}=160$, $t_{n}=t_{n-1}-\dfrac{160}{n(n-1)}$ for $n \geq 2$
    -   Cell 8: E. $t_n = \dfrac{160}{n}$
    -   Cell 9: B. $f(x)=\dfrac{160}{x}$, where $x \in \mathbb{N}$

#### Interactive Version

[Representations of Sequences](https://ggbm.at/trwmvcsp)

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A sequence of numbers can be represented by a table or a graph.

    -   Each term in a recursive sequence can be defined based on one or more of the preceding terms.

        <!-- -->

        -   This type of sequence can be described algebraically with a recursion formula, which describes how to calculate a term from the preceding term(s), and includes at least one known term (usually $t_1$).

    -   The general term of a sequence relates a term, $t_n$, directly to its term number, $n$.

    -   If a sequence has a general term, it can also be represented by a discrete function $f(x)$, where $x$ is a natural number representing the term number.

    -   Some sequences lend themselves to a particular type of algebraic representation, while others can be represented in multiple ways. Here are some features of each type of representation:

        <table> <thead> <tr> <th>Representation</th> <th>Features</th> </tr> </thead> <tbody> <tr> <td><strong>Recursion Formula</strong></td> <td> <ul> <li>Highlights the relationship between a term and at least one of the previous terms</li> <li>In most cases, to evaluate a term you must have evaluated all of the previous terms</li> </ul> </td> </tr> <tr> <td><strong>General Term</strong></td> <td> <ul> <li>Relates a term directly to its term number</li> <li>In this form, the type of relationship (i.e., linear, quadratic, square root) is made clear</li> <li>It is possible to evaluate any term in the sequence without knowing any of the previous terms</li> </ul> </td> </tr> <tr> <td><strong>Discrete Function</strong></td> <td> <ul> <li>Same features as the general term</li> <li>The domain must be restricted to the natural numbers (or a subset of the natural numbers)</li> </ul> </td> </tr> </tbody> </table>

### Take It With You

You may have noticed that many sequences are defined recursively as $t_n=t_{n-1}+f(n)$, where $f(n)$ is some function involving the term number. An example of this is $t_n=t_{n-1}+2^{n-2}$ for $n \ge 2$. In this sequence, we would define $f(n)=2^{n-2}$.

If the pattern in the sequence $t_n=t_{n-1}+f(n)$ for $n \ge 2$ is **quadratic**, what type of function is $f(n)$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Introduction to Sequences.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Recursive Sequences.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Recursive Sequences.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* The General Term of a Sequence.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Multiple Representations of Sequences.

<div class="applet" style="aspect-ratio: 960 / 650"><iframe src="https://www.geogebra.org/material/iframe/id/trwmvcsp/width/960/height/650/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/trwmvcsp)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/trwmvcsp](https://ggbm.at/trwmvcsp)</small>

## Exercises

1.  Each graph represents the first five terms of a sequence. Based on the graph, write the general term for the sequence.

    <!-- -->

    a.  ![Points (1, 7), (2, 6.5), (3, 6), (4, 5.5), (5, 5) are plotted.](../../../assets/cemc/sequences-series-and-financial-literacy/c2ce137d-Q1a.svg)
    b.  ![Points (1, 3), (2, 0), (3, negative 1), (4, 0), (5, 3) are plotted](../../../assets/cemc/sequences-series-and-financial-literacy/7975428d-Q1b.svg)

2.  A sequence is defined as $t_n=\dfrac{2n}{n+1}$.

    <!-- -->

    a.  Determine the first ten terms of the sequence and use them to draw the graph of the sequence.
    b.  As the values of $n$ become large, what value do the terms of the sequence appear to be approaching?
    c.  Evaluate $t_{100}$ and $t_{10~000}$ to test your claim from part b).

3.  The Fibonacci sequence discussed in the lesson is defined by the recursion formula $t_1=1$, $t_2=1$, $t_n=t_{n-1}+t_{n-2}$ for $n \ge 3$.

    <!-- -->

    a.  Consider a similar sequence defined by $u_1=1$, $u_2=3$, $u_n=u_{n-1}+u_{n-2}$ for $n \ge 3$.

        Write out the first five terms of this sequence.

    b.  Define a third sequence as follows: $v_n=t_n-u_n$. Write out the first five terms of this new sequence.

    c.  Write a recursion formula for the sequence $v_n$.

4.  Given the sequence with general term $t_n=\dfrac{3^n-1}{2}$.

    <!-- -->

    a.  Determine the first five terms of the sequence.
    b.  Determine a recursion formula representing the sequence.

5.  A sequence is defined as $t_1=1$, $t_n=t_{n-1}+2n-1$, for $n \ge 2$.

    <!-- -->

    a.  Determine the first five terms of the sequence.
    b.  Determine the general term of the sequence.

6.  Two secret agents send messages using an agreed upon code. First, they write each letter in the message with its corresponding number, where $A=1,~B=2, \ldots, ~Z=26$ and $0$ is used to represent a space. Then, for each number in the message, they multiply it by $3$ and then subtract $4$. They repeat this many times, and when they send the message, they include the number of repetitions after the last number in the message.

    <!-- -->

    a.  Let $t_n$ represent the number that represents a letter in the message after $n$ repetitions of the coding algorithm, where $t_0$ is the original letter in the message. Describe $t_n$ using a recursion formula.

    b.  Below is a message sent between the secret agents. Decode it.

        **191 -52 -25 299 -52 488 164 83 -52 569 -25 272 434 515 461 3**

    c.  Consider any message encoded using three repetitions of the coding algorithm. Find a formula that expresses $t_{n-3}$ in terms of $t_n$, so that you could find $t_0$ directly if you know $t_3$.

7.  Jamie is saving her pennies, literally. She starts by putting four pennies in a bucket. The next day she puts in $1$ more than the previous day. The day after that she puts in $3$ more than the previous day. She continues like this, increasing the number of pennies by the next odd number every day.

    <!-- -->

    a.  Write a recursion formula to represent this situation.
    b.  Write a discrete function to represent this situation.
    c.  How many pennies will she need to put in her bucket on the $100$<sup>th</sup> day of penny saving?

8.  Consider the sequence $1,~11, ~111, ~1111, ~11~111, \ldots$ where each term is a number whose only digits are $1$s, and each term has one more digit than the previous term.

    <!-- -->

    a.  Write two different recursion formulas representing this sequence.
    b.  Find the general term for this sequence by setting the two recursion formulas from part a) equal to each other.
    c.  Find the general term for the sequence $3, ~33, ~333, ~3333, ~33~333, \ldots$ where each term is a number whose only digits are $3$s, and each term has one more digit than the previous term.

9.  The first four terms of a sequence are $5, ~8, ~14, ~23,\ldots$.

    Here is one recursion formula that produces these four terms: $t_1=5$, $t_2=8$, $t_n=t_{n-1}+t_{n-2}+1$, for $n \ge 3$.

    <!-- -->

    a.  Use first differences to find another recursion formula that produces these four terms.
    b.  Do the two recursion formulas produce the exact same sequence? How do you know?

10. In the lesson, you saw that the sequence defined by $t_1=5$, $t_2=-7$, $t_n=t_{n-1}-t_{n-2}$ for $n \ge 3$ consisted of a repeating block of six numbers (i.e., $t_1$ to $t_6$ were the same as $t_7$ to $t_{12}$, and so on).

    <!-- -->

    a.  Show that any sequence, where $t_1=a$, $t_2=b$, and $t_n=t_{n-1}-t_{n-2}$ for $n \ge 3$ will consist of a repeating block of **at most** six numbers.
    b.  Under what conditions will the sequence $t_1=a$, $t_2=b$, and $t_n=t_{n-1}-t_{n-2}$ for $n \ge 3$ consist of a repeating block of **less than** six numbers? Justify your answer.

??? success "Answers"

    1.  <!-- -->

        a.  $t_n=-0.5n+7.5$ (or $t_n=7.5-0.5n$)
        b.  $t_n=(n-2)(n-4)$ (factored form), $t_n=n^2-6n+8$ (standard form), or $t_n=(n-3)^2-1$ (vertex form)

    2.  <!-- -->

        a.  $t_1=1$, $t_2=\dfrac43$, $t_3=\dfrac32$, $t_4=\dfrac85$, $t_5=\dfrac53$, $t_6=\dfrac{12}7$, $t_7 = \dfrac74$, $t_8 = \dfrac{16}9$, $t_9 =\dfrac95$, $t_{10}= \dfrac{20}{11}$.

            ![A curve that passes through the ten points as well as the origin.](../../../assets/cemc/sequences-series-and-financial-literacy/10ca901e-Q2.svg)

        b.  $2$

        c.  $t_{100}\approx 1.98$, $t_{10~000} \approx 1.9998$. Both are close to but below $2$.

    3.  <!-- -->

        a.  $u_1=1$, $u_2=3$, $u_3= 4$, $u_4= 7$, and $u_5=11$.
        b.  $v_1=0$ , $v_2=-2$, $v_3= -2$, $v_4= -4$, and $v_5=-6$.
        c.  $v_1=0$, $v_2=-2$, $v_n=v_{n-1}+v_{n-2}$ for $n \ge 3$.

    4.  <!-- -->

        a.  $t_1=1$, $t_2=4$, $t_3= 13$, $t_4= 40$, and $t_5=121$.
        b.  $t_1=1$, $t_n=t_{n-1}+3^{n-1}$ for $n \ge 2$ **or** $t_1=1$, $t_n=3t_{n-1}+1$ for $n \ge 2$.

    5.  <!-- -->

        a.  $t_1=1$, $t_2=4$, $t_3=9$, $t_4=16$, $t_5=25$
        b.  $t_n=n^2$

    6.  <!-- -->

        a.  $t_n=3t_{n-1}-4$ for $n \ge 1$.
        b.  The message is "**I AM THE WALRUS**".
        c.  $t_{n-3}=\dfrac{t_n+52}{27}$ for $n \ge 3$ (and specifically, $t_0=\dfrac{t_3+52}{27}$).

    7.  <!-- -->

        a.  $t_1=4$, $t_n=t_{n-1}+2n-3$ for $n \ge 2$.
        b.  $f(x)=(x-1)^2+4$ for $x \in \mathbb{N}$ (in vertex form. Other forms are possible.)
        c.  $9805$

    8.  <!-- -->

        a.  $t_1=1$, $t_n=10t_{n-1}+1$ for $n \ge 2$, and $t_1=1$, $t_n=t_{n-1}+10^{n-1}$ for $n \ge 2$.
        b.  $t_n=\dfrac{10^n-1}9$
        c.  $t_n=\dfrac{10^n-1}3$

    9.  <!-- -->

        a.  $t_1=5$, $t_n=t_{n-1}+3(n-1)$ for $n \ge 2$
        b.  The two recursion formulas **do not** produce the same sequence. One formula gives $t_5=38$ while the other gives $t_5=35$.

    10. <!-- -->

        a.  See solutions for proof.
        b.  If all the terms in the sequence are $0$. See solutions for justification.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Substitute $n=1$ into $t_n=\dfrac{2n}{n+1}$ to find $t_1:$

            $\begin{aligned}t_1&= \dfrac{2(1)}{1+1} \\ &= \dfrac22 \\ &=1\end{aligned}$

            Similarly, $t_2=\dfrac43$, $t_3=\dfrac32$, $t_4=\dfrac85$, $t_5=\dfrac53$, $t_6=\dfrac{12}7$, $t_7 = \dfrac74$, $t_8 = \dfrac{16}9$, $t_9 =\dfrac95$, and $t_{10}= \dfrac{20}{11}$.

            Here is the graph of these ten terms:

            ![A curve passing through the ten points and passing through the origin.](../../../assets/cemc/sequences-series-and-financial-literacy/10ca901e-Q2.svg)

        b.  The terms keep increasing as $n$ gets larger; however, the difference between terms gets smaller as $n$ gets larger. In fact, on our graph, the terms keep getting closer and closer to $2$, without going over that value.

            ![A horizontal line is drawn above the cure at y = 2.](../../../assets/cemc/sequences-series-and-financial-literacy/c07a632a-Q2b.svg)

            Therefore, it appears that the value of $t_n$ approaches $2$ as the value of $n$ becomes large.

        c.  Substituting in the value for $t$:

            $\begin{aligned} t_{100} &= \dfrac{2(100)}{100+1} \\ &= \dfrac{200}{101} \\ &\approx 1.98 \end{aligned}$

            and

            $\begin{aligned} t_{10~000} &= \dfrac{2(10~000)}{10~000+1} \\ &= \dfrac{20~000}{10~001} \\ &\approx 1.9998 \end{aligned}$

            These terms are close to $2$ but are not greater than $2$. This supports our claim that, as $n$ gets larger, $t_n$ approaches $2$. (Note, however, that we haven't **proven** this fact.)

            **Extension: Convergent and Divergent Sequences**

            The sequence $t_n=\dfrac{2n}{n+1}$ has the property that as the term number (or index) $n$ becomes large, the terms of the sequence each approach or **converge** to a specific number, $L=2$.

            We say that this sequence is **convergent** and call the number $L$ the **limit** of the sequence.

            Consider why this is the case.

            $\dfrac{2n}{n+1}$ can be re-written as $\dfrac{2n}{n+1} = \dfrac{2(n+1)-2}{n+1} = 2 - \dfrac2{n+1}$.

            Since $n \gt 0$, $\dfrac2{n+1} \gt 0$. It follows that $2- \dfrac2{n+1}$ will always be less than $2$.

            However, as $n$ gets larger, $n+1$ gets larger and $\dfrac2{n+1}$ gets smaller.

            That is, the number being subtracted from $2$ gets smaller, and so $2- \dfrac2{n+1}$ gets closer to $2$.

            In contrast, as the term number (or index) $n$ of the sequence $t_n=n^2$ increases, we say that the terms **grow without bounds** and therefore do not approach a finite number $L$.

            Since no such $L$ exists, then we say that the sequence **diverges** or that the sequence is **divergent**.

            In this sequence, the terms approach $\infty$ as the index $n$ increases, and therefore we say that the sequence has no limit.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Substitute $n=1$ into $t_n=\dfrac{3^n-1}{2}$ to find $t_1$:

            $\begin{aligned} t_1&=\dfrac{3^1-1}{2}\\ &= \dfrac{3-1}2\\ &= \dfrac22 \\ &= 1\end{aligned}$

            Similarly, $t_2=4$, $t_3= 13$, $t_4= 40$, and $t_5=121$.

        b.  **Recursion Formula 1**

            If the relationship between a term and the previous term is not clear, we can examine the first differences to see if we can find a pattern.

            <table>     <thead> <tr> <th>&#92;(t&#95;n&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(13&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(27&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(40&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(81&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(121&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            Each of the first differences is a power of $3$. So each term is obtained by adding a power of $3$ to the previous term.

            More specifically:

            <!-- -->

            -   $t_2$ is obtained by adding $3$ to $t_1$, so $t_2=t_1+3$, or $t_2=t_1+3^1$.
            -   $t_3$ is obtained by adding $9$ to $t_2$, so $t_3=t_2+9$, or $t_3=t_2+3^2$.
            -   $t_4$ is obtained by adding $27$ to $t_3$, so $t_4=t_3+27$, or $t_4=t_3+3^3$.
            -   $t_5$ is obtained by adding $81$ to $t_4$, so $t_5=t_4+81$, or $t_5=t_4+3^4$.

            Notice that the exponent on the $3$ is always **one less** than the term number.

            So $t_n=t_{n-1}+3^{n-1}$.

            Altogether, the sequence can be defined as $t_1=1$, $t_n=t_{n-1}+3^{n-1}$ for $n \ge 2$.

            **Recursion Formula 2**

            You may have noticed a different relationship between each term and the previous term.

            For example,

            <!-- -->

            -   $t_2=4$, or $t_2=3(1)+1 =3t_1+1$
            -   $t_3=13$, or $t_3=3(4)+1 =3t_2+1$
            -   $t_4=40$, or $t_4=3(13)+1=3t_3+1$
            -   $t_5=121$, or $t_5=3(40)+1=3t_4+1$

            Each term is obtained by multiplying the previous term by $3$, then adding $1$.

            Therefore, the sequence can also be defined as $t_1=1$, $t_n=3t_{n-1}+1$ for $n \ge 2$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Each term is obtained by multiplying the previous term by three and then subtracting four.

            Thus, $t_n=3t_{n-1}-4$ for $n \ge 1$.

        b.  The last number in the message is **3**. This means that three repetitions of the coding algorithm are applied to the message. Each number in the message represents $t_3$. We can use the recursion formula to determine $t_2$, then $t_1$, and finally the original letter $t_0$.

            To help with this, we can re-arrange the recursion formula:

            $\begin{aligned} t_n&=3t_{n-1}-4 \\ t_n + 4 &= 3t_{n-1} \\ \dfrac{t_n+4}3&= t_{n-1} \\ t_{n-1} &= \dfrac{t_n+4}3 \end{aligned}$

            Start with the first number in the message, **191**. This is $t_3$.

            Use $t_3=191$ to solve for $t_2$:

            $\begin{aligned} t_2 &= \dfrac{t_3+4}3 \\ &= \dfrac{191+4}3 \\ &= \dfrac{195}3 \\ &= 65 \end{aligned}$

            Use $t_2=65$ to solve for $t_1$:

            $\begin{aligned} t_1 &= \dfrac{t_2+4}3 \\ &= \dfrac{65+4}3 \\ &= \dfrac{69}3 \\ &= 23 \end{aligned}$

            Use $t_1=23$ to solve for $t_0$:

            $\begin{aligned} t_0 &= \dfrac{t_1+4}3 \\ &= \dfrac{23+4}3 \\ &= \dfrac{27}3 \\ &= 9 \end{aligned}$

            We obtain $t_0=9$, which means that the first letter in the message is "**I**".

            We will then repeat this for the rest of the numbers in the message (except the **3** at the end, which is only there to indicate the number of repetitions) to obtain the value of $t_0$ for each of the given values of $t_3$. This will give us the following numbers:

            **9 0 1 13 0 20 8 5 0 23 1 12 18 21 19**

            Now we can map these back to their corresponding letters in the alphabet to reveal the secret message:

            |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            | 9 | 0 | 1 | 13 | 0 | 20 | 8 | 5 | 0 | 23 | 1 | 12 | 18 | 21 | 19 |
            | I |   | A | M |   | T | H | E |   | W | A | L | R | U | S |

            The message is: **I AM THE WALRUS**.

        c.  We know that $t_n=3t_{n-1}-4$ for $n \ge 1$.

            This means that $t_{n-1}=3t_{n-2}-4$ for $n \ge 2$.

            So for $n \ge 2$,

            $\begin{aligned} t_n&=3t_{n-1}-4 \\ &= 3(3t_{n-2}-4)-4 \\ &= 9t_{n-2}-12-4 \\ &= 9t_{n-2}-16\end{aligned}$

            It is also true that $t_{n-2}=3t_{n-3}-4$ for $n \ge 3$.

            So for $n \ge 3$,

            $\begin{aligned} t_n&=9t_{n-2}-16 \\ &= 9(3t_{n-3}-4)-16 \\ &= 27t_{n-3}-36-16 \\ &= 27t_{n-3}-52 \end{aligned}$

            This can be rearranged for $t_{n-3}$:

            $\begin{aligned} t_n &= 27t_{n-3}-52 \\ t_n+52 &= 27t_{n-3} \\ \dfrac{t_n+52}{27}&= t_{n-3} \\ t_{n-3} &= \dfrac{t_n+52}{27} \end{aligned}$

            Therefore, $t_{n-3}=\dfrac{t_n+52}{27}$ for $n \ge 3$ (and specifically, $t_0=\dfrac{t_3+52}{27}$).

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  One way to write a recursion formula is to notice that each term (after the first) can be obtained by multiplying the previous term by $10$, and then adding $1$.

            For example,

            <!-- -->

            -   $t_1=1$,
            -   $t_2=11$, or $t_2=10(1)+1=10t_1+1$,
            -   $t_3=111$, or $t_3=10(11)+1 = 10t_2+1$,

            and so on.

            Thus, one recursion formula is $t_1=1$, $t_n=10t_{n-1}+1$ for $n \ge 2$.

            Another way to write a recursion formula is to recognize that each term (after the first) can be obtained by adding a power of $10$ to the previous term.

            <!-- -->

            -   $t_1=1$
            -   $t_2=11$, or $t_2=1+10=t_1+10^1$
            -   $t_3=111$, or $t_3=11+100 =t_2+10^2$
            -   $t_4=1111$, or $t_4=111+1000 =t_3+10^3$

            Note that the exponent on the $10$ is one less than the term number.

            Thus, another recursion formula is $t_1=1$, $t_n=t_{n-1}+10^{n-1}$ for $n \ge 2$.

        b.  The two recursion formulas are $t_n=10t_{n-1}+1$ and $t_n=t_{n-1}+10^{n-1}$.

            Setting them equal to each other and isolating $t_{n-1}$ gives:

            $\begin{aligned} 10t_{n-1}+1&=t_{n-1}+10^{n-1}\\ 9t_{n-1}&= 10^{n-1}-1 \\ t_{n-1} &= \dfrac{10^{n-1}-1}9\end{aligned} \\$

            We can write an expression for $t_n$ by noting that the exponent on the $10$ matches the term number.

            Therefore, $t_n=\dfrac{10^n-1}9$.

            (Note we can check that this general term produces the required terms in the sequence.)

        c.  Each of the terms in the sequence $3, ~33, ~333, ~3333, ~33~333, \ldots$ are $3$ times the terms in the sequence $1, ~11, ~111, ~1111, ~11~111, \ldots$.

            This means that the general term for $3, ~33, ~333, ~3333, ~33~333, \ldots$ will be $3$ times the general term for $1, ~11, ~111, ~1111, ~11~111, \ldots$.

            So, the general term for $3, ~33, ~333, ~3333, ~33~333,\ldots$ is $t_n=3 \left(\dfrac{10^n-1}9 \right)$, or $t_n=\dfrac{10^n-1}3$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Consider the sequence $t_1=a$, $t_2=b$, and $t_n=t_{n-1}-t_{n-2}$ for $n \ge 3$.

            If $t_1=a$ and $t_2=b$, we can find expressions for other terms.

            <!-- -->

            -   $\begin{aligned} t_3&=t_2-t_1 \\&=b-a \end{aligned}$
            -   $\begin{aligned} t_4&=t_3-t_2 \\ &=b-a-b \\ &= -a \end{aligned}$
            -   $\begin{aligned} t_5&=t_4-t_3 \\ &=-a-(b-a) \\ &= -b \end{aligned}$
            -   $\begin{aligned} t_6&=t_5-t_4 \\ &=-b-(-a) \\ &= a-b \end{aligned}$
            -   $\begin{aligned} t_7&=t_6-t_5 \\ &=a-b-(-b) \\ &= a \end{aligned}$
            -   $\begin{aligned} t_8&=t_7-t_6 \\ &=a-(a-b) \\ &=b \end{aligned}$

            Since $t_1=t_7$ and $t_2=t_8$, the rest of the terms from $t_9$ to $t_{12}$ will be the same as $t_3$ to $t_6$ and the sequence will continue to repeat after that.

            Thus, the sequence always repeats after six terms; that is, it will repeat in blocks of at most six.

        b.  Since the sequence definitely repeats after six terms, the only other possibilities are that it repeats after $1$, $2$, or $3$ terms (since those numbers all divide $6$).

            Let's check each of these cases using the expressions we found in part a).

            **Case 1: The sequence repeats after $1$ term (i.e., the sequence consists of only one number)**

            If the sequence repeats after $1$ term, all of the terms need to be equal.

            If all the terms in the sequence are equal, we have that $t_1=t_2$. So $a=b$.

            However, this means that $t_3=b-a=0$.

            Since all the terms in the sequence are equal, all of the other terms must be $0$ also.

            Therefore, the only possible way that this sequence can repeat after $1$ term is if all terms are $0$.

            **Case 2: The sequence repeats after $2$ terms**

            If the sequence repeats after $2$ terms, $t_1=t_3=t_5$ and $t_2=t_4=t_6$.

            If $t_1=t_3$, $a=b-a$, or $2a=b$.

            But if we also have $t_3=t_5$, $b-a=-b$, or $2b=a$.

            It is only possible to have $2a=b$ and $2b=a$ if $a=0$ and $b=0$.

            If $t_1=0$ and $t_2=0$, all of the remaining terms in the sequence will be $0$.

            Therefore, the sequence will only repeat in blocks of two if all terms are $0$.

            **Case 3: The sequence repeats after $3$ terms**

            If the sequence repeats after $3$ terms, $t_1=t_4$, $t_2=t_5$, and $t_3=t_6$.

            $t_1=t_4$ implies that $a=-a$. However, this is only possible if $a=0$.

            $t_2=t_5$ implies that $b=-b$. This is only possible if $b=0$.

            Again, if $t_1=0$ and $t_2=0$, all of the remaining terms in the sequence will be $0$.

            Therefore, the sequence will only repeat in blocks of three if all terms are $0$.

            In conclusion, the only conditions under which the sequence $t_1=a$, $t_2=b$, and $t_n=t_{n-1}-t_{n-2}$ for $n \ge 3$ will consist of repeating blocks of less than six numbers is when **all of the terms of the sequence are $0$.**

            (If at least one of $a \ne 0$ or $b \ne 0$, the sequence will not repeat until the seventh term.)
