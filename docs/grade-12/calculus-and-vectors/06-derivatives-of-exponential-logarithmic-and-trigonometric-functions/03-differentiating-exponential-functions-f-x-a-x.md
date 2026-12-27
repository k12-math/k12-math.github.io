---
title: "Differentiating Exponential Functions: \\(f(x)=a^x\\)"
source: "https://courseware.cemc.uwaterloo.ca/11/24/assignments/195"
course: "Calculus and Vectors"
---

# Differentiating Exponential Functions: \\(f(x)=a^x\\)

## Lesson Part 1

### Introduction

Many exponential function models do not have Euler's number, $e$, as the base. For example, in biological models, $2$ is often used as the base for exponential functions because it provides an easy way to represent a population's “doubling time.” Another example is the decay of radioactive substances, which is usually expressed by the half-life, leading mathematicians to use a base of $\dfrac{1}{2}$.

### The Derivative of Exponential Functions: $y=a^x$

So how do we differentiate exponential functions of any base? In other words, how do we differentiate the function $y = a^x$ where $a\gt 0$ is a constant and $a\in\mathbb{R}$? Let's algebraically determine this derivative.

We begin by taking the $\ln$ of both sides of our equation which yields

$$
\begin{align*} \ln(y)&=\ln\left(a^x\right)\\ &=x\ln(a) &\text{using a law of logarithms}\\ \end{align*}
$$

Since $a$ is a positive constant, this equation could be written as

$$
\ln(y)=(\ln(a))x
$$

Implicitly differentiating both sides with respect to $x$ gives

$$
\dfrac{1}{y} \left(\dfrac{dy}{dx}\right) = \ln(a)(1)
$$

Solving for $\dfrac{dy}{dx}$ gives

$$
\dfrac{dy}{dx} = y(\ln(a))
$$

Since $y = a^x$,

$$
\dfrac{dy}{dx} = a^x\ln(a)
$$

This is the general derivative of any exponential function.

**The Derivative of Exponential Functions: $f(x)=a^x$**

If $f(x) =a^x,$ where $a$ is a positive constant, then $f'(x) = a^x\ln(a)$ for all real $x$.

**Note:**

The general form for the derivative of any exponential function will work if $a = e$.

If $f(x)=e^x$, then the general form will give $f'(x) = e^{x}\ln(e)$ and since $\ln(e) = 1$, we have $f'(x) = e^{x}(1)= e^{x}.$

### Examples

So now that we have the derivative of any exponential function, let's put this derivative rule to use in an example.

#### Example 1

Differentiate $y = 3^x$.

??? success "Solution"

    Using the general formula for the derivative of $y=a^x$, which is $\dfrac{dy}{dx}=a^x\ln(a)$, we just need to replace $a$ with 3.

    $$
    \dfrac{dy}{dx} = 3^x \ln(3)
    $$

    Let's move on and try a more difficult example.

### Check Your Understanding A

#### Question

Determine the derivatives, $\dfrac{dy}{dx}$, of the four given curves.

<!-- -->

a.  $y=x^{2}$
b.  $y=e^{2x}$
c.  $y=3^{2}$
d.  $y=3^{x}$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{dy}{dx}= 2x$
    b.  $\dfrac{dy}{dx}= 2e^{2x}$
    c.  $\dfrac{dy}{dx}=0$
    d.  $\dfrac{dy}{dx}=3^{x}\ln(3)$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}(x^{n})= nx^{n-1}$ (power rule)
    b.  $\dfrac{d}{dx}(e^{Ax})= Ae^{Ax}$ for any constant $A$ (chain rule)
    c.  $\dfrac{d}{dx}(c)= 0$ for any constant $c$ (constant function rule)
    d.  $\dfrac{d}{dx}(a^{x})= a^{x}\ln(a)$ (derivative of an exponential with base $a$)

## Lesson Part 2

### Examples

#### Example 2

Differentiate $f(x)= (4^x)(5^x)$.

??? success "Solution"

    There are two different methods that we could use to differentiate this function.

    **Method 1: Product Rule**

    Since we have a product of two functions $g(x)=4^x$ and $h(x)=5^x$, let's use the product rule to differentiate.

    $$
    \begin{align*} f'(x)&=g'(x)[h(x)]+g(x)[h'(x)]&\\ &= (4^x\ln(4))5^x + 4^x(5^x\ln(5)) &\\ &= 4^x 5^x\left(\ln(4) + \ln(5)\right) & \text{removing common factors}\\ &= (4 \cdot 5)^x\left[\ln{(4 \cdot 5)}\right] & \text{applying laws of logarithms}\\ &= 20^x\ln(20) & \end{align*}
    $$

    Ah-ha! Do you notice something about this answer? Well, this answer would link very well to the derivative of the function $y=20^x$.

    **Method 2: Applying Exponent Laws to Simplify Before Differentiating**

    In method $2$, we're going to first apply exponent laws to simplify before we differentiate. So remember how our function was $y= 4^x 5^x$? This could be written as

    $$
    \begin{align*} y&= [4(5)]^x\\ &= 20^x \end{align*}
    $$

    So when we differentiate this expression, we get

    $$
    \frac{dy}{dx}= 20^x (\ln(20))
    $$

## Lesson Part 3

### Examples

#### Example 3

Differentiate $y = 3^{\ln(x)}$.

??? success "Solution"

    There are two methods that we can use to differentiate this equation.

    **Method 1: Chain Rule**

    The function $y = 3^{\ln(x)}$ is a composite function. The inner function is $u=\ln(x)$ while the outer function is $y=3^u$. To differentiate this function, we must apply the chain rule.

    $$
    \begin{align*} \frac{dy}{dx}&=\left (\dfrac{dy}{du}\right )\left(\dfrac{du}{dx}\right)&\\ &= 3^{u} \left(\ln(3)\right)\left(\dfrac{1}{x}\right)&\text{replace }u\\ &=\dfrac{3^{\ln(x)} (\ln(3))}{x} \end{align*}
    $$

    **Method 2: Converting the Exponential Function to Have Base $e$**

    There is another method for differentiating this equation. We will convert the exponential function to have base $e$.

    Recall that $e^{\ln(a)}=a, a \gt 0$. So $3=e^{\ln(3)}$ and the function $y = 3^{\ln(x)}$ can be written as

    $$
    y = \left(e^{\ln(3)}\right)^{\ln(x)}=e^{\ln(3)\ln(x)}
    $$

    Differentiating the expression by applying chain rule, we have

    $$
    \begin{align*} \frac{dy}{dx}&=e^{\ln(3)\ln(x)}\left[\ln(3)\left(\frac{1}{x}\right)\right]\\ &=\frac{3^{\ln(x)} \ln(3)}{x} \end{align*}
    $$

    This method might seem a little more cumbersome for this example, however, this is one useful strategy that might be very helpful when differentiating other exponential functions, so I wanted to show it to you here.

### Check Your Understanding B

#### Question

Find the slope of the tangent line to the curve $y=3^{2x^{2}}$ at $x=-1$.

??? success "Answer"

    $m=-4\ln(3)$

    **Feedback**

    The slope of the tangent line to the curve is equal to the value of $\dfrac{dy}{dx}$ at $x=1$.

    This is a composition of functions and so we will use the chain rule to differentiate.

    Let $u=2x^{2}-2$. Then $y=3^{u}$. By the chain rule,

    $\left.\dfrac{d y}{d x}\right|_{x=-1}=4(-1)\left(3^{2(-1)^2-2}\right) \ln (3)=-4 \ln (3)$

    Therefore the slope of the tangent is $m=-4\ln(3)$.

## Lesson Part 4

### Examples

Now that we've had quite a bit of practice, let's try a more challenging example.

#### Challenge Question

##### Challenge Question—Part A

A radioactive material exponentially decays by $20\%$ each year. The original mass of the substance was $100 \text{ g}$.

Determine a mathematical model to represent the decay of this radioactive substance.

##### Solution—Part A

Since the radioactive substance decays by $20\%$ per year, it retains $80\%$ of its radioactive mass. So, after $1$ year, there would be

$$
0.8\times 100\text{ g}
$$

After $2$ years, we would have

$$
0.8(0.8\times100)=0.8^2\times100\text{ g}
$$

and so on. Thus, the mass, $M$, of the radioactive substance $t$ years after it begins to decay is modelled by the exponential equation

$$
M(t)=100(0.8)^t
$$

This is the equation that we will use for the rest of the problem.

##### Challenge Question—Part B

A radioactive material exponentially decays by $20\%$ each year. The original mass of the substance was $100 \text{ g}$.

What is the half-life of this substance?

##### Solution—Part B

The original mass of the radioactive substance was $100\text{ g}$. The half-life of the substance is the time required for exactly half of the radioactive substance to decay. In this case, this is the time it takes for the substance to be reduced from $100\text{ g}$ to $\dfrac{1}{2}(100)=50\text{ g}$.

To determine when this will happen, we substitute $M=50$ into the mathematical model and solve for $t$.

$$
\begin{align*} M(t) &=100(0.8)^t \\ 50&=100(0.8)^t\\ \frac{1}{2}&=(0.8)^t \end{align*}
$$

Taking the $\ln$ of both sides,

$$
\begin{align*} \ln\left (\frac{1}{2}\right)&=\ln{\left(0.8^t\right)}\\ \ln\left (2^{-1}\right )&=\ln{\left(0.8^t\right)}\\ -\ln(2)&=t(\ln(0.8))\\ t&=\frac{-\ln(2)}{\ln{(0.8)}}\\ &\approx 3.106\text{ years} \end{align*}
$$

Therefore, the half-life of this radioactive substance is approximately $3.106 \text{ years}$.

##### Challenge Question—Part C

A radioactive material exponentially decays by $20\%$ each year. The original mass of the substance was $100 \text{ g}$.

How fast is the substance decaying at the instant when exactly half of the substance remains (that is, after one half-life)?

##### Solution—Part C

The last part of this question asks us to find the rate of decay after $1$ half-life. That is, we need to find the rate of change of the mass of the substance at the instant the mass reaches $50$ grams. By part B, this occurs after approximately $t= 3.106 \text{ years}$.

To determine the rate of change of the decay of the radioactive substance at $t=3.106\text{ years}$, let's begin by differentiating the function $M(t)=100(0.8)^t$,

$$
M'(t)=100(0.8)^t\ln(0.8)
$$

Now, substitute $t=3.106$ and solve for $M'(t)$.

$$
\begin{align*} M'(3.106)&=100(0.8)^{3.106}\ln(0.8)\\ &\approx -11.2 \text{ g/year} \end{align*}
$$

Therefore, after approximately one half-life, the radioactive substance is decaying at a rate of about $11.2 \text{ g}$ per year.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

|   |   |
| --- | --- |
| **Lesson Question** | **Review Question** |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |

## Review

### Question 01

Determine the derivatives, $\dfrac{dy}{dx}$, of the four given curves.

<!-- -->

a.  $y=x^{2}$
b.  $y=e^{2x}$
c.  $y=3^{2}$
d.  $y=3^{x}$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{dy}{dx}= 2x$
    b.  $\dfrac{dy}{dx}= 2e^{2x}$
    c.  $\dfrac{dy}{dx}=0$
    d.  $\dfrac{dy}{dx}=3^{x}\ln(3)$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}(x^{n})= nx^{n-1}$ (power rule)
    b.  $\dfrac{d}{dx}(e^{Ax})= Ae^{Ax}$ for any constant $A$ (chain rule)
    c.  $\dfrac{d}{dx}(c)= 0$ for any constant $c$ (constant function rule)
    d.  $\dfrac{d}{dx}(a^{x})= a^{x}\ln(a)$ (derivative of an exponential with base $a$)

### Question 02

Find the slope of the tangent line to the curve $y=3^{2x^{2}}$ at $x=-1$.

??? success "Answer"

    $m=-4\ln(3)$

    **Feedback**

    The slope of the tangent line to the curve is equal to the value of $\dfrac{dy}{dx}$ at $x=1$.

    This is a composition of functions and so we will use the chain rule to differentiate.

    Let $u=2x^{2}-2$. Then $y=3^{u}$. By the chain rule,

    $\left.\dfrac{d y}{d x}\right|_{x=-1}=4(-1)\left(3^{2(-1)^2-2}\right) \ln (3)=-4 \ln (3)$

    Therefore the slope of the tangent is $m=-4\ln(3)$.

## Exercises

1.  Determine the derivative of the given function.

    <!-- -->

    a.  $f(x) = 7^{x}$
    b.  $f(x) = 5^{2x-3}$
    c.  $f(x) = 10^{-x}$
    d.  $f(x) = 100(2)^{x^{2}+1}$

2.  Differentiate the following curves.

    <!-- -->

    a.  $y= x~ (2^{x})$
    b.  $y = \dfrac{t}{3^{t}}$
    c.  $y = 5^{x} x^{5}$
    d.  $y = 3^{\sqrt{x}}$

3.  Determine $\dfrac{dy}{dx}$ and $\dfrac{d^{2}y}{dx^{2}}$ if $y = 5^{x} + x^{2}-1$.

4.  Let $f(x)= 3^{x} - 3x$. For which value of $x$ is $f'(x)=0$?

5.  At what point(s) on the curve $y= 2^{x^{3}-12x}$ is the tangent line horizontal?

6.  Determine the point on the curve $y=2 - e^{x} + 4x$ at which the tangent line is parallel to the line $2x+y = 5$.

7.  Let $f(x) = a^{g(x)}$ where $a$ is a positive real number and $g(x)$ is a differentiable function.

    <!-- -->

    a.  Derive a formula for $f'(x)$.
    b.  If $a = 2$, $g(1) = 2$, and $g'(1) = -3$, then determine the value of $f'(1)$.
    c.  If $a=5$, $g(2) =-2$, and $g'(2) = 5$, then determine the value of $f'(2)$.

8.  <!-- -->

    a.  Given the fact that $\displaystyle \lim_{x \rightarrow 0} \dfrac{a^{x}-1}{x} = \ln(a)$ for any positive real number $a$, use the definition of the derivative to prove that $\dfrac{d}{dx}\Big(a^{x}\Big) = a^{x}\ln(a)$ for any positive real number $a$.

    b.  Use the definition of the derivative to evaluate the following limit.

        $$
        \displaystyle \lim_{h \rightarrow 0} \frac{2^{2+h} - 4}{4h}
        $$

9.  Determine an equation of the tangent to the given curve at the point with the specified value of $x$.

    <!-- -->

    a.  $y = 2^{x} e^{x} 3^{x}$, $x = 0$
    b.  $y = 2^{(\ln(x))^{2}}$, $x=e$
    c.  $y = \dfrac{5^{\sqrt{x}}}{x}$, $x=4$

10. In a laboratory experiment, reactants are combined to produce pure oxygen. The number of oxygen molecules present in the experiment increases rapidly initially, but levels off as the reactant substances are used up. The amount of oxygen, $N(t)$, measured in moles ($1$ mole = $6.023 \times 10^{23}$ atoms), that is present at time $t$, measured in minutes, is modelled by the function

    $$
    N(t) = \frac{A}{B(3)^{-0.4t}+1}
    $$

    where $A$ and $B$ are constants.

    At time $t=0$, there are $4$ moles of oxygen and the amount of oxygen is increasing at a rate of $1.6$ moles per minute. Find the values of the constants $A$ and $B$.

??? success "Answers"

    1.  <!-- -->

        a.  $f'(x) = 7^{x}\ln(7)$
        b.  $f'(x) = 2\left(5^{2x-3}\right)\ln(5)$
        c.  $f'(x) = -10^{-x}\ln(10)$
        d.  $f'(x) = 200x\left(2^{x^{2}+1}\right)\ln(2)$

    2.  <!-- -->

        a.  $\dfrac{dy}{dx} = 2^{x}\Big(\ln(2)x+1\Big)$
        b.  $\dfrac{dy}{dt} = \dfrac{1-\ln(3)t}{3^{t}}$
        c.  $\dfrac{dy}{dx} = 5^{x}x^{4}\Big(\ln(5)x+5\Big)$
        d.  $\dfrac{dy}{dx} = \dfrac{3^{\sqrt{x}} \ln(3)}{2\sqrt{x}}$

    3.  $\dfrac{dy}{dx} = 5^{x}\ln(5) + 2x$ and $\dfrac{d^{2}y}{dx} = 5^{x}\left[\ln(5)\right]^{2} + 2$

    4.  $x = 1 - \log_{3}\Big(\ln(3)\Big) = 1 - \dfrac{\ln \Big(\ln(3)\Big)}{\ln(3)}$

    5.  $\left(-2, 2^{16}\right)$ and $\left(2, \frac{1}{2^{16}}\right)$

    6.  $\Big(\ln(6), 4\ln(6) - 4\Big)$

    7.  <!-- -->

        a.  $f'(x) = a^{g(x)}\ln(a) g'(x)$
        b.  $f'(1) = -12\ln(2)$
        c.  $f'(2) = \dfrac{\ln(5)}{5}$

    8.  <!-- -->

        a.  Proof; see solutions.
        b.  $\ln(2)$

    9.  <!-- -->

        a.  $y - 1 = \ln(6e)(x-0)$ or $y = \ln(6e)x + 1 = x\left( \ln{(6)} + 1 \right) + 1$
        b.  $y - 2 = \frac{4}{e}\ln(2)(x-e)$
        c.  $y - \frac{25}{4} = \frac{25}{16}\left[\ln(5)-1\right](x-4)$

    10. $A = \dfrac{4\ln(3)}{\ln(3)-1} \approx 44.6$ and $B = \dfrac{1}{\ln(3)-1} \approx 10.1$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  By the product rule,

            $$
            \begin{align*} \frac{dy}{dx} & = \frac{d}{dx}\Big((x)\left(2^{x}\right)\Big)\\ &= x \frac{d}{dx}\Big(2^{x}\Big) + 2^{x} \frac{d}{dx}\Big(x\Big) \\ & = x~ \Big(2^{x} \ln(2)\Big) + 2^{x} (1) \\ & = 2^{x}\Big(\ln(2)x+1\Big) \end{align*}
            $$

        b.  Since $y =\dfrac{t}{3^{t}}= t\left(3^{-t}\right)$, we differentiate using the product rule:

            $$
            \begin{align*} \frac{dy}{dt} & = t \frac{d}{dt}\Big(3^{-t}\Big) + 3^{-t} \frac{d}{dt}\Big(t\Big) \\ & = t \Big[3^{-t}\ln(3)(-1)\Big] + 3^{-t} (1) & \text{by the chain rule}\\ & = 3^{-t}\Big[1 - t\ln(3)\Big] \\ & = \frac{1-\ln(3)t}{3^{t}} \end{align*}
            $$

            This derivative can also be found using the quotient rule.

        c.  By the product rule,

            $$
            \begin{align*} \frac{dy}{dx} & = \frac{d}{dx}\Big(5^{x}x^{5}\Big) \\ & = 5^{x} \frac{d}{dx}\Big(x^{5}\Big) + x^{5} \frac{d}{dx}\Big(5^{x}\Big) \\ & = 5^{x} \left(5x^{4}\right) + x^{5}\Big(5^{x}\ln(5)\Big)\\ & = 5^{x}x^{4}\Big(\ln(5)x+5\Big) \end{align*}
            $$

        d.  We have $y = 3^{\sqrt{x}} = 3^{u}$ for $u = \sqrt{x}$. Differentiating, using the chain rule, we have

            $$
            \begin{align*} \frac{dy}{dx} & = \left( \frac{dy}{du}\right) \left(\frac{du}{dx}\right) \\ & = \Big(3^{u}\ln(3)\Big) \left(\frac{du}{dx}\right) \\ & = 3^{\sqrt{x}} \ln(3) \frac{d}{dx}\Big(\sqrt{x}\Big) & \text{ as } u = \sqrt{x} \\ & = \frac{3^{\sqrt{x}} \ln(3)}{2\sqrt{x}} \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  We have $f'(x) = 3^{x}\ln(3) - 3 = 0$ if and only if $3^{x}\ln(3) = 3$ or $3^{x} = \dfrac{3}{\ln(3)}$. Taking the logarithm, with base $3$, of both sides, we solve for $x$:

        $$
        \begin{align*} \log_{3}\left(3^{x}\right) & = \log_{3}\left(\frac{3}{\ln(3)}\right)\\ x & = \log_{3}(3) - \log_{3}\Big(\ln(3)\Big) \\ & = 1 - \log_{3}\Big(\ln(3)\Big) \\ &= 1 - \frac{\ln\Big(\ln(3)\Big)}{\ln(3)} \end{align*}
        $$

    5.  There is no solution provided for this question.

    6.  The slope of the line $2x+y =5$ or $y = -2x+5$ is $m=-2$. The tangent line at a given point is parallel to this line if the slope of the tangent line is also equal to $-2$. Therefore, we are looking for any point on the curve at which the derivative $\dfrac{dy}{dx}$ is equal to $-2$.

        Differentiating, we get

        $$
        \frac{dy}{dx} =\frac{d}{dx}\Big(2- e^{x}+4x\Big)= - e^{x} + 4
        $$

        and so $\dfrac{dy}{dx} = -e^{x} +4 = -2$ if and only if $e^{x} = 6$ or $x = \ln(6)$. The $y$-coordinate of this point is

        $$
        y = 2 - e^{\ln(6)} + 4\ln(6) = 2 - 6 + 4\ln(6) = 4 \ln(6) - 4.
        $$

        Therefore, the only point at which the tangent to the curve is parallel to the given line is the point $\Big(\ln(6), 4\ln(6) - 4\Big)$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Let $a$ be any positive real number. By the definition of the derivative, we have

            $$
            \frac{d}{dx}\Big(a^{x}\Big) = \displaystyle \lim_{h \rightarrow 0} \frac{a^{x+h} - a^{x}}{h}.
            $$

            Simplifying, using the laws of exponents, we obtain

            $$
            \begin{align*} \frac{d}{dx}\Big(a^{x}\Big) & = \displaystyle \lim_{h \rightarrow 0} \frac{a^{x+h} - a^{x}}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \frac{a^{x}a^{h} - a^{x}}{h} \\ & = \displaystyle \lim_{h \rightarrow 0} \frac{a^{x}\left(a^{h} - 1\right)}{h} \\ & = a^{x} \displaystyle \lim_{h \rightarrow 0} \frac{a^{h} - 1}{h} \\ & = a^{x} \ln(a) \end{align*}
            $$

            since $\displaystyle \lim_{x \rightarrow 0} \frac{a^{x} - 1}{x} = \lim_{h \rightarrow 0} \frac{a^{h} - 1}{h} = \ln(a)$.

        b.  Let $f(x) = 2^{x}$. Then, by the definition of the derivative,

            $$
            f'(x) = \displaystyle \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h} = \lim_{h \rightarrow 0} \frac{2^{x+h} - 2^{x}}{h}
            $$

            for all $x \in \mathbb{R}$. In particular, substituting the value of $x=2$ into this expression for the derivative, we obtain

            $$
            f'(2) = \displaystyle \lim_{h \rightarrow 0} \frac{2^{2+h} - 2^{2}}{h} = \displaystyle \lim_{h \rightarrow 0} \frac{2^{2+h} - 4}{h}
            $$

            From part a), we have that $f'(x) = 2^{x} \ln(2)$ and so $f'(2) = 2^{2}\ln(2) = 4 \ln(2)$. Therefore, $4\ln(2)$ is the value of the above limit.

            Now, evaluating the limit given in the question, we have

            $$
            \displaystyle \lim_{h \rightarrow 0} \frac{2^{2+h} - 4}{4h} = \frac{1}{4} \lim_{h \rightarrow 0} \frac{2^{2+h} - 4}{h} = \frac{1}{4} \Big[4\ln(2)\Big] = \ln(2)
            $$

    9.  There is no solution provided for this question.

    10. We will use the two data points given to determine the values of $A$ and $B$. First, we are told that there are $4$ moles of oxygen at time $t=0$, and so $N(0) = 4$. Second, we are told that the rate at which the number of molecules is *increasing* at $t=0$ is $1.6$ moles per minute. Therefore, $N'(0) = 1.6$. Since $N(0) = 4$, we have

        $$
        N(0) = \frac{A}{B(3)^{-0.4(0)}+1} = \frac{A}{B(3)^{0}+1} = \frac{A}{B+1} = 4, ~~B \neq -1 \tag{1}
        $$

        Differentiating the expression $N(t) = A\left(B(3)^{-0.4t}+1\right)^{-1}$, using the power rule and the chain rule, gives the following:

        $$
        \begin{align*} N'(t) & = (-1)A\left(B(3)^{-0.4t}+1\right)^{-2} \Big[B(3)^{-0.4t}\ln(3) (-0.4)\Big] \\ & = \frac{(0.4)AB(3)^{-0.4t}\ln(3)}{\Big(B(3)^{-0.4t}+1\Big)^{2}} \end{align*}
        $$

        Since $N'(0) = 1.6$, we have

        $$
        N'(0) = \frac{(0.4)AB(3)^{-0.4(0)}\ln(3)}{\Big(B(3)^{-0.4(0)}+1\Big)^{2}} = \frac{(0.4)AB \ln(3)}{(B+1)^{2}} = 1.6
        $$

        We can simplify this equation as follows:

        $$
        \begin{align*} \frac{(0.4)AB \ln(3)}{(B+1)^{2}} & = 1.6\\ \frac{AB \ln(3)}{(B+1)^{2}} & = 4\\ \frac{AB}{(B+1)^{2}} & = \frac{4}{\ln(3)} \tag{2} \\ \end{align*}
        $$

        From equation $(1)$, we have $A = 4(B+1)$. Substituting this expression for $A$ into equation $(2)$, we can solve for $B$ as follows:

        $$
        \begin{align*} \frac{AB}{(B+1)^{2}} & = \frac{4}{\ln(3)} &(2)\\ \frac{4(B+1)B}{(B+1)^{2}} & = \frac{4}{\ln(3)} \\ \frac{B}{(B+1)} & = \frac{1}{\ln(3)} & \text{since }B\neq -1 \\ B\ln(3) &= (B+1) \\ B\Big[\ln(3)-1\Big] & = 1 \\ B & = \frac{1}{\ln(3)-1} \end{align*}
        $$

        Substituting this value of $B$ back into equation $(1)$, we get

        $$
        A = 4(B+1) = 4\left[\frac{1}{\ln(3)-1} +1\right] = 4 \left[ \frac{\ln(3)}{\ln(3)-1}\right]
        $$

        Therefore, we have $A \approx 44.6$ and $B \approx 10.1$.
