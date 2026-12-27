---
title: "Analyzing and Comparing Rational Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/34/assignments/81"
course: "Advanced Functions and Pre-Calculus"
---

# Analyzing and Comparing Rational Functions

## Lesson Part 1

### In This Module

The graphs of rational functions can take many shapes and become more complex in nature as the degree of the polynomial in the numerator and/or denominator increases. In this module, we will study the following areas related to rational functions:

<!-- -->

-   We will study and compare a variety of rational functions involving linear and/or quadratic expressions in the numerator and denominator.
-   We will identify distinguishing features that will allow us to predict the behaviour of the function and recognize its graph.
-   We will apply our knowledge of asymptotes (vertical, horizontal, and oblique), points of discontinuity, $x$- and $y$-intercepts, positive and negative intervals, and consider the symmetry of the function.

You may wish to take time now to explore the behaviour of rational functions involving quadratic numerators and/or denominators using the Maple worksheet before we discuss particular examples involving these functions.

## Investigation

See Investigation in the side navigation.

### Examples

#### Example 1

Match the equation of each rational function, i-iv, with the most appropriate graph, A-D. Provide reasons for your choice by identifying key features of the graph.

<!-- -->

i.  $f(x)=\dfrac{x}{x^2-4}$
ii. $g(x)=\dfrac{x-2}{x^2-4}$
iii. $h(x)=\dfrac{x^2}{x^2-4}$
iv. $k(x)=\dfrac{x^2+4}{x+2}$

<!-- -->

i.  A\. ![Graph A: A decreasing function with asymptotes x=-2 and y=0, and undefined at x=2.](../../../assets/cemc/advanced-functions-and-pre-calculus/e280e9b4-analyzingrationalfunctionsex1a_1.png)
ii. B\. ![Graph B: A function with asymptotes x=-2 and y=x-2, y-intercept at 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/23c8fb5f-analyzingrationalfunctionsex1b_1.png)
iii. C\. ![Graph C: Graph of a decreasing function with asymptotes x=-2, x=2, and y=0 and intercept (0,0).](../../../assets/cemc/advanced-functions-and-pre-calculus/9bec7dca-analyzingrationalfunctionsex1c_1.png)
iv. D\. ![Graph D: Graph of a function with asymptotes x=-2, x=2, y=1, and intercept (0,0).](../../../assets/cemc/advanced-functions-and-pre-calculus/f1cdbfe7-analyzingrationalfunctionsex1d_1.png)

??? success "Solution"

    <!-- -->

    i.  We begin with the function

        $$
        f(x)=\dfrac{x}{x^2-4}=\dfrac{x}{(x-2)(x+2)}
        $$

        <!-- -->

        -   Since the denominator, $x^2-4$, equals $0$ when $x=\pm 2$, the domain is the set of all real numbers such that $x\neq \pm 2$.

            Domain: $\{x \mid x \neq \pm 2,\ x \in \mathbb{R}\}$

        -   There are vertical asymptotes at both $x=2$ and $x=-2$ since substituting these two values into the function produce a denominator of $0$ and the numerator that is not $0$:

            $$
            f(-2)=\dfrac{-2}{0},\ f(2)=\dfrac{2}{0}
            $$

        -   The horizontal asymptote of the function is $y=0$ since the degree of the denominator is greater than the degree of the numerator and, therefore,

            $\dfrac{x}{x^2-4}\rightarrow 0$ as $x\rightarrow \pm\infty$

        -   The $x$-intercept and $y$-intercept of the function is $(0, 0)$ since

            $\dfrac{x}{x^2-4}= 0$ when $x=0$

        -   This function has odd symmetry since

            $$
            f(-x)=\dfrac{-x}{(-x)^2-4}=-\dfrac{x}{x^2-4}=-f(x)
            $$

        Therefore, the graph of $f(x)$ must be C.

    ii. The second function is given by

        $$
        g(x) = \dfrac{x - 2}{x^2 - 4}
        $$

        <!-- -->

        -   Since both $f(x)$ and $g(x)$ have the same denominator, $x^2-4$, $g(x)$ has the same domain as $f(x)$.

            Domain: $\{x \mid x \neq \pm 2,\ x \in \mathbb{R}\}$

        -   This function has a vertical asymptote at $x = -2$ since

            $$
            g(-2)=\dfrac{-4}{0}
            $$

            However, a hole occurs at $x = 2$. When $x=2$ is substituted into $g(x)$, we in fact get $g(2)=\dfrac{0}{0}$. Therefore, $g(x)$ can be simplified by removing the factor $x-2$ from the numerator and the denominator:

            $$
            \begin{align*} g(x) &= \dfrac{x - 2}{x^2 - 4} \\ &= \dfrac{x - 2}{(x-2)(x+2)} \\ &= \dfrac{1}{x + 2},\ x \neq \pm 2 \end{align*}
            $$

        -   The horizontal asymptote is $y=0$ since the degree of the denominator is greater than the degree of the numerator.

        -   There are no $x$-intercepts since $x\neq 2$: the numerator is $0$ when $x-2=0$, but $x\neq 2$.

        -   This function is neither even nor odd since

            $g(-x)=\dfrac{-x-2}{(-x)^2-4}=\dfrac{-x-2}{x^2-4}\neq g(x)$ or $-g(x)$

        Therefore, the graph of $g(x)$ must be A.

    iii. The third function is given by

        $$
        h(x) = \dfrac{x^2}{x^2 - 4} = \dfrac{x^2}{(x-2)(x+2)}
        $$

        <!-- -->

        -   It has the same domain as $f(x)$ and $g(x)$.

            Domain: $\{x\mid x \neq \pm 2,\ x \in \mathbb{R}\}$

        -   Vertical asymptotes occur at $x = 2$ and $x = -2$ since substituting these values into $h(x)$ produces a denominator of $0$, but a numerator that is not $0$:

            $$
            h(-2)=\dfrac{4}{0},\ h(2)=\dfrac{4}{0}
            $$

        -   The horizontal asymptote of $h(x)$ is $y=1$ since both the numerator and denominator are quadratic. That is, $y\rightarrow\dfrac{x^2}{x^2}$ as $x\rightarrow \pm\infty$, so $y\rightarrow 1$ as $x\rightarrow \pm\infty$.

        -   The $x$- and $y$-intercept is at $(0,0)$.

        -   $h(x)$ has even symmetry since $h(-x)=h(x)$:

            $$
            h(-x)=\dfrac{(-x)^2}{(-x)^2-4}=\dfrac{x^2}{x^2-4}=h(x)
            $$

        Therefore, the graph of $h(x)$ must be D.

    iv. We will support the fact that the graph of $k(x) = \dfrac{x^2 + 4}{x + 2}$ is B.

        <!-- -->

        -   The domain is $\{x\mid x \neq -2,\ x \in \mathbb{R}\}$ since $x=-2$ produces a $0$ in the denominator.

        -   The vertical asymptote is $x = -2$ since $k(-2)=\dfrac{8}{0}$, an undefined value.

        -   This function has no horizontal asymptote. The degree of the numerator is, however, $1$ greater than the degree of the denominator. So, an oblique asymptote exists. To find the oblique, we will divide the denominator into the numerator using synthetic division:

            |   |   |   |   |
            | --- | --- | --- | --- |
            | $-2$ | $1$ | $0$ | $4$ |
            |   |   | $-2$ | $4$ |
            |   | $1$ | $-2$ | $8$ |

            We now express the equation in the form of the quotient plus the remainder over the divisor:

            $$
            k(x) = x - 2 + \dfrac{8}{x + 2}
            $$

            We can argue here that as $x \rightarrow \pm \infty,\ y \rightarrow x - 2$, since $\dfrac{8}{x + 2} \rightarrow 0$. Therefore, the oblique asymptote is $y = x - 2$.

        -   $k(x)$ has no $x$-intercept since $x^2+4\neq 0$.

        -   Finally, $k(x)$ has neither even nor odd symmetry since

            $k(-x)=\dfrac{(-x)^2+4}{-x+2}=\dfrac{x^2+4}{-x+2}\neq k(x)$ or $-k(x)$

        Therefore, the graph of $k(x)$ must be B.

## Lesson Part 2

### Examples

#### Example 2

Compare the behaviour of the three functions defined by

<!-- -->

1.  $f(x) = \dfrac{8}{x^2 + 4}$
2.  $g(x) = \dfrac{8x}{x^2 + 4}$
3.  $h(x) = \dfrac{8x^2}{x^2 + 4}$

Notice that the equation of each of these functions is fairly similar. The denominators are all the same. The numerators increase by degree, going from $8$ to $8x$ to $8x^2$. Let us see how these functions, in fact, behave. Based on your analysis, predict the shape of each graph. Use technology to verify your prediction.

??? success "Solution"

    Let's discuss the similarities and differences of these three functions.

    <!-- -->

    -   Domain:

        Since the denominator of all three functions is $x^2+4$, which does not equal $0$ for any real number $x$, the domain of each function is the set of all real numbers, $\{ x \mid x \in\mathbb{R}\}$.

    -   Vertical asymptotes or points of discontinuity:

        There are no vertical asymptotes or points of discontinuity for any of these functions.

    -   Horizontal asymptotes and approach from above as $x\rightarrow\pm\infty$:

        The functions $f(x)$ and $g(x)$ will have a horizontal asymptote of $y=0$. The degree of the denominator is greater than the degree of the numerator for both. So the value of the denominator will increase in size faster than the numerator as $x\rightarrow\pm\infty$. Therefore, $f(x),\ g(x)\rightarrow 0$ as $x\rightarrow\pm\infty$. But, $f(x) \gt 0$ for all $x\in\mathbb{R}$. So the graph will approach the horizontal asymptote, the $x$-axis, from above as $x\rightarrow\pm\infty$. Now let's consider $g(x)$. We know that $g(x) \lt 0$ when $x \lt 0$ and $g(x) \gt 0$ when $x \gt 0$. So this function will approach the $x$-axis from below as $x\rightarrow -\infty$ and from above as $x\rightarrow \infty$.

        The function $h(x)$ will have a horizontal asymptote of $y=8$. Both the numerator and denominator are polynomials of degree $2$. Therefore, $h(x)\rightarrow \dfrac{8x^2}{x^2}=8$ as $x\rightarrow \pm\infty$, argued by the fact that the $+4$ in the denominator becomes insignificant as $x$ becomes a large negative or positive value. We should also note that the denominator will always be slightly greater than $x^2$ because of the $+4$. So, $h(x) \lt 8$. The graph of $h(x)$ will approach $y=8$ from below as $x\rightarrow \pm\infty$. Also, $h(x) \gt 0$ for all values of $x\in\mathbb{R}$ except $x=0$, where it touches the $x$-axis.

    -   $x$- and $y$-intercepts:

        The function $f(x)$ has no $x$-intercept — the numerator will never equal $0$ — and a $y$-intercept of $(0,\ 2)$. $g(x)$ and $h(x)$ intersect the $x$ and $y$ axes at the origin.

    -   Positive/Negative intervals: $f(x)\gt 0$ for all $x\in\mathbb{R}$; $g(x)\lt 0$ when $x\lt 0$, $g(x)\gt 0$ when $x\gt 0$; and $h(x)\gt 0$ for all $x\in\mathbb{R},\ x\neq 0$.

    -   Symmetry:

        The functions $f(x)$ and $h(x)$ are even functions since $f(-x)=f(x)$ and $h(-x)=h(x)$. The graphs are symmetrical about the $y$-axis. The function $g(x)$ is an odd function since $g(-x)=-g(x)$, and therefore, symmetrical above the origin. Knowing the type of symmetry will be helpful in completing the graph.

    The table below summarizes the similarities and differences that we discussed.

    |   | $f(x)=\dfrac{8}{x^2+4}$ | $g(x)=\dfrac{8x}{x^2+4}$ | $h(x)=\dfrac{8x^2}{x^2+4}$ |
    | --- | --- | --- | --- |
    | Domain | $\{x \mid x\in\mathbb{R}\}$ | $\{x\mid x\in\mathbb{R}\}$ | $\{x\mid x\in\mathbb{R}\}$ |
    | Vertical Asymptote or Point of Discontinuity | None | None | None |
    | Horizontal Asymptote | $y=0$; approaches from above as $x\rightarrow\pm\infty$ | $y=0$; approaches from below as $x\rightarrow -\infty$ and from above as $x\rightarrow\infty$ | $y=8$; approaches from below as $x\rightarrow\pm\infty$ |
    | Positive/Negative Intervals | $f(x)\gt 0$ for all $x\in\mathbb{R}$ | $g(x)\lt 0$ when $x\lt 0$, $g(x)\gt 0$ when $x\gt 0$ | $h(x)\gt 0$ for all $x\in\mathbb{R},\ x\neq 0$ |
    | $x$-intercepts | None | $(0,0)$ | $(0,0)$ |
    | $y$-intercepts | $(0,2)$ | $(0,0)$ | $(0,0)$ |
    | Symmetry | $f(-x)=f(x)$ (even function) | $g(-x)=-g(x)$ (odd function) | $h(-x)=h(x)$ (even function) |

    Now that we have discussed the similarities and differences of each of these functions, let's look at each function individually and try to predict its graph.

    We first consider the function $f(x)=\dfrac{8}{x^2+4}$.

    |   | $f(x)=\dfrac{8}{x^2+4}$ |
    | --- | --- |
    | Domain | $\{x \mid x \in \mathbb{R}\}$ |
    | Vertical Asymptote or Point of Discontinuity | None |
    | Horizontal Asymptote | $y = 0$; approaches from above as $x \rightarrow \pm \infty$ |
    | Positive/Negative Intervals | $f(x) \gt 0$ for all $x \in \mathbb{R}$ |
    | $x$-intercepts | None |
    | $y$-intercepts | $(0, 2)$ |
    | Symmetry | $f(-x) = f(x)$ (even function) |

    To determine the graph of $f(x)$, we know that the graph is above the $x$-axis for all values of $x$.

    We also know that the curve will approach $y=0$, the $x$-axis, from above as $x\rightarrow \pm\infty$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/368f20c0-analyzingrationalfunctionsex2a_3.png)

    $f(x)$ has no $x$-intercepts and a $y$-intercept of $(0,\ 2)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e5956b20-analyzingrationalfunctionsex2a_4.png)

    We also know that $f(x)$ is an even function, symmetric about the $y$-axis. If we find three points on the right side of $x=0$, we then know the corresponding points that exist on the left side of $x=0$:

    | Points on the right side of $x=0$ | Points on the left side of $x=0$ |
    | --- | --- |
    | $(1, \frac{8}{5})$ | $(-1, \frac{8}{5})$ |
    | $(2, 1)$ | $(-2, 1)$ |
    | $(3, \frac{8}{13})$ | $(-3, \frac{8}{13})$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/94659a13-analyzingrationalfunctionsex2a_6.png)

    Using these points, we can create a fairly accurate sketch of this function $f(x)=\dfrac{8}{x^2+4}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/69d49e96-analyzingrationalfunctionsex2a_7.png)

    Next, we consider the function $g(x)=\dfrac{8x}{x^2+4}$.

    |   | $g(x)=\dfrac{8x}{x^2+4}$ |
    | --- | --- |
    | Domain | $\{x \mid x \in \mathbb{R}\}$ |
    | Vertical Asymptote or Point of Discontinuity | None |
    | Horizontal Asymptote | $y = 0$; approaches from below as $x \rightarrow -\infty$, above as $x \rightarrow \infty$ |
    | Positive/Negative Intervals | $g(x) \gt 0$ when $x \gt 0$, $g(x) \lt 0$ when $x \lt 0$ |
    | $x$-intercepts | $(0, 0)$ |
    | $y$-intercepts | $(0, 0)$ |
    | Symmetry | $g(-x) = -g(x)$ (odd function) |

    We know that $g(x)$ is above the $x$-axis when $x \gt 0$ and below the $x$-axis when $x \lt 0$.

    It passes through the origin, $(0,\ 0)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/4cdf8e45-analyzingrationalfunctionsex2b_3.png)

    We also know that the curve will approach the $x$-axis, that is $y=0$, as $x \rightarrow \pm \infty$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/497a102e-analyzingrationalfunctionsex2b_4.png)

    We know that $g(x)$ is an odd function, symmetrical about the origin. We will find four points to the right of $x=0$: $(1, \frac{8}{5})$, $(2, 2)$, $(3, \frac{24}{13})$, and $(4, \frac{8}{5})$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e590962c-analyzingrationalfunctionsex2b_5.png)

    Knowing these four points, we also know four points to the left of $x=0$:

    | Points on the right side of $x=0$ | Points on the left side of $x=0$ |
    | --- | --- |
    | $(1, \frac{8}{5})$ | $(-1, -\frac{8}{5})$ |
    | $(2, 2)$ | $(-2, -2)$ |
    | $(3, \frac{24}{13})$ | $(-3, -\frac{24}{13})$ |
    | $(4, \frac{8}{5})$ | $(-4, -\frac{8}{5})$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/4cfaf569-analyzingrationalfunctionsex2b_6.png)

    Using these points, we can create a fairly accurate sketch of $g(x)=\dfrac{8x}{x^2+4}$. Finding additional points on $g(x)$ will help us predict where the turning points occur on the graph of this function.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/2b96cc12-analyzingrationalfunctionsex2b_7.png)

    Next, we consider the function $h(x)=\dfrac{8x^2}{x^2+4}$.

    |   | $h(x)=\dfrac{8x^2}{x^2+4}$ |
    | --- | --- |
    | Domain | $\{x \mid x \in \mathbb{R}\}$ |
    | Vertical Asymptote or Point of Discontinuity | None |
    | Horizontal Asymptote | $y = 8$; approaches from below as $x \rightarrow \pm \infty$ |
    | Positive/Negative Intervals | $h(x) \gt 0$ for all $x \in \mathbb{R},\ x \neq 0$ |
    | $x$-intercepts | $(0, 0)$ |
    | $y$-intercepts | $(0, 0)$ |
    | Symmetry | $h(-x) = h(x)$ (even function) |

    Our last function, $h(x) \gt 0$ or above the $x$-axis for all values of $x\in\mathbb{R},\ x\neq 0$.

    It touches the $x$-axis at the origin, $(0,\ 0)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/c85e8516-analyzingrationalfunctionsex2c_2.png)

    We also know that it approaches the line $y=8$ from below as $x\rightarrow\pm\infty$. Therefore, the curve of this function is between the $x$-axis and the line $y=8$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/57616de3-analyzingrationalfunctionsex2c_3.png)

    $h(x)$ is an even function and so symmetrical about the $y$-axis. Using three points to the right of $x=0$, we have three additional points to the left of $x=0$.

    | Points on the right side of $x=0$ | Points on the left side of $x=0$ |
    | --- | --- |
    | $\left(1, \frac{8}{5}\right)$ | $\left(-1, \frac{8}{5}\right)$ |
    | $(2, 4)$ | $(-2, 4)$ |
    | $\left(3, \frac{72}{13}\right)$ | $\left(-3, \frac{72}{13}\right)$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/d9fd8ebf-analyzingrationalfunctionsex2c_5.png)

    Using these points, we can then create the sketch for $h(x)=\dfrac{8x^2}{x^2+4}$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/ce77eddf-analyzingrationalfunctionsex2c_6.png)

    Let us now make some observations comparing the equations and their graphs.

    ![Graph of f(x)=8/(x^2+4)](../../../assets/cemc/advanced-functions-and-pre-calculus/f10d375c-analyzingrationalfunctionsex2a.png)![Graph of g(x)=8x/(x^2+4)](../../../assets/cemc/advanced-functions-and-pre-calculus/5a0eaa55-analyzingrationalfunctionsex2b.png)![Graph of h(x)=8x^2/(x^2+4)](../../../assets/cemc/advanced-functions-and-pre-calculus/761f7813-analyzingrationalfunctionsex2c.png)

    The equations of these functions are very similar. However, their graphs are quite different. It is worth noting that we may not find the exact position of the local maximum or local minimum point on $y = g(x)$, or inflection points in the curves of the graphs, as this requires calculus. However, by finding additional points, we can create a fairly reasonable sketch. It is for this reason that analyzing and graphing rational functions consisting of higher degree polynomials is covered more fully in calculus.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

#### Example 3

In our last example, we are given that the rational function $y = \dfrac{g(x)}{h(x)}$ has a discontinuity at $x = -3$ where a vertical asymptote exists, an oblique asymptote of $y = 2x - 1$, and one of its two zeros at $x = -\dfrac{1}{2}$. Find the other zero and predict the shape of the graph. Use technology to verify your solution.

??? success "Solution"

    The first step in solving this problem is to find a valid equation of the function. The oblique asymptote, $y = 2x - 1$, is determined when the rational function is expressed in the form

    $$
    y = q(x) + \dfrac{r(x)}{h(x)}
    $$

    As $x \rightarrow \pm \infty,\ y \rightarrow q(x)$. The function $q(x)$ provides the equation for the oblique asymptote. Thus, $q(x) = 2x - 1$. Since the only vertical asymptote is at $x = -3$, then $h(-3) = 0$ and $x + 3$ is a factor of $h(x)$, the denominator of the rational function. Let $h(x) = x + 3$. Any multiple of this would also work. So far, we have

    $$
    y = 2x - 1 + \dfrac{r(x)}{x + 3}
    $$

    Using the fact that $x = -\dfrac{1}{2}$ is a zero of the function, we know $y = 0$ when $x = -\dfrac{1}{2}$. Substituting these values and simplifying the equation, we can then solve for $r$:

    $$
    \begin{align*}0 &= 2\left(-\dfrac{1}{2}\right) - 1 + \dfrac{r}{-\frac{1}{2} + 3} \\ &= -2 + \dfrac{r}{\left(\dfrac{5}{2}\right)} \\\dfrac{2r}{5} &= 2 \\ \therefore r &= 5 \end{align*}
    $$

    Therefore, the equation of the function is

    $$
    y = 2x - 1 + \dfrac{5}{x + 3}
    $$

    This equation can be simplified by finding a common denominator and adding the terms:

    $$
    y= \dfrac{(2x - 1)(x + 3) + 5}{x + 3}
    $$

    Here it is expressed as a quadratic polynomial over the linear polynomial $x+3$:

    $$
    y = \dfrac{2x^2 + 5x + 2}{x + 3}
    $$

    To find the other zeros of the function, set $y = 0$ and solve for $x$:

    $$
    0 = \dfrac{2x^2 + 5x + 2}{x + 3}
    $$

    A rational expression is equal to $0$ when it's numerator is equal to $0$. Therefore, by factoring the quadratic in the numerator, we can determine the zeros of the function:

    $$
    \begin{align*}0 &= \dfrac{(2x + 1)(x + 2)}{x + 3} \\\therefore 0 &= (2x + 1)(x + 2) \end{align*}
    $$

    Thus, $x = -\dfrac{1}{2}$ or $-2$, so the other zero is $x=-2$.

    To sketch the graph $y = \dfrac{2x^2 + 5x + 2}{x + 3}$, we use the information we have thus far and graph the following:

    We have a vertical asymptote at $x = -3$.

    We have an oblique asymptote of $y = 2x - 1$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/acf424f9-analyzingrationalfunctionsex3_3.png)

    $x$-intercepts at $-\dfrac{1}{2}$ and $-2$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/b0473550-analyzingrationalfunctionsex3_4.png)

    It is helpful to determine the behaviour of the function on the left and right side of the vertical asymptote. By substituting $x = -3.001$, we can obtain the behaviour of the function to the left of $x=-3$.

    $$
    \lim_{x \rightarrow -3^-}f(x) = -\infty
    $$

    By substituting $x=-2.999$ into $f(x$), we can obtain the behaviour on the right of $x=-3$.

    $$
    \lim_{x \rightarrow -3^+}f(x) = +\infty
    $$

    Here, the function approaches positive infinity to the right of the vertical asymptote.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/5691763d-analyzingrationalfunctionsex3_5.png)

    We can also determine if the function approaches the oblique asymptote from above or below by determining the value of the function and the value of the oblique asymptote when $x$ equals a large positive and negative value.

    In the table below, when $x =-1000$, the value of the function is slightly less than the value of the asymptotes. As $x \rightarrow -\infty$, the curve approaches the oblique asymptote, $y = 2x - 1$, from below.

    Also, at $x=1000$, the value of the function is slightly greater than the value of the oblique asymptote. As $x \rightarrow \infty$, the curve approaches the oblique asymptote, $y = 2x - 1$, from above.

    | $x$ | $y=\dfrac{x^2+5x+2}{x+3}$ | $y=2x-1$ |
    | --- | --- | --- |
    | $-1000$ | $-2001.005015$ | $-2001$ |
    | $1000$ | $1999.004985$ | $1999$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/8a2e75b2-analyzingrationalfunctionsex3_6.png)

    Since the $x$-intercepts both occur to the right of the vertical asymptote, we should identify a couple of points on the left side of $x=-3$. We can use additional points $(-4, -14)$ and $(-5, -13.5)$ to complete our graph.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/191d0713-analyzingrationalfunctionsex3_7.png)

    You may wish to return to the Maple worksheet now to explore further. See Investigation 1 in the side navigation. This time, construct the equation of the rational function with a purpose in mind. Generate functions with and without vertical asymptotes, some with horizontal and some with oblique asymptotes. Create even and odd rational functions. Notice the position of the branches of the curve with respect to the asymptotes. The more familiar you become with the various shapes of their graphs, the better understanding you will have of rational functions.

## Exercises

1.  By identifying asymptotes and intercepts, match the equation of each function to the most appropriate graph. Justify your choice.

    <!-- -->

    a.  $f(x) = \dfrac{1}{x^2+x-6}$
    b.  $g(x) = \dfrac{x}{x^2+x-6}$
    c.  $h(x) = \dfrac{x^2}{x^2+x-6}$

    i.![Vertical asymptote at x=-3, 2, horizontal asymptote at y=1, y-intercept at (0, -1/6)](../../../assets/cemc/advanced-functions-and-pre-calculus/f779bf10-exercise1c.png)

    ii.![Vertical asymptote at x=-3, 2, horizontal asymptote at y = 0](../../../assets/cemc/advanced-functions-and-pre-calculus/1205baa8-exercise1a.png)

    iii.![Vertical asymptote at x=-3, 2 horizontal asymptote at y = 1](../../../assets/cemc/advanced-functions-and-pre-calculus/f9b83ced-exercise1b.png)

2.  Complete the comparison table below. Use this information, along with additional points, to predict the shape of the graph of each function. Verify your prediction using technology.

    |   |   |   |
    | --- | --- | --- |
    | Function | $f(x) = \dfrac{x + 1}{x^2 + 2x - 3}$ | $g(x) = \dfrac{x - 1}{x^2 + 2x - 3}$ |
    | Domain |   |   |
    | Vertical Asymptote(s) and/or Points of Discontinuity |   |   |
    | Horizontal Asymptote(s) |   |   |
    | $x$-intercepts |   |   |
    | $y$-intercepts |   |   |
    | Symmetry (Even/Odd) |   |   |

3.  Given $f(x) = \dfrac{x^2-x-2}{x^2-x-12}$

    <!-- -->

    a.  Identify all asymptotes, points of discontinuity and intercepts.
    b.  Discuss the behaviour of the graph of the function near its asymptotes.
    c.  Based on your findings from part a) and b), along with additional points, sketch a graph of the function.
    d.  Verify your graph using graphing technology.

4.  Complete the comparison table below. Use this information, along with additional points, to predict the shape of the graph of each function. Verify your prediction using technology.

    |   |   |   |
    | --- | --- | --- |
    | Function | $A(x) = \dfrac{x^2 + 4}{x^2 - 4}$ | $B(x) = \dfrac{x^2 - 4}{x^2 + 4}$ |
    | Domain |   |   |
    | Vertical Asymptote(s) and/or Points of Discontinuity |   |   |
    | Horizontal Asymptote(s) |   |   |
    | $x$-intercepts |   |   |
    | $y$-intercepts |   |   |
    | Symmetry (Even/Odd) |   |   |

5.  Match the graphs of the following rational functions with the appropriate equation provided below.

    I.\
    ![Vertical asymptote at x=3, horizontal asymptote at y=0, positive for x 3, negative elsewhere](../../../assets/cemc/advanced-functions-and-pre-calculus/1291e620-exercise5E.png)

    II.\
    ![Vertical asymptote at x=3, horizontal asymptote at y=0, negative for x 3, positive elsewhere, x-intercept at (2,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/db5d8ba5-exercise5J.png)

    III.\
    ![Vertical asymptote at x=-3,3, horizontal asymptote at y = 0, negative between -3, 3, positive elsewhere](../../../assets/cemc/advanced-functions-and-pre-calculus/3e705992-exercise5L.png)

    IV.\
    ![Horizontal asymptote at y = 0, y-intercept at 2](../../../assets/cemc/advanced-functions-and-pre-calculus/54a159a5-exercise5C.png)

    V.\
    ![Horizontal asymptote at y = -1, vertical asymptote at x = 3, passes through origin](../../../assets/cemc/advanced-functions-and-pre-calculus/ea7de2b8-exercise5A.png)

    VI.\
    ![Vertical asymptote at x=3, oblique asymptote y = -x - 3](../../../assets/cemc/advanced-functions-and-pre-calculus/b2ee7b44-exercise5K.png)

    VII.\
    ![Vertical asymptote at x = -3, 3, horizontal asymptote at y = 0, passes through origin](../../../assets/cemc/advanced-functions-and-pre-calculus/e86ed3ee-exercise5F.png)

    VIII.\
    ![Vertical asymptote at x = -3, horizontal asymptote at y = 0, function positive everywhere](../../../assets/cemc/advanced-functions-and-pre-calculus/11be87fd-exercise5H.png)

    A\. $y = \dfrac{-x}{x - 3}$

    B\. $y = \dfrac{1}{x - 3}$

    C\. $y = \dfrac{6}{x^2 + 3}$

    D\. $y = \dfrac{x}{x - 3}$

    E\. $y = \dfrac{-1}{x - 3}$

    F\. $y = \dfrac{x}{x^2 - 9}$

    G\. $y = \dfrac{x^2}{x + 3}$

    H\. $y = \dfrac{1}{(3 + x)^2}$

    I\. $y = \dfrac{x^2 - 3x}{x - 3}$

    J\. $y = \dfrac{x - 2}{x - 3}$

    K\. $y = \dfrac{-x^2}{x - 3}$

    L\. $y = \dfrac{1}{x^2 - 9}$

6.  Determine a possible equation of a rational function that satisfies the given set of conditions. Support your answer with appropriate reasoning.

    <!-- -->

    a.  vertical asymptotes of $x = 4$ and $x = -4$, $x$-intercepts of $-6$ and $3$
    b.  vertical asymptotes of $x = 1$ and $x = -2$, a horizontal asymptote of $y = \frac{3}{2}$, $x$-intercepts of $-3$ and $2$
    c.  vertical asymptote of $x = -4$, a hole when $x = 2$, no horizontal asymptote, an $x$-intercept at the origin
    d.  vertical asymptotes at $x = 0$ and $x = -6$, horizontal asymptote of $y = 0$, no $x$-intercepts
    e.  no vertical or horizontal asymptotes, a hole when $x = 7$, $y$-intercept of $-2$
    f.  vertical asymptote of $x = -9$, horizontal asymptote at $y = 0$, hole when $x = -3$, an $x$-intercept of $5$
    g.  vertical asymptotes of $x = -1$ and $x = 3$, a horizontal asymptote of $y = -1$, $x$-intercepts of $-2$ and $4$

7.  Match the equation of each rational function with the most appropriate graph. Justify your choice.

    <!-- -->

    a.  $g(x) = \dfrac{x^2+x}{(x-1)^2}$
    b.  $h(x) = \dfrac{x^2+x}{x^2-1}$
    c.  $m(x) = \dfrac{x^2+x}{x^2+1}$
    d.  $n(x) = \dfrac{x-1}{x^2+x}$

    i\. ![Horizontal asymptote at y=1, x-intercepts (0,0), (-1,0), y-intercept (0,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/ffe3b4bf-exercise7c.png)

    ii\. ![Horizontal asymptote at y=1, vertical asymptote at x=1, intercept at origin](../../../assets/cemc/advanced-functions-and-pre-calculus/62a4d3ce-exercise7a.png)

    iii\. ![Vertical asymptote at x=-1, 0, horizontal asymptote at y = 0](../../../assets/cemc/advanced-functions-and-pre-calculus/934cfc01-exercise7b.png)

    iv\. ![Vertical asymptote at x=1, horizontal asymptote at y=1](../../../assets/cemc/advanced-functions-and-pre-calculus/ded8161d-exercise7d.png)

8.  Given $g(x) = \dfrac{x^2+3x-8}{x+2}$:

    <!-- -->

    a.  Identify all asymptotes, points of discontinuity and intercepts.
    b.  Discuss the behaviour of the graph of the function near its asymptotes.
    c.  Based on your findings from parts a) and b), along with additional points, sketch a graph of the function.
    d.  Verify your graph using graphing technology.

9.  The function $f(x) = \dfrac{2x^2+ax+b}{5x^2-26x+b}$, where $a$ and $b$ are real numbers, has a point of discontinuity (hole) when $x = 6$.

    <!-- -->

    a.  Determine the values of $a$ and $b$.
    b.  Determine the location of the hole, the $x$- and $y$-intercepts, and the equations of the asymptotes of the function.

??? success "Answers"

    1.  <!-- -->

        a.  ii.
        b.  iii.
        c.  i.

    2.  $f(x) = \dfrac{x+1}{x^2+2x-3} = \dfrac{x+1}{(x-1)(x+3)}$ and $g(x) = \dfrac{x-1}{x^2+2x-3} = \dfrac{x-1}{(x-1)(x+3)}$

        |   |   |   |
        | --- | --- | --- |
        | Function | $f(x) = \dfrac{x + 1}{x^2 + 2x - 3}$ | $g(x) = \dfrac{x - 1}{x^2 + 2x - 3}$ |
        | Domain | $x \neq -3, 1, x \in \mathbb{R}$ | $x \neq -3, 1, x \in \mathbb{R}$ |
        | Vertical Asymptote(s) and/or Points of Discontinuity | $\text{VA}: x = -3, x = 1$ | $\text{VA}: x = -3, \text{Hole}: \left( 1, \frac{1}{4} \right)$ |
        | Horizontal Asymptote(s) | $y = 0$ | $y = 0$ |
        | $x$-intercepts | $(-1, 0)$ | none |
        | $y$-intercepts | $\left( 0, -\frac{1}{3} \right)$ | $\left( 0, \frac{1}{3} \right)$ |
        | Symmetry (Even/Odd) | neither | neither |

        ![Graph of f(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/e51a8743-answer-solution2a.png) ![Graph of g(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/af191d50-answer-solution2b.png)

    3.  <!-- -->

        a.  $f(x) = \dfrac{x^2-x-2}{x^2-x-12} = \dfrac{(x-2)(x+1)}{(x-4)(x+3)}$. VA: $x = 4, x = -3$, HA: $y = 1$, $x$-intercept: $(2,0), (-1,0)$, $y$-intercept: $(0,\frac{1}{6})$.
        b.  As $x \rightarrow -3^-, f(x) \rightarrow +\infty$ and as $x \rightarrow -3^+, f(x) \rightarrow -\infty$. As $x \rightarrow 4^-, f(x) \rightarrow -\infty$ and as $x \rightarrow 4^+, f(x) \rightarrow +\infty$. As $x \rightarrow \pm\infty, f(x) \rightarrow 1$ from above.
        c.  ![Graph of f(x) as described in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/c13362d8-answer-solution3c.png)

    4.  $A(x) = \dfrac{x^2+4}{x^2-4} = \dfrac{x^2+4}{(x-2)(x+2)}$ and $B(x) = \dfrac{x^2-4}{x^2+4} = \dfrac{(x-2)(x+2)}{x^2+4}$

        |   |   |   |
        | --- | --- | --- |
        | Function | $A(x) = \dfrac{x^2 + 4}{x^2 - 4}$ | $B(x) = \dfrac{x^2 - 4}{x^2 + 4}$ |
        | Domain | $x \neq \pm 2, x \in \mathbb{R}$ | $x \in \mathbb{R}$ |
        | Vertical Asymptote(s) and/or Points of Discontinuity | $\text{VA}: x = 2, x = -2$ | none |
        | Horizontal Asymptote(s) | $y = 1$ | $y = 1$ |
        | $x$-intercepts | none | $( \pm 2, 0 )$ |
        | $y$-intercepts | $(0, -1)$ | $(0, -1)$ |
        | Symmetry (Even/Odd) | even | even |

        ![Graph of A(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/1c4e979f-answer-solution4a.png) ![Graph of B(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/5758bbdc-answer-solution4b.png)

    5.  <!-- -->

        i.  E
        ii. J
        iii. L
        iv. C
        v.  A
        vi. K
        vii. F
        viii. H

    6.  <!-- -->

        a.  $y = \dfrac{(x+6)(x-3)}{(x+4)(x-4)}$
        b.  $y = \dfrac{3(x-2)(x+3)}{2(x-1)(x+2)}$
        c.  $y = \dfrac{x^2(x-2)}{(x+4)(x-2)}$
        d.  $y = \dfrac{1}{x(x+6)}$
        e.  $y = \dfrac{(x-7)(x-2)}{(x-7)}$
        f.  $y = \dfrac{(x-5)(x+3)}{(x+3)(x+9)^2}$
        g.  $y = \dfrac{-(x-4)(x+2)}{(x+1)(x-3)}$

    7.  <!-- -->

        a.  ii.
        b.  iii.
        c.  i.
        d.  iv.

    8.  <!-- -->

        a.  $\text{VA}$: $x = -2$, $\text{OA}$: $y = x+1$, $x$-intercept: $\left(\frac{-3 \pm \sqrt{41}}{2},0\right)$, $y$-intercept: $(0,-4)$

        b.  As $x \rightarrow -2^-$, $g(x)\rightarrow \infty$ and as $x \rightarrow -2^+$, $g(x)\rightarrow -\infty$.

            As $x \rightarrow -\infty$, $g(x)\rightarrow x+1$ from above and as $x \rightarrow \infty$, $g(x)\rightarrow x+1$ from below.

        c.  The graph of the function is:\
            ![Graph of function as described in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/38f7191f-answer-solution8c.png)

        d.  See part c).

    9.  <!-- -->

        a.  $a = -8$, $b = -24$
        b.  Hole: $\left( 6, \frac{8}{17} \right)$, $x$-intercept: $(-2,0)$, $y$-intercept: $(0,1)$\
            $\text{VA}$: $x = -\frac{4}{5}$, $\text{HA}$: $x = \frac{2}{5}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Note that $f(x) = \dfrac{x+1}{x^2+2x-3} = \dfrac{x+1}{(x-1)(x+3)}; x\neq -3,1$. When $x = -3$ or $x = 1$, $x+1\neq 0$ and $(x-1)(x+3) = 0$ $\left( f(-3)=\frac{-2}{0} \text{ and } f(1)=\frac{2}{0} \right)$, therefore $x = -3$ and $x = 1$ are vertical asymptotes of the function. As $x \rightarrow \pm\infty$, $f(x)\rightarrow 0$, so $y = 0$ is the horizontal asymptote. $y = 0$ when $x+1 = 0$, therefore $(-1,0)$ is the $x$-intercept. $f(0) = -\frac{1}{3}$, so $\left( 0, -\frac{1}{3} \right)$ is the $y$-intercept. $f(-x) = \dfrac{-x+1}{x^2-2x-3} \neq -f(x) \text{ or } f(x)$, so the function is neither even nor odd. Some additional points include $(-4,-\frac{3}{5}), (-2,\frac{1}{3}), \left( 2, \frac{3}{5} \right)$. The graph of the function is:\
        ![Graph of f(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/e51a8743-answer-solution2a.png)

        For $g(x) = \dfrac{x-1}{x^2+2x-3} = \dfrac{x-1}{(x-1)(x+3)}, x\neq -3,1$, when $x = -3$, $x-1 \neq 0$ and $(x-1)(x+3) = 0$ $\left( g(-3)=\frac{-4}{0} \right)$. Therefore, $x = -3$ is a vertical asymptote of the function. When $x = 1, x-1 = 0$ and $(x-1)(x+3) = 0$ $\left( g(1)=\frac{0}{0} \right)$, so a possible hole occurs at $x = 1$. The equation of the function can be simplified to $g(x) = \dfrac{1}{x+3}, x\neq-3,1$. Since the function is not defined at $x = 1$, and the denominator of the simplified form is not zero at $x = 1$, a hole occurs at $x = 1$. The value of the simplified form at $x = 1$ is $\frac{1}{4}$ so the exact position of the hole is $\left( 1, \frac{1}{4} \right)$.

        As $x \rightarrow \pm\infty$, $f(x)\rightarrow 0$, so $y = 0$ is the horizontal asymptote. $y = 0$ when $x-1 = 0$, so when $x = 1$. Since $g(x)$ is not defined for $x = 1$, there is no $x$-intercept. $g(0) = \frac{1}{3}$, so $\left( 0, \frac{1}{3} \right)$ is the $y$-intercept. $g(-x) = \dfrac{-x-1}{x^2-2x-3} \neq -g(x) \text { or } g(x)$, so the function is neither even nor odd. Some additional points include $(-4,-1), (-2,1), \left( 2, \frac{1}{5} \right)$. The graph of the function is:\
        ![Graph of g(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/af191d50-answer-solution2b.png)

    3.  There is no solution provided for this question.

    4.  For $A(x) = \dfrac{x^2+4}{x^2-4} = \dfrac{x^2+4}{(x-2)(x+2)}, x\neq\pm2$; When $x = -2$ or $x = 2$, $x^2+4\neq 0$ and $(x-2)(x+2) = 0$ $\left( A(2)=\frac{8}{0} \text{ and } A(-2)=\frac{8}{0} \right)$, therefore $x = 2$ and $x = -2$ are vertical asymptotes of the function. As $x \rightarrow \pm \infty, A(x) \rightarrow 1$, so $y = 1$ is the horizontal asymptote. $y = 0$ when $x^2+4 = 0$, therefore $A(x)$ does not have any $x$-intercepts. $A(0) = -1$, so $\left( 0, -1 \right)$ is the $y$-intercept. $A(-x) = \dfrac{(-x)^2+4}{(-x)^2-4} = \dfrac{x^2+4}{x^2-4} = A(x)$, so the function is even. Some additional points include $( \pm1, -\frac{5}{3})$, $\left( \pm3, \frac{13}{5} \right)$. The graph of the function is:\
        ![Graph of A(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/1c4e979f-answer-solution4a.png)

        For $B(x) = \dfrac{x^2-4}{x^2+4} = \dfrac{(x-2)(x+2)}{x^2+4}$; Since $x^2+4\neq 0$ for all real $x$, the domain is $x \in \mathbb{R}$ and the function does not have any vertical asymptotes or holes. As $x \rightarrow \pm \infty, B(x) \rightarrow 1$ so $y = 1$ is the horizontal asymptote. $y = 0$ when $x^2-4 = 0$, therefore $(-2,0)$ and $\left( 2, 0 \right)$ are the $x$-intercepts of $B(x)$. $B(0) = -1$, so $\left( 0, -1 \right)$ is the $y$-intercept. $B(-x) = \dfrac{(-x)^2-4}{(-x)^2+4} = \dfrac{x^2-4}{x^2+4} = B(x)$, so the function is even. Some additional points include $\left( \pm1, -\frac{3}{5} \right)$, $( \pm3, \frac{5}{13})$. The graph of the function is:\
        ![Graph of B(x) as described in table](../../../assets/cemc/advanced-functions-and-pre-calculus/5758bbdc-answer-solution4b.png)

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  A rational function, $y = \dfrac{g(x)}{h(x)}$, will have a vertical asymptote of $x = a$ if $h(a) = 0$ and $g(a)\neq 0$ when the function is in simplest form. The function has vertical asymptotes of $x = 4$ and $x = -4$, so $(x-4)$ and $(x+4)$ are factors of the denominator but not the numerator. The function will have $x$-intercepts where $g(x) = 0$ and $x$ is in the domain of the function. For the function to have $x$-intercepts of $-6$ and $3$, $(x+6)$ and $(x-3)$ must be factors of the numerator but not the denominator. One such function that satisfies these conditions is $y = \dfrac{(x+6)(x-3)}{(x+4)(x-4)}$.
        b.  The rational function will have vertical asymptotes of $x = 1$ and $x = -2$ if $(x-1)$ and $(x+2)$ are factors of the denominator but not the numerator, when the equation of the function is in simplest form. The function will have $x$-intercepts of $-3$ and $2$ if $(x+3)$ and $(x-2)$ are factors of the numerator but not the denominator. If the degree of the numerator is equal to the degree of the denominator, the rational function will have a horizontal asymptote of $y = \frac{a}{b}$, where $a$ and $b$ are the coefficients of the highest degree term (leading coefficient) in the numerator and denominator, respectively. For the function to have a horizontal asymptote of $y = \frac{3}{2}$, the ratio of the leading coefficient of the numerator to the leading coefficient of the denominator must be $\frac{3}{2}$. One such function that satisfies these conditions is $y = \dfrac{3(x-6)(x+3)}{2(x-1)(x+2)}$.
        c.  The rational function will have a vertical asymptote of $x = -4$ if $(x+4)$ is a factor of the denominator but not the numerator, when the equation of the function is in simplest form. It will have an $x$-intercept of $0$ if $x$ is a factor of the numerator but not the denominator. A rational function, $y = \dfrac{g(x)}{h(x)}$, will have a point of discontinuity at $x = a$ if $g(a) = 0$ and $h(a) = 0$ and $x = a$ is not a vertical asymptote. A hole occurs at $x = 2$ so $(x-2)$ is a factor of both the numerator and denominator. A rational function, $y = \dfrac{g(x)}{h(x)}$, will have no horizontal asymptote when the degree of $g(x)$ is greater than the degree of $h(x)$. One such function that satisfies these conditions is $y = \dfrac{x^2(x-2)}{(x+4)(x-2)}$.
        d.  The function will have vertical asymptotes of $x = 0$ and $x = -6$ if $x$ and $x+6$ are factors of the denominator but not the numerator, when the equation of the function is in simplest form. A rational function, $y = \dfrac{g(x)}{h(x)}$, will have a horizontal asymptote of $y = 0$ when the degree of $h(x)$ is greater than the degree of $g(x)$. The function will have no $x$-intercepts if $g(x)\neq0$ for all values of $x$ in the domain of the function. One such function that satisfies these conditions is $y = \dfrac{1}{x(x+6)}$.
        e.  A rational function, $y = \dfrac{g(x)}{h(x)}$, will have no vertical asymptotes if $h(x) \neq 0$ when $g(x) \neq 0$ and the equation of the function is in simplest form. A point of discontinuity will occur at $x = 7$ if $(x-7)$ is a factor of both the numerator and the denominator. The function will have no horizontal asymptote when the degree of $g(x)$ is greater than the degree of $h(x)$. It will have a $y$-intercept of $-2$ if $y = -2$ when $x=0$. One such function that satisfies these conditions is $y = \dfrac{(x-7)(x-2)}{(x-7)}$.
        f.  The rational function will have a vertical asymptote of $x = -9$ if $(x+9)$ is a factor of the denominator but not the numerator, when the function is in simplest form. It will have an $x$-intercept of $5$ if $(x-5)$ is a factor of the numerator but not the denominator. The function will have a hole at $x = -3$ if $(x+3)$ is a factor of both the numerator and denominator. The function will have a horizontal asymptote of $y = 0$ if the degree of the denominator is greater than the degree of the numerator. One such function that satisfies these conditions is $y = \dfrac{(x-5)(x+3)}{(x+3)(x+9)^2}$.
        g.  The rational function will have vertical asymptotes of $x = -1$ and $x = 3$ if $(x+1)$ and $(x-3)$ are factors of the denominator but not the numerator, when the equation of the function is in simplest form. It will have $x$-intercepts of $-2$ and $4$ if $(x+2)$ and $(x-4)$ are factors of the numerator but not the denominator. The function will have a horizontal asymptote of $y = -1$ if the ratio of the leading coefficient of the numerator to the leading coefficient of the denominator is $\frac{-1}{1}$. One such function that satisfies these conditions is $y = \dfrac{-(x-4)(x+2)}{(x+1)(x-3)}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  $g(x) = \dfrac{x^2+3x-8}{x+2}, x\neq -2$. When $x = -2, x^2+3x-8\neq 0$ and $x+2 = 0$ $\left( f(-2)=\frac{-10}{0} \right)$, so $x = -2$ is a vertical asymptote of the function. Since the degree of the polynomial in the numerator of the function is one greater than the degree of the polynomial in the denominator, the function does not have a horizontal asymptote but does have an oblique asymptote. Using polynomial division the function can be expressed as $g(x) = x+1 -\dfrac{10}{x+2}$. As $x\rightarrow \pm\infty$, $\dfrac{10}{x+2}\rightarrow 0$, so $g(x)\rightarrow x+1$ and $y = x+1$ is the oblique asymptote.

        b.  $g(-2.01) = 998.99$; therefore, as $x \rightarrow -2^-$, $g(x)\rightarrow \infty$.\
            $g(-1.99) = -1000.99$; therefore, as $x \rightarrow -2^+$, $g(x)\rightarrow -\infty$.

            |   |   |   |
            | --- | --- | --- |
            | $x$ | $g(x) = \dfrac{x^2 + 3x - 8}{x + 2}$ | $y = x + 1$ |
            | $-1000$ | $-998.99$ | $-999$ |
            | $1000$ | $1000.99$ | $1001$ |

            From the table, we see that as $x \rightarrow -\infty$, the graph of the function approaches the oblique asymptote from above and as $x \rightarrow \infty$, it approaches from below.

        c.  The graph of the function is:\
            ![Graph of function as described in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/38f7191f-answer-solution8c.png)

        d.  See part c).

    9.  There is no solution provided for this question.
