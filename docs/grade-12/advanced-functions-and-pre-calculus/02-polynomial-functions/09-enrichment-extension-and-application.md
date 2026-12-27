---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/8/43/assignments/279"
course: "Advanced Functions and Pre-Calculus"
---

# Enrichment, Extension, and Application

## Exercises

1.  A quadratic function is of the form $f(x) = x^2 + bx + c$. The roots of the equation $f(x) = 0$ are $1$ and $k$. If $f(2) = 5$, determine $k$.

2.  The parabola $y = x^2 - 2x + 4$ is translated $p$ units to the right and $q$ units down. The $x$ - intercepts of the resulting parabola are $3$ and $5$. Determine the values of $p$ and $q$.

3.  <!-- -->

    a.  For the quadratic equation $ax^2 + bx + c = 0$, where $a \neq 0$, show that the sum of the roots is $- \dfrac{b}{a}$ and the product of the roots is $\dfrac{c}{a}$.
    b.  The roots of $x^2 + cx + d = 0$ are $a$ and $b$. The roots of $x^2 + ax + b = 0$ are $c$ and $d$. If $a$, $b$, $c$, and $d$ are all non-zero, determine the value of $a + b + c + d$.

4.  Prove that the line with equation $y = 2x - 1$ does not intersect the curve with equation $y = x^4 + 3x^2 + 2x$.

5.  <!-- -->

    a.  If $r_1$, $r_2$, and $r_3$ are the roots of the cubic equation $ax^3 + bx^2 + cx + d = 0$, find equations which relate $r_1$, $r_2$, and $r_3$ to the values of the coefficients, $a$, $b$, $c$, and $d$.
    b.  If $a$, $b$, and $c$ are the roots of the equation $x^3 - 3x^2 + mx + 24 = 0$ and $- a$ and $- b$ are the roots of the equation $x^2 + nx - 6 = 0$, find the value of $n$.

6.  A quadratic equation $ax^2 + bx + c = 0$, where $a$, $b$, and $c$ are not zero has real roots. Prove that $a$, $b$ and $c$ cannot be consecutive terms of a geometric sequence. (Note: A geometric sequence is a sequence in which each term after the first is obtained from the previous term by multiplying it by a non-zero constant. For example, $3, 6, 12, 24, \ldots$ is a geometric sequence).

7.  The function, $\text{max}\left[ a,b \right]$, is defined to be the larger of $a$ or $b$ (if $a = b$, then $\text{max}\left[a, b \right] = a = b$). If $x$ is a real number, and

    $$
    \begin{align*} g(x) & = - x^3 + 11x^2 - 24x\\ h(x) & = - x^2 + 6x + 8 \\ f(x) & = \text{max}[g(x),h(x)] & (0 \le x \le 7) \end{align*}
    $$

    determine the values of $x$ for which $f(x) = h(x)$, $0 \le x \le 7$.

8.  The equations $x^2 + 5x + 6 = 0$ and $x^2 + 5x - 6 = 0$ each have integer solutions. However, only one of the equations in the pair $x^2 + 4x + 5 = 0$ and $x^2 + 4x - 5 = 0$ has integer solutions.

    <!-- -->

    a.  Show that if $x^2 + px + q = 0$ and $x^2 + px - q = 0$ both have integer solutions, then it is possible to find positive integers $a$ and $b$ such that $p^2 = a^2 + b^2$ (i.e., $a,b,p$ is a Pythagorean triple).
    b.  Determine $q$ in terms of $a$ and $b$.

9.  Identify the degree of the polynomial and find the value of $f(x)$ that satisfies the following:

    <!-- -->

    a.  $f(x) - f(x - 1) = 4$ with $f(0) = 4$
    b.  $f(x) - 2f(x - 1) + f(x - 2) = 6$ with $f(1) = 6, f(0) = 1$

10. If $x$ and $y$ are real numbers,

    <!-- -->

    a.  Prove that $x^4 + 4y^4 + 1 \ge 4xy$.
    b.  Determine all values of $x$ and $y$ for which $x^4 + 4y^4 + 1 = 4xy$.

??? success "Answers"

    1.  $k = -3$

    2.  $p = 3$, $q = 4$

    3.  <!-- -->

        a.  If the roots of the quadratic are $r_1$ and $r_2$, then $ax^2 + bx + c = 0 = a(x-r_1)(x-r_2) = 0$. Expand and equate coefficients.
        b.  $a + b + c + d = -2$

    4.  Proof; see solutions.

    5.  <!-- -->

        a.  If the roots are $r_1, r_2, r_3$, then $r_1 + r_2 + r_3 = -\dfrac{b}{a}$, $r_1r_2 + r_1r_3 + r_2r_3 = \dfrac{c}{a}$, and $r_1r_2r_3 = -\dfrac{d}{a}$.
        b.  $n = -1$.

    6.  Proof; see solutions.

    7.  $f(x) = h(x)$ for $0 \le x \le 4$.

    8.  <!-- -->

        a.  Proof; see solutions.
        b.  $q = \frac{ab}{2}$

    9.  <!-- -->

        a.  $f(x) = 4x + 4$
        b.  $f(x) = 3x^2 + 2x + 1$

    10. If $x$ and $y$ are real numbers,

        <!-- -->

        a.  Proof; see solutions.
        b.  $(x,y) = \left( \dfrac{1}{\sqrt[4]{2}},\dfrac{\sqrt[4]{2}}{2} \right)$ or $\left( \dfrac{-1}{\sqrt[4]{2}}, \dfrac{ - \sqrt[4]{2}}{2} \right)$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  We will determine the vertex of the original parabola and its translation.

        Completing the square on the original parabola, we obtain

        $$
        \begin{align*} y &= x^2 - 2x + 4 \\ &= x^2 -2x + 1 - 1 + 4 \\ &= (x -1)^2 + 3 \end{align*}
        $$

        Therefore, the vertex of the original parabola is $(1, 3)$.

        Since the new parabola is a translation of the original parabola and has $x$-intercepts $3$ and $5$, then its equation is

        $$
        y = 1(x- 3)(x -5) = x^2 - 8x + 15
        $$

        Completing the square here, we obtain

        $$
        \begin{align*} y &= x^2 - 8x + 15 \\ &= x^2 - 8x + 16 - 16 + 15 \\ &= (x -4)^2 - 1 \end{align*}
        $$

        Therefore, the vertex of the new parabola is $(4, -1)$.

        Thus, the point $(1, 3)$ is translated $p$ units to the right and $q$ units down to reach $(4, -1)$, so $p = 3$ and $q = 4$.

    3.  There is no solution provided for this question.

    4.  To find the $x$ coordinates of the points of intersection of the two curves, we solve

        $$
        \begin{align*} x^4 + 3x^2 + 2x &= 2x-1 \\ x^4 + 3x^2 + 1 &= 0 \end{align*}
        $$

        But $x^4 \ge 0$ and $3x^2 \ge 0$, so $x^4 + 3x^2 + 1 \gt 0$ for all values $x$. Therefore, the equation has no real solutions and so the line and the curve do not intersect.

    5.  There is no solution provided for this question.

    6.  If $ax^2 + bx + c = 0$ has real roots, then the discriminant, $D = b^2-4ac \ge 0$. Suppose $a$, $b$, and $c$ do form a geometric sequence. Then the coefficients of the quadratic are $a$, $b = ar$, $c = ar^2$, where $r$ is a constant (the common ratio between the terms).

        So $D = b^2-4ac = a^2r^2-4a^2r^2 = -3a^2r^2$. But $-3a^2r^2 \lt 0$, so $D \lt 0$. But this is a contradiction since the quadratic has real roots. Therefore, $a,b,c$ cannot be consecutive terms of a geometric sequence.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Without loss of generality, we may assume $q$ is positive. Since the two equations have integer solutions, the roots are

            $$
            \frac{-p \pm \sqrt{p^2-4q}}{2}, \frac{-p \pm\sqrt{p^2 + 4q}}{2}
            $$

            In order for there to be integer solutions, $p^2-4q$ and $p^2 + 4q$ must be perfect squares, so $p^2-4q = m^2$ and $p^2 + 4q = n^2$ for some integers $m, n$.

            Adding gives $2p^2 = m^2 + n^2$, and since $2p^2$ is even, then $m$ and $n$ are both even or both odd. Also, $n^2 = p^2 + 4q \gt p^2-4q = m^2$. Then we have

            $$
            p^2 = \dfrac{1}{2}n^2 + \dfrac{1}{2}m^2 = \dfrac{(n + m)}{2}^2 + \dfrac{(n-m)}{2}^2
            $$

            Observe that

            $$
            \begin{align*} \left( \frac{n + m}{2} \right)^2 + \left( \frac{n - m}{2} \right)^2 &= \frac{n^2 + 2mn + m^2}{4} + \frac{n^2 - 2mn + m^2}{4} \\ &= \frac{2n^2 + 2m^2}{4} \\ &= \tfrac{1}{2}n^2 + \tfrac{1}{2}m^2 \end{align*}
            $$

            Thus,

            $$
            p^2 = \left( \frac{n + m}{2} \right)^2 + \left( \frac{n - m}{2} \right)^2
            $$

            Since $m$ and $n$ are either both even or both odd, $\frac{n + m}{2}$ and $\frac{n - m}{2}$ are both positive integers, and hence $p^2 = a^2 + b^2$ where $a = \frac{n + m}{2}$ and $b = \frac{n - m}{2}$.

        b.  From part a), $a = \dfrac{n + m}{2}$ and $b = \dfrac{n - m}{2}$, so $n = a + b$ and $m = a - b$.

            $$
            \begin{align*} p^2 + 4q &= n^2\\ 4q &= n^2-p^2\\ &= (a + b)^2-(a^2 + b^2)\\ 4q &= 2ab\\ q &= \frac{ab}{2} \end{align*}
            $$

            Therefore, $q = \dfrac{ab}{2}$.

    9.  There is no solution provided for this question.

    10. If $x$ and $y$ are real numbers,

        <!-- -->

        a.  Completing the square,

            $$
            \begin{align*} x^4 + 4y^4 + 1 - 4xy &= x^4 - 4x^2y^2 + 4y^4 + 4x^2y^2 - 4xy + 1\\ &= (x^2 - 2y^2)^2 + (2xy - 1)^2 \end{align*}
            $$

            Since $(x^2 - 2y^2)^2 \ge 0$, and $(2xy - 1)^2 \ge 0$, then

            $$
            \begin{align*} (x^2 - 2y^2)^2 + (2xy - 1)^2 &\ge 0\\ (x^2 - 2y^2)^2 &\ge - (2xy - 1)^2\\ x^4 - 4x^2y^2 + y^4&\ge - 4x^2y^2 + 4xy - 1 \\ \therefore x^4 + 4y^4 + 1 &\ge 4xy \end{align*}
            $$

        b.  For equality to hold, $(x^2 - 2y^2)^2 + (2xy - 1)^2 = 0$. This equation is of the form $a^2 + b^2 = 0$ (letting $a = x^2 - 2y^2$ and $b = 2xy - 1$), and so if $a, b$ are real numbers, they must both equal $0$ since $a^2 \geq 0$ and $b^2 \geq 0$.

            Thus we need $x^2 - 2y^2 = 0$ and $2xy - 1 = 0$. If $2xy - 1 = 0$, then neither $x$ nor $y$ can be zero since this would imply $-1 = 0$. So $y = \dfrac{1}{2x}$, and

            $$
            \begin{align*} y&= \frac{1}{2x}, \text{ and}\\ x^2 - 2\frac{1}{4x^2} &= 0\\ x^2 - \frac{1}{2x^2} &= 0\\ 2x^4 - 1 &= 0\\ x &= \pm\dfrac{1}{{\sqrt[4]{2}}} \end{align*}
            $$

            Therefore, $(x,y) = \left( \dfrac{1}{\sqrt[4]{2}},\dfrac{\sqrt[4]{2}}{2} \right)$ or $\left( \dfrac{-1}{\sqrt[4]{2}}, \dfrac{-\sqrt[4]{2}}{2} \right)$.
