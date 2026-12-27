---
title: "Finding Equations of Tangent Lines"
source: "https://courseware.cemc.uwaterloo.ca/11/20/assignments/50"
course: "Calculus and Vectors"
---

# Finding Equations of Tangent Lines

## Lesson Part 1

### Introduction

Graphically, the derivative of $f(x)$ at $x=a$, $f'(a)$, represents the slope of the line tangent to the graph of $f(x)$ at the point $P\ (a,f(a))$.

![The graph of the function f of x and its tangent line at point P, where x equals a and y equals f of a.](../../../assets/cemc/calculus-and-vectors/f3324713-generaltangent.png)

Finding $f'(a)$ gives the slope of the tangent line.

The $y$-coordinate of the point of tangency can be determined by substituting $a$ into $f(x)$ to give $f(a)$.

Once we have the slope of the tangent line and a point on the tangent line, we have the necessary information for finding the equation of the tangent line.

### Examples

Let's begin with an example.

#### Example 1

Determine the equation of the tangent line to the curve $y=\dfrac{1}{\sqrt{x}}$ at $x=4$. Express the equation of this line in both standard and $y=mx+b$ form.

??? success "Solution"

    First, let's determine the point on the graph where the tangent line touches.

    Since $y=\dfrac{1}{\sqrt{x}}$, then when $x=4$, $y=\dfrac{1}{\sqrt{4}}= \dfrac{1}{2}$.

    Therefore, the point of tangency is $\left(4, \frac{1}{2}\right)$.

    Next, let's use the differentiation rules to find the derivative of $y$, with respect to $x$, which will lead us to finding the slope of the tangent line.

    Before differentiating, remember that we could express this function as a power of $x$ with a rational exponent.

    $$
    y= \dfrac{1}{\sqrt{x}} = x^{-1/2}
    $$

    Now, let's differentiate:

    $$
    \dfrac{dy}{dx} = -\dfrac{1}{2} x^{-\frac{3}{2}} = -\dfrac{1}{2(\sqrt{x})^3}
    $$

    Next, let's substitute the value of $x$ into $\dfrac{dy}{dx}$ to determine the slope of the tangent line at $x=4$.

    The notation $\left. \dfrac{dy}{dx}~\right\vert_{x=4}$ means to substitute $x=4$ into $\dfrac{dy}{dx}$.

    $$
    \left. \dfrac{dy}{dx}~\right\vert_{x=4} = -\dfrac{1}{2(\sqrt{4})^3}= -\dfrac{1}{2(2)^3} = -\dfrac{1}{16}
    $$

    Therefore, the slope of the tangent line to $f(x)=\dfrac{1}{\sqrt{x}}$ at $x=4$ is $-\dfrac{1}{16}$.

    Finally, we will use the slope of the tangent and the point of tangency to find the equation of the tangent line.

    slope $=-\frac{1}{16}$, point of tangency$= \left(4, \frac{1}{2}\right)$

    **Method 1**: Using slope and $y$-intercept form to find the equation of the tangent line.

    Substitute the slope and point of tangency into $y=mx+b$,

    $$
    \begin{align*} y &= mx + b \\ y &= \left(-\dfrac{1}{16}\right)x+b &\text{Substitute slope } m=-\dfrac{1}{16} \\ \dfrac{1}{2} &= \left(-\dfrac{1}{16}\right)(4)+b &\text{Substitute point } (x,y) = \left(4,\dfrac{1}{2}\right) \end{align*}
    $$

    Now simplify the expression and solve for $b$.

    $$
    \begin{align*} \dfrac{1}{2} &=-\dfrac{1}{4}+b &\text{Solve for} b \\ \dfrac{1}{2} + \dfrac{1}{4} &= b \\ \dfrac{3}{4} &= b \end{align*}
    $$

    In this case, $b = \dfrac{3}{4}$.

    Therefore, the equation of the tangent line in $y=mx+b$ form is $y=-\dfrac{1}{16}x+\dfrac{3}{4}$.

    We could rearrange this formula to express the equation in standard form.

    However, let's explore another method for determining the equation of a line.

    slope $=-\frac{1}{16}$, point of tangency$= \left(4, \frac{1}{2}\right)$

    **Method 2**: Using slope and point form of a line to find the equation of the tangent line.

    Consider a line with slope $m$ that passes through the specific point $(x_1, y_1)$.

    Using any other general point on the line, $(x,y)$, the slope of the line is then given by $m=\dfrac{y-y_1}{x-x_1}$.

    Rearranging this equation, we have $y-y_1=m(x-x_1)$ which is the formula for finding the equation of a line given the slope and any point.

    We will now use this equation, to determine the equation of the tangent line.

    Substitute $m_{\text{tangent}} = -\dfrac{1}{16}$ and $(x_1, y_1)=\left(4, \dfrac{1}{2}\right)$ into the formula, we can now simplify this equation and rearrange the terms all to be on one side, giving us the standard equation of the line.

    $$
    \begin{align*} y-y_1 &= m(x-x_1) \\ y-\left(\dfrac{1}{2}\right) &= \left(-\dfrac{1}{16}\right)[x-(4)] \\ y-\dfrac{1}{2} &= -\dfrac{1}{16}x+ \dfrac{1}{4} \\ 16y-8 &= -x+ 4 \\ x +16y- 12 &= 0 \end{align*}
    $$

    Therefore, the equation of the tangent line in standard form is $x +16y- 12 =0$.

#### Check Your Understanding A

##### Question

Determine the equation of the tangent line to the curve $y=-5 x^3-4 x^2+5$ at $x=-1$.

??? success "Answer"

    $y=-7 x-1$

    **Feedback**

    Since $y=-5 x^3-4 x^2+5$, we have $\dfrac{\mathrm{d} y}{\mathrm{~d} x}=-15 x^2-8 x$. When $x=-1$, $y=-5(-1)^3-4(-1)^2+5=6$, and so the point of tangency is $(-1,6)$. To find the slope of the tangent line at $x=-1$ we use the derivative:

    $$
    m=\left.\dfrac{\mathrm{d} y}{\mathrm{~d} x}\right|_{x=-1}=-15(-1)^2-8(-1)=-7 \text {. }
    $$

    Therefore the equation of the tangent line is given by

    $$
    \begin{aligned} y-y_1 &=m\left(x-x_1\right) \\ y-(6) &=(-7)(x-(-1)) \\ y &=-7(x+1)+6 \\ &=-7 x-1 \end{aligned}
    $$

#### Example 2

Find the equation of the line tangent to $y = x^2 + 6x + 9$ which has a slope of $6$.

Now try example 2 on your own and then we will look at its solution.

??? success "Solution"

    This question asks for the equation of the tangent line with a slope of $6$, which implies that there is only one such line.

    If we consider the graph of $y$, this function is a parabola which opens upwards.

    Any tangent line drawn to the left of its vertex will have a negative slope, while any tangent line drawn to the right of the vertex will have a positive slope.

    Furthermore, as the point of tangency is moved from left to right, the slope of the tangent line continuously increases.

    This tells us that every tangent drawn to a point on the graph of $y=x^2+6x+9$ will have a slope that is different from that at any other point.

    Thus, there exists only one point on the parabola where the tangent line has a slope of $6$.

    We already know the slope of the tangent line, but what is unknown is the point of tangency. We can use the slope of the tangent line to find the $x$-coordinate of the point of tangency.

    Start by differentiating $y = x^2 + 6x + 9$.

    $$
    \dfrac{dy}{dx}=2x+6
    $$

    Since $m_{tangent} = 6$, we know that $\dfrac{dy}{dx}=6$ at the point of tangency. We can substitute this amount into the equation for the derivative to find the value of $x$.

    $$
    \begin{align*} 6 &= 2x+6 \\ 0 &= 2x \\ x &= 0 \end{align*}
    $$

    Now that we know the $x$-coordinate of the point of tangency, let's substitute that into the original expression of $y$ to find it's $y$-coordinate.

    When $x = 0$, $y = (0)^2 + 6(0) + 9 = 9$.

    Thus, the point of tangency is $(0, 9)$.

    We now know the point of tangency and the slope of the tangent line. The slope is $6$ and the point of tangency is $(0,9)$.

    Substituting that into our general equation for the line using the point slope form, we can find the equation in general form.

    $$
    \begin{align*} y - y_1 &= m(x-x_1) \\ y - 9 &= 6(x-0) \\ 6x - y + 9 &= 0 \end{align*}
    $$

    ![The curve y equals x squared plus 6x plus 9 and its tangent 6x minus y plus 9 equals 0.](../../../assets/cemc/calculus-and-vectors/fddafe96-example2graph.png)

    Therefore, the equation of the line tangent line to $y = x^2 + 6x + 9$ having slope of $6$ is $6x-y+9 = 0$.

#### Example 3

At what point(s) does the curve $y = -\dfrac{1}{3}x^3 + \dfrac{3}{2}x^2$ have a tangent line with slope $-4$?

Example 3 is very similar to example 2.

There is a clue in the question here. Notice the addition of an “s” on the end of the word point.

??? success "Solution"

    Since we're looking for the point of tangency, like in Example 2, we are going to differentiate this expression and we are going to substitute the slope of the tangent into the derivative formula.

    Since $y = -\dfrac{1}{3}x^3 + \dfrac{3}{2}x^2$, then $\dfrac{dy}{dx} = -x^2 + 3x$. We want to find the values of $x$ where $\dfrac{dy}{dx} = -4$.

    $$
    \begin{align*} -4 &= -x^2 + 3x \\ 0 &= x^2-3x-4 \\ 0 &= (x-4)(x+1) \end{align*}
    $$

    Therefore, $x = 4$ or $x = -1$.

    In this case, we arrive at two values for $x$, which tells us that there are two points of tangency to this curve when the slope is $-4$.

    When $x = 4$,

    $$
    \begin{align*} y &= -\dfrac{1}{3}(4)^3 + \dfrac{3}{2}(4)^2 \\ &= -\dfrac{64}{3} + \dfrac{48}{2} \\ &= \dfrac{8}{3} \end{align*}
    $$

    When $x = -1$,

    $$
    \begin{align*} y &= -\dfrac{1}{3}(-1)^3 + \dfrac{3}{2}(-1)^2 \\ &= \dfrac{1}{3} + \dfrac{3}{2} \\ &= \dfrac{11}{6} \end{align*}
    $$

    Therefore, the tangent lines to the curve $y = -\frac{1}{3}x^3 + \frac{3}{2}x^2$ with slope $-4$ touch the curve at points $\left(4, \frac{8}{3}\right)$ and $\left(-1, \frac{11}{6}\right)$.

    Consider the diagram. How does the graph show you that there are only two points of tangency to this curve when the slope of the tangent is $-4$?

    ![The graph of y equals 1 over 3 times x cubed plus 3 over 2 times x squared and its tangent lines at x equals negative 1 and x equals 4.](../../../assets/cemc/calculus-and-vectors/27441851-example3.png)

    In the diagram above, two tangent lines (marked in red) with slope $-4$ can be drawn to the curve at the indicated points. These lines are parallel to each other. These are the only two points where the tangent line has slope $-4$.

#### Check Your Understanding B

##### Question 04

Determine the equations of all horizontal tangents to the curve $y=x^3+9 x^2+24 x+5$. Provide your answer in the form $y=c$.

??? success "Answer"

    The equations are $y=-15$ and $y=-11$.

    **Feedback**

    The tangent line to a curve $y$, at $x=a$, is horizontal if $\left.\dfrac{\mathrm{d} y}{\mathrm{~d} x}\right|_{x=a}=0$. We have

    $$
    \begin{aligned} &\begin{aligned} \dfrac{\mathrm{d} y}{\mathrm{~d} x} &=\dfrac{\mathrm{d}}{\mathrm{d} x}\left[x^3+9 x^2+24 x+5\right] \\ &=3 x^2+18 x+24 \\ &=3(x+2)(x+4) \end{aligned} \\ \end{aligned}
    $$

    and so $\dfrac{\mathrm{d} y}{\mathrm{~d} x}=0$ when $x=-2$ or $x=-4$. To determine the equations of the horizontal tangents we need to find the corresponding $y$-values:

    $\left.y\right|_{x=-2}=\{-2\}^3+9\{-2\}^2+24\{-2\}+5=-15$

    $\left.y\right|_{x=-4}=\{-4\}^3+9\{-4\}^2+24\{-4\}+5=-11$.

    Therefore the equations are $y=-15$ and $y=-11$.

## Lesson Part 2

### Summary

The flow chart shows how the derivative can be used in the mathematical and physical world. In physical applications, the derivative, $f'(x)$, is used to find instantaneous rates of change. Instantaneous rates of change are equivalent to finding the slope of the tangent, $m_{\text{tangent}}$, in the mathematical world. And once we have the slope of the tangent line, we can use the point of tangency, $P(a, f(a))$, and the slope of the tangent line to find the equation of a tangent line.

![](../../../assets/cemc/calculus-and-vectors/bb31d095-summarydiagram.png)

### Examples

To conclude this module, we will look at a more challenging problem.

#### Challenge Problem

Tangent lines are drawn from the point $(0,2)$ to the curve $y=-x^2-2$.

Find the points at which these tangent lines touch the curve. Illustrate your answer with a diagram.

Try this problem now on your own, and then we will look at the solution.

??? success "Solution"

    Any point on the curve $y=-x^2-2$ is of the form $(a,-a^2-2)$ for some $a\in\mathbb{R}$.

    Moreover, the slope of the tangent line to any point on the curve is given by the derivative

    $$
    \dfrac{dy}{dx}=-2x
    $$

    Thus, the slope of the tangent line at the point $(a,-a^2-2)$ is $m=-2a$.\
    Any tangent line drawn from $(0,2)$ to the graph of $y=-x^2-2$ must pass through the point $(0,2)$ and some point on the curve, say $(a,-a^2-2)$.\
    What is the slope of such a line?

    The slope of the line that passes through the point $(0,2)$ and a point on the curve $(a,-a^2-2)$ is given by

    $$
    \dfrac{(-a^2-2)-2}{a-0}
    $$

    Here we have the rise is the difference between the two $y$ values. And the run is the difference between the corresponding $x$ values. This simplifies to

    $$
    - \dfrac{a^2+4}{a}, \quad \text{ if } a\neq 0
    $$

    If $a=0$, then the line is vertical, which implies that it has infinite slope.

    The given line is tangent to the curve at $x=a$ if and only if the slope of this line is equal to the slope of the tangent line to the curve at the point $x=a$, which is $m=-2a$.

    We find all such (non-zero) values of $a$ by equating the two expressions as follows:

    $$
    -\dfrac{a^2+4}{a} =-2a, \quad a\neq 0
    $$

    Solving this equation,

    $$
    \begin{align*} a^2+4 &= 2a^2 \\ a^2 &= 4 \\ a &= \pm 2 \end{align*}
    $$

    We find that $a = \pm 2$.

    So the non-zero candidates are these two values of $a$. To complete this, we need to check $a = 0$.

    If $a=0$, then $m=-2(0)=0$, which is not the slope of the vertical line corresponding to $a=0$. So $a=0$ does not work.

    Therefore, there are two tangent lines that pass through the point $(0,2)$ and these occur at $x=-2$ and $x=2$.

    When $x=2$,

    $$
    \begin{align*} y &= -x^2 - 2 \\ &= -(2)^2 - 2 \\ &= -6 \end{align*}
    $$

    Therefore, one point of tangency is $(2,-6)$.

    When $x=-2$,

    $$
    \begin{align*} y &= -x^2 - 2 \\ &= -(-2)^2 - 2 \\ &= -6 \end{align*}
    $$

    Therefore, the other point of tangency is $(-2,-6)$.

    ![A graph showing tangent lines drawn from the point (0, 2) to the curve y equals negative x squared minus 2 touching the curve at the points (2, negative 6) and (negative 2, negative 6).](../../../assets/cemc/calculus-and-vectors/93461f4e-challengeproblem3.png)

    Therefore, we have two points of tangency $(2, -6)$, and $(-2, -6)$.

    Thus, the tangent lines drawn from the point $(0,2)$ to the curve $y=-x^2-2$ touch the curve at the points $(2,-6)$ and $(-2,-6)$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 02 |
| Lesson Part 1: Check Your Understanding B | Question 04 |

## Review

### Question 01

Determine the equation of the tangent line to the curve $y=4 x^3$ at $x=1$.

??? success "Answer"

    $y =12 x-8$

    **Feedback**

    Since $y=4 x^3$, we have $\dfrac{\mathrm{d} y}{\mathrm{~d} x}=12 x^2$. When $x=1$, $y=4(1)^3=4$, and so the point of tangency is $(1,4)$. To find the slope of the tangent line at $x=1$ we use the derivative:

    $$
    m=\left.\dfrac{\mathrm{d} y}{\mathrm{~d} x}\right|_{x=1}=12(1)^2=12
    $$

    Therefore the equation of the tangent line is given by

    $$
    \begin{aligned} y-y_1 &=m\left(x-x_1\right) \\ y-(4) &=(12)(x-(1)) \\ y &=12(x-1)+4 \\ &=12 x-8 \end{aligned}
    $$

### Question 02

Determine the equation of the tangent line to the curve $y=-5 x^3-4 x^2+5$ at $x=-1$.

??? success "Answer"

    $y=-7 x-1$

    **Feedback**

    Since $y=-5 x^3-4 x^2+5$, we have $\dfrac{\mathrm{d} y}{\mathrm{~d} x}=-15 x^2-8 x$. When $x=-1$, $y=-5(-1)^3-4(-1)^2+5=6$, and so the point of tangency is $(-1,6)$. To find the slope of the tangent line at $x=-1$ we use the derivative:

    $$
    m=\left.\dfrac{\mathrm{d} y}{\mathrm{~d} x}\right|_{x=-1}=-15(-1)^2-8(-1)=-7 \text {. }
    $$

    Therefore the equation of the tangent line is given by

    $$
    \begin{aligned} y-y_1 &=m\left(x-x_1\right) \\ y-(6) &=(-7)(x-(-1)) \\ y &=-7(x+1)+6 \\ &=-7 x-1 \end{aligned}
    $$

### Question 03

Determine the equation of the tangent line to the curve $y=5 \sqrt[3]{x}$ at the point $(8,10)$.

??? success "Answer"

    $y =\dfrac{5}{12} x+\dfrac{20}{3}$

    **Feedback**

    Since $y=5 x^{\frac{1}{3}}$, we have $\dfrac{\mathrm{d} y}{\mathrm{~d} x}=\dfrac{5}{3} x^{-\frac{2}{3}}$. The point of tangency is $(8,10)$. To find the slope of the tangent line at $x=8$ we use the derivative:

    $$
    \begin{align*} m&=\left.\dfrac{\mathrm{d} y}{\mathrm{~d} x}\right|_{x=8} \\&=\dfrac{5}{3}(8)^{-\frac{2}{3}}\\&=\dfrac{5}{12} \end{align*}
    $$

    Therefore the equation of the tangent line is given by

    $$
    \begin{aligned} y-y_1 &=m\left(x-x_1\right) \\ y-(10) &=\left(\dfrac{5}{12}\right)(x-(8)) \\ y &=\dfrac{5}{12}(x-8)+10 \\ &=\dfrac{5}{12} x+\dfrac{20}{3} \end{aligned}
    $$

### Question 04

Determine the equations of all horizontal tangents to the curve $y=x^3+9 x^2+24 x+5$. Provide your answer in the form $y=c$.

??? success "Answer"

    The equations are $y=-15$ and $y=-11$.

    **Feedback**

    The tangent line to a curve $y$, at $x=a$, is horizontal if $\left.\dfrac{\mathrm{d} y}{\mathrm{~d} x}\right|_{x=a}=0$. We have

    $$
    \begin{aligned} &\begin{aligned} \dfrac{\mathrm{d} y}{\mathrm{~d} x} &=\dfrac{\mathrm{d}}{\mathrm{d} x}\left[x^3+9 x^2+24 x+5\right] \\ &=3 x^2+18 x+24 \\ &=3(x+2)(x+4) \end{aligned} \\ \end{aligned}
    $$

    and so $\dfrac{\mathrm{d} y}{\mathrm{~d} x}=0$ when $x=-2$ or $x=-4$. To determine the equations of the horizontal tangents we need to find the corresponding $y$-values:

    $\left.y\right|_{x=-2}=\{-2\}^3+9\{-2\}^2+24\{-2\}+5=-15$

    $\left.y\right|_{x=-4}=\{-4\}^3+9\{-4\}^2+24\{-4\}+5=-11$.

    Therefore the equations are $y=-15$ and $y=-11$.

## Exercises

1.  Determine the equation of the tangent line to the curve at the specified $x$ value.

    <!-- -->

    a.  $y = x^{2} +3x,\ x=2$
    b.  $y = \dfrac{1}{2}\sqrt{x}, \ x=4$
    c.  $y = x - \dfrac{1}{x}, \ x=-1$
    d.  $y = \dfrac{5}{x^{2}} + \dfrac{1}{\sqrt{x}},~ x=1$

2.  Determine the equations of the tangent lines to the curve $y = 3x^{2} - 3x + 2$ at the point $(1, 2)$ and the point $(-1, 8)$.

3.  <!-- -->

    a.  At what point(s) does the curve $y=x^{2}-x+1$ have a tangent line with slope $-1$?
    b.  Determine the equation of the tangent line to each point found in (a).

4.  <!-- -->

    a.  At what point(s) does the curve $y=2x^{3}-7$ have a tangent line that is parallel to the line $y = 6x+5$?
    b.  Determine the equation of the tangent line to each point found in (a).

5.  Determine the equations of all horizontal lines that are tangent to the curve $y=x^{3} + 4x^{2} - 3x + 1$.

6.  At which $x$ values does the curve $y=\frac{1}{2}x^{4}+\frac{4}{3}x^{3} - x^{2} - 6x + 7$ have a tangent line that is perpendicular to the line $2y - x + 6=0$?

7.  The tangent line to a curve $y = f(x)$ at $x=2$ passes through the points $(0,-20)$ and $(5,40)$. What are the values of $f(2)$ and $f'(2)$?

8.  The tangent line to a curve $y = f(x)$ at $x=1$ passes through the point $(4,9)$. If $f(1) = 3$, then what is the value of $f'(1)$?

9.  The tangent line to a curve $y = f(x)$ at $x=3$ has $x$-intercept $\frac{10}{3}$ and $y$-intercept $-10$. What are the values of $f(3)$ and $f'(3)$?

10. Determine the value of the constant $k$ so that the line $y = 4x-1$ is tangent to the parabola $y = x^{2} + k$.

11. Find the equations of the tangents to the curve $y = x^{2}+x$ that pass through the point $(2,2)$. Illustrate your answer with a sketch.

12. A tangent line is drawn from the point $(-3,2)$ to the curve $y = 2 \sqrt{x}$. Find all possible points of tangency. Illustrate your answer with a sketch.

??? success "Answers"

    1.  <!-- -->

        a.  $y -10 = 7(x-2)$
        b.  $y -1=\frac{1}{8}(x-4)$
        c.  $y =2(x+1)$
        d.  $y -6 = -\frac{21}{2}(x-1)$

    2.  The tangent line passing through the point $(1,2)$ has equation $y - 2 = 3(x-1)$.\
        The tangent line passing through the point $(-1,8)$ has equation $y - 8 = -9(x+1)$.

    3.  <!-- -->

        a.  $x=0$
        b.  $y = 1-x$

    4.  <!-- -->

        a.  $(1, -5)$ and $(-1, -9)$
        b.  At $(1, -5)$, the equation of the tangent is $y + 5 = 6(x-1)$.\
            At $(-1, -9)$, the equation of the tangent is $y + 9 = 6(x+1)$.

    5.  $y=19, y=\frac{13}{27}$

    6.  $x=1$, $x=-1$ and $x=-2$

    7.  $f(2) = 4$ and $f'(2) = 12$

    8.  $f'(1) = 2$

    9.  $f(3) =-1$ and $f'(3) = 3$

    10. $k=3$

    11. $y=x$ and $y = 9x-16$\
        ![Graph of f(x)=x^2+x, tangent at x=4 with equation y=9x-16, tangent at x=0 with equation y=x, tangents intersect at (2,2)](../../../assets/cemc/calculus-and-vectors/e7e913e4-answer11.png)

    12. Exactly one possible point of tangency, at $(9, 6)$, with equation $y - 6 = \frac{1}{3}(x-9)$\
        ![Graph of y=2sqrt(x) with tangent line at (9,6), passing through (-3,2)](../../../assets/cemc/calculus-and-vectors/06cdc309-answer-solution12.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Since $y = 3x^{2} - 3x + 2$, $\dfrac{dy}{dx} = 6x - 3$. The slope of the tangent line at $x=1$ is $6(1) - 3 = 3$ and so an equation for the tangent line passing through the point $(1,2)$ is

        $$
        y - 2 = 3(x-1)
        $$

        The slope of the tangent line at $x = -1$ is $6(-1) - 3 = -9$ and so an equation for the tangent line passing through the point $(-1,8)$ is

        $$
        y - 8 = -9(x+1)
        $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The derivative is $\dfrac{dy}{dx} = 6x^{2}$, so the tangent is parallel to the line $y=6x+5$ when $\dfrac{dy}{dx} =6x^{2} = 6$.

            $$
            \frac{dy}{dx} = 6x^{2} = 6 \implies x^{2} = 1 \implies x = \pm1
            $$

            so there are two points, $(1, -5)$ and $(-1, -9)$, at which the tangent is parallel to the line $y=6x+5$.

        b.  At $(1, -5)$, the equation of the tangent is $y +5 = 6(x-1)$. At $(-1, -9)$, the equation of the tangent is $y +9 = 6(x+1)$.

    5.  There is no solution provided for this question.

    6.  First, find the slope of the given line.

        $$
        2y - x + 6=0 \implies 2y = x-6 \implies y = \frac{1}{2} x - 3
        $$

        and so the slope is $m = \frac{1}{2}$. All lines that are perpendicular to this line have a slope of $-\frac{1}{m} = - \frac{1}{1/2} = -2$ and so we look for the points on the curve $y=\frac{1}{2}x^{4}+\frac{4}{3}x^{3} - x^{2} - 6x + 7$ where the tangent line has slope $-2$. Since

        $$
        \dfrac{dy}{dx} = \frac{1}{2}(4x^{3}) + \frac{4}{3}(3x^{2}) - 2x - 6 = 2x^{3} + 4x^{2} - 2x - 6
        $$

        we need to find the values of $x$ that satisfy

        $$
        \frac{dy}{dx} = 2x^{3} + 4x^{2} - 2x - 6 =-2
        $$

        $$
        \begin{align*} 2x^{3} + 4x^{2} - 2x - 6 &=-2\\ 2x^{3} + 4x^{2} - 2x - 4 &=0\\ 2(x^{3} + 2x^{2} - x - 2) &= 0\\ \end{align*}
        $$

        By the rational roots theorem, the possible rational roots of the cubic $g(x) = x^{3} + 2x^{2} - x - 2$ are $x= \pm1, \pm2$. We check these four possibilities and find that $g(1) = g(-1) = g(-2) = 0$ and so

        $$
        2(x-1)(x+1)(x+2) =0
        $$

        Therefore, the tangent to the curve is perpendicular to the given line at $x=1$, $x=-1$, and $x=-2$.

    7.  There is no solution provided for this question.

    8.  Since the tangent line at $x=1$ also passes through the point $(1, f(1))$, we are given two points on the line: $(4,9)$ and $(1, 3)$. So the slope of the tangent at $x=1$ is

        $$
        m = \frac{9-3}{4-1} = \frac{6}{3} = 2
        $$

        and hence $f'(1) = 2$.

    9.  There is no solution provided for this question.

    10. The line $y=4x-1$ has slope $4$ and so this line can only be tangent to the parabola at an $x$ value where $\dfrac{dy}{dx} = 4$. Since $y = x^{2} +k$, where $k$ is a constant, $\dfrac{dy}{dx} = 2x + 0 = 2x$ and hence $\dfrac{dy}{dx} = 4$ exactly when $x=2$. The corresponding $y$-value for $x=2$ is

        $$
        y = (2)^{2} + k = 4 + k
        $$

        so the equation of the tangent to the parabola $y = x^{2} + k$ at $x=2$ is given by

        $$
        \begin{align*} y - (4+k) &= 4(x-2) \\ y &= 4x-8 +(4+k) \\ y &= 4x -4 + k \end{align*}
        $$

        We need $y = 4x - 4 + k = 4x - 1$ so $k=3$.

    11. There is no solution provided for this question.

    12. Any point on the curve $y=2\sqrt{x}$ is of the form $\left(a, 2\sqrt{a}\right)$ for some real number $a \geq 0$. Also, the slope of the tangent line to any point on the curve is calculated using the derivative

        $$
        \dfrac{dy}{dx} = 2 \left(\dfrac{1}{2} x^{-\frac{1}{2}} \right) = \dfrac{1}{\sqrt{x}}
        $$

        and so the slope of the tangent at the point $\left(a, 2\sqrt{a}\right)$ is $m = \dfrac{1}{\sqrt{a}}$.

        It follows that the equation of the tangent at $x=a$ is

        $$
        y - 2 \sqrt{a} = \frac{1}{\sqrt{a}}(x-a)
        $$

        We need to find all tangent lines that pass through the point $(-3,2)$. For the above line to pass through the point $(-3,2)$ we must have

        $$
        \begin{align*} 2 - 2 \sqrt{a} &= \frac{1}{\sqrt{a}}(-3-a)\\ 2\sqrt{a} - 2a &= -3-a\\ 2 \sqrt{a} - a + 3 &= 0 \end{align*}
        $$

        Let $A = \sqrt{a}$. Then the above equation becomes $2A - A^{2} + 3 = 0$ which factors as $(3-A)(A+1) = 0$ and hence $A = -1,3$. Since $A =\sqrt{a} \geq 0$, we only have the positive solution $A = 3$ and thus $a = 9$. Therefore, there is exactly one possible point of tangency. At $x=9$, $y = 2\sqrt{9} = 6$, and the equation of the tangent is

        $$
        y - 6 = \frac{1}{3}(x-9)
        $$

        ![Graph of y=2sqrt(x) with tangent line at (9,6), passing through (-3,2)](../../../assets/cemc/calculus-and-vectors/06cdc309-answer-solution12.png)
