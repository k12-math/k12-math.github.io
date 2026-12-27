---
title: "Mean Value Theorem"
source: "https://courseware.cemc.uwaterloo.ca/11/22/assignments/161"
course: "Calculus and Vectors"
---

# Mean Value Theorem

## Lesson Part 1

### Introduction

We begin by studying Rolle's theorem, which led mathematicians to the mean value theorem.

Michel Rolle was a French mathematician (1652-1719).

The following four diagrams illustrate his theorem:

![](../../../assets/cemc/calculus-and-vectors/7d018269-rolle.png)

**Image Description:**

<!-- -->

1.  The first function is a horizontal line between the interval. All points have a horizontal tangent.
2.  The second function curves upwards between the interval. There is a horizontal tangent at the maximum.
3.  The third function has a sideways “S-bend” shape between the interval. There is a horizontal tangent at the minimum and a horizontal tangent at the maximum.
4.  The fourth function curves downwards between the interval. There is a horizontal tangent at the minimum.

In each diagram, we have a continuous function, $f$, that is bounded by the closed interval $[a,b]$ with the $y$-value at $a$ equal to the $y$-value at $b$. Notice that the height above the $x$-axis of each endpoint on the graph is equal; i.e., $f(a)=f(b)$.

Each function is differentiable within the open interval $(a,b)$.

In the four diagrams, we see that within each open interval, there is at least one point $x=c$ where $f'(c )=0$. In other words, there exists at least one point where the tangent is horizontal. It was this idea that led to Rolle's theorem.

Rolle's Theorem

**If** $f$ is a continuous function on the closed interval $[a,b]$, **and** $f$ is differentiable on the open interval $(a,b)$, **and** $f(a)=f(b)$, **then** there exists a value $x=c$ in $(a,b)$, such that $f'(c )=0$.

In other words, there must be at least one point where the slope of the tangent is horizontal.

Following from Rolle's theorem, another French mathematician, Joseph-Louis Lagrange, connected the average rate of change of a function over an interval with the instantaneous rate of change of the function at a point within the interval. His ideas lead to the mean value theorem.

Mean Value Theorem

**If** $f$ is a continuous function on the closed interval $[a,b]$, **and** $f$ is differentiable on the open interval $(a,b)$, **then** there exists a value $x=c$ in the open interval $(a,b)$, such that the instantaneous rate of change at $x=c$ is equal to the average rate of change from $a$ to $b$. That is,

$$
f'( c) = \dfrac{f(b)-f(a)}{b-a}
$$

### Check Your Understanding A

#### Question

Let $f(x)=\dfrac{((x+3)(x+1)(x-2))}{x+1}$.

Note that there is no value of $c$ in $(-4,2)$ such that $f(2)-f(-4)=f^{\prime}(c)(2-(-4))$.

Why does this not contradict the mean value theorem?

<!-- -->

a.  $f(x)$ has a vertical asymptote.
b.  $f(x)$ is not a polynomial.
c.  $f(x)$ is not continuous on $[-4,2]$.
d.  $f(x)$ is always increasing or is always decreasing.
e.  None of the above.

??? success "Answer"

    c\. $f(x)$ is not continuous on $[-4,2]$.

    **Feedback**

    **The mean value theorem:**

    If a function $f(x)$ is continuous on a closed interval $[a, b]$ and differentiable on the open interval $(a, b)$, then there exists at least one $c$ in the open interval $(a, b)$ such that $f(b)-f(a)=f^{\prime}(c)(b-a)$.

    From the graph of $f(x)=\dfrac{((x+3)(x+1)(x-2))}{x+1}$ (in red) we see that $f$ is discontinuous (and not differentiable) at $x=1$. The mean value theorem does not apply since $f(x)$ is not continuous on $[-4,2]$ (and also not differentiable on $(-4,2)$).

    The secant line (in blue) having slope $-1$, is also shown on the graph. Notice that there is no point on the curve at which the tangent line is parallel to this secant line.

    ![The function is a parabola with x-intercepts at negative 3 and 2. There is an open circle on the function at x equals negative 1. The secant has a y-intercept at 2.](../../../assets/cemc/calculus-and-vectors/07150845-q03-v1-cyu-a.png)

### Illustrating Mean Value Theorem

Essentially what Lagrange is trying to say is that, if we were to calculate the slope of the secant between each endpoint of the closed interval, there would exist another point within the closed interval whose tangent has the same slope as the secant.

The following diagrams illustrate two cases of the mean value theorem:

![For example, the closed interval of a function which includes a maximum will have one point that satisfies the mean value theorem.](../../../assets/cemc/calculus-and-vectors/642ecf2b-mvt_1.png)

![Also, the closed interval of a function which includes a minimum and a maximum will have two points that satisfy the mean value theorem.](../../../assets/cemc/calculus-and-vectors/a794cf16-mvt_2.png)

In both diagrams, we see that the secant $AB$ is parallel to the tangent line at one or more points within the closed interval. Since these two lines are parallel, they must have the same slope.

### Check Your Understanding B

#### Question

A pot of water is being heated on the stove. Over 12 minutes, the temperature of the water increased from $42\ ^{\circ} \mathrm{C}$ to $60\ ^{\circ} \mathrm{C}$. Assuming that the mean value theorem applies, then at some moment during the 12-minute period the temperature was increasing at a rate of exactly:

<!-- -->

a.  $3.12\ ^{\circ} \mathrm{C} / \mathrm{min}$
b.  $0.85\ ^{\circ} \mathrm{C} / \mathrm{min}$
c.  $3.47\ ^{\circ} \mathrm{C} / \mathrm{min}$
d.  $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$

??? success "Answer"

    d\. $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$

    **Feedback**

    Over 12 minutes, the temperature of the water increased from $42\ ^{\circ} \mathrm{C}$ to $60\ ^{\circ} \mathrm{C}$. Therefore the average rate of change of the temperature over the 12-minute period is

    $\dfrac{60-42}{12}=\dfrac{18}{12}=1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$

    Assuming that the mean value theorem applies, there must be at least one time during the 12 minute interval at which the instantaneous rate of change of the temperature is equal to this average rate of change, $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$.

    Thus, at some moment during the 12-minute period the temperature was increasing at a rate of exactly $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$.

## Lesson Part 2

### Examples

Let's now use an example to confirm that the mean value theorem holds true for a function.

#### Example 1

Confirm that the mean value theorem holds true for the function $f(x)=2x^3-6x$ on the closed interval $[0,2]$.

??? success "Solution"

    Let's begin by calculating the average rate of change (ROC) of the function $f(x)=2x^3-6x$ on the closed interval $[0,2]$. Recall that the average rate of change is found by $\frac{\Delta{y}}{\Delta{x}}$.

    $$
    \begin{align*} \text{Average ROC} & = \dfrac{f(2)-f(0)}{2-0} \\ & = \dfrac{2(2^3)-6(2) -\left [ 2(0)^3 -6(0) \right ]}{2-0} \\ & =\dfrac{4}{2} \\ & =2 \end{align*}
    $$

    So to confirm that the mean value theorem holds true for this function, we will now confirm that there exists a point $c$ in $(0,2)$, where the tangent at $c$ has slope $2$.

    In other words, we are looking for an instantaneous rate of change within the open interval $(0,2)$ that is equal to the average rate of change, which is $2$.

    (Note that $f(x)$ is continuous on $[0,2]$ and $f(x)$ is differentiable on $(0,2)$ and so the hypotheses of the mean value theorem hold.)

    The derivative of $f(x)$ is $6x^2-6$.

    Now we substitute $f'(c ) = 2$ into this function for the derivative to see if a tangent exists with this slope.

    The theorem requires that there is an $x=c$ such that

    $f'(c ) =\dfrac{f(2)-f(0)}{2-0} =2$

    Thus, we let $f' (c ) =2$ and solve for $c$.

    $$
    \begin{align*} 6c^2-6 &=2\\ c^2 &= \dfrac{8}{6} \\ c &= \pm \sqrt{\dfrac{4}{3}} \\ c&= \pm \dfrac{2\sqrt{3}}{3} & \text{reduced and rationalized}\\ c & \approx \pm 1.15 \end{align*}
    $$

    Since $1.15$ is within the open interval $0 \lt x \lt 2$, a tangent to the curve $y=f(x) = 2x^3-6x$ with slope $2$ exists within this open interval at $x=c = \frac{2\sqrt{3}}{3}$. Thus, this example confirms the mean value theorem.

    We can check our result by examining the following graph. Notice how the slope of the tangent, the red line, is equal to the slope of the secant, the blue line.

    ![The graph of 2 x cubed minus 6 x shows the slope of the secant between 0 and 2 and the point where the slope of the tangent matches the slope of the secant.](../../../assets/cemc/calculus-and-vectors/352c2d6d-ex1.png)

    The mean value theorem provides us with information about a function from its derivative.

    We can use this information to make predictions about the function's graph, which we will see in the next module.

    Let's now use the mean value theorem to make some conclusions about a function.

#### Check Your Understanding C

##### Question

Consider the function $f(x)=8 x^2-4 x-4$ over the interval $-1 \leq x \leq 2$.

<!-- -->

a.  What is the value of $\dfrac{f(2)-f(-1)}{2-(-1)}$?
b.  For what value of $c$ in $(-1,2)$ is $f^{\prime}(c)=\dfrac{f(2)-f(-1)}{2-(-1)}$?

??? success "Answer"

    <!-- -->

    a.  The value of $\dfrac{f(2)-f(-1)}{2-(-1)}$ is $4$.
    b.  The value of $c$ is $\dfrac{1}{2}$.

    **Feedback**

    Since $f(x)=8 x^2-4 x-4$, we have

    $f(2)=8(2)^2-4(2)-4=20$ and $f(-1)=8(-1)^2-4(-1)-4=8$

    and so

    $\dfrac{f(2)-f(-1)}{2-(-1)}=\dfrac{20-(8)}{2-(-1)}=\dfrac{12}{3}=4$.

    Differentiating, we get $f^{\prime}(x)=16 x-4$ and so $f^{\prime}(c)=16 c-4$ for any real number $c$. We solve for the value of $c$ such that

    $f^{\prime}(c)=16 c-4=4$

    and get $\dfrac{1}{2}$. We verify that $c=\dfrac{1}{2}$ is in the open interval $(-1,2)$ as desired.

#### Example 2

Suppose a function, $f$, is differentiable for all $x\in\mathbb{R}$ and has $f(0) = -5$. If $f'(x) \leq 7$ for all values of $x$, use the mean value theorem to determine the largest possible value of $f(2)$.

??? success "Solution"

    The mean value theorem guarantees that there exists $x=c$ in $(0,2)$ such that $f'(c )$ is equal to the average rate of change between the end points of this interval. In other words,

    $$
    f'(c ) = \dfrac{f(2)-f(0)}{2-0}
    $$

    Thus,

    $$
    \begin{align*} 2f'(c )&= f(2)-f(0) \\ f(2) &=2f'(c ) +f(0) \end{align*}
    $$

    Since $f(0)=-5$ and $f'(x) \leq 7$ for all real $x$, we have

    $$
    \begin{align*} f(2) &=2f'(c ) +f(0) \\ &\leq 2(7)+(-5) \\ &= 9 \end{align*}
    $$

    Therefore, the largest possible value that $f(2)$ could be is $9$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 03—Version 1 |
| Lesson Part 1: Check Your Understanding B | Question 01 |
| Lesson Part 2: Check Your Understanding C | Question 04 |

## Review

### Question 01

A pot of water is being heated on the stove. Over 12 minutes, the temperature of the water increased from $42\ ^{\circ} \mathrm{C}$ to $60\ ^{\circ} \mathrm{C}$. Assuming that the mean value theorem applies, then at some moment during the 12-minute period the temperature was increasing at a rate of exactly:

<!-- -->

a.  $3.12\ ^{\circ} \mathrm{C} / \mathrm{min}$
b.  $0.85\ ^{\circ} \mathrm{C} / \mathrm{min}$
c.  $3.47\ ^{\circ} \mathrm{C} / \mathrm{min}$
d.  $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$

??? success "Answer"

    d\. $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$

    **Feedback**

    Over 12 minutes, the temperature of the water increased from $42\ ^{\circ} \mathrm{C}$ to $60\ ^{\circ} \mathrm{C}$. Therefore the average rate of change of the temperature over the 12-minute period is

    $\dfrac{60-42}{12}=\dfrac{18}{12}=1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$

    Assuming that the mean value theorem applies, there must be at least one time during the 12 minute interval at which the instantaneous rate of change of the temperature is equal to this average rate of change, $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$.

    Thus, at some moment during the 12-minute period the temperature was increasing at a rate of exactly $1.5\ ^{\circ} \mathrm{C} / \mathrm{min}$.

### Question 02—Version 1

Determine whether or not the given function satisfies the hypotheses of the mean value theorem over the given interval:

$f(x)=|x-5|, \quad 1 \leq x \leq 3$

#### Answer—Version 1

Yes, $f(x)=|x-5|$ satisfies the hypotheses of the mean value theorem over the given interval, $1 \leq x \leq 3$.

#### Feedback—Version 1

The two hypotheses of the mean value theorem are the following:

<!-- -->

-   $f(x)$ is continuous on $[1,3]$, and
-   $f(x)$ is differentiable on $(1,3)$.

The function $f(x)=|x-5|$ is continuous everywhere and so the function $f(x)$ satisfies the first hypothesis.

The function $f(x)=|x-5|$ is differentiable everywhere except at $x=5$, where the graph forms a corner.

Since $x=5$ is not in the interval $(1,3)$, the function $f(x)$ also satisfies the second hypothesis.

### Question 02—Version 2

Determine whether or not the given function satisfies the hypotheses of the mean value theorem over the given interval:

$f(x)=\dfrac{1}{(x-8)(x-2)}, \quad -1 \leq x \leq 9$

#### Answer—Version 2

No, $f(x)=\dfrac{1}{(x-8)(x-2)}$ does not satisfy the hypotheses of the mean value theorem over the given interval, $-1 \leq x \leq 9$.

#### Feedback—Version 2

The two hypotheses of the mean value theorem are the following:

<!-- -->

-   $f(x)$ is continuous on $[-1,9]$, and
-   $f(x)$ is differentiable on $(-1,9)$.

The function $f(x)=\dfrac{1}{(x-8)(x-2)}$ is continuous everywhere except at $x=8$ and $x=2$, where the denominator is zero. Since $x=8$ and $x=2$ lie in the interval $[-1,9]$, the function does not satisfy the first hypothesis.

Also, the function $f(x)$ is not differentiable at $x=8$ and $x=2$ (since $f(x)$ is discontinuous at these points) which lie in the interval $(-1,9)$. Therefore, $f(x)$ also fails to satisfy the second hypothesis.

### Question 03—Version 1

Let $f(x)=\dfrac{((x+3)(x+1)(x-2))}{x+1}$.

Note that there is no value of $c$ in $(-4,2)$ such that $f(2)-f(-4)=f^{\prime}(c)(2-(-4))$.

Why does this not contradict the mean value theorem?

<!-- -->

a.  $f(x)$ has a vertical asymptote.
b.  $f(x)$ is not a polynomial.
c.  $f(x)$ is not continuous on $[-4,2]$.
d.  $f(x)$ is always increasing or is always decreasing.
e.  None of the above.

#### Answer—Version 1

c\. $f(x)$ is not continuous on $[-4,2]$.

#### Feedback—Version 1

**The mean value theorem:**

If a function $f(x)$ is continuous on a closed interval $[a, b]$ and differentiable on the open interval $(a, b)$, then there exists at least one $c$ in the open interval $(a, b)$ such that $f(b)-f(a)=f^{\prime}(c)(b-a)$.

From the graph of $f(x)=\dfrac{((x+3)(x+1)(x-2))}{x+1}$ (in red) we see that $f$ is discontinuous (and not differentiable) at $x=1$. The mean value theorem does not apply since $f(x)$ is not continuous on $[-4,2]$ (and also not differentiable on $(-4,2)$).

The secant line (in blue) having slope $-1$, is also shown on the graph. Notice that there is no point on the curve at which the tangent line is parallel to this secant line.

![The function is a parabola with x-intercepts at negative 3 and 2. There is an open circle on the function at x equals negative 1. The secant has a y-intercept at 2.](../../../assets/cemc/calculus-and-vectors/07150845-q03-v1-cyu-a.png)

### Question 03—Version 2

Let $f(x)=\dfrac{[(x+5)(x+3)(x+1)]}{x+3}$.

Note that $f(-5)=f(-1)$ but there is no value of $c$ in $(-5,1)$ such that $f^{\prime}(c)=0$.

Why does this not contradict Rolle's theorem?

<!-- -->

a.  $f(x)$ has a vertical asymptote.
b.  $f(x)$ is not continuous on $[-5,1]$.
c.  $f(x)$ is always increasing or is always decreasing.
d.  $f(x)$ is not a polynomial.
e.  None of the above.

#### Answer—Version 2

b\. $f(x)$ is not continuous on $[-5,1]$.

#### Feedback—Version 2

**Rolle's theorem:**

If a function $f(x)$ is continuous on a closed interval $[a, b]$, differentiable on the open interval $(a, b)$, and $f(a)=f(b)$, then there exists at least one $c$ in the open interval $(a, b)$ such that $f^{\prime}(c)=0$.

From the graph of $f(x)=\dfrac{[(x+5)(x+3)(x+1)]}{x+3}$, we see that $f(-5)=f(-1)$, but $f(x)$ is discontinuous (and not differentiable) at $x=-3$. Rolle's theorem does not apply since $f(x)$ is not continuous on $[-5,-1]$ (and also not differentiable on $(-5,-1)$).

![The function is a parabola which opens up with vertex at the point negative 3, negative 4. The open circle is at negative 3, negative 4.](../../../assets/cemc/calculus-and-vectors/de4d6dd3-q03-v2.png)

### Question 04

Consider the function $f(x)=8 x^2-4 x-4$ over the interval $-1 \leq x \leq 2$.

<!-- -->

a.  What is the value of $\dfrac{f(2)-f(-1)}{2-(-1)}$?
b.  For what value of $c$ in $(-1,2)$ is $f^{\prime}(c)=\dfrac{f(2)-f(-1)}{2-(-1)}$?

??? success "Answer"

    <!-- -->

    a.  The value of $\dfrac{f(2)-f(-1)}{2-(-1)}$ is $4$.
    b.  The value of $c$ is $\dfrac{1}{2}$.

    **Feedback**

    Since $f(x)=8 x^2-4 x-4$, we have

    $f(2)=8(2)^2-4(2)-4=20$ and $f(-1)=8(-1)^2-4(-1)-4=8$

    and so

    $\dfrac{f(2)-f(-1)}{2-(-1)}=\dfrac{20-(8)}{2-(-1)}=\dfrac{12}{3}=4$.

    Differentiating, we get $f^{\prime}(x)=16 x-4$ and so $f^{\prime}(c)=16 c-4$ for any real number $c$. We solve for the value of $c$ such that

    $f^{\prime}(c)=16 c-4=4$

    and get $\dfrac{1}{2}$. We verify that $c=\dfrac{1}{2}$ is in the open interval $(-1,2)$ as desired.

## Exercises

1.  Find all numbers $c$ that satisfy the conclusion of the mean value theorem for the given function $f(x)$ over the given interval.

    <!-- -->

    a.  $f(x) = x^{3} + 2x + 3$, $\ 0 \leq x \leq 3$
    b.  $f(x) = \sqrt{x}$, $\ 4 \leq x \leq 16$

2.  Let $f(x) = \dfrac{x}{x + 1}$.

    <!-- -->

    a.  Verify that the function $f(x)$ satisfies the two conditions of the mean value theorem over the interval $\left[ -\frac{1}{2}, \frac{1}{2} \right]$.
    b.  Show that the mean value theorem holds for $f(x)$ over $\left[ -\frac{1}{2}, \frac{1}{2} \right]$ by explicitly finding a value of $c$ as guaranteed by the theorem.

3.  For each of the following, use the graph of the function $f(x)$ over the interval $[0, 5]$ to estimate a point $x = c$ satisfying conclusion of the mean value theorem. Support your answer with a sketch. If no such $c$ exists, explain why the mean value theorem does not apply in this case.

    <!-- -->

    a.  ![Graph of x(x-3)(x-5) on the interval 0,5](../../../assets/cemc/calculus-and-vectors/74785138-exercise3a.png)
    b.  ![Graph of 2.5abs(x - 2.5) on the interval 0,5](../../../assets/cemc/calculus-and-vectors/b9fa862a-exercise3b.png)
    c.  ![Graph of -0.2x(x-2)(x-4) on the interval 0,5](../../../assets/cemc/calculus-and-vectors/06e433de-exercise3c.png)
    d.  ![Graph of (x-2.5)^2+1 on the interval 0,5](../../../assets/cemc/calculus-and-vectors/0b275e70-exercise3d.png)

4.  Let $f(x)$ be a differentiable function.

    <!-- -->

    a.  Given that $f'(x) \leq 10$ for all $x$ and that $f(1) = 5$, what is the largest possible value of $f(2)$?
    b.  Assume that $g$ is a differentiable function for all $x$ and satisfies $g(0) = -2$. If $g'(x) \geq 8$ for all values of $x$, determine the smallest possible value of $g(1)$.

5.  Suppose that $g(x)$ is differentiable for all $x$ and that $-5 \leq g'(x) \leq 3$. If $g(0) = 4$, use the mean value theorem to determine the largest and smallest values for $g(2)$.

6.  Let $Q(t) = t^2$. Find a value of $A \neq 1$ such that the average rate of change of $Q(t)$ from $t = 1$ to $t = A$ equals the instantaneous rate of change of $Q(t)$ at $t = 2$.

7.  Let $M$ be a positive real number. Consider $f(x) = 3x^3$ over $0 \leq x \leq M$. Find a value of $c$ in $(0, M)$ at which

    $$
    f'(c) = \dfrac{f(b) - f(a)}{b - a}
    $$

8.  Show that the equation $f(x) = x^3 + 2x - 1 = 0$ has exactly one real root. (Hint: Suppose that $f(x) = 0$ has two real roots $a \lt b$. Show that this contradicts the mean value theorem.)

??? success "Answers"

    1.  <!-- -->

        a.  $c = \sqrt{3}$
        b.  $c = 9$

    2.  <!-- -->

        a.  Proof; see solutions
        b.  $c = -1 + \frac{\sqrt{3}}{2}$

    3.  <!-- -->

        a.  $c \approx 1.2, 4.1$ (wherever a maximum or minimum occurs)
        b.  No such $c$ exists; function is not differentiable at $x = 2.5$ due to a ‘corner’
        c.  $c \approx 0.7, 3.2$
        d.  No such $c$ exists; function is discontinuous at $x = 2.5$

    4.  <!-- -->

        a.  $15$
        b.  $6$

    5.  $-6 \leq g(2) \leq 10$

    6.  $A = 3$

    7.  $c = \dfrac{M}{\sqrt{3}}$

    8.  Proof; see solutions

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The function $f(x)$ is a rational function with one infinite discontinuity at $x = -1$. Since $x = -1$ is not in the given interval, $f(x)$ is continuous over $\left[ -\frac{1}{2}, \frac{1}{2} \right]$. For $x \neq -1$,

            $$
            f'(x) = \frac{(x + 1)(1) - (x)(1)}{(x + 1)^2} = \frac{1}{(x + 1)^2}
            $$

            so $f(x)$ is differentiable at all $x \neq -1$. In particular, $f(x)$ is differentiable over the open interval $\left( -\frac{1}{2}, \frac{1}{2} \right)$. Therefore, $f(x)$ satisfies the two conditions of the mean value theorem.

        b.  The average rate of change over the interval $\left[ -\frac{1}{2}, \frac{1}{2} \right]$ is given by

            $$
            \frac{f \left( \tfrac{1}{2} \right) - f \left( -\tfrac{1}{2} \right)}{\tfrac{1}{2} - \left( -\tfrac{1}{2} \right)}
            $$

            Since

            $$
            \begin{align*} f \left(\frac{1}{2}\right) &= \frac{\frac{1}{2}}{\frac{1}{2} + 1} \\ &= \frac{~\frac{1}{2}~}{\frac{3}{2}} \\ &= \frac{1}{3}\\ \end{align*}
            $$

            $$
            \begin{align*} f \left(-\frac{1}{2}\right) &= \frac{-\frac{1}{2}}{-\frac{1}{2} + 1} \\ &= \frac{-\frac{1}{2}}{\frac{1}{2}} \\ &= -1 \end{align*}
            $$

            we have

            $$
            \frac{f \left( \tfrac{1}{2} \right) - f \left( -\tfrac{1}{2} \right)}{\tfrac{1}{2} - \left( -\tfrac{1}{2} \right)} = \dfrac{\tfrac{1}{3} - (-1)}{1} = \dfrac{4}{3}
            $$

            From part a), $f'(x) = \dfrac{1}{(x + 1)^2}$ for all $x \neq -1$. The mean value theorem guarantees the existence of a value of $c$ such that

            $$
            f'(c) = \frac{1}{(c + 1)^2} = \tfrac{4}{3} \implies (c + 1)^2 = \tfrac{3}{4} \implies c + 1 = \pm \sqrt{\tfrac{3}{4}} \implies c = -1 \pm \frac{\sqrt{3}}{2}
            $$

            Exactly one of these values of $c$ lies in the open interval $\left( -\frac{1}{2}, \frac{1}{2} \right)$, namely $c = -1 + \dfrac{\sqrt{3}}{2}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The mean value theorem guarantees that there exists $x = c$ in $(1, 2)$ such that

            $$
            f'(c) = \dfrac{f(2) - f(1)}{2 - 1} = f(2) - f(1)
            $$

            Rearranging, $f(2) = f'(c) + f(1)$. Since $f(1) = 5$ and $f'(x) \leq 10$ for all $x$, we have

            $$
            \begin{align*} f(2) &= f'(c) + f(1) \\ &\leq 10 + 5 \\ &\leq 15 \end{align*}
            $$

            Therefore, the largest possible value of $f(2)$ is $15$.

        b.  The mean value theorem guarantees that there exists $x = c$ in $(0, 1)$ such that

            $$
            g'(c) = \dfrac{g(1) - g(0)}{1 - 0} = g(1) - g(0)
            $$

            Rearranging, $g(1) = g'(c) + g(0)$. Since $g(0) = -2$ and $g'(x) \geq 8$ for all $x$, we have

            $$
            \begin{align*} g(1) &= g'(c) + g(0) \\ &\geq 8 + (-2) \\ &\geq 6 \end{align*}
            $$

            Therefore, the smallest possible value of $g(1)$ is $6$.

    5.  There is no solution provided for this question.

    6.  The average rate of change is given by $\dfrac{Q(A) - Q(1)}{A - 1} = \dfrac{A^2 - 1}{A - 1} = \dfrac{(A + 1)(A - 1)}{A - 1} = A + 1$ since $A \neq 1$. The instantaneous rate of change is given by $Q'(t) = 2t$; at $t = 2$, $Q'(2) = 4$. Thus,

        $$
        \begin{align*} Q'(c) &= \dfrac{Q(A) - Q(1)}{A - 1} \\ 4 &= A + 1 \\ A &= 3 \end{align*}
        $$

        Therefore, the value of $A$ is $3$.

    7.  There is no solution provided for this question.

    8.  Note that every cubic function has at least one real root. Since $f(0) = -1, f(1) = 2$, and $f(x)$ is continuous for all $x$, we must have $f(a) = 0$ for some $0 \leq a \leq 1$; that is, $f(x) = 0$ has at least one root at $x = a$.

        Suppose that $f(x)$ has another root at $x = b \neq a$. Interchange $a$ and $b$ so that $a \lt b$. Then, since $f$ is continuous on $[a, b]$ and differentiable on $(a, b)$, the mean value theorem states that there exists $c \in (a, b)$ such that

        $$
        f'(c) = \dfrac{f(b) - f(a)}{b - a} = \dfrac{0 - 0}{b - a} = 0
        $$

        since $b \neq a$. But $f'(x) = 3x^2 + 2 \gt 0$ for all $x$, so no such $c$ can exist. This contradicts the mean value theorem. Therefore, $f(x) = 0$ cannot have more than one root.
