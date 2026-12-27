---
title: "The Fundamental Theorem of Calculus"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/85"
course: "Calculus and Vectors"
---

# The Fundamental Theorem of Calculus

## Lesson Part 1

The Fundamental Theorem of Calculus has been advertised as this theorem that connects the two branches of calculus that we've now seen. We've seen the branch of differential calculus, and in this unit, we've seen integral calculus.

### In This Module

<!-- -->

-   We will discuss the fundamental theorem of calculus, a theorem connecting the process of integration with the process of differentiation.
-   As a result of this theorem, we will gain a powerful tool for evaluating definite integrals very easily, without considering Riemann sums or even net areas.

### The Fundamental Theorem, Part 1

As we have seen, differential calculus is the calculus used for finding slopes of tangent lines while integral calculus is the calculus for finding areas under curves.

When stated in this theoretical way, these two branches of calculus do not seem to have any obvious connection; however, if you recall the physical interpretations of these two problems, how these were actually motivated, you may suspect that there is indeed a link.

Differential calculus was motivated as a means to solve problems about instantaneous velocities and integral calculus was introduced as a method for calculating distances.

So these are different quantities, but the underlying functions are fundamentally related since the velocity function is the derivative of the position function. So now we're going to see how they are formally linked.

Let's revisit the final problem from the previous module. If you didn't have a look at the final challenge example, then now would be a good point to go back and have a look at that.

Given a function $f(t)$, continuous over some interval $[a,b]$, consider the area function $F(x)$ defined by

$$
F(x) = \displaystyle\int_{a}^{x} f(t)~dt, \ a\leq x\leq b
$$

Now, here we have a formal description of this function. Let's think about what this really means and convince ourselves it's actually a function of $x$.

So for any $x$, what is this integral computing? Well, it's computing the integral from $a$ to that point $x$ of our function $F$, with respect to $t$.

The value $F(x)$ is the net area between the curve $y=f(t)$ and the $t$-axis from $t=a$ to $t=x$, so $F$ is indeed a function of the variable $x$.

If we fix a number $x=c$ in the interval $[a,b]$, then we have $F(c) =\displaystyle \int_{a}^{c} f(t)~dt$, which is a real number equal to the net area from $t=a$ to $t=c$.

The first part of the fundamental theorem states that $F'(x) = f(x)$.

Here is a formal statement of part one of the theorem.

The Fundamental Theorem of Calculus, Part 1

If $f$ is continuous on the interval $[a,b]$, then the function defined by

$$
F(x) =\displaystyle \int_{a}^{x} f(t)~dt, \ a\leq x\leq b
$$

is continuous on $[a,b]$, differentiable on $(a,b)$, and $F'(x) = f(x)$.

##### Remarks

<!-- -->

1.  We call our area function “$F$” to match the symbol we used when we introduced antiderivatives. This is because our function $F(x) =\displaystyle \int_{a}^{x} f(t)~dt$ is an antiderivative of $f(x)$.

2.  This theorem asserts that every continuous function has an antiderivative.

    More precisely, if $f$ is continuous on some closed interval, $[a, b]$, then it has an antiderivative on the open interval, $(a, b)$.

    In this course, we'll not concern ourselves too much with the domain of antiderivatives and where they exist. But it may come up from time to time. So for now, let's just think about it a little informally in this way: If you have a continuous function, then it must have an antiderivative, and the antiderivative will have essentially the same domain as the original function, which is really the best we can hope for. So we might miss out on some endpoints here, but we'll get an antiderivative that's defined, essentially, in the same places as our original continuous function.

    So let's think back, way back, to our first discussion of antiderivatives where we found antiderivatives for many polynomial functions and various other functions. For example, to remind you, we would find that an antiderivative of, say, $f(x) = 2x$ is the function $x^2$. So here, our original function, $f$, is continuous everywhere, and so is the antiderivative, $x^2$.

    In fact, if $f$ was any polynomial, then any antiderivative of $f$ that we saw was also a polynomial. So how does this area function, this new looking antiderivative, fit in here? It certainly doesn't look like a familiar function, and doesn't seem to have a very useful formula, at least not compared to a polynomial formula. So this is something to think about as we continue our discussions.

3.  We can rewrite the statement $F'(x) = f(x)$ using Leibniz notation to get the following:

    $$
    \displaystyle \dfrac{d}{dx} \int_{a}^{x} f(t)~dt = f(x)
    $$

    This shows the connection between integration and differentiation.

    This equation says that if we first integrate $f$ and then differentiate the result, then we get back to the original function $f$. So in some sense, these two operations are undoing each other.

4.  We will omit a proof of the theorem, but the challenge problem from the previous module provides some intuition for why this theorem is true. We will instead explore some examples.

## Lesson Part 2

So now let's convince ourselves that this theorem works, at least in a simple example.

### Examples

#### Example 1

Consider the function $f(x) = x$ over the interval $[0,10]$.

$f(x)$ is continuous, so we can define our area function, $F(x)$.

Let $F(x) =\displaystyle \int_{0}^{x} f(t)~dt = \int_0^x t~dt$ be defined for $0 \leq x \leq 10$.

Here, we can actually get a nice formula for the function $F(x)$. Recall that for any interval $[a,b]$ we have the formula

$$
\int_{a}^{b} t~dt = \dfrac{b^{2}-a^{2}}{2}
$$

We've done this before. We would have just had the variable $x$ instead of the variable $t$.

If we let $a=0$ and $b = x$, then we have $\displaystyle \int_{0}^{x} t~dt = \dfrac{x^{2}-(0)^{2}}{2} = \dfrac{x^{2}}{2}$ and hence $F(x)=\displaystyle \int_0^x t~dt = \dfrac{x^{2}}{2}$.

So what does this mean?

Well, remember that $F(x)$ is actually computing the area bounded by $f$ and the $x$-axis over the interval from $0$ to $x$. So if we plug in some number $c$ into our function $F$, then $F(c)$ is going to be the area between $f(x)$ and the $x$-axis over the interval from $0$ to $c$. And its value is just $\dfrac{c^2}{2}$. So we've done examples like this before, but it's a good idea to look at that and convince yourself that that computation makes sense, and that is indeed the area.

Now let's look at the fundamental theorem. It claims that this area of the function is continuous on the closed interval $[0, 10]$. And it's differentiable on the open interval $(0, 10)$.

This function is indeed continuous on $[0,10]$ and differentiable on $(0,10)$ and

$$
\begin{align*} F'(x) &= \frac{1}{2}(2x) \\ &= x \\ &= f(x) \end{align*}
$$

And the most important part of the theorem here, $F'(x) = f(x)$. So the fundamental theorem, part one, holds in this case.

##### Remark

Notice that the function $F(x) = \dfrac{x^{2}}{2}$ is actually continuous and differentiable everywhere, not just on the intervals $[0,10]$ and $(0,10)$ respectively.

The statement of the theorem should be interpreted as “If $f$ is continuous on $[a,b]$, then $F$ is guaranteed to also be continuous on $[a,b]$ and differentiable on $(a,b)$.”

The function $f$ might be continuous on a larger interval to start with, and $F$ may be continuous also on a larger interval and differentiable on a larger interval.

So now let's look at an example that actually applies this fundamental theorem.

### Check Your Understanding A

#### Question

Let $F(x)=\displaystyle\int_0^x f(t) d t$ where $f(t)$ is the function whose graph is shown.

![A line graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/6cb37fa3-Fundamental-Theorem-of-Calculus-quiz01-img1.png)

**Image description:** A line graph $y=f(t)$ passing through the points $(0,1)$, $(2,0)$, $(5,1)$, $(6,0)$, and $(7,-3)$.

Determine the values $F(2)$, $F(5)$, $F(6)$, and $F(7)$.

Find the exact values.

??? success "Answer"

    $F(2)=1$, $F(5)=2.5$, $F(6)=3$, and $F(7)=1.5$

    **Feedback**

    The function $F(x)=\displaystyle\int_0^x f(t) d t$ computes the net area between the curve $y=f(t)$ and the $t$-axis from $t=0$ to $t=x$.

    ![Area under a graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/78381467-Fundamental-Theorem-of-Calculus-quiz01-img2.png)

    **Image description:** Areas bounded by $x$-axis and the line graph $y=f(t)$ passing through the points $(0,1)$, $(2,0)$, $(5,1)$, $(6,0)$, and $(7,-3)$. The areas consists of four triangles, each defined via three coordinate points as follows: area $A_1$ by $(0,0)$,$(0,1)$, and $(2,0)$; area $A_2$ by $(2,0)$,$(5,1)$, and $(5,0)$; area $A_3$ by $(5,0)$,$(5,1)$, and $(6,0)$; and area $A_4$ by $(6,0)$,$(7,0)$, and $(7,-3)$. The first three triangles have positive areas and the last triangle has a negative area.

    $$
    \begin{align*} F(2)&=\int_0^2 f(t) d t=A_1=\dfrac{1}{2}(1)(2)=1 \\ F(5)&=\int_0^5 f(t) d t=A_1+A_2=1+\dfrac{1}{2}(1)(3)=2.5 \\ F(6)&=\int_0^6 f(t) d t=A_1+A_2+A_3=2.5+\dfrac{1}{2}(1)(1)=3 \\ F(7)&=\int_0^7 f(t) d t=A_1+A_2+A_3-A_4=3-\dfrac{1}{2}(3)(1)=1.5 \end{align*}
    $$

#### Example 2

Find the derivative of the functions

<!-- -->

a.  $g(x) =\displaystyle \int_{2}^{x} \left(t^{2} + \sin(t)\right)~dt$ and
b.  $h(x)=\displaystyle \int_{2}^{x^{2}} \left(t^{2} + \sin(t)\right)~dt$.

Recall: If $F(x) =\displaystyle \int_a^x f(t)~dt$, then $F'(x)=f(x)$.

So they're basically the same function except for the upper limits are different. Notice, both upper limits are functions at $x$.

##### Solution—Part A

We want to apply part one of the theorem to find these derivatives.

Let $f(t) = t^{2} + \sin(t)$.

Then, $f(t)$ is continuous over any interval $[a,b]$ and $g(x)$ is in the exact form of part 1 of the fundamental theorem: $g(x)=\displaystyle \int_2^x f(t)~dt$ with $a=2$.

Therefore,

$$
g'(x) = f(x) = x^{2} + \sin(x)
$$

##### Solution—Part B

The function $h(x)$ is not in the correct form to apply our theorem as the upper limit of integration is $x^{2}$, not $x$.

We need to rewrite our integral to match the theorem and to do so, we will use a change of variables with $u=x^{2}$.

Now, we can rewrite our function as $h(u) =\displaystyle \int_{2}^{u} \Big(t^{2} + \sin(t)\Big)~dt$, remembering that $u$ is a function of $x$, so $h$ is still a function of $x$.

To differentiate $h(x)$, we will need to use the chain rule along with the fundamental theorem.

We have $h(u(x))$. By the chain rule $\dfrac{d}{dx}\Big(h(u(x))\Big) = \dfrac{d}{du}\Big(h(u)\Big) \cdot \dfrac{d}{dx}\Big(u(x)\Big)$.

So now let's plug in all of the functions that we have and see what this gives us.

$$
\begin{align*} \dfrac{d}{dx}\left ( \displaystyle \int_{2}^{x^{2}} \Big(t^{2} + \sin(t)\Big)~dt\right) &=\dfrac{d}{du}\left[\displaystyle \int_{2}^{u} \Big(t^{2} + \sin(t)\Big)dt\right] \cdot \dfrac{d}{dx}\Big(x^{2}\Big) \\ &= \underbrace{\left(u^{2} + \sin(u)\right)}_{\text{by part A}} (2x) \\ &= \left((x^{2})^{2} + \sin(x^{2})\right)\left(2x\right) \\ &= 2x^{5} + 2x\sin(x^{2}) \end{align*}
$$

## Lesson Part 3

### The Fundamental Theorem, Part 2

The second part of the fundamental theorem of calculus follows quite quickly from the first part. So if you remember back to the first module, we introduced antiderivatives, and I'm sure it's been haunting you ever since, trying to figure out why this idea of an antiderivative, which clearly comes from differential calculus, is appearing in the unit we called Integral Calculus. Well, lucky, this is the moment where it's all going to make sense.

Informally speaking, it states that if we know an antiderivative $F$ of a function $f$, then we can evaluate a definite integral of $f$ using only information about $F$ without using limits of Riemann sums or considering net areas.

The Fundamental Theorem of Calculus, Part 2

If $f$ is continuous on $[a,b]$ and $F$ is any antiderivative of $f$, then

$$
\int_{a}^{b} f(t)~dt = F(b) - F(a)
$$

So let's take a second to think about what this theorem is saying.

Well, the object on the left is a definite integral, so what's the net area between $f$ and the $x$-axis over the interval from $a$ to $b$? And this theorem is telling us that this antiderivative function is encompassing all of this information, and we only need to know information about what the value is of this capital $F$ at the two endpoints.

Let's write down a proof of this theorem.

#### Proof

Let $G(x) =\displaystyle \int_{a}^{x} f(t)~dt$.

From the fundamental theorem of calculus, part 1, we have $G'(x) = f(x)$.

That is, $G$ is an antiderivative of $f$.

Recall that if $F(x)$ is any other antiderivative of $f(x)$, then $F(x) = G(x) + c$ for some constant $c$.

Let's start with the right hand side of the equality in the theorem and work our way to the expression on the left hand side.

$$
\begin{align*} F(b) - F(a) &=\Big[G(b)+c\Big] - \Big[G(a)+c\Big] &\text{as } F= G+c \\ &= G(b) - G(a) \\ &=\displaystyle \int_{a}^{b} f(t)~dt - \int_{a}^{a} f(t)~dt &\text{by the definition of } G \\ &=\displaystyle \int_{a}^{b} f(t)~dt - 0 &\text{by the zero rule} \\ &=\displaystyle \int_{a}^{b} f(t)~dt \end{align*}
$$

This is the left hand side of our equation, completing our proof of the theorem.

#### Remarks

<!-- -->

1.  The proof of part 1 (which was omitted from the lesson) requires most of the effort and contains the main observation connecting the two branches of calculus: the area function $F(x) =\displaystyle \int_{a}^{x}f(t)~dt$ is an antiderivative of $f$. Most applications of the fundamental theorem will use part 2.
2.  Using part 2, we can now evaluate definite integrals without computing rectangular approximations, without limits, and often using only one line of computation. All that we require is the ability to find an antiderivative of the integrand $f$.

## Lesson Part 4

### Examples

Going back to our first example, motivating integral calculus was dealing with computing total distances.

#### Example 3

Recall that if the position of a particle at time $t$ is given by the function $s(t)$, then the velocity of the particle is $v(t) = s'(t)$.

In other words, the position function is an antiderivative of the velocity function.

So by part 2 of the fundamental theorem,

$$
\int_{a}^{b} v(t)~dt = s(b) - s(a)
$$

Assuming we have $v(t) \geq 0$ over the interval $[a,b]$, the left hand side of the equation is the area under the velocity curve over $[a,b]$ and the right hand side is the total distance traveled from $t = a$ to $t = b$.

This is a formal justification of what we intuitively believed to be true when we first began our discussion about finding distances traveled given a varying (positive) velocity.

We have a similar physical interpretation if $v(t)$ also takes on negative values over the interval, but we will leave that discussion until the next unit. For now, let's evaluate some definite integrals using our fundamental theorem, part two.

Here we will see three simple integrals that we've seen before and have computed using limits of Riemann sums or area interpretations.

#### Example 4 — Part A

Evaluate $\displaystyle \int_{0}^{1} x^{2}~dx$ using the fundamental theorem, part 2.

??? success "Solution"

    From part 2 of the fundamental theorem, we have that $\displaystyle \int_{0}^{1} x^{2}~dx = F(1) - F(0)$, where $F$ is any antiderivative of $f(x) = x^{2}$.

    Recall, from the module on antiderivatives, that one antiderivative of $f(x)=x^2$ is $F(x) = \dfrac{1}{3}x^{3}$.

    We have $F(1) = \dfrac{1}{3} (1)^{3} = \dfrac{1}{3}$ and $F(0) = 0$ and therefore,

    $$
    \begin{align*} \int_{0}^{1} x^{2} dx &= F(1) - F(0) \\ &= \dfrac{1}{3} - 0 \\ &= \dfrac{1}{3} \end{align*}
    $$

    Now, go back to Computing Areas where you were originally asked to find this area using limits of rectangular approximations and compare the length of these solutions.

##### Notation

When evaluating definite integrals, we often use the following notation to simplify our computations.

We take the antiderivative, $F(x)$, and enclose it in square brackets, $[F(x)]$, and on the right side square bracket, we attach the upper limit $b$ on top and the lower limit $a$ on the bottom, $\Bigr[ F(x) \Bigr]^{b}_{a}$, to denote $F(b)-F(a)$.

Sometimes this is also written with simply a vertical line to the right of $F$, $F(x) \Bigr\vert^{b}_{a}$, to denote $F(b)-F(a)$.

This will allow us to organize our solutions onto one line.

To be consistent, we will use the notation $\Bigr[ F(x) \Bigr]^{b}_{a}$ throughout the unit.

For example, we will write

$$
\begin{align*} \displaystyle \int_{0}^{1} x^{2}~dx &= \left[\dfrac{1}{3}x^{3}\right]^{1}_{0} \\ &= \dfrac{1}{3}(1)^{3} - \dfrac{1}{3}(0)^{3} \\ &= \dfrac{1}{3} \end{align*}
$$

#### Example 4 — Part B

Evaluate $\displaystyle \int_{1}^{2} e^{x}~dx$ using the fundamental theorem, part 2.

??? success "Solution"

    Since $\dfrac{d}{dx}\Big(e^x\Big) =e^x$, an antiderivative of $f(x)=e^{x}$ is $F(x)=e^{x}$. By part 2, we have

    $$
    \begin{align*} \displaystyle \int_{1}^{2} e^{x}~dx &= \Bigr[e^{x}\Bigr]^{2}_{1} \\ &= e^{2} - e^{1} \\ &= e^{2} - e \end{align*}
    $$

    If you remember, this was our challenge example at the end of Sigma Notation and Riemann Sums. Our first solution involved Riemann sums, limits, geometric series and l'Hospital's rule.

    Hopefully, this gives you a good appreciation for how strong this theorem really is.

#### Example 4 — Part C

Evaluate $\displaystyle \int_{a}^{b} x~dx$ using the fundamental theorem, part 2.

??? success "Solution"

    This is our third time seeing this example in different contexts: as a limit of Riemann sums, as a net area between a curve and the $x$-axis, and now using the fundamental theorem.

    Again, our function is x, so we need to look for an antiderivative of that function.

    As $\dfrac{1}{2}x^{2}$ is an antiderivative of $x$, we have

    $$
    \begin{align*} \displaystyle \int_{a}^{b} x~dx &= \left[\dfrac{1}{2} x^{2} \right]^{b}_{a} \\ &= \dfrac{1}{2} b^{2} - \dfrac{1}{2} a^{2} \\ &= \dfrac{b^{2} - a^{2}}{2} \end{align*}
    $$

    Now, notice this matches our answer from the two previous times we computed this integral.

### Check Your Understanding B

#### Question

Evaluate the definite integral $\displaystyle\int_{-3}^2 x^2 d x$ using the fundamental theorem of calculus, part 2.

??? success "Answer"

    $\displaystyle\int_{-3}^2 x^2 d x=\dfrac{35}{3}$

    **Feedback**

    By the power rule,

    $$
    \int x^2 d x=\dfrac{x^{2+1}}{2+1}+c=\dfrac{x^3}{3}+c .
    $$

    and therefore one antiderivative of $f(x)=x^2$ is $F(x)=\dfrac{x^3}{3}$.

    By the fundamental theorem of calculus, part 2 , we have

    $$
    \begin{align*} \int_{-3}^2 x^2 d x &=\left[\dfrac{x^3}{3}\right]_{-3}^2 \\ &=\dfrac{(2)}{3}^3-\dfrac{(-3)}{3}^3 \\ &=\dfrac{35}{3} \end{align*}
    $$

### Conclusion

This completes our introduction to definite integrals.

In summary, we have three interpretations of the definite integral:

<!-- -->

1.  The definite integral as a limit of Riemann sums (definition).
2.  The definite integral as a net area.
3.  The definite integral as the difference of an antiderivative at the upper limit of integration and the lower limit of integration.

Generally, we're going to use these in the reverse order that we saw them. In other words, we're going to try number three first if we can find an antiderivative. If that fails, we might try two. And if three and two fail, then we might have to go all the way back to our fundamental definition of the definite integral.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 03 |

## Review

### Question 01

Let $F(x)=\displaystyle\int_0^x f(t) d t$ where $f(t)$ is the function whose graph is shown.

![A line graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/6cb37fa3-Fundamental-Theorem-of-Calculus-quiz01-img1.png)

**Image description:** A line graph $y=f(t)$ passing through the points $(0,1)$, $(2,0)$, $(5,1)$, $(6,0)$, and $(7,-3)$.

Determine the values $F(2)$, $F(5)$, $F(6)$, and $F(7)$.

Find the exact values.

??? success "Answer"

    $F(2)=1$, $F(5)=2.5$, $F(6)=3$, and $F(7)=1.5$

    **Feedback**

    The function $F(x)=\displaystyle\int_0^x f(t) d t$ computes the net area between the curve $y=f(t)$ and the $t$-axis from $t=0$ to $t=x$.

    ![Area under a graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/78381467-Fundamental-Theorem-of-Calculus-quiz01-img2.png)

    **Image description:** Areas bounded by $x$-axis and the line graph $y=f(t)$ passing through the points $(0,1)$, $(2,0)$, $(5,1)$, $(6,0)$, and $(7,-3)$. The areas consists of four triangles, each defined via three coordinate points as follows: area $A_1$ by $(0,0)$,$(0,1)$, and $(2,0)$; area $A_2$ by $(2,0)$,$(5,1)$, and $(5,0)$; area $A_3$ by $(5,0)$,$(5,1)$, and $(6,0)$; and area $A_4$ by $(6,0)$,$(7,0)$, and $(7,-3)$. The first three triangles have positive areas and the last triangle has a negative area.

    $$
    \begin{align*} F(2)&=\int_0^2 f(t) d t=A_1=\dfrac{1}{2}(1)(2)=1 \\ F(5)&=\int_0^5 f(t) d t=A_1+A_2=1+\dfrac{1}{2}(1)(3)=2.5 \\ F(6)&=\int_0^6 f(t) d t=A_1+A_2+A_3=2.5+\dfrac{1}{2}(1)(1)=3 \\ F(7)&=\int_0^7 f(t) d t=A_1+A_2+A_3-A_4=3-\dfrac{1}{2}(3)(1)=1.5 \end{align*}
    $$

### Question 02

Let $F(x)=\displaystyle\int_0^x f(t) d t$ where $f(t)$ is the function whose graph is shown.

![A line graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/b572b19b-Fundamental-Theorem-of-Calculus-review-2.png)

**Image description:** In the interval $[0,8]$, a line graph passing through the coordinates $(0,-3)$, $(1,0)$, $(4,-2)$, $(5,0)$, and $(8,1)$.

Where does $F(x)$ have a maximum and a minimum value?

??? success "Answer"

    $F(x)$ attains a maximum at $x=0$ and a minimum at $x=5$.

    **Feedback**

    Let's calculate a few helpful values of $F(x)$ using the graph of $f(t)$ and the area interpretation of $\displaystyle\int_0^x f(t) d t$:

    $$
    \begin{align*} F(0) &=\int_0^0 f(t) d t=0 \quad\text{by the zero rule} \\ F(1) &=\int_0^1 f(t) d t=-1.5 \\ F(4) &=\int_0^4 f(t) d t=-4.5 \\ F(5) &=\int_0^5 f(t) d t=-5.5 \\ F(8) &=\int_0^8 f(t) d t=-4 \end{align*}
    $$

    Considering these values, and the intervals on which $F(x)$ is increasing or decreasing, we find that $F(x)$ attains a maximum at $x=0$ and a minimum at $x=5$.

### Question 03

Evaluate the definite integral $\displaystyle\int_{-3}^2 x^2 d x$ using the fundamental theorem of calculus, part 2.

??? success "Answer"

    $\displaystyle\int_{-3}^2 x^2 d x=\dfrac{35}{3}$

    **Feedback**

    By the power rule,

    $$
    \int x^2 d x=\dfrac{x^{2+1}}{2+1}+c=\dfrac{x^3}{3}+c .
    $$

    and therefore one antiderivative of $f(x)=x^2$ is $F(x)=\dfrac{x^3}{3}$.

    By the fundamental theorem of calculus, part 2 , we have

    $$
    \begin{align*} \int_{-3}^2 x^2 d x &=\left[\dfrac{x^3}{3}\right]_{-3}^2 \\ &=\dfrac{(2)}{3}^3-\dfrac{(-3)}{3}^3 \\ &=\dfrac{35}{3} \end{align*}
    $$

## Exercises

1.  <!-- -->

    a.  Consider the following graph of a continuous function $f(t)$ on $0 \leq t \leq 10$. ![Piecewise linear passing through (0,0),(2,2),(4,0),(5,-2),(7,-2),(10,4) for 0 ≤ t ≤ 10](../../../assets/cemc/calculus-and-vectors/f28839ba-exercise1a.png)\
        Let $F(x) = \displaystyle \int^{x}_{0} f(t)~dt$. Determine the following values of $F(x)$:

        <!-- -->

        i.  $F(0)$
        ii. $F(4)$
        iii. $F(8)$
        iv. $F(10)$

    b.  Let $g(t)$ be the function whose graph is given below. Let $G(x) = \displaystyle \int^{x}_{0} g(t) ~ dt, 0 \leq x \leq 5$. Where does $G(x)$ attain its maximum and minimum values over $[0, 5]$? What are the maximum and minimum values?\
        ![Piecewise linear passing through (0,0),(1,1),(5,-1) for 0 ≤ t ≤ 5](../../../assets/cemc/calculus-and-vectors/5a757b39-exercise1b.png)

2.  Evaluate the following definite integrals using the properties of definite integrals and the fundamental theorem, part 2.

    <!-- -->

    a.  $\displaystyle \int^{2}_{0} 2x ~ dx$
    b.  $\displaystyle \int^{3}_{1} 4x^3 ~ dx$
    c.  $\displaystyle \int^{1}_{0} 5e^x ~ dx$
    d.  $\displaystyle \int^{4}_{0} \left( \sqrt{x} + 2x \right) ~ dx$

3.  Evaluate the following definite integrals using the fundamental theorem, part 2, or explain why the theorem does not apply.

    <!-- -->

    a.  $\displaystyle \int^{1}_{-1} 3 ~ dx$
    b.  $\displaystyle \int^{2}_{1} -\tfrac{1}{2} x^2 ~ dx$
    c.  $\displaystyle \int^{5}_{-1} \left( \frac{2}{x^4} - x^4 \right) ~ dx$
    d.  $\displaystyle \int^{-1}_{-2} \dfrac{1}{x} ~ dx$

4.  Consider the following calculation:

    $$
    \int^{1}_{-2} \dfrac{1}{x^2} ~ dx = \left[ -\dfrac{1}{x} \right]^{1}_{-2} = -1 - \tfrac{1}{2} = - \tfrac{3}{2}
    $$

    Explain why the final result does not give the correct value of the given definite integral. Explain why the calculation does not contradict the fundamental theorem of calculus, part 2.

5.  Find the derivatives of the following functions using part 1 of the fundamental theorem:

    <!-- -->

    a.  $g(x) = \displaystyle \int^{x}_{0} \dfrac{1}{1 + t^2} ~ dt$
    b.  $g(x) = \displaystyle \int^{x}_{-1} \left( e^{-t} - \cos(2t) \right) ~ dt$
    c.  $g(x) = \displaystyle \int^{x}_{5} \left[ \ln\left( \frac{2}{t} \right) + 1 \right] ~ dt$

6.  Find the derivatives of the following functions using the fundamental theorem, part 1, in conjunction with the chain rule.

    <!-- -->

    a.  $h(x) = \displaystyle \int^{2x}_{0} \dfrac{1}{1 + t^2} ~ dt$
    b.  $h(x) = \displaystyle \int^{2}_{x^2} \sin(t) ~ dt$
    c.  $h(x) = \displaystyle \int^{\cos(x)}_{1} \left( 3 - t^2 \right) ~ dt$

7.  Evaluate the given function at the given value.

    <!-- -->

    a.  $g(x) = \displaystyle \int^{x}_{1} t^5 ~ dt$, $x = 2$
    b.  $g(x) = \displaystyle \int^{x}_{0} e^{-t} ~ dt$, $x = 1$

8.  Find the derivative of the function $G(x) = \displaystyle \int^{x^3}_{\sin(x)} \cos{(\pi t)} ~ dt$ by writing $G(x)$ as a sum or difference of two integrals of the form $\displaystyle \int^{f(x)}_0 \cos(\pi t) ~ dt$, and then applying the fundamental theorem, part 1.

9.  Write the following definite integrals in terms of $a$ and $b$, using the fundamental theorem, part 2 and, for part c), determine for which values of $a$ and $b$ the fundamental theorem part 2 does not apply.

    <!-- -->

    a.  $\displaystyle \int^{b}_{a} 1 ~dx$
    b.  $\displaystyle \int^{b}_{a} 3x^2 ~ dx$
    c.  $\displaystyle \int^{2b}_{a} \dfrac{1}{x^2} ~ dx$

10. Below is the graph of a continuous function $f(t)$ over the interval $[0, 8]$. Let $F(x)$ be the area function defined by

    $$
    F(x) = \int^{x}_{0} f(t) ~ dt, 0 \leq x \leq 8
    $$

    Answer the following questions about the function $F$ using the given graph of $f$. ![Zeros at x=1,4,7,8, positive on 0,1),(4,7); turns at (0.5,1.6), (2.25,-3), (5.5, 2), (7.5, -0.5)](../../../assets/cemc/calculus-and-vectors/1148bf75-exercise10.png)

    <!-- -->

    a.  Explain why $F$ must attain an absolute maximum and minimum value over $[0, 8]$.
    b.  Locate and classify any local extremes of $F$.
    c.  Estimate the location of any inflection points of $F$.
    d.  Give a rough sketch of the function $F(x)$ for $0 \leq x \leq 8$ by estimating areas.

??? success "Answers"

    1.  <!-- -->

        a.  <!-- -->

            i.  $0$
            ii. $4$
            iii. $-2$
            iv. $2$

        b.  Maximum of $\dfrac{3}{2}$ at $x = 3$; minimum of $0$ at $x = 0$

    2.  <!-- -->

        a.  $4$
        b.  $80$
        c.  $5e - 5$
        d.  $\dfrac{64}{3}$

    3.  <!-- -->

        a.  $6$
        b.  $-\dfrac{7}{6}$
        c.  Function is undefined at $x = 0$; fundamental theorem does not apply
        d.  $-\ln(2)$

    4.  See solutions.

    5.  <!-- -->

        a.  $g'(x) = \dfrac{1}{1 + x^2}$
        b.  $g'(x) = e^{-x} - \cos(2x)$
        c.  $g'(x) = \ln\left( \dfrac{2}{x} \right) + 1$

    6.  <!-- -->

        a.  $\dfrac{2}{1 + 4x^2}$
        b.  $-2x\sin\left( x^2 \right)$
        c.  $-3\sin(x) + \cos^{2}(x)\sin(x)$

    7.  <!-- -->

        a.  $\dfrac{21}{2}$
        b.  $1 - \dfrac{1}{e}$

    8.  $G'(x) = -\cos\left( \pi \sin(x) \right) \cos(x) + 3x^2 \cos\left( \pi x^3 \right)$

    9.  <!-- -->

        a.  $b - a$ for all $a, b \in \mathbb{R}$
        b.  $b^3 - a^3$ for all $a, b \in \mathbb{R}$
        c.  $\dfrac{1}{a} - \dfrac{1}{2b}$ for all $a, b$ such that $0$ does not lie in the interval of integration.

    10. <!-- -->

        a.  See solutions.
        b.  Local maxima at $x = 1$ and $x = 7$; local minimum at $x = 4$
        c.  Points of inflection at $x \approx 0.3, 2.4, 5.4, 7.6$
        d.  ![F(x): (1.75,0), max: (1,1,), min: (4, -4.5), turns at (7,-0.75)](../../../assets/cemc/calculus-and-vectors/6149195e-answer-solution10-exact.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since $F(x) = x^2$ is an antiderivative of $f(x) = 2x$, we have

            $$
            \int^{2}_{0} 2x ~ dx = \left[ x^2 \right]^{2}_{0} = (2)^2 - 0 = 4
            $$

        b.  Since $F(x) = x^4$ is an antiderivative of $f(x) = 4x^3$, we have

            $$
            \int^{3}_{1} 4x^3 ~ dx = \left[ x^4 \right]^{3}_{1} = (3)^4 - (1)^4 = 80
            $$

        c.  Since $F(x) = e^x$ is an antiderivative of $f(x) = e^x$, we have

            $$
            \int^{1}_{0} 5e^x ~ dx = 5\left[ e^x \right]^{1}_{0} = 5\left[ e^1 - e^0 \right] = 5e - 5
            $$

        d.  Using the sum rule for definite integrals,

            $$
            \int^{4}_{0} \left( \sqrt{x} + 2x \right) ~ dx = \int^{4}_{0} \sqrt{x} ~ dx + \int^{4}_{0} 2x ~ dx
            $$

            For the first integral, note that $F(x) = \frac{2}{3} x^{\frac{3}{2}}$ is an antiderivative of $f(x) = \sqrt{x}$. Therefore,

            $$
            \begin{align*} \int^{4}_{0} \sqrt{x} ~ dx &= \left[ \tfrac{2}{3} x^{\frac{3}{2}} \right]^{4}_{0} \\ &= \tfrac{2}{3}(4)^{\frac{3}{2}} - \tfrac{2}{3}(0)^{\frac{3}{2}} \\ &= \tfrac{2}{3} (8) - 0 \\ &= \tfrac{16}{3} \end{align*}
            $$

            Since $G(x)$ is an antiderivative of $f(x) = 2x$, we evaluate the second integral as follows:

            $$
            \int^{4}_{0} 2x ~ dx = \left[ x^2 \right]^{4}_{0} = (4)^2 - 0 = 16
            $$

            Therefore $\displaystyle \int^{4}_{0} \left( \sqrt{x} + 2x \right) ~ dx = \frac{16}{3} + 16 = \frac{64}{3}$.

    3.  There is no solution provided for this question.

    4.  Consider the given calculation:

        $$
        \int^{1}_{-2} \frac{1}{x^2} ~ dx = \left[ -\frac{1}{x} \right]^{1}_{-2} = -1 - \frac{1}{2} = -\frac{3}{2}
        $$

        Since $F(x) = -\dfrac{1}{x}$ is an antiderivative of the integrand $f(x) = \dfrac{1}{x^2}$, this appears to be an application of the fundamental theorem, part 2.

        Now, $f(x) = \dfrac{1}{x^2}$ is positive over its entire domain, so the net area under the curve over $[-2, 1]$ cannot be negative. Therefore, the calculation cannot be correct.

        However, the incorrect result that follows from the calculation does not contradict the fundamental theorem; to apply the fundamental theorem, $f(x)$ must be continuous over the interval of integration, which is $[-2, 1]$ in this case. This does not hold for $f(x) = -\dfrac{1}{x^2}$, which has an infinite discontinuity at $x = 0$.

        The reader is left with the following question: Even though the calculation failed, is there a well-defined area under the curve $y = \dfrac{1}{x^2}$ over $[-2, 1]$?

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  If we let $u = 2x$, then we may write $h(u) = \displaystyle \int^{u}_{0} \dfrac{1}{1 + t^2} ~ dt$ and

            $$
            \begin{align*} \dfrac{d}{dx} \Big( h(u) \Big) &= \dfrac{d}{du} \Big[h(u)\Big] \cdot \dfrac{du}{dx} \\ &= \dfrac{d}{du} \left[ \int^{u}_{0} \dfrac{1}{1 + t^2} ~ dt \right] \cdot \dfrac{d}{dx} \Big[ 2x \Big] \\ &= \dfrac{1}{1 + u^2} \cdot \dfrac{d}{dx} \Big[ 2x \Big] & & \text{fundamental theorem, part 1} \\ &= \dfrac{1}{1 + (2x)^2} \cdot (2) & & u = 2x \\ &= \dfrac{2}{1 + 4x^2} \end{align*}
            $$

        b.  If we let $u = x^2$, and use the order of integration property, then we can rewrite our integral as

            $$
            h(u) = \int^{2}_{u} \sin(t) ~ dt = - \int^{u}_{2} \sin(t) ~ dt
            $$

            Using the chain rule we have

            $$
            \begin{align*} \dfrac{d}{dx} \Big( h(u) \Big) &= \dfrac{d}{du} \Big[h(u)\Big] \cdot \dfrac{du}{dx} \\ &= \dfrac{d}{du} \left[ - \int^{u}_{2} \sin(t) ~ dt \right] \cdot \dfrac{d}{dx} \Big[ x^2 \Big] \\ &= -\sin{(u)} \cdot \dfrac{d}{dx}\Big[ x^2 \Big] & \text{fundamental theorem, part 1} \\ &= -2x \sin\left(x^2 \right) & u = x^2 \end{align*}
            $$

        c.  If we let $u = \cos(x)$, then $h(u) = \displaystyle \int^{u}_{1} \left( 3 - t^2 \right) ~ dt$ and

            $$
            \begin{align*} \dfrac{d}{dx} \Big( h(u) \Big) &= \dfrac{d}{du} \Big[h(u)\Big] \cdot \dfrac{du}{dx} \\ &= \dfrac{d}{du} \left[ \int^{u}_{1} \left( 3 - t^2 \right) ~ dt \right] \cdot \dfrac{d}{dx} \Big[ \cos(x) \Big] \\ &= \left(3 - u^2 \right) \cdot \dfrac{d}{dx} \Big[ \cos(x) \Big] & \text{fundamental theorem, part 1} \\ &= \left(3 - u^2 \right) \cdot \left(-\sin(x) \right) \\ &= \left(3 - \left( \cos(x) \right)^2 \right) \cdot \left(-\sin(x) \right) & u = 2x \\ &= -3\sin(x) + \cos^2(x)\sin(x) \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  First, write the function $G(x) = \displaystyle \int^{x^3}_{\sin(x)} \cos(\pi t) ~ dt$ as a sum of two integrals using the additive property and the order of integration property:

        $$
        \begin{align*} G(x) &= \int^{x^3}_{\sin(x)} \cos(\pi t) ~ dt \\ &= \int^{0}_{\sin(x)} \cos(\pi t) ~ dt + \int^{x^3}_{0} \cos(\pi t) ~ dt \\ &= -\int^{\sin(x)}_{0} \cos(\pi t) ~ dt + \int^{x^3}_{0} \cos(\pi t) ~ dt \end{align*}
        $$

        Let $h_1(x) = \displaystyle \int^{\sin(x)}_{0} \cos(\pi t) ~ dt$ and $h_2(x) = \displaystyle \int^{x^3}_{0} \cos(\pi t) ~ dt$, then $G(x) = -h_1(x) + h_2(x)$ and hence

        $$
        G'(x) = -h_1'(x) + h_2'(x)
        $$

        We now use the fundamental theorem, part 1, to differentiate $h_1(x)$ and $h_2(x)$ separately.

        For the first integral, $h_1(x) = \displaystyle \int^{\sin(x)}_{0} \cos(\pi t) ~ dt$, let $u = \sin(x)$. Then we have

        $$
        \begin{align*} \dfrac{d}{dx} \Big( h_1(u) \Big) &= \dfrac{d}{du} \Big[ h_1(u) \Big] \cdot \dfrac{du}{dx} \\ &= \dfrac{d}{du} \left[ \int^{u}_{1} ~ \cos(\pi t) dt \right] \cdot \dfrac{d}{dx} \Big[ \sin{(x)} \Big] \\ &= \cos{(\pi u)} \cdot \cos{(x)} \\ &= \cos{\left( \pi \sin{(x)} \right)} \cdot \cos{(x)} \end{align*}
        $$

        For the second integral, $h_2(x) = \displaystyle \int^{x^3}_{0} \cos(\pi t) ~ dt$, let $u = x^3$. Then we have

        $$
        \begin{align*} \dfrac{d}{dx} \Big( h_2(u) \Big) &= \dfrac{d}{du} \Big[ h_2(u) \Big] \cdot \dfrac{du}{dx} \\ &= \dfrac{d}{du} \left[ \int^{u}_{1} \cos(\pi t) ~ dt \right] \cdot \dfrac{d}{dx} \Big[ x^3 \Big] \\ &= \cos(\pi u) \cdot \left( 3x^2 \right) \\ &= 3x^2 \cos{\left( \pi x^3 \right)} \end{align*}
        $$

        Putting these together, $G'(x) = -h_1'(x) + h_2'(x) = -\cos{\left( \pi \sin(x) \right)} \cos(x) + 3x^2 \cos\left( \pi x^3 \right)$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Since $f(t)$ is continuous on $[0, 8]$, by the fundamental theorem of calculus part 1, the function $F(x) = \displaystyle \int^{x}_{0} f(t) ~ dt$ is continuous on $[0, 8]$. By the extreme value theorem, $F(x)$ must attain an absolute minimum and maximum over this interval.

        b.  The fundamental theorem, part 1 also states that $F(x)$ is differentiable on $(0, 8)$ and that $F'(x) = f(x)$. It follows that any local extreme of $F(x)$ must occur where $F'(x) = f(x) = 0$.

            From the graph, the critical points over $(0, 8)$ are located at $x = 1$, $x = 4$, and $x = 7$. To classify these critical points, we use the following table:

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | Interval | $0 \lt x \lt 1$ | $1 \lt x \lt 4$ | $4 \lt x \lt 7$ | $7 \lt x \lt 8$ |
            | $F'(x) = f(x)$ | positive | negative | positive | negative |
            | $F(x)$ | increasing | decreasing | increasing | decreasing |

            From the table, we conclude that there are local maxima at $x = 1$ and $x = 7$, and a local minimum at $x = 4$.

        c.  Since $F'(x) = f(x)$, $F''(x) = f'(x)$. Thus the concavity of $F(x)$ can be determined from the sign of the derivative of $f(x)$. From the graph, we estimate that the sign of $f'(x)$ changes at $x \approx 0.3, 2.4, 5.4,$ and $7.6$.

            Organizing the values into a table,

            |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- |
            | Interval | $0 \lt x \lt 0.3$ | $0.3 \lt x \lt 2.4$ | $2.4 \lt x \lt 5.4$ | $5.4 \lt x \lt 7.6$ | $7.6 \lt x \lt 8$ |
            | $F''(x) = f'(x)$ | positive | negative | positive | negative | positive |
            | $F(x)$ | concave up | concave down | concave up | concave down | concave up |

            From the table, we conclude that there are points of inflection at $x \approx 0.3$, $x \approx 2.4$, $x \approx 5.4$, and $x \approx 7.6$.

        d.  Using information gathered from part a) to part c), a rough sketch of the graph can be produced. To improve the accuracy of the sketch, we estimate the areas bounded by the function. This can be done in various ways; this solution does so by estimating the number of complete squares bounded by the curve and the $x$-axis, then multiplies them by $\frac{1}{100}$, the area of one square of side-length $\frac{1}{10}$ units, to obtain the area estimate.

            Doing so,

            $$
            \begin{align*} \int^{1}_{0} f(t) ~ dt &\approx \tfrac{110}{100} = 1.1 \\ \int^{4}_{1} f(t) ~ dt &\approx -\tfrac{570}{100} = -5.7 \\ \int^{7}_{4} f(t) ~ dt &\approx \tfrac{365}{100} = 3.65 \\ \int^{8}_{7} f(t) ~ dt &\approx -\tfrac{30}{100} = -0.3 \end{align*}
            $$

            Using the approximations, we can estimate the value of $F(x)$ at each critical point and the endpoints $x = 0$ and $x = 8$:

            $$
            \begin{align*} F(0) &= \int^{0}_{0} f(t) ~ dt = 0 \\ F(1) &\approx 1.1 \\ F(4) &\approx 1.1 - 5.7 = -4.6 \\ F(7) &\approx -4.6 + 3.65 = -0.95 \\ F(8) &\approx -0.95 - 0.3 = -1.25 \end{align*}
            $$

            Though there may be some margin of error in the approximation, it is known that the absolute maximum occurs at $x = 1$ and the absolute minimum occurs at $x = 4$. A rough sketch is shown below, generated from the local extremes, inflection points, and approximate function values:\
            ![Rough sketch of F(x) given derived information](../../../assets/cemc/calculus-and-vectors/d7d8eb4e-answer-solution10-approximation.png)

            Since the function $f(t)$ is actually a polynomial, technology can be used to graph the area function more accurately:\
            ![F(x)=0.000021393x^8-0.00098025x^7+0.01986x^6-0.21275x^5+1.20061x^4-3.14879x^3+2.2976x^2+x](../../../assets/cemc/calculus-and-vectors/6149195e-answer-solution10-exact.png) ![](../../../assets/cemc/calculus-and-vectors/014ac19f-answer-solution10-both.png)
