---
title: "Evaluating Limits Graphically"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/62"
course: "Calculus and Vectors"
---

# Evaluating Limits Graphically

## Lesson Part 1

### Criteria for a Limit to Exist

From the previous module, we have that the term limit asks us to find a value that is approached by $f(x)$ as $x$ approaches $a$, but does not equal $a$.

This value is written as

$$
\lim_{x \to a} f(x)
$$

To consider this limit, $f$ must be defined at all points in some interval around $x=a$, although we do not need the function to actually be defined when $x=a$.

![](../../../assets/cemc/calculus-and-vectors/eafcbf8d-intervalabouta.png)

So notice in the diagram at $a$ there is an open circle. $f(x)$ does not need to be defined at $a$. However, we see that the function $f(x)$, represented by the red line, overlaps the $x$-axis black line for values around $a$.

Now before we learn how to evaluate a limit, we must first see if a limit exists or not. A limit may not always exist at the point $x=a$.

For $\displaystyle\lim_{x \to a} f(x)$ to exist, $f(x)$ must approach the same value as $x$ approaches $a$ from the left, denoted $\displaystyle\lim_{x \to a^{-}} f(x)$, and as $x$ approaches $a$ from the right, denoted $\displaystyle\lim_{x \to a^{+}} f(x)$.

More precisely, for $\displaystyle\lim_{x \to a} f(x)$ to exist, the following three conditions must be met:

<!-- -->

-   $\displaystyle \lim_{x \to a^{-}} f(x)$ must exist,
-   $\displaystyle \lim_{x \to a^{+}} f(x)$ must exist, and
-   $\displaystyle \lim_{x \to a^{-}} f(x) = \lim_{x \to a^{+}} f(x)$.

To begin, we shall explore this concept graphically by examining the behaviour of the graph of $f(x)$ near $x=a$ for a variety of functions.

## Lesson Part 2

### Examples

#### Example 1

##### Left-Hand Limit

The value that $f(x)$ approaches as $x$ moves along the graph from the left side is the left-hand limit.

Consider the graph of $f(x)=x^2$.

To find the left-hand limit of $f(x)$ as $x$ approaches $2$, denoted by $\displaystyle\lim_{x \to 2^-} f(x)$, we begin at a point on the parabola just left of $x=2$.

Let's begin at $x=1.5$.

![](../../../assets/cemc/calculus-and-vectors/380bed3e-quadratic.png)

As we move point $A$ from $1.5, 2.25$ towards an $x$ value that is $2$, we see that $f(x)$ approaches the value $4$. This is denoted by $\displaystyle\lim_{x \to 2^-} f(x) = 4$.

| $x$ | $y$ |
| --- | --- |
| $1.50$ | $2.25$ |
| $1.58$ | $2.49$ |
| $1.64$ | $2.75$ |
| $1.72$ | $3.03$ |
| $1.80$ | $3.31$ |
| $1.88$ | $3.61$ |
| $1.96$ | $3.92$ |
| $2.00$ | $4.00$ |

![f of x showing the movement along the curve as x approaches 2 from the left.](../../../assets/cemc/calculus-and-vectors/7de18f9b-quadraticlefthand.gif)

##### Right-Hand Limit

The value that $f(x)$ approaches as $x$ moves along the graph from the right side is the right-hand limit.

To find the right-hand limit of $f(x)$ as $x$ approaches $2$, denoted by $\displaystyle\lim_{x \to 2^+} f(x)$, we begin at a point on the parabola just right of $x=2$.

Let's begin at $x=2.5$. When $x$ is $2.5$, $f(x)$ is $6.25$.

![](../../../assets/cemc/calculus-and-vectors/3ca4fde8-quadratic2.png)

As $x$ moves along the graph from the right side, we see that $f(x)$ approaches the value $4$.

| $x$ | $y$ |
| --- | --- |
| $2.50$ | $6.25$ |
| $2.42$ | $5.85$ |
| $2.34$ | $5.47$ |
| $2.26$ | $5.11$ |
| $2.18$ | $4.75$ |
| $2.10$ | $4.41$ |
| $2.02$ | $4.08$ |
| $2.00$ | $4.00$ |

![f of x showing the movement along the curve as x approaches 2 from the right.](../../../assets/cemc/calculus-and-vectors/d23f04d2-quadraticrighthand.gif)

Notice how this approach value is the same as when we were approaching from the left.

##### Evaluating the Limit From Both Sides

In conclusion, we're going to now consider the value that we are approaching from both sides. We have seen that the limit exists as we approach the value $x=2$ for $f(x)$ from the left side and the right side. The limit exists because we were able to go to a point nearby to $x=2$ on the left side and the right side, and we were able to approach the value when $x=2$ from both sides.

Also, as $x$ moves along the graph from the left and right sides of $2$, we see that $f(x)$ approaches the value $4$ from both directions.

Therefore, the limit of $f(x)$ from the left side is equal to the limit of $f(x)$ from the right side.

In summary, the following three conditions have been met:

$\displaystyle \lim_{x \to 2^{-}} f(x)$ exists and equals $4$

$\displaystyle \lim_{x \to 2^{+}} f(x)$ exists and equals $4$

$\therefore \displaystyle \lim_{x \to 2^{-}} f(x) = \displaystyle \lim_{x \to 2^{+}} f(x) = 4$

Thus, $\displaystyle \lim_{x \to 2} f(x)$ exists and equals $4$.

Since $f(x)$ approaches the value $4$ from both directions, $\displaystyle\lim_{x \to 2} f(x) = 4$

![f of x showing the movement along the curve as x approaches 2 from both sides.](../../../assets/cemc/calculus-and-vectors/5f57c564-quadraticbothsides.gif)

#### Check Your Understanding A

##### Question

Given the graph of $f(x)=-x-4$, evaluate the following limit:

$\displaystyle\lim _{x \rightarrow 3}-x-4$

![A decreasing linear function which passes through the points (negative 4, 0) and (0, negative 4).](../../../assets/cemc/calculus-and-vectors/213313b1-cyua.png)

??? success "Answer"

    $\displaystyle\lim _{x \rightarrow 3}-x-4=-7$

    **Feedback**

    From the graph, we see that the function $f(x)=-x-4$ approaches $-7$ as $x$ approaches $3$ from the left and from the right.

#### Example 2: Limits of Functions Having Discontinuities

Some functions have discontinuities.\
Let's consider the rational function $f(x)=\dfrac{(x+1)(x-4)(x-5)}{2(x-5)}$.

This function has a removable discontinuity when $x = 5$. We know that since it has an equal factor $x - 5$ in the numerator and the denominator of this rational function.

Since $f$ is defined for all $x \neq 5$, there is a “hole” in the graph at $x=5$ because this discontinuity is removable.

![A graph showing the quadratic function f of x with a hole at x=5.](../../../assets/cemc/calculus-and-vectors/24a36c5a-quadraticwithhole.png)

Now, let's consider the left side limit. We can approach the value $x = 5$ along the curve from the left side. As $x$ approaches $5$ from the left side, the limit of $f(x)$ approaches $3$.

$$
\begin{align*} & \lim_{x \to 5^-} f(x) = 3 \\ & \ \uparrow \\ & \text{as } x \text{ appproaches } \\ & 5 \text{ from the left.} \end{align*}
$$

![A graph of f(x) showing the movement along the curve as x approaches 5 from the left.](../../../assets/cemc/calculus-and-vectors/832ff824-quadraticwithholeleft.gif)

We can also approach $x = 5$ along the curve from the right side. The limit of $f(x)$ as $x$ approaches $5$ from the right side is also $3$.

$$
\begin{align*} & \lim_{x \to 5^+} f(x) = 3 \\ & \ \uparrow \\ & \text{as } x \text{ appproaches } \\ & 5 \text{ from the right} \end{align*}
$$

![A graph of f(x) showing the movement along the curve as x approaches 5 from the right.](../../../assets/cemc/calculus-and-vectors/16f51cef-quadraticwithholeright.gif)

In summary, the following three conditions have been met:

$\displaystyle \lim_{x \to 5^{-}} f(x)$ exists and equals $3$

$\displaystyle \lim_{x \to 5^{+}} f(x)$ exists and equals $3$

$\therefore \displaystyle \lim_{x \to 5^{-}} f(x) = \displaystyle \lim_{x \to 5^{+}} f(x) = 3$

Thus, $\displaystyle \lim_{x \to 5} f(x)$ exists and equals $3$.

![A graph of f(x) showing the movement along the curve as x approaches 5 from both sides.](../../../assets/cemc/calculus-and-vectors/49818371-quadraticwithholeboth.gif)

#### Example 3: Limits of Piecewise Functions

A function may also have a jump discontinuity. Let's consider the piecewise function

$$
f(x) = \begin{cases} ~~~~3 & \textrm{for } x \leq 1 \\ (x-2)^2+1 & \textrm{for } x \gt 1 \end{cases}
$$

that has a jump discontinuity at $x=1$.

![The first part of the function has a closed circle at x=1, the second part has an open circle at x=1.](../../../assets/cemc/calculus-and-vectors/c3439678-piecewisefunction.png)

The limit of $f(x)$ as $x$ approaches $1$ from the left side is $3$.

$$
\lim_{x \to 1^{-}} f(x) = 3
$$

![A graph of f(x) showing the movement along the curve as x approaches 1 from the left.](../../../assets/cemc/calculus-and-vectors/55024fab-piecewisefunctionleft.gif)

The limit of $f(x)$ as $x$ approaches $1$ from the right side is $2$.

$$
\lim_{x \to 1^{+}} f(x) = 2
$$

![A graph of f(x) showing the movement along the curve as x approaches 1 from the right.](../../../assets/cemc/calculus-and-vectors/a92114b3-piecewisefunctionright.gif)

In summary,

$\displaystyle \lim_{x \to 1^{-}} f(x)$ exists and equals $3$

$\displaystyle \lim_{x \to 1^{+}} f(x)$ exists and equals $2$

$\therefore \displaystyle \lim_{x \to 1^{-}} f(x) \neq \lim_{x \to 1^{+}} f(x)$

Since $f(x)$ does not approach the same value in both directions as $x$ approaches $1$, this limit does not exist.

$$
\lim_{x \to 1} f(x) \text{ does not exist}
$$

![A graph of f(x) showing the movement along the curve as x approaches 1 from both sides.](../../../assets/cemc/calculus-and-vectors/f1352907-piecewisefunctionboth.gif)

#### Check Your Understanding B

##### Question

Given the function:

$f(x)= \begin{cases}\dfrac{1}{-3 x-5} & \text { if } x \leq 2 \\ \dfrac{1}{3 x-9} & \text { if } x\gt 2\end{cases}$

Evaluate the following limits:

<!-- -->

a.  $\displaystyle\lim _{x \rightarrow 2^{-}} f(x)$
b.  $\displaystyle\lim _{x \rightarrow 2^{+}} f(x)$
c.  $\displaystyle\lim _{x \rightarrow 2} f(x)$

??? success "Answer"

    <!-- -->

    a.  $\displaystyle\lim _{x \rightarrow 2^{-}} f(x) = -1/11$
    b.  $\displaystyle\lim _{x \rightarrow 2^{+}} f(x) = -1/3$
    c.  $\displaystyle\lim _{x \rightarrow 2} f(x) \ \text{DNE}$

    **Feedback**

    As $x$ approaches $2$ from the left, the function $f(x)$ approaches the value $-1/11$.

    As $x$ approaches $2$ from the right, the function $f(x)$ approaches the value $-1/3$.

    The limit as $x$ approaches $2$ exists if and only if these two one-sided limits are equal.

    ![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/099532f0-cyub.png)

    **Image Description:** You may note that the graph of this piecewise function contains $x = 2$ and appears as a concave down function bounded between two vertical asymptotes, having a horizontal asymptote at $y=0$. Upon inspection, there is a discontinuity near the point $(2, 0)$.

#### Example 4: Limits of Rational Functions

The last type of discontinuity that we will look at is a vertical asymptote. Let's consider the rational function $f(x)=\dfrac{1}{x-3}$, which has a vertical asymptote of $x=3$.

![A graph showing a rational function with a vertical asymptote at x=3.](../../../assets/cemc/calculus-and-vectors/ab9f6fd3-rationalfunction.png)

Before we investigate this limit, let's consider the behaviour of the following important quotients.

Let's think about the value of $g(x)=\dfrac{1}{x}$ as $x \to 0^{-}$, by considering the value of the following quotients:

A possible value for $x$ could be negative $0.1$.

$$
g(-0.1) = \frac{1}{-0.1} = -10
$$

A closer value of $x$ to $0$ on the left side would be be negative $0.01$.

$$
g(-0.01) = \frac{1}{-0.01} = -100
$$

Getting closer, we could have a value of $x$ of negative $0.001$.

$$
g(-0.001) = \frac{1}{-0.001} = -1000
$$

As $x$ approaches $0$ from the left side, we see that $g(x)$, which equals $1$ over $x$, becomes a larger and larger negative value. So really $g(x)$ is approaching negative infinity.

So, as $x \to 0^{-}$, $g(x)=\dfrac{1}{x} \to -\infty$.

Similarly, let's think about the value of $g(x)=\dfrac{1}{x}$ as $x \to 0^{+}$, by considering the value of the following quotients:

So we could start at the value $x$ is equal to $0.1$.

$$
g(0.1)=\frac{1}{0.1}=10
$$

When $x$ equals $0.01$,

$$
g(0.01)=\frac{1}{0.01}=100
$$

When $x$ is equal to $0.001$,

$$
g(0.001)=\frac{1}{0.001}=1000
$$

As $x$ approaches $0$ from the right side, the value of $g(x)$, which is $1$ over $x$, becomes a larger and larger positive value. In other words, it approaches positive infinity.

So, as $x \to 0^{+}$, $g(x)=\dfrac{1}{x} \to +\infty$.

Now let's apply this knowledge of quotients to the function $f(x)=\dfrac{1}{x-3}$.

As $x$ approaches $3$ from the left side, $f(x)=\dfrac{1}{\text{a small negative number}}$.

So, $f(x)$ approaches $-\infty$ as $x$ approaches $3$ from the left side.

Let's use limits to symbolically represent this as $\displaystyle\lim_{x \to 3^{-}} f(x) \to -\infty$.

![A graph of f of x showing the movement towards negative infinity along the curve as x approaches 3 from the left.](../../../assets/cemc/calculus-and-vectors/19e44911-rationalfunctionleft.gif)

Notice here we didn't use equals negative infinity. Infinity is not a value that we can equal, but it is, of course, a value that we can approach.

Similarly, as $x$ approaches $3$ from the right side, $f(x)=\dfrac{1}{\text{a small positive number}}$.

So, $f(x)$ approaches $+\infty$ as $x$ approaches $3$ from the right side.

Again, we can use limits to symbolically represent this as $\displaystyle\lim_{x \to 3^{+}} f(x) \to +\infty$.

![A graph of f of x showing the movement towards positive infinity along the curve as x approaches 3 from the right.](../../../assets/cemc/calculus-and-vectors/cb3a0eb6-rationalfunctionright.gif)

In summary,the limit as $x$ approaches $3$ from the left side of $f(x)$ does not exist since as $x$ approaches $3$ from the left side, $f(x)$ does not approach a particular value. It approaches, instead, negative infinity.

$\displaystyle \lim_{x \to 3^{-}} f(x)$ does not exist

Also, the limit as $x$ approaches $3$ from the right side does not exist since $f(x)$ approaches positive infinity.

$\displaystyle \lim_{x \to 3^{+}} f(x)$ does not exist

Since $f(x)$ does not have a left or right side limit, the limit does not exist (DNE). Symbolically we can represent this as $\displaystyle\lim_{x \to 3} f(x) \text{ DNE}$.

![A graph of f of x showing the movement along the curve as x approaches 3 from both sides.](../../../assets/cemc/calculus-and-vectors/822c81bd-rationalfunctionboth.gif)

#### Check Your Understanding C

##### Question

Examine the following graph of $f(x)$, and evaluate the limits given below.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/783aa65a-cyuc.png)

**Image Description:** The graph shows a piecewise function. The first piece shows a parabola which opens downwards emerging from the bottom of the graph before reaching the vertex at $(-4, -1)$, it stops at an open circle at $(-1, -10)$. The next piece begins at a closed circle at $(-1, 2)$, is concave up, and it increases steeply after passing $x=2$. The last piece is in the fourth quadrant. It is concave down while increasing steeply before passing $x =4$ where it levels out around $(6, -2)$ while continuing to be concave down and approaching $y = 0$.

<!-- -->

a.  $\displaystyle\lim_{x\rightarrow-4} f(x)$
b.  $\displaystyle\lim _{x \rightarrow-1^{-}} f(x)$
c.  $\displaystyle\lim _{x \rightarrow-1^{+}} f(x)$
d.  $\displaystyle\lim _{x \rightarrow-1} f(x)$
e.  $\displaystyle\lim _{x \rightarrow 3} f(x)$
f.  $\displaystyle\lim _{x \rightarrow 6^{+}} f(x)$
g.  $\displaystyle\lim _{x \rightarrow 6^{-}} f(x)$
h.  $\displaystyle\lim _{x \rightarrow 6} f(x)$

??? success "Answer"

    <!-- -->

    a.  $\displaystyle\lim_{x\rightarrow-4} f(x) = -1$
    b.  $\displaystyle\lim _{x \rightarrow-1^{-}} f(x) = -10$
    c.  $\displaystyle\lim _{x \rightarrow-1^{+}} f(x) = 2$
    d.  $\displaystyle\lim _{x \rightarrow-1} f(x) \ \text{DNE}$
    e.  $\displaystyle\lim _{x \rightarrow 3} f(x) \ \text{DNE}$
    f.  $\displaystyle\lim _{x \rightarrow 6^{+}} f(x) = -2$
    g.  $\displaystyle\lim _{x \rightarrow 6^{-}} f(x) = -2$
    h.  $\displaystyle\lim _{x \rightarrow 6} f(x) = -2$

    **Feedback**

    For the one-sided limits, you must follow the graph on the appropriate side of the limit point. For example, a limit like $\displaystyle\lim _{x \rightarrow a^{-}} f(x)$ requires following the graphing on the left-hand side of the limit point. If the graph does not approach a particular value, then the one-sided limit does not exist.

    Recall that $\displaystyle\lim _{x \rightarrow a} f(x)$ exists if and only if both one-sided limits exist and are equal, that is: $\displaystyle\lim _{x \rightarrow a^{-}} f(x)=\displaystyle\lim _{x \rightarrow a^{+}} f(x)$.

#### Example 5: Limits of Functions Containing Radicals—Part A

Some functions have a restricted domain. In other words, they're only defined for certain values of $x$.

For the function $f(x)=2\sqrt{x-2}+1$, evaluate $\displaystyle\lim_{x \to 6} f(x)$ or show that it does not exist. Try this now.

![A graph of f of x which contains a radical starting from x = 2.](../../../assets/cemc/calculus-and-vectors/c51d59ea-rootfunction.png)

As $x \to 6^{-}$, the value of $x-2 \to 4$, so $\sqrt{x-2} \to 2$.

Therefore, as $x$ approaches $6$ from the left side, the limit of $f(x)=2\sqrt{x-2}+1$ is $5$. We can use the equation to show this as $\displaystyle\lim_{x \to 6^{-}} f(x) = 5$, or we can also use the graph.

![A graph of f of x showing the movement along the curve as x approaches 6 from the left.](../../../assets/cemc/calculus-and-vectors/56500d0b-rootfunctionlefta.gif)

Similarly, as $x$ approaches $6$ from the right side, the limit of $f(x) = 2\sqrt{x-2}+1$ is $5$. We can use the equation to show this as $\displaystyle\lim_{x \to 6^{+}} f(x) = 5$, or we can also use the graph.

![A graph of f of x showing the movement along the curve as x approaches 6 from the right.](../../../assets/cemc/calculus-and-vectors/92a3a168-rootfunctionrighta.gif)

In summary,

$\displaystyle \lim_{x \to 6^{-}} f(x)$ exists and equals $5$

$\displaystyle \lim_{x \to 6^{+}} f(x)$ exists and equals $5$

$\therefore \displaystyle \lim_{x \to 6^{-}} f(x) =\displaystyle \lim_{x \to 6^{+}} f(x) = 5$

![A graph of f of x showing the movement along the curve as x approaches 6 from both sides.](../../../assets/cemc/calculus-and-vectors/2a11e945-rootfunctionbotha.gif)

As $x$ approaches $6$ from both directions, $f(x)$ approaches the same value. Therefore, $\displaystyle \lim_{x \to 6} f(x)$ exists and equals $5$.

$$
\lim_{x \to 6} f(x) = 5
$$

#### Example 5: Limits of Functions Containing Radicals—Part B

Now, let's consider the limit of the same function $f(x)$ as $x$ approaches $2$.

As $x$ approaches $2$ from the left side, the limit of $f(x)=2\sqrt{x-2}+1$ does not exist.

The domain of $f(x)$ is $x \geq 2$, which means that we cannot approach the value $x=2$ from the left side because $f(x)$ is undefined for all $x \lt 2$.

There are no values of $f(x)$ for $x$ is less than $2$. Therefore, there is no curve of $f(x)$ that we can use to approach the value when $x$ is equal to $2$ from the left side, and therefore, the limit does not exist from the left side.

$$
\lim_{x \to 2^{-}} f(x) \text{ DNE}
$$

![A graph of f of x again, note that there is no curve to the left of x=2.](../../../assets/cemc/calculus-and-vectors/c51d59ea-rootfunction.png)

However, we can approach the value $x$ equals $2$ from the right side. As $x \to 2^{+}$, the value of $x-2 \to 0$, so $\sqrt{x-2} \to 0$.

Therefore, as $x$ approaches $2$ from the right side, the limit of $f(x)=2\sqrt{x-2}+1$ is $1$.

$$
\lim_{x \to 2^{+}} f(x) = 1
$$

![A graph of f of x showing the movement along the curve as x approaches 2 from the right.](../../../assets/cemc/calculus-and-vectors/c865aca4-rootfunctionrightb.gif)

In summary,

$\displaystyle \lim_{x \to 2^{-}} f(x)$ does not exist

$\displaystyle \lim_{x \to 2^{+}} f(x)$ exists and equals $1$

![A graph of a function containing a radical.](../../../assets/cemc/calculus-and-vectors/c51d59ea-rootfunction.png)

To evaluate this limit, we must have the left and right side limit existing, and also equaling the same value. Since $\displaystyle\lim_{x \to 2^{-}} f(x)$ does not exist, $\displaystyle \lim_{x \to 2} f(x)$ does not exist.

$$
\lim_{x \to 2} f(x) \text{ DNE}
$$

**Note**

It is common to say that $\displaystyle \lim_{x \to 2} 2\sqrt{x-2}+1$ does in fact exist. Since the interval $x \lt 2$ is not in the domain of the function, we may ignore the left-sided limit entirely. (That is, we ignore the direction which is not in the domain).

#### Check Your Understanding D

##### Question

Consider the graph of $f(x)=\sqrt{x-2}$.

![A square root function originating at the point (2,0) and passing through the point (6,2).](../../../assets/cemc/calculus-and-vectors/9c6f9ee8-cyud.png)

Evaluate $\displaystyle\lim _{x \rightarrow 3} \sqrt{x-2}$.

??? success "Answer"

    $\displaystyle\lim _{x \rightarrow 3} \sqrt{x-2} = 1$

    **Feedback**

    From the graph, we see that the function $f(x)=\sqrt{x-2}$ approaches $1$ as $x$ approaches $3$ from the left and from the right.

## Lesson Part 3

### Examples

#### Challenge Problem

If you're up for a challenge, let's now work through the following challenge problem. A piecewise defined function is given as

$$
f(x) = \begin{cases} ~~~~~~ax + b & x \lt 0 \\ ~~~~~~x^2 + 3 & 0 \leq x \leq 3 \\ ~-a(x - 5)^2 & x \gt 3 \end{cases}
$$

If the limit exists at both $x=0$ and $x=3$, find the values of $a$ and $b$.

??? success "Solution"

    Let's look at the three pieces of this piecewise function again. The first part of $f(x)$ is the line $ax + b$. Now here we have both the variable $a$ and $b$. We cannot get much information about the graph of $f$ of $x$ for this area of the curve.

    However, in the second portion of the curve, we see the function $x^2 + 3$. This part of $f(x)$ we can graph. This is an upwards facing parabola with vertex $(0,3)$. For $0 \leq x \leq 3$, we know the shape of the curve of $f(x)$.

    Let's examine the graph of this section of $f(x)$.

    ![A graph of g of x, which is the second piece of f of x.](../../../assets/cemc/calculus-and-vectors/32ea9fd1-challengeproblempart1.png)

    The third part of $f(x)$ is the parabola $-a(x-5)^2$ for $x \gt 3$. Notice here we only have the unknown $a$ without the unknown $b$. There is more information given to us about the nature of this curve.

    Suppose $a=1$. We have $f(x)=-(x-5)^2$. This quadratic is negative so it's a downward facing parabola with vertex $(5,0)$. Let's graph that parabola now.

    ![A graph of the second and third pieces of f of x.](../../../assets/cemc/calculus-and-vectors/5fba3d16-challengeproblempart2.png)

    When $x=3$, the value of $y=-1(x-5)^2=-4$.

    Notice how this curve and the previous curve do not connect. However, if the limit at $x = 3$ exists, we cannot have a discontinuity between these two curves. How could we change the value of $a$ so that the graph of the downwards facing parabola meets up with the graph of the previous parabola?

    For the limit to exist at $x=3$, we need an $a$-value that will map the point $(3,-4)$ to the point $(3,12)$. We need an a value such that the limit as $x$ approaches $3$ from the right hand side of $-a(x-5)^2$ is equal to $12$.

    This can be achieved by making $a=-3$.

    ![A graph of g of x, which is the second piece of f of x, and h of x = negative open bracket negative 3 closed bracket open bracket x minus 5 closed bracket squared, which is the third piece of f of x.](../../../assets/cemc/calculus-and-vectors/c1541f1a-challengeproblempart3.png)

    This changes the downward facing behavior of this parabola to upward facing, and also causes this parabola to have a common point, the second section of $f(x)$.

    Since $a=-3$, the limit as $x$ tends towards $3$ of $f(x)$ exists, we will use this value in the first section of $f(x)$. So in other words, we know that for $x \lt 0$, $f(x)=-3x+b$.

    For the limit to exist at $x=0$, we need a value of $b$ that will cause this line to have a $y$-intercept of $3$.

    We need a value of $b$ such that the limit of $-3x + b$ as $x$ tends towards $0$ from the left is $3$.

    Thus, $b=3$ and we now see a continuous curve for $f(x)$. Therefore the limit for all values within the domain exists.

    ![A graph of the same piecewise function f of x, with the addition of j of x = negative 3x + 3.](../../../assets/cemc/calculus-and-vectors/e6d70fa4-challengeproblempart4.png)

    Therefore, the limit of the piecewise defined function

    $$
    f(x) = \begin{cases} ~~~~~~ax + b & x \lt 0 \\ ~~~~~~x^2 + 3 & 0 \leq x \leq 3 \\ ~-a(x - 5)^2 & x \gt 3 \end{cases}
    $$

    exists at both $x=0$ and $x=3$, when $a=-3$ and $b=3$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 04—Version 1 |
| Lesson Part 2: Check Your Understanding B | Question 06 |
| Lesson Part 2: Check Your Understanding C | Question 01 |
| Lesson Part 2: Check Your Understanding D | Question 02 |

## Review

### Question 01

Examine the following graph of $f(x)$, and evaluate the limits given below.

![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/783aa65a-cyuc.png)

**Image Description:** The graph shows a piecewise function. The first piece shows a parabola which opens downwards emerging from the bottom of the graph before reaching the vertex at $(-4, -1)$, it stops at an open circle at $(-1, -10)$. The next piece begins at a closed circle at $(-1, 2)$, is concave up, and it increases steeply after passing $x=2$. The last piece is in the fourth quadrant. It is concave down while increasing steeply before passing $x =4$ where it levels out around $(6, -2)$ while continuing to be concave down and approaching $y = 0$.

<!-- -->

a.  $\displaystyle\lim_{x\rightarrow-4} f(x)$
b.  $\displaystyle\lim _{x \rightarrow-1^{-}} f(x)$
c.  $\displaystyle\lim _{x \rightarrow-1^{+}} f(x)$
d.  $\displaystyle\lim _{x \rightarrow-1} f(x)$
e.  $\displaystyle\lim _{x \rightarrow 3} f(x)$
f.  $\displaystyle\lim _{x \rightarrow 6^{+}} f(x)$
g.  $\displaystyle\lim _{x \rightarrow 6^{-}} f(x)$
h.  $\displaystyle\lim _{x \rightarrow 6} f(x)$

??? success "Answer"

    <!-- -->

    a.  $\displaystyle\lim_{x\rightarrow-4} f(x) = -1$
    b.  $\displaystyle\lim _{x \rightarrow-1^{-}} f(x) = -10$
    c.  $\displaystyle\lim _{x \rightarrow-1^{+}} f(x) = 2$
    d.  $\displaystyle\lim _{x \rightarrow-1} f(x) \ \text{DNE}$
    e.  $\displaystyle\lim _{x \rightarrow 3} f(x) \ \text{DNE}$
    f.  $\displaystyle\lim _{x \rightarrow 6^{+}} f(x) = -2$
    g.  $\displaystyle\lim _{x \rightarrow 6^{-}} f(x) = -2$
    h.  $\displaystyle\lim _{x \rightarrow 6} f(x) = -2$

    **Feedback**

    For the one-sided limits, you must follow the graph on the appropriate side of the limit point. For example, a limit like $\displaystyle\lim _{x \rightarrow a^{-}} f(x)$ requires following the graphing on the left-hand side of the limit point. If the graph does not approach a particular value, then the one-sided limit does not exist.

    Recall that $\displaystyle\lim _{x \rightarrow a} f(x)$ exists if and only if both one-sided limits exist and are equal, that is: $\displaystyle\lim _{x \rightarrow a^{-}} f(x)=\displaystyle\lim _{x \rightarrow a^{+}} f(x)$.

### Question 02

Consider the graph of $f(x)=\sqrt{x-2}$.

![A square root function originating at the point (2,0) and passing through the point (6,2).](../../../assets/cemc/calculus-and-vectors/9c6f9ee8-cyud.png)

Evaluate $\displaystyle\lim _{x \rightarrow 3} \sqrt{x-2}$.

??? success "Answer"

    $\displaystyle\lim _{x \rightarrow 3} \sqrt{x-2} = 1$

    **Feedback**

    From the graph, we see that the function $f(x)=\sqrt{x-2}$ approaches $1$ as $x$ approaches $3$ from the left and from the right.

### Question 03

Given the following graph of $f(x)=\dfrac{x+4}{x+6}$, evaluate $\displaystyle\lim _{x \rightarrow -6} \dfrac{x+4}{x+6}$.

![A rational function, described in detail below.](../../../assets/cemc/calculus-and-vectors/ae3ff78d-review-03.png)

**Image Description:** A rational function with a horizontal asymptote at $y = 1$ and a vertical asymptote at $x =-6$. The function passes through the points $(-8, 2)$, $(-7, 3)$, $(-5, -1)$, and $(-4, 0)$.

??? success "Answer"

    $\displaystyle\lim _{x \rightarrow -6} \dfrac{x+4}{x+6} \ \text{DNE}$

    **Feedback**

    From the graph, we see that $\displaystyle\lim _{x \rightarrow-6^{-}} \dfrac{x+4}{x+6}=+\infty$, and $\displaystyle\lim _{x \rightarrow-6^{+}} \dfrac{x+4}{x+6}=-\infty$.

    Therefore, the limit does not exist.

### Question 04—Version 1

Given the graph of $f(x)=-x-4$, evaluate the following limit:

$\displaystyle\lim _{x \rightarrow 3}-x-4$

![A decreasing linear function which passes through the points (negative 4, 0) and (0, negative 4).](../../../assets/cemc/calculus-and-vectors/213313b1-cyua.png)

#### Answer—Version 1

$\displaystyle\lim _{x \rightarrow 3}-x-4=-7$

#### Feedback—Version 1

From the graph, we see that the function $f(x)=-x-4$ approaches $-7$ as $x$ approaches $3$ from the left and from the right.

### Question 04—Version 2

Given the following graph of $f(x)=\dfrac{(x+2)(x-1)}{x-1}$, evaluate the following limit:

$\displaystyle\lim _{x \rightarrow 1} \dfrac{(x+2)(x-1)}{x-1}$

![A linear function passing through the points (negative 2, 0) and (0, 2). There is an open circle at the point (1, 3).](../../../assets/cemc/calculus-and-vectors/5a6dfb84-review-04.png)

#### Answer—Version 2

$\displaystyle\lim _{x \rightarrow 1} \dfrac{(x+2)(x-1)}{x-1}=3$

#### Feedback—Version 2

From the graph, we see that the function $f(x)=\dfrac{(x+2)(x-1)}{x-1}$ approaches $3$ as $x$ approaches $1$ from the left and from the right.

### Question 05—Version 1

Given the function definition and graph below, evaluate the limits shown.

$f(x)=\left\{\begin{array}{l} -3 x+6 \text { if } x \leq 1 \\ -3 x+5 \text { if } x\gt 1 \end{array}\right.$

![A piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/4aac19a3-review-05a.png)

**Image Description:** A piecewise function, $f(x)$, where the first linear function passes through $(0, 6)$ and ends at $(1, 3)$. The second linear function originates at $(1, 2)$ with an open circle and passes through $(2, -1)$.

<!-- -->

a.  $\displaystyle\lim _{x \rightarrow1^{-}} f(x)$
b.  $\displaystyle\lim _{x \rightarrow1^{+}} f(x)$
c.  $\displaystyle\lim _{x \rightarrow1} f(x)$

#### Answer—Version 1

<!-- -->

a.  $\displaystyle\lim _{x \rightarrow1^{-}} f(x)=3$
b.  $\displaystyle\lim _{x \rightarrow1^{+}} f(x)=2$
c.  $\displaystyle\lim _{x \rightarrow1} f(x) \ \text{DNE}$

#### Feedback—Version 1

$f(x)=\left\{\begin{array}{l} -3 x+6 \text { if } x \leq 1 \\ -3 x+5 \text { if } x\gt 1 \end{array}\right.$

As $x$ approaches $1$ from the left, the function $f(x)$ approaches the value $3$.

As $x$ approaches $1$ from the right, the function $f(x)$ approaches the value $2$.

The limit as $x$ approaches $1$ exists if and only if these two one-sided limits are equal.

### Question 05—Version 2

Given the function definition and graph below, evaluate the limits shown.

$f(x)=\left\{\begin{array}{l} 3 x+3 \text { if } x \leq 0 \\ -3 x+3 \text { if } x\gt 0 \end{array}\right.$

![A piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/feec3e23-review-05b.png)

**Image Description:** A piecewise function, $f(x)$, where the first linear function passes through $(-2, -3)$ and ends at the point $(0, 3)$. The second linear function originates at $(0, 3)$ and passes through $(1, 0)$.

<!-- -->

a.  $\displaystyle\lim _{x \rightarrow0^{-}} f(x)$
b.  $\displaystyle\lim _{x \rightarrow0^{+}} f(x)$
c.  $\displaystyle\lim _{x \rightarrow0} f(x)$

#### Answer—Version 2

<!-- -->

a.  $\displaystyle\lim _{x \rightarrow0^{-}} f(x)=3$
b.  $\displaystyle\lim _{x \rightarrow0^{+}} f(x)=3$
c.  $\displaystyle\lim _{x \rightarrow0} f(x)=3$

#### Feedback—Version 2

As $x$ approaches $0$ from the left, the function $f(x)$ approaches the value $3$.

As $x$ approaches $0$ from the right, the function $f(x)$ approaches the value $3$.

The limit as $x$ approaches $0$ exists if and only if these two one-sided limits are equal.

### Question 06

Given the function:

$f(x)= \begin{cases}\dfrac{1}{-3 x-5} & \text { if } x \leq 2 \\ \dfrac{1}{3 x-9} & \text { if } x\gt 2\end{cases}$

Evaluate the following limits:

<!-- -->

a.  $\displaystyle\lim _{x \rightarrow 2^{-}} f(x)$
b.  $\displaystyle\lim _{x \rightarrow 2^{+}} f(x)$
c.  $\displaystyle\lim _{x \rightarrow 2} f(x)$

??? success "Answer"

    <!-- -->

    a.  $\displaystyle\lim _{x \rightarrow 2^{-}} f(x) = -1/11$
    b.  $\displaystyle\lim _{x \rightarrow 2^{+}} f(x) = -1/3$
    c.  $\displaystyle\lim _{x \rightarrow 2} f(x) \ \text{DNE}$

    **Feedback**

    As $x$ approaches $2$ from the left, the function $f(x)$ approaches the value $-1/11$.

    As $x$ approaches $2$ from the right, the function $f(x)$ approaches the value $-1/3$.

    The limit as $x$ approaches $2$ exists if and only if these two one-sided limits are equal.

    ![Piecewise function, described in detail below.](../../../assets/cemc/calculus-and-vectors/099532f0-cyub.png)

    **Image Description:** You may note that the graph of this piecewise function contains $x = 2$ and appears as a concave down function bounded between two vertical asymptotes, having a horizontal asymptote at $y=0$. Upon inspection, there is a discontinuity near the point $(2, 0)$.

## Exercises

1.  Given the graph of $f(x)$, evaluate the following expressions involving $f(x)$. ![Piecewise function f(x); hole at (-2, -2), (2, 4); jump discontinuity at x=2; f(2)=0](../../../assets/cemc/calculus-and-vectors/5e25e0a8-exercise1.png)

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow -1} ~ f(x)$
    b.  $\displaystyle \lim_{x \rightarrow -2} ~ f(x)$
    c.  $\displaystyle \lim_{x \rightarrow 2^{+}} ~ f(x)$
    d.  $\displaystyle \lim_{x \rightarrow -2^{-}} ~ f(x)$
    e.  $f(-2)$
    f.  $\displaystyle \lim_{x \rightarrow 2} ~ f(x)$
    g.  $\displaystyle \lim_{x \rightarrow -2^{+}} ~ f(x)$
    h.  $\displaystyle \lim_{x \rightarrow 2^{-}} ~ f(x)$
    i.  $f(2)$

2.  Graph the following piecewise function, then evaluate each limit below.

    $$
    f(x) = \begin{cases} -x + 4 &\text{if } x \leq 3 \\ x - 5 &\text{if } x \gt 3 \end{cases}
    $$

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 3^{-}} ~ f(x)$
    b.  $\displaystyle \lim_{x \rightarrow 3^{+}} ~ f(x)$
    c.  $\displaystyle \lim_{x \rightarrow 3} ~ f(x)$

3.  Sketch the graph of a function that has the following characteristics:

    <!-- -->

    -   $\displaystyle \lim_{x \rightarrow -1^-} ~ f(x) = 3$
    -   $\displaystyle \lim_{x \rightarrow -1^+} ~ f(x) = 1$
    -   $\displaystyle \lim_{x \rightarrow 3} ~ f(x) = 2$
    -   $f(3)$ does not exist

4.  Evaluate the following limits, given the graph. ![Graph of f(x)=-((-1/1152)(x+1)^3(x-3)^2(x-5)(x-7)^2)/(x-2) for x2; 10f(x) for x2](../../../assets/cemc/calculus-and-vectors/f9c7905b-exercise-solution4.png)

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 1} ~ f(x)$
    b.  $\displaystyle \lim_{x \rightarrow 3^-} ~ f(x)$
    c.  $\displaystyle \lim_{x \rightarrow 3^+} ~ f(x)$
    d.  $\displaystyle \lim_{x \rightarrow 2^-} ~ f(x)$
    e.  $\displaystyle \lim_{x \rightarrow 2^+} ~ f(x)$
    f.  $\displaystyle \lim_{x \rightarrow 2} ~ f(x)$

5.  Sketch the graph of a function that has the following characteristics:

    <!-- -->

    -   $\displaystyle \lim_{x \rightarrow 3^-} ~ f(x) \to +\infty$
    -   $\displaystyle \lim_{x \rightarrow -1^+} ~ f(x) \to -\infty$
    -   $\displaystyle \lim_{x \rightarrow 1} ~ f(x) = 1$
    -   $f(0) = 0$

6.  Consider the piecewise function $f(x)$ defined below, where $A$ is a constant.

    $$
    f(x) = \begin{cases} A^2x - 4A & \text{ if } x \geq 2 \\ -2 & \text{ if } x \lt 2 \end{cases}
    $$

    Determine all values of $A$ so that $\displaystyle \lim_{x \rightarrow 2} ~ f(x)$ exists.

7.  Consider the following piecewise function $f(x)$, where $A$ and $B$ are constants.

    $$
    f(x) = \begin{cases} Ax + B & \text{if } x \lt -2 \\ x^2 + 2Ax - B & \text{if } -2 \leq x \lt 1 \\ 4 & \text{if } x \gt 1 \end{cases}
    $$

    Determine all values of the constants $A$ and $B$ so that $\displaystyle \lim_{x \rightarrow -2} ~ f(x)$ and $\displaystyle \lim_{x \rightarrow 1} ~ f(x)$ both exist.

8.  The greatest integer function is defined as $f(x) = \left[ x \right] = n$, where $n$ is an integer such that $n \leq x \lt n + 1$.

    <!-- -->

    a.  Sketch the graph of $f(x) = \left[ x \right]$.

    b.  For what values of $p$ do the following one sided limits exist?

        <!-- -->

        i.  $\displaystyle \lim_{x \rightarrow p^-} ~ f(x)$
        ii. $\displaystyle \lim_{x \rightarrow p^+} ~ f(x)$

    c.  For what values of $p$ do the right and left hand limits exist, but $\displaystyle \lim_{x \rightarrow p^-} ~ f(x) \neq \lim_{x \rightarrow p^+} ~ f(x)$?

    d.  For what values of $p$ does $\displaystyle \lim_{x \rightarrow p} ~ f(x)$ exist?

??? success "Answers"

    1.  <!-- -->

        a.  $0$
        b.  $-2$
        c.  $0$
        d.  $-2$
        e.  Does not exist.
        f.  Does not exist.
        g.  $-2$
        h.  $4$
        i.  $0$

    2.  ![Graph of y=-x+4 for x = 3; y=x-5 for x3](../../../assets/cemc/calculus-and-vectors/14ad9ddf-answer-solution2.png)

        <!-- -->

        a.  $1$
        b.  $-2$
        c.  Does not exist.

    3.  Answers may vary.\
        ![Graph of y=-x+2,x1; y=(1/4)x+(5/4),-1x3;y=(3/4)x-(1/4),x3](../../../assets/cemc/calculus-and-vectors/e6485bd4-answer3.png)

    4.  <!-- -->

        a.  $-4$
        b.  $0$
        c.  $0$
        d.  $-\infty$
        e.  $+\infty$
        f.  Does not exist.

    5.  Answers may vary.\
        ![Graph of y=-2x,x0; y=(1/(x-3)) + (1/3),x=0](../../../assets/cemc/calculus-and-vectors/004afee0-answer5.png)

    6.  $A = 1$

    7.  $A = \frac{5}{3}$ and $B = \frac{1}{3}$

    8.  <!-- -->

        a.  ![Line segments from (z, z) to (z, z + 1), where z is any integer](../../../assets/cemc/calculus-and-vectors/a1508b89-answer-solution8.png)

        b.  <!-- -->

            i.  All real values of $p$.
            ii. All real values of $p$.

        c.  All integer values of $p$.

        d.  All real values of $p$ such that $p$ is not an integer; this can be written in set notation as $\{ p \in \mathbb{R} \mid p \notin \mathbb{Z} \}$.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  The graph of the function is given below.\
        ![Graph of y=-x+4 for x 3; y=x-5 for x3](../../../assets/cemc/calculus-and-vectors/14ad9ddf-answer-solution2.png)

        <!-- -->

        a.  From the graph we see the function approaches a value of $1$ as $x$ approaches $3$ from the left, so $\displaystyle \lim_{x \rightarrow 3^-} ~ f(x) = 1$.
        b.  From the graph we see the function approaches a value of $-2$ as $x$ approaches $3$ from the right, so $\displaystyle \lim_{x \rightarrow 3^+} ~ f(x) = -2$.
        c.  The left hand limit of $f(x)$ at $x = 3$ (from a)) does not equal the right hand limit of $f(x)$ at $x = 3$ (from b)). Therefore, $\displaystyle \lim_{x \rightarrow 3} ~ f(x)$ does not exist.

    3.  There is no solution provided for this question.

    4.  From the graph, ![Graph of f(x)=-((-1/1152)(x+1)^3(x-3)^2(x-5)(x-7)^2)/(x-2) for x2; 10f(x) for x2](../../../assets/cemc/calculus-and-vectors/f9c7905b-exercise-solution4.png)

        <!-- -->

        a.  $\displaystyle \lim_{x \rightarrow 1^-} ~ f(x) = \lim_{x \rightarrow 1^+} ~ f(x) = -4 = \lim_{x \rightarrow 1} ~ f(x)$
        b.  $\displaystyle \lim_{x \rightarrow 3^-} ~ f(x) = 0$
        c.  $\displaystyle \lim_{x \rightarrow 3^+} ~ f(x) = 0$
        d.  $\displaystyle \lim_{x \rightarrow 2^-} ~ f(x) = -\infty$ since the function goes to $-\infty$ as it approaches the asymptote from the left.
        e.  $\displaystyle \lim_{x \rightarrow 2^+} ~ f(x) = +\infty$ since the function goes to $+\infty$ as it approaches the asymptote from the right.
        f.  $\displaystyle \lim_{x \rightarrow 2} ~ f(x)$ does not exist since the left-hand limit (from d)) does not equal the right hand limit (from e)).

    5.  There is no solution provided for this question.

    6.  The limit exists if both $\displaystyle \lim_{x \to 2^+} ~ f(x)$ and $\displaystyle \lim_{x \to 2^-} ~ f(x)$ exist and are equal.

        Setting the left hand and right hand limits equal and solving for $A$,

        $$
        \begin{align*} \lim_{x \rightarrow 2^+} ~ f(x) &= \lim_{x \rightarrow 2^-} ~ f(x) \\ A^2(2) - 4A &= -2 \\ 2A^2 - 4A &= -2 \\ 2A^2 - 4A + 2 &= 0 \\ 2(A - 1)^2 &= 0 \\ A &= 1 \end{align*}
        $$

        Therefore, the $\displaystyle \lim_{x \to 2} ~ f(x)$ exists if $A = 1$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  From the definition of the function, for a given value of $x$, the value of $f(x)$ is the closest integer to the left of $x$ on the number line, or $x$ itself if $x$ is an integer. Thus, the graph of the function resembles a staircase, as in the image.\
            ![Line segments from (z, z) to (z, z + 1), where z is any integer.](../../../assets/cemc/calculus-and-vectors/a1508b89-answer-solution8.png)

        b.  <!-- -->

            i.  The left hand limit $\displaystyle \lim_{x \to p^-}~f(x)$ exists for $\{ p \mid p \in \mathbb{R} \}$.
            ii. The right hand limit $\displaystyle \lim_{x \to p^+}~f(x)$ exists for $\{ p \mid p \in \mathbb{R} \}$.

        c.  The one-sided limits exist but are not equal for integer values of $p$, that is, $\{ p \mid p \in \mathbb{Z} \}$. Indeed, $\displaystyle \lim_{x \to p^-} ~ f(x) = p - 1$ whereas $\displaystyle\lim_{x \to p^+} ~ f(x) = p$. This discontinuity is seen as “jumps” in the function at those values.

        d.  The one-sided limits are equal, and hence $\displaystyle \lim_{x \rightarrow p} ~ f(x)$ exists, for all non-integer values of $p$, that is $\{ p \mid n \lt p \lt n + 1, n \in \mathbb{Z}, p \in \mathbb{R} \}$. From the graph, we see that the function is a smooth line segment for all $x$ such that $n \lt x \lt n + 1, n \in \mathbb{Z}$, so the left and right hand side limits must be equal at these values.
