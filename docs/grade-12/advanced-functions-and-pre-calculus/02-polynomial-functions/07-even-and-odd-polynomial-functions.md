---
title: "Even and Odd Polynomial Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/43/assignments/120"
course: "Advanced Functions and Pre-Calculus"
---

# Even and Odd Polynomial Functions

## Lesson Part 1

Knowing the symmetry of a function can be very beneficial when graphing the function for the first time.

### In This Module

<!-- -->

-   We will investigate the symmetry of higher degree polynomial functions.
-   We will generalize a rule that will assist us in recognizing even and odd symmetry, when it occurs in a polynomial function.

### Symmetry in Polynomials

Recall, a function can be even, odd, or neither depending on its symmetry.

If a function is symmetric about the $y$-axis, then the function is an even function and $f(-x)=f(x)$.

If a function is symmetric about the origin, that is $f(-x)=-f(x)$, then it is an odd function.

The cubic function, $y=x^3$, an odd degree polynomial function, is an odd function.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/14e46b10-reflectionstep1.png)

That is, the function is symmetric about the origin.

If the graph of the function is reflected in the $x$-axis, followed by a reflection in the $y$-axis, it will map onto itself.

![The graph of the function y equals x cubed reflected of across the x-axis to become the functions y equals negative x to the exponent 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/5af5c6e3-reflectionstep2.png)

![](../../../assets/cemc/advanced-functions-and-pre-calculus/117f50ef-reflectionstep3.png)

![The graph of the function y equals negative x cubed reflected of across the y-axis to become the original function y equals x cubed.](../../../assets/cemc/advanced-functions-and-pre-calculus/68611cf1-reflectionstep4.png)

![](../../../assets/cemc/advanced-functions-and-pre-calculus/14e46b10-reflectionstep1.png)

We can also determine algebraically that this function, $y = x^{3}$, is odd by showing that $f(-x) = -f(x)$.

Algebraically,

$$
f(-x)=(-x)^3=-x^3=-f(x)
$$

Since $f(-x)=-f(x)$, $y=x^3$ is an odd function.

Is this the case for all cubic functions?

Consider the following cubic functions and their graphs. Can you identify any even or odd symmetry in the graphs of these functions?

$$
(1) \ y=2x^3+x^2-x+1
$$

![](../../../assets/cemc/advanced-functions-and-pre-calculus/0f6696ee-cubic-1.png)

$$
(2)\ y=x^3-2x
$$

![](../../../assets/cemc/advanced-functions-and-pre-calculus/7471278f-cubic-2.png)

$$
(3)\ y=x^3-2x-3
$$

![](../../../assets/cemc/advanced-functions-and-pre-calculus/2147fd29-cubic-3.png)

$$
(4)\ y=x^3-2x^2
$$

![](../../../assets/cemc/advanced-functions-and-pre-calculus/9789fc57-cubic-4.png)

$$
(5)\ y=-2x^3-x
$$

![](../../../assets/cemc/advanced-functions-and-pre-calculus/bdf74e41-cubic-5.png)

$$
(6)\ y=-\frac{1}{2}x^3+x
$$

![](../../../assets/cemc/advanced-functions-and-pre-calculus/48e8ef42-cubic-6.png)

None of these functions have even symmetry. That is, no function is symmetric about its $y$-axis. The $3$ odd functions, those symmetrical about the origin, are numbers $2$, $5$, and $6$.

|   |   |   |
| --- | --- | --- |
| $(2)\ y=x^3-2x$ | $(5)\ y=-2x^3-x$ | $(6)\ y=-\frac{1}{2}x^3+x$ |
| ![The graph of y=x^3-2x.](../../../assets/cemc/advanced-functions-and-pre-calculus/7471278f-cubic-2.png) | ![The graph of y=-2x^3-x.](../../../assets/cemc/advanced-functions-and-pre-calculus/bdf74e41-cubic-5.png) | ![The graph of y=-frac{1}{2}x^3+x.](../../../assets/cemc/advanced-functions-and-pre-calculus/48e8ef42-cubic-6.png) |

What do these functions have in common?

They have a term of degree $3$ and a term of degree $1$; that is, an $x^3$ term and an $x$ term.

The other $3$ functions defined by

$$
y=2x^3+x^2-x+1\qquad y=x^3-2x-3\qquad y=x^3-2x^2
$$

are neither even nor odd.

Along with an odd degree term, $x^3$, these functions also have terms of even degree; that is, an $x^2$ term and/or a constant term of degree $0$.

It appears an odd polynomial must have only odd degree terms.

Use the investigation provided to test this hypothesis. Graph a variety of cubic functions and identify any even or odd symmetry that may occur. Create equations of cubic functions with only odd-degree terms. What do you notice? Can you create a cubic function with even symmetry?

## Investigation 1

See Investigation 1 in the table of contents.

## Lesson Part 2

Let us look at this situation algebraically. We will start by defining $f(x)$ to be the general third-degree polynomial function of the form

$$
f(x)=ax^3+bx^2+cx+d, \text{ where } a \neq 0.
$$

We can then determine the expression for $f(-x)$. By comparing this expression to the expression for $f(x)$, we can show that $f(-x) \neq f(x)$ for any value of $a$, $b$, $c$, or $d$, since $a \neq 0$.

$$
\begin{align*} f(-x) &= a(-x)^3 + b(-x)^2 + c(-x) + d \\ &= -ax^3 + bx^2 - cx + d \\ &\neq f(x) \end{align*}
$$

for any values of $a$, $b$, $c$, or $d$ since $a \neq 0$.

Therefore, a cubic function is never an even function.

We now find the expression for $-f(x)$.

$$
-f(x)=-ax^3-bx^2-cx-d
$$

By comparing $-f(x)$ to $f(-x)$, we see $f(-x)=-f(x)$ when $b=0$ and $d=0$, that is when $f(x)=ax^3+cx$.

This supports our earlier findings from the study of the sample graphs. A cubic function is an odd function when the terms of the function are all of an odd degree.

Therefore, cubic functions of the form $f(x)=ax^3+cx$, $a \neq 0$, are odd functions.

Similarly, it should follow that even polynomial functions would have only even degree terms.

If we consider the general $4^{th}$ degree polynomial function,

$$
f(x)=ax^4+bx^3+cx^2+dx+e
$$

then

$$
\begin{align*} f(-x) &= a(-x)^4 + b(-x)^3 + c(-x)^2 + d(-x) + e \\ &= ax^4 - bx^3 + cx^2 - dx + e \end{align*}
$$

Setting the coefficients $b=0$ and $d=0$ will result in $f(-x)=f(x)$, and hence an even function.

Therefore, quartic functions have even symmetry when the terms of the function are all even-degree terms.

$f(x)=ax^4+cx^2+e$, $a \neq 0$, are even functions.

We must still consider the expression for $-f(x)$. In comparing this expression to the expression for $f(-x)$, we can see that $f(-x) \neq -f(x)$ for any values of $a$, $b$, $c$, or $d$, since $a \neq 0$.

$$
\begin{align*} -f(x) &= -ax^4-bx^3-cx^2-dx-e \\ &\neq f(-x) \end{align*}
$$

for any values of $a$, $b$, $c$, or $d$ since $a \neq 0$.

Therefore, a quartic function is never an odd function.

To illustrate the results graphically, we compare the following functions. Can you identify any even or odd symmetry in the graphs of these quartic functions?

$(1)\ y=x^4+x^3-2x^2-3x+1$ ![](../../../assets/cemc/advanced-functions-and-pre-calculus/6a8125cb-quartic-1.png)

$(2)\ y=x^4-2x^2+1$ ![](../../../assets/cemc/advanced-functions-and-pre-calculus/af93060a-quartic-2.png)

$(3)\ y=x^4+2x^3$\
![](../../../assets/cemc/advanced-functions-and-pre-calculus/087436d8-quartic-3.png)

$(4)\ y=x^4-2x^3+x$ ![](../../../assets/cemc/advanced-functions-and-pre-calculus/10d435ff-quartic-4.png)

$(5)\ y=-2x^4+x^2$ ![](../../../assets/cemc/advanced-functions-and-pre-calculus/01d49e2a-quartic-5.png)

$(6)\ y=-2x^4-x^2+4x$ ![](../../../assets/cemc/advanced-functions-and-pre-calculus/3d01fa4c-quartic-6.png)

The graphs of these $4^{th}$ degree polynomial functions support the algebraic findings. There are no odd functions in these examples, none of the graphs here are symmetrical about the origin, and the even functions are the quartic functions that have only even-degree terms, which is the case of graph number $2$ and graph number $5$.

Use the next investigation to confirm our findings on even symmetry with $4^{th}$ degree polynomial functions. Then, use the worksheet to investigate even or odd symmetry in $2^{nd}$, $5^{th}$, and $6^{th}$ degree polynomial functions. Determine under what conditions a polynomial function will have even symmetry and under what conditions the polynomial function will have odd symmetry.

## Investigation 2

See Investigation 2 in the table of contents.

## Lesson Part 3

### In Summary

<!-- -->

-   A polynomial function is an even function and is symmetrical about the y-axis if and only if each of the terms of the function is of an even degree.
-   A polynomial function is an odd function with symmetry about the origin if and only if each of the terms of the function is of an odd degree.
-   The graphs of even degree polynomial functions will never have odd symmetry.
-   The graphs of odd degree polynomial functions will never have even symmetry.

**Note:** The polynomial function $f(x)=0$ is the one exception to the above set of rules. This function is both an even function (symmetrical about the $y$-axis) and an odd function (symmetrical about the origin).

Identifying even or odd symmetry in a function will help us to be more accurate when sketching its graph.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Examples

#### Example 1

Sketch the graph of the function $y=-2x^4+8x^2$.

What do we know about this function?

<!-- -->

-   The function is an even degree polynomial with a negative leading coefficient. Therefore, $y \rightarrow -\infty$ as $x \rightarrow \pm\infty$.
-   Since all of the terms of the function are of an even degree, the function is an even function. Therefore, the function is symmetrical about the $y$-axis.

To find the zeros we will need to factor the polynomial.

<!-- -->

-   The function in factored form is

    $$
    \begin{align*} y &= -2x^2(x^2-4) \\ &=-2x^2(x-2)(x+2) \end{align*}
    $$

    Therefore, the zeros of the function are at $x=\pm 2$ and $x=0$ (multiplicity $2$).

#### Sketch

We now draw the axes and mark the position of the three zeros.

![A graph with zeros marked at the points (-2,0), (0,0), and (2,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/49224bc3-example1_a.png)

With a negative end behaviour, we will begin sketching the graph in the third quadrant, heading up towards the first zero at $x = -2$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/13176465-example1_b.png)

We will cross the $x$-axis and continue on into the second quadrant. We must turn at some point soon and head back toward the second $x$-intercept at $x = 0$. There is a turning point at this zero since the zero is of multiplicity $2$. We must come into the origin prepared to turn and head back out up into the first quadrant.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/27f89196-example1_c.png)

Now keep in mind that this function is symmetrical about the $y$-axis. We must create a mirror image of the section of the curve that we have created so far. In doing this, we will pass through the third zero at $x = 2$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/c11005df-example1_d.png)

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Examples

#### Example 2

<!-- -->

a.  Show that every polynomial function can be expressed as the sum of an even and an odd polynomial function.
b.  Prove that every function can be expressed as the sum of an even and odd function.

??? success "Solution"

    It is pretty straightforward to show that every polynomial function can be expressed as a sum of an even and odd polynomial function. By grouping all terms of even degree and all terms of odd degree, we can create an even and odd function.

    To show this statement is true algebraically, we first define $p(x)$ as a general $n^{th}$ degree polynomial.

    Let $P(x)$ be any polynomial function of the form

    $$
    P(x)=a_nx^n+a_{n-1}x^{n-1}+a_{n-2}x^{n-2}+\cdots+a_3x^3+a_2x^2+a_1x+a_0
    $$

    where the coefficients $a_0,a_1,a_2,a_3,\ldots,a_n$ are real numbers, $n \geq 0$, and $n \in Z$.

    We must then consider the two cases, the case when $n$ is even and the case when $n$ is odd. This is only necessary to show the proper grouping of the even and odd-degree terms.

    If $n$ is even, then

    $$
    \begin{align*} P(x) = &\left(a_nx^n + a_{n-2}x^{n-2} + \cdots + a_2x^2 + a_0 \right) && \text{(even degree terms)} \\ + &\left(a_{n-1}x^{n-1} + a_{n-3}x^{n-3} + \cdots + a_1x\right) && \text{(odd degree terms)} \end{align*}
    $$

    showing $P(x)$ as the sum of an even function and an odd function.

    If $n$ is odd, then

    $$
    \begin{align*} P(x) = &\left(a_nx^n + a_{n-2}x^{n-2} + \cdots + a_3x^3 + a_1x \right) && \text{(odd degree terms)} \\ + &\left(a_{n-1}x^{n-1} + a_{n-3}x^{n-3} + \cdots + a_2x^2 + a_0\right) && \text{(even degree terms)} \end{align*}
    $$

    showing $P(x)$ as the sum of an odd function and an even function.

    **Note:** If $P(x)$ is an even function (or odd function), then $P(x)$ can be expressed as the sum of $P(x)$ and $f(x)=0$. (Recall: $f(x)=0$ is both an even and odd function.)

    In both cases, we are simply separating the terms of the polynomial into even-degree terms and odd-degree terms and grouping them as such to form two functions, one an even function and the other an odd function.

    <!-- -->

    b.  Prove that every function can be expressed as the sum of an even and odd function.

??? success "Solution"

    To prove that every function can be written as the sum of an even and odd function is a more challenging task.

    Let $f(x)$ be any function. Observe that

    $$
    \begin{align*} f(x) &= \dfrac{2f(x)}{2} \\ &= \dfrac{f(x)+f(x)}{2} \end{align*}
    $$

    We will now add $f(-x)$ and subtract $f(-x)$ to the numerator of this expression. This process of adding a term and then subtracting the term to maintain equivalence is a helpful tool used in proofs and is used with quadratics when completing the square.

    $$
    \begin{align*} f(x) &= \dfrac{f(x)+0+f(x)}{2} \\ &= \dfrac{f(x)+(f(-x)-f(-x))+f(x)}{2} \end{align*}
    $$

    Now, we can rearrange the terms and group them to form two functions that we will identify as $g(x)$ and $h(x)$.

    $$
    \begin{align*} f(x) &= \dfrac{(f(x)+f(-x))+(f(x)-f(-x))}{2} \\ &= \dfrac{f(x)+f(-x)}{2}+\dfrac{f(x)-f(-x)}{2} \end{align*}
    $$

    Let $g(x)=\dfrac{f(x)+f(-x)}{2}$ and $h(x)=\dfrac{f(x)-f(-x)}{2}$

    Therefore, $f(x)=g(x)+h(x)$.

    Now, we have the task to prove that one of the functions is even and the other is odd.

    Consider,

    $$
    \begin{align*} g(-x) &= \dfrac{f(-x)+f(-(-x))}{2} \\ &= \dfrac{f(-x)+f(x)}{2} \\ &= g(x) \end{align*}
    $$

    Thus, $g(x)$ is even.

    And if we look at $h(-x)$,

    $$
    \begin{align*} h(-x) &= \dfrac{f(-x) - f(-(-x))}{2} \\ &= \dfrac{f(-x) - f(x)}{2} \\ &= \dfrac{-\left(f(x) - f(-x)\right)}{2} \\ &= -\dfrac{f(x) - f(-x)}{2} \\&= -h(x) \end{align*}
    $$

    Thus, $h(x)$ is odd.

    Therefore, any function, $f(x)$, can be expressed as the sum of an even and odd function.

## Exercises

1.  For each of the following functions, determine whether it is

    <!-- -->

    i.  an even or odd degree polynomial function.
    ii. an even function, odd function, or neither.

    <!-- -->

    a.  ![Cubic, positive leading coefficient, zeros at x=-2, 0, 2](../../../assets/cemc/advanced-functions-and-pre-calculus/16a7b645-exercise1a.png)
    b.  ![Cubic, positive leading coeffiicient, zero at x = -2.5, double zero at x = 0](../../../assets/cemc/advanced-functions-and-pre-calculus/757de649-exercise1b.png)
    c.  ![Cubic, negative leading coefficient, triple zero at x = 0](../../../assets/cemc/advanced-functions-and-pre-calculus/14f8d1a5-exercise1c.png)
    d.  ![Quartic, positive leading coefficient, turning pts (-1, -3), (0, -2), (1, -3)](../../../assets/cemc/advanced-functions-and-pre-calculus/8c819fda-exercise1d.png)
    e.  $f(x) = 3x^2 + 4$
    f.  $f(x) = -2x + 5$
    g.  $f(x) = 2x^2 + 3x$
    h.  $f(x) = -3x^3 + x$
    i.  $f(x) = -x^4 + 6x^2 - 1$
    j.  $f(x) = x^3 + x^2 - x$

2.  Determine algebraically if the function is an even function, odd function, or neither.

    <!-- -->

    a.  $f(x) = 3 - x^2 + 5x^4$
    b.  $f(x) = 3x^5 + x^3 - 1$
    c.  $g(x) = 4x - 3x^3 + x^5$

3.  Are the following statements true or false?

    <!-- -->

    a.  An even polynomial function must be an even degree polynomial function.
    b.  An odd degree polynomial function must be an odd function.
    c.  An even polynomial function must have an even number of $x$-intercepts.
    d.  An odd polynomial function must have an odd number of $x$-intercepts.
    e.  An odd polynomial function must have an odd number of turning points.
    f.  An odd polynomial function must pass through the origin.

4.  <!-- -->

    a.  Sketch the graph of $y = -\frac{1}{2}x(x - 4)^2(x + 4)^2$.
    b.  From your sketch, is it possible to determine if the function is even, odd, or neither? Explain.
    c.  Determine, algebraically, if $y = -2x(x - 4)^2(x + 4)^2$ is even, odd, or neither.

5.  <!-- -->

    a.  Sketch the graph of a polynomial function with the following characteristics:

        <!-- -->

        i.  the function is an even function
        ii. as $x \rightarrow \infty, y \rightarrow -\infty$
        iii. the function has exactly $3$ $x$-intercepts

    b.  Sketch the graph of two polynomial functions of different degree with the following characteristics:

        <!-- -->

        i.  the function is an odd function
        ii. as $x \rightarrow \infty, y \rightarrow \infty$
        iii. the function has exactly $3$ $x$-intercepts

6.  <!-- -->

    a.  Determine an equation, in factored form, for an even polynomial function with a turning point at $(2, 0)$. Show algebraically that the function is even.
    b.  Determine an equation, in factored form, for an odd polynomial function with one of its zeros at $x = 2$. Show algebraically that the function is odd.

7.  <!-- -->

    a.  If $y = f(x)$ is an odd polynomial function, which of the following are odd polynomial functions?

        <!-- -->

        i.  $y = f(x + 2)$
        ii. $y = -f(x)$
        iii. $y = f(2x)$
        iv. $y = 2f(x)$
        v.  $y = f(x) + 2$
        vi. $y = f(-x)$

    b.  If $y = f(x)$ is an even polynomial function, which of the functions in part a) would be even polynomial functions?

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  Odd degree
            ii. Odd

        b.  <!-- -->

            i.  Odd degree
            ii. Neither

        c.  <!-- -->

            i.  Odd degree
            ii. Odd

        d.  <!-- -->

            i.  Even degree
            ii. Even

        e.  <!-- -->

            i.  Even degree
            ii. Even

        f.  <!-- -->

            i.  Odd degree
            ii. Neither

        g.  <!-- -->

            i.  Even degree
            ii. Neither

        h.  <!-- -->

            i.  Odd degree
            ii. Odd

        i.  <!-- -->

            i.  Even degree
            ii. Even

        j.  <!-- -->

            i.  Odd degree
            ii. Neither

    2.  <!-- -->

        a.  Even
        b.  Neither
        c.  Odd

    3.  <!-- -->

        a.  True
        b.  False
        c.  False
        d.  True
        e.  False
        f.  True

    4.  <!-- -->

        a.  Answers may vary.\
            ![Sketch of y = -2x(x-4)^2(x+4)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/d24f31da-answer-solution4a.png)
        b.  See solutions.
        c.  Odd

    5.  Answers may vary.

        <!-- -->

        a.  ![Graph of y = -x^4 + 4x^2](../../../assets/cemc/advanced-functions-and-pre-calculus/ad89a315-answer5a.png)
        b.  ![Graph of y = x^3 - 4x](../../../assets/cemc/advanced-functions-and-pre-calculus/4d1fff21-answer5b1.png) and ![Graph of y = x(x-2)^2(x+2)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/f2536953-answer5b2.png)

    6.  <!-- -->

        a.  Answers may vary. One such equation is $y = (x - 2)^2(x + 2)^2$; note that $f(-x) = (-x - 2)^2(-x + 2)^2 = (x + 2)^2(x - 2)^2 = f(x)$.
        b.  Answers may vary. One such equation is $y = x(x - 2)(x + 2)$.

    7.  <!-- -->

        a.  <!-- -->

            i.  Not odd
            ii. Odd
            iii. Odd
            iv. Odd
            v.  Not odd
            vi. Odd

        b.  <!-- -->

            i.  Not even
            ii. Even
            iii. Even
            iv. Even
            v.  Even
            vi. Even

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} f(-x) &= 3 - (-x)^2 + 5(-x)^4 \\ &= 3 - x^2 + 5x^4 \\ &= f(x) \end{align*}
            $$

            Therefore, the function is even.

        b.  $f(-x) = 3(-x)^5 + (-x)^3 - 1 = -(3x^5 + x^3 + 1) \neq -f(x)$ or $f(x)$; Therefore, the function is neither.

        c.  &nbsp;

            $$
            \begin{align*} g(-x) &= 4(-x) - 3(-x)^3 + (-x)^5 \\ &= -4x + 3x^3 - x^5 \\ &= -(4x - 3x^3 + x^5) \\ &= -g(x) \end{align*}
            $$

            Therefore, the function is odd.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  From the equation, we see that the function is a quintic with a zero of order $1$ at $x = 0$, and zeros of order $2$ at $x = \pm 4$. Since the leading coefficient is $-2$, $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$. Thus, a possible sketch is\
            ![Quintic, zero at x=0, zeros of order 2 at x=-2,2, leading coefficient -2](../../../assets/cemc/advanced-functions-and-pre-calculus/d24f31da-answer-solution4a.png)

        b.  The sketch does not provide enough detail to verify symmetry. In particular, the exact location of the turning points are required.

        c.  &nbsp;

            $$
            \begin{align*} f(-x) &= -2(-x)(-x - 4)^2(-x + 4)^2 \\ &= 2x(-(x + 4))^2(-(x - 4))^2 \\ &= 2x(x + 4)^2(x - 4)^2 \\ &= -f(x) \end{align*}
            $$

            Therefore, $f(x)$ has odd symmetry.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  There are many possible solutions. Since the function is even with a zero at $x = 2$ of order $2$, it must also have a zero at $x = -2$ of the same order. One such function that satisfies this is $f(x) = (x - 2)^2(x + 2)^2$. Then

            $$
            \begin{align*} f(-x) &= (-x - 2)^2(-x + 2)^2 \\ &= (-(x + 2))^2(-(x - 2))^2 \\ &= (x + 2)^2(x - 2)^2 \\ &= f(x) \end{align*}
            $$

            Therefore, $f(x) = (x - 2)^2(x + 2)^2$ is a possible equation for an even polynomial function with a turning point at $(2, 0)$.

        b.  There are many possible solutions. Since the function is odd with a zero at $x = 2$, it must also have a zero at $x = -2$. Furthermore, any odd function must have a zero at $x = 0$ (passes through the origin). One such function that satisfies these conditions is $f(x) = x(x - 2)(x + 2)$. Then,

            $$
            \begin{align*} f(-x) &= (-x)(-x - 2)(-x + 2) \\ &= -(x)(-(x + 2))(-(x - 2)) \\ &= -x(x + 2)(x - 2) \\ &= -f(x) \end{align*}
            $$

            Therefore, $f(x) = x(x - 2)(x + 2)$ is a possible equation for an odd polynomial function with a zero at $x = 2$.

    7.  There is no solution provided for this question.
