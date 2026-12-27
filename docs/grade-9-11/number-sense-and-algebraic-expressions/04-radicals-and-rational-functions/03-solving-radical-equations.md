---
title: "Lesson 3: Solving Radical Equations"
source: "https://courseware.cemc.uwaterloo.ca/41/134/assignments/1093"
course: "Number Sense and Algebraic Expressions"
---

# Lesson 3: Solving Radical Equations

## Let's Start Thinking

### Applications of Radical Equations

In this lesson, we are going to learn to solve radical equations.

A radical equation is exactly what it sounds like, an equation that involves a radical. These types of equations may be more common than you would think.

They can be used to determine such things such as

<!-- -->

-   the time it takes a pendulum to swing back and forth,

    [:material-image-outline: Figure: A hand swinging a stone pendulum. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9000/NS3/NS3-03/NS3-03-P1/Pendulum.jpg){ .figure-link }

    <small>Source: Stone Pendulum - ImageDB/iStock/Getty Images</small>

-   the speed of a tsunami, and

    [:material-image-outline: Figure: An ocean wave. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9000/NS3/NS3-03/NS3-03-P1/OceanWave.jpg){ .figure-link }

    <small>Source: Ocean Wave - shannonstent/iStock/Getty Images</small>

-   the measure of the slant height of a cone.

    [:material-image-outline: Figure: An ice cream cone. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9000/NS3/NS3-03/NS3-03-P1/IceCreamCone.jpg){ .figure-link }

    <small>Source: Ice Cream Cone - unpict/iStock/Getty Images</small>

Let's begin solving these equations.

!!! abstract "Lesson goals"

    <!-- -->

    -   Define extraneous roots.
    -   Solve radical equations algebraically and graphically, identifying restrictions on the domain and any extraneous roots.
    -   Solve real-world application problems involving radical equations.

### Try This

The three pieces making up a bracket have lengths $x+1$, $x+2$, and $\sqrt{2x+1}$.

The sum of the lengths is $8$.

Find the length of each of the three pieces.

![](../../../assets/cemc/number-sense-and-algebraic-expressions/84111f52-TriangularSupportBracket.svg)

## Solving One- and Two-Step Radical Equations

To solve a radical equation, use inverse operations just as we did when solving linear equations. Let's begin by looking at a few examples.

!!! info ""

    Recall

    The **principal $n$<sup>th</sup> root** of a number $x$ is

    $$
    \sqrt[n]{x}
    $$

    Recall that $\sqrt[n]{x}$ can be represented using exponents, where $\sqrt[n]{x}=x^{\frac{1}{n}}$.

    This is equal to the $n$<sup>th</sup> root of $x$ that has the same sign as $x.$

Moving forward, we will always be looking for the principal $n$<sup>th</sup> root.

### Example 1

!!! info ""

    Solve.

    <!-- -->

    a.  ​​​​$\sqrt{x}=5$
    b.  $\sqrt{x}=-5$

#### Solution — Part A

The inverse of taking a square root of a number is squaring it (raising it to the exponent $2$).

$\sqrt{x}\;$

$=5$

$\left(\sqrt{x}\right)^2\;$

$=(5)^2$

<!-- -->

-   Square both sides of the equation to isolate $x$.

$x\;$

$=25$

An important step in solving radical equations is to check the solution. We will see why this is true in part b).

In the check below, remember that the $\text{LS}$ is asking for the principal square root of $25$.

$\begin{aligned} \text{LS}&=\sqrt{x}\\ &=\sqrt{25}\\ &=5 \end{aligned}$

$\text{RS}=5$

Since $\text{LS}=\text{RS}$, $x=25$ is the solution to the equation $\sqrt{x}=5$.

#### Solution — Part B

The inverse of taking a square root of a number is squaring it (raising it to the exponent $2$).

$\sqrt{x}\;$

$=-5$

$\left(\sqrt{x}\right)^2\;$

$=(-5)^2$

<!-- -->

-   Square both sides of the equation to isolate $x$.

$x\;$

$=25$

Check our answer, remembering that the $\text{LS}$ is asking for the principal square root of $25$.

$\begin{aligned} \text{LS}&=\sqrt{x}\\ &=\sqrt{25}\\ &=5 \end{aligned}$

$\text{RS}=-5$

Since $\text{LS}\ne\text{RS}$, $x=25$ is not a solution to the equation $\sqrt{x}=-5$. Therefore, $\sqrt{x}=-5$ has no solution. Upon closer examination of the original question, it shouldn't be a surprise that there is no solution. The principal square root of $x$ is not a real number when $x$ is negative and so $x\ge0$. It then follows that $\sqrt{x}\ge0$.

!!! info ""

    An **extraneous solution** is a solution to an equation arising from the process of solving, but is not a valid solution to the original problem.

In part b), $x=25$ is an extraneous solution. It arises from solving the problem, but is not a valid solution to the original question. We will look at extraneous solutions in more detail later in this lesson.

### Example 2

!!! info ""

    Solve.

    <!-- -->

    a.  $x^3=343$
    b.  $\sqrt[3]{x}=-4$

#### Solution — Part A

The inverse of cubing a number (raising it to the exponent $3$) is taking its cube root (raising it to the exponent $\frac{1}3$).

**Approach 1 — Using the Cube Root**

Take the cube root of both sides of the equation to isolate $x$.

$\begin{aligned} x^3&=343\\ \sqrt[3]{x^3}&=\sqrt[3]{343}\\ x&=7 \end{aligned}$

**Approach 2 — Using Exponents**

Raise both sides of the equation to the exponent $\frac{1}3$ to isolate $x$.

$\begin{aligned} x^3&=343\\ \left(x^3\right)^\frac{1}{3}&=\left(343\right)^\frac{1}{3}\\ x^1&=343^\frac{1}{3}\\ x&=7 \end{aligned}$

Checking our answer,

$\begin{aligned} \text{LS}&=7^3\\ &=343 \end{aligned}$

$\text{RS}=343$

Since $\text{LS}=\text{RS}$, $x=7$ is the solution to the equation $x^3=343$.

Approach 2, which uses exponents, is an option to help us to solve, but is not the approach that we will take moving forward. In the rest of this lesson, we will work with the cube root (or radical) rather than the exponent.

#### Solution — Part B

The inverse of taking a cube root of a number is cubing it (or raising it to the exponent $3$).

Cube both sides of the equation to isolate $x$,

$\begin{aligned} \sqrt[3]{x}&=-4\\ \left(\sqrt[3]{x}\right)^3&=(-4)^3\\ x&=-64 \end{aligned}$

Checking our answer,

$\begin{aligned} \text{LS}&=\sqrt[3]{-64}\\ &=-4 \end{aligned}$

$\text{RS}=-4$

Since $\text{LS}=\text{RS}$, $x=-64$ is the solution to the equation $\sqrt[3]{x}=-4$.

### Domains of Radical Functions

!!! info ""

    When considering a square root function, $y=\sqrt{x}$ (or any even root function), the domain is the set of real numbers such that the radicand is a non-negative value, $\{x\in\mathbb{R}\mid x\ge0\}$.

    When considering an odd root function, there is no restriction on the radicand. It can be positive or negative, so the domain is the set of real numbers, $\{x\in\mathbb{R}\}$.

Now, we will look at some examples where the radicand is a binomial rather than a single variable.

### Example 3

!!! info ""

    Solve $\sqrt{x-2}=4$.

??? success "Solution"

    This example involves a square root. The radicand ($x-2$) must be a non-negative value to ensure that we are not looking for the square root of a negative number. To determine possible $x$ values, solve the inequality:

    $\begin{aligned} x-2&\ge0\\ x&\ge2 \end{aligned}$

    The domain of this function is $\{x\in\mathbb{R}\mid x\ge2\}$, which means that the solution to this equation must be an $x$ value greater than or equal to $2$.

    To solve this equation,

    $\sqrt{x-2}\;$

    $=4$

    $\big(\sqrt{x-2}\big)^2\;$

    $=(4)^2$

    <!-- -->

    -   Square both sides.

    $x-2\;$

    $=16$

    $x\;$

    $=16+2$

    <!-- -->

    -   Add $2$ to isolate $x$.

    $x\;$

    $=18$

    Since $18$ is in the domain, $x=18$ is a possible solution.

    Checking our answer,

    $\begin{aligned} \text{LS}&=\sqrt{x-2}\\ &=\sqrt{18-2}\\ &=\sqrt{16}\\ &=4 \end{aligned}$

    $\text{RS}=4$

    Since $\text{LS}=\text{RS}$, $x=18$ is the solution to the equation $\sqrt{x-2}=4$.

### Example 4

!!! info ""

    Solve $\sqrt[3]{2x-1}=3$.

??? success "Solution"

    This example involves a cube root (an odd root), which has domain $\{x\in\mathbb{R}\}$. The radicand ($2x-1$) can be a positive or negative value so the domain is $\{x\in\mathbb{R}\}$. To solve this equation,

    $\sqrt[3]{2x-1}$

    $=3$

    $\big(\sqrt[3]{2x-1}\big)^3$

    $=(3)^3$

    <!-- -->

    -   Cube both sides.

    $2x-1$

    $=27$

    $2x$

    $=27+1$

    $2x$

    $=28$

    $x$

    $=\dfrac{28}{2}$

    <!-- -->

    -   Use inverse operations to isolate $x$.

    $x$

    $=14$

    We can mentally check our answer, just as we would mentally check a linear equation:

    !!! info ""

        **Mental Check Box**

        $\sqrt[3]{2x-1}$

        $=\sqrt[3]{2(14)-1}$

        $=\sqrt[3]{28-1}$

        $=\sqrt[3]{27}$

        $=3$

        ✔

    Therefore, $x=14$ is the solution to the equation $\sqrt[3]{2x-1}=3$.

### Check Your Understanding 1

#### Question — Version 1

Solve $\sqrt[3]{x} = -6$.

#### Answer — Version 1

$x=-216$

#### Feedback — Version 1

$\begin{aligned} \sqrt[3]{x} &= -6 \\ x &= (-6)^3 \\ x &= -216\end{aligned}$

Checking our answer,

$\begin{aligned} \text{LS} &= \sqrt[3]{x} \\ &= \sqrt[3]{-216} \\ &=-6 \end{aligned}$

$\begin{aligned} \text{RS} &= -6 \end{aligned}$

Since $\text{LS}=\text{RS}$, $x=-216$ is the solution to $\sqrt[3]{x} = -6$.

#### Question — Version 2

Solve $\sqrt[4]{3x+244} = 4$.

#### Answer — Version 2

$x=4$

#### Feedback — Version 2

$\begin{aligned} \sqrt[4]{3x+244} &= 4 \\ 3x+44 &= 4^4\\ 3x+244 &= 256 \\ 3x &= 256-244 \\ 3x &= 12 \\ x &= 4 \end{aligned}$

Checking our answer,

$\begin{aligned} \text{LS} &= \sqrt[4]{3x+44} \\ &= \sqrt[4]{3(4)+44} \\ &= \sqrt[4]{256} \\ &= 4 \end{aligned}$

$\begin{aligned} \text{RS} &= 4 \end{aligned}$

Since $\text{LS}=\text{RS}$, $x=4$ is the solution to $\sqrt[4]{3x+244} = 4$.

#### Question — Version 3

Solve $x^5 = 32$.

#### Answer — Version 3

$x=2$

#### Feedback — Version 3

$\begin{aligned} x^5 &= 32\\ x&= \sqrt[5]{32} \\ x &= 2 \end{aligned}$

Checking our answer,

$\begin{aligned} \text{LS} &= x^5 \\ &= 2^5 \\ &= 32 \end{aligned}$

$\begin{aligned} \text{RS} &= 32 \end{aligned}$

Since $\text{LS}=\text{RS}$, $x=2$ is the solution to $x^5 = 32$.

### Example 5

!!! info ""

    Let's look at a few application problems involving radical equations.

    The lateral surface area, or lateral face, of a cone is represented by the equation

    $SA=\pi r\sqrt{r^2+h^2}$

    where $r$ is the radius, and $h$ is the height of the cone.

    Determine the height of the cone if the surface area is $342$ cm<sup>2</sup> and the radius is $8$ cm, where $r$ is the radius of the circular base.

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9000/NS3/NS3-03/NS3-03-P2/ConeLateralFace.svg){ .figure-link }

??? success "Solution"

    Substitute $SA=342$ and $r=8$, and solve for $h$.

    $SA$

    $= \pi r\sqrt{r^2+h^2}$

    $342$

    $= \pi (8)\sqrt{(8)^2+h^2}$

    $342$

    $=8\pi \sqrt{64+h^2}$

    $\left(\dfrac{342}{8\pi}\right)^2$

    $=64+h^2$

    <!-- -->

    -   Divide the left side by $8\pi$ and square the result.

    $\left(\dfrac{342}{8\pi}\right)^2-64$

    $=h^2$

    <!-- -->

    -   Subtract $64$.

    $\sqrt{\left(\dfrac{342}{8\pi}\right)^2-64}$

    $=h, \text{ since } h \gt 0$

    <!-- -->

    -   Take only the positive square root, since the height is greater than ‌$0$.

    $11$

    $\approx h$

    When you enter this into your calculator, you will find that $h$ is approximately $11$. After a quick mental check, you can convince yourself that we have found a valid solution.

    Therefore, the height of the cone is approximately $11$ cm.

### Check Your Understanding 2

#### Question — Version 1

The formula $V=\sqrt{g \times d}$ can be used to calculate the speed of a tsunami (for shallow water waves), where $V$ is the velocity (in m/s), $g$ is the acceleration of gravity ($9.8$ m/s<sup>2</sup>), and $d$ is the water depth (in m). If the velocity of a tsunami is $280$ m/s, determine the depth of the water, in m, rounded to the nearest hundredth.

#### Answer — Version 1

The depth of the water is $8000$ m.

#### Feedback — Version 1

$\begin{aligned} V &= \sqrt{g \times d} \\ 280 &= \sqrt{9.8 \times d} \\ 280^2 &= 9.8d \\ 78~400 &= 9.8d \\ 8000 &= d \end{aligned}$

Therefore, rounded to th nearest hundredth, the depth of the water is $8000$ m.

#### Question — Version 2

The time that it takes a pendulum to swing back and forth is $S$ (in s) and can be represented by the equation $S= 2 \pi \sqrt{\dfrac{L}{g}}$, where $L$ is the length of the pendulum (in m) and $g$ is the acceleration of gravity on earth ($9.8$ m/s<sup>2</sup>). If a pendulum takes $9$ s to swing back and forth, determine the length of the pendulum, in m, rounded to the nearest hundredth.

#### Answer — Version 2

The length of the pendulum is $20.11$ m.

#### Feedback — Version 2

$\begin{aligned} S &= 2 \pi \sqrt{\dfrac{L}{g}} \\ 9 &= 2 \pi \sqrt{\dfrac{L}{9.8}} \\ \dfrac{9}{2 \pi} &= \dfrac{L}{9.8} \\ \left(\dfrac{9}{2 \pi} \right)^2 &= \dfrac{L}{9.8} \\ \left(\dfrac{9}{2 \pi} \right)^2 \times 9.8 &= L \\ 20.11 &\approx L \end{aligned}$

Therefore, rounded to the nearest hundredth, the length of the pendulum is $20.11$ m.

## Solving Multi-Step Radical Equations

When solving multi-step radical equations, it will be necessary to remember the steps needed to solve a quadratic equation.

### Review of Solving Quadratic Equations

!!! info ""

    Recall

    To solve a quadratic equation is to find the value(s) of $x$ that satisfy the equation $ax^2+bx+c=0$, where $a\neq0$. A quadratic equation can have $0$, $1$, or $2$ solutions.

Some methods that can be used to solve a quadratic equation are:

<!-- -->

-   Using the graph.

-   Factoring.

    <!-- -->

    -   Ensure that one side of the equation is equal to $0$, and then factor the equation. Set each factor equal to $0$ and solve.

-   Using the quadratic formula.

    <!-- -->

    -   To solve the equation $ax^2+bx+c=0$, use the formula $x=\dfrac{-b\pm \sqrt{b^2-4ac}}{2a}$.

In the next example, we will look at solving quadratic equations using a variety of methods.

### Example 6

!!! info ""

    Solve using the indicated method:

    <!-- -->

    a.  $-2x^2+4x+9=5$ (graphing)
    b.  $(x-3)(2x+1)=0$ (factoring)
    c.  $x^2-7x+10=0$ (factoring)
    d.  $3x^2+5x-1=0$ (quadratic formula)

#### Solution — Part A

Solve $-2x^2+4x+9=5$ by graphing.

Graph the equations $y=-2x^2+4x+9$ and $y=5$ using graphing technology. Determine the points of intersection.

![Graph of y equals negative 2 x to the exponent 2 plus 4x plus 9 and y equals 5. The points of intersection are at (-0.732,5) and (2.732,5).](../../../assets/cemc/number-sense-and-algebraic-expressions/1f028117-GraphQuadratic.svg)

We can see from the graph that $y=5$ for $x$-values of approximately $-0.732$ and $2.732$, as these values were rounded. The solutions to the equation $-2x^2+4x+9=5$ are $x\approx-0.732$ and $x\approx2.732$.

Graphing is not the most effective way to solve a quadratic equation, as it is difficult to find exact solutions.

#### Solution — Part B

Recall part b): Solve $(x-3)(2x+1)=0$ by factoring. Notice that the left side of this equation has already been factored, so this method of solving is our best option! The only way that this equation can be true is if $x-3=0$ or if $2x+1=0$, as one of the factors must equal $0$.

Solve each equation separately.

$\begin{aligned}x-3&=0\\ x&=3 \end{aligned}$

or

$\begin{aligned} 2x+1&=0\\ 2x&=-1\\ x&=-\dfrac{1}{2} \end{aligned}$

The two solutions to the equation $(x-3)(2x+1)=0$ are $x=3$ and $x=-\dfrac{1}{2}$.

#### Solution — Part C

Recall part c): Solve $x^2-7x+10=0$ by factoring. This method can be used only when the quadratic can be factored, which in this case it can.

To solve this equation, ensure that there is a $0$ on one side of the equation, which there is, and follow these steps:

<!-- -->

1.  Factor.

    $$
    \begin{align*} x^2-7x+10&=0\\ (x-2)(x-5)&=0 \end{align*}
    $$

2.  Set each factor equal to $0$ and solve.

    $$
    \begin{align*} x-2&=0\\ x&=2 \end{align*}
    $$

    or

    $$
    \begin{align*} x-5&=0\\ x&=5 \end{align*}
    $$

The two solutions to the equation $x^2-7x+10=0\\$, are $x=2$ and $x=5$.

#### Solution — Part D

Recall part d): Solve $3x^2+5x-1=0$ using the quadratic formula. While factoring gives a tidy way to solve quadratic equations, it is difficult to use when the roots are irrational (as they are in this example). The quadratic formula works in all situations where the roots exist.

This equation is of the form $ax^2+bx+c=0$, where $a=3$, $b=5$, and $c=-1$. Substitute into the quadratic formula and simplify.

$\begin{aligned}x&=\dfrac{-b\pm \sqrt{b^2-4ac}}{2a}\\ &=\dfrac{-5\pm \sqrt{(5)^2-4(3)(-1)}}{2(3)}\\ &=\dfrac{-5\pm \sqrt{25+12}}{6}\\ &=\dfrac{-5\pm \sqrt{37}}{6}\\ \end{aligned}$

Therefore, $x$ has two solutions.

$\begin{aligned} x&=\dfrac{-5+ \sqrt{37}}{6}\\ &\approx0.180 \end{aligned}$

or

$\begin{aligned} x&=\dfrac{-5- \sqrt{37}}{6}\\ &\approx-1.847 \end{aligned}$

The two solutions to the equation $3x^2+5x-1=0$ are $x=\dfrac{-5\pm\sqrt{37}}{6}$ (or approximately $x=0.180$ and $x=-1.847$).

Now we will take the strategies used to solve quadratic equations and use them to solve radical equations.

Just as we saw with quadratics, we are able to solve radical equations graphically.

### Example 7

!!! info ""

    Solve $\sqrt{2x}=x-3$ by graphing.

??? success "Solution"

    Solving graphically is not an ideal method as it relies heavily on graphing technology. But with its use, we are able to determine the solution to the equation.

    Graph the left and right side of the equation individually. That is, graph $y=\sqrt{2x}$ and $y=x-3$ on the same grid.

    ![](../../../assets/cemc/number-sense-and-algebraic-expressions/3be7778c-IntersectingFunctions-2.svg)

    Use technology to determine the point of intersection at $(6.646,~3.646)$.

    ![](../../../assets/cemc/number-sense-and-algebraic-expressions/986941bf-IntersectingFunctions-3.svg)

    The $x$-coordinate of the point of intersection is the solution to the equation. Therefore, the solution to the equation $\sqrt{2x}=x-3$, as seen on the graph, is $x=6.646$.

    We'll need a more efficient way to solve equations than to rely on graphing technology. Let's look at solving algebraically.

### Example 8

!!! info ""

    Solve $x=\sqrt{3x+4}$ algebraically.

??? success "Solution"

    It is important to have a single radical on one side of the equation before attempting to rewrite the equation so that it is free of radical signs.

    In this example, $x=\sqrt{3x+4}$ is on the right side. So we can begin by squaring both sides, the inverse of taking the square root. We get

    $\begin{aligned} x &= \sqrt{3x+4} \\ (x)^2 &= (\sqrt{3x+4})^2 \\ x^2 &= 3x+4 \end{aligned}$

    $x^2=3x+4$ is a quadratic equation. We know how to solve quadratic equations. Move all terms to one side of the equal sign so that there is $0$ on the other side and factor. We get

    $\begin{aligned} x^2-3x-4 & = 0 \\ (x-4)(x+1) &= 0 \end{aligned}$

    Set each factor equal to zero and solve.

    $\begin{aligned} x-4&=0\\ x&=4 \end{aligned}$

    $\begin{aligned} x+1&=0\\ x&=-1 \end{aligned}$

    If this were simply a quadratic equation, we would say that it has two solutions, $x=4$ and $x=-1$. But we're solving a radical equation, so we cannot stop here.

    Remember where the quadratic equation came from. It was the result of rewriting a radical equation without the radical sign.

    Therefore, our solution must satisfy the domain of the radical equation as well as the quadratic equation. It must make the radicand, $3x+4$, a non-negative value, and both left and right sides should be equal in value.

    The domain of the radical equation is

    $3x+4\ge0$ so $x\ge \dfrac{-4}{3}$

    Both roots satisfy this condition, but let's make sure that they satisfy the equation.

    Check each possible $x$ value:

    **First Possible Solution: $x=4$**

    Substitute $4$ into the left side of the original equation. We get

    $\begin{aligned} \text{LS} &= x \\ &= 4 \end{aligned}$

    Substitute into the right side of the equation to get a value of

    $\begin{aligned} \text{RS} &= \sqrt{3x + 4} \\ &= \sqrt{3(4) + 4} \\ &= \sqrt{12+4} \\ &= \sqrt{16} \\ &=4 \end{aligned}$

    Since $\text{LS}=\text{RS}$, $x=4$ is a solution to the radical equation $x=\sqrt{3x+4}$.

    **Second Possible Solution: $x=-1$**

    Substitute $x=-1$ into the left side so the value is

    $\begin{aligned} \text{LS}&=x\\ &=-1 \end{aligned}$

    Substitue $x=-1$ into the right side to get a value of

    $\begin{aligned} \text{RS}&=\sqrt{3x+4}\\ &=\sqrt{3(-1)+4}\\ &=\sqrt{-3+4}\\ &=\sqrt{1}\\ &=1 \end{aligned}$

    Since $\text{LS}\ne\text{RS}$, $x=-1$ is not a solution to the radical equation $x=\sqrt{3x+4}$.

    Therefore, it has one solution, $x=4$.

### Extraneous Roots

Let's look a little closer at the solutions to the previous example. We found two possibilities but only one of those values made the radical equation true.

!!! info ""

    Recall

    An **extraneous root** is a solution to an equation arising from the process of solving but is not a valid solution to the original problem.

In the previous example, $x=-1$ is an extraneous root. We needed to solve the quadratic equation that appeared as part of the process of solving the radical equation. $x=-1$ is a solution to the quadratic equation but not the original radical equation that we were asked to solve.

Think of the left side, right side check that we performed.

$\text{LS} = -1$

$\text{RS} = \sqrt{1}$

$\text{RS} = 1$ (principal square root)

It would be impossible to get a negative value when looking for the principal square root.

### Steps to Solve a Radical Equation

Let's summarize the steps that we took in the previous example. There are steps that we can use moving forward to solve radical equations that have a single radical.

<!-- -->

1.  Rewrite the equation so that the radical is isolated on one side of the equal sign.

2.  Raise each side to the same exponent to eliminate the root.

    <!-- -->

    -   If it is a square root, raise both sides to the exponent $2$.

3.  Solve the resulting equation.

    <!-- -->

    -   Use inverse operations, factoring, or the quadratic formula.

4.  Check your solutions to ensure your answers belong in the domain and that they are not extraneous roots.

### Example 9

!!! info ""

    Solve $\sqrt{x}+3=4x$.

??? success "Solution"

    $\sqrt{x}+3$

    $= 4x$

    $\sqrt{x}$

    $= 4x - 3$

    <!-- -->

    -   Step 1: Begin by subtracting $3$ from the right side to get $\sqrt{x}$ all by itself on the left side.

    $\left(\sqrt{x}\right)^2$

    $= (4x-3)^2$

    <!-- -->

    -   Step 2: Square both sides.

    $x$

    $=16x^2-24x+9$

    <!-- -->

    -   Step 3: Expand the right side.

    $0$

    $=16x^2-25x+9$

    <!-- -->

    -   To solve the equation, we will need to get $0$ on one side. Subtract $x$ from the right side and simplify.

    $0$

    $=(16x-9)(x-1)$

    <!-- -->

    -   Factor and solve.

    Set each factor equal to zero and solve for $x$.

    $\begin{aligned} 16x-9&=0\\ 16x&=9\\ x&=\dfrac{9}{16}\\ \end{aligned}$

    or

    $\begin{aligned} x-1&=0\\ x&=1 \end{aligned}$

    The possible solutions are $x=\dfrac{9}{16}$ and $x=1$.

    For our fourth step, we check for extraneous solutions.

    The radicand needs to be a non-negative value. So the domain is $x\ge0$. The left and right sides should have an equal value if $\dfrac{9}{16}$ and/or $1$ are solutions to the original equation.

    **Check $x=\frac{9}{16}$**

    $\begin{aligned} \text{LS}&=\sqrt{\dfrac{9}{16}}+3\\ &=\dfrac{3}{4}+3\\ &=\dfrac{15}{4} \end{aligned}$

    $\begin{aligned} \text{RS}&=4x\\ &=4\left(\dfrac{9}{16}\right)\\ &=\dfrac{9}{4}\\ \end{aligned}$

    For **$x=\dfrac{9}{16}$**, we have that $\text{LS}\ne\text{RS}$.

    **Check** $x=1$

    $\begin{aligned} \text{LS}&=\sqrt{x}+3\\ &=\sqrt{1}+3\\ &=1+3\\ &=4 \end{aligned}$

    $\begin{aligned} \text{RS}&=4x\\ &=4(1)\\ &=4\\ \end{aligned}$

    For $x=1$, we have that $\text{LS}=\text{RS}$.

    Therefore, $\sqrt{x}+3=4x$ has one solution, $x=1$.

    $x=\dfrac{9}{16}$ is an extraneous root. It's the solution to the quadratic equation, but not the radical equation that we were originally asked to solve.

### Check Your Understanding 3

#### Question

Two possible roots are given for the radical equation $\sqrt{2x} + 2 = 2x$. Which one is the extraneous root?

<!-- -->

a.  $\dfrac{1}{2}$
b.  $2$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{1}{2}$

    **Feedback**

    Consider the root $\dfrac{1}{2}$:

    $\begin{aligned} \text{LS} &= \sqrt{2 \left( \dfrac{1}{2} \right)} +2 \\ &= \sqrt{1} + 2\\ &= 1 + 2 \\ &= 3 \end{aligned}$

    $\begin{aligned} \text{RS} &= 2 \left( \dfrac{1}{2} \right) \\ &=1 \end{aligned}$

    Since $LS \neq RS$, the root $\dfrac{1}{2}$ is extraneous.

### Example 10

!!! info ""

    Solve $\sqrt{3-x}=x-3$.

??? success "Solution"

    $\sqrt{3-x}\;$

    $=x-3$

    <!-- -->

    -   There is already a single radical on the left side.

    $\left(\sqrt{3-x}\right)^2\;$

    $=(x-3)^2$

    <!-- -->

    -   Square both sides.

    $3-x\;$

    $=x^2-6x+9$

    $0\;$

    $=x^2-6x+9+x-3$

    <!-- -->

    -   Expand and rearrange to have $0$ on one side.

    $0\;$

    $=x^2-5x+6$

    <!-- -->

    -   Factor and solve.

    $0\;$

    $=(x-2)(x-3)$

    $\begin{aligned} x-2&=0\\ x&=2 \end{aligned}$

    $\begin{aligned}x-3&=0\\ x&=3 \end{aligned}$

    Both roots satisfy the conditions of the domain, which is $x\le 3$.

    **Checking if $x=2$ is an extraneous root**

    $\begin{aligned} \text{LS}&=\sqrt{3-x}\\ &=\sqrt{3-2}\\ &=\sqrt{1}\\ &=1 \end{aligned}$

    $\begin{aligned} \text{RS}&=x-3\\ &=2-3\\ &=-1 \end{aligned}$

    Since $\text{LS}\ne\text{RS}$, $x=2$ is an extraneous root.

    **Checking if $x=3$ is an extraneous root**

    $\begin{aligned} \text{LS}&=\sqrt{3-x}\\ &=\sqrt{3-3}\\ &=\sqrt{0}\\ &=0 \end{aligned}$

    $\begin{aligned} \text{RS}&=3-3\\ &=3-3\\ &=0 \end{aligned}$

    Since $\text{LS}=\text{RS}$, $x=3$ is a solution to the equation $\sqrt{3-x}=x-3$.

### Example 11

!!! info ""

    Solve $5\sqrt{x}+3=2x$.

??? success "Solution"

    $5\sqrt{x}+3\;$

    $=2x$

    $5\sqrt{x}\;$

    $=2x-3$

    <!-- -->

    -   Subtract $3$ from the right side.

    $\left(5\sqrt{x}\right)^2\;$

    $=(2x-3)^2$

    <!-- -->

    -   Square both sides, remembering the Power of a Product Rule for Exponents.

    $5^2\left(\sqrt{x}\right)^2\;$

    $=4x^2-12x+9$

    $25x\;$

    $=4x^2-12x+9$

    $0\;$

    $=4x^2-12x+9-25x$

    <!-- -->

    -   Expand and rearrange to have $0$ on one side.

    $0\;$

    $=4x^2-37x+9$

    $0\;$

    $=(4x-1)(x-9)$

    <!-- -->

    -   Factor and solve.

    $\begin{aligned} 4x-1&=0\\ 4x&=1\\ x&=\dfrac{1}{4} \end{aligned}$

    $\begin{aligned} x-9&=0\\ x&=9 \end{aligned}$

    Both roots satisfy the conditions of the domain, which is $x\ge0\\$.

    **Checking if $x=\frac{1}{4}$ is an extraneous root**

    $\begin{aligned} \text{LS}&=5\sqrt{x}+3\\ &=5\sqrt{\dfrac{1}{4}}+3\\ &=5\left(\dfrac{1}{2}\right)+3\\ &=\dfrac{5}{2}+3\\ &=\dfrac{11}{2} \end{aligned}$

    $\begin{aligned} \text{RS}&=2x\\ &=2\left(\dfrac{1}{4}\right)\\ &=\dfrac{1}{2} \end{aligned}$

    Since $\text{LS}\ne\text{RS}$, $x=\dfrac{1}{4}$ is an extraneous root.

    **Checking if $x=9$ is an extraneous root**

    $\begin{aligned} \text{LS}&=5\sqrt{x}+3\\ &=5\sqrt{9}+3\\ &=5\left(3\right)+3\\ &=15+3\\ &=18 \end{aligned}$

    $\begin{aligned} \text{RS}&=2x\\ &=2\left(9\right)\\ &=18 \end{aligned}$

    Since $\text{LS}=\text{RS}$, $x=9$ is a solution to the radical equation.

### Check Your Understanding 4

#### Question — Version 1

Solve $\sqrt{3x+7}=x+1$ and determine if the solution is extraneous.

#### Answer — Version 1

$x=3$ is a solution.

$x=-2$ is the extraneous root.

#### Feedback — Version 1

$\begin{aligned} \sqrt{3x+7} &= x+1 \\ (\sqrt{3x+7})^2 &= (x+1)^2 \\ 3x+7 &= x^2+2x+1 \\ 0 &= x^2+2x+1-3x-7 \\ 0 &= x^2-x-6 \\ 0 &= (x-3)(x+2) \end{aligned}$

$\begin{aligned} x-3 &= 0 \\ x &= 3 \end{aligned}$

or

$\begin{aligned} x+2 &= 0 \\ x &= -2 \end{aligned}$

Both roots satisfy the conditions of the domain, which is $x \ge -2\frac{1}{3}$.

**Checking if $x=3$ is an extraneous root**

$\begin{aligned} \text{LS} &= \sqrt{3x+7} \\ &= \sqrt{3(3)+7} \\ &=\sqrt{9+7}\\ &= \sqrt{16} \\ &= 4 \end{aligned}$

$\begin{aligned} \text{RS} &= x+1 \\ &= 3+1 \\ &= 4 \end{aligned}$

Since $\text{LS}=\text{RS}$, $x=3$ is a solution.

**Checking if $x=-2$ is an extraneous root**

$\begin{aligned} \text{LS} &= \sqrt{3x+7} \\ &= \sqrt{3(-2)+7} \\ &=\sqrt{-6+7}\\ &= \sqrt{1} \\ &= 1 \end{aligned}$

$\begin{aligned} \text{RS} &= x+1 \\ &= -2+1 \\ &= -1 \end{aligned}$

Since $\text{LS} \ne \text{RS}$, $x=-2$ is an extraneous root.

#### Question — Version 2

Solve $2\sqrt{2x} + 2 = 3x$ and determine if the solution is extraneous.

#### Answer — Version 2

$x=2$ is the solution.

$x=\dfrac{2}{9}$ is the extraneous root.

#### Feedback — Version 2

$\begin{aligned} 2\sqrt{2x}+2 &= 3x \\ 2\sqrt{2x} &= 3x-2 \\ (2\sqrt{2x})^2 &= (3x-2)^2 \\ 2^2(\sqrt{2x})^2 &= 9x^2-12x+4 \\ 8x &= 9x^2-12x+4 \\ 0 &= 9x^2-12x+4-8x \\ 0&=9x^2-20x+4\\ 0 &= (x-2)(9x-2) \end{aligned}$

$\begin{aligned}x-2 &= 0 \\ x &= 2\end{aligned}$

or

$\begin{aligned} 9x-2 &= 0 \\ x &= \dfrac{2}{9} \end{aligned}$

Both roots satisfy the conditions of the domain, which is $x \ge 0$.

**Checking if $x=2$ is an extraneous root**

$\begin{aligned} \text{LS} &= 2\sqrt{2x}+2 \\ &= 2\sqrt{2(2)}+2 \\ &=2\sqrt{4}+2\\ &= 2(2)+2 \\ &= 6 \end{aligned}$

$\begin{aligned} \text{RS} &= 3x \\ &= 3(2) \\ &= 6 \end{aligned}$

Since $\text{LS}=\text{RS}$, $x=2$ is a solution.

**Checking if $x=\frac{2}{9}$ is an extraneous root**

$\begin{aligned} \text{LS} &= 2\sqrt{2x}+2 \\ &= 2\sqrt{2\left(\frac{2}{9}\right)}+2 \\ &=\sqrt{\frac{4}{9}}+2\\ &= 2\left(\frac{2}{3}\right)+2 \\ &= \frac{10}{3} \end{aligned}$

$\begin{aligned} \text{RS} &= 3x \\ &= 3\left(\frac{2}{9}\right) \\ &= \dfrac{2}{3} \end{aligned}$

Since $\text{LS} \ne \text{RS}$, $x=\dfrac{2}{9}$ is an extraneous root.

### Solving Equations With Two Radicals

What do we do when there are two radicals? Arrange the equation so that there is a radical on each side of the equal sign, then square both sides. Let's look at an example of solving an equation with two radicals.

### Example 12

!!! info ""

    The point $(1,-8)$ lies on a parabola. The $y$-intercept of the parabola, $(0,y)$, is $\sqrt{82}$ units away from this point. Find the possible coordinates of this point.

??? success "Solution"

    We need to find the point or points $(0,y)$ that is $\sqrt{82}$ units away from the point $(1,-8)$.

    <!-- -->

    -   To calculate the distance between two points, use the formula $d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$.
    -   Use this formula with the following values: $d=\sqrt{82}$, $x_1=1$, $x_2=0$, $y_1=-8$, and $y_2=y$.

    $d\;$

    $=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}$

    <!-- -->

    -   Simplify and expand under the square root sign.

    $\sqrt{82}\;$

    $=\sqrt{(0-1)^2+(y-(-8))^2}$

    $\sqrt{82}\;$

    $=\sqrt{(-1)^2+(y+8)^2}$

    $\sqrt{82}\;$

    $=\sqrt{1+y^2+16y+64}$

    $\sqrt{82}\;$

    $=\sqrt{y^2+16y+65}$

    $\left(\sqrt{82}\right)^2\;$

    $=\left(\sqrt{y^2+16y+65}\right)^2$

    <!-- -->

    -   Square both sides.

    $82\;$

    $=y^2+16y+65$

    $0\;$

    $=y^2+16y+65-82$

    <!-- -->

    -   Rearrange to have $0$ on one side and collect like terms.

    $0\;$

    $=y^2+16y-17$

    $0\;$

    $=(y+17)(y-1)$

    <!-- -->

    -   Factor and solve.

    $\begin{aligned}y+17&=0\\ y&=-17 \end{aligned}$

    $\begin{aligned} y-1&=0\\ y&=1 \end{aligned}$

    It is difficult to see the domain in this example. We will check for extraneous roots and in the process ensure that each radical is defined for the $y$ values that we found. To perform our check, we must always use the original equation. In this example, we use $\sqrt{82}=\sqrt{(-1)^2+(y-(-8))^2}$.

    **Checking if $y=-17$ is an extraneous root**

    $\text{LS}=\sqrt{82}$

    $\begin{aligned} \text{RS}&=\sqrt{(-1)^2+(y-(-8))^2}\\ &=\sqrt{(-1)^2+(-17+8)^2}\\ &=\sqrt{(-1)^2+(-9)^2}\\ &=\sqrt{1+81}\\ &=\sqrt{82}\\ \end{aligned}$

    Since $\text{LS}=\text{RS}$, $y=-17$ is a solution to the equation.

    **Checking if $y=1$ is an extraneous root**

    $\text{LS}=\sqrt{82}$

    $\begin{aligned} \text{RS}&=\sqrt{(-1)^2+(y+8)^2}\\ &=\sqrt{(-1)^2+(1+8)^2}\\ &=\sqrt{(-1)^2+(9)^2}\\ &=\sqrt{1+81}\\ &=\sqrt{82}\\ \end{aligned}$

    Since $\text{LS}=\text{RS}$, $y=1$ is a solution to the equation.

    You may be wondering how both $y=-17$ and $y=1$ are possible solutions. We were not given much information about the parabola at all, just that the point $(1,-8)$ is on it and a point $(0,y)$ on it is $\sqrt{82}$ units away.

    Both of these solutions are possible because the parabola can open up or down!

    ![The function negative 3 times open bracket x + 1 closed bracket squared + 4 opens downwards and passes through the points (0, 1) and (1, negative 8).](../../../assets/cemc/number-sense-and-algebraic-expressions/725a4d29-ParabolaDown.svg)

    ![The function 3 times open bracket x + 1 closed bracket squared minus 20 opens upwards and passes through the points (0, negative 17) and (1, negative 8).](../../../assets/cemc/number-sense-and-algebraic-expressions/f33a108c-ParabolaUp.svg)

### Try This Revisited

!!! info ""

    The three pieces making up a bracket have lengths $x+1$, $x+2$, and $\sqrt{2x+1}$.

    The sum of the lengths is $8$.

    Find the length of each of the three pieces.

    ![](../../../assets/cemc/number-sense-and-algebraic-expressions/84111f52-TriangularSupportBracket.svg)

??? success "Solution"

    The sum of the lengths is $8$, so we can form the following equation to solve:

    $\;(x+1)+(x+2)+\sqrt{2x+1}\;$

    $=8$

    <!-- -->

    -   Collect like terms on the left side.

    $\;x+1+x+2+\sqrt{2x+1}\;$

    $=8$

    $\;2x+3+\sqrt{2x+1}\;$

    $=8$

    $\;\sqrt{2x+1}\;$

    $=8-2x-3$

    <!-- -->

    -   Rearrange to have a single radical on the left side.

    $\;\sqrt{2x+1}\;$

    $=5-2x$

    $\;2x+1\;$

    $=(5-2x)^2$

    <!-- -->

    -   Square both sides.

    $\;2x+1\;$

    $=25-20x+4x^2$

    $\;0\;$

    $=25-20x+4x^2-2x-1$

    <!-- -->

    -   Expand and rearrange to have $0$ on one side.

    $\;0\;$

    $=4x^2-22x+24$

    $\;0\;$

    $=2(2x-3)(x-4)$

    <!-- -->

    -   Factor and solve.

    $\begin{aligned} 2x-3&=0\\ x&=\dfrac{3}{2} \end{aligned}$

    $\begin{aligned} x-4&=0\\ x&=4 \end{aligned}$

    The domain is

    $\begin{aligned} 2x+1\ge0\\ 2x\ge -1\\ x\ge\dfrac{-1}{2} \end{aligned}$

    Both roots satisfy the conditions of the domain; use $(x+1)+(x+2)+\sqrt{2x+1}=8$ to check for extraneous roots.

    **Checking if $x=\frac{3}{2}$ is an extraneous root**

    $\begin{aligned} \text{LS}&=(x+1)+(x+2)+\sqrt{2x+1}\\ &=\left(\dfrac{3}{2}\right)+1+\left(\dfrac{3}{2}\right) +2+\sqrt{2\left(\dfrac{3}{2}\right)+1}\\ &=6+\sqrt{4}\\ &=6+2\\ &=8 \end{aligned}$

    $\text{RS}=8$

    Since $\text{LS}=\text{RS}$, $x=\dfrac{3}{2}$ is solution.

    **Checking if $x=4$ is an extraneous root**

    $\begin{aligned} \text{LS}&=(x+1)+(x+2)+\sqrt{2x+1}\\ &=4+1+4+2+\sqrt{2(4)+1}\\ &=11+\sqrt{9}\\ &=11+3\\ &=14 \end{aligned}$

    $\text{RS}=8$

    Since $\text{LS}\ne\text{RS}$, $x=4$ is an extraneous root.

    The only possible value for $x$ is $x=\dfrac{3}{2}$. Use this value to determine the side lengths.

    **Side 1**

    $\begin{aligned} x+1&=\dfrac{3}{2}+1\\ &=\dfrac{5}{2} \end{aligned}$

    **Side 2**

    $\begin{aligned} x+2&=\dfrac{3}{2}+2\\ &=\dfrac{7}{2} \end{aligned}$

    **Side 3**

    $\begin{aligned} \sqrt{2x+1}&=\sqrt{2(\dfrac{3}{2})+1}\\ &=\sqrt{3+1}\\ &=\sqrt{4}\\ &=2 \end{aligned}$

    Therefore, the side lengths are $\dfrac{5}{2}$ units, $\dfrac{7}{2}$ units, and $2$ units.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we covered how to:

    <!-- -->

    -   Define an extraneous root as a solution to an equation arising from the process of solving, but not a valid solution to the original problem.

    -   Solve radical equations algebraically and graphically, identifying restrictions on the domain and any extraneous roots. To solve an equation with a single radical, follow these steps:

        <!-- -->

        1.  Rewrite the equation so that there is a single radical on one side of the equal sign.
        2.  Raise each side to the same exponent to eliminate the root.
        3.  Solve the equation.
        4.  Check your solutions to ensure your answers belong in the domain and that they are not extraneous roots.

    -   Solve real-world application problems involving radical equations.

### Take It With You

Solve $\sqrt{x-1}+\sqrt{x+2}=3$.

**HINT:** Begin by writing the equation with one radical on each side of the equal sign. Next, square both sides of the equation and collect like terms. Then, follow the previously mentioned Steps 1 through 4 to solve for $x$.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Solving One- and Two-Step Radical Equations.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Solving One- and Two-Step Radical Equations.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Solving Multi-Step Radical Equations.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Solving Multi-Step Radical Equations.

## Exercises

1.  Solve for $x$.

    <!-- -->

    a.  $x^3=-5832$
    b.  $\sqrt[4]{x}=6$
    c.  $x^{\frac{1}{5}}=4$
    d.  $\sqrt{x}=7$
    e.  $x^7=-1$

2.  The base length of a square-based pyramid can be represented by the equation $b=\sqrt{\dfrac{3V}{h}}$, where $V$ is the volume, $b$ is the side length of the base, and $h$ is the height of the pyramid. If the base length of the pyramid is $12.26$ cm and the height is $8.9$ cm, determine the volume, rounded to the nearest hundredth.

3.  Solve each equation. Identify the solutions and extraneous root(s).

    <!-- -->

    a.  $\sqrt[3]{2x+4}=4$
    b.  $\sqrt{439+10x}=23$
    c.  $x=\sqrt{3x+10}$
    d.  $0=2x-\sqrt{11x+3}$
    e.  $-\sqrt{2x-7}=-7$
    f.  $\sqrt{x+7}=2x-1$
    g.  $\sqrt{x^2+7x+11}=1$

4.  A rectangle has a width of $\sqrt{x}$ and a length of $\sqrt{x}+3$. If the diagonal is $3\sqrt{5}$ cm long, determine the dimensions of the rectangle.

5.  A piece of wire is $\sqrt{300}$ cm long. It is cut into two pieces of different lengths. Each piece is bent into a square. If the sum of the areas of the two squares is $13$ cm<sup>2</sup>, determine the length (as an exact value) of each piece of wire.

6.  The area of the given triangle is $30$ m<sup>2</sup>. Determine the value of $y$.

    ![The right triangle has base square root quantity y minus 55 metres and height square root quantity 2y minus 16 metres.](../../../assets/cemc/number-sense-and-algebraic-expressions/8c321205-Q6.svg)

??? success "Answers"

    1.  <!-- -->

        a.  $x=-18$
        b.  $x=1296$
        c.  $x=1024$
        d.  $x=49$
        e.  $x=-1$

    2.  $445.91$ cm<sup>3</sup>

    3.  <!-- -->

        a.  principal root: $x=30$; no extraneous root
        b.  principal root: $x=9$; no extraneous root
        c.  principal root: $x=5$; extraneous root: $x=-2$
        d.  principal root: $x=3$; extraneous root: $x=-\frac{1}{4}$
        e.  principal root: $x=28$; no extraneous root
        f.  principal root: $x=2$; extraneous root: $x=-\frac{3}{4}$
        g.  principal roots: $x=-5,-2$; no extraneous root

    4.  The rectangle has a width of $3$ cm and a length of $6$ cm.

    5.  The lengths of the two wires are $5\sqrt{3}+\sqrt{29}$ cm and $5\sqrt{3}-\sqrt{29}$ cm.

    6.  $y=80$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Substitute $b=12.26$ and $h=8.9$ into the formula $b=\sqrt{\dfrac{3V}{h}}$ and solve for $V$:

        $\begin{aligned} b&=\sqrt{\dfrac{3V}{h}}\\ 12.26&=\sqrt{\dfrac{3V}{8.9}}\\ (12.26)^2&=\dfrac{3V}{8.9}\\ 150.3076&=\dfrac{3V}{8.9}\\ \dfrac{150.3076\times8.9}{3}&=V\\ 445.91&\approx V \end{aligned}$

        Therefore, the volume is approximately $445.91$ cm<sup>3</sup>.

    3.  There is no solution provided for this question.

    4.  Let's consider the given rectangle.

        ![A rectangle with length square root x plus 3, width square root x, and diagonal length 3 times square root 5.](../../../assets/cemc/number-sense-and-algebraic-expressions/828453da-Q4.svg)

        Use the Pythagorean theorem to set up an equation, then solve for $x$.

        $\begin{aligned} (3\sqrt{5})^2&=(\sqrt{x})^2+(\sqrt{x}+3)^2\\ 9(5)&=x+(\sqrt{x}+3)(\sqrt{x}+3)\\ 45&=x+x+3\sqrt{x}+3\sqrt{x}+9\\ 45&=2x+6\sqrt{x}+9\\ 45-2x-9&=6\sqrt{x}\\ 36-2x&=6\sqrt{x}\\ (36-2x)^2&=(6\sqrt{x})^2\\ (36-2x)(36-2x)&=36(x)\\ 1296-72x-72x+4x^2&=36x\\ 4x^2-144x+1296-36x&=0\\ 4x^2-180x+1296&=0\\ 4(x^2-45x+324)&=0\\ 4(x-9)(x-36)&=0 \end{aligned}$

        $\begin{aligned} x-9&=0\\ x&=9 \end{aligned}$

        $\begin{aligned} x-36&=0\\ x&=36 \end{aligned}$

        Both roots satisfy the conditions of the domain, which is $x\gt0$.

        **Checking if $x=9$ is an extraneous root**

        $\begin{aligned} \text{LS}&=(3\sqrt{5})^2\\ &=9(5)\\ &=45 \end{aligned}$

        $\begin{aligned} \text{RS}&=(\sqrt{x})^2+(\sqrt{x}+3)^2\\ &=(\sqrt{9})^2+(\sqrt{9}+3)^2\\ &=(3)^2+(3+3)^2\\ &=9+(6)^2\\ &=9+36\\ &=45 \end{aligned}$

        Since $\text{LS}=\text{RS}$, **$x=9$** is a solution to the equation.

        **Checking if $x=36$ is an extraneous root**

        $\begin{aligned} \text{LS}&=(3\sqrt{5})^2\\ &=9(5)\\ &=45 \end{aligned}$

        $\begin{aligned} \text{RS}&=(\sqrt{x})^2+(\sqrt{x}+3)^2\\ &=(\sqrt{36})^2+(\sqrt{36}+3)^2\\ &=(6)^2+(6+3)^2\\ &=36+(9)^2\\ &=36+81\\ &=117 \end{aligned}$

        Since $\text{LS}\ne\text{RS}$, $x=36$ is an extraneous root.

        We can now determine the dimensions of the rectangle using **$x=9$**.

        $\begin{aligned} w&=\sqrt{x}\\ w&=\sqrt{9}\\ w&=3 \end{aligned}$

        and

        $\begin{aligned} l&=\sqrt{x}+3\\ l&=\sqrt{9}+3\\ l&=3+3\\ l&=6 \end{aligned}$

        Therefore, the rectangle has a width of $3$ cm and a length of $6$ cm.

    5.  There is no solution provided for this question.

    6.  Using the formula $A=\dfrac{bh}{2}$, substitute $A=30$, $b=\sqrt{y-55}$, and $h=\sqrt{2y-16}$ and solve for $y$.

        $\begin{aligned} A&=\dfrac{bh}{2}\\ 30&=\dfrac{\big(\sqrt{y-55}\big)\big(\sqrt{2y-16}\big)}{2}\\ 30\times 2&=\big(\sqrt{y-55}\big)\big(\sqrt{2y-16}\big)\\ 60&=\sqrt{(y-55)(2y-16)}\\ 60^2&=(y-55)(2y-16)\\ 3600&=2y^2-16y-110y+880\\ 0&=2y^2-126y-2720\\ 0&=2(y^2-63y-1360)\\ 0&=2(y-80)(y+17) \end{aligned}$

        $\begin{aligned} y-80&=0\\ y&=80 \end{aligned}$

        $\begin{aligned} y+17&=0\\ y&=-17 \end{aligned}$

        Only one of the roots ($y=80$) satisfies the conditions of the domain, which is $y\gt55$. This means that $y=-17$ is an extraneous root.

        **Checking if $y=80$ is an extraneous root**

        $\begin{aligned} \text{LS}&=30 \end{aligned}$

        $\begin{aligned} \text{RS}&=\dfrac{\big(\sqrt{y-55}\big)\big(\sqrt{2y-16}\big)}{2}\\ &=\dfrac{\big(\sqrt{80-55}\big)\big(\sqrt{2(80)-16}\big)}{2}\\ &=\dfrac{\big(\sqrt{25}\big)\big(\sqrt{160-16}\big)}{2}\\ &=\dfrac{\big(\sqrt{25}\big)\big(\sqrt{144}\big)}{2}\\ &=\dfrac{(5)(12)}{2}\\ &=\dfrac{60}{2}\\ &=30 \end{aligned}$

        Since $\text{LS}=\text{RS}$, **$y=80$** is a solution to the equation.

        Therefore, **$y=80$**.
