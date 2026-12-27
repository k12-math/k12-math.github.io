---
title: "Introduction to Calculus: Limits and Rates of Change"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/63"
course: "Calculus and Vectors"
---

# Introduction to Calculus: Limits and Rates of Change

## Lesson Part 1

### Developing a Formula for the Area of a Circle

#### The Greek Method of Exhaustion (300-200 BC)

In $300$ to $200$ BC, Greek mathematicians used a method of exhaustion in hopes of finding the formula for the area of a circle. Greek mathematicians inscribed regular polygons within a circle.

You can see a circle, and inside the circle, a square has been inscribed.

![A circle with a square inscribed inside of it. All four corners of the square are touching the edge of the circle.](../../../assets/cemc/calculus-and-vectors/5d5ae06c-circlepolygonbaseheightlabelled1.png)

This square has been broken into four congruent triangles, each having height $h$ and base $b$. When we look at this diagram, we see that the square does an all right job of approximating the area of the circle. However, there is still quite a bit of white space around the square that is part of the area of the circle.

As we increase the sides of the polygon that is inscribed within the circle (for instance, take the $4$-sided square and instead inscribe a $6$-sided hexagon within this circle), we see that the hexagon does a better job of covering the area of the circle.

![A comparison of a 4-sided inscribed polygon to a 6-sided inscribed polygon. The 6-sided polygon takes up more space inside the circle.](../../../assets/cemc/calculus-and-vectors/641bb30a-circlepolygonbaseheightlabelled2.png)

Continuing in this fashion, we could inscribe a polygon that has $8$ sides, $10$ sides, or $12$ sides.

![A 12-sided polygon taking up most of the space inside the circle.](../../../assets/cemc/calculus-and-vectors/dde4b063-circlepolygonbaseheightlabelled3.png)

They divided each $n$-sided polygon into $n$ congruent triangles.

As we progress from $4$ to $6$ to $8$ to $10$ to $12$ sides, the polygon does a better job of approximating the area of the circle. With a $12$-sided polygon, we can barely see the white space that surrounds the polygon that lies within the circle. This is a very good approximation.

Now, the area of each of these polygons is easy to find if you break the polygon into, again, congruent triangles. So a $6$-sided polygon, we will break into $6$ congruent triangles. The $12$-sided polygon, we break into $12$ congruent triangles. We know how to find the area of a triangle. The area of a triangle is $\dfrac{1}{2}bh$. So if we know the height and base of each triangular segment, we multiply that area by $12$, we get the area of the entire polygon.

The area of each polygon can be found by multiplying the area of the triangles by $n$.

As the number of sides in the polygon inscribed within the circle increases, the perimeter, $P$, of each polygon approaches (becomes closer in value to) the circumference of the circle $(2\pi r)$.

The perimeter, $P$, of each polygon is calculated by multiplying the the number of sides in the polygon, $n$, by the length of the base of each triangle, $b$. This is approximately the same as $2 \pi r$, a formula that the Greek mathematicians already knew for the circumference of the circle.

$P=nb$ $\approx 2\pi r$

![A diagram demonstrating how the perimeter of the polygon approaches the circumference of the circle as the number of sides increases.](../../../assets/cemc/calculus-and-vectors/ae232e42-circlepolygonbaselabelled.png)

Also, as the number of sides in the polygon increases, the height, $h$, of each triangle approaches the length of the radius of the circle.

![A graph demonstrating how the height of each triangle in the polygon approachs the length of the radius as the number of sides increases.](../../../assets/cemc/calculus-and-vectors/414da34b-circlepolygonheightradius.png)

As the number of sides in the polygon increases, we also see that the area of the polygon approaches the area of the circle.

![A diagram demonstrating how the area of the polygon fills up the space inside the circle as the number of sides increases.](../../../assets/cemc/calculus-and-vectors/710c1b1c-circlepolygonarea.png)

When we look at the area of the circle covered by the $4$-sided polygon, the square, we see that it does, again, an all right job of approximating the area. As the number of sides in the polygon increases, we see that the polygon does a better and better job of approximating the area of the circle. Now look at the height again in this diagram. As we progress from a $4$-sided to a $6$-sided to a $12$-sided polygon, we see that the height of each triangular section within the polygon starts to resemble the length of the radius of the circle. And so since the height is approaching the value of the radius, we can say that they are approximately equal.

$$
h \approx r
$$

## Lesson Part 2

### Developing a Formula for the Area of a Circle

#### The Greek Method of Exhaustion (300-200 BC)

To calculate the area, $A_n$, of the $n$-sided polygon, calculate the area, $A_{triangle}$, of one triangular section and multiply this by the number of triangular sections in the polygon, which in this case is actually the same as the number of sides of the polygon $n$.

Thus, the area of $n$ sided polygon would be $n$, the number of sides times the area of the triangle. Well, we know the formula for the area of the triangle.

$$
A_n=nA_{triangle}
$$

It's $\dfrac{1}{2}bh$. So instead of writing area of triangle, we can substitute this formula in its place.

$$
nA_{triangle}=n\left(\dfrac{1}{2}bh\right)
$$

Rearranging this formula, since there is just multiplication between each of the variables and also the values in this expression, we can rearrange these values in variables however we please. So in this case, I'm going to lump together the number of sides $n$ and the length of the base $b$. I'm also going to lump together $\dfrac{1}{2}$ and height.

$$
n\left(\dfrac{1}{2}bh\right)=(nb)\left(\dfrac{1}{2}h\right)
$$

Well, let's remember back. $n$ times $b$ was the form that we use to calculate the perimeter of the polygon. And remember, the perimeter of the polygon approached the circumference of the circle. And so we know that the perimeter, which equals $n$ times $b$, is approximately the same as $2 \pi r$. So in its place, we're going to substitute $2 \pi r$, the formula for the circumference of the circle. Also, we have seen that the height of each triangular section approaches the length of the radius of the circle. So we know that the height of each of the triangles sections becomes approximately the length of the radius of the circle. So where we originally had height, we're now going to substitute radius.

$$
(nb)\left(\dfrac{1}{2}h\right) \approx (2\pi r)\left(\dfrac{1}{2}r\right) \text{ recall that } P=nb\approx 2\pi r \text{ and } h \approx r
$$

If we simplify this expression, it simplifies to being the formula

$$
A_n \approx \pi r^2
$$

Putting it all together, we have

$$
\begin{align*} A_n&=nA_{triangle} \\ &=n\left(\dfrac{1}{2}bh\right) \\ &=(nb)\left(\dfrac{1}{2}h\right) \\ &\approx (2\pi r)\left(\dfrac{1}{2}r\right) \text{ recall that } P=nb\approx 2\pi r \text{ and } h \approx r \\ &\approx \pi r^2 \end{align*}
$$

The area, $A_n$, of the polygon approaches the area of the circle, $A_n \approx \pi r^2$, and this approximation becomes more accurate as $n$ increases.

In other words, an n sided polygon has approximately the same area as the circle for very large values of $n$. And as $n$ becomes larger and larger in value, our approximation becomes more and more accurate.

This does not mean that these areas will ever be equal. Instead, the area of the polygon becomes closer in value to the area of the circle as the number of sides in the polygon increases.

Mathematicians use the term limit to identify approached values. A limit, again, does not necessarily mean that we equal a value. It means that we are approaching a value. So we could use the term limit in this case, since the area of a polygon approaches the area of the circle. They use the following expression to represent this:

$$
\lim_{n\to\infty} A_n =A_{Circle}
$$

where $n$ is the number of sides in the polygon.

So we say the limit as $n$ approaches infinity, meaning $n$ is getting very, very large, of the area of a $n$ sided polygon is equal to the area of a circle. Again, this does not say that the area of a polygon is equal to the area of the circle. It says that the area of the polygon is approaching the area of the circle. We know that, because we've included the term limit in front.

## Lesson Part 3

### Two Fundamental Problems of Calculus

Now that we understand the concept of the limit, we're going to use that idea to understand what is calculus. Calculus was born from two problems.

#### The Area Problem

![A graph showing the area under a curve.](../../../assets/cemc/calculus-and-vectors/e29fdbad-areaproblem.png)

#### The Tangent Problem

![A graph showing a tangent to a curve.](../../../assets/cemc/calculus-and-vectors/244c0c3d-tangentproblem.png)

#### The Area Problem (Integral Calculus)

![A graph showing how the area under a curve is broken up into small rectangles.](../../../assets/cemc/calculus-and-vectors/d277a81b-areaproblem2initial.png)

Mathematicians wanted to find the area under a curve. This is a very tough problem!

Much like we used polygons to approach the area of a circle in the introduction of this lesson, here, mathematicians used the sum of the areas of rectangles to help approximate the area under a curve.

![](../../../assets/cemc/calculus-and-vectors/b803a4cf-areaproblem2.png)

**Image Description:**

An image of the curve of the function $f(x)=x^2$ from $x=0$ to $x=1$. Underneath the curve, there are four rectangles divided evenly between $x=0$ and $x=1$. Each rectangle starts at the $x$-axis and spans upwards until the top right corner of each rectangle touches the curve of $f(x)=x^2$. A second diagram shows the same concept with eight rectangles instead of four.

When we look at the first diagram, we see that the rectangles do, again, an all right job of approximating the area under the curve. However, there is quite a bit of white space not covered by the area under the curve for each of the rectangles. As we decrease the width of each rectangle to get a better and better approximation of the area under the curve, we will need more rectangles in order to cover the entire area. As the number of rectangles increases or the width of each rectangle decreases, we see that we get a better and better approximation of the area under the curve.

As the width of the rectangle decreases (becomes very close to $0$), the sum of the areas of the rectangles, $A_R$, would approach the area under the curve, $A_C$.

If the width of each rectangle became very close to $0$, not $0$, but very, very close to $0$ (meaning the rectangles would be very, very small, slender, sections), then the sum of the areas of the rectangles would approach the area under the curve. Again, we can use limits here to symbolize this idea.

This is written as

$$
\lim_{w\to 0} A_R = A_C
$$

which means that as the width of the rectangles becomes almost $0$, the sum of the area of the rectangles approaches the area under the curve.

## Lesson Part 4

### Two Fundamental Problems of Calculus

#### The Tangent Problem (Differential Calculus)

The second problem involved in calculus is the tangent problem.

![A graph showing a tangent to a curve.](../../../assets/cemc/calculus-and-vectors/244c0c3d-tangentproblem.png)

A tangent is a line which tells us how “steep” the curve is at the point of tangency.

Look at the following diagram. There's a few ways a tangent line may be drawn to a curve. A tangent line may just “kiss” the curve, as at points $P$ and $Q$ in diagram $1$.

![A graph showing two tangent lines.](../../../assets/cemc/calculus-and-vectors/d0cbe260-tangentkiss.png)

A tangent line may cross through the curve, as at point $P$ in diagram $2$, where the curve changes from bending downwards to upwards or vice versa.

![A graph showing a tangent line which cuts through the curve.](../../../assets/cemc/calculus-and-vectors/d2793ee1-tangentcross.png)

A curve may not always have a tangent line at each point, as at points $P$ and $Q$ in diagram 3, where the curve has a “sharp” point or “corner.”

![A graph showing an abrupt change in direction of a curve a point P and point Q.](../../../assets/cemc/calculus-and-vectors/54f6e10e-tangentcorner.png)

Since the function at this point drastically changes, actually instantaneously changes from curving one way to curving the other way, we can't draw a tangent at this point.

Before the invention of calculus, mathematicians wanted to find the equation of a tangent to a curve. You have formed the equation of a line before. To form the equation of the line, you need two pieces of information, the slope of the line and a point on the line.

Well, finding the equation of a tangent is very similar. To find the equation of the tangent, we must calculate the slope of the tangent and we'll also need the point of tangency, which is a challenging problem.

![A graph showing a tangent to a curve at point P.](../../../assets/cemc/calculus-and-vectors/302f754e-secanttangentinitial.png)

When we look at the original diagram of a tangent drawn to a curve, we see that the tangent goes through a point. But we do not have a second point on the tangent that will allow us to calculate its slope.

However, the slope of the tangent can be approximated by examining the slopes of the secants nearby this point.

Choose another point, $Q$, on the curve that is nearby to $P$.

Draw a secant between points $P$ and $Q$ and calculate the slope of this secant.

![A graph showing a tangent to a curve at point P and a secant from point P to Q.](../../../assets/cemc/calculus-and-vectors/fbd450a9-secanttangentggb.png)

Now when we look at the secant drawn the curve, we see that, again, the secant does an all right job of approximating the slope of the tangent.

Well, how can we make the slope of the secant resemble the slope of the tangent better? Let's move point $Q$ towards point $P$.

![A graph showing the movement of the secant line as point Q moves along the curve towards point P.](../../../assets/cemc/calculus-and-vectors/6a49d71b-secanttangentggb2.gif)

As we move point $Q$ towards point $P$ and calculate the slope of each secant line, we notice that the slope of the secant approaches a certain value, which we take to be the slope of the tangent line.

We calculate the slope of the secant using the following formula. We subtract the $y$-coordinates of point $P$ from the $y$-coordinate of point $Q$, and then we divide that by the difference between the $x$-coordinate at point $Q$ and the $x$-coordinate point $P$.

$$
\begin{align*}m_{PQ}&=\dfrac{y_Q - y_P}{x_Q-x_P} \\ &=\frac{f(x_Q)-f(x_P)}{x_Q-x_P}\end{align*}
$$

We can use limits to symbolize the idea that the slope of the secant approaches the slope of the tangent.

$$
\lim_{Q \to P} m_{PQ} = m_{tangent}
$$

The limit of $Q$ approaching $P$ of $m_{PQ}$, which is the slope of the secant $PQ$, is equal to $m_{tangent}$, the slope of the tangent.

### Check Your Understanding A

#### Question

Examine the graph below.

![Polynomial function, described in detail below.](../../../assets/cemc/calculus-and-vectors/71c82b67-01-review-question.png)

**Image Description:** A polynomial function originating from the fourth quadrant and ending in the fourth quadrant with zeros at approximately $x = 1$, $x=4.25$, $x = 6.5$ and $x = 8.25$. The function has local maximums at point $B$, $(2,23)$, and $(7.5, 5)$, and a local minimum at $(5.25, -5)$.

<!-- -->

-   The slope at Point $A$ is $50$
-   The slope at Point $B$ is at $0$
-   The slope at Point $C$ is at $-10$
-   The slope at Point $D$ is at $5$
-   The slope at Point $E$ is at $-20$

<!-- -->

a.  What is the point whose tangent line has the steepest positive slope?
b.  What is the point whose tangent line has the steepest negative slope?
c.  What is the point at which the tangent line has zero slope?

??? success "Answer"

    <!-- -->

    a.  Point $A$ has a tangent line with the steepest positive slope, $m = 50$.
    b.  Point $E$ has a tangent line with the steepest negative slope, $m = -20$.
    c.  Point $B$ has a tangent line with zero slope, $m = 0$.

    **Feedback**

    If you were to draw a tangent line at each of the points $A$, $B$, $C$, $D$ and $E$, you would find the line with the steepest positive slope at $A$, the line with the steepest negative slope at $E$, and a horizontal line at $B$.

## Lesson Part 5

### Rates of Change

#### Average Rate of Change

The tangent problem has many connections to real life applications. The strongest connection to real life is in average and instantaneous rates of change. Let's recall average rate of change.

The average rate of change of a function, $f(x)$, over an interval, $p \le x \le q$. For instance, if we started at point $P$ and we ended at point $Q$, we're looking at, how is the function changing within these two values? In this case, we use the slope of the secant to calculate average rate of change. The average rate of change is defined as

$$
Rate_{average}=\frac{f(q)-f(p)}{q-p}
$$

which is the slope of the secant $PQ$.

![A graph showing the secant PQ.](../../../assets/cemc/calculus-and-vectors/53f7fe54-secantdefined.png)

#### Instantaneous Rate of Change

Instantaneous rate of change, though, is the rate of change at a particular instance on a function, so we're looking at only one point. In this case, we're looking at point $P$.

The instantaneous rate of change is found by calculating the slope of the tangent. As we have seen, the slope of the secant approaches the slope of the tangent as point $Q$ is dragged towards point $P$, so the slope of the tangent at point $P$ is the limit of the slope of the secant between points $P~(p,f(p))$ and $Q~(q,f(q))$.

We define this limit as the instantaneous rate of change of $f(x)$ at $x=p$.

Geometrically,

![A graph showing the tangent at point P.](../../../assets/cemc/calculus-and-vectors/46b7db29-tangentdefined.png)

#### Application of Rates of Change

Let's use an example to demonstrate the difference between average and instantaneous rate of change. Suppose we are standing on a bridge, and we are holding a pebble in our hand. We drop the pebble, and the height of the pebble above the surface of the water is recorded at $\dfrac{1}{2}$-second increments until it hits the water.

The following graph shows the height, $h(t)$, of a pebble above the surface of a river as a function of time, $t$, after it is dropped from a bridge.

![A graph showing the height, h of t, of the pebble as a function of time, where h of t = negative 4.9t^2 + 30](../../../assets/cemc/calculus-and-vectors/21992a4c-fallingpebble.png)

After the pebble is dropped, we can calculate the average speed of the falling pebble between $1$ and $2$ seconds by calculating the slope of the secant, $PQ$, from time $t = 1$ to $t = 2$.

![The same graph showing Point P(1,25.1) and point Q(2,10.4). The average speed of the pebble is open bracket hQ minus hP closed bracket over open bracket tQ minus tP closed bracket which is -14.7 m/s.](../../../assets/cemc/calculus-and-vectors/a1157e12-fallingpebblesecant.png)

The instantaneous speed of the pebble exactly $1$ second after it is dropped is found by calculating the slope of the tangent at point $P$.

![A graph showing the calculation of the instantaneous speed of the falling pebble, 1 second after it is dropped.](../../../assets/cemc/calculus-and-vectors/1474286b-fallingpebbletangent.png)

So how do we find the slope of the tangent?

The slope of the secant between points $P$ and $Q$ can be used to approximate the slope of the tangent. Here, point $Q$ occurs when $t = 2$.

![A graph comparing the secant PQ to the tangent at point P.](../../../assets/cemc/calculus-and-vectors/140bbbd1-fallingpebbleapproximatingslopetangent.png)

When we look at the diagram, we see that the slope of the secant, again, does an OK job of approximating the slope of the tangent.However, if we move point $Q$ towards point $P$, we are going to get a better and better approximation of the slope of the tangent.

Let's begin with point $Q$ at $(2,10.4)$. The slope of the secant, $PQ$, is $-14.7$.

Moving point $Q$ towards point $P$ at intervals of $0.1$, the slope of the secant becomes closer in steepness to the slope of the tangent.

The following table of values tracks the slope of the secant as point $Q$ moves closer to point $P$ at increments of $0.1$.

![](../../../assets/cemc/calculus-and-vectors/df31a803-fallingpebbleapproximatingslopetangent10.png)

<table> <tbody> <tr> <td>&#92;&#91;&#92;Delta t&#92;&#93;&#92;&#91;(t&#95;Q-t&#95;P)&#92;&#93;</td> <td>&#92;&#91;&#92;Delta h&#92;&#93;&#92;&#91;(h&#95;Q-h&#95;P)&#92;&#93;</td> <td>&#92;(m&#95;{PQ}=&#92;dfrac{&#92;Delta h}{&#92;Delta t}&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(-14.7&#92;)</td> <td>&#92;(-14.7&#92;)</td> </tr> <tr> <td>&#92;(0.9&#92;)</td> <td>&#92;(-12.789&#92;)</td> <td>&#92;(-14.21&#92;)</td> </tr> <tr> <td>&#92;(0.8&#92;)</td> <td>&#92;(-10.976&#92;)</td> <td>&#92;(-13.72&#92;)</td> </tr> <tr> <td>&#92;(0.7&#92;)</td> <td>&#92;(-9.261&#92;)</td> <td>&#92;(-13.23&#92;)</td> </tr> <tr> <td>&#92;(0.6&#92;)</td> <td>&#92;(-7.644&#92;)</td> <td>&#92;(-12.74&#92;)</td> </tr> <tr> <td>&#92;(0.5&#92;)</td> <td>&#92;(-6.125&#92;)</td> <td>&#92;(-12.25&#92;)</td> </tr> <tr> <td>&#92;(0.4&#92;)</td> <td>&#92;(-4.704&#92;)</td> <td>&#92;(-11.76&#92;)</td> </tr> <tr> <td>&#92;(0.3&#92;)</td> <td>&#92;(-3.381&#92;)</td> <td>&#92;(-11.27&#92;)</td> </tr> <tr> <td>&#92;(0.2&#92;)</td> <td>&#92;(-2.156&#92;)</td> <td>&#92;(-10.78&#92;)</td> </tr> <tr> <td>&#92;(0.1&#92;)</td> <td>&#92;(-1.029&#92;)</td> <td>&#92;(-10.29&#92;)</td> </tr> </tbody> </table>

As point $Q$ is moved towards point $P$, we see that the slope of the secant becomes more and more like the slope of the tangent. In the table of values, we've now gone from a slope of negative $14.7$ to a slope of $-10.29$ when point $Q$ is only $1/10$ of a unit of time from point $P$.

To get a better approximation, let's zoom in on the graph and move point $Q$ towards point $P$ at intervals of $0.01$ until point $Q$ is just right of point $P$.

![](../../../assets/cemc/calculus-and-vectors/5baff0ff-fallingpebbleapproximatingslopetangentright10.png)

<table> <tbody> <tr> <td>&#92;&#91;&#92;Delta t&#92;&#93;&#92;&#91;(t&#95;Q-t&#95;P)&#92;&#93;</td> <td>&#92;&#91;&#92;Delta h&#92;&#93;&#92;&#91;(h&#95;Q-h&#95;P)&#92;&#93;</td> <td>&#92;(m&#95;{PQ}=&#92;dfrac{&#92;Delta h}{&#92;Delta t}&#92;)</td> </tr> <tr> <td>&#92;(0.1&#92;)</td> <td>&#92;(-1.029&#92;)</td> <td>&#92;(-10.29&#92;)</td> </tr> <tr> <td>&#92;(0.09&#92;)</td> <td>&#92;(-0.92169&#92;)</td> <td>&#92;(-10.241&#92;)</td> </tr> <tr> <td>&#92;(0.08&#92;)</td> <td>&#92;(-0.81536&#92;)</td> <td>&#92;(-10.192&#92;)</td> </tr> <tr> <td>&#92;(0.07&#92;)</td> <td>&#92;(-0.71001&#92;)</td> <td>&#92;(-10.143&#92;)</td> </tr> <tr> <td>&#92;(0.06&#92;)</td> <td>&#92;(-0.60564&#92;)</td> <td>&#92;(-10.094&#92;)</td> </tr> <tr> <td>&#92;(0.05&#92;)</td> <td>&#92;(-0.50225&#92;)</td> <td>&#92;(-10.045&#92;)</td> </tr> <tr> <td>&#92;(0.04&#92;)</td> <td>&#92;(-0.39984&#92;)</td> <td>&#92;(-9.996&#92;)</td> </tr> <tr> <td>&#92;(0.03&#92;)</td> <td>&#92;(-0.29841&#92;)</td> <td>&#92;(-9.947&#92;)</td> </tr> <tr> <td>&#92;(0.02&#92;)</td> <td>&#92;(-0.19796&#92;)</td> <td>&#92;(-9.898&#92;)</td> </tr> <tr> <td>&#92;(0.01&#92;)</td> <td>&#92;(-0.09849&#92;)</td> <td>&#92;(-9.849&#92;)</td> </tr> </tbody> </table>

We now have values for the slope of the secant, $PQ$, as point $Q$ approaches point $P$ on the right side.

So we started with the slope of the secant at $-10.29$. When we are only $\dfrac{1}{100}$ of a unit of time from a point $P$, we see that the slope of the secant is $-9.849$. We are approaching somewhere the value of $-9.8$. But is it $-9.8$? Well, how can we convince ourselves of our approximation?

Let's now choose a point $Q$ to the left of point $P$ to observe how the slope of the secant approaches the slope of the tangent from the left side. Again, we know that as point $Q$ approaches point $P$, the slope of the secant approaches the slope of the tangent.

Let's begin at $Q~(0.5, 28.79)$ and move point $Q$ towards point $P$ at intervals of $0.1$.

![A graph comparing the secant PQ to the tangent at point P, as Q approaches P from the left.](../../../assets/cemc/calculus-and-vectors/6024d737-fallingpebbleapproximatingslopetangentleft5.png)

<table> <tbody> <tr> <td>&#92;&#91;&#92;Delta t&#92;&#93;&#92;&#91;(t&#95;Q-t&#95;P)&#92;&#93;</td> <td>&#92;&#91;&#92;Delta h&#92;&#93;&#92;&#91;(h&#95;Q-h&#95;P)&#92;&#93;</td> <td>&#92;(m&#95;{PQ}=&#92;dfrac{&#92;Delta h}{&#92;Delta t}&#92;)</td> </tr> <tr> <td>&#92;(-0.5&#92;)</td> <td>&#92;(3.675&#92;)</td> <td>&#92;(-7.35&#92;)</td> </tr> <tr> <td>&#92;(-0.4&#92;)</td> <td>&#92;(3.136&#92;)</td> <td>&#92;(-7.84&#92;)</td> </tr> <tr> <td>&#92;(-0.3&#92;)</td> <td>&#92;(2.499&#92;)</td> <td>&#92;(-8.33&#92;)</td> </tr> <tr> <td>&#92;(-0.2&#92;)</td> <td>&#92;(1.764&#92;)</td> <td>&#92;(-8.82&#92;)</td> </tr> <tr> <td>&#92;(-0.1&#92;)</td> <td>&#92;(0.931&#92;)</td> <td>&#92;(-9.31&#92;)</td> </tr> </tbody> </table>

The first slope of the secant is $-7.35$. As we move point $Q$ towards point $P$, when we are only $\dfrac{1}{10}$ of a unit of time from point $P$, we see that the slope of the secant is $-9.31$. This is a better approximation of the slope of the tangent.

Zooming in on the graph, let's move point $Q$ towards point $P$ at intervals of $0.01$ until point $Q$ is just left of point $P$.

![](../../../assets/cemc/calculus-and-vectors/a7287742-fallingpebbleapproximatingslopetangentleft15.png)

<table> <tbody> <tr> <td>&#92;&#91;&#92;Delta t&#92;&#93;&#92;&#91;(t&#95;Q-t&#95;P)&#92;&#93;</td> <td>&#92;&#91;&#92;Delta h&#92;&#93;&#92;&#91;(h&#95;Q-h&#95;P)&#92;&#93;</td> <td>&#92;(m&#95;{PQ}=&#92;dfrac{&#92;Delta h}{&#92;Delta t}&#92;)</td> </tr> <tr> <td>&#92;(-0.1&#92;)</td> <td>&#92;(0.931&#92;)</td> <td>&#92;(-9.31&#92;)</td> </tr> <tr> <td>&#92;(-0.09&#92;)</td> <td>&#92;(0.84231&#92;)</td> <td>&#92;(-9.359&#92;)</td> </tr> <tr> <td>&#92;(-0.08&#92;)</td> <td>&#92;(0.75264&#92;)</td> <td>&#92;(-9.408&#92;)</td> </tr> <tr> <td>&#92;(-0.07&#92;)</td> <td>&#92;(0.66199&#92;)</td> <td>&#92;(-9.457&#92;)</td> </tr> <tr> <td>&#92;(-0.06&#92;)</td> <td>&#92;(0.57036&#92;)</td> <td>&#92;(-9.506&#92;)</td> </tr> <tr> <td>&#92;(-0.05&#92;)</td> <td>&#92;(0.47775&#92;)</td> <td>&#92;(-9.555&#92;)</td> </tr> <tr> <td>&#92;(-0.04&#92;)</td> <td>&#92;(0.38416&#92;)</td> <td>&#92;(-9.604&#92;)</td> </tr> <tr> <td>&#92;(-0.03&#92;)</td> <td>&#92;(0.28959&#92;)</td> <td>&#92;(-9.653&#92;)</td> </tr> <tr> <td>&#92;(-0.02&#92;)</td> <td>&#92;(0.19404&#92;)</td> <td>&#92;(-9.702&#92;)</td> </tr> <tr> <td>&#92;(-0.01&#92;)</td> <td>&#92;(0.09751&#92;)</td> <td>&#92;(-9.751&#92;)</td> </tr> </tbody> </table>

OK, so let's recap. When point $Q$ was $\dfrac{1}{100}$ of a unit of time to the right of point $P$, the slope of the secant was $-9.849$. When point $Q$ was $\dfrac{1}{100}$ of a unit of time to the left of point $P$, the slope of the secant was $-9.751$.

We now have the progression of slopes for secant $PQ$ as $Q$ approaches $P$ from the left and right sides.

<table> <tbody> <tr> <td>&#92;&#91;&#92;Delta t&#92;&#93;&#92;&#91;(t&#95;Q-t&#95;P)&#92;&#93;</td> <td>&#92;&#91;&#92;Delta h&#92;&#93;&#92;&#91;(h&#95;Q-h&#95;P)&#92;&#93;</td> <td>&#92;(m&#95;{PQ}=&#92;dfrac{&#92;Delta h}{&#92;Delta t}&#92;)</td> </tr> <tr> <td>&#92;(0.07&#92;)</td> <td>&#92;(-0.71001&#92;)</td> <td>&#92;(-10.143&#92;)</td> </tr> <tr> <td>&#92;(0.06&#92;)</td> <td>&#92;(-0.60564&#92;)</td> <td>&#92;(-10.094&#92;)</td> </tr> <tr> <td>&#92;(0.05&#92;)</td> <td>&#92;(-0.50225&#92;)</td> <td>&#92;(-10.045&#92;)</td> </tr> <tr> <td>&#92;(0.04&#92;)</td> <td>&#92;(-0.39984&#92;)</td> <td>&#92;(-9.996&#92;)</td> </tr> <tr> <td>&#92;(0.03&#92;)</td> <td>&#92;(-0.29841&#92;)</td> <td>&#92;(-9.947&#92;)</td> </tr> <tr> <td>&#92;(0.02&#92;)</td> <td>&#92;(-0.19796&#92;)</td> <td>&#92;(-9.898&#92;)</td> </tr> <tr> <td>&#92;(&#92;textcolor{NavyBlue}{0.01}&#92;)</td> <td>&#92;(-0.09849&#92;)</td> <td>&#92;(&#92;textcolor{NavyBlue}{-9.849}&#92;)</td> </tr> <tr> <td>&#92;(&#92;textcolor{NavyBlue}{-0.01}&#92;)</td> <td>&#92;(0.09751&#92;)</td> <td>&#92;(&#92;textcolor{NavyBlue}{-9.751}&#92;)</td> </tr> <tr> <td>&#92;(-0.02&#92;)</td> <td>&#92;(0.19404&#92;)</td> <td>&#92;(-9.702&#92;)</td> </tr> <tr> <td>&#92;(-0.03&#92;)</td> <td>&#92;(0.28959&#92;)</td> <td>&#92;(-9.653&#92;)</td> </tr> <tr> <td>&#92;(-0.04&#92;)</td> <td>&#92;(0.38416&#92;)</td> <td>&#92;(-9.604&#92;)</td> </tr> <tr> <td>&#92;(-0.05&#92;)</td> <td>&#92;(0.47775&#92;)</td> <td>&#92;(-9.555&#92;)</td> </tr> <tr> <td>&#92;(-0.06&#92;)</td> <td>&#92;(0.57036&#92;)</td> <td>&#92;(-9.506&#92;)</td> </tr> <tr> <td>&#92;(-0.07&#92;)</td> <td>&#92;(0.66199&#92;)</td> <td>&#92;(-9.457&#92;)</td> </tr> </tbody> </table>

By examining how the slopes of the secants change as we approach the middle of the table, our best approximation for the slope of the tangent is $-9.8$ m/s, as this value lies between $-9.849$ and $-9.751$. However, this is still only an approximation of the slope of the tangent. We are not $100\%$ sure that this is actually the slope of the tangent. We will see a method of calculating this slope exactly in lessons to come.

### Check Your Understanding B

#### Question

Consider the equation $p(t) = 5t^3 - t^2 + 5t, \quad 0 \le t \le 100$.

Let $p(t)$ denote a toy rocket's vertical distance (in meters) from ground at time $t$ (in seconds).

Answer the following questions.

<!-- -->

1.  What is $p$ at time $t=3$ in metres?

2.  What is $p$ at time $t=4$ in metres?

3.  What is the average rate of change of the distance between these two times in metres per second?

4.  What does a positive rate of change tell us about how the rocket is travelling?

    <!-- -->

    i.  The distance from the the ground is decreasing.
    ii. The distance from the the ground is increasing.

??? success "Answer"

    <!-- -->

    1.  $p=141$ metres at $t=3$

    2.  $p=324$ metres at $t=4$

    3.  $183$ metres per second

    4.  <!-- -->

        ii. The distance from the the ground is increasing.

    **Feedback**

    To find the distance at a particular time $t$, substitute the value of $t$ into the formula for $p(t)$.

    Thus, when $t=3$, $p(3) = 5(33) - (32) + 5(3) = 141$\
    and, when $t=4$, $p(4) = 5(43) - (42) + 5(4) = 324$.

    The average rate of change of the distance between $t=3$ and $t=4$ is equal to the change in distance over the change in time: $(324) - (141)4 - 3 = 183$.

### Check Your Understanding C

#### Question

Given the curve $y= 2x^2 + 4x - 5$, find the slope of the secant lines between $x=-2$ and each of the $x$-values below.

<!-- -->

a.  <!-- -->

    i.  $x=-2.1$
    ii. $x=-2.01$
    iii. $x=-1.99$
    iv. $x=-1.9$

b.  Using these values, come up with an approximation for the slope of the tangent line at the point $x=-2$.\
    What is the approximate slope of the tangent at the point $x=-2$?

??? success "Answer"

    <!-- -->

    a.  <!-- -->

        i.  The secant slope at $x=-2.1$ is $-4.2 \pm 0.01$.
        ii. The secant slope at $x=-2.01$ is $-4.02 \pm 0.01$.
        iii. The secant slope at $x=-1.99$ is $-3.98 \pm 0.01$.
        iv. The secant slope at $x=-1.9$ is $-3.8 \pm 0.01$.

    b.  The approximate slope of the tangent at the point $x=-2$ is $-4 \pm 0.01$

    **Feedback**

    Using the formula $y = 2x^2 + 4x - 5$ we can find the corresponding $y$-values for each $x$-value, as shown in the table below:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $x$-value | $-2.1$ | $-2.01$ | $-1.99$ | $-1.9$ |
    | $y$-value | $-4.58$ | $-4.9598$ | $-5.0398$ | $-5.38$ |

    From this, we can calculate the slope of the secant between $x=-2$ and all the other $x$-values, as shown in the following table:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $x$-value | $-2.1$ | $-2.01$ | $-1.99$ | $-1.9$ |
    | secant slope | $-4.2$ | $-4.02$ | $-3.98$ | $-3.8$ |

    Then, to find an approximate value for the slope of the tangent, we take the average of the two closest secant slope values:

    $\text{Slope} \approx \dfrac{(-3.98)+(-4.02)}{2} = -4$

## Lesson Part 6

### Rates of Change

#### Calculating the Average Rate of Change for Any Function

So to recap, in calculating the average rate of change of any function, the average rate of change between two points is calculated by finding the slope of the secant between these two points on the curve.

The point $P~(a,f(a))$ is a point on the function $y=f(x)$.

A second point, $Q$, that is a horizontal displacement, $h$, away from $P$ has coordinates $Q~(a+h, f(a+h))$.

![A graph showing the average rate of change between points P and Q.](../../../assets/cemc/calculus-and-vectors/86e2fa86-avgratefunction.png)

We know how to calculate the slope of the secant. The slope of the secant is calculated by the difference of the $y$'s divided by the difference of the $x$'s. So in this case the slope of the secant is calculated by

$$
m_{secant} = \dfrac{f(a+h)-f(a)}{(a+h)-a}
$$

We can simplify the denominator in this expression to simply just be $h$.

$$
m_{secant} = \dfrac{f(a+h)-f(a)}{h}
$$

Mathematicians refer to this formula as the difference quotient.

#### Calculating the Instantaneous Rate of Change for Any Function

The instantaneous rate of change at a point is calculated from the slope of the tangent at that point.

We have seen that the slope of the tangent can be approximated by considering the slopes of the secants from the point of tangency to nearby points.

![A graph showing the instantaneous rate of change at point P.](../../../assets/cemc/calculus-and-vectors/2ffaf717-instratefunction.png)

In general, to find the slope of the tangent to the function $y=f(x)$ at point $(a,f(a))$, choose a point that is a close horizontal displacement, $h$, away.

This point has coordinates $(a+h, f(a+h))$.

The slope of the tangent is found by considering the slopes of secants as point $Q$ moves closer to point $P$.

In other words, the horizontal displacement between points $Q$ and $P$ approaches $0$, meaning it is getting smaller and smaller and smaller. Thus we can use limits to show the formula for calculating the slope of the tangent.

The slope is defined by

$$
m_{tangent} = \lim_{h \to 0} \frac{f(a+h)-f(a)}{(a+h)-a}
$$

the limit of the difference quotient.

Again, we know that the denominator in this case can be simplified to just simply be $h$. Here, we are performing the limit on the difference quotient.

### Summary

In summary, we have the following theorem that can be used to find the slope of a tangent line.

Suppose $f(x)$ is defined on an open interval containing $c$, where $\Delta y$ is defined to be $f(c+h)-f(c)$, and $\Delta x$ is defined to be $(c+h)-c=h$. Then if

$$
\lim_{h \to 0} \frac{\Delta y}{\Delta x} = \lim_{h \to 0} \frac{f(c+h)-f(c)}{h}
$$

exists, the line passing through $(c,f(c))$ with slope $m$, equal to this limit, is the tangent to the graph of $f(x)$ at the point $(c,f(c))$.

## Lesson Part 7

### Examples

#### Example 1

Let's try the following example together.

Approximate the slope of the tangent to the curve $f(x)=\sqrt{x^2-25}$ at $x=8$.

??? success "Solution"

    We have seen how to use the slopes and the secants between points to approximate the slope of the tangent. Let's do that here.

    Calculate the slopes of secants from point $P$ where $x=8$ to points $Q$ which are nearby, by adding and subtracting $0.1$, $0.01$, and $0.001$ from $x=8$, to get values of $x$ to the right and left of point $P$.

    Again, we will use a table to organize our values. Now the tangent is drawn when $x = 8$. So this is point $P$. This is the point that remains fixed throughout all of our calculations. So the slope of secant between a point $Q$ and point $P$, will be calculated by $m=\dfrac{f(x_Q)-f(8)}{x_Q-8}$.

    The completed table of values should be as follows:

    |   |   |   |
    | --- | --- | --- |
    | $x_Q$ | $f(x_Q)=\sqrt{x_Q^2-25}$ | Slope of Secant $PQ$ |
    | $7.9$ | $6.11637147$ | $1.28626525$ |
    | $7.99$ | $6.2321826$ | $1.281539517$ |
    | $7.999$ | $6.24371692$ | $1.281076564$ |
    | $8.001$ | $6.24627897$ | $1.280973918$ |
    | $8.01$ | $6.25780313$ | $1.28051305$ |
    | $8.1$ | $6.37259759$ | $1.275995881$ |

    By examining the table of values and slopes of secant, we see that as point $Q$ approaches point $P$ from the left and right side, the slope of the secant appears to approach the value $1.281$ approximately. So this is the value that we will use for the slope of the tangent.

#### Example 2

Calculate the slope of the tangent to the curve $f(x)=x^2-6$ at $x=2$.

??? success "Solution"

    We want to calculate the slope of the tangent at $x = 2$. So our point of tangency is $(2,f(2))$. Let's label this as point $P$. Now let's choose another point, say point $Q$, that has a displacement away from point $P$. It's coordinates would be $(2 + h,f(2+h))$.

    If $P$ is the point $(2,f(2))$ and $Q$ is $(2+h, f(2+h))$, then the slope of the secant is

    $$
    \begin{align*}m_{secant}&=\dfrac{\Delta f(x)}{\Delta x}\\ &=\dfrac{f(x_Q)-f(x_P)}{x_Q-x_P}\\ &=\dfrac{((2+h)^2-6)-((2)^2-6)}{(2+h)-2}\\ &=\dfrac{((h^2+4h+4)-6)-(4-6)}{h}\\ &=\dfrac{h^2+4h}{h}\\ &=h+4\end{align*}
    $$

    We subtracted the $y$-coordinate of point $P$ from point $Q$ and we subtracted the $x$-coordinates. We then expanded and simplified the numerator. Notice the common factor of $h$ in both terms in the numerator. We removed this common factor and canceled it with the denominator. Since we know $h$ is not $0$, it is approaching $0$, we have the expression $h + 4$.

    As point $Q$ approaches $P$, the value $h$ that was added to $x$ becomes very small (i.e., approaches $0$).

    Thus, the slope of the tangent to any point on the function is found by calculating the limit as $h$ approaches $0$ for the slope of the secant. Well, we know that the slope of the secant has been reduced to the expression $h + 4$, so if $h$ was getting very, very close to $0$, imagine $0.1$, $0.01$, $0.00001$. If we were to add this value to $4$, essentially we have just $4$. So we can really think of this as directly substituting $0$ in for $h$, even though $h$ is not equal to $0$, but it's really really close. If we add that amount to $4$, we have the answer $4$.

    Putting it all together, we have

    $$
    \begin{align*}m_{tangent}&=\displaystyle\lim_{h \to 0} m_{secant}\\ &=\displaystyle\lim_{h \to 0} (h+4)\\ &=(0)+4\\ &=4\end{align*}
    $$

    Thus, the slope the tangent is 4.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 4: Check Your Understanding A | Question 01 |
| Lesson Part 5: Check Your Understanding B | Question 04 |
| Lesson Part 5: Check Your Understanding C | Question 05 |

## Review

### Question 01

Examine the graph below.

![Polynomial function, described in detail below.](../../../assets/cemc/calculus-and-vectors/71c82b67-01-review-question.png)

**Image Description:** A polynomial function originating from the fourth quadrant and ending in the fourth quadrant with zeros at approximately $x = 1$, $x=4.25$, $x = 6.5$ and $x = 8.25$. The function has local maximums at point $B$, $(2,23)$, and $(7.5, 5)$, and a local minimum at $(5.25, -5)$.

<!-- -->

-   The slope at Point $A$ is $50$
-   The slope at Point $B$ is at $0$
-   The slope at Point $C$ is at $-10$
-   The slope at Point $D$ is at $5$
-   The slope at Point $E$ is at $-20$

<!-- -->

a.  What is the point whose tangent line has the steepest positive slope?
b.  What is the point whose tangent line has the steepest negative slope?
c.  What is the point at which the tangent line has zero slope?

??? success "Answer"

    <!-- -->

    a.  Point $A$ has a tangent line with the steepest positive slope.
    b.  Point $E$ has a tangent line with the steepest negative slope.
    c.  Point $B$ has a tangent line with zero slope.

    **Feedback**

    If you were to draw a tangent line at each of the points $A$, $B$, $C$, $D$ and $E$, you would find the line with the steepest positive slope at $A$, the line with the steepest negative slope at $E$, and a horizontal line at $B$.

### Question 02

Consider the tangent lines at each of the labeled points in the following graph.

![Polynomial function, described in detail below.](../../../assets/cemc/calculus-and-vectors/08fa677a-02-review-question.png)

**Image Description:** A polynomial function originating from the third quadrant and ending in the first quadrant with zeros at approximately $x = 0$, $x=6.5$, $x = 6.5$ and $x = 7.75$. The function has local maximums at $(0.75,75)$, and point $C$, $(5, 200)$, and a local minimums at $(2, 50)$, and $(7, -100)$.

<!-- -->

-   Point $A$ is at $(1.5, 75)$ and whose tangent line has a small negative slope.
-   Point $B$ is at $(3, 85)$ and whose tangent line has a small positive slope.
-   Point $C$ is at $(5, 200)$ and whose tangent line has a horizational slope.
-   Point $D$ is at $(6.5, 0)$ and whose tangent line has a negative slope.
-   Point $E$ is at $(8.5, 200)$ and whose tangent line has a large positive slope.

Match each labeled point with the corresponding slopes listed below. Select the 'best answer' for each point.

<!-- -->

a.  A slope of $-6$
b.  A slope of $-2$
c.  A slope of $0$
d.  A slope of $4$
e.  A slope of $15$

??? success "Answer"

    <!-- -->

    1.  Point $D$ has a slope of $-6$.
    2.  Point $A$ has a slope of $-2$.
    3.  Point $C$ has a slope of $0$.
    4.  Point $B$ has a slope of $4$.
    5.  Point $E$ has a slope of $15$.

    **Feedback**

    Imagine what the tangent line looks like at each labeled point. Assign the slopes based on relative steepness and direction of the lines.

### Question 03

Examine the following graph.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/6f35091b-03-review-question.png)

**Image Description:** A polynomial function originating from the second quadrant and ending in the first quadrant with zeros at $x = -3$, $x=-1$, $x = 2$ and $x = 5$. The function has a local maximum at $(0.5,9)$, and local minimums at $(-2.25, -8)$, and point $D$, $(4, -17)$.

<!-- -->

-   Point $A$ is at $(-3.5, 10)$ and whose tangent line has a slope of $-15$.
-   Point $B$ is at $(-1.5, -4.5)$ and whose tangent line has a slope of $5$.
-   Point $C$ is at $(1, 8)$ and whose tangent line has a slope of $-2$.
-   Point $D$ is at $(4, -17)$ and whose tangent line has a slope of $0$.
-   Point $E$ is at $(5.5, 18)$ and whose tangent line has a slope of $50$.

Rank the following numerical values from greatest (most positive) to least (most negative). Use the numbers 1-5 where 1 is the greatest value and 5 is the least value.

<!-- -->

-   Average rate of change from $A$ to $B$
-   Instantaneous rate of change at $D$
-   Slope of the secant $BC$
-   Slope of the tangent at $C$
-   Average rate of change from $D$ to $E$

??? success "Answer"

    The numerical values from greatest (most positive) to least (most negative) are given below.

    <!-- -->

    1.  Average rate of change from $D$ to $E$, $m = 23.\bar{3}$
    2.  Slope of the secant $BC$, $m = 5$
    3.  Instantaneous rate of change at $D$, $m = 0$
    4.  Slope of the tangent at $C$, $m = -2$
    5.  Average rate of change from $A$ to $B$, $m = -7.25$

    **Feedback**

    The average rate of change from $A$ to $B$ is the same as the slope of the secant $AB$.\
    The average rate of change from $D$ to $E$ is the same as the slope of the secant $DE$.\
    The instantaneous rate of change at $D$ is the same as the slope of the tangent at $D$.

    The answer can be found by using a straight edge to visualize each line described in the question, and comparing their relative slopes.

### Question 04

Consider the equation $p(t) = 5t^3 - t^2 + 5t, \quad 0 \le t \le 100$.

Let $p(t)$ denote a toy rocket's vertical distance (in meters) from ground at time $t$ (in seconds).

Answer the following questions.

<!-- -->

1.  What is $p$ at time $t=3$ in metres?

2.  What is $p$ at time $t=4$ in metres?

3.  What is the average rate of change of the distance between these two times in metres per second?

4.  What does a positive rate of change tell us about how the rocket is travelling?

    <!-- -->

    i.  The distance from the the ground is decreasing.
    ii. The distance from the the ground is increasing.

??? success "Answer"

    <!-- -->

    1.  $p=141$ metres at $t=3$

    2.  $p=342$ metres at $t=4$

    3.  $183$ metres per second

    4.  <!-- -->

        ii. The distance from the the ground is increasing.

    **Feedback**

    To find the distance at a particular time $t$, substitute the value of $t$ into the formula for $p(t)$.

    Thus, when $t=3$, $p(3) = 5(33) - (32) + 5(3) = 141$\
    and, when $t=4$, $p(4) = 5(43) - (42) + 5(4) = 324$.

    The average rate of change of the distance between $t=3$ and $t=4$ is equal to the change in distance over the change in time: $(324) - (141)4 - 3 = 183$.

### Question 05

Given the curve $y= 2x^2 + 4x - 5$, find the slope of the secant lines between $x=-2$ and each of the $x$-values below.

<!-- -->

a.  <!-- -->

    i.  $x=-2.1$
    ii. $x=-2.01$
    iii. $x=-1.99$
    iv. $x=-1.9$

b.  Using these values, come up with an approximation for the slope of the tangent line at the point $x=-2$.\
    What is the approximate slope of the tangent at the point $x=-2$?

??? success "Answer"

    <!-- -->

    a.  <!-- -->

        i.  The secant slope at $x=-2.1$ is $-4.2 \pm 0.01$.
        ii. The secant slope at $x=-2.01$ is $-4.02 \pm 0.01$.
        iii. The secant slope at $x=-1.99$ is $-3.98 \pm 0.01$.
        iv. The secant slope at $x=-1.9$ is $-3.8 \pm 0.01$.

    b.  The approximate slope of the tangent at the point $x=-2$ is $-4 \pm 0.01$

    **Feedback**

    Using the formula $y = 2x^2 + 4x - 5$ we can find the corresponding $y$-values for each $x$-value, as shown in the table below:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $x$-value | $-2.1$ | $-2.01$ | $-1.99$ | $-1.9$ |
    | $y$-value | $-4.58$ | $-4.9598$ | $-5.0398$ | $-5.38$ |

    From this, we can calculate the slope of the secant between $x=-2$ and all the other $x$-values, as shown in the following table:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $x$-value | $-2.1$ | $-2.01$ | $-1.99$ | $-1.9$ |
    | secant slope | $-4.2$ | $-4.02$ | $-3.98$ | $-3.8$ |

    Then, to find an approximate value for the slope of the tangent, we take the average of the two closest secant slope values:

    $\text{Slope} \approx \dfrac{(-3.98)+(-4.02)}{2} = -4$

## Exercises

1.  An ambulance is called to the scene of an accident $4$ kilometres away from the ambulance station. The distance, in kilometres, that the ambulance has traveled to the scene, $t$ seconds after leaving the station, is given in the following table:

    |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | **Time** (s) | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ |
    | **Distance** (km) | $0$ | $0.5$ | $1.5$ | $1.75$ | $2.75$ | $3.25$ | $4.0$ |

    <!-- -->

    a.  Over which $30$-second interval(s) did the ambulance travel the fastest?
    b.  Over which $30$-second interval(s) did the ambulance travel the slowest?
    c.  Determine the average speed of the ambulance, in kilometres per hour, over its entire trip to the accident.

2.  An egg is dropped from a third story window. The distance between the egg and the ground $t$ seconds after the egg is dropped is observed at various times and recorded in given table.

    |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- |
    | **Time** (s) | $0$ | $0.64$ | $0.90$ | $1.11$ | $1.28$ | $1.43$ |
    | **Distance** (m) | $10$ | $8$ | $6$ | $4$ | $2$ | $0$ |

    <!-- -->

    a.  The distance between the egg and the ground is decreasing with respect to time. Is the distance changing at a constant rate? Explain.
    b.  What is the average rate of change of the distance between the egg and the ground over the entire egg drop?
    c.  Over which of the five time intervals is the average rate of change of the distance between the egg and the ground the largest in magnitude?
    d.  Estimate the velocity of the egg $1.11$ seconds after the drop.

3.  Determine the slope of the secant to the given curve between the specified values of $x$.

    <!-- -->

    a.  $y = x^{2} -3, ~ x=1, ~x=3$
    b.  $y = 2^{x}-4, ~ x=2,~ x=3$
    c.  $y = 2x^{2}+8x - x^{3}, ~ x=0,~ x=2$
    d.  $y = 2 \sqrt{x+3}, ~ x=-2, ~x=6$
    e.  $y = \dfrac{1}{x-2}, ~ x=\dfrac{5}{2},~ x=3$
    f.  $y = \sin(x), ~ x=\dfrac{\pi}{2},~ x=\pi$

4.  Approximate the slope of the tangent to the given curve at the specified value of $x$, by finding the slopes of the secant lines between $x$ and each of the points $x \pm 0.1, x \pm 0.01,$ and $x \pm 0.001$.

    <!-- -->

    a.  $y= 3 - x^{2}, ~x=1$
    b.  $y = 3^{x} +1,~ x=2$
    c.  $y= \sqrt{2+x},~ x=0$
    d.  $y = \cos(2x),~ x=\frac{\pi}{2}$

5.  Find the exact value of the slope of the tangent to the given curve at the specified value of $x$. For part b) and part e), compare your answer to the approximation found in Exercise 4.

    <!-- -->

    a.  $y = x- \dfrac{1}{2},~ x=-1$
    b.  $y = 3-x^{2},~ x=1$
    c.  $y = 2x^{2} +1,~ x=3$
    d.  $y = -5x^{2} + 30x + 2,~ x=4$
    e.  $y = \sqrt{2+x},~ x=0$

6.  The altitude of a rock climber $t$ hours after she begins her ascent up a mountain is modelled by the equation $a(t) = -10t^{2} + 60t$, where the altitude, $a(t)$, is measured in metres.

    <!-- -->

    a.  Determine the altitude of the rock climber $2$ hours after she begins her climb.
    b.  Determine the altitude of the rock climber $3$ hours after she begins her climb.
    c.  Determine the average rate of change of the altitude of the rock climber between $2$ and $3$ hours after she begins her climb.
    d.  Determine the instantaneous rate of change of the altitude of the rock climber 3 hours after she begins her climb.
    e.  What is the significance of the instantaneous rate of change value found in part d)? Explain what this value tells us about the rock climber's travel at this point.

7.  A particle is traveling back and forth along a straight path. The particle is released at $t=0$, and the position, s(t), of the particle relative to its starting position, at time $t \geq 0$ (in seconds), is given by the formula $s(t)= t^{3} -5 t^{2} +4t$ (in metres). If $s(t) \gt 0$, then the particle is $\left\lvert s(t)\right\rvert$ metres *ahead* of its starting position at time t; if $s(t) \lt 0$ then the particle is $\left\lvert s(t) \right\rvert$ metres *behind* its starting position at time $t$.

    <!-- -->

    a.  Calculate $s(1)$. What is the physical interpretation of this value?
    b.  Calculate $s(2)$. What is the physical interpretation of this value?
    c.  Determine the average rate of change of the particle's position, relative to its starting position, between $1$ and $2$ seconds.
    d.  What does a negative average rate of change tell us about how the particle is traveling?
    e.  Estimate the instantaneous rate of change of the particle's position, relative to its starting position, $2$ seconds after it is released.

8.  A glass of cold water is removed from the fridge and left on the kitchen counter. The temperature of the water, $t$ minutes after being placed on the counter, is measured at various times and the data is recorded in the following table.

    |   |   |
    | --- | --- |
    | **Time**<br> (min) | **Temperature**<br> ($\phantom{.}^{\circ}\text{C}$) |
    | $0$ | $6$ |
    | $1$ | $8$ |
    | $4$ | $10$ |
    | $9$ | $12$ |
    | $16$ | $14$ |
    | $25$ | $16$ |
    | $36$ | $18$ |

    <!-- -->

    a.  Graph this data.

    b.  Observe that the temperature of the water is increasing over time. Is the temperature increasing at a constant rate? Explain.

    c.  Determine the average rate of change of the temperature of the water between $4$ and $9$ minutes, and between $9$ and $1 6$ minutes.

    d.  Over which interval(s) is the average rate of change of the temperature of the water the highest? Justify your answer both numerically and graphically.

    e.  Estimate the instantaneous rate of change of the temperature of the water $9$ minutes after it has been placed on the table, using the following methods:

        <!-- -->

        i.  Average the rate of change data collected in part c).
        ii. Draw a smooth curve through the data points on the graph, and sketch the tangent line to the curve at $t = 9$. Estimate the slope of this tangent line.

    f.  The given data points lie on a curve of the form $T(t) = a\sqrt{t} +b$ for some integers $a$ and $b$.

        <!-- -->

        i.  Using the given table of data, find the values of $a$ and $b$.
        ii. Find the instantaneous rate of change of the temperature of the water at $t=9$, and compare this value with the answers from e).

9.  The path of a robot along a track is modelled by the curve $y = 4x^{2} + 6$. As the robot moves, it passes through the point $P~(-1,10)$. At this point, it attempts to shoot a ball at a target located at the point $\left(\frac{1}{4}, 0\right)$. If the ball travels along the tangent line to the curve at point $P$, will the ball hit the target? Support your answer with a sketch.

10. On an evening walk, a man passes under a streetlight and notices that the length of his shadow increases as he walks away from the base of the streetlight. If the man is $1.75~\text{m}$ tall and the streetlight is $6~\text{m}$ tall, determine how the length of the man's shadow is changing, in terms of the rate at which he is walking away from the streetlight. Support your answer with a diagram.

??? success "Answers"

    1.  <!-- -->

        a.  $30$ to $60$ and $90$ to $120$
        b.  $60$ to $90$
        c.  $80~\text{km/h}$

    2.  <!-- -->

        a.  The distance is not changing at a constant rate. The average rate of change of the distance over the interval $0 \leq t \leq 0.64$ is $-3.125~\text{ m/s}$; the average rate of change of the distance over the interval $0.64 \leq t \leq 0.90$ is $\approx -7.692~\text{ m/s}$
        b.  $\approx -6.993 \text{ m/s}$
        c.  Largest (in magnitude) over the time interval $1.28 \leq t \leq 1.43$
        d.  Approximately $-10.645~\text{ m/s}$

    3.  <!-- -->

        a.  $4$
        b.  $4$
        c.  $8$
        d.  $\dfrac{1}{2}$
        e.  \-$2$
        f.  $-\dfrac{2}{\pi}$

    4.  <!-- -->

        a.  $m_{tangent} \approx -2$
        b.  $m_{tangent} \approx 9.8875$
        c.  $m_{tangent} \approx 0.35355$
        d.  $m_{tangent} \approx 0$

    5.  <!-- -->

        a.  $1$
        b.  $-2$
        c.  $12$
        d.  $-10$
        e.  $\dfrac{1}{2\sqrt{2}} = \dfrac{\sqrt{2}}{4}$

    6.  <!-- -->

        a.  $80~\text{m}$
        b.  $90~\text{m}$
        c.  $10~\text{m/h}$
        d.  $0~\text{m/h}$
        e.  The rock climber stops her ascent at $t = 3$ and then starts descending.

    7.  <!-- -->

        a.  $0$; the particle is back at its starting position $1$ second after being released.
        b.  $-4$; the particle is $4$ metres behind its starting position $2$ seconds after being released.
        c.  $-4~\text{m/s}$
        d.  The particle is moving backwards.
        e.  $-4$

    8.  <!-- -->

        a.  ![Graph of points given in question.](../../../assets/cemc/calculus-and-vectors/e459b234-answer-solution8a.png)

        b.  Not increasing at a constant rate; average rate of change between $0$ and $1$ minute is $\frac{8 - 6}{1 - 0} = 2^\circ \text{C/min}$, between $1$ and $4$ minutes is $\frac{10 - 8}{4 - 1} = \frac{2}{3}^\circ\text{C/min}$.

        c.  The average rate of change between $4$ and $9$ minutes is $\frac{2}{5}$. Average rate of change between $9$ and $16$ minutes is $\frac{2}{7}$.

        d.  Between $0$ and $1$ minute.

        e.  <!-- -->

            i.  $0.34$
            ii. $\frac{1}{3}$ ![Smooth curve drawn through point plot in 8a; tangent line drawn to curve at (9, 12)](../../../assets/cemc/calculus-and-vectors/3e086ac2-answer-solution8eii.png)

        f.  <!-- -->

            i.  $b = 6$, $a = 2$.
            ii. $\frac{1}{3}$

    9.  The equation of the tangent line is $y = -8x + 2$. Yes, the ball does hit the target.

    10. The length of the shadow is increasing at $\dfrac{7}{17}$ times the rate at which the man is walking away from the streetlight.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The distance is not changing at a constant rate. The average rate of change of the distance over the interval $0 \leq t \leq 0.64$ is

            $$
            \frac{8-10}{0.64-0} = \frac{-2}{0.64} = -3.125~\text{ m/s}
            $$

            while the average rate of change of the distance over the interval $0.64 \leq t \leq 0.90$ is

            $$
            \frac{6-8}{0.90-0.64} = \frac{-2}{0.26} \approx -7.692~\text{ m/s}
            $$

            In fact, since the time intervals are decreasing in length while the distance covered is remaining constant, the average rate of change is increasing in magnitude as time goes on.

        b.  The average rate of change over the entire drop is $\frac{0 - 10}{1.43 - 0} = \frac{-10}{1.43} \approx -6.993 \text{ m/s}$.

        c.  By the argument from a) since the intervals of distance are constant while the time intervals are decreasing in length, the average rate of change is the largest (in magnitude) over the $5^{th}$ time interval $1.28 \leq t \leq 1.43$. The average rate of change over this interval is $\frac{0-2}{1.43 - 1.28} = \frac{-2}{0.15} = -13.\overline{3}~\text{m/s}$.

        d.  The velocity after $1.11$ seconds is the instantaneous rate of change of the distance at $t =1.11$. The average rate of change over the interval $0.9 \leq t \leq 1.11$ is $\frac{-2}{1.11-0.9} = -\frac{2}{0.21} \approx -9.524$ and the average rate of change over the interval $1.11 \leq t \leq 1.28$ is $\frac{-2}{1.28-1.11} = -\frac{2}{0.17} \approx -11.765$. We expect the instantaneous rate of change at $t=1.11$ to be somewhere in between these two values, so we average the values to get

            $$
            v(1.11) \approx \frac{1}{2}(-9.524 + -11.765) = -10.645~\text{ m/s}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Let $f(x) = 3-x^{2}$.

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $x_{P}$ | $x_{Q}$ | $f(x_{P})$ | $f(x_{Q})$ | $m_{\text{secant}} = \dfrac{f(x_{Q}) - f(x_{P})}{x_{Q} - x_{P}}$ |
            | $1$ | $1.1$ | $2$ | $1.79$ | $\frac{1.79 - 2}{1.1 - 1} = -2.1$ |
            | $1$ | $1.01$ | $2$ | $1.9799$ | $\frac{1.9799 - 2}{1.01 - 1} = -2.01$ |
            | $1$ | $1.001$ | $2$ | $1.997999$ | $\frac{1.997999 - 2}{1.001 - 1} = -2.001$ |
            | $1$ | $0.999$ | $2$ | $2.001999$ | $\frac{2.001999 - 2}{0.999 - 1} = -1.999$ |
            | $1$ | $0.99$ | $2$ | $2.0199$ | $\frac{2.0199 - 2}{0.99 - 1} = -1.99$ |
            | $1$ | $0.9$ | $2$ | $2.19$ | $\frac{2.19 - 2}{0.9 - 1} = -1.9$ |

            Estimating, $m_{tangent} \approx \frac{1}{2}(-2.001 + -1.999) =-2$.

        b.  Let $f(x) = 3^x + 1$.

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $x_{P}$ | $x_{Q}$ | $f(x_{P})$ | $f(x_{Q})$ | $m_{\text{secant}} = \dfrac{f(x_{Q}) - f(x_{P})}{x_{Q} - x_{P}}$ |
            | $2$ | $2.1$ | $10$ | $11.045 \ldots$ | $\frac{11.045 - 10}{2.1 - 2} \approx 10.451$ |
            | $2$ | $2.01$ | $10$ | $10.099 \ldots$ | $\frac{10.099 - 10}{2.01 - 2} \approx 9.942$ |
            | $2$ | $2.001$ | $10$ | $10.009 \ldots$ | $\frac{10.099 - 10}{2.001 - 2} \approx 9.893$ |
            | $2$ | $1.999$ | $10$ | $9.990 \ldots$ | $\frac{9.990 - 10}{1.999 - 2} \approx 9.882$ |
            | $2$ | $1.99$ | $10$ | $9.901 \ldots$ | $\frac{9.901 - 10}{1.99 - 2} \approx 9.833$ |
            | $2$ | $1.9$ | $10$ | $9.063 \ldots$ | $\frac{9.063 - 10}{1.9 - 2} \approx 9.364$ |

            Estimating, $m_{tangent} \approx \frac{1}{2}(9.893 + 9.882) = 9.8875$.

        c.  Let $f(x) = \sqrt{2 + x}$.

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $x_{P}$ | $x_{Q}$ | $f(x_{P})$ | $f(x_{Q})$ | $m_{\text{secant}} = \dfrac{f(x_{Q}) - f(x_{P})}{x_{Q} - x_{P}}$ |
            | $0$ | $0.1$ | $\sqrt{2}$ | $1.449 \ldots$ | $\frac{1.449 - \sqrt{2}}{0.1 - 0} \approx 0.3492$ |
            | $0$ | $0.01$ | $\sqrt{2}$ | $1.417 \ldots$ | $\frac{1.417 - \sqrt{2}}{0.01 - 0} \approx 0.3531$ |
            | $0$ | $0.001$ | $\sqrt{2}$ | $1.414 \ldots$ | $\frac{1.414 - \sqrt{2}}{0.001 - 0} \approx 0.3535$ |
            | $0$ | $-0.001$ | $\sqrt{2}$ | $1.413 \ldots$ | $\frac{1.413 - \sqrt{2}}{-0.001 - 0} \approx 0.3536$ |
            | $0$ | $-0.01$ | $\sqrt{2}$ | $1.410 \ldots$ | $\frac{1.410 - \sqrt{2}}{-0.01 - 0} \approx 0.3540$ |
            | $0$ | $-0.1$ | $\sqrt{2}$ | $1.378 \ldots$ | $\frac{1.378 - \sqrt{2}}{-0.1 - 0} \approx 0.3581$ |

            Estimating, $m_{tangent} \approx \frac{1}{2}(0.3535 + 0.3536) = 0.35355$.

        d.  Let $f(x) = \cos{(2x)}$.

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $x_{P}$ | $x_{Q}$ | $f(x_{P})$ | $f(x_{Q})$ | $m_{\text{secant}} = \dfrac{f(x_{Q}) - f(x_{P})}{x_{Q} - x_{P}}$ |
            | $\frac{\pi}{2}$ | $\frac{\pi}{2} + 0.1$ | $-1$ | $-0.9800 \ldots$ | $\approx 0.199$ |
            | $\frac{\pi}{2}$ | $\frac{\pi}{2} + 0.01$ | $-1$ | $-0.9998 \ldots$ | $\approx 0.020$ |
            | $\frac{\pi}{2}$ | $\frac{\pi}{2} + 0.001$ | $-1$ | $-0.9999 \ldots$ | $\approx 0.002$ |
            | $\frac{\pi}{2}$ | $\frac{\pi}{2} - 0.001$ | $-1$ | $-0.9999 \ldots$ | $\approx -0.002$ |
            | $\frac{\pi}{2}$ | $\frac{\pi}{2} - 0.01$ | $-1$ | $-0.9998 \ldots$ | $\approx -0.020$ |
            | $\frac{\pi}{2}$ | $\frac{\pi}{2} - 0.1$ | $-1$ | $-0.9800 \ldots$ | $\approx -0.199$ |

            Estimating, $m_{tangent} \approx \frac{1}{2}(0.002 + -0.002) = 0$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  $a(2) = -10(2)^{2} + 60(2) = -10(4) + 120 = -40 + 120 = 80~\text{m}$. The altitude of the rock climber $2$ hours after she begins her climb is $80~\text{m}$.

        b.  $a(3) = -10(3)^{2} + 60(3) = -10(9) + 180 = -90 + 180 = 90~\text{m}$. The altitude of the rock climber $2$ hours after she begins her climb is $90~\text{m}$.

        c.  The average rate of change of the altitude of the rock climber is given by

            $$
            \frac{a(3) - a(2)}{3-2} = \frac{90-80}{1} = 10~\text{m/h}
            $$

            The average rate of change of the altitude of the rock climber between $2$ and $3$ hours after she begins her climb is $10~\text{m/h}$.

        d.  The instantaneous rate of change of the climber's altitude at $t = 3$ can be calculated as follows:

            $$
            m_{tangent} = \lim_{h \rightarrow 0} \frac{a(3+ h) - a(3)}{(3+h) - 3}
            $$

            From part b), $a(3)$ is known, and

            $$
            \begin{align*} a(3+ h) &= -10(3+h)^{2}+60(3+h) \\ &= -10(9 + 6h + h^{2}) + 180 + 60h \\ &= -90 - 60h - 10h^{2} + 180 + 60h \\ &= 90 - 10h^{2} \\ \end{align*}
            $$

            Substituting this expression into the formula for the slope of the tangent,

            $$
            \begin{align*} m_{tangent} &= \lim_{h \rightarrow 0} \frac{a(3+ h) - a(3)}{(3+h) - 3}\\ &= \lim_{h \rightarrow 0} \frac{\left[90- 10h^{2}\right] - 90}{h}\\ &= \lim_{h \rightarrow 0} \frac{-10h^{2}}{h} \\ &= \lim_{h \rightarrow 0} -10 h \\ &= 0 \end{align*}
            $$

            Therefore, the instantaneous rate of change of the altitude of the rock climber $3$ hours after she begins her climb is $0~\text{m/h}$.

        e.  An instantaneous rate of change of $0$ indicates that the rock climber stops her ascent at $t = 3$ and then starts descending.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Graphing the data, ![Graph of points given in question.](../../../assets/cemc/calculus-and-vectors/e459b234-answer-solution8a.png)

        b.  No, the temperature of the water is not increasing at a constant rate. For example, the average rate of change between $0$ and $1$ minute is $\frac{8 - 6}{1 - 0} = 2~^\circ\text{C/min}$, and the average rate of change between $1$ and $4$ minutes is $\frac{10 - 8}{4 - 1} = \frac{2}{3}~^\circ\text{C/min}$.

        c.  The average rate of change between $4$ and $9$ minutes is the slope of the secant joining the points $(4, 10)$ and $(9, 12)$. This value is $\frac{12-10}{9-4} = \frac{2}{5}~^\circ\text{C/min}$. Similarly, the average rate of change between $9$ and $16$ minutes is $\frac{14-12}{16-9} = \frac{2}{7}~^\circ\text{C/min}$.

        d.  From the following table showing the average rates of change over each time interval:

            |   |   |
            | --- | --- |
            | $\text{Interval}~ \text{(in min)}$ | $\text{Average rate of change}~(\, ^\circ \text{C/min})$ |
            | $0 \leq t \leq 1$ | $\frac{8-6}{1-0} = \frac{2}{1} = 2$ |
            | $1 \leq t \leq 4$ | $\frac{10-8}{4-1} = \frac{2}{3} = 0.\overline{6}$ |
            | $4 \leq t \leq 9$ | $\frac{12-10}{9-4} = \frac{2}{5} = 0.4$ |
            | $9 \leq t \leq 16$ | $\frac{14-12}{16-9} = \frac{2}{7} \approx 0.2857...$ |
            | $16 \leq t \leq 25$ | $\frac{16-14}{25-16} = \frac{2}{9} = 0.\overline{2}$ |
            | $25 \leq t \leq 36$ | $\frac{18-164}{36-25} = \frac{2}{11} = 0.\overline{18}$ |

            the highest average rate of change is $2~^\circ\text{C/min}$ and it occurs between $0$ and $1$ minute. Looking at the graph, observe that if secant lines are drawn between adjacent data points, the line with the steepest slope will be the line joining the first two data points.

        e.  <!-- -->

            i.  The average rate of change between $4$ and $9$ minutes is $\frac{2}{5}~^\circ\text{C/min}$ and the average rate of change between $9$ and $16$ minutes is $\frac{2}{7}~^\circ\text{C/min}$. The instantaneous rate of change after $9$ minutes is likely somewhere in between these values. The average of these two values is

                $$
                \frac{1}{2} \left(\frac{2}{5} + \frac{2}{7}\right) = \frac{1}{2} \left(\frac{24}{35}\right) \approx 0.34~^\circ\text{C/min}
                $$

                so an estimate for the instantaneous rate of change at $t=9$ is approximately $0.34~^\circ\text{C/min}$.

            ii. Now draw a smooth curve through the points. Then, we draw a tangent line at the point $(9, 12)$ and approximate the slope of this tangent. From the graph, the slope of the tangent is approximately $\frac{1}{3}$. ![Smooth curve drawn through point plot in 8a; tangent line drawn to curve at (9, 12)](../../../assets/cemc/calculus-and-vectors/3e086ac2-answer-solution8eii.png)

        f.  <!-- -->

            i.  SSince $T(0) = 6$, we have $T(0)=a\sqrt{0} +b = b = 6$ . So $T(t) = a\sqrt{t} +6$. Since $T(1) = 8$, we have $T(1) = a\sqrt{1} +6 = a + 6$ and so $a = 2$. Therefore, the only possible formula is $T(t) = 2\sqrt{t} +6$. A quick check will confirm that the remaining $5$ data points also satisfy this formula.

            ii. Consider the points $P~(9,T(9))$ and $Q~(9+h, T(9+h))$. Then, the slope of the tangent line at $t=9$ can be calculated as follows:

                $$
                \begin{align*} m_{tangent} &= \lim_{h \rightarrow 0} m_{secant}\\ &= \lim_{h \rightarrow 0} \frac{T(9+h) - T(9)}{(9+h) - 9} \\ &= \lim_{h \rightarrow 0} \frac{\left(2 \sqrt{9+h} + 6\right) - \left(2 \sqrt{9}+6\right)}{h}\\ &= \lim_{h \rightarrow 0} \frac{\left(2 \sqrt{9+h} + 6\right) - \left(12\right)}{h}\\ &= \lim_{h \rightarrow 0} \frac{2 \sqrt{9+h} -6}{h} ~ \left(\frac{2 \sqrt{9+h} + 6}{2 \sqrt{9+h} + 6}\right)\\ &= \lim_{h \rightarrow 0} \frac{4(9+h) - 36}{h\left(2 \sqrt{9+h}+6\right)}\\ &= \lim_{h \rightarrow 0} \frac{4h}{h\left(2 \sqrt{9+h}+6\right)}\\ &= \lim_{h \rightarrow 0} \frac{4}{\left(2 \sqrt{9+h}+6\right)}\\ &= \frac{4}{\left(2 \sqrt{9+0}+6\right)}\\ &=\frac{4}{\left(2 (3)+6\right)}\\ &= \frac{4}{12} \\ &= \frac{1}{3}\\ \end{align*}
                $$

    9.  There is no solution provided for this question.

    10. Let $y$ represent the length of the man's shadow in metres. Let $x$ represent the distance between the man and the base of the streetlight. Note that the quantities $x$ and $y$ are both changing with respect to time, as the man walks, and so we have $x = x(t)$ and $y = y(t)$.

        In the diagram below, the man's head is located at $H$, his feet at $P$, the lamp at $L$, the base of the lamp at $O$, and the tip of his shadow at $G$. Let $OP = x$ and $PG = y$. ![Image of situation described in solution.](../../../assets/cemc/calculus-and-vectors/789b6247-solution10.png)

        Note that $\triangle{HGP} \sim \triangle{LGO}$, so

        $$
        \begin{align*} \dfrac{OG}{LO} &= \dfrac{PG}{HP} \\ \dfrac{x+y}{6} &= \dfrac{y}{1.75} \\ 4.25y &= 1.75x \\ y &= \frac{175}{425}x \\ &= \frac{7}{17}x \end{align*}
        $$

        The rate at which the man is walking away, at time $t$, is the instantaneous rate of change of the distance between the man and the streetlight at time $t$. This is given by the expression

        $$
        \lim_{h \rightarrow 0} \frac{x(t+h) - x(t)}{(t+h)-t} =\lim_{h \rightarrow 0}\frac{x(t+h) - x(t)}{h}
        $$

        Similarly, the instantaneous rate of change of the length of the shadow is given by

        $$
        \lim_{h \rightarrow 0} \frac{y(t+h) - y(t)}{(t+h)-t}= \lim_{h \rightarrow 0} \frac{y(t+h) - y(t)}{h}.
        $$

        Since $y = \dfrac{7}{17}{x}$, we have $y(t+h)= \dfrac{7}{17}x(t+h)$ and $y(t) = \dfrac{7}{17}x(t)$, and so

        $$
        \lim_{h \rightarrow 0} \frac{y(t+h) - y(t)}{h} = \lim_{h \rightarrow 0}\frac{\frac{7}{17}x(t+h) - \frac{7}{17}x(t)}{h} =\lim_{h \rightarrow 0} \frac{7}{17}\frac{x(t+h) - x(t)}{h} = \frac{7}{17}\lim_{h \rightarrow 0} \frac{x(t+h) - x(t)}{h}
        $$

        Therefore, the rate at which the length of the shadow is increasing is $\dfrac{7}{17}$ times the rate at which the man is walking away from the streetlight.
