---
title: "Methods of Evaluating Limits of Polynomial and Rational Functions"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/66"
course: "Calculus and Vectors"
---

# Methods of Evaluating Limits of Polynomial and Rational Functions

## Lesson Part 1

### Introduction

There are many ways to evaluate a limit or show that it does not exist.

Knowing which technique to use requires lots of practice; however, we will discuss some of the most useful methods.

These methods include using the previously discussed limit properties as well as graphical techniques.

We have already seen how graphs are helpful in approximating the value of a limit. And we have seen how the limit properties allow us to evaluate a limit algebraically. Today we are going to focus our attention on polynomial and rational functions, and evaluating limits of these functions. We use a similar method of evaluating limits for functions, which are continuous across their entire domain.

### Evaluating Limits of Functions Which are Continuous for $x\in\mathbb{R}$

Suppose we are asked to evaluate the following limit:

$$
L = \displaystyle \lim_{x\to 2} 3x^2
$$

The graph of $f(x)=3x^2$ is a parabola and since $f(x)$ is a polynomial function, it is continuous for all values of $x$.

Therefore, the left-hand and right-hand limits exist and are equal to each other at any value of $x$ in the domain of the function. i.e., for all $x\in\mathbb{R}$.

So combining our knowledge of evaluating limits graphically with our knowledge of the properties of limits, and the idea of continuity, we know that this limit will evaluate to the same value as $f(2)$.

The value of the given limit will then be

$$
\begin{align*} L&= \lim_{x\to 2} 3x^2 \\ &= f(2) \\ &= 3(2)^2 &\text{substitute } 2 \text{ in for } x \text{ into the expression } f(x)\\ &=12 \end{align*}
$$

In general, if a function $f(x)$ is continuous at $a$, then you can evaluate its limit by finding $f(a)$. That is,

$$
\displaystyle \lim_{x\to a} f(x) = f(a)
$$

by the definition of continuity.

### Check Your Understanding A

#### Question

Evaluate the following limit.

$\displaystyle\lim _{x \rightarrow 2}\left[-x^5+2 x^2+4 x-2\right]$

??? success "Answer"

    $\begin{aligned} \lim _{x \rightarrow 2}\left[-x^5+2 x^2+4 x-2\right] &=-18 \end{aligned}$

    **Feedback**

    To find the limit of a polynomial, simply substitute the limit point into the polynomial.

    $\begin{aligned} \lim _{x \rightarrow 2}\left[-x^5+2 x^2+4 x-2\right] &=-(2)^5+2(2)^2+4(2)-2 \\ &=-18 \end{aligned}$

### Evaluating Limits of Functions at Points of Discontinuity

#### Rational Functions Containing Holes

We also saw that some functions contain discontinuities in their domain. In our review of removable discontinuities, we saw that when a rational function has the same factor, $(ax-b)$, in its numerator and denominator and all factors in the denominator cancel completely, then its graph will contain a removable discontinuity, or a hole at $x=\dfrac{b}{a}$.

![f of x with a hole at x equals 3 and a vertical asymptote at x equals 1.](../../../assets/cemc/calculus-and-vectors/ae695964-rationalfunctionwithhole.png)

For example, consider the function $f(x)=\dfrac{x-3}{(x-3)(x-1)}$ and its graph.

Notice that $f(x)$ is undefined at $x=1$ and $x=3$ where the denominator is $0$.

Simplifying the function, by cancelling the common factors of $(x-3)$, results in the following expression:

$$
f(x) = \dfrac{1}{x-1}, \quad x\neq 1,3
$$

Evaluating the limit as we approach the value $x = 3$ from the left or the right side, gives

$$
\lim_{x\to 3} f(x) = \lim_{x\to 3} \dfrac{1}{x-1} = \dfrac{1}{3-1}=\dfrac{1}{2}
$$

and therefore, the function $f(x)$ has a hole at the point $\left (3,\frac{1}{2}\right )$.

To evaluate the limit of rational functions containing holes, begin by factoring the numerator and denominator of the rational function.

Simplify the fraction by completely cancelling all factors common to both the numerator and denominator. After this step, it may be possible to simply substitute the desired value of $x=a$ into the function. (This will always be the case if the function has a hole at $x=a$.)

## Lesson Part 2

### Examples

#### Example 1

Let's now try the following example. Evaluate $\displaystyle \lim_{x\to -2} \dfrac{x^2+x-2}{x^2-4}$ or show that it does not exist.

??? success "Solution"

    We are trying to evaluate the limit of a rational function. Let's begin by first factoring the numerator and denominator.

    $$
    \displaystyle \lim_{x\to-2} \dfrac{x^2+x-2}{x^2-4} = \displaystyle \lim_{x\to -2} \dfrac{(x+2)(x-1)}{(x+2)(x-2)}
    $$

    Once factored, we see that this rational function has a common factor of $(x + 2)$ in its numerator and in its denominator. This common factor can be canceled from the numerator and denominator, provided, again, we state the restriction that $x \neq -2$, meaning that there is a hole occurring when $x \neq -2$ along its curve.

    $$
    \displaystyle \lim_{x\to -2} \dfrac{(x+2)(x-1)}{(x+2)(x-2)}= \displaystyle \lim_{x\to -2} \dfrac{x-1}{x-2}
    $$

    Now that our function has been simplified fully, we see that when we do substitute the value $x = -2$ into the expression, we can evaluate the limit.This follows from the limit properties $1$, $2$, $3$, and $6$ that we learned previously.

    $$
    \displaystyle \lim_{x\to -2} \dfrac{x-1}{x-2}= \dfrac{(-2)-1}{(-2)-2}
    $$

    Finally we get

    $$
    \dfrac{(-2)-1}{(-2)-2}= \dfrac{3}{4}
    $$

    Putting it all together, we have

    $$
    \begin{align*} \displaystyle \lim_{x\to-2} \dfrac{x^2+x-2}{x^2-4} &= \displaystyle \lim_{x\to -2} \dfrac{(x+2)(x-1)}{(x+2)(x-2)}\\ &= \displaystyle \lim_{x\to -2} \dfrac{x-1}{x-2} &\text{ since } x\neq-2\\ &= \dfrac{(-2)-1}{(-2)-2} &\text{ by limit properties } 1, 2, 3, \text{ and } 6\\ &= \dfrac{3}{4} \end{align*}
    $$

#### Check Your Understanding B

##### Question

Evaluate the limit of the indeterminate quotient:

$\displaystyle\lim _{x \rightarrow-1} \frac{x^2+3 x+2}{x+1}$

??? success "Answer"

    $\displaystyle \lim _{x \rightarrow-1} \frac{x^2+3 x+2}{x+1}=1$

    **Feedback**

    If we substitute the value $x=-1$ into the given expression we get

    $\displaystyle\frac{x^2+3 x+2}{x+1} \Rightarrow \frac{\{-1\}^2+3\{-1\}+2}{\{-1\}+1}$

    and notice that the quotient is indeterminate of the form $\dfrac{0}{0}$.\
    However, the numerator factors and we can simplify the expression provided that $x \neq-1$.

    $\begin{aligned} \lim _{x \rightarrow-1} \frac{x^2+3 x+2}{x+1} &=\lim _{x \rightarrow-1} \frac{(x+1)(x+2)}{x+1} \\ &=\lim _{x \rightarrow-1}[x+2] \\ &=\{-1\}+2 \\ &=1 \end{aligned}$

#### Example 2

Let's try another example. Evaluate $\displaystyle \lim_{x\to 3} \dfrac{x \lvert x-3 \rvert }{x-3}$.

??? success "Solution"

    In this case, we have a function that includes a quotient. And in the numerator of this function, we have an absolute value function. Recall that an absolute value function can be written as a piecewise function.

    Here,

    $$
    \lvert x-3 \rvert = \begin{cases} x-3 & \text{ if } x\geq 3 \\ -x+3 & \text{ if } x \lt 3\end{cases}
    $$

    So to evaluate this limit, let's separate the left-side limit from the right-side limit and evaluate these two individually.

    Approaching from the right side,

    $$
    \begin{align*} \lim_{x \to 3^{+}} \dfrac{x \lvert x-3 \rvert}{x-3} &= \lim_{x \to 3^{+}} \dfrac{x(x-3)}{x-3} & \\ & = \lim_{x \to 3^{+}} x & \text{since } x \neq 3 \\ & = 3 & \text{by limit property } 2 \end{align*}
    $$

    On the other hand, let's now consider the left-side limit. Approaching from the left side, we have $\lvert x-3\rvert = -(x-3)=-x+3$. Thus,

    $$
    \begin{align*}\displaystyle \lim_{x\to3^-} \dfrac{x \lvert x-3 \rvert}{x-3} &= \displaystyle \lim_{x\to 3^-} \dfrac{x(-x+3)}{x-3}\\ &= \displaystyle \lim_{x\to 3^-} \dfrac{-x(x-3)}{x-3}\\ &= \displaystyle \lim_{x\to 3^-} -x &\text{since }x\neq 3\\ &= -3 &\text{by limit property} 2 \end{align*}
    $$

    Since the left and right side limits differ, $\displaystyle\lim_{x\to 3} \dfrac{x\lvert x-3\rvert}{x-3}$ does not exist.

#### Check Your Understanding C

##### Question

Evaluate the following one-sided limit.

$\displaystyle\lim _{x \rightarrow 6^{-}} \frac{|x-6|(x-4)}{x-6}$

??? success "Answer"

    $\displaystyle \lim _{x \rightarrow 6^{-}} \frac{|x-6|(x-4)}{x-6} =-2$

    **Feedback**

    The given function has a discontinuity at $x=6$.\
    To evaluate the one-sided limit of a function involving an absolute value, we first write the function as a piecewise function (removing the absolute value).

    $\displaystyle\dfrac{|x-6|(x-4)}{x-6}=\left\{\begin{array} {rlr}-\dfrac{(x-6)(x-4)}{x-6} & = -(x-4), & x \lt 6 \\ \dfrac{(x-6)(x-4)}{x-6} & =(x-4), & x \gt 6 \end{array}\right.$

    Since we are asked to find the left-sided limit at $x=6$, we need to consider the function defined over the interval $x \lt 6$.

    $\displaystyle\begin{aligned} \lim _{x \rightarrow 6^{-}} \frac{|x-6|(x-4)}{x-6} &=\lim _{x \rightarrow 6}-(x-4) \\ &=-(6-4) \\ &=-2 \end{aligned}$

    The function is shown below in red with the limit highlighted in blue.

    ![The function is described in detail below.](../../../assets/cemc/calculus-and-vectors/fd0d2f26-review05b-feedback.png)

    **Image Description:** The function enters the graph at $(0,4)$ then goes to the open circle located at $(6,-2)$ in a straight line. The open circle at $(6,-2)$ is highlighted in blue. The function then continues from the open circle at $(6,2)$ and exits the graph in a straight line at $(8,4)$.

## Lesson Part 3

### Evaluating Limits of Functions at Points of Discontinuity

#### Rational Functions Containing Vertical Asymptotes

When a rational function has a factor, $(ax-b)$, in its denominator but **not** in its numerator, we are not able to cancel this factor. In other words, this discontinuity is not removable and its graph will contain a vertical asymptote at $x=\dfrac{b}{a}$.

For example, consider the graph of the function

$$
f(x)=\dfrac{x-1}{x+2}
$$

The factor, $x+2$, found in the denominator cannot be cancelled with an equal factor in the numerator.

Thus, if we substitute $x=-2$ into $f(x)$, the denominator will cause division by $0$, which is undefined.

So as $x\to -2$, the numerator approaches $-3$, while the denominator approaches $0$.

More precisely, as $x\to -2^+$, $f(x)$ will be the ratio of a negative number near $-3$ divided by a small positive number, and $f(x)$ will approach $-\infty$ as $x$ approaches $-2$ from the right.

On the other hand, as $x\to -2^-$, $f(x)$ will be the ratio of a negative number divided by a small negative number, and will thus approach $+\infty$ as $x$ approaches $-2$ from the left.

Let's introduce a new notation here to show a summary of what we just talked about.

As $x\to -2^+, f(x)\approx \dfrac{-3}{0^+} \to -\infty$, now notice on the $0$, there is a positive superscript. This positive superscript denotes that we are talking about values that are near to $0$, but just to the right of zero.

As $x\to -2^-, f(x) \approx \dfrac{-3}{0^-} \to +\infty$. $0$ with a negative superscript means that $f(x)$ is approximately $- 3$ divided by a number just to the left of $0$.

You can check values around $0$ to it's right and to it's left, such as $0.1$ or $-0.1$ to see that as those values continue to get closer and closer to $0$, we see $f(x)$ approach negative infinity on the right side and positive infinity on the left side.

We can see $f(x)$ approach positive and negative infinity in the following graph.

![f of x with a vertical asymptote at x equals 2.](../../../assets/cemc/calculus-and-vectors/b2a589ec-rationalfunctionva_1.png)

The resulting graph is shown.

Since $f(x)$ is approaching positive and negative infinity, the limit does not exist when $x\to -2$. We say that $f(x)$ is unbounded at $x=-2$.

The limit does exist for all $x\neq -2$ and can be found by directly substituting the desired value of $x$ into the function.

So to recap, when we are looking at the limits of rational functions, we first need to figure out will the limit exist? To identify whether the limit of a rational function exists, begin by factoring the numerator and denominator of the rational function.

Simplify by cancelling all equal factors from the numerator and the denominator.

The factors that are equal factors (if completely cancelled) will result in the graph having holes and the limit exists at these holes.

After cancelling, any factor, $ax-b$, that remains in the denominator will result in $f(x)$ having a vertical asymptote at $x=\dfrac{b}{a}$.

We can always approach a hole from the left and right side along the curve. Therefore, the limit will exist. However, when we approach a vertical asymptote, we see that $f(x)$ approaches positive or negative infinity, and therefore it is unbounded and the limit does not exist.

There are many possibilities for how a function can approach an asymptote.

It may be that

$$
\displaystyle \lim_{x\to(b/a)^+} f(x) \to -\infty
$$

and

$$
\displaystyle \lim_{x\to (b/a)^-} f(x) \to +\infty
$$

as in the previous example.

Or it may be that

$$
\displaystyle \lim_{x\to (b/a)^+} f(x)\to +\infty
$$

and

$$
\displaystyle \lim_{x\to (b/a)^-} f(x) \to - \infty
$$

In both of these cases, the function's behaviour is different on one side of $x=\dfrac{b}{a}$ than the other side.

Alternatively, it may be that

$$
\displaystyle \lim_{x\to (b/a)^+} f(x)\to +\infty
$$

and

$$
\displaystyle \lim_{x\to (b/a)^-} f(x) \to + \infty
$$

For instance, in some cases, as $x$ approaches a particular value from the left, $f(x)$ may approach positive infinity. When we look at that value of $x$, this time approaching from the right, we may also see that $f(x)$ could approach positive infinity.

This is illustrated in the graph of $f(x)=\dfrac{1}{(x-1)^2}$.

![f of x with a vertical asymptote at x equals 1.](../../../assets/cemc/calculus-and-vectors/83d8db8c-rationalfunctionva_2.png)

Note: the limit does not exist, even if the function approaches $\pm \infty$ from the left side **and** the right side.

Here, the function's behaviour is the same on both sides of the asymptote.

Similarly, we could also have

$$
\displaystyle \lim_{x\to (b/a)^+} f(x)\to -\infty
$$

and

$$
\displaystyle \lim_{x\to (b/a)^-} f(x) \to -\infty
$$

Again, in this case, the limit still does not exist.

### Examples

#### Example 3

Let's now try an example. Evaluate $\displaystyle \lim_{x\to -1} \dfrac{x^2-9}{x^2+4x+3}$, or show the limit does not exist.

??? success "Solution"

    Here, we have a rational function. Let's first begin by factoring the numerator and denominator of this function to see if there are any equal factors in the numerator and denominator.

    $$
    \displaystyle \lim_{x\to -1} \dfrac{x^2-9}{x^2+4x+3} = \displaystyle \lim_{x\to -1} \dfrac{(x+3)(x-3)}{(x+3)(x+1)}
    $$

    After we have factored, we notice that $(x + 3)$ is common to both the numerator and denominator, and therefore can be canceled. This simplifies our original function to being just $\dfrac{x-3}{x+1}$, noting though that $x \neq -3$, since the factor of $(x + 3)$ used to exist in the denominator.

    $$
    \displaystyle \lim_{x\to -1} \dfrac{(x+3)(x-3)}{(x+3)(x+1)} = \displaystyle \lim_{x\to -1} \dfrac{x-3}{x+1}, \quad x\neq -3
    $$

    A hole exists at $x=-3$ and a vertical asymptote exists at $x=-1$.

    Since there is a vertical asymptote, the limit does not exist at $x=-1$.

    Note that it is possible to find $\displaystyle \lim_{x\to -3} \dfrac{x^2-9}{x^2+4x+3}$. However, we do know that we can approach a hole from the left and right side, and therefore the limit will exist if we would have been asked to find the limit as x approaches $-3$. In this case, we're only asked to find the limit as $x$ approaches $-1$. So we will end it there by saying that the limit does not exist.

### Check Your Understanding D

#### Question

Evaluate the following limit.

$\displaystyle\lim _{x \rightarrow-2} \frac{x^2-3 x-10}{x^4-16}$

??? success "Answer"

    The limit of the function as $x$ approaches $-2$ is $\dfrac{7}{32}$.

    **Feedback**

    If we substitute the value $x=-2$ into the given expression we get

    $$
    \frac{x^2-3 x-10}{x^4-16} \Rightarrow \frac{(-2)^2-3(-2)-10}{(-2)^4-16}
    $$

    and notice that the quotient is indeterminate of the form $\dfrac{0}{0}$.\
    However, the numerator and denominator factor and we can simplify the expression provided that $x \neq-2$.

    $\begin{aligned} \lim _{x \rightarrow-2} \frac{x^2-3 x-10}{x^4-16} &=\lim _{x \rightarrow-2} \frac{(x+2)(x-5)}{\left(x^2+4\right)\left(x^2-4\right)} \\ &=\lim _{x \rightarrow-2} \frac{(x+2)(x-5)}{\left(x^2+4\right)(x-2)(x+2)} \\ &=\lim _{x \rightarrow-2} \frac{x-5}{\left(x^2+4\right)(x-2)} \\ &=\frac{(-2)-5}{\left((-2)^2+4\right)((-2)-2)} \\ &=\frac{7}{32} \end{aligned}$

    Therefore, the limit of the function as $x$ approaches $-2$ is $\dfrac{7}{32}$.

## Lesson Part 4

### Summary

Consider $\displaystyle\lim_{x\to a}f(x)$.

The limit of $f(x)$ as $x$ approaches $a$ exists if the function $f(x)$ approaches the same finite value as $x$ approaches $a$ from the right and from the left.

If either one-sided limit does not exist, or they are not equal, then we say that the limit does not exist.

The following methods can be used to evaluate the limit of a rational function.

**1.** If the function is continuous at $x=a$, then substitute the desired value, $a$, into the expression to find $f(a)$.\
In this case,

$$
\lim_{x\to a}f(x)=f(a)
$$

**2.** If the rational function is discontinuous at $x=a$, then $(x-a)$ is a factor of the denominator.

Factor the numerator and the denominator in order to cancel any common factors.

At the end of this step, the factor $(x-a)$ should not appear in both the numerator and the denominator. (That is, either it does not appear at all or it appears in the numerator or the denominator but not in both.)

Here we have two cases.

<!-- -->

-   If every factor of $(x-a)$ in the denominator is cancelled, then the graph of $f(x)$ contains a hole at $x=a$. In this case, we substitute the limit point, $x=a$, into the simplified expression for $f(x)$ to obtain the value of the limit.
-   If, after cancellation, at least one factor of $(x-a)$ remains in the denominator, the graph of $f(x)$ has a vertical asymptote at $x=a$. In this case, the limit does not exist.

So why is this? Well, since there's a factor of $(x - a)$ in the denominator, but not in the numerator, the denominator approaches $0$ while the numerator approaches some non-zero value. This means that the function itself must approach positive or negative infinity. In this case, the limit does not exist.

So later in this course, it will be important to determine whether the function $f(x)$ approaches positive or negative infinity as $x$ approaches the vertical asymptote $x = a$ from either side. This information will be particularly useful when we attempt to sketch the graphs of rational functions in a later unit. For now, we're not as interested in the sign, so we'll simply say that the limit does not exist.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 02 |
| Lesson Part 2: Check Your Understanding C | Question 05—Version 2 |
| Lesson Part 3: Check Your Understanding D | Question 04—Version 1 |

## Review

### Question 01

Evaluate the following limit.

$\displaystyle\lim _{x \rightarrow 2}\left[-x^5+2 x^2+4 x-2\right]$

??? success "Answer"

    $\begin{aligned} \lim _{x \rightarrow 2}\left[-x^5+2 x^2+4 x-2\right] &=-18 \end{aligned}$

    **Feedback**

    To find the limit of a polynomial, simply substitute the limit point into the polynomial.

    $\begin{aligned} \lim _{x \rightarrow 2}\left[-x^5+2 x^2+4 x-2\right] &=-(2)^5+2(2)^2+4(2)-2 \\ &=-18 \end{aligned}$

### Question 02

Evaluate the limit of the indeterminate quotient:

$\displaystyle\lim _{x \rightarrow-1} \frac{x^2+3 x+2}{x+1}$

??? success "Answer"

    $\displaystyle \lim _{x \rightarrow-1} \frac{x^2+3 x+2}{x+1}=1$

    **Feedback**

    If we substitute the value $x=-1$ into the given expression we get

    $\displaystyle\frac{x^2+3 x+2}{x+1} \Rightarrow \frac{\{-1\}^2+3\{-1\}+2}{\{-1\}+1}$

    and notice that the quotient is indeterminate of the form $\dfrac{0}{0}$.\
    However, the numerator factors and we can simplify the expression provided that $x \neq-1$.

    $\begin{aligned} \lim _{x \rightarrow-1} \frac{x^2+3 x+2}{x+1} &=\lim _{x \rightarrow-1} \frac{(x+1)(x+2)}{x+1} \\ &=\lim _{x \rightarrow-1}[x+2] \\ &=\{-1\}+2 \\ &=1 \end{aligned}$

### Question 03

Evaluate the limit of the indeterminate quotient:

$\displaystyle \lim _{x \rightarrow 2} \frac{\left(x^2-x-2\right)(x-3)}{x-2}$

??? success "Answer"

    $\displaystyle \lim _{x \rightarrow 2} \frac{\left(x^2-x-2\right)(x-3)}{x-2} =-3$

    **Feedback**

    If we substitute the value $x=2$ into the given expression we get

    $\displaystyle \frac{\left(x^2-x-2\right)(x-3)}{x-2} \Rightarrow \frac{\left(\{2\}^2-\{2\}-2\right)(\{2\}-3)}{\{2\}-2}$

    and notice that the quotient is indeterminate of the form $\dfrac{0}{0}$.\
    However, the numerator factors and we can simplify the expression provided that $x \neq 2$.

    $\displaystyle\begin{aligned} \lim _{x \rightarrow 2} \frac{\left(x^2-x-2\right)(x-3)}{x-2} &=\lim _{x \rightarrow 2} \frac{(x-2)(x+1)(x-3)}{x-2} \\ &=\lim _{x \rightarrow 2}[(x+1)(x-3)] \\ &=(\{2\}+1)(\{2\}-3) \\ &=-3 \end{aligned}$

### Question 04—Version 1

Evaluate the following limit.

$\displaystyle\lim _{x \rightarrow-2} \frac{x^2-3 x-10}{x^4-16}$

#### Answer—Version 1

The limit of the function as $x$ approaches $-2$ is $\dfrac{7}{32}$.

#### Feedback—Version 1

If we substitute the value $x=-2$ into the given expression we get

$$
\frac{x^2-3 x-10}{x^4-16} \Rightarrow \frac{(-2)^2-3(-2)-10}{(-2)^4-16}
$$

and notice that the quotient is indeterminate of the form $\dfrac{0}{0}$.\
However, the numerator and denominator factor and we can simplify the expression provided that $x \neq-2$.

$\begin{aligned} \lim _{x \rightarrow-2} \frac{x^2-3 x-10}{x^4-16} &=\lim _{x \rightarrow-2} \frac{(x+2)(x-5)}{\left(x^2+4\right)\left(x^2-4\right)} \\ &=\lim _{x \rightarrow-2} \frac{(x+2)(x-5)}{\left(x^2+4\right)(x-2)(x+2)} \\ &=\lim _{x \rightarrow-2} \frac{x-5}{\left(x^2+4\right)(x-2)} \\ &=\frac{(-2)-5}{\left((-2)^2+4\right)((-2)-2)} \\ &=\frac{7}{32} \end{aligned}$

Therefore, the limit of the function as $x$ approaches $-2$ is $\dfrac{7}{32}$.

### Question 04—Version 2

Evaluate the following limit.

$\displaystyle\lim _{x \rightarrow-2} \frac{x^2-2 x-8}{x^2+4 x+4}$

#### Answer—Version 2

Therefore, the limit at $x=-2$ does not exist.

#### Feedback—Version 2

If we substitute the value $x=-2$ into the given expression we get

$\displaystyle\frac{x^2-2 x-8}{x^2+4 x+4} \Rightarrow \frac{(-2)^2-2(-2)-8}{(-2)^2+4(-2)+4}$

and notice that the quotient is indeterminate of the form $\dfrac{0}{0}$.\
However, the numerator and denominator factor and we can simplify the expression provided that $x \neq-2$.

$\displaystyle\begin{aligned} \lim _{x \rightarrow-2} \frac{x^2-2 x-8}{x^2+4 x+4} &=\lim _{x \rightarrow-2} \frac{(x+2)(x-4)}{(x+2)^2} \\ &=\lim _{x \rightarrow-2} \frac{x-4}{x+2} \end{aligned}$

The factor, $x+2$, found in the denominator cannot be cancelled with an equal factor in the numerator. Thus, if we substitute $x=-2$ into $f(x)$, the denominator will cause division by zero, which is undefined.\
So as $x \rightarrow-2$, the numerator approaches $-6$ while the denominator approaches 0 .\
Therefore, the limit at $x=-2$ does not exist.

### Question 05—Version 1

Evaluate the following one-sided limit.

$\displaystyle\lim _{x \rightarrow 1^{+}} \frac{|x-1|}{x-1}$

#### Answer—Version 1

$\displaystyle \lim _{x \rightarrow 1^{+}} \frac{|x-1|}{x-1} =1$

#### Feedback—Version 1

The given function has a discontinuity at $x=1$.\
To evaluate the one-sided limit of a function involving an absolute value, we first write the function as a piecewise function (removing the absolute value).

$\dfrac{|x-1|}{x-1}=\left\{\begin{aligned} -\frac{(x-1)}{x-1} &=-1, \quad x\lt 1 \\ \frac{(x-1)}{x-1} &=1, \quad x\gt 1 \end{aligned}\right.$

Since we are asked to find the right-hand limit at $x=1$, we need to consider the function defined over the interval $x\gt 1$. Therefore,

$\begin{aligned} \lim _{x \rightarrow 1^{+}} \frac{|x-1|}{x-1} &=\lim _{x \rightarrow 1} 1 \\ &=1 \end{aligned}$

The function is shown below in red with the limit highlighted in blue.

![The function is described in detail below.](../../../assets/cemc/calculus-and-vectors/ec3bb3c9-review05a-feedback.png)

**Image Description:** The function enters the graph at $(-1,-1)$ then goes to the open circle located at $(1,-1)$ in a straight line. The function then continues from the open circle at $(1,1)$, and exits the graph in a straight line at $(3,1)$. The open circle at $(1,1)$ is highlighted in blue.

### Question 05—Version 2

Evaluate the following one-sided limit.

$\displaystyle\lim _{x \rightarrow 6^{-}} \frac{|x-6|(x-4)}{x-6}$

#### Answer—Version 2

$\displaystyle \lim _{x \rightarrow 6^{-}} \frac{|x-6|(x-4)}{x-6} =-2$

#### Feedback—Version 2

The given function has a discontinuity at $x=6$.\
To evaluate the one-sided limit of a function involving an absolute value, we first write the function as a piecewise function (removing the absolute value).

$\displaystyle\dfrac{|x-6|(x-4)}{x-6}=\left\{\begin{array} {rlr}-\dfrac{(x-6)(x-4)}{x-6} & = -(x-4), & x \lt 6 \\ \dfrac{(x-6)(x-4)}{x-6} & =(x-4), & x \gt 6 \end{array}\right.$

Since we are asked to find the left-sided limit at $x=6$, we need to consider the function defined over the interval $x \lt 6$.

$\displaystyle\begin{aligned} \lim _{x \rightarrow 6^{-}} \frac{|x-6|(x-4)}{x-6} &=\lim _{x \rightarrow 6}-(x-4) \\ &=-(6-4) \\ &=-2 \end{aligned}$

The function is shown below in red with the limit highlighted in blue.

![The function is described in detail below.](../../../assets/cemc/calculus-and-vectors/fd0d2f26-review05b-feedback.png)

**Image Description:** The function enters the graph at $(0,4)$ then goes to the open circle located at $(6,-2)$ in a straight line. The open circle at $(6,-2)$ is highlighted in blue. The function then continues from the open circle at $(6,2)$ and exits the graph in a straight line at $(8,4)$.

### Question 05—Version 3

Evaluate the following one-sided limit.

$\displaystyle\lim _{x \rightarrow 4^{+}} \frac{(x-4)(x-5)}{|x-4|}$

#### Answer—Version 3

$\displaystyle \lim _{x \rightarrow 4^{+}} \frac{(x-4)(x-5)}{|x-4|} =-1$

#### Feedback—Version 3

The given function has a discontinuity at $x=4$\
To evaluate the one-sided limit of a function involving an absolute value, we first write the function as a piecewise function (removing absolute values).

$\displaystyle\dfrac{(x-4)(x-5)}{|x-4|}=\left\{\begin{array} {rll}-\dfrac{(x-4)(x-5)}{x-4} & =-(x-5), & x \lt 4 \\ \dfrac{(x-4)(x-5)}{x-4} & =(x-5), & x \gt 4 \end{array}\right.$

Since we are asked to find the right-sided limit at $x=4$, we need to consider the function defined over the interval $x \gt 4$.\
Therefore,

$\displaystyle\begin{aligned} \lim _{x \rightarrow 4^{+}} \frac{(x-4)(x-5)}{|x-4|} &=\lim _{x \rightarrow 4}(x-5) \\ &=(4-5) \\ &=-1 \end{aligned}$

The function is shown below in red with the limit highlighted in blue.

![The function is described in detail below.](../../../assets/cemc/calculus-and-vectors/76bae94e-review05c-feedback.png)

**Image Description:** The function enters the graph at $(2,3)$ then goes to the open circle $(4,1)$ in a straight line. Then the function continues from the open circle at $(4,-1)$ and exits the graph in a straight line at $(6,1)$. The open circle at $(4,-1)$ is highlighted in blue.

## Exercises

1.  Evaluate the following limits.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 2} (x^{2} + 2x-5)$
    b.  $\displaystyle \lim_{x \rightarrow -1} (x^{3} + x^{2} + x + 1)$
    c.  $\displaystyle \lim_{t \rightarrow \pi} (t^{3} - t + \pi)$
    d.  $\displaystyle \lim_{x \rightarrow 3/2} (2x^{4} - 3x^{3} + 7)$

2.  Verify that each quotient is indeterminate, and then evaluate the given limit.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 1} \frac{1-x^{2} }{x-1}$
    b.  $\displaystyle \lim_{x \rightarrow -2} \frac{x^{2}+5x+6}{x+2}$
    c.  $\displaystyle \lim_{x \rightarrow 1/2} \frac{2x^{2}+3x-2}{2x-1}$
    d.  $\displaystyle \lim_{x \rightarrow -5/4} \frac{8x^{2}-2x-15}{4x+5}$

3.  Evaluate each limit, or explain why it does not exist.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 1} \frac{x^{2} -3}{x^{2} - x -2}$
    b.  $\displaystyle \lim_{x \rightarrow -5/2} \frac{4x^{2} - 25}{2x+5}$
    c.  $\displaystyle \lim_{x \rightarrow 2} \frac{5x+2}{3x^{2} +6}$
    d.  $\displaystyle \lim_{x \rightarrow 2/3} \frac{x^{2} -3x-4}{3x^{2}+x-2}$
    e.  $\displaystyle \lim_{x \rightarrow -3} \frac{x^{2}+6x + 9}{x^{2}+2x-3}$
    f.  $\displaystyle \lim_{x \rightarrow 2} \frac{x^{3}+2x^{2}-x-2}{3x^{2}-3x - 6}$

4.  Determine $\displaystyle \lim_{x \rightarrow a^{+}} f(x)$, $\displaystyle \lim_{x \rightarrow a^{-}} f(x)$, and $\displaystyle \lim_{x \rightarrow a} f(x)$ for the given piecewise function and given value of $a$. (The answer can be a real number, $+\infty$, $-\infty$ or “does not exist.”) Determine whether $f(x)$ is continuous at $x=a$.

    <!-- -->

    a.  $a = \dfrac{1}{2}$ and $f(x) = \begin{cases} \dfrac{3x^{2}}{2x-1} &\text{if } x \neq \dfrac{1}{2} \\ 3 &\text{if } x = \dfrac{1}{2}\\ \end{cases}$
    b.  $a = 1$ and $f(x) = \begin{cases} x^{2}+2 &\text{if } x \geq 1 \\ 4-x &\text{if } x \lt 1 \\ \end{cases}$
    c.  $a = -2$ and $f(x) = \begin{cases} \dfrac{x+2}{x^{2} + x - 2} &\text{if } x \lt -2 \\ -\dfrac{1}{3} &\text{if } x = -2 \\ \dfrac{x-1}{x+2} &\text{if } x \gt -2 \\ \end{cases}$
    d.  $a = 3$ and $f(x) = \begin{cases} \dfrac{x-3}{x^{2} - 3x} &\text{if } x \gt 3 \\ \dfrac{x+1}{x+3} &\text{if } x\leq 3 \\ \end{cases}$

5.  Evaluate the following limits involving absolute values using one sided limits, or explain why the limits do not exist.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 3} \frac{\left\lvert x-3 \right\rvert}{x-3}$
    b.  $\displaystyle \lim_{x \rightarrow 2^{+}} \frac{x^{2} +x-6}{\left\lvert x-2 \right\rvert}$
    c.  $\displaystyle \lim_{x \rightarrow -(2/3)^{-}} \frac{\left\lvert 3x+2 \right\rvert (x-1)}{3x+2}$
    d.  $\displaystyle \lim_{x \rightarrow 5} \frac{(x-5)^{3}}{\left\lvert 5-x \right\rvert}$

6.  Determine all vertical asymptotes of the given function $f(x)$. For each vertical asymptote $x=a$, determine whether $f(x) \rightarrow \infty$ or $f(x) \rightarrow -\infty$ as $x \rightarrow a^{+}$ and $x \rightarrow a^{-}$.

    <!-- -->

    a.  $f(x) = \dfrac{x}{1-x^{2}}$
    b.  $f(x) = \dfrac{x^{2}}{1-x^{2}}$
    c.  $f(x) = \dfrac{x^{2} + 4x + 3}{x^{2} - x - 2}$
    d.  $f(x) = \dfrac{3x^{2} +1}{x^{2} + 4x+4}$

7.  For each of the following functions, determine all values of $A$ for which the function is continuous for all $x$, or explain why such a value does not exist.

    <!-- -->

    a.  $f(x) = \begin{cases} \dfrac{x^{2}-4}{x-2} &\text{if } x \neq 2 \\ A &\text{if } x = 2 \\ \end{cases}$
    b.  $g(x) = \begin{cases} \dfrac{x^{2}+2x-3}{x-1} &\text{if } x \lt 1 \\ A &\text{if } x = 1 \\ \dfrac{x^{2}-2x-3}{x-1} &\text{if } x \gt 1 \end{cases}$
    c.  $h(x) = \begin{cases} 2x^{2} - 5x -1 &\text{if } x \geq A \\ 2 &\text{if } x \lt A \end{cases}$

8.  Evaluate the following limits. For the limits in parts b) and c), explain the meaning of the limit in terms of instantaneous rates of change.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow 2}\left( \frac{1}{x-2} - \frac{4}{x^{2}-4}\right)$
    b.  $\displaystyle \lim_{h \rightarrow 0} \frac{(-3+h)^{2} - 9 }{h}$
    c.  $\displaystyle \lim_{h \rightarrow 0} \frac{\tfrac{1}{5 + h} - \tfrac{1}{5}}{h}$
    d.  $\displaystyle \lim_{x \rightarrow -7} \frac{\tfrac{1}{7} + \tfrac{1}{x}}{~~7 + x~~}$
    e.  $\displaystyle \lim_{t \rightarrow 0} \left(\frac{2}{t} - \frac{1}{t+ t^{2}}\right)$
    f.  $\displaystyle \lim_{y\rightarrow 1} \left[\frac{1}{1-y}\left(\frac{6}{y+5} - \frac{1}{3y-2}\right)\right]$

9.  Sketch a possible graph of a function, $g(x)$, that is continuous for all $x$ with the following two exceptions:

    <!-- -->

    -   An infinite discontinuity at $x=3$ with $\displaystyle \lim_{x \rightarrow 3^{-}} f(x) \rightarrow \infty$ and $\displaystyle \lim_{x \rightarrow 3^{+}} f(x) \rightarrow -\infty$.
    -   A removable discontinuity at $x=-1$ that can be removed by setting $f(-1) = 2$.

10. Find the equation of a rational function that satisfies the conditions in question 9.

11. Is there a value of $k$ for which $\displaystyle \lim_{x\to-2}\dfrac{kx^2 - 6x + 3 - k}{x^2 + 3x + 2}$ exists? If so, find $k$ and find the values of the limit.

??? success "Answers"

    1.  <!-- -->

        a.  $3$
        b.  $0$
        c.  $\pi^{3}$
        d.  $7$

    2.  <!-- -->

        a.  $-2$
        b.  $1$
        c.  $\frac{5}{2}$
        d.  $-\frac{11}{2}$

    3.  <!-- -->

        a.  $1$
        b.  $-10$
        c.  $\dfrac{2}{3}$
        d.  Does not exist: $\displaystyle \lim_{x \rightarrow (2/3)^{+}} \frac{x^{2} -3x-4}{3x^{2}+x-2} \rightarrow -\infty$ and $\displaystyle \lim_{x \rightarrow (2/3)^{-}} \frac{x^{2} -3x-4}{3x^{2}+x-2} \rightarrow \infty$
        e.  $0$
        f.  Does not exist: $\displaystyle \lim_{x \rightarrow 2^{+}} \frac{x^{3}+2x^{2}-x-2}{3x^{2}-3x - 6}\ \rightarrow +\infty$ and $\displaystyle \lim_{x \rightarrow 2^{-}} \frac{x^{3}+2x^{2}-x-2}{3x^{2}-3x - 6}\ \rightarrow -\infty$

    4.  <!-- -->

        a.  $\displaystyle \lim_{x \rightarrow (1/2)^{+}} f(x) \rightarrow \infty, \lim_{x \rightarrow (1/2)^{-}} f(x) \rightarrow -\infty$. So, $\displaystyle\lim_{x \rightarrow (1/2)}f(x)$ does not exist; $f(x)$ is discontinuous at $x=\frac{1}{2}$.
        b.  $\displaystyle \lim_{x \rightarrow 1^{+}} f(x) = 3, \lim_{x \rightarrow 1^{-}} f(x) = 3, \lim_{x \rightarrow 1} f(x) = 3$. Since $f(1) = 3$, $f(x)$ is continuous at $x=1$.
        c.  $\displaystyle \lim_{x \rightarrow -2^{-}} f(x) = -\frac{1}{3}, f(-2) = -\frac{1}{3}, \lim_{x \rightarrow -2^{+}} f(x) \rightarrow -\infty$. So $\displaystyle \lim_{x \rightarrow -2} f(x)$ does not exist; $f(x)$ is discontinuous at $x=-2$.
        d.  $\displaystyle \lim_{x \rightarrow 3^{+}} f(x) = \frac{1}{3}, \lim_{x \rightarrow 3^{-}} f(x) = \frac{2}{3}, \lim_{x \rightarrow 3^{+}} f(x) \neq \lim_{x \rightarrow 3^{-}} f(x)$ so $\displaystyle \lim_{x \rightarrow 3} f(x)$ does not exist; $f(x)$ is discontinuous at $x= 3$.

    5.  <!-- -->

        a.  Does not exist: $\displaystyle \lim_{x \rightarrow 3^{+}} \frac{\left\lvert x-3 \right\rvert}{x-3} = 1$, $\displaystyle \lim_{x \rightarrow 3^{-}} \frac{\left\lvert x-3 \right\rvert}{x-3} = -1$
        b.  $5$
        c.  $\dfrac{5}{3}$
        d.  $0$

    6.  <!-- -->

        a.  Vertical asymptotes at $x=1$ and $x=-1$.

            $$
            \begin{align*} \lim_{x \rightarrow -1^{-}} \frac{x}{(1-x)(1+x)} \rightarrow \infty \\ \lim_{x \rightarrow -1^{+}} \frac{x}{(1-x)(1+x)} \rightarrow -\infty \\ \lim_{x \rightarrow 1^{-}} \frac{x}{(1-x)(1+x)} \rightarrow \infty \\ \lim_{x \rightarrow 1^{+} }\frac{x}{(1-x)(1+x)} \rightarrow -\infty \end{align*}
            $$

        b.  Vertical asymptotes at $x=1$ and $x=-1$.

            $$
            \begin{align*} \lim_{x \rightarrow -1^{-}} \frac{x^{2}}{(1-x)(1+x)} \rightarrow -\infty \\ \lim_{x \rightarrow -1^{+}} \frac{x^{2}}{(1-x)(1+x)} \rightarrow \infty \\ \lim_{x \rightarrow 1^{-}} \frac{x^{2}}{(1-x)(1+x)} \rightarrow \infty \\ \lim_{x \rightarrow 1^{+} }\frac{x^{2}}{(1-x)(1+x)} \rightarrow -\infty \end{align*}
            $$

        c.  Removable discontinuity at $x = -1$, vertical asymptote at $x = 2$. If $x \neq -1$,

            $$
            \begin{align*} \lim_{x \rightarrow 2^{-}} \dfrac{(x+3)(x+1)}{(x-2)(x+1)} \rightarrow -\infty\\ \lim_{x \rightarrow 2^{+}} \dfrac{(x+3)(x+1)}{(x-2)(x+1)} \rightarrow \infty \\ \end{align*}
            $$

        d.  Vertical asymptote at $x = -2$.

            $$
            \begin{align*} \lim_{x \rightarrow -2^{-}} f(x) \rightarrow \infty\\ \lim_{x \rightarrow -2^{+}} f(x) \rightarrow \infty \\ \end{align*}
            $$

    7.  <!-- -->

        a.  $A=4$
        b.  No such $A$ exists as $\displaystyle \lim_{x \rightarrow 1^{+}} f(x) \rightarrow -\infty$
        c.  $A=3$ and $A = - \dfrac{1}{2}$

    8.  <!-- -->

        a.  $\frac{1}{4}$
        b.  $-6$; limit is calculating the instantaneous rate of change of the function $f(x) = x^{2}$ at $x = -3$
        c.  $-\frac{1}{25}$; limit is calculating the instantaneous rate of change of the function $f(x) = \frac{1}{x}$ at $x =5$
        d.  $-\frac{1}{49}$
        e.  Does not exist
        f.  $-\frac{17}{6}$

    9.  One possible graph is\
        ![Vertical asymptote at x=3, hole at (-1,2), f(-1)=3, positive for x3, negative for x3](../../../assets/cemc/calculus-and-vectors/83c342a5-answer9.png)

    10. $f(x) = \dfrac{8x+8}{2x - x^{2} + 3}$

    11. $k = -5$, the limit is $-14$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $\displaystyle \lim_{x \rightarrow 1} (1-x^{2}) = 1-1^{2} = 0$ and $\displaystyle \lim_{x \rightarrow 1}(x-1) = 1-1= 0$, this quotient is indeterminate $\frac{0}{0}$. Factoring the numerator gives

            $$
            \begin{align*} \lim_{x \rightarrow 1}\frac{1-x^{2}}{x-1} &= \lim_{x \rightarrow 1}\frac{(1-x)(1+x)}{x-1}\\ &= \lim_{x \rightarrow 1} ~ -(x + 1) & \text{since } x \neq 1\\ &= -(1+1)\\ &= -2 \end{align*}
            $$

        b.  Since $\displaystyle \lim_{x \rightarrow -2} (x^2+5x+6) = (-2)^2+5(-2)+6 = 0$ and $\displaystyle \lim_{x \rightarrow -2}(x+2) = (-2)+2= 0$, this quotient is indeterminate $\frac{0}{0}$. Factoring the numerator gives

            $$
            \begin{align*} \lim_{x \rightarrow -2}\frac{x^{2}+5x+6}{x+2} &= \lim_{x \rightarrow -2}\frac{(x+2)(x+3)}{x+2}\\ &= \lim_{x \rightarrow -2} ~ (x+3) & \text{since } x \neq -2 \\ &= -2+3\\ &= 1 \end{align*}
            $$

        c.  Since $\displaystyle \lim_{x \rightarrow 1/2} (2x^{2}+3x-2) = \left(\frac{1}{2}\right)^{2} +3\left(\frac{1}{2}\right) - 2 = 0$ and $\displaystyle \lim_{x \rightarrow 1/2} (2x-1) = 2\left(\frac{1}{2}\right)-1=0$, this quotient is indeterminate $\frac{0}{0}$. Factoring the numerator gives

            $$
            \begin{align*} \lim_{x \rightarrow 1/2}\frac{2x^{2}+3x-2}{2x-1} &= \lim_{x \rightarrow 1/2}\frac{(2x-1)(x+2)}{2x-1}\\ &= \lim_{x \rightarrow 1/2} ~ (x+2) & \text{since } x \neq \frac{1}{2} \\ &= \frac{1}{2}+2\\ &= \frac{5}{2} \end{align*}
            $$

        d.  Since $\displaystyle \lim_{x \rightarrow -5/4} (8x^{2}-2x-15) = \left(-\frac{5}{4}\right)^{2} -2\left(-\frac{5}{4}\right) - 15 = 0$ and $\displaystyle \lim_{x \rightarrow -5/4} (4x+5) = 4\left(-\frac{5}{4}\right)+5=0$, this quotient is indeterminate $\frac{0}{0}$. Factoring the numerator,

            $$
            \begin{align*} \lim_{x \rightarrow -5/4}\frac{8x^{2}-2x-15}{4x+5} &= \lim_{x \rightarrow -5/4}\frac{(2x-3)(4x+5)}{4x+5}\\ &= \lim_{x \rightarrow -5/4} ~ (2x-3) & \text{since } x \neq -\frac{5}{4} \\ &= 2\left(-\frac{5}{4}\right)-3\\ &= -\frac{11}{2} \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $f(x) = \dfrac{3x^{2}}{2x-1}$ for all $x \neq \dfrac{1}{2}$, we have

            $$
            \lim_{x \rightarrow (1/2)^{+}} f(x) = \lim_{x \rightarrow (1/2)^{+}} \frac{3x^{2}}{2x-1} \rightarrow \infty
            $$

            and

            $$
            \lim_{x \rightarrow (1/2)^{-}} f(x) = \lim_{x \rightarrow (1/2)^{-}} \frac{3x^{2}}{2x-1} \rightarrow -\infty.
            $$

            Therefore, $\displaystyle \lim_{x \rightarrow (1/2)}f(x)$ does not exist and $f(x)$ is discontinuous at $x=\frac{1}{2}$.

        b.  We have $f(x) = x^{2}+2$ for all $x \geq 1$, and so

            $$
            \lim_{x \rightarrow 1^{+}} f(x) = \lim_{x \rightarrow 1^{+}} (x^{2}+2) = 1^{2} + 2 = 3.
            $$

            We have $f(x) = 4-x$ for all $x \lt 1$, and so

            $$
            \lim_{x \rightarrow 1^{-}} f(x) = \lim_{x \rightarrow 1^{-}} (4-x) = 4-1 = 3.
            $$

            Since

            $$
            \lim_{x \rightarrow 1^{+}} f(x) = \lim_{x \rightarrow 1^{-}} f(x) = 3
            $$

            we have $\displaystyle \lim_{x \rightarrow 1} f(x)=3$. Since $f(1) = 3$, $f(x)$ is continuous at $x=1$.

        c.  Since $f(x) = \dfrac{x+2}{x^{2}+x-2}$ for $x \lt -2$, we have

            $$
            \lim_{x \rightarrow -2^{-}} f(x) = \lim_{x \rightarrow -2^{-}} \frac{x+2}{x^{2}+x-2} = \lim_{x \rightarrow -2^{-}} \frac{x+2}{(x+2)(x-1)} \overbrace{=}^{x\neq-2} \lim_{x \rightarrow -2^{-}} \frac{1}{x-1} = \frac{1}{-2-1}=-\frac{1}{3}.
            $$

            Note that this is equal to $f(-2) = -\frac{1}{3}$.

            Since $f(x) = \dfrac{x-1}{x+2}$ for $x \gt 2$, we have

            $$
            \lim_{x \rightarrow -2^{+}} f(x) = \lim_{x \rightarrow -2^{+}} \frac{x-1}{x+2} \rightarrow -\infty.
            $$

            Therefore, $\displaystyle \lim_{x \rightarrow -2} f(x)$ does not exists and so $f(x)$ is discontinuous at $x=-2$.

        d.  Since $f(x) = \dfrac{x-3}{x^{2}-3x}$ when $x \gt 3$, we have

            $$
            \lim_{x \rightarrow 3^{+}} f(x) = \lim_{x \rightarrow 3^{+}} \frac{x-3}{x^{2}-3x} = \lim_{x \rightarrow 3^{+}} \frac{x-3}{x(x-3)}\overbrace{=}^{x\neq 3} \lim_{x \rightarrow 3^{+}}\frac{1}{x} = \frac{1}{3}
            $$

            Since $f(x) = \dfrac{x+1}{x+3}$ when $x \leq 3$, and the function $\dfrac{x+1}{x+3}$ is continuous at $x = 3$, we have

            $$
            \lim_{x \rightarrow 3^{-}} f(x) = \lim_{x \rightarrow 3^{-}} \frac{x+1}{x+3} = \frac{3+1}{3+3} = \frac{2}{3}.
            $$

            Since

            $$
            \lim_{x \rightarrow 3^{+}} f(x) \neq \lim_{x \rightarrow 3^{-}} f(x),
            $$

            we have that $\displaystyle \lim_{x \rightarrow 3} f(x)$ does not exist and so $f(x)$ is discontinuous at $x= 3$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Since $f(x) = \dfrac{x}{(1-x)(1+x)}$, the function has vertical asymptotes at $x=1$ and $x=-1$.

            $$
            \begin{align*} \lim_{x \rightarrow -1^{-}} \frac{x}{(1-x)(1+x)} \rightarrow \frac{(-1)}{(2)(0^{-})}&= \infty \\ \lim_{x \rightarrow -1^{+}} \frac{x}{(1-x)(1+x)} \rightarrow \frac{(-1)}{(2)(0^{+})} &= -\infty \\ \lim_{x \rightarrow 1^{-}} \frac{x}{(1-x)(1+x)} \rightarrow \frac{(1)}{(0^{+})(2)}&= \infty \\ \lim_{x \rightarrow 1^{+} }\frac{x}{(1-x)(1+x)} \rightarrow \frac{(1)}{(0^{-})(2)} &= -\infty \end{align*}
            $$

        b.  Since $f(x) = \dfrac{x^{2}}{(1-x)(1+x)}$, the function has vertical asymptotes at $x=1$ and $x=-1$.

            $$
            \begin{align*} \lim_{x \rightarrow -1^{-}} \frac{x^{2}}{(1-x)(1+x)} \rightarrow \frac{(1)}{(2)(0^{-})}&= -\infty \\ \lim_{x \rightarrow -1^{+}} \frac{x^{2}}{(1-x)(1+x)} \rightarrow \frac{(1)}{(2)(0^{+})} &= \infty \\ \lim_{x \rightarrow 1^{-}} \frac{x^{2}}{(1-x)(1+x)} \rightarrow \frac{(1)}{(0^{+})(2)}&= \infty \\ \lim_{x \rightarrow 1^{+} }\frac{x^{2}}{(1-x)(1+x)} \rightarrow \frac{(1)}{(0^{-})(2)} &= -\infty \end{align*}
            $$

        c.  Since $f(x) = \dfrac{x^{2}+4x+3}{x^{2}-x-2} = \dfrac{(x+3)(x+1)}{(x-2)(x+1)}$, the function has a removable discontinuity at $x = -1$ and a vertical asymptote at $x = 2$. If $x \neq -1$, then we have

            $$
            \begin{align*} \lim_{x \rightarrow 2^{-}} \dfrac{(x+3)(x+1)}{(x-2)(x+1)} &= \lim_{x \rightarrow 2^{-}} \dfrac{(x+3)}{(x-2)} \rightarrow \frac{(5)}{(0^{-})} \rightarrow -\infty\\ \lim_{x \rightarrow 2^{+}} \dfrac{(x+3)(x+1)}{(x-2)(x+1)} &= \lim_{x \rightarrow 2^{+}} \dfrac{(x+3)}{(x-2)} \rightarrow \frac{(5)}{(0^{+})} \rightarrow \infty \\ \end{align*}
            $$

        d.  Since $f(x) = \dfrac{3x^{2}+1}{(x+2)^{2}}$, the function has a vertical asymptote at $x = -2$.

            $$
            \begin{align*} \lim_{x \rightarrow -2^{-}} \dfrac{3x^{2}+1}{(x+2)^{2}} \rightarrow \frac{(13)}{(0^{-})^{2}} \rightarrow \infty\\ \lim_{x \rightarrow -2^{+}} \dfrac{3x^{2}+1}{(x+2)^{2}} \rightarrow \frac{(13)}{(0^{+})^{2}} \rightarrow \infty \\ \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  First, we note that $f(x) = \dfrac{1}{x-2} - \dfrac{4}{x^{2}-4}$ is undefined at $x=2$, and so $f(x)$ is discontinuous at $x=2$. Writing $f(x)$ as a rational function:

            $$
            \begin{align*} f(x) &= \frac{1}{x-2} - \frac{4}{x^{2}-4} = \frac{1}{x-2} - \frac{4}{(x+2)(x-2)}\\ &= \frac{x+2}{(x-2)(x+2)} - \frac{4}{(x+2)(x-2)} \\ &= \frac{x+2 - 4}{(x-2)(x+2)} \\ &= \frac{x-2}{(x-2)(x+2)} \end{align*}
            $$

            If $x \neq 2$, then we have $\displaystyle \lim_{x \rightarrow 2} f(x) = \displaystyle \lim_{x \rightarrow 2} \frac{1}{x+2} = \frac{1}{2+2} = \frac{1}{4}$.

        b.  This quotient is indeterminate $\left(\frac{0}{0}\right)$. Expanding the numerator and simplifying gives

            $$
            \begin{align*} \lim_{h \rightarrow 0} \frac{(-3+h)^{2} - 9 }{h} &= \lim_{h \rightarrow 0}\frac{(9 - 6h + h^{2}) - 9 }{h} \\ &= \lim_{h \rightarrow 0}\frac{h(h-6) }{h}\\ &= \lim_{h \rightarrow 0}(h-6)\\ &= 0-6 \\ &= -6 \end{align*}
            $$

            This limit is calculating the instantaneous rate of change of the function $f(x) = x^{2}$ at $x = -3$.

        c.  This quotient is indeterminate $\left(\frac{0}{0}\right)$. Expanding the numerator and simplifying gives

            $$
            \begin{align*} \lim_{h \to 0} ~ \dfrac{\tfrac{1}{5 + h} - \tfrac{1}{5}}{h} &= \lim_{h \to 0} ~ \dfrac{\tfrac{5 - (5 + h)}{5(5 + h)}}{h} \\ &= \frac{\tfrac{-h}{5(5 + h)}}{h} \\ &= \frac{-1}{5(5 + h)} \\ &= -\frac{1}{5(5 + 0)} \\ &= -\dfrac{1}{25} \end{align*}
            $$

            This limit is calculating the instantaneous rate of change of the function $f(x) = \dfrac{1}{x}$ at $x =5$.

        d.  The function $f(x) = \dfrac{\frac{1}{7} + \frac{1}{x}}{~~7 + x~~}$ is undefined, and hence discontinuous, at $x = -7$. Writing $f(x)$ as a rational function:

            $$
            \begin{align*} f(x) &= \frac{\frac{1}{7} + \frac{1}{x}}{~~7 + x~~} \\ \\ &=\frac{\frac{x}{7x} + \frac{7}{7x}}{~~7 + x~~}\\ \\ &= \frac{\frac{x+7}{7x} }{~~7 + x~~} \\ \\ &= \frac{x+7}{7x(7+x)} \end{align*}
            $$

            If $x \neq -7$, then we have

            $$
            \lim_{x \rightarrow -7} f(x) = \lim_{x \rightarrow -7} \frac{x+7}{7x(7+x)} = \lim_{x \rightarrow -7} \frac{1}{7x} = -\dfrac{1}{49}
            $$

        e.  Since $f(t) = \dfrac{2}{t} - \dfrac{1}{t+t^{2}}$, $f$ is undefined, and hence discontinuous, at $t=0$. Again, we start by writing $f(t)$ as a rational function

            $$
            f(t) = \frac{2}{t} - \frac{1}{t(t+1)} = \frac{2(t+1)}{t(t+1)} - \frac{1}{t(t+1)} = \frac{2t+2-1}{t(t+1)} = \frac{2t+1}{t(t+1)}
            $$

            As $t \rightarrow 0^{+}$, we have $f(x) \approx \dfrac{(1)}{(0^{+})(1)} \rightarrow \infty$ and as $t \rightarrow 0^{-}$, we have $f(x) \approx \dfrac{(1)}{(0^{-})(1)} \rightarrow -\infty$. Therefore, $\displaystyle \lim_{t \rightarrow 0} f(t)$ does not exist.

        f.  The function $f(y) =\dfrac{1}{1-y}\left(\dfrac{6}{y+5} - \dfrac{1}{3y-2}\right)$ is undefined at $y=1$. Express $f(y)$ as a rational function to determine the limit.

            $$
            \begin{align*} f(y) &=\dfrac{1}{1-y}\left(\dfrac{6}{y+5} - \dfrac{1}{3y-2}\right) \\ &= \dfrac{1}{1-y}\left(\dfrac{6(3y-2)}{(y+5)(3y-2)} - \dfrac{y+5}{(y+5)(3y-2)}\right) \\ &= \frac{1}{1-y}\left(\frac{(18y-12) - (y+5)}{(y+5)(3y-2)}\right)\\ &= \frac{1}{1-y}\left(\frac{17y-17}{(y+5)(3y-2)}\right)\\ &= \frac{1}{1-y}\left(\frac{-17(1-y)}{(y+5)(3y-2)}\right) \end{align*}
            $$

            So if $y \neq 1$, then we have

            $$
            \lim_{y \rightarrow 1} f(y) = \lim_{y \rightarrow 1}\frac{1}{1-y}\left(\frac{-17(1-y)}{(y+5)(3y-2)}\right) = \lim_{y \rightarrow 1}\frac{-17}{(y+5)(3y-2)} = \frac{-17}{(6)(1)} = - \frac{17}{6}
            $$

    9.  There is no solution provided for this question.

    10. Since the rational function $f(x)$ described in question 9 has discontinuities at $x=-1$ and $x=3$, we must have

        $$
        f(x) = \dfrac{g(x)}{h(x) (x+1)(x-3)}
        $$

        for some polynomials $g(x)$ and $h(x)$. Since the discontinuity at $x=-1$ is removable, we must have a factor of $x+1$ in the numerator as well. Since there is a vertical asymptote at $x=3$, we must have no factor of $x-3$ in the numerator. Therefore, we have

        $$
        f(x) = \dfrac{g(x)(x+1)}{h(x) (x+1)(x-3)}
        $$

        where $g(x)$ and $h(x)$ are polynomials and $g(x)$ does not have $x-3$ as a factor.

        We now verify that the function

        $$
        f(x) =\dfrac{(x+1)}{(x+1)(x-3)}
        $$

        satisfies the given properties. Observe that

        $$
        \lim_{x \rightarrow 3^{-}} \dfrac{(x+1)}{(x+1)(x-3)} = \lim_{x \rightarrow 3^{-} } \frac{1}{x-3} \rightarrow - \infty
        $$

        and

        $$
        \lim_{x \rightarrow 3^{+}} \dfrac{(x+1)}{(x+1)(x-3)} = \lim_{x \rightarrow 3^{+} } \frac{1}{x-3} \rightarrow \infty
        $$

        so $f(x)$ does not satisfy property i. To fix this, multiply the function by $-1$ to obtain $f(x) = \dfrac{(x+1)}{(x+1)(3-x)}$.

        For the function to satisfy property ii, we need

        $$
        \lim_{x \rightarrow -1} f(x) = 2.
        $$

        We have

        $$
        \lim_{x \rightarrow -1} \dfrac{(x+1)}{(x+1)(3-x)} = \lim_{x\rightarrow -1} \frac{1}{3-x} = \frac{1}{4}
        $$

        so we may obtain the desired condition by multiplying $f(x)$ by $8$.

        Therefore, one function that satisfies the properties from question 9 is

        $$
        f(x) = \dfrac{8(x+1)}{(x+1)(3-x)} = \frac{8x+8}{2x - x^{2} + 3}
        $$

    11. There is no solution provided for this question.
