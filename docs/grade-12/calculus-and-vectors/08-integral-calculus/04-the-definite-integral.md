---
title: "The Definite Integral"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/184"
course: "Calculus and Vectors"
---

# The Definite Integral

## Lesson Part 1

### Introduction

In the last module, we discussed the notion of a Riemann sum of continuous functions.

It turns out that the Riemann sums of a continuous function $f$ over an interval $[a,b]$ all approach the same value as $n$ gets large.

In this module, we will define the definite integral of $f$ over $[a,b]$ as the limit of these Riemann sums and introduce the process of integration.

### Integration

Let $f(x)$ be a continuous function defined on an interval $[a,b]$.

![A sample Riemann sum with four rectangles on a continuous curve.](../../../assets/cemc/calculus-and-vectors/97268b35-sumgen.png)

Recall that a Riemann sum of $f$ over $[a,b]$ is a finite sum of the form

$$
\sum_{k=1}^n f(c_k)~\Delta x
$$

for some $n$ and some choice of sample points $c_1,\ldots, c_n$.

We would like to examine what happens to the Riemann sums as $n$ goes to infinity.

Fix a number $n$. For the sake of this discussion, let's choose $n=4$.

Each choice of sample points $c_{1},c_{2},c_{3},c_{4}$ corresponds to a (possibly) different Riemann sum of $f$ with $4$ subintervals.

Now, it may not actually be a different number, because you can imagine different sample points sometimes giving the same Riemann sum, but likely, we will have an infinite collection of Riemann sums, all corresponding to $n=4$.

Recall that each Riemann sum is a **real number**, and every Riemann sum with $n=4$ is an approximation to the “net area” between $f$ and the $x$-axis over $[a,b]$ using $4$ (signed) rectangles.

The same is true for every $n$, not just $n = 4$. We are interested in what happens to these approximations as $n$ gets larger.

Here we see examples of various Riemann sums for the same function $f$ over some fixed interval. In particular, we have the graphical representation of Riemann sums for $f$, for $n=4$, $n=10$, $n=25$, and $n=100$.

![A Riemann sum with 4, 10, 25, and 100 rectangles.](../../../assets/cemc/calculus-and-vectors/ad9dafb8-sum_combined_images.png)

Notice that as we increase the number of rectangles in our approximation, of course, the width of the rectangles shrink.

Once we have reached $n=100$, the rectangles are so thin that they appear to be more like vertical line segments.

Moreover, since the intervals over which we are choosing our sample points are so small, the actual sample points we select seem less important.

So from the picture, we see a nice continuous function $f$, and so $x$-values that are close together we expect to have similar function values $f(x)$. So if we're picking the sample point from a small range of $x$-values, their function values are all going to be very close together.

What do we expect as $n$ gets even larger, say $n=1000$ or $n=10~000$?

If we actually wanted to compute these Riemann sums by hand, this could become a nightmare. But we're not going to do these, in general, by hand. We'll allow the computer to do it for us, and we're going to observe what's happening.

As $n$ gets very large, we might expect all Riemann sums of the given function, $f$, over the interval, to approach some common value, regardless of the particular sample points chosen.

So do you believe this, looking at these Riemann sums shown? What do we expect this common value to be?

This common limit will represent the “net area” of the region bounded by the curve, $f$, and the $x$-axis over the given interval. We see that each Riemann sum down the line is a better and better approximation for this area.

**Question:** For which functions, $f$, do the Riemann sums of $f$ over $[a,b]$ indeed have a common limit, say $L$?

Well, if $f$ is a nice continuous function that bounds a well-defined area, we would expect this limit to exist.

The limit of the Riemann sums of $f$ is often denoted by

$$
\displaystyle \lim_{n\to \infty} \sum_{k=1}^n f(c_k)~\Delta x
$$

Now, this Riemann sum has $n$ rectangles, as we see from the $n$ at the top of the sigma sign. And so we can think about this as an arbitrarily chosen Riemann sum with $n$ rectangles. We think about this sequence of Riemann sums approaching some value. Now we could formalize this much better, but for our purposes this informal discussion will be enough.

If $\displaystyle \lim_{n \rightarrow \infty} \displaystyle \sum_{k=1}^{n}f(c_{k})~\Delta x$ exists, then we say that $f$ is integrable over $[a,b]$.

## Lesson Part 2

### Definition and Notation

Now we are ready to formally define the notion of integration.

Recall that a Riemann sum of $f$ over $[a,b]$ is a sum of the following form

$$
\sum_{k=1}^n f(c_k) \delta x
$$

Each term, $f(c_k) \delta x$, is an area of a signed rectangle. And here we're taking the sum of $n$ of them.

These sums approximate the net area between the curve $y=f(x)$ and the $x$-axis over the interval from $a$ to $b$.

If the collection of Riemann sums approaches a common value as $n$ approaches infinity, then this number is the exact value of the net area.

In this case, we make the following definition and introduce notation to represent this number.

The definite integral of $f$ over $\left[a, b\right]$ is defined to be the limit of the Riemann sums of $f$ over $\left[a, b\right]$, provided that this limit exists. We write

$$
\displaystyle \int_{a}^{b} f(x)~dx = \lim_{n \rightarrow \infty} \sum_{k=1}^{n}f(c_{k})~\Delta x~
$$

The integral opens with an elongated “S” with an “a” at the bottom and a “b” on the top and finishes with the differential $dx$, and in between contains the function $f(x)$. This notation of the definite integral is, of course, also used to represent the net area bounded by $f(x)$. And this interpretation will be discussed much more in the next module.

So now we have to agree on some standard terminology for talking about integration. Now we're going to pick apart this symbol for the definite integral.

$\displaystyle \sum \leadsto \int \qquad\qquad\qquad\qquad \Delta x \leadsto dx$

$\LARGE \displaystyle \int_{\color{Violet}a}^{\color{BrickRed}b} {\color{Mulberry} f(x)}$ $\LARGE~dx$

<!-- -->

-   $\displaystyle \int$ is called the **integral sign** (our elongated “S”).
-   ${\color{Violet} a}$ is the **lower limit** of integration.
-   ${\color{BrickRed} b}$ is the **upper limit** of integration.
-   ${\color{Mulberry} f(x)}$, the function, is called the **integrand**.
-   $dx$ tells us that we are integrating with respect to $x$, the **variable of integration**.
-   The integral, $\displaystyle \int_a^b f(x)~dx$, is read “the **integral** of $f$ from $a$ to $b$”.\
    Often we will instead say something like “the integral from $a$ to $b$ of $f(x)~dx$,” or “the integral from $a$ to $b$ of $f(x)$ with respect to $x$” because that's how we're going to end up writing these integrals.
-   Each definite integral represents some area computation. When you find the value of the integral, you have **evaluated** the integral.

### Integration

Now we're going to state a theorem that we've already intuitively justified for ourselves.

If $f$ is continuous on $[a,b]$, then $f$ is integrable on $[a,b]$.

This means that if $f$ is continuous, then the Reimann sums for $f$ all have a common limit (remember our definition of being integrable).

Take a second to go back to our earlier discussion, and convince yourself that a continous function that has a nice well-defined area between the function and the $x$-axis, will be integrable.

So we want to pause for a second here and have a little bit of an aside. Now this is a true aside, in that if you want to, you can ignore this entire remark and continue on and work with continuous functions. But just for completeness, it's probably good to have a little discussion about what happens in the non-continuous case.

**Aside**

From our discussion, you may be tempted to think that an integrable function must be continuous, but this is not true.

We can define Riemann sums for discontinuous functions and there are simple examples of functions that are *not* continuous but *are* integrable.

An example is the following piecewise function:

$$
f(x) = \begin{cases} 0 & \text{if }x\lt 0 \\ 1 & \text{if }x\geq 0 \end{cases}
$$

Now this is not continuous because it has a jump at $x=0$, but it actually is integrable.

When picturing what an integrable function “looks like” in general, it is best not to picture a continuous function, but a function that bounds a “well-defined net area”.

These are not exactly the same thing.

Can you see how the piecewise function given is not continuous over $[-1,1]$ but still defines a precise net area over the interval? So draw a sketch of it. Can you actually figure out what this net area would be?

With this well-defined area idea in mind, can you think of a function that is NOT integrable?

There are lots, but this may be tough as most of the functions we are familiar with are, in fact, integrable functions!

So if you listened to all that, that's great. If you didn't, that's fine because we're going to restrict ourselves entirely to continuous functions, except for maybe if we ask you to do something a little more exotic in some of the end of unit exercises.

### Investigation

Now would be a good time to try out the investigation.

Investigate the relationship between Riemann sums and net areas under curves.

Think about what happens to the Riemann sums, graphically and numerically, as $n$ approaches infinity.

In the investigation, you'll see values of the Riemann sums and the exact values of the definite integrals. You can compare these values.

So ask yourself the following question: How large does $n$ have to be for the Riemann sum to approximate the definite integral to a particular accuracy?

Experiment with sample points being chosen as left endpoints, right endpoints, midpoints, and random sample points.

## Investigation

See the investigation in the side navigation.

## Lesson Part 3

### Examples

So we now have our definitions for Riemann sums and our definition of the definite integral of a function. So let's now actually work with some examples. So this example is two parts. The first part is going to be computing a Riemann sum. And the second part is actually an attempt to compute the exact value of a definite integral.

#### Example 1 — Part A

Approximate the definite integral $\displaystyle \int_{0}^{2} (x - x^{2})~dx$ by using a Riemann sum with $n=4$ and taking the sample values ($c_{k}$'s) to be the midpoints of the subintervals.

??? success "Solution"

    This should sound similar to when we were computing rectangular approximations. So here, we're doing the same thing, except for we need to approximate the positive areas and the negative areas.

    We go back to our formula or algorithm for coming up with Riemann sums. We have $n=4$ and so the subinterval length is $\Delta x = \frac{b-a}{n} = \frac{2-0}{4} = \frac{1}{2}$.

    The four subintervals are $\left[0,\frac{1}{2}\right]$,$\left[\frac{1}{2}, 1\right]$, $\left[1,\frac{3}{2}\right]$, and $\left[\frac{3}{2}, 2\right]$. Now, the sample points we're picking are going to be the midpoints of these intervals. The four midpoints are $c_{1} = \frac{1}{4}, c_{2} = \frac{3}{4} ,c_{3} = \frac{5}{4}$, and $c_{4} = \frac{7}{4}$.

    ![The function f(x)=x-x squared on 0,2 with 4 rectangles of width 0.5, based on the subintervals and midpoints.](../../../assets/cemc/calculus-and-vectors/f6d9faff-mpoint_1.png)

    Now, because this is almost identical to our rectangular approximations, we're going to use the same notation here. So we're using the midpoints as our sample points. So we're going to use $M$. And we're using four rectangles, so we're going to have a subscript of $4$.

    Therefore, our Riemann sum is

    $$
    \begin{align*} M_{4}&= \displaystyle \sum_{k=1}^{4} f(c_{k})~\Delta x \\ & = f\left(\dfrac{1}{4}\right) \Delta x+ f\left(\dfrac{3}{4}\right) \Delta x+ f\left(\dfrac{5}{4}\right) \Delta x+ f\left(\dfrac{7}{4}\right) \Delta x \\ & = \left[ \dfrac{3}{16} + \dfrac{3}{16} + \left ( - \dfrac{5}{16}\right ) + \left (- \dfrac{21}{16}\right ) \right] \Delta x \end{align*}
    $$

    Now, notice that two of the function values are positive, while two of them are negative. So in our approximation, if we remember what Riemann sums are doing, we're getting two positive areas for rectangles and two negative areas for rectangles.

    $$
    \begin{align*} M_{4}&= \left[ \dfrac{3}{16} + \dfrac{3}{16} + \left ( - \dfrac{5}{16}\right ) + \left (- \dfrac{21}{16}\right ) \right] \Delta x \\ & = \left[-\dfrac{20}{16}\right] \dfrac{1}{2} \\ & = -\dfrac{10}{16} \\ &= -0.625 \end{align*}
    $$

    So now we're thinking of this Riemann sum as an approximation for our definite integral.

    We conclude that $\displaystyle \int_0^2 (x-x^2)~dx \approx -0.625$.

### Check Your Understanding A

#### Question—Version 1

Approximate the definite integral $\displaystyle\int_{-4}^6(x+4) d x$ using the Riemann sum $\mathrm{R}_5$.

#### Answer—Version 1

$\displaystyle\int_{-4}^6 x+4 d x \approx \mathrm{R}_5=60$

#### Feedback—Version 1

Riemann sums of $f(x)$ over $[a, b]$ can be used to approximate the definite integral $\displaystyle\int_a^b f(x) d x$.

$\mathrm{R}_5$ is the Riemann sum using $5$ subintervals, where the sample points are taken to be right endpoints of the subintervals.

The lengths of the $5$ subintervals are

$$
\dfrac{(6)-(-4)}{5}=2
$$

Therefore we have

$$
x_0=-4, x_1=-2, x_2=0, x_3=2, x_4=4, x_5=6
$$

The sample points are the right endpoints

$$
\begin{align*} c_1&=x_1=-2 \\ c_2&=x_2=0 \\ c_3&=x_3=2 \\ c_4&=x_4=4 \\ c_5&=x_5=6 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{R}_5 &=\sum_{k=1}^5 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(-2) \Delta x+f(0) \Delta x+f(2) \Delta x+f(4) \Delta x+f(6) \Delta x \\ &=\Delta x(f(-2)+f(0)+f(2)+f(4)+f(6)) \\ &=(2)(2+4+6+8+10) \\ &=60 \end{align*}
$$

Therefore

$$
\int_{-4}^6 x+4 d x \approx \mathrm{R}_5=60
$$

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/1538dad2-Definite-Integral-quiz02-case-Rn.png)

**Image description:** The interval $[-4,6]$ is subdivided into $5$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its top right corner located at the value of $y=f(x)$ at the right endpoint of the subinteval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

#### Question—Version 2

Approximate the definite integral $\displaystyle\int_{-1}^1(2 x-2) d x$ using the Riemann sum $\mathrm{L}_4$.

#### Answer—Version 2

$\displaystyle\int_{-1}^1 2 x-2 d x \approx \mathrm{L}_4=-5$

#### Feedback—Version 2

Riemann sums of $f(x)$ over $[a, b]$ can be used to approximate the definite integral $\displaystyle\int_a^b f(x) d x$.

$\mathrm{L}_4$ is the Riemann sum using $4$ subintervals, where the sample points are taken to be left endpoints of the subintervals.

The lengths of the $4$ subintervals are

$$
\dfrac{(1)-(-1)}{4}=0.5
$$

Therefore we have

$$
x_0=-1, x_1=-0.5, x_2=0, x_3=0.5, x_4=1
$$

The sample points are the left endpoints

$$
\begin{align*} c_1&=x_0=-1 \\ c_2&=x_1=-0.5 \\ c_3&=x_2=0 \\ c_4&=x_3=0.5 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{L}_4 &=\sum_{k=1}^4 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(-1) \Delta x+f(-0.5) \Delta x+f(0) \Delta x+f(0.5) \Delta x \\ &=\Delta x(f(-1)+f(-0.5)+f(0)+f(0.5)) \\ &=(0.5)(-4-3.0-2-1.0) \\ &=-5 \end{align*}
$$

Therefore

$$
\int_{-1}^1 2 x-2 d x \approx \mathrm{L}_4=-5
$$

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/5c4b78db-Definite-Integral-quiz02-case-Ln.png)

**Image description:** The interval $[-1,1]$ is subdivided into $4$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its bottom left corner located at the value of $y=f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the bottom left corner of each rectangle.

#### Example 1 — Part B

Evaluate $\displaystyle \int_{0}^{2} (x - x^{2})~dx$.

??? success "Solution"

    So right now, what does that mean?

    Recall that the definition of the integral is the limit of the Reimann sums.

    We're going to have to use some formal limits here and actually compute the limit of the Riemann sums. Now, we're going to have to use our theorem here.

    First, notice that this function is continuous on $[0,2]$ and so, by our theorem, it is integrable over $[0,2]$.

    This means that all of the Riemann sums of the function $f(x) = x-x^{2}$ over $[0,2]$ have the same limit, so we can choose to work with whichever sample points we would like.

    Let's keep things simple and use the right endpoints of the intervals. Let's find a formula for $R_{n}$. Remember back to our rectangular approximations, the subscript $n$ tells us that we're using $n$ subintervals, or $n$ rectangles.

    So just like we did for the rectangular approximations, in order to think about the limit of what happens to these $R_{n}$'s as $n$ goes to infinity, we first need to get our hands on some formula for $R_{n}$ in terms of $n$. So let's do it.

    So here, let's start with computing $\Delta x$. Again, $\Delta x$ will be the length of the interval over $n$. We have $\Delta x = \dfrac{2-0}{n} = \dfrac{2}{n}$.

    How does this partition our interval from $0$ to $2$? Well again, we have $x_{0}$ as our left endpoint $0$, and $x_{1}$ will be $\dfrac{2}{n}$ to the right of $x_{0}$ and so on and so forth. Therefore, we have

    $$
    x_{0} = {\color{NavyBlue} 0}, \quad x_{1} = x_{0} + \frac{2}{n} = 0+ \frac{2}{n} = {\color{NavyBlue} \frac{2}{n}}, \quad x_{2} = x_{1} + \frac{2}{n} = \frac{2}{n} + \frac{2}{n} = {\color{NavyBlue} \frac{4}{n}}, \ldots
    $$

    In general, $x_{k} =\dfrac{2k}{n}$ for $k = 0,1,\ldots, n$.

    We are using the right endpoints as our sample points, so the sample points are $c_{1} = x_{1}$, $c_{2}=x_{2}, \ldots, c_{n} = x_{n}$.

    In general, we have $c_{k} = x_{k}$ for $k=1,2,\ldots, n$.

    Now we're ready to compute our Riemann sum.

    Recall that $x_k = \frac{2k}{n}$, $\Delta x = \dfrac{2}{n}$, and our function is $f(x) = x - x^2$.

    Therefore, our Riemann sum is given by the following equations and their corresponding sigma notations for $R_n$:

    Equations

    $$
    \begin{align*} R_n &= \displaystyle f(c_1)~\Delta x + f(c_2) ~\Delta x + \cdots + f(c_n)~\Delta x \tag{1} \\ &= f\left(x_1\right)~\Delta x \left(x_2\right)~\Delta x + \cdots f\left(x_n\right)~\Delta x \tag{2} \\ &= \displaystyle \left(f\left(\dfrac{2}{n}\right)\right)\left(\dfrac{2}{n}\right) + \left( f\left(\dfrac{4}{n}\right)\right)\left(\dfrac{2}{n}\right) + \cdots + \left( f\left(\dfrac{2n}{n}\right)\right)\left(\dfrac{2}{n}\right) \tag{3}\\ &= \dfrac{2}{n} \left[f\left(\dfrac{2}{n}\right)+ f\left(\dfrac{4}{n}\right)+\cdots + f\left(\dfrac{2n}{n}\right) \right] \tag{4}\\ &= \dfrac{2}{n} \left[ \left(\dfrac{2}{n} - \left(\dfrac{2}{n}\right)^{2}\right) + \left(\dfrac{4}{n} - \left(\dfrac{4}{n}\right)^{2}\right) + \cdots +\left(\dfrac{2n}{n} - \left(\dfrac{2n}{n}\right)^{2}\right)\right] \tag{5}\\ &= \displaystyle \dfrac{2}{n} \left[\dfrac{2 + 4 + \cdots + 2n}{n} - \dfrac{2^2 + 4^2 + \cdots + (2n)^2}{n^2}\right] \tag{6}\\ &=\dfrac{2}{n}\left[\dfrac{2}{n}(1 + 2 + \cdots + n) - \dfrac{4}{n^2}(1^2 + 2^2 + \cdots + n^2)\right] \tag{7}\\ &= \dfrac{4}{n^{2}}(1+2+\ldots + n) - \dfrac{8}{n^{3}}(1^{2} + 2^{2} + \ldots + n^{2}) \tag{8}\\ \end{align*}
    $$

    Sigma Notation

    $$
    \begin{align*} &\phantom{=} \displaystyle\sum_{k = 1}^{n} f(c_k)~\Delta x \tag{1}\\ &=\displaystyle\sum_{k = 1}^{n} f(x_k)~\Delta x \tag{2}\\ & = \displaystyle \sum_{k=1}^n \left(f\left(\tfrac{2k}{n}\right)\right)\left(\tfrac{2}{n}\right) \tag{3}\\ &= \displaystyle \tfrac{2}{n} \left[\sum_{k=1}^n f\left(\tfrac{2k}{n}\right)\right] \tag{4}\\ &=\displaystyle \tfrac{2}{n} \left[ \sum_{k=1}^{n} \left(\tfrac{2k}{n} - \left(\tfrac{2k}{n}\right)^2\right)\right] \tag{5}\\ & = \displaystyle \tfrac{2}{n} \left[\tfrac{1}{n} \sum_{k = 1}^{n} 2k - \tfrac{1}{n^2} \sum_{k=1}^{n} (2k)^2\right] \tag{6}\\ & = \displaystyle \tfrac{2}{n} \left[\tfrac{2}{n} \sum_{k=1}^{n} k - \tfrac{4}{n^2} \sum_{k=1}^n k^2\right] \tag{7}\\ & =\displaystyle \tfrac{4}{n^2} \sum_{k=1}^{n} k - \tfrac{8}{n^3} \sum_{k=1}^{n} k^2 \tag{8} \end{align*}
    $$

    Now it looks like we're stuck, but if we think back to a few modules ago, we have these sums that we recognize. So if we can recall the formulas for taking the sum of the first $n$ integers and taking the sum of the squares of the first $n$ integers, then we can move on.

    So here we see plugging in the formulas, the sum of the first $n$ integers is $\frac{n(n+1)}{2}$. While the sum of squares of the first $n$ integers is $\frac{n(n+1)(2n+1)}{6}$.

    $$
    \begin{align*} R_n &= \dfrac{4}{n^{2}}\left(\dfrac{n(n+1)}{2}\right) - \dfrac{8}{n^{3}}\left( \dfrac{n(n+1)(2n+1)}{6}\right) \\ &= \dfrac{2(n+1)}{n} - \dfrac{4}{3}\left ( \dfrac{(n+1)(2n+1)}{n^{2}} \right ) \end{align*}
    $$

    |   |   |   |
    | --- | --- | --- |
    | $R_{n}$ | $= \displaystyle f(c_1)~\Delta x + f(c_2) ~\Delta x + \cdots + f(c_n)~\Delta x$ | $\phantom{=} \displaystyle\sum_{k = 1}^{n} f(c_k)~\Delta x$ |
    |   | $= f\left(x_1\right)~\Delta x + f\left(x_2\right)~\Delta x + \cdots + f\left(x_n\right)~\Delta x$ | $=\displaystyle\sum_{k = 1}^{n} f(x_k)~\Delta x$ |
    |   | $= \displaystyle \left(f\left(\dfrac{2}{n}\right)\right)\left(\dfrac{2}{n}\right) + \left( f\left(\dfrac{4}{n}\right)\right)\left(\dfrac{2}{n}\right) + \cdots + \left( f\left(\dfrac{2n}{n}\right)\right)\left(\dfrac{2}{n}\right)$ | $= \displaystyle \sum_{k=1}^n \left(f\left(\dfrac{2k}{n}\right)\right)\left(\dfrac{2}{n}\right)$ |
    |   | $= \dfrac{2}{n} \left[f\left(\dfrac{2}{n}\right)+ f\left(\dfrac{4}{n}\right)+\cdots + f\left(\dfrac{2n}{n}\right) \right]$ | $= \displaystyle \dfrac{2}{n} \left[\sum_{k=1}^n f\left(\dfrac{2k}{n}\right)\right]$ |
    |   | $= \dfrac{2}{n} \left[ \left(\dfrac{2}{n} - \left(\dfrac{2}{n}\right)^{2}\right) + \left(\dfrac{4}{n} - \left(\dfrac{4}{n}\right)^{2}\right) + \cdots +\left(\dfrac{2n}{n} - \left(\dfrac{2n}{n}\right)^{2}\right)\right]$ | $=\displaystyle \dfrac{2}{n} \left[ \sum_{k=1}^{n} \left(\dfrac{2k}{n} - \left(\dfrac{2k}{n}\right)^2\right)\right]$ |

    It looks like we've simplified it enough that we can actually take the limit now.

    So now, for any $n$, if we plug in that $n$ to this expression, we will actually get a real number out that is that particular Riemann sum. But we're interested in the actual definite integral, so we're interested in the limit of $R_n$ as $n$ goes to infinity.

    Therefore,

    $$
    \begin{align*}\displaystyle \int_{0}^{2} (x - x^{2})~dx &=\displaystyle \lim_{n \rightarrow \infty} R_{n} \\&= \displaystyle \lim_{n \rightarrow \infty} \left[\frac{2(n+1)}{n} - \frac{4}{3}\left ( \frac{2n^{2} + 3n + 1}{n^{2}} \right ) \right] \\&= 2 - \frac{4}{3}(2) \\&= -\frac{2}{3} \approx -0.667\end{align*}
    $$

    If we look back to our approximation for the integral, we actually had an estimate of $-0.625$. It turns out that our estimate of $-0.625$, using only $4$ rectangles, wasn't too far off from the exact value!

## Lesson Part 4

So we're going to conclude this module with a challenge example. Now this is mainly here to give you a taste of how difficult it can be to actually compute definite integrals using limits of Riemann sums. So if you're up for it, have a look at it and try and see if you can find an answer to this on your own.

### Challenge Example

Given that $\displaystyle \lim_{n \rightarrow \infty} \frac{1/n}{e^{1/n}-1} = 1$, evaluate the integral $\displaystyle \int_{1}^{2} e^{x}~dx$ by finding $\displaystyle \lim_{n \rightarrow \infty} L_{n}$ (that is, using the left endpoints as the sample points).

So I'd say stop now if you want to try it. And the only hint I'll give is that if you get far enough, you'll probably need to use the sum of a geometric series. If you get stuck on your own, then feel free to have a look at the solution and see if you can follow it through.

??? success "Solution"

    Here, we have no choice but to find the limit of the Riemann sums.

    As $e^{x}$ is continuous, it is integrable and so we can really choose any sample points we would like.

    Here, we are asked to use the Riemann sums of the form $L_{n}$, using the left endpoints as the sample points.

    We have $x_{0} = 1$, $x_{n} = 2,$ and $\Delta x = \dfrac{b-a}{n} = \dfrac{2-1}{n} = \dfrac{1}{n}$, so

    $$
    x_{0} = 1, \quad x_{1} = 1 + \frac{1}{n}, \quad x_{2} = 1+ \frac{2}{n}, \quad \ldots \quad x_{k-1} = 1 + \frac{k-1}{n}, \quad \ldots \quad x_{n}= 1 + \frac{n}{n} = 2
    $$

    $$
    \begin{align*}L_{n} &= \displaystyle \sum_{k=1}^{n} f(c_{k})~\Delta x = \displaystyle \sum_{k=1}^{n} f(x_{k-1})~\Delta x \\& = \displaystyle \sum_{k=1}^{n} \left(e^{1+ (k-1)/n}\right)\left( \frac{1}{n}\right)\\& = \frac{1}{n} \left ( e^{1+0/n}\right ) + \frac{1}{n} \left( e^{1+1/n} \right ) + \frac{1}{n}\left ( e^{1+2/n} \right ) + \cdots + \frac{1}{n} \left ( e^{1+(n-1)/n}\right ) \\& = \frac{1}{n}\left[ e^{1} e^{0/n} + e^{1} e^{1/n}+ e^{1} e^{2/n} + \cdots + e^{1} e^{(n-1)/n} \right] \qquad \text{since } e^{a+b} = e^{a}e^{b}\\&= \frac{e}{n} \left[1 + e^{1/n}+ e^{2/n} + \cdots + e^{(n-1)/n} \right]\end{align*}
    $$

    You may recognize the sum in the brackets as a geometric sum!

    The first term is $a=1$ and the common ratio is $r=e^{1/n}$.

    If we plug these values into the formula for a geometric sum

    $$
    a + ar + ar^{2} + \ldots + ar^{n-1} = a\left ( \frac{1-r^{n}}{1-r} \right )
    $$

    we get

    $$
    1 + e^{1/n}+ e^{2/n} + \cdots + e^{n-1/n} = 1 \left(\frac{1-\left(e^{1/n}\right)^{n}}{1- e^{1/n}}\right) = \frac{1-e}{1-e^{1/n}}
    $$

    Therefore, we have

    $$
    L_{n} = \frac{e}{n}\left ( \frac{1-e}{1-e^{1/n}} \right ) = (e - e^{2}) \frac{1/n}{1-e^{1/n}} = (e^{2}-e) \frac{1/n}{e^{1/n}-1}
    $$

    and

    $$
    \int_{1}^{2} e^{x}~dx=\displaystyle \lim_{n \rightarrow \infty} L_{n} = \displaystyle \lim_{n \rightarrow \infty}(e^{2}-e) \frac{1/n}{e^{1/n}-1} = (e^{2}-e) \displaystyle \lim_{n \rightarrow \infty} \frac{1/n}{e^{1/n}-1} = (e^{2}-e) (1) = e^{2}-e
    $$

    *Believe it or not, we will soon learn a way to evaluate this integral in a single line!*

    |   |   |   |
    | --- | --- | --- |
    |   | $= \dfrac{2}{n} \left[ \left(\dfrac{2}{n} - \left(\dfrac{2}{n}\right)^{2}\right) + \left(\dfrac{4}{n} - \left(\dfrac{4}{n}\right)^{2}\right) + \cdots +\left(\dfrac{2n}{n} - \left(\dfrac{2n}{n}\right)^{2}\right)\right]$ | $=\displaystyle \dfrac{2}{n} \left[ \sum_{k=1}^{n} \left(\dfrac{2k}{n} - \left(\dfrac{2k}{n}\right)^2\right)\right]$ |
    |   | $= \displaystyle \dfrac{2}{n} \left[\dfrac{2 + 4 + \cdots + 2n}{n} - \dfrac{2^2 + 4^2 + \cdots + (2n)^2}{n^2}\right]$ | $= \displaystyle \dfrac{2}{n} \left[\dfrac{1}{n} \sum_{k = 1}^{n} 2k - \dfrac{1}{n^2} \sum_{k=1}^{n} (2k)^2\right]$ |
    |   | $=\dfrac{2}{n}\left[\dfrac{2}{n}(1 + 2 + \cdots + n) - \dfrac{4}{n^2}(1^2 + 2^2 + \cdots + n^2)\right]$ | $= \displaystyle \dfrac{2}{n} \left[\dfrac{2}{n} \sum_{k=1}^{n} k - \dfrac{4}{n^2} \sum_{k=1}^n k^2\right]$ |
    |   | $= \dfrac{4}{n^{2}}(1+2+\ldots + n) - \dfrac{8}{n^{3}}(1^{2} + 2^{2} + \ldots + n^{2})$ | $=\displaystyle \dfrac{4}{n^2} \sum_{k=1}^{n} k - \dfrac{8}{n^3} \sum_{k=1}^{n} k^2$ |
    |   | $= \dfrac{4}{n^{2}}\left(\dfrac{n(n+1)}{2}\right) - \dfrac{8}{n^{3}}\left( \dfrac{n(n+1)(2n+1)}{6}\right)$ |   |
    |   | $= \dfrac{2(n+1)}{n} - \dfrac{4}{3}\left ( \dfrac{(n+1)(2n+1)}{n^{2}} \right )$ |   |

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 02 |

## Review

### Question 01

The following graph represents a Riemann sum approximating the value of $\displaystyle\int_a^b f(x) d x$.

![Approximation of the area under the cubic function, described in detail below.](../../../assets/cemc/calculus-and-vectors/d8c53e4b-IC-review-1.png)

**Image description:** The interval $[-1,3]$ is subdivided into four equal subintervals. Rectangles are constructed in each subinterval with one edge lying on the $x$-axis. In the subintervals $[-1,0]$, $[0,1]$, $[1,2]$, and $[2,3]$, the heights of the rectangles are approximately $4.4$, $5.6$, $1.9$, and $-0.9$, respectively. The graph $y=f(x)$ passes through the midpoint of the top edge of each rectangle.

<!-- -->

i.  What are $a,\,b$?
ii. From the graph, approximate $\displaystyle\int_a^b f(x) d x$, rounding to the nearest integer.

??? success "Answer"

    <!-- -->

    i.  $a=-1$

        $b=3$

    ii. $\displaystyle\int_a^b f(x) d x \approx 11$

    **Feedback**

    <!-- -->

    i.  The number $a$ is the left endpoint: $a=-1$.

        The number $b$ is the right endpoint: $b=3$.

    ii. We approximate the signed area of each rectangle in the Riemann sum to get the approximation:

        $$
        \begin{align*} \int_a^b f(x) d x & \approx \sum_{k=1}^4 f\left(c_k\right) \Delta \mathrm{x} \\ & \approx 4.4+5.6+1.9-0.9 \\ & \approx 11 \end{align*}
        $$

### Question 02—Version 1

Approximate the definite integral $\displaystyle\int_{-4}^6(x+4) d x$ using the Riemann sum $\mathrm{R}_5$.

#### Answer—Version 1

$\displaystyle\int_{-4}^6 x+4 d x \approx \mathrm{R}_5=60$

#### Feedback—Version 1

Riemann sums of $f(x)$ over $[a, b]$ can be used to approximate the definite integral $\displaystyle\int_a^b f(x) d x$.

$\mathrm{R}_5$ is the Riemann sum using $5$ subintervals, where the sample points are taken to be right endpoints of the subintervals.

The lengths of the $5$ subintervals are

$$
\dfrac{(6)-(-4)}{5}=2
$$

Therefore we have

$$
x_0=-4, x_1=-2, x_2=0, x_3=2, x_4=4, x_5=6
$$

The sample points are the right endpoints

$$
\begin{align*} c_1&=x_1=-2 \\ c_2&=x_2=0 \\ c_3&=x_3=2 \\ c_4&=x_4=4 \\ c_5&=x_5=6 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{R}_5 &=\sum_{k=1}^5 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(-2) \Delta x+f(0) \Delta x+f(2) \Delta x+f(4) \Delta x+f(6) \Delta x \\ &=\Delta x(f(-2)+f(0)+f(2)+f(4)+f(6)) \\ &=(2)(2+4+6+8+10) \\ &=60 \end{align*}
$$

Therefore

$$
\int_{-4}^6 x+4 d x \approx \mathrm{R}_5=60
$$

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/1538dad2-Definite-Integral-quiz02-case-Rn.png)

**Image description:** The interval $[-4,6]$ is subdivided into $5$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its top right corner located at the value of $y=f(x)$ at the right endpoint of the subinteval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

### Question 02—Version 2

Approximate the definite integral $\displaystyle\int_{-1}^1(2 x-2) d x$ using the Riemann sum $\mathrm{L}_4$.

#### Answer—Version 2

$\displaystyle\int_{-1}^1 2 x-2 d x \approx \mathrm{L}_4=-5$

#### Feedback—Version 2

Riemann sums of $f(x)$ over $[a, b]$ can be used to approximate the definite integral $\displaystyle\int_a^b f(x) d x$.

$\mathrm{L}_4$ is the Riemann sum using $4$ subintervals, where the sample points are taken to be left endpoints of the subintervals.

The lengths of the $4$ subintervals are

$$
\dfrac{(1)-(-1)}{4}=0.5
$$

Therefore we have

$$
x_0=-1, x_1=-0.5, x_2=0, x_3=0.5, x_4=1
$$

The sample points are the left endpoints

$$
\begin{align*} c_1&=x_0=-1 \\ c_2&=x_1=-0.5 \\ c_3&=x_2=0 \\ c_4&=x_3=0.5 \end{align*}
$$

and therefore the Riemann sum is

$$
\begin{align*} \mathrm{L}_4 &=\sum_{k=1}^4 f\left(c_k\right) \Delta \mathrm{x} \\ &=f(-1) \Delta x+f(-0.5) \Delta x+f(0) \Delta x+f(0.5) \Delta x \\ &=\Delta x(f(-1)+f(-0.5)+f(0)+f(0.5)) \\ &=(0.5)(-4-3.0-2-1.0) \\ &=-5 \end{align*}
$$

Therefore

$$
\int_{-1}^1 2 x-2 d x \approx \mathrm{L}_4=-5
$$

![Area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/5c4b78db-Definite-Integral-quiz02-case-Ln.png)

**Image description:** The interval $[-1,1]$ is subdivided into $4$ equal subintervals. For each subinterval, a rectangle is constructed with one side lying in the subinterval and its bottom left corner located at the value of $y=f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the bottom left corner of each rectangle.

## Exercises

1.  Use the given table of values to approximate the definite integral $\displaystyle \int^{4}_{1} ~ f(x) ~ dx$ using three different Riemann sum approximations.

    |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | $x$ | $1$ | $1.5$ | $2$ | $2.5$ | $3$ | $3.5$ | $4$ |
    | $f(x)$ | $2$ | $1$ | $-1$ | $-2$ | $0$ | $3$ | $5$ |

2.  The definite integral $\displaystyle \int^{2}_{0} ~ \left(x^3 - 2x \right)~dx$ is equal to $0$. Calculate the Riemann sums $M_2$ and $M_5$, and compare these approximations to the exact value of the integral.

3.  Approximate the definite integral $\int_{0}^{2} ~ x^2 ~dx$ using the Riemann sums $R_4$, $L_4$, and $M_4$, in turn. Use sketches to determine which of $R_4$, $L_4$, and $M_4$ is:

    <!-- -->

    -   a lower bound for the integral
    -   an upper bound for the integral
    -   the best approximation for the integral

4.  Express the definite integral $\displaystyle \int_{0}^{\pi} \cos(2x)~dx$ as a limit of Riemann sums (do not evaluate the limit).

5.  Evaluate $\displaystyle \int_{2}^{5} (2x-4)~dx$ by finding an expression for the Riemann sum $L_{n}$, and taking the limit as $n$ approaches infinity. Verify your answer by calculating the exact net area bounded by $f(x) = 2x - 4$ over $[2, 5]$.

6.  Evaluate $\displaystyle\int_{0}^{2} (3-2x^{2})~dx$ by finding an expression for the Riemann sum $R_{n}$, and taking the limit as $n$ approaches infinity.

7.  <!-- -->

    a.  Evaluate the following integrals by finding the limit of Riemann sums.

        <!-- -->

        i.  $\displaystyle \int_{0}^{2} (x^{2} - 2x)~dx$
        ii. $\displaystyle \int_{0}^{3} (x^{2} - 2x)~dx$

    b.  What do the values of these two integrals tell you about the "signed" areas bounded by the curve $f(x) = x^{2}-2x$ and the $x$-axis over $[0,3]$?

8.  Prove that $\displaystyle \int_{a}^{b} x ~ dx = \frac{b^{2} - a^{2}}{2}$, for any real numbers $a \lt b$, using limits of Riemann sums.

??? success "Answers"

    1.  Three possible Riemann sum approximations: $R_6 = 3$, $L_6 = 1.5$, or $M_3 = 2$.

    2.  $M_2 = -0.5, M_5 = -0.08$

    3.  ![Right Riemann approx. of x^2 on 0,2 with 4 subintervals](../../../assets/cemc/calculus-and-vectors/d152d468-3R4.png)

        $$
        R_{4} = \frac{15}{4} = 3.75 \text{ (upper bound)}
        $$

        ![Left Riemann approx. of x^2 on 0,2 with 4 subintervals](../../../assets/cemc/calculus-and-vectors/f804db97-3L4.png)

        $$
        L_{4} = \frac{7}{4} = 1.75 \text{ (lower bound)}
        $$

        ![Midpoint Riemann approx. of x^2 on 0,2 with 4 subintervals](../../../assets/cemc/calculus-and-vectors/be316539-3M4.png)

        $$
        M_{4} = \frac{21}{8} = 2.625 \text{ (best approximation)}
        $$

    4.  Answers may vary. Using right endpoint method,

        $$
        R_{n} = \displaystyle \sum_{k=1}^{n} \cos(2x_{k}) \Delta x = \displaystyle \sum_{k=1}^{n} \cos\left(\frac{2k\pi}{n}\right)\frac{\pi}{n}
        $$

        and

        $$
        \displaystyle \int_{0}^{\pi} \cos(2x)~dx = \displaystyle \lim_{n \rightarrow \infty} R_{n} = \lim_{n \rightarrow \infty} \displaystyle \sum_{k=1}^{n}\cos\left(\frac{2k\pi}{n}\right)\frac{\pi}{n}
        $$

    5.  $L_{n} = \displaystyle \sum_{k=1}^{n} \frac{18}{n^{2}}(k-1) = 9 \cdot \frac{n-1}{n}$, and $\displaystyle \int_{2}^{5} (2x-4)~dx = \displaystyle \lim_{n \rightarrow \infty} L_{n} = 9$. ![Graph of f(x)=2x-4 with triangle of area 9 located between x=2,x=5,y=0, and y=f(x)](../../../assets/cemc/calculus-and-vectors/9a04946a-answer5.png)

    6.  $R_{n} = \displaystyle \sum_{k=1}^{n} \left( \frac{6}{n} - \frac{16}{n^3} \right) k^2 = 6 - \frac{8}{3}\left( \frac{2n^2 + 3n + 1}{n^2} \right)$ and $\displaystyle\int_{0}^{2} (3 - 2x^2) ~ dx = \displaystyle \lim_{n \rightarrow \infty} R_{n} = \frac{2}{3}$.

    7.  <!-- -->

        a.  <!-- -->

            i.  $\displaystyle \int_{0}^{2} (x^{2} - 2x)~dx = -\frac{4}{3}$
            ii. $\displaystyle \int_{0}^{3} (x^{2} - 2x)~dx = 0$

        b.  $\displaystyle \int_{0}^{2} (x^{2} - 2x)~dx = -\left( \int_{2}^{3} (x^{2} - 2x)~dx \right) = \frac{4}{3}$; the signed areas are equal in magnitude.

    8.  Proof; see solutions

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  For $M_{2}$, we have $\Delta x = \frac{2-0}{n} = \frac{2}{2} = 1$, so $x_{0} = 0$, $x_{1} = 1$, and $x_{2} = 2$. The midpoint of the interval $[0,1]$ is $c_{1} = \frac{1}{2}$ and the midpoint of the interval $[1,2]$ is $c_{2} = \frac{3}{2}$, so $M_{2} = \displaystyle \sum_{k=1}^{2} f(c_{k})\Delta x = f(c_{1}) (1) + f(c_{2})(1) = f\left(\frac{1}{2}\right) + f\left(\frac{3}{2}\right) = -\frac{7}{8} + \frac{3}{8} = -\frac{1}{2}$.

        Therefore, $\displaystyle \int_{0}^{2} \left(x^{3}-2x\right)~ dx \approx M_{2} = -0.5$.

        For $M_{5}$, we have $\Delta x = \frac{2-0}{n} = \frac{2}{5}$, so $x_{0} = 0$, $x_{1} = \frac{2}{5}$, $x_{2} = \frac{4}{5}$, $x_{3} = \frac{6}{5}$, $x_{4} = \frac{8}{5}$, and $x_{5} = \frac{10}{5} = 2$. The midpoints of the $5$ intervals are $c_{1} = \frac{1}{5}$, $c_{2} = \frac{3}{5}$, $c_{3} = \frac{5}{5} = 1$, $c_{4} = \frac{7}{5}$, $c_{5} = \frac{9}{5}$, so we have

        $$
        \begin{align*} M_{5} &= \displaystyle \sum_{k=1}^{5} f(c_{k})\Delta x = f(c_{1}) \Delta x + f(c_{2}) \Delta x + f(c_{3}) \Delta x + f(c_{4}) \Delta x + f(c_{5}) \Delta x \\ & =\frac{2}{5} \cdot \left[ f\left(\frac{1}{5}\right) +f\left(\frac{3}{5}\right) +f\left(1\right) +f\left(\frac{7}{5}\right) +f\left(\frac{9}{5}\right) \right]\\ & = \frac{2}{5} \cdot\left[ -\frac{49}{125} - \frac{123}{125} -1 - \frac{7}{125} + \frac{279}{125} \right] \\ & = -\frac{2}{25} \end{align*}
        $$

        Therefore, $\displaystyle \int_{0}^{2} \left(x^{3}-2x \right)~ dx \approx M_{5} = -\frac{2}{25} = -0.08$.

        Since we are given that the actual value of the integral is zero, the Riemann sum $M_{5}$ is a better approximation.

    3.  There is no solution provided for this question.

    4.  There are many correct solutions to this question. Here is one using the Riemann sums $R_{n}$: We have $\Delta x = \frac{\pi}{n}$, so $x_{0} = 0, x_{1} = \frac{\pi}{n}, x_{2} = \frac{2\pi}{n}, \ldots, x_{n} = \frac{n\pi}{n}$. In general, we have $x_{k} = \frac{k\pi}{n}$ and we take $c_{k} = x_{k}$, the right endpoints of the intervals. So

        $$
        R_{n} = \displaystyle \sum_{k=1}^{n} \cos(2x_{k}) \Delta x = \displaystyle \sum_{k=1}^{n} \cos\left(\frac{2k\pi}{n}\right)\frac{\pi}{n}
        $$

        and hence

        $$
        \int_{0}^{\pi} \cos(2x)~dx = \displaystyle \lim_{n \rightarrow \infty} R_{n} = \lim_{n \rightarrow \infty} \displaystyle \sum_{k=1}^{n}\cos\left(\frac{2k\pi}{n}\right)\frac{\pi}{n}
        $$

    5.  There is no solution provided for this question.

    6.  First, we need a formula for $R_{n}$. We have $\Delta x = \frac{2-0}{n} = \frac{2}{n}$, so $x_{0} = 0, x_{1} = \frac{2}{n}, x_{2} = \frac{4}{n}, \ldots, x_{k} = \frac{2k}{n}, \ldots, x_{n} = 2$. We want $c_{k} = x_{k} = \frac{2k}{n}$ for $k=1, 2, \ldots, n$, so

        $$
        \begin{align*} R_{n} &= \displaystyle \sum_{k=1}^{n} f(c_{k}) \Delta x = \displaystyle \sum_{k=1}^{n} f\left(\frac{2k}{n}\right) \Delta x \\ &= \displaystyle \sum_{k=1}^{n} \left[3 - 2\cdot\left(\frac{2k}{n}\right)^{2}\right] \cdot \frac{2}{n}\\ &= \displaystyle \sum_{k=1}^{n} \left[ 3 - 2\cdot \frac{4k^{2}}{n^{2}} \right] \cdot \frac{2}{n}\\ &= \displaystyle \sum_{k=1}^{n}\left[\frac{6}{n} - \frac{16}{n^{3}} \cdot k^{2} \right]\\ &= \left[\frac{6}{n} - \frac{16}{n^{3}} (1)^{2} \right] + \left[\frac{6}{n} - \frac{16}{n^{3}} (2)^{2}\right] + \cdots + \left[\frac{6}{n} - \frac{16}{n^{3}} (n)^{2} \right]\\ &= \underbrace{\left(\frac{6}{n} + \frac{6}{n} + \cdots + \frac{6}{n} \right)}_{n~times} - \frac{16}{n^{3}}(1^{2} + 2^{2} + \cdots + n^{2})\\ &= n \cdot \frac{6}{n} - \frac{16}{n^{3}}\cdot \left[\frac{n(n+1)(2n+1)}{6}\right] \hspace{5mm} \text{ using the formula for }\displaystyle \sum_{k=1}^{n} k^{2}\\ &= 6 - \frac{8}{3}\cdot \frac{(n+1)(2n+1)}{n^{2}} = 6 - \frac{8}{3}\cdot \frac{2n^{2} + 3n + 1}{n^{2}} \end{align*}
        $$

        Therefore, $\displaystyle \int_{0}^{2} (3-2x^{2})~dx = \displaystyle \lim_{n \rightarrow \infty} R_{n} = \displaystyle \lim_{n \rightarrow \infty} \left[6 - \frac{8}{3}\cdot \frac{2n^{2} + 3n + 1}{n^{2}} \right] = 6 - \frac{16}{3} = \frac{2}{3}$.

    7.  There is no solution provided for this question.

    8.  First we verify that, for each $n$, we have

        $$
        R_{n} = a(b-a) + \dfrac{(b-a)^{2}}{2} \cdot \dfrac{n+1}{n}
        $$

        We have $\Delta x = \frac{b-a}{n}$, so $x_{0} = a,~x_{1} = a + \dfrac{b-a}{n},~x_{2} = a + 2\left(\dfrac{b-a}{n}\right), \ldots, x_{n} = a +n \left( \dfrac{b-a}{n}\right)$. In general, we have the formula

        $$
        x_{k} =a + k \left(\dfrac{b-a}{n}\right)
        $$

        We are taking the right end points to be the sample points, so $c_{k} = x_{k}$ for $k=1,2,\ldots,n$ and since $f(x) = x$, we have $f(x_{k}) = x_{k}$ for all $k$. Therefore, the Riemann sum is

        $$
        \begin{align*} R_{n} &= \displaystyle \sum_{k=1}^{n} f(c_{k}) \Delta x \\ &= \displaystyle \sum_{k=1}^{n} f(x_{k}) \Delta x \\ &= \displaystyle \sum_{k=1}^{n} x_{k}~ \Delta x \\ &= \displaystyle \sum_{k=1}^{n} \left[a + k \left(\dfrac{b-a}{n}\right)\right]\left(\frac{b-a}{n}\right) \\ &= \left(\frac{b-a}{n}\right) \displaystyle \sum_{k=1}^{n} \left[a + k \left(\dfrac{b-a}{n}\right)\right] \\ \end{align*}
        $$

        The sum in this expression can be simplified as follows:

        $$
        \begin{align*} \displaystyle \sum_{k=1}^{n} \left[a + k \left(\dfrac{b-a}{n}\right)\right] &= \left[a + \left(\dfrac{b-a}{n}\right)\right] + \left[a + 2 \left(\dfrac{b-a}{n}\right)\right] +\cdots + \left[a + n \left(\dfrac{b-a}{n}\right)\right] \\ &= \underbrace{a+a+ \cdots + a}_{n~\text{times}} + \left(\frac{b-a}{n}\right)(1+2+ \cdots + n)\\ &= na + \left(\frac{b-a}{n}\right) \frac{n(n+1)}{2}\\ &= na +(b-a)\frac{(n+1)}{2} \end{align*}
        $$

        and hence we have

        $$
        R_{n} = \left(\frac{b-a}{n}\right) \cdot \left(na +(b-a)\frac{(n+1)}{2}\right) = a(b-a) + \frac{(b-a)^{2}}{2}\cdot \frac{n+1}{n}
        $$

        If we take the limit as $n$ approaches infinity, we get

        $$
        \begin{align*} \displaystyle \lim_{n \rightarrow \infty} R_{n} &= \displaystyle \lim_{n \rightarrow \infty} \left[a(b-a) + \frac{(b-a)^{2}}{2}\cdot \frac{n+1}{n} \right]\\ &= a(b-a) + \frac{(b-a)^{2}}{2}\cdot 1\\ &= (b-a) \left[a + \frac{b-a}{2}\right]\\ &= (b-a)\left(\frac{b}{2} + \frac{a}{2}\right)\\ &= \frac{1}{2} (b-a)(b+a) \\ &= \frac{b^{2} - a^{2}}{2} \end{align*}
        $$
