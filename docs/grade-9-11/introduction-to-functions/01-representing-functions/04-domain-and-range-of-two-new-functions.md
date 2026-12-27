---
title: "Lesson 4: Domain and Range of Two New Functions"
source: "https://courseware.cemc.uwaterloo.ca/44/151/assignments/1183"
course: "Introduction to Functions"
---

# Lesson 4: Domain and Range of Two New Functions

## Let's Start Thinking

### Calculator Errors

Have you ever experienced a time when you type something into a calculator and the calculator returns the word "error" rather than a number?

[:material-image-outline: Figure: An image of a calculator displaying the word ERROR. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF1/IF1-04/IF1-04-P1/CalculatorError.jpg){ .figure-link }

<small>Source: Calculator - simpson33/iStock/Getty Images</small>

Here are some calculator errors that you may have encountered:

<!-- -->

-   Dividing by $0$

    e.g., $5 \div 0 \implies$ error

-   Taking the square root of a negative number

    e.g., $\sqrt{-16} \implies$ error (depending on the settings on your calculator)

-   Taking the inverse sine a number larger than $1$

    e.g., $\sin ^{-1}(1.5)$ or $\arcsin (1.5) \implies$ error (both of these are the inverse of the $\sin$ function)

What's perhaps surprising is that in each of these cases, the calculator gives the appropriate result.

In this lesson, we will investigate the first two of these cases.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine the domain and range of square root functions.
    -   Determine the domain and range of rational functions.

### Try This

!!! info ""

    Did You Know?

    When a skydiver first jumps out of a plane, they are said to be in "free fall" until they deploy their parachute.

The time that a skydiver is in free fall after starting from rest is given by $t=\sqrt {\dfrac{4000-h}{4.9}}$, where $h$ is the skydiver's height above the ground, in metres, and $t$ is the time in freefall, in seconds.

What is the maximum value of $h$ for which this equation is defined?

<small>[:material-image-outline: Figure: A skydiver falling over a town. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9003/IF1/IF1-04/IF1-04-P1/Skydiver.jpg){ .figure-link }</small>

<small>Source: Skydiver - AscentXmedia/E+/Getty Images</small>

## Domain and Range of Square Root Functions

### Domain and Range of $f(x)=\sqrt{x}$

!!! info ""

    Recall

    The domain of a function $f(x)$ is the set of all values of the independent variable for which the function is defined.

    The range of a function $f(x)$ is the set of all values that the dependent variable can take.

Let's see if we can determine the domain and range of $f(x)=\sqrt{x}$?

We'll begin with a table of values.

Normally, we use $-2$ to $2$ for the $x$-values in the table, so we'll try that here.

We need to determine $\sqrt{-2}$. But no real number multiplied by itself can equal $-2$.

!!! info ""

    Recall

    The square root of a negative number is not a real number.

So that also holds for our next row in the table.

| $x$ | $f(x)=\sqrt{x}$ |
| --- | --- |
| $-2$ | $\sqrt{-2}$ … Non-real value |
| $-1$ | $\sqrt{-1}$ … Non-real value |
| $0$ |   |
| $1$ |   |
| $2$ |   |

For $x = 0$, we have that $f(0) = \sqrt{0} = 0$, and $f(1) = 1$.

Notice that the square root symbol gives the principal or positive square root only. For the last row, we have $\sqrt{2}$. This is approximately $1.414$.

| $x$ | $f(x)=\sqrt{x}$ |
| --- | --- |
| $-2$ | $\sqrt{-2}$ … Non-real value |
| $-1$ | $\sqrt{-1}$ … Non-real value |
| $0$ | $\sqrt{0}=0$ |
| $1$ | $\sqrt{1}=1$ |
| $2$ | $\sqrt{2} \approx 1.414$ |

This table of values is starting to look kind of messy. We have a few undefined values and decimal approximation. So let's clean it up by choosing different values for $x$.

Since negative input values cause the function to be undefined for real numbers, let's not start the table at $x = -2$.

Let's begin it at $x = 0$ instead where we have $f(0)=0$ .

Further, $f(1) = 1$.

| $x$ | $f(x)=\sqrt{x}$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $1$ |
|   |   |
|   |   |
|   |   |

As we saw previously, $f(2) = \sqrt{2}$, is not a whole number, so let's skip $x = 2$ in the table.

We'll skip $x = 3$ for the same reason. But let's use $x = 4$, since the $\sqrt{4} = 2$. The next perfect square is $9$, which has output $3$. And finally, $f(16) = 4$.

| $x$ | $f(x)=\sqrt{x}$ |
| --- | --- |
| $0$ | $0$ |
| $1$ | $1$ |
| $4$ | $2$ |
| $9$ | $3$ |
| $16$ | $4$ |

So now we can state the domain and range of the square root function.

Since the input and output numbers have to be non-negative, we have

!!! info ""

    The domain and range of $f(x)=\sqrt{x}$ are:

    $D=\{x\in\mathbb{R} \mid x\ge0\}$

    $R=\{y\in\mathbb{R}\mid y\ge0\}$

A graph of the function confirms our findings.

![The square root function starts at the origin increases continuously.](../../../assets/cemc/introduction-to-functions/f7f6ef03-SquareRootFunction.svg)

Next, let's take a look at some more complicated functions involving square roots.

### Example 1

!!! info ""

    Determine the domain and range of $f(x)=3\sqrt{x-5} + 1$.

??? success "Solution"

    Let's start with the domain, the set of all possible input values.

    The input into the square root function must be greater than or equal to $0$:

    $\begin{aligned} x-5 & \geq 0 \\ x & \geq 5 \end{aligned}$

    Therefore, the domain is $D=\{x\in\mathbb{R}\mid x \ge 5\}$.

    Let's move on to the range, the set of all possible output values.

    To determine the range we need to start with the fact that the output of a square root function is always greater than or equal to $0$.

    $\sqrt{x-5} \geq 0$

    Next, we will manipulate the inequality until the left side is $f(x)$.

    So we first multiply both sides by $3$,

    $3 \sqrt{x-5} \geq 0$

    Then add $1$ to both sides,

    $\begin{aligned} 3 \sqrt{x-5}+1 & \geq 1 \\ f(x) & \geq 1 \end{aligned}$

    Therefore, the range is $R=\{y\in\mathbb{R} \mid y\ge 1\}$ using this set notation.

### Example 2

!!! info ""

    Determine the domain and range of $f(x)=-2\sqrt{-3x+6} + 4$.​​​

??? success "Solution"

    We will solve this question using an inequality.

    !!! info ""

        Recall

        If you multiply or divide both sides of an inequality by a negative value, reverse the inequality sign.

    As we did before, to determine the domain, we need to ensure that the radicand is non-negative.

    So in this case,

    $-3x + 6 \ge 0$

    Subtract $6$ from both sides,

    $-3 x \geq-6$

    Divide both sides by $-3$,

    $x \leq 2$

    Notice that the inequality sign reversed when we divided both sides by a negative.

    Therefore, the domain is $D=\{x\in\mathbb{R} \mid x \le 2\}$.

    Let's check some $x$-values to see if they are consistent with our stated domain:

    <!-- -->

    -   $f(2) = -2 \sqrt{-3(2)+6}+4 = 4$ … exists, so $x=2$ is in the domain.
    -   $f(-1) =-2\sqrt{-3(-1)+6}+4=-2$ … exists, so $x=-1$ is in the domain.
    -   $f(3) =-2\sqrt{-3(3)+6}+4=-2\sqrt{-3}+4$ … does not exist, so $x=3$ is not in the domain.

    Each of these statements agree with our stated domain of $x \le 2$.

    Next, let's calculate the range.

    !!! info ""

        To determine the range of a square root function:

        <!-- -->

        1.  Write an inequality using the fact that the output of a square root is greater than or equal to $0$.
        2.  Manipulate the inequality until one side is equal to the function.

    To determine the range we start with

    $\sqrt{-3 x+6} \geq 0$

    Next, I want to manipulate the inequality so that the left side will be equal to $f(x)$.

    So we'll multiply both sides by $-2$

    $-2 \sqrt{-3 x+6} \leq 0$

    Notice that the inequality reverse, since both sides were multiplied by a negative number.

    Next, add $4$ to both sides

    $-2 \sqrt{-3 x+6}+4 \leq 4$

    Now the left side is $f(x)$

    $f(x) \leq 4$

    Therefore, the range is $R=\{y\in\mathbb{R} \mid y\le 4\}$ as written using set notation.

### Check Your Understanding 1

#### Question

Determine the domain and range of $f(x)=\dfrac{1}{3}\sqrt{-2x - 6} + 2$.

??? success "Answer"

    $D=\{x\in \mathbb{R}\mid x \le -3\}$

    $R=\{y\in \mathbb{R}\mid y \ge 2\}$

    **Feedback**

    To determine the domain:

    $\begin{aligned} -2x - 6 &\ge 0 \\ -2x &\ge 6 \\ x & \le -3 \end{aligned}$

    Therefore, the domain is $D=\{x\in \mathbb{R}\mid x \ge 3\}$.

    To determine the range:

    $\begin{aligned} \sqrt{-2x - 6} &\ge 0\\ \dfrac{1}{3} \sqrt{-2x - 6} & \ge 0\\ \dfrac{1}{3} \sqrt{-2x - 6} + 2 & \ge 2 \\ f(x) & \ge 2 \end{aligned}$

    Therefore, the range is $R=\{y\in \mathbb{R}\mid y \ge 2\}$.

### Try This Revisited

!!! info ""

    The time that a skydiver is in free fall after starting from rest is given by $t=\sqrt {\dfrac{4000-h}{4.9}}$, where $h$ is the skydiver's height above the ground, in metres, and $t$ is the time in freefall, in seconds.

    What is the maximum value of $h$ for which this equation is defined?

??? success "Solution"

    The equation is defined on the real numbers for any values of $h$ in the domain of the function. So, we determine the domain.

    For the square root function to be defined on the real numbers, we require:

    $\begin{aligned} \dfrac{4000-h}{4.9} &\ge 0\\ 4000-h &\ge 0\\ -h &\ge -4000\\ h & \le 4000 \end{aligned}$

    Therefore, the maximum value of $h$ for which this equation is defined is $4000$ metres.

    In fact, the full description of this equation is that it desribes the free fall time of a skydiver when the skydiver jumps from an altitude of $4000$ metres.

    It should be noted that the domain would also include a minimum value for $h$, the minimum height above the ground at which the parachute should be deployed.

    Perhaps you can see how the equation given in the Try This is a version of this more general one:

    !!! info ""

        Math in Action

        When an object is in free fall after starting from rest, the height of the object, $h$ in metres, is given by

        $h=h_0-4.9t^2$

        where $h_0$ is the starting height, in metres, and $t$ is the time in free fall, in seconds.

        The number $4.9$ quantifies the effect of Earth's gravity. As an aside, this constant is approximately $0.81$ on the moon and $13$ on Jupiter.

## Domain and Range of Rational Functions

### Rational Function Definition

We turn our attention in this lesson part to rational functions.

!!! info ""

    A rational function is a function that can be expressed as a fraction in which both the numerator and denominator are polynomials.

Two examples are:

$h(x)=\dfrac{x^2-2x+3}{x^2+5}$

$g(x) = \dfrac{5}{5x+4}$

### Division by Zero

Before we look at the domain in range of a rational function, we need to first address a related issue.

Why is division by zero undefined?

Consider ​​​$\dfrac{24}{6}=4$,

<!-- -->

-   The equivalent multiplication statement is $24=6\times 4$.

Consider $\dfrac{24}{0}=x$,

<!-- -->

-   The equivalent multiplication statement is $24=0\times x$.

    <!-- -->

    -   But $0$ times any real number is $0$.
    -   No such number exists $\implies$ division by zero is undefined

Or we can see this from an unequal sharing understanding of division.

<!-- -->

-   If $24$ cookies are shared between $6$ people; each person gets $4$ cookies.

-   But what if $24$ cookies are shared between $0$ people; each person gets?

    <!-- -->

    -   There's no one to receive cookies. So again, division by 0 is undefined.

### Domain of $f(x)=\frac{1}{x}$

This allows us to make a statement about the domain of $f(x) = \dfrac{1}{x}$, since $1$ can be divided by anything other than $0$.

!!! info ""

    The domain of $f(x)= \dfrac{1}{x}$ is

    $D=\{x\in \mathbb{R} \mid x \ne 0\}$.

### Range of ‌$f(x)= \dfrac{1}{x}$

The range is the set of all possible outputs.

Let's determine the range by checking which output values are possible.

| Can $f(x)$ have output … |   |
| --- | --- |
| $3$ | $f\left(\dfrac{1}{3}\right)=\dfrac{1}{1/3}=3$ |
| $-2$ | $f\left(-\dfrac{1}{2}\right)=\dfrac{1}{-1/2}=-2$ |
| $-\dfrac{5}{2}$ | $f\left(-\dfrac{2}{5}\right)=\dfrac{1}{-2/5}=-\dfrac{5}{2}$ |
| $\dfrac{1}{4}$ | $f(4)=\dfrac{1}{4}$ |
| $\dfrac{3}{4}$ | $f\left(\dfrac{4}{3}\right)=\dfrac{1}{4/3}=\dfrac{3}{4}$ |

So we can start to see what's happening here.

The input and output of $f(x)=\dfrac{1}{x}$ are reciprocals of one another.

​​​​​​$0$​​​​​ is the only number that doesn't have a reciprocal; thus, the range of $f(x)=\dfrac{1}{x}$ does not include $0$.

!!! info ""

    The range of $f(x)=\dfrac{1}{x}$ is:

    $R=\{y\in \mathbb{R} \mid y \ne 0\}$

Here's a good time to point something out about set notation.

!!! info ""

    Did You Know?

    When writing set notation, the variable used inside the set can be any letter. It is defined only within the set notation.

So while we have been using $x$ in our set notation for domain and $y$ in our set notation for range, that's not actually required. Any letter can be used within set notation.

### Example 3

!!! info ""

    Determine the domain and range of $f(x)=\dfrac{3}{2x-6}+7$.

??? success "Solution"

    First a note, $f(x)$ does not look like a rational function, a ratio of two polynomials, in its present form. It turns out, though, that $f(x)$ can be written as a ratio of two polynomials if we were to get a common denominator.

    To determine the domain, ensure there is no division by zero:

    Thus, the denominator, $2x - 6$, cannot equal $0$.

    This type of inequality is solved in the same way as an equation.

    $\begin{aligned} 2 x-6 & \neq 0 \\ 2 x & \neq 6 \\ x & \neq 3 \end{aligned}$

    Therefore, the domain is $D=\{x\in \mathbb{R} \mid x \ne 3\}$.

    !!! info ""

        To determine the range of a rational function:

        <!-- -->

        1.  Write an inequality using the fact that the output of a division cannot equal $0$ (for a non-zero numerator).
        2.  Manipulate the inequality until one side is equal to the function.

    So we start with

    $\dfrac{1}{2 x-6} \neq 0$

    Multiply both sides by $3$,

    $\dfrac{3}{2 x-6} \neq 0$

    Add $7$ to both sides,

    $\dfrac{3}{2 x-6}+7 \neq 7$

    Now the left side is $f(x)$.

    $f(x) \neq 7$

    Therefore, the range is $R=\{y\in \mathbb{R} \mid y\ne 7\}$.

### A Note About Solving Inequalities

We have already seen that solving an inequality involving $\lt$, $\le$, $\gt$, or $\ge$ has some special considerations. For instance, when multiplying or dividing both sides by a negative value, it is necessary to reverse the inequality sign.

There are also special considerations when solving inequalities involving $\ne$. For instance, consider the true statement $-3 \ne 3$. If we choose to square both sides, we arrive at the false statement $9\ne 9$. Thus, one example of a special consideration when solving an inequality involving $\ne$ (or any inequality in fact) is squaring both sides.

In the context of this courseware, this issue will not arise beyond what has been said here.

### Check Your Understanding 2

#### Question

Determine the domain and range of $f(x)= \dfrac{-7}{-4x -12} - 4$.

??? success "Answer"

    $D=\{x\in\mathbb{R}\mid x \ne -3 \}$

    $R=\{y\in\mathbb{R}\mid y \ne -4 \}$

    **Feedback**

    **Step 1: Determine the domain**

    To determine the domain, the statement $-4x -12 \ne 0$ defines all $x$ that ensure that there will be no division by zero. Solving this gives $x \ne -3$.

    Therefore, the domain is $D=\{x\in\mathbb{R}\mid x \ne -3 \}$.

    **Step 2: Determine the range**

    Since $0$ cannot be the result of a division with a non-zero numerator,

    $\dfrac{1}{-4x -12} \ne 0$

    Multiply both sides by $-7$

    $\dfrac{-7}{-4x -12} \ne 0$

    Subtract $4$ on both sides

    $\begin{aligned} \dfrac{-7}{-4x -12} -4 &\ne -4\\ f(x) &\ne -4 \end{aligned}$

    Therefore, the range is $R=\{y\in\mathbb{R}\mid y \ne -4 \}$.

### Example 4

!!! info ""

    Determine the domain of $f(x)=\dfrac{4}{3x^2+6x-45}$.

??? success "Solution"

    To determine the domain, ensure there is no division by zero:

    $3x^2+6x-45\ne0$

    As with quadratic equations, this inequality can be solved by factoring or by using the quadratic formula. Proceeding by factoring,

    $\begin{aligned} 3x^2+6x-45 &\ne 0\\ 3(x^2+2x-15) &\ne 0\\ 3(x+5)(x-3) &\ne 0\\ x &\ne -5,~3 \end{aligned}$

    Therefore, the domain is $D=\{x\in\mathbb{R} \mid x\ne-5,~3\}$.

    !!! info ""

        Did You Know?

        Some authors use the term "inequation" to refer to a relationship between values that involve any of the symbols: $\lt$, $\le$, $\ne$, $\ge$, or $\gt$. We have used the term "inequality" for such relationships.

### Check Your Understanding 3

#### Question

Determine the domain of $f(x)=\dfrac{2}{2x^2+28x+90}$.

??? success "Answer"

    The domain is $D=\{x\in\mathbb{R} \mid x\ne-5,{-9}\}$.

    **Feedback**

    To determine the domain, ensure there is no division by zero:

    $2x^2 + 28x +90 \ne0$

    As with quadratic equations, this inequality can be solved by factoring or by using the quadratic formula; we proceed by factoring.

    Factor out the common factor.

    $2(x^2 + 14x + 45) \ne 0$

    Determine two integers with a sum $14$ and a product $45$.

    $2(x+9)(x+5) \ne 0$

    Solve for $x$.

    $x\ne-5,~ x\ne-9$

    Therefore, the domain is $D=\{x\in\mathbb{R} \mid x\ne-5,{-9}\}$.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   When calculating the domain of a square root function, write and solve an inequality based on the fact that the radicand must be non-negative.

    -   When calculating the domain of a rational function, write and solve an inequality based on the fact that division by zero is undefined.

    -   When calculating the range of either a square root function or a rational function, follow these steps:

        <!-- -->

        -   Write an inequality using the fact that

            <!-- -->

            -   the output of a square root is greater than or equal to $0$, or
            -   the output of division can never equal $0$ (for a non-zero numerator).

        -   Manipulate the inequality until one side is equal to the function.

### Take It With You

Determine the domain and range of $f(x)=\dfrac{3}{\sqrt{7x+21}}$.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Domain and Range of Square Root Functions.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Domain and Range of Rational Functions.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Domain and Range of Rational Functions.

## Exercises

1.  Determine the domain and range for each function.

    <!-- -->

    a.  $f(x)=\sqrt{x-5}$
    b.  $g(x)=\sqrt{1-x}$
    c.  $h(x)=-3 \sqrt{2x+1}-9$

2.  The cost, $C(p)$, in dollars, to manufacture an automobile part is given by $C(p)=\sqrt{3p-15}+2$, where $p$ is the retail price in dollars.

    <!-- -->

    a.  For the function $C(p)$, as $p$ increases so does $C(p)$. Give one reason why this is reasonable.
    b.  Determine the domain.
    c.  Determine the range.
    d.  If the retail price is $\$8$, what is the cost to manufacture the part?
    e.  If the cost to manufacture the part is $\$10$, what will be the retail price?
    f.  Studies show that the maximum viable retail price for this part is $\$53$. State the new domain and range of this function.

3.  The right angle triangle shown has a hypotenuse of $10$ cm and a horizontal leg length of $x$ cm.

    ![](../../../assets/cemc/introduction-to-functions/c3739ee5-Q3.svg)

    Let $f(x)$ be the length of the vertical leg.

    <!-- -->

    a.  Determine an expression for $f(x)$.
    b.  Determine the domain and range of $f(x)$ and interpret these values in the context of the given triangle.

4.  Determine the domain and range of each function.

    <!-- -->

    a.  $f(x)=\dfrac{4}{3x-9}+1$
    b.  $g(x)=\dfrac{3}{5-x}-6$
    c.  $h(x)=\dfrac{-2}{5x-100}-8$

5.  Determine the domain of each function.

    <!-- -->

    a.  $f(x)=\dfrac{2}{x^2+x-12}$
    b.  $g(x)=\dfrac{-5}{x^2+4}+3$
    c.  $h(x)=\dfrac{-1}{x^2-36}-7$

6.  Determine the domain and range of $f(x)=\dfrac{-3}{\sqrt{x+5}}+4$.

7.  Determine the domain of each function.

    <!-- -->

    a.  $f(x)=\sqrt{x^2-9}$
    b.  $g(x)=\sqrt{x^2+9}$

8.  Determine the domain of $f(x) = \dfrac{1}{\sqrt{x^2+4x+3}}$.

??? success "Answers"

    1.  <!-- -->

        a.  $D=\{x \in \mathbb{R} \mid x \ge 5\}$; $R=\{y \in \mathbb{R} \mid y \ge 0 \}$
        b.  $D=\{x \in \mathbb{R} \mid x \le 1\}$; $R=\{y \in \mathbb{R} \mid y \ge 0 \}$
        c.  $D=\left\{x \in \mathbb{R} \mid x \ge -\dfrac12 \right\}$; $R=\{y \in \mathbb{R} \mid y \le -9 \}$

    2.  <!-- -->

        a.  Answers may vary; one possible explanation: higher quality parts will cost more to produce and can be sold for a higher price.
        b.  $D = \{p \in \mathbb{R} \mid p \ge 5\}$
        c.  $R=\{y\in \mathbb{R} \mid y \ge 2 \}$
        d.  The cost will be $\$5$.
        e.  The retail price will be $\$26.33$.
        f.  The new domain is $\{ p \in \mathbb{R} \mid 5 \le p \le 53 \}$; the new range is $\{y \in \mathbb{R} \mid 2 \le y \le 14\}$.

    3.  <!-- -->

        a.  $f(x)=\sqrt{100-x^2}$
        b.  $D=\{x \in \mathbb{R} \mid 0 \lt x \lt 10\}$; $R=\{y \in \mathbb{R}\mid 0 \lt y \lt 10 \}$; the domain lists all possible lengths of the horizontal leg and the range lists all possible lengths of the vertical leg. To be able to form a triangle, we require statements like $x \lt 10$ rather than $x \le 10$ and we require positive lengths.

    4.  <!-- -->

        a.  $D = \{x \in \mathbb{R} \mid x \ne 3\}$; $R=\{y \in \mathbb{R} \mid y \ne 1 \}$
        b.  $D = \{x \in \mathbb{R} \mid x \ne 5\}$; $R=\{y \in \mathbb{R} \mid y \ne -6 \}$
        c.  $D = \{x \in \mathbb{R} \mid x \ne 20\}$; $R=\{y \in \mathbb{R} \mid y \ne -8 \}$

    5.  <!-- -->

        a.  $D = \{x \in \mathbb{R} \mid x \ne -4,3\}$
        b.  $D = R$
        c.  $D = \{x \in \mathbb{R} \mid x \ne \pm6\}$

    6.  $D=\{x \in \mathbb {R} \mid x \gt -5 \}$; $R=\{y \in \mathbb{R} \mid y \lt 4 \}$

    7.  <!-- -->

        a.  $D=\{x \in \mathbb{R} \mid x \le -3 \text { or } x \ge 3 \}$
        b.  $D= R$

    8.  $D = \{ x \in \mathbb{R} \mid x \lt -3 \text{ or } x \gt -1 \}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  One reason that it is reasonable for $C(p)$ to increase as $p$ increases is that the manufacturer can charge more (higher $p$) if they have upgraded the part in some way (higher $C(p)$). For instance, a more expensive (and more effective) material might be used for the windshield wipers, which will allow them to be sold for a higher price.

        b.  The domain is the set of all possible input values into the function.

            We recall that the square root function is defined for real numbers only when the input is non-negative.

            Thus, the domain is given by:

            $\begin{aligned} 3p-15 &\ge 0\\ 3p & \ge 15\\ p & \ge 5 \end{aligned}$

            Therefore, the domain is $D = \{p \in \mathbb{R} \mid p \ge 5\}$ so that the minimum retail price is $\$5$.

        c.  The range is the set of all possible output values of the function.

            We recall that the output of a square root is always non-negative.

            In particular, $\sqrt{3p-15} \ge 0$.

            We rearrange this inequality until the left side is $C(p)$:

            $\begin{aligned} \sqrt{3p-15} &\ge 0\\ \sqrt{3p-15} +2 &\ge 2\\ C(p) &\ge 2 \end{aligned}$

            Therefore, the range is $R=\{y\in \mathbb{R} \mid y \ge 2 \}$ so that the minimum cost is $\$2$.

        d.  We determine $C(8)$:

            $\begin{aligned} C(p) &= \sqrt{3p-15} +2 \\ C(8) &=\sqrt{3(8)-15} +2 \\ &= \sqrt{9}+2\\ &= 5 \end{aligned}$

            Therefore, if the retail price is $\$8$, the cost is $\$5$.

        e.  We determine $p$ such that $C(p)=10$:

            $\begin{aligned} C(p) &= \sqrt{3p-15} +2 \\ 10 &=\sqrt{3p-15} +2 \\ 8 &= \sqrt{3p-15}\\ 64 &= 3p-15\\ 3p &= 79\\ p &= \dfrac{79}{3}\\ &\approx 26.33 \end{aligned}$

            Therefore, if the cost to manufacture the part is $\$10$, the retail price will be $\$26.33$.

        f.  The new domain is all retail prices from the minimum price of $\$5$ (found previously) to the maximum price of $\$53$ (given in the question).

            Therefore, the new domain is $\{ p \in \mathbb{R} \mid 5 \le p \le 53 \}$.

            The new range is all costs from the minimum cost of $\$2$ (found previously) to the maximum cost, $C(53)$:

            $\begin{aligned} C(p) &= \sqrt{3p-15}+2\\ C(53) &= \sqrt{3(53)-15}+2\\ &= \sqrt{144}+2\\ &= 14 \end{aligned}$

            Therefore, the new range is $\{y \in \mathbb{R} \mid 2 \le y \le 14\}$.

    3.  There is no solution provided for this question.

    4.  For each question part, we follow these strategies:

        <!-- -->

        1.  The domain is the set of all possible input values into the function. We will write and solve an inequality that will ensure that there will be no division by zero.
        2.  The range is the set of all possible output values of the function. We will use the fact that $0$ cannot be the result of a division with a non-zero numerator.

        <!-- -->

        a.  The domain is given by:

            $\begin{aligned} 3x-9 &\ne 0\\ 3x & \ne 9\\ x & \ne 3 \end{aligned}$

            Therefore, the domain is $D = \{x \in \mathbb{R} \mid x \ne 3\}$.

            We determine the range as follows:

            $\begin{aligned} \dfrac{1}{3x-9} &\ne 0\\ \dfrac{4}{3x-9} &\ne 0\\ \dfrac{4}{3x-9} +1 &\ne 1\\ f(x) &\ne 1\\ \end{aligned}$

            Therefore, the range is $R=\{y \in \mathbb{R} \mid y \ne 1 \}$.

        b.  The domain is given by:

            $\begin{aligned} 5-x &\ne 0\\ x & \ne 5\\ \end{aligned}$

            Therefore, the domain is $D = \{x \in \mathbb{R} \mid x \ne 5\}$.

            We determine the range as follows:

            $\begin{aligned} \dfrac{1}{5-x} &\ne 0\\ \dfrac{3}{5-x} &\ne 0\\ \dfrac{3}{5-x} - 6 &\ne -6\\ g(x) &\ne -6\\ \end{aligned}$

            Therefore, the range is $R=\{y \in \mathbb{R} \mid y \ne -6 \}$.

        c.  The domain is given by:

            $\begin{aligned} 5x-100 &\ne 0\\ 5x & \ne 100\\ x & \ne 20 \end{aligned}$

            Therefore, the domain is $D = \{x \in \mathbb{R} \mid x \ne 20\}$.

            We determine the range as follows:

            $\begin{aligned} \dfrac{1}{5x-100} &\ne 0\\ \dfrac{-2}{5x-100} &\ne 0\\ \dfrac{-2}{5x-100} -8 &\ne -8\\ h(x) &\ne -8\\ \end{aligned}$

            Therefore, the range is $R=\{y \in \mathbb{R} \mid y \ne -8 \}$.

    5.  There is no solution provided for this question.

    6.  **Domain**

        The domain is the set of all possible input values into the function.

        There are two conditions that must be satisfied for this function:

        <!-- -->

        1.  Since $x+5$ is the input into a square root function, we need to ensure that $x+5 \ge 0$.
        2.  Further, since $\sqrt{x+5}$ is in a denominator, we need to ensure that $\sqrt{x+5} \ne 0$. This is equivalent to $x+5 \ne 0$.

        These two conditions are satisfied by the inequality $x+5 \gt 0$, or $x \gt -5$.

        Therefore, the domain is $D=\{x \in \mathbb {R} \mid x \gt -5 \}$.

        **Range**

        The range is the set of all possible output values of the function.

        There are two facts that will help us:

        <!-- -->

        1.  The ouput of a square root function is always non-negative.
        2.  The output of a division with a non-zero numerator cannot be $0$.

        Therefore, $\dfrac{1}{\sqrt{x+5}} \gt 0$, so that:

        $\begin{aligned} \dfrac{1}{\sqrt{x+5}} &\gt 0\\ \dfrac{-3}{\sqrt{x+5}} &\lt 0\\ \dfrac{-3}{\sqrt{x+5}} +4 &\lt 4\\ f(x) &\lt 4\\ \end{aligned}$

        Therefore, the range is $R=\{y \in \mathbb{R} \mid y \lt 4 \}$.

        A graph of $y=f(x)$ confirms our findings:

        ![A graph of y = f of x, with vertical asymptote x = negative 5 and horizontal asymptote y = 4. The function lies to the right of the vertical asymptote and below the horizontal asymptote.](../../../assets/cemc/introduction-to-functions/6a3b62a0-Q6.svg)

    7.  There is no solution provided for this question.

    8.  The domain is the set of all possible input values into the function.

        There are two conditions that must be satisfied for this function:

        <!-- -->

        1.  Since $x^2+4x+3$ is the input into a square root function, we need to ensure that $x^2 +4x+3 \ge 0$.
        2.  Further, since $\sqrt{x^2+4x+3}$ is in a denominator, we need to ensure that $\sqrt{x^2+4x+3} \ne 0$. This is equivalent to $x^2+4x+3 \ne 0$.

        These two conditions are equivalent to the single condition $x^2 +4x+3 \gt 0$.

        We determine the $x$-values that satisfy these two conditions by considering the graph of $y=x^2+4x+3$.

        The factored form of $y=x^2+4x+3$ is $y=(x+3)(x+1)$ so that the graph has the following properties:

        <!-- -->

        -   The zeros are $-3$ and $-1$.

        -   The axis of symmetry, which is halfway between the zeros, is $x=-2$.

        -   The $y$-coordinate of the vertex is given by

            $\begin{aligned} y &= x^2+4x+3\\ y_\text{vertex} &= (-2)^2+4(-2)+3\\ &= -1 \end{aligned}$

        -   The vertex is $(-2,-1)$.

        Therefore, we arrive at the following graph of $y=x^2+4x+3$:

        ![](../../../assets/cemc/introduction-to-functions/edd2c7cd-Q8-1.svg)

        To determine the domain of $f(x)=\dfrac{1}{\sqrt{x^2+4x+3}}$, we require the values of $x$ such that $x^2 +4x+3 \gt 0$. From the graph of $y=x^2+4x+3$, these values are $x \lt -3$ or $x \gt -1$.

        Therefore, the domain is $D = \{ x \in \mathbb{R} \mid x \lt -3 \text{ or } x \gt -1 \}$.

        A graph of $y=f(x)$ confirms our findings:

        ![](../../../assets/cemc/introduction-to-functions/23452542-Q8-2.svg)
