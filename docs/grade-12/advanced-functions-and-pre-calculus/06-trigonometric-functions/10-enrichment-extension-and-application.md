---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/8/36/assignments/292"
course: "Advanced Functions and Pre-Calculus"
---

# Enrichment, Extension, and Application

## Exercises

1.  Determine the constants $a$ and $b$ so that

    $$
    \frac{-3 + 4\cos^2{(\theta)}}{1 - 2\sin{(\theta)}} = a+b \sin{(\theta)}
    $$

    for all values of $\theta$.

2.  Prove there are no real values of $x$ such that $2 \sin(x) = x^2 - 4x + 6$.

3.  If $f(x) = \sin^2(x) - 2\sin(x) + 2$, find the minimum and maximum values of $f(x)$.

4.  Find the number of solutions to each of the following equations.

    <!-- -->

    a.  $x = 10 \cos(x)$
    b.  $3 \pi \big(1 - \cos(x)\big) = 2x$
    c.  $\cos(x) = \log_{3\pi} (x)$

5.  A rectangle is inscribed between the graphs of $y = 3 \sin{\left( \frac{x}{2} \right)}$ and $y= 3 \cos{\left( \frac{x}{2} \right)}$ and below the $x$-axis, as shown. If the length of $AB$ is $\frac{\pi}{3}$, find the area of the rectangle.\
    ![AB is the width of the rectangle drawn between 3sin(x/2) and 3cos(x/2)](../../../assets/cemc/advanced-functions-and-pre-calculus/cb5bd3e7-exercise5.png)

6.  For the given triangle $ABC$, $\angle C = \angle A + \frac{\pi}{3}$. If $BC = 1$, $AC = r$, and $AB=r^2$, where $r \gt 1$, prove that $r \lt \sqrt{2}$. ![Diagram as described in question with angle A labelled alpha an angle C labelled alpha plus pi/3](../../../assets/cemc/advanced-functions-and-pre-calculus/e13feab6-exercise6.png)

7.  If $\sin(\alpha) + \cos(\alpha) = 1.2$, find the value of $\sin^3(\alpha) + \cos^3(\alpha)$.

8.  ![Triangle ABC with angle A=pi/7, angle C=3pi/7, and angle CBD=2pi/7](../../../assets/cemc/advanced-functions-and-pre-calculus/096a53d3-exercise8.png) In triangle $ABC$, point $D$ is chosen on side $AC$ such that $CD=1$ and $DA=x$, with angles in radians as shown.

    <!-- -->

    a.  Prove that $x$ is a solution to the equation $x^3+x^2-2x-1 = 0$.

    b.  Prove that

        $$
        \cos\left( \frac{\pi}{7} \right) \cos\left( \frac{2\pi}{7} \right) \cos\left( \frac{3\pi}{7} \right) = \frac{1}{8}
        $$

        (**Note:** Evaluating on a calculator does not constitute a “proof”)

9.  Define $f(x) = \sin^6(x) + \cos^6(x)+k \left(\sin^4(x)+\cos^4(x) \right)$ for some real number $k$.

    <!-- -->

    a.  Determine all real numbers $k$ for which $f(x)$ is constant for all values of $x$.
    b.  If $k = -0.7$, determine all solutions to the equation $f(x) = 0$.
    c.  Determine all real numbers $k$ for which there exists a real number $c$ such that $f(c) = 0$.

10. An equilateral triangle $ABC$ has side length $2$. A square, $PQRS$, is such that $P$ lies on $AB$, $Q$ lies on $BC$, and $R$ and $S$ lie on $AC$, as shown. The points $P$, $Q$, $R$, and $S$ move so that $P$, $Q$, and $R$ always remain on the sides of the triangle and $S$ moves from $AC$ to $AB$ through the interior of the triangle. If the points $P$, $Q$, $R$, and $S$ always form the vertices of a square, show that the path traced out by $S$ is a straight line parallel to $BC$. ![Diagram as described in question](../../../assets/cemc/advanced-functions-and-pre-calculus/79287b9e-exercise10.png)

??? success "Answers"

    1.  $a = 1, b = 2$

    2.  Proof; see solutions.

    3.  Minimum is $1$; maximum is $5$.

    4.  <!-- -->

        a.  $7$
        b.  $5$
        c.  $3$

    5.  The area of the rectangle is $\dfrac{\pi}{2}$.

    6.  Proof; see solutions.

    7.  $\sin^3{(\alpha)} + \cos^3{(\alpha)} = 0.936$

    8.  <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.

    9.  <!-- -->

        a.  $k = -\dfrac{3}{2}$

        b.  $\sin(x) = \pm \dfrac{1}{2}, \pm \dfrac{\sqrt{3}}{2}$, so

            $$
            x = \frac{\pi}{6} + n\pi, \frac{5\pi}{6} + n\pi, \frac{\pi}{3} + n\pi, \frac{2\pi}{3} + n\pi
            $$

            for all integers $n$.

        c.  $-1 \le k \le -\frac{1}{2}$

    10. Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  The right side is the function

        $$
        f(x) = x^2 - 4x + 6 = (x-2)^2 + 2
        $$

        This function is a parabola opening upwards with a vertex at $(2,2)$. Hence, its minimum is located at $(2,2)$ and the minimum value of the function is $2$.

        The left side is the function

        $$
        g(x) = 2 \sin(x)
        $$

        which has maximum value of $2$ whenever $\sin(x) = 1$. So $g(x)$ has a maximum when $x = \frac{\pi}{2} \pm 2k\pi$, for $k = 0, 1,2,3, \ldots$

        Since $f(x) \geq 2$ for all $x$, and $g(x) \leq 2$, then the only possible common value is $2$. The only value of $x$ at which $f(x) = 2$ is $x = 2$, but $2 \ne \frac{\pi}{2} \pm 2k\pi$ for any value of $k$. Thus, the functions have no points in common and hence there are no real values of $x$ for which $2 \sin(x) = x^2 - 4x + 6$.

    3.  There is no solution provided for this question.

    4.  In each of these questions, let $f(x)$ represent the function on the left side of the equation, and $g(x)$ represent the function on the right side of the equation; the corresponding graphs of $f(x)$ and $g(x)$ have been plotted on the same set of axes.

        <!-- -->

        a.  Here $f(x) = x$ and $g(x) = 10 \cos(x)$.

            The graph of $f(x)$ is a straight line through the origin with slope $1$.

            The graph of $g(x)$ is the cosine curve stretched vertically by a factor of $10$.

            Since $f(-10) = -10$ and $g(-10) \approx -8.39$, then $f(-10) \lt g(-10)$. Also, $f(-3\pi) = -3\pi \approx -9.52$, and $g(3\pi) = -10$, so $f(-3\pi) \gt g(-3\pi)$. At $x = -10$, the graph of $f(x)$ lies below the graph of $g(x)$, and at $x = -3\pi$, the graph of $f(x)$ lies above the graph of $g(x)$. Thus, $f(x)$ must intersect $g(x)$ somewhere between $x = -10$ and $x = -3\pi$. Note that $f(x)$ is increasing and $g(x)$ is decreasing over the interval $\left(-10, -3\pi\right)$, so there will only be one point of intersection in the interval, as the graph indicates.

            Similarly, $f(-2\pi) = -2\pi \lt g(-2\pi) = 10$. So $f(x)$ lies above $g(x)$ at $x = -3\pi$, but below $g(x)$ at $x = -2\pi$. Hence, $f(x)$ and $g(x)$, which are both increasing over the interval $(-3\pi, -2\pi)$, will intersect exactly once between $-3\pi$ and $-2\pi$.

            Looking at the graph, we see five other clearly evident points of intersection. Hence, the graphs intersect in seven places overall, so there are seven solutions.

            ![Graph as described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/ce184686-solution4a.png)

        b.  Here, $f(x) = 3 \pi\big(1-\cos(x)\big)$ and $g(x) = 2x$.

            To draw the graph of $f(x)$, draw $y = \cos(x)$. Reflect this in the $x$-axis to get the graph $y=-\cos(x)$. Translate up one unit to get the graph $y = 1-\cos(x)$. Vertically stretch this last graph by a factor of $3\pi$ to get the graph of $y = 3\pi\big(1-\cos(x)\big)$.

            The graph of $g(x)$ is a straight line through the origin with slope $2$.

            Since $f(0) = 3\pi \big( 1- \cos{(0)} \big) = 0 = g(0)$, and $f(3\pi) = 3\pi \big(1 - \cos{(3\pi)} \big) = 6\pi = g(3\pi)$, $f(x)$ and $g(x)$ will intersect when $x = 0$ and $x = 3\pi$. From the graph, we can see that the two functions also intersect between $x = \pi$ and $x = 2\pi$.

            Consider the values of $f(x)$ and $g(x)$ at $x = 0.1$, which is just slightly to the right of $x = 0$. Observe that $f(0.1) = 3\pi \big( 1 - \cos{(0.1)} \big) \approx 0.0471$ and $g(0.1) = 0.2$. Hence, $f(0.1) \lt g(0.1)$, so the graph of $f(x)$ lies below the graph of $g(x)$ at $x = 0.1$. At $x = \pi$, $f(x) = 6\pi$ and $g(x) = 2\pi$, so $f(x) \gt g(x)$ at $x = \pi$. Thus, since both graphs are increasing over this range, there is one point of intersection between $x = 0.1$ and $x = \pi$.

            Using a similar argument at $x = 3\pi - 0.1$, $f(3\pi - 0.1) \approx 18.8025 \gt 18.6500 \approx g(3\pi - 0.1)$. Since $f(x) \gt g(x)$ for $x = 3\pi - 0.1$, but $f(x) \lt g(x)$ for $x = 2\pi$, with $f(x)$ and $g(x)$ both increasing between $x = 2\pi$ and $x = 3\pi - 0.1$, there must be a point of intersection between $x = 2\pi$ and $x = 3\pi - 0.1$.

            Therefore, there are $5$ values of $x$ for which $3 \pi \big(1-\cos(x)\big) = 2x$.

            ![Graph as described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/15a10ec2-solution4b.png)

        c.  Here $f(x)=\cos(x)$ and $g(x)= \log_{3\pi}(x)$.

            The graph of $f(x)$ is bounded above by the line $y=1$ and below by $y=-1$.

            Now, $g(x)=\log_{3\pi}(x) = 1$ for $x = 3\pi$, and $g(x) = -1$ for $x = \dfrac{1}{3\pi}$. Thus, since $g(x)$ is an increasing function, there are no points of intersection for $x \gt 3\pi$ or $x \lt \dfrac{1}{3\pi}$.

            Between these values for $x$, there are three points of intersection (see graph). So there are three solutions.

            ![Graph as described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/3460ac5e-solution4c.png)

    5.  There is no solution provided for this question.

    6.  Construct $BD$ perpendicular to meet $AC$.

        If $\alpha \le \dfrac{\pi}{6}$, then $\alpha + \dfrac{\pi}{3} \leq \dfrac{\pi}{2}$, so $D$ is between $C$ and $A$. If $\alpha \gt \dfrac{\pi}{6}$, then $\alpha + \dfrac{\pi}{3} \gt \dfrac{\pi}{2}$, so $D$ is on $AC$ extended. So there are two cases to consider as shown in the diagrams.

        ![Case 1: D lies on AC](../../../assets/cemc/advanced-functions-and-pre-calculus/a3d01d29-solution6-1.png) ![Case 2: D lies on AC extended](../../../assets/cemc/advanced-functions-and-pre-calculus/f5d4908f-solution6-2.png)

        **Case 1:** $\alpha \le \dfrac{\pi}{6}$

        If $\alpha \le \dfrac{\pi}{6}$, then

        $$
        \begin{align*} \cos{\left( \dfrac{\pi}{6} \right)} &\le \cos{(\alpha)}\\ &=\frac{DA}{BA}\\ &\le \frac{CA}{BA}\\ &= \frac{r}{r^2}\\ &= \frac{1}{r} \end{align*}
        $$

        Since $\cos{\left( \dfrac{\pi}{6} \right)} \le \dfrac{1}{r}$, then

        $$
        \begin{align*} \frac{\sqrt{3}}{2}&\le \frac{1}{r}\\ r^2 &\le\frac{4}{3} \lt 2 \end{align*}
        $$

        so $r \lt \sqrt{2}$.

        **Case 2:** $\alpha \gt \dfrac{\pi}{6}$

        If $\alpha \gt \dfrac{\pi}{6}$, then $\sin {\left( \dfrac{\pi}{6} \right)} \lt \sin{(\alpha)}$. So

        $$
        \begin{align*} \sin{\left( \dfrac{\pi}{6} \right)} &\lt \sin{(\alpha)}\\ &= \frac{BD}{BA}\\ & \lt \frac{BC}{BA}\\ &=\frac{1}{r^2} \end{align*}
        $$

        Since $\sin\left( \dfrac{\pi}{6} \right) \lt \dfrac{1}{r^2}$,

        $$
        \begin{align*} \frac{1}{2} & \lt \frac{1}{r^2}\\ r^2 & \lt 2\\ \end{align*}
        $$

        so $r \lt \sqrt{2}$ in both cases.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  ![Image from question with AB labelled with 1+x, angle ABD=pi/7, and angle ACB=5pi/7](../../../assets/cemc/advanced-functions-and-pre-calculus/7e4c3768-solution8.png)

            The sum of the angles in triangle $BDC$ is $\pi$ radians, so $\angle BDC = \pi - \left( \dfrac{2\pi}{7} + \dfrac{3\pi}{7} \right) = \dfrac{2\pi}{7}$.

            Then, $\angle BDA = \pi - \dfrac{2\pi}{7} = \dfrac{5\pi}{7}$ and, hence, $\angle{ABD} = \dfrac{\pi}{7}$.

            Then, $\triangle ABD$ is isosceles since it has two equal angles and, hence, $BD = x$.

            Similarly, $\triangle CBD$ is isosceles with $BC = 1$ and $\triangle ABC$ is isosceles with $AB = 1+x$.

            In $\triangle ABC$, the cosine law gives $\cos{\left( \angle{BAC} \right)} = \dfrac{\left\lvert AB \right\rvert^2 + \left\lvert AC \right\rvert^2 - \left\lvert BC \right\rvert^2}{2 \left\lvert AB \right\rvert \left\lvert AC \right\rvert}$, so

            $$
            \cos{\left( \dfrac{\pi}{7} \right)} = \dfrac{(1 + x)^2 + (1 + x)^2 - 1}{2(1+x)^2} = \dfrac{2(1 + x)^2 - 1}{2(1 + x)^2}
            $$

            In $\triangle ABD$, the cosine law gives $\cos{\left( \angle{ABD} \right)} = \dfrac{\left\lvert AB \right\rvert^2 + \left\lvert AD \right\rvert^2 - \left\lvert BD \right\rvert^2}{2 \left\lvert AB \right\rvert \left\lvert AD \right\rvert}$, so

            $$
            \cos{ \left( \frac{\pi}{7} \right)} = \frac{(1+x)^2+x^2-x^2}{2x(1+x)} = \frac{1+x}{2x}
            $$

            Then,

            $$
            \begin{align*} \frac{2(1+x)^2-1}{2(1+x)^2} &= \frac{1+x}{2x} \end{align*}
            $$

            so

            $$
            \begin{align*} 2x(1+4x+2x^2) &= 2(1+3x+3x^2+x^3) \\ 2x^3+2x^2-4x-2 &= 0\\ x^3+x^2-2x-1 &= 0 \end{align*}
            $$

            So the quantity $x$ does satisfy the given equation.

        b.  Using the cosine law in $\triangle BCD$,

            $$
            \begin{align*} \cos {\left( \frac{2\pi}{7} \right)} &= \frac{1+x^2-1}{2x} = \frac{x}{2}\\ \cos {\left( \frac{3\pi}{7} \right)} &= \frac{1+1-x^2}{2} = \frac{2-x^2}{2} \end{align*}
            $$

            Then,

            $$
            \begin{align*} \cos{\left( \frac{\pi}{7} \right)} \cos{\left( \frac{2\pi}{7} \right)} \cos{ \left( \frac{3\pi}{7} \right)} &= \left( \frac{1+x}{2x} \right) \left( \frac{x}{2} \right)\left( \frac{2-x^2}{2} \right)\\ &=\frac{1}{8}(2+2x-x^2-x^3)\\ &=\frac{1}{8}(1 - (x^3+x^2-2x-1))\\ &= \frac{1}{8} \end{align*}
            $$

            since from part a), $x^3+x^2-2x-1 = 0$.

            Alternatively, we can find $\cos{\left( \dfrac{2\pi}{7} \right)}$ by drawing a perpendicular in $\triangle{BCD}$ from $C$ to intersect $BD$ at $E$. As $\triangle{BCD}$ is isosceles, $\left\lvert BE \right\rvert = \dfrac{\left\lvert BD \right\rvert}{2} = \dfrac{x}{2}$. Since $\left\lvert BC \right\rvert = 1$,

            $$
            \cos{\left( \frac{2\pi}{7} \right)} = \frac{\left\lvert BE \right\rvert}{\left\lvert BC \right\rvert} = \frac{x}{2}
            $$

            To find $\cos{\left( \dfrac{3\pi}{7} \right)}$, draw a perpendicular from $A$ to intersect $BC$ at $F$. As $\triangle{ABC}$ is isosceles, $\left\lvert BF \right\rvert = \dfrac{\left\lvert BC \right\rvert}{2} = \dfrac{1}{2}$. Then,

            $$
            \cos{\left( \frac{3\pi}{7} \right)} = \frac{\left\lvert BF \right\rvert}{\left\lvert AB \right\rvert} = \frac{1}{2(1 + x)}
            $$

            Combining these facts together, we see that

            $$
            \begin{align*} \cos{\left( \frac{\pi}{7} \right)} \cos{\left( \frac{2\pi}{7} \right)} \cos{\left( \frac{3\pi}{7} \right)} &= \left( \frac{1 + x}{2x} \right)\left( \frac{x}{2} \right) \left( \frac{1}{2(1 + x)} \right) \\ &= \frac{1}{8} \end{align*}
            $$

    9.  There is no solution provided for this question.

    10. As the square moves inside the triangle, the size of the square will change. The diagram illustrates a general position for the square.

        ![Diagram of square within triangle as described in solution with S inside triangle (between AC and AB)](../../../assets/cemc/advanced-functions-and-pre-calculus/f0dba61f-solution10.png)

        Draw a perpendicular from $S$ to the base of the triangle at $T$.

        From $R$ draw a line perpendicular to $BC$ at $D$, and from $P$ draw a line perpendicular to $BC$ at $F$.

        Through $S$ draw a line parallel to $BC$; from $P$ and $R$ draw lines perpendicular to this line at $G$ and $E$, respectively. This forms a square with vertices at $D$, $E$, $F$, and $G$.

        Let $s$ be the side length of this square.

        Let $\angle{RQC} = \theta$. Then, $\angle PQB = \pi - \left( \dfrac{\pi}{2}+\theta \right) = \dfrac{\pi}{2}-\theta$.

        In $\triangle RQD$, $\angle QRD = \pi - \left( \dfrac{\pi}{2}+\theta \right) = \dfrac{\pi}{2} - \theta$, so $\angle SRE = \pi - \left( \dfrac{\pi}{2} + \dfrac{\pi}{2} - \theta \right) = \theta$.

        From $\triangle QRD$, $RD = s \sin(\theta)$, and from $\triangle SRE, ER = s \cos(\theta)$, so the perpendicular distance from $S$ to $BC$ is $s \sin(\theta) + s \cos(\theta)$. If we can show this distance is a constant, we will have shown that the point $S$ moves on a straight line parallel to $BC$.

        In $\triangle RDC, \dfrac{DC}{RD} = \dfrac{1}{\sqrt{3}}$ since this is a $30^{\circ}$-$60^{\circ}$-$90^{\circ}$ triangle, so $DC = \dfrac{RD}{\sqrt{3}}$.

        In $\triangle RQD$, $RD = s \sin(\theta)$, so $DC = \dfrac{s \sin(\theta)}{\sqrt{3}}$. Also, in $\triangle RQD, QD = s \cos(\theta)$.

        In $\triangle FQP$, $\angle FPQ = \theta$ since $\angle FQB = \dfrac{\pi}{2}-\theta$. So $FQ = s \sin(\theta)$ and $PF = s \cos(\theta)$.

        Since $\angle ABC = \dfrac{\pi}{3}$, $\dfrac{BF}{PF} = \dfrac{1}{\sqrt{3}}$ and so $BF = \dfrac{s \cos(\theta)}{\sqrt{3}}$.

        Since $BC = 2$, then

        $$
        \begin{align*} DC + QD + FQ + BF &=\frac{s \sin(\theta)}{\sqrt{3}} + s \cos(\theta) + s \sin(\theta) + \frac{s \cos(\theta)}{\sqrt{3}}\\ &= s \sin(\theta) \left( 1+\frac{1}{\sqrt{3}} \right) + s \cos(\theta) \left( 1+\frac{1}{\sqrt{3}} \right)\\ &=\dfrac{3+\sqrt{3}}{3}(s \sin(\theta) + s \cos(\theta))\\ &=2 \end{align*}
        $$

        So, we have that

        $$
        s \sin(\theta) + s \cos(\theta) = \dfrac{6}{3+\sqrt{3}}
        $$

        which is a constant and hence the path traced out by $S$ is a straight line parallel to $BC$.
