---
title: "Lesson 5: Solving Absolute Value Equations"
source: "https://courseware.cemc.uwaterloo.ca/44/154/assignments/1199"
course: "Introduction to Functions"
---

# Lesson 5: Solving Absolute Value Equations

## Graphical Solutions of an Absolute Value Equation

### Graphical Solutions of an Absolute Value Equation

In this lesson part, we will look at solving absolute value equations graphically. In subsequent lesson parts, we will look at algebraic solutions to absolute value equations.

#### Graphing Absolute Value Functions

Previously, we have used these guidelines to graph $y=\lvert f(x) \rvert$:

<!-- -->

1.  Graph $y=f(x)$.
2.  Points on $y=f(x)$ whose $y$-values are non-negative remain the same when graphing $y=\lvert f(x) \rvert$.
3.  Points on $y=f(x)$ whose $y$-values are negative are reflected in the $x$-axis when graphing $y=\lvert f(x) \rvert$.

#### Example 1

!!! info ""

    Solve $|x-2|=4$ graphically.

??? success "Solution"

    Our approach is to graph the left side and right side separately and then determine the intersection point(s).

    We begin by graphing $y=x-2$, the line with

    <!-- -->

    -   $y$-intercept $-2$, and
    -   slope $1$.

    ![The graph of the function y equals x minus 2.](../../../assets/cemc/introduction-to-functions/8b9c645b-Example1-1.svg)

    Then, the graph of $y= \lvert x-2 \rvert$ is

    <!-- -->

    -   the same as the graph of $y=x-2$ on the interval $[2,\infty)$, and
    -   a reflection in the $x$-axis of the graph of $y=x-2$ on the interval $(-\infty,2)$.

    !!! info ""

        Recall

        Interval notation is used to represent the set of all real numbers between two endpoints. The two endpoints are listed within a set of brackets. A square bracket indicates the endpoint is included; a round bracket indicates the endpoint is not included.

        For example, $[3,8)$ indicates the interval $3\le x \lt 8$, where $x \in \mathbb{R}$.

    ![The graph of y equals the absolute value of open bracket x minus 2 close bracket.](../../../assets/cemc/introduction-to-functions/a30bb0b8-Example1-2.svg)

    While this graph shows $y= \lvert x-2 \rvert$, the equation we need to solve is $\lvert x-2 \rvert =4$.

    Therefore, we need to determine the $x$-value(s) that correspond to $y=4$.

    We graph $y=4$ and $y= \lvert x-2 \rvert$ and find the point(s) of intersection.

    ![The graph of y equals 4 intersects y equals the absolute value of open bracket x minus 2 close bracket at two points, (negative 2, 4) and (6, 4).](../../../assets/cemc/introduction-to-functions/94726e68-Example1-3.svg)

    The graphs intersect at $(-2,4)$ and $(6,4)$.

    Therefore, the solutions are $x=-2$ or $x=6$.

    We can verify that these are two solutions to $|x-2|=4$:

    <!-- -->

    -   When $x=-2$:

    $\begin{aligned} LS &= \lvert x-2 \rvert\\ &= \lvert {-2}-2 \rvert\\ &= \lvert {-4} \rvert\\ &=4\\ &=RS \end{aligned}$

    <!-- -->

    -   When $x=6$:

    $\begin{aligned} LS &= \lvert x-2 \rvert \\ &= \lvert 6-2 \rvert \\ &= \lvert 4 \rvert \\ &=4\\ &=RS \end{aligned}$

    Notice that the two solutions, $x=-2$ and $x=6$ are both $4$ units away from the number $2$. The equation is $\lvert x-2 \rvert =4$ a way of describing a number, $x$, that is $4$ units away from $2$.

#### Example 2

!!! info ""

    Solve $5 \lvert x-2 \rvert -3=17$ graphically.

??? success "Solution"

    There are at least two ways to solve this equation graphically:

    <!-- -->

    -   Graph $y=5 \lvert x-2 \rvert -3$ (by applying transformations to $y=|x|$) and $y=17$ and determine the $x$-value(s) of the point(s) of intersection.
    -   Rearrange the equation to isolate for $\lvert x-2 \rvert$ and solve the rearranged equation graphically.

    We proceed with the second approach:

    $\begin{aligned} 5 \lvert x-2 \rvert -3&=17\\ 5 \lvert x-2 \rvert &= 20\\ \lvert x-2 \rvert &=4 \end{aligned}$

    To find the solution, we graph $y= \lvert x-2 \rvert$ and $y=4$ and determine the point(s) of intersection.

    This equation was solved in a previous example. The solutions are $x=-2$ or $x=6$.

    ![The graph of y equals 4 intersects y equals the absolute value of open bracket x minus 2 close bracket at two points, (negative 2, 4) and (6, 4).](../../../assets/cemc/introduction-to-functions/94726e68-Example1-3.svg)

    We may check that $x=-2$ and $x=6$ satisfy the original equation by substituting each into $5 \lvert x-2 \rvert -3=17$.

#### Example 3

!!! info ""

    Solve $\lvert (x+1)(x+3) \rvert =3$ graphically.

??? success "Solution"

    As before, we will graph the left side and right side of the equation separately and then determine the intersection point(s).

    We begin by graphing $y=(x+1)(x+3)$, the parabola with

    <!-- -->

    -   zeros $-1$ and $-3$,
    -   axis of symmetry $x=-2$, and
    -   $y_\text{vertex}=(-2+1)(-2+3)=-1$.

    ![The graph of y equals open bracket x plus 1 close bracket times open bracket x plus 3 close bracket.](../../../assets/cemc/introduction-to-functions/85409a8c-Example3-1.svg)

    Then, the graph of $y= \lvert (x+1)(x+3) \rvert$ is

    <!-- -->

    -   the same as the graph of $y=(x+1)(x+3)$ on the domain $(-\infty,-3]\cup[-1,\infty)$, and
    -   a reflection in the $x$-axis of the graph of $y=(x+1)(x+3)$ on the domain $(-3,-1)$.

    ![The graph of y equals the open absolute value of open bracket x plus 1 close bracket times open bracket x plus 3 close bracket close absolute value.](../../../assets/cemc/introduction-to-functions/29137a25-Example3-2.svg)

    While this graph shows $y= \lvert (x+1)(x+3) \rvert$, the equation we need to solve is $\lvert (x+1)(x+3) \rvert =3$.

    Therefore, we need to determine the $x$-value(s) that correspond to $y=3$.

    We graph $y=3$ and $y= \lvert (x+1)(x+3) \rvert$ and find the point(s) of intersection.

    ![The function y equals the open absolute value of open bracket x plus 1 close bracket times open bracket x plus 3 close bracket close absolute value intersects the function y equals 3 at two points, (negative 4, 3) and (0, 3).](../../../assets/cemc/introduction-to-functions/7ad0cbcf-Example3-3.svg)

    The graphs intersect at $(-4,3)$ and $(0,3)$.

    Therefore, the solutions are $x=-4$ or $x=0$.

    We can verify that these are two solutions to $\lvert (x+1)(x+3) \rvert =3$:

    <!-- -->

    -   When $x=-4$:

    $\begin{aligned} LS &= \lvert (x+1)(x+3) \rvert \\ &= \lvert (-4+1)(-4+3) \rvert \\ &= \lvert (-3)(-1) \rvert \\ &= \lvert 3 \rvert\\ &= 3\\ &=RS \end{aligned}$

    <!-- -->

    -   When $x=0$:

    $\begin{aligned} LS &= \lvert (x+1)(x+3) \rvert \\ &= \lvert (0+1)(0+3) \rvert \\ &= \lvert (1)(3) \rvert\\ &=\lvert 3 \rvert\\ &= 3\\ &=RS \end{aligned}$

    Notice that changing the right side of the equation from $3$ to a different number can yield a different number of solutions. This will be explored in a future lesson part.

## Let's Start Thinking

### Graphs of Absolute Value Functions

In a previous lesson, we spent some time looking at graphing absolute value functions.

We saw how to graph the absolute value of a linear function and the absolute value of a quadratic function.

For example, consider $f(x)=2x-4$, represented by the line below.

![The graph of y equals 2x minus 4 has a slope of 2 and a y-intercept of negative 4..](../../../assets/cemc/introduction-to-functions/3b2119ca-LinearAbsoluteFunction-1.svg)

The graph of $y = \left|f(x)\right|$ is this function.

![The graph of y equals the absolute value of f of x has all the negative y-values in the first graph reflected above the x-axis.](../../../assets/cemc/introduction-to-functions/56b1cd93-LinearAbsoluteFunction-2.svg)

The absolute value leaves all of the non-negative $y$-values the same and makes any negative $y$-values positive.

We also considered functions like $g(x)=3(x-1)(x-4)$, whose graph is shown here.

![The parabola y equals g of x opens upwards and has zeros at x equals 1 and 4.](../../../assets/cemc/introduction-to-functions/ff181258-QuadraticAbsoluteFunction-1.svg)

Now, when we make a new graph by taking the absolute value of all the $y$-values, we get this graph.

![The graph of y equals the absolute value of g of x has all the negative y-values made positive. In this case the y-values between x equals 1 and x equals 4.](../../../assets/cemc/introduction-to-functions/07f4cfd2-QuadraticAbsoluteFunction-2.svg)

In this lesson, we will build on our understanding of graphing absolute value functions and develop ways to solve absolute value equations.

!!! abstract "Lesson goals"

    <!-- -->

    -   Solve an absolute value equation graphically.
    -   Solve an equation involving the absolute value of a linear function algebraically.
    -   Solve an equation involving the absolute value of a quadratic function algebraically.

## Graphical Solutions of an Absolute Value Equation

In this lesson part, we will look at solving absolute value equations graphically. In subsequent lesson parts, we will look at algebraic solutions to absolute value equations.

### Graphing Absolute Value Functions

Previously, we have used these guidelines to graph $y=\lvert f(x) \rvert$:

<!-- -->

1.  Graph $y=f(x)$.
2.  Points on $y=f(x)$ whose $y$-values are non-negative remain the same when graphing $y=\lvert f(x) \rvert$.
3.  Points on $y=f(x)$ whose $y$-values are negative are reflected in the $x$-axis when graphing $y=\lvert f(x) \rvert$.

### Example 1

!!! info ""

    Solve $|x-2|=4$ graphically.

??? success "Solution"

    Our approach is to graph the left side and right side separately and then determine the intersection point(s).

    We begin by graphing $y=x-2$, the line with

    <!-- -->

    -   $y$-intercept $-2$, and
    -   slope $1$.

    ![The graph of the function y equals x minus 2.](../../../assets/cemc/introduction-to-functions/8b9c645b-Example1-1.svg)

    Then, the graph of $y= \lvert x-2 \rvert$ is

    <!-- -->

    -   the same as the graph of $y=x-2$ on the interval $[2,\infty)$, and
    -   a reflection in the $x$-axis of the graph of $y=x-2$ on the interval $(-\infty,2)$.

    !!! info ""

        Recall

        Interval notation is used to represent the set of all real numbers between two endpoints. The two endpoints are listed within a set of brackets. A square bracket indicates the endpoint is included; a round bracket indicates the endpoint is not included.

        For example, $[3,8)$ indicates the interval $3\le x \lt 8$, where $x \in \mathbb{R}$.

    ![The graph of y equals the absolute value of open bracket x minus 2 close bracket.](../../../assets/cemc/introduction-to-functions/a30bb0b8-Example1-2.svg)

    While this graph shows $y= \lvert x-2 \rvert$, the equation we need to solve is $\lvert x-2 \rvert =4$.

    Therefore, we need to determine the $x$-value(s) that correspond to $y=4$.

    We graph $y=4$ and $y= \lvert x-2 \rvert$ and find the point(s) of intersection.

    ![The graph of y equals 4 intersects y equals the absolute value of open bracket x minus 2 close bracket at two points, (negative 2, 4) and (6, 4).](../../../assets/cemc/introduction-to-functions/94726e68-Example1-3.svg)

    The graphs intersect at $(-2,4)$ and $(6,4)$.

    Therefore, the solutions are $x=-2$ or $x=6$.

    We can verify that these are two solutions to $|x-2|=4$:

    <!-- -->

    -   When $x=-2$:

    $\begin{aligned} LS &= \lvert x-2 \rvert\\ &= \lvert {-2}-2 \rvert\\ &= \lvert {-4} \rvert\\ &=4\\ &=RS \end{aligned}$

    <!-- -->

    -   When $x=6$:

    $\begin{aligned} LS &= \lvert x-2 \rvert \\ &= \lvert 6-2 \rvert \\ &= \lvert 4 \rvert \\ &=4\\ &=RS \end{aligned}$

    Notice that the two solutions, $x=-2$ and $x=6$ are both $4$ units away from the number $2$. The equation is $\lvert x-2 \rvert =4$ a way of describing a number, $x$, that is $4$ units away from $2$.

### Example 2

!!! info ""

    Solve $5 \lvert x-2 \rvert -3=17$ graphically.

??? success "Solution"

    There are at least two ways to solve this equation graphically:

    <!-- -->

    -   Graph $y=5 \lvert x-2 \rvert -3$ (by applying transformations to $y=|x|$) and $y=17$ and determine the $x$-value(s) of the point(s) of intersection.
    -   Rearrange the equation to isolate for $\lvert x-2 \rvert$ and solve the rearranged equation graphically.

    We proceed with the second approach:

    $\begin{aligned} 5 \lvert x-2 \rvert -3&=17\\ 5 \lvert x-2 \rvert &= 20\\ \lvert x-2 \rvert &=4 \end{aligned}$

    To find the solution, we graph $y= \lvert x-2 \rvert$ and $y=4$ and determine the point(s) of intersection.

    This equation was solved in a previous example. The solutions are $x=-2$ or $x=6$.

    ![The graph of y equals 4 intersects y equals the absolute value of open bracket x minus 2 close bracket at two points, (negative 2, 4) and (6, 4).](../../../assets/cemc/introduction-to-functions/94726e68-Example1-3.svg)

    We may check that $x=-2$ and $x=6$ satisfy the original equation by substituting each into $5 \lvert x-2 \rvert -3=17$.

### Example 3

!!! info ""

    Solve $\lvert (x+1)(x+3) \rvert =3$ graphically.

??? success "Solution"

    As before, we will graph the left side and right side of the equation separately and then determine the intersection point(s).

    We begin by graphing $y=(x+1)(x+3)$, the parabola with

    <!-- -->

    -   zeros $-1$ and $-3$,
    -   axis of symmetry $x=-2$, and
    -   $y_\text{vertex}=(-2+1)(-2+3)=-1$.

    ![The graph of y equals open bracket x plus 1 close bracket times open bracket x plus 3 close bracket.](../../../assets/cemc/introduction-to-functions/85409a8c-Example3-1.svg)

    Then, the graph of $y= \lvert (x+1)(x+3) \rvert$ is

    <!-- -->

    -   the same as the graph of $y=(x+1)(x+3)$ on the domain $(-\infty,-3]\cup[-1,\infty)$, and
    -   a reflection in the $x$-axis of the graph of $y=(x+1)(x+3)$ on the domain $(-3,-1)$.

    ![The graph of y equals the open absolute value of open bracket x plus 1 close bracket times open bracket x plus 3 close bracket close absolute value.](../../../assets/cemc/introduction-to-functions/29137a25-Example3-2.svg)

    While this graph shows $y= \lvert (x+1)(x+3) \rvert$, the equation we need to solve is $\lvert (x+1)(x+3) \rvert =3$.

    Therefore, we need to determine the $x$-value(s) that correspond to $y=3$.

    We graph $y=3$ and $y= \lvert (x+1)(x+3) \rvert$ and find the point(s) of intersection.

    ![The function y equals the open absolute value of open bracket x plus 1 close bracket times open bracket x plus 3 close bracket close absolute value intersects the function y equals 3 at two points, (negative 4, 3) and (0, 3).](../../../assets/cemc/introduction-to-functions/7ad0cbcf-Example3-3.svg)

    The graphs intersect at $(-4,3)$ and $(0,3)$.

    Therefore, the solutions are $x=-4$ or $x=0$.

    We can verify that these are two solutions to $\lvert (x+1)(x+3) \rvert =3$:

    <!-- -->

    -   When $x=-4$:

    $\begin{aligned} LS &= \lvert (x+1)(x+3) \rvert \\ &= \lvert (-4+1)(-4+3) \rvert \\ &= \lvert (-3)(-1) \rvert \\ &= \lvert 3 \rvert\\ &= 3\\ &=RS \end{aligned}$

    <!-- -->

    -   When $x=0$:

    $\begin{aligned} LS &= \lvert (x+1)(x+3) \rvert \\ &= \lvert (0+1)(0+3) \rvert \\ &= \lvert (1)(3) \rvert\\ &=\lvert 3 \rvert\\ &= 3\\ &=RS \end{aligned}$

    Notice that changing the right side of the equation from $3$ to a different number can yield a different number of solutions. This will be explored in a future lesson part.

## Linear Absolute Value Equations

Previously, we solved absolute value equations graphically.

Now, we will look at absolute value equations again, but this time we will solve them algebraically.

### Solving Absolute Value Equations

Here are the steps to solve an equation with one absolute value expression.

<!-- -->

1.  Rearrange the equation to isolate the absolute value.

2.  Consider up to two cases, expressing the absolute value as a piecewise function.

    In each case:

    <!-- -->

    a.  Solve the equation.
    b.  Ensure the solution satisfies the case condition(s).

3.  Check the solutions you found (by using substitution).

Let's begin by solving an absolute value equation in which the term inside the absolute value is linear.

### Example 4

!!! info ""

    Solve $\lvert {-3}x+5 \rvert =4$.

??? success "Solution"

    **Step 1: Isolate the absolute value**

    This is already the case in this equation, $\lvert {-3}x+5 \rvert =4$, the absolute value is by itself on one side of the equation.

    So we can move on to Step 2.

    **Step 2: Consider up to two cases**

    To do so, we need to first revisit the definition of the absolute value function.

    !!! info ""

        Recall

        For $x\in \mathbb{R}$,

        $|x|=\left\{ \begin{array} {ll} x &\text{for } x\geq 0 \\ -x &\text{for } x\lt 0 \\ \end{array} \right.$

    Notice that there are two cases, $x \ge 0$ and $x \lt 0$.

    But the equation in this example contains $\left|-3x + 5\right|$, not $|x|$.

    So replacing each $x$ in the definition with $-3x + 5$, we get this piecewise definition of $\left|-3x + 5\right|$.

    $\lvert {-3}x+5 \rvert =\left\{ \begin{array} {ll} -3x+5 &\text{for } {-3}x+5\geq 0 \\ -(-3x+5) &\text{for } {-3}x+5\lt 0 \\ \end{array} \right.$

    Our next step is to rearrange these two conditions, $-3x + 5 \ge 0$ and $-3x + 5 \lt 0$.

    Consider the two conditions and rewrite them by isolating each for $x$.

    So we subtract $5$ from both sides and divide both sides by $-3$.

    $\begin{aligned} -3 x+5 & \ge 0 \\ -3 x & \geq-5 \\ x & \leq \frac{5}{3} \end{aligned}$

    $\begin{aligned} -3 x+5 &\lt 0 \\ -3 x &\lt -5 \\ x &\gt \frac{5}{3} \end{aligned}$

    Notice that as always, when both sides of the inequalities were divided by a negative, the inequality signs were reversed.

    So we can now write the piecewise definition of $\left|-3x + 5\right|$ using these two conditions.

    $\lvert {-3}x+5 \rvert =\left\{ \begin{array} {ll} -3x+5 &\text{for } x\le \dfrac{5}{3} \\ -(-3x+5) &\text{for } x\gt \dfrac{5}{3} \\ \end{array} \right.$

    We can now consider two cases based on this piecewise definition. The two cases are drawn from the two conditions.

    **Case 1: $x \le \dfrac{5}{3}$**

    **Step 2a: Solve the equation**

    We first solve the original equation for this case.

    We rewrite the equation.

    $|{-3}x+5| =4$

    Next, since this case limits $x \le \dfrac{5}{3}$, the absolute value can be replaced with $-3x + 5$, the first sub function in the piecewise definition.

    $-3x + 5 =4$

    Isolating for $x$,

    $\begin{aligned} -3x + 5 &=4 \\ -3x &= -1 \\ x &=\frac{1}{3} \end{aligned}$

    **Step 2b: Ensure the solution satisfies the case condition(s)**

    In Step 2a, we have two facts about $x$ that must both be true, $x = \dfrac{1}{3}$ and $x \le \dfrac{5}{3}$.

    Sometimes these conditions contradict each other. In those cases, the potential solution is rejected.

    In this case, $x=\dfrac{1}{3}$ satisfies the condition **$x \le \dfrac{5}{3}$.**

    So we need not reject $x = \dfrac{1}{3}$.

    **Case 2: $x \gt \dfrac{5}{3}$**

    **Step 2a: Solve the equation**

    $|{-3}x+5| =4$

    We first solve the equation for this case.

    This time $|{-3}x+5| =4$ is replaced with $-({-3}x+5) =4$. This is because the second subfunction of the piecewise definition applies when $x \gt \dfrac{5}{3}$.

    $\begin{aligned} |{-3}x+5| &=4 \\ -({-3} x+5) &=4 \end{aligned}$

    Next, we can isolate for $x$.

    We first multiply both sides by $-1$, then subtract $5$ from both sides, and then divide both sides by $-3$.

    $\begin{aligned} -({-3} x+5) &=4 \\ -3 x+5 &=-4 \\ -3 x &=-9 \\ x &=3 \end{aligned}$

    **Step 2b: Ensure the solution satisfies the case condition(s)**

    $x=3$ satisfies the condition $x \gt \dfrac{5}{3}$

    Now that we have analyzed both cases, let's check the two solutions.

    **Step 3: Check the solutions**

    We first check $x=\dfrac{1}{3}$.

    $\begin{aligned} L S &=\left|-3 x+5\right| \\ &=\left|-3\left(\dfrac{1}{3}\right)+5\right| \\ &=|-1+5| \\ &=|4| \\ &=4 \\ &=R S \end{aligned}$

    Therefore, since $LS=RS$, $x=\dfrac{1}{3}$ is a solution. ✔

    Next, we check $x=3$.

    $\begin{aligned} L S &=|-3 x+5| \\ &=|-3(3)+5| \\ &=|-9+5| \\ &=|-4| \\ &=4 \\ &=R S \end{aligned}$

    Therefore, since $LS=RS$, $x=3$ is a solution. ✔

### Example 5

!!! info ""

    Solve $4 \lvert x-3 \rvert +3=-5$.

??? success "Solution"

    We follow the same steps as presented in a previous example.

    **Step 1: Isolate the absolute value**

    $$
    \begin{align*} 4 \lvert x-3 \rvert +3&=-5\\ 4 \lvert x-3 \rvert &=-8\\ \lvert x-3 \rvert &=-2 \tag{1} \end{align*}
    $$

    **Step 2: Consider up to two cases**

    The function $f(x)=\lvert x-3 \rvert$ can be expressed as a piecewise function:

    $\lvert x-3 \rvert =\left\{ \begin{array} {ll} x-3 &\text{for } x-3\geq 0 \\ -(x-3) &\text{for } x-3\lt 0 \\ \end{array} \right.$

    or,

    $\lvert x-3 \rvert =\left\{ \begin{array} {ll} x-3 &\text{for } x\geq 3 \\ -(x-3) &\text{for } x\lt 3 \\ \end{array} \right.$

    **Case 1: $x\ge3$**

    Equation $(1)$ becomes:

    $\begin{aligned} |x-3|&=-2\\ x-3 &= -2\\ x &= 1 \end{aligned}$

    But, $x=1$ does not satisfy the condition $x \ge 3$. Therefore, $x=1$ is not a solution to the original equation. We call such an apparent "solution" extraneous.

    !!! info ""

        An extraneous solution (or extraneous root) is a value that satisfies an intermediate equation used in the process of finding the solution, but it does not satisfy the original equation. It is not a solution or root of the original equation.

    **Case 2: $x\lt3$**

    Equation $(1)$ becomes:

    $\begin{aligned} |x-3|&=-2\\ -(x-3) &= -2\\ x-3 &= 2\\ x &= 5 \end{aligned}$

    But, $x=5$ does not satisfy the condition $x \lt 3$. Therefore, $x=5$ is extraneous; it is not a solution.

    Both potential solutions have been rejected: this equation has no solutions.

    We could have predicted that this equation would have no solutions. The equation $\lvert x-3 \rvert =-2$ does not have any solutions because the output of an absolute value is always non-negative; an absolute value can never equal $-2$. In the future, we will make this observation and not deal with both cases independently.

    !!! info ""

        For any function $f(x)$, the equation $|f(x)|=a$ has no solutions when $a \lt 0$.

### Example 6

!!! info ""

    Solve $-2 \lvert 2x+5 \rvert +3=3$.

??? success "Solution"

    **Step 1: Isolate the absolute value**

    $$
    \begin{align*} -2 \lvert 2x+5 \rvert +3 &=3\\ -2 \lvert 2x+5 \rvert &=0\\ \lvert 2x+5 \rvert &=0 \tag{1} \end{align*}
    $$

    **Step 2: Consider up to two cases**

    The function $f(x)=|2x+5|$ can be expressed as a piecewise function:

    $|2x+5|=\left\{ \begin{array} {ll} 2x+5 &\text{for } 2x+5\geq 0 \\ -(2x+5) &\text{for } 2x+5\lt 0 \\ \end{array} \right.$

    The conditions can be isolated for $x$ as follows:

    $\begin{aligned} 2x+5 &\ge0\\ 2x &\ge -5\\ x &\ge -\dfrac{5}{2} \end{aligned}$

    $\begin{aligned} 2x+5 &\lt0\\ 2x &\lt -5\\ x &\lt -\dfrac{5}{2} \end{aligned}$

    Therefore,

    $|2x+5|=\left\{ \begin{array} {ll} 2x+5 &\text{for } x\geq -\dfrac{5}{2} \\ -(2x+5) &\text{for } x\lt -\dfrac{5}{2} \\ \end{array} \right.$

    **Case 1: $x \ge -\dfrac{5}{2}$**

    Equation $(1)$ becomes:

    $\begin{aligned} |2x+5|&=0\\ 2x+5 &= 0\\ 2x &= -5\\ x &= -\dfrac{5}{2} \end{aligned}$

    Notice that $x = -\dfrac{5}{2}$ satisfies the condition $x \ge -\dfrac{5}{2}$.

    **Case 2: $x \lt -\dfrac{5}{2}$**

    Equation $(1)$ becomes:

    $\begin{aligned} |2x+5|&=0\\ -(2x+5) &= 0\\ 2x+5 &= 0\\ 2x &= -5\\ x &= -\dfrac{5}{2} \end{aligned}$

    But, **$x = -\dfrac{5}{2}$** does not satisfy the condition **$x \lt -\dfrac{5}{2}$** so **$x = -\dfrac{5}{2}$** is not a solution of Case 2 (it remains, however, a solution from Case 1).

    **Step 3: Check the solution**

    Check $x = -\dfrac{5}{2}$:

    $\begin{aligned} LS &= -2 \lvert 2x+5\rvert+3\\ &= -2\left \lvert 2\left(-\dfrac{5}{2}\right)+5\right\rvert+3\\ &=-2 \lvert -5+5 \rvert +3\\ &= -2(0)+3\\ &= 3\\ &= RS \end{aligned}$

    Therefore, **$x = -\dfrac{5}{2}$** is a solution to the equation. In fact, it is the only solution to the equation $-2\lvert2x+5\rvert+3=3$.

    We could have predicted that this equation would have exactly one solution. The equation $\lvert2x+5\rvert=0$ has exactly one solution because the output of an absolute value is $0$ only when the input is $0$, and the input $2x+5$ equals zero for only one value of $x$.

    !!! info ""

        For any non-horizontal linear function $f(x)$, the equation $|f(x)|=0$ has exactly one solution. More generally, for any function $g(x)$, the equation $|g(x)|=0$ has the same solutions as $g(x)=0$.

### Summary

The equation $\lvert ax+b \rvert =c$ with $a \ne 0$ has

<!-- -->

-   zero solutions when $c \lt 0$.
-   exactly one solution when $c=0$.
-   exactly two solutions when $c \gt 0$.

### Check Your Understanding 1

#### Question — Version 1

Solve $4|{-4}x-16| + 3 = 15$ for $x$.

#### Answer — Version 1

**$x = -\dfrac{19}{4}$** or **$x = -\dfrac{13}{4}$**

#### Feedback — Version 1

**Step $1$: Isolate the absolute value**

$$
\begin{align*} 4|{-4}x-16| + 3 &= 15 \\ 4|{-4}x-16| &= 12 \\ \lvert {-4}x-16 \rvert &=3 \tag{1} \end{align*}
$$

Since $\left\vert {-4}x-16 \right\vert\gt 0$, the equation has $2$ solutions.

**Step $2$: Find $2$ solutions.**

The absolute value $\lvert -4x-16 \rvert$ can be expressed as a piecewise function as follows:

$\lvert -4x-16 \rvert =\left\{ \begin{array} {ll} -4x-16 &\text{for } {-4}x-16\geq 0 \\ -( -4x-16) &\text{for } {-4}x-16\lt 0 \\ \end{array} \right.$

The conditions can be isolated for $x$ as follows:

$\begin{aligned} -4x-16 &\ge 0 \\ -4x &\ge 16 \\ x &\le 4 \end{aligned}$

$\begin{aligned} -4x-16 &\lt 0 \\ -4x &\lt 16 \\ x &\gt -4 \end{aligned}$

Therefore,

$|{-4}x-16|=\left\{ \begin{array} {ll} -4x-16 &\text{for } x \le -4 \\ -(-4x-16) &\text{for } x \gt 4 \end{array} \right.$

**Case $1$: $x \le -4$**

Equation $(1)$ becomes:

$\begin{aligned} |{-4}x - 16|&=3\\ {-4}x -16 &= 3 \\ x &= - \dfrac{19}{4} \end{aligned}$

Notice that $x = -\dfrac{19}{4}$ satisfies the condition $x \le -4$.

**Case $2$: $x \gt -4$**

Equation $(1)$ becomes:

$\begin{aligned} |{-4}x - 16|&=3\\ -({-4}x - 16) &= 3\\ 4x + 16 &= 3\\ x &= - \dfrac{13}{4} \end{aligned}$

Notice that $x = -\dfrac{13}{4}$ satisfies the condition $x \gt -4$.

**Step $3$: Check the solutions**

Check $x = -\dfrac{19}{4}$:

$\begin{aligned} LS &= 4|{-}4x - 16| + 3 \\ &= 4|{-4}\left(-\dfrac{19}{4}\right) - 16| \\ &= 4|3| + 3 \\ &= 15\\ &= RS \end{aligned}$

Therefore, **$x = -\dfrac{19}{4}$** is a solution to the equation.

Check $x = -\dfrac{13}{4}$:

$\begin{aligned} LS &= 4|{-4x} - 16| +3\\ &= 4|-4\left(-\dfrac{13}{4}\right) - 16| + 3 \\ &= 4|-3|+3 \\ &= 15 \\ &= RS \end{aligned}$

Therefore, **$x = -\dfrac{13}{4}$** is a solution to the equation.

#### Question — Version 2

Solve $2|{5}x-10| + 3 = 3$ for $x$.

#### Answer — Version 2

$x = 2$

#### Feedback — Version 2

**Step $1$: Isolate the absolute value**

$$
\begin{align*} 2|{5}x-10| + 3 &= 3 \\ 2|{5}x-10| &= 0 \\ \lvert {5}x-10 \rvert &= 0 \tag{1} \end{align*}
$$

Since $\lvert {5}x-10 \rvert = 0$, the equation has one solutions.

**Step $2$: Find the solution**

Equation $(1)$ becomes:

$\begin{aligned} \lvert {5}x-10 \rvert &= 0 \\ 5x - 10 &= 0 \\ 5x &= 10 \\ x &= 2 \end{aligned}$

**Step $3$: Check the solutions**

Check $x = 2$:

$\begin{aligned} LS &= 2\lvert {5}x-10 \rvert +3 \\ &= 2\lvert {5}(2)-10 \rvert +3 \\ &= 2\lvert 0 \rvert +3 \\ &= 3 \\ &= RS \end{aligned}$

Therefore, $x = 2$ is a solution to the equation.

#### Question — Version 3

Solve $2|{-5x}+35| + 2 = -4$ for $x$.

#### Answer — Version 3

There are no solutions.

#### Feedback — Version 3

**Step $1$: Isolate the absolute value**

$$
\begin{align*} 2|{-5x}+35| + 2 &= -4 \\ 2|{-5x}+35| + 2 &= -6\\ \lvert {-5x}+35 \rvert &=-3 \tag{1} \end{align*}
$$

Since $\left\vert {-5x}+35 \right\vert \lt 0$, the equation has no solutions.

In previous examples, we have seen that absolute value equations of the form $\lvert ax+b \rvert=c$ can have $0$, $1$, or $2$ solutions. In subsequent examples, we will consider equations of the form $\lvert ax+b \rvert =px+q$. Recall that solutions to this equation are the $x$-coordinates of the points of intersection of $y= \lvert ax+b \rvert$ and $y=px+q$.

### Explore This 1

**Description**

Using the examples given below determine how many roots an equations of the form $|a x+b|=p x+q$ can have.

**Note:** The number of roots of $|a x+b|=p x+q$ is equal to the number of intersection points of $y=|a x+b|$ and $y=p x+q$.

**Example 1**

![The two functions are overlaid when x is greater or equal to negative 3 and distinct when x is less than negative 3.](../../../assets/cemc/introduction-to-functions/6bfe3772-ET1-Example1.png)

There are an infinite number of intesection points.

**Example 2**

![The two functions are askew and intersect at a single point, (0,1).](../../../assets/cemc/introduction-to-functions/3b2f45b0-ET1-Example2.png)

There is one intersection point.

**Example 3**

![The two functions are askew and intersect at two points.](../../../assets/cemc/introduction-to-functions/68ad8a78-ET1-Example3.png)

There are two intersection points.

**Example 4**

![The two functions are askew and never intersect.](../../../assets/cemc/introduction-to-functions/a1dc0ed3-ET1-Example4.png)

There are no intersection points.

**Example 5**

![The two functions intersect at a single point, (negative 3, 0).](../../../assets/cemc/introduction-to-functions/ab191d5c-ET1-Example5.png)

There is one intersection point.

**Example 6**

![The two functions are overlaid when x is less than or equal to negative 3 and distinct where x is greater than negative 3.](../../../assets/cemc/introduction-to-functions/9ba6f4e5-ET1-Example6.png)

There are an infinite number of intersection points.

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Roots of an Absolute Value Equation](https://www.geogebra.org/m/e2fzytch)

### Explore This 1 Summary

Perhaps you noticed that equations of the form $|ax+b|=px+q$ can have $0$, $1$, $2$, or infinitely-many solutions.

Graphically, we could have the following:

$0$ solutions

![The two functions, y equals the absolute value of open brackets x plus 3 close brackets and y equals negative 1, never intersect.](../../../assets/cemc/introduction-to-functions/83be89b0-ExploreThisSummary-1.svg)

$1$ solution

![The linear function, y equals x plus 5, has a single intersection point with the absolute function, y equals the absolute value of open brackets x plus 3 close brackets.](../../../assets/cemc/introduction-to-functions/61ab321f-ExploreThisSummary-2.svg)

$2$ solutions

![The linear function, y equals negative 1 over 4 times x, crosses the absolute function, y equals the absolute value of open brackets x plus 3 close brackets, at 2 points.](../../../assets/cemc/introduction-to-functions/47f6e0ad-ExploreThisSummary-3.svg)

infinitely-many solutions

![The linear function, negative x minus 3, overlaps the absolute function, y equals the absolute value of open brackets x plus 3 close brackets, for all x less than or equal to 3.](../../../assets/cemc/introduction-to-functions/017cb19d-ExploreThisSummary-4.svg)

In subsequent examples, we will solve equations of each of these types.

Let's now look at an absolute value equation that has a variable both inside and outside of the absolute value bars.

### Example 7

!!! info ""

    Determine the root(s) of $2 \lvert 3x-4 \rvert +2x=8$.

??? success "Solution"

    The steps are the same as the ones we have used in previous examples.

    **Step 1: Isolate the absolute value**

    We first subtract $2x$ from both sides and then divide both sides by $2$.

    $\begin{aligned} 2|3 x-4|+2 x &=8 \\ 2|3 x-4| &=8-2 x \\|3 x-4| &=4-x \end{aligned}$

    **Step 2: Consider up to two cases**

    We consider up to two cases based on the piecewise definition of $|3x - 4|$.

    A piecewise definition of $\lvert 3x-4 \rvert$ is

    $\lvert3x-4\rvert=\left\{ \begin{array} {ll} 3x-4 &\text{for } 3x-4\geq 0 \\ -(3x-4) &\text{for } 3x-4\lt 0 \\ \end{array} \right.$

    When we rearrange the two conditions to isolate for $x$, we obtain an equivalent but simpler piecewise definition.

    $\lvert3x-4\rvert=\left\{ \begin{array} {ll} 3x-4 &\text{for } x\geq \dfrac{4}{3} \\ -(3x-4) &\text{for } x\lt \dfrac{4}{3} \\ \end{array} \right.$

    The two cases we'll consider when solving the equation are $x \ge \dfrac{4}{3}$ and $x \lt \dfrac{4}{3}$, the two conditions of the absolute value function.

    **Case 1: $x \ge \dfrac{4}{3}$**

    In Step 1, we had rearranged the original equation to $|3 x-4| =4-x$.

    Case 1 corresponds to the first subfunction of the piecewise function. So that $|3 x-4|$ can be replaced with just $3x - 4$.

    $\begin{aligned} |3 x-4| &=4-x \\ 3 x-4 &=4-x \end{aligned}$

    We then bring all the $x$'s to one side, add $4$ to both sides, and divide both sides by $4$ .

    $\begin{aligned} 3 x-4 &=4-x \\ 4 x-4 &=4 \\ 4 x &=8 \\ x &=2 \end{aligned}$

    We get that $x = 2$.

    As always, it is necessary to confirm that the root that is found satisfies the case condition.

    So we note that $x=2$ satisfies the condition $x \ge \dfrac{4}{3}$.

    **Case 2: $x \lt \dfrac{4}{3}$**

    In this case, $|3 x-4|$ is replaced with $-(3x - 4)$, the second subfunction.

    $\begin{aligned} |3 x-4| &=4-x \\ -(3 x-4) &=4-x \end{aligned}$

    Then we can multiply both sides by $-1$ to get $3x - 4 = -4 + x$ followed by the standard rearranging.

    $\begin{aligned} -(3 x-4) &=4-x \\ 3 x-4 &=-4+x \\ 2 x-4 &=-4 \\ 2 x &=0 \\ x &=0 \end{aligned}$

    We get that $x = 0$.

    Finally, we note that $x=0$ satisfies the condition $x \lt \dfrac{4}{3}$.

    **Step 3: Check the solutions**

    Checking $x=2$, we write the left side of the original equation followed by some arithmetic.

    $\begin{aligned} LS &= 2 \lvert 3x-4 \rvert +2x\\ &\;= 2\lvert 3(2)-4\rvert + 2(2)\\ &\;= 2 \lvert2\rvert+4\\ &\;= 2(2)+4\\ &\;= 8\\ &\;= RS \end{aligned}$

    Therefore, since $LS=RS$, $x=2$ is a root. ✔

    In the same way, we can check $x=0$.

    $\begin{aligned} LS &= 2|3x-4|+2x\\ &= 2| 3(0)-4| + 2(0)\\ &= 2 |-4|\\ &= 2(4)\\ &= 8\\ &= RS \end{aligned}$

    Therefore, since $LS=RS$, $x=0$ is a root. ✔

    Let's consider some examples of absolute value equations that do not have exactly two solutions.

    !!! info ""

        Recall

        An extraneous solution (or extraneous root) is a value that satisfies an intermediate equation used in the process of finding the solution, but it does not satisfy the original equation. It is not a solution or root of the original equation.

### Example 8

!!! info ""

    Solve

    <!-- -->

    a.  $|2x-4|=x-5$
    b.  $|2x-4|=x-2$
    c.  $|2x-4|=-2x+4$

??? success "Solution"

    We follow the steps used in previous examples.

    The first step, "Isolate the absolute value", is already done for each part of this example.

    The second step, "Consider up to two cases", requires the same piecewise function for each part of this example.

    A piecewise definition of $\lvert 2x-4 \rvert$ is,

    $\lvert 2x-4 \rvert =\left\{ \begin{array} {ll} 2x-4 &\text{for } 2x-4\geq 0 \\ -(2x-4) &\text{for } 2x-4\lt 0 \\ \end{array} \right.$

    or equivalently,

    $\lvert 2x-4\rvert =\left\{ \begin{array} {ll} 2x-4 &\text{for } x\geq 2 \\ -(2x-4) &\text{for } x\lt 2 \\ \end{array} \right.$

    We can now solve parts a), b), and c) separately.

#### Solution — Part A

**Case 1: $x \ge 2$**

$\begin{aligned} |2x-4|&=x-5\\ 2x-4 &= x-5\\ x &= -1 \end{aligned}$

But, $x=-1$ does not satisfy the condition **$x \ge 2$**. Therefore, $x=-1$ is extraneous and is not a solution.

**Case 2: $x \lt 2$**

$\begin{aligned} |2x-4|&=x-5\\ -(2x-4) &= x-5\\ -2x+4 &= x-5\\ 9 &= 3x\\ x &= 3 \end{aligned}$

But, $x=3$ does not satisfy the condition **$x \lt 2$**. Therefore, $x=3$ is extraneous and is not a solution.

Thus, the equation $|2x-4|=x-5$ has no solutions.

We can see this graphically by considering the graphs of $y=|2x-4|$ and $y=x-5$.

![The functions y equals the absolute value of open bracket 2x minus 4 close bracket and y equals x minus 5 never intersect.](../../../assets/cemc/introduction-to-functions/c7dbe055-Example8-1.svg)

Since $y=|2x-4|$ and $y=x-5$ have no intersection points, the equation $|2x-4|=x-5$ has no solutions (or roots).

#### Solution — Part B

**Case 1: $x \ge 2$**

$\begin{aligned} |2x-4|&=x-2\\ 2x-4 &= x-2\\ x &= 2 \end{aligned}$

Since $x=2$ satisfies the condition **$x \ge 2$**, $x=2$ is a solution.

**Case 2: $x \lt 2$**

$\begin{aligned} |2x-4|&=x-2\\ -(2x-4) &= x-2\\ -2x+4 &= x-2\\ 6 &= 3x\\ x &= 2 \end{aligned}$

But, $x=2$ does not satisfy the condition **$x \lt 2$** (although it is still a solution because of Case 1).

Checking the solution can be done as a mental math exercise in this case.

Thus, the equation $|2x-4|=x-2$ has exactly one solution, namely $x=2$.

We can see this graphically by considering the graphs of $y=|2x-4|$ and $y=x-2$.

![The two functions intersect at the point (3, 0)](../../../assets/cemc/introduction-to-functions/db4fb8b2-Example8-2.svg)

Since $y=|2x-4|$ and $y=x-2$ have exactly one intersection point, the equation $|2x-4|=x-2$ has exactly one solution (or root).

#### Solution — Part C

**Case 1: $x \ge 2$**

$\begin{aligned} |2x-4|&=-2x+4\\ 2x-4 &= -2x+4\\ 4x &= 8\\ x &= 2 \end{aligned}$

Since $x=2$ satisfies the condition **$x \ge 2$**, $x=2$ is a solution.

**Case 2: $x \lt 2$**

$\begin{aligned} |2x-4|&=-2x+4\\ -(2x-4) &= -2x+4\\ -2x+4 &= -2x+4\\ 0x &= 0\\ \end{aligned}$

Notice that this equation has reduced to a statement that is true for all $x$. That means that every value of $x$ satisfies the equation. Since the case is limited to $x \lt 2$, we have that all $x \lt 2$ satisfy the equation.

If we combine the cases together, we have that all $x \le 2$ satisfy the equation $|2x-4|=-2x+4$.

We can see this graphically by considering the graphs of $y=|2x-4|$ and $y=-2x+4$.

![The two functions overlap when x is greater than or equal to 3.](../../../assets/cemc/introduction-to-functions/1a5763e8-Example8-3.svg)

Since $y=|2x-4|$ and $y=-2x+4$ have infinitely-many intersection points, the equation $|2x-4|=-2x+4$ has infinitely-many solutions (or roots).

### Check Your Understanding 2

#### Question — Version 1

Solve $|3x-1|=2x+2$.

#### Answer — Version 1

$x=-\dfrac{1}{5}$ and $x =3$

#### Feedback — Version 1

The first step, "Isolate the absolute value," is already done for this question.

The second step, "Consider up to two cases," requires the following piecewise function:

A piecewise definition of $\lvert {3x-1} \rvert$ is

$\lvert {3x-1} \rvert =\left\{ \begin{array} {ll} {3x-1} &\text{for } {3x-1} \geq 0 \\ -({3x-1}) &\text{for } {3x-1}\lt 0 \\ \end{array} \right.$

or

$\lvert {3x-1}\rvert =\left\{ \begin{array} {ll} {3x-1} &\text{for } x\geq \dfrac{1}{3} \\ {-3x+1} &\text{for } x\lt \dfrac{1}{3} \\ \end{array} \right.$

**Case 1: $x \ge \dfrac{1}{3}$**

$\begin{aligned} |{3x-1}|&={2x+2}\\ {3x-1} &= {2x+2}\\ x &= {3} \end{aligned}$

Note that $x={3}$ satisfies the condition **$x \ge \dfrac{1}{3}$**.

Therefore, $x={3}$ is a valid solution.

**Case 2: $x \lt \dfrac{1}{3}$**

$\begin{aligned} |{3x-1}|&={2x+2}\\ -({3x-1}) &= {2x+2}\\ {-3x+1} &= {2x+2}\\ x &= -\dfrac{1}{5} \end{aligned}$

Note that $x=-\dfrac{1}{5}$ satisfies the condition **$x \lt \dfrac{1}{3}$**.

Therefore, $x=-\dfrac{1}{5}$ is a valid solution.

Thus, the equation $|{3x-1}|={2x+2}$ has two solutions: $x={3}$ or $x=-\dfrac{1}{5}$.

Checking the solution can be done as a mental math exercise.

#### Question — Version 2

Solve $|5x-2|=4x-3$.

#### Answer — Version 2

$x=1$

#### Feedback — Version 2

The first step, "Isolate the absolute value," is already done for this question.

The second step, "Consider up to two cases," requires the following piecewise function:

A piecewise definition of $\lvert 6x-6\rvert$ is

$\lvert 6x-6 \rvert =\left\{ \begin{array} {ll} 6x-6 &\text{for } 6x-6 \geq 0 \\ -(6x-6) &\text{for } 6x-6\lt 0 \\ \end{array} \right.$

or

$\lvert 6x-6\rvert =\left\{ \begin{array} {ll} 6x-6 &\text{for } x\geq 1 \\ -6x+6 &\text{for } x\lt 1 \\ \end{array} \right.$

**Case 1: $x \ge 1$**

$\begin{aligned} |6x-6|&= 3x-3 \\ 6x-6 &= 3x-3 \\ x &= 1 \end{aligned}$

Note that $x=1$ satisfies the condition **$x \ge 1$**.

Therefore, $x=1$ is a valid solution.

**Case 2: $x \lt 1$**

$\begin{aligned} |6x-6|&= 3x-3\\ -(6x-6) &= 3x-3\\ -6x+6 &= 3x-3\\ x &= 1 \end{aligned}$

But, $x=1$ does not satisfy the condition **$x \lt 1$** (although it is still a solution because of Case 1).

Thus, the equation $|6x-6|=3x-3$ has exactly one solution, namely $x=1$.

Checking the solution can be done as a mental math exercise.

#### Question — Version 3

Solve $|5x-2|=4x-3$.

#### Answer — Version 3

The equation $|5x-2|=4x-3$ has no solutions.

#### Feedback — Version 3

The first step, "Isolate the absolute value," is already done for this question.

The second step, "Consider up to two cases," requires the following piecewise function:

A piecewise definition of $\lvert 5x-2\rvert$ is

$\lvert 5x-2 \rvert =\left\{ \begin{array} {ll} 5x-2 &\text{for } 5x-2 \geq 0 \\ -(5x-2) &\text{for } 5x-2\lt 0 \\ \end{array} \right.$

or

$\lvert 5x-2\rvert =\left\{ \begin{array} {ll} 5x-2 &\text{for } x\geq \dfrac{2}{5} \\ -5x+2 &\text{for } x\lt \dfrac{2}{5} \end{array} \right.$

**Case 1: $x \ge \dfrac{2}{5}$**

$\begin{aligned} |5x-2|&=4x-3\\ 5x-2 &= 4x-3\\ x &= -1 \end{aligned}$

Note that $x=-1$ does not satisfy the condition **$x \ge \dfrac{2}{5}$**.

Therefore, $x=-1$ is extraneous, and is not a solution.

**Case 2: $x \lt \dfrac{2}{5}$**

$\begin{aligned} |5x-2|&=4x-3\\ -(5x-2) &= 4x-3\\ -5x+2 &= 4x-3\\ x &= \dfrac{5}{9} \end{aligned}$

Note that $x=\dfrac{5}{9}$ does not satisfy the condition **$x \lt \dfrac{2}{5}$**.

Therefore, $x=\dfrac{5}{9}$ is extraneous, and is not a solution.

Thus, the equation $|5x-2|=4x-3$ has no solutions.

#### Question — Version 4

Solve $|2x-3|=-2x+3$.

#### Answer — Version 4

$x \le \dfrac{3}{2}$

#### Feedback — Version 4

The first step, "Isolate the absolute value," is already done for this question.

The second step, "Consider up to two cases," requires the following piecewise function:

A piecewise definition of $\lvert 2x-3 \rvert$ is

$\lvert 2x-3 \rvert =\left\{ \begin{array} {ll} 2x-3 &\text{for } 2x-3 \geq 0 \\ -(2x-3) &\text{for } 2x-3\lt 0 \\ \end{array} \right.$

or

$\lvert 2x-3\rvert =\left\{ \begin{array} {ll} 2x-3 &\text{for } x\geq \dfrac{3}{2} \\ -2x+3 &\text{for } x\lt \dfrac{3}{2} \\ \end{array} \right.$

**Case 1: $x \ge \dfrac{3}{2}$**

$\begin{aligned} |2x-3|&=-2x+3\\ 2x-3 &= -2x+3\\ x &= \dfrac{3}{2} \end{aligned}$

Since $x=\dfrac{3}{2}$ satisfies the condition **$x \ge \dfrac{3}{2}$**, $x=\dfrac{3}{2}$ is a solution.

**Case 2: $x \lt \dfrac{3}{2}$**

$\begin{aligned} |2x-3|&=-2x+3\\ -(2x-3) &= -2x+3\\ -2x+3 &= -2x+3\\ 0x &= 0\\ \end{aligned}$

Notice that this equation has reduced to a statement that is true for all $x$. That means that every value of $x$ satisfies the equation. Since the case is limited to $x \lt \dfrac{3}{2}$, we have that all $x \lt \dfrac{3}{2}$ satisfy the equation.

If we combine the cases together, we have that all $x \le \dfrac{3}{2}$ satisfy the equation $|2x-3|=-2x+3$.

## Quadratic Absolute Value Equations

We will now take a look at algebraic solutions to solving equations involving the absolute value of a quadratic function. The steps developed previously still apply here.

### Solving Absolute Value Equations

Steps to solve an equation with one absolute value expression:

<!-- -->

1.  Isolate the absolute value.

2.  Consider up to two cases.

    <!-- -->

    a.  Solve the equation.
    b.  Ensure the solution satisfies the case condition(s).

3.  Check the solutions.

We will apply these steps in the examples in this lesson part.

Let's continue solving absolute value equations.

### Example 9

!!! info ""

    Solve $2\lvert x^2+2x-3 \rvert +3=13$.

??? success "Solution"

    **Step 1: Isolate the absolute value**

    To isolate the absolute value, we subtract $3$ from both sides then divide by $2$.

    $\begin{aligned} 2\left|x^{2}+2 x-3\right|+3 &=13 \\ 2\left|x^{2}+2 x-3\right| &=10 \\ \left|x^{2}+2 x-3\right| &= 5 \end{aligned}$

    **Step 2: Consider up to two cases**

    The cases are based on the piecewise definition of the absolute value function.

    $\lvert x^2+2x-3\rvert =\left\{ \begin{array} {ll} x^2+2x-3 &\text{for } x^2+2x-3\geq 0 \\ -(x^2+2x-3) &\text{for } x^2+2x-3\lt 0 \\ \end{array} \right.$

    So here is a piecewise definition of $|x^2 + 2x - 3|$ and we need to rewrite the two conditions explicitly in terms of $x$.

    So consider $f(x)=x^2+2x-3$.

    It's factored form is $f(x)=(x-1)(x+3)$.

    This tells us that the

    <!-- -->

    -   zeros are $1$ and $-3$,

        ![](../../../assets/cemc/introduction-to-functions/1398f27d-Example9-1.svg)

    -   axis of symmetry is $x=-1$, and

        ![](../../../assets/cemc/introduction-to-functions/c51e2e41-Example9-2.svg)

    -   since $f(-1)=-4$, the vertex is $(-1,-4)$.

        ![](../../../assets/cemc/introduction-to-functions/45762180-Example9-3.svg)

    So we get this graph of $y = f(x) = x^2+2x-3$.

    ![The function is an upward facing parabola that has a vertex of (negative 1, negative 4) and zeros of negative 3 and 1.](../../../assets/cemc/introduction-to-functions/8bd61f66-Example9-4.svg)

    We drew this graph because we are working with this piecewise function and we're trying to rewrite the two conditions.

    <!-- -->

    -   $x^2+2x-3 \ge 0$ when the graph is on or above the $x$-axis.

        ![](../../../assets/cemc/introduction-to-functions/8344dfbf-Example9-5B.svg)

    -   $x^2+2x-3 \lt 0$ when the graph is below the $x$-axis.

        ![](../../../assets/cemc/introduction-to-functions/dc0fde80-Example9-5E.svg)

    We see that

    <!-- -->

    -   $x^2+2x-3 \ge 0$ when $x \le -3$ or $x \ge 1$.

        ![](../../../assets/cemc/introduction-to-functions/f73a1032-Example9-5D.svg)

    -   $x^2+2x-3 \lt 0$ when $-3 \lt x \lt 1$.

        ![](../../../assets/cemc/introduction-to-functions/d65d8297-Example9-5F.svg)

    This will allow us to rewrite our piecewise function conditions.

    $|x^2+2x-3|=\left\{ \begin{array} {ll} x^2+2x-3 &\text{for } x^2+2x-3\geq 0 \\ -(x^2+2x-3) &\text{for } x^2+2x-3\lt 0 \\ \end{array} \right.$

    So the piecewise function we first wrote is equivalent to this piecewise function, where we have updated the conditions to write them explicitly in terms of $x$.

    $|x^2+2x-3|=\left\{ \begin{array} {ll} x^2+2x-3 &\text{for } x \le -3 \text{ or } x \ge 1 \\ -(x^2+2x-3) &\text{for } -3 \lt x \lt 1 \\ \end{array} \right.$

    The two cases we'll consider when we solve the original equation correspond to the two conditions in the piecewise function.

    Before we solve the equation algebraically, let's use a graph to see how many solutions we should expect.

    **Step 1: Isolate the absolute value**

    Recall from Step 1 that we found that solving the given equation, $2\left|x^{2}+2 x-3\right|+3 = 13$, is equivalent to solving $\left|x^{2}+2 x-3\right| = 5$.

    $\begin{aligned} 2\left|x^{2}+2 x-3\right|+3 &=13 \\ 2\left|x^{2}+2 x-3\right| &=10 \\ \left|x^{2}+2 x-3\right| &= 5 \end{aligned}$

    In Step 2, we found the graph for the function inside the absolute value, $y = x^2+2x-3$.

    ![](../../../assets/cemc/introduction-to-functions/d95d1c7f-Example9-NewSlide-1.svg)

    Then we can apply the absolute value, and we will get the graph of the left side of the equation, $y =\left|x^{2}+2 x-3\right|$.

    ![](../../../assets/cemc/introduction-to-functions/2e9c9223-Example9-NewSlide-2.svg)

    Graphing the right side of the equation, $y = 5$, we see that there are two intersection points, so that we expect two solutions to the equation.

    ![](../../../assets/cemc/introduction-to-functions/bb52ddad-Example9-NewSlide-4.svg)

    Let's now continue with Step 2 of our algebraic solution and we will consider two cases based on the piecewise definition of the left side of the equation.

    **Step 2: Consider up to two cases**

    $\lvert x^2+2x-3 \rvert =\left\{ \begin{array} {ll} x^2+2x-3 &\text{for } x \le -3 \text{ or } x \ge 1 \\ -(x^2+2x-3) &\text{for } -3 \lt x \lt 1 \\ \end{array} \right.$

    **Case 1: $x \le -3 \text{ or } x \ge 1$**

    **Step 2a: Solve the equation**

    In Step 1, we found that the original equation is equivalent to $\left|x^{2}+2 x-3\right| =5$.

    In Case 1, the first subfunction of the piecewise definition applies.

    Thus, we can remove the absolute value bars.

    $\begin{aligned} \left|x^{2}+2 x-3\right| &=5 \\ x^{2}+2 x-3 &=5 \end{aligned}$

    From here, we need to solve a quadratic equation.

    So we make it equal to $0$, factor, and then solve.

    $\begin{aligned} x^{2}+2 x-3 &=5 \\ x^{2}+2 x-8 &=0 \\ (x+4)(x-2) &=0 \\ x &=-4 \text { or } 2 \end{aligned}$

    We get that $x = -4$ or $2$.

    We need to ensure that these solutions satisfy the case conditions.

    **Step 2b: Ensure the solution satisfies the case condition(s)**

    <!-- -->

    -   $x=-4$ satisfies the condition $x \le -3$.
    -   $x=2$ satisfies the condition $x \ge 1$.

    "Or" indicates that either condition needs to be satisfied, not both.

    Therefore, we have that $x=-4$ and $x=2$ are both valid solutions.

    **Case 2: $-3 \lt x \lt 1$**

    **Step 2a: Solve the equation**

    To solve, we start again with the result from Step 1.

    $\left|x^{2}+2 x-3\right| =5$

    In Case 2, the second subfunction applies for the absolute value.

    So we replace the absolute value with $-(x^2 + 2x - 3)$.

    $\begin{aligned} \left|x^{2}+2 x-3\right| &=5 \\ -\left(x^{2}+2 x-3\right) &=5 \end{aligned}$

    Then we start to solve this quadratic equation by multiplying both sides by $-1$ and adding $5$.

    $\begin{aligned} -\left(x^{2}+2 x-3\right) &=5 \\ x^{2}+2 x-3 &=-5 \\ x^{2}+2 x+2 &=0 \end{aligned}$

    At this stage, we should try to factor but the expression is not a factorable.

    There is no pair of integers with sum $2$ and product $2$.

    So we will use the quadratic formula:

    $\begin{aligned} x &= \dfrac{-b \pm \sqrt{b^2-4ac}}{2a}\\ x &\;= \dfrac{-2 \pm \sqrt{2^2-4(1)(2)}}{2(1)}\\ x &\;= \dfrac{-2 \pm \sqrt{-4}}{2}\\ \end{aligned}$

    Since we get a square root of a negative number, we can conclude that there are no real solutions.

    **Step 3: Check the solutions**

    We have two to check, both from Case 1.

    The two solutions we have so far are $x = -4$ and $x = 2$.

    We write out the left side of the equation, substitute the values we are checking, and evaluate the expression.

    Check $x=-4$:

    $\begin{aligned} L S &=2\left|x^{2}+2 x-3\right|+3 \\ &=2\left|(-4)^{2}+2(-4)-3\right|+3 \\ &=2|5|+3 \\ &=2(5)+3 \\ &=13 \\ &=R S \end{aligned}$

    Since $LS=RS$, $x=-4$ is a solution.

    Check $x=2$:

    $\begin{aligned} L S &=2\left|x^{2}+2 x-3\right|+3 \\ &=2\left|(2)^{2}+2(2)-3\right|+3 \\ &=2|5|+3 \\ &=2(5)+3 \\ &=13 \\ &=R S \end{aligned}$

    Since $LS=RS$, $x=2$ is a solution.

#### Additional Comment

Let's take a look at a graphical solution to this problem.

We will consider the rearranged equation we found in Step 1, $\lvert x^2+2x-3 \rvert =5$.

Previously, we drew the graph of $y = x^2 + 2x - 3$.

![](../../../assets/cemc/introduction-to-functions/f79963a3-Example9-5.svg)

Now we are interested in graphing the absolute value of this function.

We do that by reflecting the negative values of the graph in the $x$-axis.

![](../../../assets/cemc/introduction-to-functions/55e00479-Example9-6.svg)

So we get this graph of $y = \lvert x^2+2x-3 \rvert$.

![](../../../assets/cemc/introduction-to-functions/0b3b370e-Example9-7.svg)

Since the right side of the equation is $5$, we also graph $y = 5$.

![](../../../assets/cemc/introduction-to-functions/0e156763-Example9-8.svg)

We find that these two graphs intersect at $x = -4$ and $x = 2$, the two solutions we determined algebraically.

![](../../../assets/cemc/introduction-to-functions/55e52885-Example9-9.svg)

### Explore This 2

**Description**

Using the examples given, determine how many roots an equation of the form $|ax^2+bx+c|=p$ can have.

**Note:** The number of roots of $|ax^2+bx+c|=p$ is equal to the number of intersection points of $y = |ax^2+bx+c|$ and $y = p$.

**Example 1**

![The two functions, y equals the absolute value of open brackets open brackets x plus 3 close brackets times open brackets x minus 3 close brackets close brackets, and y equals negative 3 never intersect.](../../../assets/cemc/introduction-to-functions/a46a893f-ET2-Version1-Example2.png)

$|x^2-9| = -3$ has no solutions.

**Example 2**

![The two functions, y equals the absolute value of open brackets open brackets x plus 3 close brackets times open brackets x minus 3 close brackets close brackets, and y equals 0 intersect twice.](../../../assets/cemc/introduction-to-functions/f666e802-ET2-Version1-Example1.png)

$|x^2-9| = 0$ has two solutions.

**Example 3**

![The two functions, y equals the absolute value of open brackets open brackets x plus 3 close brackets times open brackets x minus 3 close brackets close brackets, and y equals 5 intersect four times.](../../../assets/cemc/introduction-to-functions/e6111210-ET2-Version1-Example3.png)

$|x^2-9| = 5$ has four solutions.

**Example 4**

![The two functions, y equals the absolute value of open brackets open brackets x plus 3 close brackets times open brackets x minus 3 close brackets close brackets, and y equals 9 intersect three times.](../../../assets/cemc/introduction-to-functions/59cd1c31-ET2-Version1-Example4.png)

$|x^2-9| = 9$ has three solutions.

**Example 5**

![The two functions, y equals the absolute value of open brackets open brackets x plus 3 close brackets times open brackets x minus 3 close brackets close brackets, and y equals 10 intersect twice.](../../../assets/cemc/introduction-to-functions/bc7e6729-ET2-Version1-Example5.png)

$|x^2-9| = 10$ has two solutions.

**Example 6**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 0 intersect zero times.](../../../assets/cemc/introduction-to-functions/731d446b-ET2-Version1-Example6.png)

$|2x^2+12x+19| = 0$ has no solutions.

**Example 7**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 1 intersect once.](../../../assets/cemc/introduction-to-functions/0a9b6140-ET2-Version1-Example7.png)

$|2x^2+12x+19| = 1$ has one solution.

**Example 8**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 5 intersect twice.](../../../assets/cemc/introduction-to-functions/34b3ecd2-ET2-Version1-Example8.png)

$|2x^2+12x+19| = 5$ has two solutions.

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Roots of an Absolute Value Equation](https://www.geogebra.org/m/tffrtsvv)

### Explore This 2 Summary

Perhaps you noticed that equations of the form $\lvert {ax^2} +bx+c \rvert =p$ can have $0$, $1$, $2$, $3$, or $4$ solutions.

Graphically, we could have the following:

$0$ solutions

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value never intersects the horizontal relation y equals negative 1.](../../../assets/cemc/introduction-to-functions/981506b7-ExploreThis2Summary-1.svg)

$1$ solution

![The relation y equals open absolute value x squared plus 1 close absolute value intersects the horizontal relation y equals 1 at a single point, the vertex.](../../../assets/cemc/introduction-to-functions/29598a2a-ExploreThis2Summary-2.svg)

$2$ solutions — case 1

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the horizontal relation y equals 5 at two points.](../../../assets/cemc/introduction-to-functions/44ce90da-ExploreThis2Summary-3.svg)

$2$ solutions — case 2

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the horizontal relation y equals 0 at two points.](../../../assets/cemc/introduction-to-functions/dbb43ccd-ExploreThis2Summary-3B.svg)

$3$ solutions

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the horizontal relation y equals 4 at three points.](../../../assets/cemc/introduction-to-functions/1e8254d3-ExploreThis2Summary-4.svg)

$4$ solutions

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the horizontal relation y equals 2 at four points.](../../../assets/cemc/introduction-to-functions/49746119-ExploreThis2Summary-5.svg)

### Example 10

!!! info ""

    Determine the roots.

    <!-- -->

    a.  $5 \lvert {-3}x^2-4x+2 \rvert +7=-3$
    b.  $3 \lvert 2x^2-12x+16 \rvert -4=2$

#### Solution — Part A

**Step 1: Isolate the absolute value**

$\begin{aligned} 5 \lvert {-3}x^2-4x+2 \rvert +7 &=-3\\ 5 \lvert {-3}x^2-4x+2 \rvert &=-10\\ \lvert {-3}x^2-4x+2 \rvert &=-2 \end{aligned}$

**Step 2: Consider up to two cases**

Since an absolute value can never equal a negative number, there are no cases to consider as this equation has no solutions.

#### Solution — Part B

**Step 1: Isolate the absolute value**

$\begin{aligned} 3 \lvert 2x^2-12x+16 \rvert -4&=2\\ 3 \lvert 2x^2-12x+16 \rvert &=6\\ \lvert 2x^2-12x+16 \rvert &=2\\ \end{aligned}$

**Step 2: Consider up to two cases**

$\lvert 2x^2-12x+16\rvert =2$ has piecewise definition

$\lvert 2x^2-12x+16 \rvert =\left\{ \begin{array} {ll} 2x^2-12x+16 &\text{for } 2x^2-12x+16\geq 0 \\ -(2x^2-12x+16) &\text{for } 2x^2-12x+16\lt 0 \\ \end{array} \right.$

Consider $f(x)=2x^2-12x+16$. It can be factored as follows:

$\begin{aligned} f(x) &= 2x^2-12x+16\\ &= 2(x^2-6x+8)\\ &= 2(x-2)(x-4) \end{aligned}$

Therefore, $f(x)=2x^2-12x+16=2(x-2)(x-4)$ has

<!-- -->

-   zeros $2$ and $4$,
-   axis of symmetry $x=3$, and
-   vertex $(3,-2)$ (since $f(3)=2(3-2)(3-4)=2(1)(-1)=-2$).

The graph of $y=f(x)$ is:

![The graph of y equals 2 times x squared minus 12x plus 16.](../../../assets/cemc/introduction-to-functions/22d48789-Example10.svg)

We see that

<!-- -->

-   $2x^2-12x+16 \ge 0$ when $x \le 2$ or $x \ge 4$, and
-   $2x^2-12x+16 \lt 0$ when $2 \lt x \lt 4$.

Thus, the piecewise definition of $|2x^2-12x+16|$ can be written as

$\lvert 2x^2-12x+16 \rvert =\left\{ \begin{array} {ll} 2x^2-12x+16 &\text{for } x \le 2 \text{ or } x \ge 4\\ -(2x^2-12x+16) &\text{for } 2 \lt x \lt 4 \\ \end{array} \right.$

**Case 1: $x \le 2 \text{ or } x \ge 4$**

Using the result from Step 1:

$\begin{aligned} \lvert 2x^2-12x+16 \rvert &=2\\ 2x^2-12x+16&=2\\ 2x^2-12x+14&=0\\ 2(x^2-6x+7) &= 0\\ \end{aligned}$

Dividing both sides by $2$, we arrive at

$x^2-6x+7=0$

This equation is not factorable; we proceed with the quadratic formula.

$\begin{aligned} x &= \dfrac{-b \pm \sqrt {b^2-4ac}}{2a}\\ &= \dfrac{6 \pm \sqrt {(-6)^2-4(1)(7)}}{2(1)}\\ &= \dfrac{6 \pm \sqrt {8}}{2}\\ &= \dfrac{6 \pm \sqrt {4}\sqrt{2}}{2}\\ &= \dfrac{6 \pm 2\sqrt {2}}{2}\\ &= 3 \pm \sqrt {2}\\ \end{aligned}$

Using a calculator, the two roots $3 \pm \sqrt {2}\\$ are approximately $1.59$ and $4.41$. These values satisfy the case condition, **$x \le 2 \text{ or } x \ge 4$**. Therefore, $x=3 \pm \sqrt{2}$ are two roots of the equation.

**Case 2: $2 \lt x \lt 4$**

Using the result from Step 1:

$\begin{aligned} \lvert 2x^2-12x+16 \rvert &=2\\ -(2x^2-12x+16)&=2\\ 2x^2-12x+16&=-2\\ 2x^2-12x+18&=0\\ 2(x^2-6x+9) &= 0\\ 2(x-3)^2 &= 0\\ x &= 3 \end{aligned}$

$x=3$ satisfies the case condition, **$2 \lt x \lt 4$**. Therefore, $x=3$ is a root of the equation.

Performing a check (not shown here) of these three roots does confirm our results.

Thus, the roots are $x=3 \pm \sqrt{2}$ and $x=3$.

### Check Your Understanding 3

#### Question — Version 1

Solve $-5\left|6x^2-6x-15\right|+1 = 16$. Round your answers to one decimal place.

#### Answer — Version 1

There are no solutions.

#### Feedback — Version 1

**Step 1: Isolate the absolute value**

$\begin{aligned} -5\left|6x^2-6x-15\right| +1 &= 16 \\ -5 \left\vert 6x^2-6x-15 \right\vert &= 15 \\ \left\vert 6x^2-6x-15 \right\vert &= -3 \end{aligned}$

**Step 2: Consider up to two cases**

Since an absolute value can never equal a negative number, there are no cases to consider as this equation has no solutions.

The graph of $y=\left|6x^2-6x-15\right|$ and $y=-3$ confirms that there are no solutions:

![There are no intersections between the two lines.](../../../assets/cemc/introduction-to-functions/11f46246-CYU3-Version1-Answer.png)

![A red solid line represents](../../../assets/cemc/introduction-to-functions/1acc0962-CYU3-RedLine.png) $y = \left| 6x^2-6x-15 \right|$

![A blue dashed line represents](../../../assets/cemc/introduction-to-functions/e65f78af-CYU3-BlueDashedLine.png)$y = -3$

#### Question — Version 2

Solve $6\left|4x^2+8x\right|+5 = 47$. Round your answers to one decimal place.

#### Answer — Version 2

The solutions are $x=-2.7$ and $x=0.7$.

#### Feedback — Version 2

**Step 1: Isolate the absolute value**

$\begin{aligned} 6\left|4x^2+8x\right|+5 &= 47 \\ 6\left|4x^2+8x\right| &= 42\\ \left|4x^2+8x\right| &= 7 \end{aligned}$

**Step 2: Consider up to two cases**

$\left|4x^2+8x\right| =0$ has the following piecewise definition:

$\lvert 4x^2+8x \rvert =\left\{ \begin{array} {ll} 4x^2+8x &\text{for } 4x^2+8x\geq 0 \\ -(4x^2+8x) &\text{for } 4x^2+8x\lt 0 \\ \end{array} \right.$

Consider $f(x)=4x^2+8x$. It can be factored as follows:

$\begin{aligned} f(x) &= 4x^2+8x\\ &= 4x(x+2) \end{aligned}$

Therefore, $f(x)=4x^2+8x=4x(x+2)$ has

<!-- -->

-   zeros $-2$ and $0$,
-   axis of symmetry $x=-1$, and
-   vertex $(-1,-4)$

The graph of $y= 4x^2+8x$ is:

![The graph of y equals f of x plotted using the above information.](../../../assets/cemc/introduction-to-functions/6be1aa5f-CYU3-Version2-Answer.png)

From the graph, we see that

<!-- -->

-   $4x^2+8x \ge 0$ when $x \le -2$ or $x \ge 0$, and
-   $4x^2+8x \lt 0$ when $-2 \lt x \lt 0$.

Thus, the piecewise definition of $\left\vert 4x^2+8x\right\vert$ can be written as

$\left\vert 4x^2+8x\right\vert=\left\{ \begin{array} {ll} 4x^2+8x &\text{for } x \le -2 \text{ or } x \ge 0\\ -(4x^2+8x) &\text{for } -2 \lt x \lt 0 \\ \end{array} \right.$

**Case 1: $x \le -2 \text{ or } x \ge 0$**

$\begin{aligned} 6\left\vert 4x^2+8x \right\vert +5 &= 47\\ 6 \left\vert 4x^2+8x \right\vert &= 42\\ \left\vert 4x^2+8x \right\vert &=7\\ 4x^2+8x &= 7\\ 4x^2+8x-7 &=0 \end{aligned}$

Solving $4x^2+8x-7=0$ and rounding answers to one decimal place, we find $x =0.7$ or $x = -2.7$. These values satisfy the case condition, **$x \le -2 \text{ or } x \ge 0$**. Therefore, $x=0.7$ and $x=-2.7$ are two roots of the equation.

**Case 2: $-2 \lt x \lt 0$**

$\begin{aligned} 6\left\vert 4x^2+8x \right\vert +5 &= 47 \\ 6\left\vert 4x^2+8x \right\vert &= 42\\ \left\vert 4x^2+8x \right\vert &= 7\\ -(4x^2 +8x) &= 7 \\ 4x^2+8x &= -7 \\ 4x^2+8x+7 &= 0\\ \end{aligned}$

$4x^2+8x+7 =0$ has no solutions. Therefore, there are no addition roots found from Case 2.

The graph of $y=\left|4x^2+8x\right|$ and $y= 7$ confirms that there are two solutions:

![There are 2 intersections between the two lines.](../../../assets/cemc/introduction-to-functions/b690263c-CYU3-Version2-Answer2.png)

![A red solid line represents](../../../assets/cemc/introduction-to-functions/1acc0962-CYU3-RedLine.png) $y = \left|4x^2+8x\right|$

![A blue dashed line represents](../../../assets/cemc/introduction-to-functions/e65f78af-CYU3-BlueDashedLine.png) $y = 7$

We could have also checked our work by substituting the roots into the original equation.

Thus, the roots, rounded to one decimal place, are $x=0.7$ and $x=-2.7$.

#### Question — Version 3

Solve $-2\left|2x^2-4x\right| + 1 = -3$. Round your answers to one decimal place.

#### Answer — Version 3

The solutions are $x=2.4$, $x=-0.4$, and $x=1$.

#### Feedback — Version 3

**Step 1: Isolate the absolute value**

$\begin{aligned} -2\left|2x^2-4x\right| + 1 &= -3 \\ -2\left|2x^2-4x\right| &= -4\\ \left|2x^2-4x\right| &= 2 \end{aligned}$

**Step 2: Consider up to two cases**

$\lvert 2x^2-4x\rvert =0$ has piecewise definition

$\lvert 2x^2-4x \rvert =\left\{ \begin{array} {ll} 2x^2-4x &\text{for } 2x^2-4x \geq 0 \\ -(2x^2-4x) &\text{for } 2x^2-4x \lt 0 \\ \end{array} \right.$

Consider $f(x)=2x^2-4x$. It can be factored as follows:

$\begin{aligned} f(x) &= 2x^2-4x\\ &= 2x(x-2) \end{aligned}$

Therefore, $f(x)=2x^2-4x=2x(x-2)$ has

<!-- -->

-   zeros $0$ and $2$,
-   axis of symmetry $x=1$, and
-   vertex $(1,-2)$

The graph of $y=2x^2-4x$ is:

![The function of y equals f ox x plotted using the above information.](../../../assets/cemc/introduction-to-functions/72d12bce-CYU3-Version3-Answer.png)

From the graph, we see that

<!-- -->

-   $2x^2-4x \ge 0$ when $x \le 0$ or $x \ge 2$, and
-   $2x^2-4x \lt 0$ when $0 \lt x \lt 2$.

Thus, the piecewise definition of $\left\vert 2x^2-4x\right\vert$ can be written as

$\left\vert 2x^2-4x\right\vert=\left\{ \begin{array} {ll} 2x^2-4x &\text{for } x \le 0 \text{ or } x \ge 2\\ -(2x^2-4x) &\text{for } 0 \lt x \lt 2 \\ \end{array} \right.$

**Case 1: $x \le 0 \text{ or } x \ge 2$**

$\begin{aligned} -2\left|2x^2-4x\right| + 1 &= -3\\ -2 \left\vert 2x^2-4x \right\vert &=-4\\ \left\vert 2x^2-4x \right\vert &=2\\ 2x^2-4x &=2\\ 2x^2+4x-2 &=0 \end{aligned}$

Solving $2x^2+4x-2=0$ and rounding answers to one decimal place, we find $x =2.4$ or $x = -0.4$. These values satisfy the case condition, **$x \le 0 \text{ or } x \ge 2$**. Therefore, $x=2.4$ and $x=-0.4$ are two roots of the equation.

**Case 2: $0 \lt x \lt 2$**

$\begin{aligned} -2\left|2x^2-4x\right| + 1 &= -3 \\ -2 \left\vert 2x^2-4x \right\vert &=-4\\ \left\vert 2x^2-4x \right\vert &=2\\ -(2x^2-4x)&=2 \\ 2x^2-4x &=-2 \\ 2x^2-4x+2 &=0\\ 2(x-1)^2&=0\\ x&=1\\ \end{aligned}$

Since $x=1$ satisfies the case condition, **$0 \lt x \lt 2$**, $x=1$ is a root of the equation.

The graph of $y=\left|2x^2-4x\right|$ and $y=2$ confirms that there are three solutions:

![There are 3 intersections between the two lines.](../../../assets/cemc/introduction-to-functions/b9d099e3-CYU3-Version3-Answer2.png)

![A red solid line represents](../../../assets/cemc/introduction-to-functions/1acc0962-CYU3-RedLine.png) $y = \left|2x^2-4x\right|$

![A blue dashed line represents](../../../assets/cemc/introduction-to-functions/e65f78af-CYU3-BlueDashedLine.png) $y = 2$

We could have also checked our work by substituting the roots into the original equation.

Thus, the roots, rounded to one decimal place, are $x=2.4$, $x=-0.4$, and $x=1$.

#### Question — Version 4

Solve $3\left|2x^2-20x\right|+2 = 143$. Round your answers to one decimal place.

#### Answer — Version 4

The solutions are $x =12$, $x = -2$, $x =3.8$, and $x = 6.2$.

#### Feedback — Version 4

**Step 1: Isolate the absolute value**

$\begin{aligned} 3\left|2x^2-20x\right|+2 &= 143 \\ 3 \left\vert 2x^2-20x \right\vert &= 141 \\ \left\vert 2x^2-20x \right\vert &= 47 \end{aligned}$

**Step 2: Consider up to two cases**

$\lvert 2x^2-20x \rvert =0$ has the following piecewise definition:

$\lvert 2x^2-20x \rvert =\left\{ \begin{array} {ll} 2x^2-20x &\text{for } 2x^2-20x \geq 0 \\ -(2x^2-20x) &\text{for } 2x^2-20x \lt 0 \\ \end{array} \right.$

Consider $f(x)=2x^2-20x$. It can be factored as follows:

$\begin{aligned} f(x) &= 2x^2-20x\\ &= 2x(x-10) \end{aligned}$

Therefore, $f(x)=2x^2-20x=2x(x-10)$ has

<!-- -->

-   zeros $0$ and $10$,
-   axis of symmetry $x=5$, and
-   vertex $(5,-50)$.

The graph of $y= 2x^2-20x$ is:

![The graph of y equals f of x found using the above information.](../../../assets/cemc/introduction-to-functions/c8f2bf38-CYU3-Verion4-Answer.png)

From the graph, we see that

<!-- -->

-   $2x^2-20x \ge 0$ when $x \le 0$ or $x \ge 10$, and
-   $2x^2-20x \lt 0$ when $0 \lt x \lt 10$.

Thus, the piecewise definition of $\left\vert 2x^2-20x\right\vert$ can be written as

$\left\vert 2x^2-20x\right\vert=\left\{ \begin{array} {ll} 2x^2-20x &\text{for } x \le 0 \text{ or } x \ge 10\\ -(2x^2-20x) &\text{for } 0 \lt x \lt 10 \\ \end{array} \right.$

**Case 1: $x \le 0 \text{ or } x \ge 10$**

$\begin{aligned} 3 \left\vert 2x^2-20x \right\vert +2&=143\\ 3 \left\vert 2x^2-20x \right\vert &=141\\ \left\vert 2x^2-20x \right\vert &=47\\ 2x^2-20x&=47\\ 2x^2-20x-47&=0 \end{aligned}$

Solving $2x^2-20x-47=0$ and rounding answers to one decimal place, we find $x =12$ or $x = -2$. These values satisfy the case condition, **$x \le 0 \text{ or } x \ge 10$**. Therefore, $x=12$ and $x=-2$ are two roots of the equation.

**Case 2: $0 \lt x \lt 10$**

$\begin{aligned} 3 \left\vert 2x^2-20x \right\vert +2 &=143\\ 3 \left\vert 2x^2-20x \right\vert &=141\\ \left\vert 2x^2-20x \right\vert &=47\\ -(2x^2-20x)&=47 \\ 2x^2-20x &=-47 \\ 2x^2-20x+47 &=0\\ \end{aligned}$

Solving $2x^2-20x+47=0$ and rounding answers to one decimal place, we find $x =3.8$ or $x = 6.2$. These values satisfy the case condition, **$0 \lt x \lt 10$**. Therefore, $x=3.8$ and $x=6.2$ are two roots of the equation.

The graph of $y=\left|2x^2-20x\right|$ and $y=47$ confirms that there are four solutions:

![There are 4 intersections between the two lines.](../../../assets/cemc/introduction-to-functions/29029d83-CYU3-Verion4-Answer2.png)

![A red solid line](../../../assets/cemc/introduction-to-functions/1acc0962-CYU3-RedLine.png) $y = \left|2x^2-20x\right|$

![A blue dashed line represents](../../../assets/cemc/introduction-to-functions/e65f78af-CYU3-BlueDashedLine.png) $y = 47$

We could have also checked our work by substituting the roots into the original equation.

Thus, the roots, rounded to one decimal place, are $x =12$, $x = -2$, $x =3.8$, and $x = 6.2$.

We have seen equations of the form $|ax^2+bx+c|=p$. Next, let's look at equations similar to this but with a linear right side, not a constant right side.

### Explore This 3

**Description**

Using the examples given, determine how many roots an equation of the form $|ax^2+bx+c|=px + q$ can have.

**Note:** The number of roots of $|ax^2+bx+c|=px + q$ is equal to the number of intersection points of $y = |ax^2+bx+c|$ and $y = px +q$.

**Example 1**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 1 intersect once.](../../../assets/cemc/introduction-to-functions/36fa168b-ET3-Example1.png)

$\left|(x+5)^2+3\right| = px+q$ has no solution.

**Example 2**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 5 intersect twice.](../../../assets/cemc/introduction-to-functions/6daa6d4a-ET3-Example2.png)

$\left|(x+5)^2+3\right| = px+q$ has $1$ solution.

**Example 3**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 1 intersect once.](../../../assets/cemc/introduction-to-functions/2137fa21-ET3-Example3.png)

$\left|(x+5)^2+3\right| = px+q$ has $2$ solutions.

**Example 4**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 5 intersect twice.](../../../assets/cemc/introduction-to-functions/e7950d7f-ET3-Example4.png)

$\left|-\dfrac{1}{4}x^2-2x-2\right| = px+q$ has no intersection points.

**Example 5**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 1 intersect once.](../../../assets/cemc/introduction-to-functions/edac51fe-ET3-Example5.png)

$\left|-\dfrac{1}{4}x^2-2x-2\right| = px+q$ has $1$ intersection point.

**Example 6**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 5 intersect twice.](../../../assets/cemc/introduction-to-functions/af920fc5-ET3-Example6.png)

$\left|-\dfrac{1}{4}x^2-2x-2\right| = px+q$ has $2$ intersection points.

**Example 7**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 1 intersect once.](../../../assets/cemc/introduction-to-functions/0cd05d83-ET3-Example7.png)

$\left|-\dfrac{1}{4}x^2-2x-2\right| = px+q$ has $3$ intersection points.

**Example 8**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 5 intersect twice.](../../../assets/cemc/introduction-to-functions/870aa6dc-ET3-Example8.png)

$\left|-\dfrac{1}{4}x^2-2x-2\right| = px+q$ has $4$ intersection points.

**Example 9**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 1 intersect once.](../../../assets/cemc/introduction-to-functions/f48bfad6-ET3-Example9.png)

$\left|-\dfrac{1}{4}x^2-2x-2\right| = px+q$ has $3$ intersection points.

**Example 10**

![The two functions, y equals the absolute value of open brackets 2 times x squared plus 12x plus 19 close brackets, and y equals 5 intersect twice.](../../../assets/cemc/introduction-to-functions/e3e2ca0f-ET3-Example10.png)

$\left|-\dfrac{1}{4}x^2-2x-2\right| = px+q$ has $2$ intersection points.

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Roots of an Absolute Value Equation](https://www.geogebra.org/m/zqhnvknf)

### Explore This 3 Summary

Perhaps you noticed that equations of the form $|ax^2+bx+c|=px+q$ can have $0$, $1$, $2$, $3$, or $4$ solutions.

Graphically, we could have the following:

$0$ solutions

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value never intersects the relation y equals negative x minus 4.](../../../assets/cemc/introduction-to-functions/f2aec3d3-ExploreThis3Summary-1.svg)

$1$ solution — case 1

![The relation y equals open absolute value x squared plus 1 close absolute value intersects the relation y equals x plus 0.75 at one point.](../../../assets/cemc/introduction-to-functions/6d102ccf-ExploreThis3Summary-2.svg)

$1$ solution — case 2

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the relation y equals negative x minus 3 at one point.](../../../assets/cemc/introduction-to-functions/4df9e56a-ExploreThis3Summary-2B.svg)

$2$ solutions — case 1

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the relation y equals negative x minus 2 at two points.](../../../assets/cemc/introduction-to-functions/b976a7a2-ExploreThis3Summary-3.svg)

$2$ solutions — case 2

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the relation y equals one-over-four x plus 6 at two points.](../../../assets/cemc/introduction-to-functions/c667ca0c-ExploreThis3Summary-3B.svg)

$3$ solutions — case 1

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the relation y equals negative 0.5x plus 0.5 at three points.](../../../assets/cemc/introduction-to-functions/275a6155-ExploreThis3Summary-4.svg)

$3$ solutions — case 2

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the relation y equals x plus 5.25 at three points.](../../../assets/cemc/introduction-to-functions/4e059712-ExploreThis3Summary-4B.svg)

$4$ solutions

![The relation y equals open absolute value x squared plus 2x minus 3 close absolute value intersects the relation y equals 0.2x plus 2 at four points.](../../../assets/cemc/introduction-to-functions/afb46461-ExploreThis3Summary-5.svg)

Let's solve an absolute value of a quadratic function that is equal to a linear function.

### Example 11

!!! info ""

    Solve $\lvert x^2+2x-3 \rvert =\dfrac{1}{2}x+4$.

??? success "Solution"

    **Step 1: Isolate the absolute value**

    As always, our first step is to isolate the absolute value.

    In this equation, the absolute value is already isolated so Step 1 is complete.

    **Step 2: Consider up to two cases**

    In Step 2, we need to consider two cases.

    In a previous example, we worked with the absolute value of $x^2 + 2x - 3$ already and we found that it is expressed as this piecewise function.

    $|x^2+2x-3|=\left\{ \begin{array} {ll} x^2+2x-3 &\text{for } x \le -3 \text{ or } x \ge 1 \\ -(x^2+2x-3) &\text{for } {-3} \lt x \lt 1 \\ \end{array} \right.$

    We'll make use of that result in this example.

    **Case 1: $x \le -3 \text{ or } x \ge 1$**

    In this case, the absolute value in the equation can be dropped, and we solve the resulting quadratic equation by multiplying both sides by $2$ and rewriting the equation to equal $0$.

    $\begin{aligned}\left|x^{2}+2 x-3\right| &=\dfrac{1}{2} x+4 \\ x^{2}+2 x-3 &=\dfrac{1}{2} x+4 \\ 2 x^{2}+4 x-6 &=x+8 \\ 2 x^{2}+3 x-14 &=0 \end{aligned}$

    Factoring or using the quadratic formula will work here.

    We'll proceed with the quadratic formula in Case 1, and then we'll factor in Case 2.

    The values are substituted into the formula, and we find two solutions.

    $\begin{aligned} x &= \dfrac{-b \pm \sqrt{b^2-4ac}}{2a}\\ &\;= \dfrac{-3 \pm \sqrt{3^2-4(2)(-14)}}{2(2)}\\ &\;= \dfrac{-3 \pm 11}{4}\\ &\;= \dfrac{-7}{2} \text{ or } 2\\ \end{aligned}$

    We find that $x = -\dfrac{7}{2}$ or $x = 2$.

    Notice that both of these solutions satisfy the conditions of Case 1, $-\dfrac{7}{2} \le -3$ and $2 \ge 1$.

    **Case 2: $-3 \lt x \lt 1$**

    Here is our equation to solve.

    $\left|x^{2}+2 x-3\right| =\dfrac{1}{2} x+4$

    In this case, we insert a negative when removing the absolute value bars, as indicated by the piecewise definition.

    $\begin{aligned} \left|x^{2}+2 x-3\right| &=\dfrac{1}{2} x+4 \\ -\left(x^{2}+2 x-3\right) &=\dfrac{1}{2} x+4 \end{aligned}$

    We solve the resulting quadratic equation by multiplying both sides by $-1$ and then by $2$.

    $\begin{aligned} -\left(x^{2}+2 x-3\right) &=\dfrac{1}{2} x+4 \\ x^{2}+2 x-3 &=-\dfrac{1}{2} x-4 \\ 2 x^{2}+4 x-6 &=-x-8 \end{aligned}$

    Next we rewrite the equation to equal $0$.

    $\begin{aligned} 2 x^{2}+4 x-6 &=-x-8 \\ 2 x^{2}+5 x+2 &=0 \end{aligned}$

    As mentioned previously, factoring or using the quadratic formula will work here, and this time we will factor.

    We'll factor by decomposition, as shown here.

    $\begin{aligned} 2 x^{2}+5 x+2 &=0 \\ 2 x^{2}+4 x+x+2 &=0 \\ 2 x(x+2)+1(x+2) &=0 \\ (x+2)(2 x+1) &=0 \end{aligned}$

    From the factored form, we see that the two solutions are $-2$ or $-\dfrac{1}{2}$.

    Therefore, $x =-2$ or $x = \dfrac{-1}{2}$.

    We note that both of these solutions lie between $-3$ and $1$, the condition for Case 2.

    Thus, the equation has these four solutions.

    <!-- -->

    -   $x=\dfrac{-7}{2}$,
    -   $x= -2$,
    -   $x=\dfrac{-1}{2}$, or
    -   $x=2$

    Finally, we should check these answers.

    But in lieu of that this time, let's take a look at the graphs of $y=\lvert x^2+2x-3 \rvert$ and $y= \dfrac{1}{2}x+4$.

    ![](../../../assets/cemc/introduction-to-functions/28a692a6-Example11-2.svg)

    Notice that there are four intersection points.

    The $x$-values of the intersection points are $-\dfrac{7}{2}$, $-2$, $-\dfrac{1}{2}$, and $2$. The solutions to our equation.

    ![](../../../assets/cemc/introduction-to-functions/f9de1c57-Example11-3.svg)

    Another type of absolute value equation equates the absolute value of a linear function with a quadratic function.

### Example 12

!!! info ""

    Solve $\lvert 4x-9 \rvert =x^2-4x+6$.

??? success "Solution"

    **Step 1: Isolate the absolute value**

    The absolute value is already isolated in this equation.

    **Step 2: Consider up to two cases**

    A piecewise definition of $\lvert 4x-9 \rvert$ is:

    $\lvert 4x-9 \rvert=\left\{ \begin{array} {ll} 4x-9 &\text{for } 4x-9\ge 0 \\ -(4x-9) &\text{for } 4x-9\lt 0 \\ \end{array} \right.$

    or,

    $\lvert 4x-9 \rvert=\left\{ \begin{array} {ll} 4x-9 &\text{for } x\ge \dfrac{9}{4} \\ -(4x-9) &\text{for } x\lt \dfrac{9}{4} \\ \end{array} \right.$

    **Case 1: $x \ge \dfrac{9}{4}$**

    $\begin{aligned} \lvert 4x-9 \rvert &= x^2-4x+6\\ 4x-9 &= x^2-4x+6\\ x^2-8x+15 &= 0\\ (x-3)(x-5) &= 0\\ x &= 3 \text{ or } 5 \end{aligned}$

    Both of these solutions satisfy the condition $x \ge \dfrac{9}{4}$.

    **Case 2: $x \lt \dfrac{9}{4}$**

    $\begin{aligned} \lvert 4x-9 \rvert &= x^2-4x+6\\ -(4x-9) &= x^2-4x+6\\ 4x-9 &= -x^2+4x-6\\ x^2-3 &= 0\\ x^2 &= 3\\ x &= \pm \sqrt{3} \end{aligned}$

    Both of these solutions (they are approximately $\pm 1.73$) satisfy the condition **$x \lt \dfrac{9}{4}$**.

    Checking these solutions, which is not shown here, verifies that the four solutions are $x=-\sqrt{3}, \sqrt{3}, 3$ or $5$.

    This graph shows the four intersection points of $y=\lvert 4x-9 \rvert$ and $y=x^2-4x+6$.

    ![](../../../assets/cemc/introduction-to-functions/0b250634-Example12.svg)

    It turns out that equations of the form $\lvert px+q \rvert=ax^2+bx+c$ can have $0$, $1$, $2$, $3$, or $4$ solutions. Graphically, an example of each of these is:

    <!-- -->

    -   $0$ solutions

        ![The two functions do not intersect.](../../../assets/cemc/introduction-to-functions/ac0f1630-Example12Extension-1.svg)

    -   $1$ solution

        ![The two functions intersect at one point, the vertex of the parabola.](../../../assets/cemc/introduction-to-functions/5bb4585e-Example12Extension-2.svg)

    -   $2$ solutions

        ![The two functions intersect at 2 points.](../../../assets/cemc/introduction-to-functions/4add12eb-Example12Extension-3.svg)

    -   $3$ solutions

        ![The two functions intersect at 3 points, one of which is the vertex of the parabola.](../../../assets/cemc/introduction-to-functions/4e73b2ff-Example12Extension-4.svg)

    -   $4$ solutions

        ![The two functions intersect at 4 points.](../../../assets/cemc/introduction-to-functions/ce54faf0-Example12Extension-5.svg)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we solved equations with a single absolute value graphically and algebraically. In both cases, we started by isolating the absolute value.

    To determine the solution of $\lvert f(x) \rvert =g(x)$ graphically, graph $y=\lvert f(x)\rvert$ and $y=g(x)$ on the same set of axes. The solution(s) are the $x$-coordinate(s) of the point(s) of intersection.

    Algebraic solutions followed these steps:

    <!-- -->

    1.  Isolate the absolute value.

    2.  Consider up to two cases.

        <!-- -->

        a.  Solve the equation.
        b.  Ensure the solution satisfies the case condition(s).

    3.  Check the solutions.

    For equations of the form $|f(x)|=g(x)$, the following cases were considered.

    | $f(x)$ | $g(x)$ | Possible number of solutions of $\lvert f(x) \rvert = g(x)$ |
    | --- | --- | --- |
    | Linear | Constant | $0$, $1$, or $2$ |
    | Linear | Linear | $0$, $1$, $2$, or infinitely-many |
    | Quadratic | Constant | $0$, $1$, $2$, $3$ or $4$ |
    | Quadratic | Linear | $0$, $1$, $2$, $3$ or $4$ |
    | Linear | Quadratic | $0$, $1$, $2$, $3$ or $4$ |

### Take It With You

In this lesson, equations were solved that involved only one absolute value function. Can you extend what you have learned to solve $\lvert (x-2)(x-4)\rvert = \lvert x-3 \rvert$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Linear Absolute Value Equations.

## Explore This 1

### Explore This 1

#### This review item is taken from* Linear Absolute Value Equations.

<div class="applet" style="aspect-ratio: 820 / 525"><iframe src="https://www.geogebra.org/material/iframe/id/e2fzytch/width/820/height/525/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/e2fzytch)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/e2fzytch](https://ggbm.at/e2fzytch)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Linear Absolute Value Equations.

## Explore This 2

### Explore This 2

#### This review item is taken from* Quadratic Absolute Value Equations.

<div class="applet" style="aspect-ratio: 797 / 480"><iframe src="https://www.geogebra.org/material/iframe/id/tffrtsvv/width/797/height/480/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/tffrtsvv)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/tffrtsvv](https://ggbm.at/tffrtsvv)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Quadratic Absolute Value Equations.

## Explore This 3

### Explore This 3

#### This review item is taken from* Quadratic Absolute Value Equations.

<div class="applet" style="aspect-ratio: 811 / 520"><iframe src="https://www.geogebra.org/material/iframe/id/zqhnvknf/width/811/height/520/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/zqhnvknf)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/zqhnvknf](https://ggbm.at/zqhnvknf)</small>

## Exercises

1.  Determine the values of $b$ and $k$ so that the equation $\lvert 4x+b \rvert =k$ has solutions $x=3$ and $x=5$.

2.  Given the equation $\lvert (x+3)^2-1 \rvert = \dfrac{1}{2}x+2$:

    <!-- -->

    a.  Sketch a graph to determine how many solutions the equation has.
    b.  Determine the solutions algebraically.

3.  Solve $\lvert ax+b\rvert= bx+a$, where $a \gt b \gt 0$.

4.  Solve $\lvert 2x+1 \rvert = \left\lvert 2.5-x \right\rvert$.

5.  Solve $\lvert 2x+3 \rvert - \lvert x+5 \rvert = 6$.

6.  Solve $\lvert x^2+7x-18 \rvert=x^2-7x+18$.

7.  Solve $\lvert x^2+7x-18 \rvert = x^2+5x+6$.

8.  For what value(s) of $p$ will the equation $\lvert x^2-4 \rvert =2x+p$ have the following number of solutions?

    <!-- -->

    a.  no solutions
    b.  one solution
    c.  two solutions
    d.  three solutions
    e.  four solutions

9.  Determine the values of $m$ and $b$ so that the equation $\lvert 2x-7 \rvert=mx+b$ has

    <!-- -->

    a.  one solution.
    b.  infinitely-many solutions.

??? success "Answers"

    1.  $b=-16$; $k=4$

    2.  <!-- -->

        a.  ![y = begin absolute value quantity x + 3 squared all minus 1 end absolute value is plotted with the line y = one-half x + 2. There are three intersection points between the two functions.](../../../assets/cemc/introduction-to-functions/c3a4e73b-Q2.svg)

            The equation will have three solutions.

        b.  The solutions are $x=-4$, $x=-\dfrac{5}{2}$, and $x = -\dfrac{3}{2}$.

    3.  The solutions are $x=\pm 1$.

    4.  The solutions are $x=0.5$ and $x=-3.5$.

    5.  The solutions are $x=-\dfrac{14}{3}$ and $x=8$.

    6.  The solutions are $x=\dfrac{18}{7}$ and $x=0$.

    7.  The solutions are $x=-3 \pm \sqrt{15}$ and $x=12$.

    8.  <!-- -->

        a.  The equation has no solutions for $p \lt -4$.
        b.  The equation has exactly one solution when $p=-4$.
        c.  The equation has exactly two solutions for all $-4 \lt p \lt 4$ or $p \gt 5$.
        d.  The equation has exactly three solutions for $p=4$ or $p=5$.
        e.  The equation has four solutions for $4 \lt p \lt 5$.

    9.  <!-- -->

        a.  The equation has exactly one solution for all:

            <!-- -->

            -   $m \lt -2$, or
            -   $m \gt 2$, or
            -   $b=-\dfrac72m$, where $m \ne \pm2$.

        b.  The equation has infinitely many solutions for:

            <!-- -->

            -   $m=2$ and $b=-7$, or
            -   $m=-2$ and $b=7$.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  We begin by graphing $y=\lvert(x+3)^2-1\rvert$ and $y=\dfrac12x + 2$, the left and right sides of the equation.

            Recall that $y=(x+3)^2-1$ is the parabola that has vertex $(-3,-1)$ and is congruent to $y=x^2$. To obtain the graph of $y=\lvert(x+3)^2-1\rvert$, we reflect all points with negative $y$-values in the $x$-axis.

            The graph of $y=\dfrac12x + 2$ is a line with slope $\dfrac12$ and $y$-intercept $2$.

            ![The two functions have three intersection points.](../../../assets/cemc/introduction-to-functions/c3a4e73b-Q2.svg)

            The graphs intersect at three points, which means the equation will have three solutions.

        b.  The absolute value is already isolated, so we will now consider two cases based on the piecewise function:

            $$
            \lvert (x+3)^2-1 \rvert = \left\{ \begin{array} {ll} (x+3)^2-1 &\text{for } (x+3)^2-1 \ge 0\\ -(x+3)^2+1 &\text{for } (x+3)^2-1 \lt 0 \\ \end{array} \right.
            $$

            To simplify the case conditions, we determine the zeros of the quadratic function:

            $$
            \begin{align*} (x+3)^2-1 &= 0 \\ (x+3)^2 &= 1 \\ x+3 &= \pm 1 \\ x &= -3 \pm 1 \\ x &= -2 \text{ or } -4 \end{align*}
            $$

            (We could also have used our graph from (a) to determine these zeros).

            On the domain $\{x \in \mathbb{R} \mid x \le -4 \text { or } x \ge -2\}$), the function $y=(x+3)^2-1$ has non-negative $y$-values (being an upward-opening parabola); on the domain $\{x \in \mathbb{R} \mid -4 \lt x \lt -2\}$, it has negative $y$-values. Thus, we can simplify the piecewise function's case conditions so that:

            $\lvert (x+3)^2-1 \rvert = \left\{ \begin{array} {ll} (x+3)^2-1 &\text{for } x \le -4 \text{ or } x \ge -2\\ -(x+3)^2+1 &\text{for } -4 \lt x \lt -2 \end{array} \right.$

            Now we have two cases under which to solve the original equation.

            **Case 1: $x \le -4 \text{ or } x \ge -2$**

            $$
            \begin{align*} (x+3)^2-1 &= \dfrac{1}{2}x+2 \\ x^2+6x+9-1 &= \dfrac{1}{2}x+2 \\ 2x^2 +12x+18-2&= x+4 \\ 2x^2+11x+12 &= 0 \\ (2x+ 3)(x+ 4) &= 0 \\ x&= -\dfrac{3}{2} \text{ or } -4 \end{align*}
            $$

            Both of these solutions satisfy the case condition, so both are valid.

            **Case 2: $-4 \lt x \lt -2$**

            $$
            \begin{align*} - (x+3)^2+1 &= \dfrac{1}{2}x+2 \\ -x^2-6x-9+1 &= \dfrac{1}{2}x+2 \\ 2x^2+12x+18-2 &= -x-4 \\ 2x^2+13x+20 &= 0 \\ (2x+5)(x+4) &= 0 \\ x&= -\dfrac{5}{2} \text { or } -4 \end{align*}
            $$

            Only the first solution satisfies the case condition; the second is rejected (though it is still valid in the other case).

            Therefore, the solutions are $x=-4$, $x=-\dfrac{5}{2}$, and $x = -\dfrac{3}{2}$.

    3.  There is no solution provided for this question.

    4.  Since the question statement contains decimals (rather than fractions), we will use decimals in the solution.

        Since each linear absolute value expression can be written as a piecewise function with two case conditions, we will end up with four cases all together.

        The piecewise definition of the left side is:

        $$
        \lvert 2x+1 \rvert = \left\{ \begin{array} {ll} 2x+1 &\text{for } 2x+1 \ge 0\\ -(2x+1) &\text{for } 2x+1 \lt 0 \\ \end{array} \right.
        $$

        This simplifies to:

        $$
        \lvert 2x+1 \rvert = \left\{ \begin{array} {ll} 2x+1 &\text{for } x \ge -0.5\\ -2x-1 &\text{for } x \lt -0.5 \\ \end{array} \right.
        $$

        The piecewise definition of the right side is:

        $$
        \lvert 2.5-x \rvert = \left\{ \begin{array} {ll} 2.5-x &\text{for } 2.5-x \ge 0\\ -(2.5-x) &\text{for } 2.5-x \lt 0 \\ \end{array} \right.
        $$

        This simplifies to:

        $$
        \lvert 2.5-x \rvert = \left\{ \begin{array} {ll} 2.5-x &\text{for } x \le 2.5\\ -2.5+x &\text{for } x \gt 2.5 \\ \end{array} \right.
        $$

        We combine each case of the left side with each case of the right side to ensure all possibilities are addressed:

        <!-- -->

        -   **Left Side Case 1 and Right Side Case 1**

            $\implies x \ge -0.5$ and $x \le 2.5$

            $\implies -0.5 \le x \le 2.5$

            Solving in this case yields:

            $$
            \begin{align*} 2x+1&=2.5-x \\ 3x&=1.5 \\ x&=0.5 \qquad \text{valid: satisfies combined case condition} \end{align*}
            $$

        -   **Left Side Case 1 and Right Side Case 2**

            $\implies x \ge -0.5 \text { and } x \gt 2.5$

            $\implies x \gt 2.5$

            Solving in this case yields:

            $$
            \begin{align*} 2x+1&=x-2.5\\ x&=-3.5 \qquad \text{invalid: does not satisfy combined case condition} \end{align*}
            $$

        -   **Left Side Case 2 and Right Side Case 1**

            $\implies x \lt -0.5 \text{ and } x \le 2.5$

            $\implies x \lt -0.5$

            Solving in this case yields:

            $$
            \begin{align*} -2x-1&=2.5-x \\ -3.5&=x \qquad \text{valid: satisfies combined case condition} \end{align*}
            $$

        -   **Left Side Case 2 and Right Side Case 2**

            $\implies x \lt -0.5 \text{ and } x \gt 2.5$

            $\implies$ No such $x$-values exist.

        Therefore, the solutions are $x=0.5$ and $x=-3.5$.

        Note that we can check our solutions:

        <!-- -->

        -   $x=0.5$

            $\begin{aligned} LS &= \lvert 2x+1 \rvert\\ &= \left\lvert 2(0.5)+1 \right\rvert\\ &= \lvert 2 \rvert\\ &= 2 \end{aligned}$

            $\begin{aligned} RS &= \lvert 2.5-x \rvert\\ &= \left\lvert 2.5-(0.5) \right\rvert\\ &= \lvert 2 \rvert\\ &= 2 \end{aligned}$

        -   $x=-3.5$

            $\begin{aligned} LS &= \lvert 2x+1 \rvert\\ &= \left\lvert 2(-3.5)+1 \right\rvert\\ &= \lvert -6 \rvert\\ &= 6 \end{aligned}$

            $\begin{aligned} RS &= \lvert 2.5-x \rvert\\ &= \left\lvert 2.5-(-3.5) \right\rvert\\ &= \lvert 6 \rvert\\ &= 6 \end{aligned}$

        Since $LS=RS$ for both $x=0.5$ and $x=-3.5$, we have confirmed that each of these is a correct solution.

    5.  There is no solution provided for this question.

    6.  The absolute value is already isolated, so we will now consider two cases based on the piecewise function:

        $\lvert x^2+7x-18 \rvert = \left\{ \begin{array} {ll} x^2+7x-18 &\text{for } x^2+7x-18 \ge 0\\ -(x^2+7x-18) &\text{for } x^2+7x-18 \lt 0 \end{array} \right.$

        To simplify the case conditions, we determine the zeros of the quadratic function:

        $\begin{aligned} x^2+7x-18 &= 0 \\ (x+9)(x-2) &= 0 \\ x &= -9 \text{ or } 2 \end{aligned}$

        On the domain $\{x \in \mathbb{R} \mid x \le -9 \text { or } x \ge 2\}$), the function $y=x^2+7x-18$ has non-negative $y$-values (being an upward-opening parabola); on the domain $\{x \in \mathbb{R} \mid -9 \lt x \lt 2\}$, it has negative $y$-values. Thus, we can simplify the piecewise function so that:

        $\lvert x^2+7x-18 \rvert = \left\{ \begin{array} {ll} x^2+7x-18 &\text{for } x \le -9 \text{ or } x \ge 2\\ -x^2-7x+18 &\text{for } -9 \lt x \lt 2 \end{array} \right.$

        Now we have two cases under which to solve the original equation.

        **Case 1: $x \le -9 \text { or } x \ge 2$**

        $$
        \begin{align*} x^2+7x-18&=x^2-7x+18\\ 14x&=36\\ x&=\dfrac{36}{14}\\ x &=\dfrac{18}{7} \end{align*}
        $$

        This value of $x$ satisfies the case condition.

        **Case 2: $2 \lt x \lt 9$**

        $$
        \begin{align*} -x^2-7x+18&=x^2-7x+18\\ 2x^2&=0\\ x&=0 \end{align*}
        $$

        This value of $x$ satisfies the case condition.

        Therefore, the solutions are $x=\dfrac{18}{7}$ and $x=0$.

    7.  There is no solution provided for this question.

    8.  Here is a graph of $y=\lvert x^2-4 \rvert$:

        ![The function has zeros at x = negative 2 and x = 2 and y-intercept (0, 4).](../../../assets/cemc/introduction-to-functions/9bc629ce-Q8-1.svg)

        Its piecewise definition is

        $$
        \lvert x^2-4 \rvert = \left\{ \begin{array} {ll} x^2-4 &\text{for } x \le -2 \text{ or } x \ge 2\\ -x^2+4 &\text{for } -2 \lt x \lt 2 \\ \end{array} \right.
        $$

        To answer this question, we will consider how the family of lines $y=2x+p$ can relate to the graph of $y=|x^2-4|$. Specifically, we will determine the values of $p$ that lead to $0$, $1$, $2$, $3$, or $4$ intersection points.

        For instance, here is a graph that shows that $p=-5$ leads to $0$ intersection points while $p=1$ leads to $2$ intersection points:

        ![The lines y = 2x + 1 and y = 2x minus 5 are included with the original absolute value function.](../../../assets/cemc/introduction-to-functions/54a7bccb-Q8-2.svg)

        <!-- -->

        a.  For no solutions, the line $y=2x+p$ must lie below point $A (2, 0)$ on the graph of $y=\vert x^2-4 \vert$:

            ![](../../../assets/cemc/introduction-to-functions/9b2f80b2-Q8-3.svg)

            This happens for all $p \lt -4$.

            Therefore, the equation has no solutions for $p \lt -4$.

        b.  Exactly one solution is possible only if the line passes through point $A$.

            ![Point A is (2, 0).](../../../assets/cemc/introduction-to-functions/2506d1e2-Q8-4.svg)

            The line is $y=2x-4$, so $p=-4$.

            Therefore, the equation has exactly one solution when $p=-4$.

        c.  Two solutions occur for all $p$-values between $-4$ and $4$, that is for $-4 \lt p \lt 4$.

            ![The functions intersect at 2 points.](../../../assets/cemc/introduction-to-functions/dcb90edc-Q8-5.svg)

            There are also two intersection points for lines above the line, $\ell$, shown here:

            ![Line l is drawn so that at x = negative 1 is just touches the absolute value function. This point is labelled B.](../../../assets/cemc/introduction-to-functions/14723d0f-Q8-6.svg)

            We need to determine the equation of line $\ell$.

            Line $\ell$'s equation is of the form $y=2x+b$. It intersects the parabola $y=-x^2+4$ in exactly one point, $B$, where the $x$-coordinate of $B$ is the solution to:

            $$
            \begin{align*} -x^2+4 &= 2x+b\\ x^2+2x+b-4 &= 0 \end{align*}
            $$

            For a single solution, we require the discriminant to be $0$:

            $$
            \begin{align*} 2^2-4(1)(b-4)&=0\\ 4-4b+16 &= 0\\ b &= 5 \end{align*}
            $$

            Thus, the line $\ell$ has equation $y=2x+5$. Any line above line $\ell$ intersects $y=\lvert x^2-4 \rvert$ in exactly two points.

            Thus, the equation $\lvert x^2-4 \rvert = 2x+p$ has two solutions for all $p \gt 5$.

            Combining the two cases together, the equation has exactly two solutions for all $-4 \lt p \lt 4$ or $p \gt 5$.

        d.  Three solutions exist when the graph of $y=2x+p$ passes through $B$, as seen in part c). This occurs when $p=5$.

            Three solutions also exist when the graph of $y=2x+p$ passes through $C(-2,0)$:

            ![The two functions intersect at 3 points.](../../../assets/cemc/introduction-to-functions/63bc512a-Q8-7.svg)

            This occurs when $p=4$.

            Therefore, the equation has exactly three solutions for $p=4$ or $p=5$.

        e.  The remaining values of $p$ yield four solutions.

            ![The functions intersect at 4 points.](../../../assets/cemc/introduction-to-functions/53bd5040-Q8-8.svg)

            Therefore, the equation has four solutions for $4 \lt p \lt 5$.

    9.  There is no solution provided for this question.
