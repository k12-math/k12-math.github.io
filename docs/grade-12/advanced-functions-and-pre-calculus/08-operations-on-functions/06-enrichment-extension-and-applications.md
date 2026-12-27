---
title: "Enrichment, Extension, and Applications"
source: "https://courseware.cemc.uwaterloo.ca/8/38/assignments/312"
course: "Advanced Functions and Pre-Calculus"
---

# Enrichment, Extension, and Applications

## Exercises

1.  Sketch the graphs of each of the following functions for $-2 \pi \le x \le 2 \pi$.

    <!-- -->

    a.  $f(x) = \sin (x) + \left\lvert \sin (x) \right\rvert$.
    b.  $f(x) = \sin (x) \left\lvert \sin (x) \right\rvert$
    c.  $f(x) = \dfrac{\sin(x)}{\left\lvert \sin(x) \right\rvert}$, for $\left\lvert \sin(x) \right\rvert \ne 0.$

2.  If $f(x) = x^2 - 6x + 5$, sketch a graph of the region defined by the intersection of the inequalities

    $$
    \begin{align*} f(x) + f(y) &\leq 0 \\ f(x) - f(y) &\geq 0 \end{align*}
    $$

3.  Define $f(x) = \log_2(x)$ and $g(x) = 2x-2$. Find the value of $x$ such that $f ( f (g (x) ) ) = 2$.

4.  **Definition:** A function, $f(x)$, is an **even function** if $f(-x) = f(x)$ for all values of $x$. A function, $f(x)$, is an **odd function** if $f(-x) = - f(x)$ for all values of $x$.

    Prove that

    <!-- -->

    a.  The sum of two even functions is an even function.
    b.  The sum of two odd functions is an odd function.
    c.  The sum of an even function and an odd function is neither even nor odd (unless one function is zero for all $x$).
    d.  The product of two even functions is an even function.
    e.  The product of two odd functions is an even function.
    f.  The product of an even function and an odd function is an odd function.

5.  Define $f(x) = \left\lvert x-3 \right\rvert$ and define $g(x) = 6f(x)^2 -4 f(x)+ 3$.

    <!-- -->

    a.  Determine all values of $x$ that minimize $g(x)$.
    b.  Determine the minimum value of $g(x)$.

6.  Find all real values of $x$ such that $0 \lt \dfrac{x^2-11}{x+1} \lt 7$.

7.  Define $f (x) = 2^{kx} + 9$, where $k$ is a real number. If $\dfrac{f(3)}{f(6)} = \dfrac{1}{3}$, determine the value of $f(9)-f(3)$.

8.  Define $f(x) = x^3 - 1$ and $g(x) = x^3 + 1$.

    <!-- -->

    a.  Prove that $\dfrac{f(x)}{g(x+1)} = \dfrac{x-1}{x+2}$ for $x \gt -2$.
    b.  Define $h( n) = \dfrac{f(2) f(3) f(4) \ldots f(n)}{g(2) g(3) g(4) \ldots g(n)}$ where $n$ is a positive integer greater than $1$. Find the limiting value of $h(n)$ as $n$ goes to infinity.

9.  Define $f(x) = \left\lvert x \right\rvert$, and let

    $$
    g(x) = f(x - 1) + f(x - 3) + f(x - 5) + \ldots + f(x - 23)
    $$

    Note that the sum on the right side contains $12$ terms with the $k^{th}$ term being $f\big(x - (2k - 1) \big)$, for $k = 1, 2, 3, \ldots, 12$.

    <!-- -->

    a.  Find the minimum value of $g(x)$.
    b.  Find all values of $x$ that minimize $g(x)$.

10. Define $f(x) = \sin^6(x) + \cos^6(x)$, and $g(x) = \sin^4(x) +\cos^4(x)$, and let $h(x) = f(x) + k g(x)$ for some real number $k$.

    <!-- -->

    a.  Determine all real numbers, $k$, for which $h(x)$ is constant for all values of $x$.
    b.  Determine all real numbers, $k$, for which there exists a real number $c$ such that $h(c) = 0$.

??? success "Answers"

    1.  <!-- -->

        a.  ![Graph of f(x)=sin(x) + sin(abs(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/cf3635e9-answer1a.png)
        b.  ![Graph of f(x)=sin(x)sin(abs(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/4b6546a6-answer1b.png)
        c.  ![Graph of f(x)=sin(x)/sin(abs(x))](../../../assets/cemc/advanced-functions-and-pre-calculus/9cac8c38-answer1c.png)

    2.  The correct region is shaded purple with diagonal lines in the diagram:\
        ![Circle,centre at (3,3),radius sqrt(8),sectors of circle between theta=-Pi/4,Pi/4 and theta =3Pi/4,5Pi/4 shaded](../../../assets/cemc/advanced-functions-and-pre-calculus/eee0042c-answer-solution2.png)

    3.  $x = 9$

    4.  Proof; see solutions.

    5.  <!-- -->

        a.  $x = \frac{8}{3}$ or $x = \frac{10}{3}$
        b.  Minimum value of $g(x)$ is $\frac{7}{3}$

    6.  $\sqrt{11} \lt x \lt 9$ or $-\sqrt{11} \lt x \lt -2$

    7.  $210$

    8.  <!-- -->

        a.  Proof; see solutions.
        b.  $\dfrac{2}{3}$

    9.  <!-- -->

        a.  The minimum value of $g(x)$ is $72$.
        b.  $11 \leq x \leq 13$

    10. <!-- -->

        a.  $k = -\dfrac{3}{2}$
        b.  $-1 \leq k \leq -\dfrac{1}{2}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Substituting and simplifying the first inequality,

        $$
        \begin{align*} f(x) + f(y) &\leq 0 \\ x^2 - 6x + 5 + y^2 - 6y + 5 &\leq 0 \\ (x - 3)^2 - 4 + (y - 3)^2 - 4 &\leq 0 \\ (x - 3)^2 + (y - 3)^2 &\leq 8 \end{align*}
        $$

        This inequality represents all points inside a circle with centre $(3, 3)$ and radius $\sqrt{8} = 2\sqrt{2}$.

        Continuing in the same manner with the second inequality,

        $$
        \begin{align*} f(x) - f(y) &\geq 0 \\ x^2 - 6x + 5 - y^2 + 6y - 5 &\geq 0 \\ x^2 - y^2 - 6(x - y) &\geq 0 \\ (x - y)(x + y) - 6(x - y) &\geq 0 \\ (x - y)(x + y - 6) &\geq 0 \\ \end{align*}
        $$

        If $(x - y)(x + y - 6) \geq 0$, then either

        $$
        x \geq y, x + y \geq 6
        $$

        or

        $$
        x \leq y, x + y \leq 6
        $$

        The region that is intersection of all of these inequalities is shaded purple with diagonal lines in the region below:\
        ![Circle,centre at (3,3),radius sqrt(8),sectors of circle between theta=-Pi/4,Pi/4 and theta =3Pi/4,5Pi/4 shaded](../../../assets/cemc/advanced-functions-and-pre-calculus/eee0042c-answer-solution2.png)

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Let $g(x)$ and $h(x)$ be even functions. Define $f(x) = g(x) + h(x)$. Then,

            $$
            \begin{align*} f(-x) &= g(-x) + h(-x) \\ &= g(x) + h(x) & \text{since both functions are even} \\ &= f(x) \end{align*}
            $$

            Since $f(-x) = f(x)$, then $f(x) = g(x) + h(x)$ is an even function.

        b.  Let $g(x)$ and $h(x)$ be odd functions. Define $f(x) = g(x) + h(x)$. Then,

            $$
            \begin{align*} f(-x) &= g(-x) + h(-x) \\ &= -g(x) - h(x) & \text{since both functions are odd} \\ &= -\left( g(x) + h(x) \right) \\ &= -f(x) \end{align*}
            $$

            Since $f(-x) = -f(x)$, then $f(x) = g(x) + h(x)$ is an odd function.

        c.  Let $g(x)$ be an even function and $h(x)$ be an odd function. Define $f(x) = g(x) + h(x)$. Then,

            $$
            \begin{align*} f(-x) &= g(-x) + h(-x) \\ &= g(x) - h(x) & \text{since} ~ g(x) ~ \text{is even and} ~ h(x) ~ \text{is odd} \end{align*}
            $$

            Now $g(x) - h(x) \neq g(x) + h(x)$ unless $h(x) = 0$ for all $x$, and $g(x) - h(x) \neq -\left( g(x) + h(x) \right)$ unless $g(x) = 0$ for all $x$.

            Therefore, $f(x)$ is neither an even nor an odd function unless one of $g(x)$ or $h(x)$ is zero for all $x$.

        d.  Let $g(x)$ and $h(x)$ be even functions. Define $f(x) = g(x)h(x)$. Then,

            $$
            \begin{align*} f(-x) &= g(-x)h(-x) \\ &= g(x)h(x) & \text{since both functions are even} \\ &= f(x) \end{align*}
            $$

            Since $f(-x) = -f(x)$, then $f(x) = g(x)h(x)$ is an even function.

        e.  Let $g(x)$ and $h(x)$ be odd functions. Define $f(x) = g(x)h(x)$. Then,

            $$
            \begin{align*} f(-x) &= g(-x)h(-x) \\ &= \left( -g(x) \right)\left( -h(x) \right) & \text{since both functions are odd} \\ &= g(x)h(x) \\ &= f(x) \end{align*}
            $$

            Since $f(-x) = f(x)$, then $f(x) = g(x)h(x)$ is an even function.

        f.  Let $g(x)$ be an even function and $h(x)$ be an odd function. Define $f(x) = g(x)h(x)$. Then,

            $$
            \begin{align*} f(-x) &= g(-x)h(-x) \\ &= g(x)\left( -h(x) \right) & \text{since} ~ g(x) ~ \text{is even and} ~ h(x) ~ \text{is odd} \\ &= -g(x)h(x) \\ &= -f(x) \end{align*}
            $$

            Since $f(-x) = -f(x)$, then $f(x) = g(x)h(x)$ is an odd function.

    5.  There is no solution provided for this question.

    6.  Let $f(x) = \dfrac{x^2 - 11}{x + 1}$. Since the ratio is not defined for $x = -1$, consider the two cases, $x \gt -1$ and $x \lt -1$ separately.

        **Case 1:** $x \gt - 1$ or $x + 1 \gt 0$.

        Multiply $f(x)$ through by $x + 1$ (which is positive) to obtain $0 \lt x^2 - 11 \lt 7(x + 1)$. So

        $$
        \begin{align*} x^2 - 11 &\gt 0 \tag{1} \\ \text{and}~~x^2 - 11 &\lt 7(x + 1) \tag{2} \end{align*}
        $$

        From $(1)$, $x \gt \sqrt{11}$ or $x \lt -\sqrt{11}$. But, since $x \gt -1$, we have $x \gt \sqrt{11}$.

        From $(2)$, $x^2 - 7x - 18 = (x - 9)(x + 2) \lt 0$.

        Since $y = (x - 9)(x + 2)$ is a parabola opening upwards, $(x - 9)(x + 2) \lt 0$ for $-2 \lt x \lt 9$.

        Combining the two results, $\sqrt{11} \lt x \lt 9$ when $x + 1 \gt 0$.

        **Case 2:** $x \lt - 1$ or $x + 1 \lt 0$.

        Multiply $f(x)$ through by $x + 1$ (which is negative) to obtain $7(x + 1)^2 \lt x^2 - 11 \lt 0$. So,

        $$
        \begin{align*} x^2 - 11 &\lt 0 \tag{3} \\ \text{and}~~x^2 - 7x - 18 &\gt 0 \tag{4} \end{align*}
        $$

        From $(3)$, since $x \lt -1$, we have $-\sqrt{11} \lt x \lt -1$.

        From $(4)$, $x^2 - 7x - 18 = (x - 9)(x + 2) \gt 0$.

        As in case 1, we have a parabola opening upwards. Note that $(x - 9)(x + 2) \gt 0$ for $x \lt -2$ since both factors are negative, or for $x \gt 9$ since both factors are positive. However, since this case has the restriction $x \lt -1$, the only valid solution is $x \lt -2$.

        Combining the two conditions gives $-\sqrt{11} \lt x \lt -2$ when $x \lt -1$.

        Therefore, from the two cases, $0 \lt \dfrac{x^2 - 11}{x + 1} \lt 7$ when $\sqrt{11} \lt x \lt 9$ or $-\sqrt{11} \lt x \lt -2$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Note that $f(x) = x^3 - 1 = \left( x - 1 \right) \left( x^2 + x + 1 \right)$ and $g(x) = x^3 + 1 = \left( x + 1 \right) \left( x^2 - x + 1 \right)$.

            Then, for $x \lt -2$,

            $$
            \begin{align*} \dfrac{f(x)}{g(x + 1)} &= \dfrac{\left( x - 1 \right)\left( x^2 + x + 1 \right)}{\big( (x + 1) + 1 \big)\big( \left( x + 1 \right)^2 - \left( x + 1 \right) + 1 \big)} \\ &= \dfrac{\left( x - 1 \right)\left( x^2 + x + 1 \right)}{(x + 2)\Big( \left( x^2 + 2x + 1 \right) - \left( x + 1 \right) + 1 \Big)} \\ &= \dfrac{\left( x - 1 \right)\left( x^2 + x + 1 \right)}{(x + 2)\left( x^2 + x + 1 \right)} \\ &= \dfrac{x - 1}{x + 2} \end{align*}
            $$

            since there are no real values of $x$ for which $x^2 + x + 1 = 0$.

        b.  Note that

            $h(2) = \dfrac{f(2)}{g(2)} = \dfrac{2^3 - 1}{2^3 + 1} = \dfrac{\left( 2 - 1 \right)\left( 2^2 + 2 + 1 \right)}{\left( 2 + 1 \right)\left( 2^2 - 2 + 1 \right)} = \dfrac{(1 \times 7)}{(3 \times 3)}$

            $h(3) = \dfrac{f(2)f(3)}{g(2)g(3)} = \dfrac{\left(2^3 - 1\right)\left(3^3 - 1\right)}{\left( 2^3 + 1 \right)\left( 3^3 + 1 \right)} = \dfrac{(1 \times 7)(2 \times 13)}{(3 \times 3)(4 \times 7)}$

            $h(4) = \dfrac{f(2)f(3)f(4)}{g(2)g(3)g(4)} = \dfrac{\left(2^3 - 1\right)\left(3^3 - 1\right)\left( 4^3 - 1 \right)}{\left( 2^3 + 1 \right)\left( 3^3 + 1 \right)\left( 4^3 + 1 \right)} = \dfrac{(1 \times 7)(2 \times 13)(3 \times 21)}{(3 \times 3)(4 \times 7)(5 \times 13)}$

            Observe that as $n$ gets larger for $h(n)$, the numerator and denominator share more factors in common, resulting in more cancellations. Then, in general,

            $$
            \begin{align*} h(n) &= \dfrac{f(2)f(3)f(4)f(5) \cdots f(n)}{g(2)g(3)g(4)g(5) \cdots g(n)} \\ &= \left[ \dfrac{1}{g(2)} \right] \left[ \dfrac{f(2)}{g(3)} \right] \left[ \dfrac{f(3)}{g(4)} \right] \left[ \dfrac{f(4)}{g(5)} \right] \cdots \left[ \dfrac{f(n - 1)}{g(n)} \right] \left[ \dfrac{f(n)}{1} \right] \\ &= \left[ \dfrac{1}{9} \right] \left[ \dfrac{(2 - 1)}{(2 + 2)} \right] \left[ \dfrac{(3 - 1)}{(3 + 2)} \right] \left[ \dfrac{(4 - 1)}{(4 + 2)} \right] \cdots \left[ \dfrac{(n - 2)}{(n + 1)} \right] \left[ \dfrac{\left( n - 1 \right)\left( n^2 + n + 1 \right)}{1} \right] & \text{by part a)} \\ &= \dfrac{(1)(1)(2)(3)(4)(5) \cdots (n - 2)(n - 1)\left( n^2 + n + 1 \right)}{(3)(3)(4)(5) \cdots (n - 2)(n - 1)(n)(n + 1)} \\ &= \dfrac{(1)(2)\left( n^2 + n + 1 \right)}{(3)(n)(n + 1)} \\ &= \dfrac{2}{3} \left( \dfrac{n^2 + n + 1}{n^2 + n} \right) \\ &= \dfrac{2}{3} \left( 1 + \dfrac{1}{n^2 + n} \right) \end{align*}
            $$

            As $n$ tends to infinity, $\dfrac{1}{n^2 + n}$ will go to zero. Thus, the value of $h(n)$ will get closer and closer to $\dfrac{2}{3} \left( 1 + 0 \right) = \dfrac{2}{3}$ as $n$ goes to infinity. Therefore, the limiting value is $\dfrac{2}{3}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Since $\sin^2(x) + \cos^2(x) = 1$, then

            $$
            \begin{align*} \cos^4(x) &= \left( 1 - \sin^2(x) \right)^2 = 1 - 2\sin^2(x) + \sin^4(x) \\ \cos^6(x) &= \left( 1 - \sin^2(x) \right)^3 = 1 - 3\sin^2(x) + 3\sin^4(x) - \sin^6(x) \end{align*}
            $$

            So $f(x) = \cos^6(x) + \sin^6(x) = 1 - 3\sin^2(x) + 3\sin^4(x)$ and $g(x) = \cos^4(x) + \sin^4(x) = 1 - 2\sin^2(x) + 2\sin^4(x)$, giving

            $$
            h(x) = f(x) + kg(x) = (1 + k) - (3 + 2k)\sin^2(x) + (3 + 2k)\sin^4(x)
            $$

            If $3 + 2k = 0$, then the coefficients of $\sin^2{(x)}$ and $\sin^4{(x)}$ in $h(x)$ are both zero, so $h(x) = 1 + k$, which is constant for all $x$. In particular, if $3 + 2k = 0$, then $k = -\frac{3}{2}$ and $h(x) = -\frac{1}{2}$ for all $x$.

            Suppose there is some $k \neq -\dfrac{3}{2}$ such that $h(x)$ is constant. Observe that

            $$
            \begin{align*} h(0) &= 1 + k \\ h\left( \frac{\pi}{4} \right) &= (1 + k) - (3 + 2k)\left( \frac{1}{2} \right) + (3 + 2k) \left( \frac{1}{4} \right) = \frac{1}{4} + \frac{k}{2} \\ h\left( \frac{\pi}{6} \right) &= (1 + k) - (3 + 2k)\left( \frac{1}{4} \right) + (3 + 2k) \left( \frac{1}{16} \right) = \frac{7}{16} + \frac{5k}{8} \end{align*}
            $$

            These three expressions in $k$ cannot be equal for any single value of $k$, and hence $h(x)$ cannot be constant for all values of $x$ unless $k = -\dfrac{3}{2}$, which is a contradiction.

            Therefore, the only value of $k$ for which $h(x)$ is a constant for all values of $x$ is $k = -\dfrac{3}{2}$.

        b.  From part a),

            $$
            \begin{align*} h(x) &= f(x) + kg(x) \\ &= (1 + k) - (3 + 2k)\sin^2(x) + (3 + 2k)\sin^4(x) \\ &= (1 + k) - (3 + 2k)\sin^2(x) + (3 + 2k)\sin^2(x)\left( 1 - \cos^2(x) \right) \\ &= (1 + k) - (3 + 2k)\sin^2(x) + (3 + 2k)\sin^2(x) - (3 + 2k)\sin^2(x)\cos^2(x) \\ &= (1 + k) - (3 + 2k)\sin^2(x)\cos^2(x) \\ &= (1 + k) - (3 + 2k)\left( \frac{1}{4} \right) \left( 4\sin^2(x)\cos^2(x) \right) \\ &= (1 + k) - (3 + 2k)\left( \frac{1}{4} \right) \left( 2\sin(x)\cos(x) \right)^2 \\ &= (1 + k) - (3 + 2k)\left( \frac{1}{4} \right) \left( \sin^2(2x) \right) \\ &= (1 + k) - \frac{(3 + 2k)}{4} \sin^2{(2x)} \end{align*}
            $$

            since $\sin(2x) = 2 \sin(x) \cos(x)$.

            If $h(x) = 0$, then $(1 + k) - \dfrac{(3 + 2k)}{4} \sin^2(2x) = 0$, so $\sin^2(2x) = \dfrac{4(1 + k)}{3 + 2k}$.

            Since $-1 \leq \sin(2x) \leq 1$, then $0 \leq \sin^2(2x) \leq 1$, or

            $$
            0 \leq \dfrac{4(1 + k)}{3 + 2k} \leq 1
            $$

            If $k$ is chosen to satisfy this condition, then it will be possible to find some $c$ such that $\sin^2(2c) = \dfrac{4(1 + k)}{3 + 2k}$, since $c$ can be solved for directly.

            If $3 + 2k = 0$, then $k = -\dfrac{3}{2}$, so by part a), $h(x) = -\dfrac{1}{2} \neq 0$. So $k \neq -\dfrac{3}{2}$.

            **Case 1:** $3 + 2k \gt 0$:

            Since $3 + 2k \gt 0$ and $\dfrac{4(1 + k)}{3 + 2k} \geq 0$, multiplying both sides of the inequality by $3 + 2k$ will not change the inequality sign.

            Doing so on the left side of the inequality gives $0 \leq 4(1 + k)$, so $k \geq -1$.

            Using the right side of the inequality, $\dfrac{4(1 + k)}{3 + 2k} \leq 1$,

            $$
            \begin{align*} 4(1 + k) &\leq 3 + 2k \\ 4 + 4k &\leq 3 + 2k \\ 2k &\leq -1 \\ k &\leq -\frac{1}{2} \end{align*}
            $$

            Combining these two conditions gives $-1 \leq k \leq -\dfrac{1}{2}$.

            **Case 2:** $3 + 2k \lt 0$:

            Since $3 + 2k \lt 0$ and $\dfrac{4(1 + k)}{3 + 2k} \geq 0$, multiplying both sides of the inequality by $3 + 2k$ will reverse the inequality sign.

            Doing so on the left side of the inequality gives $4(1 + k) \leq 0$, so $k \leq -1$.

            Repeating this for the right side of the inequality, $4(1 + k) \geq (3 + 2k)$. Reversing the inequality from case 1 gives $k \geq -\frac{1}{2}$.

            However, the conditions $k \leq -1$ and $k \geq -\frac{1}{2}$ cannot be satisfied simultaneously, which gives a contradiction.

            Therefore, values of $x$ for which $h(x) = 0$ exist only when $-1 \leq k \leq -\dfrac{1}{2}$.
