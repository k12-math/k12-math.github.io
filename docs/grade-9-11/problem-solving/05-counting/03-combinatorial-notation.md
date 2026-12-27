---
title: "Combinatorial notation"
source: "https://courseware.cemc.uwaterloo.ca/40/126/assignments/1064"
course: "Problem Solving and Mathematical Discovery"
---

# Combinatorial notation

In a few of the previous problems, we used some new notation.

!!! info ""

    Important fact

    The number of ways of choosing $k$ objects from a set of $n$ objects is

    $$
    \binom{n}{k} = \dfrac{n!}{k!(n-k)!}
    $$

## Example

The number of ways of choosing $2$ objects from a set of $10$ objects, for example $2$ circles out of $10$, is

$$
\displaystyle\binom{10}{2} = \dfrac{10!}{2!8!}= \dfrac{10\cdot 9 \cdot 8!}{2!8!}= \dfrac{10\cdot 9}{2\cdot 1}=45
$$

If you've never seen this notation before, you might want to take a bit of time to learn about it and practice on some less complicated problems.

## Why is this true?

This is a kind of euphemism for a proof.

We can choose $k$ objects from $n$ objects by arranging the $n$ objects in a line and taking the first $k$ in the line.

![As an example, the first k items are represented by A, B, C, D, and the next n-k objects are represented by E, F, G.](../../../assets/cemc/problem-solving/57cdb1ab-combinatorial-1.svg)

There are $n\times (n-1) \times (n-2) \times \cdots \times 2 \times 1 = n!$ ways of arranging $n$ objects in a line. This is because there are $n$ ways of filling the first spot, $n-1$ ways of filling the second spot, $n-2$ ways of filling the third spot, and so on.

![](../../../assets/cemc/problem-solving/6984c2db-combinatorial-2.svg)

Many of these arrangements have the same first $k$ objects. There are $k!$ ways of arranging the first $k$ objects.

![](../../../assets/cemc/problem-solving/ce84e0fc-combinatorial-3.svg)

Given an arrangement, the last $n-k$ objects can also be rearranged, not changing the first $k$objects.There are $(n-k)!$ ways of re-arranging the last $n-k$ objects.

![](../../../assets/cemc/problem-solving/74380341-combinatorial-4.svg)

Therefore, each choice of $k$ unordered objects is counted $k!(n-k)!$ ways among all $n!$ ways, giving $\displaystyle\binom{n}{k} = \dfrac{n!}{k!(n-k)!}$.

We'll now try a couple of harder problems involving this notation.

!!! info ""

    **Problem 126**

    Let $f(n)$ be the number of positive integers that have exactly $n$ digits and whose digits have a sum of $5$.

    Prove that $f(n) = \dfrac{n(n+1)(n+2)(n+3)}{24}$.

## Rough work

If an $n$-digit integer has digits with a sum of $5$, then there are several possibilities for the combination of non-zero digits used. They could be

<!-- -->

-   $5$;
-   $4$ and $1$;
-   $3$ and $2$;
-   $3$, $1$, and $1$;
-   $2$, $2$, and $1$;
-   $2$, $1$, $1$, and $1$; or
-   $1$, $1$, $1$, $1$, and $1$.

In each case, we count

<!-- -->

-   the number of ways of arranging the non-zero digits, and
-   the number of ways of placing this arrangement within the $n$ digits of the number, which always involves placing the first digit in the left-most position; all remaining spaces are filled with $0$s.

In each case, the number of integers will be the product of the total number of ways of arranging the digits and of placing the digits.

For example, in the first case, there is only one non-zero digit, so only one way to arrange this digit. And the digit has to go in the first position.

In the second case, $4$ and $1$ can be arranged in two ways: $4,1$, or $1,4$. A non-zero digit goes in the first position, leaving $n-1$ places for the remaining non-zero digit. We then fill the rest with zeros.

In the fourth case, $3$, $1$, and $1$ can be arranged in three ways: $3$, $1$, $1$; $1$, $3$, $1$; or $1$, $1$, $3$. A non-zero digit must be put in the first position, and then we choose $2$ of the remaining $n-1$ positions for the remaining $2$ digits and fill the rest with zeros.

We make a chart to summarize the all of the cases. Take a couple of minutes and try to understand the rest of the entries in this table.

| Case | Non-zero digits | Ways to arrange the digits | Ways to place the digits | Total number of ways |
| --- | --- | --- | --- | --- |
| 1 | $5$ | $1$ | $1$ | $1$ |
| 2 | $4, 1$ | $2$ | $n-1$ | $2(n-1)$ |
| 3 | $3, 2$ | $2$ | $n-1$ | $2(n-1)$ |
| 4 | $3, 1, 1$ | $3$ | $\displaystyle{{n-1} \choose 2}$ | $3\displaystyle{{n-1} \choose 2}$ |
| 5 | $2, 2, 1$ | $3$ | $\displaystyle{{n-1} \choose 2}$ | $3\displaystyle{{n-1} \choose 2}$ |
| 6 | $2, 1, 1, 1$ | $4$ | $\displaystyle{{n-1} \choose 3}$ | $4\displaystyle{{n-1} \choose 3}$ |
| 7 | $1, 1, 1, 1, 1$ | $1$ | $\displaystyle{{n-1} \choose 4}$ | $\displaystyle{{n-1} \choose 4}$ |

Note that in the second and third cases, we need $n\geq2$; in the fourth and fifth cases, we need $n\geq3$; in the sixth case, $n\geq4$; and in the seventh case, $n\geq5$. In each case, though, the given formula works for smaller positive values of $n$ since it's equal to $0$ in each case.

Thus, $f(n) = 1 + 2(n-1)+2(n-1) + 3\displaystyle{{n-1} \choose 2} + 3\displaystyle{{n-1} \choose 2} + 4\displaystyle{{n-1} \choose 3} + \displaystyle{{n-1} \choose 4}$.

Getting to the desired expression for $f(n)$ now involves some algebra. For example,

$$
\begin{align*} 4 \binom{n-1}{3} &= \dfrac{4(n-1)!}{3!(n-4)!} \\ &=\dfrac{4(n-1)(n-2)(n-3)}{3(2)(1)} &\text{simplifying}\\ &= \dfrac{4(n^3 - 6n^2 + 11n - 6)}{6} &\text{expanding} \end{align*}
$$

Expanding each of the seven terms and simplifying, we get

$$
f(n) = \dfrac{n^4 + 6n^3 + 11n^2 +6n}{24} {= \dfrac{n(n+1)(n+2)(n+3)}{24}}
$$

as required.

Some of you might notice that this final expression is equal to $\displaystyle {{n+3}\choose{4}}$. This is probably not a coincidence.

## Alternate approach

Here's an alternate approach to solving this problem. One way to count the objects in a set is to make a link between this set and another, easier-to-count set. This approach is really hard to do at first and sometimes comes after having struggled through a solution, like we saw above, and then noticing something clever at the end.

First, we create a correspondence between each integer with $n$ digits whose digits have a sum of $5$ and an arrangement of five $1$s and $(n-1)$ $X$s that begins with a $1$.

We can then count these integers by counting the arrangements.

Starting with such an integer, we write down an arrangement of the above type using the following rule:

!!! info ""

    The number of $1$s to the left of the first $X$ is the first digit of the number, the number of $1$s between the first $X$ and second $X$ is the second digit of the number, and so on, with the number of $1$s to the right of the $(n-1)$st $X$ representing the $n$th digit of the number.

For example, the integer

$1$

$0$

$1$

$0$

$0$

$2$

$0$

$0$

$0$

$1$

would correspond to

$1$

$X$

$X$

$1$

$X$

$X$

$X$

$11$

$X$

$X$

$X$

$X$

$1$

Each such integer gives an arrangement of the above type.

Similarly, each arrangement of this type can be associated back to a unique integer with the required properties by counting the number of $1$s before the first $X$ and writing this down as the left-most digit, counting the number of $1$s between the first and second $X$'s and writing this down as the second digit, and so on. Since a total of five $1$s are used, then each arrangement corresponds to an integer with $n$ digits whose digits have a sum of $5$.

Therefore, there is a one-to-one correspondence between the integers and arrangements with the desired properties.

Thus, $f(n)$, which equals the number of such integers, also equals the number of such arrangements.

To count the number of such arrangements, we note that there are four $1$s and $n-1$ $x$s to arrange in the final $n+3$ positions, since the first position is occupied by a $1$.

Thus, there are $\displaystyle{{n+3} \choose 4}$ ways to choose the positions of the remaining four $1$s, and so $\displaystyle{{n+3} \choose 4}$ arrangements.

Thus, $f(n) = \displaystyle{{n+3} \choose 4} = \dfrac{(n+3)!}{4!(n-1)!} = \dfrac{(n+3)(n+2)(n+1)(n)}{4!}$ and since $4!=24$ we have solved the problem in an alternate way.

!!! info ""

    **Problem 127**

    Prove that $\displaystyle\binom{2018}{0} + \binom{2018}{2}+\cdots + \binom{2018}{2016} + \binom{2018}{2018} = 2^{2017}$.

## Thinking through the problem

These numbers are so big, it's hard to get a sense of this. What if we tried a simpler problem?

Try adding $\displaystyle \binom{4}{0}+\binom{4}{2}+\binom{4}{4}$.

We get

$$
\begin{align*} \binom{4}{0}+\binom{4}{2}+\binom{4}{4} & = 1+6+1 \\ & = 8 \\ & = 2^3 \end{align*}
$$

Next try adding $\displaystyle \binom{6}{0}+\binom{6}{2}+\binom{6}{4}+\binom{6}{6}$.

Here, we get

$$
\begin{align*} \binom{6}{0}+\binom{6}{2}+\binom{6}{4}+\binom{6}{6} & = 1+15+15+1 \\ & = 32 \\ & = 2^5 \end{align*}
$$

Looks like a pattern.

To solve this problem, we'll use another important fact. Take a moment and read the Binomial Theorem.

!!! info ""

    Binomial Theorem

    For any positive integer $n$ and real numbers $a$ and $b$,

    $$
    (a+b)^n = \binom{n}{0}a^n + \binom{n}{1}a^{n-1}b + \binom{n}{2}a^{n-2}b^2 + \cdots + \binom{n}{n-2}a^2b^{n-2} + \binom{n}{n-1}ab^{n-1} + \binom{n}{n}b^n
    $$

The proof of this result is beyond the scope of what we are doing here, but it's worth looking up if you are interested.

## Rough work

We're going to use the Binomial Theorem to solve this problem.

What value of $n$ do you think would help in the binomial theorem?

Let's set $n=2018$.

What happens if $a=b=1$? We'll substitute $a=b=1$ to get

$$
2^{2018} = \binom{2018}{0} + \binom{2018}{1} + \binom{2018}{2} + \cdots + \binom{2018}{2016} + \binom{2018}{2017} + \binom{2018}{2018}
$$

since any power of $1$ equals $1$.

But we want to eliminate every other binomial coefficient on the right side. What values of $a$ and $b$ could we choose to do this? Take a minute to think about this.

When we substitute $a=1$ and $b=-1$ we get

$$
\begin{align*} (1-1)^{2018} & = \binom{2018}{0}1^{2018} + \binom{2018}{1}1^{2017}(-1)^1 + \cdots + \binom{2018}{2017}1^1(-1)^{2017} + \binom{2018}{2018}(-1)^{2018}\\ 0 & = \binom{2018}{0} - \binom{2018}{1} + \cdots - \binom{2018}{2017} + \binom{2018}{2018} \end{align*}
$$

(Or $0$ is equal to the alternating sum of the binomial coefficients.) Take a moment to review the steps to get that last equation.

Here, we've used the Binomial Theorem and the fact that odd powers of $-1$ equal $-1$, and even powers of $-1$ equal $1$.

When we add the two equations we get $2^{2018}$ equals twice the sum of all of the even binomial coefficients because the odd terms cancel, or

$$
2^{2018} = 2\binom{2018}{0} + 2\binom{2018}{2}+\cdots + 2\binom{2018}{2016} + 2\binom{2018}{2018}
$$

When we divide by $2$ we obtain

$$
2^{2017} = \binom{2018}{0} + \binom{2018}{2}+\cdots + \binom{2018}{2016} + \binom{2018}{2018}
$$

(or the desired result).

The Binomial Theorem can be a useful thing to remember. This result tells us that the sum of every other binomial coefficient along the $2018$ throw of Pascal's Triangle is $2^{2017}$, which is half of the total. Interesting.
