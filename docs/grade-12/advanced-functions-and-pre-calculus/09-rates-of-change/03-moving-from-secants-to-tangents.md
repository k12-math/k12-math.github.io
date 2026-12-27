---
title: "Moving from Secants to Tangents"
source: "https://courseware.cemc.uwaterloo.ca/8/39/assignments/307"
course: "Advanced Functions and Pre-Calculus"
---

# Moving from Secants to Tangents

## Lesson Part 1

### Introduction

In previous modules, recall that we discussed the following:

A secant intersects a curve in at least two distinct points.

![A secant defined by two distinct points (x1,y1) and (x2,y2) intersects a curve at least at those two points.](../../../assets/cemc/advanced-functions-and-pre-calculus/9c5a112f-secant.png)

The slope of the secant represents the average rate of change of the function over an interval.

A tangent touches a curve at one point.

![A tangent to a curve at the point (x1,y1) touches the curve at least at that point.](../../../assets/cemc/advanced-functions-and-pre-calculus/ecef8d19-tangent.png)

It does not cross the curve at that point if extended. A tangent most resembles the curve near that point.

The slope of the tangent represents the instantaneous rate of change of the function at that point.

In this module, we will develop an algebraic method using limits to find the slope of a tangent to a curve.

That is, we will develop a method for determining the instantaneous rate of change of a function at a point.

### Approximating the Slope of a Tangent to a Curve

#### Example 1

Find the slope of the tangent to the parabola $f(x) = x^2$ at the point $P\,(3,9)$.

??? success "Solution"

    When using the slope formula $m = \dfrac{y_{2} - y_{1}}{x_{2} - x_{1}}$, two ordered pairs are required.

    The tangent only has one known ordered pair: the point of tangency.

    We need to determine another point on $f(x) = x^2$ “close” to the point of tangency.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/34f70b84-slope_1.png)

    Let $Q$ be a point on $f(x) = x^2$, close to $P$, with $x$-coordinate $3 + \Delta x$.

    Then, $f(3 + \Delta x) = (3 + \Delta x)^2$.

    We will let the values of $\Delta x$ get closer and closer to zero so that the point $Q$ gets closer and closer to the point of tangency, $P$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/62b62f1b-slope_2.png)

    **Part 1:** For $\Delta x = 0.1$, determine the coordinates of $Q$ and the slope of the secant $PQ$.

    For $\Delta x = 0.1$, the $x$-coordinate of point $Q$ is $x = 3 + 0.1 = 3.1$, and $f(3.1) = 3.1^2 = 9.61$.

    So, the point $Q$ has the coordinate $(3.1, 9.61)$.

    We can calculate the slope of the secant $PQ$:

    $$
    \begin{align*} m_{PQ} &= \dfrac{\Delta y}{\Delta x} \\ &= \dfrac{f(3.1) - f(3)}{3.1 - 3} \\ &= \dfrac{9.61 - 9}{0.1} \\ &= 6.1 \end{align*}
    $$

    **Part 2:** For $\Delta x = 0.001$, determine the coordinates of $Q$ and the slope of the secant $PQ$.

    For $\Delta x = 0.001$, the $x$-coordinate of point $Q$ is $x = 3 + 0.001 = 3.001$, and $f(3.001) = 3.001^2 = 9.006001$.

    So, the point $Q$ has the coordinate $(3.001, 9.006001)$.

    We can calculate the slope of the secant $PQ$:

    $$
    \begin{align*} m_{PQ} &= \dfrac{\Delta y}{\Delta x} \\ &= \dfrac{f(3.001) - f(3)}{3.001 - 3} \\ &= \dfrac{9.006001 - 9}{0.001} \\ &= 6.001 \end{align*}
    $$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/4722e1ee-slope_3.png)

    **Part 3:** For $\Delta x = -0.001$, determine the coordinates of $Q$ and the slope of the secant $PQ$.

    For $\Delta x = -0.001$, the $x$-coordinate of point $Q$ is $x = 3 - 0.001 = 2.999$, and $f(2.999) = 2.999^2 = 8.994001$.

    So, the point $Q$ has the coordinate $(2.999, 8.994001)$.

    We can calculate slope of the secant $PQ$:

    $$
    \begin{align*} m_{PQ} &= \dfrac{\Delta y}{\Delta x} \\ &= \dfrac{f(2.999) - f(3)}{2.999 - 3} \\ &= \dfrac{8.994001 - 9}{-0.001} \\ &= 5.999 \end{align*}
    $$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/d19e34d4-slope_4.png)

    **Part 4:** The following table contains results found by using different values of $\Delta x$. Three of the slopes were calculated in this example.

    | $\Delta x$ | Coordinates of $Q$ | Slope of $PQ$ | $\Delta x$ | Coordinates of $Q$ | Slope of $PQ$ |
    | --- | --- | --- | --- | --- | --- |
    | $0.1$ | $(3.1, 9.61)$ | $6.1$ | $- 0.1$ | $(2.9, 8.41)$ | $5.9$ |
    | $0.01$ | $(3.01, 9.0601)$ | $6.01$ | $-0.01$ | $(2.99, 8.9401)$ | $5.99$ |
    | $0.001$ | $(3.001, 9.006001)$ | $6.001$ | $-0.001$ | $(2.999, 8.994001)$ | $5.999$ |

    Using the values in the table, predict the slope of the tangent to the parabola $f(x) = x^2$ at the point $P\,(3,9)$.

    If you look at the right three columns of the table, as $Q$ gets closer and closer to $P$, approaching from the left, the slope of the secant gets closer and closer to $6$, approaching from below.

    As $Q$ gets closer and closer to $P$, approaching from the right, the slope of the secant gets closer and closer to $6$, approaching from above.

    It would be reasonable to say that the slope of the tangent at $P\,(3,9)$ is $6$.

## Lesson Part 2

### Using Limits to Determine the Slope of a Tangent to a Curve

In the last example, we estimated the slope of the tangent at $x = 3$ to be $6$ by determining what the slope of the secant approaches as $\Delta x$ approaches $0$.

That is, as $\Delta x \rightarrow 0$, the slope of the secant $\dfrac{f(3 + \Delta x) - f(3)}{(3 + \Delta x) - 3} = \dfrac{f(3 + \Delta x) - f(3)}{\Delta x} \rightarrow 6$.

The concept of a limit was introduced earlier in the Rational Functions unit, and it was used to describe the behaviour of the graph of a function about its asymptotes as well as its end behaviour.

We can use limits in this situation to communicate our findings concerning the slope of the tangent to a function at a point.

A limit provides information about how a function behaves *near*, not *at*, a specific value of $x$.

If the limit of a function $y = f(x)$ as $x$ approaches $a$ is equal to $L$, then we write

$$
{\color{BrickRed}\displaystyle\lim_{x \rightarrow a} f(x) = L}
$$

We read this as, “the limit as $x$ approaches $a$ of $f(x)$ equals $L$.”

This means that $f(x)$ gets closer and closer to the value $L$ as $x$ gets closer and closer to the value $a$.

That is, $y \rightarrow L$ as $x \rightarrow a$.

In this situation, we determined that

$$
\dfrac{f(3 + \Delta x) - f(3)}{\Delta x} \rightarrow 6 \ \text{as} \ \Delta x \rightarrow 0
$$

Thus, using limits and limit notation, the slope of the tangent at $x = 3$ is given by

$$
m_{\text{tangent}} = \displaystyle\lim_{\Delta x \rightarrow 0} \dfrac{f(3 + \Delta x) - f(3)}{(3 + \Delta x) - 3} = 6
$$

Generalizing the example, let $Q$ be a point on $f(x) = x^{2}$ close to $P\,(3, 9)$.

The coordinates for $Q$ are $(3 + h, f(3 + h))$, where $h$ is extremely close to zero.

The slope of the tangent $P$ is given by the general formula

$$
m_{\text{tangent}} = \displaystyle\lim_{\Delta x \rightarrow 0} \dfrac{\Delta y}{\Delta x}
$$

Substituting for $\Delta x$ and $\Delta y$, we get

$$
m_{\text{tangent}}= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(3 + h) - f(3)}{(3+h) - 3}
$$

Then, if we substitute the values of $f(3+h)$ and $f(3)$, we get the expression

$$
m_{\text{tangent}}= \displaystyle\lim_{h \rightarrow 0} \dfrac{(3+h)^2 - 9}{h}
$$

We then expand the numerator:

$$
m_{\text{tangent}}= \displaystyle\lim_{h \rightarrow 0} \dfrac{9 + 6h + h^2 - 9}{h}
$$

Simplify the numerator, we get

$$
m_{\text{tangent}}= \displaystyle\lim_{h \rightarrow 0} \dfrac{6h + h^2}{h}
$$

Then, common factoring the numerator, we get

$$
m_{\text{tangent}}= \displaystyle\lim_{h \rightarrow 0} \dfrac{h(6+h)}{h}
$$

Since $h\neq 0$, we can divide out the $h$ in the numerator and the denominator:

$$
\begin{align*} m_{\text{tangent}} &= \displaystyle\lim_{h \rightarrow 0} \dfrac{\cancel{h}(6+h)}{\cancel{h}} \\ &= \displaystyle\lim_{h \rightarrow 0} (6 + h) \end{align*}
$$

Then, we can simply evaluate by substituting $h=0$:

$$
m_{\text{tangent}}= 6
$$

This is the value of the slope that we got before.

In general, the slope of a tangent to a function (instantaneous rate of change) is defined by

$$
m_{\text{tangent}} = \displaystyle\lim_{\Delta x \rightarrow 0} \dfrac{\Delta y}{\Delta x}
$$

To determine the slope of the tangent to $y = f(x)$ at $x = a$, we can use

$$
\begin{align*} m_{\text{tangent}} \big\vert_{x = a} &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(a + h) - f(a)}{(a+h) - a} \\ &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(a + h) - f(a)}{h}, \quad \Delta x = h \end{align*}
$$

You will learn much more about limits in the study of calculus.

For now, we will use limit notation to communicate the procedure used when determining the instantaneous rate of change or the slope of a tangent. Limit notation will help distinguish this procedure from the method used to determine average rate of change or slope of a secant.

## Lesson Part 3

### Finding the Equation of a Tangent

#### Example 2 — Part A

Given the function $f(x) = x^2 + 3x$:

Find the slope of the tangent at $P\,(2,10)$.

??? success "Solution"

    Find the $y$-coordinates of the points on the curve with $x$-coordinates $2$ and $2 + h$.

    $$
    \begin{align*} f(2) &= 10 \\ f(2+h) &= (2+h)^2 + 3(2 + h) \\ &= 4 + 4h + h^2 + 6 + 3h \\ &= h^2 + 7h + 10 \end{align*}
    $$

    Now, we go through the procedure to find the slope of the tangent at point $P$:

    $$
    m = \displaystyle\lim_{h \rightarrow 0} \dfrac{f(2 + h) - f(2)}{(2+h)-2}
    $$

    Substituting for $f(2 + h)$ and $f(2)$,

    $$
    m = \displaystyle\lim_{h \rightarrow 0} \dfrac{h^2 + 7h + 10 - 10}{h}
    $$

    Simplifying the numerator,

    $$
    m = \displaystyle\lim_{h \rightarrow 0} \dfrac{h^2 + 7h}{h}
    $$

    Common factoring the numerator,

    $$
    m = \displaystyle\lim_{h \rightarrow 0} \dfrac{h(h+7)}{h}
    $$

    Reducing since $h \neq 0$,

    $$
    \begin{align*} m &= \displaystyle\lim_{h \rightarrow 0} \dfrac{\cancel{h}(h+7)}{\cancel{h}} \\ &= \displaystyle\lim_{h \rightarrow 0} (h + 7) \end{align*}
    $$

    Evaluating the limit,

    $$
    m = 7
    $$

#### Example 2 — Part B

Given the function $f(x) = x^2 + 3x$:

Find the equation of the tangent (in standard form) to the function $f(x) = x^2 + 3x$ at $P\,(2,10)$.

??? success "Solution"

    From Part A, we found that the slope of the tangent to $f(x) = x^2 + 3x$ at $P\,(2,10)$ was $7$. So, $m = 7$.

    Using the general slope formula,

    $$
    \begin{align*} m &= \dfrac{y - y_{1}}{x - x_{1}} \\ 7 &= \dfrac{y - 10}{x - 2} \\ 7x - 14 &= y - 10 \\ 7x - y - 4 &= 0 \end{align*}
    $$

    Therefore, $7x - y - 4 = 0$ is the equation of the tangent to the curve $f(x) = x^2 + 3x$ at the point $P\,(2,10)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/4c83349a-tan_equation_1.png)

    You weren't asked to do a sketch. However, a sketch is provided here, which shows the parabola $f(x) = x^2 + 3x$ and the tangent $7x - y - 4 = 0$ to the parabola at the point $P\,(2,10)$.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

In this module, we have presented an algebraic approach for determining the slope of the tangent to a function at a particular point on the function.

This is equivalent to determining the instantaneous rate of change at a particular point.

![A function y = f of x with tangent at point P (a, f of a) and secant from P to point Q (a+h, f of the quantity a+h)](../../../assets/cemc/advanced-functions-and-pre-calculus/22127eee-summary.png)

To determine the slope of the tangent to $y = f(x)$ at $x = a$, we use

$$
\begin{align*} m_{\text{tangent}} \big\vert_{x = a} &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(a + h) - f(a)}{(a + h) - a} \\ &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(a+h) - f(a)}{h}, \quad \Delta x = h \end{align*}
$$

In future modules, we will develop a second algebraic approach and consider more examples.

## Exercises

1.  Given the function, $f(x) = x^2 + 5x$:

    <!-- -->

    a.  Find the slope of the tangent at $P~(3, 24)$.
    b.  Find the equation of the tangent to the function $f(x) = x^2 + 5x$ at $P~(3, 24)$.

2.  Given the function, $f(x) = -x^2 - 6x + 7$:

    <!-- -->

    a.  Find the slope of the tangent at $x = -3$.
    b.  Find the equation of the tangent to the function $f(x) = -x^2 - 6x + 7$ at $x = -3$.

3.  Given the function, $f(x) = 3x^2 + 2x - 5$:

    <!-- -->

    a.  Find the slope of the tangent at $x = -2$.
    b.  Find the equation of the tangent to the function $f(x) = 3x^2 + 2x - 5$ at $x = -2$.

4.  Determine the coordinates of the point on $f(x) = x^2$ such that the slope of the tangent to that point is $1$.

5.  A ball is thrown into the air. The height of the ball above the ground can be modelled by the function

    $$
    h(t) = 8t - t^2, 0 \leq t \leq 8
    $$

    where $t$ is the time in seconds and $h(t)$ is the height above the ground in metres.

    <!-- -->

    a.  Determine the average velocity of the ball from $t = 1$ to $t = 3$ seconds.
    b.  Determine the instantaneous velocity of the ball at $t = 3$ seconds. Remember that the instantaneous velocity is the slope of the tangent.

??? success "Answers"

    1.  <!-- -->

        a.  $11$
        b.  $11x - y - 9 = 0$ or $y = 11x - 9$

    2.  <!-- -->

        a.  $0$
        b.  $y - 16 = 0$ or $y = 16$

    3.  <!-- -->

        a.  $-10$
        b.  $10x + y + 17 = 0$ or $y = -10x - 17$

    4.  $\left( \dfrac{1}{2}, \dfrac{1}{4} \right)$

    5.  <!-- -->

        a.  $4$ metres per second
        b.  $2$ metres per second

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Note that $f(-3) = 16$. Let $h$ be some small increment; then

            $$
            f(3 + h) = -(3 + h)^2 - 6(3 + h) + 7 = -(9 - 6h + h^2) + 18 - 6h + 7 = -h^2 + 16
            $$

            Using the formula for calculating the slope of the tangent,

            $$
            \begin{align*} m &= \lim_{h \to 0} ~ \dfrac{f(-3 + h) - f(-3)}{-3 + h - (-3)} \\ &= \lim_{h \to 0} ~ \dfrac{-(h^2 + 16) - 16}{h} \\ &= \lim_{h \to 0} ~ \dfrac{-h^2}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\cancel{h}(-h)}{\cancel{h}} \\ &= \lim_{h \to 0} ~ (-h) \\ &= 0 \end{align*}
            $$

        b.  From part a), the slope of the tangent is $m = 0$, and $P\Big( -3, f(-3) \Big) = P~(-3, 16)$ is a point on the line. Thus,

            $$
            \begin{align*} y &= mx + b \\ 16 &= (0)(-3) + b \\ b &= 16 \\ \end{align*}
            $$

            Therefore, the equation of the tangent at $P~(-3, 16)$ is $y = 16$ or $y - 16 = 0$. The tangent is thus a horizontal line; since the parabola is opening downward, this means that a maximum point occurs at $x = -3$.

    3.  There is no solution provided for this question.

    4.  Let the $x$-coordinate of the required point be $a$. Then, the point is $P~\left(a, a^2\right)$.

        Let $Q$ be the point $\Big( a + h, \left( a + h \right)^2 \Big)$.

        Then, $\displaystyle \lim_{h \to 0} ~ \dfrac{f(a + h) - f(a)}{(a + h) - a}$ is the slope of the tangent at $P~\left(a, a^2 \right)$. Evaluating,

        $$
        \begin{align*} \lim_{h \to 0} ~ \frac{f(a + h) - f(a)}{h} &= \lim_{h \to 0} ~ \dfrac{(a + h)^2 - a^2}{(a + h) - a} \\ &= \lim_{h \to 0} ~ \dfrac{a^2 + 2ah + h^2 - a^2}{h} \\ &= \lim_{h \to 0} ~ \dfrac{2ah + h^2}{h} \\ &= \lim_{h \to 0} ~ \dfrac{h(2a + h)}{h} \\ &= \lim_{h \to 0} ~ (2a + h) \\ &= 2a \end{align*}
        $$

        But, the slope of the tangent at $(a, a^2)$ is $1$; equating the two values gives $2a = 1$ and hence $a = \frac{1}{2}$. Therefore, the point of tangency is $\left( \dfrac{1}{2}, \left( \dfrac{1}{2} \right)^2 \right) = \left( \dfrac{1}{2}, \dfrac{1}{4} \right)$.

    5.  There is no solution provided for this question.
