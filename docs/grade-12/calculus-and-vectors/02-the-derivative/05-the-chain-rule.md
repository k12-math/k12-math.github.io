---
title: "The Chain Rule"
source: "https://courseware.cemc.uwaterloo.ca/11/20/assignments/57"
course: "Calculus and Vectors"
---

# The Chain Rule

## Lesson Part 1

### Composite Functions

Composite functions are formed by combining one function with another.

To form a composite, one function is substituted into the input of a second function.

In function notation, if $g(x)$ and $h(x)$ are two functions, then the composite of $g$ and $h$ is the function $f(x)$ defined by

$$
f(x) = (g \circ h)(x) = \textcolor{NavyBlue}{g(}\textcolor{BrickRed}{h(x)}\textcolor{NavyBlue}{)}
$$

where $\textcolor{NavyBlue}{g(x)}$ is the outer function and $\textcolor{BrickRed}{h(x)}$ is the inner function. It is read either as $g$ composed with $h$ or as $g$ of $h(x)$.

For example, the function $f(x) = (3x^2 - 7x)^5$ may be written as the composition of two other functions.

It can be decomposed into two separate component functions: $g(x) = x^5$ and $h(x) = 3x^2 - 7x$.

**Note:**

The order of the composition is important.

The function, $f(x)$, is the composition of $g$ and $h$, which is different than the composition of $h$ and $g$.

The function $h$ composed with $g$ would be

$$
(h \circ g)(x) = h(g(x))
$$

Substituting $h(x) = 3x^2 - 7x$ into this expression

$$
(h \circ g)(x) = 3(g(x))^2 - 7(g(x))
$$

Substituting $g(x)=x^5$ into this expression

$$
\begin{align*} (h \circ g)(x) &= 3(x^5)^2 - 7(x^5) \\ &= 3x^{10} - 7x^5 \end{align*}
$$

### Differentiating Composite Functions

The next question that we have is, how do we differentiate composite functions?

Consider the function given in the example, $f(x) = (3x^2 - 7x)^5$.

It would be very time consuming and possibly even difficult to expand, simplify, and then differentiate this expression.

Instead, we will develop a method called the chain rule to differentiate composite functions.

We will use an example here to illustrate how to use the chain rule.

Observe that in the previous example, where $f(x) = (3x^2 - 7x)^5$, if we let $g(u)=u^5$ and we let $u=h(x)=3x^2-7x$, then $f(x)=g(h(x))$. We have now decomposed $f(x)$ into its two functions, its inner function and its outer function.

From previously learned differentiation rules, we know how to differentiate $g(u)$ and $h(x)$ individually, the chain rule allows us to differentiate them when they are formed into a composite function, $y=g(h(x))$.

It turns out that the derivative of the composite function, $f(x)=g(h(x))$, is the product of the derivatives of $g(u)$ and $h(x)$. That is, $f'(x)=g'(u)h'(x)$.

Consider the following derivatives as rates of change:

<!-- -->

-   $\dfrac{dy}{du}$ is the rate of change of $y$ with respect to $u$.
-   $\dfrac{du}{dx}$ is the rate of change of $u$ with respect to $x$.
-   $\dfrac{dy}{dx}$ is the rate of change of $y$ with respect to $x$.

Suppose $y$ changes $3$ times as fast as $u$, and $u$ changes $4$ times as fast as $x$. Then it makes sense that $y$ changes $3\times4=12$ times as fast as $x$.

That is, the rate of change in $y$ with respect to $x$ is equal to the product of the other two rates. This is the basis for the chain rule.

The Chain Rule

If $h(x)$ is differentiable at $x$ and $g(x)$ is differentiable at $h(x)$, then the composite function, $f(x) = g(h(x))$ or $f(x) = (g \circ h)(x)$, is differentiable at $x$ and $f'(x)$ is given by the product

$$
f'(x) = g'(h(x)) \cdot h'(x)
$$

In Leibniz notation, if $y=g(u)$ and $u=h(x)$ are both differentiable functions, then

$$
\dfrac{dy}{dx} = \left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right)
$$

**Note:**\
Before using the chain rule, it is very important to first identify the inner and outer functions that make up the composition.

## Lesson Part 2

Let's work through the following examples to familiarize ourselves with using the chain rule.

### Examples

#### Example 1

Differentiate $y = (3x^2 - 7x)^5$ using the chain rule.

??? success "Solution"

    Start by identifying the inner and outer functions.

    Since $y = (3x^2 - 7x)^5$, let the inner function be $u=3x^2 - 7x$.

    Then, in terms of $u$, the outer function is $y=u^5$.

    Now, differentiate these two equations separately.

    <!-- -->

    -   $u= 3x^2 - 7x$ implies $\dfrac{du}{dx}= 6x - 7$
    -   $y=u^5$ implies $\dfrac{dy}{du}=5u^4$
    -   $\dfrac{du}{dx}= 6x - 7$ and $\dfrac{dy}{du}=5u^4$

    Substituting $u= 3x^2 - 7x$ into $\dfrac{dy}{du}$, we have $\dfrac{dy}{du}=5(3x^2 - 7x)^4.$

    Recall the formula for the chain rule: $\dfrac{dy}{dx} = \left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right)$.

    Substitute $\dfrac{dy}{du}$ and $\dfrac{du}{dx}$, into the chain rule, to get

    $$
    \begin{align*} \dfrac{dy}{dx} &= \left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right) \\ &= (5u^4)(6x - 7) \\ &= 5(3x^2 - 7x)^4(6x - 7) \end{align*}
    $$

    Therefore, the derivative of $y = (3x^2 - 7x)^5$ is $\dfrac{dy}{dx} = 5(3x^2 - 7x)^4(6x - 7)$.

#### Check Your Understanding A

##### Question

Use the chain rule to differentiate the function $y=\left(\left(-\left(2 x^4\right)\right)-5\right)^7$. Do not expand your answer.

??? success "Answer"

    $-56\left(-2 x^4-5\right)^6 x^3$

    **Feedback**

    Since $y=\left(\left(-\left(2 x^4\right)\right)-5\right)^7$, let the inner function be $u=\left(-\left(2 x^4\right)\right)-5$. Then the outer function, in terms of $u$, is $y=u^7$.

    We have $\dfrac{d y}{d u}=\dfrac{d}{d u} u^7=7 u^6$

    and $\dfrac{d u}{d x}=\dfrac{d}{d x}\left((-2) x^4-5\right)=(-8) x^3$

    and so, by the chain rule,

    $\begin{aligned} \frac{d y}{d x} &=\left(\frac{d y}{d u}\right)\left(\frac{d u}{d x}\right) \\ &=\left(7 u^6\right)\left((-8) x^3\right) \\ &=7\left((-2) x^4-5\right)^6\left((-8) x^3\right) \end{aligned}$

    after we subsitute $u=\left(-\left(2 x^4\right)\right)-5$.

#### Example 2

Find the derivative of $f(x) = 4(3x - 2)^5 - 9$.

Try example 2 on your own and then we will discuss its solution.

??? success "Solution"

    In example 2, the function is defined in function notation.

    Recall that the formula for the chain rule, in function form, is

    $$
    f'(x)= g'(h(x)) \cdot h'(x)
    $$

    For the function $f(x)$, the inner function is $h(x)=3x-2$.

    Let $u=h(x)$. Then, the outer function is $g(u) = 4u^5 - 9$.

    Now, differentiate each equation separately.

    <!-- -->

    -   $g(u)= 4u^5 - 9$ implies $g'(u)=20u^4$
    -   $h(x)=3x-2$ implies $h'(x)= 3$

    We want to have $g'(u)$ expressed with respect to $x$. Substitute $u=h(x)$ into $g'(u)$, to get $g'(h(x)) = 20(3x - 2)^4$.

    Finally, substitute $g'(h(x))$ and $h'(x)$ into the formula for the chain rule.

    $$
    \begin{align*} f'(x) &= g'(h(x)) \cdot h'(x) \\ &= 20(3x - 2)^4 \cdot (3) \\ &= 60(3x - 2)^4 \end{align*}
    $$

    Therefore, the derivative of $f(x) = 4(3x - 2)^5 - 9$ is $f'(x) = 60(3x - 2)^4$.

#### Check Your Understanding B

##### Question

Let $h(x)=\sqrt{f(x)} g(x)$. Which of the following is the correct derivative $h$?

<!-- -->

a.  $h^{\prime}(x)=g(x)(f(x))^{\frac{3}{2}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}$
b.  $h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}}+g^{\prime}(x) \sqrt{f(x)}$
c.  $h^{\prime}(x)=\dfrac{1}{2} g^{\prime}(x) \sqrt{f(x)}+\sqrt{f^{\prime}(x)} g(x)$
d.  $h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}$

??? success "Answer"

    d\. $h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}$

    **Feedback**

    $$
    \begin{align*} \dfrac{d h}{d x} &=\dfrac{d}{d x}[g(x) \sqrt{f(x)}] \\ &=g(x) \dfrac{d}{d x}[\sqrt{f(x)}]+\sqrt{f(x)} \dfrac{d}{d x}[g(x)] \quad \text{(by the product rule)} \\ &=g(x)\left[\dfrac{1}{2 \sqrt{f(x)}} \dfrac{d}{d x}[f(x)]\right]+\sqrt{f(x)} \dfrac{d}{d x}[g(x)] \quad \text{(by the chain rule)} \end{align*}
    $$

    Hence,

    $$
    h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}
    $$

#### Example 3

What is the slope of the tangent line to the curve $y = \sqrt{3x^3 +6}$ at the point where $x = 1$?

Try example 3 now, and then we will look at its solution.

??? success "Solution"

    To determine the slope of the tangent line, we need to find the derivative of $y$ and then substitute the value of $x = 1$ into the derivative formula.

    To differentiate this expression, rather than having $y$ expressed with a radical, instead we will express it using a rational exponent.

    $$
    y = \sqrt{3x^3 +6} = (3x^3 + 6)^{\frac{1}{2}}
    $$

    We are going to try to speed things up a bit for chain rule. For this example, we will use a more condensed solution to find the derivative, but the essence of the methods of chain rule will still be here.

    Recall the formula for the chain rule: $\dfrac{dy}{dx} = \left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right)$.

    So really, to differentiate a composite function we're going to differentiate the outer function, ignoring the inner function. Then we're going to multiply by the derivative of the inner function.

    The outer function here is $y = \sqrt{u} = u^{\frac{1}{2}}$, where the inner function $u = 3x^3+6$.

    Differentiating these two functions, we have

    $$
    \dfrac{dy}{dx}= \left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right)
    $$

    Now, let's just substitute these two expressions directly into the chain rule formula.

    $$
    \begin{align*} \dfrac{dy}{dx} &= \left(\dfrac{1}{2}u^{-\frac{1}{2}}\right)(9x^2) \\ &= \left(\dfrac{1}{2\sqrt{u}}\right)(9x^2) \end{align*}
    $$

    Let's convert $\dfrac{dy}{du}$ back into its radical formand simplify this expression.

    $$
    \dfrac{dy}{dx} = \dfrac{9x^2}{2\sqrt{ 3x^3 +6}}
    $$

    Remember, we've been asked to find the slope of the tangent when $x = 1$.

    Thus, where $x=1$, the slope of the tangent is

    $$
    \begin{align*} \left. \dfrac{dy}{dx}~\right\vert_{x=1} &= \dfrac{9(1)^2}{2\sqrt{ 3(1)^3 +6}} \\ &=\dfrac{3}{2} \end{align*}
    $$

    Here, the slope of the tangent line is $\dfrac{3}{2}$.

#### Check Your Understanding C

##### Question

Find $\dfrac{d y}{d x}$ at $x=1$ where $y=\sqrt{2 x^2-x}$.

??? success "Answer"

    $\dfrac{3}{2}$

    **Feedback**

    Since $y$ is a composition of functions, we use the chain rule to differentiate:

    $\begin{aligned} \frac{d y}{d x} &=\frac{d}{d x}\left[\sqrt{2 x^2-x}\right] \\ &=\frac{d}{d x}\left[\left(2 x^2-x\right)^{\frac{1}{2}}\right] \\ &=\frac{1}{2}\left(2 x^2-x\right)^{-\frac{1}{2}} \frac{d}{d x}\left[2 x^2-x\right] \\ &=\frac{1}{2}\left(2 x^2-x\right)^{-\frac{1}{2}}(4 x-1) \\ &=\frac{4 x-1}{\left[2 \sqrt{\left(2 x^2-x\right)}\right]} \end{aligned}$

    Then

    $\begin{aligned} \left.\frac{d y}{d x}\right|_{x=1} &=\frac{4\{1\}-1}{\left[2 \sqrt{\left(2\{1\}^2-\{1\}\right)}\right]} \\ &=\frac{3}{2}. \end{aligned}$

## Lesson Part 3

### Differentiating Rational Functions with the Chain Rule

We can use the chain rule to differentiate rational expressions. Recall that we can express a fraction as a product by using a negative exponent.

A rational expression, $\dfrac{p(x)}{q(x)}$, can be written as

$$
\dfrac{p(x)}{q(x)}=p(x) \cdot \dfrac{1}{q(x)} = p(x) \cdot [q(x)]^{-1}
$$

Once written in this form, we can apply the product rule and chain rule to differentiate.

#### Example 4

Let's begin with the following example, differentiate $y = \dfrac{5}{x^2 - 7}.$

??? success "Solution"

    To differentiate this expression, let's write this expression as a product using negative exponents.

    $$
    y = \dfrac{5}{x^2 - 7}= 5(x^2 - 7)^{-1}
    $$

    In condensed form, the outer function is $y=5u^{-1}$, where the inner function is $u=x^2 - 7$.

    Differentiate these two expressions separately and substitute them into the chain rule.

    $$
    \begin{align*} \dfrac{dy}{dx} &= \left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right) \\ &= \left(-5u^{-2}\right)(2x) \\ &= \left(\dfrac{-5}{u^{2}}\right)(2x) \\ &= \dfrac{-10x}{(x^2 - 7)^2} \end{align*}
    $$

    Thus, the derivative of $y=\dfrac{5}{x^2-7}$ is $\dfrac{dy}{dx}=\dfrac{-10x}{(x^2-7)^2}$.

#### Check Your Understanding D

##### Question

Let $h(x)=f(x)(g(x))^{-1}$. Which of the following is the correct derivative of $h$?

<!-- -->

a.  $h^{\prime}(x)=\dfrac{f^{\prime}(x)}{g(x)}-\dfrac{f(x) g^{\prime}(x)}{(g(x))^2}$
b.  $h^{\prime}(x)=f^{\prime}(x) g(x)-f(x) g^{\prime}(x)$
c.  $h^{\prime}(x)=-f(x) g(x)+f^{\prime}(x)(g(x))^{-1}$
d.  $h^{\prime}(x)=\dfrac{f(x)+f^{\prime}(x)}{g^{\prime}(x)}$

??? success "Answer"

    a\. $h^{\prime}(x)=\dfrac{f^{\prime}(x)}{g(x)}-\dfrac{f(x) g^{\prime}(x)}{(g(x))^2}$

    **Feedback**

    $$
    \begin{align*} \dfrac{d h}{d x} &=\dfrac{d}{d x}\left[f(x)(g(x))^{-1}\right] \\ &=f(x) \dfrac{d}{d x}\left[(g(x))^{-1}\right]+(g(x))^{-1} \dfrac{d}{d x}[f(x)] \quad \text{(by the product rule)} \\ &=f(x)\left[-(g(x))^{-2} \dfrac{d}{d x}[g(x)]\right]+(g(x))^{-1} \dfrac{d}{d x}[f(x)] \quad \text{(by the chain rule)} \end{align*}
    $$

    Hence,

    $$
    h^{\prime}(x)=\dfrac{f^{\prime}(x)}{g(x)}-\dfrac{f(x) g^{\prime}(x)}{(g(x))^2}
    $$

    Lesson Part 4

    To conclude this module, we will look at the following, more challenging question.

### Challenge Question

Find the derivative, $f'(x)$, of $f(x) = \dfrac{x^2 - 5x}{\sqrt{9 - x^3}}$, and state the domain of $f(x)$ and $f'(x)$.

??? success "Solution"

    We can rewrite $f(x)$, using negative rational exponents, to give

    $$
    \begin{align*} f(x) &= \dfrac{x^2-5x}{\sqrt{9-x^3}} \\ &= (x^2-5x) \left (\dfrac{1}{\sqrt{9-x^3}}\right ) \\ &= (x^2-5x)\left ( 9-x^3\right )^{-\frac{1}{2}} \end{align*}
    $$

    In this case, we have a product of two functions $f(x)=p(x)\cdot q(x)$, where the function $q(x)$ is composite. So to differentiate this expression, we're going to need to use the two rules product rule and chain rule.

    Let's begin by differentiating the composite function first, then use the product rule to differentiate the entire function. Since the second function is a composite function, we will need to use chain rule.

    The composite function is $q=(9 - x^3)^{-\frac{1}{2}}$ (in condensed form, $q=u^{-\frac{1}{2}}$ where $u=9 - x^3$).

    Therefore, we have an outer function of $u^{-\frac{1}{2}}$ and an inner function of $9 - x^3$.

    As we've previously seen, we're going to differentiate these two expressions separately and then substitute them into the formula for chain rule.

    $$
    \begin{align*} q'(x) &= \left(\dfrac{dq}{du}\right)\left(\dfrac{du}{dx}\right) \\ &= \left(-\dfrac{1}{2}u^{-\frac{3}{2}}\right)(-3x^2) \\ &= \dfrac{3x^2}{2u^{\frac{3}{2}}} \\ &= \dfrac{3x^2}{2(9 - x^3)^{\frac{3}{2}}} \end{align*}
    $$

    Now that this expression has been simplified, let's substitute the expression of $x$ back in for $u$.

    Therefore, the derivative of the composite function $q(x)=\dfrac{1}{\sqrt{9 - x^3}}$ is $q'(x) =\dfrac{3x^2}{2(9 - x^3)^{\frac{3}{2}}}$.

    Recall the product rule: $f'(x) = p'(x)q(x) + p(x)q'(x)$, where $p(x)$ is the first function in our product and $q(x)$ is the second function in our product.

    We have already found $q'(x)$, so $p'(x)$ is still left to be found.

    Since $p(x)=x^2 - 5x$, therefore $p'(x)=2x - 5$.

    We now have the four parts that we need for the product rule. Substituting each of these expressions into the formula for product rule, we arrive at the derivative of $f'(x)$.

    $$
    \begin{align*} f'(x) &= p'(x)q(x) + p(x)q'(x) \\ &= (2x - 5)\left(\dfrac{1}{\sqrt{9 - x^3}}\right) + (x^2 - 5x)\left(\dfrac{3x^2}{2(9 - x^3)^{\frac{3}{2}}}\right) \\ &= \dfrac{2x - 5}{\sqrt{9 - x^3}} + \dfrac{3x^2(x^2 - 5x)}{2(9 - x^3)^{\frac{3}{2}}} \end{align*}
    $$

    Using the fact that $(9-x^3)^{\frac{3}{2}}=(9-x^3)(9-x^3)^{\frac{1}{2}}$, we can simplify these functions by finding a common denominator for both rational expressions, expanding and simplifying the numerator, collecting like terms, and arriving at the final simplified expression for $f'(x)$.

    $$
    \begin{align*} f'(x) &= \dfrac{2(2x - 5)(9-x^3)+(3x^4 - 15x^3)}{2(9 - x^3)^{\frac{3}{2}}} \\ &= \dfrac{36x-4x^4-90+10x^3+3x^4 - 15x^3}{2(9 - x^3)^{\frac{3}{2}}} \\ &= \dfrac{-x^4-5x^3+36x-90}{2(9 - x^3)^{\frac{3}{2}}} \end{align*}
    $$

    Since $\sqrt{9-x^3}$ is defined if and only if $9-x^3\geq0$, the domain of $f(x)=\dfrac{x^2-5x}{\sqrt{9-x^3}}$ is given by $9-x^3 \gt 0$ (since the denominator cannot be $0$).

    Thus, the domain is the interval defined by $x^3 \lt 9$ (i.e., $x \lt 9^{\frac{1}{3}}$) for both $f(x) = \dfrac{x^2 - 5x}{\sqrt{9 - x^3}}$ and $f'(x)= \dfrac{-x^4-5x^3+36x-90}{2(9 - x^3)^{\frac{3}{2}}}$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 04b |
| Lesson Part 2: Check Your Understanding C | Question 03 |
| Lesson Part 3: Check Your Understanding D | Question 04a—Version 1 |

## Review

### Question 01

Use the chain rule to differentiate the function $y=\left(\left(-\left(4 x^3\right)\right)-4 x^2\right)^3$. Do not expand your answer.

??? success "Answer"

    $\dfrac{dy}{dx}=3\left((-4) x^3-4 x^2\right)^2\left((-12) x^2-8 x\right)$

    **Feedback**

    Since $y=\left(\left(-\left(4 x^3\right)\right)-4 x^2\right)^3$, let the inner function be $u=\left(-\left(4 x^3\right)\right)-4 x^2$. Then the outer function, in terms of $u$, is $y=u^3$.

    We have $\dfrac{d y}{d u}=\dfrac{d}{d u} u^3=3 u^2$ and $\dfrac{d u}{d x}=\dfrac{d}{d x}\left((-4) x^3-4 x^2\right)=(-12) x^2-8 x$ and so, by the chain rule,

    $$
    \begin{align*} \frac{d y}{d x} &=\left(\frac{d y}{d u}\right)\left(\frac{d u}{d x}\right) \\ &=\left(3 u^2\right)\left((-12) x^2-8 x\right) \\ &=3\left((-4) x^3-4 x^2\right)^2\left((-12) x^2-8 x\right) \end{align*}
    $$

    after we substitute $u=\left(-\left(4 x^3\right)\right)-4 x^2$.

### Question 02

If $h(4) = 2$ and $h'(4)=-4$, then find $f'(4)$ where $f(x)=-3(h(x))^3$.

??? success "Answer"

    $f'(4)=144$

    **Feedback**

    Recall that if $f(x)=g(h(x))$ then

    $f^{\prime}(x)=g^{\prime}(h(x)) h^{\prime}(x)$

    by the chain rule (in function form).

    Here $g(u)=-3 u^3$ and so

    $g'(u)=-9 u^2$

    and hence $g'(h(x))=-9 (h(x))^2$.

    Using the formula, we have $f^{\prime}(x)=g^{\prime}(h(x)) h^{\prime}(x)=-9(h(x))^2 h^{\prime}(x)$, and so

    $\begin{aligned} f^{\prime}(4) &=-9(h(4))^2\left(h^{\prime}(4)\right) \\ &=-9(2)^2(-4) \\ &=144 \end{aligned}$

### Question 03

Find $\dfrac{d y}{d x}$ at $x=-1$ where $y=\sqrt{\left(-\left(5 x^2\right)\right)+6}$.

??? success "Answer"

    $$
    \left.\frac{d y}{d x}\right|_{x=-1}=5
    $$

    **Feedback**

    Since $y$ is a composition of functions, we use the chain rule to differentiate:

    $$
    \begin{align*} \frac{d y}{d x} &=\frac{d}{d x}\left[\sqrt{\left(-\left(5 x^2\right)\right)+6}\right] \\ &=\frac{d}{d x}\left[\left(\left(-\left(5 x^2\right)\right)+6\right)^{\frac{1}{2}}\right] \\ &=\frac{1}{2}\left(\left(-\left(5 x^2\right)\right)+6\right)^{-\frac{1}{2}} \frac{d}{d x}\left[\left(-\left(5 x^2\right)\right)+6\right] \\ &=\frac{1}{2}\left(\left(-\left(5 x^2\right)\right)+6\right)^{-\frac{1}{2}}(-(10 x)) \\ &=-5 \frac{x}{\left[\sqrt{\left(-5 x^2+6\right)}\right]} \end{align*}
    $$

    Then

    $$
    \begin{align*} \left.\frac{d y}{d x}\right|_{x=-1} &=-5 \frac{\{-1\}}{\left[\sqrt{\left(-5\{-1\}^2+6\right)}\right]} \\ &=5 \end{align*}
    $$

### Question 04—Version 1

Let $h(x)=f(x) \sqrt{g(x)}$. Which of the following is the correct derivative of $h$?

<!-- -->

a.  $h^{\prime}(x)=\dfrac{1}{2} f^{\prime}(x) \sqrt{g(x)}+\sqrt{g^{\prime}(x)} f(x)$
b.  $h^{\prime}(x)=f(x)(g(x))^{\frac{3}{2}} g^{\prime}(x)+f^{\prime}(x) \sqrt{g(x)}$
c.  $h^{\prime}(x)=\dfrac{f(x)}{2 \sqrt{g(x)}}+f^{\prime}(x) \sqrt{g(x)}$
d.  $h^{\prime}(x)=\dfrac{f(x)}{2 \sqrt{g(x)}} g^{\prime}(x)+f^{\prime}(x) \sqrt{g(x)}$

#### Answer—Version 1

d\. $h^{\prime}(x)=\dfrac{f(x)}{2 \sqrt{g(x)}} g^{\prime}(x)+f^{\prime}(x) \sqrt{g(x)}$

#### Feedback—Version 1

$$
\begin{align*} \dfrac{d h}{d x} &=\dfrac{d}{d x}[f(x) \sqrt{g(x)}] \\ &= f(x) \dfrac{d}{d x}[\sqrt{g(x)}]+\sqrt{g(x)} \dfrac{d}{d x}[f(x)] \quad \text{(by the product rule)} \\ &= f(x)\left[\dfrac{1}{2 \sqrt{g(x)}} \dfrac{d}{d x}[g(x)]\right]+\sqrt{g(x)} \dfrac{d}{d x}\left[f(x)\right] \quad \text{(by the chain rule)} \end{align*}
$$

Hence,

$h^{\prime}(x)=\dfrac{f(x)}{2 \sqrt{g(x)}} g^{\prime}(x)+f^{\prime}(x) \sqrt{g(x)}$

### Question 04—Version 2

Let $h(x)=\sqrt{f(x)} g(x)$. Which of the following is the correct derivative $h$?

<!-- -->

a.  $h^{\prime}(x)=g(x)(f(x))^{\frac{3}{2}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}$
b.  $h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}}+g^{\prime}(x) \sqrt{f(x)}$
c.  $h^{\prime}(x)=\dfrac{1}{2} g^{\prime}(x) \sqrt{f(x)}+\sqrt{f^{\prime}(x)} g(x)$
d.  $h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}$

#### Answer—Version 2

d\. $h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}$

#### Feedback—Version 2

$$
\begin{align*} \dfrac{d h}{d x} &=\dfrac{d}{d x}[g(x) \sqrt{f(x)}] \\ &=g(x) \dfrac{d}{d x}[\sqrt{f(x)}]+\sqrt{f(x)} \dfrac{d}{d x}[g(x)] \quad \text{(by the product rule)} \\ &=g(x)\left[\dfrac{1}{2 \sqrt{f(x)}} \dfrac{d}{d x}[f(x)]\right]+\sqrt{f(x)} \dfrac{d}{d x}[g(x)] \quad \text{(by the chain rule)} \end{align*}
$$

Hence,

$h^{\prime}(x)=\dfrac{g(x)}{2 \sqrt{f(x)}} f^{\prime}(x)+g^{\prime}(x) \sqrt{f(x)}$

### Question 04—Version 3

Let $h(x)=f(x)(g(x))^{-1}$. Which of the following is the correct derivative of $h$?

<!-- -->

a.  $h^{\prime}(x)=\dfrac{f^{\prime}(x)}{g(x)}-\dfrac{f(x) g^{\prime}(x)}{(g(x))^2}$
b.  $h^{\prime}(x)=f^{\prime}(x) g(x)-f(x) g^{\prime}(x)$
c.  $h^{\prime}(x)=-f(x) g(x)+f^{\prime}(x)(g(x))^{-1}$
d.  $h^{\prime}(x)=\dfrac{f(x)+f^{\prime}(x)}{g^{\prime}(x)}$

#### Answer—Version 3

a\. $h^{\prime}(x)=\dfrac{f^{\prime}(x)}{g(x)}-\dfrac{f(x) g^{\prime}(x)}{(g(x))^2}$

#### Feedback—Version 3

$$
\begin{align*} \dfrac{d h}{d x} &=\dfrac{d}{d x}\left[f(x)(g(x))^{-1}\right] \\ &=f(x) \dfrac{d}{d x}\left[(g(x))^{-1}\right]+(g(x))^{-1} \dfrac{d}{d x}[f(x)] \quad \text{(by the product rule)} \\ &=f(x)\left[-(g(x))^{-2} \dfrac{d}{d x}[g(x)]\right]+(g(x))^{-1} \dfrac{d}{d x}[f(x)] \quad \text{(by the chain rule)} \end{align*}
$$

Hence,

$h^{\prime}(x)=\dfrac{f^{\prime}(x)}{g(x)}-\dfrac{f(x) g^{\prime}(x)}{(g(x))^2}$

## Exercises

1.  Use the chain rule to differentiate the following functions.

    <!-- -->

    a.  $g(x) = (x^2 - 1)^3$
    b.  $f(x) = \dfrac{1}{(3x - 2)^2}$
    c.  $h(t) = \sqrt{t^3 - 2t^2 +2}$
    d.  $f(s) = (3s^2 - 4s + 1)^{\frac{3}{2}}$

2.  Find $f'(x)$ and $f'(c)$ for each of the following.

    <!-- -->

    a.  $f(x) = (3x^2 + x - 4)^3,\ c = 0$
    b.  $f(x) = \dfrac{1}{(2x - 3)^2},\ c = 1$
    c.  $f(x) = \dfrac{x}{x + 1}, \ c = 2$
    d.  $f(x) = x^2(x + 1)^3, \ c = -1$

3.  Find $\dfrac{dy}{dx}$ for the following curves.

    <!-- -->

    a.  $y = (1 - x^3)^3$
    b.  $y = \dfrac{1 + x}{\sqrt{2 + x}}, ~ x \gt -2$

4.  Let $f(x) = \dfrac{1}{\sqrt{x}}$ and $g(x) = 3x^2 + 1$. Find $h'(x)$, where $h(x) = f(g(x))$.

5.  Find $\dfrac{d}{dt} \Big( \sqrt{3t - 2}\Big )$ at $t = 2$.

6.  Find the equations of all horizontal lines that are tangent to the curve $y = \dfrac{x^2}{x + 3}$.

7.  For each of the following functions, find an equation for the tangent line to the curve at the indicated point.

    <!-- -->

    a.  $f(x) = \sqrt{x^2 + 2x + 8}$ at the point $(2, 4)$.
    b.  $f(x) = \sqrt[5]{3x^3 + 4x}$ at the point $(2, 2)$.

8.  Given that $g(2) = 4, g'(2) = -1, h(2) = 2$, and $h'(2) = 3$, find $f'(2)$ if

    <!-- -->

    a.  $f(x) = (g(x))^3$
    b.  $f(x) = g(h(x))$

9.  Find the equation of the tangent line to the graph of $f(x) = \left (x^2 - 3\right)^8\left(x^3 + 9\right)^6$ at the point on the curve whose $x$-coordinate is $-2$.

10. Let $f(x) = h(g(x))$ and $j(x) = h(x) g(x)$, where $g$ and $h$ are differentiable functions on $\mathbb{R}$. Fill in the missing entries on the table below and determine $h(4)$ and $h'(4)$.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | $x$ | $h(x)$ | $h'(x)$ | $g(x)$ | $g'(x)$ | $f(x)$ | $f'(x)$ | $j(x)$ | $j'(x)$ |
    | $0$ |   | $1$ | $2$ |   |   | $-8$ | $-8$ | $10$ |
    | $1$ | $2$ |   |   |   |   | $4$ | $4$ | $6$ |
    | $2$ |   | $4$ | $4$ |   | $15$ | $8$ | $4$ | $18$ |

??? success "Answers"

    1.  <!-- -->

        a.  $g'(x) = 6x(x^2 - 1)^2$
        b.  $f'(x) = -6(3x - 2)^{-3} = \dfrac{-6}{(3x - 2)^3}$
        c.  $h'(t) = \dfrac{3t^2 - 4t}{2\sqrt{t^3 - 2t^2 + 2}}$
        d.  $f'(s) = (9s - 6)\sqrt{3s^2 - 4s + 1}$

    2.  <!-- -->

        a.  $f'(x) = (18x + 3)(3x^2 + x - 4),~ f'(0) = 48$
        b.  $f'(x) = \dfrac{-4}{(2x - 3)^3}, ~ f'(1) = 4$
        c.  $f'(x) = \dfrac{1}{(x + 1)^2}, ~ f'(2) = \dfrac{1}{9}$
        d.  $f'(x) = 3x^2(x + 1)^2 + 2x(x + 1)^3, ~ f'(-1) = 0$

    3.  <!-- -->

        a.  $\dfrac{dy}{dx} = -9x^2(1 - x^3)^2$
        b.  $\dfrac{dy}{dx} = \dfrac{1}{\sqrt{2 + x}} - \dfrac{1}{2} \left( \dfrac{1 + x}{(2 + x)^{\frac{3}{2}}} \right) = \dfrac{x + 3}{2(2 + x)^{\frac{3}{2}}}$

    4.  $h'(x) = \dfrac{-3x}{(3x^2 + 1)^{\frac{3}{2}}}$

    5.  $\dfrac{3}{4}$

    6.  $\begin{aligned} y ~&= 0 \\ y ~&= -12 \end{aligned}$

    7.  <!-- -->

        a.  $3x - 4y + 10 = 0$
        b.  $x - 2y + 2 = 0$

    8.  <!-- -->

        a.  $f'(2) = -48$
        b.  $f'(2) = -3$

    9.  $y = 40x + 81$

    10. &nbsp;

        |   |   |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        | $x$ | $h(x)$ | $h'(x)$ | $g(x)$ | $g'(x)$ | $f(x)$ | $f'(x)$ | $j(x)$ | $j'(x)$ |
        | $0$ | $-4$ | $1$ | $2$ | $-2$ | $1$ | $-8$ | $-8$ | $10$ |
        | $1$ | $2$ | $2$ | $2$ | $1$ | $1$ | $4$ | $4$ | $6$ |
        | $2$ | $1$ | $4$ | $4$ | $2$ | $15$ | $8$ | $4$ | $18$ |

        $h(4) = 15,~ h'(4) = 4$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\begin{aligned} f(x) ~&= (3x^2 + x - 4)^3 \\ f'(x) &= 3(3x^2 + x - 4)^2(6x + 1) \\ &= (18x + 3)(3x^2 + x - 4)^{2} \\ f'(0) ~&= \left(18(0) + 3\right)\left(3(0)^2 + (0) - 4\right)^{2} \\ &= (3)(16) \\ &= 48 \end{aligned}$
        b.  $\begin{aligned} f(x) ~&= (2x - 3)^{-2} \\ f'(x) ~&= -2(2x - 3)^{-3}(2) \\ &= \dfrac{-4}{(2x - 3)^3} \\ f'(1) ~&= \dfrac{-4}{(2(1) - 3)^3} \\ &= 4 \end{aligned}$
        c.  $\begin{aligned} f(x) ~&= x(x + 1)^{-1} \\ f'(x) ~&= -x(x + 1)^{-2} + (x + 1)^{-1}(1) \\ &= \dfrac{-x}{(x + 1)^2} + \dfrac{1}{(x + 1)} \\ &= \dfrac{-x + (x + 1)}{(x + 1)^2} \\ &= \dfrac{1}{(x + 1)^2} \\ f'(2) ~&= \dfrac{1}{(2 + 1)^2} \\ &= \dfrac{1}{9} \end{aligned}$
        d.  $\begin{aligned} f(x) ~&= x^2(x + 1)^3 \\ f'(x) ~&= x^2\Big(3(x + 1)^2\Big) + (2x)(x + 1)^3 \\ &= 3x^2(x + 1)^2 + 2x(x + 1)^3 \\ f'(-1) ~&= 3(-1)^2((-1) + 1)^2 + 2(-1)((-1) + 1)^3 \\ &= 0 + 0 \\ &= 0 \end{aligned}$

    3.  There is no solution provided for this question.

    4.  Since $f(x) = \dfrac{1}{\sqrt{x}} = x^{\frac{1}{2}}, f'(x) = -\frac{1}{2}x^{-\frac{3}{2}}$. Similarly, since $g(x) = 3x^2 + 1, g'(x) = 6x$.

        Then,

        $$
        h(x) = f(g(x)) = f(3x^2 + 1) = \dfrac{1}{\sqrt{3x^2 + 1}}
        $$

        By the chain rule,

        $$
        \begin{align*} h'(x) &= f'(g(x)) g'(x) \\ &= -\frac{1}{2}\left( 3x^2 + 1 \right)^{-\frac{3}{2}} (6x) \\ &= \dfrac{-3x}{(3x^2 + 1)^{\frac{3}{2}}} \end{align*}
        $$

    5.  There is no solution provided for this question.

    6.  First, find the slope of the tangent line. Since $y = x^2(x + 3)^{-1}$, the slope of the tangent line is

        $$
        \begin{align*} y' &= x^2(-1)(x + 3)^{-2} + (x + 3)^{-1}(2x) \\ &= \dfrac{-x^2}{(x + 3)^2} + \dfrac{2x}{(x + 3)} \\ &= \dfrac{-x^2 + 2x(x + 3)}{(x + 3)^2} \\ &= \dfrac{x^2 + 6x}{(x + 3)^2} \end{align*}
        $$

        For the tangent line to be horizontal, we need $y' = 0$. Thus,

        $$
        \begin{align*} \dfrac{x^2 + 6x}{(x + 3)^2} &= 0 \\ x^2 + 6x &= 0 & (x \neq -3) \\ x(x + 6) &= 0 \\ x &= 0, -6 \end{align*}
        $$

        Substituting these values of $x$ into the equation for $y$, the equations of the horizontal lines are

        $$
        \begin{align*} y &= (0)^2(0 + 3)^{-1} = 0 \\ y &= (-6)^2(-6 + 3)^{-1} = (36)(-\tfrac{1}{3}) = -12 \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  $\begin{aligned} f'(x) ~&= 3(g(x))^2 g'(x) \\ f'(2) &= 3(g(2))^2 g'(2) \\ &= 3(4)^2 (-1) \\ &= -48 \end{aligned}$
        b.  $\begin{aligned} f'(x) ~&= g'(h(x)) h'(x) \\ f'(2) &= g'(h(2)) h'(2) \\ &= g'(2) h'(2) & \text{since } h(2) = 2 \\ &= (-1)(3) \\ &= -3 \end{aligned}$

    9.  There is no solution provided for this question.

    10. We first calculate the missing values of $j(x), f(x)$, and $g(x)$.

        $$
        \begin{align*} j(0) &= h(0)g(0) \\ -8 &= (h(0))(2) \\ \therefore ~ h(0) &= -4 \\ \\ j(1) &= h(1)g(1) \\ 4 &= 2g(1) \\ \therefore ~ g(1) &= 2 \\ \\ j(2) &= h(2)g(2) \\ 4 &= h(2)(4) \\ \therefore ~ h(2) &= 1 \\ \end{align*}
        $$

        $$
        \begin{align*} f(0) &= h(g(0)) \\ &= h(2) \\ \therefore ~ f(0) &= 1 \\ \\ f(1) &= h(g(1)) \\ &= h(2) \\ \therefore ~ f(1) &= 1 \end{align*}
        $$

        Using the chain rule, $f'(x) = h'(g(x)) g'(x)$. Then,

        $$
        \begin{align*} f'(1) &= h'(g(1)) g'(1) \\ 4 &= h'(2) g'(1) \\ 4 &= (4) g'(1) \\ \therefore ~ g'(1) &= 1 \end{align*}
        $$

        Using the product rule, $j'(x) = h(x) g'(x) + g(x) h'(x)$. Then,

        $$
        \begin{align*} j'(0) &= h(0)g'(0) + g(0)h'(0) \\ 10 &= (-4)g'(0) + (2)(1) \\ \therefore ~ g'(0) &= -2 \\ \\ j'(1) &= h(1)g'(1) + g(1)h'(1) \\ 6 &= (2)(1) + (2)h'(1) \\ \therefore ~ h'(1) &= 2 \\ \\ j'(2) &= h(2)g'(2) + g(2)h'(2) \\ 18 &= (1)g'(2) + (4)(4) \\ \therefore ~ g'(2) &= 2 \end{align*}
        $$

        Filling in the table,

        |   |   |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- | --- | --- |
        | $x$ | $h(x)$ | $h'(x)$ | $g(x)$ | $g'(x)$ | $f(x)$ | $f'(x)$ | $j(x)$ | $j'(x)$ |
        | $0$ | $-4$ | $1$ | $2$ | $-2$ | $1$ | $-8$ | $-8$ | $10$ |
        | $1$ | $2$ | $2$ | $2$ | $1$ | $1$ | $4$ | $4$ | $6$ |
        | $2$ | $1$ | $4$ | $4$ | $2$ | $15$ | $8$ | $4$ | $18$ |

        Solving for $h(4)$ and $h'(4)$,

        $$
        \begin{align*} f(2) &= h(g(2)) \\ 12 &= h(4) \\ \therefore ~ h(4) &= 15 \end{align*}
        $$

        $$
        \begin{align*} f'(2) &= h'(g(2)) g'(2) \\ 8 &= h'(4) (2) \\ \therefore ~ h'(4) &= 4 \\ \end{align*}
        $$
