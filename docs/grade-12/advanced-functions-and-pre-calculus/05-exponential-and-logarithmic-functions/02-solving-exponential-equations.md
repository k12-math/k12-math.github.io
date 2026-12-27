---
title: "Solving Exponential Equations"
source: "https://courseware.cemc.uwaterloo.ca/8/35/assignments/201"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Exponential Equations

## Lesson Part 1

### Introduction

In order to solve problems involving exponential functions, we will need the skills necessary to solve exponential equations.

Exponential equations are equations in which the variable occurs in the exponent.

#### In This Module

<!-- -->

-   We will discuss methods of solving exponential equations using the laws of exponents to obtain common bases.

### Examples

#### Example 1

Solve $2^{x - 3} = 8 \sqrt{2}$.

??? success "Solution"

    $$
    2^{x-3} = 8\sqrt{2}
    $$

    $8\sqrt{2}$ can be expressed as a power of $2$.\
    $8 = 2^3$ and the $\sqrt{2} = 2^\frac{1}{2}$.

    $$
    2^{x-3} = 2^3\cdot 2^{\frac{1}{2}}
    $$

    Multiplying these powers of $2$, we add the exponents.

    $$
    2^{x-3} =2^{3+\frac{1}{2}}
    $$

    $$
    2^{x-3} =2^{\frac{7}{2}}
    $$

    If two powers with the same base are equivalent, then their exponents must be equivalent.

    Equating the exponents,

    $$
    \begin{align*} x-3 &= \dfrac{7}{2} \\ x &= \dfrac{13}{2} \end{align*}
    $$

    Here, $x = \dfrac{13}{2}$.

#### Example 2

Solve $3^{2x + 1} = \dfrac{1}{81}$.

??? success "Solution"

    To solve this equation replace the fraction $\frac{1}{81}$ with $3^{-4}$ to the express power on each side of the equation with a base of $3$.

    $$
    \begin{align*} 3^{2x + 1} &= \frac{1}{81} \\ 3^{2x + 1} &= \frac{1}{3^4} \\ 3^{2x + 1} &= 3^{-4} \end{align*}
    $$

    Then, setting the exponents equal we can solve for $x$.

    $$
    \begin{align*} 2x + 1 &= -4 \\ x &= -\frac{5}{2} \end{align*}
    $$

    Answers can be verified by substituting the value of the variable into the left and/or right sides of the equation to determine equality.

    $$
    \begin{align*} \text{L.S.} &= 3^{2x + 1} \qquad \qquad \qquad \text{R.S.} = \frac{1}{81} \\ &= 3^{2(-5/2)+ 1} \\ &= 3^{-5 + 1} \\ &= 3^{-4} \\ &= \frac{1}{81} \end{align*}
    $$

    Since $\text{L.S.} = \text{R.S.}$, we have shown that $x = -\frac{5}{2}$ is the solution to this equation.

#### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 3

Solve $25^{x - 2} = 125^{2x - 4}$.

??? success "Solution"

    This next example requires us to convert the bases on both sides of the equation in order to work with a common base. Both $25$ and $125$ can be expressed as powers of $5$. When a power is raised to an exponent, you multiply the exponents.

    $$
    \begin{align*} 25^{x-2} &=125^{2x-4} \\ \left( 5^2 \right)^{x-2} &= \left(5^3 \right)^{2x-4} \\ 5^{2x-4} &=5^{6x-12} \end{align*}
    $$

    These two powers of $5$ are equivalent when their exponents are equal.\
    Equating the exponents,

    $$
    \begin{align*} 2x - 4 &= 6x - 12 \\ -4x &= -8 \\ x &= 2 \end{align*}
    $$

    Once again, we can verify this answer by determining the value of the left and right side of the equation when $x = 2$.

    Verifying,

    $$
    \begin{align*} \text{L.S.} &= 25^{x - 2} \\ &= 25^{2 - 2} \\ &= 25^0 \\ &= 1 \end{align*}
    $$

    $$
    \begin{align*} \text{ R.S.} &= 125^{2x - 4} \\ &= 125^{2(2) - 4} \\ &= 125^0 \\ &= 1 \end{align*}
    $$

    Since $\text{L.S.} = \text{R.S.}$, we have that $x = 2$.

#### Example 4

Solve $4^{x}(8^{x - 3}) = \dfrac{1}{16^{2 - x}}$.

??? success "Solution"

    $$
    4^x \left(8^{x - 3} \right) = \dfrac{1}{16^{2 - x}}
    $$

    Here the $4$, $8$, and $\frac{1}{16}$ can be expressed as powers of $2$.

    $$
    \left( 2^2 \right)^x\left(2^3\right)^{x - 3} = (2^{-4})^{2-x}
    $$

    The expressions on each side are then simplified using the laws of exponents.

    $$
    \left(2^{2x}\right)\left(2^{3x - 9}\right) = 2^{-8 + 4x}
    $$

    A power raised to an exponent, you multiply the exponents and you add exponents when multiplying two powers with the same base.

    $$
    2^{5x - 9} = 2^{-8 + 4x}
    $$

    Equating the exponents,

    $$
    \begin{align*} 5x - 9 &= -8 + 4x \\ x &= 1 \end{align*}
    $$

    Therefore, $x = 1$.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 5

Solve $8^{x^2} = 4^{-5x + 4}$.

??? success "Solution"

    The difference in this example is that we have a quadratic expression in the exponent of the term on the left side of the equation. The initial steps remain the same.

    $$
    \begin{align*} 8^{x^2} &= 4^{-5x + 4} \\ (2^3)^{x^2} &= (2^2)^{-5x + 4} \\ 2^{3x^2} &= 2^{-10x + 8} \end{align*}
    $$

    Equating the exponents,

    $$
    3x^2 = -10x + 8
    $$

    However, the equation obtained when equating the exponents is quadratic and can be solved by factoring or by the quadratic formula.

    We now solve the quadratic,

    $$
    \begin{align*} 3x^2 + 10x - 8 &= 0 \\ (3x - 2)(x + 4) &= 0 \end{align*}
    $$

    This equation has two answers, $x = \dfrac{2}{3}$ and $x= -4$.

    Therefore, the equation $8^{x^2} = 4^{-5x + 4}$ has two solutions: $x = \dfrac{2}{3}$ and $x= -4$.

#### Example 6

Solve $3^{2x} - 10(3^x) + 9 = 0$.

??? success "Solution"

    This equation is quadratic in form.

    The first term is $3^{2x} = (3^x)^2$.

    $$
    (3^x)^2 - 10(3^x) + 9 =0
    $$

    If we let $a = 3^x$ and substitute this into the equation, we clearly see the quadratic form.

    $$
    \begin{align*} a^2 - 10a + 9 &= 0 \\ (a-1)(a-9) &= 0 \end{align*}
    $$

    Therefore, $a=1$ or $a= 9$.

    Now substituting $3^x$ back in for $a$ we solve for $x$.

    Let $a = 3^x$.\
    Thus, $3^x = 1$ or $3^x = 9$.

    This means that $x = 0$ or $x = 2$.

    Alternatively, once the quadratic form is identified, you may factor the original equation working with the exponential terms as shown here.

    $$
    \begin{align*} (3^x)^2 - 10(3^x) + 9 &= 0 \\ (3^x - 1)(3^x - 9) &= 0 \end{align*}
    $$

    $$
    \begin{align*} 3^x=1 &\text{ or }3^x= 9 \\ x=0 &\text{ or } x=2 \end{align*}
    $$

## Lesson Part 2

### Examples

#### Example 7

Solve $5^x = 40$.

??? success "Solution"

    We cannot solve this exponential equation as we have done previously. $40$ cannot be easily expressed as a power with base $5$.

##### Trial and Error Solution

We can find an approximate value of $x$ using a systematic trial and error method.

We know that

<!-- -->

-   $5^2 = 25$ and $5^3 = 125$ so $2 \lt x \lt 3$
-   since $40$ is much closer to $25$ than $125$, $x$ will be closer in value to $2$

Checking $x = 2.2$, gives $5^{2.2} \approx 34.4932$, which is less than 40

Checking $x = 2.3$, gives $5^{2.3} \approx 40.5164$. This value is slightly larger than $40$ but close.

Checking $x = 2.28$, gives $5^{2.28} \approx 39.2330$. The last value was closer. So we will then test $2.29$.

Checking $x = 2.29$, gives $5^{2.29} \approx 39.8695$

Thus, we may conclude that $x \approx 2.29$, to within two decimal places accuracy, since $5^{2.29}$ is closest in value to $40$.

##### Graphing Technology Solution

Alternately, we can use graphing technology to solve this equation. Using the graphing tool provided in this module, we can graph two functions, $f(x) = 5^x$ and $g(x) = 40$.

![Plot of f of x equals 5 to the exponent c and g of x is equal to 40. Showing an intersection at the point (2.29, 40).](../../../assets/cemc/advanced-functions-and-pre-calculus/b8aa668f-worksheet5x40.png)

By identifying the point of intersection of the two functions, we can solve the equation $5^x=40$.

The $x$-coordinate of the point of intersection provides the solution to the equation since $f(x)=g(x)$ for this specific value of $x$.

The two functions intersect at approximately $(2.29,40)$, thus supporting our earlier findings.

Therefore, $x$ is approximately $2.29$.

A third and more common method of solving exponential equations of this form will be discussed later in the unit, as it requires the understanding and use of logarithms.

#### Example 8

Determine the $x$-intercept of the function $g(x) = \frac{1}{2}f(x) - 6$, where $f(x)$ is an exponential function of the form $f(x) = a(c^x), \ a \neq 0, \ c \gt 0, \ c \neq 1$, such that $f(x + 2) - f(x + 1) = 12f(x)$ for all $x \in \mathbb{R}$ and $f(-1) = \frac{3}{2}$.

??? success "Solution"

    We first determine the equation of the function, $f(x) = a(c^x)$ by finding the two unknowns $a$ and $c$.

    We are given

    $$
    f(x + 2) - f(x + 1) = 12f(x)
    $$

    Remembering $f(x) = a(c^x)$, we obtain

    $$
    a(c^{x + 2}) - a(c^{x + 1}) = 12a(c^x)
    $$

    Since $a \neq 0$, we can divide both sides of the equation by $a$ to obtain

    $$
    c^{x + 2} - c^{x + 1} = 12c^x
    $$

    $$
    c^{x + 2} - c^{x + 1} = 12c^x
    $$

    By applying the exponent law, $c^{m + n} = \left (c^m \right)\left( c^n\right)$, to each term on the left side of the equation, we see that $c^x$ is a factor of each term, giving

    $$
    \begin{align*} \left(c^x \right)( c^2 ) - \left (c^x \right)\left( c\right) &= 12 c^x \\ c^x (c^2 - c) &= 12c^x \end{align*}
    $$

    Now, $c^x \neq 0$ since $c \gt 0$, so

    $$
    \begin{align*} c^2 - c &= 12 \\ c^2 - c - 12 &= 0 \end{align*}
    $$

    We now have a quadratic equation in $c$, which can be solved here by factoring.

    $$
    \begin{align*} (c - 4)(c + 3) &= 0 \\ c=4 \text{ or } c &= -3 \end{align*}
    $$

    However, $f(x)$ is an exponential function so $c \gt 0$, therefore $c = 4$.

    We now know that $f(x) = a(4^x)$. Using $f(-1) = \frac{3}{2}$, we may solve for $a$.

    $$
    \begin{align*} a(4^{-1}) &= \frac{3}{2} \\ \frac{a}{4} &= \frac{3}{2} \\ \therefore a &= 6 \end{align*}
    $$

    Thus, $f(x) = 6(4^x)$ and

    $$
    \begin{align*} g(x) &= \frac{1}{2}f(x) - 6 \\ &= \frac{1}{2}\Big(6(4^x)\Big) - 6 \\ &= 3(4^x) - 6 \end{align*}
    $$

    Therefore,

    $$
    g(x) = 3(4^x)-6
    $$

    To determine the $x$-intercept, we set $g(x) = 0$.

    $$
    \begin{align*} 0 &= 3(4^x) - 6 \\ 3(4^x) &= 6 \\ 4^x &= 2 \\ 2^{2x} &= 2 \\ \therefore 2x &= 1 \\ x &= \frac{1}{2} \end{align*}
    $$

    Therefore, the $x$-intercept of $g(x) = 3(4^x) - 6$ is at $\left( \frac{1}{2}, 0 \right)$.

## Lesson Part 3

### Summary

<!-- -->

-   Some exponential equations can be solved algebraically by expressing the power on each side of the equation with a common base and using the property that $x=y$ when $c^x=c^y$. Exponent laws may need to be applied to simplify the exponential expressions first.
-   Exponential equations with powers that cannot be expressed using a common base can be solved using graphing technology, or an approximate solution can be obtained using a systematic trial and error method.

## Graphing Tool

See the graphing tool in the side navigation.

## Exercises

1.  Solve for $x$. Verify your answer using substitution.

    <!-- -->

    a.  $\left(\frac{1}{5}\right)^x=125$
    b.  $7^{x+2}=\frac{1}{49}$
    c.  $9^{x-3}=27$
    d.  $4^{3-5x}=1$
    e.  $2^{x-5}=4^{2-x}$
    f.  $\left(\frac{1}{25}\right)^{x-1}=\sqrt{125}$
    g.  $\sqrt{8^{x+1}}=\frac{1}{32}$
    h.  $\left(\sqrt[3]{36}\right)^x=\dfrac{1}{6^{x-1}}$
    i.  $\dfrac{27^{x+3}}{81^{x-1}}=9$

2.  Find the root(s).

    <!-- -->

    a.  $6(4^x)=48$
    b.  $16^{4x+1}+3=131$
    c.  $2\left(\frac{1}{3}\right)^{x+1}-13=5$
    d.  $27^{x^2}=3(9^{-x})$
    e.  $\left(\dfrac{1}{4^x}\right)^{x-4}=\dfrac{16^{x-3}}{2^x}$
    f.  $5^x\left(25\right)^\frac{1}{x^2}=125$

3.  Determine the approximate value of $x$ to three decimal places of accuracy. Verify your answer using graphing technology.

    <!-- -->

    a.  $4^x=200$
    b.  $5^\frac{x}{2}=30$
    c.  $25=4\left(\frac{3}{2}\right)^x$
    d.  $5\left(3^{x}\right)-4=23$

4.  Determine all possible values for $x$.

    <!-- -->

    a.  $2^{2x}-9(2^x)+8=0$
    b.  $6^{2x}-36=0$
    c.  $2\left(4^{2x}\right)+4^x=1$
    d.  $5(25^x)-26(5^x)+5=0$
    e.  $4^x-5(2)^{x+2}+64=0$
    f.  $3^x-6\left(\sqrt{3}\right)^{x}-27=0$

5.  If $4(\sqrt{2^x})-\dfrac{5}{\sqrt{2^x}}=-1$, find $x$.

6.  <!-- -->

    a.  Consider the equation $2^{x+3}-2^x=56$. Determine the corresponding factor when $2^x$ is factored out of the two terms on the left side of the equation.

        $$
        2^x \left( ? \right) = 56
        $$

        Use your findings to solve the equation.

    b.  Solve for $x$.

        <!-- -->

        i.  $4^{x+2}-4^x=\frac{15}{8}$
        ii. $5^{2-x}+5^{1-x}=6\sqrt{5}$
        iii. $5^{x+2}+2^{x+1}=2^{x+5}+13(5^x)$

7.  Determine the point of intersection of the functions $f(x)=2(3^{x-2})$ and $g(x)=6\left(\frac{1}{9}\right)^x$. Illustrate the situation graphically.

8.  Solve each of the following systems of equations.

    <!-- -->

    a.  $\begin{aligned} 5^{2x+y} &= 625 \\ 25^{x+2y} &= \frac{1}{25} \end{aligned}$
    b.  $\begin{aligned} \left( \frac{1}{8} \right)^y \left( 2^z \right) &= 128 \\ 3^{x+z} &= 729 \\ \frac{4^{x + \frac{1}{2}y}}{64} &= \frac{512}{8^z} \\ \end{aligned}$

9.  Consider the function $g(x)=4f(x)+5$ where $f(x)$ is an exponential function of the form $f(x)=a\left(c^x\right)$, $a\neq0, c \gt 0, c\neq1$, such that $f(x+2)-6f(x+1)=27f(x)$ for all $x\in\mathbb{R}$ and $f(-1)=\frac{1}{6}$. For what values of $x$ is $g(x) \gt 7$?

10. Determine the roots of the equation $5^{x-1}\left(\sqrt{5}\right)^{\frac{6}{x^2}}-125=0$.

??? success "Answers"

    1.  <!-- -->

        a.  $x = -3$
        b.  $x = -4$
        c.  $x = \frac{9}{2}$
        d.  $x = \frac{3}{5}$
        e.  $x = 3$
        f.  $x = \frac{1}{4}$
        g.  $x = -\frac{13}{3}$
        h.  $x = \frac{3}{5}$
        i.  $x = 11$

    2.  <!-- -->

        a.  $x = \frac{3}{2}$
        b.  $x = \frac{3}{16}$
        c.  $x = -3$
        d.  $x = -1, \frac{1}{3}$
        e.  $x = -\frac{3}{2}, 4$
        f.  $x = 1, 1\pm\sqrt{3}$

    3.  <!-- -->

        a.  $x = 3.822$
        b.  $x = 4.227$
        c.  $x = 4.520$
        d.  $x = 1.535$

    4.  <!-- -->

        a.  $x = 0, 3$
        b.  $x = 1$
        c.  $x = -\frac{1}{2}$
        d.  $x = -1, 1$
        e.  $x = 2, 4$
        f.  $x = 4$

    5.  $x = 0$

    6.  <!-- -->

        a.  Corresponding factor is $7$; $x =3$

        b.  <!-- -->

            i.  $x = -\frac{3}{2}$
            ii. $x = \frac{1}{2}$
            iii. $x = 1$

    7.  $\left(1,\frac{2}{3}\right)$\
        ![The graphs of f(x)=2(3^(x-1)) and g(x)=6(1/9)^x that intersect at the point (1, 2/3)](../../../assets/cemc/advanced-functions-and-pre-calculus/a69b16f6-answer7.png)

    8.  <!-- -->

        a.  $x=3, y=-2$
        b.  $x=2, y=-1, z=4$

    9.  $x \gt -\frac{1}{2}, x\in\mathbb{R}$

    10. $x=1,\dfrac{3\pm\sqrt{21}}{2}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\begin{aligned} 6(4^x) &= 48 \\ 4^x &= 8 \\ 2^{2x} &= 2^3 \\ \therefore 2x &= 3 \\ x &= \tfrac{3}{2} \end{aligned}$
        b.  $\begin{aligned} 16^{4x+1}+3 &= 131 \\ 16^{4x+1} &= 128 \\ \left(2^4\right)^{4x+1} &= 2^7 \\ \therefore 4(4x+1) &= 7 \\ 16x+4 &= 7 \\ x &= \tfrac{3}{16} \end{aligned}$
        c.  $\begin{aligned} 2 \left(\frac{1}{3}\right)^{x+1}-13 &= 5 \\ 2\left(\frac{1}{3}\right)^{x+1} &= 18 \\ \left(\frac{1}{3}\right)^{x+1} &= 9 \\ 3^{-(x+1)} &= 3^2 \\ \therefore -(x+1) &= 2 \\ x &= -3 \end{aligned}$
        d.  $\begin{aligned} 27^{x^2} &= 3(9^{-x}) \\ \left(3^3\right)^{x^2} &= 3\left(3^2\right)^{-x} \\ 3^{3x^2} &= 3^{1-2x} \\ \therefore 3x^2 &= 1-2x \\ 3x^2+2x-1 &= 0 \\ (3x-1)(x+1) &= 0 \\ x &= -1, \tfrac{1}{3} \end{aligned}$
        e.  $\begin{aligned} \left(\frac{1}{4^x}\right)^{x-4} &= \frac{16^{x-3}}{2^x} \\ \left(2^{-2x}\right)^{x-4} &= \frac{\left(2^4\right)^{x-3}}{2^x} \\ 2^{-2x^2+8x} &= 2^{4x-12-x} \\ \therefore -2x^2+8x &= 3x-12 \\ 2x^2-5x-12 &= 0 \\ (2x+3)(x-4) &= 0 \\ x &= -\tfrac{3}{2}, 4 \end{aligned}$
        f.  $\begin{aligned} 5^x\left(25\right)^\frac{1}{x^2} &= 125 \\ 5^x\left(5^2\right)^\frac{1}{x^2} &= 5^3 \\ 5^{x+\frac{2}{x^2}} &= 5^3 \\ \therefore x+\frac{2}{x^2} &= 3 \\ x^3+2 &= 3x^2 \\ x^3-3x^2+2 &= 0 \\ (x-1)(x^2-2x-2) &= 0 \\ x &= 1, 1\pm\sqrt{3} \end{aligned}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} 2^{2x}-9(2^x)+8 &= 0 \\ \left( 2^x \right)^2 - 9(2^x) + 8 &= 0 \end{align*}
            $$

            Let $a=2^x$. Then,

            $$
            \begin{align*} a^2-9a+8 &= 0 \\ (a-1)(a-8) &= 0 \\ a &= 1, 8 \end{align*}
            $$

            So $2^x=1$ or $2^x=8$. Therefore, $x=0, 3$.

        b.  &nbsp;

            $$
            \begin{align*} 6^{2x} - 36 &= 0 \\ \left( 6^x \right)^2 - 36 &= 0 \end{align*}
            $$

            Without substitution, $(6^x-6)(6^x+6)=0$, so $6^x=6$ or $6^x=-6$. Therefore, $x=1$. (Note: $6^x=-6$ has no solution.)

        c.  &nbsp;

            $$
            \begin{align*} 2\left(4^{2x}\right)+4^x &= 1 \\ 2\left(4^{2x}\right)+4^x-1 &= 0 \end{align*}
            $$

            Let $a=4^x$. Then,

            $$
            \begin{align*} 2a^2+a-1 &= 0 \\ (2a-1)(a+1) &= 0 \\ a &= \frac{1}{2}, -1 \end{align*}
            $$

            so $4^x=\frac{1}{2}$ or $4^x=-1$, and hence $2^{2x}=2^{-1}$. (Note: $4^{x}=-1$ has no solution.) Therefore, $x=-\frac{1}{2}$.

        d.  &nbsp;

            $$
            \begin{align*} 5(25^x)-26(5^x)+5 &= 0 \\ 5\left(5^{2x}\right)-26(5^x)+5 &= 0 \\ 5\left(5^x\right)^2-26(5^x)+5 &= 0 \end{align*}
            $$

            Let $a=5^x$. Then,

            $$
            \begin{align*} 5a^2-26a+5 &= 0 \\ (5a-1)(a-5) &= 0 \\ a &= \frac{1}{5}, 5 \end{align*}
            $$

            So $5^x=\frac{1}{5}$ or $5^x=5$. Therefore $x=-1, 1$.

        e.  &nbsp;

            $$
            \begin{align*} 4^x-5(2)^{x+2}+64 &= 0 \\ 2^{2x}-5(2^x)(2^2)+64 &= 0 \\ \left(2^x\right)^2-20(2^x)+64 &= 0 \end{align*}
            $$

            Without substitution, $(2^x-4)(2^x-16)=0$, so $2^x=4$ or $2^x=16$. Therefore, $x=2, 4$.

        f.  &nbsp;

            $$
            \begin{align*} 3^x-6\left(\sqrt{3}\right)^{x}-27 &= 0 \\ \left(\sqrt{3}^2\right)^{x}-6\left(\sqrt{3}\right)^{x}-27 &= 0 \\ \left(\sqrt{3}^x\right)^{2}-6\left(\sqrt{3}\right)^{x}-27 &= 0 \end{align*}
            $$

            Let $a=\sqrt{3}^{x}$. Then,

            $$
            \begin{align*} a^2-6a-27 &= 0 \\ (a+3)(a-9) &= 0 \\ a &= -3, 9 \end{align*}
            $$

            So $\sqrt{3}^{x}=-3$ or $\sqrt{3}^{x}=9$. Hence, $3^{\frac{1}{2}x}=3^2$. (Note: $3^{\frac{1}{2}x}=-3$ has no solution.) Therefore $x=4$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The corresponding factor is $7$ since

            $$
            \begin{align*} 2^{x+3}-2^x &= 56 \\ 2^{x}\left(2^3-1\right) &= 56 \\ 2^{x}(7) &= 56 \\ 2^{x} &= 8 \\ 2^{x} &= 2^3 \\ \therefore x &= 3 \end{align*}
            $$

        b.  <!-- -->

            i.  &nbsp;

                $$
                \begin{align*} 4^{x+2}-4^x &= \frac{15}{8} \\ 4^{x}\left(4^2-1\right) &= \frac{15}{8} \\ 4^{x}\left(15\right) &= \frac{15}{8} \\ 4^{x} &= \frac{1}{8} \\ 2^{2x} &= 2^{-3} \\ \therefore x &= -\frac{3}{2} \end{align*}
                $$

            ii. &nbsp;

                $$
                \begin{align*} 5^{2-x}+5^{1-x} &= 6\sqrt{5} \\ 5^{-x}\left(5^2+5\right) &= 6\sqrt{5} \\ 5^{-x}\left(30\right) &= 6\sqrt{5} \\ 5^{-x} &= \frac{6\sqrt{5}}{30} \\ 5^{-x} &= 5^{-\frac{1}{2}} \end{align*}
                $$

                So $-x=-\frac{1}{2}$, and therefore $x = \frac{1}{2}$.

            iii. &nbsp;

                $$
                \begin{align*} 5^{x+2}+2^{x+1} &= 2^{x+5}+13(5^x) \\ 5^{x+2}-13(5^x) &= 2^{x+5}-2^{x+1} \\ 5^x\left(5^2-13\right) &= 2^x\left(2^5-2\right) \\ 5^x\left(12\right) &= 2^x\left(30\right) \\ 2\left(5^x\right) &= 5\left(2^x\right) \\ 5^{x-1} &= 2^{x-1} \end{align*}
                $$

                So $x-1=0$, and therefore, $x = 1$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Simplifying the first equation gives

            $$
            \begin{align*} 5^{2x+y}=625 \\ 5^{2x+y}=5^4 \end{align*}
            $$

            and thus

            $$
            2x+y=4 \tag{1}
            $$

            Simplifying the second equation gives

            $$
            \begin{align*} 25^{x+2y}=\frac{1}{25} \\ 25^{x+2y}=25^{-1} \end{align*}
            $$

            thus

            $$
            x+2y=-1 \tag{2}
            $$

            $2 \times (1) - (2)$ gives $3x = 9$, so $x = 3$.

            Substituting $x = 3$ into $(1)$ gives $2(3) + y = 4$, so $y = -2$.

            Therefore, $x=3, y=-2$.

        b.  Simplifying the first equation gives

            $$
            \begin{align*} \left(\frac{1}{8}\right)^y\left(2^z\right) &= 128 \\ \left(2^{-3}\right)^y\left(2^z\right) &= 2^7 \end{align*}
            $$

            and therefore

            $$
            -3y+z=7 \tag{1}
            $$

            Rewriting the second equation gives

            $$
            \begin{align*} 3^{x+z} &= 729 \\ 3^{x+z} &= 3^6 \end{align*}
            $$

            and therefore,

            $$
            x+z=6 \tag{2}
            $$

            Rearranging the third equation, gives

            $$
            \begin{align*} \frac{4^{x+\frac{1}{2}y}}{64} &= \frac{512}{8^z} \\ \frac{\left(2^2\right)^{x+\frac{1}{2}y}}{2^6} &= \frac{2^9}{2^{3z}} \\ 2^{2x+y-6} &= 2^{9-3z} \end{align*}
            $$

            Therefore,

            $$
            2x+y-6=9-3z \tag{3}
            $$

            From $(1)$, $y = \frac{7-z}{-3}$.

            From $(2)$, $x = 6-z$.

            Substituting $(1)$ and $(2)$ into $(3)$,

            $$
            \begin{align*} 2(6-z)+\frac{7-z}{-3}+3z &= 15 \\ -6(6-z)+7-z-9z &= -45 \\ -36+6z+7-z-9z &= -45 \\ -4z &= -16 \\ \therefore z &= 4 \end{align*}
            $$

            Substituting $z=4$ into $(1)$ and $(2)$ we have $y=-1$ and $x=2$.

            Therefore, $x=2, y=-1, z=4$.

    9.  There is no solution provided for this question.

    10. &nbsp;

        $$
        \begin{align*} 5^{x-1}\left(\sqrt{5}\right)^{\frac{6}{x^2}}-125 &= 0 \\ 5^{x-1}\left(5^\frac{1}{2}\right)^\frac{6}{x^2} &= 5^3 \\ 5^{x-1}\left(5^\frac{3}{x^2}\right) &= 5^3 \\ 5^{x-1+\frac{3}{x^2}} &= 5^3 \\ \therefore x-1+\frac{3}{x^2} &= 3 \\ x^2(x-1)+3 &= 3\left(x^2\right) \\ x^3-x^2+3 &= 3x^2 \\ x^3-4x^2+3 &= 0 \end{align*}
        $$

        For $f(x)=x^3-4x^2+3, f(1)=0$ so, according to the factor theorem, $x-1$ is a factor of $f(x)$. We can now use long division, synthetic division, or the have and need method to determine the corresponding factor.

        $$
        \begin{align*} x^3-4x^2+3 &= 0 \\ (x-1)(x^2-3x-3) &= 0 \end{align*}
        $$

        so $x-1=0$ or $x^2-3x-3=0$, and hence $x=1$ or $x=\dfrac{3\pm\sqrt{(-3)^2-4(1)(-3)}}{2}$.

        Therefore, $x=1,\dfrac{3\pm\sqrt{21}}{2}$.
