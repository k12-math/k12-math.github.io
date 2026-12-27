---
title: "Graphs of Polynomial Functions in Factored Form"
source: "https://courseware.cemc.uwaterloo.ca/8/43/assignments/117"
course: "Advanced Functions and Pre-Calculus"
---

# Graphs of Polynomial Functions in Factored Form

## Lesson Part 1

### In This Module

<!-- -->

-   We will continue to concentrate on knowledge that will assist us in sketching the graph of a polynomial function.
-   We will focus on the zeros (or $x$-intercepts) of the function.

### The Zeros of a Polynomial Function

We know from our study of quadratics that the zeros of a polynomial function can easily be identified when the function is in factored form.

For example, to determine the zeros of the given quadratic function

$$
y = 2x^2 + 7x - 15
$$

we need to set $y$ equal to $0$ and factor the quadratic:

$$
0 = (2x - 3)(x + 5)
$$

The product of any two factors equals zero when one of the factors is zero.

Using this knowledge, the solution can be obtained by solving the linear equations created when setting each of the factors to $0$. That is, $2x - 3 = 0$ or $x + 5 = 0$; hence $x = \dfrac{3}{2}$, and $-5$ are the roots.

Once the zeros of the function are identified, a quick sketch of the graph can be made.

![A sketch of 2x^2+7x-15. This is a parabola with zeros at -5 and 3/2.](../../../assets/cemc/advanced-functions-and-pre-calculus/94297c37-graph_1d.png)

The leading coefficient for $y = 2x^2 + 7x - 15$, which is $2$, is positive, so the parabola opens upward with end behaviour $y \rightarrow +\infty \text{ as } x \rightarrow \pm \infty$.

The $y$-intercept of $-15$ (the constant term) is found quickly by setting $x = 0$.

Here, the vertex will need to be determined to obtain a more accurate picture of the parabola.

### Families of Functions

This lesson will focus on drawing a quick sketch of a higher degree polynomial function, given its equation in factored form. We will study the behaviour of a family of polynomial functions with a given set of $x$-intercepts.

A family of functions is a group of functions that share common characteristics (e.g., the $x$-intercepts).

A family of $n^{th}$ degree polynomial functions that share the same $x$-intercepts can be defined by

$$
f(x) = k(x - a_1)(x - a_2)(x - a_3) \cdots (x - a_n)
$$

where $k$ is the leading coefficient, $k \neq 0$, $k \in \mathbb{R}$, and $a_1, a_2, a_3, \ldots, a_n$ are the zeros ($x$-intercepts) of the function.

To express $y = 2x^2 + 7x - 15$ (seen previously) in this form, the leading coefficient, $2$, can be divided out of the first factor, leaving a fractional value as a term in the factor.

$$
y=2\left(x-\frac{3}{2}\right)(x+5)
$$

Normally, we do not try to divide out a value that is not a factor of all the terms in the expression we are factoring, but it can be done. The look of the equation is a little less comforting.

Consider the family of cubic functions defined by

$$
y = k(x - 3)(x - 1)(x + 2)
$$

The zeros are at $x = -2, 1$, and $3$.

By varying the value of the parameter $k$, the shape of the function can be changed. A vertical stretch or compression is applied to the graph. When $k \lt 0$, the function is reflected in the $x$-axis and the end behaviour changes.

The zeros do not change.

![An animation of the family of functions k(x-3)(x-1)(x+2) with k varying.](../../../assets/cemc/advanced-functions-and-pre-calculus/ca6ae240-family2.gif)

### Multiplicity

Consider the general fifth degree (or quintic) polynomial function, $f(x) = k(x - s)(x - t)(x - u)(x - v)(x - w)$, with zeros at $x = s, t, u, v$, and $w$. These zeros can be any real number and may sometimes be equal in value.

For example, the quintic function could have two distinct zeros as shown here.

$$
\begin{align*} f(x) &= k(x - s)(x - s)(x - t)(x - t)(x - t) \\ &= k(x - s)^2(x - t)^3 \end{align*}
$$

The zero $x = s$ has multiplicity $2$ and is called a double zero or zero of order $2$ since the factor $(x-s)$ occurs twice. The zero $x = t$ has multiplicity $3$ and is called a triple zero or zero of order $3$ since the factor $(x-t)$ occurs three times.

The multiplicity (or order) of a zero is the number of times the zero is repeated. If a polynomial function in factored form has a factor $(x - a)$ repeated $n$ times, then the zero, $x = a$, is said to have multiplicity $n$ (or order $n$), for $n \in \mathbb{N}$.

How does the behaviour of the graph of a polynomial function change at its zero as the multiplicity of the zero changes?

Use the investigation provided to investigate the behaviour of a polynomial function at its zeros. In particular, note the behaviour of the graph of the function at the zero when the order (or multiplicity) of the zero changes. Specific instructions are provided in the worksheet.

## Investigation

See the investigation in the side navigation.

## Lesson Part 2

### To Summarize

Can you predict the behaviour of the graph of the polynomial function

$$
y = 2x(x + 1)^2(3-2x)^3
$$

based on the position and order of the zeros and the end behaviour of the function?

We will come back to this function later. But let's first summarise our findings.

The graph of a function passes directly through the $x$-axis at a zero of multiplicity $1$, much like a linear function at its single zero.

#### Example 1

The function

$$
y = 0.2(x + 4)(x + 1)(x - 3)
$$

shows three zeros of order $1$ at $x = -4, -1$, and $3$.

![The graph of y=0.2(x+4)(x+1)(x-3), a cubic polynomial that rises from the lower left to the upper right.](../../../assets/cemc/advanced-functions-and-pre-calculus/96142dd7-allmultiplicity1_b.png)

The curve passes directly through the $x$-axis at each zero of multiplicity $1$.

The graph of a function has a turning point at a zero of multiplicity $2$.

This behaviour is similar to that of the quadratic function, $y = (x - a)^2$, at its zero.

#### Example 2

The function

$$
y = -0.5x(x + 2)(x - 3)^2
$$

shows a zero of order $1$ at $x = -2$ and $x = 0$ and a zero of order $2$ at $x = 3$.

![The graph of y=-0.5x(x +2)(x-3)^2, a quartic polynomial that faces down](../../../assets/cemc/advanced-functions-and-pre-calculus/a1b11bf4-somemultiplicity2_d.png)

The curve passes directly through the $x$-axis at $x = -2$ and $x = 0$ and bounces off the $x$-axis at $x = 3$ causing a turning point at the zero.

The graph of a function has a point of inflection at a zero of order $3$. That is, the graph lingers near the $x$-axis as it passes through, much like the behaviour of $y = (x - a)^3$ at its zero.

#### Example 3

The quintic function

$$
y = 0.1x(x - 2)(x + 3)^3
$$

shows a zero of order $3$ at $x = -3$ and a zero of order $1$ at $x = 0$ and $x = 2$.

![The graph of y=0.1x(x - 2)(x + 3)^3, a quintic polynomial that rises from lower left to upper right](../../../assets/cemc/advanced-functions-and-pre-calculus/15695b0e-somemultiplicity3_d.png)

The graph has a point of inflection at $x = -3$. That is, it appears to flatten out and linger close to the $x$-axis as it passes through the axis.

It then passes directly through the $x$-axis at $x = 0$ and $x = 2$.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Generalizing

This pattern of behaviour is generalized in the following observation.

Let the zero of a polynomial function be of order $n$.

<!-- -->

-   If $n = 1$, the graph will cross directly through the $x$-axis.
-   If $n$ is even and $n \geq 2$, the graph will touch but not cross the $x$-axis. A turning point occurs at the zero.
-   If $n$ is odd and $n \geq 3$, the graph will cross the axis and a point of inflection will occur at the zero.

**Note:** In the last two situations, the greater the value of $n$, the more the curve will flatten or linger along the $x$-axis at the zero.

This observation can be seen by the graph of the following two functions. Observe the pronounced flattening of the graph near the highlighted zeros (which are of multiplicity $4$ and $5$, respectively).

$$
y = 0.5\textcolor{NavyBlue}{x^4}(x - 3)
$$

![Pronounced flattening occurs at the zero x=0 corresponding to the term x to the power 4](../../../assets/cemc/advanced-functions-and-pre-calculus/9c5d081f-somemultiplicity4.png)

$$
y = -0.2(x + 1)\textcolor{NavyBlue}{(x - 2)^5}
$$

![Pronounced flattening occurs at the zero x=2 corresponding to the term (x-2) all to the power 5](../../../assets/cemc/advanced-functions-and-pre-calculus/aac9a314-somemultiplicity5.png)

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 4

Not all polynomial functions can be expressed in factored form. Consider the functions in the following two examples.

The cubic function

$$
y = (3x - 5)(2x^2 + 3x + 2)
$$

has one $x$-intercept at $x = \frac{5}{3}$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/3285c881-cubic1intercept_b.png)

The zeros found from the quadratic factor of the function are non-real since the value of the discriminant is

$$
b^2 - 4ac = 3^2 - 4(2)(2) = -7
$$

which is less than $0$. Therefore, there are no additional x-intercepts on the real number plane.

#### Example 5

The quartic function

$$
y = x^4 + 1
$$

cannot be written in factored form and has no real zeros.

Therefore the graph has no $x$-intercepts.

![The graph of y=x^4+1, a quartic polynomial function that falls from the upper left to the point (0,1) and rises to the upper right](../../../assets/cemc/advanced-functions-and-pre-calculus/ca48b4d4-quarticnointercept_b.png)

This quartic function actually has $4$ non-real (complex) zeros.

## Lesson Part 3

### Sketching a Graph

Using the conclusions we have drawn from this investigation and our previous knowledge of the behaviour of polynomial functions, we can now draw a rough sketch of the graph of a given polynomial function.

To conclude, let's return to the function $y = 2x(x + 1)^2(3-2x)^3$ and discuss its graph.

We will need to identify the degree and zeros of the function and the sign of leading coefficient.

Using this information along with our new understanding of the behaviour of a polynomial function at its zeros, we can predict the behaviour of the graph. Try sketching the graph of this function for yourself.

<!-- -->

-   $y = 2x(x + 1)^2(3-2x)^3$ is a $6^{th}$ degree polynomial function with a negative leading coefficient, therefore $y \rightarrow -\infty$ as $x \rightarrow \pm \infty$.

    <!-- -->

    -   The degree of the polynomial is given by the exponent of the highest degree term. To determine the degree, we note that the highest degree term will have the factors $x \times x^{2} \times x^{3}$, and is therefore an $x^{6}$ term since

        $$
        y=2\textcolor{BrickRed}{x}(\textcolor{BrickRed}{x}+1)^{\textcolor{BrickRed}{2}}(3-2\textcolor{BrickRed}{x})^{\textcolor{BrickRed}{3}}
        $$

    -   The leading coefficient is $-16$. One way to obtain this value is to factor out the $-2$ from the third factor, ensuring that each factor is of the form $(x - a)$:

        $$
        \begin{align*} y &= 2x(x + 1)^2 (-2)^3\left(x - \tfrac{3}{2}\right)^3 \\ &= -16x(x + 1)^2\left(x - \tfrac{3}{2}\right)^3 \end{align*}
        $$

-   There is a zero at $x = 0$ of multiplicity $1$. The graph will cross the $x$-axis at the origin.

-   There is a zero of multiplicity $2$ at $x = -1$. A turning point occurs at $x = -1$.

-   There is a zero of multiplicity $3$ at $x = \tfrac{3}{2}$. A point of inflection occurs at this zero.

-   The $y$-intercept is $0$, found by substituting $x = 0$ into the function.

We will now begin to sketch the curve. Working left to right, we begin in the third quadrant heading towards the first zero at $x=-1$ where the graph will touch the $x$-axis and turn. It must then make another turn in order to cross the $x$-axis at the origin. Again, another turn is necessary to meet the $x$-axis at the third zero, $x=\frac{3}{2}$.

There is a point of inflexion here, so come into the zero as if you were creating a turning point that is concave up. Become horizontal at $x=\frac{3}{2}$, and then change to concave down and cross over the $x$-axis, thus forming a point of inflection. It will take some practise performing these horizontal points of inflection.

![The graph of y=2x(x+1)^2(3x-2)^3, a 6th degree polynomial that faces down.](../../../assets/cemc/advanced-functions-and-pre-calculus/e4778daa-finalgraph_e.png)

Determining the exact position of turning points on the curve other than those that occur at a zero require calculus skills and are not a concern at this time. These sketches are often made with no scale on the $y$-axis since the position of these turning points are unknown.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Exercises

1.  Match each equation to the most appropriate graph.

    <!-- -->

    a.  $f(x) = 2x(x - 1)^2$
    b.  $y = -(x - 1)^2(x + 2)^2$
    c.  $y = -x^3(x + 1)$
    d.  $g(x) = (x + 2)(x - 1)^3$
    e.  $g(x) = -2(x + 1)^2(x - 2)^3$

    I.![Curve passing through x = -2 from above and passing through x = 1 as inflection point from below](../../../assets/cemc/advanced-functions-and-pre-calculus/c2218db7-exercise_m1final.png)

    II.![Curve has turning point tangent to x = 0 from below and passing through x = 1 from below](../../../assets/cemc/advanced-functions-and-pre-calculus/9190dacb-exercise_m2final.png)

    III.![Curve passing through x = -1 from below, passing through x = 0 as inflection point from above](../../../assets/cemc/advanced-functions-and-pre-calculus/2a938086-exercise_m3final.png)

    IV.![Curve has turning point tangent to x = -2 from above and x = 1 from above](../../../assets/cemc/advanced-functions-and-pre-calculus/9c81a849-exercise_m4final.png)

    V.![Curve passing through x = 0 from below and has turning point tangent to x = 1 from above](../../../assets/cemc/advanced-functions-and-pre-calculus/99f62557-exercise_m5final.png)

    VI.![Curve has turning point tangent to x = -2 from below and x = 1 from below](../../../assets/cemc/advanced-functions-and-pre-calculus/52638d71-exercise_m6final.png)

    VII.![Curve has turning point tangent to x = -1 from above and passing through x = 2 as inflection point from above](../../../assets/cemc/advanced-functions-and-pre-calculus/25d100ca-exercise_m7final.png)

2.  Sketch a possible graph of a polynomial function that satisfies the following conditions.

    <!-- -->

    a.  A quadratic function with a negative leading coefficient and a zero at $x = -5$ of multiplicity $2$.
    b.  A 5th degree function with a positive leading coefficient, a zero at the origin of order 2, and a zero at $x = 3$ of order 3.
    c.  A quartic function with a positive leading coefficient and two real zeros, $x = 0$ and $x = 3$ of order 2.
    d.  A cubic function with a negative leading coefficient and only one zero at $x = 4$ and two non-real zeros.
    e.  A quintic function with a positive leading coefficient, a zero at $x = -2$, and a second zero at $x = 1$ of multiplicity 4.

3.  Given $f(x) = -2x(3x - 2)(x + 5)$ and $g(x) = 3x^2(x - 2)^3$:

    <!-- -->

    a.  State the degree of each polynomial function.
    b.  State $x$-intercepts and $y$-intercept of each function.
    c.  Describe the end behaviour of each function.
    d.  Graph each function.

4.  Sketch a possible graph for each of the following functions.

    <!-- -->

    a.  $y = -x(x + 2)(2x - 5)$
    b.  $f(x) = 2(x - 2)^2(x + 3)^2$
    c.  $g(x) = -0.5(x - 3)(x + 1)^3$
    d.  $y = 2x^2(x - 4)^3$
    e.  $f(x) = -x(2x + 3)(x - 2)^2$

5.  <!-- -->

    a.  State the equation of a cubic function that has exactly two $x$-intercepts.
    b.  State the equation of a quartic function that has exactly two $x$-intercepts.
    c.  State the equation of a quintic function that has exactly two $x$-intercepts.

6.  Sketch a possible graph for each function.

    <!-- -->

    a.  $f(x) = -2x^3 + 8x$
    b.  $f(x) = -x^4 - 5x^3 - 6x^2$
    c.  $f(x) = x^4 - 2x^2 + 1$

7.  State the $x$-intercepts of each function and identify at which zeros the value of the function, $f(x)$, changes sign.

    <!-- -->

    a.  $f(x) = x(x - 2)(x + 4)^2$
    b.  $f(x) = -2(x + 3)(x - 4)^2$
    c.  $f(x) = -2(x - 1)^2(x + 4)^2$

8.  Identify the intervals in which the following polynomial functions are positive and the intervals in which they are negative.

    <!-- -->

    a.  $f(x) = (x - 2)(x + 1)(x + 4)$
    b.  $f(x) = -2x(x - 4)(x + 3)^2$
    c.  $f(x) = -x^2(x - 3)^3$

9.  The cubic function $f(x) = \frac{1}{2}(x + 3)(x - 3)^2$ has a turning point at $x = -1$.

    <!-- -->

    a.  Identify the intervals in which the polynomial function is increasing, and those in which it is decreasing.

    b.  Consider the polynomial function $y = \frac{1}{2}(x + 3)(x - 3)^2 + c$ for some constant $c \in \mathbb{R}$. Determine the values of $c$ such that the graph of $y = \frac{1}{2}(x + 3)(x - 3)^2 + c$ has

        <!-- -->

        i.  three zeros.
        ii. two zeros.
        iii. one zero.
        iv. no zeros.

10. A family of quintic functions has a zero at $x = -3$ and turning points tangent to the $x$-axis at $x = 1$ and $4$.

    <!-- -->

    a.  State the general equation of the family.
    b.  State the equations of two members of the family that have end behaviour $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$.

11. Determine a possible equation for the polynomial function $y = f(x)$ shown below. ![Polynomial with negative end behaviour and triple zero at x = 3, zero at x = -3, double zero at x = 4.](../../../assets/cemc/advanced-functions-and-pre-calculus/0b4cc0bd-exercise_q11.png)

??? success "Answers"

    1.  <!-- -->

        a.  V
        b.  VI
        c.  III
        d.  I
        e.  VII

    2.  <!-- -->

        a.  Answers may vary.\
            ![Quadratic with turning point tangent to x-axis at x = -5, touching from above.](../../../assets/cemc/advanced-functions-and-pre-calculus/b4e90039-answer-solution2a.png)
        b.  Answers may vary.\
            ![Positive quintic with turning point tangent to x-axis at x = 0, touching from below; zero parallel to and passing through x-axis at x = 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/4fc0d16d-answer-solution2b.png)
        c.  Answers may vary.\
            ![Negative cubic with single zero at x = 4, two turning points.](../../../assets/cemc/advanced-functions-and-pre-calculus/38e90d52-answer-solution2c.png)
        d.  Answers may vary.\
            ![Negative cubic with single zero at x = 4, two turning points.](../../../assets/cemc/advanced-functions-and-pre-calculus/78122ef3-answer-solution2d.png)
        e.  Answers may vary.\
            ![Positive quintic with turning point tangent to x-axis at x = 1, touching from above, and passing through x-axis at x = -2](../../../assets/cemc/advanced-functions-and-pre-calculus/585c1113-answer-solution2e.png)

    3.  <!-- -->

        a.  $f(x):$ degree $3$\
            $g(x):$ degree $5$
        b.  $f(x):$ $x$-intercepts at $-5, 0, \frac{2}{3}$, $y$-intercept at $0$\
            $g(x):$ $x$-intercepts at $0, 2$, $y$-intercept at $0$
        c.  $f(x):$ $x \rightarrow -\infty, y \rightarrow \infty; x \rightarrow \infty, y \rightarrow -\infty$\
            $g(x):$ $x \rightarrow -\infty, y \rightarrow -\infty; x \rightarrow \infty, y \rightarrow \infty$
        d.  $f(x)$: ![Graph of f(x) = -2x(3x - 2)(x + 5)](../../../assets/cemc/advanced-functions-and-pre-calculus/dc2758ee-answer_3df.png)\
            $g(x)$: ![Graph of g(x) = 3x^2(x - 2)^3](../../../assets/cemc/advanced-functions-and-pre-calculus/c7f87551-answer_3dg.png)

    4.  <!-- -->

        a.  Answers may vary.\
            ![Sketch of y = -x(x + 2)(2x - 5)](../../../assets/cemc/advanced-functions-and-pre-calculus/b8445513-answer-solution4a.png)
        b.  Answers may vary.\
            ![Sketch of y = 2(x - 2)^2(x + 3)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/bf44220b-answer-solution4b.png)
        c.  Answers may vary.\
            ![Sketch of y = 0.5(3 - x)(x + 1)^3](../../../assets/cemc/advanced-functions-and-pre-calculus/f1fbc11a-answer-solution4c.png)
        d.  Answers may vary.\
            ![Sketch of y = 2x^2(x - 4)^3](../../../assets/cemc/advanced-functions-and-pre-calculus/417e8785-answer-solution4d.png)
        e.  Answers may vary.\
            ![Sketch of y = -x(2x + 3)(x - 2)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/63b1beca-answer-solution4e.png)

    5.  <!-- -->

        a.  Answers vary. $y = x(x - 1)^2, y = x^2(x - 1)$
        b.  Answers vary. $y = (x + 1)^2(x - 1)^2, y = x(x - 1)^3$
        c.  Answers vary. $y = -(x - 1)^3(x + 1)^2, y = (x - 1)(x + 1)^4$

    6.  Answers may vary.

        <!-- -->

        a.  ![Sketch of f(x) = -2x^3 + 8x](../../../assets/cemc/advanced-functions-and-pre-calculus/d5fc66d2-answer-solution8a.png)
        b.  ![Sketch of f(x) = -x^4 - 5x^3 - 6x^2](../../../assets/cemc/advanced-functions-and-pre-calculus/1cd942cd-answer-solution8b.png)
        c.  ![Sketch of f(x) = x^4 - 2x^2 + 1](../../../assets/cemc/advanced-functions-and-pre-calculus/68740cf1-answer-solution8c.png)

    7.  <!-- -->

        a.  $x$-intercepts at $-4, 0, 2$; changes sign at $x = 0, 2$
        b.  $x$-intercepts at $-3, 4$; changes sign at $x = -3$
        c.  $x$-intercepts at $-4, 1$; does not change sign; $y \leq 0$ for all $x \in \mathbb{R}$

    8.  <!-- -->

        a.  Positive on $x \in (-4, -1) \cup (2, \infty)$; negative on $x \in (-\infty, -4) \cup (-1, 2)$
        b.  Positive on $x \in (0, 4)$; negative on $x \in (-\infty, -3) \cup (-3, 0) \cup (4, \infty)$
        c.  Positive on $x \in (-\infty, 0) \cup (0, 3)$; negative on $x \in (3, \infty)$

    9.  <!-- -->

        a.  From the graph,\
            ![Graph of y = (1/2)(x + 3)(x - 3)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/63b0f4f2-answer_11.png)\
            Increasing for $x \in (-\infty, -1) \cup (3, \infty)$; decreasing for $x \in (-1, 3)$

        b.  <!-- -->

            i.  $-16 \lt c \lt 0$
            ii. $c = 0$ or $c = -16$
            iii. $c \lt -16$ or $c \gt 0$
            iv. no values for $c$

    10. <!-- -->

        a.  $f(x) = k(x + 3)(x - 1)^2(x - 4)^2$
        b.  Two such functions are (note that $k \lt 0$ ):\
            $f(x) = -(x + 3)(x - 1)^2(x - 4)^2$\
            $g(x) = -2(x + 3)(x - 1)^2(x - 4)^2$

    11. Answers may vary, but are of the form $y = kx^3(x + 3)(x - 4)^2$ for $k \lt 0, k \in \mathbb{R}$.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  A quadratic function with negative leading coefficient will have end behaviour $y \rightarrow -\infty$ as $x \rightarrow \pm \infty$. Since the zero at $x = -5$ has multiplicity $2$, it will be the only zero and a turning point will occur at $x = -5$.\
            ![Quadratic with turning point at (-5, 0), touching from above.](../../../assets/cemc/advanced-functions-and-pre-calculus/b4e90039-answer-solution2a.png)
        b.  A 5th degree function with a positive leading coefficient will have end behaviour $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$. The zero at the origin has order $2$, so a turning point occurs at $x = 0$. The zero at $x = 3$ has order $3$ so a point of inflection occurs at $x = 3$.\
            ![Quintic with turning point at (0, 0), touching from below; inflection point at (3, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/4fc0d16d-answer-solution2b.png)
        c.  A quartic with positive leading coefficient will have end behaviour $y \rightarrow \infty$ as $x \rightarrow \pm \infty$. Since both zeros are of order $2$, a turning point will occur at each.\
            ![Quartic with turning points at (0, 0) and (3, 0), touching from above.](../../../assets/cemc/advanced-functions-and-pre-calculus/38e90d52-answer-solution2c.png)
        d.  A cubic with negative leading coefficient will have end behaviour $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$. Since it only has one real zero, at $x = 4$, with two non-real zeros, the real zero must be multiplicity $1$. Thus the curve will pass directly through the $x$-axis at $x = 4$. Since the function is cubic, the curve may have two turning points, or no turning point, with a shape similar to $y = x^3$.\
            ![Negative cubic with single zero at x = 4, two turning points.](../../../assets/cemc/advanced-functions-and-pre-calculus/78122ef3-answer-solution2d.png)
        e.  A quintic function with positive leading coefficient has end behaviour $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$. The graph passes directly through $x = -2$ since the zero has multiplicity $1$, and has turning point at $x = 1$ since this zero has multiplicity $4$.\
            ![Positive quintic with turning point tangent to x-axis at x = 1, touching from above, and passing through x-axis at x = -2](../../../assets/cemc/advanced-functions-and-pre-calculus/585c1113-answer-solution2e.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The function is a cubic with negative leading coefficient so $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$. There are zeros at $x = -2, 0, \frac{5}{2}$, all of multiplicity $1$. So the graph will pass directly through the $x$-axis at each zero. Thus, a possible graph is:\
            ![Sketch of y = -x(x + 2)(2x - 5)](../../../assets/cemc/advanced-functions-and-pre-calculus/b8445513-answer-solution4a.png)
        b.  The function is a quartic with a positive leading coefficient, so $y \rightarrow \infty$ as $x \rightarrow \pm \infty$. There are zeros of order $2$ at $x = -3, 2$, which produce turning points tangent to the $x$-axis from above. Thus, a possible graph is:\
            ![Sketch of y = 2(x - 2)^2(x + 3)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/bf44220b-answer-solution4b.png)
        c.  The function is a quartic with a negative leading coefficient of $-0.5$ ( since $g(x) = -0.5(x - 3)(x + 1)^3$) so $y \rightarrow -\infty$ as $x \rightarrow \pm \infty$. There is a zero of order $1$ at $x = 3$, so the graph passes through the $x$-axis here. There is a zero of order $3$ at $x = -1$, so the graph will linger close to the $x$-axis as it passes through and a point of inflection occurs at this zero. Thus, a possible graph is:\
            ![Sketch of y = -0.5(3 - x)(x + 1)^3](../../../assets/cemc/advanced-functions-and-pre-calculus/f1fbc11a-answer-solution4c.png)
        d.  The function is a quintic with a positive leading coefficient so $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$. There is a zero at $x = 0$ of multiplicity $2$ so a turning point occurs at $x = 0$. The zero at $x = 4$ has multiplicity $3$ so a point of inflection will occur at $x = 4$. Thus, a possible graph is:\
            ![Sketch of y = 2x^2(x - 4)^3](../../../assets/cemc/advanced-functions-and-pre-calculus/417e8785-answer-solution4d.png)
        e.  The function is a quartic with a negative leading coefficient of $-2$ ( since $f(x) = -2x\left(x + \frac{3}{2} \right)\left( x - 2 \right)^2$ ), so $y \rightarrow -\infty$ as $x \rightarrow \pm \infty$. There are zeros of order $1$ at $x = -\frac{3}{2}, 0$, and a zero of order $2$ at $x = 2$. The graph will pass directly through the $x$-axis at $x = -\frac{3}{2}$ and $x = 0$ and a turning point will occur at $(2, 0)$. Thus, a possible graph is:\
            ![Sketch of y = -2x(x + 3/2)(x-2)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/63b1beca-answer-solution4e.png)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  To find the zeros, express the function in factored form.

            $$
            \begin{align*} f(x) &= -2x(x^2 - 4) \\ &= -2x(x - 2)(x + 2) \end{align*}
            $$

            Thus, when $f(x) = 0, x = -2, 0,$ or $2$. The leading coefficient is negative so the end behaviour of the cubic function can be described by $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$ The graph of this function is\
            ![Sketch of f(x) = -2x^3 + 8x](../../../assets/cemc/advanced-functions-and-pre-calculus/d5fc66d2-answer-solution8a.png)

        b.  To find the zeros, express the function in factored form.

            $$
            \begin{align*} f(x) &= -x^2(x^2 + 5x + 6) \\ &= -x^2(x + 3)(x + 2) \end{align*}
            $$

            Thus when $f(x) = 0, x = -3, -2,$ or $0$. The leading coefficient is negative so the end behaviour of the quartic function can be described by $y \rightarrow -\infty$ as $x \rightarrow \pm \infty$ The graph of this function is\
            ![Sketch of f(x) = -x^4 - 5x^3 - 6x^2](../../../assets/cemc/advanced-functions-and-pre-calculus/1cd942cd-answer-solution8b.png)

        c.  To find the zeros, express the function in factored form.

            $$
            \begin{align*} f(x) &= (x^2 - 1)(x^2 - 1) \\ &= (x - 1)(x + 1)(x + 1)(x - 1) \\ &= (x - 1)^2(x + 1)^2 \end{align*}
            $$

            Thus when $f(x) = 0, x = -1$ or $x=1$. The leading coefficient is positive so the end behaviour of the quartic function can be described by $y \rightarrow \infty$ as $x \rightarrow \pm \infty$ The graph of this function is\
            ![Sketch of f(x) = x^4 - 2x^2 + 1](../../../assets/cemc/advanced-functions-and-pre-calculus/68740cf1-answer-solution8c.png)

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The function is above the $x$-axis ($y$ is positive) for $x \in (-4, -1) \cup (2, \infty)$. The function is below the $x$-axis ($y$ is negative) for $x \in (-\infty, -4) \cup (-1, 2)$.\
            ![Sketch of y = (x - 2)(x + 1)(x + 4)](../../../assets/cemc/advanced-functions-and-pre-calculus/46c23a5e-solution_10a.png)\
            Thus, the function is positive for $x \in (-4, -1) \cup (2, \infty)$ and is negative for $x \in (-\infty, -4) \cup (-1, 2)$.
        b.  The function is above the $x$-axis for $x \in (0, 4)$. The function is below the $x$-axis for $x \in (-\infty, -3) \cup (-3, 0) \cup (4, \infty)$.\
            ![Sketch of y = -2x(x - 4)(x + 3)^2](../../../assets/cemc/advanced-functions-and-pre-calculus/5ab7a08e-solution_10b.png)\
            Thus, the function is positive for $x \in (0, 4)$ and is negative for $x \in (-\infty, -3) \cup (-3, 0) \cup (4, \infty)$.
        c.  The function is above the $x$-axis for $x \in (-\infty, 0) \cup (0, 3)$ and is below the $x$-axis for $x \in (3, \infty)$.\
            ![Sketch of y = -x^2(x - 3)^3](../../../assets/cemc/advanced-functions-and-pre-calculus/c5ca4df6-solution_10c.png)\
            Thus, the function is positive for $x \in (-\infty, 0) \cup (0, 3)$ and is negative for $x \in (3, \infty)$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  $x = 1$ and $x = 4$ are zeros of multiplicity $2$, since turning points occurs at these $x$-intercepts. $x = -3$ must therefore, be a zero of multiplicty $1$ since the function is a 5th degree polynomial function. This quintic function must be of the form $f(x) = k(x + 3)(x - 1)^2(x - 4)^2$.
        b.  The general family is $f(x) = k(x + 3)(x - 1)^2(x - 4)^2$. To produce the desired end behaviour, $k$ must be negative. Choosing $k = -1, -2$ gives two possible members as $f(x) = -(x + 3)(x - 1)(x - 4)^2, g(x) = -2(x + 3)(x - 1)(x - 4)^2$.

    11. There is no solution provided for this question.
