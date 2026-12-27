---
title: "Products and Quotients of Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/38/assignments/304"
course: "Advanced Functions and Pre-Calculus"
---

# Products and Quotients of Functions

## Lesson Part 1

### Introduction

In the previous module, we explored the behaviour of functions created by the addition or subtraction of two functions. In this module, we will investigate the behaviour and discuss the properties of functions formed by multiplying or dividing functions.

If $f$ and $g$ are two functions, the product function , denoted by $f \cdot g$ (or $f \times g$), is defined by

$$
(f \cdot g)(x) = f(x) \cdot g(x)
$$

Similarly, the quotient function, denoted by $\dfrac{f}{g}$, is defined by

$$
\left(\dfrac{f}{g}\right)(x) = \dfrac{f(x)}{g(x)}
$$

The domain of the product or quotient function is the set of all real numbers, $x$, in the domain of both $f$ and $g$, with possible added restrictions on $x$ for $\left(\dfrac{f}{g}\right)(x)$ to ensure $g(x) \neq 0$.

### Examples

#### Example 1—Part A

Consider the two functions $f(x) = x$ and $g(x) = x^2 - 4$.

Determine the equations of the product function, $(f \cdot g)(x)$ and the quotient function, $\left(\dfrac{f}{g}\right)(x)$ and identify the domain of each.

??? success "Solution"

    $$
    \begin{align*} (f \cdot g)(x) &= f(x) \cdot g(x) \\ &= x(x^2 - 4) \\ &= x^3 - 4x \end{align*}
    $$

    $f \cdot g$ is a polynomial function, as are $f$ and $g$, so the domain is $\left\{x \mid x \in \mathbb{R} \right\}$.

    $$
    \begin{align*} \left(\dfrac{f}{g}\right)(x) &= \dfrac{f(x)}{g(x)} \\ &= \dfrac{x}{x^2 - 4} \end{align*}
    $$

    $\dfrac{f}{g}$ is a rational function which is undefined when $x^2 - 4 = 0$.

    Thus, the domain of $\dfrac{f}{g}$ is $\left\{ x \mid x \neq \pm 2, x \in \mathbb{R} \right\}$.

#### Example 1—Part B

Consider the two functions $f(x) = x$ and $g(x) = x^2 - 4$.

Identify the coordinates of the point on each function $f$, $g$, $f \cdot g$, and $\dfrac{f}{g}$ when $x = -1$. Find these points now. See if you notice a relationship between the points on $f$ and $g$ and the corresponding points on $f \cdot g$, and $\dfrac{f}{g}$.

??? success "Solution"

    Using the equations of the functions $f$, $g$, $f \cdot g$, and $\dfrac{f}{g}$, we can determine the value of each function when $x = -1$.

    $$
    \begin{align*} f(x) &= x \\ f(-1) &= -1 \end{align*}
    $$

    $$
    \begin{align*} g(x) &= x^2 - 4 \\ g(-1) &= (-1)^2 - 4 \\ &= -3 \end{align*}
    $$

    From these calculations, we know that $(-1,-1)$ is a point on $f$ and $(-1,-3)$ is a point on $g$.

    $$
    \begin{align*} (f \cdot g)(x) &= x^3 - 4x \\ (f \cdot g)(-1) &= (-1)^3 - 4(-1) \\ &= 3 \end{align*}
    $$

    The corresponding point on $f \cdot g$ is $(-1,3)$. Do you see a relationship between these three points?

    The $y$-coordinate of this point on $f \cdot g$, which is $3$, can be obtained by multiplying the corresponding $y$-coordinates of $f$ and $g$ (i.e., $-1$ and $-3$).

    In general, for any given value of $x$ in the domain of $f$ and $g$, the corresponding $y$-coordinate on the product function, $(f \cdot g)(x)$, can be obtained by multiplying the corresponding $y$-coordinates of $f(x)$ and $g(x)$. This follows from the definition

    $$
    (f \cdot g)(x)=f(x)\cdot g(x)
    $$

    $$
    \begin{align*} \left(\dfrac{f}{g}\right)(x) &= \dfrac{x}{x^2 - 4} \\ \left(\dfrac{f}{g}\right)(-1) &= \dfrac{-1}{(-1)^2 - 4} \\ &= \dfrac{1}{3} \end{align*}
    $$

    Similarly, the corresponding point on $\left(\dfrac{f}{g}\right)(x)$ is $\left(-1,\dfrac{1}{3}\right)$. The $y$-coordinate of this point, $\dfrac{1}{3}$, can be obtained by dividing the $y$-coordinate of $f$ by the corresponding $y$-coordinate of $g$. That is, $\dfrac{-1}{-3}$, which is $\dfrac{1}{3}$.

    In general, for any given value of $x$ in the domain of $f$ and $g$, the corresponding $y$-coordinate on the quotient function, $\left(\dfrac{f}{g}\right)(x)$, can be obtained by dividing the $y$-coordinate of $f(x)$ by the corresponding $y$-coordinate of $g(x)$, where $g(x) \neq 0$. Again, this is supported by the definition

    $$
    \left(\dfrac{f}{g}\right)(x) = \dfrac{f(x)}{g(x)}
    $$

#### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 1—Part C

Using the graphs of $f(x) = x$ and $g(x) = x^2 - 4$, sketch the graphs of the product function, $y = (f \cdot g)(x)$ and the quotient function, $y = \left(\dfrac{f}{g}\right)(x)$.

??? success "Solution"

    First, graph $f(x) = x$ and $g(x) = x^2 - 4$ on the same axes. Note that the domain of both functions is the set of all real numbers.

    ![Graph of g of x and f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/f7ae801e-ex1_1.png)

    The graph of $f$ is a line through the origin with a slope of $1$. The graph of $g$ is a parabola with the same shape as $y=x^2$. It has a vertex at $(0,-4)$ and $x$-intercepts at $(-2,0)$ and $(2,0)$.

    By multiplying the corresponding $y$-coordinates of points on $f$ and $g$, we can determine points on the graph of $f \cdot g$. Creating a table of values may not be necessary, but it can help to clarify the process.

    | $x$ | $f(x)$ | $g(x)$ | $(f \cdot g)(x)$ |
    | --- | --- | --- | --- |
    | $-3$ | $-3$ | $5$ | $-3 \times 5 = -15$ |
    | $-2$ | $-2$ | $0$ | $0$ |
    | $-1$ | $-1$ | $-3$ | $3$ |
    | $0$ | $0$ | $1$ | $0$ |
    | $1$ | $1$ | $-3$ | $-3$ |
    | $2$ | $2$ | $0$ | $0$ |
    | $3$ | $3$ | $5$ | $15$ |

    ![Graph of f and g and the x-intercepts, vertex, and negative 1, 3 and 1 negative 3, and 0 0.](../../../assets/cemc/advanced-functions-and-pre-calculus/b1d7264e-ex1_2.png)

    Using the five points from the table shown here that fit on the graph, and knowing that $y=-15$ when $x=-3$, and $y=15$ when $x=3$, we have a general understanding of the behaviour of the graph of $f\cdot g$.

    ![Connected points negative 2 0, negative 1, 3, 0 0, 1 negative 3, and 2 0.](../../../assets/cemc/advanced-functions-and-pre-calculus/33786051-ex1_4.png)

    We can see from these points plotted that a turning point occurs somewhere between $-2$ and $0$ and again between $0$ and $2$. Where the actual turning points occur is just a guess. Finding more points on $f$ and $g$ between $-2$ and $2$ might help, but this is just a sketch of the curve. Graphing technology can help to confirm the shape of the curve as shown here.

    The product function, $(f \cdot g)(x) = x^3 - 4x$, is a cubic polynomial function. From our studies of polynomial functions, we know that the end behaviours of an odd degree polynomial function are opposite.

    The leading coefficient (the coefficient of the $x^3$ term) is positive, so $y \rightarrow -\infty$ as $x \rightarrow -\infty$, and $y \rightarrow \infty$ as $x \rightarrow \infty$.

    From the factored form of the equation, we can verify that the zeros are $-2$, $0$, and $2$.

    $$
    \begin{align*} (f \cdot g)(x) &= x^3 - 4x \\ 0 &= x^3 - 4x \\ 0 &= x(x^2 - 4) \\ 0 &= x(x-2)(x+2) \\ 0 &= -2,0,2 \end{align*}
    $$

    All the zeros are of order (multiplicity) $1$, so the graph will pass directly through the $x$-axis at each zero.

    Before moving on to the graph of the quotient function, let's make some general observations relating the product function to its component functions $f$ and $g$:

    $$
    \begin{align*} (f \cdot g)(x) &= f(x) \cdot g(x) \\ &= f(x)(1) \\ &= f(x) \end{align*}
    $$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/2fbc4934-ex1_8.png)

    <!-- -->

    -   The product $f(x)\cdot g(x)=0$ when $f(x)=0$ or $g(x)=0$, so the zeros of $f \cdot g$ consist of all the zeros of the two functions $f$ and $g$.

    -   When the graphs of $f$ and $g$ are both above the $x$-axis, or both below the $x$-axis, then the graph of $f \cdot g$ is above the $x$-axis. This follows from the fact that the product of two positive numbers or two negative numbers is a positive number.

        ![](../../../assets/cemc/advanced-functions-and-pre-calculus/cfe5413d-ex1_5.png)

    -   When the signs of the two numbers are opposite, the product is negative. Thus, when the graphs of $f$ and $g$ lie on opposite sides of the $x$-axis, then the graph of $f \cdot g$ is below the $x$-axis.

        ![f times g is below the x axis prior to negative 2 and between 0 and 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/51a8d6f9-ex1_6.png)

    -   When $f(x) = 1$, $(f \cdot g)(x)$ intersects $g(x)$ since

        $$
        \begin{align*} (f \cdot g)(x) &= f(x) \cdot g(x) \\ &= (1)g(x) \\ &= g(x) \end{align*}
        $$

        ![](../../../assets/cemc/advanced-functions-and-pre-calculus/0a6eaf79-ex1_7.png)

    -   When $g(x) = 1$, $(f \cdot g)(x)$ intersects $f(x)$ since

    -   $f$ is an odd function symmetric about the origin, and $g$ is an even function symmetric about the y-axis. The product $f \cdot g$ is an odd function. Does this mean that the product of an odd function and an even function will always be odd? We will have an opportunity to investigate this later. It may be helpful to keep these observations in mind when graphing a product function.

    To determine the graph of $\left(\dfrac{f}{g}\right)(x) = \dfrac{x}{x^2 - 4}$, we start with the graph $f(x) = x$ and $g(x) = x^2 - 4$.

    The domain of $\dfrac{f}{g}$ is $\left\{x \mid x \neq \pm 2, x \in \mathbb{R}\right\}$ since $g(x) \neq 0$.

    ![Graph of f and g.](../../../assets/cemc/advanced-functions-and-pre-calculus/f7ae801e-ex1_1.png)

    By dividing the $y$-coordinates of $f$ by the corresponding $y$-coordinates of $g$, we can determine points on the graph of $\dfrac{f}{g}$.

    |   |   |   |   |
    | --- | --- | --- | --- |
    | $x$ | $f(x)$ | $g(x)$ | $\left(\frac{f}{g}\right)(x)$ |
    | $-5$ | $-5$ | $21$ | $-\frac{5}{21}$ |
    | $-4$ | $-4$ | $12$ | $-\frac{1}{3}$ |
    | $-3$ | $-3$ | $5$ | $-\frac{3}{5}$ |
    | $-2$ | $-2$ | $0$ | undefined |
    | $-1$ | $-1$ | $-3$ | $\frac{1}{3}$ |
    | $0$ | $0$ | $1$ | $0$ |
    | $1$ | $1$ | $-3$ | $-\frac{1}{3}$ |
    | $2$ | $2$ | $0$ | undefined |
    | $3$ | $3$ | $5$ | $\frac{3}{5}$ |
    | $4$ | $4$ | $12$ | $\frac{1}{3}$ |
    | $5$ | $5$ | $21$ | $\frac{5}{21}$ |

    ![Graph of f divided by g and points from the table](../../../assets/cemc/advanced-functions-and-pre-calculus/d27c59c5-ex1_9.png)

    Considering more points on $f$ and $g$ may be necessary to have a better understanding of the behaviour of the graph of $\dfrac{f}{g}$. We will work with values of $x$ between $-5$ and $5$ as shown in the table.

    Additional point(s) on $\dfrac{f}{g}$ can be identified by considering the points of intersection of $f$ and $g$. At these points, $f(x) = g(x)$, so $\left(\dfrac{f}{g}\right)(x) = 1$. We don't need to know the exact value of x to plot these points on the quotient function.

    At $x = \pm 2$, the denominator $g(x) = 0$, but the numerator $f(x) \neq 0$. From our previous study of rational functions, we know that this quotient function $\left(\dfrac{f}{g}\right)(x)$ has vertical asymptotes $x = 2$ and $x = -2$.

    Since the degree of $g(x)$ is greater than the degree of $f(x)$, then $\left(\dfrac{f}{g}\right)(x) \rightarrow 0$ as $x \rightarrow \pm \infty$.

    Thus, $y = 0$ is a horizontal asymptote.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/9c409eb3-ex1_11.png)

    When $x \lt -2$, $f \lt 0$ (below the $x$-axis) and $g \gt 0$ (above the $x$-axis), so $\dfrac{f}{g} \lt 0$ and its graph will approach the $x$-axis from below as $x \rightarrow -\infty$ and approach $-\infty$ as $x \rightarrow -2^{-}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/eba41972-ex1_13.png)

    When $-2 \lt x \lt 0$, both $f \lt 0$ and $g \lt 0$, so $\dfrac{f}{g} \gt 0$ and the graph approaches $+ \infty$ as $x \rightarrow -2^{+}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/c3c3e367-ex1_14.png)

    In a similar way, we can determine the behaviour of the graph to the right of the $y$-axis. Again, $f$ is an odd function, and $g$ is an even function. Notice that the function $\left(\dfrac{f}{g}\right)(x)$ has odd symmetry.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/08829df3-ex1_15.png)

## Lesson Part 2

### Examples

#### Example 2—Part A

Consider the two functions $f(x) = \log_{2}(x)$ and $g(x) = \sqrt{8 - x}$.

Determine the equation of $p(x)$ where $p(x) = (f \cdot g)(x)$, and state its domain.

??? success "Solution"

    Determining the equation for $p(x)$, we have

    $$
    \begin{align*} p(x) &= (f \cdot g)(x) \\ &= f(x) \cdot g(x) \\ &= \log_{2}(x) \cdot \left( \sqrt{8 - x} \right) \end{align*}
    $$

    This should not be interpreted as $\log_2\left(x\sqrt{8-x}\right)$. For the purpose of clarity, we will express $p(x)$ as $p(x) = \sqrt{8 - x} \log_{2}(x)$.

    The domain of $f(x) = \log_{2}(x)$ is $\left\{x \mid x \gt 0, x \in \mathbb{R}\right\}$ (since the argument of a logarithm must be positive).

    ![A number line showing an arrow moving towards positive infinity starting from an open circle at zero.](../../../assets/cemc/advanced-functions-and-pre-calculus/fc7a8aff-num_line_1.png)

    The domain of $g(x) = \sqrt{8 - x}$ is $\left\{x \mid x \leq 8, x \in \mathbb{R}\right\}$ (since we cannot take the square root of a negative value).

    ![A number line showing an arrow moving towards negative infinity starting from a aclosed circle at eight.](../../../assets/cemc/advanced-functions-and-pre-calculus/dcf47403-num_line_2.png)

    The domain of $p(x) = \sqrt{8 - x} \cdot \log_{2}(x)$ is the set of all real numbers such that $x \gt 0$ and $x \leq 8$.

    ![a starting from an open circle at zero and ending at a closed circle at eight.](../../../assets/cemc/advanced-functions-and-pre-calculus/69e340f0-num_line_3.png)

    That is, the intersection of $f$ and $g$: $\left\{x \mid x \gt 0, x \in \mathbb{R} \right\} \cap \left\{x \mid x \leq 8, x \in \mathbb{R} \right\}$.

    The use of number lines may help you visualise the situation and determine the intersection of the two domains. The domain of the product function, $p(x)$, is $\left\{x \mid 0 \lt x \leq 8, x \in \mathbb{R}\right\}$, or, using interval notation, $x \in (0,8], x \in \mathbb{R}$.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2—Part B

Consider the two functions $f(x) = \log_{2}(x)$ and $g(x) = \sqrt{8 - x}$.

Using the graphs of $f$ and $g$, predict the behaviour of the graph of the product function $p$.

??? success "Solution"

    From the look of the equation, you may feel a bit apprehensive about graphing $p(x)$. However, we will build this graph from the graphs of the two functions, $f$ and $g$, which we are familiar with.

    To graph $p(x) = \sqrt{8 - x} \log_{2}(x)$, we start with the graph of $f(x) = \log_{2}(x)$ and $g(x) = \sqrt{8 - x}$.

    The logarithmic function $f(x) = \log_{2}(x)$ has a vertical asymptote of $x = 0$ (the $y$-axis), and it passes through $\left(\dfrac{1}{2}, -1\right)$, $(1,0)$, $(2,1)$,$(4,2)$, and $(8,3)$.

    ![Graph of log base 2 of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/208727a5-ex2_2.png)

    Note that $g(x) = \sqrt{8 - x} = \sqrt{-(x-8)}$.

    So, to obtain the graph of $g(x)$, we must reflect the graph of $y = \sqrt{x}$ in the $y$-axis and translate to the right $8$ units.

    ![Graph of g and f.](../../../assets/cemc/advanced-functions-and-pre-calculus/738c304e-ex2_6.png)

    We can now use these graphs to sketch the graph of f times g. We can obtain points on $p(x) = \sqrt{8 - x} \log_{2}(x)$ by multiplying the corresponding $y$-coordinates of $f(x)$ and $g(x)$ for values of $x$ in the domain of both $f$ and $g$. That is, for real values of $x$, $0 \lt x \leq 8$.

    ![Graph of f and g with the region between x=0 and x=8 shaded.](../../../assets/cemc/advanced-functions-and-pre-calculus/4d8a05f4-ex2_7.png)

    Let's start with the zeros. Since $p(x) = f(x) \cdot g(x)$, then the zeros of $p(x)$ occur when $f(x) = 0$ or $g(x) = 0$. Thus, the zeros (or $x$-intercepts) of $p(x)$ are at $x = 1$ (when the logarithmic function $f$ crosses the $x$-axis) and $x = 8$ (when the radical function $g$ meets the $x$-axis).

    ![Graph of f and g with labelled x-intercepts at 1 and 8.](../../../assets/cemc/advanced-functions-and-pre-calculus/40c21799-ex2_8.png)

    Locating other points, we have that $f(2) = 1$, so

    $$
    \begin{align*} p(2) &= f(2) \cdot g(2) \\ &= 1 \cdot g(2) \\ &= g(2) \end{align*}
    $$

    ![Graph of f and g with labelled point 2, g at 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/ce174d12-ex2_8b.png)

    Similarly, $g(7) = 1$, so $p(7) = f(7)$. The graph of the product function therefore intersects $f(x)$ at 2 and $g(x)$ at 7.

    ![Graph of f and g with labelled point 7, f at 7.](../../../assets/cemc/advanced-functions-and-pre-calculus/acd52182-ex2_9.png)

    We now have four points on the graph: $(1,0)$, $(2, g(2))$, $(7, f(7))$, and $(8,0)$. The point $(4,2)$, is a point on both $f(x)$ and $g(x)$, so $\left( 4, (2)(2) \right) = \left( 4, 4 \right)$ is a point on $p(x)$.

    ![Graph of f and g with labelled point 4, 4.](../../../assets/cemc/advanced-functions-and-pre-calculus/dc9bf6f9-ex2_10.png)

    We can now predict the behaviour of $p(x)$ for $x$ between $1$ and $8$. In this interval, both $f$ and $g$ are positive, that is, above the $x$-axis. So $f\cdot g$ is positive, and its graph will be above the $x$-axis. To determine the exact position of the turning point along this curve, we would require graphing technology or calculus techniques. We are creating a sketch, so we will not concern ourselves with this detail.

    ![Graph with four points on it connected. Looks like a downward-facing parabola.](../../../assets/cemc/advanced-functions-and-pre-calculus/115f2c20-ex2_11.png)

    To complete the sketch, we must consider the behaviour of the function as $x$ approaches $0$ from the right side.

    As $x \rightarrow 0^{+}$,

    $$
    f(x) \rightarrow -\infty
    $$

    and

    $$
    g(x) \rightarrow \sqrt{8}
    $$

    so

    $$
    p(x) \rightarrow -\infty
    $$

    since the product of a small positive value times a large negative value is a large negative value. We can conclude that the product function $p(x)$ has a vertical asymptote of $x=0$ (i.e., the $y$-axis).

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/aff52f32-ex2_13.png)

    Knowing the behaviour of the component functions, $f(x) = \log_{2}(x)$ and $g(x) = \sqrt{8-x}$, was helpful in sketching the graph of the more complicated product function,

    $$
    p(x) = \sqrt{8 - x} \log_{2}(x)
    $$

    Analyzing the behaviour of the corresponding quotient function,

    $$
    \left(\dfrac{f}{g}\right)(x) = \dfrac{\log_{2}(x)}{\sqrt{8 - x}}
    $$

    has been left as an exercise problem.

### Investigation

Take some time now to investigate the behaviour of a variety of different product and quotient functions using the worksheet provided. Consider how the graphs of the component functions can be used to predict the graph of the combined function. Keep in mind the observations made and ideas presented in our first two lesson examples. Try to answer the questions presented here. You may have other questions you wish to investigate. The more examples you consider, the better understanding you will have of these more complicated functions.

Questions to consider:

<!-- -->

-   Is the graph of $(f \cdot g)(x)$ the same as the graph of $(g \cdot f)(x)$?
-   How does the graph of $\left(\dfrac{g}{f}\right)(x)$ compare to the graph of $\left(\dfrac{f}{g}\right)(x)$? Are they the same? If not, is there a relationship between them?
-   How does the symmetry of each function, $f$ and $g$, influence the symmetry of $f \cdot g$ or $\dfrac{f}{g}$?
-   What happens when a sinusoidal function is combined with a non-periodic function? What happens when a sinusoidal function is combined with another sinusoidal function?

## Investigation

See the investigation in the side navigation.

## Lesson Part 3

### Observations

Let's summarise some of the behaviours that you may have observed while completing the investigation, starting with the most obvious.

The graph of $(f \cdot g)(x)$ was the same as the graph of $(g \cdot f)(x)$.

The multiplication of functions is commutative; that is,

$$
f(x)g(x) = g(x)f(x)
$$

Thus, $(f \cdot g)(x) = (g \cdot f)(x)$.

However, division of functions (like numbers), is not commutative. And unlike the differences of functions, where $f-g$ is a reflection of $g-f$ in the $x$-axis, there does not appear to be a direct relationship between the graph $\left(\dfrac{f}{g}\right)(x)$ and $\left(\dfrac{g}{f}\right)(x)$.

We can see here how different these two quotient functions are when the component function is the exponential function $f(x)=2^x$ and the radical function is $g(x)=\sqrt{x}$:

$$
\begin{align*} \left(\frac{f}{g}\right)(x)&=\frac{2^x}{\sqrt{x}}\\ \left(\frac{g}{f}\right)(x)&=\frac{\sqrt{x}}{2^x} \end{align*}
$$

![graph displaying f divided by g and another graph displaying g divided by f.](../../../assets/cemc/advanced-functions-and-pre-calculus/e3374452-observations1ab_combined.png)

Notice in the first graph of $\left(\dfrac{f}{g}\right)(x)$, the domain of the function is all real numbers greater than $0$, which is the set of values for $x$ in the domain of both $f$ and $g$, with the added restriction that $x\neq 0$, since the $\sqrt{x}=0$ when $x=0$. A vertical asymptote occurs at $x=0$.

In the second graph of $\left(\dfrac{g}{f}\right)(x)$, the domain is all real numbers greater than or equal to $0$. The denominator $2^x$ will never equal $0$. The curve of this function has an endpoint at $x=0$.

Looking at symmetry, you may have observed the product or quotient of two even functions was an even function. For example, both the basic absolute value function and quadratic function are even. The quotient of these functions is also even. The product or quotient of two even functions was an even function.

![graph of x squared, absolute value of x, and absolute value of x divided by x squared.](../../../assets/cemc/advanced-functions-and-pre-calculus/3ed3f10d-observations2a.png)

The product or quotient of two odd functions was an even function. If we consider the linear function $f(x)=x$ and $g(x)=\sin(x)$, which are both odd functions, their product, $(f\cdot g)(x)=x\sin(x)$, is an even function.

![Graph of f, g, and](../../../assets/cemc/advanced-functions-and-pre-calculus/e1e82837-observations2b.png)

When one of the component functions was even and the other was odd, the product or quotient function was odd. The reciprocal function $y=\dfrac{1}{x}$ is an odd function. The cosine function is even. The product of these two functions is a function that is odd.

![Graph of cosine x, 1 divided by x, and 1 divided by x times cosine x.](../../../assets/cemc/advanced-functions-and-pre-calculus/1f603a76-observations2c.png)

These statements hold true in general as long as $f$ and $g$ are non-zero functions. Try to prove these results algebraically using the definitions of even and odd symmetry. This has been left as an exercise activity. It is good to discuss the symmetry as it is often helpful to know the symmetry of a function when sketching its graph.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Observations Continued

When exactly one of $f$ or $g$ was a sinusoidal function, the product and quotient functions were not necessarily periodic (they did not repeat themselves over a specific interval), but the behaviour of their graphs might suggest that one of the component functions is periodi as you can see by these two examples shown here.

![Graph of x squared, cosine x, and x squared divided by cosine x.](../../../assets/cemc/advanced-functions-and-pre-calculus/5c4b77f7-observations3a.png)

![Graph of square root x, cosine x, and square root x divided by cosine x.](../../../assets/cemc/advanced-functions-and-pre-calculus/9df4fdcb-observations3b.png)

When both $f$ and $g$ were sinusoidal, the product and quotient functions appeared to be periodic. Is this always the case when working with sinusoidal functions? You may wish to investigate or research this further.

![Graph of square root x, sine x, and square root x divided by sine x.](../../../assets/cemc/advanced-functions-and-pre-calculus/90f42e03-observations3c.png)

## Lesson Part 4

### Examples

#### Example 3

We will now look at a real life situation that can be modelled by a product or quotient function. Consider the function, $y = d(x)$, shown here.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/2da1c28d-ex3_dx1.png)

The graph of this function models damped sinusoidal motion, typical of a free-swinging pendulum. A pendulum left to itself gradually slows down and stops, so the amplitude of the sinusoidal function that models its displacement must gradually decrease.

From your previous investigation of the behaviour of a variety of different product and quotient functions, can you identify two component functions, $f$ and $g$, whose product or quotient function would model behaviour similar to $y = d(x)$? Provide reasoning for your choice of functions. Use graphing technology to verify your choice.

Give this question some thought before proceeding. If you are unsure of your choice of $f$ and $g$, you may wish to return to the Investigation worksheet to explore further the behaviour combining sinusoidal functions with the other functions using multiplication and division.

??? success "Solution"

    First off, we know that one of the component functions is sinusoidal, a function that can be expressed as a transformation of the sine function.

    Since a local maximum occurs at $x = 0$ on the graph, it is easiest to use the cosine function.

    Recall, for $y = a\cos(x)$, the amplitude is $\lvert a \rvert$.

    We seek a product function, $y = f(x)\cos(x)$, such that the function $f(x)$ causes a “varying amplitude” for the curve, so the local maximum and minimum values will be determined by the value of $f(x)$ at specific values of $x$.

    For $y = d(x)$, the height of each successive peak gradually decreases, approaching $0$ as $x \rightarrow \infty$.

    Thus, $f(x)$ must be a decreasing function that approaches a horizontal asymptote of $y = 0$ as $x$ increases in value.

    ![Graph of sinusoidal function d with exponentially decreaing function intersecting the peaks of d.](../../../assets/cemc/advanced-functions-and-pre-calculus/ddad86ce-ex3_dx2.png)

    Also, note that $d(x)$ has neither even nor odd symmetry.

    The function $y = \cos(x)$ is even so $f(x)$ must be neither even nor odd.

    Of the various functions we have studied in this course, we know that the exponential function $y = a^x, a \neq 0$, is neither an even nor an odd function, and it is an increasing function over its domain when $a \gt 1$ and a decreasing function when $0 \lt a \lt 1$.

    ![Graph of 2 to the exponent x and 0.5 to the exponent x.](../../../assets/cemc/advanced-functions-and-pre-calculus/5e047f58-ex3_exponential_1.png)

    For example, $y = \left(\dfrac{1}{2}\right)^{x}$ is a decreasing function that approaches a horizontal asymptote of $y = 0$ as $x \rightarrow \infty$. However, this function decreases fairly quickly.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/ad6335da-ex3_exponential_2.png)

    A more gradually decreasing exponential function will have a base slightly less than $1$, such as $y = (0.9)^{x}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/aa5ca72c-ex3_exponential_3.png)

    Let's see what happens if we use $y = (0.9)^{x}\cos(x)$ for $f(x)$. Does it model behaviour similar to $y = d(x)$?

    ![Graph of y = 0.9 to the exponent x.](../../../assets/cemc/advanced-functions-and-pre-calculus/58f9fc01-ex3_p0.png)

    We can obtain the graph of $y = (0.9)^{x}\cos(x)$ using graphing technology.

    ![Graph of y = 0.9 to the exponent x times cosine x.](../../../assets/cemc/advanced-functions-and-pre-calculus/f00dffca-ex3_p1.png)

    This function models behaviour similar to that of $y = d(x)$.

    You are used to a horizontal scale in terms of $\pi$ when graphing trigonometric functions, so we have to use this type of scale here so you can see that it is only the $y$-coordinates of the local minimum and maximum points that are affected by the value of $\left(0.9\right)^x$. The $x$-coordinates of these points are the same as those for the cosine function: $0$, $\pm \pi$, $\pm 2\pi$, and so on.

    The rate at which the sinusoidal function is dampened can be accomplished by varying the base of the exponential function. You may wish to investigate this further using graphing technology.

    We should also note that this behaviour can be obtained by the quotient of a sinusoidal function and an exponential function, $y = a^{x}$, where $a \gt 1$.

    For example, the function $y = \dfrac{\cos(x)}{(1.1)^{x}}$ will model behaviour similar to $y = d(x)$.

    ![Graph of cosine x, 1.1 to the exponent x, and cosine x divided by 1.1 to the exponent x.](../../../assets/cemc/advanced-functions-and-pre-calculus/e0efa591-ex3_p2.png)

    This curve can also be defined by the product function $y = (1.1)^{-x}\cos(x)$.

    The functions discuss here are just a few of the infinitely many possible functions that could model this behaviour. The most common form of sinusoidal damping is exponential damping, where the amplitude of successive peaks undergoes exponential decay, as was seen in these examples.

### Check Your Understanding D

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

Products and quotients of functions can be used to model many different, complicated situations.

Understanding the behaviour of the component functions helps in determining the properties and sketching the graphs of these, more complex, combined functions.

You may wish to review some of the key ideas presented in this module and summarised here before tackling the exercise questions.

Two functions can be combined using multiplication or division to create a new (and often more complex) function.

<!-- -->

-   The product of two functions $f$ and $g$ is a function defined by $(f \cdot g)(x) = f(x) \cdot g(x)$.
-   The quotient of two functions $f$ and $g$ is a function defined by $\left(\dfrac{f}{g}\right)(x) = \dfrac{f(x)}{g(x)}$ where $g(x) \neq 0$.
-   The domain of the product or quotient function is the set of all real numbers in the domain of both $f$ and $g$, with an added restriction of $g(x) \neq 0$ for $\dfrac{f}{g}$.
-   The graph of $f \cdot g$ can be obtained from the graphs of $f$ and $g$ by multiplying corresponding $y$-coordinates.
-   The graph of $\dfrac{f}{g}$ can be obtained from the graphs of $f$ and $g$ by dividing the $y$-coordinates of $f$ by the corresponding $y$-coordinates of $g$ (as long as these $y$-values are non-zero).
-   The behaviour of the graph of each (non-zero) function $f$ and $g$ will, in some way, influence the behaviour of the graphs of $f \cdot g$ and $\dfrac{f}{g}$.
-   When both $f$ and $g$ are positive (above the $x$-axis), or both negative (below the $x$-axis), then $f \cdot g$ is positive. When one of $f$ or $g$ is positive and the other is negative, then $f \cdot g$ is negative. The zeros of $f \cdot g$ occur when $f(x) = 0$ or $g(x) = 0$. The zeros of $\dfrac{f}{g}$ occur when $f(x) = 0$ and $g(x) \neq 0$.
-   For non-zero functions $f$ and $g$, if both $f$ and $g$ are even functions, or both $f$ and $g$ are odd functions, then $f \cdot g$ and $\dfrac{f}{g}$ are even functions. If one of $f$ or $g$ is an odd function and the other is an even function, then $f \cdot g$ and $\dfrac{f}{g}$ are odd functions.

## 06.

<div class="applet" style="aspect-ratio: 800 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/vf8tn87t#/width/800/height/500/border/ffffff/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/vf8tn87t)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/vf8tn87t#](https://ggbm.at/vf8tn87t)</small>

## Exercises

1.  Given $f(x) = \sqrt{x}$ and $g(x) = 2x - 4$:

    <!-- -->

    a.  Determine $(f \cdot g)(x), \left( \frac{f}{g} \right)(x)$, and $\left( \frac{g}{f} \right)(x)$.
    b.  State the domain of $f(x)$, $g(x)$, $(f \cdot g)(x)$, $\left( \frac{f}{g} \right)(x)$, and $\left( \frac{g}{f} \right)(x)$.

2.  Given $f(x) = x - 3$ and $g(x) = 2x + 5$:

    <!-- -->

    a.  Find $(f \cdot g)\left( \frac{2}{3} \right)$.
    b.  Determine the value of $x$ if $\left( \frac{f}{g} \right)(x) = \frac{2}{3}$.

3.  Given the graphs of $y = f(x)$ and $y = g(x)$: ![f piecewise linear from left to right through (-4,2),(0,2),(3,-1),(4,-1); g through (-4,1),(-2,1),(-2,0),(4,2)](../../../assets/cemc/advanced-functions-and-pre-calculus/fc5a6650-exercise3.png)

    <!-- -->

    a.  Draw the graph of $y = (f \cdot g)(x)$. State the domain and range.
    b.  Draw the graph of $y = \left( \frac{g}{f} \right)(x)$. State the domain and range.
    c.  Identify the interval(s) in which the function $f \cdot g$ is increasing and the interval(s) in which it is decreasing.
    d.  Identify the interval(s) in which the function $\dfrac{g}{f}$ is increasing and the interval(s) in which it is decreasing.

4.  Given $f(x) = \log_{3}(x + 6)$ and $g(x) = x^2 - 4x$:

    <!-- -->

    a.  Determine $(f \cdot g)(x)$, $\left( \frac{f}{g} \right)(x)$, and $\left( \frac{g}{f} \right)(x)$, and state the domain of each function.
    b.  Evaluate $(f \cdot g)(-3)$ and $\left( \frac{f}{g} \right)(3)$.
    c.  Determine the $x$-intercepts of $y = (f \cdot g)(x)$ and $y = \left( \frac{g}{f} \right)(x)$.

5.  Given $f(x) = x$ and $g(x) = \cos(x)$:

    <!-- -->

    a.  Identify the domain of $y = f(x) \cdot g(x)$.
    b.  Identify the domain of $y = \dfrac{f(x)}{g(x)}$.
    c.  Identify the domain of $y = \dfrac{g(x)}{f(x)}$.
    d.  Identify which of $y = f(x)$, $y = g(x)$, $y = f(x) \cdot g(x)$, and $y = \dfrac{f(x)}{g(x)}$ are even functions and which are odd functions.
    e.  Graph the function $y = f(x) \cdot g(x)$ for the restricted domain $-2\pi \leq x \leq 3\pi$.

6.  Given the functions $f(x) = ax - 1$ and $g(x) = bx^2 + 3x + 5$, determine the value of $a$ and $b$ if $(g \cdot f)(x) = -48x^3 + 26x^2 + 27x - 5$.

7.  Using the definitions of an even and an odd function, algebraically show that the following statements are true for any two non-zero functions $f(x)$ and $g(x)$.

    <!-- -->

    a.  If $\ f(x)$ and $\ g(x)$ are both even functions, then $(f \cdot g)(x)$ and $\left( \frac{f}{g} \right)(x)$ are both even functions.
    b.  If $f(x)$ and $g(x)$ are both odd functions, then $(f \cdot g)(x)$ and $\left( \frac{f}{g} \right)(x)$ are both even functions.
    c.  If $f(x)$ is an even function and $g(x)$ is an odd function, then $(f \cdot g)(x)$ and $\left( \frac{f}{g} \right)(x)$ are both odd functions.

8.  Consider $f(x)$ and $g(x)$ each defined by one of the equations listed below.

    $y = \frac{1}{x - 2}$

    $y = (4 - x)^2$

    $y = \sin(x)$

    $y = \cos(x)$

    $y = \left\lvert x^2 - 4 \right\rvert$

    $y = 3^{-x + 3}$

    $y = 2^x$

    $y = -5x$

    $y = \frac{1}{4 - x^2}$

    $y = 12$

    $y = \sqrt{36 - x^2}$

    $y = 2x$

    Determine the product function $\left( y = f(x) \cdot g(x) \right)$ or the quotient function $\left( y=\dfrac{f(x)}{g(x)} \right)$ that was used to graph each of the following. Give reasons for your answer. For the functions, consider which are even, which are odd, the domains and the vertical asymptotes, as well as the end behaviour of the graphs of the functions.

    <!-- -->

    a.  ![Vertical asymptote at x=2,horizontal asymptote at y=5,increasing on domain](../../../assets/cemc/advanced-functions-and-pre-calculus/1598b167-exercise8-a.png)
    b.  ![Resembles periodic function increasing exponentially in amplitude as x goes from negative infinity to infinity](../../../assets/cemc/advanced-functions-and-pre-calculus/3f344043-exercise8-b.png)
    c.  ![Line through (-2,0), (0,-2)](../../../assets/cemc/advanced-functions-and-pre-calculus/d7e1afd9-exercise8-c.png)
    d.  ![Vertical asymptotes at x = -2, 2;horizontal asymptote at y=0;increasing on (-infinity,-2),(0,2); decreasing elsewhere](../../../assets/cemc/advanced-functions-and-pre-calculus/ccda1df7-exercise8-d.png)
    e.  ![Defined only on -6 less than x less than 6, resembles periodic function passing through origin with linear segment near origin](../../../assets/cemc/advanced-functions-and-pre-calculus/e1b085bb-exercise8-e.png)

9.  State the domain and sketch the graph of the function $q(x) = \dfrac{\log_2(x)}{\sqrt{8 - x}}$.

10. <!-- -->

    a.  Using graphing technology, graph the product function $y = x\left( 2^x \right)$. Which component function, $f(x) = x$ or $g(x) = 2^x$, has the most influence on the behaviour of the graph of $y = (f \cdot g)(x)$? Explain why.
    b.  Using graphing technology, graph $y = x^n\left( 2^x \right)$ for $n = 1$, $2$, and $3$. Describe changes that occur between the graphs as the degree of the power function, $y = x^n$, increases. Explain why these changes might occur.
    c.  Predict the behaviour of $y = x^4\left( 2^x \right)$ and $y = x^5 \left( 2^x \right)$. Use graphing technology to verify your prediction.

11. Consider the functions $f(x) = x + 3$ and $g(x) = \left\lvert x - 2 \right\rvert$.

    <!-- -->

    a.  Identify the intervals on where $(f \cdot g)(x) \geq 0$.
    b.  Sketch the graph of $y = (f \cdot g)(x)$.
    c.  Identify the intervals where $\left( \dfrac{f}{g}\right)(x) \geq 0$.
    d.  Sketch the graph of $y = \left(\dfrac{f}{g}\right)(x)$.

??? success "Answers"

    1.  <!-- -->

        a.  $(f \cdot g)(x) = \sqrt{x}(2x - 4)$, $\left( \dfrac{f}{g} \right)(x) = \dfrac{\sqrt{x}}{2x - 4}$, $\left( \dfrac{g}{f} \right)(x) = \dfrac{2x - 4}{\sqrt{x}}$

        b.  Domain of $f(x)$: $\{ x \mid x \geq 0, x \in \mathbb{R} \}$

            Domain of $g(x)$: $\{ x \mid x \in \mathbb{R} \}$

            Domain of $(f \cdot g)(x)$: $\{ x \mid x \geq 0, x \in \mathbb{R} \}$

            Domain of $\left( \frac{f}{g} \right)(x)$: $\{ x \mid x \geq 0, x \neq 2, x \in \mathbb{R} \}$

            Domain of $\left( \frac{g}{f} \right)(x)$: $\{ x \mid x \gt 0, x \in \mathbb{R} \}$

    2.  <!-- -->

        a.  $-\dfrac{133}{9}$
        b.  $x = -19$

    3.  <!-- -->

        a.  Domain: $\{ x \mid -3 \leq x \leq 4, x \in \mathbb{R} \}$

            Range: $\{ y \mid -4 \leq y \leq 2, y \in \mathbb{R} \}$

            ![Graphs of f, g, and fg](../../../assets/cemc/advanced-functions-and-pre-calculus/6f516f87-answer3a.png)

        b.  Domain: $\{ x \mid -3 \leq x \leq 4, x \neq -\frac{4}{3} \text{ or } 2, x \in \mathbb{R} \}$

            Range: $\{ y \mid y \leq -\frac{1}{2} \text{ or } y \geq 2, y \in \mathbb{R} \}$

            ![Graphs of f, g, and g/f](../../../assets/cemc/advanced-functions-and-pre-calculus/80839c1c-answer3b.png)

        c.  Increasing: $0 \lt x \lt 2$

            Decreasing: $-2 \lt x \lt 0$ and $2 \lt x \lt 4$

        d.  Increasing: $-2 \lt x \lt -\frac{4}{3}$, $-\frac{4}{3} \lt x \lt 0$, and $3 \lt x \lt 4$

            Never decreasing

    4.  <!-- -->

        a.  $(f \cdot g)(x) = \left( x^2 - 4x \right)\log_{3}(x + 6)$, Domain: $\{ x \mid x \gt -6, x \in \mathbb{R} \}$

            $\left( \frac{f}{g} \right)(x) = \dfrac{\log_{3}(x + 6)}{x^2 - 4x}$, Domain: $\{ x \mid x \gt -6, x \neq 0 \text{ or } 4, x \in \mathbb{R} \}$

            $\left( \frac{g}{f} \right)(x) = \dfrac{x^2 - 4x}{\log_{3}(x + 6)}$, Domain: $\{ x \mid x \gt -6, x \neq -5, x \in \mathbb{R} \}$

        b.  $(f \cdot g)(-3) = 21$, $\left( \dfrac{f}{g} \right)(3) = -\frac{2}{3}$

        c.  $(f \cdot g)(x)$ has $x$-intercepts at $x = -5$, $0$, and $4$; $\left( \dfrac{g}{f} \right)(x)$ has $x$-intercepts at $x = 0$, and $4$

    5.  <!-- -->

        a.  $\{ x \mid x \in \mathbb{R} \}$
        b.  $\{ x \mid x \neq \frac{\pi}{2} + \pi k, k \in \mathbb{Z}, x \in \mathbb{R} \}$
        c.  $\{ x \mid x \neq 0, x \in \mathbb{R} \}$
        d.  $g$ is even; $f$, $f \cdot g$, and $\dfrac{f}{g}$ are odd
        e.  ![Graph of f(x)=x, g(x)=cos(x), and fg(x) = xcos(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/f5651376-answer5e-pi.png)

    6.  $a = 6, b = -8$

    7.  <!-- -->

        a.  Since $f(-x) = f(x)$ and $g(-x) = g(x)$,\
            $(f \cdot g)(-x) = f(-x) \cdot g(-x) = f(x) \cdot g(x) = (f \cdot g)(x)$ and\
            $\left( \frac{f}{g} \right)(-x) = \dfrac{f(-x)}{g(-x)} = \dfrac{f(x)}{g(x)} = \left( \frac{f}{g} \right)(x)$
        b.  Since $f(-x) = -f(x)$ and $g(-x) = -g(x)$,\
            $(f \cdot g)(-x) = f(-x) \cdot g(-x) = \big(-f(x)\big) \cdot \big(-g(x)\big) = f(x) \cdot g(x) = (f \cdot g)(x)$ and\
            $\left( \frac{f}{g} \right)(-x) = \dfrac{f(-x)}{g(-x)} = \dfrac{\big(-f(x)\big)}{\big(-g(x)\big)} = \dfrac{f(x)}{g(x)} = \left( \frac{f}{g} \right)(x)$
        c.  Since $f(-x) = f(x)$ and $g(-x) = -g(x)$,\
            $(f \cdot g)(-x) = f(-x) \cdot g(-x) = f(x) \cdot \Big(-g(x)\Big) = -\Big( f(x) \cdot g(x) \Big) -(f \cdot g)(x)$ and\
            $\left( \frac{f}{g} \right)(-x) = \dfrac{f(-x)}{g(-x)} = \dfrac{f(x)}{\Big(-g(x)\Big)} = -\dfrac{f(x)}{g(x)} = -\left( \frac{f}{g} \right)(x)$

    8.  <!-- -->

        a.  $y = -5x\left( \frac{1}{x - 2} \right)$
        b.  $y = 2^x \sin{(x)}$
        c.  $y = \dfrac{ \frac{1}{x - 2} }{\frac{1}{4 - x^2} }$
        d.  $y = \dfrac{12}{\left\lvert x^2 - 4 \right\rvert}$
        e.  $y = 2x\sqrt{36 - x^2}$

    9.  Domain: $\{ x \mid 0 \lt x \lt 8, x \in \mathbb{R} \}$\
        ![Graph of log2(x), sqrt(8-x), and log2(x)/(sqrt(8-x))](../../../assets/cemc/advanced-functions-and-pre-calculus/db61fae6-answer9.png)

    10. See solutions.

    11. <!-- -->

        a.  $x \geq -3$
        b.  ![Graph of x+3, x-2, (x+3)x-2](../../../assets/cemc/advanced-functions-and-pre-calculus/2826e69d-answer11b.png)
        c.  $x \geq -3, x \neq 2$
        d.  ![Graph of x+3, x-2, (x+3)/x-2](../../../assets/cemc/advanced-functions-and-pre-calculus/e6b525f1-answer11d.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $(f \cdot g)(x) = f(x) \cdot g(x)$,

            $$
            \begin{align*} (f \cdot g)(x) &= (x - 3)(2x + 5) \\ &= 2x^2 - x - 15 \end{align*}
            $$

            so $(f \cdot g)\left( \frac{2}{3} \right) = 2\left( \frac{2}{3} \right)^2 - \left( \frac{2}{3} \right) - 15 = -14 \frac{7}{9}$.

            Alternatively, $f\left( \frac{2}{3} \right) = \frac{2}{3} - 3 = -\frac{7}{3}$ and $g\left( \frac{2}{3} \right) = 2\left( \frac{2}{3} \right) + 5 = \frac{19}{3}$, so

            $$
            (f \cdot g)\left( \tfrac{2}{3} \right) = f\left( \tfrac{2}{3} \right) \cdot g\left( \tfrac{2}{3} \right) = \left( -\tfrac{7}{3} \right) \left( \tfrac{19}{3} \right) = -\tfrac{133}{9} = -14 \tfrac{7}{9}
            $$

        b.  Since $\left( \dfrac{f}{g} \right)(x) = \dfrac{2}{3}$ and $\left( \dfrac{f}{g} \right)(x) = \dfrac{f(x)}{g(x)}$ then,

            $$
            \begin{align*} \dfrac{x - 3}{2x + 5} &= \frac{2}{3} \\ 3(x - 3) &= 2(2x + 5) \\ 3x - 9 &= 4x + 10 \\ x &= -19 \end{align*}
            $$

            Therefore, if $\left( \dfrac{f}{g} \right)(x) = \frac{2}{3}$, then $x = -19$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} (f \cdot g)(x) &= f(x) \cdot g(x) \\ &= \left(\log_{3}(x + 6)\right) \left( x^2 - 4x \right) \\ &= (x^2 - 4x)\log_{3}(x + 6) \end{align*}
            $$

            Since $x + 6 \gt 0$, the domain of $f \cdot g$ is $\{ x \mid x \gt -6, x \in \mathbb{R} \}$.

            $$
            \begin{align*} \left(\frac{f}{g} \right)(x) &= \dfrac{f(x)}{g(x)} \\ &= \dfrac{\log_{3}(x + 6)}{x^2 - 4x} \end{align*}
            $$

            Since $x + 6 \gt 0$ and $x^2 - 4x \neq 0$, the domain of $\left(\frac{f}{g} \right)(x)$ is $\{ x \mid x \gt -6, x \neq 0 \text{ or } 4, x \in \mathbb{R} \}$.

            $$
            \begin{align*} \left(\frac{g}{f} \right)(x) &= \dfrac{g(x)}{f(x)} \\ &= \dfrac{x^2 - 4x}{\log_{3}(x + 6)} \end{align*}
            $$

            Since $x + 6 \gt 0$ and $\log_{3}(x + 6) \neq 0$, the domain of $\left(\frac{g}{f} \right)(x)$ is $\{ x \mid x \gt -6, x \neq -5, x \in \mathbb{R} \}$.

        b.  &nbsp;

            $$
            \begin{align*} (f \cdot g)(-3) &= \left((-3)^2 - 4(-3)\right)\log_{3}\left((-3) + 6\right) \\ &= (9 + 12)\log_{3}(3) \\ &= 21 \end{align*}
            $$

            $$
            \begin{align*} \left(\frac{f}{g} \right)(3) &= \dfrac{\log_{3}\left(3 + 6\right)}{3^2 - 4(3)} \\ &= \dfrac{\log_{3}(9)}{-3} \\ &= -\frac{2}{3} \end{align*}
            $$

        c.  To determine the $x$-intercepts, set $y = 0$.

            For $y = (f \cdot g)(x)$,

            $$
            \begin{align*} 0 &= (x^2 - 4x)\log_{3}(x + 6), x \gt -6\\ 0 &= x(x - 4)\log_{3}(x + 6) \end{align*}
            $$

            So $x = 0$ or $x - 4 = 0$, or $\log_{3}(x + 6) = 0$.

            If $x - 4 = 0$, then $x = 4$.

            If $\log_{3}(x + 6) = 0$, then $x + 6 = 3^0 = 1$, so $x = -5$.

            Since these values satisfy the restrictions on $x$, the $x$-intercepts of $y = (f \cdot g)(x)$ are $0$, $4$, and $-5$.

            For $y = \left( \frac{g}{f} \right)(x)$,

            $$
            \begin{align*} 0 &= \dfrac{x^2 - 4x}{\log_{3}(x + 6)},x \gt -6, x \neq -5 \\ 0 &= x^2 - 4x \\ 0 &= x(x - 4) \\ x &= 0, 4 \end{align*}
            $$

            Since these values satisfy the restrictions on $x$, the $x$-intercepts of $y = \left( \tfrac{g}{f} \right)(x)$ are $0$ and $4$.

    5.  There is no solution provided for this question.

    6.  Note that $(g \cdot f)(x) = g(x) \cdot f(x) = (ax - 1)(bx^2 + 3x + 5)$. Since $(g \cdot f)(x)$ also equals $-48x^3 + 26x^2 + 27x - 5$,

        $$
        \begin{align*} (ax - 1)(bx^2 + 3x + 5) &= -48x^3 + 26x^2 + 27x - 5 \\ abx^3 + 3ax^2 + 5ax -bx^2 - 3x - 5 &= -48x^3 + 26x^2 + 27x - 5 \\ (ab)x^3 + (3a - b)x^2 + (5a - 3)x - 5 &= -48x^3 + 26x^2 + 27x - 5 \end{align*}
        $$

        For this equation to be true for all real $x$,

        $$
        \begin{align*} ab &= -48 \tag{1} \\ 3a - b &= 26 \tag{2} \\ 5a - 3 &= 27 \tag{3} \end{align*}
        $$

        From $(3)$, $5a = 30$, so $a = 6$. Substituting into $(1)$, $b = -\frac{48}{6} = -8$. Check that $a = 6, b = -8$ satisfy $(2)$.

        $$
        \begin{align*} \text{L.S.} &= 3a - b \\ &=3(6)-(-8) \\ &=26 \\ &=\text{R.S.} \\ \end{align*}
        $$

        Therefore, $f(x) = ax - 1 = 6x - 1$ and $g(x) = bx^2 + 3x + 5 = -8x^2 + 3x + 5$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Since $x = 2$ is the only vertical asymptote of the function, one component function is $y=\dfrac{1}{x - 2}$.

            The horizontal asymptote appears to be $y = -5$. Note that the function $y = \dfrac{-5x}{x - 2}$ also has a horizontal asymptote of $y = - 5$. Furthermore, $\dfrac{-5x}{x - 2} \rightarrow -5$ from below as $x \rightarrow \infty$ and $\dfrac{-5x}{x - 2} \rightarrow -5$ from above as $x \rightarrow -\infty$, matching the end behaviour of the graph.

            Therefore, the function is $y = -5x \left( \dfrac{1}{x - 2} \right)$.

        b.  The $x$-axis is labelled in multiples of $\pi$. This suggests a trigonometric function may be involved. The graph could possibly be oscillating with increasing amplitude as $x \to \infty$. Since zeros occur at $x = k\pi, k \in \mathbb{Z}$, $y=\sin(x)$ could be a component function.

            There is a horizontal asymptote of $y = 0$ as $x \to -\infty$, which implies that $y = 2^{x}$ may be the other component function. This also explains the increasing amplitude as $x \to \infty$.

            Therefore, the function is $y = 2^x(\sin(x))$.

        c.  The graph is a line with a slope of $-1$ and a $y$-intercept of $-2$. The function is undefined at $x=\pm2$, where the holes occur. The equation of the function in simplified form would be $y = -x - 2$. Thus we need two functions which multiply or divide to produce this linear equation. This limits the choices to functions in the set $\left \{ y=\dfrac{1}{x - 2}, y=-5x, y=2x, y=\dfrac{1}{4 - x^2}, y=12 \right \}$.

            The only possible combination is

            $$
            \begin{align*} y &= \dfrac{1}{x - 2} \div \dfrac{1}{4 - x^2}, x\neq \pm2 \\ &= \dfrac{1}{x - 2} \cdot \left( 4 - x^2 \right) \\ &= \dfrac{1}{x - 2} (2 - x)(2 + x) \\ &= -(2 + x) \end{align*}
            $$

            Note that this combination simplifies to $y=-x-2, x \neq \pm2$, which is the given line with holes at $x=\pm2$.

            Therefore, the function is $y = \dfrac{\frac{1}{x - 2}}{\frac{1}{4 - x^2}}$.

        d.  Note that the function is even, so the two component functions must both be even or both be odd. However, no combination of the odd functions, $\{y=\sin(x), y=-5x, y=2x \}$, can produce the asymptotes at $x = -2, 2$. So both component functions must be from the set of even functions, $\{ y=\cos(x), y=\left\lvert x^2 - 4\right\rvert, y=\dfrac{1}{4 - x^2}, y=12, y=\sqrt{36 - x^2} \}$, of which only $y=\left\lvert x^2 - 4\right\rvert$, $y=12$, and $y=\dfrac{1}{4 - x^2}$ can be used to produce the vertical asymptotes.

            However, $y \gt 0$ for all $x$, so this eliminates $y=\dfrac{1}{x^2 - 4}$.

            Therefore, the function is $y = \dfrac{12}{\left\lvert x^2 - 4 \right\rvert}$.

        e.  The graph has a restricted domain of $-6 \leq x \leq 6$, so it has $y=\sqrt{36 - x^2}$ as a component function.

            Note that the function is odd, so the other component function must be one of the odd functions, $y=\sin(x)$, $y= -5x$, or $y= 2x$. It cannot contain $y=\sin(x)$ since no zeros or asymptotes occur at $x \pm \pi$. Since the graph is above the $x$-axis for $x \gt 0$, the second component function cannot be $y=-5x$.

            Therefore, the function is $y = 2x\sqrt{36 - x^2}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  ![Graph of y=x2^x](../../../assets/cemc/advanced-functions-and-pre-calculus/0d44b6d7-solution10a.png)

            The function $g(x) = 2^x$ appears to have the most influence on the graph of $y = x\left( 2^x \right)$ since the graph of this product function is similar to that of the exponential function. This is due to the fact that the end behaviour of the exponential function $y = 2^x$ tends to dominate the end behaviour of the linear function $y = x$.

            More specifically, as $x \to \infty$, $y = 2^x$ increases more quickly than $y = x$, so $x(2^x) \rightarrow 2^x$ as $x \to \infty$. As $x \to -\infty$, $y = 2^x$ approaches $0$ much quicker than $y = x$ approaches $-\infty$, so $x(2^x) \rightarrow 0$ as $x \to -\infty$.

        b.  As the value of $n$ increases, the power function $y = x^n$ exerts more influence on the behaviour of the graph of $y = x^n(2^x)$. From the graphs below, note that as $n$ increases, the turning point moves further away, both horizontally and vertically, from the origin. This is because the power function increases/decreases more quickly as the exponent of the power increases.

            When $n = 2$, the graph remains non-negative since $x^2 \geq 0$ and $2^x \gt 0$ for all $x$.

            When $n = 1$ or $n = 3$, the graph of $y = x^n(2^x)$ goes below the $x$-axis when $x \lt 0$, due to the fact that $x$ and $x^3$ are both negative in that interval.

            ![Graph of y=x^n2^x for n=1,2,3](../../../assets/cemc/advanced-functions-and-pre-calculus/9c9ae9f0-solution10b.png)

        c.  ![Graph of y=x^n2^x for n=4,5](../../../assets/cemc/advanced-functions-and-pre-calculus/ad83c90c-solution10c.png)

    11. There is no solution provided for this question.
