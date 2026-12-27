---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/159"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Application

## Exercises

1.  Further exploration of the limit theorems:

    <!-- -->

    a.  Let $f(x) = \dfrac{1}{x - 1}$ and $g(x) = \dfrac{4 - 3x}{1 - x}$

        <!-- -->

        i.  Does $\displaystyle \lim_{x \rightarrow 1} ~ f(x)$ exist? What about $\displaystyle \lim_{x \rightarrow 1} ~ g(x)$?
        ii. Could you use the limit sum rule to find $\displaystyle \lim_{x \rightarrow 1} ~ \left( f(x) + g(x) \right)$?
        iii. Does $\displaystyle \lim_{x \rightarrow 1} ~ \left( f(x) + g(x) \right)$ exist?

    b.  Let $f(x) = x^2 + 2x$ and $g(x) = \dfrac{1}{x}$

        <!-- -->

        i.  Does $\displaystyle \lim_{x \rightarrow 0} ~ f(x)$ exist? What about $\displaystyle \lim_{x \rightarrow 0} ~ g(x)$?
        ii. Could you use the limit product rule to find $\displaystyle \lim_{x \rightarrow 0} ~ \left( f(x)g(x) \right)$?
        iii. Does $\displaystyle \lim_{x \rightarrow 0} ~ f(x)g(x)$ exist?

    c.  The limit sum and limit product theorems have the form

        “If A, **then** B”

        where A and B are mathematical statements. The *converse* of such a theorem is

        “If B, **then** A”

        For example, the converse of the limit sum theorem is

        “If $\displaystyle \lim_{x \rightarrow a} ~ \left( f(x) + g(x) \right)$ exists, **then** $\displaystyle \lim_{x \rightarrow a} ~ f(x)$ exists and $\displaystyle \lim_{x \rightarrow a} ~ g(x)$ exists”

        What do your results in part a) and part b) above tell you about the converses of the limit sum and limit product theorems?

2.  Creating a *continuous extension* of a function:

    <!-- -->

    a.  What is the domain $\mathcal{D}$ of the function $g(x) = \dfrac{x - 3}{\sqrt{5x + 1} - \sqrt{3x + 7}}$?

    b.  Determine $\displaystyle \lim_{x \rightarrow 3} ~ g(x)$

    c.  For what value of the constant $k$ is the function

        $$
        f(x) = \begin{cases} g(x), & \text{ if } x \in \mathcal{D} \\ k, & \text{ if } x = 3 \end{cases}
        $$

        continuous on its domain?

        *Comment:* The point $x = 3$ is called a *removable discontinuity* of $g(x)$ since $\displaystyle \lim_{x \rightarrow 3} ~ g(x)$ exists, allowing us to define the continuous function $f(x)$.

3.  Exploring rational functions: factors, asymptotes, and removable discontinuities:

    <!-- -->

    a.  A function $g(x)$ is the ratio of two quadratic polynomials. The numerator is $x^2 - 1$, and it is known that the graph $y = g(x)$ has a vertical asymptote at $x = 2$. It is also known that $g$ has a removeable discontinuity at $x = 1$, and that $\displaystyle \lim_{x \rightarrow 1} ~ g(x) = -2$.

        <!-- -->

        i.  Construct an equation for the function $g(x)$ and evaluate $\displaystyle \lim_{x \rightarrow \infty} ~ g(x)$.
        ii. Sketch the graph of $y = g(x)$.

    b.  Given the function $f(x) = \dfrac{x^3 + ax^2 + bx + 5}{x^3 + 2x^2 - x - 2}$, determine whether there are numbers $a$ and $b$ such that both $\displaystyle \lim_{x \rightarrow 1} ~ f(x)$ exists, and $\displaystyle \lim_{x \rightarrow - 1} ~ f(x)$ exists. If so, evaluate both limits.

4.  Using a transformation to find a limit:

    <!-- -->

    a.  Evaluate $\displaystyle \lim_{x\rightarrow a} \dfrac{x^3 - a^3}{x-a}$.
    b.  Now consider $\displaystyle \lim_{x \rightarrow a} \dfrac{x^{\frac{1}{3}} - a^{\frac{1}{3}}}{x-a}$. Let $u = x^{\frac{1}{3}}$, and $b = a^{\frac{1}{3}}$, and hence transform this to a limit in $u$ and $b$ which you can evaluate. Express your answer in terms of $a$.
    c.  Sketch a graph of the function $y = f(x) = x^{\frac{1}{3}}$ and pick a point $(x, x^{\frac{1}{3}})$ on the graph for some $x \gt 1$, but near to $1$. Suppose that $a = 1$ in part b). Hence interpret $\displaystyle \lim_{x \rightarrow 1} ~ \dfrac{x^{\frac{1}{3}} - 1}{x-1}$ both geometrically, and as a rate of change.

5.  Exploring a difference of infinities:

    Consider the function $f(x) = \sqrt{x^2 + 1} - x$.

    <!-- -->

    a.  Make an educated guess about the behaviour of $f(x)$ as $x \rightarrow \infty$ and as $x \rightarrow - \infty$. Justify your reasoning.
    b.  Evaluate $\displaystyle \lim_{x \rightarrow \infty} ~ f(x)$.

6.  A trigonometric limit:

    A surveyor takes sightings of the top, $P$, of a tree, with elevations $\theta, 2\theta$, and $3\theta$, as shown.

    ![Right triangle PDA; points B,C on AD; angle PAD=theta,angle PBD=2theta,angle PCD=3theta](../../../assets/cemc/calculus-and-vectors/1e086bb7-exercise6.png)

    <!-- -->

    a.  Use geometry and the sine law to show that

        $$
        \frac{AB}{BC} = \frac{\sin{(3\theta)}}{\sin{(\theta)}}
        $$

    b.  Write $\sin{(3\theta)} = \sin{(\theta + 2\theta)}$, and then use a trigonometric identity and limit laws to show that $\displaystyle \lim_{\theta \rightarrow 0}~\frac{\sin{(3\theta)}}{\sin{(\theta)}} = 3$

7.  A function $f$ is defined by

    $$
    f(x) = \begin{cases} \dfrac{\large \left \lvert x \right \rvert - \left \lvert x - 2 \right \rvert}{\large x - 1} & \text{if } x \neq 1 \\ 0 & \text{if } x = 1 \\ \end{cases}
    $$

    <!-- -->

    a.  Does $\displaystyle \lim_{x \rightarrow 1} ~ f(x)$ exist? Explain your answer.
    b.  Is $f$ continuous at $x = 1$? Why, or why not?
    c.  Sketch the graph of $f(x)$.

8.  A surprising limit!

    In the diagram, $C_1$ is a fixed circle $(x-a)^2 + y^2 = a^2$, of radius $a$, and $C_2$ is a smaller circle $x^2 + y^2 = u^2$, with variable radius $u$ such that $0 \lt u \lt a$. The point $P$ is $(0, u)$, and $Q$ is the first quadrant intersection of $C_1$ and $C_2$. The line through $P$ and $Q$ meets the $x$-axis at $R~(f(u), 0)$.

    ![C1,radius u,centre (0,0);C2,radius a,centre (a,0);line through (0,u),intersection of (C1,C2),x-axis](../../../assets/cemc/calculus-and-vectors/42ae8e41-exercise-solution8.png)

    <!-- -->

    a.  Show that, in terms of the variable $u$ and the constant $a$, $f(u) = \dfrac{u^2}{2a-\sqrt{4a^2 -u^2}}$
    b.  Hence evaluate $\displaystyle \lim_{u \rightarrow 0} ~ f(u)$.

9.  Functions of the form $f(x) = \dfrac{ax}{b+cx}$ have many applications in the sciences:

    <!-- -->

    a.  Suppose that the size of a population at time $t\geq 0$ is given by $N(t)=\dfrac{at}{b+t}$, where $a$ and $b$ are positive constants.

        <!-- -->

        i.  Determine the time $t_h$ at which $\,N(t_h ) = \frac{1}{2} a\,$.
        ii. Given that $\displaystyle \lim_{t \rightarrow \infty} ~ N(t) = 2.4 \times 10^4$, find the value of $a$. Hence interpret the role of the time $t_h$ found in part i).

    b.  In a predator-prey interaction, the function $g(x) = \dfrac{ax}{1+cx}$ represents the number of encounters of prey ($x$) per predator during the hunting period of the predators, where $a$ and $c$ are positive constants.

        <!-- -->

        i.  What happens to the encounters per predator as the number of prey, $x$, becomes very large (i.e. what is $\displaystyle \lim_{x \rightarrow \infty} ~ g(x)$)?
        ii. The constant $c$ in this model is proportional to the time the predator spends eating each prey. What effect does an increase in $c$ have on your answer in part i)? Explain why this is reasonable biologically.

    c.  The velocity $v$ of a chemical reaction involving enzymes is described by the Michaelis-Menten equation, $v = \dfrac{ax}{b+x}$, where $x$ is the substrate concentration. In light of your results from part a), explain the roles of the positive constants $a$ and $b$ in this model.

10. The Heaviside function $H$ is defined by

    $$
    H(t) = \begin{cases} 0 & \text{if } t \lt 0, \\ 1 & \text{if } t \geq 0. \end{cases}
    $$

    It is helpful in representing a physical phenomenon which is ‘switched on’ at $t = 0$.

    <!-- -->

    a.  Sketch the function $H( t - \pi )$ and show that $\displaystyle \lim_{t \rightarrow \pi} ~ H(t - \pi)$ does not exist.
    b.  Write out a definition of the function $g(t) = H(t) + H(t - \pi )$. (It will have three ‘pieces’.)
    c.  Define the function $f(t) = g(t)\cos{(t)}$, and sketch the graph of $y = f(t)$ on the interval $[-\pi,3\pi]$, indicating any points where $f$ is discontinuous. Explain your reasoning using the definition of continuity.

11. A “functional” equation to solve:

    A function $f(x)$ satisfies the equation $f(x) + xf(1 - x) = 1 + x^2$.

    <!-- -->

    a.  Determine an explicit equation for $f(x)$ in terms of $x$.

    b.  Show that

        $$
        \lim_{x \rightarrow \infty} ~ (f(x) - (2-x)) = 0
        $$

        that is, that $f(x)$ has an oblique asymptote $y = 2 - x$ as $x \rightarrow \infty$.

12. An interesting additional tool for evaluating limits:

    Consider the limit $\displaystyle \lim_{x \to 0} ~ \left\lvert x \right\rvert \sin{\left( \frac{\pi}{x} \right)}$. We cannot use the limit product rule to evaluate the limit since $\displaystyle \lim_{x \to 0} ~ \sin{\left( \frac{\pi}{x} \right)}$ does not exist.

    Looking at the plot of the function on the interval $\left[ -\frac{3}{2}, \frac{3}{2} \right]$\
    ![Graph of y=abs(x)sin(pi/x) between x=-1.5 and x=1.5; tight oscillations decreasing in amplitude towards origin](../../../assets/cemc/calculus-and-vectors/e2ab1b3d-exercise12-1.png)\
    notice that the oscillations grow increasingly more crowded as $x$ approaches $0$.

    Zooming in on $x = 0$ by decreasing the width of the interval to $[-1, 1]$ gives: ![Graph of y=abs(x)sin(pi/x) between x=-1 and x=1; tight oscillations decreasing in amplitude towards origin](../../../assets/cemc/calculus-and-vectors/56300c75-exercise12-2.png)

    Decreasing the width of the interval to $\left[ -\frac{1}{2}, \frac{1}{2} \right]$: ![Graph of y=abs(x)sin(pi/x) between x=-0.5 and x=0.5; tight oscillations decreasing in amplitude towards origin](../../../assets/cemc/calculus-and-vectors/5136714e-exercise12-3.png)

    Decreasing the width of the interval to $\left[ -\frac{1}{10}, \frac{1}{10} \right]$: ![Graph of y=abs(x)sin(pi/x) between x=-0.1 and x=0.1; tight oscillations decreasing in amplitude towards origin](../../../assets/cemc/calculus-and-vectors/5e6d2a94-exercise12-4.png)

    Observe that, no matter how small the viewing interval is, the function continues to oscillate extremely frequently as $x \to \infty$. However, the amplitude of the oscillations appear to decrease linearly as $x \to 0$, as if the function values are bound, or “hemmed in” by lines of unit slope (observe that the amplitude approximately equals the magnitude of the $x$ value, implying a slope of $1$ on the bounding lines). This appears to force the limit to $0$ as $x \to 0$.

    This behaviour is made more apparent by combining the function with the apparent bounds $\left\lvert x \right\rvert$ and $-\left\lvert x \right\rvert$ on the intervals $\left[ -1, 1 \right]$ (left) and $\left[ -\frac{1}{10}, \frac{1}{10} \right]$ (right).

    ![Graph of y=abs(x)sin(pi/x) between x=-1 and x=1; bounding lines abs(x) and -abs(x) drawn](../../../assets/cemc/calculus-and-vectors/d435e9f4-exercise12-5.png)

    ![Graph of y=abs(x)sin(pi/x) between x=-1 and x=1; bounding lines abs(x) and -abs(x) drawn](../../../assets/cemc/calculus-and-vectors/57eb71dc-exercise12-6.png)

    It is clear that the functions $\left\lvert x \right\rvert$ and $-\left\lvert x \right\rvert$ are acting to “funnel” the function $\left\lvert x \right\rvert \sin{\left( \frac{\pi}{x} \right)}$ towards a limit of $0$ as $x \to 0$. This is a result of the fact that the values of the sine function lie between $1$ and $-1$ for any value of the argument; that is,

    $-1 \leq \sin{\left( \tfrac{\pi}{x} \right)} \leq 1$ for all $x \neq 0$

    Thus, multiplying the inequality by $\left\lvert x \right\rvert$ (which is non-negative), we see that

    $-\left\lvert x \right\rvert \leq \left\lvert x \right\rvert \sin{\left( \tfrac{\pi}{x} \right)} \leq \left\lvert x \right\rvert$ for all $x \neq 0$

    Since both of the “outer” functions $\pm \left\lvert x \right\rvert$ approach $0$ as $x \to 0$, so also does the “inner” function $\left\lvert x \right\rvert \sin{\left( \frac{\pi}{x} \right)}$. Informally, the inner function gets “squeezed” or “sandwiched” between the two outer functions.

    The above example illustrates the **squeeze theorem**, which essentially says that

    If $m(x)$, $f(x)$, and $M(x)$ are all defined near $x = a$, and

    $$
    m(x) \leq f(x) \leq M(x)
    $$

    near $x = a$, with

    $$
    \lim_{x \to a} ~ m(x) = L = \lim_{x \to a} ~ M(x)
    $$

    then, we also have $\displaystyle \lim_{x \to a} ~ f(x) = L$.

    <!-- -->

    a.  Use the squeeze theorem to show that $\displaystyle \lim_{x \rightarrow 0} ~ x^2 \cos \left(\frac{2}{x}\right) = 0$.

    b.  The squeeze theorem can also be applied as $x \rightarrow \infty$. Given that

        $$
        \frac{3x-1}{x} \lt f(x) \lt 3 - \frac{1}{1+x^2} \text{for all } x \gt 10
        $$

        what is $\displaystyle \lim_{x \rightarrow \infty} ~ f(x)$?

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  Neither $\displaystyle \lim_{x \rightarrow 1} f(x)$ nor $\displaystyle \lim_{x \rightarrow 1} g(x)$ exist
            ii. No
            iii. Yes

        b.  <!-- -->

            i.  $\displaystyle \lim_{x \rightarrow 0} f(x)$ exists, but $\displaystyle \lim_{x \rightarrow 0} g(x)$ does not exist
            ii. No
            iii. Yes

        c.  The converses of the limit sum and limit product theorems are false.

    2.  <!-- -->

        a.  $\mathcal{D} = \{ x \mid - \frac{1}{5} \leq x \lt 3, 3 \lt x \lt \infty \}$
        b.  $4$
        c.  $k = 4$

    3.  <!-- -->

        a.  <!-- -->

            i.  $g(x) = \dfrac{x^2 - 1}{(x - 1)(x - 2)} = \dfrac{x^2 - 1}{x^2 - 3x + 2}; \displaystyle \lim_{x \rightarrow \infty} g(x) = 1$
            ii. $a = -5$ and $b = -1$; $f(x) = \dfrac{(x^2 - 1)(x - 5)}{(x^2 - 1)(x + 2)}$; $\displaystyle \lim_{x \rightarrow 1} ~ f(x) = -\frac{4}{3}$; $\displaystyle \lim_{x \rightarrow -1} = -6$

    4.  <!-- -->

        a.  $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{x^3 - a^3}{x - a} = 3a^2$
        b.  $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{x^{\frac{1}{3}} - a^{\frac{1}{3}}}{x - a} = \frac{1}{3a^{\frac{2}{3}}}$
        c.  ![Graph of f(x)=x^(1/3) with secant line drawn through (1.1,f(1.1)) and (1,1)](../../../assets/cemc/calculus-and-vectors/4160b09b-answer-solution4c.png)\
            $\displaystyle \lim_{x \rightarrow 1} ~ \dfrac{x^{\frac{1}{3}} - 1}{x - 1}$ is slope of tangent to $f(x) = x^{\frac{1}{3}}$ at $x = 1$; it is the instantaneous rate of change of $f(x)$ with respect to $x$ at $x = 1$.

    5.  <!-- -->

        a.  Function goes to $0$ as $x \to \infty$; function goes to infinity as $x \to -\infty$
        b.  $0$

    6.  <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.

    7.  <!-- -->

        a.  Yes; $\displaystyle \lim_{x \rightarrow 1} ~ f(x) = 2$
        b.  No; $\displaystyle \lim_{x \rightarrow 1} ~ f(x) = 2 \neq 0 = f(1)$
        c.  ![y=-2/(x-1) for x=0; y=2 for 0x1,1x2;(1,0) for x=1;2/(x-1) for x=2](../../../assets/cemc/calculus-and-vectors/c014da8e-answer7.png)

    8.  <!-- -->

        a.  Proof\. See solutions.
        b.  $4a$

    9.  <!-- -->

        a.  <!-- -->

            i.  $t_h = b$
            ii. $\displaystyle a = 2.4 \times 10^4 = \lim_{t \rightarrow \infty} ~ N(t)$; $t_h$ is the time when population reaches half its limiting size

        b.  <!-- -->

            i.  $\displaystyle \lim_{x \rightarrow \infty} ~ g(x) = \frac{a}{c}$
            ii. Increasing $c$ decreases number of encounters between predator and prey

        c.  $a$ is the limiting velocity of reaction; $b$ is substrate concentration when $v = \frac{a}{2}$

    10. <!-- -->

        a.  ![y=0 from -infinity to pi; y=1 from pi to infinity](../../../assets/cemc/calculus-and-vectors/d7c84286-answer-solution10a.png)\
            Limit does not exist because of jump discontinuity

        b.  &nbsp;

            $$
            g(t) = H(t) + H(t - \pi) = \begin{cases} 0 & \text{if } t \lt 0 \\ 1 & \text{if } 0 \leq t \lt \pi \\ 2 & \text{if } t \geq \pi \\ \end{cases}
            $$

        c.  ![y=0 from -infinity to 0,y=cosx from 0 to pi,y=2cosx from -pi to infinity](../../../assets/cemc/calculus-and-vectors/1b9d9066-answer-solution10c.png)\
            $f$ is discontinuous at $t = 0$ and $t = \pi$.

    11. <!-- -->

        a.  $f(x) = \dfrac{ 1- 2x + 3x^2 - x^3}{1 - x + x^2}$
        b.  $\displaystyle \lim_{x \rightarrow \infty} ~ ( f(x) - (2 - x) ) = \lim_{x \rightarrow \infty} ~ \dfrac{-1 + x}{1 - x + x^2} = 0$

    12. <!-- -->

        a.  No answer provided.
        b.  Proof\. See solution.
        c.  $\displaystyle \lim_{x \rightarrow \infty} ~ f(x) = 3$

??? success "Solutions"

    1.  There is no solution provided for this question

    2.  <!-- -->

        a.  To find the domain $\mathcal{D}$ of the function $g(x) = \dfrac{x-3}{\sqrt{5x+1}-\sqrt{3x+7}}$, we must ensure that both square roots are real, and that the denominator is non-zero.

            Since $5x + 1 \geq 0$ for $x \geq - \frac{1}{5}$, and $3x+7 \geq 0$ for $x \geq -\frac{7}{3}$, we see that both square roots will be real if $x \geq -\frac{1}{5}$. Note $\sqrt{5x+1}=\sqrt{3x+7}$ if $5x+1=3x+7$, so the denominator is zero if $x = 3$. Thus, the domain of $g(x)$ is $\mathcal{D} = \{x \mid -\frac{1}{5} \leq x \lt 3 \text{ or } 3 \lt x \lt \infty\}$.

        b.  Rationalizing the denominator and simplifying, we have

            $$
            \begin{align*} \lim_{x \rightarrow 3}g(x) &= \lim_{x\rightarrow 3} \dfrac{x-3}{(\sqrt{5x+1}-\sqrt{3x+7})} \dfrac{(\sqrt{5x+1}+\sqrt{3x+7})}{(\sqrt{5x+1}+\sqrt{3x+7})}\\ &= \lim_{x\rightarrow 3}\dfrac{(x-3)(\sqrt{5x+1}+\sqrt{3x+7})}{5x+1-(3x+7)}\\ &= \lim_{x\rightarrow 3}\dfrac{(x-3)(\sqrt{5x+1}+\sqrt{3x+7})}{2x-6}\\ &= \lim_{x\rightarrow 3}\dfrac{(\sqrt{5x+1}+\sqrt{3x+7})}{2}\\ &= 4 \qquad \text{by limit properties.} \end{align*}
            $$

        c.  Thus, we see that by defining $f(3) = k=4$, the function

            $$
            f(x) = \begin{cases} g(x), & \text{if } x \in \mathcal{D} \\ 4, & \text{if } x=3 \end{cases}
            $$

            will be continuous for all $x \geq -\frac{1}{5}$, since $\displaystyle \lim_{x \rightarrow 3} ~ f(x) = \lim_{x \rightarrow 3} g(x) = 4 = f(3)$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  To evaluate $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{x^3 - a^3}{x-a}$, we factor the numerator, giving

            $$
            x^3 - a^3 = (x-a)(x^2 + ax + a^2)
            $$

            Thus, $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{x^3 - a^3}{x-a} = \lim_{x \rightarrow a}{(x^2 + ax + a^2 = 3a^2})$ by the limit sum rule.

        b.  Since $u = x^{\frac{1}{3}}$ and $b=a^{\frac{1}{3}}$ imply $x = u^3$ and $a = b^3$, we see that

            $$
            \lim_{x \rightarrow a} ~ \frac{x^{\frac{1}{3}} - a^{\frac{1}{3}}}{x-a} = \lim_{u \rightarrow b} \frac{u-b}{u^3 - b^3} = \lim_{u \rightarrow b} \frac{1}{\frac{u^3 - b^3}{u - b}} = \frac{1}{3b^2}
            $$

            using the result of part a). But $b^2 = a^{\frac{2}{3}}$, giving $\displaystyle \lim_{x \rightarrow a} ~ \dfrac{x^{\frac{1}{3}} - a^{\frac{1}{3}}}{x-a} = \dfrac{1}{3a^{\frac{2}{3}}}$.

        c.  The graph of the function $y = f(x) = x^{\frac{1}{3}}$ reveals that geometrically, $\displaystyle \lim_{x \rightarrow 1} ~ \dfrac{x^{\frac{1}{3}} - 1}{x-1}$ is the slope of the tangent to $y = f(x) = x^{\frac{1}{3}}$ at $x = 1$. It also gives the instantaneous rate of change of $f(x)$ with respect to $x$ at $x = 1$.

    5.  There is no solution provided for this question.

    6.  ![Right triangle PDA;B,C on AD;angle PAD=theta,angle PBD=2theta,angle PCD=3theta,angle PBA=alpha,angle PCA=beta](../../../assets/cemc/calculus-and-vectors/7e54d2a3-solution6.png)

        <!-- -->

        a.  From the diagram, $\alpha + 2\theta=\pi$, and $\alpha + \theta + \angle APB = \pi$, so $\angle APB = \theta$. Thus $\triangle{APB}$ is isosceles, and $AB = BP$

            Similarly, $\beta + 3\theta = \pi$, and $\beta + 2\theta + \angle BPC = \pi$, so $\angle BPC = \theta$.

            The sine law gives $\dfrac{BP}{\sin{(\beta)}} = \dfrac{BC}{\sin{(\theta)}}$. Hence

            $$
            \frac{AB}{BC} = \frac{BP}{BC} = \frac{\sin{(\beta)}}{\sin{(\theta)}} = \frac{\sin{(\pi - 3\theta)}}{\sin{(\theta)}} = \frac{\sin{(3\theta)}}{\sin{(\theta)}}
            $$

        b.  Using the compound angle formula for sine, $\sin {(3\theta)} = \sin{(\theta + 2\theta)} = \sin{(\theta)} \cos{(2\theta)} + \cos{(\theta)} \sin{(2\theta)}$. Thus,

            $$
            \begin{align*} \lim_{\theta \rightarrow 0} ~ \frac{\sin{(3\theta)}}{\sin{(\theta)}} &= \lim_{\theta \rightarrow 0} ~ \dfrac{\sin{(\theta)}\cos{(2\theta)} + \cos{(\theta)}\sin{(2\theta)}}{\sin{(\theta)}} \\ &= \lim_{\theta \rightarrow 0} ~ \left( \cos{(2\theta)} + \dfrac{2 \cos{(\theta)} \sin{(\theta)}\cos{(\theta)}}{\sin{(\theta)}} \right) \\ & = \cos{(2\theta)} + 2\cos^2{(\theta)} \end{align*}
            $$

            Applying the limit sum rule gives $\displaystyle \lim_{\theta \rightarrow 0} ~ \dfrac{\sin{(3\theta)}}{\sin{(\theta)}} = 1 + 2 = 3$.

    7.  There is no solution provided for this question.

    8.  ![C1,radius u,centre (0,0);C2,radius a,centre (a,0);line through (0,u),intersection of (C1,C2),x-axis](../../../assets/cemc/calculus-and-vectors/42ae8e41-exercise-solution8.png)

        <!-- -->

        a.  Expanding the equation that defines $C_1$ gives

            $$
            \begin{align*} (x - a)^2 + y^2 &= a^2 \\ x^2 - 2ax + a^2 + y^2 &= a^2 \\ x^2 + y^2 &= 2ax \\ \end{align*}
            $$

            and comparing this with the equation for $C_2$ gives $x^2 + y^2 = u^2 = 2ax$. Solving, we see $x = \dfrac{u^2}{2a}\quad (1)$.

            Substituting $(1)$ into the equation for $C_2$ to find the positive value of $y$,

            $$
            \begin{align*} x^2 + y^2 &= u^2 \\ y^2 &= u^2 - \frac{u^4}{4a^2} \\ &= u^2\left( 1 - \frac{u^2}{4a^2} \right) \\ y &= u\sqrt{ 1 - \frac{u^2}{4a^2} } & (u \gt 0) \\ \end{align*}
            $$

            Since $P$ is the point $(0, u )$ and $Q$ is the point $\left( \frac{u^2}{2a}, u\sqrt{1 - \frac{u^2}{4a^2}} \right)$, the slope of $PQ$ is $m = \dfrac{ u - u\sqrt{1 - \frac{u^2}{4a^2}} }{ 0 - \frac{u^2}{2a}} = \dfrac{\sqrt{4a^2 - u^2} - 2a}{u}$. The line $PQR$ has equation $y - u = m(x - 0)$. From the diagram, when $y = 0$ on $PQ$, $x = f(u)$, so

            $$
            \begin{align*} -u &= m(f(u)) \\ f(u) &= -\frac{u}{m} \\ &= -\frac{u}{m} \\ &= \dfrac{-u}{-\frac{2a - \sqrt{4a^2 - u^2}}{u}} \\ &= \dfrac{u^2}{2a - \sqrt{4a^2 - u^2}} \\ \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \lim_{u \rightarrow 0} ~ f(u) &= \lim_{ u \rightarrow 0} ~ \frac{u^2}{2a - \sqrt{4a^2 - u^2}} \\ &= \lim_{ u \rightarrow 0} ~ \frac{u^2}{2a - \sqrt{4a^2 - u^2}} \left( \frac{2a + \sqrt{4a^2 - u^2}}{2a + \sqrt{4a^2 - u^2}} \right) \\ &= \lim_{ u \rightarrow 0} ~ \frac{u^2(2a + \sqrt{4a^2 - u^2})}{4a^2 - (4a^2 - u^2)} \\ &= \lim_{ u \rightarrow 0} ~ \frac{u^2(2a + \sqrt{4a^2 - u^2})}{u^2} \\ \end{align*}
            $$

            The denominator simplifies to $u^2$, cancelling the $u^2$ in the numerator; thus

            $$
            \lim_{u \to 0} ~ f(u) = \lim_{u \to 0} ~ \left( 2a + \sqrt{4a^2 - u^2} \right) = 4a
            $$

    9.  There is no solution provided for this question.

    10. The Heaviside function $H$ is defined by

        $$
        H(t)=\begin{cases} 0, & \text{if }t \lt 0, \\ 1, & \text{if }t \geq 0. \end{cases}
        $$

        It is helpful in representing a physical phenomenon which is ‘switched on’ at $t=0$.

        <!-- -->

        a.  ![y=0 from -infinity to pi; y=1 from pi to infinity](../../../assets/cemc/calculus-and-vectors/d7c84286-answer-solution10a.png)Since

            $$
            H(t - \pi) = \begin{cases} 0, & \text{if } t \lt \pi, \\ 1, & \text{if } t\geq \pi , \end{cases}
            $$

            we see that $\displaystyle \lim_{t \rightarrow \pi^+} ~ H(t - \pi) = 1,$ while $\displaystyle \lim_{t \rightarrow \pi^-} H(t - \pi) = 0$. Thus $\displaystyle \lim_{t \rightarrow \pi} ~ H(t-\pi)$ does not exist.

        b.  When $t \lt 0$, $H(t) = 0 = H(t - \pi)$, so $g(t) = H(t) + H(t - \pi) = 0$ when $t \lt 0$.\
            When $0 \leq t \lt \pi$, $H(t) = 1$ since $t \geq 0$ and $H(t - \pi) = 0$, so $g(t) = H(t) + H(t - \pi) = 1$ when $0 \leq t \lt 0$.\
            When $t \geq \pi$, $H(t) = 1$ since $t \geq \pi \gt 0$ and $H(t - \pi) = 1$, so $g(t) = H(t) + H(t - \pi) = 2$ when $t \geq \pi$. Therefore,

            $$
            g(t) = H(t) + H(t-\pi ) = \begin{cases} 0, & \text{if }t \lt 0, \\ 1, & \text{if }0 \leq t \lt \pi, \\ 2, & \text{if }t\geq \pi \end{cases}
            $$

        c.  ![y=0 from -infinity to 0,y=cosx from 0 to pi,y=2cosx from -pi to infinity](../../../assets/cemc/calculus-and-vectors/1b9d9066-answer-solution10c.png)Multiplying $g(t)$ by $\cos{(t)}$, we have

            $$
            f(t) = g(t)\cos{(t)} = \begin{cases} 0, & \text{if }t \lt 0, \\ \cos{(t)}, & \text{if }0 \leq t \lt \pi, \\ 2\cos{(t)}, & \text{if }t\geq \pi \end{cases}
            $$

            Thus $f$ is discontinuous at the points $t=0$ and $t=\pi$, since the left and right hand limits of $f$ are not equal at these points. Therefore, the limits do not exist and the function cannot be continuous.

    11. There is no solution provided for this question.

    12. <!-- -->

        a.  There is no solution provided for this question.

        b.  Since $-1 \leq \cos \frac{2}{x} \leq 1$ for all $x \neq 0$, we have $-x^2 \leq x^2 \cos \frac{2}{x} \leq x^2$ for all $x \neq 0$. Thus, since $\displaystyle \lim_{x \rightarrow 0} -x^2 = 0 = \lim_{x \rightarrow 0} ~ x^2$, the squeeze theorem guarantees that $\displaystyle \lim_{x \rightarrow 0} ~ x^2 \cos \frac{2}{x} = 0$.

        c.  Given that

            $\dfrac{3x-1}{x} \lt f(x) \lt 3 - \dfrac{1}{1+x^2}$ for $x \gt 10$

            and noting that both $\displaystyle \lim_{x \rightarrow \infty} ~ \dfrac{3x-1}{x} = \lim_{x \rightarrow\infty} \left( 3 - \dfrac{1}{x} \right) = 3$ and $\displaystyle \lim_{x \rightarrow \infty} ~ \left( 3 - \dfrac{1}{1+x^2} \right) = 3$, we can apply the squeeze theorem as $x \rightarrow \infty$ to state that $\displaystyle \lim_{x \rightarrow \infty} ~ f(x) = 3$ as well.
