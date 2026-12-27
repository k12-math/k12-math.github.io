---
title: "Curve Sketching and the First Derivative"
source: "https://courseware.cemc.uwaterloo.ca/11/22/assignments/162"
course: "Calculus and Vectors"
---

# Curve Sketching and the First Derivative

## Lesson Part 1

### Introduction

Given a function $f(x)$, a quick way to get an idea of its behaviour is to sketch the graph of $y=f(x)$.

This is often done by plotting discrete points and then connecting the points with a smooth curve.

The uncertainty in this approach is clear if one asks the following reverse question.

Given a discrete set of points $(x,y)$, what might be the behaviour of a corresponding function $f(x)$?

Consider the graph shown on the screen. How would we connect these points?

![Points plotted on a Cartesian axis.](../../../assets/cemc/calculus-and-vectors/89a9d196-intro_1.png)

Would the function look like this?

![All points connected in order from left to right with a smooth curve along the shown axis.](../../../assets/cemc/calculus-and-vectors/b4c72cce-intro_2.png)

Or would the function look like this?

![The function appears to have a vertical asymptote at x is 3 quarters. There appears to be some discontinuity at x is negative 1. Points are smoothy connected otherwise.](../../../assets/cemc/calculus-and-vectors/80449775-intro_3.png)

There are many possibilities!

Even if we know the function $f(x)$ and use a sophisticated computer graphing tool, there is no guarantee that the resulting graph will reveal all the essential features of the function.

Consider these computer generated plots of the function

$$
y= \dfrac{x-3}{\sqrt{5x+1}-\sqrt{3x+7}}
$$

![The x-axis shows the interval 0 to 6 and the function displays as a smooth curve.](../../../assets/cemc/calculus-and-vectors/90a113de-comp_1.png)

![The x-axis shows the interval 2 point 999 to 3 point 001 and the function displays as a straight line.](../../../assets/cemc/calculus-and-vectors/dc45f9c8-comp_zoomed.png)

The function is actually undefined at $x=3$, where it has the indeterminate form $\frac{0}{0}$.

Yet even if we ask the graphing program to zoom in on a small interval about that point, it does not reveal this fact.

One must always keep in mind that computers plot a discrete set of points and make assumptions about the function's behaviour between these points.

Thus, caution is advisable with curve sketching.

We need the methods of calculus to analyze $f(x)$ first and to generate a sketch of $y=f(x)$ which accurately portrays the essential qualitative features of $f$.

This process will be the focus of this unit.

Then, if needed, we can confidently use computers to generate quantitative information, knowing the relevant intervals of $x$ and $y$ and the points where special care is needed.

In this module, students will explore how the first derivative can give us evidence as to the behavior of a graph.

## Lesson Part 2

### Intervals of Increase and Decrease of a Function

A function, $f$, is increasing over an interval if the graph, $y=f(x)$, rises from left to right; in other words, if $y$ increases as $x$ increases.

The definition of an increasing function is as such.

A function is increasing on an interval $I$ if, for any pair of points, $x_1 \lt x_2$ in $I$, $f(x_1) \lt f(x_2)$.

For example, let's consider the graph of $y=f(x)=x^3$. When we consider this graph from left to right, we see that the value of the points increase throughout its domain.

Consider a tangent line drawn to any point along the graph of $y=f(x)=x^3$.

Except for at $x=0$, every tangent line drawn to this curve will have a positive slope.

![An animation of a point and tangent following the function y = x to the exponent 3.](../../../assets/cemc/calculus-and-vectors/f14d1ec2-positiveanimate.gif)

This means that $f'(x) \gt 0$ for all $x\in\mathbb{R}$ where $x\neq 0$.

When $x=0$, $f'(0)=0$, so there is a critical point at $x=0$ with a horizontal tangent line to $y=x^3$ at $(0,0)$.

Clearly, the graph $y=f(x)$ will be increasing whenever the tangent line to the graph has a positive slope, provided a tangent line exists. Thus, we have property 1.

**Property 1:** If $f'(x) \gt 0$ for all $x$ in an interval $I$, then $f(x)$ is increasing on $I$.

For example, consider the function $f(x)=x^3$.

![](../../../assets/cemc/calculus-and-vectors/446697aa-prop1_1.png)

The derivative is $f'(x)=3x^2$, and so $f'(x)$ is positive for all $x \neq 0$.

In particular, we have $f'(x) \gt 0$ for all $x \gt 0$ and so by property 1, $f(x)$ must be increasing on the entire interval $x\gt 0$.

This property is confirmed by looking at the graph of $f(x)$ on $x \gt 0$.

![](../../../assets/cemc/calculus-and-vectors/47d4ed54-prop1_2.png)

Similarly, we have $f'(x)\gt 0$ for all $x\lt 0$ and so $f(x)$ must be increasing on the entire interval $x\lt 0$ as well.

This is also confirmed by looking at the graph of $f(x)$ on $x\lt 0$.

![](../../../assets/cemc/calculus-and-vectors/83c0fb90-prop1_3.png)

What can be said about an interval containing the point $x=0$?

We cannot have $f'(x)\gt 0$ for an interval containing $x=0$, but $f(x)$ is in fact increasing over these intervals as well.

This example shows that the converse of property 1 is **not** true.

**Converse of Property 1:** If $f(x)$ is increasing on an interval $I$, then $f'(x) \gt 0$ for all $x$ in $I$.

From the graph, we can see that $f(x)=x^3$ is increasing on its entire domain. In particular, it is increasing over the interval $(-1,1)$. We can see this by simply comparing function values on this interval.

However, since this interval contains $x=0$ and $f'(0)=0$, we do not have $f'(x)\gt 0$ for all $x$ in $(-1,1)$.

Therefore, the converse of property 1 does **not** hold in general. In other words, functions can still be increasing over an interval even if the tangent lines don't all have positive slopes.

It is also possible that $f'(x)$ does not exist but $f$ is still increasing or decreasing. Let's consider this case in the next example.

For example, consider the function

$\begin{aligned} f(x) = \begin{cases} \dfrac{3}{2} \lvert x \rvert &\text{ for } x\leq 2 \\ & \\ (5-x)(x-1) &\text{ for } x \gt 2\end{cases}\end{aligned}$

which increases on $0 \lt x \lt 3$, yet $f'(2)$ does not exist since the slope is $\frac{3}{2}$ to the left of $x=2$, but approaches $2$ from the right.

![The function f(x) is a piecewise function.](../../../assets/cemc/calculus-and-vectors/c63e70a0-piece.png)

## Lesson Part 3

### Intervals of Increase and Decrease of a Function

A function, $f$, is decreasing over an interval if the graph, $y=f(x)$, falls from left to right; in other words, if $y$ decreases as $x$ increases.

The definition of a decreasing function is as follows.

A function is decreasing on an interval $I$ if, for any pair of points, $x_1 \lt x_2$ in $I$, $f(x_1) \gt f(x_2)$.

For example, let's consider the graph of $y=f(x)=-x^3$. This function decreases through its domain.

Consider a tangent line drawn to any point along the graph of $y=f(x)=-x^3$.

Except for $x=0$, every tangent line drawn to this curve will have a negative slope.

![An animation of a point and tangent following the function y = negative x to the exponent 3.](../../../assets/cemc/calculus-and-vectors/178300ca-negativeanimate.gif)

This means that $f'(x) \lt 0$ for all $x \in \mathbb{R}$ where $x\neq 0$.

At $x=0$, $f'(0)=0$, and the tangent line to $y=-x^3$ is horizontal at $(0,0)$.

Clearly, the graph of $y=f(x)$ will be decreasing whenever the tangent line to the graph has a negative slope, if a tangent exists. Thus, we have property 2.

**Property 2:** If $f'(x) \lt 0$ for all $x$ in an interval $I$, then $f(x)$ is decreasing on $I$.

For example, consider the function $f(x)=-x^3$.

![](../../../assets/cemc/calculus-and-vectors/1d5f0d29-prop2_4.png)

The derivative is $f'(x)=-3x^2$.

In particular, we have $f'(x)\lt 0$ for all $x\neq 0$ and so $f(x)$, by property 2, must be decreasing on the intervals $x\gt 0$ and $x\lt 0$.

This is confirmed by looking at the graph of $f(x)$ on each of these intervals.

What can be said about an interval containing $x=0$?

Again, we show that the converse of property 2 does not hold in general. Here's the statement of the converse.

**Converse of Property 2:** If $f(x)$ is decreasing on an interval $I$, then $f'(x)\lt 0$ for all $x$ in $I$.

Is this always true?

We can see that $f(x)=-x^3$ is decreasing on its entire domain. Again, we can see this by simply comparing function values. In particular, it is decreasing over the interval $(-1,1)$.

But since this interval contains $x=0$ and $f'(0)=0$, we do not have $f'(x) \lt 0$ for all $x$ in $(-1,1)$.

Therefore, the converse to property 2 does **not** hold in general. This means that functions can still be decreasing over an interval even if the tangent lines don't all have negative slopes.

## Investigation

See the investigation in the side navigation.

## Lesson Part 4

### Investigation Discussion

From the investigation, we see that critical points (points where $f'(x) =0$; in other words, the slope of the tangent is horizontal, or points where $f'(x)$ does not exist) separate the intervals of increase from the intervals of decrease.

Let's now use our knowledge of the intervals of increase and decrease and critical points to complete the following example.

### Examples

#### Example 1

With the aid of graphing technology, find where the function $f(x)=x^5-5x^3+5x^2$ is increasing and where it is decreasing.

??? success "Solution"

    To begin, let's graph this function.

    ![](../../../assets/cemc/calculus-and-vectors/15908dd1-ex1_1.png)

    Beginning at the left side of the graph, we see that, initially, the $y$-values rise as we move towards the right.

    Therefore, the graph is increasing.

    ![](../../../assets/cemc/calculus-and-vectors/18f61bf3-ex1_2.png)

    At $x=-2$, we reach a critical point having a horizontal tangent.

    As we continue to move towards the right, the $y$-values now fall and thus the graph is decreasing.

    ![](../../../assets/cemc/calculus-and-vectors/7811b371-ex1_3.png)

    The next critical point reached is at $x=0$.

    After this critical point, the $y$-values begin to rise again, so $f(x)$ is increasing.

    ![](../../../assets/cemc/calculus-and-vectors/234bdb1b-ex1_4.png)

    The final critical point is at $x=1$; however, unlike the behaviour of critical points previously seen, the graph remains increasing for $x\gt 1$.

    In summary, $f(x)$ increases on the intervals $x \lt -2$ and $x\gt 0$, while $f(x)$ decreases in the interval $-2 \lt x\lt 0$.

    Now, you may be asking yourself, “but how do we determine intervals of increase and decrease algebraically?” We will use the first derivative test to find these.

### Check Your Understanding A

#### Question—Version 1

Given the graph of the function $f$, answer the questions appearing below.

![The function, described in detail below.](../../../assets/cemc/calculus-and-vectors/30196363-q2v1.png)

**Image Description:** The function has endpoints at approximately $(-7, -6)$ and $(6, 7)$. Between endpoints, it follows a general positive cubic shape with turning points at approximately $(-2, 4)$ and $(4, -2)$.

<!-- -->

a.  At which point(s) in the interval shown is $f'(x)=0$?

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    i.  $-7 \lt x \lt -2$
    ii. $-2 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 6$
    v.  $f(x)$ is never increasing.

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    i.  $-7 \lt x \lt -2$
    ii. $-2 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 6$
    v.  $f(x)$ is never decreasing.

#### Answer—Version 1

<!-- -->

a.  $f'(x)=0$ when $x=-2,4$.

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    iv. $4 \lt x \lt 6$

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    iii. $0 \lt x \lt 4$

#### Feedback—Version 1

From the graph, we see that $f(x)$ has horizontal tangents at $x=-2,4$. Therefore, $f'(x)=0$ when $x=-2,4$.

Since the slope of the tangent line to $f(x)$ is positive on $-7 \lt x \lt -2$, $4 \lt x \lt 6$, it is increasing on those intervals, as well.

Since the slope of the tangent line to $f(x)$ is negative on $-2 \lt x \lt 0$, $0 \lt x \lt 4$, it is decreasing on those intervals, as well.

#### Question—Version 2

Given the graph of the function $f$, answer the questions appearing below.

[:material-image-outline: Figure: The graph of the function, described in detail below. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Gr12CaAn000/Public_Html/CurveSketchingAndTheFirstDerivative/images/q2v2.png){ .figure-link }

**Image Description:** There is a vertical asymptote at $x=-4$. To the left of the asymptote, the function follows an increasing exponential curve. To the right of the asymptote, the function has a negative cubic shape, with an inflection point around the origin, until approximately $(4, -8)$. At this point, there is a cusp where the function then begins increasing in a positive cubic shape, with an inflection point around $(8,0)$.

<!-- -->

a.  At which point(s) in the interval shown is $f'(x)=0$?

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    i.  $-10 \lt x \lt -4$
    ii. $-4 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 10$
    v.  $f(x)$ is never increasing.

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    i.  $-10 \lt x \lt -4$
    ii. $-4 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 10$
    v.  $f(x)$ is never decreasing.

#### Answer—Version 2

<!-- -->

a.  $f'(x)=0$ DNE.

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    iv. $4 \lt x \lt 10$

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    iii. $0 \lt x \lt 4$

#### Feedback—Version 2

From the graph, we see that $f(x)$ has no horizontal tangents, so there are no points where $f'(x)=0$.

Since the slope of the tangent line to $f(x)$ is positive on $-10 \lt x \lt -4$, $4 \lt x \lt 10$, it is increasing on those intervals, as well.

Since the slope of the tangent line to $f(x)$ is negative on $-4 \lt x \lt 0$, $0 \lt x \lt 4$, it is decreasing on those intervals, as well.

## Lesson Part 5

### The First Derivative Test: Determining Intervals of Increase and Decrease Algebraically

We have seen that critical points separate the intervals of increase from the intervals of decrease.

Also, if the value of the derivative is positive, i.e., $f'(x)\gt 0$, then $f(x)$ is increasing, and if the value of the derivative is negative, i.e., $f'(x) \lt 0$, $f(x)$ is decreasing.

To algebraically determine a function's intervals of increase and decrease, we first need to determine the positions of the critical points. This will tell us the possible boundaries of each interval of increase or decrease.

Then, we will test points inside these intervals to determine if the slope of the tangent is positive or negative, which tells us if $f(x)$ is increasing or decreasing.

Let's try this method for the function we previously saw in the example: $f(x)=x^5-5x^3+5x^2$.

This function is a polynomial and therefore it is differentiable for all points within its domain, $x\in\mathbb{R}$.

Thus, the critical points will only occur when $f'(x)=0$, since there are no points on the curve where $f'(x)$ does not exist.

The first derivative gives another polynomial function:

$$
f'(x) = 5x^4-15x^2+10x
$$

Since the critical points to this curve will occur when $f'(x)=0$, we solve this equation for $x$, and we get

$\begin{aligned} 0&= 5x^4-15x^2+10x \\ 0&=5x(x^3-3x+2) \end{aligned}$

Using the factor theorem (to solve for $x$), when $x=1$, we see that the quantity inside the brackets equates to the following: $x^3-3x+2 = (1)^3 -3(1) +2 =0$.

Therefore, the expression $x^3-3x+2$ has a factor $(x-1)$.

Now that we have identified a factor of this expression, using synthetic or long division, divide $x^3-3x+2$ by $(x-1)$ to get $x^2+x-2$.

Thus, when we set $f'(x)=0$, we see that $f'(x)$ can be factored as follows:

$\begin{aligned} 0 &=5x(x-1)(x^2+x-2) \\ 0& = 5x(x+2)(x-1)^2 \end{aligned}$

Therefore, critical points occur at $x=-2$, $0$, and $1$.

These will serve as the boundary points for our intervals.

Let's summarize the required information in a table. Start by arranging the critical points from least to greatest. Once you've arranged the critical points from least to greatest, now make the possible intervals of increase and decrease, starting with the smallest value.

So beginning at $x = -2$, we have the interval $x\lt-2$. The next largest critical point is $0$, so the next possible interval will be $-2 \lt x\lt 0$. In other words, $-2$ is less than $x$, which is less than $0$.

Finally, the last critical point is at $1$, so we have the following two intervals. We have when $0 \lt x \lt 1$, in other words, $0$ is less than $x$, which is less than $1$. And the last interval is for values where $x\gt 1$.

This gives us a table with four column intervals: $x\lt-2$, followed by $-2 \lt x\lt 0$, followed by $0 \lt x \lt 1$, and finally $x\gt 1$. We then create two header rows: one for the derivative of the function, labelled $f'(x)$, where we indicate whether this is positive or negative in the interval, and one for the function, labelled $f(x)$, where we indicate whether this is increasing or decreasing as a result of our findings for $f'(x)$.

Now, we test if $f'(x)$ is positive or negative within these intervals.

Choose a value of $x$ within the first interval, say $x=-3$.

Now remember, as we are only interested if $f'(x)$ is positive or negative. So you don't actually have to compute this value, we just need to show if this value would be positive or negative.

Substituting $x=-3$ into $f'(x)=5x(x+2)(x-1)^2$, we get $f'(-3)=5(-3)[(-3)+2][(-3)-1]^2$.

Or more simply, we can just consider the sign of each factor: $f'(-3) = (+)(-)(-)(+) = (+)$.

Therefore, $f'(x) \gt 0$ and the function is increasing.

Putting this information for $f(x)=x^5-5x^3+5x^2$ in the table, it confirms the behaviour we previously saw in the original graph when we completed the example.

|   | $x\lt-2$ | $-2 \lt x\lt 0$ | $0 \lt x \lt 1$ | $x\gt 1$ |
| --- | --- | --- | --- | --- |
| $f'(x)$ | $f'(x)\gt 0$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ | $f'(x) \gt 0$ |
| $f(x)$ | Increasing | Decreasing | Increasing | Increasing |

You should see that when $-2 \lt x\lt 0$, $f'(x) \lt 0$, meaning that $f(x)$ is decreasing within this interval. When $0 \lt x \lt 1$, $f'(x) \gt 0$. So we know that $f(x)$ is increasing within this interval. And finally, when $x\gt 1$, $f'(x) \gt 0$, and so $f(x)$ is increasing inside this interval.

We say that $f(x)$ has a turning point at $x=a$ if $f(x)$ is continuous at $x=a$ and $f(x)$ changes from increasing to decreasing or from decreasing to increasing at that $x=a$.

**Note:**\
In the previous example, $f(x)$ has turning points at $x=-2$ and $x=0$, but **not** at $x=1$. The sign of $f'(x)$ changes at $x = -2$ and $x = 0$, but does not change at $x = 1$. That is, only two of the three critical points are also turning points of the function.

### Check Your Understanding B

#### Question

Suppose that $f(x)$ is a differentiable function with first derivative

$f^{\prime}(x)=-5(x-6)(x+8)(x+2)$

<!-- -->

a.  List all critical points of $f(x)$.

b.  On which interval(s) is $f(x)$ increasing?

    <!-- -->

    i.  $-8 \lt x \lt -2$ and $x \gt 6$.
    ii. $x \lt -8$ and $-2 \lt x \lt 6$.
    iii. $x \lt -6$ and $2 \lt x \lt 8$.
    iv. $-6 \lt x \lt 2$ and $x \gt 8$.
    v.  $f(x)$ is never increasing.

??? success "Answer"

    <!-- -->

    a.  Critical points of $f(x)$ are $x = -8,-2,6$.

    b.  On which interval(s) is $f(x)$ increasing?

        <!-- -->

        ii. $x \lt -8$ and $-2 \lt x \lt 6$.

    **Feedback**

    <!-- -->

    a.  Since $f'(x)$ is defined for all $x$, the critical points of $f(x)$ occur when the first derivative equals zero. Since $f^{\prime}(x)=-5(x-6)(x+8)(x+2)$ is in factored form, we find that $f'(x)=0$ when $x=-8$, $x=-2$, and $x=6$. Therefore the critical points of $f(x)$ are at $x=-8$, $x=-2$, and $x=6$.

    b.  The function $f(x)$ is increasing when its first derivative, $f'(x)$ is positive. The following table summarizes the information about the sign of $f'(x)$ on each interval determined by the critical points in a.:

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        |   | $x \lt -8$ | $-8 \lt x \lt -2$ | $-2 \lt x \lt 6$ | $x \gt 6$ |
        | $f'(x)$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ |
        | $f(x)$ | increasing | decreasing | increasing | decreasing |

        We conclude that $f(x)$ is increasing on the intervals $x \lt -8$ and $-2 \lt x \lt 6$.

## Lesson Part 6

### The First Derivative Test: Determining Intervals of Increase and Decrease Algebraically

Critical points also occur for values of $x$ in the domain of $f$ where $f'(x)$ does not exist.

In our discussion of differentiability, we saw that a function is not differentiable at $x$ if any of the following 3 conditions hold.

<!-- -->

1.  $f(x)$ has a discontinuity (infinite discontinuity i.e., vertical asymptote; removable discontinuity i.e., hole; jump discontinuity) or if $f(x)$ has an end-point due to a restriction on its domain.

2.  $f(x)$ is continuous but there is no tangent line to the graph of $y=f(x)$ at $x=a$. This happens if the derivative $f'(x)$ approaches a different value as $x$ approaches $a$ from the left and from the right.

    For example, consider the following three functions that are not differentiable at $x=0$.

    First, we see a graph of $f(x)=\lvert x \rvert$.

    ![](../../../assets/cemc/calculus-and-vectors/f201baec-fdt_1.png)

    At $x = 0$, we have what we call a corner. Notice, that $f'(x)\to -1$ as $x\to 0^-$. However, $f'(x)\to 1$ as $x \to 0^+$. So here, the derivative values do not agree on either side, and so $f(x)$ is not differentiable at $x = 0$.

    In the second graph, we see an example of a cusp. This is the function $f(x)=x^\frac{2}{3}$.

    ![](../../../assets/cemc/calculus-and-vectors/573e74c3-fdt_2.png)

    Here, $f'(x) \to -\infty$ as $x\to 0^-$. And $f'(x) \to +\infty$ as $x\to 0^+$. So here, from either side, as we approach $x = 0$, the tangent lines become very close to vertical and the function seems to curve back on itself.

    In the final example, we see a piecewise function that combines properties from our first two graphs. Here, the function is $f(x)= \begin{cases} -x, &x\lt 0 \\ \sqrt{x}, &x\geq 0\end{cases}$.

    ![](../../../assets/cemc/calculus-and-vectors/a990b427-fdt_3.png)

    Here, we see that $f'(x) \to -1$ as $x\to 0^-$. In fact, it's constant at $-1$ on the left-hand side. However, $f'(x)\to \infty$ as $x\to 0^+$. Here, again, our curve is not differentiable at the point $x = 0$. In this case, we would also say that this graph has a corner at $x = 0$.

3.  $f(x)$ is continuous and there is a tangent line to $y=f(x)$ at $x=a$, but the tangent line is vertical (infinite slope).

    Here, consider the following familiar example $y = \sqrt[3]{x}$.

    ![The function f(x)=x^{1/3} has an undefined derivative at x=0.](../../../assets/cemc/calculus-and-vectors/3d06dcf4-xcubed.png)

    At $x = 0$, we have a tangent line, but the slope is infinite. And so this function does not have a derivative at $x = 0$.

## Lesson Part 7

### The First Derivative Test: Determining Intervals of Increase and Decrease Algebraically

Let's examine why a vertical asymptote may divide intervals of increase from decrease of $f(x)$.

In our discussion of continuity, we saw that at a vertical asymptote $f(x)$ can approach the $+\infty$ (or $-\infty$) from both the left side and right side of the vertical asymptote, or $f(x)$ can approach $+\infty$ from one side and $-\infty$ from the other side.

The four possible cases are shown in the following diagrams.

![](../../../assets/cemc/calculus-and-vectors/65e2b30a-va_1.png)

In the first diagram, we see that $f(x)=\dfrac{1}{(x-2)^2}$ increases until $x=2$, where it meets a vertical asymptote, and then $f(x)$ decreases after this vertical asymptote. Also, $g(x)=-\dfrac{1}{(x-2)^2}$ decreases until $x=2$, and then after this vertical asymptote, it increases.

![](../../../assets/cemc/calculus-and-vectors/ad5eb30d-va_2.png)

In the second diagram, $h(x)=\dfrac{x-3}{x-2}$ increases for the entire domain, except when undefined at the vertical asymptote $x=2$. And $j(x)=\dfrac{x-1}{x-2}$ decreases for the entire domain, except when undefined at $x=2$.

We see that a vertical asymptote can define the intervals where a function is increasing or decreasing, i.e., $f'(x)$ may change sign at a vertical asymptote, or it may not.

Thus, when using the first derivative test, we proceed as follows:

<!-- -->

1.  Locate any discontinuities of $f$ (vertical asymptote, removable or jump discontinuity) and any end-points of the domain of $f$.
2.  Find any critical points (i.e., points $(c,f(c ))$ where $c$ is in the domain of $f$, and $f' (c )=0$ or $f' ( c)$ is undefined).
3.  Use these points to define intervals of $x$-values, and check the sign of $f'(x)$ within each interval to determine whether $f$ is increasing or decreasing.

It is helpful to use the table shown previously to summarize your information.

## Lesson Part 8

### Examples

#### Example 2

Find the intervals of increase and decrease for the function $f(x) = \dfrac{x^2-2x}{(x-1)^2}$.

In this case, I would like you to use an algebraic approach.

??? success "Solution"

    First, we find any discontinuities of $f(x)$.

    Since $x - 1$ appears in the denominator but not the numerator, we see that $f(x)$ has a vertical asymptote at $x=1$ but is continuous at every point in its domain $(x\neq 1)$.

    Next, we locate any critical points of $f(x)$.

    Taking the derivative gives

    $\begin{aligned} f'(x) &= \dfrac{(2x-2)[(x-1)^2]-(x^2-2x)[2(x-1)(1)]}{[(x-1)^2]^2} & \text{using quotient and chain rules} \\ &= \dfrac{2(x-1)^3-2x(x-2)(x-1)}{(x-1)^4} \\ &= \dfrac{2(x-1)[(x-1)^2-x(x-2)]}{(x-1)^4} & \text{common factors}\\ &= \dfrac{2(x^2-2x+1-x^2+2x)}{(x-1)^3} \\ &= \dfrac{2}{(x-1)^3} \end{aligned}$

    Since critical points to this curve may occur when $f'(x)=0$, solve for $x$ in the equation

    $$
    0 = \dfrac{2}{(x-1)^3}
    $$

    There are no values of $x$ that satisfy this equation.

    Thus, the only point where $f'(x)$ may change its sign is at the vertical asymptote $x=1$.

    Let's now complete the table for the first derivative test, noting that $(x-1)^3 \gt 0$ if $x \gt 1$ and $(x-1)^3 \lt 0$ if $x\lt 1$, so our intervals are when $x\lt 1$ and when $x \gt 1$.

    Substituting a value where $x\lt 1$ into the expression $f'(x)$, we see that $f'(x) \lt 0$, so $f(x)$ is decreasing. When we substitute a value of $x \gt 1$ into the expression for $f'(x)$, we see that $f'(x) \gt 0$, therefore $f(x)$ is increasing within this interval.

    So we get the following table for $f(x) = \dfrac{x^2-2x}{(x-1)^2}$:

    |   | $x\lt 1$ | $x \gt 1$ |
    | --- | --- | --- |
    | $f'(x)$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ |
    | $f(x)$ | Decreasing | Increasing |

    In summary, $f(x)$ is decreasing for $x\lt 1$, and $f(x)$ is increasing for $x\gt 1$.

### Check Your Understanding C

#### Question

The following is a graph of the **first derivative**, $f'(x)$, of a function $f(x)$. Using the graph, answer the following questions about $f(x)$.

![The graph of the first derivative, described in detail below](../../../assets/cemc/calculus-and-vectors/0fe6809c-q1.png)

**Image Description:** The function has endpoints at $(-9,3)$ and $(8,3)$. The function decreases after the point $(-9,3)$ until the point $(-7,0)$. After $(-7,0)$, the function moves in a smooth curve, increasing until $(-4,4)$, then decreasing until $(2,-3)$, then increasing until the endpoint.

<!-- -->

a.  List all critical points of $f(x)$ that lie in the interval $-9 \leq x \leq 5$.

b.  Which statement is true of $f(x)$ at $x=-4$?

    <!-- -->

    i.  $f(x)$ has a local maximum at $x=-4$.
    ii. $f(x)$ has a local minimum at $x=-4$.
    iii. $f(x)$ is increasing at $x=-4$.
    iv. $f(x)$ is decreasing at $x=-4$.

c.  Which statement is true of $f(x)$ at $x=-7$?

    <!-- -->

    i.  $f(x)$ has a local maximum at $x=-7$.
    ii. $f(x)$ has a local minimum at $x=-7$.
    iii. $f(x)$ is undefined at $x=-4$.
    iv. $f(x)$ has a horizontal tangent at $x=-4$.

??? success "Answer"

    <!-- -->

    a.  Critical points of $f(x)$ are $x=-7,-1,5$.

    b.  Which statement is true of $f(x)$ at $x=-4$?

        <!-- -->

        iii. $f(x)$ is increasing at $x=-4$.

    c.  Which statement is true of $f(x)$ at $x=-7$?

        <!-- -->

        iv. $f(x)$ has a horizontal tangent at $x=-4$.

    **Feedback**

    Recall the derivative function:

    ![The graph of the first derivative, described in detail below](../../../assets/cemc/calculus-and-vectors/0fe6809c-q1.png)

    **Image Description:** The function has endpoints at $(-9,3)$ and $(8,3)$. The function decreases after the point $(-9,3)$ until the point $(-7,0)$. After $(-7,0)$, the function moves in a smooth curve, increasing until $(-4,4)$, then decreasing until $(2,-3)$, then increasing until the endpoint.

    <!-- -->

    a.  The critical points of $f(x)$ occurs when the first derivative, $f'(x)$, equals zero or does not exist. From the graph, we see that $f'(x)$ is defined over the entire interval and so the critical points are $x=-7,-1,5$, where $f'(x)=0$.

    b.  If $f'(x)$ is positive at $x=a$, then $f(x)$ is *increasing* at $x=a$; if $f'(x)$ is negative at $x=a$, then $f(x)$ is *decreasing* at $x=a$.\
        If $f'(x)$ is zero, then $f(x)$ may have a local extreme at $x=a$. If $f'(x)$ is positive to the left of $x=a$ and negative to the right of $x=a$, then $f(x)$ has a local *maximum* at $x=a$. If $f'(x)$ is negative to the left of $x=a$ and positive to the right of $x=a$, then $f(x)$ has a local *minimum* at $x=a$.\
        Therefore, the statement highlighted in green is correct.

        <!-- -->

        i.  $f(x)$ has a local maximum at $x=-4$.
        ii. $f(x)$ has a local minimum at $x=-4$.
        iii. **$f(x)$ is increasing at $x=-4$.**
        iv. $f(x)$ is decreasing at $x=-4$.

    c.  Notice that $f'(x)$ is defined at $x=-7$. This means that $f(x)$ must also be defined at $x=-7$. (Since there is a cusp in the graph of $f'(x)$ at $x=-7$, this means $f''(x)$ is not defined at $x=-7$.)\
        Since $f'(x)$ is zero at $x=-7$, $f(x)$ has a critical point at $x=-7$. However, since $f'(x)$ does not change sign at $x=-7$, this critical point does not correspond to a local minimum or maximum.\
        Therefore, the statement highlighted in green is correct.

        <!-- -->

        i.  $f(x)$ has a local maximum at $x=-7$.
        ii. $f(x)$ has a local minimum at $x=-7$.
        iii. $f(x)$ is undefined at $x=-4$.
        iv. **$f(x)$ has a horizontal tangent at $x=-4$.**

## Lesson Part 9

### Examples

If you feel ready for more of a challenge, let's now consider the following problem.

#### Challenge Problem

Suppose that $f(x)$ and $g(x)$ are positive differentiable functions such that $f(x)$ has a local maximum and $g(x)$ has a local minimum at $x=c$. Prove that $h(x)=\dfrac{f(x)}{g(x)}$ has a local maximum at $x=c$.\
Note that since $f(x)$ and $g(x)$ are differentiable and $g(x)\gt 0$, $h(x)$ is differentiable.

??? success "Solution"

    Since we know that a local maximum or minimum value will occur when $h'(c )=0$ (provided $h'(x)$ changes sign at $x=c$), let's begin by differentiating $h(x) = \dfrac{f(x)}{g(x)}$ using the quotient rule.

    $\begin{aligned}h'(x)&=\dfrac{f'(x)g(x)-f(x)g'(x)}{[g(x)]^2}\end{aligned}$

    Substituting $x=c$ into the formula for the derivative gives

    $\begin{aligned}h'(c)&=\dfrac{f'(c)g(c)-f(c)g'(c)}{[g(c)]^2}\end{aligned}$

    Since we know that at $x=c$, $f(x)$ has a local maximum and $g(x)$ has a local minimum and $f'(x)$ and $g'(x)$ exist, then $f' (c )=0$ and $g'(c ) = 0$.

    Therefore, at $x=c$, the derivative formula becomes

    $\begin{aligned}h'(c)&=\dfrac{(0)g(c)-f(c)(0)}{[g(c)]^2}\\&=\dfrac{0}{[g(c)]^2}\\&=0\\\end{aligned}$

    Thus, a critical point exists on $h(x)$ at $x=c$.

    Now, let's determine if there exists a local maximum, local minimum, or neither at $x=c$.

    Using the fact that $f(x)$ has a local maximum at $x = c$, we know $f'(x)$ changes from positive to negative at $x=c$, while $g(x)$ has a local minimum at $x = c$, and so $g'(x)$ changes from negative to positive at $x = c$, we can deduce the change in $h'(x)$ as follows.

    When $x\lt c$, we know that $f'(x)$ is positive and $g'(x)$ is negative. Also, recall that $f(x)$ and $g(x)$ are always positive. So substituting a positive sign for $f'(x)$, a negative sign for $g'(x)$, and positive signs for both $f$ and $g$, we can calculate whether $h'(x)$ is positive or negative in the interval $x\lt c$.

    $$
    \begin{align*} h'(x) &= \dfrac{f'(x)g(x)-f(x)g'(x)}{[g(x)]^2} \\ &= \dfrac{(+)(+)-(+)(-)}{[(-)]^2} \\ &\gt 0\end{align*}
    $$

    Simplifying the signs in the numerator, we get a positive number minus a negative number, that is, a positive number plus a positive number. So the numerator must be positive. Since the denominator is also positive, we get that $h'(x)$ is positive when $x$ is just to the left of $c$, as shown:

    This gives us the following information for the interval $x\lt c$:

    |   | $x\lt c$ |
    | --- | --- |
    | $f'(x)$ | $f'(x)\gt 0$ |
    | $g'(x)$ | $g'(x) \lt 0$ |
    | $h'(x)$ | $h'(x) \gt 0$ |

    Now when $x$ is just to the right of $c$, we know that $f'(x)$ is negative and $g'(x)$ is positive. So here we substitute a negative sign for $f'(x)$, a positive sign for $g'(x)$, and of course positive signs for $f$ and $g$, and we get the following expression to calculate whether $h'(x)$ is positive or negative in the interval $x\gt c$:

    $\begin{aligned} h'(x) &= \dfrac{f'(x)g(x)-f(x)g'(x)}{[g(x)]^2} \\ &= \dfrac{(-)(+)-(+)(+)}{[(+)]^2} \end{aligned}$

    Again, once we simplify the signs, we will have that $h'(x)$ is a negative number divided by a positive number. So $h'(x)$ must be negative when $x$ is just to the right of $c$, as shown:

    $\begin{aligned} h'(x) &= \dfrac{f'(x)g(x)-f(x)g'(x)}{[g(x)]^2} \\ &= \dfrac{(-)(+)-(+)(+)}{[(+)]^2} \\ &\lt 0\end{aligned}$

    This gives us the following information for the interval $x\gt c$:

    |   | $x\gt c$ |
    | --- | --- |
    | $f'(x)$ | $f'(x)\lt 0$ |
    | $g'(x)$ | $g'(x) \gt 0$ |
    | $h'(x)$ | $h'(x) \lt 0$ |

    We can summarize the above information in the following table:

    |   | $x\lt c$ | $x\gt c$ |
    | --- | --- | --- |
    | $f'(x)$ | $f'(x)\gt 0$ | $f'(x)\lt 0$ |
    | $g'(x)$ | $g'(x) \lt 0$ | $g'(x) \gt 0$ |
    | $h'(x)$ | $h'(x) \gt 0$ | $h'(x) \lt 0$ |

    Putting these pieces together, we have $h'(x)$ is increasing when $x$ is to the left of $c$, and $h'(x)$ is decreasing when $x$ is to the right of $c$.

    |   | $x\lt c$ | $x\gt c$ |
    | --- | --- | --- |
    | $h'(x)$ | $\begin{aligned} h'(x) & \gt 0 \end{aligned}$ | $\begin{aligned} h'(x) & \lt 0 \end{aligned}$ |
    | $h(x)$ | Increasing | Decreasing |

    Since the function $h(x)$ is changing from increasing to decreasing as we move left to right along the curve, and since $h'(x)$ exists at $x=c$, then $h(x)$ must have a local maximum at $x=c$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 4: Check Your Understanding A | Question 02 |
| Lesson Part 5: Check Your Understanding B | Question 03 |
| Lesson Part 8: Check Your Understanding C | Question 01 |

## Review

### Question 01

The following is a graph of the **first derivative**, $f'(x)$, of a function $f(x)$. Using the graph, answer the following questions about $f(x)$.

![The graph of the first derivative, described in detail below](../../../assets/cemc/calculus-and-vectors/0fe6809c-q1.png)

**Image Description:** The function has endpoints at $(-9,3)$ and $(8,3)$. The function decreases after the point $(-9,3)$ until the point $(-7,0)$. After $(-7,0)$, the function moves in a smooth curve, increasing until $(-4,4)$, then decreasing until $(2,-3)$, then increasing until the endpoint.

<!-- -->

a.  List all critical points of $f(x)$ that lie in the interval $-9 \leq x \leq 5$.

b.  Which statement is true of $f(x)$ at $x=-4$?

    <!-- -->

    i.  $f(x)$ has a local maximum at $x=-4$.
    ii. $f(x)$ has a local minimum at $x=-4$.
    iii. $f(x)$ is increasing at $x=-4$.
    iv. $f(x)$ is decreasing at $x=-4$.

c.  Which statement is true of $f(x)$ at $x=-7$?

    <!-- -->

    i.  $f(x)$ has a local maximum at $x=-7$.
    ii. $f(x)$ has a local minimum at $x=-7$.
    iii. $f(x)$ is undefined at $x=-4$.
    iv. $f(x)$ has a horizontal tangent at $x=-4$.

??? success "Answer"

    <!-- -->

    a.  Critical points of $f(x)$ are $x=-7,-1,5$.

    b.  Which statement is true of $f(x)$ at $x=-4$?

        <!-- -->

        iii. $f(x)$ is increasing at $x=-4$.

    c.  Which statement is true of $f(x)$ at $x=-7$?

        <!-- -->

        iv. $f(x)$ has a horizontal tangent at $x=-4$.

    **Feedback**

    Recall the derivative function:

    ![The graph of the first derivative, described in detail below](../../../assets/cemc/calculus-and-vectors/0fe6809c-q1.png)

    **Image Description:** The function has endpoints at $(-9,3)$ and $(8,3)$. The function decreases after the point $(-9,3)$ until the point $(-7,0)$. After $(-7,0)$, the function moves in a smooth curve, increasing until $(-4,4)$, then decreasing until $(2,-3)$, then increasing until the endpoint.

    <!-- -->

    a.  The critical points of $f(x)$ occurs when the first derivative, $f'(x)$, equals zero or does not exist. From the graph, we see that $f'(x)$ is defined over the entire interval and so the critical points are $x=-7,-1,5$, where $f'(x)=0$.

    b.  If $f'(x)$ is positive at $x=a$, then $f(x)$ is *increasing* at $x=a$; if $f'(x)$ is negative at $x=a$, then $f(x)$ is *decreasing* at $x=a$.\
        If $f'(x)$ is zero, then $f(x)$ may have a local extreme at $x=a$. If $f'(x)$ is positive to the left of $x=a$ and negative to the right of $x=a$, then $f(x)$ has a local *maximum* at $x=a$. If $f'(x)$ is negative to the left of $x=a$ and positive to the right of $x=a$, then $f(x)$ has a local *minimum* at $x=a$.\
        Therefore, the statement highlighted in green is correct.

        <!-- -->

        i.  $f(x)$ has a local maximum at $x=-4$.
        ii. $f(x)$ has a local minimum at $x=-4$.
        iii. **$f(x)$ is increasing at $x=-4$.**
        iv. $f(x)$ is decreasing at $x=-4$.

    c.  Notice that $f'(x)$ is defined at $x=-7$. This means that $f(x)$ must also be defined at $x=-7$. (Since there is a cusp in the graph of $f'(x)$ at $x=-7$, this means $f''(x)$ is not defined at $x=-7$.)\
        Since $f'(x)$ is zero at $x=-7$, $f(x)$ has a critical point at $x=-7$. However, since $f'(x)$ does not change sign at $x=-7$, this critical point does not correspond to a local minimum or maximum.\
        Therefore, the statement highlighted in green is correct.

        <!-- -->

        i.  $f(x)$ has a local maximum at $x=-7$.
        ii. $f(x)$ has a local minimum at $x=-7$.
        iii. $f(x)$ is undefined at $x=-4$.
        iv. **$f(x)$ has a horizontal tangent at $x=-4$.**

### Question 02—Version 1

Given the graph of the function $f$, answer the questions appearing below.

![The function, described in detail below.](../../../assets/cemc/calculus-and-vectors/30196363-q2v1.png)

**Image Description:** The function has endpoints at approximately $(-7, -6)$ and $(6, 7)$. Between endpoints, it follows a general positive cubic shape with turning points at approximately $(-2, 4)$ and $(4, -2)$.

<!-- -->

a.  At which point(s) in the interval shown is $f'(x)=0$?

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    i.  $-7 \lt x \lt -2$
    ii. $-2 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 6$
    v.  $f(x)$ is never increasing.

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    i.  $-7 \lt x \lt -2$
    ii. $-2 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 6$
    v.  $f(x)$ is never decreasing.

#### Answer—Version 1

<!-- -->

a.  $f'(x)=0$ when $x=-2,4$.

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    iv. $4 \lt x \lt 6$

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    iii. $0 \lt x \lt 4$

#### Feedback—Version 1

From the graph, we see that $f(x)$ has horizontal tangents at $x=-2,4$. Therefore, $f'(x)=0$ when $x=-2,4$.

Since the slope of the tangent line to $f(x)$ is positive on $-7 \lt x \lt -2$, $4 \lt x \lt 6$, it is increasing on those intervals, as well.

Since the slope of the tangent line to $f(x)$ is negative on $-2 \lt x \lt 0$, $0 \lt x \lt 4$, it is decreasing on those intervals, as well.

### Question 02—Version 2

Given the graph of the function $f$, answer the questions appearing below.

[:material-image-outline: Figure: The graph of the function, described in detail below. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Gr12CaAn000/Public_Html/CurveSketchingAndTheFirstDerivative/images/q2v2.png){ .figure-link }

**Image Description:** There is a vertical asymptote at $x=-4$. To the left of the asymptote, the function follows an increasing exponential curve. To the right of the asymptote, the function has a negative cubic shape, with an inflection point around the origin, until approximately $(4, -8)$. At this point, there is a cusp where the function then begins increasing in a positive cubic shape, with an inflection point around $(8,0)$.

<!-- -->

a.  At which point(s) in the interval shown is $f'(x)=0$?

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    i.  $-10 \lt x \lt -4$
    ii. $-4 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 10$
    v.  $f(x)$ is never increasing.

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    i.  $-10 \lt x \lt -4$
    ii. $-4 \lt x \lt 0$
    iii. $0 \lt x \lt 4$
    iv. $4 \lt x \lt 10$
    v.  $f(x)$ is never decreasing.

#### Answer—Version 2

<!-- -->

a.  $f'(x)=0$ DNE.

b.  On which interval(s) is $f$ increasing?

    <!-- -->

    iv. $4 \lt x \lt 10$

c.  On which interval(s) is $f$ decreasing?

    <!-- -->

    iii. $0 \lt x \lt 4$

#### Feedback—Version 2

From the graph, we see that $f(x)$ has no horizontal tangents, so there are no points where $f'(x)=0$.

Since the slope of the tangent line to $f(x)$ is positive on $-10 \lt x \lt -4$, $4 \lt x \lt 10$, it is increasing on those intervals, as well.

Since the slope of the tangent line to $f(x)$ is negative on $-4 \lt x \lt 0$, $0 \lt x \lt 4$, it is decreasing on those intervals, as well.

### Question 03

Suppose that $f(x)$ is a differentiable function with first derivative

$f^{\prime}(x)=-5(x-6)(x+8)(x+2)$

<!-- -->

a.  List all critical points of $f(x)$.

b.  On which interval(s) is $f(x)$ increasing?

    <!-- -->

    i.  $-8 \lt x \lt -2$ and $x \gt 6$.
    ii. $x \lt -8$ and $-2 \lt x \lt 6$.
    iii. $x \lt -6$ and $2 \lt x \lt 8$.
    iv. $-6 \lt x \lt 2$ and $x \gt 8$.
    v.  $f(x)$ is never increasing.

??? success "Answer"

    <!-- -->

    a.  Critical points of $f(x)$ are $x = -8,-2,6$.

    b.  On which interval(s) is $f(x)$ increasing?

        <!-- -->

        ii. $x \lt -8$ and $-2 \lt x \lt 6$.

    **Feedback**

    <!-- -->

    a.  Since $f'(x)$ is defined for all $x$, the critical points of $f(x)$ occur when the first derivative equals zero. Since $f^{\prime}(x)=-5(x-6)(x+8)(x+2)$ is in factored form, we find that $f'(x)=0$ when $x=-8$, $x=-2$, and $x=6$. Therefore the critical points of $f(x)$ are at $x=-8$, $x=-2$, and $x=6$.

    b.  The function $f(x)$ is increasing when its first derivative, $f'(x)$ is positive. The following table summarizes the information about the sign of $f'(x)$ on each interval determined by the critical points in a.:

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        |   | $x \lt -8$ | $-8 \lt x \lt -2$ | $-2 \lt x \lt 6$ | $x \gt 6$ |
        | $f'(x)$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ |
        | $f(x)$ | increasing | decreasing | increasing | decreasing |

        We conclude that $f(x)$ is increasing on the intervals $x \lt -8$ and $-2 \lt x \lt 6$.

## Exercises

1.  Given the graph of $y = f(x)$, state the intervals on which $f(x)$ is increasing and the intervals on which $f(x)$ is decreasing.

    <!-- -->

    a.  ![Graph of quartic opening down with turning points at x=-2,-1,0](../../../assets/cemc/calculus-and-vectors/d5391424-exercise1a.png)
    b.  ![Graph of cubic with negative leading coefficient with triple root at x=1](../../../assets/cemc/calculus-and-vectors/b5e67df0-exercise1b.png)
    c.  ![Graph of -1/(x + 1)](../../../assets/cemc/calculus-and-vectors/117d6499-exercise1c.png)
    d.  ![Piecewise function; parabola opening down with vertex at x=-0.5 for x less than 1.5; linear with negative slope elsewhere](../../../assets/cemc/calculus-and-vectors/deab0dad-exercise1d.png)

2.  For each of the following, find all values of $x$ for which $f'(x) = 0$.

    <!-- -->

    a.  $f(x) = \tfrac{3}{2}x^2 - 2x$
    b.  $f(x) = x^3 + 3x^2 - 9x + 2$
    c.  $f(x) = (x^2 - 3)(x + 4)$
    d.  $f(x) = \dfrac{x^2 - 1}{\sqrt{x - 1}}$

3.  Suppose that $g'(x) = x^2 - x - 6$. Find the interval(s) where $g(x)$ is increasing, and where $g(x)$ is decreasing.

4.  Find the interval(s) where $f(x) = -x^3 + 18x^2 - 105x + 4$ is increasing.

5.  Use graphing technology to graph the function $f(x) = x^3 - 3x + 1$. Use the graph to determine the intervals of increase and decrease of $f(x)$. Verify your answer using algebraic methods.

6.  Let $f(x) = \dfrac{x + 4}{x + 7}$. Find the intervals over which the function is increasing and decreasing.

7.  Find the intervals on which the function $f(t) = t^4 - 10t^2 + 9$ is decreasing.

8.  <!-- -->

    a.  Find the largest value of $A$ such that the function $g(s) = s^3 - 3s^2 - 24s + 1$ is increasing on the interval $(-5, A)$.
    b.  Find the largest value of $A$ such that $h(s) = \dfrac{1}{(s - 9)^4}$ is increasing for all $s$ in the interval $(-\infty, A)$.

9.  Suppose $\dfrac{du}{dx} = (x^2 + 1)(x - 3)(x - 1)(x + 5)$. Find all intervals where $u(x)$ is increasing.

10. Find the intervals on which the function $f(x) = (x^2 - 9)^{\frac{2}{3}}$ is increasing and the intervals on which it is decreasing.

11. Sketch a graph of a differentiable function $f(x)$ that has the following properties:

    <!-- -->

    -   $f'(-2) = f'(3) = 0$
    -   $f'(x) \gt 0$ for $-2 \lt x \lt 3$ and $x \gt 3$
    -   $f'(x) \lt 0$ for $x \lt -2$
    -   The points $(-2, -1)$ and $(3, 2)$ lie on the graph of $f$

12. Find an equation of a cubic polynomial $g(x)$ (degree $3$) that is increasing on the intervals $( -\infty, -1 )$ and $( 2, \infty )$, decreasing on the interval $( -1, 2 )$, and satisfies $g(-1) = 13$ and $g(2) = -14$. Verify your answer using graphing technology.

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            -   $f(x)$ is increasing on $(-\infty, -2)$ and $(-1, 0)$
            -   $f(x)$ is decreasing $(-2, -1)$ and $(0, \infty)$

        b.  <!-- -->

            -   $f(x)$ is decreasing on $(-\infty, 1)$
            -   $f(x)$ is decreasing $(1, \infty)$

        c.  <!-- -->

            -   $f(x)$ is increasing on $(-\infty, -1)$ and $(-1, \infty)$

        d.  <!-- -->

            -   $f(x)$ is increasing on $(-\infty, -\frac{1}{2})$
            -   $f(x)$ is decreasing $(-\frac{1}{2}, \infty)$

    2.  <!-- -->

        a.  $x = \frac{2}{3}$
        b.  $x = -3, 1$
        c.  $x = -3, \frac{1}{3}$
        d.  $x = \frac{1}{3}$

    3.  Increasing on $(-\infty, -2), (3, \infty)$; decreasing on $(-2, 3)$

    4.  $(5,7)$

    5.  Increasing on $(-\infty, -1), (1, \infty)$; decreasing on $(-1, 1)$.\
        ![Graph of cubic with characteristics described in answer](../../../assets/cemc/calculus-and-vectors/623a3dd4-answer5.png)

    6.  Increasing on $(-\infty, -7), (-7, \infty)$; does not decrease

    7.  Decreasing on $(-\infty, -\sqrt{5}), (0, \sqrt{5})$

    8.  <!-- -->

        a.  $A = -2$
        b.  $A = 9$

    9.  Increasing on $(-5, 1), (3, \infty)$

    10. Increasing on $(-3, 0), (3, \infty)$; decreasing on $(-\infty, -3), (0, 3)$

    11. Answers may vary. One possible graph is\
        ![Quartic opening up with turning points at (-2, 1), (3, 2), zero at x=-3, 1/2](../../../assets/cemc/calculus-and-vectors/8cfd9973-answer11.png)

    12. $g(x) = 2x^3 - 3x^2 - 12x + 6$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $f'(x) = \frac{3}{2}(2x) - 2 = 3x - 2$.\
            Solving $0 = f'(x) = 3x - 2$ gives $x = \frac{2}{3}$.\
            Therefore, $f(x) = 0$ for $x = \frac{2}{3}$.

        b.  $f'(x) = 3x^2 + 3(2x) - 9 = 3x^2 + 6x - 9$.\
            Solving $0 = f'(x) = 3x^2 + 6x - 9 = 3(x + 3)(x - 1)$ gives $x = -3, 1$.\
            Therefore, $f(x) = 0$ for $x = -3, 1$.

        c.  $f(x) = (x^2 - 3)(x + 4) = x^3 + 4x^2 - 3x - 12$, so $f'(x) = 3x^2 + 8x - 3$.\
            Solving $0 = f'(x) = 3x^2 + 8x - 3 = (3x - 1)(x + 3)$ gives $x = -3, \frac{1}{3}$.\
            Therefore, $f(x) = 0$ for $x = -3, \frac{1}{3}$.

        d.  &nbsp;

            $$
            \begin{align*} f'(x) &= \dfrac{\dfrac{d}{dx}\Big(x^2 - 1\Big) \left( \sqrt{x - 1} \right) - (x^2 - 1) \dfrac{d}{dx}\Big( \sqrt{x-1} \Big)}{\left (\sqrt{x-1}\right)^2} \\ &= \dfrac{2x\sqrt{x-1} - (x^2 - 1) \left( \dfrac{1}{2\sqrt{x-1}} \right)}{x - 1} \\ &= \dfrac{2x\sqrt{x - 1} - \dfrac{x^2 - 1}{2\sqrt{x - 1}}}{x - 1} \\ &= \dfrac{\dfrac{4x(x - 1)}{2\sqrt{x - 1}} - \dfrac{x^2 - 1}{2\sqrt{x - 1}}}{x - 1} \\ &= \dfrac{ \dfrac{3x^2 - 4x + 1}{2\sqrt{x - 1}} }{x - 1} \\ &= \dfrac{ \dfrac{(3x - 1)(x - 1)}{2\sqrt{x - 1}} }{x - 1} \\ &= \dfrac{(3x - 1)}{2\sqrt{x - 1}} \\ \end{align*}
            $$

            Setting $f'(x) = 0, x \neq 1$ gives $3x - 1 = 0$ and hence $x = \frac{1}{3}$. Therefore, $f'(x) = 0$ for $x = \frac{1}{3}$.

    3.  There is no solution provided for this question.

    4.  Solving for possible turning points,

        $$
        \begin{align*} f'(x) &= -3x^2 + 36x - 105 \\ &= -3(x^2 - 12x + 35) \\ &= -3(x - 7)(x - 5) \end{align*}
        $$

        Therefore, $f'(x) = 0$ when $x = 5$ or $x = 7$.

        Next, set up an interval table to determine the intervals of increase/decrease. Since $f'(0) = -105, f'(6) = 3$, and $f'(10) = -45$, we have the following:

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $x \lt 5$ | $5 \lt x \lt 7$ | $x \gt 7$ |
        | $f'(x)$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ |
        | $f(x)$ | decreasing | increasing | decreasing |

        Therefore, $f(x)$ is increasing on $(5,7)$.

    5.  There is no solution provided for this question.

    6.  Note that $f(x)$ has a vertical asymptote at $x = -7$. We have

        $$
        f'(x) = \dfrac{(x + 7)(1) - (x + 4)(1)}{(x + 7)^2} = \dfrac{3}{(x + 7)^2}
        $$

        and so $f'(x) \neq 0$ for all $x$. However, $f'(x)$ does not exist for $x = -7$, so we set up a table to determine the values of $f'(x)$ on either side of $x = -7$.

        |   |   |   |
        | --- | --- | --- |
        |   | $x \lt -7$ | $x \gt -7$ |
        | $f'(x)$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ |
        | $f(x)$ | increasing | increasing |

        Therefore, $f(x)$ is increasing on $(-\infty, -7)$ and $-7, \infty$, and is never decreasing.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Taking the derivative, $g'(s) = 3s^2 - 6s - 24 = 3(s^2 - 2s - 8) = 3(s - 4)(s + 2)$.\
            Setting this equal to $0$, we see that $g'(s) = 0$ when $x = -2$ or $s = 4$.\
            Construct a table to determine the intervals of increase and decrease; since $g'(-3) = 7, g'(0) = -8$, and $g'(5) = 7$,

            |   |   |   |   |
            | --- | --- | --- | --- |
            |   | $s \lt -2$ | $-2 \lt s \lt 4$ | $s \gt 4$ |
            | $g'(s)$ | $g'(s) \gt 0$ | $g'(s) \lt 0$ | $g'(s) \gt 0$ |
            | $g(s)$ | increasing | decreasing | increasing |

            Therefore, the largest value of $A$ is $-2$.

        b.  Note that $h(s)$ has a vertical asymptote at $s = 9$.

            Taking the derivative, $h'(s) = \dfrac{-4}{(s - 9)^5}$, so $h'(s) \neq 0$ for all $x$. However, $h'(s)$ does not exist for $s = 9$, so we set up an interval table to determine the sign of $h'(s)$ on either side of $s = 9$.

            |   |   |   |
            | --- | --- | --- |
            |   | $s \lt 9$ | $s \gt 9$ |
            | $h'(s)$ | $h'(s) \gt 0$ | $h'(s) \lt 0$ |
            | $h(s)$ | increasing | decreasing |

            Therefore, $A = 9$ since $h(s)$ is increasing on $(-\infty, 9)$.

    9.  There is no solution provided for this question.

    10. The derivative is $f'(x) = \frac{2}{3} \left( x^2 - 9 \right)^{-\frac{1}{3}} (2x) = \dfrac{4x}{3(x^2 - 9)^{\frac{1}{3}}}$. Thus $f'(x) = 0$ when $4x = 0$, or $x = 0$. $f'(x)$ does not exist when $x^2 - 9 = 0$, or when $x = \pm 3$.

        Using the critical points, $x = 0, \pm 3$, we determine the intervals of increase and decrease.

        If $x \lt -3$, then $4x \lt 0$ and $3(x^2 - 9)^{\frac{1}{3}} \gt 0$ and so $f'(x) \lt 0$.

        If $-3 \lt x \lt 0$, then $4x \lt 0$ and $3(x^2 - 9)^{\frac{1}{3}} \lt 0$ and so $f'(x) \gt 0$.

        If $0 \lt x \lt 3$, then $4x \gt 0$ and $3(x^2 - 9)^{\frac{1}{3}} \lt 0$ and so $f'(x) \lt 0$.

        If $x \gt 3$, then $4x \gt 0$ and $3(x^2 - 9)^{\frac{1}{3}} \gt 0$ and so $f'(x) \gt 0$.

        Summarizing this data in the following table,

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        |   | $x \lt -3$ | $-3 \lt x \lt 0$ | $0 \lt x \lt 3$ | $x \gt 3$ |
        | $f'(x)$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ | $f'(x) \lt 0$ | $f'(x) \gt 0$ |
        | $f(x)$ | decreasing | increasing | decreasing | increasing |

        Therefore, $f(x)$ is increasing on $(-3, 0)$ and $(3, \infty)$ and $f(x)$ is decreasing on $(-\infty, -3)$ and $(0, 3)$.

    11. There is no solution provided for this question.

    12. The equation of a cubic polynomial is required, so $g(x) = ax^{3} + bx^{2} + cx + d$ for some real numbers $a,b,c$ and $d$. The derivative of $g$ is thus $g'(x) = 3a x^{2} + 2bx + c$. It follows from the intervals of increase and decrease of $g$ that $g$ has turning points at $x=-1$ and $x=2$. Since $g$ is a polynomial, the derivative exists at all numbers $x$ and so the turning points must correspond to local extremes, with $g'(-1) = g'(2) = 0$.

        By the factor theorem,

        $$
        g'(x) = 3a x^{2} + 2bx + c = A(x+1)(x-2)
        $$

        for some real number $A$. Expanding the right hand side gives

        $$
        3a x^{2} + 2bx + c = A(x^{2} - x - 2) = Ax^{2} - Ax - 2A
        $$

        and thus

        $$
        \begin{align*} 3a &= A \\ 2b &= -A \\ c &= -2A \end{align*}
        $$

        Since $g(-1) = 13$,

        $$
        -a + b -c + d = 13 \tag{1}
        $$

        and since $g(2) = -14$,

        $$
        8a + 4b + 2c + d = -14 \tag{2}
        $$

        Substituting $a = \frac{A}{3}, b = -\frac{A}{2}$, and $c = -2A$ into equations $(1)$ and $(2)$ gives

        $$
        -\frac{A}{3} + \left(-\frac{A}{2}\right) - (-2A) + d = \frac{7}{6}A + d =13
        $$

        and

        $$
        8\left(\frac{A}{3}\right) + 4\left(-\frac{A}{2}\right) + 2(-2A) + d =-\frac{10}{3}A + d = -14
        $$

        Multiplying the first equation by $6$ and the second equation by $3$ give

        $$
        7A + 6d = 78
        $$

        and

        $$
        -10A + 3d = -42
        $$

        Subtracting twice the second equation from the first equation gives $27A = 162$ or $A = 6$. Substituting $A=6$ back into the first equation gives $d = 6$.

        Therefore, $a = 2, b= -3, c = -12$, and $d = 6$, and so $g(x) = 2x^{3} - 3x^{2} - 12x+6$.

        We can verify this equation works by using graphing technology to graph $y = 2x^{3} - 3x^{2} - 12x+6$: ![Graph of g(x) as solved in the solution](../../../assets/cemc/calculus-and-vectors/c5739f13-solution12.png)
