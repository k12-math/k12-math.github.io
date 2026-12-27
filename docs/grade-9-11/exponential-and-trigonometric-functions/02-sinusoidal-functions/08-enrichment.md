---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/47/165/assignments/1270"
course: "Exponential and Trigonometric Functions"
---

# Enrichment

## Exercises

1.  *This is Problem 7a of the 1998 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The function $f\left(x\right)$ has period $4$. The graph of one period of $y=f\left(x\right)$ is shown in the diagram. Sketch the graph of $y=\dfrac12\left[f\left(x-1\right)+f\left(x+3\right)\right]$, for $-2\le x\le2$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/ae03137d-Q1-1.svg)

2.  *This is adapted from Exercise 14 on page 71 of "Problems and How to Solve Them: Volume 2" by the CEMC, 1997.*

    For $0\le x\le90$, sketch the graphs of $y=\cos\left(4x^\circ\right)$ and $y=\sin\left(3x^\circ\right)$ on the same set of axes. How many solutions does the equation $\cos\left(4x^\circ\right)=\sin\left(3x^\circ\right)$ have for $0\le x\le90$?

3.  In the domain $\left\{x\in\mathbb{R}\mid-360\le x\le 360\right\}$, for what values of $x$ is $\cos\left(x^\circ\right)\gt\sin\left(x^\circ\right)$?

4.  *This is adapted from Exercise 19 on page 72 of "Problems and How to Solve Them: Volume 2", CEMC, 1997.*

    Prove there are no real values of $x$ such that $2\sin\left(x^\circ\right)=x^2-400x+40~002$.

5.  *This is Exercise 15 on page 71 of "Problems and How to Solve Them: Volume 2" by the CEMC, 1997.*

    The graph of the equation $y=a\sin\left(bx^\circ\right)$ is shown in the diagram, and the point $\left(135,-2\right)$ is the minimum point indicated. The line $y=1$ intersects the graph at point $D$.

    What are the coordinates of $D$?

    ![Point D intersects y = 1 and the curve y = a times the sine of quantity bx degrees between x = 0 and x = 45 in Quadrant 1.](../../../assets/cemc/exponential-and-trigonometric-functions/a225607b-Q5.svg)

6.  <!-- -->

    a.  Solve $2\cos\left(3x^\circ\right)+1=0$ for $0\le x\le360$.

    b.  Graph $y=\lvert2\cos\left(3x^\circ\right)+1\rvert$ for $0\le x\le360$.

        !!! info ""

            Recall

            The **absolute value** of a number is the number's distance from $0$ along the real number line; it is the number with the sign ignored.

            For example, $\lvert3\rvert=3;\quad\lvert-1.4\rvert=1.4$

??? success "Answers"

    1.  ![The original function connects points (negative 2, 0), (negative 1, negative 2), (1, 2), and (2, 0). The new function connects points (negative 2, 0), (0, negative 2), and (2, 2).](../../../assets/cemc/exponential-and-trigonometric-functions/619b41c6-Q1-2.svg)

    2.  $2$ solutions

    3.  $-360\le x\lt315$, $-135\lt x\lt 45$, $225\lt x\le360$

    4.  See solutions for details.

    5.  $D\left(15,1\right)$

    6.  <!-- -->

        a.  $x=40,~80,~160,~200,~280,~320$
        b.  ![The function y = 2 cos quantity 3 x degrees all plus 1 and the absolute value of that function. Both functions have x-intercepts at x= 40, 80, 160, 200, 280, and 320.](../../../assets/cemc/exponential-and-trigonometric-functions/54a1a11e-Q6b-2.svg)

??? success "Solutions"

    1.  **Approach 1: Table of Values**

        From the graph, we can determine the table of values for $y=f\left(x\right)$. Notice that the key points of the graph all occur when $x$ is an integer. Since we are asked to sketch the graph of $y=\dfrac12\left[f\left(x-1\right)+f\left(x+3\right)\right]$ for $-2\le x\le2$, we will need the $f\left(x\right)$ values for $-3\le x\le5$.

        | $x$ | $f\left(x\right)$ |
        | --- | --- |
        | $-3$ | $2$ |
        | $-2$ | $0$ |
        | $-1$ | $-2$ |
        | $0$ | $0$ |
        | $1$ | $2$ |
        | $2$ | $0$ |
        | $3$ | $-2$ |
        | $4$ | $0$ |
        | $5$ | $2$ |

        Now we can make a table of values for $y=\dfrac12\left[f\left(x-1\right)+f\left(x+3\right)\right]$ for $-2\le x\le2$.

        | $x$ | $y=\dfrac12\left[f\left(x-1\right)+f\left(x+3\right)\right]$ |
        | --- | --- |
        | $-2$ | $\dfrac12\left[f\left(-3\right)+f\left(1\right)\right]=\dfrac12\left[2+2\right]=2$ |
        | $-1$ | $\dfrac12\left[f\left(-2\right)+f\left(2\right)\right]=\dfrac12\left[0+0\right]=0$ |
        | $0$ | $\dfrac12\left[f\left(-1\right)+f\left(3\right)\right]=\dfrac12\left[-2+\left(-2\right)\right]=-2$ |
        | $1$ | $\dfrac12\left[f\left(0\right)+f\left(4\right)\right]=\dfrac12\left[0+0\right]=0$ |
        | $2$ | $\dfrac12\left[f\left(1\right)+f\left(5\right)\right]=\dfrac12\left[2+2\right]=2$ |

        Now plot the points and join them with straight line segments.

        ![The original function connects points (negative 2, 0), (negative 1, negative 2), (1, 2), and (2, 0). The transformed function connects points (negative 2, 2), (0, negative 2), and (2, 2).](../../../assets/cemc/exponential-and-trigonometric-functions/619b41c6-Q1-2.svg)

        **Approach 2: Properties of Periodic Functions**

        Since the period of $f\left(x\right)$ is $4$, $f\left(x+3\right) = f\left(x+3-4\right)=f\left(x-1\right)$.

        Therefore, $y=\dfrac12\left[f\left(x-1\right)+f\left(x+3\right)\right]=\dfrac12\left[f\left(x-1\right)+f\left(x-1\right)\right]=f\left(x-1\right)$.

        The required graph is that of $y=f\left(x-1\right)$, which is the original function translated $1$ unit to the right.

        ![The original function connects points (negative 2, 0), (negative 1, negative 2), (1, 2), and (2, 0). The transformed function connects points (negative 2, 2), (0, negative 2), and (2, 2).](../../../assets/cemc/exponential-and-trigonometric-functions/619b41c6-Q1-2.svg)

    2.  Graphing the functions $y=\cos\left(4x^\circ\right)$ and $y=\sin\left(3x^\circ\right)$, we can see that they intersect at two points in the domain $0\le x\le90$.

        ![The two functions intersect somewhere between x = 10 and 20 (above the x-axis) and between x = 60 and 70 (below the x-axis).](../../../assets/cemc/exponential-and-trigonometric-functions/c7c6334a-Q4.svg)

        Therefore, the equation $\cos\left(4x^\circ\right)=\sin\left(3x^\circ\right)$ has two solutions.

    3.  Graphing $y=\cos\left(x^\circ\right)$ and $y=\sin\left(x^\circ\right)$ on the same axes, we can see that there are $4$ values of $x$ where $\cos\left(x^\circ\right)=\sin\left(x^\circ\right)$.

        ![The functions intersect at x = negative 315, negative 135, 45, and 225.](../../../assets/cemc/exponential-and-trigonometric-functions/f6741f64-Q2-1.svg)

        Since $\cos\left(45^\circ\right)=\sin\left(45^\circ\right)$, these $x$-values occur when the related acute angle is $45^\circ$ and the cosine and sine ratios have the same sign, in Quadrants I and IV. So the points of intersection of $y=\cos\left(x^\circ\right)$ and $y=\sin\left(x^\circ\right)$ occur when $x=-315,-135,~45,~225$.

        Therefore, referring to the graph, on the given domain, $\cos\left(x^\circ\right)\gt\sin\left(x^\circ\right)$ occurs on the intervals $-360\le x\lt-315$, $-135\lt x\lt45$, and $225\lt x\le360$.

        ![The four intervals are highlighted on the graph.](../../../assets/cemc/exponential-and-trigonometric-functions/6dd77684-Q2-2.svg)

    4.  Consider the function $y=x^2-400x+40~002$ in vertex form,

        $$
        \begin{align*} y&=x^2-400x+40~002\\&=x^2-400x+40~000+2\\&=\left(x-200\right)^2+2\end{align*}
        $$

        The parabola $y=x^2-400x+40~002$ has a minimum value of $2$ only when $x=200$.

        The function $y=2\sin\left(x^\circ\right)$ has a maximum value of $2$, which occurs when $x\in\left\{...,-270,~90,~450,...\right\}$.

        Since $x=200$ is not in the set $x\in\left\{...,-270,~90,~450,...\right\}$, then $2\sin\left(200^\circ\right)\lt2$ and there are no real values of $x$ such that $2\sin\left(x^\circ\right)=x^2-400x+40~002$.

    5.  The given graph of the sine function has an amplitude of $2$, a period of $180^\circ$, and no reflections or phase shifts, so its equation is $y=2\sin\left(2x^\circ\right)$.

        Since $D$ is the closest point of intersection to the right of the $y$-axis, the $x$-coordinate of $D$ must be between $0$ and $45$.

        Since $0\lt x\lt45$ then $0\lt 2x\lt 90$ so when $y=1$,

        $$
        \begin{align*} 2\sin\left(2x^\circ\right)&=1\\ \sin\left(2x^\circ\right)&=\dfrac12\\ 2x^\circ&=30^\circ &\text{since }\sin\left(30^\circ\right)=\dfrac12\\ x^\circ&=15^\circ \end{align*}
        $$

        Therefore, the coordinates of $D$ are $\left(15, 1\right)$.

    6.  <!-- -->

        a.  First, determine the value of $\cos\left(3x^\circ\right)$.

            $$
            \begin{align*} 2\cos\left(3x^\circ\right)+1&=0\\ 2\cos\left(3x^\circ\right)&=-1\\ \cos\left(3x^\circ\right)&=-\dfrac12 \end{align*}
            $$

            The cosine ratio is negative, so the terminal arm of the angle $3x^\circ$ could be in Quadrant II or Quadrant III. Since $\cos\left(60^\circ\right)=\dfrac12$, the related acute angle is $60^\circ$. The domain is $0\le x\le360$ so $0\le 3x\le1080$.

            <!-- -->

            -   In Quadrant II, $3x^\circ=120^\circ$ or $3x^\circ=120^\circ+360^\circ=480^\circ$ or\
                $3x^\circ=120^\circ+2\left(360^\circ\right)=840^\circ$. So $x=40$ or $x=160$ or $x=280$.
            -   In Quadrant III, $3x^\circ=240^\circ$ or $3x^\circ=240^\circ+360^\circ=600^\circ$ or $3x^\circ=240^\circ+2\left(360^\circ\right)=960^\circ$. So $x=80$ or $x=200$ or $x=320$.

            Therefore, $x=40,~80,~160,~200,~280,~320$.

        b.  First, we will graph the function $y=2\cos\left(3x^\circ\right)+1$, $0\le x\le360$, which has an amplitude of $2$, a period of $120^\circ$, and an axis of $y=1$. From part a), we know this function has $x$-intercepts at $x=40,~80,~160,~200,~280,~320$.

            ![A plot of y = 2 cos 3x degrees all plus 1.](../../../assets/cemc/exponential-and-trigonometric-functions/d87e5d03-Q6b-1.svg)

            The absolute value operation in $y=\lvert2\cos\left(3x^\circ\right)+1\rvert$ transforms only the points of $y=2\cos\left(3x^\circ\right)+1$ that have a negative $y$-value into points with a positive $y$-value, or reflects them in the $x$-axis. The resulting graph is shown.

            ![](../../../assets/cemc/exponential-and-trigonometric-functions/54a1a11e-Q6b-2.svg)
