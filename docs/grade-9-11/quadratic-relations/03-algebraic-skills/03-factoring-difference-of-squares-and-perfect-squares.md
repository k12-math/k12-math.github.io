---
title: "Lesson 3: Factoring — Difference of Squares and Perfect Squares"
source: "https://courseware.cemc.uwaterloo.ca/43/147/assignments/1164"
course: "Quadratic Relations"
---

# Lesson 3: Factoring — Difference of Squares and Perfect Squares

## Let's Start Thinking

### Types of Factoring

In our study of parabolas, we have seen that quadratic equations can be written in three forms, standard, factored, and vertex forms.

The process that changes standard form into factored form is called factoring​.

In a previous lesson, we began learning about factoring.

<!-- -->

1.  Common factoring

    <!-- -->

    -   Remove the greatest common factor from all terms.

2.  Factoring trinomials: $x^2+bx+c$

    <!-- -->

    -   Determine two integers, $p$ and $q$, with sum $b$ and product $c$.

3.  Factoring trinomials: $ax^2+bx+c$, where $a \ne 0,1$

    <!-- -->

    -   Factor by inspection or decomposition.

### Types of Factoring

In this lesson, we will look at two more types of factoring:

<!-- -->

-   Difference of Squares
-   Perfect Squares

!!! abstract "Lesson goals"

    <!-- -->

    -   Factor difference of squares.
    -   Factor perfect squares.
    -   Determine which type of factoring applies to a given expression.
    -   Factor expressions requiring more than one type of factoring.

## Factoring Difference of Squares

### Investigating a Pattern

!!! info ""

    Recall

    Factoring and expanding are opposites.

Let's learn something about factoring by looking at three expanding questions:

#### Expanding Question 1:

First, consider

$(x+5)(x-5)$

If we expand this, we get

$(x+5)(x-5) = x^{2}-5 x+5 x-25$

We collect like terms, and the two middle terms cancel out, leaving us with

$\begin{aligned} (x+5)(x-5) &= x^{2}-5 x+5 x-25 \\ &= x^{2}-25 \end{aligned}$

#### Expanding Question 2:

Next, let's expand

$(3 x-4)(3 x+4)$

We first use the distributive property.

$(3 x-4)(3 x+4) =9 x^{2}+12 x-12 x-16$

Then notice that the two middle terms cancel out again in this example.

$\begin{aligned} (3 x-4)(3 x+4) &= 9x^{2}+12 x-12 x-16 \\ &=9 x^{2}-16 \end{aligned}$

#### Expanding Question 3:

Consider the term $9x^3y^4+2z^2$.

What choice of a second factor ($a+b$) will make the middle terms cancel out again?

$\left(9 x^{3} y^{4}+2 z^{2}\right)(a+b)$

In the other examples, the middle terms cancelled out because the two factors were identical, except one was an addition and the other a subtraction. So let's do the same with this example.

For our second factor, let's use $9x^3y^4 - 2z^2$.

$\left(9 x^{3} y^{4}+2 z^{2}\right)(a+b) =\left(9 x^{3} y^{4}+2 z^{2}\right)\left(9 x^{3} y^{4}-2 z^{2}\right)$

Notice what happens when we expand. The first term in the expansion is $9x^3y^4$ multiplied by itself. The second two terms, $-18 x^{3} y^{4} z^{2}$ and $18 x^{3} y^{4} z^{2}$, cancel out. And the last term is $-4z^4$.

$\begin{aligned}\left(9 x^{3} y^{4}+2 z^{2}\right)(a+b) &=\left(9 x^{3} y^{4}+2 z^{2}\right)\left(9 x^{3} y^{4}-2 z^{2}\right) \\ &=\left(9 x^{3} y^{4}\right)\left(9 x^{3} y^{4}\right)+\left(9 x^{3} y^{4}\right)\left(-2 z^{2}\right)+\left(2 z^{2}\right)\left(9 x^{3} y^{4}\right)+\left(2 z^{2}\right)\left(-2 z^{2}\right) \\ &=81 x^{6} y^{8}-18 x^{3} y^{4} z^{2}+18 x^{3} y^{4} z^{2}-4 z^{4} \\ &=81 x^{6} y^{8}-4 z^{4} \end{aligned}$

As we move through this lesson part, we will see how we can use these ideas to factor a difference of squares.

### Difference of Squares

!!! info ""

    <!-- -->

    -   A difference of squares is a subtraction of two terms, each of which is a perfect square.
    -   A difference of squares can be factored using the rule $a^2-b^2=(a-b)(a+b)$.

#### Verification of the Rule

To verify the rule for factoring a difference of squares, we start with the right side and expand.

$\begin{aligned}(a-b)(a+b)& = a^2+ab-ab-b^2\\ &=a^2-b^2 \end{aligned}$

Thus, we have proven the rule.

### Example 1

!!! info ""

    Factor fully, where possible.

    <!-- -->

    a.  $16x^2-9$
    b.  $x^2+9$

#### Solution — Part A

For $16x^2-9$, notice the following:

<!-- -->

-   The expression is a difference (a subtraction).
-   Each term is a perfect square since $16x^2=(4x)^2$ and $9=(3)^2$.
-   Therefore, $16x^2-9$ is a difference of squares, $a^2-b^2$, with $a=4x$ and $b=3$.
-   Therefore, $16x^2-9 =(4x-3)(4x+3)$.

#### Solution — Part B

For $x^2+9$, notice the following:

<!-- -->

-   The expression is not a difference (it is a sum).

    <!-- -->

    -   We cannot factor it as a difference of squares.

-   The expression is of the form $x^2+bx+c$ with $b=0$ and $c=9$. We can try to factor by determining two integers that add to $0$ and multiply to $9$.

    <!-- -->

    -   No such integers exist. (This will always be the case for a sum of squares).

-   Therefore, $x^2+9$ is not factorable. As it turns out, the corresponding parabola defined by $y=x^2+9$ has no zeros (it does not cross the $x$-axis but lies entirely above the $x$-axis).

### Check Your Understanding 1

#### Question

Factor $49x^2 - 4$ fully.

??? success "Answer"

    $(7x - 2)(7x + 2)$

??? success "Solution"

    The expression is a difference (a subtraction).

    Each term is a perfect square since $49x^{2}=(7x)^2$ and $4=2^2$.

    Therefore, $49x^2 - 4$ is a difference of squares with $a=7x$ and $b=2$.

    So, $49x^2 - 4 =(7x - 2)(7x + 2)$.

### Example 2

!!! info ""

    Factor fully, where possible.

    <!-- -->

    a.  $x^{12}-16$
    b.  $50x^5y^8-2x$

#### Solution — Part A

For $x^{12}-16$, notice the following:

Notice that the second factor, $x^6-4$, is also a difference of squares, this time with $a=x^3$ and $b=2$. Thus, the full solution to this question is:

$\begin{aligned}x^{12}-16 & =(x^6+4)(x^6-4)\\ & =(x^6+4)(x^3+2)(x^3-2) \end{aligned}$

**Note:**

<!-- -->

-   The expression is a difference (a subtraction).
-   Each term is a perfect square since $x^{12}=(x^{6})^2$ and $16=4^2$.
-   Therefore, $x^{12}-16$ is a difference of squares with $a=x^6$ and $b=4$.
-   So, $x^{12}-16 =(x^6+4)(x^6-4)$.

#### Solution — Part B

For $50x^5y^8-2x$, notice the following:

Removing the common factor:

$50x^5y^8-2x =2x(25x^4y^8-1)$

Notice that $25x^4y^8-1$ is a difference of squares with $a=5x^2y^4$ and $b=1$. Therefore,

$\begin{aligned}50x^5y^8-2x& =2x(25x^4y^8-1)\\ & =2x(5x^2y^4-1)(5x^2y^4+1) \end{aligned}$

**Note:**

<!-- -->

-   The expression is a difference (a subtraction).

-   The terms are **not perfect squares.**

    <!-- -->

    -   Thus, difference of squares factoring cannot be used … yet.

-   There is a common factor of $2x$.

### Check Your Understanding 2

#### Question

Factor $5x^{14} - 405x^2$ fully.

**Hint:** Make sure you factor fully. This question involves more than one step.

??? success "Answer"

    $5x^2(x^3-3)(x^3+3)(x^6+9)$

??? success "Solution"

    For $5x^{14} - 405x^2$, notice the following:

    <!-- -->

    -   The expression is a difference (a subtraction).

    -   The terms are **not perfect squares.**

        <!-- -->

        -   Thus, difference of squares factoring cannot be used… yet.

    -   There is a common factor of $5x^2$.

    Removing the common factor:

    $5x^{14} - 405x^2 = 5x^2(x^{12}-81)$

    The second factor, $x^{12}-81$, is a difference (a subtraction).

    Each term is a perfect square since $x^{12}=(x^6)^2$ and $81=9^2$.

    Therefore, $x^{12}-81$ is a difference of squares with $a=x^6$ and $b=9$.

    So, $x^{12} - 81 =(x^{6}-9)(x^{6}+9)$.

    Notice that the first factor, $x^{6}-9$, is also a difference of squares, this time with $a=3$ and $b=3$. Thus, the full solution to this question is:

    $\begin{aligned} 5x^{14} - 405x^2 &= 5x^2(x^{12}-81)\\ &= 5x^2(x^{6}-9)(x^{6}+9) \\ & = 5x^2(x^{3}-3)(x^{3}+3)(x^{6}+9) \end{aligned}$

## Factoring Perfect Squares

### A Return to $ax^2+bx+c$

#### Recall

<!-- -->

-   To factor $x^2+bx+c$, use the fact that $x^2+bx+c=(x+p)(x+q)$ where $p$ and $q$ add to $b$ and multiply to $c$.

    For example,

    $$
    x^2-5x-66 = (x-11)(x+6)
    $$

    !!! info ""

        The two integers with sum $-5$ and product $-66$ are $-11$ and $6$.

-   To factor $ax^2+bx+c$ when $a \ne 1$, use the Method of Decomposition:

    <!-- -->

    1.  If possible, common factor first.
    2.  Think of two integers, $p$ and $q$, that add to $b$ and multiply to $ac$.
    3.  Decompose the middle term using the integers from Step 2.
    4.  Common factor the first two terms and second two terms. Ensure the resulting two brackets contain the same expressions.
    5.  Common factor the common bracket out of the two remaining terms.

    For example,

    $$
    \begin{align*} 10x^2+11x-6& =10x^2+15x-4x-6\\ & =5x(2x+3)-2(2x+3)\\ &=(2x+3)(5x-2) \end{align*}
    $$

    !!! info ""

        The two integers with sum $11$ and product $-60$ are $15$ and $-4$.

### Example 3

!!! info ""

    Apply the Method of Decomposition to factor these expressions.

    <!-- -->

    a.  $25x^2+40x+16$
    b.  $4p^6-12p^3q^2+9q^4$

#### Solution — Part A

$25x^2+40x+16$

We require two integers that

<!-- -->

-   add to $40$, and
-   multiply to $(25)(16)=400$.

The integers are $20$ and $20$.

Apply Decomposition,

$25x^2+40x+16\\ =25x^2+20x+20x+16\\ =5x(5x+4)+4(5x+4)\\ =(5x+4)(5x+4)\\ =(5x+4)^2$

#### Solution — Part B

Recall part b): Apply the Method of Decomposition to factor $4p^6-12p^3q^2+9q^4$.

$4p^6-12p^3q^2+9q^4$

This does not immediately look like $ax^2+bx+c$ for two reasons:

It turns out that, given the right coefficients, Decomposition can be applied to $ax^2+bxy+cy^2$.

In this case, if $x=p^3$ and $y=q^2$, then $4p^6-12p^3q^2+9q^4=4x^2-12xy+9y^2$, which is of the form $ax^2+bxy+cy^2$.

Thus, we proceed with Decomposition.

We require two integers that

<!-- -->

-   add to $-12$, and
-   multiply to $(4)(9)=36$.

The two integers are $-6$ and $-6$.

Applying Decomposition,

$4p^6-12p^3q^2+9q^4\\ =4p^6-6p^3q^2-6p^3q^2+9q^4\\ =2p^3(2p^3-3q^2)-3q^2(2p^3-3q^2)\\ =(2p^3-3q^2)(2p^3-3q^2)\\ =(2p^3-3q^2)^2$

<!-- -->

-   The exponents on $p$ in the given expression are $6$ and $3$, not $2$ and $1$.
-   The given expression has two variables, whereas $ax^2+bx+c$ does not.

Notice that both of these examples are perfect squares.

That is, when the factored form is found, the two factors are the same.

### Perfect Squares

How can we recognize a perfect square before factoring?

We can determine the pattern by expanding a general perfect square given in factored form:

$\begin{aligned}(a+b)^2& =(a+b)(a+b)\\ & =a^2+ab+ab+b^2\\ & =a^2+2ab+b^2 \end{aligned}$

!!! info ""

    **Perfect Square**: $a^2+2ab+b^2=(a+b)^2$

Previously, we showed that

$$
25x^2+40x+16 =(5x+4)^2
$$

We can now see this from the formula using $a=5x$ and $b=4$:

<!-- -->

-   $(a+b)^2$ is $(5x+4)^2$.

-   $a^2+2ab+b^2$ is $(5x)^2+2(5x)(4)+(4)^2$.

    <!-- -->

    -   This simplifies to $25x^2+40x+16$ as expected.

### Example 4

!!! info ""

    Factor $36x^8y^2-60x^4y+25$.

??? success "Solution"

    **Method 1: Recognize as a perfect square**

    $36x^8y^2-60x^4y+25$ is of the form $a^2+2ab+b^2$ with $a=6x^4y$ and $b=-5$ since

    <!-- -->

    -   $a^2=(6x^4y)^2=36x^8y^2$
    -   $2ab=2(6x^4y)(-5)=-60x^4y$
    -   $b^2=(-5)^2=25$

    Also, $a^2+2ab+b^2 = (a+b)^2$.

    Thus, the factored form is $(a+b)^2$, which is $(6x^4y-5)^2$.

    **Method 2: Decomposition**

    We require two integers that

    <!-- -->

    -   add to $-60$, and
    -   multiply to $(36)(25)=900$.

    The integers are $-30$ and $-30$.

    Applying Decomposition,

    $\begin{aligned} 36x^8y^2-60x^4y+25 &=36x^8y^2-30x^4y-30x^4y+25\\ &=6x^4y(6x^4y-5)-5(6x^4y-5)\\ &=(6x^4y-5)(6x^4y-5)\\ &=(6x^4y-5)^2 \end{aligned}$

    Notice that both methods yield the same result, but the method of perfect squares lets us factor more efficiently.

### Check Your Understanding 3

#### Question

Factor $9x^6-12x^3y+4y^2$.

??? success "Answer"

    $(3x^3-2y)^2$

    **Feedback**

    Here are two solutions to this question.

    **Method 1: Recognize as a Perfect Square**

    $9x^6-12x^3y+4y^2$ is of the form $a^2+2ab+b^2$ with $a=3x^3$ and $b= -2y$.

    $\begin{aligned} a^2&=(3x^3)^2 =9x^6\\ 2ab&=2(3x^3)( -2 y)= -12x^3y\\ b^2&=( -2y)^2 = 4y^2 \end{aligned}$

    Also $(a+b)^2=a^2+2ab+b^2$

    Thus, the factored form is $(a+b)^2$, which is $(3x^3-2y)^2$.

    **Method 2: Decomposition**

    We require two integers that

    <!-- -->

    -   add to $-12$,
    -   and multiply to $(9)(4)=36$.

    The integers are $-6$ and $-6$.

    Applying the Method of Decomposition,

    $\begin{aligned} 9x^6-12x^3y+4y^2 &= 9x^6-6x^3y-6x^3y+4y^2\\ &= 3x^3(3x^3-2y)-2y(3x^3-2y)\\ &= (3x^3-2y)(3x^3-2y)\\ &= (3x^3-2y)^2 \end{aligned}$

    Thus, the factored form is $(3x^3-2y)^2$.

### Example 5

!!! info ""

    Determine the zeros, axis of symmetry, and vertex of $y=9x^2+ 42x +49$.

??? success "Solution"

    We proceed using three steps:

    <!-- -->

    1.  Factor using either method (decomposition or recognize as a perfect square).
    2.  Determine the zero(s).
    3.  Use the zero(s) to determine the vertex.

#### Step 1: Factor using either method

**Method 1: Decomposition**

<!-- -->

-   We require two integers that add to $42$ and multiply to $(9)(49)=441$.
-   The integers are $21$ and $21$.

Applying the Method of Decomposition,

$\begin{aligned} y &= 9x^2+ 42x +49\\ &= 9x^2+21x+21x+49\\ &= 3x(3x+7)+7(3x+7)\\ &= (3x+7)(3x+7)\\ &= (3x+7)^2 \end{aligned}$

**Method 2: Recognize as a perfect square**

<!-- -->

-   $9x^2+42x+49$ is of the form $a^2+2ab+b^2$ with $a=3x$ and $b=7$ since

    <!-- -->

    -   $a^2=(3x)^2=9x^2$,
    -   $2ab=2(3x)(7)=42x$, and
    -   $b^2=(7)^2=49$.

-   Also $(a+b)^2=a^2+2ab+b^2$

Thus, the factored form is $(a+b)^2$, which is $(3x+7)^2$.

#### Step 2: Determine the zero(s)

Since $y=(3x+7)^2$ is in factored form, we have the following:

<!-- -->

-   The zeros are the $x$-values that make either factor $0$.
-   In this case, there is only one unique factor (since the factors are equal), so there is only one zero.
-   We determine the zero by setting the factor $3x+7$ equal to $0$ and isolating for $x$.

$\begin{aligned} 3x+7 &= 0\\ 3x &= -7\\ x &= \frac{-7}{3} \end{aligned}$

#### Step 3: Determine the vertex

Finally, we determine the vertex.

<!-- -->

-   Normally, at this stage we average the two zeros to determine the axis of symmetry.

-   In this case, there is only one zero.

    ![The function has a vertex at the point (negative 7 over 3, 0).](../../../assets/cemc/quadratic-relations/099f771d-Example4.svg)

-   Since there is only one zero, the vertex is on the $x$-axis.

Therefore,

<!-- -->

-   the zero is $\dfrac{-7}{3}$,
-   the axis of symmetry is $x=\dfrac{-7}{3}$, and
-   the vertex is $\left(\dfrac{-7}{3},0\right)$.

### Check Your Understanding 4

#### Question

Determine the vertex by first finding the zero(s) and axis of symmetry of $y=4x^2-20x+25$.

??? success "Answer"

    The vertex is $\left(\dfrac{5}{2}, 0\right)$.

    **Feedback**

    We solve this question using the following steps.

    <!-- -->

    1.  Factor the standard form equation using either method.
    2.  Determine the zero(s).
    3.  Use the zero(s) to determine the vertex.

    **Step 1: Factor using either method**

    **Method 1: Recognize as a Perfect Square**

    $4x^2-20x+25$ is of the form $a^2+2ab+b^2$ with $a=2x$ and $b=-5$ since ,

    $\begin{aligned} a^2 &=(2x)^2 =4x^2 \\ 2ab&=2(2x)( -5 )=-20 x \\ b^2&=(-5 )^2= 25 \end{aligned}$

    Also $(a+b)^2=a^2+2ab+b^2$

    Thus, the factored form is $(a+b)^2$, which is $(2x-5)^2$.

    **Method 2: Decomposition**

    $\begin{aligned} y &= 4x^2 -20x +25\\ &= 4x^2 -10x -10x +25\\ &= 2x(x-5) - 5(2x-5)\\ &= (2x - 5)^2 \end{aligned}$

    Thus, the factored form is $(2x-5)^2$.

    **Step 2: Determine the zero(s)**

    Since $(2x-5) ^2$ is in factored form, we have the following:

    <!-- -->

    -   The zeros are the $x$-values that make either factor $0$.
    -   In this case, there is only one unique factor, so there is only one zero.
    -   We determine the zero by setting the factor $2x-5$ equal to $0$ and isolating for $x$.

    $\begin{aligned} 2x - 5 &= 0\\ 2x &= 5 \\ x &= \frac{5}{2} \end{aligned}$

    **Step 3: Determine the vertex**

    Since there is only one zero, the vertex is on the $x$-axis. Therefore, the vertex is $\left( \dfrac{5}{2}, 0 \right)$.

## Putting It All Together

### Choosing Which Factoring Applies

#### Steps to Factor an Expression

<!-- -->

1.  Check if all terms share a common factor.

    <!-- -->

    a.  Is each coefficient divisible by the same number?
    b.  *Or* are there $x$s (or $y$s or $z$s, etc. ) in each term?

2.  Check if the expression is a difference of squares.

    <!-- -->

    a.  Are there exactly two terms and are they being subtracted?
    b.  *And* is each term a perfect square?

3.  Check if the expression is of the form $x^2+bx+c$ or $ax^2+bx+c$.

4.  Check if the expression is a perfect square in expanded form. Recall that perfect squares can also be factored by Decomposition.

### Example 6

!!! info ""

    Factor.

    <!-- -->

    a.  $15x^3y^7+25x^2y^4$
    b.  $81x^8-1$
    c.  $2x^2+4x-70$

#### Solution — Part A

Factor $15x^3y^7+25x^2y^4$

The largest common factor is $5x^2y^4$.

$15x^3y^7+25x^2y^4 =5x^2y^4(3xy^3+5)$

The factor that remains once the common factor is removed is not factorable so this is fully factored.

#### Solution — Part B

Factor $81x^8-1$

There are no common factors.

$81x^8-1$ is a difference of squares since $(9x^4)^2=81x^8$ and $1^2=1$.

$81x^8-1 = (9x^4+1)(9x^4-1)$

Notice that the factor $9x^4-1$ is also a difference of squares since $(3x^2)^2=9x^4$ and $1^2=1$. The complete solution is

$\begin{aligned}81x^8-1 & = (9x^4+1)(9x^4-1) \\ & = (9x^4+1)(3x^2-1)(3x^2+1)\end{aligned}$

None of the three factors are factorable; this is fully factored.

#### Solution — Part C

Factor $2x^2+4x-70$

The largest common factor is $2$.

$2x^2+4x-70 = 2(x^2+2x-35)$

Notice that the factor that remains after removing the common factor is of the form $x^2+bx+c$.

We require two integers

<!-- -->

-   with sum $2$, and
-   product $-35$.

The integers are $7$ and $-5$.

The full solution is

$\begin{aligned}2x^2+4x-70 & = 2(x^2+2x-35)\\ & =2(x+7)(x-5)\end{aligned}$

### Check Your Understanding 5

#### Question

Factor $-32x^2y - 80xy -50y$ fully.

**Hint:** Be sure to factor fully. This question involves more than one step.

??? success "Answer"

    $-2y(4x + 5)^2$

    **Feedback**

    **Step 1: Factor out the greatest common factor.**

    The greatest common factor is $2y$, but since the leading coefficient is negative, we will factor out $-2y$.

    $-32x^2y - 80xy -50y = -2y(16x^2 + 40x + 25)$

    **Step 2: Factor using either method**

    **Method 1: Recognize as a Perfect Square**

    $-32x^2y - 80xy -50y = -2y(16x^2 + 40x + 25)$

    $16x^2+40x+25$ is of the form $a^2+2ab+b^2$ with $a=4x$ and $b=5$ since

    $\begin{aligned} a^2 &=(4x)^2 =16x^2 \\ 2ab&=2( 4 x)( 5 )= 40x \\ b^2&=(5)^2= 25 \end{aligned}$

    Also $(a+b)^2=a^2+2ab+b^2$

    Thus, the factored form is $-2y(a+b)^2$, which is $-2y(4x+5)^2$.

    **Method 2: Decomposition**

    $\begin{aligned} y &= -32x^2y - 80xy -50y \\ &= -2y(16x^2 + 40x + 25) \\ &= -2y(16x^2 + 20x + 20x + 25)\\ &= -2y[4x(4x+5) + 5x(4x + 5)]\\ &= -2y(4x + 5)^2 \end{aligned}$

    Thus, the factored form is $-2y(4x + 5)^2$.

    The full solution is as follows:

    $\begin{aligned} -32x^2y - 80xy -50y &= -2y(16x^2 + 40x + 25) \\ &= -2y(4x + 5)^2 \end{aligned}$

### Check Your Understanding 6

#### Question

Factor $18x^6 - 50$ fully.

**Hint:** Be sure to factor fully. This question involves more than one step.

??? success "Answer"

    $2(3x^5 - 5)(3x^3 + 5)$

    **Feedback**

    The largest common factor in $18x^6 - 50$ is $2$.

    Factoring out $2$, we get

    $18x^6 - 50 = 2(9x^6 - 25)$

    Notice that the factor $9x^6 - 25$ is a difference of squares, since

    $9x^6 - 25 = (3x^3-5)(3x^3+5)$

    The complete solution is

    $\begin{aligned} 18x^6 - 50 &= 2(9x^6 - 25) \\ &=2(3x^5 - 5)(3x^3 + 5) \end{aligned}$

## Factoring More Complicated Expressions

We now look at a couple of techniques for factoring some special situations.

### Example 7

!!! info ""

    Factor $15x^2-10xy+12x-8y$, if possible.

??? success "Solution"

    Previously in this lesson, we listed the order in which we should check our different types of factoring.

    Let's check in that order now.

    <!-- -->

    -   Are there any common factors? ✘

        <!-- -->

        -   There are no common factors. We can see that:

            <!-- -->

            -   No integer divides each of $15$, $-10$, $12$, and $-8$.

                For instance, $15$ is divisible by $3$, $5$, and $15$ only, but $-8$ is not divisible by any of these.

            -   Neither variable appears in all four terms.

                The first and third terms do not have any $y$'s, and the last term has no $x$'s.

    -   Is the expression a difference of squares? ✘

        <!-- -->

        -   This is not a subtraction of two perfect squares.

    -   Is the expression of the form $ax^2+bx+c$? ✘

        <!-- -->

        -   No, for one thing, there are too many terms.

    -   Is the expression a perfect square, $a^2+2ab+b^2$? ✘

        <!-- -->

        -   The expression is not a subtraction of two perfect squares, for one thing, there are too many terms.

    So we try something new, factor by grouping.

    We should note that this method only works for very special cases.

    Let's see how it works by way of this example.

    **Factor by Grouping**

    Let's do the same thing that we do at the end of decomposition. We will common factor the first two terms and the second two terms separately.

    From $15x^2 - 10xy$, we can common factor a $5x$.

    $15 x^{2}-10 x y+12 x-8 y =5 x(3 x-2 y)+12 x-8 y$

    We are left with $3x - 2y$.

    Then from $12x - 8y$, we can common factor a $4$, being left again with $3x - 2y$.

    $\begin{aligned} 15 x^{2}-10 x y+12 x-8 y &=5 x(3 x-2 y)+12 x-8 y \\ &=5 x(3 x-2 y)+4(3 x-2 y) \end{aligned}$

    Notice that the two brackets are identical, just like in decomposition.

    If factor by grouping is going to work, then we must arrive at this stage. If we don't, we try a different grouping, a different type of factoring, or we conclude that the expression is not factorable.

    This time, though, the expression is factorable. As in decomposition, we common factor $3x - 2y$ from the two terms that we have

    $\begin{aligned} 15 x^{2}-10 x y+12 x-8 y &=5 x(3 x-2 y)+12 x-8 y \\ &=5 x(3 x-2 y)+4(3 x-2 y) \\ &=(3 x-2 y)(5 x+4) \end{aligned}$

    From the first term, we're left with $5x$ and from the second term, we are left with $4$.

### Check Your Understanding 7

#### Question

Factor $30x^2y - 18y + 5x^2 -3$

**Hint:** Remember to factor fully. This question involves more than one step.

??? success "Answer"

    $(5x^2 - 3)(6y + 1)$

    **Feedback**

    **Factor by Grouping**

    Start by grouping the terms into two groups, and factoring the common factors from each group.

    In this case, we factor $6y$ from $30x^2y - 18y$ and $1$ from $5x^2-3$:

    $\begin{aligned} 30x^2y - 18y + 5x^2 -3 &= {6y}(5x^2 - 3){+1}(5x^2 - 3)\\ &= (5x^2 - 3){(6y+1)} \end{aligned}$

    Let's try to factor this complicated expression.

### Example 8

!!! info ""

    Factor $(x^2+5x)^2-8(x^2+5x)+12$, if possible.

??? success "Solution"

    Notice that the expression contains $x^2 + 5x$ in two different places. We can simplify what this looks like by substituting a $z$ wherever we see $x^2 + 5x$.

    Let $z=x^2+5x$.

    We've chosen $z$, but any letter other than $x$ would be fine.

    Then our expression becomes

    $\left(x^{2}+5 x\right)^{2}-8\left(x^{2}+5 x\right)+12 =z^{2}-8 z+12$

    We need two integers that

    <!-- -->

    -   Add to $-8$
    -   Multiply to $12$

    Notice that this expression can be factored using the integers $-2$ and $-6$.

    $\begin{aligned} \left(x^{2}+5 x\right)^{2}-8\left(x^{2}+5 x\right)+12 &= z^{2}-8 z+12 \\ &=(z-2)(z-6) \end{aligned}$

    But, $z=x^2+5x$.

    So substituting this back in, we get two trinomials of the form $x^2 + bx + c$.

    $\begin{aligned} \left(x^{2}+5 x\right)^{2}-8\left(x^{2}+5 x\right)+12 &= z^{2}-8 z+12 \\ &=(z-2)(z-6) \\ &=\left(x^{2}+5x-2\right)\left(x^{2}+5 x-6\right) \end{aligned}$

    To factor the first expression, $x^2 + 5x - 2$, we require two integers that

    <!-- -->

    -   add to $5$,
    -   and multiply to $-2$.

    But no such integers exist, so $x^2 + 5x - 2$ cannot be factored further.

    For $x^2 + 5x - 6$, we require a pair of integers with sum $5$ and product $-6$.

    $\begin{aligned} \left(x^{2}+5 x\right)^{2}-8\left(x^{2}+5 x\right)+12 &= z^{2}-8 z+12 \\ &=(z-2)(z-6) \\ &=\left(x^{2}+5x-2\right)\left(x^{2}+5 x-6\right) \\ &=\left(x^{2}+5 x-2\right)(x-1)(x+6) \end{aligned}$

    So our final factorization is $(x^2 + 5x - 2)(x - 1 )(x + 6)$.

### Check Your Understanding 8

#### Question

Factor $(x^2-2x)^2-11(x^2-2x)+24$.

**Hint:** Remember to factor fully. This question involves more than one step.

??? success "Answer"

    $(x-3)(x+1)(x+2)(x-4)$

    **Feedback**

    Noticing that $x^2-2x$ appears twice in the expression, try letting $z=x^2-2x$. Then,

    $\begin{aligned}{(x^2-2x)}^2-11{(x^2-2x)}+24&= {z}^2-11{z}+24\\ &= ({z}-3)({z}-8) \end{aligned}$

    Substitute $z=x^2-2x$ into the factored expression and continue factoring where possible.

    $\begin{aligned}({z}-3)({z}-8) &= ({x^2-2x}-3)({x^2-2x}-8)\\ &= (x-3)(x+1)(x+2)(x-4)\end{aligned}$

    Therefore, the factored form of $(x^2-2x)^2-11(x^2-2x)+24$ is $(x-3)(x+1)(x+2)(x-4)$.

    Note that the factors can appear in any order in the factored form.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A difference of squares is of the form $a^2-b^2$. Its factored form is $(a-b)(a+b)$.

    -   A perfect square trinomial is of the form $a^2+2ab+b^2$. Its factored form is $(a+b)^2$. These can be factored by recognizing the pattern and determining $a$ and $b$ or by using Decomposition.

    -   When deciding which type of factoring applies, check in this order:

        <!-- -->

        1.  Common Factoring
        2.  Difference of Squares Factoring
        3.  Trinomial Factoring of the form $x^2+bx+c$ or $ax^2+bx+c$
        4.  Perfect Squares Factoring

    -   Many factoring questions involve two or more types of factoring. Always remember to check your answer to see if any of the factors are themselves factorable.

### Take It With You

One factor of $x^3-x^2-17x-15$ is $x+1$. There are two other factors. See if you can determine them.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Factoring Difference of Squares.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Factoring Difference of Squares.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Factoring Perfect Square.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Factoring Perfect Square.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Putting It All Together.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Putting It All Together.

## Check Your Understanding 7

### Check Your Understanding 7

#### This review item is taken from* Factoring More Complicated Expressions.

## Check Your Understanding 8

### Check Your Understanding 8

#### This review item is taken from* Factoring More Complicated Expressions.

## Exercises

1.  Factor fully.

    <!-- -->

    a.  $x^2-9$
    b.  $16x^2-25$
    c.  $81-x^2$
    d.  $12x^3-3xy^2$
    e.  $5x^8-405$

2.  <!-- -->

    a.  Using integer coefficients, determine two possible standard form quadratic relations that have zeros $x=\pm \dfrac{7}{3}$.
    b.  Determine all possible standard form quadratic relations that have zeros $x=\pm \dfrac{q}{p}$ for all real numbers $p$ and $q$ with $p \ne 0$.

3.  Factor fully.

    <!-- -->

    a.  $x^2-8x+16$
    b.  $16x^2+24x+9$
    c.  $2x^3+40x^2+200x$
    d.  $3x^3y-24x^2y+48xy$

4.  Determine the missing terms, given that each of the following expressions is a perfect square. Write the factored form of each expression.

    <!-- -->

    a.  $\boxed{\phantom{\square\square}}-12xy+9y^2$
    b.  $49x^6+42x^3y^5 +\boxed{\phantom{\square\square}}$
    c.  $100x^6-300x^3+\boxed{\phantom{\square\square}}$

5.  Complete the table.

    | Relation | Factored Form | Zero(s) | Axis of Symmetry | Vertex |
    | --- | --- | --- | --- | --- |
    | $y=x^2-9$ |   |   |   |   |
    | $y=x^2-12x+36$ |   |   |   |   |
    | $y=9x^2+12x+4$ |   |   |   |   |

6.  Factor fully by grouping.

    <!-- -->

    a.  $10x^2+2xy-15x-3y$
    b.  $3x^2+2xy-9x-6y$
    c.  $15xy+1+3x+5y$

7.  Use substitution to factor fully.

    <!-- -->

    a.  $(x^2+2x)^2-2(x^2+2x)-3$
    b.  $(y^4+y^2)^2-92(y^4+y^2)+180$

8.  The relation $y=(x^2+2x)^2-2(x^2+2x)-3$ is not quadratic, yet it is still possible to determine the zeros. Determine the zeros of $y=(x^2+2x)^2-2(x^2+2x)-3$.

9.  <!-- -->

    a.  Using integer coefficients, determine two possible standard form quadratic relations that have exactly one zero, namely $x=-\dfrac{3}{4}$.
    b.  Determine all possible standard form quadratic relations that have exactly one zero, namely $x=\dfrac{q}{p}$, for all real numbers $p$ and $q$ with $p \ne 0$.

10. One factor of $x^3+3x^2-4$ is $x-1$. Factor $x^3+3x^2-4$ fully.

??? success "Answers"

    1.  <!-- -->

        a.  $(x+3)(x-3)$
        b.  $(4x-5)(4x+5)$
        c.  $(9-x)(9+x)$
        d.  $3x(2x-y)(2x+y)$
        e.  $5(x^2-3)(x^2+3)(x^4+9)$

    2.  <!-- -->

        a.  Answers may vary; a possible pair of relations is $y=9x^2-49$ and $y=18x^2-98$.
        b.  $y = kp^2x^2-kq^2$

    3.  <!-- -->

        a.  $(x-4)^2$
        b.  $(4x+3)^2$
        c.  $2x(x+10)^2$
        d.  $3xy(x-4)^2$

    4.  See additional comments in the solutions for this question.

        <!-- -->

        a.  The missing term is $4x^2$; the factored form is $(2x-3y)^2$.
        b.  The missing term is $9y^{10}$; the factored form is $(7x^3+3y^5)^2$.
        c.  The missing term is $225$; the factored form is $25(2x^3-3)^2$.

    5.  &nbsp;

        | Relation | Factored Form | Zero(s) | Axis of Symmetry | Vertex |
        | --- | --- | --- | --- | --- |
        | $y=x^2-9$ | $y=(x-3)(x+3)$ | $\pm3$ | $x=0$ | $(0,-9)$ |
        | $y=x^2-12x+36$ | $y=(x-6)^2$ | $6$ | $x=6$ | $(6,0)$ |
        | $y=9x^2+12x+4$ | $y=(3x+2)^2$ | $-\dfrac23$ | $x=-\dfrac23$ | $\left(-\dfrac23,0\right)$ |

    6.  <!-- -->

        a.  $\begin{aligned} (5x+y)(2x-3) \end{aligned}$
        b.  $\begin{aligned} (3x+2y)(x-3) \end{aligned}$
        c.  $\begin{aligned} (5y+1)(3x+1) \end{aligned}$

    7.  <!-- -->

        a.  $\begin{aligned} (x-1)(x+3)(x+1)^2 \end{aligned}$
        b.  $(y-1)(y+1)(y-3)(y+3)(y^2+2)(y^2+10)$

    8.  The zeros are $-3$, $-1$, and $1$.

    9.  <!-- -->

        a.  Answers may vary; a possible pair of relations is $y=16x^2+24x+9$ and $y=32x^2+48x+18$.
        b.  $y = kp^2x^2-2kpqx+kq^2$

    10. $\begin{aligned} (x-1)(x+2)^2 \end{aligned}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  If a quadratic relation has zero $x=\dfrac73$, then one of its factors is $3x-7$ since:

            $\begin{aligned} 3x-7 &= 0\\ 3x &= 7\\ x &= \dfrac73 \end{aligned}$

            Likewise, if a quadratic relation has zero $x=-\dfrac73$, then one of its factors is $3x+7$.

            Therefore, one quadratic relation with zeros $x=\pm \dfrac{7}{3}$ is $y=(3x-7)(3x+7)$.

            Expanding and simplifying to change to standard form:

            $\begin{aligned} y &= (3x-7)(3x+7)\\ y &= 9x^2+21x-21x-49\\ y &= 9x^2-49 \end{aligned}$

            A second relation can be found by recognizing that $y=(3x-7)(3x+7)$ and $y=2(3x-7)(3x+7)$ have the same zeros. Writing $y=2(3x-7)(3x+7)$ in standard form:

            $\begin{aligned} y &= 2(3x-7)(3x+7)\\ y &= 2(9x^2-49)\\ y &= 18x^2-98 \end{aligned}$

            Therefore, two quadratic relations with zeros $x=\pm \dfrac{7}{3}$ are $y=9x^2-49$ and $y=18x^2-98$.

        b.  A factored form quadratic relation with zeros $x=\pm \dfrac{q}{p}$ is $y=(px-q)(px+q)$.

            Any multiple of this equation will also have zeros $x=\pm \dfrac{q}{p}$.

            Therefore, all factored form quadratic relations that have zeros $x=\pm \dfrac{q}{p}$ are of the form $y=k(px-q)(px+q)$ for any real number $k$.

            Expanding and simplifying to change to standard form:

            $\begin{aligned} y &= k(px-q)(px+q)\\ y &= k(p^2x^2+pqx-pqx-q^2)\\ y &= k(p^2x^2-q^2)\\ y &= kp^2x^2-kq^2 \end{aligned}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $\boxed{\phantom{\square\square}}-12xy+9y^2$ is a perfect square, it is of the form $a^2+2ab+b^2$.

            Thus,

            $\begin{aligned} b^2&=9y^2\\ b &= \pm 3y \end{aligned}$

            And,

            $\begin{aligned} 2ab&=-12xy\\ 2a(\pm 3y) &= -12xy\\ \pm 6ya &= -12xy\\ a &= \mp2x\\ \end{aligned}$

            The $\mp$ indicates that if $b=+3y$ then $a=-2x$ and if $b=-3y$ then $a=+2x$.

            Thus,

            <!-- -->

            -   since $a^2=(\mp2x)^2=4x^2$, the given expression is $4x^2-12xy+9y^2$, and
            -   its factored form is $(2x-3y)^2$ or $(-2x+3y)^2$

            Normally, we choose to use the version in which the first coefficient is positive, $(2x-3y)^2$.

        b.  Since $49x^6+42x^3y^5 +\boxed{\phantom{\square\square}}$ is a perfect square, it is of the form $a^2+2ab+b^2$.

            Thus,

            $\begin{aligned} a^2&=49x^6\\ a &= \pm 7x^3 \end{aligned}$

            And,

            $\begin{aligned} 2ab&=42x^3y^5\\ 2(\pm7x^3)b &= 42x^3y^5\\ \pm 14x^3b &= 42x^3y^5\\ b &= \pm3y^5\\ \end{aligned}$

            Thus,

            <!-- -->

            -   since $b^2=(\pm3y^5)^2=9y^{10}$, the given expression is $49x^6+42x^3y^5 +9y^{10}$, and
            -   its factored form is $(7x^3+3y^5)^2$.

            Note that $(-7x^3-3y^5)^2$ is also equivalent to $49x^6+42x^3y^5 +9y^{10}$; however, the version with the positive coefficients is preferred, so the factored form is $(7x^3+3y^5)^2$.

        c.  Since $100x^6-300x^3+\boxed{\phantom{\square\square}}$ is a perfect square, it is of the form $a^2+2ab+b^2$.

            Thus,

            $\begin{aligned} a^2&=100x^6\\ a &= \pm 10x^3 \end{aligned}$

            And,

            $\begin{aligned} 2ab&=-300x^3\\ 2(\pm 10x^3)b &= -300x^3\\ \pm 20x^3b &= -300x^3\\ b &= \mp15\\ \end{aligned}$

            The $\mp$ indicates that if $a=+10x^3$, then $b=-15$ and if $a=-10x^3$, then $b=+15$.

            Thus,

            <!-- -->

            -   since $b^2=(\mp15)^2=225$, the given expression is $100x^6-300x^3+225$, and
            -   it can be re-written as $(10x^3-15)^2$ or $(-10x^3+15)^2$.

            Normally, we choose to use the version in which the first coefficient is positive, $(10x^3-15)^2$.

            Note that this expression is not fully factored since there is a common factor. Removing the common factor:

            $\begin{aligned} (10x^3-15)^2 &= [5(2x^3-3)]^2\\ &= (5)^2(2x^3-3)^2\\ &= 25(2x^3-3)^2 \end{aligned}$

            Thus, the factored form is $25(2x^3-3)^2$.

    5.  There is no solution provided for this question.

    6.  Factor fully by grouping.

        <!-- -->

        a.  $\begin{aligned} 10x^2+2xy-15x-3y &= 2x(5x+y)-3(5x+y)\\ &= (5x+y)(2x-3) \end{aligned}$

        b.  $\begin{aligned} 3x^2+2xy-9x-6y &= x(3x+2y)-3(3x+2y)\\ &= (3x+2y)(x-3) \end{aligned}$

        c.  In this case, it helps to rearrange the expression first.

            $\begin{aligned} 15xy+1+3x+5y &= 15xy+3x+5y+1\\ &= 3x(5y+1)+1(5y+1)\\ &= (5y+1)(3x+1) \end{aligned}$

    7.  There is no solution provided for this question.

    8.  We proceed by substituting $z=x^2+2x$ and then factoring:

        $\begin{aligned} y &= (x^2+2x)^2-2(x^2+2x)-3\\ y &= z^2-2z-3\\ y &= (z-3)(z+1)\\ \end{aligned}$

        But, $z=x^2+2x$. Thus,

        $\begin{aligned} y &= (z-3)(z+1)\\ y &= (x^2+2x-3)(x^2+2x+1)\\ y &= (x-1)(x+3)(x+1)^2 \end{aligned}$

        Therefore, the zeros are $-3$, $-1$, and $1$.

    9.  There is no solution provided for this question.

    10. Since one factor of $x^3+3x^2-4$ is $x-1$, there exists real $a$, $b$, and $c$ such that

        $x^3+3x^2-4=(x-1)(ax^2+bx+c)$

        Expanding the right side, we have:

        $\begin{aligned} x^3+3x^2-4 &= (x-1)(ax^2+bx+c)\\ x^3+3x^2-4&=ax^3+bx^2+cx-ax^2-bx-c\\ x^3+3x^2-4&= ax^3+ (b-a)x^2+(c-b)x-c \end{aligned}$

        Thus,

        <!-- -->

        -   equating $x^3$-coefficients gives $a=1$;
        -   equating the constant terms gives $c=4$;
        -   equating the $x^2$-coefficients gives $b-a=3$, so that $b=4$ (since we already determined that $a=1$); and
        -   checking the $x$-coefficients, on the right side we have: $c-b=4-4=0$ as expected.

        Therefore,

        $\begin{aligned} x^3+3x^2-4&=(x-1)(ax^2+bx+c)\\ &= (x-1)(x^2+4x+4)\\ &= (x-1)(x+2)^2 \end{aligned}$
