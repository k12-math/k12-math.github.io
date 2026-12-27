---
title: "Lesson 5: Combining Transformations"
source: "https://courseware.cemc.uwaterloo.ca/44/152/assignments/1191"
course: "Introduction to Functions"
---

# Lesson 5: Combining Transformations

## Let's Start Thinking

### Transformations

We are now at the point in our discussion of graphing and transformations where we're ready to put everything together.

<!-- -->

-   We've seen horizontal and vertical translations, which are indicated by the notation $y=f(x-h)+k$.
-   We've also discussed reflections in the $y$-axis as well as horizontal stretches or compressions. Both of these types of transformations are written as $y=f(bx)$.
-   Finally, we also worked with reflections in the $x$-axis and vertical stretches or compressions. These types of transformations can be written as $y=af(x)$.

In this lesson, we'll be combining all of these transformations.

We'll see how to write multiple transformations using function notation and apply them to sketch more complicated graphs.

!!! abstract "Lesson goals"

    <!-- -->

    -   Identify the transformations that are applied to the graph of $y=f(x)$ to obtain the graph of $y=af(b(x-h))+k$.
    -   Sketch the graph of a function by applying transformations to a base graph in an appropriate order.
    -   Identify the domain and range of a transformed function.

### Try This

The function $g(x)$ is the result of applying transformations to the function $f(x)$.

The graph of $y=f(x)$ is shown here:

![The function f of x consists of a straight line connecting the point (negative 2, 7) to (1, negative 2) which is connected by a straight line to the point (4, negative 2) which is connected by a curved line to the point (8, negative 6).](../../../assets/cemc/introduction-to-functions/66658e62-try-this-1.svg)

Here is the graph of $y=g(x)$:

![The function g of x consists of a straight line connecting the point (negative 7, negative 2) to (negative 1, 7) which is connected by a straight line to the point (5, 7) which is connected by a curved line to the point (13, 11).](../../../assets/cemc/introduction-to-functions/75415ffd-try-this-2.svg)

Define the function $g(x)$ in terms of $f(x)$. That is, write the function in the form $g(x)=af(b(x-h))+k$.

## Summary of Transformations

### Translations

!!! info ""

    Recall

    A translation is a type of transformation that changes the location of a function in the plane. The shape, size, and orientation of the function do not change.

    Translations can be represented in function notation:

    $y=f(x-h)+k$ represents the image of the function $y=f(x)$ translated horizontally by $h$ units and vertically by $k$ units.

    <!-- -->

    -   If $h \gt 0$, translate to the right.
    -   If $h \lt 0$, translate to the left.
    -   If $k \gt 0$, translate up.
    -   If $k \lt 0$, translate down.

On the graph, $g(x)=f(x-3)+4$ is a translation of $y=f(x)$. It has been translated $3$ units to the right and $4$ units up.

![The points (negative 2, 0), (negative 1, 2), and (0, 0) on y equals f of x are translated to (1, 4), (2, 6), and (3, 4) on y equals g of x.](../../../assets/cemc/introduction-to-functions/607cbda2-Graph0-translation.svg)

### Horizontal Reflections, Stretches, and Compressions

!!! info ""

    Recall

    When a reflection in the $y$-axis is applied to a function, points are reflected to the opposite side of the $y$-axis so that they are the same distance away from the axis as the original point, with the same $y$-coordinate.

    When a horizontal stretch is applied to a function, all of the points that are not on the $y$-axis are moved so that they are horizontally farther from the $y$-axis by a given factor.

    When a horizontal compression is applied to a function, all of the points that are not on the $y$-axis are moved so that they are horizontally closer to the $y$-axis by a given factor.

    These types of transformations are described as $y=f(bx)$ in function notation, depending on the value of $b$.

    | $b$ Value | Relative to $y=f(x)$, $y=f(bx)$ represents... |
    | --- | --- |
    | $b \gt 1$ | a horizontal compression |
    | $b=1$ | no change to the function |
    | $0 \lt b \lt 1$ | a horizontal stretch |
    | $-1 \lt b \lt 0$ | a horizontal stretch, and a reflection in the $y$-axis |
    | $b=-1$ | a reflection in the $y$-axis |
    | $b \lt -1$ | a horizontal compression and a reflection in the $y$-axis |

**Graph 1: Reflection in the $y$-axis**

On the graph, $g(x)=f(-x)$ represents a reflection of $y=f(x)$ in the $y$-axis.

![The points (negative 3, negative 3), (negative 2, negative 1), and (negative 1, negative 3) on y equals f of x are reflected to (3, negative 3), (2, negative 1), and (1, negative 3) on y equals g of x.](../../../assets/cemc/introduction-to-functions/16659d05-Graph-1.svg)

**Graph 2: Horizontal Stretch**

On the graph, $g(x)=f\left(\dfrac13x \right)$is a horizontal stretch of $y=f(x)$ by a factor of $3$. All of the points on $g(x)$(that are not on the $y$-axis) are three times farther from the $y$-axis than the points on $f(x)$.

![The points (negative 1, 5), (0, 3), and (1, 5) on y equals f of x are stretched to (negative 3, 5), (0, 3), and (3, 5) on y equals g of x.](../../../assets/cemc/introduction-to-functions/1e8586b7-Graph-2.svg)

**Graph 3: Horizontal Compression**

On the graph, $g(x)=f(2x)$ is a horizontal compression of $y=f(x)$ by a factor of $2$. All of the points on $g(x)$ (that are not on the $y$-axis) are closer to the $y$-axis than the points on $f(x)$ (i.e., the distance has been divided in half).

![The points (negative 1, 5), (0, 3), and (1, 5) on y equals f of x are compressed to (negative 0.5, 5), (0, 3), and (0.5, 5) on y equals g of x.](../../../assets/cemc/introduction-to-functions/4c340db0-Graph-3.svg)

### Vertical Reflections, Stretches, and Compressions

!!! info ""

    Recall

    When a reflection in the $x$-axis is applied to a function, points are reflected to the opposite side of the $x$-axis so that they are the same distance away from the axis as the original point, with the same $x$-coordinate.

    When a vertical stretch is applied to a function, all of the points that are not on the $x$-axis are moved so that they are farther from the $x$-axis by a given factor.

    When a vertical compression is applied to a function, all of the points that are not on the $x$-axis are moved so that they are closer to the $x$-axis by a given factor.

    These types of transformations are described as $y=af(x)$ in function notation, depending on the value of $a$.

    | $a$ Value | Relative to $y=f(x)$, $y=af(x)$ represents... |
    | --- | --- |
    | $a \gt 1$ | a vertical stretch |
    | $a=1$ | no change to the function |
    | $0 \lt a \lt 1$ | a vertical compression |
    | $-1 \lt a \lt 0$ | a vertical compression, and a reflection in the $x$-axis |
    | $a=-1$ | a reflection in the $x$-axis |
    | $a \lt -1$ | a vertical stretch and a reflection in the $x$-axis |

**Graph 1: Reflection in the $x$-axis**

On the graph, $g(x)=-f(x)$ represents a reflection of $y=f(x)$ in the $x$-axis.

![The points (negative 1, 3), (0, 1), and (1, 3) on y equals f of x are reflected to (negative 1, negative 3), (0, negative 1), and (1, negative 3) on y equals g of x.](../../../assets/cemc/introduction-to-functions/d9f39959-Graph-1-xaxis.svg)

**Graph 2: Vertical Stretch**

On the graph, $g(x)=4f(x)$ is a vertical stretch of $y=f(x)$ by a factor of $4$. All of the points on $g(x)$ (that are not on the $x$-axis) are four times farther from the $x$-axis than the points on $f(x)$.

**![The points (negative 1, 5), (0, 3), and (1, 5) on y equals f of x are stretched to (negative 1, 20), (0, 12), and (1, 20) on y equals g of x.](../../../assets/cemc/introduction-to-functions/3ad5ebf2-Graph-2-xaxis.svg)**

**Graph 3: Vertical Compression**

On the graph, $g(x)=\dfrac15f(x)$ is a vertical compression of $y=f(x)$ by a factor of $5$. All of the points on $g(x)$(that are not on the $x$-axis) are closer to the $x$-axis than the points on $f(x)$ (i.e., one-fifth of the distance).

**![The points (negative 1, 5), (0, 3), and (1, 5) on y equals f of x are compressed to (negative 1, 1), (0, 3 over 5), and (1, 1) on y equals g of x.](../../../assets/cemc/introduction-to-functions/6b6f5ecd-Graph-3-xaxis.svg)**

## Combining Transformations in Function Notation

### General Form for Transformations

Now that we've reviewed all of the different transformations, we need to consider how to put them all together.

!!! info ""

    The general equation of a function containing multiple transformations on $y=f(x)$ is

    $y=af(b(x-h))+k$

We've already seen the parameters $a$, $b$, $h$, and $k$ before, as they're associated with particular transformations.

<!-- -->

-   The value of $a$ indicates whether there's a reflection in the $x$-axis and/or a vertical stretch or compression.
-   The value of $b$ indicates whether there is a reflection in the $y$-axis and/or a horizontal stretch or compression.
-   The value of $h$ is associated with the horizontal translation.
-   The value of $k$ is associated with a vertical translation.

This can be summarized in the following way:

|   |   |
| --- | --- |
| $a$ | Reflection in $x$-axis and/or Vertical Stretch or Compression |
| $b$ | Reflection in $y$-axis and/or Horizontal Stretch or Compression |
| $h$ | Horizontal Translation |
| $k$ | Vertical Translation |

In previous lessons, you've seen the specific cases of each of these parameters discussed in much greater detail. Now we're going to look at some examples that involve multiple transformations on the same function.

### Example 1

!!! info ""

    List the transformations that are applied to the graph of $y=f(x)$ to obtain the following graphs:

    <!-- -->

    a.  $y=3f\left(-\dfrac12 \left(x+7\right) \right)-6$
    b.  $y=-\dfrac15f(4x-12)+1$

We can do this by identifying and interpreting the values $a$, $b$, $h$, and $k$.

#### Solution — Part A

$y=3f\left(-\dfrac12 \left(x+7\right) \right)-6$

For this function, we have the following:

<!-- -->

-   $a=3$, so there is a vertical stretch by a factor of $3$.
-   $b = -\dfrac12$, so there is both a reflection in the $y$-axis and a horizontal stretch by a factor of $2$.
-   $h=-7$, so there is a translation left $7$ units (recall that $x - h$, in this case, is $x + 7 = x - (-7)$).
-   $k=-6$, so there is a translation down $6$ units.

#### Solution — Part B

$y=-\dfrac15f(4x-12)+1$

First, this equation is not quite in the form that we need it to be in.

Remember that the input of the function needs to be a number, $b$, multiplied by another factor in brackets, $(x - h)$.

We can accomplish this by common factoring the expression $4x - 12$.

Then the equation becomes

$\begin{aligned} y &=-\dfrac15f(4x-12)+1 \\ &= -\dfrac{1}{5} f(4(x - 3)) + 1 \end{aligned}$

Now we can quickly identify $a$, $b$, $h$, and $k$.

<!-- -->

-   $a=-\dfrac15$, so there is both a reflection in the $x$-axis and a vertical compression by a factor of $5$.
-   $b =4$, so there is a horizontal compression by a factor of $4$.
-   $h=3$, so there is a translation right $3$ units (recall that $x - h$, in this case, $x - 3$; i.e., $x - (+3)$).
-   $k=1$, so there is a translation up $1$ unit.

### Check Your Understanding 1

#### Question — Version 1

What transformations that needed to transform $y=f(x)$ into $y=-f\left(-\dfrac{1}{5} x-\dfrac{1}{5}\right)-7$.

Select and describe all of the transformations applied.

<!-- -->

a.  A reflection in the $x$-axis?
b.  A reflection in the $y$-axis?
c.  A vertical stretch? If so, by what factor?
d.  A horizontal stretch? If so, by what factor?
e.  A horizontal translation left? If so, by how many units?
f.  A vertical translation down? If so, by how many units?

#### Answer — Version 1

<!-- -->

a.  There is a reflection in the $x$-axis.
b.  There is a reflection in the $y$-axis.
c.  There is no vertical stretch.
d.  There is a horizontal stretch by a factor of $5$.
e.  There is a horizontal translation left by $1$ unit.
f.  There is a vertical translation down by $7$ units.

#### Feedback — Version 1

The equation can be written in the form $y=a f(b(x-h))+k$ as $y=-f\left(-\dfrac{1}{5}(x+1)\right)-7$.

Since $a \lt 0$, there is a reflection in the $x$-axis.

Since $a=-1$, there is no vertical stretch.

Since $b \lt 0$, there is a reflection in the $y$-axis.

Since $b=-\dfrac{1}{5}$, there is a horizontal stretch by a factor of $5$.

Since $h=-1$, there is a horizontal translation left by $1$ unit.

Since $k=-7$, there is a vertical translation down by $7$ units.

#### Question — Version 2

What transformations that needed to transform $y=f(x)$ into $y=2f\left(5x-15\right)+4$.

Select and describe all of the transformations applied.

<!-- -->

a.  A reflection in the $x$-axis?
b.  A reflection in the $y$-axis?
c.  A vertical stretch? If so, by what factor?
d.  A horizontal compression? If so, by what factor?
e.  A horizontal translation right? If so, by how many units?
f.  A vertical translation up? If so, by how many units?

#### Answer — Version 2

<!-- -->

c.  There is a vertical stretch by a factor of $2$.
d.  There is a horizontal compression by a factor of $5$.
e.  There is a horizontal translation right by $3$ unit.
f.  There is a vertical translation up by $4$ units.

#### Feedback — Version 2

The equation can be written in the form $y=a f(b(x-h))+k$ as $y=2 f(5(x-3))+4$.

Since $a\gt 0$, there is no reflection in the $x$-axis.

Since $a=2$, there is a vertical stretch by a factor of $2$.

Since $b \gt 0$, there is no reflection in the $y$-axis.

Since $b=5$, there is a horizontal compression by a factor of $5$.

Since $h=3$, there is a horizontal comslation right by $3$ units.

Since $k=4$, there is a vertical translation up by $4$ units.

#### Interactive Version

[Name the Transformations](https://www.geogebra.org/m/fuvqmvj5)

### Transformation Notation for Different Function Types

Remember that $y=af(b(x-h))+k$ represents multiple transformations that can be applied to the function $y=f(x).$

Here, we will apply that notation to some specific types of functions.

**Function 1: $f(x)=x^2$**

The general equation describing multiple possible transformations is $y=a(b(x-h))^2+k$.

Note that this can be written as $y=ab^2(x-h)^2+k$, which is a more common form for the equation of a quadratic function to take (i.e., vertex form).

**Function 2: $f(x)=\sqrt x$**

The general equation describing multiple possible transformations is $y=a\sqrt{b(x-h)}+k$.

**Function 3: $f(x) = \dfrac1x$**

The general equation describing multiple possible transformations is $y=a\left(\dfrac1{b(x-h)}\right)+k$. This can be written as $y=\dfrac a{b(x-h)}+k$.

### Example 2

!!! info ""

    Write the equation of $g(x)$, which is obtained by applying the following transformations to $f(x)=\dfrac1x$:

    <!-- -->

    -   A vertical stretch by a factor of $2$.
    -   A reflection in the $y$-axis.
    -   A horizontal stretch by a factor of $4$.
    -   Translations $7$ units to the right and $5$ units up.

**Solution**

The equation of the image function will be written in the form $g(x)=\dfrac a{b(x-h)}+k$.

The vertical stretch by a factor of $2$ means that $a=2$.

The reflection in the $y$-axis and horizontal stretch by a factor of $4$ mean that $b=-\dfrac14$.

The translation $7$ units to the right means $h=7$ and the translation $5$ units up means $k=5$.

Thus, the function is $g(x)=\dfrac2{-\frac14(x-7)}+5$. This can be simplified to $g(x)=-\dfrac8{x-7}+5$.

### Order of Transformations

!!! info ""

    To achieve an accurate graph of $y=af(b(x-h))+k$, not only is it important to identify the transformations correctly, but these transformations must be applied in an appropriate order.

    In particular, the following two conditions must be met.

    <!-- -->

    -   Reflections in the $y$-axis, horizontal stretches, and horizontal compressions must be applied before horizontal translations.
    -   Reflections in the $x$-axis, vertical stretches, and vertical compressions must be applied before vertical translations.

If you don't follow these guidelines, it's not likely that the graph you sketch will be the correct graph.

Here are two approaches you can take to ensure that these conditions are met.

**Approach 1 (Left to Right):**

The first approach is to work through the parameters in the order in which they appear in function notation, from left to right.

<!-- -->

1.  Apply transformations associated with $a$.
2.  Apply transformations associated with $b$.
3.  Apply transformations associated with $h$ and $k$.

**Approach 2 (RST):**

The second approach is the RST approach.

<!-- -->

1.  Apply **r**eflections (R).
2.  Apply both horizontal and vertical **s**tretches or compressions (S).
3.  Apply **t**ranslations (T).

These aren't the only two sequences of transformations that produce an accurate graph. However, they might be the easiest to remember.

### Example 3

!!! info ""

    Describe the transformations, in an appropriate order, that must be applied to the following:

    <!-- -->

    a.  $f(x)=\sqrt x$ to obtain the graph of $y= \dfrac13\sqrt {-\dfrac15 \left(x-4\right)}$
    b.  $f(x)=\dfrac1x$ to obtain the graph of $y=\dfrac{{-2}}{x+{5}}{-7}$

#### Solution — Part A

$y= \dfrac13\sqrt {-\dfrac15 \left(x-4\right)}$

From this equation, we can identify $a=\dfrac{1}{3}$, $b=-\dfrac{1}{5}$, and $h=4$ (notice that $x-h=x-(+4)$).

Note that there appears to be no $k$ value. But this just means that $k=0$. So there won't be a vertical translation.

We could answer this question using the left to right approach by listing all of the transformations associated with $a$, then $b$, and finally with $h$, in that order.

**“Left to Right” Solution**

This leaves us with the following list.

<!-- -->

1.  Vertical compression by a factor of $3$ since $a=\dfrac{1}{3}$
2.  Reflection in the $y$-axis since $b$ is negative
3.  Horizontal stretch by a factor of $5$ since $b=-\dfrac{1}{5}$
4.  Translation $4$ units to the right since $h = 4$

Using the RST approach, our list would consist of exactly the same transformations but in a different order.

**“RST” Solution**

Here, we start with all reflections.

<!-- -->

1.  Reflection in the ​$y$-axis

Then, all stretches and compressions are applied.

<!-- -->

2.  Horizontal stretch by a factor of $5$
3.  Vertical compression by a factor of $3$

We finish with the translation.

<!-- -->

4.  Translation $4$ units to the right

These are only two of the possible sequences of transformations that will produce an accurate graph.

In both cases, the horizontal stretch and the reflection in the $y$-axis are applied before the horizontal translation.

#### Solution — Part B

Recall part b): Describe the transformations, in an appropriate order, that must be applied to $f(x)=\dfrac1x$ to obtain the graph of $y=\dfrac{{-2}}{x+{5}}{-7}$.

Start by identifying that $a=-2$, $h=-5$ (recall that $x - h = x - (-5)$)​​​​​, and $k=-7$.

Here there appears to be no $b$ value, but this just means that $b = 1$, which has no effect on the function.

**“Left to Right” Solution**

Listing all the transformations in order from left to right, starting with $a$, then $h$ and $k$, gives the following list.

<!-- -->

1.  Reflection in $x$-axis since $a$ is negative
2.  Vertical stretch by a factor of $2$ since $a = -2$
3.  Translation $5$ units to the left
4.  Translation $7$ units down

**“RST” Solution**

It turns out that the RST approach of listing all of the reflections, followed by stretches and compressions, followed by translations, would also produce the same sequence.

### Check Your Understanding 2

#### Question — Version 1

Consider this graph of $f(x)=x^2$.

![The function y equals x squared is a upward facing parabola with its vertex at (0, 0) and passing through the points (negative 1, 1) and (1, 1).](../../../assets/cemc/introduction-to-functions/167f0635-CYU2-Version1-BaseFunction.png)

Which of the following four graphs is of $y= 5(x + 1)^2 -4$?

**Graph A**

![The function on graph A has its vertex at the point (negative 1, negative 4) and passes through the points (negative 2, 1) and (0, 1).](../../../assets/cemc/introduction-to-functions/84c2e210-CYU2-Version1-GraphA.png)

**Graph B**

![The function on graph B has its vertex at the point (negative 1, negative 4) and passes through the points (negative 6, 1) and (4, 1).](../../../assets/cemc/introduction-to-functions/69aaefd1-CYU2-Version1-GraphB.png)

**Graph C**

![The function on graph C has its vertex at the point (1, negative 4) and passes through the points (0, 1) and (2, 1).](../../../assets/cemc/introduction-to-functions/b053b0e3-CYU2-Version1-GraphC.png)

**Graph D**

![The function on graph B has its vertex at the point (negative 1, negative 4) and passes through the points (negative 2, negative 9) and (0, negative 9).](../../../assets/cemc/introduction-to-functions/70d61e95-CYU2-Version1-GraphD.png)

#### Answer — Version 1

Graph A

#### Feedback — Version 1

The graph of $y= 5(x + 1)^2 -4$ is obtained by applying the following transformations to $f(x)=x^2$:

<!-- -->

-   A vertical stretch by a factor of $5$.
-   A translation left $1$ unit.
-   A translation down $4$ units.

$\vphantom{y=(((f)*(u))*(n))*(c)}f(x)=x^2$

![The function y equals x squared has its vertex at the point (0, 0) and passes through the points (negative 1, 1) and (1, 1).](../../../assets/cemc/introduction-to-functions/167f0635-CYU2-Version1-BaseFunction.png)

$y= 5(x + 1)^2 -4$

![The function on graph A has its vertex at the point (negative 1, negative 4) and passes through the points (negative 2, 1) and (0, 1).](../../../assets/cemc/introduction-to-functions/84c2e210-CYU2-Version1-GraphA.png)

#### Question — Version 2

Consider this graph of $g(x)=\sqrt{x}$.

![The function y equals the square root of x originates at the point (0, 0) and passes through the point (1, 1).](../../../assets/cemc/introduction-to-functions/0bb482f6-CYU2-Version2-BaseFunction.png)

Which of the following four graphs is of $y= -\sqrt{\dfrac{1}{3}(x-5)}+5$?

**Graph A**

![The function on graph A originates at the point (5, 5) and passes through the points (8, 6).](../../../assets/cemc/introduction-to-functions/e6dc0dd3-CYU2-Version2-GraphA.png)

**Graph B**

![The function on graph B originates at the point (5, 5) and passes through the points (8, 4).](../../../assets/cemc/introduction-to-functions/250bda2a-CYU2-Version2-GraphB.png)

**Graph C**

![The function on graph C originates at the point (5, 5) and passes through the points (8, 2).](../../../assets/cemc/introduction-to-functions/2f7bdb6f-CYU2-Version2-GraphC.png)

**Graph D**

![The function on graph B originates at the point (5, 5) and passes through the points (2, 4).](../../../assets/cemc/introduction-to-functions/f8f58262-CYU2-Version2-GraphD.png)

#### Answer — Version 2

Graph B

#### Feedback — Version 2

The graph of $y= -\sqrt{\dfrac{1}{3}(x-5)}+5$ is obtained by applying the following transformations to $g(x)=\sqrt{x}$:

<!-- -->

-   A reflection in the $x$-axis.
-   A horizontal stretch by a factor of $3$.
-   A translation right $5$ units.
-   A translation up $5$ units.

$\vphantom{\sqrt{\dfrac{1}{3}}}g(x)=\sqrt{x}$

![The function y equals the square root of x originates at the point (0, 0) and passes through the point (1, 1).](../../../assets/cemc/introduction-to-functions/0bb482f6-CYU2-Version2-BaseFunction.png)

$y= -\sqrt{\dfrac{1}{3}(x-5)}+5$

![The function on graph B originates at the point (5, 5) and passes through the points (8, 4).](../../../assets/cemc/introduction-to-functions/250bda2a-CYU2-Version2-GraphB.png)

#### Question — Version 3

Consider this graph of $h(x)=\dfrac{1}{x}$.

![The function y equals 1 over x has a horizontal asymptote at y equals 0, a vertical asymptote at x equals 0, and passes through the point (1, 1).](../../../assets/cemc/introduction-to-functions/6d42ba0e-CYU2-Version3-BaseFunction.png)

Which of the following four graphs is of $y= - \dfrac{5}{x - 5} -5$?

**Graph A**

![The function y equals 1 over x has a horizontal asymptote at y equals negative 5, a vertical asymptote at x equals negative 5, and passes through the point (negative 4, negative 10).](../../../assets/cemc/introduction-to-functions/9238b7a5-CYU2-Version3-GraphA.png)

**Graph B**

![The function y equals 1 over x has a horizontal asymptote at y equals negative 5, a vertical asymptote at x equals 5, and passes through the point (5.5, negative 5.5).](../../../assets/cemc/introduction-to-functions/d51156d6-CYU2-Version3-GraphB.png)

**Graph C**

![The function y equals 1 over x has a horizontal asymptote at y equals negative 5, a vertical asymptote at x equals 5, and passes through the point (6, negative 10).](../../../assets/cemc/introduction-to-functions/847f928d-CYU2-Version3-GraphC.png)

**Graph D**

![The function y equals 1 over x has a horizontal asymptote at y equals negative 5, a vertical asymptote at x equals 5, and passes through the point (6, 0).](../../../assets/cemc/introduction-to-functions/4f5706a7-CYU2-Version3-GraphD.png)

#### Answer — Version 3

Graph C

#### Feedback — Version 3

The graph of $y= 5(x + 1)^2 -4$ is obtained by applying the following transformations to $h(x)=\dfrac{1}{x}$:

<!-- -->

-   A reflection in the $x$-axis.
-   A vertical stretch by a factor of $5$.
-   A translation right $5$ units.
-   A translation down $5$ units.

$h(x)=\dfrac{1}{x}$

![The function y equals 1 over x has a horizontal asymptote at y equals 0, a vertical asymptote at x equals 0, and passes through the point (1, 1).](../../../assets/cemc/introduction-to-functions/6d42ba0e-CYU2-Version3-BaseFunction.png)

$y= - \dfrac{5}{x - 5} -5$

![The function y equals 1 over x has a horizontal asymptote at y equals negative 5, a vertical asymptote at x equals 5, and passes through the point (6, negative 10).](../../../assets/cemc/introduction-to-functions/847f928d-CYU2-Version3-GraphC.png)

### Check Your Understanding 3

#### Question — Version 1

Which list of transformations, when applied in the given order to $f(x)=\sqrt{x}$, produces $g(x)=-\dfrac{1}{5}\sqrt{2(x+4)}-8$?

**List A**

<!-- -->

1.  Horizontal compression by a factor of $2$.
2.  Translation left $4$ units.
3.  Translation down $8$ units.
4.  Vertical compression by a factor of $5$.
5.  Reflection in the $x$-axis.

**List B**

<!-- -->

1.  Vertical compression by a factor of $5$.
2.  Reflection in the $x$-axis.
3.  Horizontal compression by a factor of $2$.
4.  Translation down $8$ units.
5.  Translation left $4$ units.

#### Answer — Version 1

List B

#### Feedback — Version 1

**List A**

Since the vertical compression and the reflection in the $x$-axis are applied after the vertical translation down, List A does not produce the given function.

**List B**

Since the vertical compression and the reflection in the $x$-axis are applied before the vertical translation down, and, the horizontal compression is applied before the horizontal translation left, List B produces the given function.

#### Question — Version 2

Which list of transformations, when applied in the given order to $f(x)=\sqrt{x}$, produces $g(x)=-\dfrac{1}{5}\sqrt{2(x+4)}-8$?

**List A**

<!-- -->

1.  Reflection in the $x$-axis.
2.  Vertical compression by a factor of $5$.
3.  Horizontal compression by a factor of $2$.
4.  Translation left $4$ units.
5.  Translation down $8$ units.

**List B**

<!-- -->

1.  Translation left $4$ units.
2.  Reflection in the $x$-axis.
3.  Vertical compression by a factor of $5$.
4.  Horizontal compression by a factor of $2$.
5.  Translation down $8$ units.

#### Answer — Version 2

List A

#### Feedback — Version 2

**List A**

Since the vertical compression and the reflection in the $x$-axis are applied before the vertical translation down, and, the horizontal compression is applied before the horizontal translation left, List A produces the given function.

**List B**

Since the horizontal compression is applied after the horizontal translation left, List B does not produce the given function.

## Sketching Graphs With Multiple Transformations

In this section, we will be looking at examples that involve sketching functions by applying multiple transformations.

### Example 4

!!! info ""

    Consider the function $g(x)=\dfrac1{7-x}+3$.

    <!-- -->

    a.  Sketch the graph of $g(x)$.
    b.  State the domain and range of $g(x)$.

#### Solution — Part A

Here, we can use the base function $f(x)=\dfrac1x$.

$g(x)$ can be written in terms of $f(x)$, as $g(x)=f(7-x)+3$.

To identify the transformations on $f(x)$, the equation needs to be in the form $g(x)=a(f(b(x-h))+k$.

Since $7-x=-(x-7)$, we can write $g(x)=f(-(x-7))+3$.

So $b=-1$, $h=7$, and $k=3$. (Note that $a=1$, which doesn't affect the graph.)

!!! info ""

    The transformations that need to be applied to $f(x)=\dfrac1x$ to obtain $g(x)$ are:

    <!-- -->

    -   A reflection in the $y$-axis (since $b=-1$).
    -   Translations $7$ units to the right and $3$ units up (since $h=7$ and $k=3$).

Start with the graph of $f(x)=\dfrac1x$ and apply the reflection in the $y$-axis.

![The function y equals 1 over x is reflected across the y-axis to become the function y equals 1 over negative x..](../../../assets/cemc/introduction-to-functions/1306dbd7-Example4-1.svg)

Then, translate each point on the curve and both of the asymptotes $7$ units to the right and $3$ units up to obtain the graph of $g(x)=\dfrac1{7-x}+3$.

![](../../../assets/cemc/introduction-to-functions/cd963036-Example4-2.svg)

!!! info ""

    Notes:

    <!-- -->

    -   The vertical asymptote was only affected by the translation to the right (not the translation up).
    -   The horizontal asymptote was only affected by the translation up (not the translation to the right).

#### Solution — Part B

By examining the graph obtained in Part A, we can identify both the domain and range of $g(x)$.

The vertical asymptote is now at $x=7$, so the domain is $\{x \in \mathbb{R}\mid x \neq 7\}$.

The horizontal asymptote is now at $y=3$, so the range is $\{y \in \mathbb{R} \mid y \neq 3\}$.

### Example 5

!!! info ""

    Sketch the graph of the function $g(x)=-5 \sqrt{\dfrac13(x+6)}-4$ and state its domain and range.

??? success "Solution"

    $g(x)$ is a transformed version of the square root function.

    So consider $f(x)=\sqrt x$ as a base function.

    If $f(x)=\sqrt x$, then $g(x) =-5f\left(\dfrac13(x+6) \right)-4$.

    In this notation, we see that $a = -5$, $b = \dfrac{1}{3}$, $h = -6$, and $k = -4$.

    These values allow us to identify which transformations to apply to $f(x)$.

    !!! info ""

        Transformations to apply to $f(x)=\sqrt x$:

        <!-- -->

        -   $a \lt 0$, so there is a reflection in $x$-axis.
        -   $a=-5$, so there is a vertical stretch by a factor of $5$.
        -   $b = \dfrac13$, so there is a horizontal stretch by a factor of $3$.
        -   $h=-6$, $k=-4$, so there are two translations. A translation left $6$ units and a translation down $4$ units.

    The order that we've listed these transformations would produce an accurate sketch.

    So to sketch, let's start with the graph of $f(x) = \sqrt{x}$ and apply the transformations on the list.

    ![](../../../assets/cemc/introduction-to-functions/0c83d1a1-Example5-1.svg)

    First, apply the reflection in the $x$-axis.

    ![This gives the function y equals the negative square root of x.](../../../assets/cemc/introduction-to-functions/18548736-Example5-2.svg)

    Next, apply the vertical stretch by a factor of $5$, moving all points so that they are $5$ times farther from the $x$-axis.

    ![This gives the function y equals negative 5 times the square root of x.](../../../assets/cemc/introduction-to-functions/250d3689-Example5-3.svg)

    Then apply a horizontal stretch by a factor of $3$, this time moving all the points so that they are $3$ times further from the $y$-axis.

    ![This gives the function y equals negative 5 times the square root of one third x.](../../../assets/cemc/introduction-to-functions/55617ff4-Example5-4.svg)

    Finally, apply the translations. Shift each point to the left $6$ units and down $4$ units.

    ![](../../../assets/cemc/introduction-to-functions/a0026468-Example5-5.svg)

    This last curve represents a graph of $g(x)=-5 \sqrt{\dfrac13(x+6)}-4$.

    ![](../../../assets/cemc/introduction-to-functions/a64ac400-Example5-6.svg)

#### Solution — Second Approach

Recall that we are asked to sketch the graph of the function $g(x)=-5 \sqrt{\dfrac13(x+6)}-4$ and state its domain and range.

Instead of drawing three intermediate sketches, you may prefer to transform points on the square root function directly to points that lie on $g(x)$.

We're going to discuss two ways of doing this now.

For both, we'll be using key points on the base function $f(x)=\sqrt x$. These are $(0, 0)$, $(1, 1)$, $(4, 2)$, and $(9, 3)$.

We'll take each of these key points and apply each of the transformations to them.

We'll start with the points on $f(x)$ and apply the following transformations.

<!-- -->

1.  Reflection in the $x$-axis.
2.  Vertical stretch by a factor of $5$.
3.  Horizontal stretch by a factor of $3$, and
4.  Translate $6$ units to the left and $4$ units down.

Let's start with the point $(0, 0)$.

<!-- -->

1.  This point is on the $x$-axis, so it doesn't change under a reflection in the $x$-axis.
2.  Similarly, it also doesn't change under a vertical stretch.
3.  This point is also on the $y$-axis, so it doesn't change under a horizontal stretch either.
4.  However, if we translate this point $6$ units to the left and $4$ units down then it ends up at $(-6, -4)$.

The point $(0, 0)$ is transformed into the point $(-6, -4)$.

Let's try something similar with $(1, 1)$.

<!-- -->

1.  Under a reflection in the $x$-axis, it moves from $1$ unit above the axis to $1$ unit below. So the point becomes $(1, -1)$. Notice that the sign of the $y$-coordinate changed.
2.  After a vertical stretch by a factor of $5$, the point should be $5$ times farther from the $x$-axis at $(1, -5)$. Here the $y$-coordinate was multiplied by $5$.
3.  If we apply a horizontal stretch by a factor of $3$, the point moves $3$ times farther from the $y$-axis to $(3, -5)$. This time the $x$-coordinate was multiplied by $3$.
4.  Then we translate this point $6$ units to the left to $(-3, -5)$ and then $4$ units down, ending up with $(-3, -9)$. To do this, we subtracted $6$ from the $x$-coordinate, and then $4$ from the $y$-coordinate.

The point $(1, 1)$ is transformed into the point $(-3, -9)$.

Take a moment to try applying the transformations to the remaining two points.

Once we've completed the process for each point, we end up with four points that lie on $g(x)$:

<!-- -->

-   $(-6, -4)$,
-   $(-3, -9)$,
-   $(6, -14)$, and
-   $(21, -19)$.

We can summarize these transformations in a table.

| **Original<br> Point** | **Reflect<br> in $x$-axis** | **Vertical<br> Stretch by $5$** | **Horizontal<br> Stretch by $3$** | **Translate<br> Left by $6$** | **Translate<br> Down by $4$** |
| --- | --- | --- | --- | --- | --- |
| $(0, 0)$ | $(0, 0)$ | $(0, 0)$ | $(0, 0)$ | $(-6, 0)$ | $(-6, -4)$ |
| $(1, 1)$ | $(1, -1)$ | $(1, -5)$ | $(3, -5)$ | $(-3, -5)$ | $(-3, -9)$ |
| $(4, 2)$ | $(4, -2)$ | $(4, -10)$ | $(12, -10)$ | $(6, -10)$ | $(6, -14)$ |
| $(9, 3)$ | $(9, -3)$ | $(9, -15)$ | $(27, -15)$ | $(21, -15)$ | $(21, -19)$ |

You may have noticed that we did the same thing for every point.

<!-- -->

-   Each time we multiplied the $x$-coordinate by $3$, and then subtracted it by $6$.
-   Each time we multiplied the $y$-coordinate by $-1$ and then $5$, or by $-5$, and then subtracted it by $4$.

Because of this we can write a rule that transforms any point on $f(x)$ to its corresponding point on $g(x)$.

If $(x, y)$ lies on $f(x)$, the point $(3x - 6, -5y - 4)$ lies on $g(x)$.

#### Solution — Third Approach

Recall that we are asked to sketch the graph of the function $g(x)=-5 \sqrt{\dfrac13(x+6)}-4$ and state its domain and range.

Here's one more approach to creating this graph.

You can also find points that lie on $g(x)$ with the help of a table.

The first thing to do when using a table for multiple transformations is to label the different columns of the table.

You may have noticed that, in other examples with tables, the leftmost column of the table represented $x$. This will always be the case. So let's start by labeling our leftmost column as $x$.

Then, imagine you are evaluating $g(x)$ one operation at a time, following correct order of operations.

For example, after choosing a particular value of $x$, the next step in evaluating the function would be to add $6$. So the next column in the table will be $x + 6$.

The next operation to complete is multiplication by $\dfrac{1}{3}$. So the third column has the heading $\dfrac{1}{3}(x + 6)$.

Next, we would take the square root. So the heading of this column is $\sqrt{\dfrac{1}{3}(x + 6)}$. We should note that this represents a square root function, $f(x)$, with an input of $\dfrac{1}{3}(x + 6)$.

After evaluating the square root, the next step is to multiply by $-5$. So the next column is labeled $-5\sqrt{\dfrac{1}{3}(x + 6)}$.

Finally, we would subtract the result by $4$, leaving us with $-5\sqrt{\dfrac{1}{3}(x + 6)} - 4$. This is the function $g(x)$.

Putting these steps in a table we have:

| $x$ | $x+6$ | $\dfrac13(x+6)$ | $f\left(\dfrac13(x+6) \right)= \sqrt{\dfrac13(x+6)}$ | $-5\sqrt{\dfrac13(x+6)}$ | $g(x)=-5\sqrt{\dfrac13(x+6)}-4$ |
| --- | --- | --- | --- | --- | --- |
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |
|   |   |   |   |   |   |

Next, we actually need to fill in the table.

We noted that the fourth column represented the outputs of the square root function, $f(x)$.

So let's fill in some of the values that we know are associated with this function.

We know that $f(0) = 0$, $f(1) = 1$, $f(4) = 2$, and $f(9) = 3$.

| $x$ | $x+6$ | $\dfrac13(x+6)$ | $f\left(\dfrac13(x+6) \right)= \sqrt{\dfrac13(x+6)}$ | $-5\sqrt{\dfrac13(x+6)}$ | $g(x)=-5\sqrt{\dfrac13(x+6)}-4$ |
| --- | --- | --- | --- | --- | --- |
|   |   |   | $f(0)=0$ |   |   |
|   |   |   | $f(1)=1$ |   |   |
|   |   |   | $f(4)=2$ |   |   |
|   |   |   | $f(9)=3$ |   |   |

Now, in order to produce these outputs, the inputs need to be $0$, $1$, $4$, and $9$. So these need to be the values of $\dfrac13(x+6)$.

| $x$ | $x+6$ | $\dfrac13(x+6)$ | $f\left(\dfrac13(x+6) \right)= \sqrt{\dfrac13(x+6)}$ | $-5\sqrt{\dfrac13(x+6)}$ | $g(x)=-5\sqrt{\dfrac13(x+6)}-4$ |
| --- | --- | --- | --- | --- | --- |
|   |   | $0$ | $f(0)=0$ |   |   |
|   |   | $1$ | $f(1)=1$ |   |   |
|   |   | $4$ | $f(4)=2$ |   |   |
|   |   | $9$ | $f(9)=3$ |   |   |

We can now fill in all the values to the left and right of these.

Let's start by moving to the left.

<!-- -->

-   Given the values of $\dfrac13(x+6)$, multiplying these numbers by $3$ will give us the values of $x + 6$.

    So $x + 6$ can be $0$, $3$, $12$, or $27$.

-   Subtracting $6$ off of each of these values gives us $x$.

    So $x$ can be $-6$, $-3$, $6$, or $21$.

| $x$ | $x+6$ | $\dfrac13(x+6)$ | $f\left(\dfrac13(x+6) \right)= \sqrt{\dfrac13(x+6)}$ | $-5\sqrt{\dfrac13(x+6)}$ | $g(x)=-5\sqrt{\dfrac13(x+6)}-4$ |
| --- | --- | --- | --- | --- | --- |
| $-6$ | $0$ | $0$ | $f(0)=0$ |   |   |
| $-3$ | $3$ | $1$ | $f(1)=1$ |   |   |
| $6$ | $12$ | $4$ | $f(4)=2$ |   |   |
| $21$ | $27$ | $9$ | $f(9)=3$ |   |   |

Now we will move to the right-hand side of the table.

<!-- -->

-   We can take the values of the square root of $\dfrac13(x+6)$ and multiply them by $-5$.

    So $-5\sqrt{\dfrac13(x+6)}$ has values $0$, $-5$, $-10$, and $-15$.

-   Then, we can subtract $4$ from each of these to fill in the last column.

    So $-5\sqrt{\dfrac13(x+6)}-4$ will have values $-4$, $-9$, $-14$, and $-19$.

Because the last column represents $g(x)$, these values represent $g(-6)$, $g(-3)$, $g(6)$, and $g(21)$.

| $x$ | $x+6$ | $\dfrac13(x+6)$ | $f\left(\dfrac13(x+6) \right)= \sqrt{\dfrac13(x+6)}$ | $-5\sqrt{\dfrac13(x+6)}$ | $g(x)=-5\sqrt{\dfrac13(x+6)}-4$ |
| --- | --- | --- | --- | --- | --- |
| $-6$ | $0$ | $0$ | $f(0)=0$ | $0$ | $g(-6)= -4$ |
| $-3$ | $3$ | $1$ | $f(1)=1$ | $-5$ | $g(-3)=-9$ |
| $6$ | $12$ | $4$ | $f(4)=2$ | $-10$ | $g(6)=-14$ |
| $21$ | $27$ | $9$ | $f(9)=3$ | $-15$ | $g(21)=-19$ |

So we know four points that lie on $g(x)$. They are

<!-- -->

-   $(-6, -4)$,
-   $(-3, -9)$,
-   $(6, -14)$, and
-   $(21, -19)$.

Depending on the requirements of our graph, we might not include that last point, since it may require a change of scale on the grid.

#### Solution — Domain and Range

To sketch the graph of $g(x)$ after using one of the last two approaches, plot the first three points on the list, $(-6, -4)$, $(-3, -9)$, and $(6, -14)$.

![](../../../assets/cemc/introduction-to-functions/8f6b1bfb-Example5-7.svg)

Before drawing a curve through these points, we need to consider that a square root function has an end point. So which of these three points should be the end point?

It's whichever of the points is the image of the end point of $f(x)$, or the image of the point $(0, 0)$. The point $(-6, -4)$ resulted from applying transformations to $(0, 0)$.

So $(-6, -4)$ should be the end point on our graph.

![](../../../assets/cemc/introduction-to-functions/9a612cab-Example5-8.svg)

With that information, we can draw an appropriate curve through the three points and complete the sketch.

![The curve starts at point (negative 6, negative 4) and passes through points (negtatiev 3, negative 9) and (6, negative 14).](../../../assets/cemc/introduction-to-functions/9eaec222-Example5-9.svg)

No matter how you choose to sketch, when the graph is completed, it can be used to identify the domain and range of the function.

<!-- -->

-   The domain is $\{x \in \mathbb{R} \mid x \geq -6\}$.
-   The range is $\{y \in \mathbb{R} \mid y \leq -4\}$.

### Example 6

!!! info ""

    The graph of $y=f(x)$ is provided.

    <!-- -->

    a.  State the domain and range of $f(x)$.
    b.  Sketch the graph of $g(x)=-\dfrac14f\left(-\dfrac12x+4 \right)-6$.
    c.  State the domain and range of $g(x)$.

    ![The function f of x connects the points (negative 6, negative 12) to (negative 2, 8) to (3, 4) to (6, negative 8) with straight line segments.](../../../assets/cemc/introduction-to-functions/04268892-Example6-5.svg)

#### Solution — Part A

These can be quickly identified from the graph.

There is a minimum $x$-value of $-6$ and a maximum $x$-value of $6$.

![](../../../assets/cemc/introduction-to-functions/de3a5b26-Example6-6.svg)

So the domain is $\{x \in \mathbb{R} \mid {-6} \leq x \leq 6\}$.

There is also a minimum $y$-value of $-12$ and a maximum $y$-value of $8$.

![](../../../assets/cemc/introduction-to-functions/0f8f6967-Example6-7.svg)

So the range is $\{y \in \mathbb{R} \mid {-12} \leq y \leq 8\}$.

#### Solution — Part B

Recall part b): Sketch the graph of $g(x)=-\dfrac14f\left(-\dfrac12x+4 \right)-6$.

One way to do this would be to identify the transformations and apply them to the function $f(x)$.

In order to do this, we first need to rewrite the equation of $g(x)$ in the form $g(x)=-\dfrac14f\left(-\dfrac12(x-8) \right)-6$.

This allows us to identify the correct horizontal translation.

From this notation, we can see that there's a long list of transformations.

<!-- -->

-   Reflections in both the $x$- and $y$-axis
-   Vertical Compression by a factor of $4$
-   Horizontal Stretch by a factor of $2$
-   Translations: right $8$ units, down $6$ units

So this method would likely require a lot of intermediate graphs.

Instead of transforming the whole graph, it may be better to determine how individual points on $f(x)$ are transformed.

To do this, we should start by identifying key points on the pre-image $f(x)$.

![Recall the function f of x connects the points (negative 6, negative 12) to (negative 2, 8) to (3, 4) to (6, negative 8) with straight line segments.](../../../assets/cemc/introduction-to-functions/04268892-Example6-5.svg)

These points are $(-6, -12)$, $(-2, 8)$, $(3, 4)$, and $(6, -8)$.

So in each of the key points we identified on $f(x)$, we're going to apply both reflections, the vertical compression by $4$, and the horizontal stretch by $2$, and then the translations $8$ units right, and $6$ down.

Let's start with $(-6, -12)$.

This point is to the left of the $y$-axis and below the $x$-axis.

Under the reflections, it moves to the right of the $y$-axis and above the $x$-axis to $(6, 12)$.

Applying a vertical compression by $4$ moves the $y$-coordinate from $12$ to $3$, a quarter of the distance the $x$-axis.

Applying a horizontal stretch by $2$ moves the $x$-coordinate from $6$ to $12$, twice as far from the $y$-axis.

Taking $(12, 3)$ and shifting it $8$ units to the right makes the $x$-coordinate $20$, and shifting it $6$ units down makes the $y$-coordinate $-3$.

So the point $(-6, -12)$ is transformed to the point $(20, -3)$.

These steps can be summarized in a table.

| **Original<br> Point** | **Reflect in $x$- and $y$-axes** | **Vertical Compression by $4$** | **Horizontal Stretch by $2$** | **Translate Right by $8$** | **Translate Down by $6$** |
| --- | --- | --- | --- | --- | --- |
| $(-6, -12)$ | $(6, 12)$ | $(6, 3)$ | $(12, 3)$ | $(20, 3)$ | $(20, -3)$ |

We're going to do the same thing for every point, so let's see if we can identify a pattern.

<!-- -->

-   We multiplied the $x$-coordinate by $-1$ and then by $2$, or by $-2$, and then added $8$.
-   We multiplied the $y$-coordinate by $-1$ and then by $\dfrac{1}{4}$, or by $-\dfrac{1}{4}$, and then subtracted it by $6$.

So here's a rule that transforms any point on $f(x)$ to its corresponding point on $g(x)$.

If $(x, y)$ lies on $f(x)$, $\left(-2x+8, -\dfrac 14y-6\right)$ lies on $g(x)$.

We can now apply this rule for the other three key points on $f(x)$: $(-2, 8)$, $(3, 4)$, and $(6, -8)$.

For $(-2, 8)$, substituting $x = -2$ and $y = 8$ into the rule we just identified gives the point $(12, -8)$.

Take a moment here to apply the transformations to the other two points yourself.

These calculations are summarized in the table below.

|   |   |
| --- | --- |
| **$(x, y)$ on $f(x)$** | $\left(-{2}x{+8}, -\dfrac {1}{4}y-6\right)$on $g(x)$ |
| $(-2, 8)$ | $\left({-}{2}(-2){+8}, {-}{\dfrac 14}(8){-6}\right)$ or $(12, -8)$ |
| $(3, 4)$ | $\left({-}{2}(3){+8}, {-}{\dfrac 14}(4){-6}\right)$ or $(2, -7)$ |
| $(6, -8)$ | $\left({-}{2}(6){+8}, {-}{\dfrac 14}(-8){-6}\right)$ or $(-4, -4)$ |

We now know four points that lie on $g(x)$: $(20, -3)$, $(12, -8)$, $(2, -7)$, and $(-4, -4)$.

Plot these four points and then join them to produce the graph of the function $g(x)$.

![The function g of x connects the points (20, negative 3), (12, negative 8), (2, negative 7), and (negative 4, negative 4) with straight line segments. The function, y equals f of x is also shown.](../../../assets/cemc/introduction-to-functions/0c9130ba-Example6-PartB-6.svg)

You can see how the graph of $g(x)$ compares to the graph of the original function, $f(x)$.

#### Solution — Part C

Recall part c): State the domain and range of $g(x)$.

![The function g of x connects the point (20, negative 3) to (12, negative 8) to (2, negative 7) to (negative 4, negative 4) with straight line segments.](../../../assets/cemc/introduction-to-functions/0c9130ba-Example6-PartB-6.svg)

We can identify the domain and range from the graph.

<!-- -->

-   The domain of $g(x)$ is $\{x \in \mathbb{R} \mid {-4} \leq x \leq 20 \}$.
-   The range of $g(x)$ is $\{y \in \mathbb{R} \mid {-8} \leq y \leq -3 \}$.

### Check Your Understanding 4

#### Question

The point $(-60, -90)$ lies on the function $f(x)$. What are the coordinates of the corresponding point on $g(x)=2f(-3(x+1))+4$?

That is, what is the image of this point on $g(x)$?

??? success "Answer"

    The image of point $(-60, -90)$ on $g(x)$ is $(19, -176)$.

    **Feedback**

    For $g(x)=2f(-3(x+1))+4$, here is a list of transformations to apply to $f(x)$:

    <!-- -->

    -   A reflection in the $y$-axis.
    -   A horizontal compression by a factor of $3$.
    -   A vertical stretch by a factor of $2$.
    -   A translation left $1$ unit.
    -   A translation up $4$ unit.

    Apply the transformations to the point $(-60, -90)$ as follows:

    starting point $\rightarrow$ reflections $\rightarrow$ stretches and/or compressions $\rightarrow$ translations

    $(-60, -90) \rightarrow (60, -90) \rightarrow (20, -180) \rightarrow (19, -176)$

    The image point associated with $(-60, -90)$ is $(19, -176)$.

    We do not often use transformations to sketch the graphs of linear and quadratic functions (especially linear functions). The next examples will illustrate why this is the case.

### Example 7

!!! info ""

    Sketch the graph of $f(x)=x$ after applying the following transformations:

    <!-- -->

    -   A vertical stretch by a factor of $3$
    -   A horizontal compression by a factor of $2$
    -   Translations $1$ unit left and $4$ units down

??? success "Solution"

    The graph of $f(x)=x$ is a line with slope $1$ and $y$-intercept $0$.

    ![The points (negative 4, negative 4), (negative 2, negative 2), (0, 0), (2, 2), and (4, 4) are highlighted on the function.](../../../assets/cemc/introduction-to-functions/3b5f020e-Example7-Attempt2-1.svg)

    Notice that some points on this line have been marked. Observe how the transformations affect these points in particular.

    To apply the vertical stretch, the $y$-coordinates of the key points need to be changed so that the points are $3$ times farther from the $x$-axis.

    ![The points (negative 4, negative 12), (negative 2, negative 6), (0, 0), (2, 6), and (4, 12) are highlighted on the transformed function.](../../../assets/cemc/introduction-to-functions/877e61b1-Example7-Attempt2-2.svg)

    Then, to apply the horizontal compression by a factor of $2$, the $x$-coordinates need to be changed so that the points are half the distance from the $y$-axis.

    ![The points (negative 2, negative 12), (negative 1, negative 6), (0, 0), (1, 6), and (2, 12) are highlighted on the transformed function.](../../../assets/cemc/introduction-to-functions/be879d6d-Example7-Attempt2-3.svg)

    Here is the graph after these two transformations have been applied to $f(x)=x$:

    ![The points (negative 2, negative 12), (negative 1, negative 6), (0, 0), (1, 6), and (2, 12) are highlighted on the new function.](../../../assets/cemc/introduction-to-functions/a3da573c-Example7-Attempt2-4.svg)

    Finally, apply the transformation $1$ unit left and $4$ units down to each of the points.

    ![The points (negative 3, negative 16), (negative 2, negative 10), (negative 1, negative 4), (0, 2), and (1, 8) are highlighted on the transformed function.](../../../assets/cemc/introduction-to-functions/36ae4390-Example7-Attempt2-5.svg)

    This is the function that we were asked to sketch in the example.

    ![The points (negative 3, negative 16), (negative 2, negative 10), (negative 1, negative 4), (0, 2), and (1, 8) are highlighted on the final function.](../../../assets/cemc/introduction-to-functions/822f0e0f-Example7-Attempt2-6.svg)

    Note that this graph represents a linear function with a slope of $6$ and a $y$-intercept of $2$.

    Alternate Solution

    The transformations can be represented by a function of the form $y=af(b(x-h))+k$.

    Since $f(x)=x$, we have that $f(b(x-h))=b(x-h)$.

    Then, the equation of the function we are trying to graph can be written as $y=a(b(x-h))+k$, or $y=ab(x-h)+k$.

    For a vertical stretch by a factor of $3$, $a=3$.

    For a horizontal compression by a factor of $2$, $b=2$.

    For translations $1$ unit to the left and $4$ units down, $h=-1$ and $k=-4$.

    So the equation associated with the function we are trying to sketch is $y=3(2)(x+1)-4$.

    Expand and simplify this equation:

    $\begin{aligned} y&= 3(2)(x+1)-4 \\ y &= 6(x+1)-4 \\ y &= 6x+6-4 \\ y &= 6x + 2 \end{aligned}$

    This equation represents a line with a slope of $6$ and a $y$-intercept of $2$, which is the same line that resulted from applying the transformations individually.

    This line could now be sketched directly, using its slope and $y$-intercept.

    After working through this example, you may see why we don't normally describe linear functions in terms of transformations on $f(x)=x$. It is much more efficient to find a simplified algebraic representation and graph the function directly from its slope and $y$-intercept.

    !!! info ""

        Did You Know?

        The equation $y=ab(x-h)+k$ represents the linear function $f(x)=x$ after applying multiple transformations.

        This equation can be written as $y=abx-abh+k$, so the slope of the resulting function is $ab$ and the $y$-intercept is $-abh+k$.

### Example 8

!!! info ""

    Sketch the graph of $g(x)=\dfrac14f(2x-12)+2$, if $f(x)=x^2$.

??? success "Solution"

    Instead of identifying the transformations and applying them individually to the graph of $f(x)=x^2$, let's consider the algebraic representation.

    For $f(x)=x^2$, $f(2x-12)=(2x-12)^2$.

    So we can write $g(x) = \dfrac14(2x-12)^2+2$.

    It is possible to re-write this equation:

    $\begin{aligned} g(x) &= \dfrac14(2x-12)^2+2 \\ g(x) &= \dfrac14(2(x-6))^2+2 \\ g(x) &= \dfrac14(2)^2(x-6)^2+2 \\ g(x) &= \dfrac14(4)(x-6)^2+2 \\ g(x) &= (x-6)^2+2 \end{aligned}$

    This represents a parabola with a vertex at $(6, 2)$ and $a=1$.

    To graph, begin at the vertex.

    Points that are one unit to the left or right of the vertex are one unit above the vertex.

    Points that are two units to the left or right of the vertex are four units above the vertex.

    Here is the graph of $g(x)$:

    ![The function y equals open brackets x minus 6 close brackets squared plus 2 in an upward facing parabola that passes through points (4, 6), (5, 3), (7, 3), (8, 6), and has vertex (6, 2).](../../../assets/cemc/introduction-to-functions/1ab68ae7-Example8.svg)

    Note that our algebraic simplification allowed us to sketch the function directly, without applying the transformations individually and drawing intermediate graphs.

## More Applications of Transformations

In the next examples, we will see how transformations can affect the domain and range of a function, and how to use transformations to define the image function in terms of the pre-image function, if we are given both graphs.

### Example 9

!!! info ""

    The domain of the function $f(x)$ is $\{x \in \mathbb{R} \mid -50 \leq x \leq 25\}$.

    The range of $f(x)$ is $\{y \in \mathbb{R} \mid -2 \leq y \leq 5\}$.

    Identify the domain and range of $g(x)$, if $g(x)=7f(-5(x+11))+8$.

??? success "Solution"

    **Part 1 — Identify Transformations**

    From $g(x)=7f(-5(x+11))+8$, we can identify $a=7$, $b=-5$, $h=-11$ and $k=8$.

    So the list of transformations to apply to $f(x)$ to obtain $g(x)$ is

    <!-- -->

    -   a vertical stretch by a factor of $7$,
    -   a reflection in the $y$-axis,
    -   a horizontal compression by a factor of $5$,
    -   a translation $11$ units to the left, and
    -   a translation $8$ units up.

    Each of these transformations affects the domain or the range, not both.

    !!! info ""

        Recall

        **Transformations that Affect the Domain**

        <!-- -->

        -   Reflection in the $y$-axis
        -   Horizontal Stretch or Compression
        -   Horizontal Translation

        **Transformations that Affect the Range**

        <!-- -->

        -   Reflection in the $x$-axis
        -   Vertical Stretch or Compression
        -   Vertical Translation

    **Part 2 — The Domain**

    The domain of the pre-image function $f(x)$ is $\{x \in \mathbb{R} \mid -50 \leq x \leq 25\}$.

    <!-- -->

    -   After a reflection in the $y$-axis, the domain becomes $\{x \in \mathbb{R} \mid -25 \leq x \leq 50\}$.

        <!-- -->

        -   Each of the endpoints of the domain is reflected to the opposite side of the $y$-axis.

    -   After the horizontal compression by a factor of $5$, the domain becomes $\{x \in \mathbb{R} \mid -5 \leq x \leq 10\}$.

        <!-- -->

        -   The endpoints of the domain are moved so that they are one-fifth of the distance to the $y$-axis.

    -   After a translation left $11$ units, the domain becomes $\{x \in \mathbb{R} \mid -16 \leq x \leq -1\}$.

        <!-- -->

        -   Each of the endpoints of the domain is shifted to the left by $11$ units.

    Therefore, the domain of the image function $g(x)$ is $\{x \in \mathbb{R} \mid -16 \leq x \leq -1\}$.

    **Part 3 — The Range**

    The range of the pre-image function $f(x)$ is $\{y \in \mathbb{R} \mid -2 \leq y \leq 5\}$.

    <!-- -->

    -   After a vertical stretch by a factor of $7$, the range becomes $\{y \in \mathbb{R} \mid -14 \leq y \leq 35\}$.

        <!-- -->

        -   The endpoints of the range are moved so that they are seven times farther from the $x$-axis.

    -   After a translation $8$ units up, the range becomes $\{y \in \mathbb{R} \mid -6 \leq y \leq 43\}$.

        <!-- -->

        -   Each of the endpoints of the range is shifted up $8$ units.

    Therefore, the range of the image function $g(x)$ is $\{y \in \mathbb{R} \mid -6 \leq y \leq 43\}$.

### Try This Revisited

!!! info ""

    The function $g(x)$ is the result of applying transformations to the function $f(x)$.

    The graph of $y=f(x)$ is shown here:

    ![The function f of x connects the point (negative 2, 7) to (1, negative 2) to (4, negative 2) to (8, negative 6).](../../../assets/cemc/introduction-to-functions/62bfce21-try-this-1.svg)

    Here is the graph of $y=g(x)$:

    ![The function g of x connects the point (negative 7, negative 2) to (negative 1, 7) to (5, 7) to (13, 11).](../../../assets/cemc/introduction-to-functions/5870b6f6-try-this-5.svg)

    Define the function $g(x)$ in terms of $f(x)$. That is, write the function in the form $g(x)=af(b(x-h))+k$.

??? success "Solution"

    Just as we do when sketching graphs, it will likely be easiest to save any translations until the end, and identify all of the other transformations first.

    The orientation of the image function $g(x)$ suggests that there has been a reflection in the $x$-axis. (The graph of $g(x)$ appears "upside-down" compared to the pre-image $f(x)$.)

    Let's apply this reflection to $f(x)$, and see what graph we end up with.

    ![The function f of x is reflected in the x-axis to create a function that connects the points (negative 2, negative 7) to (1, 2) to (4, 2) to (8, 6).](../../../assets/cemc/introduction-to-functions/fb2dfa1d-try-this-2.svg)

    ![The function g of x connects the point (negative 7, negative 2) to (negative 1, 7) to (5, 7) to (13, 11).](../../../assets/cemc/introduction-to-functions/5870b6f6-try-this-5.svg)

    The reflection of $f(x)$ looks closer to the graph of $g(x)$. Let's try to identify some more transformations.

    If we look at the parts of both $f(x)$ and $g(x)$ that consist of a horizontal line, we can see a difference in lengths.

    On $f(x)$ (and the reflected function we just drew), this part of the function is $3$ units long.

    On $g(x)$, this part is $6$ units long.

    This suggests a horizontal stretch by a factor of $2$.

    Another reason to believe there is a horizontal stretch by a factor of $2$ is that the domain of $f(x)$ is $\{x \in \mathbb{R} \mid {-2} \leq x \leq 8\}$, which is a span of $10$ units.

    The domain of $g(x)$ is $\{x \in \mathbb{R} \mid {-7} \leq x \leq 13\}$, which is a span of $20$ units (twice as large as the domain of $f(x)$).

    Let's apply the horizontal stretch and examine how the result compares to the graph of the image.

    ![The transformed function stretched by a factor of 2 in the x-axis to create a function that connects the points (negative 4, negative 7) to (2, 2) to (8, 2) to (16, 6).](../../../assets/cemc/introduction-to-functions/d43bd1fd-try-this-3.svg)

    ![The function g of x connects the point (negative 7, negative 2) to (negative 1, 7) to (5, 7) to (13, 11).](../../../assets/cemc/introduction-to-functions/5870b6f6-try-this-5.svg)

    This graph now appears to be the right shape, but it is not quite in the right location. We should now consider applying translations.

    The point $(-4, -7)$ on our most recent graph corresponds with the point $(-7, -2)$ on the graph of the image, which is $3$ units to the left and $5$ units above it.

    Similarly, the point $(16, 6)$ on the most recent graph corresponds with the point $(13, 11)$ on the image (also $3$ units to the left and $5$ units above).

    This suggests that the required translations are $3$ units to the left and $5$ units up.

    Apply these final transformations, hopefully this will give us the graph of $g(x)$!

    ![Translating the transformed function 3 units left and 5 units up creates the function of g of x which connects the point (negative 7, negative 2) to (negative 1, 7) to (5, 7) to (13, 11).](../../../assets/cemc/introduction-to-functions/659ca7dd-try-this-4.svg)

    ![The function g of x connects the point (negative 7, negative 2) to (negative 1, 7) to (5, 7) to (13, 11).](../../../assets/cemc/introduction-to-functions/5870b6f6-try-this-5.svg)

    We have in fact found the matching graph!

    Let's recall the transformations we applied to $f(x)$:

    <!-- -->

    -   A reflection in the $x$-axis
    -   A horizontal stretch by a factor of $2$
    -   Translations to the left $3$ units and up $5$ units

    These transformations are associated with the parameters $a=-1$, $b= \dfrac12$, $h=-3$, and $k=5$.

    Therefore, $g(x)=-f\left(\dfrac12(x+3) \right)+5$.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   The general equation of a function containing multiple transformations on $y=f(x)$ is $y=af(b(x-h))+k$. The parameters $a$, $b$, $h$, and $k$ indicate the following transformations:

    <table> <thead> <tr> <th>&#92;(a&#92;)</th> <th>&#92;(b&#92;)</th> <th>&#92;(h&#92;)</th> <th>&#92;(k&#92;)</th> </tr> </thead> <tbody> <tr> <td>Reflection in &#92;(x&#92;)-axis and/or Vertical Stretch or Compression</td> <td>Reflection in &#92;(y&#92;)-axis and/or Horizontal Stretch or Compression</td> <td>Horizontal Translation</td> <td>Vertical Translation</td> </tr> <tr> <td> <ul> <li>Reflection in &#92;(x&#92;)-axis if &#92;(a &#92;lt 0&#92;)</li> <li>Vertical stretch if &#92;(a &#92;gt 1&#92;) or &#92;(a &#92;lt -1&#92;)</li> <li>Vertical compression if &#92;(-1 &#92;lt a &#92;lt 1&#92;), &#92;(a &#92;ne 0&#92;)</li> </ul> </td> <td> <ul> <li>Reflection in &#92;(y&#92;)-axis if &#92;(b &#92;lt 0&#92;)</li> <li>Horizontal stretch if &#92;(-1 &#92;lt b &#92;lt 1&#92;), &#92;(b &#92;ne 0&#92;)</li> <li>Horizontal compression if &#92;(b &#92;gt 1&#92;) or &#92;(b &#92;lt -1&#92;)</li> </ul> </td> <td> <ul> <li>Translation right if &#92;(h &#92;gt 0&#92;)</li> <li>Translation left if &#92;(h &#92;lt 0&#92;)</li> </ul> </td> <td> <ul> <li>Translation up if &#92;(k &#92;gt 0&#92;)</li> <li>Translation down if &#92;(k &#92;lt 0&#92;)</li> </ul> </td> </tr> </tbody> </table>

    <!-- -->

    -   Notation for common base functions:

    | Base Function | $y=af(b(x-h))+k$ looks like... |
    | --- | --- |
    | $f(x)=x^2$ | $y=a(b(x-h))^2+k$, or $y=ab^2(x-h)^2+k$ |
    | $f(x)=\sqrt x$ | $y=a\sqrt{b(x-h)}+k$ |
    | $f(x)=\dfrac1x$ | $y=a\left(\dfrac1{b(x-h)}\right)+k$ or $y=\dfrac a{b(x-h)}+k$ |

    <!-- -->

    -   To sketch the function $y=af(b(x-h))+k$, start with the graph of $y=f(x)$ and apply the transformations to key points on that function.

    -   To obtain an accurate graph, a reflection in the $y$-axis and a horizontal stretch or compression must be completed before a horizontal translation. A reflection in the $x$-axis and a vertical stretch or compression must be completed before a vertical translation.

    -   Transformations affect the domain and range of a function:

        <!-- -->

        -   Horizontal transformations affect the domain.
        -   Vertical transformations affect the range.

### Take It With You

The domain of $f(x)$ is $\{x \in \mathbb{R} \mid {-4} \leq x \leq 12 \}$ and the range of $f(x)$ is $\{y \in \mathbb{R} \mid {-3} \leq y \leq 2 \}$.

$g(x)$ is obtained by transforming $f(x)$.

The domain of $g(x)$ is $\{x \in \mathbb{R} \mid {-5} \leq x \leq -1 \}$ and the range of $g(x)$ is $\{y \in \mathbb{R} \mid {-6} \leq y \leq 9 \}$.

What are two possible sequences of transformations that could have been applied to $f(x)$ to obtain $g(x)$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Combining Transformations in Function Notation.

<div class="applet" style="aspect-ratio: 850 / 610"><iframe src="https://www.geogebra.org/material/iframe/id/fuvqmvj5/width/850/height/610/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/fuvqmvj5)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/fuvqmvj5](https://ggbm.at/fuvqmvj5)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Combining Transformations in Function Notation.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Combining Transformations in Function Notation.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Sketching Graphs With Multiple Transformations.

## Exercises

1.  Describe the transformations (in an appropriate order) that need to be applied to $f(x)$ to obtain $g(x)$ if:

    <!-- -->

    a.  $g(x)=-\dfrac13f\left(\dfrac12x\right)+1$
    b.  $g(x)=f(-4x+8)-3$

2.  Write the equation of each function:

    <!-- -->

    a.  $g(x)$, which is obtained by applying the following transformations to $f(x)=\dfrac1x$:

        <!-- -->

        -   A reflection in the $x$-axis
        -   A vertical compression by a factor of $5$
        -   A horizontal stretch by a factor of $3$
        -   A translation $4$ units down

    b.  $h(x)$, which is obtained by applying the following transformations to $f(x)=\sqrt x$:

        <!-- -->

        -   A reflection in the $y$-axis
        -   A horizontal compression by a factor of $4$
        -   Translations $3$ units to the left and $7$ units up

3.  $g(x)$ is obtained by applying the following transformations to $f(x)=x^2$:

    Write the equation of $g(x)$ in **standard form**.

    <!-- -->

    -   A reflection in the $y$-axis
    -   A horizontal compression by a factor of $4$
    -   Translations $2$ units to the right and $7$ units down

4.  The graph of $y=f(x)$ is sketched below.

    ![y = f of x is made of line segments connecting (negative 4, 0), (negative 2, 2), (1, 2), and (2, 0).](../../../assets/cemc/introduction-to-functions/6cd70b6b-Q4-1.svg)

    Sketch the graph of the following functions and state the domain and range of each.

    <!-- -->

    a.  $y=f(2(x-5))$
    b.  $y=\dfrac12f(x)-4$
    c.  $y=-3f(x+2)+6$
    d.  $y=2f\left(-\dfrac23x+2\right)-1$

5.  <!-- -->

    a.  List the transformations (in an appropriate order) that need to be applied to $f(x)=\sqrt x$ to obtain $g(x)=2\sqrt{-x+1}-4$. State the domain and range of $g(x)$.
    b.  List the transformations (in an appropriate order) that need to applied to $f(x)=\dfrac1x$ to obtain $g(x)=\dfrac1{-\frac12x-1}+2$. State the domain and range of $g(x)$.

6.  Sketch the following functions. Include key points and asymptotes (where needed).

    <!-- -->

    a.  $f(x)=\dfrac4{-x}+3$
    b.  $g(x)=-\sqrt{2(x+3)}-5$
    c.  $h(x)= \dfrac{-2}{0.2(x+1)}+6$
    d.  $f(x)=\dfrac12 \sqrt{-4x+20}-1$

7.  The domain of a function $f(x)$ is $\{x \in \mathbb{R} \mid -12 \lt x \le 15 \}$.

    The range of $f(x)$ is $\{ y \in \mathbb{R} \mid -24 \le y \lt 20 \}$.

    State the domain and range of the following functions:

    <!-- -->

    a.  $y=f(3(x+1))-4$
    b.  $y=-6f(x-12)+2$
    c.  $y=\dfrac34f(-x+6)+1$

8.  <!-- -->

    a.  $y=f(x)$ has $x$-intercepts of $-12$ and $3$. Determine the $x$-intercepts $y=2f\left(\dfrac13(x+2)\right)$.

    b.  $y=f(x)$ has a $y$-intercept of $-14$. Determine the $y$-intercept of $y=-5f(4x)-10$.

    c.  The function $h(x)$ is obtained by transforming the function $f(x)$. That is, it can be written as $h(x)=af(b(x-h))+k$, for some values of $a$, $b$, $h$, and $k$.

        <!-- -->

        i.  When is it possible to use the $x$-intercepts of $f(x)$ to determine the $x$-intercepts of $h(x)$?
        ii. When is it possible to use the $y$-intercept of $f(x)$ to determine the $y$-intercept of $h(x)$?

9.  <!-- -->

    a.  If the point $(10, -10)$ lies on the function $f(x)$, identify the coordinates of the image of this point on $g(x)=3f(2(x+1))-4$.
    b.  If the point $(-15, 5)$ lies on $g(x)$, where $g(x)= -\dfrac12f\left(-\dfrac45x+8\right)-20$, identify the coordinates of the pre-image (on $f(x)$) of this point.

10. To obtain the function $g(x)$, the following transformations are applied to $f(x)=-3\sqrt{2x-4}+1$:

    <!-- -->

    -   A vertical stretch by a factor of $2$
    -   A horizontal compression by a factor of $4$
    -   Translations $3$ units to the right and $3$ units up

    Determine the equation of $g(x)$.

11. Applying a vertical compression by a factor of $2$ and a translation $3$ units up to a pre-image function produces the same image function as applying a vertical stretch by a factor of $5$ and a translation $6$ units down to the same pre-image function. Draw the graph of the pre-image function, if it is known to have a domain of $\mathbb{R}$.

12. The function $f(x)$ has domain $\{ x \in \mathbb{R} \mid -4 \le x \le -1 \}$ and range $\{y \in \mathbb{R} \mid -4 \le y \le 2 \}$.

    $g(x)$ is obtained by transforming $f(x)$.

    The domain of $g(x)$ is $\{x \in \mathbb{R} \mid -7 \le x \le 2 \}$.

    The range of $g(x)$ is $\{ y \in \mathbb{R} \mid -3 \le y \le 0 \}$.

    <!-- -->

    a.  Identify two possible series of transformations that would lead to this change **in the domain**.

    b.  Identify two possible series of transformations that would lead to this change **in the range**.

    c.  The graph of $y=f(x)$ is given here:

        ![y = f of x is made of line segments connecting points (negative 4, negative 1), (negative 2, 2), and (negative 1, negative 4).](../../../assets/cemc/introduction-to-functions/1c5cd8ed-Q12-0.svg)

        Based on your answers for part a) and b), there are four different possible graphs of $g(x)$.

        Sketch all four possible graphs of $y=g(x)$.

??? success "Answers"

    1.  Note that for this question, multiple correct orderings are possible.

        <!-- -->

        a.  <!-- -->

            -   Reflection in the $x$-axis
            -   Vertical compression by a factor of $3$
            -   Horizontal stretch by a factor of $2$
            -   Translation $1$ unit up

        b.  <!-- -->

            -   Reflection in the $y$-axis
            -   Horizontal compression by a factor of $4$
            -   Translation $2$ units right
            -   Translation $3$ units down

    2.  <!-- -->

        a.  $g(x)=\dfrac{-\frac15}{\frac13x}-4$, which can be simplified to $g(x)=-\dfrac3{5x}-4$.
        b.  $h(x)=\sqrt{-4(x+3)}+7$

    3.  $g(x)=16x^2-64x+57$

    4.  <!-- -->

        a.  ![y = f of quantity 2 times quantity x minus 5 is composed of a line through (3, 0) ending at (4,2). Then at (4, 2) the function is composed of line segments connecting points (4, 2), (5.5, 2), and (6, 0)](../../../assets/cemc/introduction-to-functions/940523a4-Q4-2.svg)

            The domain is $\{x \in \mathbb{R} \mid x \le 6 \}$. The range is $\{y \in \mathbb{R} \mid y \le 2 \}$.

        b.  ![y = one-half f of x minus 4 is composed of a line through (negative 4, negative 4) ending at (negative 2, negative 3). Then at (negative 2, negative 3) the function is composed line segments connecting points (negative 2, negative 3), (1, negative 3), and (2, negative 4).](../../../assets/cemc/introduction-to-functions/3f4c3004-Q4-3.svg)

            The domain is $\{x \in \mathbb{R} \mid x \le 2 \}$. The range is $\{y \in \mathbb{R} \mid y \le -3 \}$.

        c.  ![y = negative 3 times f of open brackets x + 2 close brackets plus 6 is composed of a line through (negative 6, 6) ending at (negative 4, 0). Then at (negative 4, 0) the function is composed of line segments connecting points (negative 4, 0), (negative 1, 0), and (0, 6).](../../../assets/cemc/introduction-to-functions/5a3eb8ab-Q4-4.svg)

            The domain is $\{x \in \mathbb{R} \mid x \le 0 \}$. The range is $\{y \in \mathbb{R} \mid y \ge 0 \}$.

        d.  ![y = 2 times f of quantity negative two-thirds x plus 2 all subtract 1 is composed of line segments connecting points (0, negative 1), (1.5, 3), and (6, 3). At (6, 3), a line is drawn through point (9, negative 1).](../../../assets/cemc/introduction-to-functions/1fbf8f46-Q4-5.svg)

            The domain is $\{x \in \mathbb{R} \mid x \ge 0 \}$. The range is $\{y \in \mathbb{R} \mid y \le 3 \}$.

    5.  Note that for this question, multiple correct orderings are possible.

        <!-- -->

        a.  Transformations:

            <!-- -->

            -   Vertical stretch by a factor of $2$
            -   Reflection in the $y$-axis
            -   Translation $1$ unit right
            -   Translation $4$ units down

            Domain: $\{x \in \mathbb{R} \mid x \le 1\}$. Range: $\{y \in \mathbb{R} \mid y \ge -4\}$

        b.  Transformations:

            <!-- -->

            -   Reflection in $y$-axis (or a reflection in the $x$-axis)
            -   Horizontal stretch by a factor of $2$ (or a vertical stretch by a factor of $2$)
            -   Translation $2$ units left
            -   Translation $2$ units up

            Domain: $\{x \in \mathbb{R} \mid x \ne -2\}$. Range $\{y \in \mathbb{R} \mid y \ne 2\}$

    6.  <!-- -->

        a.  ![f of x = 4 over negative x all plus 3 has points plotted at x = negative 2, negative 1, negative 0.5, 0.5, 1, and 2.](../../../assets/cemc/introduction-to-functions/167d9718-Q6a-1.svg)
        b.  ![g of x = negative square root quantity 2 times bracket x plus 3 end bracket all subtract 5 has points plotted at x= negative 3, negative 2.5, negative 1, and 1.5.](../../../assets/cemc/introduction-to-functions/1cefbdf6-Q6b-1.svg)
        c.  ![h of x = negative 2 over quantity 0.2 bracket x plus 1 end bracket all plus 6 has points marked at x = negative 11, negative 6, negative 3.5, 1.5, 4, and 9.](../../../assets/cemc/introduction-to-functions/e2802fa1-Q6c-1.svg)
        d.  ![f of x = one-half times the square root of quantity negative 4x plus 20 all subtract 1 has points marked at x = negative 4, 1, 4, and 5.](../../../assets/cemc/introduction-to-functions/9c06b47d-Q6d-1.svg)

    7.  <!-- -->

        a.  Domain: $\{x \in \mathbb{R} \mid -5 \lt x \le 4 \}$; Range: $\{ y \in \mathbb{R} \mid -28 \le y \lt 16 \}$
        b.  Domain: $\{x \in \mathbb{R} \mid 0 \lt x \le 27 \}$; Range: $\{ y \in \mathbb{R} \mid -118 \lt y \le 146 \}$
        c.  Domain: $\{x \in \mathbb{R} \mid -9 \le x \lt 18 \}$; Range: $\{ y \in \mathbb{R} \mid -17 \le y \lt 16 \}$

    8.  <!-- -->

        a.  $-38$ and $7$

        b.  $60$

        c.  <!-- -->

            i.  When $k=0$
            ii. When $h=0$

    9.  <!-- -->

        a.  $(4, -34)$
        b.  $(20, -50)$

    10. $g(x)=-6\sqrt{8x-28}+5$

    11. The pre-image function is $f(x)=2$ for all $x \in \mathbb{R}$.

        ![](../../../assets/cemc/introduction-to-functions/8378a467-Q11.svg)

    12. <!-- -->

        a.  &nbsp;

            <table> <thead> <tr> <th>Option</th> <th>Transformations Affecting Domain</th> </tr> </thead> <tbody> <tr> <td>Option 1</td> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A translation &#92;(5&#92;) units right</li> </ul> </td> </tr> <tr> <td>Option 2</td> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A reflection in the &#92;(y&#92;)-axis</li> <li>A translation &#92;(10&#92;) units left</li> </ul> </td> </tr> </tbody> </table>

        b.  &nbsp;

            <table> <thead> <tr> <th>Option</th> <th>Transformations Affecting Range</th> </tr> </thead> <tbody> <tr> <td>Option 1</td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A translation &#92;(1&#92;) unit down</li> </ul> </td> </tr> <tr> <td>Option 2</td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A reflection in the &#92;(x&#92;)-axis</li> <li>A translation &#92;(2&#92;) units down</li> </ul> </td> </tr> </tbody> </table>

        c.  **Graph 1**

            ![y = g of x is composed of line segments connecting (negative 7, negative 1.5), (negative 1, 0), and (2, negative 3).](../../../assets/cemc/introduction-to-functions/b8579810-Q12-1.svg)

            **Graph 2**

            ![y = g of x is composed of line segments connecting (negative 7, negative 1.5), (negative 1, negative 3), and (2, 0).](../../../assets/cemc/introduction-to-functions/d08c2ab2-Q12-2.svg)

            **Graph 3**

            ![y = g of x is composed of line segments connecting (negative 7, negative 3), (negative 4, 0), and (2, negative 1.5).](../../../assets/cemc/introduction-to-functions/f8e482e4-Q12-3.svg)

            **Graph 4**

            ![y = g of x is composed of line segments connecting (negative 7, 0), (negative 4, negative 3), and (2, negative 1.5).](../../../assets/cemc/introduction-to-functions/a9f8d7b6-Q12-4.svg)

            Although all four options for $g(x)$ are different functions, they all have the same domain and range (as required).

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  We can write $g(x)=\dfrac{a}{b(x-h)}+k$, where

            <!-- -->

            -   $a=-\dfrac15$ since there is a reflection in the $x$-axis and a vertical compression by a factor of $5$
            -   $b=\dfrac13$ since there is a horizontal stretch by a factor of $3$
            -   $h=0$, since there is no horizontal translation
            -   $k=-4$, since there is a translation $4$ units down

            Thus, $g(x)=\dfrac{-\frac15}{\frac13x}-4$, which can be simplified to $g(x)=-\dfrac3{5x}-4$.

        b.  We can write $h(x)=a\sqrt{b(x-h)}+k$, where

            <!-- -->

            -   $a=1$, since there is no vertical stretch or compression, nor a reflection in the $x$-axis
            -   $b=-4$, since there is a reflection in the $y$-axis and a horizontal compression by a factor of $4$
            -   $h=-3$, since there is a translation $3$ units to the left
            -   $k=7$, since there is a translation $7$ units up

            Thus, $h(x)=\sqrt{-4(x+3)}+7$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The graph of $y=f(2(x-5))$ can be produced by applying a horizontal compression by a factor of $2$ and a translation right $5$ units to each point on $y=f(x)$.

            We can map some of the key points as follows:

            | Original Point on $y=f(x)$ | Horizontal Compression by a Factor of $2$ | Translation Right $5$ Units |
            | --- | --- | --- |
            | $(-4, 0)$ | $(-2, 0)$ | $(3, 0)$ |
            | $(-2, 2)$ | $(-1, 2)$ | $(4, 2)$ |
            | $(1, 2)$ | $(0.5, 2)$ | $(5.5, 2)$ |
            | $(2, 0)$ | $(1, 0)$ | $(6, 0)$ |

            (The points in the last column of this table can also be computed using the fact that, if $(x, y)$ lies on $f(x)$, $\left(\dfrac12x+5, y\right)$ lies on $y=f(2(x-5))$.

            To graph $y=f(2(x-5))$, plot the points in the last column of the table and join them:

            ![The original function y = f of x is plotted. y = f of quantity 2 times quantity x minus 5 is composed of a line through (3, 0) ending at (4,2). Then at (4, 2) the function is composed of line segments connecting points (4, 2), (5.5, 2), and (6, 0)](../../../assets/cemc/introduction-to-functions/cd8040bd-Q4-2a.svg)

            The domain is $\{x \in \mathbb{R} \mid x \le 6 \}$. The range is $\{y \in \mathbb{R} \mid y \le 2 \}$.

        b.  The graph of $y=\dfrac12f(x)-4$ can be produced by applying a vertical compression by a factor of $2$ and a vertical translation down $4$ units.

            This means that if $(x, y)$ lies on $f(x)$, $\left(x, \dfrac12y-4 \right)$ lies on $y=\dfrac12f(x)-4$.

            | Original Point on $y=f(x)$ | Image Point |
            | --- | --- |
            | $(-4, 0)$ | $(-4, -4)$ |
            | $(-2, 2)$ | $(-2, -3)$ |
            | $(1, 2)$ | $(1, -3)$ |
            | $(2, 0)$ | $(2, -4)$ |

            To graph $y=\dfrac12f(x)-4$, plot the image points and join them.

            ![The original function y = f of x is plotted. y = one-half f of x minus 4 is composed of a line through (negative 4, negative 4) ending at (negative 2, negative 3). Then at (negative 2, negative 3) the function is composed line segments connecting points (negative 2, negative 3), (1, negative 3), and (2, negative 4).](../../../assets/cemc/introduction-to-functions/de2c0d3d-Q4-3a.svg)

            The domain is $\{x \in \mathbb{R} \mid x \le 2 \}$. The range is $\{y \in \mathbb{R} \mid y \le -3 \}$.

        c.  The graph of $y=-3f(x+2)+6$ can be produced by applying a reflection in the $x$-axis, a vertical stretch by a factor of $3$ and translation $2$ units to the left and $6$ units up.

            This means that if $(x, y)$ lies on $f(x)$, $\left(x-2, -3y+6 \right)$ lies on $y=-3f(x+2)+6$.

            | Original Point on $y=f(x)$ | Image Point |
            | --- | --- |
            | $(-4, 0)$ | $(-6, 6)$ |
            | $(-2, 2)$ | $(-4, 0)$ |
            | $(1, 2)$ | $(-1, 0)$ |
            | $(2, 0)$ | $(0, 6)$ |

            To graph $y=-3f(x+2)+6$, plot the image points and join them.

            ![The original function y = f of x is plotted. y = negative 3 times f of open brackets x + 2 close brackets plus 6 is composed of a line through (negative 6, 6) ending at (negative 4, 0). Then at (negative 4, 0) the function is composed of line segments connecting points (negative 4, 0), (negative 1, 0), and (0, 6).](../../../assets/cemc/introduction-to-functions/907858ce-Q4-4a.svg)

            The domain is $\{x \in \mathbb{R} \mid x \le 0 \}$. The range is $\{y \in \mathbb{R} \mid y \ge 0 \}$.

        d.  $y=2f\left(-\dfrac23x+2\right)-1$ can be written as $y=2f\left(-\dfrac23(x-3)\right)-1$.

            Thus, the graph of $y=2f\left(-\dfrac23x+2\right)-1$ can be produced by applying a vertical stretch by a factor of $2$, a reflection in the $y$-axis, a horizontal stretch by a factor of $\dfrac32$, and translations $3$ units right and $1$ unit down.

            This means that if $(x, y)$ lies on $f(x)$, $\left(-\dfrac32x+3, 2y-1 \right)$ lies on $y=2f\left(-\dfrac23x+2\right)-1$.

            | Original Point on $y=f(x)$ | Image Point |
            | --- | --- |
            | $(-4, 0)$ | $(9, -1)$ |
            | $(-2, 2)$ | $(6, 3)$ |
            | $(1, 2)$ | $(1.5, 3)$ |
            | $(2, 0)$ | $(0, -1)$ |

            Plot these points and join them to produce the graph.

            ![The original function y = f of x is plotted. y = 2 times f of quantity negative two-thirds x plus 2 all subtract 1 is composed of line segments connecting points (0, negative 1), (1.5, 3), and (6, 3). At (6, 3), a line is drawn through point (9, negative 1).](../../../assets/cemc/introduction-to-functions/f6c61942-Q4-5a.svg)

            The domain is $\{x \in \mathbb{R} \mid x \ge 0 \}$. The range is $\{y \in \mathbb{R} \mid y \le 3 \}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The graph of $f(x)=\dfrac4{-x}+3$ can be obtained by applying a vertical stretch by a factor of $4$, a reflection in the $y$-axis, and a translation up $3$ units to the base function $y=\dfrac1x$.

            So if $(x, y)$ lies on $y=\dfrac1x$, $(-x, 4y+3)$ lies on $f(x)$.

            Key points on $y=\dfrac1x$ will be mapped as follows:

            | Original Point on $y=\dfrac1x$ | Image Point |
            | --- | --- |
            | $\left(-2, -\dfrac12 \right)$ | $(2, 1)$ |
            | $(-1, -1)$ | $(1, -1)$ |
            | $\left(-\dfrac12, -2 \right)$ | $\left(\dfrac12, -5 \right)$ |
            | $\left(\dfrac12, 2 \right)$ | $\left(-\dfrac12, 11 \right)$ |
            | $(1, 1)$ | $(-1, 7)$ |
            | $\left(2, \dfrac 12\right)$ | $(-2, 5)$ |

            The vertical asymptote will remain at $x=0$, while the vertical translation shifts the horizontal asymptote to $y=3$.

            Plot the asymptotes and the image points to produce the graph:

            ![y = 1 over x and f of x plotted with asymptotes at y = 3 and x = 0.](../../../assets/cemc/introduction-to-functions/bf95057b-Q6a-2.svg)

        b.  The graph of $g(x)=-\sqrt{2(x+3)}-5$ can be obtained by applying a reflection in the $x$-axis, a horizontal compression by a factor of $2$, and translations $3$ units left and $5$ units down to the base function $y=\sqrt x$.

            So if $(x, y)$ lies on $y=\sqrt x$, $\left(\dfrac12x-3, -y-5 \right)$ lies on $g(x)$.

            Key points on $y=\sqrt x$ will be mapped as follows:

            | Original Point on $y=\sqrt x$ | Image Point |
            | --- | --- |
            | $(0, 0)$ | $(-3, -5)$ |
            | $(1, 1)$ | $(-2.5, -6)$ |
            | $(4, 2)$ | $(-1, -7)$ |
            | $(9, 3)$ | $(1.5, -8)$ |

            Plot these image points to produce the graph. Note that $(-3, -5)$ will be the endpoint of the curve, since it is the image of $(0, 0)$.

            ![y = square root x and g of x are plotted.](../../../assets/cemc/introduction-to-functions/5792e080-Q6b-2.svg)

        c.  The graph of $h(x)= \dfrac{-2}{0.2(x+1)}+6$ can be obtained by applying a reflection in the $x$-axis, a vertical stretch by a factor of $2$, a horizontal stretch by a factor of $5$, and translations $1$ unit left and $6$ units up to the base function $y=\dfrac1x$.

            So if $(x, y)$ lies on $y=\dfrac1x$, $\left(5x-1, -2y+6 \right)$ lies on $h(x)$.

            Key points on $y=\dfrac1x$ will be mapped as follows:

            | Original Point on $y=\dfrac1x$ | Image Point |
            | --- | --- |
            | $\left(-2, -\dfrac12 \right)$ | $\left(-11, 7\right)$ |
            | $(-1, -1)$ | $\left(-6, 8\right)$ |
            | $\left(-\dfrac12, -2 \right)$ | $\left(-3.5, 10 \right)$ |
            | $\left(\dfrac12, 2 \right)$ | $\left(1.5, 2 \right)$ |
            | $(1, 1)$ | $\left(4, 4\right)$ |
            | $\left(2, \dfrac 12\right)$ | $\left(9, 5\right)$ |

            The vertical asymptote will shift to $x=-1$ and the horizontal asymptote will shift to $y=6$.

            ![y = 1 over x and h of x are plotted. Asymptotes are placed at y = 6 and x = negative 1.](../../../assets/cemc/introduction-to-functions/1e6f4368-Q6c-2.svg)

            (Note that the function can also be written as $h(x)= \dfrac{-10}{x+1}+6$. This would lead to the use of different transformations and different image points, but would still produce the correct function.)

        d.  $f(x)=\dfrac12 \sqrt{-4x+20}-1$ can be written as $f(x)=\dfrac12 \sqrt{-4(x-5)}-1$.

            Thus, the graph of $f(x)=\dfrac12 \sqrt{-4x+20}-1$ can be obtained by applying a vertical compression by a factor of $2$, a reflection in the $y$-axis, a horizontal compression by a factor of $4$ and translations $5$ units right and $1$ unit down to the base function $y=\sqrt x$.

            So if $(x, y)$ lies on $y=\sqrt x$, $\left(-\dfrac14x+5, \dfrac12y-1 \right)$ lies on $f(x)$.

            **However**, we can also simplify the function further:

            $\begin{aligned} f(x)&=\dfrac12 \sqrt{-4(x-5)}-1 \\ &= \dfrac12 \sqrt 4 \sqrt{-(x-5)}-1 \\ &= \dfrac12(2) \sqrt{-(x-5)}-1 \\ &= \sqrt{-(x-5)}-1\end{aligned}$

            This means that to obtain $f(x)$, we only need to apply the reflection in the $y$-axis and translations $5$ units right and $1$ unit down to the base function $y=\sqrt x$.

            So if $(x, y)$ lies on $y=\sqrt x$, $(-x+5, y-1)$ also lies on $f(x)$.

            Key points on $y=\sqrt x$ will be mapped as follows:

            | Original Point on $y=\sqrt x$ | Image Point |
            | --- | --- |
            | $(0, 0)$ | $(5, -1)$ |
            | $(1, 1)$ | $(4, 0)$ |
            | $(4, 2)$ | $(1, 1)$ |
            | $(9, 3)$ | $(-4, 2)$ |

            Plot these points to produce the graph of $f(x)$:

            ![y = square root x and f of x are plotted.](../../../assets/cemc/introduction-to-functions/8b0bce73-Q6d-2.svg)

            (Note that if you did not simplify the function, your graph might include the points $(5, -1)$, $(4.75, -0.5)$, $(4, 0)$, and $(2.75, 0.5)$ instead.)

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Points on $y=2f\left(\dfrac13(x+2)\right)$ can be determined by applying a vertical stretch by a factor of $2$, a horizontal stretch by a factor of $3$ and a translation $2$ units to the left to the points on $y=f(x)$.

            That is, if $(x, y)$ lies on $f(x)$, $(3x-2, 2y)$ lies on $y=2f\left(\dfrac13(x+2)\right)$.

            This means that the $x$-intercept $(-12, 0)$ maps to $(-38, 0)$.

            The $x$-intercept $(3, 0)$ maps to $(7, 0)$.

            Therefore, the $x$-intercepts of $y=2f\left(\dfrac13(x+2)\right)$ are $-38$ and $7$.

            (These are the only two $x$-intercepts, since under these transformations, only points on the pre-image with a $y$-coordinate of $0$ will map to a point on the image with a $y$-coordinate of $0$.)

        b.  Points on $y=-5f(4x)-10$ can be determined by applying a reflection in the $x$-axis , a vertical stretch by a factor of $5$, a horizontal compression by a factor of $4$ and a translation $10$ units down to the points on $y=f(x)$.

            That is, if $(x, y)$ lies on $f(x)$, $\left(\dfrac14x, -5y-10\right)$ lies on $y=-5f(4x)-10$.

            This means that the $y$-intercept $(0, -14)$ maps to $(0, 60)$.

            Therefore, $y=-5f(4x)-10$ has a $y$-intercept of $60$.

            (This is the only $y$-intercept, since under these transformations, only points on the pre-image with an $x$-coordinate of $0$ will map to a point on the image with an $x$-coordinate of $0$. Additionally, a function can only have one $y$-intercept.)

        c.  <!-- -->

            i.  We can only use the $x$-intercepts of $f(x)$ to determine the $x$-intercepts of $h(x)$ if the $x$-intercepts of $f(x)$ are the pre-image of the $x$-intercept of $h(x)$ (i.e., if the $x$-intercepts of $f(x)$ map to the $x$-intercepts of $h(x)$). This can only happen if, under the given transformations, a $y$-coordinate of $0$ on a pre-image point will stay as a $y$-coordinate of $0$ on the image point. The only way this is possible is if there is **no vertical translation**.

                Therefore, it is only possible to use the $x$-intercepts of $f(x)$ to determine the $x$-intercepts of $h(x)=af(b(x-h))+k$ if $k=0$.

            ii. We can only use the $y$-intercept of $f(x)$ to determine the $y$-intercept of $h(x)$ if the $y$-intercept of $f(x)$ is the pre-image of the $y$-intercept of $h(x)$ (i.e., if the $y$-intercept of $f(x)$ maps to the $y$-intercept of $h(x)$). This can only happen if, under the given transformations, an $x$-coordinate of $0$ on a pre-image point will stay as an $x$-coordinate of $0$ on the image point. The only way this is possible is if there is **no horizontal translation**.

                Therefore, it is only possible to use the $y$-intercept of $f(x)$ to determine the $y$-intercept of $h(x)=af(b(x-h))+k$ if $h=0$.

    9.  There is no solution provided for this question.

    10. According to the given transformations, $g(x)=2f(4(x-3))+3$, or $g(x)=2f(4x-12)+3$.

        If $f(x)=-3\sqrt{2x-4}+1$, it means that $f(4x-12)=-3\sqrt{2(4x-12)-4}+1$

        This can be simplified as

        $\begin{aligned} f(4x-12)&=-3\sqrt{2(4x-12)-4}+1 \\ &=-3\sqrt{8x-24-4}+1 \\ &= -3\sqrt{8x-28}+1\end{aligned}$

        Thus,

        $\begin{aligned} g(x)&=2f(4x-12)+3 \\ &= 2(-3\sqrt{8x-28}+1)+3 \\ &= -6\sqrt{8x-28}+2+3 \\ &= -6 \sqrt{8x-28}+5 \end{aligned}$

        Therefore, $g(x)=-6\sqrt{8x-28}+5$.

        (It is possible to attempt this question graphically. However, although you may be able to produce the graph of $g(x)$ from the graph of $f(x)$, it may be difficult to identify the equation of $g(x)$ from the graph alone.)

    11. There is no solution provided for this question.

    12. <!-- -->

        a.  The domain of $g(x)$ is three times "wider" than the domain of $f(x)$. So there must be a horizontal stretch by a factor of $3$.

            After applying a horizontal stretch by a factor of $3$ to $f(x)$, the new domain is $\{ x \in \mathbb{R} \mid -12 \le x \le -3 \}$.

            There are now two options:

            <!-- -->

            -   If we shift this new function $5$ units to the right, the endpoints of the domain also shift to $\{ x \in \mathbb{R} \mid -7 \le x \le 2 \}$. This is the required domain of $g(x)$.
            -   We could instead reflect the new function in the $y$-axis, obtaining a new domain of $\{ x \in \mathbb{R} \mid 3 \le x \le 12 \}$. This latest function can be shifted $10$ units to the left, obtaining a domain of $\{ x \in \mathbb{R} \mid -7 \le x \le 2 \}$. Again, this is the required domain of $g(x)$.

            Therefore, the change in the domain from $g(x)$ to $f(x)$ can be obtained by applying:

            <table> <thead> <tr> <th>Option</th> <th>Transformations</th> </tr> </thead> <tbody> <tr> <td>Option 1</td> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A translation &#92;(5&#92;) units right</li> </ul> </td> </tr> <tr> <td>Option 2</td> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A reflection in the &#92;(y&#92;)-axis</li> <li>A translation &#92;(10&#92;) units left</li> </ul> </td> </tr> </tbody> </table>

        b.  The range of $g(x)$ is half of the "width" of the range of $f(x)$. This means that there must be a vertical compression by a factor of $2$.

            After applying a vertical compression by a factor of $2$, the new range is $\{y \in \mathbb{R} \mid -2 \le y \le 1 \}$.

            There are now two options:

            <!-- -->

            -   If we shift this new function $1$ unit down, we obtain a new range of $\{y \in \mathbb{R} \mid -3 \le y \le 0 \}$. This is the required range of $g(x)$.
            -   We could instead reflect the new function in the $x$-axis, obtaining a new range of $\{y \in \mathbb{R} \mid -1 \le y \le 2 \}$. This latest function can be translated $2$ units down, obtaining a range of $\{y \in \mathbb{R} \mid -3 \le y \le 0 \}$. Again, this is the required range of $g(x)$.

            Therefore, the change in the range from $g(x)$ to $f(x)$ can be obtained by applying:

            <table> <thead> <tr> <th>Option</th> <th>Transformations</th> </tr> </thead> <tbody> <tr> <td>Option 1</td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A translation &#92;(1&#92;) unit down</li> </ul> </td> </tr> <tr> <td>Option 2</td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A reflection in the &#92;(x&#92;)-axis</li> <li>A translation &#92;(2&#92;) units down</li> </ul> </td> </tr> </tbody> </table>

        c.  To sketch each graph, choose one set of transformations that affects the domain and one set of transformations that affects the range.

            **Graph 1**

            <table> <thead> <tr> <th>Transformations Affecting Domain — Option 1</th> <th>Transformations Affecting Range — Option 1</th> </tr> </thead> <tbody> <tr> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A translation &#92;(5&#92;) units right</li> </ul> </td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A translation &#92;(1&#92;) unit down</li> </ul> </td> </tr> </tbody> </table>

            After applying these transformations, we obtain the following graph:

            ![y = f of x is made of line segments connecting (negative 4, negative 1), (negative 2, 2), and (negative 1, negative 4). y = g of x is composed of line segments connecting (negative 7, negative 1.5), (negative 1, 0), and (2, negative 3).](../../../assets/cemc/introduction-to-functions/ad001689-Q12-1a.svg)

            **Graph 2**

            <table> <thead> <tr> <th>Transformations Affecting Domain — Option 1</th> <th>Transformations Affecting Range — Option 2</th> </tr> <tr> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A translation &#92;(5&#92;) units right</li> </ul> </td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A reflection in the &#92;(x&#92;)-axis</li> <li>A translation &#92;(2&#92;) units down</li> </ul> </td> </tr> </thead> </table>

            After applying these transformations, we obtain the following graph:

            ![y = f of x is made of line segments connecting (negative 4, negative 1), (negative 2, 2), and (negative 1, negative 4). y = g of x is composed of line segments connecting (negative 7, negative 1.5), (negative 1, negative 3), and (2, 0).](../../../assets/cemc/introduction-to-functions/b219b0ed-Q12-2a.svg)

            **Graph 3**

            <table> <thead> <tr> <th>Transformations Affecting Domain — Option 2</th> <th>Transformations Affecting Range — Option 1</th> </tr> <tr> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A reflection in the &#92;(y&#92;)-axis</li> <li>A translation &#92;(10&#92;) units left</li> </ul> </td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A translation &#92;(1&#92;) unit down</li> </ul> </td> </tr> </thead> </table>

            After applying these transformations, we obtain the following graph:

            ![y = f of x is made of line segments connecting (negative 4, negative 1), (negative 2, 2), and (negative 1, negative 4). y = g of x is composed of line segments connecting (negative 7, negative 3), (negative 4, 0), and (2, negative 1.5).](../../../assets/cemc/introduction-to-functions/2a90bf45-Q12-3a.svg)

            **Graph 4**

            <table> <thead> <tr> <th>Transformations Affecting Domain — Option 2</th> <th>Transformations Affecting Range — Option 2</th> </tr> <tr> <td> <ul> <li>A horizontal stretch by a factor of &#92;(3&#92;)</li> <li>A reflection in the &#92;(y&#92;)-axis</li> <li>A translation &#92;(10&#92;) units left</li> </ul> </td> <td> <ul> <li>A vertical compression by a factor of &#92;(2&#92;)</li> <li>A reflection in the &#92;(x&#92;)-axis</li> <li>A translation &#92;(2&#92;) units down</li> </ul> </td> </tr> </thead> </table>

            After applying these transformations, we obtain the following graph:

            ![y = f of x is made of line segments connecting (negative 4, negative 1), (negative 2, 2), and (negative 1, negative 4). y = g of x is composed of line segments connecting (negative 7, 0), (negative 4, negative 3), and (2, negative 1.5).](../../../assets/cemc/introduction-to-functions/3c8a6964-Q12-4a.svg)

            Although all four options for $g(x)$ are different functions, they all have the same domain and range (as required).
