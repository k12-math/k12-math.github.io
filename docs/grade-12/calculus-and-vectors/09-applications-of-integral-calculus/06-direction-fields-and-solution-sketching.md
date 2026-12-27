---
title: "Direction Fields and Solution Sketching"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/203"
course: "Calculus and Vectors"
---

# Direction Fields and Solution Sketching

## Lesson Part 1

### Introduction

So far, we have seen how to verify if a particular function is a solution to a given differential equation, and in a few special cases, we've seen how to find solutions by inspection.

What do we do if we cannot find a solution to a given differential equation, or initial value problem, by inspection?

Can we gather information about a solution, $y$, even if we are unable to write down an explicit formula for $y$?

In this module, we will learn how to sketch solutions to a differential equation, without actually solving the given equation.

### Exploring Solution Sketching

Consider the initial value problem

$$
\dfrac{dy}{dx} = x+y, \hspace{5mm} y(0) = 1
$$

Recall that in the previous module, we were presented with an infinite family of solutions to this equation and we found the particular solution that passes through the point $(0, 1)$. But for us, in the previous module, the solutions seemed to come out of nowhere. In fact, to solve this differential equation, we would need to use tools that lie outside of this course.

That being said, let's attempt to sketch the graph of the solution, $y$, just using the differential equation itself.

How do you sketch a function when you do not have an explicit formula?

If we examine the differential equation, we will find that it provides us with all of the information that we need in order to generate a rough sketch of the solution.

So what does the differential equation mean? Suppose that $y=f(x)$ is a solution to the differential equation $\dfrac{dy}{dx} = x+y$.

If the point $(x,y)$ lies on the graph $y=f(x)$, then the derivative of the function at the point $(x,y)$ is equal to $x+y$.

Consider the point $(0,1)$ that lies on the solution of the initial value problem.

For this point, we have $\dfrac{dy}{dx} = x+y = 0 + 1 = 1$. This tells us that the slope of the solution $y=f(x)$ at the point $(0, 1)$ is equal to $1$. In other words, the tangent line to the solution $y$ at the point $(0,1)$ has a slope of $1$. Here, we see the point $(0, 1)$, and we draw a small line segment, having slope $1$, through this point.

![](../../../assets/cemc/calculus-and-vectors/cd9efe48-dir1.png)

We do not have any other points that lie on our solution curve, so what do we do next?

Using the same method, we will draw small line segments, at many other points near $(0,1)$, having slope $x+y$ at point $(x,y)$.

We already have our slope of $1$ at the point $(0, 1)$. If we look at the point $(-1, 1)$, then the slope will be $x+y=-1+1=0$. So here, we draw a horizontal line segment having slope zero at the point $(-1,1)$ in the plane.

![](../../../assets/cemc/calculus-and-vectors/9fd06a1b-dir2.png)

If we look at the point $(1,1)$, here we would have a slope of $x+y = 1+1 = 2$, and so at the point $(1,1)$, we draw a line segment of slope $2$.

![](../../../assets/cemc/calculus-and-vectors/5cb9575f-dir3.png)

Moving on, we look at the $(1,-1)$. Here the slope will be $x+y=1+(-1)=0$. And so we have another horizontal line segment at the point $(1,-1)$.

![](../../../assets/cemc/calculus-and-vectors/013c9586-dir4.png)

If we look at the point $(-1,-1)$, then we have a slope of $x+y=-1+(-1)=-2$. And so we put a small line segment of slope $-2$ at the point $(-1,-1)$. This, of course, matches the slope at the point $(1,1)$ in magnitude, but it's negative.

![](../../../assets/cemc/calculus-and-vectors/f7132366-dir5.png)

The slope at the point $(0,0)$ is $x+y=0+0=0$, so we get another horizontal line.

![](../../../assets/cemc/calculus-and-vectors/f29bb4e2-dir6.png)

The slope at the point $(1,2)$ is $x+y = 1+2 = 3$, and so we see a steeper line segment at the point $(1,2)$.

![](../../../assets/cemc/calculus-and-vectors/969166d3-dir7.png)

And finally, at the point $(-1,2)$, we have a slope of $x+y = -1+2 =1$, which of course matches our original slope at the point $(0, 1)$.

![](../../../assets/cemc/calculus-and-vectors/895fd49e-dir8.png)

In summary:

|   |   |
| --- | --- |
| $(x,y)$ | $\text{slope }= x+y$ |
| $(0,1)$ | $1$ |
| $(-1,1)$ | $0$ |
| $(1,1)$ | $2$ |
| $(1,-1)$ | $0$ |
| $(-1,-1)$ | $-2$ |
| $(0,0)$ | $0$ |
| $(1,2)$ | $3$ |
| $(-1,2)$ | $1$ |

We continue in this manner and form the given diagram.

![](../../../assets/cemc/calculus-and-vectors/a5a4f95d-dir9.png)

This graph consisting of our small line segments is called a direction field. Of course, the $x$-interval, $y$-interval, and the number of lines we choose to plot will vary from question to question.

Now that we have this direction field for our differential equation, we can sketch the solution going through the point $(0,1)$ using the direction field as a guide. We think of these lines in the direction field showing something like a current in water. If you drop a ball into the water at the point $(0, 1)$, then what path would it take if it's following this current? The path it would take will be exactly the solution curve through the point $(0, 1)$.

In practice, the idea here is to start at the point $(0,1)$ and sketch the curve going to the left and right ensuring that, at each point, the curve is parallel to the line segments that are close by. Using this method, we see a sketch of the solution curve going through the point $(0,1)$; in other words, a sketch of the solution to the initial value problem.

![](../../../assets/cemc/calculus-and-vectors/af435a6b-direction_field_animation1.gif)

In a similar fashion, we can sketch solutions to other initial value problems of the form

$$
\dfrac{dy}{dx} = x+y, \hspace{5mm} y(x_{0}) = y_{0}
$$

for other points $(x_{0},y_{0})$.

In the picture, we see sketches of the solutions $y$ corresponding to the initial conditions $(0,2), (0,1), (0,0), (0,-1)$, and $(0,-2)$.

![](../../../assets/cemc/calculus-and-vectors/b52e5ecd-direction_field_animation2.gif)

To verify for yourself that these solutions are correct, we can think about placing a ball at the left end of one of the curves and releasing it and seeing if that ball would follow (within reason) the path of the given curve.

![sketch of a solution passing corresponding to the initial condition of (0,-1).](../../../assets/cemc/calculus-and-vectors/cb08bf56-direction_field_animation3.gif)

In particular, if we place a ball at the point $(0,-1)$, our direction field tells us that this ball would move in a straight line.

So in this case, this direction field can help us find an explicit formula of a solution. More precisely, the solution to the initial value problem

$$
\dfrac{dy}{dx} = x+y, \hspace{5mm} y(0) = -1,
$$

From our solution sketch, this is the line, having slope $-1$, going through the point $(0,-1)$. In particular, it is the line $\color{Violet} y=-x-1$.

Let's check that this function is indeed a solution to the differential equation. We begin by checking the left-hand side:

$$
\dfrac{dy}{dx} = \dfrac{d}{dx}\Big(-x-1\Big) = -1
$$

Now we check the right-hand side:

$$
x + y = x + (-x-1) = -1
$$

The right-hand side equals the left-hand side, so this is a solution.

What is the formula for the solution to our original initial value problem? This is not so clear from the graph.

![](../../../assets/cemc/calculus-and-vectors/e0580071-dirsketch3.png)

Recall that, in the previous module, we verified that the solution is $y= -1-x + 2e^{x}$, but this fact is not obvious by looking at the sketch.

If we use a graphing program to graph the function $y = -1-x+2e^{x}$, then we see that this graph matches the sketch of the solution through $(0,1)$.

Even if we do not find an explicit formula for the desired solution, the sketch generated, with the help of the direction field, gives us a good idea of what the solution looks like and allows us to approximate any function value of the solution $y$.

#### Check Your Understanding A

##### Question

Consider the differential equation $\dfrac{d y}{d x}=-x^3 y^5$ and answer the following questions:

<!-- -->

a.  In the corresponding direction field, what is the slope of the line passing through the points $P_1(1,0)$, $P_2(-4,-1)$, and $P_3(-4,3)$?

b.  For which points $(x, y)$ is the slope positive? Select all that apply.

    <!-- -->

    i.  $x \gt 0,\, y \gt 0$
    ii. $x \gt 0,\, y \lt 0$
    iii. $x \lt 0,\, y \gt 0$
    iv. $x \lt 0,\, y \lt 0$

c.  Find two points for which $\dfrac{d y}{d x}=-2$.

??? success "Answer"

    <!-- -->

    a.  The slope of the line passing through the points $P_1(1,0)$, $P_2(-4,-1)$, and $P_3(-4,3)$ are $0,\,-64,$ and $15552$, respectively.
    b.  ii\) $x \gt 0$, $y \lt 0$ and iii) $x \lt 0$, $y \gt 0$
    c.  Two examples are $(1,2^{1/5})$ and $(2^{1/3},1)$.

    **Feedback**

    <!-- -->

    a.  If $x=1$ and $y=0$ then $\dfrac{d y}{d x}=-x^3 y^5=-(1)^3(0)^5=0$.

        If $x=-4$ and $y=-1$ then $\dfrac{d y}{d x}=-x^3 y^5=-(-4)^3(-1)^5=-64$.

        If $x=-4$ and $y=3$ then $\dfrac{d y}{d x}=-x^3 y^5=-(-4)^3(3)^5=15552$.

    b.  Note that $x=0$ or $y=0$ implies that $y^{\prime}=-x^3 y^5=0$, and therefore we can assume that $x, y \neq 0$.

        The derivative $y^{\prime}=-x^3 y^5$ is positive when the product $x^3 y^5$ is negative. The product $x^3 y^5$ is negative when the terms $x^3$ and $y^5$ have opposite signs. Since $x$ and $y$ are both raised to odd powers, the occurs when $x$ and $y$ have opposite signs.

        Therefore the answers are $x \gt 0, y \lt 0$ and $x \lt 0, y \gt 0$.

    c.  Here we choose any points satisfying $-x^3 y^5=-2$. Two examples are $(1,2^{1/5})$ and $(2^{1/3},1)$.

    For example, for the solution passing through $(0,1)$, we can read off that

    $$
    y(-1) \approx 0.75
    $$

    and

    $$
    y(0.5) \approx 1.75
    $$

    The actual values of this solution, using the formula $y = -1-x+2e^{x}$ from the previous module, are

    $$
    \begin{align*} y(-1) &= -1 - (-1) + 2e^{-1} = \dfrac{2}{e} \approx 0.74\\ y(0.5) &= -1- (0.5) + 2e^{0.5} = -1.5 + 2\sqrt{e} \approx 1.8 \end{align*}
    $$

    Of course, the accuracy of our approximations read off the graph will depend on how accurate our direction field is. In other words, the more line segments we draw, the better our approximation.

## Lesson Part 2

### Examples

#### Example 1—Part A

Consider the differential equation $\dfrac{dy}{dx} = 2y-3$.

Sketch the direction field.

??? success "Solution"

    Begin by noting that the differential equation involves $y$ alone, so the slope of the line segment at the point $(x,y)$ is independent of the $x$-coordinate.

    So if we fix a particular $x$ value, say $x=1$, and we find the slopes at the points $(1,y)$ for various $y$ values, then we can just repeat this picture for all of the other $x$ values in our direction field.

    ![](../../../assets/cemc/calculus-and-vectors/b93f0b05-ex1_0.png)

    Let's compute some values.

    If we pick the point $x, -1$, for any $x$, then the slope is

    $$
    2y-3=2(-1)-3=-5
    $$

    So here we draw a slope of $-5$ at all the points with a $y$ value of $-1$.

    ![](../../../assets/cemc/calculus-and-vectors/97cf8eff-ex1_1.png)

    All points of the form $\left(x,-\dfrac{1}{2}\right)$ will have a slope of

    $$
    2y-3=2\left(-\frac{1}{2}\right)-3=-4
    $$

    So we draw these line segments having slope $-4$.

    ![](../../../assets/cemc/calculus-and-vectors/6d681a0a-ex1_2.png)

    Continuing on with larger and larger $y$ values, we can fill in the slopes:

    |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | $\left(x,y\right)$ | $\left(x,-1\right)$ | $\left(x,-\frac{1}{2}\right)$ | $\left(x,0\right)$ | $\left(x,\frac{1}{2}\right)$ | $\left(x,1\right)$ | $\left(x,\frac{3}{2}\right)$ | $\left(x,2\right)$ | $\left(x,\frac{5}{2}\right)$ | $\left(x,3\right)$ |
    | $\text{slope}=2y-3$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |

    Here we see a picture of the full direction field from $x=-2$ to $x=2$ and $y=-2$ to $y=4$.

    ![](../../../assets/cemc/calculus-and-vectors/0490a5ad-ex1_10.png)

    We chose to put lines at $x$-intervals and $y$-intervals of $\dfrac{1}{2}$. However, you can make the choice to put fewer lines or more lines depending on how much time you want to put into it, or whether or not you have a computer. But, remember that the accuracy of our solution sketching will depend on how many line segments we choose to plot.

#### Example 1—Part B

Sketch three solutions to the differential equation

$$
\dfrac{dy}{dx} = 2y-3
$$

going through the following points: $(-1, 2)$, $\left(0,\dfrac{3}{2}\right)$, and $(1,0)$.

![](../../../assets/cemc/calculus-and-vectors/e1ea8f1c-ex1b_1.png)

??? success "Solution"

    Let's start by sketching the solution curve through the point $(-1,2)$. Again, we think of putting a ball in the water and letting the direction field serve as a guide, as a current. Here, we see that if we go to the right of the point $(-1,2)$, the direction field is pushing us upwards; if we go to the left, it's pushing us downwards towards the horizontal line $y=\dfrac{3}{2}$.

    ![Solution curve for the point negative 1, 2.](../../../assets/cemc/calculus-and-vectors/073f1cd4-ex1b_2.png)

    If we start at the point $\left(0, \dfrac{3}{2}\right)$, then going to either the right or left direction, we say that we follow a straight line path along the line $y=\dfrac{3}{2}$.

    ![Solution curve for the point 0, 3 over 2.](../../../assets/cemc/calculus-and-vectors/8d092ff9-ex1b_3.png)

    Finally, if we started the point $(1,0)$ to the right of the point, the direction field is pushing us downward; whereas the direction field to the left of the point is pushing upward, back towards the horizontal line $y=\dfrac{3}{2}$. Here we see three very different types of solutions for the same differential equation.

    ![](../../../assets/cemc/calculus-and-vectors/cd4f3b7b-ex1b_4.png)

#### Example 1—Part C

Let $y$ be the solution to the initial value problem

$$
\dfrac{dy}{dx} = 2y-3, \hspace{3mm} y(1) = 0
$$

What is the approximate value of $y(0)$?

![Solution curves for the points negative negative 1, 2; 0 3 over 2 and 1 0.](../../../assets/cemc/calculus-and-vectors/cd4f3b7b-ex1b_4.png)

??? success "Solution"

    We are looking to read off the value for $y(0)$, the $y$-intercept of the function, from the sketch of the solution going through the point $(1,0)$. We estimate that $y(0) \approx 1.3$.

    Of course, if we refine our direction field — that is, include more line segments — then we should be able to “more accurately predict” values of $y$. On the flip side, if we included less lines, then we would likely get a less accurate estimation.

    The number of points $(x,y)$ for which we plot a line segment will depend on what level of accuracy we desire for our predictions.

#### Example 1—Part D

Find the solution of the initial value problem $\dfrac{dy}{dx} = 2y-3, \hspace{3mm} y(0) = \dfrac{3}{2}$.

![Solution curves for the points negative negative 1, 2; 0 3 over 2 and 1 0.](../../../assets/cemc/calculus-and-vectors/cd4f3b7b-ex1b_4.png)

??? success "Solution"

    From our graph, we see that the solution to the differential equation that passes through the point $\left(0,\dfrac{3}{2}\right)$ is a straight line. In particular, it's the line $y = \dfrac{3}{2}$.

    We verify this observation as follows. First we check the left-hand side:

    $$
    \dfrac{dy}{dx} = \dfrac{d}{dx}\left(\dfrac{3}{2}\right) = 0
    $$

    Note: The derivative is $0$ because it is a constant function.

    Next, we check the right-hand side:

    $$
    2 y - 3 = 2 \left(\dfrac{3}{2}\right) - 3 = 0
    $$

    So the left-hand side and the right-hand side of the differential equation equal $0$ if $y = \dfrac{3}{2}$. So this line is, indeed, a solution to the differential equation and clearly passes through the initial condition $\left(0,\dfrac{3}{2}\right)$.

## Lesson Part 3

### Examples

#### Example 2—Part A

Consider the differential equation $y'= x y^{2}$.

What can you say about the graphs of the solutions just by looking at the equation?

Note: Here, we've used $y'$ instead of $\dfrac{dy}{dx}$ in Leibniz notation because it's clear that $y$ is a function of $x$ (since $x$ appears in the equation). In the previous example, because the right-hand side of the differential equation only contained $y$, it was unclear which variable was the independent variable. So in the previous example, we were forced to use $\dfrac{dy}{dx}$.

??? success "Solution"

    This question is asking, what information can we get about the shape of the solutions without actually solving the problem? Well, we have $y' = xy^{2}$, so $y' = 0$ at the point $(x,y)$ if and only if $x=0$ or $y=0$ or both.

    If $x,y \neq0$, then the term $y^{2}$ is always positive so the sign of the derivative is determined by the sign of the $x$-value: If $x \gt 0$ then $y' \gt 0$, and if $x \lt 0$ then $y' \lt 0$.

    Also, the magnitude of $y'$ increases as the magnitudes of $x$ or $y$ increase.

    Can you visualize this in a direction field?

    Since the slope is $0$, whenever $x$ or $y$ or both are $0$, we would expect to see horizontal lines all the way down the $x$-axis and the $y$-axis. Moreover, we would expect to see lines with positive slopes where $x$ is positive, and with negative slopes where $x$ is negative. Also, based on the equation, the magnitude of the slopes of the lines will get larger as the magnitude of $x$ or the magnitude of $y$ or both gets larger. Have a look at the direction field and make sure that the slopes of the lines reflect what we just discussed.

    ![](../../../assets/cemc/calculus-and-vectors/03c9bed3-ex2_1.png)

#### Check Your Understanding B

##### Question—Version 1

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y^2$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/ee805c8b-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e96fb43a-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/306d1876-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/f208dbbd-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

##### Answer—Version 1

Graph A

##### Feedback—Version 1

From the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y^2$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \lt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

We conclude that the slopes of the lines should be positive in the first and fourth quadrants, and negative in the second and third quadrants. The only direction field that has this property is graph A.

##### Question—Version 2

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x^4 y$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e4e39a1a-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e6c9787a-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/8fe7cc62-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/42a4da22-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

##### Answer—Version 2

Graph B

##### Feedback—Version 2

From the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x^4 y$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

We conclude that the slopes of the lines should be positive in the first and second quadrants, and negative in the third and fourth quadrants. The only direction field that has this property is graph B.

##### Question—Version 3

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=x^4 y^2$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/7c3539ec-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/239d2b58-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e92e2525-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/0fea96cf-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

##### Answer—Version 3

Graph C

##### Feedback—Version 3

From the differential equation $\dfrac{d y}{d x}=x^4 y^2$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

We conclude that the slopes of the lines should be positive in all of the quadrants. The only direction field that has this property is graph C.

##### Question—Version 4

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/f700ced1-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/15544bd4-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/ec86aef5-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/dde496a8-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

##### Answer—Version 4

Graph D

##### Feedback—Version 4

From the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \lt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

We conclude that the slopes of the lines should be positive in the first and third quadrants, and negative in the second and fourth quadrants. The only direction field that has this property is graph D.

#### Example 2—Part B

Consider the differential equation $y'= x y^{2}$.

Verify that every function in the family $y = \dfrac{2}{c-x^{2}}$ for any constant $c$ is a solution to the differential equation.

??? success "Solution"

    First, we differentiate $y = \dfrac{2}{c-x^{2}}= 2 \left(c-x^{2}\right)^{-1}$.

    Using the power rule in conjunction with the chain rule, we get

    $$
    \begin{align*} y' &=- 2(c-x^{2})^{-2}(-2x)\\ &= \dfrac{4x}{(c-x^{2})^{2}} \end{align*}
    $$

    Then, we verify that $y'$ and $y$ satisfy the given differential equation. Starting with the right-hand side of the differential equation, we get

    $$
    xy^{2} = x \left(\dfrac{2}{c-x^{2}} \right)^{2} = \dfrac{4x}{(c-x^{2})^{2}} = y'
    $$

    Therefore, we verified that every solution in this family $y = \dfrac{2}{c-x^{2}}$ for any constant $c$ is a solution to the differential equation.

#### Example 2—Part C

Consider the differential equation $y'= x y^{2}$.

Can you find a solution to the differential equation that is not in the form from part b?

??? success "Solution"

    Now this seems like a pretty hard question, as we don't really know where the solutions from part b came from. So, how are we expected to find other solutions? In this case, there is one easy solution that we can read off from the graph or find from the equation by inspection. Can you see what it is?

    If you look at the direction field, and we start at the point $(0,0)$, we would sketch the horizontal line $y=0$. This suggests that $y=0$ is a solution to our equation. In fact, we can check this easily algebraically with our differential equation.

    The derivative of $y=0$ is

    $$
    y' =0
    $$

    since $y$ is a constant function.

    The right-hand side is

    $$
    xy^{2}=x(0)^2=0
    $$

    Therefore, the line $y=0$ is the solution to the differential equation, and it's not equal to any function in the family from part b. In other words, for no choice of $c$ do we get the equation $y=0$.

#### Example 2—Part D

Consider the differential equation $y'= x y^{2}$.

Find a solution to the initial value problem

$$
y' = x y^{2}, \quad y(0) =1
$$

??? success "Solution"

    We have verified infinitely many solutions to the differential equation, namely the family

    $$
    y = \dfrac{2}{c-x^{2}}
    $$

    for any constant $c$, and the line $y=0$.

    We want a particular solution whose graph goes through the point $(0,1)$.

    Clearly, the solution $y=0$ does not satisfy the given initial condition, because it doesn't go through the point $(0,1)$, so we are left with the infinite family of rational functions from part b.

    If $y = \dfrac{2}{c-x^{2}}$ goes through the point $(0,1)$, then we must have

    $$
    1 =y(0)= \frac{2}{c - (0)^{2}} = \frac{2}{c}
    $$

    so $c = 2$.

    Therefore, a solution to the given initial value problem is $y = \dfrac{2}{2 - x^{2}}$.

    With this explicit formula, $y=\dfrac{2}{2 - x^{2}}$, we can, of course, sketch the function without using the direction field. But, here we include the sketch of the solution curve along with the direction field just so we can verify that they indeed match.

    ![](../../../assets/cemc/calculus-and-vectors/da25558c-ex2_2.png)

    In fact, we will see in the last module that this is the **only** solution to this initial value problem.

    Now, of course, in practice, drawing direction fields can be sometimes tedious and time consuming. But, you will get some practice doing this in the student exercises. Also, using a Maple worksheet, you'll be able to have a computer generate direction fields for you, so you can actually try your hand at sketching solutions through direction fields.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 03 |

## Review

### Question 01

Consider the differential equation $\dfrac{d y}{d x}=-x^3 y^5$ and answer the following questions:

<!-- -->

a.  In the corresponding direction field, what is the slope of the line passing through the points $P_1(1,0)$, $P_2(-4,-1)$ and $P_3(-4,3)$?

b.  For which points $(x, y)$ is the slope positive? Select all that apply.

    <!-- -->

    i.  $x \gt 0,\, y \gt 0$
    ii. $x \gt 0,\, y \lt 0$
    iii. $x \lt 0,\, y \gt 0$
    iv. $x \lt 0,\, y \lt 0$

c.  Find two points for which $\dfrac{d y}{d x}=-2$.

??? success "Answer"

    <!-- -->

    a.  The slope of the line passing through the points $P_1(1,0)$, $P_2(-4,-1)$, and $P_3(-4,3)$ are $0,\,-64,$ and $15552$, respectively.
    b.  ii\) $x \gt 0$, $y \lt 0$ and iii) $x \lt 0$, $y \gt 0$
    c.  Two examples are $(1,2^{1/5})$ and $(2^{1/3},1)$.

    **Feedback**

    <!-- -->

    a.  If $x=1$ and $y=0$ then $\dfrac{d y}{d x}=-x^3 y^5=-(1)^3(0)^5=0$.

        If $x=-4$ and $y=-1$ then $\dfrac{d y}{d x}=-x^3 y^5=-(-4)^3(-1)^5=-64$.

        If $x=-4$ and $y=3$ then $\dfrac{d y}{d x}=-x^3 y^5=-(-4)^3(3)^5=15552$.

    b.  Note that $x=0$ or $y=0$ implies that $y^{\prime}=-x^3 y^5=0$, and therefore we can assume that $x, y \neq 0$.

        The derivative $y^{\prime}=-x^3 y^5$ is positive when the product $x^3 y^5$ is negative. The product $x^3 y^5$ is negative when the terms $x^3$ and $y^5$ have opposite signs. Since $x$ and $y$ are both raised to odd powers, the occurs when $x$ and $y$ have opposite signs.

        Therefore the answers are $x \gt 0, y \lt 0$ and $x \lt 0, y \gt 0$.

    c.  Here we choose any points satisfying $-x^3 y^5=-2$. Two examples are $(1,2^{1/5})$ and $(2^{1/3},1)$.

### Question 02—Version 1

Which of the following differential equations

<!-- -->

a.  $y^{\prime}=-1-x$
b.  $y^{\prime}=-y(1-x)$
c.  $y^{\prime}=-y(1+x)$
d.  $y^{\prime}=-1+x$

matches the direction field given below?

![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/492f6900-AIC-Direction-Fields-Solution-Sketching-q02-img-1.png)

**Image description:** A direction field with the following characteristics: symmetric about the line $x=1$, $\dfrac{dy}{dx}=0$ when $x=1$, $\dfrac{dy}{dx}\gt 0$ when $x\gt 1$, $\dfrac{dy}{dx}\lt 0$ when $x\lt 1$, and $\dfrac{dy}{dx}$ at any point $(x,y)$ is independent of the $y$ value of the point.

#### Answer—Version 1

d\) $y^{\prime}=-1+x$

#### Feedback—Version 1

From the graph, we have $y^{\prime}=0$ at any point $(x, y)$ with $x=1$. This is only true of the DEs $y^{\prime}=-1+x$ and $y^{\prime}=$ $-y(1-x)$

The slope at the point $(x, y)$ in the graph appears to be independent of the $y$ value of the point. Therefore we can eliminate the DE $y^{\prime}=-y(1-x)$ as the formula involves the variable $y$.

Therefore the answer is $y^{\prime}=-1+x$.

### Question 02—Version 2

Which of the following differential equations

<!-- -->

a.  $y^{\prime}=x(-1+y)$
b.  $y^{\prime}=-1-y$
c.  $y^{\prime}=-1+y$
d.  $y^{\prime}=x(-1-y)$

matches the direction field given below?

![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/ac7a5c47-AIC-Direction-Fields-Solution-Sketching-q02-img-2.png)

**Image description:** A direction field with the following characteristics: symmetric about $y$-axis and the line $y=1$; $\dfrac{dy}{dx}=0$ on the $y$-axis and on the line $y=1$; $\dfrac{dy}{dx}\gt 0$ when $x\gt 0$ and $y\gt 1$; $\dfrac{dy}{dx}\lt 0$ when $x\gt 0$ and $y\lt 1$; $\dfrac{dy}{dx}\lt 0$ when $x\lt 0$ and $y\gt 1$; and $\dfrac{dy}{dx}\gt 0$ when $x\lt 0$ and $y\lt 1$.

#### Answer—Version 2

a\) $y^{\prime}=x(-1+y)$

#### Feedback—Version 2

From the graph, we have $y^{\prime}=0$ at any point $(x, y)$ with $y=1$. This is only true of the DEs $y^{\prime}=x(-1+y)$ and $y^{\prime}=-1+y$

The slope at the point $(x, y)$ in the graph appears to depend on the $x$ value of the point. Therefore we can eliminate the DE $y^{\prime}=-1+y$ as the formula does not involve the variable $x$.

Therefore the answer is $y^{\prime}=x(-1+y)$.

### Question 02—Version 3

Which of the following differential equations

<!-- -->

a.  $y^{\prime}=-3+y$
b.  $y^{\prime}=-x(3-y)$
c.  $y^{\prime}=-3-y$
d.  $y^{\prime}=-x(3+y)$

matches the direction field given below?

![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/b7d26abb-AIC-Direction-Fields-Solution-Sketching-q02-img-3.png)

**Image description:** A direction field with the following characteristics: symmetric about the line $y=3$, $\dfrac{dy}{dx}=0$ on the line $y=3$, $\dfrac{dy}{dx}\gt 0$ when $y\gt 3$, and $\dfrac{dy}{dx}\lt 0$ when $y\lt 3$, and $\dfrac{dy}{dx}$ at the point $(x, y)$ is independent of the $x$ value of the point.

#### Answer—Version 3

a\) $y^{\prime}=-3+y$

#### Feedback—Version 3

From the graph, we have $y^{\prime}=0$ at any point $(x, y)$ with $y=3$. This is only true of the DEs $y^{\prime}=-3+y$ and $y^{\prime}=-x(3-y)$.

The slope at the point $(x, y)$ in the graph appears to be independent of the $x$ value of the point. Therefore we can eliminate the DE $y^{\prime}=-x(3-y)$ as the formula involves the variable $x$.

Therefore the answer is $y^{\prime}=-3+y$.

### Question 03—Version 1

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y^2$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/ee805c8b-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e96fb43a-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/306d1876-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/f208dbbd-AIC-Direction-Fields-Solution-Sketching-q03-v1-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

#### Answer—Version 1

Graph A

#### Feedback—Version 1

From the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y^2$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \lt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

We conclude that the slopes of the lines should be positive in the first and fourth quadrants, and negative in the second and third quadrants. The only direction field that has this property is graph A.

### Question 03—Version 2

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x^4 y$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e4e39a1a-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e6c9787a-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/8fe7cc62-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/42a4da22-AIC-Direction-Fields-Solution-Sketching-q03-v2-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

#### Answer—Version 2

Graph B

#### Feedback—Version 2

From the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x^4 y$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

We conclude that the slopes of the lines should be positive in the first and second quadrants, and negative in the third and fourth quadrants. The only direction field that has this property is graph B.

### Question 03—Version 3

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=x^4 y^2$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/7c3539ec-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/239d2b58-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/e92e2525-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/0fea96cf-AIC-Direction-Fields-Solution-Sketching-q03-v3-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

#### Answer—Version 3

Graph C

#### Feedback—Version 3

From the differential equation $\dfrac{d y}{d x}=x^4 y^2$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

We conclude that the slopes of the lines should be positive in all of the quadrants. The only direction field that has this property is graph C.

### Question 03—Version 4

Select the direction field graph that matches the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y$.

<!-- -->

a.  Graph A: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/f700ced1-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-1.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $x\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $x\lt 0$.

b.  Graph B: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/15544bd4-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-2.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ when $y\gt 0$ and $\dfrac{dy}{dx}\le 0$ when $y\lt 0$.

c.  Graph C: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/ec86aef5-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-3.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ everywhere.

d.  Graph D: ![A direction field, described in detail below.](../../../assets/cemc/calculus-and-vectors/dde496a8-AIC-Direction-Fields-Solution-Sketching-q03-v4-img-4.png)

    **Image description:** A direction field where $\dfrac{dy}{dx}\ge 0$ in the first and third quandrants and $\dfrac{dy}{dx}\le 0$ in the second and fourth quandrants.

#### Answer—Version 4

Graph D

#### Feedback—Version 4

From the differential equation $\dfrac{d y}{d x}=\dfrac{2}{3} x y$, we determine the sign of $\dfrac{d y}{d x}$ in each of the four quadrants:

1\. If $x \gt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \gt 0$.

2\. If $x \lt 0$ and $y \gt 0$ then $\dfrac{d y}{d x} \lt 0$.

3\. If $x \lt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \gt 0$.

4\. If $x \gt 0$ and $y \lt 0$ then $\dfrac{d y}{d x} \lt 0$.

We conclude that the slopes of the lines should be positive in the first and third quadrants, and negative in the second and fourth quadrants. The only direction field that has this property is graph D.

## Exercises

1.  ![Direction field for the differential equation y'=(y-1)sin(pix)](../../../assets/cemc/calculus-and-vectors/bd33861e-exercise1.png) A direction field for the differential equation $y' = (y - 1)\sin(\pi x)$ is given. Sketch the graphs of the solutions that pass through the given initial conditions.

    <!-- -->

    a.  $(0, 1.5)$
    b.  $(0, 1)$
    c.  $(0, 0.5)$
    d.  $(0, -0.5)$

2.  ![Direction field for the differential equation y'=2x-y+2](../../../assets/cemc/calculus-and-vectors/63c73bac-exercise2.png) A direction field for the differential equation $y' = 2x - y + 2$ is given. Sketch the graphs of the solutions that pass through the given initial conditions.

    <!-- -->

    a.  $(0, 0)$
    b.  $(0, 1.5)$
    c.  $(0, -3)$
    d.  $(-1, 0)$

3.  For each differential equation, labelled a) to e), determine the values of $y$ for which the derivative $y'$ will be positive, negative, or zero. Use this information to match each differential equation with its direction field, labelled (i) to (v).

    <!-- -->

    a.  $y' = 2 - y$
    b.  $y' = y - 2$
    c.  $y' = y + 1$
    d.  $y' = y^2 - 3y$
    e.  $y' = 3y - 2y^2$

    (i)![Direction field with slope of 0 at y=0 and y=3](../../../assets/cemc/calculus-and-vectors/17288f9a-exercise3-I.png)

    (ii)![Direction field with slope of 0 at y=-1](../../../assets/cemc/calculus-and-vectors/1fa96e3c-exercise3-II.png)

    (iii)![Direction field with slope of 0 at y=2, positive slope above that and negative slope below](../../../assets/cemc/calculus-and-vectors/8a7a7a41-exercise3-III.png)

    (iv)![Direction field with slope of 0 at y=0 and y=1.5](../../../assets/cemc/calculus-and-vectors/05e22a1b-exercise3-IV.png)

    (v)![Direction field with slope of 0 at y=2, negative slope above that and positive slope below.](../../../assets/cemc/calculus-and-vectors/de3b8003-exercise3-V.png)

4.  Match each differential equation with the sketch of its direction field, labelled (i) to (v). Give reasons for your answers.

    <!-- -->

    a.  $y' = x(1 - y)$
    b.  $y' = \dfrac{x}{y}$
    c.  $y' = \dfrac{y - 1}{x}$
    d.  $y' = \tan\left( \frac{\pi}{2} y \right)$
    e.  $y' = (y - 1)x$

    (i)![](../../../assets/cemc/calculus-and-vectors/20187d3a-exercise4-I.png)

    (ii)![Direction field with slope 0 at y=1, negative to positive above and opposite below changing at x=0](../../../assets/cemc/calculus-and-vectors/15b64581-exercise4-II.png)

    (iii)![Direction field with horizontal lines at y=-2, y=0, and y=2 between y=-3 and y=3](../../../assets/cemc/calculus-and-vectors/169ee6cc-exercise4-III.png)

    (iv)![Direction field with slope 0 at y=1, positive to negative above and opposite below changing at x=0](../../../assets/cemc/calculus-and-vectors/0fb777a0-exercise4-IV.png)

    (v)![](../../../assets/cemc/calculus-and-vectors/0a813325-exercise4-V.png)

5.  ![](../../../assets/cemc/calculus-and-vectors/90e18e95-exercise5.png) Which one of the following curves could be a solution to the differential equation whose direction field is shown?

    <!-- -->

    a.  ![curve with smaller slope in quadrant 2 and steeper slope in quadrant 1](../../../assets/cemc/calculus-and-vectors/5f83dac3-exercise5a.png)
    b.  ![curve with steeper slope on left (quadrant 2 and 3) and flatter slope on right (quadrant 4 and 1)](../../../assets/cemc/calculus-and-vectors/db349f22-exercise5b.png)
    c.  ![The line y=x](../../../assets/cemc/calculus-and-vectors/74bbebc7-exercise5c.png)
    d.  ![Cubic function with approximately x-intercept at 0.5, max at (1.5, 0.75) and min at (-0.8,-0.8)](../../../assets/cemc/calculus-and-vectors/36ea8413-exercise5d.png)

6.  Explain why the functions given in the graphs below cannot be solutions to the differential equation

    $$
    \dfrac{dy}{dx} = (y - 2)^2 e^{-x}
    $$

    <!-- -->

    a.  ![Increasing for x above 0 no local max on -2, 3 concave down for x under 2 concave up for x above 2](../../../assets/cemc/calculus-and-vectors/ad5e045d-exercise6a.png)
    b.  ![Increasing for x between 0 and 1, decreasing for x above 1, local max at (1,2)](../../../assets/cemc/calculus-and-vectors/cfcab316-exercise6b.png)
    c.  ![Increasing for x above 0, point of inflection at origin, concave down for x above 0](../../../assets/cemc/calculus-and-vectors/5ef0eedd-exercise6c.png)

7.  Sketch the direction field for the differential equation $y' = x + y^2$ on a grid with $x \in [-2, 2]$ and $y \in [-2, 2]$. Use this direction field to sketch the solution curves passing through the points $(0, 1), (0, 0),$ and $(0, -1)$.

8.  <!-- -->

    a.  On a grid with axes with $x \in [-2, 2]$ and $y \in [-2, 2]$, sketch the direction field for the following curves, and then use the direction field to sketch three solution curves.

        <!-- -->

        i.  $y' = x^2$
        ii. $y' = 2y$

    b.  Find an infinite family of solutions to each of the above differential equations, and compares these functions to the sketched curves from part a).

??? success "Answers"

    1.  <!-- -->

        a.  ![Solution curve passing through (0, 1.5); sinusoidal with amplitude 0.25, period 2, minimum at (0,1.5)](../../../assets/cemc/calculus-and-vectors/91b7617a-answer1a.png)
        b.  ![Solution curve passing through (0, 1); line y=1](../../../assets/cemc/calculus-and-vectors/9fac77f3-answer1b.png)
        c.  ![Solution curve passing through (0, 0.5); sinusoidal with amplitude 0.25, period 2, maximum at (0,0.5)](../../../assets/cemc/calculus-and-vectors/c2625c64-answer1c.png)
        d.  ![Solution curve through (0, -0.5); sinusoidal with amplitude 0.75, period 2, maximum at (0,-0.5)](../../../assets/cemc/calculus-and-vectors/a44718ea-answer1d.png)

    2.  <!-- -->

        a.  ![Solution curve passing through (0, 0); line y=2x](../../../assets/cemc/calculus-and-vectors/0cbb0fd2-answer-solution2a.png)
        b.  ![Solution curve passing through (0, 1.5);](../../../assets/cemc/calculus-and-vectors/9f1ce6cd-answer-solution2b.png)
        c.  ![Solution curve passing through (0, -3);](../../../assets/cemc/calculus-and-vectors/e88c0995-answer-solution2c.png)
        d.  ![Solution curve passing through (-1, 0)](../../../assets/cemc/calculus-and-vectors/24f5df18-answer-solution2d.png)

    3.  <!-- -->

        a.  $y' = 0$ when $y = 2$; $y' \gt 0$ for $y \lt 2$; $y' \gt 0$ for $y \lt 2$. The direction field is (v).
        b.  $y' = 0$ when $y = 2$; $y' \gt 0$ for $y \gt 2$; $y' \gt 0$ for $y \lt 2$. The direction field is (iii).
        c.  $y' = 0$ when $y = -1$; $y' \gt 0$ for $y \gt -1$; $y' \gt 0$ for $y \lt -1$. The direction field is (ii).
        d.  $y' = 0$ when $y = 0$ or $y = 3$; $y' \gt 0$ if $y \lt 0$ or $y \gt 3$; $y' \lt 0$ if $0 \lt y \lt 3$. The direction field is (i).
        e.  $y' = 0$ when $y = 0$ or $y = \frac{3}{2}$; $y' \gt 0$ if $0 \lt y \lt 3$; $y' \lt 0$ if $y \lt 0$ or $y \gt \frac{3}{2}$. The direction field is (iv).

    4.  <!-- -->

        a.  (iv)
        b.  (v)
        c.  (i)
        d.  (iii)
        e.  (ii)

    5.  b)

    6.  Proof; see solutions.

    7.  ![Solution curves passing through the three initial value points (0,1),(0,0),(0,-1)](../../../assets/cemc/calculus-and-vectors/3bed78f5-answer7.png)

    8.  <!-- -->

        a.  <!-- -->

            i.  ![Solution curves to y'=x^2 passing through (0,1),(0,0),(0,-1)](../../../assets/cemc/calculus-and-vectors/419496ea-answer-solution8ai.png)
            ii. ![Solution curves to y'=2y passing through (0,1),(0,0),(0,-1)](../../../assets/cemc/calculus-and-vectors/f2fbe8b6-answer-solution8aii.png)

        b.  For part a) subpart i), $y = \dfrac{x^3}{3} + c$; for part a) subpart ii), $y = Ce^{2x}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  ![Solution curve passing through (0, 0); line y=2x](../../../assets/cemc/calculus-and-vectors/0cbb0fd2-answer-solution2a.png)
        b.  ![Solution curve passing through (0, 1.5)](../../../assets/cemc/calculus-and-vectors/9f1ce6cd-answer-solution2b.png)
        c.  ![Solution curve passing through (0, -3)](../../../assets/cemc/calculus-and-vectors/e88c0995-answer-solution2c.png)
        d.  ![Solution curve passing through (-1, 0)](../../../assets/cemc/calculus-and-vectors/24f5df18-answer-solution2d.png)

    3.  There is no solution provided for this question.

    4.  The equations in choices a), c) and e) all satisfy $y' = 0$ when $y = 1$ (with the exception of the point $(0, 0)$ in equation c) since $x \neq 0$). The differential fields in (i), (ii), and (iv) satisfy this property, but (iii) and (v) do not, so a), c), e) must match with one of (i), (ii), and (iv).

        The fields in (ii) and (iv) both have a slope of $0$ at the point $(0, 0)$, which cannot be the case for equation c). Thus, (i) must be the direction field for equation c). Consider the right half ($x \gt 0$) of the direction fields for (ii) and (iv). Note that in equation e), $y' \gt 0$ if $y \gt 1$ and $x \gt 0$, which matches with (ii). Then equation a) must match with (iv).

        Moving onto equation b), note that it satisfies $y' = 0$ (horizontal direction field line) if and only if $x = 0$ (and $y \neq 0$). Only (iii) has this property, so equation b) matches with direction field (iii). By process of elimination, equation d) matches with (v).

        Summarizing,

        <!-- -->

        a.  (iv)
        b.  (v)
        c.  (i)
        d.  (iii)
        e.  (ii)

    5.  There is no solution provided for this question.

    6.  Considering the value of the derivative by using the differential equation at the point $(0, 0)$, we see that $\dfrac{dy}{dx} = (0 - 2)^2 e^{-0} = 4$. Thus, any solution passing through the origin must have a slope of $4$ at that point. The graph for c) has a slope approximately equal to $1$ (clearly not equal to $4$), so it cannot be a solution to the differential equation.

        Observe that $\dfrac{dy}{dx} = (y - 2)^2e^{-x}$ is always positive since $(y - 2)^2 \gt 0$ and $e^{-x} \gt 0$ for all values of $y$ and $x$, respectively. The graph for b) has a negative slope for $x \gt 1$, and so b) cannot be a solution to the differential equation.

        Finally, observe that $\dfrac{dy}{dx} = 0$ at some point $(x, y)$ if and only if $y = 2$, since $e^{-x} \neq 0$ for all $x$. The graph for a) has a horizontal tangent at the point $(x, y) \approx (2, 2.5)$. In particular, it is not horizontal at the point where $y = 2$. Therefore, the graph of a) cannot be a solution to the differential equation.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Three (of many) possible solutions are shown below for each differential equation, satisfying the initial conditions $(0, 1)$, $(0, 0)$, and $(0, -1)$.

            <!-- -->

            i.  $y' = x^2$\
                ![Solution curves to y'=x^2 passing through (0,1),(0,0),(0,-1)](../../../assets/cemc/calculus-and-vectors/419496ea-answer-solution8ai.png)
            ii. $y' = 2y$\
                ![Solution curves to y'=2y passing through (0,1),(0,0),(0,-1)](../../../assets/cemc/calculus-and-vectors/f2fbe8b6-answer-solution8aii.png)

        b.  For part a) subpart i), we are solving the differential equation $y' = x^2$, so every solution to this equation is an antiderivative of $x^2$. Therefore, solutions to this differential equation are members of the family

            $$
            y = \dfrac{x^3}{3} + c
            $$

            where $c$ is any constant. The solutions sketched in part a) are the graphs where $c = -1$, $c = 0$, and $c = 1$.

            For part a) subpart ii), we recall that the differential equation for population growth $\dfrac{dP}{dy} = kP$ has solutions in the family $P(t) = Ce^{kt}$. In this case, $P = y$, $t = x$, and $k = 2$, so the corresponding family of solutions is $y = Ce^{2x}$, for any constant $C$. Verifying that every curve in this family is indeed a solution to the differential equation $y' = 2y$,

            $$
            y' = C\left( 2e^{2x} \right) = 2\left( Ce^{2x} \right) = 2y
            $$

            The solutions sketched in part a) are the graphs where $c = -1$, $c = 0$, and $c = 1$.
