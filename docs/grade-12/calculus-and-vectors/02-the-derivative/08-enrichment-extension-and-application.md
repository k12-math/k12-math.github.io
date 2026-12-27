---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/11/20/assignments/179"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Application

## Exercises

1.  *Cotangent Curves*

    Two curves which both pass through the point $P$ are said to be cotangent at $P$ if they have the same tangent line at $P$.

    <!-- -->

    a.  For what values of the constants $a$ and $b$ are the curves $C_1 : y = \frac{4}{x} + 2$, and $C_2$: $y = x^2 + ax + b$ cotangent at the point $P$ at which $x = 2$?
    b.  Make a sketch to illustrate your answer.

2.  *Using definitions of continuity, $\displaystyle \lim_{x \to a} ~ f(x) = f(a)$, and the derivative, $\displaystyle \lim_{x \to a} ~ \dfrac{f(x) - f(a)}{x - a}$*

    <!-- -->

    a.  Suppose that $f(x) = x g(x)$ for a function $g(x)$ which is continuous at $x=0$. Explain how you know that $f^{\prime}(0)$ exists and is equal to $g(0)$.

    b.  An object moves in a straight line with velocity $v(t)$ given by

        $$
        v(t) = \begin{cases} t^2 & \text{if }t \leq 1 \\ mt+b & \text{if }t \gt 1 \end{cases}
        $$

        where $m$ and $b$ are constants. In order to prevent ‘jerk’ in the motion, it is essential that the acceleration of the object, $a(t) = \dfrac{dv}{dt}$, be continuous for all $t \geq 0$. Find values for $m$ and $b$ which will guarantee this.

3.  *Parabolic tangents and peculiar perpendicularities!*

    <!-- -->

    a.  Let $\ell_a$ and $\ell_b$ be tangent lines to the parabola $y = x^2$ at $x = a$ and $x = b$, respectively, where $a \neq 0$.

        <!-- -->

        i.  For what values of $a$ and $b$ are $\ell_a$ and $\ell_b$ perpendicular to one another?
        ii. Make a sketch to illustrate one case of your answer, for $a = 2$.

    b.  The tangent line to the parabola $x^2 = 4y$ at the point $P~(a,b)$ meets the line $y = -1$ at the point $A$. Suppose $B$ is the point $(0, 1)$.

        <!-- -->

        i.  Find the $x$-coordinate of the point $A$ in terms of $a$.
        ii. Show that for all $a \neq 0$, $\angle ABP$ is a right angle.

4.  *Square roots unlimited!* ![Sketch of curve defined implicitly by sqrt(x) + 2sqrt(y) = 4](../../../assets/cemc/calculus-and-vectors/18a954ac-exercise4.png)

    To the right is a sketch of the curve defined implicitly by the equation $\sqrt{x} + 2\sqrt{y} = 4$, for $x \geq 0$.

    <!-- -->

    a.  Determine $y$ explicitly as a function of $x$ for this curve, for $x \geq 0$.

    b.  Determine the value of the constant $k$ such that the line

        $$
        y = -x+k
        $$

        is tangent to this curve.

5.  *No hyperbole here!*

    <!-- -->

    a.  Suppose that $a \gt 0$. Sketch the first quadrant portion of the curve $y = \frac{a}{x}$. Pick any point $P~\left( a, \frac{a}{c} \right)$ on this curve, and sketch the tangent line at $P$, labelling its $y$-intercept $A$ and its $x$-intercept $B$. Show that $P$ is the midpoint of the line segment $AB$, regardless of the position of $P$.
    b.  Let $O$ represent the origin. Show that the area of the triangle $AOB$ is a constant, also independent of the position of $P$.

6.  *Relating area derivatives to perimeters, volume derivatives to surface areas.*

    We begin by investigating how the area of a square (or circle) varies as its side length (or radius), $x$, changes.

    ![Two squares, one of side length x, one of side length x + delta x](../../../assets/cemc/calculus-and-vectors/e0887e7b-exercise6-square.png)

    ![Two squares, one of radius x, one of radius x + delta x](../../../assets/cemc/calculus-and-vectors/f092bede-exercise6-circle.png)

    The area of a square with variable side length $x \gt 0$ is $A_s(x) = x^2$; for a slightly different side length $x + \Delta x$, the area is $A_s(x + \Delta x) = (x + \Delta x)^2$.

    Similarly, the area of a circle with variable radius $x \gt 0$ is $A_c(x) = \pi x^2$; for a slightly different side length $x + \Delta x$, the area is $A_c(x + \Delta x) = \pi(x + \Delta x)^2$.

    Note that, for the square, $\dfrac{dA_s}{dx} = 2x$, which is half the perimeter of the original square, while for the circle, $\dfrac{dA_c}{dx} = 2\pi x$, which is identically equal to the perimeter of the original circle.

    The geometry behind this is revealed in the rightmost shape in each pair of shapes shown.

    In the case of the square, we see that increasing the side length of the square by $\Delta x$ adds area $\Delta A_s$, equal to the area of the grey strips shown on two sides of the square, plus the area of the small black square in the corner, i.e. $\Delta A_s = 2x \Delta x + (\Delta x)^2$. The area of the small black square is $\Delta x ^2$, and we see why only the $2x$ term survives when we first find the derivative:

    $$
    \dfrac{dA_s}{dx} = \lim_{\Delta x \to 0} ~ \dfrac{\Delta A_s}{\Delta x} = \lim_{\Delta x \to 0} ~ \dfrac{2x \Delta x + (\Delta x)^2}{\Delta x} = \lim_{\Delta x \to 0} ~ (2x + \Delta x) = 2x
    $$

    The circle's variation is similar, but less obvious geometrically. In this case, $\Delta A_c$ equals the area of the grey band of width $\Delta x$ around the circle, which is

    $$
    \Delta A_c = \pi (x + \Delta x)^2 - \pi x^2 = 2\pi x \Delta x + \pi (\Delta x)^2
    $$

    The first term is the area of a strip of length $2\pi x$ (the inner circumference of the grey band), and width $\Delta x$. The second term represents the additional area due to the longer outer circumference $2\pi ( x + \Delta x)$ of the grey band, which approaches $2\pi x$ as $\Delta x \to 0$.

    Thus, the derivative is $\displaystyle \dfrac{dA}{dx} = \lim_{\Delta x \to 0} ~ \dfrac{dA}{dx} = \lim_{\Delta x \to 0} ~ \dfrac{2 \pi x \Delta x + \pi (\Delta x)^2}{\Delta x} = 2\pi x$.

    <!-- -->

    a.  Discover how this idea generalizes by relating volume derivatives to surface areas.

        <!-- -->

        i.  Show that for a cube with variable side length $x \gt 0$, the derivative of the volume, $V$, is identically equal to half the surface area, $S$. Make a sketch similar to that for the square to illustrate why this result holds.
        ii. Show that for a sphere of variable radius $x \gt 0$, the derivative of the volume ,$V$, is identically to the surface area. Explain the geometry briefly.

    b.  Show that for a prism with square base of variable side length $x \gt 0$ and height $kx$ there is only one value of the constant $k$ for which the derivative of the volume $V$ is identically equal to half the surface area $S$.

    c.  For a cylinder of variable radius $x \gt 0$ and height $kx$, find a value of $k$ which makes the derivative of the volume $V$ equal to half the surface area $S$. Then, find a second value of $k$ such that $\dfrac{dV}{dx} = S$.

    d.  Show that, for a ‘pill capsule’ consisting of hemispherical caps of variable radius $x \gt 0$ on a cylinder of length $kx$, there is no value of $k \gt 0$ for which the volume derivative $\dfrac{dV}{dx}$ is identically equal to half the surface area, $S$.

    e.  For each of the solids in parts b), c), and d), determine all possible values of the constant $a$ for which there is a positive constant $k$ such that $\dfrac{dV}{dx} = aS$.

7.  *Odds are, it's even!*

    <!-- -->

    a.  Suppose that $h(x)$ is an odd, differentiable function. Show that $h^{\prime}(x)$ is an even function.
    b.  Suppose that $g(x)$ is an even, differentiable function. Show that $g^{\prime}(x)$ is an odd function.
    c.  Suppose that the quadratic function $f(x)=ax^2 + bx + c$ has real, unequal roots $r$ and $s$. Show that $f^{\prime}(r) = - f^{\prime}(s)$.

8.  *Touchy cubic tangents...*

    <!-- -->

    a.  Make a careful sketch of the cubic curve $y = x^3$.
    b.  For any $a \neq 0$, the tangent line at any point $P~(a , a^3)$ on this curve will intersect the curve again at a point $Q~(b, b^3)$. Show that the slope of the curve at $Q$ is four times its slope at $P$. Illustrate this by adding a tangent line to your sketch at $P~(1, 1)$, and the tangent at the corresponding $Q$.

9.  *Fun with functional equations!*

    <!-- -->

    a.  Suppose that $f$ is a function satisfying the equation $f(x + y) = f(x) + f(y)$ for all real $x$ and $y$, and that $f^{\prime}(0) = c$, a constant.

        <!-- -->

        i.  Show that $f(0) = 0$, and hence that $f^{\prime}(0) = \displaystyle \lim_{h \rightarrow 0} ~ \dfrac{f(h)}{h}$.
        ii. Use the definition of the derivative, $f^{\prime}(x) = \displaystyle \lim_{h \rightarrow 0}~\dfrac{f(x+h)-f(x)}{h}$, and the given equation for $f(x + y)$, to show that $f^{\prime}(x) = c$ for all real $x$, i.e., that the graph of $y = f(x)$ has slope $c$ for all real $x$.

    b.  Suppose that $f$ is a function satisfying two equations: $f(x + y) = f(x)f(y)$, and $f(x) = 1 + xg(x)$, where $\displaystyle \lim_{x \rightarrow 0} ~ g(x) = 1$. Use the definition of the derivative (as in part a)) to show that $f^{\prime}(x)=f(x)$ for all real $x$. What elementary functions could $f(x)$ be?

10. <!-- -->

    a.  Let $f(x) = x \left\lvert x \right\rvert$. Find $f^{\prime}(0)$, or show that it does not exist.

    b.  Recall that $\sqrt{x^2} = \left\lvert x \right\rvert$. Let $f(x) = \left\lvert x \right\rvert$, and show that $f^{\prime}(x)=\frac{x}{\left\lvert x \right\rvert}$.

    c.  Consider the function $f(x) = \left\lvert \left\lvert x \right\rvert - 1 \right\rvert$.

        <!-- -->

        i.  Sketch the graph of $y= \left\lvert x \right\rvert - 1$.
        ii. Use your graph in part i) to sketch the graph of $y = f(x)$.
        iii. Find an explicit piecewise definition of $f(x)$.
        iv. Indicate any points where $f^{\prime}(x)$ does not exist, giving reasons. Find an explicit expression for $f^{\prime}(x)$ wherever it does exist. (It will be a piecewise-defined derivative function.)

11. Recall that the squeeze theorem (a.k.a. the sandwich theorem) states that

    If $m(x) \leq f(x) \leq M(x)$ for all $x$ near $x = a$, and $\displaystyle \lim_{x \rightarrow a}~m(x) = \displaystyle \lim_{x \rightarrow a} ~ M(x) = L$, then $\displaystyle \lim_{x \rightarrow a} ~ f(x) = L$

    <!-- -->

    a.  Suppose that a function $f(x)$ satisfies the inequality $\left\lvert f(x) \right\rvert \leq \left\lvert x \right\rvert^3$ for all $x$ in an interval containing $0$.

        <!-- -->

        i.  Show that $f(0) = 0$.
        ii. Use the definition of the derivative, $f^{\prime}(0) = \displaystyle \lim_{x\rightarrow 0} ~ \dfrac{f(x)-f(0)}{x}$ and the squeeze theorem to show that $f^{\prime}(0) = 0$.

    b.  If the given inequality were of the form $\left\lvert f(x) \right\rvert \leq \left\lvert x \right\rvert^{\alpha}$, for what real values of $\alpha$ other than $3$ would your argument in part a) remain valid?

??? success "Answers"

    1.  <!-- -->

        a.  $a = -5, b = 10$
        b.  ![Graph of y=x^2-5x+10,y=-x+6,y=-(4/x)+2](../../../assets/cemc/calculus-and-vectors/d6ad59cd-answer-solution1.png)

    2.  <!-- -->

        a.  See solutions.
        b.  $m = 2, b = -1$

    3.  <!-- -->

        a.  <!-- -->

            i.  $\ell_a \perp \ell_b \iff 4ab = -1$
            ii. ![Graph of y=x^2,y=-0.25x-(1/64),y=4x-4,points (2,4),(-1/8,1/64)](../../../assets/cemc/calculus-and-vectors/dada1351-answer-solution3aii.png)

        b.  <!-- -->

            i.  $x = \dfrac{2}{a}\left( \dfrac{a^2}{4} - 1 \right)$ for $a \neq 0$.
            ii. $m_{BA} = \dfrac{b-1}{a}$ ; $m_{BP} = \dfrac{-2}{\frac{2}{a}(\frac{a^2}{4} - 1)} = \dfrac{-2}{\frac{2}{a}(b - 1)} = \dfrac{-a}{b - 1}$

    4.  <!-- -->

        a.  $y = \dfrac{(4 - \sqrt{x})^2}{4} = \dfrac{16 - 2\sqrt{x} + x^2}{4}, 0 \leq x \leq 16$
        b.  $k = \frac{16}{5}$

    5.  ![Curve of y=5/x with tangent drawn at point P(c, 5/c), intersecting x, y axes at B, A respectively, c=2.5](../../../assets/cemc/calculus-and-vectors/7437fdd2-answer5.png)

        <!-- -->

        a.  The line $AB$ is $y = -\dfrac{a}{c ^2} x + \dfrac{2a}{c}$. Thus, $A$ is the point $\left ( 0, \dfrac{2a}{c} \right )$, and $B$ is $(2c , 0)$, giving the midpoint $\left( \dfrac{0+2c}{2}, \dfrac{2\left( \tfrac{a}{c} \right) + 0}{2} \right) = \left( c, \dfrac{a}{c} \right)$, which is $P\left( c, \dfrac{a}{c} \right)$, as required.
        b.  The area of the triangle $AOB$ is $\mathcal{A} = \frac{1}{2} OB\cdot OA = \frac{1}{2}(2c )\frac{2a}{c} = 2a$, also independent of the position of $P$.

    6.  <!-- -->

        a.  <!-- -->

            i.  Proof; see solutions.
            ii. Proof; see solutions.

        b.  $k = 1$

        c.  $k = \frac{1}{2}$ makes the derivative equal to half the surface area; $k = 2$ makes the derivative equal to the surface area

        d.  Proof; see solutions.

    7.  <!-- -->

        a.  Since $h(x)$ is an odd function, $h(-x) = -h(x)$. Since $h$ is differentiable, the Chain Rule gives $h^{\prime}(-x) \cdot (-1) = -h^{\prime}(x)$, i.e., $h^{\prime}(x)$ is an even function.
        b.  Since $g(x)$ is an even function, $g(-x) = g(x)$. Since $g$ is differentiable, the Chain Rule gives $g^{\prime}(-x) \cdot (-1) = g^{\prime}(x)$, so $g^{\prime}(x)$ is an odd function.
        c.  To show that $f^{\prime}(r) = - f^{\prime}(s)$ for the real, unequal roots $r$ and $s$ of the quadratic function $f(x) = ax^2 + bx + c$, use the property $r + s = -\frac{b}{a}$ and substitute into the derivatives $f'(r)$ and $f'(s)$.

    8.  <!-- -->

        a.  ![Graph of y=x^3](../../../assets/cemc/calculus-and-vectors/fec54a0a-answer-solution8a.png)
        b.  Slope of tangent at $P~(x_0, y_0)$ is $3x_0$; at $Q$ it is $12x_0$.\
            ![y=x^3 with tangent line at P(1,1); tangent intersects x^3 at another point Q; tangent line at Q](../../../assets/cemc/calculus-and-vectors/fe9410b1-answer-solution8b.png)

    9.  <!-- -->

        a.  <!-- -->

            i.  To show $f(0) = 0$, substitute $x = 0$ and $y = 0$ in the given equation. Then $f^{\prime}(0) = \displaystyle \lim_{h \rightarrow 0} ~ \dfrac{f(h)}{h}$ follows from the definition of $f'(0)$ .
            ii. $f^{\prime}(x) = c$ follows from part a) and the given information.

        b.  That $f^{\prime}(x) = f(x)$ for all real $x$ follows from the definition of the derivative, using $f(h) = 1 + h g(h)$ and $\displaystyle \lim_{x \rightarrow 0} ~ g(x) = 1$. Then $f(x + y) = f(x)f(y)$ can be used to show that $f(0) = 0$ (which implies $f(x) = 0$), or $f(0) = 1$ (which implies $f(x) = e^x$).

    10. <!-- -->

        a.  $f'(0) = 0$

        b.  Proof; see solutions.

        c.  <!-- -->

            i.  ![Graph of y=x-1](../../../assets/cemc/calculus-and-vectors/942a4c01-answer-solution10ci.png)
            ii. ![Graph of y=x-1](../../../assets/cemc/calculus-and-vectors/97f9c572-answer-solution10cii.png)
            iii. $f(x) = \begin{cases} -x - 1 & x \leq -1 \\ x + 1 & -1 \lt x \leq 0 \\ -x + 1 & 0 \lt x \leq 1 \\ x - 1 & x \gt 1 \end{cases}$
            iv. $f'(x)$ undefined at $x = -1, 0, 1$ (left-hand limit of derivative does not equal right hand limit); $f'(x) = \begin{cases} 1 & \text{if }x \gt 1 , \text{or }-1 \lt x \lt 0\\ -1 & \text{if }0 \lt x \lt 1 , \text{or } x \lt -1 \end{cases}$

    11. <!-- -->

        a.  Since $\left\lvert f(x) \right\rvert \leq \left\lvert x \right\rvert^3$ for all $x$ in an interval containing $x = 0$, we know that

            $$
            -\left\lvert x \right\rvert^3 \leq f(x) \leq \left\lvert x \right\rvert^3 \qquad (*)
            $$

            in that interval.

            <!-- -->

            i.  Substitute $x = 0$ in $(*)$ to show that $f(0) = 0$.
            ii. The proof that $f^{\prime}(0)=0$ follows from the definition, using the inequality $(*)$ and the Squeeze Theorem. Note that you will need to consider the cases $x \gt 0$ and $x \lt 0$ separately, and find both left- and right-hand limits.

        b.  If $\alpha \gt 1$, and the given inequality were of the form $\left\lvert f(x) \right\rvert\leq \left\lvert x \right\rvert^{\alpha}$, the argument in part a) remains valid.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $f(x) = x g(x)$, the definition states that $f'(0) = \displaystyle \lim_{x \rightarrow 0} ~ \dfrac{f(x)-f(0)}{x-0} = \lim_{x \rightarrow 0} ~ \dfrac{xg(x)-0}{x-0} = \lim_{x \rightarrow 0} ~ g(x)=g(0)$, by the continuity of $g(x)$ at $x = 0$.

        b.  The velocity of the object is

            $$
            v(t) = \begin{cases} t^2 & \text{if }t \leq 1 \\ mt + b & \text{if }t \gt 1 \end{cases}
            $$

            which implies that the acceleration is

            $$
            a(t) = \begin{cases} 2t & \text{if }t \lt 1 \\ m & \text{if }t \gt 1 \end{cases}
            $$

            For the derivative $a(t)$ to exist for all $t \geq 0$, we must ensure $a(1)$ exists.

            We know that $a(1) = v'(1)$. For $v'(1)$ to exist, we must have $v(t)$ continuous at $t = 1$, since differentiability implies continuity. This requires that

            $$
            \lim_{t \to 1^+} ~ v(t) = \lim_{t \to 1^-} ~ v(t) = v(1)
            $$

            Matching the values of $v(t)$ as $t \to 1$, gives

            $$
            m + b = 1^2 = 1
            $$

            If $a(t)$ is to be continuous at $t = 1$ (to prevent “jerk”), then

            $$
            \lim_{t \rightarrow 1^+} a(t) = \lim_{t \rightarrow 1^{-}} ~ a(t)
            $$

            which implies that $m = 2$. This in turn gives $b = 1-m = -1$.

            Thus, the required velocity is

            $$
            v(t) = \begin{cases} t^2 & \text{if }t \leq 1 \\ 2t-1 & \text{if }t \gt 1 \end{cases}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Solving $\sqrt{x} + 2\sqrt{y} = 4$ for $\sqrt{y}$ and squaring yields

            $$
            y = \left( 2-\frac{\sqrt{x}}{2} \right)^2 = 4 - 2\sqrt{x} + \frac{x}{4}
            $$

            for $x \geq 0$.

        b.  ![Graph of y=(4-sqrt(x))^2/4 and tangent line at (16/25,64/25)](../../../assets/cemc/calculus-and-vectors/a52a05d0-solution4b.png)

            The line $y = -x+k$ has slope $-1$. The slope of the given curve is

            $$
            y' = -2\frac{1}{2\sqrt{x}} + \frac{1}{4} = - \frac{1}{\sqrt{x}} + \frac{1}{4}
            $$

            Thus, we see that $y' = -1$ if $\frac{1}{\sqrt{x}} = \frac{5}{4}$, giving $x = \frac{16}{25}$; the corresponding $y$ on the curve is $y = \frac{64}{25}$.

            Since the desired tangent line $y = -x + k$ must touch the curve at $\left( \frac{16}{25}, \frac{64}{25} \right)$, we have

            $$
            \frac{64}{25} = -\frac{16}{25} + k
            $$

            so $k = \frac{80}{25} = \frac{16}{5}$.

            *Comment: Note that the scale on the $x$-axis differs from that on the $y$-axis in the diagram, which makes it misleading. It looks like the tangent with slope $-1$ would occur around $(4, 1)$, not at $\left( \frac{16}{25}, \frac{64}{25} \right)$, where it actually occurs. Try sketching the diagram with equal scales on the axes to see why this happens.*

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  <!-- -->

            i.  ![Rectangualr prism with sides x+Delta(x); cube of sides Delta(x); rod of length and width Delta(x), height x](../../../assets/cemc/calculus-and-vectors/84305366-solution6a.png)

                The volume of a cube of side length $x$ is $V = x^3$. Thus, $\dfrac{dV}{dx} = 3x^2 = \dfrac{1}{2}(6x^2)$, i.e., half the surface area.

                In the diagram, we see that increasing each of the length, width, and height of the cube by $\Delta x$ generates the following additional volumes:

                <!-- -->

                -   3 “slabs” of thickness $\Delta x$ and area $x^2$ (volume $3x^2 \Delta x$)
                -   3 “rods” of length $x$ and cross-sectional area $(\Delta x)^2$ (volume $3x (\Delta x)^2$)
                -   1 “corner cube” of side $\Delta x$ (volume $(\Delta x)^3$)

                Thus, the total additional volume is $\Delta V = 3 x^2 \Delta x + 3 x (\Delta x)^2 + (\Delta x)^3$.

                Using the definition of the derivative

                $$
                \dfrac{dV}{dx} = \lim_{\Delta x \rightarrow 0} ~ \dfrac{\Delta V}{\Delta x} = \lim_{\Delta x \rightarrow 0} ~ \dfrac{3x^2 \Delta x + 3x(\Delta x)^2 + (\Delta x)^3}{\Delta x}
                $$

                Simplifying, we have

                $$
                \dfrac{dV}{dx} = \lim_{\Delta x \to 0} ~ \left( 3x^2 + 3x \Delta x + (\Delta x)^2 \right) = 3x^2 + 0 + 0 = 3x^2
                $$

                i.e., as $\Delta x \to 0$, the contribution to the derivative from the ‘rods’ and the ‘corner cube’ become insignificant compared to that of the ‘slabs’.

            ii. The volume of a sphere of radius $x \gt 0$ is $V = \frac{4}{3}\pi x^3$. Thus, the derivative is $\dfrac{dV}{dx} = 4\pi x^2$, which equals its surface area.

                Geometrically, the additional volume created by increasing the radius $x$ by $\Delta x$ is that of a “spherical shell” of inner surface area $4\pi x^2$, outer surface area $4\pi (x + (\Delta x)^2$, and thickness $\Delta x$. More accurately,

                $$
                \Delta V = \frac{4}{3}\pi \left( (x + \Delta x)^3 - x^3 \right) = \frac{4}{3}\pi \left( 3x^2 \Delta x + 3x (\Delta x)^2 + (\Delta x)^3 \right)
                $$

                Since the bracketed term on the right is identical to that of the limit in part i), the limit definition of the derivative, used as above, yields $\dfrac{dV}{dx} = 4\pi x^2$.

        b.  ![Rectangular prism with square base of side length x, height kx](../../../assets/cemc/calculus-and-vectors/396a1df8-solution6b.png)

            The volume of a prism with square base (side length $x \gt 0$) and height $kx$ is $V = x^2(kx) = kx^3$. Thus, the derivative is $\dfrac{dV}{dx} = 3kx^2$.

            Its surface area is $S = 2x^2 + 4kx^2$, and hence $\dfrac{dV}{dx} = \frac{1}{2}S$ implies $3kx^2 = x^2 + 2kx^2$, or $3k = 1 + 2k$, giving $k = 1$. Thus, the derivative of the volume equals half the surface area only for a cube.

        c.  ![Cylinder with circular face of radius x, height kx](../../../assets/cemc/calculus-and-vectors/f854e788-solution6c.png)

            The volume of a cylinder of radius $x \gt 0$ and height $kx$ is $V = \pi x^2\cdot kx = k\pi x^3$. Thus, the derivative is $\dfrac{dV}{dx} = 3k\pi x^2$.

            Its surface area is $S = 2 \pi x^2 + 2 \pi x\cdot kx = 2 \pi x^2 + 2k\pi x^2$, and hence $\dfrac{dV}{dx} = \frac{1}{2}S$ implies $3k\pi x^2 = \pi x^2 + k\pi x^2$ or $3k = 1 + k$, giving $k = \frac{1}{2}$.

            For $\dfrac{dV}{dx} = S$, we need $3k\pi x^2 = 2\pi x^2 + 2k\pi x^2$, or $3k = 2 + 2k$, giving $k = 2$.

        d.  ![Pill with cylinder body of radius x, height kx; top and bottom hemispheres of radius x](../../../assets/cemc/calculus-and-vectors/4b5ea800-solution6d.png)

            The volume of the “pill” is $V = \frac{4}{3}\pi x^3 + \pi x^2(kx)$. Thus, the derivative is $\dfrac{dV}{dx} = 4 \pi x^2 + 3k\pi x^2$.

            Its surface area is the sum of the areas of the sphere and the cylinder, giving $S = 4 \pi x^2 + 2 \pi x\cdot kx = 4 \pi x^2 + 2k\pi x^2$. Hence $\dfrac{dV}{dx} = \dfrac{1}{2}S$ implies $4 \pi x^2 + 3k\pi x^2 = 2 \pi x^2 + k\pi x^2$, or $2 \pi x^2 = -2 k\pi x^2$.

            Since $k$ must be positive, there are no values of $k$ such that $\dfrac{dV}{dx} = \dfrac{1}{2}S$.

        e.  For the prism in part b), $\dfrac{dV}{dx} = aS$ implies the equation

            $$
            3kx^2 = a(2x^2 + 4kx^2 )
            $$

            or $k(3 - 4a) = 2a$, since $x \neq 0$.

            Thus, for both $a$ and $k$ to be positive, we require $0 \lt a \lt \frac{3}{4}$ for $\dfrac{dV}{dx} = aS$.

            For the cylinder in part c), $\dfrac{dV}{dx} = aS$ implies the equation

            $$
            3k\pi x^2 = a(2\pi x^2 + 2k\pi x^2 )
            $$

            or $k(3 - 2a) = 2a$, since $x \neq 0$.

            Thus, for both $a$ and $k$ to be positive, we require $0 \lt a \lt \frac{3}{2}$ for $\dfrac{dV}{dx} = aS$.

            For the ‘pill’ in part d), $\dfrac{dV}{dx} = aS$ implies the equation

            $$
            4\pi x^2 + 3k\pi x^2 = a(4\pi x^2 + 2k\pi x^2 )
            $$

            or $k(3 - 2a) = 4(a - 1)$, since $x \neq 0$.

            Then $k = 4\left( \dfrac{a - 1}{3 - 2a} \right)$, so for $k \gt 0$, **either**

            <!-- -->

            i.  both $a \gt 1$ and $3 \gt 2a$, which gives $1 \lt a \lt \frac{3}{2}$, **or**
            ii. both $a \lt 1$ and $2a \gt 3$, which is a contradiction.

            Thus, for the pill figure, we require $1 \lt a \lt \frac{3}{2}$ for $\dfrac{dV}{dx} = aS$. This explains why we could not find a suitable $k \gt 0$ for $a = \frac{1}{2}$; note also that if $a = 1, k = 0$, and the ‘pill’ collapses to a sphere.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  ![Graph of y=x^3](../../../assets/cemc/calculus-and-vectors/fec54a0a-answer-solution8a.png) The sketch of the cubic curve $y=x^3$ and the tangents at $P$ and $Q$ is shown at the right.

        b.  ![Graph of y=x^3](../../../assets/cemc/calculus-and-vectors/fe9410b1-answer-solution8b.png)

            The curve $y = x^3$ has slope $y'(x) = 3x^2$. Thus the tangent line at $P(a, a^3 )$ is $y - a^3 = 3a^2 (x - a) = 3a^2 x - 3a^3$, so the tangent is $y = 3a^2 x - 2a^3$.

            Any point on this line which intersects $y = x^3$ must satisfy the equation $x^3 - 3a^2x + 2a^3 = 0$. Since $P$ is a point of tangency, $x = a$ will be a double root and $x = b$ at $Q$ is a single root; that is, the roots are $a, a$, and $b$. But the product of the roots must equal $-2a ^3$, and so $a ^2 b = -2a ^3$.

            Assuming $a \neq 0$, this implies that $b = -2a$. Hence $Q$ is $(b, y_1)= (-2a, -8a ^3 )$, and the slope at $Q$ is $y'(-2a) = 3(-2a)^2 = 12a^2$, which is four times the slope at $P$.

            $\dagger$ Students may not know the properties of the roots of a cubic polynomial $x^3 + cx^2 + dx + e$ (namely, that the sum of the roots is $-c$, the sum of the products of the roots in pairs is $d$, and the product of the roots is $-e$). An alternative solution can be found algebraically by dividing the cubic equation by the known factor $x - a$ to give

            $$
            0 = \dfrac{x^3 - 3a^2x + 2a^3}{x - a} = x^2 + ax - 2a^2
            $$

            Applying the quadratic formula reveals the remaining roots $a$ and $-2a$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Given $f(x) = x\left\lvert x \right\rvert$, $f^{\prime}(0) = \displaystyle \lim_{x\rightarrow 0} ~ \dfrac{f(x) - f(0)}{x - 0} = \displaystyle \lim_{x \rightarrow 0} ~ \dfrac{x\left\lvert x \right\rvert - 0}{x} = \displaystyle \lim_{x \rightarrow 0}{ \left\lvert x \right\rvert} = 0$; that is, $f'(0) = 0$.

        b.  Applying the chain rule to $f(x) = |x| = \sqrt{x^2}$, we have$f'(x) = \dfrac{1}{2}\dfrac{1}{\sqrt{x^2}}\cdot 2x = \dfrac{x}{\sqrt{x^2}} = \dfrac{x}{|x|}$ as required.

        c.  <!-- -->

            i.  The graph is simply the graph of $y = \left\lvert x \right\rvert$ translated down $1$ unit.\
                ![Graph of y=x-1](../../../assets/cemc/calculus-and-vectors/942a4c01-answer-solution10ci.png)

            ii. The graph is simply the graph of $y = \left\lvert x \right\rvert - 1$ with the negative portion reflected in the $x$-axis.\
                ![Graph of y=x-1](../../../assets/cemc/calculus-and-vectors/97f9c572-answer-solution10cii.png)

            iii. Using the slope-point form for the various line segments gives the following explicit piecewise definition of $f(x)$.

                $$
                f(x) = \begin{cases} x - 1 & \text{if }x \geq 1 \\ 1 - x & \text{if }0 \leq x \lt 1 \\ x + 1 & \text{if }-1 \lt x \lt 0 \\ -x - 1 & \text{if }x \leq -1 \end{cases}
                $$

            iv. $f^{\prime}(x)$ does not exist at $x=0$, $x=-1$, and $x=1$ since the slopes do not match where the line segments meet at those three points.

                $$
                f'(x) = \begin{cases} 1 & \text{if }x \gt 1, \text{or } -1 \lt x \lt 0 \\ -1 & \text{if }0 \lt x \lt 1, \text{or } x \lt -1 \end{cases}
                $$

    11. There is no solution provided for this question.
