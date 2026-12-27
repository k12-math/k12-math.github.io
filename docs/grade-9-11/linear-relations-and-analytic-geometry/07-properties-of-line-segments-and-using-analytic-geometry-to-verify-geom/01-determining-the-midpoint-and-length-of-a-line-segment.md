---
title: "Lesson 1: Determining the Midpoint and Length of a Line Segment"
source: "https://courseware.cemc.uwaterloo.ca/42/143/assignments/1138"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Lesson 1: Determining the Midpoint and Length of a Line Segment

## Let's Start Thinking

### Coordinate Geometry

In your past study of mathematics, you have often worked with geometrical shapes, calculating lengths, area, and volume.

When we draw a geometrical figure on a Cartesian plane and look at the properties of the figure, we refer to this as a coordinate geometry.

![A triangle has verticies (negative 16,3), (negative 16, negative 3), and (negative 7, negative 3). A circle is constructed with the centre at the origin with a radius of 3. A trapezoid has verticies (9, 3), (14, 3), (7, negative 3), and (16, negative 3).](../../../assets/cemc/linear-relations-and-analytic-geometry/fc18b9bb-CoordinateGeometry.svg)

!!! info ""

    Coordinate geometry or analytic geometry, is the study of shapes, size, and space using points on the Cartesian plane.

In this lesson, we will look at the midpoint and length of a line segment with defined end points on a Cartesian plane.

!!! abstract "Lesson goals"

    <!-- -->

    -   Define the midpoint of a line segment.
    -   Develop and use the formula to calculate the midpoint of a line segment.
    -   Develop and use the formula to calculate the length of a line segment.

### Try This

A triangle has vertices $A(-3,1)$, $B(2,4)$, and $C(2,-2)$. Calculate the length of each side to determine if the triangle can be classified as scalene, isosceles, or equilateral.

## Midpoint of a Line Segment

### Line vs. Line Segment

Before moving forward in this lesson, let's first recall that a **line** has an infinite number of points and a line never ends.

![For example, the function y equals 0.5 times x plus 5 is a straight line which never ends.](../../../assets/cemc/linear-relations-and-analytic-geometry/b1aeb782-Line.svg)

A **line segment** is part of a line. It has endpoints that determine where it starts and ends. In this lesson, the endpoints on the line segments we consider will all be closed endpoints, which means the points are part of the line segment.

![A line segment is constructed from point (negative 6, 4), to the point (10, -6).](../../../assets/cemc/linear-relations-and-analytic-geometry/d0c7408f-LineSegment.svg)

### Midpoint

!!! info ""

    The **midpoint** of a line segment is the point that lies equal distance from either endpoint.

    In other words, it is the middle point of a line segment.

We could locate this point by using a ruler, and physically measuring the length of the line segment, and then using this measurement to mark the half way point. Although this method would work, we can determine the midpoint more accurately another way.

Let's consider how we may be able to determine a midpoint without using a ruler.

### Explore This 1

#### Description

How can the midpoint of a line segment be determined without using a ruler to measure length?

![The line segment is between points A (negative 4, negative 5) and B (6, 7).](../../../assets/cemc/linear-relations-and-analytic-geometry/245be769-LR7-01-XT1-1.png)

Observe the following steps.

Draw vertical lines through points $A$ and $B$. The $x$-coordinate of the midpoint of $AB$ is halfway between these lines.

![The x-coordinate of the midpoint is halfway between the lines x = negative 4 and x = 6.](../../../assets/cemc/linear-relations-and-analytic-geometry/084abb1b-LR7-01-XT1-2.png)

Draw horizontal lines through points $A$ and $B$. The $y$-coordinate of the midpoint of line segment $AB$ is halfway between these lines.

![The y-coordinate of the midpoint is halfway between the lines y = negative 5 and y = 7.](../../../assets/cemc/linear-relations-and-analytic-geometry/4088e865-LR7-01-XT1-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Midpoint of a Line Segment](https://ggbm.at/mwxscgxa)

### Explore This 1 Summary

In the Explore This, you may have noticed that to find the $x$-coordinate of the midpoint, you can find the mean (average) of the $x$-coordinates of the endpoints.

If we consider the line segment shown here, we have the $x$-coordinates of $-6$ on the first end point and $4$ on the second end point.

![A line segment is constructed at end points (negative 6, negative 2) and (4, 8). The midpoint is highlighted.](../../../assets/cemc/linear-relations-and-analytic-geometry/a70578cd-MidpointXY-2.svg)

To find the mean, we add the two numbers together and divide by $2$. This gives us

$\dfrac{(-6)+4}{2}=-1$

The $x$-coordinate of the midpoint is $-1$.

In the Explore This, you may have also noticed that to find the $y$-coordinate of the midpoint, you can find the mean (average) of the $y$-coordinates of the endpoints.

If we again consider the line segment shown here, we have $y$-coordinates of $-2$ on the first endpoint and $8$ on the second endpoint.

![A line segment is constructed at end points (negative 6, negative 2) and (4, 8).The midpoint is highlighted.](../../../assets/cemc/linear-relations-and-analytic-geometry/ff92c410-MidpointXY-3.svg)

To find the mean, we add the two numbers together and divide by $2$. This gives us

$\dfrac{(-2)+8}{2}=3$

The $y$-coordinate of the midpoint is located at $3$.

### Midpoint Formula

!!! info ""

    If we are given a line segment with the endpoints $(x_1,y_1)$ and $(x_2,y_2)$, we can determine the midpoint​​ of the line segment as follows:

    **$\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)$**

Note that most people don't memorize this formula. Instead, they remember that to find the midpoint, you find the mean (or average) of the $x$-coordinates and the mean (or average) of the $y$-coordinates.

Let's use this formula to work through some examples.

### Example 1

!!! info ""

    Determine the midpoint of the line segment with endpoints located at $(-2,10)$ and $(8,-6)$.

??? success "Solution"

    Using the formula $\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)$, and $(-2,10)$ as point 1 and $(8,-6)$ as point 2, we can substitute to get the midpoint.

    $$
    \begin{align*} \left(\frac{x_{1}+x_{2}}{2}, \frac{y_{1}+y_{2}}{2}\right) &=\left(\frac{-2+8}{2}, \frac{10+(-6)}{2}\right) \\ &=\left(\frac{6}{2}, \frac{4}{2}\right) \\ &=(3,2) \end{align*}
    $$

    We will take a moment to use graphing technology to show the midpoint plotted along the given line segment so we can see that the point is located on the line segment at what appears to be equal distance from either end point.

    ![Line segment with endpoints located at (negative 2, 10) and (8, negative 6). The midpoint is (3, 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/c2d99922-MidpointA-02.svg)

### Check Your Understanding 1

#### Question

Determine the midpoint of the line segment with endpoints located at $(4,-2)$ and $(0,-1)$.

??? success "Answer"

    The midpoint is $\left(2,-\dfrac{3}{2}\right)$.

    **Feedback**

    $$
    \begin{align*}\left(\frac{x_{1}+x_{2}}{2}, \frac{y_{1}+y_{2}}{2}\right) &=\left(\frac{4+0}{2}, \frac{-2+(-1)}{2}\right) \\ &=\left(2,-\frac{3}{2}\right) \end{align*}
    $$

    The midpoint is $\left(2,-\dfrac{3}{2}\right)$.

### Example 2

!!! info ""

    The midpoint of a line segment is located at the point $(4,-6)$. One endpoint is located at $(-1,7)$.

    Determine the location of the second endpoint.

??? success "Solution"

    To answer this question, we will need to separate our midpoint formula so we can work with the $x$- and $y$-coordinates individually.

    We know the formula to determine a midpoint is

    **$\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)$**

    We can separate this into two equations, substitute the known values, and solve for the unknowns.

    We will use $x_M$ as the midpoint coordinate for $x$ and $y_M$ as the midpoint coordinate for $y$.

    First, working with the $x$-coordinate of the midpoint, we will write

    $x_M=\dfrac{x_1+x_2}{2}$

    We are given $x_M = 4$, and we will use $x_1 = -1$. Substituting in our known values, we get

    $$
    \begin{align*} x_{M} &=\frac{x_{1}+x_{2}}{2} \\ 4 &=\frac{-1+x_{2}}{2} \\ 8 &=-1+x_{2} \\ 9 &=x_{2} \end{align*}
    $$

    We will do the same with the $y$-coordinates, and write

    $y_M=\dfrac{y_1+y_2}{2}$

    Substituting $y_M = -6$ and $y_1 = 7$, we get

    $$
    \begin{align*} y_{M} &=\frac{y_{1}+y_{2}}{2} \\-6 &=\frac{7+y_{2}}{2} \\-12 &=7+y_{2} \\-19 &=y_{2} \end{align*}
    $$

    Therefore, the second endpoint is located at $(9,-19)$.

    Again, we will take a moment to use graphing technology. Here, we can show that it appears that the given endpoint and the endpoint we calculated are equal distances from the given midpoint.

    ![Line segment with endpoints located at (negative -1, 7) and (9, negative 19). The midpoint is (4, -6).](../../../assets/cemc/linear-relations-and-analytic-geometry/cf7bf8eb-MidpointB.svg)

### Check Your Understanding 2

#### Question

The midpoint of a line segment is located at the point $\left(-\dfrac{7}{2},-\dfrac{13}{2}\right)$. One endpoint is located at $(-4,-6)$.

Determine the location of the second endpoint.

??? success "Answer"

    The second endpoint is $(-3,-7)$.

    **Feedback**

    $$
    \begin{align*}x_{M} &=\frac{x_{1}+x_{2}}{2} \\-\frac{7}{2} &=\frac{-4+x_{2}}{2} \\-7 &=-4+x_{2} \\-3 &=x_{2} \end{align*}
    $$

    $$
    \begin{align*} y_{M} &=\frac{y_{1}+y_{2}}{2} \\-\frac{13}{2} &=\frac{-6+y_{2}}{2} \\-13 &=-6+y_{2} \\-7 &=y_{2} \end{align*}
    $$

    The second endpoint is $(-3,-7)$.

### Example 3

!!! info ""

    Does the line $-x+4y=3$ bisect the line segment with endpoints $(-1,4)$ and $(3,-2)$?

??? success "Solution"

    First, let's consider the word bisect.

    !!! info ""

        Bisect means to divide into two equal parts.

    Therefore, this question is asking if the given line $-x+4y=3$ passes through the midpoint of the line segment.

    **Step 1: Determine the midpoint of the line segment**

    $\begin{aligned} \left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)&=\left(\dfrac{-1+3}{2},\dfrac{4+(-2)}{2}\right)\\ &=\left(\dfrac{2}{2},\dfrac{2}{2}\right)\\ &=(1,1) \end{aligned}$

    **Step 2: Determine if the point $(1,1)$ is on the line** $-x+4y=3$

    If substituting $x=1$ and $y=1$ satisfies the equation of the line, then the point **$(1,1)$** is on the line.

    $\begin{aligned} LS&=-x+4y\\ &=-(1)+4(1)\\ &=3 \end{aligned}$

    $RS=3$

    Therefore, $LS=RS$, which means the point **$(1,1)$** is on the line $-x+4y=3$.

    Therefore, $-x+4y=3$ bisects the line segment with endpoints $(-1,4)$ and $(3,-2)$ as shown on the graph.

    ![A graph of negative x + 4 times y equals 3 bisecting the line segment with endpoints (negative 1, 4) and (3, negative 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/0650442b-MidWay.svg)

### Example 4

!!! info ""

    A line segment has endpoints $A(-3,-2)$ and $B(7,4)$.

    Determine the point located one quarter the distance along the line segment beginning at endpoint $A$.

??? success "Solution"

    To answer this question, we will need to find the midpoint of the given line segment. Then, we will need to consider it as an endpoint, so we can again find a second midpoint. We are determining half of a half:

    $\dfrac{1}{2}\times \dfrac{1}{2}=\dfrac{1}{4}$

    **Determining the midpoint of line segment** $AB$

    Let the midpoint of line segment $AB$ be $P$.

    $\begin{aligned} \left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right) &= \left(\dfrac{-3+7}{2},\dfrac{-2+4}{2}\right)\\ &= \left(\dfrac{4}{2},\dfrac{2}{2}\right)\\ &= (2,1) \end{aligned}$

    Therefore, the midpoint of $AB$ is $P(2,1)$.

    **Determining the midpoint of line segment $AP$**

    Let the midpoint of line segment $AP$ be $Q$.

    $\begin{aligned} \left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right) &=\left(\dfrac{-3+2}{2},\dfrac{-2+1}{2}\right)\\ &=\left(\dfrac{-1}{2},\dfrac{-1}{2}\right)\\ \end{aligned}$

    Therefore, the midpoint of $AP$ is $Q\left(-\dfrac{1}{2},-\dfrac{1}{2}\right)$.

    The point located one quarter the distance along the line segment beginning at endpoint $A$ is $\left(-\dfrac{1}{2},-\dfrac{1}{2}\right)$.

    We can see the points on the graph.

    ![The line segment shows the quarter point, labelled as Q, at (negative 0.5, negative 0.5), and the midpoint labelled as P at (2, 1).](../../../assets/cemc/linear-relations-and-analytic-geometry/1b027c0e-QuarterWay.svg)

## Length of a Line Segment

!!! info ""

    The length of a line segment is the distance from one endpoint to the other.

If we are asked to determine the length of a line segment, we could use a ruler to measure the distance between the endpoints. However, if we are given the endpoints of the line segment as points on a Cartesian plane, we can calculate the length more accurately using a distance formula.

### Explore This 2

#### Description

How can the length of a line segment be determined without using a ruler to measure length?

Observe the following line segments.

**One endpoint at origin**

![The line segment has endpoints at (0, 0) and (8, 8).](../../../assets/cemc/linear-relations-and-analytic-geometry/46602ed5-LR7-01-XT2-1.png)

Here, length $= 11.31$.

**Hint about how length is calculated**

![A right triangle is constructed with the line segment as the hypotenuse, the x-axis from the origin to (8, 0) as one of the legs, and then connecting endpoint (8, 8) to (8, 0) as the other leg.](../../../assets/cemc/linear-relations-and-analytic-geometry/bbdc8278-LR7-01-XT2-2.png)

**Neither endpoint at origin**

![The line segment has endpoints at (negative 4, 2) and (6, negative 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/fb76b2ab-LR7-01-XT2-3.png)

Here, length $= 10.77$.

**Hint about how length is calculated**

![A right triangle is constructed with the line segment as the hypotenuse. One leg is formed by connecting endpoint (negative 4, 2) to (6,2). The other leg connects endpoint (6, negative 2) to (6, 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/74501b31-LR7-01-XT2-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Length of a Line Segment](https://ggbm.at/jqxhrpvq)

### Explore This 2 Summary

In the Explore This, you may have noticed that we can use the Pythagorean Theorem to help us determine the length of the line segment.

!!! info ""

    The Pythagorean Theorem

    In a right triangle, where $c$ represents the length of the hypotenuse, and $a$ and $b$ represent the lengths of the two legs, the following equation is true:

    $c^2 = a^2 + b^2$

!!! info ""

    Did You Know?

    ![A right triangle where the hypotenuse is length c and the legs are lengths a and b. Three squares are drawn, each attached to one of the side lengths of the triangle. The squares have areas a squared, b squared, and c squared.](../../../assets/cemc/linear-relations-and-analytic-geometry/919079b2-PythagoreanTheorem.svg)

In the following sections, we will use the Pythagorean Theorem to help us develop the distance formula that we can use to calculate the length of the line segment.

### Developing the Distance Formula

Let's first consider the length of a line segment with one endpoint located at the origin. Our second endpoint is located at the point $(3,4)$ as shown on the graph.

![Point A is located at (0, 0), and point B is located at (3, 4).](../../../assets/cemc/linear-relations-and-analytic-geometry/f9ec141b-OriginEndpoint-2a.svg)

We can create a right triangle with the given line segment as the hypotenuse.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/1c02c282-OriginEndpoint-2b.svg)

The base of the triangle is drawn along the $x$-axis from $0$ to $3$, and the height of the triangle is drawn parallel to the $y$-axis from $0$ to $4$.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/3555e9ce-OriginEndpoint-2d.svg)

Now we can see that the base of the triangle is $3$ and the height is $4$.

We can use the Pythagorean Theorem to calculate the hypotenuse or length of the line segment. Using the theorem, we will write

$$
\begin{align*}\left(d_{A B}\right)^{2} &=(\text { base })^{2}+(\text { height })^{2} \\ d_{A B} &=\sqrt{(\text { base })^{2}+(\text { height })^{2}} \\ d_{A B} &=\sqrt{3^{2}+4^{2}} \\ d_{A B} &=\sqrt{25} \\ d_{A B} &=5 \end{align*}
$$

Because the length of the line segment will always be a positive value, we will only ever list the positive root as our answer.

Next, let's look at the length of a line segment where neither endpoint is located at the origin.

We will use the line segment with endpoints at $(-4,2)$ and $(1,-5)$.

![Point D is located at the (negative 4, 2), and point E is located at (1, -5).](../../../assets/cemc/linear-relations-and-analytic-geometry/a2f948c6-LineSegmentTriangle-1.svg)

We can again create a right triangle with the given line segment as the hypotenuse.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/4e2f7f38-LineSegmentTriangle-2.svg)

You can think of this triangle as being similar to a right triangle that you may have used when calculating the slope of a line on a graph. The base of the triangle represents the run or change in $x$, also known as $\Delta x$, and the height represents the rise or change in $y$, also known as $\Delta y$.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/81ed7095-LineSegmentTriangle-4.svg)

Now let's use the Pythagorean Theorem to help us calculate the length of the line segments.

First, we will write

$$
\begin{align*}\left(d_{D E}\right)^{2} &=(\Delta x)^{2}+(\Delta y)^{2} \\ d_{D E} &=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \end{align*}
$$

To calculate $\Delta x$, we find the difference between the $x$-coordinates, or $x_2 - x_1$. To calculate $\Delta y$, we find the difference between the $y$-coordinates, or $y_2 - y_1$.

Using $(-4,2)$ as point one and $(1,-5)$ as point two, we get

$$
\begin{align*} d_{D E}&=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \\ d_{D E}&=\sqrt{\left(x_{2}-x_{1}\right)^{2}+\left(y_{2}-y_{1}\right)^{2}} \\ d_{D E}&=\sqrt{(1-(-4))^{2}+(-5-2)^{2}} \end{align*}
$$

This makes sense. If we look at our diagram, there are $5$ units between $E$ and the corner of the triangle, which is $\Delta x$, and there are $7$ units between the corner of the triangle and point $D$, which is the change in $y$, or $\Delta y$.

![](../../../assets/cemc/linear-relations-and-analytic-geometry/81ed7095-LineSegmentTriangle-4.svg)

Now returning to our formula, we have

$$
\begin{align*}d_{D E} &=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \\ d_{D E} &=\sqrt{\left(x_{2}-x_{1}\right)^{2}+\left(y_{2}-y_{1}\right)^{2}} \\ d_{D E} &=\sqrt{(1-(-4))^{2}+(-5-2)^{2}} \\ d_{D E} &=\sqrt{(5)^{2}+(-7)^{2}} \\ d_{D E} &=\sqrt{25+49} \\ d_{D E} &=\sqrt{74}\end{align*}
$$

We can leave this as an exact value, or we can write that the distance from $D$ to $E$ is approximately $8.6$ units. That is, $d_{D E} =8.6$.

We will take a moment to note that when we considered the length of the line segment where one endpoint was located at the origin, we could have represented the base and height of the triangle as $\Delta x$ and $\Delta y$ respectively, as shown in the calculation.

$\begin{aligned} (d_{AB})^2&=(\Delta x)^2+(\Delta y)^2\\ d_{AB}&=\sqrt{(3-0)^2+(4-0)^2}\\ d_{AB}&=\sqrt{3^2+4^2}\\ d_{AB}&=\sqrt{25}\\ d_{AB}&=5 \end{aligned}$

![A line segment starts from point A (0, 0), and ends at point B (3, 4).](../../../assets/cemc/linear-relations-and-analytic-geometry/b9410195-OriginEndpoint-3.svg)

In general, we can say the following.

!!! info ""

    The length of a line segment with the endpoints $(x_1,y_1)$ and $(x_2,y_2)$ can be calculated using the following distance formula:

    $$
    \begin{align*} d&=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \\ d&=\sqrt{\left(x_{2}-x_{1}\right)^{2}+\left(y_{2}-y_{1}\right)^{2}} \end{align*}
    $$

### Example 5

!!! info ""

    Determine the exact length of a line segment with endpoints $A(-10,16)$ and $B(18,25)$.

??? success "Solution"

    Using the distance formula, we can calculate the length of the line segment.

    $\begin{aligned} d_{AB}&=\sqrt{(\Delta x)^2+(\Delta y)^2}\\ d_{AB}&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ d_{AB}&=\sqrt{(18-(-10))^2+(25-16)^2}\\ d_{AB}&=\sqrt{(28)^2+(9)^2}\\ d_{AB}&=\sqrt{784+81}\\ d_{AB}&=\sqrt{865} \end{aligned}$

    Therefore, the length of the line segment is exactly $\sqrt{865}$ units.

### Check Your Understanding 3

#### Question

Determine the exact length of a line segment with endpoints $A(-7,8)$ and $B(14,-13)$.

??? success "Answer"

    The length is $\sqrt{882}$ or $21\sqrt{2}$.

    **Feedback**

    $$
    \begin{align*} d_{A B} &=\sqrt{(\Delta x)^{2}+(\Delta y)^{2}} \\ &=\sqrt{\left(x_{2}-x_{1}\right)^{2}+\left(y_{2}-y_{1}\right)^{2}} \\ &=\sqrt{(14-(-7))^{2}+(-13-8)^{2}} \\ &=\sqrt{(21)^{2}+(-21)^{2}} \\ &=\sqrt{441+441} \\ &=\sqrt{882} \\ &=21 \sqrt{2} \end{align*}
    $$

    The length is $\sqrt{882}$ or $21\sqrt{2}$.

### Try This Revisited

!!! info ""

    A triangle has vertices $A(-3,1)$, $B(2,4)$, and $C(2,-2)$. Calculate the length of each side to determine if the triangle can be classified as scalene, isosceles, or equilateral.

??? success "Solution"

    Recall the different types of triangles based on their side lengths.

    **Equilateral**

    All three side lengths\
    are the same.

    [:material-image-outline: Figure: A yield sign has the shape of an equilateral triangle. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR7/LR7-01/LR7-01-P3/Yield.jpg){ .figure-link }

    <small>Source: Yield - Brilt/iStock/Thinkstock</small>

    **Isosceles**

    Two side lengths are\
    the same.

    [:material-image-outline: Figure: The roof of a house takes the shape of an isosceles triangle. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR7/LR7-01/LR7-01-P3/House.jpg){ .figure-link }

    <small>Source: House - rickmartinez/iStock/Thinkstock</small>

    **Scalene**

    All three sides have\
    different lengths.

    [:material-image-outline: Figure: A boat sail has the shape of a scalene triangle. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9001/LR7/LR7-01/LR7-01-P3/Sails.jpg){ .figure-link }

    <small>Source: Sailboat - Con Tanasiuk / Design Pics/ Valueline/Thinkstock</small>

    **Calculate the length of $AB$**

    $A(-3,1)$ and $B(2,4)$

    $\begin{aligned} d_{AB}&=\sqrt{(\Delta x)^2+(\Delta y)^2}\\ d_{AB}&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ d_{AB}&=\sqrt{(2-(-3))^2+(4-1)^2}\\ d_{AB}&=\sqrt{(5)^2+(3)^2}\\ d_{AB}&=\sqrt{25+9}\\ d_{AB}&=\sqrt{34} \end{aligned}$

    **Calculate the length of $BC$**

    $B(2,4)$ and $C(2,-2)$

    $\begin{aligned} d_{BC}&=\sqrt{(\Delta x)^2+(\Delta y)^2}\\ d_{BC}&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ d_{BC}&=\sqrt{(2-2)^2+(-2-4)^2}\\ d_{BC}&=\sqrt{(0)^2+(-6)^2}\\ d_{BC}&=\sqrt{0+36}\\ d_{BC}&=\sqrt{36}\\ d_{BC}&=6 \end{aligned}$

    **Calculate the length of $AC$**

    $A(-3,1)$ and $C(2,-2)$

    $\begin{aligned} d_{AC}&=\sqrt{(\Delta x)^2+(\Delta y)^2}\\ d_{AC}&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ d_{AC}&=\sqrt{(2-(-3))^2+(-2-1)^2}\\ d_{AC}&=\sqrt{(5)^2+(-3)^2}\\ d_{AC}&=\sqrt{25+9}\\ d_{AC}&=\sqrt{34} \end{aligned}$

    Therefore, because $d_{AB}=d_{AC}\ne d_{BC}$, the triangle is isosceles.

    Let's look at one last example where we can use both the midpoint and length of a line segment to answer the question.

### Example 6

!!! info ""

    Determine the midpoint of the line segment with endpoints $A(-8,6)$ and $B(12,10)$.

    Verify that this is the midpoint by calculating the distance from the midpoint to each endpoint on the line segment.

??? success "Solution"

    Calculate the midpoint of the line segment $AB$ using the midpoint formula and substituting the endpoints $A(-8,6)$ and $B(12,10)$.

    $$
    \begin{align*}\left(\frac{x_{1}+x_{2}}{2}, \frac{y_{1}+y_{2}}{2}\right) &=\left(\frac{-8+12}{2}, \frac{6+10}{2}\right) \\ &=\left(\frac{4}{2}, \frac{16}{2}\right) \\ &=(2,8) \end{align*}
    $$

    We will call the midpoint of line segment $AB$ point $P$.

    Next, we will calculate the distance from endpoint a to our csing the calculated midpoint $P(2,8)$:

    **Distance from $A$ to $P$**

    Using the distance formula and substituting in our coordinates, we get

    $\begin{aligned} d_{AP}&{=\sqrt{(\Delta x)^2+(\Delta y)^2}}\\ &{=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}}\\ &{=\sqrt{(-8-2)^2+(6-8)^2}}\\ &{=\sqrt{(-10)^2+(-2)^2}}\\ &{=\sqrt{100+4}}\\ &{=\sqrt{104}} \end{aligned}$

    **Distance from $P$ to $B$**

    Again, using the formula and substituting values, we get

    $\begin{aligned} {d_{PB}}&{=\sqrt{(\Delta x)^2+(\Delta y)^2}}\\ &{=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}}\\ &{=\sqrt{(2-12)^2+(8-10)^2}}\\ &{=\sqrt{(-10)^2+(-2)^2}}\\ &{=\sqrt{100+4}}\\ &{=\sqrt{104}} \end{aligned}$

    Therefore, $d_{AP}=d_{PB}$, and we have verified that the midpoint of the line segment is $(2,8)$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned that:

    <!-- -->

    -   The midpoint of a line segment is the point that lies equal distance from either endpoint.

        In other words, it is the middle point of a line segment.

    -   If we are given a line segment with the endpoints $(x_1,y_1)$ and $(x_2,y_2)$, we can determine the midpoint of the line segment as follows:

        $\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)$

    -   The length of a line segment with the endpoints $(x_1,y_1)$ and $(x_2,y_2)$ can be calculated using the following distance formula:

        $$
        \begin{align*} d&=\sqrt{(\Delta x)^2 +(\Delta y)^2}\\ d&=\sqrt{(x_2-x_1)^2 +(y_2-y_1)^2}\\ \end{align*}
        $$

### Take It With You

To find the midpoint of a line segment, we now know that we can use the formula $\left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)$.

To find a point located $\dfrac{1}{3}$ the distance between two points, we cannot use $\left(\dfrac{x_1+x_2}{3},\dfrac{y_1+y_2}{3}\right)$.

Why does this not work?

## Explore This 1

### Explore This 1

#### This review item is taken from* Midpoint of a Line Segment.

<div class="applet" style="aspect-ratio: 780 / 620"><iframe src="https://www.geogebra.org/material/iframe/id/mwxscgxa/width/780/height/620/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/mwxscgxa)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/mwxscgxa#](https://ggbm.at/mwxscgxa)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Midpoint of a Line Segment.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Midpoint of a Line Segment.

## Explore This 2

### Explore This 2

#### This review item is taken from* Length of a Line Segment.

<div class="applet" style="aspect-ratio: 780 / 550"><iframe src="https://www.geogebra.org/material/iframe/id/jqxhrpvq/width/780/height/550/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/jqxhrpvq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/jqxhrpvq#](https://ggbm.at/jqxhrpvq)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Length of a Line Segment.

## Exercises

1.  Find the coordinates of the midpoint between the following pairs of points:

    <!-- -->

    a.  $(m+3,n+4)$ and $(m-2,n+5)$
    b.  $(4t,5t+2)$ and $(-6t,5-3t)$

2.  <!-- -->

    a.  What is the length of the radius of a circle whose diameter has endpoints at $(-3,2)$ and $(5,8)$?
    b.  What are the coordinates for the origin (centre) of the circle in part a)?

3.  Write an expression for the length of the line segment joining each pair of points:

    <!-- -->

    a.  $(x,3y)$ and $(3x,-2y)$
    b.  $(m+2,n-2)$ and $(2m-5,n+6)$

4.  Find $a$ if the distance between $(a,0)$ and $(0,a)$ is $10$ cm.

5.  A baseball diamond is modeled on the Cartesian plane with home plate at $(0,0)$, first base at $(19,19)$, second base at $(0,38)$ and third base at $(-19,19)$, where each unit along the $x$ and $y$-axis is measured in metres.

    <!-- -->

    a.  How far, in metres, does a player at third base have to throw the ball to the player at first?
    b.  How far does a player have to run, in metres, from home plate to first base?

6.  A yacht is located $5$ km east and $9$ km north of the entrance to the Toronto Harbour. A tug boat is $12$ km east and $17$ km south of the entrance. Find the distance between the two boats.

7.  The Toronto Brickworks is to be rebuilt for visitors. A map of the area around the brickworks is drawn on a coordinate grid where the coordinates of the brickworks are $(2,8)$. A straight road is to be constructed to the brickworks from a point on Bayview Avenue with coordinates $(16.4,4.6)$. The provincial government has agreed to pay half the cost of the road. Construction costs are estimated to be $\$1250$ per m.

    Calculate how much the provincial government will contribute to the road construction project.

8.  A straight line is drawn between points $A(-3,1)$ and $B(45,15)$. The midpoint of $AB$ is $M$. There is a point $C$ on $AM$ such that $AC$ is $\dfrac{2}{5}$ of $AM$. Point $D$ is on $MB$ so that $MD$ is $\dfrac{1}{4}$ of $MB$. What is the length of $CD$?

??? success "Answers"

    1.  <!-- -->

        a.  $\left(\dfrac{2m+1}{2},\dfrac{2n+9}{2}\right)$
        b.  $\left(-t,\dfrac{2t+7}{2}\right)$

    2.  <!-- -->

        a.  The length of the radius of the circle is equal to $5$ units.
        b.  The origin (centre) of the circle is located at $(1,5)$.

    3.  <!-- -->

        a.  $d=\sqrt{4x^2+25y^2}$
        b.  $d=\sqrt{(m-7)^2+64}$ or $d=\sqrt{m^2-14m+113}$

    4.  $a=\pm \dfrac{10}{\sqrt{2}}$

    5.  <!-- -->

        a.  The player would need to throw the ball $38$ m.
        b.  The player would need to run approximatley $26.9$ m to get to first base.

    6.  The two boats are $\sqrt{725}$ km apart.

    7.  The provincial government will need to contribute $\$9247.47$ to the road construction project.

    8.  The length of line segment $CD$ is $21.25$ units.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  We can use the distance formula to calculate the length of a diameter with endpoints $(-3,2)$ and $(5,8)$.

            $\begin{aligned} d&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ &=\sqrt{(5-(-3))^2+(8-2)^2}\\ &=\sqrt{8^2+6^2}\\ &=\sqrt{100}\\ &=10 \end{aligned}$

            The radius of a circle is equal to half the diameter of the circle. Therefore, the radius of the circle is equal to $10\div2$ or $5$ units.

        b.  We can use the midpoint formula to calculate the coordinates of the origin (centre) of the circle.

            $\begin{aligned} \left(\dfrac{x_1+x_2}{2},\dfrac{y_1+y_2}{2}\right)&=\left(\dfrac{-3+5}{2},\dfrac{2+8}{2}\right)\\ &=\left(\dfrac{2}{2},\dfrac{10}{2}\right)\\ &=(1,5) \end{aligned}$

            Therefore, the centre of the circle is located at the point $(1,5)$.

    3.  There is no solution provided for this question.

    4.  We will use the distance formula to help us solve for the value of $a$.

        $\begin{aligned} d&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ 10 &=\sqrt{(0-a)^2+(a-0)^2}\\ 10&=\sqrt{a^2+a^2}\\ 10&=\sqrt{2a^2}\\ 10&=\sqrt{2}a\\ \dfrac{10}{\sqrt{2}} &=a \end{aligned}$

        Therefore, $a=\dfrac{10}{\sqrt2}$ is a solution. Let's graph the line segment to visualize this solution.

        ![A line segment with length 10 passing through points (0, 10 over square root 2) and (10 over square root 2, 0).](../../../assets/cemc/linear-relations-and-analytic-geometry/9f7df4ea-Q4-1.svg)

        In the second last line of the solution above, we assumed $a$ is positive (i.e., $\sqrt{a^2}=a$); however, when $a$ is negative, $\sqrt{a^2}=-a$ is the solution. Therefore, we can also have $a=-\dfrac{10}{\sqrt2}$. This would give us a second line segment that would have a length of $10$ units as shown on the graph here.

        ![An additional line segment is added with length 10 passing through points (negative 10 over square root 2, 0) and (0, negative 10 over square root 2).](../../../assets/cemc/linear-relations-and-analytic-geometry/f98f3b2a-Q4-2.svg)

        Therefore, the endpoints could be $\left(\dfrac{10}{\sqrt2},0\right)$ and $\left(0,\dfrac{10}{\sqrt2}\right)$ **OR** $\left(-\dfrac{10}{\sqrt2},0\right)$ and $\left(0,-\dfrac{10}{\sqrt2}\right)$.

    5.  There is no solution provided for this question.

    6.  We will start by plotting the boat locations on a Cartesian plane. We will locate the Toronto Harbour at the origin, and label the directions: North, South, West, and East accordingly. The yacht is plotted at the point $(5,9)$ and the tug boat at $(12,-17)$.

        ![](../../../assets/cemc/linear-relations-and-analytic-geometry/d2abc359-Q6.svg)

        Now using the distance formula we can calculate how far apart the two boats are.

        $\begin{aligned} d&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ &=\sqrt{(12-5)^2+(-17-9)^2}\\ &=\sqrt{7^2+(-26)^2}\\ &=\sqrt{49+676}\\ &=\sqrt{725}\\ \end{aligned}$

        Therefore, the two boats are $\sqrt{725}$ km apart.

    7.  There is no solution provided for this question.

    8.  First, we will calculate the length of line segment $AB$ using the distance formula.

        $\begin{aligned} d&=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}\\ &=\sqrt{(45-(-3))^2+(15-1)^2}\\ &=\sqrt{48^2+14^2}\\ &=\sqrt{2500}\\ &=50\\ \end{aligned}$

        Therefore, the length of segment $AB$ is $50$ units. This means that the length of $AM$ and $MB$ are both $50\div2$ or $25$ units.

        We know $C$ is a point located such that $AC$ is $\dfrac{2}{5}\times25=10$ units, which means $CM$ is $25-10=15$ units.

        We also know that $D$ is located on $MB$ such that $MD$ is $\dfrac{1}{4}\times25=6.25$ units.

        Therefore, calculating $CM + MD = CD$ gives us $15+6.25=21.25$ units.
