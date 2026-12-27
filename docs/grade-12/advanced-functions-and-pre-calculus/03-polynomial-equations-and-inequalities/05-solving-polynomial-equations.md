---
title: "Solving Polynomial Equations"
source: "https://courseware.cemc.uwaterloo.ca/8/33/assignments/72"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Polynomial Equations

## Lesson Part 1

### Solving Quadratic Equations

Quadratics are $2^{nd}$ degree polynomials.

In the past you have used various methods to solve quadratic equations. One way to determine the roots of a quadratic equation (or the zeros of a quadratic function) is to factor the quadratic.

For example, to find the zeros (or $x$-intercepts) of the given parabola, we would set $y = 0$ and factor.

$$
\begin{align*} y &= 2x^2 + 3x - 20 \\ 0 &= (2x - 5)(x + 4) \end{align*}
$$

For the product of these factors to equal zero, one of the factors must equal zero.

$$
2x - 5 = 0\quad\text{or}\quad x + 4 = 0
$$

Therefore, $x = \frac{5}{2}$ and $x = -4$ are the roots, or solutions, to the equation $0 = 2x^2 + 3x - 20$,

and $x = \frac{5}{2}$ and $x = -4$ are the zeros, or $x$-intercepts, of the function $y = 2x^2 + 3x - 20$.

We can now employ this same method to solve higher degree polynomial equations.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Solving Higher Degree Equations

#### Example 1

Solve $2x^3+8x^2-3x-12=0$.

??? success "Solution"

    The first step in solving polynomial equations of degree $2$ or higher is to ensure that all terms are to one side of the equation, leaving $0$ on the other side.

    Once factored, we can then rely on the premise that the product of factors is equal to zero when one of the factors is zero. This first equation is ready to factor.

    $$
    2x^3 + 8x^2 - 3x - 12=0
    $$

    Since $(2)(-12)=(8)(-3)$, this cubic can be factored by grouping.

    Factor $2x^2$ from the first two terms and $-3$ from the last two terms. Now, we can factor $(x + 4)$ from both groups, leaving a factor of $(2x^2 - 3)$. The quadratic factor cannot be factored further.

    $$
    \begin{align*} 2x^3 + 8x^2 - 3x - 12 &= 0 \\ 2x^2\textcolor{BrickRed}{(x + 4)} - 3\textcolor{BrickRed}{(x + 4)} &= 0 \\ \textcolor{BrickRed}{(x + 4)}(2x^2 - 3) &= 0 \end{align*}
    $$

    Thus, $x + 4 = 0$ or $2x^2 - 3 = 0$.

    The quadratic factor cannot be factored further. But by isolating $x^2$, we can solve for $x$.

    $$
    \begin{align*} x + 4 &= 0 \\ x &= -4 \end{align*}
    $$

    $$
    \begin{align*} 2x^2 - 3 &= 0 \\ 2x^2 &= 3 \\ x^2 &= \frac{3}{2} \\ x &= -\sqrt{\frac{3}{2}}, \ \sqrt{\frac{3}{2}} \end{align*}
    $$

    The solution here is $x = -4$, $-\sqrt{\frac{3}{2}}$, or $\sqrt{\frac{3}{2}}$.

    Although the radical answer is correct, good mathematical practice is to remove the radical values from the denominator. This is called rationalizing the denominator.

    $$
    \begin{align*} x &= -\sqrt{\frac{3}{2}}, \sqrt{\frac{3}{2}} \\ x &= -\frac{\sqrt{3}}{\sqrt{2}} \times \frac{\sqrt{2}}{\sqrt{2}}, \frac{\sqrt{3}}{\sqrt{2}} \times \frac{\sqrt{2}}{\sqrt{2}} \\ x &= -\frac{\sqrt{6}}{2}, \frac{\sqrt{6}}{2} \end{align*}
    $$

    By breaking up the fraction and expressing it as $\frac{\sqrt{3}}{\sqrt{2}}$ and then multiplying both the numerator and denominator by $\sqrt{2}$, we end up with an answer of $\pm \frac{\sqrt{6}}{2}$ for the radical answer.

    Therefore, the roots to this equation are $x = -4$ and $\pm \dfrac{\sqrt{6}}{2}$.

## Lesson Part 2

### Solving Higher Degree Equations

#### Example 2

Solve $2x^2 (x-5)=12x-48$.

??? success "Solution"

    In our second example, we will need to first expand the left side of the equation and then collect the terms to one side.

    $$
    \begin{align*} 2x^3-10x^2 &= 12x-48 \\ 2x^3-10x^2-12x+48 & = 0 \end{align*}
    $$

    We start the factoring process by first removing the common factor 2 from each term of the polynomial.

    $$
    \begin{align*} 2x^3-10x^2-12x+48 & = 0 \\ 2(x^3-5x^2-6x+24) & = 0 \end{align*}
    $$

    We are now ready to use the rational root theorem and the factor theorem on the remaining factor $P(x)=x^3-5x^2-6x+24$.

    Use the rational root theorem and the factor theorem on the remaining factor, $P(x)$.

    With a constant term of $24$ and a leading coefficient of $1$, the test values we will use for the factor theorem will include all positive and negative factors of 24.

    $$
    \pm1,\pm2,\pm3,\pm4,\pm6,\pm8,\pm12,\pm24
    $$

    .

    $$
    \begin{align*} P(2)&= 2\left((2)^3-5(2)^2-6(2)+24\right) \\ &= 2(8-20-12+24) \\ &=0 \end{align*}
    $$

    Therefore, $(x - 2)$ is a factor.

    The corresponding quadratic factor can be found using long division, synthetic division, or the “have and need” method.

    $$
    2(x^3-5x^2-6x+24) = 0
    $$

    $$
    2(x - 2)(\blacksquare x^2 + \blacksquare x + \blacksquare) = 0
    $$

    Using the “have and need” method, the first term of the quadratic factor must be $x^2$ since $x(x^2) = x^3$.

    $$
    2(x - 2)(x^2 + \blacksquare x + \blacksquare) = 0
    $$

    The last term must be $-12$ since $-2(-12) = 24$.

    $$
    2(x - 2)(x^2 + \blacksquare x - 12) = 0
    $$

    Expand what we have so far.

    $$
    x^3 - 2x^2 - 12x + 24
    $$

    We have the first and the last terms of $P(x)$.\
    We also have $-2x^2$. $P(x)$ has $-5x^2$. So we still need $-3x^2$.\
    We aslo have $-12x$. $P(x)$ has $-6x$. So we still need a $6x$.

##### Need:

$$
-3x^2 + 6x = -3x(x - 2)
$$

Common factoring the $-3x$ from these two terms, produces the factor $(x - 2)$.\
Therefore, the middle term must be $-3x$.

$$
2(x - 2)(x^2 - 3x - 12) = 0
$$

This quadratic factor cannot be factored further. We are ready to set the two factors, $(x - 2)$ and $x^2 - 3x - 12$ equal to $0$, and solve for $x$. To solve the quadratic, we will use the quadratic formula.

$$
\begin{align*} x - 2 = 0 \quad &\text{or} \quad x^2 - 3x - 12 = 0 \\ x = 2 \quad &\text{or} \quad x = \dfrac{-(-3) \pm \sqrt{(-3)^2 - 4(1)(-12)}}{2(1)} \\ x = 2 \quad &\text{or} \quad x = \dfrac{3 \pm \sqrt{57}}{2} \end{align*}
$$

Answers are left in radical form provide exact value.

It is sometimes helpful to know the approximate value of these numbers so we can say that the $3$ roots to the equation are $x = 2$, $x \approx 5.27$, and $x \approx -2.27$.

If we consider the related cubic function of this polynomial,

$$
y= 2x^3-10x^2-12x+48
$$

the $x$-intercepts of the function would be obtained by setting $y=0$ and solving the equation.

Hence, the zeros of the function would also be $x = 2$, $x \approx 5.27$, and $x \approx -2.27$.

We can now use this knowledge of solving polynomial equations to assist us in sketching the graph of certain polynomial functions. Let's consider the graph of the cubic function $2x^3-10x^2-12x+48 = 0$.

The $x$-intercepts of the function would be obtained by setting $y = 0$ and solving the equation.

This is the cubic equation we just finished solving. Hence, the zeros of the function would be the same as the roots of this equation.

$$
y=2x^3-10x^2-12x+48
$$

Zeros: $x=2$, $x\approx 5.27$, and $x\approx -2.27$

![](../../../assets/cemc/advanced-functions-and-pre-calculus/167fecef-cubic-1.png)

##### Check Your Understanding B and C

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Solution Continued

The leading coefficient of the cubic function is positive.\
Therefore,

$$
x \rightarrow \infty, y\rightarrow \infty
$$

And as

$$
x \rightarrow -\infty, y\rightarrow -\infty
$$

![The function starts in quadrant 3 and ends in quadrant 1.](../../../assets/cemc/advanced-functions-and-pre-calculus/db7577c4-cubic-2.png)

The $y$-intercept is $48$ (the constant term of the polynomial), which is found by setting $x = 0$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/1bae29ff-cubic-3.png)

The three zeros are of multiplicity $1$. Therefore, the curve will pass directly through the axis at each zero.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/522fd407-cubic-4.png)

The exact location of the turning points of the curve can be determined using calculus techniques, but this is beyond the scope of this course.

## Lesson Part 3

Let's consider another graphing example.

### Solving Higher Degree Equations

#### Example 3

Sketch a possible graph of $f(x)=-x^3-4x+5$ using the zeros, $y$-intercept, and end behaviour of the function.

??? success "Solution"

    First, we find the zeros. Set $f(x)=0$, and then we determine the roots of the cubic equation.

    $$
    0=-x^3-4x+5
    $$

    It may be easy to factor this cubic by first factoring the leading coefficient, $-1$, from each term. We also have the option of dividing both sides of the equation by $-1$. It is often easier to factor a polynomial when the leading coefficient is positive.

    $$
    0=-(x^3+4x-5)
    $$

    The next step in factoring is to find the first factor using the factor theorem.

    $$
    \begin{align*} f(1) &= (1)^3+4(1)-5 \\ &= 0 \end{align*}
    $$

    Therefore, $(x - 1)$ is a factor of $f(x)$.

    We can then use long division, synthetic division, or the “have and need” method to find the corresponding factor.

    $$
    0=-(x-1)(x^2+x+5)
    $$

    We now have a linear and quadratic factor for the cubic function.

    The quadratic factor, $x^2 + x + 5$, is non-factorizable, so $x - 1 = 0$ or $x^2 + x + 5 = 0$. So we use the quadratic formula to determine additional values of $x$

    $$
    \begin{align*} x -1 = 0 \quad \text{or} \quad x &= \frac{-1 \pm \sqrt{1^2 - 4(1)(5)}}{2(1)} \\ x = 1 \quad \text{or} \quad x &= \frac{-1 \pm \sqrt{-19}}{2} \end{align*}
    $$

    The roots determined using the quadratic formula are non-real roots. These non-real roots can be expressed as

    $$
    \dfrac{-1 \pm \sqrt{-19}}{2} = \frac{-1 \pm \sqrt{19i^2}}{2} = \dfrac{-1 \pm i\sqrt{19}}{2}
    $$

    using $i$, where $i^2=-1$.

    Therefore, the roots are $x=1$ and $x=\dfrac{-1 \pm i\sqrt{19}}{2}$ .

    The values containing $i$ are in the complex number system: a number system containing both real numbers and imaginary numbers. Imaginary numbers are formed from the square root of negative values.

    Non-real values for zeros do not result in $x$-intercepts for the function sketched in the $(x,y)$-plane.

    Graphically, this means that there is only one $x$-intercept at $(1,0)$. The $y$-intercept is $(0,5)$.

    This is a cubic function with negative leading coefficient, $-1$, hence

    $$
    x \rightarrow \infty, y \rightarrow -\infty
    $$

    and

    $$
    x \rightarrow -\infty, y \rightarrow \infty
    $$

    With only this information, we are unsure of whether the cubic has two turning points or a point of inflection (no turning point).

    The following two graphs satisfy the information we have for the function, but they may not accurately depict the graph of this specific function. More information is needed.

    ![A possible sketch of y=-x^3-4x+5 with no turning points.](../../../assets/cemc/advanced-functions-and-pre-calculus/6a041682-cubicgraphguess1.png)

    ![A possible sketch of y=-x^3-4x+5 with two turning points.](../../../assets/cemc/advanced-functions-and-pre-calculus/88abf88b-cubicgraphguess2.png)

    The first sketch is actually very close to the actual graph of the function.

#### Example 4

Given that the equation $x^3+kx^2-3x+18=0$ has $2$ equal real roots, determine the value of $k$ and all roots of this equation.

??? success "Solution"

    **Fact:** A cubic equation has $3$ roots.

    **Fact:** Non-real (complex) roots occur in conjugate pairs (i.e., $a\pm bi$).

    In this particular situation, the equation is said to have two equal real roots and, therefore, it must have three real roots since non-real roots will appear in conjugate pairs.

    Let the $3$ roots of the cubic equation be $x = p$, $x = p$, and $x = r$, where $p$ and $r$ are real.

    It then follows that

    $$
    (x - p)(x - p)(x - r) = x^3 + kx^2 - 3x + 18
    $$

    We can now expand the left side of the equation by multiplying the factors.

    $$
    \begin{align*} (x - p)(x - p)(x - r) &= x^3 + kx^2 - 3x + 18 \\ (x^2 - 2px + p^2)(x - r) &= x^3 + kx^2 - 3x + 18 \\ x^3 - rx^2 - 2px^2 + 2prx + p^2x - p^2r &= x^3 + kx^2 - 3x + 18 \end{align*}
    $$

    Then, simplify by collecting like terms. In order for the left side of the equation to equal the right side, the coefficients of each term must be the same.

    $$
    x^3 - (2p + r)x^2 + (2pr + p^2)x - p^2r = x^3 + kx^2 - 3x + 18
    $$

    We equate the coefficients.

    $$
    \begin{align} -(2p + r) &= k \\ 2pr + p^2 &= -3 \\ -p^2r &= 18 \end{align}
    $$

    Since $-p^2r = 18$, $p \neq 0$ and $r \neq 0$. Rearranging equation $(3)$, we have $r = -\dfrac{18}{p^2}$.

    Substituting equation $(3)$, $r=-\dfrac{18}{p^2}$, into equation $(2)$, $2pr + p^2 = -3$, gives

    $$
    \begin{align*} 2p\left(-\frac{18}{p^2}\right) + p^2 &= -3 \\ -\frac{36}{p} + p^2 &= -3 \\ \text{ Multiplying both sides by } p,\ -36 + p^3 &= -3p \\ p^3 + 3p - 36 &= 0 \end{align*}
    $$

    Simplifying the resulting equation, we end up with a cubic in terms of $p$. And we must now factor this cubic to solve for $p$.

    Using the factor theorem, the polynomial, $p^3+3p-36$, equals zero when $p=3$. Therefore, $p-3$ is a factor.

    To find the corresponding quadratic factor, we can use either long division, synthetic division, or the “have and need” method.

    $$
    (p - 3)(p^2 + 3p + 12) = 0
    $$

    Again in this situation, the quadratic factor cannot be factored further. So we can solve now for $p$.

    Therefore, $p = 3$ or $p = \dfrac{-3 \pm \sqrt{-39}}{2}$.

    Since $p$ is a real root, then $p$ must equal $3$.

    We can then substitute this value into equation $(3)$ to find $r$.

    $$
    \begin{align*} r &= -\frac{18}{p^2} \tag{3} \\ &= -\frac{18}{3^2} \\ &= -2\end{align*}
    $$

    Substitute the values for $p$ and $r$ into equation $(1)$ to find $k$.

    $$
    \begin{align*}k &= -(2p + r) \tag{1} \\ &= -(2(3) + (-2)) \\ &= -4\end{align*}
    $$

    Therefore, $k=-4$ and the roots of the equation, $x^3 - 4x^2 - 3x + 18 = 0$, are $-2$ (multiplicity $1$) and $3$ (multiplicity $2$).

## Lesson Part 4

### Summary

<!-- -->

-   If a polynomial equation, $P(x)=0$, is factorable, the roots of the equation are determined by factoring the polynomial, setting each factor to zero, and then solving each of these equations individually.
-   An $n^{th}$ degree polynomial equation has at most $n$ distinct roots.
-   The solutions to a polynomial equation $P(x)=0$ are the zeros of the corresponding polynomial function $y=P(x)$.
-   The $x$-intercepts of the graph of $y=P(x)$ are the real zeros of the polynomial function.
-   If a polynomial equation of degree 3 or greater cannot be factored, the roots of the equation must be determined using technology or higher-level mathematical procedures.

## Exercises

1.  Solve the following polynomial equations by factoring where $x \in \mathbb{R}$.

    <!-- -->

    a.  $x^3 - 5x^2 - 4x + 20 = 0$
    b.  $2x^3 + 3x^2 = 11x + 6$
    c.  $4x^2 = x^3 + 2x + 3$
    d.  $x^4 - 7x^2 + 12 = 0$
    e.  $2x^3 + 15 = 6x^2 + 5x$
    f.  $2x(x^3 + 1) = x^2(4x + 1)$
    g.  $2x^4 + 8x + 12 = 3x^2(x + 3)$

2.  Find all possible roots of the polynomial equation where $x \in \mathbb{C}$.

    <!-- -->

    a.  $2x^3 + 5x^2 + 14x + 6 =0$
    b.  $8x^4 = x$
    c.  $x^2(4x^2 + 17) = 15$

3.  If one root in each of the given equations is $x=2$, determine the other roots. In the following equations, $k \in \mathbb{R}$.

    <!-- -->

    a.  $3x^3 - 15x^2 + kx - 4 = 0$
    b.  $25x^4 + kx^2 + 16 = 0$

4.  Sketch a possible graph for each polynomial function, using the intercepts and end behaviour of the function.

    <!-- -->

    a.  $y = 2x^3 - 12x^2 + 18x$
    b.  $y = -x^3 + 4x^2 + x - 4$
    c.  $y = x^4 - 8x^2 + 16$

5.  Explain why

    <!-- -->

    a.  $15x^5 + 4x^4 + 9x^2 + 7x + 380 = 0$ has at least one real root.
    b.  $5x^6 + 3x^4 + 8x^2 + 120 = 0$ has no real roots.

6.  A rectangular holding tank is $x$ metres deep, $(6x - 8)$ metres long, and $(6x - 16)$ metres wide. Find the dimensions of the tank with a volume of $512 \text{ m}^3$.

7.  The product of the squares of two consecutive integers is $1764$. Find all possible values for the integers.

8.  A rectangular sheet of metal with dimensions $20$ cm by $15$ cm is to be used to create an open top box by cutting a square, $x\ \text{cm}$ by $x\ \text{cm}$, from each corner and bending up the sides. If a volume of $375~\text{cm}^3$ is required, determine the side length of the squares that must be cut.

    ![20 cm by 15 cm rectangular sheet with squares cut out from each corner.](../../../assets/cemc/advanced-functions-and-pre-calculus/d2cd7def-exercise8.png)

9.  A box with a lid is to be created from a $50$ cm by $30$ cm piece of cardboard by cutting $x$ by $x$ squares from the four corners of the cardboard, and at the centre of the two sides, as shown in the diagram. Determine the function that represents the volume of the box in terms of $x$, and state the restrictions on $x$. If the box is to have a volume of $1750 \text{ cm}^3$, determine the side length of the squares that need to be cut

    ![50 cm by 30 cm rectangular sheet with squares cut from each corner and middle to form a lidded box net.](../../../assets/cemc/advanced-functions-and-pre-calculus/e34b68c4-exercise9.png)

10. Solve $x^2(x^2 + 6) = 5x^3 - x + 1, x \in \mathbb{R}$.

11. The first three square pyramidal numbers are $1, 5,$ and $14$ as shown in the diagram. The number of balls in each layer of the pyramids is a perfect square.

    ![Pyramidal numbers 1, 5, 14, formed by stacking layers of n^2 balls, n = 1, 2, 3](../../../assets/cemc/advanced-functions-and-pre-calculus/c620535c-exercise11.png)

    The only pyramidal number, other than $1$, that is a perfect square is $4900$. How many layers are in the pyramid which contains 4900 balls?

    **Note:** The sum of the first $n$ perfect squares is $\frac{n(n + 1)(2n + 1)}{6}$.

12. Determine all possible values of $n, n \in \mathbb{R}$, such that the equation $3x^3 + 11x^2 + 8x + n = 0$ has two equal real roots.

??? success "Answers"

    1.  <!-- -->

        a.  $x = \pm 2, 5$
        b.  $x = -3, -\frac{1}{2}, 2$
        c.  $x = 3, \dfrac{1 \pm \sqrt{5}}{2}$
        d.  $x = \pm 2, \pm \sqrt{3}$
        e.  $x = 3, \pm \frac{\sqrt{10}}{2}$
        f.  $x = 0, 2, \pm \frac{\sqrt{2}}{2}$
        g.  $x = -\frac{3}{2}, -1, 2$

    2.  <!-- -->

        a.  $x = -\frac{1}{2}, -1 \pm i\sqrt{5}$
        b.  $x = 0, \frac{1}{2}, \frac{-1 \pm i\sqrt{3}}{4}$
        c.  $x = \pm \frac{\sqrt{3}}{2}, ~ \pm i\sqrt{5}$

    3.  <!-- -->

        a.  Roots are $x = 2, \frac{9 \pm \sqrt{57}}{6}$
        b.  Roots are $x = \pm 2, \pm \frac{2}{5}$

    4.  Answers may vary.

        <!-- -->

        a.  ![Cubic with zero at x=0; zero of order 2 at x=3; positive leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/aa2d0d08-answer-solution4a.png)
        b.  ![Cubic with zero at x=-1, 1, 4; negative leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/c634b911-answer-solution4b.png)
        c.  ![Quartic with zeros of order 2 at x=-2, 2; positive leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/6cf551ba-answer-solution4c.png)

    5.  <!-- -->

        a.  Odd degree (quintic) function
        b.  $5x^6 + 3x^4 + 8x^2 \geq 0$ for all $x \in \mathbb{R}$, $\therefore 5x^6 + 3x^4 + 8x^2 + 120 \geq 120$ for all $x \in \mathbb{R}$.

    6.  The tank is $4$m deep by $8$m wide by $16$ m long.

    7.  The two integers are $6$ and $7$, or $-6$ and $-7$.

    8.  $x = \frac{5}{2} \text{ cm }$ or $x = \frac{15 - 5\sqrt{3}}{2} \approx 3.17 \text{ cm }.$

    9.  The volume is given by $V(x) = x(30 - 2x)(\frac{50 - 3x}{2})\ = x(15 - x)(50 - 3x), 0 \lt x \lt 15$. Solution is $x = 5$ or $x = \frac{40 - 5\sqrt{22}}{3} \approx 5.5 \text{ cm }.$

    10. $x = 1 \pm \sqrt{2}, \frac{3 \pm \sqrt{5}}{2}.$

    11. $n = 24 .$

    12. $n = -4$ or $n = \frac{400}{243} .$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Let $f(x) = 2x^3 + 5x^2 + 14x + 6$. $f\left( -\frac{1}{2} \right) = 0$, so $(2x + 1)$ is a factor of $f(x)$. Dividing gives

            $$
            \begin{align*} 2x^3 + 5x^2 + 14x + 6 &= 0 \\ (2x + 1)(x^2 + 2x + 6) &= 0 \end{align*}
            $$

            so $2x + 1 = 0$ or $x^2 + 2x + 6 = 0$.

            <table> <tbody> <tr> <td>&#92;&#91;&#92;begin{align&#42;} 2x + 1 &amp;= 0 &#92;&#92; x &amp;= -&#92;frac{1}{2} &#92;end{align&#42;}&#92;&#93;</td> <td>or</td> <td>&#92;&#91;&#92;begin{align&#42;} x &amp;= &#92;dfrac{-2 &#92;pm &#92;sqrt{4 - 4(6)}}{2} &#92;&#92; &amp;= &#92;dfrac{-2 &#92;pm &#92;sqrt{-20}}{2} &#92;&#92; &amp;= &#92;dfrac{-2 &#92;pm i&#92;sqrt{20}}{2} &#92;&#92; &amp;= &#92;dfrac{-2 &#92;pm i(2&#92;sqrt{5})}{2} &#92;&#92; &amp;= -1 &#92;pm i&#92;sqrt{5} &#92;end{align&#42;}&#92;&#93;</td> </tr> </tbody> </table>

            Therefore $x = -\frac{1}{2}, -1 \pm i\sqrt{5}$.

        b.  Let $f(x) = 8x^4 - x$. Factoring,

            $$
            \begin{align*} 8x^4 - x &= 0 \\ x(8x^3 - 1) &= 0 \\ x(2x - 1)(4x^2 + 2x + 1) &= 0 \end{align*}
            $$

            <table> <tbody> <tr> <td>&#92;&#91;&#92;begin{align&#42;} x &amp;= 0 &#92;&#92; &#92;end{align&#42;}&#92;&#93;</td> <td>or</td> <td>&#92;&#91;&#92;begin{align&#42;} 2x - 1 &amp;= 0 &#92;&#92; x &amp;= &#92;frac{1}{2} &#92;end{align&#42;}&#92;&#93;</td> <td>or</td> <td>&#92;&#91;&#92;begin{align&#42;} x &amp;= &#92;dfrac{-2 &#92;pm &#92;sqrt{4 - 4(4)}}{8} &#92;&#92; &amp;= &#92;dfrac{-2 &#92;pm &#92;sqrt{-12}}{8} &#92;&#92; &amp;= &#92;dfrac{-2 &#92;pm i&#92;sqrt{12}}{8} &#92;&#92; &amp;= &#92;dfrac{-2 &#92;pm i(2&#92;sqrt{3})}{8} &#92;&#92; &amp;= &#92;dfrac{-1 &#92;pm i&#92;sqrt{3}}{4} &#92;end{align&#42;}&#92;&#93;</td> </tr> </tbody> </table>

            Therefore $x = 0, \frac{1}{2}, \dfrac{-1 \pm i\sqrt{3}}{4}$.

        c.  Rearranging the equation and factoring,

            $$
            \begin{align*} 4x^4 + 17x^2 - 15 &= 0 \\ (4x^2 - 3)(x^2 + 5) &= 0 \end{align*}
            $$

            <table> <tbody> <tr> <td>&#92;&#91;&#92;begin{align&#42;} 4x^2 - 3 &amp;= 0 &#92;&#92; x^2 &amp;= &#92;frac{3}{4} &#92;&#92; x &amp;= &#92;pm &#92;frac{&#92;sqrt{3}}{2} &#92;end{align&#42;}&#92;&#93;</td> <td>or</td> <td>&#92;&#91;&#92;begin{align&#42;} x^2 + 5 &amp;= 0 &#92;&#92; x^2 &amp;= -5 &#92;&#92; x &amp;= &#92;pm i&#92;sqrt{5} &#92;end{align&#42;}&#92;&#93;</td> </tr> </tbody> </table>

            Therefore $x = \pm i\sqrt{5},\ \pm \frac{\sqrt{3}}{2}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Factoring the equation,

            $$
            \begin{align*} y &= 2x^3 - 12x^2 + 18x \\ y &= 2x(x^2 - 6x + 9) \\ &= 2x(x - 3)^2 \end{align*}
            $$

            Setting $y = 0$, we see that the function has $x$-intercepts at $x = 0$ and $x = 3$ (order $2$). The $y$-intercept is $0$. The function is cubic with positive leading coefficient, so $y \rightarrow \infty$ as $x \rightarrow \infty$ and $y \rightarrow -\infty$ as $x \rightarrow -\infty$. A possible sketch is\
            ![Cubic with zero at x=0; zero of order 2 at x=3; positive leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/aa2d0d08-answer-solution4a.png)

        b.  Factoring the equation by grouping,

            $$
            \begin{align*} y &= -x^3 + 4x^2 + x - 4 \\ y &= -x^2(x - 4) + (x - 4) \\ &= (x - 4)(-x^2 + 1) \\ &= -(x - 4)(x - 1)(x + 1) \end{align*}
            $$

            Setting $y = 0$, we see that the function has $x$-intercepts at $x = -1, 1$ and $4$. The $y$-intercept is $-4$. The function is cubic with negative leading coefficient, so $y \rightarrow -\infty$ as $x \rightarrow \infty$ and $y \rightarrow \infty$ as $x \rightarrow -\infty$. A possible sketch is\
            ![Cubic with zero at x=-1, 1, 4; negative leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/c634b911-answer-solution4b.png)

        c.  Factoring the equation,

            $$
            \begin{align*} y &= x^4 - 8x^2 + 16 \\ y &= (x^2 - 4)^2 \\ &= \left[(x - 2)(x + 2)\right]^2 \\ &= (x - 2)^2(x + 2)^2 \end{align*}
            $$

            Setting $y = 0$, we see that the function has $x$-intercepts at $x = \pm 2$ (both of order $2$). The $y$-intercept is $16$. The function is quartic with positive leading coefficient, so $y \rightarrow \infty$ as $x \rightarrow \pm \infty$. A possible sketch is\
            ![Quartic with zeros of order 2 at x=-2, 2; positive leading coefficient](../../../assets/cemc/advanced-functions-and-pre-calculus/6cf551ba-answer-solution4c.png)

    5.  There is no solution provided for this question.

    6.  Using the formula for volume of a rectangular solid, $V(x) = l w h$, we have $V(x) = x(6x - 8)(6x - 16)$.\
        The height, $h = x$, is a positive quantity so $x \gt 0$.\
        The length, $l = 6x - 8$, must be positive so $6x - 8 \gt 0$ and $x \gt \frac{4}{3}$.\
        The width, $w = 6x - 16$, is positive so $6x - 16 \gt 0$ and $x \gt \frac{8}{3}$.\
        Thus $x \gt \frac{8}{3}, x \in \mathbb{R}$.\
        Since the volume is $512$,

        $$
        \begin{align*} 512 &= x(6x - 8)(6x - 16) \\ 512 &= (6x^2 - 8x)(6x - 16) \\ 512 &= 36x^3 - 144x^2 + 128x \\ 0 &= 36x^3 - 144x^2 + 128x - 512 \\ 0 &= 9x^3 - 36x^2 + 32x - 128 \\ 0 &= 9x^2(x - 4) + 32(x - 4) \\ 0 &= (x - 4)(9x^2 + 32) \\ \end{align*}
        $$

        so $x - 4 = 0$ or $9x^2 + 32 = 0$. But $9x^2 + 32 = 0$ has no real roots, so $x = 4 \gt \frac{8}{3}$ is the only solution. Therefore the height of the tank is $h = x = 4 \text{ metres}$, the width is $w = 6(4) - 16 = 8 \text{ metres}$, and the length is $l = 6(4) - 8 = 16 \text{ metres}$.

    7.  There is no solution provided for this question.

    8.  Let $x$ represent the side length, in centimetres, of the cut out squares. Therefore the length of the base is $20 - 2x$ and the width is $15 - 2x$ (as shown).

        ![20 cm by 15 cm rectangular sheet with squares cut from each corner to form an open top box net.](../../../assets/cemc/advanced-functions-and-pre-calculus/19aea7d4-solution8.png)

        The height, $h = x$, is positive so $x \gt 0$.\
        The length of the box's base, $l = 20 - 2x$, is positive so $x \lt 10$.\
        The width, $w = 15 - 2x$, is positive so $x \lt \frac{15}{2}$. Thus $0 \lt x \lt \frac{15}{2}, x \in \mathbb{R}$. Since the volume is $375$,

        $$
        \begin{align*} V(x) &= hlw \\ &= x(20 - 2x)(15 - 2x) \\ 375 &= x(20 - 2x)(15 - 2x) \\ &= (20x - 2x^2)(15 - 2x) \\ &= 4x^3 - 70x^2 + 300x \\ 0 &= 4x^3 - 70x^2 + 300x - 375 \\ \end{align*}
        $$

        Let $P(x) = 4x^3 - 70x^2 + 300x - 375$. Using the rational roots theorem to generate test values, while considering the restrictions on $x$, gives

        $$
        \{ \pm 1, \pm 3, \pm 5, \pm \frac{1}{2}, \pm \frac{3}{2}, \pm \frac{5}{2}, \pm \frac{15}{2}, \pm \frac{1}{4}, \pm \frac{3}{4}, \pm \frac{5}{4}, \pm \frac{15}{4}, \pm \frac{25}{4} \}
        $$

        as possible roots to the equation $P(x) = 0$.\
        Observe that $P\left( \frac{5}{2} \right) = 0$, so $\frac{5}{2}$ is a zero and $2x - 5$ is a factor. Factoring gives

        $$
        \begin{align*} 4x^3 - 70x^2 + 300x - 375 &= 0 \\ (2x - 5)(2x^2 - 30x + 75) &= 0 \end{align*}
        $$

        so $2x - 5 = 0$ and $x = \frac{5}{2}$, or $2x^2 - 30x + 75 = 0$ and $x = \dfrac{15 \pm 5\sqrt{3}}{2}$.

        Thus $x = \frac{5}{2}, \dfrac{15 \pm 5\sqrt{3}}{2}$ are the roots of $P(x) = 0$; applying the physical restriction $0 \lt x \lt \frac{15}{2}$, we see that there are two possible solutions,

        $$
        \begin{align*} x &= \frac{5}{2} = 2.5 \text{ cm} \\ x &= \dfrac{15 - 5\sqrt{3}}{2} \approx 3.17 \text{ cm} \end{align*}
        $$

        Therefore, a square of side length $2.5 \text{ cm}$ or $3.17 \text{ cm}$ must be cut from each corner to produce a box with a volume of $375 \text{ m}^2$.

    9.  There is no solution provided for this question.

    10. &nbsp;

        $$
        \begin{align*} x^2(x^2 + 6) &= 5x^3 - x + 1 \\ x^4 + 6x^2 &= 5x^3 - x + 1 \\ 0 &= -x^4 + 5x^3 - 6x^2 - x + 1 \\ &= x^4 - 5x^3 + 6x^2 + x - 1 \end{align*}
        $$

        Let $P(x) = x^4 - 5x^3 + 6x^2 + x - 1$. Using the rational roots theorem, we test if values $x \in \{ \pm 1 \}$ satisfy $P(x) = 0$. However, $P(\pm 1) \neq 0$, so there are no rational roots. $P(x)$ has no linear factors with integer or rational coefficients/terms.

        Determining the two quadratic factors, $(ax^2 + bx + c)$ and $(dx^2 + ex + f)$,

        $$
        \begin{align*} P(x) &= x^4 - 5x^3 + 6x^2 + x - 1 \\ &= (ax^2 + bx + c)(dx^2 + ex + f) \\ &= (ad)x^4 + (bd + ae)x^3 + (cd + af + be)x^2 + (bf + ce)x + cf \\ \end{align*}
        $$

        Let $a = d = 1$ and $c = 1, f = -1$. Then

        $$
        \begin{align*} (x^2 + bx + 1)(x^2 + ex - 1) &= x^4 - 5x^3 + 6x^2 + x - 1 \\ x^4 + (b + e)x^3 + (be)x^2 + (e - b)x - 1 &= x^4 - 5x^3 + 6x^2 + x - 1 \\ \end{align*}
        $$

        Equating coefficients,

        $$
        \begin{align*} b + e &= -5 \tag{1} \\ be &= 6 \tag{2} \\ e - b &= 1 \tag{3} \end{align*}
        $$

        Adding $(1)$ to $(3)$, $2e = -4$ and so $e = -2$.\
        Substituting $e=-2$ into $(1)$, $-2 + b = -5$ so $b = -3$.\
        Checking with $(2)$, $be = (-2)(-3) = 6$; thus

        $$
        P(x) = x^4 - 5x^3 + 6x^2 + x - 1 = (x^2 - 2x - 1)(x^2 - 3x + 1)
        $$

        Solving $P(x) = 0$,

        $$
        \begin{align*} x^2 - 2x - 1 &= 0 \\ x &= \frac{2 \pm \sqrt{8}}{2} \\ &= 1 \pm \sqrt{2} \end{align*}
        $$

        and

        $$
        \begin{align*} x^2 - 3x + 1 &= 0 \\ x &= \frac{3 \pm \sqrt{5}}{2} \end{align*}
        $$

        Therefore the solution to $x^2(x^2 + 6) = 5x^3 - x + 1, x \in \mathbb{R}$ is $x = 1 \pm \sqrt{2}, \dfrac{3 \pm \sqrt{5}}{2}$.

    11. There is no solution provided for this question.

    12. Let $r$ represent the root of order $2$. Then $3x^3 + 11x^2 + 8x + n = (x - r)(x - r)(ax + b), a, b \in \mathbb{R}$. Since $a$ will be the coefficient of the $x^3$ term, $a = 3$, and

        $$
        \begin{align*} 3x^3 + 11x^2 + 8x + n &= (x^2 - 2rx + r^2)(3x + b) \\ &= 3x^3 + bx^2 - 6rx^2 - 2brx + 3r^2x + br^2 \\ &= 3x^3 + (b - 6r)x^2 + (3r^2 - 2br)x + br^2 \end{align*}
        $$

        Equating coefficients,

        $$
        \begin{align} 11 &= b - 6r \\ 8 &= 3r^2 - 2br \\ r^2b &= n \end{align}
        $$

        From $(1)$, $b = 11 + 6r$. Substituting $(1)$ into $(2)$,

        $$
        \begin{align*} 8 &= 3r^2 - 2(11 + 6r)r \\ 0 &= -9r^2 - 22r - 8 \\ 0 &= 9r^2 + 22r + 8 \\ &= (9r + 4)(r + 2) \\ r &= -\frac{4}{9}, -2 \tag{4} \end{align*}
        $$

        Substituting $(1)$ into $(3)$,

        $$
        \begin{align*} n &= r^2b \\ &= r^2(11 + 6r) \\ &= 11r^2 + 6r^3 \tag{5} \end{align*}
        $$

        Substituting $(4)$ into $(5)$,

        $$
        \begin{align*} n &= 11\left( -\frac{4}{9} \right)^2 + 6\left( -\frac{4}{9} \right)^3 \\ &= \dfrac{176}{81} - \frac{384}{729} \\ &= \dfrac{1200}{729} \\ &= \dfrac{400}{243} \end{align*}
        $$

        and

        $$
        \begin{align*} n &= 11(-2)^2 + 6(-2)^3 \\ &= 44 - 48 \\ &= -4 \end{align*}
        $$

        Therefore the possible values for $n$ are $n = \dfrac{400}{243}, -4$.
