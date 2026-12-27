---
title: "Lesson 2: The Sine and Cosine Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/165/assignments/1268"
course: "Exponential and Trigonometric Functions"
---

# Lesson 2: The Sine and Cosine Functions

## Let's Start Thinking

### Liquids, Sound, and Light

What do liquids, sound, and light all have in common? They travel in waves.

Looking closely at a lake or a cup of water, you might have noticed that the liquid may not be perfectly flat but has regular variations in the height of its surface. The height of these waves can be modeled mathematically using periodic functions.

[:material-image-outline: Figure: A glass of water. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-02/ET2-02-P1/water.jpg){ .figure-link }

<small>Sources: Water - NickS/E+/Getty Images</small>

Have you ever heard a horn and thought, that's a big truck? Or that's a little car? Many places require trucks to have low pitched, loud horns so that others can more easily recognize that a large vehicle is approaching. The higher the pitch you hear, the shorter the wavelengths for that sound.

[:material-image-outline: Figure: An SUV and an 18-wheeler driving along a road. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-02/ET2-02-P1/vehicles.jpg){ .figure-link }

<small>Source: Vehicles - WendellandCarolyn/iStock/Getty Images</small>

Refracting a beam of light through a prism shows us red light, which has wavelengths that are almost twice as long as those of violet light.

[:material-image-outline: Figure: A beam of light refracted through a prism resulting in a rainbow. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-02/ET2-02-P1/prism.jpg){ .figure-link }

<small>Source: Prism - malerapaso/iStock/Getty Images</small>

### Sinusoidal Functions

!!! info ""

    Did You Know?

    Wave functions belong to a family called sinusoidal functions. They are transformations of the functions $y=\sin\left(x^\circ\right)$ and $y=\cos\left(x^\circ\right)$.

In this lesson, we will explore and define these two functions. They are fundamental to understanding the behaviour of liquids, sound, light, and many other real-world phenomena.

!!! abstract "Lesson goals"

    <!-- -->

    -   Connect the coordinates of points on the unit circle to the numerical and graphical representations of the sine function and the cosine function.
    -   Identify key properties of the sine and cosine functions, such as amplitude, period, and axis.

### Try This 1: Investigate the Sine Function

<!-- -->

a.  Complete the table of values.

    | $x$ | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ | $210$ | $240$ | $270$ | $300$ | $330$ | $360$ |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | $y=\sin\left(x^\circ\right)$ |   |   |   |   |   |   |   |   |   |   |   |   |   |

b.  Graph the function $y=\sin\left(x^\circ\right)$ on the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$.

c.  Predict the appearance of the graph of $y=\sin\left(x^\circ\right)$ for the domain $\left\{x\in\mathbb{R}\mid-360\leq x \leq 720\right\}$.

### Try This 2: Investigate the Cosine Function

<!-- -->

a.  Complete the table of values and graph the function $y=\cos\left(x^\circ\right)$ on the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$.

    | $x$ | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ | $210$ | $240$ | $270$ | $300$ | $330$ | $360$ |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | $y=\cos\left(x^\circ\right)$ |   |   |   |   |   |   |   |   |   |   |   |   |   |

b.  Predict the appearance of the graph of $y=\cos\left(x^\circ\right)$ for the domain $\left\{x\in\mathbb{R}\mid-360\leq x \leq 720\right\}$.

!!! info ""

    Did You Know?

    Two units of measure for angles are degrees and radians.

    Radian measure is used in higher mathematics because it allows some trigonometric identities to be written in simpler forms.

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

## The Sine Function

### Try This 1 Revisited: Investigate the Sine Function

!!! info ""

    <!-- -->

    a.  Complete the table of values.

        | $x$ | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ | $210$ | $240$ | $270$ | $300$ | $330$ | $360$ |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        | $y=\sin\left(x^\circ\right)$ |   |   |   |   |   |   |   |   |   |   |   |   |   |

    b.  Graph the function $y=\sin\left(x^\circ\right)$ on the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$.

    c.  Predict the appearance of the graph of $y=\sin\left(x^\circ\right)$ for the domain $\{x\in\mathbb{R}\mid-360\le x\le720\}$.

#### Solution — Part A

We can determine the exact value of the sine ratios for these special angles or we can use a calculator to find the decimal approximations.

!!! info ""

    Recall

    In a $30^\circ - 60^\circ - 90^\circ$ triangle, the side lengths are in the ratio $1:\sqrt{3}:2$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/75f59e3e-half-equilateral.svg)

| $x$ | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ | $210$ | $240$ | $270$ | $300$ | $330$ | $360$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Exact value of<br>$y=\sin\left(x^\circ\right)$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{1}{2}$ | $0$ | $-\dfrac{1}{2}$ | $-\dfrac{\sqrt{3}}{2}$ | $-1$ | $-\dfrac{\sqrt{3}}{2}$ | $-\dfrac{1}{2}$ | $0$ |
| Decimal value of<br>$y=\sin\left(x^\circ\right)$ | $0$ | $0.5$ | $\approx 0.87$ | $1$ | $\approx 0.87$ | $0.5$ | $0$ | $-0.5$ | $\approx -0.87$ | $-1$ | $\approx -0.87$ | $-0.5$ | $0$ |

#### Solution — Part B

Plotting the points and connecting them with a smooth curve, the graph of $y=\sin\left(x^\circ\right)$, $0\leq x \leq 360$, is shown.

![](../../../assets/cemc/exponential-and-trigonometric-functions/1716e7ce-sine-1.svg)

#### Solution — Part C

!!! info ""

    When two angles in standard position share the same terminal arm, they are called **coterminal angles**.

Every angle in standard position beyond the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$ is coterminal to an angle between $0$ and $360$ so the pattern of their sine ratios is repeated for the intervals $-360\leq x \leq 0$ and $360 \leq x \leq 720$. The graph on the expanded domain is shown.

![](../../../assets/cemc/exponential-and-trigonometric-functions/611c6f0f-sine-2.svg)

### Properties of Periodic Functions

The sine function is a periodic function.

Recall these properties used to describe periodic functions.

!!! info ""

    For a periodic function, the horizontal distance from the beginning of a cycle to the end of the cycle is called the **period**, $p$.\
    Note: Any point of a periodic function can be used as the beginning of a cycle.

    The **axis** of a periodic function is the horizontal line halfway between the maximum value and the minimum value of the function.

    **Equation of the Axis**: $y=\dfrac{\text{Maximum}+\text{Minimum}}{2}$

    **Amplitude** of a periodic function is half the distance between the maximum and minimum values.

    $$
    \text{Amplitude}=\dfrac{\text{Maximum}-\text{Minimum}}{2}
    $$

Let's explore the connections between the unit circle and the properties of the function $y=\sin\left(x^\circ\right)$.

### Explore This 1

#### Description

How is point $P$ on the unit circle related to the point $P^{\prime}$ on the graph of $y=\sin (x)$? Consider the period, axis, and amplitude of $y=\sin (x)$.

Observe the graph for different values of $\theta$.

$\theta = 90^\circ$

![On the graph of y = sin x degrees, P prime is (90 degrees, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/86551231-ET2-02-XT1-90.png)![On the unit circle, move theta degrees counterclockwise to point P(0, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/a6efad3f-ET2-02-XT1-2-90.png)

$\theta = 240^\circ$

![On the graph of y = sin x degrees, P prime is (240 degrees, negative 0.87).](../../../assets/cemc/exponential-and-trigonometric-functions/94d635d9-ET2-02-XT1-240.png)![On the unit circle, move theta degrees counterclockwise to point P(negative 0.5, negative 0.87).](../../../assets/cemc/exponential-and-trigonometric-functions/2b0c33ff-ET2-02-XT1-2-240.png)

$\theta = 360^\circ$

![On the graph of y = sin x degrees, P prime is (360 degrees, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/077bda5a-ET2-02-XT1-360.png)![On the unit circle, move theta degrees counterclockwise to point P(1, 0). Note we've returned to the starting position.](../../../assets/cemc/exponential-and-trigonometric-functions/54e4d50c-ET2-02-XT1-2-360.png)

$\theta = 540^\circ$

![On the graph of y = sin x degrees, P prime is (540 degrees, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/e5c0fa94-ET2-02-XT1-540.png)![On the unit circle, move theta degrees counterclockwise to point P(negative 1, 0). Note we've made a full rotation and then some on the unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/a1c57794-ET2-02-XT1-2-540.png)

$\theta = 720^\circ$

![On the graph of y = sin x degrees, P prime is (720 degrees, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/c462ef24-ET2-02-XT1-720.png)![On the unit circle, move theta degrees counterclockwise to point P(1, 0). Note we've made a two full rotations on the unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/7faecc13-ET2-02-XT1-2-720.png)

$\theta = -150^\circ$

![On the graph of y = sin x degrees, P prime is (negative 150 degrees, negative 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/dd589006-ET2-02-XT1--150.png)![On the unit circle, move theta degrees clockwise to point P(negative 0.87, negative 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/338fd572-ET2-02-XT1-2--150.png)

$\theta = -630^\circ$

![On the graph of y = sin x degrees, P prime is (negative 630 degrees, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/fb01c8d0-ET2-02-XT1--630.png)![On the unit circle, move theta degrees clockwise to point P(0, 1). Note we've made a full rotation and then some on the unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/fe8c6dbd-ET2-02-XT1-2--630.png)

$\theta = -720^\circ$

![On the graph of y = sin x degrees, P prime is (negative 720 degrees, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/dbc9fb68-ET2-02-XT1--720.png)![On the unit circle, move theta degrees clockwise to point P(1, 0). Note we've made two full rotations on the unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/27f2a0e0-ET2-02-XT1-2--720.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Exploring the Relationship Between the Sine Curve and the Unit Circle](https://ggbm.at/eykdcpfv)

### Explore This 1 Summary

Here are some values of $\theta$ and the corresponding coordinates of $P'$ and $P$ that you may have encountered in the Explore This activity. Take a moment to examine the table, look for patterns, and connect them to your own observations.

| $\theta$ | Coordinates of $P'$<br>on $y=\sin\left(x^\circ\right)$ | Coordinates of $P$<br>on Unit Circle |
| --- | --- | --- |
| $-270^\circ$ | $\left(-270,1\right)$ | $\left(0,1\right)$ |
| $-30^\circ$ | $\left(-30,-0.5\right)$ | $\left(\approx0.87,-0.5\right)$ |
| $180^\circ$ | $\left(180,0\right)$ | $\left(-1,0\right)$ |
| $630^\circ$ | $\left(630,-1\right)$ | $\left(0,-1\right)$ |

You might have noticed that the angle $\theta$ in the unit circle is equal to the $x$-coordinate of $P'$ on the function $y=\sin\left(x^\circ\right)$.

| $\theta$ | Coordinates of $P'$<br>on $y=\sin\left(x^\circ\right)$ |
| --- | --- |
| $-270^\circ$ | $\left(-270,1\right)$ |
| $-30^\circ$ | $\left(-30,-0.5\right)$ |
| $180^\circ$ | $\left(180,0\right)$ |
| $630^\circ$ | $\left(630,-1\right)$ |

You might also have noticed that the $y$-coordinate of $P'$ is equal to the $y$-coordinate of $P$ on the unit circle.

| Coordinates of $P'$<br>on $y=\sin\left(x^\circ\right)$ | Coordinates of $P$<br>on Unit Circle |
| --- | --- |
| $\left(-270,1\right)$ | $\left(0,1\right)$ |
| $\left(-30,-0.5\right)$ | $\left(\approx0.87,-0.5\right)$ |
| $\left(180,0\right)$ | $\left(-1,0\right)$ |
| $\left(630,-1\right)$ | $\left(0,-1\right)$ |

Both $y$-coordinates represent the sine ratio of the angle.

Looking at the graph of the sine function, you might have noticed that the angle is the independent variable and the sine ratio is the dependent variable.

![](../../../assets/cemc/exponential-and-trigonometric-functions/4d71758a-xt-summary-1.svg)

It is a periodic function with a period of $360^\circ$ for one full revolution around the unit circle.

![](../../../assets/cemc/exponential-and-trigonometric-functions/b91d08b3-xt-summary-2.svg)

The sine function has a maximum $y$-value of $1$ and a minimum value of $-1$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/cca444db-xt-summary-4.svg)

These are two units apart. So its amplitude is half this distance or $1$ unit.

![](../../../assets/cemc/exponential-and-trigonometric-functions/ed30ab54-xt-summary-5.svg)

The axis of the sine function is the horizontal $x$-axis because it is halfway between the maximum and the minimum. The equation of the axis is $y=0$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/59e53e6f-xt-summary-6.svg)

We summarize these findings in a table:

| Property | $y=\sin\left(x^\circ\right)$ |
| --- | --- |
| Period | $360^\circ$ |
| Maximum value | $1$ |
| Minimum value | $-1$ |
| Amplitude | $1$ |
| Equation of Axis | $y=0$ |

### Domain and Range of the Sine Function

Now that we have identified the periodic properties of the sine function, let's examine some other properties that apply to all functions. We can identify the domain and range of a function by reasoning what inputs and outputs are possible for the equation $y=\sin\left(x^\circ\right)$.

The domain of $y=\sin\left(x^\circ\right)$ is the set of all $x$ that are elements of the real numbers. That is, $\left\{x\mid x\in\mathbb{R}\right\}$.

**Algebraic Reasoning**

<!-- -->

-   The sine ratio can be found for any angle that is positive, negative, or $0$ so the input angle can be any real number, in degrees.

The range of $y=\sin\left(x^\circ\right)$ is the set of all $y$ that are elements of the real numbers, such that $-1\le y\le 1$. That is, $\left\{y\in\mathbb{R}\mid-1\le y\le 1\right\}$.

**Algebraic Reasoning**

<!-- -->

-   The sine ratio of an angle in standard position is the $y$-coordinate of the point where the terminal arm intersects the unit circle. The coordinates of all points on the unit circle are at least $-1$ and at most $1$.

We can also identify the domain and range of a function by examining its graph.

![The graph of sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/3e1e58e0-sine-behaviour.svg)

The domain of $y=\sin\left(x^\circ\right)$ is $\left\{x\mid x\in\mathbb{R}\right\}$.

**Graphical Reasoning**

<!-- -->

-   The graph continues infinitely into the positive and negative $x$-values even though we only see part of the graph on our page.

The range of $y=\sin\left(x^\circ\right)$ is $\left\{y\in\mathbb{R}\mid-1\le y\le 1\right\}$.

**Graphical Reasoning**

<!-- -->

-   The graph has a maximum $y$-value of $1$ and a minimum $y$-value of $-1$, so the range must be between these two numbers.

### Behaviour of the Sine Function

Knowing when a function is increasing or decreasing is important to understanding when the function will reach a highest or a lowest point. Tracing a function from left to right, the function will be decreasing just before it reaches a minimum.

![The period 90 to 270 is highlighted. The function is decreasing on this interval.](../../../assets/cemc/exponential-and-trigonometric-functions/ed7af108-sine-behaviour-increase-decrease-2.svg)

Then the function will begin increasing just after.

![The period 270 to 450 is highlighted. The function is increasing on this interval.](../../../assets/cemc/exponential-and-trigonometric-functions/9ccc8272-sine-behaviour-increase-decrease-2b.svg)

The sine function is increasing on $\left\{x\in\mathbb{R}\mid -90 \lt x \lt 90\right\}$.

![The period negative 90 to 90 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/d7dcf3b5-sine-behaviour-increase-decrease-3.svg)

Since the sine function has a period of $360^\circ$, the function will also be increasing on all the intervals obtained by adding $360 n,~n\in\mathbb{Z}$.

![The periods of increase are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/1aa715a6-sine-behaviour-increase-decrease-4.svg)

The sine function ​​​​​​is decreasing on $\left\{x\in\mathbb{R}\mid 90 \lt x \lt 270\right\}$.

![The period 90 to 270 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/f693ff7a-sine-behaviour-increase-decrease-5.svg)

And all intervals obtained by adding $360 n,~n\in\mathbb{Z}$.

![The periods of decrease are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/9328a7f0-sine-behaviour-increase-decrease-6.svg)

**Unit Circle Reasoning**

Thinking about the unit circle can help us to understand why this is. Recall that the sine ratio is equal to the $y$-coordinate of points on the unit circle.

![The unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/7f35c96b-unit-circle-reasoning-1.svg)

As the angle increases and the terminal arm of the angle rotates through Quadrants Ⅳ and Quadrant Ⅰ, we rotate up the right side of the unit circle and its $y$-coordinate increases.

![The circle has been highlighted from y equals negative 1 to y equals 1.](../../../assets/cemc/exponential-and-trigonometric-functions/2806bb4b-unit-circle-reasoning-2.svg)

The decreasing reason is the opposite of the increasing reason. As the angle increases and the terminal arm rotates through Quadrant Ⅱ and Quadrant Ⅲ, we rotate down the left side of the circle and the $y$-coordinates decrease.

![The circle has been highlighted from y equals 1 to y equals negative 1.](../../../assets/cemc/exponential-and-trigonometric-functions/8fc2ef66-unit-circle-reasoning-3.svg)

**Graphical Reasoning**

Looking at the graph can also help us to identify the intervals of increasing and decreasing.

![The graph of sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/05ff2a75-sine-behaviour-increase-decrease-graph-1.svg)

The $y$-value sincrease from the minimum point at $x =-90$ to the nearest maximum point to its right where $x=90$.

![The period negative 90 to 90 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/c9a7ccbe-sine-behaviour-increase-decrease-graph-2.svg)

Since the period of the sine function is $360^\circ$, if we add $360$ to each of the numbers in the first interval, we find another increasing interval between $270$ and $450$.

![The next period of increase from 270 to 450 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/4479f994-sine-behaviour-increase-decrease-graph-3.svg)

The graphical reasoning for the decreasing intervals is similar because the $y$-values decrease from a maximum point to the nearest minimum point to its right.

![The periods of decrease are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/bc797a93-sine-behaviour-increase-decrease-graph-4.svg)

### Intercepts of the Sine Function

Knowing the intercepts of a function is useful for sketching and for solving equations.

The $x$-intercepts of $y=\sin\left(x^\circ\right)$ are $x\in\left\{180 n,~n\in\mathbb{Z}\right\}$. That is, the $x$-intercepts of the sine function are all the $x$ values that are integer multiples of $180$.

![The x intercepts are labelled.](../../../assets/cemc/exponential-and-trigonometric-functions/f6c0670e-sine-behaviour-intercepts-2.svg)

**Reasoning**

<!-- -->

-   Referring to the unit circle, the sine ratio is zero when the terminal arm of the angle is on the $x$-axis. These angles would be $0^\circ$, $180^\circ$, $360^\circ$, and so on.
-   The graph of $\sin(x^\circ)$ has $x$-intercepts at $0$ and $180$. Using the periodic property of the sine function, we know that these intercepts must repeat every $360$.

The $y$-intercept of $y=\sin\left(x^\circ\right)$ is $0$.

![The y intercept is labelled.](../../../assets/cemc/exponential-and-trigonometric-functions/d8354972-sine-behaviour-intercepts-3.svg)

**Reasoning**

<!-- -->

-   Substituting $x=0$ into the equation, we have $y=\sin\left(0^\circ\right)=0$.
-   This is represented graphically as the sine function passing through the origin $\left(0,0\right)$.

## The Cosine Function

### Try This 2 Revisited: Investigate the Cosine Function

!!! info ""

    <!-- -->

    a.  Complete the table of values and graph the function $y=\cos\left(x^\circ\right)$ on the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$.

        | $x$ | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ | $210$ | $240$ | $270$ | $300$ | $330$ | $360$ |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        | $y=\cos\left(x^\circ\right)$ |   |   |   |   |   |   |   |   |   |   |   |   |   |

    b.  Predict the appearance of the graph of $y=\cos\left(x^\circ\right)$ for the domain $\{x\in\mathbb{R}\mid-360\le x\le720\}$.

#### Solution — Part A

The exact and decimal values for $y=\cos\left(x^\circ\right)$ are shown in the table of values.

| $x$ | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ | $210$ | $240$ | $270$ | $300$ | $330$ | $360$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Exact value of<br>$y=\cos\left(x^\circ\right)$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{1}{2}$ | $0$ | $-\dfrac{1}{2}$ | $-\dfrac{\sqrt{3}}{2}$ | $-1$ | $-\dfrac{\sqrt{3}}{2}$ | $-\dfrac{1}{2}$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ |
| Decimal value of<br>$y=\cos\left(x^\circ\right)$ | $1$ | $\approx 0.87$ | $0.5$ | $0$ | $-0.5$ | $\approx -0.87$ | $-1$ | $\approx -0.87$ | $-0.5$ | $0$ | $0.5$ | $\approx 0.87$ | $1$ |

Plotting the points and connecting them with a smooth curve, the graph of $y=\cos\left(x^\circ\right)$ on the domain $\{x\in\mathbb{R}\mid0\le x\le360\}$ is shown.

![](../../../assets/cemc/exponential-and-trigonometric-functions/ae9e81a0-cosine-1.svg)

#### Solution — Part B

Angles beyond the interval $0\leq x \leq 360$ are coterminal to an angle between $0$ and $360$, so the graph of $y=\cos\left(x^\circ\right)$ is periodic. Extending the graph, we get the graph shown.

![](../../../assets/cemc/exponential-and-trigonometric-functions/54bf32b2-cosine-2.svg)

### Example 1

!!! info ""

    Identify the similarities and differences between the graphs of $y=\sin\left(x^\circ\right)$ and $y=\cos\left(x^\circ\right)$.

??? success "Solution"

    The graph of $y=\sin\left(x^\circ\right)$ is shown.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/3e1e58e0-sine-behaviour.svg)

    The graph of $y=\cos\left(x^\circ\right)$ is shown.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/5a5e0346-cosine-behaviour.svg)

    Comparing the two graphs, here are some things you might have noticed.

    <table> <thead> <tr> <th>Similarities</th> <th>Differences</th> </tr> </thead> <tbody> <tr> <td> <ul> <li>Maximum values are &#92;(1&#92;).</li> <li>Minimum values are &#92;(-1&#92;).</li> <li>Graphs are periodic with period of &#92;(360^&#92;circ&#92;).</li> <li>Graphs are the same shape.</li> <li>&#92;(x&#92;)-intercepts are &#92;(180^&#92;circ&#92;) apart.</li> <li>Maximum points are &#92;(360^&#92;circ&#92;) apart; minimum points are &#92;(360^&#92;circ&#92;) apart.</li> </ul> </td> <td> <ul> <li>Key points (maximum, minimum, &#92;(x&#92;)-intercepts) occur at different &#92;(x&#92;)-values.</li> </ul> </td> </tr> </tbody> </table>

    Let's explore the connections between the unit circle and the properties of the function $y=\cos\left(x^\circ\right)$.

### Explore This 2

#### Description

How is point $P$ on the unit circle related to the point $P^{\prime}$ on the graph of $y=\cos (x) ?$ Consider the period, axis, and amplitude of $y=\cos (x)$.

Observe the graph for different values of $\theta$.

$\theta = 60^\circ$

![The point P prime is (60 degrees, 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/59f7a144-ET2-02-XT2-60.png)![The point P (0.5, 0.87) makes an angle of theta with the terminal arm when moved counterclockwise..](../../../assets/cemc/exponential-and-trigonometric-functions/192d419f-ET2-02-XT2-2-60.png)

$\theta = 330^\circ$

![The point P prime is (330 degrees, 0.87).](../../../assets/cemc/exponential-and-trigonometric-functions/24eea810-ET2-02-XT2-330.png)![The point P (0.87, negative 0.5) makes an angle of theta with the terminal arm when moved counterclockwise..](../../../assets/cemc/exponential-and-trigonometric-functions/6431d815-ET2-02-XT2-2-330.png)

$\theta = 510^\circ$

![The point P prime is (510 degrees, negative 0.87).](../../../assets/cemc/exponential-and-trigonometric-functions/354040cf-ET2-02-XT2-510.png)![The point P (negative 0.87, 0.5) makes an angle of theta with the terminal arm when moved counterclockwise. Note we have made more than one full rotation of the unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/27ec8e25-ET2-02-XT2-2-510.png)

$\theta = 720^\circ$

![The point P prime is (720 degrees, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/dac7f01d-ET2-02-XT2-720.png)![The point P (1, 0) makes an angle of theta with the terminal arm when moved counterclockwise. Note we have made two full rotations of the unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/6ee44068-ET2-02-XT2-2-720.png)

$\theta = -120^\circ$

![The point P prime is (negative 120 degrees, negative 0.87).](../../../assets/cemc/exponential-and-trigonometric-functions/f4b420c3-ET2-02-XT2--120.png)![The point P (negative 0.5, negative 0.87) makes an angle of theta with the terminal arm when moved clockwise.](../../../assets/cemc/exponential-and-trigonometric-functions/05a58f1f-ET2-02-XT2-2--120.png)

$\theta = -270^\circ$

![The point P prime is (negative 270 degrees, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/1e9a3908-ET2-02-XT2--270.png)![The point P (0, 1) makes an angle of theta with the terminal arm when moved clockwise.](../../../assets/cemc/exponential-and-trigonometric-functions/4ce73740-ET2-02-XT2-2--270.png)

$\theta = -660^\circ$

![The point P prime is (negative 660 degrees, 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/754b458e-ET2-02-XT2--660.png)![The point P (0.5, 0.87) makes an angle of theta with the terminal arm when moved clockwise. Note we have made more than one full rotation around the unit circle.](../../../assets/cemc/exponential-and-trigonometric-functions/40cf358c-ET2-02-XT2-2--660.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Graphing the Cosine Function](https://ggbm.at/xj2yqkge)

### Explore This 2 Summary

Here are some values of theta from the Explore This and the corresponding coordinates of $P'$ and $P$. Take a moment to examine the table, look for patterns, and connect them to your own observations.

| $\theta$ | Coordinates of $P'$<br>on $y=\cos\left(x^\circ\right)$ | Coordinates of $P$<br>on the Unit Circle |
| --- | --- | --- |
| $-270^\circ$ | $\left(-270,0\right)$ | $\left(0,1\right)$ |
| $-30^\circ$ | $\left(-30,\approx0.87\right)$ | $\left(\approx0.87,-0.5\right)$ |
| $180^\circ$ | $\left(180,-1\right)$ | $\left(-1,0\right)$ |
| $630^\circ$ | $\left(630,0\right)$ | $\left(0,-1\right)$ |

You might have noticed that the $x$-coordinate of the point $P'$ on the cosine function is equal to the angle $\theta$ on the unit circle.

| $\theta$ | Coordinates of $P'$<br>on $y=\cos\left(x^\circ\right)$ |
| --- | --- |
| $-270^\circ$ | $\left(-270,0\right)$ |
| $-30^\circ$ | $\left(-30,\approx0.87\right)$ |
| $180^\circ$ | $\left(180,-1\right)$ |
| $630^\circ$ | $\left(630,0\right)$ |

You might also have noticed that the $y$-coordinate of $P'$ is equal to the $x$-coordinate of the point $P$ on the unit circle.

| Coordinates of $P'$<br>on $y=\cos\left(x^\circ\right)$ | Coordinates of $P$<br>on the Unit Circle |
| --- | --- |
| $\left(-270,0\right)$ | $\left(0,1\right)$ |
| $\left(-30,\approx0.87\right)$ | $\left(\approx0.87,-0.5\right)$ |
| $\left(180,-1\right)$ | $\left(-1,0\right)$ |
| $\left(630,0\right)$ | $\left(0,-1\right)$ |

Looking at the graph of $y=\cos\left(x^\circ\right)$, you might have noticed these properties of the function:

![](../../../assets/cemc/exponential-and-trigonometric-functions/3f3059eb-xt-summary-1.svg)

The period is $360^\circ$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/b8bd4b5d-xt-summary-2.svg)

The maximum value is $1$ and the minimum value is $- 1$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/9bb7b338-xt-summary-4.svg)

The amplitude of the cosine function is $1$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/a06f3566-xt-summary-5.svg)

The equation of the axis is $y =0$, or the $x$-axis.

![](../../../assets/cemc/exponential-and-trigonometric-functions/be6986f5-xt-summary-6.svg)

We summarize these findings in a table:

| Property | $y=\cos\left(x^\circ\right)$ |
| --- | --- |
| Period | $360^\circ$ |
| Maximum value | $1$ |
| Minimum value | $-1$ |
| Amplitude | $1$ |
| Equation of Axis | $y=0$ |

Finally, you might have noticed that these properties are the same as the properties for the sine function.

### Domain and Range of the Cosine Function

Recall the graph of $y=\cos\left(x^\circ\right)$:

![The graph of cos(x).](../../../assets/cemc/exponential-and-trigonometric-functions/5a5e0346-cosine-behaviour.svg)

Like the sine function, the domain of $y=\cos\left(x^\circ\right)$ is $\left\{x\mid x\in\mathbb{R}\right\}$.

**Algebraic Reasoning**

<!-- -->

-   The cosine ratio can be found for any angle so the input angle can be any real number.

**Graphical Reasoning**

<!-- -->

-   We can also use a graph to help us determine the domain and range. The graph continues infinitely into the positive and negative $x$-values to include all the real numbers.

The range of $y=\cos\left(x^\circ\right)$ is $\left\{y\in\mathbb{R}\mid-1\le y\le 1\right\}$.

**Algebraic Reasoning**

<!-- -->

-   The cosine ratio of an angle in standard position, i.e., the output, is the $x$-coordinate of the point where the terminal arm intersects the unit circle. The coordinates of all points on the unit circle are at least $-1$ and at most $1$.

**Graphical Reasoning**

<!-- -->

-   The graph has a minimum $y$-value of $-1$ and maximum value of $1$. So the range must be between these two values.

### Behaviour of the Cosine Function

The cosine function is increasing on $\left\{x\in\mathbb{R}\mid 180 \lt x \lt 360\right\}$ and all intervals obtained by adding $360 n,~n\in\mathbb{Z}$.

![The periods of increase are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/f68c9c2c-cosine-behaviour-increase-decrease-2.svg)

The cosine function is decreasing on $\left\{x\in\mathbb{R}\mid 0 \lt x \lt 180\right\}$ and all intervals obtained by adding $360 n,~n\in\mathbb{Z}$.

![The periods of decrease are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/d0dd1306-cosine-behaviour-increase-decrease-3.svg)

**Unit Circle Reasoning**​

On the unit circle, as the angle increases and the terminal arm rotates through Quadrants Ⅲ and Ⅳ along the bottom of the circle, the $x$-coordinate increases.

![The unit circle is highlighted from x equals negative 1 to x equals 1.](../../../assets/cemc/exponential-and-trigonometric-functions/5796f988-unit-circle-reasoning-2.svg)

As the angle increases, and the terminal arm rotates through Quadrants Ⅰ and Ⅱ, along the top of the circle, its $x$-coordinate decreases.

![The unit circle is highlighted from x equals 1 to x equals negative 1.](../../../assets/cemc/exponential-and-trigonometric-functions/ef026aa7-unit-circle-reasoning-3.svg)

**Graphical Reasoning**

Recall the graph of $y=\cos\left(x^\circ\right)$ again.

![The graph of cos(x).](../../../assets/cemc/exponential-and-trigonometric-functions/5a5e0346-cosine-behaviour.svg)

The function is increasing on $\left\{x\in\mathbb{R}\mid 180 \lt x \lt 360\right\}$ and all intervals obtained by adding $360 n,~n\in\mathbb{Z}$.

![The periods of increase are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/f68c9c2c-cosine-behaviour-increase-decrease-2.svg)

<!-- -->

-   The graph increases from a minimum point when $x=180$ to the nearest maximum point to its right when $x=360$. This increasing portion will repeat again $360^\circ$ later in the next cycle.

Similarly, the graph is decreasing on $\left\{x\in\mathbb{R}\mid 0 \lt x \lt 180\right\}$ and all intervals obtained by adding $360 n,~n\in\mathbb{Z}$.

![The periods of decrease are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/d0dd1306-cosine-behaviour-increase-decrease-3.svg)

<!-- -->

-   The graph decreases from a maximum point at $x=0$ to the nearest minimum point to its right when $x=180$. This decreasing portion will repeat again $360^\circ$ later in the next cycle.

### Intercepts of the Cosine Function

The $x$-intercepts of $y=\cos\left(x^\circ\right)$ are $x\in\left\{90+180n,~n\in\mathbb{Z}\right\}$.

![The x intercepts are labelled.](../../../assets/cemc/exponential-and-trigonometric-functions/e3de884b-cosine-behaviour-intercepts-2.svg)

**Reasoning**

<!-- -->

-   The cosine ratio is zero when the terminal arm of the angle is on the $y$-axis. So an $x$-intercept occurs every $180^\circ$.

-   The graph has $x$-intercepts at $90$ and $270$. These would repeat for the rest of the function because the period of the function is $360^\circ$.

    ![The x intercepts at 90 and 270 are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/b4084bbf-cosine-behaviour-intercepts-3.svg)

The $y$-intercept of $y=\cos\left(x^\circ\right)$ is $1$.

**Reasoning**

<!-- -->

-   When we substitute $x=0$, $y=\cos\left(0^\circ\right)=1$.

-   The graph passes through the point $\left(0,1\right)$.

    ![The y intercept is labelled.](../../../assets/cemc/exponential-and-trigonometric-functions/5cce3705-cosine-behaviour-intercepts-4.svg)

### Check Your Understanding 1

#### Question

Compare the graphs of $y=\sin \left(x^{\circ}\right)$ and $y=\cos \left(x^{\circ}\right)$ and answer the questions which follow.

$y=\sin(x^\circ)$

![The graph of sin(x degrees) from negative 360 degrees to 720 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/9d39d634-ET2-02-SineCurve.svg)

$y=\cos(x^\circ)$

![The graph of cos(x degrees) from negative 360 degrees to 720 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/da84c4ff-ET2-02-CosineCurve.svg)

<!-- -->

1.  What is the maximum for each function?
2.  What is the minimum for each function?
3.  What is the equation of the axis for each function?
4.  What is the $y$ -intercept for each function?
5.  What is the domain for each function?
6.  What is the amplitude for each function?
7.  What is the range for each function?
8.  Name a largest possible interval where the function is decreasing. That is, an interval where, if extended, would include parts where the function is not decreasing.

??? success "Answer"

    <!-- -->

    1.  Both functions have a maximum of $1$.

    2.  Both functions have a minimum of $-1$.

    3.  The equation of the axis of both functions is $y=0$.

    4.  The $y$-intercept of $y=\sin \left(x^{\circ}\right)$ is $0$ and the $y$-intercept of $y=\cos \left(x^{\circ}\right)$ is $1$.

    5.  Both functions have a domain of $\{x \in R\}$.

    6.  Both functions have an amplitude of $\dfrac{\text { Maximum - Minimum }}{2}=\dfrac{1-(-1)}{2}=1$.

    7.  Both functions have a range of $\{y \in \mathbb{R} \mid-1 \leq y \leq 1\}$.

    8.  One largest possible interval where the sine function is decreasing is $\{90\lt x\lt270\}$.

        One largest possible interval where the cosine function is decreasing is $\{0\lt x \lt 180\}$.

    **Feedback**

    <!-- -->

    1.  Both functions have a maximum of $1$.

        $y=\sin(x^\circ)$

        ![Graph of sin(x) with maximum at y = 1.](../../../assets/cemc/exponential-and-trigonometric-functions/d4416f85-ET2-02-SineCurvefb1.svg)

        $y=\cos(x^\circ)$

        ![Graph of cos(x) with maximum at y = 1.](../../../assets/cemc/exponential-and-trigonometric-functions/3efc0c05-ET2-02-CosineCurvefb1.svg)

    2.  Both functions have a minimum of $-1$.

        $y=\sin(x^\circ)$

        ![Graph of sin(x) with maximum at y = negative 1.](../../../assets/cemc/exponential-and-trigonometric-functions/cc26f284-ET2-02-SineCurvefb2.svg)

        $y=\cos(x^\circ)$

        ![Graph of cos(x) with maximum at y = negative 1.](../../../assets/cemc/exponential-and-trigonometric-functions/d6a5fd46-ET2-02-CosineCurvefb2.svg)

    3.  The equation of the axis of both functions is $y=0$.

        $y=\sin(x^\circ)$

        ![Graph of sin(x) with axis at y = 0.](../../../assets/cemc/exponential-and-trigonometric-functions/72a9a56c-ET2-02-SineCurvefb3.svg)

        $y=\cos(x^\circ)$

        ![Graph of cos(x) with axis at y = 0.](../../../assets/cemc/exponential-and-trigonometric-functions/ab5970f8-ET2-02-CosineCurvefb3.svg)

    4.  The $y$-intercept of $y=\sin \left(x^{\circ}\right)$ is $0$ and the $y$-intercept of $y=\cos \left(x^{\circ}\right)$ is $1$.

        $y=\sin(x^\circ)$

        ![Graph of sin(x) with y-intercept (0, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/31c15576-ET2-02-SineCurvefb4.svg)

        $y=\cos(x^\circ)$

        ![Graph of cos(x) with y-intercept (0, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/feeac070-ET2-02-CosineCurvefb4.svg)

    5.  Both functions have a domain of $\{x \in R\}$.

    6.  Both functions have an amplitude of $\dfrac{\text { Maximum - Minimum }}{2}=\dfrac{1-(-1)}{2}=1$.

        $y=\sin(x^\circ)$

        ![Graph of sin(x) with amplitude shown from y = 0 to y =1.](../../../assets/cemc/exponential-and-trigonometric-functions/a888a776-ET2-02-SineCurvefb6.svg)

        $y=\cos(x^\circ)$

        ![Graph of cos(x) with amplitude shown from y = 0 to y =1.](../../../assets/cemc/exponential-and-trigonometric-functions/b6f64cc3-ET2-02-CosineCurvefb6.svg)

    7.  Both functions have a range of $\{y \in \mathbb{R} \mid-1 \leq y \leq 1\}$.

    8.  One largest possible interval where the sine function is decreasing is $\{90\lt x\lt270\}$.

        One largest possible interval where the cosine function is decreasing is $\{0\lt x \lt 180\}$.

        $y=\sin(x^\circ)$

        ![On the graph of sin(x), the interval from 90 degrees to 270 degrees is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/5042a7a9-ET2-02-SineCurvefb8.svg)

        $y=\cos(x^\circ)$

        ![On the graph of cos(x), the interval from 0 degrees to 180 degrees is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/12155575-ET2-02-CosineCurvefb8.svg)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The fundamental sinusoidal functions are the sine function $y=\sin\left(x^\circ\right)$ and the cosine function $y=\cos\left(x^\circ\right)$.

    -   They can be constructed from the sine and cosine ratios and the unit circle.

        **Sine**

        ![The graph of sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/3e1e58e0-sine-behaviour.svg)

        **Cosine**

        ![The graph of cos(x).](../../../assets/cemc/exponential-and-trigonometric-functions/5a5e0346-cosine-behaviour.svg)

    -   The sine and cosine functions share many of the same properties.

        <table> <thead> <tr> <th>Property</th> <th>&#92;(y=&#92;sin&#92;left(x^&#92;circ&#92;right)&#92;)</th> <th>&#92;(y=&#92;cos&#92;left(x^&#92;circ&#92;right)&#92;)</th> </tr> </thead> <tbody> <tr> <th>Amplitude</th> <td>&#92;(1&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <th>Period</th> <td>&#92;(360^&#92;circ&#92;)</td> <td>&#92;(360^&#92;circ&#92;)</td> </tr> <tr> <th>Equation of Axis</th> <td>&#92;(y=0&#92;)</td> <td>&#92;(y=0&#92;)</td> </tr> <tr> <th>Domain</th> <td>&#92;(&#92;left&#92;{x&#92;mid x&#92;in&#92;mathbb{R}&#92;right&#92;}&#92;)</td> <td>&#92;(&#92;left&#92;{x&#92;mid x&#92;in&#92;mathbb{R}&#92;right&#92;}&#92;)</td> </tr> <tr> <th>Range</th> <td>&#92;(&#92;left&#92;{y&#92;in&#92;mathbb{R}&#92;mid -1&#92;le y&#92;le1&#92;right&#92;}&#92;)</td> <td>&#92;(&#92;left&#92;{y&#92;in&#92;mathbb{R}&#92;mid -1&#92;le y&#92;le1&#92;right&#92;}&#92;)</td> </tr> <tr> <th>x-intercepts</th> <td>&#92;(x&#92;in&#92;left&#92;{180 n,~n&#92;in&#92;mathbb{Z}&#92;right&#92;}&#92;)</td> <td>&#92;(x&#92;in&#92;left&#92;{90+180n,~n&#92;in&#92;mathbb{Z}&#92;right&#92;}&#92;)</td> </tr> <tr> <th>y-intercept</th> <td>&#92;(0&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <th>Maximum</th> <td>&#92;(1&#92;), when &#92;(x&#92;in&#92;left&#92;{90+360 n,~n&#92;in&#92;mathbb{Z}&#92;right&#92;}&#92;)</td> <td>&#92;(1&#92;), when &#92;(x&#92;in&#92;left&#92;{360 n,~n&#92;in&#92;mathbb{Z}&#92;right&#92;}&#92;)</td> </tr> <tr> <th>Minimum</th> <td>&#92;(-1&#92;), when &#92;(x&#92;in&#92;left&#92;{270+360 n,~n&#92;in&#92;mathbb{Z}&#92;right&#92;}&#92;)</td> <td>&#92;(-1&#92;), when &#92;(x&#92;in&#92;left&#92;{180+360 n,~n&#92;in&#92;mathbb{Z}&#92;right&#92;}&#92;)</td> </tr> <tr> <th>Intervals of increase</th> <td>&#92;&#91;&#92;left&#92;{-90 &#92;lt x&#92;lt 90&#92;right&#92;}&#92;&#93; <p>and all intervals obtained by adding &#92;(360 n,~n&#92;in&#92;mathbb{Z}&#92;)</p> </td> <td>&#92;&#91;&#92;left&#92;{180 &#92;lt x&#92;lt 360&#92;right&#92;}&#92;&#93; <p>and all intervals obtained by adding &#92;(360 n,~n&#92;in&#92;mathbb{Z}&#92;)</p> </td> </tr> <tr> <th>Intervals of decrease</th> <td>&#92;&#91;&#92;left&#92;{90 &#92;lt x&#92;lt 270&#92;right&#92;}&#92;&#93; <p>and all intervals obtained by adding &#92;(360 n,~n&#92;in&#92;mathbb{Z}&#92;)</p> </td> <td>&#92;&#91;&#92;left&#92;{0 &#92;lt x&#92;lt 180&#92;right&#92;}&#92;&#93; <p>and all intervals obtained by adding &#92;(360 n,~n&#92;in&#92;mathbb{Z}&#92;)</p> </td> </tr> </tbody> </table>

## Explore This 1

### Explore This 1

#### This review item is taken from* The Sine Function.

<div class="applet" style="aspect-ratio: 800 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/eykdcpfv/width/800/height/500/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/eykdcpfv)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/eykdcpfv](https://ggbm.at/eykdcpfv)</small>

## Explore This 2

### Explore This 2

#### This review item is taken from* The Cosine Function.

<div class="applet" style="aspect-ratio: 800 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/xj2yqkge/width/800/height/500/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/xj2yqkge)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/xj2yqkge](https://ggbm.at/xj2yqkge)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The Cosine Function.

## Exercises

1.  The $x$-intercept of the basic cosine function, $y=\cos\left(x^\circ\right)$, are $x\in\left\{90 +180n,~n\in\mathbb{Z}\right\}$. Explain each part of this expression.

2.  Explain why the coordinate values of every point on the unit circle are at least $-1$ and at most $1$. How does this relate to the range of values that the sine and cosine functions can have?

3.  Graph $y=\sin\left(x^\circ\right)$ and the transformed curve described on the same axes, $-360\le x\le360$. Answer the following questions referring to the transformed curve drawn.

    <!-- -->

    a.  Translate $y=\sin\left(x^\circ\right)$ up $3$ units.
    b.  Vertically stretch $y=\sin\left(x^\circ\right)$ by a factor of $3$.
    c.  Reflect $y=\sin\left(x^\circ\right)$ in the $x$-axis.
    d.  Horizontally stretch $y=\sin\left(x^\circ\right)$ by a factor of $2$.

    <!-- -->

    i.  What is the maximum value of the function?
    ii. What is the minimum value of the function?
    iii. What is the equation of axis?
    iv. What is the amplitude of the function?
    v.  What is the period of the function?
    vi. Write an equation for the function.

4.  Translate the graph of $y=\sin\left(x^\circ\right)$ to the left $90^\circ$. Write an equation for the translated graph without using a translation.

5.  <!-- -->

    a.  Graph both $y=\sin\left(x^\circ\right)$ and $y=\cos\left(x^\circ\right)$ on the same grid, $-180 \le x\le720$, by plotting the points where $x$ is a multiple of $30$ then connecting them with a smooth curve.

    b.  <!-- -->

        i.  On the same grid, add the $y$-values of the functions (i.e., heights) for all of the points used to graph part a), and sketch a smooth curve for $f\left(x\right) = \sin\left(x^\circ\right) + \cos\left(x^\circ \right)$.
        ii. Adding two sinusoidal functions usually results in a sinusoidal function. What is the period and amplitude of $y=f\left(x\right)$?

    c.  <!-- -->

        i.  Calculate the sum of the squares of the coordinates for each of the points in part a), then graph $g\left(x\right)=\sin^2\left(x^\circ \right)+\cos^2\left(x^\circ \right)$on the same grid as parts a) and b).
        ii. Can you explain why $y=g\left(x\right)$ is not a sinusoidal function?

        !!! info ""

            Recall

            $\sin^2\left(x^\circ\right)=\left(\sin\left(x^\circ\right)\right)^2$

6.  Bethany remembers from previous work in trigonometry, that $\tan\left(\theta\right)=\dfrac{\sin\left(\theta\right)}{\cos\left(\theta\right)}$.

    <!-- -->

    a.  Given that the tangent ratio can be expressed as a division, use the graphs or a table of values of the sine and cosine functions to graph the tangent function $y=\tan\left(x^\circ\right)$, on the interval $-360\le x\le720$.

    b.  Identify the properties of the tangent function, if possible.

        <!-- -->

        i.  period
        ii. maximum and minimum values
        iii. amplitude
        iv. domain
        v.  range

7.  <!-- -->

    a.  The reciprocal of the sine function is the cosecant function, $y=\csc\left(x^\circ\right)=\dfrac1{\sin\left(x^\circ\right)}$. Use the graph or a table of values of $y=\sin\left(x^\circ\right)$ to graph the function $y=\csc\left(x^\circ\right)$ on the interval $-360\le x\le 360$.
    b.  The reciprocal of the cosine function is the secant function $y=\sec\left(x^\circ\right)=\dfrac1{\cos\left(x^\circ\right)}$. Use the graph or a table of values of $y=\cos\left(x^\circ\right)$ to graph the function $y=\sec\left(x^\circ\right)$ on the interval $-360\le x\le 360$.

??? success "Answers"

    1.  The $x$ values of the intercepts are defined by the expression within the brackets, one of which is $90$. The $180n$ means that the $x$-intercepts occur at regular intervals $180$ apart. The $\mathbb{Z}$ means that the number $n$ must be an integer representing the number of cycles of $180$ to the right (positive) or left (negative) from the first $x$-intercept at $90$.

    2.  See solutions for details.

    3.  <!-- -->

        a.  ![y = sin x and the transformed curve which is the same curve moved up 3 units.](../../../assets/cemc/exponential-and-trigonometric-functions/4c569c0c-Q3ab-1.svg)

            <!-- -->

            i.  $4$
            ii. $2$
            iii. $y=3$
            iv. $1$
            v.  $360^\circ$
            vi. $y=\sin\left(x^\circ\right)+3$

        b.  ![y = sin x and the transformed curve which is the same curve with a vertical stretch of 3.](../../../assets/cemc/exponential-and-trigonometric-functions/e3c7a9a2-Q3ab-2.svg)

            <!-- -->

            i.  $3$
            ii. $-3$
            iii. $y=0$
            iv. $3$
            v.  $360^\circ$
            vi. $y=3\sin\left(x^\circ\right)$

        c.  ![y = sin x and the transformed curve which is the same curve reflected across the x-axis.](../../../assets/cemc/exponential-and-trigonometric-functions/db8f8ae2-Q3cd-1.svg)

            <!-- -->

            i.  $1$
            ii. $-1$
            iii. $y=0$
            iv. $1$
            v.  $360^\circ$
            vi. $y=-\sin\left(x^\circ\right)$

        d.  ![y = sin x and the transformed curve which is horizontally stretched by 0.5.](../../../assets/cemc/exponential-and-trigonometric-functions/d9cb990d-Q3cd-2.svg)

            <!-- -->

            i.  $1$
            ii. $-1$
            iii. $y=0$
            iv. $1$
            v.  $720^\circ$
            vi. $y=\sin\left(2x^\circ\right)$

    4.  $y=\cos\left(x^\circ\right)$

    5.  <!-- -->

        a.  ![y = sin(x) and y = cos(x) graphed on the same axes.](../../../assets/cemc/exponential-and-trigonometric-functions/0a8d724e-Q5-1.svg)

        b.  <!-- -->

            i.  ![y = sin(x), y = cos(x), and f of x = sin(x) + cos (x) graphed on the same axes.](../../../assets/cemc/exponential-and-trigonometric-functions/73379de9-Q5-2.svg)
            ii. Period $360^\circ$; amplitude $\sqrt2$

        c.  <!-- -->

            i.  ![y = sin(x), y = cos(x), and g of x = sin squared (x) + cos squared (x) graphed on the same axes. g of x is a horizontal line passing through y = 1.](../../../assets/cemc/exponential-and-trigonometric-functions/33513766-Q5-3.svg)

            ii. By the Pythagorean theorem and the unit circle, for any $\theta$, $\sin^2\left(\theta\right)+\cos^2\left(\theta\right)=1^2$.

                ![An angle theta in standard position whose terminal arm passes through point P on the unit circle has coordinates (cos(theta), sin(theta)). The horizontal distance the arm makes is cos(theta) and the vertical distance the arm makes is sin(theta).](../../../assets/cemc/exponential-and-trigonometric-functions/edcf63b2-trig-ratios-unit-circle.svg)

                So $g\left(x\right)=\sin^2\left(x^\circ\right)+\cos^2\left(x^\circ\right)=1$ is a horizontal line because it is a constant function.

    6.  <!-- -->

        a.  ![The function y = tangent x has a period of 180 degrees. One cycle could begin with an asymptote at x = negative 90 degrees and end at the asymptote at x = 90 degrees. To the right of x = negative 90, the function has large negative values and increases rapidly towards (0, 0) before increasing rapidly towards x = 90. This pattern repeats every 180 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/72d9f8ca-Q6-3.svg)

        b.  <!-- -->

            i.  $180^\circ$
            ii. no maximum or minimum value
            iii. amplitude is not applicable
            iv. $D=\left\{x\in\mathbb{R}\mid x\neq90+180n,~n\in\mathbb{Z}\right\}$
            v.  $R=\left\{y\mid y\in\mathbb{R}\right\}$

    7.  <!-- -->

        a.  ![The graph y = cosecant x has asymptotes at x = 0 and then every 180 degrees before and after. The function has a period of 360 degrees. One cycle could begin at the asymptote x = 0. To the right of x = 0 the function has large positive values and decreases rapidly towards a minimum at (90, 1) before increasing rapidly again as it approaches x = 180. To the right of x = 180, the function has large negative values and increases rapidly towards a maximum at (270, negative 1) before decreasing rapidly towards x = 360. This pattern repeats every 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/9cc97ee4-Q7-1.svg)
        b.  ![The graph y = secant x has asymptotes at x = negative 90 and then every 180 degrees before and after. The period of the function is 360 degrees. One cycle could begin at the asymptote x = negative 90. To the right of x = negative 90, the function has large positive values and decreases rapidly towards a minimum at (0, 1) before increasing rapidly again as it approaches x = 90. To the right of x = 90 the function has large negative values and increases rapidly to a maximum of (180, negative 1) before decreasing rapidly towards x = 270. This pattern repeats every 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/5f1ef3ed-Q7-2.svg)

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  The fact that it is called the UNIT circle reminds us that it has a radius of exactly $1$. Since the center or the circle is at the origin, the maximum $x$-value that any point on the circle has will be $1$, and the minimum $x$-value will be $-1$. The same is true for the $y$-values. The resulting sine and cosine functions also have maximum values of $1$ and minimum values of $-1$.

        ![An angle theta in standard position whose terminal arm passes through point P on the unit circle has coordinates (cos(theta), sin(theta)). The horizontal distance the arm makes is cos(theta) and the vertical distance the arm makes is sin(theta).](../../../assets/cemc/exponential-and-trigonometric-functions/edcf63b2-trig-ratios-unit-circle.svg)

        Alternatively, for acute angles in a right-angled triangle, the sine ratio, $\sin\left(\theta\right)=\dfrac{\text{opp}}{\text{hyp}}$, will never be larger than $1$. This is because any leg of the triangle will never be longer than the hypotenuse, which is known to be the longest side. The same applies to the cosine ratio, $\cos\left(\theta\right)=\dfrac{\text{adj}}{\text{hyp}}$.

        ![Right triangle where the opposite side length of the right angle is the hyp, the side length between theta and the right is adj, and the remaining side length is opp.](../../../assets/cemc/exponential-and-trigonometric-functions/c97c0180-sin-cos-def.svg)

    3.  There is no solution provided for this question.

    4.  The graph of $y=\sin\left(x^\circ\right)$ and its image after a translation of $90^\circ$ to the left are shown.

        ![y = sin of quantity x + 90 degrees is also plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/0fd211a4-Q4-1.svg)

        The graph of **$y=\sin\left(\left(x+90\right)^\circ\right)$** is identical to the cosine function, **$y=\cos\left(x^\circ\right)$.**

        ![y = cos(x) plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/d4e35ef5-Q4-2.svg)

        Therefore, the cosine function is a translation of the sine function, $90^\circ$ to the left. That is, $\sin\left(\left(x+90\right)^\circ\right)=\cos\left(x^\circ\right)$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The table shows the approximate values of the sine, cosine, and tangent values where $x$ is a multiple of $30$ on the domain $0\le x\le360$.

            | $x$ | $0$ | $30$ | $60$ | $90$ | $120$ | $150$ | $180$ |
            | --- | --- | --- | --- | --- | --- | --- | --- |
            | $y=\sin\left(x^\circ\right)$ | $0$ | $0.5$ | $\approx 0.87$ | $1$ | $\approx 0.87$ | $0.5$ | $0$ |
            | $y=\cos\left(x^\circ\right)$ | $1$ | $\approx 0.87$ | $0.5$ | $0$ | $-0.5$ | $\approx -0.87$ | $-1$ |
            | $y=\tan\left(x^\circ\right)$ | $0$ | $\approx0.58$ | $\approx 1.73$ | undefined | $\approx -1.73$ | $\approx-0.58$ | $0$ |

            | $x$ | $210$ | $240$ | $270$ | $300$ | $330$ | $360$ |
            | --- | --- | --- | --- | --- | --- | --- |
            | $y=\sin\left(x^\circ\right)$ | $-0.5$ | $\approx -0.87$ | $-1$ | $\approx -0.87$ | $-0.5$ | $0$ |
            | $y=\cos\left(x^\circ\right)$ | $\approx -0.87$ | $-0.5$ | $0$ | $0.5$ | $\approx 0.87$ | $1$ |
            | $y=\tan\left(x^\circ\right)$ | $\approx0.58$ | $\approx 1.73$ | undefined | $\approx -1.73$ | $\approx-0.58$ | $0$ |

            Plotting these points, this is the graph of the tangent function we have so far.

            ![](../../../assets/cemc/exponential-and-trigonometric-functions/7934ce07-Q6-1.svg)

            We know that the tangent function is undefined at $x=90$ but what happens to the function between $x=60$ and $x=90$? The sine function or the numerator of the tangent function is increasing towards $1$ in this interval while the cosine function or the denominator of the tangent function is decreasing towards $0$. Since both the numerator and the denominator are both positive, the value of the tangent function becomes infinitely large as $x$ approaches $90$. The line $x=90$ is a vertical asymptote of the tangent function.

            !!! info ""

                A line is called an **asymptote** if, as a function $y=f\left(x\right)$ heads towards infinity, the function continually gets closer to (but does not touch) that line.

                There are three kinds of linear asymptotes: horizontal, vertical, and slant/oblique.

            Similar reasoning for the intervals $90\lt x\lt120$, $240\lt x \lt 270$, and $270\lt x\lt300$, helps us to draw the graph of the tangent function. Since the sine and cosine function have a period of $360^\circ$, we can repeat what we have drawn for the interval $0\le x \le 360$ for the tangent function.

            ![](../../../assets/cemc/exponential-and-trigonometric-functions/1438ba78-Q6-2.svg)

        b.  <!-- -->

            i.  Looking at the graph or the table of values, the period of the tangent function is $180^\circ$.
            ii. Since the values become infinitely large or infinitely small as the tangent function approaches a vertical asymptote, the tangent function does not have a maximum or minimum value.
            iii. Since the tangent function does not have a maximum or minimum value, the amplitude is not applicable.
            iv. The tangent function is defined for all real values of $x$ except where there is a vertical asymptote. $D=\left\{x\in\mathbb{R}\mid x\neq90+180n,~n\in\mathbb{Z}\right\}$.
            v.  The tangent function is a smooth curve and increasing between any two adjacent asymptotes, $R=\left\{y\mid y\in\mathbb{R}\right\}$.

    7.  There is no solution provided for this question.
