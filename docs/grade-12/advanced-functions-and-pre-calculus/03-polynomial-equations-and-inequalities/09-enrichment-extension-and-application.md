---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/8/33/assignments/283"
course: "Advanced Functions and Pre-Calculus"
---

# Enrichment, Extension, and Application

## Exercises

1.  Suppose that $m$ and $n$ are real numbers for which the three (not necessarily distinct) roots of $x^3 - mx^2 + nx - 1 = 0$ are $m$, $n$, and $1$. What is the value of $m + n + 1$?

2.  <!-- -->

    a.  Show that the polynomial $f(x) = ax^3 + bx^2 + cx + d$, where $a + b + c + d = 0$ is divisible by $x - 1$.
    b.  Solve $2x^3 - 3x^2 + 1 \le 0$.
    c.  Find the sum of the coefficients in the expansion of $g(x) = (x + 2)(x^2 + 2x + 1)^2.$

3.  Determine all values of $t$ such that the roots of $t(x - 1)(x - 2) = x$ are real.

4.  Consider all equations $x^2 + bx + c = 0$ where $b$ and $c$ are integers between $1$ and $8$ inclusive. Determine how many of these equations have no real roots.

5.  Find all values of $x$ that solve the equation

    $$
    (x^2 - 3x + 1)^2 - 3(x^2 - 3x + 1) + 1 = x
    $$

6.  If $ax^3 + bx + c$, with $a \ne 0, c \ne 0$, has a factor of the form $x^2 + px + 1$, show that $a^2 - c^2 = ab$.

7.  In the equation $x^4 + bx^3 + cx^2 - 630 = 0$, $a$, $b$, and $c$ are integers. If $p$ is a prime number which is a root of the equation, then determine the value of $p$.

8.  If $k$ is a positive integer, determine the smallest positive value of $k$ for which the equation

    $$
    x^2 + kx = 4y^2 - 4y + 1
    $$

    has a solution $(x,y)$, where $x$ and $y$ are both integers.

9.  The remainder when $f(x) = x^5 - 2x^4 + ax^3 - x^2 + bx - 2$ is divided by $x + 1$ is $- 7$. When $f(x)$ is divided by $x - 2$, the remainder is $32$. Determine the remainder when $f(x)$ is divided by $x - 1$.

10. Find all pairs of primes $q$ and $r$ so that the equation $5x^2 - qx + r = 0$ has distinct rational roots.

??? success "Answers"

    1.  $m+n+1=-1$

    2.  <!-- -->

        a.  Proof; see solutions.
        b.  $2x^3-3x^2+1 \le 0$ for $x \le -\frac{1}{2}$ or $x=1$.
        c.  $48$

    3.  $t \le -3 - 2\sqrt{2}$ or $t \ge -3 + 2\sqrt{2}$

    4.  $27$

    5.  $x = 1 \pm\sqrt{2}$ or $x=2\pm\sqrt{3}$

    6.  Proof; see solutions.

    7.  $p=3$

    8.  $k=8$

    9.  The remainder is $-3$

    10. $5x^2-7x+2=0$ and $5x^2-11x+2=0$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  From the remainder theorem, $f(x)$ is divisible by $x-1$ if $f(1)=0$. Here $f(1) = a+b+c+d = 0$, and so $f(x)$ is divisible by $x-1$.

        b.  By the result in part a), the sum of the coefficients is zero, hence $x-1$ is a factor of $2x^3-3x^2+1$. Solving,

            $$
            \begin{align*} 2x^3-3x^2+1 & \le 0\\ (x-1)(2x^2-x-1) & \le 0\\ (x-1)(x-1)(2x+1) & \le 0\\ (x-1)^2(2x+1) & \le 0 \end{align*}
            $$

            So $2x^3-3x^2+1 = 0$ for $x=1$ and $x = -\frac{1}{2}$.

            Since $(x-1)^2 \ge 0$ for all $x$, $2x^3-3x^2+1 \lt 0$ for $2x+1 \lt 0$, and so $2x^3-3x^2+1 \le 0$ for $x \le -\frac{1}{2}$ or $x=1$.

        c.  Modelling the above results, the sum of the coefficients is equal to $f(1)$.

            Here, $f(1) = (1+2)(1+2+1)^2 = 48$, so the sum of the coefficients of $g(x) = (x+2)(x^2+2x+1)^2$ is $48$.

    3.  There is no solution provided for this question.

    4.  The leading coefficient is $1$. So there are no real roots if and only if the discriminant $D = b^2-4c \lt 0$ or equivalently, $c \gt \dfrac{b^2}{4}$.

        Each of $b$ and $c$ are integers between $1$ and $8$ inclusive. So enumerating we have:

        $$
        \begin{align*} b &= 1, &&c \gt \tfrac{1}{4} &&\text{so there are } 8 \text{ possible values for } c . \\ b &= 2, &&c \gt 1 &&\text{so there are } 7 \text{ possible values for } c . \\ b &= 3, &&c \gt \tfrac{9}{4} &&\text{so there are } 6 \text{ possible values for } c . \\ b &= 4, &&c \gt 4 &&\text{so there are } 4 \text{ possible values for } c . \\ b &= 5, &&c \gt \tfrac{25}{4} &&\text{so there are } 2 \text{ possible values for } c . \\ b &= 6,7, 8 &&c \gt 9 &&\text{so there are no possible values for } c . \\ \end{align*}
        $$

        So in total there are $27$ possible pairs of values for $b$ and $c$ that satisfy the conditions, and hence there are $27$ equations with no real roots.

    5.  There is no solution provided for this question.

    6.  Since one factor is a quadratic, the other factor must be of the form $dx+e$, for some values $d$ and $e$. That is

        $$
        \begin{align*} (x^2+px+1)(dx+e) &= ax^3+bx+c \\ dx^3+(e+dp)x^2+(d+pe)x+e &= ax^3+bx+c \end{align*}
        $$

        Equating the coefficients, we have

        $$
        \begin{align} d &= a \\ e+dp &= 0 \\ d+pe &= b \\ e &= c \end{align}
        $$

        Substituting from equations $(1)$ and $(4)$ into $(2)$ and rearranging: $p = -\dfrac{c}{a}$. Substituting this and $(1)$ and $(4)$ into $(3)$: $a - \dfrac{c^2}{a} = b$

        Multiplying both sides of this equation by $b$, we obtain $a^2-c^2 = ab$.

    7.  There is no solution provided for this question.

    8.  If $x^2+kx=4y^2-4y+1$, then $x(x+k) = (2y-1)^2$.

        Since $y$ is an integer, $2y-1$ is odd and so $(2y-1)^2$ is odd.

        Therefore both $x$ and $x+k$ are odd and hence $k$ is even. (If $k$ were odd, then $x$ and $x + k$ would be even and odd, or odd and even).

        Since $x$ is odd, let $x = 2m-1$ for some integer $m$. Then

        $$
        \begin{align*} x(x+k) = (2m-1)(2m-1+k) &= (2y-1)^2\\ (2m-1)^2 + k(2m-1) &= 4y^2-4y+1\\ 4m^2-4m+1 +k(2m+1) &= 4y^2-4y+1\\ k(2m-1) &= 4(y(y-1) - m(m-1)) \end{align*}
        $$

        Since $y(y-1)$ and $m(m-1)$ are both products of consecutive integers, they are both even and their difference is divisible by $2$. So the right hand side of the equation is divisible by $8$. But $2m-1$ is odd and so $k$ must be divisible by $8$. This tells us that $k$ must be *at least* $8$; we now check if $k = 8$ works.

        If $m=1$ (and so $x=1$), and $y=2$, then $k = 4 \times 2 = 8$. So $k=8$ works and hence, $k=8$ is the smallest positive value for $k$.

    9.  There is no solution provided for this question.

    10. Since the equation has rational roots, the equation can be written in the form

        $$
        \left( \frac{5a}{b}x - r \right)\left( \frac{b}{a}x - 1 \right) = 5x^2 - \left( \frac{5a}{b} + \frac{br}{a} \right)x + r = 0
        $$

        where $a, b$ are integers that are relatively prime (that is, they have no common factors). Then, $q = \frac{5a}{b} + \frac{br}{a}$.

        Since $5$ and $r$ are both prime, and $q$ is an integer, we must have $a = b = 1$ or $a = r, b = 1$ or $a = 1, b = 5$. (The latter two cases for $a$ and $b$ give the same value for $q$).

        Thus, we can write the quadratic equation as

        $$
        \begin{align*} (5x-r)(x-1) &= 5x^2-(r+5)x+r = 0 \\ (5x-1)(x-r) &= 5x^2-(5r+1)+r = 0 \end{align*}
        $$

        Equate coefficients with the original quadratic equation. In the first case, $r+5 = q$, then $q-r=5$. So one of $q$ or $r$ must be even and one must be odd. The only even prime number is $2$ and since $q$ and $r$ are prime, then $q = 7$ and $r=2$.

        In the second case, $5r+1 = q$, and again, one of $q$ and $r$ must be even and one must be odd. The only even prime is $2$ and so the only solution is $r=2$, $q=11$.

        Therefore, the only equations of the form $5x^2-qx+r=0$ where $q$ and $r$ are prime and where the equations have distinct rational roots are $5x^2-7x+2=0$ and $5x^2-11x+2=0$.
