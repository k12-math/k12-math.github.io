---
title: "Exponential Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/35/assignments/90"
course: "Advanced Functions and Pre-Calculus"
---

# Exponential Functions

## Lesson Part 1

### In This Unit

<!-- -->

-   We will explore the behaviour of the exponential function and its inverse, the logarithmic function.
-   We will use these functions to model situations and solve problems.

### In This Module

<!-- -->

-   We will investigate the graphs of exponential functions.
-   We will apply our knowledge of transformations to graph functions of the form $y = af(b(x - h)) + k$ where $y = f(x)$ is an exponential function.

### Introduction

The general equation of an exponential function with a coefficient of $1$ is given by

$$
y = c^x
$$

where $c \gt 0, \ c \neq 1, \ c \in \mathbb{R}$.

We will use $c$ to represent the base of the function to avoid the parameters $a$, $b$, $h$, and $k$ used in our general form of a transformed function.

An exponential function is different from a power function, such as $y = x^2$ or $y = x^3$, where the variable is the base and the exponent is a constant.

$$
y = \color{NavyBlue}{x}^{\color{BrickRed}{2}}
$$

An exponential function, $y = c^x$, has a constant base, $c$, and a variable exponent, $x$.

$$
y = \color{NavyBlue}{2}^{\color{BrickRed}{x}}
$$

Examples of exponential functions are $y = 2^x, y = 5^x,$ and $y = \left(\frac{3}{2}\right)^x$.

### Examples

Let's begin our study of exponential functions by examining the behaviour of the function $y = 2^x$.

#### Example 1

Graph $y = 2^x$ and describe its behaviour.

??? success "Solution"

    Domain: $\{ x \mid x \in \mathbb{R} \}$

    We can now create a table of values and plot the points.

    <table> <tbody> <tr> <td>&#92;(x&#92;)</td> <td>&#92;(y&#92;)</td> </tr> <tr> <td>&#92;(-3&#92;)</td> <td>&#92;(2^{-3} = &#92;left(&#92;frac{1}{2}&#92;right)^3 = &#92;frac{1}{8}&#92;)</td> </tr> <tr> <td>&#92;(-2&#92;)</td> <td>&#92;(2^{-2} = &#92;left(&#92;frac{1}{2}&#92;right)^2 = &#92;frac{1}{4}&#92;)</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(2^{-1} = &#92;frac{1}{2}&#92;)</td> </tr> <tr> <td>&#92;(0&#92;)</td> <td>&#92;(2^{0} =1&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;&#91;2^{1} =2&#92;&#93;</td> </tr> <tr> <td>&#92;(&#92;frac{3}{2}&#92;)</td> <td>&#92;(2^{&#92;frac{3}{2}} = (&#92;sqrt{2})^3 &#92;approx 2.828&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(2^{2} = 4&#92;)</td> </tr> <tr> <td>&#92;(3&#92;)</td> <td>&#92;(2^{3} = 8&#92;)</td> </tr> <tr> <td>&#92;(4&#92;)</td> <td>&#92;(2^{4} =16&#92;)</td> </tr> </tbody> </table>

    ![A scatter plot representing the table of values. The points appear to form an exponential function.](../../../assets/cemc/advanced-functions-and-pre-calculus/a99befbf-graph1_1.png)

    Note that the value of the function grows very quickly as $x$ increases in value.

    To describe this end behaviour, we say

    $$
    y \rightarrow \infty \text{ as } x \rightarrow \infty
    $$

    ![The function y equals 2 to the exponent x goes through the points with y approaching infinite as x approaches infinite.](../../../assets/cemc/advanced-functions-and-pre-calculus/f740078e-graph1_3.png)

    As $x$ decreases in value, becoming a large negative value, the graph of the function approaches the $x$-axis.

    That is,

    $$
    y \rightarrow 0 \text{ as } x \rightarrow -\infty
    $$

    This happens since $2^{-k} = \left(\dfrac{1}{2}\right)^k$. The value of the function will remain positive and approach $0$ from above as $x$ decreases in value $( x \rightarrow -\infty )$.

    ![The function y equals 2 to the exponent x has y approaching 0 as x approaches negative infinite.](../../../assets/cemc/advanced-functions-and-pre-calculus/58614723-graph1_4.png)

    The function $y = 2^x$ has the following properties:

    <!-- -->

    -   Domain: $\{ x \mid x \in \mathbb{R} \}$
    -   Range: $\{ y \mid y \gt 0, y \in \mathbb{R} \}$
    -   Horizontal asymptote: $y = 0$
    -   $y$-intercept: $(0, 1)$
    -   The function is always increasing

    ![The graph of y equals 2 to the exponent x.](../../../assets/cemc/advanced-functions-and-pre-calculus/96212917-graph1_5.png)

    Do all exponential functions behave this way?

    What happens to the shape of the curve, $y=\textcolor{NavyBlue}{c}^{x}$, as the value of the base, $\color{NavyBlue}{c}$, changes?

    Use Investigation 1 provided to explore the behaviour of the exponential function as the value of the base changes.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Investigation 1

See Investigation 1 in the side navigation.

## Lesson Part 2

Let's summarize our findings.

### General Observation

An exponential function of the form $y = c^x, \ c \gt 0, \ c \neq 1$, has

<!-- -->

-   a domain: $\{ x \mid x \in \mathbb{R} \}$
-   a range: $\{ y \mid y \gt 0, y \in \mathbb{R} \}$
-   no $x$-intercept and a $y$-intercept at $(0, 1)$, and
-   a horizontal asymptote of $y = 0$ (the $x$-axis).

![The graphs of the exponential functions f of x is equal to one half to the exponent x, g of x is equal to open bracket 3 over 2 close bracket to the exponent x, and h of x is equal to 3 to the exponent x.](../../../assets/cemc/advanced-functions-and-pre-calculus/c2265b19-expfun.png)

The graph of an exponential function, $y=c^x$ where $c \gt 1$, is always increasing. The greater the value of the base, $c$, the faster the curve increases. These functions are said to increase or grow exponentially.

![The graphs of the exponential functions, c to the exponent x, where c is greater than 1. These curves have a horizontal asymptote at y is equal to 0, have a y-intercept at 1, and are always increasing.](../../../assets/cemc/advanced-functions-and-pre-calculus/1c7f0a1e-increasing_new.png)

The graph of an exponential function, $y=c^x$ where $0 \lt c \lt 1$, is always decreasing. The smaller the value of the base, $c$, the faster the curve decreases. These functions are said to decrease or decay exponentially.

![The graph of the exponential functions, f of x equals open bracket 3 over 2 close bracket to the exponent x, g of x equals 2 to the exponent x, and h of x equals 3 to the exponent x.](../../../assets/cemc/advanced-functions-and-pre-calculus/bc60d366-decreasing_new.png)

Consider the table of values and graphs of $y = 2^x$ and $y= \left( \frac{1}{2} \right)^x$.

|   |   |   |
| --- | --- | --- |
| $x$ | $y=2^{x}$ | $y = \left( \frac{1}{2} \right)^x$ |
| $-3$ | $2^{-3} = \frac{1}{8}$ | $\left(\frac{1}{2}\right)^{-3} = 8$ |
| $-2$ | $2^{-2} = \frac{1}{4}$ | $\left(\frac{1}{2}\right)^{-2} = 4$ |
| $-1$ | $2^{-1} = \frac{1}{2}$ | $\left(\frac{1}{2}\right)^{-1} = 2$ |
| $0$ | $2^{0} = 1$ | $\left(\frac{1}{2}\right)^{0} = 1$ |
| $1$ | $2^{1} = 2$ | $\left(\frac{1}{2}\right)^{1} = \frac{1}{2}$ |
| $2$ | $2^{2} = 4$ | $\left(\frac{1}{2}\right)^{2} = \frac{1}{4}$ |
| $3$ | $2^{3} = 8$ | $\left(\frac{1}{2}\right)^{3} = \frac{1}{8}$ |

![](../../../assets/cemc/advanced-functions-and-pre-calculus/d9f2bc4f-graph1plus.png)

The graph of $y = \left( \dfrac{1}{2} \right)^x$ is a reflection of the graph $y = 2^x$ in the $y$-axis.

This observation is supported by the fact that $y = \left( \dfrac{1}{2} \right)^x$ can be expressed as $y = 2^{-x}$.

Transformations of exponential functions will be reviewed later in this module.

We can see, both numerically and graphically, that $y = 2^x$ with a base greater than $1$ is an increasing function and $y = \left( \dfrac{1}{2} \right)^x$ with a positive base less than $1$ is a decreasing function.

$$
y = c^x, \ c \gt 0, \ c \neq 1
$$

Why are there restrictions on the value of the base $c$? That is, why must $c \gt 0$ and $c \neq 1$?

<!-- -->

-   When $c = 1$, the graph is the horizontal line $y = 1$. That is, $y = 1^x = 1$, for all $x \in \mathbb{R}$.

    <!-- -->

    -   Most properties of the exponential function are lost. For this reason, we exclude this function from the definition of an exponential function.

-   Similarly, when $c = 0$, $y=0^x$.

    <!-- -->

    -   Thus, $y=0$ when $x\gt 0$, and $y$ will be undefined when $x\lt 0$ as this implies division by $0$.

-   When $x=0$, $y=0^0$, which some consider to be undefined.

    <!-- -->

    -   For our purposes, we will follow the convention that

        $$
        0^0=1
        $$

-   What happens when $c \lt 0$?\
    For example, consider $y = (-2)^x$:

    <!-- -->

    -   When $x$ is even, $y$ is positive; e.g., $(-2)^2 = 4, (-2)^4 = 16, \dots$
    -   When $x$ is odd, $y$ is negative; e.g., $(-2)^3 =-8, (-2)^5 = -32, \dots$
    -   When $x$ is $\frac{1}{2}$ or $\frac{1}{4}$, $y$ is not a real number; e.g., $y = \sqrt{-2}, y = \sqrt[4]{-2}$.

    This relation lacks continuity and the previously discussed properties of the exponential functions are lost.

For this reason, the base $c \gt 0$, and $c \neq 1$.

### Transformations of Exponential Functions

We will now apply our prior knowledge of transformations to sketch the graphs of exponential functions of the form

$$
{y = {\color{BrickRed}a}\left(c^{{\color{NavyBlue}b}(x - {\color{Mulberry}h})}\right) + {\color{Violet}k}}
$$

Given the general equation of a function containing all the possible transformations,

$$
{y = {\color{BrickRed}a}f \Big({\color{NavyBlue}b}(x - {\color{Mulberry}h})\Big)+ {\color{Violet}k}}
$$

can you recall the role of the parameters ${\color{BrickRed}a}, {\color{NavyBlue}b}, {\color{Mulberry}h},$ and ${\color{Violet}k}$ in transforming the function $y = f(x)$?

Use Investigation 2 provided to review and confirm the effect each parameter has in transforming the graph of an exponential function.

## Investigation 2

See Investigation 2 in the side navigation.

## Lesson Part 3

### In Summary

Hopefully, you discovered that the parameters behave the same way as they have done previously with other functions. Let's review the effect each parameter has on this function.

$$
y = {\color{BrickRed}a}\left(c^{{\color{NavyBlue}b}(x - {\color{Mulberry}h})}\right) + {\color{Violet}k}
$$

<!-- -->

-   If ${\color{BrickRed}a} \lt 0$, then $y = c^x$ is reflected in the $x$-axis.
-   $y = c^x$ is stretched vertically about the $x$-axis by a factor of $\lvert {\color{BrickRed}a} \rvert$.

<!-- -->

-   If ${\color{NavyBlue}b} \lt 0$, then $y = c^x$ is reflected in the $y$-axis.
-   $y = c^x$ is stretched horizontally about the $y$-axis by a factor of $\dfrac{1}{\lvert {\color{NavyBlue} b} \rvert}$.

<!-- -->

-   $y = c^x$ is translated horizontally $\color{Mulberry} h$ units.

    <!-- -->

    -   If ${\color{Mulberry}h} \gt 0$, then $y=c^x$ is translated right.
    -   If ${\color{Mulberry}h} \lt 0$, then $y=c^x$ is translated left.

<!-- -->

-   $y = c^x$ is translated vertically $\color{Violet}k$ units.

    <!-- -->

    -   If ${\color{Violet}k} \gt 0$, then $y=c^x$ is translated up.
    -   If ${\color{Violet}k} \lt 0$, then $y=c^x$ is translated down.

### Mapping Notation

$$
y = {\color{BrickRed}a}\left(c^{{\color{NavyBlue}b}(x - {\color{Mulberry}h})} \right)+ {\color{Violet}k}
$$

The transformation of each point is defined by the mapping

$$
(x, y) \rightarrow \left( \frac{1}{{\color{NavyBlue}b}}x + {\color{Mulberry}h}, {\color{BrickRed}a}y + {\color{Violet}k} \right)
$$

When applying the transformations to the graph of the function, the stretches and/or reflections must be performed first (in any order) prior to the translations.

### Examples

#### Example 1

Sketch the graph of $f(x) = 3^x$.

Describe the transformations applied to $f(x)$ to obtain the graph of the function $g(x)= \textcolor{BrickRed}{-\dfrac{1}{2}} \left (3^{x-\textcolor{Mulberry}{2}} \right)+\textcolor{Violet}{4}$ and graph the transformed function.

??? success "Solution"

    Using the points $\left (-1, \frac{1}{3}\right ), (0,1),(1,3),$ and $(2,9)$, we sketch the graph of $f(x)=3^x$.\
    Identify the transformations applied to $f(x)$ to obtain $g(x)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/d91f140d-ex1_1.png)

    The graph of $g(x)=-\dfrac{1}{2}\left (3^{x-2} \right )+4$ is obtained by applying the transformations, in order:

    <!-- -->

    1.  A reflection in the $x$-axis $\left ( a = -\frac{1}{2} \lt 0\right)$

        To do this, we take the negative of the $y$-coordinate, keeping the $x$-coordinate unchanged. ![The points become (-1, -1 over 3), (0, -1), (1, -3), and (2, -9).](../../../assets/cemc/advanced-functions-and-pre-calculus/4b822052-ex1_2.png)

    <!-- -->

    2.  A vertical stretch about the $x$-axis by a factor of $\frac{1}{2}$ $\left(\lvert a \rvert = \frac{1}{2}\right)$

        Obtain this by taking $\frac{1}{2}$ of the $y$-coordinate and the graph will appear compressed vertically.

    ![The points become (-1, -1 over 6), (0, -0.5), (1, -3 over 2), and (2, -9 over 2).](../../../assets/cemc/advanced-functions-and-pre-calculus/e97ea1eb-ex1_3.png)

    <!-- -->

    3.  A horizontal translation right $2$ units $( h = 2)$

        Obtain this by adding 2 to the $x$-coordinate.

    ![The points become (1, -1 over 6), (2, -0.5), (3, -3 over 2), and (4, -9 over 2).](../../../assets/cemc/advanced-functions-and-pre-calculus/816dee71-ex1_5.png)

    <!-- -->

    4.  A vertical translation up $4$ units $(k = 4)$

        Obtain this by adding 4 to the $y$-coordinate.

    ![The points become (1, 23 over 6), (2, 3.5), (3, 2.5), and (4, -0.5).](../../../assets/cemc/advanced-functions-and-pre-calculus/1e6c2543-ex1_7.png)

##### Mapping Notation

The points on the new function, $g(x)$, can be obtained from the mapping:

$$
(x, y) \rightarrow \left( x + {\color{Mulberry}2}, {\color{BrickRed}-\dfrac{1}{2}}y + {\color{Violet}4} \right)
$$

The results of this mapping applied to specific points are shown here.

$$
\begin{align*} (x, y) &\rightarrow \left( x + {\color{Mulberry}2}, {\color{BrickRed}-\frac{1}{2}}y + {\color{Violet}4} \right) \\ \left( -1, \frac{1}{3} \right) &\rightarrow \left( 1, \frac{23}{6} \right) \\ \left( 0, 1 \right) &\rightarrow \left( 2, 3.5 \right) \\ \left( 1, 3 \right) &\rightarrow \left( 3, 2.5 \right) \\ \left( 2, 9 \right) &\rightarrow \left( 4, -0.5 \right) \end{align*}
$$

![A graph of f of x equals 3 to the exponent x and g of x is equal to negative one half times 3 to the exponent open bracket x minus 2 close bracket plus 4.](../../../assets/cemc/advanced-functions-and-pre-calculus/3370fac3-ex1_9.png)

Thus, $g(x)$ is a decreasing function with a horizontal asymptote of $y = 4$.

The domain is $\{ x \mid x \in \mathbb{R} \}$. The range is $\{ y \mid y \lt 4,\ y \in \mathbb{R} \}$.

## Lesson Part 4

### Examples

#### Example 2

Sketch the graph of $f(x) = \left( \dfrac{1}{2} \right)^{-\frac{x}{2} - 2 } - 3$.

??? success "Solution"

    First, we sketch the graph of $y = \left(\dfrac{1}{2} \right)^x$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/da944c32-ex2_1.png)

    To correctly identify the transformations, the coefficient of $x$, in this case $-\frac{1}{2}$, must be factored from the two terms in the exponent. Thus,

    $$
    f(x) = \left(\frac{1}{2} \right)^{{\color{NavyBlue}-\frac{1}{2}}\left(x + {\color{Mulberry}4} \right)} - {\color{Violet}3}
    $$

    Take a moment now to identify and apply the transformations to obtain the graph of $f(x)$.

    The graph of $f(x)$ is obtained by applying these transformations, in order:

    <!-- -->

    -   A reflection in the $y$-axis since ${{\color{NavyBlue}b} = -\frac{1}{2}} \lt 0$. This is achieved by taking the negative of the $x$-coordinates of each point, leaving the $y$-coordinates the same. ![The graph of y equals one half to the exponent x is reflected across the y axis.](../../../assets/cemc/advanced-functions-and-pre-calculus/ee487d25-ex2_2.png)
    -   A horizontal stretch from the $y$-axis by a factor of $2$ $\left( {\color{NavyBlue}\lvert b \rvert} = \frac{1}{2} \right)$. This is obtained by multiplying the $x$-coordinate of the point by $2$, and leaving the $y$-coordinate unchanged. ![The transformed function is then streched horizontally by a factor of 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/d51f50db-ex2_3.png)
    -   A horizontal translation to the left $4$ $\left( {\color{Mulberry}h} = -4 \right)$, achieved by subtracting $4$ from the $x$-coordinate. ![The transformed function is then shifted to the left 4 units.](../../../assets/cemc/advanced-functions-and-pre-calculus/788314e6-ex2_4.png)
    -   A vertical translation down $3$ $\left( {\color{Violet}k} = -3 \right)$, obtained by subtracting $3$ from the $y$-coordinate. ![The transformed function is then shifted down 3 units resulting in the graph of the original function, f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/f9eeac15-ex2_5.png)

    These transformation result in the function, $y = \left(\dfrac{1}{2}\right)^{-\frac{1}{2}\left(x+4\right)}-3$.

##### Mapping Notation

$$
f(x) = \left(\frac{1}{2} \right)^{{\color{NavyBlue}-\frac{1}{2}}\left(x + {\color{Mulberry}4} \right)} - {\color{Violet}3}
$$

The points on the new function can be obtained from the mapping:

$$
(x, y) \rightarrow \left( {\color{NavyBlue}-2}x - {\color{Mulberry}4}, y - {\color{BrickRed}3} \right)
$$

The results of this mapping applied to specific points are shown here.

$$
\begin{align*} (x, y) &\rightarrow \left( {\color{NavyBlue}-2}x - {\color{Mulberry}4}, y - {\color{BrickRed}3} \right) \\ \left( -3, 8 \right) &\rightarrow \left( 2, 5 \right) \\ \left( -2, 4 \right) &\rightarrow \left( 0, 1 \right) \\ \left( -1, 2 \right) &\rightarrow \left( -2, -1 \right) \\ \left( 0, 1 \right) &\rightarrow \left( -4, -2 \right) \\ \left( 1, \tfrac{1}{2} \right) &\rightarrow \left( -6, -2.5 \right) \end{align*}
$$

The graph of $f(x)$ is an increasing function with a horizontal asymptote of $y = -3$.

The domain is $\{x \mid x \in \mathbb{R} \}$.

The range is $\{y \mid y \gt -3, \ y \in \mathbb{R} \}$.

??? success "Solution"

    Before leaving this example, we should note that the equation of the function can be simplified algebraically.

    $$
    \begin{align*} f(x) &= \left( \frac{1}{2} \right)^{\textcolor{BrickRed}{-}\frac{1}{2}(x + 4)} - 3 \\ f(x) &= \left[ \left( \frac{1}{2} \right)^{\textcolor{BrickRed}{-1}}\right]^{\frac{1}{2}(x + 4)} - 3 \\ f(x) &= \left( 2 \right)^{\frac{1}{2}(x + 4)} - 3 \end{align*}
    $$

    Working with this new equation, we can obtain the graph of $f(x)$ by applying all the same transformations to the graph of $y = 2^x$, with the exclusion of the reflection in the $y$-axis.

#### Check Your Understanding B and C

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 3

The graph of $g(x) = \dfrac{2}{27}\left(9^{\frac{1}{2}x + 1}\right)$ can be obtained by applying a vertical stretch to the graph of $y = 3^x$. Determine the stretch factor needed.

??? success "Solution"

    To determine the relationship between $g(x) = \dfrac{2}{27}\left(9^{\frac{1}{2}x + 1}\right)$ and $y = 3^x$, we will manipulate the equation of $g(x)$ algebraically, using the laws of exponents, expressing it as an exponential function with a base of $3$.

    $$
    \begin{align*} g(x) &= \dfrac{2}{27}(9)^{\frac{1}{2}x + 1} \\ &= \dfrac{2}{3^3}(3^2)^{\frac{1}{2}x + 1} \\ &=2(3^{-3})\left(3^{2 \left( \frac{1}{2}x + 1 \right)} \right) \\ &=2(3^{-3})(3^{x + 2}) \\ &=2(3^{x+2-3}) \\ &=2(3^{x-1}) \end{align*}
    $$

    First, we will express $27$ and $9$ as powers of $3$.

    Then applying exponent laws, we can simplify the equation to $y = 2 (3^{x - 1})$, which indicates a vertical stretch by a factor of $2$ and a horizontal shift to the right $1$.

    $$
    \begin{align*} g(x)&=2(3^{x-1}) \\ &=2(3^{x})(3^{-1}) \\ &=2\left(\dfrac{1}{3}\right)(3^{x}) \\ &=\dfrac{2}{3}(3^{x}) \end{align*}
    $$

    The horizontal shift right $1$ can be converted to a vertical stretch by $\frac{1}{3}$, since $3^{x - 1}$ can be expressed as $(3^x)(3^{-1})$.

    Similar conversions can be made for all horizontal translations. This may not always be helpful, since shifts or translations are easy to execute.

    Therefore, a vertical stretch by a factor of $\dfrac{2}{3}$ can be applied to $y = 3^x$ to obtain the graph of $g(x) = \dfrac{2}{27}\left(9^{\frac{1}{2}x + 1}\right)$.

    When graphing exponential functions using transformations, it may be helpful to simplify the function algebraically using the laws of exponents to streamline the process, as shown in this example.

#### Example 4

The graph of the function $y = f(x)$ is obtained by applying a horizontal stretch from the $y$-axis by a factor of $4$, followed by a horizontal translation $3$ units to the left, to the base graph of $y = 2^x$. Find $f(x) \cdot f(2 - x)$.

??? success "Solution"

    We must first identify the equation of the function $y = f(x)$. Using the general equation

    $$
    y = {\color{BrickRed}a}\left(2^{{\color{NavyBlue}b}(x - {\color{Mulberry}h})}\right) + {\color{Violet}k}
    $$

    <!-- -->

    -   ${\color{NavyBlue}b} = \frac{1}{4}$ since a horizontal stretch by a factor of $4$ was applied
    -   ${\color{Mulberry}h} = -3$ to obtain a horizontal translation $3$ units to the left
    -   ${\color{BrickRed}a} = 1$ and ${\color{Violet}k} = 0$ since no vertical stretch, reflection, or translation has been applied

    $$
    f(x) = 2^{{\color{NavyBlue}\frac{1}{4}}(x - ({\color{Mulberry} -3}))}
    $$

    Therefore,

    $$
    f(x) = 2^{{\color{NavyBlue}\frac{1}{4}}(x + {\color{Mulberry} 3})}
    $$

    We can now find,

    $$
    \begin{align*} f(\textcolor{BrickRed}{x}) \cdot f(\textcolor{BrickRed}{2 - x}) &= 2^{\frac{1}{4}(\textcolor{BrickRed}{x} + 3)} \cdot 2^{\frac{1}{4}(\textcolor{BrickRed}{2 - x} + 3)} \\ &= 2^{\frac{1}{4}(x + 3) + \frac{1}{4}(5 - x)} \\ &= 2^{\frac{1}{4}(x + 3 + 5 - x)} \\ &= 2^{\frac{1}{4}(8)} \\ &= 2^{2} \\ &= 4 \end{align*}
    $$

    Therefore,

    $$
    f(x)\cdot f(2-x) =4
    $$

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

An exponential function of the form $y = c^x$, where $c \gt 0, \ c \neq 1$, and $c \in \mathbb{R}$ has the following properties:

<!-- -->

-   a domain $\{ x \mid x \in \mathbb{R} \}$;
-   a range $\{ y \mid y \gt 0, y \in \mathbb{R} \}$;
-   a horizontal asymptote of $y = 0$;
-   a $y$-intercept at $(0, 1)$; and
-   is an increasing function when $c \gt 1$ and a decreasing function when $0 \lt c \lt 1$.

![The graph of y equal to c to the exponent x, where c is greater than 1.](../../../assets/cemc/advanced-functions-and-pre-calculus/1ffb23b3-summaryincreasing.png)

![The graph of y equal to c to the exponent x, where x is greater than 0 and less than 1.](../../../assets/cemc/advanced-functions-and-pre-calculus/5248b3c5-summarydecreasing.png)

<!-- -->

-   The parameters ${\color{BrickRed}a}, {\color{NavyBlue}b}, {\color{Mulberry}h}$, and ${\color{Violet}k}$ of $y = {\color{BrickRed}a}\left(c^{{\color{NavyBlue}b}(x - {\color{Mulberry}h})}\right) + {\color{Violet}k}$ correspond to transformations, that map points, $(x,y)$, on $y=c^x$ to$\left( \frac{1}{{\color{NavyBlue}b}}x + {\color{Mulberry}h}, {\color{BrickRed}a}y + {\color{Violet}k}\right)$; exactly as they did for functions of the form $y={\color{BrickRed}a}f[{\color{NavyBlue}b} (x-{\color{Mulberry}h})]+{\color{Violet}k}$, studied previously.
-   An exponential function of the form $y = {\color{BrickRed}a}f\left[{\color{NavyBlue}b}(x - {\color{Mulberry}h)}\right] + {\color{Violet}k}$ will have a horizontal asymptote of $y = k$.

## Exercises

1.  Consider the four exponential functions $A(x)=3^x$, $B(x)=\left(\frac{1}{3}\right)^x$, $C(x)=\left(\frac{2}{3}\right)^x$, and $D(x) = \left(\frac{3}{2}\right)^x$.

    <!-- -->

    a.  Using a table of values, sketch the graphs of the four functions on the same axes.
    b.  Describe the similarities and differences between the functions.
    c.  Without graphing, predict the location of the function $f(x) = \left(\frac{5}{3}\right)^x$ in relationship to these functions. Where would $g(x)=\left(\frac{4}{5}\right)^x$ be located? Verify your predictions using graphing technology.

2.  Describe the transformations that can be applied to the function $y=2^x$ to obtain the graph of each functions. Rewrite the equation if necessary. Sketch the graph of the functions.

    <!-- -->

    a.  $y=2^{x-3} +1$
    b.  $y=-2^{\frac{1}{2}x}+3$
    c.  $y=\frac{1}{3}\left(2^{-x-2}\right)$
    d.  $y=4^{\frac{1}{2}x}-3$
    e.  $y=\left(\frac{1}{2}\right)^{-x+1}$
    f.  $y=\left(\frac{1}{16}\right)^{\frac{1}{2}x}-1$

3.  State the equation of the function that results from applying the following transformations to the exponential function $y=5^x$.

    <!-- -->

    a.  a vertical stretch by a factor of $2$ and a horizontal translation left $4$ units
    b.  a reflection in the $x$-axis, a horizontal stretch about the $y$-axis by a factor of $2$, and a vertical translation down $3$ units
    c.  a horizontal stretch about the $y$-axis by a factor of $\frac{1}{3}$, a reflection in the $y$-axis, and a horizontal translation right $2$ units
    d.  a vertical stretch about the $x$-axis by a factor of $\frac{1}{2}$, a reflection in the $y$-axis, a horizontal translation left $1$ unit, and a vertical translation down $8$ units

4.  Sketch the graph of the function $y = -3 \left( \frac{1}{2} \right)^{x-2}+1$. State the domain and range of the function and the equation of any asymptote.

5.  Without using graphing technology, match the equation of each function with its corresponding graph. Justify your answer.

    <!-- -->

    a.  $A(x) = 3^{-x-2}+2$
    b.  $B(x) = -\left(\frac{2}{3}\right)^{\frac{1}{2}x}+2$
    c.  $C(x) = -\frac{1}{2}(8)^{\frac{1}{3}(x+1)}+2$
    d.  $D(x) = 2^{3x+6}+2$

    I.\
    ![An increasing graph starting in quadrant III with y-intercept at 1 and a horizontal asymptote at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/94edfb35-exercise5-1.png)

    II.\
    ![A decreasing graph starting in quadrant II with y-intercept at 1 and a horizontal asymptote at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/1aaff8eb-exercise5-2.png)

    III.\
    ![A decreasing graph with y-intercept just above 2, no x-intercept, and a horizontal asymptote at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/d82d2dd9-exercise5-3.png)

    IV.\
    ![An increasing graph starting in quadrant II with no x-intercept, and a horizontal asymptote at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/f06a4af0-exercise5-4.png)

6.  A mapping defined by $(x, y) \to \left(-x+3, \frac{1}{2}y - 2\right)$ is applied to each point $(x, y)$ on the graph of the function $y = 4^x$ to obtain the graph of $y = f(x)$.

    <!-- -->

    a.  Sketch the graph of $y=f(x)$ and identify its domain and range.
    b.  State the equation of $y=f(x)$.
    c.  What mapping must be applied to the points on $y=2^x$ to obtain the same graph as $y=f(x)$?

7.  <!-- -->

    a.  Copy and complete the following finite differences table for each of $f(x) = 2x$, $g(x) = x^2$, and $h(x) = 2^x$.

        |   |   |   |
        | --- | --- | --- |
        | $x$ | $f(x) = 2x$ | $1^{st}$ Differences $\Delta{y}$ |
        | $-3$ |   |   |
        | $-2$ |   |   |
        | $-1$ |   |   |
        | $0$ |   |   |
        | $1$ |   |   |
        | $2$ |   |   |
        | $3$ |   |   |

        |   |   |   |   |
        | --- | --- | --- | --- |
        | $x$ | $g(x) = x^2$ | $1^{st}$ Differences $\Delta{y}$ | $2^{nd}$ Differences $\Delta^2{y}$ |
        | $-3$ |   |   |   |
        | $-2$ |   |   |   |
        | $-1$ |   |   |   |
        | $0$ |   |   |   |
        | $1$ |   |   |   |
        | $2$ |   |   |   |
        | $3$ |   |   |   |

        |   |   |   |   |
        | --- | --- | --- | --- |
        | $x$ | $h(x) = 2^x$ | $1^{st}$ Differences $\Delta{y}$ | $2^{nd}$ Differences $\Delta^2{y}$ |
        | $-3$ |   |   |   |
        | $-2$ |   |   |   |
        | $-1$ |   |   |   |
        | $0$ |   |   |   |
        | $1$ |   |   |   |
        | $2$ |   |   |   |
        | $3$ |   |   |   |

    b.  How do the finite differences of the exponential function, $h(x)=2^x$, compare to the finite differences of the linear and quadratic functions, $f(x)=2x$ and $g(x)=x^2$?

    c.  Calculate the first and second differences of the function $p(x)=2\left(3^x\right)$. How do the finite differences of this function compare to the finite differences of $h(x)=2^x$.

8.  <!-- -->

    a.  The graph of an exponential function of the form $y=a\left(c^{x}\right)$ has a $y$-intercept of $-3$ and passes through the point $\left(-1, -\frac{15}{2} \right)$. Determine the equation of the function.
    b.  The graph of an exponential function of the form $y = a \left( 5^{bx} \right) + k$ passes through the points $\left(-1, -\frac{96}{25}\right)$, $\left(0, 0 \right)$ and $\left(1, 96 \right)$. Determine the equation of the function.

9.  The graph of the function $y=f(x)$ can be obtained by applying a vertical stretch about the $x$-axis to the graph of $y=2^x$. Determine the stretch factor needed.

    <!-- -->

    a.  $y=\frac{64}{3}\left(\frac{1}{16}\right)^{-\frac{1}{4}x+2}$
    b.  $y=\frac{6}{5}(256)^{\frac{1}{8}x-\frac{1}{4}}$

10. <!-- -->

    a.  Create a table of values for $x\in\left\{-2,-1,-\frac{1}{2},0,\frac{1}{2},1, 2\right\}$ for the function $y=2^{x^2}$.
    b.  Sketch a graph of the function $f(x)=2^{x^2}$.
    c.  State the domain and range of $f(x)=2^{x^2}$.
    d.  Using your knowledge of transformations graph the function $y=3\left(2^{(x-1)^2}\right)-1$. Verify your graph using graphing technology.
    e.  Graph the function $y=-2^{x^2+6x+9}+2$. Verify your graph using graphing technology.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $y =2^{x-3} + 1$; apply a horizontal translation right $3$ units and a vertical translation up $1$ unit to the graph of $y=2^x$.\
            ![The graph of y=2^(x-3)+1, an increasing function with horizontal asymptote at 1, y-intercept just above 1](../../../assets/cemc/advanced-functions-and-pre-calculus/b573b5d2-answer-solution2a.png)
        b.  $y = -2^{\frac{1}{2}x}+3$; apply a reflection in the $x$-axis, a horizontal stretch about the $y$-axis by a factor of $2$ then a vertical translation up $3$ units to the graph of $y=2^x$.\
            ![The graph of y=-2^(1/2x)+3, a decreasing function with horizontal asymptote at 3, y-intercept at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/5d4511a5-answer-solution2b.png)
        c.  $y=\frac{1}{3}\left(2^{-x-2}\right)=\frac{1}{3}\left(2^{-(x+2)}\right)$; apply a vertical stretch about the $x$-axis by a factor of $\frac{1}{3}$, a reflection in the $y$-axis followed by a horizontal translation left $2$ units to the graph of $y=2^x$.\
            ![The graph of y=(1/3)2^(-x-2), a decreasing function with horizontal asymptote at 0, y-intercept just above 0](../../../assets/cemc/advanced-functions-and-pre-calculus/77e25ad4-answer-solution2c.png)
        d.  $y=4^{\frac{1}{2}x}-3=\left(2^2\right)^{\frac{1}{2}x}-3=2^x-3$; apply a vertical translation down $3$ units to the graph of $y=2^x$.\
            ![The graph of y=2^(x)-3, an increasing function with horizontal asymptote at -3, y-intercept at -2](../../../assets/cemc/advanced-functions-and-pre-calculus/1d00fb3f-answer-solution2d.png)
        e.  $y=\left(\frac{1}{2}\right)^{-x+1}=\left(2^{-1}\right)^{-x+1}=2^{x-1}$; apply a horizontal translation right $1$ unit to the graph of $y=2^x$.\
            ![The graph of y=2^(x-1), an increasing function with horizontal asymptote at 0,y-intercept around 1/2](../../../assets/cemc/advanced-functions-and-pre-calculus/d9d2232a-answer-solution2e.png)
        f.  $y=\left(\frac{1}{16}\right)^{\frac{1}{2}x}-1=\left(2^{-4}\right)^{\frac{1}{2}x}-1= 2^{-2x}-1$; apply a refection in the $y$-axis, a horizontal stretch about the $y$-axis by a factor of $\frac{1}{2}$, and a vertical translation down $1$ unit to the graph of $y=2^x$.\
            ![The graph of y=2^(-2x), a decreasing function with horizontal asymptote at -1, y-intercept at 0](../../../assets/cemc/advanced-functions-and-pre-calculus/7846fcc5-answer-solution2f.png)

    3.  There is no solution provided for this question.

    4.  Comparing the function $y=-3\left(\frac{1}{2}\right)^{x-2}+1$ to the general equation $y=a\left(\frac{1}{2}\right)^{b(x-h)}+k$, we see that $a=-3$, $b=1$, $h=2$, and $k=1$.

        To obtain the graph of the function, apply the following transformations to the graph of $y=\left(\frac{1}{2}\right)^{x}$:

        <!-- -->

        -   A reflection in the $x$-axis $\left( a \lt 0 \right)$.
        -   A vertical stretch about the $x$-axis by a factor of $3$ $\left( \left\lvert a \right\rvert = 3 \right)$.
        -   A translation right $2$ units $\left( h=2 \right)$) and up $1$ unit $\left( k=1 \right)$.

        The domain is $\{x\in\mathbb{R}\}$, and the range is $\{y\in\mathbb{R} ~ \mid ~ y\lt 1\}$, giving the following graph.

        ![The graph of y=-3(1/2)^(x-2), an increasing function with x-intercept between 3 and 4](../../../assets/cemc/advanced-functions-and-pre-calculus/4a9db9b1-answer-solution4.png)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Domain: $\{ x \in \mathbb{R} \}$ Range: $\{ y\in\mathbb{R} ~ \mid ~ y\gt -2 \}$

            |   |   |   |
            | --- | --- | --- |
            | $x$ | $\left( x, 4^x \right)$ | $\left( -x + 3, \tfrac{1}{2}y - 2 \right)$ |
            | $-1$ | $\left( -1, \tfrac{1}{4} \right)$ | $\left( 4, -\frac{15}{8} \right)$ |
            | $0$ | $\left( 0, 1 \right)$ | $\left( 3, -\frac{3}{2} \right)$ |
            | $1$ | $\left( 1, 4 \right)$ | $\left( 2, 0 \right)$ |
            | $2$ | $\left( 2, 16 \right)$ | $\left( 1, 6 \right)$ |
            | $3$ | $\left( 3, 64 \right)$ | $\left( 0, 30 \right)$ |

            ![A decreasing function with x-intercept at 2, horizontal asymptote at -2](../../../assets/cemc/advanced-functions-and-pre-calculus/a520b2af-answer-solution6a.png)

        b.  Based on the mapping the following transformations have been applied to the function $f(x)=4^x$:

            <!-- -->

            -   A reflection in the $y$-axis and horizontal translation right $3$ units.
            -   A vertical stretch about the $x$-axis by a factor of $\frac{1}{2}$.
            -   A vertical translation down $2$ units.

            Therefore, the equation of the transformed function is $y=\frac{1}{2}\left(4^{-(x-3)}\right)-2$.

        c.  The equation of the function, $y=f(x)$, can be rewritten as an expression with a base of $2$.

            $$
            \begin{align*} f(x) &= \frac{1}{2} \left( 4^{-(x - 3)} \right) - 2 \\ &= 2^{-1} \left( 2^2 \right)^{-(x - 3)} - 2 \\ &= 2^{-2x + 6 - 1} - 2 \\ &= 2^{-2x + 5} - 2 \\ &= 2^{-2\left( x - \tfrac{5}{2} \right)} - 2 \end{align*}
            $$

            Thus, the mapping $(x,y)\to(-\frac{1}{2}x+\frac{5}{2}, y-2)$ applied to the points on $y=2^x$ would result in the same graph as $y=f(x)$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  If the $y$-intercept of the function is $-3$ then $-3=a\left(c^{0}\right)$. Thus, $a = -3$.

            Substituting $\left(-1, -\frac{15}{2}\right)$ into $y=-3\left(c^{x}\right)$ we have

            $$
            \begin{align*} -\frac{15}{2} &= -3\left(c^{-1}\right) \\ -\frac{15}{2} &= -\frac{3}{c} \end{align*}
            $$

            so $c=\frac{2}{5}$. Therefore, $y=-3\left(\frac{2}{5}\right)^{x}$.

        b.  Since the function passes through $\left(-1, -\frac{96}{25}\right)$, $\left(0, 0\right)$, and $\left(1, 96\right)$ we have

            $$
            \begin{align*} -\frac{96}{25} & = a\left(5^{b(-1)}\right)+k \\ 0&=a\left(5^{b(0)}\right)+k \\ 96&=a\left(5^{b(1)}\right)+k \end{align*}
            $$

            These equations can be simplified to

            $$
            \begin{align} -\frac{96}{25} & = a\left(5^{-b}\right)+k \\ k = -a \\ 96 = a\left(5^{b}\right)+k \tag{3} \end{align}
            $$

            Substituting $(2)$, $k=-a$, into $(1)$ and $(3)$

            $$
            \begin{align} -\frac{96}{25}&=a\left(5^{-b}\right)-a \tag{4} \\ 96 &= a\left(5^{b}\right)-a \tag{5} \end{align}
            $$

            Rearranging $(5)$, $5^b = \dfrac{96+a}{a}$ and substituting this expression into $(4)$

            $$
            \begin{align*} -\frac{96}{25} &= a\left(\frac{96+a}{a}\right)^{-1}-a \\ -\frac{96}{25} &= \dfrac{a^2}{96+a}-a \\ -96(96+a) &= 25a^2-25a(96+a) \\ -9216-96a &= 25a^2-2400a-25a^2 \\ 2304a &= 9216 \\ a &=4 \end{align*}
            $$

            so $k=-4$.

            Substituting $a=4$ into $5^b=\dfrac{96+a}{a}$,

            $$
            \begin{align*} 5^b &= \frac{96+4}{4} \\ 5^b &= 25 \end{align*}
            $$

            so $b=2$.

            Therefore the equation of the function is $y=4\left(5^{2x}\right)-4$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  &nbsp;

            |   |   |
            | --- | --- |
            | $x$ | $y = 2^{x^2}$ |
            | $-2$ | $16$ |
            | $-1$ | $2$ |
            | $-\tfrac{1}{2}$ | $1.1892$ |
            | $0$ | $1$ |
            | $\tfrac{3}{2}$ | $1.1892$ |
            | $1$ | $2$ |
            | $2$ | $16$ |

        b.  ![The graph of 2^(x^2). Shaped like a skinny parabola with vertex at (0,1)](../../../assets/cemc/advanced-functions-and-pre-calculus/5e8b7331-answer-solution10b.png)

        c.  Domain: $\{x\in\mathbb{R}\}$, range: $\{y\in\mathbb{R} ~ \mid ~ y\geq1\}$

        d.  The function, $y=3\left(2^{(x-1)^2}\right)-1$, is given by $y=3f(x-1)-1$ where $f(x)=2^{x^2}$. To obtain the graph of the function apply the following transformations to $f(x)=2^{x^2}$:

            <!-- -->

            -   A vertical stretch about the $x$-axis by a factor of $3$.
            -   A translation right $1$ unit and down $1$ unit.

            ![The graph of y=3(2^(x-1)^2). Shaped similarly to a parabola with vertex at (1,2)](../../../assets/cemc/advanced-functions-and-pre-calculus/7a2fb659-answer-solution10d.png)

        e.  $y=-2^{x^2+6x+9}+2=-2^{(x+3)^2}+2$. The graph of this function can be obtained by apply the following transformations to $f(x)=2^{x^2}$:

            <!-- -->

            -   A reflection in the $x$-axis.
            -   A translation left $3$ units and up $1$ unit.

            ![The graph of y=2^(x^2+6x+9)+2. Shaped similarly to a parabola facing down with vertex at (-3,1)](../../../assets/cemc/advanced-functions-and-pre-calculus/ac2a8bcb-answer-solution10e.png)

??? success "Answers"

    1.  <!-- -->

        a.  ![The graphs of A(x)=3^x, B(x)=(1/3)^x, C(x)=(2/3)^x, and D(x)=(3/2)^x](../../../assets/cemc/advanced-functions-and-pre-calculus/f0d0be9b-answer1a.png)

        b.  All four functions have a domain $\{x \mid x\in\mathbb{R}\}$, a range $\{y \mid y \gt 0, y\in\mathbb{R}\}$, a $y$-intercept at $(0,1)$, and a horizontal asymptote of $y=0$. Since $A(x)$ and $D(x)$ have bases which are greater than $1$, they are increasing functions. Since $B(x)$ and $C(x)$ have bases which are less than $1$, they are decreasing functions.

        c.  Since $1 \lt \frac{3}{2} \lt \frac{5}{3} \lt 3$, the function $f(x) = \left( \frac{5}{3}\right)^x$ is an increasing function that will lie between $D(x)=\left(\frac{3}{2}\right)^x$ and $A(x)=3^x$, intersecting all four functions at $(0,1)$.

            Since $\frac{1}{3}\lt\frac{2}{3}\lt\frac{4}{5} \lt 1$, the function $g(x)=\left(\frac{4}{5}\right)^x$ is a decreasing function that will lie below the graph of the function $C(x)=\left(\frac{2}{3}\right)^x$ when $x \lt 0$ and above the graph of $C(x)=\left(\frac{2}{3}\right)^x$ when $x \gt 0$. It intersects all four functions at $(0,1)$.

            ![The graphs of A(x)=3^x, B(x)=(1/3)^x, C(x)=(2/3)^x, D(x)=(3/2)^x, f(x)=(5/3)^x, and g(x)=(4/5)^x](../../../assets/cemc/advanced-functions-and-pre-calculus/e754811c-answer1c.png)

    2.  <!-- -->

        a.  $y=2^{x-3} +1$; a horizontal translation right $3$ units, a vertical translation up $1$ unit ![The graph of y=2^(x-3)+1, an increasing function with horizontal asymptote at 1, y-intercept just above 1](../../../assets/cemc/advanced-functions-and-pre-calculus/b573b5d2-answer-solution2a.png)
        b.  $y=-2^{\frac{1}{2}x}+3$; a reflection in the $x$-axis, a horizontal stretch about the $y$-axis by a factor of $2$, a vertical translation up $3$ units\
            ![The graph of y=-2^(1/2x)+3, a decreasing function with horizontal asymptote at 3, y-intercept at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/5d4511a5-answer-solution2b.png)
        c.  $y=\frac{1}{3}\left(2^{-x-2}\right)$ or $y=\frac{1}{3}\left(2^{-(x+2)}\right)$; a vertical stretch about the $x$-axis by a factor of $\frac{1}{3}$, a reflection in the $y$-axis, a horizontal translation left 2 units\
            ![The graph of y=(1/3)2^(-x-2), a decreasing function with horizontal asymptote at 0, y-intercept just above 0](../../../assets/cemc/advanced-functions-and-pre-calculus/77e25ad4-answer-solution2c.png)
        d.  $y=4^{\frac{1}{2}x}-3$ or $y=2^x-3$; a vertical translation down $3$ units ![The graph of y=2^(x)-3, an increasing function with horizontal asymptote at -3, y-intercept at -2](../../../assets/cemc/advanced-functions-and-pre-calculus/1d00fb3f-answer-solution2d.png)
        e.  $y=\left(\frac{1}{2}\right)^{-x+1}$ or $y=2^{x-1}$; a horizontal translation right $1$ unit\
            ![The graph of y=2^(x-1), an increasing function with horizontal asymptote at 0,y-intercept around 1/2](../../../assets/cemc/advanced-functions-and-pre-calculus/d9d2232a-answer-solution2e.png)
        f.  $y=\left(\frac{1}{16}\right)^{\frac{1}{2}x}-1$ or $y= 2^{-2x}-1$; a refection in the $y$-axis, a horizontal stretch about the $y$-axis by a factor of $\frac{1}{2}$, a vertical translation down $1$ unit\
            ![The graph of y=2^(-2x), a decreasing function with horizontal asymptote at -1, y-intercept at 0](../../../assets/cemc/advanced-functions-and-pre-calculus/7846fcc5-answer-solution2f.png)

    3.  <!-- -->

        a.  $y=2(5)^{x+4}$
        b.  $y=-5^{\frac{1}{2}x}-3$
        c.  $y=5^{-3(x-2)}$
        d.  $y=\frac{1}{2}(5)^{-(x+1)}-8$

    4.  Domain: $\{x \in \mathbb{R}\}$, range: $\{y\in\mathbb{R} \mid y\lt 1\}$, horizontal asymptote: $y=1$ ![The graph of y=-3(1/2)^(x-2), an increasing function with x-intercept between 3 and 4](../../../assets/cemc/advanced-functions-and-pre-calculus/4a9db9b1-answer-solution4.png)

    5.  <!-- -->

        a.  III
        b.  I
        c.  II
        d.  IV

    6.  <!-- -->

        a.  Domain: $\{x\in\mathbb{R}\}$, range: $\{y\in\mathbb{R} \mid y\gt -2\}$ ![A decreasing function with x-intercept at 2, horizontal asymptote at -2](../../../assets/cemc/advanced-functions-and-pre-calculus/a520b2af-answer-solution6a.png)
        b.  $f(x) = \frac{1}{2}\left( 4^{-(x-3)} \right) - 2$
        c.  Answers may vary. $(x, y) \to \left( -\frac{1}{2}x + \frac{5}{2}, y-2 \right)$

    7.  <!-- -->

        a.  &nbsp;

            |   |   |   |
            | --- | --- | --- |
            | $x$ | $f(x) = 2x$ | $1^{st}$ Differences $\Delta{y}$ |
            | $-3$ | $-6$ | $2$ |
            | $-2$ | $-4$ | $2$ |
            | $-1$ | $-2$ | $2$ |
            | $0$ | $0$ | $2$ |
            | $1$ | $2$ | $2$ |
            | $2$ | $4$ | $2$ |
            | $3$ | $6$ |   |

            |   |   |   |   |
            | --- | --- | --- | --- |
            | $x$ | $g(x) = x^2$ | $1^{st}$ Differences $\Delta{y}$ | $2^{nd}$ Differences $\Delta^2{y}$ |
            | $-3$ | $9$ | $-5$ | $2$ |
            | $-2$ | $4$ | $-3$ | $2$ |
            | $-1$ | $1$ | $-1$ | $2$ |
            | $0$ | $0$ | $1$ | $2$ |
            | $1$ | $1$ | $3$ | $2$ |
            | $2$ | $4$ | $5$ |   |
            | $3$ | $9$ |   |   |

            |   |   |   |   |
            | --- | --- | --- | --- |
            | $x$ | $h(x) = 2^x$ | $1^{st}$ Differences $\Delta{y}$ | $2^{nd}$ Differences $\Delta^2{y}$ |
            | $-3$ | $\frac{1}{8}$ | $\frac{1}{8}$ | $\frac{1}{8}$ |
            | $-2$ | $\frac{1}{4}$ | $\frac{1}{4}$ | $\frac{1}{4}$ |
            | $-1$ | $\frac{1}{2}$ | $\frac{1}{2}$ | $\frac{1}{2}$ |
            | $0$ | $1$ | $1$ | $1$ |
            | $1$ | $2$ | $2$ | $2$ |
            | $2$ | $4$ | $4$ |   |
            | $3$ | $8$ |   |   |

        b.  The first differences of a linear function are constant. The second differences of a quadratic function are constant. From examining the first and second differences of the exponential function we can predict that the $n^{th}$ finite differences of the exponential function will never be constant. The first and second differences of the exponential function form a pattern the same as that of the $y$-values of the function. Each successive value, in the first and second differences (as well as the $y$-values), is $2$ times the previous value. Note the value of the base of the exponential function is $2$.

        c.  &nbsp;

            |   |   |   |   |
            | --- | --- | --- | --- |
            | $x$ | $h(x) = 2 (3^x)$ | $1^{st}$ Differences $\Delta{y}$ | $2^{nd}$ Differences $\Delta^2{y}$ |
            | $-3$ | $\frac{2}{27}$ | $\frac{4}{27}$ | $\frac{8}{27}$ |
            | $-2$ | $\frac{2}{9}$ | $\frac{4}{9}$ | $\frac{8}{9}$ |
            | $-1$ | $\frac{2}{3}$ | $\frac{4}{3}$ | $\frac{8}{3}$ |
            | $0$ | $2$ | $4$ | $8$ |
            | $1$ | $6$ | $12$ | $24$ |
            | $2$ | $18$ | $36$ |   |
            | $3$ | $54$ |   |   |

            The first and second differences of both functions are not constant. Each successive value, in the first and second differences (as well as the $y$-values), is a constant multiple of the the previous value. For $h(x)=2^x$, each value in the $1^{st}$ and $2^{nd}$ differences is $2$ times the previous value. For $p(x)=2\left(3^x\right)$, each value is $3$ times the previous term.

    8.  <!-- -->

        a.  $y=-3\left(\frac{2}{5}\right)^{x}$
        b.  $y=4\left(5^{2x}\right)-4$

    9.  <!-- -->

        a.  Vertical stretch by a factor of $\frac{1}{12}$
        b.  Vertical stretch by a factor of $\frac{3}{10}$

    10. <!-- -->

        a.  &nbsp;

            |   |   |
            | --- | --- |
            | $x$ | $y = 2^{x^2}$ |
            | $-2$ | $16$ |
            | $-1$ | $2$ |
            | $-\tfrac{1}{2}$ | $1.1892$ |
            | $0$ | $1$ |
            | $\tfrac{3}{2}$ | $1.1892$ |
            | $1$ | $2$ |
            | $2$ | $16$ |

        b.  ![The graph of 2^(x^2). Shaped like a skinny parabola with vertex at (0,1)](../../../assets/cemc/advanced-functions-and-pre-calculus/5e8b7331-answer-solution10b.png)

        c.  Domain: $\{x\in\mathbb{R}\}$, range: $\{y\in\mathbb{R}|y\geq1\}$

        d.  ![The graph of y=3(2^(x-1)^2). Shaped similarly to a parabola with vertex at (1,2)](../../../assets/cemc/advanced-functions-and-pre-calculus/7a2fb659-answer-solution10d.png)

        e.  ![The graph of y=2^(x^2+6x+9)+2. Shaped similarly to a parabola facing down with vertex at (-3,1)](../../../assets/cemc/advanced-functions-and-pre-calculus/ac2a8bcb-answer-solution10e.png)
