---
title: "Lesson 2: Factoring — Common and Trinomials"
source: "https://courseware.cemc.uwaterloo.ca/43/147/assignments/1163"
course: "Quadratic Relations"
---

# Lesson 2: Factoring — Common and Trinomials

## Let's Start Thinking

### Three Forms of a Quadratic Relation

Previously, we were introduced to the three forms of a quadratic relation: standard form, factored form, and vertex form. We've begun converting one form to another.

![Triangular Diagram of the three forms. Standard Form at the top, Factored Form to the bottom right and Vertex Form to the bottom left.](../../../assets/cemc/quadratic-relations/63783a7f-Diagram-FormsOfAQuadratic-1.svg)

We've moved from factored form to vertex form by first determining the zeros and then calculating the vertex.

![](../../../assets/cemc/quadratic-relations/34302531-Diagram-FormsOfAQuadratic-2.svg)

And we've seen that expanding and simplifying changes factored form and vertex form to standard form.

![](../../../assets/cemc/quadratic-relations/795693b3-Diagram-FormsOfAQuadratic-3.svg)

In this lesson, we'll begin to learn how to change an equation from standard form to factored form, where possible. This algebraic method is known as factoring.

![](../../../assets/cemc/quadratic-relations/2cf720eb-Diagram-FormsOfAQuadratic-4.svg)

Factoring is the process of changing from standard form to factored form.

Recall that factored form allows us to quickly find the zeros.

!!! abstract "Lesson goals"

    <!-- -->

    -   Factor an expression using common factoring.
    -   Factor a trinomial of the form $x^2+bx+c$.
    -   Factor a trinomial of the form $ax^2+bx+c$ with $a \ne 1$ by decomposition or by inspection.

## Common Factoring

### Four Types of Factoring

In this unit, we will look at four types of factoring:

<!-- -->

1.  Common Factoring
2.  Factoring Trinomials of the Form $ax^2+bx+c$
3.  Factoring a Difference of Squares
4.  Factoring a Perfect Square

In this part, we will learn about common factoring.

### Common Factoring

Expanding and factoring are opposites. For example,

<!-- -->

-   $5x^2(2x^3-3)$ expands to $10x^5-15x^2$, and
-   $10x^5-15x^2$ factors to $5x^2(2x^3-3)$.

![](../../../assets/cemc/quadratic-relations/b8b40436-CommonFactoring.svg)

!!! info ""

    Recall

    Expand The algebra word meaning "multiply". Multiply until the expression is a collection of terms without brackets. Factor Write an expression as a product. Change an expression from a collection of two or more terms without brackets into a product with terms in brackets.

The first type of factoring is called **common factoring**. The name reminds us that we need to find what is in common to each term.

**Consider $18x^3-30x^2$.**

What factor is in common to the terms $18x^3$ and $-30x^2$?

<!-- -->

-   $18$ and $-30$ have a *greatest* common factor of $6$. (Note that $2$ and $3$ are also common factors, but we require the greatest common factor).
-   $x^3$ and $x^2$ have a greatest common factor of $x^2$. (Both terms have at least two $x$s multiplying together).

Combining these, the greatest factor in common to both $18x^3$ and $-30x^2$ is $6x^2$.

Since $6x^2$ is a factor of $18x^3-30x^2$, we can find an expression whose product with $6x^2$ is equal to $18x^3-30x^2$.

We need to determine this expression. In other words, we need to determine $\diamondsuit$ and $\triangle$ such that

$$
6x^2 (\diamondsuit + \triangle) = 18x^3-30x^2
$$

<!-- -->

-   There must be two terms inside the brackets since the expanded version has two terms.
-   The first term inside the brackets must be $3x$ since $(6x^2)(3x)=18x^3$.
-   The second term inside the brackets must be $-5$ since $(6x^2)(-5)=-30x^2$.

Thus, the factored form of $18x^3-30x^2$ is $6x^2(3x-5)$.

### Example 1

!!! info ""

    Factor fully.

    <!-- -->

    a.  $16x^2-8x+20$
    b.  $45x^3y^6z^3+15xy^2$

??? success "Solution"

    <!-- -->

    a.  $16x^2-8x+20$

        <!-- -->

        -   The greatest common factor of $16$, $-8$, and $20$ is $4$.
        -   There is not an $x$ in common to all three terms (the last term has no $x$s).

        Thus, the greatest common factor of $16x^2-8x+20$ is $4$.

        Next, we need to find the factor that multiplies with $4$ to give $16x^2-8x+20$.

        <!-- -->

        -   The factor must have three terms since the expanded version has three terms.
        -   Each term in the factor must multiply with $4$ to equal the corresponding term in $16x^2-8x+20$.

        Thus,

        $16x^2-8x+20 = 4(4x^2-2x+5)$

    b.  $45x^3y^6z^3+15xy^2$

        <!-- -->

        -   The greatest common factor of $45$ and $15$ is $15$.
        -   There is an $x$ in common to both terms.
        -   There is a $y^2$ in common to both terms.

        Thus, the greatest common factor of $45x^3y^6z^3+15xy^2$ is $15xy^2$.

        Next, we need to find the factor that multiplies with $15xy^2$ to give $45x^3y^6z^3+15xy^2$.

        <!-- -->

        -   The expression must have two terms since the expanded version has two terms.
        -   Each term in the expression must multiply with $15xy^2$ to equal the corresponding term in $45x^3y^6z^3+15xy^2$.

        Thus,

        $45x^3y^6z^3+15xy^2 = 15xy^2(3x^2y^4z^3+1)$

    !!! info ""

        **Checking Our Work**

        We can check our answer by expanding.

        For example, we can do this for part b) as follows:

        $\begin{aligned}15xy^2(3x^2y^4z^3+1) & = (15xy^2)(3x^2y^4z^3) + (15xy^2) (1) \\ & =45x^3y^6z^3+15xy^2 \end{aligned}$

### Check Your Understanding 1

#### Question

Determine the greatest common factor of $45x^4y^6+81x^3y^7+63x^5y^4$.

??? success "Answer"

    The greatest common factor is $9x^3y^4$.

    **Feedback**

    <!-- -->

    -   The greatest common factor of $45,~81$ and $63$ is $9$.
    -   There is an $x^3$ in common to all three terms (each term has at least three $x$s multiplied).
    -   There is a $y^4$ in common to all three terms (each term has at least four $ys$ multiplied).

    Thus, the greatest common factor is $9x^3y^4$.

### Check Your Understanding 2

#### Question

Factor $15x^7+35x^6+35x^5$ fully.

??? success "Answer"

    The factored form is $5x^5(3x^2+7x+7)$.

    **Feedback**

    <!-- -->

    -   The greatest common factor of $15,~35$ and $35$ is $5$.
    -   The lowest power of $x$ in any term is $5$, so $x^5$ is a common factor.

    Thus, the largest common factor is $5x^5$. Factoring the $5x^5$ out of the expression:

    $15x^7+35x^6+35x^5=5x^5(3x^2+7x+7)$

### Check Your Understanding 3

#### Question

Factor $12x^6y^6-8x^5y^4+28x^3y^5+4x^4y^3$ fully.

??? success "Answer"

    The factored form is $4x^3y^3(3x^3y^3-2x^2y+7y^2+x)$.

    **Feedback**

    <!-- -->

    -   The largest common factor of the coefficients is $4$.
    -   $x^3$ is a factor of all four terms.
    -   $y^3$ is a factor of all four terms.

    Thus, the largest common factor is $4x^3y^3$. Factoring $4x^3y^3$ out of the expression:

    $12x^6y^6-8x^5y^4+28x^3y^5+4x^4y^3$

    $=4x^3y^3(3x^3y^3-2x^2y+7y^2+x)$

### Example 2

!!! info ""

    A golf ball is hit and the motion of the ball is described by $h=-5t^2+30t$ where $h$ is the ball's height above the ground (in metres) and $t$ is the time (in seconds). Determine how long the ball is in the air.

??? success "Solution"

    To determine how long the ball is in the air, we need to know the times at which the ball's height is zero. To find the zeros, it is easier to work in *factored form*.

    To factor $h=-5t^2+30t$, notice the following:

    <!-- -->

    -   The greatest common factor of $-5$ and $30$ is $5$.
    -   There is a $t$ in common to both terms (each term has at least one $t$).
    -   Since the leading coefficient is negative, we choose to factor out a $-5$ not a $5$.

    Factoring the given expression:

    $\begin{aligned} h & =-5t^2+30t\\ &= -5t(t-6) \end{aligned}$

    Notice that since we factored out a *negative* $5$ the sign inside the brackets changed since $(-5t)(-6)=+30t$ as required.

    Using the factored form equation, we observe that:

    <!-- -->

    -   The zeros are $0$ and $6$.
    -   The ball starts on the ground at $t=0$ and is on the ground again at $t=6$.

    Therefore, the ball is in the air for $6$ seconds.

    The graph of this relation confirms our results.

    ![The graph has a max at x equals 3 at about 45 and has roots identified at x equal 0 and x equal 6. The parabola opens downward.](../../../assets/cemc/quadratic-relations/7675c7d9-Ex2-Golf.svg)

    !!! info ""

        **Summary**

        In common factoring,

        <!-- -->

        -   we remove the term that is "in common" to all terms, and
        -   the result is a monomial multiplied by a polynomial.

## Factoring $x^2 +bx+c$

### Four Types of Factoring

As we continue our investigation of types of factoring, let's see where we've been and where we're headed.

!!! info ""

    Recall

    A **trinomial** is a polynomial that has three terms.

Previously, we investigated common factoring. And in this lesson, we will focus on trinomial expressions of the form **$ax^2+bx+c$**.

<!-- -->

1.  Common Factoring
2.  **Factoring Trinomials of the Form $ax^2+bx+c$**
3.  Factoring a Difference of Squares
4.  Factoring a Perfect Square

In this lesson part, we will look at trinomials with $a=1$, trinomials of the form **$ax^2+bx+c$**, where we leave the case where $a$ is not equal to $1$ to the next lesson parts. And in subsequent lessons, we will look at the two other types of factoring.

### Factoring $x^2+bx+c$

!!! info ""

    Recall

    Factoring and expanding are *opposites*.

**Expanding** means multiply to get rid of brackets.

![Equation of 5 times x squared times (2 times x cubed minus 3) = (10 times x to the power of 5 minus 15 times x squared)](../../../assets/cemc/quadratic-relations/6d2e77c5-CommonFactoring-2.svg)

**Factoring** means writing the expression with brackets.

![Equation of 5 times x squared times (2 times x cubed minus 3) = (10 times x to the power of 5 minus 15 times x squared)](../../../assets/cemc/quadratic-relations/c0a0532e-CommonFactoring-3.svg)

Since expanding and simplifying are opposites, let's **expand** $(x+4)(x+5)$ to see what we can learn about factoring.

Let's **expand** the following:

$\begin{aligned}(x+4)(x+5) &=x^{2}+5 x+4 x+20 \\ &=x^{2}+9 x+20 \end{aligned}$

Using the distributive property, the $x$ multiplies both things in the second bracket to give $x^2+5x$, then the $4$ does the same to give $4x+20$, and then we can collect like terms to get $x^2+9x+20$.

In this lesson part,

<!-- -->

-   we will be given the answer to an expanding question, and
-   then we will be asked to determine what the question would have been.

So for instance, we will start with something like $x^2+12x+32$ and we'll be asked to find the factors of it, the two brackets that multiply to give $x^2+12x+32$.

A typical factoring question is:

$x^2+12x+32 = (x~+~?)(x~+~?)$

### Steps to Factor $x^2+bx+c$

Before we start factoring, let's try another expanding question.

Expand and simplify $(x+p)(x+q)$:

$(x+p)(x+q)= x^2+{qx+px}+pq$

Collect like terms. Notice that we have $q$ amount of $x$'s plus another $p$ amount of $x$'s, so in total we'll have $(q+p)$ amount of $x$'s.

$= x^2+{qx+px}+pq$

$= x^2+{(q+p)x}+pq$

Or we could just write that as $(p+q)$ instead.

$= x^2+{(p+q)x}+pq$

We can use this result to factor $x^2+bx+c$:

<!-- -->

1.  Determine integers, $p$ and $q$, that add to $b$ and multiply to $c$. Once we determine $p$ and $q$, we can write out the factored form equation.
2.  The factored form of $x^2+bx+c$ is $(x+p)(x+q)$.

### Example 3

!!! info ""

    Factor $x^2+12x+32$.

??? success "Solution"

    We require a pair of integers that have

    <!-- -->

    -   product $32$, and
    -   sum $12$.

    Note that there are many pairs of integers, infinitely many, in fact, that add to $12$. But only a few pairs that multiply to $32$. So we will list the pairs that multiply to $32$ until we find a pair that also adds to $12$.

    Testing integer pairs with product $32$:

    So we'll start with $1$. So $1$ and $32$, they multiply to $32$. But their sum is $33$, not $12$.

    | Number 1 | Number 2 | Sum | Correct? |
    | --- | --- | --- | --- |
    | $1$ | $32$ | $33$ | ✘ |
    |   |   |   |   |
    |   |   |   |   |

    So we move on to our next pair. Let's test $2$ and $16$. These have a sum of $18$. So this is also not correct. The product is still correct, but the sum is not.

    | Number 1 | Number 2 | Sum | Correct? |
    | --- | --- | --- | --- |
    | $1$ | $32$ | $33$ | ✘ |
    | $2$ | $16$ | $18$ | ✘ |
    |   |   |   |   |

    We skip over $3$, because it's not a factor of $32$. And then we test the pair $4$ and $8$. And this pair does have a sum of $12$. So this is the pair we're looking for.

    | Number 1 | Number 2 | Sum | Correct? |
    | --- | --- | --- | --- |
    | $1$ | $32$ | $33$ | ✘ |
    | $2$ | $16$ | $18$ | ✘ |
    | $4$ | $8$ | $12$ | ✔ |

    So therefore, the factored form is $(x+4)(x+8)$. Or you could flip that around as well. You can write it as $(x+8)(x+4)$.

    $x^2+12x+32 =(x+4)(x+8)$

    If we check our answer, we'll do that by expanding and simplifying.

    We'll verify that our work is correct, and we'll see again why this method works.

#### Check

$\begin{aligned} (x+4)(x+8) &=x^2+8x+4x+32\\ (x+4)(x+8)&= x^2+12x+32 \end{aligned}$

So when we expand, we do indeed get $x^2+12x+32$. And we see where the $32$ and the $12$ come from. $32$ is the product of $8$ and $4$. And the $12$, when we collect the like terms, is the sum of $8$ and $4$.

### Check Your Understanding 4

Before proceeding further, try several different examples of determining a pair of integers with specific properties.

#### Question — Version 1

Find two integers that multiply to $60$ and add to $-16$.

#### Answer — Version 1

The two integers are $-6$, and $-10$.

#### Feedback — Version 1

We are looking for two integers that have a product of $60$ and a sum of $-16$.

Begin by considering all the combinations of two integers that have a product of $60$.

| Integer 1 | Integer 2 |
| --- | --- |
| $1$ | $60$ |
| $2$ | $30$ |
| $3$ | $20$ |
| $4$ | $15$ |
| $5$ | $12$ |
| $6$ | $10$ |

Now, consider the sign of the integers we are looking for. Since $60$, the product of the two integers, is positive, we know the two integers must have the same sign. Because $-16$, the sum of the two integers, is negative, we know both integers must be negative. This means the options for our two integers are as follows:

| Integer 1 | Integer 2 |
| --- | --- |
| $-1$ | $-60$ |
| $-2$ | $-30$ |
| $-3$ | $-20$ |
| $-4$ | $-15$ |
| $-5$ | $-12$ |
| $-6$ | $-10$ |

From these options, select the pair that has a sum of $-16$. This tells us the integers we are looking for are $-6$ and $-10$, since this is the only pair in the table that has a sum of $-16$.

#### Question — Version 2

Find two integers that multiply to $-126$ and add to $-61$.

#### Answer — Version 2

The two integers are $2$, and $-63$.

#### Feedback — Version 2

We are looking for two integers that have a product of $-126$ and a sum of $-61$.

Begin by considering all the combinations of two integers that have a product of $126$.

| Integer 1 | Integer 2 |
| --- | --- |
| $1$ | $126$ |
| $2$ | $63$ |
| $3$ | $42$ |
| $6$ | $21$ |
| $7$ | $18$ |
| $9$ | $14$ |

Now, consider the sign of the integers we are looking for. Since $-126$, the product of the two integers, is negative, we know the two integers must have different signs. Because $-61$, the sum of the two integers, is negative, we know the largest of the two integers must be negative. This means the options for our two integers are as follows:

| Integer 1 | Integer 2 |
| --- | --- |
| $1$ | $-126$ |
| $2$ | $-63$ |
| $3$ | $-42$ |
| $6$ | $-21$ |
| $7$ | $-18$ |
| $9$ | $-14$ |

From these options, select the pair that has a sum of $-16$. This tells us the integers we are looking for are $2$ and $-63$, since this is the only pair in the table that has a sum of $-61$.

### Example 4

!!! info ""

    Factor $x^2-x-20$.

??? success "Solution"

    We require a pair of integers that

    <!-- -->

    -   multiply to $-20$, and
    -   add to $-1$.

    Testing pairs of integers with product $-20$:

    | Number 1 | Number 2 | Sum | Correct? |
    | --- | --- | --- | --- |
    | $1$ | $-20$ | $-19$ | ✘ |
    | $2$ | $-10$ | $-8$ | ✘ |
    | $4$ | $-5$ | $-1$ | ✔ |

    $x^2-x-20 =(x+4)(x-5)$

    !!! info ""

        Hints to Help Determine the Two Numbers

        <!-- -->

        -   Start with the product of the pair of integers.
        -   If the product is negative, one number will be positive and the other will be negative. The sign of the sum of the two numbers indicates the sign of the larger of the two numbers.
        -   If the product is positive, either both numbers are positive or both numbers are negative. The sign of the sum of the two numbers indicates whether the two numbers are positive or negative.

### Check Your Understanding 5

#### Question

Factor $x^2-6x+5$

??? success "Answer"

    Factored form: $(x-5)(x-1)$

    **Feedback**

    If you are having trouble getting the correct answer:

    <!-- -->

    -   Check that you have typed in your answer correctly. The factored form should like $(x \pm \boxed{\phantom{\square}})(x \pm \diamondsuit)$where you will need to choose either $+$ or $-$ for each bracket and fill in a number for and for.
    -   Ensure that your two numbers add to $-6$ and multiply to $5$.
    -   In this example, the two correct numbers are $-5$ and $-1$ so the factored form can be written as $(x-5)(x-1)$ or $(x-1)(x-5)$.

### Example 5

!!! info ""

    Change $y=3x^2+6x-45$ to factored form, then determine the zeros.

??? success "Solution"

    It may seem like this question is misplaced since this lesson part is about factoring $x^2+bx+c$ so the coefficient of $x^2$ is supposed to be $1$. However, this question involves two steps:

    <!-- -->

    1.  First common factor.
    2.  Then factor the resulting trinomial which will be of the form $x^2+bx+c$.

    $y$

    $=3x^2+6x-45$

    Factor out the common factor of $3$

    $=3(x^2+2x-15)$

    Think of two numbers that add to $2$ and multiply to $-15$

    $=3(x+5)(x-3)$

    Thus, the factored form equation is $y=3(x+5)(x-3)$.

    <!-- -->

    -   $y = 3(x+5)(x-3)$ has zeros $-5$ and $3$.
    -   $y = 3(x+5)(x-3)$ describes the same parabola as $y=3x^2+6x-45$.
    -   Therefore, $y=3x^2+6x-45$ has zeros $-5$ and $3$.

### Check Your Understanding 6

#### Question

Change $y=3x^2-12x-288$ to factored form, then determine the zeros.

??? success "Answer"

    Factored Form: $y=3(x+8)(x-12)$

    Zeros: $-8$, $12$

    **Feedback**

    The greatest common factor of $3x^2-12x-288$ is $3$.

    $\begin{aligned} y&=3x^2-12x-288\\ &=3(x^2-4x-96) \end{aligned}$

    The expression inside the brackets is of the form $x^2+bx+c$ so we can try to factor it by determining two numbers that add to $-4$ and multiply to $-96$.

    The two numbers are $8$ and $-12$.

    $\begin{aligned} y &=3\left(x^{2}-4 x-96\right) \\ &=3(x+8)(x-12) \end{aligned}$

    Thus, the factored form equation is $y=3(x+8)(x-12)$.

    <!-- -->

    -   $y=3(x+8)(x-12)$ has zeros $-8$ and $12$.
    -   $y=3(x+8)(x-12)$ describes the same parabola as $y=3x^2-12x-288$.
    -   Therefore, $y=3x^2-12x-288$ has zeros $-8$ and $12$.

### Example 6

!!! info ""

    Factor $x^2+4x+5$.

??? success "Solution"

    We require a pair of integers that have

    <!-- -->

    -   product $5$, and
    -   sum $4$.

    Testing pairs of integers with product $5$:

    | Number 1 | Number 2 | Addition | Correct? |
    | --- | --- | --- | --- |
    | $1$ | $5$ | $6$ | ✘ |
    | $-1$ | $-5$ | $-6$ | ✘ |

    There are no pairs of integers that multiply to $5$ and add to $4$. This expression is not factorable.

    Let's take a look at the corresponding parabola, $y=x^2+4x+5$, to see why this is the case.

    ![The parabola doesn't cross the x-axis and opens upwards.](../../../assets/cemc/quadratic-relations/aa36cd48-Ex6.svg)

    If $y=x^2+4x+5$ was factorable, we would be able to determine the zeros from its factored form, but observing this parabola we can see it does not have any zeros. As a result, it does not have a factored form.

    !!! info ""

        $y=ax^2+bx+c$ cannot be factored using integers when the associated parabola has

        <!-- -->

        -   no zeros, or
        -   irrational zeros.

    In a future lesson part, we will consider the factored form for parabolas that have rational but non-integer zeros.

## Factoring $ax^2 + bx + c$ where $a \ne 0, 1$

### Types of Factoring

We have learned two types of factoring so far. We started by looking at common factoring.

<!-- -->

1.  **Common Factoring**

    <!-- -->

    -   We had to remove a term that is 'in common' to all terms.
    -   The result is always a monomial multiplied by a polynomial: monomial$\times$polynomial.

We also looked at trinomials of the form **$ax^2+bx+c$.**

<!-- -->

1.  **Factoring Trinomials of the Form ‌$ax^2+bx+c$**

    <!-- -->

    a.  $x^2+bx+c$

        <!-- -->

        -   Determine two numbers that add to $b$ and multiply to $c$.
        -   Result: binomial $\times$ binomial

        In this lesson, we will look at two methods of factoring **$ax^2+bx+c$**. We'll factor by inspection and by decomposition. Decomposition is the more commonly used method.

    b.  $ax^2+bx+c$, where $a \ne 0,1$

        <!-- -->

        i.  By Inspection
        ii. By Decomposition

### Factoring $ax^2+bx+c$: Inspection Steps

#### Steps to Factor $ax^2+bx+c$ by Inspection

<!-- -->

2.  Start by removing any common factors. If $a$ is negative, be sure to remove a common factor even if you can only remove a $-1$.

Now if factored form exists, it will be the product of two binomials.

<!-- -->

3.  Create a list of possible binomial pairs by looking at

    <!-- -->

    a.  the first, and
    b.  last terms of the expanded form.

And once we've created our list, we'll start eliminating options.

<!-- -->

4.  Eliminate options that have common factors.
5.  Expand and simplify remaining possible pairs to see if any produce the correct factored form $ax^2+bx+c$.

### Factoring $6x^2-11x+4$: By Inspection

!!! info ""

    Factor $6x^2-11x+4$.

Let's apply these steps to ‌$6x^2-11x+4$.

**Step 1: Remove any common factors**

Since there are no common factors, we move on to step 2a.

**Step 2a: Determine binomial pairs that when expanded produce $6x^2$**

We start by figuring out what must be true about the binomial pairs for them to multiply to $6x^2$.

Notice that if both binomials pairs have first term $x$, then the expanded form will have $x^2$, not $6x^2$.

$(x \pm \diamondsuit)(x \pm \triangle)$

the expanded form\
contains $x^2$ not $6x^2$

Also, since there are no common factors, putting a $6$ in front of these two brackets will not give the correct factorization.

But there are two ways we can expand two factors and get a $6x^2$ term. The two factors either start with $x$ and $6x$, or they start with $2x$ and $3x$.

$\begin{aligned} (x \pm \diamondsuit)(6x \pm \triangle) \\ (2x \pm \diamondsuit)(3x \pm \triangle) \end{aligned}$

the expanded form\
of both of these contains $6x^2$

**Step 2b: Determine binomial pairs that when expanded produce $+4$**

When we expand and simplify a product of two binomials, the constant term, in our case, the $+4$, is the product of the second two terms inside each bracket.

There are four pairs of integers: $1$ and $4$, $2$ and $2$, $-1$ and $-4$, $-2$ and $-2$, with product $+4$.

$\begin{aligned} (\diamondsuit +1 )(\triangle+4)\\ (\diamondsuit+2)(\triangle+2)\\ (\diamondsuit -1 )(\triangle-4)\\ (\diamondsuit-2)(\triangle-2) \end{aligned}$

the expanded form\
of all of these contains $+4$

**Step 3: Eliminate options with common factors**

Next, we combine all of the options from steps 2a and 2b together. So the correct factoring is one of these 12 products.

<!-- -->

-   $(x+4)(6x+1)$
-   $(x+1)(6x+4)$
-   $(x+2)(6x+2)$
-   $(x-4)(6x-1)$
-   $(x-1)(6x-4)$
-   $(x-2)(6x-2)$
-   $(2x+4)(3x+1)$
-   $(2x+1)(3x+4)$
-   $(2x+2)(3x+2)$
-   $(2x-4)(3x-1)$
-   $(2x-1)(3x-4)$
-   $(2x-2)(3x-2)$

So let's narrow these down. Since $6x^2-11x+4$ has no common factors, any of the 12 options in which either bracket has a common factor that can be eliminated.

That leaves only 4 potentially correct factorizations:

<!-- -->

-   $(x+4)(6x+1)$
-   $(x-4)(6x-1)$
-   $(2x+1)(3x+4)$
-   $(2x-1)(3x-4)$

**Step 4: Expand and simplify to check**

Four remaining candidates:

<!-- -->

-   $(x+4)(6x+1)$
-   $(x-4)(6x-1)$
-   $(2x+1)(3x+4)$
-   $(2x-1)(3x-4)$

Let's test the first of our remaining options, $(x+4)(6x+1)$.

Check the first candidate:

$\begin{aligned} (x+4)(6x+1) ~&{= 6x^2+x+24x+4}\\ &{=6x^2+25x+4} \end{aligned}$

Expanding, we get $6x^2+25x+4$. So as expected, the first and last terms are correct.

That's where our potential pairs came from in the first place. Really, we only need to check the middle term. And in this case, it's not correct. We have $25x$, whereas it's supposed to be $-11x$.

Notice: The required middle term is negative, so because we require a negative middle term, only the second or fourth candidates are possible: $(x-4)(6x-1)$ or $(2x-1)(3x-4)$.

Check our remaining candidates:

$\begin{aligned} (x-4)(6x-1) ~&{= 6x^2-x-24x+4}\\ &{=6x^2-25x+4} \end{aligned}$

$\begin{aligned} (2x-1)(3x-4)~&{= 6x^2-8x-3x+4}\\ &{=6x^2-11x+4} \end{aligned}$

After completing the calculations, we see that the correct factorization is $6x^2-11x+4 = (2x-1)(3x-4)$.

### Factoring $ax^2+bx+c$: Method of Decomposition Steps

Let's move on to decomposition, a systematic way to factor $ax^2+bx+c$.

#### Method of Decomposition

<!-- -->

1.  If possible, start by common factoring first. The remainder of these steps are written assuming that there were no common factors.
2.  Think of two integers, $p$ and $q$, that add to $b$. We've seen that before in a previous type of factoring, but the two numbers this time have to also multiply to $ac$.
3.  Decompose or unsimplify the middle term, and we'll be left with four terms, using the integers from step 2.
4.  Common factor the first two terms and the second two terms seperately. Ensure the resulting two brackets are identical, i.e., contain the same expressions.
5.  As a last step, common factor the common bracket out of the two remaining terms.

### Factoring $6x^2-11x+4$: By Decomposition

!!! info ""

    Factor $6x^2-11x+4$.

#### Solution — Decomposition Method

So let's factor $6x^2-11x+4$ again, this time using decomposition.

**Step 1: Common factor**

Since there are no common factors, we move to Step 2.

**Step 2: Think of two integers that add to $b$ and multiply to $ac$**

<!-- -->

-   Add to $-11$
-   Multiply to $24$

The two numbers are $-3$ and $-8$.

Next we do something a little unusual. We decompose or un-simplify the middle term.

**Step 3: Decompose the middle term using the integers from Step 2**

Decompose the middle term using $-3$ and $-8$:

$\begin{aligned} 6x^2-11x+4 &=6x^2-3x-8x+4 \end{aligned}$

Notice that if we were to collect like terms, we would be right back where we started, so we won't do that. But it does show that we have not changed our expression.

**Step 4: Common factor the first and second pairs of terms separately**

From the $6x^2-3x$, we can take out $3x$, and from the second two terms, we can take out $4$. But to ensure that the resulting two brackets contain the same expression, $2x-1$, we common factor a $-4$.

$\begin{aligned} 6x^2-11x+4 &= \; {6x^2-3x} {-8x+4}\\ &{ \; =3x{(2x-1)}-4{(2x-1)}} \end{aligned}$

*Note that the two brackets $(2x-1)$ at this stage are identical.

**Step 5: Common factor the bracket out of the two remaining terms**

$\begin{aligned} 6x^2-11x+4&=6x^2-3x-8x+4\\ &={3x}{(2x-1)} {-4} {(2x-1)} \end{aligned}$

The first term is $3x(2x-1)$ from which we have common factored a $2x-1$, leaving a $3x$.

And from the second term, $-4(2x-1)$, we have common factored the $2x-1$, leaving just a $-4$.

So we complete the question, arriving at,

$6x^2-11x+4={(2x-1)}({3x} {-4})$

But let's take a look at that last step again. How did that last step work?

To understand it, suppose we, instead, had ${3x}{z}{-4}{z}$. And we needed to common factor. And we could notice that the two terms, $3xz$ and $4z$, have a $z$ in common.

${3x}{z}{-4}{z} {={z}{(3x-4)}}$

So we would pull out the $z$ and arrive at ${z}{(3x-4)}$. Essentially, that's exactly what happened in our last decomposition step if we consider $z$ to be equal to $2x-1$.

This is equivalent to the last step with ${z=2x-1}$.

#### Alternate Solution

Let's look at a slight variation of this solution.

While performing decomposition, we decided to write $-11x$ as $-3x-8x$.

$\begin{aligned} 6x^2-11x+4& =6x^2 {-3x-8x}+4\\ & ={3x}{(2x-1)}{-4}{(2x-1)}&&&&\text{common factor }(2x-1)\\ &={(2x-1)}{(3x-4)} \end{aligned}$

How would the solution change if we had written $-8x-3x$ instead?

In the next step, we would common factor the first two terms, $6x^2-8x$ and $-3x+4$. So in the first term we could take out a $2x$, leaving $3x-4$. And then we would common factor the second term, $-3x+4$. In this case, we can take out a $-1$.

$\begin{aligned} 6x^2-11x+4&=6x^2{-8x-3x}+4\\ &\;{={2x}{(3x-4)} {{-1}{(3x-4)}}}&&&&\text{common factor }(3x-4) \\ &\;{={(3x-4)}{(2x-1)}} \end{aligned}$

And as expected, we get the matching brackets again. And then we can common factor the $3x-4$ out of these two terms, arriving at the same result as before.

### Check Your Understanding 7

#### Question

Factor $7x^2-6x-1$

??? success "Answer"

    Factored form: $(7x+1)(x-1)$

    **Feedback**

    Here are the steps to factor this question.

    First note that there are no common factors.

    We require two numbers that add to $-6$ and multiply to $-7$, the product of $7$ and $-1$. The two numbers are $-7$ and $1$.

    The decomposition steps are

    $\begin{aligned} 7 x^{2}-6 x-1 &=7 x^{2}-7 x+x-1 \\ &=7 x(x-1)+1(x-1) \\ &=(7 x+1)(x-1) \end{aligned}$

### Example 7

!!! info ""

    Factor $40x^2-14x-12$.

??? success "Solution"

    Before applying the Method of Decomposition, notice that there is a common factor of $2$:

    $40x^2-14x-12 =2(20x^2-7x-6)$

    Now, we apply the Method of Decomposition to $20x^2-7x-6$.

    We require a pair of integers, with the following properties.

    <!-- -->

    -   Add to $-7$
    -   Multiply to $20\times-6=-120$

    The two integers are $-15$ and $8$.

    Thus,

    $\begin{aligned} 40x^2-14x-12 & =2(20x^2-7x-6)\\ &=2(20x^2-15x+8x-6)\\ &=2\Big[5x(4x-3)+2(4x-3)\Big]\\ &=2(4x-3)(5x+2) \end{aligned}$

### Check Your Understanding 8

#### Question

Factor $48x^2+116x+56$.

??? success "Answer"

    Factored form: $4(3x+2)(4x+7)$

    **Feedback**

    Here are the steps to factor this question.

    First note that there is a common factor of $4$.

    $48x^2+116x+56=4(12x^2+29x+14)$

    To factor the remaining trinomial, we require two numbers that add to $29$ and multiply to $168$, the product of $12$ and $14$. The two numbers are $8$ and $21$.

    The decomposition steps are:

    $\begin{aligned} 48 x^{2}+116 x+56 &=4\left(12 x^{2}+29 x+14\right) \\ &=4\left(12 x^{2}+21 x+8 x+14\right) \\ &=4[3 x(4 x+7)+2(4 x+7)] \\ &=4(3 x+2)(4 x+7) \end{aligned}$

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   Factoring is the process that changes standard form to factored form.

        ![](../../../assets/cemc/quadratic-relations/22ba0469-Diagram-FormsOfAQuadratic.svg)

    <!-- -->

    -   **Common factoring**

        <!-- -->

        -   Remove the largest factor in common to all the terms in the expression. This type of factoring results in a monomial multiplied by a polynomial in brackets.

    <!-- -->

    -   **Factoring a trinomial of the form $x^2+bx+c$**

        <!-- -->

        -   Find two integers, $p$ and $q$, that add to $b$ and multiply to $c$. Factored form, where possible, is then $(x+p)(x+q)$.

    -   **Factoring a trinomial of the form $ax^2+bx+c$ where $a \ne 1$**

        <!-- -->

        -   First always check if there is a common factor and apply common factoring if possible. If $a$ is a common factor, then once it is factored out, the remaining factoring is of the type $x^2+bx+c$.
        -   Factor $ax^2+bx+c$, where possible, by inspection or using the Method of Decomposition.

### Take It With You

We have already been introduced to problems in which two types of factoring can be applied. Here is another type of question that involves more than one factoring step.

Can you see how to factor $(x^2+5x)^2-8(x^2+5x)+12$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Common Factoring.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Common Factoring.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Common Factoring.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Factoring $x^2 + bx +c$.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Factoring $x^2 + bx +c$.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Factoring $x^2 + bx +c$.

## Check Your Understanding 7

### Check Your Understanding 7

#### This review item is taken from* Factoring $ax^2+bx+c$ where $a \ne 0,1$.

## Check Your Understanding 8

### Check Your Understanding 8

#### This review item is taken from* Factoring $ax^2+bx+c$ where $a \ne 0,1$.

## Exercises

1.  Determine the zeros.

    <!-- -->

    a.  $y=3x^2+3x$
    b.  $y=4x^2+4x+1$
    c.  $y=3x^2+\dfrac{1}{2}x-\dfrac{1}{2}$ *(Hint: Common factor $\dfrac12$ out of the right side).*

2.  Factor completely.

    <!-- -->

    a.  $7x^2+42x-49$
    b.  $5x^3y-15x^2y-140xy$
    c.  $6x^2-xy-15y^2$

3.  <!-- -->

    a.  Factor $a^2+2ab+b^2$.

    b.  Use your answer to part a) to factor the following.

        <!-- -->

        i.  $x^2+14x+49$
        ii. $9x^2+12x+4$

4.  The polynomial $x^2+kx+16$ is factorable over the integers. Determine all possible integer values of $k$.

5.  Determine the factored form equation and the vertex of the parabola with $x$-intercepts $-7$ and $9$ and $y$-intercept $63$.

6.  The quadratic relation $y=2x^2+bx-5$ has a zero at $x=-5$.

    <!-- -->

    a.  Determine the value of $b$.
    b.  Write the relation in factored form.

7.  A projectile is fired from a cannon and follows a parabolic (quadratic) path. Its height, $h$ in metres, is given by the equation $h=-4.9t^2+bt$ where $t$ is the time in seconds. The projectile is in the air for exactly $12$ seconds.

    <!-- -->

    a.  Determine the value of $b$.
    b.  Determine the maximum height of the projectile.

8.  The product of two consecutive integers is $132$. Determine the integers.

9.  A card is $3$ cm longer than it is wide. The area of the card is $54$ square cm. Determine the dimensions of the card.

??? success "Answers"

    1.  <!-- -->

        a.  $-1$ and $0$
        b.  $\dfrac{-1}{2}$
        c.  $\dfrac{-1}{2}$ and $\dfrac{1}{3}$

    2.  <!-- -->

        a.  $7(x-1)(x+7)$
        b.  $5xy(x+4)(x-7)$
        c.  $(2x+3y)(3x-5y)$

    3.  <!-- -->

        a.  $(a+b)^2$

        b.  <!-- -->

            i.  $(x+7)^2$
            ii. $(3x+2)^2$

    4.  All possible integer values of $k$ are $\pm 8$, $\pm 10$, or $\pm 17$.

    5.  **Factored Form Equation**: $y=-(x+7)(x-9)$

        **Vertex**: $(1,64)$

    6.  <!-- -->

        a.  $b=9$
        b.  $y=(2x-1)(x+5)$

    7.  <!-- -->

        a.  $b=58.8$
        b.  The maximum height is $176.4$ metres.

    8.  There are two pairs of integers: $11$ and $12$; and $-12$ and $-11$.

    9.  The card is $6$ cm by $9$ cm.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  A common factor of $7$ can be removed:

            $7x^2+42x-49 = 7(x^2+6x-7)$

            We require a pair of integers with sum $6$ and product $-7$; the pair of integers is $-1$ and $7$. Thus, the full solution is:

            $\begin{aligned} 7x^2+42x-49 &= 7(x^2+6x-7)\\ &=7(x-1)(x+7) \end{aligned}$

        b.  A common factor of $5xy$ can be removed:

            $5x^3y-15x^2y-140xy=5xy(x^2-3x-28)$

            We require a pair of integers with sum $-3$ and product $-28$; the pair of integers is $4$ and $-7$. Thus, the full solution is:

            $\begin{aligned} 5x^3y-15x^2y-140xy&=5xy(x^2-3x-28)\\ &=5xy(x+4)(x-7) \end{aligned}$

        c.  We proceed using the method of decomposition. We require a pair of integers with sum $-1$ and product $6\times-15=-90$; the pair of integers is $9$ and $-10$. Thus, the full solution is:

            $\begin{aligned} 6x^2-xy-15y^2 &= 6x^2+9xy-10xy-15y^2\\ &= 3x(2x+3y)-5y(2x+3y)\\ &= (2x+3y)(3x-5y) \end{aligned}$

    3.  There is no solution provided for this question.

    4.  Since $x^2+kx+16$ is factorable over the integers, there exists at least one pair of integers that multiply to $16$ and add to $k$.

        For example, $1$ and $16$ is a pair of integers that multiply to $16$. If $k=1+16=17$, then $x^2+kx+16$ has factored form $(x+1)(x+16)$. Therefore, one possible value of $k$ is $17$. The table shows all pairs of integers that multiply to $16$ and the corresponding value of $k$ that makes $x^2+kx+16$ factorable using that pair of integers.

        | Pair of Integers | Value of $k$ |
        | --- | --- |
        | $1$ and $16$ | $17$ |
        | $-1$ and $-16$ | $-17$ |
        | $2$ and $8$ | $10$ |
        | $-2$ and $-8$ | $-10$ |
        | $4$ and $4$ | $8$ |
        | $-4$ and $-4$ | $-8$ |

        Therefore, the values of $k$ are $\pm 8$, $\pm 10$, or $\pm 17$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since $y=2x^2+bx-5$ has a zero at $x=-5$, solve for $b$ as follows:

            $\begin{aligned} 2(-5)^2+b(-5)-5&= 0\\ 45 -5b &= 0\\ 5b &= 45\\ b &= 9 \end{aligned}$

        b.  We could factor $y=2x^2+9x-5$ using decomposition; however, we already know that $x+5$ is one of the two factors (since $x=-5$ is a zero).

            The other factor will be of the form $ax+b$ where $a$ and $b$ are integers. In other words, there exists integers $a$ and $b$ such that

            $(ax+b)(x+5) = 2x^2+9x-5$

            If the left side is expanded, the first term is $ax^2$. The $x^2$-term on the right side is $2x^2$. Thus, $a=2$.

            Likewise, if the left side is expanded, the constant term is $5b$. The constant term on the right side is $-5$. Thus, $b=-1$.

            This means that if $y=2x^2+9x-5$ is factorable, its factored form is $(2x-1)(x+5)$. When this factored form is expanded, the middle term is $10x-x=9x$ as required. Thus, the factored form is $y=(2x-1)(x+5)$.

    7.  There is no solution provided for this question.

    8.  Let $m$ be the smaller of the two integers.

        Then, $m+1$ is the larger of the two integers since the integers are consecutive.

        Thus,

        $\begin{aligned} m(m+1) &= 132\\ m^2+m &= 132\\ m^2+m-132 &= 0\\ (m-11)(m+12) &= 0\\ m &= 11 \text{ or } -12 \end{aligned}$

        Thus, there are two pairs of consecutive integers with product $132$:

        <!-- -->

        -   $m=11$ corresponds to the pair $11$ and $12$, and
        -   $m=-12$ corresponds to the pair $-12$ and $-11$.

        **Notice:** This question could have been done by guessing and checking, but it is quite possible that the pair of two negative integers would have been missed in that case; solving using an equation is more reliable.

    9.  There is no solution provided for this question.
