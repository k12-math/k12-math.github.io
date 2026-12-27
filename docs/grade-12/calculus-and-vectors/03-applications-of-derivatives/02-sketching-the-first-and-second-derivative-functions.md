---
title: "Sketching the First and Second Derivative Functions"
source: "https://courseware.cemc.uwaterloo.ca/11/21/assignments/156"
course: "Calculus and Vectors"
---

# Sketching the First and Second Derivative Functions

## Lesson Part 1

### Sketching Graphs of Derivative Functions

Previously, we have seen that if $f(x)$ is a polynomial of degree $n$, then its derivative is one degree lower (i.e., $n - 1$). (One exception to this is the case where $f(x)$ is a constant function and so has degree $n=0$.)

For example, if $f(x)$ is a cubic polynomial (meaning that it has degree $3$), then its derivative function is quadratic (meaning that it has degree $2$). The derivative of the quadratic function is linear, so the second derivative function of a cubic polynomial is linear (degree $1$).

On the graph, we see this function (cubic), as well as the first derivative function (quadratic), and its corresponding second derivative function (a line).

![Some cubic function with its 1st and 2nd derivatives.](../../../assets/cemc/calculus-and-vectors/a0aa1ad0-poly_1.png)

Also, in our explorations of polynomials of higher order, we saw that as we move from the left side to the right side of the graph of a polynomial with degree $n\geq 2$, we notice that the slope of the tangent line changes in steepness and over certain intervals the slope is positive or negative.

![A general positive cubic function changes from positive slope to negative slope back to positive slope. These changes happen at local maximum and minimum values.](../../../assets/cemc/calculus-and-vectors/020395df-poly_2.png)

The slope of the tangent line changes from positive to negative as we pass through a local maximum. We can see this in the graph.

![](../../../assets/cemc/calculus-and-vectors/9dc4b261-poly_3.png)

The slope of the tangent line changes from negative to positive as we pass through a local minimum.

![](../../../assets/cemc/calculus-and-vectors/4f217384-poly_4.png)

At the local maximum or minimum, we see that the tangent line is horizontal and therefore, the value of its derivative is $0$.

![](../../../assets/cemc/calculus-and-vectors/078d8ee2-poly_5.png)

We can use all of this information to help us sketch the graph of the derivative function without finding the value of the derivative that all points within the domain of the first derivative function.

## Lesson Part 2

### Examples

Let's work through and example together and see how the graph of $f'(x)$ and $f''(x)$ can be made by just considering the graph of $f(x)$.

#### Example 1

Using the graph of $f(x)=x^3-6x^2+9x$, sketch the graph of $f'(x)$ and $\color{Mulberry} f''(x)$ on the same axes.

![f of x equals x cubed minus 6x squared plus 9x has maximum at x=1 and minimum at x=3.](../../../assets/cemc/calculus-and-vectors/41f6cd51-ex1_1.png)

??? success "Solution"

    To sketch $\color{BrickRed} f'(x)$, begin by identifying the position of the local maximum and local minimum. Through these points, draw vertical lines to separate the intervals where the slope of the tangent line is positive from the interval where the slope of the tangent line is negative.

    ![Vertical lines drawn through x=1 and x=3.](../../../assets/cemc/calculus-and-vectors/08b70004-ex1_2.png)

    Since the slope of the tangent line is $0$ at the local maximum and minimum, at these same $x$-coordinates the value of ${\color{BrickRed}f'(x)}=0$.

    So, we know two points on the graph of $\color{BrickRed} f'(x)$: $(1,0)$ and $(3,0)$.

    ![](../../../assets/cemc/calculus-and-vectors/3fb33b2c-ex1_3.png)

    Notice how the positions of the local maximums and minimums of the graph of $f(x)$ become the positions for the $x$-intercepts or zeros of the graph of $\color{BrickRed} f'(x)$.

    Given that $f(x)$ is a cubic function, $\color{BrickRed} f'(x)$ must be quadratic.

    In the left-most interval, $x\lt 1$, the slope of the tangent line at any point within this interval will always be positive meaning its points are above the $x$-axis.

    Therefore, we know that ${\color{BrickRed} f'(x)}\gt 0$ within this interval.

    Let's examine the tangent drawn to the point where $x=-0.5$.

    By estimating the rise and run, we find that the slope of the tangent at this point is approximately $m=\frac{8}{0.5}=16$.

    ![](../../../assets/cemc/calculus-and-vectors/1b6c83ab-ex1_4.png)

    Therefore, we will use the point $(-0.5, 16)$ to help sketch the graph of $\color{BrickRed} f'(x)$.

    ![](../../../assets/cemc/calculus-and-vectors/d5218ac6-ex1_5.png)

    Similarly, in the right-most interval, $x\gt 3$, the slope of the tangent line at any point within this interval will always be positive.

    Therefore, we know that ${\color{BrickRed} f'(x)} \gt 0$ within this interval.

    Let's examine the tangent drawn to the point where $x=5$.

    By estimating the rise and run, we find that the slope of the tangent at this point is approximately $m=\frac{24}{1}=24$.

    ![](../../../assets/cemc/calculus-and-vectors/ccf8f601-ex1_6.png)

    Therefore, we will use the point $(5, 24)$ to help sketch the graph of $\color{BrickRed} f'(x)$.

    ![](../../../assets/cemc/calculus-and-vectors/fe37b31e-ex1_7.png)

    We now have four points on the graph of $\color{BrickRed} f'(x)$: $(-0.5,16)$, $(1,0)$, $(3,0)$, and $(5,24)$. We are starting to see how this quadratic function will be formed.

    Within the middle interval, $1 \lt x \lt 3$, the slope of the tangent to the curve will always be negative, meaning that ${\color{BrickRed} f'(x)}\lt 0$. In other words, all of the points on $\color{BrickRed} f'(x)$ will be below the $x$-axis.

    Since we know that $\color{BrickRed} f'(x)$ is quadratic and we know the position of its two zeros, there is a minimum value that will occur on $\color{BrickRed} f'(x)$ halfway between the two zeros. For this graph, the minimum value will occur at $x=2$.

    By estimating the rise and run, we find that the slope of the tangent at $x=2$ is approximately $m=\frac{-6}{2}=-3$.

    ![](../../../assets/cemc/calculus-and-vectors/a75adcce-ex1_8.png)

    Therefore, the point $(2,-3)$ is on the sketch of $\color{BrickRed} f'(x)$.

    ![](../../../assets/cemc/calculus-and-vectors/d4732881-ex1_9.png)

    We now have five points on the graph of $\color{BrickRed} f'(x)$ and we know that this derivative function is quadratic.

    We connect these five points with a smooth parabolic curve.

    ![](../../../assets/cemc/calculus-and-vectors/de76950d-ex1_10.png)

    To sketch the graph of $\color{Mulberry} f''(x)$, the same reasoning process is applied to the graph of $\color{BrickRed} f'(x)$. That is, we will start with the graph of $\color{BrickRed}f'(x)$.

    Since $\color{BrickRed} f'(x)$ is quadratic, $\color{Mulberry} f''(x)$ is linear.

    There is only one minimum: the vertex of the parabola. At this point, we know that the value of the derivative is $0$.

    Therefore, ${\color{Mulberry} f''(2)}=0$, and we know that the point $(2,0)$ is on the sketch of $\color{Mulberry} f''(x)$.

    ![](../../../assets/cemc/calculus-and-vectors/fb74705c-ex1_11.png)

    To the left of the vertex, $\color{BrickRed} f'(x)$ is decreasing and the tangent line has a negative slope, so we know that ${\color{Mulberry} f''(x)} \lt 0$. In other words, all the points will be below the $x$-axis when $x \lt 2$.

    ![](../../../assets/cemc/calculus-and-vectors/9efc43b8-ex1_11a.png)

    Let's calculate the slope of the tangent drawn to the sketch of $\color{BrickRed} f'(x)$ at the point where $x=1$.

    By estimating the rise and run, we find that the slope of the tangent at $x=1$ is approximately $m=\frac{-6}{1}=-6$.

    Therefore, the point $(1,-6)$ is on the sketch of $\color{Mulberry} f''(x)$.

    ![](../../../assets/cemc/calculus-and-vectors/7b7e808f-ex1_12.png)

    To the right of the vertex, $\color{BrickRed} f'(x)$ is increasing and the tangent line has a positive slope. In other words, ${\color{Mulberry} f''(x)} \gt 0$ meaning that all points to the graph of $\color{Mulberry} f''(x)$ will be above the $x$-axis when $x \gt 2$.

    ![](../../../assets/cemc/calculus-and-vectors/646773dd-ex1_12a.png)

    Since $\color{BrickRed} f'(x)$ is quadratic and therefore symmetric about its axis, the slope of the tangent at $x=1$ and at $x=3$ will have the same magnitude (or steepness) but will be opposite in direction.

    Since the slope of the tangent at $x=1$ is $-6$, the slope of the tangent at $x=3$ is $+6$.

    Therefore, the point $(3,6)$ is on the sketch of $\color{Mulberry} f''(x)$.

    ![](../../../assets/cemc/calculus-and-vectors/f1e92650-ex1_13.png)

    We have three points on the sketch of $\color{Mulberry} f''(x)$ and we know that the second derivative function is linear.

    Therefore, we connect these points to make the graph, as shown.

    ![](../../../assets/cemc/calculus-and-vectors/a54689d7-ex1_14.png)

### Check Your Understanding A

#### Question

Match each function with its derivative.

**Functions:**

<!-- -->

1.  The graph of $f(x)$:![An increasing cubic function with x-intercepts at approximately negative 3, 1, and 3. Turning points occur at approximately the points (negative 1.5, 3.5) and (2, negative 1).](../../../assets/cemc/calculus-and-vectors/8eef7ce8-q02-cyu1-function1.png)
2.  The graph of $g(x)$: ![A quadratic function which opens upwards. The vertex is at the point (1, negative 2) and x-intercepts are at 0 and 2.](../../../assets/cemc/calculus-and-vectors/9b57f2b4-q02-cyu1-function2.png)
3.  The graph of $h(x)$: ![A decreasing quartic function with x-intercepts at negative 6, negative 3, negative 1, and 1. Turning points occur at the points (negative 5, 5), (negative 2, negative 1), and (0, 2).](../../../assets/cemc/calculus-and-vectors/73b3270c-q02-cyu1-function3.png)

**Derivatives:**

<!-- -->

a.  ![An increasing linear function with y-intercept at negative 4 and x-intercept at 1.](../../../assets/cemc/calculus-and-vectors/dc8818db-q02-cyu1-derivativea.png)
b.  ![A quadratic function which opens upwards. The vertex is at the point approximately (one half, negative 2) and x-intercepts are at approximately negative 1 and a half and 2.](../../../assets/cemc/calculus-and-vectors/d0d6996a-q02-cyu1-derivativeb.png)
c.  ![A decreasing cubic function with x-intercepts at approximately negative 5, negative 2, and 0. Turning points occur at approximately the points (negative 4, negative 3) and (negative 1, 2).](../../../assets/cemc/calculus-and-vectors/cc035d2b-q02-cyu1-derivativec.png)

??? success "Answer"

    Function 1, $f(x)$, has derivative graph b).

    Function 2, $g(x)$, has derivative graph a).

    Function 3, $h(x)$, has derivative graph c).

    **Feedback**

    The graph of $f(x)$ has two horizontal tangents occuring at $x=-1.4$ and $x=2.1$. This corresponds to $x$-intercepts at $x=-1.4$ and $x=2.1$ in the graph of $f'(x)$, as seen in b).

    The graph of $g(x)$ has one horizontal tangent occuring at $x=1$. This corresponds to an $x$-intercept at $x=1$ in the graph of $g'(x)$, as seen in a).

    The graph of $h(x)$ has three horizontal tangents occuring at $x=-4.0$, $x=-2$, and $x=0.2$. This corresponds to $x$-intercepts at $x=-4.0$, $x=-2$, and $x=0.2$ in the graph of $h'(x)$, as seen in c).

### Check Your Understanding B

### Question

Match each function with its derivative.

**Functions:**

<!-- -->

1.  The graph of $f(x)$:![A decreasing quartic function with x-intercepts at approximately negative 6, negative 4, negative 3, and negative 2. Turning points occur approximately at the points (negative 5.5, 1), (negative 3.5, 0), and (negative 2.5, 0).](../../../assets/cemc/calculus-and-vectors/8d1b300b-q03-cyub-function1.png)
2.  The graph of $g(x)$: ![An increasing function with a cusp at (negative 4, negative 4).](../../../assets/cemc/calculus-and-vectors/b196b5fa-q03-cyub-function2.png)
3.  The graph of $h(x)$: ![The function has three line segments: from (negative 10, negative 4) to (negative 8, 3), from (negative 8, 3) to (2, negative 1), and from (2, negative 1) to (10, 6).](../../../assets/cemc/calculus-and-vectors/d8ee14ea-q03-cyub-function3.png)

**Derivatives:**

<!-- -->

a.  ![Three horizontal line segments with open circles at each end: from (negative 10, 4) to (negative 8, 4), from (negative 8, negative 1.5) to (2, negative 1.5), and from (2, 1) to (10, 1).](../../../assets/cemc/calculus-and-vectors/32676e6c-q03-cyub-derivativea.png)
b.  ![A decreasing cubic function with x-intercepts at approximately negative 5.5, negative 3.5, and negative 2. Turning points occur at approximately the points (negative 4.5, negative 1) and (negative 3, 0).](../../../assets/cemc/calculus-and-vectors/eb506741-q03-cyub-derivativeb.png)
c.  ![An asymptotic with vertical asymptote at x equals negative 4.](../../../assets/cemc/calculus-and-vectors/071a9348-q03-cyub-derivativec.png)

**Hint:** Recall that

<!-- -->

-   if $f$ has a horizontal tangent at $x=a$, then $f'$ has a zero at $x=a$.
-   if $f$ is continuous, but not smooth (has a point or a cusp) at $x=a$, then $f'$ will be undefined at $x=a$, and may have a jump discontinutity there.

??? success "Answer"

    Function 1, $f(x)$, has derivative graph b).

    Function 2, $g(x)$, has derivative graph c).

    Function 3, $h(x)$, has derivative graph a).

    **Feedback**

    $f(x)$ has horizontal tangents at $x=-5.3$, $x=-3.5$, and $x=-2.4$. This means the graph of $f'(x)$ has $x$-intercepts at $x=-5.3$, $x=-3.5$, and $x=-2.4$, as seen in b).

    Since $g(x)$ has a cusp at $x=-4$, where the slopes of the tangents approach positive and negative infinity, $g'(x)$ has a vertical asymptote at $x=-4$. Since $g(x)$ has a horizontal tangent at $x=-3.1$, $g'(x)$ has a zero at $x=-3.1$. These can be seen in c).

    $h(x)$ has sharp corners where the slope changes at $x=-8$ and $x=2$, so $h'(x)$ is undefined at $x=-8$ and $x=2$, and has jump discontinuities at these locations. These can be seen in a).

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 02 |
| Lesson Part 2: Check Your Understanding B | Question 03 |

## Review

### Question 01

Use the given graph of a differentiable function $f(x)$ to estimate the value of $f'(x)$ at each of the given $x$ values.

<!-- -->

-   $f^{\prime}(-2)$
-   $f^{\prime}(-1)$
-   $f^{\prime}(0)$
-   $f^{\prime}(1)$
-   $f^{\prime}(2)$

(Dotted) lines tangent to the points on the graph have been provided to help you.

![The function and dotted tangents, described in detail below.](../../../assets/cemc/calculus-and-vectors/6c7d516a-q01-feedback.png)

**Image Description:** The function decreases until the point $(-3,-3)$. Then it increases until the point $(-2,3)$, at which point it decreases until approximately $(-1, -3.5)$. It then increases until $(1,0)$ and then decreases until approximately $(2,-3)$. The function then increases until approximately $(3.5, -1)$ at which point it then begins to decrease again.

The five tangent lines at the points are as follows:

<!-- -->

-   The tangent at $x=-2$ is a line which goes through the points $(-2.5, 2)$ and $(-1.5, 4)$.
-   The tangent at $x=-1$ is a line which goes through the points $(-1.5, -2.5)$ and $(-0.5, -3.5)$.
-   The tangent at $x=0$ is a line which goes through the points $(-0.25, -3.5)$ and $(0.5, -2)$.
-   The tangent at $x=1$ is a line which goes through the points $(0.5, 0.5)$ and $(1.5, -0.5)$.
-   The tangent at $x=2$ is a line which goes through the points $(1.5, -2.5)$ and $(2.5, -3.5)$.

??? success "Answer"

    <!-- -->

    -   $f^{\prime}(-2) \approx 2 \pm 0.5$
    -   $f^{\prime}(-1) \approx -1 \pm 0.5$
    -   $f^{\prime}(0) \approx 2 \pm 0.5$
    -   $f^{\prime}(1) \approx -1 \pm 0.5$
    -   $f^{\prime}(2) \approx -1 \pm 0.5$

    **Feedback**

    Imagine a tangent line drawn to the curve at each of the given points, and then estimate the slope of each tangent line. Use the drawn gridlines to aid in the estimation.

    The estimated slopes give the following approximations of the derivative of $f$:

    <!-- -->

    -   $f^{\prime}(-2) \approx 2$,
    -   $f^{\prime}(-1) \approx -1$,
    -   $f^{\prime}(0) \approx 2$,
    -   $f^{\prime}(1) \approx -1$, and
    -   $f^{\prime}(2) \approx -1$.

    ![The function and tangent lines, described in detail below.](../../../assets/cemc/calculus-and-vectors/6c7d516a-q01-feedback.png)

    **Image Description:** The five tangent lines at the points are as follows:

    <!-- -->

    -   The tangent at $x=-2$ is a line which goes through the points $(-3, 1)$ and $(-1,5)$.
    -   The tangent at $x=-1$ is a line which goes through the points $(-2, -2)$ and $(0, -4)$.
    -   The tangent at $x=0$ is a line which goes through the points $(-1, -5)$ and $(0.75, -1.5)$.
    -   The tangent at $x=1$ is a line which goes through the points $(0, 1)$ and $(2, -1)$.
    -   The tangent at $x=2$ is a line which goes through the points $(1, -2)$ and $(3, -4)$.

### Question 02

Match each function with its derivative.

**Functions:**

<!-- -->

1.  The graph of $f(x)$:![An increasing cubic function with x-intercepts at approximately negative 3, 1, and 3. Turning points occur at approximately the points (negative 1.5, 3.5) and (2, negative 1).](../../../assets/cemc/calculus-and-vectors/8eef7ce8-q02-cyu1-function1.png)
2.  The graph of $g(x)$: ![A quadratic function which opens upwards. The vertex is at the point (1, negative 2) and x-intercepts are at 0 and 2.](../../../assets/cemc/calculus-and-vectors/9b57f2b4-q02-cyu1-function2.png)
3.  The graph of $h(x)$: ![A decreasing quartic function with x-intercepts at negative 6, negative 3, negative 1, and 1. Turning points occur at the points (negative 5, 5), (negative 2, negative 1), and (0, 2).](../../../assets/cemc/calculus-and-vectors/73b3270c-q02-cyu1-function3.png)

**Derivatives:**

<!-- -->

a.  ![An increasing linear function with y-intercept at negative 4 and x-intercept at 1.](../../../assets/cemc/calculus-and-vectors/dc8818db-q02-cyu1-derivativea.png)
b.  ![A quadratic function which opens upwards. The vertex is at the point approximately (one half, negative 2) and x-intercepts are at approximately negative 1 and a half and 2.](../../../assets/cemc/calculus-and-vectors/d0d6996a-q02-cyu1-derivativeb.png)
c.  ![A decreasing cubic function with x-intercepts at approximately negative 5, negative 2, and 0. Turning points occur at approximately the points (negative 4, negative 3) and (negative 1, 2).](../../../assets/cemc/calculus-and-vectors/cc035d2b-q02-cyu1-derivativec.png)

??? success "Answer"

    Function 1, $f(x)$, has derivative graph b).

    Function 2, $g(x)$, has derivative graph a).

    Function 3, $h(x)$, has derivative graph c).

    **Feedback**

    The graph of $f(x)$ has two horizontal tangents occuring at $x=-1.4$ and $x=2.1$. This corresponds to $x$-intercepts at $x=-1.4$ and $x=2.1$ in the graph of $f'(x)$, as seen in b).

    The graph of $g(x)$ has one horizontal tangent occuring at $x=1$. This corresponds to an $x$-intercept at $x=1$ in the graph of $g'(x)$, as seen in a).

    The graph of $h(x)$ has three horizontal tangents occuring at $x=-4.0$, $x=-2$, and $x=0.2$. This corresponds to $x$-intercepts at $x=-4.0$, $x=-2$, and $x=0.2$ in the graph of $h'(x)$, as seen in c).

### Question 03

Match each function with its derivative.

**Functions:**

<!-- -->

1.  The graph of $f(x)$:![A decreasing quartic function with x-intercepts at approximately negative 6, negative 4, negative 3, and negative 2. Turning points occur approximately at the points (negative 5.5, 1), (negative 3.5, 0), and (negative 2.5, 0).](../../../assets/cemc/calculus-and-vectors/8d1b300b-q03-cyub-function1.png)
2.  The graph of $g(x)$: ![An increasing function with a cusp at (negative 4, negative 4).](../../../assets/cemc/calculus-and-vectors/b196b5fa-q03-cyub-function2.png)
3.  The graph of $h(x)$: ![The function has three line segments: from (negative 10, negative 4) to (negative 8, 3), from (negative 8, 3) to (2, negative 1), and from (2, negative 1) to (10, 6).](../../../assets/cemc/calculus-and-vectors/d8ee14ea-q03-cyub-function3.png)

**Derivatives:**

<!-- -->

a.  ![Three horizontal line segments with open circles at each end: from (negative 10, 4) to (negative 8, 4), from (negative 8, negative 1.5) to (2, negative 1.5), and from (2, 1) to (10, 1).](../../../assets/cemc/calculus-and-vectors/32676e6c-q03-cyub-derivativea.png)
b.  ![A decreasing cubic function with x-intercepts at approximately negative 5.5, negative 3.5, and negative 2. Turning points occur at approximately the points (negative 4.5, negative 1) and (negative 3, 0).](../../../assets/cemc/calculus-and-vectors/eb506741-q03-cyub-derivativeb.png)
c.  ![An asymptotic function with vertical asymptote at x equals negative 4.](../../../assets/cemc/calculus-and-vectors/071a9348-q03-cyub-derivativec.png)

**Hint:** Recall that

<!-- -->

-   if $f$ has a horizontal tangent at $x=a$, then $f'$ has a zero at $x=a$.
-   if $f$ is continuous, but not smooth (has a point or a cusp) at $x=a$, then $f'$ will be undefined at $x=a$, and may have a jump discontinutity there.

??? success "Answer"

    Function 1, $f(x)$, has derivative graph b).

    Function 2, $g(x)$, has derivative graph c).

    Function 3, $h(x)$, has derivative graph a).

    **Feedback**

    $f(x)$ has horizontal tangents at $x=-5.3$, $x=-3.5$, and $x=-2.4$. This means the graph of $f'(x)$ has $x$-intercepts at $x=-5.3$, $x=-3.5$, and $x=-2.4$, as seen in b).

    Since $g(x)$ has a cusp at $x=-4$, where the slopes of the tangents approach positive and negative infinity, $g'(x)$ has a vertical asymptote at $x=-4$. Since $g(x)$ has a horizontal tangent at $x=-3.1$, $g'(x)$ has a zero at $x=-3.1$. These can be seen in c).

    $h(x)$ has sharp corners where the slope changes at $x=-8$ and $x=2$, so $h'(x)$ is undefined at $x=-8$ and $x=2$, and has jump discontinuities at these locations. These can be seen in a).

### Question 04

The figure below shows graphs of $f$, $f'$, and $f''$ for some polynomial function $f$.

![Curve 1 (red) is a quartic function, curve 2 (blue) is a quadratic function, and curve 3 (green) is a cubic function.](../../../assets/cemc/calculus-and-vectors/95f136e8-q04.png)

Identify each of the curves.

??? success "Answer"

    <!-- -->

    -   $f$ corresponds to the red curve (curve 1),
    -   $f'$ corresponds to the green curve (curve 3), and
    -   $f''$ corresponds to the blue curve (curve 2).

    **Feedback**

    Since $f$ is a polynomial function, so are $f'$ and $f''$.

    The red graph is a quartic polynomial.\
    The green graph is a cubic polynomial.\
    The blue graph is a quadratic polynomial.

    Since differentiating a polynomial reduces the degree, we must have:

    <!-- -->

    -   $f$ is the quartic polynomial (red/curve 1),
    -   $f'$ is the cubic polynomial (green/curve 3), and
    -   $f''$ is the quadratic polynomial (blue/curve 2).

## 02.

<div class="applet" style="aspect-ratio: 800 / 540"><iframe src="https://www.geogebra.org/material/iframe/id/pyxqafgt#/width/800/height/540/border/FFFFFF/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/pyxqafgt)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/pyxqafgt](https://ggbm.at/pyxqafgt)</small>

## 03.

<div class="applet" style="aspect-ratio: 832 / 613"><iframe src="https://www.geogebra.org/material/iframe/id/ng7ytjcx#/width/832/height/613/border/FFFFFF/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/ng7ytjcx)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/ng7ytjcx](https://ggbm.at/ng7ytjcx)</small>

## Exercises

1.  ![f(x) is parabola with zeros x=0,4; f'(x) is line with slope 2, x-int 2; f''(x) is line y=2](../../../assets/cemc/calculus-and-vectors/d2310ae4-exercise1.png) The graphs of $y = f(x), y = f'(x)$, and $y = f''(x)$ are shown. Identify each curve and explain your choices.

2.  ![A:f increasing, curve gets less steep; B:f attains highest value in a small interval; C: f decreasing, curve gets less steep; D: f attains lowest value in a small interval; e: f increasing, curve gets more steep](../../../assets/cemc/calculus-and-vectors/ffaed29d-exercise2.png) The graph of a function $f(x)$ is shown and five values of $x$ are indicated on the $x$-axis.

    <!-- -->

    a.  At which of these values does $f$ have a local maximum?
    b.  At which of these values does $f$ have a local minimum?
    c.  Among these five values, where does $f'(x)$ have the greatest value?
    d.  Among these five values, where does $f'(x)$ have the least value?
    e.  At which of these values is $f'(x) = 0$?

3.  Given the graph of $y = f(x)$ below, fill in the table, indicating whether each of $f(x), f'(x), f''(x)$ is negative, positive, or zero at each of the given points. ![A: decreasing, positive, concave up; B: decreasing, negative, concave up; C: local minimum, negative; D: negative, increasing, concave up; E: positive, increasing, concave down; F: local maximum, concave down; G: decreasing, positive, concave down](../../../assets/cemc/calculus-and-vectors/c0d89308-exercise3.png)

    |   |   |   |   |
    | --- | --- | --- | --- |
    | Point | $f(x)$ | $f'(x)$ | $f''(x)$ |
    | $A$ |   |   |   |
    | $B$ |   |   |   |
    | $C$ |   |   |   |
    | $D$ |   |   |   |
    | $E$ |   |   |   |
    | $F$ |   |   |   |
    | $G$ |   |   |   |

4.  Match the graphs of $y = f(x), y = g(x)$, and $y = h(x)$ with the graphs of $y = f'(x), y = g'(x)$, and $y = h'(x)$.

    $y=f(x)$![Even degree, positive leading coefficient](../../../assets/cemc/calculus-and-vectors/9c751b5b-exercise4b-fx.png)

    $y=g(x)$![Odd degree, positive leading coefficient](../../../assets/cemc/calculus-and-vectors/2318dda5-exercise4c-fx.png)

    $y=h(x)$![Even degree, positive leading coefficient](../../../assets/cemc/calculus-and-vectors/72028475-exercise4a-fx.png)

    a.![Even degree, negative leading coefficient](../../../assets/cemc/calculus-and-vectors/7b60d2d2-exercise4a-fpx.png)

    b.![Odd degree, positive leading coefficient](../../../assets/cemc/calculus-and-vectors/aceb8b1f-exercise4b-fpx.png)

    c.![Even degree, positive leading coefficient](../../../assets/cemc/calculus-and-vectors/bb115cd1-exercise4c-fpx.png)

5.  ![Parabola with vertex at (0.5, 2.25), positive leading coefficient, zeros at x=-1,2](../../../assets/cemc/calculus-and-vectors/d866c8b2-exercise5.png) The graph of $y = h'(x)$ for some cubic function $h(x)$ is shown to the right. The tangent line to the curve $y = h'(x)$ at $x = -1$ is drawn.

    <!-- -->

    a.  At which values of $x$, if any, does $h(x)$ have a local maximum or minimum? Explain.
    b.  On which intervals is $h''(x)$ positive, negative, or zero? Explain.
    c.  Sketch the graph of $y = h''(x)$ on the same set of axes.

6.  Using the given graph of a polynomial $f(x)$, sketch the graphs of $f'(x)$ and $f''(x)$ on the same set of axes.

    <!-- -->

    a.  ![Parabola, vertex at (2, -2), zeros at x=0,4](../../../assets/cemc/calculus-and-vectors/eabe4f8d-exercise6a.png)
    b.  ![Cubic, double root at x=-1, zero at x=3.5, turning point at (2, -2.5), positive leading coefficient](../../../assets/cemc/calculus-and-vectors/cafbb9c1-exercise6b.png)

7.  Using the given graph of $g(x)$, sketch the graph of $g'(x)$ on the same set of axes.\
    ![Quartic, positive leading coefficient, turning points at (-2,0), (0,8), (2,0)](../../../assets/cemc/calculus-and-vectors/2c5e68c7-exercise7.png)

8.  Using the graph of $f(x) = \left\lvert x^2 - 4 \right\rvert - 2$, sketch the graph of $y = f'(x)$ and $f''(x)$ on the same set of axes. ![f(x)=-x^2 + 2 for -2 x 2, f(x)=x^2-6 elsewhere](../../../assets/cemc/calculus-and-vectors/d4eb3a12-exercise8.png)

9.  For each of the following sets of conditions, sketch a graph of a quadratic function $f(x)$ which satisfies them.

    <!-- -->

    a.  <!-- -->

        -   $f(-2) = f(2) = 0$
        -   $f'(x) \lt 0$ for $x \lt 0$
        -   $f'(0) = 0$
        -   $f'(x) \gt 0$ for $x \gt 0$
        -   $f''(x) \gt 0$ for all $x \in \mathbb{R}$

    b.  <!-- -->

        -   $f''(x) = -2$ for all $x \in \mathbb{R}$
        -   $f'(1) = 0$
        -   $f(1) = 4$

??? success "Answers"

    1.  $y = f(x)$ is the black parabola, $y = f'(x)$ is the blue line, and $y = f''(x)$ is the red horizontal line.

    2.  <!-- -->

        a.  $f$ has a local maximum at $x = B$.
        b.  $f$ has a local minimum at $x = D$.
        c.  The value of $f'(x)$ is greatest at $x = E$.
        d.  The value of $f'(x)$ is least at $x = C$.
        e.  $f'(x) = 0$ at $x = B$ and $x = D$.

    3.  &nbsp;

        |   |   |   |   |
        | --- | --- | --- | --- |
        | Point | $f(x)$ | $f'(x)$ | $f''(x)$ |
        | $A$ | $+$ | $-$ | $+$ |
        | $B$ | $-$ | $-$ | $+$ |
        | $C$ | $-$ | $0$ | $+$ |
        | $D$ | $-$ | $+$ | $+$ |
        | $E$ | $+$ | $+$ | $0$ |
        | $F$ | $+$ | $0$ | $-$ |
        | $G$ | $+$ | $-$ | $-$ |

    4.  <!-- -->

        a.  $y = h(x)$
        b.  $y = f(x)$
        c.  $y = g(x)$

    5.  <!-- -->

        a.  $h'(x)$ has a local minimum at $x = -1$, local maximum at $x = 2$.
        b.  $h''(x) \gt 0$ for $x \lt \frac{1}{2}$; $h''(x) = 0$ at $x = \frac{1}{2}$; $h''(x) \lt 0$ for $x \gt \frac{1}{2}$.
        c.  Since the slope of $h'(x)$ at $x = -1$ is $3$, we have the following sketch of $h''(x)$. ![Graph of h'(x) and h''(x); h''(x) is linear function with characteristics described in answer](../../../assets/cemc/calculus-and-vectors/49bfafda-answer5c.png)

    6.  <!-- -->

        a.  ![f'(x) linear with zero at x=2, f''(x) = 1](../../../assets/cemc/calculus-and-vectors/e6620d5c-answer-solution6a-2.png)
        b.  ![f'(x) quadratic opening up, zeros at x=-2,1, f''(x) linear with zero at x=0.5](../../../assets/cemc/calculus-and-vectors/44150886-answer-solution6b-4.png)

    7.  ![g'(x) is cubic with zeros at x=-2,0,2, positive leading coefficient](../../../assets/cemc/calculus-and-vectors/61a7e547-answer7.png)

    8.  ![f'(x)=-2x for x between -2 and 2, f'(x)=2x elsewhere; f''(x)=-2 for x between -2 and 2, f''(x)=2 elsewhere](../../../assets/cemc/calculus-and-vectors/b64f191e-answer-solution8-2.png)

    9.  <!-- -->

        a.  ![g(x) parabola opening up, vertex at (0,-4), zeros at x=-2, 2](../../../assets/cemc/calculus-and-vectors/ed666c9a-answer9a.png)
        b.  ![f(x) parabola opening down, vertex at (1, 4), zeros at x=-1, 3](../../../assets/cemc/calculus-and-vectors/42e19f8d-answer9b.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The function $f$ has a local maximum at $x = B$ since every other value of $f(x)$ in a small interval containing $B$ is less than $f(B)$.
        b.  The function $f$ has a local minimum at $x = D$ since every other value of $f(x)$ in a small interval containing $D$ is greater than $f(D)$.
        c.  Among these five values, the slope of the tangent is only positive at $x=A$ and $x = E$. It appears that the tangent is steeper at $x=E$ and so $f'(x)$ has the greatest value at $x = E$.
        d.  Among these five values, the slope of the tangent is only negative at $x = C$. Therefore, $f'(x)$ has the least value at $x = C$.
        e.  The tangent is horizontal at $x = B$ and $x = D$ and so $f'(x)=0$ at these two values.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $y = h(x)$ since the slope of the tangent to $h(x)$ is negative for all $x \neq 0$.
        b.  $y = f(x)$ since the slope of the tangent to $f(x)$ is positive for all $x \gt 0$ and negative for $x \lt 0$.
        c.  $y = g(x)$ since the slope of the tangent to $g(x)$ is positive for all $x \neq 0$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since the tangent line at $x=2$ is horizontal, $f'(2) = 0$. Plot the point $(2,0)$ on the graph of $f'(x)$. Since $f(x)$ is a quadratic, $f'(x)$ is a linear function. The slope of the tangent line is negative for $x \lt 2$ and positive for $x \gt 2$ and so $f'(x) \lt 0$ on $x \lt 2$ and $f'(x) \gt 0$ on $x \gt 2$. We estimate that the slope of the tangent to $y=f(x)$ at the point $x = 0$ is $m\approx \frac{4}{-2} = -2$, so we plot a second point $(0,-2)$ on the graph of $f'(x)$. Sketching the linear function $f'(x)$, ![f'(x) linear with zero at x=2](../../../assets/cemc/calculus-and-vectors/9b7f6d40-answer-solution6a.png) Since the graph of $f'(x)$ is a line, the slope of $f'(x)$ is constant. Therefore $f''(x)$ is a constant function. From the graph we see that the slope of $f'(x)$ is equal to $1$ and so we have the following graph of $f''(x)=1$. ![f'(x) linear with zero at x=2, f''(x) = 1](../../../assets/cemc/calculus-and-vectors/e6620d5c-answer-solution6a-2.png)

        b.  Since the graph of $y=f(x)$ has horizontal tangents at $x = -1$ and $x = 2$, we have $f'(x) = 0$ at these two points. From the graph we see that

            |   |   |   |
            | --- | --- | --- |
            | Interval | Slope of Tangent Line | $f'(x)$ |
            | $x \lt -1$ | $+$ | $\gt 0$ |
            | $-1 \lt x \lt 2$ | $-$ | $\lt 0$ |
            | $x \gt 2$ | $+$ | $\gt 0$ |

            So, $f'(x)$ has $x$-intercepts $x = -1$ and $x=2$, lies above the $x$-axis for $x \lt -1$ and $x \gt 2$, and lies above the $x$-axis for $-1 \lt x \lt 2$. Since $f(x)$ is a cubic, $f'(x)$ is a quadratic which must open upwards from the previous statement. The minimum of the quadratic must occur at the midpoint between $x=-1$ and $x = 2$ which is $x = \frac{1}{2}$. To plot this point, find $f'(0.5)$ by estimating the slope of the tangent to the curve $y=f(x)$ at the point $x = \frac{1}{2}$. An estimate for the slope of the tangent is $m \approx \frac{4}{-3} \approx -1.3$, so plot the point $(0.5, -1.3)$ on the graph of $f'(x)$. This gives the following graph of the derivative $f'(x)$:

            ![f'(x) zeros at x=-2,1](../../../assets/cemc/calculus-and-vectors/1181c6d1-answer-solution6b-1.png) ![f'(x) quadratic opening up, zeros at x=-2,1](../../../assets/cemc/calculus-and-vectors/35037919-answer-solution6b-2.png)

            To graph $f''(x)$, use the graph of $f'(x)$. The function $f'(x)$ has a horizontal tangent at $x=\frac{1}{2}$ and so $f''(0.5) = 0$. Plot the point $(0.5, 0$ on the graph of $f''(x)$. Since $f'(x)$ is a quadratic, $f''(x)$ is a linear function. The slope of $f'(x)$ is negative on $x \lt \frac{1}{2}$ and positive on $x \gt \frac{1}{2}$, so $f''(x) \lt 0$ on $x \lt \frac{1}{2}$ and $f''(x) \gt 0$ on $x \gt \frac{1}{2}$. An estimate for the slope of the tangent at the point $x = 2$ is $m \approx \frac{1.8}{1} =1.8$, so plot the second point $(2, 1.8)$ on the graph of $f''(x)$. The following is a possible sketch for $f''(x)$:

            ![f''(x) has zero at x=0.5](../../../assets/cemc/calculus-and-vectors/ab321c7a-answer-solution6b-3.png) ![f''(x) linear with zero at x=0.5](../../../assets/cemc/calculus-and-vectors/44150886-answer-solution6b-4.png)

    7.  There is no solution provided for this question.

    8.  Plot $(0, 0)$ on the graph of $f'$. Note that $f'(x)$ is undefined at $x = \pm 2$, with

        $$
        \begin{cases} f'(x) \lt 0 &\text{if } x \lt -2, 0 \lt x \lt 2 \\ f'(x) \gt 0 &\text{if } -2 \lt x \lt 0, x \gt 2 \end{cases}
        $$

        ![f'(x)=-2x for x between -2 and 2, f'(x)=2x elsewhere](../../../assets/cemc/calculus-and-vectors/58d955a8-answer-solution8-1.png)

        If $-2 \lt x \lt 2,$ then $x^2 - 4 \lt 0$ and so $\left\lvert x^2 - 4 \right\rvert = -(x^2 - 4) = 4 - x^2.$ Thus on $-2 \lt x \lt 2,$ $f(x) = 4 - x^2 - 2 = 2 - x^2$. Since $f$ is quadratic, $f'$ is linear on $-2 \lt x \lt 2$.

        An estimate for $f'(1)$ is $f'(1) = \frac{6}{-3} = -2$. Draw the line between $(0, 0)$ and $(1, -2)$.

        If $\left\lvert x \right\rvert \gt 2,$ then $x^2 - 4 \gt 0$ and so $\left\lvert x^2 - 4 \right\rvert = x^2 - 4$. Then for $\left\lvert x \right\rvert \gt 2,$ $f(x) = x^2 - 6$, so $f'$ is linear on $\left\lvert x \right\rvert \gt 2.$

        To sketch $f'',$ use the sketch of $f'.$

        $$
        f''(x) = \begin{cases} 2 &\text{if } x \lt -2 \\ -2 &\text{if } -2 \lt x \lt 2 \\ 2 &\text{if } x \gt 2 \end{cases}
        $$

        ![f'(x)=-2x for x between -2 and 2, f'(x)=2x elsewhere; f''(x)=-2 for x between -2 and 2, f''(x)=2 elsewhere](../../../assets/cemc/calculus-and-vectors/b64f191e-answer-solution8-2.png)

    9.  There is no solution provided for this question.
