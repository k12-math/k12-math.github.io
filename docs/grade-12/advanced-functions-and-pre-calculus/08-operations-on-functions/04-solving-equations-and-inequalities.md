---
title: "Solving Equations and Inequalities"
source: "https://courseware.cemc.uwaterloo.ca/8/38/assignments/305"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Equations and Inequalities

## Lesson Part 1

### Introduction

#### In This Module

We will explore a variety of ways to solve equations and inequalities that involve a combination of functions.

### Examples

#### Example 1

Solve $2^{x} + x^{2} - 3 = 0$ to two decimal places of accuracy.

??? success "Solution"

    The equation $2^{x} + x^{2} - 3 = 0$ (involving an exponential and quadratic term) cannot be solved by conventional algebraic methods.

    Consider the equivalent equation $2^{x} = -x^{2} + 3$.

    From this equation we can identify two familiar functions, the exponential function, $f(x) = 2^{x}$, and the quadratic function, $g(x) = -x^{2} + 3$. We can use our knowledge of these functions to help us identify the roots to the equation.

    First, sketch the graphs of $f(x) = 2^{x}$ and $g(x) = -x^{2} + 3$.

    ![Graph of f and g.](../../../assets/cemc/advanced-functions-and-pre-calculus/2aeff40e-ex1_1.png)

    By definition, $2^{x} = -x^{2} + 3$ when $f(x) = g(x)$.

    By determining where the two functions intersect, we can solve this equation. Since $f(x)$ is an increasing function over its domain and $g(x)$ is a parabola opening downwards, we know that there are only two points of intersection, as shown in the graph. They intersect somewhere in the interval $-2 \lt x \lt -1$ and they also intersect at $x = 1$.

    By substitution, we can verify the intersection at $x = 1$ showing $f(1) = 2^{1} = 2$ and $g(1) = -(1)^{2} + 3 = 2$. Thus, one solution to the equation is $x = 1$.

    Using a systematic guess and check method, we can estimate the location of the other point of intersection to two decimal places of accuracy. This point occurs somewhere in the interval $-2 \lt x \lt -1$. Let's check $x=-1.7$, as the point of intersection appears closer to $-2$ than $-1$. As we carry out these calculations, we will round values to four decimal places whenever necessary. This should be sufficient for the comparisons we will make.

    | $x$ | $f(x)=2^{x}$ | $g(x) = -x^{2} + 3$ | $f(x) - g(x)$ |
    | --- | --- | --- | --- |
    | $-1.7$ | $2^{-1.7} \approx 0.3078$ | $-(-1.7)^{2} + 3 = 0.11$ | $0.1978$ |

    At $-1.7$, the exponential function with a value of approximately $0.3078$ is slightly above the quadratic function with the value $0.11$.

    From the graph, we see the exponential function changes from being above the quadratic to being below at the point of intersection. This tells us the point of intersection is to the right of $-1.7$. So we will now check the value of each function at $x=-1.6$.

    | $x$ | $f(x)=2^{x}$ | $g(x) = -x^{2} + 3$ | $f(x) - g(x)$ |
    | --- | --- | --- | --- |
    | $-1.7$ | $2^{-1.7} \approx 0.3078$ | $-(-1.7)^{2} + 3 = 0.11$ | $0.1978$ |
    | $-1.6$ | $2^{-1.6} \approx 0.3299$ | $-(-1.6)^{2} + 3 \approx 0.44$ | $-0.1101$ |

    This time, the exponential function is below the quadratic. Since $f(-1.7) \gt g(-1.7)$ and $f(-1.6) \lt g(-1.6)$, the two functions intersect somewhere between $-1.7$ and $-1.6$.

    Looking at the differences in the values of $f(x)-g(x)=0.1978$ (corresponding to $x=-1.7$) and $f(x)-g(x)=0.-0.1101$ (corresponding to $x=-1.6$), we can conclude that the value of $x$ we seek is closer to $-1.6$. Remember that $f(x)-g(x)=0$ where $f(x)$ intersects $g(x)$. We want the difference in the values of the two functions to be as close as possible to $0$. We then try $-1.63$ and finally, $-1.64$.

    | $x$ | $f(x)=2^{x}$ | $g(x) = -x^{2} + 3$ | $f(x) - g(x)$ |
    | --- | --- | --- | --- |
    | $-1.7$ | $2^{-1.7} \approx 0.3078$ | $-(-1.7)^{2} + 3 = 0.11$ | $0.1978$ |
    | $-1.6$ | $2^{-1.6} \approx 0.3299$ | $-(-1.6)^{2} + 3 \approx 0.44$ | $-0.1101$ |
    | $-1.63$ | $2^{-1.63} \approx 0.3231$ | $-(-1.63)^{2}+3 \approx 0.3431$ | $-0.0200$ |
    | $-1.64$ | $2^{-1.64} \approx 0.3209$ | $-(-1.64)^{2} + 3 = 0.3104$ | $0.0104$ |

    Using the facts that $f(-1.64) - g(-1.64) \gt 0$ and $f(-1.63) - g(-1.63) \lt 0$, the functions will intersect somewhere between these two values of $x$. We must find $x$ to two decimal places of accuracy. The difference in $y$-values at $x=-1.64$ is closest to $0$.

    That is, $\lvert f(-1.64) - g(-1.64) \rvert \lt \lvert f(-1.63) - g(-1.63) \rvert$, so we can conclude that $f(x) = g(x)$ at approximately $x = -1.64$, to within two decimal places of accuracy.

    Therefore, the equation $2^{x} + x^{2} - 3 = 0$ has two solutions: $x \approx -1.64$ and $x = 1$.

    We refer to this guess-and-check approach as a systematic guess-and-check method, since knowledge and reason was used to identify appropriate test values, allowing us to estimate the solution in an effective manner. Graphing technology and other forms of computer applications can provide an efficient way to solve equations such as this one, where solutions are not attainable using standard algebraic techniques. We will determine the solution to the inequality in the next example using the graphing tool provided in this module.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Examples

#### Example 2

Solve $\sin(x) \geq \dfrac{1}{x}$ for $x$ in the interval $\left[ 0, \pi \right]$. Express the solution in interval notation, accurate to two decimal places.

As was demonstrated in previous units and modules, there are different approaches that can be taken to solve inequalities graphically.

##### Solution — Method 1

One way to solve this inequality is to graph $f(x)=\sin(x)$, and $g(x)=\dfrac{1}{x}$, and determine when $f(x) \geq g(x)$.

![Graph of f and g and points of intersection (1.1142, 0.8975) and (2.7726, 0.3607).](../../../assets/cemc/advanced-functions-and-pre-calculus/45095396-ex2_1_combined.png)

Using graphing technology, we can determine that in the interval $\left[ 0, \pi \right]$, $f(x) = g(x)$ when $x \approx 1.11$ or $x\approx 2.77$.

We know $f(x) \gt g(x)$ when the graph of $f(x)$ is above the graph of $g(x)$.

Thus, $\sin(x) \geq \dfrac{1}{x}$ for all real $x$, $x \in \left[ 1.11, 2.77 \right]$, these values being within two decimal places of accuracy.

##### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Solution — Method 2

Alternately we can determine the solution using the graphical one function. Working with the equivalent inequality,

$$
\sin(x) - \dfrac{1}{x} \geq 0
$$

we graph $f(x) = \sin(x) - \dfrac{1}{x}$ as well as $g(x)=0$ and determine when $f(x) \geq 0$ in the interval $\left[ 0, \pi \right]$.

![Graph of f and g and points of intersection (1.1142, 0) and (2.7726, 0).](../../../assets/cemc/advanced-functions-and-pre-calculus/f856e667-ex2_2_combined.png)

We see that $f(x) = 0$ when $x \approx 1.11$ or $x \approx 2.77$.

Also, $f(x) \gt 0$ when the graph of $f(x)$ is above the $x$-axis.

Thus, $\sin(x) - \dfrac{1}{x} \geq 0$ for all real $x$, $x \in \left[ 1.11, 2.77 \right]$.

Therefore, $\sin(x) \geq \dfrac{1}{x}$ for all real $x$, $x \in \left[ 1.11, 2.77 \right]$.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

#### Example 3—Part A

Given $h(x) = 2x - 1$ and $k(x) = \sqrt{x}$, find all possible $x$, $x \in \mathbb{R}$, such that

$$
h(x + 1) - 2k(x + 5) = 0
$$

??? success "Solution"

    To solve this equation, it may help to first, find $h(x+1)$ and $2k(x+5)$.

    Making the appropriate substitutions, we obtain

    $$
    h(x+1) = 2(x+1) - 1 = 2x +1 \qquad \text{and} \qquad 2k(x+5) = 2\sqrt{x+5}
    $$

    Thus,

    $$
    \begin{align*} h(x+1) - 2k(x+5) & = 0\\ 2x + 1 - 2\sqrt{x+5} & = 0 \end{align*}
    $$

    Such an equation is said to be a radical equation. A radical equation has at least one occurrence of the variable within a radical symbol. The radical symbol indicates a root, whether it be a square root, cube root, or some other root.

    The expression inside the radical symbol is called the radicand. In this case, the radicand, $x + 5$, is under a square root symbol.

    By isolating the radical term $2x + 1 = 2\sqrt{x+5}$, we can identify two familiar functions,

    $$
    f(x) = 2x + 1 \qquad \text{and} \qquad g(x) = 2\sqrt{x+5}
    $$

    that could be used to estimate a solution to this equation, with or without the aid of graphing technology, as was done in the last two examples.

    Using a Maple worksheet, we see that the two functions intersect at approximately, $(2.1794, 5.3589)$.

    ![Graph of f and g and intersection point, (2.1794, 5.3589).](../../../assets/cemc/advanced-functions-and-pre-calculus/2edd4956-ex3_1.png)

    Thus, a solution to the equation is approximately $2.18$. We know that the graphs of these two functions will not intersect again. So this is the only solution to the equation.

    A radical equation can sometimes be solved algebraically.

    We can undo the square root operation in this equation by squaring both sides of the equation.

    $$
    \begin{align*} {\color{BrickRed}\left(\right.}2x+1{\color{BrickRed}\left.\right)^{2}} & = {\color{BrickRed}\left(\right.}2 \sqrt{x+5} {\color{BrickRed}\left.\right)^{2}}\\ 4x^2 + 4x + 1 & = 4(x+5) \end{align*}
    $$

    However, in doing so, we create a new equation that may not necessarily be equivalent to the original equation. That is, the new equation may not have the exact same solution as the original equation.

    If we consider the graphs of $f(x) = 4x^2 + 4x + 1$ and $g(x) = 4x + 20$, we can identify two points of intersection, indicating two solutions for $f(x) = g(x)$.

    ![Graph of f and g and intersection point (2.1794, 28.7178).](../../../assets/cemc/advanced-functions-and-pre-calculus/dabf4951-ex3_seq2.png)

    ![Graph of f and g and intersection point (-2.1794, 11.2822)](../../../assets/cemc/advanced-functions-and-pre-calculus/ce16f15b-ex3_seq3.png)

    One solution we can identify from this pair of graphs is $x \approx 2.18$; the same as the single solution that was identified previously $(2.1794, 28.7178)$. However, there is an extra solution, generated by the squaring process.

    When raising both sides of the equation to a power (in this case we are squaring both sides), the resulting equation may have additional roots that are not roots of the original equation.

    These extraneous roots must not be included in the solution.

    One way to identify extraneous roots is to substitute each root into the original equation to determine if it is a valid solution. Another way is to determine all restrictions on $x$ in the original equation prior to squaring. These restrictions are due to the radical, and are lost after squaring.

    In particular, since $2x+1 = 2\sqrt{x+5}$, we must consider

    $$
    \begin{align*} x + 5 & \geq 0\\ x & \geq -5 \end{align*}
    $$

    and

    $$
    \begin{align*} 2x+1 & \geq 0\\ x \geq -\dfrac{1}{2} \end{align*}
    $$

    For $x$ to satisfy both of these conditions, $x \geq -\dfrac{1}{2}$. We can use this information later to identify any extraneous roots in the solution.

    Let's return now to solve the original equation. To solve $2x + 1 - 2\sqrt{x+5} = 0$, isolate the radical term and square both sides of the equation. (If you square before isolating the radical, you will still have radical terms in the expanded form. You can try this and see for yourself.)

    $$
    \begin{align*} {\color{BrickRed}\left(\right.}2x+1{\color{BrickRed}\left.\right)^{2}} & = {\color{BrickRed}\left(\right.}2\sqrt{x+5}{\color{BrickRed}\left.\right)^{2}}\\ 4x^2+4x+1 & = 4(x+5)\\ 4x^2 + 4x+1 & = 4x+20\\ 4x^2-19 & = 0\\ x^2 & = \dfrac{19}{4}\\ x & = \pm \dfrac{\sqrt{19}}{2} \quad (\approx \pm 2.18) \end{align*}
    $$

    From the restrictions found previously, we know $x \geq -\dfrac{1}{2}$, so $x = \dfrac{\sqrt{19}}{2} \approx 2.18$ is the only solution to $h(x+1) - 2k(x+5) = 0$.

    Thus, $x = -\dfrac{\sqrt{19}}{2}$ is an extraneous root. The solution found previously using graphing technology verifies the solution found using this algebraic approach.

#### Example 3—Part B

Given $h(x) = 2x - 1$ and $k(x) = \sqrt{x}$, find all possible $x$, $x \in \mathbb{R}$, such that

$$
h(k(x)) + k(h(x)) = 2
$$

??? success "Solution"

    The second part to this question is a bit more challenging.

    First, find $h(k(x))$ and $k(h(x))$.

    To find $h(k(x))$, substitute the expression for $k(x)$ into $h$.

    $$
    \begin{align*} h(k(x)) & = h(\sqrt{x})\\ & = 2\sqrt{x} - 1 \end{align*}
    $$

    To find $k(h(x))$, substitute the expression for $h(x)$ into $k$.

    $$
    \begin{align*} k(h(x)) & = k(2x-1)\\ & = \sqrt{2x-1} \end{align*}
    $$

    To solve $h(k(x)) + k(h(x)) = 2$, we must solve the equation

    $$
    2\sqrt{x} - 1 + \sqrt{2x - 1} = 2
    $$

    There are obvious restrictions on $x$ for this equation. We can identify these restrictions now in order to help us identify extraneous roots later; or we can verify any root found later using substitution. Let's opt to verify by substitution.

    We solve square root equations by isolating the radical and squaring both sides. This equation is more challenging in that it has two radical terms. To simplify this squaring process, we will rearrange the equation such that the radical terms are on opposite sides of the equation. At the same time, we will group the constant terms on the side with the simplest radical (just trying to keep things simple).

    $$
    \sqrt{2x-1} = 3 - 2\sqrt{x}
    $$

    Look what happens when we square both sides of this equation. The resulting equation still has a radical term.

    $$
    \begin{align*} {\color{BrickRed}\left(\right.}\sqrt{2x - 1}{\color{BrickRed}\left.\right)^{2}} & = {\color{BrickRed}\left(\right.}3 - 2\sqrt{x}{\color{BrickRed}\left.\right)^{2}}\\ 2x - 1 & = 9 - 12\sqrt{x} + 4x \end{align*}
    $$

    This time, we can isolate the radical and simplify the equation.

    $$
    \begin{align*} 12\sqrt{x} & = 2x + 10\\ 6\sqrt{x} & = x+5 \end{align*}
    $$

    We will need to square both sides one more time.

    $$
    \begin{align*} {\color{BrickRed}\left(\right.}6\sqrt{x}{\color{BrickRed}\left.\right)^{2}} & = {\color{BrickRed}\left(\right.}x+5{\color{BrickRed}\left.\right)^{2}}\\ 36x & = x^2 + 10x + 25 \end{align*}
    $$

    The resulting quadratic equation can be solved by factoring.

    $$
    \begin{align*} x^2 - 26x + 25 & = 0\\ (x-1)(x-25) & = 0\\ x=1 \quad & \text{or} \quad x=25 \end{align*}
    $$

    We can verify the solutions $x = 1$ and $x = 25$ by substituting each into the original equation,

    $$
    2\sqrt{x} - 1 + \sqrt{2x-1} = 2
    $$

    When $x = 1$,

    $$
    \begin{align*} \text{L.S.} & =2\sqrt{1} - 1 + \sqrt{2(1) - 1}\\ & = 2 - 1 + 1\\ & = 2\\ & = \text{R.S.} \end{align*}
    $$

    When $x = 25$,

    $$
    \begin{align*} \text{L.S.} & =2\sqrt{25} - 1 + \sqrt{2(25) - 1}\\ & =10-1+7\\ & = 16\\ & \neq \text{R.S.} \end{align*}
    $$

    Therefore, $x = 1$ is the only solution to $h(k(x)) + k(h(x)) = 2$, with $x = 25$ being an extraneous root.

    Due to the complexity of this equation and the fact that squaring was applied twice to solve the equation, it was much simpler to identify extraneous roots through substitution at the end as opposed to identifying all the restrictions on the variable $x$, as was done in the first part of this question. The important thing is to check for extraneous roots.

### Summary

In this module, we have reviewed and introduced various techniques that can be used to solve equations and inequalities, particularly ones involving a combination of functions. Some key points presented in this module are summarised here. You may wish to take a moment to read through this summary before tackling questions in the exercise.

<!-- -->

-   Not all equations can be solved using conventional algebraic techniques, particularly those involving a combination of different functions.
-   A solution to an equation $f(x) = g(x)$ can be identified using a systematic guess and check procedure. If possible, graph $y = f(x)$ and $y = g(x)$ first, then determine reasonable test values from the intersection point(s) of the two functions.
-   Graphing technology can be used to solve $f(x) = g(x)$; either by determining where $y = f(x)$ and $y = g(x)$ intersect or by determining the $x$-intercepts of the difference function $y = f(x) - g(x)$, or $y = g(x) - f(x)$.
-   When solving inequalities, determine the roots to the corresponding equation first. Using these roots and keeping in mind any restrictions on the variable, identify intervals of $x$ that satisfy the inequality. The graph of the corresponding function (or functions) will help in identifying the solution.
-   Equations involving radicals can sometimes be solved algebraically. This will require raising both sides of the equation to a power (such as squaring both sides), which can result in extraneous solutions (roots that are not solutions to the original equation). It is necessary to verify solutions through substitution using the original equation or by considering all restrictions on the variable in the original equation.

## Exercises

1.  Given $f(x) = \log_{2}(x + 4)$ and $g(x) = \frac{1}{6}x + 2$:

    <!-- -->

    a.  Sketch the graphs of $f$ and $g$ on the same set of axes.

    b.  Using the graphs of these functions, identify the roots of the equation

        $$
        \log_2(x + 4) = \frac{1}{6}x + 2
        $$

        Verify your solutions algebraically.

    c.  For what values of $x$ is $\log_{2}(x + 4) \leq \frac{1}{6}x + 2$?

2.  Use a systematic guess and check method to solve $\left( \frac{1}{2} \right)^x - 1 = \sqrt{x + 3}$. State your answer(s) to one decimal place of accuracy.

3.  Solve each of the following equations using graphing technology. Round your answers to two decimal places of accuracy.

    <!-- -->

    a.  $x^2 - x - 2 = \sin^2(x)$ (Note: $x$ must be in radians.)
    b.  $2^x = 3^x - 4$

4.  Without the use of graphing technology, solve $\frac{2}{x} \gt 3^x + 1$. Express your answer in interval notation to two decimal places of accuracy.

5.  Solve the following inequalities using graphing technology. Express the solution in interval notation, rounding to the nearest hundredth.

    <!-- -->

    a.  $2^x - x^2 - 1 \leq 0$
    b.  $3 - \log_3(x + 1) \geq 2\sqrt{7 - x}$
    c.  $2\sin\left( \frac{\pi}{2}x \right) \lt 2^x - 2$ where $x \in [-4, 4]$
    d.  $\sqrt[5]{9-x^2} \geq x^2+1$

6.  Identify any restrictions on $x$, then solve the equation algebraically. If necessary, round your answers to the nearest hundredth.

    <!-- -->

    a.  $2\sqrt{x - 3} = 5$
    b.  $\sqrt{2x + 5} = \frac{1}{2}x$
    c.  $2x - \sqrt{x^2 + 3} = 1$

7.  Determine, algebraically, all points of intersection of the two functions $f(x) = -\frac{1}{2}x - 3$ and $g(x) = -2\sqrt{x + 2}$. Illustrate the situation graphically.

8.  Consider the function $h(x) = \sqrt{4 - x} + 2\sqrt{x} - 4$.

    <!-- -->

    a.  State the domain of the function.
    b.  Determine the $x$-intercepts of the function.
    c.  Using the graphs of $f(x) = \sqrt{4 - x}$ and $g(x) = 2\sqrt{x} - 4$ sketch the graph of $y = h(x)$.

9.  Determine all real $n$ such that the sum of the number $n$ and its square root is equal to $1$.

10. The surface area, $S$, of a right circular cone is given by $S=\pi r \sqrt{r^2+h^{2}}$. What radius, $r$, would make a cone of height $\sqrt{5}$ m and surface area $100$ m$^2$? State your answer to 3 decimal places of accuracy.

11. <!-- -->

    a.  Explain how the graph of the quotient function $y = \dfrac{f(x)}{g(x)}$, where $g(x) \neq 0$ for $x \in \mathbb{R}$, can be used to solve the equation $f(x) - g(x) = 0$.
    b.  Use the graph of $y=\dfrac{x^2 + 4}{2^x}$ provided to help you approximate the solution(s) to $x^2 + 4 - 2^x = 0$, to one decimal place of accuracy.\
        ![Graph of y=(x^2+4)/(2^x)](../../../assets/cemc/advanced-functions-and-pre-calculus/ea86d6d4-exercise11.png)
    c.  Use the graph and your findings from part b) to solve $2^x \lt x^2 + 4$.

12. Consider the equation $\left\lvert 2x - 6 \right\rvert = -\frac{1}{2}x + 9$.

    <!-- -->

    a.  Solve the equation graphically.

    b.  Using the fact that the function $f(x) = \left\lvert 2x - 6 \right\rvert$ can be defined as

        $$
        f(x) = \begin{cases} 2x - 6 & x \geq 3 \\ -2x + 6 & x \lt 3 \end{cases}
        $$

        solve the equation $\left\lvert 2x - 6 \right\rvert = -\frac{1}{2}x + 9$ algebraically.

??? success "Answers"

    1.  <!-- -->

        a.  ![Graphs of f(x)=log2(x+4) and g(x)=(1/6)x+2 intersecting at (0,2), (12,4)](../../../assets/cemc/advanced-functions-and-pre-calculus/29311354-answer1a.png)
        b.  $x = 0$ or $x = 12$
        c.  $-4 \lt x \leq 0$ or $x \geq 12$

    2.  $x \approx -1.2$

    3.  <!-- -->

        a.  $x \approx -1.28$ or $x \approx 2.20$
        b.  $x \approx 1.85$

    4.  $x \in (0, 0.65)$

    5.  <!-- -->

        a.  $x \in (-\infty, 0] \cup [1, 4.26]$
        b.  $x \in (-1, -0.94] \cup [6.67, 7]$
        c.  $x \in (-1.40, -0.43) \cup (1.63, 4]$
        d.  $x \in [-0.73, 0.73]$

    6.  <!-- -->

        a.  $x \geq 3, x = \frac{37}{4}$
        b.  $x \geq 0, x = 10$ $( -2$ is an extraneous root $)$.
        c.  $x \geq \frac{1}{2}, x = \dfrac{2 + \sqrt{10}}{3}$

    7.  ![Graph of f(x)=-(1/2)x-3 and g(x)=-2sqrt(x+2) with intersection at (2, -4)](../../../assets/cemc/advanced-functions-and-pre-calculus/902948d2-answer7.png)

        $(2, -4)$; note that the two equal roots found when solving $f(x) = g(x)$ imply that the two functions intersect tangentially at the point of intersection.

    8.  <!-- -->

        a.  $\{ x \mid 0 \leq x \leq 4, x \in \mathbb{R} \}$
        b.  $x = \frac{36}{25}$ or $x = 4$
        c.  ![f(x)=sqrt(4-x), g(x)=2sqrt(x)-4, and h(x)=sqrt(4-x)+2sqrt(x)-4 with zeros at (36/25, 0) and (4,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/79fb9cb2-answer-solution8c.png)

    9.  $n = \dfrac{3-\sqrt{5}}{2}$

    10. $r \approx 5.425$ m

    11. <!-- -->

        a.  ![Graph of y=(x^2+4)/(2^x) intersecting y = 1 at approximately (4.7, 1)](../../../assets/cemc/advanced-functions-and-pre-calculus/82aa6d87-answer11.png)

            Since $f(x) - g(x) = 0$ when $f(x) = g(x)$, it follows that $\dfrac{f(x)}{g(x)} = 1$. Thus the equation $f(x) - g(x) = 0$ can be solved by determining when the graph of $y = \dfrac{f(x)}{g(x)}$ intersects the line $y = 1$.

        b.  $x \approx 4.7$

        c.  $x \lt 4.7, x \in \mathbb{R}$

    12. <!-- -->

        a.  $x = -2$ or $x = 6$\
            ![Graph of f(x)=abs(2x-6) intersecting g(x)=(1/2)x+9 at (-2,10),(6,6)](../../../assets/cemc/advanced-functions-and-pre-calculus/080d6ff2-answer-solution12.png)
        b.  See solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  We can use the graphs of $f(x) = \left( \frac{1}{2} \right)^x - 1$ and $g(x) = \sqrt{x + 3}$ to identify possible test values for the guess and check procedure.

        ![Graphs of two functions in question, intersecting somewhere in -1.5 less than x less than -1](../../../assets/cemc/advanced-functions-and-pre-calculus/cb1ab8a7-solution2.png)

        Since the two functions intersect once, somewhere in the interval $-1.5 \lt x \lt -1$, start by checking $x = -1.3$.

        | $x$ | $f(x)$ | $g(x)$ | $f(x) - g(x)$ |
        | --- | --- | --- | --- |
        | $-1.3$ | $1.462289$ | $1.303841$ | $0.158448$ |
        | $-1.2$ | $1.297397$ | $1.341641$ | $-0.044244$ |
        | $-1.1$ | $1.143547$ | $1.378405$ | $-0.234858$ |

        Since $f(-1.3) - g(-1.3) \gt 0$, $f(-1.2) - g(-1.2) \lt 0$ and $f(-1.2) - g(-1.2)$ is closest to zero, then $x \approx -1.2$.

    3.  There is no solution provided for this question.

    4.  To determine the solution to $\frac{2}{x} \gt 3^x + 1$, first solve $\frac{2}{x} = 3^x + 1$.

        Consider the functions $f(x) = \frac{2}{x}$ and $g(x) = 3^x + 1$. Then $\frac{2}{x} = 3^x + 1$ when $f(x) = g(x)$.

        ![Graphs of two functions in question, intersecting somewhere in 0 less than x less than 1](../../../assets/cemc/advanced-functions-and-pre-calculus/56c9049c-solution4.png)

        From the graph, we see the functions intersect once, somewhere in the interval $0 \lt x \lt 1$. We can start by checking $x = 0.5$.

        | $x$ | $f(x)$ | $g(x)$ | $f(x) - g(x)$ |
        | --- | --- | --- | --- |
        | $0.5$ | $4$ | $2.732051$ | $1.267949$ |
        | $0.6$ | $3.333333$ | $2.933182$ | $0.400151$ |
        | $0.7$ | $2.857143$ | $3.157669$ | $-0.300526$ |

        Since $f(0.6) - g(0.6) \gt 0$ and $f(0.7) - g(0.7) \lt 0$, then the two functions intersect somewhere in the interval $0.6 \lt x \lt 0.7$. Also, $f(0.7) - g(0.7)$ is closest to zero, so choose a new test value closer to $0.7$. Checking $x = 0.66$,

        | $x$ | $f(x)$ | $g(x)$ | $f(x) - g(x)$ |
        | --- | --- | --- | --- |
        | $0.66$ | $3.030303$ | $3.064905$ | $-0.034602$ |

        The value of the difference is negative, but closer to $0$. Trying $x = 0.65$,

        | $x$ | $f(x)$ | $g(x)$ | $f(x) - g(x)$ |
        | --- | --- | --- | --- |
        | $0.65$ | $3.076923$ | $3.042344$ | $0.034579$ |

        Since $f(0.66) - g(0.66) \lt 0$, $f(0.65) - g(0.65) \gt 0$ and $f(0.65) - g(0.65)$ is closest to zero, then $x \approx 0.65$ (to the nearest hundredth).

        Now, $\frac{2}{x} \gt 3^x + 1$ when the graph of $f(x)$ is above the graph of $g(x)$. Therefore, $\frac{2}{x} \gt 3^x + 1$ for all real $x$, $x \in (0, 0.65)$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since $x - 3 \geq 0$, then $x \geq 3$.

            $$
            \begin{align*} \left( 2\sqrt{x - 3} \right)^2 &= 5^2 \\ 4(x - 3) &= 25 \\ 4x - 12 &= 25 \\ x &= \frac{37}{4} \end{align*}
            $$

            which satisfies $x \geq 3$. Therefore, $x = \frac{37}{4}$.

        b.  $2x + 5 \geq 0$ and $\frac{1}{2}x \geq 0$, so $x \geq -\frac{5}{2}$ and $x \geq 0$. Thus, $x \geq 0$.

            $$
            \begin{align*} \left( \sqrt{2x + 5} \right)^2 &= \left( \frac{1}{2} x \right)^2 \\ 2x + 5 &= \frac{1}{4}x^2 \\ x^2 - 8x - 20 &= 0 \\ (x - 10)(x + 2) &= 0 \\ x &= 10, -2 \end{align*}
            $$

            However, $x \geq 0$, so $x = -2$ is an extraneous root. Therefore, $x = 10$.

        c.  Since $2x - \sqrt{x^2 + 3} = 1$, then $\sqrt{x^2 + 3} = 2x - 1$.

            Since $x^2 + 3 \geq 0$ (which holds true for all real $x$) and $2x - 1 \geq 0$, then $x \geq \frac{1}{2}$.

            $$
            \begin{align*} \left( \sqrt{x^2 + 3} \right)^2 &= \left( 2x - 1 \right)^2 \\ x^2 + 3 &= 4x^2 - 4x + 1 \\ 3x^2 - 4x -2 &= 0 \\ x &= \dfrac{4 \pm \sqrt{(-4)^2 - 4(3)(-2)}}{2(3)} \\ x &= \dfrac{4 \pm 2\sqrt{10}}{6} \\ x &= \dfrac{2 \pm \sqrt{10}}{3} \end{align*}
            $$

            But $x \geq \frac{1}{2}$, so $x = \dfrac{2 - \sqrt{10}}{3}$ is an extraneous root. Therefore, $x = \dfrac{2+\sqrt{10}}{3}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Since $4 - x \geq 0$ and $x \geq 0$, then $0 \leq x \leq 4$. The domain of $h(x)$ is $\{ x \mid 0 \leq x \leq 4, x \in \mathbb{R} \}$.

        b.  To determine the $x$-intercepts of $h(x) = \sqrt{4 - x} + 2\sqrt{x} - 4$, set $h(x) = 0$ and solve for $x$.

            $$
            \begin{align*} 0 &= \sqrt{4 - x} + 2\sqrt{x} - 4 \\ \sqrt{4 - x} &= 4 - 2\sqrt{x} \\ \left( \sqrt{4 - x} \right)^2 &= \left( 4 - 2\sqrt{x} \right)^2 \\ 4 - x &= 16 - 16\sqrt{x} + 4x \\ 16\sqrt{x} &= 12 + 5x \\ \left( 16\sqrt{x} \right)^2 &= (12 + 5x)^2 \\ 256x &= 144 + 120x + 25x^2 \\ 25x^2 - 136x + 144 &= 0 \\ (25x - 36)(x - 4) &= 0 \\ x &= \frac{36}{25}, 4 \end{align*}
            $$

            Verifying these roots satisfy the equation and are zeros of the function,

            $$
            \begin{align*} h\left( \tfrac{36}{25} \right) &= \sqrt{4 - \tfrac{36}{25}} + 2\sqrt{\tfrac{36}{25}} - 4 = 0 \\ h\left( 4 \right) &= \sqrt{4 - 4} + 2\sqrt{4} - 4 = 0 \\ \end{align*}
            $$

            (Note that we could also verify the roots by considering the restrictions on the variable. That is, we would substitute them to see if they satisfied the inequalities $4 - x \geq 0$, $x \geq 0$, $4 - 2\sqrt{x} \geq 0$, and $12 + 5x \geq 0$.)

            Therefore, $h(x)$ has $x$-intercepts at $x = \frac{36}{25}$ and $x = 4$.

        c.  $f(x) = \sqrt{4 - x}$ can be expressed as $f(x) = \sqrt{-(x - 4)}$. In this form, we see that the graph of $f(x)$ can be obtained by reflecting the graph of $y = \sqrt{x}$ in the $y$-axis then translating horizontally right $4$ units.

            The graph of $g(x) = 2\sqrt{x} - 4$ can be obtained by applying a vertical stretch about the $x$-axis by a factor $2$ to the graph of $y = \sqrt{x}$ then translating the graph vertically down $4$ units.

            The graph of $h(x) = \sqrt{4 - x} + 2\sqrt{x} - 4$ can be obtained by adding the corresponding $y$-coordinates of $f(x)$ and $g(x)$ for values of $x$ in the domain of both $f$ and $g$.

            | $x$ | $f(x)$ | $g(x)$ | $f(x) + g(x)$ |
            | --- | --- | --- | --- |
            | $0$ | $2$ | $-4$ | $-2$ |
            | $1$ | $\sqrt{3}$ | $-2$ | $\approx -0.27$ |
            | $2$ | $\sqrt{2}$ | $2\sqrt{2} - 4$ | $\approx 0.24$ |
            | $3$ | $1$ | $2\sqrt{3} - 4$ | $\approx 0.46$ |
            | $4$ | $0$ | $0$ | $0$ |

            Using these points, along with the $x$-intercept, $\left( \frac{36}{25},0 \right)$, found in part b), we obtain: ![Graphs of f(x), g(x), and h(x) as described](../../../assets/cemc/advanced-functions-and-pre-calculus/79fb9cb2-answer-solution8c.png)

    9.  There is no solution provided for this question.

    10. Since $S=100$ m$^2$ and $h = \sqrt{5}$ m, then $100=\pi r \sqrt{r^2+5}$.

        To solve this equation algebraically,

        $$
        \begin{align*} 100^2 &=\left(\pi r \sqrt{r^2+5}\right)^2 \\ 10000 &= \pi^2 r^2 \left(r^2 + 5\right) \\ 0 &= \pi^2 r^4 + 5\pi^2 r^2 - 10000 \\ \end{align*}
        $$

        Let $R=r^2$ and solve $\pi^2 R^2 + 5\pi^2 R - 10000 = 0$.

        $$
        \begin{align*} R &=\frac{-5\pi^2 \pm \sqrt{\left(5\pi^2\right)^2-4(\pi^2)(-10000)}}{2\pi^2}, R \gt 0 \\ R &\approx 29.42901246 \\ r^2 &\approx 29.42901246 \\ r &\approx 5.425, r \gt 0 \end{align*}
        $$

        To solve graphically, determine the $x$-intercept(s) of $f(x)=100-\pi r \sqrt{r^2+5}$.

        Using the graphing tool provided, we have

        ![Graph from worksheet for f(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/4a2f2f25-GraphingTool-solution10.png)

        Therefore, a radius of approximately 5.425 m is required to create a cone with height $\sqrt{5}$ m and surface area $100$ m$^2$.

    11. There is no solution provided for this question.

    12. <!-- -->

        a.  ![Graphs of 2x - 6 and (-1/2)x+9 intersecting at (-2,10),(6,6)](../../../assets/cemc/advanced-functions-and-pre-calculus/080d6ff2-answer-solution12.png)

            The graphs of $f(x) = \left\lvert 2x - 6 \right\rvert$ and $g(x) = -\frac{1}{2}x + 9$ intersect at $(-2, 10)$ and $(6, 6)$. Therefore, $x = -2$ or $x = -6$.

        b.  **Case 1:** When $x \geq 3$,

            $$
            \begin{align*} 2x - 6 &= -\frac{1}{2}x + 9 \\ 4x - 12 &= -x + 18 \\ 5x &= 30 \\ x &= 6 \end{align*}
            $$

            Since $x = 6$ is in the interval $x \geq 3$, $x = 6$ is a solution to the equation.

            **Case 2:** When $x \lt 3$,

            $$
            \begin{align*} -2x + 6 &= -\frac{1}{2}x + 9 \\ -4x + 12 &= -x + 18 \\ -3x &= 6 \\ x &= -2 \end{align*}
            $$

            Since $x = -2$ is in the interval $x \lt 3$, $x = -2$ is a solution to the equation.

            Therefore, $x = -2$ or $x = 6$.
