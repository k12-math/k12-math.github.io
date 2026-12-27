---
title: "Interval Notation and Definitions"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/75"
course: "Advanced Functions and Pre-Calculus"
---

# Interval Notation and Definitions

## Lesson Part 1

### In This Module

Sometimes when solving mathematical problems, the solution is a set of numbers lying in an interval, rather than a specific number. This is particularly true in problems involving inequalities.

There are several ways to describe these intervals.

<!-- -->

-   We can write the solution algebraically using set notation.

    $$
    \{x\mid x \lt 8, x\in \mathbb{R}\}
    $$

-   We can display the solution graphically on a number line. ![](../../../assets/cemc/advanced-functions-and-pre-calculus/c23d4030-numberline-1.png)

-   We can use a special notation called interval notation.

    $$
    x\in (-\infty,-1] \cup [1,+\infty),\ x\in \mathbb{R}
    $$

### Describing Solutions Algebraically

A solution can be described algebraically using various symbols.

| Symbol | Meaning | Word Example | Algebraic Solution |
| --- | --- | --- | --- |
| $\lt$ | less than | $x$ less than $8$ | $\{x\mid x\lt 8,\ x\in \mathbb{R}\}$ |
| $\gt$ | greater than | $x$ greater than $-2$ | $\{x\mid x\gt -2,\ x\in \mathbb{R}\}$ |
| $\ge$ | greater than or equal to | $x$ greater than or equal to $-20$ | $\{x\mid x\ge-20,\ x\in \mathbb{R}\}$ |
| $\le$ | less than or equal to | $x$ less than or equal to $100$ | $\{x\mid x\le 100,\ x\in \mathbb{R}\}$ |
| $\neq$ | not equal to | $x$ not equal to $11.7$ | $\{x\mid x\neq 11.7,\ x\in \mathbb{R}\}$ |

We're going to use these symbols in the context of setting up our interval notation

#### Example 1

Describe the set of real numbers from $-5$ to $3$ that includes $-5$, but does not include $3$.

??? success "Solution"

    $$
    \{x\mid -5\le x \lt 3,\ x\in\mathbb{R}\}
    $$

    We read this, “the set of all $x$ such that $-5$ is less than or equal to $x$, which is less than $3$, and $x$ is an element of the set of real numbers.”

#### Example 2

Describe the set of real numbers which does not include $1$.

??? success "Solution"

    $$
    \{x\mid x\neq 1,\ x\in\mathbb{R}\}
    $$

    We read this, “the set of all $x$ such that $x$ is not equal to $1$ and $x$ is an element of the set of real numbers.”

### Describing Solutions Graphically

So we looked at an algebraic representation of an interval. Now let's look at a graphical representation.

An interval can be described graphically using a number line.

![A number line with a open dot at -2, a solid dot at 3, and a line segment from -2 to 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/c23d4030-numberline-1.png)

On this illustration, you will see just above the number $3$ there's a solid dot. A solid dot means that the endpoint, $3$, is included in the interval.

On the other end, you will see there's an open dot above the $-2$. An open dot means that the endpoint, $-2$, is excluded from the interval.

This interval represents all the numbers from $-2$ to $3$, not including $-2$, but including $3$.

The example shown illustrates the solution which could be written in set notation as

$$
\{x\mid -2\lt x\le 3,\ x\in \mathbb{R}\}
$$

Another interval is illustrated on the following number line:

![A number line with solid dots at -1 and 1, and rays extending left and right from -1 and 1 respectively.](../../../assets/cemc/advanced-functions-and-pre-calculus/31e937b9-numberline-2.png)

In this case you will note that there's a solid dot at $-1$, and an arrow to the left. You will see that there's a solid dot at $1$, and an arrow to the right.

Using set notation, this solution would be written

$$
\{x\mid x\le -1 \text{ or } x\ge 1,\ x\in \mathbb{R}\}
$$

**Note**

The use of the word or tells us that there is a union of two solutions. In this case, $x$ can take on values less than or equal to $-1$, or $x$ can take on values greater than or equal to $1$.

Alternatively, $x$ cannot take on values between $-1$ and $1$.

## Lesson Part 2

### Describing Solutions Using Interval Notation

We have described the solution, “$x$ greater than $-2$ and $x$ less than or equal to $3$” using set notation

$$
\{x\mid -2\lt x\le 3,\ x\in \mathbb{R}\}
$$

and graphically with a number line

![A number line with a open dot at negative 2, a solid dot at 3, and a line segment from negative 2 to 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/c23d4030-numberline-1.png)

At this point, we introduce something called interval notation. The same solution can be described using interval notation as follows:

$$
x\in(-2,3],\ x\in \mathbb{R}
$$

The $-2$ and $3$ are the endpoints of the interval. This interval goes from the smallest number, $-2$, to the largest number, $3$.

The round bracket to the left of $-2$ indicates that $-2$ is excluded from the interval.

The square bracket to the right of $3$ indicates that $3$ is included in the interval.

So we'll look at the possible combinations.

<!-- -->

-   If an interval is written $x\in[a,b),\ x\in \mathbb{R}$, then $a$ would be included in the interval and $b$ would be excluded from it.
-   If the interval were written $x\in(a,b),\ x\in \mathbb{R}$, then neither endpoint would be included in the interval.
-   If the interval were written $x\in[a,b],\ x\in \mathbb{R}$, then both endpoints would be included in the interval.

We also illustrated the solution, “$x$ less than or equal to $-1$ or $x$ greater than or equal to $1$” on a number line.

![A number line with solid dots at negative 1 and 1, and rays extending left and right from negative 1 and 1 respectively.](../../../assets/cemc/advanced-functions-and-pre-calculus/31e937b9-numberline-2.png)

Algebraically, using set notation, this solution would be written

$$
\{x\mid x\le -1~\text{or}~x\ge 1,\ x\in \mathbb{R}\}
$$

We want to try to write this interval in interval notation.

So we have two parts to consider. We have to also consider how do we write the word “or” when we're using interval notation. So let's look at the left part of the number line. It includes negative one $(-1)$ and goes all the way to negative infity $(-\infty)$, wherever that is.

Using interval notation, this solution would be written

$$
x\in (-\infty,-1] \cup [1,+\infty),\ x \in \mathbb{R}
$$

<!-- -->

-   The solution includes all numbers less than or equal to $-1$; however, we can never reach $-\infty$. Therefore, $-\infty$ is not included in the interval. This is shown with a square bracket to the right of $-1$ and a round bracket to the left of $-\infty$.
-   The solution includes all numbers greater than or equal to $1$; however, we can never reach $+\infty$. Therefore, $+\infty$ is not included in the interval. This is shown with a square bracket to the left of $1$ and a round bracket to the right of $+\infty$.
-   The symbol $\cup$ represents the union of the two sets.

## Lesson Part 3

### Examples Involving Intervals

Practice interval notation by looking at the following examples.

#### Example 3

Represent “all real numbers from $-3$ to $2$, inclusive” in the following ways: algebraically, on a number line, and using interval notation.

??? success "Solution"

    Algebraically, in set notation, we write $\{x\mid -3\le x \le 2,\ x\in \mathbb{R}\}$.

    On a number line, the solution is shown as ![A number line with solid dots at negative 3 and 2 with a line connecting these end points.](../../../assets/cemc/advanced-functions-and-pre-calculus/52395cad-numberline-3.png)

    Using interval notation, this solution would be written $x\in [-3,2],\ x\in \mathbb{R}$.

#### Example 4

Represent “all real numbers except $-1$ and $4$.” in the following ways: algebraically, on a number line, and using interval notation.

??? success "Solution"

    Algebraically, in set notation, we write $\{x\mid x\not = -1, \ x\not = 4,\ x\in \mathbb{R}\}$.

    On a number line, the solution is shown as

    ![A number line with a line extending in the directinos of negative infinity and infinity but with holes at negative 1 and 4.](../../../assets/cemc/advanced-functions-and-pre-calculus/0400ffa0-numberline-4.png)

    Using interval notation, this solution would be written in three parts. There's the part to the left of $-1$, $x\in (-\infty,-1)$, the part between $-1$ and $4$, $(-1,4)$, and the part to the right of $4$, $(4,+\infty)$.

    Taking the union of these three parts we get $x\in (-\infty,-1) \cup (-1,4) \cup (4,+\infty), \ x \in \mathbb{R}$.

    **Note:** $+\infty$ will sometimes be written without the $+$ symbol, simply as $\infty$.

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### An Illustrative Example

![](../../../assets/cemc/advanced-functions-and-pre-calculus/f3b57cd7-function-1.png)

The graph shows some function $y=f(x)$.

We've been talking about interval notation, and what follows are some definitions which may not at first seem to be related to what we did previously in this module.

Note the following about the graph.

<!-- -->

-   There are four $x$-intercepts: $x=-1.74$, $x=0$, $x=4$, and $x=5.74$.
-   Between $x=-1.74$ and $x=0$, the graph reaches a local minimum point at $(-1,-25)$.
-   Between $x=0$ and $x=4$, the graph reaches a local maximum point at $(2,56)$.
-   Between $x=4$ and $x=5.74$, the graph reaches a local minimum point at $(5,-25)$.
-   As values of $x$ get smaller and smaller, the value of the function gets larger and larger.
-   As values of $x$ get larger and larger, the value of the function gets larger and larger.

**Note**

At this time, do not be concerned with where the points on the graph came from. We will use the graph to illustrate some definitions which will be used throughout the course. We will also use the graph to illustrate a use for interval notation.

### Positive Intervals

A function $y=f(x)$ is positive on an interval if the value of $f(x)$ is greater than $0$ (i.e., $y\gt 0$) for all values of $x$ in the interval.\
Geometrically, the graph of the function resides above the $x$-axis in the given interval.

In our example, $f(x)$ is above the $x$-axis for values of $x\lt -1.74$, for $0\lt x\lt 4$, and for $x\gt 5.74$.

In interval notation, we can write the positive interval

$$
x\in(-\infty,-1.74)\cup (0,4)\cup (5.74,\infty)
$$

![The graph y equals f of x with the positive intervals highlighted.](../../../assets/cemc/advanced-functions-and-pre-calculus/75952898-function-2.png)

### Negative Intervals

A function $y=f(x)$ is negative on an interval if the value of $f(x)$ is less than $0$ (i.e., $y\lt 0$) for all values of $x$ in the interval.\
Geometrically, the graph of the function resides below the $x$-axis in the given interval.

In our example, $f(x)$ is below the $x$-axis for $-1.74\lt x\lt 0$ and $4\lt x\lt 5.74$.

In interval notation, we can write the negative interval

$$
x\in(-1.74,0)\cup (4,5.74)
$$

![The graph y equals f of x with the negative intervals highlighted.](../../../assets/cemc/advanced-functions-and-pre-calculus/7d6fc39e-function-3.png)

### Check Your Understanding C and D

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 5

### Increasing Intervals

A function $f(x)$ is increasing on an interval if the value of $y=f(x)$ increases as the value of $x$ increases.\
More precisely, a function $f$ is increasing on an interval, $(a,b)$, if for every $x_1,x_2\in (a,b)$ with $x_1\lt x_2$, $f(x_1)\le f(x_2)$.\
Geometrically, as one moves from left to right along the curve, the value of the $y$-coordinate never decreases in that interval.\
The function is said to be strictly increasing if $f(x_1)\lt f(x_2)$ for $x_1\lt x_2$ in the interval. So to be strictly increasing, we drop the equal from the inequality.

![The graph y equals f of x with the increasing intervals, x between -1 and 2 as well as x greater than 5 highlighted.](../../../assets/cemc/advanced-functions-and-pre-calculus/f3357661-function-4.png)

In our example, $f(x)$ is increasing for $-1\lt x\lt 2$ and $x\gt 5$.\
In interval notation, we can write the increasing interval

$$
x\in(-1,2)\cup (5,\infty)
$$

These increasing intervals are highlighted on the graph.

### Decreasing Intervals

A function $f(x)$ is decreasing on an interval if the value of $y=f(x)$ decreases as the value of $x$ increases.\
More precisely, a function $f$ is decreasing on an interval, $(a,b)$, if for every $x_1,x_2\in (a,b)$ with $x_1\lt x_2$, $f(x_1)\ge f(x_2)$.\
Geometrically, as one moves from left to right along the curve, the value of the $y$-coordinate never increases.\
The function is said to be strictly decreasing if $f(x_1)\gt f(x_2)$ for $x_1\lt x_2$ in the interval.

![The graph y equals f of x with the decreasing intervals, x less than -1 as well as x greater than 2 and less than 5 highlighted.](../../../assets/cemc/advanced-functions-and-pre-calculus/8c36ccab-function-5.png)

In our example, $f(x)$ is decreasing for $x\lt -1$ and $2\lt x\lt 5$.\
In interval notation, we can write the decreasing interval

$$
x\in(-\infty,-1)\cup (2,5)
$$

These decreasing intervals are highlighted on the graph.

### Maxima and Minima

In our opening remarks about this example, we talked about local maximums and local minimums. We just want to formalise that at this point.

A local maximum is a point on a graph whose $y$ value is *greater than or equal to* the $y$ values of all other points near it. The function changes from increasing to decreasing, as $x$ increases, at a local maximum.

A local minimum is a point on a graph whose $y$ value is *less than or equal to* the $y$ values of all other points near it. The function changes from decreasing to increasing, as $x$ increases, at a local minimum.

**Note:**\
If there is more than one local minimum, we refer to them as local minima.\
If there is more than one local maximum, we refer to them as local maxima.

![The graph of y equals f of x. Where a decreasing interval runs into an increasing interval a local minimum occurs. Where an increasing interval runs into a decreasing interval a local minimum occurs.](../../../assets/cemc/advanced-functions-and-pre-calculus/979336b8-function-6.png)

On the graph, the increasing intervals, $x \in (-1, 2) \cup (5, \infty)$, are shown in blue and the decreasing intervals, $x \in(-\infty, -1) \cup (2, 5)$, are shown in red.

<!-- -->

-   At $(-1,-25)$, the function changes from decreasing to increasing, so $(-1,-25)$ is a local minimum.
-   At $(2,56)$, the function changes from increasing to decreasing, so $(2,56)$ is a local maximum.
-   At $(5,-25)$, the function changes from decreasing to increasing, so $(5,-25)$ is a local minimum.

### End Behaviour

The end behaviour of a function refers to what happens to the function for extreme positive and negative values of $x$.

Mathematicians write:

<!-- -->

-   “as $x\rightarrow\infty$” whenever $x$ approaches very large values, and
-   “as $x\rightarrow-\infty$” whenever $x$ approaches very small values (which are large negative values).

We use “$\rightarrow$” for the word “approaches”.

In our example, as $x\rightarrow-\infty$, the value of $y=f(x)$ tends to infinity.

Expressed mathematically, we write “as $x\rightarrow -\infty$, $f(x)\rightarrow\infty$” and read “as $x$ approaches $-\infty$, $f(x)$ approaches $\infty$.”

![The graph y equals f of x with the end behaviour as x approaches negative infinity highlighted.](../../../assets/cemc/advanced-functions-and-pre-calculus/2723f284-function-7.png)

Similarly, as $x \rightarrow \infty$, the value of $y= f(x)$ tends to infinity.

Expressed mathematically, we write “as $x\rightarrow \infty$, $f(x)\rightarrow\infty$.”

![The graph y equals f of x with the end behaviour as x approaches positive infinity highlighted.](../../../assets/cemc/advanced-functions-and-pre-calculus/d7af637e-function-8.png)

## Lesson Part 6

### A Practice Example

#### Example 5

For the function $y=f(x)$, identify the $x$-intercepts, $y$-intercepts, positive and negative intervals, increasing and decreasing intervals, local maxima and local minima, and end behaviour.

You may assume that the key points on the graph have integral coordinates. So we don't have to say the word approximately.

![A piecewise function defined by y equals x plus 11 from negative infinity to negative 9, y equals negative x minus 7 from negative 9 to negative 2, y equals negative open bracket x plus 1 close bracket times open bracket x minus 4 close bracket from negative 2 to 4, and y equals x minus 9 from 4 to positive infinity.](../../../assets/cemc/advanced-functions-and-pre-calculus/8b79f75f-trythis.png)

??? success "Solution"

    <!-- -->

    -   $x$-intercepts:\
        $x=-11, x=-7, x=-1, x=3, x=9$
    -   $y$-intercept:\
        $y=3$
    -   Positive Intervals:\
        $x\in (-11,-7)\cup (-1,3)\cup (9,\infty)$
    -   Negative Intervals:\
        $x\in (-\infty,-11)\cup (-7,-1)\cup (3,9)$
    -   Increasing Intervals:\
        $x\in (-\infty,-9)\cup (-2,1)\cup (4,\infty)$
    -   Decreasing Intervals:\
        $x\in (-9,-2)\cup (1,4)$
    -   Local Maxima:\
        $(-9,2),\, (1,4)$
    -   End Behaviour:\
        as $x\rightarrow -\infty,\,y\rightarrow -\infty$; as $x\rightarrow \infty,\,y\rightarrow \infty$
    -   Local Minima:\
        $(-2,-5),\, (4,-5)$

### Summary

<!-- -->

-   We introduced the notion of solutions that lie in an interval.
-   We have shown three ways to write such intervals: set notation, a number line, and interval notation.
-   We made several definitions which will be used throughout this course.

## Exercises

1.  Complete the chart below.

    |   |   |   |
    | --- | --- | --- |
    | **Interval Notation** | **Inequality Notation** | **English Sentence** |
    | $( -\infty, -2)$ |   | The set of all real numbers less than $-2$. |
    |   | $1 \leq x \leq 10$ |   |
    |   |   | The set of all real numbers less than or equal to $6$ or greater than $8$. |
    | $\left[ -2, 2 \right] \cup \left[ 6, \infty \right)$ |   |   |

2.  Use a number line to graph the intervals below.

    <!-- -->

    a.  $\left[ -3, 4 \right)$
    b.  $\left( -\infty, 2 \right) \cup \left[ 3, \infty \right)$
    c.  $x \geq 6$ and $x \leq 10$

3.  ![Piecewise function; y=-0.5x on -infinity, 2; y = x-3 on 2,infinity](../../../assets/cemc/advanced-functions-and-pre-calculus/5dbcc05e-exercise3.png)\
    Given the graph of $y = f(x)$ shown, identify the following:

    <!-- -->

    a.  the domain of the graph
    b.  the range of the graph
    c.  the increasing and decreasing intervals
    d.  the intervals where $f(x) \geq 0$

4.  Given the function $y = -2x^2 + 24x + 26$, determine the following:

    <!-- -->

    a.  the local maxima and minima
    b.  the $x$ and $y$ intercepts of the graph of the function $y$
    c.  the sketch of the function and the interval(s) where $y \leq 0$
    d.  the interval(s) where the graph of $y$ increases

5.  Given the graphs of $y = f(x)$ and $y = g(x)$ as shown in the graph below\
    ![Quadratic with zeros x=-2,4, vertex (1,-2); cubic with zeros x=-2,4; intersection at (1,-2)](../../../assets/cemc/advanced-functions-and-pre-calculus/0a12312b-exercise5.png)\
    identify the following.

    <!-- -->

    a.  where $f(x) = g(x)$
    b.  the interval(s) where $g(x) \lt 0$
    c.  the interval(s) where $f(x) \geq g(x)$
    d.  the interval(s) where both functions are decreasing.

6.  <!-- -->

    a.  Graph $y = 2(x + 3)(x - 5)$
    b.  Solve $2(x + 3)(x - 5) \lt 0$

7.  <!-- -->

    a.  Graph $y = 10 + x - 2x^2$
    b.  Solve $10 + x - 2x^2 \lt 0$

??? success "Answers"

    1.  &nbsp;

        |   |   |   |
        | --- | --- | --- |
        | **Interval Notation** | **Inequality Notation** | **English Sentence** |
        | $( -\infty, -2)$ | $x \lt -2$ | The set of all real numbers less than $-2$. |
        | $\left[ 1, 10 \right]$ | $1 \leq x \leq 10$ | The set of all real numbers greater than or equal to $1$ and less than or equal to $10$. |
        | $\left( -\infty, 6 \right] \cup \left( 8, \infty \right)$ | $x \leq 6 \text{ or } x \gt 8$ | The set of all real numbers less than or equal to $6$ or greater than $8$. |
        | $\left[ -2, 2 \right] \cup \left[ 6, \infty \right)$ | $-2 \leq x \leq 2 \text{ or } x \geq 6$ | The set of all real numbers between $-2$ and $2$ inclusive, or greater than or equal to $6$. |

    2.  <!-- -->

        a.  ![Number line; segment from -3 to 4, solid dot at 3, open dot at 4](../../../assets/cemc/advanced-functions-and-pre-calculus/eb153bf1-answer-solution2a.png)
        b.  ![Number line; segment from -infty to 2, 3 to infty; solid dot at 3, open dot at -2](../../../assets/cemc/advanced-functions-and-pre-calculus/e0ebbf89-answer-solution2b.png)
        c.  ![Number line; segment from 6 to 10, solid dot at 6, solid dot at 10](../../../assets/cemc/advanced-functions-and-pre-calculus/13107aee-answer-solution2c.png)

    3.  <!-- -->

        a.  $\{ x \mid x \in \mathbb{R} \}$
        b.  $\{ y \mid y \geq -1, y \in \mathbb{R} \}$
        c.  Increasing on $(2, \infty)$; decreasing on $(-\infty, 2)$
        d.  $( -\infty, 0] \cup [3, \infty)$

    4.  <!-- -->

        a.  No minima; maximum at $(6, 98)$
        b.  $x$-intercepts at $x = -1, 13$; $y$-intercept is $26$
        c.  $x \in \left( -\infty, -1 \right] \cup \left[ 13, \infty \right)$
        d.  $x \in ( -\infty, 6)$

    5.  <!-- -->

        a.  $x = -2, 1, 4$
        b.  $(-\infty, -2) \cup (0, 4)$
        c.  $(-\infty, -2] \cup [1, 4]$
        d.  $(-1.1, 1)$

    6.  <!-- -->

        a.  ![Parabola opening up, roots at x=-3, 5, vertex at (1, -32)](../../../assets/cemc/advanced-functions-and-pre-calculus/e7ea5675-answer-solution6a.png)
        b.  $x \in (-3, 5)$

    7.  <!-- -->

        a.  ![Parabola opening down, roots at -2, 5/2; vertex at (1/4, 81/8)](../../../assets/cemc/advanced-functions-and-pre-calculus/8f28085d-answer7a.png)
        b.  $x \in \left( -\infty, -2 \right) \cup \left( \frac{5}{2}, \infty \right)$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  In inequality notation, the interval is $-3 \leq x \lt 4$. Representing "$\leq$" with a solid dot and "$\lt$" with an open dot on the number line gives ![Segment from -3 to 4, solid dot at -3, open dot at 4](../../../assets/cemc/advanced-functions-and-pre-calculus/eb153bf1-answer-solution2a.png)
        b.  In inequality notation, the intervals are $x \lt 2$ or $x \geq 3$. Representing "$\lt$" and "$\geq$" with an open dot and solid dot on the number line, respectively, gives ![Number line; segment from -infty to 2, 3 to infty; solid dot at 3, open dot at -2](../../../assets/cemc/advanced-functions-and-pre-calculus/e0ebbf89-answer-solution2b.png)
        c.  Using a simpler notation, the interval can be written $6 \leq x \leq 10$. Representing "$\leq$" and "$\geq$" with solid dots on the number line gives ![Segment from 6 to 10, solid dot at 6, 10](../../../assets/cemc/advanced-functions-and-pre-calculus/13107aee-answer-solution2c.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Completing the square on the equation,

            $$
            \begin{align*} y &= -2x^2 + 24x + 26 \\ &= -2(x^2 - 12x) + 26 \\ &= -2(x^2 - 12x + 36 - 36) + 26 \\ &= -2(x^2 - 12x + 36) + 72 + 26 \\ &= -2(x - 6)^2 + 98 \end{align*}
            $$

            Therefore, the vertex is $(6, 98)$. Since the leading coefficient is negative, the function is a parabola that opens down and the vertex is a maximum. There is no minimum value.

        b.  Setting the equation equal to $0$ and factoring,

            $$
            \begin{align*} 0 &= -2x^2 + 24x + 26 \\ &= -2(x^2 - 12x + 13) \\ &= -2(x - 13)(x + 1) \end{align*}
            $$

            Therefore, the $x$-intercepts are $-1, 13$. Substituting $x = 0$ into the equation gives $y = 26$; hence the $y$-intercept is $26$.

        c.  ![Parabola opening down, zeros -1, 13, vertex (6, 98)](../../../assets/cemc/advanced-functions-and-pre-calculus/0881015f-solution4c.png)From part a and part b, we can sketch the graph of $y = -2(x - 13)(x + 1)$. By inspection, the intervals where $y \leq 0$ are $x \in \left( -\infty, -1 \right] \cup \left[ 13, \infty \right)$.

        d.  By inspection from the graph in part c, the graph of $y$ increases to the left of the vertex, in the interval $(-\infty, 6)$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  From the equation, we see the zeros are at $x = -3$ and $x = 5$. The $x$-coordinate of the vertex is the midpoint of the zeros, giving $x = 1$. Substituting this into the equation, the coordinates of the vertex are $(1, -32)$. Using these three points gives the graph shown.\
            ![Parabola with zeros x=-3, 5; vertex (1, -32); opens up](../../../assets/cemc/advanced-functions-and-pre-calculus/e7ea5675-answer-solution6a.png)
        b.  Graphically, the inequality is looking for the intervals where the graph lies below the $x$-axis. From the graph in part a, we see that the graph lies below the $x$-axis between $x = -3$ and $x = 5$. Therefore, the solution is $x \in (-3, 5)$.

    7.  There is no solution provided for this question.
