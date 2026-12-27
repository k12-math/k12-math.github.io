---
title: "Definition of the Derivative and Differentiability"
source: "https://courseware.cemc.uwaterloo.ca/11/20/assignments/103"
course: "Calculus and Vectors"
---

# Definition of the Derivative and Differentiability

## Lesson Part 1

### The Derivative

In our study of limits and rates of change, we saw that the slope of the tangent line to the graph of $y = f(x)$ at the point $(a, f(a))$ is calculated by finding the limit of the difference quotient, and this is defined as

$$
\displaystyle\lim_{h\rightarrow 0} \dfrac{\Delta y}{\Delta x} = {\displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h) - f(a)}{h}
$$

provided this limit exists.

The slope of the tangent line is used to find the instantaneous rate of change of $y$ with respect to $x$ at $x = a$.

In calculus, this limit is called the derivative of $f(x)$ at $x = a$. The process of finding the derivative is called differentiation.

By definition, the derivative, $f'(x)$, of function $f(x)$ for any value $x$ in the domain of $f$ is thus

$$
f'(x) = \displaystyle\lim_{h\rightarrow 0} \dfrac{f(x+h) - f(x)}{h}
$$

if the limit exists.

In function notation, which was introduced to us by Joseph-Louis Lagrange who lived from 1736 to 1813, the derivative of the function $f$ with respect to $x$ is symbolized as $f'(x)$ and pronounced “$f$ prime of $x$.”

We can also represent the derivative in Leibniz notation which was given to us by Gottfried Wilhelm Leibniz in 1684. The derivative of $y(x)$ is symbolized as $\dfrac{dy}{dx}$ and pronounced “dee $y$ by dee $x$.” We can also use the short form $y'$, pronounced “$y$ prime.”

The domain of the derivative function depends on whether the value of the limit exists for all values within the domain of the original function.

The domain of the derivative function may be smaller than the domain of the original function.

## Lesson Part 2

### Examples

Let's now try the following example, using the definition of the derivative, to find the derivative of a function.

#### Example 1—Part A

For the curve $f(x) = x^2 + 2x + 1$ find the derivative of $f(x)$.

??? success "Solution"

    By the definition of the derivative,

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \dfrac{f(x+h) - f(x)}{h}
    $$

    Let's now substitute $(x + h)$ into $f(x)$. We also know that $f(x)$ is the expression $x^2 + 2x + 1$. So substituting this expression into the definition of the derivative, we have the limit

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \dfrac{(x+h)^2 + 2(x+h) + 1 - (x^2 + 2x + 1)}{h}
    $$

    We now expand the expressions in the numerator.

    $$
    f'(x)= \displaystyle\lim_{h\rightarrow 0} \dfrac{x^2 + 2hx + h^2 + 2x + 2h + 1 - x^2 - 2x - 1}{h}
    $$

    Looking for common terms in this expression and simplifying these terms, this expression simplifies to

    $$
    f'(x)= \displaystyle\lim_{h\rightarrow 0} \dfrac{2hx + h^2 + 2h}{h}
    $$

    Consider each of the terms in the numerator of this expression. Each term has a common factor of $h$. Let's remove it now.

    $$
    f'(x)= \displaystyle \lim_{h\to 0} \dfrac{h(2x+h+2)}{h}
    $$

    By removing this common factor of $h$, we can now cancel this $h$ with the $h$ in the denominator.

    $$
    f'(x)= \displaystyle\lim_{h\rightarrow 0}\, (2x + h + 2)
    $$

    Now we need to find the limit as $h \rightarrow 0$. Using limit properties we find

    $$
    f'(x)= 2x + 2
    $$

    Therefore, $f'(x)= 2x + 2$.

    Now that we have an expression for $f'(x)$, we can use this as a function to find the slope of the tangent at any point along the curve.

### Check Your Understanding A

#### Question

Use the definition of the derivative to find $f^{\prime}(x)$ when $f(x)=-3 x-2$.

??? success "Answer"

    $f^{\prime}(x) = -3$

    **Feedback**

    By the definition of the derivative we have

    $$
    f^{\prime}(x)=\lim _{h \rightarrow 0} \frac{f(x+h)-f(x)}{h}
    $$

    Since $f(x)=-3 x-2$ we have $f(x+h)=-3 x-3 h-2$ and so

    $$
    \begin{aligned} f^{\prime}(x)&=\lim _{h \rightarrow 0} \frac{((-(3(x+h)))-2)-((-(3 x))-2)}{h} \\ &=\lim _{h \rightarrow 0} \frac{(-3 x-3 h-2)-(-3 x-2)}{h} \\ &=\lim _{h \rightarrow 0} \frac{-(3 h)}{h} \\ &=\lim _{h \rightarrow 0}(-3) \\ &=-3 \end{aligned}
    $$

#### Example 1—Part B

For the curve $f(x) = x^2 + 2x + 1$ use the derivative and the values of $f'(-3)$ and $f(-3)$ to find the slope and equation of the tangent line to the curve $y=f(x)$ at $x=-3$.

??? success "Solution"

    To find the slope of the tangent at $x = -3$, we substitute $-3$ into the function $f'(x)$.

    At $x = -3$,

    $$
    \begin{align*} m_{\text{tangent}} &= f'(-3) \\ &= 2(-3) + 2 \\ &=-4 \end{align*}
    $$

    So we know that the slope of the tangent is $-4$ when $x = -3$.

    Also, $f(-3)=4$, so using the slope-point form of the equation of the tangent line to $y=f(x)$ at $x=-3$ gives

    $$
    y-4 = -4(x+3)
    $$

    By isolating for $y$, we see that the equation of the tangent line is

    $$
    y = -4x -8
    $$

## Lesson Part 3

### Examples

Let's try another example. This time we're going to differentiate a rational function, again using the definition of the derivative.

#### Example 2—Part A

Given $f(x) = \dfrac{1}{x+3}$ find the derivative of $f(x)$ with respect to $x$.

??? success "Solution"

    Once again we start by writing the definition of the derivative.

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \dfrac{f(x+h) - f(x)}{h}
    $$

    Let's substitute $(x + h)$ into the expression for $f(x)$. We also know that $f(x)$ is the expression $\dfrac{1}{x+3}$. So substituting this expression into the definition of the derivative, we have the limit

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \dfrac{\frac{1}{(x+h)+3} - \frac{1}{x+3}}{h}
    $$

    Now rather than writing the denominator as a quotient, to keep our fractions simple we can also write this as multiplication by a fraction $\frac{1}{h}$.

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \left[\dfrac{1}{h}\left(\frac{1}{(x+h)+3} - \frac{1}{x+3}\right)\right]
    $$

    To subtract these two expressions, we must find a common denominator. Our common denominator here is the quantity of $(x + 3)(x + h + 3)$. Do not bother simplifying these two expressions in the denominator. You will see later that the multiplication of these two expressions will work out very nicely.

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \left[\dfrac{1}{h}\left(\dfrac{1(x+3)-1(x+h+3)}{(x+3)(x+h+3)}\right)\right]
    $$

    Let's now simplify the numerator by collecting like terms.

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \left[\dfrac{1}{h}\left(\dfrac{-h}{(x+3)(x+h+3)}\right)\right]
    $$

    So we now have a factor of $h$ in the numerator and a factor of $h$ in the denominator. We can cancel these factors of $h$, leaving us with

    $$
    f'(x) = \displaystyle\lim_{h\rightarrow 0} \left(\dfrac{-1}{(x+3)(x+h+3)}\right)
    $$

    Evaluating this for the limit as $h \rightarrow 0$ and using our limit properties, we get the function

    $$
    f'(x) =-\dfrac{1}{(x+3)^2}
    $$

#### Example 2—Part B

State the domain of the function, $f(x) = \dfrac{1}{x+3}$, and the domain of its derivative.

??? success "Solution"

    For $f(x) = \dfrac{1}{x+3}$, we know that $x \neq -3$, as this would give us a value of $0$ in the denominator of $f(x)$, and we cannot, of course, divide by $0$.

    So the domain of $f(x)$ is

    $$
    D_{f(x)}= \{x\mid x \ne -3, x \in \mathbb{R}\}
    $$

    Let's now look at the expression $f'(x) =-\dfrac{1}{(x+3)^2}$. Note $f'(x)$ is also not defined at $x = -3$, since by substituting $-3$ into the denominator of $f'(x)$ we again would have division by $0$.

    So the domain of $f'(x)$ is

    $$
    D_{f'(x)} = \{x \mid x \ne -3, x \in \mathbb{R}\}
    $$

    **Note:** In this example, the domain of the function and the domain of its derivative are the same. We will see another example where this is not the case.

## Lesson Part 4

### Examples

Try the following example on your own and then, when you're finished, follow the solution.

#### Example 3—Part A

Given $y =f(x)= \sqrt{x+2}$. Find the derivative of $y$ with respect to $x$.

??? success "Solution"

    We begin by writing the definition of the derivative. In this case, since the function is defined $y$ in terms of $x$, let's use Leibniz's notation for the derivative.

    $$
    \dfrac{dy}{dx} = \displaystyle\lim_{h\rightarrow 0} \ \dfrac{f(x+h) - f(x)}{h}
    $$

    Substituting $x + h$ into the function $f(x)$, we get

    $$
    \dfrac{dy}{dx} = \displaystyle\lim_{h\rightarrow 0} \ \left(\dfrac{\sqrt{x + h + 2} - \sqrt{x + 2}}{h} \right)
    $$

    Now, you may have gotten a bit stuck at this point. We need to cancel the factor $h$ in the denominator with a factor of $h$ in the numerator in order to evaluate this limit. However, the only term with $h$ in it in the numerator is underneath a square root sign. How do we remove a factor of $h$ in the numerator so that we can cancel with the factor of $h$ in the denominator?

    Well, to do this we're going to use the process of rationalizing the numerator.

    Since the numerator in this case is a binomial, we must employ the idea of difference of squares to rationalize this numerator. So since the original expression had the $\sqrt{x + h + 2} - \sqrt{x + 2}$, we're going to multiply this numerator by its conjugate, which is $\sqrt{x + h + 2} + \sqrt{x + 2}$.

    Of course, we can't just multiply the numerator by this expression since that would change the overall value of the function. However, if we also multiply the denominator by this conjugate expression, then really we've only multiplied by $\dfrac{1}{1}$, which, of course, is allowed, and does not change the value of our expression.

    Let's do that now.

    $$
    \dfrac{dy}{dx} = \displaystyle\lim_{h\rightarrow 0} \ \left(\dfrac{\sqrt{x + h + 2} - \sqrt{x + 2}}{h} \right)\left(\dfrac{\sqrt{x + h + 2} + \sqrt{x + 2}}{\sqrt{x + h + 2} + \sqrt{x + 2}}\right)
    $$

    So we must multiply the two binomials in the numerator together.

    $$
    \sqrt{x + 2}\sqrt{x + h + 2} -\sqrt{x + 2}\sqrt{x + h + 2} = 0
    $$

    <!-- -->

    -   Multiplying the expression $\sqrt{x + h + 2}\sqrt{x + h + 2}$ gives us just $x + h + 2$.

    -   Don't actually expand $\sqrt{x + 2}\sqrt{x + h + 2}$ because in our next step we have to multiply the opposite, $-\sqrt{x + 2}\sqrt{x + h + 2}$.

        This would mean that we're going to add this product and we are going to subtract this product. This gives us a net of $0$.

    -   Lastly, we need to multiply the final two terms, $-\sqrt{x+2}\sqrt{x+2}= -(x + 2)$

    The numerator is rationalized. Now don't forget, we also have to multiply the denominator by these square roots.

    Once again, leave the denominator as a product of these two functions. Don't bother multiplying these two factors together.

    $$
    \begin{align*} \dfrac{dy}{dx} &= \displaystyle\lim_{h\rightarrow 0} \ \left(\dfrac{\sqrt{x + h + 2} - \sqrt{x + 2}}{h} \right)\left(\dfrac{\sqrt{x + h + 2} + \sqrt{x + 2}}{\sqrt{x + h + 2} + \sqrt{x + 2}}\right) \\ &= \displaystyle\lim_{h\rightarrow 0} \ \dfrac{(x + h + 2) - (x + 2)}{h(\sqrt{x + h + 2} + \sqrt{x + 2})} \end{align*}
    $$

    Now that we've rationalized the numerator, let's simplify by collecting like terms.

    $$
    \dfrac{dy}{dx} = \displaystyle\lim_{h\rightarrow 0} \ \dfrac{h}{h(\sqrt{x + h + 2} + \sqrt{x + 2})}
    $$

    The numerator simplifies to just be $h$. So we now have a factor of $h$ in the numerator and a factor of $h$ in the denominator, which can be canceled, leaving us with

    $$
    \dfrac{dy}{dx} = \displaystyle\lim_{h\rightarrow 0} \ \dfrac{1}{\sqrt{x + h + 2} + \sqrt{x + 2}}
    $$

    We are now ready to evaluate this limit. When $h \rightarrow 0$, we can use the limit properties to determine that

    $$
    \begin{align*} \dfrac{dy}{dx} &= \dfrac{1}{\sqrt{x + (0) + 2} + \sqrt{x + 2}} \\ &= \dfrac{1}{2\sqrt{x + 2}} \end{align*}
    $$

#### Example 3—Part B

Given $y =f(x)= \sqrt{x+2}$. State the domain of the function and the domain of its derivative.

??? success "Solution"

    We now know that if $y=\sqrt{x+2}$, then $\dfrac{dy}{dx} = \dfrac{1}{2\sqrt{x + 2}}$.

    We know that the function, $\sqrt{x + 2}$, is only defined for all values of $x$ greater than or equal to $-2$. Of course, $x$ can be any real vaule, however, it must fall within this interval.

    Now when we regard $\dfrac{dy}{dx}$, we notice that $\sqrt{x + 2}$ is in the denominator. If we were to substitute $x = -2$ into this expression, we would have division by $0$, and that is not allowed. Also, we know that the $\sqrt{x + 2}$ is only defined for values of $x \geq -2$. But again, remember, in this case $x \neq -2$, as it would give us division by $0$.

    The domains of the function and its derivative are

    $$
    D_{y} = \{x~|~x \geq -2, x \in \mathbb{R}\}
    $$

    $$
    D_{\frac{dy}{dx}} = \{x~|~x \gt -2, x \in \mathbb{R}\}
    $$

    **Note:** In this example, the domain of the function and the domain of its derivative are not the same.

#### Check Your Understanding B

##### Question

Evaluate the limit of the given difference quotient.

$$
\lim _{h \rightarrow 0} \dfrac{(5+h)^2-25}{h}
$$

What value is the above limit calculating?

<!-- -->

a.  $f^{\prime}(25)$ for $f(x)=x^2$
b.  $f^{\prime}(5)$ for $f(x)=x^2$
c.  $f^{\prime}(25)$ for $f(x)=\sqrt{x}$
d.  $f^{\prime}(0)$ for $f(x)=x^2+5$

??? success "Answer"

    The answer is option b, $f^{\prime}(5)$ for $f(x)=x^2$.

    **Feedback**

    First, notice that if we substitute $h=0$ into the expression $\dfrac{(5+h)^2-25}{h}$ we get the indeterminate form $\dfrac{0}{0}$. However, we can evaluate the limit by expanding the numerator and simplifying the fraction as follows: Since

    $$
    \begin{align*}(5+h)^2-25&=25+10 h+h^2-25\\&=10 h+h^2\\&=h(10+h)\end{align*}
    $$

    we have

    $$
    \begin{align*} \lim _{h \rightarrow 0} \dfrac{(5+h)^2-25}{h}&=\lim _{h \rightarrow 0} \dfrac{h(10+h)}{h}\\ &=\lim _{h \rightarrow 0}(10+h)\\ &=10 \end{align*}
    $$

    By definition of the derivative, $f^{\prime}(a)=\dfrac{f(a+h)-f(a)}{h}$. If we let $f(x)=x^2$ then $f(5+h)=(5+h)^2$ and $f(5)=5^2=25$ and so the limit is calculating the value of $f^{\prime}(5)$ for $f(x)=x^2$.

## Lesson Part 5

So now that we've practiced using the definition of the derivative to differentiate different functions, we now need to talk about differentiability.

### Differentiability

A function $f(x)$ is differentiable at $x=a$ if $f'(a)$ exists.

For $f'(a)$ to exist, the limit of the difference quotient must exist

$$
{\displaystyle\lim_{h\rightarrow 0}} \dfrac{f(a+h) - f(a)}{h}
$$

**Note:** The existence of $f'(a)$ guarantees that $f(x)$ must be continuous at $x=a$.

In other words, if the derivative exists at a value $a$, then we know that the original graph of $f(x)$ is continuous at that value.

Why is this the case? Well, let's recall our study of limits.

In our study of limits, we saw that for the limit of the difference quotient to exist,

<!-- -->

-   $\displaystyle\lim_{h\rightarrow 0^+} \dfrac{f(a+h) - f(a)}{h}$ must exist,
-   $\displaystyle\lim_{h\rightarrow 0^-} \dfrac{f(a+h) - f(a)}{h}$ must exist, and
-   $\displaystyle\lim_{h\rightarrow 0^+} \dfrac{f(a+h) - f(a)}{h}= \displaystyle\lim_{h\rightarrow 0^-} \dfrac{f(a+h) - f(a)}{h}$.

That is, for the limit to exist, the limit from the left must exist, the limit from the right must exist, and these two limits must be equal.

There are several ways these conditions may not be met at some point $x=a$ in the domain of $f$. Let's look at those now.

<!-- -->

1.  A function, $f(x)$, with a discontinuity at a point $x=a$ in its domain will not satisfy one or more of the three conditions, and hence will not be differentiable at $x=a$.

    Types of discontinuities we have seen include removable discontinuities, jump discontinuities, and discontinuities at asymptotes. All of these will fail one or more of the three conditions.

2.  A function, $f(x)$, with a sharp point or corner, called a cusp, at a point $x=a$ will not be differentiable at this point.

    ![](../../../assets/cemc/calculus-and-vectors/4f57a803-cusps.png)

    If the curve, $y=f(x)$, has a tangent line at $x=a$, then the curve will be smooth and unbroken at $x=a$.

    The tangent's slope, $f'(a)$, will determine how steep the curve is at the point of tangency.

    However, a function will not be differentiable at a value $x=a$ where the curve has a cusp because, at such points, the slope approaches different limits from the left and right.

    Therefore, we cannot draw a tangent at this point. At this point (the cusp), the function is not differentiable.

    If we were to zoom in at a point on a graph where a cusp exists, we would still see a sharp corner in this graph.

    ![](../../../assets/cemc/calculus-and-vectors/4f4811d3-cuspzoom.png)

    However, if we were to zoom in at a point on a graph where there is no cusp, we would see the curve straighten and begin to resemble a line as we zoomed in further.

    If a function has a cusp within its domain, then the function is not differentiable at that point.

    **Check Your Understanding C**

    **Question**

    The graph of $f(x)$ is given. State all values of $x$ at which $f(x)$ is not differentiable. Separate answers with commas, e.g. $2,3,1$.

    ![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/c8f15ecb-review01d-question.png)

    **Image Description:** The function $f(x)$ enters the graph at the point $(-4,17)$. It then goes to the point $(-2,5)$ with a slight curve that is concave up. Then it goes to the point $(2,5)$ while passing through the point $(0,9)$ with a curve that is concave down. Then it leaves the graph at the point $(4,9)$ in a straight line.

    **Answer**

    $f(x)$ is not differentiable at $x=-2$ and $x=2$.

    **Feedback**

    Since the graph of $f(x)$ has a sharp corner at $x=2, f(x)$ is not differentiable at $x=-2$. Since the graph of $f(x)$ also has a sharp corner at $x=2, f(x)$ is not differentiable at $x=2$. The function $f(x)$ is differentiable at every other $x$-value on the graph.

3.  Finally, a function, $f(x)$, will not be differentiable at a value of $x$ where the slope of the tangent to the curve $y=f(x)$ is infinite.

    Consider the graph of $f(x) = x^{\frac{1}{3}}$, which we could also define as $\sqrt[3]{x}$.

    For example, at $x=0$, the slope of the tangent to the function $f(x)=x^{\frac{1}{3}}$ is infinite since we would draw a vertical tangent at this point.

    ![A sketch of the curve x to the exponent one third, which has an infinite slope at x equals 0.](../../../assets/cemc/calculus-and-vectors/4e5fdc2b-infiniteslope.png)

    If at any point within the domain of $f(x)$ the slope is infinite, then we know that $f(x)$ is not differentiable at this point.

    **Check Your Understanding D**

    **Question**

    Consider the following four functions. Without actually finding a formula for the derivative, determine all functions that are NOT differentiable at $x=-1$. (Hint: Examine the continuity of the function or consider the graph.)

    <!-- -->

    a.  $f(x)=\dfrac{-(2 x)}{1-x^2}$
    b.  $f(x)=\dfrac{x+1}{x^2+3 x+2}$
    c.  $f(x)=\sqrt[3]{x+2}$
    d.  $f(x)=|3 x+2|+4$

    **Answer**

    The answer is option d, $f(x)=|3 x+2|+4$, and b, $f(x)=\dfrac{x+1}{x^2+3 x+2}$.

    **Feedback**

    ![The function from option A, described in detail below.](../../../assets/cemc/calculus-and-vectors/ad829e50-review04d-feedback1.png)

    **Image Description:** There is a vertical asymptote at $x=-1$ and $x=1$, as well as a horizontal asymptote at $y=0$. The function $f(x)$ starts in the third quadrant. It is a concave down curve that approaches the horizontal asymptote $y = 0$ as $x$ becomes more negative. The function decreases as it approaches the vertical asymptote $x=-1$ from the left. The function also increases as it approaches the vertical asymptote $x = -1$ from the right in the second quadrant. Then, the function passes through the origin and decreases as it approaches the vertical asymptote at $x = 1$ from the left. The function also increases as it approaches the vertical asymptote $x = 1$ from the right side. Lastly, the function approaches the horizontal asymptote $y = 0$ as $x$ becomes more positive.

    Since $f(x)=\dfrac{-(2 x)}{1-x^2}$ has an infinite discontinuity at $x=-1, f(x)$ is not differentiable at $x=-1$.

    ![The function from option B, described in detail below.](../../../assets/cemc/calculus-and-vectors/efe18f98-review04d-feedback2.png)

    **Image Description:** There is a vertical asymptote at $x=-2$ , as well as a horizontal asymptote at $y=0$. The function $f(x)$ approaches the horizontal asymptote $y = 0$ from below as $x$ becomes more negative. The function decreases as it approaches the vertical asymptote $x = -2$ from the left. The function then increases as it approaches the vertical asymptote $x = -2$ from the right side. It has an open circle at the point $(-1,1)$, then as $x$ becomes more positive the function approaches the horizontal asymptote $y = 0$ from above.

    Since $f(x)=\dfrac{x+1}{x^2+3 x+2}=\dfrac{x+1}{(x+1)(x+2)}$ has a removable discontinuity at $x=-1, f(x)$ is not differentiable at $x=-1$.

    ![The function from option C, described in detail below.](../../../assets/cemc/calculus-and-vectors/90a7d834-review04d-feedback3.png)

    **Image Description:** The function $f(x)$ enters the graph at the point $(-10,-2)$. It is a curve that is concave up until the inflection point $(-2,0)$. It then continues, concave down, and leaves the graph at the point $(6,2)$.

    If we graph the function $f(x)=\sqrt[3]{x+2}$, we see that $f(x)$ has a tangent line at every point, with a vertical tangent line only at $x=-2$. Therefore $f(x)$ is differentiable at $x=-1$.

    ![The function from option D, described in detail below.](../../../assets/cemc/calculus-and-vectors/7cda1772-review04d-feedback4.png)

    **Image Description:** The function $f(x)$ enters the graph at the point $(-2,8)$, then in a straight line, it goes to the corner point located between $x = -1$ and $x = 0$, and $y = 4$. Then, in a straight line, it goes to the first quadrant passing through the point $(0.5,7.5)$.

    The function $|x|$ is differentiable everywhere except at $x=0$. Since $f(x)=|3 x+2|+4$ is the graph of $|x|$ translated to the right by $-\dfrac{2}{3}$ units (and shifted up $4$ units), $f(x)$ is differentiable everywhere except at $x = -\dfrac{2}{3}$.

## Lesson Part 6

### Differentiability

Now let's try one last example. This one is a bit more challenging.

#### Challenge Question

If $f(a)=0$ and $f'(a)=6$, find ${\displaystyle \displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h)}{2h}$.

??? success "Solution"

    Well, since this module was all about the definition of the derivative, let's start there.

    From the definition of the derivative, we know that $f'(a)= {\displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h) - f(a)}{h}$.

    Now, when we look at this expression, we already know two values. So let's substitute these values into the expression.

    Since $f'(a)=6$ and $f(a)=0$, then

    $$
    \begin{align*} 6 &= {\displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h) - (0)}{h} \\ 6 &= {\displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h)}{h} \end{align*}
    $$

    Now, the right side of this equation resembles the expression that was given to us in the question. However, there is one part that's missing. We need the $\displaystyle\lim_{h \rightarrow 0} \dfrac{f(a + h)}{2h}$.

    So we multiply the right and left sides of the equation by $\dfrac{1}{2}$

    $$
    \dfrac{1}{2}\left(6\right)=\dfrac{1}{2}\left({\displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h)}{h}\right)
    $$

    Then use our properties of limits to simplify.

    $$
    \begin{align*} 3 &= {\displaystyle\lim_{h\rightarrow 0}} \ \left[\dfrac{1}{2}\left(\dfrac{f(a+h)}{h}\right)\right] \\ 3 &= {\displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h)}{2h} \end{align*}
    $$

    Therefore, ${\displaystyle\lim_{h\rightarrow 0}} \ \dfrac{f(a+h)}{2h}=3$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 05 |
| Lesson Part 4: Check Your Understanding B | Question 03—Version 2 |
| Lesson Part 5: Check Your Understanding C | Question 01—Version 4 |
| Lesson Part 5: Check Your Understanding D | Question 04 |

## Review

### Question 01—Version 1

The graph of $f(x)$ is given. State all values of $x$ at which $f(x)$ is not differentiable.

![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/acf60f39-review01a-question.png)

**Image Description:** The function $f(x)$ starts in the third quadrant. As the value of $x$ becomes more negative, the function approaches the horizontal asymptote $y = 0$, and as the value of $x$ approaches $x = -2$ from the left, then the function decreases as it approaches the vertical asymptote at $x = -2$. The function then continues in the second quadrant. As the value of $x$ approaches $-2$ from the right, the function increases as it approaches the vertical asymptote $x = -2$. As the value of $x$ gets larger, the function then decreases as it approaches the horizontal asymptote $y = 0$.

#### Answer—Version 1

$f(x)$ is not differentiable at $x=-2$.

#### Feedback—Version 1

Since $f(x)$ has an infinite discontinuity at $x=-2$, $f(x)$ is not differentiable at $x=-2$. The function $f(x)$ is differentiable at every other $x$-value on the graph.

### Question 01—Version 2

The graph of $f(x)$ is given. State all values of $x$ at which $f(x)$ is not differentiable.

![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/1806389b-review01b-question.png)

**Image Description:** The function $f(x)$ enters the graph at the point $(-4,9)$. Then goes to the point $(-2,5)$ in a straight line. Then it goes to the point $(1,11)$ in a straight line. Then it leaves the graph at the point $(3,11)$ in a straight line.

#### Answer—Version 2

$f(x)$ is not differentiable at $x=-2$ and $1$.

#### Feedback—Version 2

Since the graph of $f(x)$ has sharp corners at $x=-2$ and $1$, $f(x)$ is not differentiable at $x=-2$ and $1$. The function $f(x)$ is differentiable at every other $x$-value on the graph.

### Question 01—Version 3

The graph of $f(x)$ is given. State all values of $x$ at which $f(x)$ is not differentiable.

![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/12baaba4-review01c-question.png)

**Image Description:** The function $f(x)$ enters the graph at $(-3,7)$. It goes to the point $(-1,-1)$ with a slight curve that is concave up. Then the function moves to the open circle at $(1,-1)$ while passing through the origin, with a curve that is concave down. The function then continues from the closed circle at $(1,4)$ and goes to the point $(3,1)$ with a slight curve that is concave down. The function then leaves the graph at the point $(5,-4)$ with a slight curve that is concave down.

#### Answer—Version 3

$f(x)$ is not differentiable at $x=1$ and $x=3$.

#### Feedback—Version 3

Since the graph of $f(x)$ has a sharp corner at $x=-1$, $f(x)$ is not differentiable at $x=-1$. Since the graph of $f(x)$ has a jump discontinuity at $x=1$, $f(x)$ is not differentiable at $x=1$. The graph of $f(x)$ also has a sharp corner at $x=3$, so $f(x)$ is also not differentiable at $x=3$. The function $f(x)$ is differentiable at every other $x$-value on the graph.

### Question 01—Version 4

The graph of $f(x)$ is given. State all values of $x$ at which $f(x)$ is not differentiable.

![A function, described in detail below.](../../../assets/cemc/calculus-and-vectors/c8f15ecb-review01d-question.png)

**Image Description:** The function $f(x)$ enters the graph at the point $(-4,17)$. It then goes to the point $(-2,5)$ with a slight curve that is concave up. Then it goes to the point $(2,5)$ while passing through the point $(0,9)$ with a curve that is concave down. Then it leaves the graph at the point $(4,9)$ in a straight line.

#### Answer—Version 4

$f(x)$ is not differentiable at $x=-2$ and $x=2$.

#### Feedback—Version 4

Since the graph of $f(x)$ has a sharp corner at $x=-2$, $f(x)$ is not differentiable at $x=-2$. Since the graph of $f(x)$ also has a sharp corner at $x=2$, $f(x)$ is not differentiable at $x=2$. The function $f(x)$ is differentiable at every other $x$-value on the graph.

### Question 02

Given that $f^{\prime}(x)=\sqrt{x+4}$ for all $x$, evaluate

$$
\lim _{h \rightarrow 0} \dfrac{f(5+h)-f(5)}{h}
$$

??? success "Answer"

    $$
    \lim _{h \rightarrow 0} \dfrac{f(5+h)-f(5)}{h}=f^{\prime}(5)=\sqrt{5+4}=\sqrt{9}
    $$

    **Feedback**

    By the definition of the derivative we know that:

    $$
    f^{\prime}(x)=\lim _{h \rightarrow 0} \dfrac{f(x+h)-f(x)}{h}
    $$

    for all $x$. It follows that

    $$
    \lim _{h \rightarrow 0} \dfrac{f(5+h)-f(5)}{h}=f^{\prime}(5)
    $$

    Since $f^{\prime}(x)=\sqrt{x+4}$ for all $x$, we have:

    $$
    \lim _{h \rightarrow 0} \dfrac{f(5+h)-f(5)}{h}=f^{\prime}(5)=\sqrt{5+4}=\sqrt{9}
    $$

### Question 03—Version 1

Evaluate the limit of the given difference quotient.

$$
\lim _{h \rightarrow 0} \frac{\sqrt{4+h}-\sqrt{4}}{h}
$$

What value is the above limit calculating?

<!-- -->

a.  $f^{\prime}(4)$ for $f(x)=x^2$
b.  $f^{\prime}(16)$ for $f(x)=\sqrt{x}$
c.  $f^{\prime}(4)$ for $f(x)=\sqrt{x}$
d.  $f^{\prime}(0)$ for $f(x)=\sqrt{x}+\sqrt{4}$

#### Answer—Version 1

The answer is option c, $f^{\prime}(4)$ for $f(x)=\sqrt{x}$.

#### Feedback—Version 1

First, notice that if we substitute $h=0$ into the expression $\dfrac{\sqrt{4+h}-\sqrt{4}}{h}$ we get the indeterminate form $\dfrac{0}{0}$. However, we can evaluate the limit by rationalizing the numerator and simplifying the fraction as follows: The conjugate of the numerator is $\sqrt{4+h}+\sqrt{4}$. Multiplying the numerator and denominator by this conjugate and simplifying gives :

$$
\begin{align*}\dfrac{(\sqrt{4+h}-\sqrt{4})(\sqrt{4+h}+\sqrt{4})}{h(\sqrt{4+h}+\sqrt{4})} &=\dfrac{4+h-4}{h(\sqrt{4+h}+\sqrt{4})}\\ &=\dfrac{h}{h(\sqrt{4+h}+\sqrt{4})}\\ &=\dfrac{1}{\sqrt{4+h}+\sqrt{4}}\end{align*}
$$

and so

$$
\begin{align*} \lim _{h \rightarrow 0} \dfrac{\sqrt{4+h}-\sqrt{4}}{h}&=\lim _{h \rightarrow 0} \dfrac{1}{\sqrt{4+h}+\sqrt{4}}\\ &=\dfrac{1}{\sqrt{4}+\sqrt{4}}\\ &=\dfrac{1}{2 \sqrt{4}} \end{align*}
$$

By the definition of the derivative, $f^{\prime}(a)=\displaystyle\lim _{h \rightarrow 0} \dfrac{f(a+h)-f(a)}{h}$. If we let $f(x)=\sqrt{x}$, then $f(4+h)=\sqrt{4+h}$ and $f(4)=\sqrt{4}$ and so the limit is calulating the value of $f^{\prime}(4)$ for $f(x)=\sqrt{x}$.

### Question 03—Version 2

Evaluate the limit of the given difference quotient.

$$
\lim _{h \rightarrow 0} \dfrac{(5+h)^2-25}{h}
$$

What value is the above limit calculating?

<!-- -->

a.  $f^{\prime}(25)$ for $f(x)=x^2$
b.  $f^{\prime}(5)$ for $f(x)=x^2$
c.  $f^{\prime}(25)$ for $f(x)=\sqrt{x}$
d.  $f^{\prime}(0)$ for $f(x)=x^2+5$

#### Answer—Version 2

The answer is option b, $f^{\prime}(5)$ for $f(x)=x^2$.

#### Feedback—Version 2

First, notice that if we substitute $h=0$ into the expression $\dfrac{(5+h)^2-25}{h}$ we get the indeterminate form $\dfrac{0}{0}$. However, we can evaluate the limit by expanding the numerator and simplifying the fraction as follows: Since

$$
\begin{align*}(5+h)^2-25&=25+10 h+h^2-25\\&=10 h+h^2\\&=h(10+h)\end{align*}
$$

we have

$$
\begin{align*} \lim _{h \rightarrow 0} \dfrac{(5+h)^2-25}{h}&=\lim _{h \rightarrow 0} \dfrac{h(10+h)}{h}\\ &=\lim _{h \rightarrow 0}(10+h)\\ &=10 \end{align*}
$$

By definition of the derivative, $f^{\prime}(a)=\dfrac{f(a+h)-f(a)}{h}$. If we let $f(x)=x^2$ then $f(5+h)=(5+h)^2$ and $f(5)=5^2=25$ and so the limit is calculating the value of $f^{\prime}(5)$ for $f(x)=x^2$.

### Question 04

Consider the following four functions. Without actually finding a formula for the derivative, determine all functions that are NOT differentiable at $x=-1$. (Hint: Examine the continuity of the function or consider the graph.)

<!-- -->

a.  $f(x)=\dfrac{-(2 x)}{1-x^2}$
b.  $f(x)=\dfrac{x+1}{x^2+3 x+2}$
c.  $f(x)=\sqrt[3]{x+2}$
d.  $f(x)=|3 x+2|+4$

??? success "Answer"

    The answer is option d, $f(x)=|3 x+2|+4$, and b, $f(x)=\dfrac{x+1}{x^2+3 x+2}$.

    **Feedback**

    ![The function from option A, described in detail below.](../../../assets/cemc/calculus-and-vectors/ad829e50-review04d-feedback1.png)

    **Image Description:** There is a vertical asymptote at $x=-1$ and $x=1$, as well as a horizontal asymptote at $y=0$. The function $f(x)$ starts in the third quadrant. It is a concave down curve that approaches the horizontal asymptote $y = 0$ as $x$ becomes more negative. The function decreases as it approaches the vertical asymptote $x=-1$ from the left. The function also increases as it approaches the vertical asymptote $x = -1$ from the right in the second quadrant. Then, the function passes through the origin and decreases as it approaches the vertical asymptote at $x = 1$ from the left. The function also increases as it approaches the vertical asymptote $x = 1$ from the right side. Lastly, the function approaches the horizontal asymptote $y = 0$ as $x$ becomes more positive.

    Since $f(x)=\dfrac{-(2 x)}{1-x^2}$ has an infinite discontinuity at $x=-1, f(x)$ is not differentiable at $x=-1$.

    ![The function from option B, described in detail below.](../../../assets/cemc/calculus-and-vectors/efe18f98-review04d-feedback2.png)

    **Image Description:** There is a vertical asymptote at $x=-2$ , as well as a horizontal asymptote at $y=0$. The function $f(x)$ approaches the horizontal asymptote $y = 0$ from below as $x$ becomes more negative. The function decreases as it approaches the vertical asymptote $x = -2$ from the left. The function then increases as it approaches the vertical asymptote $x = -2$ from the right side. It has an open circle at the point $(-1,1)$, then as $x$ becomes more positive the function approaches the horizontal asymptote $y = 0$ from above.

    Since $f(x)=\dfrac{x+1}{x^2+3 x+2}=\dfrac{x+1}{(x+1)(x+2)}$ has a removable discontinuity at $x=-1, f(x)$ is not differentiable at $x=-1$.

    ![The function from option C, described in detail below.](../../../assets/cemc/calculus-and-vectors/90a7d834-review04d-feedback3.png)

    **Image Description:** The function $f(x)$ enters the graph at the point $(-10,-2)$. It is a curve that is concave up until the inflection point $(-2,0)$. It then continues, concave down, and leaves the graph at the point $(6,2)$.

    If we graph the function $f(x)=\sqrt[3]{x+2}$, we see that $f(x)$ has a tangent line at every point, with a vertical tangent line only at $x=-2$. Therefore $f(x)$ is differentiable at $x=-1$.

    ![The function from option D, described in detail below.](../../../assets/cemc/calculus-and-vectors/7cda1772-review04d-feedback4.png)

    **Image Description:** The function $f(x)$ enters the graph at the point $(-2,8)$, then in a straight line, it goes to the corner point located between $x = -1$ and $x = 0$, and $y = 4$. Then, in a straight line, it goes to the first quadrant passing through the point $(0.5,7.5)$.

    The function $|x|$ is differentiable everywhere except at $x=0$. Since $f(x)=|3 x+2|+4$ is the graph of $|x|$ translated to the right by $-\dfrac{2}{3}$ units (and shifted up $4$ units), $f(x)$ is differentiable everywhere except at $x = -\dfrac{2}{3}$.

### Question 05

Use the definition of the derivative to find $f^{\prime}(x)$ when $f(x)=-3 x-2$.

??? success "Answer"

    $f^{\prime}(x) = -3$.

    **Feedback**

    By the definition of the derivative we have

    $$
    f^{\prime}(x)=\lim _{h \rightarrow 0} \frac{f(x+h)-f(x)}{h}
    $$

    Since $f(x)=-3 x-2$ we have $f(x+h)=-3 x-3 h-2$ and so

    $$
    \begin{aligned} f^{\prime}(x)&=\lim _{h \rightarrow 0} \frac{((-(3(x+h)))-2)-((-(3 x))-2)}{h} \\ &=\lim _{h \rightarrow 0} \frac{(-3 x-3 h-2)-(-3 x-2)}{h} \\ &=\lim _{h \rightarrow 0} \frac{-(3 h)}{h} \\ &=\lim _{h \rightarrow 0}(-3) \\ &=-3 \end{aligned}
    $$

## Exercises

1.  State the domains of $f(x)$ and $f'(x)$ for each function $f(x)$ whose graph is given below.

    <!-- -->

    a.  ![Jump discontinuity at x=0, as x goes to plus or minus infinity, f goes to -infinity, cusp at x=3](../../../assets/cemc/calculus-and-vectors/66e764b9-exercise1a.png)
    b.  ![Graph of y=1/(x + 1)](../../../assets/cemc/calculus-and-vectors/008da2f9-exercise1b.png)
    c.  ![Graph of an exponential function](../../../assets/cemc/calculus-and-vectors/7bd1596e-exercise1c.png)
    d.  ![Graph of y=abs(x) for x=2; vertical asymptote at x=2, f goes to infinity as x goes to infinity](../../../assets/cemc/calculus-and-vectors/d27bcae6-exercise1d.png)

2.  Given that $f'(x) = 2x$ for all real numbers $x$, evaluate $\displaystyle \lim_{h \rightarrow 0}\dfrac{f(2+h) - f(2)}{h}$.

3.  Find the value of $f'(a)$ for the given function $f(x)$ and the specified value of $a$.

    <!-- -->

    a.  $f(x) = x+1, a=0$
    b.  $f(x) = x^{2} - 2, a=1$
    c.  $f(x) = \dfrac{5}{x}, a=-1$

4.  Using the definition of the derivative, find $f'(x)$ for each function $f(x)$. State the domain of the functions $f(x)$ and $f'(x)$.

    <!-- -->

    a.  $f(x) = 2-3x$
    b.  $f(x) = \dfrac{1}{2}x^{2} +1$
    c.  $f(x) = \sqrt{4-x}$

5.  Using the definition of the derivative, find the slope of the tangent to the given curve at the given point.

    <!-- -->

    a.  $y = 2$, $(1,2)$
    b.  $y = x^{2}$, $(-2, 4)$
    c.  $y = \dfrac{1}{x+3}$, $\left (0,\frac{1}{3}\right )$

6.  Let $f(x) = x^{3}+3x +1$.

    <!-- -->

    a.  Find a simplified expression for $f(x+h)$ and $f(x+h) - f(x)$.
    b.  Find $f'(x)$.
    c.  Calculate $f'(-1)$ and $f'(1)$. What do these values tell you about the tangent lines at the points with $x$ values $1$ and $-1$?

7.  Find the value of $\dfrac{dy}{dx}$ at $x=a$ for the given curve $y=f(x)$ and the specified value of $a$.

    <!-- -->

    a.  $y = \dfrac{1}{x^{2} -1}, a = -2$
    b.  $y = \dfrac{1}{\sqrt{x+6}}, a=3$
    c.  $y = x + \dfrac{1}{x}, a=-1$

8.  The derivative of the function $f(x) = \sqrt{x}$ is $f'(x) = \dfrac{1}{2\sqrt{x}}$ for all $x \gt 0$. If $\displaystyle \lim_{h \rightarrow 0} \dfrac{\sqrt{9+h}- 3}{h} = \frac{1}{k}$, then what is the value of $k$?

9.  A marble moves along a straight path and its position at time $t$, in seconds, is given by $s(t) = 5t - 2t^{2}$, measured in metres. Find the velocity of the particle when $t=0$, $t=1$, and $t=2$.

10. At what point on the graph $y = x^{2}-2x+1$ is the slope of the tangent equal to $-3$? Explain, using a graph, why there can be at most one point with this property.

11. Draw a possible graph of a function $f(x)$ with the given description.

    <!-- -->

    a.  $f$ is continuous on all of $\mathbb{R}$, but $f$ is not differentiable at $x=1$.
    b.  $f$ is continuous at all $x$ except for $x=2$ and the tangent line to $f$ at the point $(0,2)$ is a vertical line.

12. Let $f(x) = \sqrt{3x^{2} +1}$. Find $f'(x)$ and state the domain of $f$ and $f'$.

??? success "Answers"

    1.  <!-- -->

        a.  $D_{f(x)} = \mathbb{R}$, $D_{f'(x)} = \{x \mid x \neq 0, x \neq 3, x \in \mathbb{R}\}$
        b.  $D_{f(x)} = \{x \mid x \neq -1, x \in \mathbb{R}\}$, $D_{f'(x)} = \{x \mid x \neq -1, x \in \mathbb{R}\}$
        c.  $D_{f(x)} = \mathbb{R}$, $D_{f'(x)} = \mathbb{R}$
        d.  $D_{f(x)} = \mathbb{R}$, $D_{f'(x)} =\{x \mid x \neq 0, x \neq 2, x \in \mathbb{R}\}$

    2.  $4$

    3.  <!-- -->

        a.  $1$
        b.  $2$
        c.  $-5$

    4.  <!-- -->

        a.  $f'(x) = -3$ for all $x$. Domain of $f(x)$ and $f'(x)$ is $\mathbb{R}$.
        b.  $f'(x) = x$ for all $x$. Domain of $f(x)$ and $f'(x)$ is $\mathbb{R}$.
        c.  $f'(x) =- \dfrac{1}{2 \sqrt{4-x}}$ for all $x$. Domain of $f(x)$ is $\{ x \mid x \leq 4, x \in \mathbb{R} \}$; domain of $f'(x)$ is $\{ x \mid x \lt 4, x \in \mathbb{R} \}$.

    5.  <!-- -->

        a.  $0$
        b.  $-4$
        c.  $-\dfrac{1}{9}$

    6.  <!-- -->

        a.  $f(x+h) = x^{3} + 3x^{2}h + 3xh^{2} + h^{3} + 3x + 3h +1$\
            $f(x+h) - f(x) = 3x^{2}h + 3xh^{2} + h^{3} + 3h$
        b.  $f'(x) = 3x^{2} + 3$
        c.  $f'(1) = 6, f'(-1) = 6$; tangent lines at $x=1$ and $x=-1$ have the same slope (parallel)

    7.  <!-- -->

        a.  $\frac{4}{9}$
        b.  $-\frac{1}{54}$
        c.  $0$

    8.  $k = 6$

    9.  $5$ m/s; $1$ m/s; $-3$ m/s

    10. $\left(-\frac{1}{2}, \frac{9}{4}\right)$\
        ![Graph of curve described in solution](../../../assets/cemc/calculus-and-vectors/d109fbbc-answer-solution10.png)\
        Slope of tangent line is always decreasing for $x \lt 1$, always increasing for $x \gt 1$; therefore it can only obtain a value of $-3$ once.

    11. Answers may vary. Two possible graphs are shown.\
        ![Graph of y=abs(x - 1)^(1/3); cusp at x=1](../../../assets/cemc/calculus-and-vectors/7e58f22b-answer11-1.png)![Graph of f(x)=-2x^(1/3) + 2; hole at (2, -2^(4/3) + 2), f(2) = 2](../../../assets/cemc/calculus-and-vectors/dd224d04-answer11-2.png)

    12. $f'(x) = \dfrac{ 3x }{ \sqrt{3x^2 + 1} }$; domain of $f(x)$ and $f'(x)$ are both $\mathbb{R}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  By the definition of the derivative,

        $$
        f'(x) = \lim_{h \rightarrow 0} = \frac{f(x+h) - f(x)}{h},
        $$

        provided that the limit exists. Since it is given that $f'(x) = 2x$ for all $x$, the limit exists and

        $$
        f'(x) = \lim_{h \rightarrow 0} = \frac{f(x+h) - f(x)}{h} = 2x.
        $$

        For $x=2$, this equation becomes

        $$
        f'(2) = \lim_{h \rightarrow 0} = \frac{f(2+h) - f(2)}{h} = 2(2)=4
        $$

        and so the limit is $4$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Using the definition of the derivative

            $$
            \begin{align*} f'(x) &= \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h} \\ &= \lim_{h \rightarrow 0} \frac{\left[2 - 3(x+h)\right] - \left[2-3x\right]}{h}\\ &= \lim_{h \rightarrow 0} \frac{2 - 3x - 3h - 2 + 3x}{h}\\ &= \lim_{h \rightarrow 0}\frac{-3h}{h} \\ &= \lim_{h \rightarrow 0}-3\\ &= -3 \end{align*}
            $$

            Therefore, $f'(x) = -3$ for all $x$. Since they are both polynomials, the domain of $f(x)$ and $f'(x)$ is $\mathbb{R}$.

        b.  Using the definition of the derivative

            $$
            \begin{align*} f'(x) &= \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h} \\ &= \lim_{h \rightarrow 0} \frac{\left[\frac{1}{2}(x+h)^{2}+1\right] - \left[\frac{1}{2}x^{2}+1\right]}{h}\\ &= \lim_{h \rightarrow 0} \frac{\left[\frac{1}{2}(x^{2} + 2xh + h^{2})+ 1\right] - \left[\frac{1}{2}x^{2}+1\right]}{h}\\ &= \lim_{h \rightarrow 0} \frac{\frac{1}{2}x^{2} + xh + \frac{1}{2}h^{2} + 1 - \frac{1}{2}x^{2} -1}{h}\\ &= \lim_{h \rightarrow 0}\frac{xh + \frac{1}{2}h^{2}}{h} \\ &= \lim_{h \rightarrow 0} \left(x + \frac{1}{2}h\right) \\ &= x + 0 \\ &= x \end{align*}
            $$

            Therefore, $f'(x) =x$ for all $x$. Since they are both polynomials, the domain of $f(x)$ and $f'(x)$ is $\mathbb{R}$.

        c.  Using the definition of the derivative

            $$
            \begin{align*} f'(x) &= \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h} \\ &= \lim_{h \rightarrow 0} \frac{\sqrt{4-(x+h)} - \sqrt{4-x}}{h}\\ &= \lim_{h \rightarrow 0} \left (\frac{\sqrt{4-x-h)} - \sqrt{4-x}}{h} \right )\left(\frac{\sqrt{4-x-h} + \sqrt{4-x}}{\sqrt{4-x-h} + \sqrt{4-x}}\right)\\ &= \lim_{h \rightarrow 0} \frac{(4-x-h) - (4-x)}{h \left(\sqrt{4-x-h} + \sqrt{4-x}\right)}\\ &= \lim_{h \rightarrow 0} \frac{-h}{h \left(\sqrt{4-x-h} + \sqrt{4-x}\right)}\\ &= \lim_{h \rightarrow 0} \frac{-1}{\sqrt{4-x-h} + \sqrt{4-x}}\\ &= \frac{-1}{\sqrt{4-x-0} + \sqrt{4-x}}\\ &= \frac{-1}{2 \sqrt{4-x}} \end{align*}
            $$

            Therefore, $f'(x) =- \dfrac{1}{2 \sqrt{4-x}}$.

            The domain of $f(x)$ is all $x$ such that $4 - x \geq 0$, or $\{ x \mid x \leq 4, x \in \mathbb{R} \}$.

            The domain of $f'(x)$ is all $x$ such that its denominator is non-zero and $f(x)$ is defined. This is whenever $x \neq 4$ and $4 \geq x$, so the domain of $f'(x)$ is $\{ x \mid x \lt 4, x \in \mathbb{R} \}$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} f(x+h) &= (x+h)^{3} + 3(x+h) + 1\\ &= (x+h)(x^{2} + 2xh + h^{2}) + 3x + 3h +1\\ &= x^{3} + 3x^{2}h + 3xh^{2} + h^{3} + 3x + 3h +1\\\\ f(x+h) - f(x) &= (x^{3} + 3x^{2}h + 3xh^{2} + h^{3} + 3x + 3h +1) - (x^{3} + 3x + 1)\\ &= 3x^{2}h + 3xh^{2} + h^{3} + 3h \\ \end{align*}
            $$

        b.  Using the definition of the derivative,

            $$
            \begin{align*} f'(x) &= \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h} \\ &= \lim_{h \rightarrow 0} \frac{3x^{2}h + 3xh^{2} + h^{3} + 3h}{h} \quad\text{ from part a)} \\ &= \lim_{h \rightarrow 0} \left(3x^{2} + 3xh + h^{2} + 3\right)\\ &= 3x^{2} + 0 + 0 + 3 \\ &= 3x^{2} + 3 \end{align*}
            $$

            Therefore, $f'(x) = 3x^{2} + 3$ for all $x$

        c.  Using the formula from part b),

            $$
            f'(1) = 3(1)^{2} + 3 = 6, \text{ and }f'(-1) = 3(-1)^{2} + 3 = 6.
            $$

            Therefore, the tangent lines at $x=1$ and $x=-1$ have the same slope (in other words, they are parallel).

    7.  There is no solution provided for this question.

    8.  Using the definition of the derivative,

        $$
        f'(x) = \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h} =\lim_{h \rightarrow 0} \frac{\sqrt{x+h} - \sqrt{x}}{h}
        $$

        and so

        $$
        f'(9) = \lim_{h \rightarrow 0} \frac{\sqrt{9+h} - \sqrt{9}}{h} = \lim_{h \rightarrow 0}\frac{\sqrt{9+h} - 3}{h}.
        $$

        Since

        $$
        f'(9) = \lim_{h \rightarrow 0}\frac{\sqrt{9+h} - 3}{h} = \frac{1}{k}
        $$

        and

        $$
        f'(9) = \frac{1}{2\sqrt{9}} = \frac{1}{6}
        $$

        it follows that $k=6$.

    9.  There is no solution provided for this question.

    10. First, find a formula for the derivative, $\dfrac{dy}{dx}$. Using the definition of the derivative,

        $$
        \frac{dy}{dx} = \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h}.
        $$

        Since

        $$
        \begin{align*} f(x+h) &= (x+h)^{2} -2(x+h) + 1 \\&= x^{2} + 2xh +h^{2} - 2x - 2h +1 \end{align*}
        $$

        and

        $$
        \begin{align*} f(x+h)-f(x) &= (x^{2} + 2xh +h^{2} - 2x - 2h +1) - (x^{2} - 2x + 1) \\&= 2xh + h^{2} - 2h \end{align*}
        $$

        then

        $$
        \begin{align*} f'(x) &= \lim_{h \rightarrow 0} \frac{f(x+h) - f(x)}{h}\\ &= \lim_{h \rightarrow 0} \frac{2xh + h^{2} - 2h}{h} \\ &= \lim_{h \rightarrow 0} ~ (2x + h - 2) \\ &= 2x-2 \end{align*}
        $$

        We have $f'(x) = 2x-2 = -3$ if and only if $x = -\frac{1}{2}$. The corresponding $y$ value is $y = \left(-\frac{1}{2}\right)^{2} - 2\left(-\frac{1}{2}\right) + 1 = \frac{1}{4} + 1 + 1 = \frac{9}{4}$. Therefore, the point on the curve $y = x^{2} - 2x + 1$ at which the tangent line has slope $-3$ is the point $\left(-\frac{1}{2}, \frac{9}{4}\right)$.

        The curve $y = x^{2} - 2x + 1 = (x-1)^{2}$ is a parabola opening upward, with vertex $(1,0)$.\
        ![Graph of curve described in solution](../../../assets/cemc/calculus-and-vectors/d109fbbc-answer-solution10.png)

        From the graph, only the tangent lines at points with $x \lt 1$ have a negative slope. Moreover, the slope is $0$ at $x=1$ and steadily decreases (becomes a larger negative value) as $x$ approaches infinity. Therefore, the slope of exactly one tangent line can be equal to $-3$.

    11. There is no solution provided for this question.

    12. $\begin{aligned} f'(x) &= \lim_{h \to 0} ~ \dfrac{f(x + h) - f(x)}{h} \\ &= \lim_{h \to 0} ~ \dfrac{\sqrt{3(x + h)^2 + 1} - \sqrt{3x^2 + 1}}{h} \\ &= \lim_{h \to 0} ~ \left (\dfrac{\sqrt{3(x + h)^2 + 1} - \sqrt{3x^2 + 1}}{h} \right ) \left( \dfrac{\sqrt{3(x + h)^2 + 1} + \sqrt{3x^2 + 1}}{\sqrt{3(x + h)^2 + 1} + \sqrt{3x^2 + 1}} \right) \\ &= \lim_{h \to 0} ~ \dfrac{ 3(x + h)^2 + 1 - (3x^2 + 1) }{ h\sqrt{3(x + h)^2 + 1} + \sqrt{3x^2 + 1} } \\ &= \lim_{h \to 0} ~ \dfrac{ 3x^2 + 6xh + 3h^2 + 1 - 3x^2 - 1 }{ h \left( \sqrt{3(x + h)^2 + 1} + \sqrt{3x^2 + 1} \right) } \\ &= \lim_{h \to 0} ~ \dfrac{ h(6x + 3h) }{ h \left( \sqrt{3(x + h)^2 + 1} + \sqrt{3x^2 + 1} \right) } \\ &= \lim_{h \to 0} ~ \dfrac{ 6x + 3h }{ \sqrt{3(x + h)^2 + 1} + \sqrt{3x^2 + 1} } \\ &= \dfrac{ 6x }{ 2\sqrt{3x^2 + 1} } \\ &= \dfrac{ 3x }{ \sqrt{3x^2 + 1} } \end{aligned}$\
        The domain of $f(x)$ and $f'(x)$ are both $\mathbb{R}$.
