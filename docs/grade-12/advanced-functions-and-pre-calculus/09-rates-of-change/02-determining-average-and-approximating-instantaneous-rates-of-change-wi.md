---
title: "Determining Average and Approximating Instantaneous Rates of Change with Exponential and Trigonometric Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/39/assignments/311"
course: "Advanced Functions and Pre-Calculus"
---

# Determining Average and Approximating Instantaneous Rates of Change with Exponential and Trigonometric Functions

## Lesson Part 1

### Introduction

In a previous module, we provided definitions of secants and tangents. We'd just like to start this module with a quick reminder. Recall the following definitions:

A secant is a line that passes through a curve in at least two distinct points.

A secant through a single point is not unique.

The slope of the secant between two points represents the average rate of change.

![Secant to a curve though two distinct points (x1,y1) and (x2,y2).](../../../assets/cemc/advanced-functions-and-pre-calculus/56b82656-secant_tangent_1.png)

$$
\begin{align*} m_{\text{secant}} &= \text{average rate of change} \\ &= \dfrac{\Delta y}{\Delta x} \\ &= \dfrac{y_2 - y_1}{x_2 - x_1} \end{align*}
$$

A tangent is a line which touches a curve at a point.

It does not cross the curve at that point if extended.

A tangent resembles the curve near that point.

A tangent to a single point is unique.

![A tangent to a curve at (x1,x2) and a secant to the curve though two distinct points (x1,y1) and (x2,y2)](../../../assets/cemc/advanced-functions-and-pre-calculus/f89d109e-secant_tangent_2.png)

The slope of the tangent at a single point represents the instantaneous rate of change of the function at that point.

$$
m_{\text{tangent}} = \text{instantaneous rate of change}
$$

In this module, we will continue our discussion of average rate of change and instantaneous rate of change.

We will discuss possible methods which can be used to approximate the instantaneous rate of change at a particular point given data or a graph with discrete data points for which no algebraic model or formula is given.

We will complete this module by looking at examples of algebraic models which involve trigonometric functions and exponential functions.

### Examples

#### Example 1 — Part A

The average monthly temperature in Waterloo over the last $30$ years is summarized in the table. $T$ is measured in degrees Celsius and $n$ represents the month number (with $1$ being January, with $2$ being February, etc.)

|   |   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Month | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
| Month Number $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| Average Temperature $T(^{\circ}C)$ | $-7.0$ | $-6.1$ | $-0.9$ | $6.2$ | $12.9$ | $18.0$ | $20.2$ | $19.3$ | $14.8$ | $8.6$ | $2.4$ | $-4.0$ |

Plot the data. Draw a secant through the points $(6,18.0)$ and $(7,20.2)$.

??? success "Solution"

    Plotting the data, a secant can be drawn between the points corresponding to the average temperature in June $(n = 6)$ and the average temperature in July $(n = 7)$.

    ![Data points plotted on graph and a secant drawn though the points (6,18.0) and (7,20.2).](../../../assets/cemc/advanced-functions-and-pre-calculus/d1af8f97-amt.png)

#### Example 1 — Part B

Determine the average rate of change in the average monthly temperature over the interval $6 \leq n \leq 7$. That is, determine the average rate of change in average monthly temperature from June to July.

??? success "Solution"

    Algebraically, the average rate of change in temperature between $n = 6$ and $n = 7$ can be calculated by finding the slope of the secant between the points $(6,18.0)$ and $(7,20.2)$:

    $$
    \begin{align*} \text{average rate of change} &= \dfrac{\text{change in temperature}}{\text{change in month number}} \\ &= \dfrac{\Delta T}{\Delta n} \\ &= \dfrac{T(7) - T(6)}{7 - 6} \\ &= \dfrac{20.2 - 18.0}{1} \\ &= 2.2 ^{\circ}{\text{C}} / {\text{month}} \end{align*}
    $$

    If we were to draw all possible secants between points corresponding to consecutive months, we could determine which month to month interval has the greatest average monthly increase in average temperature.

    We could also determine which month to month interval has the greatest average monthly decrease in average temperature. We will not pursue that here.

## Lesson Part 2

### Examples

#### Example 2 — Part A

A technology company started with $20$ employees in $2007$.

Each year, the company grew and the number of employees increased. The number of employees, $E(n)$, working for the company in year $n$, where $n$ is the number of years after $2007$, $n \geq 0, n \in \mathbb{Z}$ is recorded in the following table:

|   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Year $(n)$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| # of Employees $(E(n))$ | $20$ | $33$ | $55$ | $87$ | $139$ | $221$ | $349$ | $531$ |

Plot the data on a graph. Draw a secant through the points with $n = 3$ and $n = 4$ and a second secant through the points with $n = 4$ and $n = 5$.

??? success "Solution"

    ![Plot of the data and two secants, one through the points with n=3 and n=4 and another through n=4 and n=5.](../../../assets/cemc/advanced-functions-and-pre-calculus/e1f3ae84-tech_company.png)

#### Example 2 — Part B

Determine the average rate of change in the number of employees per year over the interval $3 \leq n \leq 4$ and over the interval $4 \leq n \leq 5$.

??? success "Solution"

    For the interval $3 \leq n \leq 4, E(3) = 87, E(4) = 139$, and

    $$
    \begin{align*} \text{average rate of change} &= \dfrac{\Delta E(n)}{\Delta n} \\ &= \dfrac{E(4) - E(3)}{4-3} \\ &= \dfrac{139 - 87}{1} \\ &= 52 \ \text{employees/year} \end{align*}
    $$

    For the interval $4 \leq n \leq 5, E(4) = 139, E(5) = 221$, and

    $$
    \begin{align*} \text{average rate of change} &= \dfrac{\Delta E(n)}{\Delta n} \\ &= \dfrac{E(5) - E(4)}{5-4} \\ &= \dfrac{221 - 139}{1} \\ &= 82 \ \text{employees/year} \end{align*}
    $$

### Approximating Instantaneous Rate of Change from Data

We want to estimate the instantaneous rate of change at a specific point. One way to approximate the instantaneous rate of change at a specific point is to determine the average rate of change in an interval just preceding the point and in an interval just after the point.

Both intervals should include the point.

Using our calculations, we could approximate the instantaneous rate of change in the number of employees at $n = 4$ by averaging the two averages.

In this case, an approximation for the instantaneous rate of change is

$$
\begin{align*} \dfrac{52+82}{2} &= \dfrac{134}{2} \\ &= 67 \ \text{employees/year} \end{align*}
$$

### Examples

#### Example 2 — Part C

The number of employees, $E(n)$, working for the company in year $n$ where $n$ is the number of years after $2007, n \geq 0, n \in \mathbb{Z}$ is recorded in the following table:

|   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Year $(n)$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ |
| # of Employees $(E(n))$ | $20$ | $33$ | $55$ | $87$ | $139$ | $221$ | $349$ | $531$ |

Through the points on the graph, draw a smooth curve. Through the point with $n = 4$, draw a tangent to the curve. Estimate the slope of the tangent and hence estimate the instantaneous rate of change of the number of employees per year for $n = 4$.

??? success "Solution"

    So we draw a smooth curve through the points. Then we position a tangent, as best we can, so that it passes through the point with $n=4$. The tangent at $(4,139)$ crosses the $x$-axis at $M$, as shown in the sketch.

    The approximate coordinates of $M$ are $(1.9, 0)$.

    The slope of the tangent is $\dfrac{139 - 0}{4 - 1.9} \approx 66.2$.

    ![A smooth curve passing though the data points and a tangent to it drawn at n=4, which crosses the x-axis at M](../../../assets/cemc/advanced-functions-and-pre-calculus/e35a0d3c-tech_company2.png)

    The slope of the tangent is the same as the instantaneous rate of change of the number of employees per year at $n = 4$.

    Therefore, an estimate for the instantaneous rate of change at $n = 4$ is $66$ employees/year.

    This is consistent with our first approximation.

    However, this estimate can be thrown off if the tangent is not placed well.

    There are other ways to approximate the instantaneous rate of change at a specific point, but they will not be discussed here.

## Lesson Part 3

### Approximating Instantaneous Rate of Change Given an Algebraic Function

We turn our discussion now to the instantaneous rate of change on a given continuous algebraic function. So we need to recall a few things.

Recall that we can approximate the instantaneous rate of change at $x = a$ on a continuous algebraic function as follows:

<!-- -->

-   Add a small number to $a$ such as $\Delta x = \dfrac{1}{1000} = 0.001$.
-   Determine the value of the function $f(x)$ at $x = a$ and $x = a + 0.001$.
-   Using the two points, $(a, f(a))$ and $(a + 0.001, f(a + 0.001))$, determine the slope of the secant from $x = a$ to $x = a + 0.001$.

This calculation provides a good approximation for the instantaneous rate of change of the function $f(x)$ at $x = a$:

$$
\begin{align*} \text{Instantaneous rate of change} &= \dfrac{\Delta f}{\Delta x} \\ &= \dfrac{f(a + 0.001) - f(a)}{a + 0.001 - a} \\ &= \dfrac{f(a + 0.001) - f(a)}{0.001} \end{align*}
$$

### Example

#### Example 3 — Part A

The rate at which coffee cools in a thermos can be modelled by the equation $T(t) = 75(0.80)^{\frac{t}{5}} + 20$, where $T(t)$ is the temperature of the coffee in the thermos, measured in degrees Celsius, and the time, $t$, is measured in hours.

Find the average rate of change at which coffee cools between $1$ and $2$ hours (round to one decimal place).

??? success "Solution"

    $$
    T(1) = 75(0.80)^{\frac{1}{5}} + 20 \approx 91.72643749
    $$

    $$
    T(2) = 75(0.80)^{\frac{2}{5}} + 20 \approx 88.59575779
    $$

    $$
    \begin{align*} m_{\text{secant}} = \text{average rate of change} &= \dfrac{\text{change in temperature}}{\text{change in time}} \\ &= \dfrac{\Delta T}{\Delta t} \\ &= \dfrac{T(2) - T(1)}{2-1} \\ &= -3.1^{\circ} \text{C/hour} \end{align*}
    $$

    So the temperature is dropping $3.1^{\circ}\text{C}/\text{hour}$.

#### Example 3 — Part B

The rate at which coffee cools in a thermos can be modelled by the equation $T(t) = 75(0.80)^{\frac{t}{5}} + 20$, where $T(t)$ is the temperature of the coffee in the thermos, measured in degrees Celsius, and the time, $t$, is measured in hours.

Approximate the instantaneous rate of change at which coffee cools at $1$ hour (round to one decimal place).

??? success "Solution"

    $$
    \begin{align*}T(1) &= 75(0.80)^{\frac{1}{5}} + 20 \approx 91.72643749 \\ T(1.001) &= 75(0.80)^{\frac{1.001}{5}} + 20 \\ &\approx 91.7232365 \end{align*}
    $$

    $$
    \begin{align*} \text{Instantaneous Rate of Change} &= \dfrac{\Delta T}{\Delta t} \\ &= \dfrac{T(1.001) - T(1)}{1.001 - 1} \\ &= -3.2^{\circ}\text{C} / \text{hour} \end{align*}
    $$

    The estimated instantaneous rate of change is $3.2^{\circ}\text{C} / \text{hour}$ that the temperature is dropping and that's consistent with what happens to coffee in a thermos.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Trigonometric Models

When working with trigonometric models, it is important to ensure that your calculator is set in the correct angle mode.

In our examples, we will work in radian mode.

#### Example 4 — Part A

The number of hours of sunlight for Waterloo, Ontario, can be predicted using the model

$$
n(t) = 3.235 \cos\left[\dfrac{2\pi}{365}(t - 172)\right] + 12.185
$$

where $n$ is the number of hours of sunlight and $t$ is the day number in the year starting with January $1$.

Find the average rate of change in the number of hours of sunlight beween day $100$ and day $150$.

??? success "Solution"

    $$
    n(100) = 3.235 \cos\left[\dfrac{2\pi}{365}(100-172)\right] + 12.185 \approx 13.23748164
    $$

    $$
    n(150) = 3.235 \cos\left[\dfrac{2\pi}{365}(150 - 172)\right] + 12.185 \approx 15.190772247
    $$

    $$
    \begin{align*} m_{\text{secant}} = \text{average rate of change} &= \dfrac{\text{change in hours}}{\text{change in days}} \\ &= \dfrac{\Delta n}{\Delta t} \\ &= \dfrac{n(150) - n(100)}{150-100} \\ &= 0.039 \ \text{h/day} \end{align*}
    $$

    The quantity $0.039\,\text{h}/\text{day}$ might not be familiar enough to us, so we can translate it to minutes and seconds. This gives approximately $2$ minutes and $21$ seconds **more** sunlight on average per day from day $100$ to day $150$.

#### Example 4 — Part B

The number of hours of sunlight for Waterloo, Ontario, can be predicted using the model

$$
n(t) = 3.235 \cos\left[\dfrac{2\pi}{365}(t - 172)\right] + 12.185
$$

where $n$ is the number of hours of sunlight and $t$ is the day number in the year starting with January $1$.

Approximate the instantaneous rate of change in the number of hours of sunlight at $100$ days.

??? success "Solution"

    $$
    \begin{align*} n(100) &= 3.235 \cos\left[\dfrac{2\pi}{365}(100-172)\right] + 12.185 \\ &\approx 13.23748164 \end{align*}
    $$

    $$
    \begin{align*} n(100.001) &= 3.235 \cos\left[\dfrac{2\pi}{365}(100.001 - 172)\right] + 12.185 \\ &\approx 13.2375343 \end{align*}
    $$

    $$
    \begin{align*} \text{Instantaneous Rate of Change} &= \dfrac{\Delta n}{\Delta t} \\ &= \dfrac{n(100.001) - n(100)}{100.001 - 100} \\ &\approx -0.053 \ \text{h/day} \end{align*}
    $$

    We see that we're actually **losing** hours of sunlight per day. We're losing $0.053\text{ h/day}$, which translates to approximately $3$ minutes and $10$ seconds less sunlight on average per day.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 5 — Part A

The retention of a drug in the human body can be modelled by the equation

$$
R(t) = 100(0.7)^{\frac{t}{2}}
$$

where $R(t)$ is the retention of the original dose, as a percent, and $t$ is the time in hours since the dose was taken.

Calculate the average rate of change in drug retention from $t = 1$ h to $t = 2$ h.

??? success "Solution"

    $$
    \begin{align*} R(1) &= 100(0.7)^{\frac{1}{2}} \\ &\approx 83.66600265 \end{align*}
    $$

    $$
    \begin{align*} R(2) &= 100(0.7)^{\frac{2}{2}} \\ &= 70 \end{align*}
    $$

    $$
    \begin{align*} m_{\text{secant}} = \text{average rate of change} &= \dfrac{\text{change in retention}}{\text{change in hours}} \\ &= \dfrac{\Delta R(t)}{\Delta t} \\ &= \dfrac{R(2) - R(1)}{2-1} \\ &= -13.6 \text{ \%/h} \end{align*}
    $$

    We see that we lose $13.6\%/\text{h}$ on average.

#### Example 5 — Part B

The retention of a drug in the human body can be modelled by the equation

$$
R(t) = 100(0.7)^{\frac{t}{2}}
$$

where $R(t)$ is the retention of the original dose, as a percent, and $t$ is the time in hours since the dose was taken.

Approximate the instantaneous rate of change in drug retention at $t = 1$ h.

??? success "Solution"

    Using $\Delta t = 0.001$,

    $$
    \begin{align*} R(1) &= 100(0.7)^{\frac{1}{2}} \\ &\approx 83.66600265 \end{align*}
    $$

    $$
    \begin{align*} R(1.001) &= 100(0.7)^{\frac{1.001}{2}} \\ &\approx 83.6510832 \end{align*}
    $$

    $$
    \begin{align*} \text{Instantaneous Rate of Change} &= \dfrac{\Delta T(t)}{\Delta (t)} \\ &= \dfrac{R(1.001) - R(1)}{1.001 - 1} \\ &\approx -14.9 \text{ \%/h} \end{align*}
    $$

    We see that we're losing approximately $14.9\%/\text{h}$.

### Summary

In this module,

<!-- -->

-   we reviewed the definitions of secant and tangent and the relationship to average rate of change and instantaneous rate of change,
-   we looked at methods for approximating instantaneous rate of change from data and from a graph, and
-   we looked at examples involving exponential functions and trigonometric functions.

![a graph showing two secant lines and one tangent line](../../../assets/cemc/advanced-functions-and-pre-calculus/f4901ad5-summary.png)

We will extend these ideas in future modules.

## Exercises

1.  The average precipitation in Waterloo over the last $30$ years is summarized in the table below, where precipitation, $P$, is measured in millimetres and the month number, $n$, begins with January $(n = 1)$.

    | Month | $n$, Month Number | $P$, Average Precipitation<br> (mm) |
    | --- | --- | --- |
    | Jan. | $1$ | $67$ |
    | Feb. | $2$ | $53$ |
    | Mar. | $3$ | $66$ |
    | Apr. | $4$ | $80$ |
    | May. | $5$ | $85$ |
    | Jun. | $6$ | $81$ |
    | Jul. | $7$ | $85$ |
    | Aug. | $8$ | $89$ |
    | Sep. | $9$ | $82$ |
    | Oct. | $10$ | $67$ |
    | Nov. | $11$ | $82$ |
    | Dec. | $12$ | $71$ |

    <!-- -->

    a.  Graph the data. Then, draw a secant through points $n = 3$ and $n = 5$.
    b.  Calculate the average rate of change in average precipitation over the interval $3 \leq n \leq 5$.

2.  The length of time that $2\%$ milk will remain fresh as a function of storage temperature is summarized in the table below. The time, $t$, is measured in hours and the temperature, $T$, is measured in degrees Celsius.

    | $T$, Temperature $( \phantom{.}^\circ C )$ | $t$, time that milk remains fresh $(h)$ |
    | --- | --- |
    | $0$ | $190$ |
    | $2$ | $165$ |
    | $4$ | $144$ |
    | $6$ | $125$ |
    | $8$ | $109$ |
    | $10$ | $95$ |
    | $12$ | $83$ |

    <!-- -->

    a.  Graph the data. Then, draw the secant between $0\phantom{.}^\circ C$ and $2\phantom{.}^\circ C$ on the graph.
    b.  Calculate the average rate of change in the length of time milk remains fresh over the interval $0 \leq T \leq 2$.

3.  The half-life of a substance is the time that it takes for the mass of that substance to decay to $50\%$ of its original amount. Suppose the half-life of the pesiticde DDT is $15$ years.

    <!-- -->

    a.  Given that we have $100$ grams of DDT, complete the table below.

        |   |   |   |   |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        | End of half-life cycle | $1$<br> $15$ years | $2$<br> $30$ years | $3$<br> $45$ years |   |   |   |   |   |   |   |
        | Grams of DDT remaining | $50$ | $25$ |   |   |   |   |   |   |   |   |

    b.  Make a plot of the data from the completed table.

    c.  Draw a secant between $30$ years and $60$ years on the graph from part b).

    d.  Calculate the average rate of change in the amount of DDT between $30$ years and $60$ years.

    e.  By referring to the graph, describe the graphical feature (increasing/decreasing interval) and the sign of the slope of the secants (positive/negative) for each of the intervals: $0$ to $15$ years, $15$ to $30$ years, $\cdots$, $135$ years to $150$ years.

4.  Radium (Ra-225) has a half-life of $15$ days. For a $100$ g sample, the amount of radioactive material remaining, $A$, after time $t$, is given by the equation $A(t) = 100(0.5)^{\frac{t}{15}}$, where $A$ is measured in grams and $t$ is measured in days.

    <!-- -->

    a.  Find the average rate of change from $3$ days to $4$ days, rounded to one decimal place.
    b.  Approximate the average rate of change at $t = 3$ days, rounded to one decimal place.

5.  Given the function $f(x) = 3\sin{\left( x - \frac{\pi}{4} \right)}$

    <!-- -->

    a.  Find the average rate of change of $f(x)$ from $x = \frac{17\pi}{12}$ to $x = \frac{3\pi}{2}$, rounded to three decimal places.
    b.  Approximate the instantaneous rate of change of $f(x)$ at $x = \frac{17\pi}{12}$, rounded to three decimal places.

6.  The depth of water, $D$, in metres, at the end of a pier in Vacation Village, varies with the tides throughout the day and can be modeled by the equation $D(t) = 1.5\cos{\left[ 0.575(t - 3.5) \right]} + 3.8$, where $t$ is the time of day, measured in hours past $12$ am.

    <!-- -->

    a.  Find the average rate of change of $D$ from $2$ hours to $2.5$ hours.
    b.  Approximate the instantaneous rate of change at $t = 2$ hours.

7.  Given the function $f(x) = -2(3)^{x - 4} + 10$

    <!-- -->

    a.  Find the average rate of change of the function $f(x)$ from $x = 4$ to $x = 5$.
    b.  Approximate the instataneous rate of change of $f(x)$ at $x = 4$, rounded to three decimal places.

??? success "Answers"

    1.  <!-- -->

        a.  ![Graph of points in table with secant drawn through n=3 and n=5.](../../../assets/cemc/advanced-functions-and-pre-calculus/8f419ef5-answer1a.png)
        b.  $9.5$ mm per month

    2.  <!-- -->

        a.  ![Graph of points in table with secant drawn through T=0 and T=2.](../../../assets/cemc/advanced-functions-and-pre-calculus/e4fc3777-answer-solution2a.png)
        b.  $-12.5$ hours of freshness per degree Celsius

    3.  <!-- -->

        a.  &nbsp;

            |   |   |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            | End of half-life cycle | $1$<br> $15$ years | $2$<br> $30$ years | $3$<br> $45$ years | $4$<br> $60$ years | $5$<br> $75$ years | $6$<br> $90$ years | $7$<br> $105$ years | $8$<br> $120$ years | $9$<br> $135$ years | $10$<br> $150$ years |
            | Grams of DDT remaining | $50$ | $25$ | $12.5$ | $6.25$ | $3.125$ | $1.5625$ | $0.78125$ | $0.390625$ | $0.1953125$ | $0.09765625$ |

        b.  ![Graph of points found in part a)](../../../assets/cemc/advanced-functions-and-pre-calculus/b4cf51db-answer3b.png)

        c.  ![Graph from 3b with secant line between t=30 and t=60](../../../assets/cemc/advanced-functions-and-pre-calculus/f29e737e-answer3c.png)

        d.  $-0.625$ grams of DDT per year

        e.  The function is decreasing over each interval and the slope of the secant is negative for each interval.

    4.  <!-- -->

        a.  $-3.9$ grams per day
        b.  $-4.0$ grams per day

    5.  <!-- -->

        a.  $-2.373$
        b.  $-2.597$

    6.  <!-- -->

        a.  $0.57$ metres per hour
        b.  $0.65$ metres per hour

    7.  <!-- -->

        a.  $-4$
        b.  $-2.198$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Plotting the points and drawing the secant line, we obtain ![Graph of points in table with secant drawn from T = 0 to T = 2](../../../assets/cemc/advanced-functions-and-pre-calculus/e4fc3777-answer-solution2a.png)

        b.  The endpoints of the interval occur at $t = 0$ and $t = 2$, which correspond to the points $(0, 190)$ and $(2, 165)$, respectively. The average rate of change is equal to the slope of the secant. Using the formula for calculating the slope of the secant between the two points:

            $$
            \begin{align*} m_{\text{secant}} &= \text{average rate of change} \\ &= \frac{\text{change in time milk is fresh}}{\text{change in temperature}} \\ &= \frac{\Delta{t}}{\Delta{T}} \\ &= \frac{t(2) - t(0)}{2 - 0} \\ &= \frac{165 - 190}{2} \\ &= \frac{-25}{2} \\ &= -12.5~\text{h}/\phantom{.}^\circ C \end{align*}
            $$

            Therefore, the milk's freshness will decrease at an average rate of $12.5$ hours of freshness per degree Celsius, when its temperature changes from $0^\circ$ to $2^\circ$ Celsius.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  At $t = 3$ days, $A(3) = 100(0.5)^{\frac{3}{15}} \approx 87.055$.

            At $t = 4$ days, $A(4) = 100(0.5)^{\frac{4}{15}} \approx 83.124$.

            Calculating the slope of the secant between the two points,

            $$
            \begin{align*} m_{\text{secant}} &= \text{average rate of change} \\ &= \frac{\Delta{A}}{\Delta{t}} \\ &= \frac{A(4) - A(3)}{4 - 3} \\ &\approx -3.9~\text{g/day} \end{align*}
            $$

            Therefore, the average rate of change of the mass of Ra-225 between $3$ and $4$ days is approximately $-3.9$ g/day.

        b.  Choosing an increment of $\Delta{t} = 0.001$,

            $$
            A\left(3 + \Delta{t}\right) = A(3 + 0.001) = A(3.001) = 100(0.5)^{\frac{3.001}{15}} \approx 87.051
            $$

            Then, an approximation for the instantaneous rate of change is

            $$
            \begin{align*} \text{Instantaneous Rate of Change} &= \frac{\Delta{A}}{\Delta{t}} \\ &= \frac{A(3.001) - A(3)}{3.001- 3} \\ &\approx -4.0~\text{g/day} \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  At $t = 2$ hours, $D(2) = 1.5\cos{\left([0.575(2 - 3.5)\right]} + 3.8 \approx 4.7758$.

        b.  At $t = 2.5$ hours, $D(2.5) = 1.5\cos{\left([0.575(2.5 - 3.5)\right]} + 3.8 \approx 5.0588$.

            Calculating the slope of the secant between the two points,

            $$
            \begin{align*} m_{\text{secant}} &= \text{average rate of change} \\ &= \frac{\Delta{D}}{\Delta{t}} \\ &= \frac{D(2.5) - D(2)}{2.5 - 2} \\ &\approx 0.57~\text{m/h} \end{align*}
            $$

            Therefore, the average rate of change of the water depth between $2$ and $2.5$ hours is approximately $0.57$ m/h.

        c.  Choosing an increment of $\Delta{t} = 0.001$,

            $$
            D\left(2 + \Delta{t}\right) = D(2 + 0.001) = D(2.001) = 1.5\cos{\left([0.575(2.001 - 3.5)\right]} + 3.8 \approx 4.7765
            $$

            Then, an approximation for the instantaneous rate of change is

            $$
            \begin{align*} \text{Instantaneous Rate of Change} &= \frac{\Delta{D}}{\Delta{t}} \\ &= \frac{D(2.001) - D(2)}{2.001 - 2} \\ &\approx 0.65~\text{m/h} \end{align*}
            $$

    7.  There is no solution provided for this question.
