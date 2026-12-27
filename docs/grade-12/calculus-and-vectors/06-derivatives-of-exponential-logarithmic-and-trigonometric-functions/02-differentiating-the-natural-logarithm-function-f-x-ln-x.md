---
title: "Differentiating the Natural Logarithm Function: \\( f(x)=\\ln(x) \\)"
source: "https://courseware.cemc.uwaterloo.ca/11/24/assignments/190"
course: "Calculus and Vectors"
---

# Differentiating the Natural Logarithm Function: \\( f(x)=\\ln(x) \\)

## Lesson Part 1

### Introduction

Recall that the function $f(x) = e^x$ has the inverse function $f^{-1}(x) = \ln(x)$.

Let's investigate the slope of the tangent to many points along the curve of $f(x)=\ln(x)$ by using the following Maple investigation. In this investigation, you will see the graph of $f(x)=\ln(x)$ and a tangent drawn at one point on the left side of the graph. Maple has calculated the slope of this tangent and then plotted the $x$-coordinate of the point of tangency with the value of the slope of the tangent at that point. As you click on the point of tangency and drag this point towards the right side of the grid, you will see many points plotted. These points are the numerical values of the derivative of $f(x)=\ln(x)$. In other words, we are graphing $f'(x)$.

Try it now. Examine these points and visualize the function that would be created if we were to connect these values. If we were to connect these values, what function do you see?

## Investigation

See the investigation in the side navigation.

## Lesson Part 2

### Differentiating the Natural Logarithm Function

From the investigation, the first derivative function looked like the following graph. Where have we seen a graph that resembled this? Well, if we consider its properties, we might be able to pinpoint which function this is.

![the graph of y=ln(x) and its derivative](../../../assets/cemc/calculus-and-vectors/24d4ad2b-lnx.png)

The graph shown has a vertical asymptote of $x=0$ and a horizontal asymptote of $y=0$. Does this remind you of a parent function we have looked at in previous math courses?

The function $y=\dfrac{1}{x}$ has both of these properties, but since the domain of $f(x)=\ln(x)$ is $\{x\mid x \gt 0$, $x\in \mathbb{R} \}$, the derivative function will only be defined for $x \gt 0$. Also, the numerical values of the tangent slopes at $x$ seem to be the reciprocals, $\dfrac{1}{x}$. So when $x=2$, $y=\dfrac{1}{2}$; when $x=3$, $y=\dfrac{1}{3}$.

So, our educated guess is that the derivative of the function $f(x)=\ln(x)$ is $f'(x)=\dfrac{1}{x}$.

Let's use an algebraic method to determine the derivative of $\ln(x)$. In other words, confirm that the derivative of $f(x)=\ln(x)$ is $f'(x)=\dfrac{1}{x}$.

This time, rather than using the definition of the derivative, we are going to use the differentiation rules that we already know. We begin by converting $y=\ln(x)$ into an exponential function because this is a rule of differentiation that we have previously learned.

The equation:

$$
y=\ln(x)
$$

converts to:

$$
e^y=e^{\ln(x) }=x
$$

by exponentiating both sides of the equation.

Now, let's implicitly differentiate this equation with respect to $x$.

$$
\begin{align*} \dfrac{d}{dx} \Big (e^y \Big )&=\dfrac{d}{dx} \Big ( x\Big )&\\ e^y\left ( \dfrac{dy}{dx}\right )&=1&\text{(by the chain rule)}\\ \dfrac{dy}{dx}&=\dfrac{1}{e^y} \end{align*}
$$

But from above, we know that $e^y=x$. Therefore,

$$
\dfrac{dy}{dx}=\dfrac{1}{x}
$$

**The Derivative of the Natural Logarithm: $f(x)=\ln(x)$**

If $f(x) = \ln(x)$, then $f'(x) = \dfrac{1}{x}$ for all $x \gt 0$.

## Lesson Part 3

### Examples

So we have a new differentiation rule. Let's put this rule to use in an example.

#### Example 1

Differentiate $y = \ln{(x^3)}$.

??? success "Solution"

    There are two methods that we could use to differentiate this expression. Let's start with method $1$. In method $1$ we will use the chain rule.

    **Method 1: Chain Rule**

    The function $y = \ln{(x^3)}$ has inner function $u=x^3$ and outer function $y=\ln(u)$.

    To differentiate this composite function, we apply the chain rule:

    $$
    \begin{align*} \dfrac{dy}{dx}&=\left ( \dfrac{dy}{du}\right ) \left(\dfrac{du}{dx}\right)\\ &= \dfrac{1}{u} \left( 3x^2 \right)\\ &= \dfrac{3x^2}{x^3}\\ &= \dfrac{3}{x} \text{ provided }x \gt 0 \end{align*}
    $$

    **Method 2: Applying Laws of Logarithms Before Differentiating**

    Recall the law of logarithm that states that $\log_{a} (x^n) = n \log_{a} (x)$.

    So the function $y = \ln(x^3)$ can be expressed as $y = 3 \ln(x)$.

    Now, let's differentiate this expression.

    $$
    \frac{dy}{dx} = 3 \left(\frac{1}{x}\right)=\frac{3}{x} \text{ provided }x \gt 0
    $$

    **Note:**

    We must always remember to consider the domain of $f(x)$ when differentiating to find $f'(x)$. Also, differentiation may introduce further constraints (e.g., the domain of $f(x)=x^{\frac{1}{3}}$ is $x\in \mathbb{R}$ but the domain of $f'(x)=\dfrac{1}{3x^{\frac{2}{3}}}$ is all $x\neq 0$). Once the domains of $f(x)$ and $f'(x)$ are determined, both of these restrictions must be stated for $f'(x)$. Remember to always include this after you differentiate a function.

### Check Your Understanding A

#### Question

Determine the derivative $\dfrac{dy}{dx}$ if $y= -5\ln(-x)$.

??? success "Answer"

    $\dfrac{dy}{dx}=-\dfrac{5}{x}$

    **Feedback**

    This is a composition of functions and so we will use the chain rule to differentiate.

    Let $u=-x$ , then $y=-5\ln(u)$. By the chain rule,

    $$
    \begin{align*} \dfrac{dy}{dx} &= \left(\dfrac{dy}{dx}\right)\left(\dfrac{du}{dx}\right) \\ &= \left(-\dfrac{5}{u}\right)\left(\dfrac{du}{dx}\right) \\ &= \left(-\dfrac{5}{(-x)}\right)\frac{d}{dx}(-x) \text{ as } u=-x \\ &= \left(\dfrac{5}{x}\right)(-1) \\ &= -\dfrac{5}{x} \end{align*}
    $$

## Lesson Part 4

### Examples

#### Example 2

Differentiate $y = \ln{\left(6x^{\frac{5}{3}}\right)}$, by first applying the chain rule. Then differentiate this expression again by applying the laws of logarithms before differentiating.

??? success "Solution"

    **Method 1: Chain Rule**

    The function $y = \ln{\left(6x^{\frac{5}{3}}\right)}$ has inner function $u=6x^{\frac{5}{3}}$ and outer function $y=\ln(u)$.

    To differentiate this composite function, we apply the chain rule.

    $$
    \begin{align*} \dfrac{dy}{dx}&=\left ( \dfrac{dy}{du}\right ) \left(\dfrac{du}{dx}\right)&\\ &= \dfrac{1}{u}\left[6\left(\dfrac{5}{3} x^{\frac{2}{3}}\right)\right]&\\ &= \dfrac{10x^{\frac{2}{3}}}{6x^{\frac{5}{3}}}& \text{substitute }u=6x^{\frac{5}{3}}\\ &=\dfrac{5}{3x}&\text{simplify} \end{align*}
    $$

    Now what is the domain of the derivative? The function $\dfrac{5}{3x}$ is defined for all $x\neq 0$. But careful, as this is not the domain of $\dfrac{dy}{dx}$.

    Since $y=\ln\left(6x^{\frac{5}{3}}\right)$, the domain of $y=f(x)$ is $x\gt 0$. This is because if $x\leq0$, then $x^{\frac{5}{3}}$ is also less than or equal to $0$. And so $y=f(x)$ would not be defined there. Therefore, the derivative cannot be defined on any $x\leq0$, as we cannot talk about the derivative at a point that is not in the domain of $y=f(x)$.

    Since $\dfrac{5}{3x}$ is defined for all $x\neq 0$ (and in particular, for all $x\gt 0$) the domain of the derivative $\dfrac{dy}{dx}=\dfrac{5}{3x}$ is also $x\gt 0$.

    **Method 2: Logarithm Laws**

    In method two, we'll use the laws of logarithms before differentiating. Recall the law of logarithm that states that $\log_{a} (xy) = \log_{a} (x) + \log_{a} (y)$ if $x,\ y\gt 0$.

    So the function $y = \ln{(6x^{\frac{5}{3}})}$ can be expressed as

    $$
    \begin{align*} y&= \ln(6) + \ln\left(x^{\frac{5}{3}}\right)&\\ &= \ln(6) + \dfrac{5}{3}\ln(x) &\text{since }x\gt 0 \end{align*}
    $$

    When a function has two terms, we differentiate each of these terms separately. So let's look at the first term, which is $\ln(6)$. Since $\ln(6)$ is a constant, differentiating this term will lead us to $0$. So really, we just have to differentiate the expression, $\dfrac{5}{3}\ln(x)$.

    So differentiating $y=\ln(6) + \dfrac{5}{3}\ln(x)$ gives

    $$
    \begin{align*} \frac{dy}{dx}&= 0 + \dfrac{5}{3} \left(\dfrac{1}{x}\right)\\ &= \dfrac{5}{3x} \end{align*}
    $$

    Again, we note that the domain of the derivative $\dfrac{dy}{dx}=\dfrac{5}{3x}$ is $x\gt 0$.

### Check Your Understanding B

#### Question

If $g(x)=-3+x+\ln(x-3)$ then determine $g^{\prime}(4)$.

??? success "Answer"

    $g^{\prime}(4)=2$

    **Feedback**

    Let $h(x)=-3+x$ and $f(x)=\ln(x-3)$.

    Then $h^{\prime} (x) = 1$ and $f^{\prime} (x) = \left(\dfrac{1}{x-3}\right)$.

    By the derivative sum rule, we have

    $$
    \begin{align*} g^{\prime} (x) &= h^{\prime} (x) + f^{\prime} (x) \\ &= 1 + \left(\dfrac{1}{x-3}\right) \end{align*}
    $$

    and so

    $g^{\prime} (4) = (1) +\dfrac{1}{4-3}=1+1=2$

    Lesson Part 5

### Examples

#### Example 3

Differentiate $y = \ln{\left(\dfrac{x+3}{x^3}\right)}$.

??? success "Solution"

    Before differentiating $y = \ln{\left(\dfrac{x+3}{x^3}\right)}$, did you remember to consider its domain? Let's consider it now.

    The expression $\dfrac{x+3}{x^3}$ is not defined when $x=0$.

    To find the $\ln$ of this expression, we must have $\dfrac{x+3}{x^3} \gt 0$. This will only occur when $x \gt 0$ or $x \lt -3$.

    Thus, the domain of the function $y = \ln{\left(\dfrac{x+3}{x^3}\right)}$ is $\{x\mid x \gt 0 \text{ or } x \lt -3, x\in \mathbb{R} \}$. Using graphing technology, we can see this domain.

    ![the graph of f(x)=ln(x+3)/(x^3)](../../../assets/cemc/calculus-and-vectors/442582c0-example3.png)

    We could apply the chain rule to differentiate this composite function. This would require us to differentiate the inner function, $u = \dfrac{x + 3}{x^3}$ using quotient rule, then substituting this derivative for $\dfrac{du}{dx}$ in $\dfrac{dy}{dx} = \left (\dfrac{dy}{du}\right )\left(\dfrac{du}{dx}\right)$. This method would be more complicated than using the laws of logarithms to first modify the function before differentiating.

    So instead, let's recall the law of logarithm that states that $\log_{a} \left(\dfrac{x}{y}\right) = \log_{a} (x) - \log_{a} (y)$.

    So the function $y = \ln{\left(\dfrac{x+3}{x^3}\right)}$ can be expressed as

    $$
    \begin{align*} y&= \ln(x + 3) - \ln{(x^3)}\\ &= \ln{(x + 3)} - 3 \ln(x) \end{align*}
    $$

    Differentiating this expression gives,

    $$
    \begin{align*} \dfrac{dy}{dx}&= \dfrac{1}{(x+3)} (1)- 3 \left(\dfrac{1}{x}\right)\\ &= \dfrac{1}{x+3}- \dfrac{3}{x} \end{align*}
    $$

    provided $x \gt 0$ or $x \lt -3$.

    **Note:**

    Using the law of logarithm hides part of the restriction on the domain of the original function. That is one reason why it is very important to always consider the domain of $f(x)$ and $f'(x)$ as we differentiate logarithmic functions, especially when we are using laws of logarithms to modify the original function.

### Check Your Understanding C

#### Question

Suppose that $f(x)=\ln(5g(x))$ and $g^{\prime}(-8)=4$. Determine the exact value of $f^{\prime}(-8)$.

??? success "Answer"

    $f^{\prime}(-8) = \dfrac{4}{5}$

    **Feedback**

    By the chain rule, we have

    $f^{\prime}(x) = \dfrac{1}{5g(x)} 5g^{\prime}(x)=\dfrac{g^{\prime}(x)}{g(x)}$

    Since $g(-8) = 5$ and $g^{\prime}(-8) = 4$, we have

    $f^{\prime}(-8) = \dfrac{g^{\prime}(-8)}{g(-8)} = \dfrac{4}{5}$

## Lesson Part 6

### Examples

Are you ready for a more challenging question? Let's try this one.

#### Challenge Question

Determine the equation of the tangent line drawn to the graph of $y=x\ln(x)$, which has a slope of $3$.

??? success "Solution"

    If we are trying to find the equation of a tangent, we need two pieces of information to do so: we need the value of its slope and we need a point of tangency. Here we already know the value of the slope: it is $3$.To begin, we need to determine the position of the point of tangency to the curve $y=x\ln(x)$ that has a tangent line with slope $3$.

    So let's start by differentiating the function $y=x\ln(x)$:

    $$
    \begin{align*} \frac{dy}{dx}&=1(\ln(x) )+x\left(\dfrac{1}{x}\right) &\text{(applying the product rule)}\\ &=\ln(x) +1 &\text{provided }x \gt 0 \end{align*}
    $$

    Since the slope of the tangent is $3$, we know that $\dfrac{dy}{dx}=3$.

    Substituting $\dfrac{dy}{dx}=3$ into the derivative equation and solving for $x$, we have

    $$
    \begin{align*} 3&=\ln(x) +1\\ \ln(x) &=2 \end{align*}
    $$

    Converting the logarithmic equation into an exponential equation, gives

    $$
    x=e^2
    $$

    Now that we know that $x=e^2$, let's determine its corresponding value of $y$ by substituting $x=e^2$ into $y=x\ln(x)$,

    $$
    y=e^2\left(\ln{(e^2)}\right)=2e^2\left(\ln(e)\right)=2e^2(1)=2e^2
    $$

    Therefore, the point of tangency is at $\left(e^2,2e^2\right)$.

    Now, we use the slope-point equation of a line, $y-y_1=m(x-x_1)$, along with the slope value $3$ and point of tangency $\left(e^2,2e^2\right)$ to determine the equation of the tangent.

    $$
    \begin{align*} y-2e^2&=3\left(x-e^2\right)\\ y&=3x-3e^2+2e^2\\ &=3x-e^2 \end{align*}
    $$

    Therefore, the equation of the tangent line drawn to the graph of $y=x\ln(x)$ having a slope of $3$ is $y=3x-e^2$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

|   |   |
| --- | --- |
| **Lesson Question** | **Review Question** |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |
| Lesson Part 5: Check Your Understanding C | Question 03 |

## Review

### Question 01

Determine the derivative $\dfrac{dy}{dx}$ if $y= -5\ln(-x)$.

??? success "Answer"

    $\dfrac{dy}{dx}=-\dfrac{5}{x}$

    **Feedback**

    This is a composition of functions and so we will use the chain rule to differentiate.

    Let $u=-x$ , then $y=-5\ln(u)$. By the chain rule,

    $$
    \begin{align*} \dfrac{dy}{dx} &= \left(\dfrac{dy}{dx}\right)\left(\dfrac{du}{dx}\right) \\ &= \left(-\dfrac{5}{u}\right)\left(\dfrac{du}{dx}\right) \\ &= \left(-\dfrac{5}{(-x)}\right)\frac{d}{dx}(-x) \text{ as } u=-x \\ &= \left(\dfrac{5}{x}\right)(-1) \\ &= -\dfrac{5}{x} \end{align*}
    $$

### Question 02

If $g(x)=-3+x+\ln(x-3)$ then determine $g^{\prime}(4)$.

??? success "Answer"

    $g^{\prime}(4)=2$

    **Feedback**

    Let $h(x)=-3+x$ and $f(x)=\ln(x-3)$.

    Then $h^{\prime} (x) = 1$ and $f^{\prime} (x) = \left(\dfrac{1}{x-3}\right)$.

    By the derivative sum rule, we have

    $$
    \begin{align*} g^{\prime} (x) &= h^{\prime} (x) + f^{\prime} (x) \\ &= 1 + \left(\dfrac{1}{x-3}\right) \end{align*}
    $$

    and so

    $g^{\prime} (4) = (1) +\dfrac{1}{4-3}=1+1=2$

### Question 03

Suppose that $f(x)=\ln(5g(x))$ and $g^{\prime}(-8)=4$. Determine the exact value of $f^{\prime}(-8)$.

??? success "Answer"

    $f^{\prime}(-8) = \dfrac{4}{5}$

    **Feedback**

    By the chain rule, we have

    $f^{\prime}(x) = \dfrac{1}{5g(x)} 5g^{\prime}(x)=\dfrac{g^{\prime}(x)}{g(x)}$

    Since $g(-8) = 5$ and $g^{\prime}(-8) = 4$, we have

    $f^{\prime}(-8) = \dfrac{g^{\prime}(-8)}{g(-8)} = \dfrac{4}{5}$

## Exercises

1.  Determine the derivatives of each of the given curves.

    <!-- -->

    a.  $y=\ln(3x)$
    b.  $y = \ln(5x+3)$
    c.  $y = \frac{1}{2} \ln(-x)$
    d.  $y = 3\ln(4 - x+5x^{2})$

2.  Differentiate each function, and determine the domain of the function and its derivative.

    <!-- -->

    a.  $f(x) = \ln\bigr(x^{2}\bigr)$
    b.  $r(x) = \ln(2x) + \sqrt{x}$
    c.  $g(x)= x\ln(x)$
    d.  $v(t) = \dfrac{1+\ln(t)}{\ln(t)}$

3.  Determine the value of $f'(1)$ for each of the following functions.

    <!-- -->

    a.  $f(x) = x^{3} + 3x + \ln(x)$
    b.  $f(x) = \ln(2x) + \ln(3x)$
    c.  $f(x) = x^{2} \ln(5x)$
    d.  $f(x) = \ln\left(\sqrt{x+1}\right )$

4.  Determine the slope of the tangent line to the given curve at the indicated point.

    <!-- -->

    a.  $y = x+1 + \ln(x+1)$, at $(0, 1)$
    b.  $y = \ln\left(\dfrac{1}{2x}\right)$, at $(2, -2\ln(2))$.
    c.  $y = \ln\Big(\ln(x)\Big)$, at $(e,0)$

5.  Determine an equation for the tangent line to the given curve at the point with the indicated $x$-value.

    <!-- -->

    a.  $y = \dfrac{1}{\ln(x)}$, $x= e$
    b.  $y = \dfrac{x}{1+\ln(x)}$, $x = 1$
    c.  $y = \ln\left(\dfrac{x}{x^{2}+1}\right)$, $x = 2$

6.  Determine all of the points at which the tangent to the curve $y = \ln(x^3-3x+3)$ is horizontal.

7.  Find an equation for all horizontal tangent lines to the curve $y = \dfrac{\ln(x)}{x}$.

8.  Consider the function $y = \ln{ \left\lvert x \right\rvert}$

    <!-- -->

    a.  Determine the domain of $f(x) = \ln\lvert x\rvert$.
    b.  Show that $\dfrac{dy}{dx} = \dfrac{1}{x}$ for all $x$ in the domain of $f(x) = \ln\lvert x \rvert$.

9.  Consider the function $g(x) = \ln(x-2)$.

    <!-- -->

    a.  Determine the derivatives $g'(x)$, $g''(x)$, $g^{(3)}(x)$, and $g^{(4)}(x)$.
    b.  Using part a), determine a formula for the general derivative $g^{(n)}(x)$.

10. In this question, we introduce the method of **logarithmic differentiation**.

    The process of differentiating complicated functions involving products, quotients, and powers can often be simplified by using logarithms and implicit differentiation. This process is shown in part a).

    Logarithmic differentiation can also be used to differentiate functions of the form $y = f(x)^{g(x)}$ where both $f(x)$ and $g(x)$ are non-constant functions. This process is shown in part b).

    <!-- -->

    a.  Differentiate the function $y = \dfrac{\sqrt{x-1}~(x+2)^{2}}{(3x-2)^{3}~\sqrt{x^{2}+1}}$ using the following steps.

        <!-- -->

        i.  Take the natural logarithm of both sides of the equation to obtain an expression for $\ln(y)$.
        ii. Simplify the expression for $\ln(y)$ as much as possible using the laws of logarithms. (All products, quotients, and powers should be transformed into sums, differences and constant multiples.)
        iii. Differentiate the equation from part ii) implicitly with respect to $x$.
        iv. Use the equation obtained in part iii) to write $\dfrac{dy}{dx}$ as a function of $x$ and $y$.
        v.  Substitute the formula for $y$ into the expression from part iv) to obtain $\dfrac{dy}{dx}$ as a function of $x$.

    b.  Let $y = x^{2x}$. Determine $\dfrac{dy}{dx}$. (Follow the method from part a)).

??? success "Answers"

    1.  <!-- -->

        a.  $\dfrac{dy}{dx} = \dfrac{1}{x}$
        b.  $\dfrac{dy}{dx} =\dfrac{5}{5x+3}$
        c.  $\dfrac{dy}{dx} = \dfrac{1}{2x}$
        d.  $\dfrac{dy}{dx} = \dfrac{3(10x-1)}{4-x+5x^{2}}$

    2.  <!-- -->

        a.  $f'(x) = \dfrac{2}{x}$. The domain of the derivative is also $\{ x \in \mathbb{R} : x\neq 0\}$.
        b.  $r'(x) = \dfrac{1}{x} + \dfrac{1}{2\sqrt{x}} = \dfrac{2+\sqrt{x}}{2x}$. The domain of the derivative is also $x \gt 0$.
        c.  $g'(x) = \ln(x)+1$. The domain of the derivative is also $x \gt 0$.
        d.  $v'(t) = - \dfrac{1}{t \left[\ln(t)\right]^{2}}$. The domain of the derivative is also $\{t \in \mathbb{R} : t \gt 0, t\neq 1\}$.

    3.  <!-- -->

        a.  $f'(1) = 7$
        b.  $f'(1) = 2$
        c.  $f'(1) = 2\ln(5)+1$
        d.  $f'(1) = \dfrac{1}{4}$

    4.  <!-- -->

        a.  $m=2$
        b.  $m=-\dfrac{1}{2}$
        c.  $m=\dfrac{1}{e}$

    5.  <!-- -->

        a.  $y-1 = -\dfrac{1}{e}(x-e)$
        b.  $y=1$
        c.  $y - \ln\left(\dfrac{2}{5}\right) = -\dfrac{3}{10}(x-2)$

    6.  $(1,0)$ and $(-1, \ln(5))$

    7.  $y = \dfrac{1}{e}$

    8.  Proof, see solutions.

    9.  <!-- -->

        a.  $g'(x) = \dfrac{1}{x-2}$, $g''(x) = -\dfrac{1}{(x-2)^{2}}$, $g^{(3)}(x) = \dfrac{2}{(x-2)^{3}}$, and $g^{(4)}(x) = -\dfrac{6}{(x-2)^{4}}$
        b.  $g^{(n)}(x) = \dfrac{(-1)^{n-1}(n-1)(n-2)\cdots(2)(1)}{(x-2)^{n}}$, for all $n \geq 1$

    10. <!-- -->

        a.  $\dfrac{dy}{dx}= \left[\dfrac{\sqrt{x-1}~ (x+2)^{2}}{(3x-2)^{3} \sqrt{x^{2}+1}}\right] \left[ \left(\dfrac{1}{2(x-1)}\right) + \left(\dfrac{2}{x+2}\right) - \left(\dfrac{9}{3x-2}\right)- \dfrac{x}{x^{2}+1} \right]$
        b.  $\dfrac{dy}{dx} = x^{2x}\Big[2\ln(x) + 2\Big]$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $x^{2} \gt 0$ for all $x \neq 0$, the domain of $f(x) = \ln{\Big( x^{2} \Big)}$ is $\{ x \in \mathbb{R} : x\neq 0\}$. We can differentiate $f(x)$ using the chain rule since $f(u) = \ln{(u)}$ where $u = x^{2}$.

            $$
            \begin{align*} \frac{d}{dx} \Big(f(x)\Big) &= \frac{d}{dx}\Big[\ln{\left( x^{2} \right)}\Big] \\ &= \frac{d}{du}\Big[\ln{(u)}\Big] \frac{du}{dx} & \text{by the chain rule} \\ &= \left( \frac{1}{u}\right)\frac{du}{dx} \\ &= \left( \frac{1}{x^{2}}\right) \frac{d}{dx}\Big(x^{2}\Big) & u = x^{2}\\ &= \frac{1}{x^{2}}(2x) \\ &= \frac{2}{x} \end{align*}
            $$

            The domain of the derivative is also $\{ x \in \mathbb{R} : x\neq 0\}$.

        b.  Since the domain of $\ln{(2x)}$ is $x \gt 0$ and the domain of $\sqrt{x}$ is $x \geq 0$, the domain of $r(x)$ is $x \gt 0$. Here we have

            $$
            \begin{align*} \frac{d}{dx}\Big(r(x)\Big) &= \frac{d}{dx}\Big[\ln{(2x)} + \sqrt{x}\Big] \\ &= \frac{d}{dx}\Big[\ln{(2x)}\Big] + \frac{d}{dx}\Big(\sqrt{x}\Big)& \text{by the derivative sum rule}\\ &= \left( \frac{1}{2x} \right)(2) + \frac{1}{2\sqrt{x}} & \text{by the chain rule and the power rule}\\ &= \frac{1}{x} + \frac{1}{2\sqrt{x}} \\ &= \frac{2 + \sqrt{x}}{2x} \end{align*}
            $$

            The domain of the derivative is also $x \gt 0$.

        c.  Since the domain of $\ln{(x)}$ is $x \gt 0$, the domain of $g(x)$ is also $x \gt 0$. We differentiate using the product rule as follows:

            $$
            \begin{align*} \frac{d}{dx}\Big(x\ln{(x)}\Big) &= x \frac{d}{dx}\Big(\ln{(x)}\Big) + \ln{(x)} \frac{d}{dx}\Big(x\Big)\\ &= x \left(\frac{1}{x}\right) + \ln{(x)} (1)\\ &= \ln{(x)}+1 \end{align*}
            $$

            The domain of the derivative is also $x \gt 0$.

        d.  Since $\ln{(t)}$ is defined for $t \gt 0$, the numerator and the denominator are both defined for $t \gt 0$. The denominator $\ln{(t)}$ is equal to zero when $t=1$ and so the domain of $v(t)$ is $\{t \in \mathbb{R} : t \gt 0, t\neq 1\}$.

            We could differentiate $v(t)$ using the quotient rule, but instead we will first simplify the expression by dividing through by $\ln{(t)}$:

            $$
            v(t) = \frac{1+\ln{(t)}}{\ln{(t)}} = \frac{1}{\ln{(t)}} + \frac{\ln{(t)}}{\ln{(t)}} = \Big[\ln{(t)}\Big]^{-1} + 1
            $$

            Using the power rule and the chain rule, we find that

            $$
            \begin{align*} v'(t) &= (-1)\Big[\ln{(t)}\Big]^{-2}\frac{d}{dt} \Big[\ln{(t)}\Big]+ 0 \\ &= - \frac{1}{\Big[\ln{(t)}\Big]^{2}} \left(\frac{1}{t}\right)\\ &= - \frac{1}{t~\Big[\ln{(t)}\Big]^{2}} \end{align*}
            $$

            The domain of the derivative is also $\{t \in \mathbb{R} : t \gt 0, t\neq 1\}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The slope of the tangent line at the point $(0,1)$ is equal to the value of the derivative $\dfrac{dy}{dx}$ at $x=0$. We differentiate the expression and obtain

            $$
            \begin{align*} \dfrac{dy}{dx} &= \frac{d}{dx}\Big(x+1+\ln{(x+1)}\Big) \\ &= \frac{d}{dx}\Big(x+1\Big) + \frac{d}{dx}\Big(\ln{(x+1)}\Big)& \text{by the derivative sum rule}\\ &= 1 + \left(\frac{1}{x+1}\right) \frac{d}{dx}\Big(x+1\Big) & \text{by the chain rule} \\ &= 1 + \frac{1}{x+1}(1) \\ &= 1 + \frac{1}{x+1} \\ \end{align*}
            $$

            Therefore, the slope of the tangent is equal to

            $$
            \left.\frac{dy}{dx}\right\vert_{x = 0} = 1 + \frac{1}{1+0} = 1 + 1 = 2
            $$

        b.  The slope of the tangent line at the point $(2, -2\ln{(2)})$ is equal to the value of the derivative $\dfrac{dy}{dx}$ at $x=2$. We differentiate the expression and obtain

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\left[ \ln\left(\frac{1}{2x}\right) \right]\\ &= \frac{d}{dx}\Big[\ln{(u)}\Big] & \text{where } u =\frac{1}{2x} \\ &= \frac{d}{du}\Big[\ln{(u)}\Big]~ \frac{du}{dx} & \text{by the chain rule} \\ &= \left( \frac{1}{u} \right) \frac{du}{dx} \\ &= \left( \frac{1}{(2x)^{-1}} \right)\frac{d}{dx}\left[(2x)^{-1}\right] & \text{as }u =\frac{1}{2x} = (2x)^{-1} \\ &= \left( 2x \right) \left[(-1)(2x)^{-2}(2)\right] & \text{by the chain rule}\\ &= -\frac{4x}{4x^{2}}\\ &= -\frac{1}{x} \end{align*}
            $$

            Therefore, the slope of the tangent line is equal to

            $$
            \frac{dy}{dx}\biggr|_{x = 2} = - \frac{1}{2}
            $$

        c.  The slope of the tangent line at the point $(e,0)$ is equal to the value of the derivative $\dfrac{dy}{dx}$ at $x=e$. We differentiate the expression and obtain

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big[\ln{\Big( \ln{(x)} \Big)}\Big]\\ &= \frac{d}{dx}\Big[\ln{\Big( u \Big)}\Big] & \text{where }u = \ln{(x)}\\ &= \frac{d}{du}\Big[\ln{(u)}\Big]~ \frac{du}{dx} & \text{by the chain rule} \\ &= \left( \frac{1}{u} \right) \frac{du}{dx}\\ &= \left(\frac{1}{\ln{(x)}} \right)\frac{d}{dx}\Big[\ln{(x)}\Big] & \text{as }u = \ln{(x)} \\ &= \left(\frac{1}{\ln{(x)}} \right)\left(\frac{1}{x}\right)\\ &= \frac{1}{x \ln{(x)}} \end{align*}
            $$

            Therefore, the slope of the tangent is equal to

            $$
            \left . \dfrac{dy}{dx}\right \vert_{x = e} = \frac{1}{e \ln{(e)}} = \frac{1}{e(1)} = \frac{1}{e}
            $$

    5.  There is no solution provided for this question.

    6.  The tangent to the curve $y = \ln{(x^3-3x+3)}$ is horizontal at the point $(a,b)$ if the value of $\dfrac{dy}{dx}$ at $x=a$ is zero. We differentiate the function using the chain rule as follows:

        $$
        \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big[\ln{\left(x^{3}-3x+3\right)}\Big] \\ &= \left(\frac{1}{x^{3} - 3x + 3}\right) \frac{d}{dx}\Big(x^{3}-3x+3\Big) & \text{by the chain rule} \\ &= \frac{3x^{2}-3}{x^{3} - 3x + 3}\\ \end{align*}
        $$

        The derivative is zero when $3x^{2}-3 = 3(x^{2}-1) = 3(x+1)(x-1)=0$ and $x^{3} - 3x + 3 \neq 0$. This occurs when $x = \pm1$.

        We verify that

        $(-1)^{3}-3(-1)+3 = -1 + 3 +3 = 5 \gt 0$ and\
        $(1)^{3}-3(1)+3 = 1-3 +3=1 \gt 0$

        and so $x = \pm1$ are in the domain of the function and we have $\dfrac{dy}{dx}=0$ at each of these points.

        Therefore, the tangent lines are horizontal at the points $\Big(-1, \ln{(5)}\Big)$ and $\Big(1,\ln{(1)}\Big) = \Big( 1,0 \Big)$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The function $\ln{\left\lvert x \right\rvert}$ is defined for all $x$ such that $\left\lvert x \right\rvert \gt 0$. Since $\left\lvert x \right\rvert \geq 0$ for all $x\in \mathbb{R}$, and $\left\lvert x \right\rvert \gt 0$ for all $x \neq0$, the domain of $y=\ln{\left\lvert x \right\rvert}$ is $x \neq 0$.

        b.  Since $\left\lvert x \right\rvert$, and hence $\ln{\left\lvert x \right\rvert}$, is a piecewise function, we can differentiate $y = \ln{\left\lvert x \right\rvert}$ by considering the two parts of its domain separately: $x \gt 0$ and $x \lt 0$.

            If $x \gt 0$, then $\left\lvert x \right\rvert = x$. Therefore, we have

            $$
            \frac{dy}{dx} = \frac{d}{dx}\Big(\ln{\left\lvert x \right\rvert}\Big) = \frac{d}{dx}\Big(\ln{(x)}\Big) = \frac{1}{x} ~~~ \text{ for } x \gt 0
            $$

            If $x\lt 0$, then $\left\lvert x \right\rvert = -x$. Therefore, using the chain rule, we obtain

            $$
            \frac{dy}{dx} = \frac{d}{dx}\Big(\ln{\left\lvert x \right\rvert}\Big) = \frac{d}{dx}\Big(\ln{(-x)}\Big) =\frac{1}{(-x)} (-1) = \frac{1}{x} ~~~ \text{ for } x \lt 0
            $$

            We conclude that $\dfrac{dy}{dx} = \dfrac{1}{x}$ for all $x$ in the domain of $y = \ln{\left\lvert x \right\rvert}$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  First, take the natural logarithm of both sides of the equation, and then simplify the expression for $\ln{(y)}$ using the laws of logarithms:

            $$
            \begin{align*} y &= \dfrac{\sqrt{x-1}~ (x+2)^{2}}{(3x-2)^{3} \sqrt{x^{2}+1}} \\ \ln{(y)} &= \ln{\left(\dfrac{\sqrt{x-1}~ (x+2)^{2}}{(3x-2)^{3} \sqrt{x^{2}+1}}\right)} \\ \ln{(y)} &= \ln{\left(\sqrt{x-1}~ (x+2)^{2}\right)} - \ln{\left((3x-2)^{3} \sqrt{x^{2}+1}\right)} \\ \ln{(y)} &= \Big[\ln{\left(\sqrt{x-1}\right)} + \ln{\left((x+2)^{2}\right)}\Big] - \Big[\ln{\left((3x-2)^{3}\right)} + \ln{\left(\sqrt{x^{2}+1}\right)}\Big] \\ \ln{(y)} &= \ln{\left((x-1)^{\frac{1}{2}}\right)} + \ln{\left((x+2)^{2}\right)} - \ln{\left((3x-2)^{3}\right)} - \ln{\left((x^{2}+1)^{\frac{1}{2}}\right)} \\ \ln{(y)} &= \frac{1}{2} \ln{(x-1)} + 2 \ln{(x+2)} - 3 \ln{(3x-2)} - \frac{1}{2}\ln\left(x^{2}+1\right) \end{align*}
            $$

            Notice that all products, quotients, and powers in the expression for $y$ become sums, differences, and constant multiples in the expression for $\ln{(y)}$.

            Next, differentiate the above equation implicitly with respect to $x$:

            $$
            \begin{align*} \frac{d}{dx}\Big(\ln{(y)}\Big) &= \frac{d}{dx} \left[ \frac{1}{2} \ln{(x-1)} + 2 \ln{(x+2)} - 3 \ln{(3x-2)} - \frac{1}{2}\ln\left(x^{2}+1\right) \right] \\ \frac{1}{y} \left(\frac{dy}{dx} \right) &= \frac{1}{2} \frac{d}{dx} \Big[\ln{(x-1)}\Big] + 2 \frac{d}{dx}\Big[\ln{(x+2)}\Big] - 3 \frac{d}{dx} \Big[\ln{(3x-2)}\Big] - \frac{1}{2}\frac{d}{dx}\Big[\ln\left(x^{2}+1\right)\Big]\\ &= \frac{1}{2} \left(\frac{1}{x-1}\right) + 2\left(\frac{1}{x+2}\right) - 3 \left(\frac{1}{3x-2}\right) (3)- \frac{1}{2}\left(\frac{1}{x^{2}+1}\right)(2x) \\ &= \left(\frac{1}{2(x-1)}\right) + \left(\frac{2}{x+2}\right) - \left(\frac{9}{3x-2}\right)- \frac{x}{x^{2}+1} \end{align*}
            $$

            Finally, multiply through by $y$ to obtain an expression for $\dfrac{dy}{dx}$ in terms of $x$ and $y$, and then substitute the expression for $y$ in order to obtain a formula for $\dfrac{dy}{dx}$ as a function of $x$:

            $$
            \begin{align*} \frac{dy}{dx} &= y \left[ \left(\frac{1}{2(x-1)}\right) + \left(\frac{2}{x+2}\right) - \left(\frac{9}{3x-2}\right)- \frac{x}{x^{2}+1}\right]\\ &= \left[\dfrac{\sqrt{x-1}~ (x+2)^{2}}{(3x-2)^{3} \sqrt{x^{2}+1}}\right] \left[ \left(\frac{1}{2(x-1)}\right) + \left(\frac{2}{x+2}\right) - \left(\frac{9}{3x-2}\right)- \frac{x}{x^{2}+1} \right] \end{align*}
            $$

            This derivative can also be calculated using the usual tools: the chain rule, the product rule, and the quotient rule. Using the method of logarithmic differentiation can help to reduce the amount of work needed when the function $y=f(x)$ is a complicated expression involving products, quotients, and powers as in this example.

        b.  First, we note that if at least one of $f(x)$ and $g(x)$ is a constant function (that is $y = a^{g(x)}$, $y=[f(x)]^{b}$, or $y=a^{b}$), then we can differentiate $y$ using the usual differentiation rules. In this question, we have a function of the form $y = f(x)^{g(x)}$ where $f(x)$ and $g(x)$ are both non-constant functions (specifically, $f(x) = x$ and $g(x) = 2x$). In this case, we use logarithmic differentiation to determine $\dfrac{dy}{dx}$.

            As in part a), we begin by taking the natural logarithm of both sides of the equation and simplifying the expression for $\ln{(y)}$:

            $$
            \begin{align*} y &= x^{2x} \\ \ln{(y)} &= \ln{\Big( x^{2x} \Big)}\\ \ln{(y)} &= 2x \ln{(x)} \end{align*}
            $$

            Next, we differentiate the equation, implicitly, with respect to $x$:

            $$
            \begin{align*} \frac{d}{dx}\Big(\ln{(y)}\Big) &= \frac{d}{dx} \Big(2x \ln{(x)} \Big)\\ \left(\frac{1}{y} \right) \frac{dy}{dx} &= 2x \frac{d}{dx}\Big(\ln{(x)}\Big) + \ln{(x)} \frac{d}{dx}\Big(2x\Big) \hspace{10mm} \text{by the chain rule and the product rule}\\ \left(\frac{1}{y} \right) \frac{dy}{dx} &= 2x \left(\frac{1}{x}\right) + \ln{(x)} (2)\\ \left(\frac{1}{y} \right) \frac{dy}{dx} &= 2 + 2 \ln{(x)} \end{align*}
            $$

            Isolating the derivative $\dfrac{dy}{dx}$ and substituting the expression for $y$ gives:

            $$
            \begin{align*} \frac{dy}{dx} = y \Big[2 + 2\ln{(x)}\Big] = x^{2x}\Big[2\ln{(x)}+2\Big] \end{align*}
            $$
