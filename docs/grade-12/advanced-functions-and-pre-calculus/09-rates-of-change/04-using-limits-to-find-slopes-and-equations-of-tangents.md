---
title: "Using Limits to Find Slopes and Equations of Tangents"
source: "https://courseware.cemc.uwaterloo.ca/8/39/assignments/308"
course: "Advanced Functions and Pre-Calculus"
---

# Using Limits to Find Slopes and Equations of Tangents

## Lesson Part 1

### Introduction

To begin this module, we will review an algebraic method that was presented for finding the slope of the tangent using limits.

Some function $f(x)$ contains points $P\left(a, f(a)\right)$ and $Q\left(a+h, f(a+h)\right)$.

Using limit notation, the slope of the tangent at point $P$ can be estimated by the slope of the secant $QP$ as point $Q$ approaches point $P$.

There's a notation $Q \rightarrow P$ which means “$Q$ approaches $P$.”

$\displaystyle \lim_{Q \rightarrow P} (\text{slope of } {\color{BrickRed}secant}) = (\text{slope of } {\color{NavyBlue}tangent})$

As $Q \rightarrow P$, $a + h \rightarrow a$, and thus $h \rightarrow 0$.

The graph shows the points $P(a,f(a))$ and $Q(a+h,f(a+h))$ on the curve $y=f(x)$, the tangent at point $P$, and the secant $PQ$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/6106f2f0-intro_1.png)

$$
\begin{align*} \text{Slope of tangent (at } x = a \text{)} &= \displaystyle\lim_{\Delta x \rightarrow 0} \dfrac{\Delta y}{\Delta x} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(a + h) - f(a)}{a + h -a} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(a+h) - f(a)}{h} \end{align*}
$$

This method for finding the slope of the tangent is referred to as a first principles approach.

Basically, in a first principles approach, we return to the slope definition each time as we find the slope of the tangent.

In this specific approach to finding the slope of the tangent, we use two points $P\left(a, f(a)\right)$ and $Q\left(a + h, f(a + h)\right)$.

First Principles Formula with $h$

$$
{\color{Mulberry}\displaystyle m_{\text{tangent}} = \lim_{h \rightarrow 0} \dfrac{f(a+h) - f(a)}{h}}
$$

This first method was developed completely in a previous module and we did a couple of examples there.

### A Second Algebraic Approach

We will develop a second first principles approach to finding the slope of the tangent.

In this second first principles approach to finding the slope of the tangent, we will use two points $P\left(a, f(a)\right)$ and $Q\left(x, f(x)\right)$.

In fact, $Q$ is a general point on the function.

As $Q \rightarrow P$, $\Delta x \rightarrow 0$ and $x \rightarrow a$.

That is, the $x$-coordinate of $Q$ approaches the $x$-coordinate of $P$.

The diagram shows how the secant $PQ$ approaches the tangent at $P$ as the point $Q$ approaches the point $P$ along the curve $y=f(x)$. Note that this method looks very similar to the first principle formula with $h$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/700fe228-tangent_animation.gif)

$$
\begin{align*} \text{Slope of tangent (at } x = a \text{)} &= \displaystyle \lim_{\Delta x \rightarrow 0} \dfrac{\Delta y}{\Delta x} \\ &= \displaystyle \lim_{x \rightarrow a} \dfrac{f(x) - f(a)}{x - a} \end{align*}
$$

We will refer to this second method as the first principles formula with $x$.

First Principles Formula with $x$

$$
{\color{Mulberry}m_{\text{tangent}} = \displaystyle \lim_{x \rightarrow a} \dfrac{f(x) - f(a)}{x - a}}
$$

We have two first principles approaches which are similar.

Both methods will be used in each of the following examples.

You may prefer one over the other.

### Find the Slope of the Tangent

#### Example 1

Find the slope of the tangent to $y = x^2 + 3x + 4$ at $x = 3$. Try both first principles approaches.

??? success "Solution"

    Let $f(x) = x^2 + 3x + 4$.

    Then, $f(3) = (3)^2 + 3(3) + 4 = 22$

    and

    $$
    \begin{align*} f(3+h) &= (3+h)^2 + 3(3+h) + 4 \\ &= 9 + 6h + h^2 + 9 + 3h + 4 \\ &= h^2 + 9h + 22 \end{align*}
    $$

    Now you will see both first principles approaches side-by-side:

    **First Principles Formula with $h$**

    $$
    \begin{align*} m_{\text{tangent}} &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(a + h) - f(a)}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(3 + h) - f(3)}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{h^2 + 9h + 22 - 22}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{h^2 + 9h}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{\cancel{h}(h+9)}{\cancel{h}} \\ &= \displaystyle \lim_{h \rightarrow 0} (h+9) \\ &= (0) + 9 = 9 \end{align*}
    $$

    **First Principles Formula with $x$**

    $$
    \begin{align*} m_{\text{tangent}} &= \displaystyle \lim_{x \rightarrow a} \dfrac{f(x) - f(a)}{x - a} \\ &= \displaystyle \lim_{x \rightarrow 3} \dfrac{f(x) - f(3)}{x - 3} \\ &= \displaystyle \lim_{x \rightarrow 3} \dfrac{x^2 + 3x + 4 -22}{x - 3} \\ &= \displaystyle \lim_{x \rightarrow 3} \dfrac{x^2 + 3x - 18}{x - 3} \\ &= \displaystyle \lim_{x \rightarrow 3} \dfrac{(x+6)\cancel{(x-3)}}{\cancel{x-3}} \\ &= \displaystyle \lim_{x \rightarrow 3} (x + 6) \\ &= (3) + 6 \\ &= 9 \end{align*}
    $$

    Both solution methods are very similar. One little difference is in the line where we use common factoring in the first principles formula with $h$. In the first principles formula with $x$, we have to factor the trinomial $x^2+3x-18$. Both first principles approaches give us the same slope.

    The slope of the tangent at $x = 3$ is $9$.

## Lesson Part 2

### Find the Slope of the Tangent to a Reciprocal Function

#### Example 2 — Part A

For the function $f(x) = \dfrac{1}{x}$:

Find the slope of the tangent at $x = 3$. Try both first principles approaches.

??? success "Solution"

    $f(x) = \dfrac{1}{x}$, $f(3) = \dfrac{1}{3}$, and $f(3+h) = \dfrac{1}{3 + h}$.

    The two approaches are shown. Look them over. Compare the two approaches. And maybe you'll find one that you prefer over the other.

    **First Principles Formula with $h$**

    $$
    \begin{align*} m_{\text{tangent}} &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(a+h) - f(a)}{h} \\ &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(3+h)-f(3)}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{\frac{1}{3+h} - \frac{1}{3}}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \left( \dfrac{3 - 3 - h}{3(3+h)} \div h \right) \\ &= \displaystyle \lim_{h \rightarrow 0} \left(\dfrac{-1\cancel{(h)}}{3(3+h)} \cdot \dfrac{1}{\cancel{(h)}}\right) \\ &= \displaystyle \lim_{h \rightarrow 0} \left( \dfrac{-1}{3(3+h)} \right) \\ &= \dfrac{-1}{3(3 + 0)} \\ &= -\dfrac{1}{9} \end{align*}
    $$

    **First Principles Formula with $x$**

    $$
    \begin{align*} m_{\text{tangent}} &= \displaystyle\lim_{x \rightarrow a} \dfrac{f(x) - f(a)}{x - a} \\ &= \displaystyle\lim_{x \rightarrow 3} \dfrac{f(x) - f(3)}{x - 3} \\ &= \displaystyle \lim_{x \rightarrow 3} \dfrac{\frac{1}{x} - \frac{1}{3}}{x-3} \\ &= \displaystyle\lim_{x \rightarrow 3} \left(\dfrac{3 - x}{3x} \div (x - 3)\right) \\ &= \displaystyle\lim_{x \rightarrow 3} \left(\dfrac{-1\cancel{(x - 3)}}{3x} \cdot \dfrac{1}{\cancel{(x - 3)}}\right) \\ &= \displaystyle \lim_{x \rightarrow 3} \left(\dfrac{-1}{3x}\right) \\ &= \dfrac{-1}{3(3)} \\ &= -\dfrac{1}{9} \end{align*}
    $$

    Therefore, the slope of the tangent at $x = 3$ is $-\dfrac{1}{9}$.

#### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2 — Part B

For the function $f(x) = \dfrac{1}{x}$:

Find the equation of the tangent to the function $f(x) = \dfrac{1}{x}$ at $x = 3$.

??? success "Solution"

    From Part A, the slope $m = -\dfrac{1}{9}$.

    Using $f(x)$, the coordinates of point $P$ are $\left(3, \dfrac{1}{3}\right)$.

    Using the general slope formula,

    $$
    \begin{align*} m &= \dfrac{y - y_{1}}{x - x_{1}} \\ -\dfrac{1}{9} &= \dfrac{y - \frac{1}{3}}{x - 3} \\ -x + 3 &= 9y - 3 \\ x + 9y - 6 &= 0 \end{align*}
    $$

    Therefore, the equation of the tangent at $x = 3$ is $x + 9y - 6 = 0$.

### Find the Slope of the Tangent to a Rational Function

#### Example 3

For the function $f(x) = \dfrac{x}{2-x}$, find the slope of the tangent at $(3, -3)$. Try both first principles approaches and see which one you prefer.

??? success "Solution"

    $f(x) = \dfrac{x}{2-x}$, $f(3) = \dfrac{3}{2-3} = -3$, and $f(3 + h) = \dfrac{3 + h}{2 - (3+h)} = \dfrac{3+h}{-1-h}$.

    Again, both approaches are shown for you. Take a few minutes, whatever time you need, to look over the two methods. Perhaps you'll see something in one that you like. And maybe one method will seem better than the other for you.

    **First Principles Formula with $h$**

    $$
    \begin{align*} m_{\text{tangent}} &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(a+h) - f(a)}{h} \\ &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(3 + h) - f(3)}{h} \\ &= \displaystyle\lim_{h \rightarrow 0} \dfrac{\frac{3+h}{-1-h} - (-3)}{h} \\ &= \displaystyle\lim_{h \rightarrow 0} \left(\dfrac{3 + h + 3(-1-h)}{-1-h} \div h\right) \\ &= \displaystyle\lim_{h \rightarrow 0} \left(\dfrac{3 + h - 3 - 3h}{-1-h} \cdot \dfrac{1}{h}\right) \\ &= \displaystyle\lim_{h \rightarrow 0} \left(\dfrac{-2h}{-1-h} \cdot \dfrac{1}{h}\right) \\ &= \displaystyle\lim_{h \rightarrow 0} \left(\dfrac{-2\cancel{h}}{-1-h} \cdot \dfrac{1}{\cancel{h}}\right) \\ &= \displaystyle\lim_{h \rightarrow 0} \left(\dfrac{-2}{-1-h}\right) \\ &= \dfrac{-2}{-1-0} \\ &= 2 \end{align*}
    $$

    **First Principles Formula with $x$**

    $$
    \begin{align*} m_{\text{tangent}} &= \displaystyle\lim_{x \rightarrow a} \dfrac{f(x) - f(a)}{x - a} \\ &= \displaystyle\lim_{x \rightarrow 3} \dfrac{f(x) - f(3)}{x - 3} \\ &= \displaystyle\lim_{x \rightarrow 3} \dfrac{\frac{x}{2-x} - (-3)}{x-3} \\ &= \displaystyle \lim_{x \rightarrow 3} \left(\dfrac{x + 3(2-x)}{2-x} \div (x - 3)\right) \\ &= \displaystyle\lim_{x \rightarrow 3} \left(\dfrac{x + 6 - 3x}{2 - x} \div (x - 3)\right) \\ &= \displaystyle\lim_{x \rightarrow 3} \left(\dfrac{-2x+6}{2-x} \div (x - 3)\right) \\ &= \displaystyle\lim_{x \rightarrow 3} \left(\dfrac{-2\cancel{(x-3)}}{2-x} \cdot \dfrac{1}{\cancel{(x-3)}}\right) \\ &= \displaystyle\lim_{x \rightarrow 3} \left(\dfrac{-2}{2 - x}\right) \\ &= \dfrac{-2}{2-3} \\ &= 2 \end{align*}
    $$

    Therefore, the slope of the tangent at $(3,-3)$ is $2$.

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

In this module, we have worked with two first principles methods to determine the slope of tangents.

Remember that this is the instantaneous rate of change at a point.

The calculations for each of the two methods are shown below:

**First Principles Formula with $h$**

$$
\begin{align*} &\text{Slope of tangent (at } x = a \text{)} \\ &= \displaystyle\lim_{\Delta x \rightarrow 0} \dfrac{\Delta y}{\Delta x} \\ &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(a+h) - f(a)}{a + h -a} \\ &= \displaystyle\lim_{h \rightarrow 0} \dfrac{f(a+h) - f(a)}{h} \end{align*}
$$

**First Principles Formula with $x$**

$$
\begin{align*} &\text{Slope of tangent (at } x = a \text{)} \\ &= \displaystyle\lim_{\Delta x \rightarrow 0} \dfrac{\Delta y}{\Delta x} \\ &= \displaystyle\lim_{x \rightarrow a} \dfrac{f(x) - f(a)}{x - a} \end{align*}
$$

The diagrams depicting each of these methods are shown.

![A function y = f of x with tangent at point P (a, f of a) and secant from P to point Q (x, f of x).](../../../assets/cemc/advanced-functions-and-pre-calculus/e97e5645-summary_2.png)

![A function y = f of x with tangent at point P (a, f of a) and secant from P to point Q (a+h, f of the quantity a+h). Note this is the same as the previous image except for the label on point Q.](../../../assets/cemc/advanced-functions-and-pre-calculus/b3f1ca5c-summary_1.png)

You will probably prefer one of the methods over the other. Maybe the methods are both similar to you.

These first principles methods will be very helpful in developing concepts in future calculus courses.

## Exercises

Recall the two formulas used in the module:

$$
\lim_{h\to 0} \dfrac{f(x+h)-f(x)}{h} \quad \text{ and } \quad \lim_{x\to a} \dfrac{f(x)-f(a)}{x-a}
$$

<!-- -->

1.  Using both formulas, find the slope of the tangent to the curve $f(x) = x^2 + 6x - 8$ at $x = 1$.

2.  Given the function, $f(x) = x^2 - 6x + 10$:

    <!-- -->

    a.  Find the slope of the tangent at $(3, 1)$ using both formulas.
    b.  Find the equation of the tangent to the function $f(x) = x^2 - 6x + 10$ at $(3, 1)$.

3.  Given the function, $f(x) = \dfrac{1}{x}$:

    <!-- -->

    a.  Find the slope of the tangent at $x = 4$ using both formulas.
    b.  Find the equation of the tangent to the function $f(x) = \dfrac{1}{x}$ at $x = 4$.

4.  Given the function, $f(x) = x^3$:

    <!-- -->

    a.  Find the slope of the tangent at $(1, 1)$ using both formulas.
    b.  Find the equation of the tangent to the function $f(x) = x^3$ at $(1, 1)$.

5.  For the function $f(x) = \dfrac{4}{x - 3}$, find the slope of the tangent at $(1, -2)$ using both formulas.

6.  For the function $f(x) = \dfrac{1}{x^2}$, find the slope of the tangent at $(1, 1)$ using both formulas.

7.  For the function $f(x) = \dfrac{1}{x^3 + 2}$, find the slope of the tangent at $(-1, 1)$.

8.  Find an equation for the tangent to $f(x) = \dfrac{1}{4}x^2$ that is perpendicular to the tangent to $f(x)$ located at the point $(4, 4)$.

??? success "Answers"

    1.  $8$

    2.  <!-- -->

        a.  $0$
        b.  $y - 1 = 0$ or $y = 1$

    3.  <!-- -->

        a.  $-\frac{1}{16}$
        b.  $x + 16y - 8 = 0$ or $y = -\frac{1}{16}x + \frac{1}{2}$

    4.  <!-- -->

        a.  $3$
        b.  $3x - y - 2 = 0$ or $y = 3x - 2$

    5.  $-1$

    6.  $-2$

    7.  $-3$

    8.  $2x + 4y + 1 = 0$ or $y = -\frac{1}{2}x - \frac{1}{4}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Note that $f(3) = 1$ and

            $$
            \begin{align*} f(3 + h) &= (3 + h)^2 - 6(3 + h) + 10 \\ &= 9 + 6h + h^2 - 18 - 6h + 10 \\ &= h^2 + 1 \end{align*}
            $$

            Using the first principles formula with $h$ and $a = 3$,

            $$
            \begin{align*} m_{\text{tangent}} &= \lim_{h \to 0} ~ \dfrac{f(a + h) - f(a)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{f(3 + h) - f(3)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{h^2 + 1 - (1)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{h^2}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\cancel{h}(h)}{\cancel{h}} \\ &= \lim_{h \to 0} ~ (h) \\ &= 0 \end{align*}
            $$

            Using the first principles formula with $x$ and $a = 3$,

            $$
            \begin{align*} m_{\text{tangent}} &= \lim_{x \to a} ~ \dfrac{f(x) - f(a)}{x - a} \\ &= \lim_{x \to 3} ~ \dfrac{f(x) - f(3)}{x - 3} \\ &= \lim_{x \to 3} ~ \dfrac{x^2 - 6x + 10 - (1)}{x - 3} \\ &= \lim_{x \to 3} ~ \dfrac{x^2 - 6x + 9}{x - 3} \\ &= \lim_{x \to 3} ~ \dfrac{(x - 3)^2}{x - 3} \\ &= \lim_{x \to 3} ~ \dfrac{\cancel{(x - 3)}(x - 3)}{\cancel{(x - 3)}} \\ &= \lim_{x \to 3} ~ (x - 3) \\ &= 0 \end{align*}
            $$

            Therefore, the slope of the tangent at $x = 3$ is $0$.

        b.  From part a), $m = 0$ is the slope of the tangent at $x = 3$. Then, $y = mx + b = b$. Since $(3, 1)$ is also a point on the tangent, $1 = b$. Therefore, the tangent is a horizontal line with equation $y = 1$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Note that $f(1) = 1$ and

            $$
            \begin{align*} f(1 + h) &= (1 + h)^3 \\ &= h^3 + 3h^2 + 3h + 1 \end{align*}
            $$

            using Pascal's triangle for the binomial expansion.

            Note also that $x^3 - 1 = (x - 1)(x^2 + x + 1)$, using the difference of cubes formula.

            Using the first principles formula with $h$ and $a = 1$,

            $$
            \begin{align*} m_{\text{tangent}} &= \lim_{h \to 0} ~ \dfrac{f(a + h) - f(a)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{f(1 + h) - f(1)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{h^3 + 3h^2 + 3h + 1 - (1)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{h^3 + 3h^2 + 3h}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\cancel{h}\left( h^2 + 3h + 3 \right)}{\cancel{h}} \\ &= \lim_{h \to 0} ~ \left( h^2 + 3h + 3 \right) \\ &= 3 \end{align*}
            $$

            Using the first principles formula with $x$ and $a = 1$,

            $$
            \begin{align*} m_{\text{tangent}} &= \lim_{x \to a} ~ \dfrac{f(x) - f(a)}{x - a} \\ &= \lim_{x \to 1} ~ \dfrac{f(x) - f(1)}{x - 1} \\ &= \lim_{x \to 1} ~ \dfrac{x^3 - (1)}{x - 1} \\ &= \lim_{x \to 1} ~ \dfrac{(x - 1)\left( x^2 + x + 1 \right)}{x - 1} \qquad \text{difference of cubes} \\ &= \lim_{x \to 1} ~ \dfrac{\cancel{(x - 1)}\left( x^2 + x + 1 \right)}{\cancel{(x - 1)}} \\ &= \lim_{x \to 1} ~ \left( x^2 + x + 1 \right) \\ &= 3 \end{align*}
            $$

            Therefore, the slope of the tangent at $x = 1$ is $3$.

        b.  From part a), $m = 3$ is the slope of the tangent at $x = 1$. Then, $y = 3x + b$. Since $(1, 1)$ is also a point on the tangent, $1 = 3 + b$, so $b = -2$. Therefore, the tangent has equation $y = 3x - 2$ or $3x - y - 2 = 0$.

    5.  There is no solution provided for this question.

    6.  Note that $f(1) = 1$ and

        $$
        \begin{align*} f(1 + h) &= \dfrac{1}{(1 + h)^2} \\ &= \dfrac{1}{h^2 + 2h + 1} \\ \end{align*}
        $$

        Using the first principles formula with $h$ and $a = 1$,

        $$
        \begin{align*} m_{\text{tangent}} &= \lim_{h \to 0} ~ \dfrac{f(a + h) - f(a)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{f(1 + h) - f(1)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\tfrac{1}{h^2 + 2h + 1} - (1)}{h} \\ &= \lim_{h \to 0} ~ \left[ \left( \dfrac{1}{h^2 + 2h + 1} - (1) \right) \left( \dfrac{1}{h} \right) \right] \\ &= \lim_{h \to 0} ~ \left[ \left( \dfrac{1}{h^2 + 2h + 1} - \dfrac{h^2 + 2h + 1}{h^2 + 2h + 1} \right) \left( \dfrac{1}{h} \right) \right] \\ &= \lim_{h \to 0} ~ \left[ \left( \dfrac{1 - \left(h^2 + 2h + 1\right)}{h^2 + 2h + 1} \right) \left( \dfrac{1}{h} \right) \right] \\ &= \lim_{h \to 0} ~ \left[ \left( \dfrac{-h^2 - 2h}{h^2 + 2h + 1} \right) \left( \dfrac{1}{h}\right) \right] \\ &= \lim_{h \to 0} ~ \left[ \left( \dfrac{\cancel{h}(-h - 2)}{h^2 + 2h + 1} \right) \left( \dfrac{1}{\cancel{h}} \right) \right] \\ &= \lim_{h \to 0} ~ \left[ \dfrac{-h - 2}{h^2 + 2h + 1} \right] \\ &= \dfrac{-(0) - 2}{(0)^2 + 2(0) + 1} \\ &= -2 \end{align*}
        $$

        Using the first principles formula with $x$ and $a = 1$,

        $$
        \begin{align*} m_{\text{tangent}} &= \lim_{x \to a} ~ \dfrac{f(x) - f(a)}{x - a} \\ &= \lim_{x \to 1} ~ \dfrac{f(x) - f(1)}{x - 1} \\ &= \lim_{x \to 1} ~ \dfrac{\tfrac{1}{x^2} - 1}{x - 1} \\ &= \lim_{x \to 1} ~ \left[ \left( \dfrac{1 - x^2}{x^2} \right) \left( \dfrac{1}{x - 1} \right) \right] \\ &= \lim_{x \to 1} ~ \left[ \left( \dfrac{(1 - x)(1 + x)}{x^2} \right) \left( \dfrac{1}{x - 1} \right) \right] \\ &= \lim_{x \to 1} ~ \left[ \left( \dfrac{-(x - 1)(1 + x)}{x^2} \right) \left( \dfrac{1}{x - 1} \right) \right] \\ &= \lim_{x \to 1} ~ \left[ \left( \dfrac{-\cancel{(x - 1)}(1 + x)}{x^2} \right) \left( \dfrac{1}{\cancel{x - 1}} \right) \right] \\ &= \lim_{x \to 1} ~ \left[ \dfrac{-(1 + x)}{x^2} \right] \\ &= \lim_{x \to 1} ~ \left[ \dfrac{-(1 + (1))}{(1)^2} \right] \\ &= -2 \end{align*}
        $$

        Therefore, the slope of the tangent at $(1, 1)$ is $-2$.

    7.  There is no solution provided for this question.

    8.  Note that $f(4) = 4$ and

        $$
        \begin{align*} f(4 + h) &= \dfrac{1}{4} \left( 4 + h \right)^2 \\ &= \dfrac{1}{4} \left( 16 + 8h + h^2 \right) \\ &= \dfrac{1}{4}h^2 + 2h + 4 \end{align*}
        $$

        The slope of the tangent to $f(x)$ at the point $(4, 4)$ is given by

        $$
        \begin{align*} m_{\text{tangent}} &= \lim_{h \to 0} ~ \dfrac{f(a + h) - f(a)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{f(4 + h) - f(4)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\left( \tfrac{1}{4} h^2 + 2h + 4 \right) - 4}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\left( \tfrac{1}{4}h^2 + 2h + 4 \right) - 4}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\tfrac{1}{4}h^2 + 2h}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\cancel{h}\left( \tfrac{1}{4}h + 2 \right)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\cancel{h}\left( \tfrac{1}{4}h + 2 \right)}{\cancel{h}} \\ &= \lim_{h \to 0} ~ \left( \dfrac{1}{4}h + 2 \right) \\ &= 2 \end{align*}
        $$

        Since the required tangent is perpendicular to this tangent, its slope will be $-\dfrac{1}{2}$.

        Let $\left( a, \dfrac{1}{4}a^2 \right)$ be the point of tangency of this tangent. Note that $f(a + h) = \dfrac{1}{4} \left( a + h \right)^2 = \dfrac{1}{4} \left( a^2 + 2ah + h^2 \right) = \dfrac{1}{4}a^2 + \dfrac{1}{2}ah + \dfrac{1}{4}h^2$. Then, the slope of the tangent to the function at this point can be written as

        $$
        \begin{align*} m_{\text{tangent}} &= \lim_{h \to 0} ~ \dfrac{f(a + h) - f(a)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\tfrac{1}{4}a^2 + \tfrac{1}{2}ah + \tfrac{1}{4}h^2 - \tfrac{1}{4}a^2}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\tfrac{1}{2}ah + \tfrac{1}{4}h^2}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\cancel{h} \left( \tfrac{1}{2}a + \tfrac{1}{4}h \right)}{\cancel{h}} \\ &= \lim_{h \to 0} ~ \left( \dfrac{1}{2}a + \dfrac{1}{4}h \right) \\ &= \dfrac{1}{2}a \end{align*}
        $$

        But this slope is equal to $-\dfrac{1}{2}$, so $\dfrac{1}{2}a = -\dfrac{1}{2}$ and hence $a = - 1$. Thus, the point is $\left( a, \dfrac{1}{4}a^2 \right) = \left(-1, \dfrac{1}{4} \right)$.

        Using $m = -\dfrac{1}{2}$, $x_0 = -1$, $y_0 = \dfrac{1}{4}$, we have that

        $$
        \begin{align*} y - \dfrac{1}{4} &= -\dfrac{1}{2}( x + 1 ) \\ y - \dfrac{1}{4} &= -\dfrac{1}{2}x - \dfrac{1}{2} \\ 4y - 1 &= -2x - 2 \\ 2x + 4y + 1 &= 0 \end{align*}
        $$

        is the required equation of the tangent. In $y = mx + b$ form, this is $y = -\dfrac{1}{2}x - \dfrac{1}{4}$.
