---
title: "Equations of Polynomial Functions in Factored Form"
source: "https://courseware.cemc.uwaterloo.ca/8/43/assignments/118"
course: "Advanced Functions and Pre-Calculus"
---

# Equations of Polynomial Functions in Factored Form

## Lesson Part 1

### In This Module

<!-- -->

-   We will be determining the equation of a polynomial function given its zeros.

### Families of Polynomial Functions

A family of $n^{th}$ degree polynomial functions that share the same $x$-intercepts can be defined by $f(x)=k(x-a_1)(x-a_2)\cdots(x-a_n)$ where $k$ is the leading coefficient, $k \in \mathbb{R}$, $k \neq 0$ and $a_1,a_2,a_3, \ldots, a_n$ are the zeros of the function.

We can use this general equation to find the equation of a family of polynomial functions with a given set of zeros.

#### Example 1

Consider a cubic polynomial function with zeros at $x=-2$, $0$, and $3$.

??? success "Solution"

    Substituting the values of the zeros into the general form, we can create an equation for the family of such functions.

    $$
    \begin{align*} f(x) &= k(x-(-2))(x-0)(x-3) \\ &=k(x+2)(x)(x-3) \end{align*}
    $$

    The factor $x$ appears lost within the list of factors. So when an $x$-factor occurs in the equation, it is typically listed as the first factor after the leading coefficient.

    $$
    f(x) = kx(x+2)(x-3), k \in \mathbb{R}, k\neq 0
    $$

    We complete the equation of the family by defining $\in \mathbb{R}, k\neq 0$.

    ![A graph of three cubic functions belonging to the family of functions with zeros at -2, 0, 3. The three functions have leading coefficients, k equal to negative 0.5, 1, and 1.5.](../../../assets/cemc/advanced-functions-and-pre-calculus/ffd8212b-example1pic.png)

    As you can see by the graph, changing the value of $k$ changes the shape of the graph and the end behaviour, but all functions in this family have the same $x$-intercepts.

#### Example 2

Determine the general equation of a quartic function with end behaviour $f(x) \rightarrow -\infty$ as $x \rightarrow \pm\infty$, a zero at $x=\frac{1}{2}$, and another at $x=4$ of multiplicity $3$.

??? success "Solution"

    Two zeros are given. The zero at $x= \frac{1}{2}$ could come from the factor of $\left(x -\frac{1}{2}\right)$ or $(2x - 1)$. It is more convenient to use the $(2x - 1)$ as the factor. We can build the factor by rearranging the equation $x = \frac{1}{2}$ as shown.

    $$
    \begin{align*} x &= \frac{1}{2} \\ 2x &= 1 \\ 2x-1 &= 0 \end{align*}
    $$

    There is a zero at $x = 4$ and therefore, $(x - 4)$ must also be a factor of this equation. The zero at $x = 4$ has an order or multiplicity of $3$. This means that there are three factors of $(x - 4)$ in the equation of the function.

    $$
    \begin{align*} x&=4 \\ x-4&=0 \end{align*}
    $$

    Therefore, the factors $(2x-1)$ and $(x-4)$ will produce the necessary zeros. So,

    $$
    \begin{align*} y&=k(2x-1)(x-4)(x-4)(x-4)\\ &=k(2x-1)(x-4)^3 \end{align*}
    $$

    The information about the end behaviour tells us the graph of the function opens downward.

    This implies a negative leading coefficient, so we must include this restriction when defining the family of functions described.

    The general equation for the family of functions with the given zeros would be

    $$
    y=k(2x-1)(x-4)^3, k\lt 0, k \in \mathbb{R}
    $$

    $\begin{aligned} y &= -0.25(2x-1)(x-4)^3 \\ y &= -0.1(2x-1)(x-4)^3 \\ y &= -0.05(2x-1)(x-4)^3 \end{aligned}$

    ![A graph of the three cubic functions belonging to the same family.](../../../assets/cemc/advanced-functions-and-pre-calculus/92768981-example2pic.png)

    Notice on the graph shown here, there are three specific functions in the family:

    $\begin{aligned} y &= -0.25(2x-1)(x-4)^3 \\ y &= -0.1(2x-1)(x-4)^3 \\ y &= -0.05(2x-1)(x-4)^3 \end{aligned}$

    The values used for the leading coefficient, $k$, are quite small. This was necessary to display these three functions in a smaller window, as the $y$-values of this cubic function will grow very quickly.

## Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 2

### Families of Polynomial Functions

#### Example 3

Determine the equation of the quartic function with zeros at $x=-\frac{7}{5}$, $0$, and $2$. The zero at $x=2$ is a turning point on the graph and the function passes through $(-1,-9)$.

??? success "Solution"

    In this example, along with the zeros, the coordinates of an extra point are given. The additional point guarantees a unique shape to the curve and a specific equation can be found to satisfy the conditions.

    <!-- -->

    -   For the zero at $x = -\frac{7}{5}$, we will use the factor $(5x + 7$).

        $$
        \begin{align*} x &= -\frac{7}{5} \\ 5x &= -7 \\ 5x + 7 &= 0 \end{align*}
        $$

    -   A zero at the origin means $x$ is a factor.

        $$
        x= 0
        $$

    -   A turning point, an $x$-intercept at $x = 2$, implies a zero of order $2$ and hence two factors of $(x - 2)$.

        $$
        \begin{align*} x &= 2 \\ x - 2 &= 0 \end{align*}
        $$

    The factors are $(5x+7)$, $x$, and $(x-2)$.

    Begin with the equation of the family of functions with the given zeros. The family of functions with the given zeros will be defined by

    $$
    y=kx(5x+7)(x-2)^2
    $$

    Factors should be arranged in the order of multiplicity, unless one of the factors is $x$, in which case $x$ should be placed first, following the numerical coefficient.

    Here, $x$ appears first and the factor $x - 2$ has multiplicity $2$ so typically appears last.

    ![Sketch of the function passing through the point (-1,-9).](../../../assets/cemc/advanced-functions-and-pre-calculus/b0e7d4a7-example3pic.png)

    Since the point $(-1, -9)$ is on the graph of the function, then it must satisfy the equation of the function. When we substitute the coordinates of the point in for $x$ and $y$, we can determine the value of $k$, such that the point satisfies the equation.

    $$
    y=kx(5x+7)(x-2)^2
    $$

    Substitute the point $(-1,-9)$ into the equation for $x$ and $y$ to determine the value of $k$.

    $$
    \begin{align*} -9 &= k(-1)(5(-1)+7)(-1-2)^2 \\ -9 &= k(-1)(2)(-3)^2 \\ -9 &= k(-18) \\ k &= \dfrac{1}{2} \end{align*}
    $$

    The value $k =\frac{1}{2}$. Therefore,

    $$
    f(x)=\frac{1}{2}x(5x+7)(x-2)^2
    $$

    Note that a zero cannot be used to determine the value of $k$.

    For example, substituting in $(2, 0)$ would result in the right side of the equation equaling $0$ and eliminating $k$.

    $$
    \begin{align*}0&=k(2)(5(2)+7)(2-2)^2\\0&=k(2)(17)(0)^2\\0&=0\end{align*}
    $$

    As well, graphically, a zero cannot be used to define a unique shape for the function.

    This procedure can also be used to find the equation of a polynomial function whose graph is given.

    You simply identify the zeros, checking behaviour at the zeros to determine the order of the zero, and choose a point on the graph other than a zero to determine the unique value of $k$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/88945461-determine-2.png)

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/525385bf-determine-3.png)

## Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Families of Polynomial Functions

#### Example 4

Determine the equation of the family of cubic functions with zeros at $x=-1$, $3 \pm 2\sqrt{3}$.

??? success "Solution"

    The factors in the equation are $(x+1)$, $\left(x-\left(3+2\sqrt{3}\right)\right)$, and $\left(x-\left(3-2\sqrt{3}\right)\right).$

    $$
    y = k(x+1)\left(x-\left(3+2\sqrt{3}\right)\right)\left(x-\left(3-2\sqrt{3}\right)\right)
    $$

    We should not leave the equation in this form. The factors involving the irrational zeros can be multiplied to create a quadratic factor with rational coefficients.

    By regrouping the terms in the last two brackets containing the radicals, we can create two factors that pattern difference of perfect squares and can therefore expand as such, making the process easier to carry out.

    $$
    y = k(x+1)\left(\textcolor{NavyBlue}{(x-3)}-\textcolor{BrickRed}{2\sqrt{3}}\right)\left(\textcolor{NavyBlue}{(x-3)}+\textcolor{BrickRed}{2\sqrt{3}}\right) \qquad \qquad (\textcolor{NavyBlue}{a}-\textcolor{BrickRed}{b})(\textcolor{NavyBlue}{a}+\textcolor{BrickRed}{b})
    $$

    We now have $\left((x - 3)^{2} - (2 \sqrt{3})^{2} \right)$.

    $$
    y = k(x+1)\left(\textcolor{NavyBlue}{\left(x-3\right)^2}-\textcolor{BrickRed}{\left(2\sqrt{3}\right)^2}\right) \qquad\qquad\qquad\qquad (\textcolor{NavyBlue}{a^2}-\textcolor{BrickRed}{b^2})
    $$

    We then square these two terms within that last factor and simplify.

    $$
    y = k(x+1)(\textcolor{NavyBlue}{x^2-6x+9}-\textcolor{BrickRed}{12})
    $$

    Therefore,

    $$
    y=k(x+1)(x^2-6x-3), k \neq 0, k \in \mathbb{R}
    $$

    We are left here with the general equation for the family of cubic functions, since no additional point other than the zeros is given.

    This graph illustrates the graph of the family member with $k=1$:

    ![The graph of the function y equals open brack x plus 1 close bracket squared times open bracket x squared minus 6x minus 3 close bracket.](../../../assets/cemc/advanced-functions-and-pre-calculus/8a61afab-example4pic.png)

### Another Approach for Finding a Quadratic Factor

Before looking at our next example, let's take a look at another approach for finding a quadratic factor within a polynomial function.

If $r_1$ and $r_2$ are the roots of a quadratic equation, then the equation is of the form

$$
x^2-\left(r_1+r_2\right)x+r_1r_2=0
$$

This formula can be derived by expanding and simplifying the quadratic equation with roots $r_1$ and $r_2$.

$$
\begin{align*} 0 &= \left(x-r_1\right)\left(x-r_2\right) \\ 0 &= x^2-r_1x-r_2x+r_1r_2 \\ 0 &= x^2-\left(r_1+r_2\right)x+r_1r_2 \end{align*}
$$

So, we can build a quadratic equation, given the two roots, using

$$
x^2-(\textcolor{BrickRed}{\text{sum of the roots}})x+(\textcolor{BrickRed}{\text{product of the roots}})=0
$$

We will use this method for the next example involving both radical and non-real zeros.

#### Check Your Understanding D

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 5

Determine the equation of the polynomial function with two real zeros $x=-5\pm\sqrt{2}$, two non-real zeros $x=1\pm i\sqrt{3}$, and a $y$-intercept of $-46$.

??? success "Solution"

    **Note:** For those less familiar with complex numbers, $i^2=-1$. Thus, $i=\sqrt{-1}$. Non-real roots such as $1\pm\sqrt{-3}$ are expressed as $1\pm i\sqrt{3}$.

    We will build the quadratic factors using the fact that they are of the form

    $$
    x^2-(\textcolor{BrickRed}{\text{sum of the roots}})x+(\textcolor{BrickRed}{\text{product of the roots}})
    $$

    For the zeros $x=-5\pm\sqrt{2}$, the sum of the roots is

    $$
    \left(-5+\sqrt{2}\right)+\left(-5-\sqrt{2}\right)=-10
    $$

    and the product of the roots is

    $$
    \begin{align*} \left(-5+\sqrt{2})(-5-\sqrt{2}\right) &= 25-5\sqrt{2}+5\sqrt{2}-2 \\ &=23 \end{align*}
    $$

    Thus, the quadratic factor producing these zeros is $x^2+10x+23$.

    For the zeros $x=1\pm i\sqrt{3}$, the sum of the roots is

    $$
    \left(1+i\sqrt{3}\right)+\left(1-i\sqrt{3}\right)=2
    $$

    and the product of the roots is

    $$
    \begin{align*} \left(1+i\sqrt{3}\right)\left(1-i\sqrt{3}\right) &= 1-i\sqrt{3}+i\sqrt{3}-3i^2 \\ &= 1-3(-1) \\ &= 4 \end{align*}
    $$

    So, the quadratic factor producing these zeros is $x^2-2x+4$.

    The family of polynomial functions with the given zeros would be defined by

    $$
    y=k(x^2+10x+23)(x^2-2x+4)
    $$

    This specific function has a $y$-intercept of $-46$. So we may use the coordinates $(0, -46)$ to determine the value of $k$ and therefore find the equation of the polynomial function described in the problem.

    Now, substitute in the $y$-intercept $(0,-46)$ to determine the value of $k$.

    $$
    \begin{align*} -46 &= k(0^2+10(0)+23)(0^2-2(0)+4) \\ -46 &= 92k \\ k &= -\dfrac{1}{2} \end{align*}
    $$

    Therefore, the equation of the polynomial function is $y=-\dfrac{1}{2}(x^2+10x+23)(x^2-2x+4)$.

    This is the graph of the function. Note that only the real zeros result in $x$-intercepts on the graph.

    ![The graph of the function y equals negative 0.5 times open bracket x squared plus 10x plus 23 close bracket times open bracket x squared minus 2x plus 4 close bracket.](../../../assets/cemc/advanced-functions-and-pre-calculus/fe8329a0-example5pic.png)

## Lesson Part 4

### Another Approach for Finding Factors

#### Example 6

**a.** Given a cubic function, $f(x)=ax^3+bx^2+cx+d$, determine the formulas for the sum and product of the roots of the equation $f(x)=0$ in terms of $a$, $b$, $c$, and $d$.

??? success "Solution"

    In our last example, we are asked to determine the formulas for the sum and the product of the roots of a general cubic equation, much like we did for the quadratic equation previously.

    We will begin by letting $r_1$, $r_2$, and $r_3$ be the three roots of the equation $ax^3+bx^2+cx+d=0$.

    Then, $0=\left(x-r_1\right)\left(x-r_2\right)\left(x-r_3\right)$. Expanding and simplifying, we get

    $$
    \begin{align*} 0 &= \left(x - r_1\right)\left(x - r_2\right)\left(x - r_3\right) \\ &= \left(x^2 - r_2x - r_1x + r_1r_2\right)\left(x - r_3\right) \\ &= \left(x^2 - \left(r_1 + r_2\right)x + r_1r_2\right)\left(x - r_3\right) \\ &= \left(x^3 - r_3x^2 -\left(r_1 + r_2\right)x^2 + r_3\left(r_1 + r_2\right)x + r_1r_2x - r_1r_2r_3\right) \\ &= x^3 - \left(r_1 + r_2 + r_3\right)x^2 + \left(r_1r_2 + r_2r_3 + r_1r_3\right)x - r_1r_2r_3 \end{align*}
    $$

    The result is the standard form of the equation with coefficients in terms of the roots, $r_1$, $r_2$, and $r_3$.

    We can now return to the standard form of the equation $ax^3+bx^2+cx+d=0$ and express this equation with a leading coefficient of $1$ by dividing both sides of the equation by $a$.

    $x^3+\frac{b}{a}x^2+\frac{c}{a}x+\frac{d}{a}=0$, since $a\neq0$. Otherwise, the function would not be cubic.

    These two general forms are equivalent.

    $$
    x^3\textcolor{BrickRed}{+\frac{b}{a}}x^2\textcolor{NavyBlue}{+\frac{c}{a}}x\textcolor{Mulberry}{+\frac{d}{a}}=0 \\ x^3\textcolor{BrickRed}{-\left(r_1+r_2+r_3\right)}x^2\textcolor{NavyBlue}{+\left(r_1r_2+r_2r_3+r_1r_3\right)}x\textcolor{Mulberry}{-r_1r_2r_3}=0
    $$

    By setting them equal and equating the corresponding coefficients, we can obtain the following three equations.

    $$
    \begin{align*} -\left(r_1+r_2+r_3\right) &= \dfrac{b}{a} \\ r_1+r_2+r_3 &= -\dfrac{b}{a} \tag{1} \end{align*}
    $$

    $$
    \begin{align*} -r_1r_2r_3 &= \dfrac{d}{a} \\ r_1r_2r_3 &= -\dfrac{d}{a} \tag{2} \end{align*}
    $$

    $$
    r_1r_2+r_2r_3+r_1r_3 = \dfrac{c}{a} \tag{3}
    $$

    Therefore, for a cubic equation $ax^3+bx^2+cx+d=0$, the sum of the roots is given by $-\frac{b}{a}$ and the product of the roots is given by $-\frac{d}{a}$.

    A third formula states the sum of the products of all possible distinct pairs of roots is given by $\frac{c}{a}$.

#### Example 6

**b.** If $p$, $q$, and $r$ are the zeros of the function $f(x) = x^3-7x^2+13x-6$, find the value of

<!-- -->

i.  $\dfrac{1}{pq}+\dfrac{1}{qr}+\dfrac{1}{pr}$.

??? success "Solution"

    We simplify this expression by finding a common denominator and adding terms to obtain the sum of the zeros divided by the product of the zeros.

    $$
    \dfrac{1}{pq}+\dfrac{1}{qr}+\dfrac{1}{pr}=\dfrac{p+q+r}{pqr}
    $$

    The zeros, $p$, $q$, and $r$ of the function

    $$
    f(x)=x^3-7x^2+13x-6
    $$

    are the roots of the equation

    $$
    0=x^3-7x^2+13x-6
    $$

    Therefore, the sum of the zeros is going to be given by $- \frac{b}{a}$. So for this equation,

    $$
    p+q+r =-\dfrac{b}{a} = -\dfrac{-7}{1} =7
    $$

    The product of the zeros will be given by $-\frac{d}{a}$ and therefore is given by

    $$
    pqr = -\dfrac{d}{a} = -\dfrac{-6}{1} = 6
    $$

    Hence, the expression given can be simplified to

    $$
    \frac{1}{pq}+\frac{1}{qr}+\frac{1}{pr}=\frac{p+q+r}{pqr}=\frac{7}{6}
    $$

#### Example 6

**b.** If $p$, $q$, and $r$ are the zeros of the function $f(x) = x^3-7x^2+13x-6$, find the value of

<!-- -->

ii. $(2+p)(2+q)(2+r)$.

??? success "Solution"

    If $p$, $q$, and $r$ are the zeros of the function, then $f(x)=k(x-p)(x-q)(x-r)$.

    However,

    $$
    f(x)=x^3-7x^2+13x-6
    $$

    Therefore $k=1$, since the leading coefficient of $f(x)$ is $1$.

    Now,

    $$
    \begin{align*} f(-2) &= (-2-p)(-2-q)(-2-r) \\ &= (-1)^3(2+p)(2+q)(2+r) \\ &= -(2+p)(2+q)(2+r) \end{align*}
    $$

    Now returning to the original equation of $f(x)$, we can see that $f(-2)$ must also equal $-68$.

    $$
    \begin{align*} f(-2) &= (-2)^3-7(-2)^2+13(-2)-6 \\ &= -68 \end{align*}
    $$

    By equating $-68$ to the expression found above,

    $$
    \begin{align*} -(2+p)(2+q)(2+r) &= -68 \\ (2+p)(2+q)(2+r) &= 68 \end{align*}
    $$

## Exercises

1.  Match each graph with the corresponding equation.

    <!-- -->

    a.  $y = -x(x - 2)^2$
    b.  $y = -(x - 2)(x^2 + 2x + 3)$
    c.  $y = x(x - 2)(x + 2)$
    d.  $y = \frac{1}{2}x^3(x - 2)$
    e.  $y = x(x + 2)^2$
    f.  $y = -2x(x + 2)(x - 2)$
    g.  $y = -(x - 2)^2(x + 2)^2$
    h.  $y = -(x - 2)(x^2 + 2x - 5)$

    I\. ![Quartic, negative leading coefficient, double zeros at x=-2, 2](../../../assets/cemc/advanced-functions-and-pre-calculus/2f57886a-exercise1i.png)

    II\. ![Cubic, negative leading coefficient, zero at x=2, y-int at 6](../../../assets/cemc/advanced-functions-and-pre-calculus/d379bf12-exercise1ii.png)

    III\. ![Cubic, positive leading coefficient, zero at x=0, -2](../../../assets/cemc/advanced-functions-and-pre-calculus/dda80012-exercise1iii.png)

    IV\. ![Cubic, negative leading coefficient, zero at x=0, -2, 2](../../../assets/cemc/advanced-functions-and-pre-calculus/4b59e9df-exercise1iv.png)

    V\. ![Cubic, negative leading coefficient, zero at x=0, 2](../../../assets/cemc/advanced-functions-and-pre-calculus/1c806da9-exercise1v.png)

    VI\. ![Quartic, positive leading coefficient, zero at x=0, 2](../../../assets/cemc/advanced-functions-and-pre-calculus/7618a525-exercise1vi.png)

    VII\. ![Cubic, negative leading coefficient, zero at x=2, y-int at -10](../../../assets/cemc/advanced-functions-and-pre-calculus/7c9cb0cb-exercise1vii.png)

    VIII\. ![Cubic, positive leading coefficient, zero at x=0, 2, -2](../../../assets/cemc/advanced-functions-and-pre-calculus/ccf68517-exercise1viii.png)

2.  State the equation of the family of polynomial functions satisfying the following conditions:

    <!-- -->

    a.  A cubic with zeros $x = -3, x = -\frac{1}{2},$ and $x = \frac{5}{3}$.
    b.  A sixth degree function with zeros $x = -2$ (order $2$), $x = 1$ (order $1$), and $x = 5$ (order $3$).
    c.  A quartic that passes through the origin and has a point of inflection at $\left(\frac{2}{3}, 0\right)$.
    d.  Cubic function, $x$-intercept at $x = -4$, a turning point at $(1, 0)$, and $f(x) \rightarrow -\infty$ as $x \rightarrow \infty$.
    e.  A quartic function with zeros at $x = \pm \sqrt{5}$ and $x = -1 \pm \sqrt{2}$.

3.  Given the graph of $y = f(x)$, determine a general equation for a family of polynomials with the same end behaviour and zeros of $f(x)$ (note: all zeros are integer in value).

    <!-- -->

    a.  ![Odd function, positive leading coefficient, zero at x=-6,-0.5,3.5](../../../assets/cemc/advanced-functions-and-pre-calculus/de778ae6-exercise3a.png)
    b.  ![Odd function, negative leading coefficient, zero at x=6, double zero at x=-7](../../../assets/cemc/advanced-functions-and-pre-calculus/841b5d22-exercise3b.png)
    c.  ![Even function, negative leading coefficient, zero at 4, zero of order 3 at x=0](../../../assets/cemc/advanced-functions-and-pre-calculus/66700e91-exercise3c.png)
    d.  ![Even function, negative leading coefficient, double zeros at x=-3, 4](../../../assets/cemc/advanced-functions-and-pre-calculus/8f72345c-exercise3d.png)
    e.  ![Even function, positive leading coefficient, zero at x=-2.5, zero of order 3 at x=3](../../../assets/cemc/advanced-functions-and-pre-calculus/8cadece0-exercise3e.png)
    f.  ![Even function, positive leading coefficient, zero at x=-4,-2,-1,4, double zero at x=3](../../../assets/cemc/advanced-functions-and-pre-calculus/33680b9c-exercise3f.png)

4.  State the equation of the quartic function with zeros $x = -\frac{1}{2}$ and $5$ (both of multiplicity 1) and $x = 2$ (multiplicity 2), having a $y$-intercept of $4$.

5.  Determine the equation given the graph of the polynomial function $y = g(x)$ with integer zeros.\
    ![Cubic, positive leading coefficient, zero at x=-1, 4, 6, passes through (1, 30)](../../../assets/cemc/advanced-functions-and-pre-calculus/7e68e0b7-exercise5.png)

6.  Find the general equation of the family of

    <!-- -->

    a.  quadratic functions with zeros $-3 - \sqrt{5}$ and $-3 + \sqrt{5}$.
    b.  cubic functions with zeros $0, 1 - 2\sqrt{3}$, and $1 + 2\sqrt{3}$.
    c.  quartic functions with zeros $-2, 1$, and $\pm 3i$.
    d.  quartic functions with zeros $3 \pm \sqrt{2}$ and $-4 \pm i\sqrt{3}$.

7.  Determine the equation of the quartic function with rational coefficients, zeros $4 - \sqrt{2}$ and $-3 + \sqrt{6}$, and a $y$-intercept of $-21$.

8.  The function $f(x) = \frac{1}{4}(x - 2)^2(x + 2)^2$ has a turning point at $(0, 4)$. Determine

    <!-- -->

    a.  The intervals where $f(x)$ is positive and negative.
    b.  The intervals where $f(x)$ is increasing and decreasing.

9.  <!-- -->

    a.  Determine the equation of the cubic function with zeros $-1, \frac{2}{3},$ and $3$, passing through $(4, 5)$.
    b.  Determine the $y$-intercept of the function found in part (a) and sketch its graph.
    c.  State the equation of the cubic function that is a reflection in the $x$-axis of the function described in part (a).
    d.  Determine algebraically the equation of the cubic function that is a reflection in the $y$-axis of the function described in part (a).

10. The function $f(x) = x(x + 1)(x - 2)$ is reflected in the $x$-axis, stretched horizontally from the $y$-axis by a factor of $2$, and translated $3$ units to the right. State the equation of the new function in simplest form and determine its zeros.

11. If $s, t,$ and $u$ are the zeros of $y = 2x^3 + 5x^2 - 8$, find

    <!-- -->

    a.  $(s + t + u)^2 - \sqrt{stu}$
    b.  $\dfrac{1}{s} + \dfrac{1}{t} + \dfrac{1}{u}$

??? success "Answers"

    1.  <!-- -->

        a.  V
        b.  II
        c.  VIII
        d.  VI
        e.  III
        f.  IV
        g.  I
        h.  VII

    2.  <!-- -->

        a.  $y = k(x + 3)(2x + 1)(3x - 5), k \neq 0, k \in \mathbb{R}$
        b.  $y = k(x - 1)(x + 2)^2(x - 5)^3, k \neq 0, k \in \mathbb{R}$
        c.  $y = kx(3x - 2)^3, k \neq 0, k \in \mathbb{R}$
        d.  $y = k(x + 4)(x - 1)^2, k \lt 0, k \in \mathbb{R}$
        e.  $y = k(x^2 - 5)(x^2 + 2x - 1), k \neq 0, k \in \mathbb{R}$

    3.  <!-- -->

        a.  $y = kx(x + 6)(x - 4), k \gt 0, k \in \mathbb{R}$
        b.  $y = k(x + 7)^2(x - 6), k \lt 0, k \in \mathbb{R}$
        c.  $y = kx^3(x - 4), k \lt 0, k \in \mathbb{R}$
        d.  $y = k(x + 3)^2(x - 4)^2, k \lt 0, k \in \mathbb{R}$
        e.  $y = k(x + 3)(x - 3)^3, k \gt 0, k \in \mathbb{R}$
        f.  $y = k(x + 4)(x + 2)(x+1)(x - 4)(x - 3)^2, k \lt 0, k \in \mathbb{R}$

    4.  $y = -\frac{1}{5}(2x + 1)(x - 5)(x - 2)^2$

    5.  $y = \frac{1}{2}(x + 1)(x - 4)(x - 6)$

    6.  <!-- -->

        a.  $y = k(x^2 + 6x + 4)$
        b.  $y = kx(x^2 - 2x - 11)$
        c.  $y = k(x + 2)(x - 1)(x^2 + 9)$
        d.  $y = k(x^2 - 6x + 7)(x^2 + 8x + 19)$

    7.  Using zeros $4 \pm \sqrt{2}, -3 \pm \sqrt{6}$ and $y$-intercept $(0, -21)$, $y = -\frac{1}{2} (x^2 - 8x + 14)(x^2 + 6x + 3)$

    8.  <!-- -->

        a.  Positive: $\{ x \mid x \neq -2, 2, x \in \mathbb{R} \}$\
            Negative: No values of $x$ for which $f(x)$ is negative.
        b.  Increasing: $\{ x \mid x \in (-2, 0) \cup (2, \infty), x \in \mathbb{R} \}$\
            Decreasing: $\{ x \mid x \in (-\infty, -2) \cup (0, 2), x \in \mathbb{R} \}$

    9.  <!-- -->

        a.  $y = \frac{1}{10} (x + 1)(3x - 2)(x - 3)$
        b.  $\left(0, \frac{3}{5} \right)$\
            ![Sketch of y = (1/10)(x+1)(3x-2)(x-3)](../../../assets/cemc/advanced-functions-and-pre-calculus/9386a589-answer9b.png)
        c.  $y = -\frac{1}{10} (x + 1)(3x - 2)(x - 3)$
        d.  $y = -\frac{1}{10} (x - 1)(3x + 2)(x + 3)$

    10. $y = -\frac{1}{8}(x - 3)(x - 1)(x - 7)$. The zeros of the new function are $1, 3,$ and $7$.

    11. <!-- -->

        a.  $\frac{17}{4}$
        b.  $0$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The zeros $-3, -\frac{1}{2},$ and $\frac{5}{3}$ correspond to linear factors $(x + 3), (2x + 1)$ and $(3x - 5)$ respectively. Thus, the equation of the family of polynomials satisfying the given conditions is

            $$
            y = k(x + 3)(2x + 1)(3x - 5), k \neq 0, k \in \mathbb{R}
            $$

        b.  The zeros $-2 \text{ (order 2) }, 1 \text{ (order 1) }, 5 \text{ (order 3) }$ correspond to factors $(x + 2)^2, (x - 1)$ and $(x - 5)^3$ respectively. Thus, the equation of the family of polynomials satisfying the given conditions is

            $$
            y = k(x + 2)^2(x - 1)(x - 5)^3, k \neq 0, k \in \mathbb{R}
            $$

        c.  A point of inflection at $(\frac{2}{3}, 0)$ implies that the quartic has a zero of order $3$ at $x = \frac{2}{3}$, corresponding to a factor of $(3x - 2)^3$. Since it is a quartic function, the zero at the origin must be order $1$, corresponding to a factor of $x$. Thus, the equation of the family of polynomials satisfying the given conditions is

            $$
            y = kx(3x - 2)^3, k \neq 0, k \in \mathbb{R}
            $$

        d.  An $x$-intercept at $x = -4$ corresponds to a factor of $(x + 4)$. Since the function is cubic and has a turning point at $(1, 0)$, it must have a zero of order $2$ at $x = 1$, corresponding to a factor of $(x - 1)^2$. The end behaviour implies that the cubic has a negative leading coefficient. Thus, the equation of the family of polynomials satisfying the given condition is

            $$
            y = k(x + 4)(x - 1)^2, k \lt 0, k \in \mathbb{R}
            $$

        e.  Since the quartic has four distinct zeros, there will be four distinct linear factors. The zeros $\pm \sqrt{5}, 1 \pm \sqrt{2}$ correspond to linear factors $(x - \sqrt{5}), (x + \sqrt{5}), (x - (1 + \sqrt{2})), (x - (1 - \sqrt{2}))$ respectively. Thus, the equation of the family of polynomials satisfying the given conditions is

            $$
            \begin{align*} y &= k(x - \sqrt{5})(x + \sqrt{5})(x - (1 + \sqrt{2}))(x - (1 - \sqrt{2})) \\ &= k(x^2 - 5)((x - 1)^2 + 2) \\ &= k(x^2 - 5)(x^2 - 2x + 3), k \neq 0, k \in \mathbb{R} \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  Zeros at $x = -\frac{1}{2}, 5$ of order $1$ correspond to factors $(2x + 1), (x - 5)$ respectively; a zero at $x = 2$ of order $2$ corresponds to a factor of $(x - 2)^2$. The equation of the quartic is then $f(x) = a(2x + 1)(x - 5)(x - 2)^2$. Since the $y$-intercept is $4$,

        $$
        \begin{align*} f(0) & = 4 \\ a(1)^2(-5)(-2)^2 &= 4 \\ a &= -\tfrac{1}{5} \end{align*}
        $$

        Therefore, the equation of the quartic function is $y = -\frac{1}{5}(2x + 1)(x - 5)(x - 2)^2$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} f(x) &= k(x - (-3 - \sqrt{5}))(x - (-3 + \sqrt{5})) \\ &= k((x + 3) + \sqrt{5})((x + 3) - \sqrt{5}) \\ &= k((x + 3)^2 - 5) \\ &= k(x^2 + 6x + 4) \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} f(x) &= kx(x - (1 - 2\sqrt{3}))(x - (1 + 2\sqrt{3})) \\ &= kx((x - 1) + 2\sqrt{3})((x - 1) - 2\sqrt{3}) \\ &= kx((x - 1)^2 - 12) \\ &= kx(x^2 - 2x - 11) \\ \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} f(x) &= k(x + 2)(x - 1)(x - 3i)(x + 3i) \\ &= k(x + 2)(x - 1)(x^2 + 9) \\ \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} f(x) &= k(x - (3 + \sqrt{2}))(x - (3 - \sqrt{2}))(x - (-4 + i\sqrt{3}))(x - (-4 - i\sqrt{3})) \\ &= k((x - 3) + \sqrt{2})((x - 3) - \sqrt{2})((x + 4) - i\sqrt{3})((x + 4) + i\sqrt{3}) \\ &= k((x - 3)^2 - 2)((x + 4)^2 + 3) \\ &= k(x^2 - 6x + 7)(x^2 + 8x + 19) \end{align*}
            $$

            Alternatively, using the formula $y = x^2 - \left( \text{sum of zeros} \right)x + \left( \text{product of zeros} \right)$:

            <!-- -->

            -   $x = 3 \pm \sqrt{2}$ has sum $6$, product $7$, giving quadratic factor $x^2 - 6x + 7$.
            -   $x = -4 \pm i\sqrt{3}$ has sum $-8$, product $16 - (i^2)(\sqrt{3})^2 = 16 + 3 = 19$, giving quadratic factor $x^2 + 8x + 19$.

            Therefore, $f(x) = k(x^2 - 6x + 7)(x^2 + 8x + 19)$.

    7.  There is no solution provided for this question.

    8.  The graph of the function is shown.\
        ![Graph of f(x)=0.25(x-2)^2(x+2)^2 w turning point (0,4)](../../../assets/cemc/advanced-functions-and-pre-calculus/af24911e-solution8.png)

        <!-- -->

        a.  From the graph we see that $f(x)$ is positive for $\{ x \mid x \neq -2, 2, x \in \mathbb{R} \}$. There are no values of $x$ for which $f(x)$ is negative.
        b.  From the graph, the function is increasing on the intervals $(-2, 0) \cup (2, \infty)$ and decreasing on the intervals $(-\infty, -2) \cup (0, 2)$.

    9.  There is no solution provided for this question.

    10. Let $g(x)$ be the equation of the transformed function. Using function notation to represent the described transformations on $f(x)$,

        $$
        \begin{align*} g(x) &= -f\left(\frac{1}{2}(x - 3)\right) \\ &= -\left( \frac{1}{2}(x - 3) \right) \left( \frac{1}{2}(x - 3) + 1 \right) \left( \frac{1}{2}(x - 3) - 2\right) \\ &= -\left( \frac{1}{2}x - \frac{3}{2} \right) \left( \frac{1}{2}x - \frac{1}{2} \right) \left( \frac{1}{2}x - \frac{7}{2} \right) \\ &= -\frac{1}{8}(x - 3)(x - 1)(x - 7) \end{align*}
        $$

        By inspection, the zeros of $g(x)$ occur at $x = 1, 3, 7$.

    11. There is no solution provided for this question.
