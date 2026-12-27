---
title: "Stretches"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/111"
course: "Advanced Functions and Pre-Calculus"
---

# Stretches

## Lesson Part 1

### Introduction

In a previous module, we noted that a transformation changes one or more of the location, shape, size, or orientation of an object in the coordinate plane.

A translation changed the location of an object or function in the coordinate plane but left all other attributes the same.

A reflection in the $x$-axis or $y$-axis changed the orientation and location of the object or function in the coordinate plane but left all other attributes the same.

In this module, we examine

<!-- -->

-   horizontal stretches about the $y$-axis,
-   vertical stretches about the $x$-axis, and
-   stretches about both the $x$-axis and the $y$-axis.

### Properties of Stretches

On the graph, $\triangle ABC$ is stretched vertically about the $x$-axis by a factor of $2$.

The image $\triangle A'B'C'$ is shown.

We will use this specific diagram to make some observations about stretches.

The size of an object or shape of a function is changed as a result of a stretch.

The orientation is not changed.

![Triangle ABC and its stretched image trinagle A prime B prime C prime.](../../../assets/cemc/advanced-functions-and-pre-calculus/c44b31ac-describingstretches.png)

On the pre-image, from $A$ to $B$ to $C$, we move in a clockwise direction.

On the image, from $A'$ to $B'$ to $C'$, we also move in a clockwise direction.

The perpendicular distance from the $x$-axis to any point on the image is twice as far as the perpendicular distance from the $x$-axis to the corresponding point on the pre-image.

On the diagram, $\lvert PB'\rvert=2\times \lvert PB\rvert$ and $\lvert QC'\rvert=2\times \lvert QC\rvert$.

The absolute value bars are used to indicate the length of each line segment.

Any point on the $x$-axis will be invariant as a result of a vertical stretch about the $x$-axis.

In this case, $A(1,0)$ is invariant, so naming it $AA'$ is a little bit redundant.

### Vertical stretches about the $x$-axis

To start with our stretches today, we need to do a little bit of a warm up as we get into stretches.

#### Example 1

Consider the function $y=f(x)$. Five specific points on the function are shown. ![The function f of x has straight lines connecting the points A (-4, 4), B (-2, 0), C (0, -2), D (1, 0), and E (2, 2).](../../../assets/cemc/advanced-functions-and-pre-calculus/245aa9fd-verticalstretchesinitial1_1.png)

Sketch the graph $g(x)=3f(x)$.

??? success "Solution"

    Using a table of values, we will determine the image points associated with the five specific points on $f(x)$.

    So the first two columns of the table of values indicate the $x$ and $y$-coordinates of the pre-image points.

    The first and third columns are the $x$ and $y$-coordinates of the image point.

    $$
    \begin{array}{c|c|c} x & y=f(x) & y=g(x)=3f(x) \\ \hline-4 & 4 & 12 \\ -2 & 0 & 0 \\ 0 & -2 & -6 \\ 1 & 0 & 0 \\ 2 & 2 & 6 \\ \end{array}
    $$

    The image is shown on the graph. ![The function g of x has straight lines connecting the points (-4, 12), (-2, 0), (0, -6), (1, 0), and (2,6).](../../../assets/cemc/advanced-functions-and-pre-calculus/3ecb2032-verticalstretchesinitial1_2.png)

    Comparing the image points to the corresponding pre-image points, note that the $x$-coordinates are unchanged and the $y$-coordinates are $3$ times their original value.

    To obtain an image point, the mapping is $(x,y)\rightarrow (x,3y)$.

    Points $B$ and $D$ are invariant since they are on the $x$-axis.

    We would say that $y=f(x)$ is stretched vertically about the $x$-axis by a factor of $3$.

#### Example 2

Consider the function $y=f(x)$. Five specific points on the function are shown. ![The function f of x has straight lines connecting the points (-4, 4), (-2, 0), (0, -2), (1, 0), and (2, 2).](../../../assets/cemc/advanced-functions-and-pre-calculus/30a3259e-verticalstretchesinitial2_1.png)

Sketch the graph $g(x)=\dfrac{1}{2}f(x)$.

??? success "Solution"

    Using a table of values, we will determine the image points associated with the five specific points on the pre-image $y=f(x)$.

    $$
    \begin{array}{c|c|c} x & y=f(x) & y=g(x)=\dfrac{1}{2}f(x) \\ \hline-4 & 4 & 2 \\ -2 & 0 & 0 \\ 0 & -2 & -1 \\ 1 & 0 & 0 \\ 2 & 2 & 1 \\ \end{array}
    $$

    The image is shown on the graph. ![The function g of x has straight lines connecting the points (-4, 2), (-2, 0), (0, -1), (1, 0), and (2, 1).](../../../assets/cemc/advanced-functions-and-pre-calculus/7adb6fa3-verticalstretchesinitial2_2.png)

    Comparing the image points to the corresponding pre-image points, note that the $x$-coordinates are unchanged and the $y$-coordinates are half of their original value.

    To obtain an image point, the mapping is $(x,y)\rightarrow \left(x,\frac{1}{2}y\right)$.

    Points $B$ and $D$ are invariant since they are on the $x$-axis.

    We would say that $y=f(x)$ is stretched vertically about the $x$-axis by a factor of $\frac{1}{2}$.

### Worksheet

Can we make some general conclusions concerning vertical stretches about the $x$-axis?

Use the worksheet to further investigate vertical stretches about the $x$-axis.

Using a slider to change the values of $a$ in $y=af(x)$, you will be able to stretch our five base functions.

When you have completed the investigation, you should be able to make conclusions about comparing $y=af(x)$ to $y=f(x)$ for values of $a\gt 1$ and for values of $a$ such that $0\lt a \lt 1$.

## Investigation 1

See Investigation 1 in the side navigation.

## Lesson Part 2

### Vertical stretches about the $x$-axis

You should have discovered the following after doing the investigation:

For $y=f(x)$, if $g(x)=af(x)$ and $a\gt 1$, then $g(x)$ is a vertical stretch of $f(x)$ about the $x$-axis by a factor of $a$.

#### Example 3

If $f(x)=\sqrt{x}$ and $g(x)=2f(x)$, then $g(x)=2\sqrt{x}$ is a vertical stretch of $f(x)$ about the $x$-axis by a factor of $2$.

Since $A(0,0)$ is on the $x$-axis, $A(0,0)$ is an invariant point.

![Graph of f of x equals the square root of x and g of x equals 2 times f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/9a5aedd7-horizontalsummarybbiggerthan1.png)

The distance of any other image point from the $x$-axis is $2$ times the distance of the corresponding pre-image point from the $x$-axis.

For example, $C'$ is $4$ units from the $x$-axis and $C$ is $2$ units from the $x$-axis.

You should have noticed the following after doing the investigation.

For $y=f(x)$, if $g(x)=af(x)$ and $0\lt a\lt 1$, then $g(x)$ is a vertical stretch of $f(x)$ about the $x$-axis by a factor of $a$.

This sounds the same, but the effect is different.

#### Example 4

If $f(x)=x^2$ and $g(x)=\dfrac{1}{4}f(x)$, then $g(x)=\dfrac{1}{4}x^2$ is a vertical stretch of $f(x)$ about the $x$-axis by a factor of $\dfrac{1}{4}$.

Since $C(0,0)$ is on the $x$-axis, $C(0,0)$ is an invariant point.

![Graph of f of x equals x squared and g of x equals f of x over 4.](../../../assets/cemc/advanced-functions-and-pre-calculus/d4b43965-horizontalsummaryb0to1.png)

The distance of any other image point from the $x$-axis is one-quarter of the distance of the corresponding pre-image point from the $x$-axis.

$E'$ is $1$ unit from the $x$-axis and $E$ is $4$ units from the $x$-axis.

Sometimes this type of stretch is referred to as a compression.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Horizontal stretches about the $y$-axis

#### Example 5

Consider the function $y=f(x)$. Five specific points on the function are shown. ![The function f of x has straight lines connecting the points A(-4, 4) to B(-2, 0) to C(0, -2) to D(1, 0) to E(2, 2).](../../../assets/cemc/advanced-functions-and-pre-calculus/2968811f-horizontalstretchesinitial_1.png)

Sketch the graph $g(x)=f(2x)$.

??? success "Solution"

    Since $g(x)=f(2x)$, the $y$-coordinates of the image and pre-image points are the same.

    At $A(-4,4)$, we know that $f(-4)=4$.

    We want to determine the value of $x$ so that $g(x)=f(2x)=f(-4)=4$.

    It follows that $2x=-4$ and $x=-2$.

    Therefore, $g(-2)=4$ and $A'$, the image of $A$, is $(-2,4)$.

    At $B(-2,0)$, we know that $f(-2)=0$.

    We want to determine the value of $x$ so that $g(x)=f(2x)=f(-2)=0$.

    It follows that $2x=-2$ and $x=-1$.

    Therefore, $g(-1)=0$ and $B'$ is $(-1,0)$.

    Using the same reasoning, $D(1,0)\rightarrow D'\left(\dfrac{1}{2},0\right)$ and $E(2,2)\rightarrow E'(1,2)$.

    The image is shown on the graph. ![The function g of x has straight lines connecting the points (-2, 4), (-1, 0), (0, -2), (0.5, 0), and (1, 2).](../../../assets/cemc/advanced-functions-and-pre-calculus/4cb274db-horizontalstretchesinitial_2.png)

    The $y$-coordinates are unchanged and the $x$-coordinates are half of their original values.

    The mapping appears to be $(x,y)\rightarrow \left(\dfrac{1}{2}x,y\right)$.

    Point $C$ is invariant since it is on the $y$-axis.

    We would say that $y=f(x)$ is stretched horizontally about the $y$-axis by a factor of $\dfrac{1}{2}$.

    As mentioned earlier, this may also be referred to as a compression.

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Worksheet

Can we make other conclusions concerning horizontal stretches about the $y$-axis?

If we graph $y=f(bx)$ for $b\gt 1$, will the pre-image points on $y=f(x)$ always move horizontally closer to the $y$-axis?

What happens when we graph $y=f(bx)$ for $0\lt b \lt 1$?

Use the worksheet to further investigate horizontal stretches about the $y$-axis.

Using a slider to change the values of $b$ in $y=f(bx)$, you will be able to stretch our five base functions.

When you have completed the investigation, you should be able to make conclusions about comparing $y=f(bx)$ to $y=f(x)$ for values of $b\gt 1$ and for values of $b$ such that $0\lt b \lt 1$.

## Investigation 2

See Investigation 2 in the side navigation.

## Lesson Part 3

### Horizontal stretches about the $y$-axis

You should have discovered the following after doing the investigation:

For $y=f(x)$, if $g(x)=f(bx)$ and $b \gt 1$, then $g(x)$ is a horizontal stretch of $f(x)$ about the $y$-axis by a factor of $\dfrac{1}{b}$.

#### Example 6

![The graph of f of x equals the square root of x and g of x equals f of 2x.](../../../assets/cemc/advanced-functions-and-pre-calculus/86b3f772-verticalsummaryabiggerthan1.png)

If $f(x)=\sqrt{x}$ and $g(x)=f(2x)$, then $g(x)=\sqrt{2x}$ is a horizontal stretch of $f(x)$ about the $y$-axis by a factor of $\dfrac{1}{2}$.

Since $A(0,0)$ is on the $y$-axis, $A(0,0)$ is an invariant point.

The distance of any other image point from the $y$-axis is half the distance of the corresponding pre-image point from the $y$-axis.

$C'$ is $2$ units from the $y$-axis and $C$ is $4$ units from the $y$-axis.

Sometimes this type of stretch is referred to as a compression.

You should have also discovered the following after doing the investigation:

For $y=f(x)$, if $g(x)=f(bx)$ and $0\lt b\lt 1$, then $g(x)$ is a horizontal stretch of $f(x)$ about the $y$-axis by a factor of $\dfrac{1}{b}$.

#### Example 7

![The graph of f of x equals x squared and g of x equals f of open bracket x over 3 close bracket.](../../../assets/cemc/advanced-functions-and-pre-calculus/191a0899-horizontalsummaryb0to1_1.png)

If $f(x)=x^2$ and $g(x)=f\left(\dfrac{1}{3}x\right)$, then $g(x)=\left(\dfrac{1}{3}x\right)^2$ is a horizontal stretch of $f(x)$ about the $y$-axis by a factor of $\dfrac{1}{\left(\frac{1}{3}\right)}=3$.

Since $C(0,0)$ is on the $y$-axis, $C(0,0)$ is an invariant point.

The distance of any other image point from the $y$-axis is $3$ times the distance of the corresponding pre-image point from the $y$-axis.

$E'$ is $6$ units from the $y$-axis and $E$ is $2$ units from the $y$-axis.

Notice that $g(x)=\left(\dfrac{1}{3}x\right)^2$ simplifies to $g(x)=\dfrac{1}{9}x^2$.

A vertical stretch of $f(x)=x^2$ by a factor of $\dfrac{1}{9}$ about the $x$-axis would have the same effect as this horizontal stretch.

### Sketching

#### Example 8

Given the relation $y=f(x)$ shown on the grid, sketch $y=\dfrac{1}{2}f(x)$.

![The curve f of x starts at the point (-4, 0), passes through the point (0, 2), and ends at the point (4, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/7dd6e811-example1_1.png)

??? success "Solution"

    To graph $y=\dfrac{1}{2}f(x)$, note that the transformation is a vertical stretch of $y=f(x)$ by a factor of $\dfrac{1}{2}$ about the $x$-axis.

    The points $(-4,0)$ and $(4,0)$ on the $x$-axis are invariant.

    The point $(0,2)$ on the $y$-axis compresses to $(0,1)$. ![The transformed key points of f of x become (-4, 0), (0, 1), and (4, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/3e95d4ab-example1_2.png)

    The sketch of $y=\dfrac{1}{2}f(x)$ is shown on the graph. ![The transformed curve y equals one half f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/a6705a0d-example1_3.png)

#### Example 9

Given the relation $y=f(x)$ shown on the grid, sketch $y=f\left(\dfrac{1}{3}x\right)$.

![The curve f of x starts at the point (-4, 0), passes through the point (0, 2), and ends at the point (4, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/3039a556-example2_1.png)

??? success "Solution"

    To graph $y=f\left(\dfrac{1}{3}x\right)$, note that the transformation is a horizontal stretch of $y=f(x)$ by a factor of $3$ about the $y$-axis.

    The points $(0,2)$ and $(0,-2)$ on the $y$-axis are invariant.

    We can take some points that are not on the y-axis and apply the transformation.

    The point $(4,0)\rightarrow (12,0)$ and $(-4,0)\rightarrow (-12,0)$. ![The transformed key points of f of x become (-12, 0), (0, 2), and (12, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/a1dd7cb5-example2_2.png)

    The sketch of $y=f\left(\dfrac{1}{3}x\right)$ is shown on the graph. ![The transformed curve y equals f of one third x.](../../../assets/cemc/advanced-functions-and-pre-calculus/4f6ad7b7-example2_3.png)

#### Example 10

Given the relation $y=f(x)$ shown on the grid, sketch $y=2f(4x)$.

![The curve f of x starts at the point (-4, 0), passes through the point (0, 2), and ends at the point (4, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/874c2495-example3_1.png)

??? success "Solution"

    To graph $y=2f(4x)$, note that the transformation is a horizontal stretch of $y=f(x)$ by a factor of $\dfrac{1}{4}$ about the $y$-axis and a vertical stretch of $y=f(x)$ by a factor of $2$ about the $x$-axis.

    There are no invariant points.

    Using mapping notation, $(x,y)\rightarrow \left(\dfrac{1}{4}x,2y\right)$.

    The point $(4,0)\rightarrow (1,0)$ and $(-4,0)\rightarrow (-1,0)$.

    The point $(0,2)\rightarrow (0,4)$ and $(0,-2)\rightarrow (0,-4)$. ![The key points (-4,0) maps to (-1,0), (0, 2) maps to (0, 4), and (4, 0) maps to (1, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/13a95ff9-example3_2.png)

    The sketch of $y=2f\left(4x\right)$ is shown on the graph. ![The transformed curve y equals 2 f of 4x.](../../../assets/cemc/advanced-functions-and-pre-calculus/78868012-example3_3.png)

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Determine the Equation

#### Example 11

The graph shows two functions, the pre-image $f(x)=\lvert x\rvert$ and image $g(x)$.

Determine an equation for $g(x)$ in terms of $f(x)$. ![A graph showing the functions f of x equals the absolute value of x and g of x which is a stretched transformation of f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/628d8229-verticalstretchabsolute_1.png)

Two solutions will be provided for this example.

##### Solution 1

The origin $(0,0)$ is invariant and the shape has been changed from pre-image to image.

Could this be a vertical stretch about the $x$-axis?

Draw a few vertical lines from the $x$-axis to the pre-image and image.

These are shown on the graph. ![By drawing vertical lines through f of x and g of x we find corresponding points. The y values in g of x appear to be one third the y values of f of x in these points.](../../../assets/cemc/advanced-functions-and-pre-calculus/5305129a-verticalstretchabsolute_2.png)

The table shows several pre-image points and the corresponding image points.

$$
\begin{array}{c c c}(x,y) & \rightarrow & (x',y') \\ \hline (-6,6) & \rightarrow & (-6,2) \\ (-3,3) & \rightarrow & (-3,1) \\ (0,0) & \rightarrow & (0,0) \\ (3,3) & \rightarrow & (3,1) \\ (6,6) & \rightarrow & (6,2) \\ \end{array}
$$

It appears that $(x,y)\rightarrow \left(x,\dfrac{1}{3}y\right)$.

This is a vertical stretch of $f(x)$ by a factor of $\dfrac{1}{3}$ about the $x$-axis.

Therefore, $g(x)=\dfrac{1}{3}f(x)=\dfrac{1}{3}\lvert x \rvert$.

But could this $g(x)$ described another way?

![](../../../assets/cemc/advanced-functions-and-pre-calculus/0e3815f0-horizontalstretchabsolute_1.png)

##### Solution 2

The origin $(0,0)$ is invariant and the shape has been changed from pre-image to image.

Could this be a horizontal stretch about the $y$-axis?

Draw a few horizontal lines from the $y$-axis to the pre-image and image.

These are shown on the graph. ![By drawing horizontal lines through f of x and g of x we find corresponding points. The x values in g of x appear to be 3 times the y values of f of x in these points.](../../../assets/cemc/advanced-functions-and-pre-calculus/c9bf9d60-horizontalstretchabsolute_2.png)

The table shows several pre-image points and the corresponding image points.

$$
\begin{array}{c c c}(x,y) & \rightarrow & (x',y') \\ \hline (-2,2) & \rightarrow & (-6,2) \\ (-1,1) & \rightarrow & (-3,1) \\ (0,0) & \rightarrow & (0,0) \\ (1,1) & \rightarrow & (3,1) \\ (2,2) & \rightarrow & (6,2) \\ \end{array}
$$

It appears that $(x,y)\rightarrow (3x,y)$.

This is a horizontal stretch of $f(x)$ by a factor of $3$ about the $y$-axis.

Therefore, $g(x)=f\left(\dfrac{1}{3}x\right)=\left| \dfrac{1}{3}x \right|$.

We also saw that $g(x)=\dfrac{1}{3}f(x)=\dfrac{1}{3}\lvert x \rvert$. So, $\dfrac{1}{3}\lvert x \rvert=\left| \dfrac{1}{3}x \right|$.

#### Example 12

The function $f(x)=2^x$ is stretched vertically about the $x$-axis by a factor of $3$ and horizontally about the $y$-axis by a factor of $\dfrac{1}{2}$.

Determine the equation of the image. Sketch both the pre-image and the image.

![A sketch of the function y equals 2 to the exponent x.](../../../assets/cemc/advanced-functions-and-pre-calculus/454b15b1-finalexample_1.png)

??? success "Solution"

    Let $g(x)$ be the image of $f(x)$ after being stretched about the $x$-axis and $y$-axis.

    Then, $g(x)=af(bx)=a(2)^{bx}$.

    Since the vertical stretch factor is $3$, $a=3$.

    Since the horizontal stretch factor is $\dfrac{1}{2}$, $b=2$.

    Then, $g(x)=3(2)^{2x}$.

    To sketch the image, we can take “key” points on the pre-image function $f(x)=2^x$ and apply the mapping $(x,y)\rightarrow \left(\dfrac{1}{2}x,3y\right)$.

    $$
    \begin{array}{c c c}(x,y) & \rightarrow & (x',y') \\ \hline \left(-1,\frac{1}{2}\right) & \rightarrow & \left(-\frac{1}{2},\frac{3}{2}\right) \\ (0,1) & \rightarrow & (0,3) \\ (1,2) & \rightarrow & \left(\frac{1}{2},6\right) \\ (2,4) & \rightarrow & (1,12) \\ \end{array}
    $$

    ![A plot of the points and their corresponding transformation as provided in the chart.](../../../assets/cemc/advanced-functions-and-pre-calculus/f6a473d3-finalexample_2.png)

    This could be done with a table of values or directly from the graph of the pre-image.

    The final graph is shown. ![The graph of the transformed function g of x equals 3 times 2 to the exponent 2x.](../../../assets/cemc/advanced-functions-and-pre-calculus/9d62d6d2-finalexample_3.png)

### Check Your Understanding D, E and F

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

Throughout this module we have examined vertical stretches about the $x$-axis and horizontal stretches about the $y$-axis.

In earlier modules, we examined horizontal and vertical translations and reflections in the $x$-axis and $y$-axis.

In a future module, we will apply multiple transformations to relations and functions.

We will combine the various transformations to compare $g(x)=af\left[b(x-h)\right]+k$ to $y=f(x)$.

## Investigation 3

See Investigation 3 in the side navigation.

## 07.

<div class="applet" style="aspect-ratio: 850 / 475"><iframe src="https://www.geogebra.org/material/iframe/id/e4jwagnq/width/850/height/475/border/FFFFFF/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/e4jwagnq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/e4jwagnq](https://ggbm.at/e4jwagnq)</small>

## Exercises

1.  For the function $f(x) = 2^x$

    <!-- -->

    a.  Sketch the graph of $y = f(x)$.
    b.  On the same grid, sketch the graph of $y = 4f(x)$.
    c.  Identify a translation that could be applied to $y = f(x)$ to yield the same result as the transformation $y = 4f(x)$.
    d.  Verify your result from part c algebraically.

2.  ![Piecewise function through (-6,0),(-2,-4),(2,-2),(4,-2),(6,2), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/4a6a5621-exercise2.png) For each of the following, write, using mapping notation, the transformations applied to the graph of $y = g(x)$ shown to the right. Then sketch the graph of each of the transformed functions.

    <!-- -->

    a.  $y = 2g(x)$
    b.  $y = g\left( \frac{1}{2}x \right)$
    c.  $y = \frac{1}{2}g(2x)$

3.  For some function $y = h(x)$, the domain is $\{ x \mid -10 \leq x \leq 20, x \in \mathbb{R} \}$ and the range is $\{ y \mid 0 \leq y \leq 8, y \in \mathbb{R} \}$. State the domain and range of the following functions.

    <!-- -->

    a.  $y = 6h(x)$
    b.  $y = h(5x)$
    c.  $y = \frac{1}{4}h\left( \frac{1}{2}x \right)$

4.  Given $f(x) = 2x - 1$

    <!-- -->

    a.  Graph $y = f(x)$ and $y = 3f(x)$ on the same grid.
    b.  What point is invariant under this transformation?

5.  <!-- -->

    a.  If $g(x) = -2x + 5$, what point would be invariant if $y = g(x)$ underwent the transformation $y = g(2x)$?
    b.  If $h(x) = 2x - 4$, what point would be invariant if $y = h(x)$ underwent the transformation $y = 2h(\frac{1}{3}x)$?

6.  Given $A~(2, 5), B~(8, 8)$, and $C~(6, 5)$

    <!-- -->

    a.  Determine the area of $\triangle{ABC}$.

    b.  Determine the transformed points $A', B'$, and $C'$ generated by the transformation defined by

        $$
        (x, y) \rightarrow \left( \frac{1}{2}x, 4y \right)
        $$

    c.  Calculate the area of $\triangle{A'B'C'}$.

    d.  Determine the ratio of the area of $\triangle{A'B'C'}$ to the area of $\triangle{ABC}$.

    e.  The points $A''$, $B''$, and $\ C''$ are generated by the transformation defined by $(x, y) \rightarrow (ax, by)$. What would be the ratio of the area of $\triangle{A''B''C''}$ to the area of $\triangle{ABC}$?

    f.  Identify three different stretches that could be used to triple the area of a given triangle (note: there are many more than three that could be generated).

7.  The graphs of $y = f(x)$ and $y = af(bx)$, where $f(x) = x^2$, are shown below.\
    ![Graph f(x)=x^2 and y=af(bx)](../../../assets/cemc/advanced-functions-and-pre-calculus/c2050717-exercise-solution7.png)\
    Determine two possible pairs of values of $a$ and $b$.

??? success "Answers"

    1.  <!-- -->

        a.  ![Graph of y=f(x)=2^x](../../../assets/cemc/advanced-functions-and-pre-calculus/0f643390-answer-solution1a.png)
        b.  ![Graph of y=f(x)=2^x and y=4f(x)=42^x on the same axes](../../../assets/cemc/advanced-functions-and-pre-calculus/091bd855-answer-solution1b.png)
        c.  Translate left $2$ units.
        d.  $y = 4(2^x) = 2^2(2^x) = 2^{x + 2} = f(x + 2)$

    2.  <!-- -->

        a.  $(x, y) \rightarrow (x, 2y)$\
            ![Piecewise function through (-6,0),(-2,-8),(2,-4),(4,-4),(6,4), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/ffb8496c-answer-solution2a.png)
        b.  $(x, y) \rightarrow (2x, y)$\
            ![Piecewise function through (-12,0),(-4,-4),(4,-2),(8,-2),(12,2), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/e0ca83d1-answer-solution2b.png)
        c.  $(x, y) \rightarrow (\frac{1}{2}x, \frac{1}{2}y)$\
            ![Piecewise function through (-3,0),(-1,-2),(1,-1),(2,-1),(3,1), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/ec55e003-answer-solution2c.png)

    3.  <!-- -->

        a.  Domain: $\{ x \mid -10 \leq x \leq 20, x \in \mathbb{R} \}$\
            Range: $\{ y \mid 0 \leq y \leq 48, y \in \mathbb{R} \}$
        b.  Domain: $\{ x \mid -2 \leq x \leq 4, x \in \mathbb{R} \}$\
            Range: $\{ y \mid 0 \leq y \leq 8, y \in \mathbb{R} \}$
        c.  Domain: $\{ x \mid -20 \leq x \leq 40, x \in \mathbb{R} \}$\
            Range: $\{ y \mid 0 \leq y \leq 2, y \in \mathbb{R} \}$

    4.  <!-- -->

        a.  ![Graph of f(x)=2x-1 and y=3f(x) on the same axes](../../../assets/cemc/advanced-functions-and-pre-calculus/4d739629-answer-solution4a.png)
        b.  $\left( \frac{1}{2}, 0 \right)$

    5.  <!-- -->

        a.  $(0, 5)$
        b.  No invariant points.

    6.  <!-- -->

        a.  $6 \text{ units}^2$

        b.  $A'~(1, 20), B'~(4, 32), C'~(3, 20)$

        c.  $12 \text{ units}^2$

        d.  $2 : 1$

        e.  $ab : 1$

        f.  There are many valid solutions; three possible ones are:

            $$
            \begin{align*} (x, y) &\rightarrow (x, 3y) \newline (x, y) &\rightarrow (3x, y) \newline (x, y) &\rightarrow \left( \frac{2}{3}x, \frac{9}{2}y \right) \end{align*}
            $$

    7.  There are many possible values for $a$ and $b$; two possible solutions are $a = 1, b = \frac{1}{4}$ and $a = \frac{1}{4}, b = \frac{1}{2}$.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The graph of $y = 2g(x)$ will be the graph of $y = g(x)$ stretched vertically about the $x$-axis by a factor of $2$. This corresponds to the mapping

            $$
            (x, y) \rightarrow (x, 2y)
            $$

            That is, for any point $P~(x, y)$ on $g(x)$, the corresponding image point on $y = 2g(x)$ will have the same $x$-coordinate, but its $y$-coordinate will be doubled.

            The transformed graph is shown in blue below: ![Piecewise function through (-6,0),(-2,-8),(2,-4),(4,-4),(6,4), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/ffb8496c-answer-solution2a.png)

        b.  The graph of $y = g\left( \frac{1}{2}x \right)$ will be the graph of $y = g(x)$ stretched horizontally about the $y$-axis by a factor of $\dfrac{1}{\frac{1}{2}} = 2$. This corresponds to the mapping

            $$
            (x, y) \rightarrow (2x, y)
            $$

            That is, for any point $P~(x, y)$ on $g(x)$, the corresponding image point on $y = g\left( \frac{1}{2}x \right)$ will have the same $y$-coordinate, but its $x$-coordinate will be doubled.

            The transformed graph is shown in blue below: ![Piecewise function through (-12,0),(-4,-4),(4,-2),(8,-2),(12,2), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/e0ca83d1-answer-solution2b.png)

        c.  The graph of $y = \frac{1}{2}g(2x)$ will be the graph of $y = g(x)$ stretched horizontally about the $y$-axis by a factor of $\frac{1}{2}$ and stretched vertically about the $x$-axis by a factor of $\frac{1}{2}$. This corresponds to the mapping

            $$
            (x, y) \rightarrow \left( \frac{1}{2}x, \frac{1}{2}y \right)
            $$

            That is, for any point $P~(x, y)$ on $g(x)$, the corresponding image point on $y = \frac{1}{2}g(2x)$ will have its $x$ and $y$ coordinates halved.

            The transformed graph is shown in blue below: ![Piecewise function through (-3,0),(-1,-2),(1,-1),(2,-1),(3,1), in order from left to right](../../../assets/cemc/advanced-functions-and-pre-calculus/ec55e003-answer-solution2c.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The $x$-intercept of $f(x) = 2x - 1$ is $x = \frac{1}{2}$. The $y$-intercept is $y = -1$. The graph of $y = 3f(x)$ will be the graph of $y = f(x)$ stretched vertically about the $x$-axis by a factor of $3$. This gives the following graph: ![Graph of f(x)=2x-1 and y=3f(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/4d739629-answer-solution4a.png)
        b.  From the graph, the point $\left( \frac{1}{2}, 0 \right)$ is invariant under the transformation, since it lies on the $x$-axis and will remain unchanged under any transformation which stretches vertically about the $x$-axis.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Plotting the coordinates $A, B, C$ and the corresponding triangle $ABC$,\
            ![Triangle ABC with vertices A, B, C; height of triangle is h = 3](../../../assets/cemc/advanced-functions-and-pre-calculus/a786f890-solution6a.png)\
            we see that the base is $b = AC = 4$, the height is $h = 3$, and hence $\text{Area}~\left( \triangle{ABC} \right)$ is $\frac{(4)(3)}{2} = 6 \text{ units}^2$.

        b.  Under the transformation $(x, y) \rightarrow \left( \frac{1}{2}x, 4y \right)$, we have

            $$
            \begin{align*} A~(2, 5) &\rightarrow A'~\left(\frac{1}{2}(2), 4(5)\right) \rightarrow A'~(1, 20) \newline B~(8, 8) &\rightarrow B'~\left(\frac{1}{2}(8), 4(8)\right) \rightarrow B'~(4, 32) \newline C~(6, 5) &\rightarrow C'~\left(\frac{1}{2}(6), 4(5)\right) \rightarrow C'~(3, 20) \end{align*}
            $$

        c.  Plotting the coordinates $A', B', C'$ and the corresponding triangle $A'B'C'$,\
            ![Triangle A'B'C' with vertices A', B', C'; height of triangle is h = 12](../../../assets/cemc/advanced-functions-and-pre-calculus/c372e960-solution6c.png)\
            we see that the base is $b = A'C' = 2$, the height is $h = 12$, and hence $\text{Area}~\left( \triangle{A'B'C'} \right)$is $\frac{(2)(12)}{2} = 12 \text{ units}^2$.

        d.  $\dfrac{\text{Area} ~ \left( \triangle{A'B'C'} \right) }{ \text{Area} ~ \left( \triangle{ABC} \right) } = \frac{12}{6} = 2$, so the ratio is $2 : 1$.

        e.  Under the transformation $(x, y) \rightarrow \left( ax, by \right)$, we have

            $$
            \begin{align*} A(2, 5) &\rightarrow A''(2a, 5b) \newline B(8, 8) &\rightarrow B''(8a, 8b) \newline C(6, 5) &\rightarrow C''(6a, 5b) \end{align*}
            $$

            The base of the transformed triangle will be $A''C''$ since $A''$ and $C''$ have the same $y$-coordinate. The length of $A''C''$ is $6a - 2a = 4a$, the difference in the $x$-coordinates.\
            Similarly, the height of the triangle will be the length of the altitude from $B''$ to $A''C''$, which is $8b - 5b = 3b$, the difference in the $y$-coordinates.

            Thus

            $$
            \text{Area} ~ \left( \triangle{A''B''C''} \right) = \dfrac{(4a)(3b)}{2} = 6ab
            $$

            and

            $$
            \dfrac{\text{Area} ~ \left( \triangle{A''B''C''} \right) }{ \text{Area} ~ \left( \triangle{ABC} \right) } = \frac{6ab}{6} = ab
            $$

            Therefore, the ratio is $ab : 1$.

        f.  From part e, a triangle which undergoes the transformation

            $$
            (x, y) \rightarrow (ax, by)
            $$

            increases its area by a factor of $ab$. Thus, to triple the area of a given triangle, we need to choose a pair $(a, b)$ such that $ab = 3$. There are many possible pairs, three of which are listed below:

            $$
            \begin{align*} (x, y) &\rightarrow (x, 3y) \newline (x, y) &\rightarrow (3x, y) \newline (x, y) &\rightarrow \left( \frac{2}{3}x, \frac{9}{2}y \right) \end{align*}
            $$

    7.  There is no solution provided for this question.
