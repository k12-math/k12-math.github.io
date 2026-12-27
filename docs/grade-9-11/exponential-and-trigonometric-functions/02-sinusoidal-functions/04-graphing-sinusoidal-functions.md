---
title: "Lesson 4: Graphing Sinusoidal Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/165/assignments/1266"
course: "Exponential and Trigonometric Functions"
---

# Lesson 4: Graphing Sinusoidal Functions

## Let's Start Thinking

### Hours of Daylight

Each year as winter gives way to spring, you might have noticed the sun rising earlier and setting later as the days get longer and brighter. The long, warm summer days don't last forever. Soon, the leaves start to change color as the trees prepare for their winter nap.

[:material-image-outline: Figure: A tree covered in snow in winter. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-04/ET2-04-P1/seasons-1.svg){ .figure-link }

[:material-image-outline: Figure: A tree blooming with flowers in spring. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-04/ET2-04-P1/seasons-2.svg){ .figure-link }

[:material-image-outline: Figure: A tree growing fruit in summer. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-04/ET2-04-P1/seasons-3.svg){ .figure-link }

[:material-image-outline: Figure: A tree with falling leaves in autumn. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-04/ET2-04-P1/seasons-4.svg){ .figure-link }

<small>Source: Four Seasons - incomible/iStock/Getty Images</small>

If you know where you will be on a particular day in the future, you can find out how many hours of daylight there will be when you get there.

For example, in Gander, Newfoundland and Labrador, Canada, the number of hours of daylight $y$ can be predicted using the function $y=-4\cos\left(\dfrac{72}{73}\left(x+10\right)\right)+12.2$, where $x$ is the day of the year.

March 4th was the 63rd day of the year in 2019. Substitute $x=63$ into the function,

$$
\begin{align*} y&=-4\cos\left(\dfrac{72}{73}\left(63+10\right)\right)+12.2\\ &=-4\cos\left(72\right)+12.2&\text{using calculator in degree mode}\\ &\approx 10.9639 \end{align*}
$$

There would have been approximately $11$ hours of daylight in Gander on that day.

Sinusoidal functions are used to model many things we experience daily, like daylight. In this lesson, we continue graphing sinusoidal functions with a combination of transformations and learn to identify the properties of these functions from their equations.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine the amplitude, period, phase shift, equation of axis, and range of sinusoidal functions in the form $y = a\sin\left(b\left(x -h\right)^\circ\right) + k$ or $y = a\cos\left(b\left(x -h\right)^\circ\right) + k$.
    -   Sketch the graph of $y = af\left(b\left(x-h\right)^\circ\right) + k$ by applying transformations to the graphs of $f\left(x\right) = \sin\left(x^\circ\right)$ and $f\left(x\right) = \cos\left(x^\circ\right)$ or applying the properties to identify key points.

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

### Try This

Given $g\left(x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4$, answer the following questions.

<!-- -->

a.  Complete the table of properties.

    | Property | $g\left(x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4$ |
    | --- | --- |
    | Maximum |   |
    | Minimum |   |
    | Amplitude |   |
    | Period |   |
    | Phase Shift |   |
    | Equation of Axis |   |
    | Range |   |

b.  Graph $g\left( x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4,\ 0\le x \le 720$.

## Combined Reflections, Stretches, and Compressions

### Frequency

Periodic and wave functions are sometimes described by how frequently their cycles repeat.

!!! info ""

    The SI unit **hertz** (symbol **Hz**) is a unit of frequency and is defined to be one cycle per second.

    $1$ kHz = $1000$ Hz

    $1$ MHz = $1~000~000$ Hz

    $1$ GHz = $1~000~000~000$ Hz

Here are some frequencies you may encounter.

| Application | Frequency Range |
| --- | --- |
| Food revolving in a microwave oven | $\sim0.1$ Hz |
| Washing machine spin cycle | $13$ to $25$ Hz |
| Music note A for instrument tuning | $440$ Hz |
| AM Radio | $535$ to $1605$ kHz |
| FM Radio | $88$ to $108$ MHz |
| 4G cellular signals | $2$ to $8$ GHz |
| 5G cellular signals | $30$ to $300$ GHz |
| Visible light | $4\times 10^{14}$ to $8 \times 10^{14}$ Hz |

### Math and Music

If two musical notes are one octave apart, the ratio of the frequency of the higher note to the frequency of the lower note is $2$.

Powers of $2$ also explain the relationship between the notes within the octave. There are $12$ notes in the chromatic scale. The frequency of each note is $2^{^\frac1{12}}$ times the frequency of the note below it.

| Note | Frequency |
| --- | --- |
| A, for instrument tuning | $440$ Hz |
| A♯ | $2^{^\frac1{12}}\times440\approx466$ Hz |
| B | $2^{^\frac2{12}}\times440\approx494$ Hz |
| C<sub>5</sub>, above middle C | $2^{^\frac3{12}}\times440\approx523$ Hz |

### Explore This 1

#### Description

How do the amplitude and frequency values affect the equation and graph of the sine function shown and the sound of the notes played?

**Amplitude $= 0.2$, Frequency $= 262$ Hertz**

![Middle C.](../../../assets/cemc/exponential-and-trigonometric-functions/0d75b1b0-ET2-04-XT1-1a.png)![The function g of x = 0.2 times the sine of quantity 262 times 360x is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/bf511f8b-ET2-04-XT1-1b.png)

**Amplitude $= 0.7$, Frequency $= 330$ Hertz**

![E above middle C (the third white key).](../../../assets/cemc/exponential-and-trigonometric-functions/240cfd03-ET2-04-XT1-2a.png)![The function g of x = 0.7 times the sine of quantity 330 times 360x is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/d227f818-ET2-04-XT1-2b.png)

**Amplitude $= 1$, Frequency $= 415$ Hertz**

![G sharp above middle C (the black key above the fifth white key).](../../../assets/cemc/exponential-and-trigonometric-functions/fe765724-ET2-04-XT1-3a.png)![The function g of x = sine of quantity 415 times 360x is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/3c58a97e-ET2-04-XT1-3b.png)

**Amplitude $= 0.5$, Frequency $= 523$ Hertz**

![C an octave above middle C (the eighth white key).](../../../assets/cemc/exponential-and-trigonometric-functions/e4e7877c-ET2-04-XT1-4a.png)![The function g of x = 0.5 times the sine of quantity 523 times 360x is plotted. There appear to be twice as many cycles as the 262 Hertz function.](../../../assets/cemc/exponential-and-trigonometric-functions/7f8713c6-ET2-04-XT1-4b.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

**Notes:**

<!-- -->

-   Increasing the amplitude increases the volume of the sound.
-   Increasing the frequency increases the pitch of the sound.

#### Online Version

[Amplitude and Frequency of Sound Waves](https://ggbm.at/azhqswhe)

### Explore This 1 Summary

Here are a couple of combinations of amplitude and frequency you might have seen in this activity.

| Function | $g\left( x\right)=0.2\sin\left(310\cdot 360x^\circ\right)$ | $g\left( x\right)=0.8\sin\left(440\cdot 360x^\circ\right)$ |
| --- | --- | --- |
| Graph | ![The graph of g(x) equals 0 point 2 sin of 310 times the quantity 360x degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/2a07033b-xt1-summary-1.svg) | ![The graph of g(x) equals 0 point 8 sin of 440 times the quantity 360x degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/395037c3-xt1-summary-2.svg) |
| Amplitude | $0.2$ | $0.8$ |
| Volume | Soft | Loud |
| Frequency | $310$ | $440$ |
| Pitch | Low | High |

You might have noticed that the two sliders affect different properties of the equation, the graph, and the sound of the notes played. For the amplitude slider, the value is the coefficient of the sine function in the equation. It is also the amplitude of the graph of the sine function.

You might also have noticed that the greater the amplitude, the louder the sound of the notes played. An amplitude of $0.2$ results in a softer volume, while an amplitude of $0.8$ results in a louder volume.

For the frequency slider, the higher the frequency and Hertz, the higher the pitch of the notes played, the greater the coefficient of $x$ in the function, and the shorter the period of the graph. A frequency of $310$ Hertz results in a lower pitched sound, while a frequency of $440$ Hertz results in a higher pitched sound.

### Reflections, Stretches, and Compressions

Let's look at amplitude and period in a bit more detail.

!!! info ""

    For $y=a\sin\left(bx^\circ\right)$ and $y=a\cos\left(bx^\circ\right)$, $a,b\in\mathbb{R}, a,b \ne0$,

    <!-- -->

    -   the amplitude is $\lvert a\rvert$ and
    -   the period is $\dfrac{360^\circ}{\lvert b \rvert}$.

For $y=a\sin\left(bx^\circ\right)$, with $a\gt 0$, we have the following:

![The function y = a times sine quantity bx has maximum at absolute value of a, minimum at negative absolute value of a, and a period goes through the point 360 degrees divided by the absolute value of b.](../../../assets/cemc/exponential-and-trigonometric-functions/26796bf2-reflect-stretch-compress-1a.svg)

Knowing the amplitude of a sinusoidal function, we are able to locate the maximum and the minimum values of the graph.

![The maximums lie on the line y = the absolute value of a and the minimums lie on the line y = negative of the absolute value of a.](../../../assets/cemc/exponential-and-trigonometric-functions/7780564b-reflect-stretch-compress-1c.svg)

For a cycle that begins at $x=0$, the period tells us where the end of the cycle must occur.

![The end of the cycle occurs at 360 degrees divided by the absolute value of b.](../../../assets/cemc/exponential-and-trigonometric-functions/53758a8c-reflect-stretch-compress-1d.svg)

We can place the key points at the beginning and the end of the cycle then divide the interval into four equal parts with three more key points.

![The three x-intercepts, the maximum, and the minimum of a cycle are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/e6b57866-reflect-stretch-compress-1f.svg)​​​

Let's look at this process again for the graph of $y=a\cos\left(bx^\circ\right)$, with $a \lt 0$. We have the following:

![The function y = a times cosine quantity bx has maximum at absolute value of a, minimum at negative absolute value of a, and a period goes through the point 360 degrees divided by the absolute value of b.](../../../assets/cemc/exponential-and-trigonometric-functions/2c1665ed-reflect-stretch-compress-2a.svg)

We can again locate the maximum and the minimum values and the end of the cycle for a cycle that begins at $x=0$.

![The maximums lie on the line y = the absolute value of a, the minimums lie on the line y = negative absolute value of a, and the end of the cycle occurs at 360 degrees divided by the absolute value of b.](../../../assets/cemc/exponential-and-trigonometric-functions/5112b010-reflect-stretch-compress-2c.svg)

Since $a$ is negative, the key points at the beginning and the end of the cycle will be at the minimum value. So here are the three remaining key points for this graph.

![The two x-intercepts, the two minimums, and the maximum are highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/ce6f002b-reflect-stretch-compress-2e.svg)​​​​​​

Let's apply what we've learned about the properties of sinusoidal functions to help us graph a function from its equation.

### Example 1

!!! info ""

    Identify the amplitude and period of $y=3\cos\left(2x^\circ\right)$. Graph at least two cycles of the function.

??? success "Solution"

    For this function, the amplitude is $\lvert a\rvert=3$. The maximum of the graph is $3$, and the minimum is $-3$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/64d83b96-ex1-3.svg)

    The period is $\dfrac{360^\circ}{\lvert b\rvert}=\dfrac{360^\circ}{2}=180^\circ$.

    The base function is $y=\cos\left(x^\circ\right)$. Since we have a vertical stretch and a horizontal compression of a cosine function, we know that the key point on the $y$-axis is at the maximum value. The key point at the end of the cycle will also be at a maximum, $180^\circ$ later. The key point in the middle of the cycle will be at $90^\circ$ and the minimum value of $-3$.

    ![The maximums lie on the line y = 3 and the minimums lie on the line y = negative 3.](../../../assets/cemc/exponential-and-trigonometric-functions/1f25448d-ex1-6.svg)

    Finally, the last two key points will be the $x$-intercepts at $45^\circ$ and $135^\circ$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/aeb5dc64-ex1-7.svg)

    That is, the five key points of one cycle are $\left(0,3\right)$, $\left(180,3\right)$, $\left(90,-3\right)$, $\left(45,0\right)$, $\left(135,0\right)$.

    Connecting these five points, we have one cycle of $y =3 \cos(2x^\circ)$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/42ae1098-ex1-8.svg)

    And we can repeat this pattern to produce another cycle of the graph.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/3838db27-ex1-9.svg)

### Check Your Understanding 1

#### Question — Version 1

Use the function $y= -3 \sin\left(\dfrac{1}{2}x^\circ\right)$ to complete the following:

<!-- -->

1.  What is the amplitude?
2.  What is the period?
3.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y= -3 \sin\left(\dfrac{1}{2}x^\circ\right)$.
4.  Plot the function.

#### Answer — Version 1

<!-- -->

1.  The amplitude is $|a|=|-3|=3$.
2.  The period is $720^\circ$.
3.  Five key points are $(0,0)$, $(180,-3)$, $(360, 0)$, $(540, 3)$, and $(720, 0)$.
4.  ![The plots of y = sin(x) and y = negative 3 times sine one-half x](../../../assets/cemc/exponential-and-trigonometric-functions/14ce39b7-ET2-04-CYU1-1.png)

#### Feedback — Version 1

<!-- -->

1.  The amplitude is $|a|=|-3|=3$.

2.  Since $b=\dfrac{1}{2}$, the period is $\dfrac{360^{\circ}}{|b|}=\dfrac{360^{\circ}}{\frac{1}{2}}=720^{\circ}$.

3.  The base function is $y=\sin \left(x^{\circ}\right)$.

    ![A plot of y= sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/5bd91626-ET2-04-CYU1-2.png)

4.  Since $a\lt 0$, there is a reflection in the $x$-axis.

    For a sine function, this reflection has the same effect as a reflection in the $y$-axis.

#### Question — Version 2

Use the function $y= 4 \cos\left(2x^\circ\right)$ to complete the following:

<!-- -->

1.  What is the amplitude?
2.  What is the period?
3.  Given that five key points of one cycle of $y=\sin(x^\circ)$ are $(0,0)$, $(90, 1)$, $(180, 0)$, $(270, -1)$, and $(360, 0)$ and five key points of one cycle of $y=\cos(x^\circ)$ are $(0,1)$, $(90, 0)$, $(180, -1)$, $(270, 0)$, and $(360, 1)$, determine how these points are transformed for $y= 4 \cos\left(2x^\circ\right)$.
4.  Plot the function.

#### Answer — Version 2

<!-- -->

1.  The amplitude is $|a|=|4|=4$.
2.  The period is $180^\circ$.
3.  Five key points are $(4,0)$, $(45,0)$, $(90, -4)$, $(135, 0)$, and $(180, 4)$.
4.  ![The plots of y = cos(x) and y = 4 times cos (2x).](../../../assets/cemc/exponential-and-trigonometric-functions/720e9c23-ET2-04-CYU1-4.png)

#### Feedback — Version 2

<!-- -->

1.  The amplitude is $|a|=|4|=4$.

2.  Since $b=2$, the period is $\dfrac{360^{\circ}}{|b|}=\dfrac{360^{\circ}}{2}=180^{\circ}$.

3.  The base function is $y=\cos \left(x^{\circ}\right)$.

    ![A plot of y = cos(x).](../../../assets/cemc/exponential-and-trigonometric-functions/2b5c2ea1-ET2-04-CYU1-3.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Graphing Transformations of Sine and Cosine Functions](https://ggbm.at/z8mbzykj)

## Combined Transformations

### Explore This 2

#### Description

Given sinusoidal functions $f(x) = \sin(x^\circ)$ and $g(x)=a \sin(x^\circ)+k$, how are the values of $a$ and $k$ related to the maximum and minimum $y$-values of $g(x)$?

$a = 3$, $k = 1$

![The maximums of g of x lies on the line y = 4 and the minimums lie on the line y = negative 2. g of x = 3 sine (x degrees) + 1.](../../../assets/cemc/exponential-and-trigonometric-functions/848f236f-ET2-04-XT2-1.png)

$a = -2$, $k = 3$

![The maximums of g of x lies on the line y = 5 and the minimums lie on the line y = 1. g of x = negative 2 times sine (x degrees) + 3](../../../assets/cemc/exponential-and-trigonometric-functions/c8a05c9c-ET2-04-XT2-2.png)

$a = -0.6$, $k = -2$

![The maximums of g of x lies on the line y =negative 1.4 and the minimums lie on the line y = negative 2.6. g of x = negative 0.6 times sine (x degrees) minus 2](../../../assets/cemc/exponential-and-trigonometric-functions/f7650814-ET2-04-XT2-3.png)

$a = 2$, $k = -3$

![The maximums of g of x lies on the line y = negative 1 and the minimums lie on the line y = negative 5. g of x = 2 times sine x degrees minus 3.](../../../assets/cemc/exponential-and-trigonometric-functions/2313f8bb-ET2-04-XT2-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Explore Transformations of Sinusoidal Functions](https://ggbm.at/yfxbtmgh)

### Explore This 2 Summary

In this activity, you might have set $a=3$ and $k=-2.6$ and seen this graph.

$g\left(x\right)=3\cos\left(x^\circ\right)-2.6$

![](../../../assets/cemc/exponential-and-trigonometric-functions/47fd522f-xt2-summary-1.svg)

$a= 3$, $k= -2.6$

The maximum of $g(x)$, in this case, is $0.4$. And you might have noticed that this is $-2.6 +3$.

The minimum is $-5.6$, which is equal to $-2.6 -3$.

That is:

<!-- -->

-   **Maximum**: $0.4=-2.6+3$
-   **Minimum**: $-5.6=-2.6-3$

![](../../../assets/cemc/exponential-and-trigonometric-functions/a38ac698-xt2-summary-1b.svg)

Let's look at another example.

$g\left(x\right)=0.6\sin\left(x^\circ\right)+3$

If $g\left(x\right)=0.6\sin\left(x^\circ\right)+3$, $a=0.6$ and $k =3$, and this is the graph.

![](../../../assets/cemc/exponential-and-trigonometric-functions/b6725b7a-xt2-summary-2.svg)

$a= 0.6$, $k= 3$

The maximum this time is $3.6$. This is $3 +0.6$ or $k + |a|$ again.

The minimum is $2.4$, and this is $3 -0.6$ or $k -|a|$.

That is:

<!-- -->

-   **Maximum**: $3.6=3+0.6$
-   **Minimum**: $2.4=3-0.6$

![](../../../assets/cemc/exponential-and-trigonometric-functions/524bb39a-xt2-summary-2b.svg)

### Range of Sinusoidal Functions

Let's summarize our Explore This observations.

The functions $y=a\sin\left(x^\circ\right)+k$ and $y=a\cos\left(x^\circ\right)+k$ have

<!-- -->

-   a maximum value of $k+\lvert a\rvert$, and
-   a minimum value of $k-\lvert a\rvert$.

![The axis of equation is y = k. A distance of absolute value of a is drawn between the axis of equation and the maximum line y = k + absolute value of a. A distance of absolute value of a is drawn between the axis of equation and the minimum line y = k minus absolute value of a.](../../../assets/cemc/exponential-and-trigonometric-functions/8cc427fa-range-3.svg)

Another way of thinking about this is that the maximum is an amplitude distance above the horizontal axis of the function, while the minimum is an amplitude distance below the horizontal axis.

If we know the maximum and minimum values, that means we also know the range of $y$.

!!! info ""

    The range of $y=a\sin\left(x^\circ\right)+k$ and $y=a\cos\left(x^\circ\right)+k$ is

    $\left\{y\in\mathbb{R}\mid k-\lvert a\rvert \le y\le k+\lvert a\rvert\right\}$

Let's try to graph a specific function from its equation.

### Example 2

!!! info ""

    Graph at least two cycles of $g\left(x\right)=-2\sin\left(x^\circ\right)+4$.

We will answer this question using two different approaches, a transformations approach like you might have used in other units, and a key points approach using the properties of the sinusoidal function.

We will apply the transformation approach first.

#### Solution 1: Transformation approach

<!-- -->

-   Start with the base function $f\left(x\right)=\sin\left(x^\circ\right)$
-   The coefficient of $-2$ tells us that there is a reflection in the $x$-axis
-   The coefficient of $-2$ tells us that there is a vertical stretch by a factor of $2$
-   Translation up $4$ units

To graph our function, we can begin with a single cycle of the sine function.

![](../../../assets/cemc/exponential-and-trigonometric-functions/f40c8c3d-ex2-sol1-1.svg)

We reflect it in the $x$-axis.

![One cycle of y = negative sine (x degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/b9e503a3-ex2-sol1-2.svg)

Next, we stretch the maximum and minimum points so that they are $2$ times their distance from the $x$-axis.

![One cycle of y = negative 2 sine (x degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/61818e25-ex2-sol1-3.svg)

And lastly, we translate the cycle up $4$ units.

![One cycle of y = negative 2 sine (x degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/40a99682-ex2-sol1-4.svg)

We repeat the cycle to obtain the graph needed.

![y = negative 2 sine (x degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/12a37777-ex2-sol1-5.svg)

#### Solution 2: Key points approach

It is always a good idea to have a backup strategy to solving a problem. Here is an overview of the key points approach using the properties of sinusoidal functions.

<!-- -->

-   First, we will identify the axis, maximum, and minimum values using $a$ and $k$.
-   We will plot the $y$-intercept for the beginning of a cycle of our function.
-   We will plot the endpoint of the cycle using the period.
-   Finally, we will plot $3$ more key points to divide cycle into $4$ equal parts.

For our given function, $k=4$, so the axis is at $y= 4$. The amplitude is $2$. So the maximum is $6$, and the minimum is $2$.

![Horizontal lines are drawn at y = 6, y = 4, and y = 2.](../../../assets/cemc/exponential-and-trigonometric-functions/7e727dc4-ex2-sol2-1a.svg)

The sine function has a point on the axis when $x=0$. So the beginning of our cycle is at $\left(0,4\right)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/3b7e28f2-ex2-sol2-2.svg)

The period is $360^\circ$, so the end of the cycle is also on the axis at the point $\left(360,4\right)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/b1ad95a3-ex2-sol2-3.svg)

The midpoint of the cycle would be at $\left(180,4\right)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/e3fa0da4-ex2-sol2-4.svg)

For the last two key points, we need to remember that there is a reflection in the $x$-axis, so our cycle will go down to the minimum point, $\left(90,2\right)$, before it reaches the maximum point at $\left(270,6\right)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/d2ce2369-ex2-sol2-4b.svg)

The five key points of one cycle are $\left(0,4\right)$, $\left(360,4\right)$, $\left(180,4\right)$, $\left(90,2\right)$, and $\left(270,6\right)$. Connecting these points and repeating the cycle, we have our graph.

![y = negative 2 times sine (x degrees) all plus 4 is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/69e8b507-ex2-sol2-5.svg)

### Check Your Understanding 2

#### Question — Version 1

Identify the graph of $y=-3 \sin \left(x^{\circ}\right)+\dfrac{1}{2}$.

**Graph A**

![Key points are (0, 0.5), (90, 3.5), (180, 0.5), (270, negative 2.5), and (360, 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/132d2b10-ET2-04-CYU2-5.gif)

**Graph B**

![Key points include (0, negative 3), (90, negative 2.5), (180, negative 3), (270, negative 3.5), and (360, negative 3).](../../../assets/cemc/exponential-and-trigonometric-functions/8dc20ffb-ET2-04-CYU2-6.gif)

**Graph C**

![Key points include (0, 0.5), (90, negative 2.5), (180, 0.5), (270, 3.5), and (360, 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/932976ad-ET2-04-CYU2-7.gif)

**Graph D**

![Key points include (0, negative 2.5), (90, 0.5), (180, 3.5), (270, 0.5), and (360, negative 2.5).](../../../assets/cemc/exponential-and-trigonometric-functions/31c365ad-ET2-04-CYU2-8.gif)

#### Answer — Version 1

Graph C: ![Key points include (0, 0.5), (90, negative 2.5), (180, 0.5), (270, 3.5), and (360, 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/932976ad-ET2-04-CYU2-7.gif)

#### Feedback — Version 1

The base function is $y=\sin \left(x^{\circ}\right)$ with a reflection in the $x$-axis, a maximum value of $\dfrac{1}{2}+|-3|=\dfrac{7}{2}$, and a minimum value of $\dfrac{1}{2}-|-3|=-\dfrac{5}{2}$ .

#### Question — Version 2

Identify the graph of $y=-\dfrac{3}{2} \cos \left(x^{\circ}\right)-1$.

**Graph A**

![Key points are (0, negative 1), (90, negative 2.5), (180, negative 1), (270, 0.5), and (360, negative 1).](../../../assets/cemc/exponential-and-trigonometric-functions/3c010786-ET2-04-CYU2-1.gif)

**Graph B**

![Key points include (0, negative 2.5), (90, negative 1), (180, 0.5), (270, negative 1), and (360, negative 2.5).](../../../assets/cemc/exponential-and-trigonometric-functions/26ff9e23-ET2-04-CYU2-2.gif)

**Graph C**

![Key points include (0, negative 2.5), (90, negative 1.5), (180, negative 0.5), (270, negative 1.5), and (360, negative 2.5).](../../../assets/cemc/exponential-and-trigonometric-functions/af651134-ET2-04-CYU2-3.gif)

**Graph D**

![Key points include (0, 0.5), (90, negative 1), (180, negative 2.5), (270, negative 1), and (360, 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/588c134a-ET2-04-CYU2-4.gif)

#### Answer — Version 2

**Graph B:**![Key points include (0, negative 2.5), (90, negative 1), (180, 0.5), (270, negative 1), and (360, negative 2.5).](../../../assets/cemc/exponential-and-trigonometric-functions/26ff9e23-ET2-04-CYU2-2.gif)

#### Feedback — Version 2

The base function is $y=\cos \left(x^{\circ}\right)$ with a reflection in the $x$-axis, a maximum value of $-1+\left|-\dfrac{3}{2}\right|=\dfrac{1}{2}$, and a minimum value of $-1-\left|-\dfrac{3}{2}\right|=-\dfrac{5}{2}$ .

### Combinations of Transformations

In the previous example, the base function $y=\sin\left(x^\circ\right)$ had a combination of vertical transformations applied to it to obtain $y=a\sin\left(x^\circ\right)+k$.

!!! info ""

    Recall

    For a function $f\left(x\right)$, to obtain an accurate graph for $g\left(x\right)=af\left(b\left(x-h\right)\right)+k$ using a transformations approach,

    <!-- -->

    -   a reflection in the $x$-axis and a vertical stretch or compression must be completed before a vertical translation; and
    -   a reflection in the $y$-axis and a horizontal stretch or compression must be completed before a horizontal translation.

### Reflections in the $y$-Axis and Sinusoidal Functions

In a previous lesson, we observed the following.

<!-- -->

-   When the sine function is reflected in the $y$-axis, the effect is the same as reflection in the $x$-axis.

![Notice that the graph of sin of negative x is the same as the graph of negative sin of x.](../../../assets/cemc/exponential-and-trigonometric-functions/7269c2ad-reflection-sine.svg)

<!-- -->

-   When the cosine function is reflected in the $y$-axis, the effect is the same as having no reflection.

![](../../../assets/cemc/exponential-and-trigonometric-functions/c4a1e9e5-reflection-cosine.svg)

As a result of these facts, many applications of sinusoidal functions strictly use positive values for the parameter $b$.

Let's look at what happens to $y=\sin\left(x^\circ\right)$ or $y=\cos\left(x^\circ\right)$ when a combination of horizontal transformations are applied to obtain $y=\sin\left(b\left(x-h\right)^\circ\right)$ or $y=\cos\left(b\left(x-h\right)^\circ\right)$, respectively.

### Example 3

!!! info ""

    Graph $g\left(x\right)=\sin\left(-\dfrac23\left(x-45\right)^\circ\right), ~0\le x\le720$.

In this example, we will again look at the transformations approach and the key points approach to answering the question. Even though you might prefer one approach over the other, spending time during practice exercises will strengthen less familiar skills and allow for careful consideration of the advantages and disadvantages of different techniques. Let's begin with the transformation approach.

#### Solution 1: Transformations approach

<!-- -->

-   For the given equation, we know we must start with $f\left(x\right)=\sin\left(x^\circ\right)$ as our base function.
-   The $b$-value of $-\dfrac{2}{3}$ tells us we must apply a reflection in the $y$-axis.
-   The $b$-value of $-\dfrac{2}{3}$ tells us we have a horizontal stretch by a factor of $\dfrac{3}{2}$.
-   We have a phase shift to the right $45^\circ$.

To more clearly see our work when graphing, we will show one cycle for the intermediate steps and graph the function on the required domain for the final answer.

One cycle of our basic sine function could be from $x =0$ to $x =360$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/40d32515-ex3-sol1-1.svg)

Reflecting in the $y$-axis, the cycle will go from $x =-360$ to $x =0$.

![One cycle of y = sine (negative x degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/5433fc29-ex3-sol1-2.svg)

Stretching this horizontally by $\dfrac{3}{2}$, the cycle goes from $x=-540$ to $x=0$.

![One cycle of y = sine (negative two-thirds x degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/29b6d329-ex3-sol1-3.svg)

Finally, shifting the cycle $45^\circ$ to the right, we have the correct function.

![One cycle of y = sine (negative two-thirds times quantity (x minus 45) degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/04240af4-ex3-sol1-4.svg)

We can extend to a larger domain.

![y = sine (negative two-thirds times quantity (x minus 4) degrees) is plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/a52f2436-ex3-sol1-4a.svg)

Finally, adjust for the domain required.

![The function is drawn between x =0 and x = 720.](../../../assets/cemc/exponential-and-trigonometric-functions/5e9e02b3-ex3-sol1-5.svg)

#### Solution 2: Key points approach

Now, let's graph the function using the key points approach. Here is an overview of this procedure.

<!-- -->

-   Identify phase shift and image of the $y$-intercept to find the beginning of a cycle of the graph.
-   Identify period to find the endpoint of our cycle.
-   The reflection will help us to locate $3$ more key points to divide cycle into four equal parts.
-   Lastly, we will extend the graph to the required domain, if needed.

On the graph, the phase shift tells us a cycle could begin with $x=45$. Since we are graphing a sine function, the image of the $y$-intercept must be on the horizontal axis of the graph or at the point $(45,0)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/6d253c70-ex3-sol2-1a.svg)

The period is $360^\circ \times \dfrac{3}{2} = 540^\circ$, so the end point of our cycle will be when $x= 45 +540$ or at the point $(585, 0)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/25ce6599-ex3-sol2-2.svg)

The midpoint of the cycle will be the average of $45$ and $585$ or at the point $(315,0)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/8553e69b-ex3-sol2-3.svg)

For the sine function a reflection in the $y$-axis has a same effect as a reflection in the $x$-axis, so our cycle will reach a minimum first at $(180,-1)$ and a maximum later at $(450,1)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/af2db642-ex3-sol2-3b.svg)

The key points of one cycle are $\left(45,0\right)$, $\left(585,0\right)$, $\left(315,0\right)$, $\left(180,-1\right)$, and $\left(450,1\right)$.

Connecting these points and extending the graph, we have answered the question.

![](../../../assets/cemc/exponential-and-trigonometric-functions/c0a03e87-ex3-sol2-4.svg)

Notice that the key points approach — all of the intermediate steps were part of a final answer because it directly uses the properties of the function we were asked to graph.

Let's look at another example with horizontal transformations and the key points approach for graphing sinusoidal functions.

### Example 4

!!! info ""

    Given $g\left(x\right)=\cos\left(\left(4x+120\right)^\circ\right)$, complete the following.

    <!-- -->

    a.  Identify the period and the phase shift of $g\left(x\right)$.
    b.  Graph at least two cycles of $y=g\left(x\right)$.

#### Solution — Part A

From the equation, the period is $\dfrac{360^\circ}{\lvert b\rvert}=\dfrac{360^\circ}{4}=90^\circ$.

To correctly identify the phase shift for a cosine function, we need to rewrite the equation in the form $y=\cos\left(b\left(x-h\right)^\circ\right)$. Notice we have to factor the coefficient of $4$.

$\begin{aligned} g(x) &=\cos \left((4 x+120)^{\circ}\right) \\ &=\cos \left(4(x+30)^{\circ}\right) \end{aligned}$

The phase shift is $30^\circ$ to the left.

#### Solution — Part B

Recall we have already found the following:

<!-- -->

-   Period: $90^\circ$
-   Phase shift: ​​​$30^\circ$ left

To graph this function, the phase shift tells us a cycle could begin at $x=-30$. Since we have a cosine function with no reflections, the cycle will begin at the maximum point, $(-30, 1)$. The period of $90^\circ$ means that the endpoint of our cycle is another maximum at $(60,1)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/1ef50fca-ex4-partb-2.svg)

The period divided by $4$ tells us that our key points will be $22.5^\circ$ apart. From our first maximum, we will be at the axis at $(-7.5,0)$, then at a minimum at $(15,-1)$, then another axis point at $(37.5,0)$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/0dbbb7b9-ex4-partb-3.svg)

The key points of one cycle are $\left(-30,1\right)$, $\left(60,1\right)$, $\left(-7.5,0\right)$, $\left(15,-1\right)$, and $\left(37.5,0\right)$. Connecting these points and repeating the cycle, we have our graph.

![](../../../assets/cemc/exponential-and-trigonometric-functions/8ff64f99-ex4-partb-4.svg)

### Properties of Sinusoidal Functions

The effect of combining transformations on the sine or cosine function are summarized here.

| Property | $y=a\sin\left(b\left(x-h\right)^\circ\right)+k$<br>$y=a\cos\left(b\left(x-h\right)^\circ\right)+k$ |
| --- | --- |
| Maximum | $k+\lvert a\rvert$ |
| Minimum | $k-\lvert a\rvert$ |
| Amplitude | $\lvert a\rvert$, $a\neq0$ |
| Period | $\dfrac{360^\circ}{\lvert b\rvert}$, $b\neq0$ |
| Phase Shift | $h^\circ$ (left if $h\lt 0$, right if $h\gt0$) |
| Equation of Axis | $y=k$ |
| Range | $\left\{y\in\mathbb{R}\mid k-\lvert a\rvert\le y\le k+\lvert a\rvert\right\}$ |

### Example 5

!!! info ""

    For Gander, Newfoundland and Labrador, Canada, the number of hours of daylight $y$ can be predicted using the function $y=-4\cos\left(\dfrac{72}{73}\left(x+10\right)\right)+12.2$, where $x$ is the day of the year in 2019.

    How many hours of daylight would there be on the longest and shortest days of 2019?

??? success "Solution"

    To answer this question, it is not necessary to make a table of values or graph the given function.

    On the longest day of the year, the number of hours of daylight would be the maximum value for the function. On the shortest day, the number of hours of daylight would be the minimum value.

    To determine the maximum and minimum, we need the values of $a$ and $k$.

    $$
    \text{Maximum}=k+\lvert a\rvert=12.2+4=16.2
    $$

    $$
    \text{Minimum}=k-\lvert a\rvert=12.2-4=8.2
    $$

    The longest day would have $16.2$ hours or $16$ hours and $12$ minutes of daylight.

    The shortest day would have $8.2$ hours or $8$ hours and $12$ minutes of daylight.

    !!! info ""

        **Note:** Since the units for the independent variable are measured in days, we do not use the degree symbol in the function.

### Check Your Understanding 3

#### Question — Version 1

Identify the graph of $y=\cos \left(2(x+60)^{\circ}\right)$.

**Graph A**

![Key points include (negative 60, 1), (120, 0), (300, negative 1), (480, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/83e30d04-ET2-04-CYU3-1.png)

**Graph B**

![Key points include (60, 1), (105, 0), (150, negative 1), (195, 0), and (240, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/e94a2ab0-ET2-04-CYU3-2.png)

**Graph C**

![Key points include (negative 60, 1), (negative 15, 0), (30, negative 1), (75, 0), and (120, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/5baea28c-ET2-04-CYU3-3.png)

**Graph D**

![Key points include (negative 15, 1), (30, 0), (75, negative 1), (120, 0), and (165, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/ead28788-ET2-04-CYU3-4.png)

#### Answer — Version 1

**Graph C**

![Key points include (negative 60, 1), (negative 15, 0), (30, negative 1), (75, 0), and (120, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/5baea28c-ET2-04-CYU3-3.png)

#### Feedback — Version 1

<!-- -->

-   The base function is $y=\cos \left(x^\circ\right)$.
-   The period is $\dfrac{360^{\circ}}{|2|}=180^{\circ}$.
-   Since $y=\cos \left(2(x+60)^{\circ}\right)$, the phase shift is $60^{\circ}$ to the left.

#### Question — Version 2

Identify the graph of $y=\sin \left(\left(\dfrac{2}{3} x+90\right)^{\circ}\right)$.

**Graph A**

![Key points include (0,0), (60, negative 1), (120, 0), (180, 1), and (240, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/77528fb4-ET2-04-CYU3-5.png)

**Graph B**

![Key points include (negative 30, 0), (30, negative 1), (90, 0), (150, 1), and (210, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/16e0e616-ET2-04-CYU3-6.png)

**Graph C**

![Key points include (0, 0), (60, 1), (120, 0), (180, negative 1), and (240, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/305ef670-ET2-04-CYU3-7.png)

**Graph D**

![Key points include (negative 135, 0), (0, 1), (135, 0), (270, negative 1), and (405, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/6495b9d7-ET2-04-CYU3-8.png)

#### Answer — Version 2

**Graph D**

![Key points include (negative 135, 0), (0, 1), (135, 0), (270, negative 1), and (405, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/6495b9d7-ET2-04-CYU3-8.png)

#### Feedback — Version 2

<!-- -->

-   The base function is $y=\sin \left(x^{\circ}\right)$.
-   The period is $\dfrac{360^{\circ}}{\left|\frac{2}{3}\right|}=360^{\circ} \cdot \dfrac{3}{2}=540^{\circ}$.
-   Since $\sin \left(\left(\dfrac{2}{3} x+90\right)^{\circ}\right)=\sin \left(\dfrac{2}{3}(x+135)^{\circ}\right)$, the phase shift is $135^{\circ}$ to the left.

## Strategies for Graphing Sinusoidal Functions

### Variables vs. Parameters

The equation $y=\sin\left(x^\circ\right)$ is a sinusoidal function with variables $x$ and $y$. These are the variables used in a table of values or a graph of $y=\sin\left(x^\circ\right)$.

**![The graph of sin(x).](../../../assets/cemc/exponential-and-trigonometric-functions/79d6e640-sine.svg)**

!!! info ""

    A **parameter** is an unknown in an equation that takes on different values to modify the shape or location of a function but does not affect the type of function.

For example, in the equation $y=a\sin\left(b\left(x-h\right)^\circ\right)+k$, the parameters $a$, $b$, $h$, and $k$ take on different values to reflect, stretch, or translate the sine function but the resulting graph is still a wave function.

In this section, we examine the combined effects of parameters on sinusoidal functions and strategies to graph efficiently.

### Try This Revisited

!!! info ""

    Given $g\left(x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4$, answer the following questions.

    <!-- -->

    a.  Complete the table of properties.

        | Property | $g\left(x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4$ |
        | --- | --- |
        | Maximum |   |
        | Minimum |   |
        | Amplitude |   |
        | Period |   |
        | Phase Shift |   |
        | Equation of Axis |   |
        | Range |   |

    b.  Graph $g\left( x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4,\ 0\le x \le 720$.

#### Solution — Part A

For $g\left(x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4$, $a=-2$, $b=3$, $h=60$, and $k=4$.

Hence, the table of properties looks like this:

| Property | $y=a\sin\left(b\left(x-h\right)^\circ\right)+k$ | $g\left(x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4$ |
| --- | --- | --- |
| Maximum | $k+\lvert a\rvert$ | $4+\lvert -2\rvert =6$ |
| Minimum | $k-\lvert a\rvert$ | $4-\lvert -2\rvert=2$ |
| Amplitude | $\lvert a\rvert$, $a\neq0$ | $\lvert -2\rvert=2$ |
| Period | $\dfrac{360^\circ}{\lvert b\rvert}$, $b\neq0$ | $\dfrac{360^\circ}{\lvert 3\rvert}=120^\circ$ |
| Phase Shift | $h^\circ$ | $60^\circ$ to the right |
| Equation of Axis | $y=k$ | $y=4$ |
| Range | $\left\{y\in\mathbb{R}\mid k-\lvert a\rvert\le y\le k+\lvert a\rvert\right\}$ | $\left\{y\in\mathbb{R}\mid2\le y\le6\right\}$ |

Knowing the properties of a sinusoidal function can help us to graph the function and check our work.

#### Solution — Part B

We will discuss three different approaches you might take to graph this function. Two of these you may have used in earlier units to graph other functions, and the third uses the properties of sinusoidal functions.

For all three approaches, interpreting the parameters $a$, $b$, $h$, and $k$, in this order, will enable us to identify the transformations to apply to produce an accurate sketch.

**Method 1: Transformations approach**

To keep our graph from getting too cluttered, we will show only one cycle of the intermediate functions until we get to the last step.

Start with the graph of the base function $f\left(x\right)=\sin\left(x\right)$.

![One cycle of sine x between 0 and 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/cc2cec6c-ttr-method1-1.svg)

Since $a=-2$, there is a reflection in the $x$-axis together with a vertical stretch by a factor of two.

![One cycle of y = negative 2 sine x between 0 and 360 degrees, along with sine x between 0 and 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/99184062-ttr-method1-2.svg)

Since $b=3$, there is a horizontal compression by a factor of three. Hence the $x$-intercepts become $0$, $60$, and $120$.

![One cycle of y = negative 2 sine 3x between 0 and 360 degrees, along with negative 2 sine x between 0 and 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/71c004f9-ttr-method1-3.svg)

With $h=60$ and $k=4$, there is a phase shift of $60$ to the right and a translation $4$ units up.

![One cycle of y = negative 2 sine 3 bracket x minus 60 bracket plus 4 between 0 and 360 degrees, along with negative 2 sine 3x between 0 and 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/17d4bd86-ttr-method1-4.svg)

Now that we have one cycle correctly graphed, we can repeat the cycle to fill out the domain from $0$ to $720$ as required. The base function is shown again here for comparison.

![y = negative 2 sine 3 bracket x minus 60 bracket plus 4 between 0 and 720 degrees, along with sine x between 0 and 720 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/53e8f778-ttr-method1-5.svg)

**Method 2: Transformations table approach**

For this approach, instead of drawing three intermediate sketches, we will transform points on $f\left(x\right)=\sin\left(x\right)$ directly to points that lie on $g\left(x\right)=-2\sin\left(3\left(x-60\right)^\circ\right)+4$.

We start with the key points on one cycle of $f\left(x\right)=\sin\left(x\right)$. The key points are $(0,0)$, $(90,1)$, $(180,0)$, $(270,-1)$, and $(360,0)$.

![Sine x between 0 and 360 degrees with key points plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/4c5041f2-ttr-method2-1.svg)

Applying the transformations, in order, to each of these key points gives us these results:

| Key Point<br> on $f\left(x\right)$<br>$\left(x,y\right)$ | Reflect in $x$-axis and Vertical Stretch by $2$<br>$\left(x,-2y\right)$ | Horizontal Compression by $3$<br>$\left(\dfrac13 x,-2y\right)$ | Phase Shift $60^\circ$ right and Translate $4$ up<br>$\left(\dfrac13 x+60,-2y+4\right)$ |
| --- | --- | --- | --- |
| $\left(0,0\right)$ | $\left(0,0\right)$ | $\left(0,0\right)$ | $\left(60,4\right)$ |
| $\left(90,1\right)$ | $\left(90,-2\right)$ | $\left(30,-2\right)$ | $\left(90,2\right)$ |
| $\left(180,0\right)$ | $\left(180,0\right)$ | $\left(60,0\right)$ | $\left(120,4\right)$ |
| $\left(270,-1\right)$ | $\left(270,2\right)$ | $\left(90,2\right)$ | $\left(150,6\right)$ |
| $\left(360,0\right)$ | $\left(360,0\right)$ | $\left(120,0\right)$ | $\left(180,4\right)$ |

Hence, the key points on $g\left(x\right)$ are $\left(60,4\right)$, $\left(90,2\right)$, $\left(120,4\right)$, $\left(150,6\right)$, and $\left(180,4\right).$

Notice also that if $\left(x,y\right)$ lies on $f\left(x\right)$, then $\left(\dfrac13 x+60,-2y+4\right)$ lies on $g\left(x\right)$.

Here is the graphed transformation of one cycle of $f\left(x\right)$ to $g\left(x\right)$:

![Negative 2 sine 3 bracket x minus 60 bracket plus 4 between 60 and 180 degrees with key points plotted, along with sine x from 0 to 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/2772e09d-ttr-method2-2.svg)

Finally, since the question requires that we graph $g\left(x\right)$ for $0 \le x \le 720$, our final graph will look like this:

![y = negative 2 sine 3 bracket x minus 60 bracket plus 4 between 0 and 720 degrees with key points plotted, along with sine x from 0 to 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/b4affd5c-ttr-method2-3.svg)

**Method 3: Key points approach**

Our last approach is to use the properties of $g\left(x\right)$ to graph the function. We have used this approach in other examples, but this function involves all of the parameters, which we have not seen before.

As before, begin with one cycle of our base function, $f\left(x\right)=\sin\left(x\right)$.

![Sine x from 0 to 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/1600aeb3-ttr-method3-1.svg)

In the previous approaches to this question, the origin was not affected by reflections and stretches, but only by phase shifts and vertical translations. This means that we can use the shifts to identify the image of the axes.

Our shifts are $60$ to the right and $4$ up, so the image of the $x$-axis is $y=4$ and the image of the $y$-axis is $x=60$.

![Dotted lines at y equals 4 and x equals 60 have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/fcf911bc-ttr-method3-2.svg)

Previously, we identified that the maximum value is $6$ and the minimum value is $2$.

![Additional dotted lines at y equals 6 and y equals 2 have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/46cf0ea4-ttr-method3-3.svg)

Since the base function is the sine function with a key point at the origin, the beginning of a cycle for $g\left(x\right)$ could be at $\left(60, 4\right)$. The period is $120$ degrees, so the end of the cycle is at $\left(60+120, 4\right)$, or $\left(180,4\right)$.

The middle key point is at $\left(120,4\right)$.

![Points (60,4), (180,4) and (120,4) have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/61d63130-ttr-method3-4.svg)

We need two more key points to divide the cycle into 4 equal parts. The reflection in the $x$-axis means that we reach the minimum first at $\left(90,2\right)$ and the maximum is at $\left(150,6\right)$.

![The minimum and maximum points have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/7b26cc4a-ttr-method3-5.svg)

Let's join the points with a smooth curve.

![](../../../assets/cemc/exponential-and-trigonometric-functions/c97a9569-ttr-method3-6.svg)

Finally, repeating this cycle to the required domain, we have our graph.

![Negative 2 sine 3 bracket x minus 60 bracket plus 4 between 0 and 720 degrees with key points plotted, along with sine x from 0 to 720 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/072508d7-ttr-method3-7.svg)

Having more than one approach to graphing gives us more flexibility when solving difficult problems and is useful for checking our work.

Here is a summary of the steps in the key points approach:

!!! info ""

    **Key Points Approach to Graphing Sinusoidal Functions**

    <!-- -->

    1.  Write the function in the form $g\left(x\right) = af\left(b\left(x-h\right)^\circ\right)+k$.
    2.  Identify the parameters $a$, $b$, $h$, and $k$, and the properties of $g\left(x\right)$.
    3.  Identify $5$ key points of one cycle.
    4.  Connect key points and extend graph as required.

### Check Your Understanding 4

#### Question — Version 1

Use the function $y=\dfrac{1}{2} \cos \left(-(x+60)^{\circ}\right)+3$ to complete the following:

<!-- -->

1.  What is the amplitude?
2.  What is the period?
3.  What is the phase shift?
4.  What is the equation of axis?
5.  Plot the function.

#### Answer — Version 1

<!-- -->

1.  The amplitude $=\dfrac{1}{2}$.
2.  The period $=\dfrac{360^{\circ}}{|-1|}=360^{\circ}$.
3.  The phase shift is $60^{\circ}$ to the left.
4.  The equation of the axis is $y=3$.
5.  ![A plot of y = cos(x) and y = one-half cosine of the quantity negative bracket x plus 60 end bracket all plus 3. Key points include (negative 60, 3.5), (30, 3), (120, 2.5), (210, 3), and (300, 3.5).](../../../assets/cemc/exponential-and-trigonometric-functions/726826a0-ET2-04-CYU4-1.png)

#### Question — Version 2

Use the function $y=-\dfrac{3}{2} \sin \left((x+150)^{\circ}\right)-\dfrac{9}{4}$ to complete the following:

<!-- -->

1.  What is the amplitude?
2.  What is the period?
3.  What is the phase shift?
4.  What is the equation of axis?
5.  Plot the function.

#### Answer — Version 2

<!-- -->

1.  The amplitude $=\dfrac{3}{2}$.
2.  The period $=\dfrac{360^{\circ}}{|1|}=360^{\circ}$.
3.  The phase shift is $150^{\circ}$ to the left.
4.  The equation of the axis is $y=-\dfrac{9}{4}$.
5.  ![A plot of y = sin(x) and y = negative three-halves sine of the quantity x plus 150 all subtract nine-quarters. Key points are plotted at x = negative 60, 30, 120, 210, and 300.](../../../assets/cemc/exponential-and-trigonometric-functions/5cab46ca-ET2-04-CYU4-2.png)

#### Question — Version 3

Use the function $y=\sin \left(-2(x+120)^{\circ}\right)-2$ to complete the following:

<!-- -->

1.  What is the amplitude?
2.  What is the period?
3.  What is the phase shift?
4.  What is the equation of axis?
5.  Plot the function.

#### Answer — Version 3

<!-- -->

1.  The amplitude $=1$.

2.  The period $=\dfrac{360^{\circ}}{|-2|}=180^{\circ}$.

3.  The phase shift is $120^{\circ}$ to the left.

4.  The equation of the axis is $y=-2$.

5.  ![A plot of y = sin(x) and y = sine of quantity negative 2 times bracket x + 120 end bracket all subtract 2. Key points are plotted at x = negative 30, 15, 60, 105, and 135.](../../../assets/cemc/exponential-and-trigonometric-functions/5df8413b-ET2-04-CYU4-3.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Transformations of Sinusoidal Functions](https://ggbm.at/t9d9cz3c)

### Example 6

!!! info ""

    Graph at least two cycles of the function $g\left(x\right) = 3\cos\left(\left(\dfrac97x+90\right)^\circ\right)-2$.

??? success "Solution"

    We will use the key points approach to graph $g\left(x\right)$.

    **Step 1: Write the function in the form $g\left(x\right) = af\left(b\left(x-h\right)^\circ\right)+k$**

    $\begin{aligned} g\left(x\right) &= 3\cos\left(\left(\dfrac97x+90\right)^\circ\right)-2\\ &= 3\cos\left(\dfrac97\left(x+70\right)^\circ\right)-2 \end{aligned}$

    **Step 2: Identify the parameters** $a$, $b$, $h$, **and** $k$, **and the properties of $g\left(x\right)$**

    | Parameter | Property of $g\left(x\right)$ |
    | --- | --- |
    | $a=3$ | amplitude is $3$ |
    | $b = \dfrac97$ | period is $360\div\dfrac97 = 280^\circ$ |
    | $h=-70$ | phase shift to the left $70^\circ$ |
    | $k=-2$ | equation of the axis is $y=-2$ |

    **Step 3: Identify $5$ key points of one cycle**

    Graph one cycle of the base function, $f\left(x\right)=\cos\left(x\right)$.

    ![Cosine x from 0 to 360 degrees.](../../../assets/cemc/exponential-and-trigonometric-functions/a4237ed6-ex6-1.svg)

    From the phase shift, we know the image of the $y$-axis will be at $x=-70$.

    From the vertical shift, we know the image of the $x$-axis will be at $y=-2$.

    ![The lines x equals negative 70 and y equals negative 2 have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/5f49d1a8-ex6-2.svg)

    With $a = 3$, the maximum of our function is $-2+3=1$ and the minimum is $-2-3= -5$.

    ![The lines 7 equals 1 and y equals negative 5 have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/371d11c6-ex6-3.svg)

    Since we are graphing a cosine function, the beginning of one cycle could be at the maximum on the image vertical axis at the point $\left(-70,1\right)$.

    The period tells us that the end of the cycle would be $280^\circ$ later, at the point $\left(-70+280, 1\right)$, or $\left(210, 1\right)$.

    Thus, the midpoint of the cycle would be a minimum at $\left(70, -5\right)$.

    Here's what we have so far.

    ![Points (negative 70, 1), (210, 1), and (70, negative 5) have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/4b63b92b-ex6-4.svg)

    Lastly, the points on the axis are $\left(0,-2\right)$ and $\left(140,-2\right)$, as shown below.

    ![Points (0, negative 2), and (140, negative 2) have been added to the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/41997895-ex6-5.svg)

    **Step 4: Connect key points and extend graph as required**

    Connecting these points and drawing a second cycle, we have completed our graph.

    ![3 cosine (negative 9 sevenths x minus 90) minus 2 from negative 70 to 490, along with cosine x from 0 to 360.](../../../assets/cemc/exponential-and-trigonometric-functions/530f3b21-ex6-6.svg)

### Check Your Understanding 5

#### Question — Version 1

Given the function $y=\frac{5}{2} \sin \left(\frac{3}{2}(x+60)^{\circ}\right)+1$, determine the following:

<!-- -->

1.  What is the amplitude?
2.  What is the maximum?
3.  What is the minimum?
4.  What is the period?
5.  What is the phase shift?
6.  What is the equation of the axis?
7.  Graph the function.

#### Answer — Version 1

<!-- -->

1.  The amplitude $=\dfrac{5}{2}$.
2.  The maximums lie on the line $y= 3.5$.
3.  The minimums lie on the line $y = -1.5$.
4.  The period $=\dfrac{360^{\circ}}{\left|\frac{3}{2}\right|}=240^{\circ}$.
5.  The phase shift is $60^{\circ}$ to the left.
6.  The equation of the axis is $y=1$.
7.  ![Key points of the function include (negative 60, 1), (0, 3.5), (60, 1), (120, negative 1.5), and (180, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/b3978448-ET2-04-CYU5-1.png)

Question — Version 2

Given the function $y=-\cos \left(\frac{3}{4}(x+60)^{\circ}\right)+2$, determine the following:

<!-- -->

1.  What is the amplitude?
2.  What is the maximum?
3.  What is the minimum?
4.  What is the period?
5.  What is the phase shift?
6.  What is the equation of the axis?
7.  Graph the function.

#### Answer — Version 2

<!-- -->

1.  The amplitude $=1$.

2.  The maximums lie on the line $y= 3$.

3.  The minimums lie on the line $y = 1$.

4.  The period $=\dfrac{360^{\circ}}{\left|\frac{3}{4}\right|}=480^{\circ}$.

5.  The phase shift is $60^{\circ}$ to the left.

6.  The equation of the axis is $y=2$.

7.  ![Key points of the function include (negative 60, 1), (60, 2), (180, 3), (300, 2), and (420, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/b5725a8c-ET2-04-CYU5-2.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Graphing Sinusoidal Functions](https://ggbm.at/tsdn4krh)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The properties of the sinusoidal functions can be determined from the parameters $a$, $b$, $h$, and $k$ in its equation.

    | Property | $y=a\sin\left(b\left(x-h\right)^\circ\right)+k$<br>$y=a\cos\left(b\left(x-h\right)^\circ\right)+k$ |
    | --- | --- |
    | Maximum | $k+\lvert a\rvert$ |
    | Minimum | $k-\lvert a\rvert$ |
    | Amplitude | $\lvert a\rvert$, $a\neq0$ |
    | Period | $\dfrac{360^\circ}{\lvert b\rvert}$, $b\neq0$ |
    | Phase Shift | $h^\circ$ (left if $h\lt 0$, right if $h\gt0$) |
    | Equation of Axis | $y=k$ |
    | Range | $\left\{y\in\mathbb{R}\mid k-\lvert a\rvert\le y\le k+\lvert a\rvert\right\}$ |

    <!-- -->

    -   Strategies for graphing sinusoidal functions include the following:

        <!-- -->

        -   Identify the transformations for $y=af\left(b\left(x-h\right)\right)+k$ and apply to the graph of the base function $f\left(x\right)=\sin\left(x^\circ\right)$ or $f\left(x\right)=\cos\left(x^\circ\right)$.
        -   Identify the transformations for $y=af\left(b\left(x-h\right)\right)+k$ and apply to the key points of the base function $f\left(x\right)=\sin\left(x^\circ\right)$ or $f\left(x\right)=\cos\left(x^\circ\right)$.
        -   Identify the properties of the sinusoidal function and apply to identify key points of one cycle.

### Take It With You

Angel took a ride on the Ferris wheel La Grande Roue de Montreal.

Angel boarded the ride at the lowest point and completed three revolutions in $20$ minutes. During the ride, Angel's maximum height was $60$ m and her minimum height was $2$ m. Write an equation to model Angel's height, in metres, in terms of time, in minutes.

[:material-image-outline: Figure: La Grande Roue de Montreal ferris wheel. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET2/ET2-04/ET2-04-P5/grande-roue.jpg){ .figure-link }

<small>Source: La Grande Roue - DenisTangneyJr/iStock/Getty Images</small>

## Explore This 1

### Explore This 1

#### This review item is taken from* Combined Reflections, Stretches, and Compressions.

<div class="applet" style="aspect-ratio: 807 / 525"><iframe src="https://www.geogebra.org/material/iframe/id/azhqswhe/width/807/height/525/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/azhqswhe)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/azhqswhe](https://ggbm.at/azhqswhe)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Combined Reflections, Stretches, and Compressions.

<div class="applet" style="aspect-ratio: 816 / 570"><iframe src="https://www.geogebra.org/material/iframe/id/z8mbzykj/width/816/height/570/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/z8mbzykj)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/z8mbzykj](https://ggbm.at/z8mbzykj)</small>

## Explore This 2

### Explore This 2

#### This review item is taken from* Combined Transformations.

<div class="applet" style="aspect-ratio: 820 / 473"><iframe src="https://www.geogebra.org/material/iframe/id/yfxbtmgh/width/820/height/473/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/yfxbtmgh)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/yfxbtmgh](https://ggbm.at/yfxbtmgh)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Combined Transformations.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Combined Transformations.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Strategies for Graphing Sinusoidal Functions.

<div class="applet" style="aspect-ratio: 810 / 625"><iframe src="https://www.geogebra.org/material/iframe/id/t9d9cz3c/width/810/height/625/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/t9d9cz3c)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/t9d9cz3c](https://ggbm.at/t9d9cz3c)</small>

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Strategies for Graphing Sinusoidal Functions.

<div class="applet" style="aspect-ratio: 810 / 622"><iframe src="https://www.geogebra.org/material/iframe/id/tsdn4krh/width/810/height/622/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/tsdn4krh)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/tsdn4krh](https://ggbm.at/tsdn4krh)</small>

## Exercises

1.  For each function, identify the amplitude, period, phase shift, and equation of axis.

    <!-- -->

    a.  $f\left(x\right)=2\sin\left(3\left(x-45\right)^\circ\right)+3$
    b.  $g\left(x\right)=3\sin\left(2\left(x+45\right)^\circ\right)-2$
    c.  $p\left(x\right)=2\cos\left(4\left(x+45\right)^\circ\right)-3$
    d.  $q\left(x\right)=3\sin\left(3\left(45-x\right)^\circ\right)+1$

2.  Match each function from Exercise 1 to one of the graphs shown.

    <!-- -->

    i.  ![The function p of x has one cycle defined by key points (0, negative 5), (22.5, negative 3), (45, negative 1), (67.5, negative 3), and (90, negative 5).](../../../assets/cemc/exponential-and-trigonometric-functions/7d1c9e0d-Q2-1.svg)
    ii. ![The function f of x has one cycle defined by key points (45, 3), (75,5), (105, 3), (135, 1), (165, 3).](../../../assets/cemc/exponential-and-trigonometric-functions/b652db4b-Q2-2.svg)
    iii. ![The function t of x has one cycle defined by key points (negative 45, 0), (negative 3, 0), (45, negative 6), (90, negative 3), and (135, 0).](../../../assets/cemc/exponential-and-trigonometric-functions/05a122fc-Q2-3.svg)
    iv. ![The function g of x has one cycle defined by key points (0, 1), (45, negative 2), (90, negative 5), (135, negative 2), and (180, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/9635e372-Q2-4.svg)
    v.  ![The function s of x has one cycle defined by key points (negative 45, 5), (negative 15, 3), (15, 1), (45, 3), and (75, 5).](../../../assets/cemc/exponential-and-trigonometric-functions/332e7c17-Q2-5.svg)
    vi. ![The function q of x has one cycle defined by key points (negative 45, negative 2), (negative 15, 1), (15, 4), (45, 1), and (75, negative 2).](../../../assets/cemc/exponential-and-trigonometric-functions/cb22565f-Q2-6.svg)

3.  Examine the graph shown.

    ![he function has one cycle defined by key points (0, 0.5), (30, negative 1.5), (60, 0.5), (90, 2.5), and (120, 0.5).](../../../assets/cemc/exponential-and-trigonometric-functions/2a7c747b-Q3.svg)

    Determine all of the following functions that describe the given graph.

    <!-- -->

    a.  $y=-2\sin\left(3x^\circ\right)+0.5$
    b.  $y= 2\sin\left(3x^\circ\right)+0.5$
    c.  $y=2\sin\left(3\left(x-60\right)^\circ\right)+0.5$
    d.  $y=2\sin\left(3\left(x+60\right)^\circ\right)+0.5$
    e.  $y=-2\sin\left(3\left(x-60\right)^\circ\right)+0.5$
    f.  $y=-2\sin\left(3\left(x+60\right)^\circ\right)+0.5$
    g.  $y=2\cos\left(3\left(x+30\right)^\circ\right)+0.5$
    h.  $y=-2\cos\left(3\left(x-30\right)^\circ\right)+0.5$

4.  Graph at least $2$ cycles of $y=2\sin\left(\left(\dfrac23x+60\right)^\circ\right)+3$.

5.  Graph at least $2$ cycles of each function.

    <!-- -->

    a.  $y=-4\sin\left(\dfrac12x^\circ\right)+5$
    b.  $y=3\cos\left(4x^\circ\right)-2$
    c.  $y=-5\cos\left(\left(2x-90\right)^\circ\right)+3$

6.  The domain of the function $y=5\cos\left(\left(2x-90\right)^\circ\right)+3$ is $\left\{x\mid0\le x\le M\right\}$.

    <!-- -->

    a.  Determine the value of $M$ if $M$ is the $x$ value at the end of three complete cycles.
    b.  Determine the value of $M$ if $M$ is the $x$ value at the third maximum point (starting from the left).
    c.  Determine the value of $M$ if $M$ is the $x$ value at the third intersection of the function with its axis (starting from the left).

7.  In the lesson, the general forms $y=a\sin\left(b\left(x-h\right)^\circ\right)+k$ and $y=a\cos\left(b\left(x-h\right)^\circ\right)+k$ were used for sinusoidal functions. Sometimes, general sinusoidal functions are written in the forms $y=a\sin\left(\dfrac{360^\circ}p\left(x-h\right)^\circ\right)+k$ and $y=a\cos\left(\dfrac{360^\circ}p\left(x-h\right)^\circ\right)+k$. What does the $p$ represent in these new forms?

??? success "Answers"

    1.  <!-- -->

        a.  Amplitude $2$, period $120^\circ$, phase shift $45^\circ$ to the right, equation of axis $y=3$
        b.  Amplitude $3$, period $180^\circ$, phase shift $45^\circ$ to the left, equation of axis $y=-2$
        c.  Amplitude $2$, period $90^\circ$, phase shift $45^\circ$ to the left, equation of axis $y=-3$
        d.  Amplitude $3$, period $120^\circ$, phase shift $45^\circ$ to the right, equation of axis $y=1$

    2.  <!-- -->

        a.  $f\left(x\right)$ is graph ii).
        b.  $g\left(x\right)$ is graph iv).
        c.  $p\left(x\right)$ is graph i).
        d.  $q\left(x\right)$ is graph vi).

    3.  a), c), d), g), and h)

    4.  ![The function y = 2 times sin of the quantity two-thirds x plus 60 degrees all plus 3 has one cycle defined by key points (negative 90, 3), (45, 5), (180, 3), (315, 1), and (450, 3).](../../../assets/cemc/exponential-and-trigonometric-functions/48659968-Q4-5.svg)

    5.  <!-- -->

        a.  ![The function y = negative 4 sin one-half x plus 5 has one cycle defined by key points (0, 5), (180, 1), (360, 5), (540, 9), (720, 5).](../../../assets/cemc/exponential-and-trigonometric-functions/9b2551a5-Q5a.svg)
        b.  ![The function y = 3 cos (4x) all minus 2 has one cycle defined by key points (0, 1), (22.5, negative 2), (45, negative 5), (67.5, negative 2), (90, 1).](../../../assets/cemc/exponential-and-trigonometric-functions/515f0c4a-Q5b.svg)
        c.  ![The function y = negative 5 cos quantity 3x minus 90 all plus 3 has one cycle defined by key points (45, negative 2), (90, 3), (135, 8), (180, 3), (225, negative 2).](../../../assets/cemc/exponential-and-trigonometric-functions/87cb602a-Q5c.svg)

    6.  <!-- -->

        a.  $M=540$
        b.  $M=405$
        c.  $M=180$

    7.  The period of the function is $p$.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The function $f\left(x\right)=2\sin\left(3\left(x-45\right)^\circ\right)+3$ has amplitude $2$, period $120^\circ$, phase shift $45^\circ$ to the right, and equation of axis $y=3$. This function matches graph ii).

            ![One cycle of f of x starting at x = 45 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/017ff662-Q2-2b.svg)

        b.  The function $g\left(x\right)=3\sin\left(2\left(x+45\right)^\circ\right)-2$ has amplitude $3$, period $180^\circ$, phase shift $45^\circ$ to the left, and equation of axis $y=-2$. This function matches graph iv).

            ![One cycle of g of x starting at x = negative 45 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/f87979ae-Q2-4b.svg)

        c.  The function $p\left(x\right)=2\cos\left(4\left(x+45\right)^\circ\right)-3$ has amplitude $2$, period $90^\circ$, phase shift $45^\circ$ to the left, and equation of axis $y=-3$. This function matches graph i).

            ![One cycle of p of x starting at x = negative 45 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/e3d059a6-Q2-1b.svg)

        d.  The function $q\left(x\right)=3\sin\left(3\left(45-x\right)^\circ\right)+1=3\sin\left(-3\left(x-45\right)^\circ\right)+1$ has amplitude $3$, period $120^\circ$, phase shift $45^\circ$ to the right, and equation of axis $y=1$. This function matches graph iv).

            ![One cycle of q of x starting at x = 45 is highlighted.](../../../assets/cemc/exponential-and-trigonometric-functions/92e0c203-Q2-6b.svg)

    3.  There is no solution provided for this question.

    4.  We will apply the key points approach to graphing $y=2\sin\left(\left(\dfrac23x+60\right)^\circ\right)+3$.

        **Step 1: Write the function in the form $y=a\sin\left(b\left(x-h\right)^\circ\right)+k$**

        $\begin{aligned} y&=2\sin\left(\left(\dfrac23x+60\right)^\circ\right)+3\\ &=2\sin\left(\dfrac23\left(x+90\right)^\circ\right)+3 \end{aligned}$

        **Step 2: Identify the parameters** $a$, $b$, $h$, **and** $k$, **and the properties of** $y=2\sin\left(\left(\dfrac23x+60\right)^\circ\right)+3$

        | Parameter | Property of $y=2\sin\left(\left(\dfrac23x+60\right)^\circ\right)+3$ |
        | --- | --- |
        | $a=2$ | amplitude is $2$ |
        | $b = \dfrac23$ | period is $360\div\dfrac23 = 540^\circ$ |
        | $h=-90$ | phase shift to the left $90^\circ$ |
        | $k=3$ | equation of the axis is $y=3$ |

        **Step 3: Identify $5$ key points of one cycle**

        Let's start with one cycle of the base function, $y=\sin\left(x\right)$.

        ![](../../../assets/cemc/exponential-and-trigonometric-functions/0b9f73a4-Q4-1.svg)

        From the phase shift, we know the image of the $y$-axis will be at $x=-90$.

        From the vertical shift, we know the image of the $x$-axis will be at $y=3$.

        With $a = 2$, the maximum of our function is $3+2=5$ and the minimum is $3-2=1$.

        ![A vertical line is drawn at x = negative 90, and horizontal lines are drawn at y = 5, y = 3, and y = 1.](../../../assets/cemc/exponential-and-trigonometric-functions/92403f43-Q4-2.svg)

        Since we are graphing a sine function, the beginning of one cycle could be an increasing axis point at $\left(-90,3\right)$.

        The period tells us that the end of the cycle would be $540^\circ$ later, at the point $\left(-90+540, 3\right)$, or $\left(450,3\right)$.

        Thus, the midpoint of the cycle would be the axis point at $\left(180, 3\right)$.

        Lastly, the maximum point is $\left(45,5\right)$ and the minimum point is $\left(315,1\right)$, as shown below.

        ![The five listed points are plotted. Each point lies on one of the horizontal lines drawn previously.](../../../assets/cemc/exponential-and-trigonometric-functions/39b42a68-Q4-3.svg)

        **Step 4: Connect key points and extend graph as required**

        ![](../../../assets/cemc/exponential-and-trigonometric-functions/3767916d-Q4-4.svg)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The period of $y=5\cos\left(\left(2x-90\right)^\circ\right)+3$ is $\dfrac{360^\circ}{2}=180^\circ$. Beginning at $x=0$, the end of three complete cycles occurs when $x=3\left(180\right)=540$, so $M=540$.
        b.  Rewriting the function as $y=5\cos\left(2\left(x-45\right)^\circ\right)+3$, we can see that the there is a phase shift of $45^\circ$ to the right so the first maximum point occurs when $x=45$. The third maximum occurs two periods later so $M=45+2\left(180\right)=405$.
        c.  When $x=0$, $y=5\cos\left(\left(2\left(0\right)-90\right)^\circ\right)+3=5\cos\left(-90^\circ\right)+3=3$, so $\left(0,3\right)$ is the first intersection of the function with its axis $y=3$. (Alternately, you might have noticed that the phase shift of $45^\circ$ to the right is a quarter of the period.) The third intersection point will occur one period later, when $M=180$.

    7.  There is no solution provided for this question.
