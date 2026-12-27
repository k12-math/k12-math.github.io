---
title: "The Remainder and Factor Theorems"
source: "https://courseware.cemc.uwaterloo.ca/8/33/assignments/69"
course: "Advanced Functions and Pre-Calculus"
---

# The Remainder and Factor Theorems

## Lesson Part 1

### In This Module

<!-- -->

-   We will take a standard form polynomial function and express it in factored form.
-   We will locate the zeros of the function and sketch its graph.

To factor a polynomial of degree greater than $2$ requires an understanding of an important mathematical theorem called the factor theorem.

Since the factor theorem follows directly from the remainder theorem, we will need to begin with the remainder theorem.

### The Remainder Theorem

Consider the following polynomial divisions, $P(x) \div (mx - n)$.

1\. $\quad \dfrac{x^3-5x^2-x-10}{x-2}$

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |   |   | $x^2$ | $-$ | $3x$ | $-$ | $7$ |
| $x-2$ | $x^3$ | $-$ | $5x^2$ | $-$ | $x$ | $-$ | $10$ |
|   | $x^3$ | $-$ | $2x^2$ |   |   |   |   |
|   |   | $-$ | $3x^2$ | $-$ | $x$ |   |   |
|   |   | $-$ | $3x^2$ | $+$ | $6x$ |   |   |
|   |   |   |   | $-$ | $7x$ | $-$ | $10$ |
|   |   |   |   | $-$ | $7x$ | $+$ | $14$ |
|   |   |   |   |   |   | $-$ | $24$ |

2\. $\quad \dfrac{x^3-28x-41}{x+4}$

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |   |   | $x^2$ | $-$ | $4x$ | $-$ | $12$ |
| $x+4$ | $x^3$ | $+$ | $0x^2$ | $-$ | $28x$ | $-$ | $41$ |
|   | $x^3$ | $+$ | $4x^2$ |   |   |   |   |
|   |   | $-$ | $4x^2$ | $-$ | $28x$ |   |   |
|   |   | $-$ | $4x^2$ | $-$ | $16x$ |   |   |
|   |   |   |   | $-$ | $12x$ | $-$ | $41$ |
|   |   |   |   | $-$ | $12x$ | $-$ | $48$ |
|   |   |   |   |   |   |   | $7$ |

3\. $\quad \dfrac{2x^3-3x^2-8x-3}{2x+1}$

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |   |   | $x^2$ | $-$ | $2x$ | $-$ | $3$ |
| $2x+1$ | $2x^3$ | $-$ | $3x^2$ | $-$ | $8x$ | $-$ | $3$ |
|   | $2x^3$ | $+$ | $x^2$ |   |   |   |   |
|   |   | $-$ | $4x^2$ | $-$ | $8x$ |   |   |
|   |   | $-$ | $4x^2$ | $-$ | $2x$ |   |   |
|   |   |   |   | $-$ | $6x$ | $-$ | $3$ |
|   |   |   |   | $-$ | $6x$ | $-$ | $3$ |
|   |   |   |   |   |   |   | $0$ |

Now consider the value of the dividend, $P(x)$, when $x=\dfrac{n}{m}$, that is when the zero of the divisor is substituted in for $x$. Note that $m = 1$ in cases 1 and 2.

For $\dfrac{P(x)}{(x-n)}$, observe $P(x)$ when $x=n$.

1\. $\quad \dfrac{x^3-5x^2-x-10}{x-2}$

In example 1, the divisor is $(x - 2)$. And $P(2)$ is equal to the remainder, $-24$.

$$
\begin{align*} P(x) &= x^3 - 5x^2 - x - 10 \\ P(2) &= (2)^3 - 5(2)^2 - (2) - 10 \\ P(2) &= 8 - 20 - 2 - 10 \\ P(2) &= -24 \end{align*}
$$

2\. $\quad \dfrac{x^3-28x-41}{x+4}$

Similarly, in example 2, the divisor is $(x + 4)$, and $P(-4)$ is equal to the remainder, $7$.

$$
\begin{align*} P(x) &= x^3 - 28x - 41 \\ P(-4) &= (-4)^3 - 28(-4) - 41 \\ P(-4) &= -64 + 112 - 41 \\ P(-4) &= 7 \end{align*}
$$

In these first two examples, we see that when dividing by a linear divisor, $(x-n)$, the remainder is given by the value $P(n)$.

For $\dfrac{P(x)}{(mx-n)}$, observe $P(x)$ when $x=\dfrac{n}{m}$.

3\. $\quad \dfrac{2x^3-3x^2-8x-3}{2x+1}$

In the third example, the divisor is $(2x + 1)$, and the remainder is equivalent to $P\left(-\frac{1}{2}\right)$.

$$
\begin{align*} P(x) &= 2x^3 - 3x^2 - 8x - 3 \\ P\left(-\tfrac{1}{2}\right) &= \left(-\tfrac{1}{2}\right)^3 - 5\left(-\tfrac{1}{2}\right)^2 - \left(-\tfrac{1}{2}\right) - 10 \\ P\left(-\tfrac{1}{2}\right) &= 0 \end{align*}
$$

In the third example, the linear divisor is of the form $mx-n$ and $P(\frac{n}{m})$ provided the value of the remainder. These examples illustrate what is know as the remainder theorem

The Remainder Theorem

When a polynomial, $P(x)$, is divided by a linear polynomial, $(x - n)$, the value of the remainder is given by the value of $P(n)$. This extends to include linear factors of the form $(mx-n)$, where $m$ and $n$ are integers and $m\neq 0$. When a polynomial function $P(x)$ is divided by $(mx - n)$, the remainder is $P\left(\dfrac{n}{m}\right)$.

The proof to this theorem is fairly straightforward.

Let $P(x)$ be divided by a divisor $(mx - n)$.

Then

$$
\frac{P(x)}{(mx - n)} = q(x) +\frac{r(x)}{(mx - n)}
$$

Consider the expression for the polynomial $P(x)$ in terms of the quotient, divisor, and remainder as shown.

$$
P(x) = q(x)(mx - n) +r(x)
$$

By simply substituting $\frac{n}{m}$ in for $x$, we can find that $P\left(\frac{n}{m}\right) = r\left(\frac{n}{m}\right)$.

$$
\begin{align*} P(x) &= q(x)(mx - n) + r(x) \\ P\left(\tfrac{n}{m}\right) &= q(x)\left(m\left(\tfrac{n}{m}\right) - n\right) + r\left(\tfrac{n}{m}\right) \\ P\left(\tfrac{n}{m}\right) &= q(x)(0) + r\left(\tfrac{n}{m}\right) \\ P\left(\tfrac{n}{m}\right) &= r\left(\tfrac{n}{m}\right) \end{align*}
$$

Note: Since the divisor is linear, the remainder will be constant.

### Examples

#### Example 1

Find the remainder when $P(x)=8x^3+20x^2-16x-25$ is divided by the following linear polynomials.

**a.** $x+3$

**b.** $2x-3$

??? success "Solution"

    **a.** In our first example, we are asked to find the remainder when a polynomial $P(x)$ is divided by $(x + 3)$. Long division is not necessary. If we determine the value of $P(-3)$, we will have the remainder.

    $$
    \begin{align*} P(-3) &= 8(-3)^3 + 20(-3)^2 - 16(-3) - 25 \\ P(-3) &= -13 \end{align*}
    $$

    Therefore, the remainder is $-13$.

    **b.** In the second part, the divisor is $(2x - 3)$. Therefore, to find the remainder, we find $P\left(\frac{3}{2}\right)$.

    $$
    \begin{align*} P\left(\tfrac{3}{2}\right) &= 8\left(\tfrac{3}{2}\right)^3 + 20\left(\tfrac{3}{2}\right)^2 - 16\left(\tfrac{3}{2}\right) -25 \\ P\left(\tfrac{3}{2}\right) &= 23 \end{align*}
    $$

    Therefore, the remainder is $23$.

#### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2

The polynomial $2x^4 - 5x^3 + kx^2 + 10x - 3$ has a remainder of $21$ when divided by $(x + 4)$. Find the value of $k$.

??? success "Solution"

    Let $P(x) = 2x^4 - 5x^3 + kx^2 + 10x - 3$.

    If the remainder is $21$ when the polynomial is divided by $(x + 4)$, then $P(-4) = 21$.

    Substituting $-4$ into the polynomial and setting the expression equal to $21$ allows us to solve for $k$.

    $$
    \begin{align*} 2(-4)^4 - 5(-4)^3 + k(-4)^2 + 10(-4) - 3 &= 21 \\ 512 + 320 + 16k - 40 - 3 &= 21 \\ 16k &= -768 \\ k &= -48 \end{align*}
    $$

    Therefore, $k=-48$.

#### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 3

For what value of $k$ will the polynomial $2x^3+kx^2-5x+2$ have the same remainder when divided by $x-2$ as it will when divided by $x+1$?

??? success "Solution"

    Let $P(x)=2x^3+kx^2-5x+2$.

    $P(2)$ is the remainder when dividing by $x - 2$, while $P(-1)$ is the remainder when dividing by $x + 1$.

    Since these remainders are the same, then $P(2) = P(-1)$.

    By substitution and setting $P(2) = P(-1)$, we can then solve for $k$.

    $$
    \begin{align*} 2(2)^3 + k(2)^2 - 5(2) + 2 &= 2(-1)^3 + k(-1)^2 - 5(-1) + 2 \\ 16 + 4k - 10 + 2 &= -2 + k + 5 + 2 \\ 3k &= -3 \\ k &= -1 \end{align*}
    $$

    Therefore, $k=-1$.

## Lesson Part 2

The next theorem stems directly from the remainder theorem. In fact, it is just a special case of the remainder theorem.

### The Factor Theorem

Recall the third long division example studied earlier.

3\. $\dfrac{2x^3-3x^2-8x-3}{2x+1}$

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
|   |   |   | $x^2$ | $-$ | $2x$ | $-$ | $3$ |
| $2x+1$ | $2x^3$ | $-$ | $3x^2$ | $-$ | $8x$ | $-$ | $3$ |
|   | $2x^3$ | $+$ | $x^2$ |   |   |   |   |
|   |   | $-$ | $4x^2$ | $-$ | $8x$ |   |   |
|   |   | $-$ | $4x^2$ | $-$ | $2x$ |   |   |
|   |   |   |   | $-$ | $6x$ | $-$ | $3$ |
|   |   |   |   | $-$ | $6x$ | $-$ | $3$ |
|   |   |   |   |   |   |   | $0$ |

$$
\begin{align*} P(x) &= 2x^3 - 3x^2 - 8x - 3 \\ P(-\tfrac{1}{2}) &= (-\tfrac{1}{2})^3 - 5(-\tfrac{1}{2})^2 - (-\tfrac{1}{2}) - 10 \\ P(-\tfrac{1}{2}) &= 0 \end{align*}
$$

In this example, the remainder is $0$. Therefore, the divisor $2x+1$ is actually a factor of the dividend.

Using the division statement:

$$
P(x)=d(x)q(x)+ r(x)
$$

We see that

$$
\begin{align*} 2x^3 - 3x^2 - 8x - 3 &= (2x + 1)(x^2 - 2x - 3) + 0 \\ 2x^3 - 3x^2 - 8x - 3 &= (2x + 1)(x^2 - 2x - 3) \end{align*}
$$

Therefore, $2x+1$ is a factor of $2x^3-3x^2-8x-3$.

The Factor Theorem

For a given polynomial, $P(x)$, $(x-n)$ is a factor of $P(x)$ if and only if $P(n)=0$. This means that if $P(n)=0$, then $(x-n)$ is a factor of $P(x)$. Conversely, if $(x-n)$ is a factor of $P(x)$, then $P(n)=0$. This extends to include linear factors of the form $(mx-n)$, where $m$ and $n$ are integers and $m\neq 0$. $(mx-n)$ is a factor of $P(x)$ if and only if $P\left(\dfrac{n}{m}\right)=0$.

Let's consider a few examples on how we can use the factor theorem.

### Examples

#### Example 4

Using the factor theorem, which of the following are factors of $2x^3-3x^2-2x+3$?

**a.** $x-1$

**b.** $x+3$

**c.** $2x-3$

??? success "Solution"

    Let $P(x)=2x^3-3x^2-2x+3$.

    **a.**

    $$
    \begin{align*} P(1) &= 2(1)^3-3(1)^2-2(1)+3\\ &= 0 \end{align*}
    $$

    Since $P(1)=0$, $x-1$ is a factor of $P(x)$.

    **b.**

    $$
    \begin{align*} P(-3) &= 2(-3)^3 - 3(-3)^2 - 2(-3) + 3 \\ &= -72 \end{align*}
    $$

    Since $P(-3) \neq 0$, $x + 3$ is not a factor.

    **c.**

    $$
    \begin{align*} P\left(\frac{3}{2}\right) &= 2\left(\frac{3}{2}\right)^3 - 3\left(\frac{3}{2}\right)^2 - 2\left(\frac{3}{2}\right) + 3 \\ &= 0 \end{align*}
    $$

    Since $P\left(\frac{3}{2}\right) = 0$, $2x - 3$ is a factor.

#### Check Your Understanding D

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 5

Find $k$ such that $x+4$ is a factor of the quartic polynomial $x^4+2x^3-7x^2+kx-8$.

??? success "Solution"

    Let $P(x) = x^4 + 2x^3 - 7x^2 + kx - 8$.

    If $x + 4$ is a factor, then $P(-4) = 0$.

    Therefore, by substituting $x = -4$ into the polynomial expression and setting it equal to $0$, we could then solve for $k$.

    $$
    \begin{align*} (-4)^4 + 2(-4)^3 - 7(-4)^2 + k(-4) -8 &= 0 \\ 256 - 128 - 112 - 4k - 8 &= 0 \\ -4k &= -8 \\ k &= 2 \end{align*}
    $$

    Therefore, $k=2$.

#### Check Your Understanding E

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

#### Example 6

Find $a$ and $b$ in $x^4+2x^3+ax^2+bx+12$ given that $(x-2)$ and $(x+3)$ are factors of this quartic polynomial.

??? success "Solution"

    Since we have two unknowns, we will need to generate two equations.

    Let $P(x)=x^4+2x^3+ax^2+bx+12$.

    If $x-2$ is a factor, then $P(2)=0$ and thus

    $$
    \begin{align*} (2)^4 + 2(2)^3 + a(2)^2 + b(2) + 12 &= 0 \\ 4a + 2b &= -44 \\ 2a + b &= -22 \tag{1} \end{align*}
    $$

    If $x+3$ is a factor, then $P(-3)=0$ and thus

    $$
    \begin{align*} (-3)^4 + 2(-3)^3 + a(-3)^2 + b(-3) + 12 &= 0 \\ 9a - 3b &= -39 \\ 3a - b &= -13 \tag{2} \end{align*}
    $$

    We can now solve the system of two equations and two unknowns:

    $$
    \begin{align} 2a + b &= -22 \\ 3a - b &= -13 \end{align}
    $$

    $(1) + (2) \Rightarrow 5a = - 35$. Therefore, $a = -7$.

    Substitute $a = -7$ into $(1)$, giving $2(-7) + b = -22$. Therefore, $b = -8$.

    Thus, if $(x - 2)$ and $(x + 3)$ are factors of $x^4 + 2x^3 + ax^2 + bx + 12$, then $a = -7$ and $b = -8$.

#### Example 7

Find the three linear factors of the polynomial $x^3 + 9x^2 + 26x + 24$ using the factor theorem.

??? success "Solution"

    Note that since the polynomial is a cubic, the three linear factors would be all the factors of this polynomial.

    Let $P(x) = x^3 + 9x^2 + 26x + 24$.

    We will need to find a value for $x$ that will make the value of the polynomial zero.

    All the coefficients of the terms of this polynomial are positive. Therefore, the value of $x$ will need to be negative in order to obtain a value of zero.

    So we begin our search:

    $P(-1) = (-1)^3 + 9(-1)^2 + 26(-1) + 24 = 6 \neq 0$, so $(x + 1)$ is not a factor.

    $P(-2) = (-2)^3 + 9(-2)^2 + 26(-2) + 24 = 0$, so $(x + 2)$ is a factor.

    $P(-3) = (-3)^3 + 9(-3)^2 + 26(-3) + 24 = 0$, so $(x + 3)$ is a factor.

    $P(-4) = (-4)^3 + 9(-4)^2 + 26(-4) + 24 = 0$, so $(x + 4)$ is a factor.

    Since we have found $3$ factors, we can express this cubic in factored form

    $$
    x^3 + 9x^2 + 26x + 24 = (x + 2)(x + 3)(x + 4)
    $$

    This is not the easiest way to fully factor a polynomial.

    With a little deductive reasoning and some luck, $3$ of the $4$ test values provided factors. This is not typical.

    In many cases, there may be only one linear factor, a repeated linear factor, or no linear factor at all.

    In the next segment, we will look at ways to make factoring using the factor theorem more efficient.

#### Example 8

Our final example will require the use of both the remainder theorem and the factor theorem.

An unknown polynomial, $f(x)$, of degree $12$ yields a remainder of $2$ when divided by $x-1$ and a remainder of $5$ when divided by $x+2$. A factor of the unknown polynomial is $x+1$. Find the remainder when $f(x)$ is divided by $(x-1)(x+1)(x+2)$.

??? success "Solution"

    Using the division statement

    $$
    f(x) = d(x)q(x) + r(x)
    $$

    $$
    f(x) = (x - 1)(x + 1)(x + 2)q(x)+ r(x)
    $$

    When dividing $f(x)$ by the product of the three linear factors, $(x - 1)(x + 1)(x + 2)$, the remainder is at most degree $2$ (quadratic), since the divisor is cubic.

    Let the remainder, $r(x) = ax^2 + bx + c$, where $a$, $b$, and $c$ could be $0$.

    Hence, $f(x) = (x - 1)(x + 1)(x + 2)q(x) + (ax^2 + bx + c)$.

    We must now solve for the three unknowns, $a$, $b$, and $c$. We will need to generate three equations.

    When $f(x)$ is divided by $x - 1$, the remainder is $2$.

    $$
    \begin{align*} f(1) &= (1 - 1)(1 + 1)(1 + 2)q(1) + a(1)^2 + b(1) + c \\ \Rightarrow\quad a + b + c &= 2 \tag{1} \end{align*}
    $$

    When $f(x)$ is divided by $x + 2$, the remainder is $5$.

    $$
    \begin{align*} f(-2) &= (-2 - 1)(-2 + 1)(-2 + 2)q(-2) + a(-2)^2 + b(-2) + c \\ \Rightarrow\quad 4a - 2b + c &= 5 \tag{2} \end{align*}
    $$

    When $f(x)$ is divided by $x + 1$, the remainder is $0$ since $x + 1$ is a factor.

    $$
    \begin{align*} f(-1) &= (-1 - 1)(-1 + 1)(-1 + 2)q(-1) + a(-1)^2 + b(-1) + c \\ \Rightarrow\quad a - b + c &= 0 \tag{3} \end{align*}
    $$

    $$
    \begin{align*} a + b + c &= 2 \tag{1} \\ 4a - 2b + c &= 5 \tag{2} \\ a - b + c &= 0 \tag{3} \end{align*}
    $$

    This is a system with three equations in three unknowns.

    Working in pairs of equations, we will eliminate the unknown variable, $b$.

    Adding equation $(1)$ to equation $(3)$ gives

    |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- |
    | $a$ | $+$ | $b$ | $+$ | $c$ | $=$ | $2$ |
    | $a$ | $-$ | $b$ | $+$ | $c$ | $=$ | $0$ |
    | $2a$ |   |   | $+$ | $2c$ | $=$ | $2$ |

    $$
    a+c=1 \tag{4}
    $$

    Adding $2$ $\times$ equation $(1)$ to equation $(2)$ gives

    |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- |
    | $2a$ | $+$ | $2b$ | $+$ | $2c$ | $=$ | $4$ |
    | $4a$ | $-$ | $2b$ | $+$ | $c$ | $=$ | $5$ |
    | $6a$ |   |   | $+$ | $3c$ | $=$ | $9$ |

    $$
    2a+c=3 \tag{5}
    $$

    We will reference these equations as equations $(4)$ and $(5)$. We now have two equations, $(4)$ and $(5)$, and two unknowns, $a$ and $c$.

    Equation $(5)$ $-$ equation $(4)$ gives

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $2a$ | $+$ | $c$ | $=$ | $3$ |
    | $a$ | $+$ | $c$ | $=$ | $1$ |
    | $a$ |   |   | $=$ | $2$ |

    Thus, $a=2$.

    Substituting $a=2$ into equation $(4)$ gives $c = -1$.

    We now know the values of $a$ and $c$.

    Substituting these two values into either equation $(1)$, equation $(2)$, or equation $(3)$ gives $b = 1$.

    Therefore, the remainder is $2x^2 + x - 1$.

## Exercises

1.  <!-- -->

    a.  Without dividing, determine the remainder when $x^3 - 4x^2 + 7x - 6$ is divided by

        <!-- -->

        i.  $x - 1$
        ii. $x + 3$
        iii. $x - 2$
        iv. $2x - 1$

    b.  Are any of the linear divisors in part a) factors of $x^3 - 4x^2 + 7x - 6$?

2.  <!-- -->

    a.  When $x^3 + kx^2 - 4x + 2, k \in \mathbb{R},$ is divided by $x + 2$, the remainder is $26$. Find $k$.
    b.  The remainder is $4$ when $2x^2 - 3x + 5$ is divided by $x + k, k \in \mathbb{R}$. Find $k$.

3.  <!-- -->

    a.  Without dividing, determine which of the following are factors of $2x^4 - 15x^3 + 11x^2 + 78x - 40$?

        <!-- -->

        i.  $x + 1$
        ii. $x + 2$
        iii. $x - 5$
        iv. $x + 4$

    b.  Find the remaining factors of the polynomial $2x^4 - 15x^3 + 11x^2 + 78x - 40$.

4.  Determine the value(s) of $k$, $k \in \mathbb{R}$:

    <!-- -->

    a.  if $x - 5$ is a factor of $x^3 + 2x^2 + kx + 30$
    b.  if $2x + 3$ is a factor of $2x^3 + kx^2 - 2x + 15$
    c.  if $x + k$ is a factor of $2x^2 + kx - 9$
    d.  if $2x + 1$ and $x - k$ are factors of $nx^2 - 9x - n, n \in \mathbb{R}$

5.  State the equation of any cubic polynomial that has a remainder of $-6$ when divided by $x + 3$.

6.  The polynomial $2x^3 + px^2 + qx + 12, p, q \in \mathbb{R},$ has a factor of $x + 3$ and a remainder of $-10$ when divided by $x - 2$. Find $p$ and $q$.

7.  For what value(s) of $k$, $k \in \mathbb{R}$, does the function $f(x) = x^3 + 6x^2 + kx - 4$ have the same remainder when divided by either $x - 1$ or $x + 2$?

8.  Find the value of $a$ and $b$ if $x^2 - 5x + 4$ is a factor of the polynomial $2x^3 + ax^2 + bx - 4$. Express the polynomial in factored form.

9.  Given that $a$ and $b$ are non-zero integers and $n$ is a positive integer:

    <!-- -->

    a.  for what values of $n$ is $(a - b)$ a factor of $a^n - b^n$
    b.  for what values of $n$ is $(a + b)$ a factor of $a^n + b^n$

10. A polynomial $P(x)$ has a remainder of $3$ when divided by $x - 2$ and a remainder of $-5$ when it is divided by $x + 2$. Determine the remainder when the polynomial is divided by $x^2 - 4$.

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  $-2$
            ii. $-90$
            iii. $0$
            iv. $-\frac{27}{8}$

        b.  Yes, $x - 2$ is a factor.

    2.  <!-- -->

        a.  $k = 6$
        b.  $k = -\frac{1}{2}$, $-1$

    3.  <!-- -->

        a.  <!-- -->

            i.  $P(-1) = -90 \neq 0$; $x + 1$ not a factor
            ii. $P(-2) = 0$; $x + 2$ is a factor
            iii. $P(5) = 0$; $x - 5$ is a factor
            iv. $P(-4) = 1296 \neq 0$; $x + 4$ not a factor

        b.  Known factors are $(x + 2), (x - 5)$; remaining factors are $(x - 4), (2x - 1)$

    4.  <!-- -->

        a.  $k = -41$
        b.  $k = -5$
        c.  $k = \pm 3$
        d.  $k = 2$

    5.  Answers may vary but can be created from $(x + 3)(ax^2 + bx + c) - 6, a \neq 0$; two possibilities are $f(x) = (x + 3)x^2 - 6 = x^3 + 3x^2 - 6$ and $g(x) = (x + 3)(x^2 + x + 1) - 6 = x^3 + 4x^2 + 4x - 3$.

    6.  $p = -1, q = -17$

    7.  $k = 3$

    8.  $a = -11, b = 13, 2x^3 - 11x^2 + 13x - 4 = (x - 1)(x - 4)(2x - 1)$

    9.  <!-- -->

        a.  For all $n$, $n \in \mathbb{Z}, n \gt 0$
        b.  For $n = 2k - 1$, where $k \in \mathbb{Z}, k \gt 0$

    10. $r(x) = 2x - 1$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Let $P(x) = x^3 + kx^2 - 4x + 2, k \in \mathbb{R}$. By the remainder theorem,

            $$
            \begin{align*} P(-2) &= (-2)^3 + k(-2)^2 - 4(-2) + 2 \\ 26 &= 2 + 4k \end{align*}
            $$

            Therefore, $k = 6$.

        b.  Let $P(x) = 2x^2 - 3x + 5$. By the remainder theorem,

            $$
            \begin{align*} P(-k) &= 2k^2 + 3k + 5 \\ 4 &= 2k^2 + 3k + 5 \\ 0 &= 2k^2 + 3k + 1 \\ 0 &= (2k + 1)(k + 1) \end{align*}
            $$

            Therefore, $k = -\frac{1}{2}, -1$

    3.  There is no solution provided for this question.

    4.  By the factor theorem, $(ax + b)$ is a factor of a polynomial $P(x)$ if $P\left( -\frac{b}{a} \right) = 0$.

        <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} 0 &= P(5) \\ 0 &= (5)^3 + 2(5)^2 + k(5) + 30 \\ 0 &= 205 + 5k \\ \therefore k &= -41 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} 0 &= P\left(-\frac{3}{2}\right) \\ 0 &= 2\left(-\frac{3}{2}\right)^3 + k\left(-\frac{3}{2}\right)^2 - 2\left(-\frac{3}{2}\right) + 15 \\ 0 &= \frac{45}{4} + \frac{9k}{4} \\ \therefore k &= -5 \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} 0 &= P(-k) \\ 0 &= 2(-k)^2 + k(-k) - 9 \\ 0 &= k^2 - 9 \\ 0 &= (k + 3)(k - 3) \\ \therefore k &= \pm 3 \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} 0 &= P\left(-\frac{1}{2}\right) \\ 0 &= \frac{n}{4} + \frac{9}{2} - n \\ -\frac{9}{2} &= \frac{-3n}{4} \\ 36 &= 6n \\ \therefore n &= 6 \\ P(x) &= 6x^2 - 9x - 6 \\ &= (6x+3)(x-2) \\ &= 3(2x+1)(x-2) \end{align*}
            $$

            Therefore, $k=2$.\
            Note: Using the factor theorem to determine $k$, $P(k)=0$ since $(x - k)$ is a factor. So

            $$
            \begin{align*} P(k) &= 0 \\ 6k^2 - 9k - 6 &= 0 \\ (6k + 3)(k - 2) &= 0 \\ \therefore k &= -\frac{1}{2}, 2 \end{align*}
            $$

            However, when $k=-\frac{1}{2}$, the quadratic is of the form $a(2x+1)\left(x+\frac{1}{2}\right)=a\left(2x^2+2x+\frac{1}{2}\right)$, which is not of the form $nx^2+9x-n$ for any $n \in\mathbb{R}$. Therefore, $k\neq -\frac{1}{2}$. $k=2$ is the only solution.

    5.  There is no solution provided for this question.

    6.  Let $P(x) = 2x^3 + px^2 + qx + 12, p, q \in \mathbb{R}$. Since $x + 3$ is a factor,

        $$
        \begin{align*} P(-3) &= 0 \\ 2(-3)^3 + p(-3)^2 + q(-3) + 12 &= 0 \\ -42 + 9p - 3q &= 0 \\ 3p - q &= 14 \tag{1} \end{align*}
        $$

        Since $P(x)$ has a remainder of $-10$ when divided by $x - 2$,

        $$
        \begin{align*} P(2) &= -10 \\ 2(2)^3 + 4p + 2q + 12 &= -10 \\ 28 + 4p + 2q &= -10 \\ 4p + 2q &= -38 \\ 2p + q &= -19 \tag{2} \end{align*}
        $$

        Adding $(2)$ to $(1)$ gives $5p = -5, \therefore p = -1$. Substituting into $(2)$, $2(-1) + q = -19, \therefore q = -17$.

    7.  There is no solution provided for this question.

    8.  Observe that $d(x) = x^2 - 5x + 4$ factors into $d(x) = (x - 4)(x - 1)$. Thus if $d(x)$ is a factor of $P(x) = 2x^3 + ax^2 + bx - 4$, then $(x - 4), (x - 1)$ are factors of $P(x)$. In particular, we have $P(4) = 0$ and $P(1) = 0$.

        $$
        \begin{align*} P(4) &= 0 \\ 2(4)^3 + a(4)^2 + b(4) - 4 &= 0 \\ 124 + 16a + 4b &= 0 \\ 4a + b &= -31 \tag{1} \end{align*}
        $$

        and

        $$
        \begin{align*} P(1) &= 0 \\ 2(1)^3 + a(1)^2 + b(1) - 4 &= 0 \\ a + b &= 2 \tag{2} \end{align*}
        $$

        Subtracting $(2)$ from $(1)$ gives $3a = -33$ so $a = -11$.

        Substituting $a = -11$ into $(2)$, $-11 + b = 2, \therefore b = 13$. Thus $P(x) = 2x^3 - 11x^2 + 13x - 4$.

        Since $(x - 4), (x - 1)$ are factors of $P(x)$, and $P(x)$ is degree $3$, we know $2x^3 - 11x^2 + 13x - 4 = (x - 4)(x - 1)(cx + d)$.

        Considering the constant term, we see $(-4)(-1)d = -4, \therefore d = -1$; considering the leading coefficient, we see $c = 2$.

        Therefore $P(x) = (x - 1)(x - 4)(2x - 1)$.

    9.  <!-- -->

        a.  For all $n,\ n\in\mathbb{Z},\ n\gt 0$. Let $P(a)=a^n-b^n$. $P(b)=b^n-b^n=0$ for all $n\in\mathbb{Z},\ n\gt 0$. Therefore, by the factor theorem, $(a-b)$ is a factor of $a^n-b^n$ for all $n\in\mathbb{Z},\ n\gt 0$.
        b.  For $n=2k-1,$ where $k\in\mathbb{Z},\ k\gt 0$. Let $P(a)=a^n+b^n$. Now $P(-b)=(-b)^n+b^n$ will equal zero for all odd integer values of $n$. Therefore, by the factor theorem, $(a+b)$ is a factor of $a^n+b^n$ when $n=2k-1,\ k\in\mathbb{Z},\ k\gt 0$.

    10. When $P(x)$ is divided by $x - 2$ the remainder is $3$; therefore $P(2) = 3$.

        When $P(x)$ is divided by $x + 2$ the remainder is $-5$; therefore $P(-2) = -5$.

        When dividing by $x^2 - 4$ the remainder is possibly linear or constant, since the remainder must have degree less than the degree of the divisor. Let the remainder be $ax + b$. Then

        $$
        \begin{align*} P(x) &= (x^2 - 4)q(x) + (ax + b) \\ &= (x - 2)(x + 2)q(x) + (ax + b) \end{align*}
        $$

        Since $P(2) = 3$,

        $$
        \begin{align*} P(2) &= 3 \\ (2 - 2)(2 + 2)q(x) + (2a + b) &= 3 \\ 2a + b &= 3 \tag{1} \end{align*}
        $$

        Since $P(-2) = -5$,

        $$
        \begin{align*} P(-2) &= -5 \\ (-2 - 2)(-2 + 2)q(x) + (-2a + b) &= -5 \\ -2a + b &= -5 \tag{2} \end{align*}
        $$

        Adding $(1)$ to $(2)$ gives $2b = -2$ so $b = -1$. Substituting $b = -1$ into $(2)$ gives $-2a - 1 = -5$ so $a = 2$.

        Therefore the remainder is $2x - 1$ when the polynomial is divided by $x^2 - 4$.
