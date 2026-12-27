---
title: "Solving Rational Equations"
source: "https://courseware.cemc.uwaterloo.ca/8/34/assignments/165"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Rational Equations

## Lesson Part 1

### Introduction

Many real life problems can be solved using rational equations.

<!-- -->

-   Business situations concerning average revenue or average cost.
-   Distance-time-velocity problems.
-   Concentration conversions in chemistry.
-   Work related situations involving productivity rates, as exemplified in our very first example.

### Examples

#### Example 1

Judy and Greg have a large property to maintain. They usually work together to mow their lawn; Judy uses the riding mower and Greg the push mower. Together, it takes them $45$ minutes to mow the lawn. On her own, Judy can mow the lawn in $1$ hour with the riding mower. How long would it take Greg to mow the lawn on his own, using the push mower?

??? success "Solution"

    To solve this problem, let $t$ represent the time, in minutes, it takes Greg to mow the lawn on his own.

    <!-- -->

    -   Judy can mow $1$ lawn in $60$ minutes. So she works at a rate of $\dfrac{1}{60}$ of a lawn per minute.
    -   Greg can mow $1$ lawn in $t$ minutes. So he works at $\dfrac{1}{t}$ of a lawn per minute.
    -   Together, Judy and Greg mow $1$ lawn in $45$ minutes, so together they work at a rate of $\dfrac{1}{45}$ of a lawn per minute.

    Therefore,

    $$
    \dfrac{1}{60} + \dfrac{1}{t}=\dfrac{1}{45},\ t \gt 0
    $$

    We must now solve this rational equation. By multiplying both sides of this rational equation by the lowest common denominator, in this case $180t$, we can obtain a linear equation:

    $$
    \begin{align*} \dfrac{1}{60} + \dfrac{1}{t}&=\dfrac{1}{45},\ t \gt 0 \\ 180t\left(\dfrac{1}{60}+\dfrac{1}{t}\right)&= \left(\dfrac{1}{45}\right)180t \\ \overset{\color{BrickRed}3}{\cancel{180}} t\left(\dfrac{1}{ \cancel{60}} \right)+ 180 \cancel{t} \left(\dfrac{1}{ \cancel{t}}\right)&= \left(\dfrac{1}{ \cancel{45}}\right) \overset{\color{BrickRed}4}{\cancel{180}}t \\ 3t+180&=4t \end{align*}
    $$

    This is possible since $t\neq 0$.

    Thus, $t=180$, which satisfies the condition, $t \gt 0$.

    Therefore, it would take Greg $3$ hours $\left( 180 \right.$ minutes$\left. \right)$ to cut the lawn on his own, using the push mower.

## Lesson Part 2

### Examples

#### Example 2

Determine the point(s) of intersection of the functions

$f(x)=\dfrac{2}{x^2 -1} \text{ and } g(x)=\dfrac{x}{x+1}$

and illustrate the situation graphically.

??? success "Solution"

    $$
    \begin{align} y&=\dfrac{2}{x^2-1} \\ y&=\dfrac{x}{x+1} \end{align}
    $$

    We will use the method of substitution to determine the points of intersection.

    By substituting equation (1) into equation (2), we obtain a rational equation:

    $$
    \begin{align*} \dfrac{2}{x^2-1}&=\dfrac{x}{x+1} \end{align*}
    $$

    The first step is to factor the denominator of each rational expression in the equation to identify any restrictions on $x$ and determine the lowest common denominator.

    The denominator, $x^2-1$, can be factored to $(x-1)(x+1)$:

    $$
    \begin{align*} \dfrac{2}{(x-1)(x+1)}&=\dfrac{x}{x+1},\ x\neq \pm 1 \end{align*}
    $$

    We now multiply each side of the equation by the lowest common denominator, $(x-1)(x+1)$, to eliminate the denominator of each term:

    $$
    \begin{align*} {\color{BrickRed}(x-1)(x+1)}\left(\dfrac{2}{(x-1)(x+1)}\right)&=\left(\dfrac{x}{x+1}\right){\color{BrickRed}(x-1)(x+1)} \\ {\color{BrickRed}\cancel{(x-1)}\cancel{(x+1)}}\left(\dfrac{2}{\cancel{(x-1)}\cancel{(x+1)}}\right) &=\left(\dfrac{x}{\cancel{x+1}}\right){\color{BrickRed}(x-1)\cancel{(x+1)}} \end{align*}
    $$

    The resulting equation is quadratic and can be solved by factoring:

    $$
    \begin{align*} 2&=x(x-1) \\ 0&=x^2 -x-2=(x+1)(x-2) \\ x&=-1,\ 2 \end{align*}
    $$

    However, $x \neq \pm 1$; therefore, $x=2$ is the only solution.

    The solution $x=-1$ is called an extraneous root since it is a root of the quadratic formed when simplifying the equation, but it is not a root to the original equation.

    Extraneous roots may occur when certain methods are used to manipulate the equation being solved such as squaring both sides of the equation, or as in this example, multiplying both sides of the equation by an expression of $x$

    There is a point of intersection at $x=2$. We then substitute this value of $x$ into equation $(1)$ or $(2)$ to find the $y$-coordinate of the point of intersection. Substituting this into $(1)$,

    $$
    \begin{align*}y &= \frac{2}{x^2 - 1} \\ &= \frac{2}{2^2 - 1} \\ &= \frac{2}{3} \\ \end{align*}
    $$

    We can check our work by substituting $x=2$ into $(2)$:

    $$
    \begin{align*}y &= \frac{x}{x + 1} \\ &= \frac{2}{2 + 1} \\ &= \frac{2}{3}\end{align*}
    $$

    We get the same value obtained from equation $(1)$.

    Therefore, the point of intersection of the two functions is $\left(2,\frac{2}{3}\right)$.

##### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Solution Continued

From the graph, we can see that the two functions become significantly close near $x=-1$.

Both functions have a vertical asymptote at $x=-1$.

They do not intersect near or at $x=-1$.

There is a point of intersection at $x=2$.

![Graphs of y=2/(x^2-1) and y=x/(x+1) intersecting at (2,2/3)](../../../assets/cemc/advanced-functions-and-pre-calculus/752f7f17-twointersections.png)

This example illustrates that the solution to the equation

$$
\dfrac{2}{x^2-1}=\dfrac{x}{x+1}
$$

can be obtained graphically, using technology, by finding the point of intersection of the two functions

$$
f(x)=\dfrac{2}{x^2 -1} \text{ and } g(x)=\dfrac{x}{x+1}
$$

In our next example, we will demonstrate the use of graphing technology to solve such an equation.

#### Example 3

Solve $\dfrac{2x}{x-3}-1=\dfrac{1}{x^2}$.

??? success "Solution"

    To solve this equation, we first consider the factors of each denominator to identify the restrictions on $x$:

    $$
    \dfrac{2x}{x-3}-1=\dfrac{1}{x^2},\ x \neq 0,3
    $$

    Multiply both sides by the lowest common denominator (LCD), $x^2(x-3)$, and simplify:

    $$
    \begin{align*}{\color{BrickRed}{x^2(x - 3)}}\left(\frac{2x}{x - 3} - 1\right) &= \left(\frac{1}{x^2}\right){\color{BrickRed}{x^2(x - 3)}} \\ {\color{BrickRed}{x^2\cancel{(x - 3)}}}\left(\frac{2x}{\cancel{x - 3}}\right) - 1{\color{BrickRed}{x^2(x - 3)}} &= \left(\frac{1}{\cancel{x^2}}\right){\color{BrickRed}{\cancel{x^2}(x - 3)}} \\ 2x^3 - x^3 + 3x^2 &= x - 3 \\ 0 &= x^3 + 3x^2 - x + 3 \end{align*}
    $$

    The result is a cubic equation. We need to apply the factor theorem to factor and solve the cubic equation.

    For $P(x) = x^3+3x^2-x+3$, find $k$ such that $P(k)=0$ then $(x-k)$ is a factor.

    The rational roots theorem provides the test values to use with the factor theorem. Testing with values $k \in \{\pm 1, \pm3\}$, all factors of the constant $3$ divided by factors of the leading coefficient $1$, we see

    $$
    P(1) = 6,\ P(-1)=6,\ P(3) =54,\ P(-3) =6
    $$

    We notice here that $P(\pm 1)\neq 0, P(\pm 3)\neq 0$. Therefore, $x^3+3x^2-x+3=0$ has no rational roots.

    We will need to solve this equation using graphing technology. We have three options.

    **Option 1:** We can work with the polynomial equation, keeping in mind the restrictions on the original equation.

    Using the worksheet, we will graph the function $f(x)=x^3+3x^2-x+3$. The worksheet is set up to determine the points of intersection of two rational functions. Note that a polynomial function is a rational function with a constant denominator. Then solve the equation by determining when $f(x)=0$; that is, by finding the zeros or $x$-intercepts of the function. Other graphing technology may require additional steps to calculate the points of intersection. By selecting the $x$-intercept on the graph, the coordinates of the point will appear in the legend.

    ![Graphs of f(x)=x^3+3x^2-x+3 and g(x)=0 intersecting at (-3.525,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/f57664d6-example3option1.png)

    There is only one solution:

    $$
    x \approx -3.525
    $$

    The graph of this function intersects the $x$-axis at only one location. This is the solution to the cubic equation as well as the original rational equation, since it satisfies the restrictions that $x\neq 0,\,3$.

    **Option 2:** We can work with the original equation and create two functions using the rational expressions from each side of the equation.

    $$
    f(x)=\dfrac{2x}{x-3}-1 \text{ and } g(x)=\dfrac{1}{x^2}
    $$

    Using the worksheet, we graph the two functions and determine where the graphs intersect.

    This time we select the point of intersection to obtain the coordinates of the point.

    There is only one solution.

    $$
    x \approx -3.525
    $$

    ![Graphs of f(x)=(2x/(x-3))-1 intersecting g(x)=1/(x^2) at (-3.52, 0.08)](../../../assets/cemc/advanced-functions-and-pre-calculus/963204c6-example3option2.png)

    **Option 3:** We can rearrange the original equation by moving all terms to one side with zero on the other.

    $$
    \dfrac{2x}{x-3}-1-\dfrac{1}{x^2}=0,\ x \neq 0,3
    $$

    We then define and graph the related function on the left side of the equation, $f(x)=\dfrac{2x}{x-3}-1-\dfrac{1}{x^2}$. By graphing $f(x)$, determine when $f(x)=0$; that is, find the zeros of $x$-intercepts of the function.

    There is only one solution:

    $$
    x \approx -3.525
    $$

    ![Graphs of f(x)=(2x/(x-3))-1-(1/(x^2)) intersecting g(x)=0 at (-3.52, 0.00)](../../../assets/cemc/advanced-functions-and-pre-calculus/9d1cac54-example3option3.png)

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

Our next example involves distance, time, and speed.

#### Example 4

Pedro left home at noon and cycled $72\text{ km}$ to his family cottage. His sister, Alexandra, left home on her bike at $1$ PM and arrived at the cottage $12$ minutes after Pedro. If she cycles, on average, $3\text{ km/h}$ faster than Pedro, how long did it take Pedro to make the trip, and what was his average speed?

??? success "Solution"

    Let $t$ represent the time it took, in hours, for Pedro to cycle to the cottage.

    Pedro and Alexandra both travelled $72$ km. Pedro took $t$ hours to make the trip. Alexandra left an hour after Pedro and arrived $12$ minutes after Pedro. So, to determine her time, we must take Pedro's time, $t$, subtract $1$ hour, and add $12$ minutes. Note that $12$ minutes $= \dfrac{12}{60}$ hours $=0.2$ hours. Therefore, Alexandra's time is $t-1+0.2=t-0.8$ hours. To determine speed, we use the formula

    $$
    \text{speed} = \dfrac{\text{distance}}{\text{time}}
    $$

    Therefore, Pedro's speed is $\dfrac{72}{t}$ and Alexandra's speed is $\dfrac{72}{t-0.8}$.

    We can organise this information into a distance, time, and speed chart:

    |   | Distance (km) | Cycling Time (h) | Speed (km/h) |
    | --- | --- | --- | --- |
    | Pedro | $72$ | $t$ | $\dfrac{72}{t}$ |
    | Alexandra | $72$ | $\begin{aligned} & t-1+0.2 \\ &=t-0.8\end{aligned}$ | $\dfrac{72}{t-0.8}$ |

    Use this information in the chart, along with any additional information in the problem, to create an equation that will allow us to solve for $t$.

    Alexandra can cycle $3\text{ km/h}$ faster than Pedro. So

    $$
    \begin{align*} \text{Pedro's speed} + \, 3&= \text{Alexandra's speed} \\ \dfrac{72}{t}+3 &= \dfrac{72}{t-0.8},\ t \gt 0.8 \end{align*}
    $$

    Remember to determine admissible values of the variable from the equation and context of the problem. Since $t-0.8$ represents the time it took Alexandra to bike, this time must be positive.

    To solve this equation, we first multiply each side of the equation by the lowest common denominator:

    $$
    {\color{BrickRed}t(t-0.8)}\left(\dfrac{72}{t}+3 \right)=\left(\dfrac{72}{t-0.8}\right){\color{BrickRed}t(t-0.8)}
    $$

    Expanding and simplifying, we obtain a quadratic equation that can be solved using the quadratic formula:

    $$
    \begin{align*} 72(t-0.8)+3t(t-0.8) &=72t \\ 72t-57.6+3t^2-2.4t &=72t \\ 3t^2-2.4t-57.6 &=0 \end{align*}
    $$

    $$
    \begin{align*} t &=\dfrac{2.4 \pm \sqrt{(-2.4)^2-4(3)(-57.6)}}{2(3)} \end{align*}
    $$

    So, $t=4.8$ or $t=-4$, but $t \gt 0.8$, so $t=4.8$ hours and $t=-4$ is an extraneous root.

    Thus, Pedro's speed is $\dfrac{72}{4.8} = 15$ km/h.

    Therefore, it took Pedro $4$ hours and $48$ minutes, at an average speed of $15$ km/h, to bike to his family cottage.

## Lesson Part 4

### Examples

#### Example 5

The student council at a local high school purchased a case of ball caps for $\$ 495$. They had all the hats crested at a cost of $\$3.50$ per hat. Five hats were given away at an assembly and the rest were sold for a total of $\$825$, making a profit of $\$3.25$ on each hat sold. How many hats were in the case purchased, and at what price were the hats sold?

??? success "Solution"

    Let $x$ represent the number of hats in the case $(x \gt 5,\ x \in \mathbb{Z})$.

    Now,

    $$
    \text{ Revenue per hat } - \text{ Cost per hat } = \text{ Profit per hat }
    $$

    Using this statement, can you determine an equation to model this situation?

    $$
    \begin{align*} \text{ Cost per hat } &=\dfrac{\text{Cost of the case of hats}}{\text{Number of hats in the case}} + \text{Cost per hat for cresting} \\ & =\dfrac{\$ 495}{x}+ \$ 3.50 \\ \text{ Revenue per hat } &=\dfrac{\text{Total revenue}}{\text{Number of hats sold}} \\ &=\dfrac{\$ 825}{x-5} \\ \text{ Profit per hat } &= \$3.25 \end{align*}
    $$

    Now, create and solve the rational equation needed to solve this problem. The equation is obtained by taking the revenue per hat and subtracting the cost per hat and setting this equal to $\$3.25$, the profit per hat:

    $$
    \begin{align*} \dfrac{825}{x-5}-\left(\dfrac{495}{x} + 3.50\right) &= 3.25,\ x \gt 5 \\ \dfrac{825}{x-5}-\dfrac{495}{x}-3.50 &=3.25 \end{align*}
    $$

    Multiplying both sides of the equation by $x(x-5)$ and simplifying, we obtain a quadratic equation:

    $$
    \begin{align*} {\color{BrickRed}x(x-5)}\left(\dfrac{825}{x-5} - \dfrac{495}{x}\right) &=6.75{\color{BrickRed}x(x-5)} \\ 825{\color{BrickRed}x}-495{\color{BrickRed}(x-5)} &= 6.75{\color{BrickRed}x(x-5)} \\ 825x-495x+2475 &= 6.75x^2-33.75x \end{align*}
    $$

    Using the quadratic formula, we obtain the solution:

    $$
    \begin{align*} 0 &=6.75x^2-363.75x-2475 \\ x &=\dfrac{363.75 \pm \sqrt{(-363.75)^2-4(6.75)(-2475)}}{2(6.75)} \\ x &=60 \text{ or } x=-\dfrac{55}{9}\ (\approx -6.1) \end{align*}
    $$

    Since $x\gt 5$ and $x\in \mathbb{Z}$, $x=60$. The price per hat is given by $\dfrac{\$825}{60-5}=\$15$. Therefore, there were $60$ hats in the case and the hats were sold at $\$15$ each.

#### Example 6

State any restriction on $x$, and solve the equation

$$
1-\dfrac{x}{1+\dfrac{x}{x-1}}=x
$$

??? success "Solution"

    The denominator of a rational expression must not equal $0$. Thus,

    $$
    \begin{array}{ccc} x-1 \neq 0 & \text{and} & \begin{align*} 1 + \dfrac{x}{x - 1} &\neq 0 \\ {\color{BrickRed}(x - 1)}\left(1 + \dfrac{x}{x - 1}\right) &\neq 0 {\color{BrickRed}(x - 1)} \\ {\color{BrickRed}(x - 1)}\left(1\right) + {\color{BrickRed}(x - 1)}\left(\dfrac{x}{x - 1}\right) &\neq 0 {\color{BrickRed}(x - 1)} \\ x - 1 + x &\neq 0 \\ 2x - 1 &\neq 0 \end{align*} \\ \end{array}
    $$

    From these two conditions, we can conclude that the non-permissible values of $x$ are $1$ and $\dfrac{1}{2}$.

    Now, let's solve the equation. The second term on the left side of the equation

    $$
    1-\dfrac{x}{1+\dfrac{x}{x-1}}=x
    $$

    appears complicated. But this term can be easily simplified by multiplying the numerator and denominator by $x-1$, which is allowed since $x\neq 1$. In doing this, we can change the fractional expression within the denominator to a linear expression:

    $$
    \begin{align*} 1 - \dfrac{x{\color{BrickRed}(x - 1)}}{\left(1 + \dfrac{x}{x - 1}\right){\color{BrickRed}(x - 1)}} &= x,\ x \neq \dfrac{1}{2}, 1 \\ 1 - \dfrac{x(x - 1)}{x - 1 + x} &= x \\ \end{align*}
    $$

    We can now simplify the equation by multiplying both sides of the equation by $2x-1$, which is allowed since $x\neq \dfrac{1}{2}$:

    $$
    {\color{BrickRed}(2x - 1)}\left(1 - \dfrac{x(x - 1)}{2x - 1}\right) = x{\color{BrickRed}(2x - 1)}
    $$

    By expanding and simplifying, we obtain a quadratic equation, which can be solved by factoring:

    $$
    \begin{align*} {\color{BrickRed}(2x - 1)}\left(1\right) - {\color{BrickRed}(2x - 1)}\left(\frac{x(x - 1)}{2x - 1}\right) &= x{\color{BrickRed}(2x - 1)}\\ 2x - 1 - x(x - 1) &= x(2x - 1) \\ 2x - 1 - x^2 + x &= 2x^2 - x \\ 3x^2 - 4x + 1 &= 0 \\ (3x - 1)(x - 1) &= 0 \\ x &= \frac{1}{3}, 1 \end{align*}
    $$

    But $x \neq \dfrac{1}{2}, 1$. So $x = 1$ must be an extraneous root. Therefore, $x = \dfrac{1}{3}$.

### Summary

Rational equations can be solved algebraically or graphically (with and without technology).

**Solving a rational equation algebraically**:

<!-- -->

-   Express the denominators of all terms in the equation in factored form to identify any restrictions on the variable. Keep in mind any physical limitations when solving a real-life problem.
-   Multiply each side of the rational equation by the lowest common denominator to obtain a polynomial equation.
-   Solve the polynomial equation using an appropriate method.
-   Check for extraneous roots based on the restrictions on the variable.

**Solving a rational equation graphically**:

<!-- -->

-   Two functions can be graphed. The solution is given by the $x$-coordinate of the point(s) of intersection.
-   A single function can be graphed. The solutions to the equation are the zeros of the function.

??? success "Answers"

    1.  <!-- -->

        a.  $x = 6$
        b.  $x = -\frac{3}{2}, 0$
        c.  $x = 2\pm\sqrt{11}$
        d.  no solution
        e.  $x = -5$

    2.  <!-- -->

        a.  $x = -2,-1,2$
        b.  $x = -\frac{3}{2},-1, 3$

    3.  <!-- -->

        a.  $(-1,-5)$\
            ![Graph of f(x) and g(x) intersecting at (-1,-5)](../../../assets/cemc/advanced-functions-and-pre-calculus/86da5f3d-answer3a.png)
        b.  $(11,\frac{1}{5})$\
            ![Graph of f(x) and g(x) intersecting at (11,1/5)](../../../assets/cemc/advanced-functions-and-pre-calculus/ccfd8715-answer3b.png)
        c.  $(0,0),(-\frac{5}{2}, -\frac{5}{9})$\
            ![Graph of f(x) and g(x) intersecting at (0,0),(-5/2,-5/9)](../../../assets/cemc/advanced-functions-and-pre-calculus/914f7be4-answer3c.png)
        d.  $(-\frac{2}{3},-3), (4,4)$\
            ![Graph of f(x) and g(x) intersecting at (-2/3,-3),(4,3)](../../../assets/cemc/advanced-functions-and-pre-calculus/9ef85c16-answer3d.png)

    4.  $\frac{3}{8}$

    5.  $15~\text{h}$

    6.  $4$ shots

    7.  $0.25~\text{L}$

    8.  $6~\text{km/h}$

    9.  $16$ people

    10. <!-- -->

        a.  $n = \dfrac{5(1+\sqrt{5})}{2}$
        b.  $n = 5+5\sqrt{2}$

    11. $\text{VA:}$ $x = -\frac{1}{2}$, $x = -4$, $\text{HA:}$ $y = \frac{1}{2}$. The graph crosses the horizontal asymptote at $(-\frac{28}{11}, \frac{1}{2})$.

    12. <!-- -->

        a.  Restriction: $x \neq -\frac{7}{2}, -3, -2$, Solution: $x = -4$
        b.  Restriction: $x \neq 0,1,2,3,4$, Solution: $x = -2,6$

    13. Approximately $50~\text{km/h}$

## Exercises

1.  Solve each of the following equations algebraically.

    <!-- -->

    a.  $\dfrac{x^2 - 5x - 6}{2x^2 - x - 3} = 0$
    b.  $\dfrac{2}{x + 2} = \dfrac{2x + 1}{x + 1}$
    c.  $\dfrac{7 - x}{x} = \dfrac{x - 3}{x + 2}$
    d.  $\dfrac{x}{x - 2} + \dfrac{1}{1 - x} = \dfrac{x}{x^2 - 3x + 2}$
    e.  $\dfrac{2}{x - 3} + \dfrac{3}{x + 2} - \dfrac{5}{x + 1} = 0$

2.  Determine the roots of the following equations.

    <!-- -->

    a.  $\dfrac{x^2 + x + 4}{2x + 1} = \dfrac{4}{x}$
    b.  $\dfrac{2x^2 - x}{3} - 4 = \dfrac{3}{x}$

3.  For each of the following pairs of rational functions, determine the point(s) of intersection of the two functions and illustrate the situation graphically.

    <!-- -->

    a.  $f(x) = \dfrac{2}{x} - 3$ and $g(x) = \dfrac{5}{x}$
    b.  $f(x) = \dfrac{3}{x + 4}$ and $g(x) = \dfrac{2}{x - 1}$
    c.  $f(x) = \dfrac{x}{x + 7}$ and $g(x) = \dfrac{ - x}{x - 2}$
    d.  $f(x) = \dfrac{8}{x - 2}$ and $g(x) = \dfrac{4 + 3x}{x}$

4.  The denominator of a fraction is $2$ more than twice the numerator. If $7$ is added to both the numerator and the denominator the new fraction would be equivalent to $\frac{2}{3}$. What is the original fraction?

5.  Working together, Dan and Dory can clean their house in $6$ hours. On her own, Dory can clean the house in $10$ hours. How long does it take Dan to clean the house without any help from Dory?

6.  Anton has made $40 \%$ of his free-throw shots, after attempting $20$ shots at a free-throw competition. How many more consecutive shots must he make in order to increase his percentage to $50 \%$?

7.  How many litres of water must be added to $0.5 ~ \text{L}$ of a $30 \%$ salt solution to obtain a $20\%$ salt solution?

8.  It takes Karin $8$ hours to kayak $18~\text{km}$ up river and $18~\text{km}$ back down the river. If the river is flowing at $3~\text{km/h}$, how fast did she paddle assuming she paddled at a constant speed?

9.  An Italian tour company provides a bus tour of the Amalfi Coast for a maximum of $32$ people at a total cost of $\$ 1200$. A local site-seeing group decide to book the tour. The organizer of the group determines that the cost per person will be reduced by $\$ 15$ if four more people were to join the tour. How many people initially signed up for the bus tour?

10. <!-- -->

    a.  In mathematics, two positive numbers are in a golden ratio if the ratio of the larger number to the smaller number is equal to the ratio of their sum to the larger number. If $5$ and $n$ are in a golden ratio, where $n \gt 5$, find the exact value of $n$.
    b.  Two positive numbers are in the silver ratio if the ratio of the larger number to the smaller number is equal to the ratio of the sum of the smaller number plus twice the larger number to the larger number. If $5$ and $n$ are in a silver ratio, where $n \gt 5$, find the exact value of $n$.

11. Given a rational function $f(x) = \dfrac{x^2 - x - 12}{2x^2 + 9x + 4}$, determine all asymptotes of the function. Show, algebraically, that the graph of the function will cross the horizontal asymptote.

12. Identify all restrictions on the variable, $x$, and solve each equation.

    <!-- -->

    a.  $\dfrac{x + 3}{1 - \dfrac{3}{1 - \dfrac{1}{x + 3}}} = -\dfrac{x}{2}$
    b.  $\dfrac{1}{x^2 - x} + \dfrac{1}{x^2 - 3x + 2} + \dfrac{1}{x^2 - 5x + 6} + \dfrac{1}{x^2 - 7x + 12} = \dfrac{1}{3}$

13. Maggie is driving to Kamloops, a distance of $450~\text{km}$ from her home. Her car burns fuel at a rate of $\left(0.0007x + \dfrac{4}{x}\right)~ \text{L/km}$ when driving at a constant speed of $x$ km/h. If gasoline costs $\$1.20/ \text{L}$, at approximately what speed should Maggie travel to keep the cost of the trip to $\$62.00$? (Note: speed limits restrict speeds to a maximum of $100~\text{km/h}$)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  First determine the restrictions on $x$. For the equation $\dfrac{x^2+x+4}{2x+1}=\dfrac{4}{x}$, $2x+1\neq0$ and $x\neq0$ so $x\neq -\frac{1}{2}, 0$. Multiply both sides of the equation by the LCD (lowest common denominator), $x(2x+1)$, and solve the resulting equation.

            $$
            \begin{align*} x(2x+1)\left(\frac{x^2+x+4}{2x+1}\right)&=x(2x+1)\left(\frac{4}{x}\right)\\ x(x^2+x+4)&= 4(2x+1) \\ x^3+x^2+4x &= 8x+4\\ x^3+x^2-4x-4 &= 0\\ x^2(x+1)-4(x+1) &= 0 \\ (x+1)(x^2-4) &=0\\ (x+1)(x-2)(x+2) &= 0 \end{align*}
            $$

            Therefore, $x=-2, -1, 2$, all of which satisfy $x\neq -\frac{1}{2}, 0$.

        b.  First determine the restrictions on $x$. For the equation $\dfrac{2x^2-x}{3}-4 = \dfrac{3}{x}$, $x \neq 0$. Multiply both sides by the LCD, $3x$, and solve the resulting equation.

            $$
            \begin{align*} 3x\left(\frac{2x^2-x}{3}-4\right) &= 3x \left(\frac{3}{x}\right)\\ x(2x^2-x)-4(3x) &= 3(3)\\ 2x^3-x^2-12x &= 9\\ 2x^3-x^2-12x-9 &= 0 \end{align*}
            $$

            By the factor theorem, if $f(x)=2x^3-x^2-12x-9$ and $f(-1)=0$, then $(x+1)$ is a factor.

            |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   | $2x^2$ | $-$ | $3x$ | $-$ | $9$ |
            | $x + 1$ |   | $2x^3$ | $-$ | $x^2$ | $-$ | $12x$ | $-$ | $9$ |
            |   | $-$ | $(2x^3$ | $+$ | $2x^2)$ |   |   |   |   |
            |   |   |   |   | $-3x^2$ | $-$ | $12x$ |   |   |
            |   |   |   | $-$ | $(-3x^2$ | $-$ | $3x)$ |   |   |
            |   |   |   |   |   |   | $-9x$ | $-$ | $9$ |
            |   |   |   |   |   | $-$ | $(-9x$ | $-$ | $9)$ |
            |   |   |   |   |   |   |   |   | $0$ |

            So, $f(x)=2x^3-x^2-12x-9 = (x+1)(2x^2-3x-9) = (x+1)(x-3)(2x+3)=0$.

            Therefore, $x=-\frac{3}{2}, -1, 3$, all of which satisfy $x\neq0$.

    3.  There is no solution provided for this question.

    4.  Let $x$ represent the value in the numerator and $y$ represent the value in the denominator of the fraction. Now,

        $$
        y=2x+2 \tag{1}
        $$

        and

        $$
        \frac{x+7}{y+7}=\frac{2}{3} \tag{2}
        $$

        Substituting $(1)$ into $(2)$,

        $$
        \begin{align*} \frac{x+7}{(2x+2)+7}&=\frac{2}{3}\\ \frac{x+7}{2x+9} &= \frac{2}{3}\\ 3x+21 &= 4x+18\\ \therefore x &= 3\\ \therefore y &= 2(3)+2 = 8 \end{align*}
        $$

        Therefore, the original fraction is $\frac{3}{8}$.

    5.  There is no solution provided for this question.

    6.  Let $x$ represent the number of consecutive free-throw shots Anton must make. Since Anton has made $40 \%$ of his free-throw shots, after attempting $20$, he has made $8$ shots. To determine the percent of shots made we can use the formula:

        $$
        \textrm{Percent} = \frac{\textrm{Successful Free-Throws}}{\textrm{Total Free-Throws}}\times 100
        $$

        Then,

        $$
        \begin{align*} 50 &= \frac{8+x}{20+x}\times 100\\ 0.5 &= \frac{8+x}{20+x}\\ 10 + 0.5x &= 8+x\\ \therefore x &= 4 \end{align*}
        $$

        Therefore, Anton must make $4$ consecutive free-throw shots to increase his percentage to $50 \%$.

    7.  There is no solution provided for this question.

    8.  Let $x$ represent the speed, in $\text{km/h}$, that Karin paddled. When Karin was paddling upstream, the current was travelling in the opposite direction so the speed at which she travelled upstream was $(x-3)$ km/h. Similarly, when Karin paddled downstream, the current was travelling in the same direction so the speed at which she travelled downstream was $(x+3)$ km/h. Note that $x \gt 3$ in order for Karin to travel upstream $18~\text{km}$. Now,

        $$
        \begin{align*} \text{Total Time} &= \text{Time Upstream} + \text{Time Downstream} \\ \text{Total Time} &= \frac{\text{Distance Upstream}}{\text{Speed Upstream}} + \frac{\text{Distance Downstream}}{\text{Speed Downstream}}\\ 8 &= \frac{18}{x-3} + \frac{18}{x+3}, x \gt 3\\ 8(x-3)(x+3) &=\frac{18}{x-3}(x-3)(x+3) + \frac{18}{x+3}(x-3)(x+3)\\ 8(x^2-9) &= 18(x+3)+18(x-3)\\ 8x^2-72 &= 36x\\ 8x^2-36x-72 &= 0\\ 2x^2-9x-18 &= 0\\ (2x+3)(x-6) &= 0 \end{align*}
        $$

        $x=\frac{-3}{2}$ or $x=6$, but $x \gt 3$ therefore $x=6~\text{km/h}$. Karin paddled at a speed of $6 \text{ km/h}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Equating the ratios and representing them as fractions,

            $$
            \begin{align*} n:5 &= (5+n):n\\ \frac{n}{5} &= \frac{5+n}{n}\\ n^2 &= 25+5n\\ n^2-5n-25 &= 0\\ n &= \frac{5 \pm \sqrt{(-5)^2-4(1)(-25)}}{2(1)}\\ &= \frac{5\pm\sqrt{125}}{2}\\ &= \frac{5\pm 5\sqrt{5}}{2}\\ &= \frac{5(1\pm \sqrt{5})}{2} \end{align*}
            $$

            But $n \gt 0$ so $n=\frac{5(1+\sqrt{5})}{2}$.

        b.  &nbsp;

            $$
            \begin{align*} n:5 &= (5+2n):n\\ \frac{n}{5} &= \frac{5+2n}{n}\\ n^2 &= 25+10n\\ n^2-10n-25 &= 0\\ n &= \frac{10 \pm \sqrt{(-10)^2-4(1)(-25)}}{2(1)}\\ &= \frac{10\pm\sqrt{200}}{2}\\ &= \frac{10\pm 10\sqrt{2}}{2}\\ &= 5\pm 5\sqrt{2} \end{align*}
            $$

            But $n \gt 0$, so $n=5+5\sqrt{2}$.

    11. There is no solution provided for this question.

    12. <!-- -->

        a.  Determining the restrictions on $x$ for the equation $\dfrac{x+3}{1-\dfrac{3}{1-\dfrac{1}{x+3}}}=-\dfrac{x}{2}$,

            $$
            \begin{align*} x+3 &\neq 0\\ x &\neq -3 \end{align*}
            $$

            and

            $$
            \begin{align*} 1-\dfrac{1}{x+3} &\neq 0\\ \dfrac{(x+3)-1}{x+3} & \neq 0\\ x+2 &\neq 0\\ x & \neq -2 \end{align*}
            $$

            and

            $$
            \begin{align*} 1-\frac{3}{1-\dfrac{1}{x+3}} &\neq 0\\ 1-\dfrac{3(x+3)}{(1-\dfrac{1}{x+3})(x+3)} &\neq 0\\ \dfrac{(x+2)-(3x+9)}{x+2} &\neq 0\\ -2x-7 &\neq 0\\ x &\neq -\tfrac{7}{2} \end{align*}
            $$

            we see that $x\neq -\frac{7}{2}, -3, -2$. Solving,

            $$
            \begin{align*} \dfrac{x+3}{1-\dfrac{3}{1-\dfrac{1}{x+3}}} &=-\dfrac{x}{2}\\ \dfrac{x+3}{1-\dfrac{3}{\left(\dfrac{x+3-1}{x+3}\right)}} &= -\dfrac{x}{2}\\ \dfrac{x+3}{1-\dfrac{3x+9}{x+2}} &= -\dfrac{x}{2}\\ \dfrac{x+3}{\left(\dfrac{x+2-3x-9}{x+2}\right)} &= -\dfrac{x}{2}\\ \dfrac{x+3}{\left(\dfrac{-2x-7}{x+2}\right)} &= -\dfrac{x}{2}\\ \dfrac{-(x+3)(x+2)}{2x+7} &= -\dfrac{x}{2}\\ 2(2x+7)\left(\dfrac{(x+3)(x+2)}{2x+7}\right) &= 2(2x+7)\left(\dfrac{x}{2}\right)\\ 2(x^2+5x+6) &= x(2x+7)\\ 2x^2+10x+12 &= 2x^2+7x\\ 3x+12 &= 0\\ x &= -4 \end{align*}
            $$

            Therefore, $x=-4$ which satisfies $x\neq -\frac{7}{2}, -3, -2$.

        b.  First, we need to factor the polynomials in the denominators of each term in order to state restrictions on $x$.

            $$
            \begin{align*} \frac{1}{x^2-x}+\frac{1}{x^2-3x+2}+\frac{1}{x^2-5x+6}+\frac{1}{x^2-7x+12}&=\frac{1}{3}\\ \frac{1}{x(x-1)} + \frac{1}{(x-1)(x-2)}+ \frac{1}{(x-2)(x-3)} + \frac{1}{(x-3)(x-4)} &= \frac{1}{3}\\ \end{align*}
            $$

            So, $x\neq 0, 1, 2, 3, 4$.

            If we multiply both sides of this equation by the LCD, $3x(x-1)(x-2)(x-3)(x-4)$, the resulting equation will be a 5th degree polynomial equation. Consider this alternate approach which allows for simplification as the terms on the left side of the equation are added. Add the first two fractions only.

            $$
            \begin{align*} \frac{1}{x(x-1)} + \frac{1}{(x-1)(x-2)} &= \frac{x-2+x}{x(x-1)(x-2)}\\ &= \frac{2(x-1)}{x(x-1)(x-2)}\\ &= \frac{2}{x(x-2)} \end{align*}
            $$

            Then, add the third fraction to this sum.

            $$
            \begin{align*} \frac{2}{x(x-2)} + \frac{1}{(x-2)(x-3)} &= \frac{2(x-3)+x}{x(x-2)(x-3)}\\ &= \frac{3(x-2)}{x(x-2)(x-3)}\\ &= \frac{3}{x(x-3)} \end{align*}
            $$

            Finally, add the fourth fraction to the cumulative sum.

            $$
            \begin{align*} \frac{3}{x(x-3)} + \frac{1}{(x-3)(x-4)} &= \frac{3(x-4)+x}{x(x-3)(x-4)}\\ &= \frac{4(x-3)}{x(x-3)(x-4)}\\ &= \frac{4}{x(x-4)} \end{align*}
            $$

            Thus, $\dfrac{4}{x(x-4)}=\dfrac{1}{3}$. Now multiply both sides of the equation by the LCD, $3x(x-4)$ and simplify.

            $$
            \begin{align*} 3x(x-4)\left(\frac{4}{x(x-4)}\right) &= 3x(x-4)\left(\frac{1}{3}\right)\\ 12 &= x(x-4)\\ x^2-4x-12 &= 0\\ (x-6)(x+2) &= 0 \end{align*}
            $$

            Therefore, $x=6$ or $x=-2$ both of which satisfy $x\neq 0, 1, 2, 3, 4$.

    13. There is no solution provided for this question.
