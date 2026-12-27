---
title: "Solving Exponential and Logarithmic Equations"
source: "https://courseware.cemc.uwaterloo.ca/8/35/assignments/169"
course: "Advanced Functions and Pre-Calculus"
---

# Solving Exponential and Logarithmic Equations

## Lesson Part 1

### In This Module

<!-- -->

-   We will solve exponential and logarithmic equations using the properties and laws of exponents and logarithms studied previously.
-   We will apply these skills to solve problems involving exponential growth and decay.

### Examples

We will begin by looking at an alternate method of solving exponential equations. Previously, we solved exponential equations by expressing the terms on each side of the equation with the same base. In doing so, we could then equate the exponents.

#### Example 1

Solve $2(3^{x - 4}) = 25.$

??? success "Solution"

    In this first example, $2$, $3$, and $25$ cannot easily be expressed with a common base. We can, however, employ the power law of logarithms to assist us in solving this equation.

    Before solving this equation, we will first note that there are no restrictions on $x$, as it is part of an exponent. Therefore, $x$ can be any real number.

    First, if possible, isolate the power containing the variable $x$. Here, we need to divide both sides of the equation by $2$.

    $$
    3^{x - 4} =\dfrac{25}{2}
    $$

    Take the base $10$ logarithm of each side of the equation. Base $10$ is used since the common logarithm is a principal function key on all scientific calculators.

    $$
    \log(3^{x - 4}) =\log(12.5)
    $$

    Apply the power law for logarithms. When the exponent, $x - 4$, is brought down, be sure to bracket the terms to ensure multiplication by the binomial.

    $$
    (x - 4)\log(3) =\log(12.5)
    $$

    Isolate the variable, $x$.

    $$
    (x - 4) =\dfrac{\log(12.5)}{\log(3)}
    $$

    $$
    x =\dfrac{\log(12.5)}{\log(3)} + 4
    $$

    or

    $$
    x =\log_{3}(12.5) + 4
    $$

    We can obtain an approximate value of $x$ using a calculator.

    $$
    x \approx 6.299
    $$

##### Check:

A check can always be done by substituting the value of $x$ into the original equation. We can demonstrate this with the exact value using the property $c^{\log_c(n)} = n$.

$$
\begin{align*} x &= \log_{3}(12.5) + 4 \\ \text{L.S.} &= 2\left(3^{\log_{3}(12.5)+4-4}\right) \\ &= 2\left(3^{\log_{3}(12.5)}\right) \\ &= 2(12.5)\qquad\text{ since }c^{\log_{c}(n)}=n \\ &=25 \\ &= \text{R.S.} \end{align*}
$$

Or we can use the approximate value and a calculator.

$$
\begin{align*} x &\approx 6.299 \\ \text{L.S.} &= 2(3^{x-4}) \\ &\approx 2(3^{6.299-4}) \\ &\approx 24.9995 \dots \\ &\approx \text{R.S.} \end{align*}
$$

#### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2

Solve $5^{x-4} = 3(4^{2x + 1}).$

??? success "Solution"

    In the second example, the powers cannot be simplified to a single power using exponent laws.

    $$
    5^{x - 4} =3(4^{2x+1})
    $$

    So we keep the equation in this form and take the base $10$ logarithm of each side of the equation.

    $$
    \log(5^{x-4}) = \log\left[3(4^{2x+1})\right]
    $$

    We apply the product law of logarithms and break this up into the sum of two logarithms.

    $$
    \log(5^{x-4}) =\log(3)+\log(4^{2x+1})
    $$

    We than apply the power law of logarithms to bring the exponents down.

    $$
    (x - 4) \log(5) =\log(3) + (2x + 1)\log(4)
    $$

    We must now expand using the distributive property.

    $$
    x\log(5) - 4\log(5) = \log(3) + 2x \log(4) + \log(4)
    $$

    We collect the variable terms to one side of the equation and the constant terms to the other.

    $$
    x\log(5) - 2x\log(4) = \log(3) + \log(4) + 4\log(5)
    $$

    We now factor $x$ from the two terms on the left side of the equation.

    $$
    x\Big(\log(5) - 2\log(4)\Big) = \log(3) + \log(4) + 4\log(5)
    $$

    Then we isolate $x$.

    $$
    x =\dfrac{\log(3) + \log(4) + 4\log(5)}{\log(5) - 2\log(4)}
    $$

    We may also express $x$ as

    $$
    x = \dfrac{\log[3(4)(5^4)]}{\log\left(\dfrac{5}{4^2}\right)} = \dfrac{\log[12(5^4)]}{\log\left(\dfrac{5}{16}\right)}
    $$

    by applying the laws of logarithms again to simplify the expression.

    **Note:**\
    When using a calculator to approximate the value of $x$, use appropriate parentheses to ensure the correct order of operations is followed.

    Therefore,

    $$
    x = \dfrac{\log[12(5^4)]}{\log\left(\dfrac{5}{16}\right)} \approx -7.671
    $$

    **Note:**

    It is important that there is only one term on each side of the equation when taking the logarithm of each side.

    These terms can consist of factors in a product or a quotient.

    The product and quotient law of logarithms allow us to manipulate these, as was shown in this example.

    However, moving all terms involving variable $x$ to one side (a common step when solving equations) and then taking the logarithm of each side would not allow us to continue. You would reach a roadblock.

    For example,

    $$
    \begin{align*} 5^{x - 4} &= 3(4^{2x + 1}) \\ 5^{x - 4} - 3(4^{2x + 1}) &= 0 \\ \log{\left[5^{x - 4} - 3(4^{2x + 1})\right]} &= \log{(0)} \end{align*}
    $$

    There is no algebraic way to simplify the logarithm of a difference or the logarithm of a sum (on the left side), and the logarithm of $0$ is undefined (on the right side).

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr12AdFu000/SolvingExponentialAndLogarithmicEquations/images/road_block_5.jpg){ .figure-link }\
    asikata/iStock/ThinkStock

##### Graphical Approach Using Technology

$$
5^{x - 4} = 3(4^{2x + 1})
$$

This equation can also be solved using technology.

Let $f(x) = 5^{x - 4}$ and $g(x) = 3(4^{2x + 1})$.

Graph each function using the worksheet provided. By selecting the point of intersection of the two graphs, the coordinates of the points will appear in the legend.

The $x$-coordinate of the point of intersection indicates when $f(x) = g(x)$, thus providing the solution to the equation.

![Plot of the graphs f of x equals 5 to the exponent open bracket x minus 4 close bracket and g of x equals 3 times 4 to the exponent open bracket 2x plus 1 close bracket using technology.](../../../assets/cemc/advanced-functions-and-pre-calculus/dda1a35d-worksheet_ex2_1.png)

## Lesson Part 2

### Examples

The next example is an application of exponential decay. Model this situation and solve the problem using the techniques discussed in the previous examples.

#### Example 3

A sample of radioactive material had a mass of $56.8$ grams. After $5$ years, the material decayed to a mass of $20.5$ grams. Determine the half-life of the substance.

??? success "Solution"

    We will begin with the general form of the equation used to model exponential growth and decay,

    $$
    Q(t) = Q_0(r)^{\frac{t}{T}}
    $$

    where $r$ is the growth/decay factor, $Q$ is the quantity remaining after time $t$, and $Q_0$ is the initial quantity. $T$ is the growth/decay period and $t$ is measured in the same units as $T$.

    In this situation, the decay factor is $r = \dfrac{1}{2}, Q_0 = 56.8 \text{ g},$ and $Q = 20.5 \text{ g}$ after $t = 5$ years.

    We must determine $T$, the half-life period.

    $$
    20.5 = 56.8\left(\dfrac{1}{2}\right)^{\frac{5}{T}}
    $$

    After substituting these values into the general form, we isolate the exponential expression.

    $$
    \left(\dfrac{1}{2}\right)^{\frac{5}{T}} =\dfrac{20.5}{56.8}
    $$

    We then take the logarithm base $10$ of both sides of the equation.

    $$
    \log\left(0.5\right)^{\frac{5}{T}} =\log\left(\dfrac{20.5}{56.8}\right)
    $$

    Then we apply the power law.

    $$
    \dfrac{5}{T}\log\left(0.5\right) =\log\left(\dfrac{20.5}{56.8}\right)
    $$

    Rearranging this equation, we can then solve for $T$, the half-life period.

    $$
    T =\dfrac{5\log(0.5)}{\log\left(\dfrac{20.5}{56.8}\right)} \approx 3.4
    $$

    Therefore, the half-life of the substance is approximately $3.4$ years (since $t$ is in years).

#### Example 4

Solve $3\log(2x) + 6 = 0, x\gt 0.$

??? success "Solution"

    In this example, we have a single log term.

    $$
    3\log(2x) + 6 = 0
    $$

    We will begin by isolating the logarithm.

    $$
    3\log(2x) = -6
    $$

    $$
    \log(2x) = -2
    $$

    We then convert this logarithmic statement to its equivalent exponential form.

    $$
    2x = 10^{-2}
    $$

    We than solve the resulting equation.

    $$
    2x =\dfrac{1}{100}
    $$

    $$
    x =\dfrac{1}{200}
    $$

    This solution satisfies the original conditions on $x$, since $x = \dfrac{1}{200} \gt 0$.

#### Example 5

Solve $\log_{3}(x - 1) = \log_{3}\left(x^2\right) - \log_{3}(x + 3)$. Identify any restrictions on $x$.

??? success "Solution"

    $$
    \log_{3}(x - 1) = \log_{3}(x^2) - \log_{3}(x + 3)
    $$

    Before solving this next equation, we must first identify any restrictions on $x$.

    We have

    <!-- -->

    -   $x-1 \gt 0 \quad \Rightarrow \quad x \gt 1 \quad \quad$ and
    -   $x^2 \gt 0 \quad \quad \ \Rightarrow \quad x \neq 0 \quad \quad$ and
    -   $x+3 \gt 0 \quad \Rightarrow \quad x \gt -3$

    To satisfy all three of these conditions, $x \gt 1$.

    Using the quotient law for logarithms, express the right side of the equation as a single logarithm.

    $$
    \log_{3}(x - 1) = \log_{3}\left(\frac{x^2}{x + 3}\right)
    $$

    For these two base $3$ logarithms to be equal, the value of the powers (the arguments of each) must be equal.

    So we must solve the equation

    $$
    x - 1 = \dfrac{x^2}{x + 3}
    $$

    By multiplying both sides of the equation by $(x + 3)$ and simplifying, we obtain the answer

    $$
    \begin{align*} x - 1 &= \dfrac{x^2}{x + 3} \\ (x - 1)(x + 3) &= x^2 \\ x^2 + 2x - 3 &= x^2 \\ 2x - 3 &= 0 \\ x &= \dfrac{3}{2} \end{align*}
    $$

    which satisfies the condition that $x\gt 1$.

    Therefore, $x = \dfrac{3}{2}$ is a solution to this equation.

#### Example 6

Solve $2\log_{4}(x) - \log_{4}(4x + 3) = -1$.

??? success "Solution"

    It is important to place restrictions on $x$ using the original equation, not the simplified equation as restrictions will change when applying the laws of logarithms and converting to exponential form.

    To ensure the arguments of the logarithms are positive,

    <!-- -->

    -   $x \gt 0$
    -   $4x + 3 \gt 0 \Rightarrow x \gt -\dfrac{3}{4}$

    Therefore, $x \gt 0$.

    $$
    \log_{4}\left(x^2\right) - \log_{4}(4x + 3) =-1
    $$

    Now, we begin solving this equation by simplifying the left side using power and quotient laws.

    $$
    \log_{4}\left(\dfrac{x^2}{4x + 3}\right) =-1
    $$

    We now express this logarithmic statement in its equivalent exponential form.

    $$
    \dfrac{x^2}{4x + 3} =4^{-1}
    $$

    We then solve the resulting rational equation.

    $$
    \dfrac{x^2}{4x + 3} =\dfrac{1}{4}
    $$

    $$
    4x^2 =4x + 3
    $$

    $$
    4x^2 - 4x - 3 = 0
    $$

    $$
    (2x - 3)(2x + 1) = 0
    $$

    The solution to this rational equation is

    $$
    x=\dfrac{3}{2} \quad \text{or} \quad x = -\dfrac{1}{2}
    $$

    However, $x \gt 0$. Therefore, $x = \dfrac{3}{2}$ is the only solution to this equation.

    The root $-\dfrac{1}{2}$ is an extraneous root. It is a root of the rational equation formed when converting to exponential form, but it is not a root to the original logarithmic equation.

    We must be careful to watch for extraneous roots when solving logarithmic equations since there are always restrictions placed on the variable.

##### Graphical Approach Using Technology

$$
2\log_{4}(x) - \log_{4}(4x + 3) = -1
$$

We can solve this equation, or verify the solution found previously, using graphing technology.

Let $f(x) = 2\log_{4}(x) - \log_{4}(4x + 3)$ and $g(x) = -1$.

Use the worksheet provided to graph these two functions. By selecting a point of intersection of the two graphs, the coordinates of the point will appear in the legend.

From the worksheet, we see that $f(x) = g(x)$ when $x = 1.5$.

![Plot of the graphs, f of x equals 2 times log base 4 of x minus log base 4 of open bracket 4x plus 3 close bracket, and g of x equals -1 using technology.](../../../assets/cemc/advanced-functions-and-pre-calculus/40140a10-worksheet_ex6_1.png)

### Check Your Understanding A and B

These questions are not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 3

### Examples

#### Example 7 — Part 1

Algebraically, determine all points of intersection of the two functions

$$
\begin{align} f(x) &= \log_{2}(2x - 2) \\ g(x) &= 5 - \log_{2}(x - 1) \end{align}
$$

??? success "Solution"

    To find the points of intersection, set $f(x) = g(x)$.

    Before solving this logarithmic equation, we must first identify any restrictions on $x$. Here, $x \gt 1$ for the arguments to be positive.

    $$
    \log_{2}(2x - 2) = 5-\log_{2}(x - 1), \ x \gt 1
    $$

    Collect logarithmic terms on one side of the equation and the constant terms to the other.

    $$
    \log_{2}(2x - 2) + \log_{2}(x - 1) =5
    $$

    Apply the product law for logarithms.

    $$
    \log_{2}\left[(2x - 2)(x - 1) \right] = 5
    $$

    Convert this logarithmic statement to exponential form.

    $$
    (2x - 2)(x - 1) =2^5
    $$

    Then solve the resulting quadratic equation.

    This quadratic equation can be solved two different ways to shown here.

    **Method 1**

    $$
    \begin{align*} 2x^2 - 4x + 2 &= 32 \\ 2x^2 - 4x - 30 &= 0 \\ 2(x^2 - 2x - 15) &= 0 \\ 2(x - 5)(x + 3) &= 0 \end{align*}
    $$

    **Method 2**

    $$
    \begin{align*} 2(x - 1)^2 &= 2^5 \\ (x - 1)^2 &= 2^4 \\ x - 1 &= \pm 2^2 \\ x - 1 &= \pm 4 \end{align*}
    $$

    So $x = 5,-3$, but $x \gt 1$. Therefore, $x = 5$ ($x = -3$ is an extraneous root).

    There is one point of intersection at $x = 5$.

    Find the $y$-coordinate of the point by determining $f(5)$ or $g(5).$

    $$
    \begin{align*} f(5) &= \log_{2}(2(5) - 2) \\ &= \log_{2}(8) \\ &= 3 \end{align*}
    $$

    $$
    \begin{align*} g(5) &= 5 - \log_{2}(5 - 1) \\ &= 5 - \log_{2}(4) \\ &= 5 - 2 \\ &= 3 \end{align*}
    $$

    Therefore, the two functions intersect at $(5, 3)$.

#### Example 7 — Part 2

Graphically, determine all points of intersection of the two functions

$$
\begin{align*} f(x) &= \log_{2}(2x - 2) \tag{1}\\ g(x) &= 5 - \log_{2}(x - 1) \tag{2} \end{align*}
$$

Transformations can also be applied to $y = \log_2(x)$ to graph $f(x) = \log_{2}(2x - 2)$ and $g(x) = 5 - \log_{2}(x - 1)$.

![Graph of y equals log base 2 of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/e309542d-ex_7_1.png)

To obtain the graph of $f(x) = \log_{2}(2(x - 1))$:

<!-- -->

-   Apply a horizontal stretch about the $y$-axis by factor of $\dfrac{1}{2}$.

![The function is horizontally stretched by a factor of one half becoming y equals log base 2 of 2x.](../../../assets/cemc/advanced-functions-and-pre-calculus/58d7ae73-ex_7_2.png)

<!-- -->

-   Apply a horizontal translation $1$ unit right.

![The function is shifted 1 unit right becoming y equals log base 2 of open bracket 2 times open bracket x minus 1 close bracket close bracket or f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/04f9defe-ex_7_3.png)

To obtain the graph of $g(x) = -\log_{2}(x - 1) + 5$:

<!-- -->

-   Apply a reflection in the $x$-axis.

![The function y equals log base 2 of x is reflected in the x-axis becoming y equals negative log base 2 of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/5d3d1e2c-ex_7_4.png)

<!-- -->

-   Apply a horizontal translation $1$ unit right.

![The function is shifted right 1 unit becoming y equals negative log base 2 of open bracket x minus 1 close bracket.](../../../assets/cemc/advanced-functions-and-pre-calculus/8a154420-ex_7_5.png)

<!-- -->

-   Apply a vertical translation $5$ units up.

![The function is shifted up 5 units becoming y equals negative log base 2 of open bracket x minus 1 close bracket plus 5 or g of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/2216e695-ex_7_6.png)

The functions $f(x)$ and $g(x)$ intersect at the point $(5, -3)$.![](../../../assets/cemc/advanced-functions-and-pre-calculus/480d7823-ex_7_7.png)

## Lesson Part 4

### Examples

We will finish up with a more challenging problem.

#### Example 8

Calculate all possible ratios, $\dfrac{x}{y}$, if

$$
3\log_{5}(x + 2y) - \log_{5}(y) = \log_{5}(x) + \log_{5}(14x + 13y)
$$

??? success "Solution"

    Identify the restrictions on the two variables $x$ and $y$.

    $$
    3\log_{5}(x + 2y) - \log_{5}(y) = \log_{5}(x) + \log_{5}(14x + 13y)
    $$

    Consider that for $\log_{5}(x)$ and $\log_{5}(y)$ to be defined, we have the conditions $x \gt 0$ and $y \gt 0$.

    These conditions also ensure that $3\log_{5}(x + 2y)$ and $\log_{5}(14x + 13y)$ are defined by enforcing that the arguments $x + 2y \gt 0$ and $14x + 13y \gt 0$.

    Using the laws of logarithms, simplify both sides of the equation.

    $$
    \begin{align*} 3\log_{5}(x + 2y) - \log_{5}(y) &= \log_{5}(x) + \log_{5}(14x + 13y) \\ \log_{5}(x + 2y)^3 - \log_{5}(y) &= \log_{5}\left[x(14x + 13y)\right] \\ \log_{5}\left[\dfrac{(x + 2y)^3}{y}\right] &= \log_{5}[x(14x + 13y)] \end{align*}
    $$

    We can then equate the arguments. Therefore,

    $$
    \dfrac{(x + 2y)^3}{y} = x(14x + 13y)
    $$

    By expanding and simplifying, collecting all terms to one side of the equation, we have a polynomial equation in two variables.

    $$
    \begin{align*} (x + 2y)^3 &= xy(14x + 13y \\ (x^2 + 4xy + 4y^2)(x + 2y) &= 14x^2y + 13xy^2 \\ x^3 + 2x^2y + 4x^2y + 8xy^2 + 4xy^2 + 8y^3 &= 14x^2y + 13xy^2 \\ x^3 - 8x^2y - xy^2 + 8y^3 &= 0 \end{align*}
    $$

    This polynomial function in two variables can be factored by grouping.

    By factoring $x^2$ from the first two terms and $-y^2$ from the last two terms, we are left with the factor $x - 8y$ in each grouping.

    $$
    x^2(x - 8y) - y^2(x - 8y) = 0
    $$

    Factoring the $x - 8y$ from each group, we have $x^2 - y^2$, which can then be factored to $(x + y)(x - y)$.

    $$
    (x - 8y)(x^2 - y^2) = 0
    $$

    $$
    (x - 8y)(x - y)(x + y) = 0
    $$

    Therefore,

    $$
    x=8y\quad \text{or}\quad x=y \quad \text{or} \quad x=-y
    $$

    However, $x \neq -y$ since $x\gt 0$ and $y \gt 0$.

    When $x = 8y \Rightarrow \dfrac{x}{y} = 8$, and when $x = y \Rightarrow \dfrac{x}{y} = 1$.

    Therefore, the ratio of $\dfrac{x}{y}$ is $1$ or $8$.

    You may wish to review the concepts covered in this module and summarized here.

## Summary

<!-- -->

-   Exponential equations, consisting of one term on each side of the equation, can be solved algebraically by taking the logarithm (base $10$ of both sides of the equation. Apply the appropriate laws of logarithms (in particular, the power law) to re-express the equation and solve for the unknown.
-   Logarithmic equations involving only logarithmic terms can be solved by employing the laws of logarithms to express each side of the equation as a single logarithm and applying the property $m = n$ when $\log_{c}(m) = \log_{c}(n)$.
-   To solve logarithmic equations involving both logarithmic terms and constants, rearrange logarithmic terms to one side of the equation and constants to the other side. Express the logarithmic terms as a single logarithm using the properties of logarithms, and then convert the logarithmic equation to its equivalent exponential form. Solve the resulting equation.
-   It is important to identify restrictions on the variable using the original equation when working with logarithmic equations. These restrictions will assist in identifying extraneous roots (a root that does not satisfy the original equation).
-   Logarithmic equations can also be solved using graphing technology.

## Graphing Tool

See the graphing tool in the side navigation.

## Exercises

1.  Solve for $x$. Round answers to three decimal places of accuracy. Verify your answer by substitution.

    <!-- -->

    a.  $3^x = 47$
    b.  $x^3 = 70$
    c.  $4^{x-1} = 32$
    d.  $(x-1)^4 = 400$
    e.  $80\left(2^{\frac{x}{3}}\right) = 350$
    f.  $15\left(1-x\right)^\frac{2}{3} = 84$

2.  Solve for $x$. Round answers to three decimal places of accuracy. Verify your answer using graphing technology.

    <!-- -->

    a.  $3^{2x} = 2^{x-3}$
    b.  $3^{4x-1} = 5^{x+2}$
    c.  $\frac{1}{2} \left(5^{4x}\right) = 7\left(4^{x-2}\right)$

3.  Solve\. Check for extraneous roots.

    <!-- -->

    a.  $-2\log_3(x-5)+8 = 0$
    b.  $2 = \log(3x+1)$
    c.  $\log_2(x-1)^2-3 = 1$
    d.  $\log_5 (2x-7) = \log_5(x)-\log_5(4)$
    e.  $\log(x)+\log(x-4) = \log(12)$
    f.  $2\log_2(x) = \log_2(3)+\log_2(12)$

4.  Determine the roots of each equation.

    <!-- -->

    a.  $\log_2 (x-3)+\log_2(x) = 2$
    b.  $\log_4(x+7) = 2-\log_4(x+1)$
    c.  $2\log_3(x)-\log_3(x+2) = 0$
    d.  $\log_2(x)-\log_2(x+2) = 3-\log_2(x-1)$

5.  Algebraically find the coordinates of the point of intersection of $f(x)=\left(\frac{1}{3}\right)^{x-2}$ and $g(x)=\frac{1}{5}\left(2^{x+3}\right)$ accurate to $2$ decimal places. Illustrate graphically using an appropriate scale.

6.  In January of $2011$, the population of a coastal Canadian city was $610~000$. It was predicted that the population of the city would increase at the rate of $2.6\%$ per year over the next $30$ years.

    <!-- -->

    a.  Determine an equation to represent the population of the city, $P$, as a function of the number of years $t$ since January $2011$.
    b.  In what year will the population hit $1$ million?
    c.  Determine how many years it will take for the population to double, to the nearest year.
    d.  Write the equation in part a) as an exponential function with base $2$.

7.  A sample of $320$ mg of Iodine-$131$ is stored in a laboratory for $40$ days. At the end of this period only $10$ mg remain.

    <!-- -->

    a.  What is the half-life of the Iodine-$131$?
    b.  How long would it take for $90\%$ of the Iodine-$131$ sample to decay?

8.  A $\$ 1000$ investment earns interest at a rate of $4.2\%$ per annum, compounded monthly. Another investment of $\$ 1600$ earns interest at a rate of $3.6\%$ per annum, compounded semi-annually. How long, if ever, will it take for the lower initial investment to be worth more than the higher one?

9.  Sandra noticed that a rapid growing algae was beginning to spread on the pond behind her house. The first time she noticed it, she estimated that it covered an area of $50$ cm$^2$. When she went back $15$ hours later to check, she estimated that it covered an area of $75$ cm$^2$.

    <!-- -->

    a.  What area of the pond's surface would the bacteria cover if she went to check on the pond $2$ days after her initial encounter?
    b.  If the pond is somewhat circular in shape with a diameter of $450$ metres, estimate how many days it would take the algae to cover $75\%$ of the pond's surface?

10. Solve for $x$ to three decimal places of accuracy.

    <!-- -->

    a.  $2(5^{6x})-9(5^{4x})+10(5^{2x})-3=0$
    b.  $\log_3(x)+\log_2(x)=5$

??? success "Answers"

    1.  <!-- -->

        a.  $x \approx 3.505$
        b.  $x \approx 4.121$
        c.  $x = 3.5$
        d.  $x \approx -3.472$ or $5.472$
        e.  $x \approx 6.388$
        f.  $x \approx 14.252$ or $-12.252$

    2.  <!-- -->

        a.  $x \approx -1.383$
        b.  $x \approx 1.550$
        c.  $x \approx -0.026$

    3.  <!-- -->

        a.  $x = 86$, which satisfies $x \gt 5$
        b.  $x = 33$, which satisfies $x \gt -\frac{1}{3}$
        c.  $x = -3, 5$, which satisfies $x\neq 1$
        d.  $x = 4$, which satisfies $x \gt \frac{7}{2}$
        e.  $x = 6$; $x = -2$ is an extraneous root since $x \gt 4$
        f.  $x = 6$; $x = -6$ is an extraneous root since $x \gt 0$

    4.  <!-- -->

        a.  $x=4$; $x=-1$ is an extraneous root since $x \gt 3$
        b.  $x=1$; $x=-9$ is an extraneous root since $x \gt -1$
        c.  $x= 2$; $x=-1$ is an extraneous root since $x \gt 0$
        d.  $x= \dfrac{9+\sqrt{145}}{2}$; $x=\dfrac{9-\sqrt{145}}{2}$ is an extraneous root since $x \gt 1$

    5.  $(0.96, 3.12)$\
        ![The graphs of f(x)=(1/3)^(x-2) and g(x)=(1/5)(2^(x+3)) intersecting at the point (-0.96, 3.12)](../../../assets/cemc/advanced-functions-and-pre-calculus/aea7a2f5-answer5.png)

    6.  <!-- -->

        a.  $P=610~000(1.026)^t$
        b.  $2030$
        c.  $27$ years
        d.  $P=610~000(2)^{\frac{t}{27}}$

    7.  <!-- -->

        a.  $8$ days
        b.  approximately $26.6$ days

    8.  approximately $75.24$ years

    9.  <!-- -->

        a.  approximately $183$ cm$^2$
        b.  approximately $26.2$ days

    10. <!-- -->

        a.  $x \approx -0.215$, $x= 0$, $x\approx 0.341$
        b.  $x \approx 8.373$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  ![Graph of 3^(2x) and 2^(x-3) intersecting at the point (-1.383, 0.048)](../../../assets/cemc/advanced-functions-and-pre-calculus/c4d9d1f4-solution2a.png)

            $$
            \begin{align*} 3^{2x} &= 2^{x-3} \\ \log \left(3^{2x}\right) &= \log\left(2^{x-3}\right) \\ 2x\log \left(3\right) &= (x-3)\log\left(2\right) \\ 2x\log \left(3\right) &= x\log\left(2\right)-3\log\left(2\right) \\ 2x\log \left(3\right)-x\log\left(2\right) &= -3\log\left(2\right) \\ x\left[2\log \left(3\right)-\log\left(2\right)\right] &= -3\log\left(2\right) \\ x &= \dfrac{-3\log\left(2\right)}{2\log \left(3\right)-\log\left(2\right)} \\ x &\approx -1.383 \end{align*}
            $$

        b.  ![Graph of 5^(x+2) and 3^(4x-1) intersecting at (1.550, 302.7)](../../../assets/cemc/advanced-functions-and-pre-calculus/20268d94-solution2b.png)

            $$
            \begin{align*} 3^{4x-1} &= 5^{x+2} \\ \log \left(3^{4x-1}\right) &= \log\left(5^{x+2}\right) \\ (4x-1)\log \left(3\right) &= (x+2)\log\left(5\right) \\ 4x\log \left(3\right)-\log\left(3\right) &= x\log\left(5\right)+2\log\left(5\right) \\ 4x\log \left(3\right)-x\log\left(5\right) &= 2\log\left(5\right)+\log\left(3\right) \\ x\left[4\log \left(3\right)-\log\left(5\right)\right] &= 2\log\left(5\right)+\log\left(3\right) \\ x &= \dfrac{2\log\left(5\right)+\log\left(3\right)}{4\log \left(3\right)-\log\left(5\right)} \\ x &\approx 1.550 \end{align*}
            $$

        c.  ![Graph of 7(4^(x-2)) and (1/2)(5^4x) intersecting at (-0.026, 0.422)](../../../assets/cemc/advanced-functions-and-pre-calculus/8577a252-solution2c.png)

            $$
            \begin{align*} \frac{1}{2}\left(5^{4x}\right) &= 7\left(4^{x-2}\right) \\ \log \left(\frac{1}{2}\left(5^{4x}\right)\right) &= \log\left(7\left(4^{x-2}\right)\right) \\ \log \left(\frac{1}{2}\right)+\log \left(5^{4x}\right) &= \log (7) + \log\left(4^{x-2}\right) \\ \log \left(\frac{1}{2}\right)+ 4x\log \left(5\right) &= \log (7) + (x-2)\log\left(4\right) \\ \log \left(\frac{1}{2}\right)+ 4x\log \left(5\right) &= \log (7) + x\log\left(4\right) - 2\log\left(4\right) \\ 4x\log \left(5\right)-x\log\left(4\right) &= \log (7) - 2\log\left(4\right)-\log \left(\frac{1}{2}\right) \\ x\left[4\log \left(5\right)-\log\left(4\right)\right] &= \log (7) - 2\log\left(4\right)-\log \left(\frac{1}{2}\right) \\ x &= \dfrac{\log (7) - 2\log\left(4\right)-\log \left(\frac{1}{2}\right)}{4\log \left(5\right)-\log\left(4\right)} \\ x &\approx -0.026 \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  First, check restrictions on $x$ to help identify extraneous roots.

            Since $x-3 \gt 0$ and $x \gt 0$, then $x \gt 3$ and $x \gt 0$. Thus, $x \gt 3$.

            Expressing as a single logarithm

            $$
            \log_2 [x(x-3)]= 2
            $$

            Now, convert to exponential form and solve for $x$.

            $$
            \begin{align*} x(x-3) &= 2^2 \\ x^2-3x-4 &= 0 \\ (x-4)(x+1) &= 0 \\ x &= 4, -1 \end{align*}
            $$

            However $x \gt 3$, therefore $x=4$ is the only solution. $x=-1$ is an extraneous root which does not satisfy the original logarithmic equation.

        b.  First, check restrictions on $x$ to help identify extraneous roots.

            Since $x+7 \gt 0$ and $x+1 \gt 0$, then $x \gt -7$ and $x \gt -1$. Thus, $x \gt -1$.

            Rearrange the logarithmic terms to one side of the equation and express as a single logarithm.

            $$
            \begin{align*} \log_4 (x+7) + \log_4 (x+1) &= 2 \\ \log_4 [(x+7)(x+1)] &= 2 \\ \end{align*}
            $$

            Now, convert to exponential form and solve for $x$.

            $$
            \begin{align*} (x+7)(x+1) &= 4^2 \\ x^2+8x-9 &= 0 \\ (x+9)(x-1) &= 0 \\ x &= -9, 1 \end{align*}
            $$

            However $x \gt -1$, therefore $x=1$ is the only solution. $x=-9$ is an extraneous root which does not satisfy the original logarithmic equation.

        c.  First, check restrictions on $x$ to help identify extraneous roots.

            Since $x \gt 0$ and $x+2 \gt 0$, then $x \gt 0$ and $x \gt -2$. Thus, $x \gt 0$. Expressing as a single logarithm,

            $$
            \begin{align*} \log_3\left(x^2\right)-\log_3(x+2) &= 0 \\ \log_3\left(\frac{x^2}{x+2}\right) &= 0 \end{align*}
            $$

            Now, convert to exponential form and solve for $x$.

            $$
            \begin{align*} \frac{x^2}{x+2} &= 3^0 \\ x^2 &= x+2 \\ x^2-x-2 &= 0 \\ (x+1)(x-2) &= 0 \\ x &= -1, 2 \end{align*}
            $$

            However $x \gt 0$, therefore $x=2$ is the only solution. $x=-1$ is an extraneous root which does not satisfy the original logarithmic equation.

            **Alternatively:**

            $$
            \begin{align*} \log_3\left(x^2\right)-\log_3(x+2) &= 0 \\ \log_3\left(x^2\right) &= \log_3(x+2) \\ \end{align*}
            $$

            Therefore, $x^2 = x + 2$. Then solve for $x$ as shown above.

        d.  First, check restrictions on $x$ to help identify extraneous roots.

            Since $x \gt 0$, $x+2 \gt 0$ and $x-1 \gt 0$, then $x \gt 0$, $x \gt -2$ and $x \gt 1$. Thus, $x \gt 1$. Rearrange the logarithmic terms to one side of the equation and express as a single logarithm.

            $$
            \begin{align*} \log_2 {x} - \log_2{(x + 2)} + \log_2 {(x-1)} &= 3 \\ \log_2 {\left( \frac{x(x-1)}{x+2} \right)} &= 3 \end{align*}
            $$

            Now, convert to exponential form and solve for $x$.

            $$
            \begin{align*} \frac{x(x-1)}{x+2} &= 2^3 \\ x^2-x &= 8(x+2) \\ x^2-9x-16 &= 0 \\ x &= \dfrac{9\pm\sqrt{(-9)^2-4(1)(-16)}}{2(1)} \\ x &= \frac{9\pm\sqrt{145}}{2} \end{align*}
            $$

            However, $x \gt 1$, therefore $x=\dfrac{9+\sqrt{145}}{2}$ is the only solution. $x = \dfrac{9-\sqrt{145}}{2}$ is an extraneous root which does not satisfy the original logarithmic equation.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Using $P=P_0(1+i)^t$, where $i$ is the annual grow rate and $t$ is the time in years, we have $P=610 \ 000(1.026)^n$.

        b.  Set $P=1 ~ 000 ~ 000$ and solve for $t$.

            $$
            \begin{align*} 1 ~ 000 ~ 000 &= 610 ~ 000(1.026)^t \\ \frac{1 ~ 000 ~ 000}{610 ~ 000} &= (1.026)^t \\ \log\left(\frac{100}{61}\right) &= \log(1.026)^t \\ \log\left(\frac{100}{61}\right) &= t\log(1.026)t \\ t &= \dfrac{\log\left(\frac{100}{61}\right)}{\log(1.026)} \\ t &\approx 19.26 \end{align*}
            $$

            Therefore, the population will hit 1 million people in the year 2030.

        c.  To determine how many years it will take for the population to double we can solve

            $1 ~ 220 ~ 000 = 610 ~ 000(1.026)^t$ or $2P_0 = P_0(1.026)^t$

            Thus,

            $$
            \begin{align*} 2 &= (1.026)^t \\ \log(2) &= \log(1.026)^t \\ \log(2) &= t\log(1.026) \\ t &= \frac{\log(2)}{\log(1.026)} \\ t &\approx 27 \end{align*}
            $$

            The population will double in approximately $27$ years.

        d.  Using $P=P_0(2)^\frac{t}{D}$, where $D$ is the doubling period in years and $t$ is the time in years, we have $P=610 \ 000(2)^{\frac{t}{27}}$. Note: $2^\frac{1}{27}\approx 1.026$.

    7.  There is no solution provided for this question.

    8.  We can use the compound interest formula $A=P(1+i)^n$, where $A$ is the accumulated amount, $P$ is the principal or initial amount invested, $i$ is the interest rate per compound period, and $n$ is the number of compound periods, to determine the value of each investment after $t$ years.

        The $\$1000$ invested at a rate of $4.2\%$ per annum, compounded monthly will accumulate to

        $$
        A_1 = 1000\left(1+\frac{0.042}{12}\right)^{12t} = 1000(1.0035)^{12t}
        $$

        The $\$ 1600$ invested at a rate of $3.6\%$ per annum, compounded semi-annually will accumulate to

        $$
        A_2 = 1600\left(1+\frac{0.036}{2}\right)^{2t} = 1600(1.018)^{2t}
        $$

        Determining when $A_1=A_2$,

        $$
        \begin{align*} 1000(1.0035)^{12t} &= 1600(1.018)^{2t} \\ (1.0035)^{12t} &= 1.6(1.018)^{2t} \\ \log(1.0035)^{12t} &= \log[1.6(1.018)^{2t}] \\ 12t \log(1.0035) &= \log(1.6)+\log(1.018)^{2t} \\ 12t \log(1.0035) &= \log(1.6)+2t\log(1.018) \\ 12t \log(1.0035)-2t\log(1.018) &= \log(1.6) \\ t [12\log(1.0035)-2\log(1.018)] &= \log(1.6) \\ t &= \frac{\log(1.6)}{12\log(1.0035)-2\log(1.018)} \\ t &\approx 75.24 \end{align*}
        $$

        Therefore, after approximately $75.24$ years the $\$ 1000$ investment will be worth more than the $\$ 1600$ investment.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} 2(5^{6x})-9(5^{4x})+10(5^{2x})-3 &= 0 \\ 2(5^{2x})^3-9(5^{2x})^2+10(5^{2x})-3 &= 0 \end{align*}
            $$

            Let $a=5^{2x}$, then $2a^3-9a^2+10a-3 = 0$. For $f(a)=2a^3-9a^2+10a-3$, $f(1)=0$ and by the factor theorem $x-1$ is a factor of $f(a)$. Use long division, synthetic division, or the have and need approach to find the corresponding factor.

            $$
            \begin{align*} (a-1)(2a^2-7a+3) &= 0 \\ (a-1)(2a-1)(a-3) &= 0 \end{align*}
            $$

            Therefore, $a=1$, $a=\frac{1}{2}$, or $a=3$.

            So,

            $$
            \begin{align*} 5^{2x} &= 1 \\ 2x &= 0 \\ x &= 0 \end{align*}
            $$

            $$
            \begin{align*} 5^{2x} &= \tfrac{1}{2} \\ \log{\left(5^{2x}\right)} &= \log{\left( \tfrac{1}{2} \right)} \\ 2x \log{\left( 5 \right)} &= \log{\left( \tfrac{1}{2} \right)} \\ x &= \dfrac{\log{\left( \tfrac{1}{2} \right)}}{2 \log{(5)}} \end{align*}
            $$

            $$
            \begin{align*} \log{\left(5^{2x}\right)} &= \log{\left( 3 \right)} \\ 5^{2x} &= 3 \\ 2x \log{\left( 5 \right)} &= \log{\left( 3 \right)} \\ x &= \dfrac{\log{\left( 3 \right)}}{2 \log{(5)}} \end{align*}
            $$

            Therefore, $x=0$, $-\frac{1}{2}\log_5(2)$, or $\frac{1}{2}\log_5(3)$; to three decimal places of accuracy, $x$ is approximately $-0.215$, $0$, or $0.341$.

        b.  Working in base $2$,

            $$
            \begin{align*} \dfrac{\log_2(x)}{\log_2(3)}+\log_2(x) &= 5 \\ \log_2(x)\left(\dfrac{1}{\log_2(3)}+1\right) &= 5 \\ \log_2(x)\left(\dfrac{1+ \log_2(3)}{\log_2(3)}\right) &= 5 \\ \log_2(x) &= \dfrac{5\log_2(3)}{1+ \log_2(3)} \\ x &= 2^\frac{5\log_2(3)}{1 + \log_2(3)} \end{align*}
            $$

            Therefore, $x = 2^\frac{5\log_2(3)}{1 + \log_2(3)}$, which is approximately $8.373$, to three decimal places of accuracy.

            Alternately, working in base $10$,

            $$
            \begin{align*} \dfrac{\log(x)}{\log(3)}+\dfrac{\log(x)}{\log(2)} &= 5 \\ \log(x)\left(\dfrac{1}{\log(3)}+\dfrac{1}{\log(2)}\right) &= 5 \\ \log(x)\left(\dfrac{\log(2)+ \log(3)}{\log(3)\log(2)}\right) &= 5 \\ \log(x) &= \frac{5\log(3)\log(2)}{\log(6)} \\ x &= 10^\frac{5\log(3)\log(2)}{\log(6)} \end{align*}
            $$

            Therefore, $x=10^\frac{5\log(3)\log(2)}{\log(6)}$, which is approximately $8.373$, to three decimal places of accuracy.
