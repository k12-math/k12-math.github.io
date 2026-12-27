---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/42/139/assignments/1116"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Enrichment

## Exercises

1.  *This is Problem 14 from the 2018 [Fermat Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    The line with equation $y=x$ is translated $3$ units to the right and $2$ units down. What is the $y$-intercept of the resulting line?

2.  Given that the relationship between $x$ and $y$ is linear, determine the unknown value $c$.

    | $x$ | $y$ |
    | --- | --- |
    | $-3$ | $6$ |
    | $9$ | $12$ |
    | $a$ | $b$ |
    | $a+7$ | $b+c$ |

3.  *This is adapted from Problem 3 from the 2012 [Galois Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    The diagram shows one of the infinitely many lines that pass through the point $(2,6)$.

    ![A line with negative slope is drawn through the point (2, 6) such that it intersects the positive y-axis at point Q and the positive x-axis at point P. The origin is labelled O.](../../../assets/cemc/linear-relations-and-analytic-geometry/224ef7ec-Q3.svg)

    <!-- -->

    a.  A line through the point $(2,6)$ has slope $-3$. Determine the $x$- and $y$-intercepts of the line.
    b.  Another line through the point $(2,6)$ has slope $m$. Determine the $x$- and $y$-intercepts of this line in terms of $m$.
    c.  A line through the point $(2,6)$ has slope $m=-\dfrac{1}{2}$, and crosses the positive $x$-axis at $P$ and the positive $y$-axis at $Q$, as shown. Determine the sum of the legs of the right $\triangle POQ$.

??? success "Answers"

    1.  The resulting line has a $y$-intercept of $-5$.

    2.  $c=3.5$

    3.  <!-- -->

        a.  The line has $x$-intercept $4$.

            The line has $y$-intercept $12$.

        b.  The line has $x$-intercept $2-\dfrac{6}{m}$, where $m\ne0$.

            The line has $y$-intercept $6-2m$.

        c.  The legs of the right $\triangle POQ$ sum to $21$.

??? success "Solutions"

    1.  The line with equation $y=x$ has a slope $1$ and passes through $(0,0)$.

        When this line is translated, its slope does not change.

        When this line is translated $3$ units to the right and $2$ units down, every point on the line is translated $3$ units to the right and $2$ units down. Thus the point $(0,0)$ moves to $(3,-2)$.

        Therefore, the new line has a slope $1$ and passes through $(3,-2)$.

        We can determine the $y$-intercept of this line by substituting $m=1$, $x=3$, and $y=-2$ into the equation $y=mx+b$ and solve for $b$.

        $\begin{aligned} y&=mx+b\\ -2&=1(3)+b\\ -5&=b \end{aligned}$

        Therefore, the resulting line has a $y$-intercept of $-5$.

    2.  Using the two complete points given in the table of values, $(-3,6)$ and $(9,12)$, we can calculate the slope of the linear relation.

        $$
        \begin{align*} m&=\dfrac{\text{rise}}{\text{run}}\\ m&=\dfrac{12-6}{9-(-3)}\\ m&=\dfrac{6}{12}\\ m&=\dfrac{1}{2} \end{align*}
        $$

        Because the relationship is linear, we know that the slope of the line will be constant. Therefore, the slope of this line will always be $\dfrac{1}{2}$ regardless of which two points we use for the calculation.

        If we use the two points, $(a,b)$ and $(a+7,b+c)$ to calculate the slope, the result must be $\dfrac{1}{2}$.

        $$
        \begin{align*} m&=\dfrac{\text{rise}}{\text{run}}\\ \dfrac{1}{2}&=\dfrac{b+c-b}{a+7-a}\\ \dfrac{1}{2}&=\dfrac{c}{7}\\ c&=3.5 \end{align*}
        $$

        Therefore, the value of $c$ is $3.5$.

    3.  <!-- -->

        a.  The slope of the line is $m=-3$; thus its equation is $y=-3x+b$ with $y$-intercept $b$.

            Since the line passes through the point $(2,6)$, then $x=2$ and $y=6$ satisfy the equation of the line.

            Substituting $x=2$ and $y=6$ into the equation of the line, we get $6=-3(2)+b$ and so $b=12$.

            The equation of the line is $y=-3x+12$ and the line has $y$-intercept $12$.

            To find the $x$-intercept, we let $y=0$ and solve for $x$.

            Thus, $0=-3x+12$, or $3x=12$, and so the line has $x$-intercept $4$.

        b.  The slope of the line is $m$; thus its equation is $y=mx+b$ with $y$-intercept $b$.

            Since the line passes through the point $(2,6)$, then $x=2$ and $y=6$ satisfy the equation of the line.

            Substituting $x=2$ and $y=6$ into the equation of the line, we get $6=m(2)+b$ and so $b=6-2m$.

            The equation of the line is $y=mx+(6-2m)$ and the line has $y$-intercept $6-2m$.

            To find the $x$-intercept, we let $y=0$ and solve for $x$.

            Thus, $0=mx+(6-2m)$, or $mx=2m-6$ or $x=\dfrac{2m-6}{m}$, and so the line has $x$-intercept $2-\dfrac{6}{m}$.

            (We require $m\ne0$, as it is in the denominator.)

        c.  We know from part b. that the line through the point $(2,6)$with slope $m$ has $x$-intercept $2-\dfrac{6}{m}$ and $y$-intercept $6-2m$, where $m\ne0$.

            Since $P$ is the $x$-intercept of this line, $OP$ has length $2-\dfrac{6}{m}$, and we can substitute $m=-\dfrac{1}{2}$ to calculate the length as follows:

            $$
            \begin{align*} OP&=2-\dfrac{6}{m}\\ OP&=2-\dfrac{6}{\left(-\dfrac{1}{2}\right)}\\ OP&=2-(-12)\\ OP&=14 \end{align*}
            $$

            Since $Q$ is the $y$-intercept of this line, $OQ$ has length $6-2m$. Substituting $m=-\dfrac{1}{2}$ into $6-2m$, we get $6-2\left(-\dfrac{1}{2}\right)=6+1=7$.

            Therefore, the legs of the right $\triangle POQ$ sum to $14+7=21$.
