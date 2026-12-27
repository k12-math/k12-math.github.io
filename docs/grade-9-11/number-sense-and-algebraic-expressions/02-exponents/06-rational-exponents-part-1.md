---
title: "Lesson 6: Rational Exponents — Part 1"
source: "https://courseware.cemc.uwaterloo.ca/41/132/assignments/1071"
course: "Number Sense and Algebraic Expressions"
---

# Lesson 6: Rational Exponents — Part 1

## Let's Start Thinking

### Structural Analysis

When calculating loads for new building constructs, structural engineers consider fatigue resistance or how a material weakens after repeatedly applying loads.

!!! info ""

    **Fatigue Resistance**

    $F_{sr}=\left( \dfrac{\gamma}{nN} \right)^{\frac{1}{3}}$ where

    <!-- -->

    -   $\gamma =$ fatigue life constant
    -   $n=$ number of stress range cycles
    -   $N=$ number of passages of the moving load

One equation used when considering fatigue resistance for steel is fatigue resistance equals the fatigue life constant divided by the number of stress range cycles and the number of passages of the moving load, all to the exponent ‌$\dfrac13$.

In this lesson, we will explore what a rational exponent with a numerator of $1$ means mathematically.

[:material-image-outline: Figure: Steel bridge. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9000/Public_Html/NS1/NS1-05/NS1-05-P1/SteelBridge.jpg){ .figure-link }

<small>Source: Steel Bridge - SonerCdem/iStock/Getty Images</small>

!!! abstract "Lesson goals"

    <!-- -->

    -   Define the principal $n$<sup>th</sup> root of a number.
    -   Explore rational exponents of the form $\dfrac{1}{n}$.

### Try This

A person's body surface area ($BSA$) is used to help doctor's determine dosages of certain medications.

A commonly used formula to calculate someone's $BSA$ in square metres is given by

$$
BSA = \left(\frac{W\times H}{3600} \right)^\frac{1}{2}
$$

The weight in kilograms is given by $W$, and the height in centimetres is given by $H$.

Try to calculate your own body's surface area.

[:material-image-outline: Figure: The surface area of a 3D modelled human mannequin. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9000/Public_Html/NS1/NS1-05/NS1-05-P1/BodySurfaceArea.jpg){ .figure-link }

<small>Source: 3D Surface Area of a Human - Photitos2016/iStock/Getty Images</small>

## The $n$<sup>th</sup> Root

### The $n$<sup>th</sup> Root of a Number

Before we can start looking at rational exponents, we first need to define the $n$<sup>th</sup> root of a number. The reasoning behind this will become clearer as you move further into the lesson.

!!! info ""

    Let $x$ and $y$ be real numbers, and let $n$ be an integer so that $n\gt1$.

    If $x=y^n$, then $y$ is the $n$<sup>th</sup> root of $x$.

**Examples**

<!-- -->

a.  $9=3^2$ and $9=(-3)^2$, therefore $3$ and $-3$ are square roots of $9$.
b.  $8=2^3$, therefore $2$ is a cube root of $8$.
c.  $16=2^4$ and $16=(-2)^4$, therefore $2$ and $-2$ are $4$<sup>th</sup> roots of $16$.

From these examples, we see that some numbers have one $n$<sup>th</sup> root, while others have two $n$<sup>th</sup> roots. The number of $n$<sup>th</sup> roots is dependent on whether $n$ is even or odd. Where there are two real $n$<sup>th</sup> roots, it is often important for us to distinguish between which of the two roots we want. In the next part, we introduce a way to do exactly that.

Let's now define the principal $n$<sup>th</sup> root of a number. The principal $n$<sup>th</sup> root of a number $x$ is written as follows.

!!! info ""

    The principal $n$<sup>th</sup> root of a number $x$ is

    $$
    \sqrt[n]{x}
    $$

    This is equal to the $n$<sup>th</sup> root of $x$ that has the same sign as $x$.

This definition of principal $n$<sup>th</sup> root gives us a way of distinguishing which root we would like in the case where there is more than one root. If $x$ is positive, the principal $n$<sup>th</sup> root of $x$ will also be positive. When $x$ is negative, the principal $n$<sup>th</sup> root of $x$ will be negative.

The positive integer $n$ where $n$ is greater than $1$ is called the index. When $n$ equals $2$, we typically omit the index. Alternatively, we could say that where there is no index shown, it is understood to be $2$. The number $x$ is called the radican. The symbol between the index and the radican is called a radical symbol. The $n$<sup>th</sup> root of $x$ is called a radical.

![A radical with a radicand of x, and an index of n.](../../../assets/cemc/number-sense-and-algebraic-expressions/00f544f6-RadicalTerm-5.svg)

### Example 1

Evaluate the following. Evaluate implies we are looking for the principal $n$<sup>th</sup> root.

<!-- -->

a.  $\sqrt{64}$
b.  $\sqrt[3]{-125}$

Notice that we have omitted the index $2$. While it is not incorrect to write the $2$ like this, $\sqrt{64} = \sqrt[2]{64}$.

The convention is to omit it.

The square root of $64$ is asking us to find the number whose product with itself is equal to $64$. There are two numbers whose product with itself is $64$. These are $8$ and $-8$.

??? success "Solution"

    <!-- -->

    a.  Since we are asked for the principal square root of $64$ we require the positive square roots, since $64$ is positive. Principal square root of $64$:

        $$
        \begin{align*} \sqrt{64}&=\sqrt{8\times8}\\ &\; =\sqrt{8^2}\\ &\; =8 \end{align*}
        $$

        Further, we note that $64$ can be written as $8^2$. And the square root of $8^2$ is just $8$. Why? Squaring a number and taking the square root of a number are inverse operations, which essentially undo each other.

    Evaluate the cubed root of $-125$. This question is asking us to find the number whose product with itself three times is equal to $-125$.

    <!-- -->

    a.  Principal cube root of $-125$:

        $\begin{aligned} \sqrt[3]{-125}&=\sqrt[3]{(-5)\times(-5)\times(-5)}\\ &=\sqrt[3]{(-5)^3}\\ &=-5 \end{aligned}$

        Since we are asked for the principal cubed root of $-125$, the answer will be negative, since $125$ is negative. Unlike the previous example, there is only one real cube root of $-125$. Cubing a number and taking the cube root are inverse operations.

### Check Your Understanding 1

#### Question

Evaluate $-\sqrt{25}$.

??? success "Answer"

    $-5$

    **Feedback**

    $\begin{aligned} -\sqrt{25} &=-\sqrt{5 \times 5} \\ &=-\sqrt{5^{2}} \\ &=-5 \end{aligned}$

## Introduction to Rational Exponents Part 1

### Investigating $x^\frac{1}{2}$

At this point, you may be wondering why we introduced the principle $n$<sup>th</sup> root prior to beginning our exploration of rational exponents in the form of $\dfrac1n$. This will become clear as we move further into the lesson.

For now, let's keep this definition in mind as we work through some example problems.

!!! info ""

    Let's consider $x^\frac{1}{2}$ algebraically, where $x \in \mathbb{R}, x\ge0$.

    How can we use $x^\frac{1}{2}$ within a power of a power, so that the expression simplifies to $x$?

In this case, we are going to revisit the power of a power rule for exponents. Take a moment to think about how you could apply the rule using $x^\frac{1}{2}$ within a power of a power to give you a result of $x$.

!!! info ""

    **Power of a Power Rule**

    The **power of a power** rule states that when a power is raised to an exponent, you may **multiply the exponents** together to simplify the expression.

$$
\left(x^{\frac12}\right)^{?}=x
$$

#### Solution — Power of a Power for Exponents

Using the **Power of a Power Rule** for Exponents:

$\begin{aligned}\left(x^{\frac{1}{2}}\right)^{2} &=x^{\frac{1}{2} \times 2} \\ &=x \end{aligned}$

!!! info ""

    Now if $x=9$, we know that $\left(9^{\frac{1}{2}}\right)^2$ will be $9$.

    What number must $9^\frac{1}{2}$ be equal to in order to make this true?

**Hint:** We are looking for a number that when it is squared, gives us $9$.

### Investigating $x^\frac{1}{2}$Summary

In our investigation, we looked at $x^\frac{1}{2}$ within a power of a power to get a result of $x$, where $x \in \mathbb{R}, x \ge 0$.

!!! info ""

    **Within a Power of a Power Rule**

    $\begin{aligned} \left(x^\frac{1}{2}\right)^2 &=x^{\left(\frac{1}{2}\times2\right)}\\ &=x \end{aligned}$

From this example, you may now understand why this lesson began by discussing the $n$<sup>th</sup> root of a number.

A power having an exponent of the form $\dfrac{1}{n}$, where $n$ is an integer greater than $1$, is equivalent to the **principal $n$<sup>th</sup> root of a number**.

Recall the following definition.

!!! info ""

    The principal $n$<sup>th</sup> root of a number $x$ is

    $$
    \sqrt[n]{x}
    $$

    Note that $n$ is an integer value greater than $1$, and $x$ is any real number.

    This is equal to the $n$<sup>th</sup> root of $x$ that has the same sign as $x$.

Knowing $\left(x^\frac{1}{2}\right)^2=x$, we can conclude that the number multiplied by itself twice to give us $x$ would need to be the square root of $x$. In other words, the square root of $x$ squared gives us $x$. This shows us that $x^\frac{1}{2}=\sqrt x$ .

### Explore This 1

#### Description

What does the exponent of $\frac12$ mean on a variable $x$? Here is a graph of $y=x^{\frac12}$, with an arbitrary point $A$ labeled on the graph. As you move the point, observe how its $x$ and $y$ coordinates change.

**Option 1**

![Point A is labeled at (1,1) on the graph y=x^(1 over 2)](../../../assets/cemc/number-sense-and-algebraic-expressions/d38eb89b-xt-1.png)

**Option 2**

![Point A is labeled at (7,2.65) on the graph y=x^(1 over 2)](../../../assets/cemc/number-sense-and-algebraic-expressions/607eeb94-xt-2.png)

**Option 3**

![Point A is labeled at (15,3.87) on the graph y=x^(1 over 2)](../../../assets/cemc/number-sense-and-algebraic-expressions/711c552e-xt-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Square Root Function](https://ggbm.at/gymvpudw)

### Explore This 1 Summary

In Explore This 1, you may have observed that

<!-- -->

-   the point could be moved along the function such that the $x$-coordinates shown were always integer values but not all the matching $y$-coordinates were integers, and
-   the points where $x$ and $y$ values were both integer values may have helped you identify that the correpsonding $y$-value for each $x$-value is equal to the square root of $x$.

Looking at the table of values and the corresponding graph of $y=x^\frac{1}{2}$, we can see that an exponent of the form $\dfrac{1}{n}$ means the same thing as finding the **principal $n$<sup>th</sup> root of a number**.

| $x$ | $y=x^\frac{1}{2}$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $1$ |
| $4$ | $2$ |
| $9$ | $3$ |

Note: all of the $y$-coordinates represent $\sqrt x$.

![A graph of y equals x to the exponent of one half is constructed. The x-axis spans from 0 to 12.](../../../assets/cemc/number-sense-and-algebraic-expressions/e6297f5f-QuadraticGraph-1.svg)

In Explore This 1, you may also have noticed that the graph of $y=x^\frac{1}{2}$ appears only in Quadrant I.

![Aside from the origin, the graph of y = x to the power one-half exists only where x is greater than 0 and y is greater than 0.](../../../assets/cemc/number-sense-and-algebraic-expressions/0b79a592-QuadraticGraph-2.svg)

Knowing that $x^\frac{1}{2}=\sqrt x$, we can reason why this is the case:

<!-- -->

-   Since the function represents the principal $n$<sup>th</sup> root, we see only positive roots.
-   You cannot take the square root of a negative number because a number (other than $0$) multiplied by itself will always give you a positive answer.
-   Therefore, $x$ must be equal to or greater than zero, explaining the restriction of $x\ge 0$, placed on $x$ in the algebraic investigation of $x^{\frac{1}{2}}$.

!!! info ""

    If the value of $n$ in the rational exponent is an **even number**, then the value of $x$, or the base of the power, must be a non-negative value. A negative base in this case will not evaluate to a real number.

## Introduction to Rational Exponents Part 2

### Investigating $x^\frac{1}{3}$

!!! info ""

    Let's now consider $x^\frac{1}{3}$ algebraically, where $x \in \mathbb{R}$, $x \geq 0$, in the same way we looked at $x^\frac{1}{2}$.

    Take a moment to think about how can we use $x^\frac{1}{3}$ within a **power of a power** so that the expression simplifies to $x$?

$$
\left(x^{\frac13}\right)^{?}=x
$$

!!! info ""

    **Power of a Power Rule**

    The **power of a power** rule states that when a power is raised to an exponent, you may **multiply the exponents** together to simplify the expression.

#### Solution — Power of a Power for Exponents

Using the **Power of a Power Rule** for Exponents:

$\begin{aligned}\left(x^{\frac{1}{3}}\right)^{3} &=x^{\frac{1}{3} \times 3} \\ &=x \end{aligned}$

!!! info ""

    Now if $x=8$, we know that $\left (8^\frac{1}{3} \right )^3$ will be $8$.

    What number must $8^\frac{1}{3}$ be equal to in order to make this true?

**Hint:** We are looking for a number that when it is cubed, gives us $8$.

### Investigating $x^\frac{1}{3}$Summary

In our second Investigation, we considered $x^\frac{1}{3}$ within a power of a power to get a result of $x$, where $x \in \mathbb{R}$.

!!! info ""

    **Within a Power of a Power Rule**

    $\begin{aligned} \left(x^\frac{1}{3}\right)^3&=x^{\left(\frac{1}{3}\times3\right)}\\ &=x \end{aligned}$

We can see that the number multiplied by itself three times to give $x$ would need to be the cube root of $x$. In other words, the cube root of $x$ cubed is $x$.

This shows us that $x^\frac{1}{3}=\sqrt[3] x$ . Again, we can see that a power having an exponent of the form $\dfrac{1}{n}$, where $n$ is an integer greater than $1$, is equivalent to the **principal $n$<sup>th</sup> root of a number**.

### Explore This 2

#### Description

What does the exponent of $\frac13$ mean on a variable $x$? Here is a graph of $y=x^{\frac13}$, with an arbitrary point $A$ labeled on the graph. As you move the point, observe how its $x$ and $y$ coordinates change.

**Option 1**

![Point A is labeled at (negative 27, negative 3) on the graph y=x^(1 over 3)](../../../assets/cemc/number-sense-and-algebraic-expressions/ef75a19a-xt2-1.png)

**Option 2**

![Point A is labeled at (negative 4, negative 1.59) on the graph y=x^(1 over 3)](../../../assets/cemc/number-sense-and-algebraic-expressions/a34dfc26-xt2-2.png)

**Option 3**

![Point A is labeled at (15, 2.47) on the graph y=x^(1 over 3)](../../../assets/cemc/number-sense-and-algebraic-expressions/221748b2-xt2-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Cube Root Function](https://ggbm.at/vb5t6nqd)

### Explore This 2 Summary

In the Explore This 2, we investigated the function $y=x^\frac{1}{3}$, and you may have observed that

<!-- -->

-   the point could be moved along the function such that the $x$-coordinates shown were always integer values but not all the matching $y$-coordinates were integers, and
-   the points where $x$ and $y$ values were both integer values may have helped you identify that the correpsonding $y$-value for each $x$-value is equal to the cube root of $x$.

Looking at the table of values and the corresponding graph of $y=x^\frac{1}{3}$, we can also conclude that the exponent of $\dfrac{1}{3}$ means the same thing as taking the cube root of a number.

| $x$ | $y=x^\frac{1}{3}$ |
| --- | --- |
| $-27$ | $-3$ |
| $-8$ | $-2$ |
| $-1$ | $-1$ |
| $0$ | $0$ |
| $1$ | $1$ |
| $8$ | $2$ |
| $27$ | $3$ |

Note: all of the $y$ coordinates are equal to $\sqrt[3] x$.

![A graph of y equals x to the exponent of one third is constructed. The x-axis spans from -30 to 30.](../../../assets/cemc/number-sense-and-algebraic-expressions/fd4effac-CubicGraph-1.svg)

Another approach is to recognize that each $y$ value multiplied by itself three times will result in the corresponding $x$ value.

You may have also noticed that the graph $y=x^\frac{1}{3}$ appears in Quadrants Ⅰ and Ⅲ.

![Aside from the origin, the graph lies where x and y are both greater than 0 or both less than 0.](../../../assets/cemc/number-sense-and-algebraic-expressions/335f4e6c-CubicGraph-2.svg)

Knowing that $x^\frac{1}{3}=\sqrt[3] x$, we can reason why this is the case.

!!! info ""

    A number multiplied by itself three times will always give you a number with the same sign that you started with.

This is why the coordinates only appear in Quadrant Ⅰ and Ⅲ. If $x$ is negative, $y$ will also be negative, and if $x$ is positive, then $y$ will also be positive.

Notice that there are no restrictions on our domain for $y=x^\frac{1}{3}$. This is a key difference between this function and that of $y=x^\frac{1}{2}$. If we are working with an **odd** $n$<sup>th</sup> root, then $x$ can be any real number.

Summarizing, we can say that evaluating a power with an exponent of $\dfrac{1}{n}$ (where $n$ is an integer greater than $1$) is equivalent to finding the principal $n$<sup>th</sup> root of the base.

This is why we introduced the principal $n$<sup>th</sup> root prior to looking at rational exponents.

$$
x^\frac{1}{n}=\sqrt[n] x
$$

where,

<!-- -->

-   $n$ is an integer greater than $1$ and $x$ is any real number,
-   if $n$ is even, then $x\ge0$, and
-   if $n$ is odd, then $x$ can be any real number.

![A radical with a radicand of x, and an index of n.](../../../assets/cemc/number-sense-and-algebraic-expressions/00f544f6-RadicalTerm-5.svg)

Notice that the denominator of the exponent becomes the index of the radical.

Remember, the principal $n$<sup>th</sup> root will always have the same sign as the radicand.

### Example 2

!!! info ""

    Let's look at an example. Evaluate $64^\frac{1}{3}$.

This means we want to find the cubed root of $64$ or a number that multiplies by itself three times to give us $64$.

??? success "Solution"

    $64^\frac{1}{3}$

    $=\sqrt[3]{64}$

    rewrite the exponent of $\dfrac{1}{3}$ as $\sqrt[3]{\phantom{x}}$

    $=\sqrt[3]{4\times 4\times 4}$

    $=\sqrt[3]{4^3}$

    $=4$

### Example 3

!!! info ""

    Let's now evaluate $(-16)^\frac{1}{4}$.

This means we want to find the fourth root of $-16$, or a number that multiplies by itself four times to give us $-16$.

Here we will need to recognize that the denominator of the rational exponent is an even number.

??? success "Solution"

    $(-16)^\frac{1}{4} = \sqrt[4]{-16}$

    Does not evaluate to a real number!

    Recall from the graph of $y=x^{\frac12}$ to the exponent one half where we saw the function only appeared in the first quadrant.

    ![](../../../assets/cemc/number-sense-and-algebraic-expressions/e6297f5f-QuadraticGraph-1.svg)

    We concluded previously that if the value of $n$ in the rational exponent is an even integer, then the value of $x$, or the base of the power, must be non-negative. This means that for us to evaluate a real number, the base needs to be non-negative.

    !!! info ""

        Recall

        From the graph of $y=x^\frac{1}{2}$:

        <!-- -->

        -   If the value of $n$ in the rational exponent is an **even integer**, then the value of $x$, or the base of the power, must be a non-negative value.
        -   A negative base in this case will not evaluate to a real number.

    In this case, notice that $\begin{aligned} &2^4=16\\ \end{aligned}$ and $(-2)^4 = 16$, but neither will result in $-16$.

    Therefore, we will simply write that there is no real solution.

### Example 4

!!! info ""

    Evaluate $345^\frac{1}{5}$.

??? success "Solution"

    For this example, it will be necessary to approximate the answer using a calculator, since the answer will not be an integer value. There are two ways you can enter a rational exponent into a calculator or a computer.

    The first is to simply enter the number in exactly as you see it with a rational exponent.

    **Option 1**

    Enter the rational exponent using your exponent button, exp. Sometimes a calculator will require that you use brackets, () , around the exponent.

    The alternative way is to enter the number in using the $n$<sup>th</sup> root function.

    **Option 2**

    Enter the $n$<sup>th</sup> root on your calculator. The button may appear as $\sqrt[x]{\phantom{x}} \space$.

    Evaluating, we find that

    $345^\frac{1}{5} \approx 3.218$

    or

    $\sqrt[5]{345}\approx 3.218$

    Either entry method will give you an approximate result of $3.218$.

### Check Your Understanding 2

#### Question — Version 1

Does $(-64)^{\frac{1}{3}}$ simplify to a real number?

#### Answer — Version 1

Yes

#### Feedback — Version 1

Since $3$ is an odd integer, this power simplifies to a real number.

#### Question — Version 2

Does $(-25)^{\frac{1}{2}}$ simplify to a real number?

#### Answer — Version 2

No

#### Feedback — Version 2

Since the base is negative and $2$ is an even integer, this power does not simplify to a real number.

### Check Your Understanding 3

#### Question

Evaluate $(-729)^{\frac{1}{3}}$ without the use of a calculator.

??? success "Answer"

    $-9$

    **Feedback**

    $\begin{aligned} (-729)^{\frac{1}{3}} &=\sqrt[3]{(-729)} \\ &=\sqrt[3]{-9 \times-9 \times-9} \\ &=\sqrt[3]{(-9)^{3}} \\ &=-9 \end{aligned}$

### Try This Revisited

In the Try This problem at the beginning of this lesson, you were asked to try and calculate your own body's surface area using the equation:

$$
BSA = \left(\dfrac{W\times H}{3600} \right)^\frac{1}{2}
$$

where

<!-- -->

-   $W$ is the weight in kilograms, and
-   $H$ is the height in centimetres.

If we consider a $13$ year old who is $163$ cm tall and weighs $45$ kg, we can substitute these values into the formula as follows:

$$
BSA= \left( \dfrac{45 \times 163}{3600} \right)^\frac{1}{2}
$$

Knowing that the exponent of $\dfrac{1}{2}$ is the same as taking the principal square root, we can write:

$$
BSA=\sqrt{\dfrac{7335}{3600}} \approx 1.43
$$

Therefore, a $13$ year with the given weight and height would have an approximate $BSA$ of $1.43$ square metres.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we have defined an $n$<sup>th</sup> root and the principal $n$<sup>th</sup> root of a number. We then worked with rational exponents of the form $\dfrac{1}{n}$. Here are the key ideas presented through the example problems and Explore This activities.

    !!! info ""

        Let $x$ and $y$ be real numbers, and let $n$ be an integer so that $n\gt1$.

        If $x=y^n$, then $y$ is the $n$<sup>th</sup> root of $x$.

    !!! info ""

        The principal $n$<sup>th</sup> root of a number $x$ is

        $$
        \sqrt[n]{x}
        $$

        This is equal to the $n$<sup>th</sup> root of $x$ that has the same sign as $x$.

    If the rational exponent is of the form $\dfrac{1}{n}$, to simplify or evaluate the expression, we take the principal $n$<sup>th</sup> root of the base.

    $$
    x^\frac{1}{n}=\sqrt[n] x
    $$

    Note the following:

    <!-- -->

    -   $n$ is an integer greater than $1$ and $x$ is any real number.
    -   If $n$ is even, then $x\ge0$.
    -   If $n$ is odd, then $x$ can be any real number.

### Take It With You

What would it mean mathematically if instead of having a $1$ in the numerator of a rational exponent, we now had any integer value? For example, how would you evaluate $64^{\frac{5}{6}}$?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The nth Root.

## Explore This 1

### Explore This 1

#### This review item is taken from* Introduction to Rational Exponents Part 1.

<div class="applet" style="aspect-ratio: 770 / 390"><iframe src="https://www.geogebra.org/material/iframe/id/gymvpudw/width/770/height/390/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/gymvpudw)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/gymvpudw](https://ggbm.at/gymvpudw)</small>

## Explore This 2

### Explore This 2

#### This review item is taken from* Introduction to Rational Exponents Part 2.

<div class="applet" style="aspect-ratio: 770 / 390"><iframe src="https://www.geogebra.org/material/iframe/id/vb5t6nqd/width/770/height/390/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/vb5t6nqd)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/vb5t6nqd#](https://ggbm.at/vb5t6nqd)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Introduction to Rational Exponents Part 2.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Introduction to Rational Exponents Part 2.

## Exercises

1.  Evaluate.

    <!-- -->

    a.  $\sqrt{196}$
    b.  $\sqrt[3]{-729}$
    c.  $\sqrt[4]{1296}$
    d.  $\sqrt{625}$
    e.  $\sqrt[5]{-100~000}$

2.  Evaluate.

    <!-- -->

    a.  $256^{\frac{1}{8}}$
    b.  $343^{\frac{1}{3}}$
    c.  $(-32)^{\frac{1}{5}}$
    d.  $81^{\frac{1}{4}}$

3.  Evaluate.

    <!-- -->

    a.  $\sqrt{7^2}$
    b.  $\sqrt{5^4}$
    c.  $\sqrt{3^{10}}$
    d.  $\sqrt[3]{5^3}$
    e.  $\sqrt[3]{2^9}$
    f.  $\sqrt[4]{6^8}$

4.  Knowing that $\dfrac{a^{\frac{1}{n}}}{b^{\frac{1}{n}}}=\left(\dfrac{a}{b}\right)^{\frac{1}{n}}$ means $\dfrac{\sqrt[n]a}{\sqrt[n]b}=\sqrt[n]{\dfrac{a}{b}}$, use this rule to simplify the following:

    <!-- -->

    a.  $\sqrt{\dfrac{16^2}{8^2}}$
    b.  $\sqrt{\dfrac{1}{4}}$
    c.  $\dfrac{\sqrt[3]{750}}{\sqrt[3]{6}}$
    d.  $\dfrac{\sqrt[4]{405}}{\sqrt[4]{5}}$

5.  Knowing that $a^{\frac{1}{n}}b^{\frac{1}{n}}=(ab)^{\frac{1}{n}}$means $\sqrt[n]a\sqrt[n]b=\sqrt[n]{ab}$, use this rule to simplify the following:

    <!-- -->

    a.  $\sqrt{75}\times \sqrt3$
    b.  $\sqrt[3]2\times \sqrt[3]{108}$
    c.  $\sqrt5\sqrt{20}$

6.  Simplify the following expressions. Express your answer with a positive exponent.

    <!-- -->

    a.  $\left(\dfrac{8x^3}{27y^6}\right)^{\frac{1}{3}}$
    b.  $\left(\dfrac{x^\frac{1}{6}}{4y^{\frac{1}{4}}}\right)^{-2}$
    c.  $\left(\dfrac{16x^2}{y^2} \right)^{\frac{1}{2}}\div\left(\dfrac{y^{3}}{27x^6}\right)^{-\frac{1}{3}}$

7.  To find the radius of a sphere, we can use the formula $r=\left(\dfrac{3V}{4\pi} \right)^\frac{1}{3}$. The volume of a baseball is approximately $212$ cm<sup>3</sup>. Determine the radius of the baseball to the nearest tenth of a cm.

8.  To calculate the diameter of a nylon rope's maximum lifting power, Josh uses the formula:

    $d=\left(\dfrac{\text{SWL}}{k}\right)^{\frac{1}{2}}$

    where

    <!-- -->

    -   $\text{SWL}$ is the safe working load in pounds,
    -   $d$ is the diameter of the rope in inches, written as a fraction with a denominator of $8$ (in the formula, only use the numerator of this fraction), and
    -   $k$ is the constant for the rope. Different ropes have different constants based on the material used. The constant for nylon rope is $60$.

    If Josh wants to lift a grand piano that weighs $1200$ lbs, calculate the minimum diameter of nylon rope that he would need to use.

??? success "Answers"

    1.  <!-- -->

        a.  $14$
        b.  $-9$
        c.  $6$
        d.  $25$
        e.  $-10$

    2.  <!-- -->

        a.  $2$
        b.  $7$
        c.  $-2$
        d.  $3$

    3.  <!-- -->

        a.  $7$
        b.  $5^2=25$
        c.  $3^5=243$
        d.  $5$
        e.  $2^3=8$
        f.  $6^2=36$

    4.  <!-- -->

        a.  $2$
        b.  $\dfrac{1}{2}$
        c.  $5$
        d.  $3$

    5.  <!-- -->

        a.  $15$
        b.  $6$
        c.  $10$

    6.  <!-- -->

        a.  $\dfrac{2x}{3y^2}$
        b.  $\dfrac{16y^{\frac{1}{2}}}{x^{\frac{1}{3}}}$
        c.  $\dfrac{4}{3x}$

    7.  Approximately $3.7$ cm

    8.  The diameter of the nylon rope must be greater than or equal to $\dfrac{\sqrt{20}}{8}$ inches or $\dfrac{\sqrt{5}}{4}$inches.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $256^{\frac{1}{8}}=\sqrt[8]{256}=2$
        b.  $343^{\frac{1}{3}}=\sqrt[3]{343}=7$
        c.  $(-32)^{\frac{1}{5}}=\sqrt[5]{-32}=-2$
        d.  $81^{\frac{1}{4}}=\sqrt[4]{81}=3$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\begin{aligned} \sqrt{\dfrac{16^2}{8^2}} &=\dfrac{\sqrt{16^2}}{\sqrt{8^2}}\\ &=\dfrac{16}{8}\\ &=2 \end{aligned}$
        b.  $\begin{aligned} \sqrt{\dfrac{1}{4}} &=\dfrac{\sqrt{1}}{\sqrt{4}}\\ &=\dfrac{1}{2} \end{aligned}$
        c.  $\begin{aligned} \dfrac{\sqrt[3]{750}}{\sqrt[3]{6}} &=\sqrt[3]{\dfrac{750}{6}}\\ &=\sqrt[3]{125}\\ &=5 \end{aligned}$
        d.  $\begin{aligned} \dfrac{\sqrt[4]{405}}{\sqrt[4]{5}} &=\sqrt[4]{\dfrac{405}{5}}\\ &=\sqrt[4]{81}\\ &=3 \end{aligned}$

    5.  There is no solution to this question.

    6.  <!-- -->

        a.  $\begin{aligned} \left(\dfrac{8x^3}{27y^6}\right)^{\frac{1}{3}} &=\dfrac{8^{\frac{1}{3}}x^{(3)(\frac{1}{3})}}{27^{\frac{1}{3}}y^{(6)(\frac{1}{3})}}\\ &=\dfrac{2x}{{3y^2}} \end{aligned}$
        b.  $\begin{aligned} \left(\dfrac{x^\frac{1}{6}}{4y^{\frac{1}{4}}}\right)^{-2} &=\left(\dfrac{4y^\frac{1}{4}}{x^\frac{1}{6}}\right)^{2}\\ &=\dfrac{4^2y^{(\frac{1}{4})(2)}}{x^{(\frac{1}{6})(2)}}\\ &=\dfrac{16y^\frac{1}{2}}{x^\frac{1}{3}} \end{aligned}$
        c.  $\begin{aligned} \left(\dfrac{16x^2}{y^2} \right)^{\frac{1}{2}}\div\left(\dfrac{y^{3}}{27x^6}\right)^{-\frac{1}{3}} &=\dfrac{16^\frac{1}{2}x^{(2)(\frac{1}{2})}}{y^{(2)(\frac{1}{2})}}\div \left(\dfrac{27x^6}{y^3}\right)^{\frac{1}{3}}\\ &=\dfrac{4x}{y}\div \dfrac{27^\frac{1}{3}x^{(6)(\frac{1}{3})}}{y^{(3)(\frac{1}{3})}}\\ &=\dfrac{4x}{y}\div \dfrac{3x^2}{y}\\ &=\dfrac{4x}{y} \times \dfrac{y}{3x^2}\\ &=\dfrac{4}{3x} \end{aligned}$

    7.  There is no solution provided for this question.

    8.  Evaluating, we have

        $\begin{aligned} d&=\left(\dfrac{\text{SWL}}{k}\right)^\frac{1}{2}\\ d&=\left(\dfrac{1200}{60}\right)^\frac{1}{2}\\ d&=20^\frac{1}{2}\\ d&=\sqrt{20} \end{aligned}$

        The calculated $d$ value represents the numerator of the diameter with a denominator of $8$. The diameter of the nylon rope must be greater than or equal to $\dfrac{\sqrt{20}}{8}$ inches or $\dfrac{\sqrt{5}}{4}$inches.
