---
title: "Lesson 4: Intersections of Linear and Quadratic Relations"
source: "https://courseware.cemc.uwaterloo.ca/43/149/assignments/1176"
course: "Quadratic Relations"
---

# Lesson 4: Intersections of Linear and Quadratic Relations

## Let's Start Thinking

### Finding Intersections

In math, we are often interested in the points where two relations intersect.

#### Example 1: Data Plans

For example, we might be given two relations representing two data plans

**Data Plan 1**: $C=85$

**Data Plan 2**: $C=25+10n$

where $C$ is the monthly cost in dollars and $n$ represents the number of gigabytes of data used.

These relations are both linear.

In this case, we might be interested in the **point of intersection** because it is the point where the two plans have the same cost for the same number of GB.

Having this information would help us choose between the two plans.

#### Example 2: Skydiver

A skydiver might also be interested in a point of intersection between two important relations. One relation approximates her height while free falling, while another approximates her height once she has opened her parachute.

**In free fall**: $h=-1.7t^2+3050$

**With parachute**: $h=-5t+1650$

In both relations, $h$ is the height in metres and $t$ is the time in seconds after jumping.

The first relation is quadratic and the second relation is linear.

The point of intersection of these two relations represents the time when she opens her parachute as well as her height at that time.

In this lesson, we will be discussing the points of intersection of linear and quadratic relations and how to calculate them.

!!! abstract "Lesson goals"

    <!-- -->

    -   Identify the possible number of points of intersection between a linear relation and a quadratic relation.
    -   Identify the point(s) of intersection between a linear relation and a quadratic relation both graphically and algebraically.
    -   Use the discriminant to determine the number of point(s) of intersection between a linear relation and a quadratic relation.

### Try This

Consider the line and parabola that are graphed here. Determine the coordinates of the points of intersection correct to two decimal places.

**![A parabola intersects a line in two places. The parabola has marked vertex (negative 4, 9) and another point (negative 5, 6). The line has marked points (0, negative 8) and (negative 4, 0). One intersection point is between x equals negative 1 and negative 2 and the other is between x equals negative 5 and negative 6.](../../../assets/cemc/quadratic-relations/b58fa8db-TryThis-1.svg)**

**Hint:** You will not achieve an accurate enough answer by simply examining the graph. Another method is needed!

## The Number of Intersection Points

### Reviewing Points of Intersection

!!! info ""

    Recall

    A point of intersection of two relations is a point $(x, y)$ that satisfies both relations. On a graph, this is a point where the two relations cross.

Two linear relations can have:

<!-- -->

-   No points of intersection if the lines are parallel and distinct

    ![A graph of two linear relations where one passes through the points (negative 2, negative 1) and (0, 3) and the other passes through the points (0, negative 1) and (2, 3).](../../../assets/cemc/quadratic-relations/ffe68eeb-Points-Of-Intersection-1.svg)

-   One point of intersection (in this case, $(0, 3)$) if the slope of the lines are different

    ![A graph of two linear relations where one functions passes through the points (negative 2, negative 1) and (0, 3) and another function that passes through the points (0, 3) and (2, 1).](../../../assets/cemc/quadratic-relations/80b4cbdd-Points-Of-Intersection-2.svg)

-   Infinite points of intersection if both relations are the same

    ![The graph of two linear relations but both pass through the point (0, negative 1) and (1, 1)](../../../assets/cemc/quadratic-relations/74bb24c3-Points-Of-Intersection-3.svg)

It is possible to discuss the point(s) of intersection of any two relations, not just lines.

### Explore This 1

#### Question

How many points of intersection can there be given a quadratic and a linear relation? Looking at the graphs below, as the slope of the line changes what do you observe?

#### Description

**Case 1: Slope of the line$= 2$**

Quadratic Relation: $y=-2(x+2)^2+8$

Linear Relation: $y=2x+2$

![](../../../assets/cemc/quadratic-relations/2f4040ad-XT1-case1.png)

**Case 2: Slope of the line$= -4$**

Quadratic Relation: $y=-2(x+2)^2+8$

Linear Relation: $y=-4x+2$

![](../../../assets/cemc/quadratic-relations/d2fd946c-XT1-case2.png)

**Case 3: Slope of the line$= -6$**

Quadratic Relation: $y=-2(x+2)^2+8$

Linear Relation: $y=-6x+2$

![](../../../assets/cemc/quadratic-relations/5e2eea93-XT1-case3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Intersection Between Quadratic and Linear Relations](https://www.geogebra.org/m/mfpvbxe7)

### Explore This 1 Summary

While exploring the two graphs, you may have noticed that a quadratic relation and a linear relation can have:

<!-- -->

-   Exactly two points of intersection.
-   Exactly one point of intersection.
-   No points of intersection.

### Two Points of Intersection

As you may have seen in the Explore This Activity, a quadratic relation and a linear relation can have exactly two points of intersection.

For example, the graphs of the relations $y=-2(x+2)^2+8$ and $y=1.5x+2$ are shown here.

![](../../../assets/cemc/quadratic-relations/d0234c68-Two-Points-Of-Intersection.svg)

There are two points where the line crosses the parabola, or two points of intersection, at approximately $(-0.22, 1.67)$ and at approximately $(-4.53, -4.79)$.

### No Points of Intersection

It is also true that a quadratic relation and a linear relation can have no points of intersection.

For example, here are the graphs of the quadratic relation $y=\dfrac12(x-1)^2+2$, and the linear relation $y=2x-5$.

![](../../../assets/cemc/quadratic-relations/7d4501ca-Zero-Points-Of-Intersection.svg)

The line and the parabola do not cross. Or in other words, these relations have no points of intersection.

### One Point of Intersection

Finally, a quadratic relation and a linear relation can have exactly one point of intersection.

Here are the graphs of the relations $y=\dfrac12(x-1)^2+2$ and $y=2x-2$.

![](../../../assets/cemc/quadratic-relations/35677c8e-One-Point-Of-Intersection.svg)

There is one point of intersection at $(3, 4)$.

### Cases With One Point of Intersection — Case 1

It is difficult to describe when a quadratic relation and a linear relation will have two points of intersection or when they will have no points of intersection. However, it is easier to identify cases where there will be one point of intersection.

**Case 1: A Quadratic Relation and a Vertical Line**

The first case is when we are dealing with a quadratic relation and a vertical line. Every vertical line will cross any parabola exactly once.

Here are two examples of this.

E.g., $y=\dfrac12(x-1)^2+2$ and $x=5$.

![](../../../assets/cemc/quadratic-relations/31074275-Cases-One-Point-Of-Intersection-1.svg)

These relations intersect once at $(5, 10)$.

E.g., $y=-2(x+2)^2+8$ and $x=-7$.

![](../../../assets/cemc/quadratic-relations/5914671b-Cases-One-Point-Of-Intersection-2.svg)

These relations intersect once at $(-7, -42)$.

### Cases With One Point of Intersection — Case 2

The second case leading to one point of intersection involves the tangent line.

!!! info ""

    A tangent line indicates how steep a curve is at a particular point (or point of tangency).

    In the case of a quadratic relation, a tangent line intersects the curve exactly once.

If you go on to study calculus, you'll spend a lot of time finding the slopes of tangent lines to various types of curves. So this is the other case with only one point of intersection, a quadratic relation and a tangent line.

**Case 2: A Quadratic Relation and a Tangent Line**

E.g., $y=x^2+6x+1$ and $y=4x$.

![](../../../assets/cemc/quadratic-relations/55c5bfdc-Cases-One-Point-Of-Intersection-Case2.svg)

These relations have one point of intersection, $(-1, -4)$. The line and the parabola had the same slope at this point. We would say that the line $y=4x$ is tangent to $y=x^2+6x+1$ at $x=-1$.

### Check Your Understanding 1

#### Question — Part A

What is the equation of a line with slope $-2$ that intersects $y=x(x-4)$ twice?

#### Answer — Part A

$y=-2x+2$

![](../../../assets/cemc/quadratic-relations/58708a06-CYU1.png)

#### Feedback — Part B

The equation of a line is written as $y=mx+b$, where $m$ is the slope and $b$ is the $y$-intercept. We are given that $m=-2$ and we can use the graph to find suitable values for $b$.

There are two points of intersection whenever $b \gt -1$, so one possible equation is $y=-2x+2$.

#### Question — Part B

What is the equation of a line with slope $-2$ that does not intersect $y=x(x-4)$ at all?

#### Answer — Part B

$y=-2x-5$

![](../../../assets/cemc/quadratic-relations/b7139bb9-CYU1-2.png)

#### Feedback — Part A

The equation of a line is written as $y=mx+b$, where $m$ is the slope and $b$ is the $y$-intercept. We are given that $m=-2$ and we can use the graph to find suitable values for $b$.

There are no points of intersection whenever $b \lt -1$, so one possible equation is $y=-2x-5$.

#### Question — Part C

What is the equation of a line with slope $-2$ that does not intersect $y=x(x-4)$ at all?

#### Answer — Part C

$y=-2x-1$

![](../../../assets/cemc/quadratic-relations/ced2492d-CYU1-3.png)

<small>Created with GeoGebra. Author: University of Waterloo. CC BY-NC-SA 4.0</small>

#### Feedback — Part C

The equation of a line is written as $y=mx+b$, where $m$ is the slope and $b$ is the $y$-intercept. We are given that $m=-2$ and we can use the graph to find suitable values for $b$.

There is one point of intersection only when $b = -1$, so the only possible equation is $y=-2x-1$.

#### Interactive Version

[Equation of a Line Intersecting a Parabola](https://www.geogebra.org/m/g75jku5d)

### Example 1

!!! info ""

    Are the points $(-2, 5)$ and $(-5, 11)$ the points of intersection of $y=-2x+1$ and ​$y=4x^2+24x+37$?

Since the relation $y=-2x+1$ is linear, and the relation $y=4x^2+24x+37$ is quadratic, it is possible that there are two points of intersection. Any points of intersection have to satisfy both of the relations.

??? success "Solution"

    So to answer this question, complete a formal check ($LS$, $RS$ check) to verify that each point satisfies each relation. This check is completed by substituting the values associated with the points into each relation.

    <!-- -->

    -   Check $(-2, 5)$ by substituting $x=-2$ and $y=5$ into both relations.
    -   Check $(-5, 11)$ by substituting $x=-5$ and $y=11$ into both relations.

    So let's start with the point $(-2, 5)$. Substitute $(-2, 5)$ into $y=-2x+1$:

    $\begin{aligned} LS&= y \\ &= 5 \end{aligned}$

    $\begin{aligned} RS &= -2x+1 \\ &= -2(-2)+1 \\ &= 4+1 \\ &= 5 \end{aligned}$

    $LS=RS$✔

    Left side equals right side again, so the point $(-2, 5)$ also lies on the linear relation.

    Substitute $(-2, 5)$ in $y=4x^2+24x+37$:

    $\begin{aligned} LS&= y \\ &= 5 \end{aligned}$

    $\begin{aligned} RS &= 4x^2+24x+37 \\ &= 4(-2)^2+24(-2)+37 \\ &= 4(4)+24(-2) + 37 \\ &= 16-48+37 \\ &= 5 \end{aligned}$

    $LS=RS$✔

    Since the point $(-2, 5)$lies on both relations, it is a point of intersection.

    Now we perform the same kind of check with the point $(-5, 11)$.

    Substitute $(-5, 11)$ in $y=-2x+1$:

    $\begin{aligned} LS&= y \\ &= 11 \end{aligned}$

    $\begin{aligned} RS &=-2x+1\\ &= -2(-5)+1 \\ &= 10+1 \\ &= 11 \end{aligned}$

    $LS=RS$ ✔

    Substitute $(-5, 11)$ in $y=4x^2+24x+37$:

    $\begin{aligned} LS&= y \\ &= 11 \end{aligned}$

    $\begin{aligned} RS &= 4x^2+24x+37 \\ &= 4(-5)^2+24(-5)+37 \\ &= 4(25)+24(-5) + 37 \\ &= 100-120+37 \\ &= 17 \end{aligned}$

    $LS \neq RS$ ✘

    In this case, the left side does not equal the right side. So this point does not lie on the quadratic relation. Since$(-5, 11)$ lies on only one of the two relations, it is **not** a point of intersection.

    Now that we've answered this question, there are two possible interpretations of the results. It's possible that the two relations only have one point of intersection at $(-2, 5)$, or there may still be a second point of intersection, just not the point $(-5, 11)$. Using a graphing calculator to graph both relations would allow us to see which of the two options is the case.

### Example 2

!!! info ""

    Two cylindrical water tanks have exactly the same dimensions – a radius of $11$ m and a height of $25$ m.

    One of the tanks starts out empty, and then water is added to it at a constant rate. The height of the water in this tank ($h$, in metres) after $t$ seconds is $h=0.03t$.

    The other tank starts out full, but water is leaking out of a large hole in the bottom of the tank. The height of the water in this tank is represented by $h=0.0004t^2-0.2t+25$.

    ![The image of a water tank being drained through a hole in the bottom.](../../../assets/cemc/quadratic-relations/f2cd751d-WaterTankDiagram-Empty.svg)

    ![The image of a tank being filled with water from a pipe.](../../../assets/cemc/quadratic-relations/62007db9-WaterTankDiagram-Fill.svg)

    After how many seconds do the two tanks contain the same amount of water?

??? success "Solution"

    Since the dimensions of the tanks are exactly the same, they contain the same amount of water when the height of the water is the same in both tanks.

    These times correspond to the point(s) of intersection of the two relations. One is **linear** and the other is **quadratic.**

    We can find any points of intersection by graphing. Use a graphing calculator to graph both relations on the same axes.

    ![The quadratic and linear function intersect twice, once between x equals 100 and 150, and once between x equals 400 and 450.](../../../assets/cemc/quadratic-relations/93b2b592-Example2.svg)

    There are two points of intersection, or two points where the line and the parabola cross. However, the tank that is leaking won't start magically filling up again. We can see from the graph that this tank is totally empty after $250$ seconds. We only need to consider the point of intersection that occurs **before** $250$ seconds.

    ![](../../../assets/cemc/quadratic-relations/5ef00e34-Example2-Zoomed.svg)

    Using a graphing calculator, we can identify the coordinates of the points of intersection to a high degree of accuracy. The relevant point of intersection is approximately $(145.527, 4.366)$. This means that the amount of water in both tanks is the same when $t \approx 145.527$ and $h \approx 4.366$.

    Therefore, the two tanks contain the same amount of water after approximately $146$ seconds ($2$ minutes and $26$ seconds). The height of the water in both tanks at this time is approximately $4.4$ metres.

    !!! info ""

        Math in Action

        The height of water in a tank that is leaking does not decrease at a constant rate. When there is more water remaining in the tank, the pressure is higher and the water leaks more quickly. When there is less water in the tank, the pressure is lower and the water does not leak as quickly. Thus, the relationship between the height of the water in a leaking tank and time is non-linear (and is, in fact, quadratic).

## Finding Points of Intersection Algebraically

### Example 3 — Part A

!!! info ""

    Determine the point(s) of intersection of each pair of relations **without graphing.**

    <!-- -->

    a.  $y=2x-6$ and $y=-2x^2+20x-42$
    b.  $y=(x+2)(x+11)$ and $y=3x-3$

To find the points of intersection, we need to find pairs of $x$ and $y$ values that satisfy both relations. This is equivalent to solving a system of equations.

#### Solution — Part A

Finding points of intersection is equivalent to solving the system of equations:

$\begin{array}{l}{y=2 x-6} \\ {y=-2 x^{2}+20 x-42}\end{array}$

Remember that a system of equations can be solved by graphing, which we are not supposed to do here, or by the methods of substitution or elimination.

!!! info ""

    Recall

    A system of equations can be solved by:

    <!-- -->

    -   Graphing
    -   Substitution
    -   Elimination

This system of equations lends itself well to either substitution or elimination.

**Method: Substitution**

$$
\begin{align*} y &= 2x - 6 \tag{1} \\ y &= -2x^2+20x-42 \tag{2} \end{align*}
$$

Substitute Equation $(1)$ into Equation $(2)$, replacing $y$ with $2x-6$. If we have substituted effectively, there should only be one variable in the resulting equation.

$2 x-6=-2 x^{2}+20 x-42$

In this case, the new equation is a quadratic equation in $x$.

We can solve this equation by rearranging it so that one side equals $0$.

$\begin{aligned} 2 x-6 &=-2 x^{2}+20 x-42 \\ 2 x^{2}-18 x+36 &=0 \\ \end{aligned}$

We can also divide both sides of the equation by $2$.

$\begin{aligned} 2 x-6 &=-2 x^{2}+20 x-42 \\ 2 x^{2}-18 x+36 &=0 \\ x^{2}-9 x+18 &=0 \\ \end{aligned}$

Since one side of the equation equals $0$, we can solve by either factoring or by using the quadratic formula. This particular equation can be factored as $(x-3)(x-6)=0$.

$\begin{aligned} 2 x-6 &=-2 x^{2}+20 x-42 \\ 2 x^{2}-18 x+36 &=0 \\ x^{2}-9 x+18 &=0 \\(x-3)(x-6) &=0 \end{aligned}$

Setting each factor equal to $0$ gives solutions of $x=3$ or $x=6$. These are the $x$-coordinates of the points of intersection.

We also need to find the $y$-coordinates.

$$
\begin{align*} y &= 2x - 6 \tag{1} \\ y &= -2x^2+20x-42 \tag{2} \end{align*}
$$

To find the $y$-coordinates, substitute $x=3$ and $x=6$ into Equation $(1)$ or $(2)$. If the $x$-values have been calculated correctly, it doesn't matter which equation we pick. Both equations should produce the correct $y$ values.

Substitute $x=3$ into Equation $(1)$ and evaluate the expression:

$\begin{aligned}y &= 2(3)-6 \\ &= 6-6 \\ &= 0 \end{aligned}$

One point of intersection is $(3, 0)$.

Substitute $x=6$ into Equation $(1)$:

$\begin{aligned} y &= 2(6)-6 \\ &= 12-6 \\ &= 6 \end{aligned}$

The other point of intersection is $(6, 6)$.

Therefore, the relations $y=2x-6$ and $y=-2x^2+20x-42$ intersect at $(3, 0)$ and $(6, 6)$.

**Alternate Method: Elimination**

It would also be possible to solve the system of equations by elimination.

!!! info ""

    Recall

    Elimination is the process of adding or subtracting two equations with the goal of eliminating one of the variables. This allows us to solve for the other.

Let's return to the original system of equations.

$$
\begin{align*} y &= 2x - 6 \tag{1}\\ y &= -2x^2+20x-42 \tag{2}\\ \end{align*}
$$

Here, if we **subtract** Equation $(1)$ minus Equation $(2)$, we will be able to eliminate the $y$'s on the left-hand side. To make the subtraction easier on the right-hand side, rewrite the first equation as $y=0x^2+2x-6$. Subtract the $y$'s on the left-hand side, then subtract the $x^2$ terms, the $x$ terms, and the constant terms separately.

$$
\begin{align*} &&y &= 0x^2 +2x - 6 \tag{1}\\ &&y &= -2x^2 +20x -42 \tag{2}\\ \hline (1)-(2) && 0 &= 2x^2 -18x +36 \end{align*}
$$

So we are left with the equation $0=2x^2-18x+36$. This is the same equation we obtained after substitution, and so it will have the same solutions that we found earlier.

If you choose to use elimination for other problems like this, it is important to realize that you will not be able to eliminate $x$, since one of the equations has an $x^2$ term and the other doesn't. For a system involving a linear relation and a quadratic relation, you will only ever be able to eliminate $y$.

Even though we were supposed to find the points of intersection algebraically, graphing is an effective way to find the points of intersection and an effective way of checking our answers. We will now check our solution by graphing.

Here are the graphs of $y=2x-6$ and $y=-2x^2+20x-42$.

![](../../../assets/cemc/quadratic-relations/c1432e33-Example3.svg)

The line and the parabola intersect at $(3, 0)$and $(6, 6)$, which confirms our calculations.

Solution — Part B

Recall part b): Determine the point(s) of intersection of $y=(x+2)(x+11)$ and $y=3x-3$ **without graphing.**

The first relation is a quadratic relation in factored form and the second is a linear relation. Again, we can treat this question as a system of equations.

$$
\begin{align*} y &= (x+2)(x+11) \tag{1} \\ y &= 3x-3 \tag{2} \end{align*}
$$

Substitute Equation $(1)$ into Equation $(2)$.

We are left with a quadratic equation and only one variable, $x$.

$\begin{aligned} (x+2)(x+11) &=3 x-3 \\ \end{aligned}$

We can solve this equation if one of the sides is equal to $0$. But before we rearrange the equation, we need to expand the factors on the left hand side. Remember to use the distributive property to do this.

$\begin{aligned} (x+2)(x+11) &=3 x-3 \\ x^{2}+13 x+22 &=3 x-3 \\ x^{2}+10 x+25 &=0 \\ \end{aligned}$

The resulting equation can be factored as $(x+5)^2$.

$\begin{aligned}(x+2)(x+11) &=3 x-3 \\ x^{2}+13 x+22 &=3 x-3 \\ x^{2}+10 x+25 &=0 \\(x+5)^{2} &=0 \end{aligned}$

Since the factor $(x+5)^2$ is repeated twice, there's only one solution of $x=-5$. This is the $x$-coordinate of the only point of intersection.

$$
\begin{align*} y &=(x+2)(x+11) \tag{1} \\ y &= 3x-3 \tag{2} \end{align*}
$$

Now substitute $x=-5$ into Equation $(2)$ to determine the $y$-coordinate:

$\begin{aligned}y &= 3(-5)-3 \\ &= -15 -3 \\ &= -18\end{aligned}$

we find that the $y$-coordinate is $-18$.

Therefore, the relations $y=(x+2)(x+11)$ and $y=3x-3$ intersect at $(-5, -18)$.

We can check this answer by graphing. However, we can also check using a left side ($LS$) and right side ($RS$) check. We need to check if the point $(-5, -18)$ satisfies both relations.

Substitute $x=-5$ and $y=-18$ into Equation $(1)$, $y=(x+2)(x+11)$:

$\begin{aligned} LS&= y \\ &= -18 \end{aligned}$

$\begin{aligned} RS &= (x+2)(x+11) \\ &= (-5+2)(-5+11) \\ &= (-3)(6) \\ &= -18 \end{aligned}$

$LS=RS$ Correct!✔

The left side of the equation equals the right side and so the point $(-5, -18)$ lies on this relation.

Similarly, we substitute $x=-5$ and $y=-18$ into Equation $(2)$, $y=3x-3$:

$\begin{aligned} LS&= y \\ &= -18 \end{aligned}$

$\begin{aligned} RS &= 3x-3 \\ &= 3(-5)-3 \\ &= -15 -3 \\ &= -18 \end{aligned}$

$LS=RS$ Correct!✔

Since ​$(-5, -18)$ lies on both relations, it is a point of intersection.

Our algebraic calculations were correct. After completing this check, you may still want to verify that this is the only point of intersection. You'd have to produce a graph to confirm this.

### Steps to Find the Intersection of a Line and Parabola Algebraically

<!-- -->

1.  Substitute the equation of one relation into the other or eliminate $y$ by subtracting.
2.  Rearrange the resulting equation so that it is in the form $ax^2+bx+c=0$.
3.  Solve this equation for $x$ by factoring or using the quadratic formula.
4.  Determine the $y$-coordinates by substituting the $x$-coordinates into either of the two relations.

### Check Your Understanding 2

#### Question — Version 1

Find the point of intersection of the following relations algebraically.

$\begin{array} {l}{y=6 x+2} \\ {y=x^{2}+4 x+3} \end{array}$

#### Answer — Version 1

The point of intersection is $(1, 8)$.

#### Feedback — Version 1

$$
\begin{align} y&=6 x+2 \tag{1}\\ y&=x^{2}+4 x+3 \tag{2} \end{align}
$$

Substitute equation $(1)$ into equation $(2)$.

$\begin{aligned} 6 x+2 &=x^{2}+4 x+3 \\ 6 x+2-x^{2}-4 x-3 &=0 \\-x^{2}+2 x-1 &=0 \\-\left(x^{2}-2 x+1\right) &=0 \\-(x-1)^{2} &=0 \end{aligned}$

So $x=1$. This is the $x$-coordinate of the only point of intersection.

To find the $y$-coordinate, substitute $x=1$ into equation $(1)$.

$\begin{aligned} y &=6 x+2 \\ &=6(1)+2 \\ &=8 \end{aligned}$

Therefore, the relations $y=6x+2$ and $y=x^2+4x+3$ intersect at the point $(1,8)$.

#### Question — Version 2

Find the point of intersection of the following relations algebraically.

$\begin{array} {l}{y=-4 x+1} \\ {y=x^{2}+7 x+25} \end{array}$

#### Answer — Version 2

The point of intersection are $(-8, 33)$ and $(-3, 13)$.

#### Feedback — Version 2

$$
\begin{align} y&=-4x+1 \tag{1}\\ y&=x^{2}+7x+25 \tag{2} \end{align}
$$

Substitute equation $(1)$ into equation $(2)$.

$\begin{aligned}-4 x+1 &=x^{2}+7 x+25 \\-4 x+1-x^{2}-7 x-25 &=0 \\-x^{2}-11 x-24 &=0 \\-\left(x^{2}+11 x+24\right) &=0 \\-(x+8)(x+3) &=0 \end{aligned}$

So $x=-8$ or $x=-3$. These are the $x$-coordinates of the points of intersection.

To find the $y$-coordinates, substitute $x=-8$ and $x=-3$ into equation $(1)$.

$\begin{aligned} y &=-4 x+1 \\ &=-4(-8)+1 \\ &=33 \end{aligned}$

$\begin{aligned} y &=-4 x+1 \\ &=-4(-3)+1 \\ &=13 \end{aligned}$

Therefore, the relations $y=-4x+1$ and $y=x^2+7x+25$ intersect at the points $(-8, 33)$ and $(-3, 13)$.

### Try This Revisited

!!! info ""

    Consider the line and parabola that are graphed here.

    Determine the coordinates of the points of intersection correct to two decimal places.

    ![A parabola intersects a line in two places. The parabola has marked vertex (negative 4, 9) and another point (negative 5, 6). The line has marked points (0, negative 8) and (negative 4, 0). One intersection point is between x equals negative 1 and negative 2 and the other is between x equals negative 5 and negative 6.](../../../assets/cemc/quadratic-relations/b58fa8db-TryThis-1.svg)

??? success "Solution"

    We can see from the graph that points of intersection are close to $(-5.5, 3)$ and $(-2, -4)$.

    However, to determine the coordinates to the appropriate level of accuracy, we will need to use an algebraic method.

    **Step 1: Find the equations of the two relations**

    The linear relation has a $y$-intercept of $-8$ and a slope of $-2$.

    Therefore, its equation is $y=-2x-8$.

    The quadratic relation has a vertex of $(-4, 9)$. Points that are horizontally $1$ unit from the vertex are $3$ units below the vertex, so $a=-3$.

    Therefore, the equation of the quadratic relation is $y=-3(x+4)^2+9$.

    The system of equations that we need to solve is

    $$
    \begin{align*} y &= -2x-8 \tag{1} \\ y &= -3(x+4)^2+9 \tag{2} \end{align*}
    $$

    **Step 2: Substitution or elimination**

    Choose either substitution or elimination. Here, we will use **substitution** (although elimination would also work).

    Substitute equation $(1)$ into equation $(2)$:

    $-2x-8 = -3(x+4)^2+9$

    Expand and simplify the right side.

    $\begin{aligned} -2x-8 &= -3(x^2+8x+16)+9 \\ -2x-8 &= -3x^2-24x-48 + 9 \\ -2x-8 &= -3x^2-24x-39\end{aligned}$

    **Step 3: Solve the resulting quadratic equation**

    Rearrange so that one side of the equation equals $0$.

    $3x^2+22x+31=0$

    This equation can't be factored. We need to use the quadratic formula.

    !!! info ""

        Recall

        The quadratic formula states that the solutions to the equation $ax^2+bx+c=0$ (with $a \neq 0$) are given by:

        $x = \dfrac{-b \pm \sqrt{b^2-4ac}}{2a}$

    For this equation, $a=3$, $b=22$, and $c=31$.

    $\begin{aligned} x &= \frac{-b \pm \sqrt{b^2-4ac}}{2a} \\ &= \frac{-22 \pm \sqrt{22^2-4(3)(31)}}{2(3)} \\ &= \frac{-22 \pm \sqrt{112}}{6} \\ \end{aligned}$

    So,

    $\begin{aligned} x &= \frac{-22+ \sqrt{112}}{6} \\ x &\approx -1.90283 \end{aligned}$

    or

    $\begin{aligned} x &= \frac{-22- \sqrt{112}}{6} \\ x&\approx -5.43050 \end{aligned}$

    **Note:** For now, extra decimal places have been kept to avoid rounding error.

    **Step 4: Find the $y$-coordinates**

    Recall that the two equations representing the relations are:

    $$
    \begin{align*} y &= -2x-8 \tag{1} \\ y &= -3(x+4)^2+9 \tag{2} \end{align*}
    $$

    Substitute $x \approx -1.90283$ into equation $(1)$.

    $\begin{aligned} y &\approx -2(-1.90283)-8 \\ &\approx -4.19 \end{aligned}$

    One of the points of intersection is $(-1.90, -4.19)$.

    Substitute $x \approx -5.43050$ into equation $(1)$.

    $\begin{aligned} y &\approx -2(-5.43050)-8 \\ &\approx 2.86 \end{aligned}$

    The other point of intersection is $(-5.43, 2.86)$.

    ![](../../../assets/cemc/quadratic-relations/1c9c6da6-TryThis-2.svg)

    Therefore, the two points of intersection, correct to two decimal places, are $(-5.43, 2.86)$ and $(-1.90, -4.19)$.

## Determining How Many Times a Linear Relation and a Quadratic Relation Intersect

### Determining How Many Times Two Relations Intersect

!!! info ""

    Recall

    A quadratic equation $ax^2+bx+c=0$ has:

    <!-- -->

    -   Two distinct real roots if $b^2-4ac \gt 0$.
    -   One real root if $b^2-4ac=0$.
    -   No real roots if $b^2-4ac \lt 0$.

    $b^2-4ac$ is called the discriminant.

This will be useful to us when determining the number of points of intersection between a linear relation and a quadratic relation.

### Example 4

!!! info ""

    Without graphing, determine how many times the linear relation $y=3x-6$ intersects the quadratic relation $y=-2x^2+12x-19$.

??? success "Solution"

    In order to answer this question, we need to begin the process of finding the points of intersection. Finding the points of intersection is equivalent to solving the system of equations:

    $$
    \begin{align} y &= 3x-6 \tag{1}\\ y &= -2x^2+12x-19 \tag{2} \end{align}
    $$

    Remember that finding these points is equivalent to solving a system of equations.

    To begin solving this system, substitute equation $(1)$ into equation $(2)$, replacing $y$ with $3x-6$:

    $\begin{aligned} 3 x-6 &=-2 x^{2}+12 x-19 \\ \end{aligned}$

    Rearrange this quadratic equation so that one side equals $0$.

    $\begin{aligned} 3 x-6 &=-2 x^{2}+12 x-19 \\ 2 x^{2}-9 x+13 &=0 \end{aligned}$

    If this equation has $2$ distinct real roots, the relations have exactly $2$ points of intersection.

    If this equation has $1$ real root, the relations have exactly $1$ point of intersection.

    If this equation has $0$ real roots, the relations have $0$ points of intersection.

    The original problem of determining how many times the line intersects the parabola is equivalent to determining the number of real roots of $2x^2-9x+13=0$.

    We do not actually have to attempt to solve the equation. Although truthfully, we have done most of the work already. Instead we can use the discriminant.

    For this equation, $a=2$, $b=-9$, and $c=13$. Substitute these values into the discriminant.

    $\begin{aligned} b^{2}-4 a c &=(-9)^{2}-4(2)(13) \\ &=81-104 \\ &=-23 \end{aligned}$

    Turns out that for this equation, the discriminant is equal to $-23$. Since $-23 \lt 0$, the equation $2x^2-9x+13=0$ has no real roots.

    Therefore, $y=3x-6$ does **not** intersect $y=-2x^2+12x-19$. That is, there are no coordinate pairs that satisfy both relations.

    Now that we've answered the question, let's check the solution by examining a graph.

    Here you can see both relations on the same grid. The line and the parabola never cross.

    There are **no** points of intersection.

    ![The function of y equals 3x plus 6 and y equals 2 times x squared plus 12x minus 19 do not intersect.](../../../assets/cemc/quadratic-relations/5d30b23e-Example4.svg)

### Example 5

!!! info ""

    Without graphing, determine how many times the linear relation $9x+y-18=0$ intersects the quadratic relation $y=-3(x+1)(x-2)$.

??? success "Solution"

    Consider the system of equations:

    $$
    \begin{align*} 9x+y-18=0 \tag{1} \\ y = -3(x+1)(x-2) \tag{2} \end{align*}
    $$

    **Step 1: Substitute and simplify**

    Substitute equation $(2)$ into equation $(1)$:

    $9x-3(x+1)(x-2)-18=0$

    Expand and simplify the equation.

    **Note:** Equation $(2)$ could have been expanded before substitution.

    $\begin{aligned} 9x-3(x+1)(x-2)-18&=0 \\ 9x-3(x^2-x-2)-18&=0 \\ 9x-3x^2+3x+6-18&=0 \\ -3x^2+12x-12&=0 \\ \end{aligned}$

    **Step 2: Evaluate the discriminant**

    Evaluate the discriminant with $a=-3$, $b=12$, and $c=-12$.

    $\begin{aligned} b^2 -4ac &= 12^2-4(-3)(-12) \\ &= 144 - 144 \\ &= 0 \end{aligned}$

    Since the discriminant equals $0$, the equation has **one** real root.

    !!! info ""

        You can also divide both sides of the equation by $-3$ to simplify the equation.

        $\begin{aligned} -3x^2+12x-12&=0 \\ -3(x^2-4x+4)&=0 \\ x^2-4x+4 &=0 \end{aligned}$

        You can then evaluate the discriminant using $a=1$, $b=-4$, and $c=4$.

    Therefore, $9x+y-18=0$ intersects the quadratic relation $y=-3(x+1)(x-2)$ once.

    **Step 3: Check by Graphing**

    Here are the graphs of the relations.

    ![The linear function is tangent to the quadratic function at the point (2, 0).](../../../assets/cemc/quadratic-relations/d0ff057b-Example5.svg)

    We can see that the relations cross once, at $(2, 0)$. We say that the linear relation $9x+y-18=0$ is tangent to the quadratic relation at the point $(2, 0)$.

### Steps to Finding the Number of Points of Intersection

<!-- -->

1.  Substitute the equation of one relation into the other or eliminate $y$ by subtracting.

2.  Rearrange the resulting equation so that it is in the form $ax^2+bx+c=0$.

3.  Evaluate the discriminant, $b^2-4ac$

    <!-- -->

    -   If $b^2-4ac \gt 0$, there are exactly two points of intersection.
    -   If $b^2-4ac=0$, there is exactly one point of intersection.
    -   If $b^2-4ac \lt 0$, there are no points of intersection.

### Check Your Understanding 3

#### Question — Version 1

Without graphing, determine the number of times the following relations intersect.

$$
\begin{align} y&=-2 x^{2}-4 x-2 \tag{1} \\ y&=2 x-1 \tag{2} \end{align}
$$

#### Answer — Version 1

The two relations intersect $2$ times.

#### Feedback — Version 1

$$
\begin{align} y&=-2 x^{2}-4 x-2 \tag{1} \\ y&=2 x-1 \tag{2} \end{align}
$$

Substitute equation $(1)$ into equation $(2)$.

$\begin{aligned}-2 x^{2}-4 x-2 &=2 x-1 \\-2 x^{2}-4 x-2-2 x+1 &=0 \\-2 x^{2}-6 x-1 &=0 \end{aligned}$

Evaluate the discriminant with $a=-2$, $b=-6$, and $c=-1$.

$\begin{aligned} b^{2}-4 a c &=(-6)^{2}-4(-2)(-1) \\ &=28 \end{aligned}$

Since the discriminant is greater than zero, there are two points of intersection.

#### Question — Version 2

Without graphing, determine the number of times the following relations intersect.

$$
\begin{align} y&=3 x^{2}-24x+41 \tag{1} \\ y&=-2 x-1 \tag{2} \end{align}
$$

#### Answer — Version 2

The two relations do not intersect.

#### Feedback — Version 2

$$
\begin{align} y&=3 x^{2}-24x+41 \tag{1} \\ y&=-2 x-1 \tag{2} \end{align}
$$

Substitute equation $(1)$ into equation $(2)$.

$\begin{aligned} 3 x^{2}-24 x+41 &=-2 x-1 \\ 3 x^{2}-24 x+41+2 x+1 &=0 \\ 3 x^{2}-22 x+42 &=0 \end{aligned}$

Evaluate the discriminant with $a=3$, $b=-22$, and $c=42$.

$\begin{aligned} b^{2}-4 a c &=(-22)^{2}-4(3)(42) \\ &=-20 \end{aligned}$

Since the discriminant is less than zero, there are no points of intersection.

#### Question — Version 3

Without graphing, determine the number of times the following relations intersect.

$$
\begin{align} y&=3 x^{2}-24x+41 \tag{1} \\ y&=-6 x+14 \tag{2} \end{align}
$$

#### Answer — Version 3

The two relations intersect $1$ time.

#### Feedback — Version 3

$$
\begin{align} y&=3 x^{2}-24x+41 \tag{1} \\ y&=-6 x+14 \tag{2} \end{align}
$$

Substitute equation $(1)$ into equation $(2)$.

$\begin{aligned} 3 x^{2}-24 x+41 &=-6 x+14 \\ 3 x^{2}-24 x+41+6 x-14 &=0 \\ 3 x^{2}-18 x+27 &=0 \end{aligned}$

Evaluate the discriminant with $a=3$, $b=-18$, and $c=27$.

$\begin{aligned} b^{2}-4 a c &=(-18)^{2}-4(3)(27) \\ &=0 \end{aligned}$

Since the discriminant is equal to zero, there is one point of intersection.

### Example 6

!!! info ""

    Determine the number of times $y=-6(x+1)^2+12$ intersects $y=-x+1$. Then, find the point(s) of intersection correct to two decimal places (if they exist).

#### Solution — Part 1: Finding the number of points of intersection

$$
\begin{align*} y &= -6(x+1)^2+12 \tag{1} \\ y &= -x+1 \tag{2} \end{align*}
$$

**Step 1: Substitute and simplify**

Substitute equation $(1)$ into equation $(2)$:

$-6(x+1)^2+12 = -x+1$

Expand and simplify the equation:

$\begin{aligned} -6(x+1)^2+12 &= -x+1 \\ -6(x^2+2x+1)+12 &= -x+1 \\ -6x^2-12x-6+12 &= -x+1 \\ -6x^2-12x+6 &= -x+1 \end{aligned}$

Rearrange so one side equals $0$:

$-6x^2-11x +5=0$

**Step 2: Evaluate the discriminant**

Evaluate the discriminant when $a=-6$, $b=-11$, and $c=5$:

$\begin{aligned} b^2 -4ac &= (-11)^2-4(-6)(5) \\ &= 121 +120 \\ &= 241 \end{aligned}$

Since $241 \gt 0$, $-6x^2-11x +5=0$ has two distinct real roots.

Therefore, the relations $y=-6(x+1)^2+12$ and $y=-x+1$ intersect twice.

#### Solution — Part 2: Finding the points of intersection

We already did a lot of the algebraic work when trying to determine the number of intersections.

Now, to find the actual points of intersection, we need to solve $-6x^2-11x +5=0$.

This equation doesn't factor, so we need to use the quadratic formula with $a=-6$, $b=-11$, and $c=5$. We can also use the fact that $b^2-4ac=241$ from our earlier calculations.

$\begin{aligned} x &= \frac{-b \pm \sqrt{b^2-4ac}}{2a} \\ &= \frac{-(-11) \pm \sqrt{241}}{2(-6)} \\ &= \frac{11 \pm \sqrt{241}}{-12}\end{aligned}$

So

$\begin{aligned} x &= \frac{11 + \sqrt{241}}{-12} \\ &\approx -2.21035 \end{aligned}$

or

$\begin{aligned} x &= \frac{11 - \sqrt{241}}{-12} \\ &\approx 0.37701 \end{aligned}$

Substitute each of these $x$-coordinates into $y=-x+1$.

When $x \approx -2.21035$,

$\begin{aligned} y &\approx 2.21035 + 1 \\ &\approx 3.21 \end{aligned}$

So one point of intersection is approximately $(-2.21, 3.21)$.

When $x \approx 0.37701$,

$\begin{aligned} y &\approx -0.37701 + 1 \\ &\approx 0.62 \end{aligned}$

The other point of intersection is approximately $(0.38, 0.62)$.

Therefore, the relations $y=-6(x+1)^2+12$ and $y=-x+1$ intersect at approximately $(-2.21, 3.21)$ and $(0.38, 0.62)$.

This can be confirmed by examining the graphs of the relations:

![The linear function intercepts the quadratic function at the two points we found.](../../../assets/cemc/quadratic-relations/42b6e8ab-Example6.svg)

## Solving For Parameters

### Example 7

!!! info ""

    Determine a value of $k$ such that the relations $y=3x+5$ and $y=2x^2-x+k$ have:

    <!-- -->

    a.  exactly one point of intersection
    b.  no points of intersection

??? success "Solution"

    As usual, we treat the two relations as a system of equations.

    $$
    \begin{align*} y &= 3x+5 \tag{1} \\ y &= 2x^2-x + k \tag{2} \end{align*}
    $$

    Substitute equation $(1)$ into equation $(2)$ and simplify:

    $\begin{aligned} 3 x+5 &=2 x^{2}-x+k \\ 0 &=2 x^{2}-4 x+k-5 \end{aligned}$

    This leaves us with the equation $2x^2-4x+k-5 = 0$. We will use this equation to answer both parts a) and b).

    To determine the number of points of intersection for the two relations, we need to know the number of real solutions to $2x^2-4x+k-5 = 0$. And the number of solutions to this equation depends on the discriminant.

    Evaluate the discriminant using $a=2$, $b=-4$, and $c=k-5$. Substitute these values into $b^2-4ac$.

    This leaves us with an expression involving $k$ that we can expand and simplify.

    $\begin{aligned} b^{2}-4 a c &=(-4)^{2}-4(2)(k-5) \\ \end{aligned}$

    Apply the distributive property, collect like terms, and simplify the expression.

    $\begin{aligned} b^{2}-4 a c &=(-4)^{2}-4(2)(k-5) \\ &=16-8(k-5) \\ &=16-8 k+40 \\ &=56-8 k \end{aligned}$

    Again, we can use this expression to help us answer both part a) and part b).

#### Solution — Part A

Recall part a): Determine a value of $k$ such that the relations $y=3x+5$ and $y=2x^2-x+k$ have exactly one point of intersection.

Let's now consider the first question. What value of $k$ leads to the relations having one point of intersection? The relations will have exactly one point of intersection if the discriminant equals $0$.

$\begin{aligned} 56-8 k &=0 \\-8 k &=-56 \\ k &=7 \end{aligned}$

We are left with $k=7$.This is the only value of $k$ that leads to exactly one point of intersection.

Therefore, $y=3x+5$ and $y=2x^2-x+7$ intersect just once.

We can check this answer by examining a graph of the relations $y=3x+5$ and $y=2x^2-x+7$, i.e., when $k=7$. We can see that the two relations cross exactly once. So this $k$-value gave us the correct number of intersection points.

In fact, the line $y=3x+5$ is tangent to $y=2x^2-x+7$.

![The graphs of y equals 3x plus 5 and y equals 2 times x squared minus x plus 7 intersect at a single point.](../../../assets/cemc/quadratic-relations/238bfea2-Example7-1.svg)

#### Solution — Part B

Recall part b): Determine a value of $k$ such that the relations $y=3x+5$ and $y=2x^2-x+k$ have no points of intersection.

To find the $k$-value that leads to no points of intersection, we can use the same expression for this discriminant that we used earlier: $56-8k$.

The relations will not intersect if this discriminant is less than $0$, or if $56-8k \lt 0$. We can solve the inequality algebraically.

Solve the inequality:

$\begin{aligned} 56-8 k&\lt0 \\ 56&\lt 8k\\ 7&\lt k \end{aligned}$

$7\lt k$ is equivalent to $k\gt 7$.

Therefore, $y=3 x+5$ and $y=2 x^{2}-x+k$ will not intersect if $k\gt 7$.

This question is more difficult to check since there is a whole range of possible values of $k$. However, we can still check by graphing if we choose a sample value of $k$. $k$ can be any number greater than $7$. So let's choose $k=10$, for example.

The relations are $y=3x+5$ and $y=2x^2-x+10$.

![Graph of the functions y equals 3x plus 5 and y equals 2 times x squared minus x plus 10.](../../../assets/cemc/quadratic-relations/e089f1c3-Example7-2.svg)

We can see from the graph that these relations do not intersect, as we were intending. It is important to note that this check does not fully confirm that our answer of $k \gt 7$ is correct since we only checked one of many, many possible $k$ values.

### Example 8

!!! info ""

    Determine any values of $m$ such that the relations $y=mx-12$ and $y=3x^2+8x$ have exactly one point of intersection.

??? success "Solution"

    Consider the system of equations

    $$
    \begin{align*} y&=mx-12 \tag{1} \\ y &= 3x^2 +8x \tag{2} \end{align*}
    $$

    **Step 1: Substitute and simplify**

    Substitute equation $(2)$ into equation $(1)$ and simplify so that one side equals $0$. Note how the two $x$ terms can be combined.

    $\begin{aligned} 3x^2+8x &= mx-12 \\ 3x^2 + 8x -mx + 12 &= 0 \\ 3x^2 + (8-m)x+12 &=0 \end{aligned}$

    The relations will have exactly one point of intersection if this equation has one real solution.

    **Step 2: Find an expression for the discriminant**

    Evaluate the discriminant with $a=3$, $b=8-m$ and $c=12$. The result will be an expression involving the variable $m$. This expression can be expanded and simplified.

    $\begin{aligned} b^2-4ac &= (8-m)^2-4(3)(12) \\ &= 64 - 16 m + m^2 - 144 \\ &= m^2 -16 m - 80 \end{aligned}$

    **Step 3: Set the discriminant equal to $0$ and solve**

    The equation $0=3x^2+(8-m)x +12$ will have one real solution (and the relations will have exactly one point of intersection) if the discriminant equals $0$.

    Setting the discriminant equal to $0$ gives the equation $m^2-16m-80=0$.

    It is possible to factor this equation as $(m-20)(m+4) = 0$.

    The solutions are $m=20$ or $m=-4$.

    Therefore, if $m=20$ or $m=-4$, the relations $y=mx-12$ and $y=3x^2+8x$ have exactly one point of intersection.

    **Check the Solutions by Graphing:**

    If $m=20$, the relations are $y=20x-12$ and $y=3x^2+8x$.

    Here are the graphs of these relations:

    ![](../../../assets/cemc/quadratic-relations/6d37bbb2-Example8-1.svg)

    From the graphs, we can see that the relations intersect exactly once, at $(2, 28)$.

    If $m=-4$, the relations are $y=-4x-12$ and $y=3x^2+8x$.

    Here are the graphs of these relations:

    ![](../../../assets/cemc/quadratic-relations/e0235703-Example8-2.svg)

    From the graphs, we can see that the relations intersect exactly once, at $(-2, -4)$.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A linear relation and a quadratic relation can intersect $0$, $1$, or $2$ times.

    -   It is possible to determine points of intersection graphically by plotting the relations and seeing if and where they intersect.

    -   We can determine the points of intersection algebraically by:

        <!-- -->

        1.  Substituting the equation of one relation into the other or eliminating $y$ by subtracting.
        2.  Rearranging the resulting equation so that it is in the form $ax^2+bx+c=0$.
        3.  Solving this equation for $x$ by factoring or using the quadratic formula.
        4.  Determining the $y$-coordinates by substituting the $x$-coordinates into either the linear or quadratic relation.

    -   Points of intersection can be verified by performing $LS, RS$ checks. Check that each point of intersection satisfies each relation.

    -   It is also possible to determine the number of points of intersection of a linear relation and a quadratic relation:

        <!-- -->

        1.  Substitute the equation of one relation into the other or eliminate $y$ by subtracting.

        2.  Rearrange the resulting equation so that it is in the form $ax^2+bx+c=0$.

        3.  Evaluate the discriminant, $b^2-4ac$

            <!-- -->

            -   If $b^2-4ac \gt 0$, there are two points of intersection.
            -   If $b^2-4ac=0$, there is one point of intersection.
            -   If $b^2-4ac \lt 0$, there are no points of intersection.

### Take It With You

How many times would each of these pairs of relations intersect?

<!-- -->

a.  Two quadratic relations
b.  A linear relation and a circle
c.  A quadratic relation and a circle

See if you can draw a rough sketch of each of the cases. (e.g., What does it look like if a line and a circle intersect once?)

## Explore This 1

### Explore This 1

#### This review item is taken from* The Number of Intersection Points.

<div class="applet" style="aspect-ratio: 780 / 580"><iframe src="https://www.geogebra.org/material/iframe/id/mfpvbxe7/width/780/height/580/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/mfpvbxe7)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/mfpvbxe7](https://ggbm.at/mfpvbxe7)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The Number of Intersection Points.

<div class="applet" style="aspect-ratio: 890 / 700"><iframe src="https://www.geogebra.org/material/iframe/id/g75jku5d/width/890/height/700/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/g75jku5d)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/g75jku5d](https://ggbm.at/g75jku5d)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Finding Points of Intersection Algebraically.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Determining How Many Times a Linear Relation and a Quadratic Relation Intersect.

## Exercises

1.  Is $(7, -64)$ one of the points of intersection of the relations $y=x^2-11x-36$ and $y=-12x+36$. Justify your answer.

2.  Determine the point(s) of intersection of each pair of relations algebraically.

    <!-- -->

    a.  $y=5x-20$ and $y=x^2-5x+5$
    b.  $y=x^2+7x+100$ and $10x+y=30$

3.  Without graphing, determine how many times each pair of relations intersects.

    <!-- -->

    a.  $y=-3x-6$ and $y=2x^2-7x$
    b.  $y=4x^2+20x+29$ and $8x+y+20=0$

4.  A skydiver begins by free-falling, and then uses a parachute to float the rest of the way to the ground. The relationship between the skydiver's height while free-falling (in m above the ground), $t$ seconds after jumping, is given by $h=-1.7t^2+3050$. The relationship between the the skydiver's height while using the parachute (in m above the ground), $t$ seconds after jumping, is given by $h=-5t+1650$. When did the skydiver pull her parachute, and how high above the ground was she when she did this?

5.  Determine a value of $c$ in $y=3x^2+8x+c$ such that the line $y=2x-1$ will intersect with the quadratic relation at:

    <!-- -->

    a.  exactly one point
    b.  two points
    c.  no point

6.  Determine the equation of the line(s) that intersect the quadratic relation $y=-2x^2+6x-3$ **exactly once** if:

    <!-- -->

    a.  the slope of the line is $-6$.
    b.  the $y$-intercept of the line is $5$.

7.  Determine the points of intersection of the two quadratic relations $y=x^2+2x-8$ and $y=-4(x+2)(x-4)$ algebraically. Round answers to two decimal places.

8.  The parabola $y=-\dfrac14(x-3)^2+12$ is intersected by the lines $y=2x+9$ and $y=-\dfrac12x+\dfrac32$. Calculate the area of the figure formed by the line segments joining these points of intersection.

9.  There are exactly two lines that pass through $(1, -3)$ that are also tangent to the parabola $y=x^2$. Determine the equations of these lines and their points of tangency with $y=x^2$.

10. The line $y=x$ is tangent to a family of parabolas $y=x^2+bx+c$ at the points $(0, 0)$, $(1, 1)$, $(2, 2)$, $(3, 3)$, and so on.

    ![The four parabolas are labelled Parabola 1 through 4, where parabola 1 passes through point (0, 0) and Parabola 4 passes through the point (3, 3).](../../../assets/cemc/quadratic-relations/85a9e28f-Q10-1.svg)

    <!-- -->

    a.  Find the equation of the first four parabolas (i.e., with points of tangency at $(0, 0)$, $(1, 1)$, $(2, 2)$, and $(3, 3)$).
    b.  Use your equations from part a) to predict the equation of the parabola $y=x^2+bx+c$ such that $y=x$ is tangent to the parabola at $(4, 4)$. Confirm your result with graphing technology.

??? success "Answers"

    1.  No\. It does not satisfy $y=-12x+36$.

    2.  <!-- -->

        a.  $(5, 5)$
        b.  $(-10, 130)$ and $(-7, 100)$

    3.  <!-- -->

        a.  No intersections
        b.  Exactly once

    4.  After approximately $30.2$ seconds, when she is approximately $1499$ m above the ground.

    5.  <!-- -->

        a.  $c=2$
        b.  Any value of $c$ such that $c \lt 2$
        c.  Any value of $c$ such that $c \gt 2$

    6.  <!-- -->

        a.  $y=-6x+15$
        b.  $y=14x+5$ and $y=-2x+5$

    7.  Approximately $(-2.29, -7.33)$ and $(3.49, 11.17)$

    8.  $70$ square units

    9.  $y=-2x-1$ is tangent to $y=x^2$ at $(-1, 1)$

        $y=6x-9$ is tangent to $y=x^2$ at $(3, 9)$

    10. <!-- -->

        a.  &nbsp;

            | Point Where $y=x$ is tangent to $y=x^2+bx+c$ | Relation of the Form$y=x^2+bx+c$ |
            | --- | --- |
            | $(0, 0)$ | $y=x^2+x$ |
            | $(1, 1)$ | $y=x^2-x+1$ |
            | $(2, 2)$ | $y=x^2-3x+4$ |
            | $(3, 3)$ | $y=x^2-5x+9$ |

        b.  $y=x^2-7x+16$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Consider the system of equations

            $$
            \begin{align*} y&=5x-20 \tag{1} \\ y &= x^2-5x+5 \tag{2} \end{align*}
            $$

            Substitute Equation $(2)$ into Equation $(1)$ and solve for $x$:

            $\begin{aligned} x^2-5x+5 &= 5x-20 \\ x^2-10x+25 &= 0\\ (x-5)^2&=0 \\ x&= 5 \end{aligned}$

            To find the $y$-coordinate, substitute $x=5$ into Equation $(1)$ or $(2)$. Here we substitute into Equation $(1)$:

            $\begin{aligned}y &= 5(5)-20 \\ &= 5\end{aligned}$

            Therefore, the point of intersection is $(5, 5)$.

        b.  Consider the system of equations:

            $$
            \begin{align*} y&=x^2+7x+100 \tag{1} \\ 10x+y &= 30 \tag{2} \end{align*}
            $$

            Substitute Equation $(1)$ into Equation $(2)$ and solve for $x$:

            $\begin{aligned} 10x+x^2+7x+100&=30 \\ x^2+17x+70 &=0 \\ (x+10)(x+7) &= 0 \\ \end{aligned}$

            Thus, $x=-10$ or $x=-7$

            Substitute into Equation $(1)$ to find the $y$-coordinates:

            <!-- -->

            -   When $x=-10$,

                $$
                \begin{align*} y &= (-10)^2+7(-10)+100 \\ &= 130 \end{align*}
                $$

            -   When $x=-7$,

                $$
                \begin{align*} y &= (-7)^2+7(-7)+100 \\ &= 100 \end{align*}
                $$

            Therefore, the points of intersection are $(-10, 130)$ and $(-7, 100)$.

    3.  There is no solution provided for this question.

    4.  The time and height above the ground when the skydiver pulls her parachute are represented by the coordinates of the point of intersection of the relations:

        $$
        \begin{align*} h&=-1.7t^2+3050 \tag{1} \\ h &= -5t+1650 \tag{2}\end{align*}
        $$

        Substitute Equation $(1)$ into Equation $(2)$ and simplify:

        $\begin{aligned} -1.7t^2+3050 &= -5t+1650 \\ -1.7t^2+5t+1400 &= 0 \\ 1.7t^2-5t-1400 &= 0\end{aligned}$

        This can be solved using the quadratic formula with $a=1.7$, $b=-5$, and $c=-1400$:

        $\begin{aligned}t &= \dfrac{5 \pm \sqrt{(-5)^2-4(1.7)(-1400)}}{2(1.7) } \\ &= \dfrac{5 \pm \sqrt{9545}}{3.4}\end{aligned}$

        Thus, $t =30.205 \ldots$ or $t=-27.264\ldots$.

        Since $t$ can't be negative, use $t=30.205\ldots$ only. Substitute into Equation $(2)$ to find $h$.

        $\begin{aligned} h &= -5(30.205 \ldots)+1650 \\ &= 1498.97 \ldots \end{aligned}$

        Therefore, the skydiver pulls her parachute after approximately $30.2$ seconds, when she is at a height of approximately $1499$ m above the ground.

        (Note: a graph of this situation can be used to confirm our findings.)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The equation of the line will be of the form $y=-6x+k$, where $k$ is the $y$-intercept.

            The two relations are:

            $$
            \begin{align*} y&= -2x^2+6x-3 \tag{1} \\ y &= -6x+k \tag{2} \\ \end{align*}
            $$

            Substitute Equation $(1)$ into Equation $(2)$ and simplify:

            $\begin{aligned} -2x^2+6x-3 &= -6x+k \\ -2x^2+12x-3-k &= 0 \end{aligned}$

            This is a quadratic equation in $x$ with $a=-2$, $b=12$, and $c=-3-k$.

            The relations will have exactly one point of intersection if this equation has exactly one real solution. This will happen if $b^2-4ac=0$, or if $12^2-4(-2)(-3-k) =0$.

            Solve for $k$:

            $\begin{aligned} 12^2-4(-2)(-3-k) &=0 \\ 144+8(-3-k) &= 0 \\ 144-24-8k &= 0 \\ 120 &= 8k \\ k &= 15\\\end{aligned}$

            Therefore, $y=-6x+15$ has a slope of $-6$ and intersects $y=-2x^2+6x-3$ exactly once.

        b.  The equation of the line will be in the form $y=mx+5$, where $m$ is the slope.

            So the two relations are:

            $$
            \begin{align*} y&= -2x^2+6x-3 \tag{1} \\ y &= mx+5 \tag{2} \\ \end{align*}
            $$

            Substitute Equation $(1)$ into Equation $(2)$ and simplify:

            $\begin{aligned} -2x^2+6x-3 &= mx+5 \\ -2x^2+(6-m)x-8 &= 0 \\ 2x^2+(m-6)x+8 &=0 \end{aligned}$

            This is a quadratic equation in $x$ with $a=2$, $b=m-6$, and $c=8$.

            The relations will have exactly one point of intersection if this equation has exactly one real solution. This will happen if $b^2-4ac=0$, or if $(m-6)^2-4(2)(8) =0$.

            Solve for $m$:

            $\begin{aligned} (m-6)^2-4(2)(8) &=0 \\ (m-6)^2-64 &= 0 \\ (m-6)^2 &= 64 \\ m-6 &= \pm 8\end{aligned}$

            Thus, $m=14$ or $m=-2$.

            Therefore, the lines $y=14x+5$ and $y=-2x+5$ both have a $y$-intercept of $5$ and intersect $y=-2x^2+6x-3$ exactly once.

    7.  There is no solution provided for this question.

    8.  **Part 1: Find the points of intersection between $y=-\dfrac14(x-3)^2+12$ and $y=2x+9$**

        $$
        \begin{align*} y&=-\dfrac14(x-3)^2+12 \tag{1} \\ y &= 2x+9 \tag{2}\end{align*}
        $$

        Substitute Equation $(1)$ into Equation$(2)$ and solve for $x$:

        $\begin{aligned} -\dfrac14(x-3)^2+12 &= 2x+9 \\ -\dfrac14(x^2-6x+9)+12 &= 2x +9 \\ x^2-6x+9-48&=-8x-36 \\ x^2+2x-3 &= 0 \\ (x+3)(x-1)&= 0\end{aligned}$

        Thus, $x=-3$ or $x=1$.

        Substitute into Equation $(2)$ to find the $y$-coordinates:

        <!-- -->

        -   When $x=-3$,

            $$
            \begin{align*} y &= 2(-3)+9 \\ &= 3 \end{align*}
            $$

        -   When $x=1$,

            $$
            \begin{align*} y &= 2(1)+9 \\ &= 11 \end{align*}
            $$

        Therefore, the points of intersection are $(-3, 3)$ and $(1, 11)$.

        **Part 2: Find the points of intersection between $y=-\dfrac14(x-3)^2+12$ and $y=-\dfrac12x+\dfrac32$**

        $$
        \begin{align*} y&=-\dfrac14(x-3)^2+12 \tag{1} \\ y &= -\dfrac12x+\dfrac32 \tag{3} \end{align*}
        $$

        Substitute Equation $(1)$ into Equation $(3)$ and solve for $x$:

        $\begin{aligned} -\dfrac14(x-3)^2+12 &=-\dfrac12x+\dfrac32 \\ -\dfrac14(x^2-6x+9)+12 &= -\dfrac12x+\dfrac32 \\ x^2-6x+9-48&=2x-6 \\ x^2-8x-33 &= 0 \\ (x+3)(x-11)&= 0 \end{aligned}$

        Thus, $x=-3$ or $x=11$.

        Substitute into Equation $(3)$ to find the $y$-coordinates:

        <!-- -->

        -   When $x=-3$,

            $$
            \begin{align*} y &= -\dfrac12(-3)+\dfrac32 \\ &= \dfrac32 + \dfrac32 \\ &= 3 \end{align*}
            $$

        -   When $x=11$,

            $$
            \begin{align*} y &= -\dfrac12(11)+\dfrac32 \\ &= -\dfrac{11}2 + \dfrac32 \\ &= -4 \end{align*}
            $$

        Therefore, the points of intersection are $(-3, 3)$ and $(11, -4)$.

        **Part 3: Find the Area of the Triangle**

        There are only three distinct points of intersection between the two lines and the parabola: $A(-3, 3)$, $B(1, 11)$, and $C(11, -4)$.

        These three points form a triangle when joined by line segments.

        ![](../../../assets/cemc/quadratic-relations/828e6d11-Q8.svg)

        $\triangle ABC$ looks like a right triangle, and we can verify that this is the case by checking slopes. \
        The slope of $AB$ is the slope of $y=2x+9$, which is $2$.\
        The slope of $AC$ is the slope of $y=-\dfrac12x+\dfrac32$, which is $-\dfrac12$.

        Since the two slopes are negative reciprocals, $AB$ is perpendicular to $AC$.

        This means that $\triangle ABC$ is a right triangle, and we can calculate the area of the triangle using $AB$ as the base and $AC$ as the height (or vice-versa).

        **Length of $AB$**

        $\begin{aligned} d_{AB}&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2} \\ &= \sqrt{(1-(-3))^2+(11-3)^2} \\ &= \sqrt{4^2+8^2} \\ &= \sqrt{80} \end{aligned}$

        **Length of** $AC$

        $\begin{aligned} d_{AC}&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2} \\ &= \sqrt{(11-(-3))^2+(-4-3)^2} \\ &= \sqrt{14^2+(-7)^2} \\ &= \sqrt{245} \end{aligned}$

        **Area of $\triangle ABC$**

        $\begin{aligned}A&= \dfrac12bh \\ &= \dfrac12({\sqrt{80}})(\sqrt{245}) \\ &= \dfrac12(\sqrt{19~600}) \\ &= \dfrac12(140) \\ &= 70\end{aligned}$

        Therefore, the area of the triangle is $70$ square units.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  If $y=x$ is tangent to $y=x^2+bx+c$, then the relations intersect exactly once and the equation $x^2+bx+c=x$ only has one solution.

            This equation can be simplified to $x^2+(b-1)x+c=0$.

            It will only have one solution if the discriminant, $(b-1)^2-4(1)(c)=0$, or if $(b-1)^2=4c$.

            We can use this property to find the equations of the required relations.

            **Relation 1: The parabola with tangent $y=x$ at $(0, 0)$**

            $(0, 0)$ must lie on the parabola, so substitute these coordinates into $y=x^2+bx+c$.

            We find that $0=0^2+b(0)+c$, or $c=0$.

            The parabola will intersect with $y=x$ exactly once if $(b-1)^2=4c$.

            In this case, that means that

            $$
            \begin{align*} (b-1)^2&=4(0) \\ (b-1)^2 &= 0 \\ b&= 1 \end{align*}
            $$

            Therefore, $y=x$ is tangent to $y=x^2+x$ at $(0, 0)$.

            **Relation 2: The parabola with tangent $y=x$ at $(1, 1)$**

            $(1, 1)$ must lie on the parabola, so substitute these coordinates into $y=x^2+bx+c$.

            We find that

            $\begin{aligned} 1&=1^2+b(1)+c \\ 0 &= b+ c \\ c &= -b \end{aligned}$

            The parabola will intersect with $y=x$ exactly once if $(b-1)^2=4c$.

            In this case, that means that

            $\begin{aligned} (b-1)^2&=4(-b) \\ b^2-2b+1 &= -4b \\ b^2+2b+1&= 0 \\ (b+1)^2 &= 0 \\ b&= -1 \end{aligned}$

            $c=-b$, so $c=1$.

            Therefore, $y=x$ is tangent to $y=x^2-x+1$ at $(1, 1)$.

            **Relation 3: The parabola with tangent $y=x$ at $(2, 2)$.**

            $(2, 2)$ must lie on the parabola, so substitute these coordinates into $y=x^2+bx+c$.

            We find that

            $$
            \begin{align*} 2&=2^2+b(2)+c \\ -2 &= 2b+ c \\ c &= -2b -2 \end{align*}
            $$

            The parabola will intersect with $y=x$ exactly once if $(b-1)^2=4c$.

            In this case, that means that

            $\begin{aligned} (b-1)^2&=4(-2b-2) \\ b^2-2b+1 &= -8b-8 \\ b^2+6b+9&= 0 \\ (b+3)^2 &= 0 \\ b&= -3 \end{aligned}$

            $c=-2b-2$, so $c=-2(-3)-2=4$.

            Therefore, $y=x$ is tangent to $y=x^2-3x+4$ at $(2, 2)$.

            **Relation 4: The parabola with tangent $y=x$ at $(3, 3)$.**

            $(3, 3)$ must lie on the parabola, so substitute these coordinates into $y=x^2+bx+c$.

            We find that

            $$
            \begin{align*} 3&=3^2+b(3)+c \\ 3 &=9 + 3b+ c \\ c &= -3b -6 \end{align*}
            $$

            The parabola will intersect with $y=x$ exactly once if $(b-1)^2=4c$.

            In this case, that means that

            $$
            \begin{align*} (b-1)^2&=4(-3b-6) \\ b^2-2b+1 &= -12b-24 \\ b^2+10b+25&= 0 \\ (b+5)^2 &= 0 \\ b&= -5 \end{align*}
            $$

            $c=-3b-6$, so $c=-3(-5)-6=9$.

            Therefore, $y=x$ is tangent to $y=x^2-5x+9$ at $(3, 3)$.

            **Summary of Results**

            | Point where $y=x$ is tangent to $y=x^2+bx+c$ | Relation of the Form $y=x^2+bx+c$ |
            | --- | --- |
            | $(0, 0)$ | $y=x^2+x$ |
            | $(1, 1)$ | $y=x^2-x+1$ |
            | $(2, 2)$ | $y=x^2-3x+4$ |
            | $(3, 3)$ | $y=x^2-5x+9$ |

        b.  In the summary table in part a), you may notice this pattern:

            <!-- -->

            -   $b$, the coefficient of $x$, decreases by $2$ each time the coordinates increase by $1$.
            -   The constant, $c$, is equal to the square of the coordinates.

            If this pattern continues, $y=x$ should be tangent to the parabola **$y=x^2-7x+16$** at the point $(4, 4)$.

            This can be verified using graphing technology.

            ![](../../../assets/cemc/quadratic-relations/617c1aa6-Q10-2.svg)

            Since $y=x$ and **$y=x^2-7x+16$** intersect exactly once, at $(4, 4)$, $y=x$ is, in fact, tangent to $y=x^2-7x+16$ at $(4, 4)$.

            **Note:** In general, the line $y=x$ is tangent to the parabola $y=x^2+bx+c$ at $(k, k)$ if $b=-(2k-1)$ and $c=k^2$. That is, $y=x$ is tangent to $y=x^2-(2k-1)x+k^2$ at $(k, k)$.
