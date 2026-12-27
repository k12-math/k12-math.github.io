---
title: "Characteristics of Polynomial Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/43/assignments/116"
course: "Advanced Functions and Pre-Calculus"
---

# Characteristics of Polynomial Functions

## Lesson Part 1

### In This Module

<!-- -->

-   We will review and explore the behaviour of the graphs of various polynomial functions ranging from degree $0$ to degree $6$.
-   The focus will be on determining the possible number of turning points, the possible number of $x$-intercepts, the end behaviour of the function's graph, and how the end behaviour is influenced by the leading coefficient of the function (the coefficient of the highest degree term).

### Constant Functions

Let's first discuss some polynomial functions that are familiar to us.

Polynomial functions of degree $0$ are constant functions of the form $y = a, a \in \mathbb{R}$.

![The graph of 3 horizontal functions, y equals 5, y equals 0, and y equals negative 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/273e14f5-degree0.png)

Their graphs are horizontal lines with a $y$-intercept at $(0,a)$.

The end behaviours of these graphs can be summarized with the statement, as $x$ approaches positive or negative infinity, $y$ will equal $a$. We denote this “as $x \rightarrow \pm \infty, y = a$.”

Constant functions have no turning points and no zeros, except for the case of $y=0$, which is the equation of the $x$-axis and therefore has an infinite number of zeros.

### Linear Functions

Polynomial functions of degree $1$ are linear functions of the form $y=ax+b, a \neq 0$.

We know that $a$ provides the slope of the line and $b$ is the $y$-intercept.

We also know that lines do not have turning points.

![The line y equals 2 times x minus 3 has x-intercept, x equals 0 and the line y equals negative 3 times x has x-intercept at x equals 1.5.](../../../assets/cemc/advanced-functions-and-pre-calculus/518f2477-degree1.png)

If we consider the graphs of the lines $y=2x-3$ and $y=-3x$, we see that a line will have one $x$-intercept if the line is not horizontal (as seen previously).

The end behaviours of a linear function are dependent on the slope of the line, which is given by the leading coefficient.

When the slope is positive, the end behaviour can be described in the following way:

<!-- -->

-   $y$ approaches a large negative value as $x$ approaches a large negative value.
-   $y$ will approach a large positive value as $x$ approaches a large positive value.

This is more easily said using the notation of infinity ($\infty$).

When $a \gt 0$,\
$y \rightarrow -\infty$ as $x \rightarrow -\infty$

![As x becomes more negative, a line with positive slope approaches negative infinity (in the third quadrant).](../../../assets/cemc/advanced-functions-and-pre-calculus/e6083e17-linear1_1.png)

When $a \gt 0$,\
$y \rightarrow \infty$ as $x \rightarrow \infty$.

![As x becomes more positive, a line with positive slope approaches positive infinity (in the first quadrant).](../../../assets/cemc/advanced-functions-and-pre-calculus/6217ca33-linear1_2.png)

Now, when the slope is negative, we have the opposite behaviour.

When $a \lt 0$,\
$y \rightarrow \infty$ as $x \rightarrow -\infty$.

![As x becomes more negative, a line with negative slope approaches positive infinity (in the second quadrant).](../../../assets/cemc/advanced-functions-and-pre-calculus/2e8f969b-linear2_1.png)

When $a \lt 0$,\
$y \rightarrow -\infty$ as $x \rightarrow \infty$

![As x becomes more positive, a line with negative slope approaches negative infinity (in the fourth quadrant).](../../../assets/cemc/advanced-functions-and-pre-calculus/56077111-linear2_2.png)

In each case, the graph of the line is said to have opposite end behaviours, with $y \rightarrow + \infty$ in one direction, and $y \rightarrow -\infty$ in another.

### Quadratic Functions

The quadratic function, $y=ax^2+bx+c$, is a polynomial function of degree $2$.

The graph of a quadratic function (a parabola) has one turning point, which is an absolute maximum or minimum point on the curve.

![The graph of 3 quadratic functions. y equals x squared plus 1 has no x-intercepts, y equals x squared has one x-intercept, and y equals x squared minus 1 has two x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/99e10283-quadratic.png)

We can see from the graphs of the quadratic functions shown that a parabola may have no $x$-intercept, $1$ $x$-intercept, or $2$ $x$-intercepts depending on the position of the vertex and the direction in which the parabola opens.

If the leading coefficient is positive ($a \gt 0$), then the parabola will open upward.

When $a \gt 0$, $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$.

![A quadratic with a positive leading coefficient is concave up.](../../../assets/cemc/advanced-functions-and-pre-calculus/077829b2-concaveup.png)

If the leading coefficient is negative ($a \lt 0$), then the parabola will open downward.

When $a \lt 0$, $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$.

![A quadratic with a negative leading coefficient is concave down.](../../../assets/cemc/advanced-functions-and-pre-calculus/66268a1d-concavedown.png)

The range of a quadratic function is dependent on the maximum or minimum value of the function and the direction of opening.

### Maple Investigation

We will now investigate the graphs of higher degree polynomial functions.

We will focus on key features including: the number of turning points, the number of $x$-intercepts, and the end behaviours of the function.

## Investigation 1

See Investigation 1 in the side navigation.

## Lesson Part 2

We will now summarize our findings.

### Cubic Functions: $y = ax^3 + bx^2 + cx + d, a \neq 0$

The graph of a cubic function has either no turning point (e.g., $k(x) = -x^3+3x^2-5x-2$) or two turning points (e.g., $g(x)=-x^3-2x^2+5x+6$).

![](../../../assets/cemc/advanced-functions-and-pre-calculus/226d1887-cubic1graphsmaster.png)

![](../../../assets/cemc/advanced-functions-and-pre-calculus/5670e47f-cubic3graphsmaster.png)

If the graph has no turning point, it will have a point of inflection similar to that of $y=x^3$.

It is possible for the graph of a cubic function to have $1$, $2$, or $3$ $x$-intercepts depending on whether the graph has a turning point and the position of the graph on the axis.

![A cubic function where the turning points, if any, are all below or all above the x-axis has one x-intercept.](../../../assets/cemc/advanced-functions-and-pre-calculus/584fd6b5-cubic1graphsmaster_1.png)

![A cubic function where exactly one turning point lies on the x-axis has two x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/68b3c4e2-cubic2graphsmaster_1.png)

![A function where one turning point is above the x-axis and one turning point is below the x-axis has three x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/6a1a550a-cubic3graphsmaster_1.png)

The graph of a cubic function has opposite end behaviours, much like that of a line.

If the leading coefficient is positive, then $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/68b3c4e2-cubic2graphsmaster_1.png)

$$
y=2x^3+8x^2+8x
$$

The graph will begin in the third quadrant and end in the first quadrant.

If the leading coefficient is negative, then $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/584fd6b5-cubic1graphsmaster_1.png)

$$
y=-x^3+3x^2-5x-2
$$

This behaviour is similar to that of a line with a negative slope. The graph will begin in the second quadrant and end in the fourth quadrant.

### Quartic Functions: $y = ax^4 + bx^3 + cx^2 + dx + e, a \neq 0$

The graph of a quartic function has either one turning point (e.g., $p(x)=x^4+2x^3+2x-3$) or three turning points ($f(x)=-x^4-2x^3+5x^2+6x$).

![](../../../assets/cemc/advanced-functions-and-pre-calculus/23e0f134-quarticinitial1.png)

![](../../../assets/cemc/advanced-functions-and-pre-calculus/812079d5-quarticinitial2.png)

It is possible for the graph of a quartic function to have $0$, $1$, $2$, $3$, or $4$ $x$-intercepts.

![For example, y equals negative x to the exponent 4minus 2 times x cubed plus 5 times x squared plus 6x has zero x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/5affcc5a-quartic1graphsmaster_1.png)

![For example, y equals x to the exponent 4 has one x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/e3514693-quartic2graphsmaster_1.png)

![For example, y equals x to the exponent 4 plus 2 times x cubed plus 2x minus 3 has two x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/1325304f-quartic3graphsmaster_1.png)

![For example, y equals negative open bracket x plus 2 close bracket times open bracket x plus 1 close bracket times open bracket x minus 2 close bracket squared has three x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/2bc40576-quartic4graphsmaster_1.png)

![For example, y equals negative x times open bracket x plus 3 close bracket times open bracket x plus 1 close bracket times open bracket x minus 2 close bracket has four x-intercepts.](../../../assets/cemc/advanced-functions-and-pre-calculus/f9842c00-quartic5graphsmaster_1.png)

The graph of a quartic function has “same” end behaviours, similar to that of a quadratic function.

If the leading coefficient is positive, then $y\rightarrow \infty$ as $x\rightarrow\pm\infty$

![The graph has the same end behaviour as y equals x squared.](../../../assets/cemc/advanced-functions-and-pre-calculus/73039804-quartic3graphsmaster.png)

If the leading coefficient is negative, then $y\rightarrow -\infty$ as $x\rightarrow\pm\infty$

![The graph has the same end behaviour as y equals negative x squared.](../../../assets/cemc/advanced-functions-and-pre-calculus/ba4a0531-quartic1graphsmaster.png)

This end behaviour is similar to that of a parabola.

### Maple Investigation

Does this pattern continue for $5^{th}$ and $6^{th}$ degree polynomial functions?

Use the second investigation to explore the behaviour of $5^{th}$ and $6^{th}$ degree polynomial functions. Again, focus on the key features as discussed previously with the cubic and quartic functions.

## Investigation 2

See Investigation 2 in the side navigation.

## Lesson Part 3

Let's summarize our observations.

### Observations

The following are characteristics of the graphs of $n^{th}$ degree polynomial functions where $n$ is odd:

<!-- -->

-   The graph will have end behaviours similar to that of a linear function. In other words, it will have opposite end behaviours.

    <!-- -->

    -   If the leading coefficient is positive, then $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$.
    -   If the leading coefficient is negative, then $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$.

-   The graph will have an even number of turning points to a maximum of $n - 1$ turning points.

    <!-- -->

    -   For example, a $5^{th}$ degree polynomial function may have $0$, $2$, or $4$ turning points.

-   The graph will have at least one $x$-intercept to a maximum of $n$ $x$-intercepts.

    <!-- -->

    -   If we consider a $5^{th}$ degree polynomial function, it must have at least $1$ $x$-intercept and a maximum of $5$ $x$-intercepts.

The following are characteristics of the graphs of $n^{th}$ degree polynomial functions where $n$ is even:

<!-- -->

-   The graph will have end behaviours similar to that of a parabola, often described as same end behaviours.

    <!-- -->

    -   If the leading coefficient is positive, then $y \rightarrow \infty$ as $x \rightarrow \pm \infty$.
    -   If the leading coefficient is negative, then $y \rightarrow -\infty$ as $x \rightarrow \pm \infty$.

-   The graph will have an odd number of turning points to a maximum of $n-1$ turning points.

    <!-- -->

    -   A $6^{th}$ degree polynomial function will have a possible $1$, $3$, or $5$ turning points.

-   The graph will have an absolute maximum or minimum point due to the nature of the end behaviour.

    <!-- -->

    -   The range of these functions will depend on the absolute maximum or minimum value and the direction of the end behaviours.

-   The graph will have a minimum of $0$ to a maximum of $n$ $x$-intercepts.

    <!-- -->

    -   For example, a $6^{th}$ degree polynomial function will have a minimum of $0$ $x$-intercepts and a maximum of $6$ $x$-intercepts.

Let's apply this knowledge.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Examples

#### Example 1

**a.** Describe the end behaviour of the cubic function $y = -2x^3 + 5x + 4$.

##### Solution — Part a

The function is a $3^{rd}$ degree polynomial function.

The degree of the polynomial is odd and the leading coefficient is negative.

Therefore, the end behaviours are opposite and described by $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$.

Let's discuss why this happens.

The end behaviour of a polynomial function is determined by the highest degree term, in this example $-2x^3$.

<!-- -->

-   As $x$ becomes large in value, the other terms of the polynomial, $5x$ and $4$, become insignificant in value compared to the value of $-2x^3$.
-   When $x$ is a large negative number, $-2x^3$ is a large positive value.
-   When $x$ is a large positive number, $-2x^3$ is a large negative value.

**b.** Describe the end behaviour of $y = 5x^4 + 3x^3 - 2x^2 + 3x + 1$.

##### Solution — Part b

The function is a $4^{th}$ degree polynomial function.

The degree of the polynomial is even and the leading coefficient is positive.

Therefore, the end behaviours are in the same direction and described by $y \rightarrow \infty$ as $x \rightarrow \pm \infty$.

The end behaviour is similar to that of a parabola with a positive leading coefficient.

Also note, the end behaviour of this polynomial function is determined by the term $5x^4$.

<!-- -->

-   Again, as $x$ becomes large in value, the other terms of the polynomial, $3x^3$, $-2x^2$, $3x$, and $1$, become insignificant in value compared to the value of $5x^4$.
-   When $x$ is a large negative number, $5x^4$ is a large positive value.
-   When $x$ is a large positive number, $5x^4$ is, again, a large positive value.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2

Given the shape of a graph of the polynomial function, determine the least possible degree of the function and state the sign of the leading coefficient.

![A graph with 4 turning points going from the 3rd quandrant to the 1st quadrant.](../../../assets/cemc/advanced-functions-and-pre-calculus/bd32f597-ex2a.png)

??? success "Solution"

    This function has opposite end behaviours, so it is an odd degree polynomial function.

    Its end behaviour is similar to that of a line with a positive slope, so the leading coefficient is positive.

    It has $4$ turning points, so it must be at least a $5^{th}$ degree polynomial.

    **Note:** It is possible for a higher odd degree polynomial function to have a similar shape.

    The actual function is a $5^{th}$ degree polynomial.

    $$
    y = x^2(x - 2)(x + 3)(x + 5)
    $$

    ![A graph with 4 turning points going from the 3rd quandrant to the 1st quadrant.](../../../assets/cemc/advanced-functions-and-pre-calculus/bd32f597-ex2a.png)

    Here is a graph of a $7^{th}$ degree polynomial with a similar shape.

    $$
    y = x^4(x - 2)(x + 3)(x + 5)
    $$

    ![A 7th degree polynomial with 4 turning points going from the 3rd quandrant to the 1st quadrant, only the turning point x=0 is broader.](../../../assets/cemc/advanced-functions-and-pre-calculus/1bcc8d3a-ex2b.png)

    Note the similarities in the equation of $y = x^2(x - 2)(x + 3)(x + 5)$ and $y = x^4(x - 2)(x + 3)(x + 5)$.

## Lesson Part 4

### Examples

#### Example 3

Sketch a possible graph of a $3^{rd}$ degree polynomial function with a positive leading coefficient that has:\
**a.** three $x$-intercepts\
**b.** two $x$-intercepts\
**c.** one $x$-intercept

##### Solution — Part a (three $x$-intercepts)

A cubic function can have zero or two turning points.

To create a function with three $x$-intercepts, we will need to work with two turning points.

A positive leading coefficient means that $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$, similar to a line with a positive slope.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/3ae203aa-example3a-1.png)

Starting with a curve that has a positive leading coefficient and two turning points we then place the $x$-axis such that the curve crosses the $x$-axis three times.

![There are two turning points and the x-axis falls between them.](../../../assets/cemc/advanced-functions-and-pre-calculus/c5183a67-example3a-5.png)

##### Solution — Part b (two $x$-intercepts)

To create the cubic with two $x$-intercepts, we would need to move the axis such that a turning point is at one of the zeros.

![the x-axis falls on one of the turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/6197584e-example3b-5.png)

The $y$-axis may be placed anywhere.

##### Solution — Part c (one $x$-intercept)

To create the cubic with one $x$-intercept, we can simply move the $x$-axis again, or work with a cubic that has no turning point.

![A cubic function with the x-axis lying below (or above) both turning points.](../../../assets/cemc/advanced-functions-and-pre-calculus/34ec3c4c-example3c-1.png)

![A cubic function with a point of inflection](../../../assets/cemc/advanced-functions-and-pre-calculus/d295628d-example3c-2.png)

Later in this unit, we will use the concepts covered in this module to help sketch graphs of polynomial functions from their equations.

## Exercises

1.  Consider the following polynomial functions.

    <!-- -->

    a.  $y = -2x^3 + 4x - 5$
    b.  $f(x) = 5x^4 + 2x^3 - 4x^2 + x - 7$
    c.  $g(x) = x^5 + 2x^3 - 5x + 8$

    For each one, perform the following tasks.

    <!-- -->

    i.  Describe the end behaviour of the function.
    ii. Determine the maximum and minimum number of turning points.
    iii. Determine the maximum and minimum number of $x$-intercepts.

2.  Given the graph of the polynomial function $y = f(x)$, identify the minimum possible degree of the function and the sign of the leading coefficient.

    <!-- -->

    a.  ![Even degree function, two zeros of order 1, three turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/5d48c2d4-exercise2a.png)
    b.  ![Odd degree function, three zeros of order 1, two turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/3968223c-exercise2b.png)
    c.  ![Even degree function, six zeros of order 1, five turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/e4ae086d-exercise2c.png)
    d.  ![Odd degree function, two zeros of order 1, three turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/1de983af-exercise2d.png)

3.  Determine whether the following statements are true or false. If false, explain or provide a counter-example.

    <!-- -->

    a.  An even degree polynomial must have an even number of turning points.
    b.  An odd degree polynomial must have at least one $x$-intercept.
    c.  An even degree polynomial function has an absolute maximum or absolute minimum value.
    d.  A polynomial function with three $x$-intercepts must be of degree three or greater.
    e.  A polynomial function with $n$ turning points must be of degree $n, n \in \mathbb{N}$.
    f.  An odd degree polynomial function can have even symmetry (symmetry about the $y$-axis ).

4.  Match the equations of the polynomial functions to the most appropriate graph. Justify your choice.

    <!-- -->

    a.  $y = -x^3 + 2x^2 + 2x + 3$
    b.  $y = x^4 - x^3 - 3x^2 + 2x + 3$
    c.  $y = x^4 + 5x^3 + 6x^2 - 4x - 3$
    d.  $y = x^3 - 3x^2 + 5x - 3$
    e.  $y = -2x^6 + 13x^4 - 15x^2 - x + 3$
    f.  $y = -2x^5 - 7x^4 + 3x^3 + 18x^2 + 3$

    I\. ![Has six x-intercepts](../../../assets/cemc/advanced-functions-and-pre-calculus/ed1bf611-exercise4i.png)

    II\. ![Moves from second to first quadrant,one zero of order 2,three turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/56718eea-exercise4ii.png)

    III\. ![Moves from third quadrant to first quadrant,one distinct zero](../../../assets/cemc/advanced-functions-and-pre-calculus/c3519442-exercise4iii.png)

    IV\. ![Moves from second quadrant to fourth quadrant,one distinct zero, two turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/c40a43fd-exercise4iv.png)

    V\. ![Moves from second to fourth quadrant,three x-intercepts,four turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/01cdde14-exercise4v.png)

    VI\. ![Moves from second to first quadrant,two distinct zeros,one turning point,one inflection point](../../../assets/cemc/advanced-functions-and-pre-calculus/342986b1-exercise4vi.png)

5.  What possible number of zeros can a quartic polynomial function have? Sketch a quartic polynomial function with a negative leading coefficient for each possibility?

6.  Sketch a graph of a polynomial function that satisfies each set of conditions.

    <!-- -->

    a.  Degree three, two distinct $x$-intercepts, two turning points, and end behaviour such that $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$
    b.  Degree four, two distinct $x$-intercepts, three turning points, and end behaviour such that $y \rightarrow \infty$ as $x \rightarrow \pm \infty$
    c.  Degree four, negative leading coefficient, three distinct $x$-intercepts, three turning points
    d.  Degree three, positive leading coefficient, one $x$-intercept, two turning points
    e.  Degree five, negative leading coefficient, two distinct $x$-intercepts, two turning points
    f.  Degree five, positive leading coefficient, one $x$-intercept, four turning points

7.  Sketch a possible graph of each function by identifying the end behaviours and determining the $x$- and $y$-intercepts of the function.

    <!-- -->

    a.  $f(x) = (x - 1)(x - 3)(x + 1)(x + 4)$
    b.  $y = -2x^3 - 3x^2 + 9x$

8.  ![Graph of x^3 + x^2 - 6x](../../../assets/cemc/advanced-functions-and-pre-calculus/bb8a5836-exercise8.png) Given the graph of the polynomial function $f(x) = x^3 + x^2 - 6x$, sketch the graph of

    <!-- -->

    a.  $y = \left \lvert f\left( x \right) \right \rvert$
    b.  $y = f\left( \left \lvert x \right \rvert \right)$

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  End behaviour: As $x \rightarrow \infty$, $y \rightarrow -\infty$; as $x \rightarrow -\infty$, $y \rightarrow \infty$
            ii. Maximum $2$ turning points, minimum $0$ turning points
            iii. Maximum $3$ zeros, minimum $1$ zero

        b.  <!-- -->

            i.  End behaviour: $y \rightarrow \infty$ as $x \rightarrow \pm \infty$
            ii. Maximum $3$ turning points, minimum $1$ turning point
            iii. Maximum $4$ zeros, minimum $0$ zeros

        c.  <!-- -->

            i.  End behaviour: As $x \rightarrow \infty$, $y \rightarrow \infty$; as $x \rightarrow -\infty$, $y \rightarrow -\infty$
            ii. Maximum $4$ turning points, minimum $0$ turning points
            iii. Maximum $5$ zeros, minimum $1$ zero

    2.  <!-- -->

        a.  Minimum degree of four, leading coefficient negative
        b.  Minimum degree of three, leading coefficient positive
        c.  Minimum degree of six, leading coefficient positive
        d.  Minimum degree of five, leading coefficient negative

    3.  <!-- -->

        a.  False
        b.  True
        c.  True
        d.  True
        e.  False
        f.  False

    4.  <!-- -->

        a.  IV
        b.  II
        c.  VI
        d.  III
        e.  I
        f.  V

    5.  $0, 1, 2, 3,$ or $4$ distinct zeros.\
        No zeros: ![Quartic, negative leading coefficient, no zeros](../../../assets/cemc/advanced-functions-and-pre-calculus/44cb30af-answer5none.png)\
        One zero: ![Quartic, negative leading coefficient, one zero](../../../assets/cemc/advanced-functions-and-pre-calculus/3914ec49-answer5one.png)\
        Two zeros: ![Quartic, negative leading coefficient, two zeros](../../../assets/cemc/advanced-functions-and-pre-calculus/1ce8370d-answer5two.png)\
        Three zeros: ![Quartic, negative leading coefficient, three zeros](../../../assets/cemc/advanced-functions-and-pre-calculus/42f0d349-answer5three.png)\
        Four zeros: ![Quartic, negative leading coefficient, four zeros](../../../assets/cemc/advanced-functions-and-pre-calculus/dfc303f7-answer5four.png)

    6.  Answers may vary.

        <!-- -->

        a.  ![Degree 3, zeros at x=-2,1, 2 turning points, opposite end behaviour](../../../assets/cemc/advanced-functions-and-pre-calculus/e8c60b5c-answer-solution6a.png)
        b.  ![Degree 4, zeros at x=-2,2, 3 turning points, posiitve leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/410eccc3-answer-solution6b.png)
        c.  ![Degree 4, negative leading coefficient, zeros at x=-2,0,2, 3 turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/c86d0546-answer-solution6c.png)
        d.  ![Degree 3, positive leading coefficient, one zero, two turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/d4ddaac0-answer-solution6d.png)
        e.  ![Degree 5, -ve leading coefficient, order 2 zero at x=-2, order 3 zero at x=1, 2 turning pts](../../../assets/cemc/advanced-functions-and-pre-calculus/f258e4c6-answer-solution6e.png)
        f.  ![Degree 5, +ve leading coefficient, one zero, four turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/775cc1ac-answer-solution6f.png)

    7.  Answers may vary.

        <!-- -->

        a.  ![Quartic, zeros at x=-4,-1,1,3, positive leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/a54128fe-answer7a.png)\
            End behaviour: $y \rightarrow \infty$ as $x \rightarrow \pm \infty$\
            $x$-intercepts: $-4, -1, 1, 3$\
            $y$-intercept: $12$
        b.  ![Cubic, zeros at x=-3,0,1.5, negative leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/32611826-answer7b.png)\
            $y = -x(2x - 3)(x + 3)$\
            End behaviour: $y \rightarrow -\infty$ as $x \rightarrow \infty$, $y \rightarrow \infty$ as $x \rightarrow -\infty$\
            \
            $x$-intercepts: $-3, 0, \frac{3}{2}$\
            $y$-intercept: $0$

    8.  Answers may vary.

        <!-- -->

        a.  ![Graph of y = x^3 + x^2 - 6x](../../../assets/cemc/advanced-functions-and-pre-calculus/00411056-answer-solution8a.png)
        b.  ![Graph of y = x^3 + x^2 - 6x](../../../assets/cemc/advanced-functions-and-pre-calculus/265118cc-answer-solution8b.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since there are three turning points, the function must have an even degree of at least $4$. Therefore the function's minimum degree is $4$. By inspection of the end behaviours of the graph, the function must have a negative leading coefficient.
        b.  Since there are two turning points, the function must have an odd degree of at least $3$. Therefore the function's minimum degree is $3$. By inspection of the end behaviours of the graph, the function must have a positive leading coefficient.
        c.  Since there are five turning points, the function must have an even degree of at least $6$. Therefore the function's minimum degree is $6$. By inspection of the end behaviours of the graph, the function must have a positive leading coefficient.
        d.  Since there are two turning points, the function must have an odd degree of at least $3$. But it also has a point of inflection that is not between the two turning points, so it must be degree at least $5$. Therefore, the function's minimum degree is $5$. By inspection of the end behaviours of the graph, the function must have a negative leading coefficient.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The equation is a cubic with a negative leading coefficient, so it has at most $2$ turning points, and $y \rightarrow \infty$ as $x \rightarrow -\infty$ and $y \rightarrow -\infty$ as $x \rightarrow \infty$. The only graph which satisfies these conditions is IV.
        b.  The equation is a quartic with a positive leading coefficient, so it has at most $3$ turning points, and $y \rightarrow \infty$ as $x \rightarrow \pm \infty$. Note that $f(0) = 3$, so it has a $y$-intercept of $3$. The only graph which satisfies these conditions is II.
        c.  The equation is a quartic with a positive leading coefficient, so it has at most $3$ turning points and $y \rightarrow \infty$ as $x \rightarrow \pm \infty$. Note that $f(0) = -3$, so it has a $y$-intercept of $-3$. The only graph which satisfies these conditions is VI.
        d.  The equation is a cubic with a positive leading coefficient, so it has at most $2$ turning points, and $y \rightarrow -\infty$ as $x \rightarrow -\infty$ and $y \rightarrow \infty$ as $x \rightarrow \infty$. The only graph which satisfies these conditions is III.
        e.  The equation is a sixth degree function with a negative leading coefficient, so it has at most $5$ turning points and $y \rightarrow \infty$ as $x \rightarrow \pm \infty$. The only graph which satisfies these conditions is I.
        f.  The equation is a fifth degree function with a negative leading coefficient, so it has at most $4$ turning points and $y \rightarrow \infty$ as $x \rightarrow -\infty$, $y \rightarrow -\infty$ as $x \rightarrow \infty$. V satisfies these conditions, and cannot be cubic since it has $4$ turning points. Therefore, V is the graph of this equation.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The graph will start in the $2^{nd}$ quadrant and end in the $4^{th}$ quadrant based on the description of the end behaviour. Position the graph of a cubic function, with this end behaviour and three turning points, on the $x$- $y$ plane in such a way that the graph intersects the $x$-axis at two distinct locations. For this to happen, a turning point must occur at one of the $x$-intercepts. A possible solution is\
            ![Degree 3, zeros at x=-2,1, 2 turning points, opposite end behaviour](../../../assets/cemc/advanced-functions-and-pre-calculus/012c3c1e-answer-solution6a.png)
        b.  The graph will start in the $2^{nd}$ quadrant and end in the $1^{st}$ quadrant based on the description of the end behaviour. Position the graph of a quartic function, with this end behaviour and three turning points, on the $x$- $y$ plane in such a way that the graph intersects the $x$-axis at two distinct locations. A possible solution is\
            ![Degree 4, positive leading coefficient, two distinct zeros, 3 turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/3dd13040-answer-solution6b.png)
        c.  The leading coefficient of the quartic function is negative so the graph will start in the $3^{rd}$ quadrant and end in the $4^{th}$ quadrant. Position the graph of a quartic function, with this end behaviour and three turning points, on the $x$- $y$ plane in such a way that the graph intersects the $x$-axis at three distinct locations. For this to happen, a turning point must occur at one of the $x$-intercepts. A possible solution is\
            ![Degree 4, negative leading coefficient, zeros at x=-2,0,2, 3 turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/3008705a-answer-solution6c.png)
        d.  The leading coefficient of the cubic function is positive so the graph will begin in the $3^{rd}$ quadrant and end in the $1^{st}$ quadrant. Position the graph of a cubic function, with this end behaviour and two turning points, on the $x$- $y$ plane, in such a way that the graph intersects the $x$-axis at exactly one location. For this to happen, both turning points must occur off of the $x$-axis and are either both above or below the $x$-axis. A possible solution is\
            ![Degree 3, positive leading coefficient, one zero, two turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/2bae7fb5-answer-solution6d.png)
        e.  The leading coefficient of the quintic function is negative so the graph will begin in the $2^{nd}$ quadrant and end in the $4^{th}$ quadrant. Position the graph of a quintic function, with this end behaviour and two turning points, on the $x$- $y$ plane, in such a way that the graph intersects the $x$-axis at two distinct location. For this to happen, a turning point must occur at one of the $x$-intercepts. A possible solution is\
            ![Degree 5, negative leading coefficient, order 2 zero at x=-2, order 3 zero at x=1, 2 turning pts](../../../assets/cemc/advanced-functions-and-pre-calculus/75e4e6c0-answer-solution6e.png)
        f.  The leading coefficient of the quintic function is positive so the graph will begin in the $3^{rd}$ quadrant and end in the $1^{st}$ quadrant. Position the graph of a quintic function, with this end behaviour and four turning points, on the $x$- $y$ plane, in such a way that the graph intersects the $x$-axis at exactly one location. A possible solution is\
            ![Degree 5, positive leading coefficient, one zero, four turning points](../../../assets/cemc/advanced-functions-and-pre-calculus/3e95e529-answer-solution6f.png)

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Any point $(x, y)$ on $y = f(x)$ will map to the point $(x, \left \lvert y \right \rvert)$ on $y = \left \lvert f(x) \right \rvert$. That is, the graph of $y = \left \lvert f(x) \right \rvert$ is the graph of $y = f(x)$ with the portions that lie below the $x$-axis reflected vertically about the $x$-axis. This gives the sketch\
            ![Graph of y = x^3 + x^2 - 6x](../../../assets/cemc/advanced-functions-and-pre-calculus/42e8abfc-answer-solution8a.png)
        b.  $f\left( \left \lvert x \right \rvert \right) = \left \lvert x \right \rvert^3 + \left \lvert x \right \rvert^2 - 6 \left \lvert x \right \rvert$. Thus $f(-k) = f(k)$ for all $k \geq 0, k \in \mathbb{R}$. The graph will be symmetrical about the $y$-axis. To obtain the graph, use the graph of $y = f(x), x \geq 0$, and then reflect this branch in the $y$-axis to complete the graph.\
            ![Graph of y = x^3 + x^2 - 6x](../../../assets/cemc/advanced-functions-and-pre-calculus/f736870b-answer-solution8b.png)
