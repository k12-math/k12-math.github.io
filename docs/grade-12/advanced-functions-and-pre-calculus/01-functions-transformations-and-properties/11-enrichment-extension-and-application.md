---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/8/32/assignments/280"
course: "Advanced Functions and Pre-Calculus"
---

# Enrichment, Extension, and Application

## Exercises

1.  The function $f(x)$ satisfies the equation $f(x) = f(x - 1) + f(x + 1)$ for all values of $x$. Define $f(1) = 1$ and $f(3) = 3$; then, $f(2) = 1 + 3 = 4$. Determine the value of $f(1867)$.

2.  <!-- -->

    a.  For $x$ and $k$ real numbers, determine the values of of $k$ for which the graphs of $f(x) = x^2-4$ and $g(x) = 2|x| + k$ do not intersect.
    b.  For $x$ and $k$ real numbers, determine the values of of $k$ for which the graphs of $f(x) = x^2-4$ and $g(x) = 2|x| + k$ intersect in exactly two points.

3.  For $x$ and $k$ real numbers, for what values of $k$ will the graphs of $f(x) = -2\sqrt{x+1}$ and $g(x) = \sqrt{x-2}+k$ intersect?

4.  <!-- -->

    a.  The equation $y = x^2 + 2ax + a$ represents a parabola for all real values of $a$. Prove that each of these parabolas passes through a common point and determine the coordinates of this point.
    b.  The vertices of the parabolas in part a) above lie on a curve. Prove that this curve is itself a parabola whose vertex is the common point found in part a).

5.  <!-- -->

    a.  A **fixed point** of a function is an element of the domain that is mapped to itself by the function. That is, if $f(x)$ is a function and $f(p) = p$, then $p$ is a fixed point of the function $f(x)$. Determine the fixed points, if any, of the following functions (assume $x$ is an element of the real numbers):

        <!-- -->

        i.  $f(x) = 4x^2 - x - 6$
        ii. $f(x) = \dfrac{x}{1-x}$
        iii. $f(x) = 2^{x-1}$
        iv. $f(x) = \left\lvert x \right\rvert - 2$

    b.  For what values of $k$ will $f(x) = x^2 + kx + 4$ have no fixed points, exactly one fixed point, and exactly two fixed points?

6.  Let $f(x) = ax^2 + bx + c$, where $a, b,$ and $c$ are real numbers, be a function defined on the real numbers. If $2f(x) = f(2x)$ for all values of $x$, determine the values of $a$, $b$, and $c$.

7.  **Floor and Ceiling Functions:**

    Define the *floor* for a real number, $x$, to be the the largest integer $\le x$. We write the floor of $x$ as $\lfloor x \rfloor$.

    Define the *ceiling* for a real number, $x$, to be the smallest integer $\ge x$. We write the ceiling of $x$ as $\lceil x \rceil$.

    <!-- -->

    a.  If $f(x) = \lfloor x \rfloor$, find $f(8.6), f(2), f(-2.6)$.
    b.  If $g(x) = \lceil x \rceil$, find $g(8.6), g(2), g(-2.6)$
    c.  On the same axes, draw the graphs of $f(x) = \lfloor x \rfloor$, and $g(x) = \lceil x \rceil$, for $-5 \leq x \leq 5$.
    d.  Draw the graph of $g(x) - f(x)$ for $-5 \leq x \leq 5$.

8.  **Rounding Function** To round a decimal expression to $k$ decimal places, we add $5 \times 10^{-(k+1)}$ to the number and then keep the first $k$ numbers after the decimal point. For example, $5.61497$ rounded to three decimal places becomes $5.615$ (since $5.61497 + 0.0005 = 5.61547$, which becomes $5.615$ when rounded to the first three decimal places); $8.297$ rounded to two decimal places becomes $8.30$; $12.34712$ rounded to four decimal places becomes $12.3471$. If $r_k(x)$ is a function that takes the real number $x$ and rounds it to $k$ decimal places, give an expression for $r_k(x)$ in terms of $x$ and $k$. (Hint: Use the floor function defined above).

9.  **Indicator Function** An *Indicator function*, $f(x)$, is a function that takes the value $1$ if some condition on $x$ is true, and the value $0$ if the condition is not true. For integers $x$, define an indicator function:

    $$
    f(x) = \begin{cases} 1 & \text{if}~x~\text{is divisible by}~2 \\ 0 & \text{if}~x~\text{is not divisible by}~2 \end{cases}
    $$

    and define another indicator function:

    $$
    g(x) = \begin{cases} 1 & \text{if}~x~\text{is divisible by}~3 \\ 0 & \text{if}~x~\text{is not divisible by}~3 \end{cases}
    $$

    <!-- -->

    a.  Find $f(2), f(9), f(4086), g(2), g(9), g(4086)$.
    b.  Let $h(x) = f(x)g(x)$. Determine whether $h(x)$ is an indicator function, and, if so, describe in words the condition it indicates.
    c.  Let $k(x) = \left \lfloor \dfrac{f(x) + g(x) + 1}{2} \right \rfloor$. Determine whether $k(x)$ is an indicator function, and, if so, describe in words the condition it indicates.

10. **Modulo Function** The function $m_k(x)$ has as its domain the non-negative integers. It is defined such that $m_k(x)$ is the smallest non-negative remainder when $x$ is divided by the positive integer $k$. For example, $m_4(14) = 2; m_{13}(42) = 3$.

    <!-- -->

    a.  Find $m_9(101), m_6(720), m_7(55)$.
    b.  Give the range of the function $m_k(x)$.
    c.  Give a mathematical expression for $m_k(x)$ in terms of $k$ and $x$. (Hint: Use the Floor Function defined above).
    d.  Draw the graph of the function $m_4(x)$, for $0 \le x \le 15$.

11. **Prime Counting Function** Define the function $\pi(x)$ to be the number of prime numbers less than or equal to $x$, where $x$ is a real number. Draw a graph of $\pi(x)$ for $0 \lt x \leq 50$.

??? success "Answers"

    1.  $f(1867)=1$

    2.  <!-- -->

        a.  $k \lt -5$
        b.  $k = -5$ or $k \gt -4$

    3.  $k \leq -2\sqrt{3}$

    4.  <!-- -->

        a.  $\left( -\frac{1}{2}, \frac{1}{4} \right)$
        b.  Proof; see solutions.

    5.  <!-- -->

        a.  <!-- -->

            i.  $x = \frac{3}{2}, x = -1$
            ii. $x = 0$
            iii. $x = 1, x = 2$
            iv. $x = -1$

        b.  No fixed points for $-3 \lt k \lt 5$; exactly one fixed point for $k = -3$ or $k = 5$; exactly two fixed points for $k \lt -3$ or $k \gt 5$.

    6.  $a = 0, b \in \mathbb{R}, c = 0$

    7.  <!-- -->

        a.  $8, 2, -3$
        b.  $9, 2, -2$
        c.  ![Line segments from (n - 0.5, n) to (n + 0.5, n); holes at (n - 0.5, n), (n + 0.5, n); solid circle at (n, n), for n between -5 and 5](../../../assets/cemc/advanced-functions-and-pre-calculus/bd892e58-answer7c.png)
        d.  ![Line y = 1; holes at (n, 1); solid circles at (n, 0)](../../../assets/cemc/advanced-functions-and-pre-calculus/a29609bc-answer7d.png)

    8.  $r_k(x) = \dfrac{\lfloor 10^k \times x + 0.5 \rfloor}{10^k}$

    9.  <!-- -->

        a.  $1; 0; 1; 0; 1; 1$
        b.  $h(x)$ is an indicator function. It takes the value $1$ whenever $x$ is divisible by both $2$ and $3$ (i.e. $x$ is divisible by $6$).
        c.  $k(x)$ is an indicator function that takes the value $1$ when $x$ is divisible by $2$ or $3$ or both.

    10. <!-- -->

        a.  $m_9(101) = 2$, $m_6(720) = 0$, $m_7(55) = 6$
        b.  Range of $m_k(x)$ is $\{0, 1, 2, \ldots, k - 1 \}$
        c.  $m_k(x) = x-k \times \left \lfloor \dfrac{x}{k} \right \rfloor$
        d.  ![Line y = 1; holes at (n, 1); solid circles at (n, 0)](../../../assets/cemc/advanced-functions-and-pre-calculus/a68113bd-answer-solution10d.png)

    11. ![Line segments from f(t) to f(t + 1), where f(t) = number of primes less than or equal to t; t is an integer from 0 to 50](../../../assets/cemc/advanced-functions-and-pre-calculus/036a2018-answer11.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Both $f(x)$ and $g(x)$ are symmetric about the $y$-axis. Consider the case where $x \geq 0$. If $x \ge 0$, the graphs of the functions will intersect where:

            $$
            \begin{align*} x^2-4 &= 2x+k ~~~~ \text{or}\\ x^2-2x-(k+4) &= 0 \end{align*}
            $$

            So we want $x^2 -2x - (k+4) = 0$ to have no solutions in order for the graphs to not intersect. The equation will have no solutions when the discriminant $(-2)^2 + 4(k + 4) = 20 + 4k \lt 0$. So if $4k \lt -20$, there will be no solutions. Hence the graphs of the functions will not intersect if $k \lt -5$.

        b.  The graph below gives plots for three different values of $k$. When $k = -5$ (green graph), the discriminant is $0$, and hence there is one solution $x = 1$. Due to the symmetry, the graphs will also intersect at $x = -1$, so the graph of $g(x)$ is tangent to the graph of $f(x)$ at two points when $k=-5$.

            For $-5 \lt k \lt -4$, the graph will intersect each branch of the parabola in two points.

            The vertex of the parabola $y = x^2-4$ is at $(0, -4)$. If $k = -4$ (red graph), the graphs of the functions will intersect at three points: the vertex, and once on each branch of the parabola. As $k$ increases from $-4$ (e.g. for $k = -3$ in the blue graph), the functions intersect at just two points, once on each branch of the parabola.

            Therefore, the graphs of the functions intersect at two points if $k = -5$ or $k \gt -4$.

            ![Graphs of x^2 - 2x - (k+4) for k=-5, -4, -3, as described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/9ec3b0f8-solution2b.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Let $a_1$ and $a_2$ be two values for $a$ with $a_1 \ne a_2$. If the parabolas $y = x^2 + 2 a_{1}x + a_{1}$ and $y = x^2 + 2a_{2}x + a_{2}$ intersect, then

            $$
            \begin{align*} 2a_1x + a_1 &= 2a_2x + a_2\\ 2(a_1 - a_2)x &= a_2 - a_1\\ x &= \frac{a_2 - a_1}{2(a_1-a_2)}\\ x &= -\frac{1}{2}, \text{since \( a\_1 \neq a\_2 \)}. \end{align*}
            $$

            Note that this does not depend on on $a_1$ or $a_2$. If $x=-\frac{1}{2}$, $y = \left(-\frac{1}{2}\right)^2+2a\left(-\frac{1}{2}\right)+a = \frac{1}{4}$, so all parabolas intersect at $\left( -\frac{1}{2}, \frac{1}{4} \right)$.

        b.  The $x$-coordinate of the vertex of the parabola $y = x^2 + 2ax + a$ is $x = -\frac{2a}{2} = -a$. If $x = -a$, then $y = (-a)^2 + 2a(-a) + a = -a^2 + a$. So the vertex of the general parabola is at $(-a, -a^2+a)$, and hence the vertices lie on the parabola $y = -x^2 - x$. The $x$-coordinate of the vertex of this parabola is $x = -\frac{1}{2}$ and the $y$-coordinate is $y = -\left(-\frac{1}{2}\right)^2 + \frac{1}{2} = \frac{1}{4}$. Hence the curve formed by the vertices of the parabolas is itself a parabola with vertex $\left( -\frac{1}{2}, \frac{1}{4} \right)$.

    5.  There is no solution provided for this question.

    6.  If $2f(x) = f(2x)$ for all $x$, then $2(ax^2 + bx + c) = a(2x)^2 + b(2x) + c$. When $x = 0$, we get $2c = c$ and so $c=0$.

        When $x=1$, we get $2a+2b = 4a + 2b$. Hence, $a = 0$. If $a = 0$ and $c=0$, then $2f(x) = f(2x)$ for all values of $b$. Hence if $2f(x) = f(2x)$, then $f(x) = bx$. (Note also that if $f(x) = bx$, then $2f(x) = f(2x)$).

    7.  There is no solution provided for this question.

    8.  To round a decimal to the nearest integer, we can add $0.5$ to the decimal and then take the integer part of the result. Taking the integer part is like applying the floor function. Extending this, if we multiply the original decimal by $10^k$ and add $0.5$, and then take the integer part, we will have a number that is too large by a factor of $10^k$. Dividing this integer by $10^k$ will give us the desired decimal. So

        $$
        r_k(x) = \frac{\lfloor 10^k \times x + 0.5 \rfloor}{10^k}
        $$

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Since $101 = 9 \times 11 + 2$, then $m_9(101) = 2$. Since $720 = 6 \times 120 + 0$, then $m_6(720) = 0$; since $55 = 7 \times 7 + 6$, then $m_7(55) = 6$.

        b.  When $x$ is divided by $k$, the remainders can be $0, 1, 2, \ldots, k - 1$. Hence the range of $m_k(x)$ is $\{0, 1, 2, \ldots, k - 1 \}$.

        c.  Since $m_k(x)$ is the difference between $x$ and the largest multiple of $k$ that is less than or equal to $x$, we can write

            $$
            m_k(x) = x-k \times \left \lfloor \frac{x}{k} \right \rfloor
            $$

        d.  The remainders when $x$ is divided by $4$ are in the set $\{0,1,2,3\}$. The graph of the function is below. ![Line y = 1; holes at (n, 1); solid circles at (n, 0)](../../../assets/cemc/advanced-functions-and-pre-calculus/a68113bd-answer-solution10d.png)

    11. There is no solution provided for this question.
