---
title: "Enrichment, Extension, and Applications"
source: "https://courseware.cemc.uwaterloo.ca/8/39/assignments/314"
course: "Advanced Functions and Pre-Calculus"
---

# Enrichment, Extension, and Applications

## Exercises

1.  <!-- -->

    a.  Find the equation of the tangent to the curve $y = 2x^2 - 3x - 6$ that is parallel to the line $y = 5x + 4$.
    b.  Find the equation of the tangent to the curve $y = 2x^2 - 3x - 6$ that is perpendicular to the line $y = 5x - 14$.

2.  Let $C$ be a point on the positive $x$-axis and $D$ be a point on the positive $y$-axis such that the line $CD$ is tangent to the curve $y = \dfrac{8}{x}$, $x \gt 0$, at point $P$ as shown in the diagram. Prove that any such point $P$ is the midpoint of line segment $CD$. ![Diagram of situation described in question](../../../assets/cemc/advanced-functions-and-pre-calculus/0ce2e7d2-exercise2.png)

3.  <!-- -->

    a.  Determine the coordinates of the two points on the curve $y = x^3 - 9x^2 + 24x - 17$ at which tangents to the curve have zero slope.
    b.  Sketch the curve from part a). What is the relationship between the points determined in part a) and the graph of the curve?

4.  Find the equation of the line that is tangent to both $y = x^2$ and $y = x^2 - 4x + 24$.

5.  The flight path of a spacecraft is described by the curve $y = 36x - x^3$, for $0 \lt x \lt 6$, where $y$ is the height of the spacecraft (in km), and $x$ is the horizontal distance from the launch pad (in km). If the engine is shut down at any point $P$ on the curve, the spacecraft will fly off along the tangent line at $P$. If the spacecraft is moving from left to right, and the engine is shut down when $x = 4$, how far from the launchpad will the spacecraft land?

6.  Find all positive values of $k$ such that the circle with equation $x^2 + y^2 = k^2$ is tangent to the circle with equation $(x - 5)^2 + (y + 12)^2 = 49$.

7.  Find the area under the tangent to the curve $y = \sqrt{x}$ at $x = 4$, that is above the $x$-axis and between the lines $x = 0$ and $x = 8$.

8.  <!-- -->

    a.  Show that the slope of the tangent line to the circle $x^2 + y^2 = 1$ at the point $P~(u, v)$ is $\dfrac{-u}{v}$. Hence, find the equation of the tangent line in terms of $u$ and $v$.
    b.  Determine the equations of the lines through $P~(2, 2)$ that are tangent to the circle $x^2 + y^2 = 1$.
    c.  Show that the distances from $P~(2, 2)$ to the points of tangency are equal, and find those distances.

9.  Define $g(x) = \dfrac{\sin(x + 0.01) - \sin(x)}{0.01}$, for $x \in \mathbb{R}$.

    <!-- -->

    a.  Evaluate $g(x)$ for the $17$ values: $x = -2\pi, -1.75\pi, -1.5\pi, \ldots, 1.5\pi, 1.75\pi, 2\pi$ (where $x$ is given in radians).
    b.  Plot the $17$ pairs of points $\big( x, g(x) \big)$. On the same graph, plot the graph of $h(x) = \cos(x)$. Comment on a plausible value for the slope of the tangent to $y = \sin(x)$ based on the plot.

10. The circle with equation $(x - 5)^2 + (y - 3)^2 = 25$ intersects the $x$-axis at points $A$ and $B$. Find the equations of all parabolas (having vertical axis of symmetry) whose only points in common with the circle are both $A$ and $B$.

??? success "Answers"

    1.  <!-- -->

        a.  $y = 5x - 14$
        b.  $y = -\dfrac{1}{5}x - \dfrac{349}{50}$

    2.  Proof; see solutions.

    3.  <!-- -->

        a.  $(2, 3), (4, -1)$
        b.  The tangents have slope zero and so are horizontal at the points found in part a). At $(2, 3)$ the function has a local maximum and at $(4, -1)$ the function has a local minimum. ![Graph of curve y=x^3-9x^2+24x-17 with tangent lines of zero slope at (2,3) and (4,-1)](../../../assets/cemc/advanced-functions-and-pre-calculus/cde03bd8-answer3b.png)

    4.  $y = 2x - 1$

    5.  $\dfrac{32}{3} \approx 10.67$ km

    6.  $k = 6$ or $k = 20$

    7.  $16$

    8.  <!-- -->

        a.  See solution for proof; equation of tangent line is $y = -\dfrac{u}{v}x + \dfrac{1}{v}$
        b.  $y = \dfrac{4 + \sqrt{7}}{3} x - \dfrac{2 + 2\sqrt{7}}{3}$ and $y = \dfrac{4 - \sqrt{7}}{3}x + \dfrac{-2 + 2\sqrt{7}}{3}$
        c.  See solution for proof; distance is approximately $2.6457$

    9.  <!-- -->

        a.  The values of $g(x)$, given to four decimal places, are given:

            | $x$ | $g(x)$ |
            | --- | --- |
            | $-2\pi$ | $1.0000$ |
            | $-1.75\pi$ | $0.7036$ |
            | $-1.50\pi$ | $-0.0050$ |
            | $-1.25\pi$ | $-0.7106$ |
            | $-\pi$ | $-1.0000$ |
            | $-0.75\pi$ | $-0.7036$ |
            | $-0.50\pi$ | $0.0050$ |
            | $-0.25\pi$ | $0.7106$ |
            | $0$ | $1.0000$ |
            | $0.25\pi$ | $0.7036$ |
            | $0.50\pi$ | $-0.0050$ |
            | $0.75\pi$ | $-0.7106$ |
            | $\pi$ | $-1.0000$ |
            | $1.25\pi$ | $-0.7036$ |
            | $1.50\pi$ | $0.0050$ |
            | $1.75\pi$ | $0.7106$ |
            | $2\pi$ | $1.0000$ |

        b.  The points from part a) lie almost exactly on top of the graph of $y = \cos(x)$. The slope of the tangent to $y = \sin(x)$ at $x = a$ could be $\cos(a)$. ![Graph of points listed in table in Question 9 part a), overlaid on top of graph of y=cos(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/4b0f14db-answer9b.png)

    10. Only parabolas of the form $y = a(x - 1)(x - 9)$ where $-\frac{1}{2} \lt a \lt 0$ or $0 \lt a \lt \frac{1}{8}$ or $a = \frac{1}{6}$ will satisfy the condition.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Let the coordinates of the point $P$ be $\left( a, \frac{8}{a} \right)$ for $a \gt 0$.

        The slope of the tangent to $y = \dfrac{8}{x}$ at $x = a$ is

        $$
        \begin{align*} \text{Slope of the tangent} &= \lim_{h \to 0} ~ \dfrac{\left( \frac{8}{a + h} - \frac{8}{a} \right)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{8a - 8(a + h)}{(a + h)ah} \\ &= \lim_{h \to 0} ~ \dfrac{-8h}{(a + h)ah} \\ &= \lim_{h \to 0} ~ \dfrac{-8}{a^2 + ah} \\ &= -\dfrac{8}{a^2} \end{align*}
        $$

        The equation of the tangent is then $y - \dfrac{8}{a} = -\dfrac{8}{a^2} (x - a)$, or $8x + a^2y = 16a$.

        When $y = 0$, then $8x = 16a$, so this line has $x$-intercept $2a$ and thus $C$ is the point $(2a, 0)$.

        When $x = 0$, then $a^2y = 16a$, so this line has $y$-intercept $\dfrac{16}{a}$ and thus $D$ has coordinates $\left( 0, \frac{16}{a} \right)$.

        Then the midpoint of segment $CD$ is $\left( \dfrac{2a + 0}{2}, \dfrac{0 + \tfrac{16}{a}}{2} \right) = \left( a, \dfrac{8}{a} \right)$ which is the point $P$.

        Therefore, the point $P$ is the midpoint of the line segment $CD$.

    3.  There is no solution provided for this question.

    4.  Let the equation of the tangent line be $y = mx + b$.

        Let the point of tangency of this line with the curve $y = x^2$ be $\left( x_1, y_1 \right)$.

        Let the slope of the tangent to the curve $y = x^2$ at $\left( x_1, y_1 \right)$ be $m_1$. Then,

        $$
        \begin{align*} m_1 &= \lim_{h \to 0} ~ \dfrac{\left( x_1 + h \right)^2 - x_1^2}{h} \\ &= \lim_{h \to 0} ~ \dfrac{x_1^2 + 2x_1h + h^2 - x_1^2}{h} \\ &= \lim_{h \to 0} ~ \left( 2x_1h + h^2 \right) \\ &= 2x_1 \tag{1} \end{align*}
        $$

        Thus, the equation of the tangent line to the first curve at $\left( x_1, y_1 \right)$ can be written as

        $$
        \begin{align*} y &= 2x_1 \left( x - x_1 \right) + y_1 \\ &= 2x_1 \left( x - x_1 \right) + x_1^2 \\ &= 2x_1x + x_1^2 - 2x_1^2 \\ &= 2x_1x - x_1^2 \tag{2} \end{align*}
        $$

        Let $\left( x_2, y_2 \right)$ be the point of tangency of the common tangent line to the curve $y = x^2 - 4x + 24$.

        Let the slope of the tangent to the curve $y = x^2 - 4x + 24$ at $\left( x_2, y_2 \right)$ be $m_2$. Then,

        $$
        \begin{align*} m_2 &= \lim_{h \to 0} ~ \dfrac{\left( x_2 + h \right)^2 - 4\left( x_2 + h \right) + 24 - \left( x_2^2 - 4x_2 + 24 \right)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{x_2^2 + 2x_2h - 4x_2 - 4h + 24 - x_2^2 + 4x_2 - 24}{h} \\ &= \lim_{h \to 0} ~ \left( 2x_2 - 4 + h \right) \\ &= 2x_2 - 4 \tag{3} \end{align*}
        $$

        Thus, the equation of the tangent line to the second curve at $\left( x_2, y_2 \right)$ can be written as

        $$
        \begin{align*} y &= \left( 2x_2 - 4 \right)\left( x - x_2 \right) + y_2 \\ &= \left( 2x_2 - 4 \right)\left( x - x_2 \right) + x_2^2 - 4x_2 + 24 \\ &= \left( 2x_2 - 4 \right)x + x_2^2 - 4x_2 + 24 - 2x_2^2 + 4x_2 \\ &= \left( 2x_2 - 4 \right)x - x_2^2 + 24 \tag{4} \end{align*}
        $$

        But these two tangent lines are in fact the same line, so they will have the same slope and $y$-intercept.

        Since their slopes are equal, equation $(1)$ equals equation $(3)$, so

        $$
        m = 2x_1 = 2x_2 - 4
        $$

        and hence

        $$
        x_1 = x_2 - 2 \tag{5}
        $$

        Since their $y$-intercepts are equal, comparing equation $(2)$ to equation $(4)$ gives

        $$
        b = -x_1^2 = -x_2^2 + 24
        $$

        and hence

        $$
        x_1^2 = x_2^2 - 24 \tag{6}
        $$

        Substituting $(5)$ into $(6)$,

        $$
        \begin{align*} \left( x_2 - 2 \right)^2 &= x_2^2 - 24 \\ x_2^2 - 4x_2 + 4 &= x_2^2 - 24 \\ x_2 &= \tfrac{28}{4} \\ &= 7 \end{align*}
        $$

        Substituting this result into $(5)$, $x_1 = 7 - 2 = 5$.

        Therefore, the equation of the common tangent is

        $$
        \begin{align*} y &= 2x_1x - x_1^2 \\ &= 10x - 25 \end{align*}
        $$

        Verifying using $(4)$, the equation for the tangent at $\left( x_2, y_2 \right)$,

        $$
        y = \left( 2x_2 - 4 \right)x - x_2^2 + 24 = \left( 2(7) - 4 \right)x - (7)^2 + 24 = 10x - 25
        $$

    5.  There is no solution provided for this question.

    6.  The curve with equation $x^2 + y^2 = k^2$ is a circle with centre $O_1 \left( 0, 0 \right)$ and radius $k$.

        The curve with equation $(x - 5)^2 + (y + 12)^2 = 49$ is a circle with centre $O_2 \left( 5, -12 \right)$ and radius $7$.

        Consider the diagram. If the two circles intersect in exactly one point, then they are tangent, and the point of tangency is on the line connecting their centres. There are two possible points of intersection, $P$ and $Q$, from where this line crosses the circles.

        From Euclidean geometry, if a tangent line intersects a circle with centre $O$ at some point $P$, the line segment $OP$ is perpendicular to the tangent line at $P$.

        ![Diagram of situation described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/e7061d39-solution6.png)

        **Case 1:** Let the point of tangency of the two circles be $P$ (as shown in the diagram) and let $R$ be any point on the tangent line. Then if $O_1$ and $O_2$ are the centres of the two circles, $\angle{O_1PR} = \angle{O_2 PR} = 90^\circ$, and thus $\angle{O_1 PO_2} = 180^\circ$. Hence, $O_1PO_2$ is a straight line.

        **Case 2:** Let the common point of tangency be $Q$ (as shown in the diagram) and let $S$ be any point on the tangent line. Then $\angle{O_1QS} = \angle{O_2QS} = 90^\circ$. Hence, $O_2$ lies on the line $O_1 Q$ (otherwise, $\angle{O_2QS} \neq 90^\circ$).

        In either case, the distance between the centres is

        $$
        \left\lvert O_1O_2 \right\rvert = \sqrt{(5 - 0)^2 + (12 - 0)^2} = 13
        $$

        and since $\left\lvert O_2P \right\rvert = \left\lvert O_2Q \right\rvert = 7$, then $\left\lvert O_1P \right\rvert = 13 - 7 = 6$ or $\left\lvert O_1Q \right\rvert = 13 + 7 = 20$, corresponding to each case respectively. Therefore, $k = 6$ or $k = 20$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  **Solution 1 (using analytical geometry):** Let the equation of the tangent line to the circle $x^2 + y^2 = 1$ at the point $(u, v)$ be $y = mx + b$. Then, if this line intersects the circle at $(u, v)$, we have

            $$
            \begin{align*} u^2 + v^2 &= 1 \\ v &= mu + b \\ u^2 + (mu + b)^2 - 1 &= 0 \\ u^2 + m^2u^2 + 2mbu + b^2 - 1 &= 0 \\ \left( m^2 + 1 \right)u^2 + (2mb)u + \left( b^2 - 1 \right) &= 0 \\ u &= \dfrac{-2mb \pm \sqrt{\left( 2mb \right)^2 - 4 \left(m^2 + 1 \right)\left(b^2 - 1 \right)}}{2\left( m^2 + 1 \right)} \end{align*}
            $$

            A tangent line has only one point of intersection (equivalently, only one solution to $u^2 + v^2 = 1$), so the discriminant in the above equation must be $0$, and hence

            $$
            \begin{align*} \left( 2mb \right)^2 - 4\left( m^2 + 1 \right)\left( b^2 - 1 \right) &= 0 \\ 4m^2b^2 - 4m^2b^2 - 4b^2 + 4\left( m^2 + 1 \right) &= 0 \\ b^2 &= m^2 + 1 \end{align*}
            $$

            Thus, $u = \dfrac{-2mb \pm \sqrt{0}}{2\left( m^2 + 1 \right)} = \dfrac{-2mb}{2\left( m^2 + 1 \right)} = -\dfrac{mb}{m^2 + 1} = -\dfrac{m}{b}$, and $b = -\dfrac{m}{u}$ .

            Substituting this back into $v = mu + b$,

            $$
            \begin{align*} v &= mu - \dfrac{m}{u} \\ &= m\left( u - \dfrac{1}{u} \right) \\ &= \dfrac{m\left( u^2 - 1 \right)}{u} \end{align*}
            $$

            Since $(u, v)$ lies on the circle, $u^2 + v^2 = 1$ and hence $1 - u^2 = v$, so

            $$
            \begin{align*} v &= \dfrac{-mv^2}{u} \\ m &= -\dfrac{u}{v} \end{align*}
            $$

            Therefore, the equation of the line with slope $m = -\dfrac{u}{v}$ passing through the point $(u, v)$ is

            $$
            \begin{align*} y - v &= -\dfrac{u}{v} (x - u) \\ y &= -\dfrac{u}{v} x + \dfrac{u^2}{v} + v \\ &= -\dfrac{u}{v}x + \dfrac{u^2 + v^2}{v} \\ &= -\dfrac{u}{v}x + \dfrac{1}{v} \\ &= -\dfrac{1}{v} \left( 1 - ux \right) \end{align*}
            $$

            **Solution 2 (using Euclidean geometry):** Since $(u, v)$ is on a circle with centre $(0, 0)$, the line from $(0, 0)$ to $(u, v)$ is a radius of the circle and will be perpendicular to the line tangent to the circle at $(u, v)$.

            The slope of the line from $(0, 0)$ to $(u, v)$ is $\dfrac{v - 0}{u - 0} = \dfrac{v}{u}$. The slope of the tangent line will then be the negative reciprocal, $-\dfrac{u}{v}$. The equation of the tangent line can then be derived in the same manner as it was in solution 1.

        b.  Let the equation of the tangent lines be of the form $y = mx + b$. From part a), $b^2 = m^2 + 1$.

            Since the line passes through $(2, 2)$, then $2 = 2m + b$ and so $b = 2 - 2m$. Then,

            $$
            \begin{align*} (2 - 2m)^2 &= m^2 + 1 \\ 4 - 8m + 4m^2 &= m^2 + 1 \\ 0 &= 3m^2 - 8m + 3 \\ m &= \dfrac{8 \pm \sqrt{64 - 36}}{6} \\ &= \dfrac{8 \pm 2\sqrt{7}}{6} \\ &= \dfrac{4 \pm \sqrt{7}}{3} \end{align*}
            $$

            Substituting $m = \dfrac{4 + \sqrt{7}}{3}$ into $b = 2 - 2m$ gives $b = 2 - \left( \dfrac{8 + 2\sqrt{7}}{3} \right) = \dfrac{-2 - 2\sqrt{7}}{3}$.

            Substituting $m = \dfrac{4 - \sqrt{7}}{3}$ into $b = 2 - 2m$ gives $b = 2 - \left( \dfrac{8 - 2\sqrt{7}}{3} \right) = \dfrac{-2 + 2\sqrt{7}}{3}$.

            Therefore, the equations of the tangent lines are

            $$
            \begin{align*} y &= \left( \dfrac{4 + \sqrt{7}}{3} \right)x - \dfrac{2 + 2\sqrt{7}}{3} \\ y &= \left( \dfrac{4 - \sqrt{7}}{3} \right)x + \dfrac{-2 + 2\sqrt{7}}{3} \end{align*}
            $$

        c.  **Solution 1 (using analytical geometry):** From part a), the $x$-coordinate of the point of intersection is $-\dfrac{m}{b}$. Substituting this into the equation for the tangent line, $y = mx + b$, gives the $y$-coordinate as $-\dfrac{m^2}{b} + b$.

            Let $\left( u_1, v_1 \right)$ and $\left( u_2, v_2 \right)$ be the points of tangency. From part b), when $m = \dfrac{4 + \sqrt{7}}{3}$, then $b = \dfrac{-2 - 2\sqrt{7}}{3}$, so

            $$
            \begin{align*} \left( u_1, v_1 \right) &= \left( -\dfrac{m}{b}, -\dfrac{m^2}{b} + b \right) \\ &= \left( -\dfrac{m}{b}, -\dfrac{m^2}{b} + b \right) \\ &= \left( -\dfrac{4 + \sqrt{7}}{-2 - 2\sqrt{7}}, -\dfrac{\left( 4 + \sqrt{7} \right)^2}{3\left( -2 - 2\sqrt{7} \right)} + \dfrac{-2 - 2\sqrt{7}}{3} \right) \\ &\approx \left( 0.9114, -0.4114 \right) \end{align*}
            $$

            and when $m = \dfrac{4 - \sqrt{7}}{3}$, then $b = \dfrac{-2 + 2\sqrt{7}}{3}$, so

            $$
            \begin{align*} \left( u_2, v_2 \right) &= \left( -\dfrac{m}{b}, -\dfrac{m^2}{b} + b \right) \\ &= \left( -\dfrac{m}{b}, -\dfrac{m^2}{b} + b \right) \\ &= \left( -\dfrac{4 - \sqrt{7}}{-2 + 2\sqrt{7}}, -\dfrac{\left( 4 - \sqrt{7} \right)^2}{3\left( -2 + 2\sqrt{7} \right)} + \dfrac{-2 + 2\sqrt{7}}{3} \right) \\ &\approx \left( -0.4114, 0.9114 \right) \end{align*}
            $$

            Alternatively, if $(u, v)$ is the point of tangency, the equation of the tangent line from part a) is $y = \dfrac{1}{v} \left( 1 - ux \right)$. If this line passes through $P~(2, 2)$, then $2 = \dfrac{1}{v}(1 - 2u)$ and so $2u + 2v = 1$.

            Since $(u, v)$ is on the circle, $u^2 + v^2 = 1$. Then,

            $$
            v^2 = 1 - u^2 \tag{1}
            $$

            and

            $$
            v^2 = \dfrac{\left( 1 - 2u \right)^2}{4} \tag{2}
            $$

            Equating $(1)$ and $(2)$,

            $$
            \begin{align*} 1 - u^2 &= \dfrac{1 - 4u + 4u^2}{4} \\ 4 - 4u^2 &= 1 - 4u + 4u^2 \\ 0 &= 8u^2 - 4u - 3 \\ u &= \dfrac{4 \pm \sqrt{16 + 96}}{16} \\ &= \dfrac{1 \pm \sqrt{7}}{4} \end{align*}
            $$

            So $u = \dfrac{1 + \sqrt{7}}{4} \approx 0.9114$ or $u = \dfrac{1 - \sqrt{7}}{4} \approx -0.4114$.

            Since $2v = 1 - 2u$, when $u = \dfrac{1 + \sqrt{7}}{4}$, then $2v = 1 - 2\left( \dfrac{1 + \sqrt{7}}{4} \right)$ and so $v = \dfrac{1 - \sqrt{7}}{4} \approx -0.4114$.

            Similarly, when $u = \dfrac{1 - \sqrt{7}}{4}$, then $2v = 1 - 2\left( \dfrac{1 - \sqrt{7}}{4} \right)$ and so $v = \dfrac{1 + \sqrt{7}}{4} \approx 0.9114$.

            Thus the two points of intersection are $\left( 0.9114, -0.4114 \right)$ and $\left( -0.4114, 0.9114 \right)$.

            Then the distance from the point $(2, 2)$ to $(0.9114, -0.4114)$ is

            $$
            \sqrt{\left( 2 - 0.9114 \right)^2 + \left( 2 + 0.4114 \right)^2} \approx 2.6457
            $$

            and the distance from $(2, 2)$ to $(-0.4114, 0.9114)$ is

            $$
            \sqrt{\left( 2 + 0.4114 \right)^2 + \left( 2 - 0.9114 \right)^2} \approx 2.6457
            $$

            Therefore, the distances are equal.

            **Solution 2 (using Euclidean geometry):** Let $O$ be the centre of the circle, and let $P$ be any point external to the circle, as shown. Draw tangent lines to the circle from $P$ to intersect the circle at points $Q$ and $R$. We will show that $\left\lvert PQ \right\rvert = \left\lvert PR \right\rvert$. ![Diagram of situation as described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/85602a45-solution8c.png)

            As shown in the diagram, join $OP$, $OQ$, and $OR$ to form triangles $\triangle{OQP}$ and $\triangle{ORP}$. In both triangles,

            <!-- -->

            i.  $\left\lvert OQ \right\rvert = \left\lvert OR \right\rvert$ (they are radii of the circle),
            ii. $\angle{OQP} = \angle{ORP} = 90^\circ$ (since $OQ$ and $OR$ are radii of the circle and $PQ$ and $PR$ are tangents), and
            iii. $OP$ is a common side and is the hypotenuse of $\triangle{OQP}$ and $\triangle{ORP}$.

            Then, since the hypotenuse and one side of the two-right angled triangles are equal in length, the triangles are congruent, so $\left\lvert PQ \right\rvert = \left\lvert PR \right\rvert$. (Note that this reasoning applies to any circle and any choice of an external point, $P$.)

            In our specific case, the length of the hypotenuse $\left\lvert OP \right\rvert = \sqrt{(2 - 0)^2 + (2 - 0)^2} = \sqrt{8}$ and $\left\lvert OQ \right\rvert = 1$. Therefore, by the Pythagorean theorem,

            $$
            \left\lvert PQ \right\rvert^2 = \left\lvert OP \right\rvert^2 - \left\lvert OQ \right\rvert^2 = 8 - 1 = 7
            $$

            giving $\left\lvert OQ \right\rvert = \sqrt{7} \approx 2.6457$ as in solution 1.

    9.  There is no solution provided for this question.

    10. To find the coordinates of $A$ and $B$ set $y = 0$ in the equation of the circle, giving

        $$
        \begin{align*} (x - 5)^2 + 9 &= 25 \\ x - 5 &= \pm 4 \end{align*}
        $$

        Solving, we see that $x = 1$ or $x = 9$, and the coordinates of $A$ and $B$ are $(1, 0)$ and $(9, 0)$, respectively. Since the centre of the circle is at $(5, 3)$ and the radius is $5$, $A$ and $B$ lie on the bottom half of the circle. Thus, all parabolas intersecting the circle at $A$ and $B$ have the form $y = a(x - 1)(x - 9)$, with $a \neq 0$. The points of intersection of the circle and parabola can be found by solving the system of equations

        $$
        \begin{align*} y &= a(x - 1)(x - 9) \tag{1} \\ (x - 5)^2 + (y - 3)^2 &= 25 \tag{2} \end{align*}
        $$

        Substituting $(1)$ into $(2)$,

        $$
        \begin{align*} (x - 5)^2 + \left[ a(x - 1)(x - 9) - 3 \right]^2 &= 25 \\ x^2 - 10x + 25 + \big[ \big( a(x - 1)(x - 9)\big)^2 - 6a(x - 1)(x - 9) + 9 \big] &= 25 \\ a^2 \left[ (x - 1)(x - 9) \right]^2 - 6a(x - 1)(x - 9) + x^2 - 10x + 9 &= 0 \\ a^2 \left[ (x - 1)(x - 9) \right]^2 - 6a(x - 1)(x - 9) + (x - 1)(x - 9) &= 0 \\ (x - 1)(x - 9)\left[ a^2(x - 1)(x - 9) - 6a + 1 \right] &= 0 \\ (x - 1)(x - 9)\left[ a^2(x - 1)(x - 9) - (6a - 1) \right] \tag{3} &= 0 \end{align*}
        $$

        This is a fourth degree polynomial, so it will have four roots. For the parabola to intersect the circle in only two places, we want $x = 1$ and $x = 9$ to be the only roots.

        **Case 1:** If $6a - 1 = 0$, then $a = \frac{1}{6}$ and the equation has only two real roots (which are repeated).

        **Case 2:** Consider the term

        $$
        \begin{align*} a^2(x - 1)(x - 9) - 6a + 1 &= a^2(x^2 - 10x + 9) - 6a + 1 \\ &= a^2x^2 - 10a^2x + \left( 9a^2 - 6a + 1 \right) \end{align*}
        $$

        If this quadratic has two complex roots, then there will be only two real roots of the original equation in $(3)$, $x = 1$ and $x = 9$. To obtain complex roots in this quadratic term its discriminant must be less than zero. Then,

        $$
        \begin{align*} 100a^4 - 4a^2 \left( 9a^2 - 6a + 1 \right) &\lt 0 \\ 64a^4 + 24a^3 - 4a^2 &\lt 0 \\ 4a^2 \left( 16a^2 + 6a - 1 \right) &\lt 0 \\ (8a - 1)(2a + 1) &\lt 0 \end{align*}
        $$

        The value of $a \neq 0$ for which $(8a - 1)(2a + 1) \lt 0$ are $-\frac{1}{2} \lt a \lt 0$, and $0 \lt a \lt \frac{1}{8}$.

        To verify that these values of $a$ lead to parabolas that intersect the circle at only $A$ and $B$, we note that the axis of symmetry of the parabola is $x = 5$ and that the circle passes through $(5, -2)$ and $(5, 8)$, with its centre located at $(5, 3)$. Thus, if the restrictions on $a$ ensure that the $y$-coordinate of the parabola lies in either the interval $(-2, 0)$ or $(0, 8)$, then its vertex will also lie within the circle. Then the parabola can only intersect the circle twice, at $A$ and $B$.

        When $-\frac{1}{2} \lt a \lt 0$, then $0 \lt a(x - 1)(x - 9) \lt 8$ when $x = 5$, and so these parabolas open downward and lie inside the circle for $1 \lt x \lt 9$, intersecting the circle at $A$ and $B$.

        When $0 \lt a \lt \frac{1}{8}$, then $-2 \lt a(x - 1)(x - 9) \lt 0$ when $x = 5$, and so these parabolas open upward and also lie inside the circle for $1 \lt x \lt 9$, intersecting the circle at $A$ and $B$.

        Considering case 1, if $a = \frac{1}{6}$, then the parabola $y = a(x - 1)(x - 9)$ attains a $y$-value of $-\frac{8}{3} \lt -2$, so the parabola lies outside the circle for $1 \lt x \lt 9$, and thus must be tangent to the circle at $A$ and $B$.

        Therefore, the values of $a$ that satisfy the required conditions are $-\frac{1}{2} \lt a \lt 0$, $0 \lt a \lt \frac{1}{8}$, and $a = \frac{1}{6}$.
