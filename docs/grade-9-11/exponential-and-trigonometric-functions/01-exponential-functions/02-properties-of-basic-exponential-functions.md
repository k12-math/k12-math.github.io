---
title: "Lesson 2: Properties of Basic Exponential Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/164/assignments/1255"
course: "Exponential and Trigonometric Functions"
---

# Lesson 2: Properties of Basic Exponential Functions

## Let's Start Thinking

The population of an insect colony and the balance of your savings account have something in common: Both are examples of a wide variety of real-world phenomena described by exponential functions.

[:material-image-outline: Figure: A colony of bees on a honeycomb. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-02/ET1-02-P1/bees.jpg){ .figure-link }

<small>Source: Bees - knape/E+/Getty Images</small>

[:material-image-outline: Figure: Stacks of coins progressively getting taller, followed by a jar full of coins. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-02/ET1-02-P1/coins.jpg){ .figure-link }

<small>Source: Coins - marchmeena29/iStock/Getty Images</small>

Since exponential functions are so common in nature, it makes sense that we take some time to determine their basic properties.

In this lesson, we will determine the domain, the range, and other fundamental features of basic exponential functions.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine if an exponential function of the form $f(x) = a \cdot c^x$ can be evaluated when $x$ is

        <!-- -->

        -   a negative integer, or
        -   a rational number.

    -   Determine the range of an exponential function of the form $f(x) = a \cdot c^x$ with $a \gt 0$.

    -   Locate any intercepts and asymptotes of an exponential function of the form $f(x) = a \cdot c^x$ with $a \gt 0$.

### Try This

The population of a colony of fruit flies doubles every day. For an initial population of $800$ fruit flies, what will the population be after $30$ hours?

## The Domain of an Exponential Function

### Looking Forward With an Exponential Function

Suppose a population of endangered animals was protected three years ago. Since then, it has been recovering well; the population has been doubling each year. If the current population is equal to $400$, then the population, $P$, as a function of time, $t$, is given by the exponential function

$$
P(t) = 400 \cdot \left(2\right)^t
$$

where $t$ is measured in years and $t=0$ corresponds to the current year.

We can use this function to determine the population in future years.

For example, with $t=2$ we find

$$
\begin{align*}P(2) &= 400 \cdot (2)^2 \\&= 1600\end{align*}
$$

This means, two years from now, we expect the population to be $1600$.

Similarly, with $t = 5$ we find

$$
\begin{align*}P(5) &= 400 \cdot (2)^5 \\&= 12\ 800\end{align*}
$$

Thus, we expect the population to be $12\ 800$ after five years.

### Looking Backward With an Exponential Function

We could use our model to project populations even farther into the future if we wished, but can we use our model to look backward in time — for example, to determine the population three years ago when the species was made protected?

To compute the population three years in the past, let's try substituting $t= -3$ into our exponential function.

$$
P(t) = 400 \cdot \left(2\right)^t
$$

This would give us a term with a negative integer exponent (since $t= -3$), but recall the following useful identity for evaluating negative integer exponents.

!!! info ""

    Recall

    For any non-zero $b \in \mathbb{R}$ and $n \in \mathbb{Z}$,

    $$
    b^{-n} = \frac{1}{b^n}
    $$

Using this identity, we find

$$
\begin{align*}P(-3) &= 400 \cdot (2)^{-3} \\&= 400 \cdot \left(\frac{1}{2^3}\right) \\&= 400 \cdot \left(\frac{1}{8}\right) \\&= 50\end{align*}
$$

Therefore, the population three years ago was $50$.

### Making Sense of Negative Exponents

With a negative integer input we are able to evaluate an exponential function. However, we should stop and ask if substituting a negative value into an exponential function is a sensible thing to do.

We know that the population doubles each year that we move forward. Assuming that this was true in the past, then this means that the population three years ago doubled three times to give the current population.

$$
P(0) = 2^3 \cdot P(-3)
$$

Rearranging this equation, we have

$$
\begin{align*} P(-3) &=\frac{1}{2^{3}} P(0) \\ &=2^{-3} P(0) \end{align*}
$$

In this argument, the negative integer exponents appears naturally as a way of capturing the fact that the rate moving backward in time is just the reciprocal of the rate moving forward in time. In other words, exponential functions still make sense with negative integer inputs.

This tells us the following:

!!! info ""

    The domain of an exponential function includes all integers.

### Check Your Understanding 1

#### Question

A video on a popular media sharing website has been viewed $1\ 093\ 750$ times. The number of views has been growing by a factor of $5$ each day. How many views did the video have $5$ days ago?

??? success "Answer"

    Number of views $5$ days ago: $350$.

    **Feedback**

    Let $V(t)$ denote the number of views as a function of time, $t$, measured in days. Let $t=0$ refer to the present\
    day. Our goal is to compute $V(-5)$ .\
    The function $V(t)$ is an exponential function with initial size equal to $1\ 093\ 750$ and base $5$.

    $$
    \begin{align*} V(t)=1~093~750 \cdot(5)^{t} \end{align*}
    $$

    It follows that

    $$
    \begin{align*} V(-5)&=1~093~750 \cdot(5)^{-5}\\ &=1~093~750 \cdot\left(\frac{1}{5^{5}}\right)\\ &=350 \end{align*}
    $$

    Therefore, $5$ days ago the video had been viewed only $350$ times.

    !!! info ""

        Did You Know?

        The term “going viral” is often used to describe an Internet post that has grown very popular very quickly. This is actually an accurate mathematical analogy to the exponential growth that can be exhibited by a population of viruses given the right conditions.

### Projecting Growth in Exponential Function Between Intervals

We now know that the domain of our exponential functions include all integers. But there is no need to stop there. Consider the following scenario.

Suppose a savvy investor purchases a small company that is initially valued at $\$ 10~000$. The value of the company is expected to increase by $50 \%$ each year.

<!-- -->

-   This means that after $1$ year, the company's value would be $\$10~000 + (50\%\text{ of }\$10~000) = \$10~000 + \$5000 = \$15~000$.
-   Similarly, after $2$ years, the company's value increases to $\$15~000 + (50\%\text{ of }\$15~000) = \$22~500$.

Notice that each $50\%$ increase is equivalent to multiplying by $1.5$. This allows us to quickly generate the values shown in the table.

| Years Elapsed | Value of Company ($\$$) |
| --- | --- |
| $0$ | $10\ 000 \cdot \left(1.5\right)^0 = 10\ 000$ |
| $1$ | $10\ 000 \cdot \left(1.5\right)^1 = 15\ 000$ |
| $2$ | $10\ 000 \cdot \left(1.5\right)^2 = 22\ 500$ |
| $3$ | $10\ 000 \cdot \left(1.5\right)^3 = 33\ 750$ |
| $4$ | $10\ 000 \cdot \left(1.5\right)^4 = 50\ 625$ |

If we let $V(t)$ denote the value of the company (measured in dollars) after $t$ years have elapsed, then using this table, we can argue that $V(t)$ is given by an exponential function. In particular,

$V(t) = 10\ 000 \cdot \left(1.5\right)^t$

Now what happens if the investor decides to sell the company after just six months? What would the value of the company be? What would be a sensible amount to sell the company for?

One idea is that they sell it for the original value plus half of the additional $\$5000$ that would accumulate over a full year. This would mean that the company was worth $\$12~500$ after six months.

$$
\$10~000 + 0.5\left(\$5000\right) = \$12~500
$$

Can you see what is wrong with this idea?

### Extending the Domain of an Exponential Function

Selling the company for $\$12\ 500$ after six months would imply that the company's value is increasing at a rate of $\$2500$ every six months. This does not make sense because $V(t)$ is not a linear function.

Let's draw a graph of the table we generated to see how this function behaves.

![The graph of V(t)= 10 000 times the quantity 1.5 to the exponent t.](../../../assets/cemc/exponential-and-trigonometric-functions/5d2ac553-non-int-exp-graph-1.svg)

It looks like we can connect the values of $V(t)$ with a smooth curve and doing so, it looks like we should be able to assign a value to $V(t)$ for any non-integer value of time.

![](../../../assets/cemc/exponential-and-trigonometric-functions/dff45250-non-int-exp-graph-2.svg)

We are specifically concerned with the value of $V(t)$ after half of a year, or equivalently when $t=\dfrac{1}{2}$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/bd3a5b2c-non-int-exp-graph-3.svg)

Based on the argument discussed, we know that this value should be less than $\$12\ 500$; however, using the graph we cannot determine this value precisely.

### Non-Integer Exponents

Can we instead just evaluate our function $V(t)$ at the rational value of $\dfrac{1}{2}$? Let's try it. We get

$$
V\left(\frac{1}{2}\right) = 10\ 000 \cdot (1.5)^{\frac{1}{2}}
$$

We get a rational exponent. A rational exponent can be evaluated using the following identity and a calculator as needed.

!!! info ""

    Recall

    For any non-zero $b \in \mathbb{R}$, $m \in \mathbb{Z}$, and $n \in \mathbb{N}$

    $$
    b^{\frac{m}{n}} = {\left(\sqrt[n]b\right)^m}
    $$

For this problem, we use a calculator to show

$$
\begin{align*} V\left(\frac{1}{2}\right) &= 10\ 000 \cdot (1.5)^{\frac{1}{2}} \\ & \approx 12\ 247.45 \end{align*}
$$

Therefore, rounded off to the near cent, the company would be worth $\$ 12\ 247.45$ after six months.

### Domain of an Exponential Function

We infer from this problem that the domain of an exponential function includes all rational numbers.

We will not argue why in this lesson, but the domain can be further extended to include all irrational numbers as well.

This means the following:

!!! info ""

    The domain of an exponential function includes all real numbers.

### Try This Revisited

!!! info ""

    The population of a colony of fruit flies doubles every day. For an initial population of $800$ fruit flies, what will the population be after $30$ hours?

??? success "Solution"

    Let $t$ denote time measured in days and $P(t)$ denote the population of fruit flies after a time $t$ has elapsed.

    From the question, we can infer that $P(t)$ is given by the following exponential function.

    $$
    P(t) = 800 \cdot(2)^t
    $$

    At what time should we evaluate this function?

    It is tempting to plug in $t=30$ but we must keep in mind that $t$ is measured in days. Instead, we must first convert $30$ hours into days.

    **Step 1: Convert input to correct units**

    We can convert a time measured in hours to a time measured in days by multiplying the time measured in hours by $1$ day and dividing by $24$ hours. Since $1$ day is equal to $24$ hours, these two operations combined are equivalent to multiplying by one but serve to replace units of hours with units of days.

    $$
    30 \text{ hrs} = 30 \,\cancel{\text{hrs}} \cdot \frac{1 \text{ day}}{24 \,\cancel{\text{hrs}}} = \frac{30}{24} \text{ days} = \frac{5}{4} \text{ days}
    $$

    Thus, $30$ hours is equal to $\dfrac{5}{4}$ of a day.

    **Step 2: Evaluate function with input in correct units**

    From the first step, we now know that we should substitute $t = \dfrac{5}{4}$ into our function.

    Using a calculator, we find

    $$
    P\left(\frac{5}{4}\right) = 800 \cdot (2)^{\frac{5}{4}} \approx 1902.7
    $$

    Therefore, the population of the fruit fly colony will be roughly $1903$ after $30$ hours.

    Note, we round our answer off to the nearest whole number since we cannot have a non-integer number of flies.

### Check Your Understanding 2

#### Question

A particular radioactive substance has a half-life of $1$ hour. Given a $36$ mg sample of this substance, what mass of the radioactive component will remain after $70$ minutes have elapsed?

??? success "Answer"

    Mass remaining after $70$ minutes: $16$ mg.

    **Feedback**

    Let $m(t)$ be the mass (measured in mg) of radioactive substance remaining at time $t$ (measured in hours). From\
    the question, we can infer that $m(t)$ will be given by the following function.

    $$
    \begin{align*} m(t)=36 \cdot\left(\frac{1}{2}\right)^{t} \end{align*}
    $$

    Our goal is to determine $m(t)$ when $t$ is equal to $70$ minutes. However, since $t$ is measured in hours in our\
    expression for $m(t)$, we must convert this time in minutes to a time in hours. We do this by multiplying by the\
    fraction $\dfrac{1 \text{ hr}}{60 \text{ min}}$ which is equal to one since $1$ hour is equal to $60$ minutes.

    $$
    \begin{align*} 70 \text{ min} =70 \cancel{\text{ min}} \cdot \frac{1 \text{ hr}}{60 \cancel{\text{ min}} }=\frac{7}{6} \text{ hrs} \end{align*}
    $$

    Substituting this into $m(t)$, we find

    $$
    \begin{align*} m\left(\frac{7}{6}\right) &=36 \cdot\left(\frac{1}{2}\right)^{\frac{7}{6}}\\&=16.036 \ldots \end{align*}
    $$

    Therefore, there will be approximately $16$ mg of radioative rubstance remaining after $70$ minutes.

## Range and Other Properties of Exponential Functions

We now know that the domain of an exponential function includes all real numbers. Let's now determine the range of an exponential function of the form $f(x) = a \cdot c^x$. Along the way, we will also discover some additional important properties of exponential functions.

As a first step, let's look at the graphs of a handful of exponential functions. To help out with the graphing process, we will use a computer to evaluate our functions at many points so as to generate a smooth curve.

### Explore This 1

#### Description

Each graph depicts a portion of the curve $y=a \cdot c^{x}$.

What do you notice about the $x$- and $y$-intercepts of the graph?

$a=1$, $c=\dfrac{1}{3}$, so $y=\left(\dfrac{1}{3}\right)^x$

![The y-intercept is at 1. There appears to be no x-intercept.](../../../assets/cemc/exponential-and-trigonometric-functions/f0fc11f0-ET1-02-XT1-1.png)

$a=4$, $c=\dfrac{1}{3}$, so $y=4 \cdot \left(\dfrac{1}{3}\right)^x$

![The y-intercept is at 4. There appears to be no x-intercept.](../../../assets/cemc/exponential-and-trigonometric-functions/14a674ae-ET1-02-XT1-2.png)

$a=2$, $c=2$, so $y=2 \cdot 2^x$

![The y-intercept is at 2. There appears to be no x-intercept.](../../../assets/cemc/exponential-and-trigonometric-functions/a8993f39-ET1-02-XT1-3.png)

$a=4$, $c=3$, so $y=4 \cdot 3^x$

![The y-intercept is at 4. There appears to be no x-intercept.](../../../assets/cemc/exponential-and-trigonometric-functions/c2255887-ET1-02-XT1-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Explore Graphs of Exponential Functions](https://ggbm.at/ubugjpu4)

### Explore This 1 Summary

In this activity, you may have noticed the following about the intercepts of an exponential function of the form $f(x) = a \cdot c^x$ with $a \gt 0$.

<!-- -->

-   The graph of $y=f(x)$ has one $y$-intercept at $y = a$; this is true for both exponential growth ($c \gt 1$) and exponential decay ($0 \lt c \lt 1$). For example, the curves $y=3 \cdot 2^x$ and $y=3 \cdot \left( \dfrac{1}{2} \right)^x$ both have one $y$-intercept at $y=3$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/7797b53a-xt1-summary-2.svg)

-   The $y$-intercept of $y=f(x)$ does not depend on the base, $c$. For example, the exponential functions $y=2 \cdot 3^x$ and $y=2 \cdot 5^x$ have different bases but the same $y$-intercept at $y=2$.

    ![](../../../assets/cemc/exponential-and-trigonometric-functions/170e6cd6-xt1-summary-3.svg)

-   The graph of $y=f(x)$ does not appear to have any $x$-intercepts for any values of $a$ and $c$.

    ![Exponential functions approach the x-axis but do not appear to reach it. These functions are one-third to the x, one-half to the x, 3 to the x, 2 to the x.](../../../assets/cemc/exponential-and-trigonometric-functions/586956cc-xt1-summary-4.svg)

Let's look at these observations in a bit more detail.

### $y$-Intercepts

The $y$-intercepts of a curve $y=f(x)$ occur when $x=0$. That is, we can locate the $y$-intercepts of a curve $y=f(x)$ by evaluating the function $y=f(x)$ when $x=0$.

For an exponential function of the form $f(x) = a \cdot c^x$, this gives

$$
\begin{align*} y &=f(0) \\ &=a \cdot c^{0} \\ &=a \cdot 1 \\ &=a \end{align*}
$$

Here, we have used $c^0 = 1$ for any $c \neq 0$.

!!! info ""

    The graph of an exponential function of the form $f(x) = a \cdot c^x$ has one $y$-intercept at $y = a$.

    ![On the function y equals a times the quantity c to the exponent x, the y-intercept is at the point (0, a).](../../../assets/cemc/exponential-and-trigonometric-functions/4769a23a-y-int-2.svg)

### ​​‌$y$-Intercept is Independent of Base

![The graphs of y equals a times 2 to the exponent x and y equals a times 3 to the exponent x both have y-intercepts at (0, a).](../../../assets/cemc/exponential-and-trigonometric-functions/6b8a893d-y-int-3.svg)

Notice that we have confirmed our previous observation:

!!! info ""

    The value of the $y$-intercept of an exponential function does not depend on the base, $c$.​​​​

### Existence of ‌$x$-Intercepts

The $x$-intercepts of a curve $y=f(x)$, if any exist, occur when $f(x) = 0$.

For an exponential function of the form $f(x) = a \cdot c^x$, this gives

$$
a \cdot c^x = 0
$$

If $a$ were $0$, then we would not have an exponential function. Rather, we would have the constant function $f(x) = 0$. Therefore, we can assume that $a \ne 0$. Dividing both sides by $a$, this gives

$c^x = 0$

Is it possible for $c^x$ to be equal to $0$ for any value of $x$, keeping in mind that $c$ is strictly greater than $0$? That is, does this equation have any solutions given that $c \gt 0$?

### Searching for $x$-Intercepts

Let's consider a special case of this equation. Specifically, consider the case when $c = 2$. So, consider the equation

$$
2^x =0
$$

The graph of $y = 2^x$ tells us that if $2^x$ is ever equal to zero, then $x$ must be negative.

![](../../../assets/cemc/exponential-and-trigonometric-functions/a4df1ebc-x-int.svg)

### $x$-Intercepts

Let's look at a table of values and see if we notice any patterns.

| $x$ | $2^x$ | Observation |
| --- | --- | --- |
| $-5$ | $2^{-5} = \left( \dfrac{1}{2} \right)^5 = \dfrac{1}{32}$ | This is small but obviously not $0$. |
| $-10$ | $2^{-10} = \left( \dfrac{1}{2} \right)^{10} = \dfrac{1}{1024}$ | Very small, but still not $0$. |
| $-20$ | $2^{-20} = \left( \dfrac{1}{2} \right)^{20} = \dfrac{1}{1~048~576}$ | Even smaller value, but still not $0$. |
| $-40$ | $2^{-40} = \left( \dfrac{1}{2} \right)^{40} = \dfrac{1}{1~099~511~627~776}$ | Even smaller value, but still not $0$. |

Clearly, $2^x$ for negative values of $x$ gets very small very quickly. But will it ever be $0$? The answer is no.

The reason is that for negative values of $x$, the function $f(x) = 2^x$ becomes a product of factors of one-half. You can make very small numbers by multiplying factors of one-half together but you can never make zero.

A more rigorous and generalized version of this argument leads us to conclude that

$$
c^x = 0
$$

has no solutions for $c \neq 0$.

!!! info ""

    The graph of an exponential function of the form $f(x) = a \cdot c^x$ has no $x$-intercepts.

### Horizontal Asymptote

!!! info ""

    Recall

    A line is called an asymptote of a function if the graph $y=f(x)$ of a function continually gets closer to, but does not touch, that line.

Observe that the graph of an exponential function approaches, but is never equal to $y = 0$.

![Graph of y equals a times c to the power of x, for c greater than 1, with a horizontal asymptote at y equals 0 and a y-intercept at (0, a).](../../../assets/cemc/exponential-and-trigonometric-functions/fe7af165-horiz-asympt-1.svg)

![Graph of y equals a times c to the power of x, for 0 less than c less than 1, with a horizontal asymptote at y equals 0 and a y-intercept at (0, a).](../../../assets/cemc/exponential-and-trigonometric-functions/ad46cd38-horiz-asympt-2.svg)

We would say the following:

!!! info ""

    The graph of an exponential function of the form $f(x) = a \cdot c^x$ has a horizontal asymptote at $y = 0$.

### Range of a Basic Exponential Function

Consider again the exponential function $f(x) = 2^x$ and note the following:

<!-- -->

-   First, if we input larger and larger positive values of $x$ into this function, its value grows without bound.

    $f(x) = 2^x$

    ![Domain values 10, 5, and 0 map to range values 1024, 32, and 1, respectively.](../../../assets/cemc/exponential-and-trigonometric-functions/c1efb0e2-domain-range-1.svg)

-   Second, the graph of $y=f(x)$ has an asymptote at $y = 0$. More precisely, the value of $f(x) = 2^x$ can be as small as we like while remaining positive but can never be equal to zero.

    $f(x) = 2^x$

    ![Domain values negative 5 and negative 10 map to range values 1 over 32 and 1 over 1024, respectively.](../../../assets/cemc/exponential-and-trigonometric-functions/8b9f6c99-domain-range-2.svg)

Therefore, putting these two facts together, we can deduce that the range of $f(x) = 2^x$ is all positive real numbers.

This argument can be generalized to exponential functions of the form $f(x) = a \cdot c^x$, with $c \gt 1$. The two facts do not change if we generalize our function.

And for the case of $c$ between $0$ and $1$, we would need to reword these points slightly, but ultimately, the conclusion would remain the same.

!!! info ""

    The range of an exponential function of the form $f(x) = a \cdot c^x$ with $a, c \gt 0$ and $c \neq 1$ is all positive real numbers.

### Check Your Understanding 3

#### Question

Identify the graph $y=f(x)$ of the exponential function $f(x)=6 \cdot 5^{x}$.

**Graph A**

![This function has an x-intercept at y=5. As x increases, y decreases.](../../../assets/cemc/exponential-and-trigonometric-functions/9a63d220-ET1-02-CYU3-1.png)

**Graph B**

![This function has an x-intercept at y=5. As x increases, y increases.](../../../assets/cemc/exponential-and-trigonometric-functions/28f05455-ET1-02-CYU3-2.png)

**Graph C**

![This function has an x-intercept at y=6. As x increases, y decreases.](../../../assets/cemc/exponential-and-trigonometric-functions/646d63c7-ET1-02-CYU3-3.png)

**Graph D**

![This function has an x-intercept at y=6. As x increases, y increases.](../../../assets/cemc/exponential-and-trigonometric-functions/c23bc473-ET1-02-CYU3-4.png)

??? success "Answer"

    Graph D

    **Feedback**

    We first determine the $y$-intercept of the function. We can do this by reading off the coefficient multiplying the\
    exponential part of the function or computing it directly.

    $$
    \begin{align*} f(0)=6 \cdot(5)^{0}=6 \end{align*}
    $$

    This lets us eliminate options A and B.

    Next, we note that the function is increasing because the base is greater than one.

    This leaves option D as the only option.

    Indeed, if we use a computer to plot $y=6 \cdot 5^{x}$, we see that it is a match.

    ![This function has an x-intercept at y=6. As x increases, y increases.](../../../assets/cemc/exponential-and-trigonometric-functions/c23bc473-ET1-02-CYU3-4.png)

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The domain of an exponential function of the form $f(x) = a \cdot c^x$ with $c \gt 0$ and $c \neq 1$ includes all **real numbers**.

    -   The range of an exponential function of the form $f(x) = a \cdot c^x$ with $a, c \gt 0$ and $c \neq 1$ includes all **positive real numbers**.

    -   The graph $y = f(x)$ of an exponential function of the form $f(x) = a \cdot c^x$ has

        <!-- -->

        -   one $y$-intercept at $y = a$,
        -   no $x$-intercepts, and
        -   a horizontal asymptote at $y = 0$.

        ![Note that the y-intercept is at the point (0, a).](../../../assets/cemc/exponential-and-trigonometric-functions/fe7af165-horiz-asympt-1.svg)

### Take It With You

The graph of $y = 2^x$ passes through the $(x,y)$ coordinates $(0,1$), $(1,2)$, and $(2,4)$. The graph of the line $y=x+1$ passes through the first two of these points but not the third.

<!-- -->

a.  Find a quadratic function whose graph passes through all three of these points.
b.  The graph of $y=2^x$ also passes through the point $(3,8)$. Can you find a quadratic function whose graph passes through this point as well as the three points given above?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* The Domain of an Exponential Function.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* The Domain of an Exponential Function.

## Explore This 1

### Explore This 1

#### This review item is taken from* Range and Other Properties of Exponential Functions.

<div class="applet" style="aspect-ratio: 802 / 455"><iframe src="https://www.geogebra.org/material/iframe/id/ubugjpu4/width/802/height/455/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/ubugjpu4)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/ubugjpu4](https://ggbm.at/ubugjpu4)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Range and Other Properties of Exponential Functions.

## Exercises

1.  The graphs of exponential functions of the form $f(x) = c^x$ with $c \gt 0$ are shown. For each graph, determine the value of the base, $c$.

    <!-- -->

    a.  ![An exponential curve passing through (0, 1) and (1, 5) and increasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/fa4cdcc7-Q1-1.svg)
    b.  ![An exponential curve passing through (negative 1, 2) and (0, 1) decreasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/1888e39e-Q1-2.svg)
    c.  ![An exponential curve passing through (0, 1) and (1, 3) and increasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/895047fa-Q1-3.svg)
    d.  ![An exponential curve passing through (negative 1, 3) and (0, 1) decreasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/f1b8d86d-Q1-4.svg)

2.  The graphs of exponential functions of the form $f(x) = a\cdot c^x$ with $a,c\gt 0$ are shown. For each graph, determine the values of $a$ and $c$.

    <!-- -->

    a.  ![An exponential function passing through (0, 3) and (1, 6) and increasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/5e2826ac-Q2-1.svg)
    b.  ![An exponential function passing through (0, 2) and (1, 6) and increasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/778badcf-Q2-2.svg)
    c.  ![An exponential function passing through (0, 5) and (1, 2.5) and decreasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/6cfc4777-Q2-3.svg)
    d.  ![An exponential function passing through (negative 1, 6) and (0, 2) and decreasing as x gets larger.](../../../assets/cemc/exponential-and-trigonometric-functions/5ba8fe7f-Q2-4.svg)

3.  The half-life of Carbon-14 is $5730$ years. Given a certain amount of Carbon-14, how long would it take for only $\dfrac{1}{16}$ of that amount to remain as Carbon-14?

4.  The half-life of Sodium-24 is $15$ hours. A sample initially contains $400$ g of Sodium-24. To the nearest gram, what mass of Sodium-24 remains after $50$ hours?

5.  A company determines that the value, $V$, of a computer is depreciating at a rate of $5 \%$ per month. More specifically, the value of the computer in dollars can be calculated using the formula $V(m) = 2000 \cdot (0.95)^m$ where $m$ is the number of months since the purchase of the computer.

    <!-- -->

    a.  What was the purchase price of the computer?
    b.  What is the value of the computer after one year to the nearest dollar?
    c.  Explain why the company uses a base of $0.95$ instead of $0.05$ in their formula for $V(m)$.

6.  A large high-tech firm moves their operations to a small town. As a result, the population, $P$, of the town is expected to begin growing exponentially. Specifically, it is expected that the population will grow according to the equation $P(n) = 8000 \cdot (1.03)^n$ where $n$ is the number of years from when the firm moves to the town.

    <!-- -->

    a.  What is the current population of the town (i.e., when the firm moves to the town)?
    b.  What is the expected population after $2.5$ years? Round your answer to the nearest whole number.
    c.  By what percentage is the population changing each year?

7.  In the spirit of protecting the environment, a farmer aims to decrease her water usage by $2\%$ each year. She used $150~000$ L of water last year. To the nearest litre, how much water should she expect to use:

    <!-- -->

    a.  in the current year?
    b.  ten years from now?

8.  On the day she was born, Ina's parents invested $\$10~000$ in a savings account earning $6\%$ interest per year compounded annually.

    <!-- -->

    a.  How much money will be in the account after one year? After two years?
    b.  Let $A(n)$ be the amount of money (in dollars) in the account after $n$ years. Determine an equation for $A(n)$.
    c.  To the nearest dollar, how much money will be in the account when Ina turns eighteen years old?

??? success "Answers"

    1.  <!-- -->

        a.  $5$
        b.  $\dfrac{1}{2}$
        c.  $3$
        d.  $\dfrac{1}{3}$

    2.  <!-- -->

        a.  $a=3$, $c=2$
        b.  $a=2$, $c =3$
        c.  $a=5$, $c=\dfrac{1}{2}$
        d.  $a=2$, $c= \dfrac{1}{3}$

    3.  $22~920$ years

    4.  $40$ g

    5.  <!-- -->

        a.  $\$ 2000$
        b.  $\$ 1081$
        c.  If the value of something decreases by $5\%$, then it retains $95\%$ of its initial value. Equivalently, its value changes by a factor of $0.95$.

    6.  <!-- -->

        a.  $8000$
        b.  $8614$
        c.  Increasing by $3\%$ per year

    7.  <!-- -->

        a.  $147~000$ L
        b.  $122~561$ L

    8.  <!-- -->

        a.  $\$10~600$ after one year, $\$11~236$ after two years
        b.  $A(n) = 10~000 \cdot (1.06)^n$
        c.  $\$ 28~543$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Using the $y$-intercept, we find $a = 3$. Since the value of the function doubles from $x=0$ to $x=1$, we have $c=2$ for the base.
        b.  Using the $y$-intercept, we find $a = 2$. Since the value of the function triples from $x=0$ to $x=1$, we have $c=3$ for the base.
        c.  Using the $y$-intercept, we find $a = 5$. Since the value of the function halves from $x=0$ to $x=1$, we have $c=\dfrac{1}{2}$ for the base.
        d.  Using the $y$-intercept, we find $a = 2$. Since the value of the function changes by a factor of one-third from $x=-1$ to $x=0$, we have $c=\dfrac{1}{3}$ for the base.

    3.  There is no solution provided for this question.

    4.  Let $m(n)$ be the mass in grams of Sodium-24 remaining in a $400$ g sample after $n$ half-lives have elapsed. Since $m(n)$ is an exponential function which halves each time one half-life elapses, we have

        $$
        m(n) = 400 \cdot \left(\frac{1}{2}\right)^n
        $$

        A time interval of $50$ hours corresponds to $\dfrac{50}{15} = \dfrac{10}{3}$ half-lives of Sodium-24.

        Evaluating $m(n)$ after this many half-lives, we find

        $$
        m(n) = 400 \cdot \left(\frac{1}{2}\right)^{\frac{10}{3}} \simeq 39.7
        $$

        Therefore, roughly $40$ g of Sodium-24 would remain after $50$ hours.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The current population is given by $P(n)$ with $n = 0$.

            $$
            P(0) = 8~000 \cdot (1.03)^0 = 8~000
            $$

            Therefore, the current population is $8~000$.

        b.  Using the equation for $P(n)$, we compute $P(2.5)$.

            $$
            P(2.5) = 8~000 \cdot (1.03)^{2.5} \simeq 8~613.6
            $$

            Therefore, the population in two-and-a-half years will be roughly $8~614$.

        c.  The base of the exponential function, $P(n)$, is equal to $1.03$. This tells us that the population changes by a factor of $1.03$ per year. This is equivalent to a $3\%$ increase each year.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  An interest rate of $6\%$ compounded annually is equivalent to multiplying by $1.06$ each year. Therefore, after one year, there will be $\$10~000\cdot (1.06) = \$10~600$ in the account. Multiplying by another factor of $1.06$, we find that after two years there will be $\$10~000\cdot (1.06)^2 = \$11~236$ in the account.

        b.  The amount of money in the account can be described by an exponential function of the form $A(n) = a \cdot c^n$ where $a$ is the initial value of the account (i.e., $\$10~000$) and $c$ is the amount by which the value of the account changes each year (i.e., $1.06$). This gives us

            $$
            A(n) = 10~000 \cdot (1.06)^n
            $$

        c.  Using the equation that we found for $A(n)$ in part b), we compute

            $$
            A(18) = 10~000 \cdot (1.06)^{18} \simeq 28~543.39
            $$

            Therefore, there will be approximately $\$28~543$ in the account when Ina turns eighteen.
