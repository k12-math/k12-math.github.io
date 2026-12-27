---
title: "Rational Functions of the Form \\(y=\\frac{ax+b}{cx+d}\\)"
source: "https://courseware.cemc.uwaterloo.ca/8/34/assignments/80"
course: "Advanced Functions and Pre-Calculus"
---

# Rational Functions of the Form \\(y=\\frac{ax+b}{cx+d}\\)

## Rational Functions of the Form $\frac{ax+b}{cx+d}$ Alternative Format

### Lesson Part 1

#### In This Module

<!-- -->

-   We will analyze and graph rational functions which consist of linear polynomials in the numerator and denominator:

    $$
    y = \dfrac{ax + b}{cx + d},\ x \neq -\dfrac{d}{c},\ c \neq 0
    $$

-   We will consider the relationship between rational functions of this form and those studied previously, involving transformations of the reciprocal function $y = \dfrac{1}{x}$.

    $$
    y = \dfrac{ax + b}{cx + d} \qquad \leftrightarrow \qquad y = \dfrac{a}{b(x-h)}+k
    $$

#### Rational Functions in the Form of $y=\frac{ax+b}{cx+d}$

We consider the function $y = \dfrac{-2}{x - 3} + 1$.

The graph of this function can be obtained by applying transformations to the graph of $y = \dfrac{1}{x}$. Those transformations applied to the parent reciprocal function in order are as follows:

![Graph of y=1/x](../../../assets/cemc/advanced-functions-and-pre-calculus/e569385a-rationalfunctionslinearlinearintrograph_1.png)

1\. A reflection in the $x$-axis.

![Graph of y=-1/x, reflection of y=1/x in the x-axis](../../../assets/cemc/advanced-functions-and-pre-calculus/676c92a2-rationalfunctionslinearlinearintrograph_2.png)

2\. A vertical stretch from the $x$-axis by a factor of $2$.

![Graph of y=-2/x, obtained by stretching y=-1/x by a factor of 2](../../../assets/cemc/advanced-functions-and-pre-calculus/2880b327-rationalfunctionslinearlinearintrograph_3.png)

3\. A horizontal translation to the right $3$ units.

![Graph of y=-2/(x-3), obtained by the horizontal translation of y=-2/x to the right by a factor of 3](../../../assets/cemc/advanced-functions-and-pre-calculus/e446f5ff-rationalfunctionslinearlinearintrograph_4.png)

4\. A vertical translation up $1$ unit.

![Graph of y=-2/(x-3)+1, obtained by the vertical translation of y=-2/(x-3) up by 1 unit.](../../../assets/cemc/advanced-functions-and-pre-calculus/ffb6653f-rationalfunctionslinearlinearintrograph_5.png)

The domain of the function is $\{x \mid x \neq 3,\ x \in \mathbb{R} \}$.

The graph of this function has a vertical asymptote of $x = 3$ and a horizontal asymptote of $y = 1$.

The range is $\{y \mid y \neq 1,\ y \in \mathbb{R} \}$.

The function is increasing for all values of $x$ in the domain.

There is a zero at $x = 5$.

The equation $y = \dfrac{-2}{x - 3} + 1$, expressed in transformational form, can be rewritten as

$$
\begin{align*}y &= \frac{-2}{x - 3} + \frac{x - 3}{x - 3} \\ y & = \frac{x - 5}{x - 3}\end{align*}
$$

by finding a common denominator and adding the terms. This is a rational function of the form $y = \dfrac{ax + b}{cx + d}$.

Do all rational functions of the form $y = \dfrac{ax + b}{cx + d}$ have characteristics similar to reciprocal functions of the form $y = \dfrac{a}{b(x - h)} + k$?

### Investigation

Take time now to study the behaviour of the graphs of rational functions of this form using the investigation in the side navigation.

### Lesson Part 2

#### Introduction

If you explored the behaviour of rational functions of the form $y = \dfrac{ax+b}{cx+d}$ using the worksheet provided, you will have noticed that these functions behave much like $y = \dfrac{a}{b(x-h)}+k$, a transform of the reciprocal function $y=\dfrac{1}{x}$. In this part, we will analyze and graph these rational functions using our knowledge of intercepts and asymptotes and discuss the connection that exists between the two equation forms.

#### Examples

##### Example 1

Analyze and graph the function $f(x) = \dfrac{3x + 6}{x - 2}$. State the increasing and/or decreasing intervals, and positive and/or negative intervals of the function.

??? success "Solution"

    We will analyze the behaviour of the function by

    <!-- -->

    -   identifying the domain of the function;
    -   locating the $x$- and $y$- intercepts;
    -   determining the asymptote(s) and/or point(s) of discontinuity, and investigating the behaviour of the graph of the function near them; and
    -   finding additional points, if necessary.

    **Domain**

    For the function $y=\dfrac{3x+6}{x-2}$, since the denominator of the function, $x-2$, cannot equal zero, the domain of the function is $\{x \mid x \neq 2, x \in \mathbb{R} \}$.

    **Intercepts**

    To find the $x$-intercept(s), set $y = 0$ and solve for $x$:

    $$
    \begin{align*}\frac{3x + 6}{x - 2} &= 0 \\ 3x + 6 &= 0 \\x &= -2\end{align*}
    $$

    To find the $y$-intercept, set $x = 0$. This gives $y = \dfrac{3(0) + 6}{0 - 2} = -3$.

    Therefore, the $x$-intercept is at $(-2, 0)$ and the $y$-intercept is at $(0, -3)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e641a871-rationalfunctionslinearoverlinearex1_2.png)

    **Vertical Asymptotes/Points of Discontinuity**

    Now, let's consider vertical asymptotes or the possibility of a point of discontinuity.

    Since $x \neq 2$ and $f(2) = \dfrac{12}{0}$ (an undefined value, i.e., the numerator $3x+6\neq 0$ when the denominator $x-2=0$), the function has a vertical asymptote of $x = 2$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/b74b2f5b-rationalfunctionslinearoverlinearex1_3.png)

    To establish the behaviour of the function near the vertical asymptote, $x = 2$, we must determine if $f(x)$ approaches $-\infty$ or $+\infty$ as $x$ approaches $2$ from the left and right-hand sides.

    That is, we must find

    $\displaystyle \lim_{x \rightarrow 2^-}\dfrac{3x + 6}{x - 2}$ and $\displaystyle\lim_{x \rightarrow 2^+}\dfrac{3x + 6}{x - 2}$

    Test: For $x \rightarrow 2^{-}$, substitute $x = 1.999$.

    $$
    y= \dfrac{3(1.999) + 6}{1.999 - 2} \color{BrickRed}{ = - 11\,997}
    $$

    Here we have

    $$
    \dfrac{\text{a positive value}}{\text{a very small negative value}} \rightarrow \text{ a very large negative value}
    $$

    Therefore,

    $$
    \lim_{x \rightarrow 2^{-}}\frac{3x + 6}{x - 2} = -\infty
    $$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/3c1d6663-rationalfunctionslinearoverlinearex1_4.png)

    Test: For $x \rightarrow 2^{+}$, substitute $x = 2.001$.

    $$
    y= \dfrac{3(2.001) + 6}{2.001 - 2} \color{BrickRed}{=12\,003}
    $$

    Here we have

    $$
    \dfrac{\text{a positive value}}{\text{a very small positive value}} \rightarrow \text{ a very large positive value}
    $$

    Therefore,

    $$
    \lim_{x \rightarrow 2^{+}}\frac{3x + 6}{x - 2} = \infty
    $$

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/95bf2bf5-rationalfunctionslinearoverlinearex1_5.png)

    **Horizontal Asymptote**

    To determine the horizontal asymptote, we must look at the behaviour of the function as $x \rightarrow \pm \infty$, i.e., the end behaviour limits

    $\displaystyle \lim_{x \rightarrow \infty}\dfrac{3x + 6}{x - 2}$ and $\displaystyle \lim_{x \rightarrow -\infty}\dfrac{3x + 6}{x - 2}$

    As $x \rightarrow \pm \infty$, the $+6$ in the numerator and the $-2$ in the denominator become insignificant and $f(x) \rightarrow \dfrac{3x}{x}$ so $f(x) \rightarrow 3$.

    Therefore,

    $$
    \lim_{x \rightarrow \pm \infty}\dfrac{3x + 6}{x - 2} = 3
    $$

    giving $y = 3$ as the horizontal asymptote.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e9464d7b-rationalfunctionslinearoverlinearex1_6.png)

    By substituting a large negative and large positive value into the function, we can determine if the graph of the function approaches the horizontal asymptote from above or below.

    Since $f(1000) = \dfrac{3(1000) + 6}{1000 - 2}\approx 3.012 \gt 3,$ the graph approaches $y = 3$ from above as $x \rightarrow \infty$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/ab90d1b2-rationalfunctionslinearoverlinearex1_7.png)

    Since $f(-1000) = \dfrac{3(-1000) + 6}{-1000 - 2} \approx 2.988 \lt 3,$ the graph approaches $y = 3$ from below as $x \rightarrow -\infty$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/1172e43d-rationalfunctionslinearoverlinearex1_8.png)

    **Additional Points**

    We have two points, $(-2,0)$ and $(0,-3)$, on the branch of the curve to the left of the vertical asymptote.

    We need to identify at least one to the right of the vertical asymptote.

    We can use $(4,9)$ and/or $(6,6)$ to help complete the graph.

    More points may be needed if more accuracy is required.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/647118c4-rationalfunctionslinearoverlinearex1_9.png)

    Once we graphed the function, we can identify that the range of the function is given by $\{y \mid y \neq 3, y \in \mathbb{R} \}$.

    Now we answer the second part of the question.

    The function is positive (above the x-axis) when $x \in (-\infty, -2) \cup (2, \infty)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/3ac280b9-rationalfunctionslinearoverlinearex1_10.png)

    The function is negative (below the x-axis) when $x \in (-2, 2)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/d667902f-rationalfunctionslinearoverlinearex1_11.png)

    The curve is decreasing everywhere on its domain. This means that $y$ decreases as you move from left to right along each branch of the curve.

    Therefore, the function is decreasing when $x \in (-\infty, 2) \cup (2, \infty)$, or, more simply, $x \in \mathbb{R},\ x \neq 2$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/647118c4-rationalfunctionslinearoverlinearex1_9.png)

##### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Example 1: Making Connections

We can also use transformations to graph the function $f(x) = \dfrac{3x + 6}{x - 2}$ by expressing the equation in the form $y = \dfrac{a}{b(x - h)} + k$.

###### Converting from $y = \dfrac{ax + b}{cx + d}$ to $y = \dfrac{a}{b(x - h)} + k$

There are a couple ways to do this.

**Method 1**

One method is to carry out a simple long division:

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
|   |   |   |   | $3$ |
| $x-2$ |   | $3x$ | $+$ | $6$ |
|   |   | $3x$ | $-$ | $6$ |
|   |   |   |   | $12$ |

Using the division statement

$$
\dfrac{\text{dividend}}{\text{divisor}} = \text{quotient} + \dfrac{\text{remainder}}{\text{divisor}}
$$

we get

$$
f(x) = 3 + \dfrac{12}{x - 2} \hspace{3mm} \text{or} \hspace{3mm} y= \dfrac{12}{x - 2} + 3, ~ x \neq 2
$$

**Method 2**

An alternative method to re-expressing the equation is to manipulate the terms of the numerator to allow for the elimination of the $x$ term in the numerator.

We must create a factor of $x-2$ with the $3x$ term in the numerator. So we add a $-6$ term to the numerator and, to maintain equivalence, we must add a $+6$ term as well:

$$
\begin{align*} f(x) &= \dfrac{3x + 6}{x - 2} \\ &= \dfrac{3x \textcolor{BrickRed}{-6 + 6} + 6}{x - 2} \end{align*}
$$

This same technique is used when completing the square with quadratics. We then factor $3$ from $3x-6$ to obtain the factor $x-2$:

$$
f(x)= \dfrac{3(x - 2) + 12}{x - 2}
$$

By breaking up the rational expression and simplifying, we can obtain the equation that allows us to identify the transformations:

$$
\begin{align*} f(x) &= \dfrac{3(x - 2)}{x - 2} + \dfrac{12}{x - 2} \\ &= 3 + \dfrac{12}{x - 2},\ x \neq 2 \end{align*}
$$

To obtain the graph of this function,

$$
f(x) = \dfrac{12}{x - 2} + 3
$$

from the base graph, $y = \dfrac{1}{x}$, apply the following three transformations in order:

![](../../../assets/cemc/advanced-functions-and-pre-calculus/051ead4f-rationalfunctionslinearoverlinearex1b_1.png)

1\. A vertical stretch from the $x$-axis by a factor of $12$ to obtain $y=\dfrac{12}{x}$ from $y=\dfrac{1}{x}$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/73b8857a-rationalfunctionslinearoverlinearex1b_2.png)

2\. A horizontal translation to the right $2$ units to obtain $y=\dfrac{12}{x-2}$ from $y=\dfrac{12}{x}$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/9762341c-rationalfunctionslinearoverlinearex1b_3.png)

3\. A vertical translation up $3$ units to obtain $y=\dfrac{12}{x-2}+3$ from $y=\dfrac{12}{x-2}$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/41f53b47-rationalfunctionslinearoverlinearex1b_4.png)

### Lesson Part 3

#### Examples

##### Example 2

Graph the function $g(x) = \dfrac{-2x + 6}{x - 3}$.

??? success "Solution"

    **Domain**

    Since the denominator of the function, $x-3\neq0$, the domain of the function is $\{x \mid x \neq 3,\ x \in \mathbb{R} \}$.

    **Intercepts**

    To find the $x$-intercept(s), set $y = 0$.

    $$
    \begin{align*}\frac{-2x + 6}{x - 3} &= 0 \\\therefore -2x + 6 &= 0 \\x &= 3\end{align*}
    $$

    But $x \neq 3$ (from the domain), so there is no $x$-intercept.

    To find the $y$-intercept, set $x = 0$. This gives $g(0) = \dfrac{-2(0) + 6}{0 - 3} = -2$.

    Therefore, the $y$-intercept is at $(0, -2)$.

    ![y-intercept at the point (0,-2)](../../../assets/cemc/advanced-functions-and-pre-calculus/3bf07dbb-rationalfunctionslinearoverlinear_ex2_1.png)

    **Vertical Asymptotes/Points of Discontinuity**

    Since $x \neq 3$ and $f(3) = \dfrac{0}{0}$ (an indeterminate value, i.e., the numerator is $0$ when the denominator is $0$), the function has a point of discontinuity at $x = 3$.

    ![Point of discontinuity at (3,-2)](../../../assets/cemc/advanced-functions-and-pre-calculus/02ba551f-rationalfunctionslinearoverlinear_ex2_2.png)

    We can support this by considering the behaviour of the function to the left and right side of $3$.

    $g(2.999) = -2$ so $\displaystyle \lim_{x \rightarrow 3^-}\frac{-2x + 6}{x - 3} = -2$

    $g(3.001) = -2$ so $\displaystyle \lim_{x \rightarrow 3^+}\frac{-2x + 6}{x - 3} = -2$

    So $y \rightarrow -2$ as $x \rightarrow 3$; that is, $\displaystyle \lim_{x \rightarrow 3}\dfrac{-2x + 6}{x - 3} = -2$ .

    The equation of the function can be simplified by removing the common factor $x-3$ from the numerator and denominator:

    $$
    \begin{align*}g(x) &= \dfrac{-2x + 6}{x - 3},\ x \neq 3 \\g(x) &= \dfrac{-2(x - 3)}{x - 3} \\g(x) &= -2,\ x \neq 3\end{align*}
    $$

    As long as the restriction is stated with the simplified form, the two equations represent the same function.

    Therefore, the graph of the function is the line $y = -2$ with a hole at $(3, -2)$.

    ![Graph of the function y=-2 with a hole at (3,-2)](../../../assets/cemc/advanced-functions-and-pre-calculus/a83ad806-rationalfunctionslinearoverlinear_ex2_3.png)

##### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Example 3

Determine an equation for a rational function of the form $f(x) = \dfrac{ax + b}{cx + d},\ a\neq 0,\ c\neq 0$ that satisfies the following conditions:

$$
\lim_{x \rightarrow -3^-}f(x) = \infty \qquad \lim_{x \rightarrow -3^+}f(x) = -\infty \qquad \lim_{x \rightarrow \pm \infty}f(x) = \frac{1}{2}
$$

and the function is positive on the interval $x \in (-\infty, -3) \cup (5, \infty)$ and negative on the interval $x \in (-3, 5)$. Graph the function.

??? success "Solution"

    Since $\displaystyle \lim_{x \rightarrow -3^-}f(x) = \infty$ and $\displaystyle \lim_{x \rightarrow -3^+}f(x) = -\infty$, there is a vertical asymptote at $x = -3$.

    Hence, $x + 3$ is a factor of the denominator but not the numerator.

    $$
    y = \dfrac{ax + b}{c(x + 3)}
    $$

    Since $\displaystyle \lim_{x \rightarrow \pm \infty}f(x) = \frac{1}{2}$, which means that the curve approaches the line $y=\dfrac{1}{2}$ at its ends, the horizontal asymptote is $y = \dfrac{1}{2}$.

    Note that $\displaystyle \lim_{x \rightarrow \pm \infty}~\dfrac{ax + b}{cx + d} = \dfrac{a}{c}$ since $b$ and $d$ become insignificant when $x \rightarrow \pm \infty$.

    Therefore, the ratio $\dfrac{a}{c} = \dfrac{1}{2}$.

    To express the equation of one possible function in simplest form, we will let $a = 1$ and $c = 2$. So far, we have the equation $y = \dfrac{x + b}{2(x + 3)}$.

    The function changes from positive to negative at $x = -3$ and negative to positive at $x=5$.

    There is a vertical asymptote at $x = -3$, but the graph is continuous at $x = 5$.

    Therefore, $x = 5$ is an $x$-intercept of the function and $y = 0$ when $x = 5$.

    By substituting in these values into the equation we have thus far, we can solve for $b$:

    $$
    \begin{align*}0 &= \frac{5 + b}{2(5 + 3)} \\5 + b &= 0 \\b &= -5\end{align*}
    $$

    Therefore, a possible equation for the function is $y = \dfrac{x - 5}{2(x + 3)}$ or $y = \dfrac{x - 5}{2x + 6}$.

    The table shown confirms that the function $y=\dfrac{x-5}{2x+6}$ has the appropriate positive and negative intervals.

    | $x$ | $y$ | Positive/Negative |
    | --- | --- | --- |
    | $-4$ | $4.5$ | positive |
    | $0$ | $-0.83$ | negative |
    | $7$ | $0.1$ | positive |

    Using these points from the table and the information about the function given in the question, we can sketch of the graph.

    ![Graph of y=(x-5)/(2x+6)](../../../assets/cemc/advanced-functions-and-pre-calculus/7a24ca64-rationalfunctionslinearoverlinear_ex3_1.png)

#### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Lesson Part 4

#### Summary

<!-- -->

-   For all rational functions of the form $y = \dfrac{ax + b}{cx + d},~ a, c \neq 0$, the domain is $\left\{x \mid x \neq -\dfrac{d}{c},\ x \in \mathbb{R} \right\}$, since the denominator $cx+d$ cannot equal 0, and the graph of the function is discontinuous at $x = -\dfrac{d}{c}$.

-   If the numerator and denominator both equal zero for $x = -\dfrac{d}{c}$ (that is the equation is of the form $y = \dfrac{a(x - n)}{c(x - n)}$ , where $n = -\dfrac{d}{c}$, when factored), then the graph is a line defined by $y = \dfrac{a}{c}, x \neq n$. Since $x \neq n$, there is a hole at $\left(n, \dfrac{a}{c} \right)$. ![A line with an empty point at (n, a/c)](../../../assets/cemc/advanced-functions-and-pre-calculus/66a7d91d-summaryhole.png)

-   Otherwise, the graph has two branches with a vertical and horizontal asymptote and a shape similar to $y = \dfrac{1}{x}$. The branches are symmetrical about the point of intersection of the asymptotes and are either both decreasing or both increasing.

    ![Graph of an increasing function with 2 branches separated by a horizontal asymptote and a vertical asymptote](../../../assets/cemc/advanced-functions-and-pre-calculus/7aadbc73-rationalfunctionsintrographbw.png)

    ![Graph of a decreasing function with 2 branches separated by a horizontal asymptote and a vertical asymptote](../../../assets/cemc/advanced-functions-and-pre-calculus/8f223fe9-rationalfunctionsintrographbw_1.png)

-   The equation of the vertical asymptote is $x = -\dfrac{d}{c}$, the $0$ value of the denominator.

-   The equation of the horizontal asymptote is $y = \dfrac{a}{c}$, given by the ratio of the coefficients of the $x$ terms in the numerator and denominator, and the range is $\left\{y \mid y \neq \dfrac{a}{c}, y \in \mathbb{R} \right\}$.

-   The $x$-intercept is found when $y=0$ and is given by $-\dfrac{b}{a}$.

-   The $y$-intercept is found when $x=0$ and is given by $\dfrac{b}{d}$.

You may wish to use the investigation provided in this module to verify the key idea summarised here and increase your understanding of these rational functions.

## Exercises

1.  For each rational function of the form $y=\dfrac{ax+b}{cx+d}$, determine the equation of any horizontal and vertical asymptotes. State the coordinates of any point of discontinuity (hole), if one exists.

    <!-- -->

    a.  $y = \dfrac{3}{x+1}$
    b.  $y = \dfrac{x}{2x-3}$
    c.  $y = \dfrac{-2x+2}{x-1}$
    d.  $y = \dfrac{-2x+3}{x-4}$

2.  For each function, identify the domain, intercepts, asymptotes and any points of discontinuity. Investigate the behaviour of the graph of the function near its asymptotes. Graph the function. Identify the intervals where the function is positive or negative, and where the function is increasing or decreasing.

    <!-- -->

    a.  $f(x) = \dfrac{5}{3x-9}$
    b.  $g(x) = \dfrac{-2x}{4x+8}$
    c.  $h(x) = \dfrac{2x-2}{x+2}$
    d.  $f(x) = \dfrac{2x-3}{5-x}$

3.  For each of the following functions, convert the equation from the form $y = \dfrac{ax+b}{cx+d}$ to the form $y = \dfrac{a}{b(x-h)}+k$ or vice versa.

    <!-- -->

    a.  $y = \dfrac{2x}{x-1}$
    b.  $y = \dfrac{4x+3}{x+2}$
    c.  $y = \dfrac{-1}{x+3}+2$
    d.  $y = \dfrac{-3x+5}{2x-4}$
    e.  $y = \dfrac{4}{2x+3}-1$

4.  For each of the functions $f(x) = \dfrac{2x+7}{x+4}$ and $g(x) = \dfrac{x}{x+2}$,

    <!-- -->

    a.  Identify the domain, intercepts and asymptotes of the function and sketch its graph.
    b.  Express the equation of the function in the form $y = \dfrac{a}{b(x-h)}+k$ and verify the graph obtained in part a) by applying transformations to the graph of $y = \dfrac{1}{x}$.

5.  Determine a possible equation of a rational function of the form $f(x) = \dfrac{ax+b}{cx+d}$ that satisfies the given set of conditions.

    <!-- -->

    a.  Vertical asymptote at $x = 2$, horizontal asymptote at $y = 0$, no $x$-intercept, $y$-intercept of 3
    b.  Vertical asymptote at $x = \frac{2}{3}$, horizontal asymptote at $y = -1$, passing through the origin
    c.  A hole at $x = 4$, $y$-intercept of $5$
    d.  Vertical asymptote at $x = -\frac{1}{3}$, horizontal asymptote at $y = \frac{2}{3}$, $y$-intercept of 4, decreasing for $\{x\in\mathbb{R} \mid x\neq-\frac{1}{3}\}$
    e.  Vertical asymptote at $x = -\frac{1}{3}$, horizontal asymptote at $y = \frac{2}{3}$, increasing for $\{x\in\mathbb{R} \mid x\neq-\frac{1}{3}\}$

6.  Determine an equation for the rational function, of the form $f(x) = \dfrac{ax+b}{cx+d}$, given the graph shown.

    <!-- -->

    a.  ![Vertical asymptote at x = 2, horizontal asymptote at y = -2, y-intercept of 0](../../../assets/cemc/advanced-functions-and-pre-calculus/09efcfe3-exercise6a.png)
    b.  ![Vertical asymptote at x = -1, horizontal asymptote at y = 3, y-intercept of 4](../../../assets/cemc/advanced-functions-and-pre-calculus/a6f54ffb-exercise6b.png)

7.  Analyze and sketch the graphs of each of the functions $f(x) = \dfrac{2x+1}{x-3}$, $g(x) = \dfrac{2x^2-5x-3}{x-3}$ and $h(x) = \dfrac{2x^2+9x+4}{x^2+x-12}$.

8.  A train leaves Waterloo and travels westbound. Due to track maintenance, it takes the train $2$ hours to travel the first $120~\text{km}$. Once it leaves the construction zone, the train travels at $140~\text{km/h}$ for the rest of the trip. Let $s$ represent the average speed, in $\text{km/h}$, over the entire trip and $t$ represent the time, in hours, spent travelling after leaving the construction zone.

    <!-- -->

    a.  Write an equation for $s$ as a function of $t$. Identify the domain.
    b.  Graph the function.
    c.  State the equation of any asymptote and describe its meaning in this situation.
    d.  If the average speed of the entire trip is $100~\text{km/h}$, what is the total distance travelled by the train?

9.  The model for the percentage, $P(x)$, of a drug in the bloodstream, $x$ hours after it is taken orally, is $P(x) = \dfrac{7x}{x^2+2}$.

    <!-- -->

    a.  What is an appropriate domain for this function?

    b.  What percentage of the drug, to the nearest tenth, is in the person's bloodstream after:

        <!-- -->

        i.  $1$ hour?
        ii. $2$ hours?
        iii. $4$ hours?
        iv. $12$ hours?
        v.  $24$ hours?

    c.  Identify any intercepts and asymptotes of the function and predict the shape of its graph. Use graphing technology to verify your prediction.

    d.  Describe what happens to the concentration of the drug, in the bloodstream, over $24$ consecutive hours. Does this model seem reasonable?

10. <!-- -->

    a.  Sketch a graph of the function $y = \dfrac{1}{x^2}$.
    b.  Use your sketch in part a) and your knowledge of transformations to sketch $y = \dfrac{1}{(x+2)^2}+3$.
    c.  Use your sketch in part a) and your knowledge of transformations to sketch $y = \dfrac{-3}{x^2-6x+9}-2$.
    d.  Sketch a graph of the function $y = \dfrac{-x^2+2x+2}{x^2-2x+1}$.

??? success "Answers"

    1.  <!-- -->

        a.  $\text{VA}$: $x = -1$, $\text{HA}$: $y = 0$
        b.  $\text{VA}$: $x = \frac{3}{2}$, $\text{HA}$: $y = \frac{1}{2}$
        c.  Point of discontinuity: $(1,-2)$. (The simplified equation is $y = -2, x \neq 1$.)
        d.  $\text{VA}$: $x = 4$, $\text{HA}$: $y = -2$

    2.  <!-- -->

        a.  Domain: $\{x \in \mathbb{R} \mid x \neq 3\}$, $x$-Intercept: none, $y$-intercept: $\left(0, -\frac{5}{9} \right)$, $\text{VA}$: $x = 3$ $\left( \displaystyle \lim_{x \to 3^-} \dfrac{5}{3x-9} = -\infty \text{ and } \displaystyle \lim_{x \to 3^+} \dfrac{5}{3x-9} = \infty \right)$, $\text{HA}$: $y = 0$, graph approaches $y = 0$ from below as $x \rightarrow -\infty$ and from above as $x \rightarrow \infty$, Positive: $\{x \in \mathbb{R} \mid x \gt 3\}$, Negative:$\{x \in \mathbb{R} \mid x \lt 3\}$, Increasing: never, Decreasing: $\{x \in \mathbb{R} \mid x \neq 3\}$.\
            ![Graph of f(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/5ca96e0b-answer-solution2a.png)
        b.  Domain: $\{x \in \mathbb{R} \mid x \neq -2\}$, Intercepts: $(0,0)$, $\text{VA}$: $x = -2$ $\left( \displaystyle \lim_{x \to -2^-} \dfrac{-2x}{4x+8} = -\infty \text{ and } \displaystyle \lim_{x \to -2^+} \dfrac{-2x}{4x+8} = \infty \right)$, $\text{HA}$: $y = -\frac{1}{2}$, graph approaches $y = -\frac{1}{2}$ from below as $x \rightarrow -\infty$ and from above as $x \rightarrow \infty$, Positive: $\{x \in \mathbb{R} \mid -2 \lt x \lt 0\}$, Negative:$\{x \in \mathbb{R} \mid x \lt -2$ or $x \gt 0\}$, Increasing: never, Decreasing: $\{x \in \mathbb{R} \mid x \neq -2\}.$\
            ![Graph of g(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/a25b59f6-answer-solution2b.png)
        c.  Domain: $\{x \in \mathbb{R} \mid x \neq -2 \}$, $x$-intercept: $(1,0)$, $y$-intercept: $(0,-1)$, $\text{VA}$: $x = -2$ $\left( \displaystyle \lim_{x \to -2^-} \dfrac{2x-2}{x+2} = \infty \text{ and } \displaystyle \lim_{x \to -2^+} \dfrac{2x-2}{x+2} = -\infty \right)$, $\text{HA}$: $y = 2$, graph approaches $y = 2$ from above as $x \rightarrow -\infty$ and from below as $x \rightarrow \infty$, Positive: $\{x \in \mathbb{R} \mid x \lt -2$ or $x \gt 1\}$, Negative:$\{x \in \mathbb{R} \mid -2 \lt x \lt 1\}$, Increasing: $\{x \in \mathbb{R} \mid x \neq -2 \}$, Decreasing: never.\
            ![Graph of h(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/cc47861f-answer-solution2c.png)
        d.  Domain: $\{x \in \mathbb{R} \mid x \neq 5\}$, $x$-intercept: $\left(\frac{3}{2},0\right)$, $y$-intercept: $\left(0,-\frac{3}{5}\right)$, $\text{VA}$: $x = 5$ $\left( \displaystyle \lim_{x \to 5^-} \dfrac{2x-3}{5-x} = \infty \text{ and } \displaystyle \lim_{x \to 5^+} \dfrac{2x-3}{5-x} = -\infty \right)$, $\text{HA}$: $y = -2$, graph approaches $y = -2$ from above as $x \rightarrow -\infty$ and from below as $x \rightarrow \infty$, Positive: $\{x \in \mathbb{R} \mid \frac{3}{2} \lt x \lt 5\}$, Negative:$\{x \in \mathbb{R} \mid x \lt \frac{3}{2}$ or $x \gt 5\}$, Increasing: $\{x \in \mathbb{R} \mid x \neq 5\}$, Decreasing: never.\
            ![Graph of f(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/7fac1f4f-answer-solution2d.png)

    3.  <!-- -->

        a.  $y = \dfrac{2}{x-1}+2$
        b.  $y = \dfrac{-5}{x+2}+4$
        c.  $y = \dfrac{2x+5}{x+3}$
        d.  $y = \dfrac{-1}{2x-4}-\frac{3}{2}$
        e.  $y = \dfrac{-2x+1}{2x+3}$

    4.  <!-- -->

        a.  For the function $f(x) = \dfrac{2x+7}{x+4}$; Domain: $\{x \in \mathbb{R} \mid x \neq -4\}$, $x$-intercept: $(-\frac{7}{2},0)$, $y$-intercept $(0,\frac{7}{4})$, $\text{VA}$: $x = -4$, $\text{HA}$: $y = 2$.\
            ![Graph of f(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/bf02b61d-answer-solution4ai.png)

            For the function $g(x) = \dfrac{x}{x+2}$: Domain: $\{x \in \mathbb{R} \mid x \neq -2\}$, $x$- and $y$-intercept: $(0,0)$, $\text{VA}$: $x = -2$, $\text{HA}$: $y = 1$.

            ![Graph of g(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/05e21a76-answer-solution4aii.png)

        b.  $f(x) = \dfrac{-1}{x+4} +2$, $g(x) = \dfrac{-2}{x+2}+1$

    5.  Answers may vary.

        <!-- -->

        a.  $f(x) = \dfrac{-6}{x-2}$
        b.  $f(x) = \dfrac{-3x}{3x-2}$
        c.  $f(x) = \dfrac{5x-20}{x-4}$
        d.  $f(x) = \dfrac{2x+4}{3x+1}$
        e.  $f(x) = \dfrac{2x}{3x+1}$

    6.  <!-- -->

        a.  $f(x) = \dfrac{-2x}{x-2}$
        b.  $f(x) = \dfrac{3x+4}{x+1}$

    7.  $f(x) = \dfrac{2x+1}{x-3}, x \neq 3$; $x$-intercept: $(-\frac{1}{2},0)$, $y$-intercept: $(0, -\frac{1}{3})$, $\text{VA}$: $x = 3$, $\text{HA}$: $y = 2$

        $g(x) = \dfrac{2x^2-5x-5}{x-3} = \dfrac{(2x+1)(x-3)}{x-3}$ therefore, $g(x) = 2x+1, x \neq 3$; $x$-intercept: $(-\frac{1}{2},0)$, $y$-intercept: $(0, 1)$, Hole: $(3, 7)$

        $h(x) = \dfrac{2x^2+9x+4}{x^2+x-12} = \dfrac{(2x+1)(x+4)}{(x-3)(x+4)}$ therefore, $h(x) = \dfrac{2x+1}{x-3}, x \neq -4,3$; $x$-intercept: $(-\frac{1}{2},0)$, $y$-intercept: $(0, -\frac{1}{3})$, $\text{VA}$: $x = 3$, Hole: $(-4, 1)$, $\text{HA}$: $y = 2$

        ![Graph of f(x) as described in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/6f0e1b3e-answer7f.png) ![Graph of g(x) as described in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/1c0200b5-answer7g.png)

        ![Graph of h(x) as described in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/9d9a01f3-answer7h.png)

    8.  <!-- -->

        a.  $s(t) = \dfrac{120+140t}{2+t}, t \geq 0, t\in \mathbb{R}$
        b.  ![Graph of function (description in solutions)](../../../assets/cemc/advanced-functions-and-pre-calculus/9d08b396-answer-solution8b.png)
        c.  $\text{HA}$: $s = 140$; Over time, the average speed of the entire trip will approach $140~\text{km/h}$, but it will never be $140~\text{km/h}$.
        d.  $400~\text{km}$

    9.  <!-- -->

        a.  $\{x \in \mathbb{R} \mid x \geq 0\}$

        b.  <!-- -->

            i.  $2.3\%$
            ii. $2.3\%$
            iii. $1.6\%$
            iv. $0.6\%$
            v.  $0.3\%$

        c.  Intersects the axes at $(0,0)$, horizontal asymptote: $y = 0$, no vertical asymptote. Can be graphed using points $(0,0), (1, 2.3), (1.5, 2.5), (2, 2.3), (4, 1.6), (12, 0.6)$.\
            ![Graph of P(x) as described in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/7786c6d2-answer9dv2.png)

        d.  This model does seem reasonable since the percentage of the drug in the bloodstream starts out at $0\%$ (when the drug is ingested) and increases to approximately $2.5\%$ after approximately an hour and a half. It then begins to decrease and approach zero as time passes ($x$ increases). It will take time for the drug to be absorbed into the bloodstream and after time the drug will dissipate.

    10. <!-- -->

        a.  ![Vertical asymptote at x=0, horizontal asymptote at y=0, positive for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/bbdf7aae-answer-solution10a.png)
        b.  ![Vertical asymptote at x=-2, horizontal asymptote at y=3, positive for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/29f4dc58-answer-solution10b.png)
        c.  ![Vertical asymptote at x=3, horizontal asymptote at y=-2, negative for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/accd567f-answer-solution10c.png)
        d.  ![Vertical asymptote at x=1, horizontal asymptote at y=-1, y -1 for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/8d7b5244-answer-solution10d.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The domain of the function $f(x) = \dfrac{5}{3x-9}$ is $\{x \in \mathbb{R} \mid x \neq 3\}$ since $3x - 9 \neq 0$.

            $f(3) = \frac{5}{0}$, an undefined value, so the function has a vertical asymptote of $x = 3$. $f(2.999)\approx -1667$ so $\displaystyle \lim_{x \to 3^-} \dfrac{5}{3x-9} = -\infty$ and $f(3.001) \approx 1667$ so $\displaystyle \lim_{x \to 3^+} \dfrac{5}{3x-9} = \infty$. As $x\rightarrow \pm \infty, \ f(x)\rightarrow 0$ $\left( \displaystyle \lim_{x \to \pm \infty} \dfrac{5}{3x-9} = 0 \right)$ so the horizontal asymptote is $y = 0$.

            $f(-1000)\approx -0.0017 \lt 0$ so the graph approaches $y = 0$ from below as $x \rightarrow -\infty$ and $f(1000) \approx 0.0017 \gt 0$ so the graph approaches $y = 0$ from above as $x \rightarrow \infty$.

            $f(x)$ does not have an $x$-intercept because there are no $x$ values that satisfy $0 = \dfrac{5}{3x-9}$. The $y$-intercept occurs when $x = 0$ so the function crosses the $y$-axis at $(0,-\frac{5}{9})$. The graph of $y= f(x)$ is:\
            ![Graph of f(x) which satisfies the description given in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/5ca96e0b-answer-solution2a.png)

            From the graph of $y = f(x)$, we see that the function is positive (above the $x$-axis) for $\{x \in \mathbb{R} \mid x \gt 3\}$ and negative (below the $x$-axis) for $\{x \in \mathbb{R} \mid x \lt 3\}$. We can also see that $y = f(x)$ is a decreasing function over its domain.

        b.  The domain of the function $g(x) = \dfrac{-2x}{4x+8}$ is $\{x \in \mathbb{R} \mid x \neq -2\}$ since $4x+8 \neq 0$.

            $g(-2) = \frac{4}{0}$, an undefined value, so the function has a vertical asymptote of $x = -2$. $g(-2.001) = -1000.5$ so $\displaystyle \lim_{x \to -2^-} \dfrac{-2x}{4x+8} = -\infty$ and $g(-1.999) = 999.5$ so $\displaystyle \lim_{x \to -2^+} \dfrac{-2x}{4x+8} = \infty$. As $x\rightarrow \pm \infty, g(x)\rightarrow\dfrac{-2x}{4x}$ so $g(x)\rightarrow -\frac{1}{2}$ $\left( \displaystyle \lim_{x \to \pm \infty} \dfrac{-2x}{4x+8} = -\frac{1}{2} \right)$ and the horizontal asymptote is $y = -\frac{1}{2}$.

            $g(-1000)\approx -0.501 \lt -\frac{1}{2}$ so the graph approaches $y = -\frac{1}{2}$ from below as $x \rightarrow -\infty$ and $g(1000) \approx -0.499 \gt -\frac{1}{2}$ so the graph approaches $y = -\frac{1}{2}$ from above as $x \rightarrow \infty$.

            The $x$-intercept occurs when $g(x) = 0$, that is when $-2x = 0$. Therefore, the function crosses the $x$-axis at $(0,0)$. Note that this also implies that the $y$-intercept occurs at $(0,0)$. The graph of $y = g(x)$ is:\
            ![Graph of g(x) which satisfies the description given in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/a25b59f6-answer-solution2b.png)

            From the graph of $y = g(x)$, we see that the function is positive (above the $x$-axis) for $\{x \in \mathbb{R} \mid -2 \lt x \lt 0\}$ and negative (below the $x$-axis) for $\{x \in \mathbb{R} \mid x \lt -2$ or $x \gt 0\}$. We can also see that $y= g(x)$ is a decreasing function over its domain.

        c.  The domain of the function $h(x) = \dfrac{2x-2}{x+2}$ is $\{x \in \mathbb{R} \mid x \neq -2 \}$ since $x+2 \neq 0$.

            $h(-2) = \dfrac{-6}{0}$, an undefined value, so the function has a vertical asymptote of $x = -2$. $h(-2.001) = 6002$ so $\displaystyle \lim_{x \to -2^-} \dfrac{2x-2}{x+2} = \infty$ and $h(-1.999) = -5998$ so $\displaystyle \lim_{x \to -2^+} \dfrac{2x-2}{x+2} = -\infty$. As $x\rightarrow \pm \infty, h(x)\rightarrow\dfrac{2x}{x}$ so $h(x)\rightarrow 2$ $\left( \displaystyle \lim_{x \to \pm \infty} \dfrac{2x-2}{x+2} = 2 \right)$ and the horizontal asymptote is $y = 2$.

            $h(-1000)\approx 2.006 \gt 2$ so the graph approaches $y = 2$ from above as $x \rightarrow -\infty$ and $h(1000)\approx 1.994 \lt 2$ so the graph approaches $y = 2$ from below as $x \rightarrow \infty$.

            The $x$-intercept occurs when $h(x) = 0$, that is when $2x-2 = 0$. Therefore the function crosses the $x$-axis at $(1,0)$. The $y$-intercept occurs when $x = 0$ so the function crosses the $y$-axis at $(0,-1)$. The graph of $y = h(x)$ is:\
            ![Graph of h(x) which satisfies the description given in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/cc47861f-answer-solution2c.png)

            From the graph of $y = h(x)$, we see that the function is positive (above the $x$-axis) for $\{x \in \mathbb{R} \mid x \lt -2$ or $x \gt 1\}$ and negative (below the $x$-axis) for $\{x \in \mathbb{R} \mid -2 \lt x \lt 1\}$. We can also see that $y = h(x)$ is an increasing function over its domain.

        d.  The domain of $f(x) = \dfrac{2x-3}{5-x}$ is $\{x \in \mathbb{R} \mid x \neq 5\}$ since $5-x \neq 0$.

            $f(5) = \frac{7}{0}$, an undefined value, so the function has a vertical asymptote of $x = 5$. $f(4.999) = 6998$ so $\displaystyle \lim_{x \to 5^-} \dfrac{2x-3}{5-x} = \infty$ and $f(5.001) = -7002$ so $\displaystyle \lim_{x \to 5^+} \dfrac{2x-3}{5-x} = -\infty$. As $x\rightarrow \pm \infty, f(x)\rightarrow\dfrac{2x}{-x}$ so $f(x)\rightarrow -2$ $\left( \displaystyle \lim_{x \to \pm \infty} \dfrac{2x-3}{5-x} = -2 \right)$ and the horizontal asymptote is $y = -2$.

            $f(-1000)\approx -1.993 \gt -2$ so the graph approaches $y = -2$ from above as $x \rightarrow -\infty$ and $f(1000)\approx -2.007 \lt -2$ so the graph approaches $y = -2$ from below as $x \rightarrow \infty$.

            The $x$-intercept occurs when $f(x) = 0$, that is when $2x-3 = 0$. Therefore the function crosses the $x$-axis at $(\frac{3}{2},0)$. The $y$-intercept occurs when $x = 0$ so the function crosses the $y$-axis at $(0,-\frac{3}{5}).$ The graph of $y = f(x)$ is:\
            ![Graph of f(x) which satisfies the description given in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/7fac1f4f-answer-solution2d.png)

            From the graph of $y= f(x)$, we see that the function is positive (above the $x$-axis) for $\{x \in \mathbb{R} \mid \frac{3}{2} \lt x \lt 5\}$ and negative (below the $x$-axis) for $\{x \in \mathbb{R} \mid x \lt \frac{3}{2}$ or $x \gt 5\}$. We can also see that $y=f(x)$ is an increasing function over its domain.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The domain of the function $f(x) = \dfrac{2x+7}{x+4}$ is $\{x \in \mathbb{R} \mid x \neq -4\}$ since $x+4 \neq 0$. $f(-4) = \dfrac{-1}{0}$, an undefined value, so the function has a vertical asymptote of $x = -4$. As $x\rightarrow \pm \infty, f(x) \rightarrow \dfrac{2x}{x}$ so $f(x) \rightarrow 2$ $\left( \displaystyle \lim_{x \to \pm \infty} \dfrac{2x+7}{x+4} = 2 \right)$ and the horizontal asymptote is $y = 2$. The $x$-intercept occurs when $f(x) = 0$, that is, when $2x+7 = 0$. Therefore the function crosses the $x$-axis at $(-\frac{7}{2}, 0)$. The $y$-intercept occurs when $x = 0$ so the function crosses the $y$-axis at $(0, \frac{7}{4})$.\
            ![Graph of f(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/bf02b61d-answer-solution4ai.png)

            The domain of the function $g(x) = \dfrac{x}{x+2}$ is $\{x \in \mathbb{R} \mid x \neq -2\}$ since $x+2 \neq 0$. $g(-2) = \dfrac{-2}{0}$, an undefined value, so the function has a vertical asymptote of $x = -2$. As $x\rightarrow \pm \infty, g(x)\rightarrow\dfrac{x}{x}$ so $g(x)\rightarrow 1$ ($\displaystyle \lim_{x \to \pm \infty} \dfrac{x}{x+2} = 1$) and the horizontal asymptote is $y = 1$. The $x$-intercept occurs when $g(x) = 0$, that is, when $x = 0$. Therefore the function crosses the $x$-axis at $(0,0)$. The function also crosses the $y$-axis at $(0,0)$.\
            ![Graph of g(x) which satisfies the description given in answer](../../../assets/cemc/advanced-functions-and-pre-calculus/05e21a76-answer-solution4aii.png)

        b.  To express $f(x) = \dfrac{2x+7}{x+4}$ in the form $y = \dfrac{a}{b(x-h)}+k$, use long division or manipulate the equation algebraically as shown here.

            $f(x) = \dfrac{2x+7}{x+4} = \dfrac{2(x+4)-1}{x+4} = \dfrac{2(x+4)}{x+4}+\dfrac{-1}{x+4}$.

            Therefore $f(x) = \dfrac{-1}{x+4} +2$ and the graph of $f(x) = \dfrac{2x+7}{x+4}$ can be obtained by reflecting the graph of $y = \dfrac{1}{x}$ in the $x$-axis then translating it left 4 units and up 2 units.

            To express $g(x) = \dfrac{x}{x+2}$ in the form $y = \dfrac{a}{b(x-h)}+k$, use long division or manipulate the equation algebraically as shown here.

            $g(x) = \dfrac{x}{x+2} = \dfrac{(x+2)-2}{x+2} = \dfrac{(x+2)}{x+2}+\dfrac{-2}{x+2}$.

            Therefore $g(x) = \dfrac{-2}{x+2}+1$ and the graph of $g(x) = \dfrac{x}{x+2}$ can be obtained by reflecting the graph of $y = \dfrac{1}{x}$ in the $x$-axis, applying a vertical stretch from the $x$-axis by a factor of 2 then translating it left 2 units and up 1 unit.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since the graph has a vertical asymptote of $x = 2$ then $(x-2)$ must be a factor of the denominator of the rational function, but not the numerator. Working with the form $f(x) = \dfrac{ax+b}{cx+d}$, we have $f(x) = \dfrac{ax+b}{c(x-2)}$. $y = -2$ is a horizontal asymptote. In general, as $x \rightarrow \pm \infty,$ $f(x)\rightarrow \dfrac{a}{c}$. Therefore $\dfrac{a}{c} = -2$. Let $a = -2$, $c = 1$, and $f(x) = \dfrac{-2x+b}{x-2}$. The graph passes through $(0,0)$ so this point must satisfy our equation.

            $$
            \begin{align*} f(x)& = \dfrac{-2x+b}{x-2} \\ 0 & = \dfrac{-2(0)+b}{0-2} \\ \therefore b & = 0 \\ \end{align*}
            $$

            Therefore, the function $f(x) = \dfrac{-2x}{x-2}$ will satisfy the given conditions.

        b.  Since the graph has a vertical asymptote of $x = -1$ then $(x+1)$ must be a factor of the denominator of the rational function, but not the numerator. Working with the form $f(x) = \dfrac{ax+b}{cx+d}$, we have $f(x) = \dfrac{ax+b}{c(x+1)}$. $y = 3$ is a horizontal asymptote. In general, as $x \rightarrow \pm \infty$, $f(x)\rightarrow \dfrac{a}{c}$. Therefore $\dfrac{a}{c} = 3$. Let $a = 3$, $c = 1$, and $f(x) = \dfrac{3x+b}{x+1}$. Since the graph has a $y$-intercept of $(0,4)$, this point must satisfy the equation.

            $$
            \begin{align*} f(x)& = \dfrac{3x+b}{x+1} \\ 4 & = \dfrac{3(0)+b}{0+1} \\ \therefore b & = 4 \\ \end{align*}
            $$

            Therefore, the function $f(x) = \dfrac{3x+4}{x+1}$ will satisfy the given conditions.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  In the first two hours, the train travels $120~\text{km}$, then after leaving the construction zone the train travels at $140~\text{km/h}$ for $t$ hours. Therefore, the total distance travelled is $(120 +140t) ~ \text{km}$ and the total time travelled is $(2+t)$ hours.

            $$
            \begin{align*} \textrm{Average Speed} & = \dfrac{\textrm{Total Distance}}{\textrm{Total Time}} \\ s(t) & = \dfrac{120+140t}{2+t}, t \geq 0, t \in \mathbb{R} \end{align*}
            $$

        b.  The function is defined for $t\geq0$ since we cannot have negative time in this situation. At $t = 0$ the average speed is $s(0) = \dfrac{120+140(0)}{2+0} = 60$. Therefore the $y$-intercept of the graph is $(0,60)$. As $t \rightarrow \infty, \ s(t) \rightarrow \dfrac{140t}{t}$ so $s(t)\rightarrow 140$ and the horizontal asymptote is $s = 140$. Finding some specific points we can sketch the graph of the function.\
            ![Graph of function described in solution](../../../assets/cemc/advanced-functions-and-pre-calculus/9d08b396-answer-solution8b.png)

        c.  There is no vertical asymptote since $2+t = 0$ when $t=-2$, however, $t \geq 0$. As $t \rightarrow \infty, \ s(t) \rightarrow \dfrac{140t}{t}$ so $s(t)\rightarrow 140$ and the horizontal asymptote is $s = 140$. The average speed of the train will approach $140~\text{km/h}$ over time but is never able to reach this exact value.

        d.  &nbsp;

            $$
            \begin{align*} s(t)& = 100 \\ 100 & = \dfrac{120+140t}{2+t} \\ 200 +100t & = 120 +140t \\ 80 & = 40 t \\ \therefore t & = 2 \end{align*}
            $$

            Therefore an average speed of $100~\text{km/h}$, for the entire trip, is reached $2$ hours after leaving the construction zone. The total distance travelled is $120+140(2) = 400~\text{km}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  The domain of the function $y = \dfrac{1}{x^2}$ is $\{x \in \mathbb{R} \mid x \neq 0\}$. Since $f(0) = \dfrac{1}{0}$, an undefined value, the function has a vertical asymptote at $x = 0$. As $x\rightarrow \pm \infty, y\rightarrow 0$ so the horizontal asymptote is $y = 0$. The function will be positive for all values of $x, x \neq 0$. A sketch of the function $y = \dfrac{1}{x^2}$ is:\
            ![Vertical asymptote at x=0, horizontal asymptote at y=0, positive for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/bbdf7aae-answer-solution10a.png)

        b.  The graph of the function $y = \dfrac{1}{(x+2)^2}+3$ can be obtained by translating the graph of $y = \dfrac{1}{x^2}$, 2 units left and 3 units up. The graph of $y = \dfrac{1}{(x+2)^2}+3$ will have a vertical asymptote at $x = -2$ and a horizontal asymptote of $y = 3$. The shape will remain the same.\
            ![Vertical asymptote at x=-2, horizontal asymptote at y=3, positive for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/29f4dc58-answer-solution10b.png)

        c.  $y = \dfrac{-3}{x^2-6x+9}-2 = \dfrac{-3}{(x-3)^2}-2$. The graph of $y = \dfrac{-3}{(x-3)^2}-2$ can be obtained by reflecting the graph of $y = \dfrac{1}{x^2}$ in the $x$-axis, followed by a vertical stretch from the $x$-axis by a factor of 3, and a translation 3 units right and 2 units down. It will have a vertical asymptote at $x = 3$ and a horizontal asymptote at $y = -2$.\
            ![Vertical asymptote at x=3, horizontal asymptote at y=-2, negative for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/accd567f-answer-solution10c.png)

        d.  First manipulate the equation into the form $y = \dfrac{a}{b(x-h)^2}+k$. Using long division,

            |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- |
            |   |   |   |   |   |   | $-1$ |
            | $x^2 - 2x + 1$ |   | $-x^2$ | $+$ | $2x$ | $+$ | $2$ |
            |   | $-$ | $(-x^2$ | $+$ | $2x$ | $-$ | $1)$ |
            |   |   |   |   |   |   | $3$ |

            $y = -1 + \dfrac{3}{x^2-2x+1}$ so $y = \dfrac{3}{(x-1)^2}-1$.The graph of $y = \dfrac{-x^2+2x+2}{x^2-2x+1}$ can be obtained from the graph of $y = \dfrac{1}{x^2}$ by applying a vertical stretch from the $x$-axis by a factor of 3, followed by a horizontal translation 1 unit to the right and a vertical translation 1 unit down. The graph will have a vertical asymptote at $x = 1$ and a horizontal asymptote at $y = -1$.\
            ![Vertical asymptote at x=1, horizontal asymptote at y=-1, y gt -1 for all x in domain](../../../assets/cemc/advanced-functions-and-pre-calculus/8d7b5244-answer-solution10d.png)
