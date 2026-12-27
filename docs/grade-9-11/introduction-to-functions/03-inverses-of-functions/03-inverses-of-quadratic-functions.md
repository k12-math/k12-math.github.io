---
title: "Lesson 3: Inverses of Quadratic Functions"
source: "https://courseware.cemc.uwaterloo.ca/44/153/assignments/1196"
course: "Introduction to Functions"
---

# Lesson 3: Inverses of Quadratic Functions

## Let's Start Thinking

### Inverse Functions

!!! info ""

    Recall

    The inverse of a function is the relation which undoes the work of the function.

For example, consider $f(x)=3x+1$:

We can visualize this function as a machine.

![An image of a function machine where 2 is the input into f of x equals 3x plus 1 and the output is 7.](../../../assets/cemc/introduction-to-functions/0916aed7-FunctionMachine-3.svg)

Then the inverse of $f$ must be a relation that undoes this work.

![If we input 7 into the inverse of f of x it must output 2.](../../../assets/cemc/introduction-to-functions/bb90e7ea-FunctionMachine-6.svg)

Previously, we have focused mainly on linear functions.

In this lesson, we will spend most of our time looking at quadratic functions and their inverses.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine if the inverse of a function is a function.
    -   Calculate the inverse of a quadratic function algebraically.
    -   Restrict the domain of a quadratic function so that the inverse is a function.

### Try This

The inverse of $f(x) = -2(x-4)^2+7$ is not a function. However, it is possible to restrict the domain of $f(x)$ so that its inverse is a function.

Determine a way to restrict the domain of $f(x)$ so that the inverse of $f(x)$ is a function.

## When Is an Inverse Relation a Function?

### The Vertical Line Test Revisited

!!! info ""

    Recall

    A function is a relation in which each value of the independent variable corresponds to exactly one value of the dependent variable.

The Vertical Line Test is used to determine if a relation, represented graphically, is a function. If there exists a value of $x$ in the domain of the relation for which there are at least two values of $y$, then the relation is not a function. Equivalently, the Vertical Line Test states:

!!! info ""

    Recall

    A graph represents a function if, and only if, there does not exist a vertical line that intersects the graph in more than one point.

### Explore This 1

#### Question — Version 1

Is the inverse of $f(x)$ also a function?

![The function f of x is the horizontal line y equals 4. The inverse function of f of x is the vertical line x equals 4.](../../../assets/cemc/introduction-to-functions/8b81e62a-ET1-VersionA.png)

Use the vertical line test to help determine if the inverse of $f(x)$ is a function.

#### Answer — Version 1

The inverse is not a function.

#### Question — Version 2

Is the inverse of $f(x)$ also a function?

![The function f of x is the parabola y equals x squared. The inverse function of f of x is the parabola x equals y squared.](../../../assets/cemc/introduction-to-functions/34ea0e39-ET1-VersionB.png)

Use the vertical line test to help determine if the inverse of $f(x)$ is a function.

#### Answer — Version 2

The inverse is not a function.

#### Question — Version 3

Is the inverse of $f(x)$ also a function?

![The function f of x is the linear function y equals 3x minus 4. The inverse function of f of x is the linear function y equals open brackets x plus 4 close brackets divided by 3.](../../../assets/cemc/introduction-to-functions/c7dd2592-ET1-VersionC.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

Use the vertical line test to help determine if the inverse of $f(x)$ is a function.

#### Answer — Version 3

The inverse is a function.

#### Interactive Version

[Vertical Line Test](https://www.geogebra.org/m/htxpgymg)

### Explore This 1 Summary

Perhaps you noticed the following in Explore This 1:

<!-- -->

-   When $f(x)$ is a non-horizontal linear function, the inverse of $f(x)$ is a function.
-   When $f(x)$ is a horizontal linear function, the inverse of $f(x)$ is not a function.
-   When $f(x)$ is a quadratic function, the inverse of $f(x)$ is not a function.

### One-to-One and Many-to-One Functions

!!! info ""

    Recall

    A function is one-to-one if each value of the dependent variable corresponds to exactly one value of the independent variable.

    A function is many-to-one if there exists at least one value of the dependent variable that corresponds to different values of the independent variable.

If we think in terms of inputs into the function and outputs of the function:

<!-- -->

-   A function is one-to-one if each output corresponds to exactly one input. Since we are describing a function, it is also true that each input corresponds to exactly one output.
-   A function is many-to-one if there is at least one output that corresponds to more than one input. For instance, the function $f(x)=x^2$ is many-to-one since we can find an output value, say $f(x)=4$, that corresponds to more than one input (since $f(2)=4$ and $f(-2)=4$).

Let's see how this works on a mapping diagram.

**One-to-One,** $f(x)$

![Mapping Diagram of independent variables to dependent variables. 16 maps to 4, 4 maps to 2, 9 maps to 3](../../../assets/cemc/introduction-to-functions/c67d5415-Mapping-Diagram-1.svg)

**Many-to-One, $g(x)$**

![Mapping Diagram of independent variables to dependent variables. negative 3 maps to 9, negative 2 maps to 4, 2 maps to 4](../../../assets/cemc/introduction-to-functions/58461c0c-Mapping-Diagram-2.svg)

Notice that $f(x)$ and $g(x)$ are both functions: each input has exactly one output.

The function $f(x)$ is one-to-one since each value of the dependent variable corresponds to exactly one value of the independent variable.

The function $g(x)$ is many-to-one since there are two input values, $x=2$ and $x=-2$, that map to a single output value, $4$. Thus, there is a value of the dependent variable that corresponds to different values of the independent variable.

Now consider the inverses of $f(x)$ and $g(x)$:

**Inverse of $f(x)$**

![Mapping Diagram of independent variables to dependent variables. 4 maps to 16, 2 maps to 4, 9 maps to 3](../../../assets/cemc/introduction-to-functions/02b3c9d0-Inverse-Mapping-Diagram-1.svg)

**Inverse of $g(x)$**

![Mapping Diagram of independent variables to dependent variables. 9 maps to negative 3, 4 maps to negative 2, 4 maps to 2](../../../assets/cemc/introduction-to-functions/1a76fa34-Inverse-Mapping-Diagram-2.svg)

Notice that the inverse of $f(x)$ is a function since each input has exactly one output. However, the inverse of $g(x)$ is not a function since there is now an input value, $x=4$, that maps to two output values, $2$ and $-2$.

In general, we can state:

!!! info ""

    The inverse of a one-to-one function is a function.

    The inverse of a many-to-one function is not a function.

!!! info ""

    Did You Know?

    We have previously seen that the Vertical Line Test is used to determine if a relation is a function. The Horizontal Line Test is used to determine if a function is a one-to-one function.

Let's continue looking at when the inverse of a function is also a function.

### Example 1

!!! info ""

    For each function, determine if the inverse is also a function.

**Graph A**

![The linear function y equals f of x connects (negative 4, 0) to (0, 2) to (2, 0) to (4, 4).](../../../assets/cemc/introduction-to-functions/f7de72f0-Example1A-1.svg)

**Graph B**

![The function y equals g of x is a square root function originating at the point (5, 0) and passing through the points (6, 1), and (9, 2).](../../../assets/cemc/introduction-to-functions/4e7bfb8f-Example1B-1.svg)

#### Solution — Graph A

To answer part a), let's start by graphing the inverse of $f(x)$.

To graph the inverse, we will interchange the $x$ and $y$-coordinates for several key points along $y = f(x)$.

<!-- -->

-   $(-4,0)$ maps to $(0,-4)$

    ![](../../../assets/cemc/introduction-to-functions/38527d91-Example1A-3.svg)

-   $(0, 2)$ maps to $(2, 0)$

    ![](../../../assets/cemc/introduction-to-functions/161ec66c-Example1A-5.svg)

As we have seen previously, since these points, $(-4, 0)$ and $(0, 2)$, on $f(x)$ are connected by a straight line, the image points, $(0, -4)$ and $(2, 0)$, on the inverse will be as well.

![](../../../assets/cemc/introduction-to-functions/524e9f7a-Example1A-7.svg)

Continuing this process, we get the graph of the inverse as shown.

![The inverse of f of x connects the points (0, negative 4) to (2, 0) to (0, 2) to (4, 4).](../../../assets/cemc/introduction-to-functions/2e7368d4-Example1A-8.svg)

So is the inverse a function? Let's apply the vertical line test.

![The inverse of f of x connects the points (0, negative 4) to (2, 0) to (0, 2) to (4, 4).](../../../assets/cemc/introduction-to-functions/06d302f1-Example1A-9.svg)

If there is a vertical line that crosses the inverse at more than one point, then the inverse is not a function. Indeed consider this line drawn at $x = 1$.

![](../../../assets/cemc/introduction-to-functions/332713e1-Example1A-10.svg)

It crosses the inverse at three points. So the inverse fails the vertical line test. There is an input that has more than one output.

Thus, the inverse in this case is not a function and this is why the notation of $f^{-1}(x)$ has not been used in this question.

Here's an observation that will speed things up significantly for us in these types of questions.

We concluded that the inverse was not a function because the graph of the inverse failed the vertical line test. Here we see again that a vertical line drawn at $x = 1$ crosses the inverse in three places.

![](../../../assets/cemc/introduction-to-functions/265e9897-Example1A-12.svg)

Let's track that back to the original function.

Since $x$ and $y$ interchanged roles,

Checking if a vertical line intersects the inverse graph in more than one point

is equivalent to

Checking if a horizontal line intersects the original function at more than one point.

Take a look at the original function again and consider the horizontal line $y = 1$.

![](../../../assets/cemc/introduction-to-functions/95f743a2-Example1A-14.svg)

Like its vertical line counterpart used on the inverse function, this horizontal line intersects the original function at three points.

#### Solution — Graph B

Let's use this idea to complete graph b).

![The function y equals g of x is a square root function originating at the point (5, 0) and passing through the points (6, 1), and (9, 2).](../../../assets/cemc/introduction-to-functions/4e7bfb8f-Example1B-1.svg)

Is the inverse of this function also a function?

Notice that any horizontal line we draw will intersect the original function at only one point.

![A horizontal line will only cross the function g of x at most once.](../../../assets/cemc/introduction-to-functions/4ba445c9-Example1B-3.svg)

Consequently, the inverse is a function.

We can confirm this by looking at the graph of the inverse and noticing that there are no vertical lines that would intersect the graph in more than one point.

![](../../../assets/cemc/introduction-to-functions/618d9686-Example1B-5.svg)

### Check Your Understanding 1

#### Question — Version 1

Given the graph of $f(x)$ determine if the inverse of $f(x)$ is a function.

![The function y equals f of x is a linear function that crosses the y-intercept at y equals negative 3 and has another point at (2, 1).](../../../assets/cemc/introduction-to-functions/857e25b0-CYU1-VersionA.png)

Seeing the inverse

[:material-image-outline: Figure: The function y equals the inverse of f of x is a linear function that crosses the x-intercept at x equals negative 3 and has another point at (1, 2). (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-03/IF3-03-DTT/CYU1-VersionA-Hint.svg){ .figure-link }

#### Answer — Version 1

The inverse of $f$ is a function.

#### Feedback — Version 1

![A vertical line crosses the inverse function at most once and a horizontal line crosses the function f of x at most once.](../../../assets/cemc/introduction-to-functions/1014b74c-CYU1-VersionA-Solution.png)

The inverse of $f$ is a function. A vertical line cannot be drawn in such a way that it intersects the graph of the inverse in more than one point.

Equivalently, a horizontal line cannot be drawn in such a way that it intersects the graph of $f$ in more than one point.

#### Question — Version 2

Given the graph of $f(x)$ determine if the inverse of $f(x)$ is a function.

![The function y equals f of x is a negative square root function that starts at the point (negative 3, negative 1) and passes through the points (negative 2, negative 3).](../../../assets/cemc/introduction-to-functions/418d5372-CYU1-VersionB.png)

Seeing the inverse

![The inverse of f of x starts at the point (negative 1, negative 3) and passes through the points (negative 3, negative 2).](../../../assets/cemc/introduction-to-functions/f4924f12-CYU1-VersionB-Hint.png)

#### Answer — Version 2

The inverse of $f$ is a function.

#### Feedback — Version 2

![A vertical line crosses the inverse function at most once and a horizontal line crosses the function f of x at most once.](../../../assets/cemc/introduction-to-functions/e08fca82-CYU1-VersionB-Solution.png)

The inverse of $f$ is a function. A vertical line cannot be drawn in such a way that it intersects the graph of the inverse in more than one point.

Equivalently, a horizontal line cannot be drawn in such a way that it intersects the graph of $f$ in more than one point.

#### Question — Version 3

Given the graph of $f(x)$ determine if the inverse of $f(x)$ is a function.

![The function y equals f of x is a downward facing parabola that has its vertex at the point (1, 3) and passes through the point (3, 1).](../../../assets/cemc/introduction-to-functions/a3ec19fe-CYU1-VersionC.png)

Seeing the inverse

![The graph of the inverse of x has the parabola turned on its side opening to the left of the vertex at (3, 1).](../../../assets/cemc/introduction-to-functions/bc22cff9-CYU1-VersionC-Hint.png)

#### Answer — Version 3

The inverse of $f$ is not a function.

#### Feedback — Version 3

![A vertical line at x equals negative 6 crosses the inverse function twice. A horizontal line at x equals negative 6 crosses the original function twice.](../../../assets/cemc/introduction-to-functions/b486ff97-CYU1-VersionC-Solution.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

The inverse of $f$ is not a function. A vertical line can be drawn that intersects the graph of the inverse in more than one point.

Equivalently, a horizontal line can be drawn that intersects the graph of $f$ in more than one point.

#### Interactive Version

[Functions and their Inverses](https://www.geogebra.org/m/kfujsqzs)

## Determining the Inverse of a Quadratic Function Algebraically

Before seeing an example of calculating the inverse of a quadratic function algebraically, recall the following steps used previously to calculate the inverse of a linear function algebraically.

### Steps to Determine an Inverse Algebraically

When $f(x)$ is defined algebraically, the steps to determine its inverse are:

<!-- -->

1.  Rewrite $f(x)$ as $y$.
2.  Write "To determine the inverse, interchange $x$ and $y$:"
3.  Interchange $x$ and $y$.
4.  Rearrange\* the equation to isolate for $y$.
5.  If the inverse is a function, rewrite $y$ as $f^{-1}(x)$.

*In this unit, mainly quadratic and non-horizontal linear functions $f(x)$ are considered; rearrangement is always possible with such functions.

Let's try an example of algebraically finding the inverse of a quadratic relation.

### Example 2

!!! info ""

    Determine the inverse of $f(x) = -2(x-4)^2+7$.

??? success "Solution"

    Here are the steps we will use to determine the inverse of $f(x)$.

    $f(x) =-2(x-4)^{2}+7$

    $y =-2(x-4)^{2}+7$

    <!-- -->

    1.  Rewrite $f(x)$ as $y$.

    2.  Write "To determine the inverse, interchange $x$ and $y$:".

    3.  Interchange $x$ and $y$.

        $x = -2(y-4)^2+7$

        Remember that at this stage the meaning of $y$ has changed. Before this point, $y$ represents $f(x)$. From this point forward, $y$ represents $f$ inverse of $x$. That's why we include this phrase in the solution, interchange $x$ and $y$, to show that we have changed the function.

    4.  Isolate for $y$ using inverse operations.

        We subtract $7$ from both sides.

        $x-7 =-2(y-4)^{2}$

        Then divide both sides by $-2$.

        $(y-4)^{2} =\dfrac{x-7}{-2}$

        We've also switched the left side and right side of the equation at this point, just to get $y$ on the left side.

        Then to get rid of the negative in the denominator, let's multiply numerator and denominator by $-1$.

        $(y-4)^{2} =\dfrac{-x+7}{2}$

        Then we'll take the square root of both sides, remembering to include both the positive and negative square root.

        $y-4 =\pm \sqrt{\dfrac{7-x}{2}}$

        Also, $-x + 7$ has been rewritten in opposite order as $7 - x$.

        Finally, we add $4$ to both sides.

        $y =4 \pm \sqrt{\dfrac{7-x}{2}}$

    5.  In the last step, if the inverse is a function, rewrite $y$ as $f^{-1}(x)$.

        So is $y =4 \pm \sqrt{\dfrac{7-x}{2}}$ a function?

        No, it is not. Because of the $\pm$, there are inputs that have multiple outputs.

        E.g., when $x = -1$, we can evaluate $y$ as shown.

        $\begin{aligned} y &=4 \pm \sqrt{\dfrac{7+1}{2}} \\ &=4 \pm \sqrt{4} \\ &=4 \pm 2 \\ &=2 \text { or } 6 \end{aligned}$

        Therefore, the inverse of $f$ is not a function.

        So we will not use function notation for the inverse.

    Let's look at a graph of $f(x) =-2(x-4)^{2}+7$ and its inverse.

    Since $f(x)$ is written in vertex form, we know that $f(x)$ has vertex $(4, 7)$, it opens down, and it has been stretched vertically by a factor of $2$.

    So here is a graph of $y = f(x)$.

    ![](../../../assets/cemc/introduction-to-functions/fbc4a1e7-Example2-1.svg)

    !!! info ""

        Recall

        To graph the inverse of $f(x)$:

        <!-- -->

        -   Interchange $x$- and $y$-coordinates of the graph of $y=f(x)$
        -   OR, equivalently
        -   Reflect $y=f(x)$ in $y=x$

    In this particular example, we could also graph the inverse directly, using the equation of the inverse we found previously. This would require that we would graph two square root functions.

    We'll proceed now by reflecting $y = f(x)$ in the line $y = x$.

    ![](../../../assets/cemc/introduction-to-functions/492517dc-Example2-3.svg)

    The vertex of $y = f(x)$, $(4, 7)$, will map to $(7, 4)$ and this will be the vertex of our reflected parabola.

    ![](../../../assets/cemc/introduction-to-functions/4b0ba5d4-Example2-4.svg)

    We could use the equation to see that two points on $y = f(x)$ are $(2, -1)$, and $(6, -1)$.

    ![](../../../assets/cemc/introduction-to-functions/60849718-Example2-5.svg)

    These map to $(-1, 2)$, and $(-1, 6)$ on the inverse.

    ![](../../../assets/cemc/introduction-to-functions/d59b698d-Example2-6.svg)

    Here are two other points on the original function and their images on the inverse.

    ![The points (1, negative 11) and (7, negative 11) are highlighted on the original function. On the inverse function they are transformed to (negative 11, 1) and (negative 11, 7) respectively.](../../../assets/cemc/introduction-to-functions/972b460c-Example2-8.svg)

    So we begin to see that the inverse is a parabola opening to the left.

    ![](../../../assets/cemc/introduction-to-functions/0d35de64-Example2-9.svg)

    Notice that the inverse does not pass the vertical line test.

    ![At x equals negative 9, a vertical line crosses the inverse function at two points.](../../../assets/cemc/introduction-to-functions/2b0f9207-Example2-10.svg)

    That's expected, since we already saw that the inverse is not a function.

### Check Your Understanding 2

#### Question

Determine the inverse of $f(x)=-2(x+3)^2 +3$.

??? success "Answer"

    $y = -3 \pm \sqrt{\dfrac{x-3}{-2}}$

    **Feedback**

    $\begin{aligned} f(x) &=-2(x+3)^2 +3 \\ y&=-2(x+3)^2 +3 \end{aligned}$

    To determine the inverse, interchange $x$ and $y$:

    $\begin{aligned} x &=-2(y+3)^2 +3 \\ x-3 &=-2(y+3)^2 \\ -2(y+3)^2 &= x-3 \\ (y+3)^2 &= \dfrac{x-3}{-2} \\ y+3 &= \pm \sqrt{\dfrac{x-3}{-2}} \\ y &= -3 \pm \sqrt{\dfrac{x-3}{-2}} \end{aligned}$

### Example 3

!!! info ""

    Determine the inverse of each function.

    <!-- -->

    a.  $f(x)=3(x-4)(x+2)$
    b.  $g(x)=3x^2-6x-24$

#### Solution — Part A

We will need to interchange $x$ and $y$ to determine an equation for the inverse. If we interchange variables in the equation $y=3(x-4)(x+2)$, we arrive at $x=3(y-4)(y+2)$.

Solving this equation for $y$ is very challenging; a better approach is to write $f(x)$ in vertex form before interchanging $x$ and $y$.

We proceed using these two stages:

<!-- -->

-   Stage 1: Convert to vertex form
-   Stage 2: Determine the inverse

**Stage 1: Convert to vertex form**

Since $f(x)=3(x-4)(x+2)$ is written in factored form, we observe that

<!-- -->

-   The zeros are $4$ and $-2$.

-   The axis of symmetry, which lies halfway between the zeros, is $x=1$.

-   The $y$-coordinate of the vertex is $f(1)$ where

    $\begin{aligned} f(x)&=3(x-4)(x+2)\\ f(1)&=3(1-4)(1+2)\\ &= -27\\ \end{aligned}$

-   The vertex is $(1,-27)$.

Therefore, the vertex form equation is $f(x)=3(x-1)^2-27$ (since $a=3$ is the same in both factored form and vertex form).

**Stage 2: Determine the inverse**

$\begin{aligned} f(x)&=3(x-1)^2-27\\ y&=3(x-1)^2-27\\ \end{aligned}$

To determine the inverse, interchange $x$ and $y$:

$\begin{aligned} x&=3(y-1)^2-27\\ x+27&=3(y-1)^2\\ (y-1)^2&=\dfrac{x+27}{3}\\ y-1&=\pm\sqrt{\dfrac{x+27}{3}}\\ y&=1\pm\sqrt{\dfrac{x+27}{3}} \end{aligned}$

Therefore, the inverse of $f(x)=3(x-4)(x+2)$ is given by $y = 1\pm\sqrt{\dfrac{x+27}{3}}$.

#### Solution — Part B

Determine the inverse of $g(x)=3x^2-6x-24$.

We proceed using these two stages:

<!-- -->

-   Stage 1: Convert to vertex form
-   Stage 2: Determine the inverse

**Stage 1: Convert to vertex form**

Since $g(x)$ is written in standard form, we will convert it to vertex form by completing the square:

<!-- -->

1.  Common factor $a$ from the $x^2$- and $x$-terms.
2.  Determine the value that completes the square. Add and subtract this value inside the bracket.
3.  Factor the perfect square.
4.  Distribute $a$.
5.  Combine constant terms.

$\begin{aligned} g(x)&=3x^2-6x-24\\ &=3(x^2-2x)-24\\ &=3(x^2-2x+1-1)-24\\ &=3[(x-1)^2-1]-24\\ &= 3(x-1)^2-3-24\\ &= 3(x-1)^2-27 \end{aligned}$

**Stage 2: Determine the inverse**

Notice that $g(x)$ is the same function as in part (a). Therefore, the inverse of $g(x)=3x^2-6x-24$ is given by $y = 1\pm\sqrt{\dfrac{x+27}{3}}$.

## Restricting the Domain of a Quadratic Function

### Terminology

!!! info ""

    The left arm of a parabola opening up or down, is the piece of the parabola including the vertex and all points to the left of the vertex.

    The right arm of a parabola opening up or down, is the piece of the parabola including the vertex and all points to the right of the vertex.

![The left arm of the function y equals x squared is the piece with the domain restricted to x less than or equal to 0.](../../../assets/cemc/introduction-to-functions/743914fc-LeftRightTerminalArms-1.svg)

Left arm of a parabola

![The right arm of the function y equals x squared is the piece with the domain restricted to x greater than or equal to 0.](../../../assets/cemc/introduction-to-functions/c27600b0-LeftRightTerminalArms-2.svg)

Right arm of a parabola

We similarly can speak of the upper arm and lower arm of a parabola opening to the left or to the right.

![The upper arm of the function x equals y squared is the function y equals the square root of x.](../../../assets/cemc/introduction-to-functions/af0af1aa-UpDownTerminalArms-1.svg)

Upper arm of a parabola

![The lower arm of the function x equals y squared is the function y equals the negative square root of x.](../../../assets/cemc/introduction-to-functions/dda67efe-UpDownTerminalArms-2.svg)

Lower arm of a parabola

As we move on to restricting the domain of a quadratic function so that the inverse is a function, let's revisit the Try This problem presented at the beginning of this lesson.

### Try This Revisited

!!! info ""

    The inverse of $f(x) = -2(x-4)^2+7$ is not a function. However, it is possible to restrict the domain of $f(x)$ so that its inverse is a function. Determine a way to restrict the domain of $f(x)$ so that the inverse of $f(x)$ is a function.

??? success "Solution"

    In a previous example, we found this graph of $y = f(x)$ and its inverse.

    ![](../../../assets/cemc/introduction-to-functions/ef7695c4-TTPR-2.svg)

    The inverse of $f(x)$ is not a function since it fails the Vertical Line Test.

    ![At x equals negative 1, a vertical line crosses the inverse of f of x at (negative 1, 2) and (negative 1, 6).](../../../assets/cemc/introduction-to-functions/0e3c850c-TTPR-4.svg)

    For example, the points $(-1,2)$ and $(-1,6)$ both satisfy the inverse relation.

    We found earlier that an equation for the inverse is $y=4\pm\sqrt{\dfrac{7-x}{2}}$.

    We also see from the equation that this relation is not a function. The $\pm$ gives two different outputs for many inputs.

    This relation is the union of two separate functions

    ${y=4 + \sqrt{\dfrac{7-x}{2}}}$

    ${y=4 - \sqrt{\dfrac{7-x}{2}}}$

    The equation with the plus sign corresponds to the upper arm of the parabola, and the equation with the minus sign generates the lower arm of the parabola.

    ![](../../../assets/cemc/introduction-to-functions/8425d234-TTPR-6.svg)

    ![](../../../assets/cemc/introduction-to-functions/38d465de-TTPR-7.svg)

    You can check this by substituting $x = -1$ into each equation to see which equation generates $2$, and which equation generates $6$.

    Now remember the goal of this try this.

    ![](../../../assets/cemc/introduction-to-functions/3699817d-TTPR-3.svg)

    We're trying to find a restricted domain of the original function, so that the inverse function is indeed a function.

    ![The upper arm of the inverse function denoted as y equals 4 plus the square root of open bracket 7 minus x close bracket over 2 close bracket.](../../../assets/cemc/introduction-to-functions/d4d5a888-TTPR-8.svg)

    So if we were to only have this part of the inverse, then the inverse would be a function. So let's reverse engineer that to see which section of $y = f(x)$ corresponds to this part of the inverse.

    If we reflect this upper arm in the line $y = x$, then we arrive at the right arm of $y = f(x)$.

    ![](../../../assets/cemc/introduction-to-functions/5a74716d-TTPR-9B.svg)

    Therefore, if we restrict the domain of $f(x)$ to include only the right arm, then the inverse consists only of the upper arm, so that it is a function.

    The domain that generates the right arm of $y = f(x)$ is $D=\{x\in \mathbb{R} \mid x\ge 4 \}$.

    Alternatively, we could also plan to restricted domain on $f(x)$, so that only the lower arm of the inverse relation parabola remains.

    ![](../../../assets/cemc/introduction-to-functions/e5006dd0-TTPR-10B.svg)

    This corresponds to the domain that retains only the left arm of $f(x)$.

    In that case, $D= \{x\in \mathbb{R} \mid x\le 4 \}$.

    Thus, we have two possible restricted domains of $f(x)$, that ensure that the inverse is a function.

    ![](../../../assets/cemc/introduction-to-functions/eef034d9-TTPR-12.svg)

    This restricted domain corresponds to the right arm of $f(x)$ in the upper arm of the inverse. So if $f(x)$ is restricted or limited to this domain, then its inverse is a function.

    Notice that, as we have seen previously the domain of $f(x)$, is the range of the inverse of $f(x)$.

    ![](../../../assets/cemc/introduction-to-functions/43ddc7ae-TTPR-13.svg)

    Likewise, this domain corresponds to the left arm of $f(x)$ and the lower arm of the inverse.

    Again, the domain of $f(x)$ is the same as the range of the inverse.

    There are other restricted domains that ensure that the inverse is a function but these are the only two that retain one complete arm of the parabola.

    ![](../../../assets/cemc/introduction-to-functions/23465242-TTPR-14.svg)

    By ensuring that one complete arm of the inverse is retained, we keep as many key features of the parabola as possible, while also ensuring that the inverse is a function.

    This will always be the intention in these questions.

### Restricting the Domain of a Quadratic Function

Suppose a quadratic function $f(x)=ax^2+bx+c$ has vertex $(h,k)$. Then, the inverse of $f(x)$ is not a function.

However, if the domain of $f(x)$ is restricted to either $D=\{x\in\mathbb{R} \mid x \ge h\}$ or $D=\{x\in\mathbb{R} \mid x \le h\}$ then, the inverse

<!-- -->

-   is a function, and
-   will contain one full arm of the parabola.

### Example 4

!!! info ""

    For each function, restrict the domain of the function so that the inverse is a function and contains one complete arm of the parabola.

    <!-- -->

    a.  $f(x)=-\dfrac15(x+3)(x-5)$
    b.  $g(x)=x^2+6x+4$

#### Solution — Part A

Since $f(x)=-\dfrac15(x+3)(x-5)$ is in factored form, we observe that:

<!-- -->

-   The zeros are $-3$ and $5$.
-   The axis of symmetry, which lies halfway between the zeros, is $x=1$.
-   The $x$-coordinate of the vertex is $1$ since the vertex lies on the axis of symmetry.

Therefore, either $D=\{x\in\mathbb{R} \mid x\ge1\}$ or $D=\{x\in\mathbb{R} \mid x\le1\}$ is a restricted domain that ensures the inverse is a function and contains one complete arm of the parabola.

![The graph of f of x with the domain restricted to x greater than or equal to 1. The inverse is now a function where y is greater than or equal to 1.](../../../assets/cemc/introduction-to-functions/b2e51fbf-Example4A-1.svg)

$D=\{x\in\mathbb{R} \mid x\ge1\}$

![The graph of f of x with the domain restricted to x less than or equal to 1. The inverse is now a function where y is less than or equal to 1.](../../../assets/cemc/introduction-to-functions/ba974cf2-Example4A-2.svg)

$D=\{x\in\mathbb{R} \mid x\le1\}$

#### Solution — Part B

Since $g(x)=x^2+6x+4$ is in standard form, we first convert it to vertex form by completing the square:

$\begin{aligned} g(x)&=x^2+6x+4\\ &=x^2+6x+9-9+4\\ &=(x+3)^2-5\\ \end{aligned}$

The vertex of $g(x)$ is $(-3,-5)$.

Therefore, either $D=\{x\in\mathbb{R} \mid x\ge-3\}$ or $D=\{x\in\mathbb{R} \mid x\le-3\}$ is a restricted domain that ensures the inverse is a function and contains one complete arm of the parabola.

![The graph of g of x with the domain restricted to x greater than or equal to negative 3. The inverse is now a function where y is greater than or equal to negative 3.](../../../assets/cemc/introduction-to-functions/1942ecd2-Example4B-1.svg)

$D=\{x\in\mathbb{R} \mid x\ge{-3}\}$

![The graph of g of x with the domain restricted to x less than or equal to negative 3. The inverse is now a function where y is greater than or equal to negative 3.](../../../assets/cemc/introduction-to-functions/fe1155b9-Example4B-2.svg)

$D=\{x\in\mathbb{R} \mid x\le{-3}\}$

### Check Your Understanding 3

#### Question — Version 1

Restrict the domain of $f(x) = 2(x+4)(x-6)$ so that the inverse is a function and contains one complete arm of the parabola.

Domain is $D=\{x \in \mathbb{R} \mid x \le a \}$ or $D=\{x \in \mathbb{R} \mid x\ge b\}$.

#### Answer — Version 1

The two possible domain restrictions are $D=\{x\in\mathbb{R} \mid x\ge 1\}$ or $D=\{x\in\mathbb{R} \mid x\le 1\}$.

#### Feedback — Version 1

Since $f(x) = 2(x+4)(x-6)$ is in factored form, we observe that:

<!-- -->

-   The zeros are $-4$ and $6$.
-   The axis of symmetry, which lies halfway between the zeros, is $x=1$.
-   The $x$-coordinate of the vertex is $1$ since the vertex lies on the axis of symmetry.

Therefore, either $D=\{x\in\mathbb{R} \mid x\ge 1\}$ or $D=\{x\in\mathbb{R} \mid x\le 1\}$ are restricted domains that ensure the inverse is a function and contains one complete arm of the parabola.

#### Question — Version 2

Restrict the domain of $f(x) = -3(x+2)^2 - 3$ so that the inverse is a function and contains one complete arm of the parabola.

Domain is $D=\{x \in \mathbb{R} \mid x \le a \}$ or $D=\{x \in \mathbb{R} \mid x\ge b\}$.

#### Answer — Version 2

The two possible domain restrictions are $D=\{x\in\mathbb{R} \mid x\ge -2\}$ or $D=\{x\in\mathbb{R} \mid x\le -2\}$.

#### Feedback — Version 2

Since $f(x) = -3(x+2)^2 - 3$ is in vertex form, we observe that:

<!-- -->

-   The vertex is $(-2, -3)$.
-   Specifically, the $x$-coordinate of the vertex is $-2$.

Therefore, either $D=\{x\in\mathbb{R} \mid x\ge -2\}$ or $D=\{x\in\mathbb{R} \mid x\le -2\}$ are restricted domains that ensure the inverse is a function and contains one complete arm of the parabola.

#### Question — Version 3

Restrict the domain of $f(x) = 2x^2 + 16x -2$ so that the inverse is a function and contains one complete arm of the parabola.

Domain is $D=\{x \in \mathbb{R} \mid x \le a \}$ or $D=\{x \in \mathbb{R} \mid x\ge b\}$.

#### Answer — Version 3

The two possible domain restrictions are $D=\{x\in\mathbb{R} \mid x\ge -4\}$ or $D=\{x\in\mathbb{R} \mid x\le -4\}$.

#### Feedback — Version 3

Since $f(x) = 2x^2 + 16x -2$ is in standard form, we first convert it to vertex form by completing the square:

$\begin{aligned} f(x)&= 2x^2 + 16x -2\\ &=2(x^2 + 8x) -2 \\ &=2(x^2 +8x +16 -16) - 2\\ &=2[(x+4)^2 - 16] -2\\ &=2(x+4)^2 - 32-2\\ &=2(x+4)^2 - 34 \end{aligned}$

The vertex of $f(x)$ is $(-4, -34)$.

Therefore, either $D=\{x\in\mathbb{R} \mid x\ge -4\}$ or $D=\{x\in\mathbb{R} \mid x\le -4\}$ are restricted domains that ensure the inverse is a function and contains one complete arm of the parabola.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we studied functions whose inverses are not functions. We determined the following things.

    <!-- -->

    -   The inverse of a one-to-one function is a function but the inverse of a many-to-one function is not a function.

    -   The inverse of a quadratic function, $f(x)$, is not a function.

        <!-- -->

        -   The equation for the inverse relation can be found algebraically by first interchanging $x$ and $y$. It is best to work from vertex form.

        -   The domain of $f(x)$ can be restricted such that the inverse is a function. For a quadratic function with vertex $(h,k)$, there are two ways to restrict the domain such that the inverse is a function and contains one full arm of the parabola:

            $D=\{x\in\mathbb{R} \mid x \ge h\}$ or $D=\{x\in\mathbb{R} \mid x \le h\}$

### Take It With You

$f(x)=\sin(x)$ is a function, but its inverse is not a function. In other words, $f(x)$ is a many-to-one function.

See if you can find a way to restrict the domain of $f(x)$ such that

<!-- -->

-   key features of the graph of $y=f(x)$ are retained, yet
-   the inverse is a function.

If you are not already familiar with the graph of $y=\sin(x)$, you will likely need to use graphing technology to begin this question.

## Explore This 1

### Explore This 1

#### This review item is taken from* When is an Inverse Relation a Function?

<div class="applet" style="aspect-ratio: 822 / 476"><iframe src="https://www.geogebra.org/material/iframe/id/htxpgymg/width/822/height/476/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/htxpgymg)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/htxpgymg](https://ggbm.at/htxpgymg)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* When is an Inverse Relation a Function?

<div class="applet" style="aspect-ratio: 801 / 450"><iframe src="https://www.geogebra.org/material/iframe/id/kfujsqzs/width/801/height/450/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/kfujsqzs)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/kfujsqzs](https://ggbm.at/kfujsqzs)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Determining the Inverse of a Quadratic Function Algebraically.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Restricting the Domain of a Quadratic Function.

## Exercises

1.  For each function, state whether the inverse is also a function.

    <!-- -->

    a.  ![A line passing through the points (0,0) and (negative 1, 1).](../../../assets/cemc/introduction-to-functions/77405338-Q1-1.svg)
    b.  ![A function composed of a positive and negative square root function joined at the origin.](../../../assets/cemc/introduction-to-functions/84621636-Q1-2.svg)
    c.  ![For x less than or equal to negative 3, the function is a horizontal line at y= negative 3. For x between negative 3 and 3, the function is the line y = x and for x greater than or equal to 3 the function is the horizontal line y = 3.](../../../assets/cemc/introduction-to-functions/fd767298-Q1-3.svg)
    d.  ![The rational function 1 over x.](../../../assets/cemc/introduction-to-functions/9a6967c3-Q1-4.svg)
    e.  ![The absolute value function.](../../../assets/cemc/introduction-to-functions/f1932477-Q1-5.svg)
    f.  ![The cubic function y = x cubed.](../../../assets/cemc/introduction-to-functions/2b5d6219-Q1-6.svg)

2.  Determine the equation(s) for the inverse of each function.

    <!-- -->

    a.  $f(x)=x^2-3$
    b.  $g(x)=(x-2)^2$
    c.  $h(x)=3(x+5)^2-9$
    d.  Determine a restricted domain of $h(x)$ so that the inverse of $h(x)$ is a function that consists of one complete arm of the parabola. Also state which branches correspond to each other on the original function and its inverse.

3.  For a cube, the surface area is given by $f(x)=6x^2$, where $x$ is the side length of the cube.

    <!-- -->

    a.  State the domain and range of $f(x)$.
    b.  Is the inverse of $f(x)$ a function?
    c.  Determine the inverse $f(x)$.

4.  <!-- -->

    a.  Determine the equation for the inverse of $f(x)=x^2-6x+2$.
    b.  Determine the equation for the inverse of $g(x)=(5x-1)^2-6(5x-1)+2$.

5.  <!-- -->

    a.  Determine the equation for the inverse of $g(x)=\dfrac13(x-5)(x+1)$.
    b.  Determine a restricted domain of $g(x)$ so that the inverse of $g(x)$ is a function that consists of one complete arm of the parabola.

6.  <!-- -->

    a.  Determine the inverse of $f(x)=a(x-r)(x-s)$, where $a,r,s \in \mathbb{R}$.
    b.  Use the formula in part a) to verify the result in Exercise 5a.

7.  Recall that an invariant point is a point that maps to itself under a transformation. Determine the invariant point(s) when $f(x)=\dfrac12(x-4)^2-8$ is reflected in the line $y=x$.

8.  Determine the inverse of $f(x)=2 \sqrt{x-3}+5$.

??? success "Answers"

    1.  <!-- -->

        a.  Yes
        b.  No
        c.  No
        d.  Yes
        e.  No
        f.  Yes

    2.  <!-- -->

        a.  $y=\pm \sqrt{x+3}$

        b.  $y= 2 \pm \sqrt{x}$

        c.  $y = -5\pm \sqrt{\dfrac{x+9}{3}}$

        d.  The two possible domains are:

            <!-- -->

            -   $D_h = \{x \in \mathbb{R} \mid x \ge -5\}$ (corresponding to the right branch of $y=h(x)$ and the upper branch of the graph of the inverse)
            -   $D_h = \{x \in \mathbb{R} \mid x \le -5\}$ (corresponding to the left branch of $y=h(x)$ and the lower branch of the graph of the inverse)

    3.  <!-- -->

        a.  $D_f=\{x \in \mathbb{R} \mid x \gt 0 \}$; $R_f = \{y \in \mathbb{R} \mid y \gt 0 \}$
        b.  Yes\. (In this case, the inverse of the quadratic $f(x)$ is a function because the context restricts the domain of $f(x)$ so that $f(x)$ is a one-to-one function).
        c.  $f^{-1}(x)=\sqrt{\dfrac{x}{6}}$

    4.  <!-- -->

        a.  $y = 3\pm \sqrt{x+7}$
        b.  $y = \dfrac{4 \pm \sqrt{x+7}}{5}$ or $y = \dfrac45 \pm \dfrac{\sqrt{x+7}}{5}$

    5.  <!-- -->

        a.  $y=2 \pm \sqrt{3x+9}$
        b.  $D_g = \{x \in \mathbb{R} \mid x \ge 2\}$ or $D_g = \{x \in \mathbb{R} \mid x \le 2\}$

    6.  <!-- -->

        a.  $y = \dfrac{r+s}{2}\pm \sqrt{\dfrac{x}{a} + \dfrac{(r-s)^2}{4}}\\$
        b.  See Solutions for the verfication.

    7.  $(0,0)$ and $(10,10)$

    8.  $y= \dfrac{1}{4}(x-5)^2+3$ with domain $D_\text{inverse} = \{x \in \mathbb {R} \mid x \ge 5\}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The function $f(x)=x^2-3$ can be written as $y=x^2-3$.

            To determine the inverse, interchange $x$ and $y$:

            $\begin{aligned} x &= y^2-3\\ y^2 &= x+3\\ y &= \pm \sqrt{x+3} \end{aligned}$

            Therefore, the inverse of $f(x)$ is given by $y=\pm \sqrt{x+3}$.

        b.  The function $g(x)=(x-2)^2$ can be written as $y=(x-2)^2$.

            To determine the inverse, interchange $x$ and $y$:

            $\begin{aligned} x &= (y-2)^2\\ y-2 &= \pm \sqrt{x}\\ y &= 2 \pm \sqrt{x} \end{aligned}$

            Therefore, the inverse of $g(x)$ is given by $y= 2 \pm \sqrt{x}$.

        c.  The function $h(x)=3(x+5)^2-9$ can be written as $y=3(x+5)^2-9$.

            To determine the inverse, interchange $x$ and $y$:

            $\begin{aligned} x &= 3(y+5)^2-9\\ 3(y+5)^2 &= x+9\\ (y+5)^2 &= \dfrac{x+9}{3}\\ y+5 &= \pm \sqrt{\dfrac{x+9}{3}}\\ y &= -5\pm \sqrt{\dfrac{x+9}{3}}\\ \end{aligned}$

            Therefore, the inverse of $h(x)$ is given by $y = -5\pm \sqrt{\dfrac{x+9}{3}}$.

        d.  To restrict the domain of $h(x)$ so that the inverse of $h(x)$ is a function that consists of one complete arm of the parabola, we choose a domain of the original function, $h(x)$, that corresponds to one complete arm of $y=h(x)$.

            Since $h(x)=3(x+5)^2-9$ is written in vertex form, the vertex is $(-5,~-9)$.

            Therefore, one possible restricted domain of $h(x)$ is $D_h = \{x \in \mathbb{R} \mid x \ge -5\}$; this corresponds to the right branch of $y=h(x)$ and the upper branch of the graph of the inverse.

            The only other possible restricted domain that satisfies the given conditions is $D_h = \{x \in \mathbb{R} \mid x \le -5\}$; this corresponds to the left branch of $y=h(x)$ and the lower branch of the graph of the inverse.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  We complete the square to write $f(x)=x^2-6x+2$ in vertex form:

            $\begin{aligned} f(x) &= x^2-6x+2\\ &= x^2-6x+9-9+2\\ &= (x-3)^2-7 \end{aligned}$

            Thus, the function $f(x)=x^2-6x+2$ can be written as $y=(x-3)^2-7$.

            To determine the inverse, interchange $x$ and $y$:

            $\begin{aligned} x &= (y-3)^2-7\\ (y-3)^2 &= x+7\\ y-3 &= \pm \sqrt{x+7}\\ y &= 3 \pm \sqrt{x+7} \end{aligned}$

            Therefore, the inverse of $f(x)$ is given by $y = 3\pm \sqrt{x+7}$

        b.  Consider $f(x)=x^2-6x+2$ from part a) of this question and $g(x)=(5x-1)^2-6(5x-1)+2$.

            Notice that $g(x) = f(5x-1)$. From part a), we have $f(x)=(x-3)^2-7$ so that:

            $\begin{aligned} g(x) &= f(5x-1)\\ &= [(5x-1)-3]^2-7\\ &= (5x-4)^2-7 \end{aligned}$

            Thus, the function $g(x)=(5x-1)^2-6(5x-1)+2$ can be written as $y=(5x-4)^2-7$.

            To determine the inverse, interchange $x$ and $y$:

            $\begin{aligned} x &= (5y-4)^2-7\\ (5y-4)^2 &= x+7\\ 5y-4 &= \pm \sqrt{x+7}\\ 5y &= 4 \pm \sqrt{x+7}\\ y &= \dfrac{4 \pm \sqrt{x+7}}{5}\\ \end{aligned}$

            Therefore, the inverse of $g(x)$ is given by $y = \dfrac{4 \pm \sqrt{x+7}}{5}$ or, equivalently, $y = \dfrac45 \pm \dfrac{\sqrt{x+7}}{5}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  We begin by writing $f(x)$ in vertex form. Since $f(x)=a(x-r)(x-s)$ is written in factored form, we determine that the graph of $y=f(x)$ has

            <!-- -->

            -   zeros $r$ and $s$,
            -   axis of symmetry $x=\dfrac{r+s}{2}$,
            -   and vertex $\left( \dfrac{r+s}{2},- \dfrac{a}{4}(r-s)^2 \right)$ since:

            $\begin{aligned} f(x) &= a(x-r)(x-s)\\ f\left(\dfrac{r+s}{2}\right)&= a \left(\dfrac{r+s}{2}-r \right) \left(\dfrac{r+s}{2}-s \right)\\ &= a \left(\dfrac{r+s}{2}-\dfrac{2r}{2} \right) \left(\dfrac{r+s}{2}-\dfrac{2s}{2} \right)\\ &= a \left(\dfrac{s-r}{2}\right) \left(\dfrac{r-s}{2} \right)\\ &= -a \left(\dfrac{r-s}{2}\right) \left(\dfrac{r-s}{2} \right)\\ &= -\dfrac{a}{4} (r-s)^2 \end{aligned}$

            Since the vertex of $f(x)$ is $\left( \dfrac{r+s}{2},- \dfrac{a}{4}(r-s)^2 \right)$, $f(x)$ can be written as $y=a\left(x-\dfrac{r+s}{2} \right)^2-\dfrac{a}{4}(r-s)^2$.

            To determine the inverse, interchange $x$ and $y$:

            $\begin{aligned} x &= a\left(y-\dfrac{r+s}{2} \right)^2-\dfrac{a}{4}(r-s)^2\\ a\left(y-\dfrac{r+s}{2} \right)^2 &= x + \dfrac{a}{4}(r-s)^2\\ \left(y-\dfrac{r+s}{2} \right)^2 &= \dfrac{x}{a} + \dfrac{1}{4}(r-s)^2\\ y-\dfrac{r+s}{2} &= \pm \sqrt{\dfrac{x}{a} + \dfrac{(r-s)^2}{4}}\\ y &= \dfrac{r+s}{2}\pm \sqrt{\dfrac{x}{a} + \dfrac{(r-s)^2}{4}}\\ \end{aligned}$

            Therefore, the inverse of $f(x)$ is given by $y = \dfrac{r+s}{2}\pm \sqrt{\dfrac{x}{a} + \dfrac{(r-s)^2}{4}}\\$.

        b.  In Exercise 5a, we could determine that the inverse of $g(x)=\dfrac13(x-5)(x+1)$ is given by $y=2 \pm \sqrt{3x+9}$.

            The result from part a) of this Exercise states that the inverse of $f(x)=a(x-r)(x-s)$ is given by $y = \dfrac{r+s}{2}\pm \sqrt{\dfrac{x}{a} + \dfrac{(r-s)^2}{4}}\\$.

            Applying this result with $a=\dfrac13$, $r=5$, and $s=-1$:

            $\begin{aligned} y &= \dfrac{5-1}{2}\pm \sqrt{\dfrac{x}{1/3} + \dfrac{(5+1)^2}{4}}\\ &= 2 \pm \sqrt{3x + 9} \end{aligned}$

            This is the same result as in Exercise 5a, so that we have verified the formula found in part a) for this particular example.

    7.  There is no solution provided for this question.

    8.  The function $f(x)=2 \sqrt{x-3}+5$ can be written as $y = 2 \sqrt{x-3}+5$. Note that this function is defined only on the domain $D_f=\{x \in \mathbb{R} \mid x \ge 3\}$.

        Furthermore, the range of $f(x)$ is $R_f=\{ y \in \mathbb{R} \mid y \ge 5 \}$ since $\sqrt{x-3} \ge 0$ for all $x \in D_f$. Thus, the domain of the inverse must be $D_\text{inverse} = \{x \in \mathbb {R} \mid x \ge 5\}$.

        To determine the inverse, interchange $x$ and $y$:

        $\begin{aligned} x &= 2 \sqrt{y-3}+5\\ 2 \sqrt{y-3} &= x-5\\ \sqrt{y-3} &= \dfrac{1}{2}(x-5)\\ y-3 &= \dfrac{1}{4}(x-5)^2\\ y &= \dfrac{1}{4}(x-5)^2 + 3\\ \end{aligned}$

        Therefore, it appears that the inverse of $f(x)=2 \sqrt{x-3}+5$ is given by $y= \dfrac{1}{4}(x-5)^2+3$. But, this is not possible since we know that

        <!-- -->

        -   $y= \dfrac{1}{4}(x-5)^2+3$ is a parabola opening up so it has two arms, and
        -   $y=f(x)=2 \sqrt{x-3}+5$ is a transformed square root function so it has one arm.

        Since $y=f(x)$ and its inverse are reflections in the line $y=x$, it is not possible for them to be different shapes.

        Recall, however, that we stated that the domain of the inverse of $f(x)$ is $D_\text{inverse} = \{x \in \mathbb {R} \mid x \ge 5\}$. Since the axis of symmetry of $y= \dfrac{1}{4}(x-5)^2+3$ is $x=5$, this domain retains exactly one complete arm of $y= \dfrac{1}{4}(x-5)^2+3$, the arm that is a reflection of $y=f(x)$ in the line $y=x$.

        Therefore, the inverse of $f(x)=2 \sqrt{x-3}+5$ is given by $y= \dfrac{1}{4}(x-5)^2+3$ with domain $D_\text{inverse} = \{x \in \mathbb {R} \mid x \ge 5\}$.
