---
title: "Inclusion and exclusion"
source: "https://courseware.cemc.uwaterloo.ca/40/126/assignments/1060"
course: "Problem Solving and Mathematical Discovery"
---

# Inclusion and exclusion

## Written solution — Problem 132

!!! info ""

    **Problem 132**

    Mohammed has eight boxes numbered $1$ to $8$ and eight balls numbered $1$ to $8$. In how many ways can he put the balls in the boxes so that there is one ball in each box, ball $1$ is not in box $1$, ball $2$ is not in box $2$, and ball $3$ is not in box $3$?

??? success "Solution"

    If we have $n$ balls to be placed in $n$ boxes, one per box and without restriction, then there are $n! = n(n-1)(n-2)\cdots(3)(2)(1)$ ways to do this. (This is because there are $n$ choices for the ball to placed in box 1; for each of these, there are $n-1$ choices for the ball to be placed in box 2; for each of these pairs of choices, there are $n-2$ choices for the ball to be placed in box 3, and so on. In total, there are $n(n-1)(n-2)\cdots(3)(2)(1)$ ways to do this.)

    We draw a Venn diagram where $U$ represents all of the ways of placing the $8$ balls in $8$ boxes with one ball per box, circle $A$ represents the ways in which the balls are placed with ball 1 going in box 1, circle $B$ represents the ways with ball 2 going in box 2, and circle $C$ represents the ways with ball 3 going in box 3.

    ![](../../../assets/cemc/problem-solving/a5a57612-problem132.svg)

    Here, $s$ represents the number of ways of putting the balls in boxes so that ball 1 is not in box 1 ($s$ is outside circle $A$), ball 2 is not in box 2 ($s$ is outside circle $B$), and ball 3 is not in box 3 ($s$ is outside circle $C$). We want to calculate $s$.

    The total number of ways in $U$ is $8!$.

    Circle $A$ represents the ways when ball 1 is in box 1, and the other $7$ balls are placed without restriction. There are $7!$ such ways.

    Similarly, the number of ways inside each of circle $B$ and circle $C$ is $7!$.

    In other words, $t+w+y+z = u+w+x+z=v+x+y+z=7!$.

    The overlap between circle $A$ and $B$ represents the ways with ball 1 in box 1 and ball 2 in box 2, with the other $6$ balls placed without restriction. There are $6!$ such ways.

    Similarly, there are $6!$ ways in the intersection of circles $A$ and $C$, and circles $B$ and $C$.

    In other words, $w+z=y+z=x+z=6!$.

    Finally, the intersection of all three circles represents the ways in which ball 1 is in box 1, ball 2 is in box 2, ball 3 is in box 3, and the other $5$ balls are placed without restriction. There are $5!$ such ways.

    In other words, $z=5!$.

    Since $z=5!$, then $w=x=y=6!-5!$.

    Futhermore, $t = u = v = 7! - 2(6!-5!) - 5! = 7! - 2(6!) + 5!$.

    Finally,

    $$
    \begin{align*} s & = & 8! - (t+u+v+w+x+y+z) \\ & = & 8! - 3(7!-2(6!)+5!) - 3(6!-5!) - 5! \\ & = & 8! - 3(7!) + 6(6!) - 3(5!) - 3(6!) + 3(5!) - 5! \\ & = & 8! - 3(7!) + 3(6!) - 5! \end{align*}
    $$

    Now, $5! = 5(4)(3)(2)(1)=120$ so $6! = 6(5!) = 6(120)=720$ and $7! = 7(6!) = 7(720) = 5040$ and $8! = 8(7!) = 8(5040) = 40\,320$.

    Therefore, $s = 40\,320 - 3(5040) + 3(720) - 120 = 27\,240$.

    Thus, the number of ways of putting the balls in the boxes with the given restrictions is $27\,240$.

    We note that an alternative way of performing the algebraic steps is as follows:

    $$
    \begin{align*} s & = & 8! - (t+u+v+w+x+y+z) \\ & = & 8! - (t+w+y+z) - (u+w+x+z) - (v+x+y+z) + w+x+y+2z \\ & = & 8! - (t+w+y+z) - (u+w+x+z) - (v+x+y+z) + (w+z) + (x+z) + (y+z) - z \\ & = & 8! - 7! - 7! - 7! + 6! + 6! + 6! - 5! \\ & = & 8! - 3(7!) + 3(6!) - 5! \end{align*}
    $$

    which leads to the same final answer. $\square$

As we saw in Problem 130, overlap can be a problem when counting. Sometimes, objects are counted more than once and we need to correct for this somehow. This involves being very careful about inclusion and exclusion.

To see this visually, consider for example the following Venn diagram.

![Two circles A and B, with some overlap between them.](../../../assets/cemc/problem-solving/a0e0daed-include-1-1.svg)

If we want to determine the number of objects in either $A$ or $B$, we could count the number of objects in $A$ and the number of objects in $B$, but we have included objects in the overlap twice and so we have to subtract these to get the correct total.

![](../../../assets/cemc/problem-solving/734ae4f2-include-1-3.svg)

Written mathematically, we have

$$
| A \cup B | = | A | + |B | - | A \cap B|
$$

What if there are three sets?

![Three circles A, B, and C with overlap between A and B, A and C, and B and C, as well as A, B, and C.](../../../assets/cemc/problem-solving/e3384668-include-2-1.svg)

Let's try counting the number of objects in $A \cup B \cup C$—in other words, the total number of objects that are in at least one of $A$, $B$, or $C$.

![](../../../assets/cemc/problem-solving/948d6c33-include-2-2.svg)

We start with adding the number of objects in $A$, the number of objects in $B$, and the number of objects in $C$.

There are sections that have been counted twice and one section that has been counted three times. It makes sense to remove any object in one of the overlapping sections. So we remove the number of objects in $A \cap B$, $A\cap C$, and $B \cap C$ to correct for double counting of things included in two sets.

But what about the center section? It was added three times originally, and now it has been removed three times, so it's not being counted at all. This needs to be corrected by adding back in the number of objects in $A \cap B \cap C$.

Written mathematically, we have

$$
|A \cup B \cup C| = |A|+|B|+|C| - |A \cap B| - |A \cap C| - |B \cap C| + |A \cap B \cap C|
$$

Let's put this inclusion-exclusion argument to work.

!!! info ""

    **Problem 131**

    Ashley writes out the first $300$ positive integers. She then underlines any of the $300$ integers that is a multiple of $2$, and then underlines any of the $300$ integers that is a multiple of $3$, and then underlines any of the $300$ integers that is a multiple of $5$. Finally, Ashley finds the sum of all the integers which have **not** been underlined. What is this sum?

## Rough work

We will repeatedly use the fact that the sum of the integers from $1$ to $n$ is $1+2+\cdots + (n-1) + n = \frac{1}{2}n(n+1)$.

First, we add the full set of integers from $1$ to $300$ to get $\frac{1}{2}(300)(301) = 45\,150$.

Next, we determine the sum of each of the three sets with one condition. These are the numbers in Ashley's list that were underlined once each. The sums of the multiples of $2$, $3$, and $5$ are shown.

Multiples of $2$: $2+4+\cdots + 298 + 300 = 2(1+2+\cdots + 149+150) = 22\,650$

Multiples of $3$: $3+6+\cdots + 297 + 300 = 3(1+2+\cdots + 99+100) = 15\,150$

Multiples of $5$: $5+10+\cdots + 295 + 300 = 5(1+2+\cdots + 59+60) =9150$

But there is overlap. Think of the Venn diagram.

![Multiples of 2, 3, and 5 all overlap with one another.](../../../assets/cemc/problem-solving/0d1b3814-problem131.svg)

Multiples of two of the primes have been underlined twice each. So we need to think about the sum of the multiples of $6$ (double counted in the multiples of $2$ and $3$); $10$ (double counted in the multiples of $2$ and $5$), and $15$ (double counted in the multiples of $3$ and $5$). The sums of the multiples of $6$, $10$, and $15$ are shown.

Multiples of $6$: $6+12+\cdots + 294 + 300 = 6(1+2+\cdots + 49+50) = 7650$

Multiples of $10$: $10+20+\cdots + 290 + 300 = 10(1+2+\cdots + 29+30) = 4650$

Multiples of $15$: $15+30+\cdots + 285 + 300 = 15(1+2+\cdots + 19+20) = 3150$

But again, there is overlap. Think of the Venn diagram. The multiples of $30$ (that is, $2 \times 3 \times 5$) have been underlined $3$ times each. The sum of the multiples of $30$ is shown.

Multiples of $30$: $30+60+\cdots + 270 + 300 = 30(1+2+\cdots + 9+10) = 1650$

Combining these sums as in the previous work, we obtain that the sum of underlined numbers equals the sum of the numbers underlined at least once (that is, the sum of the multiples of $2$, $3$, and $5$) minus the sums of the numbers underlined at least twice (that is, the sums of the numbers that are multiples of $6$, $10$, and $15$) plus the sum of the numbers underlined $3$ times (that is, the sum of the numbers that are multiples of $30$), or

$$
22\,650 + 15\,150 + 9150 - 7650 - 4650 - 3150 + 1650 = 33\,150
$$

So, Ashley's sum, that is, the sum of the numbers that were not underlined (we're doing both complement and inclusion-exclusion here), is: $45\,150 - 33\,150 = 12\,000$ $\square$

!!! info ""

    **Problem 132**

    Mohammed has eight boxes numbered $1$ to $8$ and eight balls numbered $1$ to $8$. In how many ways can he put the balls in the boxes so that there is one ball in each box, ball $1$ is not in box $1$, ball $2$ is not in box $2$, and ball $3$ is not in box $3$?

## Rough work

We start with one of the most fundamental counting principles.

!!! info ""

    If we have $n$ balls to be placed in $n$ boxes, one per box and without restriction, then there are $n! = n(n-1)(n-2)\cdots(3)(2)(1)$ ways to do this.

This is because there are $n$ choices for the ball to be placed in box 1. For each of these, there are $n-1$ choices for the ball to be placed in box 2. For each of these pairs of choices, there are $n-2$ choices for the ball to be placed in box 3, and so on.

Problem 132 is another example where counting indirectly makes sense. It's much easier to count cases where ball 1 is in box 1, or ball 2 is in box 2, or ball three is in box 3 than the opposite.

Notice that the word **and** becomes **or** when we take the complement. Once we have taken the complement, we then need to apply inclusion/exclusion.

![](../../../assets/cemc/problem-solving/a5a57612-problem132.svg)

<!-- -->

-   $U$ represents all ways of placing $8$ balls in $8$ boxes with one ball per box.
-   Circle $A$ represents all placements with ball $1$ going in box $1$.
-   Circle $B$ represents all placements with ball $2$ going in box $2$.
-   Circle $C$ represents all placements with ball $3$ going in box $3$.
-   $s$ is the number of ways of putting balls in the boxes so that ball $1$ is not in box $1$ ($s$ is outside circle $A$ ), ball $2$ is not in box $2$ ($s$ is also outside circle $B$ ), and ball $3$ is not in box $3$ ($s$ is outside circle $C$ ).

We want to calculate this total $s$.

The total number of ways in the set $U$ is $|U|=8!$

The total number of ways in each of the circles is $|A|=|B|=|C|=7!$because there's $1$ restriction in each case. For example, in circle $B$, there is one possible location for ball 2. It goes in box 2. But then there are $7$ locations for ball 1, $6$ for ball 3, and so on.

The number of ways in each of $A \cap B$, $A \cap C$, and $B \cap C$ is $|A\cap B| = |A \cap C| = |B \cap C| = 6!$($2$ restrictions)

And the number of ways in $A \cap B \cap C$ with $3$ restrictions$|A\cap B \cap C| = 5!$

Therefore,

$$
\begin{align*} s\ & {= |U| - |A| - |B| - |C| + |A \cap B| + |A \cap C| + |B \cap C| - |A\cap B \cap C|} \\ & = 8! - (3(7!) - 3(6!) + 5!) \\ &= 8! - 3(7!) + 3(6!) - 5!\\ & = 27\,240 \qquad \square \end{align*}
$$

Notice in the second equation in this line, we get coefficients of $1$, $3$, $3$, and $1$. Those look like they come from Pascal's Triangle. Notice also in the first equation, the signs on the various pieces are different than we expect. That's because we're taking a complement at the same time as doing inclusion/exclusion.

## Written solution

See the side navigation for a formal written solution to Problem 132.
