---
title: "Lesson 5: Comparing Exponential Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/164/assignments/1258"
course: "Exponential and Trigonometric Functions"
---

# Lesson 5: Comparing Exponential Functions

## Let's Start Thinking

As we've seen in previous lessons, exponential functions are needed to model a variety of real world phenomena.

[:material-image-outline: Figure: Pedestrians crossing at a designated walkway. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-05/ET1-05-P1/pedestrian-crossing.jpg){ .figure-link }

<small>Source: Pedestrian Crossing - Orbon Alija/E+/Getty Images</small>

[:material-image-outline: Figure: A bouncing ball with its trajectory shown. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-05/ET1-05-P1/bouncing-ball.jpg){ .figure-link }

<small>Source: Bouncing Ball - fdmsd8yea/iStock/Getting Images</small>

It turns out, however, that there is some flexibility in how we use exponential functions to describe these phenomena. In other words, a given exponential function can be written in many different but equivalent forms.

In this lesson, we explore how a given exponential function can be described using different bases.

!!! abstract "Lesson goals"

    <!-- -->

    -   Express a given exponential function using a different base.
    -   Find an exponential function with a base greater than one which describes exponential decay.

### Try This

Define two exponential functions with different bases to describe the following data set.

| $x$ | $f(x)$ |
| --- | --- |
| $0$ | $1$ |
| $1$ | $\dfrac{1}{3}$ |
| $2$ | $\dfrac{1}{9}$ |
| $3$ | $\dfrac{1}{27}$ |

## Expressing Exponential Functions Using Different Bases

### Describing Radioactive Decay

Carbon-14 is a radioactive isotope of carbon with a half-life of $5730$ years that is used to determine the age of organic materials in a process known as carbon dating.

!!! info ""

    Recall

    The half-life of a radioactive isotope is the time it takes for the amount of the radioactive isotope in a sample to halve.

Consider a sample initially containing $1$ gram of carbon-14. The following exponential function models the mass (in grams) of carbon-14 in the sample after $t$ years have elapsed:

$$
m_1(t) = \left( 0.999879\right)^t
$$

To check that this function works, we compute the mass of carbon-14 remaining after the half-life of $5730$ years has elapsed:

$$
\begin{align*}m_1(5730) &= (0.999879)^{5730} \\&\approx 0.5\end{align*}
$$

As expected, one-half of a gram of carbon-14 would remain after one half-life ($5730$ years) has elapsed.

So it appears that this function correctly describes the radioactive decay of carbon-14.

Is this the only function that accurately models the radioactive decay of carbon-14?

The answer is no.

### Uniqueness of a Model

Consider the following function.

$$
m_2(t) = \left( \frac{1}{2} \right)^{\frac{t}{5730}}
$$

For all practical purposes, that is, to a very good approximation, this function is equivalent to the first one. It accurately models the mass of carbon-14 remaining in a sample initially weighing $1$ gram after $t$ years have elapsed.

We can show that $m_1(t) = \left( 0.999879\right)^t$ and $m_2(t) = \left( \dfrac{1}{2} \right)^{\frac{t}{5730}}$ are roughly equivalent using the following fact.

!!! info ""

    Recall

    For any positive $b \in \mathbb{R}$ and $m,n \in \mathbb{R}$,

    $$
    b^{mn} = \left( b^m\right)^n
    $$

Using this result, we can rewrite $m_2(t)$ as follows.

$$
m_2(t) = \left( \left(\frac{1}{2}\right)^{\frac{1}{5730}}\right)^t
$$

Using a calculator, we can then show

$$
\begin{align*} m_2(t) &= \left( \left(\frac{1}{2}\right)^{\frac{1}{5730}}\right)^t \\&\approx (0.999879)^t \\&= m_1(t) \end{align*}
$$

We are left with our first function.

### Expressing an Exponential Function in a Different Base

How is it that $m_1(t)$ and $m_2(t)$ describe the same process but take different forms?

$m_1(t) = (0.999879)^t$

$m_2(t) = \left(\dfrac{1}{2}\right)^{\frac{t}{5730}}$

<!-- -->

-   The function $m_1(t)$ has base $0.999879$ and exponent $t$. In plain language, $m_1(t)$ says that the mass of carbon-14 in a sample changes by a factor of $0.999879$ each year.
-   On the other hand, the function $m_2(t)$ has base $\dfrac{1}{2}$ and exponent $\dfrac{t}{5730}$, so $m_2(t)$ says that the mass of carbon-14 in a sample changes by a factor of $\dfrac{1}{2}$ every $5730$ years.

Observe:

$$
(0.999879)^{5730} \approx \frac{1}{2}
$$

Since $5730$ factors of $0.999879$ are roughly equal to $\dfrac{1}{2}$, these two ways of describing the mass of carbon-14 in a sample are, for practical purposes, equivalent. In other words, the two functions describe the same process in different but equivalent ways.

A more important overarching lesson to take away from this example is the following:

!!! info ""

    An exponential function can be represented in different bases. In particular, for any non-zero $b \in \mathbb{R}$ and positive $c,d \in \mathbb{R}$ where $d = c^b$,

    $c^{bx} = d^x$

Let's look at some examples of this.

### Example 1

!!! info ""

    Consider the following functions given in the form $c^{bx}$.

    <!-- -->

    a.  $f(x)=2^{4x}$
    b.  $g(x) = \left( \dfrac{8}{27} \right)^{ \frac{x}{3} }$
    c.  $h(x)=9^{\frac{3x}{2}}$

    Express each function in the form $d^x$ for some real number $d \gt 0$.

??? success "Solution"

    For each part, we use the product rule for exponents.

    <!-- -->

    a.  For $f(x)$, we have

        $$
        \begin{align*} f(x) &= 2^{4x} \\&= \left(2^4\right)^x \\&= 16^x \end{align*}
        $$

    b.  For $g(x)$, we have

        $$
        \begin{align*} g(x)&=\left( \frac{8}{27} \right)^{ \frac{x}{3} }\\&=\left( \left(\frac{8}{27}\right)^{\frac{1}{3}} \right)^{ x } \\&= \left(\frac{2}{3} \right)^x \end{align*}
        $$

    c.  For $h(x)$, we have

        $$
        \begin{align*}h(x) &= 9^{\frac{3x}{2}} \\& = \left(9^\frac{3}{2}\right)^x \\&= \left(\left(9^\frac{1}{2}\right)^3\right)^x \\&=\left(3^3\right)^x \\&= 27^x\end{align*}
        $$

    We have expressed each function in the form $d^x$, as required.

### Check Your Understanding 1

#### Question

Let $f(x)=\left(\dfrac{1}{27}\right)^{\frac{4}{3} x}$. Rewrite $f(x)$ as an exponential function of the form $c^{x}$.

??? success "Answer"

    $f(x)=\left(\dfrac{1}{81}\right)^{x}$

    **Feedback**

    We use the product rule for exponents to rewrite the exponential function in the desired form.

    $$
    \begin{align*}f(x)&=\left(\dfrac{1}{27}\right)^{\frac{4}{3} x}\\&=\left(\left(\left(\dfrac{1}{27}\right)^{\frac{1}{3}}\right)^{4}\right)^{x}\\&=\left(\left(\dfrac{1}{3}\right)^{4}\right)^{x}\\&=\left(\dfrac{1}{81}\right)^{x}\end{align*}
    $$

### Example 2

!!! info ""

    An investment of $\$100$ is deposited into a retirement savings account. The account earns interest at a steady rate such that the account balance doubles after $15$ years. To the nearest tenth of a percent, what is the annual interest rate of this account?

??? success "Solution"

    Let $R(t)$ denote the value of the retirement savings account in dollars ($\$$) after $t$ years. We can model the balance of the account based on the statement of the question using the following exponential function.

    $$
    R(t) = 100 \cdot 2^{\frac{t}{15}}
    $$

    Observe that $R(15) = 100 \cdot 2^{\frac{15}{15}} = 100 \cdot 2 = 200$. In other words, the balance will be $\$200$ after $15$ years, as expected.

    In order to determine the annual interest rate, we need to know by what factor the balance of the account changes each year. In other words, we need to find the base, $c$, when the exponential function is rewritten in the form $a \cdot c^t$.

    We use the product rule for exponents to get $R(t)$ in this form.

    $$
    \begin{align*}R(t) &= 100 \cdot 2^{\frac{t}{15}}\\&= 100 \cdot \left(2^{\frac{1}{15}}\right)^t \\&\approx 100 \cdot (1.047)^t\end{align*}
    $$

    Therefore, the account balance changes by a factor of roughly $1.047$ each year. Another way of putting this is that the value of the account increases by $4.7\%$ each year. This is the annual interest rate.

    Observe that in both forms, the function $R(t)$ includes the multiplicative factor $a = 100$. This makes sense since the initial value of $R(t)$ must be equal to the initial $\$100$ investment and, in general, the initial value (i.e., $R$-intercept) of an exponential function is unaffected by the base.

### Check Your Understanding 2

#### Question — Version 1

A population of $500$ insects halves every $8$ days. Let $P(t)$ be the population after $t$ days. We can model the population with the following exponential function.

$$
P(t)=500(0.5)^{\frac{t}{8}}
$$

By what factor does the population change each day?

Round your answer to two decimal places.

#### Answer — Version 1

Daily rate of change $= 0.92$

#### Feedback — Version 1

In order to determine the daily rate of change for the exponential function $P(t)$, we must determine the base when it is written in the form $a \cdot c^{t}$.

$$
\begin{align*}P(t)&=500\left((0.5)^{\frac{1}{8}}\right)^{t}\\&=500(.917 \ldots)^{t}\end{align*}
$$

Therefore, the population of insects changes by a factor of $0.92$ each day.

#### Question — Version 2

A population of $2500$ insects triples every $10$ days. Let $P(t)$ be the population after $t$ days. We can model the population with the following exponential function.

$$
P(t)=2500(3)^{\frac{t}{10}}
$$

By what factor does the population change each day?

Round your answer to two decimal places.

#### Answer — Version 2

Daily rate of change $= 1.12$

#### Feedback — Version 2

In order to determine the daily rate of change for the exponential function $P(t)$, we must determine the base when it is written in the form $a \cdot c^{t}$.

$$
\begin{align*}P(t)&=2500\left((3)^{\frac{1}{10}}\right)^{t}\\&=2500(1.116 \ldots)^{t}\end{align*}
$$

Therefore, the population of insects changes by a factor of $1.12$ each day.

## Negative Exponents and Reciprocals of Bases

### Exponential Growth?

!!! info ""

    Recall

    An exponential function of the form $f(x) = c^x$ describes exponential growth if $c \gt 1$ and exponential decay if $0 \lt c \lt 1$.

Consider the exponential function $f(x) = 2^{-x}$. The base of this exponential function is greater than $1$.

Does this mean the function $f(x) = 2^{-x}$ describes exponential growth?

### Exponential Decay via a Reflection in the $y$-Axis

!!! info ""

    Recall

    The transformation where the input of a function is negated, $f(x) \rightarrow f(-x)$, represents a reflection in the $y$-axis.

This means that the curve $y = 2^{-x}$ is the same as the curve $y = 2^{x}$ reflected in the $y$-axis.

![The curve y equals 2 to the exponent negative x is compared y equals 2 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/8c212cbc-exp-decay.svg)

As such, the curve $y = 2^{-x}$ clearly describes exponential decay rather than exponential growth.

How do we reconcile this with the fact that the base is greater than one?

### Exponential Decay in Disguise

!!! info ""

    Recall

    For any non-zero $b, n \in \mathbb{R}$

    $$
    b^{-n} = \frac{1}{b^n}
    $$

From this relation, it follows that

$$
\begin{align*}f(x) &= 2^{-x} \\&= \frac{1}{2^x}\\&= \left(\frac{1}{2}\right)^x\end{align*}
$$

This result applies in general, specifically, we have the following:

!!! info ""

    For any non-zero $c \in \mathbb{R}$,

    $$
    f(x) = c^{-x} = \left(\frac{1}{c}\right)^x
    $$

This is important to keep in mind because it means that an exponential function whose exponent includes a minus sign, describes exponential decay when $c \gt 1$ and exponential growth when $0 \lt c \lt 1$.

That is opposite of what we're used to when dealing with the basic form of an exponential function.

### Try This Revisited

!!! info ""

    Define two exponential functions with different bases to describe the following data set.

    | $x$ | $f(x)$ |
    | --- | --- |
    | $0$ | $1$ |
    | $1$ | $\dfrac{1}{3}$ |
    | $2$ | $\dfrac{1}{9}$ |
    | $3$ | $\dfrac{1}{27}$ |

??? success "Solution"

    From the table of values, we see that each time the value of $x$ increases by $1$, the value of $f(x)$ is multiplied by a factor of $\dfrac{1}{3}$. Combining this with the observation that the function has an initial value of $1$, we deduce that the data can be described by the following exponential function

    $$
    f(x) = \left(\frac{1}{3}\right)^x
    $$

    Observe that we can convert this to base $3$ by using the fact that $\dfrac{1}{3} = 3^{-1}$.

    $$
    \begin{align*} f(x)& = \left(\frac{1}{3} \right)^{x} \\&= \left(3^{-1} \right)^{x} \\&= 3^{-x} \end{align*}
    $$

    Therefore, the data set can be described using base $\dfrac{1}{3}$ by $f(x) = \left(\dfrac{1}{3}\right)^x$ or, equivalently, using base $3$ by $f(x) = 3^{-x}$.

    Note, the observation that an exponential function with a base of $\dfrac{1}{3}$ could be converted to an exponential function with a base of $3$, by changing the sign of the exponent, can be generalized to give the following important fact.

    !!! info ""

        The base of an exponential function can be swapped with its reciprocal by changing the sign of the exponent.

### Check Your Understanding 3

#### Question

Let $f(x)=\left(\dfrac{101}{113}\right)^{x}$. Express $f(x)$ in the form $c^{-x}$.

??? success "Answer"

    $f(x)=\left(\dfrac{113}{101}\right)^{-x}$

    **Feedback**

    To get $f(x)$ in the desired form, we take the reciprocal of the base to introduce a negative sign in the exponent.

    $$
    \begin{align*}f(x)&=\left(\frac{101}{113}\right)^{x}\\&=\left(\left(\frac{1}{\frac{101}{113}}\right)^{-1}\right)^{x}\\&=\left(\frac{113}{101}\right)^{-x}\end{align*}
    $$

### Example 3

!!! info ""

    The function $f(x) = \left(\dfrac{2}{3}\right)^{2x}$ describes exponential decay. Write this function in the form $c^{-x}$.

??? success "Solution"

    To begin, let's remove the factor of $2$ from the exponent.

    $$
    \begin{align*} f(x)& =\left(\dfrac{2}{3}\right)^{2x} \\&= \left(\left(\dfrac{2}{3}\right)^2\right)^{x}\\& = \left(\dfrac{4}{9}\right)^{x}\end{align*}
    $$

    Next, we can swap the base with its reciprocal to introduce a negative sign in the exponent.

    $$
    \begin{align*} f(x) &= \left(\dfrac{4}{9}\right)^{x} \\&= \left(\left(\dfrac{9}{4}\right)^{-1}\right)^{x} \\&= \left(\frac{9}{4}\right)^{-x}\end{align*}
    $$

    Therefore, in the desired form the function is given by $f(x) = \left(\dfrac{9}{4}\right)^{-x}$ .

### Check Your Understanding 4

#### Question

Let $f(x)=\left(\dfrac{1}{3}\right)^{2 x}$. Express $f(x)$ in the form $c^{-x}$.

??? success "Answer"

    $f(x)=(9)^{-x}$

    **Feedback**

    We begin by writing $f(x)$ in the form $c^{x}$.

    $$
    \begin{align*}f(x)&=\left(\frac{1}{3}\right)^{2 x}\\&=\left(\left(\frac{1}{3}\right)^{2}\right)^{x}\\&=\left(\frac{1}{9}\right)^{x}\end{align*}
    $$

    Finally, we take the reciprocal of the base to introduce a negative sign in the exponent.

    $$
    \begin{align*}f(x)&=\left((9)^{-1}\right)^{x}\\&=(9)^{-x}\end{align*}
    $$

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   An exponential function can be represented using different bases. In particular, for any non-zero $b \in \mathbb{R}$ and positive $c,d \in \mathbb{R}$ where $d = c^b$,

        $$
        c^{bx} = d^x
        $$

    -   The base of an exponential function can be swapped with its reciprocal by changing the sign of the exponent. That is, for any non-zero $c \in \mathbb{R}$,

        $$
        f(x) = \left(\frac{1}{c}\right)^x = c^{-x}
        $$

        This means that any exponential function whose exponent includes a minus sign, describes:

        <!-- -->

        -   exponential growth when the base is between $0$ and $1$, and
        -   exponential decay when the base is greater than $1$.

### Take It With You

A cup of coffee whose temperature is initially $60^{\circ}$C is left outdoors on a day when the outside temperature is $0^{\circ}$C. The temperature halves every $10$ minutes. Find a function which describes the temperature of the coffee, in degrees Celsius, as a function of time.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Expressing Exponential Functions Using Different Bases.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Expressing Exponential Functions Using Different Bases.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Negative Exponents and Reciprocals of Bases.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Negative Exponents and Reciprocals of Bases.

## Exercises

1.  Simplify each of the following expressions so that the variables $a$ and $b$ appear only once and with positive exponents.

    <!-- -->

    a.  $\left( \dfrac{ab}{2}\right)^3 \left(\dfrac{5}{4}\right)^{-2}$
    b.  $\left(\dfrac{3a^2}{2b}\right)^{-4}$
    c.  $\left(\dfrac{2ab^{-2}}{a^{-3}b}\right)^{-2}$

2.  Express the function $f(x) = -5 \cdot 3^{2x+1}$ in the form $a \cdot d^x$.

3.  Express each of the following functions in the form $a \cdot d^x$.

    <!-- -->

    a.  $f(x) = 2^{4x}$
    b.  $g(x) = 3 \cdot 2^{2x-1}$
    c.  $h(x) = 2 \cdot \left( \dfrac{1}{2}\right)^{3x+1}$

4.  Express the function $f(x) = 8 \cdot \left(\dfrac{2}{3}\right)^{2x-2}$ in the form $a \cdot d^{-x}$.

5.  Express each of the following functions in the form $a \cdot d^{-x}$.

    <!-- -->

    a.  $f(x) = \left(\dfrac{1}{3}\right)^{2x}$
    b.  $g(x) = \left(\dfrac{9}{25}\right)^{\frac{x}{2}}$
    c.  $h(x) = 4 \cdot \left(\dfrac{1}{8}\right)^{\frac{x+2}{3}}$

6.  Sodium-24 is used to diagnose circulatory irregularities. The half-life of sodium-24 is $14.9$ hours. The amount, $A$, of a $40$ mg sample remaining after $t$ hours is given by $A(t) = 40 \cdot \left(\dfrac{1}{2}\right)^{\frac{t}{14.9}}$. By what factor does the amount of sodium-24 present change each hour? Round your answer to three significant digits.

7.  The number of bacteria in a culture is doubling every $7$ hours. The number of bacteria, $N$, for an initial population size of $100~000$ after $t$ hours is given by $N(t) = 100~000 \cdot (2)^{\frac{t}{7}}$. By what factor does the population change each hour? Round your answer to three significant digits.

??? success "Answers"

    1.  <!-- -->

        a.  $\dfrac{2a^3b^3}{25}$
        b.  $\dfrac{16b^4}{81a^8}$
        c.  $\dfrac{b^6}{4a^{8}}$

    2.  $f(x) = -15 \cdot 9^x$

    3.  <!-- -->

        a.  $f(x) = 16^{x}$
        b.  $g(x) = \dfrac{3}{2} \cdot 4^{x}$
        c.  $h(x) = \left( \dfrac{1}{8}\right)^{x}$

    4.  $f(x) = 18 \cdot\left(\dfrac{9}{4}\right)^{-x}$

    5.  <!-- -->

        a.  $f(x) = 9^{-x}$
        b.  $g(x) = \left(\dfrac{5}{3}\right)^{-x}$
        c.  $h(x) = 2^{-x}$

    6.  $0.955$

    7.  $1.10$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  Observe that the exponential term can be rewritten as follows:

        $$
        3^{2x+1} = 3^{2x} \cdot 3^1 = 3 \cdot \left(3^2\right)^x = 3 \cdot 9^x
        $$

        Making this substitution in $f(x)$, we find

        $$
        f(x) = -5 (3 \cdot 9^x) = -15 \cdot 9^x
        $$

    3.  There is no solution provided for this question.

    4.  Observe that the exponential term can be rewritten as follows:

        $$
        \left(\frac{2}{3}\right)^{2x-2} = \left(\frac{4}{9}\right)^{x-1} = \left(\frac{9}{4}\right)^{-x+1} = \frac{9}{4}\cdot\left(\frac{9}{4}\right)^{-x}
        $$

        Making this substitution in $f(x)$, we find

        $$
        f(x) = 8 \left( \frac{9}{4}\cdot\left(\frac{9}{4}\right)^{-x}\right)= 18 \cdot\left(\frac{9}{4}\right)^{-x}
        $$

    5.  There is no solution provided for this question.

    6.  Observe that the exponential term can be rewritten in the following approximate form.

        $$
        \left(\frac{1}{2}\right)^{\frac{t}{14.9}} = \left( \left(\frac{1}{2}\right)^{\frac{1}{14.9}} \right)^t \simeq (0.9545)^t
        $$

        In this form, the base of the exponential tells us by what factor the amount of sodium-24 present changes each hour. Therefore, the amount of sodium-24 present changes by a factor of roughly $0.955$ each hour.

    7.  There is no solution provided for this question.
