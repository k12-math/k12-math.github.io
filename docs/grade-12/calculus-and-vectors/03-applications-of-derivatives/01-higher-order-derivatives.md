---
title: "Higher Order Derivatives"
source: "https://courseware.cemc.uwaterloo.ca/11/21/assignments/95"
course: "Calculus and Vectors"
---

# Higher Order Derivatives

## Lesson Part 1

### Instantaneous Rate of Change

So far, we have seen that the value of the derivative, $f'(x)$, gives us the instantaneous rate of change of a function, $f(x)$, at a point.

It is represented graphically by the slope of the tangent line to the curve, $y=f(x)$, at that point.

Let's move, from left to right, along the graph of $f(x)=x^3+x^2-5x+3$ and describe how the slope of the tangent line changes as we progress along the curve.

![The positive cubic function f of x which has one maximum and one minimum.](../../../assets/cemc/calculus-and-vectors/53647da5-0.png)

**Image Description:** The function, $f(x)=x^3+x^2-5x+3$, has points labelled at the following $x$-values:

<!-- -->

1.  $A$ at $x=-3$: an $x$-intercept
2.  $B$ at $x=-2$: a point just before the local maximum
3.  $C$ at $x=-1$: a point just after the maximum and before the local minimum
4.  $D$ at $x=0$: the $y$-intercept just before the local minimum
5.  $E$ at $x=1$: the local minimum, also an $x$-intercept
6.  $F$ at $x=2$: a point just after the local minimum

At point $A$, the tangent line has a steep, positive slope.

As we move the point of tangency from $A$ to $B$, we see that the slope of the tangent line remains positive, but becomes less positive as the slope of the tangent line becomes less steep.

![](../../../assets/cemc/calculus-and-vectors/3d23148d-5.png)

As we move the point of tangency from $B$ to $C$, we see that the slope of the tangent line continues to become less steep.

At some point between $B$ and $C$, the tangent line is horizontal and has a slope of $0$.

After this point, the slope of the tangent line becomes negative and begins to increase in steepness. In other words, the slope of the tangent line becomes a larger negative value.

![](../../../assets/cemc/calculus-and-vectors/8d7181d1-10.png)

At point $C$, the slope of the tangent line is negative.

As we move from $C$ to $D$, we see that the slope of the tangent line remains negative and the slope becomes steeper.

At point $D$, the slope of the tangent line is still negative; however, it becomes much steeper.

![](../../../assets/cemc/calculus-and-vectors/09103aa9-15.png)

As we move from $D$ to $E$, we see that the slope of the tangent line remains negative and the slope becomes less steep. In other words, the slope becomes a smaller negative value.

![](../../../assets/cemc/calculus-and-vectors/745b2de1-20.png)

At point $E$, the tangent line is horizontal and its slope is $0$.

![](../../../assets/cemc/calculus-and-vectors/adb43fc6-21.png)

It is interesting to note that point $E$ is also a local minimum value of $f(x)$.

As we move from point $E$ to point $F$, we see that the slope of the tangent line is positive and and becomes steeper as we progress along the curve.

![](../../../assets/cemc/calculus-and-vectors/e7d5d12c-26.png)

Throughout the graph, the slope of the tangent line is continually changing and continually.

![On the function, we show the six tangent lines corresponding to the six different points A through F.](../../../assets/cemc/calculus-and-vectors/aa94ce8b-27.png)

We can describe this change as the rate of change of the slope of the tangent.

To determine how the slope of the tangent is changing, we differentiate the derivative function $f'(x)$.

If $f'(x)$ is differentiable, then the derivative of the derivative function can be found.

This is known as the second derivative of $f(x)$, and is denoted in function notation as $f''(x)$. This is read as "$f$ double prime of $x$." In Leibniz notation, the second derivative is denoted as

$$
\dfrac{d^2 y}{dx^2} = \dfrac{d^2 [f(x)]}{dx^2}
$$

## Lesson Part 2

### Second Derivatives

#### Example 1

Find the second derivative of $f(x) = x^4+3x^2 - 5\sqrt{x}$.

??? success "Solution"

    In order to find the second derivative, we must first find the first derivative.

    In order to differentiate this expression, let's use rational exponents. We can write this function as $f(x) = x^4+3x^2 - 5x^{\frac{1}{2}}$.

    The first derivative is

    $$
    f'(x) = 4x^3+6x - \dfrac{5}{2}x^{-\frac{1}{2}}
    $$

    You may be tempted at this point to change that rational exponent back into its radical form. However, it will be easier to now find the second derivative if we leave the first derivative in its current state.

    The second derivative is found by differentiating the first derivative function, so

    $$
    \begin{align*}f''(x) &= 12x^2+6 + \dfrac{5}{4}x^{-\frac{3}{2}} \\ & = 12x^2+6 + \dfrac{5}{4x^{\frac{3}{2}}} \\ & = 12x^2+6 + \dfrac{5}{4\sqrt{x^3}} \end{align*}
    $$

    Notice we rewrote the rational exponent into its radical form.

##### Check Your Understanding A

###### Question

Find $f'(x)$ and $f''(x)$ for $f(x)=4 x^7+4 x^5+5 x^4-4 x^3$.

??? success "Answer"

    $f'(x)=28 x^6+20 x^4+20 x^3-12 x^2$

    $f''(x)=168 x^5+80 x^3+60 x^2-24 x$

    **Feedback**

    Using the differentiation rules, we find

    $f'(x)=28 x^6+20 x^4+20 x^3-12 x^2$.

    Differentiating the above expression for $f'(x)$ gives

    $f''(x)=168 x^5+80 x^3+60 x^2-24 x$.

#### Example 2

Now try the following example, and then we will take up its solution.

Find $\dfrac{d^2 y}{d x^2}$ given that $y = \dfrac{5x - 3}{2x}$.

??? success "Solution"

    In this case, we're asked to find the second derivative of a function with a quotient. So to differentiate this expression, we must apply the quotient rule.

    Using the quotient rule and simplifying, the first derivative is

    $$
    \begin{align*}\dfrac{dy}{dx} & = \dfrac{5(2x) - (5x - 3)(2)}{(2x)^2} \\ & = \dfrac{10x - 10x + 6}{4x^2} \\ & = \dfrac{6}{4x^2} \\ & = \dfrac{3}{2x^2}\end{align*}
    $$

    Now that we have an expression for the first derivative, $\dfrac{dy}{dx} = \dfrac{3}{2}x^{-2}$, let's differentiate again to find the second derivative.

    In this case, we will use a negative exponent to help us differentiate the expression.

    $$
    \begin{align*}\dfrac{d^2y}{dx^2} & = \dfrac{3}{2}(-2)x^{-3} \\ & = -3x^{-3} \\ & = \dfrac{-3}{x^3} \end{align*}
    $$

    After simplifying, we see that the second derivative of our original function is $\dfrac{d^2y}{dx^2}=-\dfrac{3}{x^3}$.

    Try the following example and then we will look at its solution.

##### Check Your Understanding B

###### Question

Find the second derivative of $g(x)=\dfrac{x-3}{-x-2}$.

??? success "Answer"

    $\frac{d^2}{d x^2} g(x)=\dfrac{10}{(x+2)^3}$

    **Feedback**

    Since $g(x)=\dfrac{x-3}{-x-2}$, we find that

    $\begin{aligned} \dfrac{d}{d x} g(x) &=\dfrac{\mathrm{d}}{\mathrm{d} x}\left[\frac{x-3}{-x-2}\right] \\ &=-\dfrac{5}{(x+2)^2} \end{aligned}$

    using either the quotient rule or the product rule.

    Therefore,

    $\begin{aligned} \dfrac{d^2}{d x^2} g(x) &=\dfrac{d}{d x} \dfrac{d}{d x} g(x) \\ &=\dfrac{d}{d x}\left[-\dfrac{5}{(x+2)^2}\right] \\ &=\dfrac{10}{(x+2)^3} \end{aligned}$

    by the power rule and the chain rule.

#### Example 3

Find $f''(x)$ if $f(x) = (4x^3+3x^2)^7$.

??? success "Solution"

    In order to differentiate this function, we must first find the derivative by applying chain rule.

    $$
    f'(x) = 7(4x^3+3x^2)^6(12x^2+6x)
    $$

    Removing a common factor of $6$ from the binomial $(12x^2+6x)$ and rearranging the terms, we have

    $$
    7(4x^3+3x^2)^6(12x^2+6x) = 42(2x^2+x)(4x^3+3x^2)^6
    $$

    Now that we have the first derivative function, we will find the second derivative. Before we start to differentiate, please remember that the $42$ is a common multiple. And when we differentiate an expression that contains a common multiple, the common multiple just remains.

    Now let's focus on differentiating the two binomial expressions, $(2x^2+x)(4x^3+3x^2)^6$, that are being multiplied together. Here there is a product, so we must apply product rule. But we also notice that one of the binomials has an exponent of $6$ applied to it. And therefore, we must also apply chain rule.

    We differentiate the first term, $(2x^2+x)$. Then we multiply by the second binomial expression, $(4x^3+3x^2)^6$.

    To this, we are going to add the first binomial expression, $(2x^2+x)$, times the derivative of the second binomial expression, $(4x^3+3x^2)^6$. Now, again, we need to apply chain rule when we are differentiating this expression, since it has an exponent of $6$ applied to the binomial.

    Putting this all together, we have

    $$
    f''(x) = 42[\underbrace{(4x+1)}_{\frac{d}{dx}\Big(2x^2+2\Big)}(4x^3+3x^2)^6+(2x^2+x)\underbrace{(6)(4x^3+3x^2)^5(12x^2+6x)}_{\frac{d}{dx}\Big((4x^3+3x^2)^6\Big)}]
    $$

    Look at the expression within the square brackets:

    $$
    (4x+1)(4x^3+3x^2)^6 + (2x^2+x)(6)(4x^3+3x^2)^5(12x^2+6x)
    $$

    We notice that the binomial $(4x^3+3x^2)$ is common to both terms. In the first term, this binomial is raised to the exponent $6$. In the second term, this binomial is raised to the exponent $5$. So we can remove $(4x^3+3x^2)$ to an exponent of $5$ from both terms.

    $$
    f''(x) = 42(4x^3+3x^2)^5[(4x+1)(4x^3+3x^2)+6(2x^2+x)(12x^2+6x)]
    $$

    Removing this expression greatly reduces the amount of simplification that we need to do within the square set of brackets: $(4x+1)(4x^3+3x^2)+6(2x^2+x)(12x^2+6x)$. Now let's multiply and simplify the expression in the square brackets to arrive at a function for the second derivative.

    $$
    f''(x)= 42x^2(4x^3+3x^2)^5(160x^2+160x+39)
    $$

    In summary, we have

    $$
    \begin{align*}f''(x) &= 42[(4x+1)(4x^3+3x^2)^6+(2x^2+x)(6)(4x^3+3x^2)^5(12x^2+6x)] \\ & = 42(4x^3+3x^2)^5[(4x+1)(4x^3+3x^2)+6(2x^2+x)(12x^2+6x)] \\ & = 42(4x^3+3x^2)^5(16x^4+16x^3+3x^2+144x^4+144x^3+36x^2) \\ & = 42(4x^3+3x^2)^5(160x^4+160x^3+39x^2) \\ & = 42x^2(4x^3+3x^2)^5(160x^2+160x+39)\end{align*}
    $$

#### Check Your Understanding C

##### Question

Find $f''(1)$ given that $f^{\prime}(x)=(-2 x+2)^2\left(5 x^2+5\right)$.

??? success "Answer"

    $f''(1)=0$

    **Feedback**

    Since $f^{\prime}(x)=(-2 x+2)^2\left(5 x^2+5\right)$, we differentiate this expression using the product rule and the chain rule to get:

    $\begin{aligned} f^{\prime \prime}(x) &=-4(-2 x+2)\left(5 x^2+5\right)+10(-2 x+2)^2 x \\ &=80 x^3-120 x^2+80 x-40 \end{aligned}$

    Substituting $x=1$ into the above expression gives

    $\begin{aligned} f^{\prime \prime}(1) &=80\{1\}^3-120\{1\}^2+80\{1\}-40 \\ &=0 \end{aligned}$

    Note that you do not need to expand or simplify the expression for the second derivative (as is done above) before substituting the given $x$-value.

    You can substitute $x=1$ directly into the factored form produced by the product rule.

## Lesson Part 3

### Third Derivatives

We have seen that the second derivative of $f(x)$ is found by taking the derivative of $f(x)$ twice.

This can be extended further if $f''(x)$ is differentiable; taking the derivative of $f''(x)$ gives the third derivative of $f(x)$.

If the third derivative is differentiable, we can continue to differentiate this expression to give us the fourth derivative and so on.

We denote the the third derivative, in function notation, as $f'''(x)$. This is read as "f triple prime." Alternatively, we can denote this as $f^{(3)}(x)$. That is, we can also use brackets around the $3$ to show that we have differentiated $f(x)$ three times. Note that the brackets around the $3$ are required in $f^{(3)}(x)$.

In Leibniz notation, the third derivative is denoted as shown.

$$
\dfrac{d^3 y}{d x^3} \text{ or } \dfrac{d^3 [f(x)]}{dx^3}
$$

In general, if the derivatives remain differentiable, the $n^{th}$ derivative of $f(x)$ is found by taking its derivative $n$ times, and is denoted $f^{(n)}(x)$.

### Check Your Understanding D

#### Question

Which of the following functions have $f^{(3)}(x)=0$ for all $x$?

<!-- -->

-   $f(x)=\dfrac{5}{\sqrt{x}}$
-   $f(x)=4$
-   $f(x)=5 x+3$
-   $f(x)=x^5$
-   $f(x)=\dfrac{x^3-x^2}{x}$
-   $f(x)=5 x^2$
-   $f(x)=x^3-2$
-   $f(x)=\sqrt{2} x^4+x$

??? success "Answer"

    <!-- -->

    -   $f(x)=4$
    -   $f(x)=5 x+3$
    -   $f(x)=\dfrac{x^3-x^2}{x}$
    -   $f(x)=5 x^2$

    **Feedback**

    By the power rule,

    $\begin{aligned} \frac{d}{d x}\left(x^r\right) &=r x^{r-1} \\ \frac{d^2}{d x^2}\left(x^r\right) &=(r-1) r x^{r-2} \\ \frac{d^3}{d x^3}\left(x^r\right) &=(r-2)(r-1) r x^{r-3} \end{aligned}$

    This last expression is zero if and only if $r=0$, $r=1$, or $r=2$.

    Therefore $f^{(3)}(x)=0$ if and only if the powers of $x$ appearing in $f$ are among $x^0=1$, $x^1=1$, and $x^2$.

    Exactly four of the given functions have this property:

    <!-- -->

    -   $f(x)=\dfrac{x^3-x^2}{x}$,
    -   $f(x)=5 x^2$,
    -   $f(x)=5 x+3$, and
    -   $f(x)=4$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 03 |
| Lesson Part 2: Check Your Understanding C | Question 05—Version 1 |
| Lesson Part 3: Check Your Understanding D | Question 04 |

## Review

### Question 01

Find $f'(x)$ and $f''(x)$ for $f(x)=4 x^7+4 x^5+5 x^4-4 x^3$.

??? success "Answer"

    $f'(x)=28 x^6+20 x^4+20 x^3-12 x^2$

    $f''(x)=168 x^5+80 x^3+60 x^2-24 x$

    **Feedback**

    Using the differentiation rules, we find

    $f'(x)=28 x^6+20 x^4+20 x^3-12 x^2$.

    Differentiating the above expression for $f'(x)$ gives

    $f''(x)=168 x^5+80 x^3+60 x^2-24 x$.

### Question 02

Find $\dfrac{d^2 y}{d x^2}$ at $x=1$ where $y=2 x^4+5 x^3-4$.

??? success "Answer"

    $\left.\dfrac{d^2 y}{d x^2}\right|_{x=1}=54$

    **Feedback**

    Since $y=2 x^4+5 x^3-4$, $\dfrac{d y}{d x}=8 x^3+15 x^2$.

    Therefore,

    $\begin{aligned} \dfrac{d^2 y}{d x^2} &=\dfrac{d}{d x}\left(\dfrac{d y}{d x}\right) \\ &=\dfrac{d}{d x}\left[8 x^3+15 x^2\right] \\ &=24 x^2+30 x \end{aligned}$

    Substituting $x=1$ into the above expression gives

    $\begin{aligned} \left.\dfrac{d^2 y}{d x^2}\right|_{x=1} &=24\{1\}^2+30\{1\} \\ &=54 \end{aligned}$

### Question 03

Find the second derivative of $g(x)=\dfrac{x-3}{-x-2}$.

??? success "Answer"

    $\dfrac{d^2}{d x^2} g(x)=\dfrac{10}{(x+2)^3}$

    **Feedback**

    Since $g(x)=\dfrac{x-3}{-x-2}$, we find that

    $\begin{aligned} \dfrac{d}{d x} g(x) &=\dfrac{\mathrm{d}}{\mathrm{d} x}\left[\frac{x-3}{-x-2}\right] \\ &=-\dfrac{5}{(x+2)^2} \end{aligned}$

    using either the quotient rule or the product rule.

    Therefore,

    $\begin{aligned} \dfrac{d^2}{d x^2} g(x) &=\dfrac{d}{d x} \dfrac{d}{d x} g(x) \\ &=\dfrac{d}{d x}\left[-\dfrac{5}{(x+2)^2}\right] \\ &=\dfrac{10}{(x+2)^3} \end{aligned}$

    by the power rule and the chain rule.

### Question 04

Which of the following functions have $f^{(3)}(x)=0$ for all $x$?

<!-- -->

a.  $f(x)=\dfrac{5}{\sqrt{x}}$
b.  $f(x)=4$
c.  $f(x)=5 x+3$
d.  $f(x)=x^5$
e.  $f(x)=\dfrac{x^3-x^2}{x}$
f.  $f(x)=5 x^2$
g.  $f(x)=x^3-2$
h.  $f(x)=\sqrt{2} x^4+x$

??? success "Answer"

    Functions b) $f(x)=4$, c) $f(x)=5 x+3$, e) $f(x)=\dfrac{x^3-x^2}{x}$, and f) $f(x)=5 x^2$ have $f^{(3)}(x)=0$ for all $x$.

    **Feedback**

    By the power rule,

    $\begin{aligned} \frac{d}{d x}\left(x^r\right) &=r x^{r-1} \\ \frac{d^2}{d x^2}\left(x^r\right) &=(r-1) r x^{r-2} \\ \frac{d^3}{d x^3}\left(x^r\right) &=(r-2)(r-1) r x^{r-3} \end{aligned}$

    This last expression is zero if and only if $r=0$, $r=1$, or $r=2$.

    Therefore $f^{(3)}(x)=0$ if and only if the powers of $x$ appearing in $f$ are among $x^0=1$, $x^1=1$, and $x^2$.

    Exactly four of the given functions have this property:

    <!-- -->

    -   $f(x)=\dfrac{x^3-x^2}{x}$,
    -   $f(x)=5 x^2$,
    -   $f(x)=5 x+3$, and
    -   $f(x)=4$.

### Question 05—Version 1

Find $f''(1)$ given that $f^{\prime}(x)=(-2 x+2)^2\left(5 x^2+5\right)$.

#### Answer—Version 1

$f''(1)=0$

#### Feedback—Version 1

Since $f^{\prime}(x)=(-2 x+2)^2\left(5 x^2+5\right)$, we differentiate this expression using the product rule and the chain rule to get:

$\begin{aligned} f^{\prime \prime}(x) &=-4(-2 x+2)\left(5 x^2+5\right)+10(-2 x+2)^2 x \\ &=80 x^3-120 x^2+80 x-40 \end{aligned}$

Substituting $x=1$ into the above expression gives

$\begin{aligned} f^{\prime \prime}(1) &=80\{1\}^3-120\{1\}^2+80\{1\}-40 \\ &=0 \end{aligned}$

Note that you do not need to expand or simplify the expression for the second derivative (as is done above) before substituting the given $x$-value.

You can substitute $x=1$ directly into the factored form produced by the product rule.

### Question 05—Version 2

Find $f''(4)$ given that $f^{\prime}(x)=\dfrac{-3 x+4}{-2 x+5}$.

#### Answer—Version 2

$f''(4)=-\dfrac{7}{9}$

#### Feedback—Version 2

Since $f^{\prime}(x)=\dfrac{-3 x+4}{-2 x+5}$, we differentiate this expression using the quotient rule to get:

$\begin{aligned} f^{\prime \prime}(x) &=\frac{(-2 x+5)[-3]-(-3 x+4)[-2]}{(-2 x+5)^2} \\ &=-\frac{7}{(2 x-5)^2} \end{aligned}$

Substituting $x=4$ into the above expression gives

$\begin{aligned} f^{\prime \prime}(4) &=-\frac{7}{(2\{4\}-5)^2} \\ &=-\frac{7}{9} \end{aligned}$

Note that this expression could also be differentiated using the product rule and the chain rule, instead of the quotient rule.

### Question 05—Version 3

Find $f''(-1)$ given that $f^{\prime}(x)=\dfrac{1}{(-5 x-3)^3}$.

#### Answer—Version 3

$f''(-1)=\dfrac{15}{16}$

#### Feedback—Version 3

Since $f^{\prime}(x)=\dfrac{1}{(-5 x-3)^3}$, we differentiate this expression using the power rule and the chain rule to get:

$f^{\prime \prime}(x)=\dfrac{15}{(5 x+3)^4}$

Substituting $x=-1$ into the above expression gives

$\begin{aligned} f^{\prime \prime}(-1) &=\frac{15}{(5\{-1\}+3)^4} \\ &=\frac{15}{16} \end{aligned}$

### Question 06—Version 1

Given the following table of values, find $f''(9)$ if $f^{\prime}(x)=g^{\prime}(x) h(x)$.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $g(9)$ | $g'(9)$ | $g''(9)$ | $h(9)$ | $h'(9)$ | $h''(9)$ |
| $-3$ | $-2$ | $4$ | $3$ | $-5$ | $4$ |

#### Answer—Version 1

$f''(9)=22$

#### Feedback—Version 1

Since $f^{\prime}(x)=g^{\prime}(x) h(x)$, $f''(x)$ is the derivative of the product $g^{\prime}(x) h(x)$.

By the product rule,

$f^{\prime \prime}(x)=g^{\prime \prime}(x) h(x)+g^{\prime}(x) h^{\prime}(x)$

and so

$\begin{aligned} f^{\prime \prime}(9) &=g^{\prime \prime}(9) h(9)+g^{\prime}(9) h^{\prime}(9) \\ &=\{4\}\{3\}+\{-2\}\{-5\} \\ &=22 \end{aligned}$

after substituting the values from the given table.

### Question 06—Version 2

Given the following table of values, find $f''(3)$ if $f^{\prime}(x)=\dfrac{g^{\prime}(x)}{h(x)}$.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $g(3)$ | $g'(3)$ | $g''(3)$ | $h(3)$ | $h'(3)$ | $h''(3)$ |
| $2$ | $-4$ | $4$ | $3$ | $3$ | $2$ |

#### Answer—Version 2

$f''(3)=\dfrac{8}{3}$

#### Feedback—Version 2

Since $f^{\prime}(x)=\dfrac{g^{\prime}(x)}{h(x)}$, $f''(x)$ is the derivative of the product $\dfrac{g^{\prime}(x)}{h(x)}$.

By the quotient rule,

$f^{\prime \prime}(x)=\dfrac{g^{\prime \prime}(x) h(x)-g^{\prime}(x) h^{\prime}(x)}{[h(x)]^2}$

and so

$\begin{aligned} f^{\prime \prime}(3) &=\frac{g^{\prime \prime}(3) h(3)-g^{\prime}(3) h^{\prime}(3)}{[h(3)]^2} \\ &=\frac{(\{4\}\{3\}-\{-4\}\{3\})}{[\{3\}]^2} \\ &=\frac{8}{3} \end{aligned}$

after substituting the values from the given table.

## Exercises

1.  Find $f'(x), f''(x),$ and $f'''(x)$ for the following functions.

    <!-- -->

    a.  $f(x) = (2 - 3x)^5$
    b.  $f(x) = x^{12} + 3x^4$
    c.  $f(x) = x^2 - \dfrac{1}{x}$
    d.  $f(x) = \dfrac{4}{(x - 3)^2}$

2.  Find $\dfrac{dy}{dx}$ and $\dfrac{d^2y}{dx^2}$ for the following curves:

    <!-- -->

    a.  $y = \sqrt[3]{x} - \dfrac{1}{\sqrt[3]{x^2}}$
    b.  $y=(x^2 + 2)\sqrt{x}$

3.  <!-- -->

    a.  Given $f'(x) = x^2,$ find $f''(x)$.
    b.  Given $f''(x) = 3 - \dfrac{3}{x},$ find $f'''(x)$.
    c.  Given $f^{(4)}(x) = 2x + 1,$ find $f^{(6)}(x)$.

4.  Determine the second derivative of the following functions.

    <!-- -->

    a.  $f(x) = 8x^{\frac{3}{2}}$
    b.  $f(x) = \dfrac{x}{x - 1}$
    c.  $f(x) = (x^3 + 2x)^4$

5.  Consider the function $f(x) = g(x) h(x)$. Use the product rule to generate rules for finding $f''(x)$ and $f'''(x)$.

6.  Suppose $f(x) = ax^2 + bx + c$ and $f(1) = 8, f'(1) = 3,$ and $f''(1) = -4$. Determine $a, b,$ and $c$.

7.  Find $\dfrac{d^{100}y}{dx^{100}}$ if $y = x^{99} + 3x^{66} + 2x^{33} + 1$.

8.  Develop a general formula for $f^{(n)} (x)$ if

    <!-- -->

    a.  $f(x) = \dfrac{1}{x}$
    b.  $f(x) = \dfrac{1}{3 - x}$

??? success "Answers"

    1.  <!-- -->

        a.  $\begin{aligned} f'(x) &= -15(2 - 3x)^4 \\ f''(x) &= 180(2 - 3x)^3 \\ f'''(x) &= -1620(2 - 3x)^2 \end{aligned}$
        b.  $\begin{aligned} f'(x) &= 12x^{11} + 12x^3 \\ f''(x) &= 132x^{10} + 36x^2 \\ f'''(x) &= 1320x^9 + 72x \end{aligned}$
        c.  $\begin{aligned} f'(x) &= 2x + \frac{1}{x^2} \\ f''(x) &= 2 - \frac{2}{x^3} \\ f'''(x) &= \frac{6}{x^4} \end{aligned}$
        d.  $\begin{aligned} f'(x) &= \dfrac{-8}{(x - 3)^3} \\ f''(x) &= \dfrac{24}{(x - 3)^4} \\ f'''(x) &= \dfrac{-96}{(x - 3)^5} \end{aligned}$

    2.  <!-- -->

        a.  $\begin{aligned} \dfrac{dy}{dx} \left( \sqrt[3]{x} - \dfrac{1}{\sqrt[3]{x^2}} \right) ~&= \dfrac{1}{3}x^{-\frac{2}{3}} + \dfrac{2}{3}x^{-\frac{5}{3}} \\ \dfrac{d^2y}{d^2x} \left( \sqrt[3]{x} - \dfrac{1}{\sqrt[3]{x^2}} \right) ~&= \dfrac{1}{3}\left( -\dfrac{2}{3} \right) (x^{-\frac{5}{3}}) + \dfrac{2}{3}\left( -\dfrac{5}{3} \right) x^{-\frac{8}{3}} \\ &= -\dfrac{2}{9} x^{-\frac{5}{3}} -\dfrac{10}{9}x^{-\frac{8}{3}} \end{aligned}$
        b.  $\begin{aligned} \dfrac{dy}{dx} \Big( (x^2 + 2)\sqrt{x} \Big) ~&= \dfrac{5}{2}(x^{\frac{3}{2}}) + \dfrac{1}{\sqrt{x}} \\ \dfrac{d^2y}{d^2x} \Big( (x^2 + 2)\sqrt{x} \Big) ~&= \dfrac{15}{4}(x^{\frac{1}{2}}) - \dfrac{1}{2\sqrt{x^3}}\end{aligned}$

    3.  <!-- -->

        a.  $f''(x) = 2x$
        b.  $f'''(x) = \dfrac{3}{x^2}$
        c.  $f^{(6)}(x) = 0$

    4.  <!-- -->

        a.  $f''(x) = 12 \left( \dfrac{1}{2} x^{-\frac{1}{2}} \right) = \dfrac{6}{\sqrt{x}}$
        b.  $f'' = -1(-2)(x - 1)^{-3} = \dfrac{2}{(x - 1)^3}$
        c.  $f''(x) = 12(x^3 + 2x)^2\left( 11x^4 + 16x^2 + 4 \right)$

    5.  $\begin{aligned} f''(x) ~&= g(x) h''(x) + 2h'(x)g'(x) + h(x)g''(x) \\ f'''(x) ~&= g(x) h'''(x) + 3h''(x) g'(x) + 3h'(x)g''(x) + h(x) g'''(x) \end{aligned}$

    6.  $a = -2, b = 7, c = 3$

    7.  $\dfrac{d^{100}y}{dx^{100}} = 0$ since the $100^{th}$ derivative of a polynomial of degree $99$ will be $0$.

    8.  <!-- -->

        a.  $f^{(n)} (x) = (-1)^n \dfrac{n!}{x^{n+1}}$
        b.  $f^{(n)} (x) = \dfrac{n!}{(3 - x)^{n+1}}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \frac{d}{dx} \left( \sqrt[3]{x} - \frac{1}{\sqrt[3]{x^2}} \right) &= \dfrac{d}{dx} \Big(\sqrt[3]{x}\Big) - \dfrac{d}{dx} \left(\dfrac{1}{x^{\frac{2}{3}}}\right ) \\ &= \dfrac{d}{dx} \Big(x^{\frac{1}{3}}\Big) - \dfrac{d}{dx} \Big(x^{-\frac{2}{3}}\Big) \\ &= \dfrac{1}{3}x^{-\frac{2}{3}} + \dfrac{2}{3}x^{-\frac{5}{3}} \\ \end{align*}
            $$

            $$
            \begin{align*} \dfrac{d^2}{dx^2} \left( \sqrt[3]{x} - \frac{1}{\sqrt[3]{x^2}} \right) &= \frac{d}{dx} \left( \dfrac{d}{dx} \left( \sqrt[3]{x} - \frac{1}{\sqrt[3]{x^2}} \right) \right) \\ &= \frac{d}{dx} \left( \frac{1}{3}x^{-\frac{2}{3}} + \dfrac{2}{3}x^{-\frac{5}{3}} \right) \\ &= \frac{d}{dx}\left (\frac{1}{3}x^{-\frac{2}{3}}\right ) + \frac{d}{dx}\left(\dfrac{2}{3}x^{-\frac{5}{3}}\right) \\ &= \frac{1}{3}\frac{d}{dx}\Big(x^{-\frac{2}{3}}\Big) + \dfrac{2}{3}\frac{d}{dx}\left (x^{-\frac{5}{3}}\right) \\ &= \frac{1}{3}\left( -\frac{2}{3} \right) x^{-\frac{5}{3}} + \dfrac{2}{3}\left( -\dfrac{5}{3} \right) x^{-\frac{8}{3}} \\ &= -\dfrac{2}{9} x^{-\frac{5}{3}} -\dfrac{10}{9}x^{-\frac{8}{3}} \end{align*}
            $$

        b.  We first simplify the expression:

            $$
            \begin{align*} y &= (x^2+2)\sqrt{x}\\ &=(x^2+2)x^\frac{1}{2}\\ &=x^\frac{5}{2}+2x^\frac{1}{2}\\\\ \dfrac{dy}{dx} &=\dfrac{5}{2} x^\frac{3}{2} + 2\left(\dfrac{1}{2}\right)x^{-\frac{1}{2}}\\ &= \dfrac{5}{2}x^\frac{3}{2} +\dfrac{1}{\sqrt{x}} \\\\ \dfrac{d^2}{dx^2}\Big(\frac{5}{2}x^\frac{3}{2}+x^{-\frac{1}{2}}\Big) &= \dfrac{5}{2}\left ( \dfrac{3}{2}\right) x^\frac{1}{2} + \left (-\dfrac{1}{2}\right ) x^{-\frac{3}{2}}\\ &=\dfrac{15}{4}x^\frac{1}{2} - \dfrac{1}{2\sqrt{x^3}} \end{align*}
            $$

            Note that these derivatives could also be found using the product rule instead of first simplifying the expression.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $f'(x) = 8\left( \dfrac{3}{2}x^{\frac{1}{2}} \right) = 12\sqrt{x}$\
            $f''(x) = 12 \left( \dfrac{1}{2} x^{-\frac{1}{2}} \right) = \dfrac{6}{\sqrt{x}}$

        b.  &nbsp;

            $$
            \begin{align*} f'(x) &= x(-1)(x - 1)^{-2} + (x - 1)^{-1}(1) \\ &= \frac{-x}{(x - 1)^2} + \frac{1}{x - 1} \\ &= \frac{-x}{(x - 1)^2} + \frac{x - 1}{(x - 1)^2} \\ &= \frac{-1}{(x - 1)^2} \end{align*}
            $$

            Since $f'(x) = -(x - 1)^{-2},$ we have $f'' = -1(-2)(x - 1)^{-3} = \dfrac{2}{(x - 1)^3}$.

        c.  By the chain rule, $f'(x) = 4(x^3 + 2x)^3(3x^2 + 2)$. By the chain rule and product rule,

            $$
            \begin{align*} f''(x) &= 12(x^3 + 2x)^2(3x^2 + 2)^2 + 4(x^3 + 2x)^3(6x) \\ &= 12(x^3 + 2x)^2(3x^2 + 2)^2 + 24x(x^3 + 2x)^3 \\ &= 12(x^3 + 2x)^2\Big[ (3x^2 + 2)^2 + 2x(x^3 + 2x) \Big] \\ &= 12(x^3 + 2x)^2\left[ 9x^4 + 12x^2 + 4 + 2x^4 + 4x^2 \right] \\ &= 12(x^3 + 2x)^2\left( 11x^4 + 16x^2 + 4 \right) \\ \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  We have $f(1) = a(1)^2 + b(1) + c$ so $8 = a + b + c$. Also, $f'(x) = 2ax + b$ so $3 = f'(1) = 2a(1) + b = 2a + b$, and $f''(x) = 2x$, so $-4 = f''(1) = 2a$ and $a = -2$. Substituting $a = -2$ into $3 = 2a + b$, we obtain $b = 7$; substituting these values into $8 = a + b + c$, we obtain $c = 3$. Therefore, $a = -2, b = 7, c = 3$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Note

            $$
            \begin{align*} f(x) &= x^{-1} \\ f'(x) &= -x^{-2} = -(1)x^{-2} \\ f''(x) &= 2x^{-3} = +(2)(1)x^{-3} \\ f'''(x) &= -6x^{-4} = -(3)(2)(1)x^{-4} \\ f^{(4)}(x) &= 24x^{-5} = +(4)(3)(2)(1)x^{-5} \end{align*}
            $$

            We see that $f', f'', f''', \ldots$ alternate sign and the constant in $f^{(n)}(x)$ is negative if $n$ is odd and positive if $n$ is even. The magnitude of the constant is $n(n - 1)(n - 2)\cdots(2)(1) = n!$. Therefore,

            $$
            f^{(n)} (x) = (-1)^n \dfrac{n!}{x^{n+1}}
            $$

        b.  Note

            $$
            \begin{align*} f'(x) &= -(3 - x)^{-2}(-1) = +(3 - x)^{-2} \\ f''(x) &= (-2)(3 - x)^{-3}(-1) = +(2)(1)(3 - x)^{-3} \\ f'''(x) &= (-3)(2)(1)(3 - x)^{-4}(-1) = +(3)(2)(1)(3 - x)^{-4} \\ \end{align*}
            $$

            Therefore,

            $$
            f^{(n)} (x) = \dfrac{n!}{(3 - x)^{n+1}}
            $$
