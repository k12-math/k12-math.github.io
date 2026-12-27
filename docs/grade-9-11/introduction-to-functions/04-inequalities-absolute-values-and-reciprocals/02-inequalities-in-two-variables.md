---
title: "Lesson 2: Inequalities in Two Variables"
source: "https://courseware.cemc.uwaterloo.ca/44/154/assignments/1197"
course: "Introduction to Functions"
---

# Lesson 2: Inequalities in Two Variables

## Let's Start Thinking

### Relations vs Inequalities in Two Variables

While we spend a lot of time in math solving equations, we also spend a lot of time working with relations.

$x+2y=11$ is an example of a linear relation, where

<!-- -->

-   $x$ is the number of loonies ($\$1$ coins),
-   $y$ is the number of toonies ($\$2$ coins), and
-   altogether there is a total of $\$11$.

There are various different combinations of $(x, y)$ pairs that satisfy this relation, which represent different combinations of loonies and toonies that yield a total of $\$11$.

![](../../../assets/cemc/introduction-to-functions/a9908dab-LinearRelation-1.svg)

| $x$ | $y$ |
| --- | --- |
| 1 | 5 |
| 3 | 4 |
| 5 | 3 |
| 7 | 2 |
| 9 | 1 |
| 11 | 0 |

Each of these combinations is associated with a point on the line $x+2y=11$.

It's possible to create a two-variable inequality by replacing the equals sign in a relation with an inequality symbol.

For example, $x+2y \le 11$ is a linear inequality in two variables.

This could represent a very similar scenario where

<!-- -->

-   ​​$x$ is the number of loonies ($\$1$ coins),
-   $y$ is the number of toonies ($\$2$ coins), and
-   altogether there is a total of $\$11$ or less.

In this case, there are even more ordered pairs that satisfy the inequality, and so even more combinations of coins since the total can be $\$11$ or less.

![](../../../assets/cemc/introduction-to-functions/7b08f4a2-LinearRelation-2.svg)

| $x$ | $y$ |
| --- | --- |
| 0 | 5 |
| 0 | 4 |
| 0 | 3 |
| 0 | 2 |
| 0 | 1 |
| 0 | 0 |
| 1 | 5 |
| 1 | 4 |
| 1 | 3 |
| 1 | 2 |
| 1 | 1 |
| 1 | 0 |
| 2 | 4 |
| 2 | 3 |
| 2 | 2 |
| 2 | 1 |
| 2 | 0 |
| 3 | 4 |
| 3 | 3 |
| 3 | 2 |
| 3 | 1 |
| 3 | 0 |
| 4 | 3 |
| 4 | 2 |
| 4 | 1 |
| 4 | 0 |
| 5 | 3 |
| 5 | 2 |
| 5 | 1 |
| 5 | 0 |
| 6 | 2 |
| 6 | 1 |
| 6 | 0 |
| 7 | 2 |
| 7 | 1 |
| 7 | 0 |
| 8 | 1 |
| 8 | 0 |
| 9 | 1 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

In this lesson, we'll discuss how to graph, interpret, and check solutions to linear two-variable inequalities like this and extend these ideas to quadratic two-variable inequalities.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine if an ordered pair is a solution to a two-variable inequality.
    -   Sketch the graph of a linear or quadratic inequality in two variables.
    -   Solve application problems that involve a linear or quadratic inequality in two variables.

### Try This

At a coffee shop, lattes cost $\$4.50$ each and cookies cost $\$1.50$ each. You have enough cash to spend up to $\$17$ on you and your friends. How many different combinations of lattes and cookies could you buy with that amount of money, if you are going to buy at least one of each?

## Introducing Inequalities in Two Variables

In a previous lesson, you may have seen examples of inequalities in one variable, and how to solve them.

!!! info ""

    Recall

    Inequalities involve one of the following symbols:

    <!-- -->

    -   $\gt$
    -   $\ge$
    -   $\lt$
    -   $\le$
    -   $\ne$

    In these lessons, we focus on solving the first four types of inequalities.

The solution to a single-variable inequality is the set of values that satisfy the inequality.

Inequalities can also contain two variables.

Here is a linear inequality in two variables:

$2x+5y \ge 10$

A linear inequality in two variables is similar to a linear relation; however, the "$=$" sign is replaced by an inequality symbol.

Here is a quadratic inequality in two variables:

$y \lt -2x^2+4x+7$.

A quadratic inequality in two variables is similar to a quadratic relation; however, the "$=$" sign is replaced by an inequality symbol.

The solution to an inequality in two variables is the set of all ordered pairs, $(x, y)$, that satisfy the inequality. This is often indicated graphically as a region on the Cartesian plane.

Although it can be difficult to define the entire solution set to an inequality in two variables, checking whether a particular point is part of the solution is fairly straightforward. We can use a left side ($LS$), right side ($RS$) check, as shown in the following example.

### Example 1

!!! info ""

    Determine if each ordered pair is part of the solution to a given inequality.

    <!-- -->

    a.  The ordered pair $(-8, -5)$ and the inequality $y \le \dfrac14x-6$
    b.  The ordered pair $(-1, 3)$ and the inequality $2x+5y \ge 10$
    c.  The ordered pair $(2, 7)$ and the inequality $y \lt -2x^2+4x+7$

#### Solution — Part A

Substitute $x=-8$ and $y=-5$ into the inequality $y \le \dfrac14x-6$:

$\begin{aligned} LS &= y \\ &= -5\end{aligned}$

$\begin{aligned} RS &= \dfrac14x-6 \\ &= \dfrac14(-8) - 6 \\ &= -2 -6 \\ &= -8 \end{aligned}$

$LS \not \le RS$, since $-5 \not \le -8$.

So $(-8, -5)$ is **not** part of the solution to $y \le \dfrac14x-6$.

#### Solution — Part B

Substitute $x=-1$ and $y=3$ into the inequality $2x+5y \ge 10$:

$\begin{aligned} LS &=2x+ 5y \\ &= 2(-1)+5(3) \\ &= -2 + 15 \\ &= 13 \end{aligned}$

$RS=10$

$LS \gt RS$, since $13 \gt 10$.

So $(-1, 3)$ is part of the solution to $2x+5y \ge 10$.

#### Solution — Part C

Substitute $x=2$ and $y=7$ into the inequality $y \lt -2x^2+4x+7$:

$\begin{aligned} LS &=y \\ &= 7 \end{aligned}$

$\begin{aligned} RS &= -2x^2+4x+7 \\ &= -2(2)^2+4(2)+7 \\ &= -8+8+7 \\ &= 7 \end{aligned}$

$LS \not \lt RS$, since $7 \not \lt 7$.

So $(2, 7)$ is **not** part of the solution to $y \lt -2x^2+4x+7$.

### Check Your Understanding 1

#### Question — Version 1

Is the ordered pair $(1, 3)$ part of the solution to the inequality $y \gt -4x+7$?

#### Answer — Version 1

No

#### Feedback — Version 1

Substitute $x=1$ and $y=3$ into the inequality $y \gt -4x+7$.

$\begin{aligned} \text{LS} &= y \\ &= 3 \end{aligned}$

$\begin{aligned} \text{RS} &= -4x+7 \\ &= -4(1)+7 \\ &= -4+7 \\ &= 3 \end{aligned}$

$3 \not\gt 3$, so $\text{LS} \not\gt \text{RS}$.

Therefore, $(1, 3)$ is not part of the solution to $y \gt -4x+7$.

#### Question — Version 2

Is the ordered pair $(-4, -2)$ part of the solution to the inequality $3x-9y \le 18$?

#### Answer — Version 2

Yes

#### Feedback — Version 2

Substitute $x=-4$ and $y=-2$ into the inequality $3x-9y \le 18$.

$\begin{aligned} \text{LS} &= 3x-9y \\ &= 3(-4)-9(-2) \\ &= -12+18 \\ &= 6 \end{aligned}$

$\begin{aligned} \text{RS} &= 18 \end{aligned}$

$6 \le 18$, so $\text{LS} \le \text{RS}$.

Therefore, $(-4, -2)$ is part of the solution to $3x-9y \le 18$.

#### Question — Version 3

Is the ordered pair $(2, -7)$ part of the solution to the inequality $5x-y-20 \lt 0$?

#### Answer — Version 3

Yes

#### Feedback — Version 3

Substitute $x=2$ and $y=-7$ into the inequality $5x-y-20 \lt 0$.

$\begin{aligned} \text{LS} &= 5x-y-20 \\ &= 5(2)-(-7)-20 \\ &= 10+7-20 \\ &= -3 \end{aligned}$

$\begin{aligned} \text{RS} &= 0 \end{aligned}$

$-3 \lt 0$, so $\text{LS} \lt \text{RS}$.

Therefore, $(2, -7)$ is part of the solution to $5x-y-20 \lt 0$.

#### Question — Version 4

Is the ordered pair $(-8, 18)$ part of the solution to the inequality $y \ge x^2+6x+2$?

#### Answer — Version 4

Yes

#### Feedback — Version 4

Substitute $x=-8$ and $y=18$ into the inequality $y \ge x^2+6x+2$.

$\begin{aligned} \text{LS} &= y \\ &= 18 \end{aligned}$

$\begin{aligned} \text{RS} &= x^2+6x+2 \\ &= (-8)^2+6(-8)+2 \\ &= 64-48+2 \\ &= 18 \end{aligned}$

$18 \ge 18$, so $\text{LS} \ge \text{RS}$.

Therefore, $(-8, 18)$ is part of the solution to $y \ge x^2+6x+2$.

#### Question — Version 5

Is the ordered pair $(0, 10)$ part of the solution to the inequality $y \gt -2(x+1)(x-7)$?

#### Answer — Version 5

No

#### Feedback — Version 5

Substitute $x=0$ and $y=10$ into the inequality $y \gt -2(x+1)(x-7)$.

$\begin{aligned} \text{LS} &= y \\ &= 10 \end{aligned}$

$\begin{aligned} \text{RS} &= -2(x+1)(x-7) \\ &= -2(0+1)(0-7) \\ &= -2(1)(-7) \\ &= 14 \end{aligned}$

$10 \not\gt 14$, so $\text{LS} \not\gt \text{RS}$.

Therefore, $(0, 10)$ is not part of the solution to $y \gt -2(x+1)(x-7)$.

#### Question — Version 6

Is the ordered pair $(-12, 0)$ part of the solution to the inequality $y \le -\dfrac{1}{4}(x+6)^2+2$?

#### Answer — Version 6

No

#### Feedback — Version 6

Substitute $x=-12$ and $y=0$ into the inequality $y \le -\dfrac{1}{4}(x+6)^2+2$.

$\begin{aligned} \text{LS} &= y \vphantom{\dfrac{1}{4}}\\ &= 0 \end{aligned}$

$\begin{aligned} \text{RS} &= -\dfrac{1}{4}(x+6)^2+2 \\ &= -\dfrac{1}{4}(-12+6)^2+2 \\ &= -\dfrac{1}{4}(-6)^2+2 \\ &= -\dfrac{1}{4}(36)+2 \\ &= -9+2 \\ &= -7 \end{aligned}$

$0 \not\le -7$, so $\text{LS} \not\le \text{RS}$.

Therefore, $(-12, 0)$ is not part of the solution to $y \le -\dfrac{1}{4}(x+6)^2+2$.

## Graphing Inequalities in Two Variables

In the following exercise, you will begin to examine what the graph of an inequality in two variables looks like.

### Explore This 1

#### Question

Sketch the graph of each inequality.

<!-- -->

a.  The linear inequality, $y \lt \dfrac{1}{3}x - 1$.
b.  The quadratic inequality, $y \ge - \dfrac{1}{5}(x+5)(x-1)$.

??? success "Answer"

    <!-- -->

    a.  ![The linear equality y equals 1 over 3 times x minus 1 is drawn with a dashed line. The area below this line is shaded.](../../../assets/cemc/introduction-to-functions/0b493589-ET1-GraphA.png)

    b.  ![The quadratic equality y equals negative 1 over 5 times open bracket x plus 5 close bracket times open bracket x minus 1 close bracket is shown withe a solid line.](../../../assets/cemc/introduction-to-functions/506191a0-ET1-GraphB.png)

        <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Visualizing Linear and Quadratic Inequalities](https://www.geogebra.org/m/nqurv5yr)

### Explore This 1 Summary

Here are some things you may have noticed while working through the "Explore This 1" exercises:

<!-- -->

-   The graph of an inequality in two variables always includes a shaded region. The shaded region contains all points that satisfy the inequality.
-   For a linear inequality in two variables, the boundary dividing the Cartesian plane into shaded and non-shaded regions is a line.
-   For a quadratic inequality in two variables, the boundary dividing the Cartesian plane into shaded and non-shaded regions is a parabola.

### Graphs of Two-Variable Inequalities

Graphs of two-variable inequalities consist of:

<!-- -->

-   A shaded region and an unshaded region
-   A boundary line or curve

!!! info ""

    The boundary line or curve is included in the solution if the inequality involves $\ge$ or $\le$.

    <!-- -->

    -   In this case, the boundary is drawn as a solid line or curve.

    The boundary line or curve is not included in the solution if the inequality involves $\gt$ or $\lt$.

    <!-- -->

    -   In this case, the boundary is drawn as a dashed line or curve.

For example,

<!-- -->

-   For the inequality $y\le mx+b$, the line $y=mx+b$ is part of the solution. It is drawn as a solid line on the graph of the inequality.

    ![A straight line with a positive slope. The line is solid and the space below the line is highlighted.](../../../assets/cemc/introduction-to-functions/7bce6090-ImportantFact-1.svg)

-   For the inequality $y \gt ax^2+bx+c$, the parabola $y = ax^2+bx+c$ is not part of the solution. It is drawn as a dashed curve on the graph of the inequality.

    ![A parabola which opens up. The line is dashed and the space above the line is highlighted.](../../../assets/cemc/introduction-to-functions/6930078b-ImportantFact-2.svg)

### Example 2

!!! info ""

    Given the graphs of $y \gt -2x+3$ and $y \le x^2-2x-3$, answer the following:

    <!-- -->

    a.  Is $(3, -3)$ part of the solution set of $y \gt -2x+3$?
    b.  Is $(3, -3)$ part of the solution set of $y \le x^2-2x-3$?

#### Solution — Part A

Here is the graph of $y \gt -2x+3$:

![The region above the dashed line, y equals minus 2x plus 3, is shaded.](../../../assets/cemc/introduction-to-functions/0b2aabc5-Example2A.svg)

The point $(3, -3)$ lies directly on the boundary line. However, the boundary is a dashed line, and so it is not part of the solution set.

Therefore $(3, -3)$ is not part of the solution set of $y \gt -2x+3$.

#### Solution — Part B

Here is the graph of $y \le x^2-2x-3$:

![The region below the solid line, y equals x squared minus 2x minus 3, is shaded.](../../../assets/cemc/introduction-to-functions/b160d6d6-Example2B.svg)

The point $(3, -3)$ lies within the shaded region on the graph of $y \le x^2-2x-3$.

Therefore, $(3, -3)$ is part of the solution set of $y \le x^2-2x-3$.

### Check Your Understanding 2

#### Question — Version 1

Looking at the graph, do the points $A(-8, 1)$ and $B(5, -8)$ satisfy the inequality?

![A parabola is shown as a solid line. The area below the parabola is shaded. Point A is located at the point (negative 8, 1) and is on the parabola. Point B is located at the point (5, negative 8) and is in the shaded region.](../../../assets/cemc/introduction-to-functions/86f2c964-CYU2-Version1.png)

#### Answer — Version 1

The point $A(-8, 1)$ satisfies the inequality.

The point $B(5, -8)$ satisfies the inequality.

#### Feedback — Version 1

Any point that lies within the shaded region, or on a solid boundary, satisfies the inequality.

Any point that lies within the unshaded region, or on a dashed boundary, does not satisfy the inequality.

#### Question — Version 2

Looking at the graph, do the points $A(0, 0)$ and $B(6, 4)$ satisfy the inequality?

![A dashed line divides the cartesian plane. The left of the dashed line is shaded, the right side is unshaded. Point A (0, 0) lies on the dashed line. Point B (6, 4) lies in the unshaded region.](../../../assets/cemc/introduction-to-functions/765087de-CYU2-Version2.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Answer — Version 2

The point $A(0, 0)$ does not satisfy the inequality.

The point $B(6, 4)$ does not satisfy the inequality.

#### Feedback — Version 2

Any point that lies within the shaded region, or on a solid boundary, satisfies the inequality.

Any point that lies within the unshaded region, or on a dashed boundary, does not satisfy the inequality.

#### Interactive Version

[Solutions to Inequalities](https://www.geogebra.org/m/rthsk55z)

### Graphing Two-Variable Inequalities

To graph an inequality in two variables:

<!-- -->

1.  Graph the boundary line or curve.

    <!-- -->

    -   Use a solid line or curve if the boundary is part of the solution.
    -   Use a dashed line or curve if the boundary is not part of the solution.

2.  Determine which side of the boundary needs to be shaded. Shade this region.

    Remember that the shaded region includes all coordinate pairs that satisfy the inequality.

Let's try an example of graphing a linear inequality in two variables.

### Example 3

!!! info ""

    Graph $y \lt 3x-4$ by hand.

??? success "Solution"

    **Step 1: Graph the boundary.**

    Remember that the first step is to graph the boundary line, which in this case is the line $y=3x-4$.

    <!-- -->

    -   $y$ is strictly less than $3x - 4$, this line is not included in the solution and so we'll draw it with a dash line.

    From the equation $y=3x-4$, we can identify

    <!-- -->

    -   the slope of the line as $3$, and
    -   the $y$-intercept as $-4$.

    Recall that to draw the graph of this line, we can start with the $y$-intercept of $-4$ and then use the slope of $3$ to plot at least one other point.

    ![The slope of 3 and the y-intercept of negative 4 are used to find the second point (1, negative 1) and a straight dashed line is drawn going through both of these points.](../../../assets/cemc/introduction-to-functions/7df18644-Example3-2.svg)

    Now that the boundary line has been graphed, the Cartesian plane has been divided into two regions.

    Next, we need to determine which of these regions to shade.

    **Step 2: Determine which region to shade.**

    There are a couple of ways to do this.

    The first method is to choose some test points.

    **Method 1: Test point(s).**

    For this example, we're going to choose one point from each region on the plane, the points $(0, 0)$ and $(0, -5)$ are on opposite sides of the boundary line.

    Note that if you are going to check two points, it makes the most sense to pick one from each region.

    You shouldn't select a point on the boundary.

    This won't give you any new information about which region to shade.

    I've also chosen two points that involve the coordinate $0$ since that makes our calculations a little bit faster.

    For each of the two points, we can check whether or not their $x$- and $y$-coordinates make the inequality true.

    We can do this as we did before with a left-side, right-side check.

    $y \lt 3x-4$

    For $(0, 0)$:

    $\begin{aligned} LS &= y \\ &=0 \end{aligned}$

    $\begin{aligned} RS &= 3x - 4 \\ &=3(0)-4 \\ &= -4 \end{aligned}$

    $\begin{aligned} LS &\not \lt RS \\ 0 &\not \lt -4 \end{aligned}$

    So $(0, 0)$ does not satisfy the inequality, and the region containing that point should not be shaded.

    If we've plotted the boundary correctly, that means that the other region should be shaded by process of elimination. But let's check the second point just to make sure.

    $y \lt 3x-4$

    For $(0, -5)$:

    $\begin{aligned} LS &= y \\ &= -5 \end{aligned}$

    $\begin{aligned} RS &= 3x -4 \\ &= 3(0)-4 \\ &= -4 \end{aligned}$

    $\begin{aligned} LS &\lt RS \\ -5 &\lt -4 \end{aligned}$

    So $(0, -5)$ satisfies the inequality. And as we suspected, we should shade the region containing this point.

    ![The region to the right of y equals 3x minus 4 is shaded.](../../../assets/cemc/introduction-to-functions/fd347dec-Example3-5.svg)

    Since we are always going to shade one of the two regions on the plane, it's actually enough to select just one test point as long as it doesn't lie on the boundary.

    If the region containing the test point should be shaded, the other one should not be. If the region containing the test point shouldn't be shaded, the other one should be.

    The other way to identify which region to shade after drawing the boundary is to use the direction of the inequality.

    **Method 2: Use the direction of the inequality.**

    All of the points on the line have $y = 3x - 4$.

    ![](../../../assets/cemc/introduction-to-functions/6933ebd8-Example3-3.svg)

    This region is vertically below the boundary line since that is where lower $y$-values are found.

    ![](../../../assets/cemc/introduction-to-functions/663538c1-Example3-6.svg)

    Once we identify this region, we can shade it.

    ![The region below y equals 3x minus 4 is shaded.](../../../assets/cemc/introduction-to-functions/ffe93b95-Example3-7.svg)

    While the shaded region represents the inequality $y \lt 3x-4$, it may be of interest to note that the unshaded region on the sketch represents the inequality $y \gt 3x-4$.

    Here, we will see another example where the linear inequality is written in a different form. We will also explore two different methods of graphing the boundary line.

### Example 4

!!! info ""

    Sketch $2x+5y \ge 10$ by hand.

??? success "Solution"

    **Step 1: Graph the boundary.**

    The boundary line is $2x+5y=10$. It is included in the solution, and so it will be drawn with a solid line.

    There are two main ways we can sketch the boundary line.

    **Method 1: Using the slope and $y$-intercept.**

    We can identify both of these by rewriting the equation in $y=mx+b$ form.

    $\begin{aligned} 2x+5y&=10 \\ 5y &= -2x+10 \\ y &= -\dfrac25x+2 \end{aligned}$

    The slope is $-\dfrac25$ and the $y$-intercept is $2$. Create the graph by starting at the $y$-intercept of $2$, and then use the slope to find other points on the line. Join the points with a solid line to create the boundary.

    **Method 2: Using $x$- and $y$-intercepts.**

    Find the $x$-intercept by substituting $y=0$:

    $\begin{aligned} 2x+5(0) &= 10 \\ 2x &= 10 \\ x &= 5 \end{aligned}$

    Find the $y$-intercept by substituting $x=0$:

    $\begin{aligned} 2(0)+5y &= 10 \\ 5y &= 10 \\ y &= 2 \end{aligned}$

    The $x$-intercept is $5$ and the $y$-intercept is $2$. Plot these two points and join them with a solid line to create the boundary.

    Here is the graph of $2x+5y = 10$:

    ![](../../../assets/cemc/introduction-to-functions/057a6e50-Example4-1.svg)

    **Step 2: Determine which region to shade.**

    In this lesson, we have discussed two different methods to identify the region that needs shading.

    **Method 1: Test Point (s)**

    For this inequality, we will use a test point: $(0, 0)$.

    Substituting $(0, 0)$ into the inequality:

    $\begin{aligned} LS &= 2x+5y \\ &= 2(0)+5(0) \\ &= 0 \end{aligned}$

    $RS = 10$

    $LS \not \ge RS$, since $0 \not \ge 10$.

    So the region including $(0, 0)$ should **not** be shaded, and it follows that the other region should be shaded.

    Here is the completed sketch of $2x+5y \ge 10$:

    ![The region above the solid line, 2x plus 5y equals 10, is shaded.](../../../assets/cemc/introduction-to-functions/44d64569-Example4-2.svg)

    **Method 2: Using the Direction of the Inequality.**

    It is easiest to use this method when one of the variables in the inequality is isolated.

    Rearrange the equation to isolate $y$:

    $\begin{aligned} 2x+5y &\ge 10 \\ 5y &\ge -2x + 10 \\ y &\ge -\dfrac25x+2 \end{aligned}$

    Points with $y \ge -\dfrac25x+2$ are above the line $y=-\dfrac25x+2$, so we shade this region.

    ![The region above the solid line, 2x plus 5y equals 10, is shaded.](../../../assets/cemc/introduction-to-functions/cfb758c4-Example4-3.svg)

    Now let's look at an example of graphing of a quadratic inequality in two variables.

### Example 5

!!! info ""

    Sketch $y \gt 2(x+4)^2-5$.

??? success "Solution"

    **Step 1: Graph the boundary.**

    As usual, the first step is to graph the boundary, which for this inequality is the parabola $y = 2(x+4)^2-5$.

    $y$ is strictly greater than $2(x+4)^2-5$, so this curve is not included in the solution.

    We need to draw it as a dashed curve.

    $y = 2(x+4)^2-5$ represents a parabola with $a=2$, and vertex $(-4, -5)$.

    We can draw this parabola starting at the vertex.

    ![The point (negative 4, negative 5) is the vertex of the function.](../../../assets/cemc/introduction-to-functions/f4d0fb05-Example5-1.svg)

    Then from the $a$ value, we know that points $1$ unit to the left and right of the vertex are $2$ units above the vertex.

    ![The points (negative 5, negative 3) and (negative 3, negative 3) are also on the boundary line.](../../../assets/cemc/introduction-to-functions/6737fd18-Example5-2.svg)

    Points that are $2$ units to the left and right of the vertex are $8$ units above the vertex.

    ![The points (negative 6, 3) and (negative 2, 3) are also on the boundary line.](../../../assets/cemc/introduction-to-functions/a62d9d14-Example5-3.svg)

    We can draw the parabola through these points.

    ![The parabola y equals 2 times open bracket x plus 4 close bracket squared minus 5 in drawn through these points.](../../../assets/cemc/introduction-to-functions/b49c755f-Example5-4.svg)

    This parabola divides the plane into two regions.

    We need to determine which of these regions to shade.

    **Step 2: Determine which region to shade.**

    As we did with a linear inequality in two variables, we can identify this region by selecting a test point.

    **Method 1: Test point.**

    Remember that a test point shouldn't lie on the boundary, since then we still won't know which region to shade.

    Let's use the point $(0, 0)$.

    ![The point (0, 0) is plotted on the graph and it does not lie on the boundary line.](../../../assets/cemc/introduction-to-functions/3b7f0ea9-Example5-6.svg)

    For $(0, 0)$,

    $\begin{aligned} LS&=y \\ &= 0 \end{aligned}$

    $\begin{aligned} RS &= 2(x+4)^2-5 \\ &= 2(0+4)^2-5 \\ &\;= 2(4)^2-5 \\ &\;= 27 \end{aligned}$

    $\begin{aligned} 0 &\not \gt 27 \\ LS &\not \gt RS \end{aligned}$

    The left side is not greater than the right side, so the point $(0, 0)$ does not satisfy the inequality.

    So the region containing $(0, 0)$ is not shaded.

    By the process of elimination, this means that we need to shade the other region.

    ![The region above y equals 2 times (x plus 4) squared minus 5 is highlighted.](../../../assets/cemc/introduction-to-functions/6be74a68-Example5-7.svg)

    The other way to identify which region to shade is to use the direction of the inequality.

    **Method 2: Use the direction of the inequality.**

    All of the points on the boundary parabola have $y = 2(x+4)^2-5$.

    ![The boundary parabola is dashed because the question asks for a strict inequality.](../../../assets/cemc/introduction-to-functions/91453464-Example5-5.svg)

    We need to shade the region that contains points with $y \gt 2(x+4)^2-5$.

    This region is vertically above the boundary curve since that's where greater $y$-values are found.

    ![](../../../assets/cemc/introduction-to-functions/cb0759a1-Example5-8.svg)

    Once we identify this region, we can shade it.

    ![The region above y equals 2 times (x plus 4) squared minus 5 is highlighted.](../../../assets/cemc/introduction-to-functions/50cdc658-Example5-9.svg)

    As with our other graphs of inequalities, the unshaded region on the sketch also corresponds to an inequality. In this case, the unshaded region on the graph represents $y \lt 2(x+4)^2-5$.

### Example 6

!!! info ""

    Sketch $y \ge - \dfrac12x^2+2x$.

??? success "Solution"

    **Step 1: Graph the boundary.**

    The boundary curve is $y=-\dfrac12x^2+2x$.

    It is part of the solution, so it will be drawn with a solid parabola.

    $y=-\dfrac12x^2+2x$ is a quadratic relation in standard form.

    Here, we will graph the relation by factoring, and identifying the zeros and vertex.

    It is also possible to write the equation in vertex form by completing the square.

    Factor:

    $\begin{aligned} y&=-\dfrac12x^2+2x \\ y &= -\dfrac12x(x-4) \\ \end{aligned}$

    The zeros of the relation are $0$ and $4$.

    The $x$-coordinate of the vertex is $x=2$ (halfway between the zeros).

    Substitute $x=2$ to calculate the $y$-coordinate of the vertex:

    **$\begin{aligned} y &= -\dfrac12(2)(2-4) \\ y &= -\dfrac12(2)(-2) \\ y &= 2 \end{aligned}$**

    The vertex is $(2, 2)$.

    Here is the graph of $y=-\dfrac12x^2+2x$:

    ![](../../../assets/cemc/introduction-to-functions/5d1f2b85-Example6-1.svg)

    **Step 2: Determine which region to shade.**

    Use a test point. Normally the easiest test point to choose is $(0, 0)$, but this time that point lies on the boundary curve. So pick something else, like $(0, 1)$.

    Substituting $(0, 1)$ into the inequality:

    $\begin{aligned} LS &= y \\ &= 1 \end{aligned}$

    $\begin{aligned} RS &= -\dfrac12x^2+2x \\ &= -\dfrac12(0)^2+2(0) \\ &=0 \end{aligned}$

    $LS \ge RS$, since $1 \gt 0$.

    So the region including $(0, 1)$ should be shaded.

    Here is the completed sketch of $y \ge - \dfrac12x^2+2x$:

    ![The space above y equals negative one half x squared plus 2x is shaded in.](../../../assets/cemc/introduction-to-functions/e5ef270d-Example6-2.svg)

### Check Your Understanding 3

#### Question — Version 1

Which of the following four graphs is of $y \gt -4x + 7$?

**Graph A**

![The function y equals negative 4x plus 7 is drawn with a dashed line. The area to the right of the line is shaded. The point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/4bb6ea26-CYU3-Version1-GraphA.png)

**Graph B**

![The function y equals negative 4x plus 7 is drawn with a solid line. The area to the right of the line is shaded. The point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/02655f9f-CYU3-Version1-GraphB.png)

**Graph C**

![The function y equals negative 4x plus 7 is drawn with a dashed line. The area to the left of the line is shaded. The point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/e2f6469e-CYU3-Version1-GraphC.png)

**Graph D**

![The function y equals negative 4x plus 7 is drawn with a solid line. The area to the left of the line is shaded. The point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/94d63338-CYU3-Version1-GraphD.png)

#### Answer — Version 1

Graph A

#### Feedback — Version 1

The $\gt$ symbol indicates that the boundary for this inequality is a dashed line.

The point $(0, 0)$ does not satisfy the inequality, so the region including this point is not shaded.

$y \gt -4x + 7$

![The function y equals negative 4x plus 7 is drawn with a dashed line. The area to the right of the line is shaded.](../../../assets/cemc/introduction-to-functions/4bb6ea26-CYU3-Version1-GraphA.png)

#### Question — Version 2

Which of the following four graphs is of $3x - 9y \le 18$?

**Graph A**

![The function 3x minus 9y equals 18 is drawn with a dashed line. The point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/81b05fa2-CYU3-Version2-GraphA.png)

**Graph B**

![The function 3x minus 9y equals 18 is drawn with a solid line. The point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/0e49b54e-CYU3-Version2-GraphB.png)

**Graph C**

![The function 3x minus 9y equals 18 is drawn with a solid line. The point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/d604ff7e-CYU3-Version2-GraphC.png)

**Graph D**

![The function 3x minus 9y equals 18 is drawn with a dashed line. The point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/d91c0b57-CYU3-Version2-GraphD.png)

#### Answer — Version 2

Graph B

#### Feedback — Version 2

The $\le$ symbol indicates that the boundary for this inequality is a solid line.

The point $(0, 0)$ satisfies the inequality, so the region including this point is shaded.

$3x - 9y \le 18$

![The function 3x minus 9y equals 18 is drawn with a solid line. The point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/0e49b54e-CYU3-Version2-GraphB.png)

#### Question — Version 3

Which of the following four graphs is of $y \ge x^2 +6x + 2$?

**Graph A**

![The function y equals x squared plus 6x plus 2 is drawn with a dashed line. The area below the line is shaded. The point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/75688e71-CYU3-Version3-GraphA.png)

**Graph B**

![The function y equals x squared plus 6x plus 2 is drawn with a solid line. The area below the line is shaded. The point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/f3b56c51-CYU3-Version3-GraphB.png)

**Graph C**

![The function y equals x squared plus 6x plus 2 is drawn with a solid line. The area above the line is shaded. The point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/ca1c3d22-CYU3-Version3-GraphC.png)

**Graph D**

![The function y equals x squared plus 6x plus 2 is drawn with a dashed line. The area above the line is shaded. The point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/6262eb7f-CYU3-Version3-GraphD.png)

#### Answer — Version 3

Graph C

#### Feedback — Version 3

The $\ge$ symbol indicates that the boundary for this inequality is a solid parabola.

The point $(0, 0)$ does not satisfy the inequality, so the region including this point is not shaded.

$y \ge x^2 +6x + 2$

![The function y equals x squared plus 6x plus 2 is drawn with a solid line. The area above the line is shaded. The point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/ca1c3d22-CYU3-Version3-GraphC.png)

#### Question — Version 4

Which of the following four graphs is of $y \lt -2(x+1)(x-3)$?

**Graph A**

![The function y equals negative 2 times open bracket x plus 1 close bracket times open bracket x minus 3 close bracket is drawn with a solid line. The area above the function is shaded and the point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/9d80bad0-CYU3-Version4-GraphA.png)

**Graph B**

![The function y equals negative 2 times open bracket x plus 1 close bracket times open bracket x minus 3 close bracket is drawn with a dashed line. The area above the function is shaded and the point (0, 0) is not in the shaded region.](../../../assets/cemc/introduction-to-functions/645a9f87-CYU3-Version4-GraphB.png)

**Graph C**

![The function y equals negative 2 times open bracket x plus 1 close bracket times open bracket x minus 3 close bracket is drawn with a solid line. The area below the function is shaded and the point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/887d2232-CYU3-Version4-GraphC.png)

**Graph D**

![The function y equals negative 2 times open bracket x plus 1 close bracket times open bracket x minus 3 close bracket is drawn with a dashed line. The area below the function is shaded and the point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/b8221f68-CYU3-Version4-GraphD.png)

#### Answer — Version 4

Graph D

#### Feedback — Version 4

The $\lt$ symbol indicates that the boundary for this inequality is a dashed parabola.

The point $(0, 0)$ satisfies the inequality, so the region including this point is shaded.

$y \lt -2(x+1)(x-3)$

![The function y equals negative 2 times open bracket x plus 1 close bracket times open bracket x minus 3 close bracket is drawn with a dashed line. The area below the function is shaded and the point (0, 0) is in the shaded region.](../../../assets/cemc/introduction-to-functions/b8221f68-CYU3-Version4-GraphD.png)

## Applying Inequalities in Two Variables

Now, we will look at some examples that apply two-variable inequalities in different contexts.

### Example 7

!!! info ""

    Let $x$ represent one of the side lengths (in cm) of a rectangle, and let $A$ represent the rectangle's area in cm<sup>2</sup>. If the perimeter of the rectangle is $60$ cm, the rectangle's other dimension will be $30-x$ cm and its area will be $A=x(30-x)$. It turns out that the set of points ​​​that satisfy the inequality $A \le x(30-x)$ represent the set of pairs $(x, A)$ which yield a perimeter less than or equal to $60$ cm. (You may wish to take a moment to convince yourself that this is true.)

    <!-- -->

    a.  Graph the inequality $A \le x(30-x)$.
    b.  List three possible combinations of side length and area that lead to a perimeter of no more than $60$ cm. What are the dimensions and perimeters of each of these rectangles?
    c.  The point $(22, 220)$ does not lie within the shaded region on the graph of the inequality. Why does this make sense?

#### Solution — Part A

Sketching by hand or using graphing technology produces the following graph:

![The graph of the quadratic function A is less than or equal to x times open bracket 30 minus x close bracket.](../../../assets/cemc/introduction-to-functions/f994c3b0-Example7-1.svg)

Notice that the boundary is drawn as a solid parabola, since the boundary $A = x(30-x)$ is included in the solution.

**Restrictions on $x$ and $A$:**

Since the side lengths and area of a rectangle cannot be negative, we need $x \gt 0$ and $A \gt 0$. With these restrictions, the graph of the inequality looks like this:

![The graph of the quadratic function A is less than or equal to x times open bracket 30 minus x close bracket where A is greater than zero.](../../../assets/cemc/introduction-to-functions/21e2280a-Example7-2.svg)

There is a dashed line along the $x$-axis (where $A=0$), since points with $A=0$ are not part of the solution.

#### Solution — Part B

We can answer this question by identifying any three points that lie within the solution region.

Here are three such points: $(4, 20)$, $(15, 60)$, and ($14, 220)$.

**![All three points appear within the shaded region under the quadratic function A equals x times open bracket 30 minus x close bracket.](../../../assets/cemc/introduction-to-functions/6c604929-Example7-3.svg)**

Point 1: $(4, 20)$

This point represents a rectangle with one side length of $4$ cm and an area of $20$ cm<sup>2</sup>.

If one side length is $4$, the other side length is $\dfrac{20}4=5$.

So the dimensions of this rectangle are $4$ cm by $5$ cm.

The perimeter of this rectangle is $2(4)+2(5)$, or $18$ cm.

Point 2: $(15, 60)$

This point represents a rectangle with one side length of $15$ cm and an area of $60$ cm<sup>2</sup>.

If one side length is $15$, the other side length is $\dfrac{60}{15}=4$.

The dimensions of this rectangle are $4$ cm by $15$ cm.

The perimeter is $2(4)+2(15)$ or $38$ cm.

Point 3: $(14, 220)$

This point represents a rectangle with one side length of $14$ cm and an area of $220$ cm<sup>2</sup>.

If one side length is $14$, the other side length is $\dfrac{220}{14}= \dfrac{110}7$, or $15 \frac57$.

The dimensions of this rectangle are $14$ cm by $15 \frac57$ cm.

The perimeter is $2(14)+2\left(15 \frac57 \right)$, or $59 \frac37$ cm.

Notice that all of the perimeters we calculated are less than $60$ cm, as required.

#### Solution — Part C

![The point (22, 220) appears outside the shaded region.](../../../assets/cemc/introduction-to-functions/5144bde7-Example7-4.svg)

The point $(22, 220)$ does not lie within the shaded region, as stated earlier.

This point represents a rectangle with one side length of $22$ cm and an area of $220$ cm<sup>2</sup>.

If one side length is $22$, the other side length is $\dfrac{220}{22}=10$.

Then, the perimeter is $2(22)+2(10)$, or $64$ cm.

This perimeter is greater than $60$ cm, which is why this rectangle (and point) are not included in the solution set.

Here's another problem that requires the use of a two-variable inequality.

### Example 8

!!! info ""

    Sasha's overall math mark is calculated as follows: ​$70\%$ for his term work, and $30\%$ for his final exam. Sasha is hoping to achieve an overall math mark above $80\%$.

    <!-- -->

    a.  Write an inequality representing this situation. Let $x$ represent his term mark (as a $\%$) and let $y$ represent his exam mark (as a $\%$).
    b.  Sketch a graph of the inequality with any required restrictions.
    c.  Use the graph to list three different combinations of term mark and exam mark that would lead to an overall mark above $80\%$.
    d.  If Sasha's term mark is $88\%$, what range of results can he achieve on the final exam to achieve his goal of an overall mark above $80\%$? Round your answer to the nearest tenth of a percent.

#### Solution — Part A

Sasha's final mark will be calculated by

<!-- -->

-   multiplying his term mark by $70\%$ or $0.7$,
-   multiplying his exam mark by $30\%$ or $0.3$, and
-   adding these results together.

So his final mark is represented by $0.7x+0.3y$.

For his final mark to be greater than $80$,

$0.7x+0.3y\gt80$

#### Solution — Part B

Recall part b): Sketch a graph of the inequality with any required restrictions.

We can start by using graphing technology to produce the graph of $0.7x+0.3y\gt80$.

![The region to the right of 0.7x plus 0.3y equals 80 is shaded.](../../../assets/cemc/introduction-to-functions/022b32a3-Example8.svg)

Notice that a dashed line is used for the boundary since the inequality symbol is strictly greater than.

The boundary is not included in the solution.

Something else important to note is that typically marks can only be between $0\%$ and $100\%$.

This includes both term marks and exam marks.

So $0 \le x \le 100$ and $0 \le y \le 100$.

Here is the graph of $0.7x+0.3y\gt80$ with these additional restrictions applied.

![The region created by these three restrictions is in the form of a right-angled triangle.](../../../assets/cemc/introduction-to-functions/a82274e5-Example8-zoomed.svg)

The shaded area is quite a bit smaller.

But now it only contains ordered pairs that would realistically come up in this context.

#### Solution — Part C

Recall part c): Use the graph to list three different combinations of term mark and exam mark that would lead to an overall mark above $80\%$.

Graph of $0.7x+0.3y\gt80$ with restrictions:

![The region created by these three restrictions is in the form of a right-angled triangle.](../../../assets/cemc/introduction-to-functions/b29a430f-Example8-zoomed2-1.svg)

Let's refer to the graph that we've just created and select three points that lie within the solution region.

Remember that the boundary line $0.7x+0.3y = 80$ is not part of the solution, so we should not pick any points on that line, not even the two points where the dashed boundary line intersects with one of the solid boundary lines.

These points are not part of the solution either, since they lie on $0.7x+0.3y = 80$.

One point in the solution region is $(95, 95)$.

![The point (95, 95) occurs within the shaded region created by the restrictions.](../../../assets/cemc/introduction-to-functions/5a342b3d-Example8-zoomed2-2.svg)

<!-- -->

-   $x$ and $y$ are both $95$, which means that the term mark and exam mark are both $95\%$
-   This combination of results would lead to an overall result of $95$, which is definitely above $80$.

Another point in the solution region is $(98, 40)$.

![The point (98, 40) occurs within the shaded region created by the restrictions.](../../../assets/cemc/introduction-to-functions/e699daff-Example8-zoomed2-3.svg)

<!-- -->

-   Here, $x = 98$, which corresponds to a term mark of $98\%$. $y = 40$, which corresponds to an exam mark of $40\%$.

-   This is another combination that would yield an overall math mark above $80\%$. We can check this by calculating the resulting overall mark.

    $0.7(98)+0.3(40)=80.6$

    This is, in fact, a mark that is above $80\%$, although just barely.

Finally, the point $(78, 93)$ also lies in the shaded region of the graph.

![The point (78, 93) occurs within the shaded region created by the restrictions.](../../../assets/cemc/introduction-to-functions/740aa02a-Example8-zoomed2-4.svg)

<!-- -->

-   The $x$-value of $78$ describes a term mark of $78\%$, and the $y$-value of $93$ describes an exam mark of $93\%$.

-   Again, we could check this by calculating the overall mark to make sure that it's above $80\%$.

    $0.7(78)+0.3(93)=82.5$

    It turns out that the overall mark is $82.5\%$ in this case.

These are just three of the many $(x, y)$ combinations that would satisfy the inequality, even with the other restrictions we've placed on $x$ and $y$.

#### Solution — Part D

Recall part d): If Sasha's term mark is $88\%$, what range of results can he achieve on the final exam to achieve his goal of an overall mark above $80\%$? Round your answer to the nearest tenth of a percent.

We can solve this by substituting $x=88$ into the inequality $0.7x+0.3y \gt 80$.

This gives us a linear inequality in one variable which we can simplify and solve by applying inverse operations.

$\begin{aligned} 0.7(88)+0.3 y &\gt 80 \\ 61.6+0.3 y &\gt 80 \\ 0.3 y &\gt 18.4 \\ y &\gt 61.333 \dots \end{aligned}$

After completing these steps we find that the solution is $y \gt 61.333 \dots$.

Normally this number would be rounded to $61.3$ but we need $y \gt 61.3 \dots$, so we round up.

Sasha needs to achieve at least $61.4\%$ on the final exam to achieve his goal of an overall mark above $80\%$.

### Try This Revisited

!!! info ""

    At a coffee shop, lattes cost $\$4.50$ each and cookies cost $\$1.50$ each. You have enough cash to spend up to $\$17$ on you and your friends. How many different combinations of lattes and cookies could you buy with that amount of money, if you are going to buy at least one of each?

??? success "Solution"

    Let $l$ represent the number of lattes purchased and let $c$ represent the number of cookies purchased.

    The total cost of these items (in dollars) would be $4.5l+1.5c$.

    In order to make sure that you don't spend more than $\$17$, the number of lattes and cookies need to satisfy the inequality $4.5l+1.5c \le 17$.

    Here is the graph of $4.5l+1.5c \le 17$:

    ![The region below the solid line 4.5l + 1.5c equals 17 is shaded.](../../../assets/cemc/introduction-to-functions/da38467b-TRR.svg)

    However, it is not possible to buy a negative number of lattes or cookies. And in fact, the question states that we must buy at least one of each. So, we must also have $l \ge 1$ and $c \ge 1$.

    Here is the graph of $4.5l+1.5c \le 17$ with these restrictions:

    ![The region created by these three restrictions is a right-angle triangle.](../../../assets/cemc/introduction-to-functions/cde462cf-TRR-Restricted-1.svg)

    Your purchase has to correspond to an $(l, c)$ pair somewhere in this solution region. $l$ and $c$ also both need to be whole numbers (since it is not typically possible to buy half a latte, or one third of a cookie).

    So to count the number of combinations of lattes and cookies that can be purchased, we need to count the number of lattice points (points that lie on the intersection of the grid lines) in the solution region.

    ![](../../../assets/cemc/introduction-to-functions/dba5ad6e-TRR-Restricted-2.svg)

    We can count $15$ lattice points within the solution region.

    <!-- -->

    -   $(1, 1)$
    -   $(1,6)$
    -   $(2,3)$
    -   $(1,2)$
    -   $(1,7)$
    -   $(2,4)$
    -   $(1,3)$
    -   $(1,8)$
    -   $(2,5)$
    -   $(1,4)$
    -   $(2,1)$
    -   $(3,1)$
    -   $(1,5)$
    -   $(2,2)$
    -   $(3,2)$

    These points include $(3, 2)$, which means that it would be possible to buy three lattes and two cookies, and the point $(1, 7)$, which means it would also be possible to buy one latte and seven cookies.

    Overall, there are 15 different combinations of lattes and cookies that can be purchased with up to $\$17$.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   The solution to an inequality in two variables is the set of all ordered pairs, $(x, y)$, that satisfy the inequality.

        <!-- -->

        -   To check that a particular ordered pair is part of the solution, perform a $LS, RS$ check.

    -   Graphs of two-variable inequalities consist of a shaded region and a boundary line or curve. Points that lie within the shaded region are part of the solution set, while points that lie in the unshaded region are not.

        <!-- -->

        -   The boundary line or curve is included in the solution if the inequality involves $\ge$ or $\le$. This type of boundary is drawn as a solid line or curve.
        -   The boundary line or curve is not included in the solution if the inequality involves $\gt$ or $\lt$. This type of boundary is drawn as a dashed line or curve.
        -   To determine which region to shade, use a test point or consider the direction of the inequality.

    -   Graphs of two-variable inequalities can be used to represent different contexts; however, other restrictions on $x$ and $y$ may need to be considered.

### Take It With You

Consider a coffee shop where lattes cost $\$4.50$ each and cookies cost $\$1.50$ each. This time, you can spend up to $\$20$, and you are going to buy at least five items. Note that you are allowed to choose $0$ lattes (as long as you buy at least five cookies) or $0$ cookies (as long as you buy at least five lattes). How many different combinations of lattes and cookies can you purchase?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Introducing Inequalities in Two Variables.

## Explore This 1

### Explore This 1

#### This review item is taken from* Graphing Inequalities in Two Variables.

<div class="applet" style="aspect-ratio: 750 / 520"><iframe src="https://www.geogebra.org/material/iframe/id/nqurv5yr/width/750/height/520/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/nqurv5yr)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/nqurv5yr](https://ggbm.at/nqurv5yr)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Graphing Inequalities in Two Variables.

<div class="applet" style="aspect-ratio: 860 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/rthsk55z/width/860/height/500/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/rthsk55z)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/rthsk55z](https://ggbm.at/rthsk55z)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Graphing Inequalities in Two Variables.

## Exercises

1.  Graph the inequality $y-4 \gt -\dfrac14(x-2)$ by hand.

2.  Graph the inequality $2x^2-5x \lt 12 + y$ by hand.

3.  In three dimensions, a point is identified by an ordered triple $(x, y, z)$ rather than an order pair.

    Determine whether $(2, 3, -1)$ is a possible solution to the inequality $2x^2+3z \lt 2y$.

4.  Determine the inequalities represented by the graphs shown:

    <!-- -->

    a.  ![A line passing through points (0, negative 1) and (4, negative 4). The area under the line is highlighted.](../../../assets/cemc/introduction-to-functions/424d610c-Q4a.svg)
    b.  ![A parabola with vertex (negative 4, 0) and passing through points (negative 3, 2) and (negative 5, 2). The parabola is dashed and the area inside the parabola is highlighted.](../../../assets/cemc/introduction-to-functions/17c66c1d-Q4b.svg)
    c.  ![A parabola with vertex (3, 5) passing through points (1, 3) and (5, 3). The area above the parabola is highlighted. That is the area inside the parabola is empty.](../../../assets/cemc/introduction-to-functions/0178d3d7-Q4c.svg)

5.  The square of one number, reduced by a second number and increased by three, is at minimum quadruple the first number.

    <!-- -->

    a.  Define variables and write an inequality to represent this scenario.
    b.  Graph your inequality from part a).
    c.  State two possible pairs of numbers that satisfy the given relationship.

6.  Rules for the size of a standard soccer field are as follows:

    The length must be between (or equal to) $90$ and $120$ m, and the width must be between (or equal to) $45$ and $90$ m. For example, the largest possible field would be $120$ m by $90$ m.

    <!-- -->

    a.  Using $L$ for length and $W$ for width, state the inequalities which describe the range of possible field sizes.

    b.  Graph $W$ vs. $L$, showing the region in which allowable length-width combinations lie.

    c.  If both length and width must be multiples of $10$, use the graph created in part b) to determine all allowable field sizes, in which the ratio of field length to field width is:

        <!-- -->

        i.  $2:1$
        ii. $3:2$
        iii. $4:3$

7.  <!-- -->

    a.  Graph the region that satisfies all of the following inequalities:

        <!-- -->

        -   $y \le \dfrac34x+12$
        -   $y \le -\dfrac43x+12$
        -   $4x+3y \ge -14$
        -   $y \ge 0$

    b.  Classify the type of figure created by the region which satisfies all four inequalities. Find its area.

8.  An ice cream maker has found that their ice cream should have more than $14\%$ and less than $15\%$ butterfat (B.F.). To do this, they mix heavy cream ($30\%$ B.F.) and light cream ($10\%$ B.F.) together.

    <!-- -->

    a.  Write a set of inequalities representing this situation. Let $x$ represent the amount (in litres) of heavy cream and let $y$ represent the amount (in litres) of light cream.
    b.  Sketch a graph of the region that satisfies the inequalities in part a).
    c.  The ice cream making equipment can't handle more than $100$ L of mixture at a time. Write another inequality that needs to be satisfied to meet this condition, and sketch a new graph that also takes this condition into account.
    d.  Since the heavy and light cream are bought in $5$ L containers, consider only multiples of $5$ for $x$ and $y$. List all possible combinations of $5$ L containers of light and heavy cream which will achieve the target butterfat percentage and produce $100$ L or less total ice cream.
    e.  If the ice cream makers could use single litre containers of cream, explain whether or not the point $(18, 75)$ would satisfy the other criteria.

9.  Graph the region that satisfies both of the following inequalities:

    <!-- -->

    -   $y \ge x^2-12x+30$
    -   $y \lt \dfrac14(x-5)^2+2$

??? success "Answers"

    1.  ![A line passing through points (negative 2, 5) and (2, 4) is dashed and has the region above it highlighted.](../../../assets/cemc/introduction-to-functions/271fce79-Q1.svg)

    2.  ![A dashed parabola with zeros x = negative 1.5 and x = 4, opens up, with vertex between x = 1 and 2 and between y = negative 7 and negative 8. The area inside of the parabola is highlighted.](../../../assets/cemc/introduction-to-functions/017cbe62-Q2-2.svg)

    3.  $(2, 3, -1)$ is a possible solution.

    4.  <!-- -->

        a.  $y \le -\dfrac34x-1$
        b.  $y \gt 2(x+4)^2$
        c.  $y\ge -\dfrac12(x-3)^2+5$

    5.  The square of one number, reduced by a second number and increased by three, is at minimum quadruple the first number.

        <!-- -->

        a.  Let $x$ represent the first number and let $y$ represent the second number.

            $x^2-y+3 \ge 4x$

        b.  ![A solid parabola with vertex (2, negative 1) and zeros (1, 0) and (3, 0) that opens up. The area outside of the parabola is highlighted. That is, the area inside the parabola is empty.](../../../assets/cemc/introduction-to-functions/f4b1351e-Q5b.svg)

        c.  Answers will vary. (They can be any combination of values that lie within the shaded area of the graph.)

            Two possible answers are: both numbers are $0$, or the first number is $-5$ and the second is $2.3$.

    6.  <!-- -->

        a.  $90 \le L \le 120$ and $45 \le W \le 90$

        b.  ![The rectangular region formed by vertical lines L = 90 and L =120 and horizontal lines W = 45 and W = 90 is highlighted.](../../../assets/cemc/introduction-to-functions/c91fbf32-Q6-1.svg)

        c.  <!-- -->

            i.  $100$ m by $50$ m, and $120$ m by $60$ m
            ii. $90$ m by $60$ m, and $120$ m by $80$ m
            iii. $120$ m by $90$ m

    7.  <!-- -->

        a.  ![The region bounded by lines y = negative four-thirds x + 12, y = three-fourths x + 12, y = 0, and 4x + 3y = negative 14 is shaded.](../../../assets/cemc/introduction-to-functions/b4da439f-Q7.svg)
        b.  The figure is a trapezoid with area $112.5$ square units.

    8.  <!-- -->

        a.  $y \lt 4x$ and $y \gt 3x$

        b.  ![The region between y = 4x and y = 3x is highlighted.](../../../assets/cemc/introduction-to-functions/7ced8056-Q8-1.svg)

        c.  $x+y \le 100$

            ![The region between y = 4x, y = 3x, and x + y = 100 is highlighted.](../../../assets/cemc/introduction-to-functions/6d73f7df-Q8-2.svg)

        d.  Possible combinations:

            <!-- -->

            -   $2$ containers of heavy cream and $7$ containers of light cream
            -   $3$ containers of heavy cream and $10$ containers of light cream
            -   $3$ containers of heavy cream and $11$ containers of light cream
            -   $4$ containers of heavy cream and $13$ containers of light cream
            -   $4$ containers of heavy cream and $14$ containers of light cream
            -   $4$ containers of heavy cream and $15$ containers of light cream

        e.  $(18, 75)$ does not satisfy all of the other criteria. The percentage of butterfat is slightly too low.

    9.  ![The parabolas y = one-quarter quantity x minus 5 all squared + 2 and y = x squared minus 12x + 30 are drawn such that the area between the two curves is highlighted.](../../../assets/cemc/introduction-to-functions/65da4032-Q9.svg)

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Start by re-arranging the inequality:

        $\begin{aligned} 2x^2-5x &\lt 12 + y \\ 12 + y &\gt 2x^2-5x \\ y &\gt 2x^2-5x-12\end{aligned}$

        The boundary curve is $y=2x^2-5x-12$.

        It is **not** part of the solution, so it will be drawn with a dashed parabola.

        Here, we will graph the boundary parabola by factoring, and identifying the zeros and vertex.

        (Remember that it is also possible to write the equation in vertex form by completing the square.)

        Factor:

        $\begin{aligned} y&=2x^2-5x-12 \\ y &=(2x+3)(x-4) \\ \end{aligned}$

        The zeros of the relation are $-\dfrac32$ and $4$.

        The $x$-coordinate of the vertex is $x=\dfrac54$ (halfway between the zeros, calculated by evaluating $x=\dfrac{-\frac32+4}2$).

        Substitute $x=\dfrac54$ to calculate the $y$-coordinate of the vertex:

        **$\begin{aligned} y &= 2\left(\dfrac54\right)^2-5\left(\dfrac54\right)-12 \\ &= -\dfrac{121}8 \end{aligned}$**

        The vertex is $\left(\dfrac54, -\dfrac{121}8\right)$.

        Here is the graph of $y=2x^2-5x-12$:

        ![The parabola opens up and is dashed.](../../../assets/cemc/introduction-to-functions/9942dfe8-Q2-1.svg)

        Since $y \gt 2x^2-5x-12$, we must shade above the curve.

        Therefore, here is the graph of $2x^2-5x \lt 12 + y$:

        ![The inside of the parabola is highlighted.](../../../assets/cemc/introduction-to-functions/017cbe62-Q2-2.svg)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The boundary of this inequality is a line.

            From the graph we can identify a slope of $-\dfrac34$ and a $y$-intercept of $-1$, so the boundary is $y=-\dfrac34x-1$.

            Since the line is solid and the area **below** the boundary has been shaded, the inequality will include "$y \le$".

            Therefore, the inequality represented by the graph is $y \le -\dfrac34x-1$.

        b.  The boundary of this inequality is a parabola.

            The parabola has a vertex of $(-4, 0)$. Points $1$ unit to the left or right of the vertex are $2$ units above the vertex, so $a=2$.

            Thus, the boundary is $y=2(x+4)^2$.

            Since the parabola is dashed and the area **above** the boundary has been shaded, the inequality will include "$y\gt$".

            Therefore, the inequality represented by the graph is $y \gt 2(x+4)^2$.

        c.  The boundary of this inequality is a parabola.

            This parabola has a vertex of $(3, 5)$. Points $2$ units to the left or right of the vertex are $2$ units below the vertex, so $a = -\dfrac12$.

            Thus, the boundary is $y=-\dfrac12(x-3)^2+5$.

            Since the parabola is solid and the area **above** the boundary has been shaded, the inequliaty will include "$y\ge$".

            Therefore, the inequality represented by the graph is $y\ge -\dfrac12(x-3)^2+5$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  $90 \le L \le 120$, since the length must be between (or equal to) $90$ and $120$ m.

            $45 \le W \le 90$, since the width must be between (or equal to) $45$ and $90$ m.

        b.  There are four boundaries to the shaded region: the lines $L=90$ and $L=120$, and the lines $W=45$ and $W=90$.

            We need to shade the rectangular region formed by these horizontal and vertical lines.

            ![](../../../assets/cemc/introduction-to-functions/c91fbf32-Q6-1.svg)

        c.  <!-- -->

            i.  If the ratio of field length to field width is $2:1$, it means that $W=\dfrac12L$. Add this line to the sketch from part b).

                ![](../../../assets/cemc/introduction-to-functions/6723dfc9-Q6-2.svg)

                The allowable field sizes correspond to points in the shaded region that lie on the line $W=\dfrac12L$, where both the $L$ and $W$ coordinates are multiples of $10$.

                The only such points are $(100, 50)$ and $(120, 60)$.

                Therefore, the allowable field sizes for this ratio are $100$ m by $50$ m, and $120$ m by $60$ m.

            ii. If the ratio of field length to field width is $3:2$, it means that $W=\dfrac23L$. Add this line to the sketch from part b).

                ![](../../../assets/cemc/introduction-to-functions/5351795b-Q6-3.svg)

                The allowable field sizes correspond to points in the shaded region that lie on the line $W=\dfrac23L$, where both the $L$ and $W$ coordinates are multiples of $10$.

                The only such points are $(90, 60)$ and $(120, 80)$.

                Therefore, the allowable field sizes for this ratio are $90$ m by $60$ m, and $120$ m by $80$ m.

            iii. If the ratio of field length to field width is $4:3$, it means that $W=\dfrac34L$. Add this line to the sketch from part b).

                ![](../../../assets/cemc/introduction-to-functions/844cc1dd-Q6-4.svg)

                The allowable field sizes correspond to points in the shaded region that lie on the line $W=\dfrac34L$, where both the $L$ and $W$ coordinates are multiples of $10$.

                The only such point is $(120, 90)$.

                Therefore, the only allowable field size for this ratio is $120$ m by $90$ m.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The total amount of cream is $x+y$ and the total amount of butterfat is $0.3x+0.1y$.

            Thus, the percentage of butterfat (given as a decimal) is $\dfrac{0.3x+0.1y}{x+y}$.

            If the ice cream is supposed to have more than $14\%$ butterfat, it means that $\dfrac{0.3x+0.1y}{x+y}\gt 0.14$.

            This can be re-arranged:

            $\begin{aligned} \dfrac{0.3x+0.1y}{x+y}&\gt 0.14 \\ 0.3x+0.1y &\gt 0.14(x+y) \\ 0.3x+0.1y &\gt 0.14x+0.14y \\ 0.16x &\gt 0.04 y \\ 4x &\gt y \\ y &\lt 4x \end{aligned}$

            If the ice cream is supposed to have less than $15\%$ butterfat, it means that $\dfrac{0.3x+0.1y}{x+y}\lt 0.15$.

            This can also be re-arranged:

            $\begin{aligned} \dfrac{0.3x+0.1y}{x+y}&\lt 0.15 \\ 0.3x+0.1y &\lt 0.15(x+y) \\ 0.3x+0.1y &\lt 0.15x+0.15y \\ 0.15x &\lt 0.05 y \\ 3x &\lt y \\ y &\gt 3x \end{aligned}$

            Therefore, the two inequalities representing this situation are $y \lt 4x$ and $y \gt 3x$.

        b.  Start by sketching the boundary lines for each inequality: $y=4x$ and $y=3x$.

            Then, we need to shade the region that is below $y=4x$ and above $y=3x$.

            Here is the graph:

            ![](../../../assets/cemc/introduction-to-functions/7ced8056-Q8-1.svg)

        c.  The total amount of ice cream should be less than or equal to $100$ L, so $x+y \le 100$.

            We can add this boundary line to our graph from part b), and ensure that we only shade **below** this new boundary.

            ![](../../../assets/cemc/introduction-to-functions/6d73f7df-Q8-2.svg)

        d.  We need to find points that lie in the shaded region of our graph from part c), where both the $x$ and $y$-coordinates are multiples of $5$. Since the scale on the graph increases by $5$, these will be lattice points.

            ![Six points are drawn in the region between y = 4x, y = 3x, and x + y = 100.](../../../assets/cemc/introduction-to-functions/1b2e833b-Q8-3.svg)

            There are six lattice points in this region: $(10, 35)$, $(15, 50)$, $(15, 55)$, $(20, 65)$, $(20, 70)$, and $(20, 75)$.

            The coordinates of these points represent the number of litres of each type of cream. Here are the number of $5$ L containers represented by each point.

            <!-- -->

            -   $(10, 35)$ represents $2$ containers of heavy cream and $7$ containers of light cream
            -   $(15, 50)$ represents $3$ containers of heavy cream and $10$ containers of light cream
            -   $(15, 55)$ represents $3$ containers of heavy cream and $11$ containers of light cream
            -   $(20, 65)$ represents $4$ containers of heavy cream and $13$ containers of light cream
            -   $(20, 70)$ represents $4$ containers of heavy cream and $14$ containers of light cream
            -   $(20, 75)$ represents $4$ containers of heavy cream and $15$ containers of light cream

            These are all of the possible combinations that meet all of the conditions.

        e.  We could use the graph we created in part c) to answer this question, although the point $(18, 75)$ is quite close to the boundary line so it is hard to be certain whether or not it is within the shaded region.

            The point $(18, 75)$ represents $18$ L of heavy cream and $75$ L of light cream. This is $93$ L in total, which meets the condition that the total must be less than or equal to $100$ L.

            The percent of butterfat in the mixture will be $\dfrac{0.3(18)+0.1(75)}{18+75} \approx 0.139$. This is less than $14\%$, so the butterfat content is slightly low.

            (We could also notice that $(18, 75)$ does not satisfy the inequality $y \lt 4x$.)

            Therefore, the point $(18, 75)$ does not satisfy all of the other criteria.

    9.  There is no solution provided for this question.
