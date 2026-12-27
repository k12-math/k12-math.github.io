---
title: "Differentiation Rules"
source: "https://courseware.cemc.uwaterloo.ca/11/20/assignments/47"
course: "Calculus and Vectors"
---

# Differentiation Rules

## Lesson Part 1

In our explorations of using first principles to find the derivative, you may have noticed some patterns. For instance, when we differentiated quadratic functions, the derivative was always linear.

### In This Module

<!-- -->

-   We will uncover patterns of differentiation, by differentiating general statements, to uncover a rule for finding the derivative without needing first principles.

### Constant Function Rule

Suppose $f(x) = c$, where $c$ is any constant and $c \in \mathbb{R}$.

Let's examine the graph of $f(x)=4$ to make predictions about the derivative.

![A sketch of the horizontal line, f of x equals 4.](../../../assets/cemc/calculus-and-vectors/fca26653-constant-function-rule.png)

If we were to draw a tangent to this function at the point $A~(3,4)$, the tangent line would be horizontal and have a slope of $0$.

This would be true of a tangent to any other point on $f(x)$. This would also be true for any other constant function.

So, by this investigation, we may predict that the derivative of any constant function will be $0$.

To prove that this statement is correct, we will use first principles.

Using first principles, find a general equation for differentiating constant functions.

$$
\begin{align*} f'(x) &=\displaystyle \lim_{h \rightarrow 0} \dfrac{f(x+h) - f(x)}{h} \\ &=\displaystyle \lim_{h \rightarrow 0} \dfrac{c - c}{h} & \text{since} \ f(x) = c \ \text{and} \ f(x + h) = c \\ &= 0 \end{align*}
$$

So the value of the slope of the tangent in this case is $0$.

Therefore, when $f(x)=c$, where $c$ is any constant and $c \in \mathbb{R}$, $f'(x) = 0$.

The Constant Function Rule

If $f(x) = c$, for some constant $c \in \mathbb{R}$, then

$$
f'(x) = 0
$$

In Leibniz notation, for some constant $c \in \mathbb{R}$,

$$
\dfrac{d}{dx}\Big(c\Big)=0
$$

#### Example 1

Differentiate $f(x) = 3\pi^2$.

??? success "Solution"

    Now $\pi$ is a value. If we square that value and then multiply it by $3$, we have a constant.

    It follows that $f(x)= 3\pi^2$ is a constant function. So when we differentiate, this function is going to equal $0$.

    Therefore, $f'(x)=0$.

#### Check Your Understanding A

##### Question

How many of the following functions have a derivative of zero?

<!-- -->

a.  $y=2 x$
b.  $y=59 \pi$
c.  $y=6$
d.  $y=x-5$
e.  $y=x^{\frac{2}{5}}$
f.  $y=7 x$
g.  $y=5 x-7$
h.  $y=4-x$
i.  $y=\dfrac{1}{16}$

??? success "Answer"

    Three functions have a derivative of zero. Functions b, c, and i have a derivative of zero.

    **Feedback**

    The constant function rule states that the derivative of any constant function is zero. Therefore, functions b, c, and i have a derivative of zero. All other functions in the list have non-zero derivatives that can be found using the power rule, the constant multiple rule and the sum and difference rules.

### Power Rule

Suppose $f(x) = x^r$ where $r$ is any number in $\mathbb{R}$.

Let's examine the graph of $f(x)=x^3$ to make predictions about the derivative.

![](../../../assets/cemc/calculus-and-vectors/d699e504-power-rule.gif)

As we drag the point of tangency, $A(x, f(x))$, from the left side of the graph along the curve towards the right, we notice that the slope of the tangent changes.

The points of the slope function are shown in red, $f'(x) = 3x^2$.

What do you see? Do you notice a pattern in these values? Try this again for other cubic functions. How are the results the same? How are they different?

## Investigation

See the investigation in the side navigation.

## Lesson Part 2

### Power Rule

You may have noticed that, when differentiating a polynomial function, the degree of the derivative was one less than the degree of the original polynomial. (One exception to this would be when taking the derivative of a constant polynomial.)

Let's use the first principles definition of the derivative to find a general equation for differentiating functions of the form $x^n$, $n\in \mathbb{N}$.

$$
\begin{align*} f'(x) &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(x+h) - f(x)}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{(x+h)^n-x^n}{h} \end{align*}
$$

Now when we look at the numerator of this formula, we notice that there is a very large binomial that we're going to need to expand. In order to expand this binomial, we're going to need the following formula.

$$
a^k-b^k=(a-b)(a^{k-1}+a^{k-2}b+a^{k-3}b^2+\cdots+a^2b^{k-3}+ab^{k-2}+b^{k-1})
$$

Therefore, we know that

$(x + h)^n - x^n$

$$
\begin{align*} &= \left[(x + h) - x\right] \left[(x+h)^{n-1} + (x+h)^{n-2}(x) + \cdots + (x+h)(x^{n-2}) + x^{n-1}\right] \\ &= h\underbrace{\left[(x+h)^{n-1} + x(x+h)^{n-2} + \cdots + x^{n-2}(x+h) + x^{n-1}\right]}_{(n \text{ terms})} \end{align*}
$$

We will now use this binomial expansion within our formula for first principles.

$$
\begin{align*} f'(x) &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(x+h) - f(x)}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{(x+h)^n-x^n}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{h\left[(x+h)^{n-1} + x(x+h)^{n-2} + \cdots + x^{n-2}(x+h) + x^{n-1}\right]}{h} \end{align*}
$$

Notice the factor of $h$ in the numerator and denominator. We will divide this factor and simplify.

$$
f'(x)= \displaystyle \lim_{h \rightarrow 0} \left[(x+h)^{n-1} + x(x+h)^{n-2} + \cdots + x^{n-2}(x+h) + x^{n-1}\right]
$$

Once we have simplified, we can now evaluate the limit by substituting $0$ in for $h$, and simplify until we have a sum of terms.

$$
\begin{align*} f'(x) &= (x+0)^{n-1} + x(x+0)^{n-2} + \cdots + x^{n-2}(x+0) + x^{n-1} \\ &= x^{n-1} + x(x)^{n-2} + \cdots + x^{n-2}(x) + x^{n-1} \\ &= \underbrace{\left(x^{n-1} + x^{n-1} + \cdots + x^{n-1} + x^{n-1}\right)}_{n \text{ terms}} \\ &= nx^{n-1} \end{align*}
$$

While this is only the proof for $f(x)=x^n$ where $n \in \mathbb{N}$, this rule is also true for $f(x)=x^r$ where $r \in \mathbb{R}$. The reason this proof is only true for natural numbers is because of our use of the binomial expansion.

Unfortunately, we will need to explore more mathematical concepts before examining this proof with real values.

The Power Rule

If $f(x) = x^r$, for $r \in \mathbb{R}$, then

$$
f'(x) = rx^{r-1}
$$

In Leibniz notation,

$$
\dfrac{d}{dx}\Big(x^r\Big)=rx^{r-1}
$$

#### Example 1

Differentiate $f(x) = \dfrac{1}{x^4}$.

??? success "Solution"

    When you look $f(x)$, you may be wondering how this connects with the Power Rule. But remember that $f(x) = \dfrac{1}{x^4}$ can be written as a power of $x$ with a negative exponent, i.e., $f(x) = x^{-4}$. Once in this form, we can apply the Power Rule.

    Here, $r=-4$ and $f'(x) = rx^{r-1}$, so

    $$
    \begin{align*} f'(x) &= (-4)x^{(-4-1)} \\ &= -4x^{-5} \\ &= -\dfrac{4}{x^{5}} \end{align*}
    $$

    Therefore, $f'(x) = -\dfrac{4}{x^{5}}$ is the derivative of our function.

    Try Example 2 on your own, and then follow through this solution.

#### Example 2

Differentiate $f(x) = \sqrt{x^5}$.

??? success "Solution"

    To differentiate this function, we need to recall how we can write a square root using exponents. Square root is the same as applying the exponent $\frac{1}{2}$.

    We can write $f(x) = \sqrt{x^5}$ as a power of $x$ with a rational exponent.

    Here, $f(x) = \sqrt{x^5} = \left(x^{5}\right)^{\frac{1}{2}} =x^{\frac{5}{2}}$

    So $r =\dfrac{5}{2}$ and

    $$
    \begin{align*} f'(x) &= \left(\dfrac{5}{2}\right)x^{\frac{5}{2}-1} \\ &= \dfrac{5}{2} x^{\frac{3}{2}} \\ &=\dfrac{5\sqrt{x^3}}{2} \end{align*}
    $$

## Lesson Part 3

What happens if we take a function and we multiply that function by a constant? How will the derivative change?

### Functions Multiplied by a Constant

Suppose $f(x) = cg(x)$, where $c$ is any constant in $\mathbb{R}$ and $g(x)$ is any function.

Let's examine the graphs of $f(x)=x^3$, $f(x)=2x^3$, and $f(x)=\dfrac{1}{2}x^3$ and their graphs of slopes of tangents to each curve to make predictions about how the derivative is modified by a multiplied constant.

![A graph of the curve f of x equals x cubed and its derivative 3 x squared.](../../../assets/cemc/calculus-and-vectors/4672022d-multiplied-constant.png)

![A graph of the function f of x equals 2 x cubed and its derivative 6 x squared.](../../../assets/cemc/calculus-and-vectors/b506cd7b-multiplied-constant2.png)

![A graph of the function f of x equals one half x cubed and its derivative 3 over 2 times x squared.](../../../assets/cemc/calculus-and-vectors/cde59e9d-multiplied-constanthalf.png)

As we look at these three graphs, it appears that for $g(x)=2f(x)$, we have $g'(x)=2f'(x)$; similarly, for $h(x)=\dfrac{1}{2}f(x)$, we have $h'(x)=\dfrac{1}{2}f'(x)$.

That is for $y=af(x)$, the factor $a$ which stretches $f(x)$ vertically is the same factor which stretches $f'(x)$ vertically.

Let's use the first principles definition of the derivative to find a general equation for differentiating functions with constant multiples.

When $f(x) = cg(x)$, where $c \in \mathbb{R}$ is a constant,

$$
\begin{align*} f'(x) &= \displaystyle \lim_{h \rightarrow 0} \dfrac{f(x+h) - f(x)}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{c g(x+h) - c g(x)}{h} \end{align*}
$$

When we look at the numerator, we notice that there is a common factor of $c$ in both terms. Let's remove this common factor.

$$
f'(x) = \displaystyle \lim_{h \rightarrow 0} \left(c \left[\dfrac{g(x+h) - g(x)}{h}\right] \right)
$$

Once we've removed this common factor of $c$ from both terms, we can apply limit property four from our discussion on the properties of limits to remove this common factor from inside the limit.

Once the common factor of $c$ has been removed from inside the limit, we see the formula for $g'(x)$ inside the brackets.

$$
\begin{align*} f'(x) &= c \underbrace{ \left(\displaystyle \lim_{h \rightarrow 0} \dfrac{g(x+h) - g(x)}{h}\right) }_{g'(x)} \\ &= cg'(x) \end{align*}
$$

So the derivative of $f(x)$ is $cg'(x)$.

The Constant Multiple Rule

If $f(x) = c g(x)$, for some differentiable function, $g(x)$, and $c \in \mathbb{R}$, then

$$
f'(x) = cg'(x)
$$

In Leibniz notation, for some constant $c \in \mathbb{R}$,

$$
\dfrac{d}{dx}\Big(cy\Big)=c\dfrac{dy}{dx}
$$

Consider the following example. Try a solution on your own using the constant multiple rule, and possibly also another rule that we've explored in this module. Then follow through the solution.

#### Example 3

Differentiate $f(x) = \dfrac{5}{x^2}$.

??? success "Solution"

    We can write $f(x)= \dfrac{5}{x^2}$ as $f(x)=5x^{-2}$.

    So by using the constant multiple rule, let $g(x)=x^{-2}$, then $f(x)=5g(x)$.

    To differentiate, we know that $f(x)=5x^{-2}$ differentiates to $f'(x)=5g'(x)$, so

    $$
    \begin{align*} f'(x) &= 5\left[(-2)x^{(-2-1)}\right] \\ &= 5\left(-2x^{-3}\right) \\ &= -\dfrac{10}{x^{3}} \end{align*}
    $$

#### Check Your Understanding B

##### Question

Determine $\dfrac{d y}{d x}$ for the following functions.

<!-- -->

a.  $y=-7$
b.  $y=-3 x+5$
c.  $y=-\dfrac{5}{4} x^3$
d.  $y=-2 \sqrt[6]{x}$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{d}{d x}(-7)=0$
    b.  $\dfrac{d}{d x}(-3 x+5)=-3$
    c.  $\dfrac{d}{d x}\left(-\dfrac{5}{4} x^3\right)=\left(-\dfrac{15}{4}\right) x^2$
    d.  $\dfrac{d}{d x}(-2 \sqrt[6]{x})=\left(-\dfrac{1}{3}\right) x^{-\frac{5}{6}}$

    **Feedback**

    Recall the power rule: $\dfrac{d}{d x}\left(x^r\right)=r x^{r-1}$ for any $r \in \mathbb{R}$.

    By the constant multiple rule we have $\dfrac{d}{d x}\left(c x^r\right)=c \dfrac{d}{d x}\left(x^r\right)=c\left(r x^{r-1}\right)$ for any constant $c$.

    Therefore, we have the following derivatives:

    <!-- -->

    a.  $\dfrac{d}{d x}(-7)=0$
    b.  $\dfrac{d}{d x}(-3 x+5)=-3 \dfrac{d}{d x}(x)+\dfrac{d}{d x}(5)=-3(1)+0=-3$
    c.  $\dfrac{d}{d x}\left(-\dfrac{5}{4} x^3\right)=-\dfrac{5}{4} \dfrac{d}{d x}\left(x^3\right)=-\dfrac{5}{4} \cdot 3\left(x^{3-1}\right)=\left(-\dfrac{15}{4}\right) x^2$
    d.  $\dfrac{d}{d x}(-2 \sqrt[6]{x})=\dfrac{d}{d x}\left(-2 x^{\frac{1}{6}}\right)=-2 \dfrac{d}{d x}\left(x^{\frac{1}{6}}\right)=-2 \dfrac{1}{6} x^{\frac{1}{6}-1}=\left(-\dfrac{1}{3}\right) x^{-\frac{5}{6}}$

## Lesson Part 4

### Sums and Differences of Functions

How do we differentiate the sum of two functions?

If $f(x) = p(x)+q(x)$, how do we differentiate $f(x)$?

Let's use the first principles definition of the derivative and limit properties to find a general equation for differentiating the sum of functions.

$$
f'(x) = \displaystyle \lim_{h \rightarrow 0} \dfrac{f(x+h) - f(x)}{h}
$$

$f(x) = p(x) + q(x)$\
$f(x + h) = p(x + h) + q(x + h)$

Let's substitute these functions into our formula for first principles.

$$
\begin{align*} f'(x) &= \displaystyle \lim_{h \rightarrow 0} \dfrac{(p(x+h) + q(x+h)) - (p(x) + q(x))}{h} \\ &= \displaystyle \lim_{h \rightarrow 0} \dfrac{p(x+h) + q(x+h) - p(x) - q(x)}{h} \end{align*}
$$

We're going to rearrange the terms in the numerator so that all of the functions of $p$ are together and all of the functions of $q$ are together.

$$
f'(x) = \displaystyle \lim_{h \rightarrow 0} \dfrac{[p(x+h) - p(x)] + [q(x+h) - q(x)]}{h}
$$

Once we have rearranged the numerator, we are able to split this into two fractions, each having denominator $h$.

$$
f'(x) = \displaystyle \lim_{h \rightarrow 0} \left(\dfrac{p(x+h) - p(x)}{h} + \dfrac{q(x+h) - q(x)}{h}\right)
$$

If we think about limit property 3 from when we discussed properties of limits, we can apply this limit property here since we have one fraction added to another.

$$
f'(x) = \underbrace{\displaystyle \lim_{h \rightarrow 0} \dfrac{p(x+h) - p(x)}{h}}_{p'(x)} + \underbrace{\displaystyle \lim_{h \rightarrow 0} \dfrac{q(x+h) - q(x)}{h}}_{q'(x)}
$$

Once the limit has been applied to each fraction separately, we notice that the first fraction is really $p'(x)$ and the second fraction is $q'(x)$. So rather than having this large expression, we could actually write this as $p'(x) + q'(x)$.

$$
f'(x) = p'(x) + q'(x)
$$

So the derivative of the sum of two functions is equal to the sum of their derivative functions.

Similarly, we could differentiate $f(x)=p(x)-q(x)$ to see that

$$
f'(x)=p'(x)-q'(x)
$$

The Sum and Difference Rule

If $f(x) = p(x) + q(x)$ for some differentiable functions, $p(x)$ and $q(x)$, then

$$
f'(x) = p'(x) + q'(x)
$$

If $f(x) = p(x) - q(x)$ for some differentiable functions, $p(x)$ and $q(x)$, then

$$
f'(x) = p'(x) - q'(x)
$$

In Leibniz notation,

$$
\dfrac{d}{dx}\Big(u+v\Big)=\dfrac{du}{dx}+\dfrac{dv}{dx}
$$

and

$$
\dfrac{d}{dx}\Big(u-v\Big)=\dfrac{du}{dx}-\dfrac{dv}{dx}
$$

#### Check Your Understanding C

##### Question

<!-- -->

a.  Find the derivative of $y=3 x^2-2 x+8$ with respect to $x$.
b.  Find the derivative of $y=\frac{3}{4} x^5-5 x^4-x$ with respect to $x$.

??? success "Answer"

    <!-- -->

    a.  $6 x-2$
    b.  $\dfrac{15}{4} x^4-20 x^3-1$

    **Feedback**

    <!-- -->

    a.  Using differentiation rules, we find that

        $$
        \begin{align*} \dfrac{d y}{d x}&=\dfrac{d}{d x}\left[3 x^2-2 x+8\right]\\ &=\dfrac{d}{d x}\left[3 x^2\right]+\dfrac{d}{d x}[-2 x]+\dfrac{d}{d x}[8] &\text{(by the sum and difference rules)}\\ &=3 \dfrac{d}{d x}\left[x^2\right]-2 \dfrac{d}{d x}[x]+\dfrac{d}{d x}[8] \quad &\text{(by the constant multiple rule)}\\ &=3[2 x]-2[1]+[0] \quad &\text{(by the power rule and the constant function rule)}\\ &=6 x-2 \end{align*}
        $$

    b.  Using differentiation rules, we find that

        $$
        \begin{align*} \dfrac{d y}{d x} & =\dfrac{d}{d x}\left[\dfrac{3}{4} x^5-5 x^4-x\right] \\ & =\dfrac{d}{d x}\left[\dfrac{3}{4} x^5\right]+\dfrac{d}{d x}\left[-5 x^4\right]+\dfrac{d}{d x}[-x] & \text { (by the sum and difference rules) } \\ & =\dfrac{3}{4} \dfrac{d}{d x}\left[x^5\right]-5 \dfrac{d}{d x}\left[x^4\right]-\dfrac{d}{d x}[x] & \text { (by the constant multiple rule) } \\ & =\dfrac{3}{4}\left[5 x^4\right]-5\left[4 x^3\right]-1[1] & \text { (by the power rule and the constant function rule) } \\ & =\dfrac{15}{4} x^4-20 x^3-1 & \end{align*}
        $$

## Lesson Part 5

### Combining Differentiation Rules

The previous rules can be used in combination with each other to quickly find the derivatives of many functions. The best way to become familiar with these rules is to practise.

#### Check Your Understanding D

##### Question

Determine the slope of the tangent line to the given curve at the point $(-1,3)$.

$$
y=3 x^4-x^3-x^2+3 x+3
$$

??? success "Answer"

    $$
    \left.\dfrac{d y}{d x}\right|_{x=-1}=-10
    $$

    **Feedback**

    Using the differentiation rules, we find that

    $$
    \dfrac{d y}{d x}=12 x^3-3 x^2-2 x+3
    $$

    The slope of the tangent line to the curve at $(-1,3)$ is the value of $\dfrac{d y}{d x}$ at $x=-1$. We find $\left.\dfrac{d y}{d x}\right|_{x=-1}=12(-1)^3-3(-1)^2-2(-1)+3=-10$

### Example

Let's now try the following challenge problem.

#### Challenge Problem

What is the maximum slope of a tangent to the function $f(x)=-x^3+4x-2$?

??? success "Solution"

    The slope of the tangent to $f(x)=-x^3+4x-2$ is found by differentiating $f(x)$.

    $$
    f(x)=-x^3+4x-2
    $$

    Using the derivative rules,

    $$
    f'(x)=-3x^2+4
    $$

    Therefore, the slope of any tangent to the function, $f(x)=-x^3+4x-2$, is found by the formula $m_{tangent}=-3x^2+4$.

    Now let's consider this function in more detail.

    The function $f'(x)=-3x^2+4$ is a downward opening quadratic with vertex $(0,4)$, therefore its maximum value is $4$.

    Thus, the maximum slope of the tangent to the function $f(x)=-x^3+4x-2$ is $4$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |
| Lesson Part 4: Check Your Understanding C | Question 04 |
| Lesson Part 5: Check Your Understanding D | Question 05 |

## Review

### Question 01

How many of the following functions have a derivative of zero?

<!-- -->

a.  $y=2 x$
b.  $y=59 \pi$
c.  $y=6$
d.  $y=x-5$
e.  $y=x^{\frac{2}{5}}$
f.  $y=7 x$
g.  $y=5 x-7$
h.  $y=4-x$
i.  $y=\dfrac{1}{16}$

??? success "Answer"

    Three functions have a derivative of zero. Functions b, c, and i have a derivative of zero.

    **Feedback**

    The constant function rule states that the derivative of any constant function is zero. Therefore, functions b, c, and i have a derivative of zero. All other functions in the list have non-zero derivatives that can be found using the power rule, the constant multiple rule and the sum and difference rules.

### Question 02

Determine $\dfrac{d y}{d x}$ for the following functions.

<!-- -->

a.  $y=-7$
b.  $y=-3 x+5$
c.  $y=-\dfrac{5}{4} x^3$
d.  $y=-2 \sqrt[6]{x}$

??? success "Answer"

    <!-- -->

    a.  $\dfrac{d}{d x}(-7)=0$
    b.  $\dfrac{d}{d x}(-3 x+5)=-3$
    c.  $\dfrac{d}{d x}\left(-\dfrac{5}{4} x^3\right)=\left(-\dfrac{15}{4}\right) x^2$
    d.  $\dfrac{d}{d x}(-2 \sqrt[6]{x})=\left(-\dfrac{1}{3}\right) x^{-\frac{5}{6}}$

    **Feedback**

    Recall the power rule: $\dfrac{d}{d x}\left(x^r\right)=r x^{r-1}$ for any $r \in \mathbb{R}$.

    By the constant multiple rule we have $\dfrac{d}{d x}\left(c x^r\right)=c \dfrac{d}{d x}\left(x^r\right)=c\left(r x^{r-1}\right)$ for any constant $c$.

    Therefore, we have the following derivatives:

    <!-- -->

    a.  $\dfrac{d}{d x}(-7)=0$
    b.  $\dfrac{d}{d x}(-3 x+5)=-3 \dfrac{d}{d x}(x)+\dfrac{d}{d x}(5)=-3(1)+0=-3$
    c.  $\dfrac{d}{d x}\left(-\dfrac{5}{4} x^3\right)=-\dfrac{5}{4} \dfrac{d}{d x}\left(x^3\right)=-\dfrac{5}{4} \cdot 3\left(x^{3-1}\right)=\left(-\dfrac{15}{4}\right) x^2$
    d.  $\dfrac{d}{d x}(-2 \sqrt[6]{x})=\dfrac{d}{d x}\left(-2 x^{\frac{1}{6}}\right)=-2 \dfrac{d}{d x}\left(x^{\frac{1}{6}}\right)=-2 \dfrac{1}{6} x^{\frac{1}{6}-1}=\left(-\dfrac{1}{3}\right) x^{-\frac{5}{6}}$

### Question 03

Determine the slope of the tangent to the graph of each function at the indicated value.

<!-- -->

a.  $y=12, x=11$
b.  $y=x+3, x=3$
c.  $y=-\left(3 x^5\right), x=\sqrt{3}$
d.  $y=16 x^{-\frac{1}{2}}, x=4$

Provide the exact value or round your answer to 3 decimal places.

??? success "Answer"

    <!-- -->

    a.  The slope at $x=11$ is $0$.
    b.  The slope at $x=3$ is $1$.
    c.  The slope at $x=\sqrt{3}$ is $\left.\dfrac{d y}{d x}\right|_{x=\sqrt{3}}=-15\{\sqrt{3}\}^4=-135$.
    d.  The slope at $x=4$ is $\left.\dfrac{d y}{d x}\right|_{x=4}=-8\{4\}^{-\frac{3}{2}}=-1$.

    **Feedback**

    The slope of the tangent line to a curve $y=f(x)$ at a point $x=a$ is the value of the derivative $\dfrac{d y}{d x}$ at $x=a$.

    <!-- -->

    a.  Since $\dfrac{d}{d x}[12]=0$, the slope at $x=11$ is $0$.
    b.  Since $\dfrac{d}{d x}[x+3]=1$, the slope at $x=3$ is $1$.
    c.  Since $\dfrac{d}{d x}\left[-\left(3 x^5\right)\right]=-\left(15 x^4\right)$, the slope at $x=\sqrt{3}$ is $\left.\dfrac{d y}{d x}\right|_{x=\sqrt{3}}=-15\{\sqrt{3}\}^4=-135$.
    d.  Since $\dfrac{d}{d x}\left[16 x^{-\frac{1}{2}}\right]=-\left(8 x^{-\frac{3}{2}}\right)$, the slope at $x=4$ is $\left.\dfrac{d y}{d x}\right|_{x=4}=-8\{4\}^{-\frac{3}{2}}=-1$.

### Question 04

<!-- -->

a.  Find the derivative of $y=3 x^2-2 x+8$ with respect to $x$.
b.  Find the derivative of $y=\frac{3}{4} x^5-5 x^4-x$ with respect to $x$.

??? success "Answer"

    <!-- -->

    a.  $6 x-2$
    b.  $\dfrac{15}{4} x^4-20 x^3-1$

    **Feedback**

    <!-- -->

    a.  Using differentiation rules, we find that

        $$
        \begin{align*} \dfrac{d y}{d x}&=\dfrac{d}{d x}\left[3 x^2-2 x+8\right]\\ &=\dfrac{d}{d x}\left[3 x^2\right]+\dfrac{d}{d x}[-2 x]+\dfrac{d}{d x}[8] &\text{(by the sum and difference rules)}\\ &=3 \dfrac{d}{d x}\left[x^2\right]-2 \dfrac{d}{d x}[x]+\dfrac{d}{d x}[8] \quad &\text{(by the constant multiple rule)}\\ &=3[2 x]-2[1]+[0] \quad &\text{(by the power rule and the constant function rule)}\\ &=6 x-2 \end{align*}
        $$

    b.  Using differentiation rules, we find that

        $$
        \begin{align*} \dfrac{d y}{d x} & =\dfrac{d}{d x}\left[\dfrac{3}{4} x^5-5 x^4-x\right] \\ & =\dfrac{d}{d x}\left[\dfrac{3}{4} x^5\right]+\dfrac{d}{d x}\left[-5 x^4\right]+\dfrac{d}{d x}[-x] & \text { (by the sum and difference rules) } \\ & =\dfrac{3}{4} \dfrac{d}{d x}\left[x^5\right]-5 \dfrac{d}{d x}\left[x^4\right]-\dfrac{d}{d x}[x] & \text { (by the constant multiple rule) } \\ & =\dfrac{3}{4}\left[5 x^4\right]-5\left[4 x^3\right]-1[1] & \text { (by the power rule and the constant function rule) } \\ & =\dfrac{15}{4} x^4-20 x^3-1 & \end{align*}
        $$

### Question 05

Determine the slope of the tangent line to the given curve at the point $(-1,3)$.

$$
y=3 x^4-x^3-x^2+3 x+3
$$

??? success "Answer"

    $$
    \left.\dfrac{d y}{d x}\right|_{x=-1}=-10
    $$

    **Feedback**

    Using the differentiation rules, we find

    $$
    \dfrac{d y}{d x}=12 x^3-3 x^2-2 x+3
    $$

    The slope of the tangent line to the curve at $(-1,3)$ is the value of $\dfrac{d y}{d x}$ at $x=-1$. We find $\left.\dfrac{d y}{d x}\right|_{x=-1}=12(-1)^3-3(-1)^2-2(-1)+3=-10$

## Exercises

1.  Determine $f'(x)$ for the following functions.

    <!-- -->

    a.  $f(x) = 3$
    b.  $f(x) = x$
    c.  $f(x) = -\sqrt{2}$
    d.  $f(x) = 4x$
    e.  $f(x) = x^{3}$
    f.  $f(x) = -2x^{5}$

2.  Determine each of the following derivatives.

    <!-- -->

    a.  $y = 0.2$, $\dfrac{dy}{dt}$
    b.  $y= 4-3x$, $\dfrac{dy}{dx}$
    c.  $y = 4t^{2}$, $\dfrac{dy}{dt}$
    d.  $s = \dfrac{1}{3}t^{3}+1$, $\dfrac{ds}{dt}$

3.  Suppose that $g$ is a differentiable function and $f(x) = 2g(x) +5$ for all $x$. If $g'(1) = -3$, then determine $f'(1)$. Explain which differentiation rules you are using.

4.  Determine the derivatives of the following functions and state the derivative rules used.

    <!-- -->

    a.  $f(x) = 6 \sqrt{x}$
    b.  $h(x) = x^{2} + \dfrac{2}{x}$
    c.  $s(t) = 3t^{3} + t^{4}$
    d.  $v(t) = 1 - t + \dfrac{1}{t^{2}}$

5.  Determine the derivatives of the following functions and find the value of the derivative at the specified value.

    <!-- -->

    a.  $f(x) = \dfrac{3}{\sqrt{x}}, x=1$
    b.  $s(t) = \dfrac{3t+1}{t}, t = -5$
    c.  $f(x) = \dfrac{2 + 6x + 3x^{2}}{x^{2}}, x= -1$
    d.  $y = \dfrac{\sqrt{x} + x^{2}}{x}, x = 4$

6.  Determine the slope of the tangent to the given curve at the specified point.

    <!-- -->

    a.  $y = 2\sqrt{x} - x, (4, 0)$
    b.  $y = x^{-3}\left(x^{-1} + 2\right), (-1,-1)$
    c.  $y = \dfrac{16}{x^{2}}+ x^{2}, (2,8)$
    d.  $y = 1 + x - x^{2} + x^{3}, (1, 2)$

7.  Let $f(x) = \begin{cases} x^{2} & \text{if } x \leq 1\\ 1 & \text{if } 1 \lt x \leq 3 \\ 5-2x & \text{if } x \gt 3 \end{cases}$

    <!-- -->

    a.  Sketch the graph of $f(x)$. Determine the values of $x$ for which $f$ is discontinuous, and the values of $x$ for which $f$ is not differentiable.

    b.  Calculate the following derivatives.

        <!-- -->

        i.  $f'(-1)$
        ii. $f'(0)$
        iii. $f'(2)$
        iv. $f'(4)$

8.  Find $f'(x)$.

    <!-- -->

    a.  $f(x) = 5 x^{-\frac{1}{5}} + 6x^{\frac{4}{3}}$
    b.  $f(x) = 5 \sqrt[5]{x^{3}} - \dfrac{6}{\sqrt[6]{x^{5}}}$

9.  <!-- -->

    a.  Determine the point on the parabola $y = 7 + 4x - 2x^{2}$ for which the slope of the tangent to the curve is $0$.
    b.  Determine all $x$ values for which the tangent to the curve $y = x^{3} - \dfrac{1}{2}x^{2} - 2x + 3$ is horizontal.
    c.  Determine all of the points, $P$, on the curve $y = \dfrac{1}{2}x^{4} + \dfrac{4}{3}x^{3} - x^{2} + x - 3$ where the slope of the tangent is $5$.

10. Let $f(x) = \Big\lvert 2 - \left\lvert x-1 \right\rvert \Big\rvert - 1$ for all $x$.

    <!-- -->

    a.  Determine each of the following derivatives, or explain why the derivative does not exist.

        <!-- -->

        i.  $f'(-2)$
        ii. $f'(0)$
        iii. $f'(2)$
        iv. $f'(3)$
        v.  $f'(5)$

    b.  Graph the function $f(x)$.

??? success "Answers"

    1.  <!-- -->

        a.  $f'(x) = 0$
        b.  $f'(x) = 1$
        c.  $f'(x) = 0$
        d.  $f'(x) = 4$
        e.  $f'(x) = 3x^2$
        f.  $f'(x) = -10x^{4}$

    2.  <!-- -->

        a.  $0$
        b.  $-3$
        c.  $8t$
        d.  $t^2$

    3.  $f'(1) = -6$ using the sum rule, the constant multiple rule, and the constant function rule.

    4.  <!-- -->

        a.  $\dfrac{3}{\sqrt{x}}$
        b.  $2x - \dfrac{2}{x^{2}}$
        c.  $9t^{2} + 4t^{3}$
        d.  $-1 - \dfrac{2}{t^{3}}$

    5.  <!-- -->

        a.  $f'(x) = -\dfrac{3}{2\sqrt{x^{3}}}$, $f'(1) = -\dfrac{3}{2}$
        b.  $s'(t) = -\dfrac{1}{t^{2}}$, $s'(5) = -\dfrac{1}{25}$
        c.  $f'(x) = -\dfrac{4}{x^{3}} - \dfrac{6}{x^{2}}$, $f'(-1) = -2$
        d.  $\dfrac{dy}{dx} = -\dfrac{1}{2\sqrt{x^{3}}} + 1$, $\dfrac{dy}{dx}$ at $x=4$ is $\dfrac{15}{16}$

    6.  <!-- -->

        a.  $-\dfrac{1}{2}$
        b.  $-2$
        c.  $0$
        d.  $2$

    7.  <!-- -->

        a.  Graph of $f(x)$:\
            ![Graph of piecewise function defined in question; corner at (1,1), jump discontinuity at x=3](../../../assets/cemc/calculus-and-vectors/a0f0bbda-answer7a.png)\
            $f$ is discontinuous at $x = 3$ and not differentiable at $x = 1$ and $x = 3$.

        b.  <!-- -->

            i.  $f'(-1) = -2$
            ii. $f'(0) = 0$
            iii. $f'(2) = 0$
            iv. $f'(6) = -2$

    8.  <!-- -->

        a.  $-x^{-\frac{6}{5}} + 8x^{\frac{1}{3}}$
        b.  $3 x^{-\frac{2}{5}} + 5 x^{-\frac{11}{6}}$

    9.  <!-- -->

        a.  $(1, 9)$
        b.  $x=1, -\dfrac{2}{3}$
        c.  $\left (1, -\dfrac{7}{6} \right), \left (-1, -\dfrac{35}{6}\right ), \left (-2, -\dfrac{35}{3} \right)$

    10. Let $f(x) = \Big\lvert 2 - \left\lvert x - 1 \right\rvert \Big\rvert -1$ for all $x$.

        <!-- -->

        a.  <!-- -->

            i.  $f'(-2) = -1$
            ii. $f'(0) = 1$
            iii. $f'(2) = -1$
            iv. $f'(3)$ does not exist.
            v.  $f'(5) = 1$

        b.  ![Function shaped like a 'W' with turning points at (-1,-1), (1, 1), (3, -1)](../../../assets/cemc/calculus-and-vectors/d8b8eb83-answer-solution10b.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\dfrac{dy}{dt} = 0$ since $y$ is a constant.
        b.  $\dfrac{dy}{dx} = \dfrac{d}{dx}\Big(4\Big) - 3\dfrac{d}{dx}\Big(x\Big) = 0 - 3(x^{0}) = -3$ using the difference rule, the constant multiple rule, and the power rule.
        c.  $\dfrac{dy}{dt} = 4\dfrac{d}{dt}\Big(t^{2}\Big) = 4(2t) = 8t$ using the constant multiple rule and the power rule.
        d.  $\dfrac{ds}{dt} = \dfrac{1}{3}\dfrac{d}{dt}\Big(t^{3}\Big) + \dfrac{d}{dt}\Big(1\Big) = \dfrac{1}{3}(3t^{2}) + 0 = t^{2}$ using the sum rule, the constant multiple rule, the power rule, and the constant function rule.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Let $g(x) = x^{\frac{1}{2}}$, so that $f(x) = 6\sqrt{x} = 6x^{\frac{1}{2}} = 6g(x)$. Then,

            $$
            \begin{align*} f'(x) &= 6 g'(x) & \text{constant multiple rule} \\ &= 6 \left(\frac{1}{2} x^{\frac{1}{2} - 1}\right) & \text{power rule}\\ &= 3 x^{-\frac{1}{2}} \\ &= \frac{3}{\sqrt{x}} \end{align*}
            $$

        b.  Let $f(x) = x^2$ and $g(x) = x^{-1}$ so that $h(x) = x^{2} + \dfrac{2}{x} = x^{2} + 2x^{-1} = f(x) + 2g(x)$. Then,

            $$
            \begin{align*} h'(x) &= f'(x) + 2g'(x) & \text{sum rule, constant multiple rule} \\ &= 2x + 2(-x^{-2}) & \text{power rule}\\ &= 2x - \frac{2}{x^{2}} \end{align*}
            $$

        c.  Let $f(t) = t^3$ and $g(t) = t^4$ so that $s(t) = 3f(t) + g(t)$. Then,

            $$
            \begin{align*} s'(t) &= 3f'(t) + g'(t) & \text{sum rule, constant multiple rule} \\ &= 3(3t^{2}) + 4t^{3} & \text{power rule}\\ &= 9t^{2} + 4t^{3} \end{align*}
            $$

        d.  Let $f(t) = 1, g(t) = t$, and $h(t) = t^{-2}$ so that $v(t) = 1 - t + \dfrac{1}{t^{2}} = 1 - t + t^{-2} = f(t) - g(t) + h(t)$. Then,

            $$
            \begin{align*} v'(t) &= f'(t) - g'(t) + h'(t) & \text{sum rule} \\ &= 0 - t^{0} + (-2 t^{-3}) & \text{power rule}\\ &= -1 - \frac{2}{t^{3}} \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The slope of the tangent to the curve at the point $(4,0)$ is the value of the derivative $\dfrac{dy}{dx}$ at $x=4$. Using the differentiation rules,

            $$
            \frac{dy}{dx} = 2 \left(\frac{1}{2}x^{-\frac{1}{2}}\right) - 1 = \frac{1}{\sqrt{x}} - 1
            $$

            At $x=4$, $\dfrac{dy}{dx} = \dfrac{1}{\sqrt{4}} - 1 = \dfrac{1}{2}-1 = - \dfrac{1}{2}$ and so the slope of the tangent line at $(4,0)$ is $-\dfrac{1}{2}$.

        b.  The slope of the tangent to the curve at the point $(-1,-1)$ is the value of the derivative $\dfrac{dy}{dx}$ at $x=-1$. Since $y = x^{-3}\left(x^{-1} + 2\right) = x^{-4} + 2 x^{-3}$,

            $$
            \frac{dy}{dx} = -4x^{-5} + 2(-3x^{-4}) = -4x^{-5} - 6 x^{-4} = -\frac{4}{x^{5}} - \frac{6}{x^{4}}
            $$

            At $x=-1$, $\dfrac{dy}{dx} = -\dfrac{4}{(-1)^{5}} - \dfrac{6}{(-1)^{4}} = -\dfrac{4}{-1} - \dfrac{6}{1} = 4 - 6 = -2$ and so the slope of the tangent line at $(-1,-1)$ is $-2$.

        c.  The slope of the tangent to the curve at the point $(2,8)$ is the value of the derivative $\dfrac{dy}{dx}$ at $x=2$. Since $y = \dfrac{16}{x^{2}}+ x^{2} = 16x^{-2} + x^{2}$,

            $$
            \frac{dy}{dx} = 16(-2 x^{-3}) + 2x = -\frac{32}{x^{3}} + 2x
            $$

            At $x=2$, $\dfrac{dy}{dx} = -\dfrac{32}{(2)^{3}} + 2(2) = -4+ 4 = 0$ and so the slope of the tangent line at $(2,8)$ is $0$.

        d.  The slope of the tangent line to the curve at the point $(1,2)$ is the value of the derivative $\dfrac{dy}{dx}$ at $x=1$. Using the differentiation rules,

            $$
            \frac{dy}{dx} = 1 - 2x + 3x^{2}
            $$

            At $x=1$, $\dfrac{dy}{dx} = 1 - 2(1) + 3(1)^{2} = 1 - 2 + 3 = 2$ and so the slope of the tangent line at $(1,2)$ is $2$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Using the sum rule, the constant multiple rule, and the power rule,

            $$
            f'(x) = 5 \left(-\frac{1}{5} x^{-\frac{1}{5}-1}\right) + 6\left(\frac{4}{3}x^{\frac{4}{3}-1}\right) = - x^{-\frac{6}{5}} + 8x^{\frac{1}{3}}
            $$

        b.  Since $f(x) = 5 x^{\frac{3}{5}} - 6 x^{-\frac{5}{6}}$,

            $$
            f'(x) = 5 \left(\frac{3}{5} x^{\frac{3}{5}-1}\right) - 6\left(-\frac{5}{6}x^{-\frac{5}{6} - 1}\right) = 3 x^{-\frac{2}{5}} + 5 x^{-\frac{11}{6}}
            $$

    9.  There is no solution provided for this question.

    10. Let $f(x) = \Big\lvert 2 - \left\lvert x - 1 \right\rvert \Big\rvert -1$ for all $x$.

        <!-- -->

        a.  Since $f(x)$ involves two absolute values, the function is really a piecewise function. Divide the domain of $f(x)$ into various intervals. The important points to consider are when $\left\lvert x - 1 \right\rvert = 0$ and when $\Big\lvert 2 - \left\lvert x - 1 \right\rvert \Big\rvert = 0$:

            $$
            \left\lvert x - 1 \right\rvert = 0 \iff x = 1
            $$

            $$
            \Big\lvert 2 - \left\lvert x - 1 \right\rvert \Big\rvert = 0 \iff 2 - \left\lvert x - 1 \right\rvert = 0 \iff \left\lvert x - 1 \right\rvert = 2 \iff x = -1,3
            $$

            We note the following:\
            If $x \lt 1$, then $x - 1 \lt 0$ and so $\left\lvert x - 1 \right\rvert = -(x - 1) = 1-x$.\
            If $x \geq 1$, then $x - 1 \geq 0$ and so $\left\lvert x - 1 \right\rvert = (x - 1) = x - 1$.\
            We consider the function $f(x)$ on the intervals $x \lt -1$, $-1 \lt x \lt 1$, $1 \lt x \lt 3$, and $x \gt 3$:

            <!-- -->

            i.  If $x \lt -1$, then $\Big\lvert 2 - \left\lvert x - 1 \right\rvert \Big\rvert = \Big\lvert 2 - \underbrace{(1-x)}_{x \lt 1} \Big \rvert= \left\lvert x + 1 \right\rvert = -(x + 1)$ as $x + 1 \lt 0$.

                So $f(x) = -(x+1) - 1 = -2-x$ on $x \lt 1$. Since $x = -2$ lies in this interval, $f'(-2) = -1$.

            ii. If $-1 \leq x \lt 1$, then $\Big\lvert 2-\left\lvert x - 1 \right\rvert \Big\rvert = \Big\lvert 2 - \underbrace{(1-x)}_{x \lt 1} \Big\rvert = \left\lvert x+1 \right\rvert = x+1$ as $x+1 \geq 0$.

                So $f(x) = (x+1)-1 = x$ on $-1\leq x \lt 1$. Since $x=0$ lies in this interval, $f'(0) = 1$.

            iii. If $1 \leq x \leq 3$, then $\Big\lvert 2-\left\lvert x - 1 \right\rvert \Big\rvert = \Big\lvert 2 - \underbrace{(x - 1)}_{x \geq 1} \Big\rvert = \left\lvert 3-x \right\rvert = 3-x$ as $3-x \geq 0$.

                So $f(x) = (3-x) - 1 = 2-x$ on $1 \leq x \leq 3$. Since $x=2$ lies in this interval, $f'(2) = -1$.

            iv. The value $x=3$ lies at a turning point of the function $f(x)$. We have $f(x) = 2-x$ to the left of $3$ and $f(x) = x-4$ to the right of $3$. Since $f'(x) = -1$ to the left of $3$, but $f('(x) = 1$ to the right of $3$, the derivative $f'(3)$ does not exist.

            v.  If $x \gt 3$, then $\Big\lvert 2-\left\lvert x - 1 \right\rvert \Big\rvert = \Big\lvert 2 - \underbrace{(x - 1)}_{x\geq1} \Big\rvert = \left\lvert 3-x \right\rvert = -(3-x)$ as $3-x \lt 0$.

                So $f(x) = -(3-x)-1 =x-4$ on $x \gt 3$. Since $x = 5$ lies in this interval, $f'(5) = 1$.

        b.  ![Function shaped like a 'W' with turning points at (-1,-1), (1, 1), (3, -1)](../../../assets/cemc/calculus-and-vectors/d8b8eb83-answer-solution10b.png)
