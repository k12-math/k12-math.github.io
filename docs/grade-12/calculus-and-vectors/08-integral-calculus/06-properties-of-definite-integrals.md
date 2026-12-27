---
title: "Properties of Definite Integrals"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/84"
course: "Calculus and Vectors"
---

# Properties of Definite Integrals

## Lesson Part 1

### In This Module

We will present some basic properties of definite integrals that will help simplify the process of integration.

Full verifications for most of the properties are beyond the scope of this course, but you will be able to intuitively see why some rules make sense.

For those rules remaining, we will rely on enlightening examples.

### Order of Integration Property

In the definition of Riemann sums, we considered an interval $[a,b]$ and hence implicitly assumed that $a\lt b$.

We would like to extend our definition to include the case where $a\gt b$ or $a=b$.

![A function with x sub n=a and b=x sub 0 where Delta x is less than 0.](../../../assets/cemc/calculus-and-vectors/25ce0597-ooi.png)

Given an interval $[a,b]$ (where $a\lt b$), what happens when we integrate in the reverse direction from $b$ to $a$?

$$
\Delta x = \frac{a-b}{n} = - \frac{b-a}{n}
$$

This is equal to the negative of our original $\Delta x$ with how we formed Riemann sums.

So in light of this, we make the following property, which could be called a definition, if you'd like.

Order of Integration

$$
\int_{b}^{a} f(x)~dx = - \int_{a}^{b} f(x)~dx
$$

### Zero Property

Given $a=b$, what happens when we integrate from $a$ to $a$?

![A function with where Delta x equals 0.](../../../assets/cemc/calculus-and-vectors/4a1c3b7f-zero.png)

Well, the closed interval from $a$ to $a$ isn't really an interval at all, it's just the point $a$. So,

$$
\Delta x = \frac{a-a}{n} =0
$$

This motivates the zero rule.

Zero Rule

$$
\int_{a}^{a} f(x) ~dx = 0
$$

So now let's move on to some rules with a bit more substance.

### Additivity Property

We can combine integrals of the same function over adjacent intervals.

Additivity Rule

$$
\int_{a}^{b} f(x)~dx + \int_{b}^{c} f(x)~dx = \int_{a}^{c} f(x)~dx
$$

This is harder to prove if we don't have $f(x) \geq 0$ and $a\lt b \lt c$.

Let's consider a picture in that case to convince ourselves this rule is true.

So $\int_{a}^{b} f(x)~dx$ in this example is the shaded region under the curve $y = f(x)$ from $a$ to $b$.

![](../../../assets/cemc/calculus-and-vectors/dad2d736-add_1.png)

Similarly, we can see the shaded region corresponding to $\int_{b}^{c} f(x)~dx$.

![](../../../assets/cemc/calculus-and-vectors/2b091ba7-add_2.png)

Now if we take the integral over the entire interval from $a$ to $c$, we're going to be adding those two shaded regions.

![](../../../assets/cemc/calculus-and-vectors/22fc5fa1-add.png)

What do we get if we add these two net areas? Well, this is the quantity on the left hand side of the given additivity rule: $\int_{a}^{b} f(x)~dx + \int_{b}^{c} f(x)~dx$.

The result will be the net area bounded by the function and the $x$-axis over the entire interval $[a,c]$, which is the value of the definite integral from $a$ to $c$—the right hand side of our additivity rule: $\int_{a}^{c} f(x)~dx$.

Now of course, the picture would change if $b$ wasn't strictly between $a$ and $c$, but the result will still hold in this case.

### Constant Multiples Property

How are the definite integrals $\displaystyle \int_{a}^{b} f(x) ~dx$ and $\displaystyle \int_{a}^{b} k f(x) ~dx$, where $k$ is any constant, related?

To get some idea of what's going on, let's consider a couple of examples.

#### Example 1

![The shaded area underneath the functions y=4x, y=x, and y=-2x from 0 to 1.](../../../assets/cemc/calculus-and-vectors/794fae56-ex1_1.png)

Consider the integrals $\displaystyle \int_{0}^{1} x ~dx$, $\displaystyle \int_{0}^{1} 4x ~dx$, and $\displaystyle \int_{0}^{1} -2x ~dx$. They're all constant multiples of the linear function $f(x) = x$.

##### Observations

Here you see a picture of each of these integrals interpreted as net area.

![](../../../assets/cemc/calculus-and-vectors/ca846a06-ex1_3.png)

Well, in each case, this is just the area of a triangle lying either above or below the $x$-axis.

$$
\begin{align*} \displaystyle \int_0^1 x~dx &=\dfrac{1}{2}(1)(1) \\&= {\color{NavyBlue} \dfrac{1}{2}} \end{align*}
$$

![](../../../assets/cemc/calculus-and-vectors/794fae56-ex1_1.png)

$$
\begin{align*} \displaystyle \int_0^1 4x~dx&=\dfrac{1}{2}(1)(4) \\&= {\color{NavyBlue} (4)\left ( \dfrac{1}{2} \right )} \\&= 2 \end{align*}
$$

![](../../../assets/cemc/calculus-and-vectors/48b2c00d-ex1_2.png)

$$
\begin{align*} \displaystyle \int_0^1 -2x~dx&= -\dfrac{1}{2} (1)(2) \\&= {\color{NavyBlue} (-2)\left ( \dfrac{1}{2} \right )} \\&= -1 \end{align*}
$$

![](../../../assets/cemc/calculus-and-vectors/ca846a06-ex1_3.png)

Now we can compute these using dimensions of these triangles and whether or not the areas lie above or below the $x$-axis. But the thing to note here is that $\int_0^1 4x~dx$ is exactly equal to $4$ times $\int_0^1 x~dx$. Similarly, in the case of $-2x$, this integral is exactly $-2$ times $\int_0^1 x~dx$.

So from these examples, it's clear that the constant is playing a factor. It's scaling the total area.

#### Example 2

Let's now look at a second example with a slightly different function. We have the same constants, but instead, we have a quadratic.

Consider the integrals $\displaystyle \int_{0}^{1} x^{2} ~dx$, $\displaystyle \int_{0}^{1} 4x^{2} ~dx,$ and $\displaystyle \int_{0}^{1} -2x^{2} ~dx.$

##### Observations

The same thing is happening here.

We see all of the shaded regions.

![The shaded area underneath the functions y=4 x squared, y=x squared, and y=-2 x squared from 0 to 1.](../../../assets/cemc/calculus-and-vectors/df9c3181-ex2_3.png)

Here we can't do it using simple calculations involving areas of triangles. But if we do limitive Riemann sums, we find

$\begin{aligned} \int_0^1 x^2~dx &= {\color{NavyBlue} \dfrac{1}{3}} \\ \int_0^1 4x^2~dx &=\dfrac{4}{3}= {\color{NavyBlue} (4)\left ( \dfrac{1}{3} \right )} \\ \int_0^1 -2x^2~dx &= -\dfrac{2}{3} = {\color{NavyBlue} (-2)\left ( \dfrac{1}{3} \right )}\end{aligned}$

Again, we see the same pattern. The integral of $4x^2$ is exactly $4$ times the integral of $x^2$. The integral of $-2x^2$ is equal to $-2$ times the integral of $x^2$.

Now this property holds in general.

##### Questions

We've left a lot of things here for you to try on your own if you'd like.

<!-- -->

-   Can you verify the values of these definite integrals using limits of Riemann sums (similar to the stuff we've already seen in previous modules)?
-   Can you convince yourself that this idea will work in general?
-   Can you prove in general that $\displaystyle \int_{0}^{1} kx~dx = k \int_{0}^{1} x~dx$ for any number $k$?
-   Can you prove in general that $\displaystyle \int_{0}^{1} kx^{2}~dx = k \int_{0}^{1} x^{2}~dx$ for any number $k$?

It is true in general, and this gives us our constant multiple rule.

Constant Multiple Rule

$$
\int_{a}^{b} {\color{NavyBlue}k} f(x)~dx = {\color{NavyBlue} k}\int_{a}^{b} f(x)~dx \text{ for any } {\color{NavyBlue} k} \in \mathbb{R}
$$

*Constants (and only constants!) can be “factored out” of an integral.*

## Lesson Part 2

So now we're going to move on to the most involved rule, involving sums of functions.

### Sum of Functions Property

How is the integral $\displaystyle \int_{a}^{b} (f(x) + g(x))~dx$ related to the integrals $\displaystyle \int_{a}^{b} f(x) ~dx$ and $\displaystyle \int_{a}^{b}g(x)~dx$?

Again, to shed some light on this, we're going to consider specific examples.

#### Example 3

So let's consider the functions $f(x) = x$ and $g(x) = x^2$.

Consider the integrals $\displaystyle \int_{0}^{1} x~dx$, $\displaystyle \int_{0}^{1}x^{2}~dx$, and $\displaystyle \int_{0}^{1} (x+ x^{2} )~dx.$

So now we rephrase our question to say, how are the integrals of $x$ and $x^2$ related to the integral of their sum, $x+ x^{2}$? And we'll work over the interval from $0$ to $1$.

##### Observations

So here we see a picture, a graphical interpretation of these integrals.

![](../../../assets/cemc/calculus-and-vectors/0c028bcc-ex3_1.png)

Each integral can be interpreted as the area between the curve and the $x$-axis over the interval from $0$ to $1$. Just by looking at it, it may not be obvious how these first two integrals are related to the third one, corresponding to the sum.

So to help us see what's going on here, it's a good idea to remember how we actually define the sum of two functions. So if we want to find the value of $f + g$ at some value $x$, we're just adding the heights of the two functions separately. In other words, first we evaluate (f(x)) to get the $y$ value. And then we add on the value of $g(x)$.

We're going to use similar reasoning to deal with the areas, or in other words, the Riemann sums.

So you can see, we're considering these tiny slices of area in each of the three graphs. If we pick small enough slices, these guys basically look like rectangles of area that we're cutting out of the total area.

So we want to convince ourselves that if we take the slice under the curve $y = x$, and on top of that slice we add the slice corresponding to the function $y = x^2$, then we're going to get the slice corresponding to the sum of the two functions, namely $y = x + x^2$. So you have some visual aids here to work with. And try and convince yourself that this is going to work out.

![](../../../assets/cemc/calculus-and-vectors/660cafce-ex3_2.png)

So we take this tiny slice of the first function and the tiny slice from the second function. And if you can imagine placing the second on top of the first, then we will get the entire slice under the function $x + x^2$. So this is true for every small slice.

So it's a reasonable conclusion that if we add the first two areas, we will get the third.

Now, in terms of integral notation, what we've just discussed is that if we take $\displaystyle \int_{0}^{1} x~dx$ and we add it to $\displaystyle \int_{0}^{1}x^{2}~dx$, then the resulting integral is $\displaystyle \int_{0}^{1} (x+ x^{2} )~dx$.

Now, this idea works in general, and we get the following sum rule.

Sum Rule

$$
\int_{a}^{b} (f(x)+g(x))~dx= \int_{a}^{b} f(x)~dx + \int_{a}^{b} g(x)~dx
$$

*The integral of a sum is the sum of the integrals.*

### Difference of Functions Property

Now, similar to the sum of functions, we can deal with a difference of functions.

How is the integral $\displaystyle \int_{a}^{b} (f(x) - g(x))~dx$ related to the integrals $\displaystyle \int_{a}^{b} f(x) ~dx$ and $\displaystyle \int_{a}^{b}g(x)~dx$?

Luckily, we already know how to deal with this case using our rule for constant multiples and our rule for sums.

We can write $f(x) - g(x) = f(x) + (-1) \cdot g(x)$.

Therefore, we have

$\begin{aligned} \displaystyle \int_a^b (f(x)-g(x))~dx & \displaystyle = \int_a^b \left ( f(x) ~{\color{NavyBlue} +}~ (-1)g(x)\right )~dx \\ &=\displaystyle \int_a^b f(x)~dx ~{\color{NavyBlue}+}~ \int_a^b \left ( {\color{BrickRed}(-1)}g(x)\right )~dx & \text{sums of functions} \\ &=\displaystyle \int_a^b f(x)~dx + {\color{BrickRed}(-1)}\int_a^b g(x)~dx & \text{constant multiples } (k=-1) \\ & \displaystyle = \int_a^b f(x)~dx - \int_a^b g(x)~dx \end{aligned}$

And this is our difference rule in general.

Difference Rule

$$
\int_{a}^{b} (f(x)-g(x)) dx= \int_{a}^{b} f(x)~dx - \int_{a}^{b} g(x)~dx
$$

*The integral of a difference is the difference of the integrals.*

## Lesson Part 3

So now that we have all our rules, let's apply them in some examples.

### Example

#### Example 4—Part 1

Given that $\displaystyle \int_{-1}^{1} f(x) ~dx = 3$, $\displaystyle \int_{1}^{2}f(x) ~dx= -4$, and $\displaystyle \int_{-1}^{1} g(x) ~dx = -2$, evaluate the following definite integral:

$\displaystyle \int_{-1}^1 \dfrac{1}{2}f(x)~dx$

??? success "Solution"

    Well, this function is a little bit more complicated than $f$, but using our constant multiple rule, evaluating the integral is no harder.

    Using our constant multiple rule, we can pull out the $\frac{1}{2}$, and plugging in our value for the integral, we get

    $\begin{aligned} \displaystyle \int_{-1}^1 \dfrac{1}{2}f(x)~dx & = \underbrace{\frac{1}{2} \int_{-1}^{1} f(x) ~dx}_{\textstyle\text{constant multiple}} \\ &=\dfrac{1}{2}(3) \\ & = \dfrac{3}{2} \end{aligned}$

#### Example 4—Part 2

Given that $\displaystyle \int_{-1}^{1} f(x) ~dx = 3$, $\displaystyle \int_{1}^{2}f(x) ~dx= -4$, and $\displaystyle \int_{-1}^{1} g(x) ~dx = -2$, evaluate the following definite integral:

$\displaystyle \int_1^1 g(x)~dx$

??? success "Solution"

    Well, hopefully you've caught that it said $1$ to $1$, and not $-1$ to $1$, like the previous example. Here we can just apply the zero rule.

    Because the lower limit and the upper limit of integration is the same, this integral is $0$. That is,

    $\displaystyle \int_1^1 g(x)~dx = 0$ by the zero rule.

#### Example 4—Part 3

Given that $\displaystyle \int_{-1}^{1} f(x) ~dx = 3$, $\displaystyle \int_{1}^{2}f(x) ~dx= -4$, and $\displaystyle \int_{-1}^{1} g(x) ~dx = -2$, evaluate the following definite integral:

$\displaystyle \int_{-1}^{1} (f(x) - 3g(x)) ~dx$

??? success "Solution"

    Number 3 is dealing with a difference of functions.

    $\begin{aligned} \displaystyle \int_{-1}^{1} (f(x) - 3g(x)) ~dx &=\displaystyle \underbrace{\int_{-1}^{1} f(x) ~dx - \int_{-1}^{1} 3g(x)~dx}_{\textstyle\text{difference of functions}} \\ &= \int_{-1}^{1} f(x) ~dx - \underbrace{3\int_{-1}^{1} g(x)~dx}_{\textstyle\text{constant multiple}} \\ & = 3 - 3(-2) \\ &= 9 \end{aligned}$

### Check Your Understanding A

#### Question

Given that $\displaystyle\int_0^2 x^5 d x=\dfrac{32}{3}$ and $\displaystyle\int_0^2 x^4 d x=\dfrac{32}{5}$, evaluate $\displaystyle\int_0^2\left(-2 x^5+6 x^4\right) d x$.

??? success "Answer"

    $\displaystyle\int_0^2\left(-2 x^5+6 x^4\right) d x=\dfrac{256}{15}$

    **Feedback**

    We evaluate the given integral using the properties of definite integrals:

    $$
    \begin{align*} \int_0^2\left(-2 x^5+6 x^4\right) d x & =\int_0^2-2 x^5 d x+\int_0^2 6 x^4 d x \quad \text { by the sum rule } \\ & =-2 \int_0^2 x^5 d x+6 \int_0^2 x^4 d x \quad \text { by the constant multiple rule } \\ & =-2\left(\dfrac{32}{3}\right)+6\left(\dfrac{32}{5}\right) \quad \text { substituting the given values } \\ & =\dfrac{256}{15} \end{align*}
    $$

#### Example 4—Part 4

Given that $\displaystyle \int_{-1}^{1} f(x) ~dx = 3$, $\displaystyle \int_{1}^{2}f(x) ~dx= -4$, and $\displaystyle \int_{-1}^{1} g(x) ~dx = -2$, evaluate the following definite integral:

$\displaystyle \int_{-1}^2 2f(x)~dx$

??? success "Solution"

    So now note that we don't have any information about the function $f$ over the interval from $-1$ to $2$. We only have partial information. We know what happens on the interval $-1$ to $1$ and what happens on the interval from $1$ to $2$.

    But, using the additivity rule, we can put those pieces of information together and we can evaluate this integral.

    $\begin{aligned} \displaystyle \int_{-1}^2 2f(x)~dx & = \underbrace{2 \int_{-1}^2 f(x)~dx}_{\textstyle\text{constant multiple}} \\ & \displaystyle = 2 \left [\underbrace{ \int_{-1}^{1} f(x)~dx + \int_{1}^{2} f(x)~dx}_{\textstyle\text{additivity}} \right ] \\ &= 2\left [3+(-4)\right ] \\ &=-2 \end{aligned}$

#### Example 4—Part 5

Given that $\displaystyle \int_{-1}^{1} f(x) ~dx = 3$, $\displaystyle \int_{1}^{2}f(x) ~dx= -4$, and $\displaystyle \int_{-1}^{1} g(x) ~dx = -2$, evaluate the following definite integral:

$\displaystyle \int_{1}^{-1} \left ( -4f(x)+5g(x)\right )~dx$

??? success "Solution"

    Now I've got a lot of stuff going on here. We have constant multiples, we have a sum. And here, we're integrating over an interval from $1$ to minus $1$. So the lower limit is actually bigger than the upper limit. So this hints that at some point we're going to have to use our order of integration rule.

    So first thing, we see a sum of functions. So using our sum rule, we can split this sum into two different integrals:

    $\displaystyle \int_{1}^{-1} \left ( -4f(x)+5g(x)\right )~dx = \underbrace{\int_{1}^{-1}-4f(x)~dx + \int_{1}^{-1} 5g(x)~dx}_{\textstyle\text{sum of functions}}$

    Now using the constant multiple rule, we can pull the constants $-4$ and $5$ out of their respective integrals.

    $\displaystyle \underbrace{\int_{1}^{-1}-4f(x)~dx + \int_{1}^{-1} 5g(x)~dx}_{\textstyle\text{sum of functions}} = \underbrace{-4\int_{1}^{-1}f(x)~dx}_{\textstyle\text{constant multiple}}~ + ~\underbrace{5\int_{1}^{-1}g(x)~dx}_{\textstyle\text{constant multiple}}$

    Now the last thing to do is deal with the order of integration. We're integrating from $1$ to $-1$ and we don't have a value for that. But we do have a value for integrating from $-1$ to $1$. So if we want to flip the order of integration, we have to introduce a negative sign. So on the first integral, we flip the order and we add a negative, which makes a positive in front of that $4$.

    In the second integral, again, we flip the order. So we introduce a negative sign in front of that constant $5$.

    $\scriptsize{\displaystyle \underbrace{-4\int_{1}^{-1}f(x)~dx}_{\textstyle\text{constant multiple}}~ + ~\underbrace{5\int_{1}^{-1}g(x)~dx}_{\textstyle\text{constant multiple}} =\Biggr[ {+}4\!\!\!\underbrace{\int_{-1}^{1}f(x)~dx}_{\textstyle\text{order of integration}}\Biggr] + ~ \Biggr[{-}5\!\!\!\underbrace{\int_{-1}^{1}g(x)~dx}_{\textstyle\text{order of integration}}\Biggr]}$

    Finally, we have values for the integral from $-1$ to $1$ of $f$ and the integral from $-1$ to $1$ of $g$. Plugging those in, we end up with

    $$
    \begin{align*} \displaystyle \Biggr[ {+}4\!\!\!\underbrace{\int_{-1}^{1}f(x)~dx}_{\textstyle\text{order of integration}}\Biggr] + ~ \Biggr[{-}5\!\!\!\underbrace{\int_{-1}^{1}g(x)~dx}_{\textstyle\text{order of integration}}\Biggr] & =4(3)+(-5)(-2) \\ & = 22 \end{align*}
    $$

    Now would be a good time to take a break and try the quiz questions. These will ask you to apply the various properties of the definite integral that were just taught. In the next part of the lesson when you come back, we will see a discussion of variables of integration, and also an introduction to the topic of the next module. It is a good idea to look over this final example before moving on.

### Check Your Understanding B

#### Question

Given that $\displaystyle\int_0^\pi \sin (x) d x=2$ and $\displaystyle\int_\pi^0 \cos (x) d x=0$, evaluate $\displaystyle\int_0^\pi(2 \sin (x)+2 \cos (x)) d x$.

??? success "Answer"

    $\displaystyle\int_0^\pi(2 \sin (x)+2 \cos (x)) d x=4$

    **Feedback**

    We evaluate the given integral using the properties of definite integrals.

    $$
    \begin{align*} \int_0^\pi(2 \sin (x)+2 \cos (x)) d x & =\int_0^\pi 2 \sin (x) d x+\int_0^\pi 2 \cos (x) d x \quad \text { by the sum rule } \\ & =2 \int_0^\pi \sin (x) d x+2 \int_0^\pi \cos (x) d x \quad\text { by the constant multiple rule } \\ & =2 \int_0^\pi \sin (x) d x-2 \int_\pi^0 \cos (x) d x \quad\text { by the order of integration rule } \\ & =2 \cdot(2)-2 \cdot(0) \quad\text { substituting the given values } \\ & =4 \end{align*}
    $$

## Lesson Part 4

### Summary of the Properties of Definite Integrals

Now that we've seen all six properties for definite integrals, here is a summary of these properties.

<!-- -->

1.  Zero: $\displaystyle \int_{a}^{a} f(x) ~dx = 0$
2.  Order of Integration: $\displaystyle\int_{b}^{a} f(x)~dx = - \int_{a}^{b} f(x)~dx$
3.  Additivity: $\displaystyle \int_{a}^{b} f(x)~dx + \int_{b}^{c} f(x)~dx = \int_{a}^{c} f(x)~dx$
4.  Constant Multiples: $\displaystyle \int_{a}^{b} k f(x)~dx = k\int_{a}^{b} f(x)~dx$ for any $k \in \mathbb{R}$
5.  Sum: $\displaystyle \int_{a}^{b} ( f(x) + g(x))~dx = \int_{a}^{b} f(x)~dx + \int_{a}^{b} g(x)~dx$
6.  Difference: $\displaystyle \int_{a}^{b} ( f(x) - g(x))~dx = \int_{a}^{b} f(x)~dx - \int_{a}^{b} g(x)~dx$

Now the one to be most careful with here will be property 3 about additivity. It may be tempting to combine integrals from $a$ to $b$ and $b$ to $c$. But remember, you can only do this if the functions match.

So if we have $\displaystyle \int_{a}^{b} f(x)~dx$, and $\displaystyle \int_{b}^{c} g(x)~dx$, you can't combine those two using the additivity rule, unless $f = g$. Be careful of that one, that's where most people will make their mistake.

Most of our pictures dealt with specifically the case where $a \lt b$, or, in the additivity rule, the case where $a\lt b\lt c$.

Now each of these properties are true for any continuous functions $f$ and $g$ and any numbers we choose, even if $a$, $b$, and $c$ may be ordered differently. So these properties should be read as, for any continuous function, $f$ and $g$, and any numbers, $k$, $a$, $b$, and $c$.

**Remarks:**

<!-- -->

1.  These rules only apply if all of the integrals in question are defined.
2.  It is important to note that, although our explanations and pictures dealt mainly with positive functions and $a\lt b\lt c$, each of these properties are true for **any** continuous functions $f(x), g(x)$ and **any** numbers $k,a,b,$ and $c$.

### Check Your Understanding C

#### Question

Given that $\displaystyle\int_0^1-6 x^2 d x=-2$ and $\displaystyle\int_1^3-2 x^2 d x=-\dfrac{52}{3}$, evaluate $\displaystyle\int_0^3-\dfrac{1}{3} x^2 d x$.

??? success "Answer"

    $\displaystyle\int_0^3-\dfrac{1}{3} x^2 d x=-3$

    **Feedback**

    First observe that

    $$
    \int_0^3-\dfrac{1}{3} x^2 d x=-\dfrac{1}{3} \int_0^3 x^2 d x=-\dfrac{1}{3}\left(\int_0^1 x^2 d x+\int_1^3 x^2 d x\right)
    $$

    by the constant multiple rule and the additivity rule.

    We are given that

    $$
    \int_0^1-6 x^2 d x=-6 \int_0^1 x^2 d x=-2
    $$

    and so

    $$
    \int_0^1 x^2 d x=\dfrac{1}{3}
    $$

    Similarly,

    $$
    \int_1^3-2 x^2 d x=-2 \int_1^3 x^2 d x=-\dfrac{52}{3}
    $$

    implies that

    $$
    \int_1^3 x^2 d x=\dfrac{26}{3}
    $$

    Therefore

    $\displaystyle\int_0^3-\dfrac{1}{3} x^2 d x=-\dfrac{1}{3}\left(\displaystyle\int_0^1 x^2 d x+\displaystyle\int_1^3 x^2 d x\right)=-\dfrac{1}{3}\left(\dfrac{1}{3}+\dfrac{26}{3}\right)=-3$

    Now we're going to finish this module with a challenge example that's going to motivate the next module on the fundamental theorem of calculus. Before we move to that. We want to make one more note about the properties of definite integrals. This is dealing with the variable of integration.

#### The Variable of Integration

Now up till now, we've only used the variable x for integration. In other words, when we write our integrals, we write $\displaystyle\int_{b}^{a} f(x)~dx$. The choice of the variable $x$ in the integral is not important.

In other words, we could rewrite this definite integral in any way we'd like using any variable, as long as the variable in the function matches the variable in the differential.

For example,

$$
\int_{a}^{b} f(x)~dx, \int_{a}^{b} f(y)~dy, \int_{a}^{b} f(t)~dt, \int_{a}^{b} f(u)~du
$$

are all different ways of writing the *same* quantity.

Each definite integral represents the computation of the area bounded by the function $f$ from $a$ to $b$.

The function, $f$, and the endpoints, $a$ and $b$, remain the same; only the variable of integration is changing.

This means that in any sketch of the area we might make, the label of the horizontal axis will change from $x$ to, say, $y$, $t$, or $u$, depending on context. And the variable that appears in our algebraic computations will, again, change from $x$ to one of the other three variables.

As we study integration, we will see that it is helpful and sometimes even necessary to be able to change from one variable to another in our integration calculations. Because of this, we will sometimes toss in different variables to help us get comfortable with this idea. So it's definitely worth looking at this example before you move on to the next module.

### Challenge Example

In the next module, we will discuss the fundamental theorem of calculus, which connects the two branches: differential calculus and integral calculus. Any discussion of the fundamental theorem of calculus starts with the notion of taking the derivative of an integral.

Here, we discuss an example to help motivate this result due to Newton and Leibniz.

**Try the following exercise:**\
Pick your favourite continuous function $f(x)$ over some closed interval $[a,b]$.

For this example, we will use the function $f(x) = \frac{1}{x}\sin(7x)$ over $[1,2]$, but the choice doesn't really matter!

Choose any $x$ value satisfying $1\leq x \leq 2$.

Draw a vertical line at $x=a$ and at your value of $x$ and colour in the region bounded by $f(x)$, the $x$-axis and your two vertical lines.

Observe that if you select a different $x$ value, then the shaded region will be different.

Here are some examples for $x=1.1,~1.2,~ \ldots~,~ 1.9,~2$.

![The area between a function and the x-axis progressing from 1 to 2.](../../../assets/cemc/calculus-and-vectors/eb0881cc-challenge_1.gif)

For a fixed $x$, we can represent the corresponding shaded region using a definite integral.

Here we need to be a bit careful with notation.

We are using $x$ twice, once to represent the point between $1$ and $2$ that we fix, and once to represent the variable in the function $f(x)$.

To get around this, we will think of $f$ being a function of a “new” variable $t$.

So we have the function $f(t) = \frac{1}{t} \sin(7t)$ from $t=1$ to $t=2$.

Now if we fix $1\leq x \leq 2$, the corresponding shaded region is the region bounded by the curve $y=f(t)$ and the $x$-axis from $t=1$ to $t=x$.

In other words, the shaded region is the value of the definite integral

$$
\int_{1}^{x} f(t) ~dt
$$

But, this definite integral is a function of $x$!

Let's call this function $F$.

Then, for each $1\leq x \leq 2$ we have

$$
F(x) = \int_{1}^{x} f(t) ~dt = \textit{Net area of the shaded region from } t=1 \textit{to } t=x
$$

**Question:** What is the derivative of the function $F(x)$?

Recall the formal definition of the derivative

$$
\displaystyle F'(x) = \lim_{h \rightarrow 0} \frac{F(x+h) - F(x)}{h}
$$

The denominator of this fraction is the horizontal change in $x$, which we will denote by $\Delta x$; the numerator is the corresponding change in the function $F$ from $x$ to $x+h$, which we will denote by $\Delta F$.

In this new notation our equation becomes

$$
F'(x) = \lim_{\Delta x \rightarrow 0} \frac{\Delta F}{\Delta x}
$$

Let's see what these quantities look like in a picture.

![Drawing thinner and thinner areas between 1.1 and 1.1+Delta x.](../../../assets/cemc/calculus-and-vectors/bf477b5f-challenge_2.gif)

This is a graph to help represent the value of $F'(1.1)$, but the same method works for $F'(x)$ for any $x$ in the interval $(1,2)$.

We have vertical lines at $x=1$ and $x=1.1$, the value $F(1.1)$ is the area of the dark shaded region (from $x=1$ to $x=1.1$), the value $\Delta F$ is the area of the light shaded strip, and the value $\Delta x$ is the base of the light shaded strip.

What is happening to the quantity $\dfrac{\Delta F}{\Delta x}$ as $\Delta x \rightarrow 0$?

If $\Delta x$ is *small enough* then the light shaded region, $\Delta F$, is essentially the area of a rectangle.

$$
\Delta F \approx base \times height \approx \Delta x \times f(x)
$$

We conclude that $\displaystyle \frac{\Delta F}{\Delta x} \approx f(x)$ for *small* $\Delta x$, and so our guess is that

$$
\displaystyle \lim_{\Delta x \rightarrow 0} \frac{\Delta F}{\Delta x}= f(x)
$$

Let's see what is happening numerically with our example.

| $\Delta x$ | $\Delta F$ | $\Delta F / \Delta x$ |
| --- | --- | --- |
| $0.05$ | $\displaystyle \int_{1.1}^{1.15} f(x)~dx = 0.4421662986$ | $0.{\color{NavyBlue}8}843325972$ |
| $0.04$ | $\displaystyle \int_{1.1}^{1.14} f(x)~dx = 0.03559761280$ | $0.{\color{NavyBlue}8}899403200$ |
| $0.03$ | $\displaystyle \int_{1.1}^{1.3} f(x)~dx = 0.02682520321$ | $0.{\color{NavyBlue}89}41734402$ |
| $0.02$ | $\displaystyle \int_{1.1}^{1.12} f(x)~dx = 0.01794002380$ | $0.{\color{NavyBlue}89}70011900$ |
| $0.01$ | $\displaystyle \int_{1.1}^{1.11} f(x)~dx = 0.008983962260$ | $0.{\color{NavyBlue}8983}962260$ |

Note that $f(1.1)=\color{NavyBlue}0.8983347581$.

It looks like $\dfrac{\Delta F}{\Delta x} \rightarrow f(1.1)$ as $\Delta x \rightarrow 0$.

Do you believe that $F'(x) = \displaystyle \lim_{\Delta x \rightarrow 0} \frac{\Delta F}{\Delta x}= f(x)$?

In other words, do you believe that $\displaystyle F(x) = \int_{1}^{x} f(t) ~dt$ is an antiderivative of $f(x)$?

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |
| Lesson Part 4: Check Your Understanding C | Question 03 |

## Review

### Question 01

Given that $\displaystyle\int_0^2 x^5 d x=\dfrac{32}{3}$ and $\displaystyle\int_0^2 x^4 d x=\dfrac{32}{5}$, evaluate $\displaystyle\int_0^2\left(-2 x^5+6 x^4\right) d x$.

??? success "Answer"

    $\displaystyle\int_0^2\left(-2 x^5+6 x^4\right) d x=\dfrac{256}{15}$

    **Feedback**

    We evaluate the given integral using the properties of definite integrals:

    $$
    \begin{align*} \int_0^2\left(-2 x^5+6 x^4\right) d x & =\int_0^2-2 x^5 d x+\int_0^2 6 x^4 d x \quad \text { by the sum rule } \\ & =-2 \int_0^2 x^5 d x+6 \int_0^2 x^4 d x \quad \text { by the constant multiple rule } \\ & =-2\left(\dfrac{32}{3}\right)+6\left(\dfrac{32}{5}\right) \quad \text { substituting the given values } \\ & =\dfrac{256}{15} \end{align*}
    $$

### Question 02

Given that $\displaystyle\int_0^\pi \sin (x) d x=2$ and $\displaystyle\int_\pi^0 \cos (x) d x=0$, evaluate $\displaystyle\int_0^\pi(2 \sin (x)+2 \cos (x)) d x$.

??? success "Answer"

    $\displaystyle\int_0^\pi(2 \sin (x)+2 \cos (x)) d x=4$

    **Feedback**

    We evaluate the given integral using the properties of definite integrals.

    $$
    \begin{align*} \int_0^\pi(2 \sin (x)+2 \cos (x)) d x & =\int_0^\pi 2 \sin (x) d x+\int_0^\pi 2 \cos (x) d x \quad \text { by the sum rule } \\ & =2 \int_0^\pi \sin (x) d x+2 \int_0^\pi \cos (x) d x \quad\text { by the constant multiple rule } \\ & =2 \int_0^\pi \sin (x) d x-2 \int_\pi^0 \cos (x) d x \quad\text { by the order of integration rule } \\ & =2 \cdot(2)-2 \cdot(0) \quad\text { substituting the given values } \\ & =4 \end{align*}
    $$

### Question 03

Given that $\displaystyle\int_0^1-6 x^2 d x=-2$ and $\displaystyle\int_1^3-2 x^2 d x=-\dfrac{52}{3}$, evaluate $\displaystyle\int_0^3-\dfrac{1}{3} x^2 d x$.

??? success "Answer"

    $\displaystyle\int_0^3-\dfrac{1}{3} x^2 d x=-3$

    **Feedback**

    First observe that

    $$
    \int_0^3-\dfrac{1}{3} x^2 d x=-\dfrac{1}{3} \int_0^3 x^2 d x=-\dfrac{1}{3}\left(\int_0^1 x^2 d x+\int_1^3 x^2 d x\right)
    $$

    by the constant multiple rule and the additivity rule.

    We are given that

    $$
    \int_0^1-6 x^2 d x=-6 \int_0^1 x^2 d x=-2
    $$

    and so

    $$
    \int_0^1 x^2 d x=\dfrac{1}{3}
    $$

    Similarly,

    $$
    \int_1^3-2 x^2 d x=-2 \int_1^3 x^2 d x=-\dfrac{52}{3}
    $$

    implies that

    $$
    \int_1^3 x^2 d x=\dfrac{26}{3}
    $$

    Therefore

    $$
    \int_0^3-\dfrac{1}{3} x^2 d x=-\dfrac{1}{3}\left(\int_0^1 x^2 d x+\int_1^3 x^2 d x\right)=-\dfrac{1}{3}\left(\dfrac{1}{3}+\dfrac{26}{3}\right)=-3
    $$

## Exercises

1.  Write the following expressions as a single integral of the form $\displaystyle \int_{a}^{b} g(x)~dx$ for some function $g(x)$ and some interval $[a,b]$.

    <!-- -->

    a.  $\displaystyle \int_{0}^{1} (x+1)~ dx + \int_{1}^{3} (x+1) ~dx$
    b.  $\displaystyle \int_{1}^{3}\cos(x)~dx + 3 \int_{1}^{2} \sin(x)~dx+ \int_{3}^{1} \cos(x)~dx$
    c.  $\displaystyle \int_{-1}^{1} 3x^{3}~dx + \int_{-1}^{1} x~dx + \int_{-1}^{1} \frac{1}{2}(x+3x^{3})~dx$

2.  Express the following sums as a single definite integral $\displaystyle \int_{a}^{b} g(x)~dx$ for some function $g(x)$ and some interval $[a,b]$. If this cannot be done, then simplify the expression as much as possible.

    <!-- -->

    a.  $\displaystyle \int_{0}^{1} f(x)~dx + \int_{-1}^{0} f(x)~dx + \int_{1}^{-1} \frac{1}{3}f(x)~dx$
    b.  $\displaystyle \int_{2}^{4} f(x)~dx + \int_{0}^{2} 4 f(x)~dx - \int_{3}^{4} f(x)~dx + \int_{3}^{3} \pi f(x)~dx$
    c.  $- \displaystyle \int_{3}^{4} f(x)~dx + \int_{7}^{4} 5 f(x)~dx + \int_{3}^{7} f(x)~dx$

3.  Given that $\displaystyle \int_{-1}^{1} x^{4}~dx = \dfrac{2}{5}$ and $\displaystyle \int_{-1}^{1} x^{2}~dx = \dfrac{2}{3}$, evaluate the following integrals.

    <!-- -->

    a.  $\displaystyle \int_{-1}^{1} 2 x^{4}~dx$
    b.  $\displaystyle \int_{-1}^{1} (4x^{2} +10 x^{4})~dx$
    c.  $\displaystyle \int_{-1}^{1} (5x^{4} - 3x^{2})~dx$

4.  Given that $\displaystyle \int_{0}^{1} x^{2}~dx = \frac{1}{3}$, $\displaystyle \int_{0}^{2} 3x^{2} ~dx= 8$, and $\displaystyle \int_{0}^{1} e^{x}~dx = e-1$, evaluate the following definite integrals.

    <!-- -->

    a.  $\displaystyle \int_{1}^{0} 2e^{x} ~dx$
    b.  $\displaystyle \int_{0}^{2} -4 x^{2} ~dx$
    c.  $\displaystyle \int_{0}^{1} (e^{x} + \pi x^{2}) ~dx$
    d.  $\displaystyle \int_{1}^{2} x^{2} ~dx$
    e.  $\displaystyle \int_{0}^{1} (e^{x+1} + 2x^{2}) ~dx$

5.  Prove the following two equalities using limits of Riemann sums.

    $$
    \begin{align*} \displaystyle \int_{0}^{1} 5 x^{2} ~dx & = 5 \displaystyle \int_{0}^{1} x^{2}~dx \tag{1} \\ \displaystyle \int_{0}^{1} -3 x^{2} ~dx & = -3 \displaystyle \int_{0}^{1} x^{2}~dx \tag{2} \end{align*}
    $$

    More generally, can you prove, using limits of Reimann sums, that $\displaystyle\int_{a}^{b} k f(x)~dx = k \int_{a}^{b} f(x) dx$ for any integrable function $f(x)$ over $\left[a,b\right]$?

6.  Let $a$ and $b$ satisfy $0 \leq a \lt b$. Prove the following equality using the net area interpretation of the definite integral.

    $\displaystyle \int_{a}^{b} kx ~dx = k \displaystyle \int_{a}^{b} x~dx$ for all $k \in \mathbb{R}$

    Hint: Consider the three cases $k \gt 0$, $k=0$, and $k \lt 0$ separately.

7.  Prove the same equality from Question 6 for $a$ and $b$ satisfying $a \lt 0 \lt b$.

8.  Consider the following property of definite integrals:

    If $f(x) \leq g(x)$ for all $x$ in the interval $[a, b]$, then

    $$
    \displaystyle \int^{b}_{a} f(x)~dx \leq \int^{b}_{a} g(x)~dx
    $$

    <!-- -->

    a.  Use this property to show that if $m \leq f(x) \leq M$ for all $x$ in the interval $[a, b]$, then

        $$
        m(b - a) \leq \int^{b}_{a} f(x) ~dx \leq M(b - a)
        $$

    b.  Suppose that $1 \leq f(x) \leq 2$ for all $x \in [-2, 2]$. Verify the conclusion from part a) for this specific case, using an area interpretation of the three quantities in the inequality.

    c.  Use part a) to justify the following inequality:

        $$
        \frac{\pi}{2} \leq \int^{\frac{\pi}{2}}_{0} \left( \cos^3{(x)} + 1 \right)~dx \leq \pi
        $$

??? success "Answers"

    1.  <!-- -->

        a.  $\displaystyle \int_{0}^{3} (x+1) ~dx$
        b.  $\displaystyle \int_{1}^{2} 3 \sin(x) ~dx$
        c.  $\displaystyle \int_{-1}^{1} \frac{3}{2}\left(x+3x^{3}\right)~dx$

    2.  <!-- -->

        a.  $g(x) = \dfrac{2}{3}f(x)$, $a=-1$, and $b=1$
        b.  $\displaystyle \int_{2}^{3} f(x)~dx + \int_{0}^{2} 4f(x)~dx$, or $g(x) = \left\{\begin{array}{ll}4f(x) & \text{if } 0 \leq x \leq 2 \\ f(x) & \text{if } 2 \lt x \leq 3\end{array}\right.$, $a = 0$, and $b = 3$ (if we allow for piecewise functions)
        c.  $g(x) =-4f(x)$, $a=4$, and $b=7$

    3.  <!-- -->

        a.  $\frac{4}{5}$
        b.  $\frac{20}{3}$
        c.  $0$

    4.  <!-- -->

        a.  $2 - 2e$
        b.  $-\dfrac{32}{3}$
        c.  $(e-1) + \frac{\pi}{3}$
        d.  $\dfrac{7}{3}$
        e.  $e^{2}-e + \frac{2}{3}$

    5.  Proof.

    6.  Proof; see solutions.

    7.  Proof.

    8.  <!-- -->

        a.  Proof; see solutions.
        b.  Proof; see solutions.
        c.  Proof; see solutions.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\begin{aligned} \displaystyle \int_{0}^{1} f(x)~dx + \int_{-1}^{0} f(x)~dx + \int_{1}^{-1} \frac{1}{3}f(x)~dx & = \int_{-1}^{1} f(x)~dx + \int_{1}^{-1} \frac{1}{3}f(x) ~dx & \text{additivity}\\ & = \int_{-1}^{1} f(x)~dx - \int_{-1}^{1} \frac{1}{3}f(x) ~dx& \text{order of integration} \\ & = \int_{-1}^{1} \left(f(x) - \frac{1}{3} f(x)\right)~dx & \text{difference of functions} \\ & = \int_{-1}^{1} \frac{2}{3} f(x)~dx \end{aligned}$\
            So $g(x) = \dfrac{2}{3}f(x)$, $a=-1$, and $b=1$.

        b.  $\begin{aligned} \displaystyle \int_{2}^{4} f(x)~dx &+ \int_{0}^{2} 4 f(x)~dx - \int_{3}^{4} f(x)~dx + \displaystyle \int_{3}^{3} \pi f(x)~dx & \\ & = \int_{2}^{4} f(x)~dx +\int_{0}^{2} 4 f(x)~dx -\int_{3}^{4} f(x)~dx + 0 & \text{zero rule} \\ & = \left( \int_{2}^{3} f(x)~dx + \int_{3}^{4} f(x)~dx\right) +\int_{0}^{2} 4 f(x)~dx -\int_{3}^{4} f(x)~dx & \text{additivity} \\ &= \int_{2}^{3} f(x)~dx + \int_{0}^{2} 4 f(x)~dx \end{aligned}$

            We cannot combine these two integrals using the additivity rule as $f(x) \neq 4f(x)$ in general. Therefore, our final answer is $\displaystyle \int_{2}^{3} f(x)~dx + \int_{0}^{2} 4f(x)~dx$.

            Note that we can write this as a single integral if we use a piecewise function. Let

            $$
            g(x) = \left\{\begin{array}{ll}4f(x) & \text{if } 0 \leq x \leq 2 \\ f(x) & \text{if } 2 \leq x \leq 3\end{array}\right.
            $$

            Then we have

            $$
            \displaystyle\int_{2}^{3} f(x)~dx + \int_{0}^{2} 4f(x)~dx = \int_{0}^{3} g(x)~dx
            $$

        c.  $\begin{aligned} - \displaystyle \int_{3}^{4} f(x)~dx & + \int_{7}^{4} 5 f(x)~dx + \int_{3}^{7} f(x)~dx & \\ & = -\int_{3}^{4} f(x)~dx + \int_{7}^{4} 5 f(x)~dx + \left(\int_{3}^{4} f(x)~dx + \int_{4}^{7} f(x)~dx\right) & \text{additivity}\\ & = \int_{7}^{4} 5 f(x)~dx + \int_{4}^{7} f(x)~dx \\ & = - \int_{4}^{7} 5 f(x)~dx + \int_{4}^{7} f(x)~dx & \text{order of integration}\\ & = \int_{4}^{7} - 5f(x) ~dx + \int_{4}^{7} f(x)~dx & \text{constant multiple} \\ & = \int_{4}^{7} \left(- 5f(x) + f(x)\right) ~dx & \text{sum of functions} \\ & = \int_{4}^{7} -4f(x) ~dx \end{aligned}$\
            We can also get from line $3$ to line $5$ using a difference of functions. Here $g(x) =-4f(x)$, $a=4$, and $b=7$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \displaystyle \int_{1}^{0} 2e^{x} ~dx &= - \int_{0}^{1} 2e^{x} ~dx \\ &= -2\int_{0}^{1} e^{x} ~dx \\ &= -2(e-1) \\ &= 2-2e \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \displaystyle \int_{0}^{2} -4 x^{2} ~dx &= \int_{0}^{2} -\frac{4}{3}(3x^{2})~dx \\ &= -\frac{4}{3} \int_{0}^{2} 3x^{2} ~dx \\ &= -\frac{4}{3} (8) \\ &= -\frac{32}{3} \end{align*}
            $$

        c.  &nbsp;

            $$
            \begin{align*} \displaystyle \int_{0}^{1} \left(e^{x} + \pi x^{2}\right) ~dx &= \int_{0}^{1} e^{x}~dx + \int_{0}^{1} \pi x^{2}~dx \\ &= \int_{0}^{1} e^{x}~dx + \pi \int_{0}^{1} x^{2}~dx \\ &= (e-1) + \frac{\pi}{3} \end{align*}
            $$

        d.  &nbsp;

            $$
            \begin{align*} \displaystyle \int_{1}^{2} x^{2} ~dx &= \int_{0}^{2} x^{2} ~dx - \int_{0}^{1} x^{2} ~dx \\ &= \int_{0}^{2} \frac{1}{3} \left(3 x^{2}\right) ~dx -\int_{0}^{1} x^{2} ~dx \\ &= \frac{1}{3} \int_{1}^{2} 3x^{2}~dx -\int_{0}^{1} x^{2} ~dx \\ &= \frac{1}{3}(8)- \frac{1}{3} \\ &= \frac{7}{3} \end{align*}
            $$

        e.  &nbsp;

            $$
            \begin{align*} \displaystyle \int_{0}^{1} \left(e^{x+1} + 2x^{2}\right) ~dx &= \int_{0}^{1} e^{x+1}~dx + \int_{0}^{1} 2x^{2} ~dx \\ &= \int_{0}^{1} e \cdot e^{x}~dx + \int_{0}^{1} 2x^{2} ~dx \\ &= e \int_{0}^{1}e^{x}~dx + 2\int_{0}^{1} x^{2} ~dx \\ &= e(e-1) + 2\left(\frac{1}{3}\right) \\ &= e^{2}-e + \frac{2}{3} \end{align*}
            $$

    5.  There is no solution provided for this question.

    6.  We will use a sketch to help with the net area interpretations. The diagram only shows the case where $k \gt 1$, but the cases where $0\leq k \leq 1$ and $k \lt 0$ are similar.

        ![Graph showing area of trapezoid under y=x and above x-axis, between (a,a) and (b,b)](../../../assets/cemc/calculus-and-vectors/1a6e9edc-answer-solution6-1.png)

        $$
        \begin{align*} \int_{a}^{b} x ~dx &= \text{Area of Trapezoid} \\ &= \frac{1}{2}\underbrace{(b-a)}_{\text{height}} ( \underbrace{ a }_{\text{base}~1} + \underbrace{ b }_{\text{base}~2} ) \\ &= \frac{1}{2} \left(b^{2}-a^{2}\right) \end{align*}
        $$

        ![Graph showing are of trapezoid under y=kx and above x-axis, between (a,ka) and (b,kb)](../../../assets/cemc/calculus-and-vectors/9fba0683-answer-solution6-2.png)

        $$
        \begin{align*} \displaystyle \int_{a}^{b} kx ~dx &= \text{Area of Trapezoid} \\ &= \frac{1}{2}\underbrace{(b-a)}_{\text{height}} ( \underbrace{ ka }_{\text{base}~1} + \underbrace{ kb }_{\text{base}~2} ) \\ &= \frac{k}{2} \left(b^{2}-a^{2}\right) = k \int_{a}^{b} x ~dx \end{align*}
        $$

        Observe that the above formulas still hold if $a = 0$ and we compute the area of the corresponding triangles having areas $\frac{1}{2}(b)(b)$ and $\frac{1}{2}(b)(kb)$.

        If $0 \lt k \leq 1$ then the justification is identical to the above computation. If $k=0$ then the equality reduces to $\displaystyle \int_{a}^{b} 0 \cdot x ~dx = \int_{a}^{b} 0~dx = 0 = 0 \cdot \displaystyle \int_{a}^{b} x~dx$.

        Finally, consider the case where $k \lt 0$. For simplicity, we will write this negative constant as $-k$ for some positive number $k$. Then the graph of $y = -kx$ is simply the graph of $y=kx$ reflected in the $y$-axis. Therefore, the net area interpretation gives

        $$
        \displaystyle \int_{a}^{b} (-k) x ~dx = - \text{Area of Trapezoid} = - \frac{k}{2} \left(b^{2}-a^{2}\right) = -k \int_{a}^{b} x ~dx
        $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Suppose that $m \leq f(x) \leq M$ for all $x$ in the interval $[a, b]$. In particular, $f(x) \leq M$ for all $x$ in $[a, b]$, so by the given property,

            $$
            \int^{b}_{a} f(x) ~dx \leq \int^{b}_{a} M ~dx = M \int^{b}_{a} 1 ~dx
            $$

            by the constant multiple rule. Using a net area interpretation, the area under the constant function $1$ from $x = a$ to $x = b$ is equal to $(b - a)(1) = b - a$, so we have

            $$
            \int^{b}_{a} f(x) ~dx \leq M(b - a)
            $$

            Since $m \leq f(x)$ over $[a, b]$, a similar argument show thats

            $$
            m(b - a) \leq \int^{b}_{a} f(x) ~dx
            $$

            as well.

        b.  Suppose that $1 \leq f(x) \leq 2$ for $-2 \leq x \leq 2$. We do not know exactly what $f(x)$ looks like over the interval $[-2, 2]$, but we know the function values satisfy $1 \leq f(x) \leq 2$. One possible graph of the situation is the following:

            ![Graph of arbitrary functon f(x) with 1 ≤ f(x) ≤ 2, -2 ≤ x ≤ 2](../../../assets/cemc/calculus-and-vectors/c87f0dac-solution8b.png)

            The result from part a) can be translated into the following expression in this case:

            $$
            \begin{align*} M(b - a) &\leq \int^{b}_{a} f(x) ~dx \leq M(b - a) \\ (1)\left(2 - (-2) \right) &\leq \int^{2}_{-2} f(x) ~dx \leq (2)(2 - (-2)) \end{align*}
            $$

            The lower bound is exactly the area of the smaller rectangle in the picture. It has height equal to $1$ and base equal to $2 - (-2) = 4$. The upper bound is exactly the area of the large rectangle in the picture. It has height equal to $2$ and base equal to $2 - (-2) = 4$.

            Therefore, the above inequality is stating that the area under the curve $f(x)$ over the interval $[-2, 2]$ is at least as large as area of the smaller rectangle and no larger than the area of the larger rectangle. This fact is clear from the picture given. In fact, it will be true no matter how the function $f(x)$ is drawn, so long as $1 \leq f(x) \leq 2$ for $-2 \leq x \leq 2$.

        c.  We can put the given inequality into the form derived in part a) by setting $f(x) = \cos^3(x) + 1$. It follows that if $m \leq \cos^{3}(x) + 1 \leq M$ for $0 \leq x \leq \frac{\pi}{2}$, then

            $$
            m\left( \frac{\pi}{2} \right) \leq \int^{\frac{\pi}{2}}_{0} \left( \cos^{3}(x) + 1 \right) ~ dx \leq M \left( \frac{\pi}{2} \right)
            $$

            The desired inequality will follow if it can be shown that $1 \leq \cos^{3}(x) + 1 \leq 2$ for $0 \leq x \leq \frac{\pi}{2}$ (that is, letting $m = 1$ and $M = 2$).

            Since $-1 \leq \cos(x) \leq 1$, then $-1 \leq \cos^{3}(x) \leq 1$ and so $0 \leq \cos^{3}(x) \leq 2$. Note that $\cos(x)$ is strictly decreasing over the interval $0 \lt x \lt \frac{\pi}{2}$. It follows that $\cos^{3}(x) + 1$ is also decreasing on this interval. Therefore, the absolute maximum of $\cos^{3}(x) + 1$ over the interval $0 \leq x \leq \frac{\pi}{2}$ must occur at $x = 0$, and the absolute minimum must occur at $x = \frac{\pi}{2}$.

            Evaluating the maximum and minimum values, $\cos^{3}(0) + 1 = 1 + 1 = 2$ and $\cos^{3}\left( \frac{\pi}{2} \right) + 1 = 0 + 1 = 1$. Therefore, we have $1 \leq \cos^{3}(x) + 1 \leq 2$ for $0 \leq x \leq \frac{\pi}{2}$, and the result follows.
