---
title: "Coordinates"
source: "https://courseware.cemc.uwaterloo.ca/40/127/assignments/1067"
course: "Problem Solving and Mathematical Discovery"
---

# Coordinates

## Written solution — Problem 144

!!! info ""

    **Problem 144**

    A line with slope $1$ passes through point $P$ on the negative $x$-axis and intersects the parabola $y=x^2$ at points $Q$ and $R$, as shown. If $PQ=QR$, what is the $y$-intercept of $PR$?

    ![Point Q lies in the fourth quadrant and point R lies in the first quadrant.](../../../assets/cemc/problem-solving/e2e92b83-problem144.svg)

??? success "Solution"

    Suppose that the $y$-intercept of $PR$ is $b$ with $b\gt 0$.

    Since $PR$ has slope $1$, then $PR$ has $x$-intercept $-b$, so the coordinates of $P$ are $(-b,0)$.

    Since $P$, $Q$ and $R$ lie on a line with $PQ = QR$, then the horizontal distance from $P$ to $Q$ equals the horizontal distance to $Q$ to $R$. In other words, the difference between the $x$-coordinates of $Q$ and $P$ equals that of $R$ and $Q$.

    Since $PR$ has slope $1$ and $y$-intercept $b$, it has equation $y=x+b$.

    We can determine the $x$-coordinates of $Q$ and $R$ by determining the points of intersection of $y=x^2$ and $y=x+b$, which we get by solving

    $$
    \begin{align*} x^2 & = & x+b \\ x^2 - x - b & = & 0 \\ x & = & \frac{1\pm\sqrt{1-4(1)(-b)}}{2} \qquad \text{(by the quadratic formula)}\\ x & = & \frac{1\pm\sqrt{1+4b}}{2} \end{align*}
    $$

    From the diagram, the $x$-coordinate of $Q$ is $\displaystyle\frac{1-\sqrt{1+4b}}{2}$ and the $x$-coordinate of $R$ is $\displaystyle\frac{1+\sqrt{1+4b}}{2}$.

    From the given information,

    $$
    \begin{align*} \frac{1-\sqrt{1+4b}}{2} - (-b) & = & \frac{1+\sqrt{1+4b}}{2} - \frac{1-\sqrt{1+4b}}{2} \\ \frac{1-\sqrt{1+4b}}{2} + b & = & \sqrt{1+4b} \\ 1 - \sqrt{1+4b}+2b & = & 2\sqrt{1+4b} \\ 1+2b & = & 3\sqrt{1+4b} \\ (1+2b)^2 & = & (3 \sqrt{1+4b})^2 \\ 1+4b+4b^2 & = & 9(1+4b) \\ 4b^2 - 32b - 8 & = & 0 \\ b^2 - 8b - 2 & = & 0 \\ b & = & \frac{8\pm \sqrt{8^2-4(1)(-2)}}{2} \\ b & = & \frac{8 \pm \sqrt{72}}{2} \\ b & = & 4 \pm 3\sqrt{2} \end{align*}
    $$

    Since $b\gt 0$, then $b= 4+3\sqrt{2}$. $\square$

Coordinate geometry is one of the early types of geometry that we all learn: equations of lines, equations of parabolas, and so on.

Coordinates can be useful in geometry, particularly if you have reasonable to strong algebraic skills.

While we won't look at any here, in some problems, adding coordinates to an otherwise “grid-free” problem can be really helpful.

Let's look at some problems.

!!! info ""

    **Problem 143**

    ![Figure OPQRST with O at point (0,0); P at point (0, 6); Q at point (6, 6); R at point (6, 2); S at point (12, 2); and T at point (12, 0).](../../../assets/cemc/problem-solving/4edbfd9b-problem143-1.svg)

    In the diagram, two straight lines are to be drawn through $O(0,0)$ so that the lines divide the figure $OPQRST$ into three pieces of equal area. What are the slopes of these lines?

## Thinking through the problem

Can you visualize this? Visualization can be really helpful.

Imagine a vertical line through $O$.

![](../../../assets/cemc/problem-solving/24f6bce4-problem143-a.png)

In this position, there is zero area to its left. Rotate this line slowly clockwise. If we let it go until it is horizontal, there will eventually be no area below it.

Somewhere between these two extremes there will be an instant when the line has $\frac{1}{3}$ of the area on one side and $\frac{2}{3}$ on the other side.

![Note the line crosses through the origin and the line PQ.](../../../assets/cemc/problem-solving/7d9591f2-problem143-b.png)

Leave this line in this position and start a second line right there and start to rotate it.

![](../../../assets/cemc/problem-solving/9a520478-problem143-c.png)

## Narrated solution

Our strategy will be to find the area of the whole shape, use some relatively easy calculations to make a rough guess where the lines will cross the boundary of the shape, and then find the exact locations.

We extend $QR$ downwards to meet the $x$-axis at the point $U~(6,0)$. The area of the whole figure is now divided into the area of the square, $OPQU$, and the area of a rectangle, $RSTU$.

![](../../../assets/cemc/problem-solving/d7593dfe-problem143-2.svg)

Square $OPQU$ has area $36$ since it has side length $6$.

Rectangle $RSTU$ has area $12$ since it has width $6$ and height $2$.

Thus, the area of $OPQRST$ is $36+12=48$.

Since we want three pieces of equal area, the area of each piece should be $16$

**Find slope of the first line**

Let $V$ be the first point clockwise from $P$ so that line through $O$ and $V$ cuts off an area of $16$.

Since the area of $\triangle OPQ$ is $18$ (this is half of the area of the square) then $V$ is to the left of $Q$ on $PQ$.

![](../../../assets/cemc/problem-solving/c238e680-problem143-3.svg)

Thus, $V$ has coordinates $(v,6)$ for some number $v$.

$\triangle OPV$ then has base $OP=6$ (it's a vertical base) and height $PV=v$ (it's a horizontal height).

Since the area of $\triangle OPV$ is $16$, then

$$
\begin{align*} \frac{1}{2}(6)(v) & = 16 \\ v & = \frac{16}{3} \end{align*}
$$

Thus, the slope of $OV$ is $\dfrac{\text{rise}}{\text{run}} = \dfrac{6}{\frac{16}{3}} = \dfrac{9}{8}$.

**Find slope of the second line**

Let $W$ be the first point on the perimeter measured clockwise from $V$ so that the line through $O$ and $W$ cuts off an area of $16$ below it. Can we get an idea of the rough location of $W$?

Well the area of $\triangle OTS$ is

$$
\begin{align*} \frac{1}{2}(OT)(TS)&=\frac{1}{2}(12)(2)\\&=12\\ &\lt \frac{1}{3} \times \text{Area of } OPQRST \end{align*}
$$

The area of trapezoid $ORST$ is

$$
\begin{align*} \frac{1}{2}(RS+OT)(ST)&=\frac{1}{2}(6+12)(2)\\&=18\\ &\gt \frac{1}{3} \times \text{Area of } OPQRST \end{align*}
$$

Thus, $W$ lies on $RS$.

![](../../../assets/cemc/problem-solving/303f317f-problem143-4.svg)

Suppose that $W$ has coordinates $(w,2)$ for some number $w$.

We want the area of trapezoid $WSTO$ to be $16$.

Therefore,

$$
\begin{align*} \tfrac{1}{2}(WS+OT)(ST) & = 16 \\ \tfrac{1}{2}(12-w+12)(2) & = 16 \\ 24 - w & = 16\\ w & = 8 \end{align*}
$$

Thus, the coordinates of $W$ are $(8,2)$, and so the slope of $OW$ is $\dfrac{2}{8}=\dfrac{1}{4}$.

Therefore, the slopes of the lines that we were after are $\dfrac{9}{8}$ and $\dfrac{1}{4}$. $\square$

What were the key ideas here? Slopes; areas of triangles, rectangles, and trapezoids; and a healthy dose of estimation.

!!! info ""

    **Problem 144**

    A line with slope $1$ passes through point $P$ on the negative $x$-axis and intersects the parabola $y=x^2$ at points $Q$ and $R$, as shown.

    ![Point Q lies in the fourth quadrant and point R lies in the first quadrant.](../../../assets/cemc/problem-solving/e2e92b83-problem144.svg)

    If $PQ=QR$, what is the $y$-intercept of $PR$?

This problem is really an algebra problem disguised as a problem in coordinates, but also is asking a geometry problem that one could imagine asking.

## Strategy

Given that we've got a line with slope $1$ and we want to know its $y$-intercept, writing down an equation for this line will make good sense. How are we going to handle $PQ=QR$ algebraically? This has the potential to be really messy. However, there is a very clever shortcut that I'll show you shortly. Let's get things set up first.

## Narrated solution

Suppose that the $y$-intercept of $PR$ is $b$ with $b\gt 0$.

Since $PR$ has slope $1$ and $y$-intercept $b$, it has equation $y=x+b$.

Since $PR$ has slope $1$, then $PR$ has $x$-intercept $-b$, so the coordinates of $P$ are $(-b,0)$. Can you see why? This line must cut off a right-angled isosceles triangle.

Points $Q$ and $R$ are the points of intersection between the line and the parabola. We determine the $x$-coordinates of $Q$ and $R$.

To do this, we equate values of $y$ to get the following equivalent equations to which we apply the quadratic formula.

$$
\begin{align*} x^2 & = x+b \\ x^2 - x - b & = 0 \\ x & = \frac{1\pm\sqrt{1-4(1)(-b)}}{2} \\ & = \frac{1\pm\sqrt{1+4b}}{2} \end{align*}
$$

From the diagram, we know that the $x$-coordinate of $Q$ is $\dfrac{1-\sqrt{1+4b}}{2}$ and the $x$-coordinate of $R$ is $\dfrac{1+\sqrt{1+4b}}{2}$ since $Q$ is to the left of $R$.

In theory, to come up with an equation involving b that comes from $PQ=QR$, we need to find the $y$-coordinates of $Q$ and $R$ and then use a formula for the distance between two points. This is going to get very complicated. Is there a simpler way?

Yes\. Since $P$, $Q$, and $R$ lie on a line with $PQ = QR$, then the horizontal distance from $P$ to $Q$ equals the horizontal distance to $Q$ to $R$.

In other words, the difference between the $x$-coordinates of $Q$ and $P$ equals that of $R$ and $Q$.

From the given information,

$$
\frac{1-\sqrt{1+4b}}{2} - (-b) = \frac{1+\sqrt{1+4b}}{2} - \frac{1-\sqrt{1+4b}}{2}
$$

Doing some simplification and rearranging, and then squaring both sides, and then doing some more simplification and rearranging and using the quadratic formula, we obtain

$$
\begin{align*} \frac{1-\sqrt{1+4b}}{2} + b & = \sqrt{1+4b} \\ 1 - \sqrt{1+4b}+2b & = 2\sqrt{1+4b} \\ 1+2b & = 3\sqrt{1+4b} \\ (1+2b)^2 & = (3 \sqrt{1+4b})^2 \\ 1+4b+4b^2 & = 9(1+4b) \\ 4b^2 - 32b - 8 & = 0 \\ b^2 - 8b - 2 & = 0 \\ b & = \frac{8\pm \sqrt{8^2-4(1)(-2)}}{2} \\ b&= \frac{8 \pm \sqrt{72}}{2} \\ b & = 4 \pm 3\sqrt{2} \end{align*}
$$

Since $b\gt 0$, then $b= 4+3\sqrt{2}$. $\square$

This problem originally appeared on a CEMC contest, and was a multiple choice problem. In the problem it was in fact possible to determine which of the given answers was correct using a carefully drawn scale diagram. This is a peril of multiple choice problems.

What were the key ideas here? Introducing a variable for our unknown, use algebra, and then look at the difference in $x$-coordinates, instead of the full on distance between the points.

## Written solution

See the side navigation for a formal written solution to Problem 144.

!!! info ""

    **Problem 145**

    Point $P$ is on the $y$-axis with $y$-coordinate greater than $0$ and less than $100$. A circle is drawn through $P$, $Q(4,4)$, and $O(0,0)$. How many possible positions for $P$ are there so that the radius of this circle is an integer?

Our last problem in the coordinates section is much more involved. It involves some geometric knowledge, some algebraic skills, some number theory, and lots (and lots) of care.

## Thinking through the problem

When a circle passes through three points, it is called the circumcircle of the triangle formed by these points. Finding the centre of the circle (the circumcircle) is a good exercise in co-ordinate geometry as we'll see.

Our really high level strategy:

<!-- -->

-   Specify the coordinates of $P$
-   Find the radius of the circle in terms of the unknown coordinate of $P$
-   Look at the integer condition

## Narrated solution

Suppose that $P$ has coordinates $P~(0,2a)$ for some real number $a$.

![](../../../assets/cemc/problem-solving/268dc43a-problem145-1.svg)

Why $2a$ and not $a$? Often when doing problems that involve midpoints, which will involve taking averages, having an extra factor of $2$ doesn't hurt.

Since $P$ has $y$-coordinate greater than $0$ and less than $100$, then $0 \lt 2a\lt 100$ or $0\lt a \lt 50$.

Let's **determine an expression for the radius of the circle in terms of $a$**, and then determine how many values of $a$ give an integer radius.

Let $C$ be the centre of the circle through $O$, $P$, and $Q$. We determine the desired expression by first finding the coordinates of the centre, labeled $C$, of this circle in terms of $a$ and then calculating the distance from $C$ to one of the points $O$, $P$, or $Q$.

If a circle passes through the three vertices, $O$, $P$, or $Q$ of a triangle, then its centre is the point of intersection of the perpendicular bisectors of the sides of $OP$, $OQ$, and $PQ$ of the triangle.

Which segments are easier to manage?

We determine the centre of the circle by find the point of intersection of the perpendicular bisectors of $OP$ and $OQ$. We could use $PQ$ instead, but this would be more complicated algebraically.

Since $O$ has coordinates $(0,0)$ and $P$ has coordinates $(0,2a)$, then $OP$ is vertical, so its perpendicular bisector is horizontal.

The midpoint of $OP$ is $\left(\frac{1}{2}(0+0),\frac{1}{2}(0+2a)\right) = (0,a)$.

Therefore, the perpendicular bisector of $OP$ is the horizontal line through $(0, a)$, and so has equation $y=a$.

Since $O$ has coordinates $(0,0)$ and $Q$ has coordinates $(4,4)$, then $OQ$ has slope $1$ ($\text{rise}=\text{run}$).

Therefore, a line perpendicular to $OQ$ has slope $-1$.

The midpoint of $OQ$ is $\left(\frac{1}{2}(0+4),\frac{1}{2}(0+4)\right)=(2,2)$.

Therefore, the perpendicular bisector of $OQ$ has slope $-1$ and passes through $(2,2)$, so has equation $y-2=(-1)(x-2)$ or $y=-x+4$.

![](../../../assets/cemc/problem-solving/abebe43a-problem145-3.svg)

The centre of the desired circle is thus the point of intersection of the lines with equations $y=a$ and $y=-x+4$.

We don't need to find the third perpendicular bisector, since it has to go through this common point.

The $y$-coordinate of this point is $a$ and the $x$-coordinate is obtained by solving $a=-x+4$, which gives $x=4-a$.

Therefore, the coordinates of $C$, the centre of the circle, are $(4-a,a)$.

Let the radius of the circle be $r$.

The radius, $r$, of the circle is the distance from $C$ to any of the three points $O$, $P$, and $Q$. It's easiest to find the distance from $O$to $C$, which is

$$
r = \sqrt{(4-a)^2+a^2} = \sqrt{a^2-8a+16+a^2} = \sqrt{2a^2-8a+16}
$$

We rewrite this by completing the square to give

$$
r = \sqrt{2(a^2-4a+8)} = \sqrt{2(a^2-4a+4+4)} = \sqrt{2((a-2)^2+4)} = \sqrt{2(a-2)^2 + 8}
$$

We don't have to do this, but it makes it a lot easier to handle.

Since $(a-2)^2\geq 0$ (we've seen squares being non-negative before) and $(a-2)^2=0$ only when $a=2$, then the minimum value of the expression under the square root, $2(a-2)^2+8$, is $8$ and this occurs when $a=2$. Thus, $r \geq \sqrt{8}$.

Now, the expression for $r$,$\sqrt{2(a-2)^2 + 8}$, is decreasing from $a=0$ to $a=2$ and then increasing from $a=2$ to $a=50$. Can you see why?

This is true because the expression under the square root is the equation of a parabola whose minimum is achieved when $a=2$.

When $a=0$, $r=\sqrt{2(a-2)^2+8} = \sqrt{2(-2)^2+8}=4$.

When $a=2$, $r=\sqrt{2(a-2)^2+8} = \sqrt{2(0)^2+8} = \sqrt{8} \approx 2.83$.

When $a=50$, $r=\sqrt{2(a-2)^2+8} = \sqrt{2(48)^2+8} = \sqrt{4616} \approx 67.94$.

Therefore, when $0 \lt a \leq 2$, we have $\sqrt{8} \leq r \lt 4$, and when $2 \leq a \lt 50$, we have $\sqrt{8} \leq r \lt \sqrt{4616}$.

Notice that the expression $r = \sqrt{2(a -2)^2+ 8}$ will take every real number value in each of these ranges because the expression under the square root represents the equation of a parabola, which is a smooth curve.

Between $\sqrt{8} \approx 2.83$ and $4$, there is one integer value (namely, $3$) which is achieved by the expression. (We do not count $4$ since it is an endpoint that is not included.)

Between $\sqrt{8} \approx 2.83$ and $\sqrt{4616} \approx 67.94$, there are $65$ integer values (namely, $3$ to $67$, inclusive) which are achieved by the expression.

Thus, in total, there are $1+65=66$ integer values achieved by the expression in the allowable range for $a$, so there are $66$ positions of $P$ for which the radius is an integer. $\square$

There's a really subtle point here at the end. There are $66$ positions for $P$. How many different values of $r$ are there? In fact, there are $65$ integer values for $r$, $3$ to $67$ inclusive, but we've hit one of them twice, namely $r=3$. There's lots going on in this problem.

What are the key ideas? Doing coordinate algebra carefully, using $2a$ instead of $a$ for a coordinate (can you see where this changed things), and making sure at the very end to answer the original problem that was asked.

This ends our section on coordinates.
