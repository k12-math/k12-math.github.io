---
title: "Derivatives of Tangent and Reciprocal Trigonometric Functions"
source: "https://courseware.cemc.uwaterloo.ca/11/24/assignments/194"
course: "Calculus and Vectors"
---

# Derivatives of Tangent and Reciprocal Trigonometric Functions

## Lesson Part 1

### In This Module

<!-- -->

-   We will examine the derivatives of the tangent function and the reciprocal trigonometric functions graphically.
-   We will use the known derivatives of the sine and cosine functions to verify formulas for each of the derivatives.

### The Tangent Function

Consider the graph of the tangent function, $f(x)=\tan(x)$ where $x$ is measured in radians. Here we see a picture of the graph over the interval from $-2 \pi$ to $2 \pi$.

![](../../../assets/cemc/calculus-and-vectors/facbcf00-tan.png)

What does the graph of $f'(x)$ look like? What information can we gather from the graph of $f(x)=\tan(x)$?

<!-- -->

-   Since $f(x) = \tan(x)$ is undefined at the points $x = \pm \dfrac{\pi}{2}, \pm \dfrac{3\pi}{2}, \ldots,$ the derivative $f'(x)$ will be undefined at each of these points as well.
-   The slope of $f(x)$ is always positive and so we have $f'(x) \gt 0$ for the entire domain of $f(x)$.
-   The slope appears flattest (closest to horizontal) at the points $x=0, \pm \pi, \pm 2\pi \ldots$ and so we might expect $f'(x)$ to attain some minimal value at these points. (What the minimal value is is not so clear.)
-   The slope is approaching $+ \infty$ as $x$ approaches any of the vertical asymptotes at $x = \pm \dfrac{\pi}{2}, \pm \dfrac{3\pi}{2}, \ldots$

We can use these observations to draw a rough sketch of the derivative $f'(x)$. Try this now. Does this sketched curve remind you of any known function?

Hopefully, the graph that you sketched looked something like the following:

![The graph of f of x equals tan x and its derivative.](../../../assets/cemc/calculus-and-vectors/adf7a6a5-tansec_combined_1.png)

As we'd expect, the derivative, $f'(x)$ has the same vertical asymptotes as $f(x)$. And as we predicted, the derivative approaches positive infinity as $x$ approaches any of the asymptotes from either the left or the right. Also, we see that $f'(x)$ lies entirely above the $x$-axis, and so it's always positive. And the minimum values are occurring where we expected them to - at $x=0, \pm \pi, \pm 2\pi \ldots$ Perhaps you can estimate what these minimal values are by looking of the graph.

Does the shape of this curve appear similar to the shape of another trigonometric function? Consider the graph of the function $g(x) = \sec(x)$.

![The graphs of f of x and its derivative and a graph of g of x equals secant x. The graph of g of x and the derivative of f of x look similar.](../../../assets/cemc/calculus-and-vectors/b80da81a-tansec_combined_2.png)

The graph of $g(x)$ and $f'(x)$ share the same vertical asymptotes, but there are two observable differences in the graphs. The most obvious one is that the function $g(x)$ takes on negative values, while $f'(x)$ is always positive. What does this suggest? Perhaps we're looking at the absolute value of $g(x)$? The less obvious difference is that the the function $f'(x)$ increases faster than the function $g(x)$. In other words, the slope looks much steeper in the picture of $f'(x)$ than it does in the picture of $g(x)$. This suggests that $f'(x)$ is not the absolute value of $g(x)$, but perhaps it is the square of $g(x)$. From the graphical evidence, we suspect that $f'(x) = (g(x))^{2} = \sec^{2}(x)$.

Since $\tan(x) = \dfrac{\sin(x)}{\cos(x)}$ and the derivatives of $\sin(x)$ and $\cos(x)$ are known, we can confirm this suspicion using the quotient rule.

$$
\begin{align*} \dfrac{d}{dx}\Big(\tan(x)\Big)&=\dfrac{d}{dx}\left(\dfrac{\sin(x)}{\cos(x)}\right)\\ &=\dfrac{\cos(x)\dfrac{d}{dx}\Big(\sin(x) \Big)- \sin(x)\dfrac{d}{dx}\Big(\cos(x)\Big)}{\cos^{2}(x)}\\ &=\dfrac{\cos(x)\cos(x) - \sin(x)(-\sin(x))}{\cos^{2}(x)}\\ &=\dfrac{1}{\cos^{2}(x)}\ \hspace{2 cm}\text{since }\ \cos^{2}(x) + \sin^{2}(x) = 1\\ &=\sec^{2}(x) \end{align*}
$$

### Examples

#### Example 1

Find the derivatives of the functions $f(x) = \tan(3x^{2}+4)$ and $g(x) = \tan(x)\sin(x)$.

??? success "Solution"

    Let's deal with the first function, $f(x)$. This is a composition of functions where the outer function is $\tan(x)$ and the inner function is the polynomial $3x^2+4$. Since $\dfrac{d}{du}\Big(\tan(u)\Big) = \sec^{2}(u)$ then, using the chain rule, we get

    $$
    \begin{align*} \dfrac{d}{dx}\Big(\tan(3x^{2}+4)\Big)=&\sec^{2}(3x^{2}+4) \dfrac{d}{dx}\Big(3x^{2}+4\Big)\\ &= 6x \sec^{2}(3x^{2}+4) \end{align*}
    $$

    Now onto the second function, $g(x)$ is a product of two trig functions. By the product rule, we have

    $$
    \begin{align*} \dfrac{d}{dx}\Big(\tan(x)\sin(x)\Big )&=\tan(x) \dfrac{d}{dx}\Big (\sin(x)\Big ) + \sin(x) \dfrac{d}{dx}\Big(\tan(x)\Big)\\ &=\tan(x)\cos(x) + \sin(x)\sec^{2}(x)\\ &=\dfrac{\sin(x)}{\cos(x)} \cos(x) + \sin(x)\sec^{2}(x)\\ &=\sin(x) + \sin(x)\sec^{2}(x)\\ &=\sin(x)(\sec^{2}(x)+1) \end{align*}
    $$

## Lesson Part 2

### The Reciprocal Trigonometric Functions

Consider the graph of the function $f(x) = \cot(x) = \dfrac{1}{\tan(x)}$. If you've forgotten what the graph of the cotangent looks like, we've provided a graph of the tangent function in the background to help. Notice that the cotangent has vertical asymptotes at $x=0,\pm\pi,\pm2\pi\ldots$, exactly where the tangent function has its zeros.

![The cotangent and tangent graphs.](../../../assets/cemc/calculus-and-vectors/0eccf0a8-cot.png)

So what information can we get about the derivative of the cotangent, given this graph?

![the graph of f(x)=cot(x)](../../../assets/cemc/calculus-and-vectors/d61dcd3d-cot_only.png)

<!-- -->

-   $f'(x)$ will be undefined at the points $x = 0, \pm \pi, \pm 2\pi, \ldots$ just like the cotangent function itself.
-   The slope of $f(x)$ is always negative and so we have $f'(x) \lt 0$ for the entire domain of $f(x)$.
-   The slope appears flattest (closest to horizontal) at the points $x = \pm \dfrac{\pi}{2}, \pm \dfrac{3\pi}{2}, \ldots,$ so $f'(x)$ attains its maximum value at these points. (Now it might seem strange to talk about a maximum value here, but this is indeed what's happening. Remember that $f'(x)$ is always negative, and we're looking for where the slope appears flattest, or closest to $0$; so the negative value of slope that's closest to $0$ will indeed be a maximum.)
-   The slope is approaching $- \infty$ as $x$ approaches any of the vertical asymptotes at $x = 0, \pm \pi, \pm 2\pi, \ldots$ from either the left or the right.

Use this information to sketch the graph of $f'(x)$. Does this graph remind you of a known trigonometric function?

How close is your sketch to the actual graph of the derivative $f'(x)$ shown here?

![The graph of f of x equal cot x and its derivative.](../../../assets/cemc/calculus-and-vectors/7cb52431-csccot_combined_1.png)

As we predicted, as $x$ approaches any of the vertical asymptotes, $f'(x)$ approaches negative infinity. Also observe that the derivative, $f'(x)$, is always below the $x$-axis. This is expected because we observe that the derivative of $\cot(x)$ is always negative. Finally, we see the maximum values occurring where we expected. See if you can estimate what these max values are from the graph. Does the shape of this curve seem reminiscent of another trigonometric function?

Consider the following graph of the function $g(x) = \csc(x)$.

![The graph of f of x and its derivative compared to g of x equals csc x.](../../../assets/cemc/calculus-and-vectors/2e7a2e99-csccot_combined_2.png)

Here we see that the graph $f'(x)$ and $g(x)$ share the same vertical asymptotes, but $f'(x)$ is always negative while $g(x)$ takes on positive and negative values. Moreover, it appears that the function $f'(x)$ is decreasing faster than $g(x)$. In other words, we have a steeper slope in the function $f'(x)$ than we do in the function $g(x)$.

These observations suggest a guess that

$$
f'(x) = - \csc^{2}(x)
$$

Let's confirm this suspicion using the fact that $\cot(x) = \dfrac{1}{\tan(x)}=(\tan(x))^{-1}$. To differentiate this expression, we need to use the power rule and the chain rule.

$$
\begin{align*} \dfrac{d}{dx}\Big(\cot(x)\Big)&=\dfrac{d}{dx}\Big( (\tan(x))^{-1}\Big)\\ &= - (\tan(x))^{-2} \sec^{2}(x)\ &\text{by the power rule and the chain rule}\\ &=- \left (\dfrac{1}{\tan^{2}(x)} \right )\left ( \sec^{2}(x) \right )\\ &=- \left (\dfrac{\cos^{2}(x)}{\sin^{2}(x)} \right ) \left ( \dfrac{1}{\cos^{2}(x)}\right )\\ &=-\dfrac{1}{\sin^{2}(x)}\\ &=- \csc^{2}(x) \end{align*}
$$

### Examples

#### Example 2

Find the derivative of $f(x) = \cot^{3}(2x)$.

??? success "Solution"

    Here we have a composition of functions, and so we will need to use the chain rule. Since $f(x) = (\cot(2x))^{3}$, we will need to use the power rule and the chain rule. Now notice here that our inner function is also a composition of functions, so we need to apply the chain rule again

    $$
    \begin{align*} f'(x)&=3 (\cot(2x))^{2} \dfrac{d}{dx} \Big(\cot(2x)\Big)\\ &= 3\cot^{2}(2x) (-\csc^{2}(2x))\dfrac{d}{dx}\Big(2x\Big)\ &\text{as } \dfrac{d}{du}\Big (\cot(u)\Big ) = -\csc^{2}(u)\\ &=-3 \cot^{2}(2x)\csc^{2}(2x)(2)\\ &=-6 \cot^{2}(2x)\csc^{2}(2x) \end{align*}
    $$

    The derivatives of the remaining reciprocal trigonometric functions, secant and cosecant, can be found in a similar manner. You will verify the following formulas in the student exercises.

    $\dfrac{d}{dx}\Big (\sec(x) \Big) =\sec(x) \tan(x) \qquad \dfrac{d}{dx}\Big(\csc(x)\Big) = - \csc(x)\cot(x)$

### Check Your Understanding A

#### Question

Match each trigonometric function (listed a-d) with its derivative (options listed i-vi).

**Functions**

<!-- -->

a.  $y=\cot(3x)$
b.  $y=\cot(x^{3})$
c.  $y=\tan^{3}(x)$
d.  $y=3\tan(x)$

**Derivatives**

<!-- -->

i.  $\dfrac{dy}{dx}=-3x^{2}\csc^{2}(x^{3})$
ii. $\dfrac{dy}{dx}=3\tan^{2}(x)\sec^{2}(x)$
iii. $\dfrac{dy}{dx}=-3\csc^{2}(3x)$
iv. $\dfrac{dy}{dx}=3\tan^{2}(x)\sec(x)$
v.  $\dfrac{dy}{dx}=-\csc^{2}(x^{3})$
vi. $\dfrac{dy}{dx}=3\sec^{2}(x)$

??? success "Answer"

    <!-- -->

    a.  $y=\cot(3x)$ has derivative iii. $\dfrac{dy}{dx}=-3\csc^{2}(3x)$
    b.  $y=\cot(x^{3})$ has derivative i. $\dfrac{dy}{dx}=-3x^{2}\csc^{2}(x^{3})$
    c.  $y=\tan^{3}(x)$ has derivative ii. $\dfrac{dy}{dx}=3\tan^{2}(x)\sec^{2}(x)$
    d.  $y=3\tan(x)$ has derivative vi. $\dfrac{dy}{dx}=3\sec^{2}(x)$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}[\cot(Ax)]=-A\csc^{2}(Ax)$ for any constant $A$
    b.  $\dfrac{d}{dx}[\cot(x^{n})]=[-\csc^{2}(x^{n})]\dfrac{d}{dx}(x^{n})=-nx^{n-1}\csc^{2}(x^{n})$
    c.  $\dfrac{d}{dx}[\tan^{n}(x)]=n[\tan(x)]^{n-1}\dfrac{d}{dx}(\tan(x))=n[\tan(x)]^{n-1}\sec^{2}(x)$
    d.  $\dfrac{d}{dx}[A\tan(x)]=A\sec^{2}(x)$ for any constant $A$

    Note that iv.$\dfrac{dy}{dx}=3\tan^{2}(x)\sec(x)$ and v. $\dfrac{dy}{dx}=-\csc^{2}(x^{3})$ are not the derivatives of a, b, c, or d.

## Lesson Part 3

### Examples

#### Example 3

Let $f(x) = \dfrac{\tan(x)-1}{\sec(x)}$. Find all values of $x$ for which the graph of $f$ has a horizontal tangent.

??? success "Solution"

    To find all the values of $x$ that have horizontal tangents, we need to find all $x$ such that $f'(x)=0$. First, we need an expression for the derivative, $f'(x)$. Since we have a quotient, we're going to use the quotient rule.

    $$
    \begin{align*} f'(x)&=\dfrac{\sec(x) \dfrac{d}{dx}\Big (\tan(x)-1\Big ) - (\tan(x)-1)\dfrac{d}{dx}\Big (\sec(x)\Big)}{\sec^{2}(x)}\\ &=\dfrac{\sec(x)\sec^{2}(x) - (\tan(x)-1)\sec(x)\tan(x)}{\sec^{2}(x)}\\ &=\dfrac{\sec^{2}(x)-(\tan(x)-1)\tan(x)}{\sec(x)}\\ &= \dfrac{\sec^{2}(x)-\tan^{2}(x)+\tan(x)}{\sec(x)} &\sec^2(x) - \tan^2(x) = 1\\ &=\dfrac{1+\tan(x)}{\sec(x)} &\tan^{2}(x)+1=\sec^{2}(x) \end{align*}
    $$

    Alternatively, we could first rewrite the expression for $f(x)$ in terms of sine and cosine before differentiating. This will make the differentiation step much simpler (but make sure to keep the domain of the original function in mind). More specifically, if we do so, we would get

    $$
    \begin{align*} f(x)&=\dfrac{\tan(x)-1}{\sec(x)}\\ &=\cos(x)\left(\dfrac{\sin(x)}{\cos(x)}-1\right)\\ &=\sin(x)-\cos(x) \end{align*}
    $$

    provided that $\cos(x)\neq 0$. (Note that the domain of $f(x)$ is all $x$ such that $\cos(x)\neq 0$.)

    Therefore, $f'(x)=\cos(x)+\sin(x)$ for all $x$ such that $\cos(x)\neq 0$. Notice that we have

    $$
    f'(x)=\dfrac{1+\tan(x)}{\sec(x)}=\cos(x)\left(1+\dfrac{\sin(x)}{\cos(x)}\right)=\cos(x)+\sin(x)
    $$

    provided that $\cos(x)\neq 0$ and so the two formulas for the derivative are equivalent for all $x$ in the domain of $f(x)$.

    Therefore, we can find the roots of the function $f'(x)=\dfrac{1+\tan(x)}{\sec(x)}=\cos(x)+\sin(x)$ using either expression. But don't forget that we have the implicit restriction $\cos(x)\neq0$ if you decide to use the second expression for the derivative. Now, this doesn't end up being crucial in this particular example. But in general, it is a good idea to keep in mind any restriction that we have on the domain.

    The function $f$ has a horizontal tangent if $f'(x) = 0$. Note that $\sec(x)=\dfrac{1}{\cos(x)}\neq 0$, so this derivative is defined on the entire domain of the tangent function. Also note that $\sec(x)$ and $1+\tan(x)$ have the same domain. So we have $f'(x) = 0$ exactly when the numerator, $1 + \tan(x) = 0$ or, equivalently, when $\tan(x) = -1$.

    So which $x$-value does this correspond to? From the special triangle $1,1,\sqrt{2}$ or $\dfrac{\pi}{4}, \dfrac{\pi}{4}, \dfrac{\pi}{2}$,

    ![Special triangle that has side lengths 1, 1, square root 2.](../../../assets/cemc/calculus-and-vectors/6ba91503-triangle.png)

    we see that

    $$
    \begin{align*} \tan\left(\dfrac{\pi}{4}\right) &= \dfrac{1}{1}\\ &= 1 \end{align*}
    $$

    So, the reference angle is $\dfrac{\pi}{4}$.

    We're looking for values of $x$ where $\tan(x)=-1$. So we want $\tan(x)$ to be negative (i.e. $\tan(x) \lt 0$. Thus we are looking for angles in the $2^{nd}$ and $4^{th}$ quadrant.

    Therefore, we have $x$-values: $x =\dfrac{3\pi}{4}$ in the second quadrant and $x =\dfrac{7\pi}{4}$ in the fourth quadrant.

    Because we have a period of $\pi$, we pick up $x =\dfrac{11\pi}{4}$, $x =\dfrac{15\pi}{4}$, and so on. We can write this list of x-values in a nice, general way

    $$
    \begin{align*} x &=\dfrac{3\pi}{4}, \dfrac{7\pi}{4}, \dfrac{11 \pi}{4}, \dfrac{15\pi}{4}, \ldots \\ &= \dfrac{3\pi}{4} + k\pi, &k \text{ is any integer} \end{align*}
    $$

    And so we conclude that the values of $x$ for which the graph of $f$ has a horizontal tangent are all $x$ of the form $\dfrac{3\pi}{4} + k\pi$, where $k$ is any integer.

    To finish off this module, you should have a look of the attached Maple investigation. Similar to what we saw with the sine and cosine functions, this investigation will provide you with a rough sketch of the derivatives of all the trig functions studied in this module. You can use this investigation to confirm the sketches that we did by hand for the derivatives of the tangent and the cotangent functions and to explore the derivatives that we didn't specifically look at in this module- the derivatives of the secant function and the cosecant function.

### Check Your Understanding B

#### Question

Let $f(x)=\sec(g(x))$. If $g(2) = 0$ and $g^{\prime}(2) = -3$ then determine $f^{\prime}(2)$.

??? success "Answer"

    $f^{\prime}(2)=0$

    **Feedback**

    By the chain rule, we have

    $f^{\prime}(x)=\sec(g(x))\tan(g(x))g^{\prime}(x)$.

    Since $g(2) = 0$ and $g^{\prime}(2) = -3$, we have

    $\begin{aligned} f^{\prime}(2)&=\sec(g(2))\tan(g(2))g^{\prime}(2) \\ &=\sec(0)\tan(0)(-3) \\ &= (1)(0)(-3) \\ &= 0 \end{aligned}$

## Investigation

See the investigation in the side navigation.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

|   |   |
| --- | --- |
| **Lesson Question** | **Review Question** |
| Lesson Part 2: Check Your Understanding A | Question 02 |
| Lesson Part 3: Check Your Understanding B | Question 03 |

## Review

### Question 01

Match each trigonometric function (a-f) with its derivative (i-vi).

**Functions**

<!-- -->

a.  $y=\cos(x)$
b.  $y=\tan(x)$
c.  $y=\sin(x)$
d.  $y=\sec(x)$
e.  $y=\cot(x)$
f.  $y=\csc(x)$

**Derivatives**

<!-- -->

i.  $\dfrac{dy}{dx}=\sec^{2}(x)$
ii. $\dfrac{dy}{dx}=\csc^{2}(x)$
iii. $\dfrac{dy}{dx}=\cos(x)$
iv. $\dfrac{dy}{dx}=\sec(x)\tan(x)$
v.  $\dfrac{dy}{dx}=-\csc(x)\cot(x)$
vi. $\dfrac{dy}{dx}=\sin(x)$

??? success "Answer"

    <!-- -->

    a.  $y=\cos(x)$ has derivative vi. $\dfrac{dy}{dx}=\sin(x)$
    b.  $y=\tan(x)$ has derivative i. $\dfrac{dy}{dx}=\sec^{2}(x)$
    c.  $y=\sin(x)$ has derivative iii. $\dfrac{dy}{dx}=\cos(x)$
    d.  $y=\sec(x)$ has derivative iv. $\frac{dy}{dx}=\sec(x)\tan(x)$
    e.  $y=\cot(x)$ has derivative ii. $\dfrac{dy}{dx}=\csc^{2}(x)$
    f.  $y=\csc(x)$ has derivative v. $\dfrac{dy}{dx}=-\csc(x)\cot(x)$

### Question 02

Match each trigonometric function (listed a-d) with its derivative (options listed i-vi).

**Functions**

<!-- -->

a.  $y=\cot(3x)$
b.  $y=\cot(x^{3})$
c.  $y=\tan^{3}(x)$
d.  $y=3\tan(x)$

**Derivatives**

<!-- -->

i.  $\dfrac{dy}{dx}=-3x^{2}\csc^{2}(x^{3})$
ii. $\dfrac{dy}{dx}=3\tan^{2}(x)\sec^{2}(x)$
iii. $\dfrac{dy}{dx}=-3\csc^{2}(3x)$
iv. $\dfrac{dy}{dx}=3\tan^{2}(x)\sec(x)$
v.  $\dfrac{dy}{dx}=-\csc^{2}(x^{3})$
vi. $\dfrac{dy}{dx}=3\sec^{2}(x)$

??? success "Answer"

    <!-- -->

    a.  $y=\cot(3x)$ has derivative iii. $\dfrac{dy}{dx}=-3\csc^{2}(3x)$
    b.  $y=\cot(x^{3})$ has derivative i. $\dfrac{dy}{dx}=-3x^{2}\csc^{2}(x^{3})$
    c.  $y=\tan^{3}(x)$ has derivative ii. $\dfrac{dy}{dx}=3\tan^{2}(x)\sec^{2}(x)$
    d.  $y=3\tan(x)$ has derivative vi. $\dfrac{dy}{dx}=3\sec^{2}(x)$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}[\cot(Ax)]=-A\csc^{2}(Ax)$ for any constant $A$
    b.  $\dfrac{d}{dx}[\cot(x^{n})]=[-\csc^{2}(x^{n})]\dfrac{d}{dx}(x^{n})=-nx^{n-1}\csc^{2}(x^{n})$
    c.  $\dfrac{d}{dx}[\tan^{n}(x)]=n[\tan(x)]^{n-1}\dfrac{d}{dx}(\tan(x))=n[\tan(x)]^{n-1}\sec^{2}(x)$
    d.  $\dfrac{d}{dx}[A\tan(x)]=A\sec^{2}(x)$ for any constant $A$

    Note that iv.$\dfrac{dy}{dx}=3\tan^{2}(x)\sec(x)$ and v. $\dfrac{dy}{dx}=-\csc^{2}(x^{3})$ are not the derivatives of a, b, c, or d.

### Question 03

Let $f(x)=\sec(g(x))$. If $g(2) = 0$ and $g^{\prime}(2) = -3$ then determine $f^{\prime}(2)$.

??? success "Answer"

    $f^{\prime}(2)=0$

    **Feedback**

    By the chain rule, we have

    $f^{\prime}(x)=\sec(g(x))\tan(g(x))g^{\prime}(x)$.

    Since $g(2) = 0$ and $g^{\prime}(2) = -3$, we have

    $\begin{aligned} f^{\prime}(2)&=\sec(g(2))\tan(g(2))g^{\prime}(2) \\ &=\sec(0)\tan(0)(-3) \\ &= (1)(0)(-3) \\ &= 0 \end{aligned}$

## Exercises

1.  Determine $\dfrac{dy}{dx}$.

    <!-- -->

    a.  $y = \tan(5x+2)$
    b.  $y = \sec(2x)$
    c.  $y = \cot(\sqrt{x})$
    d.  $y = \csc^{2}(x)$

2.  Determine $f'(x)$.

    <!-- -->

    a.  $f(x) = \Big(\tan(x)+\sin(x)\Big)^{2}$
    b.  $f(x) = \sec(x)\tan(x)$
    c.  $f(x) = \ln\Big(\sec(x)\Big)$
    d.  $f(x) = \cot^{3}(3x)$

3.  <!-- -->

    a.  Determine the value of $f'(0)$ if $f(x) = 5\tan(x) - \tan(3x)$.
    b.  Determine the value of $g'\left(\frac{\pi}{4}\right)$ if $g(x) = \csc(x)$.
    c.  Determine the value of $s'(0)$ if $s(t) = t \sec(t)$.
    d.  Determine the value of $h'(\pi)$ if $h(x) = \tan^{2}(\cos(x))$.

4.  Find all values of $x$ in the interval $\left[0,2\pi\right]$ for which the slope of the tangent to $y=f(x)$ is zero.

    <!-- -->

    a.  $y = e^{x}\csc(x)$
    b.  $y = \cos(x) \cot(x)$

5.  Determine the first and second derivative of the given function.

    <!-- -->

    a.  $f(x) = \tan^{2}(x)$
    b.  $f(x) = \sec(x)+\tan(x)$

6.  Let $y = \sec(x)\csc(x)$.

    <!-- -->

    a.  Determine $\dfrac{dy}{dx}$ in terms of only the functions $\sin(x)$ and $\cos(x)$.
    b.  Find the equations of all horizontal tangents to $y=f(x)$.
    c.  Find an equation of the tangent line to $y=f(x)$ at the point with $x$-value $\dfrac{\pi}{3}$.

7.  <!-- -->

    a.  For what values of $x$ in the interval $(0,2\pi)$ is the function $f(x) = \sin(x) \tan(x)$ increasing?
    b.  For what values of $x$ in the interval $(0,2\pi)$ is the function $f(x) = \tan^{2}(x)$ concave upward?

8.  Show that $\dfrac{d}{dx}\left(~\ln\!\sqrt{\dfrac{\tan^{2}(x)-1}{\sec^{2}(x)}}~~\right) =- \tan(2x)$.

??? success "Answers"

    1.  <!-- -->

        a.  $\dfrac{dy}{dx} = 5\sec^{2}(5x+2)$
        b.  $\dfrac{dy}{dx} = 2 \sec(2x)\tan(2x)$
        c.  $\dfrac{dy}{dx} = -\dfrac{\csc^2(\sqrt{x})}{2\sqrt{x}}$
        d.  $\dfrac{dy}{dx} = -2\csc^{2}(x)\cot(x)$

    2.  <!-- -->

        a.  $f'(x) = 2\Big(\tan(x) + \sin(x)\Big)\Big(\sec^{2}(x)+\cos(x)\Big)$
        b.  $f'(x) = \sec^{3}(x) + \sec(x)\tan^{2}(x)$
        c.  $f'(x) = \tan(x)$
        d.  $f'(x) = -9\cot^{2}(3x)\csc^{2}(3x)$

    3.  <!-- -->

        a.  $f'(0)= 2$
        b.  $g'\left(\frac{\pi}{4}\right)=-\sqrt{2}$
        c.  $s'(0)=1$
        d.  $h'(\pi)=0$

    4.  <!-- -->

        a.  $x = \dfrac{\pi}{4}$ and $x = \dfrac{5\pi}{4}$
        b.  $x = \dfrac{\pi}{2}$ and $x = \dfrac{3\pi}{2}$

    5.  <!-- -->

        a.  $f'(x) = 2 \tan(x) \sec^{2}(x)$ and $f''(x) = 4 \sec^{2}(x) \tan^{2}(x) + 2 \sec^{4}(x)$
        b.  $f'(x) = \sec(x) \tan(x) + \sec^{2}(x)$ and $f''(x) = \sec(x)\tan^{2}(x) + \sec^{3}(x) + 2 \sec^{2}(x)\tan(x)$

    6.  <!-- -->

        a.  $\dfrac{dy}{dx} = \csc(x) \sec(x) \Big(\tan(x) - \cot(x)\Big)= \dfrac{1}{\cos^{2}(x)} - \dfrac{1}{\sin^{2}(x)}$
        b.  $y = 2$ and $y=-2$
        c.  $y - \dfrac{4\sqrt{3}}{3} = \dfrac{8}{3}\left(x-\dfrac{\pi}{3}\right)$

    7.  <!-- -->

        a.  $\left(0,\dfrac{\pi}{2}\right)$ and $\left(\dfrac{\pi}{2}, \pi \right)$
        b.  $\left(0,\dfrac{\pi}{2}\right)$ and $\left(\dfrac{\pi}{2}, \dfrac{3\pi}{2} \right)$ and $\left(\dfrac{3\pi}{2}, 2\pi \right)$

    8.  Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Let $g(x) = \tan(x) + \sin(x)$, then $f(x) = \left[g(x)\right]^{2}$ and $g'(x) = \sec^{2}(x) + \cos(x)$ . Therefore, by the chain rule,

            $$
            \begin{align*} f'(x) &= 2g(x)g'(x) \\ &= 2\Big(\tan(x) + \sin(x)\Big)\Big(\sec^{2}(x)+\cos(x)\Big) \end{align*}
            $$

        b.  By the product rule,

            $$
            \begin{align*} f'(x) &= \sec(x) \left[\sec^{2}(x)\right] + \tan(x) \left[\sec(x)\tan(x)\right]\\ &= \sec^{3}(x) + \sec(x)\tan^{2}(x) \end{align*}
            $$

        c.  Let $g(x) =\sec(x)$, then $f(x) = \ln\Big(g(x)\Big)$. We have $g'(x) = \sec(x)\tan(x)$ and therefore, by the chain rule,

            $$
            \begin{align*} f'(x) &= \frac{1}{g(x)}\cdot g'(x) \\ &= \frac{\sec(x)\tan(x)}{\sec(x)} \\ &= \tan(x) \end{align*}
            $$

        d.  Let $g(x) = \cot(3x)$, then $f(x) = \left[g(x)\right]^{3}$. By the chain rule, $g'(x) = -3\csc^{2}(3x)$. Also, by the chain rule, we have

            $$
            \begin{align*} f'(x) &=3\left[g(x)\right]^{2} g'(x) \\ &= 3 \Big[\cot(3x)\Bigr]^{2}\left[-3\csc^{2}(3x)\right] \\ &= -9\cot^{2}(3x)\csc^{2}(3x) \end{align*}
            $$

    3.  There is no solution provided for this question.

    4.  The slope of the tangent to the curve is equal to zero when $\dfrac{dy}{dx} = 0$.

        <!-- -->

        a.  By the product rule,

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big(e^{x}\csc(x)\Big)\\ &= e^{x} \frac{d}{dx}\Big(\csc(x)\Big) + \csc(x) \frac{d}{dx}\Big(e^{x}\Big) \\ &= e^{x} \left[-\csc(x)\cot(x)\right] + \csc(x)\left[e^{x}\right] \\ &= e^{x} \csc(x)\Big(1 - \cot(x)\Big) \end{align*}
            $$

            Since $e^{x} \gt 0$ and $\csc(x) \neq 0$ for all $x$, we have $\dfrac{dy}{dx} = 0$ if and only if $1 - \cot(x) = 0$. Solving for $x$ gives

            $$
            \begin{align*} 1 - \cot(x) &= 0\\ \cot(x) &= 1 \\ \tan(x) &= 1 \\ x &= \frac{\pi}{4} + k \pi, ~ k \in \mathbb{Z} \end{align*}
            $$

            Over the interval $[0,2\pi]$, we have $x = \dfrac{\pi}{4}$ and $x = \dfrac{5\pi}{4}$ and therefore, the slope of the tangent to the curve is zero at $x = \dfrac{\pi}{4}$ and $x = \dfrac{5\pi}{4}$.

        b.  By the product rule,

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big(\cos(x)\cot(x)\Big)\\ &= \cos(x) \frac{d}{dx}\Big(\cot(x)\Big) + \cot(x) \frac{d}{dx}\Big(\cos(x)\Big) \\ &= \cos(x) \Big[-\csc^{2}(x)\Big] + \cot(x) \Big[- \sin(x)\Big]\\ &= -\cos(x) \csc^{2}(x) - \sin(x)\cot(x) \end{align*}
            $$

            Setting $\dfrac{dy}{dx} = 0$ and solving for $x$, gives

            $$
            \begin{align*} \frac{dy}{dx} = -\cos(x) \csc^{2}(x) & - \sin(x)\cot(x) = 0 \\ -\cos(x) \csc^{2}(x) &= \sin(x)\cot(x) \\ - \cos(x)\frac{1}{\sin^{2}(x)} &= \sin(x) \frac{\cos(x)}{\sin(x)} \\ - \cos(x)\frac{1}{\sin^{2}(x)} &= \cos(x) \\ \end{align*}
            $$

            This equality holds if $\cos(x) = 0$ or $\dfrac{1}{\sin^{2}(x)} = -1$. Since $\sin^{2}(x) = (\sin(x))^{2} \geq 0$ for all $x$, we cannot have the second case. Therefore, $\dfrac{dy}{dx} = 0$ if and only if $\cos(x) = 0$.

            Over the interval $[0,2\pi]$, this occurs when $x = \dfrac{\pi}{2}$ and $x= \dfrac{3\pi}{2}$ and so the slope of the tangent to the curve is zero at $x = \dfrac{\pi}{2}$ and $x= \dfrac{3\pi}{2}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  By the product rule,

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big(\sec(x)\csc(x)\Big) \\ &= \sec(x) \frac{d}{dx}\Big(\csc(x)\Big) + \csc(x) \frac{d}{dx}\Big(\sec(x)\Big)\\ &= \sec(x)\Big[-\csc(x) \cot(x) \Big] + \csc(x) \Big[\sec(x)\tan(x)\Big] \\ &= \csc(x) \sec(x) \Big[\tan(x) - \cot(x)\Big] \end{align*}
            $$

            Writing the above expression for the derivative in terms of sine and cosine and simplifying, we get

            $$
            \begin{align*} \frac{dy}{dx} &= \csc(x) \sec(x) \Big[\tan(x) - \cot(x)\Big]\\ &= \frac{1}{\sin(x)}\frac{1}{\cos(x)}\left(\frac{\sin(x)}{\cos(x)} - \frac{\cos(x)}{\sin(x)}\right) \\ &= \frac{1}{\cos^{2}(x)} - \frac{1}{\sin^{2}(x)} \end{align*}
            $$

        b.  The tangent line to $y=f(x)$ is horizontal when $\dfrac{dy}{dx} =0$. From part a), we have

            $$
            \frac{dy}{dx} = \frac{1}{\cos^{2}(x)} - \frac{1}{\sin^{2}(x)} = 0
            $$

            when $\cos(x) \neq 0$, $\sin(x) \neq 0$, and $\cos^{2}(x) = \sin^{2}(x)$.

            This occurs when

            $\tan^{2}(x) = 1$ or $\tan(x) = \pm1$

            We have $\tan(x) = 1$ when $x = \dfrac{\pi}{4} + k\pi$, $k \in \mathbb{Z}$ and $\tan(x)=-1$ when $x = \dfrac{3\pi}{4} + k\pi$, $k \in \mathbb{Z}$. Therefore, $y=f(x)$ has horizontal tangents at $x = \dfrac{\pi}{4}, \dfrac{3\pi}{4}, \dfrac{5\pi}{4}, \dfrac{7\pi}{4},\ldots$. To find the equations of the horizontal tangents, we evaluate $f(x)$ at each of these points. (The first four will suffice as $f(x)$ has period $2\pi$.)

            $$
            \begin{align*} ~~f\left(\frac{\pi}{4}\right) &= \sec\left(\frac{\pi}{4}\right) \csc\left(\frac{\pi}{4}\right) = \frac{1}{ \cos\left(\frac{\pi}{4}\right)} \frac{1}{ \cos\left(\frac{\pi}{4}\right)} = \frac{1}{\left(\sqrt{2}/2\right)} \frac{1}{\left(\sqrt{2}/2\right)} = \frac{4}{2} = 2 \\ f\left(\frac{3\pi}{4}\right) &= \sec\left(\frac{3\pi}{4}\right) \csc\left(\frac{3\pi}{4}\right) = \frac{1}{ \cos\left(\frac{3\pi}{4}\right)} \frac{1}{ \cos\left(\frac{3\pi}{4}\right)} = \frac{1}{\left(-\sqrt{2}/2\right)} \frac{1}{\left(\sqrt{2}/2\right)} = -\frac{4}{2} = -2 \\ f\left(\frac{5\pi}{4}\right) &= \sec\left(\frac{5\pi}{4}\right) \csc\left(\frac{5\pi}{4}\right) = \frac{1}{ \cos\left(\frac{5\pi}{4}\right)} \frac{1}{ \cos\left(\frac{5\pi}{4}\right)} = \frac{1}{\left(-\sqrt{2}/2\right)} \frac{1}{\left(-\sqrt{2}/2\right)} = \frac{4}{2} = 2 \\ f\left(\frac{7\pi}{4}\right) &= \sec\left(\frac{7\pi}{4}\right) \csc\left(\frac{7\pi}{4}\right) = \frac{1}{ \cos\left(\frac{7\pi}{4}\right)} \frac{1}{ \cos\left(\frac{7\pi}{4}\right)} = \frac{1}{\left(\sqrt{2}/2\right)} \frac{1}{\left(-\sqrt{2}/2\right)} = -\frac{4}{2} = -2 \\ \end{align*}
            $$

            Therefore, the horizontal tangents to $y=f(x)$ are $y = -2$ and $y=2$.

        c.  Since $f\left(\dfrac{\pi}{3}\right) = \dfrac{1}{ \cos\left(\frac{\pi}{3}\right)} \dfrac{1}{ \sin\left(\frac{\pi}{3}\right)} = \dfrac{1}{\left( \tfrac{1}{2} \right)} \dfrac{1}{\left( \tfrac{\sqrt{3}}{2} \right)} = \dfrac{4}{\sqrt{3}} = \dfrac{4\sqrt{3}}{3}$, the point of tangency is $\left(\dfrac{\pi}{3}, \dfrac{4\sqrt{3}}{3}\right)$. To find the slope of the tangent line, we calculate $\dfrac{dy}{dx}$ at $x = \dfrac{\pi}{3}$:

            $$
            \begin{align*} \left . \frac{dy}{dx}\right \vert_{x = \frac{\pi}{3}} &= \frac{1}{\cos^{2}\left(\frac{\pi}{3}\right)} - \frac{1}{\sin^{2}\left(\frac{\pi}{3}\right)} \\ &= \frac{1}{\left(1/2\right)^{2}} - \frac{1}{\left(\sqrt{3}/2\right)^{2}} \\ &= 4 - \frac{4}{3} \\ &= \frac{8}{3} \end{align*}
            $$

            Therefore, an equation for the tangent line to the curve is $y - \dfrac{4\sqrt{3}}{3} = \dfrac{8}{3}\left(x-\dfrac{\pi}{3}\right)$.

    7.  There is no solution provided for this question.

    8.  Let $y =\ln\left(\sqrt{\dfrac{\tan^{2}(x)-1}{\sec^{2}(x)}}\right)$. First, we simplify the expression for $y=f(x)$ by applying the rules of logarithms:

        $$
        y = \frac{1}{2}\ln \left(\frac{\tan^{2}(x)-1}{\sec^{2}(x)}\right) = \frac{1}{2} \ln\Big(\tan^{2}(x)-1\Big) - \frac{1}{2} \ln\Big(\sec^{2}(x)\Big)
        $$

        Differentiating the simplified expression gives:

        $$
        \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\left[ \frac{1}{2} \ln\Big(\tan^{2}(x)-1\Big) - \frac{1}{2} \ln\Big(\sec^{2}(x)\Big)\right] \\ &= \frac{1}{2}\left(\frac{1}{\tan^{2} - 1} \right)\frac{d}{dx}\Big[\tan^{2}(x)-1\Big] - \frac{1}{2}\left(\frac{1}{\sec^{2}(x)}\right) \frac{d}{dx}\Big[\sec^{2}(x)\Big] & \text{by the chain rule}\\ &= \frac{1}{2} \left(\frac{1}{\tan^{2} - 1}\right) \Big(2 \tan(x) \sec^{2}(x)\Big) - \frac{1}{2} \left(\frac{1}{\sec^{2} (x)}\right) \Big(2\sec(x) \Big(\sec(x) \tan(x) \Big)\Big)\\ &= \frac{\tan(x) \sec^{2}(x)}{\tan^{2}(x)-1} - \frac{\sec^{2}(x)\tan(x)}{\sec^{2}(x)} \\ &= \frac{\tan(x) \sec^{2}(x)}{\tan^{2}(x)-1} -\tan(x) \\ &= \frac{\tan(x) \sec^{2}(x)}{\tan^{2}(x)-1} - \frac{\tan(x) \Big(\tan^{2}(x) - 1\Big)}{\Big(\tan^{2}(x) - 1\Big)} \\ &= \frac{\tan(x) \sec^{2}(x) - \tan^{3}(x) + \tan(x)}{\tan^{2}(x) - 1}\\ &= \frac{\tan(x) \Big(1 + \tan^{2}(x)\Big) - \tan^{3}(x) + \tan(x)}{\tan^{2}(x) - 1} \\ &= \frac{\tan(x) + \tan^{3}(x) - \tan^{3}(x) + \tan(x)}{\tan^{2}(x) - 1} \\ &= \frac{2\tan(x) }{\tan^{2}(x)-1} \\ &= -\left(\frac{2\tan(x) }{1-\tan^{2}(x)}\right)\\ &= -\tan(2x) \end{align*}
        $$

        by the double angle formula for the tangent function.

        Alternatively, we could also first simplify the expression $\dfrac{\tan^2{(x)} - 1}{\sec^2{(x)}}$ before differentiating.

        Doing so, since $\cos{(x)} \neq 0$, we have

        $$
        \begin{align*} \dfrac{\tan^2{(x)} - 1}{\sec^2{(x)}} &= \cos^2{(x)} \left( \tan^2{(x)} - 1 \right) \\ &= \cos^2{(x)} \left[ \dfrac{\sin^2{(x)}}{\cos^2{(x)}} - 1 \right] \\ &= \sin^2{(x)} - \cos^2{(x)} \end{align*}
        $$

        Therefore,

        $$
        \begin{align*} \frac{dy}{dx} &= \frac{d}{dx} \Big[ \frac{1}{2} \ln {\Big(\sin^2{(x)} - \cos^2{(x)} \Big)} \Big], \cos{(x)} \neq 0 \\ &= \frac{1}{2} \left[ \frac{1}{\sin^2{(x)} - \cos^2{(x)}} \right] \frac{d}{dx} \Big( \sin^2{(x)} - \cos^2{(x)} \Big) \\ &= \frac{1}{2} \left[ \frac{2\sin{(x)}\cos{(x)} - 2\cos{(x)}(-\sin{(x)})}{\sin^2{(x)} - \cos^2{(x)}} \right] \\ &= \frac{\sin{(x)}\cos{(x)} + \sin{(x)}\cos{(x)}}{\sin^2{(x)} - \cos^2{(x)}} \\ &= \frac{2\sin{(x)}\cos{(x)}}{-\left( \cos^2{(x)} - \sin^2{(x)} \right)} \\ &= \frac{\sin{(2x)}}{-\cos{(2x)}} \\ &= -\tan{(2x)} \end{align*}
        $$
