---
title: "Average Values and Lengths of Curves"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/274"
course: "Calculus and Vectors"
---

# Average Values and Lengths of Curves

## Lesson Part 1

### In This Module

<!-- -->

-   We will define the average value of a function over an interval, $[a,b]$, and the length of a curve over an interval, $[a,b]$. Both of these calculations will involve definite integrals.

### The Average Value of a Function

Hopefully, we're all familiar with how to find the average of a finite set of numbers. The average of $n$ numbers is the sum of the numbers divided by $n$, but how do we take an average of infinitely many numbers?

More specifically, we pose the following question:

Given a function $f$ defined over an interval $[a,b]$, what is the average value of $f$ over $[a,b]$?

In other words, what is the average value of the (possibly) infinite collection of numbers $\left\{ f(x) : x \in [a,b]\right\}$?

For example:

<!-- -->

1.  If $f(x)$ is a constant function, say $f(x) = c$, then the function values are all constant at $c$, and so the average value is $c$.

    ![graphs showing functions that fit the three listed scenarios.](../../../assets/cemc/calculus-and-vectors/cfe76ed4-average_1.png)

2.  It's also not too difficult to find the average value of a function that's a line. For example, take $f(x) =x$. Then if we're looking over an interval $\left[a, b\right]$, this function is just a line segment starting at the left endpoint $(a, a)$ and finishing at the right endpoint $(b, b)$. The average value of this function over that interval would just be the midpoint of that line segment, or $\dfrac{a+b}{2}$.

    ![](../../../assets/cemc/calculus-and-vectors/d5507b93-average_2.png)

3.  Now, what if we had a function, say, $f(x) = x^2$? How do we find the average value of this function over some interval? For example, the interval from $0$ to $1$? Let's develop some theory for actually answering this question.

    ![](../../../assets/cemc/calculus-and-vectors/7afa7563-average_3.png)

Let $f$ be a continuous function over an interval $[a,b]$.

We can estimate the average value of $f$ by taking a sample of $n$ points (where $n$ is very large) from the interval $[a,b]$ and averaging the function values of these finitely many points.

![](../../../assets/cemc/calculus-and-vectors/19444755-average_4.png)

Now, we don't want to pick all of our sample points in the same place. The best way to do this would be to choose a wide range of sample points, perhaps in regular subintervals.

We proceed with a familiar method.

Partition $[a,b]$ into $n$ subintervals, $[x_{0},x_{1}],[x_{1},x_{2}],\ldots, [x_{n-1}, x_{n}]$, of equal length, $\Delta x = \frac{b-a}{n}$, and choose a sample point, $c_{k}$, in each subinterval. Then the average function value of the $n$ sample points is

$$
\dfrac{f(c_{1}) + f(c_{2}) + \cdots + f(c_{n})}{n} = \dfrac{1}{n} \big[f(c_{1}) + f(c_{2}) + \cdots + f(c_{n}) \big]
$$

Let's look at this equation and do some algebra. First thing, we rewrite our quotient here as a product by pulling the factor of $\dfrac{1}{n}$ outside.

$$
\dfrac{1}{n} \big[f(c_{1}) + f(c_{2}) + \cdots + f(c_{n}) \big] = \dfrac{\Delta x }{b-a} \big[f(c_{1}) + f(c_{2}) + \cdots + f(c_{n}) \big]
$$

We notice that since $\Delta x = \dfrac{b - 1}{n}$, rearranging this equation, we get that $n = \dfrac{b - a}{\Delta x}$. Or, take your reciprocals and we get $\dfrac{1}{n} = \dfrac{\Delta x}{b - a}$. We substitute that expression for $\dfrac{1}{n}$ in our equation.

$$
\dfrac{\Delta x }{b-a} \big[f(c_{1}) + f(c_{2}) + \cdots + f(c_{n}) \big] = \dfrac{1}{b-a} \big[f(c_{1})~\Delta x + f(c_{2})~\Delta x + \cdots + f(c_{n})~\Delta x\big]
$$

Next step, we're going to multiply through by $\Delta x$. Now we have a $\dfrac{1}{b - a}$ at the front multiplied by a sum of very familiar-looking terms. If we write this sum in sigma notation, then this expression boils down to

$$
\dfrac{1}{b-a} \big[f(c_{1})~\Delta x + f(c_{2})~\Delta x + \cdots + f(c_{n})~\Delta x\big] = \displaystyle \frac{1}{b-a} \sum_{k=1}^{n} f(c_{k})~ \Delta x
$$

Putting it all together, we have

$$
\begin{align*}\dfrac{f(c_{1}) + f(c_{2}) + \cdots + f(c_{n})}{n} = \dfrac{1}{n} \big[f(c_{1}) + f(c_{2}) + \cdots + f(c_{n}) \big]\\ = \dfrac{\Delta x }{b-a} \big[f(c_{1}) + f(c_{2}) + \cdots + f(c_{n}) \big]\\ = \dfrac{1}{b-a} \big[f(c_{1})~\Delta x + f(c_{2})~\Delta x + \cdots + f(c_{n})~\Delta x\big]\\ = \displaystyle \frac{1}{b-a} \sum_{k=1}^{n} f(c_{k})~ \Delta x\end{align*}
$$

in which we recognize $\displaystyle \sum f(c_{k})~ \Delta x$ as a Riemann sum of $f$ over $[a,b]$.

It is a sum of finitely many terms where each term is a product of the length of the subinterval with some function value at a sample point from the interval. So this sum times $\dfrac{1}{b-a}$ is our approximation for the average value of the function. What happens as we let $n$ approach infinity, in other words, as we let the number of sample points approach infinity?

If we let $n$ (the number of sample points) approach infinity, then this sum is calculating the average value of a very large number of closely spaced sample points. These sums should be better and better approximations for what we might call an average value of this function. But we know that Riemann sums for continuous functions become integrals as we let $n$ approach infinity. That is,

$$
\displaystyle \frac{1}{b-a} \sum_{k=1}^{n} f(c_{k})~ \Delta x ~~\overset{n \rightarrow \infty}{\longrightarrow}~~\frac{1}{b-a} \int_{a}^{b} f(x)~dx
$$

This leads us to the following definition.

The average value of $f$ over $[a,b]$ = $\displaystyle f_{ave} = \frac{1}{b-a} \int_{a}^{b} f(x)~ dx$, which is, of course, a real number. This definition agrees with the notion of average velocity of a trip.

### Examples

#### Example 1

Suppose that a car travels $400$ km over $5$ hours.

Then we can easily find the average velocity of the car by taking the change in position or displacement and dividing it by the change in time. That is,

$$
\frac{\Delta s}{\Delta t} = \frac{400 \text{ km}}{5 \text{ h}} = 80 \text{ km/h}
$$

Now let's consider the average value of the velocity function. Let $v(t)$ denote the velocity function of the car.

What is the average value of the function $v(t)$ over $0 \leq t \leq 5$?

??? success "Solution"

    From our formula, by definition, the average value of $v$ is

    $$
    \begin{align*}\displaystyle v_{ave} &= \frac{1}{b-a}\int_{a}^{b} v(t) ~dt\\ \displaystyle &= \frac{1}{5-0} \int_{0}^{5} v(t)~ dt\\ \displaystyle &= \frac{1}{5} \Big(s(5) - s(0)\Big)\\ \displaystyle &= \frac{1}{5}(400) \\ &= 80~\text{ km/h}\end{align*}
    $$

    by the net change theorem.

    The average value of the function $v(t)$ is equal to the average velocity during the trip. Now let's calculate some average values of functions.

## Lesson Part 2

### Examples

#### Example 2

Find the average value of the function $f(x) = x^{2}$ over the interval $[0,1]$ and find all $c \in [0,1]$ such that $f(c) = f_{ave}$, where $f_{ave}$ is the average value. Repeat this process for the interval $[-1,2]$.

??? success "Solution"

    To find the average value of$f(x) = x^2$ over the interval from $0$ to $1$, we just substitute our values into the formula. Over $[0,1]$, we have

    $$
    \begin{align*}f_{ave} &= \displaystyle \frac{1}{b-a}\int_{a}^{b} f(x)~ dx\\ &= \displaystyle \frac{1}{1-0} \int_{0}^{1} x^{2}~ dx\\ &=\displaystyle \int_{0}^1 x^2~dx\\ &= \left[\dfrac{x^{3}}{3}\right]_{0}^{1} = \dfrac{1}{3}\end{align*}
    $$

    To find $c$ such that $f(c) = f_{ave}$, we need to solve the equation $f(c) = c^{2} = \dfrac{1}{3}$. This equation is easy to solve. We just take the square root of both sides, and we get two solutions $c = \pm \dfrac{1}{\sqrt{3}}.$

    Now the question specified that we only want $c$ that lie in the interval from $0$ to $1$, so we have to eliminate the negative solution here.

    Exactly one of these numbers lies in the interval $[0,1]$, so we have $c = \dfrac{1}{\sqrt{3}}$ is the only number such that $f(c)$ is equal to the average value.

    ![The line f sub average intersects the function x squared at x = 1 over the square root of 3.](../../../assets/cemc/calculus-and-vectors/c22fe687-example2int1.png)

    Now let's repeat this for the interval over $[-1,2]$, we have

    $$
    \begin{align*}f_{ave} &= \displaystyle \frac{1}{b-a}\int_{a}^{b} f(x)~ dx\\ &= \displaystyle \frac{1}{2-(-1)} \int_{-1}^{2} x^{2}~ dx\\ &=\dfrac{1}{3} \left[\dfrac{x^{3}}{3}\right]_{-1}^{2}\\ &= \dfrac{1}{3} \left[\dfrac{8}{3} - \left( - \dfrac{1}{3} \right) \right] \\ &= 1 \end{align*}
    $$

    So notice that the average value over this interval was different than the average value over $[0,1]$. Now let's find all the numbers, $c$, in this new interval $[-1,2]$, such that $f(c)$ is equal to this average value. This time we solve the equation $f(c) = c^{2} = f_{ave} = 1$, which has two solutions $c=\pm 1.$

    We verify that, in this case, both of these numbers lie in the interval $[-1,2]$, so we have $c= \pm 1$.

    ![The function f = x squared over the interval -1,2 is intersected by the average, which is 1, at x = -1 and at x = 0](../../../assets/cemc/calculus-and-vectors/ddd4f0e0-example2int2.png)

    **Remarks:**

    Let's make a couple of remarks about this last problem.

    <!-- -->

    1.  The first fact to note is that, if $f$ is continuous over $[a,b]$, then there is at least one number $c \in [a,b]$ such that $f(c) = f_{ave}$. We saw that this was the case in both of the examples we just considered. Moreover, we were able to solve for these values of $c$.

        In general, while such a $c$ will always exist, it may not always be possible to solve and find an exact value for $c$.

        The existence of $c$ is called the mean value theorem for integrals, which is similar to the mean value theorem previously studied.

        If you have a look at the two graphs we've shown here, we see the function, $f(x) = x^2$, and on each graph, we see a horizontal line equal to the average value of the function over that interval. In the first picture, we see that this horizontal line intersects the function, $x^2$ at exactly one point. This point is the value, $c = \dfrac{1}{\sqrt{3}}$, which is approximately $0.58$, as we found in our computation. In the second picture, we see that the horizontal line of height $1$ intersects the function, $x^2$ at two points, $- 1$ and $1$, as we found in our computation.

        ![f = x^2 over the interval 0,1 and over the interval -1,2 showing the average value](../../../assets/cemc/calculus-and-vectors/3eafc7d6-ex2_combined.png)

    2.  The second observation to make is that if we rearrange the formula by multiplying both sides of the average value formula by the term, $b - a$, we get the following equality

        $$
        (b-a) f_{ave} = \int_{a}^{b} f(x)~ dx
        $$

        The left-hand side of this equation is the (signed) area of the rectangle with base $b-a$ and height $f_{ave}$. (This is the area of the shaded rectangle in each of the given graphs.) The right-hand side is the net area between the curve $y=f(x)$ and the $x$-axis over $[a,b]$. So, the net area under $f$ over $[a,b]$ can always be calculated exactly, using the area of a single rectangle having height $f_{ave}$ and base $b-a$.

        If you look at the picture, then this is stating that, in each case, the area of the shaded region is equal to the area under the curve over the interval. The picture shows that these two areas are pretty close, and the formula shows that, in fact, the areas are exactly the same.

## Lesson Part 3

### Examples

#### Example 3

Let's do one final example dealing with average values. Given the following data points for a function $f$, estimate the value of $\displaystyle \int_{0}^{10} f(x)~ dx.$ Here we see $11$ function values for this unknown function $f$.

|   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ |
| $f(x)$ | $0$ | $1.0$ | $1.4$ | $1.7$ | $2.0$ | $2.2$ | $2.4$ | $2.6$ | $2.8$ | $3.0$ | $3.2$ |

??? success "Solution"

    If we estimate $f_{ave}$ over the interval $[0,10]$, then we may estimate the definite integral using the formula

    $$
    \int_{a}^{b} f(x)~ dx = (b-a) f_{ave}
    $$

    The average of the $11$ function values given is

    $$
    \begin{align*}f_{ave} &\approx \dfrac{0 + 1 + 1.4 + 1.7 + 2 + 2.2 + 2.4 + 2.6 + 2.8 + 3 + 3.2}{11} \\ &=\dfrac{22.3}{11} \\ &\approx 2.03\end{align*}
    $$

    Given an approximate value for the average value, we can now approximate the integral using the formula. So we get

    $$
    \begin{align*}\int_{0}^{10} f(x)~ dx &= (10-0) f_{ave} \\ &\approx 10 (2.03)\\ &= 20.3\end{align*}
    $$

    **Note**

    How good was our approximation? Well, we don't know what $f$ is so we have no idea.

    These data points are actually the square roots of the integers from $0$ to $10$, rounded to one decimal place, so these are approximate values for the function $f(x) = \sqrt{x}$.

    The exact value of the integral is

    $$
    \begin{align*}\displaystyle \int_{0}^{10}\!\! \!\sqrt{x} ~dx &= \frac{2}{3}(10)^{\frac{3}{2}} \\ &\approx 21.1\end{align*}
    $$

    so the above estimate was off by about $1$ square unit.

### Check Your Understanding A

#### Question

Given the following table of values for a function $f(x)$, estimate the value of

$$
\int_4^8 f(x) d x
$$

by estimating the average value of $f(x)$ over $[4,8]$.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| $f(x)$ | $3.5$ | $1.1$ | $1.7$ | $3$ | $4.1$ |

??? success "Answer"

    $\displaystyle\int_4^8 f(x) d x \approx 10.72$

    **Feedback**

    Since $f_{\text{ave}}=\dfrac{1}{b-a} \displaystyle\int_a^b f(x) dx$, we have $\displaystyle\int_a^b f(x) d x=f_{\text{ave}}(b-a)$, where $f_{\text{ave}}$ is the average value of $f(x)$ over $[a, b]$.

    Using the data given we approximate the average value of $f(x)$ over $[4,8]$:

    $$
    f_{\text{ave}} \approx \dfrac{3.5+1.1+1.7+3+4.1}{5}=2.68
    $$

    Therefore $\displaystyle\int_4^8 f(x) d x \approx(2.68)(8-4)=10.72$

## Lesson Part 4

### Length of a Curve

For the rest of this module, we're going to discuss how to compute the length of a curve. What is the length of a curve $y=f(x)$ from $x=a$ to $x=b$?

Just like when we started finding areas under curves, if the curve is a straight line, then this question is easy to answer.

Consider the following straight line $y = 2 x - 1$ between $x = 1$ and $x = 4$.

![](../../../assets/cemc/calculus-and-vectors/c8bc6184-linesegment.png)

The length of the curve $y=2x-1$, from $x=1$ to $x=4$, is the length of the line segment $PQ$ where $P$ is the left endpoint $(1, f(1))=(1,1)$ and $Q$ is the right endpoint $(4,f(4)) = (4, 7)$.

We can calculate this length using the distance formula that we have for points in the plane. The length is

$$
\begin{align*}\lvert PQ \rvert &=\sqrt{(4-1)^2 + (7-1)^2}\\ &= \sqrt{3^2 + 6^2}\\ &= \sqrt{9+36}\\ &= \sqrt{45}\\ &= 3\sqrt{5}\end{align*}
$$

What if the curve is not a straight line? What do we do? We're going to use linear approximations.

![](../../../assets/cemc/calculus-and-vectors/39219a7a-curvysegment.png)

We will exploit the fact that if you consider a small enough section of a smooth curve, then it is essentially a straight line segment. So we'll chop up our curve into many different pieces, and we'll approximate each small curve segment by a straight line.

Consider a smooth curve $y=f(x)$ over an interval $[a,b]$ and let $L$ be the length of the curve.

![](../../../assets/cemc/calculus-and-vectors/02447014-combinationofallcurves1.png)

We will use the following formal method to approximate $L$:

First, partition the interval $[a,b]$ into $n$ equal subintervals of length $\Delta x$, which will divide the curve into $n$ smaller curve segments.

![](../../../assets/cemc/calculus-and-vectors/d036336e-combinationofallcurves2.png)

The picture shows the case where $n=7$. So we've divided the curve into 7 different curve segments. Let $P_{0}, P_{1}, \ldots , P_{n}$ denote the end points of the $n$ curve segments.

Then,

$$
\begin{align*} P_{0} &= \Big(x_{0}, f(x_{0})\Big)\\ P_{1} &= \Big(x_{1}, f(x_{1})\Big) \\ &\vdots \\ P_{n} &= \Big(x_{n}, f(x_{n})\Big) \end{align*}
$$

Now we will approximate each of the curved segments using a straight line.

![](../../../assets/cemc/calculus-and-vectors/6d94cf9c-combinationofallcurves3.png)

In particular, we will approximate the length of the first curve segment by the length of the line segment $P_{0}P_{1}$, the length of the second curve segment by the length of the line segment $P_{1}P_{2}$, and so on.

When we add up all of these lengths, we get

$$
L \approx \lvert P_{0}P_{1} \rvert + \lvert P_{1}P_{2} \rvert + \ldots + \lvert P_{n-1}P_{n}\rvert
$$

As usual, if we let $n$ get larger, then these approximations become more and more accurate. As $n$ approaches infinity, our approximation contains more smaller and smaller line segments.

![](../../../assets/cemc/calculus-and-vectors/eec1e046-limitsegments.png)

$L$ is defined to be the limit, as $n$ approaches infinity, of this sum of line segments:

$$
\lvert P_{0}P_{1} \rvert + \lvert P_{1}P_{2} \rvert + \ldots + \lvert P_{n-1}P_{n} \rvert
$$

The picture shows that, even for a small number like $n=14$, the straight line approximations are quite reasonable. If we get somewhere like $n = 1,000$, then these are very close to being exact, at least as far as our eyes can see.

## Lesson Part 5

### Formula for Length of a Curve

Now let's find an actual formula for the length of a curve. The previous definition of the length of a curve is not very useful for computational purposes.

Since the procedure was reminiscent of taking limits of Riemann sums, we will attempt to write $L$ as a definite integral involving the function $f(x)$.

First thing, let's write down a formula for the length of the line segments. For simplicity, we'll pick the length of the first line segment, $\lvert P_{0}P_{1} \rvert$, where $P_{0}= \big(x_{0}, f(x_{0})\big)$ and $P_{1}= \big(x_{1}, f(x_{1})\big)$.

As usual, we have $x_{1} - x_{0} = \Delta x$ and let's denote $f(x_{1}) - f(x_{0}) = y_{1} - y_{0}$ by $\Delta y_{1}$.

**Note:** We do not need a subscript on the $\Delta x$ because the change in $x$ for any line segment is always the same, but we do need a subscript attached to the $\Delta y$ since the change in $y$ varies over the various subintervals, and the quantity $\Delta y_{1}$ is specific to the points $P_{0}$ and $P_{1}$.

With this new notation, we have

$$
\begin{align*} \lvert P_{0}P_{1} \rvert &= \sqrt{(x_{1} - x_{0})^{2} + (y_{1}-y_{0})^{2}} \\ &= \sqrt{(\Delta x) ^{2} + (\Delta y_{1})^{2}} \\ \end{align*}
$$

Next, we observe that, by the mean value theorem, there is a point $c_{1} \in [x_{0}, x_{1}]$ such that

$f'(c_{1}) = \dfrac{f(x_{1}) - f(x_{0})}{x_{1} - x_{0}}$ or equivalently $f(x_{1}) - f(x_{0}) = f'(c_{1}) (x_{1} - x_{0})$

Using our $\Delta$ notation, this can be rewritten as $\Delta y_{1} = f'(c_{1})~\Delta x.$

Substituting $f'(c_{1})\Delta x$ for $\Delta y_{1}$ in our earlier equation, we get that the length of this line segment, $P_{0}P_{1}$, is

$$
\lvert P_{0}P_{1} \rvert = \sqrt{(\Delta x) ^{2} + (\Delta y_{1})^{2}}
$$

Substituting, the second square becomes

$$
\sqrt{(\Delta x) ^{2} + (\Delta y_{1})^{2}} = \sqrt{(\Delta x)^{2} + \left[f'(c_{1})~\Delta x\right]^{2}}
$$

Applying this power to each of the terms in the product, we get

$$
\sqrt{(\Delta x)^{2} + \left[f'(c_{1})~\Delta x\right]^{2}} = \sqrt{(\Delta x)^{2} + \left[f'(c_{1})\right]^{2} \left(\Delta x\right)^{2}}
$$

Now we see that underneath the square root each term in the sum has a common factor of $(\Delta x)^2$, so we factor that out to get

$$
\sqrt{(\Delta x)^{2} + \left[f'(c_{1})\right]^{2} \left(\Delta x\right)^{2}} = \sqrt{ \Big( 1 + [f'(c_{1})]^{2}\Big)(\Delta x)^{2}}
$$

Now we have a product of two terms under a square root, so we can split this up as

$$
\sqrt{ \Big( 1 + [f'(c_{1})]^{2}\Big)(\Delta x)^{2}} = \sqrt{1 + [f'(c_{1})]^{2}} ~\Delta x , \text{ since } \Delta x \gt 0
$$

Putting it all together, we have

$$
\begin{align*}\lvert P_{0}P_{1} \rvert &= \sqrt{(\Delta x) ^{2} + (\Delta y_{1})^{2}}\\ &= \sqrt{(\Delta x)^{2} + \left[f'(c_{1})~\Delta x\right]^{2}}\\ &= \sqrt{(\Delta x)^{2} + \left[f'(c_{1})\right]^{2} \left(\Delta x\right)^{2}}\\ &= \sqrt{ \Big( 1 + [f'(c_{1})]^{2}\Big)(\Delta x)^{2}}\\ &= \sqrt{1 + [f'(c_{1})]^{2}} ~\Delta x , \text{ since } \Delta x \gt 0 \end{align*}
$$

Now we can repeat this process for the other intervals. For $k=2,3, \ldots, n$, we find that

$\begin{aligned} &\lvert P_{0}P_{1} \rvert + \lvert P_{1}P_{2} \rvert + \ldots + \lvert P_{n-1}P_{n} \rvert \\& = \sqrt{1 + [f'(c_{1})]^{2}} ~\Delta x + \sqrt{1 + [f'(c_{2})]^{2}} ~\Delta x + \ldots + \sqrt{1 + [f'(c_{n})]^{2}} ~\Delta x \\ & = \sum_{k=1}^{n} \sqrt{1 + [f'(c_{k})]^{2}} ~\Delta x \end{aligned}$

where $c_{k}$ is a sample point from the $k^{th}$ interval $[x_{k-1}, x_{k}]$.

Now these terms look a little bit strange but, hopefully, we still recognize this sum as a Riemann sum for the function

$$
\sqrt{1+ \left[f'(x)\right]^{2}} \text{ over } [a,b]
$$

We have sample points from intervals, we have our term $\Delta x$, and we have a sum of these terms. So what is the function here? Well, the sample points are plugged into the function, $\sqrt{1+ \left[f'(x)\right]^{2}}$. So this is a Riemann sum of that function over the interval $[a,b]$.

Assuming that $f'(x)$ is a continuous function, these sums will have a limit as $n$ approaches infinity. In the limit, as $n$ approaches infinity, we get the definite integral

$$
\displaystyle \int_{a}^{b} \sqrt{1+ \left[f'(x)\right]^{2}} ~ dx
$$

This leads us to the following definition for length of a curve.

If $f'(x)$ is continuous on $[a,b]$, then the length of the curve, $y=f(x)$, from $x=a$ to $x=b$ is

$$
L = \displaystyle \int_{a}^{b} \sqrt{1+ \left[f'(x)\right]^{2}} ~ dx
$$

## Lesson Part 6

### Examples

#### Example 4

Now let's apply the formula for the length of a curve to some examples. First thing we're going to do is apply this formula to the example that we started with. Find the length of the curve $y=2x-1$, from $x=1$ to $x=4$, using the formula.

??? success "Solution"

    Since $f(x) = 2x-1$, we have $f'(x) = 2$ which is clearly a continuous function, so we can use our formula.

    Therefore, by the formula, the length of the curve is

    $$
    \begin{align*} L &= \displaystyle \int_{a}^{b} \sqrt{1 + [f'(x)]^{2} }~ dx\\ &= \displaystyle \int_{1}^{4} \sqrt{1 + (2)^{2}}~ dx\\ &= \displaystyle \int_{1}^{4}\!\! \sqrt{5} ~dx\\ &= \Big[\sqrt{5}x\Big]_{1}^{4}\\ &= 3 \sqrt{5} \end{align*}
    $$

    **Note:** As expected, this agrees with the length we found using geometry and the distance formula at the beginning of this discussion.

#### Check Your Understanding B

##### Question—Version 1

Consider the definite integral

$$
\int_{-6}^1 \sqrt{9 x^6+1}\, d x
$$

Which of the following quantities are represented by the given definite integral. Select all that apply.

<!-- -->

a.  The length of the curve $y=9 x^6$ over $[-6,1]$.
b.  The length of the curve $y=1-\dfrac{3}{4} x^4$ over $[-6,1]$.
c.  The length of the curve $y=\dfrac{3}{4} x^4$ over $[-6,1]$.
d.  The length of the curve $y=9 x^2$ over $[-6,1]$.

##### Answer—Version 1

b\) $y=1-\dfrac{3}{4} x^4$ over $[-6,1]$

c\) $y=\dfrac{3}{4} x^4$ over $[-6,1]$

##### Feedback—Version 1

If $f(x)$ is continuous on $[a, b]$, then the length of the curve $y=f(x)$ from $x=a$ to $x=b$ is given by

$$
L=\int_a^b \sqrt{1+\left[f^{\prime}(x)\right]^2}\, d x
$$

For the given integral to represent the length of $y=f(x)$ over $[-6,1]$, we want $\left[f^{\prime}(x)\right]^2=9 x^6$ or $f^{\prime}(x)=\pm 3 x^3$.

Since the derivative of $\dfrac{3}{4} x^4$ is $3 x^3$ and the derivative of $1-\dfrac{3}{4} x^4$ is $-3 x^3$, this integral represents the length of the curve $y=\dfrac{3}{4} x^4$ and the curve $y=1-\dfrac{3}{4} x^4$ over $[-6,1]$.

##### Question—Version 2

Consider the definite integral

$$
\int_5^6 \sqrt{25 \cos ^2(x)+1}\, d x
$$

Which of the following quantities are represented by the given definite integral. Select all that apply.

<!-- -->

a.  The length of the curve $y=5 \sin (x)$ over $[5,6]$.
b.  The length of the curve $y=25 \cos ^2(x)$ over $[5,6]$.
c.  The length of the curve $y=5 \cos (x)$ over $[5,6]$.
d.  The length of the curve $y=1+5 \sin (x)$ over $[5,6]$.

##### Answer—Version 2

a\) The length of the curve $y=5 \sin (x)$ over $[5,6]$.

d\) The length of the curve $y=1+5 \sin (x)$ over $[5,6]$.

##### Feedback—Version 2

If $f(x)$ is continuous on $[a, b]$, then the length of the curve $y=f(x)$ from $x=a$ to $x=b$ is given by

$$
L=\int_a^b \sqrt{1+\left[f^{\prime}(x)\right]^2}\, d x
$$

For the given integral to represent the length of $y=f(x)$ over $[5,6]$, we want $\left[f^{\prime}(x)\right]^2=25 \cos ^2(x)$ or $f^{\prime}(x)=\pm 5 \cos (x)$

Since the derivative of $5 \sin (x)$ is $5 \cos (x)$ and the derivative of $1+5 \sin (x)$ is $5 \cos (x)$, this integral represents the length of the curve $y=5 \sin (x)$ and the curve $y=1+5 \sin (x)$ over $[5,6]$.

##### Question—Version 3

Consider the definite integral

$$
\int_5^6 \sqrt{1+e^{2 x}}\, d x
$$

Which of the following quantities are represented by the given definite integral. Select all that apply.

<!-- -->

a.  The length of the curve $y=-e^x$ over $[5,6]$.
b.  The length of the curve $y=1+e^{2 x}$ over $[5,6]$.
c.  The length of the curve $y=e^{2 x}$ over $[5,6]$.
d.  The length of the curve $y=1-e^x$ over $[5,6]$.

##### Answer—Version 3

a\) The length of the curve $y=-e^x$ over $[5,6]$.

d\) The length of the curve $y=1-e^x$ over $[5,6]$.

##### Feedback—Version 3

If $f(x)$ is continuous on $[a, b]$, then the length of the curve $y=f(x)$ from $x=a$ to $x=b$ is given by

$$
L=\int_a^b \sqrt{1+\left[f^{\prime}(x)\right]^2}\, d x
$$

For the given integral to represent the length of $y=f(x)$ over $[5,6]$, we want $\left[f^{\prime}(x)\right]^2=e^{2 x}$ or $f^{\prime}(x)=\pm e^x$.

Since the derivative of $-e^x$ is $-e^x$ and the derivative of $1-e^x$ is $-e^x$, this integral represents the length of the curve $y=-e^x$ and the curve $y=1-e^x$ over $[5,6]$.

#### Example 5

Let's finish off with a slightly harder problem. Find the length of the curve $y=2 \sqrt{x^{3}}$ over the interval $[1,3]$.

??? success "Solution"

    Here you see a picture of the curve in question. The length of the colored part of the curve is the number that we're looking for.

    ![The region of the curve between x = 1 and x = 3 is colored in red and labelled as L.](../../../assets/cemc/calculus-and-vectors/15290eba-finalexample.png)

    Since $f(x) = 2 \sqrt{x^{3}}= 2 x^{\frac{3}{2}}$, we have $f'(x) = 2 \left(\dfrac{3}{2} x^{\frac{1}{2}}\right) = 3 \sqrt{x}$ which is continuous for $x \geq 0$.

    Therefore, the length of the curve is the value of the following definite integral:

    $$
    \begin{align*} L &= \displaystyle \int_{a}^{b} \sqrt{1 + [f'(x)]^{2}}~dx \\ &= \int_{1}^{3} \sqrt{ 1 + \left[3 \sqrt{x}\right]^{2}} ~dx \\ &= \int_{1}^{3} \sqrt{ 1+ 9x} ~dx \end{align*}
    $$

    This integrand is familiar and we have seen that we can evaluate an integral of this form using a simple substitution.

    Let $u = 1+9x$, then $du= 9~dx$.

    Let's find our new limits of integration. When $x = 1$, we have $u = 1+9(1) = 10$. Additionally, when $x=3$, we have $u = 1+9(3) = 28$.

    By the substitution rule for definite integrals, we have

    $$
    \begin{align*} \displaystyle \int_{1}^{3} \sqrt{ 1+ 9x} ~dx&=\displaystyle \int_{10}^{28} \frac{1}{9} \sqrt{u} ~du\\ &= \dfrac{1}{9} \left[\dfrac{2}{3} u^{\frac{3}{2}} \right]_{10}^{28}\\ &= \dfrac{2}{27} \Big( (28)^{\frac{3}{2}} - (10)^{\frac{3}{2}}\Big)\\ &= \dfrac{2}{27} \Big(56 \sqrt{7} - 10 \sqrt{10}\Big) \approx 8.6 \end{align*}
    $$

    So now we have two formulas that we can use to calculate the average value of a function over an interval, or the length of a curve over an interval.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 6: Check Your Understanding B | Question 02 |

## Review

### Question 01

Given the following table of values for a function $f(x)$, estimate the value of

$$
\int_4^8 f(x) d x
$$

by estimating the average value of $f(x)$ over $[4,8]$.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| $x$ | $4$ | $5$ | $6$ | $7$ | $8$ |
| $f(x)$ | $3.5$ | $1.1$ | $1.7$ | $3$ | $4.1$ |

??? success "Answer"

    $\displaystyle\int_4^8 f(x) d x \approx 10.72$

    **Feedback**

    Since $f_{\text{ave}}=\dfrac{1}{b-a} \displaystyle\int_a^b f(x) dx$, we have $\displaystyle\int_a^b f(x) d x=f_{\text{ave}}(b-a)$, where $f_{\text{ave}}$ is the average value of $f(x)$ over $[a, b]$.

    Using the data given we approximate the average value of $f(x)$ over $[4,8]$:

    $$
    f_{\text{ave}} \approx \dfrac{3.5+1.1+1.7+3+4.1}{5}=2.68
    $$

    Therefore $\displaystyle\int_4^8 f(x) d x \approx(2.68)(8-4)=10.72$

### Question 02—Version 1

Consider the definite integral

$$
\int_{-6}^1 \sqrt{9 x^6+1}\, d x
$$

Which of the following quantities are represented by the given definite integral. Select all that apply.

<!-- -->

a.  The length of the curve $y=9 x^6$ over $[-6,1]$.
b.  The length of the curve $y=1-\dfrac{3}{4} x^4$ over $[-6,1]$.
c.  The length of the curve $y=\dfrac{3}{4} x^4$ over $[-6,1]$.
d.  The length of the curve $y=9 x^2$ over $[-6,1]$.

#### Answer—Version 1

b\) $y=1-\dfrac{3}{4} x^4$ over $[-6,1]$

c\) $y=\dfrac{3}{4} x^4$ over $[-6,1]$

#### Feedback—Version 1

If $f(x)$ is continuous on $[a, b]$, then the length of the curve $y=f(x)$ from $x=a$ to $x=b$ is given by

$$
L=\int_a^b \sqrt{1+\left[f^{\prime}(x)\right]^2}\, d x
$$

For the given integral to represent the length of $y=f(x)$ over $[-6,1]$, we want $\left[f^{\prime}(x)\right]^2=9 x^6$ or $f^{\prime}(x)=\pm 3 x^3$.

Since the derivative of $\dfrac{3}{4} x^4$ is $3 x^3$ and the derivative of $1-\dfrac{3}{4} x^4$ is $-3 x^3$, this integral represents the length of the curve $y=\dfrac{3}{4} x^4$ and the curve $y=1-\dfrac{3}{4} x^4$ over $[-6,1]$.

### Question 02—Version 2

Consider the definite integral

$$
\int_5^6 \sqrt{25 \cos ^2(x)+1}\, d x
$$

Which of the following quantities are represented by the given definite integral. Select all that apply.

<!-- -->

a.  The length of the curve $y=5 \sin (x)$ over $[5,6]$.
b.  The length of the curve $y=25 \cos ^2(x)$ over $[5,6]$.
c.  The length of the curve $y=5 \cos (x)$ over $[5,6]$.
d.  The length of the curve $y=1+5 \sin (x)$ over $[5,6]$.

#### Answer—Version 2

a\) The length of the curve $y=5 \sin (x)$ over $[5,6]$.

d\) The length of the curve $y=1+5 \sin (x)$ over $[5,6]$.

#### Feedback—Version 2

If $f(x)$ is continuous on $[a, b]$, then the length of the curve $y=f(x)$ from $x=a$ to $x=b$ is given by

$$
L=\int_a^b \sqrt{1+\left[f^{\prime}(x)\right]^2}\, d x
$$

For the given integral to represent the length of $y=f(x)$ over $[5,6]$, we want $\left[f^{\prime}(x)\right]^2=25 \cos ^2(x)$ or $f^{\prime}(x)=\pm 5 \cos (x)$

Since the derivative of $5 \sin (x)$ is $5 \cos (x)$ and the derivative of $1+5 \sin (x)$ is $5 \cos (x)$, this integral represents the length of the curve $y=5 \sin (x)$ and the curve $y=1+5 \sin (x)$ over $[5,6]$.

### Question 02—Version 3

Consider the definite integral

$$
\int_5^6 \sqrt{1+e^{2 x}}\, d x
$$

Which of the following quantities are represented by the given definite integral. Select all that apply.

<!-- -->

a.  The length of the curve $y=-e^x$ over $[5,6]$.
b.  The length of the curve $y=1+e^{2 x}$ over $[5,6]$.
c.  The length of the curve $y=e^{2 x}$ over $[5,6]$.
d.  The length of the curve $y=1-e^x$ over $[5,6]$.

#### Answer—Version 3

a\) The length of the curve $y=-e^x$ over $[5,6]$.

d\) The length of the curve $y=1-e^x$ over $[5,6]$.

#### Feedback—Version 3

If $f(x)$ is continuous on $[a, b]$, then the length of the curve $y=f(x)$ from $x=a$ to $x=b$ is given by

$$
L=\int_a^b \sqrt{1+\left[f^{\prime}(x)\right]^2}\, d x
$$

For the given integral to represent the length of $y=f(x)$ over $[5,6]$, we want $\left[f^{\prime}(x)\right]^2=e^{2 x}$ or $f^{\prime}(x)=\pm e^x$.

Since the derivative of $-e^x$ is $-e^x$ and the derivative of $1-e^x$ is $-e^x$, this integral represents the length of the curve $y=-e^x$ and the curve $y=1-e^x$ over $[5,6]$.

## Exercises

1.  Find the average value of the given function over the given interval.

    <!-- -->

    a.  $f(x) = x^3 - 2$ over $[0, 1]$
    b.  $f(x) = x^2 + 2x$ over $[-2, 1]$
    c.  $f(x) = e^x$ over $[-1, 1]$
    d.  $f(x) = \ln(x)$ over $[1, 2]$

2.  Find the average value of the given function over the given interval $[a, b]$ and find all values of $c \in [a, b]$ for which $f(c) = f_{\text{ave}}$.

    <!-- -->

    a.  $f(x) = 2x^2 + 2$ over $[-1, 2]$
    b.  $f(x) = e^x$ over $[0, 1]$

3.  Consider the following table of data points for a function $f(x)$.

    |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | $x$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
    | $f(x)$ | $1.00$ | $1.26$ | $1.44$ | $1.59$ | $1.71$ | $1.82$ | $1.91$ | $2.00$ |

    <!-- -->

    a.  Use the given table to estimate the average value of $f$ over $[1,8]$, and use this to estimate the value of $\displaystyle \int_{1}^{8} f(x) ~ dx$.
    b.  Given that these data points are the values of $f(x) = \sqrt[3]{x}$ for $x = 1, 2, 3, 4, 5, 6, 7,$ and $8$ (to two decimal places), compare your estimate from part a) with the actual value of the integral.

4.  Use the formula for length to find the length of the curve $y = 3x + 1$ for $-1 \leq x \leq 2$. Check your answer by observing that this curve is a line segment whose length can be calculated using the distance formula for points in the plane.

5.  Set up a definite integral that represents the length of the given curve. Do not evaluate the integral.

    <!-- -->

    a.  $y = \cos(x)$ for $0 \leq x \leq \pi$
    b.  $y = x^2 + 2x$ for $-2 \leq x \leq 1$
    c.  $y = 2 \ln(x) - 1$ for $1 \leq x \leq 3$

6.  Find the exact length of the given curve.

    <!-- -->

    a.  $y = 17 - 5x$ for $-3 \leq x \leq 3$
    b.  $y = \frac{4}{3} \sqrt{x^3} + \frac{1}{3}$ for $2 \leq x \leq 6$

7.  Set up a definite integral that represents the length of the given curve. Use the given Riemann sum to approximate the length.

    <!-- -->

    a.  $y = \sin(x)$ for $0 \leq x \leq \pi$ using $L_2$
    b.  $y = \frac{1}{2}x^2 - x + 3$ for $-2 \leq x \leq 1$ using $R_3$

8.  Find the average value of the function $f(x) = \cos\left( \sqrt{x} \right)$ over the interval $\left[ 0, \pi^2 \right]$.

9.  Without actually evaluating the given integral, explain why the following calculation is correct.

    $$
    \int^{1}_{0} \sqrt{1 + \frac{x^2}{1 - x^2}} ~ dx = \frac{\pi}{2}
    $$

??? success "Answers"

    1.  <!-- -->

        a.  $-\dfrac{7}{4}$
        b.  $0$
        c.  $\dfrac{1}{2} \left( e - \dfrac{1}{e} \right) \approx 1.18$
        d.  $2 \ln(2) - 1 \approx 0.39$

    2.  <!-- -->

        a.  $f_{\text{ave}} = 4$, $c = -1$ or $1$
        b.  $f_{\text{ave}} = e - 1$, $c = \ln(e - 1)$

    3.  <!-- -->

        a.  Approximately $11.14$
        b.  $\displaystyle \int^{8}_{1} \sqrt[3]{x} ~ dx = \frac{45}{4} = 11.25$; estimate in part a) was off by approximately $0.1$

    4.  $L = 3\sqrt{10}$

    5.  <!-- -->

        a.  $L = \displaystyle \int^{\pi}_{0} \sqrt{1 + \sin^2(x)} ~ dx$
        b.  $L = \displaystyle \int^{1}_{-2} \sqrt{4x^2 + 8x + 5} ~ dx$
        c.  $L = \displaystyle \int^{3}_{1} \sqrt{1 + \dfrac{4}{x^2}} ~ dx$

    6.  <!-- -->

        a.  $6\sqrt{26}$
        b.  $\dfrac{49}{3}$

    7.  <!-- -->

        a.  $\dfrac{\pi}{2} \left( \sqrt{2} + 1 \right) \approx 3.79$
        b.  $\left( \sqrt{5} + \sqrt{2} + 1 \right) \approx 4.65$

    8.  $-\dfrac{4}{\pi^2}$

    9.  The integral represents the length of the curve $y = \sqrt{1 - x^2}$ over the interval $[0, 1]$, which is one quarter the circumference of the unit circle.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The average value is

            $$
            \begin{align*} f_{\text{ave}} &= \frac{1}{2 - (-1)} \int^{2}_{-1} \left( 2x^2 + 2 \right) ~ dx \\ &= \frac{1}{3} \left[ \frac{2}{3} x^3 + 2x \right]^{2}_{-1} \\ &= \frac{1}{3} \left[ \left( \frac{16}{3} + 4 \right) - \left( -\frac{2}{3} - 2 \right) \right] \\ &= \frac{1}{3} \left( \frac{36}{3} \right) \\ &= 4 \end{align*}
            $$

            To find the value(s) of $c$, set $f(c) = f_{\text{ave}} = 4$ to obtain

            $$
            2c^2 + 2 = 4 \implies 2c^2 = 2 \implies c^2 = 1 \implies c = \pm 1
            $$

            As both of these solutions lie in the interval $[-1, 2]$, the values of $c$ are $1$ and $- 1$.

        b.  The average value is

            $$
            \begin{align*} f_{\text{ave}} &= \frac{1}{1 - 0} \int^{1}_{0} e^x ~ dx \\ &= \big[ e^x \big]^{1}_{0} \\ &= e - 1 \end{align*}
            $$

            To find the value(s) of $c$, set $f(c) = f_{\text{ave}} = e^c = e - 1$ to obtain $c = \ln(e-1)$. Since $\ln(e-1) \approx 0.54$, this value of $c$ lies in the interval $[0, 1]$.

    3.  There is no solution provided for this question.

    4.  Since $f(x) = 3x + 1$, $f'(x) = 3$ and thus

        $$
        \begin{align*} L &= \int^{2}_{-1} \sqrt{1 + \left[ f'(x) \right]^2} ~ dx \\ &= \int^{2}_{-1} \sqrt{1 + [3]^2} ~ dx \\ &= \int^{2}_{-1} \sqrt{10} ~ dx \\ &= 3\sqrt{10} \end{align*}
        $$

        The end points of the line segment are $\left( -1, 3(-1) + 1 \right) = \left( -1, -2 \right)$ and $\left( 2, 3(2) + 1 \right) = (2, 7)$. Calculating the length of the curve using the distance formula:

        $$
        L = d = \sqrt{\Big( 7 - (-2) \Big)^2 + \Big( 2 - (-1) \Big)^2} = \sqrt{9^2 + 3^2} = \sqrt{90} = 3\sqrt{10}
        $$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Let $f(x) = 17 - 5x$. Then, $f'(x) = -5$. Using the formula for the length of a curve,

            $$
            L = \int^{3}_{-3} \sqrt{1 + \left[ f'(x) \right]^2} ~ dx = \int^{3}_{-3} \sqrt{1 + (-5)^2} ~ dx = \int^{3}_{-3} \sqrt{26} ~ dx = 6\sqrt{26}
            $$

            This length could also be calculated using the distance formula for points in the plane.

        b.  Let $f(x) = \frac{4}{3} x^{\frac{3}{2}} + \frac{1}{3}$. Then $f'(x) = 2x^{\frac{1}{2}}$ and thus

            $$
            L = \int^{6}_{2} \sqrt{1 + \left[2 \sqrt{x} \right]^2} ~ dx = \int^{6}_{2} \sqrt{1 + 4x} ~ dx
            $$

            Making the substitution $u = 1 + 4x$, $du = 4 ~ dx$ and the new limits of integration are $x = 2 \implies u = 9, x = 6 \implies u = 25$. Therefore,

            $$
            \begin{align*} L &= \int^{6}_{2} \sqrt{1 + 4x} ~ dx \\ &= \int^{25}_{9} \frac{1}{4} \sqrt{u} ~ du \\ &= \frac{1}{4} \left[ \frac{2}{3} u^{\frac{3}{2}} \right]^{25}_{9} \\ &= \frac{1}{6} \left( (25)^{\frac{3}{2}} - (9)^{\frac{3}{2}} \right) \\ &= \frac{1}{6} \left( 125 - 27 \right) \\ &= \frac{98}{6} \\ &= \frac{49}{3} \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  Using the formula for curve length, $\displaystyle f_{\text{ave}} = \dfrac{1}{\pi^2 - 0} \int^{\pi^2}_{0} \cos\left(\sqrt{x}\right) ~ dx = \dfrac{1}{\pi^2} \int^{\pi^2}_{0} \cos\left(\sqrt{x}\right) ~ dx$.

        First, use the method of substition to evaluate the integral. Let $u = \sqrt{x}$; then $du = \dfrac{1}{2\sqrt{x}} ~ dx = \dfrac{1}{2u} ~ dx$, so $dx = 2u ~ du$. Using the substitution rule,

        $$
        \int \cos\left(\sqrt{x}\right) ~ dx = \int \cos(u) 2u ~ du = 2 \int u \cos(u) ~ du
        $$

        Integration by parts gives

        $$
        \int u \cos(u) ~ du = \cos(u) + u \sin(u) + c
        $$

        Then,

        $$
        \begin{align*} \int \cos\left(\sqrt{x}\right) ~ dx &= 2 \int ~ u \cos(u) ~ du \\ &= 2 \big( \cos(u) + u \sin(u) + c \big) \\ &= 2 \cos(u) + 2u \sin(u) + 2c \\ &= 2 \cos\left(\sqrt{x}\right) + 2 \sqrt{x} \sin\left(\sqrt{x}\right) + 2c \end{align*}
        $$

        Therefore, evaluating the original integral using the antiderivative $F(x) = 2\cos\left(\sqrt{x}\right) + 2\sqrt{x}\sin\left(\sqrt{x}\right)$:

        $$
        \begin{align*} f_{\text{ave}} &= \frac{1}{\pi^2} \int^{\pi^2}_{0} \cos\left(\sqrt{x}\right) ~ dx \\ &= \frac{1}{\pi^2} \Big[ 2 \cos\left(\sqrt{x}\right) + 2\sqrt{x}\sin\left(\sqrt{x}\right) \Big]^{\pi^2}_{0} \\ &= \frac{1}{\pi^2} \left[ 2 \cos\left(\sqrt{\pi^2}\right) + 2 \sqrt{\pi^2} \sin\left(\sqrt{\pi^2}\right) - \left( 2 \cos\left(\sqrt{0}\right) + 2\sqrt{0} \sin\left(\sqrt{0}\right) \right) \right] \\ &= \frac{1}{\pi^2} \left[ 2 \cos{(\pi)} + 2 \sqrt{\pi} \sin{(\pi)} - \left( 2 \cos{(0)} + 2(0) \sin{(0)} \right) \right] \\ &= \frac{1}{\pi^2} \big( -2 + 0 - (2 + 0) \big) \\ &= -\frac{4}{\pi^2} \end{align*}
        $$

        A visual interpretation is shown below:

        ![Graph of y=cos(sqrt(x)) and the average value y=-4/pi^2](../../../assets/cemc/calculus-and-vectors/ee678fd7-solution8.png)

    9.  There is no solution provided for this question.
