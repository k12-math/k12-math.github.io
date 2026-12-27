---
title: "Differentiating Logarithmic Functions: \\(f(x)=\\log_a(x)\\)"
source: "https://courseware.cemc.uwaterloo.ca/11/24/assignments/192"
course: "Calculus and Vectors"
---

# Differentiating Logarithmic Functions: \\(f(x)=\\log\_a(x)\\)

## Lesson Part 1

### The Derivative of Logarithmic Functions: $f(x)=\log_{a}(x)$

We have already learned the derivative of the logarithmic function with base $e$, $f(x)=\ln(x)$, but how do we differentiate logarithmic functions of any base, $f(x)=\log_{a}(x)$, where $a$ is a positive constant?

To algebraically determine the derivative of this function, let's begin by converting $f(x)=\log_{a}(x)$ into a function with base $e$. In our previous study of logarithmic functions, we saw that the base of any logarithmic function can be changed using the property

$$
\log_{a}(x)=\dfrac{\log_{b}(x)}{\log_{b}(a)}, b\gt 0
$$

By setting $b=e$, we have

$$
\begin{align*} y&=\log_{a}(x)\\ &=\frac{\log_e(x)}{\log_e(a)}\\ &=\dfrac{\ln(x) }{\ln(a)} \end{align*}
$$

Why is it important that we convert this function into base $e$? Well, now that the function is expressed with base $e$, we can use the differentiation rules previously learned.

Before differentiating, consider the denominator $\ln(a)$. Since $a$ is a positive constant, then $\ln(a)$ is also a constant.

So, $y=\left (\dfrac{1}{\ln(a)} \right )\ln(x)$ is just a constant multiple of $\ln(x)$. Differentiating this expression, we have

$$
\begin{align*} \frac{dy}{dx}&=\dfrac{1}{\ln(a)}\left(\dfrac{1}{x}\right)\\ &=\dfrac{1}{x\ln(a)} \end{align*}
$$

**The Derivative of Logarithmic Functions: $f(x)=\log_{a}(x)$**

If $f(x) =\log_{a}(x)$, where $a$ is a positive constant, then $f'(x) = \dfrac{1}{x\ln(a)}$ for all $x \gt 0$.

So we now know how to differentiate exponential and logarithmic functions with base $e$ or with any base. Let's put those rules to use in a few examples.

## Lesson Part 2

### Examples

#### Example 1

Differentiate $y = \log_{4} {(3x)}$.

??? success "Solution"

    There are two methods that we can use to differentiate this expression.

    **Method 1: Chain Rule**

    The function $y = \log_{4} {(3x)}$ has inner function $u=3x$ and outer function $y=\log_{4}(u)$. To differentiate this composite function, we apply the chain rule.

    $$
    \begin{align*} \frac{dy}{dx}&=\left (\frac{dy}{du}\right )\left(\frac{du}{dx}\right)\\ &= \dfrac{1}{u\ln(4)}(3)\\ &= \dfrac{3}{3x(\ln(4))}\\ &=\dfrac{1}{x\ln(4)} \text{ provided }x \gt 0 \end{align*}
    $$

    Again, remember, we must state the restriction $x \gt 0$.

    **Method 2: Applying Laws of Logarithms Before Differentiating**

    There is another way to differentiate this function. In this case, we will apply laws of logarithms before differentiating. Recall the law of logarithms that states that $\log_{a} (xy) = \log_{a} (x) + \log_{a} (y)$. So the function $y = \log_{4} {(3x)}$ can be expressed as

    $$
    y = \log_{4} (3) + \log_{4} (x)
    $$

    Now, let's differentiate this expression. Well, we know that we can differentiate each term separately. So we look at the first term, $\log_4(3)$. This is just a constant, so its derivative is $0$.

    Now let's look at the second term, $\log_4(x)$. This differentiates to $\dfrac{1}{4}\ln(x)$.

    So we have

    $$
    \begin{align*} \frac{dy}{dx}&= 0+\frac{1}{x\ln(4)}\\ &= \frac{1}{x\ln(4)} \text{ provided }x \gt 0 \end{align*}
    $$

### Check Your Understanding A

#### Question

Determine the derivatives, $\dfrac{dy}{dx}$, of the four given curves.

<!-- -->

a.  $y=\ln(5x)$
b.  $y=\log_{4}(5)$
c.  $y=\log_{4}(x)$
d.  $y=\ln(x^{4})$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{dy}{dx}=\dfrac{1}{x}$
    b.  $\dfrac{dy}{dx}=0$
    c.  $\dfrac{dy}{dx}=\dfrac{1}{x\ln(4)}$
    d.  $\dfrac{dy}{dx}=\dfrac{4}{x}$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}(\ln(Ax)) = \dfrac{A}{Ax} = \dfrac{1}{x}$ for any constant $A$
    b.  $\dfrac{d}{dx}(c) = 0$ for any constant $c$
    c.  $\dfrac{d}{dx}(\log_{a}(x)) = \dfrac{1}{x\ln(a)}$
    d.  $\dfrac{d}{dx}(\ln(x^{n})) = \dfrac{1}{x^{n}}(nx^{n-1}) = \dfrac{n}{x}$

## Lesson Part 3

### Examples

#### Example 2

Now try this example on your own: differentiate $y = \log_{2}(\sqrt{x})$.

??? success "Solution"

    Again, there are two different ways that we can differentiate this expression.

    **Method 1: Chain Rule**

    The function $y = \log_{2}(\sqrt{x})$ has inner function $u=\sqrt{x}=x^{\frac{1}{2}}$ and outer function $y=\log_{2}(u)$.

    To differentiate this composite function, we apply the chain rule.

    $$
    \begin{align*} \dfrac{dy}{dx}&=\left (\dfrac{dy}{du}\right )\left(\dfrac{du}{dx}\right)\\ &=\dfrac{1}{u\ln(2)}\left(\dfrac{1}{2}x^{-\frac{1}{2}}\right)\\ &=\dfrac{1}{x^{\frac{1}{2}} \ln(2)}\left(\dfrac{1}{2x^{\frac{1}{2}}}\right)\\ &=\dfrac{1}{2x(\ln(2))} \text{ provided }x \gt 0 \end{align*}
    $$

    **Note:** The function $\dfrac{1}{2x\left(\ln(2)\right)}$ is defined for all $x\neq 0$, but since the domain of the original function $y=\log_2\left(\sqrt{x}\right)$ is $x\gt 0$, the domain of the derivative $\dfrac{dy}{dx}$ is also $x\gt 0$.

    **Method 2: Applying Laws of Logarithms Before Differentiating**

    In method $2$, we will apply laws of logarithms before we differentiate. The function $y = \log_{2}(\sqrt{x})$ can be written as $y = \log_{2} {(x^{\frac{1}{2}})}$.

    Recall the law of logarithms that states that $\log_{a} (x^n) = n \log_{a} (x)$. Therefore,

    $$
    y = \log_{2} {\left(x^\frac{1}{2}\right)}=\dfrac{1}{2}\log_{2} (x)
    $$

    Now, let's differentiate this expression. In this case, we don't need to apply the chain rule.

    $$
    \begin{align*} \dfrac{dy}{dx}&=\dfrac{1}{2}\left(\dfrac{1}{x\ln(2)}\right)\\ &=\dfrac{1}{2x(\ln(2))} \text{ provided }x \gt 0 \end{align*}
    $$

## Lesson Part 4

### Examples

#### Example 3

Determine the slope of the tangent line drawn to the curve $f(x) = x^3 \log_{2}\left(\sqrt{x^2 + 4}\right)$ at $x=2$. Try this example on your own.

??? success "Solution"

    To determine the slope of the tangent line drawn to the curve $f(x) = x^3 \log_{2}\left(\sqrt{x^2 + 4}\right)$ at $x=2$, we must find $f'(2)$.

    Since $f(x)$ is a product of the functions $g(x)=x^3$ and $h(x)=\log_{2} \left(\sqrt{x^2 + 4}\right)$, we must apply the product rule to differentiate.

    The product rule states that for $f(x)=g(x)\cdot h(x)$,

    $$
    f'(x)=g'(x)h(x)+g(x)h'(x)
    $$

    Before we use the product rule to differentiate $f(x)$, let's determine $h'(x)$.

    $$
    \begin{align*} y&=h(x)\\ &=\log_{2}\left(\sqrt{x^2 + 4}\right)\\ &=\dfrac{1}{2}\log_{2}{(x^2 + 4)} \end{align*}
    $$

    Here, $y$ is a composite function, with inner function $u=x^2 + 4$ and outer function $y=\dfrac{1}{2}\log_{2}(u)$.

    To differentiate this composite function, we apply the chain rule.

    $$
    \begin{align*} \dfrac{dy}{dx}&=\left (\dfrac{dy}{du}\right )\left(\dfrac{du}{dx}\right)\\ &=\dfrac{1}{2u(\ln(2))}\left(2x\right)\\ &=\dfrac{1}{2(x^2+4)(\ln(2))}\left(2x\right)\\ &=\dfrac{x}{(x^2 + 4)(\ln(2))} \end{align*}
    $$

    Therefore, $h'(x)=\dfrac{x}{(x^2 + 4)\ln(2)}$. We are now ready to substitute this into our formula for the product rule.

    Now, let's differentiate $f(x) = x^3 \log_{2}\left(\sqrt{x^2 + 4}\right)$. Again, remember, we're using the product rule.

    $$
    \begin{align*} f'(x)&=g'(x)h(x)+g(x)h'(x)\\ &=3x^2\left(\log_{2}(\sqrt{x^2 + 4})\right)+x^3\left(\dfrac{x}{(x^2 + 4)(\ln(2))}\right) \end{align*}
    $$

    Substituting $x=2$,

    $$
    \begin{align*} f'(2)&=3(2)^2\left(\log_{2}\left(\sqrt{(2)^2 + 4}\right )\right)+(2)^3\left(\dfrac{2}{((2)^2 + 4)(\ln(2))}\right)\\ &=12\left(\dfrac{1}{2}\log_{2} (8)\right)+8\left(\dfrac{1}{4\ln(2)}\right)\\ &=6(3)+\dfrac{2}{\ln(2)}\\ &=18+\dfrac{2}{\ln(2)} \end{align*}
    $$

    Thus, at $x=2$ the slope of the tangent line drawn to $f(x)$ is $18+\dfrac{2}{\ln(2)}$. This is the exact value of the slope, so we leave it as such, although you could use your scientific calculator to approximate it to a decimal place.

    So we now know how to differentiate logarithmic functions of any base, and we also know how to determine the slope of a tangent line to a logarithmic function.

### Check Your Understanding B

#### Question

Find the slope of the tangent line to the curve $y=\log_{4}(5x^{2})$ at $x=4$.

??? success "Answer"

    $m=\dfrac{1}{4\ln(2)}$

    **Feedback**

    The slope of the tangent line to the curve is equal to the value of $\dfrac{dy}{dx}$ at $x=4$.

    This is a composition of functions and so we will use the chain rule to differentiate.

    Let $u=5x^{2}$. Then $y=\log_{4}(u)$. By the chain rule,

    $\begin{aligned} \dfrac{dy}{dx}&=\left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right) \\ &= \left[\dfrac{1}{u\ln(4)}\right]\left(\dfrac{du}{dx}\right) \\ &= \left[\dfrac{1}{5x^{2}\ln(4)}\right]\dfrac{d}{dx}(5x^{2}) \quad\text{ since } u=5x^{2} \\ &= \left[\dfrac{1}{5x^{2}\ln(4)}\right](10x) \\ &= \dfrac{1}{x\ln(4)} \end{aligned}$

    Substituting the value of $x=4$ into the above expression for the derivative gives:

    $\left.\dfrac{d y}{d x}\right|_{x=4}=\dfrac{1}{(4)\ln(2)}=\dfrac{1}{4\ln(2)}$

    Therefore the slope of the tangent is $m=\dfrac{1}{4\ln(2)}$.

## Lesson Part 5

### Examples

#### Challenge Question

Find the equation of the tangent line to the curve $f(x) = 2^x \log_{2} {\left(x^4\right)}$ at $x = 1$. You can try this on your own.

??? success "Solution"

    We need to find the equation of a tangent line. In order to find the equation of a tangent line, we need two pieces of information: we need the slope of the tangent line, and we need a point of tangency. We have one-half of the point of tangency: we know that $x=1$. So we will need to find the $y$-coordinate of this point of tangency.

    At $x = 1$,

    $$
    f(1) = 2^1 \left( \log_{2} \left(1^4\right)\right) =2(0)= 0
    $$

    Therefore, the point of tangency is $(1, 0)$.

    Now, we need to determine the slope of the tangent line. In order to do this, we must find the derivative. But before we do that, let's use the laws of logarithms and the exponent rules to modify $f(x)$. Using the laws of logarithms and the exponent rules, $f(x) = 2^x \log_{2} {\left(x^4\right)}$ can be written as

    $$
    \begin{align*} f(x)&= 2^x ( 4)( \log_{2} (x)) &\\ &= 2^{x}(2^2) (\log_{2} (x))& \text{writing }4 \text{ as a power of }2\\ &= 2^{x + 2} (\log_{2} (x)) &\text{using exponent rules} \end{align*}
    $$

    When we look at $f(x)$, we see that there is a product of two functions. We have the function, $2^{x+2}$ times $\log_2(x)$. So we need to apply the product rule in order to differentiate and determine the slope of the tangent line. Applying the product rule gives

    $$
    \begin{align*} f'(x)&=2^{x+2}\left( \ln(2)\right) \left(\log_{2}(x)\right) + 2^{x+2}\left(\dfrac{1}{x \ln(2)}\right)\\ &=2^{x+2} \left( \ln(2) (\log_{2}(x)) + \dfrac{1}{x \ln(2)}\right) \end{align*}
    $$

    So to find the slope of the tangent at $x=1$, we simply substitute $x=1$,

    $$
    \begin{align*} f'(1)&=2^{(1+2)} \left( \ln(2) (\log_{2}(1)) + \dfrac{1}{(1) \ln(2)}\right)\\ &=8 \left( \ln(2) (0) + \dfrac{1}{\ln(2)}\right)\\ &=\dfrac{8}{\ln(2)} \end{align*}
    $$

    Thus, the slope of the tangent line is $\dfrac{8}{\ln(2)}$. Leave this slope in its exact form.

    So we're now ready to find the equation of the tangent line. Using the point of tangency $(1, 0)$, the slope of the tangent $m = \dfrac{8}{\ln(2)}$, and the slope-point equation of the line $y-y_1=m(x-x_1)$, we have

    $$
    \begin{align*} y-0&=\dfrac{8}{\ln(2)}(x-1)\\ y&=\dfrac{8}{\ln(2)}(x-1) \end{align*}
    $$

    Thus, the equation of the tangent line to the curve $f(x) = 2^x \log_{2} {\left(x^4\right)}$ at $x = 1$ is $y=\dfrac{8}{\ln(2)}(x-1)$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

|   |   |
| --- | --- |
| **Lesson Question** | **Review Question** |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |

## Review

### Question 01

Determine the derivatives, $\dfrac{dy}{dx}$, of the four given curves.

<!-- -->

a.  $y=\ln(5x)$
b.  $y=\log_{4}(5)$
c.  $y=\log_{4}(x)$
d.  $y=\ln(x^{4})$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{dy}{dx}=\dfrac{1}{x}$
    b.  $\dfrac{dy}{dx}=0$
    c.  $\dfrac{dy}{dx}=\dfrac{1}{x\ln(4)}$
    d.  $\dfrac{dy}{dx}=\dfrac{4}{x}$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}(\ln(Ax)) = \dfrac{A}{Ax} = \dfrac{1}{x}$ for any constant $A$
    b.  $\dfrac{d}{dx}(c) = 0$ for any constant $c$
    c.  $\dfrac{d}{dx}(\log_{a}(x)) = \dfrac{1}{x\ln(a)}$
    d.  $\dfrac{d}{dx}(\ln(x^{n})) = \dfrac{1}{x^{n}}(nx^{n-1}) = \dfrac{n}{x}$

### Question 02

Find the slope of the tangent line to the curve $y=\log_{4}(5x^{2})$ at $x=4$.

??? success "Answer"

    $m=\dfrac{1}{4\ln(2)}$

    **Feedback**

    The slope of the tangent line to the curve is equal to the value of $\dfrac{dy}{dx}$ at $x=4$.

    This is a composition of functions and so we will use the chain rule to differentiate.

    Let $u=5x^{2}$. Then $y=\log_{4}(u)$. By the chain rule,

    $\begin{aligned} \dfrac{dy}{dx}&=\left(\dfrac{dy}{du}\right)\left(\dfrac{du}{dx}\right) \\ &= \left[\dfrac{1}{u\ln(4)}\right]\left(\dfrac{du}{dx}\right) \\ &= \left[\dfrac{1}{5x^{2}\ln(4)}\right]\dfrac{d}{dx}(5x^{2}) \quad\text{ since } u=5x^{2} \\ &= \left[\dfrac{1}{5x^{2}\ln(4)}\right](10x) \\ &= \dfrac{1}{x\ln(4)} \end{aligned}$

    Substituting the value of $x=4$ into the above expression for the derivative gives:

    $\left.\dfrac{d y}{d x}\right|_{x=4}=\dfrac{1}{(4)\ln(2)}=\dfrac{1}{4\ln(2)}$

    Therefore the slope of the tangent is $m=\dfrac{1}{4\ln(2)}$.

## Exercises

1.  Differentiate the following functions.

    <!-- -->

    a.  $f(x) = \log_{5}(5x)$
    b.  $g(x) = \frac{1}{2}\log_{2}(3-2x)$
    c.  $s(t) = \log_{10}(t^{2} + 5t-4)$

2.  Determine $\dfrac{dy}{dx}$ for each of the following curves.

    <!-- -->

    a.  $y = x\log_{2}(x)$
    b.  $y = \log_{3}\left(\frac{1}{x}\right)$
    c.  $y =\dfrac{ \log_{5}(x)}{x}$

3.  Determine the value of $f'(2)$ for each function $f(x)$.

    <!-- -->

    a.  $f(x) = x^{2} \log_{2}(x)$
    b.  $f(x) = \log_{3}(x^{3}+1)$
    c.  $f(x) = \sqrt{\log_{2}(x)}$

4.  Determine the derivative of each function by first simplifying the expression using the laws of logarithms and then differentiating.

    <!-- -->

    a.  $y = \log_{3}\Big((x+3)^{2}\sqrt{x-2}\Big)$
    b.  $y = \ln\left(\dfrac{1-x}{\sqrt{2x+1}}\right)$

5.  Determine any points on the curve $y = \log_{2}(x^{2}+1)$ at which the tangent line is horizontal.

6.  Let $f(x) = \log_{3}(4x-x^2)+2x$. At what point is the tangent to the curve $y=f(x)$ perpendicular to the line $x+2y -6 = 0$ ?

7.  Determine an equation for the tangent line to the curve at the point with the specified $x$-value.

    <!-- -->

    a.  $y = \log_{e}\left(xe^{x}\right)$, at $x = 1$
    b.  $y = \log_{2}\left(\sqrt{x}\right)$, at $x = 2$

8.  Use the definition of the derivative to evaluate the following limit.

    $$
    \displaystyle \lim_{h \rightarrow 0} \frac{\log_{2}\left((3+h)^{2}\right) - 2 \log_{2}(3)}{h}
    $$

9.  Let $h(x) = \log_{3}(x+1)$.

    <!-- -->

    a.  Determine the derivatives $h'(x)$, $h''(x)$, $h^{(3)}(x)$, and $h^{(4)}(x)$.
    b.  Using the information from part a), give a general formula for the $n^{th}$ derivative, $h^{(n)}(x)$, for $n \geq 1$.

10. Let $f(x) = x^{\sqrt{x}}$.

    <!-- -->

    a.  Determine $f'(x)$ by rewriting the function as $f(x) = \Big(e^{\ln(x)}\Big)^{\sqrt{x}}$ and then differentiating this expression.
    b.  Determine $f'(x)$ by rewriting the function as $f(x) = \left(2^{\log_{2}(x)}\right)^{\sqrt{x}}$ and then differentiating this expression.
    c.  Verify that the answers from part a) and part b) are equivalent.

??? success "Answers"

    1.  <!-- -->

        a.  $f'(x) = \dfrac{1}{x \ln(5)}$
        b.  $g'(x) = -\dfrac{1}{(3-2x)\ln(2)}$
        c.  $s'(t) = \dfrac{2t+5}{(t^{2} + 5t-4)\ln(10)}$

    2.  <!-- -->

        a.  $\dfrac{dy}{dx} = \dfrac{1}{\ln(2)} + \log_{2}(x)=\dfrac{1+ \ln(x)}{\ln(2)}$
        b.  $\dfrac{dy}{dx}= - \dfrac{1}{x \ln(3)}$
        c.  $\dfrac{dy}{dx}= \dfrac{1}{x^{2}} \left[\dfrac{1}{\ln(5)} - \log_{5}(x) \right] = \dfrac{1 - \ln(x)}{x^{2} \ln(5)}$

    3.  <!-- -->

        a.  $f'(2) = 4 + \dfrac{2}{\ln(2)}$
        b.  $f'(2) = \dfrac{4}{3 \ln(3)}$
        c.  $f'(2) = \dfrac{1}{4\ln(2)}$

    4.  <!-- -->

        a.  $\dfrac{dy}{dx} = \dfrac{1}{\ln(3)} \left(\dfrac{2}{x+3} + \dfrac{1}{2(x-2)}\right)$
        b.  $\dfrac{dy}{dx} = \dfrac{1}{x-1} - \dfrac{1}{2x+1}$

    5.  $(0, 0)$

    6.  $\Big(2, 4 + \log_{3}(4)\Big)$

    7.  <!-- -->

        a.  $y - 1 = 2(x-1)$
        b.  $y - \dfrac{1}{2} = \dfrac{1}{4\ln(2)}(x-2)$

    8.  $\dfrac{2}{3\ln(2)}$

    9.  <!-- -->

        a.  $\begin{aligned} h'(x) &= \frac{1}{(x+1)\ln(3)}\\ h''(x) &= -\frac{1}{(x+1)^{2}\ln(3)}\\ h^{(3)}(x) &= \frac{2}{(x+1)^{3}\ln(3)} \\ h^{(4)}(x) &= -\frac{6}{(x+1)^{4}\ln(3)} \end{aligned}$
        b.  $h^{(n)}(x) = (-1)^{n-1} \dfrac{(n-1)(n-2)\cdots(2)(1)}{(x+1)^{n} \ln(3)}$, for $n \geq 1$.

    10. $f'(x)=x^{\sqrt{x}}\left[\dfrac{\ln(x)+2}{2\sqrt{x}}\right]$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  By the product rule,

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big(x \log_{2}(x)\Big)\\ &= x \frac{d}{dx}\Big(\log_{2}(x)\Big) + \log_{2}(x) \frac{d}{dx}\Big(x\Big) \\ &= x \left(\frac{1}{x \ln(2)}\right) + \log_{2}(x)(1) \\ &= \frac{1}{\ln(2)} + \log_{2}(x) \\ &= \frac{1}{\ln(2)} + \frac{\ln(x)}{\ln(2)} \\ &= \frac{1+\ln(x)}{\ln(2)} \end{align*}
            $$

        b.  We have $y = \log_{3}\left(\frac{1}{x}\right) = \log_{3}(u)$ for $u = \frac{1}{x}= x^{-1}$. By the chain rule, we have

            $$
            \begin{align*} \frac{dy}{dx} &= \left(\frac{dy}{du}\right) \left(\frac{du}{dx}\right) \\ &= \left(\frac{1}{u \ln(3)} \right) \left(\frac{du}{dx}\right)\\ &= \left(\frac{1}{x^{-1} \ln(3)} \right)\frac{d}{dx}\Big(x^{-1}\Big) ~~ \text{ as } u = x^{-1}\\ &= \left( \frac{x}{\ln(3)} \right)\left(- \frac{1}{x^{2}}\right) \\ &= - \frac{1}{x\ln(3)} \end{align*}
            $$

        c.  Since $y = \dfrac{\log_{5}(x)}{x} = x^{-1}\log_{5}(x)$, we can differentiate $y=f(x)$ using the product rule as follows:

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big[x^{-1}\log_{5}(x)\Big]\\ &= x^{-1} \frac{d}{dx}\Big(\log_{5}(x)\Big) + \log_{5}(x)\frac{d}{dx}\Big(x^{-1}\Big) \\ &= x^{-1} \left(\frac{1}{x\ln(5)}\right) + \log_{5}(x)\left(-x^{-2}\right) \\ &= \frac{1}{x^{2}\ln(5)} - \frac{\log_{5}(x)}{x^{2}} \\ &= \frac{1}{x^{2}} \left[\frac{1}{\ln(5)} - \log_{5}(x)\right] \\ &= \frac{1}{x^{2}} \left[\frac{1}{\ln(5)} - \frac{\ln(x)}{\ln(5)}\right] \\ & = \frac{1 - \ln(x)}{x^{2}\ln(5)} \end{align*}
            $$

            This derivative can also be found using the quotient rule.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  First, we simplify the expression for $y$ using the laws of logarithms:

            $$
            \begin{align*} y &= \log_{3}\Big((x+3)^{2}\sqrt{x-2}\Big)\\ &= \log_{3}\Big((x+3)^{2}\Big) + \log_{3}\left((x-2)^{\frac{1}{2}}\right) \\ &= 2 \log_{3}(x+3) + \frac{1}{2} \log_{3}(x-2) \\ \end{align*}
            $$

            Now, we differentiate:

            $$
            \begin{align*} \frac{dy}{dx} &= 2\frac{d}{dx}\Big[\log_{3}(x+3)\Big] + \frac{1}{2}\frac{d}{dx}\Big[\log_{3}(x-2)\Big] \\ &= 2 \left(\frac{1}{(x+3)\ln(3)}\right)\frac{d}{dx}\Big(x+3\Big)+ \frac{1}{2} \left(\frac{1}{(x-2)\ln(3)}\right)\frac{d}{dx}\Big(x-2\Big) \\ &= 2 \left(\frac{1}{(x+3)\ln(3)}\right)(1)+ \frac{1}{2} \left(\frac{1}{(x-2)\ln(3)}\right)(1) \\ &= \frac{1}{\ln(3)} \left(\frac{2}{x+3} + \frac{1}{2(x-2)}\right) \end{align*}
            $$

        b.  First, we simplify the expression for $y$ using the laws of logarithms:

            $$
            \begin{align*} y &= \ln\left(\dfrac{1-x}{\sqrt{2x+1}}\right)\\ &= \ln(1-x) - \ln\left((2x+1)^{\frac{1}{2}}\right) \\ &= \ln(1-x) - \frac{1}{2}\ln(2x+1) \end{align*}
            $$

            Now, we differentiate:

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big[\ln(1-x)\Big] - \frac{1}{2}\frac{d}{dx}\Big[\ln(2x+1)\Big] \\ &= \left( \frac{1}{1-x}\right) \frac{d}{dx}\Big(1-x\Big) - \frac{1}{2} \left(\frac{1}{2x+1}\right) \frac{d}{dx}\Big(2x+1\Big) \\ &= \left(\frac{1}{1-x}\right)(-1) - \frac{1}{2} \left(\frac{1}{2x+1}\right) (2) \\ &= \frac{1}{x-1} - \frac{1}{2x+1} \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  The slope of the line $x+2y -6 = 0$, or $y = -\frac{1}{2}x+3$, is $m=-\frac{1}{2}$. A tangent line to the curve that is perpendicular to this line must have slope equal to $2$. Therefore, we need to find any points on the curve $y=f(x) =\log_{3}(4x-x^2)+2x$ at which the tangent line has a slope of $2$.

        Differentiating, we get

        $$
        \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big[\log_{3}(4x-x^2)+2x\Big] \\ &= \frac{d}{dx}\Big[\log_{3}(4x-x^2)\Big] + \frac{d}{dx}\Big(2x\Big)\\ &= \left[\frac{1}{(4x-x^{2})\ln(3)}\right] \frac{d}{dx}\Big(4x - x^{2}\Big) + 2 \\ &= \frac{4-2x}{(4x-x^{2})\ln(3)}+ 2 \end{align*}
        $$

        Setting $\dfrac{dy}{dx} = 2$ and solving for $x$, we get

        $$
        \begin{align*} \frac{dy}{dx} = \frac{4-2x}{(4x-x^{2})\ln(3)} + 2 &= 2 \\ \frac{4-2x}{(4x-x^{2})\ln(3)} &= 0 \\ 4- 2x = 0 \text{ and } 4x-x^{2} & \neq 0 \\ x &= 2 \end{align*}
        $$

        Therefore, there is one point at which the tangent line to the curve has a slope of $2$. Since $f(2) = \log_{3}\left(4(2)-(2)^2\right)+2(2) = \log_{3}(4) + 4$, this point is

        $$
        \Big(2,4+ \log_{3}(4)\Big)
        $$

    7.  There is no solution provided for this question.

    8.  Let $f(x) = \log_{2}\left(x^{2}\right)$. By the definition of the derivative, we have

        $$
        f'(x) = \displaystyle \lim_{h\rightarrow 0} \frac{f(x+h) - f(x)}{h} = \lim_{h\rightarrow 0} \frac{\log_{2}\left((x+h)^{2}\right) - \log_{2}\left(x^{2}\right)}{h}
        $$

        for all $x \gt 0$. In particular, for $x=3$, we have

        $$
        f'(3) = \lim_{h\rightarrow 0} \frac{\log_{2}\left((3+h)^{2}\right) - \log_{2}\left(3^{2}\right)}{h} = \lim_{h\rightarrow 0} \frac{\log_{2}\left((3+h)^{2}\right) - 2\log_{2}\left(3\right)}{h}
        $$

        The right hand side is the limit we are trying to evaluate.

        Since $f(x) = \log_{2}(x^{2}) = 2\log_{2}{x}$ for $x \gt 0$, we have that

        $$
        f'(x) =2 \left(\frac{1}{x\ln(2)} \right) ~ \text{for } x \gt 0
        $$

        and so $f'(3) = \dfrac{2}{3\ln(2)}.$ Therefore,

        $$
        \lim_{h\rightarrow 0} \frac{\log_{2}\left((3+h)^{2}\right) - 2\log_{2}\left(3\right)}{h} = f'(3) = \frac{2}{3\ln(2)}
        $$

    9.  There is no solution provided for this question.

    10. Let $f(x) = x^{\sqrt{x}}$.

        <!-- -->

        a.  Since $x = e^{\ln(x)}$, we can rewrite $f(x)$ as

            $$
            f(x) = x^{\sqrt{x}} = \left(e^{\ln(x)}\right)^{\sqrt{x}} = e^{\ln(x)\sqrt{x}}
            $$

            Now, we differentiate this expression using the derivative of $y = e^{x}$, the chain rule and the product rule:

            $$
            \begin{align*} f'(x) &= \left(e^{\ln(x)\sqrt{x}}\right) \left[\ln(x) \left(\frac{1}{2\sqrt{x}}\right) + \sqrt{x}\left( \frac{1}{x}\right)\right] \\ &= \left(e^{\ln(x)\sqrt{x}}\right) \left[\frac{\ln(x)}{2\sqrt{x}} + \frac{1}{\sqrt{x}}\right] \\ &= x^{\sqrt{x}}\left[\frac{\ln(x) + 2 }{2\sqrt{x}} \right] ~~ \text{since } e^{\ln(x)\sqrt{x}} = x^{\sqrt{x}} \end{align*}
            $$

        b.  Since $x = 2^{\log_{2}(x)}$ we can rewrite $f(x)$ as

            $$
            f(x) = x^{\sqrt{x}} = \left(2^{\log_{2}(x)}\right)^{\sqrt{x}} = 2^{\log_{2}(x)\sqrt{x}}
            $$

            Now, we differentiate this expression using the derivative of $y = 2^{x}$, the chain rule and the product rule:

            $$
            \begin{align*} f'(x) &= \left(2^{\log_{2}(x)\sqrt{x}}\right)\ln(2) \left[\log_{2}(x)\left(\frac{1}{2\sqrt{x}}\right) + \sqrt{x}\left( \frac{1}{x\ln(2)}\right)\right] \\ &= x^{\sqrt{x}}\ln(2)\left[\frac{\log_{2}(x)}{2\sqrt{x}} + \frac{1}{\sqrt{x}\ln(2)}\right] \quad \text{since } 2^{\log_{2}(x)\sqrt{x}} = x^{\sqrt{x}} \\ &= x^{\sqrt{x}}\left[\frac{\log_{2}(x)\ln(2)}{2\sqrt{x}} + \frac{1}{\sqrt{x}}\right] \end{align*}
            $$

        c.  Since $\log_{2}(x) = \dfrac{\ln(x)}{\ln(2)}$, or $\log_{2}(x) \ln(2) = \ln(x)$, the expression from part b) can be simplified as follows:

            $$
            \begin{align*} x^{\sqrt{x}}\left[\frac{\log_{2}(x)\ln(2)}{2\sqrt{x}} + \frac{1}{\sqrt{x}}\right] &= x^{\sqrt{x}}\left[\frac{\ln(x)}{2\sqrt{x}} + \frac{1}{\sqrt{x}}\right] \\ &= x^{\sqrt{x}}\left[\frac{\ln(x)+2}{2\sqrt{x}}\right] \end{align*}
            $$

            As expected, this expression is equal to the derivative found in part a).

            $(\ast)$ *Note that this derivative can also be found using logarithmic differentiation:*

            $$
            \begin{align*} y &= x^{\sqrt{x}} \\ \ln(y) &= \sqrt{x} \ln(x) \\ \frac{1}{y} \frac{dy}{dx} &=\ln(x) \left(\frac{1}{2\sqrt{x}}\right) + \sqrt{x}\left( \frac{1}{x}\right) = \frac{\ln(x) + 2}{2 \sqrt{x}}\\ \frac{dy}{dx} &= y \left[\frac{\ln(x) + 2}{2 \sqrt{x}}\right] = x^{\sqrt{x}}\left[\frac{\ln(x) + 2}{2 \sqrt{x}}\right] \end{align*}
            $$
