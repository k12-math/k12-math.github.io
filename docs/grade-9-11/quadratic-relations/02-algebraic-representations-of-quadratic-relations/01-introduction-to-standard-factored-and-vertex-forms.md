---
title: "Lesson 1: Introduction to Standard, Factored, and Vertex Forms"
source: "https://courseware.cemc.uwaterloo.ca/43/146/assignments/1157"
course: "Quadratic Relations"
---

# Lesson 1: Introduction to Standard, Factored, and Vertex Forms

## Let's Start Thinking

### Extending a Table

The table you see here relates the size of a group to the number of handshakes that would occur in that group if everyone was to shake hands with everyone else exactly once.

This relation is quadratic. To determine the number of handshakes in a group of $10$, we could use our knowledge of second differences to extend the pattern in the table until it reaches that group size.

| Group Size, $x$ | Number of Handshakes, $y$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $0$ |
| $2$ | $1$ |
| $3$ | $3$ |
| $4$ | $6$ |
| $5$ | $10$ |
| $6$ | $15$ |

What happens if we want to know the number of handshakes that would take place in a group of $30$ people or $100$ people?

Extending the table that far would be time-consuming, repetitive, and honestly a little annoying. It is often more efficient if we can represent a quadratic relation with an equation. It certainly would be in this case. In this lesson, we will begin to explore the algebraic representation of a quadratic relation and how it can be used to solve different types of problems.

!!! abstract "Lesson goals"

    <!-- -->

    -   Verify that a quadratic relation has constant second differences, when given its equation in standard form (i.e., an equation of the form $y=ax^2+bx+c$).
    -   Identify the direction of opening of the parabola and the $y$-intercept from an equation in standard form.
    -   Solve problems involving the standard form of a quadratic relation.
    -   Investigate equivalent equations (e.g., factored form, vertex form) for quadratic relations given in standard form.

### Try This

Consider the following pattern.

**Figure 1**

![Row 1 contains 5 green squares.](../../../assets/cemc/quadratic-relations/b2b0db8c-TryThis-1.svg)

$5$ squares

**Figure 2**

![Add a blue square to the start of the first row of Figure 1. Building left-aligned on top of Row 1, in the second row there are 5 blue squares.](../../../assets/cemc/quadratic-relations/9c24c783-TryThis-2.svg)

$11$ squares

**Figure 3**

![Add another red square to the start of the first and second row of Figure 2. Building left-aligned on top of Row 2, in the third row there are 6 red squares.](../../../assets/cemc/quadratic-relations/f9872e4a-TryThis-3.svg)

$19$ squares

**Figure 4**

![Add a purple square to the start of the first, second and third row of Figure 3. Building left-aligned on top of Row 3, in the fourth row there are 7 purple squares.](../../../assets/cemc/quadratic-relations/759ab808-TryThis-4.svg)

$29$ squares

The patterning may help you visualize how the number of squares is growing each time.

<!-- -->

1.  How many squares would be in Figure 100?
2.  Can you come up with an algebraic formula that relates the number of squares, $y$, to the figure number, $x$?

## The Standard Form of a Quadratic Relation

### Standard Form

!!! info ""

    A quadratic relation can be represented by an equation of the form

    $y=ax^2+bx+c$

    where $a$, $b$, and $c$ are any real numbers, and $a \neq 0$.

    This form of the equation is called standard form.

### Example 1

!!! info ""

    The relation $y=2x^2+5x-1$ is quadratic. (Its equation is in standard form.) Create a table of values for this relation and check that the second differences are constant.

??? success "Solution"

    **Part 1: Creating the table**

    Start by selecting enough $x$-values to allow you to check second differences. Remember that you will need to calculate a minimum of two second differences.

    Any $x$-values can be used, as long as they increase or decrease at a constant rate. Here, the $x$-values shown in the following table are consistently increasing by $1$.

    | $x$ | $y=2x^2+5x-1$ |
    | --- | --- |
    | $-2$ |   |
    | $-1$ |   |
    | $0$ |   |
    | $1$ |   |
    | $2$ |   |

    Calculate $y$ by substituting the $x$-values into the equation, $y=2x^2+5x-1$.

    | $x$ | $y=2x^2+5x-1$ |
    | --- | --- |
    | $-2$ | $-3$ |
    | $-1$ | $-4$ |
    | $0$ | $-1$ |
    | $1$ | $6$ |
    | $2$ | $17$ |

    !!! info ""

        Sample calculation for $y$ \
        when $x=-2$:

        $\begin{aligned} y&= 2(-2)^2+5(-2)-1 \\ &= 2(4)+5(-2)-1 \\ &= 8-10-1 \\ &= -3 \end{aligned}$

    **Part 2: Calculating first and second differences**

    Calculate the first differences by subtracting consecutive $y$-values. Then, calculate second differences by subtracting consecutive first differences.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=2x^2+5x-1&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-4-(-3)=-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2">&#92;(3-(-1)=4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(11&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(17&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    The second differences that we have calculated are all the same value ($4$), which is what we expect to see for a quadratic relation.

### Check Your Understanding 1

#### Question

The relation $y=-2x^2+2x+3$ is quadratic.

Complete the table of values and confirm that the second differences are constant.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=x^2&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2"> </td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

??? success "Answer"

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=x^2&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    **Feedback**

    Here is the completed table of values. As expected, the second differences are constant.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=x^2&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Sample calculation for $y$:

    $\begin{aligned} y&=2(-2)^2+(-2)-2\\ &=8-2-2\\ &=4 \end{aligned}$

    If you did not get the correct answers, ensure that you are

    <!-- -->

    -   being careful when squaring and subtracting negative numbers. For example, $(-2)^2=4$ not $-4$.
    -   subtracting the table cells from the cells below them, when finding the first and second differences.

## Exploring Standard Form

### Explore This 1

#### Description

How does changing the values of $a$, $b$, and $c$ of the quadratic relation $y=ax^2+bx+c$ affect the graph, table, vertex, zero(s), and $y$-intercept?

**Option 1**

Consider the quadratic relation $y=x^2+4x-1$, here $a=-1$, $b=4$, and $c=-1$.

| Vertex | Zero(s) | $y$-intercept |
| --- | --- | --- |
| $(-2,-5)$ | $-4.24,0.24$ | $-1$ |

![Graph of the quadratic relation y=x^2 plus 4x minus 1.](../../../assets/cemc/quadratic-relations/95973571-XT1-1.png)

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

**Option 2**

Consider the quadratic relation $y=x-2$, here $a=0$, $b=1$, and $c=-2$.

| Vertex | Zero(s) | $y$-intercept |
| --- | --- | --- |
| none | $2$ | $-2$ |

![Graph of the relation y= x minus 2](../../../assets/cemc/quadratic-relations/71cb92df-XT1-2.png)

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

**Option 3**

Consider the quadratic relation $y=-3x^2-4x+4$, here $a=-3$, $b=-4$, and $c=4$.

| Vertex | Zero(s) | $y$-intercept |
| --- | --- | --- |
| $(-0.67,5.33)$ | $-2,0.67$ | $4$ |

![Graph of the relation y=negative 3x to the power of two minus 4 times x plus 4](../../../assets/cemc/quadratic-relations/7d0dc032-XT1-3.png)

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-13&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-16&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Quadratic Equations in Standard Form](https://ggbm.at/apgncbts)

### Explore This Summary

When working through the Explore This activity, you may have noticed some patterns, particularly involving the direction of opening of a parabola, its $y$-intercept, and how both of these relate to the equation of the relation. We are now going to discuss those patterns further. I've chosen four parabolas that you may have come across while you were completing the activity.

**Parabola 1**

**Parabola 2**

![The graph of y equals 3 times x squared plus x plus 5.](../../../assets/cemc/quadratic-relations/3ae6c184-ParabolasSummary-1.svg)

![The graph of y equals 2 times x squared minus 4 times x.](../../../assets/cemc/quadratic-relations/efaed88b-ParabolasSummary-2.svg)

**Parabola 3**

**Parabola 4**

![The graph of y equals negative x squared plus 4 times x minus 4.](../../../assets/cemc/quadratic-relations/fbb8ef6e-ParabolasSummary-3.svg)

![y=negative 4 times x squared plus 5 times x plus 3](../../../assets/cemc/quadratic-relations/f350b30b-ParabolasSummary-4.svg)

### Parabola 1

We'll start with the quadratic relation $y=3x^2+x+5$. We can see that its graph is a parabola that opens up. We can also see that it crosses the $y$-axis at $5$. So the $y$-intercept is $5$.

![](../../../assets/cemc/quadratic-relations/2917d4f6-Parabolas-1b.svg)

**Observations:**

<!-- -->

-   Parabola opens up
-   $y$-intercept is $5$

### Parabola 2

Here, we have the quadratic relation $y=2x^2-4x$. This parabola also opens up. The $y$-intercept of this parabola is at $0$. Start to consider if there is anything about the equation that would have allowed you to predict this.

![](../../../assets/cemc/quadratic-relations/6e7a4a17-Parabolas-2b.svg)

**Observations:**

<!-- -->

-   Parabola opens up
-   $y$-intercept is $0$

### Parabola 3

Now let's examine the quadratic relation $y=-x^2+4x-4$. This parabola opens down. This is different from the first two parabolas we've looked at. So consider what is different about this equation compared to the others. The $y$-intercept of this parabola is at $-4$. Think about where you can see this number in the equation.

&lt;![](../../../assets/cemc/quadratic-relations/5ba397d0-Parabolas-3b.svg)

**Observations:**

<!-- -->

-   Parabola opens down
-   $y$-intercept is $-4$

### Parabola 4

Finally, let's take a look at $y=-4x^2+5x+3$. This parabola also opens down. The $y$-intercept of this parabola is at $3$. Would you have been able to predict both of these from the equation?

![](../../../assets/cemc/quadratic-relations/c6bfe4c5-Parabolas-4b.svg)

**Observations:**

<!-- -->

-   Parabola opens down
-   $y$-intercept is $3$

### Comparing the Parabolas

After examining several parabolas, you may have noticed that it is easier to predict some things from an equation in standard form than others. It is difficult to tell where the zeros in vertex are and even the number of zeros from equations in this form.

However, there is a clear link between the standard form equation and the direction of opening.

The parabolas that open up had values of $3$ and $2$, both positive. The parabolas that open down had a values of $-1$ and $-4$, both negative.

| Parabola | Equation | Opening Direction | $y$-intercept |
| --- | --- | --- | --- |
| 1 | $y={3}x^2+x{+5}$ | opens up | $+5$ |
| 2 | $y={2}x^2-4x~{~}$ | opens up | $0$ |
| 3 | $y={-}x^2+4x{-4}$ | opens down | $-4$ |
| 4 | $y={-4}x^2+5x{+3}$ | opens down | $+3$ |

Checking four parabolas is not enough to be considered a proof, but it is, in fact, true in general that if $a$ is greater than $0$, the parabola will open up. And if $a$ is less than $0$, the parabola will open down. Remember that if $a$ equals $0$, we no longer have a quadratic relation.

There is another clear link between the equation and the $y$-intercept. The $y$-intercepts of the four parabolas are the same as the value of $c$, or constant, in their equations.

The $y$-intercept for $y={3}x^2+x{+5}$ is $5$.

The $y$-intercept for $y={2}x^2-4x$ is $0$. (Note that although this parabola does not seem to have a $c$ value, it is just a simplified version of the equation $y={2}x^2-4x+0$ plus $0$.)

The $y$-intercept for $y={-}x^2+4x{-4}$ is $-4$.

The $y$-intercept for $y={-4}x^2+5x{+3}$ is $3$.

!!! info ""

    For **$y=ax^2+bx+c$**:

    <!-- -->

    -   If $a\gt 0$, the parabola opens up.
    -   If $a \lt 0$, the parabola opens down.
    -   $c$ is the $y$-intercept.

Let's take a moment to prove that the $y$-intercept is always $c$.

### Why Is $c$ the $y$-Intercept?

Since the $y$-intercept is found, by definition, on the $y$-axis, its $x$-coordinate is $0$. This means that we can determine the value of the $y$-intercept of any relation by substituting $x$ equals $0$ into its equation.

The $x$-coordinate of the $y$-intercept is always $0$.

Sub $x=0$ into $y=ax^2+bx+c$.

$\begin{aligned} y~&{= a(0)^2+b(0) +c} \\ &{= 0 + 0 + c} \\ &{= c} \end{aligned}$

Therefore, the $y$-intercept of the relation $y=ax^2+bx+c$ is always given by $c$.

**![Graph of y=a times x squared+b times x+c. The y-intercept is the point on the function which crosses the y-axis.](../../../assets/cemc/quadratic-relations/88638150-y-int.svg)**

!!! info ""

    For $y=ax^2+bx+c$:

    <!-- -->

    -   If $a\gt 0$, the parabola opens up.
    -   If $a \lt 0$, the parabola opens down.
    -   $c$ is the $y$-intercept.

### Check Your Understanding 2

#### Question

Consider the quadratic relation with the equation $y=\dfrac34x^2+7x+3$.

<!-- -->

1.  What is the direction of opening?

    <!-- -->

    a.  Up
    b.  Down

2.  What is the $y$-intercept?

??? success "Answer"

    <!-- -->

    1.  Up.
    2.  The $y$-intercept is $3$.

    **Feedback**

    <!-- -->

    1.  Since $\dfrac{3}{4} \gt 0$, the parabola opens up.
    2.  The $y$-intercept is the constant term, $3$. The $y$-intercept could also be calculated by substituting $x=0$ into the equation of the relation.

## Solving Problems in Standard Form

### Example 2

!!! info ""

    Players on the Blue Herons baseball team have hit many home runs over the years. The table lists the height of one of their home run balls at various times after it was hit. The ball landed on the ground on the other side of the fence.

    | Time (seconds) | Height (m) |
    | --- | --- |
    | $0.5$ | $11.5$ |
    | $1$ | $19.5$ |
    | $1.5$ | $24$ |
    | $2$ | $26.5$ |

    <!-- -->

    1.  What is the maximum height of the ball?
    2.  How long was the ball in the air?
    3.  What was the height of the ball $3.5$ seconds after it was hit?

??? success "Solution"

    **Part 1: Finding the equation and graph of the relation**

    It is difficult to answer the questions provided with only the four points in the table. Finding the equation that best represents this relation will allow us to extend the graph so that we can find the required information.

    ![The four points plotted with horizontal axis time in seconds and the vertical axis being height in metres.](../../../assets/cemc/quadratic-relations/e28982b4-Ex2-1.svg)

    Each point on this graph represents the height of the ball at a particular time. These points look somewhat linear, but we know that, due to the existence of gravity, the ball will eventually drop back to the ground. It seems that, to represent this data, it would be more appropriate to use a parabola than a line. We can verify this by checking first and second differences.

    <table>       <thead> <tr> <th>Time (seconds)</th> <th>Height (m)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0.5&#92;)</td> <td rowspan="2">&#92;(11.5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(19.5&#92;)</td> <td rowspan="2">&#92;(-3.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1.5&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(26.5&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    The first differences of the heights vary quite a bit. This is another reason why we might not choose to use a line to represent this data (although gravity is still the main reason!).

    The second differences are not the same either. This means that the relation is not a perfect quadratic relation — that is, it will not be possible to draw a parabola that passes directly through all four of the given points.

    However, the second differences are reasonably close, so we will be able to draw a parabola of best fit. This is the parabola that lies as close to all four points as possible.

    ![The original four points and the parabola of best fit which is very close to each of the points.](../../../assets/cemc/quadratic-relations/b9a45125-Ex2-2.svg)

    Using technology to apply a process called quadratic regression, the equation of this parabola is found to be

    $$
    h=-5.5t^2+ 23.65t+1.125
    $$

    where

    <!-- -->

    -   $h$ is the height in metres, and
    -   $t$ is the time in seconds.

    At this point, you do not need to know how to do this kind of calculation by hand, but it can often be completed by entering the values in the table into a graphing calculator or spreadsheet.

    This equation is in standard form. Notice that $a=-5.5$. Having $a\lt 0$ is consistent with the fact that this should be a parabola that opens down. The $c=1.125$, which means that the $y$-intercept is $1.125$. This is the height at which the ball was initially hit.

    **Part 2: Interpreting the graph**

    Now that we have the equation of the parabola of best fit, we can produce the graph of the parabola using a graphing calculator and use it to answer the original questions.

    Note that all of these answers will be approximations, since the parabola of best fit does not perfectly match the points in the original table of values.

    **Question 1**

    What is the maximum height of the ball?

    **Solution**

    The maximum height occurs at the vertex of the parabola. Although the vertex is not clear from the equation, we can see it on the graph. With a graphing calculator, the coordinates of the vertex can be found to a high degree of accuracy.

    ![Graph of the relation and the vertex highlighted at (2.15, 26.5)](../../../assets/cemc/quadratic-relations/75d7b12a-Ex2-3.svg)

    The vertex is at $(2.15, 26.5)$, which means that the maximum height of the ball is $26.5$ m (and this height occurs about $2.2$ s after the ball is hit).

    **Question 2**

    How long was the ball in the air?

    **Solution**

    Remember that the ball lands on the ground, or where $h=0$. We need to be looking for the zeros, or $t$-intercepts of the relation. Again, a graphing calculator allows us to identify the zeros with a high degree of accuracy.

    ![Graph of the relation with the zeroes (negative 0.047, 0) and (4.347, 0) highlighted.](../../../assets/cemc/quadratic-relations/893dd691-Ex2-4.svg)

    One of the zeros is negative, which does not make sense since $t$ represents time, and the other is $4.347$. This indicates that the ball would hit the ground after about $4.3$ seconds.

    **Question 3**

    What was the height of the ball $3.5$ seconds after it was hit?

    **Solution**

    Sub $t=3.5$ into the equation $h=-5.5t^2+ 23.65t+1.125$.

    $\begin{aligned} h &= -5.5(3.5)^2 + 23.65(3.5)+1.125 \\ &= -5.5(12.25) + 23.65(3.5) + 1.125 \\ &= -67.375 + 82.775+1.125 \\ &= 16.525 \end{aligned}$

    It is also possible to get an approximate answer by looking for the point on the parabola of best fit that has a $t$-coordinate of $3.5$.

    ![](../../../assets/cemc/quadratic-relations/fb2535c3-Ex2-5.svg)

    The $h$-coordinate of this point looks like it is approximately $17$. If using a graphing calculator, the $h$-coordinate is found to be $16.525$.

    Therefore, the ball is approximately $16.5$ metres above the ground after $3.5$ seconds.

### Try This Revisited

Let's return to the Try This problem from the beginning of the lesson. Consider the pattern below.

**Figure 1**

**Figure 2**

**Figure 3**

**Figure 4**

![Row 1 contains 5 green squares.](../../../assets/cemc/quadratic-relations/f8105096-TryThisRevisited-a.svg)

![Add a blue square to the start of the first row of Figure 1. Building left-aligned on top of Row 1, in the second row there are 5 blue squares.](../../../assets/cemc/quadratic-relations/7cd3db66-TryThisRevisited-b.svg)

![Add another red square to the start of the first and second row of Figure 2. Building left-aligned on top of Row 2, in the third row there are 6 red squares.](../../../assets/cemc/quadratic-relations/2ce92b3f-TryThisRevisited-c.svg)

![Add a purple square to the start of the first, second and third row of Figure 3. Building left-aligned on top of Row 3, in the fourth row there are 7 purple squares.](../../../assets/cemc/quadratic-relations/569143fb-TryThisRevisited-d.svg)

<!-- -->

1.  Consider the pattern. How many squares would be in figure 100?
2.  Can we come up with an algebraic formula for the number of squares in figure $x$?

Note that there are $5$ squares in figure 1, $11$ squares in figure 2, $19$ squares in figure 3 and $29$ squares in figure 4.

The colored version shows how the pattern is growing. To create figure 2, $6$ squares are added to figure 1. To create figure 3, $8$ squares are added to figure 2, and $10$ squares are added to figure 4.

This type of visualization would be helpful if we were only being asked for the number of squares in figure 7. We could extend the pattern to figure 5, then figure 6, then figure 7. It is probably not reasonable for us to do this all the way up to figure 100.

In fact, it would be ideal if we could directly predict the number of squares in a figure from its figure number without having to know any of the previous values. In order to do this, it is best to forget the original color scheme and use color in a slightly different way.

Here, we see the same pattern with different coloring. This will allow us to see how the pattern growth relates directly to the figure number, or to $x$. It's important to note that there are many other ways of visualizing this pattern. This particular coloring will lead us to an equation in standard form, while other colorings might lead us to an equivalent equation in a different form.

**Figure 1**

**Figure 2**

**Figure 3**

**Figure 4**

![Row 1 contains 5 squares. The first square is red, the next three squares are green, and the fifth square is grey.](../../../assets/cemc/quadratic-relations/3bffa2be-TryThisRevisited-5.svg)

![Add another red square to the start of the first row of Figure 1. Building left-aligned on top of Row 1, in the second row there are 5 squares. The first two squares are red, and the next three are green.](../../../assets/cemc/quadratic-relations/438c858e-TryThisRevisited-7.svg)

![Add another red square to the start of the first and second row of Figure 2. Building left-aligned on top of Row 2, in the third row there are 6 squares. The first three squares are red, and the next three are green.](../../../assets/cemc/quadratic-relations/46c01e1e-TryThisRevisited-9.svg)

![Add another red square to the start of the first, second and third row of Figure 3. Building left-aligned on top of Row 3, in the fourth row there are 7 squares. The first four squares are red, and the next three are green.](../../../assets/cemc/quadratic-relations/9499624d-TryThisRevisited-11.svg)

Start by looking at the number of red squares.

You may notice that the number of red squares in figure 1 is $1 ^2$, or $1$.

![Figure 1, with the first red square highlighted.](../../../assets/cemc/quadratic-relations/4ce6c280-TryThisRevisited-5b.svg)

The number of red squares in figure 2 is $2^2$, or $4$.

![Figure 2, with the red squares highlighted.](../../../assets/cemc/quadratic-relations/d4754d48-TryThisRevisited-7b.svg)

The number of red squares in figure 3 is $3^2$, or $9$.

![Figure 3 with the red squares highlighted.](../../../assets/cemc/quadratic-relations/81b24c41-TryThisRevisited-9b.svg)

The number of red squares in figure 4 is $4^2$, or $16$.

![Figure 4 with the red squares highlighted.](../../../assets/cemc/quadratic-relations/105a6981-TryThisRevisited-11b.svg)

If the pattern extends, this suggests that the number of red squares in figure 100 would be $100^2$, or $10~000$, and the number of red squares in figure $x$ will be $x^2$.

One thing to note about the green squares is that they can always be divided into three groups of equal size.

In figure 1, there are three groups of 1 green square.

![Figure 1 with the green squares highlighted.](../../../assets/cemc/quadratic-relations/2a2aba80-TryThisRevisited-6.svg)

In figure 2, there are three groups of $2$ green squares, or $6$ in total.

![Figure 2 with the green squares highlighted.](../../../assets/cemc/quadratic-relations/78893710-TryThisRevisited-8.svg)

In figure 3, there are three groups of $3$ green squares, or $9$.

![Figure 3 with the green squares highlighted.](../../../assets/cemc/quadratic-relations/06c40de2-TryThisRevisited-10.svg)

Figure 4 has three groups of $4$ green squares.

![Figure 4 with the green squares highlighted.](../../../assets/cemc/quadratic-relations/910eb494-TryThisRevisited-12.svg)

Extending this, in figure 100, there would be three groups of $100$ green squares, or $300$ in total. For figure $x$, this would be three groups of $x$ green squares, or $3x$.

Each figure has only one gray square. This includes figure 100 and figure $x$. Now, we can calculate the totals by adding the number of squares of each color. This confirms that our method works properly, since we already know how many squares should be in figures 1, 2, 3, and 4.

The table below summarizes the total number of red squares, green squares, and grey squares for each figure.

| Figure Number | Red<br> Squares | Green<br> Squares | Grey<br> Squares | Total |
| --- | --- | --- | --- | --- |
| 1 | $1^2=1$ | $3\times 1=3$ | $1$ | $1+3+1=5$ |
| 2 | $2^2=4$ | $3\times 2=6$ | $1$ | $4+6+1=11$ |
| 3 | $3^2=9$ | $3\times 3=9$ | $1$ | $9+9+1=19$ |
| 4 | $4^2=16$ | $3\times 4=12$ | $1$ | $16+12+1=29$ |
| $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |
| 100 | $100^2=10~000$ | $3\times 100=300$ | $1$ | $10~000+300+1=10~301$ |
| $x$ | $x^2$ | $3x$ | $1$ | $x^2+3x+1$ |

We also have the answer to our original problem.

<!-- -->

1.  There are a total of $10~301$ squares in figure 100.

2.  Let $y$ be the total number of squares in figure $x$, then

    $$
    y=x^2+3x+1
    $$

    This is a quadratic relation with an equation in standard form. You can now substitute any value for $x$ into this equation to obtain the number of squares in any figured number.

## Equivalent Equations in Factored and Vertex Form

### Example 3

!!! info ""

    For this pattern, find a relation that would allow you to predict the total number of squares from the figure number. Use $x$ to represent the figure number, and $y$ to represent the number of squares.

    **Figure 1**

    **Figure 2**

    **Figure 3**

    **Figure 4**

    ![Each row has 4 squares and there are 2 rows.](../../../assets/cemc/quadratic-relations/ba7e9980-Ex3-1.svg)

    ![Each row has 5 squares and there are 3 rows.](../../../assets/cemc/quadratic-relations/a714e116-Ex3-2.svg)

    ![Each row has 6 squares and there are 4 rows.](../../../assets/cemc/quadratic-relations/de1273ad-Ex3-3.svg)

    ![Each row has 7 squares and there are 5 rows.](../../../assets/cemc/quadratic-relations/247a6719-Ex3-4.svg)

??? success "Solution"

    Each figure is a rectangle with a particular length and width. You may have noticed that the length and the width increased by 1 from one figure to the next. The number of squares in each figure can be seen as the area of the rectangle.

    | Figure Number | Number of Squares | Alternate Expression |
    | --- | --- | --- |
    | 1 |   |   |
    | 2 |   |   |
    | 3 |   |   |
    | 4 |   |   |
    | $\vdots$ |   |   |
    | $x$ |   |   |

    So figure 1 is a $2$-by-$4$ rectangle with an area of $8$. Figure 2 is a $3$-by-$5$ rectangle with an area of $15$. We can continue this for figures 3 and 4. This is helpful. However, for our equation, we need a way to directly relate the figure number to the number of squares.

    You may have noticed that the shorter side of the rectangle is always $1$ unit greater than the figure number, and the longer side of the rectangle is $3$ units greater than the figure number. So for figure 1, we can rewrite the calculation $2 \times 4$ as $1+1\times1+3$. Similarly, for figure 2, the calculation can be written as $2+1\times2+3$. This can also be done for figure 3 and 4.

    Here is a table that summarizes the number of squares in each figure and the alternate expression.

    | Figure Number | Number of Squares | Alternate Expression |
    | --- | --- | --- |
    | 1 | $2 \times 4 = 8$ | $(1+1)(1+3) = 8$ |
    | 2 | $3 \times 5 = 15$ | $(2+1)(2+3) = 15$ |
    | 3 | $4 \times 6 = 24$ | $(3+1) (3+3) = 24$ |
    | 4 | $5 \times 7 = 35$ | $(4+1) (4+3) = 35$ |
    | $\vdots$ | $\vdots$ | $\vdots$ |
    | $x$ |   | $(x+1) (x+3)$ |

    The number of squares is calculated by multiplying the figure number plus $1$ by the figure number plus $3$. This means we can write our equation for the number of squares as $y=(x+1)\times(x+3)$.

    One way of describing this relation is $y=(x+1)(x+3)$.

    For the second equation, consider this recoloring of the figures. It will provide us with a different way of relating the figure number with the number of squares and, thus, a different equation.

    **Figure 1**

    **Figure 2**

    **Figure 3**

    **Figure 4**

    ![2 rows of 4 squares. First row begins with a red square, and the rest are green. Second row begins with a green square, and the rest are grey.](../../../assets/cemc/quadratic-relations/d717664c-Ex3-5.svg)

    ![3 rows of 5 squares. First and second row begins with two red squares, and the rest green. The third row begins with two green squares and the remaining grey.](../../../assets/cemc/quadratic-relations/33d89026-Ex3-7.svg)

    ![4 rows of 6 squares. First, second and third row begins with three red squares, and the rest green. The fourth row begins with three green squares and the remaining grey.](../../../assets/cemc/quadratic-relations/4cbae848-Ex3-9.svg)

    ![5 rows of 7 squares. First, second, third and fourth row begins with four red squares, and the rest green. The fifth row begins with four green squares and the remaining grey.](../../../assets/cemc/quadratic-relations/c18113d5-Ex3-11.svg)

    The number of red squares in figure 1 is given by $1^2$ or $1$. The number of red squares in figure 2 is $2^2$, or $4$. This pattern continues for the other figures. And so the number of red squares in figure $x$ will be $x^2$.

    As for green squares, figure 1 has $4$ groups of $1$ green square.

    ![Figure 1 with green squares highlighted.](../../../assets/cemc/quadratic-relations/105cb3f2-Ex3-6.svg)

    Figure 2 has $4$ groups of $2$ green squares.

    ![Figure 2 with green squares highlighted.](../../../assets/cemc/quadratic-relations/eb719f33-Ex3-8.svg)

    Figure 3 has ‌$4$ groups of ‌$3$ green squares.

    ![Figure 3 with the green squares highlighted.](../../../assets/cemc/quadratic-relations/dd5962bf-Ex3-10.svg)

    Figure 4 has ‌$4$ groups of ‌$4$ green squares.

    ![Figure 4 with the green squares highlighted.](../../../assets/cemc/quadratic-relations/eeb67e3d-Ex3-12.svg)

    Notice that even though we counted the squares in a different way, we still get the correct total for figures $1$ to $4$.

    Our total for figure $x$ is $x^2+4x+3$. And so the second equation for this relation is $y=x^2+4x+3$.

    This is equivalent to the first equation $y=(x+1)(x+3)$.

    In summary:

    | Figure Number | Red Squares | Green Squares | Grey Squares | Total |
    | --- | --- | --- | --- | --- |
    | 1 | $1^2=1$ | $4 \times 1=4$ | $3$ | $1+4+3=8$ |
    | 2 | $2^2=4$ | $4 \times 2=8$ | $3$ | $4+8 + 3=15$ |
    | 3 | $3^2=9$ | $4 \times 3=12$ | $3$ | $9 + 12 + 3=24$ |
    | 4 | $4^2=16$ | $4 \times 4=16$ | $3$ | $16 + 16 + 3=35$ |
    | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |
    | $x$ | $x^2$ | $4x$ | $3$ | $x^2+4x+3$ |

### Check Your Understanding 3

#### Question

Find two different ways to relate the figure number, $x$, to the total number of squares, $y$. Determine two different, but equivalent, quadratic equations.

**Figure 1**

**Figure 2**

**Figure 3**

![](../../../assets/cemc/quadratic-relations/66c2cb53-CYU3-1.png)

![](../../../assets/cemc/quadratic-relations/4d524626-CYU3-2.png)

![](../../../assets/cemc/quadratic-relations/6a0a4ee8-CYU3-3.png)

Adding colour to the three figures above we have:

**Figure 1**

**Figure 2**

**Figure 3**

![1 red square, 8 green squares and 15 grey squares](../../../assets/cemc/quadratic-relations/860ebf4e-CYU3-4.png)

![4 red squares, 16 green squares and 15 grey squares](../../../assets/cemc/quadratic-relations/061a19a1-CYU3-5.png)

![9 red squares, 24 green squares and 15 grey squares](../../../assets/cemc/quadratic-relations/846e0392-CYU3-6.png)

Equation $1$ should be of the form: $y=(x+\boxed{\phantom{\square}})(x+\boxed{\phantom{\square}})$

Equation $2$ should be of the form: $y=x^2+\boxed{\phantom{\square}}x+\boxed{\phantom{\square}}$

??? success "Answer"

    Equation $1$: $y=(x+3)(x+5)$

    Equation $2$: $y=x^2+8x+15$

    **Feedback**

    | Figure<br>Number | Number<br>of Squares | Alternate<br>Expression | Red<br>Squares | Green<br>Squares | Grey<br>Squares | Total |
    | --- | --- | --- | --- | --- | --- | --- |
    | $1$ | $4\times6$ | $(1+3)(1+5)$ | $1^2$ | $8\times1$ | $15$ | $1^2+8(1)+15$ |
    | $2$ | $5\times 7$ | $(2+3)(2+5)$ | $2^2$ | $8\times2$ | $15$ | $2^2+8(2)+15$ |
    | $3$ | $6\times 8$ | $(3+3)(3+5)$ | $3^2$ | $8\times3$ | $15$ | $3^2+8(3)+15$ |
    | $\vdots$ |   | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ | $\vdots$ |
    | $x$ |   | $(x+3)(x+5)$ | $x^2$ | $8x$ | $15$ | $x^2+8x+15$ |

### Example 4

!!! info ""

    Do $y=-2(x-5)^2+15$ and $y=-2x^2+20x-35$ represent the same relation?

??? success "Solution"

    If the two equations represent the same relation, they should produce the same table of values. We can generate two tables of values by selecting $x$ values and substituting them into each equation.

    Let's begin with the first equation. I've selected $3$, $4$, $5$, $6$, and $7$ as my $x$ values, although any selections would be valid as long as they are the same for both tables.

    **Method 1: Compare tables of values**

    **Table 1**

    | $x$ | $y=-2(x-5)^2+15$ |
    | --- | --- |
    | $3$ |   |
    | $4$ |   |
    | $5$ |   |
    | $6$ |   |
    | $7$ |   |

    When we substitute $x=3$ into the equation, we end up with a $y$ value of $7$.

    For $x=3$,

    $$
    \begin{align*} y &= -2(3-5)^2+15 \\ &= -2(-2)^2+15 \\ &= -2 (4) + 15 \\ &= -8 + 15 \\ &= 7 \end{align*}
    $$

    Similar calculations are completed for the rest of the $y$ values.

    **Table 1**

    | $x$ | $y=-2(x-5)^2+15$ |
    | --- | --- |
    | $3$ | $7$ |
    | $4$ | $13$ |
    | $5$ | $15$ |
    | $6$ | $13$ |
    | $7$ | $7$ |

    Now let's turn to the second equation. We will substitute the same $x$ values into the equation. And if the relations are the same, all of the $y$ values in the table will be the same.

    **Method 1: Compare tables of values**

    **Table 2**

    | $x$ | $y=-2x^2+20x-35$ |
    | --- | --- |
    | $3$ |   |
    | $4$ |   |
    | $5$ |   |
    | $6$ |   |
    | $7$ |   |

    We begin with $x=3$,

    $$
    \begin{align*} y &= -2(3)^2+20(3)-35 \\ &= -2(9)+20(3)-35\\ &= -18+60-35 \\ &= 7 \end{align*}
    $$

    And after following proper order of operations, we obtain a $y$ value of $7$. Similar calculations for the other $x$ values lead to the same $y$ values as the first equation.

    **Table 2**

    | $x$ | $y=-2x^2+20x-35$ |
    | --- | --- |
    | $3$ | $7$ |
    | $4$ | $-2(4)^2+20(4)-35 = 13$ |
    | $5$ | $-2(5)^2+20(5)-35 = 15$ |
    | $6$ | $-2(6)^2+20(6)-35 = 13$ |
    | $7$ | $-2(7)^2+20(7)-35 = 7$ |

    Both equations produce the same table of values, so it appears that they represent the same relation. Now it is entirely possible that for other $x$ values, these two equations produce different $y$ values. However, for now, this is enough information to convince me that the two relations are the same.

    If we want to be sure, we can enter both equations into a graphing calculator. Both equations would produce the same graph. And this would confirm for us that both equations represent the same relation. In a future lesson, we will look at some algebraic methods that allow us to prove that two relations are the same.

    **Method 2: Compare graphs**

    If we want to be sure, we can enter both equations into a graphing calculator. Both equations would also produce the same graphs; therefore, they represent the same relation. In a future lesson, we will look at some algebraic methods that allow us to prove that two relations are the same.

    **Graph 1:** $y=-2(x-5)^2+15$

    **Graph 2**: $y=-2x^2+20x-35$

    ![The graph of y equals negative 2 times quantity x minus 5 all squared plus 15.](../../../assets/cemc/quadratic-relations/02b95b33-Ex4.svg)

    ![The graph of y equals negative 2 times x squared plus 20 x minus 35.](../../../assets/cemc/quadratic-relations/02b95b33-Ex4.svg)

### Equivalent Equations

In the last two examples, we saw two types of equations that are equivalent to equations in standard form. Equivalent equations represent the same relation, and produce the same graph and table of values.

In a previous example, we saw that in **standard form,**

$$
y=x^2+4x+3
$$

which is equivalent to,

$$
y=(x+1)(x+3)
$$

which is in **factored form**.

In another example, we saw that in **standard form**

$$
y=-2x^2+20x-35
$$

is equivalent to,

$$
y=-2(x-5)^2+15
$$

which is in **vertex form.**

In the next lessons, you will be discussing factored form and vertex form in much greater depth.

### Check Your Understanding 4

#### Question

<!-- -->

1.  Which of the equations below represent the same relation as $y = -x^{2} + x + 12$?

    <!-- -->

    a.  $y=-(x-3)(x+4)$
    b.  $y=-(x+3)(x-4)$

2.  Which of the equations below represent the same relation as $y = 3x^{2} - 6x + 1$?

    <!-- -->

    a.  $y=3(x-1)^2-2$
    b.  $y=3(x+1)^2-2$

??? success "Answer"

    <!-- -->

    1.  b\. $y=-(x+3)(x-4)$
    2.  a\. $y=3((x-1)^2-2)$

    **Feedback**

    <!-- -->

    1.  $y=-(x+3)(x-4)$ represents the same relations as $y = -x^{2} + x + 12$. They will produce the same table of values and the same graph.
    2.  $y=3((x-1)^2-2)$ represents the same relation as $y = 3x^{2} - 6x + 1$. They will produce the same table of values and the same graph.

    You may have noticed that it is easier to show that two relations are not the same. As soon as you find any $x$-value that produces a different $y$-value in different equations, you can be certain that the two relations are different.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we:

    <!-- -->

    -   Verified that quadratic relations with equations given in standard form have constant second differences.
    -   Learned how to identify the direction of opening of the parabola and the $y$-intercept from an equation in standard form.
    -   Solved problems involving the standard form of a quadratic relation.
    -   Investigated equivalent equations in standard, factored, and vertex form.

    **Important Ideas**

    <!-- -->

    -   The equation of a quadratic relation is in standard form if it is written as $y=ax^2+bx+c$, where $a$, $b$, and $c$ are any real numbers, but $a \neq 0$.
    -   If $a \gt 0$, the parabola opens up. If $a \lt 0$, the parabola opens down. The $y$-intercept is $c$.

### Take It With You

Your friend thinks that $y=x(x+1)(x+2)$ is a quadratic relation.

How would you convince them that it is not?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The Standard Form of a Quadratic Relation.

## Explore This 1

### Explore This 1

#### This review item is taken from* Exploring Standard Form.

<div class="applet" style="aspect-ratio: 770 / 650"><iframe src="https://www.geogebra.org/material/iframe/id/apgncbts/width/770/height/650/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/apgncbts)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/apgncbts](https://ggbm.at/apgncbts)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Exploring Standard Form.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Equivalent Equations in Factored and Vertex Form.

<div class="applet" style="aspect-ratio: 850 / 700"><iframe src="https://www.geogebra.org/material/iframe/id/tabptzyq/width/850/height/700/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/tabptzyq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/tabptzyq](https://ggbm.at/tabptzyq)</small>

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Equivalent Equations in Factored and Vertex Form.

## Exercises

1.  <!-- -->

    a.  Complete the tables for each quadratic relation whose equations are given in standard form. Show that the second differences are constant for both relations.

        <!-- -->

        i.  $y=2x^2+x-4$

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=2x^2+x-4&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2"> </td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        ii. $y=-3x^2-5x+12$

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=-3x^2-5x+12&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2"> </td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    b.  When the $x$-values are increasing by $1$, there is a relationship between the second differences and the value of $a$ in the equation of the relation. Can you identify the relationship?

    c.  Use your answer from part ii) to predict what the second differences would be in a table (where the $x$-values are increasing by $1$) representing the relation $y=\dfrac12x^2-x$.

2.  The following two relations approximate different populations:

    Which of the two populations has a maximum? Justify your answer.

    <!-- -->

    -   The number of crocodile nests in Florida can be approximated by the equation $C=0.0771t^2-11.7963t+455.5$, where $C$ represents the number of nests and $t$ represents the number of years after 1900 (i.e., $t=0$ represents the year 1900).
    -   $P=-0.4225t^2+49.01t+243.88$ approximates the population of Detroit, $P$ in thousands, where $t$ also represents the number of years after 1900. ($t=0$ represents the year 1900).

3.  Jasmine throws a rock off a cliff. The height, $h$, in metres, of the rock above the ground can be related to the time, $t$, in seconds, by the equation $h=-4.9t^2+10.2t+210$.

    <!-- -->

    a.  What is the initial height of the rock?

    b.  What is the height of the rock at $3$ seconds?

    c.  Use graphing technology to answer each of the following:

        <!-- -->

        i.  What is the maximum height of the rock?
        ii. How long does it take for the rock to hit the ground?

4.  Here is a set of data that has been collected on a vehicle's fuel efficiency at various speeds. The higher the fuel efficiency, the farther the vehicle can drive on one tank of gas.

    | Speed<br> (km per h) | Fuel Efficiency<br> (km per L) |
    | --- | --- |
    | $20$ | $10.4$ |
    | $30$ | $11.1$ |
    | $40$ | $11.6$ |
    | $50$ | $12.3$ |
    | $60$ | $12.5$ |
    | $70$ | $12.8$ |
    | $80$ | $13.1$ |
    | $90$ | $12.9$ |
    | $100$ | $12.4$ |
    | $110$ | $11.4$ |

    <!-- -->

    a.  Why does a quadratic model suit this data better than a linear model?

    b.  Use a spreadsheet or graphing technology to find the equation of the parabola of best fit (using quadratic regression). The steps required to complete this will vary depending on the technology chosen.

    c.  Use the equation from part b) and graphing technology (if needed) to answer the following:

        <!-- -->

        i.  Predict the fuel efficiency for this vehicle at a speed of $125$ km per h.
        ii. What is the maximum fuel efficiency for this vehicle? At what speed does it occur?

5.  Consider the following pattern. The relationship between the number of circles and the figure number is quadratic.

    **Figure 1**

    ![Circles set into a 3 by 3 gird where the center circle and the bottom right corner circle are missing.](../../../assets/cemc/quadratic-relations/148be06b-Q5-1.svg)

    $7$ circles

    **Figure 2**

    ![](../../../assets/cemc/quadratic-relations/1defcf95-Q5-2.svg)

    $17$ circles

    **Figure 3**

    ![](../../../assets/cemc/quadratic-relations/f5cb50ca-Q5-3.svg)

    $31$ circles

    In Figure 1, circles from a 3 by 3 grid where circles are missing from the following positions:

    <!-- -->

    -   Row 2 has a circle in column 2 missing.
    -   Row 3 has a circle in column 3 missing.

    In Figure 2, circles form a 5 by 5 gird where circles are missing from the following positions:

    <!-- -->

    -   Rows 2 and 3 have circles in columns 2 and 3 missing.
    -   Rows 4 and 5 have circles in columns 4 and 5 missing.

    In Figure 3, circles form a 7 by 7 gird where circles are missing from the following positions:

    <!-- -->

    -   Rows 2, 3, and 4 have circles in columns 2, 3, and 4 missing.
    -   Rows 5, 6, and 7 have circles in columns 5, 6, and 7 missing.

    <!-- -->

    a.  How many circles would appear in Figure 4?
    b.  How many circles would appear in Figure 50?
    c.  Come up with an algebraic formula relating the number of circles, $y$, to the figure number, $x$.

6.  <!-- -->

    a.  Find the $y$-intercept of the relation $y=-5(x-2)(x-12)$.
    b.  Is the relation in part a) equivalent to the relation $y=-5x^2+70x+120$? Why or why not?

7.  A parabola has a $y$-intercept of $4$ and also passes through the points $(2, -1)$ and $(-1, 10)$. Determine the equation of this quadratic relation in standard form.

8.  Consider the two parabolas $y=ax^2+bx+c$ and $y=cx^2+bx+a$, where $a, c \neq 0$.

    Show that these parabolas will always intersect at $x=-1$ and $x=1$.

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  &nbsp;

                <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=2x^2+x-4&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            ii. &nbsp;

                <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y=-3x^2-5x+12&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(14&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(12&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-14&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-10&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        b.  The second differences are $2a$.

        c.  $1$

    2.  The population of Detroit has a maximum.

    3.  <!-- -->

        a.  $210$ m

        b.  $196.5$ m

        c.  <!-- -->

            i.  Approximately $215.3$ m
            ii. Approximately $7.7$ s

    4.  <!-- -->

        a.  Answers may vary.

        b.  Let $x$ represent the speed in km per h and let $y$ represent the fuel efficiency in (km per L).

            $y=-0.0009x^2+0.1352x+7.8708$

        c.  <!-- -->

            i.  Approximately $10.7$ km per L
            ii. Maximum fuel efficiency: $12.9$ km per L, when driving at approximately $75$ km per h.

    5.  <!-- -->

        a.  $49$
        b.  $5201$
        c.  $y=2x^2+4x+1$

    6.  <!-- -->

        a.  $-120$
        b.  The relations are not equivalent.

    7.  $y=\dfrac76x^2-\dfrac{29}6x+4$

    8.  Answers may vary.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        -   For $C=0.0771t^2-11.7963t+455.5$, $a=0.0771$. Because $a \gt 0$, the parabola opens up and so it has a minimum.
        -   For $P=-0.4225t^2+49.01t+243.88$, $a=-0.4225$. Since $a \lt 0$, this parabola opens down and has a maximum.

        The population of Detroit has a maximum.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The fuel efficiency is not strictly increasing as speed increases; it increases up to a certain speed (around $80$ km per h) and then begins to decrease again. Graphically, the points would form more of a parabola than a line. So, a quadratic model is more suitable than a linear model.

        b.  The fuel efficiency depends on the speed, so let $x$ represent the speed in km per h and let $y$ represent the fuel efficiency in (km per L).

            After entering the data in a graphing calculator or spreadsheet that can perform quadratic regression and performing the required steps with that technology , we obtain the following equation:

            $y=-0.0009x^2+0.1352x+7.8708$

        c.  <!-- -->

            i.  Substitute $x=125$ into the equation from part b).

                $\begin{aligned} y&=-0.0009(125)^2+0.1352(125)+7.8708 \\ &\approx 10.7 \end{aligned}$

                Thus, the fuel efficiency for this vehicle is $10.7$ km per L when driving at a speed of $125$ km per h.

            ii. Use graphing technology to generate the graph.

                ![A parabola that opens downwards with vertex at (75.111, 12.948).](../../../assets/cemc/quadratic-relations/c2a06c25-Q4.svg)

                Using the graphing calculator, we can identify the vertex at approximately $(75, 12.9)$.

                Thus, the maximum fuel efficiency is approximately $12.9$ km per L, and it occurs when driving at a speed of approximately $75$ km per h. \
                (You may have noticed that this fuel efficiency is less than the maximum fuel efficiency in the table. This is because we are using a parabola of best fit - it doesn't pass through all of the points in the table.)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  To find the $y$-intercept, substitute $x=0$.

            $\begin{aligned} y &= -5(0-2)(0-12) \\ &= -5(-2)(-12) \\ &= -120 \end{aligned}$

            So the $y$-intercept of $y=-5(x-2)(x-12)$ is $-120$.

        b.  The $y$-intercept of $y=-5x^2+70x+120$ is $120$ (since that is the constant, or $c$, in the equation). That is not the same $y$-intercept as the relation in part a), so the two relations are not equivalent.

    7.  There is no solution provided for this question.

    8.  Substitute $x=1$ into both relations.

        For the first relation, we get $y=a(1)^2+b(1)+c$, or $y=a+b+c$.

        For the second relation, we get $y=c(1)^2+b(1)+a$, or $y=c+b+a$, which is equal to $y=a+b+c$.

        So the point $(1, a+b+c)$ lies on both parabolas; that is, the parabolas intersect when $x=1$.

        Similarly, substitute $x=-1$ into both relations.

        For the first relation, this gives $y=a(-1)^2+b(-1)+c$, or $y=a-b+c$.

        For the second relation, this gives $y=c(-1)^2+b(-1)+a$, or $y=c-b+a$, which is equal to $y=a-b+c$.

        So the point $(-1, a-b+c)$ lies on both parabolas; that is, the parabolas intersect when $x=-1$.

        Therefore, $y=ax^2+bx+c$ and $y=cx^2+bx+a$ intersect at $x=1$ and $x=-1$, as required.

        **Alternate Solution**

        There are two cases to consider: either $a=c$, or $a \neq c$.

        **Case 1: $a =c$**

        Since $a=c$, both parabolas are the same. So they will intersect at any value of $x$, including when $x=-1$ or $x=1$.

        **Case 2: $a \neq c$**

        The two parabolas intersect when $ax^2+bx+c=cx^2+bx+a$.

        Subtracting $bx$ from both sides of the equation gives a simpler equation that we can solve for $x$.

        $\begin{aligned} ax^2+c &= cx^2+a \\ ax^2-cx^2 &= a-c \\ (a-c)x^2 &= a-c \\ \end{aligned}$

        Since $a \neq c$, this means that $a-c \neq 0$ and so we can divide both sides of the equation by $a-c$.

        (Remember that we should not divide both sides of an equation by $0$.)

        So $x^2 = \dfrac{a-c}{a-c}$, or $x^2 = 1$.

        It follows that $x=-1$ or $x=1$.

        Therefore, when $a \neq c$, the two parabolas cross at $x=-1$ or $x=1$.

        In both cases, the parabolas cross at $x=-1$ or $x=1$, as required.
