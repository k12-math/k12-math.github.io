---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/44/152/assignments/1189"
course: "Introduction to Functions"
---

# Enrichment

## Exercises

1.  In this exercise, you will be graphing piecewise functions. A piecewise function is a function defined by several subfunctions, each of which apply on a certain interval within the domain of the function.

    For example, here is a graph of the piecewise function $f(x)$.

    $f(x)=\left\{ \begin{array} {ll}2x+6 & \textrm{if } x \lt -2 \\ x^2 & \textrm{if } -2 \le x \le 2 \\ 2x-2 & \textrm{if } x \gt 2 \end{array} \right.$

    ![](../../../assets/cemc/introduction-to-functions/e2913c9a-Q1E.svg)

    !!! info ""

        **Recall:**

        A closed dot means that the point is part of the curve $f(x)$.

        An open dot means that the point is **not** part of the curve $f(x)$.

    <!-- -->

    a.  Graph $y=\dfrac1x$, for $x \le -1$.

    b.  Graph $y=4-x$ for $-1 \lt x \le 4$.

    c.  Graph $y=2\sqrt{x-3}$ for $x \gt 4$.

    d.  Use your results from a), b), and c) to draw the graph of the function

        $f(x)=\left\{ \begin{array} {ll}\dfrac1x & \textrm{if } x \le -1 \\ 4-x & \textrm{if } -1 \lt x \le 4 \\ 2 \sqrt{x-3} & \textrm{if } x \gt 4 \end{array} \right.$

    e.  Given the function $f(x)$ as described in part d), draw the graphs of

        <!-- -->

        i.  $y=-2f(x)$
        ii. $y=f(x+3)-5$

2.  *This is Problem 8a from the 2005 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    A function is defined by

    $f(x)=\left\{ \begin{array}{ll}4 & \textrm{if } x \lt -4 \\ -x & \textrm{if } -4 \le x \le 5 \\ -5 & \textrm{if } x \gt 5 \end{array} \right.$

    Sketch the graph of $g(x)=\sqrt{25-[f(x)]^2}$.

3.  *This is Problem 7b from the 1999 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Part of the graph for $y=f(x)$ is shown for $0 \le x \lt 2$.

    ![y = f of x is a line segment connecting (0, 0) and (2, 4) where the point (2, 4) is an open dot.](../../../assets/cemc/introduction-to-functions/abf35bb6-Q3-1.svg)

    If $f(x+2)=\dfrac12f(x)$ for all real values of $x$, draw the graph for the intervals $-2 \le x \lt 0$ and $2 \le x \lt 6$.

4.  &nbsp;

    !!! info ""

        For some functions, applying a reflection in the $x$-axis produces the same result as applying a reflection in the $y$-axis. Functions which have this property are known as **odd** functions.

    <!-- -->

    a.  How do we use function notation to show that these two reflections are equivalent?
    b.  What point lies on all odd **linear** functions?
    c.  Can a quadratic function be odd? Justify your answer.
    d.  Certain cubic functions (of the form $f(x)=ax^3+bx^2+cx+d$, where $a \ne 0$) are odd. Determine which of these cubic functions are odd (i.e., what form will the equation of an odd cubic function take?). What point must lie on all of these functions?
    e.  Show that, for any odd function, $f(0)=0$ , if the value $f(0)$ exists. (That is, show that if $x=0$ is part of the odd function's domain, we must have $f(0)=0$. )
    f.  It is not true that every function that has $f(0)=0$ must be odd. Identify a function that has $f(0)=0$, but **is not** odd.

??? success "Answers"

    1.  <!-- -->

        a.  ![y = 1 over x only shown for values less than x = negative 1. Points (negative 1, negative 1) and (negative 2, negative 0.5) are noted.](../../../assets/cemc/introduction-to-functions/4a9f9394-Q1a-3.svg)

        b.  ![](../../../assets/cemc/introduction-to-functions/001a6d62-Q1b-2.svg)

        c.  ![y = 2 times the square root of quantity x minus 3 shown for x greater than 4 with unfilled point at (4, 2) and filled points at (7, 4) and (12, 6).](../../../assets/cemc/introduction-to-functions/14f18a35-Q1c-3.svg)

        d.  $f(x)=\left\{ \begin{array} {ll}\dfrac1x & \textrm{if } x \le -1 \\ 4-x & \textrm{if } -1 \lt x \le 4 \\ 2 \sqrt{x-3} & \textrm{if } x \gt 4 \end{array} \right.$

            ![The graph of f of x has notable filled points (negative 1, negative 1) and (4, 0) and unfilled points (negative 1, 5) and (4, 2).](../../../assets/cemc/introduction-to-functions/f0c37d02-Q1d.svg)

        e.  <!-- -->

            i.  ![y = negative 2 f of x has notable filled points (negative 1, 2) and (4, 0) and unfilled points (negative 10, negative 1) and (4, negative 4). See adjacent note for full equation.](../../../assets/cemc/introduction-to-functions/378d8291-Q1ei.svg)

                Note: the function in the graph can be represented algebraically as

                $-2f(x)=\left\{ \begin{array} {ll}-\dfrac2x & \textrm{if } x \le -1 \\ 2x-8 & \textrm{if } -1 \lt x \le 4 \\ -4 \sqrt{x-3} & \textrm{if } x \gt 4 \end{array} \right.$

            ii. ![y = f of quantity x plus 3 all subtract 5 has notable filled points (negative 4, negative 6) and (1, negative 5) and unfilled points (negative 4, 0) and (1, negative 3). See adjacent note for full equation.](../../../assets/cemc/introduction-to-functions/17bd9629-Q1eii.svg)

                Note: the function in the graph can be represented algebraically as

                $f(x+3)-5=\left\{ \begin{array} {ll}\dfrac1{x+3}-5 & \textrm{if } x \le -4 \\ -x-4 & \textrm{if } -4 \lt x \le 1 \\ 2 \sqrt{x}-5 & \textrm{if } x \gt 1 \end{array} \right.$

    2.  ![The graph of y = g of x with solid dots at (negative 4, 3) and (5, 0). See adjacent note for full equation.](../../../assets/cemc/introduction-to-functions/621f9b3d-Q2-2.svg)

        Note: the function in the graph can be represented algebraically as

        $g(x)=\left\{ \begin{array} {ll}3 & \textrm{if } x \lt -4 \\ \sqrt{25-x^2} & \textrm{if } -4 \le x \le 5 \\ 0 & \textrm{if } x \gt 5 \end{array} \right.$

    3.  ![A series of disconnected line segments. See adjacent note for full equation. Note that points (0, 8), (2, 4), (4, 2), and (6, 0) are unfilled points while points (negative 2, 0), (0, 0), (2, 0), and (4, 0) are filled points.](../../../assets/cemc/introduction-to-functions/440d1cb6-Q3-3.svg)

        Note: the function in the graph can be represented algebraically as

        $f(x)=\left\{ \begin{array} {ll}4x+8 & \textrm{if } -2 \le x \lt 0 \\2x & \textrm{if } 0 \le x \lt 2 \\ x-2 & \textrm{if } 2 \le x \lt 4 \\ 0.5x-2 & \textrm{if } 4 \le x \lt 6 \end{array} \right.$

    4.  <!-- -->

        a.  $f(-x)=-f(x)$

        b.  $(0, 0)$

        c.  A quadratic function **cannot** be odd. See solutions for justification.

        d.  To be odd, a cubic function must be of the form $f(x)=ax^3+cx$, where $a \ne 0$. The point $(0, 0)$ lies on all such functions.

        e.  See solutions for justification.

        f.  Answers will vary. Some possible answers are:

            <!-- -->

            -   $f(x)=x^2-2x$ (or any quadratic function of the form $f(x)=ax^2+bx$ with $a \ne 0$)
            -   $f(x)=x^3+x^2+x$ (or any cubic function of the form $f(x)=ax^3+bx^2+cx$ where $a \ne 0$ and $b \ne 0$)

            See solutions for other possible answers.

??? success "Solutions"

    1.  <!-- -->

        a.  Start with the graph of $y=\dfrac1x$.

            ![The function y = 1 over x with marked points at x = negative 2, negative 1, negative 0.5, 0.5, 1, and 2. Asymptotes are drawn on the axes.](../../../assets/cemc/introduction-to-functions/97a8c40b-Q1a-1.svg)

            The required graph consists of the portion of this curve with $x$-coordinates of $-1$ or less.

            Here is the graph of $y=\dfrac1x$, for $x \le -1$.

            ![The function y = 1 over x with marked points at x = negative 2, negative 1, negative 0.5, 0.5, 1, and 2. Asymptotes are drawn on the axes.](../../../assets/cemc/introduction-to-functions/3ed008fe-Q1a-2.svg)

        b.  Start with the graph of $y=4-x$. It is a line with slope $-1$ and $y$-intercept $4$.

            ![The line passes through (0, 4) and (4, 0).](../../../assets/cemc/introduction-to-functions/abb1f123-Q1b-1.svg)

            The required graph is the part of this line with $x$-coordinates greater than $-1$ and less than or equal to $4$.

            Here is the graph of $y=4-x$, for $-1 \lt x \le 4$.

            ![There is an open dot at (negative 1, 5) and a closed dot at (4, 0).](../../../assets/cemc/introduction-to-functions/001a6d62-Q1b-2.svg)

        c.  Start with the graph of $y=2\sqrt{x-3}$.

            This graph is obtained by transforming $y=\sqrt x$ with a vertical stretch by a factor of $2$ and a translation $3$ units right.

            Here are some key points on the graph:

            | Point on $y=\sqrt x$ | Point on $y=2\sqrt x$ | Point on $y=2\sqrt{x-3}$ |
            | --- | --- | --- |
            | $(0, 0)$ | $(0, 0)$ | $(3, 0)$ |
            | $(1, 1)$ | $(1, 2)$ | $(4, 2)$ |
            | $(4, 2)$ | $(4, 4)$ | $(7, 4)$ |
            | $(9, 3)$ | $(9, 6)$ | $(12, 6)$ |

            ![y = 4 times the square root of quantity x minus 3 has points marked at x = 3, 4, 7, and 12.](../../../assets/cemc/introduction-to-functions/acbe3978-Q1c-1.svg)

            The required graph is the part of this curve with $x$-coordinates greater than $4$.

            Here is the graph of $y=2\sqrt{x-3}$ for $x \gt 4$.

            ![The function has an open dot at (4, 2).](../../../assets/cemc/introduction-to-functions/b55bd041-Q1c-2.svg)

        d.  $f(x)=\left\{ \begin{array} {ll}\dfrac1x & \textrm{if } x \le -1 \\ 4-x & \textrm{if } -1 \lt x \le 4 \\ 2 \sqrt{x-3} & \textrm{if } x \gt 4 \end{array} \right.$\
            The graph of $f(x)$ consists of three parts — each of the graphs we sketched in parts a), b), and c). Assemble these three graphs to produce the graph of $f(x)$.

            ![](../../../assets/cemc/introduction-to-functions/f0c37d02-Q1d.svg)

        e.  <!-- -->

            i.  The graph of $y=-2f(x)$ can be obtained by applying a reflection in the $x$-axis and a vertical stretch by a factor of $2$ to $f(x)$. Each point will be on the opposite side of the $x$-axis and twice as far from the $x$-axis.

                ![y = negative 2 f of x is plotted. Notable points include filled points (negative 1, 2) and (4, 0) and unfilled points (negative 1, 10) and (4, negative 4).](../../../assets/cemc/introduction-to-functions/378d8291-Q1ei.svg)

            ii. The graph of $y=f(x+3)-5$ can be obtained by applying translations left $3$ units and down $5$ units to $f(x)$.

                ![y = f of quantity x plus 3 all subtract 5 has notable filled points (negative 4, negative 6) and (1, negative 5) and unfilled points (negative 4, 0) and (1, negative 3).](../../../assets/cemc/introduction-to-functions/17bd9629-Q1eii.svg)

    2.  We look at the three pieces separately.

        If $x \lt -4$, $f(x)=4$. So,

        $\begin{aligned}g(x)&=\sqrt{25-[f(x)]^2}\\ &= \sqrt{25-4^2} \\ &= \sqrt 9 \\ &= 3\end{aligned}$

        So $g(x)$ is the horizontal line $y=3$ when $x \lt -4$.

        If $x \gt 5$, $f(x)=-5$. So,

        $\begin{aligned} g(x)&=\sqrt{25-[f(x)]^2}\\ &= \sqrt{25-(-5)^2} \\ &= \sqrt 0 \\ &= 0 \end{aligned}$

        So $g(x)$ is the horizontal line $y=0$ when $x \gt 5$.

        So far, our graph looks like this:

        ![There are open circles at (negative 4, 3) and (5, 0).](../../../assets/cemc/introduction-to-functions/a8980abe-Q2-1.svg)

        If $-4 \le x \le 5$, $f(x)=-x$, so

        $\begin{aligned} g(x)&=\sqrt{25-[f(x)]^2}\\ &= \sqrt{25-(-x)^2} \\ &= \sqrt{25-x^2} \end{aligned}$

        What is this shape?

        If $y=g(x)$, we have $y=\sqrt{25-x^2}$ or $y^2=25-x^2$ or $x^2+y^2=25$.

        Therefore, this shape is a section of the upper half (since $y$ is a positive square root) of the circle $x^2+y^2=25$, i.e., the circle with centre $(0, 0)$ and radius $5$.

        Let's determine the endpoints of this section.

        <!-- -->

        -   When $x=-4$, we have $g(-4)=\sqrt{25-(-4)^2}=3$.
        -   When $x=5$, we have $g(5)=\sqrt{25-(5)^2}=0$.

        The section of the circle connects up with the other two sections of our graph already in place.

        Thus, our final graph is:

        ![The graph of y = g of x with solid dots at (negative 4, 3) and (5, 0).](../../../assets/cemc/introduction-to-functions/621f9b3d-Q2-2.svg)

    3.  From the graph, we can see that $f(0)=0$ and $f(1)=2$. This will help us determine other values of the function.

        **![y = f of x is a line segment from (0, 0) to (2, 4) with the point (2, 4) being an open dot.](../../../assets/cemc/introduction-to-functions/abf35bb6-Q3-1.svg)**

        If $f(x+2)=\dfrac12f(x)$,

        <!-- -->

        -   $f(0+2)=\dfrac12f(0)$, or $f(2)=\dfrac12f(0)$. So, $f(2)=0$.
        -   $f(1+2)=\dfrac12f(1)$, or $f(3)=\dfrac12f(1)$. So $f(3)=1$.
        -   $f(2+2)= \dfrac 12 f(2)$ or $f(4)=\dfrac12f(2)$. So $f(4)=0$.
        -   $f(3+2)=\dfrac12f(3)$ or $f(5)=\dfrac12f(3)$. So $f(5)=\dfrac12$.

        Since the original segment of the graph is linear, the other segments of the graph will also be linear under this transformation. We can use this information and the four points calculated above to complete the section of the graph for $2 \le x \lt 6$.

        **![We add line segments from (2, 0) to (4, 2) and from (4, 0) to (6, 1) where (2, 4) and (6, 1) are open dots.](../../../assets/cemc/introduction-to-functions/9203b1d5-Q3-2.svg)**

        We can also use $f(x+2)=\dfrac12f(x)$ to determine points on the graph for $-2 \le x \lt 0$.

        <!-- -->

        -   $f(-2+2)=\dfrac12f(-2)$ or $f(0)=\dfrac12 f(-2)$. So $f(-2)=2f(0)$ and $f(-2)=0$.
        -   $f(-1+2)=\dfrac12f(-1)$ or $f(1)=\dfrac12f(-1)$. So $f(-1)=2f(1)$ and $f(-1)= 8$.

        Use these points to complete the final section of the graph.

        **![We add the line segment (negative 2, 0) to (0, 8) where (0, 8) is an open dot.](../../../assets/cemc/introduction-to-functions/440d1cb6-Q3-3.svg)**

    4.  <!-- -->

        a.  In function notation, a reflection in the $x$-axis is indicated by $-f(x)$. A reflection in the $y$-axis is indicated by $f(-x)$.

            So to show that both of these reflections are equivalent, we need to show that $f(-x)=-f(x)$.

        b.  A linear function will be of the form $f(x)=ax+b$.

            <!-- -->

            -   $f(-x)=a(-x)+b = -ax+b$ and
            -   $-f(x)=-(ax+b)=-ax-b$

            If the function is odd, $f(-x)=-f(x)$ and so $-ax+b=-ax-b$.

            Comparing $x$ coefficients, we have that $-a=-a$ (which is satisfied by any value of $a$).

            Comparing constants, we have that $b=-b$.

            If $b=-b$, $2b=0$ and so $b=0$.

            Thus, in order to be odd, a linear function must take the form $y=ax$. All such linear functions have a $y$-intercept of $0$.

            Therefore, all linear functions that are odd pass through the point $(0, 0)$.

        c.  A quadratic function is of the form $f(x)=ax^2+bx+c$, where $a \ne 0$.

            <!-- -->

            -   $f(-x)=a(-x)^2+b(-x)+c=ax^2-bx+c$ and
            -   $-f(x)=-(ax^2+bx+c)=-ax^2-bx-c$

            If the function is odd, $f(-x)=-f(x)$ and so $ax^2-bx+c=-ax^2-bx-c$.

            Matching the coefficients on $x^2$, we have that $a=-a$. However, this can only occur if $a=0$.

            But if $a=0$, the function is not quadratic. So for a quadratic function, it is not possible to have $f(-x)=-f(x)$.

            Therefore, a quadratic function cannot be odd.

        d.  For $f(x)=ax^3+bx^2+cx+d$, where $a \ne 0$,

            <!-- -->

            -   $f(-x)=a(-x)^3+b(-x)^2+c(-x)+d = -ax^3+bx^2-cx+d$ and
            -   $-f(x)=-(ax^3+bx^2+cx+d)=-ax^3-bx^2-cx-d$

            If $f(x)$ is odd, then $-ax^3+bx^2-cx+d = -ax^3-bx^2-cx-d$.

            <!-- -->

            -   Comparing $x^3$ coefficients, we have that $-a=-a$, which is satisfied by any value of $a$.
            -   Comparing $x^2$ coefficients, we have that $b=-b$, and so $b=0$.
            -   Comparing $x$ coefficients, we have that $-c=-c$, which is satisfied by any value of $c$.
            -   Comparing constants, we have that $d=-d$, and so $d=0$.

            Thus, to be odd, $f(x)$ must be of the form $f(x)=ax^3+cx$, where $a \ne 0$.

            For any value of $a$ and $c$, we have $f(0)=a(0)^3+c(0)=0$.

            Thus, the point $(0, 0)$ must lie on all odd cubic functions.

        e.  If a function is odd, $f(-x)=-f(x)$.

            This means that, if $f(0)$ exists, $f(-0)=-f(0)$. But $-0=0$, so we have that $f(0)=-f(0)$.

            It follows that $2f(0)=0$ and so $f(0)=0$.

            Therefore, for any odd function, $f(0)=0$ (if the value $f(0)$ exists).

            (Note: $f(x)=\dfrac1x$ is an example of an odd function that does not have $f(0)=0$, because in this case $f(0)$ does not exist.)

        f.  We saw earlier that no quadratic function can be odd. However, many quadratic functions have $f(0)=0$.

            One example is $f(x)=x^2-2x$. This function has $f(0)=0$ and yet is not odd.

            In fact, any quadratic function of the form $f(x)=ax^2+bx$ with $a \ne 0$ will have $f(0)=0$ and will not be odd.

            Another possibility is a cubic function that does not have the form $f(x)=ax^3+cx$ (since in part c) we found that in order to be odd, a cubic function must be of this form).

            For example, $f(x)=x^3+x^2+x$ has $f(0)=0$ and yet is not odd.

            In fact, any cubic function of the form $f(x)=ax^3+bx^2+cx$ where $a \ne 0$ and $b \ne 0$ will have $f(0)=0$ and will not be odd.

            (These are not the only types of functions that work - the square root function $f(x)=\sqrt x$, the exponential function $f(x)=2^x-1$ and the trigonometric function $f(x)=\cos (x^\circ)-1$ all have $f(0)=0$ and are not odd, among many other examples.)
