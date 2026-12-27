---
title: "Introduction to Polynomial Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/43/assignments/114"
course: "Advanced Functions and Pre-Calculus"
---

# Introduction to Polynomial Functions

## Lesson Part 1

### In This Module

<!-- -->

-   We will review and introduce terminology that will be used throughout the Polynomial Functions unit.
-   We will explore the behaviour of the graphs of two simple polynomial functions, $y=x^3$ and $y=x^4$.

### Polynomials

We will begin with a definition of a polynomial.

A polynomial is a mathematical expression constructed by the sum and/or difference of algebraic terms. Each term consists of variable factors raised to non-negative integer exponents and multiplied by real numerical coefficients.

We will give meaning to this definition by considering a couple of examples.

Consider

$$
-\frac{2}{3}x^3y^2z - \sqrt{5}x^2y + \frac{x}{2} + \pi
$$

This is a polynomial, although not a typical one.

<!-- -->

-   The coefficients are all real values. In the first term, $-\frac{2}{3}x^3y^2z$, the coefficient is $-\frac{2}{3}$. In the second term, $-\sqrt{5}x^2y$, the coefficient is $-\sqrt{5}$. The coefficient of the third term, $\frac{x}{2}$, is actually $\frac{1}{2}$, and the last term, $\pi$, the coefficient is $\pi$.
-   The exponents of the variable factors are all non-negative integers. Note that the last term is a constant, which is allowed by the definition. It has zero variable factors and can, for example, be expressed as $\pi = \pi x^0$.

However,

$$
2xy^{-1} + \frac{4}{y^2} + \sqrt{x}
$$

is not a polynomial for several reasons.

<!-- -->

-   The variables have negative exponents. In the first term, $y$ is to the exponent $-1$. In the second term, $\frac{4}{y^2}$ is, in fact, $4y^{-2}$.
-   The variables have fractional exponents. The last term, $\sqrt{x} = x^{\frac{1}{2}}$.

### Degree of Polynomial

The degree of a term of a polynomial is determined by the number of variable factors in the term, and can be calculated by adding the variable exponents in the term.

For instance, if we return to our first example, which was the polynomial

$$
-\frac{2}{3}x^3y^2z - \sqrt{5}x^2y + \frac{x}{2} + \pi
$$

Our first term, $-\frac{2}{3}\color{BrickRed}{x^3y^2z^1}$, is of degree $6$. We can add the exponents of the $x$, the $y$, and the $z$: $3 + 2 + 1$.\
The second term, $-\sqrt{5}\color{BrickRed}{x^2y^1}$, is of degree $3$.\
The third term, $\frac{\color{BrickRed}{x^1}}{2}$, is of degree $1$, and the final term, $\pi\color{BrickRed}{x^0}$, is of degree $0$.

Terms of degree $0$ are called constants.

### Polynomial Functions

Our focus for this unit will be polynomial functions and the related polynomial equations.

A polynomial function is a function whose equation is defined by a polynomial in one variable. The general form of a polynomial function is

$$
f(x) = a_n x^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0
$$

where the numerical coefficients $a_0, a_1, a_2, \ldots, a_n$ are real numbers and the exponents of $x$ given by $n, n-1, n-2, \ldots$ are whole numbers (non-negative integers).

#### Examples of Polynomial Functions

Let’s consider a few examples of polynomial functions

$$
f(x) = x - 2x^{2}
$$

$$
y = -\frac{1}{3}x^{5} - \sqrt{2}x^{3} + 5x + \pi
$$

$$
g(x) = 3(x - 1)^{2} - 5
$$

In the first two examples, all coefficients are real numbers, and the exponents of $x$ are non-negative integers.

The last example, $g(x)$, is not in the form of the previous two. However, by expanding and simplifying the right-hand side of the equation, this function can be expressed as $g(x) = 3x^{2}-6x-2$.

#### Examples of Non-Polynomial Functions

Now let's consider some non-polynomial functions.

$$
h(x) = \frac{1}{x} \quad \text{or} \quad h(x) = x^{-1}
$$

$$
y = 2x + \lvert x^{3} \rvert
$$

$$
f(x) = 2x^{\frac{1}{3}} - \sqrt{x}
$$

$$
x = y^{2}
$$

In the first example, $h(x) = x^{-1}$, which is the reciprocal function, exponents of $x$ cannot be negative in value.

In the second example, the second term, $\lvert x^3 \rvert$ is not a term alllowed in a polynomial function.

In the third example, exponents of $x$ must be whole numbers instead of fractions.

The final example is not a function. In this relation, there are two possible values of $y$ for all positive real values of $x$. For example, $x=25$ gives $y=\pm 5$.

### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Terminology

The numerical coefficient of the highest degree term in a polynomial is called the leading coefficient.

In the general function,

$$
f(x) = a_n x^n + a_{n-1}x^{n-1} + \cdots + a_1x + a_0
$$

$a_n$ is the leading coefficient.

The terms of the polynomial are usually arranged in descending order of the degree of the term.

In this standard form, the leading coefficient is the coefficient of the first term.

In the polynomial function examples,

$$
f(x) = x-2x^{2}
$$

$$
y = -\frac{1}{3}x^{5}-\sqrt{2}x^{3}+5x+\pi
$$

$$
g(x) = 3(x-1)^2-5
$$

the leading coefficients are $-2, -\frac{1}{3}$, and $3$, respectively.

The domain of all polynomial functions is the set of all real numbers; that is, $D = \{x \mid x \in \mathbb{R}\}$, since there is no restriction on the value of $x$.

The range of the polynomial function depends on the behaviour of its graph. We will discuss this more when we begin to analyze the graphs of polynomial functions.

The degree of the polynomial function is given by the value of the highest exponent of the variable.

### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Terminology

A constant function, $f(x)=a$, with no factors of $x$, is a polynomial function of degree $0$ since $f(x)=ax^0$.

A linear function, $f(x)=ax+b$, is a polynomial function of degree $1$ or less. A constant function is also a linear function.

A quadratic function, $f(x)=ax^2+bx+c, a \neq 0$, is a polynomial function of degree $2$.

A $3^{rd}$ degree polynomial function, $f(x) = ax^3 + bx^2 + cx + d,\ a \neq 0,$ is called a cubic function.

A $4^{th}$ degree polynomial function, $f(x) = ax^4 + bx^3 + cx^2 + dx + e,\ a \neq 0,$ is called a quartic function.

A $5^{th}$ degree polynomial function, $f(x) = ax^5 + bx^4 + cx^3 + dx^2 + ex + f ,\ a \neq 0,$ is called a quintic function.

Any polynomial function with degree $n$, where $n \gt 5$, will be referred to as an $n^{th}$ degree polynomial function.

Special names exist for some higher degree polynomial functions, but are less commonly used.

#### Even Degree vs. Odd Degree

In our future studies of polynomial functions, we may group functions as even degree polynomial functions or odd degree polynomial functions.

If the value of the highest exponent of $x$ is even, then the function is an even degree polynomial function. That is an even degree polynomial is an $n^{th}$ degree polynomial where $n$ is even. Constant (degree $0$), quadratic (degree $2$), and quartic (degree $4$) functions are even degree polynomial functions.

An odd degree polynomial is an $n^{th}$ degree polynomial where $n$ is odd. Linear functions of degree $1$, cubic (degree $3$), and quintic (degree $5$) functions are odd degree polynomial functions since the highest degree exponent of $x$ is odd.

### Different Forms of Polynomial Functions

We will also be working with various forms of the function's equation, each form providing information about the behaviour of the function.

For example, when working with quadratic functions, we have the following:

<!-- -->

-   In standard form, $f(x) = ax^2 + bx +c$, the degree, $2$; leading coefficient, $a$; and $y$-intercept, $c$, of the function are easily identified.
-   In factored form, $y = a(x - p)(x - q)$, the zeros (or $x$-intecepts), $p$ and $q$, are readily determined.
-   In the form $y=a(x-h)^2+k$, the vertex of the function, $(h, k)$, can be quickly identified. We can also identify the transformations applied to the parent function, $y=x^2$, which can help us graph the function. For a quadratic function, this form is referred to as vertex form.

We can and will need to transition between these forms or identify information that is not readily available to us in the given form of the equation.

#### Example 1

Consider the following polynomial function in factored form:

$$
y = -4x(x-4)(2x+3)^2
$$

To obtain the degree of the polynomial function, we must determine the exponent of the highest degree term of the polynomial.

Expanding and simplifying to standard form will provide this information:

$$
\begin{align*} y &= -4x(x - 4)(2x + 3)(2x + 3) \\ &= (-4x^2 + 16x)(4x^2 + 12x + 9) \\ &= -16x^4 - 48x^3 - 36x^2 + 64x^3 + 192x^2 + 144x \\ &= -16x^4 + 16x^3 + 156x^2 + 144x \end{align*}
$$

However, simply considering the product of the highest degree terms in each linear factor will give the highest term of the polynomial. In $y =\textcolor{NavyBlue}{-4x}(\textcolor{NavyBlue}{x}-4)(\textcolor{NavyBlue}{2x}+3)(\textcolor{NavyBlue}{2x}+3)$, calculating $-4x(x)(2x)^2$ will also produce $-16x^4$.

Thus, the function is a $4^{th}$ degree polynomial, or a quartic function, and the leading coefficient is $-16$.

In another situation, we may need to determine the zeros of a polynomial function given to us in standard form. We will need to factor the polynomial. Techniques used to factor polynomials will be covered in the unit, titled Polynomial Equations and Inequalities.

### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Simple Polynomial Functions: Power Functions

Let's now look at some simple polynomial functions. We will begin our study of polynomial functions by discussing the behaviour of the cubic function, $y = x^3$, and the quartic function, $y = x^4$.

These functions are called power functions and are the simplest type of polynomial functions.

By definition, a power function is a function of the form $f(x) = a x^n$, where $a,n \in \mathbb{R}$.

If the power function is also a polynomial function, then $n$, the exponent of $x$, is an integer and $n \ge 0$.

### The Cubic Function $y = x^3$

Consider the cubic function $y=x^3$.

Since there are no restrictions on the value of $x$, the domain of the function is the set of all real numbers (Domain: $\{x \mid x \in \mathbb{R}\}$).

We can now create a table of values for the function and graph the curve.

| $x$ | $y$ |
| --- | --- |
| $-3$ | $-27$ |
| $-2$ | $-8$ |
| $-1$ | $-1$ |
| $-\dfrac{1}{2}$ | $- \dfrac{1}{8}$ |
| $0$ | $0$ |
| $\dfrac{1}{2}$ | $\dfrac{1}{8}$ |
| $1$ | $1$ |
| $2$ | $8$ |
| $3$ | $27$ |

![Graph of y=x^3.](../../../assets/cemc/advanced-functions-and-pre-calculus/de34dfb0-cubic.png)

Since the function has opposite end behaviour with $y$ approaching both negative and positive infinity, the range of the function is also the set of all real numbers (Range: $\{y \mid y \in \mathbb{R}\}$).

![Graph of y=x^3.](../../../assets/cemc/advanced-functions-and-pre-calculus/de34dfb0-cubic.png)

This cubic function's behaviour is somewhat similar to the line $y = x$; it has the same end behaviour and appears to be continuously increasing.

However, the curve of $y = x^3$ seems to linger close to the $x$-axis as it crosses the axis, causing a slight wave.

$y=x^{3}$ actually becomes horizontal at $x = 0$. In this case, the function is said to be stationary at $x = 0$ since it is neither increasing nor decreasing at this point.

The shape of the curve also changes at the origin. Such a point on a curve is known as a type of inflection point.

### Inflection Points and Concavity

A point of inflection is defined as a point where a graph of a function changes concavity. Concavity is used to describe the way a curve bends.

If a line segment joining any two points on a curve is entirely below the curve, then the curve is said to be concave down between the two points.

![In general, a concave down curve resembles a frown.](../../../assets/cemc/advanced-functions-and-pre-calculus/274d3e0d-concavedown.png)

If a line segment is entirely above the curve, the curve is concave up between the two points.

![In general, a concave up curve resembles a smile.](../../../assets/cemc/advanced-functions-and-pre-calculus/f5bf51ed-concaveup.png)

Concavity is a topic of study in calculus, but the concept is not difficult to visualize.

The change in concavity at the point of inflection of $y=x^3$ can be pictured in the following way:

We begin with two curves: one entirely concave up, the other concave down.

![A concave up curve is stacked on top of a concave down curve. The left side of the concave down curve and the right side of the concave up are kept](../../../assets/cemc/advanced-functions-and-pre-calculus/7b867d2e-poix3_2.png)

By taking the left branch of the concave down curve and the right branch of the concave up curve and connecting them, we create a curve with an inflection point similar to the one found on the curve of $y = x^3$.

![](../../../assets/cemc/advanced-functions-and-pre-calculus/e4bad83a-poix3_3.png) **Image Description:** The left side of the concave down curve is attached to the right side of the concave up curve creating a single function resembling $y=x^{3}$.

In other situations, the change in concavity is more pronounced.

In this diagram, the point of inflection occurs between two turning points.

![A graph of function resembling y equals open bracket x plus 2 close bracket open bracket x minus 1 close bracket to the exponent 2.](../../../assets/cemc/advanced-functions-and-pre-calculus/0a3d69d8-poi2.png)

In our study of the graphs of polynomials, we will discuss only those points of inflection similar to the one found in the $y = x^3$ function.

In most cases, the location of an inflection point is determined using calculus techniques.

The function $y = x^3$ is an odd function, since it is symmetrical about the origin.

![Animation of the graph of y=x^3 being reflected in the x-axis, and then in the y-axis.](../../../assets/cemc/advanced-functions-and-pre-calculus/c62108f1-cubic.gif)

If you reflect the graph of the function in the $x$-axis and then the $y$-axis, it will map onto itself.

Algebraically,

$$
f(-x) = (-x)^3 = -x^3 = -f(x)
$$

### The Quartic Function $y= x^4$

Moving on to the quartic function $y=x^4$, we note that the domain is the set of all real values (Domain: $\{x \mid x \in \mathbb{R}\}$).

We create an appropriate table of values and graph the function.

| $x$ | $y$ |
| --- | --- |
| $-3$ | $81$ |
| $-2$ | $16$ |
| $-1$ | $1$ |
| $-\dfrac{1}{2}$ | $\dfrac{1}{16}$ |
| $0$ | $0$ |
| $\dfrac{1}{2}$ | $\dfrac{1}{16}$ |
| $1$ | $1$ |
| $2$ | $16$ |
| $3$ | $81$ |

![Graph of y equals x to the exponent 4](../../../assets/cemc/advanced-functions-and-pre-calculus/c744df65-quartic.png)

The range can now be identified as the set of all real values greater than or equal to zero (Range: $\{y \mid y \geq 0, y\in\mathbb{R}\}$).

This quartic function's behaviour is similar to that of a quadratic function.

However, the curve lingers closer to the $x$-axis at the turning point $(0,0)$ than it does in the quadratic, and this gives the quartic function a broader, flatter appearance around $x=0$.

The graph is decreasing when $x \lt 0$ and increasing when $x \gt 0$.

The curve is much steeper than a quadratic when $x \lt -1$ or $x \gt 1$, as can be seen by the $y$ values in the table.

The graph of this quartic, like the quadratic $y = x^2$, is concave up everywhere.

Furthermore, the quartic is both an even degree function $\left(x^4\right)$ and an even function. That is, it is symmetrical about the $y$-axis.

![Graph of y equals x to the exponent 4 being reflected in the y-axis.](../../../assets/cemc/advanced-functions-and-pre-calculus/68ebd42d-quartic.gif)

Algebraically,

$$
f(-x) = (-x)^4 = x^4 = f(x)
$$

## Lesson Part 4

### Higher Degree Power Functions

It is worth noting that the graphs of $y = x^5$ and $y = x^6$ have similar shapes to those of the parent cubic and quartic functions, respectively.

$$
y = x^5
$$

![Graph of y equals x to the exponent 5](../../../assets/cemc/advanced-functions-and-pre-calculus/7c8e2716-x5.png)

$$
y = x^6
$$

![Graph of y equals x to the exponent 6](../../../assets/cemc/advanced-functions-and-pre-calculus/71157802-x6.png)

The curves will increase (or decrease) even more quickly when $x \lt -1$ or $x \gt 1$, and linger more closely to the $x$-axis for $-1 \gt x \lt 1$.

Considering the value of $y$ when $x = 2$ for each function:

$$
2^3 = 8, 2^4 = 16, 2^5 = 32, 2^6 = 64, \ldots
$$

we see that the $y$ value grows much quicker as the exponent of the power function is increased.

When $x = \frac{1}{2}$:

$$
\left(\frac{1}{2}\right)^3 = \frac{1}{8}, \left(\frac{1}{2}\right)^4 = \frac{1}{16}, \left(\frac{1}{2}\right)^5 = \frac{1}{32}, \left(\frac{1}{2}\right)^6 = \frac{1}{64}, \cdots
$$

we can observe the behaviour of the flattening out as the degree of the power function increases.

In general, this behaviour repeats itself for $y = x^n$.

The function will have the shape of $y = x^3$ with a point of inflection if $n$ is odd and it will have the shape of $y = x^2$ with a turning point if $n$ is even.

### Summary

In this module, we have defined polynomial functions and discussed some basic characteristics and terminology that apply to these functions.

In the subsequent modules, we will explore the affects of transformations on the cubic and quartic power functions, as you did previously with the quadratic power function, $y = x^2$, and explore the behaviour of more general polynomial functions.

As an extension to our knowledge of power functions, you may wish to investigate the behaviour of functions of the form $y = x^n$ where $n$ is not an integer, but a positive rational value.

For example, consider $y = x^{\frac{1}{2}}$, one you are familiar with since it is equivalent to $( y = \sqrt{x} )$. But we can take this further, and consider the graphs of $y = x^{\frac{1}{3}}$, $y = x^{\frac{1}{4}},\ldots$

You could extend this to consider functions such as:

$$
y = x^{\frac{2}{3}}, y = x^{\frac{3}{4}}, y = x^{\frac{5}{4}}, y = x^{\frac{2}{5}}, y = x^{\frac{3}{5}}, y = x^{\frac{4}{5}}, \ldots
$$

These functions are not polynomial functions and are not a focus in the high school curriculum.

However, their graphs are not difficult to determine using the knowledge you have of functions and exponents. When you compare the graphs, some interesting patterns will emerge.
