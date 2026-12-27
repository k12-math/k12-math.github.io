---
title: "Finite Differences of Polynomial Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/43/assignments/119"
course: "Advanced Functions and Pre-Calculus"
---

# Finite Differences of Polynomial Functions

## Solving Polynomial Equations and Inequalities using Technology Alternative Format

### Lesson Part 1

In the past, you may have used finite differences as a way of identifying linear and quadratic functions.

#### In This Module

<!-- -->

-   We will investigate the behaviour of finite differences for higher degree polynomial functions.

#### Investigating Finite Differences of Polynomial Functions

Let's first review our understanding of finite differences of linear and quadratic functions.

A line has a constant rate of change, in other words, a constant slope.

Consider the table of values for the linear function $y=3x-2$.

<table> <tbody> <tr> <td>&#92;(x&#92;)</td> <td>&#92;(y=3x-2&#92;)</td> <td>&#92;(1^{st}&#92;) Difference&#92;&#91;&#92;Delta{y}&#92;&#93;</td> </tr> <tr> <td>&#92;(-2&#92;)</td> <td>&#92;(-8&#92;)</td> <td>&#92;(-5-(-8)=3&#92;)</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(-5&#92;)</td> <td>&#92;(-2-(-5)=3&#92;)</td> </tr> <tr> <td>&#92;(0&#92;)</td> <td>&#92;(-2&#92;)</td> <td>&#92;(1-(-2)=3&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(1&#92;)</td> <td>&#92;(4-1=3&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(4&#92;)</td> <td> </td> </tr> </tbody> </table>

The $x$ values in this table are in increments of $1$, that is $\Delta{x}=1$.

To calculate the first differences, denoted by $\Delta{y}$, we compute the changes or differences in the $y$ values of the function.

The first differences are equal, with a constant value of $3$. Therefore, $\Delta{y} = 3$ and $\Delta{x} = 1$.

So, the slope of the line $\frac{\Delta{y}}{\Delta{x}}$ is $3$.

#### Finite Differences of Quadratic Functions

For a quadratic function, the rate of change of $y$ as $x$ changes is variable.

The parabola does not have a constant slope.

<table> <tbody> <tr> <td>&#92;(x&#92;)</td> <td>&#92;(y=-x^2+3x+1&#92;)</td> <td>&#92;(1^{st}&#92;) Difference&#92;&#91;&#92;Delta{y}&#92;&#93;</td> <td>&#92;(2^{nd}&#92;) Difference&#92;&#91;&#92;Delta^2{y}&#92;&#93;</td> </tr> <tr> <td>&#92;(-2&#92;)</td> <td>&#92;(-9&#92;)</td> <td>&#92;(-3-(-9)=6&#92;)</td> <td>&#92;(4-6=-2&#92;)</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(-3&#92;)</td> <td>&#92;(1-(-3)=4&#92;)</td> <td>&#92;(2-4=-2&#92;)</td> </tr> <tr> <td>&#92;(0&#92;)</td> <td>&#92;(1&#92;)</td> <td>&#92;(3-1=2&#92;)</td> <td>&#92;(0-2=-2&#92;)</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(3&#92;)</td> <td>&#92;(3-3=0&#92;)</td> <td> </td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(3&#92;)</td> <td> </td> <td> </td> </tr> </tbody> </table>

With quadratic functions, the first differences, $\Delta{y}$, are variable.

But the difference in the first differences, that is, the second differences, denoted by $\Delta^2{y}$, are constant.

Here are further examples that demonstrate that the second differences for quadratic functions are constant.

|   |   |   |   |
| --- | --- | --- | --- |
| $x$ | $y=x^2+4x-3$ | $\Delta{y}$ | $\Delta^2{y}$ |
| $-2$ | $-7$ | $1$ | $2$ |
| $-1$ | $-6$ | $3$ | $2$ |
| $0$ | $-3$ | $5$ | $2$ |
| $1$ | $2$ | $7$ |   |
| $2$ | $9$ |   |   |

|   |   |   |   |
| --- | --- | --- | --- |
| $x$ | $y=5x^2-4x$ | $\Delta{y}$ | $\Delta^2{y}$ |
| $-2$ | $28$ | $-19$ | $10$ |
| $-1$ | $9$ | $-9$ | $10$ |
| $0$ | $0$ | $1$ | $10$ |
| $1$ | $1$ | $11$ |   |
| $2$ | $12$ |   |   |

|   |   |   |   |
| --- | --- | --- | --- |
| $x$ | $y=-3x^2+10$ | $\Delta{y}$ | $\Delta^2{y}$ |
| $-2$ | $-2$ | $9$ | $-6$ |
| $-1$ | $7$ | $3$ | $-6$ |
| $0$ | $10$ | $-3$ | $-6$ |
| $1$ | $7$ | $-9$ |   |
| $2$ | $-2$ |   |   |

What might you expect to find with the finite differences of cubic or quartic functions?

#### Finite Differences of Cubic Functions

Consider the following finite difference tables for four cubic functions.

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| $x$ | $y=x^3$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
| $-2$ | $-8$ | $7$ | $-6$ | $6$ |
| $-1$ | $-1$ | $1$ | $0$ | $6$ |
| $0$ | $0$ | $1$ | $6$ |   |
| $1$ | $1$ | $7$ |   |   |
| $2$ | $8$ |   |   |   |

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| $x$ | $y=-3x^3+2x^2$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
| $-2$ | $32$ | $-27$ | $22$ | $-18$ |
| $-1$ | $5$ | $-5$ | $4$ | $-18$ |
| $0$ | $0$ | $-1$ | $-14$ |   |
| $1$ | $-1$ | $-15$ |   |   |
| $2$ | $-16$ |   |   |   |

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| $x$ | $y=-4x^3+2x+1$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
| $-2$ | $29$ | $-26$ | $24$ | $-24$ |
| $-1$ | $3$ | $-2$ | $0$ | $-24$ |
| $0$ | $1$ | $-2$ | $-24$ |   |
| $1$ | $-1$ | $-26$ |   |   |
| $2$ | $-27$ |   |   |   |

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| $x$ | $y=2x^3+x$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
| $-2$ | $-18$ | $15$ | $-12$ | $12$ |
| $-1$ | $-3$ | $3$ | $0$ | $12$ |
| $0$ | $0$ | $3$ | $12$ |   |
| $1$ | $3$ | $15$ |   |   |
| $2$ | $18$ |   |   |   |

The third differences, $\Delta^3{y}$, are constant for these $3^{rd}$ degree functions.

#### Finite Differences of Quartic Functions

Consider the following finite difference tables for these quartic functions.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $y=x^4$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ | $\Delta^4{y}$ |
| $-2$ | $16$ | $-15$ | $14$ | $-12$ | $24$ |
| $-1$ | $1$ | $-1$ | $2$ | $12$ | $24$ |
| $0$ | $0$ | $1$ | $14$ | $36$ |   |
| $1$ | $1$ | $15$ | $50$ |   |   |
| $2$ | $16$ | $65$ |   |   |   |
| $3$ | $81$ |   |   |   |   |

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $y=2x^4-x^2-1$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ | $\Delta^4{y}$ |
| $-2$ | $27$ | $-27$ | $26$ | $-24$ | $48$ |
| $-1$ | $0$ | $-1$ | $2$ | $24$ | $48$ |
| $0$ | $-1$ | $1$ | $26$ | $72$ |   |
| $1$ | $0$ | $27$ | $98$ |   |   |
| $2$ | $27$ | $125$ |   |   |   |
| $3$ | $152$ |   |   |   |   |

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $y=-3x^4+x-1$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ | $\Delta^4{y}$ |
| $-2$ | $-51$ | $46$ | $-42$ | $36$ | $-72$ |
| $-1$ | $-5$ | $4$ | $-6$ | $-36$ | $-72$ |
| $0$ | $-1$ | $-2$ | $-42$ | $-108$ |   |
| $1$ | $-3$ | $-44$ | $-150$ |   |   |
| $2$ | $-47$ | $-194$ |   |   |   |
| $3$ | $-241$ |   |   |   |   |

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $y=3x^4+x^2-1$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ | $\Delta^4{y}$ |
| $-2$ | $51$ | $-48$ | $44$ | $-36$ | $72$ |
| $-1$ | $3$ | $-4$ | $8$ | $36$ | $72$ |
| $0$ | $-1$ | $4$ | $44$ | $108$ |   |
| $1$ | $3$ | $48$ | $152$ |   |   |
| $2$ | $51$ | $200$ |   |   |   |
| $3$ | $251$ |   |   |   |   |

Once again, $4^{th}$ degree polynomials have constant fourth differences, denoted by $\Delta^4{y}$.

#### Observations

Is there more to this pattern?

The last two quartic examples suggest a connection between the leading coefficient, $a$, of a polynomial and the value of the constant difference.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $y=-3x^4+x-1$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ | $\Delta^4{y}$ |
| $-2$ | $-51$ | $46$ | $-42$ | $36$ | $-72$ |
| $-1$ | $-5$ | $4$ | $-6$ | $-36$ | $-72$ |
| $0$ | $-1$ | $-2$ | $-42$ | $-108$ |   |
| $1$ | $-3$ | $-44$ | $-150$ |   |   |
| $2$ | $-47$ | $-194$ |   |   |   |
| $3$ | $-241$ |   |   |   |   |

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $y=3x^4+x^2-1$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ | $\Delta^4{y}$ |
| $-2$ | $51$ | $-48$ | $44$ | $-36$ | $72$ |
| $-1$ | $3$ | $-4$ | $8$ | $36$ | $72$ |
| $0$ | $-1$ | $4$ | $44$ | $108$ |   |
| $1$ | $3$ | $48$ | $152$ |   |   |
| $2$ | $51$ | $200$ |   |   |   |
| $3$ | $251$ |   |   |   |   |

If you consider the last two quartic functions, the leading coefficients are opposite in sign ($-3$ and $3$) and the value of the constant difference for each are opposite in sign ($-72$ and $72$).

Let's compile the data for the preceding examples and compare the value of the leading coefficient to that of the constant difference for these functions.

<table> <tbody> <tr> <td colspan="2">Quadratics (&#92;(2^{nd}&#92;) degree)</td> </tr> <tr> <td>Leading Coefficient</td> <td>Constant Difference</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(-2&#92;)</td> </tr> <tr> <td>&#92;(5&#92;)</td> <td>&#92;(10&#92;)</td> </tr> <tr> <td>&#92;(-3&#92;)</td> <td>&#92;(-6&#92;)</td> </tr> </tbody> </table>

<table> <tbody> <tr> <td colspan="2">Cubics (&#92;(3^{rd}&#92;) degree)</td> </tr> <tr> <td>Leading Coefficient</td> <td>Constant Difference</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(6&#92;)</td> </tr> <tr> <td>&#92;(-3&#92;)</td> <td>&#92;(-18&#92;)</td> </tr> <tr> <td>&#92;(-4&#92;)</td> <td>&#92;(-24&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(12&#92;)</td> </tr> </tbody> </table>

<table> <tbody> <tr> <td colspan="2">Quartics (&#92;(4^{th}&#92;) degree)</td> </tr> <tr> <td>Leading Coefficient</td> <td>Constant Difference</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(24&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(48&#92;)</td> </tr> <tr> <td>&#92;(-3&#92;)</td> <td>&#92;(-72&#92;)</td> </tr> <tr> <td>&#92;(3&#92;)</td> <td>&#92;(72&#92;)</td> </tr> </tbody> </table>

Do you see a connection?

<table> <tbody> <tr> <td colspan="2">Quadratics (&#92;(2^{nd}&#92;) degree)</td> </tr> <tr> <td>Leading Coefficient</td> <td>Constant Difference</td> </tr> <tr> <td>&#92;(-1&#92;)</td> <td>&#92;(-2&#92;)</td> </tr> <tr> <td>&#92;(5&#92;)</td> <td>&#92;(10&#92;)</td> </tr> <tr> <td>&#92;(-3&#92;)</td> <td>&#92;(-6&#92;)</td> </tr> <tr> <td>&#92;(a&#92;)</td> <td>&#92;(a &#92;times 2&#92;)</td> </tr> </tbody> </table>

The value of the constant difference for quadratic functions is twice the value of the leading coefficient.

<table> <tbody> <tr> <td colspan="2">Cubics (&#92;(3^{rd}&#92;) degree)</td> </tr> <tr> <td>Leading Coefficient</td> <td>Constant Difference</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(6&#92;)</td> </tr> <tr> <td>&#92;(-3&#92;)</td> <td>&#92;(-18&#92;)</td> </tr> <tr> <td>&#92;(-4&#92;)</td> <td>&#92;(-24&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(12&#92;)</td> </tr> <tr> <td>&#92;(a&#92;)</td> <td>&#92;(a &#92;times 6&#92;)</td> </tr> </tbody> </table>

For the cubic functions, the constant difference is $6$ times the leading coefficient.

<table> <tbody> <tr> <td colspan="2">Quartics (&#92;(4^{th}&#92;) degree)</td> </tr> <tr> <td>Leading Coefficient</td> <td>Constant Difference</td> </tr> <tr> <td>&#92;(1&#92;)</td> <td>&#92;(24&#92;)</td> </tr> <tr> <td>&#92;(2&#92;)</td> <td>&#92;(48&#92;)</td> </tr> <tr> <td>&#92;(-3&#92;)</td> <td>&#92;(-72&#92;)</td> </tr> <tr> <td>&#92;(3&#92;)</td> <td>&#92;(72&#92;)</td> </tr> <tr> <td>&#92;(a&#92;)</td> <td>&#92;(a &#92;times 24&#92;)</td> </tr> </tbody> </table>

With the quartic functions, the constant difference is $24$ times the leading coefficient.

There is actually a connection between the value of this multiple and the degree of the polynomial.

$2^{nd}$ degree - multiply leading coefficient by $2$\
$3^{rd}$ degree - multiply leading coefficient by $6$\
$4^{th}$ degree - multiply leading coefficient by $24$

$2$, $6$, and $24$ are values that have special significance in math.

$$
2=2 \times 1
$$

$$
6=3 \times 2 \times 1
$$

$$
24=4 \times 3 \times 2 \times 1
$$

#### The Value of Constant Difference

For a positive integer $n$, $n!$ ($n$ factorial) is defined by:

$$
n! = n \times (n - 1) \times (n - 2) \times \cdots \times 2 \times 1
$$

Therefore, $2! = 2$, $3!=6$, and $4!=24$.

From our observation, it appears that the $n^{th}$ differences are constant for a polynomial of degree $n$; the value of the constant difference is given by $\Delta^n{y} = a \times n!$ where $a$ is the leading coefficient of the function and $n$ is the degree of the polynomial.

This last observation works only if the change in $x$ in the table of values is $1$, that is $\Delta{x}=1$, which is the case for all the tables presented previously.

In actual fact, if $f(x)$ is an $n^{th}$ degree polynomial function, then

$$
\dfrac{(\Delta^n{y})}{(\Delta{x})^n} = a \times n!
$$

where $\Delta^n{y}$ is the $n^{th}$ constant difference and $\Delta{x}$ is the difference in $x$-values.

So, the $n^{th}$ differences of the polynomial are given by

$$
\Delta^n{y} = a \times n! \times (\Delta{x})^n
$$

When $\Delta{x} = 1$, then $\Delta^n{y} = a \times n!$

##### Check Your Understanding A, B, and C

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Example 1

Let's work with a table of values where $Δx \neq 1$.

Consider the cubic function $y=-2x^3+5x$. Here is a table of values for the function, where the $\Delta{x}=2$.

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| $x$ | $y=-2x^3+5x$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
| $-3$ | $39$ | $-42$ | $48$ | $-96$ |
| $-1$ | $-3$ | $6$ | $-48$ | $-96$ |
| $1$ | $3$ | $-42$ | $-144$ | $-96$ |
| $3$ | $-39$ | $-186$ | $-240$ |   |
| $5$ | $-225$ | $-426$ |   |   |
| $7$ | $-651$ |   |   |   |

Calculating the differences, we obtain $\Delta^3{y}=-96$.

The leading coefficient, $\color{BrickRed}{a}$, is $-2$. The degree of the function is $3$. So, $n = 3$ and $\Delta{x}=2$.

Using the formula, we can obtain the value of the constant difference by multiplying $-2 \times 3! \times 2^{3}$.

Notice,

$$
\begin{align*} a \times n! \times (\Delta{x})^n &= -2 \times 3! \times 2^3 \\ &= -96 \\ &= \Delta^3{y} \end{align*}
$$

It is very important to note that when we are working with finite differences, the differences in the $x$ values in the table must be constant.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $\Delta{x}$ | $x$ | $y=-2x^3+5x$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
| $1$ | $-3$ | $39$ | $-33$ | $30$ | $-36$ |
| $3$ | $-2$ | $6$ | $-3$ | $-6$ | $-204$ |
| $1$ | $1$ | $3$ | $-9$ | $-210$ | $-330$ |
| $3$ | $2$ | $-6$ | $-219$ | $-540$ |   |
| $3$ | $5$ | $-225$ | $-759$ |   |   |
|   | $8$ | $-984$ |   |   |   |

We can see from this table that a constant third difference is not obtained with the same cubic function used previously.

This is due to the fact that the change in the $x$ values in the table is not constant.

### Lesson Part 2

#### Identifying Polynomial Functions from a Table of Values

Finite differences provide a means for identifying polynomial functions from a table of values.

Knowing the relationship between the value of the constant difference and the leading coefficient of the function can also be useful.

In the next example, we are given a table of values and asked to determine the equation of the function that models the data. You may wish to try this on your own before viewing the solution.

##### Example 2

Determine the equation of the polynomial function that models the data found in the table.

|   |   |
| --- | --- |
| $x$ | $y$ |
| $-2$ | $-29$ |
| $-1$ | $-26$ |
| $0$ | $-5$ |
| $1$ | $16$ |
| $2$ | $19$ |
| $3$ | $-14$ |

??? success "Solution"

    First, determine the degree of the polynomial function represented by the data by considering finite differences.

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    | $x$ | $y$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
    | $-2$ | $-29$ | $3$ | $18$ | $-18$ |
    | $-1$ | $-26$ | $21$ | $0$ | $-18$ |
    | $0$ | $-5$ | $21$ | $-18$ | $-18$ |
    | $1$ | $16$ | $3$ | $-36$ |   |
    | $2$ | $19$ | $-33$ |   |   |
    | $3$ | $-14$ |   |   |   |

    Since the third differences are constant, the polynomial function is a cubic.

    We can now find the equation using the general cubic function, $y=ax^3+bx^2+cx+d$, and determining the values of $a$, $b$, $c$, and $d$.

    We can find the value of the leading coefficient, $a$, by using our constant difference formula.

    From the table, $\Delta{x}=1$. The constant difference $\Delta^3{y} = -18$.

    $$
    \begin{align*} \Delta^3{y} &= a \times 3! \times (1)^3 \\ -18 &= a \times 3 \times 2 \times 1 \end{align*}
    $$

    Solving gives $a = -\frac{18}{6} = -3$.

    We can now use 3 of the points from the table to create 3 equations and solve for the values of $b$, $c$, and $d$.

    A good point to start with is the $y$-intercept $(0,-5)$ which will provide the value of $d$.

    $$
    -5 = -3(0)^3 + b(0)^2 + c(0) + d
    $$

    Therefore, $d = -5$.

    So far, we have $y=-3x^3+bx^2+cx-5$.

    Using the point $(1, 16)$ gives

    $$
    \begin{align*} 16 &= -3(1)^3 + b(1)^2 + c(1) - 5 \\ \tag{1} 24 &= b + c \end{align*}
    $$

    Using the point $(-1, -26)$ gives

    $$
    \begin{align*} -26 &= -3(-1)^3 + b(-1)^2 + c(-1) - 5 \\ \tag{2} -24 &= b - c \end{align*}
    $$

    This gives a system of two equations with two unknowns.

    $$
    \begin{align}24 &= b + c \\-24 &= b - c \end{align}
    $$

    Adding the two equations, we obtain $2b=0$ and so, $b=0$.

    Subtracting the two equations, we obtain $2c=48$ and so, $c=24$.

    Therefore, $y=-3x^3+24x-5$ is the equation of the function.

#### Summary

<!-- -->

-   For an $n^{th}$ degree polynomial function, the $n^{th}$ finite differences will be constant if the change in $x$, $\Delta{x}$, in the table is constant.

-   If the change in $x$ is $1$ (i.e., $\Delta{x}=1$) for a given table of values, then the value of the constant difference, $\Delta^n{y}$, is $a\times n!$, where $a$ is the leading coefficient and $n!=n\times(n-1)\times(n-2)\times\cdots\times2\times1$.

    <!-- -->

    -   This concept is linked to derivatives, studied in calculus, where the $n^{th}$ order derivative of an $n^{th}$ degree polynomial is constant and the constant value of this derivative is given by $a \times n!$.

-   Extension: If $\Delta{x}=p$, then the constant difference, $\Delta^n{y}$, will equal $p^n \times a \times n!$.

## Exercises

1.  For the following tables of values,

    <!-- -->

    i.  Determine if the function is linear, quadratic, cubic, or quartic.
    ii. Determine the leading coefficient for each polynomial function in part (i).

    <!-- -->

    a.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $-2$ | $0$ |
        | $-1$ | $7$ |
        | $0$ | $8$ |
        | $1$ | $3$ |
        | $2$ | $-8$ |
        | $3$ | $-25$ |

    b.  &nbsp;

        | $x$ | $y$ |
        | --- | --- |
        | $1$ | $-70$ |
        | $2$ | $-26$ |
        | $3$ | $-10$ |
        | $4$ | $-4$ |
        | $5$ | $10$ |
        | $6$ | $50$ |

    c.  &nbsp;

        |   |   |
        | --- | --- |
        | $x$ | $y$ |
        | $-3$ | $139$ |
        | $-2$ | $24$ |
        | $-1$ | $3$ |
        | $0$ | $4$ |
        | $1$ | $3$ |
        | $2$ | $24$ |

2.  Given the function $y = -4x^5 + 6x^2 + 1$:

    <!-- -->

    a.  Which finite difference is constant?
    b.  What is the value of the constant difference when $\Delta{x} = 1$?

3.  Sketch a possible graph for a polynomial whose $4^{th}$ finite difference is a constant value of $-36$ when $\Delta{x} = 1$ and the function has exactly $3$ distinct zeros at $-4, -1,$ and $3$.

4.  A polynomial function has a constant $3^{rd}$ difference of $-20$ when $\Delta{x} = 1$, zeros at $x = 0$ and $-5$, and a turning point at $x = 0$. Find the equation of the function.

5.  A polynomial function has a constant $4^{th}$ difference of $12$ when $\Delta{x} = 1$, a zero at $x = \frac{1}{2}$, and a point of inflection at $(-3, 0)$. Find the equation of the function.

6.  Show that the data in the given tables can be modeled by a cubic polynomial function. Determine the equation of the function in standard form, $f(x) = ax^3 + bx^2 + cx + d$.

    <!-- -->

    a.  &nbsp;

        |   |   |
        | --- | --- |
        | $x$ | $y$ |
        | $-2$ | $-56$ |
        | $-1$ | $-21$ |
        | $0$ | $-4$ |
        | $1$ | $7$ |
        | $2$ | $24$ |
        | $3$ | $59$ |

    b.  &nbsp;

        |   |   |
        | --- | --- |
        | $x$ | $y$ |
        | $-3$ | $4$ |
        | $-2$ | $-29$ |
        | $-1$ | $-26$ |
        | $0$ | $-5$ |
        | $1$ | $16$ |
        | $2$ | $19$ |

    c.  &nbsp;

        |   |   |
        | --- | --- |
        | $x$ | $y$ |
        | $-4$ | $114$ |
        | $-2$ | $22$ |
        | $0$ | $2$ |
        | $2$ | $6$ |
        | $4$ | $-14$ |
        | $6$ | $-106$ |

7.  <!-- -->

    a.  The population of a small town from $1992$ to $1997$ is given in the table. The data can be modeled by a polynomial function. Determine an equation that models the population, $P$, in terms of time, $t$, where $t = 0$ in $1992$.

        |   |   |
        | --- | --- |
        | $\text{Year}$ | $\text{Population}$ |
        | $1992$ | $8538$ |
        | $1993$ | $8515$ |
        | $1994$ | $8444$ |
        | $1995$ | $8331$ |
        | $1996$ | $8182$ |
        | $1997$ | $8003$ |

    b.  According to the model, what was the population in $1988$?

    c.  Assuming the function will continue to describe the population accurately, what will the population be in the year 2030?

    d.  Is it realistic to expect that this function will always accurately describe the population? Explain.

8.  The first three square pyramidal numbers are $1, 5,$ and $14$, as shown in the diagram. find the next three pyramidal numbers and determine the equation of a polynomial function that gives the $x^{th}$ square pyramidal number.\
    ![First three square pyramidal numbers, 1, 5, 14](../../../assets/cemc/advanced-functions-and-pre-calculus/6764c6dd-exercise7a.png)

9.  Determine an equation of a polynomial function $y = f(n)$, where $f(n)$ is the maximum number of regions that $n$ lines divide the plane into.

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  Quadratic
            ii. $a = -3$

        b.  <!-- -->

            i.  Cubic
            ii. $a = 3$

        c.  <!-- -->

            i.  Quartic
            ii. $a = 2$

    2.  <!-- -->

        a.  The $5^{th}$ difference is constant.
        b.  $-480$

    3.  Answers may vary.\
        ![Quartic, negative leading coefficient, zeros at x=-4,-1; double zero at x=3](../../../assets/cemc/advanced-functions-and-pre-calculus/941a8561-answer3.png)

    4.  $y = -\frac{10}{3}x^2(x + 5)$

    5.  $y = \frac{1}{2}\left (x - \frac{1}{2}\right )(x + 3)^3$

    6.  <!-- -->

        a.  $\Delta^3 y = 12, y = 2x^3 - 3x^2 + 12x - 4$
        b.  $\Delta^3 y = -18, y = -3x^3 + 24x - 5$
        c.  $\Delta^3 y = -6, y = -x^3 + 3x^2 + 2$

    7.  <!-- -->

        a.  $p(t) = t^3 - 27t^2 + 3t + 8538$
        b.  $8030$
        c.  $p = 24536$
        d.  Not realistic; $p \rightarrow \infty$ as $t \rightarrow \infty$

    8.  $f(4) = 30,\ f(5) = 55,\ f(6) = 91,\ f(x) = \frac{1}{3}x^3 + \frac{1}{2}x^2 + \frac{1}{6}x$ or $\dfrac{2x^3 + 3x^2 + x}{6}$

    9.  $f(n) = \frac{1}{2}n^2 + \frac{1}{2}n + 1 \left(\text{or } = 1 + \dfrac{n(n+1)}{2} \right)$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  An $n^{th}$ degree polynomial has a constant $n^{th}$ finite difference. Therefore the $5^{th}$ finite difference is constant, since the function is quintic.
        b.  The value of the $5^{th}$ finite difference is determined by the relation $a(5!) = (\Delta^{5}y)$. Since $a = -4$ we see $\Delta^{5}y = -480$.

    3.  There is no solution provided for this question.

    4.  Since the function has a constant $3^{rd}$ difference, it is cubic. From the description of the zeros, $y = kx^2(x + 5)$. Then $k(3!) = \Delta^3 y = -20$ so $k = -\frac{20}{6} = -\frac{10}{3}$. Thus the equation is $y = -\frac{10}{3}x^2(x + 5)$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  &nbsp;

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $x$ | $y$ | $\Delta y$ | $\Delta^2 y$ | $\Delta^3 y$ |
            | $-2$ | $-56$ | $35$ | $-18$ | $12$ |
            | $-1$ | $-21$ | $17$ | $-6$ | $12$ |
            | $0$ | $-4$ | $11$ | $6$ | $12$ |
            | $1$ | $7$ | $17$ | $18$ |   |
            | $2$ | $24$ | $35$ |   |   |
            | $3$ | $59$ |   |   |   |

            From the differences table, $\Delta{x} = 1$, $\Delta^3{y} = 12$, so it is a cubic of the form $f(x) = ax^3 + bx^2 + cx + d$, and $a(3!) = 6a = 12$. Thus, $a = 2$.\
            Since $(0, -4)$ is on the curve, $f(0) = d = -4$.\
            Since $(1, 7)$ is on the curve, $f(1) = a + b + c + d = 2 + b + c + (-4) = 7$, so $b + c = 9 ~~ (1)$.\
            Since $(-1, -21)$ is on the curve, $f(-1) = -a + b - c + d = -2 + b - c + (-4) = -21$, so $b - c = -15 ~~ (2)$.\
            Adding $(1)$ to $(2)$ gives $b = -3$. Substituting this into $(1)$, gives $c = 12$. Therefore, $f(x) = 2x^3 - 3x^2 + 12x - 4$.

        b.  &nbsp;

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $x$ | $y$ | $\Delta y$ | $\Delta^2 y$ | $\Delta^3 y$ |
            | $-3$ | $4$ | $-33$ | $36$ | $-18$ |
            | $-2$ | $-29$ | $3$ | $18$ | $-18$ |
            | $-1$ | $-26$ | $21$ | $0$ | $-18$ |
            | $0$ | $-5$ | $21$ | $-18$ |   |
            | $1$ | $16$ | $3$ |   |   |
            | $2$ | $19$ |   |   |   |

            From the differences table, $\Delta{x} = 1$, $\Delta^3{y} = -18$, so it is a cubic of the form $f(x) = ax^3 + bx^2 + cx + d$, and $a(3!) = 6a = -18$. Thus, $a = -3$.\
            Since $(0, -5)$ is on the curve, $f(0) = d = -5$.\
            Since $(1, 16)$ is on the curve, $f(1) = a + b + c + d = -3 + b + c + (-5) = 16$, so $b + c = 24 ~~ (1)$.\
            Since $(-1, -26)$ is on the curve, $f(-1) = -a + b - c + d = 3 + b - c + (-5) = -26$, so $b - c = -24 ~~ (2)$.\
            Adding $(1)$ to $(2)$ gives $b = 0$. Substituting this into $(1)$, gives $c = 24$. Therefore, $f(x) = 2x^3 + 24x - 5$.

        c.  &nbsp;

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $x$ | $y$ | $\Delta y$ | $\Delta^2 y$ | $\Delta^3 y$ |
            | $-4$ | $114$ | $-92$ | $72$ | $-48$ |
            | $-2$ | $22$ | $-20$ | $24$ | $-48$ |
            | $0$ | $2$ | $4$ | $-24$ | $-48$ |
            | $2$ | $6$ | $-20$ | $-72$ |   |
            | $4$ | $-14$ | $-92$ |   |   |
            | $6$ | $-106$ |   |   |   |

            From the differences table, $\Delta{x} = 2$, $\Delta^3{y} = -48$, so it is a cubic of the form $f(x) = ax^3 + bx^2 + cx + d$, and $a(3!)(\Delta{x})^3 = 48a = -48$. Thus, $a = -1$.\
            Since $(0, 2)$ is on the curve, $f(0) = d = 2$.\
            Since $(2, 6)$ is on the curve, $f(2) = 8a + 4b + 2c + d = 8(-1) + 4b + 2c + 2 = 6$, so $2b + c = 6 ~~ (1)$.\
            Since $(-2, 22)$ is on the curve, $f(-1) = -8a + 4b - 2c + d = -8(-1) + 4b - 2c + 2 = 22$, so $2b - c = 6 ~~ (2)$.\
            Adding $(1)$ to $(2)$ gives $b = 3$. Substituting this into $(1)$, gives $c = 0$. Therefore, $f(x) = -x^3 + 3x^2 + 2$.

    7.  There is no solution provided for this question.

    8.  Each successive pyramid is constructed by adding a new layer of spheres to the preceding pyramid. The number of spheres added is equal to the square of the number of layers in the pyramid. Therefore, the $n^{th}$ pyramidal number, $P(n)$, is equal to $P(n - 1) + n^2$.\
        \
        This gives $P(4) = 14 + 16 = 30, P(5) = 30 + 25 = 55, P(6) = 55 + 36 = 91$.\
        \
        Constructing a table of values,

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        | $n$ | $P(n)$ | $\Delta{y}$ | $\Delta^2{y}$ | $\Delta^3{y}$ |
        | $1$ | $1$ | $4$ | $5$ | $2$ |
        | $2$ | $5$ | $9$ | $7$ | $2$ |
        | $3$ | $14$ | $16$ | $9$ | $2$ |
        | $4$ | $30$ | $25$ | $11$ |   |
        | $5$ | $55$ | $36$ |   |   |
        | $6$ | $91$ |   |   |   |

        From the difference tables, $\Delta{x} = 1$, $\Delta^3{y} = 2$, so $P(x)$ is a cubic of the form $ax^3 + bx^2 + cx + d$. Then $a(3!) = 6a = 2$ and so $a = \frac{1}{3}$.\
        Since $(1, 1)$ lies on the curve, $1 = \frac{1}{3} + b + c + d ~~ (1)$.\
        Since $(2, 5)$ lies on the curve, $5 = \frac{8}{3} + 4b + 2c + d ~~ (2)$.\
        Since $(3, 14)$ lies on the curve, $14 = \frac{27}{3} + 9b + 3c + d ~~ (3)$.\
        Subtracting $(1)$ from $(2)$ gives $4 = \frac{7}{3} + 3b + c ~~ (4)$.\
        Subtracting $(2)$ from $(3)$ gives $9 = \frac{19}{3} + 5b + c ~~ (5)$.\
        Subtracting $(4)$ from $(5)$ gives $5 = 4 + 2b$, so $b = \frac{1}{2}$.\
        Substituting this into $(4)$ gives $4 = \frac{7}{3} + \frac{3}{2} + c$, so $c = \frac{1}{6}$. Substituting the values of $b, c$ into $(1)$ gives $1 = \frac{1}{3} + \frac{1}{2} + \frac{1}{6} + d$, so $d = 0$.\
        Hence $P(x) = \frac{1}{3}x^3 + \frac{1}{2}x^2 + \frac{1}{6}x = \dfrac{2x^3 + 3x^2 + 1}{6} \ \Big($or $\dfrac{x(x + 1)(2x + 1)}{6}$, which is the formula for the sum $1 + 2^2 + 3^2 + 4^2 + \cdots + x^2 \Big)$.

    9.  There is no solution provided for this question.
