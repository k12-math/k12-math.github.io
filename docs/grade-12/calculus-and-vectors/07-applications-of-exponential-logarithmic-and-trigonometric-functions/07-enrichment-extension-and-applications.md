---
title: "Enrichment, Extension, and Applications"
source: "https://courseware.cemc.uwaterloo.ca/11/25/assignments/367"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Applications

## Exercises

1.  *And the wheel goes 'round...*

    A sawmill is powered by a water wheel of diameter $10$ m. A flowing river turns the wheel at a rate of one revolution per minute. At what speed is a paddle on the wheel rising when it is $2$ m vertically from the top of the wheel?

2.  *And one flew off...*

    Two particles travel together counter-clockwise at a speed of $1$ m/s around a unit circle with equation $x^2 + y^2 = 1$.

    Let one particle be named $P$ and the other be named $Q$. At the point $(1, 0)$, after $t = 2\pi$ seconds have passed, particle $Q$ flies tangentially (i.e., vertically) off the circle, heading upwards at the same speed (assume the particles are not affected by gravity). Particle $P$ continues along its circular path. How fast are the particles separating at $t = 3\pi$ s?

3.  *A Bounded Graph*

    Consider the function $f(x) = x - 2\cos(x)$ on the interval $\left[ -2\pi, 2\pi \right]$.

    <!-- -->

    a.  Sketch the graphs of $y = x$ and $y = 2\cos(x)$ on $\left[ -2\pi, 2\pi \right]$. How many points of intersection (i.e., zeros of $f$) occur on this interval?

    b.  Determine any relative extremes and points of inflection of $y = f(x)$ on the interval $\left[ -2\pi, 2\pi \right]$.

    c.  Sketch the graph of $f(x)$ on $\left[ -2\pi, 2\pi \right]$.

        Hint: First note where $f(x) = 0$ (using part a) and where $f(x) = x$.

    d.  Explain why the sketch from part c) lies between the lines $y = x - 2$ and $y = x + 2$. Add these lines to the sketch, showing clearly where $f(x)$ meets these lines.

    e.  Challenge: Make a sketch, similar to the one in part d), for the general case $y = x - c \cos(x)$ for each of the cases

        <!-- -->

        -   $0 \lt c \lt 1$,
        -   $c = 1$, and
        -   $c \gt 1$.

4.  *Implicit Curves*

    Sometimes implicit equations define curves in the plane. For example, $x^2 + y^2 = 4$ defines a circle centred at the origin of radius $2$.

    There is also the possibility that more than one curve is defined. For example, the equation $x^2 = y^2$ implies $x^2 - y^2 = 0$, or $(x - y)(x + y) = 0$, which means that both $y = x$ and $y = -x$ satisfy the equation, defining two straight lines.

    For each of the following equations, determine any curves defined. Illustrate your solutions with suitable sketches.

    <!-- -->

    a.  $\cot(x) = \tan(y)$, where $x$ and $y$ are acute angles $\left( 0 \lt x, y \lt \frac{\pi}{2} \right)$.

    b.  $\sin{(2x)} = 2y\sin(x)$

    c.  $e^{8x^2y} = e^{y^4}$

    d.  $\ln( y^2 ) = \ln(4) + 2\sin(\pi x)$

    e.  ![Line y=x through point P(e,e);secondary curve concave up and passing through P,symmetrical about y=x; asymptotes at x=1,y=1](../../../assets/cemc/calculus-and-vectors/e4d1ee53-exercise4e.png)

        Challenge: A computer-generated plot of points satisfying the equation $x \ln(y) = y \ln(x)$ (or $y^x = x^y$) on the region $x \gt 0, y \gt 0$ is shown.

        <!-- -->

        i.  State the equation of the linear solution.

        ii. Explain the obvious symmetry of the other solution.

        iii. Given that you know $\dfrac{\ln(x)}{x} = k$ has

            <!-- -->

            -   one solution if $k \leq 0$ or $k = \frac{1}{e}$, or
            -   two solutions if $0 \lt k \lt \frac{1}{e}$

            explain why $P$ has coordinates $(e, e)$ and why the second, non-linear solution cannot meet the lines $x = 1$ or $y = 1$.

5.  *A Maxed-Out Triangle*

    A triangle with vertices $O~(0, 0)$, $P~(x, y)$ (on the curve $y = x^2e^{-ax}$, where $a \gt 0$), and $Q~(x, 0)$ has area $A(x)$.

    Suppose that $x = x_m$ maximizes $A(x)$ and that $x = x^{*}$ maximizes the height of the curve.

    <!-- -->

    a.  Determine the value of $x^{*}$ in terms of $a$.
    b.  Determine the value of $x_m$ in terms of $a$.
    c.  Which of the two values, $x^{*}$ or $x_m$, is greater? Think about why this is so, given the geometry of the curve $y = x^2e^{-ax}$ (a sample curve is shown for some value of $a \gt 0$). ![Curve positive for x greater than 0; through origin; concave down until x=a,concave up for x greater than a; point P on curve, Q directly below on x-axis](../../../assets/cemc/calculus-and-vectors/bfc30ab7-exercise5c.png)

6.  *Sliding along...*

    **Note:** This question assumes familiarity with Newton's laws of motion. Expositions can be found in most high school physics courses/textbooks.

    A child on a toboggan is pulled along a horizontal surface. The force $F$ exerted on the rope is given by

    $$
    F( \theta ) = \dfrac{\mu W}{\mu \sin(\theta) + \cos(\theta)} ~ \text{for} ~ 0 \leq \theta \leq \tfrac{\pi}{2}
    $$

    where $\mu$ is a positive constant satisfying $0 \lt \mu \lt 1$, $W$ is the combined weight of the child and toboggan, and $\theta$ is the angle of the rope to the horizontal, as shown in the diagram.

    ![Diagram of situation described in question](../../../assets/cemc/calculus-and-vectors/b8da0335-exercise6.png)

    <!-- -->

    a.  Evaluate $F(0)$ and $F\left( \frac{\pi}{2} \right)$. Explain why these values make sense, physically.
    b.  Find the absolute extremes of $F(\theta)$ on the interval $0 \leq \theta \leq \frac{\pi}{2}$.
    c.  What value of $F$ is easiest on the person pulling the toboggan?
    d.  Assuming the toboggan moves horizontally, what value of $F$ gives the child the fastest ride?

7.  *How square is this?*

    ![Diagram as described in question](../../../assets/cemc/calculus-and-vectors/391fc30b-exercise7.png)

    Two smaller squares, $S_1$ and $S_2$, lie completely within a larger square, $S$.

    $S$ has side length $1$.

    The smaller of the two inner squares, $S_1$, lies flush with the bottom left corner of the largest square, and has side length $x$.

    The larger of the two inner squares, $S_2$, has side length $y$. $S_2$ lies on an angle such that each of its vertices lies on exactly one side of $S$. The vertex of $S_2$ which lies on the bottom side of $S$, side $AB$, is labelled as point $P$; the vertex of $S_2$ which lies on the rightmost side of $S$ is labelled $Q$. $S_2$ also has one of its sides resting on the top-right corner of $S_1$.

    Let $\theta = \angle{QPB}$. Then, as $P$ moves along $AB$, the values of $\theta$, $x$, and $y$ will vary.

    <!-- -->

    a.  Show that, in terms of angle $\theta$,

        $$
        y = \dfrac{1}{\sin(\theta) + \cos(\theta)}, \quad x = \dfrac{1}{2} \left( \dfrac{\sin{(2\theta)}}{\sin{(2\theta)} + 1} \right)
        $$

        for $0 \leq \theta \leq \frac{\pi}{2}$.

    b.  Determine the values of $x$ and $y$ for which $x^2 + y^2$ is a minimum, i.e., the values that minimize the area of the shaded region.

        Hint: Show, after some simplification, that $x^2 + y^2$ has the form $\dfrac{1}{4} \left( \dfrac{u + 2}{u + 1} \right)^2$, where $u$ is a simple expression in $\theta$. Then write $\dfrac{u + 2}{u + 1}$ in a simpler form.

8.  ![Circle with diameter AB and chord AP, P is on arc between A and B; theta is angle PAB](../../../assets/cemc/calculus-and-vectors/975693e4-exercise8.png)

    *To Row or To Jog — that is the question...*

    Standing at $A$, on the edge of a circular pond as shown in the diagram, you observe a toddler straight across at $B$, dangerously close to the edge of the water.

    Thinking quickly, you realize there are three possibilities:

    <!-- -->

    -   Using your rowboat at point $A$, you can row to some point $P$ on the edge of the pond, located at an angle $\theta$ to $A$ as shown (with $\theta$ to be determined by you), and then jog the rest of the way to $B$, or
    -   Jog the entire way around the edge of the pond from $A$ to $B$, or
    -   Row directly from $A$ to $B$ across the pond

    If you can jog $1.5$ times faster than you can row, which of the three options will get you from $A$ to $B$ in the least time? If it is the first option, find the angle $\theta$ which optimizes your route.

9.  *In the Limit...*

    <!-- -->

    a.  Evaluate each limit, or show that it does not exist.

        <!-- -->

        i.  $\displaystyle \lim_{x \to 0} e^{x \ln{\left\lvert x \right\rvert}}$
        ii. $\displaystyle \lim_{x \to 0} \dfrac{e^{x \ln{\left\lvert x \right\rvert}} - 1}{x}$

        Hence, comment on the differentiability at $x = 0$ of the function

        $$
        f(x) = \begin{cases} \left\lvert x \right\rvert^x & x \neq 0 \\ 1 & x = 0 \end{cases}
        $$

    b.  Given that $\displaystyle \lim_{x \to 0} \dfrac{x^2 + \sin(bx) + \sin(x)}{ax^2 + 3x^4 + 2x^3} = 5$, determine the values of $a$ and $b$.

    c.  For what values of the constant $a$ is $\displaystyle \lim_{x \to \infty} \left( \dfrac{x + a}{x - a} \right)^x = e^{a^2}$?

10. *Falling Down, Down, Down...*

    A plausible model for the forces acting on a falling body near the Earth's surface is to describe them as a net force

    $$
    F_{\text{net}} = F_{gr} - F_{r}
    $$

    where $F_{gr} = mg$ is the mass of the body times the gravitational acceleration constant $g$, and $F_r$ is the resistance force created by atmospheric drag.

    If we assume that $F_r$ is proportional to the velocity of the object, then Newton's law of motion

    $$
    (\text{mass}) \times (\text{acceleration}) = (\text{net force})
    $$

    implies that the velocity, $v(t)$, obeys the differential equation

    $$
    m \dfrac{dv}{dt} = F_{gr} - F_r = mg - kv
    $$

    for some positive constant $k$.

    <!-- -->

    a.  Show that, if the body starts from rest, with $v(0) = 0$, then $v(t) = \dfrac{mg}{k} \left( 1 - e^{-\frac{kt}{m}} \right)$ satisfies the given differential equation.
    b.  Find $\displaystyle \lim_{t \to \infty} v(t)$, and hence give a physical interpretation for the constant $\dfrac{mg}{k}$.
    c.  A value of $k = 0$ implies that the motion occurs in a vacuum (no atmospheric drag). Thinking of $t$ as a constant (i.e., fixing a moment in time), use l'Hospital's rule to determine $\displaystyle \lim_{k \to 0^{+}} v(t)$. Hence, determine the (well-known) velocity for a body falling from rest in a vacuum.

11. *Keeping Order*

    Suppose that $\displaystyle \lim_{x \to \infty} f(x) = \infty$ and $\displaystyle \lim_{x \to \infty} g(x) = \infty$. We say that "$g$ grows faster than $f$" if

    $$
    \lim_{x \to \infty} \dfrac{f(x)}{g(x)} = 0
    $$

    and "$g$ and $f$ grow at the same rate" if

    $$
    \lim_{x \to \infty} \dfrac{f(x)}{g(x)} = c \neq 0
    $$

    That is, $f(x) \approx cg(x)$ as $x \to \infty$.

    <!-- -->

    a.  Use l'Hospital's rule to show that

        <!-- -->

        i.  $\displaystyle \lim_{x \to \infty} \dfrac{\ln(x)}{x^p} = 0$ for all $p \gt 0$, and
        ii. $\displaystyle \lim_{x \to \infty} \dfrac{x^p}{e^{ax}} = 0$ for all $a \gt 0$, $p \gt 0$

    b.  Explain why, if $g$ grows faster than $f$, then $e^g$ grows faster than $e^f$ as $x \to \infty$.

    c.  Order the following functions from slowest to fastest growing, as $x \to \infty$:

        $$
        x^{\ln(x)}, x^{e}, x^{x}, 2^{x}, e^{x^2}
        $$

        Hint: the results from parts a) and b) may be useful.

12. *A Little Geometry...*

    ![Diagram as described in question](../../../assets/cemc/calculus-and-vectors/806ed376-exercise-solution12.png)

    In the diagram, $P$ and $Q$ are points on the circumference of a circle with center $C$ and radius $r$, and $O$ is a point which lies outside the circle. The lines $OP$ and $OQ$ are tangent to the circle, and the line $OR$ is perpendicular to the line $PQ$, where $R$ lies on $PQ$.

    Let $x$ denote the portion of $OR$ that lies within the circle, and let $y$ denote the portion of $OR$ which lies outside the circle. If $\theta = \angle{PCQ}$, evaluate $\displaystyle \lim_{\theta \to 0} ~ \dfrac{x}{y}$.

??? success "Answers"

    1.  $\dfrac{2\pi}{15} \approx 0.419$ m/s or $25.14$ m/min

    2.  $\dfrac{2\pi}{4 + \pi^2} \approx 0.453$ m/s

    3.  <!-- -->

        a.  One point of intersection, approximately located at $x = \dfrac{\pi}{3}$\
            ![Graphs of y=x,y=2cos(x) from x=-2pi to 2pi, one point of intersection](../../../assets/cemc/calculus-and-vectors/77648626-answer3a.png)

        b.  $\left( -2\pi, -2\pi - 2 \right)$ (local minimum)

            $\left( -\frac{5\pi}{6}, -\frac{5\pi}{6} + \sqrt{3} \right)$ (local maximum)

            $\left( -\frac{\pi}{6}, -\frac{\pi}{6} - \sqrt{3} \right)$ (local minimum)

            $\left( \frac{7\pi}{6}, \frac{7\pi}{6} + \sqrt{3} \right)$ (local maximum)

            $\left( \frac{11\pi}{6}, \frac{11\pi}{6} - \sqrt{3} \right)$ (local minimum)

            $\left( 2\pi, 2\pi - 2 \right)$ (local maximum)

        c.  ![Graph of x - 2cos(x), a curve with extrema as listed in answer to part b](../../../assets/cemc/calculus-and-vectors/63753b32-answer3c.png)

        d.  Since $-1 \leq \cos(x) \leq 1$, manipulating inequalities gives $x - 2 \leq x - 2\cos(x) \leq x + 2$.\
            ![Graph of x - 2cos(x) with lines y=x-2 and y=x+2 bounding the curve](../../../assets/cemc/calculus-and-vectors/3508f0c2-answer3d.png)

        e.  Answers may vary; below are sketches for $c = \tfrac{1}{2}$, $c = 1$, and $c = 4$. Note that the absolute value of $c$ determines the amplitude of the oscillation the curve takes about $y = x$.\
            ![Graphs of x - ccos(x) for c = 1/2, 1, and 4](../../../assets/cemc/calculus-and-vectors/4d9cb44f-answer3e.png)

    4.  <!-- -->

        a.  $y = \dfrac{\pi}{2} - x$\
            ![Graph of y=pi/2 - x](../../../assets/cemc/calculus-and-vectors/a4ad01a5-answer-solution4a.png)

        b.  $y = \cos(x)$, or $x = k\pi$, $k \in \mathbb{Z}$\
            ![Graph of y=cos(x) and x=kPi, for any integer k](../../../assets/cemc/calculus-and-vectors/b5f9768b-answer-solution4b.png)

        c.  $y = 2x^{\dfrac{2}{3}}$, or $y = 0$\
            ![Graph of y=2x^(2/3) and y=0](../../../assets/cemc/calculus-and-vectors/26757b42-answer-solution4c.png)

        d.  $y = \pm 2 \sqrt{e^{\left( 2\sin{(\pi x)} \right)}}$\
            ![Graph of y=2e^(sin(Pix)) and y=-2e^(sin(Pix))](../../../assets/cemc/calculus-and-vectors/48276760-answer-solution4d.png)

        e.  <!-- -->

            i.  $y = x$
            ii. See solutions.
            iii. See solutions.

    5.  <!-- -->

        a.  $x^{*} = \dfrac{2}{a}$
        b.  $x_m = \dfrac{3}{a}$
        c.  $x_m \gt x^{*}$

    6.  <!-- -->

        a.  $F(0) = \mu W$, $F\left( \dfrac{\pi}{2} \right) = W$

        b.  Absolute minimum of $\dfrac{\mu W}{\sqrt{1 + \mu^2}}$ at $\theta = \tan^{-1}{\left( \mu \right)}$

            Absolute maximum of $W$ at $\theta = \dfrac{\pi}{2}$

        c.  $\dfrac{\mu W}{\sqrt{1 + \mu^2}}$

        d.  $F = \mu W$ (when $\theta = 0$)

    7.  <!-- -->

        a.  Proof.
        b.  $x^2 + y^2$ attains a minimum value of $\dfrac{9}{16}$ when $x = \dfrac{1}{4}$ and $y = \dfrac{1}{\sqrt{2}}$

    8.  The fastest method is to row directly to $B$; if the radius of the pond is $r$ and $v$ is your rowing speed, then the time taken will be $\dfrac{2r}{v}$.

    9.  <!-- -->

        a.  <!-- -->

            i.  $1$
            ii. Does not exist.

        b.  $a = \frac{1}{5}$ and $b = -1$

        c.  $a = 0$ or $a = 2$

    10. <!-- -->

        a.  Proof; see solutions.
        b.  $\displaystyle \lim_{t \to \infty} v(t) = \dfrac{mg}{k}$; this is the maximum possible speed approached by a body falling from rest subject to a drag force that depends on $k$. This speed is known as the **terminal velocity**.
        c.  The speed of a falling body in a vacuum after $t$ seconds will be $v(t) = gt$.

    11. <!-- -->

        a.  Proofs.
        b.  Since $g(x)$ goes to $\infty$ faster than $f(x)$, $f(x) - g(x)$ goes to $-\infty$. Thus, as $x \to \infty$, $\displaystyle \lim_{x \to \infty} \dfrac{e^{f(x)}}{e^{g(x)}} = \lim_{x \to \infty} e^{f(x) - g(x)} = 0$. Then, by definition, $e^{g(x)}$ grows faster than $e^{f(x)}$.
        c.  In order from slowest growing to fastest growing (left to right) we have: $x^{e}$, $x^{\ln(x)}$, $2^{x}$, $x^{x}$, and $e^{x^2}$.

    12. $1$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Since the circumference of the unit circle is $2 \pi$ metres, and both particles travel at $1$ m/s, we see that $P$ and $Q$ will complete one full loop (period of motion) over the time interval $[0, 2\pi]$, and that they must have started at the point $(1, 0)$.

        Let $X_P(t)$ and $Y_P(t)$ describe the $x$ and $y$ positions, respectively, of point $P$, and let $X_Q(t)$ and $Y_Q(t)$ do the same for point $Q$.

        Since $P$ remains on the unit circle after the first loop, and its speed does not change, its period of motion remains at $2\pi$ seconds and so

        $$
        \begin{align*} X_P(t) &= \cos(t) \\ Y_P(t) &= \sin(t) \end{align*}
        $$

        since the sine and cosine functions have a period of $2 \pi$.

        Since particle $Q$ flies off the circle vertically at a speed of $1$ m/s after one full loop (at $t = 2\pi$), its motion must be described by piecewise functions

        $$
        X_Q(t) = \begin{cases} \cos(t) & 0 \leq t \leq 2\pi \\ 1 & t \geq 2\pi \end{cases}
        $$

        and

        $$
        Y_Q(t) = \begin{cases} \sin(t) & 0 \leq t \leq 2\pi \\ t - 2\pi & t \geq 2\pi \end{cases}
        $$

        Observe that both of these functions are continuous since their pieces are continuous functions and the limits of these pieces are equal and defined at $t = 2\pi$.

        For $t \geq 2\pi$, let $g(t)$ be the distance between particles $P$ and $Q$. Using the distance formula,

        $$
        \begin{align*} g(t) &= d_{PQ} \\ &= \sqrt{ \big( X_P(t) - X_Q(t) \big)^2 + \big(Y_P(t) - Y_Q(t) \big)^2 } \\ &= \sqrt{ \big( \cos(t) - 1 \big)^2 + \big(\sin(t) - \left(t - 2\pi \right) \big)^2 } \end{align*}
        $$

        Finding the derivative is simpler if we remove the square root by first squaring $g(t)$. Doing so, and then using implicit differentiation on both sides with respect to $t$, gives

        $$
        \begin{align*} \left[ g(t) \right]^2 &= \big( \cos(t) - 1 \big)^2 + \big(\sin(t) - \left(t - 2\pi \right) \big)^2 \\ \left[ \big( g(t) \big)^2 \right]' &= \left[ \big( \cos(t) - 1 \big)^2 + \big(\sin(t) - \left(t - 2\pi \right) \big)^2 \right]' \\ 2g(t) \cdot g'(t) &= -2\sin(t)\big( \cos(t) - 1 \big) + 2 \big( \sin(t) - (t - 2\pi) \big) \cdot \big( \cos(t) - 1 \big) \\ g(t) \cdot g'(t) &= -\sin(t)\big( \cos(t) - 1 \big) + \big( \sin(t) - (t - 2\pi) \big) \cdot \big( \cos(t) - 1 \big) \\ &= -\sin(t)\cos(t) + \sin(t) + \big( \sin(t) - t + 2\pi \big) \cdot \big( \cos(t) - 1 \big) \\ &= -\sin(t)\cos(t) + \sin(t) + \sin(t)\cos(t) - \sin(t) - t\cos(t) + t + 2\pi\cos(t) - 2\pi \\ &= -t\cos(t) + t + 2\pi\cos(t) - 2\pi \\ &= t \big( 1 - \cos(t) \big) + 2\pi \big( \cos(t) - 1 \big) \\ &= t \big( 1 - \cos(t) \big) - 2\pi \big( 1 - \cos(t) \big) \\ &= \big( 1 - \cos(t) \big) \big( t - 2\pi \big) \\ \end{align*}
        $$

        Thus,

        $$
        \begin{align*}g'(t) &= \dfrac{\big( 1 - \cos(t) \big) \big( t - 2\pi \big)}{g(t)} \\g'(t) &= \dfrac{\big( 1 - \cos(t) \big) \big( t - 2\pi \big)}{\sqrt{ \big( \cos(t) - 1 \big)^2 + \big( \sin(t) - (t - 2\pi) \big)^2}} \\\end{align*}
        $$

        Since $\sin(3\pi) = 0$ and $\cos(3\pi) = -1$,

        $$
        \begin{align*} g'(3\pi) &= \dfrac{\big( 1 - \cos(3\pi) \big) \big( 3\pi - 2\pi \big)}{\sqrt{ \big( \cos(3\pi) - 1 \big)^2 + \big( \sin(3\pi) - (3\pi - 2\pi) \big)^2}} \\ &= \dfrac{(2)(\pi)}{\sqrt{ (-2)^2 + \big( 0 - (\pi) \big)^2}} \\ &= \dfrac{(2)(\pi)}{\sqrt{ (-2)^2 + (-\pi)^2}} \\ &= \dfrac{2\pi}{\sqrt{ 4 + \pi^2}} \\ &\approx 0.453 \end{align*}
        $$

        Therefore, the particles are moving apart at a speed of approximately $0.453$ m/s at $t = 3\pi$ seconds.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $x$ and $y$ are acute angles, we may draw an acute right angled triangle, as shown:

            ![Right angled triangle with sides a, b, and c (hypotenuse) and one acute angle labelled x, opposite side b](../../../assets/cemc/calculus-and-vectors/b5eb7e37-solution4a-triangle.png)

            From the diagram, $\cot(x) = \dfrac{a}{b}$; since $\cot(x) = \tan(y)$, then $\tan(y) = \dfrac{a}{b}$. Thus $y$ must be the other acute angle, with side $a$ as its opposite side. Then $x + y = \dfrac{\pi}{2}$, since the third angle is a right angle. Rearranging, $y = \dfrac{\pi}{2} - x$ is the curve defined by the implicit relation.

            Alternatively, one could note that $\cos(x) = \sin \left( \dfrac{\pi}{2} - x \right)$ and $\sin(x) = \cos\left( \dfrac{\pi}{2} - x \right)$. Then,

            $$
            \begin{align*} \tan(y) &= \cot(x) \\ &= \dfrac{\cos(x)}{\sin(x)} \\ &= \dfrac{\sin{\left( \frac{\pi}{2} - x \right)}}{\cos{\left( \frac{\pi}{2} - x \right)}} \\ &= \tan{\left( \frac{\pi}{2} - x \right)} \end{align*}
            $$

            Thus, $y = \dfrac{\pi}{2} - x$.

            The sketch of the function is as shown.

            ![Graph of y=(Pi/2) - x](../../../assets/cemc/calculus-and-vectors/a4ad01a5-answer-solution4a.png)

        b.  Note that $\sin(2x) = 2\sin(x)\cos(x)$. Then,

            $$
            \begin{align*} \sin(2x) &= 2y\sin(x) \\ 2\sin(x)\cos(x) &= 2y\sin(x) \\ 2\sin(x)\cos(x) - 2y\sin(x) &= 0 \\ \sin(x)\left( \cos(x) - y \right) &= 0 \\ \end{align*}
            $$

            Thus, all $(x, y)$ which satisfy $\sin(2x) = 2y\sin(x)$ must also satisfy $\sin(x)\left( \cos(x) - y \right) = 0$. More specifically, they must satisfy either

            $$
            \sin(x) = 0 \tag{1}
            $$

            or

            $$
            \cos(x) - y = 0 \tag{2}
            $$

            Condition $(1)$ is satisfied when $x = k\pi, k \in \mathbb{Z}$, which corresponds to vertical lines occurring at integer multiples of $\pi$ along the $x$-axis.

            Condition $(2)$ is satisfied when $y = \cos(x)$, which corresponds to the curve of the cosine function.

            These results produce the following graph:

            ![Graph of y=cos(x) and x=kPi, for any integer k](../../../assets/cemc/calculus-and-vectors/b5f9768b-answer-solution4b.png)

        c.  Since $e^x$ is a monotone increasing function, $e^{A} = e^{B}$ if and only if $A = B$. In particular, if $e^{8x^2y} = e^{y^4}$, then $8x^2y = y^4$. Rearranging gives $y^4 - 8x^2y = 0$, or $y \left( y^3 - 8x^2 \right) = 0$. This equation is satisfied when $y = 0$, or when $y^3 = 8x^2$.

            The solution $y = 0$ defines a horizontal line along the $x$-axis. Solving the equation $y^3 = 8x^2$ for $y$ defines the curve $y = \left( 8x^2 \right)^{\frac{1}{3}} = 2x^{\frac{2}{3}}$. The graph of the implicitly defined curves are shown.

            ![Graph of y=2x^(2/3) and y=0](../../../assets/cemc/calculus-and-vectors/26757b42-answer-solution4c.png)

        d.  Raising both sides of the equation as a power with base $e$ gives

            $$
            \begin{align*} e^{\ln\left( y^2 \right)} &= e^{\ln(4) + 2\sin(\pi x)} \\ y^2 &= e^{\ln(4)}e^{2\sin(\pi x)} \\ y^2 &= 4e^{2\sin(\pi x)} \\ y^2 &= 4\left( e^{\sin(\pi x)} \right)^2 \\ y &= \pm 2e^{\sin(\pi x)} \\ \end{align*}
            $$

            This defines two curves, $y = 2e^{\sin(\pi x)}$ and $y = -2e^{\sin(\pi x)}$. The graph is as shown.

            ![Graph of y=2e^(sin(Pix)) and y=-2e^(sin(Pix))](../../../assets/cemc/calculus-and-vectors/48276760-answer-solution4d.png)

        e.  <!-- -->

            i.  The linear solution to $x \ln(y) = y\ln(x)$ (or the equivalent $x^y = y^x$) occurs when $y = x$.

            ii. Since interchanging $x$ and $y$ in $x \ln(y) = y\ln(x)$ does not change the equation, interchanging the $x$ and $y$ coordinates of any solution to the equation will result in another valid solution. Hence, all solutions must be symmetric about the line $y = x$.

            iii. The equation $x\ln(y) = y\ln(x)$ can be rewritten as $\dfrac{\ln(x)}{x} = \dfrac{\ln(y)}{y}$ for $x \gt 0$ and $y \gt 0$.

                From the graph, we see that $P$ lies on the line $y = x$, so $(a, a)$ are the coordinates of $P$ for some $a \gt 1$. If $a \gt 1$, then $\dfrac{\ln(a)}{a} = k \gt 0$. From the graph, we see that $P$ is the only point in the region $x \gt 1$ for which there is a unique value of $y$ for a given value of $x$. Thus, we must have $\dfrac{\ln(a)}{a} = k = \frac{1}{e} \gt 0$. This occurs when $a = e$, so the coordinates of $P$ must be $(e, e)$.

                To see why the second, non-linear solution cannot meet the lines $x = 1$ or $y = 1$, suppose on the contrary that it could. If it touched $x = 1$ at some point $(1, b)$, ($b \neq 1$ since $(1, 1)$ is a point on the linear solution), then $\dfrac{\ln(1)}{1} = \dfrac{\ln(b)}{b}$.

                But $\dfrac{\ln(1)}{1} = 0$, and there is only one solution to $\dfrac{\ln(x)}{x} = 0$, hence $b \neq 1$ cannot be a solution. Thus, the second, non-linear solution cannot meet $x = 1$. A similar argument shows that it also cannot touch $y = 1$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Substituting,

            $$
            \begin{align*} F(0) &= \dfrac{\mu W}{\mu \sin(0) + \cos(0)} \\ &= \dfrac{\mu W}{\mu (0) + 1} \\ &= \mu W \end{align*}
            $$

            and

            $$
            \begin{align*}F\left( \dfrac{\pi}{2} \right) &= \dfrac{\mu W}{\mu \sin{\left( \frac{\pi}{2} \right)} + \cos{\left( \frac{\pi}{2} \right)}} \\&= \dfrac{\mu W}{\mu (1) + 0} \\&= W \end{align*}
            $$

            In the first case, $\theta = 0$ implies that we are pulling the child and toboggan horizontally, so we will not have to deal with the force of gravity. However, there will be some friction between the sled and the snow, so some non-zero force is still required (since $\mu \gt 0$).

            In the second case, $\theta = \frac{\pi}{2}$ implies that we are pulling the child and toboggan vertically upwards, so we will not have to deal with the force of friction, since we are not actually moving the sled along the snow. However, we will have to deal with the opposing force of gravity, and have to apply a force equal to the combined weight of the child and toboggan, i.e., $W$.

        b.  Consider the denominator of $F(\theta)$, $\mu \sin(\theta) + \cos(\theta)$. Equating it to $0$,

            $$
            \begin{align*} 0 &= \mu \sin(\theta) + \cos(\theta) \\ -\cos(\theta) &= \mu \sin(\theta) \\ \tan(\theta) &= -\frac{1}{\mu} \\ \end{align*}
            $$

            Since $\mu \gt 0$, then $-\tfrac{1}{\mu} \lt 0$; since $\tan(\theta) \gt 0$ on $\left[ 0, \tfrac{\pi}{2} \right]$, then there are no solutions. Hence, $\mu \sin(\theta) + \cos(\theta) \neq 0$ for $\theta \in \left[ 0, \tfrac{\pi}{2} \right]$.

            Taking the derivative,

            $$
            F'(\theta) = -\dfrac{\mu W \left( \mu \cos(\theta) - \sin(\theta) \right)}{\left( \mu \sin(\theta) + \cos(\theta) \right)^2}
            $$

            Since $\mu \sin(\theta) + \cos(\theta) \neq 0$, the denominator of $F'(\theta)$ will never be $0$, so critical points occur only when the numerator is $0$, and possibly at the boundary points of the interval $\left[ 0, \tfrac{\pi}{2} \right]$.

            The numerator of $F'(\theta)$ is $0$ when $\mu \cos(\theta) - \sin(\theta) = 0$. Solving for $\theta$ gives the critical value $\theta^{*} = \tan^{-1}{\left( \mu \right)}$.

            To evaluate $F(\theta^{*}) = F \left( \tan^{-1}{\left( \mu \right)} \right)$, consider the right triangle shown: ![Right triangle with sides mu, sqrt(1+mu^2), 1, angle theta star adjacent to side 1](../../../assets/cemc/calculus-and-vectors/9d864762-solution6b-triangle.png)\
            From the diagram, we see

            $$
            \begin{align*} \tan(\theta^{*}) &= \mu \\ \theta^{*} &= \tan^{-1}{(\mu)} \\ \sin(\theta^{*}) &= \dfrac{\mu}{\sqrt{1 + \mu^2}} \\ \cos(\theta^{*}) &= \dfrac{1}{\sqrt{1 + \mu^2}} \end{align*}
            $$

            Thus,

            $$
            \begin{align*} F(\theta^{*}) &= \dfrac{\mu W}{\mu \sin(\theta^{*}) + \cos(\theta^{*})} \\ &= \frac{\mu W}{\mu \left( \dfrac{\mu}{\sqrt{1 + \mu^2}} \right) + \dfrac{1}{\sqrt{1 + \mu^2}}} \\ &= \dfrac{\mu W}{\left( \dfrac{1 + \mu^2}{\sqrt{1 + \mu^2}} \right)} \\ &= \dfrac{\mu W}{\sqrt{1 + \mu^2}} \end{align*}
            $$

            From part a), $F(0) = \mu W$ and $F \left( \dfrac{\pi}{2} \right) = W$. Since $0 \lt \mu \lt 1$, $\sqrt{1 + \mu^2} \gt 1$ and so $\dfrac{1}{\sqrt{1 + \mu^2}} \lt 1$. It follows that

            $$
            F(\theta^{*}) = \dfrac{\mu W}{\sqrt{1 + \mu^2}} \lt \mu W \lt W
            $$

            Thus, $F(\theta^{*}) = \dfrac{\mu W}{\sqrt{1 + \mu^2}}$ is an absolute minimum of $F$ and $F\left( \dfrac{\pi}{2} \right) = W$ is an absolute maximum. This can be seen in the example graph of $F(\theta)$ shown, where $\mu = 0.6$ and $W = 1$.\
            ![Graph of F(theta) = 0.6/(0.6sin(theta) + cos(theta))](../../../assets/cemc/calculus-and-vectors/e8e7e9bc-solution6b.png)

        c.  The value of $F$ that is easiest for the person pulling the toboggan is the absolute minimum value of $F$. From part b), this value is $\dfrac{\mu W}{\sqrt{1 + \mu^2}}$.

        d.  The force applied by the puller has both a vertical and horizontal component. Since the toboggan is being pulled horizontally, it is only the horizontal component of the force that causes the motion.

            Since the toboggan is pulled at an angle $\theta$ to the horizontal with a force of magnitude $F(\theta)$, the horizontal component of the force will be $F_h(\theta) = F(\theta) \cos(\theta)$. Newton's laws of motion state that the net force applied to an object equals the product of its mass and its acceleration. This also applies to the horizontal and vertical components of the force, so the horizontal force exerted on the toboggan equals the product of its mass and its horizontal acceleration.

            Thus, to ensure the child has the fastest ride, we must maximize the horizontal acceleration. This occurs when the horizontal component of the force, $F_h(\theta) = F(\theta)\cos(\theta)$, is maximized.

            Taking the derivative of the horizontal force component,

            $$
            \begin{align*} \left[ F(\theta) \cos(\theta) \right] &= F'(\theta)\cos(\theta) - F(\theta)\sin(\theta) \\ &= \left( \dfrac{-\mu W \big( \mu \cos(\theta) - \sin(\theta) \big)}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \right) \cos(\theta) - \left( \dfrac{\mu W}{\mu \sin(\theta) + \cos(\theta)} \right)\sin(\theta) \\ &= \left( \dfrac{-\mu W \big( \mu \cos(\theta) - \sin(\theta) \big) \cos(\theta)}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \right) - \left( \dfrac{\mu W \sin(\theta)}{\mu \sin(\theta) + \cos(\theta)} \right) \\ &= \left( \dfrac{-\mu^2 W \cos^2(\theta) + \mu W \sin(\theta)\cos(\theta)}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \right) - \left( \dfrac{\mu W \sin(\theta) \big( \mu \sin(\theta) + \cos(\theta) \big)}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \right) \\ &= \left( \dfrac{-\mu^2 W \cos^2(\theta) + \mu W \sin(\theta)\cos(\theta)}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \right) - \left( \dfrac{\mu^2 W \sin^2(\theta) + \mu W \cos(\theta)\sin(\theta)}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \right) \\ &= \dfrac{-\mu^2 W \big( \cos^2(\theta) + \sin^2(\theta) \big)}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \\ &= -\dfrac{\mu^2 W}{\big( \mu \sin(\theta) + \cos(\theta) \big)^2} \end{align*}
            $$

            Since we already showed that the denominator cannot be $0$ in part b), and the numerator is non-zero, $F_h(\theta)$ has no critical points. Then it will attain its extremes at $\theta = 0$ and $\theta = \frac{\pi}{2}$.

            At $\theta = 0$, $F_h(0) = F(0) \cos(0) = F(0) = \mu W$ and at $\theta = \frac{\pi}{2}$, $F_h \left( \frac{\pi}{2} \right) = F(0) \cos{\left( \frac{\pi}{2} \right)} = 0$.

            Therefore, the maximum possible horizontal force is applied when $\theta = 0$. This corresponds to a perfectly horizontal pull where the rope is pulled parallel to the ground. (In practice, it would be very difficult to achieve this perfect horizontal pull.)

    7.  There is no solution provided for this question.

    8.  Let $R$ denote the radius of the circular pond and let $v$ denote your rowing speed. Then your jogging speed will be $\dfrac{3v}{2}$.

        Let $f(\theta)$ represent the total time taken for the entire trip, where $\theta = \angle{PAB}$ from the diagram. Note that this definition includes all three cases:

        <!-- -->

        -   $\theta = 0$ corresponds to rowing across the pond directly to $B$.
        -   $\theta = \dfrac{\pi}{2}$ corresponds to running across the edge of the pond the entire way.
        -   $\theta \in \left( 0, \dfrac{\pi}{2} \right)$ corresponds to all mixed journeys involving rowing and running.

        Thus, the domain of $f$ is the interval $\left[ 0, \tfrac{\pi}{2} \right]$.

        Now, $f(\theta) = \text{(time spent rowing)} + \text{(time spent jogging)}$. Since $\text{time} = \dfrac{\text{distance}}{\text{speed}}$,

        $$
        \begin{align*} f(\theta) &= \left( \dfrac{\text{row distance}}{\text{row speed}} \right) + \left( \dfrac{\text{jog distance}}{\text{jog speed}} \right) \\ &= \dfrac{\text{row distance}}{v} + \dfrac{\text{jog distance}}{\left( \tfrac{3v}{2} \right)} \\ &= \frac{1}{v} \left[ \left( \text{row distance} \right) + \tfrac{2}{3}\left( \text{jog distance} \right) \right] \end{align*}
        $$

        Note that the right-hand side of the equation is a division of distance by velocity, which will result in units of time, as expected.

        Consider the simplified diagram shown:\
        ![Line AB,midpoint O, point P not on AB, triangle AOP, AP=d, angle PAO = theta, arc PB](../../../assets/cemc/calculus-and-vectors/a4cb9cc1-solution8.png)\
        Since $AB$ is a diameter, and $P$ lies on the circumference of the circle, then $\angle{APB} = \dfrac{\pi}{2}$. Furthermore, as $A$ is an endpoint of a diameter, $\angle{POB} = 2\angle{PAB}$ since it is a central angle subtending the same arc as $\angle{PAB}$.

        Let $d$ represent the length of $AP$, which will be the row distance of the journey. Then arc $PB$ will be the jog distance.

        Since $\triangle{APB}$ is right-angled,

        $$
        \begin{align*} \cos(\theta) &= \dfrac{AP}{AB} \\ &= \dfrac{d}{2R} \\ \end{align*}
        $$

        Thus, the row distance is $d = 2R\cos(\theta)$.

        Arc $AB$ is subtended by the angle $\angle{POB} = 2\theta$, so the jog distance will be $R\left( \angle{POB} \right) = R(2\theta) = 2R\theta$. Thus,

        $$
        \begin{align*} f(\theta) &= \frac{1}{v} \left[ \left( \text{row distance} \right) + \frac{2}{3} \left( \text{jog distance} \right) \right] \\ &= \frac{1}{v} \left[ \big( 2R\cos(\theta) \big) + \frac{2}{3} \big( 2R\theta \big) \right] \\ &= \frac{2R}{v} \left[ \cos(\theta) + \frac{2}{3} \theta \right] \end{align*}
        $$

        Taking the derivative with respect to $\theta$ to find the critical values,

        $$
        \begin{align*} f'(\theta) &= \left[ \frac{2R}{v} \left[ \cos(\theta) + \tfrac{2}{3} \theta \right] \right]' \\ 0 &= \frac{2R}{v} \left[ -\sin(\theta) + \tfrac{2}{3} \right] \\ 0 &= -\sin(\theta) + \tfrac{2}{3} \\ \sin(\theta) &= \tfrac{2}{3} \end{align*}
        $$

        we see that $\theta = \sin^{-1}{\left( \frac{2}{3} \right)} \approx 0.73$ is the only critical value.

        Now that we have the critical values, we need to compare the values of $f(\theta)$ at the critical value and endpoints.

        $$
        \begin{align*} f(0) &= \frac{R}{v}\left[ \sqrt{2 - 2\cos(\pi - 2(0))} + \frac{4}{3}(0) \right] \\ &= \frac{2R}{v} \\ f\left( \frac{\pi}{2} \right) &= \frac{R}{v}\left[ \sqrt{2 - 2\cos\left(\pi - 2\left( \frac{\pi}{2} \right)\right)} + \frac{4}{3}\left( \frac{\pi}{2} \right) \right] \\ &= \frac{R}{v}\left[ \frac{2\pi}{3} \right] \\ &\approx \frac{2.09}{v} \\ f(0.73) &= \frac{R}{v}\left[ \sqrt{2 - 2\cos{(\pi - 2\left( 0.73 \right))}} + \frac{4}{3}\left( 0.73 \right) \right] \\ &\approx \frac{2.46R}{v} \end{align*}
        $$

        Therefore, $\theta = 0$ minimizes the total time, so you should choose to row directly across the pond to $B$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  We must show that $v(t) = \dfrac{mg}{k} \left( 1 - e^{-\frac{kt}{m}} \right)$ satisfies the differential equation

            $$
            m \dfrac{dv}{dt} = mg - kv
            $$

            First, calculating $\dfrac{dv}{dt}$,

            $$
            \begin{align*} \dfrac{d}{dt} \left[ \frac{mg}{k} \left( 1 - e^{-\frac{kt}{m}} \right) \right]' &= \frac{mg}{k} \left[ \left( \frac{k}{m} \right) e^{-\frac{kt}{m}} \right] \\ \dfrac{dv}{dt} &= ge^{-\frac{kt}{m}} \end{align*}
            $$

            Substituting $\dfrac{dv}{dt}$ into the left-hand side (LHS) of the differential equation,

            $$
            \begin{align*} m \dfrac{dv}{dt} &= m \left( ge^{-\frac{kt}{m}} \right) \\ &= mg e^{-\frac{kt}{m}} \\ &= \text{LHS} \end{align*}
            $$

            Substituting $v(t) = \dfrac{mg}{k} \left( 1 - e^{-\frac{kt}{m}} \right)$ into the right-hand side (RHS) of the differential equation,

            $$
            \begin{align*} mg - kv &= mg - k\left[ \tfrac{mg}{k} \left( 1 - e^{-\frac{kt}{m}} \right) \right] \\ &= mg - mg \left( 1 - e^{-\frac{kt}{m}} \right) \\ &= mg \left[ 1 - \left( 1 - e^{-\frac{kt}{m}} \right) \right] \\ &= mg e^{-\frac{kt}{m}} \\ &= \text{RHS} \end{align*}
            $$

            Thus, $\text{LHS} = \text{RHS}$. Furthermore, note that $v(0) = \frac{mg}{k} \left( 1 - e^0 \right) = 0$, which satisfies the given initial condition.

            Therefore, $v(t) = \dfrac{mg}{k} \left( 1 - e^{-\frac{kt}{m}} \right)$ satisfies the differential equation.

        b.  Since $k$ and $m$ are constants with $k, m \gt 0$, $\displaystyle \lim_{t \to \infty} e^{-\frac{kt}{m}} = 0$, so

            $$
            \lim_{t \to \infty} v(t) = \lim_{t \to \infty} \frac{mg}{k} \left( 1 - e^{-\frac{kt}{m}} \right) = \dfrac{mg}{k} \left( 1 - 0 \right) = \dfrac{mg}{k}
            $$

            Physically, this can be interpreted as saying that if the falling body was able to fall forever, its speed would approach the limiting value $\dfrac{mg}{k}$. This is sometimes called the **terminal velocity** of the object.

        c.  If we write $v(t)$ as $v(t) = \dfrac{mg\left( 1 - e^{-\frac{kt}{m}} \right)}{k}$, note that as $k \to 0^{+}$, the numerator goes to

            $$
            \lim_{k \to 0^{+}} mg\left( 1 - e^{-\frac{kt}{m}} \right) = mg( 1 - 1 ) = 0
            $$

            and the denominator goes to

            $$
            \lim_{k \to 0^{+}} k = 0
            $$

            This gives an indeterminate form of “$\frac{0}{0}$”, so we may apply l'Hospital's rule (keeping in mind we are differentiating with respect to $k$).

            $$
            \begin{align*} \lim_{k \to 0^{+}} v(t) &= \lim_{k \to 0^{+}} \dfrac{mg \left( 1 - e^{-\frac{kt}{m}} \right)}{k} \\ &= \lim_{k \to 0^{+}} \dfrac{\left[ mg \left( 1 - e^{-\frac{kt}{m}} \right) \right]'}{[k]'} \\ &= \lim_{k \to 0^{+}} \dfrac{mg \left( \tfrac{t}{m} \right)\left( e^{-\frac{kt}{m}} \right)}{1} \\ &= \lim_{k \to 0^{+}} gt \left( e^{-\frac{kt}{m}} \right) \\ &= gt \end{align*}
            $$

            This describes the speed of an object which is accelerating at $g$ m/s after $t$ seconds have elapsed. Physically, this makes sense — a free-falling object with no air resistance will have an acceleration of $g$ since there are no forces opposing its motion, caused by the force of gravity. Observe that the initial condition $v(0) = 0$ is still valid.

    11. There is no solution provided for this question.

    12. We begin by expressing both $x$ and $y$ in terms of $\theta$.

        From the original diagram,\
        ![Diagram from question](../../../assets/cemc/calculus-and-vectors/806ed376-exercise-solution12.png)\
        note that $CP = CQ$ since they are both radii of the circle. Then $\triangle{CPQ}$ is isosceles, and $\angle{RPC} = \angle{RQC}$.

        Now, since $OP$ and $OQ$ are tangents, $\angle{OPC} = \angle{OQC} = \dfrac{\pi}{2}$; since $\angle{RPC} = \angle{RQC}$, $\angle{OPR} = \angle{OQR}$. Thus, $\triangle{ORP} \cong \triangle{ORQ}$ and $PR = QR$.

        It follows that $\triangle{PRC} \cong \triangle{QRC}$, by $\text{SAS}$. As a result, $\angle{PCR} = \angle{QCR}$; since $\theta = \angle{PCQ} = \angle{PCR} + \angle{QCR}$, we have $\angle{PCR} = \angle{QCR} = \dfrac{\theta}{2}$.

        Note that, since $PQ$ is a line, $\pi = \angle{PRQ} = \angle{PRC} + \angle{QRC}$. Hence $\angle{PRC} = \angle{QRC} = \dfrac{\pi}{2}$ and so $R$ must lie on line $OC$.

        This gives the triangle shown below.

        ![Triangle POC, angle OPC is a right angle, OC=y+r, PC=r, angle PCO = theta/2](../../../assets/cemc/calculus-and-vectors/104ffa9a-solution12-2.png)

        From the diagram, $\cos{\left( \dfrac{\theta}{2} \right)} = \dfrac{PC}{OC} = \dfrac{r}{y + r}$. Rearranging for $y$,

        $$
        \begin{align*} \cos{\left( \frac{\theta}{2} \right)} &= \dfrac{r}{y + r} \\ y + r &= \dfrac{r}{\cos{\left( \frac{\theta}{2} \right)}} \\ y &= r\sec{\left( \frac{\theta}{2} \right)} - r \\ y &= r \left[ \sec{\left( \frac{\theta}{2} \right)} - 1 \right] \end{align*}
        $$

        To obtain an expression for $x$, note that in the original diagram, $x = r - RC$, and that in the triangle diagram, $RC = r\cos{\left( \dfrac{\theta}{2} \right)}$. Thus,

        $$
        x = r - r\cos{\left( \frac{\theta}{2} \right)} = r\left( 1 - \cos{\left( \frac{\theta}{2} \right)} \right)
        $$

        Dividing the expressions for $x$ and $y$,

        $$
        \begin{align*} \dfrac{x}{y} &= \dfrac{1 - \cos{\left( \tfrac{\theta}{2} \right)}}{\sec{\left( \tfrac{\theta}{2} \right)} - 1} \\ &= \dfrac{1 - \cos{\left( \tfrac{\theta}{2} \right)}}{\dfrac{1}{\cos{\left( \tfrac{\theta}{2} \right)}} - 1} \\ &= \dfrac{1 - \cos{\left( \tfrac{\theta}{2} \right)}}{\dfrac{1 - \cos{\left( \tfrac{\theta}{2} \right)}}{\cos{\left( \tfrac{\theta}{2} \right)}}}\\ &= \cos{\left( \tfrac{\theta}{2} \right)} \end{align*}
        $$

        Therefore,

        $$
        \lim_{\theta \to 0} \frac{x}{y} = \lim_{\theta \to 0} \cos{\left( \tfrac{\theta}{2} \right)} = \cos(0) = 1
        $$
