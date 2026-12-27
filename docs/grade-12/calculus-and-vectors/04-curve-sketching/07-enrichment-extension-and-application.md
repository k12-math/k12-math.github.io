---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/11/22/assignments/291"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Application

## Exercises

1.  *Warning! Graphic descriptions!*

    <!-- -->

    a.  Given below is the graph of the derivative $f'(x)$ of a function $f(x)$ for which $f(0) = 1$. Sketch a qualitative graph of $f(x)$ and give a detailed discussion of the behaviour of $f(x)$ at each of the points $x = 1, 2, 3, 4$.\
        ![Zero order 1 at x=1,2,3; order 2 at x=4; cusp at x=2;positive end behaviour](../../../assets/cemc/calculus-and-vectors/5b4a0dbc-exercise1a.png)
    b.  ![Curve is positive on domain t=0 to t3; max at t=t2; concave up from 0 to t1; zero at t=0, t=t3](../../../assets/cemc/calculus-and-vectors/c53c65e4-exercise1b.png) To the right is a graph of the altitude $y(t)$ of a hot air balloon during a flight. Sketch a graph of its vertical velocity $v = \dfrac{dy}{dt}$ and describe the physical behaviour of the balloon at the times $t_1$, $t_2$, and $t_3$. Discuss any differences between the balloon's ascent and descent.

2.  *Sunshine and inverse square laws...*

    <!-- -->

    a.  The rate $f(x)$ at which photosynthesis occurs in a leaf depends on the intensity $x$ of the light on the leaf, according to the function

        $$
        f(x) = \dfrac{Mx}{x + K} - R, x \geq 0
        $$

        where $M$, $K$, and $R$ are positive constants.

        <!-- -->

        i.  Sketch the graph of $f(x)$ and hence describe how photosynthesis depends on light intensity.
        ii. The intensity of light clearly depends on the time of day. Suggest a function $x(t)$ which might describe this dependence.
        iii. What other factors could affect $f(x)$?

    b.  The illumination, $I$, by a light source of strength $S$ at a distance $d$ is directly proportional to $S$ and inversely proportional to $d^2$. Suppose that one light source of strength $S_1$ is placed at $x = 0$, while another, of strength $aS_1$, is placed at $x = x_0$.

        <!-- -->

        i.  Assuming that the total illumination is the sum of that from the two sources, find an equation for the total illumination $I(x)$ on an on object at some point $0 \lt x \lt x_0$.
        ii. If $x_0 = 3$ and $a = 8$, sketch the graph of $I(x)$ and describe how the illumination varies with $x$.

    c.  If a negative charge is placed on the line between two equal positive charges, Coulomb's law states that it will be attracted to each positive charge by a force of magnitude $\dfrac{k}{d^2}$, where $k$ is a positive constant.

        Suppose that the positive charges are at $x = 0$ and $x = x_0$ and the negative charge is at some point $0 \lt x \lt x_0$ (between the two positive charges). Find an equation for the resultant force $f(x)$ on the negative charge. Sketch a qualitative graph of $f(x)$ and contrast its behaviour with that of the illumination $I(x)$.

3.  *How much info do you need?*

    <!-- -->

    a.  <!-- -->

        i.  Suppose a certain function satisfies each of the following conditions:

            <!-- -->

            -   $f(-1) = 0 = f(1)$, $f(2) = 1$;
            -   $\displaystyle \lim_{x \to -\infty} ~ f(x) = -1, \lim_{x \to \infty} ~ f(x) = 2$;
            -   $f'(x) \gt 0$ on $\left( -\infty, 0 \right)$ and on $\left( 1, \infty \right)$;
            -   $f''(x) \gt 0$ on $\left( -\infty, 0 \right)$ and on $\left( 0, 2 \right)$;
            -   $f''(x) \lt 0$ on $\left( 2, \infty \right)$;

            Could this function have a vertical asymptote at $x = 0$? A cusp at $x = 0$? A horizontal tangent at $x = 0$?

        ii. Sketch the graph of $y = f(x)$, given the additional conditions:

            <!-- -->

            -   $f(0) = 1$;
            -   $f'(x) \lt 0$ on $(0, 1)$;
            -   $f'(x)$ is continuous for all real values of $x$.

    b.  ![Curve through (-2,-2),(0,-5),(2,-2),(3,0);oblique asymptote y=x;y goes to plus/minus infinity, approaches asymptote from above/below, as x goes to plus/minus infinity](../../../assets/cemc/calculus-and-vectors/571cc102-exercise3b.png) On the right is the graph of a function $y = f(x)$.

        <!-- -->

        i.  Sketch the graph of the derivative function $f'(x)$.
        ii. Determine the values of $x$ which satisfy the inequality $\left( f(x) \right)^2 \leq x^2$.
        iii. Sketch the graph of the reciprocal function $g(x) = \dfrac{1}{f(x)}$.

4.  *Theoretically speaking...*

    <!-- -->

    a.  Use Rolle's theorem to show that if $a \geq 3$, then the function $f(x) = x^3 - ax + b$ cannot have two real roots in the interval $(-1, 1)$ for any real number $b$. Illustrate this result with a sketch of the graphs of $y = f(x)$, for $a = 1$ and $a = 4$, and using $b = -1$, $0$, and $1$ in each case.

    b.  Suppose that $f(x)$ and $g(x)$ are differentiable functions such that $f'(x) \gt g'(x)$ for all real $x$.

        <!-- -->

        i.  Show that if $f(a) = g(a)$, then $f(x) \gt g(x)$ for all $x \gt a$ and $f(x) \lt g(x)$ for all $x \lt a$.
        ii. Construct a counterexample which illustrates that the results of part i) do not hold if $f(a) \neq g(a)$.

    c.  Suppose the Tortoise and the Hare start their race at the same time and finish in a tie. Determine which of the following statements must be true, and explain your reasoning.

        <!-- -->

        i.  “At some point during the race, the two were not tied.”
        ii. “Their speeds were equal at the end of the race.”
        iii. “Their speeds were equal at exactly the same time at some point in the race.”

5.  *Asymptotes a' plenty!*

    Determine the asymptotic behaviour of each of the given functions below, both as $x \to \infty$ and $x \to -\infty$. Note that some have horizontal asymptotes, some oblique/slanted asymptotes, and some behave asymptotically as power functions.

    Then, find any intercepts, discontinuities, and critical points. Use ONLY the first derivative test to determine a function's behaviour at its critical points (computing the second derivative can be quite time-consuming in some cases).

    Finally, sketch the graph of the function, indicating asymptotes with dashed lines or curves.

    <!-- -->

    a.  $f(x) = \dfrac{1 + x + x^2 + x^3}{1 + x^3}$ (be careful – what is special about this function?)
    b.  $f(x) = \dfrac{2x^2 + x - 1}{x - 1}$
    c.  $f(x) = x^2 - \dfrac{2}{x}$
    d.  $f(x) = x^{\frac{2}{3}} + \dfrac{4}{x^{\frac{2}{3}}}$
    e.  $f(x) = \left( \dfrac{x + 8}{x} \right) \sqrt{x^2 + 100}$

6.  *To some degree, they must be polynomials!*

    <!-- -->

    a.  A certain polynomial $f(x)$ satisfies the following conditions:

        <!-- -->

        -   Critical points occur at $x = -1, 1, 2, 3$
        -   $f(-1) = 2, f(1) \lt 0, f(2) = 3, f(3) \gt 1$
        -   $f''(-1) = 0, f''(1) \gt 0, f''(2) \lt 0, f''(3) = 0$

        Sketch the graph of $f(x)$ as accurately as possible for each of the cases when the degree of $f$ is even and when it is odd.

    b.  Below is the graph of a polynomial $y = f(x)$. Explain why $f$ must be a polynomial of at least $5^{th}$ degree.\
        ![Curve with at least 3 inflection points, 3 turning points, at least two zeros of odd order, at least one zero of even order greater than 0](../../../assets/cemc/calculus-and-vectors/9306121f-exercise6b.png)

7.  *Symmetry rules!*

    <!-- -->

    a.  The equation $y^2 = x^2(2 - x^2)$ can be though to represent two functions: a function $f(x)$ for $x \geq 0$, and a function $g(x)$ for $x \lt 0$. Define the two functions and state their domains. Hint: You will need to recall the definition of $\sqrt{u^2}$.
    b.  Explain why graphing a single quadrant of the curve $y^2 = x^2(2 - x^2)$ is sufficient to determine the entire curve. Then, sketch the first quadrant portion of $y = f(x)$.
    c.  Does $f'(0)$ exist? What about $f'\left( \sqrt{2} \right)$? Explain your reasoning.
    d.  Use your previous results to sketch the entire curve.

8.  *Translating cubics for fun and profit!*

    <!-- -->

    a.  Find all constants $a$ such that the cubic polynomial

        $$
        f(x) = x^3 - 3ax^2 + 3x + 1
        $$

        has two distinct relative extremes: a maximum at $P~(x_1, y_1)$ and a minimum at $Q~(x_2, y_2)$. Explain why it must be true that $x_1 \lt x_2$.

    b.  For $a = 2$, show that the single point of inflection, $R(x_3, y_3)$, is at the midpoint of the line $PQ$.

    c.  The result of part b) actually holds in general for all cubics which have both a relative maximum and a relative minimum. However, proving this for a general cubic

        $$
        g(u) = u^3 + Au^2 + Bu + C
        $$

        can become pretty involved.

        Instead, we can use the fact that any cubic must have at least one real root, say $u = r$, to simplify the problem.

        <!-- -->

        i.  Show that the translated function $f(x) = g(x + r)$ has the form

            $$
            f(x) = x^3 - 3ax^2 + bx
            $$

            where $a, b$ are constants that should be expressed in terms of $A$, $B$, and $r$.

        ii. Since $f(0) = g(r) = 0$, clearly this translation has shifted the root $u = r$ to $x = 0$. Find conditions on the constants $a$ and $b$ such that the remaining two zeros of $f$, say, $r_1$ and $r_2$, $r_1 \lt r_2$, are real and distinct.

        iii. Sketch typical graphs of this cubic for each of $b \lt 0, b = 0$, and $b \gt 0$, including one for $a \gt 0$ and one for $a \lt 0$ in each case. Then decide what happens if $a = 0$ and sketch the three typical graphs $(b \lt 0, b = 0, b \gt 0)$ for that case.

            Note: The purpose of this problem is to figure out an approximate location for the roots $r_1$ and $r_2$, and then sketch rough graphs for the different parameter values.

        iv. We know that if $r_1$ and $r_2$ are real and distinct, then $f$ will have a maximum, say at $P~(x_1, y_1)$, and a minimum, say at $Q~(x_2, y_2)$. Find the values of $x_1$ and $x_2$.

        v.  Show that if $f(x)$ has a double root at $x = 0$, then the other extreme point will occur $\frac{2}{3}$ as far from $x = 0$ as the other root, and the point of inflection will occur $\frac{1}{3}$ as far.

        vi. Find the single point of inflection of the graph of $f(x)$ in general, and show that if there are two extremes at $P$ and $Q$ as above, then the point of inflection lies at the midpoint of the line $PQ$.

9.  *A mystery curve...*

    A certain curve has equation $y^2 + ay = \dfrac{x^2 + b}{cx^2 + dx + e}$, where $a, b, c, d, e$ are integers.

    This curve has the following properties:

    <!-- -->

    -   its only $x$-intercept is at $(0, 0)$
    -   it has exactly one vertical asymptote at $x = 1$
    -   it has two horizontal asymptotes at $x = -\frac{1}{2}$ and $x =\frac{1}{2}$

    <!-- -->

    a.  Determine the values of the integers $a, b, c, d, e$. Justify your choice.
    b.  Sketch the graph of the curve.

10. *Quartic queries… an exploration.* Consider the family of quartics which has the form

    $$
    f(x) = x^4 - cx^2 + x
    $$

    where $c$ is an arbitrary real constant.

    <!-- -->

    a.  What tangent line is common to all curves $y = f(x)$ at the obvious common point, for any value of $c$?

    b.  Show that there are either no points of inflection on the curve $y = f(x)$, or there are exactly two points of inflection, symetrically located about some axis.

    c.  Considering the possible shapes of the graph of a quartic function, what does the case of no points of inflection infer about the possible number of solutions of $f(x) = 0$ (that is, the number of roots of $f$)? What about the solutions of $f'(x) = 0$? Give a graphical explanation, and sketch a typical graph of $y = f(x)$ for the case of no inflection points.

    d.  Repeat part c) for the case of two points of inflection.

        Hint: Examine how the parameter $c$ relates to the concavity of the graph $y = f(x)$ at $x = 0$. Think about how this could affect the number of roots of $f(x)$.

    e.  Summarize your results from parts c) and d) with a sketch of several graphs $y = f(x)$ on the same axes, revealing clearly how the shape of the graph changes as the constant $c$ varies.

??? success "Answers"

    1.  <!-- -->

        a.  ![Graph of f'(x) and f(x); f(x) has turning points at the zeros of f'(x); decreases when f'(x)0 and increases when f'(x)0](../../../assets/cemc/calculus-and-vectors/affa610f-answer1a.png)
        b.  ![Graphs of y(t), y'(t) as described in answer.](../../../assets/cemc/calculus-and-vectors/6091d273-answer1b.png)

    2.  <!-- -->

        a.  <!-- -->

            i.  ![Graph of function described in 2ai](../../../assets/cemc/calculus-and-vectors/5a411c7a-answer-solution2ai.png)
            ii. $x(t) = B + A \cos{(\omega t - \phi)}$
            iii. See solutions.

        b.  <!-- -->

            i.  $I(x) = k\dfrac{S_1}{x^2} + k \dfrac{aS_1}{(x_0 - x)^2}$
            ii. ![Graph of I(x) for x0 = 3 and a = 8, as described in solution](../../../assets/cemc/calculus-and-vectors/bbe5988f-answer-solution2bii.png)

        c.  ![Graph of f(x) = -k/x^2 + k/(x0 - x)^2 for k = 1, x0 = 2, as described in solution](../../../assets/cemc/calculus-and-vectors/2b206a31-answer-solution2c.png)

    3.  <!-- -->

        a.  <!-- -->

            i.  Yes; yes; no.
            ii. One possible graph is shown below.\
                ![Graph that satisfies all conditions specified in question](../../../assets/cemc/calculus-and-vectors/cc66468a-answer3aii.png)

        b.  <!-- -->

            i.  ![Graph of f(x) shown above f'(x); dashed lines highlighting related points on both curves](../../../assets/cemc/calculus-and-vectors/6150bc5c-answer3b-deriv.png)
            ii. $-\infty \lt x \leq -2$ and $x \geq 2$
            iii. ![Graph of f(x) shown above reciprocal function 1/f(x); dashed lines highlighting related points on both curves](../../../assets/cemc/calculus-and-vectors/226c513f-answer3b-recip.png)

    4.  <!-- -->

        a.  Proof; see solutions.

        b.  <!-- -->

            i.  Proof; see solutions.
            ii. Answers may vary; one possible counterexample is $f(x) = e^x$ and $g(x) = 2e^{-x}$, with $a = 0$.

        c.  <!-- -->

            i.  False
            ii. False
            iii. True

    5.  Sketches of the graphs, along with intercepts, discontinuities, and critical points, are shown below.

        <!-- -->

        a.  Intercepts: $(0, 1)$; asymptote at $y = 1$; critical points at $\left( -1, \tfrac{2}{3} \right), (1, 2)$; end behaviour: $y \to 1, x \to \pm \infty$; local maximum at $(1, 2)$; removable discontinuity at $\left( -1, \tfrac{2}{3} \right)$\
            ![Graph with characteristics described in question](../../../assets/cemc/calculus-and-vectors/dc0fdeeb-answer5a.png)
        b.  Intercepts: $(-1, 0), (0, 1), \left( \frac{1}{2}, 0 \right)$; asymptote at $y = 2x + 3, x = 1$; critical points at $\left( 0, 1 \right), (2, 9)$; end behaviour: $y \to \infty$ as $x \to \infty; y \to -\infty$ as $x \to -\infty$; local maximum at $(0, 1)$; local minimum at $(2, 9)$\
            ![Graph with characteristics described in question](../../../assets/cemc/calculus-and-vectors/6dc4f3ff-answer5b.png)
        c.  Intercepts: $(2, 9)$; asymptote at $x = 0$; critical points at $\left( -1, 3 \right)$; end behaviour: $y \to x^2, x \to \pm \infty$; local minimum at $(-1, 3)$\
            ![Graph with characteristics described in question](../../../assets/cemc/calculus-and-vectors/00ea674b-answer5c.png)
        d.  Intercepts: none; asymptote at $x = 0$; critical points at $\left( \pm 2\sqrt{2}, 4 \right)$; end behaviour: $y \to x^{\tfrac{2}{3}}, x \to \pm \infty$; local minimums at $\left( \pm 2\sqrt{2}, 4 \right)$\
            ![Graph with characteristics described in question](../../../assets/cemc/calculus-and-vectors/d7ddc688-answer5d.png)
        e.  Intercepts: $(-8, 0)$; asymptote $y = \left\lvert x + 8 \right\rvert$; critical points at $\left( 2\sqrt[3]{100}, 0 \right)$; end behaviour: $y \to \left\lvert x + 8 \right\rvert, x \to \pm \infty$; local minimum at $\left( 2\sqrt[3]{100}, 0 \right)$\
            ![Graph with characteristics described in question](../../../assets/cemc/calculus-and-vectors/dffe61ae-answer5e.png)

    6.  <!-- -->

        a.  Answers may vary; even degree sketch is on left, odd degree sketch is on right.

            ![Graph with characteristics specified in question; even degree](../../../assets/cemc/calculus-and-vectors/3bda076f-answer-solution6a-even.png) ![Graph with characteristics specified in question; odd degree](../../../assets/cemc/calculus-and-vectors/74a5465f-answer-solution6a-odd.png)

        b.  See solutions.

    7.  <!-- -->

        a.  $y = f(x) = \left\lvert x \right\rvert \sqrt{ 2 - x^2 }$, $y = g(x) = -\left\lvert x \right\rvert \sqrt{2 - x^2}$; both functions have domain $-\sqrt{2} \leq x \leq \sqrt{2}$.
        b.  Graph is symmetric in both $x, y$; first quadrant portion is shown in answer to part d).
        c.  Neither exist; $f(x)$ has cusp at $x = 0$; tangent is vertical at $x = \sqrt{2}$.
        d.  ![Graph of curve as described in answer](../../../assets/cemc/calculus-and-vectors/9a4918a0-answer7d.png)

    8.  <!-- -->

        a.  $\left\lvert a \right\rvert \gt 1$

        b.  Proof; see solutions.

        c.  <!-- -->

            i.  Proof; see solutions.

            ii. $9a^2 \gt 4b$

            iii. ![Cubics with three distinct roots, tangent negative slope at x=0](../../../assets/cemc/calculus-and-vectors/e9b46618-answer-solution8ciii-1.png) ![Cubics with one single root, one double root, tangent has zero slope at x=0](../../../assets/cemc/calculus-and-vectors/8de391d5-answer-solution8ciii-2.png)

                ![Cubics with three distinct roots, tangent positive slope at x=0](../../../assets/cemc/calculus-and-vectors/9c01a905-answer-solution8ciii-3.png) ![For b0, cubic with three distinct roots, one at x=0; for b=0, triple root at x=0;b0,single root at x=0](../../../assets/cemc/calculus-and-vectors/78541e32-answer-solution8ciii-4.png)

            iv. $x_1 = a - \sqrt{a^2 - \frac{b}{3}}$, $x_2 = a + \sqrt{a^2 - \frac{b}{3}}$

            v.  Proof; see solutions.

            vi. Proof; see solutions.

    9.  <!-- -->

        a.  $a = 0, b = 0, c = 4, d = -2, e = 1$
        b.  ![Graph of curve as described in question](../../../assets/cemc/calculus-and-vectors/f90d3f3e-answer9b.png)

    10. <!-- -->

        a.  $y = x$
        b.  Proof; see solutions.
        c.  See solutions.
        d.  See solutions.
        e.  ![Graphs of f(x) for various values of c as described in solution to parts a to d](../../../assets/cemc/calculus-and-vectors/5e539085-answer-solution10e.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  <!-- -->

            i.  ![Graph of function described in 2ai](../../../assets/cemc/calculus-and-vectors/5a411c7a-answer-solution2ai.png) Since $f'(x) = \dfrac{KM}{(x + K)^2} \gt 0$ and $f''(x) = \dfrac{-2KM}{(x + K)^3} \lt 0$ for $x \ge 0$, and $\displaystyle \lim_{x \to \infty} ~ f(x) = M - R$, the graph of $f(x)$ is increasing and concave down, approaching a horizontal asymptote as $x \to \infty$. At the right is a sample graph with $M = 5$, $K = 1$, and $R = 2$. Note that the value of $K$ has no effect on the long term behaviour of $f$, but does affect the slope and concavity of the graph.
            ii. A function $x(t)$ which might describe the daily fluctuation in light intensity is $x(t) = B + A \cos{(\omega t - \phi)}$, where $\omega$ is related to the number of hours in the day, and $B - A$ and $B + A$ are the minimum and maximum intensity of light, respectively.
            iii. The rate $f(x)$ of photosynthesis would also be affected by, for example, the season (low or none in winter, high in summer), latitude (which affects the intensity of sunlight received), pollution (which coats leaves and inhibits photosynthesis), and the presence of other vegetation or buildings (which shade the plant).

        b.  <!-- -->

            i.  Assuming that the total illumination is the sum of that from the two sources, an equation for the total illumination $I(x)$ on an object at any point $x$ for $0 \lt x \lt x_0$ is

                $$
                I(x) = k\dfrac{S_1}{x^2} + k \dfrac{aS_1}{(x_0 - x)^2}
                $$

                where $k$ is a positive constant of proportionality.

            ii. ![Graph of I(x) for x0 = 3 and a = 8, as described in solution](../../../assets/cemc/calculus-and-vectors/bbe5988f-answer-solution2bii.png)

                The graph of $I(x)$ for $x_0 = 3$ and $a = 8$ is shown at the right. The illumination is unbounded as $x$ nears either source (as shown by the vertical asymptotes at $x = 0$ and $x = 3$ ), and is a minimum at a point closer to the source of lower strength, as one would expect.

                Note: The values of $k$ and $S_1$ in this context are arbitrary and do not affect the shape of the graph, but rather only the scale on the vertical asxis. We have assumed $kS_1 = 1$ in this plot.

        c.  ![Graph of f(x) = -k/x^2 + k/(x0 - x)^2 for k = 1, x0 = 2, as described in solution](../../../assets/cemc/calculus-and-vectors/2b206a31-answer-solution2c.png)

            Supposing that the positive charges are at $x = 0$ and $x = x_0$, and the negative charge is at $x$ for $0 \lt x \lt x_0$, the equation for the resultant force $f(x)$ on the negative charge is

            $$
            f(x) = -\frac{k}{x^2} + \frac{k}{(x_0 - x)^2}
            $$

            where $k$ is a positive constant of proportionality.

            A sample qualitative graph of $f(x)$ is shown at the right, with $k = 1$ and $x_0 = 2$. The force is unbounded as the negative and positive charges approach arbitrarily close to one another: negatively as $x \to 0^+$ and positively as $x \to 2^-$. Unlike the illumination function $I(x)$, $f(x)$ has no relative extreme.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Suppose two real roots $r_1$ and $r_2$ exist in $(-1, 1)$. Then, $f(r_1) = 0 = f(r_2)$.

            Since $f(x)$ is continuous and differentiable for all real $x$, it is continuous and differentiable on $[r_1, r_2]$. Thus we can apply Rolle's theorem, which implies that $f'(c) = 0$ for some $c$ in the interval $(r_1, r_2)$.

            However, $f'(x) = 3x^2 - a$ for any $b$, so $f'(c) = 0$ gives $c = \pm \sqrt{\frac{a}{3}}$.

            If $a \geq 3$, then $\left\lvert c \right\rvert \geq 1$, so $c$ is **not** in $(r_1, r_2)$ by the original assumption. Hence, we have a contradiction, and the desired result has been shown.

            The situation is illustrated in the two graphs below:

            ![Graphs of y=f(x) for a=1, b0, b=0, and b0; when b=0, roots are -1, 1](../../../assets/cemc/calculus-and-vectors/c6f71ff6-answer-solution4a-left.png) ![Graphs of y=f(x) for a=4, b0, b=0, and b0; in all cases, at most one root in interval (-1, 1)](../../../assets/cemc/calculus-and-vectors/6a0acfe3-answer-solution4a-right.png)

        b.  <!-- -->

            i.  Define a new function $h(x) = f(x) - g(x)$. By the derivative rules, $h(x)$ is differentiable for all real $x$ as well, and hence is also continuous. Thus, we can apply the mean value theorem (MVT) on any interval of the reals. Further, $h'(x) = f'(x) - g'(x) \gt 0$ (since $f'(x) \gt g'(x)$), and $h(a) = f(a) - g(a) = 0$.

                Apply the MVT to $h(x)$ on the interval $[a, x]$ for any $x$ such that $x \gt a$. Then, there exists a value of $c$ in $(a, x)$ such that $h'(c) = \dfrac{h(x) - h(a)}{x - a} = \dfrac{h(x)}{x - a}$.

                Noting that $h'(c) \gt 0$ (since $h(x) \gt 0$ for all real $x$) and $x - a \gt 0$ (since $x \gt a$), we see that $h(x)$ must also be positive. That is, $f(x) - g(x) \gt 0$, or $f(x) \gt g(x)$ for any $x \gt a$.

                A similar approach using $h(x)$ proves the result for $x \lt a$.

            ii. A simple counter-example which illustrates that the results of part i) do not hold if $f(a) \neq g(a)$ is $f(x) = e^x$ and $g(x) = 2e^{-x}$, with $a = 0$. Since $f'(x) = e^x$ and $g'(x) = -2e^{-x}$, clearly $f'(x) \gt g'(x)$ for all real $x$, but $f(a) = f(0) = 1$ which does not equal $g(a) = g(0) = 2$. In this case, $f(x) \gt g(x)$ only for $x \gt \frac{\ln{2}}{2}$, not for $x \gt 0$.

        c.  <!-- -->

            i.  False; the two could be tied for the entire race.
            ii. False; each could change their speed during the race and still keep the same overall time.
            iii. True; apply Rolle's theorem to the difference $h(t) = s_1(t) - s_2(t)$ in their displacements on the time interval $a \leq t \leq b$ of the race.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Below are possible graphs for the two cases: $f$ being of even degree (left) and $f$ being of odd degree (right).

            ![Graph with characteristics specified in question; even degree](../../../assets/cemc/calculus-and-vectors/3bda076f-answer-solution6a-even.png) ![Graph with characteristics specified in question; odd degree](../../../assets/cemc/calculus-and-vectors/74a5465f-answer-solution6a-odd.png)

            Since there are four critical points, $f$ must be of at least degree $5$; however, note that $f'' = 0$ does not necessarily imply a point of inflection (consider $f(x) = x^4$ at $x = 0$). The point $(3, f(3))$ is such a point in both the odd and even degree cases - a “flatter” minimum. Similarly, the point $(-1, f(-1))$ is such a point in the odd degree case - a “flatter” maximum, with $f''(-1) = 0$. Note that the precise shape of valid graphs may vary but their end behaviour must be the same.

        b.  To the right is the graph $y = g(x)$ of the polynomial given in the question. To see why $g$ must be at least $5^{th}$ degree, note that:

            <!-- -->

            i.  $g(x)$ has at least two distinct $x$-intercepts of order $1$ (at $x_2, x_3$), and at least one $x$-intercept of order $2$ (at $x_6$), so it must be at least degree $4$
            ii. $g(x)$ has at least three points of inflection (at $x_1, x_4, x_5$), so $g''$ must be of at least degree $3$, implying that $g(x)$ is at least degree $5$
            iii. $g(x) \to \infty$ as $x \to \infty$, but it is not clear what $g(x)$ tends to as $x \to -\infty$; if it bends over and goes to $-\infty$, then there will be at least $3$ distinct roots and one repeated root, which implies that it is of degree at least $5$; if it goes to $\infty$ as $x \to -\infty$, then the polynomial must be of even degree and hence, using the reasoning from point ii), must be of at least degree $6$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The relative extremes of the cubic polynomial $f(x) = x^3 - 3ax^2 + 3x + 1$ occur where

            $$
            f'(x) = 3x^2 - 6ax + 3 = 0
            $$

            or $x^2 - 2ax + 1 = 0$.

            Thus, $x = a \pm \sqrt{a^2 - 1}$, which requires that $\left\lvert a \right\rvert \gt 1$ for distinct real roots. The maximum occurs before the minimum because the lead term in $f(x)$ is $x^3$, which implies that $f(x)$ goes to $+\infty$ as $x \to +\infty$ and $f(x)$ goes to $-\infty$ as $x \to -\infty$.

            Thus, the maximum $P~(x_1, y_1)$ occurs at $x_1 = a - \sqrt{a^2 - 1}$ and the minimum $Q~(x_2, y_2)$ at $x_2 = a + \sqrt{a^2 - 1}$. Alternatively, apply the second derivative test, noting that $f''(x_1) \lt 0$ while $f''(x_2) \gt 0$.

        b.  For $a = 2$, $f'(x) = 3x^2 - 12x + 3$, and $f''(x) = 6x - 12$. Thus, there is a single point of inflection $R(x_3, y_3)$ at $x_3 = 2$ and the extremes occur at $x_1 = 2 - \sqrt{3}$ and $x_2 = 2 + \sqrt{3}$.

            To show that $R$ is the midpoint of $PQ$, we must show that $\frac{1}{2} \left( x_1 + x_2 \right) = x_3$, and that $\frac{1}{2} \left( f(x_1) + f(x_2) \right) = f(x_3)$.

            Since $x_1 + x_2 = 4$ and $x_3 = 2$, the first condition is satisfied. A little algebra shows that $f(x_1) = -9 + 6\sqrt{3}, f(x_2) = -9 - 6\sqrt{3}$, and $f(x_3) = -9$, so the second condition is also satisfied.

        c.  <!-- -->

            i.  Substituting $u = x + r$ reveals that the translated function $f(x) = g(x + r)$ has the form

                $$
                f(x) = x^3 + (3r + A)x^2 + (3r^2 + 2Ar + B)x + r^3 + Ar^2 + Br + C
                $$

                Comparing this to the desired form $f(x) = x^3 - 3ax^2 + bx$, we see that $-3a = 3r + a$, so $a = -r - \dfrac{A}{3}$ and $b = 3t^2 + 2Ar + B$. The constant term $r^3 + Ar^2 + Br + C$ is zero since $r$ is a root of $g$.

            ii. Since $f(0) = g(r) = 0$, the translation results in a shift of the root $u = r$ to $x = 0$. The other two roots $r_1 \lt r_2$ of $f(x)$ occur where $x^2 - 3ax + b = 0$, so

                $$
                r_1 = \dfrac{3a - \sqrt{9a^2 - 4b}}{2}, r_2 = \dfrac{3a + \sqrt{9a^2 - 4b}}{2}
                $$

                Then, the required condition on the constants $a$ and $b$ such that $r_1, r_2$ are real and distinct is that $9a^2 \gt 4b$. Note that this condition is always true if $a \neq 0$ and $b \lt 0$; if $b \gt 0$, then we need $\left\lvert a \right\rvert \gt \frac{2}{3}b$.

            iii. Below are three sketches of typical graphs of the cubic $f(x) = x^3 - 3ax^2 + bx$ for each of $b \lt 0, b = 0, b \gt 0$; the graphs generated when $a \lt 0$ and $a \gt 0$ are plotted on the same set of axes. The fourth graph shows the curve formed when $a = 0$, with typical graphs for $b \lt 0, b = 0$, and $b \gt 0$.

                ![Cubics with three distinct roots, tangent negative slope at x=0](../../../assets/cemc/calculus-and-vectors/e9b46618-answer-solution8ciii-1.png) ![Cubics with one single root, one double root, tangent has zero slope at x=0](../../../assets/cemc/calculus-and-vectors/8de391d5-answer-solution8ciii-2.png)

                ![Cubics with three distinct roots, tangent positive slope at x=0](../../../assets/cemc/calculus-and-vectors/9c01a905-answer-solution8ciii-3.png) ![For b0, cubic with three distinct roots, one at x=0; for b=0, triple root at x=0;b0,single root at x=0](../../../assets/cemc/calculus-and-vectors/78541e32-answer-solution8ciii-4.png)

            iv. The extremes of $f(x)$ occur where $f'(x) = 3x^2 - 6ax + b = 0$. Thus the maximum $P~(x_1, y_1)$ is at $x_1 = a - \sqrt{a^2 - \frac{b}{3}}$, and the minimum $Q~(x_2, y_2)$ is at $x_2 = a + \sqrt{a^2 - \frac{b}{3}}$.

            v.  From part iv), $f(x)$ has a double root at $x = 0$ if $b = 0$ and $a \neq 0$. In this case, the second extreme occurs at $x = 2a$, and the third root is at $x = 3a$, giving the required $\frac{2}{3}$ ration from $x = 0$. The point of inflection is at $x = a$, which is $\frac{1}{3}$ as far from $x = 0$ as the root $x = 3a$.

            vi. The single point of inflection of the graph of $f(x)$ occurs where $f''(x) = 0$, or $6(x - a) = 0$; that is, at the point $S~(a, f(a)) = (a, a(b - 2a^2))$.

                Note that $x = a$ lies halfway between $x_1 = a - \sqrt{a^2 - \frac{b}{3}}$ and $x_2 = a + \sqrt{a^2 - \frac{b}{3}}$.

                Let $\beta = \sqrt{a^2 - \frac{b}{3}}$. Substitute $x_1 = a - \beta$ and $x_2 = a + \beta$ into $f(x)$ and simplify to obtain $f(x_1) = -2a^3 + 2a^2\beta - \frac{2}{3}b\beta + ab$ and $f(x_2) = -2a^3 - 2a^2\beta + \frac{2}{3}b\beta + ab$. Then, $\dfrac{f(x_1) + f(x_2)}{2} = \dfrac{-4a^3 + 2ab}{2} = -2a^3 + ab = a(b - 2a^2)$, and thus $S$ is the midpoint of $PQ$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Since $f(x) = x(x^3 - cx + 1)$, the obvious point common to all such curves is $(0, 0)$. The tangent slope in general is $f'(x) = 4x^3 - 2cx + 1$, so $f'(0) = 1$ for any value of $c$. Hence, the tangent line common to all such curves is $y = x$.

        b.  Since $f''(x) = 12x^2 - 2c$, any point of inflection must satisfy $x = \pm \sqrt{\frac{c}{6}}$. Thus there are no points of inflection if $c \lt 0$.

            If $c = 0$ then $f''(x) = 12x^2 = 0$ at $x = 0$; however, $12x^2$ does not change sign at $x = 0$, so the concavity does not change, and hence there is no point of inflection when $c = 0$.

            If $c \gt 0$ then the two points of inflection at $x = \pm \sqrt{\frac{c}{6}}$ are symmetrically located about $x = 0$.

        c.  Since the coefficient of $x^4$ is positive, any such quartic function goes to $+\infty$ both as $x \rightarrow +\infty$ and as $x \rightarrow -\infty$. If there are no points of inflection, the curve is always concave upward and resembles a “tilted” version of $y=x^4$, with slope $1$ at $x=0$. Thus, it crosses the $x$-axis just twice; once for a negative value of $x$ and again at $x= 0$. Then, there are two solutions to $f(x) = 0$. Typical graphs for the cases ($c=-1$ and $c=0$) are shown on the graph in part e) below.

        d.  When there are two points of inflection the parameter $c$ is positive. Noting that $f^{''}(0)=-2c$, we see that how much the curve ‘bends’ downward at $x=0$ is determined by $c$. For ‘small’ $c$ (e.g., $c=1$ is shown on the graph below), there are still just two roots of $f(x)$ as in part c), because the curve does not bend downward enough to dip below the $x$-axis. But as the value of $c$ increases (e.g., $c=2$ and $c=4$ are shown below), the curve bends enough to do so, providing two more real roots, giving a total of four real roots . \
            Alternatively, we can argue that for sufficiently great positive $c$, the middle term in $f(x)=x^4 -cx^2+x$ becomes great enough to ‘drag’ the curve below the $x$-axis for some interval of positive values of $x$.

        e.  The graphs below of $y=f(x)$ reveal clearly how the shape of the graph changes as the constant $c$ varies. ![Graphs of f(x) for various values of c as described in parts a to d](../../../assets/cemc/calculus-and-vectors/5e539085-answer-solution10e.png)
