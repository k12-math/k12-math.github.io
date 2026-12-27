---
title: "Lesson 7: Rational Exponents — Part 2"
source: "https://courseware.cemc.uwaterloo.ca/41/132/assignments/1078"
course: "Number Sense and Algebraic Expressions"
---

# Lesson 7: Rational Exponents — Part 2

## Let's Start Thinking

### Investing Money

Many people deposit money into an investment portfolio and rely on interest to have their money make them more money. One type of interest earnings is called compound interest. One formula that can be used to calculate the amount of money earned from an investment is

$$
F=P(1+i)^n
$$

In the formula,

<!-- -->

-   ​​$F$ represents the future value,
-   $P$ represents the present value,
-   $i$ represents the annual interest rate, and
-   $n$ represents the length of the investment in years.

[:material-image-outline: Figure: Piggy bank on top of books. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Grades9000/Public_Html/NS1/NS1-06/NS1-06-P1/PiggyBank.jpg){ .figure-link }

<small>Source: Piggy Bank - seb\_ra/iStock/Getty Images</small>

People invest their money for different time periods and often that length of time does not reflect entire years. For example, you may wish to invest for eight months or $\dfrac{2}{3}$ of a year. To calculate the future value of an investment made for $8$ months, the formula becomes

$F=P(1+i)^{2 / 3}$

since $8$ months is $\dfrac{8}{12}=\dfrac{2}{3}$ years, the formula has an exponent that is a rational number.

!!! info ""

    A rational number is defined as a fraction where the numerator and denominator are\
    both integers, and the denominator cannot equal zero.

In this lesson, we will explore what a rational exponent means mathematically.

!!! abstract "Lesson goals"

    <!-- -->

    -   Simplify and evaluate positive rational exponents of the form $\dfrac{a}{n}$.
    -   Simplify and evaluate negative rational exponents of the form $\dfrac{-a}{n}$.

### Try This!

On a particular type of pavement, the braking distance $d$ (in metres) for a car travelling at a speed of $v$ kilometres per hour is given by

$$
d=\dfrac{1}{5000}v^\frac{5}{2}
$$

What is the braking distance for a car travelling at $100$ kilometres per hour?

## Positive Rational Exponents With a Numerator Not Equal to 1

### Positive Rational Exponents

Previously, we looked at rational exponents that only had a numerator of $1$, we have considered rational exponents in the form of $x^\frac{1}{n}$ where $n \gt 1,n \in \mathbb{Z}$ and $x \in \mathbb{R}$. Remember, when $n$ is an even number then $x \geq 0$.

However, because the definition of a rational number states that the numerator can be any integer value, let's now consider positive rational exponents where the numerator is not equal to $1$.

We will start by looking at the graph of $y=x^{\frac{2}{3}},x \in \mathbb{R}$. Take a moment to look closely at the labeled points on the graph.

What operations are being applied to $x$ as a result of its exponent $\dfrac{2}{3}$?

**Graph of** $y=x^{\frac{2}{3}},x \in \mathbb{R}$

![The points (negative 27, 9), (negative 8, 4), (0,0), (8, 4), and (27, 9) are labelled.](../../../assets/cemc/number-sense-and-algebraic-expressions/57b976a3-ExponentTwoThird-1.svg)

Let's rewrite $x^\frac{2}{3}$as a power of a power:

$\large \left(x^{\frac{1}{3}}\right)^2 = (\sqrt[3]x)^2$

By rewriting $\left(x^\frac{2}{3}\right)^2$, we can now see that we are taking the cube root of $x$ and then squaring that number. Let's confirm this with the points in our table of values created using the previous graph.

| $x$ | $y=x^\frac{2}{3}$ |
| --- | --- |
| $-27$ | $9$ |
| $-8$ | $4$ |
| $0$ | $0$ |
| $8$ | $4$ |
| $27$ | $9$ |

!!! info ""

    **Sample Calculation for $x = -27$**

    $\begin{aligned} \left((-27)^\frac{1}{3}\right)^2& =(-3)^2\\ & \;=9 \end{aligned}$

In fact, if we take the cubed root of any of the $x$ values and squared that number, the result will be the matching $y$ value. Knowing that the order of multiplication does not matter, what would happen if instead of rewriting $x^\frac{2}{3}$ as $(x^\frac{1}{3})^2$, we instead rewrite it as $(x^2)^\frac{1}{3}$?

Rewriting this way, we would

<!-- -->

1.  first square the value of $x$, and then
2.  take the cube root.

Let's see if this order will also work for the points in our table of values.

| $x$ | $y$ |
| --- | --- |
| $-27$ | $9$ |
| $-8$ | $4$ |
| $0$ | $0$ |
| $8$ | $4$ |
| $27$ | $9$ |

!!! info ""

    **Sample Calculation for $x = -27$**

    $\begin{aligned} \left((-27)^2\right)^\frac{1}{3}& \; =(729)^\frac{1}{3}\\ & \; =9 \end{aligned}$

In fact, if we square any of the $x$ values and then take the cubed root of that number, the result will be the matching $y$ value.

!!! info ""

    This means it does not matter which order you apply the cube root and squaring operations!

However, as we will see again in future examples, you may notice that squaring the base first here and then taking the cubed root means the numbers we are working with are larger and often less friendly to work with.

### Summarizing

Let's take a moment to summarize our findings so far.

**Rational Exponents of the Form $\dfrac{1}{n}$**

We know that $x$ to the exponent **$\dfrac{1}{n}$** means that we are finding the principal $n$<sup>th</sup> root of $x$.

$$
x^\frac{1}{n}=\sqrt[n]x
$$

<!-- -->

-   Here, $n$ is an integer greater than $1$, and $x$ is any real number.
-   If $n$ is even, then $x\ge0$.
-   If $n$ is odd, then $x$ can be any real number.

**Rational Exponents of the Form $\dfrac{a}{n}$**

Now we also know that $x^{\frac{a}{n}}$ means that we are finding the principal $n$<sup>th</sup> root of $x$ and then applying the exponent $a$. Alternatively, $x^{\frac{a}{n}}$ can mean that we are applying the exponent $a$ to the base $x$ and then taking the principal $n$<sup>th</sup> root. These are both equivalent representations of $x$ to the exponent **$\dfrac{a}{n}$**.

$$
x^\frac{a}{n} = \left(\sqrt[n]x\right)^a= \sqrt[n]{x^a}
$$

<!-- -->

-   Here, $n$ is an integer greater than $1$, $x$ is any real number, and $a$ is a positive integer value.
-   If $n$ is even, then $x\ge0$.
-   If $n$ is odd, then $x$ can be any real number.

Let's work through some examples together.

### Example 1

!!! info ""

    Evaluate $125^\frac{4}{3}$.

#### Solution 1

Let's consider a solution where we first take the cubed root of $125$, which is equal to $5$, and then apply the exponent, $4$. Then we can evaluate and we get

$\begin{aligned} 125^\frac{4}{3} &=\left(\sqrt[3] {125}\right)^4\\ &\; =5^4\\ &\; =625 \end{aligned}$

#### Solution 2

Next, we will consider the solution where we first apply the exponent, $4$, to the base, $125$, which is equal to $244,140,625$, and then take the cubed root. Working through the calculations, we get

$\begin{aligned} 125^\frac{4}{3} &=\sqrt[3] {125^4}\\ &\; =\sqrt[3]{125\times 125\times 125\times 125}\\ &\; =\sqrt[3]{244~140~625}\\ &\; =625 \end{aligned}$

Again, we get an answer of $625$.

This is a good place to notice that although both solutions lead us to the same answer, the first solution allows us to work with much friendlier numbers.

!!! info ""

    Recall that **$\left(\sqrt[n]x\right)^a= \sqrt[n]{x^a}$.**

### Check Your Understanding 1

#### Question

Evaluate the following without the use of a calculator.

<!-- -->

a.  $16^{\frac{3}{4}}$
b.  $36^{\frac{3}{2}}$
c.  $81^{\frac{5}{4}}$

??? success "Answer"

    <!-- -->

    a.  $8$
    b.  $216$
    c.  $243$

    **Feedback**

    <!-- -->

    a.  $16^{\frac{3}{4}}=(\sqrt[4]{16})^{3}=2^{3}=8$
    b.  $36^{\frac{3}{2}}=(\sqrt{36})^{3}=6^{3}=216$
    c.  $81^{\frac{5}{4}}=(\sqrt[4]{81})^{5}=3^{5}=243$

### Example 2

!!! info ""

    Evaluate $(-32)^\frac{2}{5}$.

??? success "Solution"

    First, take note that the base of this power is negative.

    This means that we need to check the denominator of the rational exponent to ensure it is not an even principle $n$<sup>th</sup> root.

    In this case, we are looking for the fifth root and will therefore be able to evaluate to a real number.

    Evaluating, we find

    $\begin{aligned} (-32)^{\frac{2}{5}} &=\sqrt[5]{(-32)^{2}} \\ &=(-2)^{2} \\ &=4 \end{aligned}$

### Check Your Understanding 2

#### Question

Do the following expressions simplify to a real number?

<!-- -->

a.  $(-9)^{\frac{3}{2}}$
b.  $(-32)^{\frac{4}{5}}$
c.  $(-16)^{\frac{5}{4}}$
d.  $(-27)^{\frac{2}{3}}$

??? success "Answer"

    <!-- -->

    a.  No
    b.  Yes
    c.  No
    d.  Yes

    **Feedback**

    <!-- -->

    a.  Since we are looking for an even root, $2$, a power with a negative base will not simplify to a real number.
    b.  Since we are looking for an odd root, $5$, a power with a negative base will simplify to a real number.
    c.  Since we are looking for an even root, $4$, a power with a negative base will not simplify to a real number.
    d.  Since we are looking for an odd root, $3$, a power with a negative base will simplify to a real number.

### Check Your Understanding 3

#### Question

Evaluate the following without the use of a calculator.

<!-- -->

a.  $(-243)^{\frac{3}{5}}$
b.  $(-125)^{\frac{2}{3}}$

??? success "Answer"

    <!-- -->

    a.  $-27$
    b.  $25$

    **Feedback**

    <!-- -->

    a.  $(-243)^{\frac{3}{5}}=(\sqrt[5]{-243})^{3}=(-3)^{3}=-27$
    b.  $(-125)^{\frac{2}{3}}=(\sqrt[3]{-125})^{2}=(-5)^{2}=25$

### Example 3

!!! info ""

    Evaluate $35^\frac{2}{7}$.

??? success "Solution"

    For this example, we will need to use a calculator to approximate an answer because the seventh root of $35$ is not an integer value.

    !!! info ""

        Recall that we can enter the expression with the exponent as a rational number or as the $n$<sup>th</sup> root in our calculator.

    Evaluating, we find

    $$
    35^\frac{2}{7} \approx 2.76
    $$

    Or, the second option is to use the $n$<sup>th</sup> root button. After taking the seventh root, remember to apply the exponent of $2$. Or in other words, square the seventh root.

    $$
    \left(\sqrt[7]{35}\right)^2 \approx 2.76
    $$

    Both entries will give an approximate answer of $2.76$.

### Try This Revisited

!!! info ""

    In our Try This question, we were given information about a particular type of pavement. We know that the braking distance $d$ (in metres) for a car travelling at a speed of $v$ kilometres per hour can be calculated using

    $$
    d=\dfrac{1}{5000}v^\frac{5}{2}
    $$

    What is the braking distance for a car travelling at $100$ kilometres per hour?

??? success "Solution"

    To solve this question, we can apply what we have learned about rational exponents.

    $d$

    $= \dfrac{1}{5000}(100)^\frac{5}{2}$

    <!-- -->

    -   Substitute in $100$ for $v$ in our formula.

    $d$

    $\begin{aligned} & = \dfrac{1}{5000} \sqrt{100}^5 \end{aligned}$

    <!-- -->

    -   An exponent of $\dfrac{5}{2}$ means we are looking for the square root of $100$ to the exponent $5$.

    $d$

    $\begin{aligned} & = \dfrac{1}{5000}(10^5) \end{aligned}$

    <!-- -->

    -   The square root of $100$ is $10$.

    $d$

    $\begin{aligned} & = \dfrac{100~000}{5000} \end{aligned}$

    <!-- -->

    -   $10$ to the exponent $5$ is $100~000$.

    $d$

    $\begin{aligned} & = 20 \end{aligned}$

    <!-- -->

    -   Completing the division, we see that $d=20$.

    Therefore, it will take the car $20$ metres to come to a complete stop on this particular pavement.

### Example 4

!!! info ""

    Write $\sqrt {x^3}$ as a power with base $x$.

??? success "Solution"

    In this example, we are asked to rewrite a radical expression as an equivalent power.

    To do this, we know that the square root function can be written using the rational exponent $\frac{1}{2}$. To simplify further, we can apply the power of a power rule.

    $$
    \begin{align*} \sqrt{x^3} &=(x^3)^\frac{1}{2}\\ &=x^\frac{3}{2} \end{align*}
    $$

    !!! info ""

        If we were to substitute any real number in for $x$, will $x^\frac{3}{2}$evaluate to give a real number?

    Recall that when we have an even denominator in a rational exponent, we cannot have a negative value for a base. This means we need to place restrictions on the $x$ values that can be substituted into this expression.

    We can recognize the required restriction that $x$ must be greater than or equal to $0$ by writing:

    $x^\frac{3}{2}$, $x\ge0, x \in \mathbb{R}$

### Example 5

!!! info ""

    Write $\sqrt[5] {x^4}$ as a power with base $x$.

??? success "Solution"

    In this example, we know that the fifth-root can be written using the rational exponent $\frac{1}{5}$. To simplify further, we can apply the power of a power rule.

    $$
    \begin{align*} \sqrt[5]{x^4} &=(x^4)^\frac{1}{5}\\ &=x^\frac{4}{5} \end{align*}
    $$

    Next, we will look to see if the denominator on the rational exponent is even. If it is, then we would need to include restrictions on $x$. In this example, the denominator is odd, and therefore we can simply state that $x$ can be any real number.

    $x^\frac{4}{5}$, $x \in \mathbb{R}$

### Check Your Understanding 4

#### Question

Write the following expressions as powers with base $x$. State one of the following restrictions on $x$: $x \in \mathbb{R}$ or $x \geq 0, x \in \mathbb{R}$.

<!-- -->

a.  $\left(\sqrt[3]{x}\right)^{8}$
b.  $(\sqrt[6]{x})^{5}$
c.  $(\sqrt[11]{x})^{2}$
d.  $(\sqrt[14]{x})^{3}$

??? success "Answer"

    <!-- -->

    a.  $(\sqrt[3]{x})^{8}=x^{\frac{8}{3}}$ where $x \in \mathbb{R}$
    b.  $(\sqrt[6]{x})^{5}=x^{\frac{5}{6}}$ where $x \geq 0, x \in \mathbb{R}$
    c.  $(\sqrt[11]{x})^{2}=x^{\frac{2}{11}}$ where $x \in \mathbb{R}$
    d.  $(\sqrt[14]{x})^{3}=x^{\frac{3}{14}}$ where $x \geq 0, x \in \mathbb{R}$

    **Feedback**

    The index becomes the denominator and the exponent becomes the numerator of the rational exponent. If the rational exponent has an odd denominator, then $x$ can be any real number.

## Negative Rational Exponents

### Working With Negative Rational Exponents

!!! info ""

    Recall that a rational number is a fraction where the numerator and the denominator are integers, and the denominator is not zero.

This means that rational exponents can also be negative.

Before we start working through some examples, it will be helpful to remember that when working with a power of a quotient, the exponent is distributed to both the numerator and denominator.

!!! info ""

    $\left( \dfrac{x}{y} \right)^n = \dfrac{x^n}{y^n}$, where $x$ and $y$ are integer values and $y\ne0$.

It will also be important to recall that an exponent of $-1$ produces the reciprocal of the base. Since $-n$ is equal to $(-1)(n)$, we can say that a base raised to a negative exponent is equal to the reciprocal of the base raised to the positive exponent.

!!! info ""

    $\left( \dfrac{x}{y} \right)^{-n} = \left(\dfrac{y}{x} \right)^n$ , where $x$ and $y$ are integer values and $x\neq 0$, $y\neq 0$.

### Example 6

!!! info ""

    Evaluate $16^{\frac{-1}{2}}$.

??? success "Solution"

    Since the exponent is negative, we will first rewrite the question as the reciprocal of the base raised to a positive exponent before we evaluate.

    $16^{\frac{-1}{2}}$

    $= \left (\dfrac{1}{16}\right)^\frac{1}{2}$

    $= \dfrac{1^\frac{1}{2}}{16^\frac{1}{2}}$

    <!-- -->

    -   The exponent is applied to both the numerator and denominator.

    $= \dfrac{\sqrt1}{\sqrt{16}}$

    <!-- -->

    -   The rational exponent of $\frac{1}{2}$ is equivalent to taking the square root of the base.

    $= \dfrac{1}{4}$

    !!! info ""

        Don't make the common error of using the reciprocal of the exponent instead of the reciprocal of the base!

### Example 7

!!! info ""

    Evaluate $(-27)^{\frac{-4}{3}}$.

??? success "Solution"

    Use the reciprocal of the base with a positive exponent before we evaluate.

    $(-27)^{\frac{-4}{3}}$

    $= \left (\dfrac{1}{-27} \right )^\frac{4}{3}$

    $= \dfrac{1^\frac{4}{3}}{(-27)^\frac{4}{3}}$

    <!-- -->

    -   Apply the exponent to both the numerator and denominator.

    $= \dfrac{\sqrt[3]1^4}{\sqrt[3]{-27}^4}$

    <!-- -->

    -   The rational exponent of $\dfrac{4}{3}$ is equivalent to taking the cube root of the base and then raising it to the exponent $4$.

    $=\dfrac{1^4}{(-3)^4}$

    $= \dfrac{1}{81}$

### Check Your Understanding 5

#### Question — Version 1

Are the following expressions equivalent to $125^{\frac{-5}{3}}$?

<!-- -->

a.  $\left(\dfrac{1}{125}\right)^{\frac{5}{3}}$
b.  $\left(\dfrac{-1}{125}\right)^{\frac{5}{3}}$
c.  $\dfrac{1}{3125}$
d.  $125^{\frac{3}{5}}$

#### Answer — Version 1

<!-- -->

a.  Yes
b.  No
c.  Yes
d.  No

#### Feedback — Version 1

To correctly simplify, we first take the reciprocal of the base and change the negative exponent to a positive exponent. This gives us $\left(\dfrac{1}{125}\right)^{\frac{5}{3}} .$ We then take the cube root of the base, which is $\dfrac{1}{5}$, and raise it to the $5^{\text{th}}$ power, giving $\dfrac{1}{3125}$ .

#### Question — Version 2

Are the following expressions equivalent to $81^{\frac{-3}{4}} ?$

<!-- -->

a.  $\left(\dfrac{-1}{81}\right)^{\frac{3}{4}}$
b.  $81^{\frac{4}{3}}$
c.  $\left(\dfrac{1}{81}\right)^{\frac{3}{4}}$
d.  $\dfrac{1}{27}$

#### Answer — Version 2

<!-- -->

a.  No
b.  No
c.  Yes
d.  Yes

#### Feedback — Version 2

To correctly simplify, we first take the reciprocal of the base and change the negative exponent to a positive exponent. This gives us $\left(\dfrac{1}{81}\right)^{\frac{3}{4}}$. We then take the $4^{\text{th}}$ root of the base, which is $\dfrac{1}{3}$, and cube it, giving $\dfrac{1}{27}$.

### Example 8

!!! info ""

    Evaluate $\left( \dfrac{25}{49} \right)^\frac{-3}{2}$.

??? success "Solution"

    $\begin{aligned} \left( \dfrac{25}{49} \right)^\frac{-3}{2} \end{aligned}$

    $\begin{aligned} =\left( \dfrac{49}{25} \right)^\frac{3}{2} \end{aligned}$

    <!-- -->

    -   Use the reciprocal of the base with a positive exponent.

    $=\dfrac{49^\frac{3}{2}}{25^\frac{3}{2}}$

    <!-- -->

    -   Apply the exponent to both the numerator and denominator.

    $= \dfrac{\sqrt{49}^3}{\sqrt{25}^3}$

    <!-- -->

    -   The rational exponent of $\dfrac{3}{2}$ is equivalent to taking the square root of the base and then cubing it.

    $=\dfrac{7^3}{5^3}$

    $= \dfrac{343}{125}$

### Key Ideas

Some key ideas to note from the examples are:

<!-- -->

-   When working with a power of a quotient, the exponent is distributed to both the numerator and denominator. For rational exponents, this means we are taking the principal $n$<sup>th</sup> root based on the exponent denominator and applying the exponent based on the numerator.

$$
\left( \dfrac{x}{y} \right)^\frac{a}{n} = \left( \dfrac{x^\frac{a}{n}}{y^\frac{a}{n}} \right)=\left(\dfrac{\sqrt[n]x^a}{ \sqrt[n]y^a}\right)
$$

Note that $x$, $y$, $a$, and $n$ are all integer values where $x\neq 0$, $y \neq 0$, $a\geq 0$, and $n\gt1$.

<!-- -->

-   When working with negative exponents, to rewrite the expression with a positive exponent, take the reciprocal of the base, and change the exponent to positive. Note that the denominators cannot equal zero.

$$
\left( \dfrac{x}{y}\right)^{\frac{-a}{n}} = \left( \dfrac{y}{x}\right)^{\frac{a}{n}}
$$

Again, $x$, $y$, $a$, and $n$ are all integer values where $x\neq 0$, $y\neq 0$, $a\geq 0$, and $n\gt1$.

### Check Your Understanding 6

#### Question — Version 1

Are the following expressions equivalent to $\left(\dfrac{1024}{243}\right)^{\frac{-1}{5}}$?

<!-- -->

a.  $\dfrac{3}{4}$
b.  $\left(\dfrac{243}{1024}\right)^5$
c.  $\left(\dfrac{243}{1024}\right)^{\frac{1}{5}}$
d.  $\dfrac{\sqrt[5]{243}}{\sqrt[5]{1024}}$

#### Answer — Version 1

<!-- -->

a.  Yes
b.  No
c.  Yes
d.  Yes

#### Feedback — Version 1

To correctly simplify, we first take the reciprocal of the base and change the negative exponent to a positive exponent. This gives us $\left(\dfrac{243}{1024}\right)^{\frac{1}{5}}$. We then distribute the exponent to the quotient and take the $5^{th}$ root of the base, giving $\dfrac{\sqrt[5]{243}}{\sqrt[5]{1024}}$. This is equal to $\dfrac{3}{4}$.

#### Question — Version 2

Are the following expressions equivalent to $\left(\dfrac{8}{27}\right)^{\frac{-4}{3}}$?

<!-- -->

a.  $\dfrac{(\sqrt[3]{27})^4}{(\sqrt[3]{8})^4}$
b.  $\left(\dfrac{-8}{27}\right)^{\frac{4}{3}}$
c.  $\dfrac{(\sqrt[4]{27})^3}{(\sqrt[4]{8})^3}$
d.  $\left(\dfrac{27}{8}\right)^{\frac{4}{3}}$

#### Answer — Version 2

<!-- -->

a.  Yes
b.  No
c.  No
d.  Yes

#### Feedback — Version 2

To correctly simplify, we first take the reciprocal of the base and change the negative exponent to a positive exponent. This gives us $\left(\dfrac{27}{8}\right)^{\frac{4}{3}}$. We then distribute the exponent to the quotient and take the cube root of the base, giving $\dfrac{(\sqrt[3]{27})^4}{(\sqrt[3]{8})^4}$.

#### Question — Version 3

Are the following expressions equivalent to $\left(\dfrac{9}{4}\right)^{\frac{-5}{2}}$?

<!-- -->

a.  $\left(\dfrac{3}{2}\right)^5$
b.  $\dfrac{(\sqrt{9})^5}{(\sqrt{4})^5}$
c.  $\left(\dfrac{2}{3}\right)^5$
d.  $\left(\dfrac{4}{9}\right)^{\frac{5}{2}}$

#### Answer — Version 3

<!-- -->

a.  No
b.  No
c.  Yes
d.  Yes

#### Feedback — Version 3

To correctly simplify, we first take the reciprocal of the base and change the negative exponent to a positive exponent. This gives us $\left(\dfrac{4}{9}\right)^{\frac{5}{2}}$. We then distribute the exponent to the quotient and take the square root of the base, giving $\dfrac{(\sqrt{4})^5}{(\sqrt{9})^5}$. This is equal to $\left(\dfrac{2}{3}\right)^5$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we have worked with rational exponents of the form $\dfrac{a}{n}$ and $\dfrac{-a}{n}$.

    Through the worked examples, we discovered the following:

    <!-- -->

    1.  Rational exponents can be of the form $\dfrac{a}{n}$, where $a$ is an integer $\ge0$ and $n$ is an integer greater than $1$.

        <!-- -->

        -   To simplify or evaluate an expression, we can take the principal $n$<sup>th</sup> root of the base, and apply the exponent $a$.

        -   Equivalently, to simplify we could apply the exponent $a$ to the base, and then take the principal $n$<sup>th</sup> root. Note the following:

            $$
            x^\frac{a}{n} = (\sqrt[n]x)^a= \sqrt[n]{x^a}
            $$

    2.  Rational exponents can be of the form $\dfrac{-a}{n}$, where $a$ is an integer $\ge0$ and $n$ is an integer greater than $1$.

        <!-- -->

        -   To simplify or evaluate an expression, we first rewrite the expression using a positive exponent. To do this, we take the reciprocal of the base and then change the exponent from negative to positive. Note the following:

            $$
            \left( \dfrac{x}{y}\right)^{\frac{-a}{n}} = \left( \dfrac{y}{x}\right)^{\frac{a}{n}}
            $$

            where $x$ and $y$ are integers such that $x\neq 0$ and $y \neq 0$.

    3.  When working with a power of a quotient, the exponent is distributed to both the numerator and denominator. For rational exponents, this means we are taking the $n$<sup>th</sup> root based on the exponent denominator and applying the exponent based on the numerator. Note the following:

        $$
        \left( \dfrac{x}{y} \right)^\frac{a}{n} = \left( \dfrac{x^\frac{a}{n}}{y^\frac{a}{n}} \right)=\left(\dfrac{\sqrt[n]x^a}{ \sqrt[n]y^a}\right)
        $$

        where $x$ and $y$ are integers such that $x\neq 0$ and $y \neq 0$; $a$ is an integer $\ge0$ and $n$ is an integer greater than $1$.

    4.  Remember that whenever the denominator of the rational exponent, $n$, is even, the base of the power cannot be a negative number. For example, $x^\frac{3}{4}$ can only be evaluated if $x\ge0$; we cannot find the fourth root of a negative number.

### Take It With You

As mentioned in this lesson, one mistake often made when working with negative rational exponents is to write the reciprocal of the exponent instead of just changing the sign after taking the reciprocal of the base.

**How will you remember not to make this mistake?**

$\left( \dfrac{125}{64} \right) ^\frac{-2}{3}\ne \left(\dfrac{64}{125} \right) ^{\frac{3}{2}}$

$\left( \dfrac{125}{64} \right) ^\frac{-2}{3}= \left(\dfrac{64}{125} \right) ^{{\frac{2}{3}}}$

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Positive Rational Exponents With a Numerator Not Equal to 1.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Positive Rational Exponents With a Numerator Not Equal to 1.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Positive Rational Exponents With a Numerator Not Equal to 1.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Positive Rational Exponents With a Numerator Not Equal to 1.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Negative Rational Exponents.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Negative Rational Exponents.

## Exercises

1.  Evaluate.

    <!-- -->

    a.  $81^\frac{3}{4}$
    b.  $49^ \frac{3}{2}$
    c.  $32^\frac{8}{5}$
    d.  $1000^\frac{5}{3}$

2.  Evaluate.

    <!-- -->

    a.  $\left(\dfrac{1}{8} \right)^\frac{-4}{3}$
    b.  $\left(\dfrac{1}{4} \right)^\frac{-7}{2}$
    c.  $\left(\dfrac{16}{81} \right)^\frac{-3}{4}$
    d.  $125^\frac{-2}{3}$

3.  Write each expression as a power with a positive exponent and then evaluate.

    <!-- -->

    a.  $\sqrt[3]{8^2}$
    b.  $\sqrt[5]{32^6}$
    c.  $\sqrt[4]{16^{-5}}$
    d.  $\sqrt{\left(\dfrac{16}{25}\right)^3}$
    e.  $\sqrt[3]{\left(\dfrac{-189}{7}\right)^{-2}}$

4.  Simplify. Write your answer with positive exponents.

    <!-- -->

    a.  $a^\frac{1}{2}a^\frac{-2}{3}$
    b.  $\left(\dfrac{1}{a}\right)^\frac{1}{2}a^\frac{-2}{3}$
    c.  $\left(\dfrac{1}{a} \right)^\frac{1}{3}\div a^\frac{-1}{3}$
    d.  $\dfrac{\left(\frac{1}{a} \right)^\frac{2}{3}a^\frac{-1}{3}}{(-a)^\frac{1}{3}\div\left(\frac{-1}{a} \right)^\frac{-1}{3}}$

5.  Express each power with an exponent of $12$ (i.e., $a^{12}$).

    <!-- -->

    a.  $5^3$
    b.  $6^{24}$
    c.  $11^{15}$
    d.  $d^\frac{2}{3}$

6.  Simplify $\left(\sqrt{\dfrac{8^{n+2}}{4^{2n-3}}}\right)^\frac{-4}{13}$ with a positive exponent and then evaluate when $n=-1$.

7.  The surface area of a sphere can be calculated using the formula

    $A=\pi^\frac{1}{3}(6V)^\frac{2}{3}$

    where

    A typical basketball has a volume of approximately $59~808$ cm<sup>3</sup>. Calculate the surface area of a basketball rounded to the nearest cm<sup>2</sup>.

    <!-- -->

    -   $A$ represents the surface area, and
    -   $V$ represents the volume.

8.  Faith invests $\$5000$ for $20$ months. The interest rate on her investment is $4\%$ per year. Calculate how much her investment will be worth after the $20$ months given:

    $F=P(1+i)^n$

    where

    <!-- -->

    -   $F$ is the future value of the investment,
    -   $P$ is the present value of the investment,
    -   $i$ is the annual interest rate (as a decimal), and
    -   $n$ is the length of the investment in years.

??? success "Answers"

    1.  <!-- -->

        a.  $27$
        b.  $343$
        c.  $256$
        d.  $100~000$

    2.  <!-- -->

        a.  $16$
        b.  $128$
        c.  $\dfrac{27}{8}$
        d.  $\dfrac{1}{25}$

    3.  <!-- -->

        a.  $8^\frac{2}{3}=4$
        b.  $32^{\frac{6}{5}}=64$
        c.  $\left(\dfrac{1}{16}\right)^\frac{5}{4}=\dfrac{1}{32}$
        d.  $\left(\dfrac{16}{25}\right)^\frac{3}{2}=\dfrac{64}{125}$
        e.  $\left(\dfrac{7}{-189}\right)^\frac{2}{3}=\dfrac{1}{9}$

    4.  <!-- -->

        a.  $\left(\dfrac{1}{a}\right)^\frac{1}{6}, \text{where }a\ne0$
        b.  $\left(\dfrac{1}{a}\right)^\frac{7}{6}, \text{where }a\ne0$
        c.  $1, \text{where }a\ne0$
        d.  $\dfrac{1}{a}, \text{where }a\ne0$

    5.  <!-- -->

        a.  $(5^\frac{1}{4})^{12}$
        b.  $(6^2)^{12}$ or $36^{12}$
        c.  $(11^\frac{15}{12})^{12}$ or $(11^\frac{5}{4})^{12}$
        d.  $(d^\frac{1}{18})^{12}$

    6.  $\dfrac{1}{\left(2^{12-n}\right)^\frac{2}{13}}$. When $n=1$, the expression evaluates to $\dfrac{1}{4}$.

    7.  Approximately $7396$ cm<sup>2</sup>

    8.  After $20$ months, Faith's investment will be worth $\$5337.76$.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\begin{aligned} \left(\dfrac{1}{8} \right)^\frac{-4}{3} &=8^\frac{4}{3}\\ &=\sqrt[3]{8}^4\\ &=2^4\\ &=16 \end{aligned}$
        b.  $\begin{aligned} \left(\dfrac{1}{4} \right)^\frac{-7}{2} &=4^\frac{7}{2}\\ &=\sqrt{4}^7\\ &=2^7\\ &=128 \end{aligned}$
        c.  $\begin{aligned} \left(\dfrac{16}{81} \right)^\frac{-3}{4} &=\left(\dfrac{81}{16} \right)^\frac{3}{4}\\ &=\sqrt[4]{\left(\dfrac{81}{16} \right)}^3\\ &=\left(\dfrac{3}{2}\right)^3\\ &=\dfrac{27}{8} \end{aligned}$
        d.  $\begin{aligned} 125^\frac{-2}{3} &=\left(\dfrac{1}{125} \right)^\frac{2}{3}\\ &=\sqrt[3]{\left(\dfrac{1}{125} \right)}^2\\ &=\left(\dfrac{1}{5}\right)^2\\ &=\dfrac{1}{25} \end{aligned}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\begin{aligned} a^\frac{1}{2}a^\frac{-2}{3} &=a^{\frac{1}{2}+\frac{-2}{3}}\\ &=a^\frac{-1}{6}\\ &=\left(\dfrac{1}{a} \right)^\frac{1}{6}, \text{where }a\ne0 \end{aligned}$
        b.  $\begin{aligned} \left(\dfrac{1}{a}\right)^\frac{1}{2}a^\frac{-2}{3} &=\left(\dfrac{1}{a}\right)^\frac{1}{2}\left(\dfrac{1}{a}\right)^\frac{2}{3}\\ &=\left(\dfrac{1}{a}\right)^{\frac{1}{2}+\frac{2}{3}}\\ &=\left(\dfrac{1}{a} \right)^\frac{7}{6}, \text{where }a\ne0 \end{aligned}$
        c.  $\begin{aligned} \left(\dfrac{1}{a} \right)^\frac{1}{3}\div a^\frac{-1}{3} &=\left(\dfrac{1}{a} \right)^\frac{1}{3}\div \left(\dfrac{1}{a}\right)^\frac{1}{3}\\ &=\left(\dfrac{1}{a} \right)^{\frac{1}{3}-\frac{1}{3}}\\ &=\left(\dfrac{1}{a} \right)^0\\ &=1, \text{where }a\ne0 \end{aligned}$
        d.  $\begin{aligned} \dfrac{\left(\dfrac{1}{a}\right)^\frac{2}{3}a^\frac{-1}{3}}{(-a)^\frac{1}{3}\div\left(\frac{-1}{a} \right)^\frac{-1}{3}} &=\dfrac{\left(\dfrac{1}{a}\right)^\frac{2}{3} \left(\dfrac{1}{a}\right)^\frac{1}{3}}{(-a)^\frac{1}{3}\div (-a)^\frac{1}{3}}\\ &=\dfrac{\left(\dfrac{1}{a}\right)^{\frac{2}{3}+\frac{1}{3}}}{(-a)^{\frac{1}{3}-\frac{1}{3}}}\\ &=\dfrac{\dfrac{1}{a}}{1}\\ &=\dfrac{1}{a}, \text{where }a\ne0 \end{aligned}$

    5.  There is no solution provided for this question.

    6.  Simplifying, we have

        $\begin{aligned} \left(\sqrt{\dfrac{8^{n+2}}{4^{2n-3}}}\right)^\frac{-4}{13} &=\left(\left(\dfrac{8^{n+2}}{4^{2n-3}}\right)^\frac{1}{2}\right)^\frac{-4}{13}\\ &=\left(\dfrac{8^{n+2}}{4^{2n-3}}\right)^\frac{-4}{26}\\ &=\left(\dfrac{8^{n+2}}{4^{2n-3}}\right)^\frac{-2}{13}\\ &=\left(\dfrac{(2^3)^{n+2}}{(2^2)^{2n-3}}\right)^\frac{-2}{13}\\ &=\left(\dfrac{2^{3n+6}}{2^{4n-6}}\right)^\frac{-2}{13}\\ &=(2^{3n+6-(4n-6)})^\frac{-2}{13}\\ &=(2^{12-n})^\frac{-2}{13}\\ &=\left( \dfrac{1}{2^{12-n}}\right)^\frac{2}{13}\\ &=\dfrac{1}{(2^{12-n})^\frac{2}{13}} \end{aligned}$

        Substituting $n=-1$:

        $\begin{aligned}&\left(\dfrac{1}{2^{12-n}}\right)^\frac{2}{13}\\ &=\left(\dfrac{1}{2^{12-(-1)}}\right)^\frac{2}{13}\\ &=\left(\dfrac{1}{2^{13}}\right)^\frac{2}{13}\\ &=\dfrac{1}{2^{(13)(\frac{2}{13})}}\\ &=\dfrac{1}{2^2}\\ &=\dfrac{1}{4} \end{aligned}$

    7.  There is no solution provided for this question.

    8.  We note the value for each variable.

        <!-- -->

        -   $P=5000$
        -   $i=0.04$
        -   $n=\dfrac{20}{12}=\dfrac{5}{3}$

        Substitute into the given formula:

        $\begin{aligned} F&=P(1+i)^n\\ &=5000(1+0.04)^{\frac{5}{3}}\\ &=5000(1.04)^{\frac{5}{3}}\\ &\approx 5337.76 \end{aligned}$

        Therefore, Faith's investment will be worth $\$ 5337.76$.
