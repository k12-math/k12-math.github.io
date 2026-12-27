---
title: "Enrichment, Extension, and Application"
source: "https://courseware.cemc.uwaterloo.ca/11/24/assignments/366"
course: "Calculus and Vectors"
---

# Enrichment, Extension, and Application

## Exercises

1.  *Derivative Play*

    <!-- -->

    a.  Find the derivative of each function, then show that they are equal.

        <!-- -->

        i.  $f(x) = \sin(2x)\cos(2x)$
        ii. $g(x) = \frac{1}{2}\sin(4x)$

    b.  For $f(x) = \dfrac{\sin^2(x)}{1 + \cot(x)} + \dfrac{\cos^2(x)}{1 + \tan(x)}$, show that $f'(x) = -\cos(2x)$.

    c.  Use implicit differentiation to find $y'(1)$ if $y(x)$ is defined by the equation

        $$
        x^3 + \tan(y) = 2x
        $$

        for $-\frac{\pi}{2} \lt x \lt \frac{\pi}{2}$.

    d.  Find all the critical points of the function $f(x) = \cos\left( x + \frac{1}{x} \right)$.

    e.  Use *logarithmic differentiation* to find each of the following derivatives:

        <!-- -->

        i.  $y'(x)$ for $y = x^{\ln(x)}$ on $x \gt 0$
        ii. $y'\left( \frac{\pi}{2} \right)$ for $y = x^{\sin(x)}$

2.  *Limit Play*

    <!-- -->

    a.  *Note: If you have not studied the fundamental trigonometric limit $\displaystyle \lim_{\theta \to 0} ~ \dfrac{\sin(\theta)}{\theta}$ before, please take some time to carefully read the Appendix included at the end of this problem set before proceeding.*

        Recall that the limit $\displaystyle ~ \lim_{h \to 0} ~ \dfrac{\cos{(h)} - 1}{h}$ is needed to prove that $\dfrac{d}{dx} \Big( \sin(x) \Big) = \cos(x)$. Use the substitution $h = 2u$ and the trigonometric identity $\cos{(2u)} = 1 - 2\sin^2{(u)}$ to rewrite this limit, and hence prove that it equals $0$.

    b.  Using algebraic manipulation and the fact that $\displaystyle \lim_{x \to 0} ~ \dfrac{\sin(x)}{x} = 1$, evaluate each of the following limits:

        <!-- -->

        i.  $\displaystyle \lim_{x \to 0} ~ \dfrac{x^2 (3 + \sin(x))}{(x + \sin(x))^2}$
        ii. $\displaystyle \lim_{x \to 0} ~ \dfrac{\tan(x) \sin(2x)}{x^2}$
        iii. $\displaystyle \lim_{u \to \infty} ~ u \sin{\left( \dfrac{1}{u} \right)}$ (Hint: Let $x = \dfrac{1}{u}$; what happens to $x$ as $u \to \infty$?)

3.  *From Graphs to Roots*

    <!-- -->

    a.  Using suitable function graphs and their properties, show that the function

        $$
        f(x) = x^2 - \cos(x)
        $$

        satisfies $f(x) = 0$ for exactly two real numbers $a$ and $b$. State an interval containing $a$, and one containing $b$.

    b.  Find a root of $f(x) = \left\lvert \sin(2x) \right\rvert - \ln(x) - 1$ as follows:

        <!-- -->

        i.  Sketch the two graphs $y = \left\lvert \sin(2x) \right\rvert$ and $y = \ln(x) + 1$ on the same axes over the interval $-\pi \lt x \lt \pi$, showing all intercepts.
        ii. Explain, using the sketch from i), how you know that there is a number $b$ in $(0, 1]$ such that $f(b) = 0$.
        iii. Use Newton's method to find the value of $b$ accurate to $4$ decimal places.

4.  *Getting in the Swing of Things* ![Image of runner's arm as described in problem](../../../assets/cemc/calculus-and-vectors/e658a3bc-exercise4.png)

    A runner's elbow swings back and forth from the shoulder as he runs. This motion is illustrated in the diagram shown, where point $O$ is located at the runner's shoulder and point $P$ is located at the runner's elbow. If $y$ is the angle between a vertical line passing through $O$ and the line segment $OP$, then the motion of the elbow at $P$ can be described by

    $$
    y(t) = \frac{\pi}{8} \cos{(3\pi t)}
    $$

    where $t$ is in seconds.

    <!-- -->

    a.  Sketch a graph of $y(t)$ for $0 \leq t \leq 2$, and state the amplitude $A$ and the period $T$ of the motion. Label each point on your graph where $y(t) = A$.
    b.  If the distance $OP$ from the shoulder to the elbow is $30$ cm, what is the maximum value of the horizontal displacement $h$ of the elbow?
    c.  Assuming the runner takes $2$ steps per period of the elbow's swing, how many steps per minute does he take?
    d.  When someone decides to walk instead of run, how would the amplitude $A$ and period $T$ of $y(t)$ change?

5.  *Can you ‘induct’ this?*

    *The following problem requires an understanding of the method of **mathematical induction**. Ask a math educator or perform a web search for “mathematical induction” if you are unfamiliar with the concept.*

    Given $f(x) = \ln(x - 1)$ for $x \gt 1$, show that

    $$
    f^{(n)}(x) = \dfrac{(-1)^{n - 1} (n - 1)!}{(x - 1)^n}
    $$

6.  *The Invertibles!*

    <!-- -->

    a.  Consider the positive function $f(x) = \dfrac{1}{1 + e^x}$.

        <!-- -->

        i.  Determine the horizontal asymptotes of $y = f(x)$ by evaluating $\displaystyle \lim_{x \to \infty} f(x)$ and $\displaystyle \lim_{x \to -\infty} f(x)$.
        ii. Is $f(x)$ an even function, an odd function, or neither?
        iii. Find $f'(x)$ and $f''(x)$, and hence determine any relative extremes and/or points of inflection of $y = f(x)$.
        iv. Explain why $f$ has an inverse $f^{-1}$. Determine the inverse function $f^{-1}(x)$, and state its domain and range.
        v.  Sketch the graphs $y = f(x)$, $y = x$, and $y = f^{-1}(x)$ on the same set of axes, clearly indicating all asymptotes, relative extremes, and/or points of inflection of both $y = f(x)$ and $y = f^{-1}(x)$.

    b.  Repeat parts i) to v) of part a) for the function $f(x) = \ln{\left( x + \sqrt{x^2 + 1} \right)}$. (Hint: Show that $\left( x + \sqrt{x^2 + 1} \right)\left(-x + \sqrt{x^2 + 1} \right) = 1$.)

7.  *Squeezing Out Results!*

    <!-- -->

    a.  Suppose that a function $f(x)$ is defined as follows:

        $$
        f(x) = \begin{cases} x^2 \sin{\left( \frac{\pi}{x} \right)} & x \neq 0 \\ 0 & x = 0 \end{cases}
        $$

        <!-- -->

        i.  Show that $f(x)$ is continuous at $x = 0$ by proving that $f(0) = \displaystyle \lim_{x \to 0} ~ f(x)$.

            (Hint: Try using the squeeze theorem with $m(x) = -x^2$ and $M(x) = x^2$.)

        ii. Show that $f'(0) = \displaystyle \lim_{x \to 0} ~ \dfrac{f(x) - f(0)}{x}$ exists.

            (Hint: What squeeze theorem functions $m(x)$ and $M(x)$ do you need here?)

        iii. Is $f(x)$ continuously differentiable at $x = 0$, i.e. is $f'(x)$ continuous at $x = 0$?

            (Hint: Recall that a function $F$ is continuous at $x = a$ if $\displaystyle \lim_{x \to a} F(x) = F(a)$.)

        iv. It is a commonly held belief that if $f'(c) = 0$, then $x = c$ must be a local extreme or a point of inflection of $f(x)$. Think about whether $f(x)$ satisfies this behaviour at $x = 0$.

            (Hint: Examine the behaviour of $f(x)$ near $x = 0$. What happens at the points $x = \dfrac{2}{4k + 1}$ versus $x = \dfrac{2}{4k + 3}$, where $k$ is any integer?)

    b.  Suppose that a function $g(x)$ is defined as follows:

        $$
        g(x) = \begin{cases} x^4 \sin^2{\left( \frac{\pi}{x} \right)} & x \neq 0 \\ 0 & x = 0 \end{cases}
        $$

        <!-- -->

        i.  Explain how you know that $g(0)$ must be a local minimum of $g(x)$.

        ii. Show that both $g'(0) = 0$ and $g''(0) = 0$.

            (Hint: The results proven in part a) will be useful.)

    c.  Below are the graphs $y = f(x)$ and $y = g(x)$. Which graph is which? Justify your answer in as many ways as you can.

        ![Oscillating function increasing in amplitude as x goes to positive and negative infinity; range is all real numbers](../../../assets/cemc/calculus-and-vectors/e0eb226d-exercise7-left.png)

        ![Oscillating function increasing in amplitude as x goes to positive and negative infinity; function is never negative](../../../assets/cemc/calculus-and-vectors/740335fc-exercise7-right.png)

8.  *Maximums by the Back Door*

    <!-- -->

    a.  <!-- -->

        i.  Find the maximum value of the function $g(x) = \dfrac{\ln(x)}{x}$ on $x \gt 0$.
        ii. Without further calculation, find the maximum value of $f(x) = x^{\frac{1}{x}}$ on $x \gt 0$. Justify your reasoning carefully.

    b.  By finding the minimum of a single-variable function, show that

        $$
        \dfrac{e^{x + y}}{xy} \geq e^2
        $$

        for all $x, y \gt 0$.

9.  *Potpourri*

    <!-- -->

    a.  A function $f$ satisfies $f(\pi) = 0$, and $f'(x) = \cos{\Big( \cos(x) \Big)}$ for all real $x$. Is the value of $f(0)$ positive, negative, or $0$?

        (Hint: What does the mean value theorem say about $f(\pi) - f(0)$?)

    b.  Show that $x - \frac{1}{2}x^2 \lt \ln{(1 + x)} \lt x$ for all $x \gt 0$.

        (Hint: First graph the three functions on the same axes, then compare their derivatives on $x \gt 0$.)

10. *Extension: An Inverse Trigonometric Function*

    We know how to find the tangent of a given angle; however, sometimes it is useful to have a function that outputs the angle, given the tangent ratio — that is, the *inverse* of the tangent operation.

    Specifically, given $f(x) = \tan(x)$, we would like to find a function $f^{-1}(x)$ such that $f^{-1}(x) =$ the angle $\theta$ whose tangent is $x$, so that

    $$
    f^{-1} \Big(f(x)\Big) = f^{-1} \Big( \tan(x) \Big) = x
    $$

    for suitable real values of $x$.

    Recall that an inverse for some function $f(x)$ is generally found by first interchanging $x$ and $y$ in the equation $y = f(x)$ and then solving algebraically for $y$.

    ![Graph of y = e^x and its inverse y = ln(x) with line y=x drawn, showing a reflection about y=x](../../../assets/cemc/calculus-and-vectors/cd22db95-exercise10-1.png)

    For example, if $y = f(x) = e^x$ for any real $x$, then interchanging $x$ and $y$ gives $x = e^y$, which can be solved to give $y = \ln(x)$, but only for $x \gt 0$. Thus, the function $f(x) = e^x$ has inverse $f^{-1}(x) = \ln(x)$. Note that $f^{-1}\Big( f(x) \Big) = \ln{\left( e^x \right)} = x$ for all real $x$, and $f\Big( f^{-1}(x) \Big) = e^{\ln(x)} = x$ for all $x \gt 0$; each function reverses the effect of the other on its own domain.

    The algebraic operation of interchanging $x$ and $y$ corresponds to the geometric reflection of the curve $y = f(x)$ in the line $y = x$, giving the curve $x = f(y)$, or $y = f^{-1}(x)$. Applying this transformation to the graph of $y = \tan(x)$ in the line $y = x$ gives Figure A:

    ![Graph of y=tan(x) plotted, then its image reflected about line y=x also plotted](../../../assets/cemc/calculus-and-vectors/8194386e-exercise10-2.png)

    Figure A: The graphs of $y=\tan(x)$ and $x=\tan(y)$.

    However, Figure A has a problem: the reflected graph is not the graph of a function, which must have a single $y$-value for every $x$-value — this is not the case in the diagram. It is actually impossible to define an inverse function for a periodic function across its entire domain. Instead, we must define an inverse on a *subset* of the domain of such a function. Specifically, we must choose a subset on which the function is one-to-one.

    For the tangent function, the convention is to define the inverse on an interval centred at $x = 0$, i.e., the interval $-\frac{\pi}{2} \lt x \lt \frac{\pi}{2}$.

    Thus, for the tangent function, while $x = \tan(y)$ depicts the multiple-branched graph portrayed in Figure A, we focus on the middle branch only (sometimes called the *principal branch*) and label that the *inverse tangent* function $y = \tan^{-1}(x)$, or more often, $y = \arctan(x)$. The notation “$\arctan(x)$” is favoured over “$\tan^{-1}(x)$” in order to avoid confusion with the reciprocal function $(\tan(x))^{-1} = \cot(x)$.

    The notation $y = \arctan(x)$ can be read as “$y$ is the angle whose tangent is $x$.” A graph of $\tan(x)$ on $-\frac{\pi}{2} \lt x \lt \frac{\pi}{2}$ and its inverse $y = \arctan(x)$ are shown:

    ![Graph of principal branch of y=tan(x) plotted, then its image reflected about line y=x also plotted, giving arctan(x), its inverse](../../../assets/cemc/calculus-and-vectors/b39f292d-exercise10-3.png)

    Notice that, as was the case with inverse functions $e^x$ and $\ln(x)$, the domains and ranges are reversed. In the case of $\tan(x)$, the chosen domain of $\left( -\frac{\pi}{2}, \frac{\pi}{2} \right)$ of $\tan(x)$ becomes the range of $\arctan(x)$, while the range $(-\infty, \infty)$ of $\tan(x)$ becomes the domain of $\arctan(x)$. Furthermore, the vertical asymptotes $x = \pm \frac{\pi}{2}$ of $\tan(x)$ become the horizontal asymptotes $y = \frac{\pi}{2}$ as $x \to \infty$, and $y = -\frac{\pi}{2}$ as $x \to -\infty$ of $\arctan(x)$.

    The following are some problems to enrich understanding of inverse trigonometric functions:

    <!-- -->

    a.  Evaluate each expression.

        <!-- -->

        i.  $\sin{\big( \arctan{(\sqrt{3})} \big)}$

        ii. $\arctan{\big( \sin{\left( \frac{\pi}{6} \right)} \big)}$

        iii. $\arctan{\big( \tan{\left( \frac{5\pi}{6} \right)} \big)}$ (Why is it not $\frac{5\pi}{6}$?)

        iv. $\cos{\big( \arctan{(3)} \big)}$

        v.  Show that $\cos{\big( \arctan(x) \big)} = \dfrac{1}{\sqrt{1 + x^2}}$ for all real $x$.

            (Hint: for parts i), iv), and v), sketch a suitable right angled triangle and label the relevant angle $\theta$; for example, in i), the triangle will have sides $1$ and $\sqrt{3}$, and $\theta$ will be $\arctan{(\sqrt{3})}$.)

    b.  The derivative of $\arctan(x)$ is

        $$
        \dfrac{d}{dx} \Big( \arctan(x) \Big) = \dfrac{1}{1 + x^2}
        $$

        (This result is proven in problem 11 below.) Use this formula, and the chain rule, to find the derivative of each of the following functions:

        <!-- -->

        i.  $\sin{\big(\arctan(x)\big)}$
        ii. $\arctan{\left( \dfrac{x}{1 + x} \right)}$
        iii. $e^{g(x)}$ where $g(x) = \arctan{\left( x^2 \right)}$

    c.  Show that $f(x) = \arctan{\left( \dfrac{ax - 1}{ax + 1} \right)} - \arctan(ax)$, for $a \gt 0$, is a constant function on the interval $x \gt -\frac{1}{a}$. Then, find the constant value that $f(x)$ obtains on this interval.

    d.  Use the mean value theorem to show that $\frac{1}{10} \lt \arctan{(3)} - \arctan{(2)} \lt \frac{1}{5}$.

11. *Bridges and Boats*

    The Puente de la Mujer in Buenos Aires, Argentina, designed by Santiago Calatrava, is a unique bridge divided into three sections. The two shorter side sections, joined to land, are fixed in place, while the centre section is actually a swing bridge, which can be rotated 90 degrees to allow ships to pass by. The swing bridge portion is held up by cables attached to the white pylon in the centre of the bridge, as shown in the diagram:

    [:material-image-outline: Figure: photograph of Puente de la Mujer (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Gr12CaAn000/Public_Html/DET-EnrichmentExtensionApplication/images/exercise11-bridge.jpg){ .figure-link }

    Henrik Dolle/iStock/Thinkstock

    One interesting question to ask is: if you approached the bridge in a boat, hoping to get the best possible photograph, from how far away should the photo be taken?

    ![Boat x metres from bridge, theta angle subtended by pylon top and point 34 metres below; alpha angle subtended by eye level on boat and point 6 metres above eye level](../../../assets/cemc/calculus-and-vectors/10ae2ab4-exercise11-boat.png)

    The tip of the cantilever lies $34$ metres above the bridge. The best view of an object can be characterized as when the angle $\theta$ subtended at the eye is maximized. Assuming the bridge itself is about $6$ metres above the eye level of an observer in the boat, then the situation can be modelled by the diagram shown to the right.

    From the diagram, the quantity $\theta$ can be described as the difference of two angles, as follows:

    $$
    \theta = (\theta + \alpha) - \alpha = \left( \text{the angle whose tangent is}~\frac{40}{x} \right) - \left( \text{the angle whose tangent is}~\frac{6}{x} \right)
    $$

    Using the $\arctan$ function, the viewing angle $\theta$ can be written as a function of the distance $x$ to the bridge as follows:

    $$
    \theta = (\theta + \alpha) - \alpha = \arctan{\left( \frac{40}{x} \right)} - \arctan{\left( \frac{6}{x} \right)}
    $$

    However, in order to maximize the viewing angle $\theta$ with respect to $x$, we need to be able to find the derivative of the $\arctan$ function. This can be found using implicit differentiation.

    We know that $y = \arctan(x)$ means that $x = \tan(y)$ for $-\frac{\pi}{2} \lt x \lt \frac{\pi}{2}$. Differentiating $x = \tan(y)$ implicitly with respect to $x$ we get

    $$
    1 = \sec^2(y) \dfrac{dy}{dx}
    $$

    giving

    $$
    \dfrac{dy}{dx} = \dfrac{1}{\sec^2(y)} = \dfrac{1}{1 + \tan^2(y)} = \dfrac{1}{1 + x^2}
    $$

    and thus the required derivative is

    $$
    \dfrac{d}{dx} \Big( \arctan(x) \Big) = \dfrac{1}{1 + x^2}
    $$

    Applying the chain rule to $\theta = \arctan{\left( \dfrac{40}{x} \right)} - \arctan{\left( \dfrac{6}{x} \right)}$,

    $$
    \begin{align*} \dfrac{d\theta}{dx} &= \left( \dfrac{1}{1 + \left( \frac{40}{x} \right)^2} \right) \left( - \dfrac{40}{x^2} \right) - \left( \dfrac{1}{1 + \left( \frac{6}{x} \right)^2} \right) \left( - \dfrac{6}{x^2} \right) \\ &= \dfrac{-40}{x^2 + 40^2} - \dfrac{-6}{x^2 + 6^2} \\ &= \dfrac{8160 - 34x^2}{\left( x^2 + 40^2 \right)\left( x^2 + 6^2 \right)} \end{align*}
    $$

    Setting $\dfrac{d\theta}{dx}$ equal to $0$ and solving, the only positive critical value is $x = \sqrt{\frac{8160}{34}} = \sqrt{240} \approx 15.5$ metres. In fact, since $\dfrac{d\theta}{dx}$ is positive when $x \lt \sqrt{240}$ and negative when $x \gt \sqrt{240}$, the function must have a maximum value at that critical value.

    Hence, the optimum distance to take a photo is at a distance of about $15.5$ metres away from the bridge.

    **A similar problem is as follows:**

    Two smugglers in separate boats are floating along a river. A police camera is hidden $100$ m away from a point $P$ directly downstream from the smugglers' position (in a direction perpendicular to the river's flow). Both boats pass $P$ at the same time, one travelling three times as fast as the other. As they pass, the camera rotates and follows their path, taking a photo when the viewing angle subtending the distance between the two boats is at a maximum. (Something to think about: is this really the *optimal* viewing angle for a police photo?)

    How far from the slower boat is the faster boat when the photo is taken?

### Appendix: The Fundamental Trigonometric Limit

You may have seen numerically that $\displaystyle \lim_{\theta \to 0} ~ \dfrac{\sin(\theta)}{\theta}$ appears to have a value of $1$. A more formal proof can be done using geometry and the squeeze theorem (which has been introduced in previous enriched problem sets).

![Unit Circle, C on circumference, A at (1,0),D intersection of perpendicular through C and x-axis,B intersection of line through OC and perpendicular through A to x-axis](../../../assets/cemc/calculus-and-vectors/c2977f72-appendix-1.png)

Assume initially that $0 \lt \theta \lt \frac{\pi}{2}$. In the diagram shown, the point $C$ on the unit circle has coordinates $\big( \cos(\theta), \sin(\theta) \big)$. The length of $CD$ equals the $y$-coordinate of $C$, which is $\sin(\theta)$.

By trigonometric ratios, $\dfrac{BA}{OA} = \dfrac{BA}{1} = \tan(\theta)$, so $BA = \tan(\theta)$. Finally, the length of arc $AC$ is $r\theta = \theta$, since we are dealing with a unit circle.

From the diagram, we note the relationship between the lengths of line segments $CD$ and $BA$ versus the length of the arc $AC$: since the line segment between $A$ and $C$ cannot be of greater length than arc $AC$ (a line being the shortest distance between two points), and the length of $CD$ is less than that of the line from $A$ to $C$ (the latter being the hypotenuse of the triangle $\triangle{DAC}$), it follows that $CD$ must be shorter than arc $AC$.

It can also be shown that the length of arc $AC$ is less than that of line segment $BA$, for $0 \lt \theta \lt \frac{\pi}{2}$, though such a proof is beyond the scope of this course.

Thus, using these facts and noting that $CD = \sin(\theta)$, arc $AC = \theta$, and $BA = \tan(\theta)$, we can write

$$
\sin(\theta) \lt \theta \lt \tan(\theta)
$$

Since $0 \lt \theta \lt \frac{\pi}{2}$, then $\sin(\theta) \gt 0$ and $\cos(\theta) \gt 0$. So we may divide the inequality by $\sin(\theta)$ to obtain

$$
1 \lt \dfrac{\theta}{\sin(\theta)} \lt \dfrac{1}{\cos(\theta)}
$$

Taking the reciprocal of each term (and hence reversing the inequalities), we get

$$
\cos(\theta) \lt \dfrac{\sin(\theta)}{\theta} \lt 1
$$

Consider what happens in the limit as $\theta \to 0^{+}$. Since $\cos(\theta) \to 1$ in this case, and the right-hand term remains $1$, the middle term $\dfrac{\sin(\theta)}{\theta}$ is "squeezed" towards a value of $1$ as $\theta \to 0^{+}$.

This reasoning is justified by recalling the squeeze theorem, which states that if there exist functions $m(x)$, $f(x)$, and $M(x)$, which

<!-- -->

-   are all defined near $x = a$ (that is, at every real number within some interval around $a$, except possibly at $x = a$),
-   satisfy $m(x) \leq f(x) \leq M(x)$ at these points, and
-   $\displaystyle \lim_{x \to a} m(x) = L = \lim_{x \to a} M(x)$,

then $\displaystyle \lim_{x \to a} ~ f(x) = L$ as well.

![Graphs of y=cos(theta), y=sin(theta)/theta, y=1](../../../assets/cemc/calculus-and-vectors/fddd8c82-appendix-2.png)

The diagram illustrates visually how such a "squeezing" process works with $x = \theta$, $a = 0$, $m\left( \theta \right) = \cos(\theta)$, $M\left( \theta \right) = 1$, and $f\left( \theta \right) = \dfrac{\sin(\theta)}{\theta}$.

Note that $f\left( -\theta \right) = f\left( \theta \right)$ for all $\theta$ near $0$, so $\displaystyle \lim_{\theta \to 0^{-}} f(\theta) = \lim_{\theta \to 0^{+}} f(\theta)$ and the limit exists. Therefore, since $\cos(\theta) \lt \dfrac{\sin(\theta)}{\theta} \lt 1$ for all values of $\theta$ near $0$, the squeeze theorem implies that

$$
\lim_{\theta \to 0^{+}} \dfrac{\sin(\theta)}{\theta} = 1
$$

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  $f'(x) = 2\left( \cos^2(2x) - \sin^2(2x) \right) = 2\cos(4x)$
            ii. $g'(x) = 2\cos(4x)$

        b.  Proof.

        c.  $y'(1) = -\dfrac{1}{2}$

        d.  $x = \pm 1$, $x = \dfrac{1}{2} \left( n\pi \pm \sqrt{n^2\pi^2 - 4} \right)$ for $n = \pm 1, \pm 2, \ldots$ (think about why $n = 0$ does not give a critical point)

        e.  <!-- -->

            i.  $y'(x) = 2x^{\ln(x) - 1} \big( \ln(x) \big)$
            ii. $y' \left( \frac{\pi}{2} \right) = 1$

    2.  <!-- -->

        a.  Proof; see solutions.

        b.  <!-- -->

            i.  $\dfrac{3}{4}$
            ii. $2$
            iii. $1$

    3.  <!-- -->

        a.  $a \in [-1, 0]$; $b \in [0, 1]$

        b.  <!-- -->

            i.  ![Graph of abs(sin(2x)) has x-intercepts (-Pi + iPi/2,0),i=0 to 4, strictly non-negative, y-intercept at origin; ln(x) + 1 has x-intercept at x=1/e](../../../assets/cemc/calculus-and-vectors/3d666193-answer3bi.png)
            ii. $f(x) = 0$ when $\left\lvert \sin(2x) \right\rvert = \ln(x) + 1$; the graph shows that they do intersect at a value of $b \in (0, 1]$.
            iii. $b \approx 0.9486$

    4.  <!-- -->

        a.  Amplitude $A$: $\dfrac{\pi}{8}$

            Period $T$: $\dfrac{2}{3}$

            ![Graph of y(t)=(pi/8)cos(3pit) for t between 0 and 2 inclusive; amplitude is (pi/8),period is (2/3)](../../../assets/cemc/calculus-and-vectors/e6d921b6-answer-solution4a.png)

        b.  $30\sin{\left( \frac{\pi}{8} \right)} \approx 11.5$ cm

        c.  $180$ steps per minute

        d.  Amplitude decreases; period increases

    5.  Proof.

    6.  <!-- -->

        a.  <!-- -->

            i.  $y = 0$ as $x \to \infty$; $y = 1$ as $x \to -\infty$
            ii. Neither
            iii. $f'(x) = -\dfrac{e^x}{\left( 1 + e^x \right)^2}$; $f''(x) = \dfrac{e^x \left( e^x - 1 \right)}{\left(1 + e^x\right)^3}$; no relative extremes; point of inflection at $\left( 0, \frac{1}{2} \right)$
            iv. $f^{-1}(x) = \ln{\left( \dfrac{1}{x} - 1 \right)}$; domain $0 \lt x \lt 1$ and range $y \in \mathbb{R}$
            v.  ![Graph of f(x)=1/(1+e^x) and its inverse with asymptotes and points of inflection labelled as given in earlier parts](../../../assets/cemc/calculus-and-vectors/64360c94-answer-solution6av.png)

        b.  <!-- -->

            i.  No horizontal asymptotes.
            ii. Odd
            iii. $f'(x) = \dfrac{1}{\sqrt{x^2 + 1}}$; $f''(x) = -\dfrac{x}{\sqrt{\left(x^2 + 1\right)^3}}$; no relative extremes; point of inflection at $\left( 0, 0 \right)$
            iv. $f^{-1}(x) = \frac{1}{2}\left( e^{x} - e^{-x} \right) = \sinh(x)$; domain $x \in \mathbb{R}$ and range $y \in \mathbb{R}$
            v.  ![Graph of f(x)=ln(x+sqrt(x^2+1)) and its inverse with asymptotes and points of inflection labelled as given in earlier parts](../../../assets/cemc/calculus-and-vectors/e2e936f1-answer-solution6bv.png)

    7.  <!-- -->

        a.  <!-- -->

            i.  Proof.
            ii. Proof.
            iii. No.
            iv. There cannot be a local extremum for $f(x)$ at $x = 0$ since for every $L \gt 0$ there exists two points $x_1, x_ 2$ in the interval $(0, L)$ such that $f\left( x_1 \right) \lt 0 = f(0)$ and $f\left( x_2 \right) \gt 0 = f(0)$. A similar argument shows that there is no local extremum for $f'(x)$ at $x = 0$ either, so a point of inflection does not exist there either.

        b.  <!-- -->

            i.  $g(0) = 0$, $g(x) \geq 0$ for $x \neq 0$, and $g(x)$ is continuous at $x = 0$, so $g(0)$ must be a local minimum.
            ii. Proof.

        c.  Left graph is $f(x)$; right graph is $g(x)$

    8.  <!-- -->

        a.  <!-- -->

            i.  $\dfrac{1}{e}$
            ii. $e^{\frac{1}{e}}$

        b.  Proof; see solutions.

    9.  <!-- -->

        a.  Negative
        b.  Proof.

    10. <!-- -->

        a.  <!-- -->

            i.  $\dfrac{\sqrt{3}}{2}$
            ii. $\arctan{\left( \frac{1}{2} \right)} \approx 0.4636$
            iii. $-\dfrac{\pi}{6}$
            iv. $\dfrac{1}{\sqrt{10}} = \dfrac{\sqrt{10}}{10}$
            v.  Proof; see solutions.

        b.  <!-- -->

            i.  $\dfrac{\cos{\big( \arctan(x) \big)}}{1 + x^2}$
            ii. $\dfrac{1}{2x^2 + 2x + 1}$
            iii. $\dfrac{2xe^{\arctan(x)}}{\left( 1 + x^4 \right)}$

        c.  $f(x) = -\dfrac{\pi}{4}$; see solutions for proof.

        d.  Proof; see solutions.

    11. $\dfrac{200\sqrt{3}}{3} \approx 115.47$ metres ahead

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  First, rewrite the limit using the substitution $h = 2u$, noting that as $h \to 0$, $u \to 0$. Then,

            $$
            \lim_{h \to 0} \dfrac{\cos{(h)} - 1}{h} = \lim_{u \to 0} \dfrac{\cos{(2u)} - 1}{2u}
            $$

            Using the identity $\cos{(2u)} = 1 - 2\sin^2{(u)}$, the limit can be rewritten as

            $$
            \begin{align*} \lim_{u \to 0} \dfrac{\cos{(2u)} - 1}{2u} &= \lim_{u \to 0} \dfrac{1 - 2\sin^2{(u)} - 1}{2u} \\ &= \lim_{u \to 0} \dfrac{-\sin^2{(u)}}{u} \\ &= \lim_{u \to 0} \left( -\dfrac{\sin{(u)}}{u} \right) \sin{(u)} \end{align*}
            $$

            From the appendix, $\displaystyle \lim_{u \to 0} \dfrac{\sin{(u)}}{u} = 1$, and $\displaystyle \lim_{u \to 0} \sin{(u)} = 0$, so, by the limit product rule,

            $$
            \lim_{u \to 0} \left( -\dfrac{\sin{(u)}}{u} \right) \sin{(u)} = (-1)(0) = 0
            $$

            as desired.

        b.  <!-- -->

            i.  Using the limit quotient, sum, and power rules,

                $$
                \begin{align*} \lim_{x \to 0} \dfrac{x^2\big( 3 + \sin(x) \big)}{\big( x + \sin(x) \big)^2} &= \lim_{x \to 0} \dfrac{x^2 \big( 3 + \sin(x) \big)}{x^2 + 2x \sin(x) + \sin{\left( x \right)}^2} \\ &= \lim_{x \to 0} \dfrac{3 + \sin(x)}{1 + 2 \left( \dfrac{\sin(x)}{x} \right) + \left( \dfrac{\sin{\left( x \right)}}{x} \right)^2} & (\text{since}~x \neq 0) \\ &= \dfrac{3 + (0)}{1 + 2(1) + (1)^2} \\ &= \dfrac{3}{4} \end{align*}
                $$

            ii. Using the limit power rule,

                $$
                \begin{align*} \lim_{x \to 0} \dfrac{\tan(x) \sin(2x)}{x^2} &= \lim_{x \to 0} \dfrac{2\sin(x)\cos(x)\left( \dfrac{\sin(x)}{\cos(x)} \right)}{x^2} \\ &= \lim_{x \to 0} 2 \dfrac{\sin^2(x)}{x^2} \\ &= 2 \lim_{x \to 0} \left( \dfrac{\sin(x)}{x} \right) \\ &= 2(1)^2 \\ &= 2 \end{align*}
                $$

            iii. Letting $x = \dfrac{1}{u}$, and noting that as $u \to \infty$, $x \to 0^{+}$, we have

                $$
                \begin{align*} \lim_{u \to \infty} u \sin{\left( \frac{1}{u} \right)} &= \lim_{x \to 0^{+}} \dfrac{\sin{(x)}}{x} \\ &= 1 \end{align*}
                $$

                since $\displaystyle \lim_{x \to 0} \dfrac{\sin(x)}{x} = 1$ and the right-hand limit $\displaystyle \lim_{x \to 0^{+}}\dfrac{\sin(x)}{x}$ must also equal $1$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The amplitude of the motion is $\frac{\pi}{8}$ centimetres since $-1 \leq \cos{(3\pi t)} \leq 1$ for all $t$; the period $T$ is found by setting $2\pi = 3\pi t$ and solving for $t$, giving $t = \frac{2}{3}$ seconds. Below is the sketch of $y(t)$ for $0 \leq t \leq 2$.\
            ![Graph of y(t)=(pi/8)cos(3pit) for t between 0 and 2 inclusive; amplitude is (pi/8),period is (2/3)](../../../assets/cemc/calculus-and-vectors/e6d921b6-answer-solution4a.png)

        b.  Since $\sin(y) = \dfrac{h}{OP} = \dfrac{h}{30}$, then $h = 30 \sin(y) = 30 \sin{\left( \frac{\pi}{8} \cos{(3\pi t)} \right)}$.

            We have that $-\frac{\pi}{8} \leq y(t) \leq \frac{\pi}{8}$; $y(t)$ is maximized when $\frac{\pi}{8} \cos{(3\pi t)}$ obtains its maximum value, which is its amplitude, $\frac{\pi}{8}$.

            Hence the maximum value of $h$ will be $30 \sin{\left( \frac{\pi}{8} \right)} \approx 11.5$ centimetres.

        c.  Since the period is $T = \frac{2}{3}$ seconds, there are $\dfrac{60}{\left( \frac{2}{3} \right)} = 90$ complete cycles of motion in one minute. Therefore, the runner will have taken $90 \times 2 = 180$ steps per minute.

        d.  When someone runs instead of walks, they move faster and usually have to swing their arms harder and farther; this results in a decrease of period $T$ but increase in amplitude $A$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  <!-- -->

            i.  As $x \to \infty$, $e^{x}$ goes to $\infty$, $1 + e^{x}$ goes to $\infty$, and so $\dfrac{1}{1 + e^{x}}$ goes to $0$.

                As $x \to -\infty$, then $-x \to \infty$. Thus $e^{x} = \dfrac{1}{e^{-x}}$ goes to $0$, $1 + e^x$ goes to $1$, and so $\dfrac{1}{1 + e^x}$ goes to $1$.

                Hence

                $$
                \lim_{x \to -\infty} f(x) = \dfrac{1}{1 + e^x} = 1
                $$

                and

                $$
                \lim_{x \to -\infty} f(x) = \dfrac{1}{1 + e^x} = 0
                $$

                and the function has horizontal asymptotes $y = 0$ and $y = 1$.

            ii. Note that

                $$
                f(-1) = \dfrac{1}{1 + e^{-1}} \neq \dfrac{1}{1 + e} = f(1)
                $$

                since $e \neq e^{-1} = \frac{1}{e}$. So $f(x)$ is not even.

                Note that

                $$
                f(-1) = \dfrac{1}{1 + e^{-1}} \neq -\dfrac{1}{{1 + e}} = -f(1)
                $$

                so $f(x)$ is not odd.

                Therefore, $f(x)$ is neither even nor odd.

            iii. Taking the first derivative,

                $$
                \begin{align*} f'(x) &= \left[ \dfrac{1}{1 + e^x} \right]' \\ &= \left[ \left( 1 + e^x \right)^{-1} \right]' \\ &= -\dfrac{e^x}{\left( 1 + e^x \right)^2} \end{align*}
                $$

                and taking it again to find the second derivative,

                $$
                \begin{align*} f''(x) &= \left[ -\dfrac{e^x}{\left( 1 + e^x\right)^2} \right]' \\ &= \left[ -e^x \left( 1 + e^x \right)^{-2} \right]' \\&= -e^x \left( 1 + e^x \right)^{-2} + 2e^{2x} \left( 1 + e^x \right)^{-3} \\&= -e^x \left( 1 + e^x \right)^{-2} + 2e^{2x} \left( 1 + e^x \right)^{-3} \\ &= -\dfrac{e^x}{\left( 1 + e^x \right)^{2}} + \dfrac{2e^{2x}}{\left( 1 + e^x \right)^{3}} \\&= -\dfrac{e^x\left( 1 + e^x \right)}{\left( 1 + e^x \right)^{3}} + \dfrac{2e^{2x}}{\left( 1 + e^x \right)^{3}} \\&= \dfrac{-e^x - e^{2x} + 2e^{2x}}{\left( 1 + e^x \right)^{3}} \\&= \dfrac{e^{2x} - e^{x}}{\left( 1 + e^x \right)^{3}} \\&= \dfrac{e^{x} \left( e^{x} - 1 \right)}{\left( 1 + e^x \right)^{3}}\end{align*}
                $$

                The first derivative is always negative, so the function is always decreasing and there can be no relative extrema.

                The second derivative is $0$ when $e^{x}\left( e^{x} - 1 \right) = 0$. This occurs if $e^{x} = 1$, and hence $x = 0$. When $x \lt 0$, $0 \lt e^{x} \lt 1$, so $f''(x) \lt 0$; when $x \gt 0$, $e^{x} \gt 1$, so $f''(x) \gt 0$.

                Hence there is a point of inflection at $x = 0$. Since $f(0) = \frac{1}{2}$, the coordinates of the point of inflection are $\left( 0, \frac{1}{2} \right)$.

            iv. Since $1 + e^x$ is always increasing, its reciprocal $\dfrac{1}{1 + e^x}$ is always decreasing. Thus, $f(x)$ is one-to-one, and must have an inverse function.

                Interchanging $x$ and $y$ and solving gives

                $$
                \begin{align*} x &= \dfrac{1}{1 + e^y} \\ 1 + e^y &= \dfrac{1}{x} \\ e^y &= \dfrac{1}{x} - 1 \\ y &= \ln{\left( \dfrac{1}{x} - 1 \right)} \end{align*}
                $$

                So $f^{-1}(x) = \ln{\left( \dfrac{1}{x} - 1 \right)}$. The domain of $f^{-1}(x)$ is the range of $f(x)$, which is $\{ x \mid 0 \lt x \lt 1, x \in \mathbb{R} \}$, and its range will be the domain of $f(x)$, which is $\{ y \mid y \in \mathbb{R} \}$

            v.  Using the information from the previous parts we get the following graph\
                ![Graph of f(x)=1/(1+e^x) and its inverse with asymptotes and points of inflection labelled as given in earlier parts](../../../assets/cemc/calculus-and-vectors/64360c94-answer-solution6av.png)

        b.  Note that

            $$
            1 = -\left[ x^2 - \left( x^2 + 1 \right) \right] = -\left( x + \sqrt{x^2 + 1} \right)\left(x - \sqrt{x^2 + 1} \right)
            $$

            so

            $$
            x + \sqrt{x^2 + 1} = -\dfrac{1}{x - \sqrt{x^2 + 1}}
            $$

            and hence $f(x) = \ln{\left( x + \sqrt{x^2 + 1} \right)} = \ln{\left( -\dfrac{1}{x - \sqrt{x^2 + 1}} \right)}$.

            Being able to represent $f(x)$ in these two ways will be helpful when evaluating limits.

            <!-- -->

            i.  As $x \to \infty$, $x + \sqrt{x^2 + 1} \to \infty$, so $f(x) = \ln{\left( x + \sqrt{x^2 + 1} \right)} \to \infty$.

                As $x \to -\infty$, $\sqrt{x^2 + 1} \to \infty$, so $x - \sqrt{x^2 + 1} \to -\infty$. Then $-\dfrac{1}{x - \sqrt{x^2 + 1}} \to \frac{1}{\infty} \to 0^{+}$, and hence $f(x) = \ln{\left( -\dfrac{1}{x - \sqrt{x^2 + 1}} \right)} \to -\infty$.

                Therefore, $f(x)$ has no horizontal asymptotes.

            ii. Note that $f(-x) = \ln{\left( -x + \sqrt{x^2 + 1} \right)}$. Since $1 = -\left( x + \sqrt{x^2 + 1} \right)\left( x - \sqrt{x^2 + 1} \right)$, then $\dfrac{1}{x + \sqrt{x^2 + 1}} = -x + \sqrt{x^2 + 1}$. Thus,

                $$
                \begin{align*} f(-x) &= \ln{\left( -x + \sqrt{x^2 + 1} \right)} \\ &= \ln{\left( \dfrac{1}{x + \sqrt{x^2 + 1}} \right)} \\ &= \ln{\left[ \left( x + \sqrt{x^2 + 1} \right)^{-1} \right]} \\ &= -\ln{\left( x + \sqrt{x^2 + 1} \right)} \\ &= -f(x) \end{align*}
                $$

                Therefore, $f(x)$ is odd.

            iii. Taking the first derivative,

                $$
                \begin{align*} f'(x) &= \left[ \ln{\left( x + \sqrt{x^2 + 1} \right)} \right]' \\ &= \dfrac{1}{x + \sqrt{x^2 + 1}} \left[ x + \sqrt{x^2 + 1} \right]' \\ &= \dfrac{1}{x + \sqrt{x^2 + 1}} \left( 1 + \dfrac{x}{\sqrt{x^2 + 1}} \right) \\ &= \dfrac{1}{x + \sqrt{x^2 + 1}} \left( \dfrac{x + \sqrt{x^2 + 1}}{\sqrt{x^2 + 1}} \right) \\ &= \dfrac{1}{\sqrt{x^2 + 1}} \end{align*}
                $$

                Taking the second derivative,

                $$
                \begin{align*} f''(x) &= \left[ \dfrac{1}{\sqrt{x^2 + 1}} \right]' \\ &= \left[ \left( x^2 + 1 \right)^{-\frac{1}{2}} \right]' \\ &= -\tfrac{1}{2} \left[ \left( x^2 + 1 \right)^{-\frac{3}{2}} \right] \left( 2x \right) \\ &= -\dfrac{x}{\left( x^2 + 1 \right)^{\frac{3}{2}}} \\ &= -\dfrac{x}{\sqrt{\left( x^2 + 1 \right)^3}} \end{align*}
                $$

                The first derivative is always positive, so the function is always increasing and there can be no relative extrema.

                The second derivative is $0$ when $x = 0$. When $x \lt 0$, $\dfrac{x}{\sqrt{\left( x^2 + 1 \right)^3}} \lt 0$, so $f''(x) = -\dfrac{x}{\sqrt{\left(x^2 + 1 \right)^3}} \gt 0$; similarly, when $x \gt 0$, $f''(x) \lt 0$.

                Hence there is a point of inflection at $x = 0$. Since $f(0) = 0$, the coordinates of the point of inflection are $\left( 0, 0 \right)$.

            iv. To show that $\ln{\left( x + \sqrt{x^2 + 1} \right)}$ has an inverse, we will show that $\ln{\left( x + \sqrt{x^2 + 1} \right)}$ is one-to-one.

                Suppose that $\ln{\left( x + \sqrt{x^2 + 1} \right)}$ is not one-to-one. Then there exists two values, $x_1, x_ 2$, where $x_1 \neq x_2$, such that $\ln{\left(x_1 + \sqrt{x_1^2 + 1} \right)} = \ln{\left( x_2 + \sqrt{x_2^2 + 1} \right)}$.

                Solving,

                $$
                \begin{align*} \ln{\left( x_1 + \sqrt{x_1^2 + 1} \right)} &= \ln{\left( x_2 + \sqrt{x_2^2 + 1} \right)} \\ x_1 + \sqrt{x_1^2 + 1} &= x_2 + \sqrt{x_2^2 + 1} & \text{(arguments must be equal)} \\ \sqrt{x_1^2 + 1} - \sqrt{x_2^2 + 1} &= x_2 - x_1 \\ \left( \sqrt{x_1^2 + 1} - \sqrt{x_2^2 + 1} \right)^2 &= \left( x_2 - x_1 \right)^2 \\ x_1^2 + 1 - 2\sqrt{\left( x_2^2 + 1 \right)\left( x_1^2 + 1 \right)} + x_2^2 + 1 &= x_2^2 - 2x_1x_2 + x_1^2 \\ \sqrt{\left( x_2^2 + 1 \right)\left( x_1^2 + 1 \right)} - 1 &= x_1x_2 \\ \sqrt{\left( x_2^2 + 1 \right)\left( x_1^2 + 1 \right)} &= x_1x_2 + 1 \\ \left( x_2^2 + 1 \right)\left( x_1^2 + 1 \right) &= x_1^2x_2^2 + 2x_1x_2 + 1 \\ x_2^2x_1^2 + x_2^2 + x_1^2 + 1 &= x_1^2x_2^2 + 2x_1x_2 + 1 \\ x_2^2 + x_1^2 &= 2x_1x_2 \\ x_2^2 - 2x_1x_2 + x_1^2 &= 0 \\ \left( x_2 - x_1 \right)^2 &= 0 \end{align*}
                $$

                Thus, it must be that $x_2 = x_1$, but this contradicts our original assumption. Therefore, $\ln{\left( x + \sqrt{x^2 + 1} \right)}$ is one-to-one, and so its inverse exists.

                Interchanging $x$ and $y$ and solving gives

                $$
                \begin{align*} x &= \ln{\left( y + \sqrt{y^2 + 1} \right)} \\ e^x &= y + \sqrt{y^2 + 1} \tag{1} \end{align*}
                $$

                Using the fact that $\left( y + \sqrt{y^2 + 1} \right)\left(-y + \sqrt{y^2 + 1} \right) = 1$,

                $$
                \begin{align*} x &= \ln{\left( y + \sqrt{y^2 + 1} \right)} \\ x &= \ln{\left( \dfrac{1}{\sqrt{y^2 + 1} - y} \right)} \\ x &= -\ln{\left( \sqrt{y^2 + 1} - y \right)} \\ -x &= \ln{\left( \sqrt{y^2 + 1} - y \right)} \\ e^{-x} &= \sqrt{y^2 + 1} - y \tag{2} \end{align*}
                $$

                Subtracting $(2)$ from $(1)$ gives $e^x - e^{-x} = 2y$, and thus $y = \frac{1}{2} \left( e^{x} - e^{-x} \right)$. Verifying that this is the inverse,

                $$
                \begin{align*} f\Big( f^{-1}(x) \Big) &= \ln{\left[ \tfrac{1}{2} \left( e^x - e^{-x} \right) + \sqrt{ \left(\tfrac{1}{2} \left( e^x - e^{-x} \right)\right)^2 + 1} \right]} \\ &= \ln{\left[ \tfrac{1}{2} \left( e^x - e^{-x} \right) + \sqrt{ \tfrac{1}{4} \left( e^x \right)^2 + \tfrac{1}{2} + \tfrac{1}{4} \left( e^{-x} \right)^2} \right]} \\ &= \ln{\left[ \tfrac{1}{2} \left( e^x - e^{-x} \right) + \sqrt{ \tfrac{1}{4} \Big( \left( e^x \right)^2 + 2 + \left( e^{-x} \right)^2 \Big)} \right]} \\ &= \ln{\left[ \tfrac{1}{2} \left( e^x - e^{-x} \right) + \sqrt{ \tfrac{1}{4} \left( e^x + e^{-x} \right)^2} \right]} \\ &= \ln{\left[ \tfrac{1}{2} \left( e^x - e^{-x} \right) + \tfrac{1}{2} \left( e^x + e^{-x} \right) \right]} & \text{since}~e^x, e^{-x} \gt 0 \\ &= \ln{\left( e^x \right)} \\ &= x \end{align*}
                $$

                and

                $$
                \begin{align*}f^{-1}\Big( f(x) \Big) &= \tfrac{1}{2} \left( e^{\ln{\left( x + \sqrt{x^2 + 1} \right)}} - e^{\ln{\left(-x + \sqrt{x^2 + 1} \right)}} \right) \\&= \tfrac{1}{2} \left( \left( x + \sqrt{x^2 + 1} \right) - \left( -x + \sqrt{x^2 + 1}\right) \right) \\&= \tfrac{1}{2} (2x) \\&= x \end{align*}
                $$

                Therefore, the inverse function is $f^{-1}(x) = \frac{1}{2} \left( e^{x} - e^{-x} \right)$ (also known as $f^{-1}(x) = \sinh(x)$).

            v.  Using the information from the previous parts we get the following graph\
                ![Graph of f(x)=ln(x+sqrt(x^2+1)) and its inverse with asymptotes and points of inflection labelled as given in earlier parts](../../../assets/cemc/calculus-and-vectors/e2e936f1-answer-solution6bv.png)

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  <!-- -->

            i.  Taking the derivative of $g(x) = \dfrac{\ln(x)}{x}$ gives

                $$
                \begin{align*} g'(x) &= \dfrac{(x)\left( \frac{1}{x} \right) - \ln(x)}{x^2} \\ &= \dfrac{1 - \ln(x)}{x^2} \end{align*}
                $$

                Thus $g'(x) = 0$ when $\ln(x) = 1$, or $x = e$.

                Note that since $\ln(x)$ is one-to-one and increasing, if $x_1 \lt x_2$, then $\ln{\left( x_1 \right)} \lt \ln{\left( x_2 \right)}$. Then, for any value $0 \lt a \lt e$, $\ln(a) \lt \ln(e)$, so $1 - \ln(a) \gt 1 - \ln(e) = 0$, and similarly, if $a \gt e$, then $1 - \ln(a) \lt 1 - \ln(e) = 0$. Since $x^2$ is always positive, $g'(x) \gt 0$ for $0 \lt x \lt e$, and $g'(x) \lt 0$ for $x \gt e$.

                Therefore, by the first derivative test, $g(x)$ has a local maximum at the critical value $x = e$, with coordinates $\left( e, f(e) \right) = \left( e, \frac{1}{e} \right)$. This is in fact an absolute maximum, since $\dfrac{\ln(x)}{x} \to -\infty$ as $x \to 0^{+}$, and $\dfrac{\ln(x)}{x} \to 0^{+}$ as $x \to \infty$.

            ii. Rewrite $x^{\frac{1}{x}}$ as $\left( e^{\ln(x)} \right)^{\frac{1}{x}} = e^{\frac{\ln(x)}{x}}$. Let $u = \dfrac{\ln(x)}{x}$. Since $e^u$ is an increasing, one-to-one function in the variable $u$, it follows that for any two values $u_1 \lt u_2$, $e^{u_1} \lt e^{u_2}$. Thus, $e^{\frac{\ln(x)}{x}} = e^u$ obtains its maximum wherever $u$ obtains its maximum. From part i), this occurs when $x = e$, with a value of $\frac{1}{e}$.

                Therefore, $x^{\frac{1}{x}} = e^{u}$ obtains a maximum value of $e^{\frac{1}{e}}$.

        b.  Note that $\dfrac{e^{x + y}}{xy} = \left( \dfrac{e^x}{x} \right)\left( \dfrac{e^y}{y} \right)$.

            Considering $f(x) = \dfrac{e^x}{x}$, we get $f'(x) = \dfrac{xe^x - e^x}{x^2} = \dfrac{e^x \left(x - 1\right)}{x^2}$. Thus, $f'(x) \gt 0$ if $x \gt 1$, and $f'(x) \lt 0$ if $x \lt 1$.

            By the first derivative test, $f(x)$ has a local minimum at $(1, e)$. This is in fact an absolute minimum, since $f(x) \to \infty$ as $x \to 0^{+}$, and as $x \to \infty$.

            Similarly, $f(y) = \dfrac{e^y}{y}$ has an absolute minimum at $(1, e)$.

            Therefore, $\dfrac{e^x}{x} \geq e$ and $\dfrac{e^y}{y} \geq e$ for all $x, y \gt 0$, so $\dfrac{e^{x + y}}{xy} \geq e^2$ for all $x, y \gt 0$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  <!-- -->

            i.  From the diagram, ![Right angled triangle with hypotenuse length 2, legs length 1 and sqrt(3); theta between sides of length 2 and 1](../../../assets/cemc/calculus-and-vectors/f36945e4-solution10ai.png) we see that $\tan(\theta) = \dfrac{\sqrt{3}}{1} = \sqrt{3}$, so $\theta = \arctan{\big( \tan(\theta) \big)} = \arctan{ \left( \sqrt{3} \right)}$. Using the diagram, $\sin(\theta) = \dfrac{\sqrt{3}}{2}$. Therefore, $\sin{\big( \arctan{(\sqrt{3})} \big)} = \sin(\theta) = \dfrac{\sqrt{3}}{2}$.

            ii. Since $\sin{\left( \dfrac{\pi}{6} \right)} = \dfrac{1}{2}$, $\arctan{\left( \sin{\left( \dfrac{\pi}{6} \right)} \right)} = \arctan{\left( \dfrac{1}{2} \right)} \approx 0.4636$ (using a calculator or computer algebra software).

            iii. Note that $\arctan{\left( \tan{\left( \dfrac{5\pi}{6} \right)} \right)} \neq \dfrac{5\pi}{6}$ since $\dfrac{5\pi}{6}$ is not in the range of $\arctan(x)$. Instead, we note that $\tan{\left( \dfrac{5\pi}{6} \right)} = \tan{\left( -\dfrac{\pi}{6} \right)}$. Since $-\dfrac{\pi}{6} \in \left[ -\dfrac{\pi}{2}, \dfrac{\pi}{2} \right]$,

                $$
                \arctan{\left( \tan{\left( \dfrac{5\pi}{6} \right)} \right)} = \arctan{\left( \tan{\left( -\dfrac{\pi}{6} \right)} \right)} = -\dfrac{\pi}{6}
                $$

            iv. From the diagram, ![Right angled triangle with hypotenuse length sqrt(10), legs length 1 and 3; theta between sides of length 1 and sqrt(10)](../../../assets/cemc/calculus-and-vectors/ccdd28db-solution10aiv.png) we see that $\tan(\theta) = 3$, so $\theta = \arctan{\big( \tan(\theta) \big)} = \arctan{ \left( 3 \right)}$. Using the diagram, $\cos(\theta) = \dfrac{1}{\sqrt{10}} = \dfrac{\sqrt{10}}{10}$. Therefore, $\cos{\big( \arctan{(3)} \big)} = \sin(\theta) = \dfrac{\sqrt{10}}{10}$.

            v.  From the diagram,

                ![Right angled triangle with hypotenuse length sqrt(1 + x^2), legs length 1 and x; theta between side of length 1 and the hypotenuse.](../../../assets/cemc/calculus-and-vectors/47769380-solution10av.png)

                we see that $\tan(\theta) = x$, $x \gt 0$, so $\theta = \arctan{\big( \tan(\theta) \big)} = \arctan{ \left( x \right)}$. Using the diagram, $\cos(\theta) = \dfrac{1}{\sqrt{1 + x^2}}$.

                Thus, $\cos{\big( \arctan(x) \big)} = \cos(\theta) = \dfrac{1}{\sqrt{1 + x^2}}$, for $x \gt 0$.

                Note that if $x = 0$, $\arctan{(0)} = 0$, so $\cos{\big( \arctan(x) \big)} = \cos{(0)} = 1 = \dfrac{1}{\sqrt{1 + (0)^2}}$.

                If $x \lt 0$, note that since $\tan{(-\theta)} = -\tan(\theta)$, then $\tan{\big( \arctan{(-x)} \big)} = \tan{\big( -\arctan(x) \big)}$. Since $\tan(x)$ is one-to-one on $\left( -\frac{\pi}{2}, \frac{\pi}{2} \right)$ and $\arctan(x) \in \left( -\frac{\pi}{2}, \frac{\pi}{2} \right)$, then $\arctan{(-x)} = -\arctan(x)$ for all $x$. Hence for any value $x \lt 0$,

                $$
                \begin{align*} \cos{\big( \arctan(x) \big)} &= \cos{\big( \arctan{\left( -\left\lvert x \right\rvert \right)} \big)} \\ &= \cos{\big( -\arctan{\left( \left\lvert x \right\rvert \right)} \big)} \\ &= \cos{\big( \arctan{\left( \left\lvert x \right\rvert \right)} \big)} & \text{since}~\cos~\text{is even} \\ &= \dfrac{1}{\sqrt{1 + \left\lvert x \right\rvert^2}} \\ &= \dfrac{1}{\sqrt{1 + x^2}} \end{align*}
                $$

                Therefore, $\cos{\big( \arctan(x) \big)} = \dfrac{1}{1 + x^2}$ for all real $x$.

        b.  <!-- -->

            i.  &nbsp;

                $$
                \begin{align*} \dfrac{d}{dx} \Big[ \sin{\big( \arctan(x) \big)} \Big] &= \cos{\big( \arctan(x) \big)} \left[ \arctan(x) \right]^{~\prime} \\ &= \cos{\big( \arctan(x) \big)} \left[ \dfrac{1}{1 + x^2} \right] \\ &= \dfrac{\cos{\big( \arctan(x) \big)}}{1 + x^2} \end{align*}
                $$

            ii. &nbsp;

                $$
                \begin{align*} \dfrac{d}{dx} \left[ \arctan{\left( \dfrac{x}{1 + x} \right)} \right] &= \left[ \dfrac{1}{1 + \left( \frac{x}{1 + x} \right)^2} \right] \left[ \dfrac{x}{1 + x} \right]' \\ &= \left( \dfrac{1}{1 + \dfrac{x^2}{x^2 + 2x + 1}} \right) \left( \dfrac{1 + x - x}{(1 + x)^2} \right) \\ &= \left( \dfrac{x^2 + 2x + 1}{2x^2 + 2x + 1} \right) \left( \dfrac{1}{x^2 + 2x + 1} \right) \\ &= \dfrac{1}{2x^2 + 2x + 1} \end{align*}
                $$

            iii. &nbsp;

                $$
                \begin{align*} \dfrac{d}{dx} \left[ e^{\arctan{\left( x^2 \right)}} \right] &= \left[ e^{\arctan{\left( x^2 \right)}} \right] \left[ \arctan{\left( x^2 \right)} \right]' \\ &= \left( e^{\arctan{\left( x^2 \right)}} \right) \left( \dfrac{1}{1 + \left( x^2 \right)^2} \right) \left( x^2 \right)' \\ &= \left( e^{\arctan{\left( x^2 \right)}} \right) \left( \dfrac{2x}{1 + \left( x^2 \right)^2} \right) \\ &= \dfrac{2xe^{\arctan{\left( x^2 \right)}}}{1 + x^4} \end{align*}
                $$

        c.  Taking the derivative,

            $$
            \begin{align*} \dfrac{d}{dx} \left[ \arctan{\left( \dfrac{ax - 1}{ax + 1} \right)} - \arctan{(ax)} \right] &= \dfrac{d}{dx} \left[ \arctan{\left( \dfrac{ax - 1}{ax + 1} \right)} \right]' - \dfrac{d}{dx} \Big[ \arctan{(ax)} \Big]' \\ &= \left[ \dfrac{1}{1 + \left( \dfrac{ax - 1}{ax + 1} \right)^2} \right]\left[ \dfrac{ax - 1}{ax + 1} \right]' - \dfrac{a}{1 + (ax)^2} \\ &= \left[ \dfrac{(ax + 1)^2}{(ax + 1)^2 + (ax - 1)^2} \right]\left[ \dfrac{a(ax + 1) - a(ax - 1)}{(ax + 1)^2} \right] - \dfrac{a}{1 + (ax)^2} \\ &= \left[ \dfrac{2a}{(ax + 1)^2 + (ax - 1)^2} \right] - \dfrac{a}{1 + (ax)^2} \\ &= \left[ \dfrac{2a}{2(a^2x^2 + 1)} \right] - \dfrac{a}{1 + (ax)^2} \\ &= \left[ \dfrac{a}{a^2x^2 + 1} \right] - \dfrac{a}{a^2x^2 + 1} \\ &= 0 \end{align*}
            $$

            So $f(x)$ is constant for $a \gt 0$, $x \gt -\frac{1}{a}$.

            Choosing $x = 0 \gt -\frac{1}{a}$,

            $$
            f(0) = \arctan{\left( \tfrac{-1}{1} \right)} - \arctan{(0)} = \arctan{(-1)}
            $$

            Let $\theta = \arctan{(-1)}$. Then $\tan(\theta) = \arctan{\Big( \tan(\theta) \Big)} = -1$. Since $\arctan(x) \in \left( -\frac{\pi}{2}, \frac{\pi}{2} \right)$, $\theta = \arctan{(-1)} = -\frac{\pi}{4}$.

            Therefore, the constant value of $f(x) = \arctan{\left( \dfrac{ax - 1}{ax + 1} \right)} - \arctan{(ax)}$ for $a \gt 0, x \gt -\frac{1}{a}$ is $-\frac{\pi}{4}$.

        d.  Note $\arctan(x)$ is continuous and differentiable over all real $x$.

            Consider the interval $(2, 3)$. By the mean value theorem, there exists some $c \in (2, 3)$ such that

            $$
            f'(c) = \dfrac{1}{1 + c^2} = \dfrac{\arctan{(3)} - \arctan{(2)}}{3 - 2} = \arctan{(3)} - \arctan{(2)}
            $$

            Since $2 \lt c$, then

            $$
            \arctan{(3)} - \arctan{(2)} = \dfrac{1}{1 + c^2} \lt \dfrac{1}{1 + 2^2} = \dfrac{1}{5}
            $$

            Since $c \lt 3$, then

            $$
            \arctan{(3)} - \arctan{(2)} = \dfrac{1}{1 + c^2} \gt \dfrac{1}{1 + 3^2} = \dfrac{1}{10}
            $$

            Therefore, combining these two inequalities, we have

            $$
            \frac{1}{10} \lt \arctan{(3)} - \arctan{(2)} \lt \frac{1}{5}
            $$

            as desired.

    11. There is no solution provided for this question.
