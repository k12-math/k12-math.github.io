---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/368"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Application

## Exercises

1.  *Integral Play*

    Each of the following indefinite integrals can be found by using a suitable substitution or integration by parts. In some cases, algebraic simplification may also be necessary (e.g., long division, rationalizing terms, or a trigonometric identity).

    <!-- -->

    a.  $\displaystyle \int \cos^{3}(x) ~ dx$
    b.  $\displaystyle \int \dfrac{a^x}{b^x} ~ dx$, with $a, b \gt 0$ and $a \neq b$
    c.  $\displaystyle \int \dfrac{1}{\sqrt{x + 2}+ \sqrt{x - 2}} ~ dx$
    d.  $\displaystyle \int \dfrac{1}{1 + \sin(x)} ~ dx$
    e.  $\displaystyle \int e^{e^x + x} ~ dx$
    f.  $\displaystyle \int \dfrac{3x^2 + 2x + 1}{x + 1} ~ dx$
    g.  $\displaystyle \int \ln\big( \cos(x) \big) \tan(x) ~ dx$
    h.  $\displaystyle \int x^{p - 1} \ln(x) ~ dx$
    i.  $\displaystyle \int \dfrac{1}{1 - e^{-x}} ~ dx$
    j.  $\displaystyle \int \sec^{3}(x) ~ dx$
    k.  $\displaystyle \int \cos{\big( \ln(x) \big)} ~ dx$
    l.  $\displaystyle \int \dfrac{x}{1 + \sin(x)} ~ dx$

2.  *Pre-Newtonian Laws*

    Long before Newton developed his laws of motion, a simple rule for computing distance in terms of velocity and time was used for a body falling straight downwards under the force of gravity.

    If an object's initial velocity at time $t = 0$ is $v(0) = v_0 \gt 0$, and its final velocity at time $t = T$ is $v(T) = v_f \gt v_0$, then $s$, the distance fallen after $T$ seconds, was calculated as

    $$
    s = \dfrac{v_0 + v_f}{2} T
    $$

    <!-- -->

    a.  Suppose that $v'(t) = g$, where $g$ is a constant value. Make a sketch of $v(t)$ versus $t$ for $0 \leq t \leq T$ which illustrates that if $v'(t) = g$, then the rule $s = \dfrac{v_0 + v_f}{2}$ is accurate. Interpret the distance fallen, $s$, as an area $A$ using your sketch for $v(t)$.
    b.  Make a second sketch to illustrate that if $v'(t)$ increases over $0 \lt t \lt T$, then this pre-Newtonian rule will over-estimate the true value of $s$ for the same value of $v_0$ and $v_f$.

3.  *A Balancing Act*

    Consider the integral function $F_a(x) = \displaystyle \int_{a}^{x} \left( 1 - \left \lvert t - 1 \right \rvert \right) ~ dt$. For each of the following values of $a$, determine the values of $x$ for which the function $F_a(x)$ is zero.

    <!-- -->

    a.  $a = 1$
    b.  $a = -1$
    c.  $a = 0$
    d.  $a = -c$ for some constant $c \gt 1$ (Hint: a careful sketch of the integrand will be helpful.)

4.  *No Effort Needed!*

    <!-- -->

    a.  Use a suitable substitution to show that

        $$
        \displaystyle c \int_{a}^{b} f(cx) ~ dx = \int_{ca}^{cb} f(x) ~ dx
        $$

        for any real constant $c$.

    b.  ![Circle of radius 1 centred at origin. Quarter of circle in quadrant 1 highlighted.](../../../assets/cemc/calculus-and-vectors/70f0e67c-exercise4b-1.png)

        The area $A_c$ enclosed by the circle $x^2 + y^2 = 1$ is equal to $\pi$. As an integral, this can be expressed by noting that the portion of the circle in the first quadrant can be modelled using the function $y = \sqrt{1 - x^2}$, giving the total area as

        $$
        A_c = 4 \int_{0}^{1} \sqrt{1 - x^2} ~ dx = \pi
        $$

        since the circle is symmetric about both axes (as shown in the diagram.)

        ![Ellipse centred at origin with width a and height b. Quarter of ellipse in quadrant 1 highlighted.](../../../assets/cemc/calculus-and-vectors/f3355cad-exercise4b-2.png)

        In a similar manner, the area enclosed by the ellipse $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ can be expressed as

        $$
        A_e = 4b \int_{0}^{a} \sqrt{1 - \dfrac{x^2}{a^2}} ~ dx
        $$

        by noting that the portion of the ellipse in the first quadrant can be modelled using the function $y = b\sqrt{1 - \dfrac{x^2}{a^2}}$ and observing that the ellipse is symmetric about both axes.

        Without directly evaluating the integral, find the area of $A_e$.

5.  *Unexpectedly...*

    Use a suitable substitution to prove each of the following results.\
    Hint: Remember that the variable in a definite integral is just a “dummy”, i.e., $\displaystyle \int_{a}^{b} f(x) ~ dx = \int_{a}^{b} f(t) ~ dt$.

    <!-- -->

    a.  If $f(t)$ is continuous on $[0, 1]$, then $\displaystyle \int_{0}^{1} f(1 - t) ~ dt = \int_{0}^{1} f(t) ~ dt$.
    b.  If $f(t)$ is continuous on $\left[0, \frac{\pi}{2} \right]$, then $\displaystyle \int_{0}^{\tfrac{\pi}{2}} f\big(\cos{(t)}\big) ~ dt = \int_{0}^{\tfrac{\pi}{2}} f\big(\sin{(t)}\big) ~ dt$.
    c.  If $F(x) = \displaystyle \int_{e}^{x} \dfrac{1}{\ln{(t)}} ~ dt$ and $G(x) = \displaystyle \int_{1}^{x} \dfrac{e^u}{u} du$, then $G(x) = F(e^x)$ for all $x \geq 1$.

6.  *Reduction, but not in value...*

    Repeated use of integration by parts often simplifies integrals such as $\displaystyle \int x^n e^{-x} ~ dx$, which depend on an integer $n$. This process can sometimes be expressed more concisely by a *reduction formula*. For example, if $\displaystyle I_n = \int x^n e^{-x} ~ dx$, then it can be shown that $I_n = -x^n e^{-x} + n I_{n-1}$.

    <!-- -->

    a.  Find a simple reduction formula for $\displaystyle I_n = \int \big( \ln(x) \big)^n ~ dx$, $n \geq 1$. Use it to evaluate $\displaystyle \int_{1}^{e} \big( \ln(x) \big)^3 ~ dx$.

    b.  Suppose that $C_n = \displaystyle \int_{0}^{\tfrac{\pi}{2}} \cos^n(x) ~ dx$ for $n = 0, 1, 2, \ldots$.

        Show that $C_n = \left( \dfrac{n - 1}{n} \right) C_{n - 2}$ for $n \geq 2$, and hence evaluate $\displaystyle \int_{0}^{\tfrac{\pi}{2}} \cos^4(x) ~ dx$.

7.  *“Right” On!*

    For $f(x) = \sin^{2}(x)$ on the interval $0 \leq x \leq \pi$, the Riemann sums $M_3$, $L_4$, and $R_6$ are each equal to $\frac{\pi}{2}$.

    <!-- -->

    a.  Write down the general form of the right Riemann sum $R_{2n}$ $(n \geq 1)$ for $f(x) = \sin^2(x)$ on $[0, \pi]$.
    b.  Show that $\displaystyle \sum_{k = 1}^{2n} \cos{\left( \frac{k\pi}{n} \right)} = 0$.
    c.  Use the result from part b) to show that $R_{2n} = \frac{\pi}{2}$ for any $n \geq 1$.
    d.  What is the value of $\displaystyle \int_{0}^{\pi} f(x) ~ dx$?

8.  *Gleaning Info on Integral Functions*

    <!-- -->

    a.  Consider the integral function $F(x) = \displaystyle \int_{0}^{x} \dfrac{\sin{(t)}}{t + 1} ~ dt$.

        <!-- -->

        i.  Explain why the integrand $f(t) = \dfrac{\sin{(t)}}{t + 1}$ satisfies the inequality

            $$
            \dfrac{-1}{t + 1} \leq f(t) \leq \dfrac{1}{t + 1}
            $$

            for all $t \geq 0$.

        ii. Carefully sketch the graphs of $y = \dfrac{-1}{t + 1}$ and $y = \dfrac{1}{t + 1}$ on the same axes for $0 \leq t \leq 4\pi$ along with the graph $y = f(t)$. Indicate any points where $f(t) = 0$, $f(t) = \dfrac{1}{t + 1}$, or $f(t) = \dfrac{-1}{t + 1}$.

        iii. Use your graph to give an intuitive explanation of why $F(2\pi) \gt 0$ and $F(4\pi) \gt 0$.

        iv. Use the result from part iii) to give an intuitive explanation of why $F(x) \gt 0$ for all $x \gt 0$.

    b.  Many integral functions cannot be expressed in terms of elementary functions such as those we study in calculus. Consider, for example,

        $$
        F(x) = \int_{0}^{x} t^2 e^{-t^2} ~ dt
        $$

        <!-- -->

        i.  Show that $F$ passes through $(0, 0)$ and that it is an odd function, i.e., $F(-x) = -F(x)$.
        ii. Find any critical points of $F(x)$ and any points of inflection.
        iii. Show that $0 \leq F(1) \leq \frac{1}{3}$. (Hint: Compare $F(1)$ to a simpler integral.)
        iv. Make a qualitative sketch of $y = F(x)$.

9.  *When and Why: Trignometric Substitutions*

    Many of the integrals of interest which can occur in applications will contain expressions of the form

    <!-- -->

    i.  $\sqrt{a^2 - x^2}$ or
    ii. $\sqrt{a^2 + x^2}$.

    which can yield integrable forms when trigonometric substitutions are performed. (Note that we may assume $a \gt 0$ since $a^2 = (-a)^2$.)

    Substituting $x = a\sin(\theta)$ into the first form gives

    $$
    \begin{align*} \sqrt{a^2 - x^2} &= \sqrt{a^2 - a^2\sin^2(\theta)} \\ &= \left\lvert a \right\rvert \sqrt{1 - \sin^2(\theta)} \\ &= \left\lvert a \right\rvert \sqrt{\cos^2(\theta)} \\ &= \left\lvert a \right\rvert \left\lvert \cos(\theta) \right\rvert \\ &= a \left\lvert \cos(\theta) \right\rvert & \text{since }a \gt 0 \end{align*}
    $$

    If we restrict $\theta$ to be between $-\frac{\pi}{2}$ and $\frac{\pi}{2}$, then $\cos(\theta) \geq 0$, and hence

    $$
    \sqrt{a^2 - x^2} = a \left\lvert \cos(\theta) \right\rvert = a \cos(\theta)
    $$

    Similarly, substituting $x = a\tan(\theta)$ into the second form, where $-\frac{\pi}{2} \lt \theta \lt \frac{\pi}{2}$, yields

    $$
    \begin{align*} \sqrt{a^2 + x^2} &= \sqrt{a^2 + a^2\tan^2(\theta)} \\ &= \left\lvert a \right\rvert \sqrt{1 + \tan^2(\theta)} \\ &= \left\lvert a \right\rvert \sqrt{\sec^2(\theta)} \\ &= \left\lvert a \right\rvert \left\lvert \sec(\theta) \right\rvert \\ &= a \sec(\theta) \end{align*}
    $$

    since $a \gt 0$, and $\sec(\theta) \gt 0$ in $\left( -\frac{\pi}{2}, \frac{\pi}{2} \right)$.

    <!-- -->

    a.  Use the appropriate trigonometric substitution(s) to evaluate the following integrals.

        <!-- -->

        i.  $\displaystyle \int \dfrac{1}{\sqrt{1 + x^2}} ~ dx$
        ii. $\displaystyle \int \dfrac{x + 1}{\sqrt{4 - x^2}} ~ dx$
        iii. $\displaystyle \int_{\tfrac{1}{2}}^{1} \dfrac{\sqrt{1 - x^2}}{x} ~ dx$
        iv. $\displaystyle \int_{0}^{3} \frac{x^3}{\left( x^2 + 9 \right)^{\frac{3}{2}}} ~ dx$

    b.  The formula for the area $A$ of a circle with radius $r$ is $A = \pi r^2$. This can be shown in the following manner:

        <!-- -->

        i.  Imagine a circle of radius $r$ centred at the origin as a region enclosed by two curves. Explain why the area of the circle is given by

            $$
            A = 2 \int_{-r}^{r} \sqrt{r^2 - x^2} ~ dx
            $$

        ii. Evaluate the integral from part i) to confirm that $A = \pi r^2$. (Hint: The identity $\cos^2(\theta) = \frac{1}{2} \big( 1 + 2 \cos(\theta) \big)$ may be useful.)

10. *Definitely Improper*

    The definition of $\displaystyle \int_{a}^{b} f(x) ~ dx$ assumes that $[a, b]$ is a finite interval. However, in many applications (both theoretical and physical), it is important to consider what happens to certain phenomena over intervals of (effectively) infinite size, such as great distances between heavenly bodies or very long stretches of time.

    To help mathematically analyze these situations, the *improper integral*

    $$
    \int_{a}^{\infty} f(x) ~ dx := \lim_{b \to \infty} \int_{a}^{b} f(x) ~ dx
    $$

    was defined as a natural way of extending the definite integral to the infinite interval $[a, \infty)$.

    Note that the symbol “$:=$” does not mean “equal to”; instead, it means “is defined to be.”

    If the limit on the right exists, we say that the integral on the left **exists**; otherwise, it does not exist.

    <!-- -->

    a.  Determine whether each of the following improper integrals exist.

        <!-- -->

        i.  $\displaystyle \int_{0}^{\infty} x^2 e^{-x} ~ dx$
        ii. $\displaystyle \int_{1}^{\infty} \dfrac{\ln(t)}{t} ~ dt$
        iii. $\displaystyle \int_{1}^{\infty} \dfrac{1}{x^p} ~ dx$ for $p \gt 0$

    b.  There is exactly one value of the constant $k$ for which the improper integral

        $$
        \int_{0}^{\infty} \left( \dfrac{2x}{x^2 + 1} - \dfrac{k}{x + 1} \right) ~ dx
        $$

        exists\. Find the required antiderivative, determine the value of $k$, and evaluate the integral for that value of $k$.

    c.  Let $A(x)$ be the area between $y = 0$ and $y = t^{-2}e^{-\frac{1}{t}}$ for $1 \leq t \leq x$.

        <!-- -->

        i.  Find an expression for $A(x)$ by evaluating a suitable definite integral having $x$ as the upper limit.
        ii. Determine whether $\displaystyle \lim_{x \to \infty} A(x)$ exists, and interpret this result.

    d.  To propel a rocket of mass $m$ radially outward from the Earth's surface, work must be done against the force of gravity.

        If $r$ measures the distance from the centre of the Earth to the rocket, then the work required to move it from the surface (located at a distance $r = R_e$ from the centre) outward to $r = b$ is given by

        $$
        W(b) = k \int_{R_e}^{b} \dfrac{1}{r^2} ~ dr
        $$

        where $k$ is a positive constant with $k = GmM_e$. (Note: $G$ is the universal gravitational constant, $m$ is the mass of the rocket, and $M_e$ is the mass of the Earth.)

        <!-- -->

        i.  Find a closed form expression for $W(b)$. (I.e., express it without using an integral.)

        ii. The work required to enable the rocket to escape Earth's gravity is given by

            $$
            \displaystyle \lim_{b \to \infty} W(b)
            $$

            i.e., the amount needed to send the rocket infinitely far away from the centre of the Earth.

            If all of this energy must come from (i.e., be equal to) the initial kinetic energy $\frac{1}{2}mv_0^2$, determine the value of the *escape velocity*, $v_0$.

11. *Extension: Introducing Hyperbolic Trigonometric Functions*

    Two linear combinations of exponential functions occur so often in physical applications that it is convenient to define them as functions.

    Specifically, we define

    $\cosh(x) := \dfrac{e^x + e^{-x}}{2}$

    and

    $\sinh(x) := \dfrac{e^x - e^{-x}}{2}$

    which are known as the hyperbolic cosine and hyperbolic sine functions, respectively.

    <!-- -->

    a.  Verify the following properties of the hyperbolic trigonometric functions:

        <!-- -->

        i.  $\cosh^{2}(x) - \sinh^{2}(x) = 1$
        ii. $\cosh(x)$ is an even function and $\sinh(x)$ is an odd function
        iii. $\dfrac{d}{dx} \Big( \cosh(x) \Big) = \sinh(x)$ and $\dfrac{d}{dx} \Big( \sinh(x) \Big) = \cosh(x)$

    b.  Sketch the graphs of $y = \cosh(x)$, $y = \sinh(x)$, and $y = \frac{1}{2}e^x$ on the same axes. What is the role of the graph of $\frac{1}{2}e^x$ in relation to the graph of the two hyperbolic trignometric functions?

    c.  Cables suspended between supports play many important roles, such as in suspension bridges, telecommunication lines, and so on.

        Basic physical principles reveal, in particular, that a cable of density $\rho$, hanging under its own weight between two supports, assumes the shape $y(x)$ satisfying the relation

        $$
        \dfrac{d^2y}{dx^2} = a \sqrt{1 + \left( \dfrac{dy}{dx} \right)^2}
        $$

        with the positive constant $a = \dfrac{\rho g}{T_h}$, where $g$ is the gravitational acceleration and $T_h$ is the tension in the cable at its lowest point.

        <!-- -->

        i.  Show that $y(x) = \frac{1}{a}\cosh{(ax)} + C$ satisfies this equation for any constant $C$. Such a curve is called a *caternary*.

        ii. A cable has a length of $80$ metres and is suspended between two supports of equal height, $60$ metres apart. If the cable assumes a form whose shape can be described by the curve $y = \frac{1}{a} \cosh{(ax)}$, show that $40a = \sinh{(30a)}$.

            Find an approximate value for $a$ using Newton's method by using a starting value of $a_0 = 0.1$. Hence, find an approximate height for the supports.

            Hint: The length of the curve $y = f(x)$ for $a \leq x \leq b$ is given by $L = \displaystyle \int_{a}^{b} \sqrt{1 + \big( f'(x) \big)^2} ~ dx$.

    d.  An architectural arch is to be constructed of the form $y = h - a \cosh{(bx)}$, where $y = 0$ represents ground level. The arch is to be $100$ m high at the centre ($x = 0$), and $200$ m wide at ground level. At the points where the arch meets the ground, the slope of the tangent line to the arch has a magnitude of $3$.

        Show that $a$ and $b$ must satisfy $\left( 1 + \dfrac{100}{a} \right)^2 - \dfrac{9}{a^2b^2} = 1$.

        Suppose some other construction needs dictate that $b = 0.01$. Find $a$ and $h$ in this case and obtain an equation for the arch.

    e.  ![](../../../assets/cemc/calculus-and-vectors/cd0056e8-exercise11e-1.png)

        The familiar trigonometric functions $\cos(\theta)$ and $\sin(\theta)$ are defined in terms of the relationship between the points on the unit circle $x^2 + y^2 = 1$ and the angle $\theta$, measured counterclockwise from the positive $x$-axis to the segment $OP$, where $O$ is the origin and $P$ is the point $( \cos(\theta), \sin(\theta) )$.

        Recall that the formula for the area of a sector of measure $\theta$ (measured in radians) in a circle of radius $r$ is given by $A = \frac{1}{2} r^2 \theta$. Noting that $r = 1$ in a unit circle gives $\theta = 2A$, after rearranging.

        Thus, we may think of the coordinates of $P(x, y)$ as $x = \cos(\theta) = \cos{(2A)}$ and $y = \sin(\theta) = \sin{(2A)}$.

        There is an analogous set of functions for hyperbolas. Such functions also describe the coordinates of a point on the hyperbola in terms of a suitably defined area $A$.

        ![](../../../assets/cemc/calculus-and-vectors/142609d6-exercise11e-2.png)

        Specifically, consider a “unit” hyperbola with equation $x^2 - y^2 = 1$. Let $O$ be the origin, $P\left( x_0, y_0 \right)$ be a point on the hyperbola, and $Q \left( x_0, 0 \right)$ a point on the $x$-axis directly below $P$. Define $A$ to be the area between the $x$-axis, the hyperbola, and line segment $OP$, as shown in the diagram. Then,

        $$
        \begin{align*} A &= \left( \text{area}~\triangle{OPQ} \right) - \left( \text{area under}~y = \sqrt{x^2 - 1} \right) \\ &= \frac{1}{2} x_0 y_0 - \int_{x = 1}^{x = x_0} \sqrt{x^2 - 1} ~ dx \end{align*}
        $$

        For the analogy with the circle to hold, we claim that $x_0 = \cosh{(2A)}$ and $y_0 = \sinh{(2A)}$. To verify this, proceed as follows:

        <!-- -->

        i.  Show that $\dfrac{d}{dx} \left( \dfrac{x}{2} \sqrt{x^2 - 1} - \dfrac{1}{2} \ln{\left( x + \sqrt{x^2 - 1} \right)} \right) = \sqrt{x^2 - 1}$, for $x \gt 1$.

        ii. Use the result from i) to show that $2A = \ln(x_0 + y_0)$, given that $y_0 = \sqrt{x_0^2 - 1}$.

        iii. Assuming that $x_0 \geq 1$ and $y_0 \geq 0$, verify that

            $$
            \cosh{(2A)} = \frac{1}{2} \left( e^{2A} + e^{-2A} \right) = x_0
            $$

            and

            $$
            \sinh{(2A)} = \frac{1}{2} \left( e^{2A} - e^{-2A} \right) = y_0
            $$

            to complete the analogy with the trigonometric functions used to describe the circle.

??? success "Answers"

    1.  In the following answers, $c$ is assumed to be an arbitrary real constant.

        <!-- -->

        a.  $\sin(x) - \dfrac{\sin^3(x)}{3} + c$

        b.  $\dfrac{a^x}{b^x \left( \ln(a) - \ln(b) \right)} + c$

        c.  $\dfrac{1}{6} \left[ \left( x + 2 \right)^{\frac{3}{2}} - \left( x - 2 \right)^{\frac{3}{2}} \right] + c$

        d.  $\tan(x) - \sec(x) + c$

        e.  $e^{e^{x}} + c$

        f.  $\frac{3}{2}x^2 - x + 2 \ln{\left\lvert x + 1 \right\rvert} + c$

        g.  $-\dfrac{1}{2} \big[ \ln{\big(\cos(x) \big)} \big]^2 + c$

        h.  $\dfrac{x^p}{p} \left[ \ln(x) - \dfrac{1}{p} \right] + c$ if $p \neq 0$

            $\dfrac{1}{2} \big( \ln(x) \big)^2 + c$ if $p = 0$

        i.  $\ln{\left\lvert e^x - 1 \right\rvert} + c$

        j.  $\dfrac{1}{2} \big[ \sec(x)\tan(x) + \ln{\left\lvert \sec(x) + \tan(x) \right\rvert} \big] + c$

        k.  $\dfrac{x}{2} \big[ \cos\left( \ln(x) \right) + \sin\left( \ln(x) \right) \big] + c$

        l.  $x \left[ \tan(x) - \sec(x) \right] + \ln{\left\lvert \cos(x) \right\rvert} + \ln{\left\lvert \sec(x) + \tan(x) \right\rvert} + c$

    2.  <!-- -->

        a.  ![](../../../assets/cemc/calculus-and-vectors/89af9fef-answer-solution2a.png)

            The value of $s$ is equal to the area of $A$, the trapezoidal region formed by the points $(0, 0)$, $\left(0, v_0\right)$, $(T, 0)$, and $\left( T, v_f \right)$, as shown.

        b.  ![](../../../assets/cemc/calculus-and-vectors/42a696f2-answer-solution2b.png)

            The value of $s$ is equal to the area of $A'$, the region formed between the curve $v(t)$ and the $t$-axis. The curve $v(t)$ is concave upwards, passing through $\left( 0, v_0 \right)$ and $\left( T, v_f \right)$, and is strictly less than $y = gt + v_0$ for $0 \leq t \leq T$.

    3.  <!-- -->

        a.  $x = -1, 1, 3$
        b.  $x = -1, 1, 3$
        c.  $x = 0, 2 + \sqrt{2}$
        d.  $x = -c, 2 + \sqrt{2 - c^2}$ for $c \gt 1$

    4.  <!-- -->

        a.  See solutions.
        b.  $\pi ab$

    5.  <!-- -->

        a.  Let $u = 1 - t$
        b.  Let $u = \dfrac{\pi}{2} - t$
        c.  Let $u = \ln(t)$

    6.  <!-- -->

        a.  Reduction formula is $I_n = x \big( \ln(x) \big)^n - nI_{n - 1}$; the value of the definite integral is $6 - 2e$
        b.  $\dfrac{3\pi}{16}$

    7.  <!-- -->

        a.  $\displaystyle R_{2n} = \sum_{k = 1}^{2n} \sin^2{\left( \frac{k\pi}{2n} \right)} \frac{\pi}{2n}$
        b.  Proof.
        c.  Proof.
        d.  $\dfrac{\pi}{2}$

    8.  <!-- -->

        a.  <!-- -->

            i.  See solutions.

            ii. The graphs of $y = \dfrac{1}{t + 1}$, $y = - \dfrac{1}{t + 1}$, and $y = f(t) = \dfrac{\sin{(t)}}{t + 1}$ are plotted below for $0 \leq t \leq 4\pi$.

                ![1 over open t+1 close is positive, concave up and decreasing. negative 1 open t+1 close is negative, concave down and increasing. f(t) oscillates between these.](../../../assets/cemc/calculus-and-vectors/82018f46-answer-solution8aii.png)

                $f(t)$ intersects $y = \dfrac{1}{t + 1}$ at the points $t = \dfrac{\pi}{2}$ and $\dfrac{5\pi}{2}$.

                $f(t)$ intersects $y = -\dfrac{1}{t + 1}$ at the points $t = \dfrac{3\pi}{2}$ and $\dfrac{7\pi}{2}$.

                $f(t)$ intersects $y = 0$ at the points $t = 0, \pi, 2\pi, 3\pi,$ and $4\pi$.

            iii. See solutions.

            iv. See solutions.

        b.  <!-- -->

            i.  Proof; see solutions.

            ii. Critical point at $(0, 0)$; points of inflection at $x = -1, 0, 1$

            iii. Proof; see solutions.

            iv. $F(x)$ will be concave up on $(-\infty, -1)$ and $(0, 1)$, and concave down on $(-1, 0)$ and $(1, \infty)$; points of inflection at $-1, 0, 1$ with critical point at $(0, 0)$

                ![F of x is equal to the integral from 0 to x of t squared times e to the power of negative t squared dt](../../../assets/cemc/calculus-and-vectors/69e86e22-answer-solution8biv.png)

    9.  <!-- -->

        a.  <!-- -->

            i.  $\ln{\left\lvert \sqrt{1 + x^2} + x \right\rvert} + c$
            ii. $\arcsin{\left( \dfrac{x}{2} \right)} - \sqrt{4 - x^2} + c$
            iii. $\ln{\left( 2 + \sqrt{3} \right)} - \dfrac{\sqrt{3}}{2}$
            iv. $3 \left[ \sqrt{2} + \dfrac{1}{\sqrt{2}} - 2 \right]$

        b.  <!-- -->

            i.  Proof.
            ii. Proof.

    10. <!-- -->

        a.  <!-- -->

            i.  Exists and is equal to $2$.
            ii. Does not exist.
            iii. Exists for $p \gt 1$ and is equal to $\dfrac{1}{p - 1}$; does not exist otherwise.

        b.  The antiderivative is $\ln{\left\lvert \dfrac{x^2 + 1}{(x + 1)^k} \right\rvert}$; $k = 2$; the value of the integral is $0$

        c.  <!-- -->

            i.  $A(x) = \dfrac{1}{e^{\frac{1}{x}}} - \dfrac{1}{e}$
            ii. $\displaystyle \lim_{x \to \infty} A(x) = 1 - \frac{1}{e}$; this implies a finite area results from a region of infinite width

        d.  <!-- -->

            i.  $W(b) = k \left( \dfrac{1}{R_e} - \dfrac{1}{b} \right)$
            ii. $v_0 = \sqrt{\dfrac{2GM_e}{R_e}} = \sqrt{\dfrac{2\left( 6.674 \times 10^{-11} \right)\left( 5.972 \times 10^{24} \right)}{\left( 6.371 \times 10^6 \right)}} \approx 40~270$ km/h

    11. <!-- -->

        a.  <!-- -->

            i.  Proof.
            ii. Proof.
            iii. Proof.

        b.  $y = \dfrac{1}{2}e^x = \dfrac{1}{2} \left( \cosh(x) + \sinh(x) \right)$, i.e., the average of the two functions, as shown below: ![Graph of cosh(x) above one-half e to the power of x and sinh(x) below one-half e to the power of x](../../../assets/cemc/calculus-and-vectors/198fea81-answer11b.png) Note how both $\cosh(x)$ and $\sinh(x)$ approach $\frac{1}{2} e^x$ asymptotically as $x \to \infty$.

        c.  <!-- -->

            i.  Proof.
            ii. $a \approx 0.045$; the height of each post is approximately $45.7$ metres

        d.  If $b = 0.01$, then $a = 400$ and $h = 500$

        e.  <!-- -->

            i.  Proof.
            ii. Proof.
            iii. Proof.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $v'(t) = g$, then $v(t) = gt + c$ after integrating, for some constant $c$. The initial velocity is given as $v(0) = v_0$, so $c = v_0$. Thus, $v(t) = gt + v_0$. The graph will therefore be a line passing through $(0, v_0)$ with slope $g$.

            At $t = T$, the object attains its velocity $v(T) = v_f$. By the properties of definite integrals, the distance travelled, $s$, will be the area of the shaded region under $v(t) = gt + v_0$ from $0$ to $T$, labelled as $A$ in the graph below. This region forms a trapezoid with vertices at $(0, 0)$, $(0, v_0)$, $(T, v_f)$, and $(T, 0)$.

            ![](../../../assets/cemc/calculus-and-vectors/89af9fef-answer-solution2a.png)

            The area $s$ of this trapezoid equals the average of the lengths of its parallel sides, $\dfrac{v_0 + v_f}{2}$, multiplied by the perpendicular distance between those sides, $T$. This gives

            $$
            A = \left( \dfrac{v_0 + v_f}{2} \right)T = s
            $$

            as was set out to be shown.

        b.  If $v'(t)$ is increasing on $0 \lt t \lt T$, then $v''(t)$ is positive on that interval and hence $v(t)$ is concave up on $(0, T)$. It follows that the curve $v(t)$ must lie *below* the line segment connecting $(0, v_0)$ and $(T, v_f)$, as shown in the diagram.

            ![](../../../assets/cemc/calculus-and-vectors/42a696f2-answer-solution2b.png)

            The region $A'$ under the curve $v(t)$ is similar to the trapezoidal region $A$ in part a), except the topmost side is now curved and concave up. Thus, $A'$ will have strictly *less* area than $A$. Since $A$ is equal to the pre-Newtonian calculation, $A$ will be an overestimate of the true value, $A'$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Note that if $c = 0$, then $\displaystyle c \int_{a}^{b} f(cx) ~ dx = 0$. Furthermore, $ca = cb = 0$, so $\displaystyle \int_{ca}^{cb} f(x) ~ dx = \int_{0}^{0} f(x) ~ dx = 0$. Thus, the equality holds if $c = 0$.

            If $c \neq 0$, let $u = cx$. Then $du = c ~ dx$, so $dx = \frac{1}{c} ~ du$. Also, when $x = a$, $u = ca$, and when $x = b$, $u = cb$. This gives

            $$
            \begin{align*} c \int_{x = a}^{x = b} f(cx) ~ dx &= c \int_{u = ca}^{u = cb} f(u) \frac{1}{c} ~ du \\ &= \int_{u = ca}^{u = cb} f(u) ~ du \\ &= \int_{ca}^{cb} f(u) ~ du \end{align*}
            $$

            Note that $u$ is just a dummy variable; it makes no difference if we "relabel" it as $x$. Therefore,

            $$
            c \int_{a}^{b} f(cx) ~ dx = \int_{ca}^{cb} f(u) ~ du = \int_{ca}^{cb} f(x) ~ dx
            $$

            as desired.

        b.  Let $u = \dfrac{x}{a}$. Then $du = \dfrac{1}{a} ~ dx$, so $dx = a ~ du$. When $x = 0$, $u = 0$, and when $x = a$, $u = 1$. Therefore,

            $$
            \begin{align*} A_e &= 4b \int_{x = 0}^{x = a} \sqrt{1 - \dfrac{x^2}{a^2}} ~ dx \\ &= 4b \int_{u = 0}^{u = 1} \left(\sqrt{1 - u^2} \right)a ~ du \\ &= 4ab \int_{u = 0}^{u = 1} \sqrt{1 - u^2} ~ du \\ &= 4ab \int_{x = 0}^{x = 1} \sqrt{1 - x^2} ~ dx & \text{dummy variable} \\ &= ab \left( 4 \int_{x = 0}^{x = 1} \sqrt{1 - x^2} ~ dx \right) \\ &= ab A_c & \text{given in question} \\ &= \pi ab \\ \end{align*}
            $$

            Alternatively, note that $u = \dfrac{1}{a} x$ and let $f(x) = \sqrt{1 - x^2}$. Then,

            $$
            \begin{align*} A_e &= 4b \int_{0}^{a} \sqrt{1 - \dfrac{x^2}{a^2}} ~ dx \\ &= 4b \int_{0}^{a} \sqrt{1 - \left( \frac{1}{a} x \right)^2} ~ dx \\ &= 4b \int_{0}^{a} f\left( \frac{1}{a} x \right) ~ dx \\ &= 4ab \left( \frac{1}{a} \int_{0}^{a} f\left( \frac{1}{a} x \right) ~ dx \right) \\ &= 4ab \int_{0}^{1} f\left( x \right) ~ dx & \text{from part a) with } c = \frac{1}{a} \\ &= 4ab \left( \frac{\pi}{4} \right) & \text{quarter area of unit circle} \\ &= \pi ab \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Let $u = \big( \ln(x) \big)^n$ and $dv = dx$. Then $du = \big( \ln(x) \big)^{n - 1} \left( \dfrac{n}{x} \right) ~ dx$ and $v = x$. Using integration by parts,

            $$
            \begin{align*} \int \big( \ln(x) \big)^n ~ dx &= x \big( \ln(x) \big)^n - \left[ \int x \big( \ln(x) \big)^{n-1} \left( \frac{n}{x} \right) ~ dx \right] \\ &= x \big( \ln(x) \big)^n - n \int \big( \ln(x) \big)^{n-1} ~ dx \\ I_n &= x \big( \ln(x) \big)^n - n I_{n - 1} \end{align*}
            $$

            Note that $\displaystyle I_0 = \int \big( \ln(x) \big)^0 ~ dx = \int 1 ~ dx = x + c$, and that $\displaystyle \int \big( \ln(x) \big)^3 ~ dx = I_3$. Then,

            $$
            \begin{align*} I_3 &= x \big( \ln(x) \big)^3 - 3 I_2 \\ &= x \big( \ln(x) \big)^3 - 3 \left[ x \big( \ln(x) \big)^2 - 2 I_1 \right] \\ &= x \big( \ln(x) \big)^3 - 3x \big( \ln(x) \big)^2 + 6 I_1 \\ &= x \big( \ln(x) \big)^3 - 3x \big( \ln(x) \big)^2 + 6 \big[ x \ln(x) - I_0 \big] \\ &= x \big( \ln(x) \big)^3 - 3x \big( \ln(x) \big)^2 + 6x \ln(x) - 6I_0 \\ &= x \big( \ln(x) \big)^3 - 3x \big( \ln(x) \big)^2 + 6x \ln(x) - 6(x + c) \\ &= x \big( \ln(x) \big)^3 - 3x \big( \ln(x) \big)^2 + 6x \ln(x) - 6x + d \end{align*}
            $$

            where $d = 6c$. This constant will cancel out, however, when evaluating the definite integral.

            Doing so, we see

            $$
            \begin{align*} \int_{1}^{e} \big( \ln(x) \big)^3 ~ dx &= \left[ \int \big( \ln(x) \big)^3 ~ dx \right]_{1}^{e} \\ \int_{1}^{e} \big( \ln(x) \big)^3 ~ dx &= \Big[ I_3 \Big]_{1}^{e} \\ \int_{1}^{e} \big( \ln(x) \big)^3 ~ dx &= \Big[ x \big( \ln(x) \big)^3 - 3x \big( \ln(x) \big)^2 + 6x \ln(x) - 6x + d \Big]_{1}^{e} \\ &= \left[ e - 3e + 6e - 6e + d \right] - \left[ 0 + 0 + 0 - 6 + d \right] \\ &= 6 - 2e \end{align*}
            $$

        b.  Note that $\cos^{n}(x) = \cos^{n-2}(x) \cos^2(x) = \cos^{n-2}(x)\left( 1 - \sin^2(x) \right)$. Since $n \geq 2$, then $n - 2 \geq 0$. Therefore,

            $$
            \begin{align*} C_n &= \int_{0}^{\tfrac{\pi}{2}} \cos^{n}(x) ~ dx \\ &= \int_{0}^{\tfrac{\pi}{2}} \cos^{n - 2}(x) \left( 1 - \sin^2(x) \right) ~ dx \\ &= \int_{0}^{\tfrac{\pi}{2}} \left( \cos^{n - 2}(x) - \cos^{n-2}(x)\sin^2(x) \right) ~ dx \\ &= \int_{0}^{\tfrac{\pi}{2}} \cos^{n - 2}(x) ~ dx - \int_{0}^{\frac{\pi}{2}} \cos^{n-2}(x) \sin^2(x) ~ dx \\ C_n &= C_{n - 2} - \int_{0}^{\frac{\pi}{2}} \cos^{n-2}(x) \sin^2(x) ~ dx, \qquad n - 2 \geq 0 \tag{1} \end{align*}
            $$

            Using integration by parts for the integral on the right hand side, set $u = \sin(x)$ and $dv = \cos^{n - 2}(x) \sin(x) ~ dx$. Then $du = \cos(x) ~ dx$ and $v = -\dfrac{\cos^{n-1}(x)}{n - 1}$, giving

            $$
            \begin{align*} \int_{0}^{\tfrac{\pi}{2}} \cos^{n-2}(x) \sin^2(x) ~ dx &= \left[ -\dfrac{\sin(x)\cos^{n-1}(x)}{n - 1} \right]_{0}^{\tfrac{\pi}{2}} + \dfrac{1}{n - 1} \left[ \int \cos^n(x) ~ dx \right]_{0}^{\tfrac{\pi}{2}} \\ &= 0 + \dfrac{1}{n - 1} \left[ \int \cos^n(x) ~ dx \right]_{0}^{\tfrac{\pi}{2}} \\ &= \dfrac{1}{n - 1} C_{n} \tag{2} \end{align*}
            $$

            Substituting $(2)$ into $(1)$ gives

            $$
            C_n = C_{n - 2} - \dfrac{1}{n - 1}C_n
            $$

            Rearranging to solve for $C_n$, we see that

            $$
            \displaystyle \int_{0}^{\tfrac{\pi}{2}} \cos^{n}(x) ~ dx = C_n = \dfrac{n - 1}{n} C_{n - 2}
            $$

            as desired.

            Note that $\displaystyle C_0 = \int_{0}^{\tfrac{\pi}{2}} \cos^0(x) ~ dx = \frac{\pi}{2}$. We may now use our reduction formula to solve for $C_4 = \displaystyle \int_{0}^{\tfrac{\pi}{2}} \cos^4(x) ~ dx$:

            $$
            \begin{align*} C_4 &= \frac{3}{4} C_2 & \text{by reduction formula} \\ C_4 &= \frac{3}{4} \left( \frac{1}{2} C_0 \right) & \text{by reduction formula} \\ C_4 &= \frac{3}{4} \left( \frac{\pi}{4} \right) & \left( C_0 = \frac{\pi}{2} \right) \\ C_4 &= \frac{3\pi}{16} \end{align*}
            $$

            Therefore, $\displaystyle \int_{0}^{\tfrac{\pi}{2}} \cos^4(x) ~ dx = \dfrac{3\pi}{16}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  <!-- -->

            i.  Since $t \geq 0$, then $0 \lt \dfrac{1}{t + 1}$.

                Then, since $-1 \leq \sin(t) \leq 1$, it follows that $-\dfrac{1}{t + 1} \leq \dfrac{\sin(t)}{t + 1} \leq \dfrac{1}{t + 1}$.

            ii. Note that $f(t) = \dfrac{\sin(t)}{t + 1} = 0$ on $0 \leq t \leq 4\pi$ when $\sin(t) = 0$. Thus, $f(t) = 0$ at $t = 0, \pi, 2\pi, 3\pi,$ and $4 \pi$.

                Now, $f(t) = \dfrac{\sin(t)}{t + 1} = \dfrac{1}{t + 1}$ on $0 \leq t \leq 4\pi$ when $\sin(t) = 1$. This occurs at $t = \dfrac{\pi}{2}$ and $\dfrac{5\pi}{2}$.

                Similarly, $f(t) = \dfrac{\sin(t)}{t + 1} = \dfrac{-1}{t + 1}$ on $0 \leq t \leq 4\pi$ when $\sin(t) = -1$. This occurs at $t = \dfrac{\pi}{2}$ and $\dfrac{5\pi}{2}$.

                The graph of this is shown below. Note that $\dfrac{1}{t + 1}$ is positive, concave up, and decreasing, $-\dfrac{1}{t + 1}$ is negative, concave down, and increasing, and $f(t) = \dfrac{\sin(t)}{t + 1}$ oscillates between $\pm \dfrac{1}{t + 1}$.

                ![](../../../assets/cemc/calculus-and-vectors/82018f46-answer-solution8aii.png)

            iii. From the graph, it can be seen that for $k = 0$ or $1$, $f(t)$ is positive between $\big( 2k\pi, (2k + 1)\pi \big)$, thus the contribution to the integral $F(x)$ will be positive. Likewise, for $k = 0$ or $1$, $f(t)$ is negative between $\big( (2k + 1)\pi, (2k + 2)\pi \big)$, thus the contribution to the integral $F(x)$ will be negative.

                Note that the area of the region between $f(t)$ and the $t$-axis over the interval $(0, \pi)$ is greater than the area of the region between $f(t)$ and the $t$-axis over the interval $(\pi, 2\pi)$.

                Thus, the net contribution to the integral $F(2\pi) = \displaystyle \int_{0}^{2\pi} f(t) ~ dt$ will be positive. Hence, $F(2\pi) \gt 0$.

                Similarly, the area of the region between $f(t)$ and the $t$-axis over the interval $(2\pi, 3\pi)$ is greater than the area of the region between $f(t)$ and the $t$-axis over the interval $(3\pi, 4\pi)$, so the net contribution will be positive.

                Therefore,

                $$
                F(4\pi) = \int_{0}^{4\pi} f(t) ~ dt = \underbrace{\int_{0}^{2\pi} f(t) ~ dt}_{\gt 0} + \underbrace{\int_{2\pi}^{4\pi} f(t) ~ dt}_{\gt 0} \gt 0
                $$

            iv. Continuing the analysis from part iii), as $x \to \infty$ the net contributions to the area under $f(t)$ between $\big(2k\pi, 2(k + 1)\pi \big)$ will always be positive for any natural number $k$. Furthermore, for any $b \in \big(2k \pi, 2(k + 1)\pi \big)$, the net area contribution from $(2k \pi, b)$ will also be positive (as can be seen in the graph).

                Choosing any $a \gt 0$, if $a = 2(k + 1)\pi$ for some natural number $k$, then our reasoning shows that there will be an integer number of intervals of the form $\big( 2i\pi, 2(i + 1)\pi \big)$, for $0 \leq i \lt k$, which make a positive net contribution to the area.

                If $a$ is between $2k\pi$ and $2(k + 1)\pi$ for some $k$, then the net contributions to the area will be the sum of the positive contributions from the intervals $\big( 2i\pi, 2(i + 1)\pi \big)$, $0 \leq i \leq k - 1$, plus the contribution from $(2k\pi, b)$, which is also positive. Hence, the overall contribution will still be positive.

                Therefore, by the informal geometric argument we just gave, $F(a)$, the integral of $f(t)$ from $0$ to $a$, will always be positive.

        b.  <!-- -->

            i.  Since $F(x) = \displaystyle \int_{0}^x t^2e^{-t^2} ~ dt$, at $x = 0$, $F(0) = \displaystyle \int_{0}^{0} t^2e^{-t^2} ~ dt = 0$, by the properties of definite integrals (the upper and lower bounds are equal).

                Therefore, $\big(0, F(0) \big) = (0, 0)$ lies on the curve of $F(x)$.

                Let $u = -t$. Then, $t = -u$ and $dt = (-1) ~ du$. Also, when $t = 0$, $u = 0$, and when $t = -x$, $u = x$. This gives

                $$
                \begin{align*} F(-x) &= \int_{0}^{-x} t^2 e^{-t^2} ~ dt \\ &= \int_{0}^{x} (-u)^2 e^{-(-u)^2} (-1)~du \\ &= -\int_{0}^{x} u^2 e^{-u^2} ~ du \\ &= -\int_{0}^{x} t^2 e^{-t^2} ~ dt & \text{dummy variable} \\ &= -F(x) \end{align*}
                $$

                and therefore shows that $F(x)$ is odd.

            ii. Note that $e^{-x^2} \gt 0$ for all $x$ and so is continuous everywhere. By the Fundamental Theorem of Calculus, $F'(x) = x^2e^{-x^2}$. Setting this equal to $0$ to find critical values, we see that $F'(x) = 0$ when $x = 0$, which corresponds to the critical point $\big(0, F(0)\big) = (0, 0)$.

                Taking the derivative once more gives $F''(x) = 2xe^{-x^2} - 2x^3e^{-x^2} = 2xe^{-x^2} \left( 1 - x^2 \right) = 2xe^{-x^2}(1 - x)(1 + x)$. Setting this equal to $0$, $F''(x) = 0$ when $x = -1, 0,$ or $1$.

                We can use a sign chart to determine the sign of $F''(x)$ in the intervals formed by $-1$, $0$, and $1$.

                |   |   |   |   |   |
                | --- | --- | --- | --- | --- |
                |   | $x \lt -1$ | $-1 \lt x \lt 0$ | $0 \lt x \lt 1$ | $x \gt 1$ |
                | $2x$ | $-$ | $-$ | $+$ | $+$ |
                | $e^{-x^2}$ | $+$ | $+$ | $+$ | $+$ |
                | $1 - x$ | $+$ | $+$ | $+$ | $-$ |
                | $1 + x$ | $-$ | $+$ | $+$ | $+$ |
                | $F''(x)$ | $+$ | $-$ | $+$ | $-$ |

                We see that $F''(x)$ changes signs at each of these values. Therefore, $F(x)$ has points of inflection at $x = -1, 0,$ and $1$; furthermore, the point of inflection at $x = 0$ is a horizontal point of inflection since it is also a critical point.

            iii. Note that $t^2e^{-t^2} \geq 0$ on $[0, 1]$, so by the properties of definite integrals,

                $$
                F(1) = \displaystyle \int_{0}^{1} t^2 e^{-t^2} ~ dt \geq \int_{0}^{1} 0 ~ dt = 0
                $$

                Let $u = -t^2$. Then for $t \in [0, 1]$, $u \in [-1, 0]$, so $e^u \leq 1$ and thus $e^{-t^2} \leq 1$. Hence, $t^2e^{-t^2} \leq t^2$ on $[0, 1]$.

                By the properties of definite integrals,

                $$
                \begin{align*} F(1) &= \int_{0}^{1} t^2 e^{-t^2} ~ dt \\ &\leq \int_{0}^{1} t^2 ~ dt & \text{since }t^2e^{-t^2} \leq t^2 \\ &= \left[ \frac{t^3}{3} \right]_{0}^{1} \\ &= \frac{1}{3} \end{align*}
                $$

                Therefore, $0 \leq F(x) \leq \frac{1}{3}$ for $0 \leq t \leq 1$.

            iv. In part i), $F(x)$ was shown to be an odd function passing through the origin.

                In part ii), $F(x)$ was shown to have a critical point at $(0, 0)$, and points of inflection at $\big(-1, F(-1) \big), (0, 0),$ and $\big(1, F(1) \big)$. Furthermore, the tangent lines at the points of inflection located at $x = \pm 1$ have slope $F'(-1) = F'(1) = \dfrac{1}{e}$, while the tangent line at the point of inflection located at the origin is horizontal (i.e., has a slope of $0$).

                In part iii), it was shown that $0 \leq F(x) \leq \frac{1}{3}$ for $x \in [0, 1]$, so $F(x)$ will be between $-\frac{1}{3}$ and $\frac{1}{3}$ on the interval $[-1, 1]$ (since $F(x)$ is odd).

                Putting these facts together gives the qualitative sketch of $F(x)$ shown:

                ![F of x is equal to the integral from 0 to x of t squared times e to the power of negative t squared dt](../../../assets/cemc/calculus-and-vectors/69e86e22-answer-solution8biv.png)

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  <!-- -->

            i.  First, find the antiderivative for $f(x) = x^2e^{-x}$ using integration by parts.

                Let $u = x^2$ and $dv = e^{-x} ~ dx$, giving $du = 2x ~ dx$ and $v = -e^{-x} ~ dx$. Then,

                $$
                \begin{align*} \int x^2e^{-x} ~ dx &= -x^2e^{-x} + \int 2xe^{-x} ~ dx \\ &= -x^2e^{-x} + 2 \int xe^{-x} ~ dx \end{align*}
                $$

                Applying integration by parts again to $\displaystyle \int xe^{-x} ~ dx$, let $u = x$ and $dv = e^{-x} ~ dx$. Then $du = dx$ and $v = -e^{-x}$, so

                $$
                \int xe^{-x} ~ dx = -xe^{-x} - \int \left(-e^{-x} \right) ~ dx = -xe^{-x} - e^{-x}
                $$

                This gives

                $$
                \int x^2e^{-x} ~ dx = -x^2e^{-x} - 2xe^{-x} - 2e^{-x}
                $$

                By the definition of improper integrals,

                $$
                \begin{align*} \int_{0}^{\infty} x^2e^{-x} ~ dx &= \lim_{b \to \infty} \int_{0}^{b} x^2e^{-x} dx \\ &= \lim_{b \to \infty} \Big[ -x^2e^{-x} - 2xe^{-x} - 2e^{-x} \Big]_{0}^{b} \\ &= \lim_{b \to \infty} \left( -\frac{b^2}{e^b} - \frac{2b}{e^b} - \frac{2}{e^b} + 2 \right) \\ &= \lim_{b \to \infty} \left( -\frac{b^2}{e^b} \right) - \lim_{b \to \infty} \left( \frac{2b}{e^b} \right) - \lim_{b \to \infty} \left( \frac{2}{e^b} \right) + 2 \end{align*}
                $$

                where we use the fact that the limit of a sum is equal to the sum of the limits. This holds only when each individual term in the sum has a limit which exists, which is what we will now show.

                Applying l'Hospital's rule,

                $$
                \lim_{b \to \infty} -\frac{b^2}{e^b} = \lim_{b \to \infty} -\frac{2b}{e^b} = \lim_{b \to \infty} -\frac{2}{e^b} = 0
                $$

                and

                $$
                \lim_{b \to \infty} \frac{2b}{e^b} = \lim_{b \to \infty} \frac{2}{e^b} = 0
                $$

                since $e^b \to \infty$ as $b \to \infty$.

                Similarly, the third term, $\displaystyle \lim_{b \to \infty} \frac{2}{e^b}$, evaluates to $0$.

                Thus, the limits of each of the terms in the sum $-\dfrac{b^2}{e^b} - \dfrac{2b}{e^b} - \dfrac{2}{e^b} + 2$ exist.

                Therefore,

                $$
                \int_{0}^{\infty} x^2e^{-x} ~ dx = \lim_{b \to \infty} \left( -\frac{b^2}{e^b} \right) - \lim_{b \to \infty} \left( \frac{2b}{e^b} \right) - \lim_{b \to \infty} \left( \frac{2}{e^b} \right) + 2 = 2
                $$

            ii. The antiderivative of $\dfrac{\ln(t)}{t}$ is $\dfrac{\big( \ln(t) \big)^2}{2}$. Then,

                $$
                \begin{align*} \int_{1}^{\infty} \dfrac{\ln(t)}{t} ~ dt &= \lim_{b \to \infty} \int_{1}^b \dfrac{\ln(t)}{t} ~ dt \\ &= \lim_{b \to \infty} \left[ \dfrac{\big( \ln(t) \big)^2}{2} \right]_{1}^{b} \\ &= \lim_{b \to \infty} \left[ \dfrac{\big( \ln{(b)} \big)^2}{2} - 0 \right] \\ &= \lim_{b \to \infty} \left[ \dfrac{\big( \ln{(b)} \big)^2}{2} \right] \end{align*}
                $$

                which does not exist since $\ln(b) \to \infty$ as $b \to \infty$.

                Therefore, the integral does not exist.

            iii. Suppose $p = 1$. Then,

                $$
                \begin{align*} \int_{1}^{\infty} \dfrac{1}{x^p} ~ dx &= \lim_{b \to \infty} \int_{1}^{b} \dfrac{1}{x} ~ dx \\ &= \lim_{b \to \infty} \Big[ \ln(x) \Big]_{1}^{b} \\ &= \lim_{b \to \infty} \left[ \ln{(b)} - \ln(1) \right] \\ &= \lim_{b \to \infty} \left[ \ln{(b)} - 0 \right] \\ &= \lim_{b \to \infty} \ln{(b)} \end{align*}
                $$

                which is infinite and hence does not exist. Therefore, $\displaystyle \int_{1}^{\infty} \dfrac{1}{x^p} ~ dx$ does not exist when $p = 1$.

                Suppose $p \neq 1$. Then,

                $$
                \begin{align*} \int_{1}^{\infty} \dfrac{1}{x^p} ~ dx &= \lim_{b \to \infty} \int_{1}^{b} \dfrac{1}{x^p} ~ dx \\ &= \lim_{b \to \infty} \left[ \dfrac{x^{-p + 1}}{1 - p} \right]_{1}^{b} \\ &= \lim_{b \to \infty} \left[ \dfrac{b^{1 - p}}{1 - p} - \dfrac{1}{1 - p} \right] \\ &= \left( \lim_{b \to \infty} \dfrac{b^{1 - p}}{1 - p} \right) - \dfrac{1}{1 - p} \end{align*}
                $$

                If $p \gt 1$, then $p - 1 \gt 0$. Thus,

                $$
                \lim_{b \to \infty} \dfrac{b^{1 - p}}{1 - p} = \lim_{b \to \infty} \dfrac{1}{b^{p - 1} \left( 1 - p \right)} = 0
                $$

                since $b^{p - 1} \to \infty$ as $b \to \infty$, if $p - 1 \gt 0$. Hence, in this case,

                $$
                \int_{1}^{\infty} \dfrac{1}{x^p} ~ dx = \left( \lim_{b \to \infty} \dfrac{b^{1 - p}}{1 - p} \right) - \dfrac{1}{1 - p} = 0 - \dfrac{1}{1 - p} = \dfrac{1}{p - 1}
                $$

                If $0 \lt p \lt 1$, then $1 - p \gt 0$. Thus, $\displaystyle \lim_{b \to \infty} \dfrac{b^{1 - p}}{1 - p}$ does not exist since $b^{1 - p} \to \infty$ as $b \to \infty$, if $1 - p \gt 0$. Hence, in this case,

                $$
                \int_{1}^{\infty} \dfrac{1}{x^p} ~ dx = \left( \lim_{b \to \infty} \dfrac{b^{1 - p}}{1 - p} \right) - \dfrac{1}{1 - p}
                $$

                does not exist.

                Therefore, $\displaystyle \int_{1}^{\infty} \dfrac{1}{x^p} ~ dx$ does not exist for $0 \lt p \leq 1$; it exists and is equal to $\dfrac{1}{p - 1}$ for $p \gt 1$.

        b.  Using substitution, the antiderivative of $\dfrac{2x}{x^2 + 1} - \dfrac{k}{x + 1}$ is

            $$
            \begin{align*} \int \left(\dfrac{2x}{x^2 + 1} - \dfrac{k}{x + 1} \right) ~ dx & = \ln{\left\lvert x^2 + 1 \right\rvert} - k \ln{\left\lvert x + 1 \right\rvert} \\ &= \ln{\left\lvert x^2 + 1 \right\rvert} - \ln{\left\lvert x + 1 \right\rvert^k} \\ &= \ln{\left\lvert \dfrac{x^2 + 1}{(x + 1)^k} \right\rvert} \end{align*}
            $$

            Then,

            $$
            \begin{align*} \int_{0}^{\infty} \left( \dfrac{2x}{x^2 + 1} - \dfrac{k}{x + 1} \right) ~ dx &= \lim_{b \to \infty} \int_{0}^{b} \left( \dfrac{2x}{x^2 + 1} - \dfrac{k}{x + 1} \right) ~ dx \\ &= \lim_{b \to \infty} \left[ \ln{ \left\lvert \dfrac{x^2 + 1}{(x + 1)^k} \right\rvert} \right]_{0}^{b} \\ &= \lim_{b \to \infty} \left[ \ln{ \left[ \dfrac{b^2 + 1}{(b + 1)^k} \right]} - \ln(1) \right] & b \gt 0 \\ &= \lim_{b \to \infty} \ln{ \left[ \dfrac{b^2 + 1}{(b + 1)^k} \right]} \end{align*}
            $$

            Consider the term $\dfrac{b^2 + 1}{(b + 1)^k}$. Dividing numerator and denominator by $(b + 1)^2$ gives

            $$
            \dfrac{\big( \frac{b}{b + 1} \big)^2 + \left( \frac{1}{(b + 1)^2} \right)}{\frac{b + 1)^k}{(b + 1)^2}} = \dfrac{\big( \frac{b}{b + 1} \big)^2 + \left( \frac{1}{(b + 1)^2} \right)}{(b + 1)^{k - 2}}
            $$

            If $k \gt 2$, then $(b + 1)^{k - 2} = (b + 1)^p$ for some $p \gt 0$. Thus,

            $$
            \begin{align*} \lim_{b \to \infty} ~ \dfrac{\left( \frac{b}{b + 1} \right)^2 + \left( \frac{1}{(b + 1)^2} \right)}{(b + 1)^{k - 2}} &= \dfrac{1 + 0}{\left[ \displaystyle \lim_{b \to \infty} (b + 1)^p \right]} \\ &= 0 \end{align*}
            $$

            since $\displaystyle \lim_{b \to \infty} (b + 1)^p \to \infty$ if $p \gt 0$. Since this is the argument of the $\ln$ function in the original limit, $\displaystyle \ln \left[ \dfrac{b^2 + 1}{(b + 1)^k} \right]$ will tend to $-\infty$ as $b \to \infty$, and hence $\displaystyle \lim_{b \to \infty} \ln \left[ \dfrac{b^2 + 1}{(b + 1)^k} \right]$ does not exist if $k \gt 2$.

            If $k \lt 2$, then $(b + 1)^{k - 2} = (b + 1)^{-p}$ for some $p \gt 0$. Thus,

            $$
            \begin{align*} \lim_{b \to \infty} \dfrac{\left( \frac{b}{b + 1} \right)^2 + \left( \frac{1}{(b + 1)^2} \right)}{(b + 1)^{k - 2}} &= \dfrac{1 + 0}{\left[ \displaystyle \lim_{b \to \infty} (b + 1)^{-p} \right]} \\ &= \infty \end{align*}
            $$

            since $\displaystyle \lim_{b \to \infty} (b + 1)^{-p} \to 0$ if $p \gt 0$. Since this is the argument of the $\ln$ function in the original limit, $\displaystyle \ln \left[ \dfrac{b^2 + 1}{(b + 1)^k} \right]$ will tend to $\infty$ as $b \to \infty$, and hence $\displaystyle \lim_{b \to \infty} \ln \left[ \dfrac{b^2 + 1}{(b + 1)^k} \right]$ does not exist if $k \lt 2$.

            If $k = 2$, then $\dfrac{b^2 + 1}{(b + 1)^k} = \dfrac{b^2 + 1}{b^2 + 2b + 1}$. Evaluating the limit,

            $$
            \begin{align*} \int_{0}^{\infty} \left( \dfrac{2x}{x^2 + 1} - \dfrac{2}{x + 1} \right) ~ dx &= \lim_{b \to \infty} \ln{ \left( \dfrac{b^2 + 1}{b^2 + 2b + 1} \right)} \\ &= \lim_{b \to \infty} \ln{ \left( \dfrac{b^2 + 1}{b^2 + 2b + 1} \times \dfrac{\tfrac{1}{b^2}}{\tfrac{1}{b^2}} \right)} \\ &= \lim_{b \to \infty} \ln{ \left( \dfrac{1 + \tfrac{1}{b^2}}{1 + \tfrac{2}{b} + \tfrac{1}{b^2}} \right) } \\ &= \lim_{b \to \infty} \ln{ \left( \dfrac{1}{1} \right) } \\ &= \lim_{b \to \infty} \ln(1) \\ &= 0 \end{align*}
            $$

            Therefore, $\displaystyle \int_{0}^{\infty} \left( \dfrac{2x}{x^2 + 1} - \dfrac{k}{x + 1} \right) ~ dx$ exists only if $k = 2$, and the value of the integral is $0$.

        c.  <!-- -->

            i.  The area described, $A(x)$, is exactly equal to the definite integral $\displaystyle \int_{1}^{x} t^{-2}e^{-\frac{1}{t}} ~ dt$ since $t^{-2}e^{-\frac{1}{t}} \gt 0$ for $t \gt 1$.

                Evaluating the integral,

                $$
                \begin{align*} \int_{1}^{x} t^{-2}e^{-\tfrac{1}{t}} ~ dt &= \int_{1}^{x} \dfrac{e^{-\tfrac{1}{t}}}{t^2} ~ dt \\ &= \left[ e^{-\tfrac{1}{t}} \right]_{1}^{x} \\ &= e^{-\frac{1}{x}} - e^{-1} \\ &= \dfrac{1}{e^{\tfrac{1}{x}}} - \dfrac{1}{e} \end{align*}
                $$

                Thus, a closed form expression for $A(x)$ is $A(x) = \dfrac{1}{e^{\frac{1}{x}}} - \dfrac{1}{e}$.

            ii. Note that as $x \to \infty$, $\dfrac{1}{x} \to 0$, so $e^{\frac{1}{x}} \to 1$. Taking the limit,

                $$
                \begin{align*} \lim_{x \to \infty} A(x) &= \lim_{x \to \infty} \left( \dfrac{1}{e^{\frac{1}{x}}} - \dfrac{1}{e} \right) \\ &= 1 - \dfrac{1}{e} \\ &= \dfrac{e - 1}{e} \\ &\approx 0.632 \end{align*}
                $$

                Since the improper integral is a finite value, this means that the area under the curve of $y = t^{-2}e^{-\frac{1}{t}}$ from $0$ to $\infty$ is finite, even though it is of infinite width.

        d.  <!-- -->

            i.  Evaluating $W(b)$,

                $$
                \begin{align*} W(b) &= k \int_{R_e}^{b} \dfrac{1}{r^2} ~ dr \\ &= k \left[ -\frac{1}{r} \right]_{R_e}^{b} \\ &= k \left[ -\frac{1}{b} + \frac{1}{R_e} \right] \\ &= k \left(\frac{1}{R_e} - \frac{1}{b} \right) \\ \end{align*}
                $$

                Therefore, a closed form expression for $W(b)$ is $W(b) = k \left( \dfrac{1}{R_e} - \dfrac{1}{b} \right)$, where $k = GmM_e$.

            ii. Since all of the kinetic energy is converted into energy needed to send the rocket infinitely far away, we have

                $$
                \begin{align*} \text{initial kinetic energy} &= \text{energy required to move the rocket infinitely far away} \\ \tfrac{1}{2}mv_0^2 &= \lim_{b \to \infty} W(b) \\ \tfrac{1}{2}mv_0^2 &= \lim_{b \to \infty} k \left( \frac{1}{R_e} - \frac{1}{b} \right) \& \text{from part i)} \\ \tfrac{1}{2}mv_0^2 &= \lim_{b \to \infty} \left( \frac{k}{R_e} - \frac{k}{b} \right) \\ \tfrac{1}{2}mv_0^2 &= \frac{k}{R_e} - 0 \\ \tfrac{1}{2}mv_0^2 &= \frac{k}{R_e} \\ v_0^2 &= \frac{2k}{mR_e} \\ v_0^2 &= \frac{2\left(GmM_e\right)}{mR_e} \\ v_0^2 &= \frac{2GM_e}{R_e} \\ v_0 &= \sqrt{\frac{2GM_e}{R_e}} \\ \end{align*}
                $$

                Therefore, the required “escape velocity” is $v_0 = \sqrt{\dfrac{2GM_e}{R_e}}$. Notice that this value does not depend on the mass of the rocket itself.

                Since $G \approx 6.674 \times 10^{-11}$, $M_e \approx 5.972 \times 10^{24}$, and $R_e \approx 6.371 \times 10^6$, substituting these values into $v_0$ gives the escape velocity a value of $v_0 \approx 40 270$ km/h.

    11. There is no solution provided for this question.
