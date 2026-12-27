---
title: "Lesson 2: Functions and Translations"
source: "https://courseware.cemc.uwaterloo.ca/44/152/assignments/1185"
course: "Introduction to Functions"
---

# Lesson 2: Functions and Translations

## Let's Start Thinking

### Graphing Functions

You may have noticed that graphing comes up often in mathematics no matter what the topic.

It is important to be able to graph many types of functions in relations and these graphs allow us to visualize the mathematics we are trying to do.

[:material-image-outline: Figure: A graph being drawn with a ruler and pen (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF2/IF2-02/IF2-02-P1/Stationary.jpg){ .figure-link }

<small>Stationary - Smileyjoanne/iStock/Getty Images</small>

There are various different ways to sketch the graph of a function.

<!-- -->

-   We can graph a function by creating a table of values.

    This method is particularly helpful when graphing a type of function for the first time.

    For this method, it is important to:

    <!-- -->

    -   select $x$-values that are part of the domain, and
    -   select enough $x$-values to identify any maxima/minima, endpoints, or asymptotes.

    Because of this, using a table of values is not always the most ideal way to draw the graph of the function.

-   Another way to graph: start with the graph of a known function and apply transformations.

    !!! info ""

        Recall

        A transformation can change the location, shape, size, or orientation of a function.

    You may have already seen this in the context of quadratic relations.

    Although a transformation can change the appearance of a function significantly, it will still be recognizable as the same type of function. For example, a transformed parabola will still be a parabola and a function with two asymptotes will still have two asymptotes after transformations.

-   This lesson will discuss applying the type of transformation known as a translation.

!!! abstract "Lesson goals"

    <!-- -->

    -   Define horizontal and vertical translations, and explore the effects of these transformations on graphs.
    -   Observe the effect of horizontal and vertical translations on the domain and range of a function.
    -   Express horizontal and vertical translations in function notation.
    -   Sketch the graph of a function by applying horizontal and vertical translations to a base graph.

### Try This

Consider a square with an area of $x$ units<sup>2</sup>. A second square has an area that is $4$ units<sup>2</sup> smaller than the first square.

**Area: $x$ units<sup>2</sup>**

![](../../../assets/cemc/introduction-to-functions/87c24c27-Squares-1.svg)

**Area: $4$ units<sup>2</sup> smaller**

![](../../../assets/cemc/introduction-to-functions/e21af753-Squares-2.svg)

If $f(x)$ represents the side length of the **smaller square**, draw the graph of $y=f(x)$.

## Introduction to Translations

Let's start our investigation of translations by exploring a couple of examples that define one function in terms of another function.

### Example 1 — Part A

!!! info ""

    The function $f(x)$ is defined as $f:\{(-1, 6),~(1, 3),~(2, -2),~(6, 2) \}$.

    <!-- -->

    a.  Describe the function $g(x)$, if $g(x)=f(x)-3$.
    b.  Describe the function $h(x)$, if $h(x)=f(x-2)$.

#### Solution — Part A

It may be easier to organize our thinking by inserting these four ordered pairs into a table.

| $x$ | $f(x)$ |
| --- | --- |
| $-1$ | $6$ |
| $1$ | $3$ |
| $2$ | $-2$ |
| $6$ | $2$ |

To find the ordered pairs associated with $g(x)$, we can use the same $x$-values as for $f(x)$ and consider what we know about that function.

Sample calculations:

$g(x) = f(x) -3$

We know that $f(-1) = 6$,

$\begin{aligned} g(-1) &= f(-1) -3 \\ g(-1) &= 6 -3 \\ g(-1) &= 3 \end{aligned}$

A similar calculation can be done to determine $g(1)$,

$\begin{aligned} g(1) &= f(1) -3 \\ g(1) &= 3 -3 \\ g(1) &= 0 \end{aligned}$

We can follow these same steps for the other two points.

| $x$ | $f(x)$ | $g(x)=f(x)-3$ |
| --- | --- | --- |
| $-1$ | $6$ | $3$ |
| $1$ | $3$ | $0$ |
| $2$ | $-2$ | $-5$ |
| $6$ | $2$ | $-1$ |

Therefore, $g(x)$ is defined as $g:\{(-1, 3),~(1, 0),~(2, -5),~(6, -1) \}$.

Let's look at the graphs of $f(x)$ and $g(x)$.

![The points of f of x, (negative 1, 6), (1, 3), (2, negative 2), and (6, 2) as well as g of x, (negative 1, 3), (1, 0), (2, negative 5), and (6, negative 1) are plotted on a graph.](../../../assets/cemc/introduction-to-functions/25eaa141-Example1-1.svg)

The graphs of each function consist of four points.

$f(x)=\{(-1, 6), (1, 3), (2, -2), (6, 2) \}$

$g(x)=\{(-1, 3), (1, 0), (2, -5), (6, -1) \}$

The points on $g(x)$ are all **three units below** the points on $f(x)$.

The graph of $f(x)$ can be transformed to obtain the graph of $g(x)$.

In this case, we could take the graph of $f(x)$ and shift or translate each point down by $3$ units to get the graph of $g(x)$.

<!-- -->

-   $f(x)$ is called the pre-image.
-   $g(x)$ is called the image.

#### Solution — Part B

Recall part b): Describe the function $h(x)$, if $h(x)=f(x-2)$, where $f(x)$ is defined as $f:\{(-1, 6),~(1, 3),~(2, -2),~(6, 2) \}$.

Let's look at the table we made for $f(x)$ again.

| $x$ | $f(x)$ |
| --- | --- |
| $-1$ | $6$ |
| $1$ | $3$ |
| $2$ | $-2$ |
| $6$ | $2$ |

Following the same steps we completed in part a), we might try to evaluate $h(-1)$.

$\begin{aligned} h(x) &= f(x - 2) \\ h(-1) &= f(-1-2) \\ h(-1) &= f(-3) \end{aligned}$

But none of the points in our list for $f(x)$ have $x$-coordinate of $-3$.

| $x$ | $f(x)$ |
| --- | --- |
| $-1$ | $6$ |
| $1$ | $3$ |
| $2$ | $-2$ |
| $6$ | $2$ |

$f(-3)$ is undefined, so $h(-1)$ is undefined.

It appears that simply selecting the same $x$-coordinates won't work for this question.

We will only be able to define $h(x)$ if the inputs for $f(x - 2)$ produce outputs. This means that values of $x - 2$ must be the same $x$-values that are associated with $f(x)$.

| $x$ | $x-2$ | $h(x)=f(x-2)$ |
| --- | --- | --- |
|   | $-1$ |   |
|   | $1$ |   |
|   | $2$ |   |
|   | $6$ |   |

We can now work backwards to determine the $x$-values that produce these $x - 2$ values.

| $x$ | $x-2$ | $h(x)=f(x-2)$ |
| --- | --- | --- |
|   | $-1$ |   |
|   | $1$ |   |
|   | $2$ |   |
|   | $6$ |   |

If

$\begin{aligned} x-2 &= -1 \\ x &= 1 \end{aligned}$

So

$\begin{aligned} h(x) &= f(x-2) \\ h(1)&= f(-1) \\ h(1) &\;= 6 \end{aligned}$

| $x$ | $x-2$ | $h(x)=f(x-2)$ |
| --- | --- | --- |
| $1$ | $-1$ | $6$ |
|   | $1$ |   |
|   | $2$ |   |
|   | $6$ |   |

If

$\begin{aligned} x-2 &= 1 \\ x &= 3 \end{aligned}$

So

$\begin{aligned} h(x) &= f(x-2) \\ h(3)&= f(1) \\ h(3) &\;= 3 \end{aligned}$

| $x$ | $x-2$ | $h(x)=f(x-2)$ |
| --- | --- | --- |
| $1$ | $-1$ | $6$ |
| $3$ | $1$ | $3$ |
|   | $2$ |   |
|   | $6$ |   |

The other two points can be determined in a similar way

| $x$ | $x-2$ | $h(x)=f(x-2)$ |
| --- | --- | --- |
| $1$ | $-1$ | $6$ |
| $3$ | $1$ | $3$ |
| $4$ | $2$ | $-2$ |
| $8$ | $6$ | $2$ |

Therefore, $h(x)=\{(1, 6),~(3, 3),~(4, -2),~(8, 2) \}$

Let's compare the graph of $f(x)$ to the graph of $h(x)$.

![The points of f of x, (negative 1, 6), (1, 3), (2, negative 2), and (6, 2) as well as the points of h of x, (1, 6), (3, 3), (4, negative 2), and (8, 2) are plotted on a graph.](../../../assets/cemc/introduction-to-functions/f4780354-Example1-2.svg)

$f(x)=\{(-1, 6),~(1, 3),~(2, -2),~(6, 2) \}$

$h(x)=\{(1, 6),~(3, 3),~(4, -2),~(8, 2) \}$

The points on $h(x)$ are all **two units to the right** of the points on $f(x)$.

So it would be possible to produce the graph of $h(x)$ by shifting or translating all of the points on $f(x)$ $2$ units to the right.

The graph of $f(x)$ can be transformed to obtain the graph of $h(x)$.

<!-- -->

-   $f(x)$ is the pre-image.
-   $h(x)$ is the image.

In the next lessons, we will be discussing transformations of functions in more detail. In particular, we will be discussing how transformations appear in function notation and how to apply them without doing as many calculations as we did in this example.

### Definition of Translations

!!! info ""

    A translation is a type of transformation that changes the location of the object or function in the plane. The shape and size of the object or function does not change.

The previous example illustrated two types of translations.

A function can be translated horizontally and/or vertically.

Now let's look at how translations affect the graph of an entire curve rather than just a set of points.

### Example 2

!!! info ""

    The graph of $y=f(x)$ is pictured below.

    <!-- -->

    a.  Sketch the graph of the image, if this function is translated right $3$ units and up $4$ units.
    b.  State the domain and range of both $f(x)$ and the image function.

#### ![The function f of x has a horizontal asymptote at y equals 0 and points at (negative 1, 1), (0, 2), and (1, 1).](../../../assets/cemc/introduction-to-functions/e5fed3f4-Example2New-1.svg)

??? success "Solution"

    To sketch a graph of the image, start by locating any easily identifiable points on the graph of the function and then perform the translations.

    For example, we can see the point $(0, 2)$ clearly on the curve.

    Shift this point to the right $3$ units and up $4$ units, and it ends up at the point $(3, 6)$.

    ![](../../../assets/cemc/introduction-to-functions/bd3caa0f-Example2New-2.svg)

    Similarly, take the points $(-1, 1)$ and $(1, 1)$ and translate them both right $3$ and up $4$.

    ![The points (negative 1, 1) and (1, 1) are transformed right 3 units and up 4 units to make the points (2, 5), and (4, 5).](../../../assets/cemc/introduction-to-functions/e68f367b-Example2New-3.svg)

    The original graph also has a horizontal asymptote at $y = 0$. Translating this type of asymptote $3$ units to the right is not going to change anything. However, we do need to translate the asymptote up $4$ units so that it lies at $y = 4$.

    ![The asymptote is translated up 4 units so it goes along the line y equals 4.](../../../assets/cemc/introduction-to-functions/b3028dba-Example2New-4.svg)

    With these three points in the asymptote, we can draw a reasonably accurate sketch of the image.

    ![The entire function has been transformed right 3 units and up 4 units.](../../../assets/cemc/introduction-to-functions/9d8f9354-Example2New-5.svg)

    From the graph, we can see that:

    <!-- -->

    -   The domain of $f(x)$ is $x \in \mathbb{R}$.
    -   The range of $f(x)$ is $\{y \in \mathbb{R} \mid 0 \lt y \leq 2 \}$.

    The domain of the image is still $x \in \mathbb{R}$.

    The range of the image is now $\{y \in \mathbb{R} \mid 4 \lt y \leq 6 \}$.

### Translations and Graphing

In general, here is how to sketch the graph of a function by applying horizontal and vertical translations:

<!-- -->

-   Select key points (that are easily identified) and apply the translations to each of these points.

-   Apply the translations to any asymptotes.

    <!-- -->

    -   A horizontal translation changes the location of a vertical asymptote.
    -   A vertical translation changes the location of a horizontal asymptote.

-   Join the points to form the curve.

Note that a horizontal translation can only affect the domain and a vertical translation can only affect the range.

### Example 3

!!! info ""

    The graph of $y=f(x)$ is pictured below. Draw the graph of the image function if $f(x)$ is translated to the left six units and down two units. State the domain and range of both $f(x)$ and the image function.

![The function has line segments between (negative 2, negative 1) and (0,2); (0,2) and (3,2); (3,2) and (6, negative 4)](../../../assets/cemc/introduction-to-functions/136273a6-Example3-1.svg)

??? success "Solution"

    To graph the image function, take each known point on the original function, or pre-image, and move it six units left and two units down.

    ![Now the line segments are between (negative 8, negative 3) and (negative 6,0); (negative 6,0) and (negative 3, 0); (negative 3,0) and (0, negative 6).](../../../assets/cemc/introduction-to-functions/02e8f624-Example3-2.svg)

    The domain of the pre-image, $f(x)$, is $\{x \in \mathbb{R} \mid{-2} \leq x \leq 6\}$.

    The range of the pre-image, $f(x)$ is $\{y \in \mathbb{R} \mid {-4} \leq y \leq 2 \}$.

    The domain of the image, $g(x)$, is $\{ x \in \mathbb{R} \mid{-8} \leq x \leq 0 \}$.

    The range of the image, $g(x)$, is $\{y \in \mathbb{R} \mid {-6} \leq y \leq 0\}$.

    Notice that the domain has also been shifted left by six units and the range has been shifted down two units.

## Translations and Function Notation

### Explore This 1

#### Description

The graphs of $y = f(x)$ and $y = f(x - h) + k$ are displayed.

Looking at the following graphs, consider how the equation and the graph change as a function undergoes translations.

Determine the values of $h$ and $k$.

Note: The original function is shown as a solid blue line, while the transformed function is a dotted red line.

#### Question — Version 1

![The original function is a parabola with points at (negative 2, 4), (negative 1, 1), (0, 0), (1, 1), and (2, 4). The transformed function is a parabola with points at (negative 6, 7), (negative 5, 4), (negative 4, 3), (negative 3, 4), and (negative 2, 7).](../../../assets/cemc/introduction-to-functions/6fff8d4f-ET1-DTT-VersionA.png)

#### Feedback — Version 1

The original function is $y = f(x) = x^2$.

The translated function is $4$ units left and $3$ units up.

The resulting function is

$\begin{aligned} y &= f(x - h) + k \\ &= f(x +4) + 3 \\ &= (x + 4)^2 + 3 \end{aligned}$

Question — Version 2

![The original function is a root function starting at (0, 0) and passing through (1, 1), and (2, 4). The transformed function is a root function starting at (3, negative 2) and passing through (4, negative 1), and (7, 0).](../../../assets/cemc/introduction-to-functions/9b2e0fee-ET1-DTT-VersionB.png)

#### Feedback — Version 2

The original function is $y = f(x) = \sqrt{x}$.

The translated function is $3$ units right and $2$ units down.

The resulting function is

$\begin{aligned} y &= f(x - h) + k \\ &= f(x - 3) - 2 \\ &= \sqrt{x - 3} - 2 \end{aligned}$

Question — Version 3

![The original function is a reciprocal function with a horizontal asymptote at y equals 0 and a vertical asymptote at x equals 0. Points are marked on the function at (negative 2, negative 0.5), (negative 1, negative 1), (negative 0.5, negative 2), (0.5, 2), (1, 1), and (2, 0.5). The transformed function is a reciprocal function with a horizontal asymptote at y equals 5 and a vertical asymptote at x equals 3. Points are marked on the function at (1, 4.5), (2, 3), (2.5, 3), (3.5, 7), (4, 6), and (5, 5.5).](../../../assets/cemc/introduction-to-functions/547b30e1-ET1-DTT-VersionC.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Feedback — Version 3

The original function is $y = f(x) = \dfrac{1}{x}$.

The translated function is $3$ units right and $5$ units up.

The resulting function is

$\begin{aligned} y &= f(x - h) + k \\ &= f(x - 3) +5 \\ &= \dfrac{1}{x -3} + 5 \end{aligned}$

#### Interactive Version

[Translations of Functions](https://www.geogebra.org/m/rnkwdbup)

### Explore This Summary

You may have noticed the following patterns.

For $y=f(x)+k$,

<!-- -->

-   If $k \gt 0$, the graph of $y=f(x)$ is translated up.
-   If $k \lt 0$, the graph of $y=f(x)$ is translated down.

The translation also depends on the size of $k$. For example,

<!-- -->

-   The graph of $y=\sqrt x+1$ is obtained by shifting the graph $y=\sqrt x$ up by $1$ unit.
-   The graph of $y=\dfrac1x-3$ is obtained by shifting the graph of $y=\dfrac1x$ down $3$ units.

For $y=f(x-h)$,

<!-- -->

-   If $h \gt 0$, the graph of $y=f(x)$ is translated right.
-   If $h \lt 0$, the graph of $y=f(x)$ is translated left.

The translation also depends on the size of $h$. For example,

<!-- -->

-   The graph of $y=(x-2)^2$ is obtained by shifting the graph $y=x^2$ right $2$ units.
-   The graph of $y=\dfrac1{x+4}$ is obtained by shifting the graph $y=\dfrac1x$ left $4$ units.

$y=f(x-h)+k$ describes both a horizontal translation and a vertical translation. For example,

<!-- -->

-   $y=\sqrt{x-3}-1$ is obtained by shifting the graph $y=\sqrt x$ right $3$ units and down $1$ unit.

### Translations in Function Notation

Translations can be described using function notation.

!!! info ""

    $y=f(x-h)+k$ represents the function $y=f(x)$ translated horizontally by $h$ units and vertically by $k$ units.

<!-- -->

-   If $h \gt 0$, translate to the right
-   If $h \lt 0$, translate to the left

<!-- -->

-   If $k \gt 0$, translate up
-   If $k \lt 0$, translate down

Note that in this notation, the value of $h$ will appear to have the opposite sign.

For example,

<!-- -->

-   $f(x - 2)$ means that $h = 2$, a positive number.
-   $f(x + 2)$ means that $h = -2$, a negative number.

### Example 4

!!! info ""

    The function $g(x)$ is obtained by translating the function $f(x)$ six units to the left and four units up.

    <!-- -->

    a.  Express the function $g(x)$ in terms of $f(x)$.
    b.  The domain of $f(x)$ is $\{ x \in \mathbb{R} \: | \: 0 \leq x \leq 7 \}$. The range of $f(x)$ is $\{y \in \mathbb{R} \mid {-4} \leq y \leq 1\}$. What are the domain and range of $g(x)$?

#### Solution — Part A

!!! info ""

    Recall

    To represent the translations, we can write $g(x)=f(x-h)+k$.

For these translations, $h=-6$ and $k=4$, as these are the parameters associated with translation $6$ units left and $4$ units up.

Substituting these values,

$\begin{aligned} g(x)=f(x-(-6))+4 \\ g(x)=f(x+6)+4 \end{aligned}$

#### Solution — Part B

This question can be answered directly using the numbers given in the question. But here is a way to visualize the solution.

We can mark off the domain of $f(x)$ on the $x$-axis from $0$ to $7$.

![](../../../assets/cemc/introduction-to-functions/d7e0c455-Example4-1.svg)

We can also indicate the range of $f(x)$ on the $y$-axis from $-4$ to $1$.

![](../../../assets/cemc/introduction-to-functions/79de0733-Example4-2.svg)

These can be thought of as the length and the width of a rectangle.

![](../../../assets/cemc/introduction-to-functions/39131673-Example4-3.svg)

So even though we don't know exactly what $f(x)$ looks like, we know that it is restricted to points somewhere within this rectangle.

![](../../../assets/cemc/introduction-to-functions/e228350e-Example4-4.svg)

To find the domain and range of $g(x)$,

We translate the rectangle $6$ units to left.

![](../../../assets/cemc/introduction-to-functions/5417622b-Example4-5.svg)

Then we translate the rectangle $4$ units up.

![](../../../assets/cemc/introduction-to-functions/9f21509a-Example4-6.svg)

$g(x)$ will be restricted to points within the new rectangle, where $x$ is between $-6$ and $1$ and $y$ is between $0$ and $5$.

Notice that these two new intervals could have been directly obtained from the domain and range of $f(x)$.

The new restrictions on $x$ associated with $g(x)$ can be obtained by reducing each of the endpoints of the domain of $f(x)$ by $6$.

<!-- -->

-   So $0 \leq x \leq 7$ becomes $-6 \leq x \leq 1$.

Increase each of the endpoints of the range by $4$.

<!-- -->

-   So $-4 \leq y \leq 1$ becomes $0 \leq y \leq 5$.

So, the domain of $g(x)$ is $\{ x \in \mathbb{R} \mid {-6} \leq x \leq 1\}$ and the range is $\{ y \in \mathbb{R} \mid 0 \leq y \leq 5\}$.

### Example 5

!!! info ""

    Consider the two functions graphed below. Write ‌$g(x)$ in terms of ‌$f(x)$.

#### ![The function g(x) has line segments between (negative 5, 4) and (negative 3,7); (negative 3,7) and (0,7); (0,7) and (3,1). The function f(x) has line segments between (negative 2,negative 1) and (0,2);(0,2) and (3,2); (3,2) and (6, negative 4)](../../../assets/cemc/introduction-to-functions/c2bb40dc-Example5-1.svg)

??? success "Solution"

    The functions $f(x)$ and $g(x)$ are exactly the same shape, they are just in different locations.

    To write $g(x)$ in terms of $f(x)$, we need to identify the translations that would have to be performed on the graph of $f(x)$ to obtain the graph of $g(x)$.

    If we examine the graph, we can see that the points on the graph of $f(x)$ have been translated $3$ units left and $5$ units up to obtain the graph of $g(x)$.

    ![](../../../assets/cemc/introduction-to-functions/b1d22ee9-Example5-2.svg)

    So in function notation, we can write $g(x)=f(x-h)+k$, with $h=-3$ and $k=5$.

    That is, $g(x)=f(x+3)+5$.

### Check Your Understanding 1

#### Question

The graphs of $y=f(x)$ and $y=g(x)$ are shown below.

![f of x is a square root function starting at the point (0, 0). g of x is a square root function starting at the point (5, negative 2).](../../../assets/cemc/introduction-to-functions/71a7c261-CYU1-DTT.png)

What is the equation of $g(x)$ in terms of $f(x)$?

??? success "Answer"

    $g(x) = f(x - 5) - 2$

    **Feedback**

    To obtain the graph of $g(x)$, the graph of $f(x)$ has been translated $5$ units right and $2$ units down.

    So $g(x)=f(x-h)+k$ with $h=5$ and $k=-2$.

    That is, $g(x) = f(x - 5) - 2$.

### Translation Notation for Different Functions

The notation $y=f(x-h)+k$, which we use to describe translations, looks a bit different depending on the type of function $f(x)$ is.

| Function | Write $y=f(x-h)+k$ as … |
| --- | --- |
| $f(x)=x^2$ | $y=(x-h)^2+k$ |
| $f(x)=\sqrt x$ | $y=\sqrt{x-h}+k$ |
| $f(x)=\dfrac1x$ | $y=\dfrac1{x-h}+k$ |

### Example 6

!!! info ""

    Write the equation of:

    <!-- -->

    a.  $g(x)$, which is obtained by translating the function $f(x)=\sqrt x$ one unit to the right and five units down.
    b.  $h(x)$, which is obtained by translating the function $f(x)=\dfrac1x$ four units to the left and three units up.

#### Solution — Part A

​​​​We can write $g(x)=\sqrt{x-h}+k$, with

<!-- -->

-   $h=1$, and
-   $k=-5$.

Therefore, $g(x)=\sqrt{x-1}-5$.

To check this, we can enter both $f(x)$ and $g(x)$ into a graphing calculator.

![](../../../assets/cemc/introduction-to-functions/47316744-Example6A-1.svg)

Here we can see that both functions are the same shape, but the endpoint of $g(x)$ is $1$ unit to the right and $5$ units below the end point of $f(x)$.

These were the translations we were hoping to achieve.

#### Solution — Part B

Recall in part b), $h(x)$ is obtained by translating the function $f(x)=\dfrac1x$ four units to the left and three units up

Here, we can write $h(x)=\dfrac1{x-h}+k$, with

<!-- -->

-   $h=-4$, and
-   $k=3$.

Therefore, $h(x)=\dfrac1{x+4}+3$.

Again, we can check by graphing both $f(x)$ and $h(x)$ using graphing technology.

![](../../../assets/cemc/introduction-to-functions/fcc09527-Example6B-1.svg)

Here, it's the asymptotes that can help us identify whether or not we've described the correct translations.

The vertical asymptote for $h(x)$ is $4$ units to the left of the vertical asymptote for $f(x)$.

![](../../../assets/cemc/introduction-to-functions/3dd38763-Example6B-2.svg)

The horizontal asymptote for $h(x)$ is $3$ units above the horizontal asymptote for $f(x)$.

![](../../../assets/cemc/introduction-to-functions/8a80cc1c-Example6B-3.svg)

This is what we would expect to see for the given translations

### Check Your Understanding 2

#### Question — Version 1

The function $f(x)=\dfrac{1}{x}$ is translated $6$ units left and $4$ units down to obtain the function $g(x)$. Write an equation for $g(x)$. Remember to include both the left and right sides of the equation.

#### Answer — Version 1

$g(x) = \dfrac{1}{x+6} -4$

#### Feedback — Version 1

$g(x)= \dfrac{1}{x-h} + k$ with $h=-6$ and $k=-4$.

Therefore, $g(x) = \dfrac{1}{x+6} -4$.

#### Question — Version 2

The function $f(x)=x^2$ is translated $3$ units right and $1$ unit up to obtain the function $g(x)$. Write an equation for $g(x)$. Remember to include both the left and right sides of the equation.

#### Answer — Version 2

$g(x) = (x - 3)^2 + 1$

#### Feedback — Version 2

$g(x) = (x - h)^2 + k$ with $h=3$ and $k=1$.

Therefore, $g(x) = (x - 3)^2 + 1$.

#### Question — Version 3

The function $f(x)=\sqrt{x}$ is translated $5$ units left and $4$ units down to obtain the function $g(x)$. Write an equation for $g(x)$. Remember to include both the left and right sides of the equation.

#### Answer — Version 3

$g(x) = \sqrt{x + 5} - 4$

#### Feedback — Version 3

$g(x) = \sqrt{x - h} + k$ with $h=-5$ and $k=-4$.

Therefore, $g(x) = \sqrt{x + 5} - 4$.

### Example 7

!!! info ""

    Describe the transformations that need to be applied to:

    <!-- -->

    a.  $f(x)=\dfrac1x$ to obtain the graph of $y=\dfrac1{x-9}+2$.
    b.  $f(x)=\sqrt x$ to obtain the graph of $y=\sqrt{x+7}-10$.
    c.  $f(x)=x^2$ to obtain the graph of $y=x^2-16x+63$.

#### Solution — Part A

For $f(x)=\dfrac1x$, $y= f(x-h)+k$ is written as $y=\dfrac1{x-h}+k$.

So for $y=\dfrac1{x-9}+2$, this means $h=9$, and $k=2$.

Therefore the graph of $f(x)=\dfrac1x$ needs to be translated right nine units and up two units to obtain the graph of $y=\dfrac1{x-9}+2$.

#### Solution — Part B

For $f(x)=\sqrt x$, $y=f(x-h)+k$ is written as $y=\sqrt{x-h}+k$.

So for $y=\sqrt{x+7}-10$, this means $h=-7$ and $k=-10$.

Therefore the graph of $f(x)=\sqrt x$ needs to be translated left seven units and down ten units to obtain the graph of $y=\sqrt{x+7}-10$.

#### Solution — Part C

For $f(x)=x^2$, $y=f(x-h)+k$ is written as $y=(x-h)^2+k$.

$y=x^2-16x+63$ is not in this form yet. Complete the square to write the quadratic function in vertex form.

$\begin{aligned} y&=x^2-16x+63 \\ y &= x^2-16x+64-64+63 \\ y &= (x-8)^2-64+63 \\ y &= (x-8)^2-1 \end{aligned}$

Now we can see that $h=8$ and $k=-1$.

Therefore, the graph of $f(x)=x^2$ needs to be translated right eight units and down one unit to obtain the graph of $y=x^2-16x+63$.

### Check Your Understanding 3

#### Question — Version 1

Describe all the translations that are applied to $f(x) = \sqrt{x}$ to get the equation of $g(x)$ shown below.

$g(x) = \sqrt{x-1} -10$

#### Answer — Version 1

The equation is in the form $g(x) = \sqrt{x-h} + k$.

Since $h =1$, there is a horizontal translation **right** by $1$ unit.

Since $k =-10$, there is a vertical translation **down** by $10$ units.

#### Question — Version 2

Describe all the translations that are applied to $f(x) = x^2$ to get the equation of $g(x)$ shown below.

$g(x) = (x+9)^2 -5$

#### Answer — Version 2

The equation is in the form $g(x) = (x-h)^2 + k$.

Since $h =-9$, there is a horizontal translation **left** by $9$ units.

Since $k =-5$, there is a vertical translation **down** by $5$ units.

#### Question — Version 3

Describe all the translations that are applied to $f(x) = \dfrac{1}{x}$ to get the equation of $g(x)$ shown below.

$g(x) = \dfrac{1}{x+1} +6$

#### Answer — Version 3

The equation is in the form $g(x) = \dfrac{1}{x-h}+k$.

Since $h =-1$, there is a horizontal translation **left** by $1$ unit.

Since $k =6$, there is a vertical translation **up** by $6$ units.

#### Interactive Version

[Name the Translations](https://www.geogebra.org/m/vzegrrbs)

## Graphing $y=f(x-h) + k$

### Example 8

!!! info ""

    Given the graph of $y=f(x)$, draw the graph of $y=g(x)$ where $g(x)=f(x-3)+7$.

    ![The function has line segments which are between (negative 2, negative 1) and (0,2); (0,2) and (3,2); (3,2) and (6, negative 4)](../../../assets/cemc/introduction-to-functions/455fd7a1-Example8-1.svg)

??? success "Solution"

    Since $g(x)=f(x-3)+7$, we can create the graph of $y=g(x)$ by translating the graph of $y=f(x)$ $3$ units to the right and $7$ units up.

    Perform these translations on each of the four given points and then join them.

    ![Now the line segments are between (1, 6) and (3,9); (3,9) and (6,9); (6,9) and (9,3)](../../../assets/cemc/introduction-to-functions/ef0d68a4-Example8-2.svg)

    The newly drawn graph is the graph of $y=g(x)$, where $g(x)=f(x-3)+7$.

### Example 9

!!! info ""

    Use translations to sketch each function. State the domain and range.

    <!-- -->

    a.  $g(x)=\sqrt{x+6}-2$
    b.  $h(x)=\dfrac1{x-4}+6$

#### Solution — Part A

The function in part a) is a translation of the square root function.

So let's start with the graph of $f(x)=\sqrt x$.

Recall that there is an end point at $(0, 0)$ and other key points at $(1, 1)$, $(4, 2)$, and $(9, 3)$.

![](../../../assets/cemc/introduction-to-functions/ae76905e-Example9A-1.svg)

From the equation for $g(x)$, we can see that we need to translate the points $6$ units to the left and $2$ units down.

So we can graph $g(x)$ by taking the end point of $f(x)$ and shifting it $6$ units to the left and $2$ units down. This new point is the end point of the function of $g(x)$.

![The new point of origin is (negative 6, negative 2).](../../../assets/cemc/introduction-to-functions/34f58817-Example9A-2.svg)

To sketch the rest of the graph, shift each of the other key points on $f(x)$ in the same way.

We get $4$ points that we can join to produce the graph of $g(x)=\sqrt{x+6}-2$.

![The translated function has the point (negative 6, negative 2), (negative 5, negative 1), (negative 2, 0), and (3, 1).](../../../assets/cemc/introduction-to-functions/bf54b778-Example9A-5.svg)

The resulting curve is $g(x)=\sqrt{x+6}-2$.

![The entire function of f of x has been shifted 6 units left and 2 units down to form the function g of x.](../../../assets/cemc/introduction-to-functions/cb54ec17-Example9A-6.svg)

To check that the graph is accurate, verify that the points on the curve satisfy the function $g(x)$.

For example, one point on the curve is $(-5, -1)$.

![The point (negative 5, negative 1) is highlighted on the function of g of x.](../../../assets/cemc/introduction-to-functions/0f3b0ae0-Example9A-8.svg)

If this point is supposed to be on the graph of $g(x)$, when we input $-5$, the output of $g(x)$ should be $-1$.

$\begin{aligned} g(-5) &=\sqrt{-5+6}-2 \\ &=\sqrt{1}-2 \\ &=1-2 \\ &=-1 \end{aligned}$

It turns out the $g(-5) = -1$.

So $(-5, -1)$ lies on the function $g(x)$.

We can take this one check as a positive sign that we drew the correct graph.

Although, it doesn't mean that the rest of the points are correct. If you have time, you can check the other three key points on our sketch in a similar way.

We were also asked to state the domain and range of $g(x)$.

The graph that we've just sketched can help us answer this.

![The function of g of x originates at the point (negative 6, negative 2) and increases as x increases.](../../../assets/cemc/introduction-to-functions/95f64203-Example9A-7.svg)

Let's start with the domain.

If we look at the curve, all of the points have $x$-coordinates greater than or equal to $-6$.

So the domain of $g(x)$ is $\{x \in \mathbb{R} \: |\: x \geq -6\}$.

It's possible that we could have determined this without the graph.

<!-- -->

-   The domain of $f(x) = \sqrt x$ is $\{x \in \mathbb{R} \: |\: x \geq 0\}$.
-   Translating this function $6$ units left gives $x \geq -6$.

So the domain of $g(x)$ is $\{x \in \mathbb{R} \: |\: x \geq -6\}$.

We can discuss the range in a similar way.

![The function of g of x originates at the point (negative 6, negative 2) and increases as x increases.](../../../assets/cemc/introduction-to-functions/95f64203-Example9A-7.svg)

If we look at the graph of $g(x)$, we notice that all of the points have $y$-coordinates greater than or equal to $-2$.

The range of $g(x)$ is $\{y \in \mathbb{R}\: |\: y \geq -2\}$.

Again, there are other ways to determine the range.

<!-- -->

-   The range of $f(x) = \sqrt x$ is $\{y \in \mathbb{R}\: |\: y \geq 0\}$.
-   Translating this function $2$ units down gives $y \geq -2$.

So the range of $g(x)$ is $\{y \in \mathbb{R}\: |\: y \geq -2\}$.

#### Solution — Part B

Recall in part b) we were asked to use translations to sketch $h(x)=\dfrac1{x-4}+6$ and state the domain and range.

This function is a translation of the reciprocal function.

So let's start with the graph of $f(x)=\dfrac1x$.

Recall, that this function has a vertical asymptote at $x = 0$ and a horizontal asymptote at $y = 0$.

![](../../../assets/cemc/introduction-to-functions/773d08dc-Example9B-2.svg)

It also has some key points that we will mark on our sketch.

![Graph of f(x), with the points labelled at (1,1), (2,0.5) and (0.5,2), and at (negative 1, negative 1), (negative 2, negative 0.5), (negative 0.5, negative 2)](../../../assets/cemc/introduction-to-functions/5337cd57-Example9B-3.svg)

From the equation of $h(x)$, we can see that this graph can be obtained by translating the graph of $f(x)$ $4$units to the right and $6$ units up.

Start by translating the vertical asymptote $4$ units to the right. It ends up at $x = 4$.

![](../../../assets/cemc/introduction-to-functions/afbbf5b0-Example9B-4.svg)

Then translate the horizontal asymptote $6$ units up. This asymptote ends up at $y = 6$.

![](../../../assets/cemc/introduction-to-functions/bbd7c604-Example9B-5.svg)

Take each of the key points on each branch of the function and shift them $4$ units to the right and $6$ units up.

![The graph of g of x has the points (5,7), (6,6.5) and (4.5,8), and at (3, 5), (2, 5.5), and (3.5, 4).](../../../assets/cemc/introduction-to-functions/1a28739c-Example9B-6.svg)

If everything has been done correctly, the curve will not touch either of the asymptotes. Now to complete each branch of the function, join the three points and then extend the curve towards the asymptotes.

This is a graph of $h(x) = \dfrac{1}{x - 4} + 6$.

![](../../../assets/cemc/introduction-to-functions/3bced00d-Example9B-7.svg)

This graph can be checked in the same way that we checked part a).

The points on the translated graph should satisfy the function $h(x)$.

Now, let's identify the domain and range of $h(x)$.

Use the graph to identify the domain.

![](../../../assets/cemc/introduction-to-functions/4a990a8b-Example9B-8.svg)

There is a vertical asymptote at $x = 4$. So no points on the curve have an $x$-coordinate of $4$.

![](../../../assets/cemc/introduction-to-functions/c6eeace7-Example9B-9.svg)

Thus, the domain of $h(x)$ is $\{x \in \mathbb{R} \: |\: x \neq 4\}$.

Again, we could have determined this without the graph.

<!-- -->

-   The domain of $f(x) = \dfrac1 x$ is $\{x \in \mathbb{R} \: |\: x \neq 0\}$.
-   Translating this function $4$ units right gives $x \neq 4$.

So, the domain of $h(x)$ is $\{x \in \mathbb{R} \: |\: x \neq 4\}$.

Now let's use a graph of $h(x)$ to find its range.

![](../../../assets/cemc/introduction-to-functions/4a990a8b-Example9B-8.svg)

On the graph, there is a horizontal asymptote at $y=6$, and that the curve never touches this line.

![](../../../assets/cemc/introduction-to-functions/a16891a0-Example9B-10.svg)

So none of the points on the curve have $y$-coordinates of $6$.

Thus, the range of $h(x)=\dfrac1{x-4}+6$ is $\{y\in \mathbb{R} \: |\: y \neq 6\}$.

Again, there are other ways to determine the range.

<!-- -->

-   The range of $f(x) = \dfrac1 x$ is ​$\{y\in \mathbb{R} \: |\: y \neq 0\}$.
-   Translating this function $6$ units up gives $y \neq 6$.

So the range of $h(x)=\dfrac1{x-4}+6$ is $\{y\in \mathbb{R} \: |\: y \neq 6\}$.

### Check Your Understanding 4

#### Question

The graph of $f(x) = \sqrt{x}$ is shown.

![The square root function with the points (0, 0), (1, 1), and (4, 2).](../../../assets/cemc/introduction-to-functions/095153ea-CYU4-DTT-Question.png)

What are the translated points for the function $g(x) = \sqrt{x - 5} - 2$?

??? success "Answer"

    The point $(0, 0)$ is translated to $(5, -2)$.

    The point $(1, 1)$ is translated to $(6, -1)$.

    The point $(4, 2)$ is translated to $(9, 0)$.

    **Feedback**

    Start with the graph of $f(x)$ and translate each point $5$ units right and $2$ units down.

    ![The transformed square root function has the points (5, negative 2), (6, negative 1), and (9, 0).](../../../assets/cemc/introduction-to-functions/82fb54dc-CYU4-DTT-Solution.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Translate the Square Root Function](https://www.geogebra.org/m/cpu2c566)

### Check Your Understanding 5

#### Question

The graph of $f(x) = \dfrac{1}{x}$ is shown.

![The reciprocal function is shown with a horizontal asymptote at y equals 0 and a vertical asymptote at x equals 0. The points (negative 1, negative 1), and (1, 1) are highlighted.](../../../assets/cemc/introduction-to-functions/1ef621be-CYU5-DTT-Question.png)

What are the translated points and asymptotes for the function $g(x) = \dfrac{1}{x - 1} + 4$?

??? success "Answer"

    The point $(-1, -1)$ is translated to $(0, 3)$.

    The point $(1, 1)$ is translated to $(2, 5)$.

    The vertical asymptote $x = 0$ translates $1$ unit right to $x = 1$.

    The horizontal asymptote $y = 0$ translates $4$ units up to $y = 4$.

    **Feedback**

    Start with the graph of $f(x)$ and translate each point $1$ unit right and $4$ units up.

    The vertical asymptote translates $1$ unit right.

    The horizontal asymptote translates $4$ units up.

    ![The transformed reciprocal function has a horizontal asymptote at y equals 4 and a horizontal asymptote at x equals 1. The points (0, 3), and (2, 5) are highlighted on the function.](../../../assets/cemc/introduction-to-functions/d6668eda-CYU5-DTT-Answer.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Translate the Reciprocal Function](https://www.geogebra.org/m/cgfbqnmq)

### Example 10

!!! info ""

    State the domain and range of each function.

    <!-- -->

    a.  $g(x)=(x-8)^2-5$
    b.  $h(x)=\dfrac1{x+1}+9$

#### Solution — Part A

The function $g(x)=(x-8)^2-5$ is obtained by translating the function $f(x)=x^2$ **right by eight units** and **down by five units**.

The domain of $f(x)=x^2$ is $\mathbb{R}$.

A horizontal translation does not change this domain.

So the domain of $g(x)$ is $\mathbb{R}$.

The range of $f(x)=x^2$ is $\{ y \in \mathbb{R} \mid y \geq 0\}$.

Translating $f(x)$ down by five units shifts the range down by five units.

So the range of $g(x)$ is $\{ y \in \mathbb{R} \mid y \geq -5\}$.

#### Solution — Part B

The function $h(x)=\dfrac1{x+1}+9$ is obtained by translating the function $f(x)=\dfrac1x$ **left one unit** and **up nine units**.

The domain of $f(x)=\dfrac1x$ is $\{ x \in \mathbb{R} \mid x \neq 0\}$.

Translating $f(x)$ one unit left shifts the domain one unit left.

So the domain of $h(x)$ is $\{ x \in \mathbb{R} \mid x \neq -1\}$.

The range of $f(x)=\dfrac1x$ is $\{ y \in \mathbb{R} \mid y \neq 0\}$.

Translating $f(x)$ up by nine units shifts the range up by nine units.

So the range of $h(x)$ is $\{ y \in \mathbb{R} \mid y \neq 9\}$.

### Try This Revisited

!!! info ""

    Consider a square with an area of $x$ units<sup>2</sup>. A second square has an area that is $4$ units<sup>2</sup> smaller than the first square.

    **Area: $x$ units<sup>2</sup>**

    ![](../../../assets/cemc/introduction-to-functions/cae9f64c-Squares-1.svg)

    **Area: $4$ units<sup>2</sup> smaller**

    ![](../../../assets/cemc/introduction-to-functions/b7fb9ed1-Squares-2.svg)

    If $f(x)$ represents the side length of the smaller square, draw the graph of $y=f(x)$.

??? success "Solution"

    If the area of the larger square is $x$, the area of the smaller square is $x-4$.

    Then, each side length of the smaller square is $\sqrt{x-4}$.

    So $f(x)=\sqrt{x-4}$.

    To draw the graph of $y=f(x)$, start with the graph of $y=\sqrt x$ and translate the points four units to the right.

    ![](../../../assets/cemc/introduction-to-functions/d03b896d-TryThisRevisited.svg)

    Interpretation: The point $(8, 2)$ is on the graph of $f(x)$. This means that when the area of the **larger** square is $8$ units<sup>2</sup>, each side length of the **smaller** square is $2$ units.

    To think about: What restrictions on the domain and range are necessary, given the context?

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A translation is a type of transformation that changes the location of a function in the plane. The shape and size of the function does not change.

    -   Translations can be represented using function notation:\
        $y=f(x-h)+k$ represents the function $y=f(x)$ translated horizontally by $h$ units and vertically by $k$ units.

        <!-- -->

        -   If $h \gt 0$, translate to the right
        -   If $h \lt 0$, translate to the left
        -   If $k \gt 0$, translate up
        -   If $k \lt 0$, translate down

    -   To sketch the graph of $y=f(x-h)+k$, start with the graph of $f(x)$ and translate points on that function based on the values of $h$ and $k$.

        <!-- -->

        -   Asymptotes, if any, must also be translated.

    -   Here is the notation for translations of common base functions:

        | Base Function | $y=f(x-h)+k$ looks like … |
        | --- | --- |
        | $f(x)=x^2$ | $y=(x-h)^2+k$ |
        | $f(x)=\sqrt x$ | $y=\sqrt{x-h}+k$ |
        | $f(x)=\dfrac1x$ | $y=\dfrac1{x-h}+k$ |

    -   When a function is translated, the domain and range are translated as well.

### Take It With You

Consider the function $g(x)=1-\sqrt{x+3}$.

<!-- -->

a.  How does the graph of $y=g(x)$ compare to the graph of $y=\sqrt{x+3}-1$? Use a graphing calculator to help answer this question.
b.  How could the graph of $f(x)=\sqrt x$ be used to help sketch the graph of $g(x)=1-\sqrt{x+3}$ by hand?

## Explore This 1

### Explore This 1

#### This review item is taken from* Translations and Function Notation.

<div class="applet" style="aspect-ratio: 810 / 640"><iframe src="https://www.geogebra.org/material/iframe/id/rnkwdbup/width/810/height/640/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/rnkwdbup)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/rnkwdbup](https://ggbm.at/rnkwdbup)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Translations and Function Notation.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Translations and Function Notation.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Translations and Function Notation.

<div class="applet" style="aspect-ratio: 680 / 530"><iframe src="https://www.geogebra.org/material/iframe/id/vzegrrbs/width/680/height/530/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/vzegrrbs)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/vzegrrbs](https://ggbm.at/vzegrrbs)</small>

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Graphing $y=f(x-h)+k$.

<div class="applet" style="aspect-ratio: 870 / 520"><iframe src="https://www.geogebra.org/material/iframe/id/cpu2c566/width/870/height/520/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/cpu2c566)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/cpu2c566](https://ggbm.at/cpu2c566)</small>

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Graphing $y=f(x-h)+k$.

<div class="applet" style="aspect-ratio: 870 / 550"><iframe src="https://www.geogebra.org/material/iframe/id/cgfbqnmq/width/870/height/550/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/cgfbqnmq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/cgfbqnmq](https://ggbm.at/cgfbqnmq)</small>

## Exercises

1.  State the transformations that need to be applied to:

    <!-- -->

    a.  $f(x)=\dfrac1x$ to obtain the graph of $g(x)=\dfrac1{x+3}-7$.
    b.  $f(x)=\sqrt x$ to obtain the graph of $g(x)=\sqrt{x-8}+5$
    c.  $f(x)=x^2$ to obtain the graph of $g(x)=(x-5)^2-11$

2.  State the equation of $g(x)$, given that it is obtained by:

    <!-- -->

    a.  translating $f(x)=\dfrac1x$ three units left and four units up
    b.  translating $f(x)=\sqrt x$ five units right and three units down
    c.  translating $f(x)=x^2$ seven units left and five units down

3.  Here is the graph of $y=f(x)$:

    ![For x between negative 3 and 2, y is a parabola opening up with vertex (0, 0) and points (negative 3, 9) and (2, 4). For x between 2 and 5, the function is a horizontal line at y = 4.](../../../assets/cemc/introduction-to-functions/f3d9d577-Q3-1.svg)

    <!-- -->

    a.  State the domain and range of $f(x)$.
    b.  $g(x)=f(x-2)-1$. Draw the graph of $g(x)$.
    c.  State the domain and range of $g(x)$.

4.  Sketch the following functions. Include key points and any asymptotes in your sketch.

    <!-- -->

    a.  $f(x)=\dfrac1{x+3}+4$
    b.  $g(x)=\sqrt{x-5}+3$
    c.  $h(x)=(x+7)^2-5$
    d.  $f(x)=\dfrac1{x-6}-2$
    e.  $g(x)=\sqrt{x+4}-2$

5.  A function $f(x)$ has domain $\{x \in \mathbb{R} \mid -4 \le x \lt 6\}$ and range $\{ y \in \mathbb{R} \mid -2 \lt y \le 11\}$.

    State the domain and range of the following:

    <!-- -->

    a.  $y=f(x)-3$
    b.  $y=f(x+2)$
    c.  $y=f(x-9)+1$

6.  A function $g(x)$ has domain $\{x \in \mathbb{R} \mid -12 \le x \le 0\}$ and range $\{ y \in \mathbb{R} \mid y \ge -6\}$.

    Determine the function of the form $y=g(x-h)+k$ that will have:

    <!-- -->

    a.  Domain $\{x \in \mathbb{R} \mid -12 \le x \le 0\}$ and range $\{ y \in \mathbb{R} \mid y \ge 2\}$
    b.  Domain $\{x \in \mathbb{R} \mid -10 \le x \le 2\}$ and range $\{ y \in \mathbb{R} \mid y \ge -10\}$

7.  Given the quadratic functions $f(x)=-2(x+3)^2+5$ and $g(x)=-2(x-1)^2-4$,

    <!-- -->

    a.  Write $g(x)$ in terms of $f(x)$ (i.e., in the form $g(x)=f(x-h)+k$).
    b.  Write $f(x)$ in terms of $g(x)$ (i.e., in the form $f(x)=g(x-h)+k$).

8.  Determine the transformations that need to be applied to $y=x^2$ to obtain the graph of $y=x^2+3x-1$.

9.  A function $y=h(x)$ is a line segment with endpoints $(-6, 4)$ and $(-3, -2)$. What will be the endpoints of $y=h(x-11)-15$?

10. Write an equation for each function:

    <!-- -->

    a.  ![A rational function with horizontal asymptote y = negative 4, vertical asymptote x = 3, and marked points (1, negative 4.5), (2, negative 5), (2.5, negative 6), (3.5, negative 2), (4, negative 3), and (5, negative 3.5).](../../../assets/cemc/introduction-to-functions/604f4d0e-Q10a.svg)
    b.  ![A square root function starting at (negative 10, 8) with other marked points (negative 9, 9), (negative 6, 10), and (negative 1, 11).](../../../assets/cemc/introduction-to-functions/1a27546f-Q10b.svg)
    c.  The image function after $y=(x+2)^2-3$ has been translated three units left and four units up.

11. Consider the function graphed below:

    ![y is made of three line segments, connecting end points (0, 5) to (2,1), (4, 1), and (5, 2). Point P is marked at (5, 2).](../../../assets/cemc/introduction-to-functions/f1346799-Q11-1.svg)

    <!-- -->

    a.  If the graphed function is $y=f(x-3)+2$, sketch $y=f(x)$.
    b.  Consider the point $P(5,2)$ on the graph. If the graph represents $y=h(x-16)-23$, what are the coordinates of the point on $y=h(x)$ that was translated to $P$?

??? success "Answers"

    1.  <!-- -->

        a.  Translate $3$ units left and $7$ units down
        b.  Translate $8$ units right and $5$ units up
        c.  Translate $5$ units right and $11$ units down

    2.  <!-- -->

        a.  $g(x)=\dfrac1{x+3}+4$
        b.  $g(x)=\sqrt{x-5}-3$
        c.  $g(x)=(x+7)^2-5$

    3.  <!-- -->

        a.  Domain: $\{x \in \mathbb{R} \mid -3 \le x \le 5\}$

            Range: $\{y \in \mathbb{R} \mid 0 \le y \le 9\}$

        b.  ![g of x = f of quantity x minus 2 all minus 1 for x between negative 1 and 4 is a parabola that opens upwards with vertex (2, negative 1) and other point (4, 3). For x between 4 and 7, g of x is a horizontal line, y = 3.](../../../assets/cemc/introduction-to-functions/8b838f48-Q3-2.svg)

        c.  Domain: $\{x \in \mathbb{R} \mid -1 \le x \le 7\}$

            Range: $\{y \in \mathbb{R} \mid -1 \le y \le 8\}$

    4.  <!-- -->

        a.  ![The function f of x = 1 divided by quantity x + 3 all + 4 has horizontal asymptote at y =4 and vertical asymptote at x = negative 3. Points are marked: (negative 5, 3.5), (negative 4, 3), (negative 3.5, 2), (negative 2.5, 6), (negative 2, 5), and (negative 1, 4.5).](../../../assets/cemc/introduction-to-functions/0c7ac6e1-Q4a.svg)
        b.  ![The function g of x = the square root of quantity x minus 5 all + 3 with points marked: (5, 3), (6, 4), (9, 5), and (14, 6).](../../../assets/cemc/introduction-to-functions/83aec5b4-Q4b-1.svg)
        c.  ![A parabola h of x = quantity x + 7 all squared minus 5 with vertex (negative 7, negative 5) and other points (negative 8, negative 4), (negative 9, negative 1), (negative 6, negative 4), and (negative 5, negative 1).](../../../assets/cemc/introduction-to-functions/54637c2c-Q4c.svg)
        d.  ![The function f of x = 1 divided by quantity x minus 6 all minus 4 has horizontal asymptote at y = negative 2 and vertical asymptote at x = 6. Points are marked: (4, negative 2.5), (5, negative 3), (5.5, negative 4), (6.5, 0), (7, negative 1), and (6, negative 1.5).](../../../assets/cemc/introduction-to-functions/cc95aca3-Q4d.svg)
        e.  ![Square root function g of x = the square root of quantity x +4 all minus 2 has points marked (negative 4, negative 2), (negative 3, negative 1), (0, 0), and (5, 1).](../../../assets/cemc/introduction-to-functions/e729188c-Q4e-1.svg)

    5.  <!-- -->

        a.  Domain: $\{x \in \mathbb{R} \mid -4 \le x \lt 6\}$

            Range: $\{ y \in \mathbb{R} \mid -5 \lt y \le 8\}$

        b.  Domain: $\{x \in \mathbb{R} \mid -6 \le x \lt 4\}$

            Range: $\{ y \in \mathbb{R} \mid -2 \lt y \le 11\}$

        c.  Domain: $\{x \in \mathbb{R} \mid 5 \le x \lt 15\}$

            Range: $\{ y \in \mathbb{R} \mid -1 \lt y \le 12\}$

    6.  <!-- -->

        a.  $y=g(x)+8$
        b.  $y=g(x-2)-4$

    7.  <!-- -->

        a.  $g(x)=f(x-4)-9$
        b.  $f(x)=g(x+4)+9$

    8.  Translate $\dfrac32$ (or $1 \dfrac12$) units to the left and $\dfrac{13}4$ (or $3 \dfrac14$) units down

    9.  $(5, -11)$ and $(8, -17)$

    10. <!-- -->

        a.  $y=\dfrac1{x-3}-4$
        b.  $y=\sqrt{x+10}+8$
        c.  $y=(x+5)^2+1$

    11. <!-- -->

        a.  ![y = f of x is a function made up of line segments connecting the following points: (negative 3, 3), (negative 1, negative 1), (1, negative 1), and (2, 0).](../../../assets/cemc/introduction-to-functions/84aab06b-Q11-2.svg)
        b.  $(-11, 25)$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The equation will be of the form $g(x)=\dfrac1{x-h}+k$.

            Translating three units left and four units up means $h=-3$ and $k=4$.

            Therefore, $g(x)=\dfrac1{x+3}+4$.

        b.  The equation will be of the form $g(x)=\sqrt{x-h}+k$.

            Translating five units right and three units down means $h=5$ and $k=-3$.

            Therefore, $g(x)=\sqrt{x-5}-3$.

        c.  The equation will be of the form $g(x)=(x-h)^2+k$.

            Translating seven units left and five units down means $h=-7$ and $k=-5$.

            Therefore, $g(x)=(x+7)^2-5$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  This graph can be sketched by starting with $y=\dfrac1x$, and then translating each of the key points and the asymptotes three units to the left and four units up gives **$f(x)=\dfrac1{x+3}+4$**.

            ![The function y = 1 over x and the function f of x = 1 divided by quantity x + 3 all + 4 has horizontal asymptote at y =4 and vertical asymptote at x = negative 3. Points are marked: (negative 5, 3.5), (negative 4, 3), (negative 3.5, 2), (negative 2.5, 6), (negative 2, 5), and (negative 1, 4.5).](../../../assets/cemc/introduction-to-functions/ed1854bc-Q4aSoln.svg)

        b.  This graph can be sketched by starting with $y=\sqrt x$, and then translating each of the key points five units to the right and three units up gives **$g(x)=\sqrt{x-5}+3$**.

            ![y = square root x and the function g of x = the square root of quantity x minus 5 all + 3 with points marked: (5, 3), (6, 4), (9, 5), and (14, 6).](../../../assets/cemc/introduction-to-functions/0e98d44e-Q4b-2.svg)

        c.  This graph can be sketched by starting with $y=x^2$ and then translating each of the key points seven units to the left and five units down gives **$h(x)=(x+7)^2-5$**.

            ![The original parabola y = x squared and parabola h of x = quantity x + 7 all squared minus 5 with vertex (negative 7, negative 5) and other points (negative 8, negative 4), (negative 9, negative 1), (negative 6, negative 4), and (negative 5, negative 1).](../../../assets/cemc/introduction-to-functions/75a32cc1-Q4cSoln.svg)

        d.  This graph can be sketched by starting with $y=\dfrac1x$, and then translating each of the key points and the asymptotes six units to the right and two units down gives **$f(x)=\dfrac1{x-6}-2$**.

            ![y = 1 over x and the function f of x = 1 divided by quantity x minus 6 all minus 2 has horizontal asymptote at y = negative 2 and vertical asymptote at x = 6. Points are marked: (4, negative 2.5), (5, negative 3), (5.5, negative 4), (6.5, 0), (7, negative 1), and (6, negative 1.5).](../../../assets/cemc/introduction-to-functions/d6ae5e1d-Q4dSoln.svg)

        e.  This graph can be sketched by starting with $y=\sqrt x$, and then translating each of the key points four units to the left and two units down to give **$g(x)=\sqrt{x+4}-2$**.

            ![y = square root x and the square root function g of x = the square root of quantity x +4 all minus 2 has points marked (negative 4, negative 2), (negative 3, negative 1), (0, 0), and (5, 1).](../../../assets/cemc/introduction-to-functions/aa0cc72f-Q4e-2.svg)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The domain is unchanged, so there is no horizontal translation. This means that $h=0$.

            The range has been shifted $8$ units up (from a minimum $y$-value of $-6$ to a minimum $y$-value of $2$).

            So $k=8$.

            Therefore, the function is $y=g(x)+8$.

        b.  The domain has been shifted $2$ units to the right (since both the minimum and maximum $x$-values are $2$ units higher). This means that $h=2$.

            The range has been shifted $4$ units down. So $k=-4$.

            Therefore, the function is $y=g(x-2)-4$.

    7.  There is no solution provided for this question.

    8.  We will be able to identify the transformations if we can write $y=x^2+3x-1$ in the form $y=(x-h)^2+k$.

        This can be done by completing the square:

        $\begin{aligned} y&=x^2+3x-1 \\ y &= x^2+3x+\dfrac94-\dfrac94-1 \\ y &= \left(x+\dfrac32\right)^2-\dfrac{13}4\end{aligned}$

        This equation is now in the form $y=(x-h)^2+k$, with $h=-\dfrac32$ and $k=-\dfrac{13}4$.

        Therefore, $y=x^2$ needs to be translated $\dfrac32$, or $1 \dfrac12$, units to the left and $\dfrac{13}4$, or $3 \dfrac14$, units down to obtain the graph of $y=x^2+3x-1$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  This function is the image of $y=\dfrac1x$ after translations $3$ units to the right and $4$ units down.

            ![The function y = 1 over x with marked points (negative 2, negative 0.5), (negative 1, negative 1), (negative 0.5, negative 2), (0.5, 2), (1, 1), and (2, 1). The axes are asymptotes.](../../../assets/cemc/introduction-to-functions/1c075ca0-Rational-1overX.svg)![A rational function with horizontal asymptote y = negative 4, vertical asymptote x = 3, and marked points (1, negative 4.5), (2, negative 5), (2.5, negative 6), (3.5, negative 2), (4, negative 3), and (5, negative 3.5).](../../../assets/cemc/introduction-to-functions/604f4d0e-Q10a.svg)

            Therefore, the function is $y=\dfrac1{x-3}-4$.

        b.  This function is the image of $y=\sqrt x$ after translations $10$ units to the left and $8$ units up.

            ![](../../../assets/cemc/introduction-to-functions/df355854-SquareRootFunction.svg)![A square root function starting at (negative 10, 8) with other marked points (negative 9, 9), (negative 6, 10), and (negative 1, 11).](../../../assets/cemc/introduction-to-functions/1a27546f-Q10b.svg)

            Therefore, the function is $y=\sqrt{x+10}+8$.

        c.  $y=(x+2)^2-3$ is a quadratic relation with $a=1$ and vertex $(-2, -3)$.

            Translating three units left and four units up will produce another quadratic relation with $a=1$ and vertex $(-5, 1)$.

            Therefore, the function is $y=(x+5)^2+1$.

    11. There is no solution provided for this question.
