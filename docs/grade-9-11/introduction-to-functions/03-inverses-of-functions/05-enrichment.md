---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/44/153/assignments/1193"
course: "Introduction to Functions"
---

# Enrichment

## Exercises

1.  *This is adapted from Problem 4b of the 2002 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Given $f(x)=2x$,

    <!-- -->

    a.  State the coordinates of the points on the graph of $y=f^{-1}(x)$ where $f^{-1}(x)=\dfrac1{f(x)}$.
    b.  Determine the numerical value of $f^{-1}\left(\dfrac1{f\left(\frac12\right)}\right)$.

2.  Given $f(x)=\sin(x^\circ)$,

    <!-- -->

    a.  Use the graph to explain why the inverse of $f(x)$ is not a function.
    b.  State two different restricted domains for $f(x)$ that consist of one complete cycle of the graph of $y=f(x)$. Is the inverse of $f(x)$ a function on either of these restricted domains?
    c.  Using technology, determine, accurate to one decimal place, a value of $x$, where $x$ is measured in degrees, that satisfies $\sin x = -0.6$. Do either of your restricted domains in part b) include this value of $x$?

3.  *This is Problem 7b of the 2013 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Determine all linear functions $f(x)=ax+b$ such that if $g(x)=f^{-1}(x)$ for all values of $x$, then $f(x)-g(x)=44$ for all values of $x$. (Note: $f^{-1}$ is the inverse function of $f$.)

4.  In this unit, we encountered parabolas that opened up, down, to the left, or to the right. It is also possible for a parabola to open on some other angle too. One such parabola has equation $x^2+y^2=x+y+2xy$.

    <!-- -->

    a.  Determine the $x$- and $y$-intercepts of this parabola.
    b.  Determine all points on the parabola with $x$-coordinate equal to $1$.
    c.  Prove that if $(a,~b)$ is on the parabola then $(b,~a)$ is also on the parabola. Use this fact to determine a new point on the parabola using one of the points from part b).
    d.  Determine all points on the parabola with $x$-coordinate equal to $3$.
    e.  Sketch the graph the parabola.
    f.  Determine all points on the parabola of the form $(6,~y_1)$. For each value of $y_1$, determine all points on the parabola of the form $(y_1,~y_2)$.
    g.  The sequence $1,~3,~6,~10,~15$ contains the first five terms of the set of numbers known as the triangular numbers. The $n$<sup>th</sup> triangular number is given by $\dfrac12 n(n+1)$ where $n$ is a positive integer. Prove that if $a$ and $b$ are consecutive triangular numbers, then $(a,~b)$ is a point on the parabola $x^2+y^2=x+y+2xy$.

??? success "Answers"

    1.  <!-- -->

        a.  $\left(1,~\dfrac12\right)$ and $\left(-1,~-\dfrac12\right)$
        b.  $f^{-1} \left(\dfrac{1}{ f\left( \frac12 \right)}\right) = \dfrac12$

    2.  <!-- -->

        a.  The graph fails the horizontal line test.

        b.  Answers may vary; for instance, $\{x \in \mathbb{R} \mid 0 \le x \lt 360\}$ or $\{x \in \mathbb{R} \mid -180 \le x \lt 180\}$

            The inverse of $f(x)$ is not a function even on these restricted domains.

        c.  $-36.9 ^\circ$; the second domain listed in (b) contains this value.

    3.  $f(x)=x+22$

    4.  <!-- -->

        a.  The $x$-intercepts are $0$ and $1$; the $y$-intercepts are $0$ and $1$.

        b.  The points with $x$-coordinate of $1$ are $(1,~0)$ and $(1,~3)$.

        c.  See the solutions for the proof. Another point on the parabola is $(3,~1)$.

        d.  The points with $x$-coordinate of $3$ are $(3,~1)$ and $(3,~6)$.

        e.  ![The plot of x square + y squared = x + y + 2 times x times y looks like a regular parabola that's been rotated about the origin into the first quadrant. Marked points include (0, 0), (1, 0), (0,1), (3, 1), (1, 3), (6, 3) and (3, 6).](../../../assets/cemc/introduction-to-functions/45fb2693-Q4-3.svg)

        f.  The points on the parabola of the form $(6,~y_1)$ are $(6,~3)$ and $(6,~10)$.

            The points on the parabola of the form $(3,~y_2)$ are $(3,~1)$ and $(3,~6)$.

            The points on the parabola of the form $(10,~y_2)$ are $(10,~6)$ and $(10,~15)$.

        g.  See the solutions for the proof.

??? success "Solutions"

    1.  <!-- -->

        a.  We determine the functions $f^{-1}(x)$ and $\dfrac{1}{f(x)}$ explicitly.

            To determine $f^{-1}(x)$, we start with $y=2x$, interchange $x$ and $y$ to get $x=2y$, and solve for $y$ to get $y=\dfrac12x$ or $f^{-1}(x)=\dfrac12x$.

            Also, $\dfrac{1}{f(x)}=\dfrac{1}{2x}$.

            Setting these functions equal:

            $$
            \begin{align*} \dfrac12x &= \dfrac{1}{2x}\\ 2x^2 &= 2\\ x^2 &= 1\\ x &= \pm 1 \end{align*}
            $$

            Substituting into $f^{-1}(x)$, we obtain the points $\left(1,~\dfrac12\right)$ and $\left(-1,~-\dfrac12\right)$.

        b.  Using $f(x)=2x$, we see that $f\left(\dfrac12\right) = 1$.

            Using $f^{-1}(x)=\dfrac12x$ and $f\left(\dfrac12\right) = 1$:

            $$
            \begin{align*} f^{-1} \left(\dfrac{1}{ f\left( \frac12 \right)}\right) &= f^{-1} \left(\dfrac11 \right)\\ &= f^{-1} (1)\\ &= \dfrac12 \end{align*}
            $$

            Therefore, $f^{-1} \left(\dfrac{1}{ f\left( \frac12 \right)}\right) = \dfrac12$.

    2.  <!-- -->

        a.  Here is a graph of $f(x)=\sin(x^\circ)$:

            ![](../../../assets/cemc/introduction-to-functions/8b834236-Q2-1.svg)

            Since this graph fails the horizontal line test (there exists a horizontal line that intersects the curve at more than one point), the inverse of $f(x)$ is not a function.

            We can see this by reflecting the graph of $f(x)=\sin(x^\circ)$ to obtain a graph of the inverse of $f(x)$:

            ![The inverse of f of x is the sine curve but rotated so that it passes along the y-axis rather than the x-axis. That is notable points include (0, 0), (negative 90, 1), (0, 2), (90, negative 1), and (0, negative 2).](../../../assets/cemc/introduction-to-functions/4ea3a869-Q2-2.svg)

            This graph fails the vertical line test so that there are input values that have more than one output value, which again shows that the inverse is not a function.

        b.  Since the period of $f(x)=\sin(x^\circ)$ is $360$, any restricted domain of length $360$ is valid.

            For instance, one restricted domain that consists of one complete cycle is $\{x \in \mathbb{R} \mid 0 \le x \lt 360\}$. Another domain that consists of one complete cycle is $\{x \in \mathbb{R} \mid -180 \le x \lt 180\}$.

            Here are the graphs corresponding to these domains:

            ![y = f of x where one cycle goes from x = 0 to x = 360.](../../../assets/cemc/introduction-to-functions/42a70774-Q2-4.svg)

            ![y = f of x where one cycle goes from x = negative 180 to x = 180.](../../../assets/cemc/introduction-to-functions/68f052e7-Q2-3.svg)

            Notice that both of these graphs fail the horizontal line test; therefore, the inverse of $f(x)$ is not a function even on a restricted domain that contains one complete cycle.

        c.  On most calculators, determining a solution to $\sin x = -0.6$ is done by pressing a "2<sup>nd</sup>" or "Shift" button and then the "sin" button, followed by entering "-0.6". Accurate to one decimal place, the resulting angle is $-36.9 ^\circ$.

            Notice that the first domain listed in part b) does not contain this solution, yet it does contain two other solutions to $\sin x = -0.6$:

            ![There are two intersections between f of x and the horizontal line y = negative 0.6 on the domain between x = 0 and x = 360. One between x = 180 and x = 270 and another solution between x = 270 and x =360.](../../../assets/cemc/introduction-to-functions/b5255dca-Q2-6.svg)

            The second domain listed in part b) does contain the solution $x=-36.9$, but it also contains a second solution not identified by the calculator:

            ![There are two intersections between f of x and the horizontal line y = negative 0.6 on the domain x is in negative 180 to positive 180. One between x = 0 and x = negative 90 and another solution between x = negative 90 and x = negative 180.](../../../assets/cemc/introduction-to-functions/699f12d2-Q2-5.svg)

            This is why solving trigonometric equations requires working either with the graph of the trigonometric function or with a diagram of the angle (CAST rule) to be able to find all solutions.

    3.  Since $f(x)=ax+b$, we can determine an expression for $g(x)=f^{-1}(x)$ by letting $y=f(x)$ to obtain $y=ax+b$. We then interchange $x$ and $y$ to obtain $x = ay + b$ which we solve for $y$ to obtain $ay=x-b$ or $y=\dfrac{x}{a}-\dfrac{b}{a}$.

        Therefore, $f^{-1}(x)=\dfrac{x}{a}-\dfrac{b}{a}$.

        Note that $a \ne 0$. (This makes sense since the function $f(x)=b$ has a graph which is a

        horizontal line, and so cannot be invertible.)

        Therefore, the equation $f(x)-g(x)=44$ becomes $(ax+b)-\left(\dfrac{x}{a} - \dfrac{b}{a} \right) = 44$ or $\left( a- \dfrac1a \right)x + \left(b + \dfrac{b}{a} \right)=44=0x+44$, and this equation is true for all $x$.

        We can proceed in two ways.

        **Method 1: Comparing coefficients**

        Since the equation

        $$
        \left( a- \dfrac1a \right)x + \left(b + \dfrac{b}{a} \right)=0x+44
        $$

        is true for all $x$, then the coefficients of the linear expression on the left side must match the coefficients of the linear expression on the right side.

        Therefore, $a-\dfrac{1}{a}=0$ and $b + \dfrac{b}{a}=44$.

        From the first of these equations, we obtain $a= \dfrac{1}{a}$ or $a^2=1$, which gives $a=1$ or $a=-1$.

        If $a=1$, the equation $b + \dfrac{b}{a}=44$ becomes $b+b=44$, which gives $b=22$.

        If $a=-1$, the equation $b + \dfrac{b}{a}=44$ becomes $b-b=44$, which is not possible.

        Therefore, we must have $a=1$ and $b=22$, and so $f(x)=x+22$.

        **Method 2: Trying specific values for $x$**

        Since the equation

        $$
        \left( a- \dfrac1a \right)x + \left(b + \dfrac{b}{a} \right)=0x+44
        $$

        is true for all values of $x$, then it must be true for any specific values of $x$ that we choose.

        Choosing $x=0$, we obtain $0 + \left(b + \dfrac{b}{a} \right)=44$ or $b + \dfrac{b}{a} =44$.

        Choosing $x=b$, we obtain $\left(a - \dfrac{1}{a} \right)b + \left(b + \dfrac{b}{a} \right)=44$ or $ab + b = 44$.

        We can rearrange the first of these equations to get $\dfrac{ab+b}{a}=44$.

        Substituting $ab + b = 44$ into $\dfrac{ab+b}{a}=44$, we obtain $\dfrac{44}{a}=44$ or $a=1$.

        Since $a=1$, then $ab+b=44$ gives $2b=44$ or $b=22$.

        Thus, $f(x)=x+22$.

        In summary, the only linear function $f$ for which the given equation is true for all $x$ is $f(x)=x+22$.

    4.  <!-- -->

        a.  We determine the $x$-intercepts by setting $y$ equal to $0$:

            $$
            \begin{align*} x^2+0^2&=x+0+2x(0)\\ x^2 -x &= 0\\ x(x-1) &= 0\\ \end{align*}
            $$

            Thus, the $x$-intercepts are $0$ and $1$.

            We determine the $y$-intercepts by setting $x$ equal to $0$:

            $$
            \begin{align*} 0^2+y^2&=0+y+2(0)y\\ y^2 -y &= 0\\ y(y-1) &= 0\\ \end{align*}
            $$

            Thus, the $y$-intercepts are $0$ and $1$.

        b.  We set $x$ equal to $1$ and solve for $y$:

            $$
            \begin{align*} 1^2+y^2&=1+y+2(1)y\\ y^2 -3y &= 0\\ y(y-3) &= 0\\ \end{align*}
            $$

            Since $y=0$ or $y=3$ when $x=1$, then the points with $x$-coordinate of $1$ are $(1,~0)$ (which we already knew from part a)) and $(1,~3)$.

        c.  Since $(a,~b)$ is on the parabola, then $a^2+b^2=a+b+2ab$.

            Then, $(b,~a)$ is also on the parabola since $b^2+a^2=a^2+b^2=a+b+2ab=b+a+2ba$, as required.

            Since $(1,~3)$ is on the parabola, then $(3,~1)$ is also on the parabola.

        d.  We set $x$ equal to $3$ and solve for $y$:

            $$
            \begin{align*} 3^2+y^2&=3+y+2(3)y\\ y^2 -7y +6 &= 0\\ (y-1)(y-6) &= 0\\ \end{align*}
            $$

            Since $y=1$ or $y=6$ when $x=3$, then the points with $x$-coordinate of $3$ are $(3,~1)$ (which we already knew from part c)) and $(3,~6)$.

        e.  We begin by graphing the points we have determined so far:

            ![The points plotted at (0, 0), (1, 0), (0, 1), (3, 1), (1, 3), and (3, 6).](../../../assets/cemc/introduction-to-functions/63b971cf-Q4-1.svg)

            We can easily determine one additional point. Using the result from part c) and the fact that $(3,~6)$ is a point on the parabola, we have that $(6,~3)$ is also on the parabola:

            ![](../../../assets/cemc/introduction-to-functions/096f5308-Q4-2.svg)

            We can now sketch the parabola passing through these points:

            ![The graph of x squared + y squared = x + y + 2 times x times y is a parabola that's been rotated about the origin into the first quadrant.](../../../assets/cemc/introduction-to-functions/45fb2693-Q4-3.svg)

        f.  We set $x$ equal to $6$ and solve for $y_1$:

            $$
            \begin{align*} 6^2+y_1^2&=6+y_1+2(6)y_1\\ y_1^2 -13y_1 +30 &= 0\\ (y_1-3)(y_1-10) &= 0\\ \end{align*}
            $$

            Therefore, the points on the parabola of the form $(6,~y_1)$ are $(6,~3)$ and $(6,~10)$.

            Next we require all points on the parabola of the form $(3,~y_2)$ or $(10,~y_2)$.

            From part d), the points with $x$-coordinate of $3$ are $(3,~1)$ and $(3,~6)$.

            To determine points of the form $(10,~y_2)$, we set $x$ equal to $10$ and solve for $y_2$:

            $$
            \begin{align*} 10^2+y_2^2&=10+y_2+2(10)y_2\\ y_2^2 -21y_2 +90 &= 0\\ (y_2-6)(y_2-15) &= 0\\ \end{align*}
            $$

            Therefore, the points on the parabola of the form $(10,~y_2)$ are $(10,~6)$ and $(10,~15)$.

        g.  Let $a$ and $b$ be consecutive triangular numbers.

            From part c), we know that if $(a,~b)$ is on the parabola, then $(b,~a)$ is also on the parabola. Therefore, it is sufficient to consider consecutive triangular numbers with $a \lt b$. (If $a \gt b$, then we can instead apply the following proof to the point $(b,~a)$).

            Since $a$ is a triangular number, then there exists a positive integer $n$ such that $a=\dfrac12n(n+1)$.

            Since $a$ and $b$ are consecutive triangular numbers with $a \lt b$, then $b = \dfrac12(n+1)(n+2)$.

            We are required to show that $\left(\dfrac12n(n+1) ,~\dfrac12(n+1)(n+2) \right)$ is on the parabola $x^2+y^2=x+y+2xy$.

            When evaluated at $\left(\dfrac12n(n+1) ,~\dfrac12(n+1)(n+2) \right)$, the left side of the equation becomes:

            $$
            \begin{align*} LS &= x^2+y^2\\[5px] &= \left[\dfrac12n(n+1) \right]^2 + \left[\dfrac12(n+1)(n+2) \right]^2\\[5px] &= \dfrac14(n+1)^2[n^2+(n+2)^2]\\[5px] &= \dfrac14(n+1)^2(2n^2+4n+4)\\[5px] &= \dfrac12(n+1)^2(n^2+2n+2) \end{align*}
            $$

            When evaluated at $\left(\dfrac12n(n+1) ,~\dfrac12(n+1)(n+2) \right)$, the right side of the equation becomes:

            $$
            \begin{align*} RS &= x + y+ 2xy\\[5px] &= \dfrac12n(n+1) + \dfrac12(n+1)(n+2) + 2 \left[\left(\dfrac12 \right)n(n+1)\right]\left[\left(\dfrac12 \right)(n+1)(n+2) \right]\\[5px] &= \dfrac12n(n+1) + \dfrac12(n+1)(n+2) + \dfrac12 n(n+1)^2(n+2)\\[5px] &= \dfrac12(n+1) [n + (n+2) + n(n+1)(n+2)]\\[5px] &= \dfrac12(n+1) [(2n+2) + n(n+1)(n+2)]\\[5px] &= \dfrac12(n+1) [2(n+1) + n(n+1)(n+2)]\\[5px] &= \dfrac12(n+1)^2 [2 + n(n+2)]\\[5px] &= \dfrac12(n+1)^2 (n^2+2n+2) \end{align*}
            $$

            Since the left side and right side are equal when evaluated at $\left(\dfrac12n(n+1) ,~\dfrac12(n+1)(n+2) \right)$, then $\left(\dfrac12n(n+1) ,~\dfrac12(n+1)(n+2) \right)$ is on the parabola, as required.
