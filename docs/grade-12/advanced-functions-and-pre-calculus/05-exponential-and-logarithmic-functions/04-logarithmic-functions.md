---
title: "Logarithmic Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/35/assignments/208"
course: "Advanced Functions and Pre-Calculus"
---

# Logarithmic Functions

## Lesson Part 1

### Introduction

Logarithms were first introduced by John Napier in the $17^{\textrm{th}}$ century for the purpose of simplifying calculations.

This was accomplished with the development of logarithmic tables and, soon after, with logarithmic scales on a slide rule.

With the introduction of the scientific calculator in the mid-1970s, this application of logarithms for computations became somewhat obsolete; however, logarithms are still used today in many areas such as

<!-- -->

-   scientific formulas and scales (the pH scale in chemistry and the Richter scale for measuring and comparing the intensity of earthquakes),
-   astronomy (order of magnitude calculations comparing relative size of massive bodies),
-   modelling and solving problems involving exponential growth and decay, and
-   many areas of calculus.

We will begin our study of logarithms by introducing and exploring the logarithmic function.

The logarithmic function is simply the inverse of the exponential function.

Consider the exponential function,

$$
y = c^x, c \gt 0, c \neq 1
$$

To obtain the inverse of this function, we interchange the $x$ and $y$-coordinates.

$$
x = c^y
$$

The next step is usually to solve for $y$ to express the function in a standard form. This will require the use of logarithms. A logarithm will reverse or undo the operation of exponentiation. We will discuss this in more detail later in this module.

$$
y = log_c(x), c \gt 0, c \neq 1
$$

Since $c \gt 0$, $c \neq 1$ for the exponential function, the same condition applies to $c$ for this logarithmic form of the equation.

If $f(x) = c^x,~ c \gt 0,~ c \neq 1$,\
then $f^{-1}(x) = \log_{c}(x), ~c \gt 0, ~c \neq 1$.

### What Is a Logarithm?

Before we study the graph of a logarithmic function, we must first understand what a logarithm is. The logarithmic equation $y = \log_{c}(x)$ is just the exponential equation in a different form.

That is,

$$
y = \log_{c}(x) \quad \Leftrightarrow \quad x = c^y~\text{where}~c \gt 0, ~c \neq 1
$$

**Equivalent Forms**

Using these equivalent forms, we can then convert the following exponential statements,

$$
\begin{align*} 125 = 5^3 \quad &\Leftrightarrow \quad \log_{5}(125) = 3 \\ \frac{1}{36} = 6^{-2} \quad &\Leftrightarrow \quad \log_{6}\left(\frac{1}{36}\right) = -2 \end{align*}
$$

We can also start with the logarithmic form and convert to exponential form.

$$
\log_{4}(32) = \frac{5}{2} \quad \Leftrightarrow \quad 32 = 4^{\frac{5}{2}}
$$

In general, let's consider

$$
\log_{\textcolor{BrickRed}{c}}{(\textcolor{NavyBlue}{m})} = \textcolor{Mulberry}{n}
$$

The base of the logarithm is $\textcolor{BrickRed}{c}$.

The value of the logarithm, $\textcolor{Mulberry}{n}$, is the exponent to which the base, $\textcolor{BrickRed}{c}$, must be raised to yield the value of $\textcolor{NavyBlue}{m}$.

Thus, $\textcolor{NavyBlue}{m} = \textcolor{BrickRed}{c}^{\textcolor{Mulberry}{n}}$, so $\textcolor{NavyBlue}{m}$ is the value of the power. $\textcolor{NavyBlue}{m}$ is also referred to as the argument of the logarithm.

## Lesson Part 2

### Examples

Think of a logarithm as an exponent. Let's apply this knowledge to evaluate some logarithms.

#### Example 1

Evaluate $\log_{3}(81)$.

??? success "Solution"

    Here $3$ is the base, and $81$ is the value of the power, or the argument, and we must determine the exponent.

    We ask: “$3$ raised to what exponent will produce $81$?”

    $$
    \begin{align*} 3^{?} &= 81 \\ 3^4 &= 81 \end{align*}
    $$

    Thus, $\log_{3}(81) = 4$.

#### Example 2

Evaluate $\log_{25}(5)$.

??? success "Solution"

    Here we ask: “$25$ raised to what exponent will produce $5$?”

    $$
    \begin{align*} 25^{?} &=5 \\ \sqrt{25} &= 5 \\ 25^{\frac{1}{2}} &= 5 \end{align*}
    $$

    Thus, $\log_{25}(5) = \dfrac{1}{2}$.

#### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 3

Evaluate $\log_{4}(8\sqrt{2})$.

??? success "Solution"

    For more complicated logarithmic expressions, we may wish to set the logarithm equal to a variable, say $n$, express the statement in exponential form, and solve the equivalent exponential equation.

    Let $\log_{4}(8\sqrt{2}) = n$.

    Then,

    $$
    4^n = 8 \sqrt{2}
    $$

    Here the base numbers, $4$, $8$, and $\sqrt2$, can be expressed as powers of $2$.

    $$
    (2^2)^n = 2^3\left(2^{\frac{1}{2}}\right)
    $$

    Using exponent laws, we can simplify to a single power of $2$ on each side of the equation.

    $$
    \begin{align*} 2^{2n} &= 2^{3 + \frac{1}{2}} \\ 2^{2n} &= 2^{\frac{7}{2}} \end{align*}
    $$

    Two powers of $2$ are equal when their exponents are equal. Thus,

    $$
    \begin{align*} 2n &= \dfrac{7}{2} \\ n &= \dfrac{7}{4} \end{align*}
    $$

    Therefore,

    $$
    \log_{4}\left(8\sqrt{2}\right) = \dfrac{7}{4}
    $$

#### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Exponential and Logarithmic Functions

Let's now examine the behaviour of the graphs of logarithmic functions.

Consider the graph of $y = \log_{2}(x)$.

We will use the fact that this logarithmic function is the inverse of the exponential function $y = 2^x$.

#### Exponential Function

We begin with the function $f(x) = 2^{x}$.

$y= 2^x$ has domain $\{x \mid x \in \mathbb{R} \}$.

From a table of values, we can produce the graph of the function, one that we are already familiar with.

|   |   |   |
| --- | --- | --- |
| $x$ | $y = 2^x$ | $(x, y)$ |
| $-3$ | $\frac{1}{8}$ | $\left(-3, \frac{1}{8}\right)$ |
| $-2$ | $\frac{1}{4}$ | $\left(-2, \frac{1}{4}\right)$ |
| $-1$ | $\frac{1}{2}$ | $\left(-1, \frac{1}{2}\right)$ |
| $0$ | $1$ | $(0, 1)$ |
| $1$ | $2$ | $(1, 2)$ |
| $2$ | $4$ | $(2, 4)$ |
| $3$ | $8$ | $(3, 8)$ |
| $4$ | $16$ | $(4, 16)$ |

![The graph of y equals 2 to the exponent x produced using a table of values.](../../../assets/cemc/advanced-functions-and-pre-calculus/fe01bc9b-graph1_1.png)

The inverse of $y=2^x$ is given by $x=2^y$, obtained by interchanging the variables, $x$ and $y$.

Expressing $x=2^y$ in logarithmic form, we have $y=\log_{2} (x)$.

One way to graph $y = \log_{2}(x)$ is to interchange the $x$ and $y$ coordinates of each point on $y = 2^x$ to obtain a corresponding point on its inverse.

<table> <tbody> <tr> <th>&#92;&#91;&#92;begin{gather&#42;} y = 2^x &#92;&#92; (x, y) &#92;end{gather&#42;}&#92;&#93;</th> <th>&#92;&#91;&#92;begin{gather&#42;} y = &#92;log&#95;{2}(x) &#92;&#92; (x, y) &#92;end{gather&#42;}&#92;&#93;</th> </tr> <tr> <td>&#92;(&#92;left(-3, &#92;frac{1}{8}&#92;right)&#92;)</td> <td>&#92;(&#92;left(&#92;frac{1}{8}, -3&#92;right)&#92;)</td> </tr> <tr> <td>&#92;(&#92;left(-2, &#92;frac{1}{4}&#92;right)&#92;)</td> <td>&#92;(&#92;left(&#92;frac{1}{4}, -2&#92;right)&#92;)</td> </tr> <tr> <td>&#92;(&#92;left(-1, &#92;frac{1}{2}&#92;right)&#92;)</td> <td>&#92;(&#92;left(&#92;frac{1}{2}, -1&#92;right)&#92;)</td> </tr> <tr> <td>&#92;((0, 1)&#92;)</td> <td>&#92;((1, 0)&#92;)</td> </tr> <tr> <td>&#92;((1, 2)&#92;)</td> <td>&#92;((2, 1)&#92;)</td> </tr> <tr> <td>&#92;((2, 4)&#92;)</td> <td>&#92;((4, 2)&#92;)</td> </tr> <tr> <td>&#92;((3, 8)&#92;)</td> <td>&#92;((8, 3)&#92;)</td> </tr> <tr> <td>&#92;((4, 16)&#92;)</td> <td>&#92;((16, 4)&#92;)</td> </tr> </tbody> </table>

![](../../../assets/cemc/advanced-functions-and-pre-calculus/5b890dbd-graph1_2.png)

We now plot these points to obtain the graph of $y=\log_{2} x$.

![The graph of y equals 2 to the exponent x, and its inverse function y equals log base 2 of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/4b695763-graph1_3.png)

The coordinates of these points support our understanding of logarithms.

Using the point $\left (\frac{1}{8},-3 \right )$, we have $\log_{2} \left (\frac{1}{8}\right ) = -3$, which follows from $2^{-3}=\frac{1}{8}$.

The graph of the inverse of a function is the reflection of the original function in the line $y = x$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/548eae66-graph1_4.png)

Note that not all functions have an inverse function.

In this case, however, $y = \log_{2}(x)$ is a function since each value of $x$ in its domain produces exactly one value for $y$ (that is, its graph passes the vertical line test).

Thus, using function notation,

$$
f^{-1} (x)=\log_{2} (x)
$$

The graph of $y=2^x$ has a horizontal asymptote of $y=0$, the $x$-axis.\
The graph of $y = \log_{2}(x)$ has a vertical asymptote of $x = 0$, the $y$-axis.

The domain of the exponential function is the range of the logarithmic function, the set of all real numbers. The range of the exponential function is the domain of the logarithmic function, the set of all real values greater than $0$.

|   | Domain | Range |
| --- | --- | --- |
| $y = 2^x$ | $\{x \mid x \in \mathbb{R} \}$ | $\{ y \mid y \gt 0, ~y \in \mathbb{R} \}$ |
| $y = \log_{2}(x)$ | $\{ x \mid x \gt 0,~ x \in \mathbb{R} \}$ | $\{ y \mid y \in \mathbb{R} \}$ |

The graphs of both functions, $y = 2^x$ and $y = \log_{2}(x)$, are increasing.

Create the graph of $y = \log_{\frac{1}{2}}(x)$ using the graph of $y = \left(\frac{1}{2}\right)^x$. Compare the features of the two graphs.

Determine points on $y = \left(\frac{1}{2} \right)^x$ and then plot them on the graph.

<table> <tbody> <tr> <td>&#92;&#91;&#92;begin{gather&#42;}y = &#92;left(&#92;tfrac{1}{2} &#92;right)^x &#92;&#92; (x, y) &#92;end{gather&#42;}&#92;&#93;</td> <td>&#92;&#91;&#92;begin{gather&#42;}y = &#92;log&#95;{&#92;frac{1}{2}}(x) &#92;&#92; (x, y) &#92;end{gather&#42;}&#92;&#93;</td> </tr> <tr> <td>&#92;((-3, 8)&#92;)</td> <td> </td> </tr> <tr> <td>&#92;((-2, 4)&#92;)</td> <td> </td> </tr> <tr> <td>&#92;((-1, 2)&#92;)</td> <td> </td> </tr> <tr> <td>&#92;((0, 1)&#92;)</td> <td> </td> </tr> <tr> <td>&#92;(&#92;left(1, &#92;frac{1}{2}&#92;right)&#92;)</td> <td> </td> </tr> <tr> <td>&#92;(&#92;left(2, &#92;frac{1}{4}&#92;right)&#92;)</td> <td> </td> </tr> <tr> <td>&#92;(&#92;left(3, &#92;frac{1}{8}&#92;right)&#92;)</td> <td> </td> </tr> <tr> <td>&#92;(&#92;left(4, &#92;frac{1}{16}&#92;right)&#92;)</td> <td> </td> </tr> </tbody> </table>

![The graph of the function y equals one half to the exponent 2 created using the table of values.](../../../assets/cemc/advanced-functions-and-pre-calculus/5cc51cf5-graph2_1.png)

Interchange the coordinates of the points on $y = \left(\frac{1}{2} \right)^x$ to obtain the corresponding points on $y = \log_{\frac{1}{2}}(x)$.

Plot the corresponding points to obtain the graph of $y = \log_{\frac{1}{2}}(x)$.

|   |   |
| --- | --- |
| $\begin{gathered}y = \left(\tfrac{1}{2} \right)^x \\ (x, y) \end{gathered}$ | $\begin{gathered}y = \log_{\frac{1}{2}}(x) \\ (x, y) \end{gathered}$ |
| $(-3, 8)$ | $(8, -3)$ |
| $(-2, 4)$ | $(4, -2)$ |
| $(-1, 2)$ | $(2, -1)$ |
| $(0, 1)$ | $(1, 0)$ |
| $\left(1, \frac{1}{2}\right)$ | $\left(\frac{1}{2}, 1\right)$ |
| $\left(2, \frac{1}{4}\right)$ | $\left(\frac{1}{4}, 2\right)$ |
| $\left(3, \frac{1}{8}\right)$ | $\left(\frac{1}{8}, 3\right)$ |
| $\left(4, \frac{1}{16}\right)$ | $\left(\frac{1}{16}, 4\right)$ |

![The function y equals one half to the exponent x becomes its inverse, the function y equals log base one half of x, when the x and y values of each point are exchanged.](../../../assets/cemc/advanced-functions-and-pre-calculus/f1b75511-graph2_4.png)

The graph of $y = \log_{\frac{1}{2}}(x)$ is the reflection of the graph of $y = \left(\frac{1}{2}\right)^x$ in the line $y = x$.

$y = \log_{\frac{1}{2}}(x)$ has a vertical asymptote of $x = 0$.

$y = \left(\frac{1}{2}\right)^x$ has a horizontal asymptote of $y = 0$.

In this case, both $y = \left( \frac{1}{2} \right)^x$ and $y = \log_{\frac{1}{2}}(x)$ are decreasing functions.

The domain and range of the logarithmic function, base $\frac{1}{2}$, is the same as the domain and range of the logarithmic function, base $2$, the domain being the set of all real values greater than $0$ and the range the set of all real values.

|   |   |   |
| --- | --- | --- |
| Function | Domain | Range |
| $y = \left(\frac{1}{2} \right)^x$ | $\{x \mid x \in \mathbb{R} \}$ | $\{ y \mid y \gt 0, \ y \in \mathbb{R} \}$ |
| $y = \log_{\frac{1}{2}}(x)$ | $\{ x \mid x \gt 0, \ x \in \mathbb{R} \}$ | $\{ y \mid y \in \mathbb{R} \}$ |

How does the graph of $y = \log_{\frac{1}{2}}(x)$ compare to the graph of $y = \log_{2}(x)$?

![The graph of the functions y equals log base 2 of x and y equals log base one half of x are reflections of each other in the x-axis.](../../../assets/cemc/advanced-functions-and-pre-calculus/c3fa538f-graph3.png)

Placing the graph of each function on the same set of axes, we see $y = \log_{\frac{1}{2}}(x)$ is a reflection of $y = \log_{2}(x)$ in the $x$-axis.

Using our understanding of transformations, we can say

$$
\log_{\frac{1}{2}}(x) = -\log_{2}(x)
$$

We will prove this algebraically, in the next module, after studying the laws of logarithms.

![The graph of the functions y equals one half to the exponent x and y equals 2 to the exponent x are reflections of each other in the y-axis](../../../assets/cemc/advanced-functions-and-pre-calculus/83e42513-graph3b.png)

Recall that the graphs of corresponding exponential function, $y = 2^x$ and $y = \left(\frac{1}{2}\right)^x$, studied earlier in this unit, are reflections of each other in the $y$-axis.

That is,

$$
2^x = \left(\frac{1}{2}\right)^{-x}
$$

This is easily proven using the exponent laws:

$$
\left(\frac{1}{2}\right)^{-x} = \left[ \left(\frac{1}{2} \right)^{-1} \right]^x = 2^x
$$

We have explored the behaviour of a logarithmic function base $2$ and base $\frac{1}{2}$. Use the first investigation provided in this module to investigate the behaviour of the logarithmic function as the value of the base changes.

## Investigation 1

See Investigation 1 in the side navigation.

## Lesson Part 4

Let's summarize our observations.

### General Observations

![The graph of y equals log base 2 of x and y equals log base one half of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/c3fa538f-graph3.png)

The graphs of logarithmic functions of the form $y = \log_{c}(x), ~c \gt 0, ~c \neq 1$, have

<!-- -->

-   domain $\{x \mid x \gt 0,~x \in \mathbb{R} \}$ and range $\{y \mid y \in \mathbb{R} \}$,
-   an $x$-intercept at $(1, 0)$ and no $y$-intercept, and
-   a vertical asymptote of $x = 0$ (the $y$-axis).

The graph of a logarithmic function where $c \gt 1$ is always increasing. The greater the value of the base, $c$, the slower the curve increases as $x$ increases.

![The graph of 3 increasing logarithmic functions with bases 3 over 2, 2, and 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/a0ebb14c-increasing.png)

The graph of a logarithmic function where $0 \lt c \lt1$ is always decreasing. The smaller the value of the base, $c,$ the slower the curve decreases as $x$ increases.

![The graph of 3 decreasing logarithmic functions with bases one third, one half, and two thirds.](../../../assets/cemc/advanced-functions-and-pre-calculus/5f08b8b4-decreasing.png)

### Check Your Understanding D

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Transformations of Logarithmic Functions

Now that we are familiar with the behaviour and shape of basic logarithmic functions, let's take a look at transformations of these functions.

The effect of each parameter $\textcolor{BrickRed}{a}$, $\textcolor{NavyBlue}{b}$, $\textcolor{Mulberry}{h}$, and $\textcolor{Violet}{k}$ in the equation $y = \textcolor{BrickRed}{a}\log_{c}(\textcolor{NavyBlue}{b}(x - \textcolor{Mulberry}{h})) + \textcolor{Violet}{k}$ in transforming $y = \log_c(x)$ is the same as the effect each has on other functions studied previously.

A summary of the effects is outlined here for your review.

The parameters $\textcolor{BrickRed}{a}$, $\textcolor{NavyBlue}{b}$, $\textcolor{Mulberry}{h}$, and $\textcolor{Violet}{k}$ in the equation $y = \textcolor{BrickRed}{a}\log_{c}(\textcolor{NavyBlue}{b}(x - \textcolor{Mulberry}{h})) + \textcolor{Violet}{k}$ correspond to the following transformations:

<!-- -->

-   If $\textcolor{BrickRed}{a} \lt 0, ~y = \log_{c}(x)$ is reflected in the $x$-axis.
-   $y = \log_{c}(x)$ is stretched vertically about the $x$-axis by a factor of $\lvert \textcolor{BrickRed}{a} \rvert$.
-   If $\textcolor{NavyBlue}{b} \lt 0, ~y = \log_{c}(x)$ is reflected in the $y$-axis.
-   $y = \log_{c}(x)$ is stretched horizontally about the $y$-axis by a factor of $\dfrac{1}{\lvert \textcolor{NavyBlue}{b} \rvert}$.
-   $y = \log_{c}(x)$ is translated horizontally $\textcolor{Mulberry}{h}$ units.

If $\textcolor{Mulberry}{h} \gt 0$, then $y=\log_{c}(x)$ is translated right.

If $\textcolor{Mulberry}{h} \lt 0$, then $y=\log_{c}(x)$ is translated left.

<!-- -->

-   $y = \log_{c}(x)$ is translated vertically $\textcolor{Violet}{k}$ units.

If $\textcolor{Violet}{k} \gt 0$, then $y=\log_{c}(x)$ is translated up.

If $\textcolor{Violet}{k} \lt 0$, then $y=\log_{c}(x)$ is translated down.

The transformation of each point is defined by the mapping $(x,y) \rightarrow \left(\dfrac{1}{\textcolor{NavyBlue}{b}}x + \textcolor{Mulberry}{h}, ~\textcolor{BrickRed}{a}y + \textcolor{Violet}{k} \right)$.

A well, an investigation has been included in this module for you to investigate and verify the effects of these parameters on transforming logarithmic functions.

### Check Your Understanding E

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Investigation 2

See Investigation 2 in the side navigation.

## Lesson Part 5

### Examples

#### Example 4

Let's now consider a transform of a logarithmic function.

**a.** Graph the function $f(x) = 2\log_{5}(3 - x) + 1$. Identify the domain, range, and any asymptote of the function. Is the function increasing or decreasing?

**b.** Determine the equation $y = f^{-1}(x)$ and sketch its graph.

##### Solution Part a

Starting with the graph of $y = \log_{5}(x)$, we will use our knowledge of transformations to obtain the graph of $f(x)$.

We are familiar with the basic shape of the graph of this function, but we will use a quick table of values to find the exact location of the curve.

First note that the domain of the function is $\{x \mid x \gt 0, \ x \in \mathbb{R} \}$.

By selecting powers of $5$ for $x$, we can quickly identify the corresponding $y$ value.

|   |   |
| --- | --- |
| $x$ | $y = \log_{5}(x)$ |
| $\frac{1}{5}$ | $\log_{5}\left(\frac{1}{5}\right)=-1$ |
| $1$ | $\log_{5}(1)=0$ |
| $5$ | $\log_{5}(5)=1$ |
| $25$ | $\log_{5}(25)=2$ |

Using the first three points, we can graph the function.

![The graph of y equals log base 5 of x, found using the table of values.](../../../assets/cemc/advanced-functions-and-pre-calculus/d20817b3-ex4_1.png)

To correctly identify the transformations that must be applied to $y = \log_{5}(x)$ to achieve $f(x) = 2\log_{5}(3 - x) + 1$, we will first factor the coefficient of $x$, in this case, the $-1$, from the argument $(3 - x)$. Therefore,

$$
f(x) = 2\log_{5}[-(x - 3)] + 1
$$

We may obtain the graph of $f(x)$ from the graph of $y = \log_{5}(x)$ by applying the following transformations, in order:

First, apply a vertical stretch about the $x$-axis by a factor of $2$.

![The function is multiplied by a factor of 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/c83acfd6-ex4_2.png)

Next, apply a reflection in the $y$-axis.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/2c08e9c4-ex4_3.png)

Then, apply a horizontal translation right $3$ units.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/c14df9e8-ex4_5.png)

Finally, apply a vertical translation up $1$ unit.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/b859b503-ex4_7.png)

$f(x) = 2\log_{5}[-(x - 3)] + 1$

The domain is $\{x \mid x \lt 3, \ x \in \mathbb{R} \}$.

This is seen graphically but can be obtained algebraically since

$$
\begin{align*} -(x - 3) &\gt 0 \\ x - 3 &\lt 0 \\ x &\lt 3 \end{align*}
$$

The range is $\{ y \mid y \in \mathbb{R} \}$.

The function is decreasing and has a vertical asymptote of $x = 3$.

![The function y equals 2 times the log base 5 of open bracket negative open bracket x minus 3 close bracket close bracket plus 1 has a vertical asymptote at x equals 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/b156a8a2-ex4_10.png)

##### Solution Part b

To determine the equation of the inverse of $f(x) = 2\log_{5}[-(x - 3)] + 1$, we must interchange the $x$ and $y$ variables in the equation of $f(x)$ and solve for $y$.

Inverse:

$$
\begin{align*} x &= 2\log_{5}[-(y - 3)] + 1 \\ x - 1 &= 2\log_{5}[-(y - 3)] \\ \dfrac{x - 1}{2} &= \log_{5}[-(y - 3)] \\ \textcolor{Mulberry}{\dfrac{x - 1}{2}} &= \log_{\textcolor{BrickRed}{5}}[\textcolor{NavyBlue}{-(y - 3)}] \\ \textcolor{BrickRed}{5}^{\textcolor{Mulberry}{\frac{x - 1}{2}}} &= \textcolor{NavyBlue}{-(y - 3)} \\ y &= -5^{\frac{x - 1}{2}} + 3 \\ \therefore f^{-1}(x) &= -5^{\frac{x - 1}{2}} + 3 \end{align*}
$$

The graph of $f^{-1}(x) = -5^{\frac{x - 1}{2}} + 3$ can be obtained by

<!-- -->

-   interchanging the $x$ and $y$ coordinates of the points on $f(x)$ to obtain points on $f^{-1} {(x)}$, ![](../../../assets/cemc/advanced-functions-and-pre-calculus/2e1bead0-ex4b_3.png)

-   reflecting the graph of $f(x) = 2\log_{5}[-(x - 3)] + 1$ in the line $y = x$, or ![The graph of the inverse function found by reflecting the original function across the line y equals x.](../../../assets/cemc/advanced-functions-and-pre-calculus/975077d8-ex4b_4.png)

-   applying the appropriate transformations to the graph of $y = 5^x$

    <!-- -->

    -   a reflection in the $x$-axis
    -   a horizontal stretch about the $y$-axis by a factor of $2$
    -   a horizontal translation right $1$ unit
    -   a vertical translation up $3$ units

### Check Your Understanding F and G

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

<!-- -->

-   The value of a logarithm is an exponent. The statement $\log_{c}(m) = n$ is equivalent to $c^n = m$.

-   The inverse of $y = c^x, ~c \gt 0,~ c \neq 1$ is $y = \log_{c}(x), ~c \gt 0, ~c \neq 1$. Their graphs are reflections of each other in the line $y = x$.

-   The function $y = \log_{c}(x),~ c \gt 0, ~c \neq 1$

    <!-- -->

    -   has a domain of $\{x\mid x \gt 0,\ x \in \mathbb{R} \}$ and a range of $\{y \mid y \in \mathbb{R} \}$,
    -   has an $x$-intercept at $(1, 0)$ and a vertical asymptote of $x = 0$, the $y$-axis, and
    -   is increasing when $c \gt 1$ and decreasing when $0 \lt c \lt 1$.

-   The parameters $\textcolor{BrickRed}{a}, \textcolor{NavyBlue}{b}, \textcolor{Mulberry}{h}$, and $\textcolor{Violet}{k}$ of $y = \textcolor{BrickRed}{a}\log_{c}{[\textcolor{NavyBlue}{b}(x - \textcolor{Mulberry}{h})]} + \textcolor{Violet}{k}$ correspond to transformations that map points, $(x,y)$, on $y=c^x$ to $\left(\frac{1}{\textcolor{NavyBlue}{b}}x + \textcolor{Mulberry}{h}, \ \textcolor{BrickRed}{a}y + \textcolor{Violet}{k} \right)$; exactly as they did for functions of the form $y = \textcolor{BrickRed}{a}f[\textcolor{NavyBlue}{b}(x - \textcolor{Mulberry}{h})] + \textcolor{Violet}{k}$.

## Exercises

1.  Express each of the following in logarithmic form.

    <!-- -->

    a.  $5^3=125$
    b.  $4^6=4096$
    c.  $27^{\frac{5}{6}}=9\sqrt{3}$
    d.  $2^{-6}=\frac{1}{64}$

2.  Express each of the following in exponential form.

    <!-- -->

    a.  $\log_6 (216)=3$
    b.  $\log_{10} (1000)=3$
    c.  $\log_{25} \left(\frac{1}{625}\right)=-2$
    d.  $\log_{16} \left(4\sqrt{2}\right)=\frac{5}{8}$

3.  Evaluate each of the following, without a calculator.

    <!-- -->

    a.  $\log_2 (64)$
    b.  $\log_5 (625)$
    c.  $\log_9 (3)$
    d.  $\log_7 (1)$
    e.  $\log_3 \left(\frac{1}{9}\right)$
    f.  $\log_4 \left(\frac{1}{64}\right)$
    g.  $\log_3 \left(\sqrt{243}\right)$
    h.  $\log_9 (27)$
    i.  $\log_8 (32)$
    j.  $\log_{25} \left(\frac{1}{125}\right)$
    k.  $\log_6 \left(\frac{1}{6\sqrt{6}}\right)$
    l.  $\log_{\sqrt{3}} (81)$
    m.  $\log_8 (4\sqrt{2})$
    n.  $\log_{\frac{1}{4}} (256)$
    o.  $\log_{\frac{1}{9}} (27)$

4.  Using a trial and error method, estimate the value of each logarithm to two decimal places of accuracy.

    <!-- -->

    a.  $\log_3 (35)$
    b.  $\log_2 (250)$

5.  <!-- -->

    a.  Sketch the graph of $f(x)=4^x$. State the domain and range of the function.
    b.  How can you use the graph of $f(x)=4^x$ to graph $g(x)=\log_4 (x)$?
    c.  Sketch the graph of$g(x)=\log_4 (x)$. State the domain and range of the function.

6.  Consider the four logarithmic functions, $A(x)=\log_\frac{1}{5} (x)$, $B(x)=\log_\frac{1}{2} (x)$, $C(x)=\log_3 (x)$ and $D(x)=\log_8 (x)$.

    <!-- -->

    a.  Using a table of values, sketch the graphs of the four functions on the same axes.
    b.  Describe the similarities and differences between the functions.
    c.  Without graphing, predict the location of the function $f(x)=\log_\frac{2}{3} (x)$ in relationship to these functions. Where would $g(x)=\log_5 (x)$ be located? Verify your predictions using graphing technology.

7.  Describe the transformations that would be applied to the parent function $y=\log_2(x)$ to obtain the graph of $y=f(x)$. Sketch the graph of the transformed function and state the domain, the range, and the equation of the asymptote.

    <!-- -->

    a.  $f(x)=\log_2(x)-4$
    b.  $f(x)=-\log_2(x+3)$
    c.  $f(x)=\log_2(-2x)$
    d.  $f(x)=2\log_2(x)-3$
    e.  $f(x)=-3\log_2(x-2)+1$

8.  For each function, $y=g(x)$, determine the equation of $y=g^{-1}(x)$.

    <!-- -->

    a.  $g(x)=3^{2(x-1)}+5$
    b.  $g(x)=2\log_5(x+4)-1$
    c.  $g(x)=-\log_3(\frac{1}{2}x-3)+4$

9.  <!-- -->

    a.  Graph $y=\log_2(2x)$ and $y=\log_2(x)+1$. What conclusion can you draw?
    b.  Graph $y=\log_3\left(\frac{x}{3}\right)$ and $y=\log_3(x)-1$. What conclusion can you draw?

10. Determine the point of intersection of $f(x)=2\log_2(x-2)$ and $g(x)=2-\log_3(x-3)$ by graphing the two functions. Verify your answer algebraically.

??? success "Answers"

    1.  <!-- -->

        a.  $\log_5 (125)=3$
        b.  $\log_4 (4096)=6$
        c.  $\log_{27} \left( 9\sqrt{3}\right)=\frac{5}{6}$
        d.  $\log_2 \left(\frac{1}{64}\right)=-6$

    2.  <!-- -->

        a.  $6^3=216$
        b.  $10^3=1000$
        c.  $25^{-2}=\frac{1}{625}$
        d.  $16^{\frac{5}{8}}=4\sqrt{2}$

    3.  <!-- -->

        a.  $6$
        b.  $4$
        c.  $\frac{1}{2}$
        d.  $0$
        e.  $-2$
        f.  $-3$
        g.  $\frac{5}{2}$
        h.  $\frac{3}{2}$
        i.  $\frac{5}{3}$
        j.  $-\frac{3}{2}$
        k.  $-\frac{3}{2}$
        l.  $8$
        m.  $\frac{5}{6}$
        n.  $-4$
        o.  $-\frac{3}{2}$

    4.  <!-- -->

        a.  $3.24$
        b.  $7.97$

    5.  <!-- -->

        a.  Domain: $\{x \mid x\in\mathbb{R}\}$, range: $\{y \mid y \gt 0, y\in\mathbb{R}\}$ ![The graph of f(x)=4^x, an increasing function with horizonal asymptote at 0 and y-intercept at 1](../../../assets/cemc/advanced-functions-and-pre-calculus/9df52b85-answer5a.png)
        b.  The function $g(x) = \log_4 (x)$ is the inverse of the function $f(x)=4^x$. The graph of $g(x)=\log_4 (x)$ can be obtained by interchanging the $x$- and $y$-coordinates of the points on $f(x)=4^x$ and plotting the new points. The graph of $g(x)=\log_4 (x)$ can also be obtained by reflecting the graph of $f(x)=4^x$ in the line $y=x$.
        c.  Domain: $\{x \mid x \gt 0, x\in\mathbb{R}\}$, range: $\{y \mid y\in\mathbb{R}\}$ ![The graphs of f(x)=4^x, g(x)=log4(x), and y=x showing the reflection of f(x) onto g(x) through y=x](../../../assets/cemc/advanced-functions-and-pre-calculus/8ae4ff95-answer5c.png)

    6.  <!-- -->

        a.  ![The graphs of A(x)=log(1/5)(x), B(x)=log(1/2)(x), C(x)=log3(x), and D(x)=log8(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/ce9525fc-answer-solution6a.png)
        b.  All four functions have a domain $\{x\in\mathbb{R} \mid x \gt 0\}$, a range $\{y\in\mathbb{R}\}$, an $x$-intercept at $(1,0)$, and a vertical asymptote of $x=0$. $A(x)$ and $B(x)$ are decreasing functions and $C(x)$ and $D(x)$ are increasing functions.
        c.  The graph of $f(x)=\log_\frac{2}{3} (x)$ will lie above $B(x)=\log_\frac{1}{2} (x)$ when $0\lt x \lt1$ and below $B(x)=\log_\frac{1}{2} (x)$ when $x \gt 1$, intersecting all four functions at $(1,0)$. The graph of $g(x)=\log_5 (x)$ will lie between the graphs of the functions $C(x)=\log_3 (x)$ and $D(x)=\log_8 (x)$, intersecting all four functions at $(1,0)$.\
            ![The graphs of f(x)=log(2/3)(x) and g(x)=log(1/2)(x) in relation to A(x), B(x), C(x), and D(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/d9e6b435-answer-solution6c.png)

    7.  <!-- -->

        a.  Vertical translation $4$ units down, domain: $\{x \mid x \gt 0, x\in\mathbb{R}\}$, range: $\{y \mid y\in\mathbb{R}\}$, vertical asymptote: $x=0$\
            ![The graph of log2(x)-4 an increasing function with vertial asymptote at x=0 starting in quadrant IV](../../../assets/cemc/advanced-functions-and-pre-calculus/3d4df97a-answer7a.png)
        b.  Reflection in the $x$-axis and horizontal translation left $3$ units, domain: $\{x \mid x \gt -3, x\in\mathbb{R}\}$, range: $\{y \mid y\in\mathbb{R}\}$, vertical asymptote: $x=-3$\
            ![The graph of -log2(x+3), a decreasing function with vertical asymptote at x=-3 and x-intercept at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/25194c0d-answer7b.png)
        c.  Reflection in the $y$-axis and a horizontal stretch about the $y$-axis by a factor of $\frac{1}{2}$, domain: $\{x \mid x \lt 0, x\in\mathbb{R}\}$, range: $\{y \mid y\in\mathbb{R}\}$, vertical asymptote: $x=0$\
            ![The graph of log2(-2x) a decreasing function with vertical asymptote at x=0 starting in quadrant II](../../../assets/cemc/advanced-functions-and-pre-calculus/b91f9da0-answer7c.png)
        d.  Vertical stretch about the $x$-axis by a factor of $2$ and vertical translation $3$ units down, domain: $\{x \mid x \gt 0, x\in\mathbb{R}\}$, range: $\{y \mid y\in\mathbb{R}\}$, vertical asymptote: $x=0$\
            ![The graph of 2log2(x-3) an increasing function with vertical asymptote x=0 starting in quadrant IV](../../../assets/cemc/advanced-functions-and-pre-calculus/722c142f-answer7d.png)
        e.  Reflection in the $x$-axis, vertical stretch about the $x$-axis by a factor of $3$, horizontal translation $2$ units right and vertical translation $1$ unit up, domain: $\{x \mid x \gt 2, x\in\mathbb{R}\}$, range: $\{y \mid y\in\mathbb{R}\}$, vertical asymptote: $x=2$\
            ![The graph of -3log2(x-2)+1 a decreasing function with vertical asymptote x=2 starting in quadrant I](../../../assets/cemc/advanced-functions-and-pre-calculus/b6420f68-answer7e.png)

    8.  <!-- -->

        a.  $g^{-1}(x)=\frac{1}{2} \log_3(x-5)+1$
        b.  $g^{-1}(x)=5^{\frac{1}{2}\left(x+1\right)}-4$
        c.  $g^{-1}(x)=2\left(3^{4-x}\right)+6$

    9.  <!-- -->

        a.  The graphs are identical; therefore, we can conclude that $\log_2(2x)=\log_2(x)+1$ for $x \gt 0, x\in\mathbb{R}$.\
            ![The graph of y=log2(2x)=log2(x)+1, an increasing function with vertical asymptote at x=0](../../../assets/cemc/advanced-functions-and-pre-calculus/9f98fb4a-answer9a.png)
        b.  The graphs are identical; therefore, we can conclude that $\log_3\left(\frac{x}{3}\right)=\log_3(x)-1$ for $x \gt 0, x\in\mathbb{R}$.\
            ![The graph of y=log3(x/3)=log3(x)-1, an increasing function with vertical asymptote at x=0](../../../assets/cemc/advanced-functions-and-pre-calculus/deaa74f6-answer9b.png)

    10. $(4,2)$ ![The graphs of 2log2(x-2) and 2-log3(x-3) and their intersection at (4,2)](../../../assets/cemc/advanced-functions-and-pre-calculus/32baa2a7-answer-solution10.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Since $y=\log_c (x)$ is equivalent to $c^y=x$, we have:

        <!-- -->

        a.  $\log_6 (216)=3$ equivalent to $6^3=216$
        b.  $\log_{10} (1000)=3$ equivalent to $10^3=1000$
        c.  $\log_{25} \left(\frac{1}{625}\right)=-2$ equivalent to $25^{-2}=\frac{1}{625}$
        d.  $\log_{16} \left(4\sqrt{2}\right)=\frac{5}{8}$ equivalent to $16^{\frac{5}{8}}=4\sqrt{2}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  We must find $a$ such that $3^a=35$. Since $3^3\lt35 \lt 3^4$ and $35$ is closer in value to $27$ than $81$, we check,

            $$
            \begin{align*} 3^{3.2} &\approx 33.6347 \\ 3^{3.3} &\approx 37.5401 \\ 3^{3.25} &\approx 35.5340 \\ 3^{3.24} &\approx 35.1458 \\ 3^{3.23} &\approx 34.7618 \end{align*}
            $$

            Therefore, $\log_3 (35)\approx 3.24$ to two decimal places of accuracy.

        b.  We must find $a$ such that $2^a=250$. Since $2^7\lt250 \lt 2^8$ and $250$ is closer in value to $256$ than $128$, we check,

            $$
            \begin{align*} 2^{7.9} &\approx 238.8564 \\ 2^{7.95} &\approx 247.2797 \\ 2^{7.97} &\approx 250.7316 \\ 2^{7.96} &\approx 248.9997 \end{align*}
            $$

            Therefore, $\log_2 (250) \approx 7.97$ to two decimal places of accuracy.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Using the following tables of values,

            |   |   |
            | --- | --- |
            | $x$ | $A(x) = \log_{\tfrac{1}{5}} {\left( x \right)}$ |
            | $\tfrac{1}{5}$ | $1$ |
            | $1$ | $0$ |
            | $5$ | $-1$ |
            | $25$ | $-2$ |

            |   |   |
            | --- | --- |
            | $x$ | $B(x) = \log_{\tfrac{1}{2}} {\left( x \right)}$ |
            | $\tfrac{1}{2}$ | $1$ |
            | $1$ | $0$ |
            | $2$ | $-1$ |
            | $4$ | $-2$ |

            |   |   |
            | --- | --- |
            | $x$ | $C(x) = \log_{3} {\left( x \right)}$ |
            | $\tfrac{1}{3}$ | $-1$ |
            | $1$ | $0$ |
            | $3$ | $1$ |
            | $9$ | $2$ |

            |   |   |
            | --- | --- |
            | $x$ | $D(x) = \log_{8} {\left( x \right)}$ |
            | $\tfrac{1}{8}$ | $-1$ |
            | $1$ | $0$ |
            | $8$ | $1$ |
            | $64$ | $2$ |

            produces the sketch ![The graphs of A(x)=log(1/5)(x), B(x)=log(1/2)(x), C(x)=log3(x), and D(x)=log8(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/ce9525fc-answer-solution6a.png)

        b.  All four functions have a domain $\{x\in\mathbb{R} \mid x \gt 0\}$, a range $\{y\in\mathbb{R}\}$, an $x$-intercept at $(1,0)$, and a vertical asymptote of $x=0$. Since $A(x)$ and $B(x)$ are logarithmic functions with a base less than $1$, they are decreasing functions. Since $C(x)$ and $D(x)$ have a base greater than $1$, they are increasing functions.

        c.  Since $\frac{1}{5}\lt\frac{1}{2}\lt\frac{2}{3} \lt 1$, the function $f(x)=\log_\frac{2}{3} (x)$ is an decreasing function that will lie above $B(x)=\log_\frac{1}{2} (x)$ when $0\lt x \lt1$ and below $B(x)=\log_\frac{1}{2} (x)$ when $x \gt 1$, intersecting all four functions at $(1,0)$. Since $1 \lt 3\lt 5 \lt 8$, the function $g(x)=\log_5 (x)$ is a increasing function that will lie between the graphs of the functions $C(x)=\log_3 (x)$ and $D(x)=\log_8 (x)$, intersecting all four functions at $(1,0)$. ![The graphs of f(x)=log(2/3)(x) and g(x)=log(1/2)(x) in relation to A(x), B(x), C(x), and D(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/d9e6b435-answer-solution6c.png)

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  To find the inverse of $g(x)=3^{2(x-1)}+5$, interchange $x$ and $y$ to obtain $x=3^{2(y-1)}+5$.

            Now, solving for $y$,

            $$
            \begin{align*} x-5 &= 3^{2(y-1)} \\ 2(y-1) &= \log_3(x-5) \\ y-1 &= \frac{1}{2} \log_3(x-5) \end{align*}
            $$

            Therefore, $g^{-1}(x) = \frac{1}{2} \log_3(x-5)+1$.

        b.  To find the inverse of $g(x)=2 \log_5(x+4)-1$, interchange $x$ and $y$ to obtain $x=2\log_5(y+4)-1$.

            Now, solving for $y$,

            $$
            \begin{align*} x+1 &= 2\log_5(y+4) \\ \frac{1}{2}(x+1) &= \log_5(y+4) \\ y+4 &= 5^{\frac{1}{2}\left(x+1\right)} \end{align*}
            $$

            Therefore, $g^{-1}(x)=5^{\frac{1}{2}\left(x+1\right)}-4$.

        c.  To find the inverse of $g(x)=-\log_3(\frac{1}{2}x-3)+4$, interchange $x$ and $y$ to obtain $x=-\log_3(\frac{1}{2}y-3)+4$.

            Now, solving for $y$,

            $$
            \begin{align*} x-4 &= -\log_3(\frac{1}{2}y-3) \\ 4-x &= \log_3(\frac{1}{2}y-3) \\ \frac{1}{2}y-3 &= 3^{4-x} \\ \frac{1}{2}y &= 3^{4-x}+3 \end{align*}
            $$

            Therefore, $g^{-1}(x)=2\left(3^{4-x}\right)+6$.

    9.  There is no solution provided for this question.

    10. The graph of $f(x)=2\log_2(x-2)$ can be obtained by applying the following transformations to the graph of $f(x)= \log_2(x)$

        <!-- -->

        -   a vertical stretch about the $x$-axis by a factor of $2$
        -   a horizontal translation right $2$ units

        The graph of $g(x)=2-\log_3(x-3)=-\log_3(x-3)+2$ can be obtained by applying the following transformations to the graph of $f(x)= \log_3(x)$

        <!-- -->

        -   a reflection in the $x$-axis
        -   a horizontal translation right $3$ units
        -   a vertical translation up $2$ units

        ![The graphs of 2log2(x-2) and 2-log3(x-3) and their intersection at (4,2)](../../../assets/cemc/advanced-functions-and-pre-calculus/32baa2a7-answer-solution10.png)

        The two functions appear to intersect at $x=4$. To verify this, show that $f(4)=g(4)$.

        $$
        \begin{align*} f(4) &= 2\log_2(4 - 2) \\ &= 2\log(2) \\ &= 2(1) \\ &= 2 \end{align*}
        $$

        $$
        \begin{align*} g(4) &= 2\log_3(4 - 3) \\ &= 2 - \log_3(1) \\ &= 2 - 0 \\ &= 2 \end{align*}
        $$

        Therefore, $f(x)=2\log_2(x-2)$ and $g(x)=2-\log_3(x-3)$ intersect at $\left(4, 2\right)$.
