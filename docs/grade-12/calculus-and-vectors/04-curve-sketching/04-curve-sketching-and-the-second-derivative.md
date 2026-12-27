---
title: "Curve Sketching and the Second Derivative"
source: "https://courseware.cemc.uwaterloo.ca/11/22/assignments/168"
course: "Calculus and Vectors"
---

# Curve Sketching and the Second Derivative

## Lesson Part 1

### Intervals of Concavity

In the previous module, we examined the graph of $y= f(x)=x^3$ and saw that this function is increasing throughout its domain.

Although the graph is increasing for $x\lt 0$ and for $x\gt 0$ we notice that the shape of the curve is very different within these two intervals.

Once again, let's examine the slope of the tangent at points along the curve.

When $x \gt 0$, the curve lies above the tangent line, bending upwards.

Mathematicians use the term concave upward to describe this property.

![](../../../assets/cemc/calculus-and-vectors/f702452c-concavity_1.png)

However, when $x \lt 0$, the curve lies below the tangent line, bending downwards.

Mathematicians use the term concave downward to describe this property.

![](../../../assets/cemc/calculus-and-vectors/ed22d3d6-concavity_2.png)

A point where an unbroken curve changes from concave upward to concave downward or vice versa is called a point of inflection.

![](../../../assets/cemc/calculus-and-vectors/fc897608-concavity_3.png)

As the point of tangency moves from left to right along the curve, we notice that the slope of the tangent line decreases as $x$ approaches $0$ from the left, whereas the slope of the tangent line increases as the point moves right from $x=0$.

![](../../../assets/cemc/calculus-and-vectors/1bcdd545-concavity_4.gif)

Since we see that the slope of the tangent changes along the curve, let's examine the rate of change of the slope of the tangent by examining the graph of $f'(x)$.

The first derivative of $f(x)=x^3$ is $f'(x)=3x^2$.

Let's examine the behaviour of the first derivative curve to see the connection to the intervals of concavity.

Consider a tangent line drawn at any point on the graph of the first derivative curve $y=f'(x)=3x^2$.

As the point of tangency moves from left to right along the first derivative curve, we notice that the slope of the tangent line is negative but continually decreases in steepness (i.e., becomes less negative) as $x$ approaches $0$ from the left.

As the point of tangency moves right of $x=0$, the slope of the tangent line becomes positive and increases in steepness.

![y equals 3 cubed is graphed along with it's derivative function. A tangent is shown for points on the derivative.](../../../assets/cemc/calculus-and-vectors/1406017e-concavitywithderivative.gif)

The second derivative calculates the rate of change of the slope of the tangent to the first derivative curve.

Therefore, for $\textcolor{NavyBlue}{x\gt 0}$ we have $f''(x)=6x\gt 0$, so the graph of $f(x)$ is concave upward. For $\textcolor{Mulberry}{x\lt 0}$, we have $f''(x)=6x\lt 0$, so the graph of $f(x)$ is concave downward.

### Definitions

Suppose a function, $f$, is twice differentiable (i.e., we can find its second derivative) on the interval $a\lt x\lt b$.

A graph, $y=f(x)$, is concave upward on the interval $a\lt x\lt b$ if $f''(x)\gt 0$ (i.e., positive) for $a\lt x\lt b$. Graphically, the curve $y=f(x)$ lies above the tangent line at each point in the interval $a\lt x\lt b$.

A graph, $y=f(x)$, is concave downward on the interval $a\lt x\lt b$ if $f''(x)\lt 0$ (i.e., negative) for $a\lt x\lt b$. Graphically, the curve $y=f(x)$ lies below the tangent line at each point in the interval $a\lt x\lt b$.

Assuming that the function is continuous (i.e., the graph of the function is unbroken), a point of inflection separates an interval where the curve is concave upward from an interval where the curve is concave downward.

If $f''$ exists at a point, $x=c$, where the concavity changes, then $f''(c)=0$. If $f''(c)$ exists, then $f'(c)$ must also exist.

Therefore, a tangent line will exist at the point of inflection.

The curve $y=f(x)$ will cross the tangent line at this point of inflection.

**Note:**

Not all values of $x$ having $f''(x)=0$ will be points of inflection. Once we find values of $x$ having $f''(x)=0$, we must then check if $f''(x)$ changes its sign at that value of $x$ to determine the existence of a point of inflection.

We must also check this for any points where $f'(x)$ or $f''(x)$ is undefined, since they may also separate intervals of concavity. Again, we check these points by examining if $f''(x)$ changes its sign at that value of $x$.

### Check Your Understanding A

#### Question

Using the given graph of a curve $y=f(x)$, determine whether each of the derivatives given below are positive, negative or zero at the indicated point.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/b9b18d2a-q01.png)

**Image Description:** A positive cubic function which passes through the $x$-axis at approximately $x = -5$, $x = -2$, and $x = 0$. Turning points occur at the points $(-4, 2)$ and $(-1, -2)$.

<!-- -->

a.  $\dfrac{d y}{d x}$ at $x=0$
b.  $\dfrac{d^2 y}{d x^2}$ at $x=0$
c.  $\dfrac{d y}{d x}$ at $x=-4$
d.  $\dfrac{d^2 y}{d x^2}$ at $x=-4$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{d y}{d x}$ at $x=0$ is positive.
    b.  $\dfrac{d^2 y}{d x^2}$ at $x=0$ is positive.
    c.  $\dfrac{d y}{d x}$ at $x=-4$ is zero.
    d.  $\dfrac{d^2 y}{d x^2}$ at $x=-4$ is negative.

    **Feedback**

    If the slope of the curve $y=f(x)$ is positive at $x=a$, then $\dfrac{d y}{d x}$ is positive; if the slope of the curve is negative at $x=a$, then $\dfrac{d y}{d x}$ is negative; and if the curve has a horizontal tangent at $x=a$, then $\dfrac{d y}{d x}$ is zero.

    If the curve is concave upward at $x=a$, then $\dfrac{d^2 y}{d x^2}$ is positive; if the curve is concave downward at $x=a$, then $\dfrac{d^2 y}{d x^2}$ is negative.

## Lesson Part 2

### Examples

The following three examples illustrate why we must check if $f''(x)$ changes sign at a point $x=c$ where $f'(c)$ or $f''(c)$ does not exist, since this point may be a point where the concavity changes.

#### Example 1

Consider $f(x)=\sqrt[3]{x}$ for which $f'(x)=\dfrac{1}{3x^{\frac{2}{3}}}$.

At $x=0$, $f'(x)$ does not exist, since we would have division by $0$. Therefore, $f''(x)$ cannot exist for $x=0$ either.

However, when we look at the graph of $f(x)=\sqrt[3]{x}$, we see that, at $x=0$, there exists a point of inflection.

![](../../../assets/cemc/calculus-and-vectors/846acf91-ex1.png)

On the left side of the graph, we see that this curve is concave upwards. The right side of this graph is concave downwards. And the point where we change from concave upwards to downwards is at $x=0$.

#### Example 2

Here is another case to consider. Let's look at the graph of $f(x)=x^{\frac{4}{3}}$. The first derivative of this function is $f'(x)=\dfrac{4}{3}x^{\frac{1}{3}}$ and $f''(x)=\dfrac{4}{9x^{\frac{2}{3}}}$.

![](../../../assets/cemc/calculus-and-vectors/06db4d86-ex2.png)

In this case, $f''(0)$ does not exist since if we were to substitute $x=0$ into this expression, again we would have division by $0$. So we cannot find the value of $f''(0)$.

However, when we do graph $f(x)=x^{\frac{4}{3}}$, we see that the graph on the left side of $x = 0$ is concave upwards. And we see that the graph on the right side of $x = 0$ is also concave upwards. In this case, the second derivative does not exist at $x = 0$, and at $x = 0$ there is no point of inflection. This is unlike the last example that we saw.

#### Example 3

Finally, let's consider one more graph. Examine the graph of $f(x)=x^{\frac{5}{3}}$ for which $f'(x)=\dfrac{5}{3}x^{\frac{2}{3}}$ and $f''(x)=\dfrac{10}{9x^{\frac{1}{3}}}$.

![](../../../assets/cemc/calculus-and-vectors/0f889d87-ex3.png)

Again, in this case, $f''(0)$ does not exist, since we would have division by $0$ in the expression.

But by inspecting the graph, we see that at $x = 0$ there is a point of inflection. The left side of this graph is concave downwards. The right side of this graph is concave upwards. And the graph changes from concave downwards to concave upwards at the point $x = 0$.

### Check Your Understanding B

#### Question—Version 1

Use the given graph of $f(x)$ to answer the following questions.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/e4f8039d-q02.png)

**Image Description:** A positive cubic function. It increases until approximately the point $(-8, 10)$. It then decreases until approximately $(0, 5)$ and then increases thereafter. It is around $x = -4$ that the inflection changes.

<!-- -->

1.  Consider the intervals below. Identify whether the graph of $f(x)$ is concave up, concave down, or neither over the **ENTIRE** interval.

    <!-- -->

    a.  $x \lt -4$
    b.  $-8 \lt x \lt 0$
    c.  $-4 \lt x \lt 6$
    d.  $x \gt 6$

2.  State the $x$-coordinate of each point of inflection of $f(x)$.

#### Answer—Version 1

<!-- -->

1.  <!-- -->

    a.  $x \lt -4$ is concave down.
    b.  $-8 \lt x \lt 0$ is neither.
    c.  $-4 \lt x \lt 6$ is concave up.
    d.  $x \gt 6$ is concave up.

2.  Point(s) of inflection: $x=-4$

#### Feedback—Version 1

A point of inflection occurs when $f(x)$ is continuous and the concavity of $f(x)$ changes. From the graph, we estimate that $f(x)$ has a point of inflection at $x=-4$, where the graph of $f(x)$ changes concavity.

#### Question—Version 2

Use the given graph of $f(x)$ to answer the following questions.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/24c3b89b-q02-v2.png)

**Image Description:** The function follows a parabolic curve until approximately $(-2, -4)$. Then it decreases and follows a negative cubic curve. It begins to increase around the point $(0, -5)$ and then decreases again around $(6, -3)$. It is around $x = 3$ that the inflection changes.

<!-- -->

1.  Consider the intervals below. Identify whether the graph of $f(x)$ is concave up, concave down, or neither over the **ENTIRE** interval.

    <!-- -->

    a.  $x \lt -2$
    b.  $-2 \lt x \lt 3$
    c.  $0 \lt x \lt 6$
    d.  $x \gt 3$

2.  State the $x$-coordinate of each point of inflection of $f(x)$.

#### Answer—Version 2

<!-- -->

1.  <!-- -->

    a.  $x \lt -2$ is concave up.
    b.  $-2 \lt x \lt 3$ is up.
    c.  $0 \lt x \lt 6$ is neither.
    d.  $x \gt 3$ is concave down.

2.  Point(s) of inflection: $x=3$

#### Feedback—Version 2

A point of inflection occurs when $f(x)$ is continuous and the concavity of $f(x)$ changes. From the graph, we estimate that $f(x)$ has a point of inflection at $x=3$, where the graph of $f(x)$ changes concavity.

Notice that $f(x)$ is continuous at $x=-2$ but that $f(x)$ does not change concavity at $x=-2$. Therefore, $x=-2$ but that $f(x)$ does not change concavity at $x=-2$. Therefore, $x=-2$ is not a point of inflection.

### Polynomial Functions

Polynomial functions can have multiple intervals of different concavity.

Consider the following fifth degree polynomial function.

![](../../../assets/cemc/calculus-and-vectors/44638a1d-polynomial.png)

This polynomial is concave upward within two intervals and concave downward within two intervals. And these intervals are separated by three points of inflection.

I now recommend that you try the investigation attached to this module. And then we will continue our discussion on points of inflection in concavity.

## Investigation

See the investigation in the side navigation.

## Lesson Part 3

### Points of Inflection and Concavity

So now that you are familiar with identifying intervals of concavity and identifying possible points of inflection, let's make some definitions.

A point, $(c,f(c))$, is a point of inflection if $f$ is continuous at $x=c$ and $f''(x)$ changes sign at $x=c$.

From our investigation, we see that points of inflection may be points where $f''(x)=0$ or $f''(x)$ does not exist. But of course, in order for these points to be points of inflection, we must make sure that $f''(x)$ changes sign at that value of $x$.

Points of inflection may also be critical points where $f'(x)$ does not exist.

The big idea here is that points of inflection separate intervals where the curve is concave upward from intervals where the curve is concave downward, or vice versa.

#### Test for Concavity

We now need a test for concavity. This test allows us to algebraically find the intervals of concavity for a function.

**If** a function, $f$, is twice differentiable (meaning that we can find the first derivative and second derivative) on an interval, $I$, **then**

<!-- -->

-   the graph of $f$ is concave upward on $I$ if $f''(x)\gt 0$ for all $x$ in $I$, and
-   the graph of $f$ is concave downward on $I$ if $f''(x)\lt 0$ for all $x$ in $I$.

Let's now use this test for concavity to answer the following example.

### Examples

#### Example 4

Without the aid of graphing technology, find where the function $f(x)=x^4-4x^3-48x^2$ is concave upward and where it is concave downward.

??? success "Solution"

    Since $f(x)$ is differentiable to any order throughout its domain, as this is a polynomial function, only points of inflection where $f''(x)=0$ will separate the intervals of concavity.

    So, we begin by finding all values of $x$ that have $f''(x)=0$.

    Differentiating $f(x)$, we have

    $$
    f'(x)=4x^3-12x^2-96x
    $$

    To find the points of inflection, we need to differentiate $f'(x)$ to obtain $f''(x)$, and then set $f''(x)=0$ and solve for $x$.

    $$
    \begin{align*}f''(x)&=12x^2-24x-96 \\ 0&=12(x^2-2x-8)\\ 0&=12(x-4)(x+2)& \text{factoring} \end{align*}
    $$

    Thus, possible points of inflection occur at $x=4$ and $x=-2$. Rearranging the points of inflection from least to greatest gives us three possible intervals of concavity: $x\lt -2$, $-2\lt x\lt 4$, and $x\gt 4$. These intervals will be the column headings in our summary table.

    To determine whether $f(x)$ is concave upward or downward in each of these three intervals, we test whether $f''(x)=12(x-4)(x+2)$ is positive or negative within each interval.

    Starting with the first interval, which is when $x\lt -2$, let's choose a value of $x$ in this interval, say $-3$. If we were to substitute $-3$ into the expression for $f''(x)$, we would have

    $$
    f''(-3)=(+)(-)(-)=+
    $$

    So we know that $f''(x)\gt 0$ in this interval. Since $f''(x)\gt 0$, we know that the graph is concave upwards.

    Let's now pick a value of $x$ in the second interval. Here, $-2\lt x\lt 4$. Let's choose the value $x$ as $0$. If we were to substitute $0$ into the second derivative function, we would see that

    $$
    f''(0)=(+)(-)(+)=-
    $$

    So $f''(x)\lt 0$ in this interval, which means that the graph of $f(x)$ is concave downward.

    Finally, in the third interval, $x\gt 4$. So let's choose $x$ to be $5$ and determine if $f''(5)$ is positive or negative. Substituting $x = 5$ into the second derivative function, we see that

    $$
    f''(5)=(+)(+)(+)=+
    $$

    Therefore, $f''(x)\gt 0$, which tells us that the graph is concave upwards.

    Summarizing the required information for $f(x)=x^4-4x^3-48x^2$ in a table, we get the following:

    |   | $x\lt -2$ | $-2\lt x\lt 4$ | $x\gt 4$ |
    | --- | --- | --- | --- |
    | $f''(x)$ | $f''(x)\gt 0$ | $f''(x)\lt 0$ | $f''(x)\gt 0$ |
    | $f(x)$ | concave upward | concave downward | concave upward |

    Let's check our work by graphing this function with graphing technology.

    ![](../../../assets/cemc/calculus-and-vectors/c675f148-ex4.png)

    We see that our answer was correct.

### Check Your Understanding C

#### Question

Suppose that the **second derivative** of a function $f(x)$ is given by

$f^{\prime \prime}(x)=6(x+10)(x-2)(x-3)$, for all $x$.

<!-- -->

1.  For each sign of $f^{\prime \prime}(x)$ in the interval, list whether it is positive or negative.\
    For each interval of concavity of $f(x)$, list whether it is concave upwards or concave downwards.

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | Interval | $x\lt-10$ | $-10 \lt x \lt 2$ | $2 \lt x \lt 3$ | $x \gt 3$ |
    | Sign of $f^{\prime \prime}(x)$ |   |   |   |   |
    | Concavity of $f(x)$ |   |   |   |   |

2.  Then, list any inflection points of $f(x)$.

??? success "Answer"

    <!-- -->

    1.  &nbsp;

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        | Interval | $x\lt-10$ | $-10 \lt x \lt 2$ | $2 \lt x \lt 3$ | $x \gt 3$ |
        | Sign of $f^{\prime \prime}(x)$ | negative | positive | negative | positive |
        | Concavity of $f(x)$ | concave downwards | concave upwards | concave downwards | concave upwards |

    2.  The point(s) of inflection are $x=-10,2,3$.

    **Feedback**

    Since $f^{\prime \prime}(x)=6(x+10)(x-2)(x-3)$, for all $x$, $f^{\prime \prime}(x)$ can only change sign at the point(s) $x=-10,2,3$, where $f^{\prime \prime}(x)=0$. By testing values in each of the given intervals, we can determine the sign of the second derivative and hence the concavity of $f(x)$.

    Since $f(x)$ is continuous, a point of inflection occurs wherever the concavity of $f(x)$ changes.

## Lesson Part 4

### The Second Derivative

#### In Summary

To algebraically determine a function's intervals of concavity, we first need to determine the possible points of inflection by finding the values of $x$ where $f''(x)=0$, and where $f'$ or $f''$ do not exist.

These points will tell us the possible boundaries of each interval of concavity.

Then, we test points inside these intervals to determine whether $f''(x)$ is positive or negative on each interval.

This leads us to the second derivative test.

#### The Second Derivative Test

If the second derivative $f''(x)$ of the function $f(x)$ is continuous on an open interval that contains $x=c$ **and** $f'(c)=0$, **then**

<!-- -->

-   if $f''(c)\gt 0$ (i.e., $f(x)$ is concave upward at $x=c$), **then** $f(x)$ has a local minimum at $c$, and
-   if $f''(c)\lt 0$ (i.e., $f(x)$ is concave downward at $x=c$), **then** $f(x)$ has a local maximum at $c$.

##### Note:

It is important to make this special note.

The second derivative test does not address the case where $f''(x)=0$. If $f''(c)=0$, then a maximum value, a minimum value, or neither may exist at $c$.

This test also fails if $f''(x)$ does not exist.

Luckily, we can use the first derivative test to draw conclusions about the graph of $f(x)$ in these cases.

### Check Your Understanding D

#### Question—Version 1

Consider the following graph of the **second derivative**, $f''(x)$, for some function $f(x)$.

![The second derivative is a decreasing linear function which passes through the y-axis at 5 and the x-axis at approximately 2.](../../../assets/cemc/calculus-and-vectors/36b5416c-q03.png)

Identify each of the following statements as true or false.

<!-- -->

i.  $f(x)$ is concave down at $x=-8$.
ii. $f(x)$ is concave down at $x=6$.
iii. If $f(x)$ has a local extreme at $x=7$, then it must be a local maximum.
iv. If $f(x)$ has a local extreme at $x=7$, then it must be a local minimum.

#### Answer—Version 1

<!-- -->

i.  $f(x)$ is concave down at $x=-8$ is **false**.
ii. $f(x)$ is concave down at $x=6$ is **true**.
iii. If $f(x)$ has a local extreme at $x=7$, then it must be a local maximum is **true**.
iv. If $f(x)$ has a local extreme at $x=-7$, then it must be a local minimum is **true**.

#### Feedback—Version 1

Recall the following facts:

<!-- -->

1.  The function $f(x)$ is concave upwards at $x=a$ if $f^{\prime \prime}(a)\lt0$.
2.  Suppose $f(x)$ has a local extreme occurring in the interval $(a, b)$. If $f^{\prime \prime}(x)\gt0$ (that is, $f(x)$ is concave upward) on the entire interval $(a, b)$, then this extreme must be a local minimum; if $f^{\prime \prime}(x)\lt0$ (that is $f(x)$ is concave downward) on the entire interval $(a, b)$, then this extreme must be a local maximum.

From the graph of $f^{\prime \prime}(x)$, we can identify that $f(x)$ will have the following behaviour:

<!-- -->

-   $f^{\prime \prime}(-8)$ is greater than zero, so $f(x)$ is concave up at $x=-8$.
-   $f^{\prime \prime}(6)$ is less than zero, so $f(x)$ is concave down at $x=6$.
-   $f^{\prime \prime}(7)$ is less than zero, so $f(x)$ is concave down at $x=7$ and $f(7)$ could be a maximum.
-   $f^{\prime \prime}(-7)$ is greater than zero, so $f(x)$ is concave up at $x=-7$ and $f(-7)$ could be a minimum.

#### Question—Version 2

Consider the following graph of the **second derivative**, $f''(x)$, for some function $f(x)$.

![The second derivative is a negative parabola. It has x-intercepts at 0 and 5. The vertex is approximately at the point 2 and a half, one half.](../../../assets/cemc/calculus-and-vectors/9716cd83-q03-v2.png)

Identify each of the following statements as true or false.

<!-- -->

i.  $f(x)$ is concave down at $x=9$.
ii. $f(x)$ is concave up at $x=-7$.
iii. If $f(x)$ has a local extreme at $x=-4$, then it must be a local maximum.
iv. If $f(x)$ has a local extreme at $x=3$, then it must be a local minimum.

#### Answer—Version 2

<!-- -->

i.  $f(x)$ is concave down at $x=9$ is **true**.
ii. $f(x)$ is concave up at $x=-7$ is **false**.
iii. If $f(x)$ has a local extreme at $x=-4$, then it must be a local maximum is **true**.
iv. If $f(x)$ has a local extreme at $x=3$, then it must be a local minimum is **true**.

#### Feedback—Version 2

Recall the following facts:

<!-- -->

1.  The function $f(x)$ is concave upwards at $x=a$ if $f^{\prime \prime}(a)\lt0$.
2.  Suppose $f(x)$ has a local extreme occurring in the interval $(a, b)$. If $f^{\prime \prime}(x)\gt0$ (that is, $f(x)$ is concave upward) on the entire interval $(a, b)$, then this extreme must be a local minimum; if $f^{\prime \prime}(x)\lt0$ (that is $f(x)$ is concave downward) on the entire interval $(a, b)$, then this extreme must be a local maximum.

From the graph of $f^{\prime \prime}(x)$, we can identify that $f(x)$ will have the following behaviour:

<!-- -->

-   $f^{\prime \prime}(9)$ is less than zero, so $f(x)$ is concave down at $x=9$.
-   $f^{\prime \prime}(-7)$ is less than zero, so $f(x)$ is concave down at $x=-7$.
-   $f^{\prime \prime}(4)$ is less than zero, so $f(x)$ is concave down at $x=-4$ and $f(-4)$ could be a maximum.
-   $f^{\prime \prime}(3)$ is greater than zero, so $f(x)$ is concave up at $x=3$ and $f(3)$ could be a minimum.

## Lesson Part 5

### Examples

Now try the following example.

#### Example 5

Find any intervals of concavity for the function $f(x) = x\sqrt{x+1}$.

??? success "Solution"

    Before we find the intervals of concavity, we must first start by checking the domain of $f(x)$ and then determine any points where $f(x)$ is not differentiable; in other words, this tells us where $f''(x)$ does not exist.

    Since $\sqrt{x+1}$ has real answers only when $x+1 \geq 0$, the function's domain is restricted to $x\geq- 1$.

    Let's now differentiate $f(x)$ twice, to find possible points of inflection.

    First, we express this function with a rational exponent rather than as a radical, which gives $f(x) = x(x+1)^{\frac{1}{2}}$.

    Then, we differentiate.

    $\begin{aligned} f'(x)&= (1)(x+1)^{\frac{1}{2}}+x\left[\dfrac{1}{2}(x+1)^{-\frac{1}{2}}(1)\right] & \text{by product, power, and chain rules} \\ & = (x+1)^{\frac{1}{2}}+\dfrac{x}{2(x+1)^{\frac{1}{2}}}\\ & = \dfrac{2(x+1)+x}{2(x+1)^{\frac{1}{2}}} & \text{common denominator}\\ & = \dfrac{3x+2}{2(x+1)^{\frac{1}{2}}} \quad \text{for } x\gt -1 \end{aligned}$

    Remember to state the restriction. The original domain of $f(x)$ was for $x\geq- 1$. However in this case, when $x = -1$, we would have division by $0$. So the first derivative function is only defined for $x\gt -1$.

    Differentiating $f'(x)$ will give $f''(x)$.

    First, let's write this expression as a product of factors with rational exponents: $f'(x)$ could be written as $f'(x)= \dfrac{1}{2}(3x+2)(x+1)^{-\frac{1}{2}}$.

    Again, we will use the product rule to differentiate this expression. And then we will also need to use the chain rule.

    Since $f'(x)$ has a constant multiple of $\frac{1}{2}$, so does $f''(x)$. So in $f''(x)$, we're going to have a factor of $\frac{1}{2}$ out in front. Differentiating the product of the two binomial expressions, we have

    $\begin{aligned} f''(x) &= \dfrac{1}{2}\left[(3)(x+1)^{-\frac{1}{2}}+(3x+2)\left(-\dfrac{1}{2}(x+1)^{-\frac{3}{2}}(1)\right)\right] & \text{chain rule}\\ &= \dfrac{1}{2}\left[\dfrac{3}{(x+1)^{\frac{1}{2}}}-\dfrac{3x+2}{2(x+1)^{\frac{3}{2}}}\right] \\ &= \dfrac{6(x+1)-(3x+2)}{4(x+1)^{\frac{3}{2}}} & \text{common denominator}\\ &= \dfrac{3x+4}{4(x+1)^{\frac{3}{2}}} \quad \text{for }x\gt -1 & \text{collect like terms}\end{aligned}$

    Again, let's examine this function and make sure we state restrictions. Ultimately we do have $\sqrt{x+1}$, since $x + 1$ is raised to the exponent $\frac{3}{2}$. So we know that this function is defined for all values of $x\geq- 1$. However, since this expression is in the denominator, we also know that $x \neq -1$ since this would lead to division by $0$. So this function is restricted to values of $x\gt -1$.

    Notice that $f''(x)$ is defined for all $x$ in the domain of $f(x)$.

    Since points of inflection to this curve may occur when $f''(x)=0$, solve for $x$ in the equation

    $\begin{aligned} 0 &= \dfrac{3x+4}{(x+1)^{\frac{3}{2}}} && \implies && x=-\dfrac{4}{3}\end{aligned}$

    But let's keep in mind the domain of $f''(x)$. Recall that $f'(x)$ and $f''(x)$ are not defined for $x\leq-1$.

    Since $-\dfrac{4}{3}\lt -1$ and $f''(x)$ is only defined for values of $x \gt -1$, this function's graph has no points of inflection. So we only need to consider one interval of $x$: That is where $x \gt -1$.

    Since $x\gt -1$ implies that $f''(x)\gt 0$ for all $x$ in the function's domain, this function is concave upward for $x\gt -1$.

    Let's verify our answer by examining the graph of $f(x) = x\sqrt{x+1}$.

    ![](../../../assets/cemc/calculus-and-vectors/659adbd2-ex5.png)

    We see that our conclusion was correct.

    It is worth noting that as we travel towards $x = -1$ along the graph from the right side, the tangent line begins to approach a vertical tangent as $x$ approaches $-1$ from the right side. In other words, as $f'(x) \rightarrow -\infty$ as $x\rightarrow-1^+$, the tangent line becomes vertical as $x\rightarrow-1^+$.

    This observation connects well with our conclusion that $f(x)$ is not differentiable for $x = -1$.

## Lesson Part 6

### Examples

Let's finish this module with another example. This one is a bit more challenging.

#### Challenge Problem

Suppose that the cubic polynomial $h(x)=x^3-3bx^2+3cx+d$ has a local maximum at $A\,(x_1,y_1)$ and a local minimum at $B\,(x_2,y_2)$. Prove that the point of inflection of $h(x)$ is at the midpoint of the line segment $AB$.

McGee, I. J., Nicholls, G. T., Ponzo, P. J. et al. (1988). *Calculus*. Toronto, ON: Holt, Rinehart and Winston of Canada Limited.

??? success "Solution"

    First, since $h(x)$ is a cubic polynomial having a local maximum and a local minimum, it must have exactly one point of inflection.

    Why is this? A cubic of this shape must be concave upward for the section of the curve containing the local minimum and then concave downward for the section containing the local maximum.

    The curve must change concavity somewhere in between those two points (local extremes) and since the curve is continuous, this must happen at a point of inflection. You can also argue that this must be the only point of inflection.

    As the question asks us, we need to locate this point of inflection and determine its position relative to the local extremes (occurring at the critical points).

    To determine the position of the critical points of the curve $y=h(x)=x^3-3bx^2+3cx+d$, let's begin by differentiating $h(x)$ and solving the equation $h'(x)=0$.

    $$
    h'(x)=3x^2-6bx+3c
    $$

    We know $h'(x)$ is defined everywhere, and so the critical points will occur where $h'(x)=0$, so we need to solve the equation $h'(x)=0$.

    $$
    0=3x^2-6bx+3c
    $$

    Factoring and using the quadratic formula, we have

    $$
    0=3(x^2-2bx+c) \quad \implies \quad x=\dfrac{2b\pm \sqrt{4b^2-4c}}{2} \quad \implies \quad x=b\pm \sqrt{b^2-c}
    $$

    Therefore, the critical points of $h(x)$ occur at $x=b+ \sqrt{b^2-c}$ and $x=b- \sqrt{b^2-c}$ .

    To determine the position of the point of inflection of the curve $y=h(x)$, we must first determine $h''(x)$ by differentiating $h'(x)=3x^2-6bx+3c$, giving

    $$
    h''(x)=6x-6b
    $$

    To determine the position of the point of inflection, we solve the equation $h''(x)=0$.

    $\begin{aligned} 0 &=6(x-b) \\ x &=b \end{aligned}$

    Therefore, a point of inflection occurs at $x=b$.

    Let's now make a quick sketch of $h(x)=x^3-3bx^2+3cx+d$. Recall that at $A\,(x_1,y_1)$ we have a local maximum, and at $B\,(x_2,y_2)$ we have a local minimum. We know that the point of inflection is going to happen between this local maximum and local minimum, so let's put that point on the sketch.

    ![](../../../assets/cemc/calculus-and-vectors/b1d1e15b-challenge_2.png)

    Now, the point of inflection, $P\,(b,h(b))$, occurs when $x = b$.

    Look at the $x$ values that we found for the critical points. The critical points at $x=b+ \sqrt{b^2-c}$ and $x=b- \sqrt{b^2-c}$ are horizontally equidistant from the point of inflection at $x=b$.

    ![](../../../assets/cemc/calculus-and-vectors/fb893e19-challenge_3.png)

    Thus, $x=b$ is the $x$-value of the midpoint of line segment $AB$; i.e., $\dfrac{x_1+x_2}{2}=b$

    Now, we need to check if the point of inflection has the same $y$ value of the midpoint between the local maximum and local minimum. To determine whether $\dfrac{y_1+y_2}{2}=h(b)$, we must show that both sides of this equation are the same.

    Let $\sqrt{b^2-c}=k$ for convenience, so that $x_1=b-k$ and $x_2=b+k$ (assuming $x_1\lt x_2$). Thus, the left side of the equation is

    $\begin{aligned} &\dfrac{1}{2}(y_1+y_2) \\ &=\dfrac{1}{2}[h(b-k)+h(b+k)] \\ &=\dfrac{1}{2}[(b-k)^3-3b(b-k)^2+3c(b-k)+d+(b+k)^3-3b(b+k)^2+3c(b+k)+d] \\ &=\dfrac{1}{2}[2b^3+6bk^2-6b^3-6bk^2+6cd+2d] \\ &=-2b^3+3cd+d \end{aligned}$

    The right side of the equation is

    $\begin{aligned} h(b) &=b^3-(3b)( b^2)+3cb+d \\ & =-2b^3+3cb+d \end{aligned}$

    This is equal to the left-hand side found previously.

    So we have now proven that the point of inflection does, indeed, lie at the midpoint of the line segment between the local maximum and the local minimum.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 02 |
| Lesson Part 3: Check Your Understanding C | Question 04 |
| Lesson Part 4: Check Your Understanding D | Question 03 |

## Review

### Question 01

Using the given graph of a curve $y=f(x)$, determine whether each of the derivatives given below are positive, negative or zero at the indicated point.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/b9b18d2a-q01.png)

**Image Description:** A positive cubic function which passes through the $x$-axis at approximately $x = -5$, $x = -2$, and $x = 0$. Turning points occur at the points $(-4, 2)$ and $(-1, -2)$.

<!-- -->

a.  $\dfrac{d y}{d x}$ at $x=0$
b.  $\dfrac{d^2 y}{d x^2}$ at $x=0$
c.  $\dfrac{d y}{d x}$ at $x=-4$
d.  $\dfrac{d^2 y}{d x^2}$ at $x=-4$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{d y}{d x}$ at $x=0$ is positive.
    b.  $\dfrac{d^2 y}{d x^2}$ at $x=0$ is positive.
    c.  $\dfrac{d y}{d x}$ at $x=-4$ is zero.
    d.  $\dfrac{d^2 y}{d x^2}$ at $x=-4$ is negative.

    **Feedback**

    If the slope of the curve $y=f(x)$ is positive at $x=a$, then $\dfrac{d y}{d x}$ is positive; if the slope of the curve is negative at $x=a$, then $\dfrac{d y}{d x}$ is negative; and if the curve has a horizontal tangent at $x=a$, then $\dfrac{d y}{d x}$ is zero.

    If the curve is concave upward at $x=a$, then $\dfrac{d^2 y}{d x^2}$ is positive; if the curve is concave downward at $x=a$, then $\dfrac{d^2 y}{d x^2}$ is negative.

### Question 02—Version 1

Use the given graph of $f(x)$ to answer the following questions.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/e4f8039d-q02.png)

**Image Description:** A positive cubic function. It increases until approximately the point $(-8, 10)$. It then decreases until approximately $(0, 5)$ and then increases thereafter. It is around $x = -4$ that the inflection changes.

<!-- -->

1.  Consider the intervals below. Identify whether the graph of $f(x)$ is concave up, concave down, or neither over the **ENTIRE** interval.

    <!-- -->

    a.  $x \lt -4$
    b.  $-8 \lt x \lt 0$
    c.  $-4 \lt x \lt 6$
    d.  $x \gt 6$

2.  State the $x$-coordinate of each point of inflection of $f(x)$.

#### Answer—Version 1

<!-- -->

1.  <!-- -->

    a.  $x \lt -4$ is concave down.
    b.  $-8 \lt x \lt 0$ is neither.
    c.  $-4 \lt x \lt 6$ is concave up.
    d.  $x \gt 6$ is concave up.

2.  Point(s) of inflection: $x=-4$

#### Feedback—Version 1

A point of inflection occurs when $f(x)$ is continuous and the concavity of $f(x)$ changes. From the graph, we estimate that $f(x)$ has a point of inflection at $x=-4$, where the graph of $f(x)$ changes concavity.

#### Question 02—Version 1

Use the given graph of $f(x)$ to answer the following questions.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/24c3b89b-q02-v2.png)

**Image Description:** The function follows a parabolic curve until approximately $(-2, -4)$. Then it decreases and follows a negative cubic curve. It begins to increase around the point $(0, -5)$ and then decreases again around $(6, -3)$. It is around $x = 3$ that the inflection changes.

<!-- -->

1.  Consider the intervals below. Identify whether the graph of $f(x)$ is concave up, concave down, or neither over the **ENTIRE** interval.

    <!-- -->

    a.  $x \lt -2$
    b.  $-2 \lt x \lt 3$
    c.  $0 \lt x \lt 6$
    d.  $x \gt 3$

2.  State the $x$-coordinate of each point of inflection of $f(x)$.

#### Answer—Version 2

<!-- -->

1.  <!-- -->

    a.  $x \lt -2$ is concave up.
    b.  $-2 \lt x \lt 3$ is up.
    c.  $0 \lt x \lt 6$ is neither.
    d.  $x \gt 3$ is concave down.

2.  Point(s) of inflection: $x=3$

#### Feedback—Version 2

A point of inflection occurs when $f(x)$ is continuous and the concavity of $f(x)$ changes. From the graph, we estimate that $f(x)$ has a point of inflection at $x=3$, where the graph of $f(x)$ changes concavity.

Notice that $f(x)$ is continuous at $x=-2$ but that $f(x)$ does not change concavity at $x=-2$. Therefore, $x=-2$ but that $f(x)$ does not change concavity at $x=-2$. Therefore, $x=-2$ is not a point of inflection.

### Question 03—Version 1

Consider the following graph of the **second derivative**, $f''(x)$, for some function $f(x)$.

![The second derivative is a decreasing linear function which passes through the y-axis at 5 and the x-axis at approximately 2.](../../../assets/cemc/calculus-and-vectors/36b5416c-q03.png)

Identify each of the following statements as true or false.

<!-- -->

i.  $f(x)$ is concave down at $x=-8$.
ii. $f(x)$ is concave down at $x=6$.
iii. If $f(x)$ has a local extreme at $x=7$, then it must be a local maximum.
iv. If $f(x)$ has a local extreme at $x=7$, then it must be a local minimum.

#### Answer—Version 1

<!-- -->

i.  $f(x)$ is concave down at $x=-8$ is **false**.
ii. $f(x)$ is concave down at $x=6$ is **true**.
iii. If $f(x)$ has a local extreme at $x=7$, then it must be a local maximum is **true**.
iv. If $f(x)$ has a local extreme at $x=-7$, then it must be a local minimum is **true**.

#### Feedback—Version 1

Recall the following facts:

<!-- -->

1.  The function $f(x)$ is concave upwards at $x=a$ if $f^{\prime \prime}(a)\lt0$.
2.  Suppose $f(x)$ has a local extreme occurring in the interval $(a, b)$. If $f^{\prime \prime}(x)\gt0$ (that is, $f(x)$ is concave upward) on the entire interval $(a, b)$, then this extreme must be a local minimum; if $f^{\prime \prime}(x)\lt0$ (that is $f(x)$ is concave downward) on the entire interval $(a, b)$, then this extreme must be a local maximum.

From the graph of $f^{\prime \prime}(x)$, we can identify that $f(x)$ will have the following behaviour:

<!-- -->

-   $f^{\prime \prime}(-8)$ is greater than zero, so $f(x)$ is concave up at $x=-8$.
-   $f^{\prime \prime}(6)$ is less than zero, so $f(x)$ is concave down at $x=6$.
-   $f^{\prime \prime}(7)$ is less than zero, so $f(x)$ is concave down at $x=7$ and $f(7)$ could be a maximum.
-   $f^{\prime \prime}(-7)$ is greater than zero, so $f(x)$ is concave up at $x=-7$ and $f(-7)$ could be a minimum.

### Question 03—Version 2

Consider the following graph of the **second derivative**, $f''(x)$, for some function $f(x)$.

![The second derivative is a negative parabola. It has x-intercepts at 0 and 5. The vertex is approximately at the point 2 and a half, one half.](../../../assets/cemc/calculus-and-vectors/9716cd83-q03-v2.png)

Identify each of the following statements as true or false.

<!-- -->

i.  $f(x)$ is concave down at $x=9$.
ii. $f(x)$ is concave up at $x=-7$.
iii. If $f(x)$ has a local extreme at $x=-4$, then it must be a local maximum.
iv. If $f(x)$ has a local extreme at $x=3$, then it must be a local minimum.

#### Answer—Version 2

<!-- -->

i.  $f(x)$ is concave down at $x=9$ is **true**.
ii. $f(x)$ is concave up at $x=-7$ is **false**.
iii. If $f(x)$ has a local extreme at $x=-4$, then it must be a local maximum is **true**.
iv. If $f(x)$ has a local extreme at $x=3$, then it must be a local minimum is **true**.

#### Feedback—Version 2

Recall the following facts:

<!-- -->

1.  The function $f(x)$ is concave upwards at $x=a$ if $f^{\prime \prime}(a)\lt0$.
2.  Suppose $f(x)$ has a local extreme occurring in the interval $(a, b)$. If $f^{\prime \prime}(x)\gt0$ (that is, $f(x)$ is concave upward) on the entire interval $(a, b)$, then this extreme must be a local minimum; if $f^{\prime \prime}(x)\lt0$ (that is $f(x)$ is concave downward) on the entire interval $(a, b)$, then this extreme must be a local maximum.

From the graph of $f^{\prime \prime}(x)$, we can identify that $f(x)$ will have the following behaviour:

<!-- -->

-   $f^{\prime \prime}(9)$ is less than zero, so $f(x)$ is concave down at $x=9$.
-   $f^{\prime \prime}(-7)$ is less than zero, so $f(x)$ is concave down at $x=-7$.
-   $f^{\prime \prime}(4)$ is less than zero, so $f(x)$ is concave down at $x=-4$ and $f(-4)$ could be a maximum.
-   $f^{\prime \prime}(3)$ is greater than zero, so $f(x)$ is concave up at $x=3$ and $f(3)$ could be a minimum.

### Question 04

Suppose that the **second derivative** of a function $f(x)$ is given by

$f^{\prime \prime}(x)=6(x+10)(x-2)(x-3)$, for all $x$.

<!-- -->

1.  For each sign of $f^{\prime \prime}(x)$ in the interval, list whether it is positive or negative. For each interval of concavity of $f(x)$, list whether it is concave upwards or concave downwards.

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | Interval | $x\lt-10$ | $-10 \lt x \lt 2$ | $2 \lt x \lt 3$ | $x \gt 3$ |
    | Sign of $f^{\prime \prime}(x)$ |   |   |   |   |
    | Concavity of $f(x)$ |   |   |   |   |

2.  Then, list any inflection points of $f(x)$.

??? success "Answer"

    <!-- -->

    1.  &nbsp;

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        | Interval | $x\lt-10$ | $-10 \lt x \lt 2$ | $2 \lt x \lt 3$ | $x \gt 3$ |
        | Sign of $f^{\prime \prime}(x)$ | negative | positive | negative | positive |
        | Concavity of $f(x)$ | concave downwards | concave upwards | concave downwards | concave upwards |

    2.  The point(s) of inflection are $x=-10,2,3$.

    **Feedback**

    Since $f^{\prime \prime}(x)=6(x+10)(x-2)(x-3)$, for all $x$, $f^{\prime \prime}(x)$ can only change sign at the point(s) $x=-10,2,3$, where $f^{\prime \prime}(x)=0$. By testing values in each of the given intervals, we can determine the sign of the second derivative and hence the concavity of $f(x)$.

    Since $f(x)$ is continuous, a point of inflection occurs wherever the concavity of $f(x)$ changes.

## Exercises

1.  ![Quintic, turning points (1,4),(3,1),(4,6),(6,-3); zeros x=0,5,7](../../../assets/cemc/calculus-and-vectors/8268bf84-exercise1.png) The graph of the derivative, $f'$, of a function, $f$, is shown to the right.

    <!-- -->

    a.  On what intervals is $f$ increasing or decreasing?
    b.  At what values of $x$ does $f$ have a local maximum or minimum?
    c.  On what intervals is $f$ concave upward or downward?
    d.  Estimate the locations of the inflection points of $f$.

2.  Let $f(x)$ be a function that is continuous on the interval $[-1, 3]$. The function is twice differentiable on $(-1, 3)$ except at $x = 1$. The function $f(x)$ and its derivative have the properties indicated in the table below, where “DNE” indicates that the derivatives of $f(x)$ do not exist at $x = 1$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | $x$ | $-1 \lt x \lt 0$ | $0$ | $0 \lt x \lt 1$ | $1$ | $1 \lt x \lt 3$ |
    | $f(x)$ | Positive | $1$ | Positive | $0$ | Positive |
    | $f'(x)$ | Positive | $0$ | Negative | DNE | Positive |
    | $f''(x)$ | Negative | Negative | Negative | DNE | Positive |

    <!-- -->

    a.  Determine the intervals of concavity and the location of any points of inflection over the interval $-1 \lt x \lt 3$.
    b.  Sketch a possible graph of a function $f(x)$ that has all of these characteristics.

3.  Sketch a graph of a continuous function $f(x)$ with the following properties:

    <!-- -->

    -   $f(x)$ is increasing on the interval $(6, \infty)$
    -   $f(x)$ is decreasing on the intervals $(-\infty, 0)$ and $(0, 6)$
    -   $f(x)$ is concave downward on the interval $(0, 4)$
    -   $f(x)$ is concave upward on the intervals $(-\infty, 0)$ and $(4, \infty)$

4.  Suppose $f(x) = x^4$. Determine the $x$-coordinates of any points of inflection, or explain why $f(x)$ has no points of inflection.

5.  Suppose that the derivative of a certain polynomial $g(x)$ is $g'(x) = 3x^2 + 12x + 15$. On which interval(s) is $g(x)$ concave upward? On which intervals is $g(x)$ concave downwards? List the $x$-coordinates of any inflection points of $g(x)$.

6.  Find the interval(s) on which the graph of $f(x) = x^4 + 18x^3 + 120x^2 + 6x + 30$ is concave upward, and the interval(s) on which it is concave downward.

7.  Given the function $f(x) = x + \dfrac{4}{x}$:

    <!-- -->

    a.  Determine the intervals of increase and decrease.
    b.  Determine the intervals of concavity.
    c.  Determine all points of inflection, or explain why none exist.

8.  Suppose that $f(x) = x^3 + ax^2 + bx + c$, for some unknown constants $a, b$, and $c$, has a local maximum of $12$ at $x = -1$, and an inflection point at $x = 2$. Determine $f(1)$.

??? success "Answers"

    1.  <!-- -->

        a.  Increasing: $(0, 5), (7, \infty)$\
            Decreasing: $(-\infty, 0), (5, 7)$
        b.  Maximum: $x = 5$\
            Minimum: $x = 0, 7$
        c.  Concave upwards: $(-\infty, 1), (2, 4), (6, \infty)$\
            Concave downwards: $(1, 2), (4, 6)$
        d.  Points of inflection at $x = 1, 2, 4, 6$ since $f'$ changes sign at these points

    2.  <!-- -->

        a.  Concave downwards: $(-1, 1)$\
            Concave upwards: $(1, 3)$
        b.  A possible graph is:\
            ![sqrt(1-x^2) for x between -1 and 1, (1/2)(x-1)^2 for x between 1 and 3](../../../assets/cemc/calculus-and-vectors/c9b56d1a-answer-solution2b.png)

    3.  A possible graph is\
        ![Quartic, triple root at x=0, single root at x=8, concave upwards](../../../assets/cemc/calculus-and-vectors/78b97580-answer-solution3.png)

    4.  Concave upwards: $(-\infty, \infty)$\
        Concave downwards: Nowhere\
        Points of inflection: None

    5.  Concave upwards: $(-2, \infty)$\
        Concave downwards: $(-\infty, -2)$\
        Points of inflection: $x = -2$

    6.  Concave upwards: $(-\infty, -5), (-4, \infty)$\
        Concave downwards: $(-5, -4)$

    7.  <!-- -->

        a.  Increasing on: $(-\infty, -2), (2, \infty)$\
            Decreasing on: $(-2, 0), (0, 2)$
        b.  Concave downward on: $(-\infty, 0)$\
            Concave upward: $(0, \infty)$
        c.  No points of inflection.

    8.  $f(1) = -16$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $f''(x)$ is negative for all values of $x$ in $(-1, 1)$, $f$ is concave downwards on $(-1, 1)$.\
            Since $f''(x)$ is positive for $1 \lt x \lt 3$, $f$ is concave downwards on $(1, 3)$.

            Note that at no point in the domain of $f$ is $f''(x)$ both defined and changing sign. Therefore, there are no points of inflection on the graph of $f(x)$.

        b.  Since $f''(x)$ changes sign at $x = 1$ and $f$ is defined there, but $f'(x)$ is undefined, the graph of $f(x)$ must have a corner or a cusp at $x = 1$. One possible graph is then:\
            ![sqrt(1-x^2) for x between -1 and 1, (1/2)(x-1)^2 for x between 1 and 3](../../../assets/cemc/calculus-and-vectors/c9b56d1a-answer-solution2b.png)

    3.  There is no solution provided for this question.

    4.  Since $f(x)$ is a polynomial, $f, f'$, and $f''$ are defined for all $x$. So $f$ can change concavity only at points where $f''(x) = 0$.

        Taking derivatives, $f'(x) = 4x^3, f''(x) = 12x^2$. Setting $f''(x) = 12x^2 = 0$ and solving gives $x = 0$. Therefore, $f(x)$ can only change concavity at $x = 0$. Observe that $f''(x) = 12x^2 \gt 0$ for all $x$ and so $f(x)$ is concave upward for all $x$. It follows that $f(x)$ has no inflection points.

    5.  There is no solution provided for this question.

    6.  Taking derivatives, $f'(x) = 4x^3 + 54x^2 + 240x + 6, f''(x) = 12x^2 + 108x + 240$. Setting $f''(x) = 0$,

        $$
        \begin{align*} 12x^2 + 108x + 240 &= 0 \\ 12(x^2 + 9x + 20) &= 0 \\ 12(x + 5)(x + 4) &= 0 \\ x &= -5, -4 \end{align*}
        $$

        Since $f''$ is defined for all $x$, $f$ can only change concavity at $x = -5, -4$. Setting up a table of intervals,

        |   |   |   |   |
        | --- | --- | --- | --- |
        |   | $x \lt -5$ | $-5 \lt x \lt -4$ | $x \gt -4$ |
        | $f''(x)$ | Positive | Negative | Positive |

        Therefore, $f(x)$ is concave upwards on the intervals $(-\infty, -5)$ and $(-4, \infty)$ and concave downwards on the interval $(-5, -4)$.

    7.  There is no solution provided for this question.

    8.  From $f(x) = x^3 + ax^2 + bx + c$, we obtain

        $$
        f'(x) = 3x^2 + 2ax + b
        $$

        and

        $$
        f''(x) = 6x + 2a
        $$

        Since $f'$ and $f''$ are defined for all $x$ and $x = 2$ is a point of inflection, it follows that $0 = f''(2) = 6(2) + 2a = 12 + 2a$. Thus, $a = -6$.

        Now, $f'(-1)$ exists and is equal to $0$ since $f$ has a local maximum at $x = -1$. Since $f'(x) = 3x^2 + 2ax + b = 3x^2 - 12x + b$, we have $0 = f'(-1) = 3(-1)^2 - 12(-1) + b = 15 + b$, so $b = -15$. Substituting these into the equation for $f(x)$ gives $f(x) = x^3 - 6x^2 - 15x + c$ for some constant $c$.

        Finally, since $12 = f(-1) = (-1)^3 - 6(-1)^2 - 15(-1) + c = 8 + c$, we see that $c = 4$. Therefore, $f(x) = x^3 - 6x^2 - 15x + 4$ and hence $f(1) = 1 - 6 - 15 + 4 = -16$.
