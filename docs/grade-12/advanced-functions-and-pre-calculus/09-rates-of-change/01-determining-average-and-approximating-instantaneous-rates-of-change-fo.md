---
title: "Determining Average and Approximating Instantaneous Rates of Change for Linear, Polynomial, and Rational Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/39/assignments/310"
course: "Advanced Functions and Pre-Calculus"
---

# Determining Average and Approximating Instantaneous Rates of Change for Linear, Polynomial, and Rational Functions

## Lesson Part 1

### Introduction

In this module, we will examine average rate of change and instantaneous rate of change, making connections to the slope of secants and tangents.

A rate of change is a measure of the change in the dependent variable, $\Delta y$, with respect to a change in the independent variable, $\Delta x$. When we calculate the slope of a line segment, we are calculating the rate of change of $y$ with respect to $x$.

We are interested in examining two types of rates of change.

The first is average rate of change which is measured over an interval.

The second is instantaneous rate of change which is measured at a particular instant.

### Secants and Tangents

A secant is a line which passes through a curve in at least two distinct points.

![The distinct points are (x1, y1) and (x2, y2).](../../../assets/cemc/advanced-functions-and-pre-calculus/8135af4c-secant_1.png)

More than one secant can be drawn through a point on a curve.

A secant through a single point is not unique.

The slope of the secant between two points represents the average rate of change and can be found as follows:

$$
\begin{align*} m_{\text{secant}} &= \text{average rate of change} \\ &= \dfrac{\Delta y}{\Delta x} \\ &= \dfrac{y_{2} - y_{1}}{x_{2} - x_{1}} \end{align*}
$$

![Two secants defined by three distinct points on a concave up curve with one point common to both.](../../../assets/cemc/advanced-functions-and-pre-calculus/f25373f1-secant_2.png)

The notation $m_{\text{secant}}$ is read “$m$ subscript secant” and is used to represent the slope of the secant.

For something like $m_{PQ}$, we read “$m$ subscript $PQ$.” This notation denotes the slope of a secant through $PQ$.

A tangent is a line which touches a curve at a point.

The point is called a point of tangency. At the point of tangency, the tangent (line) does not cross the curve but it may or may not cross the curve at some other point.

On the diagram, the line is tangent to the curve at point $P$ and crosses the curve at point $Q$.

The line is not tangent to the curve at point $Q$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/e5c94914-cubic_tangent.png)

A tangent most resembles the curve near the point of tangency.

The slope of the tangent to a specific point on the curve represents the instantaneous rate of change of the curve at that point.

This idea will be pursued later in the module.

### Rates of Change for Linear Functions

Consider the linear function $y = 2x -2$.

A graph of $y = 2x - 2$ is shown with three specific points $P\,(0,-2)$, $Q\,(3,4)$, and $R\,(5,8)$ also plotted on the graph.

$$
\begin{align*} m_{\text{PQ}} &= \dfrac{4+2}{3-0}= 2 \\ m_{\text{PR}} &= \dfrac{8+2}{5-0}= 2 \\ m_{\text{QR}} &= \dfrac{8-4}{5-3}= 2 \end{align*}
$$

![Graph of y = 2x -2, with the three points P(0,-2), Q(3,4), and R(5,8).](../../../assets/cemc/advanced-functions-and-pre-calculus/5d0373c1-linear_function.png)

Again, the notation $m_{\text{PQ}}$ is read “$m$ subscript $PQ$” and is used to represent the slope of the secant through $PQ$.

The slope of every line segment contained on the line $y = 2x - 2$ is the same as the slope of the line.

In fact, the average rate of change for any two points on a linear function is constant.

The average rate of change for a linear function is the same as the slope of the line segment which, in turn, is the same as the slope of the linear function.

It follows that the instantaneous rate of change at any point on the linear function is also the same as the average rate of change between any two points on the line.

However, finding the average rate of change and the instantaneous rate of change of a curve presents a different challenge: the slope is not constant at every point.

## Lesson Part 2

### Golf Anyone?

On a displacement-time graph, the slope of the secant (or average rate of change) represents the average velocity.

$$
\begin{align*} m_{\text{secant}} &= \ \text{average rate of change} \\ &= \ \text{average velocity} \\ &= \dfrac{\text{change in displacement}}{\text{change in time}} \\ &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s_{2} - s_{1}}{t_{2} - t_{1}} \end{align*}
$$

Consider data for the trajectory of a golf ball being struck off the ground.

The table summarizes the height of the ball (measured in metres) with respect to time (measured in seconds).

| Time $t$ (seconds) | Height $s(t)$ (metres) |
| --- | --- |
| $0$ | $0$ |
| $1$ | $34.3$ |
| $2$ | $58.8$ |
| $3$ | $73.5$ |
| $4$ | $78.4$ |
| $5$ | $73.5$ |
| $6$ | $58.8$ |
| $7$ | $34.3$ |
| $8$ | $0$ |

![height vs time graph of the trajectory of a golf ball](../../../assets/cemc/advanced-functions-and-pre-calculus/248bc747-golf_ball.png)

A secant which passes through $(1,34.3)$ and $(2,58.8)$ is shown on the graph of the data.

Algebraically, the average rate of change or average velocity between $1$ and $2$ seconds can be calculated by finding the slope of the secant between the points $(1,34.3)$ and $(2,58.8)$:

$$
\begin{align*} m_{\text{secant}} &= \text{average velocity} \\ &= \dfrac{\text{change in displacement}}{\text{change in time}} \\ &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{58.8 - 34.3}{2-1} \\ &= 24.5 \ \text{m/s} \end{align*}
$$

### Examples

#### Example 1 — Part A

The table contains data relating the height of a golf ball, $s(t)$ in metres, with respect to the time, $t$ in seconds, after the ball was struck.

|   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Time $t$ (seconds) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| Height $s(t)$ (metres) | $0$ | $34.3$ | $58.8$ | $73.5$ | $78.4$ | $73.5$ | $58.8$ | $34.3$ | $0$ |

Sketch the graph and then draw the secant between the points located at $2$ and $3$ seconds.

??? success "Solution"

    A secant through $(2,58.8)$ and $(3,73.5)$ is drawn on the graph.

    ![plotted trajectory of golf ball, with secant passing through (2,58.8) and (3, 73.5)](../../../assets/cemc/advanced-functions-and-pre-calculus/a347408f-golf_ball2.png)

#### Example 1 — Part B

The table contains data relating the height of a golf ball, $s(t)$ in metres, with respect to the time, $t$ in seconds, after the ball was struck.

|   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Time $t$ (seconds) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| Height $s(t)$ (metres) | $0$ | $34.3$ | $58.8$ | $73.5$ | $78.4$ | $73.5$ | $58.8$ | $34.3$ | $0$ |

Calculate the average rate of change, or the average velocity, between $2$ and $3$ seconds.

??? success "Solution"

    Using the points $(2,58.8)$ and $(3,73.5)$, we can calculate the slope of the secant. This is the average rate of change (or average velocity) between these two points.

    $$
    \begin{align*} m_{\text{secant}} &= \ \text{average velocity} \\ &= \dfrac{\text{change in displacement}}{\text{change in time}} \\ &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{73.5 - 58.8}{3-2} \\ &= 14.7 \ \text{m/s} \end{align*}
    $$

    This average velocity is different from the average velocity between $1$ and $2$ seconds that was calculated earlier.

### Check Your Understanding A

#### Question

The height, $h$, in metres of an object above the ground at time, $t$, in seconds is shown in the table below.

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Time (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| Height (m) | $0$ | $43$ | $92$ | $147$ | $208$ | $275$ | $348$ |

Determine the average velocity of the object between $t=4~\text{s}$ and $t= 6~\text{s}$.

??? success "Answer"

    $\text{average velocity} = 70~\text{m/s}$

    **Feedback**

    When $t=4~\text{s}$, $h=208~\text{m}$.\
    When $t=6~\text{s}$, $h=348~\text{m}$.

    $\begin{aligned} \text{average velocity} &= \left(\dfrac{\Delta h}{\Delta s}\right)_{\text{avg}} \\ &= \dfrac{348~\text{m}-208~\text{m}}{6~\text{s}-4~\text{s}} \\ &= \dfrac{140~\text{m}}{2~\text{s}} \\ &= 70~\text{m/s} \end{aligned}$

## Lesson Part 3

### Modelling the Data Algebraically

Now suppose that the height of the golf ball at any time, $t$ in seconds, is given by the formula $s(t) = -4.9t^2 + 39.2t$, where $s(t)$ is measured in metres.

For example, the height after $2$ seconds is equal to $s(2) = -4.9(2)^2 + 39.2(2) = 58.8 \ \text{m}.$

This is the value we had in our table when $t = 2$ seconds.

Using this algebraic model, we are able to find the average velocity over any time interval.

In particular, we can find the average velocity over the interval from $t = 3$ to $t = 3.5$ seconds.

The height of the golf ball at $t = 3$ seconds is $s(3) = 73.5$ m and the height of the golf ball at $t = 3.5$ seconds is $s(3.5) = 77.175$ m.

We can now calculate the average velocity over this time interval as follows:

$$
\begin{align*} \text{average velocity} &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s(3.5) - s(3)}{3.5-3} \\ &= \dfrac{77.175 - 73.5}{0.5} \\ &= 7.35 \ \text{m/s} \end{align*}
$$

Notice that we picked a reasonably small time interval: $\Delta t = 3.5 - 3 = 0.5$ seconds.

The sketch shows the function $s(t) = -4.9t^2 + 39.2t$.

The tangent to the point $\left( 3, 73.5 \right)$ is shown on the graph.

The sketch also includes a secant drawn for the interval from $t = 3$ to $t = 3.5$ seconds.

![Notice the slope of the tangent is steeper than the slope of the secant.](../../../assets/cemc/advanced-functions-and-pre-calculus/78c99f32-secant_from_3.png)

### Approximating the Slope of the Tangent

If we draw a secant for the time interval from $t = 3$ to $t = 3.1$ seconds, the slope of the secant will more closely resemble the slope of the tangent at $t = 3$ seconds.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/674d727a-secant_from_3b.png)

Using the time interval from $3$ to $3.1$ seconds gives $\Delta t = 3.1 - 3 = 0.1$.

Since $s(3.1) = -4.9(3.1)^2 + 39.2(3.1) = 74.431$ m,

$m_{\text{secant}} = \ \text{average velocity} = \dfrac{\Delta s}{\Delta t} = \dfrac{s(3.1) - s(3)}{3.1 - 3} = \dfrac{74.431 - 73.5}{0.1} = 9.31 \ \text{m/s}$

Let's get even closer to $t=3$. Now, let's try it with a smaller time interval from $3$ to $3.01$ seconds.

This gives $\Delta t = 3.01 - 3 = 0.01$.

Since $s(3.01) = -4.9(3.01)^2 + 39.2(3.01) = 73.59751 \ \text{m},$

$m_{\text{secant}} = \text{average velocity} = \dfrac{\Delta s}{\Delta t} = \dfrac{s(3.01) - s(3)}{3.01 - 3} = \dfrac{73.59751 - 73.5}{0.01} = 9.751 \ \text{m/s}$

Lastly, let's try our calculation with an even smaller time interval from $3$ to $3.001$ seconds.

This gives $\Delta t = 3.001 - 3 = 0.001$.

Since $s(3.001) = -4.9(3.01)^2 + 39.2(3.01)= 73.5097951 \ \text{m}$,

$$
\begin{align*} m_{\text{secant}} &= \text{average velocity} \\ &= \dfrac{\Delta s}{\Delta t} \\ &= \dfrac{s(3.001) - s(3)}{3.001 - 3} \\ &= \dfrac{73.5097951 - 73.5}{0.001} \\ &= 9.7951 \ \text{m/s} \end{align*}
$$

### Summarizing Our Results

The table shows the results of our previous calculations and one other calculation that has been done in the same way as the previous results.

| Interval | $\Delta t$ | Average Velocity |
| --- | --- | --- |
| $t = 3$ to $t = 3.5$ seconds | $0.5 \ \text{s}$ | $7.35 \ \text{m/s}$ |
| $t = 3$ to $t = 3.1$ seconds | $0.1 \ \text{s}$ | $9.31 \ \text{m/s}$ |
| $t = 3$ to $t = 3.01$ seconds | $0.01 \ \text{s}$ | $9.75 \ \text{m/s}$ |
| $t = 3$ to $t = 3.001$ seconds | $0.001 \ \text{s}$ | $9.7951 \ \text{m/s}$ |
| $t = 3$ to $t = 3.0001$ seconds | $0.0001 \ \text{s}$ | $9.79951 \ \text{m/s}$ |

As $\Delta t$ becomes smaller and smaller, the average velocity appears to be approaching a certain value.

Graphically, each successive secant is getting closer and closer to the tangent at $t = 3$ seconds.

More specifically, as $\Delta t$ becomes smaller and smaller,

<!-- -->

-   the secant more closely resembles the tangent to the curve at the point $\left(3,73.5\right)$,
-   the average rate of change becomes a better approximation for the instantaneous rate of change at $t = 3$ seconds, and
-   the average velocity becomes a better approximation for the instantaneous velocity at $t = 3$ seconds.

One final note is appropriate here. We could also approach $t = 3$ from below.

That is, we could look at time intervals from $t = 2.9$ to $t = 3$ seconds, $t = 2.99$ to $t = 3$ seconds, and $t = 2.999$ to $t = 3$ seconds.

We would obtain similar results.

## Lesson Part 4

### Generalizing Our Results

It is reasonable to *approximate* the instantaneous rate of change at $x = a$ by adding a small increment, such as $0.001$, for example, to the independent variable. That is, using $\Delta x = 0.001$.

Then, the slope of the secant between the points $\left(a, f(a)\right)$ and $\left(a + 0.001, f(a + 0.001)\right)$ can be found using our slope calculation:

$$
\begin{align*} \text{Instantaneous Rate of Change} &= \dfrac{\Delta f}{\Delta x} \\ &= \dfrac{f(a + 0.001) - f(a)}{a + 0.001 - a} \\ &= \dfrac{f(a + 0.001) - f(a)}{0.001} \end{align*}
$$

The slope of the secant between the points $\left(a, f(a)\right)$ and $\left(a + 0.001, f(a + 0.001)\right)$ is a reasonable approximation of the slope of the tangent at $\left(a,f(a)\right)$.

### Examples

#### Example 2 — Part A

A kettle is used to heat water. The equation $T(t) = \dfrac{110t + 800}{t + 40}, 0 \leq t \leq 320$, expresses the temperature, $T$, in degrees Celsius, as a function of time, $t$, in seconds.

Calculate the average rate of change in temperature from $t = 40$ to $t = 50$ seconds.

??? success "Solution"

    Calculating the temperature at $t = 40$ and $t = 50$,

    $$
    T(40) = \dfrac{110(4) + 800}{40+40} = 65^{\circ}\text{C}
    $$

    and

    $$
    T(50) = \dfrac{110(50) + 800}{50+40} = 70^{\circ}\text{C}
    $$

    Then, $m_{\text{secant}} = \text{average rate of change} = \dfrac{\Delta T}{\Delta t} = \dfrac{T(50) - T(40)}{50 - 40} = 0.5^{\circ} \text{C}/s.$

#### Example 2 — Part B

A kettle is used to heat water. The equation $T(t) = \dfrac{110t + 800}{t + 40}, 0 \leq t \leq 320$, expresses the temperature, $T$, in degrees Celsius, as a function of time, $t$, in seconds.

Approximate the instantaneous rate of change in temperature at $40$ seconds, rounded to three decimal places.

??? success "Solution"

    We could, again, go through a series of approximations. But as we discussed earlier, if we choose an increment where $\Delta t = 0.001$ seconds, we'll get a reasonable estimate for the instantaneous rate of change. So, using $\Delta t = 0.001$, $T(40.001) = \dfrac{110(40.001) + 800}{40.001 + 40} \approx 65.0006^{\circ}\text{C}$.

    $$
    \begin{align*} \text{The approximated instantaneous rate of change} &= \dfrac{\Delta T}{\Delta t} \\ &= \dfrac{T(40.001) - T(40)}{40.001 - 40} \\ &= 0.562^{\circ}\text{C}/s \end{align*}
    $$

    ![Graph of the function T(t) with a tangent at 40 seconds and a secant from t = 40 to t = 50](../../../assets/cemc/advanced-functions-and-pre-calculus/04835471-kettle_example.png)

    A sketch of the function is shown, which also includes a tangent drawn at the point $(40, 65)$.

    The slope of the secant is $0.5^{\circ}\text{C}/s$ and the approximate (estimated) slope of the tangent is $0.562^{\circ}\text{C}/s$.

#### Example 2 — Part C

A kettle is used to heat water. The equation $T(t) = \dfrac{110t + 800}{t + 40}, 0 \leq t \leq 320$, expresses the temperature, $T$, in degrees Celsius, as a function of time, $t$, in seconds.

What is the significance of the difference between the average rate of change in Part A and the approximation of the instantaneous rate of change at $t = 40$ seconds in Part B?

??? success "Solution"

    As $\Delta t$ becomes smaller, the slope of the secant (or average rate of change) more closely resembles the slope of the tangent (or instantaneous rate of change), as we have discussed.

### Check Your Understanding B

#### Question

The height of a golf ball at any time, $t$, in seconds is given by the formula

$s(t)=-5t^{2}+40t$, $0 \le t \le 8$

where $s(t)$ is measured in metres.

<!-- -->

a.  Calculate the average velocity of the golf ball over the interval $t=6$ to $t=7$ seconds.
b.  Estimate the instantaneous velocity of the golf ball at $t=3.7$ seconds, using $\Delta t=0.001$ seconds.

??? success "Answer"

    <!-- -->

    a.  $\text{average velocity}= -25~\text{m/s}$
    b.  $\text{instantaneous velocity}= 3~\text{m/s}$

    **Feedback**

    a\. Calculating the velocity at $t=6$ and $t=7$ seconds,

    $\begin{aligned} s(6)=-5(6)^{2}+40(6)&=60~\text{m} \\ s(7)=-5(7)^{2}+40(7)&=35~\text{m} \end{aligned}$

    Then,

    $\begin{aligned} m_{\text{secant}} &= \text{average velocity} \\ &=\left(\dfrac{\Delta s}{\Delta t}\right)_{\text{avg}} \\ &=\dfrac{s(7)-s(6)}{7-6} \\ &=\dfrac{35-60}{1} \\ &=-25~\text{m/s} \end{aligned}$

    b\. Calculating the velocity at $t=3.7$ seconds and using an increment of $\Delta t=0.001$ and approaching from the right,

    $\begin{aligned} s(3.7)&=-5(3.7)^{2}+40(3.7) =79.55\text{m} \\ s(3.701)&=-5(3.701)^{2}+40(3.701) =79.552995~\text{m} \end{aligned}$

    Then,

    $\begin{aligned} \text{estimated instantaneous velocity} &= \left(\dfrac{\Delta s}{\Delta t}\right)_{\text{est. inst.}} \\ &=\dfrac{s(3.701)-s(3.7)}{3.701-3.7} \\ &=\dfrac{79.552995-79.55}{0.001} \\ &\approx 3.0~\text{m/s} \end{aligned}$

### Summary

In this module, we have

<!-- -->

-   looked at secants and tangents to curves,
-   discussed average rates of change and instantaneous rates of change,
-   calculated the average rate of change,
-   approximated instantaneous rate of change giving a method, and
-   applied rates of change to several example applications.

![A graph showing the difference between the secant at two points and the tangent at a single point.](../../../assets/cemc/advanced-functions-and-pre-calculus/0700e9a0-summary.png)

We will continue this discussion in future modules.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |

## Review

### Question 01

The height, $h$, in metres of an object above the ground at time, $t$, in seconds is shown in the table below.

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Time (s) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| Height (m) | $0$ | $43$ | $92$ | $147$ | $208$ | $275$ | $348$ |

Determine the average velocity of the object between $t=4~\text{s}$ and $t= 6~\text{s}$.

??? success "Answer"

    $\text{average velocity} = 70~\text{m/s}$

    **Feedback**

    When $t=4~\text{s}$, $h=208~\text{m}$.\
    When $t=6~\text{s}$, $h=348~\text{m}$.

    $\begin{aligned} \text{average velocity} &= \left(\dfrac{\Delta h}{\Delta s}\right)_{\text{avg}} \\ &= \dfrac{348~\text{m}-208~\text{m}}{6~\text{s}-4~\text{s}} \\ &= \dfrac{140~\text{m}}{2~\text{s}} \\ &= 70~\text{m/s} \end{aligned}$

### Question 02

The height of a golf ball at any time, $t$, in seconds is given by the formula

$s(t)=-5t^{2}+40t$, $0 \le t \le 8$

where $s(t)$ is measured in metres.

<!-- -->

a.  Calculate the average velocity of the golf ball over the interval $t=6$ to $t=7$ seconds.
b.  Estimate the instantaneous velocity of the golf ball at $t=3.7$ seconds, using $\Delta t=0.001$ seconds.

??? success "Answer"

    <!-- -->

    a.  $\text{average velocity}= -25~\text{m/s}$
    b.  $\text{instantaneous velocity}= 3~\text{m/s}$

    **Feedback**

    a\. Calculating the velocity at $t=6$ and $t=7$ seconds,

    $\begin{aligned} s(6)=-5(6)^{2}+40(6)&=60~\text{m} \\ s(7)=-5(7)^{2}+40(7)&=35~\text{m} \end{aligned}$

    Then,

    $\begin{aligned} m_{\text{secant}} &= \text{average velocity} \\ &=\left(\dfrac{\Delta s}{\Delta t}\right)_{\text{avg}} \\ &=\dfrac{s(7)-s(6)}{7-6} \\ &=\dfrac{35-60}{1} \\ &=-25~\text{m/s} \end{aligned}$

    b\. Calculating the velocity at $t=3.7$ seconds and using an increment of $\Delta t=0.001$ and approaching from the right,

    $\begin{aligned} s(3.7)&=-5(3.7)^{2}+40(3.7) =79.55\text{m} \\ s(3.701)&=-5(3.701)^{2}+40(3.701) =79.552995~\text{m} \end{aligned}$

    Then,

    $\begin{aligned} \text{estimated instantaneous velocity} &= \left(\dfrac{\Delta s}{\Delta t}\right)_{\text{est. inst.}} \\ &=\dfrac{s(3.701)-s(3.7)}{3.701-3.7} \\ &=\dfrac{79.552995-79.55}{0.001} \\ &\approx 3.0~\text{m/s} \end{aligned}$

### Question 03

A kettle is used to boil water. The equation

$T(t)=\dfrac{110t+1120}{t+56}$, $0 \le t \le 448$

expresses the temperature, $T$, in degrees Celsius, as function of time, $t$, in seconds.

<!-- -->

a.  Calculate the average rate of change in temperature from $t=13$ to $t=18$ seconds.
b.  Estimate the instantaneous rate of change in temperature at $t=177$ seconds, using $\Delta t=0.001$ seconds.

??? success "Answer"

    <!-- -->

    a.  $\text{average rate of change}= 0.99~^{\circ}\text{C/s}$
    b.  $\text{instantaneous rate of change}= 0.09~^{\circ}\text{C/s}$

    **Feedback**

    a\. Calculating the temperature at $t=13$ and $t=18$ seconds,

    $\begin{aligned} s(13)=\dfrac{110(13)+1120}{(13)+56}&=36.95652~^{\circ}\text{C} \\ s(18)=\dfrac{110(18)+1120}{(18)+56}&=41.89189~^{\circ}\text{C} \end{aligned}$

    Then,

    $\begin{aligned} m_{\text{secant}} &= \text{average rate of change} \\ &=\left(\dfrac{\Delta T}{\Delta t}\right)_{\text{avg}} \\ &=\dfrac{T(18)-T(13)}{18-13} \\ &=\dfrac{41.89189-36.95652}{5} \\ & \approx 0.99~^{\circ}\text{C/s} \end{aligned}$

    b\. Calculating the temperature at $t=177$ seconds and using an increment of $\Delta t=0.001$

    $\begin{aligned} s(177)&=\dfrac{110(177)+1120}{(177)+56}=88.3691~^{\circ}\text{C} \\ s(177.001)&=\dfrac{110(177.001)+1120}{(177.001)+56}=88.36919~^{\circ}\text{C} \end{aligned}$

    Then,

    $\begin{aligned} \text{estimated instantaneous rate of change} &= \left(\dfrac{\Delta T}{\Delta t}\right)_{\text{est. inst.}} \\ &=\dfrac{s(177.001)-s(177)}{177.001-177} \\ &=\dfrac{88.36919-88.3691}{0.001} \\ &\approx 0.09~^{\circ}\text{C/s} \end{aligned}$

## Exercises

1.  The percentage of a drug in the bloodstream with respect to time after it was taken orally is given in the table below.

    |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Time, $t$<br> (h) | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
    | Drug, $P$<br> (%) | $0$ | $3.5$ | $2.8$ | $2.1$ | $1.6$ | $1.3$ | $1.1$ | $1.0$ | $0.9$ | $0.8$ | $0.7$ | $0.6$ | $0.6$ |

    <!-- -->

    a.  Draw a graph to represent the given data.
    b.  Draw the secant from $(3, 2.1)$ to $(4, 1.6)$.
    c.  Determine the average rate of change in the percentage of the drug in the bloodstream from $3$ to $4$ hours. Include units in your answer.

2.  Given the function $f(x) = 2x^3+3x^2-2x$:

    <!-- -->

    a.  Find the average rate of change of the function $f(x)$ from $x = 1$ to $x = 2$.
    b.  Find the average rate of change of the function $f(x)$ from $x = 1$ to $x = 1.1$.
    c.  Find the average rate of change of the function $f(x)$ from $x = 1$ to $x = 1.01$.
    d.  Find the average rate of change of the function $f(x)$ from $x = 1$ to $x = 1.001$.
    e.  Using the results from parts b) to d), approximate the instantaneous rate of change of $f(x)$ at $x = 1$.

3.  Given the function $g(x) = \dfrac{2x+3}{x-1}$:

    <!-- -->

    a.  Find the average rate of change of the function $g(x)$ from $x = 3$ to $x = 5$.
    b.  Approximate the instantaneous rate of change of $g(x)$ at $x = 3$, rounded to two decimal places.

4.  An object is fired upward into the air from a platform. The object's height above the ground is modeled by

    $$
    h(t) = -5t^2 + 50t + 1
    $$

    where $h$ is the height in metres, and $t$ is the time in seconds since the object was launched.

    <!-- -->

    a.  Determine the average velocity between $4$ seconds and $4.1$ seconds. That is, determine the average rate of change of height between $4$ seconds and $4.1$ seconds. Include units.
    b.  Determine the average velocity between $4$ seconds and $4.01$ seconds. Include units.
    c.  Explain how you could approximate the instantaneous rate of change at $x = a$.
    d.  Approximate the instantaneous rate of change of the height of the object rounded to three decimal places, or, equivalently, the instantaneous velocity at which the object is moving, $4$ seconds after it is launched.

5.  The graph shows the trajectory of a soccer ball as it travels through the air after being kicked. The height, $h$, of the soccer ball is measured in metres, $m$, and the time, $t$, is measured in seconds.\
    ![Parabola with vertex at (5,6), zeroes at (0,0) and (10,0), opening down](../../../assets/cemc/advanced-functions-and-pre-calculus/2dde47a5-exercise5.png)\
    Describe the graphical feature (maximum/minimum point or increasing/decreasing intervals) and the sign of the slope of the tangent lines (positive/negative/zero) for the intervals in the chart given below.

    | Interval | Graphical Feature | Sign of Slope of Tangent Line |
    | --- | --- | --- |
    | $0$ s to $5$ s |   |   |
    | at $5$ s |   |   |
    | $5$ s to $10$ s |   |   |

??? success "Answers"

    1.  <!-- -->

        a.  ![Scatter plot of points given in question](../../../assets/cemc/advanced-functions-and-pre-calculus/f56e2e54-answer1a.png)
        b.  ![Scatter plot from part a with line drawn through (3,2.1) and (4,1.6)](../../../assets/cemc/advanced-functions-and-pre-calculus/baf807f2-answer1b.png)
        c.  $-0.5\%$ per hour

    2.  <!-- -->

        a.  $21$
        b.  $10.92$
        c.  $10.092$
        d.  $10.009$
        e.  $10$

    3.  <!-- -->

        a.  $-0.625$
        b.  Answers will vary; approximately $-1.25$

    4.  <!-- -->

        a.  $9.5$ metres per second
        b.  $9.95$ metres per second
        c.  See solutions.
        d.  $9.995$ metres per second, rounded to three decimal places.

    5.  &nbsp;

        | Interval | Graphical Feature | Sign of Slope of Tangent Line |
        | --- | --- | --- |
        | $0$ s to $5$ s | Increasing Interval | Positive |
        | at $5$ s | Maximum Point | Zero |
        | $5$ s to $10$ s | Decreasing Interval | Negative |

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Note that we may factor $f(x) = 2x^3 + 3x^2 - 2x = x(2x^2 + 3x - 2)$ to obtain $f(x) = x(2x - 1)(x + 2)$.

        <!-- -->

        a.  Since $f(1) = 2(1)^3 + 3(1)^2 - 2(1) = 3$ and $f(2) = 2(2)^3 + 3(2)^2 - 2(2) = 24$, the average rate of change is

            $$
            \frac{f(2) - f(1)}{2 - 1} = \frac{24 - 3}{1} = 21
            $$

        b.  Since $f(1.1) = 2(1.1)^3 + 3(1.1)^2 - 2(1.1) = 4.092$, the average rate of change is

            $$
            \frac{f(1.1) - f(1)}{1.1 - 1} = \frac{4.092 - 3}{0.1} = \frac{1.092}{0.1} = 10.92
            $$

        c.  Since $f(1.01) = 2(1.01)^3 + 3(1.01)^2 - 2(1.01) = 3.100902$, the average rate of change is

            $$
            \frac{f(1.01) - f(1)}{1.01 - 1} = \frac{3.100902 - 3}{0.01} = \frac{1.092}{0.1} = 10.092
            $$

        d.  To calculate $f(0.001)$ we can substitute into the factored form of $f(x)$ to obtain:

            $$
            \begin{align*} f(1.001) &= (1.001)(2(1.001) - 1)(1.001 + 2) \\ &= (1.001)(1.002)(3.001) \\ &= 3.010009002 \end{align*}
            $$

            Thus, the average rate of change is

            $$
            \frac{f(1.001) - f(1)}{1.001 - 1} = \frac{3.010009002 - 3}{0.001} = \frac{0.010009002}{0.001} \approx 10.009002
            $$

        e.  From the results in parts a) to d), increasing the accuracy of the approximation results in the values appearing to approach a value of $10$. Thus, a good approximation for the instantaneous rate of change seems to be $10$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  At $t = 4$ seconds, the height is $h(4) = -5(4)^2 + 50(4) + 1 = 121$ metres.

            At $t = 4.1$ seconds, the height is $h(4.1) = -5(4.1)^2 + 50(4.1) + 1 = 121.95$ metres.

            Using the formula for the slope of the secant line, the average rate of change/average velocity is

            $$
            \begin{align*} m_{\text{secant}} &= \dfrac{\Delta{h}}{\Delta{t}} \\ &= \dfrac{h(4.1) - h(4)}{4.1 - 4} \\ &= \dfrac{121.95 - 121}{0.1} \\ &= 9.5~\text{m/s} \end{align*}
            $$

        b.  At $t = 4$ seconds, the height is $h(4) = -5(4)^2 + 50(4) + 1 = 121$ metres.

            At $t = 4.01$ seconds, the height is $h(4.01) = -5(4.01)^2 + 50(4.01) + 1 = 121.0995$ metres.

            Using the formula for the slope of the secant line, the average rate of change/average velocity is

            $$
            \begin{align*} m_{\text{secant}} &= \dfrac{\Delta{h}}{\Delta{t}} \\ &= \dfrac{h(4.01) - h(4)}{4.01 - 4} \\ &= \dfrac{121.0995 - 121}{0.01} \\ &= 9.95~\text{m/s} \end{align*}
            $$

        c.  One way to approximate the instantaneous rate of change at $x = a$ is to add a very small increment, say $0.001$, to the value, $a$, of the independent variable, $x$, and then calculate the slope of the secant line between the points $\big(a, f(a) \big)$ and $\big(a + 0.001, f(a + 0.001) \big)$. That is,

            $$
            \text{Instantaneous Rate of Change} \approx \dfrac{f(a + 0.001) - f(a)}{a + 0.001 - a} = \dfrac{f(a + 0.001) - f(a)}{0.001}
            $$

        d.  At $t = 4$ seconds, the height is $h(4) = -5(4)^2 + 50(4) + 1 = 121$ metres.

            At $t = 4.001$ seconds, the height is $h(4.001) = -5(4.001)^2 + 50(4.001) + 1 = 121.009995$ metres.

            Using the formula for the slope of the secant line, an approximation for the instantaneous rate of change is

            $$
            \begin{align*} \text{Instantaneous Rate of Change} &\approx \dfrac{h(4.001) - h(4)}{4.001 - 4} \\ &= \dfrac{121.009995 - 121}{0.001} \\ &\approx 9.995~\text{m/s}, \text{rounded to three decimal places} \end{align*}
            $$

    5.  There is no solution provided for this question.
