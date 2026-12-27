---
title: "Solving Polynomial Equations and Inequalities Using Technology"
source: "https://courseware.cemc.uwaterloo.ca/8/33/assignments/74"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Polynomial Equations and Inequalities Using Technology

## Lesson

### Introduction

Polynomial functions can be used to model many real-world situations from revenue and cost formulas in business, to population predictions in science, to bridge designs in engineering.

It is very unlikely, when working with the polynomial functions in these circumstances, that the equations can be solved easily using the factoring techniques taught in this unit.

Although there are other algebraic methods for solving these polynomial equations, such as the Bisection method or Newton's method (which requires calculus), solutions to these equations can be determined efficiently using graphing technology.

You may wish to research the algebraic approaches mentioned. However, study of these concepts are covered in post-secondary mathematics.

In this module, we will demonstrate the use of graphing technology, by utilizing the Maple worksheet provided, to solve a real-life problem involving polynomial equations and inequalities.

### Example

Consider the following problem.

#### Problem

The annual revenue, for a small start up company, is modeled by the function

$$
R(t)=t^3-10.5t^2+30t+14, t \geq 0
$$

where $R$ is the revenue in tens of thousands and $t$ is the number of years since the company was first formed in $2000$.

**a.** What was the revenue of the company the year it was established?

**b.** In which year, or years, will the annual revenue of the company be $\$350\,000$?

**c.** The company chose to expand when the annual revenue was greater than $\$500\,000$. In which year did this expansion occur?

**d.** The annual cost to run the company can be modeled by $C(t)=-0.85t+35.8$, where $C$ is the cost in tens of thousands and $t$ is the time in years since $2000$. During which year, or years, was the company not making a profit?

**e.** Are there any real-world limitations to this model?

$$
R(t)=t^3-10.5t^2+30t+14,\ t \geq 0
$$

##### Solution — Part a

**a.** What was the revenue of the company the year it was established?

The company was founded in $2000$, so $t = 0$.

No technology is necessary. We simply substitute $t = 0$ into the revenue formula.

$$
\begin{align*} R(0) &= (0)^3-10.5(0)^2+30(0)+14 \\ &=14 \end{align*}
$$

Therefore, the revenue generated in $2000$ was $\$140\,000$ (since $R$ is revenue in tens of thousands, revenue $= R \times 10000$).

##### Solution — Part b

**b.** In which year, or years, will the annual revenue of the company be $\$350\,000$?

We need to find $t$, when $R(t)=35$.\
(Remember $R$ is the revenue in tens of thousands, so $R=350000 \div 10000$.)

We need to solve

$$
35=t^3-10.5t^2+30t+14
$$

Using graphing technology, we can do this one of two ways.

##### Solution Method 1

In this method, we can graph $f(x)=x^3-10.5x^2+30x+14$ and $g(x)=35$ and find the points of intersection of the two graphs, since we need to determine when the revenue is $350 000$.

The two functions have been entered into the Maple worksheet.

By selecting a point of intersection, its coordinates will appear on the screen.

We can see here that the revenue is $\$350\,000$ (i.e., $R=35$) when $x=1.04$.

By selecting the other two points of intersection, we find $x=3.24$, and $x=6.22$.

![Graph of the functions f of x and g of x, which intersect at three points.](../../../assets/cemc/advanced-functions-and-pre-calculus/c8389854-method1graph.png)

Therefore, the revenue of the company will be $\$350\,000$ at some point in the years $2001$, $2003$, and $2006$.

##### Solution Method 2

To solve $35=t^3-10.5t^2+30t+14$, we rearrange the equation.

$$
0=t^3-10.5t^2+30t-21
$$

We can now graph

$$
f(x)=x^3-10.5x^2+30x-21
$$

using the Maple worksheet and find the $x$-intercepts, which are equivalent to the values of $t$ that satisfy the original equation.

We enter the function

$$
f(x)=x^3-10.5x^2+30x-21
$$

into the Maple worksheet.

By selecting an $x$-intercept on the graph, its coordinates will be identified (note the software assumes $g(x)=0$).

Again, $x=1.04, 3.24$, and $6.22$.

![The graph of the function f of x which crosses the x axis three times.](../../../assets/cemc/advanced-functions-and-pre-calculus/9459b7fe-method2graph.png)

Therefore, the revenue of the company will be $\$350\,000$ in the years $2001$, $2003$, and $2006$.

You can see by the diagram shown here that the solution we obtain is the same as that found in method one.

##### Solution — Part c

**c.** The company chose to expand when the annual revenue was greater than $\$500\,000$. In which year did this expansion occur?

We need to determine when $R(t) \gt 50$.

Replacing $R(t)$ with $f(x)$, we will graph $f(x)=t^3-10.5t^2+30t+14$ and $g(x)=50$ and determine when $f(x) \gt g(x)$.

![Graph of f of x and g of x, where the cross at the point (6.91, 50).](../../../assets/cemc/advanced-functions-and-pre-calculus/13cd5814-method3graph.png)

In the graph, $f(x) = g(x)$ when $x = 6.91$.

We also note that the revenue function is above the graph of $g(x)$, the linear function, when $x \gt 6.91$.

This can be interpreted to mean that the company will choose to expand near the end of $2006$.

Another approach would be to rearrange the equation algebraically

$$
\begin{align*} t^3 - 10.5t^2 + 30t + 14 &\gt 50 \\ t^3 - 10.5t^2 + 30t - 36 &\gt 0 \end{align*}
$$

We can then define the function $f(x)$ to represent the polynomial on the left side of the equation

$$
f(x) = x^3 - 10.5x^2 + 30x - 36
$$

and determine when $f(x) \gt 0$ (above the $x$-axis).

![Graph of f of x where its x-intercept is at 6.91.](../../../assets/cemc/advanced-functions-and-pre-calculus/34f5f2ec-method3graphalternate.png)

Using either method, we will obtain the same answer.

##### Solution — Part d

**d.** The annual cost to run the company can be modeled by $C(t)=-0.85t+35.8$, where $C$ is the cost in tens of thousands and $t$ is the time in years since $2000$. During which year, or years, was the company not making a profit?

$$
\begin{align*} \text{Profit} &= \text{Revenue} - \text{Cost} \\ P(t) &= (t^3 - 10.5t^2 + 30t + 14) - (-0.85t + 35.8) \\ P(t) &= t^3 - 10.5t^2 + 30.85t - 21.8 \end{align*}
$$

We need to determine when $P(t) \gt 0$, by graphing the profit function

$$
f(x) = x^3 - 10.5x^2 + 30.85x - 21.8
$$

and determining when $f(x) \gt 0$.

![A graph of the function, the revenue minus the cost.](../../../assets/cemc/advanced-functions-and-pre-calculus/8fd4b296-Method4graph.png)

The $x$-intercepts occur at $x = 1.04$, $3.57$, and $5.89$.

The profit will be less than $0$ when the function itself is below the $x$-axis.

This can be interpreted to mean that the company was not making any profit from $2000$ to $2001$, and between July $2003$ and November $2005$.

Another approach would be to graph the revenue and cost functions, $f(x) = x^3 - 10.5x^2 + 30x + 14$ and $g(x) = -0.85x + 35.8$, and determine when $f(x) \gt g(x)$.

![A graph of the revenue function and the cost function, which intersect when x is equal to 1.04, 3.57, or 5.89.](../../../assets/cemc/advanced-functions-and-pre-calculus/7be9c1c2-method4graphalternate.png)

##### Solution — Part e

**e.** Are there any real-world limitations to this model?

Generally speaking, these types of models are used to make predictions and come with limitations.

The equations may model the revenue and/or costs for the company for a limited period of time.

With this equation, as time $(t)$ increases in value, the revenue and profit will also increase without bound, which is highly unlikely.

Also, cost decreases over time and will be approximately equal to zero around $2042$. This will not happen in a real-world situation.

These are only a few limitations. You may possibly think of more.

In this module, we have demonstrated how the Maple worksheet provided can be used to solve problems involving polynomials. Other tools or devices, such as graphing software, or calculators with graphing capabilities, or computer algebra systems, can be used in similar ways to assist us in solving more difficult polynomial equations and inequalities.

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Exercises

Use technology, such as graphing software or a graphing calculator, to assist in solving the problems presented in this exercise. Whenever applicable, express answers to $2$ decimal places of accuracy, unless stated otherwise.

<!-- -->

1.  Solve each polynomial equation or inequality using technology.

    <!-- -->

    a.  $3x^3 - x^2 + 8x - 4 \lt 0$
    b.  $-x^3 - 3x \leq 9x^2 - 8$
    c.  $-x^4 + 7x^3 + 5 = x(10x + 7)$
    d.  $-x^4 + 3x^3 + 9x^2 \gt 5x + 5$

2.  A car manufacturer has developed a formula

    $$
    b = 0.00343v^2 + 0.5365v
    $$

    to describe the minimum braking distance of a car, $b$ in meters, travelling at $v$ kilometres per hour. For which speeds will the car be able to stop within a distance of $100$ metres?

3.  The population of a certain city in Northern Ontario can be modelled by

    $$
    P(t) = 65 - 0.0025t^3 + 3.32t
    $$

    where the population, $P$, is in thousands and the time, $t$, is in years from $2014$.

    <!-- -->

    a.  Graph the function using technology.
    b.  What will be the population of the city in $2020$?
    c.  In what year will the population reach $75\,000$?
    d.  During what period of time will the population of the city be in the range $80\,000$ to $100\,000$ people?

4.  The height $h$ (in metres) of a certain section of a roller coaster can be modelled by the equation

    $$
    h(t) = -0.003t^4 + 0.156t^3 - 2.535t^2 + 12.75t + 11.7,\ 0\leq t \leq 25
    $$

    where $t$ is the time in seconds elapsed after beginning the ride.

    <!-- -->

    a.  Graph the function using technology.

    b.  While travelling this section of the ride, when will the rider be

        <!-- -->

        i.  20 metres above ground?
        ii. at least 10 metres above ground?
        iii. less than 7 metres above ground?

    c.  Estimate the maximum and minimum heights of the ride in this section, and when the rider reaches these heights. Answer to $1$ decimal place of accuracy.

5.  The annual revenue of a small family restaurant is modeled by the function

    $$
    R(t) = 0.8t^3 - 8.5t^2 + 28t, t \geq 0
    $$

    where $R$ is the revenue, in tens of thousands, and $t$ is the number of years since the restaurant was opened in $2009$.

    <!-- -->

    a.  How much revenue did the restaurant make in its first year?

    b.  According to this model, in which year(s) will the annual revenue of the company be $\$ 800\,000$?

    c.  The annual cost $C$ (in tens of thousands) to maintain the restaurant is given by

        $$
        C(t) = 0.82t + 30.5
        $$

        During which year(s) was the restaurant making a profit?

    d.  The owners plan to purchase a larger property when their annual profit exceeds $4.5$ million. Based on this model, when will this purchase be made?

6.  A company that produces MP3 players estimates that the profit, $P$ (in tens of thousands of dollars), for selling their top model is given by

    $$
    P(a) = -0.075a^3 + 4.62a^2 - 340
    $$

    where $a$ is the dollar amount spent on advertising (in tens of thousands).

    <!-- -->

    a.  How much must be spent on advertising, to the nearest thousand, to ensure a profit of at least $5$ million?
    b.  According to this model, estimate the ideal amount the company should spend on advertisement, to the nearest thousand.

7.  The height of a cylinder is $5 \text{ cm}$ longer than the radius.

    <!-- -->

    a.  Find the dimensions of the cylinder with volume $375 \text{ cm}^3$.
    b.  What restrictions must be placed on the radius for the volume of the cylinder to be greater than $250 \text{ cm}^3$ but less than $500 \text{ cm}^3$?

??? success "Answers"

    1.  <!-- -->

        a.  $x \lt 0.49$
        b.  $-8.54 \leq x \leq -1.23$, $x\geq 0.76$
        c.  $x = -0.81, 0.48, 2.86, 4.47$
        d.  $-2.04 \lt x \lt -0.56, 0.94 \lt x \lt 4.65$

    2.  $0 \lt v \lt 109.60 \text{ km/h}$

    3.  <!-- -->

        a.  ![Graph of P(t)=65-0.0025t^3+3.32t](../../../assets/cemc/advanced-functions-and-pre-calculus/52323775-answer3a.png)
        b.  $t=6;\ 84\,380$ people.
        c.  $t=3.03$; the year $2017$.
        d.  $4.59\lt t \lt 11.76$ or $29.10 \lt t \lt 33.92$; From approximately August $2018$ to September $2025$ and from February $2043$ to November $2047$.

    4.  <!-- -->

        a.  ![Graph of h(t); equation given in question](../../../assets/cemc/advanced-functions-and-pre-calculus/932c0367-answer-solution4a.png)

        b.  <!-- -->

            i.  $t \approx 0.76 \text{ s}, 7.76 \text{ s}, 19.74 \text{ s}, 23.74 \text{ s}$
            ii. $0 \leq t \leq 10.58$ or $16.37 \leq t \leq 25$ seconds
            iii. $12.01 \lt t \lt 14.86$ seconds

        c.  Maximum of $31.5 \text{ m}$ at $3.6 \text{ s}$; minimum of $6.0 \text{ m}$ at $13.4 \text{ s}$.

    5.  <!-- -->

        a.  $\$ 203\,000$
        b.  $t = 7.78$; the year $2016$
        c.  $t \gt 6.05$; after the year $2015$
        d.  $t = 11.98$; the end of $2020$

    6.  <!-- -->

        a.  $15.60 \leq a \leq 58.31$; between $\$ 156\,000$ and $\$ 583\,000$
        b.  $a \approx 41.1$; approximately $\$ 411\,000$

    7.  <!-- -->

        a.  radius $3.70 \text{ cm}$; height $8.70 \text{ cm}$
        b.  radius between $3.13 \text{ cm}$ and $4.17 \text{ cm}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  We are looking for $v \geq 0$ such that the braking distance, $b = 0.00343v^2 + 0.5365v$, is between $0$ and $100$ metres; that is, $0 \lt 0.00343v^2 + 0.5365v$ and $0.00343v^2 + 0.5365v \lt 100$.

        To solve $0 \lt 0.00343v^2 + 0.5365v$, we note by inspection that this holds for $v \gt 0$. Since $v \geq 0$ is a restriction, the solution is $v \gt 0$.

        To solve $0.00343v^2 + 0.5365v \lt 100$, we rearrange and solve the equivalent inequality, $0.00343v^2 + 0.5365v - 100 \lt 0$. Using technology, we graph $0.00343v^2 + 0.5365v - 100$:

        ![Graph of b=0.00343v^2 + 0.5365v - 100, zero at (109.6,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/35a4a125-solution2.png)

        From the graph we see that $0.00343v^2 + 0.5365v - 100$ has a zero at approximately $109.6$, and lies below the $x$-axis for $0 \leq v \lt 109.6$ (there are in fact two zeros, but the other zero occurs at $v \approx -266$, which violates the restriction $v \gt 0$ ).

        Combining the two solutions, we conclude that the car will stop within a distance of $100 \text{ m}$ for speeds between $0 \text{ km/h}$ and $109.6 \text{ km/h}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Using graphing software we obtain:

            ![Graph of h(t); equation given in question](../../../assets/cemc/advanced-functions-and-pre-calculus/17ffde39-answer-solution4a.png)

        b.  <!-- -->

            i.  We want to find when $h(t) = 20$ for $0 \leq t \leq 25$. Rearranging, we obtain the equivalent equality

                $$
                \begin{align*} 0 &= h(t) - 20 \newline 0 &= -0.003t^4 + 0.156t^3 - 2.535t^2 + 12.75t - 8.3 \end{align*}
                $$

                We graph using technology to find the zeros of $f(t) = h(t) - 20$ (the region $0 \leq t \leq 25$ is shaded in blue)

                ![Graph of h(t)-20; equation given in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/eaa454f4-solution4bi.png)

                which occur at approximately $t = 0.76, 7.76, 19.74$, and $23.74$. Therefore, the rider is $20$ metres above the ground at approximately $t = 0.76, 7.76, 19.74$, and $23.74$ seconds.

            ii. We want to find when $h(t) \geq 10, 0 \leq t \leq 25$. Rearranging, we obtain the equivalent equality

                $$
                \begin{align*} h(t) - 10 \geq &0 \newline -0.003t^4 + 0.156t^3 - 2.535t^2 + 12.75t + 1.7 \geq &0 \end{align*}
                $$

                Using technology, the zeros of $f(t) = h(t) - 10$

                ![Graph of h(t)-10; equation given in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/f409fd87-solution4bii.png)

                occur at approximately $t = -0.13, 10.58, 16.37$, and $25.18$. From the graph, we see $h(t) - 10 \geq 0$ when $-0.13 \leq t \leq 10.58$ and $16.37 \leq t \leq 25.18$. However, since $0 \leq t \leq 25$, the rider will be at least $10$ metres above ground from $0$ to $10.58$ seconds and $16.37$ to $25$ seconds.

            iii. We want to find when $h(t) \lt 7$. Rearranging, we obtain the equivalent equality

                $$
                \begin{align*} h(t) - 7 \lt &0 \newline -0.003t^4 + 0.156t^3 - 2.535t^2 + 12.75t + 4.7 \lt &0 \end{align*}
                $$

                Using technology, the zeros of $h(t) - 7$

                ![Graph of h(t)+7; equation given in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/0cdec453-solution4biii.png)

                are $t = -0.34, 12.01, 14.86$, and $25.47$. From the graph, we see $h(t) - 7 \lt 0$ when $12.01 \lt t \lt 14.86$. Therefore, the rider will be less than $7$ metres above ground between $12.01$ and $14.86$ seconds.

        c.  There are many methods that can be used to estimate the maximum/minimum of a function. One possible method that utilizes the Maple worksheet included with this module is:

            <!-- -->

            -   Graph the function using the worksheet.
            -   Using the graph obtained in part a), estimate the $h$-value of the maximum (say, $h_{max}$) within the region defined by the restriction $0 \leq t \leq 25$
            -   Plot the line $h = h_{max}$ on the same plot as the function
            -   Note the point(s) where each line intersects the graph. If they are very close, then their midpoint would be a good estimate for the maximum. Otherwise, estimate a new value for $h_{max}$ that is closer to the maximum. Repeat this until the intersections on the line with the graph are sufficiently close, or when the line intersects the graph in only one point (in which case the intersection is the actual maximum).
            -   Modify the above process accordingly to find the $h$-value of the minimum (say, $h_{min}$ ).

            From the graph below,

            ![Graph of h(t) and y=31.52,y=6](../../../assets/cemc/advanced-functions-and-pre-calculus/67247d34-solution4c.png)

            we see that an estimate for the maximum height is $h = 31.5$ metres (at approximately $3.6 \text{ s}$) and an estimate for the minimum is $h = 6.0$ metres (at approximately $13.4 \text{ s}$).

            **Note**: Other forms of technology can also be used to find the actual maximum/minimum points directly.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  We want to solve $-0.075a^3 + 4.62a^2 - 340 \geq 500, a \geq 0$. Rearranging, we are going to solve the equivalent inequality $-0.075a^3 + 4.62a^2- 840 \geq 0$. Using technology, we graph $f(a)= -0.075a^3 + 4.62a^2 - 840$ and locate the zeros:

            ![Graph of P(a)-500=-0.075a^3+4.62a^2-840,zeros at (15.6,0) and (58.3,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/862758e8-solution6a.png)

            Thus we see that $-0.075a^3 + 4.62a^2 - 840 \geq 0$ when $15.60 \leq a \leq 58.31$. Therefore, the company can ensure a profit of at least $5$ million if they spend at least $\$ 156\,000$ but no more than $\$ 583\,000$ on advertising.

        b.  The ideal amount to spend on advertisement is the amount that will generate a maximum profit. Thus, we are looking for a value of $a$, say $a_{max}$, where $P(a)$ is a maximum. Using a method similar to the solution in part 4c), we graph the function and, by guess and check, identify a horizontal line that intersects the function, as close as possible, at this maximum point:

            ![Graph of P(a) and the line y=1757.12](../../../assets/cemc/advanced-functions-and-pre-calculus/dff4b063-solution6b-1.png)

            Doing so gives $(41.07, 2257.12)$ as an approximate maximum point within the restriction $a\geq 0$. Therefore, $a_{max} \approx 41.07$ so the company should spend approximately $\$ 411\,000$, to the nearest thousand.

    7.  There is no solution provided for this question.
