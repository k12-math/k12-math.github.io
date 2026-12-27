---
title: "Extreme Value Theorem"
source: "https://courseware.cemc.uwaterloo.ca/11/22/assignments/96"
course: "Calculus and Vectors"
---

# Extreme Value Theorem

## Lesson Part 1

### Introduction

One of the most common and important uses of calculus is to find a function's extreme values (absolute maximum and minimum values) over an interval.

Knowing how to find a function's extreme values allows us to answer questions such as:

<!-- -->

-   When will the medicine in a patient's bloodstream be at a maximum?
-   How many objects should a company manufacture so that their operating cost is minimized?

Calculus offers evidence which helps make decisions to optimize a situation.

### In This Module

Students will learn

<!-- -->

-   how the first derivative is used to identify a curve's turning points, which relate directly to its local maximum and minimum values, and
-   how these turning points, along with the boundary points of a closed interval, relate to the absolute maximum and minimum values of a function.

### Extreme Values

So what is an extreme value? Consider the following graph of $y={\color{BrickRed}f(x)}$ with domain restricted to a closed interval, $[a,b]$. The high and low points within the curve have been labelled along with the graph's boundary end points.

![](../../../assets/cemc/calculus-and-vectors/cca83a5a-evt_1.png)

**Image Description:** The function contains the approximate points

<!-- -->

-   $A\ (-2.2,-12)$
-   $B\ (-1.5,-11)$
-   $C\ (0.5,-6.5)$
-   $D\ (2.2,3)$
-   $E\ (3.5,-4)$
-   $F\ (4.2,10)$

and is contained in the interval $[a,b]$ which is approximately $[-2.2,4.2]$

The highest point on the graph is point $B$.

Therefore, point $B$ is known as the absolute maximum of $f(x)$ on the interval $[a,b]$.

Point $B$ is also a turning point on the graph.

A turning point is a point on the graph where the values change from increasing (i.e., rising from left to right) to decreasing (i.e., falling from left to right) or vice versa.

The lowest point on the graph is point $A$.

Therefore, point $A$ is known as the absolute minimum of $f(x)$ on $[a,b]$.

In this case, point $A$ is a boundary point of the closed interval $[a,b]$, specifically $x=a$.

There are other high and low points within the graph.

If we look only at the interval where $-\frac{1}{2} \leq x \leq \frac{3}{2}$, the graph has a low point at point $C$.

Since $C$ is only a low point for ‘nearby’ points, we call point $C$ a local minimum.

![](../../../assets/cemc/calculus-and-vectors/86aaf0fb-evt_4.png)

Similarly, on the interval $\frac{3}{2} \leq x \leq 3$, point $D$ is a local maximum.

![](../../../assets/cemc/calculus-and-vectors/ac70868b-evt_5.png)

On the interval $3 \leq x \leq 4$, point $E$ is a local minimum.

![](../../../assets/cemc/calculus-and-vectors/c8156448-evt_6.png)

#### Check Your Understanding A

##### Question

State the absolute maximum and minimum values attained by the following function defined over the interval shown.

![The function f of x, described in detail below.](../../../assets/cemc/calculus-and-vectors/54372da2-cyua.png)

##### Image Description:** The function $f(x)$ increases from the point $(-7, -9)$ to $(-3.5, 6)$. Then the function decreases until the origin, and then increases until the point $(3, 9)$.

??? success "Answer"

    Minimum $= -9$

    Maximum $= 9$

    **Feedback**

    The absolute minimum occurs at $x=-7$, and the minimum value is $-9$.

    The absolute maximum occurs at $x=3$, and the maximum value is $9$.

#### Definitions

A function, $f$, has an absolute maximum at $c$ if $f( c) \geq f(x)$ for all $x$ in the domain of $f$.

$f( c)$ is known as the absolute maximum value of the function $f$ and on the graph, $y=f(x)$, it is easily recognized as the highest point reached by the graph.

A function, $f$, has an absolute minimum at $c$ if $f(c ) \leq f(x)$ for all $x$ in the domain of $f$.

$f( c)$ is known as the absolute minimum value of the function $f$ and on the graph, $y=f(x)$, it is easily recognized as the lowest point reached by the graph.

**Note**\
Absolute maximums and absolute minimums are also commonly referred to as global maximums and global minimums.

A function, $f$, has a local maximum at $c$ if, for some small interval about $c$, within the domain of $f$, $f( c) \geq f(x)$ for all $x$ within the small interval.

$f(c )$ is known as a local maximum value of the function $f$, since it is only a maximum value in that local area.

A function, $f$, has a local minimum at $c$ if, for some small interval within the domain of $f$, $f(c ) \leq f(x)$ for all $x$ within this interval.

$f( c)$ is known as a local minimum value of the function $f$.

The following graph has an absolute maximum and minimum value within the closed interval.

The absolute maximum and minimum values in this case occur at turning points.

Just a reminder: A turning point is a point where the graph changes from increasing to decreasing, or decreasing to increasing.

![A local minimim occurs at a another turning point. The boundary points both have y values that fall mid-range on the graph.](../../../assets/cemc/calculus-and-vectors/d93843b2-maxmin_1.png)

But this is not the only way to have an absolute max or minimum occur for a curve.

Let's consider the following graph.

This graph has an absolute maximum at the left boundary point of the defined closed interval, and an absolute minimum value inside the closed interval at a turning point.

![There is a local minimum and a local maximum at two more turning points and the right boundry point falls mid-range on the y-axis.](../../../assets/cemc/calculus-and-vectors/5c2235ce-maxmin_2.png)

There are more cases to consider.

This graph has an absolute maximum inside the closed interval at a turning point, and an absolute minimum value at the left boundary point of the defined closed interval.

![The right boundry point falls mid-range on the y-axis and there is a local minimum at another turning point.](../../../assets/cemc/calculus-and-vectors/7e549487-maxmin_3.png)

In our final graph, we see that the graph has an absolute maximum and absolute minimum at the two boundary points defining the closed interval.

![The graph also has a local maximum and local minimum at two turning points.](../../../assets/cemc/calculus-and-vectors/61c23b1a-maxmin_4.png)

So when we are considering absolute maximum and minimums of a curve within a closed interval, we must first consider the value of the turning points within the closed interval, as well as the value of the boundary points on the edges of the closed interval. So we are now ready to define the extreme value theorem.

#### Check Your Understanding B

##### Question

Which graph has the given properties on the interval $x=-7$ to $x=2$?

<!-- -->

-   Absolute maximum at $x=-3$
-   Absolute minimum at $x=-5$
-   Local maximum at $x=-3$
-   Local minimum at $x=-1$

<!-- -->

a.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/5d805729-cyub-1.png)\
    **Image Description:** A function originating at the point $(-7, -5)$, before decreasing to the point $(-5, -7)$, before increasing to $(-3, 4)$, the function then decreases to the inflection point $(-1, 1)$, before ending at the point $(2, -2)$.
b.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/713ba356-cyub-2.png)\
    **Image Description:** A function originating at the point $(-7, -5)$, before decreasing to the point $(-5, -7)$, before increasing to $(-3, 1)$, the function then decreases to the point $(-1, -2)$, before increasing to the final point $(2, 4)$.
c.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/313e1e87-cyub-3.png)\
    **Image Description:** A function originating at the point $(-7, -7)$, before increasing to the inflection point $(-5, -5)$, before increasing to $(-3, 4)$, then decreasing to the point $(-1, 1)$, before ending by increasing to the point $(2, 1)$.
d.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/8aeb709e-cyub-4.png)\
    **Image Description:** A function originating at the point $(-7, -5)$, before decreasing to the point $(-5, -7)$, before increasing to $(-3, 4)$, the function then decreases to the point $(-1, -2)$, before increasing to the end point $(2, 1)$.

??? success "Answer"

    Graph d.

    **Feedback**

    Graph a does **not** have a local minimum at $x=-1$.

    Graph b does **not** have an absolute maximum at $x=-3$.

    Graph c does **not** have an absolute minimum at $x=-5$.

## Lesson Part 2

### Extreme Value Theorem and Fermat's Theorem

Extreme Value Theorem

If $f$ is a continuous function on a closed interval $a \leq x \leq b$, then $f$ will attain an absolute maximum and an absolute minimum in $a\leq x \leq b$.

Sometimes the absolute maximum and/or minimum will occur at a boundary point of the closed interval.

Sometimes the absolute maximum and/or minimum will occur at a turning point within the closed interval.

**Local Maximums and Minimums at Turning Points**

We have also seen that if a local maximum or local minimum occurs at some turning point, and there is a tangent line drawn to this turning point, then it must be a horizontal line with slope equal to $0$.

Therefore, if $f'(x)$ exists within the interval, we find a local maximum or minimum value at a turning point by letting the derivative equal $0$, leading us to Fermat's theorem.

Fermat's Theorem

If a function, $f$, has a local maximum or minimum at $c$ and $f'(c )$ exists, then $f'( c) =0$.

### Special Notes on Fermat's Theorem and Critical Numbers

Now, there are a few things that we need to note when considering Fermat's theorem.

First, Fermat's theorem is true when read forwards, but not necessarily true when read backwards.

That is, not all values of $c$ that have $f'( c)=0$ are local maximums or minimums.

Here is an example:

Consider the function $f(x)=x^3$.

The function's derivative is $f'(x) = 3x^2$ and thus $f'(0)=3(0)^2=0$.

Now let's look at the graph of $f(x)=x^3$.

![The function y equals x-cubed has a critical point at x equals 0 but no extrema at x equals 0.](../../../assets/cemc/calculus-and-vectors/52517578-xcubed.png)

What do you notice about the point $(0, 0)$ on the graph? Do you see a local maximum or minimum occurring at this point?

This function does not have a local maximum or minimum at $x=0$.

Instead, if this function was defined on a closed interval containing $x=0$, the left boundary point would be the absolute minimum, the right boundary point would be the absolute maximum, and the point $x=0$ would not be a (local or global) maximum or minimum point.

For our second note on Fermat's theorem, let's consider the function $f(x)=\lvert x \rvert$.

![The function y equals absolute value of x has f prime zero undefined yet x equals 0 is a turning point.](../../../assets/cemc/calculus-and-vectors/7653f689-absx.png)

We can define $f(x)$ using absolute value, or we could also define $f(x)$ as a piecewise function.

Since

$$
f(x) = \begin{cases} -x & \text{for } x \lt 0 \\ 0 &\text{for } x=0 \\ x &\text{for } x \gt 0 \end{cases}
$$

we see that

$$
{\color{BrickRed}f'(x)} = \begin{cases} -1 &\text{for } x \lt 0 \\ 1 &\text{for } x\gt 0\end{cases}
$$

![](../../../assets/cemc/calculus-and-vectors/74dbf66a-absx_1.png)

At $x=0$, we have a cusp, where the function takes a very sharp corner at this point and, therefore, is not differentiable.

So when we are defining $f'(x)$, you will notice that $x = 0$ is not within its domain. Thus, $f'(0)$ does not exist.

But clearly, $x=0$ is a turning point of $f(x)$ (i.e., it's a point where $f(x)$ changes from decreasing to increasing) and we see that $f(x) = \lvert x \rvert$ has an absolute minimum value at $x=0$.

At this point, the graph $y=f(x)$ has a ‘corner’ and therefore $f(x)$ is not differentiable when $x=0$.

So when we are searching for absolute maximums or minimums or local maximums and minimums, we need to not only consider points where the $f'(x) = 0$, but we also need to consider points where the derivative does not exist. This leads us to defining critical points.

##### Critical Points

A point, $x=c$, in the domain of $f$, at which $f'( c) = 0$ or $f'( c)$ does not exist is called a critical point of $f$.

And as we've seen in previous examples, a critical point may lead us to a local maximum or local minimum within a closed interval.

## Lesson Part 3

### Steps to Finding Extreme Values

So we now have steps to finding extreme values. To find the extreme values of a function on the closed interval $[a,b]$, we follow these three steps.

<!-- -->

1.  Identify all of the critical points within the closed interval by finding the values of $c$ where $f'(c )=0$ and where $f'( c)$ does not exist. Then, find $f(c )$ for each critical number.
2.  Find the values of $f$ at the boundary points of the closed interval. In other words, find $f(a)$ and $f(b)$.
3.  This step is the easiest. Examine the values of $f$ resulting from step 1 and step 2 and determine which value is the greatest (absolute maximum) and which value is the least (absolute minimum).

### Examples

Let's try the following example using the steps outlined previously.

#### Example 1

Find the absolute maximum and minimum value of the function $f(x)=-x^3-6x^2+15x+42$ on the interval $-7 \leq x \leq 5$.

??? success "Solution"

    First, we note that the polynomial $f(x)$ is continuous everywhere, and so it is continuous over the given closed interval, and thus the function must attain a local maximum value and a minimum value over the interval by the extreme value theorem.

    To find the extreme values of this function, we must find the value of the function at the interval's end points, at the points where $f'(x)=0$, and where $f'(x)$ does not exist.

    **Step 1.** Identify any critical points of $f(x)$ in the interval $-7\lt x \lt 5$.

    The critical points will occur anywhere where $f'(x)=0$ or where $f'(x)$ does not exist.

    Differentiating, we have

    $$
    f'(x)=-3x^2-12x+15
    $$

    Well, since $f'(x)$ exists for all $x$, any critical points will only occur where $f'(x)=0$. So let's set $f'(x)=0$.

    $\begin{aligned} f'(x) & = -3x^2-12x+15 \\ 0 & =-3(x^2+4x-5) & \text{common factor of} -3 \\ 0 & =-3(x+5)(x-1) & \text{factoring the quadratic} \end{aligned}$

    Therefore, $f'(x)=0$ when $x=-5$ or $x=1$. These are the only two critical points of $f$.

    Observe that both critical points lie in the interval $-7\lt x \lt 5$, so their values must be checked. Let's check the function values at these two points.

    $f(-5)=-(-5)^3-6(-5)^2+15(-5)+42=-58$

    $f(1)=-(1)^3-6(1)^2+15(1)+42=50$

    **Step 2.** Find the values of $f$ at the boundary points of the closed interval. The endpoints are, of course, $-7$ and $5$.

    Substituting these values into $f(x)$, we have

    $f(-7)=-(-7)^3-6(-7)^2+15(-7)+42=-14$

    $f(5)=-(5)^3-6(5)^2+15(5)+42=-158$

    Now we have four values to consider: $(-5, -58)$, $(1, 50)$, $(-7, -14)$, and $(5, -158)$.

    **Step 3.** Examine the values of $f$ resulting from step 1 and step 2 and determine which value is the greatest (absolute maximum) and which value is the least (absolute minimum).

    We see that

    <!-- -->

    -   the absolute maximum is $50$ and occurs when $x=1$; and
    -   the absolute minimum is $-158$ and occurs when $x=5$.

    Let's check our answer with the graph of $f(x)$ using graphing technology. Here we see that our conclusion is correct.

    ![](../../../assets/cemc/calculus-and-vectors/44308605-ex1.png)

#### Check Your Understanding C

##### Question

Determine the absolute extremes of the given function over the given interval:

$f(x)=2 x^3-21 x^2+36 x, 0 \leq x \leq 3$.

??? success "Answer"

    The absolute minimum occurs at $x=3$ and the minimum value is $-27$.

    The absolute maximum occurs at $x=1$ and the maximum value is $17$.

    **Feedback**

    Since all polynomials are continuous everywhere, the extreme value theorem guarantees that $f(x)=2 x^3-21 x^2+36 x$ attains an absolute maximum and minimum value over the interval $0 \leq x \leq 3$. The extreme values will occur either at a critical point in the interval or at one of the endpoints.

    Since $f^{\prime}(x)=6 x^2-42 x+36=6(x-6)(x-1)=0$ when $x=6 \ \text{and} \ 1$, the only critical point in the interval $0 \leq x \leq 3$ is $x=1$.

    We calculate:

    $\begin{aligned} &f(0)=0 \\ &f(1)=17 \\ &f(3)=-27 \end{aligned}$

    and conclude that the maximum value is $17$ and occurs at $x=1$, and the minimum value is $-27$ and occurs at $x=3$.

## Lesson Part 4

So let's put our newfound knowledge to use with a more challenging question.

### Examples

#### Challenge Question

Under the curve $y=f(x)=9-x^2$ for $-3 \leq x \leq 3$, a rectangle is drawn.

![The function y=9-x^2 with a rectangle drawn inside.](../../../assets/cemc/calculus-and-vectors/2e96284a-challenge_1.png)

The top left and right vertices of this rectangle are symmetrical points on the curve of $y=f(x)$.

The bottom left and right vertices of the rectangle are on the $x$-axis.

What is the maximum area of a rectangle that can be drawn under this curve?

??? success "Solution"

    To begin the solution to this question, let's first define the coordinates of a vertex on the rectangle.

    Let point $(p,f(p))$ be the top-right vertex of an arbitrary rectangle drawn under the curve of $y=f(x)$. In this case, since the point is the top right vertex of the rectangle, we know that $0 \leq p \leq 3$.

    Now that we've identified this point, let's make a sketch of the rectangle by using the information given in this problem.

    Since the top-right vertex is labeled $(p,f(p))$, then the top-left vertex will be $(-p,f(-p))$. The bottom-right vertex will be the point $(p,0)$, and the bottom-left vertex will be the point $(-p,0)$.

    ![](../../../assets/cemc/calculus-and-vectors/54c76f6f-challenge_2.png)

    Since we were asked for the maximum area of a rectangle that can be drawn under this curve, we must first determine an equation that represents the area of the rectangle in terms of $p$.

    The length, $l$, of the rectangle is the distance between the points $(p,0)$ and $(-p,0)$. So, $l=2p$.

    The width, $w$, of the rectangle is the height of the point $(p,f(p))$ above the $x$-axis, i.e., the $y$-coordinate of the point $(p,f(p))$, which in terms of $p$ is $f(p)=9-p^2$. So, $w=9-p^2$.

    Therefore, the area, $A=lw$, of the rectangle is represented by the equation

    $\begin{aligned} A(p) &= (2p)(9-p^2) \\ &=18p-2p^3, \text{ for } 0 \leq p \leq 3 \end{aligned}$

    So we now use the extreme value theorem to identify a maximum value. Recall that a maximum value can occur at a boundary point of the closed interval, or a point where $A'(p)=0$, or where $A'(p)$ does not exist.

    Since $A(0)=0=A(3)$, the maximum value will not occur at the end points of the interval.

    The function $A(p)$ for area is continuous along its entire domain and its graph, $y=A(p)$, does not include corners or cusps (i.e., there are no values of $p$ for which $A'(p)$ does not exist).

    Thus, a maximum will occur for a value where $A'(p)=0$. Finding such points by substituting $0$ into our derivative function,

    $\begin{aligned} A'(p) &= 18-6p^2 \\ 0&=18-6p^2 \\ p^2 &=3 \\ p &= \pm \sqrt{3} \end{aligned}$

    Since $0\leq p \leq 3$, the appropriate critical point is $p = + \sqrt{3}$, since this point is within the interval.

    Let's now substitute this value into our function for the area. Evaluating the area, by substituting $\sqrt{3}$ in for $p$,

    $$
    A \left ( \sqrt{3} \right ) = 18 \left ( \sqrt{3} \right ) - 2 \left ( \sqrt{3} \right )^3 \approx 20.8 \text{ units}^2
    $$

    Therefore, the maximum area of a rectangle drawn under this curve occurs at $p = + \sqrt{3}$, and this area is approximately $20.8 \text{ units}^2$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 1: Check Your Understanding B | Question 02 |
| Lesson Part 3: Check Your Understanding C | Question 03 |

## Review

### Question 01

State the absolute maximum and minimum values attained by the following function defined over the interval shown.

![The function f of x, described in detail below.](../../../assets/cemc/calculus-and-vectors/54372da2-cyua.png)

##### Image Description:** The function $f(x)$ increases from the point $(-7, -9)$ to $(-3.5, 6)$. Then the function decreases until the origin, and then increases until the point $(3, 9)$.

??? success "Answer"

    Minimum $= -9$

    Maximum $= 9$

    **Feedback**

    The absolute minimum occurs at $x=-7$, and the minimum value is $-9$.

    The absolute maximum occurs at $x=3$, and the maximum value is $9$.

### Question 02

Which graph has the given properties on the interval $x=-7$ to $x=2$?

<!-- -->

-   Absolute maximum at $x=-3$
-   Absolute minimum at $x=-5$
-   Local maximum at $x=-3$
-   Local minimum at $x=-1$

<!-- -->

a.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/5d805729-cyub-1.png)\
    **Image Description:** A function originating at the point $(-7, -5)$, before decreasing to the point $(-5, -7)$, before increasing to $(-3, 4)$, the function then decreases to the inflection point $(-1, 1)$, before ending at the point $(2, -2)$.
b.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/713ba356-cyub-2.png)\
    **Image Description:** A function originating at the point $(-7, -5)$, before decreasing to the point $(-5, -7)$, before increasing to $(-3, 1)$, the function then decreases to the point $(-1, -2)$, before increasing to the final point $(2, 4)$.
c.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/313e1e87-cyub-3.png)\
    **Image Description:** A function originating at the point $(-7, -7)$, before increasing to the inflection point $(-5, -5)$, before increasing to $(-3, 4)$, then decreasing to the point $(-1, 1)$, before ending by increasing to the point $(2, 1)$.
d.  ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/8aeb709e-cyub-4.png)\
    **Image Description:** A function originating at the point $(-7, -5)$, before decreasing to the point $(-5, -7)$, before increasing to $(-3, 4)$, the function then decreases to the point $(-1, -2)$, before increasing to the end point $(2, 1)$.

??? success "Answer"

    Graph d.

    **Feedback**

    Graph a does **not** have a local minimum at $x=-1$.

    Graph b does **not** have an absolute maximum at $x=-3$.

    Graph c does **not** have an absolute minimum at $x=-5$.

### Question 03

Determine the absolute extremes of the given function over the given interval:

$f(x)=2 x^3-21 x^2+36 x, 0 \leq x \leq 3$.

??? success "Answer"

    The absolute minimum occurs at $x=3$ and the minimum value is $-27$.

    The absolute maximum occurs at $x=1$ and the maximum value is $17$.

    **Feedback**

    Since all polynomials are continuous everywhere, the extreme value theorem guarantees that $f(x)=2 x^3-21 x^2+36 x$ attains an absolute maximum and minimum value over the interval $0 \leq x \leq 3$. The extreme values will occur either at a critical point in the interval or at one of the endpoints.

    Since $f^{\prime}(x)=6 x^2-42 x+36=6(x-6)(x-1)=0$ when $x=6 \ \text{and} \ 1$, the only critical point in the interval $0 \leq x \leq 3$ is $x=1$.

    We calculate:

    $\begin{aligned} &f(0)=0 \\ &f(1)=17 \\ &f(3)=-27 \end{aligned}$

    and conclude that the maximum value is $17$ and occurs at $x=1$, and the minimum value is $-27$ and occurs at $x=3$.

## 02.

<div class="applet" style="aspect-ratio: 850 / 515"><iframe src="https://www.geogebra.org/material/iframe/id/zyhjjaba/width/850/height/515/border/FFFFFF/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/zyhjjaba)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/zyhjjaba](https://ggbm.at/zyhjjaba)</small>

## Exercises

1.  Using the graphs provided, find the absolute minimum and absolute maximum value of $f(x)$ on the given interval. If there is no maximum or minimum, explain which part of the extreme value theorem is not satisfied.

    <!-- -->

    a.  ![f(x)=x^2-1 for x between -2 and 1; solid circle at (-2,f(-2)) and (1,f(1))](../../../assets/cemc/calculus-and-vectors/2598c373-exercise1a.png)
    b.  ![f(x)=x^2-1 for x between -2 and 1; open circle at (-2,f(-2)), solid at (-2,0), and solid at (1,f(1))](../../../assets/cemc/calculus-and-vectors/6520f7ae-exercise1b.png)
    c.  ![f(x)=x^2-1 for x between -2 and 1; solid circle at (-2,f(-2)), open at (0,f(0)), solid at (0, -2) and solid at (1,f(1))](../../../assets/cemc/calculus-and-vectors/fc32b8b3-exercise1c.png)

2.  Find the absolute maximum and minimum values of the function $f(x) = 3x^4 - 4x^3$ on the interval $[-1, 2]$.

3.  ![Semi circle of radius 2, y = 0, centred at origin](../../../assets/cemc/calculus-and-vectors/50cc95d0-exercise3.png) The graph of $f(x) = \sqrt{4 - x^2}$ is shown to the right. Determine the absolute maximum and absolute minimum values, if they exist, on each of the following intervals, and determine at which point(s) they occur.

    <!-- -->

    a.  $[-2, 2]$
    b.  $[-2, 0)$
    c.  $(-2, 2)$
    d.  $[1, 2)$

4.  Consider the graph of $y = f(x)$, shown below. For each of the following intervals, determine the location of all turning points over the interval, and determine the absolute maximum and minimum values of $f(x)$ over the interval, if they exist. ![Quartic with zeros at x=-7,0,4.5; turning points at (-5,4),(0,0),(3,1); positive leading coefficient](../../../assets/cemc/calculus-and-vectors/98d0419f-exercise4.png)

    <!-- -->

    a.  $(-\infty, \infty)$
    b.  $[-5, 3]$
    c.  $[0, 5]$
    d.  $(-3, 1)$

5.  Find the absolute maximum and minimum values for each of the following functions on the indicated intervals:

    <!-- -->

    a.  $f(x) = x^3 - 3x^2 - 9x + 5$ on $[0, 4]$
    b.  $g(x) = \dfrac{1}{x}$ on $[-3, -1]$
    c.  $h(x) = x^4 - 2x^2 + 1$ on $\left[-\tfrac{5}{4}, \tfrac{3}{2}\right]$
    d.  $s(x) = \begin{cases} 2 + \sqrt{x} &\text{ if } x \gt 0 \\ 2 + \sqrt{-x} &\text { if } x \leq 0 \end{cases}$ on $[-3, 4]$

6.  <!-- -->

    a.  Let $f(t) = \begin{cases} \sqrt{4 - t} &\text{ if } t \lt 4 \\ \sqrt{t - 4} &\text{ if } t \geq 4 \end{cases}$.

        <!-- -->

        i.  Explain why we can apply the extreme value theorem to $f(t)$ over $[0, 6]$.
        ii. Find the absolute minimum of $f(t)$ on the interval $[0, 6]$.

    b.  Let $g(s) = \dfrac{s - 1}{s + 1}$.

        <!-- -->

        i.  Explain why we can apply the extreme value theorem to $g(s)$ over $[0, 2]$.
        ii. Find the absolute maximum of $f(t)$ on the interval $[0, 2]$.

7.  Sketch the graph of a continuous function, $y = f(x)$, which has all of the following properties:

    <!-- -->

    -   $f(x)$ has a domain of $[0, 6]$
    -   $f(x)$ has an absolute maximum of $5$ when $x = 1$ and an absolute minimum of $-2$ when $x = 4$
    -   $f'(x) \gt 0$ for $0 \lt x \lt 1$ and $4 \lt x \lt 6$
    -   $f'(x) \lt 0$ for $2 \lt x \lt 4$
    -   $f'(1)$ does not exist and $f'(4) = 0$

8.  Use the extreme value theorem to find the absolute maximum and minimum values of $f(x) = \begin{cases} x^2 + 2x + 1 &\text{ if } x \leq 1 \\ -3x + 7 &\text{ if } x \gt 1 \end{cases}$ on the interval $[-2, 3]$. Support your answer using a sketch of $f(x)$ over $[-2, 3]$.

??? success "Answers"

    1.  <!-- -->

        a.  Absolute minimum value on $[-2, 1]$ is $-5$; absolute maximum value on $[-2, 1]$ is $-1$.
        b.  No absolute minimum value on $[-2, 1]$ as $f(x)$ is not continuous at $x = -2$; absolute maximum value on $[-2, 1]$ is $0$.
        c.  No absolute minimum value on $[-2, 1]$ as $f(x)$ is not continuous at $x = -2$; no absolute maximum value on $[-2, 1]$ as $f(x)$ is not continuous at $x = 0$.

    2.  The absolute max value is $16$ and occurs at $x = 2$; the absolute min value is $-1$ and occurs at $x = 1$.

    3.  <!-- -->

        a.  The absolute max value is $2$ and occurs at $x = 0$; the absolute min value is $0$ and occurs at $x = \pm 2$.
        b.  No absolute max; the absolute min value is $0$ and occurs at $x = -2$.
        c.  The absolute max value is $2$ and occurs at $x = 0$; no absolute min.
        d.  The absolute max value is $\sqrt{3}$ and occurs at $x = 1$; no absolute min.

    4.  <!-- -->

        a.  Turning points at $x = -5, x = 0, x = 3$; the absolute max value is $4$ and occurs at $x = -5$; no absolute min.
        b.  Turning points at $x = 0$; the absolute max value is $4$ and occurs at $x = -5$; the absolute min value is $0$ and occurs at $x = 0$.
        c.  Turning points at $x = 3$; the absolute max value is $1$ and occurs at $x = 3$; the absolute min value is $-2$ and occurs at $x = 5$.
        d.  Turning points at $x = 0$; no absolute max; the absolute min value is $0$ and occurs at $x = 0$.

    5.  <!-- -->

        a.  The absolute max value is $5$ and occurs at $x = 0$; the absolute min value is $-22$ and occurs at $x = 3$.
        b.  The absolute max value is $-\frac{1}{3}$ and occurs at $x = -3$; the absolute min value is $-1$ and occurs at $x = -1$.
        c.  The absolute max value is $\frac{25}{16}$ and occurs at $x = \frac{3}{2}$; the absolute minimum value is $0$ and occurs at $x = \pm 1$.
        d.  The absolute max value is $4$ and occurs at $x = 4$; the absolute min value is $2$ and occurs at $x = 0$.

    6.  <!-- -->

        a.  <!-- -->

            i.  $f$ is continuous on the interval.
            ii. $0$

        b.  <!-- -->

            i.  $g$ is continuous on the interval.
            ii. $\frac{1}{3}$

    7.  Answers may vary. A possible graph is shown below.\
        ![4x^2+1 for x less than or equal to 1, (7/9)(x-4)^2-2 for x between 1 and 6](../../../assets/cemc/calculus-and-vectors/0c690b98-answer7.png)

    8.  The absolute max value is $4$ and occurs at $x = 1$; the absolute min value is $-2$ and occurs at $x = 3$. A sketch is shown below.\
        ![y=(x+1)^2 for x between -2 and 1; y=-3x+7 for x between 1 and 3](../../../assets/cemc/calculus-and-vectors/4df27570-answer-solution8.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  To find the extreme values of $f(x)$, we first determine the values (if they exist) of the function at the interval's endpoints, the points where ( $f'(x) = 0$), and where the function is undefined.

        Note that $f(x) = 3x^4 - 4x^3$ is continuous on the entire interval, and $f'(x) = 12x^3 - 2x^2$ exists at all values in the interval, so there are no discontinuities, corners, or cusps on $y = f(x)$.

        Considering the endpoints:

        $$
        \begin{align*} f(-1) = 3(-1)^4 - 4(-1)^3 = 3 + 4 &= 7 \\ f(2) = 3(2)^4 - 4(2)^3 = 48 - 32 &= 16 \\ \end{align*}
        $$

        Determining the points where $f'(x) = 0$:

        $$
        \begin{align*} 0 &= f'(x) \\ &= 12x^3 - 12x^2 \\ &= 12x^2(x - 1) \\ x &= 0, 1 \end{align*}
        $$

        $$
        \begin{align*} f(0) = 3(0)^4 - 4(0)^3 &= 0 \\ f(1) = 3(1)^4 - 4(1)^3 &= -1 \\ \end{align*}
        $$

        Considering all of the calculated values, the absolute maximum of $f(x)$ is $16$, when $x = 2$. The absolute minimum is $-1$, which occurs when $x = 1$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  By inspection, the turning points of $f(x)$ on the interval occur at $x = -5, 0$, and $3$.

            By inspection, the absolute maximum value on the interval is $4$ and occurs at $x = -5$, since $f(x)$ tends to negative infinity as $x \to \pm \infty$, and this point lies above all other points on the graph. There is no absolute minimum since $f(x)$ arbitrarily large negative values as $x$ goes to positive or negative infinity.

        b.  By inspection, the turning points of $f(x)$ on the interval occur at $x = 0$.

            On the interval $[-5, 3]$, the absolute maximum of $f(x)$ on $\mathbb{R}$ (from (a)) is an endpoint of the interval, so it is clearly the absolute maximum of the interval. The minimum value of the function on the interval is $0$ and occurs at $x = 0$, since it is the only turning point and it is lower in value than the value of $f(x)$ at the endpoints.

        c.  By inspection, the turning points of $f(x)$ on the interval occur at $x = 3$.

            On the interval $[0, 5]$, the absolute maximum value is $1$ and occurs at $x = 3$, since it is the only local maximum and turning point of $f$ in the interval, and it is greater in value than the values of $f(x)$ at the endpoints. The absolute minimum value is $-2$ and occurs at $x = 5$ since there are no other turning points or critical points of $f$ in the interval, and it is lesser in value than the value of $f(x)$ at the endpoint $x = 0$.

        d.  By inspection, the turning points of $f(x)$ on the interval occur at $x = 0$.

            On the interval $(-3, 1)$, the absolute minimum value is $0$ and occurs at $x = 0$, since it is the only turning point of $f$ in the interval, and it is lesser in value than the limit of $f(x)$ at the endpoints $x = -3$ and $x = 1$. Since there are no other turning points or critical points in the interval, and the interval is open, there can be no absolute maximum on the interval.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  <!-- -->

            i.  $f(t)$ is continuous for all $t$ since

                $$
                \lim_{t \to 4^-} ~ f(t) = \lim_{t \to 4^-} \sqrt{4 - t} = 0 = \lim_{t \to 4^+} ~ f(t) = \lim_{t \to 4^+} \sqrt{4 - t}
                $$

                Since it is continuous for all $t$, it must be continuous on $[0, 6]$.

            ii. Evaluating the endpoints and testing for turning points,

                $$
                \begin{align*} f(0) &= \sqrt{4 - 0} = 2 \\ f(6) &= \sqrt{6 - 4} = \sqrt{2} \\ f'(t) &= \frac{-1}{2\sqrt{4 - t}}, t \lt 4 \\ &\neq 0 \\ f'(t) &= \frac{1}{2\sqrt{4 - t}}, t \geq 4 \\ &\neq 0 \end{align*}
                $$

                Since $f'(t)$ is undefined at $t = 4$, we evaluate $f(4) = 0$. Comparing values, we see that $f$ obtains its absolute minimum value of $0$ on $[0, 6]$ at $x = 0$.

        b.  <!-- -->

            i.  By inspection, $g(s)$ is continuous for all $s$ except $s = -1$, but this is not the interval $[0, 2]$, so $g$ is continuous for $0 \leq s \leq 2$.

            ii. Evaluating the endpoints and testing for turning points,

                $$
                \begin{align*} g(0) &= -1 \\ g(2) &= \frac{1}{3} \\ g'(t) &= \frac{2}{(s + 1)^2} \\ &\neq 0 \\ \end{align*}
                $$

                Comparing values, we see that $f$ obtains its maximum value of $\frac{1}{3}$ on $[0, 2]$ at $x = 2$.

    7.  There is no solution provided for this question.

    8.  To apply the extreme value theorem, we must first verify that $f(x)$ is continuous at $x = 1$ (it is clearly continuous everywhere else).

        $$
        \lim_{x \to 1^-} f(x) = \lim_{x \to 1^-} (x^2 + 2x + 1) = (1)^2 + 2(1) + 1 = 4
        $$

        $$
        \lim_{x \to 1^+} f(x) = \lim_{x \to 1^+} (-3x + 7) = -3(1) + 7 = 4
        $$

        As the left and right side limits are equal, $f$ is continuous at $x = 1$, and hence everywhere on $\mathbb{R}$, and thus also on $[-2, 3]$.

        Differentiating,

        $$
        f'(x) = \begin{cases} 2x + 2 &\text{ if } x \lt 1 \\ -3 &\text{ if } x \gt 1 \end{cases}
        $$

        Note that $\displaystyle \lim_{x \to 1^-} (2x + 2) = 4 \neq -3$, so $f'(x)$ is not continuous at $x = 1$. Also, $f'(x) = 0$ when $x = -1$, so the critical points of $f$ are at $x = \pm 1$.

        Therefore, the absolute maximum and minimum of $f$ must occur at $x = -2, -1, 1$, or $3$.

        $$
        f(-2) = (-2)^2 + 2(-2) + 1 = 1
        $$

        $$
        f(-1) = (-1)^2 + 2(-1) + 1 = 0
        $$

        $$
        f(1) = (1)^2 + 2(1) + 1 = 4
        $$

        $$
        f(3) = (3)^2 + 2(3) + 1 = -2
        $$

        Comparing values, the absolute maximum of $f(x)$ is $4$, occurring at $x = 1$; the absolute minimum of $f(x)$ is $-2$, occuring at $x = 3$. This is evident from the sketch of the graph:

        ![y=(x+1)^2 for x between -2 and 1; y=-3x+7 for x between 1 and 3](../../../assets/cemc/calculus-and-vectors/4df27570-answer-solution8.png)
