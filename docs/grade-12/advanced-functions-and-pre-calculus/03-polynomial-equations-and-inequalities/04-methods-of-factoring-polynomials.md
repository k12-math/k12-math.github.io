---
title: "Methods of Factoring Polynomials"
source: "https://courseware.cemc.uwaterloo.ca/8/33/assignments/71"
course: "Advanced Functions and Pre-Calculus"
---

# Methods of Factoring Polynomials

## Lesson Part 1

### In This Module

<!-- -->

-   We will look at a variety of methods used to factor higher degree polynomials.

### Factor Using the Factor Theorem

In most cases, when factoring third and fourth-degree polynomials, you will need to employ the factor theorem. We will review this in our first example.

#### Example 1

Factor the quartic polynomial $x^4-2x^3-5x^2+6x$.

??? success "Solution"

    When factoring, look for a common factor first whenever possible. It will make the task of factoring easier. In this case, all terms have a common factor of $x$.

    Divide out the common factor of $x$.

    $$
    x^4-2x^3-5x^2+6x = \textcolor{BrickRed}{x}(x^3-2x^2-5x+6)
    $$

    If you forget to consider this step, it will become obvious when you use the rational roots theorem to find test values for the factor theorem since there is no constant in this polynomial.

    Once the common factor x has been taken out, we are now working with a cubic factor.

    Use the rational root theorem and factor theorem to determine a factor of the cubic factor. Test values include $\pm 1, \pm 2, \pm 3, \pm 6$.

    From there, we determine a value $x = n$ such that $P(n) = 0$.

    $$
    \begin{align*} P(1) &= (1)^3-2(1)^2-5(1)+6 \\ &= 0 \end{align*}
    $$

    Therefore, $(x-1)$ is a factor.

    $$
    \textcolor{BrickRed}{x}(x^3-2x^2-5x+6) = x\textcolor{BrickRed}{(x-1)}(\blacksquare x^2-\blacksquare x-\blacksquare 6)
    $$

    Use long division, synthetic division, or the “have and need” method to determine the quadratic factor for the next step.

    $$
    x\textcolor{BrickRed}{(x-1)}(\blacksquare x^2-\blacksquare x-\blacksquare 6) = x(x-1)\textcolor{BrickRed}{(x^2-x-6)}
    $$

    The final step will be to factor the quadratic, if possible. Remember not to lose any factors as you work your way through the solution.

    $$
    x(x-1)\textcolor{BrickRed}{(x^2-x-6)} = x(x-1)\textcolor{BrickRed}{(x+2)(x-3)}
    $$

    Below is a summary of all the steps taken to factor the quartic polynomial $x^4-2x^3-5x^2+6x$.

    $$
    \begin{align*} x^4-2x^3-5x^2+6x &= \textcolor{BrickRed}{x}(x^3-2x^2-5x+6) \\ &= x\textcolor{BrickRed}{(x-1)}(\blacksquare x^2-\blacksquare x-\blacksquare 6) \\ &= x(x-1)\textcolor{BrickRed}{(x^2-x-6)} \\ &= x(x-1)\textcolor{BrickRed}{(x+2)(x-3)} \end{align*}
    $$

### Check Your Understanding A

#### Question—Version 1

Fully factor $2x^{3}-3x^{2}-11x+6$. Use the factor theorem.

#### Answer—Version 1

$(2x-1)(x+2)(x-3)$

#### Feedback—Version 1

If $P(x)=2x^{3}-3x^{2}-11x+6$, $P(-2)=0$ so $(x+2)$ is a factor.

The corresponding quadratic factor can be found using long division, synthetic division or the "have and need" method.

$\begin{aligned} 2x^{3}-3x^{2}-11x+6 &=(x+2)(2x^{2}-7x+3) \\ &=(x+2)(2x-1)(x-3) \end{aligned}$

Note: $P\left(\dfrac{1}{2}\right)=0$ and $P(3)=0$ so we could have begun the factoring process with the factor $(2x-1)$ or $(x-3)$.

## Lesson Part 2

### Factor by Grouping

In our second example, we will factor by grouping. This question can be done using the factor theorem, as we did in the first example. But it is possible to factor this by grouping terms. Here is how this works.

#### Example 2

Factor $3x^3-2x^2+6x-4$.

??? success "Solution"

    $$
    \begin{align*} 3x^3-2x^2+6x-4 &= \textcolor{NavyBlue}{x^2}\textcolor{BrickRed}{(3x-2)}+\textcolor{NavyBlue}{2}\textcolor{BrickRed}{(3x-2)} \end{align*}
    $$

    Working in pairs, factor out the greatest common factor for each pair of terms.

    $x^2$ is the greatest common factor of the first two terms, and positive $2$ is the greatest common factor of the last two terms. Notice that the remaining factor for each pair is the same, $(3x - 2)$. When this happens, we know that we can factor by grouping.

    $$
    \begin{align*} \textcolor{NavyBlue}{x^2}\textcolor{BrickRed}{(3x-2)}+\textcolor{NavyBlue}{2}\textcolor{BrickRed}{(3x-2)} = \textcolor{BrickRed}{(3x-2)}\textcolor{NavyBlue}{(x^2+2)} \end{align*}
    $$

    Factor $(3x-2)$, which is common to both groupings.

    Factoring is complete, since $x^2+2$ cannot be factored further.

    This method can certainly save time, but it will not work for every polynomial.

    In order to use the method of grouping to factor a polynomial, the remaining factor from each grouping must be the same after the initial factoring has been completed.

    Consider this next example.

    $$
    x^3 - x^2 - 7x + 14
    $$

    We take an $x^2$ from the first two terms. In the second two terms, we can pull out a $-7$.

    $$
    \underbrace{x^3 - x^2}_{\large x^2\textcolor{BrickRed}{(x - 1)}} - \underbrace{7x + 14}_{\large -7\textcolor{BrickRed}{(x - 2)}}
    $$

    Here the remaining factors $(x-1)$ and $(x-2)$ are not the same, so the next common factor step cannot be carried out.

    This cubic cannot be factored by the grouping method.

    A cubic polynomial of the form $ax^3+bx^2+cx+d$ can be factored by grouping if $ad=bc$.

    In our first example, $3x^3-2x^2+6x-4$,

    $$
    \begin{align*} ad &= (3)(-4) = -12 \\ bc &= (-2)(6) = -12 \end{align*}
    $$

    Since $ad=bc$, we were able to factor by grouping.

    But in our second example, $x^3 - x^2 - 7x + 14$,

    $$
    \begin{align*} ad &= (1)(14) = 14 \\ bc &= (-1)(-7) = 7 \end{align*}
    $$

    Since $ad \neq bc$, grouping will not work.

    This rule makes it easier to determine if the grouping method for factoring will work, otherwise you must carry out the first step by factoring each group of terms to see, if in fact, you can continue.

    Here is one more example of factoring using the grouping method.

#### Check Your Understanding B

##### Question—Version 1

Fully factor $x^{3}+x^{2}-4x-4$, by grouping.

##### Answer—Version 1

$(x-2)(x+2)(x+1)$

##### Feedback—Version 1

Starting with $x^{3}+x^{2}-4x-4$, we see that $x^{2}$ is a common factor of the first two terms $x^{3}+x^{2}$ and $-4$ is a factor of the last two terms $-4x-4$ so

$\begin{aligned} x^{3}+x^{2}-4x-4 &=x^{2}(x+1)-4(x+1), &\text{then common factor } (x+1) \text{ from each grouping} \\ &=(x+1)(x^{2}-4) \\ &=(x+1)(x+2)(x-2) \end{aligned}$

A cubic of the form $ax^{3}+bx^{2}+cx+d$ can be factored by grouping when $ad = bc$.

#### Example 3

Factor the $5^{th}$ degree or quintic polynomial $x^5+4x^4-2x^3-8x^2+x+4$.

??? success "Solution"

    Start by pairing the terms and factoring out the greatest common factor from each pair.

    $$
    \begin{align*} x^5+4x^4-2x^3-8x^2+x+4 &= x^4\textcolor{BrickRed}{(x+4)}-2x^2\textcolor{BrickRed}{(x+4)}+\textcolor{BrickRed}{(x+4)} \end{align*}
    $$

    Notice here the last two terms do not appear to have a common factor. A factor $1$ can be used here and should be written in to make it easier to see the next step, where the common factor of $(x + 4)$ is factored from each grouping.

    $$
    \begin{align*} x^4\textcolor{BrickRed}{(x+4)}-2x^2\textcolor{BrickRed}{(x+4)}+\textcolor{BrickRed}{(x+4)} &= x^4\textcolor{BrickRed}{(x+4)}-2x^2\textcolor{BrickRed}{(x+4)}+1\textcolor{BrickRed}{(x+4)} \\ &= (x+4)(x^4-2x^2+1) \end{align*}
    $$

    When the second common factoring step is complete we are left with a quartic factor $(x^4-2x^2+1)$.

    Usually we need to apply the factor theorem to factor quartic polynomials, but in this case, the quartic is “quadratic in form”,

    $$
    (x^2)^2-2(x^2)+1
    $$

    so we can factor it much like a quadratic.

    We will break up the $x^4$ by putting an $x^2$ in each bracket. And the last term, a positive $1$ can be obtained by multiplying $-1 \times -1$. We place $-1$ as the last term in each bracket and check that the middle term, $-2x^2$, is obtained when we expand these two factors.

    $$
    (x+4)(x^4-2x^2+1) = (x+4)\color{NavyBlue}(x^2-1)\color{Mulberry}(x^2-1)
    $$

    We now have $2$ factors of $(x^2-1)$ which is a difference of perfect squares and can be factored as such.

    $$
    (x+4)\color{NavyBlue}(x^2-1)\color{Mulberry}(x^2-1) = (x+4)\color{NavyBlue}(x-1)(x+1)\color{Mulberry}(x-1)(x+1)
    $$

    Tidy up your final answer by combining factors that are the same and ordering factors according to the degree of the factor.

    $$
    (x+4)\color{NavyBlue}(x-1)(x+1)\color{Mulberry}(x-1)(x+1) = (x+4)(x-1)^2(x+1)^2
    $$

    Below is a summary of all the steps taken to factor the quintic polynomial.

    $$
    \begin{align*} x^5+4x^4-2x^3-8x^2+x+4 &= x^4\textcolor{BrickRed}{(x+4)}-2x^2\textcolor{BrickRed}{(x+4)}+\textcolor{BrickRed}{(x+4)} \\ &= x^4\textcolor{BrickRed}{(x+4)}-2x^2\textcolor{BrickRed}{(x+4)}+1\textcolor{BrickRed}{(x+4)} \\ &= (x+4)(x^4-2x^2+1) \\ &= (x+4)\color{NavyBlue}(x^2-1)\color{Mulberry}(x^2-1) \\ &= (x+4)\color{NavyBlue}(x-1)(x+1)\color{Mulberry}(x-1)(x+1) \\ &= (x+4)(x-1)^2(x+1)^2 \end{align*}
    $$

## Lesson Part 3

### Factoring Sum and Difference of Cubes

#### Difference of Squares

If a quadratic polynomial is of the form $a^2x^2-b^2$, then

$$
a^2x^2-b^2=(ax+b)(ax-b)
$$

From our study of quadratics, we are familiar with this rule. The two factors simply being the sum and difference of the square roots of each term.

e.g.,

$$
4x^2-25=(2x+5)(2x-5)
$$

Can we factor the “difference of perfect cubes” using a similar rule?

#### Example 4

Factor $x^3-125$.

??? success "Solution"

    Let $P(x)=x^3-125$.

    We start by applying the factor theorem.

    $$
    \begin{align*} P(5) &= (5)^3-125 \\ &= 0 \end{align*}
    $$

    Therefore, $(x-5)$ is a factor.

    Notice this factor is the difference in the cube roots of the terms of the expression we are factoring.

    The quadratic factor can be obtained by long division, synthetic division, or the “have and need” method, which we will use here.

    $$
    x^3-125 = (x-5)(\blacksquare x^2+\blacksquare x+\blacksquare)
    $$

    The first term of the quadratic factor must be $x^2$ to obtain the $x^3$ and the last term must be $25$ to obtain the $-125$.

    $$
    x^3-125 = (x-5)(x^2+\blacksquare x+25)
    $$

    Expanding what we have so far we see that we have the first term and the last term, but we also **have** a $-5x^2$ and a $25x$, two terms that are not in the original polynomial.

    $$
    (x-5)(x^2-125) = x^3-5x^2+25x-125
    $$

    Therefore, we **need** to generate $5x^2 - 25x$. Factoring the common factor of $5x$ from the two needed terms, we are left with the $(x - 5)$ factor.

    $$
    5x^2-25x = 5x(x-5)
    $$

    Hence, the middle term must be $5x$.

    $$
    \begin{align*} x^3-125 &= (x-5)(x^2+5x+25) \end{align*}
    $$

    This factoring is complete since the quadratic factor cannot be factored further.

#### Example 5

Factor $8x^3+27$, which is the sum of cubes.

??? success "Solution"

    We could start by applying the factor theorem. However, it is easier to set $8x^3 + 27 = 0$ to find the value of $x$ which will produce a zero for this expression. Since there is only one $x$ term in this equation, we can isolate $x$.

    $$
    \begin{align*} 8x^3 + 27 &= 0 \\ x &= \sqrt[3]{\frac{-27}{8}} \\ x &= -\frac{3}{2} \end{align*}
    $$

    Here $x = -\frac{3}{2}$, so we could use $\left(x+\frac{3}{2}\right)$ or $(2x+3)$ as the first factor.

    Note that the terms of $(2x+3)$ are the cube roots of the terms of the expression we are factoring, $8x^3+27$.

    Now you find the corresponding quadratic factor using the have and need method.

    $$
    8x^3+27 = (2x+3)(\blacksquare x^2+\blacksquare x+\blacksquare)
    $$

    The first term of the quadratic factor must be $4x^2$ to obtain the $8x^3$ and the last term must be $9$ to obtain the $27$.

    $$
    8x^3+27 = (2x+3)(4x^2+\blacksquare x+9)
    $$

    Expand what we have so far.

    Have:

    $$
    8x^3+12x^2+18x+27
    $$

    Need:

    $$
    -12x^2-18x=-6x(2x+3)
    $$

    Hence the middle term must be $-6x$.

    $$
    8x^3+27 = (2x+3)(4x^2-6x+9)
    $$

    The factoring is complete since the quadratic factor cannot be factored further. This will always be the case when factoring sum and difference of cubes.

    There are formulas that can be applied to factor sum and difference of cubes.

    We can develop these by applying the steps used in the previous examples to a general form of the polynomial.

    To develop the factoring formula for the difference of cubes, we will start with $a^3x^3-b^3$.

    It can be shown that this expression will equal zero when $x=\sqrt[3]{\frac{b^3}{a^3}}$, therefore $x=\frac{b}{a}$ so $(ax-b)$ can be used as the first factor.

    $$
    a^3x^3-b^3 = (ax-b)(\blacksquare x^2+\blacksquare x+\blacksquare)
    $$

    Working in general with our “have and need” method, the first term of the quadratic factor must be $a^2x^2$ to obtain the $a^3x^3$ and the last term must be $b^2$ to obtain the $b^3$.

    $$
    a^3x^3-b^3 = (ax-b)(a^2x^2+\blacksquare x+b^2)
    $$

    Expanding what we have so far,

    We see that we have:

    $$
    a^3x^3-a^2bx^2+ab^2x-b^3
    $$

    We must eliminate the middle two terms. So the opposite sign of those terms is what we need.

    So therefore, we need:

    $$
    a^2bx^2-ab^2x=abx(ax-b)
    $$

    Hence, the middle term must be $abx$.

    $$
    a^3x^3-b^3 = (ax-b)(a^2x^2+abx+b^2)
    $$

    We now have the formula for factoring a difference of cubes.

    We could repeat this process for the sum of cubes to determine a different formula. This would show that

    $$
    a^3x^3+b^3=(ax+b)(a^2x^2-abx+b^2)
    $$

##### In general, an expression containing the sum of two perfect cubes can be factored using

$$
A^3+B^3=\textcolor{BrickRed}{(A+B)}(A^2-AB+B^2)
$$

An expression containing the difference of two perfect cubes can be factored using

$$
A^3-B^3=\textcolor{BrickRed}{(A-B)}(A^2+AB+B^2)
$$

Notice in each case that the first factor is the sum or difference of the cube roots of the terms of the original expression. The second factor in each expression can always be obtained using a “have and need” method or long division.

#### Example 6

Use the general form of factoring differences of perfect cubes to factor $64x^3-1=(4x)^3-(1)^3$.

??? success "Solution"

    Note that $A=4x$ and $B=1$.

    Therefore, our first factor will be $4x - 1$. Then substituting these two values for $a$ and $b$ into the second part of our formula, we have a quadratic factor built using $(4x)^2 + (4x)(1) + (1)^2$.

    $$
    \begin{align*} 64x^3-1 &= (\textcolor{Violet}{4x}-\textcolor{Mulberry}{1})\left((\textcolor{Violet}{4x})^2+(\textcolor{Violet}{4x})(\textcolor{Mulberry}{1})+(\textcolor{Mulberry}{1})^2\right) \\ &= (4x-1)(16x^2+4x+1) \end{align*}
    $$

    It may be just as easy to identify the first factor by the formula and determine the second factor using long division, synthetic division, or the “have and need” method.

### Check Your Understanding C

#### Question—Version 1

Factor the following polynomial:

$x^{3}+64$

#### Answer—Version 1

$(x+4)(x^{2}-4x+16)$

#### Feedback—Version 1

The general forms for perfect cube polynomials are $a^{3}x^{3}+b^{3}=(ax+b)(a^{2}x^{2}-abx+b^{2})$ and $a^{3}x^{3}-b^{3}=(ax-b)(a^{2}x^{2}+abx+b^{2})$.

We have $a^{3}=1$ and $b^{3}=64$ so

$x^{3}+64=(x+4)(x^{2}-4x+16)$

$x^{3}+64$ can also be factored using the factor theorem.

$P\left(\sqrt[3]{\dfrac{-64}{1}}\right)=0$, that is $P(-4)=0$ so $x+4$ is a factor. The coresponding quadratic factor can be determine by long division, synthetic division or the "have and need" method.

Note: The corresponding quadratic factor cannot be factored further when factoring the sum or difference of cubes.

## Lesson Part 4

### Factoring Quartics into Quadratics

#### Example 7

Factor the quartic polynomial, $x^4-10x^3+25x^2-25$, given there is no value $x=a$, $a \in \mathbb{Q}$ such that $P(a)=0$.

??? success "Solution"

    Since there is no $a$ such that $P(a)=0$, we will try to find two quadratic factors.

    If we use a modified version of the “have and need” method, we can factor this quartic into two quadratic factors.

    $$
    x^4-10x^3+25x^2-25 = (\textcolor{BrickRed}{x^2}+\blacksquare x+\textcolor{NavyBlue}{\blacksquare})(\textcolor{BrickRed}{x^2}+\blacksquare x+\textcolor{NavyBlue}{\blacksquare})
    $$

    The product of the first terms of each quadratic factor must be $x^4$, so the first term in each factor is $x^2$.

    $$
    \textcolor{BrickRed}{x^4}-10x^3+25x^2\textcolor{NavyBlue}{-25}=(\textcolor{BrickRed}{x^2}+\blacksquare x+\textcolor{NavyBlue}{\blacksquare})(\textcolor{BrickRed}{x^2}+\blacksquare x+\textcolor{NavyBlue}{\blacksquare})
    $$

    $$
    \color{BrickRed}\quad x^2 \times x^2 = x^4
    $$

    The product of the last terms of each quadratic factor must be $-25$. Therefore, the last terms are $-5$ and $5$, $-25$ and $1$, or $25$ and $-1$.

    $$
    \textcolor{BrickRed}{x^4}-10x^3+25x^2\textcolor{NavyBlue}{-25}=(\textcolor{BrickRed}{x^2}+\blacksquare x+\textcolor{NavyBlue}{\blacksquare})(\textcolor{BrickRed}{x^2}+\blacksquare x+\textcolor{NavyBlue}{\blacksquare})
    $$

    $$
    \color{NavyBlue}\quad -5 \times 5 = -25
    $$

    $$
    \color{NavyBlue}\quad -25 \times 1 = -25
    $$

    $$
    \color{NavyBlue}\quad 25 \times -1 = -25
    $$

    Taking a look at the middle two terms of this quartic polynomial, my gut tells me that the last two terms should be $5$ and $-5$. So we will start with these and see if we can find a solution. If, however, this doesn't work, we will need to return to this step and possibly try one of the other two cases.

    $$
    \textcolor{BrickRed}{x^4}-10x^3+25x^2\textcolor{NavyBlue}{-25}=(\textcolor{BrickRed}{x^2}+\blacksquare x\textcolor{NavyBlue}{+5})(\textcolor{BrickRed}{x^2}+\blacksquare x\textcolor{NavyBlue}{-5})
    $$

    We can let the coefficients of the middle term of each quadratic factor be $m$ and $n$.

    $$
    x^4-10x^3+25x^2-25=(x^2+mx+5)(x^2+nx-5)
    $$

    Expanding and simplifying the expression gives

    $$
    \begin{align*} x^4-10x^3+25x^2-25 &= x^4+nx^3+mx^3-5x^2+mnx^2+5x^2-5mx+5nx-25 \\ &= x^4+(n+m)x^3+mnx^2+(-5m+5n)x-25 \end{align*}
    $$

    If the left side of the equation equals the right side of the equation, we can now equate the coefficients for each term.

    Therefore,

    $$
    \begin{align} n + m &= -10 \\ mn &= 25 \\ -5m+5n=0 \quad \text{thus} \quad -m + n &= 0\qquad\qquad\qquad \end{align}
    $$

    We now have three equations and two unknowns. We will use two of the equations to solve for the two unknowns.

    Adding equation $(1)$ and equation $(3)$,

    $$
    \begin{align*} 2n &= -10 \\ n &= -5 \end{align*}
    $$

    Substitution of $n=-5$ into equation $(1)$ or equation $(3)$ results in $m=-5$.

    Having used equation $(1)$ and equation $(3)$ to solve the system of equations, it is important to ensure the solution satisfies equation $(2)$, which it does.

    Therefore,

    $$
    x^4-10x^3+25x^2-25=(x^2-5x+5)(x^2-5x-5)
    $$

    Let's not leave this problem yet. Another approach is as follows (similar to factoring by grouping).

    $$
    x^4-10x^3+25x^2-25
    $$

    First, factor $x^2$ from the first three terms of the quartic, producing a quadratic factor.

    $$
    x^4-10x^3+25x^2-25 = x^2(x^2-10x+25)-25
    $$

    We may recognize the three terms of the quadratic as terms of a perfect square with the form similar to $x^2 \pm 2ax+a^2=(x \pm a)^2$ and hence can be factored further to $(x - 5)(x - 5)$.

    By expressing this quadratic in factored form, we end up with a “difference of perfect squares” for the quartic.

    $$
    \begin{align*} x^4-10x^3+25x^2-25 &= x^2(x^2-10x+25)-25 \\ &= x^2(x-5)^2-25 \\ &= (x(x-5))^2-5^2 \end{align*}
    $$

    Using the method of factoring a difference of perfect squares, we now have

    $$
    (x(x-5))^2-5^2 = [x(x-5)-5][x(x-5)+5]
    $$

    And as you can see, we end up with the same two quadratic factors we found using the first method.

    $$
    x^4-10x^3+25x^2-25 = (x^2-5x-5)(x^2-5x+5)
    $$

    Below is a summary of all the steps taken to factor the quintic polynomial using differences of perfect squares.

    $$
    \begin{align*} x^4-10x^3+25x^2-25 &= x^2(x^2-10x+25)-25 \\ &= x^2(x-5)^2-25 \\ &= (x(x-5))^2-5^2 \\ &= [x(x-5)-5][x(x-5)+5] \\ &= (x^2-5x-5)(x^2-5x+5) \end{align*}
    $$

### Summary

You may wish to take a moment to review the factoring techniques discussed in this module and summarized here.

When factoring a polynomial, $P(x)$, of degree $3$ or greater, consider the following:

<!-- -->

-   First, look for a common factor.

-   Next, check to see if the polynomial can be factored by grouping. Cubic polynomials, $ax^3+bx^2+cx+d$, can be factored by grouping if (and only if) $ad=bc$.

-   The factor theorem can be used to determine the first factor of the polynomial. If $P(a)=0$, then $(x-a)$ is a factor. Long and synthetic division, or the “have and need” method, can be used to find the corresponding factor.

-   Polynomials of the form $ax^{2n}+bx^n+c$ are essentially quadratic in form. Factor these polynomials as you would a quadratic (it may help to make the substitution $t=x^n$ to obtain $at^2+bt+c$).

-   To factor the sum or difference of cubes, the following two formulas can be applied:

    $$
    A^3+B^3=\textcolor{BrickRed}{(A+B)}(A^2-AB+B^2)
    $$

    $$
    A^3-B^3=\textcolor{BrickRed}{(A-B)}(A^2+AB+B^2)
    $$

**Note:** Not all polynomials can be factored using these methods.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01—Version 1 |
| Lesson Part 2: Check Your Understanding B | Question 02—Version 1 |
| Lesson Part 3: Check Your Understanding C | Question 04—Version 1 |

## Review

### Question 01—Version 1

Fully factor $2x^{3}-3x^{2}-11x+6$. Use the factor theorem.

#### Answer—Version 1

$(2x-1)(x+2)(x-3)$

#### Feedback—Version 1

If $P(x)=2x^{3}-3x^{2}-11x+6$, $P(-2)=0$ so $(x+2)$ is a factor.

The corresponding quadratic factor can be found using long division, synthetic division or the "have and need" method.

$\begin{aligned} &2x^{3}-3x^{2}-11x+6 \\ &=(x+2)(2x^{2}-7x+3) \\ &=(x+2)(2x-1)(x-3) \end{aligned}$

Note: $P\left(\dfrac{1}{2}\right)=0$ and $P(3)=0$ so we could have begun the factoring process with the factor $(2x-1)$ or $(x-3)$.

### Question 01—Version 2

Fully factor $x^{3}-3x^{2}-6x+8$. Use the factor theorem.

#### Answer—Version 2

$(x-1)(x+2)(x-4)$

#### Feedback—Version 2

If $P(x)=x^{3}-3x^{2}-6x+8$, $P(-2)=0$ so $(x+2)$ is a factor.

The corresponding quadratic factor can be found using long division, synthetic division or the "have and need" method.

$\begin{aligned} &x^{3}-3x^{2}-6x+8 \\ &=(x+2)(x^{2}-5x+4) \\ &=(x+2)(x-1)(x-4) \end{aligned}$

Note: $P\left(1\right)=0$ and $P(4)=0$ so we could have begun the factoring process with the factor $(x-1)$ or $(x-4)$.

### Question 02—Version 1

Fully factor $x^{3}+x^{2}-4x-4$, by grouping.

#### Answer—Version 1

$(x-2)(x+2)(x+1)$

#### Feedback—Version 1

Starting with $x^{3}+x^{2}-4x-4$, we see that $x^{2}$ is a common factor of the first two terms $x^{3}+x^{2}$ and $-4$ is a factor of the last two terms $-4x-4$ so

$\begin{aligned} x^{3}+x^{2}-4x-4 &=x^{2}(x+1)-4(x+1) \text{, then common factor } (x+1) \text{ from each grouping} \\ &=(x+1)(x^{2}-4) \\ &=(x+1)(x+2)(x-2) \end{aligned}$

A cubic of the form $ax^{3}+bx^{2}+cx+d$ can be factored by grouping when $ad = bc$.

### Question 02—Version 2

Fully factor $2x^{3}+x^{2}-2x-1$, by grouping.

#### Answer—Version 2

$(x-1)(x+1)(2x+1)$

#### Feedback—Version 2

Starting with $2x^{3}+x^{2}-2x-1$, we see that $x^{2}$ is a common factor of the first two terms $2x^{3}+x^{2}$ and $-1$ is a factor of the last two terms $-2x-1$ so

$\begin{aligned} &2x^{3}+x^{2}-2x-1 \\ &=x^{2}(2x+1)-(2x+1) \text{, then common factor } (2x+1) \text{ from each grouping} \\ &=(2x+1)(x^{2}-1) \\ &=(2x+1)(x+1)(x-1) \end{aligned}$

A cubic of the form $ax^{3}+bx^{2}+cx+d$ can be factored by grouping when $ad = bc$.

### Question 03—Version 1

Fully factor the quartic $x^{4}-3x^{2}-4$, using the fact that it is quadratic in form.

#### Answer—Version 1

$(x^{2}+1)(x+2)(x-2)$

#### Feedback—Version 1

$x^{4}-3x^{2}-4$ is quadratic form.

$\begin{aligned} &x^{4}-3x^{2}-4 \\ &= (x^{2})^{2}-3(x^{2})-4 \text{, let } x^{2}=a \\ &=a^{2}-3a-4 \\ &=(a+1)(a-4) \text{, but } a=x^{2} \\ &=(x^{2}+1)(x^{2}-4) \\ &=(x^{2}+1)(x+2)(x-2) \end{aligned}$

### Question 03—Version 2

Fully factor the quartic $2x^{4}+x^{2}-3$, using the fact that it is quadratic in form.

#### Answer—Version 2

$(2x^{2}+3)(x+1)(x-1)$

#### Feedback—Version 2

$2x^{4}+x^{2}-3$ is quadratic form.

$\begin{aligned} &2x^{4}+x^{2}-3 \\ &= 2(x^{2})^{2}+(x^{2})-3 \text{, let } x^{2}=a \\ &=2a^{2}+a-3 \\ &=(2a+3)(a-1) \text{, but } a=x^{2} \\ &=(2x^{2}+3)(x^{2}-1) \\ &=(2x^{2}+3)(x+1)(x-1) \end{aligned}$

### Question 04—Version 1

Factor the following polynomial:

$x^{3}+64$

#### Answer—Version 1

$(x+4)(x^{2}-4x+16)$

#### Feedback—Version 1

The general forms for perfect cube polynomials are $a^{3}x^{3}+b^{3}=(ax+b)(a^{2}x^{2}-abx+b^{2})$ and $a^{3}x^{3}-b^{3}=(ax-b)(a^{2}x^{2}+abx+b^{2})$.

We have $a^{3}=1$ and $b^{3}=64$ so

$x^{3}+64=(x+4)(x^{2}-4x+16)$

$x^{3}+64$ can also be factored using the factor theorem.

$P\left(\sqrt[3]{\dfrac{-64}{1}}\right)=0$, that is $P(-4)=0$ so $x+4$ is a factor. The coresponding quadratic factor can be determine by long division, synthetic division or the "have and need" method.

Note: The corresponding quadratic factor cannot be factored further when factoring the sum or difference of cubes.

### Question 04—Version 2

Factor the following polynomial:

$125x^{3}+64$

#### Answer—Version 2

$(5x+4)(25x^{2}-20x+16)$

#### Feedback—Version 2

The general forms for perfect cube polynomials are $a^{3}x^{3}+b^{3}=(ax+b)(a^{2}x^{2}-abx+b^{2})$ and $a^{3}x^{3}-b^{3}=(ax-b)(a^{2}x^{2}+abx+b^{2})$.

We have $a^{3}=125$ and $b^{3}=64$ so

$125x^{3}+64=(5x+4)(25x^{2}-20x+16)$

$125x^{3}+64$ can also be factored using the factor theorem.

$P\left(\sqrt[3]{\dfrac{-64}{125}}\right)=0$, that is $P\left(-\dfrac{4}{5}\right)=0$ so $5x+4$ is a factor. The coresponding quadratic factor can be determine by long division, synthetic division or the "have and need" method.

Note: The corresponding quadratic factor cannot be factored further when factoring the sum or difference of cubes.

## Exercises

1.  Factor the following polynomials using the factor theorem.

    <!-- -->

    a.  $x^3 - 4x^2 + x + 6$
    b.  $x^3 + 8x^2 + 21x + 18$
    c.  $x^4 - x^3 - 3x^2 + x + 2$

2.  Factor by grouping.

    <!-- -->

    a.  $x^3 - 2x^2 - 2x + 4$
    b.  $-3x^3 + 6x^2 + 7x - 14$
    c.  $x^3 - 3x^2 - 4x + 12$
    d.  $2x^3 + 10x^2 - 4x - 20$
    e.  $x^7 - 3x^6 + x^5 - 3x^4 + x^3 - 3x^2 + x - 3$

3.  Factor each expression.

    <!-- -->

    a.  $x^3 - 8$
    b.  $27x^3 + 1$
    c.  $625x^3 - 40$
    d.  $125 - 64x^3$

4.  Factor the following trinomials.

    <!-- -->

    a.  $x^4 - 5x^2 + 4$
    b.  $x^4 - 2x^2 + 1$
    c.  $x^6 + 4x^3 + 4$
    d.  $4y^4 + 11y^2 - 3$
    e.  $2x^4 - 22x^2 + 36$

5.  Factor fully, using an appropriate method.

    <!-- -->

    a.  $5t^3 + 3t^2 - 12t + 4$
    b.  $x^4 - 5x^3 + 2x^2 + 8x$
    c.  $2y^3 - 6y^2 + y - 3$
    d.  $3n^4 + 6n^2 + 3$
    e.  $3x^4 + 2x^2 - 5$
    f.  $3y^4 - 243$
    g.  $2x^5 - 3x^4 - 16x^2 + 24x$
    h.  $6u^5 - 2u^4 - 9u^2 + 3u$
    i.  $x^6 - 16x^3 + 64$

6.  Factor fully.

    <!-- -->

    a.  $5(1 - p)^2 + 20(1 - p) + 15$
    b.  $(2x + 3)^3 - (x + 1)^3$
    c.  $4(x - 2)^3 - 7(x - 2) - 3$
    d.  $2\sin^2{(x)} + 7\sin{(x)} + 3$
    e.  $\cos^3{(x)} - 1$
    f.  $\sin{(x)}\cos{(x)} - \cos{(x)} + 3\sin{(x)} - 3$
    g.  $3^{2x} - 10(3^{x}) + 9$
    h.  $2^{3x} - 1$

7.  Factor fully.

    <!-- -->

    a.  $3x^2 - 5xy - 2y^2$
    b.  $x^4y^4 - z^4$
    c.  $x^3 + 8y^3$
    d.  $x^4y^4 - 13x^2y^2 + 36$
    e.  $x^3 + x^2y - xy - y^2$
    f.  $(x + y)^3 - z^3$

8.  <!-- -->

    a.  Given $f(x) = 2x^4 + 3x^3 - 5x^2 + 3x + 2$. If $k$ is a non-zero real root of $f(x)=0$, show that $\frac{1}{k}$ is a also a root.
    b.  Let $p(x) = 0$ be an equation whose roots are all non-zero real numbers. State a sufficient condition on the coefficients of $p(x)$ that will ensure that the roots of $p(x)=0$ occur in reciprocal pairs. That is, if $k$ is a root of $p(x),\ k\neq 0,\ k\in\mathbb{R}$, then $\frac{1}{k}$ must also be a root. Prove your assertion for fifth and sixth degree polynomials.
    c.  Factor the polynomial $q(x) = 42x^4 - 299x^3 + 614x^2 - 299x + 42$, given that $P(3) = 0$.

9.  Factor fully.

    <!-- -->

    a.  $abx^3 + (a + b - ab)x^2 + (1 - a - b)x - 1$
    b.  $x^3 - (p + q - r)x^2 + (pq - pr - qr)x + pqr$

10. The factors of $5x^2 + kxy - 6y^2 + 13x - 5y + 6$ are of the form $(ax + by + c)(dx + ey + f)$, where $a, b, c, d, e, f$ are integers. Find the value of $k$.

11. <!-- -->

    a.  Factor $x^{12}-1$ fully.
    b.  List all polynomials of the form $x^4 + bx^3 +cx^2 + dx + e$ with rational coefficients that are factors of the polynomial, $x^{12}-1$.

??? success "Answers"

    1.  <!-- -->

        a.  $(x + 1)(x - 2)(x - 3)$
        b.  $(x + 2)(x + 3)^2$
        c.  $(x - 2)(x - 1)(x + 1)^2$

    2.  <!-- -->

        a.  $(x - 2)(x^2 - 2)$
        b.  $-(x - 2)(3x^2 - 7)$
        c.  $(x - 3)(x - 2)(x + 2)$
        d.  $2(x + 5)(x^2 - 2)$
        e.  $(x - 3)(x^2 + 1)(x^4 + 1)$

    3.  <!-- -->

        a.  $(x - 2)(x^2 + 2x + 4)$
        b.  $(3x + 1)(9x^2 - 3x + 1)$
        c.  $5(5x - 2)(25x^2 + 10x + 4)$
        d.  $-(4x-5)(16x^2 + 20x + 25)$

    4.  <!-- -->

        a.  $(x - 2)(x + 2)(x - 1)(x + 1)$
        b.  $(x - 1)^2(x + 1)^2$
        c.  $(x^3 + 2)^2$
        d.  $(2y - 1)(2y + 1)(y^2 + 3)$
        e.  $2(x - 3)(x + 3)(x^2 - 2)$

    5.  <!-- -->

        a.  $(5t - 2)(t - 1)(t + 2)$
        b.  $x(x + 1)(x - 2)(x - 4)$
        c.  $(2y^2 + 1)(y - 3)$
        d.  $3(n^2 + 1)^2$
        e.  $(x - 1)(x + 1)(3x^2 + 5)$
        f.  $3(y - 3)(y + 3)(y^2 + 9)$
        g.  $x(x - 2)(2x - 3)(x^2 + 2x + 4)$
        h.  $u(3u - 1)(2u^3 - 3)$
        i.  $(x - 2)^2(x^2 + 2x + 4)^2$

    6.  <!-- -->

        a.  $5(p-4)(p-2)$
        b.  $(x + 2)(7x^2 + 19x + 13)$
        c.  $(2x - 3)(2x - 7)(x - 1)$
        d.  $(2\sin{(x)} + 1)(\sin{(x)} + 3)$
        e.  $(\cos{(x)} - 1)(\cos^2{(x)} + \cos{(x)} + 1)$
        f.  $(\cos{(x)} + 3)(\sin{(x)} - 1)$
        g.  $\left( 3^x - 9 \right)\left( 3^x - 1 \right)$
        h.  $(2^x - 1)(2^{2x} + 2^x + 1)$

    7.  <!-- -->

        a.  $(3x + y)(x - 2y)$
        b.  $(xy - z)(xy + z)(x^2y^2 + z^2)$
        c.  $(x + 2y)(x^2 - 2xy + 4y^2)$
        d.  $(xy - 3)(xy + 3)(xy - 2)(xy + 2)$
        e.  $(x + y)(x^2 - y)$
        f.  $((x + y) - z)((x + y)^2 + (x + y)z + z^2) = (x + y - z)(x^2 + 2xy + y^2 + xz + yz + z^2)$

    8.  <!-- -->

        a.  $k$ is a non-zero root so $f(k) = 0$; $f\left( \frac{1}{k} \right) = \frac{f(k)}{k^4} = 0, \therefore x = \frac{1}{k}$ is a non-zero root.

        b.  Coefficients form a palindromic sequence $(a_{n - i} = a_i, i = 0 \dots n, n = \text{deg}(f(x)) )$. For example, the coefficients of $f(x)$ in part (a) form the sequence $\{ 2, 3, -5, 3, 2 \}$, which is palindromic.

            The general $5^{th}$ and $6^{th}$ degree polynomials are given by $ax^5 + bx^4 + cx^3 + cx^2 + bx + a = 0$ and $ax^6 + bx^5 + cx^4 + dx^3 + cx^2 + bx + a = 0$ respectively; verify that $P\left( \frac{1}{k} \right) = \dfrac{P(k)}{k^n} = 0$ for $n = 5, 6$.

        c.  $q(x) = (x - 3)(3x - 1)(2x - 7)(7x - 2)$

    9.  <!-- -->

        a.  $abx^3 + (a + b - ab)x^2 + (1 - a - b)x - 1 = (ax + 1)(bx + 1)(x - 1)$; note $P(1) = 0$
        b.  $x^3 - (p + q - r)x^2 + (pq - pr - qr)x + pqr = (x - p)(x - q)(x + r)$; note $P(p) = P(q) = P(-r) = 0$

    10. $k = -13$

    11. <!-- -->

        a.  $x^{12}-1 = (x - 1)(x + 1)(x^2 + 1)(x^2 + x + 1)(x^2 - x + 1)(x^4 - x^2 + 1)$

        b.  There are seven such $4^{th}$ degree polynomial factors:

            <!-- -->

            -   $x^4 - x^2 + 1$
            -   $(x^2 + x + 1)(x^2 - x + 1)=x^4 +x^2 + 1$
            -   $(x - 1)(x + 1)(x^2 + 1)= x^4 - 1$
            -   $(x - 1)(x + 1)(x^2 + x + 1) = x^4 + x^3 - x - 1$
            -   $(x - 1)(x + 1)(x^2 - x + 1) = x^4 - x^3 + x - 1$
            -   $(x^2 + 1)(x^2 + x + 1)=x^4 +x^3 + 2x^2 + x + 1$
            -   $(x^2 + 1)(x^2 - x + 1) = x^4 - x^3 + 2x^2 - x + 1$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} x^3 - 2x^2 - 2x + 4 &= x^2(x - 2) - 2(x - 2) \\ &= (x^2 - 2)(x - 2) \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} -3x^3 + 6x^2 + 7x - 14 &= -3x^2(x - 2) + 7(x - 2) \\ &= -(x - 2)(3x^2 - 7) \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} x^3 - 3x^2 - 4x + 12 &= x^2(x - 3)- 4(x - 3) \\ &= (x - 3)(x^2 - 4) \\ &= (x - 3)(x - 2)(x + 2) \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} 2x^3 + 10x^2 - 4x - 20 &= 2x^2(x + 5)- 4(x+ 5) \\ &= (x + 5)(2x^2 - 4) \\ &= 2(x + 5)(x^2 - 2) \end{align*}
            $$

        e.  &nbsp;

            $$
            \begin{align*} x^7 - 3x^6 + x^5 - 3x^4 + x^3 - 3x^2 + x - 3 &= x^6(x - 3) + x^4(x - 3) + x^2(x - 3) + (x - 3)\\ &= (x - 3)(x^6 + x^4 + x^2 + 1) \\ &= (x - 3)\left[x^4(x^2 + 1) + (x^2 + 1)\right] \\ &= (x - 3)(x^2 + 1)(x^4 + 1) \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} x^4 - 5x^2 + 4 &= (x^2)^2 - 5(x^2) + 4,\text{ let } u=x^2 \\ &= u^2 - 5u + 4 \\ &= (u - 4)(u - 1) \\ &= (x^2 - 4)(x^2 - 1) \\ &= (x - 2)(x + 2)(x - 1)(x + 1) \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} x^4 - 2x^2 + 1 &= (x^2)^2 - 2(x^2) + 1,\text{ let } u=x^2 \\ &= u^2 - 2u + 1 \\ &= (u - 1)(u - 1) \\ &= (x^2 - 1)(x^2 - 1) \\ &= (x - 1)(x + 1)(x - 1)(x + 1) \\ &= (x - 1)^2(x + 1)^2 \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} x^6 + 4x^3 + 4 &= (x^3)^2 + 4(x^3) + 4,\text{ let } w=x^3 \\ &= w^2 + 4w + 4 \\ &= (w + 2)^2 \\ &= (x^3 + 2)^2 \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} 4y^4 + 11y^2 - 3 &= 4(y^2)^2 + 11(y^2) - 3,\text{ let } t=y^2 \\ &= 4t^2 + 11t - 3 \\ &= (4t - 1)(t + 3) \\ &= (4y^2 - 1)(y^2 + 3) \\ &= (2y - 1)(2y + 1)(y^2 + 3) \end{align*}
            $$

        e.  &nbsp;

            $$
            \begin{align*} 2x^4 - 22x^2 + 36 &= 2(x^4 - 11x^2 + 18) \\ &= 2\left((x^2)^2 - 11(x^2) + 18\right),\text{ let } u=x^2 \\ &= 2(u^2 - 11u + 18) \\ &= 2(u - 9)(u - 2) \\ &= 2(x^2 - 9)(x^2 - 2) \\ &= 2(x - 3)(x + 3)(x^2 - 2) \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  Factoring these expressions can be done with or without substitution.

        <!-- -->

        a.  Let $u = 1 - p$. Then

            $$
            \begin{align*} 5(1 - p)^2 + 20(1 - p) + 15 &= 5u^2 + 20u + 15 \\ &= 5(u^2 + 4u + 3) \\ &= 5(u + 3)(u + 1) \\ \therefore 5(1 - p)^2 + 20(1 - p) + 15 &= 5\left[(1 - p) + 3\right]\left[(1 - p) + 1\right] \\ &= 5(4 - p)(2 - p) \end{align*}
            $$

        b.  Let $u = 2x + 3, v = x + 1$. Then

            $$
            \begin{align*} (2x + 3)^3 - (x + 1)^3 &= u^3 - v^3 \\ &= (u - v)(u^2 + uv + v^2) \\ \therefore (2x + 3)^3 - (x + 1)^3 &= \left[2x + 3 - (x + 1)\right]\left[(2x + 3)^2 + (2x + 3)(x + 1) + (x + 1)^2\right] \\ &= (x + 2)(4x^2 + 12x + 9 + 2x^2 + 5x + 3 + x^2 + 2x + 1) \\ &= (x + 2)(7x^2 + 19x + 13) \end{align*}
            $$

        c.  Let $t = x - 2$. Then

            $$
            \begin{align*} 4(x - 2)^3 - 7(x - 2) - 3 &= 4t^3 - 7t - 3 \\ &= (t + 1)(4t^2 - 4t - 3) \\ &= (t + 1)(2t + 1)(2t - 3) \\ \therefore 4(x - 2)^3 - 7(x - 2) - 3 &= \left[(x - 2) + 1\right]\left[2(x - 2) + 1\right]\left[2(x - 2) - 3\right] \\ &= (x - 1)(2x - 3)(2x - 7) \end{align*}
            $$

        d.  Let $r = \sin{(x)}$. Then

            $$
            \begin{align*} 2\sin^2{(x)} + 7\sin{(x)} + 3 &= 2r^2 + 7r + 3 \\ &= (2r + 1)(r + 3) \\ \therefore 2\sin^2{(x)} + 7\sin{(x)} + 3 &= (2\sin{(x)} + 1)(\sin{(x)} + 3) \end{align*}
            $$

        e.  Let $w = \cos{(x)}$. Then

            $$
            \begin{align*} \cos^3{(x)} - 1 &= w^3 - 1 \\ &= (w - 1)(w^2 + w + 1) \\ \therefore \cos^3{(x)} - 1 &= (\cos{(x)} - 1)(\cos^2{(x)} + \cos{(x)} + 1) \\ \end{align*}
            $$

        f.  Factoring by grouping,

            $$
            \begin{align*} \sin{(x)}\cos{(x)} - \cos{(x)} + 3\sin{(x)} - 3 &= \cos{(x)}(\sin{(x)} - 1) + 3(\sin{(x)} - 1) \\ &= (\cos{(x)} + 3)(\sin{(x)} - 1) \end{align*}
            $$

        g.  Let $a = 3^x$. Then

            $$
            \begin{align*} 3^{2x} - 10(3^x) + 9 &= \left( 3^{x}\right)^2 - 10(3^x) + 9 \\ &= a^2 - 10a + 9 \\ &= (a - 9)(a - 1) \\ \therefore 3^{2x} - 10(3^{x}) + 9 &= \left(3^x - 9 \right)\left(3^x - 1 \right) \end{align*}
            $$

            This could also be expressed as $9(3^{x-2} - 1)(3^x - 1)$.

        h.  Let $b = 2^x$. Then

            $$
            \begin{align*} 2^{3x} - 1 &= b^3 - 1 \\ &= (b - 1)(b^2 + b + 1) \\ \therefore 2^{3x} - 1 &= (2^x - 1)(2^{2x} + 2^x + 1) \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Since $k$ is a non-zero root of $f(x)$ then $f(k) = 2k^4 + 3k^3 - 5k^2 + 3k + 2 = 0, k \neq 0$,

            $$
            \begin{align*} f\left( \frac{1}{k} \right) &= 2\left( \frac{1}{k} \right)^4 + 3\left( \frac{1}{k} \right)^3 - 5\left( \frac{1}{k} \right)^2 + 3\left( \frac{1}{k} \right) + 2 \\ &= \frac{2}{k^4} + \frac{3}{k^3} - \frac{5}{k^2} + \frac{3}{k} + 2 \\ &= \left( \frac{2}{k^4} + \frac{3}{k^3} - \frac{5}{k^2} + \frac{3}{k} + 2 \right) \times \frac{k^4}{k^4} & (k \neq 0) \\ &= \frac{2 + 3k - 5k^2 + 3k^3 + 2k^4}{k^4} \\ &= \frac{f(k)}{k^4} \\ &= \frac{0}{k^4} & (\text{since } f(k) = 0) \\ &= 0 \end{align*}
            $$

            Therefore, $\frac{1}{k}$ is a root of $f(x)$ since $f\left(\frac{1}{k}\right)=0$.

        b.  If $p(x)$ is a polynomial whose roots are all non-zero real numbers, and if its coefficients form a palindromic sequence, then all of its roots occur in reciprocal pairs. In the case of fifth degree polynomials, let $p(x) = ax^5 + bx^4 + cx^3 + cx^2 + bx + a, a \neq 0$ be a polynomial whose roots are all non-zero real numbers, and whose coefficients form a palindromic sequence. Let $k$ be any non-zero root of $p(x), k \neq 0, k \in \mathbb{R}$. Then $p(k) = ak^5 + bk^4 + ck^3 + ck^2 + bk + a = 0$. Considering its reciprocal, $\frac{1}{k}$,

            $$
            \begin{align*} p\left( \frac{1}{k} \right) &= a \left( \frac{1}{k} \right)^5 + b \left( \frac{1}{k} \right)^4 + c\left( \frac{1}{k} \right)^3 + c \left( \frac{1}{k} \right)^2 + b \left( \frac{1}{k} \right) + a \\ &= \frac{a}{k^5} + \frac{b}{k^4} + \frac{c}{k^3} + \frac{c}{k^2} + \frac{b}{k} + a \\ &= \left( \frac{a}{k^5} + \frac{b}{k^4} + \frac{c}{k^3} + \frac{c}{k^2} + \frac{b}{k} + a \right) \times \frac{k^5}{k^5} & (\text{since } k \neq 0) \\ &= \frac{a + bk + ck^2 + ck^3 + bk^4 + ak^5}{k^5} \\ &= \frac{p(k)}{k^5} \\ &= 0 \end{align*}
            $$

            Therefore $\frac{1}{k}, k \neq 0, k \in \mathbb{R}$ is also a root of $p(x)$. In the case of sixth degree polynomials, let $q(x) = ax^6 + bx^5 + cx^4 + dx^3 + cx^2 + bx + a, a \neq 0$ be a polynomial whose roots are all non-zero real numbers, and whose coefficients form a palindromic sequence. Let $k$ be any root of $q(x), k \neq 0, k \in \mathbb{R}$. Then $q(k) = ak^6 + bk^5 + ck^4 + dk^3 + ck^2 + bk + a = 0$. Considering its reciprocal, $\frac{1}{k}$,

            $$
            \begin{align*} p\left( \frac{1}{k} \right) &= a \left( \frac{1}{k} \right)^6 + b \left( \frac{1}{k} \right)^5 + c\left( \frac{1}{k} \right)^4 + d \left( \frac{1}{k} \right)^3 + c \left( \frac{1}{k} \right)^2 + b \left( \frac{1}{k} \right) + a \\ &= \frac{a}{k^6} + \frac{b}{k^5} + \frac{c}{k^4} + \frac{d}{k^3} + \frac{c}{k^2} + \frac{b}{k} + a \\ &= \left( \frac{a}{k^6} + \frac{b}{k^5} + \frac{c}{k^4} + \frac{d}{k^3} + \frac{c}{k^2} + \frac{b}{k} + a \right) \times \frac{k^6}{k^6} & (\text{since } k \neq 0) \\ &= \frac{a + bk + ck^2 + dk^3 + ck^4 + bk^5 + ak^6}{k^6} \\ &= \frac{p(k)}{k^6} \\ &= 0 \end{align*}
            $$

            Therefore $\frac{1}{k}, k \neq 0, k \in \mathbb{R}$ is also a root of $p(x)$.

        c.  Since $P(3) = 0$, by the factor theorem, $(x - 3)$ is a factor of $P(x)$. By part (b), $\frac{1}{3}$ is also a root of $P(x)$, so $(3x - 1)$ is also a factor of $P(x)$. Dividing $P(x) = 42x^4 - 299x^3 + 614x^2 - 299x + 42$ by $d(x) = (x - 3)(3x - 1) = 3x^2 - 10x + 3$,

            |   |   |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   |   |   | $14x^2$ | $-$ | $53x$ | $+$ | $14$ |
            | $3x^2 - 10x + 3$ |   | $42x^4$ | $-$ | $299x^3$ | $+$ | $614x^2$ | $-$ | $299x$ | $+$ | $42$ |
            |   | $-$ | $(42x^4$ | $-$ | $140x^3$ | $+$ | $42x^2)$ |   |   |   |   |
            |   |   |   |   | $-159x^3$ | $+$ | $572x^2$ | $-$ | $299x$ |   |   |
            |   |   |   | $-$ | $(-159x^3$ | $+$ | $530x^2$ | $-$ | $159x)$ |   |   |
            |   |   |   |   |   |   | $42x^2$ | $-$ | $140x$ | $+$ | $42$ |
            |   |   |   |   |   | $-$ | $(42x^2$ | $-$ | $140x$ | $+$ | $42)$ |
            |   |   |   |   |   |   |   |   |   |   | $0$ |

            So $P(x) = (x - 3)(3x - 1)(14x^2 - 53x + 14) = (x - 3)(3x - 1)(2x - 7)(7x - 2)$. Note that the remaining two roots of $P(x)$ are $\frac{7}{2}, \frac{2}{7}$, which is also a reciprocal pair.

    9.  There is no solution provided for this question.

    10. Since $5x^2 + kxy - 6y^2 + 13x - 5y + 6 = (ax + by + c)(dx + ey + f), a, b, c, d, e, f \in \mathbb{Z}$, we have $ad = 5$ since $(ax)(dx) = 5x^2$.

        Let $a = 5$ and $d = 1$. Considering only the terms in $x$, we can factor

        $$
        5x^2 + 13x + 6 = (5x + 3)(x + 2)
        $$

        Thus $(5x + by + 3)(x + ey + 2) = 5x^2 + kxy - 6y^2 + 13x - 5y + 6$. Expanding the expression, we have

        $$
        \begin{align*} 5x^2 + 5exy + 10x + bxy + bey^2 + 2by + 3x + 3ey + 6 &= 5x^2 + kxy - 6y^2 + 13x - 5y + 6 \\ 5x^2 + (5e + b)xy + bey^2 + 13x + (2b + 3e)y + 6 &= 5x^2 + kxy - 6y^2 + 13x - 5y + 6 \\ \end{align*}
        $$

        Equating coefficients,

        $$
        \begin{align} 5e + b &= k \\ be &= -6 \\ 2b + 3e &= -5 \end{align}
        $$

        From $(2)$, $b, e \neq 0$ and $b = -\frac{6}{e}$. Substituting this into $(3)$,

        $$
        \begin{align*} 2\left( -\frac{6}{e} \right) + 3e &= -5 \\ -\frac{12}{e} + 3e &= -5 \\ -12 + 3e^2 &= -5e \\ 3e^2 + 5e - 12 &= 0 \\ (3e - 4)(e + 3) &= 0 \\ e &= \frac{4}{3}, -3 \end{align*}
        $$

        Since $e \in \mathbb{Z}$, $e = -3$ and thus $b = \frac{-6}{-3} = 2$. Therefore, using $(1)$, $k = 5e + b = 5(-3) + 2 = -13$.

    11. There is no solution provided for this question.
