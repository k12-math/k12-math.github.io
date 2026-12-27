---
title: "Lesson 3: Investigate Transformations of Sinusoidal Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/165/assignments/1263"
course: "Exponential and Trigonometric Functions"
---

# Lesson 3: Investigate Transformations of Sinusoidal Functions

## Let's Start Thinking

### Windmills

In previous lessons, we connected the points on the unit circle to the sine and cosine functions.

The unit circle with a radius of $1$ is pretty small.

![The unit circle with a terminal arm through a point in Quadrant 1. A vertical line from the point to the x-axis meets at a right angle..](../../../assets/cemc/exponential-and-trigonometric-functions/c79c749d-unit-circle.svg)

Suppose we wanted to model the height of point $A$ on the tip of a blade of a windmill.

[:material-image-outline: Figure: As the blades rotate, so does the point A. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-03/ET2-03-P1/windmill-2.png){ .figure-link }

<small>Source: Windmill - labsas/E+/Getty Images</small>

A sinusoidal function would be a logical choice because the point a would have a circular path that repeats at regular intervals.

![A sinusoidal function resembling the graph of sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/db43b07b-sine.svg)

But a windmill is much bigger and taller than the unit circle. In this lesson, we will explore the effect of vertical and horizontal reflections, stretches, and translations on the properties and graphs of the sine and cosine functions.

!!! abstract "Lesson goals"

    <!-- -->

    -   Observe the effects of vertical and horizontal reflections, stretches, and compressions of the graphs of $f\left(x\right)=\sin\left(x^\circ\right)$ and $f\left(x\right)=\cos\left(x^\circ\right)$.
    -   Identify the properties (amplitude, period, equation of axis, and range) of sinusoidal functions from a graph or an equation.
    -   Graph simple transformations of $f\left(x\right)=\sin\left(x^\circ\right)$ and $f\left(x\right)=\cos\left(x^\circ\right)$ from a given equation.
    -   Define phase shift and explore the effects of translations on the graphs of sinusoidal functions.

!!! info ""

    In this unit, the input measure for sinusoidal functions is expressed in degrees.

    This is written explicitly in these lessons and when using GeoGebra as

    <!-- -->

    -   $y=\sin\left(x^\circ\right)$
    -   $y=\cos\left(x^\circ\right)$

    Other resources may not express the degrees unit and write these functions as

    <!-- -->

    -   $y=\sin\left(x\right)$
    -   $y=\cos\left(x\right)$

## Review of Transformations

### Translations

!!! info ""

    Recall

    A translation is a type of transformation that changes the location of a function in the plane. The shape and size of the function does not change.

    Translations can be represented in function notation:

    $y=f(x-h)+k$ represents the image of the function $y=f(x)$ translated horizontally by $h$ units and vertically by $k$ units.

    <!-- -->

    -   If $h \gt 0$, translate to the right.
    -   If $h \lt 0$, translate to the left.
    -   If $k \gt 0$, translate up.
    -   If $k \lt 0$, translate down.

On the graph, $g(x)=f(x-3)+4$ is a translation of $y=f(x)$. It has been translated $3$ units to the right and $4$ units up.

![](../../../assets/cemc/exponential-and-trigonometric-functions/5127d632-Graph0-translation.svg)

### Horizontal Reflections, Stretches, and Compressions

!!! info ""

    Recall

    When a reflection in the $y$-axis is applied to a function, each point is reflected to the opposite side of the $y$-axis so that it is the same distance away from the axis as the original point with the same $y$-coordinate.

    When a horizontal stretch is applied to a function, all of the points that are not on the $y$-axis are moved so that they are horizontally farther from the $y$-axis by a given factor.

    When a horizontal compression is applied to a function, all of the points that are not on the $y$-axis are moved so that they are horizontally closer to the $y$-axis by a given factor.

    These types of transformations are described as $y=f(bx)$ in function notation and they depend on the value of $b$.

    | If | Relative to $y=f(x)$, $y=f(bx)$ represents... |
    | --- | --- |
    | $b \gt 1$ | A horizontal compression |
    | $b=1$ | No change to the function |
    | $0 \lt b \lt 1$ | A horizontal stretch |
    | $-1 \lt b \lt 0$ | A horizontal stretch, and a reflection in the $y$-axis |
    | $b=-1$ | A reflection in the $y$-axis |
    | $b \lt -1$ | A horizontal compression and a reflection in the $y$-axis |

**Graph 1: Reflection in the $y$-axis**

On the graph, $g(x)=f(-x)$ represents a reflection of $y=f(x)$ about the $y$-axis.

![](../../../assets/cemc/exponential-and-trigonometric-functions/68c5952c-Graph-1.svg)

**Graph 2: Horizontal stretch**

On the graph, $g(x)=f\left(\dfrac{1}{3}x \right)$is a horizontal stretch of $y=f(x)$ by a factor of $3$. Points of $g(x)$ not on the $y$-axis are three times farther from the $y$-axis than the points on $f(x)$.

**![](../../../assets/cemc/exponential-and-trigonometric-functions/93e47bca-Graph-2.svg)**

**Graph 3: Horizontal compression**

On the graph, $g(x)=f(2x)$ is a horizontal compression of $y=f(x)$ by a factor of $2$. Points of $g(x)$ not on the $y$-axis are closer to the $y$-axis than the points on $f(x)$ (i.e., the distance has been divided in half).

**![](../../../assets/cemc/exponential-and-trigonometric-functions/5d260767-Graph-3.svg)**

### Vertical Reflections, Stretches, and Compressions

!!! info ""

    Recall

    When a reflection in the $x$-axis is applied to a function, each point is reflected to the opposite side of the $x$-axis so that it is the same distance away from the axis as the original point with the same $x$-coordinate.

    When a vertical stretch is applied to a function, all of the points that are not on the $x$-axis are moved so that they are farther from the $x$-axis by a given factor.

    When a vertical compression is applied to a function, all of the points that are not on the $x$-axis are moved so that they are closer to the $x$-axis by a given factor.

    These types of transformations are described as $y=af(x)$ in function notation and they depend on the value of $a$.

    | If | Relative to $y=f(x)$, $y=af(x)$ represents... |
    | --- | --- |
    | $a \gt 1$ | A vertical stretch |
    | $a=1$ | No change to the function |
    | $0 \lt a \lt 1$ | A vertical compression |
    | $-1 \lt a \lt 0$ | A vertical compression, and a reflection in the $x$-axis |
    | $a=-1$ | A reflection in the $x$-axis |
    | $a \lt -1$ | A vertical stretch and a reflection in the $x$-axis |

**Graph 1: Reflection in the $x$-axis**

On the graph, $g(x)=-f(x)$ represents a reflection of $y=f(x)$about the $x$-axis.

**![](../../../assets/cemc/exponential-and-trigonometric-functions/5a30f014-Graph-1-xaxis.svg)**

**Graph 2: Vertical stretch**

On the graph, $g(x)=4f(x)$ is a vertical stretch of $y=f(x)$ by a factor of $4$. All of the points on $g(x)$ are four times farther from the $x$-axis than the points on $f(x)$.

**![](../../../assets/cemc/exponential-and-trigonometric-functions/637cda46-Graph-2-xaxis.svg)**

**Graph 3: Vertical compression**

On the graph, $g(x)=\dfrac15f(x)$ is a vertical compression of $y=f(x)$ by a factor of $5$. The points on $g(x)$ are closer to the $x$-axis than the points on $f(x)$ (i.e., one-fifth of the distance).

**![](../../../assets/cemc/exponential-and-trigonometric-functions/051472d4-Graph-3-xaxis.svg)**

## Vertical Reflections, Stretches, and Compressions

### Properties of the Sine and Cosine Functions

The sine and cosine functions share many of the same properties.

**Sine**

![The graph of sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/8ea92781-sine.svg)

**Cosine**

![The graph of cos(x).](../../../assets/cemc/exponential-and-trigonometric-functions/127a8770-cosine.svg)

The domain of a sinusoidal function is $\left\{x\mid x\in\mathbb{R}\right\}$ since the sine and cosine ratios can be found for any angle $x^\circ$ and the graphs continue infinitely into the positive and negative $x$-values.

In this lesson, we will explore the effects of transformations on these properties of sinusoidal functions.

| Property | $y=\sin\left(x^\circ\right)$ | $y=\cos\left(x^\circ\right)$ |
| --- | --- | --- |
| Amplitude | $1$ | $1$ |
| Period | $360^\circ$ | $360^\circ$ |
| Equation of Axis | $y=0$ | $y=0$ |
| Range | $\left\{y\in\mathbb{R}\mid -1\le y\le1\right\}$ | $\left\{y\in\mathbb{R}\mid -1\le y\le1\right\}$ |

### Absolute Value

In this unit, we will often be interested in the value of a number where its sign is ignored.

!!! info ""

    The **absolute value** of a number is the number's distance from $0$ along the real number line; it is the number with the sign ignored.

    Symbolically, the absolute value of $n$ is written as $\lvert n\rvert$.

For example,

<!-- -->

1.  $\lvert 3\rvert=3$
2.  $\lvert-1.4\rvert=1.4$

Let's explore the effects of vertical reflections, stretches, and compressions on sinusoidal functions.

### Explore This 1

#### Description

Given $f(x) =\sin(x^\circ)$ or $\cos(x^\circ)$ and $g(x)=a f(x)$, how do the properties of $g(x)$ change as the value of $a$ changes? Consider amplitude, period, equation of the axis, and range.

If $f(x) =\sin(x^\circ)$, observe the change to the graph of $g(x)$ for different values of $a$.

**$a= 4$, which gives $g(x) = 4\sin(x^\circ)$**

![g of x has a larger amplitude than f of x. Key points of one cycle of g of x = 4 sin(x) is (0, 0), (90, 4), (180, 0), (270, negative 4), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/54eb5df6-ET2-03-XT1-1.png)

**$a=0.5$,which gives $g(x) = 0.5\sin(x^\circ)$**

![g of x has a smaller amplitude than f of x. Key points of one cycle of g of x = 0.5 sin(x) is (0, 0), (90, 0.5), (180, 0), (270, negative 0.5), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/b0589a5c-ET2-03-XT1-2.png)

**$a= -2.5$, which gives $g(x) = -2.5\sin(x^\circ)$**

![g of x has a larger amplitude than f of x and is reflected in the x-axis. Key points of one cycle of g of x = negative 2.5 sin(x) is (0, 0), (90, negative 2.5), (180, 0), (270, 2.5), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/ce404a90-ET2-03-XT1-3.png)

**$a = -5$, which gives $g(x) = -5\sin(x^\circ)$**

![g of x has a larger amplitude than f of x and is reflected in the x-axis. Key points of one cycle of g of x = negative 5 sin(x) is (0, 0), (90, negative 5), (180, 0), (270, 5), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/7965d917-ET2-03-XT1-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Vertical Stretches of Sine and Cosine Functions](https://ggbm.at/mbgusc2u)

### Explore This 1 Summary

In the activity, you might have noticed that only the amplitude and the range of the sine or cosine function were affected by the value of $a$.

For example,

<!-- -->

-   if $a=2.4$, the function's amplitude is $2.4$, and its range is $\left\{y\in\mathbb{R}\mid -2.4\le y\le 2.4\right\}$, or
-   if $a=- 0.6$, the function's amplitude is $0.6$, and its range is $\left\{y\in\mathbb{R}\mid -0.6\le y\le 0.6\right\}$, or
-   if $a =-1$, the function's amplitude is $1$, and its range is $\left\{y\in\mathbb{R}\mid -1\le y\le 1\right\}$.

We summarize these findings in a table:

| Function $y=af\left(x\right)$ | Amplitude | Range |
| --- | --- | --- |
| $y=2.4\sin\left(x^\circ\right)$<br>![The graphs of y = sin(x) and y = 2.4sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/ca61f547-xt1-summary-1.svg) | $2.4$ | $\left\{y\in\mathbb{R}\mid -2.4\le y\le 2.4\right\}$ |
| $y=-0.6\cos\left(x^\circ\right)$<br>![The graphs of y = cos(x) and y = negative 0.6cos(x).](../../../assets/cemc/exponential-and-trigonometric-functions/6fe49b95-xt1-summary-2.svg) | $0.6$ | $\left\{y\in\mathbb{R}\mid -0.6\le y\le 0.6\right\}$ |
| $y=-\sin\left(x^\circ\right)$<br>![The graphs of y = sin(x) and y = negative sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/70270e53-xt1-summary-3.svg) | $1$ | $\left\{y\in\mathbb{R}\mid -1\le y\le 1\right\}$ |

You may also have noticed that the $x$-intercepts of each graph are not affected by changing $a$.

### Vertical Reflections, Stretches, and Compressions of Sinusoidal Functions

Let's summarize the effect of $a$ on $y=a\sin\left(x^\circ\right)$ and $y=a\cos\left(x^\circ\right)$ where the value of $a$ is not equal to $0$. In this lesson, we are looking at the effect of transformations on the amplitude, period, equation of axis, and the range of sinusoidal functions.

<!-- -->

-   The amplitude of $y=a\sin\left(x^\circ\right)$ or $y=a\cos\left(x^\circ\right)$ is the absolute value of $a$, i.e., $|a|$. The amplitude is always positive, because it is half the distance between the maximum and minimum $y$-values of the functions.
-   The period of the function is not affected by $a$, so the period is the same as a base function, or $360^\circ$.
-   $a$ also has no effect on the horizontal axis of the function, so the equation of the axis is $y =0$.
-   Lastly, the value of $a$ does affect the range. The range is the set of real numbers where the negative of the absolute value of $a$ is less than or equal to $y$, which is less than or equal to the absolute value of $a$.

We summarize these findings in a table:

| Property | $y=a\sin\left(x^\circ\right)$, $a\neq0$ | $y=a\cos\left(x^\circ\right)$, $a\neq0$ |
| --- | --- | --- |
| Amplitude | $\lvert a\rvert$ | $\lvert a\rvert$ |
| Period | $360^\circ$ | $360^\circ$ |
| Equation of Axis | $y=0$ | $y=0$ |
| Range | $\left\{y\in\mathbb{R}\mid -\lvert a\rvert\le y\le \lvert a\rvert\right\}$ | $\left\{y\in\mathbb{R}\mid -\lvert a\rvert\le y\le \lvert a\rvert\right\}$ |

!!! info ""

    We can graph a sinusoidal function by identifying the maximum, minimum, and axis points of one cycle and repeating the cycle for rest of the domain.

    A cycle will have $5$ key points.

### Example 1

!!! info ""

    Given the following functions, state the amplitude and graph the function on the domain $\{x\in\mathbb{R}\mid 0\le x\le360\}$.

    <!-- -->

    a.  $y=3\cos\left(x^\circ\right)$
    b.  $y=-\dfrac{4}{5}\sin\left(x^\circ\right)$

#### Solution — Part A

**Amplitude**

For $y=3\cos\left(x^\circ\right)$, the amplitude is $\lvert3\rvert=3$.

**Graph**

To graph this function, we can start with a base function $y=\cos(x^\circ)$.

![Five key points include (0, 1), (90, 0), (180, negative 1), (270, 0), and (360, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/15e08d56-ex1a-1.svg)

Our desired function will have the same $x$-intercepts because a vertical stretch does not move points on the $x$-axis.

![The points (90, 0) and (270, 0) are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/5a4a80b2-ex1a-2a.svg)

The amplitude tells us that there will be a maximum at the point $(0,3)$, a minimum at the point $(180, -3)$, and another maximum at $(360, 3)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/820d8278-ex1a-2d.svg)

Knowing these five key points on the cycle, we can connect them with a smooth curve to draw our graph.

![Five key points of the transformed function include (3, 0), (90, 0), (180, negative 3), (270, 0), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/483cace3-ex1a-2e.svg)

#### Solution — Part B

Now let's take a look at $y=-\dfrac{4}{5}\sin\left(x^\circ\right)$.

**Amplitude**

For $y=-\dfrac{4}{5}\sin\left(x^\circ\right)$, the amplitude is $\left\lvert -\dfrac{4}{5} \right\rvert=\dfrac{4}{5}$.

**Graph**

The base function in this case is a sine function.

![Five key points of the base function include (0, 0), (90, 1), (180, 0), (270, negative 1), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/b2bb5b17-ex1b-1.svg)

So we have $x$-intercepts at $0$, $180$, and $360$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/8bf2fbbf-ex1b-2a.svg)

Since the value of $a$ is negative, there is a reflection in the $x$-axis. So we have a minimum point at $\left( 90,-\dfrac{4}{5} \right)$ and a maximum point at $\left(270 ,\dfrac{4}{5}\right)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/6ee94878-ex1b-2c.svg)

Connecting these five key points, we have our graph.

![Five key points of the transformed function include (0, 0), (90, negative 0.8), (180, 0), (270, 0.8), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/9d955f92-ex1b-2d.svg)

### Check Your Understanding 1

#### Question — Version 1

Use the function $y= -2\sin(x^\circ)$, to answer the following:

<!-- -->

a.  Determine the amplitude.
b.  Determine if the base function is $y= \sin(x^\circ)$ or $y=\cos(x^\circ)$.
c.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y= -2\sin(x^\circ)$.
d.  Graph the base and transformed functions.

#### Answer — Version 1

<!-- -->

a.  The amplitude is $2$.
b.  The base function is $y = \sin(x^\circ)$.
c.  The five transformed points are $(0,0)$, $(90, -2)$, $(180, 0)$, $(270, 2)$, and $(360,0)$.
d.  ![The graphs of y = sin(x) and y = negative 2 times sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/86feb250-ET2-03-CYU1-2.png)

#### Feedback — Version 1

<!-- -->

a.  Since $a=-2$ the amplitude is $|a|=|-2|=2$.

b.  The base function is $y = \sin(x^\circ)$.

c.  Note the graph of the base function $y = \sin(x^\circ)$.

    ![The five key points of one cycle are noted.](../../../assets/cemc/exponential-and-trigonometric-functions/4e3b31e9-ET2-03-CYU1-1.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

d.  The maximum $y$ value is $2$ and the minimum $y$ value is $-2$.

    There is a vertical stretch by a factor of $2$ and the graph has the same $x$-intercepts as $y=\sin \left(x^{\circ}\right)$ since $a\lt0$, there is a reflection in the $x$-axis.

#### Question — Version 2

Use the function $y= \dfrac{9}{4}\cos(x^\circ)$, to answer the following:

<!-- -->

a.  Determine the amplitude.
b.  Determine if the base function is $y= \sin(x^\circ)$ or $y=\cos(x^\circ)$.
c.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y= \dfrac{9}{4}\cos(x^\circ)$.
d.  Graph the base and transformed functions.

#### Answer — Version 2

<!-- -->

a.  The amplitude is $\dfrac{9}{4}$.
b.  The base function is $y = \sin(x^\circ)$.
c.  The five transformed points are $(0,0)$, $(90, -2)$, $(180, 0)$, $(270, 2)$, and $(360,0)$.
d.  ![The graphs of y = cos(x) and y = nine-quarters times cos(x).](../../../assets/cemc/exponential-and-trigonometric-functions/e0024383-ET2-03-CYU1-4.png)

#### Feedback — Version 2

<!-- -->

a.  Since $a=\dfrac{9}{4}$, the amplitude is $|a|=\left|\dfrac{9}{4}\right|=\dfrac{9}{4}$.

b.  The base function is $y = \cos(x^\circ)$.

c.  Note the graph of the base function $y = \cos(x^\circ)$.

    ![The five key points of one cycle are noted.](../../../assets/cemc/exponential-and-trigonometric-functions/c82cb993-ET2-03-CYU1-3.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

d.  The maximum $y$ value is $\dfrac{9}{4}$ and the minimum $y$ value is $-\dfrac{9}{4}$.

    There is a vertical stretch by a factor of $\dfrac{9}{4}$ and the graph has the same $x$-intercepts as $y = \cos(x^\circ)$.

#### Interactive Version

[Graphing Sinusoidal Functions](https://ggbm.at/tc7dpzp8)

## Horizontal Reflections, Stretches, and Compressions

### Explore This 2

#### Description

Given $f(x) =\sin(x^\circ)$ or $f(x) = \cos(x^\circ)$ and $g(x)= f(bx)$, how do the properties of $g(x)$ change as the value of $b$ changes? Consider amplitude, period, equation of the axis, and range.

If $f(x) = \cos(x^\circ)$, observe the change to the graph of $g(x)$ for different values of $b$.

**$b= 2$, which gives $g(x) = \cos(2x^\circ)$**

![g of x has more cycles in a given domain than f of x does. Key points of one cycle of g of x = cos(2x) is (0, 1), (45, 0), (90, negative 1), (135, 0), and (180, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/f5aa7377-ET2-03-XT2-1.png)

$b=-0.5$**, which gives $g(x) = \cos(-0.5x^\circ)$**

![g of x has fewer cycles in a given domain than f of x does and g of x is reflected in the y-axis. Key points of one cycle of g of x = cos(negative 0.5 x) is (0, 1), (180, 0), (360, negative 1), (540, 0), and (720, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/e311a6b5-ET2-03-XT2-2.png)

$b= -3$**, which gives $g(x) = \cos(-3x^\circ)$**

![g of x has more cycles in a given domain than f of x does and g of x is reflected in the y-axis. Key points of one cycle of g of x = cos(negative 3 x) is (0, 1), (30, 0), (60, negative 1), (90, 0), and (120, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/20d718ba-ET2-03-XT2-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Graphing Sine and Cosine Functions](https://ggbm.at/fbhcujw4)

### Explore This 2 Summary

In this activity, you might have noticed that the period was the only property that was affected by the value of $b$.

For example,

<!-- -->

-   if $b=3$, the period of $y=\sin\left(3x^\circ\right)$ is $120^\circ$. The factor of $3$ speeds up the inputs of the function. So it only takes $\dfrac{1}{3}$ of the time to reach the end of the cycle.
-   if $b =0.5$, the function's period is $720^\circ$. For $y=\cos\left(0.5x^\circ\right)$, the $0.5$ slows down the values of the input. So it takes twice as long to reach the end of the cycle.
-   when $b =-1$, the period is unchanged. It is $360^\circ$ because this transformation is a reflection in the $y$-axis. You might have noticed that the $y$-intercept is not affected by the value of $b$, so this is a good place to begin a cycle when we're graphing.

We summarize these findings in the following table:

| Function $y=f\left(bx\right)$ | Period |
| --- | --- |
| $y=\sin\left(3x^\circ\right)$<br>![The graphs of sin(x) and sin(3x).](../../../assets/cemc/exponential-and-trigonometric-functions/0117932d-xt2-summary-1.svg) | $120^\circ$ |
| $y=\cos\left(0.5x^\circ\right)$<br>![The graphs of cos(x) and cos(0.5x).](../../../assets/cemc/exponential-and-trigonometric-functions/48d6804f-xt2-summary-2.svg) | $720^\circ$ |
| $y=\sin\left(-x^\circ\right)$<br>![The graphs of sin(x) and sin(negative x).](../../../assets/cemc/exponential-and-trigonometric-functions/4f65fb37-xt2-summary-3.svg) | $360^\circ$ |

### Reflections in the $y$-Axis

Let's look more closely when $b =-1$, that is, when we have a reflection in the $y$-axis.

$y=\sin\left(-x^\circ\right)$

The equation $y=\sin\left(-x^\circ\right)$ tells us we have a reflection in the $y$-axis. But looking at the graph, you might have wondered if the sine function had been reflected in the $x$-axis instead.

![y = sin of negative x and y = negative sin x appear to be the same function.](../../../assets/cemc/exponential-and-trigonometric-functions/71b5528c-reflection-sine.svg)

There is a special term for functions with this property. If the reflection of a function in the $y$-axis, $f(-x)$, is equivalent to the reflection of the function in the $x$-axis, $-f ( x)$, the function is called an odd function.

$y=\cos\left(-x^\circ\right)$

Now, for the cosine function, $y=\cos\left(-x^\circ\right)$, you might have noticed that the graph was the same as the base function, and this is because of the symmetry of the cosine function.

![y = cos x and y = cos of negative x appear to be the same function.](../../../assets/cemc/exponential-and-trigonometric-functions/fe368761-reflection-cosine.svg)

There is a term for functions what this property as well. If a reflection in the $y$-axis, $f(-x)$, is equivalent to the original function, $f(x)$, then $f(x)$ is an even function.

!!! info ""

    Did You Know?

    If $f\left(-x\right)=-f\left(x\right)$, then $f\left(x\right)$ is an odd function.

    If $f\left(-x\right)=f\left(x\right)$, then $f\left(x\right)$ is an even function.

### Horizontal Reflections, Stretches, and Compressions of Sinusoidal Functions

Let's revisit the four properties of interest in this lesson and summarize the effect of $b$ on $y=\sin\left(bx^\circ\right)$ and $y=\cos\left(bx^\circ\right)$, where the value of $b$ is not equal to $0$.

The properties that are not affected are

<!-- -->

-   the amplitude, which is $1$,
-   the equation of axis, which is $y = 0$, and
-   the range, which is $\left\{y\in\mathbb{R}\mid -1\le y\le 1\right\}$.

The period, however, is affected by the value of $b$. The period of $y=\sin\left(bx^\circ\right)$ is $\dfrac{360^\circ}{\lvert b\rvert}$. Knowing the period of a sinusoidal function can help us to identify the beginning and end points of a cycle.

We summarize these findings in a table:

| Property | $y=\sin\left(bx^\circ\right)$, $b\neq0$ | $y=\cos\left(bx^\circ\right)$, $b\neq0$ |
| --- | --- | --- |
| Amplitude | $1$ | $1$ |
| Period | $\dfrac{360^\circ}{\lvert b\rvert}$ | $\dfrac{360^\circ}{\lvert b\rvert}$ |
| Equation of Axis | $y=0$ | $y=0$ |
| Range | $\left\{y\in\mathbb{R}\mid -1\le y\le 1\right\}$ | $\left\{y\in\mathbb{R}\mid -1\le y\le 1\right\}$ |

!!! info ""

    The $5$ key points of a cycle for a sinusoidal function divide the interval into $4$ equal parts.

Using the properties of the sinusoidal function, we can graph these functions efficiently and accurately without the use of calculators or tables of values.

### Example 2

!!! info ""

    Given the following functions, state the period and graph the function on the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$.

    <!-- -->

    a.  $y=\cos\left(4x^\circ\right)$
    b.  $y=\sin\left(-\dfrac{3}{4}x^\circ\right)$

#### Solution — Part A

Let's apply our knowledge about the period to graph these functions.

**Period**

For $y=\cos\left(4x^\circ\right)$, the period is $\dfrac{360^\circ}{\lvert b\rvert}=\dfrac{360^\circ}{\lvert 4\rvert}=90^\circ$.

**Graph**

When we graph our function, the key points will divide the cycle into four equal parts. So they will be $90^\circ\div4=22.5^\circ$ apart.

![](../../../assets/cemc/exponential-and-trigonometric-functions/d99edd1d-ex2a-1.svg)

Since this is a cosine function, the $y$-intercept will be at $(0, 1)$. And there will be another maximum point at $(90, 1)$, one period later. A minimum will occur halfway between the two maximums at $(45, -1)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/0ba47e07-ex2a-2c.svg)

And the $x$-intercepts will occur at $22.5$ and $67.5$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/bc7d9ffe-ex2a-2e.svg)

Now that we have one cycle, we can repeat the cycle to graph the function between $0$ and $360$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/6c2c3ec9-ex2a-2f.svg)

#### Solution — Part B

Now let's take a look at $y=\sin\left(-\dfrac{3}{4}x^\circ\right)$.

**Period**

For $y=\sin\left(-\dfrac{3}{4}x^\circ\right)$, the period is $\dfrac{360^\circ}{\lvert b\rvert}=360^\circ\times\dfrac{4}{3}=480^\circ$, where $\dfrac{4}{3}$ is the reciprocal.

Notice that the period is greater than the domain we're interested in. So we will be graphing only part of a cycle.

**Graph**

The beginning of our cycle will be the $y$-intercept for the sine function at $(0, 0)$. Our key points are $480^\circ\div4=120^\circ$ apart.

![The graph of y = sin x.](../../../assets/cemc/exponential-and-trigonometric-functions/72b26a26-ex2b-1.svg)

And since $b$ is negative, there is a reflection. So the second key point is a minimum at $(120, -1)$. The third key point is another $x$-intercept at $240$, and the fourth key point is a maximum at $(360, 1)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/ad2215d2-ex2b-2d.svg)

Connecting these points, we have our graph:

![](../../../assets/cemc/exponential-and-trigonometric-functions/30dc8c14-ex2b-2e.svg)

### Check Your Understanding 2

#### Question — Version 1

Use the function $y= \sin\left(\dfrac{3}{2}x^\circ \right)$, to answer the following:

<!-- -->

1.  Determine the period.
2.  Determine if the base function is $y=\sin(x^\circ)$ or $y=\cos(x^\circ)$.
3.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y= \sin\left(\dfrac{3}{2}x^\circ \right)$.
4.  Graph the base and transformed functions.

#### Answer — Version 1

<!-- -->

1.  The period is $240^\circ$.
2.  The base function is $y=\sin \left(x^{\circ}\right)$.
3.  The five transformed points are $(0, 0)$, $(60, 1)$, $(120, 0)$, $(180, -1)$, and $(240, 0)$.
4.  ![A graph of y = sin(x) and y = sin (three-halves times x) with the key points of one cycle noted.](../../../assets/cemc/exponential-and-trigonometric-functions/4fef7c57-ET2-03-CYU2-2.png)

#### Feedback — Version 1

<!-- -->

1.  Since $b= \dfrac{3}{2}$, the period is $\dfrac{360^{\circ}}{|b|}=\dfrac{360^{\circ}}{\frac{3}{2}}=240^{\circ}$.

2.  The base function is $y=\sin \left(x^{\circ}\right)$.

3.  Observe the base function $y=\sin \left(x^{\circ}\right)$:

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/befda6e9-ET2-03-CYU2-1.png)

4.  The graph has the same $y$-intercept as $y=\sin \left(x^{\circ}\right)$.

#### Question — Version 2

Use the function $y= \cos\left(2x^\circ \right)$, to answer the following:

<!-- -->

1.  Determine the period.
2.  Determine if the base function is $y=\sin(x^\circ)$ or $y=\cos(x^\circ)$.
3.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y= \cos\left(2x^\circ \right)$.
4.  Graph the base and transformed functions.

#### Answer — Version 2

<!-- -->

1.  The period is $180^\circ$.
2.  The base function is $y=\cos \left(x^{\circ}\right)$.
3.  The five transformed points are $(0, 1)$, $(45, 0)$, $(90, -1)$, $(135, 0)$, and $(180, 1)$.
4.  ![A graph of y = cos(x) and y = cos (2x) with the key points of one cycle noted.](../../../assets/cemc/exponential-and-trigonometric-functions/a431a065-ET2-03-CYU2-4.png)

#### Feedback — Version 2

<!-- -->

1.  Since $b= 2$, the period is $\dfrac{360^{\circ}}{|b|}=\dfrac{360^{\circ}}{2}=180^{\circ}$.

2.  The base function is $y=\cos \left(x^{\circ}\right)$.

3.  Observe the base function $y=\cos \left(x^{\circ}\right)$:

    ![A plot of y = cos(x) with the five key points of one cycle noted.](../../../assets/cemc/exponential-and-trigonometric-functions/6ec74721-ET2-03-CYU2-3.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

4.  The graph has the same $y$-intercept as $y=\sin \left(x^{\circ}\right)$.

#### Interactive Version

[Graphing Sinusoidal Functions](https://ggbm.at/g8umdhrq)

## Phase Shifts and Vertical Translations

### Horizontal Translations and Sinusoidal Functions

!!! info ""

    The horizontal translation of a sinusoidal function is called a **phase shift**.

The points $A$ and $B$ on the tips of two blades of the windmill illustrate this idea.

[:material-image-outline: Figure: One blade on a windmill is labelled A where another one is labelled B. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-03/ET2-03-P5/windmill.png){ .figure-link }

<small>Source: Windmill - labsas/E+/Getty Images</small>

![Point A's curve starts at a maximum while point B's curve starts close to a minimum. Point B's curve is shifted horizontally compared to Point A's curve.](../../../assets/cemc/exponential-and-trigonometric-functions/44709ee3-windmill-graph.svg)

The two sinusoidal functions model the height of points $A$ and $B$, in metres, after the blades have been spinning for $t$ seconds.

The motion of the points $A$ and $B$ are almost identical. They reach the same maximum and minimum heights, they are rotating at the same speed but they are out of phase. One function is a phase shift of the other.

!!! info ""

    Did You Know?

    If two sinusoidal functions with the same period reach their respective maximum and minimum values at the **same time**, the functions are **in phase**.

    If two sinusoidal functions with the same period reach their respective maximum and minimum values at **different times**, the functions are **out of phase**.

### Explore This 3

#### Description

Given $f(x) =\cos(x^\circ)$ or $f(x) =\sin(x^\circ)$ and $g(x)= f(x-h)+k$, how do the properties of $g(x)$ change as the values of $h$ and $k$ change? Consider amplitude, period, equation of the axis, and range.

If $f(x) =\cos(x^\circ)$, observe the change to the graph of $g(x)$ for different values of $h$ and $k$.

**$h=0^\circ$, $k=3$, which gives $g(x) = \cos((x)^\circ) +3$**

![g of x is moved above f of x. Key points of one cycle of g of x = cos(x) + 3 is (0, 4), (90, 3), (180, 2), (270, 3), and (360, 4).](../../../assets/cemc/exponential-and-trigonometric-functions/b24db12b-ET2-03-XT3-1.png)

$h=0^\circ$, $k=-3$**, which gives $g(x) = \cos((x)^\circ) -3$**

![g of x is moved below f of x. Key points of one cycle of g of x = cos(x) minus 3 is (0, negative 2), (90, negative 3), (180, negative 4), (270, negative 3), and (360, negative 2).](../../../assets/cemc/exponential-and-trigonometric-functions/95790d81-ET2-03-XT3-2.png)

$h=180^\circ$, $k=0$​​​​​**, which gives $g(x) = \cos((x-180)^\circ)$**

![g of x is moved to the right of f of x. Key points of one cycle of g of x = cos of quantity x minus 180 degrees is (0, negative 1), (90, 0), (180, 1), (270, 0), and (360, negative 1).](../../../assets/cemc/exponential-and-trigonometric-functions/68c4b208-ET2-03-XT3-3.png)

$h=-270^\circ$, $k=0$**, which gives $g(x) = \cos((x+270)^\circ)$**

![g of x is moved tot he left of f of x. Key points of one cycle of g of x = cos of quantity x + 270 degrees is (0, 0), (90, 1), (180, 0), (270, negative 1), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/26f604dc-ET2-03-XT3-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Translations of Sinusoidal Functions](https://ggbm.at/bdxqz7ft)

### Explore This 3 Summary

You might have noticed in this activity that the value of $k$ affected the range and the equation of the axis of a sinusoidal function. For example, when $k =-1$, the sine function is translated down $1$ unit. The equation of the axis is $y=-1$. The amplitude is $1$, so the minimum is $-1 -1=-2$, and the maximum value is $-1 +1=0$. So the range is $\left\{y\in\mathbb{R}\mid -2\le y\le 0\right\}$.

You might also have noticed that the value of $h$ does not affect

<!-- -->

-   the amplitude,
-   the period,
-   the axis, or
-   the range of a sinusoidal function.

When $h =60$, the function $y=\sin\left(\left(x-60\right)^\circ\right)$, has a phase shift of $60^\circ$ to the right. But all the properties we listed previously are the same as the properties of the base sine function.

When there is a phase shift and a vertical translation, such as $y=\sin\left(\left(x+30\right)^\circ\right)+2$, the equation of the axis is $y =2$, and the range is $\left\{y\in\mathbb{R}\mid 1\le y\le 3\right\}$.

We summarize these findings in the following table:

| Function $y=f\left(\left(x-h\right)^\circ\right)+k$ | Equation of Axis | Range |
| --- | --- | --- |
| $y=\sin\left(x^\circ\right)-1$<br>![The graphs of sin(x) and sin(x) minus 1.](../../../assets/cemc/exponential-and-trigonometric-functions/1df10f51-xt3a-summary-1.svg) | $y=-1$ | $\left\{y\in\mathbb{R}\mid -2\le y\le 0\right\}$ |
| $y=\sin\left(\left(x-60\right)^\circ\right)$<br>![The graphs of sin(x) and sin(x minus 60).](../../../assets/cemc/exponential-and-trigonometric-functions/857d0a68-xt3a-summary-2.svg) | $y=0$ | $\left\{y\in\mathbb{R}\mid -1\le y\le 1\right\}$ |
| $y=\sin\left(\left(x+30\right)^\circ\right)+2$<br>![The graphs of sin(x) and sin(x plus 30) plus 2.](../../../assets/cemc/exponential-and-trigonometric-functions/a4ce4d29-xt3b-summary.svg) | $y=2$ | $\left\{y\in\mathbb{R}\mid 1\le y\le 3\right\}$ |

You might have noticed that under the phase shift and the vertical translation, the image of the origin is the point $\left(h,k\right)$. This is useful to help us identify a key point on the image function.

### Phase Shifts and Vertical Translations of Sinusoidal Functions

Let's summarize the effect of $h$ and $k$ on $y=\sin\left(\left(x-h\right)^\circ\right)+k$ and $y=\cos\left(\left(x-h\right)^\circ\right)+k$.

In the Explore This, we observed that the amplitude is $1$ and the period is $360^\circ$ because these properties are not affected by a phase shift or a vertical translation.

We are going to add the phase shift of $h$ units to our property list. Remember that a phase shift is another name for a horizontal translation. So when $h$ is positive, we shift to the right. And when $h$ is negative, we shift to the left.

The equation of the horizontal axis of a sinusoidal function is $y =k$ since $k$ translates the entire function vertically. As a result, the range is a $\left\{y\in\mathbb{R}\mid k-1\le y\le k+1\right\}$ because the amplitude tells us the function can be at most $1$ unit below or above its axis.

We summarize these findings in the following table:

<table> <thead> <tr> <th>Property</th> <th>&#92;(y=&#92;sin&#92;left(&#92;left(x-h&#92;right)^&#92;circ&#92;right)+k&#92;)</th> <th>&#92;(y=&#92;cos&#92;left(&#92;left(x-h&#92;right)^&#92;circ&#92;right)+k&#92;)</th> </tr> </thead> <tbody> <tr> <th>Amplitude</th> <td>&#92;(1&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <th>Period</th> <td>&#92;(360^&#92;circ&#92;)</td> <td>&#92;(360^&#92;circ&#92;)</td> </tr> <tr> <th>Phase Shift</th> <td> <p>&#92;(h&#92;) units</p> <ul> <li>If &#92;(h&#92;gt0&#92;), shift to the right</li> <li>If &#92;(h&#92;lt 0&#92;), shift to the left</li> </ul> </td> <td> <p>&#92;(h&#92;) units</p> <ul> <li>If &#92;(h&#92;gt0&#92;), shift to the right</li> <li>If &#92;(h&#92;lt 0&#92;), shift to the left</li> </ul> </td> </tr> <tr> <th>Equation of Axis</th> <td>&#92;(y=k&#92;)</td> <td>&#92;(y=k&#92;)</td> </tr> <tr> <th>Range</th> <td>&#92;(&#92;left&#92;{y&#92;in&#92;mathbb{R}&#92;mid k-1&#92;le y&#92;le k+1&#92;right&#92;}&#92;)</td> <td>&#92;(&#92;left&#92;{y&#92;in&#92;mathbb{R}&#92;mid k-1&#92;le y&#92;le k+1&#92;right&#92;}&#92;)</td> </tr> </tbody> </table>

Let's practice some more graphing.

### Example 3

!!! info ""

    For each of the following functions, state the phase shift and the equation of axis, and graph the function on the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$.

    <!-- -->

    a.  $y=\sin\left(\left(x+90\right)^\circ\right)$
    b.  $y=\cos\left(\left(x-120\right)^\circ\right)-2$

#### Solution — Part A

**Phase Shift and Equation of Axis**

For $y=\sin\left(\left(x+90\right)^\circ\right)$, $h = -90$ and $k=0$.

The phase shift is $90^\circ$ to the left and the equation of axis is $y=0$.

**Graph**

To draw the graph, we will begin with the sine function and shift the key points $90^\circ$ to the left.

![The five key points of y = sine x are (0, 0), (90, 1), (180, 0), 270, negative 1), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/48389814-ex3a-1.svg)

Notice that the point at $(360,1)$ is the image of the maximum of the sine function that was beyond the edge of the graph.

![Arrows are drawn from each point to a new point 90 degrees to the left of the original creating the curve of y = sin of quantity x + 90.](../../../assets/cemc/exponential-and-trigonometric-functions/a3604570-ex3a-2.svg)

You might have noticed that the resulting function looks familiar. The sine function shifted $90^\circ$ to the left is the cosine function.

![The five key points are (1, 0), (90, 0), (180, negative 1), (270, 0), and (360, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/fd2d7e5f-ex3a-3.svg)

!!! info ""

    Did You Know?

    $y = \sin(x+90^\circ)$ is equivalent to $y = \cos(x^\circ)$.

#### Solution — Part B

Now let's take a look at $y=\cos\left(\left(x-120\right)^\circ\right)-2$.

**Phase Shift and Equation of Axis**

For $y=\cos\left(\left(x-120\right)^\circ\right)-2$, the phase shift is $120^\circ$ to the right and the equation of axis is $y=-2$.

**Graph**

The base function this time is the cosine function.

![The five key points of y= cos x are (1, 0), (90, 0), (180, negative 1), (270, 0), and (360, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/7bc5d708-ex3b-1.svg)

So we can shift the $y$-intercept $(0, 1)$ to the point $(120 ,-1)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/93ea4475-ex3b-2a.svg)

The $x$-intercept at $90$ is shifted to $(210, -2)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/4a7a6b18-ex3b-2b.svg)

The minimum at $(180, -1)$ is shifted to $(300, - 3)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/65e88278-ex3b-2c.svg)

The next key point will be at $(390,-2)$, which is outside the given domain. But it is visually useful to plot this point for when we draw the graph.

![](../../../assets/cemc/exponential-and-trigonometric-functions/ef6848e3-ex3b-2d.svg)

We have four key points, and a fifth point is needed. So let's go back to the maximum at $(120, -1)$. The key point to the left of it must be $\dfrac{1}{4}$ of a period, or $90^\circ$ away, and it will be at the axis. So the point will be $(30, -2)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/378f58d0-ex3b-2e.svg)

Now we can accurately draw the graph on the domain between $0$ and $360$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/945062c2-ex3b-3.svg)

### Check Your Understanding 3

#### Question — Version 1

Use the function $y=\sin \left((x+90)^{\circ}\right)-2$, to answer the following:

<!-- -->

1.  Determine the phase shift.
2.  Determine the equation of axis.
3.  Determine if the base function is $y=\sin(x^\circ)$ or $y=\cos(x^\circ)$.
4.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y=\sin \left((x+90)^{\circ}\right)-2$.
5.  Graph the base and transformed functions.

#### Answer — Version 1

<!-- -->

1.  The phase shift is $90^{\circ}$ to the left.
2.  The equation of the axis is $y=-2$.
3.  The base function is $y=\sin \left(x^{\circ}\right)$.
4.  The transformed points are $(0, -1)$, $(90, -2)$, $(180, -3)$, $(270, -2)$, and $(360, -1)$.
5.  ![A plot of y = sin(x) and y = the sine of quantity x + 90 all subtract 2.](../../../assets/cemc/exponential-and-trigonometric-functions/1279ad06-ET2-03-CYU3-2.png)

#### Feedback — Version 1

<!-- -->

1.  Since $h=-90$, the phase shift is $90^{\circ}$ to the left.

2.  Since $k=-2$, the equation of the axis is $y=-2$.

3.  The base function is $y=\sin \left(x^{\circ}\right)$.

4.  Consider a graph of the base function $y=\sin \left(x^{\circ}\right)$ with the equation of axis $y = -2$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/69c0dd96-ET2-03-CYU3-1.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

5.  Since $y=\sin \left((x+90)^{\circ}\right)-2$, the key points of a cycle of $y=\sin \left(x^{\circ}\right)$ are shifted $-90^{\circ}$ to the left and $2$ units down.

#### Question — Version 2

Use the function $y=\cos \left((x-30)^{\circ}\right)-\dfrac{9}{4}$, to answer the following:

<!-- -->

1.  Determine the phase shift.
2.  Determine the equation of axis.
3.  Determine if the base function is $y=\sin(x^\circ)$ or $y=\cos(x^\circ)$.
4.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y=\cos \left((x-30)^{\circ}\right)-\dfrac{9}{4}$.
5.  Graph the base and transformed functions.

#### Answer — Version 2

<!-- -->

1.  The phase shift is $30^{\circ}$ to the right.
2.  The equation of the axis is $y=-\dfrac{9}{4}$.
3.  The base function is $y=\cos \left(x^{\circ}\right)$.
4.  The transformed points are $\left(-60, -\dfrac{9}{4}\right)$, $\left(30, -\dfrac{5}{4}\right)$, $\left(120, -\dfrac{9}{4}\right)$, $\left(210, -\dfrac{13}{4}\right)$, and $\left(300, -\dfrac{9}{4}\right)$.
5.  ![A plot of y = cos (x) and y = the cosine of quantity x minus 30 all subtract nine-quarters.](../../../assets/cemc/exponential-and-trigonometric-functions/b25dcd50-ET2-03-CYU3-4.png)

#### Feedback — Version 2

<!-- -->

1.  Since $h=30$, the phase shift is $30^{\circ}$ to the right.

2.  Since $k=-\dfrac{9}{4}$, the equation of the axis is $y=-\dfrac{9}{4}$.

3.  The base function is $y=\cos \left(x^{\circ}\right)$.

4.  Consider a graph of the base function $y=\cos \left(x^{\circ}\right)$ with the equation of axis $y=-\dfrac{9}{4}$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/78dee412-ET2-03-CYU3-3.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

5.  Since $y=\cos \left((x-30)^{\circ}\right)-\dfrac{9}{4}$, the key points of a cycle of $y=\cos \left(x^{\circ}\right)$ are shifted $30^{\circ}$ to the right and $\dfrac{9}{4}$ units down.

#### Interactive Version

[Graphing Sinusoidal Functions](https://ggbm.at/em68qdum)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   For $y=a\sin\left(x^\circ\right)$ and $y=a\cos\left(x^\circ\right)$, $a\neq 0$,

        <!-- -->

        -   there is a vertical stretch of the base function by a factor of $\lvert a\rvert$;
        -   if $a\lt0$, there is also a reflection of the base function in the $x$-axis;
        -   the amplitude is $\lvert a\rvert$; and
        -   the range is $\left\{y\in\mathbb{R} \mid -\lvert a\rvert \le y \le\lvert a\rvert\right\}$.

    -   For $y=\sin\left(bx^\circ\right)$ and $y=\cos\left(bx^\circ\right)$, $b\neq 0$,

        <!-- -->

        -   there is a horizontal stretch of the base function by a factor of $\dfrac1{\lvert b\rvert}$;

        -   if $b\lt0$, there is also a reflection in the $y$-axis;

            <!-- -->

            -   for a sine function, this looks the same as a reflection in the $x$-axis;
            -   for a cosine function, this looks the same as no reflection;

        -   the period is $\dfrac{360^\circ}{\lvert b\rvert}$.

    -   For $y=\sin\left(\left(x-h\right)^\circ\right)+k$ and $y=\cos\left(\left(x-h\right)^\circ\right)+k$,

        <!-- -->

        -   the phase shift is $h$ units.

            <!-- -->

            -   If $h\lt0$, the shift is to the left.
            -   If $h\gt0$, the shift is to the right.

        -   the equation of axis is $y=k$.

        -   the range is $\left\{y\in\mathbb{R} \mid k-1 \le y \le k+1\right\}$.

    -   When graphing a sinusoidal function,

        <!-- -->

        -   the properties can be used to identify $5$ key points of one cycle (the maximum, minimum, and axis points) and repeat the cycle on the desired domain;
        -   the key points divide a cycle into $4$ equal parts.

### Take It With You

Given $y=-2\sin\left(3\left(x-60\right)^\circ\right)+4$.

<!-- -->

a.  Complete the table of properties.

    | Property | $y=-2\sin\left(3\left(x-60\right)^\circ\right)+4$ |
    | --- | --- |
    | Maximum |   |
    | Minimum |   |
    | Amplitude |   |
    | Period |   |
    | Phase Shift |   |
    | Equation of Axis |   |
    | Range |   |

b.  Graph $y=-2\sin\left(3\left(x-60\right)^\circ\right)+4, 0\le x \le 720$.

## Explore This 1

### Explore This 1

#### This review item is taken from* Vertical Refections, Stretches, and Compressions.

<div class="applet" style="aspect-ratio: 818 / 481"><iframe src="https://www.geogebra.org/material/iframe/id/mbgusc2u/width/818/height/481/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/mbgusc2u)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/mbgusc2u](https://ggbm.at/mbgusc2u)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Vertical Refections, Stretches, and Compressions.

<div class="applet" style="aspect-ratio: 850 / 623"><iframe src="https://www.geogebra.org/material/iframe/id/tc7dpzp8/width/850/height/623/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/tc7dpzp8)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/tc7dpzp8](https://ggbm.at/tc7dpzp8)</small>

## Explore This 2

### Explore This 2

#### This review item is taken from* Horizontal Reflections, Stretches, and Compressions.

<div class="applet" style="aspect-ratio: 820 / 481"><iframe src="https://www.geogebra.org/material/iframe/id/fbhcujw4/width/820/height/481/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/fbhcujw4)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/fbhcujw4](https://ggbm.at/fbhcujw4)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Horizontal Reflections, Stretches, and Compressions.

<div class="applet" style="aspect-ratio: 800 / 626"><iframe src="https://www.geogebra.org/material/iframe/id/g8umdhrq/width/800/height/626/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/g8umdhrq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/g8umdhrq](https://ggbm.at/g8umdhrq)</small>

## Explore This 3

#### This review item is taken from* Phase Shifts and Vertical Translations.

### Explore This 3

<div class="applet" style="aspect-ratio: 820 / 474"><iframe src="https://www.geogebra.org/material/iframe/id/bdxqz7ft/width/820/height/474/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/bdxqz7ft)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/bdxqz7ft](https://ggbm.at/bdxqz7ft)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Phase Shifts and Vertical Translations.

<div class="applet" style="aspect-ratio: 821 / 612"><iframe src="https://www.geogebra.org/material/iframe/id/em68qdum/width/821/height/612/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/em68qdum)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/em68qdum](https://ggbm.at/em68qdum)</small>

## Exercises

1.  Graph each set of sinusoidal functions on the same grid, $-360\le x\le360$.

    <!-- -->

    a.  $y=\sin\left(x^\circ\right)$, $y=4\sin\left(x^\circ\right)$, $y=-3\sin\left(x^\circ\right)$, $y=\dfrac52\sin\left(x^\circ\right)$
    b.  $y=\cos\left(x^\circ\right)$, $y=\dfrac12\cos\left(x^\circ\right)$, $y=2\cos\left(x^\circ\right)$, $y=-5\cos\left(x^\circ\right)$
    c.  $y=\sin\left(x^\circ\right)$, $y=\sin\left(\left(x-90\right)^\circ\right)$, $y=\sin\left(\left(x-90\right)^\circ\right)+5$
    d.  $y=\cos\left(x^\circ\right)$, $y=\cos\left(\left(x+45\right)^\circ\right)$, $y=\cos\left(\left(x+45\right)^\circ\right)-2$

2.  The function $g\left(x\right)$ is a transformation of the function $f\left(x\right)$.

    <!-- -->

    a.  Explain why vertical reflections, stretches, and compressions of $f\left(x\right)$ will result in $g\left(x\right)$ having the same $x$-intercepts as $f\left(x\right)$ but possibly a different $y$-intercept.
    b.  Explain why horizontal reflections, stretches, and compressions of $f\left(x\right)$ will result in $g\left(x\right)$ having the same $y$-intercept as $f\left(x\right)$ but possibly different $x$-intercept(s).

3.  Fill in the blanks.

    <!-- -->

    a.  For the function $y=3\sin\left(x^\circ\right)$, the maximum value is , the minimum value is , and the period is .
    b.  For the function $y=\sin\left(3x^\circ\right)$, the maximum value is , the minimum value is and the period is .
    c.  For the function $y=\cos\left(\left(x+30\right)^\circ\right)$, a cycle beginning at $\left(-30,1\right)$ will end at ( , ) and the equation of the axis is .
    d.  For the function $y=\cos\left(\left(x-60\right)^\circ\right)+6$, a cycle beginning at $\left(60,7\right)$ will end at ( , ) and the equation of the axis is .

4.  <!-- -->

    a.  The function $g\left(x\right)$ is a transformation of the function $f\left(x\right)$ so that $g\left(x\right)=af\left(bx\right)$, $a,b\in\mathbb{R}$.

        Explain why a vertical stretch occurs when $a\gt1$, but a horizontal compression occurs when $b\gt1$.

    b.  Explain why $y=\sin\left(x\right)$ is known as an odd function, and why $y=\cos\left(x\right)$ is known as an even function. Specifically, why do you think that these specific words are used?

5.  Consider the graphs of each function.

    <!-- -->

    -   $y = \sin\left(-x^\circ\right)$
    -   $y = \sin\left(\left(x-90\right)^\circ\right)$
    -   $y = \sin\left(\left(x+90\right)^\circ\right)$
    -   $y = \sin\left(\left(x-180\right)^\circ\right)$
    -   $y = \sin\left(\left(x+180\right)^\circ\right)$
    -   $y = -\sin\left(\left(x-180\right)^\circ\right)$
    -   $y = \cos\left(-x^\circ\right)$
    -   $y = \cos\left(\left(x-90\right)^\circ\right)$
    -   $y = \cos\left(\left(x+90\right)^\circ\right)$
    -   $y = \cos\left(\left(x-180\right)^\circ\right)$
    -   $y = \cos\left(\left(x+180\right)^\circ\right)$
    -   $y = -\cos\left(\left(x+90\right)^\circ\right)$

    Sort the functions into row B of the table so that the functions in row B have the same graph of the function in row A.

    | A | $y = \sin\left(x^\circ\right)$ | $y = -\sin\left(x^\circ\right)$ | $y = \cos\left(x^\circ\right)$ | $y = -\cos\left(x^\circ\right)$ |
    | --- | --- | --- | --- | --- |
    | **B** |   |   |   |   |

6.  <!-- -->

    a.  Explain why the horizontal distance between any $5$ consecutive key points can be found by dividing the period by $4$.
    b.  All sinusoidal functions are comprised of infinitely many points in a cycle. Why do we focus on repetitions of only $5$ of them to examine the properties of these functions, and then to graph them?

7.  <!-- -->

    a.  Determine a sine function equation for each of the three curves in the graph.

        <!-- -->

        i.  ![A cycle passes through points (0, 0), (90, negative 4), (180, 0), (270, 4), and (360, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/9d2e159b-Q7-1.svg)
        ii. ![A cycle passes through points (negative 30, negative 1), (60, 0), (150, 1), (230, 0), and(320, negative 1).](../../../assets/cemc/exponential-and-trigonometric-functions/644b340e-Q7-2.svg)
        iii. ![A cycle passes through points (0, negative 2), (90, negative 1), (180, negative 2), (270, negative 3), and (360, negative 2).](../../../assets/cemc/exponential-and-trigonometric-functions/4b6f293c-Q7-3.svg)

    b.  Determine a cosine function equation for each of the three curves in the graph.

        <!-- -->

        i.  ![A cycle passes through points (0, 1), (30, 0), (60, negative 1), (90, 0), and (120, 3).](../../../assets/cemc/exponential-and-trigonometric-functions/2c97da50-Q7-4.svg)
        ii. ![A cycle passes through points (0, 2.5), (90, 0), (180, 1.5), (270, 0.5), and (360, 1.5).](../../../assets/cemc/exponential-and-trigonometric-functions/db9a3de7-Q7-5.svg)
        iii. ![A cycle passes through the following points (negative 240, 0), (negative 150, negative 1), (negative 60, negative 2), (30, negative 1), and (120, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/b6897a58-Q7-6.svg)

8.  <!-- -->

    a.  The function $g\left(x\right)$ is a transformation of the cosine function, $g\left(x\right)=\cos\left(bx^\circ\right)$, $b\in\mathbb{R}$. Explain what would happen to $g\left(x\right)$ as the value of $b$ approaches $0$.
    b.  What happens to the graph of $g\left(x\right)$ when $b=0$?
    c.  The function $h\left(x\right)$ is a transformation of the sine function, $h\left(x\right)=a\sin\left(b\left(x-h\right)^\circ\right)+k$. What will the graph of $h\left(x\right)$ look like when $b=0$?

9.  Given $f\left(x\right)=-3\sin\left(x^\circ\right)+4$ and $g\left(x\right)=\cos\left(2\left(x-60\right)^\circ\right)$.

    <!-- -->

    a.  Sketch the graphs of $f\left(x\right)$, $g\left(x\right)$, and $h\left(x\right)=f\left(x\right)+g\left(x\right)$ on the same axes, $-180\le x \le720$.
    b.  Explain why $h\left(x\right)$ is a periodic function.
    c.  Use the graph in part a) to estimate the properties of $h\left(x\right)$: maximum value, minimum value, amplitude, period, equation of axis, domain, and range.

??? success "Answers"

    1.  <!-- -->

        a.  $y=\sin\left(x^\circ\right)$, $y=4\sin\left(x^\circ\right)$, $y=-3\sin\left(x^\circ\right)$, and $y=\dfrac52\sin\left(x^\circ\right)$ are plotted on the same graph.

            ![The functions all cross the x-axis at 0 and then every 180 degrees before and after.](../../../assets/cemc/exponential-and-trigonometric-functions/63c5774c-Q1a.svg)

        b.  $y=\cos\left(x^\circ\right)$, $y=\dfrac12\cos\left(x^\circ\right)$, $y=2\cos\left(x^\circ\right)$, and $y=-5\cos\left(x^\circ\right)$ are plotted on the same graph.

            ![The functions all cross the x-axis at 90 and then every 180 degrees before and after.](../../../assets/cemc/exponential-and-trigonometric-functions/9a504138-Q1b.svg)

        c.  $y=\sin\left(x^\circ\right)$, $y=\sin\left(\left(x-90\right)^\circ\right)$, and $y=\sin\left(\left(x-90\right)^\circ\right)+5$ are plotted on the same graph.

            ![](../../../assets/cemc/exponential-and-trigonometric-functions/b2416c41-Q1c.svg)

        d.  $y=\cos\left(x^\circ\right)$, $y=\cos\left(\left(x+45\right)^\circ\right)$, and $y=\cos\left(\left(x+45\right)^\circ\right)-2$ are plotted on the same graph.

            ![](../../../assets/cemc/exponential-and-trigonometric-functions/7e34b6bd-Q1d.svg)

    2.  See solutions for details.

    3.  <!-- -->

        a.  $3$, $-3$, $360^\circ$
        b.  $1$, $-1$, $120^\circ$
        c.  $330$, $1$, $y=0$
        d.  $420$, $7$, $y=6$

    4.  See solutions for details.

    5.  &nbsp;

        | $y = \sin\left(x^\circ\right)$ | $y = -\sin\left(x^\circ\right)$ | $y = \cos\left(x^\circ\right)$ | $y = -\cos\left(x^\circ\right)$ |
        | --- | --- | --- | --- |
        | $y = -\sin\left(\left(x-180\right)^\circ\right)$<br>$y = \cos\left(\left(x-90\right)^\circ\right)$<br>$y = -\cos\left(\left(x+90\right)^\circ\right)$ | $y = \sin\left(-x^\circ\right)$<br>$y = \sin\left(\left(x-180\right)^\circ\right)$<br>$y = \sin\left(\left(x+180\right)^\circ\right)$<br>$y = \cos\left(\left(x+90\right)^\circ\right)$ | $y = \cos\left(-x^\circ\right)$<br>$y = \sin\left(\left(x+90\right)^\circ\right)$ | $y = \sin\left(\left(x-90\right)^\circ\right)$<br>$y = \cos\left(\left(x-180\right)^\circ\right)$<br>$y = \cos\left(\left(x+180\right)^\circ\right)$ |

    6.  See solutions for details.

    7.  <!-- -->

        a.  <!-- -->

            i.  $y = -4\sin\left(x^\circ\right)$
            ii. $y = \sin\left(\left(x-60\right)^\circ\right)$
            iii. $y = \sin\left(x^\circ\right) - 2$

        b.  <!-- -->

            i.  $y = \cos\left(3x^\circ\right)$
            ii. $y = \cos\left(x\right) + 1.5$
            iii. $y = \cos\left(\left(x-120\right)^\circ\right) - 1$

    8.  <!-- -->

        a.  As the value of $b$ approaches $0$, the period of $g\left(x\right)$ increases.
        b.  Horizontal line, $g\left(x\right)=1$
        c.  Horizontal line, $h\left(x\right)=k$

    9.  <!-- -->

        a.  The graphs of $f\left(x\right)=-3\sin\left(x^\circ\right)+4$, $g\left(x\right)=\cos\left(2\left(x-60\right)^\circ\right)$, and $h\left(x\right)=f\left(x\right)+g\left(x\right)$ are plotted.

            ![h of x still has cycles but it is no longer a continuous curve, it has more frequent peaks and valleys than either f of x or g of x.](../../../assets/cemc/exponential-and-trigonometric-functions/1156d110-Q9.svg)

        b.  The $y$-values of the graph of $h\left(x\right)$ appear to repeat at regular intervals.

        c.  Values are approximate:

            <!-- -->

            -   maximum value $7.8$
            -   minimum value $0.9$
            -   amplitude $3.45$
            -   period $360^\circ$
            -   equation of axis $y=4.35$
            -   domain $\left\{x\mid x\in\mathbb{R}\right\}$
            -   range $\left\{y\in\mathbb{R}\mid0.9\le y\le 7.8\right\}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Vertical reflections, stretches, and compressions determine the shape of the graph of $g\left(x\right)$ by altering the distance from the $x$-axis of all points on the graph of $f\left(x\right)$ by multiplication. As a result, the distance of a $y$-intercept of $f\left(x\right)$ from the $x$-axis will be affected, unless it is at the origin. If they exist, $x$-intercepts of $f\left(x\right)$ are on the $x$-axis and their distances to the $x$-axis is $0$. All scalar multiples of this distance will remain $0$.
        b.  Horizontal reflections, stretches, and compressions affect the shape of the graph of $g\left(x\right)$ by altering the distance from the $y$-axis of all points on the graph of $f\left(x\right)$ by multiplication. As a result, the distance of $x$-intercepts of $f\left(x\right)$ from the $y$-axis will be affected. The only exception is when $f\left(x\right)$ passes through the origin; this point remains unchanged.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The value of $a$, $a\gt1$, alters the vertical distance of $f\left(x\right)$ from the $x$-axis by a factor $a$. Since $a\gt1$, the resulting vertical distance will always be greater than the original. For example, when $a= 2$, for the same $x$-value, the points of $g\left(x\right)$ will be double the distance that the points on $f\left(x\right)$ will be from the $x$-axis. Visually, the increase in these vertical distances appear as a stretch.

            The value of $b$, $b\gt1$, changes the inputs of $f\left(x\right)$ by a factor of $\dfrac1b$. Since $b\gt1$, the resulting input, $bx$, will always be less than the original input, $x$. Visually, the decrease in these inputs appears as a horizontal compression.

        b.  The sine function behaves like power functions that have odd exponents, such as $y=x$, $y=x^3$, $y=x^5$. Inputting a positive $x$-value to these functions and inputting the opposite negative $x$-value will result in $y$-values with opposite signs. Graphically, this appears as a reflection in the both the $x$- and $y$-axes. Alternatively, odd functions can be thought of as functions that, when rotated $180^\circ$ about the origin, end up producing exactly the same graph.

            The cosine function behaves like power functions that have even exponents, such as $y=x^2$ or $y=x^4$. Inputting a positive $x$-value to these functions and inputting the opposite negative $x$-value will result in the $y$-values. Graphically, this appears as a symmetrical reflection in the $y$-axis. The reflected function ends up to be the same as the original function.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The horizontal axis for the graph of the sine or cosine function is the measure of the standard position angle of the terminal arm. The maximum and minimum key points of the sine or cosine functions occur when the terminal arm coincides with the $y$-axis and the axis key points occur when the terminal arm coincides with the $x$-axis. These happen every quarter rotation of the terminal arm.

        b.  Some of the first properties learned about functions included the $x$ and $y$-intercepts since they are easy to identify on a graph. The axis key points play the role of $x$-intercepts for sinusoidal functions.

            In order to smoothly and accurately draw trigonometric functions, knowing the location and height of maximum and minimum points are useful in determining the range of the function, without having to create a table of values for a number of different points within each period of the function.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  As the value of $b$ approaches $0$, the period of $g\left(x\right)$ increases.

        b.  The graph of $g\left(x\right)$ is the horizontal line $y=1$ when $b=0$ because

            $$
            \begin{align*} g\left(x\right)&=\cos\left(0x^\circ\right)\\&=\cos\left(0^\circ\right)\\&=1\end{align*}
            $$

        c.  When $b=0$,

            $$
            \begin{align*} h\left(x\right)&=a\sin\left(b\left(x-h\right)^\circ\right)+k\\ &=a\sin\left(0\left(x-h\right)^\circ\right)+k\\ &=a\sin\left(0^\circ\right)+k\\ &=a\left(0\right)+k\\&=k \end{align*}
            $$

            The graph of $h\left(x\right)$ is the horizontal line $y=k$.

    9.  There is no solution provided for this question.
