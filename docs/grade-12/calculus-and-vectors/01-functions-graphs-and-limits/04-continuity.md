---
title: "Continuity"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/61"
course: "Calculus and Vectors"
---

# Continuity

## Lesson Part 1

### Introduction

In your explorations of functions and their graphs, you will have noticed that the graphs of some functions, from start to end, are made of one unbroken curve, whereas others include breaks within their domain.

The following three graphs demonstrate this idea.

### Functions Having an Unbroken Curve

Let's first look at the function $f(x)=(x+2)^2(x-1)(x-4)$ which has an unbroken curve.

![](../../../assets/cemc/calculus-and-vectors/e9e610cd-funcunbroken.png)

This function is a polynomial function with degree four. And we see that the function's graphed from one edge of the grid to the other with no breaks within its domain. If we were to zoom out on this graph, we would continue to see no breaks along this curve.

Functions that contain **no breaks** along their entire domain are continuous.

As the $x$-values of a continuous function vary, the $y$-values vary continuously and do not jump from one value to another.

If a function is continuous, then it is possible to draw the function's graph from one end of its domain to the other without removing your pencil from the paper.

If this is not possible, then the graph must contain breaks.

### Functions with Breaks

Let's now look at a few functions that contain breaks within their domain. The first function that I want you to consider is a piecewise function.

$$
\begin{align*} f(x) &= \begin{cases} x+3 &\text{for } x \lt 1 \\ (x-2)^2+1 &\text{for } x\geq 1 \end{cases} \end{align*}
$$

![](../../../assets/cemc/calculus-and-vectors/158d0a32-piece_2.png)

Here, the piecewise function is made of two parts, the first part being linear and the second part being quadratic. When we look at the graph, we notice that the linear function and the quadratic function are not connected when $x = 1$. The first part of $f(x)$ has an open circle at $y=4$ because $x$ is strictly less than $1$. The second part has a closed circle at $y=2$ because $x$ can be equal to $1$. We refer to this type of break as a jump discontinuity, since we are jumping from a $y$ value of $4$ to a $y$ value of $2$ as we move from left to right along $f(x)$.

The second function is a rational function.

$$
\begin{align*}f(x) &= \dfrac{(x+2)^2}{(x-1)(x-4)}\end{align*}
$$

![](../../../assets/cemc/calculus-and-vectors/47f4aa06-funcbreak.png)

This rational function has a vertical asymptote at $x = 1$ and $x = 4$. In this case, this function has an infinite discontinuity, meaning that the values of the function around the vertical asymptote are approaching positive or negative infinity as we get closer and closer to the vertical asymptote.

A function that is not continuous, at a particular value let's say $x=a$, is referred to as discontinuous at $a$.

The point, $a$, is known as a point of discontinuity.

### Definition

Let's now take some time to define what it means to be continuous and what it means to be discontinuous.

A function, $f(x)$, is continuous at $x=a$ if $\displaystyle \lim_{x\to a} f(x)=f(a)$, meaning that as we approach the value $a$ from the left side and the right side, we are approaching the same value for $f(x)$ and this value is the same value as $f(a)$.

For this definition to be satisfied, the following three conditions must hold.

<!-- -->

1.  $f(a)$ must exist.
2.  $\displaystyle \lim_{x\to a} f(x)$ must exist.
3.  $\displaystyle \lim_{x\to a} f(x)=f(a)$.

## Lesson Part 2

### Types of Discontinuity

#### Removable Discontinuities

Let's now explore through some of the different types of discontinuities. Let's begin by looking at removable discontinuities. You may have seen these in previous courses.

Some functions may contain removable discontinuities (sometimes commonly referred to as holes or missing points) in their graphs.

For example, holes occur when a rational function has an equal factor in its numerator and denominator that can be cancelled.

Here is an example.

Consider the rational function, $f(x)=\dfrac{(2x-5)(x+3)}{(2x-5)(x-1)}$.

![A graph of f of x containing a vertical asymptote at x = 1.](../../../assets/cemc/calculus-and-vectors/849805e8-removable.png)

This function has a hole at $x=\dfrac{5}{2}$ since we see in the equation that the factor $2x - 5$ is in the numerator and also in the denominator.

On its graph, we see a missing point within the domain of $f(x)$ at $x=\dfrac{5}{2}$.

Note that $\displaystyle \lim_{x\to 5/2}f(x)$ exists, since we can approach the value $x=\dfrac{5}{2}$ from the left and right sides.

Here, $\displaystyle \lim_{x\to 5/2} f(x) = \dfrac{11}{3}$.

However, $f\left (\dfrac{5}{2}\right )$ does not exist because when $x=\dfrac{5}{2}$, $f(x)$ has the indeterminate form $f(x)=\dfrac{0}{0}$. This is the reason why a hole appears in the graph of $f(x)$.

#### Vertical Asymptotes

The second kind of discontinuity that I'd like us to look at are vertical asymptotes. Rational functions can also have vertical asymptotes.

Let's consider the function that we just looked at for holes.

![](../../../assets/cemc/calculus-and-vectors/849805e8-removable.png)

The function, $f(x)=\dfrac{(2x-5)(x+3)}{(2x-5)(x-1)}$, can be simplified, for $x\neq \dfrac{5}{2}$.

We can cancel the equal factor $(2x-5)$ from the numerator and the denominator of $f(x)$ to give

$$
f(x)=\dfrac{x+3}{x-1}
$$

However, we must remember to place a restriction on its domain, so we must explicitly state that $x\neq \dfrac{5}{2}$.

Once $f(x)$ has been completely simplified, any factor of $x-a$ that remains in the denominator will produce a vertical asymptote at $x=a$.

When we look at this function the factor in the denominator is $x - 1$. Therefore, the simplified function, $f(x)=\dfrac{x+3}{x-1}$, has a vertical asymptote at $x=1$.

We say that $f(x)$ has an infinite discontinuity at $x=1$ since the graph of $f(x)$ approaches negative infinity from the left side of the vertical asymptote and positive infinity from the right side of the vertical asymptote.

#### Jump Discontinuities

The next type of discontinuity that we'll look at are jump discontinuities. We have already seen a jump discontinuity in the introduction of this module. Piecewise functions often have jump discontinuities.

Consider the function,

$$
\begin{align*} f(x) &= \begin{cases} x^2+1 &\text{for } x \leq 1 \\ x &\text{for }x\gt 1 \end{cases} \end{align*}
$$

![The piecewise function f of x with a closed circle at y=2 and an open circle at y=1.](../../../assets/cemc/calculus-and-vectors/9aea39df-piece_1.png)

$f(x)$ is made up of two different parts, the first part being quadratic and the second part being linear. When we graph the two parts of $f(x)$, we see that the quadratic part does not connect to the linear part.

Tracing $f(x)$ from the left side to the right side, we see $\displaystyle \lim_{x\to 1^-} f(x) =2$.

However, at $x = 1$, the values of $f(x)$ jump from $y=2$ downwards to a value very close to $y=1$.

Now, we notice on the linear part of $f(x)$ there is an open circle at the end of the line. We use an open circle to denote a point that is not a part of the function.

Beginning on the left side of the grid, $f(x)$ is continuous until the point where $x=1$ and $f(1)=2$.

We say that there is a jump discontinuity at $x=1$.

After this point of discontinuity, $f(x)$ is continuous for $x\gt 1$.

### Check Your Understanding A

#### Question

$\displaystyle f(x)= \begin{cases} 3x - 108 & \text { if } x \leq 5 \\ -4 x^2-2 x-2 & \text { if } x \gt 5 \end{cases}$

Is the function continuous?

??? success "Answer"

    No, the function is discontinuous at $x=5$.

    **Feedback**

    Since every polynomial is continuous on its domain, we only need to check for continuity at $x=5$ where the formula for the function changes.

    Evaluating both one-sided limits at $x=5$ we find:

    $\displaystyle \lim _{x \to 5^{-}} f(x) = -112$, and $\displaystyle \lim _{x \to 5^{+}} f(x)=-93$

    Since the one-sided limits are not equal, the limit as $x$ approaches $5$ does not exist. Therefore the function is discontinuous at $5$.

#### Restricted Domain

Some functions have a restricted domain, meaning that their domain is not the set of real numbers.

For example, consider the function $f(x)=\sqrt{x}$. Its domain is $\{x\in\mathbb{R} \mid x\geq 0\}$.

![](../../../assets/cemc/calculus-and-vectors/74cb4551-rootpos.png)

This function does not exist for $x\lt 0$; however, it is continuous for $x\gt 0$.

We say that $f(x)$ is continuous from the right at $x=0$ since $\displaystyle \lim_{x\to 0^+} \sqrt{x}$ exists and equals $f(0)$.

Similarly, the function $g(x)=\sqrt{-x}$ is defined only for $x\leq 0$ and is continuous from the left at $x=0$.

![](../../../assets/cemc/calculus-and-vectors/830b3546-rootneg.png)

#### Oscillating Discontinuities

The last type of discontinuity that we're going to look at is an oscillating discontinuity. There are functions whose $y$-values oscillate infinitely often within a finite interval.

Consider the function $f(x)=\sin \left ( \dfrac{1}{x}\right )$.

![The function sin open bracket 1 over x closed bracket oscillates from y= negative 1 to y=1 infinitely many times near x=0.](../../../assets/cemc/calculus-and-vectors/75dbafe1-oscillating.png)

As $x\to 0$, the graph of $f(x)$ oscillates too often in any interval about $x=0$ for $\displaystyle \lim_{x\to 0} f(x)$ to exist.

Also, if we try to evaluate $f(0)$, we have $\sin \left (\dfrac{1}{0}\right )$, which is undefined. If we were to zoom in on this graph, we would continue to see $f(x)$ oscillating around when $x = 0$.

### Check Your Understanding B

#### Question

Let $f(x)=\dfrac{3 x+3}{(-x-1)(-8 x-5)}$

<!-- -->

a.  List all values of $x$ at which $f(x)$ is discontinuous.

b.  What type of discontinuity does $f(x)$ have? Select all that apply.

    <!-- -->

    i.  Jump discontinuity
    ii. Infinite discontinuity
    iii. Removable discontinuity
    iv. Restricted domain

??? success "Answer"

    <!-- -->

    a.  $f(x)$ is discontinuous at $x = -1$ and $x = -\dfrac{5}{8}$

    b.  <!-- -->

        ii. Infinite discontinuity
        iii. Removable discontinuity

    **Feedback**

    Since there is a factor of $-8x-5$ in the denominator that does not cancel with a factor in the numerator, $f(x)$ has an infinite discontinuity at $x=-\dfrac{5}{8}$.

    Since there is a factor of $-x-1$ in the denominator that cancels with a factor in the numerator, $f(x)$ has a removable discontinuity at $x=-1$.

## Lesson Part 3

### Functions That Are Continuous Everywhere

There are some known functions that are always continuous for their entire domain. You have seen some of these in your previous learning of mathematics. Let's first look at a polynomial function $f(x) = x^5 - 2x^4 - 3x^3 + 4x^2 + 4x$. Polynomial and exponential functions are continuous for all $x\in\mathbb{R}$.

![](../../../assets/cemc/calculus-and-vectors/51a1f306-polynomialfunction.png)

This polynomial function can be traced from one edge of the grid to the other, and so we know it is continuous. Again, if we were to zoom out on this polynomial function, we would see that $f(x)$ is continuous for all real values of $x$.

Consider the exponential function $f(x)=2^x + 1$.

![](../../../assets/cemc/calculus-and-vectors/eb4fb599-exponentialfunction.png)

Exponential functions are also continuous for all real values. We can still trace the graph of $f(x)$ from one edge of the grid to the other without removing our pencil. Again, if we were to zoom out on this grid, we would see that this is always the case.

Notice there is a horizontal asymptote at $y=1$, but this does not affect the continuity of the function.

The absolute value function is also continuous everywhere for all $x\in\mathbb{R}$.

![The absolute value function abs open bracket x closed bracket is continuous.](../../../assets/cemc/calculus-and-vectors/27043553-absolutefunction.png)

We could trace the absolute value function from the left side of the grid to the right side of the grid without removing our pencil from the paper.

Notice that the corner at $x=0$ does not affect the continuity of the function.

The trigonometric functions $\sin(x)$ and $\cos(x)$ are also continuous everywhere for all $x\in\mathbb{R}$.

Let's look at the graph of $\sin(x)$.

![](../../../assets/cemc/calculus-and-vectors/4a147712-sine.png)

We can trace this curve from the left side of the grid to the right side, again without removing our pencil from the paper.

![](../../../assets/cemc/calculus-and-vectors/efa34b75-cosine.png)

Similarly, $\cos(x)$ is also continuous.

Now, not all trigonometric functions are continuous for all real values of $x$. Consider the graph of $\tan(x)$. $\tan(x)$ has vertical asymptotes within its domain. On your own, explore the graphs of $\tan(x)$ and the reciprocal trigonometric functions, such as $\csc(x)$, $\sec(x)$, and $\cot(x)$ to determine their continuity. Are these graphs continuous, or do they have discontinuities within their domain?

### Check Your Understanding C

#### Question

Find the value of the constant $c$ such that the given function $f(x)$ is continuous on $(-\infty,+\infty)$.

$\displaystyle f(x)=\left\{\begin{array}{l} c x^2+5 x, x \leq 1 \\ x^3-c x, x \gt 1 \end{array}\right.$

??? success "Answer"

    $c=-2$

    **Feedback**

    $f$ is continuous on $(-\infty, 1)$ and $(1,+\infty)$. We need to find a value for $c$ that makes $f(x)$ continuous at $x=1$.

    Now, $\displaystyle \lim_{x \rightarrow 1^{-}} f(x)=\lim _{x \rightarrow 1^{-}} c x^2+5 x = c(1)^2+5(1)$

    and $\displaystyle \lim _{x \rightarrow 1^{+}} f(x)=\lim _{x \rightarrow 1^{+}} x^3-c x = 1^3-c(1)$.

    So $f$ is continuous if and only if $c+5=-c+1$. Solving we find $c=-2$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 02 |
| Lesson Part 2: Check Your Understanding B | Question 05—Version 1 |
| Lesson Part 3: Check Your Understanding C | Question 04 |

## Review

### Question 01—Version 1

Consider the graph of a function $f(x)$ and select the correct phrase to complete the sentence given below.

![The polynomial function f of x has a hole at x equals 1.](../../../assets/cemc/calculus-and-vectors/7283dfee-1a-question.png)

At $x=1$, the function $f(x)$

<!-- -->

a.  has a jump discontinuity.
b.  has an infinite discontinuity.
c.  has an oscillating discontinuity.
d.  is continuous from the right.
e.  has a removable discontinuity.
f.  is continuous.

#### Answer—Version 1

<!-- -->

e.  has a removable discontinuity.

#### Feedback—Version 1

On the graph, there is missing point within the domain of $f(x)$ at $x=1$. Furthermore, $\displaystyle \lim_{x \to 1} f(x)$ exists, since as we approach the value of $x=1$ from the left and right sides, $f(x)$ approaches $1$.

Therefore, $f(x)$ has a removable discontinuity at $x=3$.

### Question 01—Version 2

Consider the graph of a function $f(x)$ and select the correct phrase to complete the sentence given below.

![The square root function f of x originates at x equals 2 and increases as x increases.](../../../assets/cemc/calculus-and-vectors/76e25a8e-1b-question.png)

At $x=2$, the function $f(x)$

<!-- -->

a.  has a jump discontinuity.
b.  has an infinite discontinuity.
c.  has an oscillating discontinuity.
d.  is continuous from the right.
e.  has a removable discontinuity.
f.  is continuous.

#### Answer—Version 2

<!-- -->

d.  is continuous from the right.

#### Feedback—Version 2

This function does not exist for $x \lt 2$; however, it is continuous for $x \gt 2$.

Therefore, $f(x)$ is continuous from the right at $x=-1$.

### Question 01—Version 3

Consider the graph of a function $f(x)$ and select the correct phrase to complete the sentence given below.

![The piecewise function f of x, the first part of f of x ends in a dot at the point (2, -2), the second piece originates from a hole at the point (2, 1).](../../../assets/cemc/calculus-and-vectors/b0360ab6-1c-question.png)

At $x=2$, the function $f(x)$

<!-- -->

a.  has a jump discontinuity.
b.  has an infinite discontinuity.
c.  has an oscillating discontinuity.
d.  is continuous from the right.
e.  has a removable discontinuity.
f.  is continuous.

#### Answer—Version 3

<!-- -->

a.  has a jump discontinuity.

#### Feedback—Version 3

Tracing $f(x)$ from the left side to the right side, we see $\displaystyle \lim_{x \to 2^{-}} f(x) = -2$.

However, for $x$ slightly greater than $2$, the value of $f(x)$ jumps to approximately $1$.

Therefore, $f(x)$ has a jump discontinuity at $x=2$.

### Question 01—Version 4

Consider the graph of a function $f(x)$ and select the correct phrase to complete the sentence given below.

![The function f of x has a vertical asymptote at x equals negative 1.](../../../assets/cemc/calculus-and-vectors/e0348a1d-1d-question.png)

At $x=-1$, the function $f(x)$

<!-- -->

a.  has a jump discontinuity.
b.  has an infinite discontinuity.
c.  has an oscillating discontinuity.
d.  is continuous from the right.
e.  has a removable discontinuity.
f.  is continuous.

#### Answer—Version 4

<!-- -->

b.  has an infinite discontinuity.

#### Feedback—Version 4

Note that $f(x)$ has a vertical asymptote at $x=-1$.

Therefore, $f(x)$ has an infinite discontinuity at $x=-1$.

### Question 01—Version 5

Consider the graph of a function $f(x)$ and select the correct phrase to complete the sentence given below.

![The function f of x oscillates between y equals -9 and y equals 9 around x equals 3.](../../../assets/cemc/calculus-and-vectors/e8547eda-1e-question.png)

At $x=3$, the function $f(x)$

<!-- -->

a.  has a jump discontinuity.
b.  has an infinite discontinuity.
c.  has an oscillating discontinuity.
d.  is continuous from the right.
e.  has a removable discontinuity.
f.  is continuous.

#### Answer—Version 5

<!-- -->

c.  has an oscillating discontinuity.

#### Feedback—Version 5

As $x \to 3$, the graph of $f(x)$ oscillates too often in any interval about $x=3$ for $\displaystyle \lim_{x \to 3} f(x)$ to exist.

Therefore, $f(x)$ has an oscillating discontinuity at $x=3$.

### Question 02

$\displaystyle f(x)= \begin{cases} 3x - 108 & \text { if } x \leq 5 \\ -4 x^2-2 x-2 & \text { if } x \gt 5 \end{cases}$

Is the function continuous?

??? success "Answer"

    No, the function is discontinuous at $x=5$.

    **Feedback**

    Since every polynomial is continuous on its domain, we only need to check for continuity at $x=5$ where the formula for the function changes.

    Evaluating both one-sided limits at $x=5$ we find:

    $\displaystyle \lim _{x \to 5^{-}} f(x) = -112$, and $\displaystyle \lim _{x \to 5^{+}} f(x)=-93$

    Since the one-sided limits are not equal, the limit as $x$ approaches $5$ does not exist. Therefore the function is discontinuous at $5$.

### Question 03

$f(x)= \begin{cases}-3 x+1, & \text { if } x \leq 0 \\ 3 x+2, & \text { if } 0 \lt x \leq 5 \\ 4 x-4, & \text { if } x\gt 5\end{cases}$

Find all values of $x$ at which the given function $f(x)$ is discontinuous.

??? success "Answer"

    $f(x)$ is discontinuous at $x = 0$ and $x = 5$.

    **Feedback**

    Since every polynomial is continuous on its domain, we only need to check for continuity at $x=0$ and $x=5$, where the formula for the function changes.

    $\displaystyle \lim _{x \rightarrow 0^{-}} f(x) = \lim _{x \rightarrow 0^{-}}-3 x+1=1$

    $\displaystyle \lim _{x \rightarrow 0^{+}} f(x)=\lim _{x \rightarrow 0^{+}} 3 x+2=2$

    Since the left- and right-hand limits are not equal, the limit at $x$ approaches $0$ does not exist. Therefore the function is discontinuous at $x=0$.

    $\displaystyle \lim _{x \rightarrow 5^{-}} f(x) = \lim _{x \rightarrow 5^{-}} 3 x+2 = 17$

    $\displaystyle \lim _{x \rightarrow 5^{+}} f(x) = \lim _{x \rightarrow 5^{+}} 4 x-4 = 16$

    Since the left- and right-hand limits are not equal, the limit as $x$ approaches $5$ does not exist. Therefore the function is discontinouous at $x=5$.

    We conclude that the given function is discontinuous at $x=0$ and $x=5$.

### Question 04

Find the value of the constant $c$ such that the given function $f(x)$ is continuous on $(-\infty,+\infty)$.

$\displaystyle f(x)=\left\{\begin{array}{l} c x^2+5 x, x \leq 1 \\ x^3-c x, x \gt 1 \end{array}\right.$

??? success "Answer"

    $c=-2$

    **Feedback**

    $f$ is continuous on $(-\infty, 1)$ and $(1,+\infty)$. We need to find a value for $c$ that makes $f(x)$ continuous at $x=1$.

    Now, $\displaystyle \lim_{x \rightarrow 1^{-}} f(x)=\lim _{x \rightarrow 1^{-}} c x^2+5 x = c(1)^2+5(1)$

    and $\displaystyle \lim _{x \rightarrow 1^{+}} f(x)=\lim _{x \rightarrow 1^{+}} x^3-c x = 1^3-c(1)$.

    So $f$ is continuous if and only if $c+5=-c+1$. Solving we find $c=-2$.

### Question 05—Version 1

Let $f(x)=\dfrac{3 x+3}{(-x-1)(-8 x-5)}$

<!-- -->

a.  List all values of $x$ at which $f(x)$ is discontinuous.

b.  What type of discontinuity does $f(x)$ have? Select all that apply.

    <!-- -->

    i.  Jump discontinuity
    ii. Infinite discontinuity
    iii. Removable discontinuity
    iv. Restricted domain

#### Answer—Version 1

<!-- -->

a.  $f(x)$ is discontinuous at $x = -1$ and $x = -\dfrac{5}{8}$.

b.  <!-- -->

    ii. Infinite discontinuity
    iii. Removable discontinuity

#### Feedback—Version 1

Since there is a factor of $-8x-5$ in the denominator that does not cancel with a factor in the numerator, $f(x)$ has an infinite discontinuity at $x=-\dfrac{5}{8}$.

Since there is a factor of $-x-1$ in the denominator that cancels with a factor in the numerator, $f(x)$ has a removable discontinuity at $x=-1$.

### Question 05—Version 2

Let $f(x)=\left\{\begin{array}{lr}-14 x+3 & \text { if } x \leq 5 \\ -2 x^2-4 x-3 & \text { if } x\gt 5\end{array}\right.$

<!-- -->

a.  List all values of $x$ at which $f(x)$ is discontinuous.

b.  What type of discontinuity does $f(x)$ have? Select all that apply.

    <!-- -->

    i.  Jump discontinuity
    ii. Infinite discontinuity
    iii. Removable discontinuity
    iv. Restricted domain

#### Answer—Version 2

<!-- -->

a.  $f(x)$ is discontinuous at $x = 5$.

b.  <!-- -->

    i.  Jump discontinuity

#### Feedback—Version 2

$\displaystyle \lim_{x \to 5^{-}} f(x)=\lim_{x \to 5^{-}}(-14 x+3)=-67$

$\displaystyle \lim _{x \to 5^{+}} f(x)=\lim _{x \to 5^{+}}\left(-2 x^2-4 x-3\right)=-73$

Both one-sided limits exist but are unequal. Therefore $f(x)$ has a jump discontinuity at $x=5$.

## Exercises

1.  Sketch a possible graph of a function with the given properties.

    <!-- -->

    a.  $f(3)$ is undefined and $\displaystyle \lim_{x \rightarrow 3} ~ f(x) = -1$.
    b.  $f(1) = 3$ and $\displaystyle \lim_{x \rightarrow 1} ~ f(x)$ does not exist.
    c.  $f(-1) = 3$ and $\displaystyle \lim_{x \rightarrow -1} ~ f(x) = -3$

2.  Sketch the graph of a function $f$ such that $\displaystyle \lim_{x \rightarrow -1^-} ~ f(x)$ and $\displaystyle \lim_{x \rightarrow -1^+} ~ f(x)$ both exist and are equal, but $f$ is discontinuous at $x = -1$.

3.  ![y=-x+4,x=2;y=x,2x4;y=6 at x=4;y=sqrt(4-(x-6))^2+4,4x6;y=-(1/4)(x-8)^2+3,x=6](../../../assets/cemc/calculus-and-vectors/06bc5aed-exercise-solution3.png) The graph of $y = f(x)$ is shown. Determine whether the function is continuous at the indicated points. State the type of discontinuity (removable, jump, infinite, or none of these).

    <!-- -->

    a.  $x = A$
    b.  $x = B$
    c.  $x = C$
    d.  $x = D$
    e.  $x = E$

4.  Determine the points at which the following functions are discontinuous. Describe the type(s) of discontinuity at the points from the following list: removable, jump, infinite, or none of these.

    <!-- -->

    a.  $f(x) = \dfrac{x^2 + x - 2}{x^2 + 3x + 2}$
    b.  $f(x) = \begin{cases} x + 2 &\text{if } x \leq 3 \\ x &\text{if } x \gt 3 \end{cases}$
    c.  $f(x) = \dfrac{x + 1}{\left \lvert x - 2 \right \rvert}$

5.  Find all values of $x$ for which the given function is continuous.

    <!-- -->

    a.  $f(x) = 2^{x}$
    b.  $f(x) = \dfrac{x^{2}+5}{x^{2}-5x}$
    c.  $f(x) = \dfrac{16x}{x^{2}+16}$
    d.  $f(x) = \sqrt{2x+3}$

6.  Sketch the following piecewise functions and determine whether each function is continuous for all real numbers $x$. Justify your answers.

    <!-- -->

    a.  $f(x) = \begin{cases} x - 2 &\text{if } x \geq 0 \\ -(x+3) &\text{if } x \lt 0 \end{cases}$
    b.  $g(x) = \begin{cases} x + 4 &\text{if } x \leq -1 \\ x^{2} - 2x &\text{if } x \gt -1 \end{cases}$

7.  Your bank account is continuously accruing compounded interest. If you deposit $\$ 500$ into your account at noon, and the amount of money in your account is plotted against time $t$, where $t$ is the number of hours after noon, what type of discontinuity will appear at noon?

8.  <!-- -->

    a.  Find all values of $a$ such that the function

        $$
        f(x) = \begin{cases} x^2 - 4x & \text{ if } x \lt a \\ -4 & \text{ if } x \geq a \end{cases}
        $$

        is continuous for all values of $x$.

    b.  Find all values of $a$ and $b$ such that the function

        $$
        g(x) = \begin{cases} a^2x + 2 &\text{if } x \gt 3 \\ 5 &\text{if } x = 3 \\ x^2 - bx + a &\text{if } x \lt 3 \end{cases}
        $$

        is continuous.

9.  For each of the following sets of properties, sketch a function that satisfies the properties given.

    <!-- -->

    a.  $f(1) = 0$, $\displaystyle \lim_{x \rightarrow 1^-} ~ f(x) = -1$, and $\displaystyle \lim_{x \rightarrow 1^+} ~ f(x) = 1$
    b.  $f(x) = -1$ for $-1 \leq x \leq 3$, $\displaystyle \lim_{x \rightarrow -1^-} ~ f(x) = 0$, and $\displaystyle \lim_{x \rightarrow 3^+} ~ f(x) = 1$

10. For each of the following, sketch the graph of a function $f(x)$ that satisfies the given description.

    <!-- -->

    a.  $f$ is continuous for all $x \neq 2$, and has a removable discontinuity at $x=2$.
    b.  The domain of $f$ is $\{x \mid 0 \leq x \leq 1, x \in \mathbb{R} \}$, $f$ is continuous from the right at $x=0$, continuous on $0 \lt x \lt 1$, and has an infinite discontinuity at $x=1$.
    c.  $f$ is continuous for all $x \neq -1, \frac{1}{2}$, has a removable discontinuity at $x=-1$ and an infinite discontinuity at $x = \frac{1}{2}$.
    d.  $f(2) = -3$, $f$ is continuous for all $x \neq 1,3,$ has a jump discontinuity at $x=3$ and an infinite discontinuity at $x=1$.

11. For each of the descriptions in question 10, find an explicit equation of a function $f(x)$ that satisfies the given description. If possible, try and find a function that is not a piecewise function.

??? success "Answers"

    1.  Answers may vary.

        <!-- -->

        a.  ![Graph of y=x-4,x3; y=3x-8,x3](../../../assets/cemc/calculus-and-vectors/a358651b-answer-solution1a.png)
        b.  ![Graph of y=0.5x+1/2,x1; y=0.5x-2.5,x1; point (1, 2)](../../../assets/cemc/calculus-and-vectors/2af8c575-answer-solution1b.png)
        c.  ![Graph of y=-3,x-1; y=x-2,x-1; point (-1, 3)](../../../assets/cemc/calculus-and-vectors/c25382a7-answer-solution1c.png)

    2.  Answers may vary.\
        ![Graph of constant function y=2 with discontinuity at (-1,2).](../../../assets/cemc/calculus-and-vectors/125af339-answer-solution2.png)

    3.  <!-- -->

        a.  $f$ is continuous at $x = A$.
        b.  $f$ is discontinuous at $x = B$ and it is a removable discontinuity.
        c.  $f$ is discontinuous at $x = C$ and it is a jump discontinuity.
        d.  $f$ is continuous at $x = D$.
        e.  $f$ is discontinuous at $x = E$ and it is an infinite discontinuity.

    4.  <!-- -->

        a.  Infinite discontinuity at $x = -1$\
            Removable discontinuity at $x=-2$
        b.  Jump discontinuity at $x = 3$
        c.  Infinite discontinuity at $x=2$

    5.  <!-- -->

        a.  all $x$
        b.  all $x \neq 0, 5$
        c.  all $x$
        d.  Continuous for $x \gt -\frac{3}{2}$ and continuous from the right at $x = -\frac{3}{2}$

    6.  <!-- -->

        a.  Not continuous.\
            ![Graph of piecewise function described in question; hole at (0,-3), jump discontinuity at x=0](../../../assets/cemc/calculus-and-vectors/f219e8a7-answer-solution6a.png)
        b.  Continuous for all $x$.\
            ![Graph of piecewise function described in question](../../../assets/cemc/calculus-and-vectors/000af11e-answer-solution6b.png)

    7.  Jump discontinuity.

    8.  <!-- -->

        a.  $a = 2$
        b.  $a = 1, b = \frac{5}{3}$ or $a = -1, b = 1$

    9.  Answers may vary.

        <!-- -->

        a.  ![Graph of y=-1,x1;y=1,x1;point (1,0)](../../../assets/cemc/calculus-and-vectors/5514e89d-answer9a.png)
        b.  ![Graph of y=0,x-1;y=-1,-1x3;y=x-2,x3](../../../assets/cemc/calculus-and-vectors/b0c780e5-answer9b.png)

    10. Answers may vary.

        <!-- -->

        a.  ![Graph of y=x with a hole at (0,0)](../../../assets/cemc/calculus-and-vectors/779bf00e-answer-solution10a.png)
        b.  ![Graph of function with endpoint at (0,1), increasing on (0,1), function approaches infinity as x approaches 1](../../../assets/cemc/calculus-and-vectors/17231961-answer-solution10b.png)
        c.  ![Graph of y=1/(x-0.5) + 1 with a hole at (-1,1/3)](../../../assets/cemc/calculus-and-vectors/509181e9-answer-solution10c.png)
        d.  ![Graph of y=3/(x - 1) for x3, y=x for x3, hole at (3,-1.5)](../../../assets/cemc/calculus-and-vectors/a3c4d448-answer-solution10d.png)

    11. Answers may vary.

        <!-- -->

        a.  $f(x) = \dfrac{x^{2}-2x}{x-2}, ~~ g(x) = \begin{cases} x^{2} &\text{if } x \neq 2 \\ 1 &\text{if } x=2 \end{cases}$
        b.  $f(x) = \sqrt{x} + \dfrac{1}{\sqrt{1-x}}, ~~ g(x) = \begin{cases} -2 &\text{if } 0 \leq x \lt \frac{1}{2} \\ \dfrac{1}{x-1} &\text{if } \frac{1}{2} \leq x \lt 1 \\ 2 &\text{if } x =1 \end{cases}$
        c.  $f(x) = \dfrac{x^{2}+x}{2x^{2} + x -1}$
        d.  $f(x) = \begin{cases} \dfrac{3}{1-x} &\text{if } x \lt 3, x \neq 1 \\ x &\text{if } x \leq 3 \end{cases}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  There are many possible solutions. The graph of one possible function, $f(x)$, is shown below.\
        ![Graph of constant function y=2 with an open point at (-1, 2).](../../../assets/cemc/calculus-and-vectors/125af339-answer-solution2.png)\
        Since the given function satisfies $f(x) = 2$ when $x \neq -1$, we have $\displaystyle \lim_{x \rightarrow -1^{-}} f(x) = \lim_{x \rightarrow -1^{+}} f(x) = 2$, but since $f(x)$ is undefined at $x=-1$, the function is discontinuous at $x=-1$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  We have $f(x) = \dfrac{x^2 + x - 2}{x^2 + 3x + 2} = \dfrac{(x - 1)(x + 2)}{(x + 2)(x + 1)}$ and so $f(x)$ is undefined at $x = -2$ and $x = -1$, but continuous everywhere else.

            If $x \neq -2$, then $f(x) = \dfrac{x - 1}{x + 1}$ and so $\displaystyle \lim_{x \rightarrow -2} ~ f(x) = \lim_{x \to -2} ~ \dfrac{x - 1}{x + 1} = -1$. Therefore, $f$ has a removable discontinuity at $x = -2$ (which can be removed by defining $f(-2) = -1$).

            If $x$ is a number just to the right of $-1$, then $f(x) = \dfrac{x - 1}{x + 1} \to \dfrac{-2}{0^+}$ and $\displaystyle \lim_{x \to -1^+} ~ f(x) \to -\infty$. If $x$ is a number just to the left of $-1$, then $f(x) = \dfrac{x - 1}{x + 1} \to \dfrac{-2}{0^-}$ and $\displaystyle \lim_{x \to -1^+} ~ f(x) \to \infty$. Thus $f$ has an infinite discontinuity at $x = -1$.

        b.  The domain of $f(x)$ is $\{x \mid x \in \mathbb{R} \}$. Since $x + 2, x$ are continuous functions, $f$ is continuous for all $x \neq 3$. Since $\displaystyle \lim_{x \to 3^+} ~ f(x) = \lim_{x \to 3^+} ~ (x + 2) = 5$ and $\displaystyle \lim_{x \to 3^-} ~ f(x) = \lim_{x \to 3^-} ~ x = 3$, $\displaystyle \lim_{x \to 3} ~ f(x)$ does not exist, and $f$ has a jump discontinuity at $x = 3$.

        c.  Observe that $f(2)$ is undefined and thus $f$ is discontinuous at $x = 2$.

            If $x \geq 2$, then $\left\lvert x - 2 \right\rvert = x - 2$ and so $f(x) = \dfrac{x + 1}{x - 2}$. So, $f(x)$ is continuous for all $x \gt 2$. Also, $\displaystyle \lim_{x \to 2^+} ~ f(x) = \lim_{x \to 2^+} ~ \dfrac{x + 1}{x - 2} \to \infty$.

            If $x \leq 2$, then $\left\lvert x - 2 \right\rvert = -(x - 2)$ and so $f(x) = \dfrac{x + 1}{-(x - 2)} = \dfrac{x + 1}{2 - x}$. So, $f(x)$ is continuous for all $x \lt 2$. Also, $\displaystyle \lim_{x \to 2^-} ~ f(x) = \lim_{x \to 2^-} ~ \dfrac{x + 1}{2 - x} \to \infty$.

            We conclude that $x$ is discontinuous only at $x = 2$ and it is an infinite discontinuity.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  No\. Since $\displaystyle \lim_{x \rightarrow 0^{+}} f(x) = \displaystyle \lim_{x \rightarrow 0^{+}} (x-2) = -2$, $\displaystyle \lim_{x \rightarrow 0^{-}} f(x) = \displaystyle \lim_{x \rightarrow 0^{+}} -(x+3) = -3$ and $f(0) = -2$, $f$ has a jump discontinuity at $x = 0$.\
            ![Graph of piecewise function described in question; hole at (0,-3), jump discontinuity at x=0](../../../assets/cemc/calculus-and-vectors/f219e8a7-answer-solution6a.png)
        b.  Yes, $f$ is continuous for all $x$. Since $x+4$ and $x^{2}-2x$ are polynomials, $f$ is continuous for all $x \neq -1$. Since $\displaystyle \lim_{x \rightarrow -2^{+}} f(x) = \displaystyle \lim_{x \rightarrow -1^{+}} (x+4) = 3$, $\displaystyle \lim_{x \rightarrow -1^{-}} f(x) = \displaystyle \lim_{x \rightarrow -1^{+}}(x^{2}-2x) = (-1)^{2} +2 = 3$ and $f(-1) = 3$, $f$ is also continuous at $x=-1$.\
            ![Graph of piecewise function described in question](../../../assets/cemc/calculus-and-vectors/000af11e-answer-solution6b.png)

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  By inspection, $f(x) = x^2 - 4x$ for $x \lt a$, which is continuous for all $x$ since it is a polynomial function. Similarly, $f(x) = -4$ for $x \gt a$, which is continuous for all $x$ since it is a constant function. Then $\displaystyle \lim_{x \rightarrow a^-} ~ f(x) = a^2 - 4a$ and $\displaystyle \lim_{x \rightarrow a^+} ~ f(x) = -4 = f(a)$, so we need $a^2 - 4a = -4$ for $f(x)$ to be continuous at $x = a$.

            $$
            \begin{align*} a^2 - 4a &= -4 \\ a^2 - 4a + 4 &= 0 \\ (a - 2)^2 &= 0 \\ a &= 2 \end{align*}
            $$

            Therefore, $f(x)$ is continuous for all $x$ if and only if $a = 2$.

        b.  Since $a^2x + 2$ and $x^2 - bx + a$ are all continuous for any $a$ and $b$, we only need to check continuity at $x = 3$.

            We have $f(3) = 5$, $\displaystyle \lim_{x \to 3^+} ~ f(x) = \lim_{x \to 3^+} ~ (a^2x + 2) = a^2(3) + 2 = 3a^2 + 2$ and $\displaystyle \lim_{x \to 3^-} ~ f(x) = \lim_{x \to 3^-} ~ (x^2 - bx + a) = (3)^2 - 3b + a = a - 3b + 9$, so $f$ is continuous if and only if $3a^2 + 2 = 5 ~~ (1)$ and $a - 3b + 9 = 5 ~~ (2)$.

            From $(1)$, $3a^2 = 3$ and so $a = \pm 1$.

            From $(2)$, $a - 3b + 9 = 5$.\
            If $a = 1$, then $3b = 5$ and $b = \frac{5}{3}$.\
            If $a = -1$, then $3b = 3$ and $b = 1$.

            Therefore, the solutions for $a$ and $b$ are $a = 1, b = \frac{5}{3}$ or $a = -1, b = 1$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Any function that is undefined at $x = 2$ but whose limit exists at $x = 2$ will suffice. One possible solution is:\
            ![Graph of y=x with a hole at (0,0)](../../../assets/cemc/calculus-and-vectors/779bf00e-answer-solution10a.png)
        b.  Any function that is undefined for $x \notin [0, 1]$ with vertical asymptote at $x = 1$ will suffice. One possible solution is:\
            ![Graph of function with endpoint at (0,1), increasing on (0,1), function approaches infinity as x approaches 1](../../../assets/cemc/calculus-and-vectors/17231961-answer-solution10b.png)
        c.  Any function that is undefined at $x = -1, \frac{1}{2}$ but whose limit exists at $x = -1$ and has a vertical asymptote at $x = \frac{1}{2}$ will suffice. One possible solution is:\
            ![Graph of y=1/(x-0.5) + 1 with a hole at (-1,1/3)](../../../assets/cemc/calculus-and-vectors/509181e9-answer-solution10c.png)
        d.  One possible solution is:\
            ![Graph of y=3/(x - 1) for x3, y=x for x3, hole at (3,-1.5)](../../../assets/cemc/calculus-and-vectors/a3c4d448-answer-solution10d.png)

    11. There is no solution provided for this question.
