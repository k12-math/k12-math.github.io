---
title: "Derivatives of Sine and Cosine Functions"
source: "https://courseware.cemc.uwaterloo.ca/11/24/assignments/193"
course: "Calculus and Vectors"
---

# Derivatives of Sine and Cosine Functions

## Lesson Part 1

### In This Module

We will examine the derivatives of the sine and cosine functions both graphically and using the formal definition of the derivative.

### Derivative of $\sin(x)$

Recall the graph of the function $f(x)=\sin(x)$, where $x$ is in radians. Here we see a picture of the sine curve over the interval from $-2\pi$ to $2\pi$.

![Graph of sine of x.](../../../assets/cemc/calculus-and-vectors/b8d57579-sine.png)

At this point, we are familiar with how to sketch the graph of the first derivative, $f'(x)$, of a function, given a graph of the original function $f(x)$.

Starting with a sketch of the function $f(x)=\sin(x)$, take some time now and try to produce a rough sketch of the graph of the derivative. Pay special attention to the horizontal tangents (when the derivative is $0$) and when the slope is positive or negative. Try this now.

Now that we have a rough sketch of the derivative, we can further explore the derivative of $\sin(x)$ using the following Maple investigation. In this investigation, you will see the graph of $f(x) = \sin(x)$ and a tangent line drawn at one point on the left side of the graph. If you use the slider to slide the point on the graph to the right, you will see a numerical computation of the slopes of tangent lines to the function $y=\sin(x)$ at numerous points as the tangent travels from the left side to the right side of the graph. Simultaneously, you will also see a graph appear that is plotting the numerical values $(x, f'(x))$ on the same set of axes. This is giving a rough sketch of the shape of the derivative, $f'(x)$. If we were to draw a continuous curve through these plotted points, what function would you see? How close is this sketch of the derivative to your own?

## Investigation 1

See investigation 1 in the side navigation.

## Lesson Part 2

### Derivative of $\sin(x)$

From the Maple investigation, we see that the first derivative of $f(x) = \sin(x)$ has the following shape. Here we see the graph of $f(x)=\sin(x)$ and $f'(x)$ sketched on the same set of axes:

![Graph of sine x and its derivative from -2 pi to 2 pi.](../../../assets/cemc/calculus-and-vectors/7989fc7f-sine2.png)

Consider the graph over the interval $[-\pi,\pi]$, as we know the function $\sin(x)$ is $2\pi$ periodic:

![](../../../assets/cemc/calculus-and-vectors/723fc454-sine2_b.png)

We make the following observations about $f'(x)$:

<!-- -->

-   $f'(x) = 0$ at the points $x = \pm \dfrac{\pi}{2}$, corresponding to the points at which $f(x) = \sin(x)$ has horizontal tangents
-   $f'(x) \lt 0$ on $\left[ -\pi , -\dfrac{\pi}{2} \right]$, $f'(x) \gt 0$ on $\left[-\dfrac{\pi}{2} ,\dfrac{\pi}{2} \right]$, and $f'(x) \lt 0$ on $\left[ \dfrac{\pi}{2} , \pi \right]$, corresponding to when the slope of the sine curve is positive and negative (this is also reflected in the graph where the derivative is below the $x$-axis or above the $x$-axis)
-   the graph of $f'(x)$ satisfies $-1 \leq f'(x) \leq 1$
-   the function $f'(x)$ achieves its maximum value of $1$ at the point $x = 0$, and its minimum value of $-1$ at the points $x = \pm \pi$ in our interval

This tells us that the steepest slopes occur at these points, $x=0$ and $x=\pm \pi$. In particular, it tells us that when the function $f(x)=\sin(x)$ passes through the origin, it does so with a slope of $1$. Similarly, when it passes through $x=\pm\pi$, it does so with a slope with $-1$. This analysis, along with the above sketch, provides good evidence that $f'(x) = \cos(x)$.

Let's confirm the graphical evidence by applying the definition of the derivative to the function $f(x)=\sin(x)$.

Here we recall the definition of the derivative

$$
f'(x)=\lim_{h \rightarrow 0} \dfrac{f(x+h) - f(x)}{h}
$$

Now, remember here that $x$ and $h$ are both measured in radians. Substituting $f(x)=\sin(x)$

$$
f'(x)= \lim_{h \rightarrow 0} \dfrac{\sin(x+h) - \sin(x)}{h}
$$

Now, we're going to try and compute this limit. First thing, we apply the addition law for the sine function, $\sin(A+B) = \sin(A)\cos(B) + \cos(A)\sin(B)$:

$$
f'(x)=\lim_{h\rightarrow 0} \dfrac{\sin(x)\cos(h) + \cos(x)\sin(h)- \sin(x)}{h}
$$

The rest of the terms remain the same. Here with some rearranging, we can factor out the common term of sine x in the first and the third term in the numerator. And so we have

$$
\begin{align*} f'(x)&=\lim_{h \rightarrow 0} \dfrac{\sin(x) \cos(h) - \sin(x) + \cos(x) \sin(h)}{h}\\ &=\lim_{h \rightarrow 0} \left[ \dfrac{\sin(x) \left(\cos(h) - 1\right) + \cos(x) \sin(h)}{h} \right] \end{align*}
$$

Next, we divide through by $h$ and get the following two terms

$$
f'(x)=\lim_{h \rightarrow 0} \left[ \sin(x) \left(\dfrac{(\cos(h) - 1)}{h}\right) + \cos(x) \left(\dfrac{\sin(h)}{h}\right) \right]
$$

We isolate the terms involving $h$. Here we have a sum of two terms, each term being a product. So using the limit laws for sums and products, we can rewrite this limit as

$$
f'(x)=\lim_{h \rightarrow 0} \Bigr[\sin(x)\Bigr] \cdot \displaystyle \lim_{h \rightarrow 0}\left[\dfrac{\cos(h) - 1}{h} \right] + \displaystyle \lim_{h \rightarrow 0} \Bigr[\cos(x)\Bigr] \cdot \displaystyle \lim_{h \rightarrow 0}\left[\dfrac{\sin(h)}{h} \right]
$$

provided that each of these four limits indeed exists.

Since $x$ is a constant when we are computing a limit with respect to $h$, we have

$$
\lim_{h \rightarrow 0} \Bigr[\sin(x)\Bigr] = \sin(x) \hspace{10mm} \lim_{h \rightarrow 0} \Bigr[\cos(x)\Bigr]= \cos(x)
$$

and so the expression becomes

$$
f'(x) = \sin(x)\cdot \lim_{h \rightarrow 0}\left[\frac{\cos(h) - 1}{h} \right] + \cos(x)\cdot \lim_{h \rightarrow 0}\left[\frac{\sin(h)}{h} \right]
$$

Neither of the above functions of $h$ are defined at $h=0$, and our limit laws are not helpful here. We will do some numerical analysis to examine the behaviour of these functions as $h$ approaches $0$ from the left and from the right.

Consider the following table of values:

|   |   |   |
| --- | --- | --- |
| $h$ | $\dfrac{\sin(h)}{h}$ | $\dfrac{\cos(h)-1}{h}$ |
| $1$ | $0.8414709848$ | $-0.4596976941$ |
| $0.5$ | $0.9588510772$ | $-0.2448348762$ |
| $0.4$ | $0.9735458558$ | $-0.1973475150$ |
| $0.3$ | $0.9850673557$ | $-0.1488783697$ |
| $0.2$ | $0.9933466540$ | $-0.0996671110$ |
| $0.1$ | $0.9983341665$ | $-0.0499583470$ |
| $0.05$ | $0.9995833854$ | $-0.0249947920$ |
| $0.01$ | $0.9999833334$ | $-0.0049999600$ |
| $0.001$ | $0.9999998333$ | $-0.0005000000$ |

|   |   |   |
| --- | --- | --- |
| $h$ | $\dfrac{\sin(h)}{h}$ | $\dfrac{\cos(h)-1}{h}$ |
| $-1$ | $0.8414709848$ | $0.4596976941$ |
| $-0.5$ | $0.9588510772$ | $0.2448348762$ |
| $-0.4$ | $0.9735458558$ | $0.1973475150$ |
| $-0.3$ | $0.9850673557$ | $0.1488783697$ |
| $-0.2$ | $0.9933466540$ | $0.0996671110$ |
| $-0.1$ | $0.9983341665$ | $0.0499583470$ |
| $-0.05$ | $0.9995833854$ | $0.0249947920$ |
| $-0.01$ | $0.9999833334$ | $0.0049999600$ |
| $-0.001$ | $0.9999998333$ | $0.0005000000$ |

Here, we're starting with $h=-1$ and letting $h$ slowly approach $0$ from the left. From the table, it looks like the quotient $\dfrac{\sin(h)}{h}$ is approaching $1$. Similarly, if we start at the value of $h=1$ and let $h$ slowly approach $0$ from the right, it appears that the value of $\dfrac{\sin(h)}{h}$ is approaching $1$.

Making similar observations for the second column in terms of the cosine function, we see that these numerical values are approaching something close to $0$ from the left and from the right. As suggested by the numerical data, we guess that the limits are $1$ and $0$ respectively.

In fact, this is indeed the case:

$$
\displaystyle \lim_{h \rightarrow 0}\left[\frac{\sin(h)}{h} \right]=1 \ \hspace{1 cm}\text{and} \hspace{1 cm} \ \lim_{h \rightarrow 0}\left[\frac{\cos(h) - 1}{h} \right]=0
$$

The formal proofs of these limits are not presented here, but they can be shown using a geometric argument and a result called the squeeze theorem.

Substituting these limits into our original expression for $f'(x)$, we get

$$
\begin{align*} f'(x)=& \sin(x) \cdot \lim_{h \rightarrow 0}\left[\frac{\cos(h) - 1}{h} \right] + \cos(x) \cdot \lim_{h \rightarrow 0}\left[\frac{\sin(h)}{h} \right] \\ &= \sin(x) (0) + \cos(x) (1) \\ &= \cos(x) \end{align*}
$$

We get the following differentiation formula:

$$
\dfrac{d}{dx}\Big(\sin(x)\Big) = \cos(x)
$$

Now it's important to note here that the limit calculations we attempted to verify our only valid if we're taking $h$ in radians. You can examine for yourself what happens to $\dfrac{\sin(h)}{h}$ or $\dfrac{\cos(h-1)}{h}$ if we measure $h$ in degrees. You will do some analysis of this in the student exercises at the end of this module. For now, we note that this differentiation formula only holds if we're measuring $x$ in radians.

## Lesson Part 3

### Derivative of $\cos(x)$

This time we start with the graph of the function $f(x)=\cos(x)$, where $x$ is in radians. Here we see a sketch over the interval from $-2\pi$ to $2 \pi$.

![graph of f(x)=cos(x)](../../../assets/cemc/calculus-and-vectors/8e6a8125-cosine.png)

Starting with a sketch of the function $f(x)=\cos(x)$, take some time now and try to produce a rough sketch of the first derivative $f'(x)$. Again, we pay special attention to things like horizontal tangents and when the slope is positive or negative.

We can further explore the derivative of $\cos(x)$ using a similar Maple investigation to that used in the case of the sine function. As Maple plots the derivative of the cosine function at numerous points, what function do you see? How close is this sketch of the derivative to your own?

## Investigation 2

See investigation 2 in the side navigation.

## Lesson Part 4

### Derivative of $\cos(x)$

Again, the derivative sketched here looks similar to our trigonometric functions. In fact, it looks like the function $-\sin(x)$.

![graph of f(x)=cos(x) and its derivative](../../../assets/cemc/calculus-and-vectors/fb933051-cosine2.png)

Based on the above sketch, we suspect that $f'(x) = -\sin(x)$.

Let's confirm our guess using the identity

$$
\sin^{2}(x) + \cos^{2}(x) = 1
$$

and the fact that

$$
\dfrac{d}{dx}\Big(\sin(x)\Big) = \cos(x)
$$

Differentiating the above identity implicitly, with respect to $x$, and using the chain rule, we get

$$
\begin{align*} \dfrac{d}{dx}\left(\sin^{2}(x) + \cos^{2}(x) \right) &= \dfrac{d}{dx}\left((\sin(x))^{2} + (\cos(x))^{2} \right) \\ &= 2 \sin(x) \left( \dfrac{d}{dx}\Big(\sin(x)\Big)\right) + 2 \cos(x) \left( \dfrac{d}{dx}\Big(\cos(x)\Big)\right)\\ &= 0 \end{align*}
$$

Of course, the derivative of the right hand side is the derivative of $1$, which is a constant, so it's $0$. Substituting the fact that $\dfrac{d}{dx}\Big(\sin(x)\Big) = \cos(x)$, we get

$$
2 \sin(x)\cos(x)+ 2 \cos(x) \left( \dfrac{d}{dx}\Big(\cos(x)\Big)\right) = 0
$$

Next, we isolate the term $\dfrac{d}{dx}\Big(\cos(x)\Big)$ as follows:

$$
\begin{align*} 2 \cos(x) \left( \dfrac{d}{dx}\Big(\cos(x)\Big)\right)&= -2 \sin(x)\cos(x)\\ \dfrac{d}{dx}\Big(\cos(x)\Big)&=-\dfrac{2 \sin(x)\cos(x)}{2 \cos(x)} \hspace{1 cm}\text{provided }\cos(x)\neq 0\\ &= -\sin(x) \end{align*}
$$

we conclude that $\dfrac{d}{dx}\Big(\cos(x)\Big) = -\sin(x)$ as desired.

**Note:** Using limits, we can show that this formula also holds for values of $x$ for which $\cos(x)=0$.

We get the following differentiation formula:

$\dfrac{d}{dx}\Big(\cos(x)\Big) = -\sin(x)$

This formula only holds if $x$ is measured in radians.

## Lesson Part 5

### Examples

Now let's apply these to new differentiation formulas in some examples.

#### Example 1—Part A

Find the derivative of the following function.

$$
f(x) = \sin(3x+2)
$$

##### Solution—Part A

Now, here we have a composition of functions where the outer function is the sine function. And we know that $\dfrac{d}{du}\Big(\sin(u)\Big)= \cos(u)$ for any variable $u$. So using the chain rule, we have

$$
\begin{align*} f'(x) &= \cos(3x+2) (3) \\ &= 3 \cos(3x+2) \end{align*}
$$

#### Example 1—Part B

Find the derivative of the following function.

$$
f(x) = e^{x}\cos(x)
$$

##### Solution—Part B

Here we have a product of functions, so we need to use the product rule, along with the differentiation formula for cosine. By the product rule, we have

$$
\begin{align*} f'(x)&= e^{x} \left( \dfrac{d}{dx}\Big(\cos(x)\Big)\right) + \cos(x)\left(\dfrac{d}{dx}\Big(e^{x}\Big)\right)\\ &= e^{x}(-\sin(x)) + \cos(x)\left(e^{x}\right)\\ &=e^{x}(\cos(x)-\sin(x)) \end{align*}
$$

#### Example 1—Part C

Find the derivative of the following function.

$$
f(x) = \sin(x)\cos\left(x^{2}\right)
$$

##### Solution—Part C

Here we have a product of functions, and one of the functions is a composition of functions. So we should need the product rule and the chain rule here.

$$
\begin{align*} f'(x)&=\sin(x) \dfrac{d}{dx}\Big(\cos\left(x^{2}\right)\Big) + \cos\left(x^{2}\right) \dfrac{d}{dx}\Big(\sin(x)\Big)\\ &=\sin(x) \bigr(-\sin\left(x^{2}\right)(2x)\bigr) + \cos\left(x^{2}\right)\cos(x) &\text{since }\ \dfrac{d}{du}\Big(\cos(u)\Big) =-\sin(u)\\ &= -2x\sin(x)\sin\left(x^{2}\right) + \cos(x)\cos\left(x^{2}\right) \end{align*}
$$

### Check Your Understanding A

#### Question

Determine the derivatives, $\dfrac{dy}{dx}$, of the four given curves.

<!-- -->

a.  $y=\sin(4x)$
b.  $y=4\cos(x)$
c.  $y=\sin(x^{4})$
d.  $y=\cos^{4}(x)$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{dy}{dx}=4\cos(4x)$
    b.  $\dfrac{dy}{dx}=-4\sin(x)$
    c.  $\dfrac{dy}{dx}=4x^{3}\cos(x^{4})$
    d.  $\dfrac{dy}{dx}=-4\cos(x)^{3}\sin(x)$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}[\sin(Ax)] = A\cos(Ax)$ for any constant $A$
    b.  $\dfrac{d}{dx}[A\cos(x)] = A\sin(x)$ for any constant $A$
    c.  $\dfrac{d}{dx}[\sin(x^{n})] = [\cos(x^{n})]\frac{d}{dx}(x^{n})=nx^{n-1}\cos(x^{n})$
    d.  $\dfrac{d}{dx}[\cos^{n}(x)] = n[\cos(x)]^{n-1}\dfrac{d}{dx}(\cos(x))=-n[\cos(x)]^{n-1}\sin(x)$

## Lesson Part 6

### Examples

#### Example 2

Find the $17^{th}$ derivative of $f(x) = \sin(x)$.

??? success "Solution"

    Now we could go ahead and just try and differentiate the function $17$ times and see what we spit out. But instead, we're going to look at the first few derivatives of $f(x) = \sin(x)$ and try and figure out a pattern.

    $$
    \begin{align*} f'(x)&=\cos(x)\\ f''(x)&=-\sin(x)\\ f^{(3)}&=-\cos(x)\\ f^{(4)}&=-(-\sin(x)) = \sin(x)\\ f^{(5)}&=\cos(x) \end{align*}
    $$

    We observe that the successive derivatives follow a pattern. In particular, the cycle of the four functions $\{\sin(x), \cos(x), -\sin(x), -\cos(x)\}$ repeats indefinitely. So we don't actually have to compute the $17^{th}$ derivative. We can just exploit this pattern.

    Since $f^{(4)}(x) = \sin(x)$, this pattern must repeat for all multiples of $4$. Therefore, we must have $f^{(4)}(x)=f^{(8)}(x)=f^{(12)}(x)=f^{(16)}(x) = \sin(x)$ as well.

    We're looking for the $17^{th}$ derivative, so differentiating one more time, we get

    $$
    \begin{align*} f^{(17)}(x) &= \dfrac{d}{dx}\left(f^{(16)}(x)\right)\\ &= \dfrac{d}{dx}\Big(\sin(x)\Big)\\ &= \cos(x) \end{align*}
    $$

## Lesson Part 7

### Examples

#### Example 3

Find an equation of the tangent line to the curve $y = \dfrac{x \sin(x)}{\cos(x) + 1}$ at the point $\left(\dfrac{\pi}{2},\dfrac{\pi}{2}\right)$.

??? success "Solution"

    So to find an equation of a tangent line, we need the slope of the tangent line and we need a point on the curve. We're given the point on the curve, so we need to find the slope of the tangent line. To do so, we need to first find an expression for the derivative $f'(x)$.

    Here we have a quotient, and so we're going to use the quotient rule. But within the numerator, we have a product. So before we apply the quotient rule, let's first compute the derivative of the numerator using the product rule and the fact that $\dfrac{d}{dx}\Big(\sin(x)\Big) = \cos(x)$:

    $$
    \begin{align*} \dfrac{d}{dx}\Big(x\sin(x)\Big) &= x \left(\dfrac{d}{dx}\Big(\sin(x)\Big)\right) + \sin(x) \left(\dfrac{d}{dx}\Big(x\Big)\right)\\ &= x \cos(x) + \sin(x) \end{align*}
    $$

    Using the quotient rule, we get

    $$
    \begin{align*} f'(x)&=\dfrac{(\cos(x)+1)\left[{\color{Violet}\dfrac{d}{dx}\Big(x\sin(x)\Big)}\right] - (x\sin(x)) \left[\dfrac{d}{dx}\Big(\cos(x)+1\Big)\right]}{(\cos(x)+1)^{2}}\\ &=\dfrac{(\cos(x)+1)\left[ {\color{Violet} x \cos(x) + \sin(x)}\right] - x \sin(x) \left[-\sin(x)\right]}{(\cos(x)+1)^{2}}\\ &=\dfrac{(\cos(x)+1)\left[ x \left( \cos(x)\right) + \sin(x)\right] + x \sin^{2}(x)}{(\cos(x)+1)^{2}} \end{align*}
    $$

    Now here, we could expand the numerator and attempt to simplify, but instead, we will substitute the value of $x=\dfrac{\pi}{2}$ into this expression directly:

    $$
    \begin{align*} f'\left(\dfrac{\pi}{2}\right)&=\dfrac{\left({\color{BrickRed}\cos\left(\frac{\pi}{2}\right)}+1\right)\left[ \left(\frac{\pi}{2}\right)\left( {\color{BrickRed}\cos\left(\frac{\pi}{2}\right)}\right) + {\color{NavyBlue}\sin\left(\frac{\pi}{2}\right)}\right] + \left(\frac{\pi}{2}\right) {\color{NavyBlue}\sin^{2}\left(\frac{\pi}{2}\right)}}{\left({\color{BrickRed}\cos\left(\frac{\pi}{2}\right)}+1\right)^{2}}\\ &=\dfrac{\left({\color{BrickRed}0}+1\right)\left[ \left(\frac{\pi}{2}\right) ({\color{BrickRed}0}) + {\color{NavyBlue}1} \right] + \left(\frac{\pi}{2}\right) ({\color{NavyBlue}1})^{2}}{\left({\color{BrickRed}0}+{\color{NavyBlue}1}\right)^{2}}\\ &=\dfrac{(1)(1) + \frac{\pi}{2}}{1}\\ &=\dfrac{\pi}{2}+1\\ &=\dfrac{\pi+2}{2} \end{align*}
    $$

    Therefore, an equation for the tangent line to the curve $y = \dfrac{x \sin(x)}{\cos(x) + 1}$ at the point $\left(\dfrac{\pi}{2},\dfrac{\pi}{2}\right)$ is

    $$
    y = \dfrac{\pi}{2} +\left( \dfrac{\pi+2}{2}\right)\left(x-\dfrac{\pi}{2}\right)
    $$

    **Note:**

    It is important to reiterate here that the formulas $\dfrac{d}{dx}\Big(\sin(x)\Big) = \cos(x)$ and $\dfrac{d}{dx}\Big(\cos(x)\Big) = -\sin(x)$ only hold if $x$ is measured in radians. You will explore the case where $x$ is measured in degrees in the student exercises. This will include an investigation of the trigonometric limits

    $$
    \displaystyle \lim_{h \rightarrow 0} \dfrac{\sin(h)}{h} \hspace{1 cm}\text{and}\hspace{1 cm} \lim_{h \rightarrow 0} \dfrac{\cos(h)-1}{h}
    $$

    when $h$ is measured in degrees instead of radians. We note that, in general, when solving calculus problems involving trigonometric functions, $x$ is measured in radians.

### Check Your Understanding B

#### Question

Let $f(x) = \sin(g(x))$. If $g(1)=\dfrac{1}{4}\pi$ and $g^{\prime}(1)=-3$ then determine $f^{\prime}(1)$.

??? success "Answer"

    $f^{\prime}(1)=-\dfrac{3}{2}\sqrt{2}$

    **Feedback**

    By the chain rule, we have

    $f^{\prime}(x)=\cos(g(x))g^{\prime}(x)$.

    Since $g(1)=\dfrac{1}{4}\pi$ and $g^{\prime}(1)=-3$, we have

    $\begin{aligned} f^{\prime}\left(1\right) &= \cos\left(g\left(1\right)\right)g^{\prime}\left(1\right) \\ &= \cos\left(\dfrac{1}{4}\pi\right)\left(-3\right) \\ &= \left(\dfrac{1}{2}\sqrt{2}\right)\left(-3\right) \\ &= -\dfrac{3}{2}\sqrt{2} \end{aligned}$

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

|   |   |
| --- | --- |
| **Lesson Question** | **Review Question** |
| Lesson Part 5: Check Your Understanding A | Question 01 |
| Lesson Part 7: Check Your Understanding B | Question 02 |

## Review

### Question 01

Determine the derivatives, $\dfrac{dy}{dx}$, of the four given curves.

<!-- -->

a.  $y=\sin(4x)$
b.  $y=4\cos(x)$
c.  $y=\sin(x^{4})$
d.  $y=\cos^{4}(x)$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{dy}{dx}=4\cos(4x)$
    b.  $\dfrac{dy}{dx}=-4\sin(x)$
    c.  $\dfrac{dy}{dx}=4x^{3}\cos(x^{4})$
    d.  $\dfrac{dy}{dx}=-4\cos(x)^{3}\sin(x)$

    **Feedback**

    <!-- -->

    a.  $\dfrac{d}{dx}[\sin(Ax)] = A\cos(Ax)$ for any constant $A$
    b.  $\dfrac{d}{dx}[A\cos(x)] = A\sin(x)$ for any constant $A$
    c.  $\dfrac{d}{dx}[\sin(x^{n})] = [\cos(x^{n})]\frac{d}{dx}(x^{n})=nx^{n-1}\cos(x^{n})$
    d.  $\dfrac{d}{dx}[\cos^{n}(x)] = n[\cos(x)]^{n-1}\dfrac{d}{dx}(\cos(x))=-n[\cos(x)]^{n-1}\sin(x)$

### Question 02

Let $f(x) = \sin(g(x))$. If $g(1)=\dfrac{1}{4}\pi$ and $g^{\prime}(1)=-3$ then determine $f^{\prime}(1)$.

??? success "Answer"

    $f^{\prime}(1)=-\dfrac{3}{2}\sqrt{2}$

    **Feedback**

    By the chain rule, we have

    $f^{\prime}(x)=\cos(g(x))g^{\prime}(x)$.

    Since $g(1)=\dfrac{1}{4}\pi$ and $g^{\prime}(1)=-3$, we have

    $\begin{aligned} f^{\prime}\left(1\right) &= \cos\left(g\left(1\right)\right)g^{\prime}\left(1\right) \\ &= \cos\left(\dfrac{1}{4}\pi\right)\left(-3\right) \\ &= \left(\dfrac{1}{2}\sqrt{2}\right)\left(-3\right) \\ &= -\dfrac{3}{2}\sqrt{2} \end{aligned}$

## Exercises

1.  Determine the derivative of the given function.

    <!-- -->

    a.  $f(x) = \cos(\pi x)$
    b.  $g(x) = \sin(x^{2}+1)$
    c.  $f(x) = 2\sin(x) + \cos(-x)$
    d.  $h(x) = \sin\left(\dfrac{1}{x}\right)$

2.  Determine $\dfrac{dy}{dx}$.

    <!-- -->

    a.  $y = x\cos(x)$
    b.  $y= \cos(x)\sin(x)$
    c.  $y = \dfrac{\sin(x)}{x}$
    d.  $y = x^{2} \sin(x) + \cos\left(x^2\right)$

3.  Determine the value of $f'(\pi)$.

    <!-- -->

    a.  $f(x) = \cos(x - 2 \pi)$
    b.  $f(x) = \sin(3x) - 3x$
    c.  $f(x) =( x^{3}-1) \sin(x)$
    d.  $f(x) = \sqrt{\cos(2x) + \sin(2x)}$

4.  Find all values of $x$ in the interval $[0,2\pi]$ at which the tangent to the given curve is horizontal.

    <!-- -->

    a.  $y = \sin(x+\pi)$
    b.  $y = x - 2\cos(x)$
    c.  $y= \cos(x) + \sin(x)$
    d.  $y= \cos\left(\dfrac{x^{2}}{9}\right)$

5.  <!-- -->

    a.  Find an equation of the tangent line to the curve $y = e^{x} \cos(x)$ at $x=0$.
    b.  Find an equation of the tangent line to the curve $y = x^{2}\sin(x)$ at the point $(\pi,0)$.

6.  Let $y = \dfrac{\sin(x)}{\cos(x)+1}$. Determine $\dfrac{dy}{dx}$ and $\dfrac{d^{2}y}{dx^2}$. Simplify the expressions as much as possible.

7.  Find the $53^{rd}$ derivative of the the function $g(x) = -\cos(x)$.

8.  Find the absolute extremes of the function $f(x) = e^{-x}\Big(\cos(x) + \sin(x)\Big)$ over the interval $\left[ -\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$.

9.  In this question, we will examine the limits

    $\displaystyle \lim_{h \rightarrow 0} \frac{\sin(h)}{h} = \frac{\pi}{180}$ and $\displaystyle \lim_{h \rightarrow 0} \frac{\cos(h)-1}{h} =0$

    where $h$ is measured in degrees.

    <!-- -->

    a.  Calculate the values of $\dfrac{\sin(h)}{h}$ for $h= \pm1, \pm 0.1, \pm 0.01, \pm 0.001$ degrees. Compare these values to the exact value of the limit given in the question.
    b.  Calculate the values of $\dfrac{\cos(h)-1}{h}$ for $h= \pm1, \pm 0.1, \pm 0.01, \pm 0.001$ degrees. Compare these values to the exact value of the limit given in the question.
    c.  Using the definition of the derivative, and using the limits given above, determine $\dfrac{d}{dx}\Big(\sin(x)\Big)$ if $x$ is measured in degrees.
    d.  Use the result from part c), along with the identity $\sin^{2}(x) + \cos^{2}(x) = 1,$ determine $\dfrac{d}{dx}\Big(\cos(x)\Big)$ if $x$ is measured in degrees.

10. The equation $y'' + 25y = 0$ is called a **differential equation** since it involves an unknown function $y$ and one of its derivatives, $y''$. Find two values of $k$ such that the function $y = \cos(kt) + \sin(kt)$ satisfies the given differential equation.

??? success "Answers"

    1.  <!-- -->

        a.  $f'(x) = -\pi\sin(\pi x)$
        b.  $g'(x) = 2x\cos(x^{2}+1)$
        c.  $f'(x) = 2\cos(x) + \sin(-x) = 2\cos(x) - \sin(x)$
        d.  $h'(x) = -\dfrac{1}{x^{2}}\cos\left(\dfrac{1}{x}\right)$

    2.  <!-- -->

        a.  $\dfrac{dy}{dx} = \cos(x) - x\sin(x)$
        b.  $\dfrac{dy}{dx} = \cos^{2}(x) - \sin^{2}(x)$
        c.  $\dfrac{dy}{dx} = \dfrac{x\cos(x) - \sin(x)}{x^{2}}$
        d.  $\dfrac{dy}{dx} = x^{2}\cos(x) + 2x\sin(x) - 2x\sin(x^{2})$

    3.  <!-- -->

        a.  $f'(\pi) = 0$
        b.  $f'(\pi) = -6$
        c.  $f'(\pi) = 1-\pi^{3}$
        d.  $f'(\pi) = 1$

    4.  <!-- -->

        a.  $x = \dfrac{\pi}{2}, \dfrac{3\pi}{2}$
        b.  $x = \dfrac{7\pi}{6},\dfrac{11\pi}{6}$
        c.  $x = \dfrac{\pi}{4}, \dfrac{5\pi}{4}$
        d.  $x = 0, 3 \sqrt{\pi}$

    5.  <!-- -->

        a.  $y = x+1$
        b.  $y = -\pi^{2}(x - \pi)$

    6.  $\dfrac{dy}{dx} = \dfrac{1}{\cos(x)+1}$ and $\dfrac{d^{2}y}{dx^{2}}=\dfrac{\sin(x)}{(\cos(x)+1)^{2}}$.

    7.  $g^{(53)}(x) = \sin(x)$

    8.  The absolute minimum is equal to $- e^{\frac{\pi}{2}}$ and occurs at $x= -\dfrac{\pi}{2}$, and the absolute maximum is equal to $1$ and occurs at $x =0$.

    9.  <!-- -->

        a.  &nbsp;

            |   |   |
            | --- | --- |
            | $h$<br> (in degrees) | $\dfrac{\sin{(h)}}{h}$ |
            | $1$ | $0.01745241$ |
            | $0.1$ | $0.01745328$ |
            | $0.01$ | $0.01745329$ |
            | $0.001$ | $0.01745329$ |
            | $-0.001$ | $0.01745329$ |
            | $-0.01$ | $0.01745329$ |
            | $-0.1$ | $0.01745328$ |
            | $-1$ | $0.01745241$ |

            The numerical values of $\dfrac{\sin(h)}{h}$, as $h$ approaches zero, appear to be approaching a value around $0.01745329$.\
            The exact value of the limit is $\dfrac{\pi}{180} \approx 0.01745329$ when rounded to $8$ decimal places.

        b.  &nbsp;

            |   |   |
            | --- | --- |
            | $h$<br> (in degrees) | $\dfrac{\cos{(h)}-1}{h}$ |
            | $1$ | $-0.00015230$ |
            | $0.1$ | $-0.00001523$ |
            | $0.01$ | $-0.00000152$ |
            | $0.001$ | $-0.00000015$ |
            | $-0.001$ | $0.00000015$ |
            | $-0.01$ | $0.00000152$ |
            | $-0.1$ | $0.00001523$ |
            | $-1$ | $0.00015230$ |

            The numerical values of $\dfrac{\cos(h)-1}{h}$, as $h$ approaches zero, appear to be approaching a value around $0$.\
            The exact value of the limit is $0$.

        c.  If $x$ is measured in degrees then $\dfrac{d}{dx}\Big(\sin(x)\Big) = \dfrac{\pi}{180}\cos(x)$.

        d.  If $x$ is measured in degrees then $\dfrac{d}{dx}\Big(\cos(x)\Big) = -\dfrac{\pi}{180}\sin(x)$.

    10. $k = -5, 5$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx} \Big(x \cos(x)\Big)\\ &= x\frac{d}{dx}\Big(\cos(x)\Big) + \cos(x) \frac{d}{dx}\Big(x\Big) & \text{by the product rule} \\ &= x~ \Big(-\sin(x)\Big) + \cos(x)(1) \\ &= \cos(x) - x\sin(x) \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx} \Big(\cos(x)\sin(x)\Big) \\ &= \cos(x)\frac{d}{dx}\Big(\sin(x)\Big) + \sin(x) \frac{d}{dx}\Big(\cos(x)\Big) & \text{by the product rule} \\ &= \cos(x)\Big(\cos(x)\Big)+ \sin(x)\Big(-\sin(x)\Big)\\ &=\cos^{2}(x) - \sin^{2}(x) \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx} \left(\dfrac{\sin(x)}{x}\right)\\ &= \frac{x\dfrac{d}{dx}\Big(\sin(x)\Big) - \sin(x) \dfrac{d}{dx}\Big(x\Big)}{x^{2}} & \text{by the quotient rule} \\ &= \frac{x\Big(\cos(x)\Big) - \sin(x)(1)}{x^{2}} \\ &= \frac{x\cos(x) - \sin(x)}{x^{2}} \end{align*}
            $$

            You can also use the product rule and differentiate $y = x^{-1}\sin(x)$.

        d.  &nbsp;

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx} \Big(x^{2} \sin(x) + \cos\left(x^{2}\right)\Big)\\ &= \frac{d}{dx}\Big(x^{2} \sin(x)\Big) + \frac{d}{dx} \Big( \cos\left(x^{2}\right)\Big)\\ \end{align*}
            $$

            The first derivative can be found using the product rule:

            $$
            \begin{align*} \frac{d}{dx}\Big(x^{2}\sin(x)\Big) &=x^{2} \frac{d}{dx}\Big(\sin(x)\Big) + \sin(x) \frac{d}{dx}\Big(x^{2}\Big)\\ &= x^{2} \Big(\cos(x)\Big) + \Big(\sin(x)\Big) (2x) \\ &= x^{2}\cos(x) + 2x\sin(x) \end{align*}
            $$

            The second derivative can be found using the chain rule where $y = \cos(u)$ and $u = x^{2}$:

            $$
            \begin{align*} \frac{d}{dx} \Big( \cos\left(u\right)\Big) &= \left(\frac{dy}{du}\right) \left(\frac{du}{dx}\right)\\ &= \Big(-\sin(u)\Big) \left(\frac{du}{dx}\right) \\ &= - \sin\left(x^{2}\right) \frac{d}{dx}\Big(x^{2}\Big) ~~ \text{as }u = x^{2} \\ &= -\sin\left(x^{2}\right)\left(2x\right) \\ &= - 2x \sin\left(x^{2}\right) \end{align*}
            $$

            Therefore, we have

            $$
            \frac{dy}{dx} = \frac{d}{dx}\Big(x^{2} \sin(x)\Big) + \frac{d}{dx} \Big( \cos\left(x^{2}\right)\Big)= x^{2}\cos(x) + 2x\sin(x)- 2x \sin\left(x^{2}\right)
            $$

    3.  There is no solution provided for this question.

    4.  The tangent line to the curve is horizontal when $\dfrac{dy}{dx}=0$.

        <!-- -->

        a.  By the chain rule, we have

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big(\sin(x+\pi)\Big) \\ &= \cos(x+\pi) \frac{d}{dx}\Big(x+\pi\Big) \\ &= \cos(x+\pi)(1) \\ &= \cos(x+\pi) \end{align*}
            $$

            and so $\dfrac{dy}{dx} = \cos(x+\pi) = 0$ when $x +\pi = \dfrac{\pi}{2} + k\pi$ for any integer $k$. This occurs when $x = \dfrac{\pi}{2} + k\pi$. Over the interval $[0,2\pi]$, the curve has a horizontal tangent at $x = \dfrac{\pi}{2}$ and $x= \dfrac{3\pi}{2}$.

        b.  Differentiating, we have

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big(x - 2\cos(x) \Big) \\ &= \frac{d}{dx}\Big(x\Big) - 2 \frac{d}{dx}\Big(\cos(x)\Big) \\ &= 1 - 2\Big(-\sin(x)\Big) \\ &= 1 + 2\sin(x) \end{align*}
            $$

            So, $\dfrac{dy}{dx} = 1 + 2\sin(x) = 0$ when $\sin(x) = -\dfrac{1}{2}$, which occur when $x = -\dfrac{\pi}{6} + 2k\pi$ or $x = \dfrac{7\pi}{6} + 2k\pi$ for any integer $k$. Over the interval $[0,2\pi]$, the curve has a horizontal tangent at $x =\dfrac{7\pi}{6}, \dfrac{11\pi}{6}$.

        c.  Differentiating, we have

            $$
            \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\Big(\cos(x) + \sin(x) \Big) \\ &= \frac{d}{dx}\Big(\cos(x)\Big) + \frac{d}{dx}\Big(\sin(x)\Big) \\ &= - \sin(x) + \cos(x) \\ \end{align*}
            $$

            and so $\dfrac{dy}{dx} = -\sin(x) + \cos(x)= 0$ when $\sin(x) = \cos(x)$ or $\dfrac{\sin(x)}{\cos(x)} = \tan(x) = 1$. This occurs when $x = \dfrac{\pi}{4} + k\pi$ for any integer $k$. Over the interval $[0,2\pi]$, the curve has a horizontal tangent at $x = \dfrac{\pi}{4}$ and $x= \dfrac{5\pi}{4}$.

        d.  Here we have a composition of function: $y = \cos(u)$ where $u = \dfrac{x^{2}}{9}$.

            We differentiate using the chain rule as follows:

            $$
            \begin{align*} \frac{dy}{dx} &=\left( \frac{dy}{du} \right) \left(\frac{du}{dx}\right)\\ &= \Big(-\sin(u)\Big) \left(\frac{du}{dx}\right) \\ &= -\sin\left(\frac{x^{2}}{9}\right) \frac{d}{dx} \left(\frac{x^{2}}{9}\right) ~~ \text{as }u = \frac{x^{2}}{9} \\ &= -\sin\left(\frac{x^{2}}{9}\right)\left(\frac{2x}{9}\right) \\ &= - \frac{2}{9}x \sin\left(\frac{x^{2}}{9}\right) \end{align*}
            $$

            Therefore, we have $\dfrac{dy}{dx} = 0$ if and only if $x = 0$ or $\sin\left(\dfrac{x^{2}}{9}\right) = 0$. The second equality occurs when

            $$
            \frac{x^{2}}{9} =k\pi, ~k \in \mathbb{Z}
            $$

            Solving this equation for $x$, we get

            $$
            \begin{align*} \frac{x^{2}}{9} &= k\pi, ~ k \in \mathbb{Z}\\ x^{2} &= 9k \pi, ~ k \in \mathbb{Z}\\ x &= \pm 3 \sqrt{k \pi}, ~ k \in \mathbb{Z} \end{align*}
            $$

            All negative solutions lie outside of the interval $[0,2\pi]$, along with any solutions with $k \geq 2$ as $3 \sqrt{2\pi} \gt 2\pi$.

            Therefore, over the interval $[0,2\pi]$, we have $\dfrac{dy}{dx} = 0$ when $x = 3 \sqrt{(0)\pi} = 0$ and $x=3 \sqrt{(1)\pi} = 3 \sqrt{\pi}$. We conclude that the curve has horizontal tangents at $x = 0$ and $x = 3 \sqrt{\pi} \approx 5.3$.

    5.  There is no solution provided for this question.

    6.  Let $y = \dfrac{\sin(x) }{\cos(x)+1}$. This function is undefined for all $x$ such that $\cos(x) =-1$, or $x = \pi + 2k\pi= (2k+1)\pi$, $k \in \mathbb{Z}$. Hence the domain of this function is $x \neq (2k+1)\pi$, $k \in \mathbb{Z}$.

        By the quotient rule, we have

        $$
        \begin{align*} \frac{dy}{dx} &= \frac{\Big(\cos(x)+1\Big) \dfrac{d}{dx}\Big(\sin(x)\Big) - \sin(x)\dfrac{d}{dx}\Big(\cos(x)+1\Big)}{(\cos(x)+1)^{2}} \\ &= \frac{\Big(\cos(x)+1\Big) \Big(\cos(x)\Big) - \sin(x)\Big(-\sin(x)\Big)}{\Big(\cos(x)+1\Big)^{2}} \\ &= \frac{\cos(x)\Big(\cos(x)+1\Big)+ \sin^{2}(x)}{\Big(\cos(x)+1\Big)^{2}} \end{align*}
        $$

        Before differentiating again to find the second derivative, we will expand the numerator and simplify the expression for the derivative:

        $$
        \begin{align*} \frac{dy}{dx} &= \frac{\cos(x)\Big(\cos(x)+1\Big)+ \sin^{2}(x)}{\Big(\cos(x)+1\Big)^{2}} \\ &= \frac{\cos^{2}(x) + \cos(x)+ \sin^{2}(x)}{\Big(\cos(x)+1\Big)^{2}} \\ &= \frac{\cos(x)+ \left[\cos^{2}(x) + \sin^{2}(x)\right]}{\Big(\cos(x)+1\Big)^{2}} \\ &= \frac{\cos(x)+ 1}{\Big(\cos(x)+1\Big)^{2}} \\ &= \frac{1}{\cos(x)+1}, \text{ as }\cos(x) \neq -1. \end{align*}
        $$

        The domain of $\dfrac{dy}{dx}$ is the same as the domain of $y = f(x)$.

        Now, we differentiate the simplified expression for $\dfrac{dy}{dx}$ to obtain $\dfrac{d^{2}y}{dx^{2}}$:

        $$
        \begin{align*} \frac{d^{2}y}{dx^{2}} &= \frac{d}{dx}\left(\frac{dy}{dx}\right)\\ &= \frac{d}{dx}\left( \frac{1}{\cos(x)+1}\right) \\ &= \frac{d}{dx}\left[ (\cos(x)+1)^{-1}\right] \\ &= (-1)\Big(\cos(x) + 1\Big)^{-2} \frac{d}{dx} \Big(\cos(x)+1\Big) & \text{by the power rule and the chain rule} \\ &= (-1)\Big(\cos(x) + 1\Big)^{-2}\Big(-\sin(x)\Big) \\ &= \frac{\sin(x)}{\Big(\cos(x)+1\Big)^{2}} \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  The absolute extremes of the function $f(x) = e^{-x}\Big(\cos(x) + \sin(x)\Big)$ will occur at a critical point in the interval $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$ or at an endpoint of the interval. We start by locating any critical points of $f(x)$:

        $$
        \begin{align*} f'(x) &= e^{-x}\Big( -\sin(x) + \cos(x)\Big) + \Big( \cos(x) + \sin(x) \Big)(-e^{-x}) & \text{by the product rule} \\ &= e^{-x}\Big( - \cos(x) - \sin(x) - \sin(x) + \cos(x) \Big) \\ &= e^{-x}\Big( -2\sin(x) \Big) \\ &= -2e^{-x} \sin(x) \end{align*}
        $$

        Since $f(x)$ and $f'(x)$ are defined for all $x$, critical points can occur only when $f'(x) =0$. Since $-2e^{-x} \neq 0$ for all $x$, we have $f'(x) = 0$ if and only if $\sin(x) = 0$. This occurs when

        $$
        x= k\pi, k \in \mathbb{Z}
        $$

        and therefore, the only critical point in the interval $\left[-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$ occurs at $x=0$

        Now, we test the function values at the critical point and the two endpoints:

        $$
        \begin{align*} f\left(-\frac{\pi}{2}\right) = e^{\frac{\pi}{2}}\left(\cos\left(-\frac{\pi}{2}\right) + \sin\left(-\frac{\pi}{2}\right)\right) = e^{\frac{\pi}{2}} (0 -1) = -e^{\frac{\pi}{2}} &\approx -4.81 \\ f(0) = e^{0} \Big(\cos(0) + \sin(0)\Big) = e^{0} (1+0) = e^{0} &= 1\\ f\left(\frac{\pi}{2}\right) = e^{-\frac{\pi}{2}}\left(\cos\left(\frac{\pi}{2}\right) + \sin\left(\frac{\pi}{2}\right)\right) = e^{-\frac{\pi}{2}} (0 +1) = e^{-\frac{\pi}{2}} &\approx 0.208 \end{align*}
        $$

        Comparing the above values, we see that the absolute minimum is equal to $- e^{\frac{\pi}{2}}$ and occurs at $x= -\dfrac{\pi}{2}$, and the absolute maximum is equal to $1$ and occurs at $x =0$.

    9.  There is no solution provided for this question.

    10. Suppose that $y = \cos(kt) + \sin(kt)$ for some $k \in \mathbb{R}$. Then, we have

        $$
        \begin{align*} y ' &= -\sin(kt) (k) + \cos(kt)(k) \\ &= k\cos(kt) -k\sin(kt) \\ \end{align*}
        $$

        and

        $$
        \begin{align*} y'' &= k \Bigr[(-\sin(kt))(k)\Bigr] - k\Bigr[(\cos(kt))(k)\Bigr] \\ &= -k^{2}\sin(kt) - k^{2} \cos(kt) \end{align*}
        $$

        In order for $y$ to satisfy the given differential equation, the expressions for $y$ and $y''$ need to satisfy the relation $y'' + 25y = 0$. We have

        $$
        \begin{align*} y'' + 25y &= \Bigr[-k^{2}\sin(kt) - k^{2} \cos(kt)\Bigr] + 25\Bigr[ \cos(kt) + \sin(kt) \Bigr] \\ &= (25 -k^{2})\cos(kt) + (25 -k^{2})\sin(kt)\\ &= (25 -k^{2})\Big(\cos(kt)+ \sin(kt)\Big) \end{align*}
        $$

        If $25-k^{2}=0$, then this expression is equal to $0$ for all $t$. Therefore, the function $y = \cos(kt) + \sin(kt)$ satisfies the differential equation for $k = -5,5$.

        We can also verify directly that $y = \cos(5t) + \sin(5t)$ and $y = \cos(-5t) + \sin(-5t)$ indeed satisfy the equation $y'' + 25y=0$.
