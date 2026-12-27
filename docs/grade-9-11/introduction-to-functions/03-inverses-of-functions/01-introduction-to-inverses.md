---
title: "Lesson 1: Introduction to Inverses"
source: "https://courseware.cemc.uwaterloo.ca/44/153/assignments/1194"
course: "Introduction to Functions"
---

# Lesson 1: Introduction to Inverses

## Let's Start Thinking

### Celsius and Fahrenheit

Perhaps you are familiar with two units for measuring temperature:

<!-- -->

-   $^\circ$C (degrees Celsius), one of the metric units for temperature, and
-   $^\circ$F (degrees Fahrenheit), the imperial unit for temperature.

If you ever want to make a quick conversion between temperatures without needing a calculator, there is an approximate rule that you can use:

> *Double the Celsius temperature and add $\textit{30}$ to determine the Fahrenheit temperature.*

We have seen previously that a rule like this is mathematically a function. The input is the Celsius temperature and the output is the Fahrenheit temperature.

![The function machine showing that temperature in Celsius is converted to temperature in Fahrenheit by doubling the Celsius temperature and adding 30.](../../../assets/cemc/introduction-to-functions/be8c3b86-TempMachine-3.svg)

**Key Question**: How do we rewrite a function so that the input and output switch?

In this example, that would help us convert Fahrenheit to Celsius, opposite of how the rule is currently written.

![The function machine takes temperature in Fahrenheit as the input and outputs temperature in Celsius.The machine has a question mark where the rule would be for this conversion.](../../../assets/cemc/introduction-to-functions/d982c7c6-TempMachine-4.svg)

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine the inverse of a function given tables or mapping diagrams.
    -   Determine the relationship between the graph of a function and the graph of its inverse.
    -   Determine values of the inverse of $f(x)$ given an algebraic expression for $f(x)$.

## Introduction to Inverses

### Representing Functions

Recall that functions can be represented in multiple ways. For instance, the function, $h$, that approximately converts Celsius temperatures to Fahrenheit temperatures can be represented in the following ways. The variables $c$ and $f$ stand for the approximated Celsius and Fahrenheit temperatures, respectively.

In Words Double the Celsius temperature and add $30$ to determine the Fahrenheit temperature. Set of Ordered Pairs $\{(-10,10),~ (0,30),~ (10,50),~ (20,70)\}$ Mapping Diagram ![A mapping diagram of the previous set of ordered points where the temperature in Celsius, c, is the independent variable and temperature in Fahrenheit, f, is the dependent variable.](../../../assets/cemc/introduction-to-functions/77d134e6-Mapping.svg) Equation $f = 2c+30$ Table of Values

| $c$ | $f$ |
| --- | --- |
| $-10$ | $10$ |
| $0$ | $30$ |
| $10$ | $50$ |
| $20$ | $70$ |

Graph ![A line through the points from the previous table of values.](../../../assets/cemc/introduction-to-functions/d302dc00-RepGraph.svg) Input/Output\
Machine

![The value of input gets turned into the value of the output when you put it through the function, h. Do this by doubling the Celsius temperature, and adding 30.](../../../assets/cemc/introduction-to-functions/4bc14f68-FunctionMachine.svg)

Mapping Notation $h:c \rightarrow 2c+30$ Function Notation $h(c)=2c+30$

### The Inverse Function

Inverse functions can be understood using a very basic analogy of tying and untying shoes.

Here's a pair of untied shoes.

[:material-image-outline: Figure: A pair of untied shoes. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-1.svg){ .figure-link }

Suppose the process of tying shoes is thought of as a function named $f$.

[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-2.svg){ .figure-link }

The input is a pair of untied shoes.

[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-3.svg){ .figure-link }

The output is that pair of shoes, but now with the laces tied.

[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-4.svg){ .figure-link }

We can then define a new function called the inverse of $f$ whose job is to undo the work of $f$.

[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-5.svg){ .figure-link }

Since $f$ is the tie the shoes function, the inverse of $f$ is the untie the shoes function.

[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-7.svg){ .figure-link }

Notice that if we take the output of $f$, a pair of tied shoes, and make that an input into the inverse of $f$, then we arrive back at where we started, a pair of untied shoes.

[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-8.svg){ .figure-link }

This is how a function and its inverse behave in mathematics.

[:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF3/IF3-01/IF3-01-P2/ShoesDiagram-9.svg){ .figure-link }

<small>Source: Shoes - VectorUp/iStock/GettyImages</small>

An inverse function undoes the work of the original function.

So we have this definition.

!!! info ""

    The inverse of a function is the relation which undoes the work of the function.

Let's take note of a few things.

<!-- -->

1.  The inverse of a function is not necessarily a function.

2.  The inverse tells us what input(s) of the original function produce a given output of the original function.

3.  If the inverse of $f(x)$ is a function, then we denote it as $f^{-1}(x)$.

    $f^{-1}(x)$ is read as "$f$ inverse of $x$" or "$f$ inverse at $x$".

4.  $f^{-1}(x)$ is *not* $f(x)$ raised to the exponent $-1$.

    That is, it is typically not true that $f^{-1}(x)=\dfrac{1}{f(x)}$.

    Rather, $f^{-1}$ is notation to represent the inverse of the function, $f$.

Let's try an example.

### Example 1

!!! info ""

    The function $f(x)$ relates femur lengths to heights, both in centimetres, for humans.

    Determine the inverse of $f(x)$ and determine if the inverse of $f(x)$ is a function.

**$f(x)$**

![A mapping diagram of Femur length to Height with the points (30, 143), (35, 136), (40, 169), (45, 182), (50, 195).](../../../assets/cemc/introduction-to-functions/d9c8359f-Mapping-Example1-1.svg)

??? success "Solution"

    Recall, how mapping diagrams work. They show the mapping of each value of the independent variable to a value of the dependent variable.

    For example, a human with femur length of $45$ centimeters has or had a height of $182$ centimeters.

    ![](../../../assets/cemc/introduction-to-functions/2d47d7e9-Mapping-Example1-3.svg)

    $f$: femur length maps to height.

    The inverse of $f$ is the relation that does the reverse procedure.

    Inverse of $f$: height maps to femur length.

    As a picture, here is the relationship between the function and its inverse.

    We input femur lengths into the function $f$ to get heights.

    ![](../../../assets/cemc/introduction-to-functions/6f132fd4-FemurDiagram-3.svg)

    Or we input height into the inverse of $f$ to get femur lengths.

    ![A cycle of a function and its inverse. Input femur lengths into f to get heights or input heights into f-inverse to get femur lengths.](../../../assets/cemc/introduction-to-functions/5db518bc-FemurDiagram-5.svg)

    To determine the inverse of $f$, we interchange the independent and dependent variables.

    So since the inverse of $f$ is the relation that undoes the function $f$, its mapping diagram is the same, but in reverse.

    **$f(x)$**

    ![A mapping diagram of Femur length to Height with the points (30, 143), (35, 136), (40, 169), (45, 182), (50, 195).](../../../assets/cemc/introduction-to-functions/d9c8359f-Mapping-Example1-1.svg)

    **Inverse of $f(x)$**

    ![A mapping diagram of Femur length to Height with the points (143, 30), (35,136), (40,169), (45,182), (50,195).](../../../assets/cemc/introduction-to-functions/574bf203-Mapping-Example1-4.svg)

    To determine if the inverse of f is a function, we check if each input has a unique output.

    For this set of data, the inverse of $f(x)$ has a unique output for each input; therefore, it is a function.

    As a result, we can write the inverse of $f(x)$ using function notation, $f^{-1}(x)$.

### Summary

In summary, note the following:

<!-- -->

-   The inverse of $f(x)$ undoes the work of $f(x)$.
-   To determine the inverse of $f(x)$, interchange the input and the output.
-   If the inverse of $f(x)$ represents a function, denote the inverse function as $f^{-1}(x)$.

### Example 2

!!! info ""

    For the given function $f(x)$, determine the inverse of $f(x)$ and determine if the inverse is a function.

| $x$ | $f(x)$ |
| --- | --- |
| $-2$ | $5$ |
| $-1$ | $0$ |
| $0$ | $-4$ |
| $1$ | $5$ |
| $2$ | $7$ |

??? success "Solution"

    Pictorially, the relationship between $f$ and the inverse of $f$ for the last row of the table is:

    ![A cycle of a function and its inverse. Input 2 into f to get 7 or input 7 into f-inverse to get 2.](../../../assets/cemc/introduction-to-functions/233290f7-Example2.svg)

    !!! info ""

        To determine the inverse of $f(x)$, interchange the independent and dependent variables.

    To interchange the independent and dependent variables, we interchange the columns of the table. In this way, inputs into $f(x)$ become outputs of the inverse; outputs of $f(x)$ become inputs into the inverse.

    | $x$ | Inverse of $f(x)$ |
    | --- | --- |
    | $5$ | $-2$ |
    | $0$ | $-1$ |
    | $-4$ | $0$ |
    | $5$ | $1$ |
    | $7$ | $2$ |

    Notice that when $x=5$ is the input into the inverse of $f(x)$, there are two possible output values, $-2$ or $1$. Therefore, the inverse is not a function.

    You will notice that when the columns were interchanged, the column titles did not simply interchange. The independent variable is $x$ for both the original function and the inverse relation; the dependent variable is either the output of the original function or the output of the inverse relation, depending on the table.

    !!! info ""

        Since, in this example, the inverse is not a function, the notation $f^{-1}(x)$ was not used; rather, the inverse is referred to as "the inverse of $f(x)$".

### Example 3

!!! info ""

    The table shows all values of the function $f$. The inverse of $f$ is also a function. Determine

    <!-- -->

    a.  $f(4)$
    b.  $f^{-1}(7)$​
    c.  $f(f^{-1}(-2))$
    d.  $f^{-1}(f(1))$

| $x$ | $f(x)$ |
| --- | --- |
| $0$ | $7$ |
| $1$ | $-5$ |
| $2$ | $-2$ |
| $3$ | $6$ |
| $4$ | $9$ |

??? success "Solution"

    <!-- -->

    a.  ​​​$f(4)$ is the output of $f$ when the input is $4$.

        From the last row of the table, we see $f(4)=9$.

    b.  $f^{-1}(7)$ is the input into $f(x)$ that produces the output ‌ $7$.

        So we look at the table to see where $f(x)$ has output $7$.

        | $x$ | $f(x)$ |
        | --- | --- |
        | $0$ | $7$ |
        | $1$ | $-5$ |
        | $2$ | $-2$ |
        | $3$ | $6$ |
        | $4$ | $9$ |

        This happens when the input is $0$.

        Therefore, $f^{-1}(7)=0$.

        We can visualize this with this diagram.

        When $7$ is input into the inverse function, the result is $0$.

        ![](../../../assets/cemc/introduction-to-functions/41dc1248-Ex3-1.svg)

        Because when $0$ is input into the original function, the result is $7$.

        ![](../../../assets/cemc/introduction-to-functions/4899069d-Ex3-2.svg)

        The inputs and outputs switch for a function and its inverse.

        ![A cycle of a function and its inverse. Input 0 into f to get 7 or input 7 into the inverse of f to get 0.](../../../assets/cemc/introduction-to-functions/74632cc3-Ex3-3.svg)

    c.  Recall that part c) asks us to determine $f(f^{-1}(-2))$.

        | $x$ | $f(x)$ |
        | --- | --- |
        | $0$ | $7$ |
        | $1$ | $-5$ |
        | $2$ | $-2$ |
        | $3$ | $6$ |
        | $4$ | $9$ |

        We'll start on the inside and work our way out.

        $f^{-1}(-2)$ is the input value for the function $f$ that has output $-2$.

        | $x$ | $f(x)$ |
        | --- | --- |
        | $0$ | $7$ |
        | $1$ | $-5$ |
        | $2$ | $-2$ |
        | $3$ | $6$ |
        | $4$ | $9$ |

        Thus, $f^{-1}(-2) = 2$.

        Then we find $f(2) = -2$.

    d.  Recall that part d) asks us to determine $f^{-1}(f(1))$.

        | $x$ | $f(x)$ |
        | --- | --- |
        | $0$ | $7$ |
        | $1$ | $-5$ |
        | $2$ | $-2$ |
        | $3$ | $6$ |
        | $4$ | $9$ |

        We'll start on the inside and work our way out, $f(1) = -5$.

        | $x$ | $f(x)$ |
        | --- | --- |
        | $0$ | $7$ |
        | $1$ | $-5$ |
        | $2$ | $-2$ |
        | $3$ | $6$ |
        | $4$ | $9$ |

        Next, we require $f^{-1}(-5)$.

        That is we require the input value of $f$ that has an output of $-5$, $f^{-1}(-5) = 1$.

        In both cases, when $f$ and $f^{-1}$ are applied consecutively, we end up at our starting point. As expected, $f$ and $f^{-1}$ undo one another.

### Check Your Understanding 1

#### Question

The table contains all values of the function $f(x)$.

| $x$ | $f(x)$ |
| --- | --- |
| $0$ | $21$ |
| $1$ | $-20$ |
| $2$ | $-24$ |
| $3$ | $13$ |
| $4$ | $10$ |

Determine:

<!-- -->

a.  $f(0)$
b.  $f^{-1}(-20)$
c.  $7f(2)-5$
d.  $-3f^{-1}(10)+8$

??? success "Answer"

    <!-- -->

    a.  $f(0)=21$
    b.  $f^{-1}(-20)=1$
    c.  $7f(2)-5 = -173$
    d.  $-3f^{-1}(10)+8 = -4$

    **Feedback**

    <!-- -->

    a.  $f(0)$ is the output of $f(x)$ when the input is $0$. Therefore, $f(0)=21$.

    b.  $f^{-1}(-20)$ is the output of $f^{-1}(x)$ when the input is $-20$.

        Equivalently, $f^{-1}(-20)$ is the input of $f(x)$ when the output is $-20$.

        Therefore, $f^{-1}(-20)=1$.

    c.  $7f(2)- 5 =7(-24) -5 =-173$

    d.  $-3f^{-1}(10)+8=-3(4)+8 =-4$

## Inverses and Graphs

Let's take a look at functions and their inverses in graph form.

### Example 4

!!! info ""

    The graph contains all values of $y=f(x)$. The inverse of $f(x)$ is a function.

    <!-- -->

    a.  Determine $f(3)$.
    b.  Determine $f^{-1}(-4)$.
    c.  Graph $y=f^{-1}(x)$.

![Graph ranging from negative 4 to 4, containing the points (negative 4, 3), (negative 2,4), (negative 1, negative 1), (0, negative 2), (1, negative 4), (3, 2).](../../../assets/cemc/introduction-to-functions/da95b02e-Example4-Graph1.svg)

??? success "Solution"

    <!-- -->

    a.  $f(3)$ is the output of the function $f(x)$ when the input is $3$. This corresponds to the point $(3,2)$ on the graph of $y=f(x)$. Therefore, $f(3)=2$.

    b.  $f^{-1}(-4)$ corresponds to the point when the original function $f(x)$ has output $-4$. This corresponds to the point $(1,-4)$. Therefore, $f^{-1}(-4)=1$.

        ![When an value of negative 4 is the input in the inverse function of f the output is 1. When inputting a value of 1 into the function, f, the value is negative 4.](../../../assets/cemc/introduction-to-functions/9f761196-Example4-1.svg)

    c.  Each point on the graph of $y=f(x)$ has a corresponding point on the graph of $y=f^{-1}(x)$.

        !!! info ""

            Recall

            To determine the inverse of $f(x)$, interchange the independent and dependent variables.

        For a given point on $y=f(x)$, interchange the $x$- and $y$-coordinates to determine the corresponding point on $y=f^{-1}(x)$.

        For example, since the point $(-4,3)$ is a point on $y=f(x)$, the point $(3,-4)$ is a point on $y=f^{-1}(x)$.

        ![When an value of 3 is the input in the inverse function of f the output is negative 4. When inputting a value of negative 4 into the function, f, the value is 3.](../../../assets/cemc/introduction-to-functions/649e74f8-Example4-2.svg)

        Interchanging $x$ and $y$ for each point on $y=f(x)$ yields this graph of $y=f^{-1}(x)$.

        ![Graph from negative 4 to 4 containing the points (3, negative 4), (4, negative 2), (negative 1, negative 1), (negative 2, 0), (negative 4, 1), (2, 3).](../../../assets/cemc/introduction-to-functions/47590421-Example4-Graph2.svg)

### Check Your Understanding 2

#### Question

The graph shows all values of $y = f(x)$. The inverse of $f(x)$ is a function.

![The points (negative 2, 3), (negative 1, negative 4), (0, negative 1), (1, 0), and (2, 1) appear on the function f of x.](../../../assets/cemc/introduction-to-functions/730514a5-CYU2-DTT-Question.png)

List the points that would appear on the function $f^{-1}(x)$.

??? success "Answer"

    The function $f^{-1}(x)$ contains the points $(3, -2)$, $(-4, -1)$, $(-1, 0)$, $(0, 1)$, and $(1, 2)$.

    **Feedback**

    To determine the inverse of $f(x)$ interchange the independent and dependent variables.

    ![The points on f of x have been reflected across the line y equals x to find the points of y equals the inverse of f of x.](../../../assets/cemc/introduction-to-functions/11b7cd95-CYU2-DTT-Solution.png)

    <small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

    The table below shows the points on $y = f(x)$ and the corresponding points on $y = f^{-1}(x)$.

    | $f(x)$ | $f^{-1}(x)$ |
    | --- | --- |
    | $(-2, 3)$ | $(3, -2)$ |
    | $(-1, -4)$ | $(-4, -1)$ |
    | $(0, -1)$ | $(-1, 0)$ |
    | $(1, 0)$ | $(0, 1)$ |
    | $(2, 1)$ | $(1, 2)$ |

#### Interactive Version

[Function Inverses](https://ggbm.at/gty8qczr)

It turns out that the graph of a function and its inverse is related in some way to reflections in the line $y=x$. In the next Explore This, you can investigate reflections in the line $y=x$.

### Explore This 1

#### Description — Version A (Free Point)

Can you determine a simple way to find the image of a point reflected in the line $y= x$?

![](../../../assets/cemc/introduction-to-functions/aae8d1c3-ET1-VersionA.svg)

| Points of function | Points on the inverse function |
| --- | --- |
| $A(4, -4)$ | $A'(-4, 4)$ |
| $B(-6, -3)$ | $B'(-3, -6)$ |
| $C(5, -10)$ | $C'(-10, 5)$ |
| $D(1, 8)$ | $D'(8, 1)$ |

#### Description — Version B (Line)

Can you determine a simple way to find the image of a point reflected in the line $y= x$?

![The points in the function all lie on a straight line.](../../../assets/cemc/introduction-to-functions/5bddd14d-ET1-VersionB.svg)

| Points of function | Points on the inverse function |
| --- | --- |
| $A(-1, 8)$ | $A'(8, -1)$ |
| $B(-2, 4)$ | $B'(4, -2)$ |
| $C(-3, 0)$ | $C'(0, -3)$ |
| $D(-8, -5)$ | $D'(-5, -8)$ |

#### Description — Version C (Parabola)

Can you determine a simple way to find the image of a point reflected in the line $y= x$?

![The points in the function all lie on a parabola.](../../../assets/cemc/introduction-to-functions/1db7630e-ET1-VersionC.svg)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

| Points of function | Points on the inverse function |
| --- | --- |
| $A(-10, 9)$ | $A'(9, -10)$ |
| $B(-8, 4)$ | $B'(4, -8)$ |
| $C(-4, 0)$ | $C'(0, -4)$ |
| $D(0, 4)$ | $D'(4, 0)$ |
| $E(2, 9)$ | $E'(9, 2)$ |

#### Interactive Version

[Reflection in line $y=x$](https://www.geogebra.org/m/tduxqcmv)

### Explore This 1 Summary

Perhaps you noticed the following things in the Explore This 1:

<!-- -->

-   When $A(x,y)$ is reflected in the line $y=x$, the image is $A ^\prime (y,x)$.
-   Points on the line $y=x$ remain unchanged when reflected in the line $y=x$.

![Point A(3, negative 2) is reflected across the line y = x to point A prime (negative 2, 3). The distance between the two points and line y= x is the same.](../../../assets/cemc/introduction-to-functions/dd819a54-XT1-Sum.svg)

### Reflections in the Line $y=x$

We saw previously that when the point $A(x,y)$ is reflected in the line $y=x$, the image is $A ^\prime (y,x)$; in other words, the coordinates are interchanged.

The reverse is also true: interchanging the coordinates of $A$ to produce a second point $B$ is equivalent to reflecting $A$ in the line $y=x$. Let's see why this must be true.

First, if $A$ is a point on $y=x$, then it is of the form $A(a,a)$ so that $B$ is the same point as $A$. Interchanging coordinates leaves the point unchanged, which is consistent with reflecting $A$ in the line $y=x$ if $A$ is a point on $y=x$.

Next, consider the point $A(x,y)$ with $x \ne y$ (so $A$ is a point not on $y=x$). Then, $B$ is obtained by interchanging $x$ and $y$; thus, $B$ is $B(y,x)$.

We are required to show that $y=x$ is a mirror line for points $A$ and $B$. In other words, we need to show that the perpendicular bisector of $AB$ is the line $y=x$.

![A graph of y=x, with the points A(x,y) and B(y,x) connected with a dotted line that intersects perpendicular to y=x.](../../../assets/cemc/introduction-to-functions/c72a1e0b-XT1-Summary.svg)

The perpendicular bisector of a segment has two characteristics:

<!-- -->

-   it passes through the midpoint of the segment (ie: it is a bisector), and
-   it is perpendicular to the segment.

**To show that $y=x$ bisects $AB$:**

The midpoint of $AB$ is found by averaging the $x$-coordinates and averaging the $y$-coordinates of $A(x,y)$ and $B(y,x)$.

Therefore, the midpoint of $AB$ is $\left(\dfrac{x+y}{2},\dfrac{y+x}{2}\right)$ or $\left(\dfrac{x+y}{2},\dfrac{x+y}{2}\right)$.

Since the $x$- and $y$-coordinates of the midpoint of $AB$ are equal, it is on the line $y=x$. Therefore, $y=x$ is a bisector of $AB$.

**To show that $y=x$ is perpendicular to $AB$:**

Since we are considering $A(x,y)$ with $x \ne y$, the slope of $AB$ is $m=\dfrac{x-y}{y-x}=\dfrac{-(y-x)}{y-x}=-1$; further, the slope of $y=x$ is $1$.

These two slopes have a product of $-1$ (or, equivalently, the two slopes are negative reciprocals).

Thus, $AB$ and $y=x$ are perpendicular.

Therefore, for $A(x,y)$ and $B(y,x)$ with $x \ne y$, the perpendicular bisector of $AB$ is $y=x$.

We have shown, therefore, that interchanging the coordinates of $A$ to produce a second point $B$ is equivalent to reflecting $A$ in the line $y=x$.

This relates to our study of inverses in that inverses are obtained by interchanging the independent and dependent variables. Thus, the graph of $y=f(x)$ and its inverse are reflections in the line $y=x$.

!!! info ""

    Interchanging the coordinates of a point is equivalent to reflecting the point in the line $y=x$.

    Therefore, the graph of $y=f(x)$ and the graph of its inverse are reflections in the line $y=x$.

Let's continue looking at the graphs of a function and its inverse.

### Example 5

!!! info ""

    The graph of $y=f(x)$ is shown. Graph the inverse of $f(x)$.

![A graph of y equals x plus 2 when x equals negative 4 to 0. y equals 2 when x equals 0 to 2, and y equals 2x minus 2 when x equals 2 to 4.](../../../assets/cemc/introduction-to-functions/9c5777c1-Example5-1a.svg)

??? success "Solution"

    !!! info ""

        Recall

        To determine the inverse of $f(x)$, interchange the independent and dependent variables.

    For a graph, that means the $x$ and $y$-coordinates of all the points on the graph are interchanged.

    For example, $(-4,-6)$ is on the graph of $y=f(x)$ $\implies (-6,-4)$ is on the graph of the inverse of $f(x)$.

    Notice that $x$ and $y$ have been interchanged.

    So to graph the inverse, we'll take a sample of points on $y = f(x)$, and then interchange the $x$ and $y$-coordinates.

    Let's do this for the four labeled points on $y = f(x)$ and we'll graph the inverse as we go.

    The original function of point $(-4, -6)$ corresponds to $(-6, -4)$ on the inverse.

    ![](../../../assets/cemc/introduction-to-functions/dcd9afe7-Example5-2.svg)

    Next, $(0, 2)$ is on the original function. So $(2, 0)$ is on the inverse.

    ![](../../../assets/cemc/introduction-to-functions/b53b0fa6-Example5-3.svg)

    On $f(x)$, these points are connected by a straight line and the same is true for the inverse.

    ![](../../../assets/cemc/introduction-to-functions/ac7bb2c1-Example5-4.svg)

    The next point we will use is $(2, 2)$. Notice that interchanging these coordinates leaves us still at$(2, 2)$. So we have next this line segment.

    ![](../../../assets/cemc/introduction-to-functions/55f1058e-Example5-5.svg)

    Notice that the horizontal section of $f(x)$ has become a vertical section of the inverse. This shows us that the inverse in this case is not a function since it fails the vertical line test.

    Finally, the point $(4, 6)$ maps to $(6, 4)$. And so we finish the graph of the inverse like this.

    ![](../../../assets/cemc/introduction-to-functions/6a827776-Example5-7.svg)

    Recall that the graph of $y = f(x)$ in the graph of its inverse are reflections in the line $y = x$.

    If we add $y =x$ to our graph, this is confirmed also in this instance.

    ![](../../../assets/cemc/introduction-to-functions/2faea3c3-Example5-8.svg)

### Check Your Understanding 3

#### Question

The graph shows the function $y = f(x)$.

![Line segments connect the points (negative 3, negative 6) to (negative 1, negative 2) to (1, 0) to (3, 1).](../../../assets/cemc/introduction-to-functions/ff7d46bb-CYU3-DTT-Question.png)

Graph the inverse of $f(x)$.

??? success "Answer"

    ![Line segments connect the points (negative 6, negative 3) to (negative 2, negative 1) to (0, 1) to (1, 3). This is the original function reflected across the line y equals x.](../../../assets/cemc/introduction-to-functions/cabddac3-CYU3-DTT-Solution.png)

    **Feedback**

    **Method 1:**

    Reflect the graph of $y = f (x)$ in the line $y = x$.

    **Method 2:** \
    Interchange the $x$ and $y$-coordinates of $y = f(x)$.\
    The table below shows the coordinates of four key points on $y = f(x)$ and the corresponding points on the inverse of $f(x)$.

    | Point on $f(x)$ | Corresponding Point on Inverse of $f(x)$ |
    | --- | --- |
    | $(-3, -6)$ | $(-6, -3)$ |
    | $(-1, -2)$ | $(-2, -1)$ |
    | $(1, 0)$ | $(0, 1)$ |
    | $(3, 1)$ | $(1, 3)$ |

## A First Look at Inverses and Equations

Let's consider an example when a function is described algebraically.

### Example 6

!!! info ""

    Given $f(x)=4x-7$, determine:

    <!-- -->

    a.  $f(3)$
    b.  $f^{-1}(5)$
    c.  $f^{-1}(77)$

??? success "Solution"

    Here's a diagram of how the function and its inverse relate.

    For part a), the input into the function is $3$.

    ![A cycle of a function and its inverse. Input 3 into f to get an unknown value or input an unknown value into the inverse of f to get 3.](../../../assets/cemc/introduction-to-functions/3e34e586-Example6-1.svg)

    To calculate the output, we can use the expression given in the function notation.

    $f(x)=4x-7$

    So we substitute $3$ in for $x$,

    $f(3) = 4(3)-7$

    Evaluating,

    $f(3) = 5$

    ![A cycle of a function and its inverse. Input 3 into f to get 5 or input 5 into the inverse of f to get 3.](../../../assets/cemc/introduction-to-functions/d8edac7f-Example6-2.svg)

    So when $3$ is the input into $f$, the output is $5$.

    That helps us quite a lot for part b), because in part b), we need to find the outputs of the inverse function when its input is $5$.

    Well, that is exactly the situation of our diagram.

    So $f^{-1}(5) = 3$.

    Before we move on to part c), let's relate parts a) and b) to the graph of the line $y = f(x)$.

    ![Graph of y equals 4x minus 7](../../../assets/cemc/introduction-to-functions/8b26bd11-Example6-graph-1.svg)

    $f(3)$ is the output of the function $f$ when the input is $3$.

    Since $f(3) = 5$ corresponds to the point $(3, 5)$, $(3, 5)$ is on the graph of $f(x)$.

    ![The point (3, 5) is on the line y equals 4x minus 7.](../../../assets/cemc/introduction-to-functions/8717cfcd-Example6-graph-4.svg)

    For $f^{-1}(5)$, it asks the question when does the output of $f(x) = 5$?

    Therefore, $f^{-1}(5)$ also corresponds to $(3, 5)$.

    Let's continue now with part c), determine $f^{-1}(77)$.

    If $77$ is the input into the inverse function, then it is also the output of the original function for some unknown input value into the original function. Let's call that unknown value $x$.

    $f^{-1}(77)=x \; {\iff f(x)=77}$

    Since we have an expression for $f(x)$, we'll use the second version of this statement.

    $f(x) = 4x -7$

    We have

    $77 = 4x -7$

    Rearranging to isolate for $x$, we add $7$ to both sides.

    $4x = 84$

    Then divide by $4$.

    $x = 21$

    Therefore, $f^{-1}(77) = 21$.

### Check Your Understanding 4

#### Question

Given $f(x) = 6x -2$, determine $f^{-1}(-14)$.

??? success "Answer"

    $f^{-1}(-14)=-2$

    **Feedback**

    We require the input of $f(x)$ that has output $-14$ since $f^{-1}(-14) = x \Longleftrightarrow f(x) = -14$.

    $\begin{aligned} f(x) &= 6x -2 \\ -14 &= 6x - 2 \\ 6x &= -12 \\ x &= -2 \end{aligned}$

    Therefore, $f^{-1}(-14)=-2$.

## Wrap-Up

!!! abstract "Lesson summary"

    In our introduction to the inverse of $f(x)$, we saw the following:

    <!-- -->

    -   The inverse of $f(x)$ undoes the work of $f(x)$.
    -   The inverse of $f(x)$ is determined by interchanging the input and the output of $f(x)$.
    -   If the inverse of $f(x)$ represents a function, denote the inverse function as $f^{-1}(x)$.

    These ideas were applied when the original function was described as a mapping diagram, table, or a graph.

    We saw that the graphs of $f(x)$ and its inverse are reflections in the line $y=x$.

    Finally, we took a first look at function notation and inverses when the function was described algebraically. We will take a much closer look at this in subsequent lessons.

### Take It With You

Can you use what you know about inverses to determine an algebraic expression for $f^{-1}(x)$ given $f(x)=5x+2$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Introduction to Inverses.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Inverses and Graphs.

<div class="applet" style="aspect-ratio: 800 / 470"><iframe src="https://www.geogebra.org/material/iframe/id/cytfkbfg/width/800/height/470/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/cytfkbfg)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/cytfkbfg](https://ggbm.at/cytfkbfg)</small>

## Explore This 1

### Explore This 1

#### This review item is taken from* Inverses and Graphs.

<div class="applet" style="aspect-ratio: 810 / 490"><iframe src="https://www.geogebra.org/material/iframe/id/tduxqcmv/width/810/height/490/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/tduxqcmv)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/tduxqcmv](https://ggbm.at/tduxqcmv)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Inverses and Graphs.

<div class="applet" style="aspect-ratio: 820 / 472"><iframe src="https://www.geogebra.org/material/iframe/id/wmcuczsr/width/820/height/472/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/wmcuczsr)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/wmcuczsr](https://ggbm.at/wmcuczsr)</small>

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* A First Look at Inverses and Equations.

## Exercises

1.  When can the inverse of a function be expressed with the notation $f^{-1}(x)$?

2.  In each of a) and b), the tables contain all values of $f(x)$. Determine the inverse of $f(x)$ and determine if the inverse is a function.

    <!-- -->

    a.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $-2$ | $11$ |
        | $-1$ | $8$ |
        | $0$ | $5$ |
        | $1$ | $2$ |
        | $2$ | $-1$ |

    b.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $-3$ | $-11$ |
        | $-2$ | $-6$ |
        | $-1$ | $-3$ |
        | $0$ | $-2$ |
        | $1$ | $-3$ |

3.  The table contains all values of $f(x)$.

    | $x$ | $y$ |
    | --- | --- |
    | $-2$ | $16$ |
    | $-1$ | $-11$ |
    | $0$ | $19$ |
    | $1$ | $-17$ |
    | $2$ | $-1$ |

    Determine each of the following.

    <!-- -->

    a.  $f(-1)$
    b.  $f^{-1}(-17)$
    c.  $-3f(0)+7$
    d.  $f(f(2))$

4.  Given $f(x)=-5x+2$, determine each of the following.

    <!-- -->

    a.  $f(-1)$
    b.  $f^{-1}(7)$
    c.  $f^{-1}(-43)$

5.  The graph shows all values of $y=f(x)$. The inverse of $f(x)$ is a function. Graph $y=f^{-1}(x)$.

    ![The points (negative 2, 5), (negative 1, 4), (0, 2), (1, negative 1), and (2, negative 3) are plotted.](../../../assets/cemc/introduction-to-functions/42589004-Q5-1.svg)

6.  If the points $(-5,~6)$ and $(7,~-2)$ are on the inverse of a linear function $f^{-1}(x)$, determine the function $f(x)$.

7.  In each of the following, determine whether the graph of the function and its inverse are the same.

    <!-- -->

    a.  ![A line passing through the points (0,0) and (negative 1, 1).](../../../assets/cemc/introduction-to-functions/01d1d5ec-Q7-1.svg)
    b.  ![A function composed of a positive and negative square root function joined at the origin.](../../../assets/cemc/introduction-to-functions/27f15726-Q7-2.svg)
    c.  ![For x less than or equal to negative 3, the function is a horizontal line at y= negative 3. For x between negative 3 and 3, the function is the line y = x and for x greater than or equal to 3 the function is the horizontal line y = 3.](../../../assets/cemc/introduction-to-functions/a2fe1375-Q7-3.svg)
    d.  ![The rational function 1 over x.](../../../assets/cemc/introduction-to-functions/c1d4592d-Q7-4.svg)
    e.  ![The absolute value function.](../../../assets/cemc/introduction-to-functions/a6979b12-Q7-5.svg)
    f.  ![The cubic function y = x cubed.](../../../assets/cemc/introduction-to-functions/bd13a4a5-Q7-6.svg)

8.  Determine whether each pair of functions described in words are inverses of each other.

    <!-- -->

    a.  <!-- -->

        -   $f$: Multiply by $5$, then add $2$
        -   $g$: Divide by $5$, then subtract $2$

    b.  <!-- -->

        -   $f$: Multiply by $7$, then subtract $9$
        -   $g$: Add $9$, then divide by $7$

9.  Given the function $f(x)=mx+b$, where $m$ and $b$ are real numbers with $m\ne0$, determine the following for the graph of $y=f^{-1}(x)$.

    <!-- -->

    a.  $x$-intercept
    b.  $y$-intercept
    c.  slope

10. If the points $(-4,~3)$, $(6,~8)$, and $(6,~-2)$ are on the inverse of a quadratic function $f(x)$, determine $f(x)$. Graph both the function and its inverse.

11. The ordered pair $(2,~7)$ belongs to the function $f$. Explain why the ordered pair $(9,~2)$ cannot belong to the inverse of $f$.

??? success "Answers"

    1.  The notation $f^{-1}(x)$ can be used only when the inverse of $f(x)$ is a function.

    2.  <!-- -->

        a.  The inverse is given by:

            | $x$ | $y$ |
            | --- | --- |
            | $11$ | $-2$ |
            | $8$ | $-1$ |
            | $5$ | $0$ |
            | $2$ | $1$ |
            | $-1$ | $2$ |

            This inverse is a function.

        b.  The inverse is given by:

            | $x$ | $y$ |
            | --- | --- |
            | $-11$ | $-3$ |
            | $-6$ | $-2$ |
            | $-3$ | $-1$ |
            | $-2$ | $0$ |
            | $-3$ | $1$ |

            This inverse is not a function.

    3.  <!-- -->

        a.  $f(-1)=-11$
        b.  $f^{-1}(-17) = 1$
        c.  $-3f(0)+7 = -50$
        d.  $f(f(2))=-11$

    4.  <!-- -->

        a.  $f(-1)=7$
        b.  $f^{-1}(7)=-1$
        c.  $f^{-1}(-43)=9$

    5.  ![The following points are marked: (5,negative 2), (4, negative 1), (2, 0), ( negative 1, 1), and (negative 3, 2).](../../../assets/cemc/introduction-to-functions/cacb595a-Q5-2.svg)

    6.  The function is $f(x)=-\dfrac32x+4$.

    7.  <!-- -->

        a.  Yes
        b.  No
        c.  No
        d.  Yes
        e.  No
        f.  No

    8.  <!-- -->

        a.  $f$ and $g$ are not inverses of each other.
        b.  $f$ and $g$ are inverses of each other.

    9.  <!-- -->

        a.  The $x$-intercept is $b$.
        b.  The $y$-intercept is $-\dfrac{b}{m}$.
        c.  The slope is $\dfrac{1}{m}$.

    10. The function is $f(x)=\dfrac25 (x-3)^2-4$.

        The graph of $y=f(x)$ and its inverse is:

        ![y = f of x is a parabola with vertex (3, negative 4) passing through points (negative 2, 6) and (8, 6). The inverse of f of x passes through points (6, 8), (negative 4, 3), and (6, negative 2).](../../../assets/cemc/introduction-to-functions/b8ec63d9-Q10-2.svg)

    11. If $(9,~2)$ belongs to the inverse of $f$, then a contradiction arises since $f$ is a function so it cannot contain both $(2,~9)$ and $(2,~7)$.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  We interchange the independent and dependent variables to determine the inverse of $f(x)$.

            Therefore, the inverse is given by:

            | $x$ | $y$ |
            | --- | --- |
            | $11$ | $-2$ |
            | $8$ | $-1$ |
            | $5$ | $0$ |
            | $2$ | $1$ |
            | $-1$ | $2$ |

            Since each input has exactly one output, this inverse is a function.

        b.  We interchange the independent and dependent variables to determine the inverse of $f(x)$.

            Therefore, the inverse is given by:

            | $x$ | $y$ |
            | --- | --- |
            | $-11$ | $-3$ |
            | $-6$ | $-2$ |
            | $-3$ | $-1$ |
            | $-2$ | $0$ |
            | $-3$ | $1$ |

            The input $x=-3$ has two possible outputs, $y=-1$ or $y=1$. Since there is an input with more than one output, this inverse is not a function.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  To determine $f(-1)$, we input $x=-1$ into the function:

            $\begin{aligned} f(x)&=-5x+2\\ f(-1) &= -5(-1)+2\\ &= 7 \end{aligned}$

        b.  To determine $f^{-1}(7)$, we need to find the input, $x$, into the function $f(x)$ that corresponds to output $7$.

            From part a), we see that for the function $f$, the input $-1$ corresponds to the output $7$. Therefore, $f^{-1}(7)=-1$.

        c.  To determine $f^{-1}(-43)$, we need to find the input, $x$, into the function $f(x)$ that corresponds to output $-43$:

            $\begin{aligned} f(x)&=-5x+2\\ -43 &= -5x+2\\ -5x &= -45\\ x &= 9 \end{aligned}$

            Therefore, $f^{-1}(-43)=9$.

    5.  There is no solution provided for this question.

    6.  Since the points $(-5,6)$ and $(7,-2)$ are on the inverse of the linear function $f^{-1}(x)$, the points $(6,-5)$ and $(-2,7)$ are on the linear function $f(x)$.

        We can determine the slope of $y=f(x)$:

        $\begin{aligned} m &= \dfrac{y_2-y_1}{x_2-x_1}\\ &= \dfrac{7+5}{-2-6}\\ &= \dfrac{12}{-8}\\ &= - \dfrac{3}{2} \end{aligned}$

        Thus, $f(x)$ is of the form $f(x)=-\dfrac32x+b$.

        Since $(6,-5)$ is a point on $y=f(x)$:

        $\begin{aligned} f(x) &= -\dfrac32x+b\\ -5 &= -\dfrac32(6)+b\\ -5 &= -9+b\\ b &= 4 \end{aligned}$

        Therefore, the function is $f(x)=-\dfrac32x+4$.

    7.  There is no solution provided for this question.

    8.  Notice that in both a) and b) it seems reasonable that $f$ and $g$ might be inverses of each other since in each case the operations involved in the two functions are opposites of each other.

        If $f$ and $g$ are inverses of each other, then for all real $a$ and $b$ with $f(a)=b$, it must be true that $g(b)=a$.

        This means that we can complete parts a) and b) using these two ideas:

        <!-- -->

        -   To show that $f$ and $g$ are not inverses of each other, it is enough to find one counter-example (one pair of $a$ and $b$ for which $f(a)=b$ but $g(b) \ne a$).
        -   To show that $f$ and $g$ are inverses of each other, we would need to show that $f(a)=b$ implies $g(b)=a$ for all $a$ and $b$.

        <!-- -->

        a.  The function $f$ is given by $f(x)=5x+2$; the function $g$ is given by $g(x)=\dfrac{x}{5}-2$.

            These functions are not inverses of each other. We demonstrate this by finding one counter-example.

            Consider $a=0$. Since $f(0)=5(0)+2=2$, we have that $b=2$.

            Notice that $g(2)=\dfrac25-2=-\dfrac85$.

            Since $f(0)=2$ but $g(2)=-\dfrac85\ne0$, we have found a counter-example: the functions $f$ and $g$ do not 'undo' each other so they are not inverses of each other.

        b.  The function $f$ is given by $f(x)=7x-9$; the function $g$ is given by $g(x)=\dfrac{x+9}{7}$.

            These functions are inverses of each other. We demonstrate this by showing that if $f(a)=b$, then $g(b)=a$ for all $a$ and $b$.

            We have that $f(a)=7a-9$. Is it true that $g(7a-9)=a$?

            $\begin{aligned} g(x) &= \dfrac{x+9}{7}\\ g(7a-9) &= \dfrac{7a-9+9}{7}\\ &= \dfrac{7a}{7}\\ &= a \end{aligned}$

            Therefore, $f$ and $g$ are inverses of each other.

            Notice that in part b), the operations involved in $f$ and $g$ are inverses of each other and the operations are performed in opposite order.

    9.  There is no solution provided for this question.

    10. If the points $(-4,~3)$, $(6,~8)$, and $(6,~-2)$ are on the inverse of the quadratic function $f(x)$, then the points $(3,~-4)$, $(8,~6)$, and $(-2,~6)$ are on the original quadratic function $f(x)$.

        The graph of $y=f(x)$ is the parabola passing through these three points:

        ![The three points (negative 2, 6), (3, negative 4) and (8,6) are plotted.](../../../assets/cemc/introduction-to-functions/b487d79a-Q10-1.svg)

        Since $(8,6)$ and $(-2,6)$ have the same $y$-coordinates, they are symmetric points; thus, the axis of symmetry is $x=3$.

        Since the parabola passes through $(3,-4)$, which lies on the axis of symmetry, the vertex of the parabola is $(3,-4)$.

        Therefore, the equation of the parabola is of the form $f(x)=a(x-3)^2-4$.

        Since the parabola passes through $(8,6)$:

        $\begin{aligned} f(x) &= a(x-3)^2-4\\ 6 &= a(8-3)^2-4\\ 6 &= 25a-4\\ 25a &= 10\\ a &= \dfrac{10}{25}\\ a &= \dfrac{2}{5} \end{aligned}$

        Therefore, the function is $f(x)=\dfrac25 (x-3)^2-4$.

        The graphs of the $y=f(x)$ and its inverse can be drawn by first plotting the three known points on each parabola:

        ![y = f of x is a parabola with vertex (3, negative 4) passing through points (negative 2, 6) and (8, 6). The inverse of f of x passes through points (6, 8), (negative 4, 3), and (6, negative 2).](../../../assets/cemc/introduction-to-functions/b8ec63d9-Q10-2.svg)

        Notice that, in this case, the inverse of $f(x)$ is not a function.

    11. There is no solution provided for this question.
