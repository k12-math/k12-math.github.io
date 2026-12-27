---
title: "Curve Sketching"
source: "https://courseware.cemc.uwaterloo.ca/11/25/assignments/197"
course: "Calculus and Vectors"
---

# Curve Sketching

## Lesson Part 1

### In This Module

<!-- -->

-   We will revisit the algorithm for curve sketching and apply it to curves whose equations involve exponential, logarithmic, and trigonometric functions.

### Algorithm for Curve Sketching

Here is a quick review of the steps:

<!-- -->

1.  Find the domain.
2.  Find the $y$-intercept of the function.
3.  Find all discontinuities.
4.  Locate the $x$-intercept(s).
5.  Locate the horizontal asymptote(s).
6.  Locate the oblique asymptote(s).
7.  Find the critical point(s) of the function (where $f' = 0$ or DNE).
8.  Use the critical point(s) to find the intervals of increase/decrease.
9.  Find the possible point(s) of inflection (where $f'' = 0$ or DNE).
10. Find all of the intervals of concavity.
11. Use all of this information to sketch the function.

Since we are no longer dealing with only polynomials and rational functions, we may need to use l'Hospital's rule to aid in computing limits.

### Examples

#### Example 1

Sketch the graph of the function $y = xe^{-x}$.

??? success "Solution"

    Let $f(x) = xe^{-x}$.

    **Step 1.** Find the domain.

    The function $f(x)$ is a product of a polynomial and an exponential which both have domain $\mathbb{R}$, and so the domain of $f(x)$ is $\mathbb{R}$.

    **Step 2.** Find the $y$-intercept of the function.

    The $y$-intercept of $f(x)$ is $f(0) = 0e^{-0} = 0$.

    Let's start building our sketch of $f(x)$. Here we plot the $y$-intercept $(0, 0)$ on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/4de24417-eg1_1.png)

    **Step 3.** Find all discontinuities.

    Since $x$ and $e^{-x}$ are both continuous functions, so is $f(x)$. Therefore, $f(x)$ has no discontinuities.

    **Step 4.** Locate the $x$-intercept(s).

    Since $e^{-x} \neq 0$, we have $f(x) = xe^{-x}=0$ if and only if $x=0$, the $x$-intercept of $f(x)$ is $x=0$.

    There's nothing new to plot here, as our $x$-intercept is actually equal to the $y$-intercept, which we've already plotted.

    Now let's proceed to steps five and six together.

    **Steps 5 and 6.** Locate the horizontal and oblique asymptotes.

    We need to examine the behaviour of the function $f(x)$ as $x$ approaches $\pm\infty$:

    Consider $\displaystyle \lim_{x \rightarrow \infty} xe^{-x} = \lim_{x \rightarrow \infty} \dfrac{x}{e^{x}}$.

    Notice that, because $e$ has a negative exponent, we can rewrite this as a quotient, and consider $\displaystyle \lim_{x \rightarrow \infty} \dfrac{x}{e^{x}}$. As $x \to\infty$, the numerator $x$, of course, approaches infinity as well, and the denominator approaches infinity.

    Since this is an indeterminate form of type $\frac{\infty}{\infty}$, we can use l'Hospital's rule to evaluate the limit:

    $$
    \begin{align*} \lim_{x \rightarrow \infty} xe^{-x} & = \lim_{x \rightarrow \infty} \frac{x}{e^{x}} \\ & = \lim_{x \rightarrow \infty} \frac{\dfrac{d}{dx}\Big(x\Big)}{\dfrac{d}{dx}\Big(e^{x}\Big)} \\ & = \lim_{x \rightarrow \infty} \frac{1}{e^{x}} \\ & = 0 \end{align*}
    $$

    Since the numerator is a constant and the denominator is an exponential that goes to infinity, this limit is equal to zero.

    Now consider $\displaystyle \lim_{x \rightarrow -\infty} xe^{-x}$.

    Of course, the term $x$ approaches negative infinity.

    ![](../../../assets/cemc/calculus-and-vectors/4a96e86c-explimit.png)

    We can see from a sketch of $y = e^{-x}$ that, as $x \rightarrow -\infty$, $e^{-x} \rightarrow \infty$.

    Therefore, as $x$ approaches negative infinity, $f(x)$ is a very large negative number times a very large positive number, so the product is a very large negative number.

    $$
    \lim_{x \rightarrow -\infty} x e^{-x} \rightarrow -\infty
    $$

    Let's record this behavior on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/6b924a89-eg1_2.png)

    Since $f(x) =xe^{-x} \geq 0$ for $x \geq 0$, the function approaches the horizontal asymptote $y=0$ from above.

    Here, we have no oblique asymptote as the function decreases exponentially as $x \rightarrow -\infty$.

    **Step 7.** Find the critical point(s) of the function (where $f' = 0$ or DNE).

    Since $f(x)$ is a product, using the product rule, we get

    $$
    \begin{align*} f'(x) & = x\left(\dfrac{d}{dx}\Big(e^{-x}\Big)\right) + e^{-x}\left(\dfrac{d}{dx}\Big(x\Big)\right) \\ & = x (-e^{-x}) + e^{-x}(1) \\ & = e^{-x} - xe^{-x} \\ & = (1-x)e^{-x} \end{align*}
    $$

    Here we have a polynomial times an exponential, so $f'(x)$ is defined for all real numbers $x$. Therefore, critical points only occur when $f'(x)=0$.

    Now, $f'(x)=0$ if one or the other or both of the terms in the product are equal to zero.

    As $e^{-x} \neq 0$, we have $f'(x)=0$ if and only if $x=1$.

    So $f$ has exactly one critical point at $x=1$.

    **Step 8.** Use the critical point(s) to find the intervals of increase/decrease.

    The derivative of $f$ can change signs only at the critical point $x=1$. So we examine the sign of the derivative on the interval $x \lt 1$ and the interval $x \gt 1$. Again, $f'(x)$ is a product of two factors. The exponential factor is always positive, but the linear factor will change sign.

    If $x \lt 1$, then the factor $1-x$ is a positive number. If $x \gt 1$, then the factor $1-x$ is a negative number. Therefore, the derivative is positive on the interval $x \lt 1$, and negative on the interval $x \gt 1$. It follows that the function is increasing on the interval $x \lt 1$, and decreasing on the interval $x \gt 1$.

    This analysis of the intervals of increase and decrease is summarized in the following table:

    | Interval | $x\lt 1$ | $x \gt 1$ |
    | --- | --- | --- |
    | $f'(x) =(1-x)e^{-x}$ | $(+)(+)\gt 0$ | $(-)(+)\lt 0$ |
    | $f(x)$ | Increasing | Decreasing |

    Since the slope is going from positive to negative, we conclude that $x=1$ is a local *maximum*, and the maximum value is $f(1) = 1 e^{-1} = \frac{1}{e} \approx 0.37$.

    Let's plot the local maximum, $\left(1, \frac{1}{e}\right)$, and label the intervals of increase and decrease on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/328111c7-eg1_3.png)

    **Step 9.** Find the possible point(s) of inflection (where $f'' = 0$ or DNE).

    That is, we find all points at which $f(x)$ may change concavity. A concavity change may occur where $f''(x) = 0$ or where $f''(x)$ does not exist.

    We have $f'(x) = (1-x)e^{-x}= e^{-x}-xe^{-x}$ and so, using the product rule, we have

    $$
    \begin{align*} f''(x) & = \dfrac{d}{dx}\Big(e^{-x}\Big) - \dfrac{d}{dx}\Big(x e^{-x}\Big) \\ & = -e^{-x} -\Bigr[x (-e^{-x}) +e^{-x}\Bigr] \\ & = -2e^{-x} + x e^{-x} \\ & = (x-2)e^{-x} \end{align*}
    $$

    Therefore, $f''(x) = 0$ if and only if $x=2$. Note that $f''(x)$ is defined for all $x$.

    The function value at this point is $f(2) = 2e^{-2} \approx 0.27$.

    **Step 10.** Find all of the intervals of concavity.

    We can now determine the intervals on which the function is concave up and concave down.

    Since the domain of $f''(x)$ is all of $\mathbb{R}$, the concavity of $f(x)$ can only change at the point of inflection $x=2$.

    Again, the second derivative is a product of two functions. The second function, the exponential, is always positive. And so the sign is determined by the linear factor $x-2$.

    If $x \lt 2$, then this factor is negative. If $x \gt 2$, then this factor is positive. Therefore, the second derivative is negative on the interval $x \lt 2$, and positive on the interval $x \gt 2$. So our function is concave down on the first interval, and concave up on the second interval.

    Therefore, $f(x)$ has a point of inflection at $(2,2e^{-2})$.

    This analysis of the intervals of concavity is summarized in the following table:

    | Interval | $x\lt 2$ | $x \gt 2$ |
    | --- | --- | --- |
    | $f''(x)=(x-2)e^{-x}$ | $(-)(+)\lt 0$ | $(+)(+)\gt 0$ |
    | $f(x)$ | Concave down | Concave up |

    Let's label these intervals of concavity, along with our point of inflection.

    ![](../../../assets/cemc/calculus-and-vectors/d34af46c-eg1_4.png)

    **Step 11.** Use all of this information to sketch the function.

    We make the following sketch.

    ![](../../../assets/cemc/calculus-and-vectors/aa502f81-eg1_9.png)

    Starting at $(0, 0)$ and using the information recorded on our graph, we see that $f$ is increasing from $x=0$ to $x=1$, and is also concave down.

    From $x=1$ to $x=2$, it is still concave down, but it switches to decreasing at our local maximum, $x = 1$.

    From $x=2$ onwards, we still have a decreasing function, but the function switches to concave up at the point of inflection $x=2$. Here, we see that the function indeed approaches the horizontal asymptote of $y = 0$ from above.

    Finally, on the interval $x \le 0$, we know our function approaches negative infinity. How fast does it approach negative infinity? Well, we can always plot a few points to help us make this graph if necessary.

### Check Your Understanding A

#### Question

Given the formulas for $\displaystyle f(x)=-\frac{\ln (-x)}{x^4}$ and $\displaystyle f^{\prime}(x)=\frac{1-4 \ln (-x)}{x^5}$, select the graph of $y=f(x)$ from the choices below.

<!-- -->

1.  Graph A

    ![The function for Graph A, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/fa638fa4-review-01b-graphA.png)

    **Image Description:** The function has an $x$-intercept at $x=-1$. The function has an absolute minimum at the point at approximately $(-1.3, -0.09)$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. As $x \rightarrow -\infty$, $y \rightarrow 0$.

2.  Graph B

    ![The function for Graph B, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/37d9b5d1-review-01b-graphB.png)

    **Image Description:** The function has an $x$-intercept at $x=-1$.The function has an absolute maximum at approximately $(-1.3, 0.09)$. As $x \rightarrow 0^{-}$, $y \rightarrow -\infty$. As $x \rightarrow -\infty$, $y \rightarrow 0$.

3.  Graph C

    ![The function for Graph C, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/f2b461c8-review-01b-graphC.png)

    **Image Description:** The function has an $x$-intercept at $x=1$. The function has an absolute minimum at approximately $(1.3, -0.09)$. As $x \rightarrow 0^{+}$, $y \rightarrow \infty$. As $x \rightarrow \infty$, $y \rightarrow 0$.

4.  Graph D

    ![The function for Graph D, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/e2568d89-review-01b-graphD.png)

    **Image Description:** The function has an $x$-intercept at $x=1$. The function has an absolute maximum at approximately $(1.3, -0.05)$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. As $x \rightarrow -\infty$, $y \rightarrow 0$.

??? success "Answer"

    The correct graph is option 1, Graph A.

    **Feedback**

    <!-- -->

    -   The domain of $\displaystyle f(x)=-\frac{\ln (-x)}{x^4}$ is $x \lt 0$. Alternatively, we could eliminate Graph C by observing that the $x$-intercept of $y=f(x)$ should be $x=-1$ and not $x=1$ as in Graph C.
    -   Since $\displaystyle f^{\prime}(x)=\frac{1-4 \ln (-x)}{x^5}=0$ when $\displaystyle \ln (-x)=\frac{1}{4}$ or $x=-e^{\frac{1}{4}} \approx-1.284025$, Graph D cannot be the graph of $y=f(x)$.
    -   Since $\displaystyle \lim _{x \rightarrow 0^{-}} \ln (-x) \rightarrow-\infty$ and $\displaystyle \lim _{x \rightarrow 0^{-}} x^4=0$ (approaching $0$ from above), we have

    $\displaystyle \lim _{x \rightarrow 0^{-}}-\frac{\ln (-x)}{x^4} \rightarrow-\frac{-\infty}{0^{+}} \rightarrow \infty$

    and therefore Graph B cannot be the graph of $y=f(x)$. Alternatively, we could eliminate Graph B by obeserving that the local extreme should be a minimum, and not a maximum as in Graph B. Therefore the graph of $y=f(x)$ is Graph A.

## Lesson Part 2

### Examples

#### Example 2

Sketch the graph of the function $y = \dfrac{\cos{(x)}}{1+\sin{(x)}}$.

??? success "Solution"

    Let $f(x) = \dfrac{\cos{(x)}}{1+\sin{(x)}}$.

    Since $\cos{(x)}$ and $1+\sin{(x)}$ have period $2\pi$, so does $f(x)$.

    We will sketch the curve $y=f(x)$ over the interval $[0,2\pi]$.

    **Step 1.** The functions $\cos{(x)}$ and $1+\sin{(x)}$ are both continuous, and so the domain of $f(x)$ is all real numbers $x$ such that $1+\sin{(x)}\neq 0$.

    Thus, the denominator is $0$ when $\sin(x)=-1$.

    We have $\sin{(x)} = -1$ when $x = \dfrac{3\pi}{2} + 2k\pi$, for any integer $k$, and so the domain of $f(x)$ is

    $$
    \left\{x \in \mathbb{R} : x \neq \frac{3\pi}{2} + 2k\pi, k \text{ is any integer}\right\}
    $$

    On the interval $[0,2\pi]$, $f(x)$ is only undefined at the point $x = \dfrac{3\pi}{2}$.

    **Step 2.** The $y$-intercept of $f(x)$ is

    $f(0) = \dfrac{\cos{(0)}}{1+\sin{(0)}} = \dfrac{1}{1+0} = 1$

    Since $f(x)$ has period $2\pi$, we also have $f(2 \pi) = 1$.

    Let's plot these two points, $(0, 1)$ and $(2 \pi, 1)$, on a graph.

    ![](../../../assets/cemc/calculus-and-vectors/ff0e70ce-eg2_2.png)

    **Step 3.** The function $f(x)$ has a discontinuity at each point where the denominator is $0$; in other words, when $\sin{(x)}=-1$. As we previously mentioned, this occurs when $x = \dfrac{3\pi}{2} + 2k\pi$ for any integer $k$.

    There is one point of discontinuity in the interval $[0,2\pi]$ at $x = \dfrac{3\pi}{2}$.

    Let's examine the behaviour of the function as it approaches this discontinuity from the left and from the right.

    As $\cos{\left(\dfrac{3\pi}{2}\right)} = 0$ and $1+ \sin{\left(\dfrac{3\pi}{2}\right)} = 1+(-1) = 0$, the limits as $x \rightarrow \dfrac{3\pi}{2}^{-}$ and $x \rightarrow \dfrac{3\pi}{2}^{+}$ are indeterminate forms of type $\dfrac{0}{0}$.

    Therefore, we'll need l'Hopital's rule to compute this limit. Let's start with the limit from the left.

    Using L'Hospital's rule we have

    $$
    \begin{align*} \lim_{x \rightarrow \frac{3\pi}{2}^{-} } \dfrac{\cos{(x)}}{1+\sin{(x)}} & = \lim_{x \rightarrow \frac{3\pi}{2}^{-}} \frac{\dfrac{d}{dx}\Big(\cos{(x)}\Big)}{\dfrac{d}{dx}\Big(1 + \sin{(x)}\Big)} \\ & = \lim_{x \rightarrow \frac{3\pi}{2}^{-} } \dfrac{-\sin{(x)}}{\cos{(x)}} \end{align*}
    $$

    provided that the second limit exists or approaches $\pm \infty$.

    As $x \rightarrow \dfrac{3\pi}{2}^{-}$, the function $\sin{(x)}$ approaches $-1$. Therefore, the numerator approaches positive $1$. The cosine function in the denominator approaches $0$. And if you look of the graph of $\cos(x)$, it approaches $0$ from below. So as $x \rightarrow \dfrac{3\pi}{2}^{-}$, $f(x)$ looks like $1$ over a very small negative number, and so this function goes to negative infinity.

    In other words, as $x \rightarrow \dfrac{3\pi}{2}^{-}$, $\dfrac{-\sin{(x)}}{\cos{(x)}} \approx \dfrac{-(-1)}{0^{-}} \rightarrow - \infty$ and so

    $$
    \lim_{x \rightarrow \frac{3\pi}{2}^{-}}\dfrac{\cos{(x)}}{1+\sin{(x)}} \rightarrow - \infty
    $$

    Similarly, we can use l'Hopital's rule for the right-hand limit. Again, the limit as $x \rightarrow \dfrac{3\pi}{2}^{+}$ is equal to the limit of the derivatives.

    $$
    \lim_{x \rightarrow \frac{3\pi}{2}^{+} } \frac{\cos{(x)}}{1+\sin{(x)}} = \lim_{x \rightarrow \frac{3\pi}{2}^{+} } \frac{-\sin{(x)}}{\cos{(x)}}
    $$

    Here, as $x \rightarrow \dfrac{3\pi}{2}^{+}$, again, $\sin(x)$ approaches $-1$. So the numerator approaches $1$. And the denominator, $\cos(x)$, again approaches $0$, but this time, from above. Therefore, we have $1$, a constant, over a very small positive number. So this function approaches positive infinity.

    In other words, as $x \rightarrow \dfrac{3\pi}{2}^{+}$, we have $\dfrac{-\sin{(x)}}{\cos{(x)}} \approx\dfrac{-(-1)}{0^{+}} \rightarrow +\infty$ and hence the limit is $+ \infty$.

    Therefore, $f(x)$ has a vertical asymptote at $x= \dfrac{3\pi}{2}$. Approaching this vertical asymptote from the right, $f(x)$ approaches positive infinity. And approaching this vertical asymptote from the left, our function $f(x)$ approaches negative infinity. Here we record this information on the graph.

    ![](../../../assets/cemc/calculus-and-vectors/91d621bd-eg2_3.png)

    **Step 4.** The roots of $f(x)$ occur when the numerator of $f(x)$ is $0$, but the denominator is non-zero.

    Over the interval $[0,2\pi]$, we have $\cos{(x)} = 0$ when $x = \dfrac{\pi}{2}$ and $x = \dfrac{3\pi}{2}$.

    Since

    $$
    \begin{align*}\sin\left(\dfrac{3\pi}{2}\right)= -1 & \Rightarrow & 1+ \sin\left(\dfrac{3\pi}{2}\right) =0 \\ \sin\left(\dfrac{\pi}{2}\right) = 0 & \Rightarrow & 1 + \sin\left(\dfrac{\pi}{2}\right) \neq 0 \end{align*}
    $$

    only $x=\dfrac{\pi}{2}$ is a root of $f(x)$.

    So in the interval $[0,2\pi]$, we have one $x$-intercept at $x = \dfrac{\pi}{2}$.

    Here we plot the $x$-intercept $(\dfrac{\pi}{2}, 0)$.

    ![](../../../assets/cemc/calculus-and-vectors/80c4aacf-eg2_4.png)

    **Steps 5 and 6.** As $f(x)$ is periodic, the limit of $f(x)$ as $x$ approaches positive or negative infinity does not exist.

    **Step 7.** Now let's find the critical points of $f$.

    We find $f'(x)$ using the quotient rule:

    $$
    \begin{align*} f'(x) & = \dfrac{(1+\sin{(x)}) \dfrac{d}{dx}\Big[\cos{(x)}\Big] - \cos{(x)}\dfrac{d}{dx}\Big[1 + \sin{(x)}\Big]}{(1 + \sin{(x)})^{2}} \\ & = \dfrac{(1+\sin{(x)}) [-\sin{(x)}] - \cos{(x)}[\cos{(x)}]}{(1 + \sin{(x)})^{2}} \\ & = \dfrac{-\sin{(x)} - \sin^{2}{(x)} - \cos^{2}{(x)}}{(1 + \sin{(x)})^{2}} \\ & = \dfrac{-\sin{(x)} - (\sin^{2}{(x)} +\cos^{2}{(x)})}{(1 + \sin{(x)})^{2}} \\ & = \dfrac{-\sin{(x)} - 1}{(1 + \sin{(x)})^{2}} \\ & = \dfrac{-(1+\sin{(x)})}{(1 + \sin{(x)})^{2}} \\ & = -\dfrac{1}{1 + \sin{(x)}} \end{align*}
    $$

    Notice from the formula of $f'(x)$, we can never have $f'(x)=0$. And so any critical points of the function must occur when $f'(x)$ is undefined.

    The derivative $f'(x)$ is undefined when $\sin{(x)}=-1$, which would make the denominator $0$.

    Over the interval $[0,2\pi]$, this occurs at $x = \dfrac{3\pi}{2}$.

    Although $f'(x)$ is not defined at $x=\dfrac{3\pi}{2}$, there is no critical point here since $x=\dfrac{3\pi}{2}$ does not lie in the domain of $f$. Recall that we have a vertical asymptote there, although we will need to consider the number $x=\dfrac{3\pi}{2}$ in the next step when we determine the intervals of increase and decrease.

    In particular, since $f(x)$ has no critical points, the function $f(x)$ has no local extremes.

    **Step 8.** Now, we find the intervals of increase and decrease.

    Since $\sin{(x)} \geq -1$, by adding $1$ to both sides of this inequality we have $1 + \sin{(x)}\geq 0$ for all $x$ and, in particular, $1 + \sin{(x)}\gt 0$ for all $x$ in the domain of $f(x)$.

    Therefore, we have $f'(x) = - \dfrac{1}{1+\sin{(x)}} \lt 0$ for all $x$ in the domain of $f(x)$ and so the function $f(x)$ is always decreasing.

    Let's record this information on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/1f7914ea-eg2_5.png)

    **Step 9.** Finally, we find all points at which $f(x)$ may change concavity. A concavity change may occur where $f''(x) = 0$ or where $f''(x)$ does not exist. Since $f'(x) = -\frac{1}{1+ \sin{(x)}} = - (1+\sin{(x)})^{-1}$

    we will use the power rule and the chain rule to find $f''(x)$:

    $$
    \begin{align*} f''(x) & = +(1 + \sin{(x)})^{-2} \dfrac{d}{dx}\Big[1+\sin{(x)}\Big] \\ & = \dfrac{\cos{(x)}}{(1+\sin{(x)})^{2}} \end{align*}
    $$

    We have $f''(x) = 0$ when $\cos(x) = 0$ and $1 + \sin(x) \neq 0$. This occurs when $x = \dfrac{\pi}{2}$. We have $f''$ undefined when $1 + \sin(x) = 0$.

    This occurs when $x = \dfrac{3\pi}{2}$. These are the only two $x$ values at which $f(x)$ may change concavity.

    Notice that the only possible point of inflection, $\left( \frac{\pi}{2} , 0 \right)$, has already been plotted on our graph.

    **Step 10.** We can now determine the intervals on which the function is concave up and concave down.

    Again, we will restrict ourselves to the interval $[0,2\pi]$.

    The concavity of $f(x)$ can change either at the point $x = \frac{\pi}{2}$, or at the discontinuity $x = \frac{3\pi}{2}$. We will examine the sign of the second derivative $f''(x)= \dfrac{\cos{(x)}}{(1+\sin{(x)})^{2}}$ on these intervals.

    First, we notice that we have a square in the denominator, and so this term is always positive. So the sign of the second derivative will depend on the sign of the numerator, or the cosine function.

    Over the interval from $0$ to $\frac{\pi}{2}$, $\cos(x)$ is positive, and so the second derivative is positive.

    Between $\frac{\pi}{2}$ and $\frac{3\pi}{2}$, $\cos(x)$ is negative, and so the second derivative is negative.

    From $\frac{3\pi}{2}$ to $2\pi$, $\cos(x)$ is positive again, and so the second derivative is positive.

    This corresponds to concave up, concave down, and concave up, respectively, as summarized in the following table.

    | Interval | $0 \lt x \lt \frac{\pi}{2}$ | $\frac{\pi}{2} \lt x \lt \frac{3\pi}{2}$ | $\frac{3\pi}{2} \lt x\lt 2\pi$ |
    | --- | --- | --- | --- |
    | $f''(x)=\dfrac{\cos{(x)}}{(1+\sin{(x)})^{2}}$ | $\dfrac{(+)}{~(+)~} \gt 0$ | $\dfrac{(-)}{~(+)~} \lt 0$ | $\dfrac{(+)}{~(+)~} \gt 0$ |
    | $f(x)$ | Concave up | Concave down | Concave up |

    Observe that $f(x)$ has a point of inflection at $x = \dfrac{\pi}{2}$.

    Let's record this information, along with the point of inflection, on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/48b1691b-eg2_6.png)

    **Step 11.** Using all of the information that we have gathered, we make the following sketch.

    First recall that the function is always decreasing. From $0$ to $\frac{\pi}{2}$, the function is concave up, so we draw the following curve.

    ![](../../../assets/cemc/calculus-and-vectors/f252d3a5-eg2_7.png)

    At the point of inflection $x=\frac{\pi}{2}$, the function becomes concave down and approaches negative infinity as $x$ approaches the vertical asymptote $\frac{3\pi}{2}$. So we get the following sketch.

    ![](../../../assets/cemc/calculus-and-vectors/e6d09f30-eg2_8.png)

    As $x$ approaches the asymptote from the right, the function $f(x)$ approaches infinity. And over this interval, it is concave up.

    ![](../../../assets/cemc/calculus-and-vectors/dff6c5bf-eg2_9.png)

    Here we have the final graph of our curve over the interval from $0$ to $2 \pi$.

    This graph will repeat with period $2\pi$ and so we get the graph of $\color{BrickRed}f(x)$.

    ![](../../../assets/cemc/calculus-and-vectors/553e3e6d-eg2final_2.png)

    Note the similarities and differences between this graph and the graph of $\color{NavyBlue}\cot{(x)} = \dfrac{\cos{(x)}}{\sin{(x)}}$. Slightly different, this equation is very similar to the equation of our curve.

    ![Cotangent has the same shape as f, but is horizontally compressed and translated, repeating twice as often.](../../../assets/cemc/calculus-and-vectors/ad923695-eg2final_3.png)

### Check Your Understanding B

#### Question

Given the formulas for $\displaystyle f(x)=\frac{e^x}{x}$ and $\displaystyle f^{\prime}(x)=\frac{(x-1) e^x}{x^2}$, select the graph of $y=f(x)$ from the choices below.

<!-- -->

1.  Graph A

    ![The function for Graph A, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/95044465-review-01c-graphA.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the second quadrant as $x \rightarrow -\infty$, $y \rightarrow 0$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. In the fourth quadrant the function has a local maximum at approximately $(1, -2.5)$. As $x \rightarrow 0^{+}$, $y \rightarrow -\infty$.To the right of the local maximum the function decreases, concave down, as it exits the graph.

2.  Graph B

    ![The function for Graph B, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/40842b74-review-01c-graphB.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the second quadrant as $x \rightarrow -\infty$, $y \rightarrow 0$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. In the first quadrant the function has a local minimum at approximately $(4, 0.25)$. As $x \rightarrow 0^{+}$, $y \rightarrow \infty$.To the right of the local minimum the function increases, concave up, as it exits the graph.

3.  Graph C

    ![The function for Graph C, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/9b5a21fe-review-01c-graphC.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the third quadrant as $x \rightarrow -\infty$, $y \rightarrow 0$. As $x \rightarrow 0^{-}$, $y \rightarrow -\infty$. In the first quadrant the function has a local minimum at approximately $(1, 2.5)$. As $x \rightarrow 0^{+}$, $y \rightarrow \infty$.To the right of the local minimum the function increases, concave up, as it exits the graph.

4.  Graph D

    ![The function for Graph D, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/0241e9a3-review-01c-graphD.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the second quadrant, the function has a local minimum at approximately $(-1, 2.5)$. To the left of the local minimum the function increases, concave up, as it exits the graph. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. In the fourth quadrant as $x \rightarrow 0^{+}$, $y \rightarrow -\infty$. As $x \rightarrow \infty$, $y \rightarrow 0$.

#### Answer—Version 3

The correct graph is option 3, Graph C.

#### Feedback—Version 3

<!-- -->

-   Since $f^{\prime}(x)=0$ when $x-1=0$ or $x=1$, Graph B or Graph D cannot be the graph of $y=f(x)$.
-   We eliminate Graph A by observing that the local extreme should be a minimum, and not a maximum as in Graph A.

Therefore the graph of $y=f(x)$ is Graph C.

## Lesson Part 3

### Examples

#### Example 3

Sketch the graph of the curve $y = \dfrac{e^{x}}{x}$.

??? success "Solution"

    Let $f(x) = \dfrac{e^{x}}{x}$.

    **Step 1.** The function $f(x)$ is a quotient of an exponential and a polynomial both having domain $\mathbb{R}$.

    The function $f(x)$ is undefined only when the denominator is $0$ and so the domain of $f(x)$ is all real numbers except $x =0$.

    **Step 2.** Since $f(0)$ is undefined (as we found in step 1), $f(x)$ has no $y$-intercept.

    That is, $f(x)$ does not cross the $y$-axis.

    **Step 3** (discontinuities)**:** Since $e^{x}$ and $x$ are both continuous functions, $f(x)$ is continuous at every point in its domain.

    There is only $1$ discontinuity, occurring at $x=0$.

    Let's examine the behaviour of $f(x)$ as $x$ approaches $0$ from the left and from the right.

    As $x \rightarrow 0^{+}$, $f(x) = \dfrac{e^{x}}{x} \approx \dfrac{1}{0^{+}} \rightarrow +\infty$.

    As $x \rightarrow 0^{-}$, $f(x) = \dfrac{e^{x}}{x} \approx \dfrac{1}{0^{-}} \rightarrow -\infty$.

    Therefore, $f(x)$ has a vertical asymptote at $x=0$.

    Let's record this information on a graph.

    ![](../../../assets/cemc/calculus-and-vectors/f0893165-eg3_1.png)

    **Step 4.** Since $e^x$ is always non-zero, we have $f(x) \neq 0$ for all $x$ in the domain of $f(x)$ and so $f(x)$ has no $x$-intercept.

    **Steps 5 and 6.** We need to examine the behaviour of the function as $x$ approaches $\pm\infty$:

    $$
    \begin{align*} &\displaystyle \lim_{x \rightarrow \infty} \frac{e^{x}}{x} &\text{indeterminant form } \left( \dfrac{\infty}{\infty}\right) \\ & =\displaystyle \lim_{x \rightarrow \infty} \frac{\dfrac{d}{dx}\Big(e^{x}\Big)}{\dfrac{d}{dx}\Big(x\Big)} & \text{by l'Hospital's rule} \\ &=\displaystyle \lim_{x \rightarrow \infty} \frac{e^{x}}{1} \\ &\rightarrow \infty \end{align*}
    $$

    We do not need L'Hospital's rule to examine the limit as $x$ approaches $-\infty$. As $x \rightarrow -\infty$, $\dfrac{e^{x}}{x} \approx \dfrac{0^{+}}{-\infty} \rightarrow 0$

    ![](../../../assets/cemc/calculus-and-vectors/99bea67d-eg3_2.png)

    Since $f(x) \lt 0$ for $x \lt 0$, the function approaches the horizontal asymptote $y=0$ from below.

    Here, we have no oblique asymptote as the function increases exponentially as $x \rightarrow \infty$.

    **Step 7.** Next, we determine the critical points of $f(x)$ to locate the extreme values.

    Using the quotient rule, we get

    $$
    f'(x) = \frac{xe^{x} - e^{x}}{x^{2}} = \frac{e^{x}(x-1)}{x^{2}}
    $$

    Since $e^{x}$ and $x^{2}$ are positive for all $x \neq 0$, we have $f'(x) = 0$ if and only if the term $x - 1 = 0$. In other words, if $x=1$.

    Therefore, $f(x)$ has a local extreme at $x=1$.

    Since $f(x)$ (and $f'(x)$) is undefined at $x=0$, we also have a critical point at $x=0$.

    **Step 8.** Let's examine the sign of the derivative on the intervals $x\lt 0$, $0\lt x\lt 1$ and $x\gt 1$, determined by the critical points of $f(x)$.

    Remember, $f(x)$ is a quotient where in the numerator we have a product of two terms. As we've noted, $e^x$ and $x^2$ are always positive, so the sign of the derivative will depend on the sign of $x - 1$.

    <!-- -->

    -   If $x\lt 0$, then this term is negative and so the derivative is negative.
    -   If $0\lt x\lt 1$, then, again, the term is negative and so the derivative is negative.
    -   If $x\gt 1$, then this term becomes positive, and so the derivative is positive.

    So the intervals are decreasing, decreasing, and increasing, respectively.

    This is summarized as follows:

    | Interval | $x \lt 0$ | $0 \lt x \lt 1$ | $x \gt 1$ |
    | --- | --- | --- | --- |
    | $f'(x)=\dfrac{e^{x}(x-1)}{x^{2}}$ | $\dfrac{(+)(-)}{~(+)~} \lt 0$ | $\dfrac{(+)(-)}{~(+)~} \lt 0$ | $\dfrac{(+)(+)}{~(+)~} \gt 0$ |
    | $f(x)$ | Decreasing | Decreasing | Increasing |

    Therefore, since the slope changes from negative to positive at $x = 1$, there is a local *minimum* at $x=1$ with value $f(1) = \dfrac{e^{1}}{1} = e \approx 2.7$.

    Let's record this local minimum and the intervals of increase and decrease on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/16450719-eg3_3.png)

    **Step 9.** Finally, we find all points at which $f(x)$ may change concavity. A concavity change may occur where $f''(x) = 0$ or where $f''(x)$ does not exist.

    Since $f'(x) = \dfrac{e^{x}(x-1)}{x^{2}}= \dfrac{xe^{x}-e^{x}}{x^{2}}$ we find $f''(x)$ using the quotient rule as follows:

    $$
    \begin{align*} f''(x) & = \dfrac{x^{2} \dfrac{d}{dx}\Bigr[xe^{x}-e^{x}\Bigr] - (xe^{x}-e^{x}) \dfrac{d}{dx} \Bigr[x^{2}\Bigr]}{(x^{2})^{2}} \\ & = \dfrac{x^{2}\Bigr[xe^{x} + e^{x} - e^{x}\Bigr] - (xe^{x} - e^{x})(2x)}{x^{4}} \\ & = \dfrac{x^{3}e^{x} - 2x^{2}e^{x} + 2xe^{x}}{x^{4}} \\ & = \dfrac{e^{x}(x^{2} - 2x + 2)}{x^{3}} \end{align*}
    $$

    Since $e^{x}$ and $x^{3}$ are both non-zero for all $x$ in the domain of $f(x)$, we have $f''(x) = 0$ only if $x^{2}-2x+2=0$.

    Using the quadratic formula, we solve this equation and find

    $$
    x = \frac{2 \pm \sqrt{(-2)^{2} - 4(1)(2)}}{2(1)} = \frac{2 \pm \sqrt{-4}}{2}
    $$

    and so this quadratic has no real roots (since we have a negative under the square root).

    Therefore, we have $f''(x) \neq 0$ for all $x$ in the domain of $f(x)$.

    **Step 10.** We can now determine the intervals on which the function is concave up and concave down.

    Since $f(x)$ has no points of inflection, the only place where the concavity of $f(x)$ can change is at the discontinuity $x=0$. Examining the sign of $f''(x)$ on the intervals $x\lt 0$ and $x\gt 0$ gives

    |   |   |   |
    | --- | --- | --- |
    | Interval | $x \lt 0$ | $x \gt 0$ |
    | $f''(x)= \dfrac{e^{x}(x^{2} - 2x + 2)}{x^{3}}$ | $f''(-1) = \dfrac{(+)(+)}{(-)} \lt 0$ | $f''(1)= \dfrac{(+)(+)}{(+)} \gt 0$ |
    | $f(x)$ | Concave down | Concave up |

    Let's record this information on the graph.

    ![](../../../assets/cemc/calculus-and-vectors/eef16298-eg3_4.png)

    **Step 11.** Using all of the information that we have gathered, we make the following sketch.

    ![](../../../assets/cemc/calculus-and-vectors/4b14cbbe-eg3_6.png)

    On the interval $x \le 0$, we have a decreasing function that's concave down. The function approaches the horizontal asymptote $y = 0$ from below as $x \rightarrow -\infty$, and as $x$ approaches the vertical asymptote $x = 0$, $f(x) \rightarrow -\infty$.

    For $x \gt 0$, the function is always concave up but switches from decreasing to increasing at the local minimum of $x = 1$. As $x$ approaches the vertical asymptote of $x = 0$ from the right, the function approaches $\infty$. And as $x \rightarrow \infty$, $f(x) \rightarrow \infty$ as well.

    ![](../../../assets/cemc/calculus-and-vectors/77b6f731-eg3_7.png)

### Check Your Understanding C

#### Question

Given that

$\displaystyle \begin{aligned} f(x) &=x \ln (x) \\ f^{\prime}(x) &=1+\ln (x) \\ f^{\prime \prime}(x) &=\frac{1}{x} \end{aligned}$

select ALL correct statements about the graph of $y=f(x)$ from the list below.

<!-- -->

a.  The $x$-intercept is $3$.
b.  The graph is concave upward at $x=1$.
c.  The critical point of $f(x)$ lies in the interval $(4,5)$.
d.  The $y$-intercept is $1$.
e.  The function is increasing at $x=2$.
f.  $x=5$ is in domain of $f(x)$.
g.  The function is continuous throughout its domain.

??? success "Answer"

    Statements b), e), f) and g) are correct.

    **Feedback**

    Note that the domain of $f(x), f^{\prime}(x)$ and $f^{\prime \prime}(x)$ is $x\gt 0$.

    <!-- -->

    a.  Since $f(x)=x \ln (x)=0$ when $\ln (x)=0$ or $x=1$, the $x$-intercept is $1$.
    b.  Since $\displaystyle f^{\prime \prime}(x)=\frac{1}{x}$, we have $\displaystyle f^{\prime \prime}(1)=\frac{1}{1}=1 \gt 0$. Therefore, the graph is concave upward at $x=1$.
    c.  We have $f^{\prime}(x)=1+\ln (x)=0$ when $\ln (x)=-1$ or $x=e^{(-1)} \approx 0.37$. Therefore, the critical point does not lie in the interval $(4,5)$.
    d.  Since $f(x)=x \ln (x)$ is not defined at $x=0, f(x)$ has no $y$-intercept.
    e.  Since $f^{\prime}(x)=1+\ln (x)$, we have $f^{\prime}(2)=1+\ln (2) \approx 1 \gt 0$ and so the graph is increasing at $x=2$.
    f.  Since $\ln (x)$ is defined for all $x \gt 0$ and $x$ is defined for all $x$, the domain of $f(x)$ is $x \gt 0$. Therefore $x=5$ does lie in the domain of $f(x)$.
    g.  Since $\ln (x)$ is continuous throughout its domain $x \gt 0$, and $x$ is continuous for all $x, f(x)$ is continuous throughout its domain $x \gt 0$.

## Lesson Part 4

### Examples

#### Challenge Question

Sketch the graph of the curve $y = \dfrac{ \ln{(x)}+x}{e^{x}}$.

??? success "Solution"

    We will need to use tools from many different modules to complete this exercise.

    Let $f(x) = \dfrac{ \ln{(x)}+x}{e^{x}}$.

    **Step 1.** Since the domain of $\ln{(x)}$ is $x \gt 0$, the domain of $\ln{(x)} + x$ is $x \gt 0$.

    Since the domain of $e^{x}$ is $\mathbb{R}$ and $e^{x} \neq 0$, the domain of $f(x)$ is also $x \gt 0$.

    **Step 2.** Since $f(0)$ is not defined, the function $f(x)$ has no $y$-intercept.

    **Step 3.**We find the discontinuities. Since $\ln{(x)}$, $x$ and $e^{x}$ are continuous over the entire domain of $f(x)$, precisely for all $x \gt 0$ and $e^{x} \neq 0$, the function $f(x)$ is continuous at every point in its domain.

    We need to examine the behaviour of $f(x)$ as $x$ approaches the endpoint $x=0$ from the right.

    As $x \rightarrow 0^{+}$, we have $\ln{(x)} + x \rightarrow -\infty$ (because the term $x$ approaches $0$ and $\ln{(x)}$ approaches negative infinity) and $e^{x} \rightarrow 1$ and so the numerator approaches negative infinity and the denominator approaches a constant of $1$ which gives

    $f(x) = \dfrac{\ln{(x)}+x}{e^{x}} \rightarrow - \infty$ as $x \rightarrow 0^{+}$

    Therefore, $f(x)$ has a vertical asymptote at $x=0$.

    We record this information on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/f3243219-eg4_1.png)

    **Step 4.** Find the $x$-intercept or intercepts of $f(x)$, provided they exist. Since $e^{x} \gt 0$ for all $x$, we have $f(x) = \dfrac{\ln{(x)}+x}{e^{x}} = 0$ exactly when $\ln{(x)}+x=0$.

    How many roots does this equation have and how do we locate the roots?

    Note that the roots of this equation are the points $x$ that satisfy $\ln{(x)} = -x$.

    So we can draw a sketch of the log function and the line $y = -x$ to find where they intersect.

    ![](../../../assets/cemc/calculus-and-vectors/92d49519-eg4root.png)

    From a sketch of the two functions in question, we conclude that there is exactly $1$ root, and that the root lies in the interval $[0,1]$.

    Here, we can't get an exact value for the root, so we will use Newton's method to approximate the root to $2$ decimal places, which should be sufficient for our sketch of $f(x)$.

    Using $g(x) = \ln(x)+x$ and $x_{1} =1$, try Newton's method now.

    Newton's method with $g(x) = \ln{(x)}+x$, $g'(x)= \frac{1}{x} + 1$ and $x_{1}=1$ produces the sequence

    $$
    x_{1} = 1, \ x_{2} = 0.500, \ x_{3} \approx 0.564, \ x_{4} \approx 0.567, \ x_{5} \approx 0.567, \ldots
    $$

    Here we see that the sequence has settled to three decimal places, so we conclude that the root of $\ln{(x)}+x =0$, and hence the root of $f(x) = 0$, occurs at $x \approx 0.57$.

    Let's plot this x-intercept on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/b34d8ccd-eg4_2.png)

    **Steps 5 and 6.** Next, we need to determine the behaviour of $f(x) = \dfrac{ \ln{(x)}+x}{e^{x}}$ as $x$ approaches $\infty$.

    Since $f(x)$ is only defined for $x\gt 0$, we do not need to consider the limit as $x$ approaches $-\infty$. We already have the behavior as $x$ approaches the left endpoint of $x = 0$.

    Let's look at the behavior of the numerator, $\ln{(x)}+x$, first. As $x \rightarrow \infty$, the function $\ln(x) \rightarrow \infty$ as well, as does the function $x$. And so the numerator approaches infinity. Similarly, as $x \rightarrow \infty$, the function $e^x$ in the denominator approaches infinity.

    Therefore, we have an indeterminate form of type $\dfrac{\infty}{\infty}$, and so we can use L'Hospital's rule, which means we differentiate both the numerator and the denominator.

    We have

    $$
    \begin{align*} & \displaystyle \lim_{x \rightarrow \infty} \frac{ \ln{(x)}+x}{e^{x}} \qquad &\text{indeterminant form }\left(\dfrac{\infty}{\infty}\right) \\ & =\displaystyle \lim_{x \rightarrow \infty} \frac{\frac{1}{x} + 1}{e^{x}} & \text{indeterminant form }\left(\dfrac{1}{\infty}\right) \\ & =0 \end{align*}
    $$

    using l'Hospital's rule.

    Now, let's figure out whether the function approaches the horizontal asymptote from above or below.

    Since $\ln{(x)} + x \gt 0$ for all $x \geq 1$ and $e^{x} \gt 0$ for all $x$, we have a quotient of a positive number over a positive number. Therefore, $f(x) \gt 0$ for all $x \geq 1$.

    Therefore, the function approaches the horizontal asymptote $y=0$ from above.

    Let's record this information on our graph.

    ![](../../../assets/cemc/calculus-and-vectors/d91a0f4a-eg4_3.png)

    **Step 7.** Let's find the critical points of $f(x)$.

    Using the quotient rule, we find the derivative of $f(x)$:

    $$
    \begin{align*}f'(x) & = \frac{e^{x}\left(\frac{1}{x} + 1\right) - (\ln{(x)} + x)e^{x}}{(e^{x})^{2}} \\ & = \frac{e^{x} \left(\frac{1}{x} - \ln{(x)} - x+1\right)}{(e^{x})^{2} } \\ & = \frac{\frac{1}{x} - \ln{(x)} - x+1}{e^{x}} \end{align*}
    $$

    Since the denominator is always positive, we have $f'(x)=0$ exactly when $\dfrac{1}{x}-\ln{(x)} - x + 1 =0$ or, equivalently, when

    $$
    \begin{align*} \ln{(x)} & = \dfrac{1}{x} - x + 1 \\ & = \dfrac{1 - x^{2} + x}{x} \end{align*}
    $$

    Here we provide a quick sketch of the functions $\ln(x)$ and our rational function $\dfrac{1 - x^{2} + x}{x}$. Of course, we already know what $\ln(x)$ looks like, and we could also sketch this rational function using the algorithm for curve sketching, but we'll omit these steps here.

    ![The rational function looks like two curves with negative slopes on either side of x=0.](../../../assets/cemc/calculus-and-vectors/4c269e06-eg4max.png)

    Sketching the function $\ln{(x)}$ and the rational function $\dfrac{1 - x^{2} + x}{x}$, we see that the two functions intersect at exactly $1$ point, and hence there is $1$ real root of the equation $f'(x)=0$.

    The root is in the interval $[1,2]$. Again, we won't be able to get an exact value for the root, but we use Newton's method with $g(x) = \dfrac{1}{x}-\ln{(x)} - x + 1$ to find the root correct to $2$ decimal places. We'll use technology to do this for us: $x \approx 1.39$.

    Now, this is a bit messy to do by hand using just your personal calculator, but go ahead and give it a go if you like. We do have the tools necessary to compute this. Try this on your own!

    Therefore, the root of $f'(x)=0$ is $x \approx 1.39$.

    Since $f'(x)$ is defined all points in the domain, for all $x\gt 0$, the only critical point of $f(x)$ is $x\approx 1.39$, which is a local extreme.

    **Step 8.** Next we will examine the sign of the derivative on the intervals $0\lt x\lt 1.39$ and $x \gt 1.39$. The sign of the first derivative can change at the critical point that we found in step 7. We'll use our usual table to determine the sign of the first derivative.

    |   |   |   |
    | --- | --- | --- |
    | Interval | $0\lt x\lt 1.39$ | $x \gt 1.39$ |
    | $f'(x)$ | $f'(1) \gt 0$ | $f'(2)\lt 0$ |
    | $f(x)$ | Increasing | Decreasing |

    Therefore, the point $x\approx 1.39$ is a local maximum, and the maximum value is $f(1.39) \approx 0.43$.

    Let's plot the local maximum on our graph and record the information about the intervals of increase and decrease.

    ![](../../../assets/cemc/calculus-and-vectors/c31a9704-eg4_4.png)

    **Step 9.** Finally, we find all points at which $f(x)$ may change concavity. A concavity change may occur where $f''(x) = 0$, or were $f''(x)$ does not exist.

    Since $f'(x) =\dfrac{\frac{1}{x} - \ln{(x)} - x+1}{e^{x}}$, using the quotient rule, we have

    $$
    \begin{align*}f''(x) & = \frac{e^{x}\left(-\frac{1}{x^{2}} - \frac{1}{x}-1\right) - \left(\frac{1}{x} - \ln{(x)} - x +1\right)e^{x}}{(e^{x})^{2}}\\ & = \frac{e^{x} \left(-\frac{1}{x^{2}} - \frac{1}{x}-1 - \frac{1}{x} + \ln{(x)} + x - 1\right)}{(e^{x})^{2}} \\ & = \frac{-\frac{1}{x^{2}}- \frac{2}{x} + \ln{(x)} + x - 2}{e^{x}}\end{align*}
    $$

    The function $f''(x)$ is defined for all $x\gt 0$ and $f''(x) = 0$ if and only if the numerator is $0$. That is, $-\frac{1}{x^{2}}- \frac{2}{x} + \ln{(x)} + x - 2 = 0$.

    As in Step 7, we can use a sketch of $\ln{(x)}$ and an appropriate rational function to determine that this equation has exactly $1$ real root, and we use Newton's method to approximate the root to $2$ decimal places.

    Doing so, we find that $f(x)$ has one point of inflection at $f''(x)=0$ when $x \approx 2.26$.

    Now, this application of Newton's method may be a bit much to do with just your personal calculator, but technology can do it for you.

    **Step 10.** Examining the sign of the second derivative on the intervals $0\lt x\lt 2.26$ and $x\gt 2.26$, we get the following:

    |   |   |   |
    | --- | --- | --- |
    | Interval | $0\lt x\lt 2.26$ | $x \gt 2.26$ |
    | $f''(x)$ | $f''(2) \lt 0$ | $f''(3)\gt 0$ |
    | $f(x)$ | Concave down | Concave up |

    Let's plot our point of inflection and record the information about the concavity of $f$.

    ![](../../../assets/cemc/calculus-and-vectors/6caac8b5-eg4_5.png)

    **Step 11.** Using all of the information that we have gathered, we make the following sketch.

    ![The final graph with all information from each step labelled.](../../../assets/cemc/calculus-and-vectors/860fbaa1-eg4_6.png)

    ![The final graph with the local maximum and point of inflection labelled.](../../../assets/cemc/calculus-and-vectors/e07790a5-eg4_7.png)

    As we have seen in this module, our algorithm for curve sketching applies nicely to curves involving exponential, logarithmic, and trigonometric functions as well. The only real difference here from back when we were sketching only polynomials and rational functions is that we often require L'Hospital's rule to aid in finding limits, and sometimes even Newton's method to locate roots, critical points, and points of inflection. You'll get a chance to practice this algorithm in the student exercises.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01—Version 2 |
| Lesson Part 2: Check Your Understanding B | Question 01—Version 3 |
| Lesson Part 3: Check Your Understanding C | Question 02—Version 1 |

## Review

### Question 01—Version 1

Given the formulas for $\displaystyle f(x)=\frac{\cos (x)}{1-\sin (x)}$ and $\displaystyle f^{\prime}(x)=-\frac{1}{\sin (x)-1}$, select the graph of $y=f(x)$ from the choices below.

<!-- -->

1.  Graph A

    ![The function for Graph A, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/2fcf11f8-review-01a-graphA.png)

    **Image Description:** There are vertical asymptotes at $x=-\dfrac{\pi}{2}$ and $x=\dfrac{3\pi}{2}$. The function has $x$-intercepts at $x=-\dfrac{3\pi}{2}$ and $x=\dfrac{\pi}{2}$. The function starts in the second quadrant and decreases with a concave up curve, as it approaches the first $x$-intercept at $x=-\dfrac{3\pi}{2}$. Once it passes that $x$-intercept, it continues to decrease with a concave down curve as it approaches the vertical asymptote $x=-\dfrac{\pi}{2}$ from the left side. To the right of the vertical asymptote $x=-\dfrac{\pi}{2}$, the function appears from the top decreasing in a concave up curve. The function then passes through the $x$-intercept $x=\dfrac{\pi}{2}$ and continues to decrease with a concave down curve as it approaches the vertical asymptote $x=\dfrac{3\pi}{2}$ from the left side. To the right of the vertical asymptote $x=\dfrac{3\pi}{2}$, the function appears from the top decreasing in a concave up curve as it exits the graph in the first quadrant.

2.  Graph B

    ![The function for Graph B, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/a45956e6-review-01a-graphB.png)

    **Image Description:** There are vertical asymptotes at $x=-\dfrac{3\pi}{2}$ and $x=\dfrac{\pi}{2}$. The function has $x$-intercepts at $x=-\dfrac{\pi}{2}$ and $x=\dfrac{3\pi}{2}$. The function comes onto the graph in the third quadrant and decreases with a concave down curve as it approaches the vertical asymptote $x=-\dfrac{3\pi}{2}$ from the left side. To the right of the vertical asymptote $x=-\dfrac{3\pi}{2}$, the function appears from the top decreasing in a concave up curve. The function then passes through the $x$-intercept $x=-\dfrac{\pi}{2}$ and continues to decrease with a concave down curve as it approaches the vertical asymptote $x=\dfrac{\pi}{2}$ from the left side. To the right of the vertical asymptote $x=\dfrac{\pi}{2}$, the function appears from the top decreasing in a concave up curve as it passes through the $x$-intercept $x=\dfrac{3\pi}{2}$ and exits the graph in the fourth quadrant.

3.  Graph C

    ![The function for Graph C, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/a9aef2d5-review-01a-graphC.png)

    **Image Description:** There are vertical asymptotes at $x=-\dfrac{3\pi}{2}$ and $x=\dfrac{\pi}{2}$. The function has $x$-intercepts at $x=-\dfrac{\pi}{2}$ and $x=\dfrac{3\pi}{2}$. The function comes onto the graph in the second quadrant and increases with a concave up curve as it approaches the vertical asymptote $x=-\dfrac{3\pi}{2}$ from the left side. To the right of the vertical asymptote $x=-\dfrac{3\pi}{2}$, the function appears from the bottom increasing in a concave down curve. The function then passes through the $x$-intercept $x=-\dfrac{\pi}{2}$ and continues to increase with a concave up curve as it approaches the vertical asymptote $x=\dfrac{\pi}{2}$ from the left side. To the right of the vertical asymptote $x=\dfrac{\pi}{2}$, the function appears from the bottom increasing in a concave down curve as it passes through the $x$-intercept $x=\dfrac{3\pi}{2}$ and exits the graph in the fourth quadrant.

4.  Graph D

    ![The function for Graph D, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/33de16b9-review-01a-graphD.png)

    **Image Description:** There are vertical asymptotes at $x=-2\pi$, $x=0$, and $x=2\pi$. The function has $x$-intercepts at $x=-\pi$ and $x=\pi$. The function starts in the second quadrant and decreases with a concave up curve, as it approaches the first $x$-intercept at $x=-\pi$. Once it passes that $x$-intercept, it continues to decrease with a concave down curve as it approaches the vertical asymptote $x=0$ from the left side. To the right of the vertical asymptote $x=0$, the function appears from the top decreasing in a concave up curve. The function then passes through the $x$-intercept $x=\pi$ and continues to decrease with a concave down curve as it approaches the vertical asymptote $x=2\pi$ from the left side.

#### Answer—Version 1

The correct graph is option 3, Graph C.

#### Feedback—Version 1

$\displaystyle f(x)=\frac{\cos (x)}{1-\sin (x)}$, $\displaystyle f^{\prime}(x)=-\frac{1}{\sin (x)-1}$

First, we note that over the interval $[-2 \pi, 2 \pi]$ $-\cos (x)=0$ when $\displaystyle x=-\frac{3}{2} \pi,-\frac{1}{2} \pi, \frac{1}{2} \pi, \frac{3}{2} \pi$ $\sin (x)-1=0$ when $\displaystyle x=-\frac{3}{2} \pi, \frac{1}{2} \pi$ The $x$-intercepts occur when $-\cos (x)=0$ and $\sin (x)-1 \neq 0$. Therefore, the graph has $x$-intercepts at $\displaystyle x=-\frac{1}{2} \pi, \frac{3}{2} \pi$. Since $\sin (x) \leq 1, \sin (x)-1 \leq 0$. It follows that $\displaystyle f^{\prime}(x)=-\frac{1}{\sin (x)-1} \gt 0$ for all $x$ in the domain of $f(x)$. Therefore, $f(x)$ is always increasing. Using the above analysis, we find that the correct graph is Graph C.

### Question 01—Version 2

Given the formulas for $\displaystyle f(x)=-\frac{\ln (-x)}{x^4}$ and $\displaystyle f^{\prime}(x)=\frac{1-4 \ln (-x)}{x^5}$, select the graph of $y=f(x)$ from the choices below.

<!-- -->

1.  Graph A

    ![The function for Graph A, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/fa638fa4-review-01b-graphA.png)

    **Image Description:** The function has an $x$-intercept at $x=-1$. The function has an absolute minimum at the point at approximately $(-1.3, -0.09)$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. As $x \rightarrow -\infty$, $y \rightarrow 0$.

2.  Graph B

    ![The function for Graph B, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/37d9b5d1-review-01b-graphB.png)

    **Image Description:** The function has an $x$-intercept at $x=-1$.The function has an absolute maximum at approximately $(-1.3, 0.09)$. As $x \rightarrow 0^{-}$, $y \rightarrow -\infty$. As $x \rightarrow -\infty$, $y \rightarrow 0$.

3.  Graph C

    ![The function for Graph C, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/f2b461c8-review-01b-graphC.png)

    **Image Description:** The function has an $x$-intercept at $x=1$. The function has an absolute minimum at approximately $(1.3, -0.09)$. As $x \rightarrow 0^{+}$, $y \rightarrow \infty$. As $x \rightarrow \infty$, $y \rightarrow 0$.

4.  Graph D

    ![The function for Graph D, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/e2568d89-review-01b-graphD.png)

    **Image Description:** The function has an $x$-intercept at $x=1$. The function has an absolute maximum at approximately $(1.3, -0.05)$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. As $x \rightarrow -\infty$, $y \rightarrow 0$.

#### Answer—Version 2

The correct graph is option 1, Graph A.

#### Feedback—Version 2

<!-- -->

-   The domain of $\displaystyle f(x)=-\frac{\ln (-x)}{x^4}$ is $x \lt 0$. Alternatively, we could eliminate Graph C by observing that the $x$-intercept of $y=f(x)$ should be $x=-1$ and not $x=1$ as in Graph C.
-   Since $\displaystyle f^{\prime}(x)=\frac{1-4 \ln (-x)}{x^5}=0$ when $\displaystyle \ln (-x)=\frac{1}{4}$ or $x=-e^{\frac{1}{4}} \approx-1.284025$, Graph D cannot be the graph of $y=f(x)$.
-   Since $\displaystyle \lim _{x \rightarrow 0^{-}} \ln (-x) \rightarrow-\infty$ and $\displaystyle \lim _{x \rightarrow 0^{-}} x^4=0$ (approaching 0 from above), we have

$\displaystyle \lim _{x \rightarrow 0^{-}}-\frac{\ln (-x)}{x^4} \rightarrow-\frac{-\infty}{0^{+}} \rightarrow \infty$

and therefore Graph B cannot be the graph of $y=f(x)$. Alternatively, we could eliminate Graph B by obeserving that the local extreme should be a minimum, and not a maximum as in Graph B. Therefore the graph of $y=f(x)$ is Graph A.

### Question 01—Version 3

Given the formulas for $\displaystyle f(x)=\frac{e^x}{x}$ and $\displaystyle f^{\prime}(x)=\frac{(x-1) e^x}{x^2}$, select the graph of $y=f(x)$ from the choices below.

<!-- -->

1.  Graph A

    ![The function for Graph A, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/95044465-review-01c-graphA.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the second quadrant as $x \rightarrow -\infty$, $y \rightarrow 0$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. In the fourth quadrant the function has a local maximum at approximately $(1, -2.5)$. As $x \rightarrow 0^{+}$, $y \rightarrow -\infty$.To the right of the local maximum the function decreases, concave down, as it exits the graph.

2.  Graph B

    ![The function for Graph B, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/40842b74-review-01c-graphB.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the second quadrant as $x \rightarrow -\infty$, $y \rightarrow 0$. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. In the first quadrant the function has a local minimum at approximately $(4, 0.25)$. As $x \rightarrow 0^{+}$, $y \rightarrow \infty$.To the right of the local minimum the function increases, concave up, as it exits the graph.

3.  Graph C

    ![The function for Graph C, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/9b5a21fe-review-01c-graphC.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the third quadrant as $x \rightarrow -\infty$, $y \rightarrow 0$. As $x \rightarrow 0^{-}$, $y \rightarrow -\infty$. In the first quadrant the function has a local minimum at approximately $(1, 2.5)$. As $x \rightarrow 0^{+}$, $y \rightarrow \infty$.To the right of the local minimum the function increases, concave up, as it exits the graph.

4.  Graph D

    ![The function for Graph D, described in detail in the image description.](../../../assets/cemc/calculus-and-vectors/0241e9a3-review-01c-graphD.png)

    **Image Description:** There is a vertical asymptote at $x=0$. In the second quadrant, the function has a local minimum at approximately $(-1, 2.5)$. To the left of the local minimum the function increases, concave up, as it exits the graph. As $x \rightarrow 0^{-}$, $y \rightarrow \infty$. In the fourth quadrant as $x \rightarrow 0^{+}$, $y \rightarrow -\infty$. As $x \rightarrow \infty$, $y \rightarrow 0$.

#### Answer—Version 3

The correct graph is option 3, Graph C.

#### Feedback—Version 3

<!-- -->

-   Since $f^{\prime}(x)=0$ when $x-1=0$ or $x=1$, Graph B or Graph D cannot be the graph of $y=f(x)$.
-   We eliminate Graph A by observing that the local extreme should be a minimum, and not a maximum as in Graph A.

Therefore the graph of $y=f(x)$ is Graph C.

### Question 02—Version 1

Given that

$\displaystyle \begin{aligned} f(x) &=x \ln (x) \\ f^{\prime}(x) &=1+\ln (x) \\ f^{\prime \prime}(x) &=\frac{1}{x} \end{aligned}$

select ALL correct statements about the graph of $y=f(x)$ from the list below.

<!-- -->

a.  The $x$-intercept is $3$.
b.  The graph is concave upward at $x=1$.
c.  The critical point of $f(x)$ lies in the interval $(4,5)$.
d.  The $y$-intercept is $1$.
e.  The function is increasing at $x=2$.
f.  $x=5$ is in domain of $f(x)$.
g.  The function is continuous throughout its domain.

#### Answer—Version 1

Statements b), e), f) and g) are correct.

#### Feedback—Version 1

Note that the domain of $f(x), f^{\prime}(x)$ and $f^{\prime \prime}(x)$ is $x\gt 0$.

<!-- -->

a.  Since $f(x)=x \ln (x)=0$ when $\ln (x)=0$ or $x=1$, the $x$-intercept is $1$.
b.  Since $\displaystyle f^{\prime \prime}(x)=\frac{1}{x}$, we have $\displaystyle f^{\prime \prime}(1)=\frac{1}{1}=1 \gt 0$. Therefore, the graph is concave upward at $x=1$.
c.  We have $f^{\prime}(x)=1+\ln (x)=0$ when $\ln (x)=-1$ or $x=e^{(-1)} \approx 0.37$. Therefore, the critical point does not lie in the interval $(4,5)$.
d.  Since $f(x)=x \ln (x)$ is not defined at $x=0, f(x)$ has no $y$-intercept.
e.  Since $f^{\prime}(x)=1+\ln (x)$, we have $f^{\prime}(2)=1+\ln (2) \approx 1 \gt 0$ and so the graph is increasing at $x=2$.
f.  Since $\ln (x)$ is defined for all $x \gt 0$ and $x$ is defined for all $x$, the domain of $f(x)$ is $x \gt 0$. Therefore $x=5$ does lie in the domain of $f(x)$.
g.  Since $\ln (x)$ is continuous throughout its domain $x \gt 0$, and $x$ is continuous for all $x, f(x)$ is continuous throughout its domain $x \gt 0$.

### Question 02—Version 2

Given that

$\displaystyle \begin{aligned} f(x) &=x^3 e^{2 x} \\ f^{\prime}(x) &=x^2(2 x+3) e^{2 x} \\ f^{\prime \prime}(x) &=x\left(4 x^2+12 x+6\right) e^{2 x} \end{aligned}$

select ALL correct statements about the graph of $y=f(x)$ from the list below.

<!-- -->

a.  The $x$-intercept is $-1$.
b.  The graph is concave upward at $x=1$.
c.  The critical point of $f(x)$ lies in the interval $(-2,-1)$.
d.  The $y$-intercept is $-e$.
e.  The function is increasing at $x=2$.
f.  $x=4$ is in domain of $f(x)$.
g.  The function is continuous throughout its domain.

#### Answer—Version 2

Statements b), c), e), f) and g) are correct.

#### Feedback—Version 2

Note that the domain of $f(x), f^{\prime}(x)$ and $f^{\prime \prime}(x)$ is $x \in \mathbb{R}$.

<!-- -->

a.  Since $e^{2 x} \neq 0$, the function $f(x)=x^3 e^{2 x}=0$ when $x=0$ and so the $x$-intercept is $0$.
b.  Since $f^{\prime \prime}(x)=x\left(4 x^2+12 x+6\right) e^{2 x}$, we have $f^{\prime \prime}(1)=(1)\left(4(1)^2+12(1)+6\right) e^{2(1)} \approx 162 \gt 0$. Therefore, the graph is concave upward at $x=1$.
c.  Since $e^{2 x} \neq 0$, we have $f^{\prime}(x)=x^2(2 x+3) e^{2 x}=0$ when $x=0$ or $\displaystyle x=-\frac{3}{2}$. Therefore, a critical point $\displaystyle x=-\frac{3}{2}$ lies in the interval $(-2,-1)$.
d.  Since $f(x)=x^3 e^{2 x}$ we have $f(0)=(0)^3 e^0=0$ and so the $y$-intercept is $0$.
e.  Since $f^{\prime}(x)=x^2(2 x+3) e^{2 x}$, we have $f^{\prime}(2)=(2)^2(2(2)+3) e^{2(2)} \approx 1528 \gt 0$ and so the graph is increasing at $x=2$.
f.  Since the domain of $f(x)$ is all $x \in \mathbb{R}$, $x=4$ is in the domain of $f(x)$.
g.  Since $e^{2 x}$ and $x^3$ are continuous for all $x \in \mathbb{R}$, $f(x)$ is continuous throughout its domain $x \in \mathbb{R}$.

## Exercises

1.  <!-- -->

    a.  Let $f(x) =\dfrac{\tan(x)}{\sec(x)+1}$, $f'(x) = \dfrac{1}{\cos(x)+1}$.

        Which of the following four graphs is the graph of $y=f(x)$? Explain.

        <!-- -->

        i.  ![asymptotes at x=-Pi/2, 3Pi/2, decreasing over all intervals](../../../assets/cemc/calculus-and-vectors/d50c6ffe-exercise1a-i.png)
        ii. ![asymptotes at x=-Pi, Pi, decreasing over all intervals](../../../assets/cemc/calculus-and-vectors/f5177c23-exercise1a-ii.png)
        iii. ![asymptotes at x=-Pi, Pi, increasing over all intervals](../../../assets/cemc/calculus-and-vectors/039b5f7d-exercise1a-iii.png)
        iv. ![asymptotes at x=-2Pi,0,2Pi, increasing over all intervals](../../../assets/cemc/calculus-and-vectors/4df2c9d2-exercise1a-iv.png)

    b.  Let $f(x)= (x^{2}-3)e^{x}$, $f'(x) = (x^{2}+2x-3)e^{x}$.

        Which of the following four graphs is the graph of $y=f(x)$? Explain.

        <!-- -->

        i.  ![decreasing until x = 1, increasing until x goes to infinity](../../../assets/cemc/calculus-and-vectors/c1d4a1bd-exercise1b-i.png)
        ii. ![decreasing until x = 1, increasing until x goes to infinity](../../../assets/cemc/calculus-and-vectors/9c3896ac-exercise1b-ii.png)
        iii. ![decreasing until x = 1, increasing until x goes to infinity](../../../assets/cemc/calculus-and-vectors/cc9f4f4e-exercise1b-iii.png)
        iv. ![decreasing until x = 1, increasing until x goes to infinity](../../../assets/cemc/calculus-and-vectors/f2cdf298-exercise1b-iv.png)

2.  Find all critical points of the function $f(x) = \dfrac{e^{x}}{x^{3}}$.

3.  Find all points of inflection of the function $f(x) = x^{2}e^{-x}$.

4.  Show that the graph of $y=x \ln(x)$ has one local minimum, no local maximum and no points of inflection.

5.  Find any horizontal asymptotes of the given curve.

    <!-- -->

    a.  $y = \dfrac{\ln(x)+1}{e^{2x}}$
    b.  $y = \dfrac{e^{x}}{5e^{x} - 1}$
    c.  $y = \dfrac{2^{x}}{\log_{2}(x^2)}$
    d.  $y = x\tan\left(\frac{1}{x}\right)$

6.  Let $f(x) = \dfrac{(x+3)^{3}}{e^{x}}$, then $f'(x) =-\dfrac{x^{3}+6x^{2}+9x}{e^{x}}$ and $f''(x) =\dfrac{x^{3} + 3x^{2}-3x-9}{e^{x}}$.

    <!-- -->

    a.  Find the domain of $f(x)$.

    b.  Find the coordinates of the $x$- and $y$-intercepts or explain why they do not exist.

    c.  Determine the equations of any horizontal asymptotes of $f(x)$. Determine whether $f$ approaches each asymptote from above or below.

    d.  Determine the equations of any vertical asymptotes of $f(x)$ and the behaviour of $f(x)$ as it approaches each asymptote.

    e.  The function $f(x)$ has critical points at $x = 0$ and $x=-3$. Explain.

    f.  Fill in the sign for $f'(x)$ on the indicated intervals and determine the intervals of increase and decrease.

        |   | $x \lt -3$ | $-3 \lt x \lt 0$ | $x \gt 0$ |
        | --- | --- | --- | --- |
        | Sign of $f^{\prime} (x)$ |   |   |   |
        | $f(x)$ increasing/decreasing |   |   |   |

    g.  Determine the location of any local minimum and/or maximum values.

    h.  Fill in the sign for $f''(x)$ on the indicated intervals and determine the intervals of concavity.

        |   | $x \lt -3$ | $-3 \lt x \lt -\sqrt{3}$ | $-\sqrt{3}\lt x \lt \sqrt{3}$ | $x \gt \sqrt{3}$ |
        | --- | --- | --- | --- | --- |
        | Sign of $f^{\prime\prime} (x)$ |   |   |   |   |
        | $f(x)$ concave up/down |   |   |   |   |

    i.  Determine the location of any inflection points of $f(x)$.

7.  Let $f(x) =e^{-x}(x^{2}+4x+4)$.

    <!-- -->

    a.  Find the domain of $f(x)$.
    b.  Find the coordinates of the $x$- and $y$-intercepts or explain why they do not exist.
    c.  Determine the equations of any horizontal asymptotes of $f(x)$. Determine whether $f(x)$ approaches each asymptote from above or below.
    d.  Determine the equations of any vertical asymptotes of $f(x)$ and the behaviour of $f(x)$ as it approaches each asymptote.
    e.  Find any critical points of $f(x)$ and determine the intervals of increase and decrease.
    f.  Determine the intervals of concavity and locate any points of inflection of $f(x)$.
    g.  Sketch the graph of $y = f(x)$ using the above information.

8.  Sketch the graph of $y = \dfrac{\sin(x)}{2+\cos(x)}$.

9.  Sketch the graph of $f(x) = \dfrac{\ln(x)}{x-1}$.

??? success "Answers"

    1.  <!-- -->

        a.  $\text{iii}$
        b.  $\text{ii}$

    2.  $\left(3, \frac{e^3}{27} \right)$; $f'(x)$ is undefined at $x = 0$, but since $x = 0$ is not in the domain of $f(x)$, there is no critical point with an $x$-coordinate of $0$.

    3.  The points of inflection occur at $x=2 - \sqrt{2}$ and $x = 2+\sqrt{2}$.

    4.  Proof; see solution.

    5.  <!-- -->

        a.  $y = 0$ (as $x \rightarrow \infty$)
        b.  $y = \frac{1}{5}$ (as $x \rightarrow \infty$) and $y =0$ (as $x \rightarrow -\infty$)
        c.  $y = 0$ (as $x \rightarrow -\infty$)
        d.  $y = 1$ (as $x \rightarrow \infty$ and $x \rightarrow \infty$)

    6.  <!-- -->

        a.  $x \in \mathbb{R}$.

        b.  $y$-intercept is $27$, $x$-intercept is $-3$

        c.  Approaches $y = 0$ from above as $x \to \infty$

        d.  No vertical asymptote.

        e.  See solutions.

        f.  &nbsp;

            |   | $x \lt -3$ | $-3 \lt x \lt 0$ | $x \gt 0$ |
            | --- | --- | --- | --- |
            | Sign of $f^{\prime} (x)$ | positive | positive | negative |
            | $f(x)$ increasing/decreasing | increasing | increasing | decreasing |

        g.  Local maximum at $x=0$

        h.  &nbsp;

            |   | $x \lt -3$ | $-3 \lt x \lt -\sqrt{3}$ | $-\sqrt{3} \gt \sqrt{3}$ | $x \gt \sqrt{3}$ |
            | --- | --- | --- | --- | --- |
            | Sign of $f^{\prime\prime} (x)$ | negative | positive | negative | positive |
            | $f(x)$ concave up/down | concave down | concave up | concave down | concave up |

        i.  $x = \pm \sqrt{3}$

    7.  <!-- -->

        a.  $\mathbb{R}$
        b.  $y$-intercept is $4$; $x$-intercept is $-2$
        c.  $y = 0$, approaches from above
        d.  None
        e.  $x = -2,0$; increasing on $-2 \lt x \lt 0$ and decreasing on $x \lt -2$ and $x \gt 0$
        f.  $x = \pm \sqrt{2}$; concave upward on $x \lt -\sqrt{2}$ and $x \gt \sqrt{2}$, and concave downward on $-\sqrt{2} \lt x \lt \sqrt{2}$.
        g.  ![sketch of graph with features described in answer](../../../assets/cemc/calculus-and-vectors/358b0f5d-answer7g.png)

    8.  ![Sketch of curve as described in solution](../../../assets/cemc/calculus-and-vectors/83a13556-answer-solution8.png)

    9.  The graph is shown below.\
        ![Asymptotes at x=0, y=0, decreasing everywhere, concave up everywhere, defined for x 0, hole at (1,1)](../../../assets/cemc/calculus-and-vectors/6de96d73-answer9.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  The function $f(x) = \dfrac{e^{x}}{x^{3}}$ is defined for all $x \neq 0$. Differentiating, using the quotient rule, we find

        $$
        f^{\prime}(x) = \frac{x^{3} (e^{x}) - e^{x}(3x^{2})}{(x^{3})^{2}} =\frac{e^{x}x^{2}(x-3)}{x^{6}} = \frac{e^{x}(x-3)}{x^{4}}
        $$

        We note that $f'(x)$ is undefined at $x = 0$. Since $x = 0$ is not in the domain of $f(x)$, there is no critical point with $x$-coordinate $x = 0$. Thus the critical point of $f(x)$ occurs where $f'(x) = \dfrac{e^x(x - 3)}{x^4} = 0$, which is at $x = 3$.

        Since $f(3) = \frac{e^3}{27}$, the critical point of $f(x)$ is $\left( 3, \frac{e^3}{27} \right)$.

    3.  There is no solution provided for this question.

    4.  The domain of the function $y = x \ln(x)$ is $x \gt 0$. By the product rule,

        $$
        \begin{align*} \frac{dy}{dx} &= x\frac{d}{dx}\Big(\ln(x)\Big) + \ln(x)\frac{d}{dx}\Big(x\Big) \\ &= x \left(\frac{1}{x}\right) + \ln(x)(1) \\ &= 1 + \ln(x) \end{align*}
        $$

        and so the derivative is defined for all $x \gt 0$. Therefore, the critical points of $y=f(x)$ occur when $f^{\prime}(x)=0$. This happens when $\ln(x) = -1$ or when $x = \frac{1}{e}$. Since $\frac{dy}{dx} \lt 0$ when $0 \lt x \lt \frac{1}{e}$ and $\frac{dy}{dx} \gt 0$ when $x \gt \frac{1}{e}$, a local minimum occurs at $x = \frac{1}{e}$. This is the only local extreme of the function.

        To locate any points of inflection, we first find the second derivative:

        $$
        \frac{d^{2}y}{dx^{2}} = \frac{d}{dx}\Big(1 + \ln(x)\Big) = \frac{1}{x}
        $$

        Since $\frac{d^{2}y}{dx^{2}} \gt 0$ for all $x \gt 0$ (the domain of $y = f(x)$) there cannot be any points of inflection.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  As $e^{x} \neq 0$ for all $x$, the domain is $x \in \mathbb{R}$.

        b.  Since $f(0) = \frac{(0+3)^{3}}{e^{0}} = 27$, the $y$-intercept is $27$. We have $f(x)=0$ if and only if $(x+3)^{3} = 0$ or $x = -3$. Therefore, the $x$-intercept is $-3$.

        c.  By l'Hospital's rule,

            $$
            \displaystyle \lim_{x \rightarrow \infty} \frac{(x+3)^{3}}{e^{x}} = \lim_{x\rightarrow \infty} \frac{3(x+3)^{2}}{e^{x}} = \lim_{x \rightarrow \infty} \frac{6(x+3)}{e^{x}} = \lim_{x\rightarrow \infty} \frac{6}{e^{x}} = 0
            $$

            and so $f(x)$ has horizontal asymptote $y=0$. Since $f(x) \gt 0$ on $x \gt 0$, $f(x)$ approaches this asymptote from above.

            Since

            $$
            \lim_{x\rightarrow -\infty} \frac{(x+3)^{3}}{e^{x}} \rightarrow \frac{-\infty}{0^{+}} \rightarrow -\infty
            $$

            there is no asymptote as $x \rightarrow -\infty$.

        d.  Since $(x+3)^{3}$ and $e^{x}$ are continuous for all $x$ in $\mathbb{R}$ and $e^{x} \neq 0$, the function $f(x)$ is continuous over $\mathbb{R}$. Therefore, the function has no discontinuities and hence no vertical asymptotes.

        e.  From the given formula, we see that $f^{\prime} (x)$ is defined for all $x \in \mathbb{R}$ and so any critical points of $f(x)$ must occur when $f^{\prime}(x)=0$. This occurs when the numerator of $f^{\prime}(x)$ is equal to zero:

            $$
            x^{3} + 6x^{2} + 9x = x(x+3)^{2} = 0 \Rightarrow x = -3,0
            $$

        f.  &nbsp;

            |   | $x \lt -3$ | $-3 \lt x \lt 0$ | $x \gt 0$ |
            | --- | --- | --- | --- |
            | Sign of $f^{\prime} (x)$ | positive | positive | negative |
            | $f(x)$ increasing/decreasing | increasing | increasing | decreasing |

        g.  Since $f(x)$ is increasing to the left of $x=0$ and decreasing to the right of $x=0$, there is a local maximum at $x=0$. There is no local extreme at the critical point $x=-3$.

        h.  &nbsp;

            |   | $x \lt -3$ | $-3 \lt x \lt -\sqrt{3}$ | $-\sqrt{3} \lt x\lt \sqrt{3}$ | $x \gt \sqrt{3}$ |
            | --- | --- | --- | --- | --- |
            | Sign of $f^{\prime\prime} (x)$ | negative | positive | negative | positive |
            | $f(x)$ concave up/down | concave down | concave up | concave down | concave up |

        i.  Since the concavity changes at $x=-3$, $x = -\sqrt{3}$, and $x = \sqrt{3}$, $f(x)$ has points of inflection at each of these three points.

    7.  There is no solution provided for this question.

    8.  Let $f(x) =\dfrac{\sin(x)}{2+\cos(x)}$. The function has period $2\pi$ and so we will sketch the function over the interval $[0, 2\pi]$. We will follow the algorithm for curve sketching:

        <!-- -->

        -   Since $-1 \leq \cos(x) \leq 1$ we have $1 \leq 2 + \cos(x) \leq 3$ for all $x$ and so $f(x)$ is defined for all $x \in \mathbb{R}$.

        -   Since $f(0) = \frac{\sin(0)}{2 + \cos(0)} = 0$ the $y$-intercept is $0$.

        -   Since $\sin(x)$ and $2+\cos(x)$ are continuous over $\mathbb{R}$ and $2+\cos(x) \neq 0$, the function $f(x)$ has no discontinuities.

        -   We have $f(x)=0$ when $\sin(x)=0$ and so the $x$-intercepts (over $[0,2\pi]$) are $x = 0, \pi, 2\pi$.

        -   The function has no horizontal asymptotes as it is $2\pi$-periodic.

        -   To find the critical points we first find $f^{\prime}(x)$ using the quotient rule (or the product rule):

            $$
            \begin{align*} f^{\prime}(x) & = \frac{\Big(2+\cos(x)\Big)\Big(\cos(x)\Big) - \sin(x)\Big(-\sin(x)\Big)}{\Big(2 + \cos(x)\Big)^{2}} \\ & = \frac{\cos^{2}(x) + 2 \cos(x) + \sin^{2}(x)}{\Big(2 + \cos(x)\Big)^{2}} \\ & = \frac{2 \cos(x) + 1}{(2 + \cos(x))^{2}} \qquad \text{since } \sin^{2}(x) + \cos^{2}(x) = 1 \end{align*}
            $$

            Again, since $2 + \cos(x) \neq 0$, $f^{\prime}(x)$ is defined for all $x \in \mathbb{R}$ and $f^{\prime}(x) = 0$ if and only if $2 \cos(x)+1 =0$ or $\cos(x) = - \frac{1}{2}$. Over the interval $[0,2\pi]$ this occurs when $x = \frac{2\pi}{3}$ and $x = \frac{4\pi}{3}$. Therefore, $f(x)$ has two critical points.

        -   By determining the sign of the first derivative on each interval defined by the critical points, we find the intervals of increase and decrease:

            |   | $0 \leq x \leq \frac{2\pi}{3}$ | $\frac{2\pi}{3} \lt x \lt \frac{4\pi}{3}$ | $\frac{4\pi}{3} \lt x \leq 2\pi$ |
            | --- | --- | --- | --- |
            | $2\cos{(x)} + 1$ | positive | negative | positive |
            | $f^{\prime} (x)$ | positive | negative | positive |
            | $f(x)$ increasing/decreasing | increasing | decreasing | increasing |

            We conclude that there is a local maximum at $x = \frac{2\pi}{3}$ and a local minimum at $x = \frac{4\pi}{3}$. The corresponding extremes are

            $$
            \begin{align*} f\left(\frac{2\pi}{3} \right) & =\frac{\sin\left( \frac{2\pi}{3} \right)}{2 + \cos\left( \frac{2\pi}{3} \right)} = \frac{\left( \frac{\sqrt{3}}{2} \right)}{2 + \left( - \frac{1}{2} \right)} = \frac{\sqrt{3}}{3}\\ f\left(\frac{4\pi}{3} \right) & =\frac{\sin\left( \frac{4\pi}{3} \right)}{2 + \cos\left( \frac{4\pi}{3} \right)} = \frac{\left( -\frac{\sqrt{3}}{2} \right)}{2 + \left( - \frac{1}{2} \right)} = -\frac{\sqrt{3}}{3}\\ \end{align*}
            $$

        -   To find any changes in concavity, we need to find where $f^{\prime\prime} (x)$ is undefined or zero. Differentiating using the quotient rule gives:

            $$
            \begin{align*} f^{\prime\prime} (x) & = \frac{\Big(2+\cos(x)\Big)^{2} \Big(-2\sin(x)\Big) - \Big(2\cos(x) + 1\Big) (2) \Big(2 + \cos(x)\Big) \Big(-\sin(x)\Big)}{\Big(2 + \cos(x)\Big)^{4}} \\ & = \frac{-2\Big(2+\cos(x)\Big)^{2} \sin(x) +2 \Big(2\cos(x) + 1\Big) \Big(2 + \cos(x)\Big) \sin(x)}{\Big(2 + \cos(x)\Big)^{4}} \\ & = \frac{2 \sin(x)\Big[ \Big(2\cos(x)+1)(2 + \cos(x)\Big)- \Big(2+\cos(x)\Big)^{2}\Big]}{\Big(2 + \cos(x)\Big)^{4}} \\ & = \frac{2 \sin(x)\Big[\Big(2\cos^{2}(x) + 5 \cos(x) + 2 \Big)-\Big(4 + 4 \cos(x) + \cos^{2}(x)\Big) \Big]}{\Big(2 + \cos(x)\Big)^{4}} \\ & = \frac{2 \sin(x)\Big[ \cos^{2}(x) +\cos(x) -2 \Big]}{\Big(2 + \cos(x)\Big)^{4}} \\ & = \frac{2 \sin(x)\Big[\Big(\cos(x)-1\Big)\Big(\cos(x)+2\Big)\Big]}{\Big(2 + \cos(x)\Big)^{4}} \\ & = \frac{2 \sin(x)\Big(\cos(x)-1\Big)}{\Big(2 + \cos(x)\Big)^{3}} \\ \end{align*}
            $$

            Since $2 + \cos(x) \neq 0$, $f^{\prime\prime} (x)$ is defined for all $x$. We have $f^{\prime\prime} (x) = 0$ when $\sin(x)=0$ or $\cos(x)=1$. Over the interval $[0,2\pi]$ this occurs when $x = 0, \pi, 2\pi$.

        -   By determining the sign of the second derivative on each interval defined by the points found above, we find the intervals of concavity:

            |   | $0 \lt x \lt \pi$ | $-3\pi \lt x \lt 2\pi$ |
            | --- | --- | --- |
            | $\sin{(x)}$ | positive | negative |
            | $\cos{(x)} - 1$ | negative | negative |
            | Sign of $f^{\prime\prime} (x)$ | negative | positive |
            | $f(x)$ concave up/down | concave down | concave up |

            We conclude that there is a point of inflection at $x= \pi$. In fact, there will be a point of inflection at every point of the form $k \pi$ for any integer $k$.

            Therefore, the points of inflection are $(k \pi, 0)$.

        -   Using all of the information gathered, we make the following sketch of $y = f(x)$ over $[0,2\pi]$:

            ![Sketch of curve as described in earlier parts, on interval 0 to 2pi](../../../assets/cemc/calculus-and-vectors/f3efd4ba-solution8-interval.png)

            This pattern repeats over all intervals of length $2\pi$ and so we get the following final sketch:

            ![Sketch of curve as described in earlier parts](../../../assets/cemc/calculus-and-vectors/83a13556-answer-solution8.png)

    9.  There is no solution provided for this question.
