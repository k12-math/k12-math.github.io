---
title: "Lesson 4: Transformations of Exponential Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/164/assignments/1262"
course: "Exponential and Trigonometric Functions"
---

# Lesson 4: Transformations of Exponential Functions

## Let's Start Thinking

Phenomena that can be described using exponential functions are very common in nature. However, these descriptions often require us to use transformed exponential functions.

For example, this is the case when describing the velocity of a skydiver in freefall or the voltage across a discharging capacitor.

[:material-image-outline: Figure: A skydiver freefalling. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-04/ET1-04-P1/skydive.jpg){ .figure-link }

<small>Source: Skydiver - Gards/E+/Getty Images</small>

[:material-image-outline: Figure: A capacitor. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-04/ET1-04-P1/capaitor.jpg){ .figure-link }

<small>Source: Capacitor - MatejZ/iStock/Getty Images</small>

In this lesson, we find an equation for an exponential function that has undergone reflection, stretch, and translation transformations so as to describe these types of processes. We also look at how to graph transformed exponential curves by relating it to a basic exponential curve via a sequence of transformations.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine an equation for an exponential function that has undergone reflection, stretch, and translation transformations.
    -   Determine the domain and range of a transformed exponential function.
    -   Graph a transformed exponential curve.

### Try This

Sketch the curve $y = 2 \cdot 3^{-(x-1)}-3$.

## Stretches, Compressions, and Reflections of Exponential Curves

### Modifying the Exponential Function

!!! info ""

    Recall

    The basic form of an exponential function is given by $f(x) = c^x$ where $c \gt 0$ and $c \neq 1$.

You may remember from earlier lessons, that in order to describe certain exponential processes, where the initial value of an exponential function was not equal to $1$, that is, $f(0) \neq 1$, we multiplied an exponential function by a positive constant factor, $a$, to achieve the correct initial value. In other words, we used the following function to give an exponential funtion of the form

$\begin{aligned} g(x) &= af(x) \\ &= a \cdot c^x\end{aligned}$

Graphically, what effect does multiplying an exponential function, $f(x)$, by a positive constant factor have?

What if the constant were negative?

Similarly, what would be the effect of multiplying the *input* to the function by a positive or negative constant factor?

### Explore This 1

#### Description

The graphs $y=f(x)= 2^x$ and $y=af(bx)\ = a \cdot 2^{bx}$ are displayed. Observe how the graph of $y=af(bx)\ = a \cdot 2^{bx}$ changes when the values of $a$ and $b$ change.

Then consider how the graph of an exponential function changes when the inputs and outputs are multiplied by a constant factor?

**Case 1: $a=1$ and $b=1$**

$\begin{aligned} y&=f(x) \\ &=2^x\end{aligned}$

$\begin{aligned} y&=af(bx) \\ &=1 \cdot f(1 \cdot x) \\ &= 2^x \end{aligned}$

![The two graphs are identical.](../../../assets/cemc/exponential-and-trigonometric-functions/670e5dc3-ET1a.png)

**Case 2: $a=-\dfrac{1}{3}$ and $b=4$**

$\begin{aligned} y&=f(x) \\ &=2^x\end{aligned}$

$\begin{aligned} y&=af(bx) \\ &=-\dfrac{1}{3} \cdot f(4 \cdot x) \\ &= -\dfrac{1}{3} \cdot 2^{4x} \end{aligned}$

![The function y equals negative one third times 2 to the exponent 4x is reflected along the x-axis and has a steeper slope than the function y equals 2 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/4f8832ef-ET1b.png)

**Case 3: $a=-\dfrac{1}{3}$ and $b=-\dfrac{1}{2}$**

$\begin{aligned} y&=f(x) \\ &=2^x\end{aligned}$

$\begin{aligned} y&=af(bx) \\ &=-\dfrac{1}{3} \cdot f(-\dfrac{1}{2} \cdot x) \\ &= -\dfrac{1}{3} \cdot 2^{-\frac{1}{2}x} \end{aligned}$

![The function y equals negative one third times 2 to the exponent negative one-half x is reflected along the x-axis and has a flatter slope than the function y equals 2 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/21b533fa-ET1c.png)

**Case 4: $a=3$ and $b=\dfrac{1}{4}$**

$\begin{aligned} y&=f(x) \\ &=2^x\end{aligned}$

$\begin{aligned} y&=af(bx) \\ &=3 \cdot f(\dfrac{1}{4} \cdot x) \\ &= 3 \cdot 2^{\frac{1}{4}x} \end{aligned}$

![The function y equals 3 times 2 to the exponent one-fourth x has a flatter slope and crosses the y axis at 3 instead of at 1 for the function y equals 2 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/b0308f90-ET1d.png)

**Case 5: $a=3$ and $b=-2$**

$\begin{aligned} y&=f(x) \\ &=2^x\end{aligned}$

$\begin{aligned} y&=af(bx) \\ &=3 \cdot f(-2 \cdot x) \\ &= 3 \cdot 2^{-2x} \end{aligned}$

![The function y equals 3 times 2 to the exponent negative 2 x is reflected along the y-axis and has a steeper slope than the function y equals 2 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/96419498-ET1e.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Transformations of Exponential Functions](https://ggbm.at/dtgyphnn)

### Explore This 1 Summary

In this activity, you may have observed that the curve $y = a \cdot 2^{bx}$ is a transformed version of the curve $y = 2^x$.

There were several specific transformations that you may have observed. So let's look at them individually.

You might have seen a graph such as $y=2 \cdot 2^x$ or perhaps $y=\dfrac{1}{2} \cdot 2^x$.

![The graph of y equals 2 to the exponent x is plotted, it crosses the y-axis at 1. The graph y equals 2 times the quantity 2 to the exponent x has a steeper slope and crosses the y-axis at y equals 2. The graph of y equals half times the quantity 2 to the exponent x. The graph of y equals half times the quantity 2 to the exponent x has a flatter slope and crosses the y-axis at y equals one-half.](../../../assets/cemc/exponential-and-trigonometric-functions/4a77d0f5-xt1-summary-vert-stretch-3.svg)

From these graphs, we note that the curve undergoes a **vertical stretch** by a factor equal to the **magnitude of $a$**.

|   |   |
| --- | --- |
| $a \gt 1$ or $a \lt -1$ | vertical stretch |
| $-1 \lt a \lt 1$ | vertical compression |

Here are some other transformations of $y = 2^x$ that you may have observed, $y=2^{2x}$ or $y=2^{\frac{1}{2}x}$.

![The graph of y equals 2 to the exponent x is plotted, it crosses the y-axis at 1. The graph of y equals 2 to the quantity 2x has a steeper slope and also crosses the y-axis at y equals 1. The graph of y equals 2 to the quantity half times x has flatter slope and crosses the y-axis at y equals 1 as well.](../../../assets/cemc/exponential-and-trigonometric-functions/87147c7f-xt1-summary-horiz-stretch-3.svg)

Similar to the case of vertical stretches, but with one important distinction, the constant $b$ gives rise to **horizontal stretches**. The important distinction is that the magnitude of the horizontal stretch is equal to the **reciprocal of the magnitude of $b$.**

|   |   |
| --- | --- |
| $b \gt 1$ or $b \lt -1$ | horizontal compression |
| $-1 \lt b \lt 1$ | horizontal stretch |

These inequality statements can be written more concisely using absolute value notation.

!!! info ""

    Did You Know?

    The absolute value of a number $a$ is denoted $\vert a \vert$ and is equal to the number without the sign. It follows that

    $a \gt 1$ or $a \lt -1$ is equivalent to $\vert a \vert \gt 1$

    This allows us to identify vertical stretches and compressions with

    |   |   |
    | --- | --- |
    | $\vert a \vert \gt 1$ | vertical stretch |
    | $\vert a \vert \lt 1$ | vertical compression |

    and horizontal stretches and compressions with

    |   |   |
    | --- | --- |
    | $\vert b \vert \gt 1$ | horizontal compression |
    | $\vert b \vert \lt 1$ | horizontal stretch |

In this activity, you may have observed that the curve $y = a \cdot 2^{bx}$ is a transformed version of $y = 2^x$. If you set the constants $a$ or $b$ to be negative, then you should have also noticed reflection transformations. In particular, we have the following:

<!-- -->

-   The curve is reflected in the $x$-axis if $a$ is negative.
-   The curve is reflected in the $y$-axis if $b$ is negative.
-   When both $a$ and $b$ are negative, the curve is reflected in both axes.

Graphically, we can show these findings as follows:

&lt;$a \lt 0$, $b \gt 0$

reflected in the $x$-axis

![For example, y equals negative 2 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/a6f4e37f-xt1-summary-reflect-1.svg)

$a \gt 0$, $b \lt 0$

reflected in the $y$-axis

![For example, y equals 2 to the exponent negative x.](../../../assets/cemc/exponential-and-trigonometric-functions/9f9454ec-xt1-summary-reflect-2.svg)

$a \lt 0$, $b \lt 0$

reflected in both axes

![For example, y equals negative 2 to the exponent negative x.](../../../assets/cemc/exponential-and-trigonometric-functions/b18d53fe-xt1-summary-reflect-3.svg)

Let's look at a few examples involving these stretch and reflection transformations.

### Example 1

!!! info ""

    Let $f(x) = 3^x$. Find an equation for each of the following functions and then graph it alongside $y = f(x)$.

    <!-- -->

    a.  $g(x) = 2 f(x)$
    b.  $h(x) = f(2x)$
    c.  $j(x) =f(-x)$
    d.  $k(x) = -f(x)$

#### Solution — Part A

For $g(x) = 2 f(x)$, we obtain an equation for $g(x)$ by multiplying $f(x) = 3^x$ by a factor of two

$$
g(x) = 2 f(x) = 2 \cdot 3^x
$$

In order to graph the curve $y=g(x)$, let's first create a table of values to graph $y= 3^x$.

| $x$ | $y = 3^x$ |
| --- | --- |
| $-1$ | $\dfrac{1}{3}$ |
| $0$ | $1$ |
| $1$ | $3$ |
| $2$ | $9$ |

Plotting these points and joining them in a smooth curve will give us this graph.

![](../../../assets/cemc/exponential-and-trigonometric-functions/19ae0d02-ex1a-2.svg)

Next, let's apply a factor of two vertical stretch to each point on $y= 3^x$ to obtain the graph of $y=g(x)$.

For example, the point $(1,3)$ on $y= 3^x$ is sent to the point $(1,6)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/04aa9ce6-ex1a-3.svg)

We continue this process for a few more points.

![The points (-1, 1 over 3), (0,1), and (2,9), move to points (-1, 2 over 3), (0,2), and (2, 18).](../../../assets/cemc/exponential-and-trigonometric-functions/b1dda952-ex1a-4.svg)

Then we draw a smooth curve through the points, and we now have the graph of $y=g(x)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/3915de55-ex1a-5.svg)

#### Solution — Part B

Recall part b): Find an equation for $h(x) = f(2x)$ and then graph it alongside $y = f(x)= 3^x$.

The function $h(x)$ is obtained by inputting $2x$ into $f(x)$. This gives

$$
h(x) = f(2x) = 3^{2x}
$$

In order to graph $y=h(x)$, we again start with the graph of $y= 3^x$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/9afa9ae6-ex1b-1.svg)

We then apply a factor of two horizontal compression to each point on $y = 3^x$ to obtain the graph of $y = h(x)$.

For example, the point $(2,9)$ on $y = 3^x$ is sent to the point $(1,9)$ by a factor of two horizontal compression.

![](../../../assets/cemc/exponential-and-trigonometric-functions/4e77d45d-ex1b-2.svg)

And the point $(1, 3)$ on $y = 3^x$ is sent to the point $\left(\dfrac{1}{2},3\right)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/20516f53-ex1b-3.svg)

Drawing a curve through the new points, we obtain the graph of $y=h(x)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/0a8c90dc-ex1b-4.svg)

#### Solution — Part C

Recall part c): Find an equation for $j(x) =f(-x)$ and then graph it alongside $y = f(x)= 3^x$.

The function $j(x)$ is obtained by inputting $-x$ into $f(x)$. This gives

$$
j(x) = f(-x) = 3^{-x}
$$

In order to graph $y=j(x)$, we apply a reflection in the $y$-axis to each point on $y = 3^x$ to obtain the graph of $y = j(x)$.

![The graph of y equals 3 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/965d36fa-ex1c-1.svg)

For example, the point $(1,3)$ on $y = 3^x$ is sent to the point $(-1,3)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/7945b2b8-ex1c-2.svg)

Reflecting another point across the $y$-axis, we can begin to sketch in the new curve.

![The point (2,9) is sent the point (-2,9).](../../../assets/cemc/exponential-and-trigonometric-functions/83769b83-ex1c-3.svg)

Repeating this process, we ultimately obtain the graph of $y=j(x)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/a9114316-ex1c-4.svg)

#### Solution — Part D

Recall part d): Find an equation for $k(x) = -f(x)$ and then graph it alongside $y = f(x)= 3^x$.

The equation of the function $k(x)$ is obtained by multiplying $f(x)=3^x$ by $-1$. This gives

$$
k(x) = -f(x) = -3^{x}
$$

In order to graph $y=k(x)$, we apply a reflection in the $x$-axis to each point on $y = 3^x$ to obtain the graph of $y = k(x)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/ac234165-ex1d-1.svg)

For example, the point $(1,3)$ on $y = 3^x$ is sent to the point $(1,-3)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/abd15503-ex1d-2.svg)

Reflect another point across the $x$-axis.

![The point (2,9) is sent to the point (2,-9).](../../../assets/cemc/exponential-and-trigonometric-functions/a44da489-ex1d-3.svg)

Sketch in the curve to obtain the graph of $y=k(x)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/fbdc4e84-ex1d-4.svg)

### Check Your Understanding 1

#### Question — Version 1

The graph of $y=3^x$ is shown below. Apply stretches and reflections as needed to produce the graph of $y=-2\cdot3^{\frac{1}{2}x}$.

![The graph of y equals 3 to the x has points at (-1, 1 over 3), (0,1), (1,3), and (2,9).](../../../assets/cemc/exponential-and-trigonometric-functions/600a6ee1-CYU1_1a.png)

#### Answer — Version 1

![The graph of y equals negatve 2 times 3 to the exponent one-half x has points at (-2, -2 over 3), (0,-2), (2,-6), and (4,-18).](../../../assets/cemc/exponential-and-trigonometric-functions/e3a7d7ce-CYU1_1b.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Feedback — Version 1

In order to transform $y=3^x$ into $y=-2\cdot3^{\frac{1}{2}x}$, we must apply the following transformations:

<!-- -->

-   A vertical stretch by a factor of $2$.
-   A horizontal stretch by a factor of $2$.
-   A reflection in the $x$-axis.

#### Question — Version 2

The graph of $y=4^x$ is shown below. Apply stretches and reflections as needed to produce the graph of $y=\frac{1}{3} \cdot 4^{-4x}$.

![The graph of y equals 4 to the x has points at (-1, 1 over 4), (0,1), (1,4), and (2,16).](../../../assets/cemc/exponential-and-trigonometric-functions/459f02c7-CYU1_2a.png)

#### Answer — Version 2

![The graph of y equals one-third times 4 to the exponent negative 4 has points at (1/4,1/12), (0,1/3), and (-1/4, 4/3).](../../../assets/cemc/exponential-and-trigonometric-functions/ebcadda9-CYU1_2b.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Feedback — Version 2

In order to transform $y=4^x$ into $y=\frac{1}{3} \cdot 4^{-4x}$, we must apply the following transformations:

<!-- -->

-   A vertical stretch by a factor of $\dfrac{1}{3}$.
-   A horizontal stretch by a factor of $\dfrac{1}{4}$.
-   A reflection in the $y$-axis.

#### Interactive Version

[Stretches and Reflections of Exponential Functions](https://ggbm.at/fhnupbec)

### Example 2

!!! info ""

    Let $y=g(x)$ be the curve obtained by applying a horizontal stretch of magnitude $2$ and a reflection in the $x$-axis to the curve $y = f(x) = 4^x$. Determine an equation for $g(x)$.

??? success "Solution"

    A horizontal stretch by a factor of $2$ in the graph of a function is accomplished by multiplying the input by a factor of $\dfrac{1}{2}$.

    $$
    x \rightarrow \frac{1}{2}x
    $$

    A reflection in the $x$-axis is accomplished by negating the output.

    $$
    f(x) \rightarrow -f(x)
    $$

    These transformations can be combined as follows:

    $$
    f(x) \rightarrow -f\left(\frac{1}{2} x\right)
    $$

    Therefore, the function $g(x)$ is given by

    $$
    g(x) = -f\left(\frac{1}{2} x\right) = - 4^{\frac{x}{2}}
    $$

### Check Your Understanding 2

#### Question — Version 1

Let $f(x)=6^x$ and let $y=g(x)$ be the curve obtained by applying the following transformations to $y=f(x)$:

<!-- -->

-   A vertical stretch by a factor of $4$.
-   A horizontal stretch by a factor of $\dfrac{1}{3}$.

Determine an equation for $g(x)$.

#### Answer — Version 1

$g(x)=4(5)^{3x}$

#### Feedback — Version 1

A vertical stretch by a factor of $4$ is accomplished by the transformation

$f(x) \rightarrow 4f(x)$

A horizontal stretch by a factor of $\frac{1}{3}$ is accomplished by the transformation

$x \rightarrow 3x$

These transformations can be combined as follows:

$f(x) \rightarrow 4f(3x)$

Therefore, the function $g(x)$ is given by

$g(x)=4(5)^{3x}$

#### Question — Version 2

Let $f(x)=5^x$ and let $y=g(x)$ be the curve obtained by applying the following transformations to $y=f(x)$:

<!-- -->

-   A reflection in the $x$-axis.
-   A reflection in the $y$-axis.
-   A vertical stretch by a factor of $\dfrac{1}{2}$.
-   A horizontal stretch by a factor of $4$.

Determine an equation for $g(x)$.

#### Answer — Version 2

$g(x)=-\dfrac{1}{2}(5)^{\frac{x}{4}}$

#### Feedback — Version 2

A reflection in the $x$-axis is accomplished by the transformation

$f(x) \rightarrow -f(x)$

A reflection in the $y$-axis is accomplished by the transformation

$f(x) \rightarrow f(-x)$

A vertical stretch by a factor of $\frac{1}{2}$ is accomplished by the transformation

$f(x) \rightarrow \dfrac{1}{2}f(x)$

A horizontal stretch by a factor of $4$ is accomplished by the transformation

$x \rightarrow \dfrac{x}{4}$

These transformations can be combined as follows:

$f(x) \rightarrow -\dfrac{1}{2}f\left(-\dfrac{x}{4}\right)$

Therefore, the function $g(x)$ is given by

$g(x)=-\dfrac{1}{2}(5)^{\frac{x}{4}}$

## Translations of Exponential Curves

### Translations

Stretches and reflections are types of transformations that we have seen applied in previous lessons. The other common type of transformation that we have seen previously are translations.

!!! info ""

    Recall

    The curve $y = f(x - h) + k$ will be translated $h$ units horizontally and $k$ units vertically.

    <!-- -->

    -   The horizontal translation is to the right if $h \gt 0$ and to the left if $h \lt 0$.
    -   The vertical translation is up if $k \gt 0$ and down if $k \lt 0$.

Let's look at translations in the context of exponential functions.

### Example 3

!!! info ""

    Let $f(x) = 2^x$. Find an equation for each function below and then graph it alongside $y = f(x)$.

    <!-- -->

    a.  $g(x) = f(x+1)$
    b.  $j(x) = f(x) + 1$

#### Solution — Part A

The function is given by

$$
\begin{align*} g(x) &= f(x+1) \\&= 2^{x+1} \end{align*}
$$

We observe that this is a leftward translation by noting that

$$
\begin{align*}g(x) &= f(x+1) \\&= f(x - (-1))\end{align*}
$$

Therefore, we can plot the curve $y = g(x)$ by applying a horizontal translation of one unit to the left to the points on the curve $y = f(x)$.

| Point on $y = f(x) = 2^x$ | Translated point on $y = g(x)=2^{x+1}$ |
| --- | --- |
| $\left(-1,\dfrac{1}{2}\right)$ | $\left(-2,\dfrac{1}{2}\right)$ |
| $(0,1)$ | $(-1,1)$ |
| $(1,2)$ | $(0,2)$ |
| $(2,4)$ | $(1,4)$ |

![](../../../assets/cemc/exponential-and-trigonometric-functions/79e8c031-ex3-1.svg)

#### Solution — Part B

The function is given by

$$
\begin{align*}j(x) &= f(x) + 1 \\&= 2^x +1\end{align*}
$$

Observe that $y = j(x)$ is a vertical translation of $y = f(x)$ by one unit up.

| Point on $y = f(x) = 2^x$ | Translated point on $y = j(x)=2^x+1$ |
| --- | --- |
| $\left(-1,\dfrac{1}{2}\right)$ | $\left(-1,\dfrac{3}{2}\right)$ |
| $(0,1)$ | $(0,2)$ |
| $(1,2)$ | $(1,3)$ |
| $(2,4)$ | $(2,5)$ |

![](../../../assets/cemc/exponential-and-trigonometric-functions/8ed1a88a-ex3-2.svg)

### Check Your Understanding 3

#### Question — Version 1

The graph of $y=4^x$ is shown below. Apply vertical and horizontal translations as needed to produce the graph $y=4^{x-2}+2$.

![The graph of y equals 4 to the x has points at (-1, 1 over 4), (0,1), and (1,4).](../../../assets/cemc/exponential-and-trigonometric-functions/526db248-CYU3_1a.png)

#### Answer — Version 1

![The graph of y equals 4 to the exponent x minus 2 plus 2 has points at (1,2.25), (2,3), and (3,6).](../../../assets/cemc/exponential-and-trigonometric-functions/d8321936-CYU3_1b.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Feedback — Version 1

In order to transform $y=4^x$ into $y=4^{x-2}+2$, we must apply a horizontal translation of $2$ unit to the right, and a vertical translation of $2$ units up.

#### Question — Version 2

The graph of $y=\left( \frac{1}{4} \right)^x$ is shown below. Apply stretches and reflections as needed to produce the graph of $y=\left( \frac{1}{4} \right)^{x+4} -4$.

![The graph of y equals 1 over 4 to the x has points at (-1,4), (0,1), and (1,1/4).](../../../assets/cemc/exponential-and-trigonometric-functions/da9e9b60-CYU3_2a.png)

#### Answer — Version 2

![The graph of y equals 1 over 4 to the x plus 5 all minus 5 has points at (-5,0), (-4,-3), and (-3,-3,75).](../../../assets/cemc/exponential-and-trigonometric-functions/aab6b6a9-CYU3_2b.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Feedback — Version 2

In order to transform $y=\left( \frac{1}{4} \right)^x$ into $y=\left( \frac{1}{4} \right)^{x+4} -4$, we must apply a horiztonal translation of $4$ units to the left, and a vertical translation of $4$ units down.

#### Interactive Version

[Horizontal and Vertical Translations of Exponential Functions](https://ggbm.at/vxuqnz8b)

### Domain and Range of Transformed Exponential Curves

!!! info ""

    Recall

    For an exponential function of the form $f(x) = c^x$, the unrestricted domain includes all real numbers and the corresponding range includes all positive real numbers.

With all of the transformations that we have seen in this lesson so far — that is, stretches (and compressions), reflections, and translations — the domain is unaffected.

!!! info ""

    For an exponential function of the form $f(x) = c^x$ with an unrestricted domain (i.e., $x \in \mathbb{R}$), the domain is unaffected by stretches, reflections, and translations.

The same statement does not apply to the range of an exponential function.

!!! info ""

    The range of an exponential curve is affected by two types of transformations:

    <!-- -->

    -   a reflection in the $x$-axis or
    -   a vertical translation.

In the case of a reflection across the $x$-axis, the range of the transformed curve would be $\{y \in \mathbb{R} \vert y \lt 0\}$.

![Two functions y equals c to the exponent x and y equals negative c to the exponent x are plotted. The second function is a reflection of the first.](../../../assets/cemc/exponential-and-trigonometric-functions/f3814159-domain-range-1.svg)

In the case of a vertical translation by $k$ units, the range becomes $\{y \in \mathbb{R} \vert y \gt k\}$.

![Two functions y equals c to the exponent x and y equals c to the exponent x plus k are plotted.There is an asymptote at y equals k.](../../../assets/cemc/exponential-and-trigonometric-functions/93bc64c8-domain-range-2.svg)

A helpful trick for determining the range of an exponential curve is to first locate the horizontal asymptote after the transformation has been applied and use that as a reference line.

### Example 4

!!! info ""

    Let $f(x) = \left(\dfrac{1}{2}\right)^x$ and let $y=g(x)$ be the curve obtained by applying a horizontal translation of $3$ units to the right and a vertical translation of $2$ units down to $y=f(x)$.

    <!-- -->

    a.  Determine an equation for $g(x)$.
    b.  Graph $y = g(x)$ and state the domain and range of this curve.

#### Solution — Part A

A horizontal translation of $3$ units to the right is given by the transformation

$$
f(x) \rightarrow f(x - 3)
$$

A vertical translation of $2$ units down is given by the transformation

$$
f(x) \rightarrow f(x) - 2
$$

These transformations can be combined as follows:

$$
f(x) \rightarrow f\left( x -3\right) -2
$$

Therefore, the function $g(x)$ is given by

$$
\begin{align*}g(x)& = f\left( x -3\right) -2 \\&= \left(\frac{1}{2}\right)^{x-3} -2\end{align*}
$$

#### Solution — Part B

In order to graph $y = g(x)$, we will first locate some reference points on the curve $y = f(x)$ and then use these points to plot $y = f(x)$. Next, we will translate these reference points $3$ units to the right and $2$ units down to get the corresponding points on the transformed curve $y = g(x)$.

| Point on $y = f(x) = \left(\dfrac{1}{2}\right)^x$ | Translated point on $y = g(x)=\left(\dfrac{1}{2}\right)^{x-3} -2$ |
| --- | --- |
| $(-2,4)$ | $(1,2)$ |
| $(-1,2)$ | $(2,0)$ |
| $(0,1)$ | $(3,-1)$ |
| $\left(1,\dfrac{1}{2}\right)$ | $\left(4,-\dfrac{3}{2}\right)$ |

We also note that the horizontal asymptote of the original curve, $y = 0$, is translated $2$ units down to give $y = -2$ as a horizontal asymptote of the transformed curve $y = g(x)$.

![Recall there is a horizontal translation 3 units right and a vertical translation 2 units down.](../../../assets/cemc/exponential-and-trigonometric-functions/60269999-ex4.svg)

The domain of $g(x)$ remains $\{x \in \mathbb{R}\}$.

The range of $y=g(x)$ is all values above the new horizontal asymptote; that is, $\{y \in \mathbb{R} \vert y \gt -2\}$.

### Check Your Understanding 4

#### Question — Version 1

Let $f(x)=\left( \dfrac{1}{3} \right) ^x$ and let $y=g(x)$ be the curve obtained by applying a horizontal translation of $4$ units to the right and a vertical translation of $4$ units down to $y=f(x)$.

Determine an equation for $g(x)$ and state the range of $y=g(x)$.

#### Answer — Version 1

$g(x)= \left(\dfrac{1}{3} \right)^{x-4} -4$

Range is $\{y \in \mathbb{R} | y \gt -4 \}$

#### Feedback — Version 1

For a horizontal translation of $4$ units to the right and $4$ units down:

$g(x) = f(x-4)-4 = \left(\dfrac{1}{3} \right)^{x-4} -4$

Since the curve is translated $4$ units down, it will have a horizontal asymptote at $y=-4$. Therefore, the range of $y=g(x)$ is $\{y \in \mathbb{R} | y \gt -4 \}$.

#### Question — Version 2

Let $f(x)=4^x$ and let $y=g(x)$ be the curve obtained by applying a horizontal translation of $5$ units to the left and a vertical translation of $2$ units up to $y=f(x)$.

Determine an equation for $g(x)$ and state the range of $y=g(x)$.

#### Answer — Version 2

$g(x)=4^{x+5}+2$

Range is $\{y \in \mathbb{R} | y \gt 2 \}$

#### Feedback — Version 2

For a horizontal translation of $5$ units to the left and $2$ units up:

$g(x)=f(x+5)+2 = 4^{x+5}+2$

Since the curve is translated $2$ units up, it will have a horizontal asymptote at $y=2$. Therefore, the range of $y=g(x)$ is $\{y \in \mathbb{R} | y \gt 2 \}$.

## Combining Stretches, Reflections, and Translations for Exponential Curves

### Combining Stretches, Reflections, and Translations

!!! info ""

    Recall

    The general equation for a transformation of the curve $y = f(x)$ is

    $y = a f(b(x-h)) + k$

    |   |   |
    | --- | --- |
    | $a$ | Vertical stretch (or compression) and reflection in $x$-axis |
    | $b$ | Horizontal stretch (or compression) and reflection in $y$-axis |
    | $h$ | Horizontal translation |
    | $k$ | Vertical translation |

Applied to an exponential curve of the form $y = c^x$, this gives us the following expression for a transformed exponential curve.

$$
y = a \cdot c^{b(x-h)} + k
$$

### Example 5

!!! info ""

    Let $f(x) = \left(\dfrac{1}{3}\right)^x$. Identify a set of transformations that could be applied to $y = f(x)$ to produce the curve $y = g(x) = - \left(\dfrac{1}{3}\right)^{2x+10}+4$.

??? success "Solution"

    The general equation for a transformed version of an exponential curve with base, $c$, equal to $\dfrac{1}{3}$ is

    $$
    y = a \cdot \left(\frac{1}{3} \right)^{b(x-h)} + k
    $$

    Rewriting $y=g(x)$ in this form by factoring the exponent appropriately gives

    $$
    y =g(x) = - \left(\frac{1}{3}\right)^{2(x-(-5))}+4
    $$

    Comparing this to the general equation, we deduce the following:

    |   |   |
    | --- | --- |
    | $a = -1$ | Reflection in $x$-axis |
    | $b = 2$ | Horizontal compression by a factor of $2$ |
    | $h = -5$ | Horizontal translation by $5$ units left |
    | $k = 4$ | Vertical translation by $4$ units up |

### Check Your Understanding 5

#### Question — Version 1

Select and describe all of the translations that are applied to $f(x)=\left( \dfrac{1}{4} \right)^x$ to obtain the function

$y=-\left( \dfrac{1}{4}\right)^{\frac{1}{4}(x-7)}-3$

<!-- -->

a.  Reflection in the $y$-axis
b.  Horizontal stretch or compression and if so, by what factor?
c.  Horizontal translation and if so, in what direction and by how many units?
d.  Reflection in the $x$-axis
e.  Vertical stretch or compression and if so, by what factor?
f.  Vertical translation and if so, in what direction and by how many units?

#### Answer — Version 1

<!-- -->

b.  Horizontal stretch by a factor of $4$
c.  Horizontal translation right by $7$ units
d.  Reflection in the $x$-axis

<!-- -->

f.  Vertical translation down by $3$ units

#### Feedback — Version 1

The function can be written as $y=-f(\frac{1}{4}(x-7))-3$ which is in the form $y=af(b(x-h))+k$.

Since $a \lt 0$, there **is** a reflection in the $x$-axis.

Since $b \gt 0$, there **is no** reflection in the $y$-axis.

Since $|a|=1$, there is **no** vertical stretch or compression.

Since $|b|=\dfrac{1}{4}$, there is a horizontal **stretch** by factor of $4$.

Since $h=7$, there is a translation **right** by $7$ units.

Since $k=-3$, there is a translation **down** by $3$ units.

#### Question — Version 2

Select and describe all of the translations that are applied to $f(x)=(5)^x$ to obtain the function

$y=3(5)^{-(x+4)}-6$

<!-- -->

a.  Reflection in the $y$-axis
b.  Horizontal stretch or compression and if so, by what factor?
c.  Horizontal translation and if so, in what direction and by how many units?
d.  Reflection in the $x$-axis
e.  Vertical stretch or compression and if so, by what factor?
f.  Vertical translation and if so, in what direction and by how many units?

#### Answer — Version 2

<!-- -->

a.  Reflection in the $y$-axis

<!-- -->

c.  Horizontal translation left by $4$ units

<!-- -->

e.  Vertical stretch by a factor of $3$
f.  Vertical translation down by $6$ units

#### Feedback — Version 2

The function can be written as $y=3(f(-(x+4))-6$ which is in the form $y=af(b(x-h))+k$.

Since $a \gt 0$, there **is no** reflection in the $x$-axis.

Since $b \lt 0$, there **is** a reflection in the $y$-axis.

Since $|a|=3$, there is a vertical **stretch** by factor of $3$.

Since $|b|=1$, there is **no** horizontal stretch or compression.

Since $h=-4$, there is a translation **left** by $4$ units.

Since $k=-6$, there is a translation **down** by $6$ units.

#### Interactive Version

[Transformations of Exponential Functions](https://ggbm.at/qpsyy9yq)

### Graphing Transformed Exponential Curves

Any exponential curve of the form

$$
y =a \cdot c^{b(x-h)}+k
$$

can be viewed as a transformation of the basic exponential curve $y =c^x$.

!!! info ""

    This means that we can graph any exponential curve by first graphing an exponential curve with the same base in the basic form (i.e., $y = c^x$), and then applying transformations in sequence.

Remember, in order to ensure that transformations are applied to the graph of $y =c^x$ in an order which correctly produces the graph of the transformed exponential curve given above, we must always use the following order:

<!-- -->

1.  Apply stretches, compressions, and reflections.
2.  Apply translations.

Let's use this approach for graphing transformed exponential curves to solve our Try This problem.

### Try This Revisited

!!! info ""

    Sketch the curve $y = 2 \cdot 3^{-(x-1)}-3$ .

??? success "Solution"

    Observe that this curve can be viewed as a transformation of $y = 3^x$. The general equation for a transformed exponential curve with base $3$ is given by

    $$
    y = a \cdot 3^{b (x-h)}+k
    $$

    Comparing this to the given equation, $y = 2 \cdot 3^{-(x-1)}-3$, we have

    |   |   |
    | --- | --- |
    | $a$ | $2$ |
    | $b$ | $-1$ |
    | $h$ | $1$ |
    | $k$ | $-3$ |

    These transformation parameter values correspond to the following transformations:

    <!-- -->

    1.  A vertical stretch by a factor of $2$ when $a=2$.
    2.  A reflection in the $y$-axis when $b=-1$.
    3.  A horizontal shift by $1$ unit to the right when $h=1$.
    4.  A vertical shift by $3$ units down when $k=-3$.

    Let's apply these one by one to the curve $y = 3^x$, keeping in mind that all stretches and reflections must be applied before any translations.

    ![The graph of y equals 3 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/3ad30503-ttr-1.svg)

    Apply the following transformations to $y = 3^x$:

    <!-- -->

    1.  Stretch vertically by a factor of $2$.

        ![This gives y equals 2 times the quantity 3 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/fa6e21a3-ttr-2.svg)

    2.  Reflect in the $y$-axis.

        ![This gives y equals 2 times the quantity 3 to the exponent negative x.](../../../assets/cemc/exponential-and-trigonometric-functions/6c1e0baa-ttr-3.svg)

        Lastly, we apply our translations.

    3.  Shift $1$ unit to the right.

        ![This gives y equals 2 times the quantity 3 to the exponent negative quantity x minus 1.](../../../assets/cemc/exponential-and-trigonometric-functions/2eb0a935-ttr-4.svg)

    4.  Shift $3$ units down.

        ![This gives y equals 2 times the quantity 3 to the exponent negative quantity x minus 1 then minus 3.](../../../assets/cemc/exponential-and-trigonometric-functions/f1d2b33b-ttr-5.svg)

    After applying the transformations to $y = 3^x$, we have a graph of the curve $y = 2 \cdot 3^{-(x-1)}-3$. Note that this curve has a horizontal asymptote at $y=-3$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/f0edffde-ttr-6.svg)

### Check Your Understanding 6

#### Question — Version 1

Consider the graph of $f(x)=2^x$.

![Graph of 2 to the exponent x with points at (-1,1/2), (0,1), (1,2), and (2,4).](../../../assets/cemc/exponential-and-trigonometric-functions/9f6168e4-CYU6_1.png)

Which of the following four graphs is of $y=-\dfrac{1}{4} \cdot 2^{x-5} +4$?

<!-- -->

a.  Graph A\
    ![Graph A appears to be a horizontal line that crosses the y-axis at y equals 4 and increases exponentially starting at around x equals 5.](../../../assets/cemc/exponential-and-trigonometric-functions/d126d3bf-CYU6_1a.png)
b.  Graph B\
    ![Graph B appears to be a horizontal line that crosses the y-axis at y equals 4 and decreases exponentially starting at around x equals 1.](../../../assets/cemc/exponential-and-trigonometric-functions/59cbe341-CYU6_1b.png)
c.  Graph C\
    ![Graph C appears to be a horizontal line at y equals 4 and decreases exponentially starting at around x equals negative 5. The graph crosses the y-axis at y equals 4.](../../../assets/cemc/exponential-and-trigonometric-functions/db3e81d7-CYU6_1c.png)
d.  Graph D\
    ![Graph D appears to be a horizontal line that crosses the y-axis at y equals 4 and decreases exponentially starting at around x equals 5.](../../../assets/cemc/exponential-and-trigonometric-functions/075dbcaa-CYU6_1d.png)

#### Answer — Version 1

<!-- -->

d.  Graph D\
    ![Graph D appears to be a horizontal line that crosses the y-axis at y equals 4 and decreases exponentially from around x equals 5 to 10.](../../../assets/cemc/exponential-and-trigonometric-functions/075dbcaa-CYU6_1d.png)

#### Feedback — Version 1

The graph of $y=-\dfrac{1}{4} \cdot 2^{x-5} +4$ is obtained by applying the following transformations to $f(x)=2^x$:

<!-- -->

-   A reflection in the $x$-axis.
-   A vertical compression by a factor of $4$.
-   A translation right $5$ units.
-   A translation up $4$ units.

The graph of $f(x)=2^x$ and the resulting Graph D after these transformations have been applied to $f(x)=2^x$ are shown below.

$f(x)=2^x$

![](../../../assets/cemc/exponential-and-trigonometric-functions/9f6168e4-CYU6_1.png)

$y=-\dfrac{1}{4} \cdot 2^{x-5} +4$

![](../../../assets/cemc/exponential-and-trigonometric-functions/075dbcaa-CYU6_1d.png)

#### Question — Version 2

Consider the graph of $f(x)=3^x$.

![Graph of 3 to the exponent x with points at (-1,1/3), (0,1), (1,3), and (2,9).](../../../assets/cemc/exponential-and-trigonometric-functions/39a121d3-CYU6_2.png)

Which of the following four graphs is of $y=3 \cdot c^{x+6}-2$?

<!-- -->

a.  Graph A\
    ![Graph A appears to be a horizontal line at y equals 2 and increases exponentially starting at around x equals negative 8.](../../../assets/cemc/exponential-and-trigonometric-functions/2b27873a-CYU6_2a.png)
b.  Graph B\
    ![Graph B appears to be a horizontal line at y equals 2 and increases exponentially starting at around x equals negative 6.](../../../assets/cemc/exponential-and-trigonometric-functions/90e62abd-CYU6_2b.png)
c.  Graph C\
    ![Graph C appears to be a horizontal line that crosses the y-axis at y equals negative 2 and increases exponentially starting at around x equals negative 4.](../../../assets/cemc/exponential-and-trigonometric-functions/96b60fed-CYU6_2c.png)
d.  Graph D\
    ![Graph D appears to be a horizontal line at y equals 2 and decreases exponentially starting at around x equals negative 8.](../../../assets/cemc/exponential-and-trigonometric-functions/c3f647bb-CYU6_2d.png)

#### Answer — Version 2

<!-- -->

a.  Graph A\
    ![Graph A appears to be a horizontal line at y equals 2 and increases exponentially from around x equals negative 8 to negative 4.](../../../assets/cemc/exponential-and-trigonometric-functions/2b27873a-CYU6_2a.png)

#### Feedback — Version 2

The graph of $y=3 \cdot c^{x+6}-2$ is obtained by applying the following transformations to $f(x)=3^x$:

<!-- -->

-   A vertical stretch by a factor of $3$.
-   A translation left $6$ units.
-   A translation down $2$ units.

The graph of $f(x)=3^x$ and the resulting Graph D after these transformations have been applied to $f(x)=3^x$ are shown below.

$f(x)=3^x$

![Graph of 3 to the exponent x with points at (-1,1/3), (0,1), (1,3), and (2,9).](../../../assets/cemc/exponential-and-trigonometric-functions/39a121d3-CYU6_2.png)

$y=3 \cdot c^{x+6}-2$

![](../../../assets/cemc/exponential-and-trigonometric-functions/2b27873a-CYU6_2a.png)

### Range with Combined Transformations

In the previous section, we determined that the range of an exponential curve is affected by two types of transformations: reflection in the $x$-axis and vertical translations. Specifically, we found that

<!-- -->

-   in the case of a reflection across the $x$-axis, the range of the transformed curve would be $\{y \in \mathbb{R} \vert y \lt 0\}$, and
-   in the case of a vertical translation by $k$ units, the range of the transformed curve would be $\{y \in \mathbb{R} \vert y \gt k\}$.

What happens when some combination of these transformations are applied?

Unsurprisingly, both transformations will affect the range of an exponential curve. Less obvious is the fact that the order in which the transformation is applied is important.

For example, consider the curve $y = 2^x$ which has range $\{y \in \mathbb{R} \vert y \gt 0\}$.

Suppose we apply a reflection in the $x$-axis followed by a vertical translation up by $1$ unit.

Reflect $y = 2^x$ in the $x$-axis to get $y = -2^x$

![](../../../assets/cemc/exponential-and-trigonometric-functions/02d57f6b-range-combined-1.svg)

Translate up by $1$ unit to get $y = -2^x + 1$

![](../../../assets/cemc/exponential-and-trigonometric-functions/6255c5fb-range-combined-2.svg)

The range of the transformed function, $y = -2^x + 1$, would be $\{y \in \mathbb{R} \vert y \lt 1\}$.

For contrast, suppose we apply the same two transformations but in reverse order. That is, we first apply a vertical translation up by $1$ unit, and then apply a reflection in the $x$-axis.

Translate $y = 2^x$ up by $1$ unit to get $y = 2^x+1$

![y equals 2 to the exponent x plus 1 has a horizontal asymptote at y = 1.](../../../assets/cemc/exponential-and-trigonometric-functions/94bbc893-range-combined-3.svg)

Reflect in the $x$-axis to get $y = -(2^x+1)$

![y equals negative quantity 2 to the exponent x plus 1 has a horizontal asymptote at y = negative 1.](../../../assets/cemc/exponential-and-trigonometric-functions/a04c84a8-range-combined-4.svg)

The range of the transformed function, $y = -\left(2^x + 1\right)$, would be $\{y \in \mathbb{R} \vert y \lt -1\}$. (Note, since we applied a translation *before* a reflection, the equation for our transformed function is not immediately in the standard form, $y = a \cdot c^{b(x-h)}+k$.)

Observe that in both cases, it is helpful to track how the location of the horizontal asymptote changes with each transformation and use that as reference. If you know the location of the asymptote and which side of the asymptote the curve is on, then this will give you the range.

Now, suppose we wish to determine the range of an exponential curve written in the standard form $y = a \cdot c^{b(x-h)} + k$. We know that such a curve can be viewed as a transformation of the curve $y = c^x$ where stretches and reflections are applied before any translations as in the first case above. This leads to the following result.

!!! info ""

    The range of an exponential curve written in the form $y = a \cdot c^{b(x-h)} + k$ is

    <!-- -->

    -   $\{y \in \mathbb{R} \vert y \gt k\}$ if $a \gt 0$, or
    -   $\{y \in \mathbb{R} \vert y \lt k\}$ if $a \lt 0$.

### Example 6

!!! info ""

    Let $f(x) = \left(\dfrac{1}{4}\right)^x$ and let $y=g(x)$ be the curve obtained by applying, in order, the following transformations to $y =f(x)$:

    <!-- -->

    1.  A reflection in the $x$-axis.
    2.  A horizontal compression by factor of $2$.
    3.  A vertical compression by a factor of $5$.
    4.  A vertical translation down by $3$ units.

    Complete the following.

    <!-- -->

    a.  Determine an equation for $g(x)$.
    b.  State the domain and range of $y=g(x)$.

#### Solution — Part A

Observe that the only translation transformation is applied last. This means that we can use the general equation $g(x) = a \cdot c^{b(x-h)}+k$ with $c = \dfrac{1}{4}$ directly to describe the transformed curve. Based on the given transformations, the parameters $a$, $b$, $h$, and $k$ are determined as follows.

!!! info ""

    A **parameter** is an unknown in an equation that takes on different values to modify the shape or location of a function but does not affect the type of function.

Since there is a reflection in the $x$-axis, the parameter $a$ will be negative. Furthermore, since there is a vertical compression by a factor of $5$, the magnitude of $a$ will be $\dfrac{1}{5}$. Therefore, we have

$$
a = -\frac{1}{5}
$$

The horizontal compression by a factor of $2$ (with no reflection in the $y$-axis) gives

$$
b = 2
$$

The vertical translation down by $3$ units gives

$$
k = -3
$$

There is no horizontal translation, so

$$
h = 0
$$

Therefore, the transformed function is given by

$$
g(x) = -\frac{1}{5} \left( \frac{1}{4} \right)^{2x} - 3
$$

#### Solution — Part B

The domain of the transformed exponential curve is $\{ x \in \mathbb{R}\}$ since the domain of an exponential curve is unaffected by reflection, stretch, and translation transformations.

The combination of a reflection in the $x$-axis followed by a vertical translation down by $3$ units moves the horizontal asymptote of the exponential curve to $y = -3$ with the transformed curve sitting below this asymptote. Therefore, the range of the curve is $\{y \in \mathbb{R} \vert y \lt -3\}$.

### Check Your Understanding 7

#### Question

Let $f(x)=\left( \dfrac{1}{4} \right) ^x$ and let $y=g(x)$ be the curve obtained by applying, in order, the following transformations to $y=f(x)$:

<!-- -->

-   A reflection in the $y$-axis.
-   A vertical stretch by a factor of $\dfrac{1}{4}$.
-   A horizontal stretch by a factor of $4$.
-   A vertical stretch of $3$ units down.
-   A horizontal stretch of $3$ units to the right.

Determine an equation for $g(x)$, and state the range of $y=g(x)$.

??? success "Answer"

    $g(x)= \dfrac{1}{4} \left(\dfrac{1}{4} \right)^{\left(\frac{1}{4}(x-3)\right)} -3$

    Range is $\{y \in \mathbb{R} | y \gt -3 \}$

    **Feedback**

    Since all reflections and stretches are performed before any translations, we can use the general equations of a transformed exponential function, $g(x)=a \cdot c^{b(x-h)}+k$, with $c=\dfrac{1}{4}$.

    The values of the parameters $a$, $b$, $h$, and $k$ are determined as follows.

    No reflection in the $x$-axis means the parameter $a$ will be positive. The magnitude of $a$ is equal to the vertical stretch factor.

    $a=\dfrac{1}{4}$

    A reflection in the $y$-axis means the parameter $b$ will be negative. The magnitude of $b$ is equal to the reciprocal of the horizontal stretch factor.

    $b=-\dfrac{1}{4}$

    A horizontal translation of $3$ units to the right gives

    $h=3$

    A vertical translation of $3$ units down gives

    $k=-3$

    Therefore, the transformed exponential function is given by

    $g(x)= \dfrac{1}{4} \left(\dfrac{1}{4} \right)^{\left(\frac{1}{4}(x-3)\right)} -3$

    The transformed curve will have a horizontal asymptote at $y=-3$ and will sit above this asymptote. Therefore, the range of $y=g(x)$ is $\{y \in \mathbb{R} | y \gt -3 \}$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The general equation for an exponential function of the form $y=c^x$ that has undergone reflection, stretch (or compression), and translation transformations is given by

        $$
        g(x) = a \cdot c^{b(x-h)} + k
        $$

        Here, the parameters $a$, $b$, $h$, and $k$ capture the following transformations:

        |   |   |
        | --- | --- |
        | $a$ | Vertical stretch (or compression) and reflection in $x$-axis |
        | $b$ | Horizontal stretch (or compression) and reflection in $y$-axis |
        | $h$ | Horizontal translation |
        | $k$ | Vertical translation |

    -   For an exponential function with domain $\mathbb{R}$, the domain is unaffected by reflection, stretch, and translation transformations. In contrast, the range is affected by reflections in the $x$-axis and vertical translations.

        <!-- -->

        -   The range of a transformed exponential function of the form $g(x) = a \cdot c^{b(x-h)} + k$ is $\{y \in \mathbb{R} \mid y \gt k\}$ if $a \gt 0$ (i.e., with no $x$-axis reflection) and $\{y \in \mathbb{R} \mid y \lt k\}$ if $a \lt 0$ (i.e., with an $x$-axis reflection).

    -   A transformed exponential curve can be graphed by relating it to an exponential curve of the form $y = c^x$ and applying a sequence of transformations to reference points on this simpler curve.

### Take It With You

Let $y = f(x) = 2^x$ and sketch the following two curves on the same graph:

<!-- -->

-   The curve obtained by applying a vertical stretch by a factor of $2$ to $y = f(x)$.
-   The curve obtained by shifting $y=f(x)$ to the left by one unit.

What do you notice about these two curves? Explain why this happens.

## Explore This 1

### Explore This 1

#### This review item is taken from* Stretches, Compressions, and Reflections of Exponential Curves.

<div class="applet" style="aspect-ratio: 802 / 491"><iframe src="https://www.geogebra.org/material/iframe/id/dtgyphnn/width/802/height/491/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/dtgyphnn)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/dtgyphnn](https://ggbm.at/dtgyphnn)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Stretches, Compressions, and Reflections of Exponential Curves.

<div class="applet" style="aspect-ratio: 802 / 580"><iframe src="https://www.geogebra.org/material/iframe/id/fhnupbec/width/802/height/580/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/fhnupbec)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/fhnupbec](https://ggbm.at/fhnupbec)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Stretches, Compressions, and Reflections of Exponential Curves.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Translations of Exponential Curves.

<div class="applet" style="aspect-ratio: 802 / 580"><iframe src="https://www.geogebra.org/material/iframe/id/vxuqnz8b/width/802/height/580/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/vxuqnz8b)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/vxuqnz8b](https://ggbm.at/vxuqnz8b)</small>

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Translations of Exponential Curves.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Combining Stretches, Reflections, and Translations for Exponential Curves.

<div class="applet" style="aspect-ratio: 854 / 740"><iframe src="https://www.geogebra.org/material/iframe/id/qpsyy9yq/width/854/height/740/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/qpsyy9yq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/qpsyy9yq](https://ggbm.at/qpsyy9yq)</small>

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Combining Stretches, Reflections, and Translations for Exponential Curves.

## Check Your Understanding 7

### Check Your Understanding 7

#### This review item is taken from* Combining Stretches, Reflections, and Translations for Exponential Curves.

## Exercises

1.  Consider an exponential function of the form $f(x) = a \cdot 2^{b(x-h)} + k$.

    <!-- -->

    a.  If $f(x)$ is an increasing function, can it be transformed into a decreasing function by changing only the parameters $h$ and $k$?

    b.  In which of the following cases is the function $f(x)$ increasing?

        <!-- -->

        i.  $a \gt 0$ and $b \gt 0$
        ii. $a \gt 0$ and $b \lt 0$
        iii. $a \lt 0$ and $b \gt 0$
        iv. $a \lt 0$ and $b \lt 0$

2.  Determine the value of $k$ if $y = 2^{10x+7}$ and $y = 16\cdot 2^{10x+k}$ produce the same graph.

3.  Determine the $x$-intercept of the curve $y = 5 \cdot 2^{x+8}-160$.

4.  It turns out that any transformed exponential function with base $c$ can be written without the horizontal transformation parameter — that is, it can be written in the form $f(x) = a \cdot c^{bx} + k$. Rewrite the function $g(x) = 5 \cdot 3^{3x+2}+7$ in this form.

5.  Graph each of the following exponential curves, labelling the $y$-intercept and horizontal asymptote:

    <!-- -->

    a.  $y = 2^{3x+2}$
    b.  $y = -2\cdot 5^{\frac{x}{2}}+3$
    c.  $y = 4^{-(x-2)}-9$

6.  In this lesson, we showed that the basic exponential curve $y = 3^x$ could be transformed into the curve $y = 2\cdot 3^{-(x-1)}-3$ by applying the following sequence of transformations:

    <!-- -->

    i.  A vertical stretch by a factor of $2$.
    ii. A reflection in the $y$-axis.
    iii. A horizontal translation by $1$ unit to the right.
    iv. A vertical translation by $3$ units down.

    Find a different sequence of transformations which transform the basic exponential curve $y=3^x$ into $y = 2\cdot 3^{-(x-1)}-3$.

7.  If $f(x) = 3^x$ and $f(x+2) + f(x+3) + f(x+4) = kf(x)$, what is the value of $k$?

    <small>Meisel, R. W., Petro D., Speijer, J., Stewart K., & Vukets, B. (2009). *Functions 11*. Toronto: McGraw-Hill Ryerson.</small>

8.  Each graph depicts a curve $y = f(x)$, where $f(x)$ is an exponential function of the form $f(x) = a \cdot c^{b(x-h)}+k$. In each case, determine an equation for $f(x)$ with the given values for the base and horizontal translation parameter.

    <!-- -->

    a.  Base $c = 2$ and horizontal translation parameter $h = 0$.

        ![An exponential function that passes through (negative 1, negative 3) and (0, negative 5) with a horizontal asymptote at y = negative 7. As x increases, the function approaches the asymptote.](../../../assets/cemc/exponential-and-trigonometric-functions/dce89547-Q8a.svg)

    b.  Base $c = 3$ and horizontal translation parameter $h = -1$.

        ![An exponential function that passes through (0, 1) and (1, 7) with a horizontal asymptote at y = negative 2. As x decreases, the function approaches the asymptote.](../../../assets/cemc/exponential-and-trigonometric-functions/974ac2ea-Q8b.svg)

9.  Each graph depicts a curve $y = f(x)$ where $f(x)$ is an exponential function of the form $f(x) = a \cdot c^{b(x-h)}+k$. In each case, determine an equation for $f(x)$ with the given values for the base and horizontal translation parameter.

    <!-- -->

    a.  Base $c = 5$ and horizontal translation parameter $h = 0$.

        ![An exponential function that passes through (0, 4) and (1, negative 4) with a horizontal asymptote at y = 6. As x decreases, the function approaches the asymptote.](../../../assets/cemc/exponential-and-trigonometric-functions/81d5451c-Q9a.svg)

    b.  Base $c = 2$ and horizontal translation parameter $h =4$.

        ![An exponential function that passes through (4, 0) and (5, 1) with a horizontal asymptote at y = negative 1. As x decreases, the function approaches the asymptote.](../../../assets/cemc/exponential-and-trigonometric-functions/0a01f47c-Q9b.svg)

??? success "Answers"

    1.  <!-- -->

        a.  No, the parameters $h$ and $k$ quantify translation transformations. Translating a function cannot change it from increasing to decreasing (or vice versa).
        b.  The function will be increasing in cases i) and iv).

    2.  $k = 3$

    3.  $x=-3$

    4.  $g(x) = 45 \cdot 3^{3x}+7$

    5.  <!-- -->

        a.  ![An exponential function that passes through (0, 4) and has horizontal asymptote y = 0. As x decreases, the function approaches the asymptote.](../../../assets/cemc/exponential-and-trigonometric-functions/2f2d4192-Q5a.svg)
        b.  ![An exponential function that passes through (0, 1) and has horizontal asymptote y = 3. As x decreases, the function approaches the asymptote.](../../../assets/cemc/exponential-and-trigonometric-functions/c155a315-Q5b.svg)
        c.  ![An exponential function that passes through (0, 7) and has horizontal asymptote y = negative 9. As x increases, the function approaches the asymptote.](../../../assets/cemc/exponential-and-trigonometric-functions/cd1df30a-Q5c.svg)

    6.  Please see solutions.

    7.  $k=117$

    8.  <!-- -->

        a.  $y=2\cdot 2^{-x}-7$
        b.  $y = 3^{x+1} -2$

    9.  <!-- -->

        a.  $y=-2\cdot 5^{x}+6$
        b.  $y=2^{x-4}-1$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  If the two curves produce the same graph, then it must be true that

        $$
        2^{10x+7} = 16\cdot2^{10x+k}
        $$

        for all values of $x$.

        At $x=0$, this gives the equation

        $$
        2^7 = 16\cdot 2^k
        $$

        Since $16 = 2^4$, this is equivalent to

        $$
        2^7 = 2^4 \cdot 2^k \quad \implies \quad 2^7 = 2^{4+k}
        $$

        The only value of $k$ which satisfies this equation is $k = 3$.

    3.  There is no solution provided for this question.

    4.  Observe that the exponential term can be simplified as follows:

        $$
        3^{3x+2} = 3^2 \cdot 3^{3x}= 9 \cdot 3^{3x}
        $$

        Substituting this into $g(x)$, we find

        $$
        g(x) = 5 \cdot \left( 9 \cdot 3^{3x} \right) + 7 = 45 \cdot 3^{3x} + 7
        $$

    5.  There is no solution provided for this question.

    6.  Solutions may vary. One possible solution is as follows.

        Observe that the equation of the transformed curve can be rewritten using exponential rules.

        $$
        \begin{align*} y &= 2 \cdot 3^{-(x-1)} - 3 \\ &= 2 \cdot 3^{-x}\cdot 3^1 - 3 \\ &= 6 \cdot 3^{-x}-3 \end{align*}
        $$

        Since these two equations for the curve are equivalent, their graphs will be the same but we would say that $y= 6 \cdot 3^{-x}-3$ is related to the basic exponential curve $y = 3^x$ via the following sequence of transformations:

        <!-- -->

        i.  A vertical stretch by a factor of $6$.
        ii. A reflection in the $y$-axis.
        iii. A vertical translation by $3$ units down.

        (Note: The order of the first two transformations could be swapped.)

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  We are given that the function must take the form $f(x) = a \cdot 2^{b(x-0)} + k = a \cdot 2^{bx}+k$.

            Since the horizontal asymptote is located at $y = -7$, we must have $k = -7$.

            We must now solve for the parameters $a$ and $b$. We can do this by noting that the curve passes through the points $(-1,-3)$ and $(0,-5)$ and using this observation to construct the following system of equations.

            $$
            \begin{align*} a \cdot 2^{b(-1)} -7&= -3 \\ a \cdot 2^{b(0)} -7&= -5 \end{align*}
            $$

            This pair of equations can be simplified to give

            $$
            \begin{align*} a \cdot 2^{-b} &= 4 \\ a &= 2 \end{align*}
            $$

            The second equation gives us $a$ directly which we can then substitute into the first equation to solve for $b$.

            $$
            \begin{align*} 2 \cdot 2^{-b} = 4 \quad \implies \quad 2^{-b} = 2 \end{align*}
            $$

            In order to satisfy this relation, we need $b = -1$.

            Therefore, the exponential function we are looking for is

            $$
            f(x) = 2\cdot2^{-x} - 7
            $$

        b.  We are given that the function must take the form $f(x) = a \cdot 3^{b(x-(-1))} + k = a \cdot 3^{b(x+1)}+k$.

            Since the horizontal asymptote is located at $y = -2$, we must have $k = -2$.

            We must now solve for the parameters $a$ and $b$. We can do this by noting that the curve passes through the points $(0,1)$ and $(1,7)$ and using this observation to construct the following system of equations.

            $$
            \begin{align*} a \cdot 3^{b(0+1)} - 2 &= 1 \\ a \cdot 3^{b(1+1)} - 2 &= 7 \end{align*}
            $$

            This pair of equations can be simplified to give

            $$
            \begin{align*} a \cdot 3^{b} &= 3 \\ a \cdot 3^{2b} &= 9 \end{align*}
            $$

            Taking the second equation and dividing it by the first equation, we find

            $$
            \frac{a \cdot 3^{2b}}{a \cdot 3^{b}} = \frac{9}{3} \quad \implies \quad 3^b=3
            $$

            In order to satisfy this relation, we need $b = 1$.

            Substituting $b=1$ into the first of our two simplified equations above gives

            $$
            \begin{align*} a \cdot 3^1 &= 3 \quad \implies \quad a = 1 \end{align*}
            $$

            Therefore, the exponential function we are looking for is

            $$
            f(x) = 3^{x+1} - 2
            $$

    9.  There is no solution provided for this question.
