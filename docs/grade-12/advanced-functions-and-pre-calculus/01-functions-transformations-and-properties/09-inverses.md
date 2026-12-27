---
title: "Inverses"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/113"
course: "Advanced Functions and Pre-Calculus"
---

# Inverses

## Lesson Part 1

### Introduction

Today, we're going to look at the topic of inverses.

An inverse is an undoing operation.

When I tie my shoelaces, I have performed an operation. When I untie my shoelaces, I am performing an inverse operation.

Another, maybe more practical example. Some places measure temperatures in degrees Fahrenheit, $^{\circ}\text F$, while other places measure temperatures in degrees Celsius, $^{\circ}\text C$. It is not uncommon for some people to convert back and forth.

To convert from Celsius to Fahrenheit, the formula $F=\dfrac{9}{5}C + 32$ can be used, where $F$ is the temperature measured in Fahrenheit and $C$ is the temperature measured in Celsius.

To convert from Fahrenheit to Celsius, the formula $C=\dfrac{5(F-32)}{9}$ can be used.

To further illustrate the idea of an inverse, let's convert $15^{\circ}\text{C}$ to $^{\circ}\text F$ by substituting $15$ for $C$ in the first formula. Then, $F=\dfrac{9}{5}(15) + 32 = 27+32=59$.

Now, take the output from the first formula and plug it into the second formula. That is, substitute $F=59$ into the second formula. The result should be $15$.

We can check by substituting and indeed, $C=\dfrac{5(59-32)}{9}=\dfrac{135}{9}=15$, as expected.

The second formula undoes the work of the first formula, and the first formula also undoes the work of the second formula. The two functions are inverses of one another.

![Numbers in the domain are being inputted into a function box, and their range is outputted.](../../../assets/cemc/advanced-functions-and-pre-calculus/1b702c04-input_output.png)

In earlier modules, we introduced the notion of a function by using a machine.

This machine took an input and cubed it to produce an output. We defined the function $f(x)=x^3$. What function would undo the operation of cubing?

You probably have encountered the cube root in past experiences. The function $g(x)=\sqrt[3]{x}$ will undo the work of the function $f(x)=x^3$, and the function $f(x)=x^3$ will undo the work of the function $g(x)=\sqrt[3]{x}$.

Referring to the two tables of values, you will notice that the input of $f(x)=x^3$ is the output of $g(x)=\sqrt[3]{x}$ and the output of $f(x)=x^3$ is the input of $g(x)=\sqrt[3]{x}$.

That is, it appears that the domain of $f(x)$ is the range of $g(x)$ and the range of $f(x)$ is the domain of $g(x)$.

<table> <tbody> <tr> <td colspan="2">&#92;(f(x) =x^3&#92;)</td> </tr> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> </tr> <tr> <td>&#92;(-2&#92;)</td> <td>&#92;(-8&#92;)</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(-1&#92;)</td> </tr> <tr> <td>&#92;(0&#92;)</td> <td>&#92;(0&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(8&#92;)</td> </tr> <tr> <td>&#92;(&#92;vdots&#92;)</td> <td>&#92;(&#92;vdots&#92;)</td> </tr> <tr> <td>&#92;(x&#92;)</td> <td>&#92;(x^3&#92;)</td> </tr> </tbody> </table>

<table> <tbody> <tr> <td colspan="2">&#92;(g(x) = &#92;sqrt&#91;3&#93;{x}&#92;)</td> </tr> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> </tr> <tr> <td>&#92;(-8&#92;)</td> <td>&#92;(-2&#92;)</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(-1&#92;)</td> </tr> <tr> <td>&#92;(0&#92;)</td> <td>&#92;(0&#92;)</td> </tr> <tr> <td>&#92;(8&#92;)</td> <td>&#92;(2&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td>&#92;(&#92;vdots&#92;)</td> <td>&#92;(&#92;vdots&#92;)</td> </tr> <tr> <td>&#92;(x^3&#92;)</td> <td>&#92;(x&#92;)</td> </tr> </tbody> </table>

### Inverse of a Function

The inverse of a function is a relation which undoes the work of the function. The inverse of a function may or may not be a function (that is, it may or may not pass the vertical line test).

When the inverse of a function, $f(x)$, is also a function, it is denoted as $f^{-1}(x)$, and read “$f$ inverse of $x$.”

**Note:** $f^{-1}(x)\neq \dfrac{1}{f(x)}$

When you see this notation, it is referring to the inverse of a function.

To find the inverse of a function (or relation), we interchange (or switch) $x$ and $y$.

#### Example 1

So let's look at an example where $f$ is a set of ordered pairs.

Let $f = \left\{(-2,4),(-1,1),(0,0),(1,1),(2,4)\right\}$.

**a.** Determine the inverse of $f$.

**b.** State the domain and range of $f$ and its inverse.

**c.** Is the inverse of $f$ a function?

??? success "Solution"

    **a.** The inverse of $f$ can be determined by switching the $x$ and $y$ coordinates in each ordered pair.

    the inverse of $f = \left\{(4,-2),(1,-1),(0,0),(1,1),(4,2)\right\}$

    **b.** The chart illustrates the domain and range of both $f$ and the inverse of $f$.

    |   |   |   |
    | --- | --- | --- |
    |   | $\text{Domain}$ | $\text{Range}$ |
    | $f$ | $\left\{-2,-1,0,1,2\right\}$ | $\left\{0,1,4\right\}$ |
    | $\text{inverse of } f$ | $\left\{0,1,4\right\}$ | $\left\{-2,-1,0,1,2\right\}$ |

    Notice that the domain of $f$ equals the range of the inverse of $f$ and the range of $f$ equals the domain of the inverse of $f$.

    **c.** The inverse of $f$ is not a function. There are two ordered pairs in the set which have $x$-coordinate $4$ and different $y$-coordinates. Such a relation would fail the vertical line test.

#### Example 2

**a.** Graph $y=x^2$ and its inverse.

**b.** State the domain and range of $y=x^2$ and the inverse of $y=x^2$.

**c.** Is the inverse of $y=x^2$ a function? Justify your answer.

??? success "Solution"

    **a.** Well, we have a table of values for $y = x^2$, which produces our very familiar parabola.

    <table> <tbody> <tr> <th colspan="2">&#92;(y=x^2&#92;)</th> </tr> <tr> <td>&#92;(x&#92;)</td> <td>&#92;(y&#92;)</td> </tr> <tr> <td>&#92;(-2&#92;)</td> <td>&#92;(4&#92;)</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td>&#92;(0&#92;)</td> <td>&#92;(0&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(4&#92;)</td> </tr> </tbody> </table>

    ![the function y = x^2](../../../assets/cemc/advanced-functions-and-pre-calculus/9989675f-xs_1.png)

    We then interchange the $x$ and $y$ values in the table to create the inverse.

    <table> <tbody> <tr> <th colspan="2">&#92;(x = y^2&#92;)</th> </tr> <tr> <td>&#92;(x&#92;)</td> <td>&#92;(y&#92;)</td> </tr> <tr> <td>&#92;(4&#92;)</td> <td>&#92;(-2&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(-1&#92;)</td> </tr> <tr> <td>&#92;(0&#92;)</td> <td>&#92;(0&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(1&#92;)</td> </tr> <tr> <td>&#92;(4&#92;)</td> <td>&#92;(2&#92;)</td> </tr> </tbody> </table>

    ![the inverse function y = x^2](../../../assets/cemc/advanced-functions-and-pre-calculus/43d8e60c-xs_2.png)

    When we sketch it, it turns out to be a parabola that's laid on its side, has the same vertex at $(0, 0)$, but it opens to the right rather than opening up or down.

    **b.** Well, the domain and range of $y = x^2$ and its inverse can be found by focusing on the base function.

    |   |   |   |
    | --- | --- | --- |
    |   | $\text{Domain}$ | $\text{Range}$ |
    | $y=x^2$ | $\left\{x \mid x \in \mathbb{R}\right\}$ | $\left\{y \mid y \geq 0, y \in \mathbb{R}\right\}$ |
    | $\text{inverse of } y=x^2$ | $\left\{x \mid x \geq 0, x \in \mathbb{R}\right\}$ | $\left\{y \mid y \in \mathbb{R}\right\}$ |

    Notice again that the domain of $y=x^2$ is the range of the inverse of $y=x^2$ and the range of $y=x^2$ is the domain of the inverse of $y = x^2$.

    **c.** The inverse of $y=x^2$ is not a function since it fails the vertical line test.

## Lesson Part 2

### Observations

Let's look at the graph of $y=x^2$ and the inverse of $y=x^2$ on the same grid.

Notice that the points $(0,0)$ and $(1,1)$ are on both the function and its inverse.

These points have the property that the $x$-coordinate and the $y$-coordinate are equal.

![The graph of the functions y equals x squared and the inverse of y equals x squared.](../../../assets/cemc/advanced-functions-and-pre-calculus/5d157479-xs_3a.png)

Let's put the line $y = x$ on the graph and make some observations.

It turns out that, geometrically, the inverse is a reflection of the function (or relation) about the line $y=x$.

![The line y equals x is added to the graph.](../../../assets/cemc/advanced-functions-and-pre-calculus/618462b1-xs_4a.png)

On the graph, line segments have been drawn connecting several pre-image points to their corresponding image points.

The line $y=x$ right bisects each of these segments.

The points $(0,0)$ and $(1,1)$ are invariant since they are on the line of reflection $y = x$.

![A list of pre-image and corresponding image points that are connected are the points A (-2,4) and A' (4,-2), B (-1, 1) and B' (1, -1), and E (2,4) and E' (4,2).](../../../assets/cemc/advanced-functions-and-pre-calculus/812bb602-xs_5b.png)

Using mapping notation, a reflection about the line $y=x$ is

$$
(x,y) \rightarrow (y,x)
$$

This mapping is consistent with the interchanging of $x$ and $y$ to create an inverse.

We noted that the inverse of $y=x^2$ is not a function.

We stated the domain and range:

|   |   |   |
| --- | --- | --- |
|   | $\text{Domain}$ | $\text{Range}$ |
| $y=x^2$ | $\left\{x \mid x \in \mathbb{R} \right\}$ | $\left\{y \mid y \geq 0, y \in \mathbb{R}\right\}$ |
| $\text{inverse of } y=x^2$ | $\left\{x \mid x \geq 0, x \in \mathbb{R}\right\}$ | $\left\{y \mid y \in \mathbb{R}\right\}$ |

Sometimes, by restricting the domain of $y=f(x)$, we can create an inverse which is also a function.

For example, if we considered $y=x^2$ such that $x \geq 0$, then the function would contain only the right half of the parabola and the inverse would contain only the upper half of the parabola that opens to the right.

If we define $f(x)=x^2, x \geq 0$, then the inverse of $f(x)$ is $f^{-1}(x)=\sqrt{x}$. Both functions are shown on the graph. ![The graph of the functions f of x equals x squared for x greater than or equal to 0 and its inverse function, the inverse of f equals the square root of x for x greater than or equal to 0.](../../../assets/cemc/advanced-functions-and-pre-calculus/8ab5a3ef-xs_6b.png)

We'll learn how to determine the equation of inverse later in the module.

If we had defined $g(x)=x^2, x \leq 0$, then the inverse of $g(x)$ is $g^{-1}(x)=-\sqrt{x}$.

These functions haven't been graphed, but you get the idea.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Examples

#### Example 3

$f(x)$ is shown on the grid.

Sketch the inverse of the function $f(x)$.

State, with justification, whether the inverse is a function.

State the domain and range of both the function and its inverse.

![The graph of the function f of x which is a chain of straight lines connecting the points (-4,-4), (-3, 4), (-2, 5), (0,3), (1,4), and (3,3).](../../../assets/cemc/advanced-functions-and-pre-calculus/afa401df-sketch_inverse_1.png)

??? success "Solution"

    The inverse is a reflection of $f(x)$ about the line $y=x$.

    Interchange the $x$ and $y$ coordinates of each of the known points on $f(x)$ to create the corresponding points on the inverse.

    Six points on $f(x)$, from left to right, are

    $(-4,-4),(-3,4),(-2,5),(0,3),(1,4), \text{ and } (3,3)$.

    The corresponding six points on the image are $(-4,-4),(4,-3),(5,-2),(3,0),(4,1), \text{ and } (3,3)$. ![The graph of the inverse of f which is f of x reflected in the line y equals x.](../../../assets/cemc/advanced-functions-and-pre-calculus/df7f69bf-sketch_inverse_2.png)

    The inverse is not a function since it would fail the vertical line test.

    |   |   |   |
    | --- | --- | --- |
    |   | $\text{Domain}$ | $\text{Range}$ |
    | $f(x)$ | $\left\{x \mid -4 \leq x \leq 3, x \in \mathbb{R}\right\}$ | $\left\{y \mid -4 \leq y \leq 5, y \in \mathbb{R}\right\}$ |
    | $\text{inverse of } f(x)$ | $\left\{x \mid -4 \leq x \leq 5, x \in \mathbb{R}\right\}$ | $\left\{y \mid -4 \leq y \leq 3, y \in \mathbb{R}\right\}$ |

    The domain of $f(x)$ is the range of the inverse of $f(x)$.\
    The range of $f(x)$ is the domain of the inverse of $f(x)$.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 4

Algebraically, determine the equation of the inverse of $f(x)=3x-2$. Graph $f(x)=3x-2$ and its inverse.

##### Note

We do the following to algebraically find the equation of an inverse.

<!-- -->

-   Replace $f(x)$ with $y$ (if needed).
-   For the inverse, interchange $x$ and $y$ in the equation.
-   Rewrite the new equation in terms of $x$.
-   State any variable restrictions.

??? success "Solution"

    Replace $f(x)$ with $y$:

    $$
    y=3x-2
    $$

    Interchange $x$ and $y$:

    $$
    x=3y-2
    $$

    Solve for $y$:

    $$
    x + 2 = 3y
    $$

    Therefore, the equation of the inverse is

    $$
    y = \dfrac{x+2}{3}
    $$

    Both the function and its inverse are linear functions.

    We can write the inverse $f^{-1}(x) = \dfrac{x+2}{3}$.

    ![The graph of the function f of x equals 3x minus 2 and the inverse of f equals open bracket x plus 2 close bracket over 3.](../../../assets/cemc/advanced-functions-and-pre-calculus/c41f475f-inverse_linear_1.png)

    From the graph, a reflection about the line $y=x$ takes the $y$-intercept of $f(x)$ to the $x$-intercept of $f^{-1}(x)$.

    The point $(1,1)$ is on both $f(x)$ and $f^{-1}(x)$, and is invariant as a result of a reflection about the line $y=x$.

    Therefore, $f(x)$ and $f^{-1}(x)$ are inverses of each other.

## Lesson Part 3

### Are Two Functions Inverses?

Just a couple of general observations about two functions being inverses.

The inverse of a function undoes whatever the function does to a value in the domain.

So, if $f^{-1}(x)$ is the inverse of $f(x)$, then $f^{-1}(f(x)) = x\,$ for all $x$ values in the domain of $f(x)$.

Also, if $f(x)$ is the inverse of $f^{-1}(x)$, then $f(f^{-1}(x))=x\,$ for all $x$ values in the domain of $f^{-1}(x)$.

Let's check this property using the results of the preceding example. We said that $f(x)=3x-2, x \in \mathbb{R}$ and $f^{-1}(x)=\dfrac{x+2}{3}, x \in \mathbb{R}$ are inverses.

$$
\begin{align*} f(f^{-1}(x)) &=f \left( \dfrac{x+2}{3} \right) \\ &= 3 \left( \dfrac{x+2}{3} \right)-2 \\ &= x+2-2 \\ &= x \end{align*}
$$

$$
\begin{align*} f^{-1}(f(x)) &= f^{-1}(3x-2) \\ &= \dfrac{(3x-2)+2}{3} \\ &= \dfrac{3x}{3} \\ &= x \end{align*}
$$

In general, for any $f(x)$ whose inverse is also a function, then

<!-- -->

-   $f(f^{-1}(x)) = x$ for all values of $x$ in the domain of $f^{-1}(x)$ and
-   $f^{-1}(f(x)) = x$ for all values of $x$ in the domain of $f(x)$.

### Examples

#### Example 5

Algebraically, determine the equation of the inverse of $g(x) = 2x^2 - 4x + 7$.

State the domain and range of the inverse.

Graph $g(x)$ and its inverse.

??? success "Solution"

    Rewrite $g(x)=2x^2-4x+7$ as $y=2x^2-4x+7$.

    Complete the square to write the function in vertex form.

    $$
    \begin{align*} y &= 2(x^2-2x)+7 \\ &= 2(x^2-2x+1-1)+7 \\ &= 2(x-1)^2-2+7 \\ y &= 2(x-1)^2+5 \tag{1} \end{align*}
    $$

    This is a parabola congruent to $y=2x^2$ with its vertex at $(1,5)$.

    The domain of $g(x)$ is $\left\{x \mid x \in \mathbb{R}\right\}$.

    The range of $g(x)$ is $\left\{y \mid y \geq 5, y \in \mathbb{R}\right\}$.

    The domain of $g(x)$ is the range of the inverse and the range of $g(x)$ is the domain of the inverse.

    So, the domain of the inverse of $g(x)$ is $\left\{x \mid x \geq 5, x \in \mathbb{R}\right\}$ and the range of the inverse of $g(x)$ is $\left\{y \mid y \in \mathbb{R}\right\}$.

    For the inverse, interchange $x$ and $y$ in equation $(1)$.

    $$
    x = 2(y-1)^2+5
    $$

    Let's rearrange by subtracting $5$ and dividing by $2$.

    $$
    \dfrac{x-5}{2} = (y-1)^2
    $$

    Then we need to take the square root. But when you take a square root, we need to introduce a plus minus possibility.

    $$
    \pm \sqrt{\dfrac{x-5}{2}} = y-1
    $$

    It follows that the inverse of $g(x)$ is $y= \pm \sqrt{\dfrac{x-5}{2}} + 1$.

    Now we want to graph the function and its inverse.

    ![The graph of the function y equals x squared.](../../../assets/cemc/advanced-functions-and-pre-calculus/ab870a5b-inverse-quadratic-1.png)

    To graph $g(x) = 2(x-1)^2 + 5$, stretch $y = x^2$ vertically about the $x$-axis by a factor of $2$,

    ![The graph of the function y equals 2 times x squared.](../../../assets/cemc/advanced-functions-and-pre-calculus/14f623d0-inverse-quadratic-2.png)

    then translate horizontally $1$ unit to the right and vertically $5$ units up.

    ![The graph of the function g of x equals 2 times open bracket x minus 1 close bracket to the exponent 2 plus 5.](../../../assets/cemc/advanced-functions-and-pre-calculus/cb9a739b-inverse-quadratic-3.png)

    Three points on $g(x)$ are $(0,7)$, $(1,5)$, and $(2,7)$.

    ![The three points (0, 7), (1, 5), and (2, 7) are highlighted on the graph of g of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/d2d0f028-inverse-quadratic-4.png)

    Three points on the inverse of $g(x)$, $(7,0)$, $(5,1)$, and $(7,2)$, are created by interchanging the $x$ and $y$ values.

    ![The three corresponding points on the inverse function are found by switching the x and y coordinates.](../../../assets/cemc/advanced-functions-and-pre-calculus/06c34d07-inverse-quadratic-5.png)

    We could use these points to graph the inverse.

    ![The inverse function y equals plus/minus open bracket the square root of open bracket x minus 5 close bracket divided by 2 close bracket plus 1.](../../../assets/cemc/advanced-functions-and-pre-calculus/fbe2cb42-inverse-quadratic-6.png)

    To graph $y = \pm \sqrt{\dfrac{x-5}{2}} + 1$ directly, graph $y=\sqrt{\dfrac{x-5}{2}}+1$ and $y=-\sqrt{\dfrac{x-5}{2}}+1$ separately using one of the many methods presented in previous modules.

    The graph $y = \sqrt{\dfrac{x-5}{2}}+1$ is the top half of the parabola that opens to the right and the graph $y=-\sqrt{\dfrac{x-5}{2}}+1$ is the bottom half of the parabola that opens to the right.

#### Example 6

Algebraically, determine the equation of the inverse of $f(x)=\dfrac{2}{x-5} -4$.

State the domain and range of the inverse.

??? success "Solution"

    The function is a reciprocal function with asymptotes $x=5$ and $y=-4$. Since the inverse is a reflection about the line $y=x$, the inverse will also be a reciprocal function. We will keep this in mind as we find the equation of the inverse.

    $$
    f(x)=\dfrac{2}{x-5} -4
    $$

    So first off, let's replace $f(x)$ with $y$.

    $$
    y=\dfrac{2}{x-5} -4
    $$

    Interchange $x$ and $y$:

    $$
    x=\dfrac{2}{y-5}-4
    $$

    Add $4$ to both sides:

    $$
    x+4=\dfrac{2}{y-5}
    $$

    Multiply both sides by $(y-5)$:

    $$
    (x+4)(y-5)=2
    $$

    Divide both sides by $(x+4)$:

    $$
    y-5=\dfrac{2}{x+4}
    $$

    Add $5$ to both sides:

    $$
    y=\dfrac{2}{x+4}+5
    $$

    Therefore,

    $$
    f^{-1}(x) = \dfrac{2}{x+4} + 5
    $$

    As expected, the inverse is also a reciprocal function.

    The asymptotes of the inverse are $x=-4$ and $y=5$. We could have predicted this as a result of reflecting the original function about the line $y=x$.

    The domain of $f(x)$ is $\left\{x \mid x \neq 5, x \in \mathbb{R}\right\}$ and thus, the range of the inverse is $\left\{y \mid y \neq 5, y \in \mathbb{R}\right\}$.

    The range of $f(x)$ is $\left\{y \mid y \neq -4, y \in \mathbb{R}\right\}$ and thus, the domain of the inverse is $\left\{x \mid x \neq -4, x \in \mathbb{R}\right\}$.

##### Note

Most places that find equations of inverses only find equations of inverses of linear and quadratic functions.

### Check Your Understanding C, D, and E

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Summary

In this module, we introduced inverses. Several key ideas emerged:

<!-- -->

-   The inverse of a relation undoes whatever operations are performed by the relation.
-   To form an inverse from a set of ordered pairs, interchange the $x$ and $y$ coordinates.
-   Geometrically, an inverse is found by reflecting the relation (or function) about the line $y = x$.
-   The domain of the relation is the same as the range of the inverse; the range of the relation is the same as the domain of the inverse.
-   To determine the equation of an inverse algebraically, interchange $x$ and $y$ in the equation of the relation and solve the resulting equation for $y$.

### Check Your Understanding F

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## 02.

<div class="applet" style="aspect-ratio: 839 / 479"><iframe src="https://www.geogebra.org/material/iframe/id/yuzcrt2d/width/839/height/479/border/FFFFFF/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/yuzcrt2d)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/yuzcrt2d](https://ggbm.at/yuzcrt2d)</small>

## Exercises

1.  Given $g(x) = 4 - \frac{3}{4}x$,

    <!-- -->

    a.  Determine $g^{-1} (x)$.
    b.  Determine the point where $g(x) = g^{-1} (x)$.

2.  Using the graph of $y = f(x)$ shown below,\
    ![Parabola congruent to y=x^2 vertex (3,-2)](../../../assets/cemc/advanced-functions-and-pre-calculus/37dc778f-exercise2.png)

    <!-- -->

    a.  Determine an equation for $f(x)$.
    b.  Draw the graph of the inverse of $y = f(x)$.
    c.  Determine an equation for the inverse of $y = f(x)$.
    d.  State a possible restriction on the domain of $f(x)$ that will ensure that the inverse of $y = f(x)$ is a function.

3.  Given $f(x) = -x^2 + 6x - 5$,

    <!-- -->

    a.  Determine the vertex of the graph of $y = f(x)$.
    b.  Determine an equation for the inverse of $y = f(x)$.
    c.  State a possible restriction on the domain of $f(x)$ that will ensure that the inverse of $y = f(x)$ is a function.

4.  Given $g(x) = \sqrt{x + 2}$,

    <!-- -->

    a.  Draw the graph of $y = g(x)$ and $y = g^{-1} (x)$.
    b.  Determine the equation of $g^{-1} (x)$.

5.  Given $h(x) = 2^{3 - 2x}$,

    <!-- -->

    a.  Determine the $y$-intercept of the graph of $y = h(x)$.
    b.  Draw a sketch of the graph of $y = h(x)$.
    c.  State the domain and range of the graph of $y = h(x)$.
    d.  Sketch the graph of $y = h^{-1} (x)$.
    e.  State the domain and range of $y = h^{-1} (x)$.

6.  If $f(x) = \dfrac{3x - 7}{x + 1}$,

    <!-- -->

    a.  Determine the equation of $f^{-1} (x)$.
    b.  Show that $f(x) = 3 - \dfrac{10}{x + 1}$.
    c.  State the transformations that can be used to take the graph of $y = \dfrac{1}{x}$ to the graph of $y = f(x)$.
    d.  State the domain and range of $y = f(x).$
    e.  State the domain and range of $y = f^{-1}(x)$.

7.  If $g(x) = \dfrac{4 - 3x}{2}$,

    <!-- -->

    a.  Determine the value of $g(6)$.
    b.  Determine the equation of $g^{-1} (x)$.
    c.  Show that $g\left( g^{-1}(x) \right) = g^{-1} \left( g(x) \right)$.

??? success "Answers"

    1.  <!-- -->

        a.  $g^{-1}(x) = -\frac{4}{3} ( x - 4 ) = \dfrac{16 - 4x}{3}$
        b.  $\left( \frac{16}{7}, \frac{16}{7} \right)$

    2.  <!-- -->

        a.  $f(x) = (x - 3)^2 - 2$
        b.  ![Graph of y=(x-3)^2-2 and its inverse reflected in the line y=x](../../../assets/cemc/advanced-functions-and-pre-calculus/341b7032-answer-solution2b.png)
        c.  The inverse of $y = f(x)$ is $y = \pm \sqrt{x + 2} + 3$
        d.  Two possible domains are $\{ x \mid x \geq 3, x \in \mathbb{R} \}$ and $\{x \mid x \leq 3, x \in \mathbb{R} \}$\
            Range is $\{ y \mid y \geq -2, y \in \mathbb{R} \}$

    3.  <!-- -->

        a.  $\left( 3, 4 \right)$
        b.  The inverse of $f(x)$ is $y = \pm \sqrt{-(x - 4)} + 3$
        c.  Two possible domains are $\{ x \mid x \geq 3, x \in \mathbb{R} \}$ and $\{x \mid x \leq 3, x \in \mathbb{R} \}$\
            Range is $\{ y \mid y \leq 4, y \in \mathbb{R} \}$

    4.  <!-- -->

        a.  ![Graph of g(x)=sqrt(x+2) and its inverse reflected in the line y=x](../../../assets/cemc/advanced-functions-and-pre-calculus/bbb5e53b-answer-solution4a.png)
        b.  $g^{-1}(x) = x^2 - 2, x \geq 0$.

    5.  <!-- -->

        a.  $y$-intercept: $8$
        b.  ![Graph of y=2^(3-2x)](../../../assets/cemc/advanced-functions-and-pre-calculus/da67d44c-answer-solution5b.png)
        c.  Domain: $\{ x \mid x \in \mathbb{R} \}$\
            Range: $\{ y \mid y \gt 0, y \in \mathbb{R} \}$
        d.  ![Graph of y=h(x) and its inverse reflected in the line y=x](../../../assets/cemc/advanced-functions-and-pre-calculus/e603a4af-answer-solution5d.png)
        e.  Domain: $\{ x \mid x \gt 0, x \in \mathbb{R} \}$\
            Range: $\{ y \mid y \in \mathbb{R} \}$

    6.  <!-- -->

        a.  $f^{-1}(x) =\frac{x+7}{3-x}$
        b.  See solutions.
        c.  Vertically stretch about the $x$-axis by a factor of $10$; reflect vertically about the $x$-axis; translate horizontally left $1$ unit; and translate vertically up $3$ units.
        d.  Domain of $f(x)$: $\{ x \mid x \not = -1,\ x \in \mathbb{R} \}$\
            Range of $f(x)$: $\{ y \mid y \not = 3, y \in \mathbb{R} \}$
        e.  Domain of $f^{-1}(x)$: $\{ x \mid x \not = 3,\ x \in \mathbb{R} \}$\
            Range of $f^{-1}(x)$: $\{ y \mid y \not = -1, y \in \mathbb{R} \}$

    7.  <!-- -->

        a.  $-7$
        b.  $g^{-1}(x) = -\dfrac{2x - 4}{3}$
        c.  $g^{-1}\left(g(x)\right)=x$ and $g\left(g^{-1}(x)\right)=x$. This is true for all $x\in\mathbb{R}$ since the domain is $x\in\mathbb{R}$ for both the function and its inverse.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  From the graph, we see $f(x)$ is a quadratic that opens up, with vertex at $(3, -2)$, so its equation is of the form $y = a(x - 3)^2 - 2, a \gt 0$. Note that $(2, -1)$ is also on $f(x)$, so

            $$
            \begin{align*} y &= a(x - 3)^2 - 2 \newline -1 &= a(2 - 3)^2 - 2 \newline -1 &= a - 2 \newline a &= 1 \end{align*}
            $$

            Therefore, $f(x) = (x - 3)^2 - 2$.

        b.  Reflecting the graph of $y = f(x)$ about the line $y = x$, we obtain the graph of the inverse of $y = f(x)$:\
            ![Graph of y=(x-3)^2-2 and its inverse reflected in the line y=x](../../../assets/cemc/advanced-functions-and-pre-calculus/341b7032-answer-solution2b.png)

        c.  Using the equation for $f(x) = (x - 3)^2 - 2$, interchanging $x$ and $y$, and solving for $y$,

            $$
            \begin{align*} x &= (y - 3)^2 - 2 \newline x + 2 &= (y - 3)^2 \newline \pm \sqrt{x + 2} &= y - 3 \newline y &= \pm \sqrt{x + 2} + 3 \end{align*}
            $$

            Therefore, the inverse of $y = f(x)$ is $y = \pm \sqrt{x + 2} + 3$.

        d.  From the graph in part b, we see that the graph of the inverse fails the vertical line test and thus is not a function. This is because $f(x)$ is horizontally symmetric about the vertical line $x = 3$ and so its inverse image will be vertically symmetric about the horizontal line $y = 3$.

            However, if we restrict the domain of $f(x)$ to be either $\{ x \mid x \leq 3, x \in \mathbb{R} \}$ or $\{ x \mid x \geq 3, x \in \mathbb{R} \}$, we eliminate the symmetry and hence the inverse will be a function. In either case, the range of $f(x)$ is $\{ y \mid y \geq -2, y \in \mathbb{R} \}$.

            There are other possible restrictions to the domain of $f(x)$ so that the inverse is a function.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Using knowledge of transformations and the base graph $y = \sqrt{x}$, we can sketch the graph of $g(x) = \sqrt{x + 2}$. Reflecting the graph in the line $y = x$ produces the graph of its inverse. ![Graph of g(x)=sqrt(x+2) and its inverse reflected in the line y=x](../../../assets/cemc/advanced-functions-and-pre-calculus/bbb5e53b-answer-solution4a.png)

        b.  Interchanging $x$ and $y$ in $y = \sqrt{x + 2}$ and solving for $y$,

            $$
            \begin{align*} x &= \sqrt{y + 2} \newline x^2 &= y + 2 \newline y &= x^2 - 2 \end{align*}
            $$

            Since the range of $g(x)$ is the domain of $g^{-1} (x)$, the equation $y = x^2 - 2$ describes $g^{-1} (x)$ only when $x \geq 0$. Therefore, $g^{-1}(x) = x^2 - 2, x \geq 0$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Interchanging $x$ and $y$ and solving for $y$,

            $$
            \begin{align*} x &= \dfrac{3y - 7}{y + 1} \newline xy + x &= 3y - 7 \newline x + 7 &= 3y - xy \newline x + 7 &= y(3 - x) \newline y &= \dfrac{x + 7}{3 - x} \end{align*}
            $$

            Therefore, $f^{-1}(x) = \dfrac{x + 7}{3 - x}$.

        b.  &nbsp;

            $$
            \begin{align*} f(x) &= \dfrac{3x - 7}{x + 1} \newline &= \dfrac{3x + 3 - 10}{x + 1} \newline &= \dfrac{3(x + 1) - 10}{x + 1} \newline &= \dfrac{3(x + 1)}{x + 1} - \dfrac{10}{x + 1} \newline &= 3 - \dfrac{10}{x + 1} \end{align*}
            $$

        c.  Using the equation $f(x) = 3 - \dfrac{10}{x + 1} = -10\left(\dfrac{1}{x + 1}\right) + 3$, the graph of $y = \dfrac{1}{x}$ can be transformed into the graph of $y = f(x)$ by

            <!-- -->

            i.  vertical reflection about the $x$-axis
            ii. vertical stretch about the $x$-axis by factor of $10$
            iii. vertical translation up $3$ units
            iv. horizontal translation left $1$ unit

        d.  From the transformations described in part c, and knowing the domain and range of $y = \dfrac{1}{x}$, the domain of $f(x)$ is

            $$
            \{ x \mid x \neq -1, x \in \mathbb{R}\}
            $$

            and its range is

            $$
            \{ y \mid y \neq 3, y \in \mathbb{R} \}
            $$

        e.  The domain of $f^{-1}(x)$ is the range of $f(x)$, that is,

            $$
            \{ x \mid x \neq 3, x \in \mathbb{R} \}
            $$

            and its range is the domain of $f(x)$, that is,

            $$
            \{ y \mid y \neq -1, y \in \mathbb{R} \}
            $$

    7.  There is no solution provided for this question.
