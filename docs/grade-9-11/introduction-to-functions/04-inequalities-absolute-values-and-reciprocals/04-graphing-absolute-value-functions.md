---
title: "Lesson 4: Graphing Absolute Value Functions"
source: "https://courseware.cemc.uwaterloo.ca/44/154/assignments/1198"
course: "Introduction to Functions"
---

# Lesson 4: Graphing Absolute Value Functions

## Let's Start Thinking

### Graphing Absolute Value Functions

Previously, we were introduced to graphing reciprocals of linear and quadratic functions.

We saw, for instance, that we could use the graph of $g(x) = 2x - 3$, shown here, to determine the graph of the reciprocal of $g(x)$, $f(x) = \dfrac{1}{2x - 3}$.

![The zero of g of x corresponds with the vertical asymptote of f of x. There are also invariant points where y equals 1 or negative 1.](../../../assets/cemc/introduction-to-functions/cd03db9e-Introduction-2.svg)

You may recall that we started with the graph of $g(x)$ and took the reciprocal of several $y$-values to produce the graph of $f(x)$.

A similar method will be used to graph the absolute value of linear functions and the absolute value of quadratic functions.

!!! abstract "Lesson goals"

    <!-- -->

    -   Evaluate the absolute value of a number.
    -   Graph absolute value functions of the form $f(x)=a \lvert b(x - h)\rvert+k$ using transformations.
    -   Graph the absolute value of a linear function.
    -   Graph the absolute value of a quadratic function.

### Try This

Vishal commutes to work each day. He finds that his commute time varies dramatically from day to day depending on the time of day that he leaves, traffic conditions, weather, etc. Vishal's morning commute times, in minutes, are shown for a 10-day period.

<!-- -->

-   $38$
-   $32$
-   $48$
-   $33$
-   $34$
-   $61$
-   $37$
-   $35$
-   $59$
-   $43$

Vishal has calculated that his mean commute time is $42$ minutes, but he wonders by how much, on average, his commute times differ from his mean commute time. Determine such a measure for Vishal.

!!! info ""

    Recall

    The mean of a set of numbers is one measure of central tendency. Often referred to as the average, it is calculated by dividing the sum of the data points by the number of data points.

## The Absolute Value Function

### The Absolute Value of a Number

!!! info ""

    Recall

    The absolute value of a number is the number's distance from $0$ along the real number line; it is the number with the sign ignored.

    For example, the absolute value of $3$ is $3$; the absolute value of $-1.4$ is $1.4$; and the absolute value of $0$ is $0$.

### Explore This 1

#### Question

Can you determine an expression for the distance between points on a number line?

#### Example 1

![A number line has points A and B on it. Point A is located at value 1 while point B lies at value 5.](../../../assets/cemc/introduction-to-functions/2507a288-ET1-Example1.png)

The distance between $A$ and $B$ is $4$.

#### Example 2

![A number line has points A and B on it. Point A is located at value 1 while point B lies at value 3.](../../../assets/cemc/introduction-to-functions/f9830be6-ET1-Example2.png)

The distance between $A$ and $B$ is $2$.

#### Example 3

![A number line has points A and B on it. Point A is located at value 1 while point B lies at value 0.](../../../assets/cemc/introduction-to-functions/ca00d87b-ET1-Example3.png)

The distance between $A$ and $B$ is $1$.

#### Example 4

![A number line has points A and B on it. Point A is located at value 1 while point B lies at value negative 2.5.](../../../assets/cemc/introduction-to-functions/d00ec43d-ET1-Example4.png)

The distance between $A$ and $B$ is $3.5$.

#### Example 5

![A number line has points A and B on it. Point A is located at value 1 while point B lies at value negative 5.](../../../assets/cemc/introduction-to-functions/c903df15-ET1-Example5.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

The distance between $A$ and $B$ is $6$.

#### Interactive Version

[Distance Between Two Points on a Number Line](https://www.geogebra.org/m/dhteqayn)

### Explore This 1 Summary

In Explore This 1, you may have noticed that the distance between two numbers

<!-- -->

-   is always positive, and
-   is the absolute value of the difference between the two numbers.

### Absolute Value Notation

The absolute value of a number is used frequently in mathematics. As a result, notation has been developed. To indicate the absolute value of a number, write the number between two vertical bars, refered to as "absolute value bars." For example,

<!-- -->

-   the absolute value of $3$ is $\lvert3 \rvert = 3$,
-   the absolute value of $-1.4$ is $|{-1.4}|=1.4$, and
-   the absolute value of $0$ is $\vert 0 \rvert = 0$.

!!! info ""

    In terms of order of operations, absolute value bars are on the same level as brackets.

### Example 1

!!! info ""

    Evaluate.

    <!-- -->

    a.  $3 \lvert 5-2(3) \rvert +2$
    b.  $-2 \lvert -5-6 \rvert + \lvert 4-1 \rvert$
    c.  $6 \big\lvert 5-\lvert-8\rvert \big\rvert$

#### Solution — Part A

Evaluate $3| 5-2(3)| +2$

The correct order of operations requires that we evaluate $5-2(3)$ first:

$\begin{aligned} 3 \lvert 5-2(3) \rvert +2 &= 3 \lvert -1 \rvert +2\\ &=3(1)+2\\ &=5 \end{aligned}$

#### Solution — Part B

Evaluate $-2|{-5}-6|+|4-1|$

The correct order of operations requires that we evaluate $-5-6$ and $4-1$ first:

$\begin{aligned} -2 \lvert {-5}-6 \rvert + \lvert 4-1 \rvert &= -2 \lvert -11 \rvert + \lvert 3 \rvert\\ &= -2(11)+3\\ &= -22+3\\ &=-19 \end{aligned}$

#### Solution — Part C

Evaluate $6 \big\lvert 5- \lvert-8\rvert \big\rvert$

The correct order of operations requires that we evaluate $\lvert{-8}\rvert$ first:

$\begin{aligned} 6 \big\lvert 5- \lvert-8\rvert \big\rvert &= 6 \lvert 5-8\rvert\\ &= 6 \lvert -3\rvert \\ &= 6 (3)\\ &= 18 \end{aligned}$

!!! info ""

    Did You Know?

    Pairs of vertical bars are used in several different contexts in mathematics, often denoting something related to the size of the input.

    <!-- -->

    -   For real numbers, $|x|$ represents the absolute value of the real number $x$.
    -   For vectors, $|\vec{v}|$ represents the magnitude of vector $\vec{v}$.
    -   For complex numbers, $|z|$ represents the modulus (or magnitude) of complex number $z$.
    -   For sets, $|A|$ represents the number of elements of the set $A$.
    -   For matrices, $|A|$ represents the determinant of matrix $A$.

### Check Your Understanding 1

#### Question

Evaluate $\lvert -7 + 4 \rvert - 5 \lvert 2(-6) - 2 \rvert - \lvert -7 -5(-5) \rvert$.

??? success "Answer"

    $-85$

    **Feedback**

    The correct order of operations must be used:

    $\begin{aligned} \lvert -7 + 4 \rvert - 5 \lvert 2(-6) - 2 \rvert - \lvert -7 -5(-5) \rvert &= \lvert -3 \rvert - 5 \lvert -14 \rvert - \lvert 18 \rvert \\ &= 3 -5(14) -18 \\ &= -85 \end{aligned}$

### Try This Revisited

Let's return to the Try This problem presented at the beginning of this lesson:

!!! info ""

    Vishal commutes to work each day. He finds that his commute time varies dramatically from day to day depending on the time of day that he leaves, traffic conditions, weather, etc. Vishal's morning commute times, in minutes, are shown for a 10-day period.

    <!-- -->

    -   $38$
    -   $32$
    -   $48$
    -   $33$
    -   $34$
    -   $61$
    -   $37$
    -   $35$
    -   $59$
    -   $43$

    Vishal has calculated that his mean commute time is $42$ minutes, but he wonders by how much, on average, his commute times differ from his mean commute time. Determine such a measure for Vishal.

??? success "Solution"

    Let $x$ represent Vishal's commute time. We begin by verifying Vishal's mean commute time.

    Recall that the mean of a set of numbers, $\bar{x}$, is calculated by adding all of the values and dividing by the number of data points:

    $\begin{aligned} \bar{x} &= \dfrac{38 +32 +48 +33 +34+ 61 +37 +35 +59 +43}{10} \\ &= \dfrac{420}{10} \\ &= 42 \end{aligned}$

    Vishal would like to know how long, on average, his commute times deviate (or vary) from the mean. The table shows the deviation of each data point from the mean.

    | $x$ | $x-\bar{x}$ |
    | --- | --- |
    | $38$ | $-4$ |
    | $32$ | $-10$ |
    | $48$ | $6$ |
    | $33$ | $-9$ |
    | $34$ | $-8$ |
    | $61$ | $19$ |
    | $37$ | $-5$ |
    | $35$ | $-7$ |
    | $59$ | $17$ |
    | $43$ | $1$ |

    Since the table shows how far each data point deviates from the mean ($x-\bar{x}$ is the difference between each data point and the mean), it seems reasonable to determine the average of these numbers: Vishal would like to know, on average, how much his commute times differ from the mean commute time.

    However, if you determine the sum of all of the values of $x-\bar{x}$, you will find that the sum is $0$, so that the mean of these deviations will also be $0$. It turns out that this occurs for any data set!

    The problem is that the positive and negative values of $x-\bar{x}$ cancel out when they are added together. However, Vishal is only interested in how much his commute times vary from the mean commute time, and not whether the times are above or below his mean commute time. Thus, he is actually interested in the mean of the absolute value of the deviations:

    | $x$ | $x-\bar{x}$ | $\vert x-\bar{x}\vert $ |
    | --- | --- | --- |
    | $38$ | $-4$ | $4$ |
    | $32$ | $-10$ | $10$ |
    | $48$ | $6$ | $6$ |
    | $33$ | $-9$ | $9$ |
    | $34$ | $-8$ | $8$ |
    | $61$ | $19$ | $19$ |
    | $37$ | $-5$ | $5$ |
    | $35$ | $-7$ | $7$ |
    | $59$ | $17$ | $17$ |
    | $43$ | $1$ | $1$ |

    The average of the absolute value of the deviations from the mean is:

    $\dfrac{4+10+6+9+8+19+5+7+17+1}{10}=8.6$

    Thus, Vishal's commute times have an average absolute deviation from the mean of $8.6$ minutes. This measure is known as the mean deviation.

    !!! info ""

        Did You Know?

        The mean deviation, as calculated in the Try This Revisited, is one measure of spread of a data set, a measure that quantifies if the data is tightly clustered around the mean or widely spread around the mean. A more common measure of spread is called the standard deviation. It is based on $(x-\bar{x})^2$ rather than $|x-\bar{x}|$, both of which create a list of non-negative numbers.

### Piecewise Definition of $f(x)=|x|$

Let's see if we can define the absolute value function in a more precise way than we have so far.

First, we need to talk a bit about piecewise functions.

!!! info ""

    A piecewise function is a function defined by several subfunctions, each of which apply on a certain interval within the domain of the function.

Consider for example, the function $f(x)$,

$f(x)=\left\{ \begin{array} {ll} -4 &\text{for } x\leq 0 \\ 2x-4 &\text{for } 0\lt x\lt 3 \\ 2 &\text{for } x \ge3 \end{array} \right.$

This piecewise function is defined by three sub-functions, each of which apply on different intervals within the domain of $f$.

We will refer to the inequalities that define the intervals as conditions.

e.g., the first condition is $x \le 0$

For $x \le 0$, $f(x) = -4$. So part of the graph of $f(x)$ is as shown.

![](../../../assets/cemc/introduction-to-functions/7a3d57df-Piecewise1-1.svg)

The next section of the graph runs from $0$ to $3$ and is the linear function $y = 2x - 4$.

![](../../../assets/cemc/introduction-to-functions/bdd4ee0f-Piecewise1-2.svg)

The third section of the graph is the horizontal line $y = 2$ drawn for $x \ge 3$.

![](../../../assets/cemc/introduction-to-functions/bcf101e0-Piecewise1-3.svg)

We can define the absolute value function as a piecewise function.

The absolute value function

<!-- -->

-   leaves non-negative inputs the same, and
-   changes negative inputs into positive values.

So the absolute value is a piecewise function defined differently for non-negative and negative $x$-values.

If $x \ge 0$, then we can just drop the absolute value bars, $\lvert x \rvert = x$.

If $x \lt 0$, we need to change the sign without changing the number itself. We do this by multiplying by $-1$.

As a result,

<!-- -->

-   $x \ge 0 \implies \lvert x \rvert =x$, and
-   $x\lt 0 \implies \lvert x \rvert =-x$

Thus, we have this formal definition of the $\lvert x \rvert$.

!!! info ""

    For $x \in \mathbb{R}$,

    $\lvert x \rvert =\left\{ \begin{array} {ll} x &\text{for } x\geq 0 \\ -x &\text{for } x\lt 0 \\ \end{array} \right.$

Now, we can graph the absolute value function.

The graph of $y=f(x)= \lvert x \rvert$ has two sections, $y = x$ for $x \ge 0$ and $y = -x$ for negative $x$-values.

![](../../../assets/cemc/introduction-to-functions/cf4d9dde-AbsoluteValue.svg)

As we maybe would have predicted, there are no negative $y$-values on the graph.

That makes sense since the absolute value changes any negative inputs into positive values.

To wrap this section up, lets determine the domain and range.

All $x$-values can be used as inputs into the absolute value function.

Thus,

<!-- -->

-   $D=\{x \mid x \in \mathbb{R}\}$ or $D=\mathbb{R}$
-   $R=\{y\in \mathbb{R}\mid y\ge 0\}$

## Transformation of $f(x) = |x|$

### Transformations of Functions

In a previous lesson, we have seen that the graph of $y=af[b(x-h)]+k$ is a transformation of the graph of $y=f(x)$. The roles of $a$, $b$, $h$, and $k$ (with $a,b \ne 0$) are:

<table> <thead> <tr> <th>&#92;(a&#92;)</th> <th>&#92;(b&#92;)</th> <th>&#92;(h&#92;)</th> <th>&#92;(k&#92;)</th> </tr> </thead> <tbody> <tr> <td>Reflection in &#92;(x&#92;)-axis and/or Vertical Stretch or Compression</td> <td>Reflection in &#92;(y&#92;)-axis and/or Horizontal Stretch or Compression</td> <td>Horizontal Translation</td> <td>Vertical Translation</td> </tr> <tr> <td> <ul> <li>Reflection in &#92;(x&#92;)-axis if &#92;(a &#92;lt 0&#92;)</li> <li>Vertical stretch if &#92;(a &#92;gt 1&#92;) or &#92;(a &#92;lt -1&#92;)<br> (i.e., &#92;(&#92;lvert a &#92;rvert &#92;gt 1&#92;))</li> <li>Vertical compression if &#92;(-1 &#92;lt a &#92;lt 1&#92;)<br> (i.e., &#92;(&#92;lvert a &#92;rvert &#92;lt 1&#92;))</li> </ul> </td> <td> <ul> <li>Reflection in &#92;(y&#92;)-axis if &#92;(b &#92;lt 0&#92;)</li> <li>Horizontal stretch if &#92;(-1 &#92;lt b &#92;lt 1&#92;)<br> (i.e., &#92;(&#92;lvert b &#92;rvert &#92;lt 1&#92;))</li> <li>Horizontal compression if &#92;(b &#92;gt 1&#92;) or &#92;(b &#92;lt -1&#92;)<br> (i.e., &#92;(&#92;lvert b &#92;rvert &#92;gt 1&#92;))</li> </ul> </td> <td> <ul> <li>Translation right if &#92;(h &#92;gt 0&#92;)</li> <li>Translation left if &#92;(h &#92;lt 0&#92;)</li> </ul> </td> <td> <ul> <li>Translation up if &#92;(k &#92;gt 0&#92;)</li> <li>Translation down if &#92;(k &#92;lt 0&#92;)</li> </ul> </td> </tr> </tbody> </table>

Remember these details:

<!-- -->

-   The order in which the transformations are applied is important.
-   When the function is written in the form $af[b(x-h)]+k$ (specifically, when $b$ is common factored inside the function), then stretches/compressions/reflections need to be applied before translations, both vertically and horizontally.
-   At times, algebraic simplification allows for fewer transformations to be applied.

There are three common ways to choose the order in which transformations are applied to graph $y=af[b(x-h)]+k$:

<!-- -->

1.  Apply all reflections/stretches/compressions first (both horizontal and vertical) followed by translations.
2.  Apply horizontal transformations first, then the vertical transformations. In both cases, reflections/stretches/compressions are applied first, followed by translations.
3.  Apply the transformations associated with $a, b, h$ and $k$ in that order (working from left to right in the equation).

This list is not exhaustive; when graphing $y=af[b(x-h)]+k$, any order that ensures that reflections and stretches/compressions precede the corresponding (horizontal or vertical) translation is valid.

In the examples that follow, all reflections/stretches/compressions will be applied first, followed by translations (option 1 above).

### Example 2

!!! info ""

    List the transformations, in a correct order, that are required to map $f(x)=|x|$ onto each function.

    <!-- -->

    a.  $g(x)=-2|x-4|+7$
    b.  $h(x)=\dfrac{1}{6} \Big\lvert {-3x} -12 \Big\rvert$

#### Solution — Part A

Notice that $g(x)=-2 \lvert x-4 \rvert+7=-2f(x-4)+7$ since $f(x)=|x|$.

In terms of $af[b(x-h)]+k$, we have:

<!-- -->

-   $a=-2$,
-   $h=4$, and
-   $k=7$.

Thus, an order of transformations that maps $f(x)$ onto $g(x)$ is:

<!-- -->

1.  Reflection in the $x$-axis (since $a$ is negative).
2.  Vertical stretch by a factor of $2$ (since $|a|=2$).
3.  Translation $4$ right (since $h=4$).
4.  Translation $7$ up (since $k=7$).

Multiple orders are possible. In this example, as long as the reflection in the $x$-axis and the vertical stretch are applied before the vertical translation, the order is correct.

#### Solution — Part B

Notice that $h(x)=\dfrac{1}{6} \Big\lvert -3x-12 \Big\rvert =\dfrac{1}{6}f(-3x-12)=\dfrac{1}{6}f[-3(x+4)]$.

In terms of $af[b(x-h)]+k$, we have:

<!-- -->

-   $a=\dfrac{1}{6}$
-   $b=-3$, and
-   $h=-4$.

Thus, an order of transformations that maps $f(x)$ onto $h(x)$ is:

<!-- -->

1.  Vertical compression by a factor of $6$ (since $a=\dfrac{1}{6}$). This can also be called a vertical stretch by a factor of $\dfrac{1}{6}$.
2.  Reflection in the $y$-axis (since $b$ is negative).
3.  Horizontal compression by a factor of $3$ (since $\lvert b \rvert =3$).
4.  Translation $4$ left (since $h=-4$).

#### Alternate Solution — Part B

This alternate solution, which is more efficient, makes use of the fact that $\lvert ab \rvert =\lvert a \rvert \lvert b \rvert$. After the alternate solution, we will make some comments about the statement $\lvert ab \rvert=\lvert a \rvert \lvert b\rvert$.

The function $h(x)$ can be rewritten as

$\begin{aligned} h(x)&=\dfrac{1}{6} \Big\lvert {-3x}-12 \Big\rvert\\ &=\dfrac{1}{6} \Big\lvert {-3}(x+4) \Big\rvert \\ &=\dfrac{1}{6} \Big\lvert {-3} \Big\rvert \Big\lvert x+4 \Big\rvert\\ &=\dfrac{1}{6}(3) \lvert x+4 \rvert\\ &=\dfrac{1}{2} \lvert x+4 \rvert\\ \end{aligned}$

Then, these transformations also map $f(x)$ onto $h(x)$:

<!-- -->

1.  Vertical compression by a factor of $2$ (or: Vertical stretch by a factor of $\dfrac{1}{2}$.)
2.  Translation $4$ left.

This alternate solution uses the fact that $\lvert ab \rvert= \lvert a \rvert \lvert b\rvert$. We can understand that this fact is true as follows:

<!-- -->

-   To calculate the left side, $\lvert ab \rvert$, we first find the product of $a$ and $b$ and then make that result non-negative.
-   To calculate the right side, we first make make both numbers non-negative and then find the product.
-   Both calculations will yield the same result — the non-negative product of $a$ and $b$.

This is not a formal proof; the formal proof uses the definition of the absolute value function and three cases: $a$ and $b$ both non-negative; $a$ and $b$ both negative; exactly one of $a$ and $b$ negative.

#### Comparing 'Solution — Part B' and 'Alternate Solution — Part B'

According to 'Solution — Part B', an ordered list of four transformations maps $y=f(x)$ onto $y=h(x)$.

According to 'Alternate Solution — Part B' a different ordered list of only two transformations also maps $y=f(x)$ onto $y= h(x)$.

Algebraically simplifying $h(x)$ can lead to fewer transformations (so the Alternate Solution is the preferred solution). There were fewer transformations because:

<!-- -->

-   the horizontal and vertical stretches/compressions could be combined into one vertical compression; and,
-   the reflection in the $y$-axis no longer occurred.

Since $f(x)=\lvert x \rvert$ is symmetric about the $y$-axis, a reflection in the $y$-axis never needs to be applied. Algebraically, $f(-x)=\lvert -x \rvert = \lvert -1 \rvert \lvert x \rvert=\lvert x \rvert = f(x)$.

!!! info ""

    Did You Know?

    Functions for which $f(x)=f(-x)$ for all $x$ are known as even functions. Thus, $f(x)=\lvert x \rvert$ is an even function.

### Check Your Understanding 2

Consider the following transformations when identifying a solution.

<!-- -->

-   Reflection in the $x$-axis.
-   Reflection in the $y$-axis.
-   Horizontal stretch or compression. If so, by what factor?
-   Vertical stretch or compression. If so, by what factor?
-   Horizontal translation left or right. If so, by how many units?
-   Vertical translation up or down. If so, by how many units?

#### Question — Version 1

Identify the transformations that map $f(x)=|x|$ onto $h(x)=-\dfrac{1}{3} \lvert x+1 \rvert -2$.

#### Answer — Version 1

![A graph of the original function f of x and the transformed function g of x.](../../../assets/cemc/introduction-to-functions/3a114566-CYU2-Version1-Graph.png)

![The solid purple line on the graph represents the original function f of x.](../../../assets/cemc/introduction-to-functions/1d45919c-CYU2-Line-OrignalFunction.png)$f(x) = \lvert x \rvert$

![The dashed blue line on the graph represents the transformed function h of x.](../../../assets/cemc/introduction-to-functions/e2ee76f6-CYU2-Line-TransformedFunction.png)$h(x) = - \dfrac{1}{3} \lvert x + 1 \rvert -2$

One possible solution is given below:

<!-- -->

-   Reflection in the $x$-axis.
-   Vertical compression by a factor of $3$.
-   Horizontal translation left by $1$ unit.
-   Vertical translation down by $2$ units.

#### Question — Version 2

Identify the transformations that map $f(x)=|x|$ onto $h(x)= 3 \lvert x-3 \rvert -2$.

#### Answer — Version 2

![A graph of the original function f of x and the transformed function g of x.](../../../assets/cemc/introduction-to-functions/43bfeb57-CYU2-Version2-Graph.png)

![The solid purple line on the graph represents the original function f of x.](../../../assets/cemc/introduction-to-functions/1d45919c-CYU2-Line-OrignalFunction.png)$f(x)=|x|$

![The dashed blue line on the graph represents the transformed function h of x.](../../../assets/cemc/introduction-to-functions/e2ee76f6-CYU2-Line-TransformedFunction.png)$h(x)= 3 \lvert x-3 \rvert -2$

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

One possible solution is given below:

<!-- -->

-   Vertical stretch by a factor of $3$.
-   Horizontal translation right by $3$ units.
-   Vertical translation down by $2$ units.

#### Interactive Version

[Translations of Absolute Value Functions](https://www.geogebra.org/m/euq4jcks)

### Example 3

!!! info ""

    Graph $y=f(x)$ where $f(x)=-\dfrac{1}{3} \lvert 9(x-4) \rvert +5$.

??? success "Solution"

    First, recall that the graph of the base function, $y= \lvert x \rvert$, is as shown:

    ![The points (negative 1, 1), (0, 0), and (1, 1) are highlighted.](../../../assets/cemc/introduction-to-functions/0a03d34d-Example3-1.svg)

    Next, notice that the function $f(x)$ can be simplified:

    $\begin{aligned} f(x) &= -\dfrac{1}{3} \lvert 9(x-4) \rvert +5\\ &= -\dfrac{1}{3}\lvert9 \rvert \lvert x-4 \rvert +5\\ &= -\dfrac{1}{3} (9) \lvert x-4 \rvert +5\\ &= -3\lvert x-4 \rvert +5 \end{aligned}$

    A set of transformations that map $y= \lvert x \rvert$ onto $y=-3 \lvert x-4 \rvert +5$ are:

    <!-- -->

    1.  Reflection in the $x$-axis.
    2.  Vertical stretch by a factor of $3$.
    3.  Translation $4$ right.
    4.  Translation $5$ up.

    These transformations can be applied point by point to the graph of $y= \lvert x \rvert$.

    The points $(-1,1)$, $(0,0)$, and $(1,1)$ are on the graph of $y= \lvert x \rvert$. We will apply the transformations to each of these points. The point $(0,0)$ is chosen since, as the minimum of the absolute value function, it is a key point on the graph. The points $(-1,1)$ and $(1,1)$are chosen so that we use one point on each side of the minimum.

    The chart shows where these points map to under each transformation:

    | Transformation | $(-1,1)$ | $(0,0)$ | $(1,1)$ |
    | --- | --- | --- | --- |
    | Reflection in the $x$-axis | $(-1,-1)$ | $(0,0)$ | $(1,-1)$ |
    | Vertical stretch by a factor of $3$ | $(-1,-3)$ | $(0,0)$ | $(1,-3)$ |
    | Translation $4$ right | $(3,-3)$ | $(4,0)$ | $(5,-3)$ |
    | Translation $5$ up | $(3,2)$ | $(4,5)$ | $(5,2)$ |

    Thus, the graph of $y=f(x)$ where $f(x)=-\dfrac{1}{3} \lvert 9(x-4) \rvert +5$ is:

    ![The graph of y equals f of x is shown with point (3, 2), (4, 5), and (5, 2) highlighted.](../../../assets/cemc/introduction-to-functions/6d668542-Example3-2.svg)

### Check Your Understanding 3

#### Question — Version 1

A set of translations that would map $f(x)=|x|$ onto $h(x)=-\dfrac{1}{6}|x-2|-5$ is listed below.

Place the transformations in a correct order.

<!-- -->

-   Vertical translation $5$ units down.
-   Horizontal translation $2$ units right.
-   Reflection in the $x$-axis.
-   Vertical compression by a factor of $6 .$

#### Answer — Version 1

<!-- -->

1.  Reflection in the $x$-axis.
2.  Vertical compression by a factor of $6 .$
3.  Horizontal translation $2$ units right.
4.  Vertical translation $5$ units down.

#### Feedback — Version 1

One possible transformation order is given. As long as any vertical translations follow all vertical compressions, vertical stretches, or reflections in the $x$-axis, and any horizontal translations follow all horizontal stretches, horizontal compressions, and reflections in the $y$-axis, the order is valid.

#### Question — Version 2

A set of translations that would map $f(x)=|x|$ onto $h(x)=6\left|\dfrac{1}{7}(x+3)\right|$ is listed below.

Place the transformations in a correct order.

<!-- -->

-   Horizontal translation $3$ units right.
-   Vertical stretch by a factor of $6$.
-   Horizontal stretch by a factor of $7$.

#### Answer — Version 2

<!-- -->

1.  Vertical stretch by a factor of $6$.
2.  Horizontal stretch by a factor of $7$.
3.  Horizontal translation $3$ units right.

#### Feedback — Version 2

One possible transformation order is given. As long as any vertical translations follow all vertical compressions, vertical stretches, or reflections in the $x$-axis, and any horizontal translations follow all horizontal stretches, horizontal compressions, and reflections in the $y$-axis, the order is valid.

#### Interactive Version

[Order of Transformations](https://www.geogebra.org/m/pgbtqd2s)

### Check Your Understanding 4

#### Question — Version 1

Select a set of transformations from the list below, in a correct order, that would map $f(x)=|x|$ onto $h(x)=2|x-2|+5$.

<!-- -->

-   Horizontal compression by a factor of $8$.
-   Reflection in the $x$-axis.
-   Vertical stretch by a factor of $\dfrac{1}{2}$.
-   Horizontal translation $2$ units left.
-   Reflection in the $y$-axis.
-   Vertical translation $5$ units down.
-   Hortical stretch by a factor of $\dfrac{1}{8}$.
-   Horizontal translation $2$ units right.
-   Vertical translation $5$ units up.
-   Vertical stretch by a factor of $2$.

#### Answer — Version 1

One solution is

<!-- -->

1.  Vertical stretch by a factor of $2$.
2.  Horizontal translation $2$ units right.
3.  Vertical translation $5$ units up.

#### Feedback — Version 1

![](../../../assets/cemc/introduction-to-functions/c552bbda-CYU4-Version1-Answer.png)

A vertical stretch by a factor of $2$ is equivalent to vertical compression by a factor of $\dfrac{1}{2}$. So these steps are interchangeable in your solution.

#### Question — Version 2

Select a set of transformations from the list below, in a correct order, that would map $f(x)=|x|$ onto $h(x)=-\dfrac{1}{4}|8x|-5$.

<!-- -->

-   Reflection in the $y$-axis.
-   Vertical translation $5$ units up.
-   Vertical compression by a factor of $\dfrac{1}{4}$.
-   Reflection in the $x$-axis.
-   Vertical translation $5$ units down.
-   Horizontal compression by a factor of $8$
-   Horizontal translation $1$ unit right.
-   Horizontal translation $1$ unit left.
-   Vertical stretch by a factor of $2$.
-   Hortical stretch by a factor of $\dfrac{1}{8}$.
-   Vertical stretch by a factor of $\dfrac{1}{4}$.

#### Answer — Version 2

One solution is

<!-- -->

1.  Reflection in the $x$-axis.
2.  Vertical stretch by a factor of $4$.
3.  Hortical compression by a factor of $8$.
4.  Vertical translation $5$ units down.

#### Feedback — Version 2

![](../../../assets/cemc/introduction-to-functions/ed2df386-CYU4-Version2-Answer.png)

A vertical stretch by a factor of $4$ is equivalent to a vertical compression by a factor of $\dfrac{1}{4}$, so these steps are interchangeable in your solution.

A horizontal stretch by a factor of $\dfrac{1}{8}$ is equivalent to a horizontal compression by a factor of $8$, so these steps are interchangeable in your solution.

#### Interactive Version

[Transforming Absolute Value Functions](https://www.geogebra.org/m/u7ctpjgd)

### Check Your Understanding 5

#### Question

Algebraically simplify $g(x)= \dfrac{1}{2} \left| -\dfrac{1}{3}x - \dfrac{1}{3} \right| +2$ to reduce the number of transformations required to map $f(x)=|x|$ onto $g(x)= \dfrac{1}{2} \left| -\dfrac{1}{3}x - \dfrac{1}{3} \right| +2$.

??? success "Answer"

    $g(x) = \dfrac{1}{6} \left|x + 1 \right| +2$

    **Feedback**

    To determine the simpified form, factor the expression inside the absolute value sign, use the fact that $\lvert ab \lvert = \lvert a \rvert \times \lvert b \rvert$.

    $\begin{aligned} g(x) &= \dfrac{1}{2} \left| -\dfrac{1}{3} - \dfrac{1}{3} \right| +2 \\ &= \dfrac{1}{2} \left| -\dfrac{1}{3}(x+1) \right| +2 \\ &=\dfrac{1}{2} \left| -\dfrac{1}{3}\right| \left|x+1\right| +2\\ &=\dfrac{1}{2}\left(\dfrac{1}{3}\right)\left| x+1 \right| +2 \\ &= \dfrac{1}{6}\left| x+1\right|+2 \end{aligned}$

## The Absolute Value of a Linear Function

Previously, we saw how to graph an absolute value function using transformations.

In this lesson part, we will look at a new way to graph the absolute value of a linear function.

### Example 4

!!! info ""

    Consider $f(x)= \lvert 2x+5 \rvert$.

    <!-- -->

    a.  Graph $y=2x+5$, the same function but without the absolute value.
    b.  Graph $y=f(x)=|2x+5|$ using the graph found in part a).
    c.  State the domain and range.
    d.  Express $f(x)$ as a piecewise function.

#### Solution — Part A

We start with by finding the graph of $y=2x+5$.

$y=2x+5$ is linear with

<!-- -->

-   $y$-intercept $5$, and
-   slope $2$.

When graphing, we will think of the slope as rise over run.

$\text{slope}=\dfrac{\text{rise}}{\text{run}} =\dfrac{2}{1}$

To graph, we first plot the $y$-intercept.

![The y intercept of f of x is the point (0, 5).](../../../assets/cemc/introduction-to-functions/a251af6b-Example4-1A.svg)

Then we find a second point on the line using the slope.

From the $y$-intercept, we rise by $2$ and run by $1$.

![Moving 2 units right and 1 unit up from the y-intercept we get another point (1, 7).](../../../assets/cemc/introduction-to-functions/e116a723-Example4-1B.svg)

So here is the graph of $y=2x+5$.

![A straight line is drawn passing through the point (0, 5) and (1, 7).](../../../assets/cemc/introduction-to-functions/34238c8a-Example4-2.svg)

#### Solution — Part B

Recall part b): Graph $y=f(x)=|2x+5|$.

Notice that the $y$-values of $y = f(x)= \lvert 2x+5 \rvert$ are the absolute values of the $y$-values of $y=2x+5$, the equation we graphed in part a).

!!! info ""

    Recall

    The absolute value of a number is the number's distance from $0$ along the real number line; it is the number with the sign ignored.

So for the area of the graph where $y$-values are non-negative, the absolute value of these $y$-values remain unchanged.

![](../../../assets/cemc/introduction-to-functions/9ebeb903-Example4-4.svg)

For example,

<!-- -->

-   $(1,7)$ is on $y=2x+5$ and since the $\lvert 7 \rvert = 7$, the point $(1,7)$ maps onto itself when graphing $y = f(x)= \lvert 2x+5 \rvert$.

    ![](../../../assets/cemc/introduction-to-functions/2a4e6be8-Example4-6.svg)

In this section of $y=2x+5$, all of the $y$-values are negative. Their absolute values will be the same numbers, but positive.

![When x is less than 5 over 2, the y-values of 2x plus 5 are negative. The absolute function makes these values positive.](../../../assets/cemc/introduction-to-functions/5df1779b-Example4-7.svg)

For example,

<!-- -->

-   $(-4,-3)$ maps to $(-4,3)$

    ![](../../../assets/cemc/introduction-to-functions/fcbd2c16-Example4-9.svg)

Similarly, all points on $y=2x+5$ with negative $y$-values are reflected in the $x$-axis to determine points on $y = f(x)$.

Therefore, the complete graph of $y = f(x)$ is this V-shaped graph.

![The function y equals that absolute value of open bracket 2x plus 5 close bracket where the bottom of the V is where the function hits the x-axis.](../../../assets/cemc/introduction-to-functions/b2603b8c-Example4-10.svg)

#### Solution — Part C

Recall part c): State the domain and range of $f(x)= \lvert 2x+5 \rvert$.

![](../../../assets/cemc/introduction-to-functions/0f5e97eb-Example4-11.svg)

Notice that $f(x)$ is defined for all real $x$.

Therefore, $D_f=\{x \mid x\in\mathbb{R}\}$ or $D_f=\mathbb{R}$.

The range is the set of all possible $y$-values. For $f(x)$, $y \ge 0$.

Therefore, $R_f=\{y \in \mathbb{R} \mid y\ge0\}$.

#### Solution — Part D

Recall part d): Express $f(x)$ as a piecewise function.

!!! info ""

    Recall

    For $x \in \mathbb{R}$,

    $\lvert x \rvert =\left\{ \begin{array} {ll} x &\text{for } x\geq 0 \\ -x &\text{for } x\lt 0 \\ \end{array} \right.$

![](../../../assets/cemc/introduction-to-functions/0f5e97eb-Example4-11.svg)

Applying this definition to $f(x)$,

$\begin{aligned} f(x) &=|2 x+5| \\ &=\left\{\begin{array} {ll}{2 x+5} & {\text { for } 2 x+5 \geq 0} \\ {-(2 x+5)} & {\text { for } 2 x+5 \lt 0} \end{array}\right. \end{aligned}$

Let's clean some things up here.

First off, we can simplify the second subfunction, $-(2x + 5) = -2x - 5$.

Therefore,

$\begin{aligned} f(x) &=|2 x+5| \\ &=\left\{\begin{array} {ll}{2 x+5} &{\text {for } 2 x+5 \geq 0} \\ {-(2 x+5)} &{\text {for } 2 x+5 \lt 0} \end{array}\right. \\ &=\left\{\begin{array} {ll}{2 x+5} & ~~{\text { for } 2 x+5 \geq 0} \\ {-2 x-5} & ~~{\text { for } 2 x+5 \lt 0} \end{array}\right. \end{aligned}$

We can also simplify both conditions, $2x + 5 \ge 0$ and $2x + 5 \lt 0$.

$\begin{aligned} 2 x+5 & \geq 0 \\ 2 x & \geq-5 \\ x & \geq-\frac{5}{2} \end{aligned}$

$\begin{aligned} 2 x+5 &\lt 0 \\ 2x \lt -5 \\x \lt -\frac{5}{2} \end{aligned}$

So we have rewritten our two conditions.\
They are now going to be replaced with $x \ge -\dfrac{5}{2}$ for the first condition, and the second condition will be $x \lt -\dfrac{5}{2}$.

So let's rewrite the piecewise definition of $f(x)$ using these two conditions.

Then we have that the $\lvert 2x + 5 \rvert$ has this piecewise definition.

$f(x) =|2 x+5| =\left\{ \begin{array} {ll} 2x+5 &\text{for } x\ge -\dfrac{5}{2} \\ -2x-5 &\text{for } x\lt -\dfrac{5}{2} \\ \end{array} \right.$

If we compare this to the graph, we see that the graph is comprised of two lines.

![](../../../assets/cemc/introduction-to-functions/0f5e97eb-Example4-11.svg)

One is $y = 2x + 5$, the first subfunction.

![](../../../assets/cemc/introduction-to-functions/20da83d3-Example4-12.svg)

The other is $y = -2x - 5$, the second sub function.

![](../../../assets/cemc/introduction-to-functions/31e4a2b1-Example4-13.svg)

Further, notice that the $x$-intercept, where the point of the V is, is $x = -\dfrac{5}{2}$, the same value that appears in the conditions in the piecewise definition.

![](../../../assets/cemc/introduction-to-functions/f145763d-Example4-14.svg)

### Summary

To graph $y= \lvert f(x) \rvert$:

<!-- -->

1.  Graph $y=f(x)$.
2.  Points on $y=f(x)$ whose $y$-values are non-negative remain the same when graphing $y= \lvert f(x) \rvert$.
3.  Points on $y=f(x)$ whose $y$-values are negative are reflected in the $x$-axis when graphing $y= \lvert f(x) \rvert$.

### Check Your Understanding 6

#### Question — Version 1

The graph of $y=2 x-1$ is shown.

Map the key points shown on the graph to $y=f(x)=|2 x-1|$.

![The points (negative 1.5, negative 4), (0.5, 0), and (2.5, 4) are highlighted on the graph of y equals 2x minus 1.](../../../assets/cemc/introduction-to-functions/ab8af925-CYU6-Version1-Question.png)

#### Answer — Version 1

$(-1.5, -4)$ on $y = 2x - 1$ maps to $(-1.5, 4)$ on $y = \lvert 2x -1 \rvert$.

$(0.5, 0)$ on $y = 2x - 1$ maps to $(0.5, 0)$ on $y = \lvert 2x -1 \rvert$.

$(2.5, 4)$ on $y = 2x - 1$ maps to $(2.5, 4)$ on $y = \lvert 2x -1 \rvert$.

#### Feedback — Version 1

![The points (negative 1.5, 4), (0.5, 0), and (2.5, 4) are highlighted on the graph of y equals the absolute value of open bracket 2x minus 1 close bracket.](../../../assets/cemc/introduction-to-functions/e0adfaac-CYU6-Version1-Answer.png)

Any point on $y=2 x-1$ whose $y$-value is $0$ or positive will also be on $f(x)=|2 x-1|$.

Any point on $y=2 x-1$ whose $y$-value is negative will be reflected in the $x$-axis.

#### Question — Version 2

The graph of $y= -\dfrac{1}{2}x-1$ is shown.

Map the key points shown on the graph to $y=f(x)= \left| -\dfrac{1}{2}x-1 \right|$.

![The points (negative 4, 1), (negative 2, 0), and (0, negative 1) are highlighted on the graph of y equals negative 1 over 2 times x minus 1.](../../../assets/cemc/introduction-to-functions/a1a4305b-CYU6-Version2-Question.png)

#### Answer — Version 2

$(-4, 1)$ on $y= -\dfrac{1}{2}x-1$ maps to $(-4, 1)$ on $y= \left| -\dfrac{1}{2}x-1 \right|$.

$(-2, 0)$ on $y= -\dfrac{1}{2}x-1$ maps to $(-2, 0)$ on $y= \left| -\dfrac{1}{2}x-1 \right|$.

$(0, -1)$ on $y= -\dfrac{1}{2}x-1$ maps to $(0, -1)$ on $y= \left| -\dfrac{1}{2}x-1 \right|$.

#### Feedback — Version 2

![The points (negative 4, 1), (negative 2, 0), and (0, negative 1) are highlighted on the graph of y equals the absolute value of open bracket negative 1 over 2 times x minus 1 close bracket.](../../../assets/cemc/introduction-to-functions/7f5a03c2-CYU6-Version2-Answer.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Any point on $y= -\dfrac{1}{2}x-1$ whose $y$-value is $0$ or positive will also be on $y= \left| -\dfrac{1}{2}x-1 \right|$.

Any point on $y= -\dfrac{1}{2}x-1$ whose $y$-value is negative will be reflected in the $x$-axis.

#### Interactive Version

[Graph Absolute Value of a Linear Function](https://www.geogebra.org/m/r6hpbzy7)

### Example 5

!!! info ""

    Express $f(x)= \lvert {-3x}+7 \rvert$ as a piecewise function.

??? success "Solution"

    !!! info ""

        Recall

        For $x \in \mathbb{R}$,

        $\lvert x \rvert =\left\{ \begin{array} {ll} x &\text{for } x\geq 0 \\ -x &\text{for } x\lt 0 \\ \end{array} \right.$

    Using the definition of the absolute value function:

    $\lvert {-3x} + 7 \rvert =\left\{ \begin{array} {ll} -3x+7 &\text{for } -3x+7\ge 0 \\ -(-3x+7) &\text{for } -3x+7\lt 0 \\ \end{array} \right.$

    Since $-(-3x+7)=3x-7$, we have:

    $\lvert {-3x} + 7 \rvert =\left\{ \begin{array} {ll} -3x+7 &\text{for } {-3x} +7\ge 0 \\ 3x-7 &\text{for } {-3x} +7\lt 0 \\ \end{array} \right.$

    Isolating for $x$ in the two conditions:

    $\begin{aligned} -3x+7 &\ge0\\ -3x &\ge -7\\ x &\le \dfrac{7}{3} \end{aligned}$

    and:

    $\begin{aligned} -3x+7 &\lt0\\ -3x &\lt -7\\ x &\gt \dfrac{7}{3} \end{aligned}$

    Notice that the inequality signs reversed when both sides of the inequality were divided by $-3$.

    !!! info ""

        Recall

        If you multiply or divide both sides of an inequality by a negative value, reverse the inequality sign.

    Therefore, the piecewise function equivalent to $f(x)=\lvert {-3x}+7 \rvert$ is:

    $f(x)= \lvert {-3x}+7 \rvert =\left\{ \begin{array} {ll} -3x+7 &\text{for } x\le \dfrac{7}{3} \\ 3x-7 &\text{for } x \gt \dfrac{7}{3}\\ \end{array} \right.$

### Check Your Understanding 7

#### Question — Version 1

Express $f(x)=\left\vert -5x-7 \right\vert$ as a piecewise function by filling in the blanks.

$|{-5}x-7|=\left\{ \begin{array} {ll} -5x-7 &\text{for \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_} \\ 5x+7 &\text{for \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_} \\ \end{array} \right.$

#### Answer — Version 1

$|{-5}x-7|=\left\{ \begin{array} {ll} -5x-7 &\text{for } x \le -7.5 \\ 5x+7 &\text{for } x \gt -7.5 \\ \end{array} \right.$

#### Feedback — Version 1

Using the definition of the absolute value function:

$|{-5}x-7|=\left\{ \begin{array} {ll} -5x-7 &\text{for } -5x-7 \ge 0 \\ 5x+7 &\text{for } 5x+7 \lt 0 \\ \end{array} \right.$

Isolating for $x$ in $-5x-7 \ge 0$ yields $x \le -\dfrac{7}{5}$.

Isolating for $x$ in $-5x-7 \lt 0$ yields $x \gt -\dfrac{7}{5}$.

Therefore, the piecewise function equivalent to $f(x)=|{-5}x-7|$ is:

$|{-5}x-7|=\left\{ \begin{array} {ll} -5x-7 &\text{for } x \le -7.5 \\ 5x+7 &\text{for } x \gt -7.5 \\ \end{array} \right.$

#### Question — Version 2

Express $f(x)=\left\vert -6x+1 \right\vert$ as a piecewise function by filling in the blanks.

$|{-6}x+1|=\left\{ \begin{array} {ll} \text{ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_} &\text{for } x \le \dfrac{1}{6} \\ \text{ \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_} &\text{for } x \gt \dfrac{1}{6} \\ \end{array} \right.$

#### Answer — Version 2

$|{-6}x+1|=\left\{ \begin{array} {ll} -6x+1 &\text{for } x \le \dfrac{1}{6} \\ -6x+1 &\text{for } x \gt \dfrac{1}{6} \\ \end{array} \right.$

#### Feedback — Version 2

Using the definition of the absolute value function:

$|{-6}x+1|=\left\{ \begin{array} {ll} -6x+1 &\text{for } {-6}x+1 \ge 0 \\ 6x-1 &\text{for } 6x-1 \lt 0 \\ \end{array} \right.$

Isolating for $x$ in ${-6}x+1 \ge 0$ yields $x \le \dfrac{1}{6}$.

Isolating for $x$ in ${-6}x+1 \lt 0$ yields $x \gt \dfrac{1}{6}$.

Therefore, the piecewise function equivalent to $f(x)=|{-6}x+1|$ is:

$|{-6}x+1|=\left\{ \begin{array} {ll} -6x+1 &\text{for } x \le \dfrac{1}{6} \\ 6x-1 &\text{for } x \gt \dfrac{1}{6} \\ \end{array} \right.$

## The Absolute Value of a Quadratic Function

### Graphing Absolute Value Functions

Previously, we graphed the absolute value of linear functions. We now move on to graphing the absolute value of quadratic functions. The process, shown below, is the same for both types of functions.

To graph $y=\lvert f(x) \rvert$:

<!-- -->

1.  Graph $y=f(x)$.
2.  Points on $y=f(x)$ whose $y$-values are non-negative remain the same when graphing $y=|f(x)|$.
3.  Points on $y=f(x)$ whose $y$-values are negative are reflected in the $x$-axis when graphing $y=|f(x)|$.

Let's do an example where we graph the absolute value of a quadratic function.

### Example 6

!!! info ""

    Graph $y=f(x)$ where $f(x)=\left\lvert \dfrac{-1}{4}(x-5)(x+3)\right\rvert$.

??? success "Solution"

    We begin by considering $y=\dfrac{-1}{4}(x-5)(x+3)$, the function inside the absolute value bars.

    Since this function is written in factored form, we know the following:

    <!-- -->

    -   Zeros are $5$ and $-3$.

        ![](../../../assets/cemc/introduction-to-functions/87e05e21-Example6-1.svg)

    -   Axis of symmetry is halfway between the zeros, $x=\dfrac{5 + (-3)}{2}$ or $x=1$.

        ![](../../../assets/cemc/introduction-to-functions/95705b15-Example6-2.svg)

    -   The $y$-coordinate of the vertex is found by subbing the axis of symmetry, $x = 1$, into the equation.

        The $y$-coordinate of the vertex is given by:

        $\begin{aligned} y&=\dfrac{-1}{4}(x-5)(x+3)\\ y_\text{vertex}&=\dfrac{-1}{4}(1-5)(1+3)\\ &\;=\dfrac{-1}{4}(-4)(4)\\ &\;= 4 \end{aligned}$

        ![](../../../assets/cemc/introduction-to-functions/a3b4f569-Example6-3.svg)

    So we can plot the two zeros and the vertex and draw the parabola $y = -\dfrac{1}{4}x - 5x + 3$.

    ![](../../../assets/cemc/introduction-to-functions/0e375d00-Example6-4.svg)

    Next, we will use this graph to draw the graph of $y = f(x)$, the absolute value of this parabola.

    When we go from the graph of $y=\dfrac{-1}{4}(x-5)(x+3)$ to the graph of $y=f(x)=\left|\dfrac{-1}{4}(x-5)(x+3)\right|$, we need to take the absolute value of the $y$-values.

    <!-- -->

    -   Points with non-negative $y$-values remain unchanged

    -   So this section of the graph, from $x = -3$ to $x = 5$, is the same on both graphs.

        ![](../../../assets/cemc/introduction-to-functions/5804a3f7-Example6-6.svg)

    -   Points with negative $y$-values are reflected in the $x$-axis. That's because when we take the absolute value, the negative $y$-value becomes positive. For example,

        <!-- -->

        -   $(-5,-5)$, a point on the parabola, maps to $(-5,5)$ a point on the absolute value graph.

            ![](../../../assets/cemc/introduction-to-functions/134582c3-Example6-9.svg)

        In general, for $x \lt -3$ this section is reflected in the $x$-axis to produce this part of the graph of $y = f(x)$.

        ![](../../../assets/cemc/introduction-to-functions/324510b8-Example6-11.svg)

        <!-- -->

        -   Likewise, $(7,-5)$ maps to $(7,5)$.

            ![](../../../assets/cemc/introduction-to-functions/0bdbae06-Example6-14.svg)

        In general, for $x \gt 5$, this section is reflected in the $x$-axis as well.

        ![](../../../assets/cemc/introduction-to-functions/b4b9c049-Example6-15.svg)

    Thus, we get this final graph for $y = f(x)$.

    ![](../../../assets/cemc/introduction-to-functions/b203c30b-Example6-16.svg)

#### Further Remark

There's one final remark we should make before moving on.

​​​​Consider $g(x)=\left \lvert \dfrac{1}{4}(x-5)(x+3) \right \rvert$.

![](../../../assets/cemc/introduction-to-functions/b203c30b-Example6-16.svg)

Notice that $g(x)=\left \lvert \dfrac{1}{4}(x-5)(x+3) \right \rvert$ is almost identical to $f(x)=\left\lvert \dfrac{-1}{4}(x-5)(x+3)\right\rvert$.

It's the same except the $\dfrac{1}{4}$ is positive.

Take a moment to think about this question.

How does the graph of $y=g(x)$ differ from the graph of $y=f(x)$?

They do not differ at all — the graphs (and the functions) are identical.

![](../../../assets/cemc/introduction-to-functions/db614106-Example6-17.svg)

Why is that? Well, the absolute value function eliminates all factors of $-1$.

Since there is only multiplication inside this absolute value function, whether we multiply by a negative or not will make no difference to the final result once the absolute value is applied.

### Example 7

!!! info ""

    Graph $y=f(x)$ where $f(x)=\lvert 3x^2-6x \rvert$.

??? success "Solution"

    We first require the graph of $y=3x^2-6x$. Since this function is written in standard form, we either factor or complete the square to be able to graph it. In this case, we factor. Removing a common factor:

    $\begin{aligned} y&=3x^2-6x\\ &=3x(x-2) \end{aligned}$

    From this factored form, we conclude that the graph of $y=3x^2-6x$:

    <!-- -->

    -   has zeros $0$ and $2$,
    -   has axis of symmetry $x=1$, and
    -   has $y$-coordinate of the vertex $y_\text{vertex}=3(1)^2-6(1)=-3$.

    Therefore, the graph of $y=3x^2-6x$ is as follows.

    ![A parabola opening up that passes through the points (0, 0), (2, 0) with the vertex at (1, negative 3).](../../../assets/cemc/introduction-to-functions/62dace16-Example7-1.svg)

    To draw the graph of $y=f(x)= \lvert 3x^2-6x \rvert$ from the graph of $y=3x^2-6x$, note that

    <!-- -->

    -   $y=3x^2-6x$ is non-negative for $x\le0$ or $x \ge 2$ (i.e., on the interval $(-\infty,0] \cup[2,\infty)$). Thus, the graph is unchanged in these regions.

    -   $y=3x^2-6x$ is negative for $0\lt x\lt 2$ (i.e., on the interval $(0,2)$). Thus, the graph of $y=f(x)= \lvert 3x^2-6x \rvert$ is a reflection of $y=3x^2-6x$ in the $x$-axis in this region.

        <!-- -->

        -   For example, the vertex of $y=3x^2-6x$ is $(1,-3)$. It maps to $(1,3)$ on $y=f(x)= \lvert 3x^2-6x \rvert$.

    Therefore, the graph of $y=f(x)= \lvert 3x^2-6x \rvert$ is as shown.

    ![The image of the function y equals the absolute value of open bracket 3 times x squared minus 6x close bracket.](../../../assets/cemc/introduction-to-functions/803a2aa1-Example7-2.svg)

### Check Your Understanding 8

#### Question — Version 1

Consider $f(x)=x^{2}-6 x+5$.

<!-- -->

a.  What are the zeros of $f(x)$?
b.  What is the vertex of $f(x)$?
c.  What are the zeros of $y=|f(x)|$?
d.  Where does the vertex of $f(x)$ map to on $y=|f(x)|$?
e.  Use these point to sketch the graph of $y=|f(x)|$.

#### Answer — Version 1

<!-- -->

a.  The zeros of $f(x)$ are $1$ and $5$.
b.  The vertex of $f(x)$ is $(3, -4)$.
c.  The zeros of $y=|f(x)|$ are $1$ and $5$.
d.  The vertex of $f(x)$ mapped to $y=|f(x)|$ is $(3, 4)$.
e.  ![The graph of y equals the absolute value of f of x makes a W shape and passes through the points (1, 0), (3, 4), and (5, 0)](../../../assets/cemc/introduction-to-functions/07b03697-CYU8-Version1-Solution.png)

#### Feedback — Version 1

Consider $y=x^{2}-6 x+5 .$

Factoring, we get:

$x^{2}-6 x+5=(x-5)(x-1)$.

From this factored form, we conclude that the graph of $y=x^{2}-6 x+5$ :

<!-- -->

-   has zeros $1$ and $5$,
-   has axis of symmetry $x=3$, and
-   $y_{\text {vertex }}=(3)^{2}-6(3)+5=-4$ is the $y$-coordinate of the vertex.

Therefore, the vertex is $(3,-4)$, which maps to $(3,4)$ on $y=|f(x)|$.

#### Question — Version 2

Consider $g(x)=2x^{2}-20x+42$.

<!-- -->

a.  What are the zeros of $g(x)$?
b.  What is the vertex of $g(x)$?
c.  What are the zeros of $y=|g(x)|$?
d.  Where does the vertex of $g(x)$ map to on $y=|g(x)|$?
e.  Use these point to sketch the graph of $y=|g(x)|$.

#### Answer — Version 2

<!-- -->

a.  The zeros of $g(x)$ are $3$ and $7$.

b.  The vertex of $g(x)$ is $(5, -8)$.

c.  The zeros of $y=|g(x)|$ are $3$ and $7$.

d.  The vertex of $g(x)$ mapped to $y=|g(x)|$ is $(5, 8)$.

e.  ![The graph of y equals the absolute value of g of x makes a W shape and passes through the points (3, 0), (5, 8), and (7, 0)](../../../assets/cemc/introduction-to-functions/d5f7568d-CYU8-Version2-Solution.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Feedback — Version 2

Consider $y=2 x^{2}-20 x+42 .$

Factoring, we get:

$\begin{aligned} 2 x^{2}-20 x+42 &=2\left(x^{2}-10 x+21\right) \\ &= 2(x-3)(x-7) \end{aligned}$

From this factored form, we conclude that the graph of $y=2 x^{2}-20 x+42$:

<!-- -->

-   has zeros $3$ and $7$,
-   has axis of symmetry $x=5$, and
-   $y_{\text {vertex }}=2(5)^{2}-20(5)+42=-8$ is the $y$-coordinate of the vertex.

Therefore, the vertex is $(5,-8)$, which maps to $(5,8)$ on $y=|g(x)|$.

#### Interactive Version

[Graphing Absolute Value of a Quadratic](https://www.geogebra.org/m/auhmknhp)

### Example 8

!!! info ""

    Express $f(x)= \lvert 2x^2-9x+9 \rvert$ as a piecewise function.

??? success "Solution"

    We begin by graphing $y=f(x)$.

    Consider $y=2x^2-9x+9$, which we factor as follows:

    $\begin{aligned} y&=2x^2-9x+9\\ &= 2x^2-6x-3x+9\\ &= 2x(x-3)-3(x-3)\\ &= (x-3)(2x-3) \end{aligned}$

    From this factored form, we conclude that the graph of $y=2x^2-9x+9$ has:

    <!-- -->

    -   zeros $3$ and $\dfrac{3}{2}$,
    -   axis of symmetry $x=\dfrac{3+\frac{3}{2}}{2}=\dfrac{9}{4}$, and
    -   $y$-coordinate of the vertex $y_\text{vertex}=2\left(\dfrac{9}{4}\right)^2-9\left(\dfrac{9}{4}\right)+9=-\dfrac{9}{8}$.

    Therefore, the graph of $y=2x^2-9x+9$ is as follows.

    ![The function y equals 2 times x squared minus 9x plus 9 is a parabola that opens up and passes through the points (1.5, 0), (3, 0) with vertex (9 over 4, negative 9 over 8).](../../../assets/cemc/introduction-to-functions/02a56705-Example8-1.svg)

    Taking the absolute value of the $y$-values gives the graph of $y=f(x)=|2x^2-9x+9|$:

    ![The graph of y equals the absolute value of open bracket 2 times x squared minus 9x plus 9 close bracket reflects all of the negative y-values above the x-axis.](../../../assets/cemc/introduction-to-functions/4984e5b3-Example8-2.svg)

    Notice that

    <!-- -->

    -   the graph of $y=f(x)$ is the same as the graph of $y=2x^2-9x+9$ for $x\le \dfrac{3}{2}$ or $x \ge 3$, and

    -   the graph of $y=f(x)$ is a reflection in the $x$-axis of the graph of $y=2x^2-9x+9$ for $\dfrac{3}{2}\lt x\lt3$.

        <!-- -->

        -   For example, the vertex of $y=2x^2-9x+9$ is $\left(\dfrac{9}{4}, -\dfrac{9}{8}\right)$. It maps to $\left(\dfrac{9}{4}, \dfrac{9}{8}\right)$ on $y=f(x)= \lvert 2x^2-9x+9 \rvert$.

    Algebraically,

    $\lvert 2x^2-9x+9 \rvert =\left\{ \begin{array} {ll} 2x^2-9x+9 &\text{for } x \le \dfrac{3}{2} \text{ or } x \ge 3 \\ -(2x^2-9x+9) &\text{for } \dfrac{3}{2} \lt x \lt 3 \\ \end{array} \right.$

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, the absolute value function was studied.

    <!-- -->

    -   We started by evaluating the absolute value of a real number by just ignoring the sign of the number. We formalized the absolute value function with the definition $\lvert x \rvert =\left\{ \begin{array} {ll} x &\text{for } x\geq 0 \\ -x &\text{for } x\lt 0 \\ \end{array} \right.$ for all $x \in \mathbb{R}$.

    -   Functions that could be written in the form $f(x)=a|b(x-h)|+k$ were graphed by transforming the graph of $y=|x|$.

    -   When the absolute value of a linear function or of a quadratic function was graphed, we followed these guidelines:

        <!-- -->

        -   To graph $y=|f(x)|$:

            <!-- -->

            1.  Graph $y=f(x)$.
            2.  Points on $y=f(x)$ whose $y$-values are non-negative remain the same when graphing $y=|f(x)|$.
            3.  Points on $y=f(x)$ whose $y$-values are negative are reflected in the $x$-axis when graphing $y=|f(x)|$.

    -   Finally, we expressed absolute value functions as piecewise functions.

### Take It With You

Many interesting graphs can be drawn using the absolute value function. See if you can use the definition of the absolute value function to predict what these graphs look like.

<!-- -->

a.  $y=x+5+|x+5|$
b.  $y=x+5-|x+5|$
c.  $y=|x+5|+|x-5|$

## Explore This 1

### Explore This 1

#### This review item is taken from* The Absolute Value Function.

<div class="applet" style="aspect-ratio: 803 / 467"><iframe src="https://www.geogebra.org/material/iframe/id/dhteqayn/width/803/height/467/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/dhteqayn)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/dhteqayn](https://ggbm.at/dhteqayn)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The Absolute Value Function.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Transformations of $f(x)=\left|x\right|$.

<div class="applet" style="aspect-ratio: 832 / 575"><iframe src="https://www.geogebra.org/material/iframe/id/euq4jcks/width/832/height/575/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/euq4jcks)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/euq4jcks](https://ggbm.at/euq4jcks)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Transformations of $f(x)=\left|x\right|$.

<div class="applet" style="aspect-ratio: 802 / 467"><iframe src="https://www.geogebra.org/material/iframe/id/pgbtqd2s/width/802/height/467/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/pgbtqd2s)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/pgbtqd2s](https://ggbm.at/pgbtqd2s)</small>

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Transformations of $f(x)=\left|x\right|$.

<div class="applet" style="aspect-ratio: 801 / 661"><iframe src="https://www.geogebra.org/material/iframe/id/u7ctpjgd/width/801/height/661/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/u7ctpjgd)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/u7ctpjgd#](https://ggbm.at/u7ctpjgd)</small>

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Transformations of $f(x)=\left|x\right|$.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* The Absolute Value of a Linear Function.

<div class="applet" style="aspect-ratio: 786 / 478"><iframe src="https://www.geogebra.org/material/iframe/id/r6hpbzy7/width/786/height/478/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/r6hpbzy7)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/r6hpbzy7](https://ggbm.at/r6hpbzy7)</small>

## Check Your Understanding 7

### Check Your Understanding 7

#### This review item is taken from* The Absolute Value of a Linear Function.

## Check Your Understanding 8

### Check Your Understanding 8

#### This review item is taken from* The Absolute Value of a Quadratic Function.

<div class="applet" style="aspect-ratio: 804 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/auhmknhp/width/804/height/500/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/auhmknhp)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/auhmknhp](https://ggbm.at/auhmknhp)</small>

## Exercises

1.  Evaluate.

    <!-- -->

    a.  $\Big\lvert 3- \big\lvert 3-\lvert 3-12 \rvert \big\rvert \Big\rvert$
    b.  $4-3\Big\lvert 4-3 \big\lvert 4-3\lvert -4+2 \rvert \big\rvert \Big\rvert$

2.  Graph the function $f(x)=-3 \lvert 2 (x+1) \rvert -2$ by applying transformations to the base function $y=\lvert x \rvert$.

3.  Given $f(x)=\dfrac23(x-6)$, graph $y=f(x)$ and $y = \lvert f(x) \rvert$.

4.  Here are the graphs of two functions $f(x)$ and $g(x)$.

    ![y = g of x is an absolute value function which passes through (negative 6, 2), switches at (negative 3, 0), and continues through (0, 2). y = f of x is an absolute value function which passes through (0, 4), switches at (2 and two-thirds, 0) and continues through (4, 2).](../../../assets/cemc/introduction-to-functions/33ce16f4-Q4.svg)

    <!-- -->

    a.  Determine their equations expressed as absolute value functions.
    b.  Express both $f(x)$ and $g(x)$ as piecewise (linear) functions.
    c.  Determine the intersection points of the two functions.

5.  Given $f(x)=-4x^2+16x-15$, graph $y=f(x)$ and $y = \lvert f(x) \rvert$.

6.  The graph of $y=\lvert f(x) \rvert$ is shown, where $f(x)$ is a quadratic function. Determine a vertex form equation for $f(x)$.

    ![y = absolute value of f of x is a parabola that's had part of it reflected above the x-axis. Instead of a minimum a maximum is located at (2, 3) and the function crosses the y-axis at (0, 2). The function has zeros between x = negative 1 and x = negative 2 and between x = 5 and x = 6.](../../../assets/cemc/introduction-to-functions/6908b067-Q6.svg)

7.  Write $f(x)=\left\lvert \dfrac{1}{2}(x^2-2x-11) \right\rvert$ as a piecewise function.

8.  Graph the function $y=-\dfrac12 \left\lvert f\left(\dfrac13(x-1)\right)-2 \right\rvert$ based on the graph of $f(x)$ as shown.

    ![y = f of x is a function composed of line segments connecting points (negative 3, 0), (negative 1, 4), and (3, 4).](../../../assets/cemc/introduction-to-functions/7e7c5317-Q8-1.svg)

9.  The following piecewise function describes $y=\lvert f(x) \rvert$, where $f(x)$ is a linear function and $m \in \mathbb{R}$. Determine all possible $f(x)$.

    $$
    \lvert f(x) \rvert =\left\{ \begin{array} {ll} mx+4 &\text{for } x\lt \dfrac52 \\ -mx-4 &\text{for } x\ge \dfrac52 \\ \end{array} \right.
    $$

10. The following piecewise function describes $y=\lvert f(x) \rvert$, where $f(x)$ is a quadratic function and $b,c \in \mathbb{R}$. Determine all possible $f(x)$.

    $$
    \lvert f(x) \rvert =\left\{ \begin{array} {ll} 2x^2+bx+c &\text{for } x \le -\dfrac12 \text { or } x\ge 5 \\ -2x^2-bx-c &\text{for } -\dfrac12 \lt x \lt 5 \\ \end{array} \right.
    $$

??? success "Answers"

    1.  <!-- -->

        a.  $3$
        b.  $-2$

    2.  ![y = negative 3 times begin absolute value of 2 times quantity x + 1 end absolute value all minus 2 passes through (negative 2, negative 8), switches at (negative 1, negative 2), and continues through (0, negative 8).](../../../assets/cemc/introduction-to-functions/f69cd41e-Q2-4.svg)

    3.  ![y = absolute value of f of x passes through (0, 4), switches at (6, 0), and continues through (9, 2). y = f of x is a straight line through (6, 0) and (0, negative 4).](../../../assets/cemc/introduction-to-functions/78921463-Q3.svg)

    4.  <!-- -->

        a.  $f(x) = \left \lvert-\dfrac32 x +4 \right \rvert$ or $f(x) = \left \lvert\dfrac32 x -4 \right \rvert$;

            $g(x)=\left\lvert\dfrac23 x +2 \right\rvert$ or $g(x)=\left\lvert-\dfrac23 x -2 \right\rvert$

        b.  Answers may vary; for instance, $f(x) = \left\{ \begin{array} {ll} -\dfrac32x+4 &\text{for } x \le \dfrac83 \\ \dfrac32x-4 &\text{for } x \gt \dfrac83 \\ \end{array} \right.$ and

            $g(x) = \left\lvert \dfrac23 x +2 \right\rvert =\left\{ \begin{array} {ll} -\dfrac23 x -2 &\text{for } x\lt -3 \\ \dfrac23 x +2 &\text{for } x \ge -3 \\ \end{array} \right.$

        c.  The two intersection points are $\left(\dfrac{12}{13},~\dfrac{34}{13}\right)$ and $\left( \dfrac{36}{5},~\dfrac{34}{5}\right)$.

    5.  ![y = f of x is a parabola with vertex (2, 1) passing through points (1, negative 3) and (3, negative 3). y = absolute value of f of x has the same vertex reflects itself when it hits the x-axis, so it passes through points (1, 3) and (3, 3) instead.](../../../assets/cemc/introduction-to-functions/6c9a1496-Q5.svg)

    6.  $f(x)=\dfrac{1}{4}(x-2)^2-3$ or $f(x)=-\dfrac{1}{4}(x-2)^2+3$

    7.  $f(x) = \left\{ \begin{array} {ll} \dfrac{1}{2} \left( x^2-2x-11 \right) &\text{for } x\le 1-2\sqrt{3} \text{ or } x \ge 1+2\sqrt{3} \\ -\dfrac{1}{2} \left( x^2-2x-11 \right) &\text{for } 1-2\sqrt{3} \lt x \lt 1+2\sqrt{3} \\ \end{array} \right.$

    8.  ![y = negative one-half begin absolute value f of quantity one-third times quantity x minus all subtract 2 end absolute value is composed of line segments connecting points (negative 8, negative 1), (negative 5, 0), (negative 2, negative 1), and (10, negative 1).](../../../assets/cemc/introduction-to-functions/be50da86-Q8-5.svg)

    9.  $f(x)=\dfrac85x-4$ or $f(x)=-\dfrac85x + 4$

    10. Answers may vary; the two functions are $f(x)=2x^2-9x-5$ or $f(x)=-2x^2+9x+5$, which could be expressed in alternate forms.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  We begin with the graph of the base function, $y=\lvert x \rvert$:

        ![](../../../assets/cemc/introduction-to-functions/dfe2f4d5-Q2-1.svg)

        We compress horizontally by a factor of $2$:

        ![y = absolute value of 2x is plotted.](../../../assets/cemc/introduction-to-functions/f2369f50-Q2-2.svg)

        Then we stretch vertically by a factor of $3$ and reflect in the $x$-axis:

        ![y = negative 3 times the absolute value of 2x is plotted.](../../../assets/cemc/introduction-to-functions/198d0125-Q2-3.svg)

        Finally, we translate left $1$ unit and down $2$ units:

        ![y = negative 3 times begin absolute value of quantity 2 times quantity x + 1 end absolute value all subtract 2.](../../../assets/cemc/introduction-to-functions/f69cd41e-Q2-4.svg)

    3.  There is no solution provided for this question.

    4.  We answer the questions about this graph:

        ![y = g of x is an absolute value function which passes through (negative 6, 2), switches at (negative 3, 0), and continues through (0, 2). y = f of x is an absolute value function which passes through (0, 4), switches at (2 and two-thirds, 0) and continues through (4, 2).](../../../assets/cemc/introduction-to-functions/33ce16f4-Q4.svg)

        <!-- -->

        a.  **Equation of $f(x)$**

            We can determine the equation of $f(x)$ by analyzing either the left branch or the right branch. We proceed by considering the left branch; in other words, we consider all real $x$ such that $x \lt \dfrac83$ . We choose the left branch since it is easy to identify its $y$-intercept.

            The left branch of $y=f(x)$ has slope $-\dfrac32$ and $y$-intercept $4$, and so has equation $y=-\dfrac32 x+4$.

            Therefore, $f(x) = \left \lvert-\dfrac32 x +4 \right \rvert$ or $f(x) = \left \lvert\dfrac32 x -4 \right \rvert$.

            There are at least two ways to understand why there are two possible answers:

            <!-- -->

            -   Algebraically, $f(x) = \left \lvert-\dfrac32 x +4 \right \rvert = \lvert -1 \rvert \left \lvert \dfrac32 x -4 \right \rvert = \left \lvert \dfrac32 x -4 \right \rvert$.

            -   Graphically, suppose $f(x)=\lvert mx+b \rvert$:

                <!-- -->

                -   The graph of $y=mx+b$ could coincide with the graph of $y=f(x)$ for $x \lt \dfrac83$. This is the case when $y=mx+b=-\dfrac32x+4$.
                -   The graph of $y=mx+b$ could be a reflection in the $x$-axis of $y=f(x)$ for $x \lt \dfrac83$. This is the case when $y=mx+b=\dfrac32x-4$.

            **Equation of $g(x)$**

            In the same way, the right branch of $y=g(x)$ has slope $\dfrac23$ and $y$-intercept $2$, and so has equation $y=\dfrac23x+2$.

            Therefore, $g(x)=\left\lvert\dfrac23 x +2 \right\rvert$ or $g(x)=\left\lvert-\dfrac23 x -2 \right\rvert$.

        b.  **Writing $f(x)$ as a Piecewise Function**

            To see that we arrive at the same piecewise definition for both $f(x) = \left \lvert-\dfrac32 x +4 \right \rvert$ and $f(x) = \left \lvert\dfrac32 x -4 \right \rvert$, let's consider each separately.

            Using the definition of the absolute value function, $f(x) = \left \lvert-\dfrac32 x +4 \right \rvert$ becomes:

            $f(x) = \left\lvert -\dfrac32x+4 \right\rvert =\left\{ \begin{array} {ll} -\dfrac32x+4 &\text{for } -\dfrac32x+4\ge 0 \\ \dfrac32x-4 &\text{for } -\dfrac32x+4\lt 0 \end{array} \right.$

            Once $x$ is isolated in each inequality, we get:

            $$
            f(x)=\left|-\dfrac{3}{2} x+4\right|=\left\{\begin{array} {ll}{-\dfrac{3}{2} x+4} & {\text { for } x \leq \dfrac{8}{3}} \\ {\dfrac{3}{2} x-4} & {\text { for } x\gt\dfrac{8}{3}} \end{array}\right. \tag{1}
            $$

            Using the definition of the absolute value function, $f(x) = \left \lvert\dfrac32 x -4 \right \rvert$ becomes:

            $f(x) = \left\lvert \dfrac32x-4 \right\rvert =\left\{ \begin{array} {ll} \dfrac32x-4 &\text{for } \dfrac32x-4\ge 0 \\ -\dfrac32x+4 &\text{for } \dfrac32x-4\lt 0 \end{array} \right.$

            Once $x$ is isolated in each inequality, we get:

            $$
            f(x) = \left\lvert \dfrac32x-4 \right\rvert =\left\{ \begin{array} {ll} \dfrac32x-4 &\text{for } x\ge \dfrac83 \\ -\dfrac32x+4 &\text{for } x \lt \dfrac83 \end{array} \right. \tag{2}
            $$

            If we compare Equations $(1)$ and $(2)$:

            <!-- -->

            -   For $x \lt \dfrac83$, both refer to $-\dfrac32x+4$.

            -   For $x \gt \dfrac83$, both refer to $\dfrac32x-4$.

            -   For $x= \dfrac83$, one refers to $-\dfrac32x+4$ and the other refers to $\dfrac32x-4$. This appears like a discrepancy between Equations $(1)$ and $(2)$ even though both Equations $(1)$ and $(2)$ are supposed to describe $f(x)$. However,

                <!-- -->

                -   when $x=\dfrac83$, the expression $-\dfrac32x+4$ equals $-\dfrac32\left(\dfrac83\right)+4=-4+4=0$, and
                -   when $x=\dfrac83$, the expression $\dfrac32x-4$ equals $\dfrac32\left(\dfrac83\right)-4=4-4=0$.

            Thus, Equations $(1)$ and $(2)$ describe the same function, as expected, so that either can be used as the piecewise function expression. Arbitrarily, we will choose the first one.

            Therefore, $f(x) = \left\{ \begin{array} {ll} -\dfrac32x+4 &\text{for } x \le \dfrac83 \\ \dfrac32x-4 &\text{for } x \gt \dfrac83 \\ \end{array} \right.$ is a piecewise definition of $f(x)$.

            **Writing $g(x)$ as a Piecewise Function**

            Using the definition of the absolute value function, $g(x)=\left\lvert\dfrac23 x +2 \right\rvert$ becomes:

            $$
            g(x) = \left\lvert \dfrac23 x +2 \right\rvert =\left\{ \begin{array} {ll} \dfrac23 x +2 &\text{for } \dfrac23 x +2\ge 0 \\ -\dfrac23 x -2 &\text{for } \dfrac23 x +2\lt 0 \\ \end{array} \right.
            $$

            Once $x$ is isolated in each inequality, we get

            $$
            g(x) = \left\lvert \dfrac23 x +2 \right\rvert =\left\{ \begin{array} {ll} \dfrac23 x +2 &\text{for } x \ge -3 \\ -\dfrac23 x -2 &\text{for } x\lt -3 \\ \end{array} \right.
            $$

            We often write piecewise definitions by ordering the conditions from smaller values of $x$ to greater values of $x$.

            Therefore, $g(x) = \left\lvert \dfrac23 x +2 \right\rvert =\left\{ \begin{array} {ll} -\dfrac23 x -2 &\text{for } x\lt -3 \\ \dfrac23 x +2 &\text{for } x \ge -3 \\ \end{array} \right.$ is a piecewise definition of $g(x)$.

        c.  By inspection of the graph, there are two intersection points: the right branch of $y=g(x)$ intersects both branches of $y=f(x)$.

            Thus, we solve $\dfrac{2}{3}x+2=-\dfrac{3}{2}x+4$ and $\dfrac{2}{3}x+2=\dfrac{3}{2}x-4$ to find the two intersection points.

            Solving $\dfrac{2}{3}x+2=-\dfrac{3}{2}x+4$:

            $$
            \begin{align*} \dfrac{2}{3}x+2&=-\dfrac{3}{2}x+4\\ \dfrac{4+9}{6}x&=4-2\\ \dfrac{13}{6}x&=2\\ x&=2\left(\dfrac{6}{13}\right)\\ x &=\dfrac{12}{13} \end{align*}
            $$

            Finding the $y$-coordinate for this $x$-value:

            $$
            \begin{align*} y&=\dfrac{2}{3}x+2\\&=\left(\dfrac{2}{3}\right)\left(\dfrac{12}{13}\right)+2\\&=\dfrac{8}{13}+\dfrac{26}{13}\\&=\dfrac{34}{13} \end{align*}
            $$

            Thus, one intersection is $\left(\dfrac{12}{13},~\dfrac{34}{13}\right)$.

            Solving $\dfrac{2}{3}x+2=\dfrac{3}{2}x-4$:

            $$
            \begin{align*} \dfrac{2}{3}x+2&=\dfrac{3}{2}x-4\\ \dfrac{4-9}{6}x&=-4-2\\ \dfrac{-5}{6}x&=-6\\ x&=-6\left(-\dfrac{6}{5}\right)\\ x &=\dfrac{36}{5} \end{align*}
            $$

            Finding the $y$-coordinate for this $x$-value:

            $$
            \begin{align*} y&=\dfrac{2}{3}x+2\\ &=\left(\dfrac{2}{3}\right)\left(\dfrac{36}{5}\right)+2\\ &=\dfrac{24}{5}+\dfrac{10}{5}\\ &=\dfrac{34}{5} \end{align*}
            $$

            Thus, the other intersection is $\left( \dfrac{36}{5},~\dfrac{34}{5}\right)$.

            Therefore, the two intersection points are $\left(\dfrac{12}{13},~\dfrac{34}{13}\right)$ and $\left( \dfrac{36}{5},~\dfrac{34}{5}\right)$.

    5.  There is no solution provided for this question.

    6.  $\lvert f(x) \rvert$ is the absolute value of a quadratic function, so we need to determine the equation of the parabola that was transformed by the absolute value function.

        It is difficult to tell the exact values of the $x$-intercepts, so we instead focus on the vertex and one other point. The vertex on the graph is at $(2,~3)$, which means that *if* the original parabola opened upward, then its vertex would have been at $(2,~-3)$.

        We can also see that the point $(0,~2)$ is on the graph of $y=\lvert f(x) \rvert$, so an original upward-opening parabola would have contained the corresponding point $(0,~-2)$. Substituting this information into the vertex form $f(x)=a(x-h)^2+k$, we have:

        $$
        \begin{align*} f(x)&=a(x-h)^2+k \\ -2&= a(0-2)^2-3 \\ -2&=4a-3 \\ 1&=4a \\ a&= \frac{1}{4} \end{align*}
        $$

        So the original parabola could have been represented by the equation $f(x)=\dfrac{1}{4}(x-2)^2-3$, which means that an equation of the function shown is $y=\left\lvert \dfrac{1}{4}(x-2)^2-3 \right\rvert$.

        This equation is equivalent to $y=\left\lvert -\dfrac{1}{4}(x-2)^2+3 \right\rvert$, since factors of $-1$ inside an absolute value function have no effect once the absolute value is applied. This corresponds to the function $f(x)=-\dfrac{1}{4}(x-2)^2+3$, the downward opening parabola that yields the same graph for $y=\lvert f(x) \rvert$.

        Therefore, $f(x)=\dfrac{1}{4}(x-2)^2-3$ or $f(x)=-\dfrac{1}{4}(x-2)^2+3$.

    7.  There is no solution provided for this question.

    8.  In order to graph $y=-\dfrac12 \left\lvert f\left(\dfrac13(x-1)\right)-2 \right\rvert$ , we will combine our knowledge of transformations with our understanding of how absolute values affect a graph.

        First, we note that $f \left( \dfrac{1}{3} (x-1) \right)$ produces a horizontal strech by a factor of $3$ followed by a translation right $1$ unit:

        ![The function is composed of line segments connecting points (negative 8, 0), (negative 2, 4), and (10, 4).](../../../assets/cemc/introduction-to-functions/e87544d7-Q8-2.svg)

        Then $f \left( \dfrac{1}{3} (x-1) \right) -2$ translates this transformed graph down $2$ units:

        ![The function is composed of line segments connecting points (negative 8, negative 2), (negative 2, 2), and (10, 2).](../../../assets/cemc/introduction-to-functions/4036b746-Q8-3.svg)

        At this point the absolute value bars are applied, so all negative $y$-values are reflected through the $x$-axis:

        ![The function is composed of line segments connecting points (negative 8, 2), (negative 5, 0), (negative 2, 2), and (10, 2).](../../../assets/cemc/introduction-to-functions/1d77b4d2-Q8-4.svg)

        Finally, the factor $-\dfrac{1}{2}$ produces a reflection through the $x$-axis and a vertical compression by a factor of $2$:

        ![The function is composed of line segments connecting points (negative 8, negative 1), (negative 5, 0), (negative 2, negative 1), and (10, negative 1.).](../../../assets/cemc/introduction-to-functions/be50da86-Q8-5.svg)

    9.  There is no solution provided for this question.

    10. Since the conditions of the piecewise function are determined by the values $x=-\dfrac12$ and $x=5$, the zeros of $f(x)$ are $x=-\dfrac12$ and $x=5$.

        Thus, $f(x)$ is of the form $f(x)=k(2x+1)(x-5)$.

        Expanding, $f(x) =2kx^2-9kx-5k$.

        Comparing this to the $x^2$-coefficient in the first subfunction of the piecewise definition of $f(x)$, we see that $2k=2$, so that $k=1$.

        Thus, one possible expression for $f(x)$ is $f(x)=2x^2-9x-5$.

        Since factors of $-1$ inside an absolute value function have no effect once the absolute value is applied, then a second possible expression for $f(x)$ is $f(x)=-2x^2+9x+5$.

        Therefore, $f(x)=2x^2-9x-5$ or $f(x)=-2x^2+9x+5$.

        There are other possible expressions for $f(x)$ — for instance, either of these expressions could be changed to vertex form.
