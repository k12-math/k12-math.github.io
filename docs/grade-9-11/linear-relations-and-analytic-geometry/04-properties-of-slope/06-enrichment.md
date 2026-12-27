---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/42/140/assignments/1121"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Enrichment

## Exercises

1.  *This is Problem 1c from the 1998 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Two perpendicular lines with $x$-intercepts of $-2$ and $8$ intersect at $(0,b)$. Determine all values of $b$.

2.  *This is Problem 2b from the 2004 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the diagram, line $A$ has equation $y=2x$. Line $B$ is obtained by reflecting the line $A$ in the $y$-axis. Line $C$ is perpendicular to line $B$. What is the slope of line $C$?

    ![](../../../assets/cemc/linear-relations-and-analytic-geometry/14395efe-Q2.svg)

3.  *This is Problem 1c from the 2009 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The point $(k,k)$ lies on the line segment $AB$ shown in the diagram. Determine the value of $k$.

    ![Point A (0, 4) is connected to point B (8, negative 4).](../../../assets/cemc/linear-relations-and-analytic-geometry/42168fa0-Q4.svg)

4.  *This is Problem 8 from the 2018 [Fermat Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    For what value of $k$ is the line through the points $(3,2k+1)$ and $(8,4k-5)$ parallel to the $x$-axis?

5.  *This is Problem B1ac from the 2015 [Canadian Senior Mathematics Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    The line $y=2x+4$ intersects the $y$-axis at $R$, as shown. A second line, parallel to the $y$-axis, is drawn through $P(p,0)$, with $p\gt0$. These two lines intersect at $Q$.

    ![Point R is above the y-axis.](../../../assets/cemc/linear-relations-and-analytic-geometry/082691aa-Q5.svg)

    <!-- -->

    a.  Determine the length of $OR$.

        (Note that $O$ is the origin $(0,0)$.)

    b.  If $p=8$, determine the area of $OPQR$.

??? success "Answers"

    1.  $b=\pm4$

    2.  The slope of line $C$ is $\dfrac{1}{2}$.

    3.  $k=2$

    4.  $k=3$

    5.  <!-- -->

        a.  The length of $OR$ is $4$ units.
        b.  The area of $OPQR$ is equal to $96$ square units.

??? success "Solutions"

    1.  If the lines are perpendicular, their slopes are negative reciprocals.

        ![A right triangle is created by the points (negative 2, 0), (0, b), and (8, 0). The right angle is at the point (0, b).](../../../assets/cemc/linear-relations-and-analytic-geometry/aa104dd4-Q1.svg)

        Thus, $\dfrac{b}{-8}\times\dfrac{b}{2}=-1$.

        $\begin{aligned}b^2&=16 \\b&=\pm4 \end{aligned}$

    2.  When Line $A$ with equation $y=2x$ is reflected in the $y$-axis, the resulting line (Line $B$) has equation $y=-2x$. (Reflecting a line in the $y$-axis changes the sign of the slope.)

        Since the slope of Line $B$ is $-2$ and Line $C$ is perpendicular to Line $B$, then the slope of Line $C$ is $\dfrac{1}{2}$ (the slopes of perpendicular lines are negative reciprocals).

    3.  **Approach 1**

        The given line segment joins $(0,4)$ to $(8,-4)$, so has slope $\dfrac{4-(-4)}{0-8}=\dfrac{8}{-8}=-1$.

        Since the $y$-intercept of the line segment is $4$, then the equation of the line passing through $A$ and $B$ is $y=-x+4$.

        Since the point $(k,k)$ lies on the line, then $k=-k+4$ or $2k=4$ and so $k=2$.

        **Approach 2**

        We label the point $(k,k)$ as $K$.

        Since $K$ lies on the line segment $AB$, then the slope of $AK$ equals the slope of $AB$.

        Line segment $AB$ joins $(0,4)$ to $(8,-4)$, so has slope $\dfrac{4-(-4)}{0-8}=\dfrac{8}{-8}=-1$.

        Line segment $AK$ joins $(0,4)$ to $(k,k)$, so has slope $\dfrac{k-4}{k-0}$.

        Therefore, $\dfrac{k-4}{k}=-1$ or $k-4=-k$ or $2k=4$ and so $k=2$.

    4.  **Approach 1**

        A line segment joining two points is parallel to the $x$-axis exactly when the $y$-coordinates of the two points are equal.

        Here, this means that $2k+1=4k-5$ and so $6=2k$ or $k=3$.

        **Approach 2**

        A line segment that is parallel to the $x$-axis will have a slope of $m=0$. Using $m=0$, the points $(3,2k+1)$, $(8,4k-5)$, and the slope formula, we can calculate $k$.

        $\begin{aligned} m&=\dfrac{\Delta y}{\Delta x}\\ 0&=\dfrac{4k-5-(2k+1)}{8-5}\\ 0&=2k-6\\ 3&=k \end{aligned}$

    5.  <!-- -->

        a.  The $y$-intercept of the line with equation $y=2x+4$ is $4$.

            Since $R$ is the point where this line crosses the $y$-axis, then $R$ has coordinates $(0,4)$.

            Since $O$ has coordinates $(0,0)$, the length of $OR$ is $4$.

        b.  When $p=8$, the coordinates of $P$ are $(8,0)$. Because $Q$ and $P$ form a vertical line we know the $x$-coordinate of $Q$ is also $8$. To determine the $y$-coordinate of $Q$ we substitute $x=8$ into $y=2x+4$and solve for $y$ because the point $Q$ lies on this line. This gives us that the coordinates of $Q$ are $(8,20)$.

            Quadrilateral $OPQR$ is a trapezoid with parallel sides $OR$ and $PQ$, and height equal to the length of $OP$, since $OP$ is perpendicular to $OR$ and $PQ$.

            Therefore, the area of $OPQR$ is $\dfrac{1}{2}(OR+PQ)\times OP = \dfrac{1}{2}(4+20)\times 8=96$.
