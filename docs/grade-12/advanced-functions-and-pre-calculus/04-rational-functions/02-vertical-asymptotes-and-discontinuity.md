---
title: "Vertical Asymptotes and Discontinuity"
source: "https://courseware.cemc.uwaterloo.ca/8/34/assignments/78"
course: "Advanced Functions and Pre-Calculus"
---

# Vertical Asymptotes and Discontinuity

## Lesson Part 1

### In This Module

Asymptotes play a key role in understanding the graph of a rational function.

<!-- -->

-   We will identify the vertical asymptotes and/or point(s) of discontinuity of a rational function.
-   We will study the behaviour of the rational function to the left and right side of the discontinuity.
-   We will introduce the language of limits to assist us in communicating our understanding of the behaviour of the function close to its vertical asymptotes.

In the subsequent module, we will discuss horizontal asymptotes and other end behaviour asymptotes. Once we have a good understanding of the behaviour of a rational function about its asymptotes, we can then move on to analysing and graphing various rational functions,

### Vertical Asymptotes

A rational function $y = \dfrac{g(x)}{h(x)},\ h(x) \neq 0$ will have a vertical asymptote at $x = a$ if $h(a) = 0$ and $g(a) \neq 0$, when the function is in simplest form.

What does this mean? I will try to clarify with the following two examples.

#### Example 1

Consider the function $f(x) = \dfrac{2x}{x - 5}$. We begin by identifying any inadmissible values of $x$.

The domain of the function is $\{x \mid x \neq 5,\ x \in \mathbb{R}\}$.

Observe that $f(5) = \dfrac{2(5)}{5 - 5} = \dfrac{10}{0}$ which is an undefined value. The function is undefined at $x=5$ and the graph of the function is discontinuous at $x = 5$.

What happens to the value of the function (the value of $y$) as the value of $x \rightarrow 5$?

This table shows, as $x$ approaches $5$ from the left, that is from numbers less than $5$, $y$ approaches a large negative value $(y \rightarrow -\infty)$.

| $x$ | $f(x)$ |
| --- | --- |
| $4$ | $-8$ |
| $4.5$ | $-18$ |
| $4.9$ | $-98$ |
| $4.99$ | $-998$ |
| $4.999$ | $-9998$ |

![](../../../assets/cemc/advanced-functions-and-pre-calculus/2a6a4b6c-verticalasymptotesex1_1.png)

This table shows, as $x$ approaches $5$ from the right, that is from numbers greater than $5$, $y$ approaches a large positive value $(y \rightarrow \infty)$.

| $x$ | $f(x)$ |
| --- | --- |
| $6$ | $12$ |
| $5.5$ | $22$ |
| $5.1$ | $102$ |
| $5.01$ | $1002$ |
| $5.001$ | $10\,002$ |

![](../../../assets/cemc/advanced-functions-and-pre-calculus/94ab476a-verticalasymptotesex1_2.png)

The function $f(x) = \dfrac{2x}{x - 5}$ has a vertical asymptote of $x = 5$. The graph of the function will approach, but never touch this line.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/9749e21b-verticalasymptotesex1_3.png)

## Lesson Part 2

### The Language of Limits

We can communicate this information using the language of limits. You are already familiar with the concept of approaching and the notation used. For example, we use the notation $x\rightarrow 5$ to indicate “$x$ approaches $5$”.

In our last example, we introduced the concept of “$x$ approaching $5$ from the left”. The notation used will have a raised negative sign following the $5$. That is, $x\rightarrow 5^-$. Think of this as “$5$ minus a small amount”. (For example, $4.9$ is close and to the left of $5$.)

The concept “$x$ approaches $5$ from the right” will have a raised positive sign following the $5$. That is, $x\rightarrow 5^+$. Again, think “$5$ plus a small amount”. (For example, $5.1$ is to the right of $5$.)

The following table gives a summary of the use of the three notations:

| **Concept** | **Notation** |
| --- | --- |
| $x$ approaches $5$ | $x\rightarrow 5$ |
| $x$ approaches $5$ from the left | $x\rightarrow 5^-$<br> (think $5$ substract a small amount) |
| $x$ approaches $5$ from the right | $x\rightarrow 5^+$<br> (think $5$ plus a small amount) |

In our example, when $x \rightarrow 5^-, y \rightarrow -\infty$. We can denote this by a limit, $\displaystyle\lim_{x \rightarrow 5^-}f(x) = -\infty$.

This means that $y$ will continue to decrease in value as $x$ gets closer and closer to $5$ from the left of $5$.

| $x$ | $f(x)$ |
| --- | --- |
| $4$ | $-8$ |
| $4.5$ | $-18$ |
| $4.9$ | $-98$ |
| $4.99$ | $-998$ |
| $4.999$ | $-9998$ |

Similarly, when $x \rightarrow 5^+, y \rightarrow \infty$. We can denote this by $\displaystyle \lim_{x \rightarrow 5^+}f(x) = \infty$.

This means that $y$ will continue to increase in value as $x$ gets closer and closer to $5$ from the right of $5$, as shown in the table.

| $x$ | $f(x)$ |
| --- | --- |
| $6$ | $12$ |
| $5.5$ | $22$ |
| $5.1$ | $102$ |
| $5.01$ | $1002$ |
| $5.001$ | $10\,002$ |

The concept of a limit, which is fundamental to calculus, is used when mathematicians are concerned with the behaviour of a function near a particular value of $x$ (or as $x \rightarrow \pm \infty$).

The following is the definition of a limit.

If the limit of a function, $y = f(x)$, as $x$ approaches $a$ is equal to $L$, then we write

$$
\displaystyle \lim_{x \rightarrow a}f(x) = L
$$

This means that $f(x)$ gets closer and closer to the value $L$, as $x$ gets closer and closer to the value $a$. That is, $y \rightarrow L$ as $x \rightarrow a$.

A limit provides information about how a function behaves **near**, not **at**, a specific value of $x$. This is a simplified definition of a limit, but sufficient for our purposes. We will use limits to help us communicate our understanding of the behaviour of the function nearest asymptotes and at its ends. Limits are studied in more depth in calculus.

It should also be mentioned that the $\displaystyle \lim_{x \rightarrow a}f(x)$ exists only when the left and right side limits exist and are equal.

In the first example, the left and right side limits, as $x \rightarrow 5$, do not exist.

For these limits to exist, $f(x)$ (that is, $y$) must approach a specific finite value when $x$ approaches $5$ from the left or right.

Since, in this case,

$$
\lim_{x \rightarrow 5^-}\dfrac{2x}{x - 5} = -\infty
$$

and

$$
\lim_{x \rightarrow 5^+} \dfrac{2x}{x - 5} = \infty
$$

$y$ continues to grow larger in a negative or positive direction.

It has unbounded behaviour. This type of behaviour happens at a vertical asymptote.

The $\displaystyle \lim_{x \rightarrow 5} \dfrac{2x}{x - 5}$ does not exist; however, the left and right side limits have allowed us to communicate the behaviour of the function at the vertical asymptote.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

#### Example 2

Determine the vertical asymptotes, if any, for the function $f(x) = \dfrac{-2x + 4}{x^2 - x - 2}$ and discuss the behaviour of the function near these asymptotes.

??? success "Solution"

    We start by factoring the denominator of the function to identify any restrictions on the value of $x$. By factoring the denominator, we can determine the restrictions on $x$.

    $$
    f(x) = \dfrac{-2x + 4}{(x + 1)(x - 2)}
    $$

    The domain of the function is $\{x \mid x \neq -1, 2,\ x \in \mathbb{R} \}$.

    We need to determine what the graph of the function is doing at $x=-1,\ 2$.

    $f(-1) = \dfrac{6}{0}$, an undefined value. This indicates that there is a vertical asymptote at $x = -1$: the denominator is $0$ at $x=-1$, but the numerator is not.

    What happens to the value of $f(x)$ as $x \rightarrow -1^{-}$ ?

    We can see from this table that $y \rightarrow \infty$ as $x \rightarrow -1^{-}$.

    Therefore,

    $$
    \lim_{x \rightarrow -1^{-}}f(x) = \infty
    $$

    | $x$ | $f(x)$ |
    | --- | --- |
    | $-2$ | $2$ |
    | $-1.5$ | $4$ |
    | $-1.1$ | $20$ |
    | $-1.01$ | $200$ |
    | $-1.001$ | $2000$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e067d4dc-verticalasymptotesex2_2.png)

    What happens to the value of $f(x)$ as $x \rightarrow -1^{+}$?

    Similarly, the this table shows that $y \rightarrow -\infty$ as $x \rightarrow -1^{+}$, so

    $$
    \lim_{x \rightarrow -1^+}f(x) = -\infty
    $$

    | $x$ | $f(x)$ |
    | --- | --- |
    | $0$ | $-2$ |
    | $-0.5$ | $-4$ |
    | $-0.9$ | $-20$ |
    | $-0.99$ | $-200$ |
    | $-0.999$ | $-2000$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/7c08a43d-verticalasymptotesex2_4.png)

    Thus,

    $$
    \lim_{x \rightarrow -1^-}\dfrac{-2x + 4}{x^2 - x - 2} = \infty
    $$

    and

    $$
    \lim_{x \rightarrow -1^+}\dfrac{-2x + 4}{x^2 - x - 2} = -\infty
    $$

    So the limit $\displaystyle \lim_{x \rightarrow -1}\dfrac{-2x + 4}{x^2 - x - 2}$ does not exist.

    This unbounded behaviour of the function, to the left and right of $-1$, supports the fact that a vertical asymptote occurs at $x = -1$.

    What happens at $x=2$?

    Note that $f(2) = \dfrac{-2(2) + 4}{2^2 - 2 - 2} = \dfrac{0}{0}$. This value $\dfrac{0}{0}$ is said to be indeterminate, as opposed to undefined. Indeterminate form will be treated in more detail in calculus.

    Since the polynomials in both the numerator and denominator are $0$ at $x = 2$, $x - 2$ must be a factor of both the numerator and denominator (by factor theorem). Therefore, the equation of the function can be simplified.

    Before simplifying, let's first study the behaviour of the function $f(x) = \dfrac{-2x + 4}{x^2 - x - 2}$ as $x \rightarrow 2$.

    We can see from this table that $y \rightarrow -0.\overline{6}$ or $-\dfrac{2}{3}$ as $x \rightarrow 2^{-}$, that is,

    $$
    \displaystyle \lim_{x \rightarrow 2^{-}}f(x) = -\frac{2}{3}
    $$

    | $x$ | $f(x)$ |
    | --- | --- |
    | $1$ | $-1$ |
    | $1.5$ | $-0.8$ |
    | $1.9$ | $-0.688965$ |
    | $1.99$ | $-0.6688963$ |
    | $1.999$ | $-0.666889$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/ea83ee5c-verticalasymptotesex2_6.png)

    Similarly, $y \rightarrow -0.\overline{6}$ or $-\dfrac{2}{3}$ as $x \rightarrow 2^{+}$, that is,

    $$
    \lim_{x \rightarrow 2^{+}}f(x) = -\frac{2}{3}
    $$

    | $x$ | $f(x)$ |
    | --- | --- |
    | $3$ | $-0.5$ |
    | $2.5$ | $-0.5714286$ |
    | $2.1$ | $-0.6451613$ |
    | $2.01$ | $-0.6644518$ |
    | $2.001$ | $-0.6664445$ |

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/759dbaee-verticalasymptotesex2_7.png)

    Thus, the left and right hand limits exist and are equal. So,

    $$
    \lim_{x \rightarrow 2^{-}}~f(x) = \lim_{x \rightarrow 2^{+}}f(x) = -\dfrac{2}{3}
    $$

    So the limit of $f(x)$ as $x \rightarrow 2$ exists and is $-\dfrac{2}{3}$. Therefore,

    $$
    \lim_{x \rightarrow 2} \dfrac{-2x + 4}{(x + 1)(x - 2)} = -\dfrac{2}{3}
    $$

    This indicates that there is a point of discontinuity (a hole) at $x = 2$, and not a vertical asymptote. The curve will approach $\left(2, -\frac{2}{3} \right)$ as the value of $x$ approaches $2$. However, the function is not defined at $x = 2$.

    An open point on the graph is used to indicate the discontinuity at $x = 2$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/b3fc3325-verticalasymptotesex2_8.png)

    Algebraically, the equation of the function simplifies. We can remove the common factor $x-2$ from the numerator and denominator:

    $$
    \begin{align*}f(x) &= \dfrac{-2x + 4}{x^2 - x - 2} \\&= \dfrac{-2(x - 2)}{(x + 1)(x - 2)}\\f(x) & = \dfrac{-2}{x + 1}, \ x \neq -1, 2\end{align*}
    $$

    The graph of $f(x)=\dfrac{-2x + 4}{x^2 - x - 2}$ is the same as the graph $y = \dfrac{-2}{x + 1}$ everywhere except at the point $\left(2, -\frac{2}{3} \right)$, where $f(x)$ has a hole, or point of discontinuity, since the function maintains the restriction $x \neq 2$ after simplification. Note that both $f(x)$ and $y$ have the vertical asymptote at $x=-1$.

    Note also that using the simplified equation and ignoring the restriction $x \neq 2$, $f(2) = \dfrac{-2}{2 + 1}=-\dfrac{2}{3}$, the $y$-coordinate of the point of discontinuity. This rational function has a horizontal asymptote of $y=0$. We will discuss horizontal asymptotes and the behavior of a function near its horizontal asymptote in the next module on end behavior asymptotes.

### Check Your Understanding B and C

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Examples

#### Example 3 — Part A

Determine, with support, an equation for each rational function of the form $y = \dfrac{g(x)}{h(x)}$ that satisfy the given conditions:

<!-- -->

i.  A hole exists at $(4, -2)$ and
ii. a vertical asymptote occurs at $x = 0$.

??? success "Solution"

    For a hole to exist at $x = 4$, we need $g(4) = 0$ and $h(4) = 0$, so $x - 4$ is a factor of both the numerator and the denominator.

    For a vertical asymptote to exist at $x = 0$, then $h(0) = 0$ and $g(0) \neq 0$, so $x$ is a factor of the denominator, but not the numerator.

    A function which satisfies these conditions is of the form

    $$
    f(x) = \dfrac{k(x - 4)}{x(x - 4)},\ \text{where } k\neq 0,\ k \in \mathbb{R}, \text{ and } x \neq 0,\ 4
    $$

    We must determine the value of $k$ such that the hole is located at $(4, -2)$. The equation we have for $f(x)$ can be simplified:

    $$
    f(x) = \dfrac{k(x - 4)}{x(x - 4)} = \dfrac{k}{x},\ x \neq 0, 4,\ k \in \mathbb{R}
    $$

    The graph of the function, $g(x) = \dfrac{k}{x},\ x \neq 0$ is identical to the graph of $f(x)$, with the exception of the hole at $(4, -2)$.

    Using $g(4) = -2$, we can determine the value of $k$ that will place the hole at the correct location.

    Here, $\dfrac{k}{4} = -2$ and $k = -8$. Thus,

    $$
    f(x) = \dfrac{-8(x - 4)}{x(x - 4)} ,\ x\neq 0, 4
    $$

    is a function that has a hole at $(4,-2)$ and a vertical asymptote at $x=0$.

    Therefore, a function with a hole at $(4,-2)$ and vertical asymptote of $x=0$ is $f(x)=\dfrac{-8x+32}{x^2-4x}$.

#### Example 3 — Part B

Determine, with support, an equation for each rational function of the form $y = \dfrac{g(x)}{h(x)}$ that satisfy the given conditions:

<!-- -->

1.  $g(-3) = 0$ and $h(-3) = 0$, but
2.  a vertical asymptote occurs at $x = -3$.

??? success "Solution"

    Given $g(-3) = 0$ and $h(-3) = 0$, then $x + 3$ must be a factor of the numerator and denominator.

    However, a vertical asymptote exists at $x = -3$.

    This means that $h(-3) = 0$ and $g(-3) \neq 0$ when the function is in simplest form.

    For this to happen, $x + 3$ must be a factor of multiplicity $2$ or greater in the denominator (at least two factors of $x + 3$), and of lesser multiplicity (but at least $1$) in the numerator.

    One such function is given by $f(x) = \dfrac{x + 3}{(x + 3)^2} = \dfrac{x + 3}{x^2 + 6x + 9},\ x \neq -3$.

    When this equation is simplified to $y = \dfrac{1}{x + 3},\ x \neq -3$, the indeterminate form $\left( \dfrac{0}{0} \right)$ of the equation at $x = -3$ is lost, but the graph of the function remains the same.

    This simplified equation is not a valid solution to this problem as it does not satisfy the first condition. Therefore, the solution is $f(x)$ in unsimplified form.

    Therefore, the function $f(x) = \dfrac{x + 3}{x^2 + 6x + 9},\ x \neq 3$ is indeterminate in form at $x = -3$, but has a vertical asymptote at $x = -3$.

    In both situations, other solutions can be generated by using $y = kf(x),\ k \in \mathbb{R},\ k \neq 0$.

    As well, there are other, more complicated, rational functions that would satisfy the given conditions.

### Summary

For a rational function $y = \dfrac{g(x)}{h(x)}, h(x) \neq 0$:

<!-- -->

-   The function will be discontinuous at $x = a$ if $h(a) = 0$.
-   The function has a vertical asymptote at $x = a$ if $h(a) = 0$ and $g(a) \neq 0$, when the function is in simplest form.
-   If $h(a) = 0$ and $g(a) = 0$ for some value of $a \in \mathbb{R}$, then $x - a$ is a factor of the numerator and denominator of the function, and a point of discontinuity (a hole) may occur at $x = a$. To verify this, express the function in simplified form and then determine if it generates a single point of discontinuity, or a vertical asymptote.
-   Since the value of a limit provides information near, but not at, a specific value of $x$, limits are often used to analyze a function near its asymptotes.

We will continue our study of asymptotes in the next module with discussion of end-behavior asymptotes, horizontal, and oblique.

## Exercises

1.  The rational function $f(x) = \dfrac{2x}{x-4}$ has a vertical asymptote at $x = 4$.

    <!-- -->

    a.  Support this statement using a table of values. Investigate the behaviour of the function as $x$ approaches $4$ from the left $(x\rightarrow4^-)$ and as $x$ approaches $4$ from the right $(x \rightarrow 4^+)$. What happens to the value of $y$ in each situation?
    b.  Support this statement algebraically by discussing the value of the numerator and denominator of the function at $x = 4$.

2.  The rational function $f(x) = \dfrac{-3x-6}{2x+4}$ has a hole in its graph at $x = -2$.

    <!-- -->

    a.  Support this statement using a table of values. Investigate the behaviour of the function as $x$ approaches $-2$ from the left $(x\rightarrow-2^-)$ and as $x$ approaches $-2$ from the right $(x \rightarrow -2^+)$. What happens to the value of $y$ in each situation?
    b.  Support this statement algebraically by discussing the value of the numerator and denominator of the function at $x = -2$.
    c.  What are the exact coordinates of the hole?

3.  Consider the rational function $f(x) = \dfrac{-3x^2-15x-18}{x^2+x-2}$.

    <!-- -->

    a.  Explain why the function is discontinuous at $x = -2$ and $x = 1$.
    b.  Using a table of values, investigate the behaviour of the function near $x = -2$ and $x = 1$.
    c.  Based on your findings in part (b) describe the behaviour of the graph of the function at $x = -2$ and $x = 1$.
    d.  How can the behaviour of the graph of $f(x)$ at $x=-2$ and $x=1$ be determined algebraically using the equation?

4.  Given $a \neq b, a, b \in \mathbb{R}$, discuss the similarities and differences, if any, in the discontinuities of the graphs of the following pairs of functions:

    <!-- -->

    a.  $f(x) = \dfrac{(x-a)(x-b)}{x-b}$ and $g(x) = x-a$
    b.  $f(x) = \dfrac{(x-a)(x-b)}{(x-b)^2}$ and $g(x) = \dfrac{x-a}{x-b}$
    c.  $f(x) = \dfrac{(x-b)^2}{(x-a)(x-b)}$ and $g(x) = \dfrac{x-b}{x-a}$

5.  State the domain of each function, then determine the equation of any vertical asymptotes and/or coordinates of any holes in the graph of the function.

    <!-- -->

    a.  $f(x) = \dfrac{2x}{x-3}$
    b.  $f(x) = \dfrac{2x^2+x}{x^2-5x+6}$
    c.  $f(x) = \dfrac{3x^2-21x}{6x^2-39x-21}$
    d.  $f(x) = \dfrac{x^3+x}{6x^3+x^2-x}$
    e.  $f(x) = \dfrac{x^3-x}{2x^3+9x^2+13x+6}$

6.  For each rational function, identify any vertical asymptote(s) and discuss the behaviour of the function near these asymptote(s).

    <!-- -->

    a.  $f(x) = \dfrac{-x}{x-4}$
    b.  $f(x) = \dfrac{-3x+1}{2x+5}$
    c.  $f(x) = \dfrac{x^2}{x^2-9}$

7.  Based on your understanding of vertical asymptotes and holes, choose the most appropriate graph for each equation below. Support your choice.

    <!-- -->

    a.  $f(x) = \dfrac{x-3}{x^2-3x}$
    b.  $g(x) = \dfrac{x^2+3x}{x^2+9}$
    c.  $h(x) = \dfrac{-3}{x+3}$
    d.  $p(x) = \dfrac{3x}{x^2+3x}$
    e.  $q(x) = \dfrac{x+3}{x^2-9}$
    f.  $r(x) = \dfrac{3x+9}{x^2+6x+9}$

    I.\
    ![Vertical asymptote at x=3, hole at (-3, -1/3), positive for x3, negative for x3](../../../assets/cemc/advanced-functions-and-pre-calculus/e06b10df-exercise-answer7e.png)

    II.\
    ![Vertical asymptote at x=0, hole at (3, 1/3), positive for x0, negative for x0](../../../assets/cemc/advanced-functions-and-pre-calculus/348ff47c-exercise-answer7a.png)

    III.\
    ![Vertical asymptote at x=-3, hole at (0, 1), positive for x3, negative for x3](../../../assets/cemc/advanced-functions-and-pre-calculus/58e565d8-exercise-answer7d.png)

    IV.\
    ![Vertical asymptote at x=-3, positive for x3, negative for x3](../../../assets/cemc/advanced-functions-and-pre-calculus/7a1b0aac-exercise-answer7f.png)

    V.\
    ![No vertical asymptotes or holes, function passes through origin](../../../assets/cemc/advanced-functions-and-pre-calculus/b1066e05-exercise-answer7b.png)

    VI.\
    ![Vertical asymptote at x=-3, positive for x3, negative for x3](../../../assets/cemc/advanced-functions-and-pre-calculus/aab7a022-exercise-answer7c.png)

8.  Determine, with support, an equation for a rational function of the form $y = \dfrac{g(x)}{h(x)}$ that satisfies the given conditions.

    <!-- -->

    a.  Vertical asymptotes of $x = -1$ and $x = 3$
    b.  Vertical asymptotes of $x = -2$ and $x = \frac{-1}{2}$ and a $y$-intercept of $\frac{3}{2}$
    c.  A hole at $(\frac{1}{3},-2)$ and a vertical asymptote of $x = 1$
    d.  $g(2) = 0$ and $h(2) = 0$, a vertical asymptote of $x = 2$ and a hole at $(\frac{1}{5},\frac{5}{6})$

9.  Determine an equation for the rational function shown in the graph below.

    ![Quadratic, opening down, vertex at (0,4), holes at (-1, 3), (2, 0)](../../../assets/cemc/advanced-functions-and-pre-calculus/3a0ba848-exercise-answer9.png)

??? success "Answers"

    1.  Tables may vary.

        <!-- -->

        a.  Approaching $4$ from the left:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $3$ | $-6$ |
            | $3.5$ | $-14$ |
            | $3.9$ | $-78$ |
            | $3.99$ | $-798$ |
            | $3.999$ | $-7998$ |

            Approaching $4$ from the right:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $5$ | $10$ |
            | $4.5$ | $18$ |
            | $4.1$ | $82$ |
            | $4.01$ | $802$ |
            | $4.001$ | $8002$ |

            When $x \rightarrow 4^-$, $y \rightarrow -\infty$ and when $x \rightarrow 4^+$, $y \rightarrow \infty$. So $\displaystyle \lim_{x \rightarrow 4^-} ~ \dfrac{2x}{x - 4} = -\infty$ and $\displaystyle \lim_{x \rightarrow 4^+} ~ \dfrac{2x}{x - 4} = \infty$ and a vertical asymptote exists at $x = 4$.

        b.  When $x = 4$; $2x \neq 0$ and $x-4 = 0$. Thus the function has a vertical asymptote of $x = 4$.

    2.  <!-- -->

        a.  Approaching $-2$ from the left:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $-3$ | $-1.5$ |
            | $-2.5$ | $-1.5$ |
            | $-2.1$ | $-1.5$ |
            | $-2.01$ | $-1.5$ |
            | $-2.001$ | $-1.5$ |

            Approaching $-2$ from the right:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $-1$ | $-1.5$ |
            | $-1.5$ | $-1.5$ |
            | $-1.9$ | $-1.5$ |
            | $-1.99$ | $-1.5$ |
            | $-1.999$ | $-1.5$ |

            The $y$ value remains unchanged as the value of $x$ approaches $-2$ from the left and from the right. When $x \rightarrow -2^-$, $y \rightarrow -\frac{3}{2}$ and when $x \rightarrow -2^+$, $y \rightarrow -\frac{3}{2}$. That is, $\displaystyle \lim_{x \rightarrow -2^-} ~ \dfrac{-3x - 6}{2x + 4} = -\frac{3}{2}$ and $\displaystyle \lim_{x \rightarrow -2^+} ~ \dfrac{-3x - 6}{2x + 4} = -\frac{3}{2}$. However $f(x)$ is not defined when $x=-2$. Therefore, there is a hole at $x= -2$, not a vertical asymptote.

        b.  When $x = -2$, $-3x-6 = 0$ and $2x+4 = 0$. $f(x)= \dfrac{-3x - 6}{2x + 4}$ can be simplified to $f(x) = -\frac{3}{2}, x \neq -2$, so a hole occurs at $x = -2$.

        c.  The coordinates of the hole are $\left( -2, -\frac{3}{2} \right)$.

    3.  <!-- -->

        a.  The function is undefined when the denominator, $x^2 + x - 2$, equals $0$. This occurs when $x = -2, 1$. Therefore the function is discontinuous at $x = -2, 1$.

        b.  Approaching $1$ from the left:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $0$ | $9$ |
            | $0.5$ | $21$ |
            | $0.9$ | $117$ |
            | $0.99$ | $1197$ |
            | $0.999$ | $11997$ |

            Approaching $1$ from the right:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $2$ | $-15$ |
            | $1.5$ | $-27$ |
            | $1.1$ | $-123$ |
            | $1.01$ | $-1203$ |
            | $1.001$ | $-12003$ |

            From these tables, as $x \rightarrow 1^-$, $y \rightarrow \infty$ and as $x \rightarrow 1^+$, $y \rightarrow -\infty$. That is, $\displaystyle \lim_{x \rightarrow 1^-} ~ \dfrac{-3x^2 - 15x - 18}{x^2 + x - 2} = \infty$, $\displaystyle \lim_{x \rightarrow 1^+} ~ \dfrac{-3x^2 - 15x - 18}{x^2 + x - 2} = -\infty$.

            Approaching $-2$ from the left:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $-3$ | $0$ |
            | $-2.5$ | $0.4286$ |
            | $-2.1$ | $0.8709$ |
            | $-2.01$ | $0.9867$ |
            | $-2.001$ | $0.9987$ |

            Approaching $-2$ from the right:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $-1$ | $3$ |
            | $-1.5$ | $1.8$ |
            | $-1.9$ | $1.1379$ |
            | $-1.99$ | $1.0133$ |
            | $-1.999$ | $1.0013$ |

            From these tables, as $x \rightarrow -2^-$, $y \rightarrow 1$ and as $x \rightarrow -2^+$, $y \rightarrow 1$. That is, $\displaystyle \lim_{x \rightarrow -2-} ~ \dfrac{-3x^2 - 15x - 18}{x^2 + x - 2} = 1$ and $\displaystyle \lim_{x \rightarrow -2+} ~ \dfrac{-3x^2 - 15x - 18}{x^2 + x - 2} = 1$.

        c.  The function has a vertical asymptote of $x = 1$ and a hole at $(-2, 1)$.

        d.  For $f(x) = \dfrac{-3x^2 - 15x - 18}{x^2 + x - 2}, x \neq -2,1$;

            $f(-2)=\dfrac{0}{0}$ so $x-2$ is a factor of both the numerator and denominator. Therefore, the function can be simplified to $f(x) =\dfrac{-3(x + 3)(x+2)}{(x - 1)(x+2)} = \dfrac{-3(x + 3)}{x - 1}$, $x \neq -2, 1$. Since the denominator of the function expressed in simplest form is not equal to zero at $x = -2$, a hole occurs at $x = -2$. Substituting $x = -2$ into the simplified equation produces $1$, the $y$-coordinate of the hole.

            At $x = 1$, $-3(x + 3) \neq 0$ but $x - 1 = 0$, so function has a vertical asymptote.

    4.  <!-- -->

        a.  $f(x) = \dfrac{(x-a)(x-b)}{(x-b}$ has a hole at $(b, b-a)$. $g(x) = x-a$ is continuous.
        b.  Both functions have a vertical asymptote of $x = b$.
        c.  $f(x) = \dfrac{(x-b)^2}{(x-a)(x-b)}$ has a hole at $(b, 0)$ but $g(x) = \dfrac{x-b}{x-a}$ does not. Both functions have a vertical asymptote of $x = a$.

    5.  <!-- -->

        a.  $f(x) = \dfrac{2x}{x-3}$, Domain: $\{ x \mid x \neq 3, x\in\mathbb{R} \}$, Vertical Asymptotes: $x = 3$, Holes: none
        b.  $f(x) = \dfrac{x(2x+1)}{(x-2)(x-3)}$, Domain: $\{ x \mid x \neq 2, 3, x\in\mathbb{R} \}$, Vertical Asymptotes: $x = 2, x = 3$, Holes: none
        c.  $f(x) = \dfrac{3x(x-7)}{3(2x+1)(x-7)}$, Domain: $\{ x \mid x \neq -\frac{1}{2}, 7, x\in\mathbb{R} \}$, Vertical Asymptotes: $x = -\frac{1}{2}$, Holes: $\left(7,\frac{7}{15}\right)$
        d.  $f(x) = \dfrac{x(x^2+1)}{x(2x+1)(3x-1)}$, Domain: $\{ x \mid x \neq -\frac{1}{2}, 0, \frac{1}{3}, x\in\mathbb{R} \}$, Vertical Asymptotes: $x = -\frac{1}{2}, x = \frac{1}{3}$, Holes: $(0,-1)$
        e.  $f(x) = \dfrac{x(x-1)(x+1)}{(x+1)(2x+3)(x+2)}$, Domain: $\{ x \mid x \neq -2, -\frac{3}{2}, -1, x\in\mathbb{R} \}$, Vertical Asymptotes: $x = -2, x = -\frac{3}{2}$, Holes: $(-1,2)$

    6.  <!-- -->

        a.  VA: $x = 4$, $y \to \infty$ as $x \to 4^-$ and $y \to -\infty$ as $x \to 4^+$
        b.  VA: $x = -\frac{5}{2}$, $y \to -\infty$ as $x \to -\frac{5}{2}^-$ and $y \to \infty$ as $x \to -\frac{5}{2}^+$
        c.  VA: $x = -3$ and $x = 3$, $y \to \infty$ as $x \to -3^-$ and $y \to -\infty$ as $x \to -3^+$, $y \to -\infty$ as $x \to 3^-$ and $y \to \infty$ as $x \to 3^+$

    7.  <!-- -->

        a.  II
        b.  V
        c.  VI
        d.  III
        e.  I
        f.  IV

    8.  Answers may vary.

        <!-- -->

        a.  $y = \dfrac{1}{(x+1)(x-3)}$
        b.  $y = \dfrac{3}{(x+2)(2x+1)}$
        c.  $y = \dfrac{4(3x-1)}{3(x-1)(3x-1)}$
        d.  $y = \dfrac{-3(5x-1)(x-2)}{2(5x-1)(x-2)^2}$

    9.  Answers may vary; one possible equation is $y = \dfrac{(-x^2 + 4)(x + 1)(x - 2)}{(x + 1)(x - 2)}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Approaching $-2$ from the left:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $-3$ | $-1.5$ |
            | $-2.5$ | $-1.5$ |
            | $-2.1$ | $-1.5$ |
            | $-2.01$ | $-1.5$ |
            | $-2.001$ | $-1.5$ |

            Approaching $-2$ from the right:

            |   |   |
            | --- | --- |
            | $x$ | $f(x)$ |
            | $-1$ | $-1.5$ |
            | $-1.5$ | $-1.5$ |
            | $-1.9$ | $-1.5$ |
            | $-1.99$ | $-1.5$ |
            | $-1.999$ | $-1.5$ |

            From the tables, when $x \rightarrow -2^-$, $y \rightarrow -\frac{3}{2}$ and when $x \rightarrow -2^+$, $y \rightarrow -\frac{3}{2}$. That is, $\displaystyle \lim_{x \rightarrow -2^-} ~ \dfrac{-3x - 6}{2x + 4} = -\frac{3}{2}$ and $\displaystyle \lim_{x \rightarrow -2^+} ~ \dfrac{-3x - 6}{2x + 4} =-\frac{3}{2}$ so a hole exists at $(-2, -\frac{3}{2})$.

        b.  $f(-2)= \dfrac{0}{0}$ so $(x+2)$ is a factor of both the numerator and denominator, and a hole may occur at $x = -2$. $f(x) = \dfrac{-3x-6}{2x+4} = \dfrac{-3(x+2)}{2(x+2)}$. The equation of the function can be simplified to $f(x) = -\frac{3}{2}, x\neq -2$. Since this function is not defined at $x = -2$, and the denominator of the simplified form is not zero at $x = -2$, a hole occurs at $x = -2$.

        c.  We can see from the tables of values and the simplified equation, $f(x) = -\frac{3}{2}, x\neq -2$, that the $y$-coordinate of the hole is $y = -\frac{3}{2}$ so the exact position of the hole is $\left(-2,-\frac{3}{2}\right)$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The graphs of the functions are identical except that $f(x) = \dfrac{(x-a)(x-b)}{x-b}$ has a hole at $(b, b-a)$. The function $y = f(x)$ is undefined when $x = b$. Since $x-b$ is a factor of both numerator and denominator, the equation of the function can be simplified to $f(x) = x-a, x \neq b$. The function $g(x) = x-a$ is a linear function with no restrictions on $x$.
        b.  The graphs of the functions are identical. The equation of the function, $f(x) = \dfrac{(x-a)(x-b)}{(x-b)^2}$, can be simplified to $f(x) = \dfrac{x-a}{x-b}, x\neq b$, and the equation of the second function, with necessary restrictions, is $g(x) = \dfrac{x-a}{x-b}, x\neq b$. Both functions have a vertical asymptote of $x = b$.
        c.  The graphs of the functions are identical except that $f(x) = \dfrac{(x-b)^2}{(x-a)(x-b)}$ has a hole at $(b, 0)$. The function $y = f(x)$ is undefined when $x = a$ and $x = b$. Since $x - b$ is a factor of both numerator and denominator, the equation of the function can be simplified to $f(x) = \dfrac{x - b}{x - a}, x \neq a, b$. The function $g(x) = \dfrac{x - b}{x - a}$ has only the restriction $x \neq a$. Both functions have a vertical asymptote of $x = a$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  $f(4) = \frac{-4}{0}$, so the function has a vertical asymptote of $x = 4$.

            To establish the behaviour of the function to the left of $x = 4$, determine the sign of $f(3.99)$. $f(3.99)$ is positive, so $y \to \infty$ as $x \to 4^-$. That is, $\displaystyle \displaystyle \lim_{x \to 4^-} \dfrac{-x}{x-4} = \infty$.

            To establish the behaviour of the function to the right of $x = 4$, determine the sign of $f(4.01)$. $f(4.01)$ is negative, so $y \to -\infty$ as $x \to 4^+$. That is, $\displaystyle \displaystyle \lim_{x \to 4^+} \dfrac{-x}{x-4} = -\infty$.

        b.  $f(-\frac{5}{2}) = \frac{17/2}{0}$, so the function has a vertical asymptote of $x = -\frac{5}{2}$.

            To establish the behaviour of the function to the left of $x = -\frac{5}{2}$ determine the sign of $f(-2.51)$. $f(-2.51)$ is negative, so $y \to -\infty$ as $x \to -\frac{5}{2}^-$. That is, $\displaystyle \lim_{x \to -\frac{5}{2}^-} \dfrac{-3x+1}{2x+5} = -\infty$.

            To establish the behaviour of the function to the right of $x = -\frac{5}{2}$ determine the sign of $f(-2.49)$. $f(-2.49)$ is positive, so $y \to \infty$ as $x \to -\frac{5}{2}^+$. That is, $\displaystyle \lim_{x \to -\frac{5}{2}^+} \dfrac{-3x+1}{2x+5} = \infty$.

        c.  $f(3) = \frac{9}{0}$ and $f(-3) = \frac{9}{0}$, so the function has vertical asymptotes of $x = -3$ and $x = 3$.

            To establish the behaviour of the function to the left of $x = -3$ determine the sign of $f(-3.01)$. $f(-3.01)$ is positive , so $y \to \infty$ as $x \to -3^-$. That is, $\displaystyle \lim_{x \to -3^-} \dfrac{x^2}{x^2-9} = \infty$.

            To establish the behaviour of the function to the right of $x = -3$ determine the sign of $f(-2.99)$. $f(-2.99)$ is negative, so $y \to -\infty$ as $x \to -3^+$. That is, $\displaystyle \lim_{x \to -3^+} \dfrac{x^2}{x^2-9} = -\infty$.

            To establish the behaviour of the function to the left of $x = 3$ determine the sign of $f(2.99)$. $f(2.99)$ is negative , so $y \to -\infty$ as $x \to 3^-$. That is, $\displaystyle \lim_{x \to 3^-} \dfrac{x^2}{x^2-9} = -\infty$.

            To establish the behaviour of the function to the right of $x = 3$ determine the sign of $f(3.01)$. $f(3.01)$ is positive, so $y \to \infty$ as $x \to 3^+$. That is, $\displaystyle \lim_{x \to 3^+} \dfrac{x^2}{x^2-9} = \infty$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Since the vertical asymptotes of the function, $y = \dfrac{g(x)}{h(x)}$, are $x = -1$ and $x = 3$, $(x+1)$ and $(x-3)$ are factors of $h(x)$, but not $g(x)$, when the function is expressed in simplest terms. Working with a funtion in simplest form we have $y = \frac{g(x)}{(x+1)(x-3)}$.

            To ensure that there are no holes in this function, we can allow any polynomial for $g(x)$ as long as $(x+1)$ and $(x-3)$ are not factors of $g(x)$. For simplicity, choose $g(x) = 1$. Thus $y = \dfrac{1}{(x+1)(x-3)}$.

            Note: If the function is not expressed in simplest form the multiplicity of the factors $(x+1)$ and $(x-3)$ in the numerator must be less than the multiplicity of these factors in the denominator.

            For example: $y = \dfrac{(x+1)(x-3)^2}{(x+1)^2 (x-3)^3}$ would also satisfy this situation.

        b.  Since the vertical asymptotes of the function, $y = \dfrac{g(x)}{h(x)}$, are $x = -2$ and $x = -\frac{1}{2}$, $(x+2)$ and $(2x+1)$ are factors of $h(x)$, but not $g(x)$, when the function is expressed in simplest form. Working with a function in simplest form we have $y = \dfrac{g(x)}{(x+2)(2x+1)}$.

            To ensure that there are no holes in this function, we can allow any polynomial for $g(x)$ as long as $(x+2)$ and $(2x+1)$ are not factors of $g(x)$. For simplicity, choose $g(x) = k, k \neq 0, k \in \mathbb{R}$. Thus $y = \dfrac{k}{(x+2)(2x+1)}$.

            To find $k$, the $y$-intercept, $(0, \frac{3}{2})$, must satisfy the equation:

            $$
            \begin{align*} \frac{3}{2}& = \frac{k}{(0+2)(2(0)+1)}\\ \frac{3}{2}& = \frac{k}{2}\\ \therefore k & = 3\\ \therefore y& = \frac{3}{(x+2)(2x+1)} \end{align*}
            $$

        c.  Since the function, $y = \dfrac{g(x)}{h(x)}$ has a hole at $(\frac{1}{3},-2)$ , then $g(\frac{1}{3}) = 0$ and $h(\frac{1}{3}) = 0$. Therefore, $(3x-1)$ is a factor of both $g(x)$ and $h(x)$.

            A vertical asymptote of $x = 1$ means $(x-1)$ is a factor of $h(x)$, but not $g(x)$, when the function is expressed in simplest form. We have $y = \dfrac{n(3x-1)}{(x-1)(3x-1)}$, where $n \neq 0, n \in \mathbb{R}$, which in simplest form is $y = \dfrac{n}{x-1}$, $x \neq \frac{1}{3}, 1$. To determine the value of $n$, use the coordinates of the hole and the simplified equation of the function, $y = \dfrac{n}{x-1}$:

            $$
            \begin{align*} -2& = \frac{n}{\frac{1}{3}-1}\\ -2& = \frac{n}{-\frac{2}{3}}\\ -2& = \frac{-3n}{2}\\ \therefore n& = \frac{4}{3}\\ \therefore y& = \frac{4(3x-1)}{3(x-1)(3x-1)} \end{align*}
            $$

        d.  For the function, $y = \dfrac{g(x)}{h(x)}$, $g(2) = 0$ and $h(2) = 0$, thus $(x-2)$ must be a factor of both $g(x)$ and $h(x)$. However, since a vertical asymptote occurs at $x = 2$, then the factor of $(x-2)$ in $h(x)$ must have a higher degree than the factor of $(x-2)$ in $g(x)$.

            For simplicity, choose the factor $(x-2)$ to have multiplicity $1$ in the numerator and multiplicity $2$ in the denominator. Since there is a hole at $(\frac{1}{5},\frac{5}{6})$, $(5x-1)$ must also be a factor of $g(x)$ and $h(x)$. So, $y = \dfrac{n(5x-1)(x-2)}{(5x-1)(x-2)^2}$ where $n \neq 0, n \in \mathbb{R}$.

            To determine the value of $n$, use the coordinates of the hole and the simplified equation of the function, $y = \dfrac{n}{x-2}$.

            $$
            \begin{align*} \frac{5}{6}& = \frac{n}{\frac{1}{5}-2}\\ \frac{5}{6}& = \frac{n}{-\frac{9}{5}}\\ \frac{5}{6}& = \frac{-5n}{9}\\ \therefore n& = -\frac{3}{2}\\ \therefore y& = \frac{-3(5x-1)(x-2)}{2(5x-1)(x-2)^2} \end{align*}
            $$

    9.  There is no solution provided for this question.
