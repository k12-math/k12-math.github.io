---
title: "Areas Between Curves"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/273"
course: "Calculus and Vectors"
---

# Areas Between Curves

## Lesson Part 1

### Introduction

<!-- -->

-   We have already seen how to find the area of a region in the plane that is bounded by a curve, $y=f(x)$, and the $x$-axis.

### In This Module

<!-- -->

-   We will extend this idea in order to calculate areas of regions that are bounded by two curves, $y=f(x)$ and $y = g(x)$, using definite integrals.

### Examples

#### Example 1

Let's jump right into an example. What is the area of the region $R$ that is bounded by the curves $y= x$ and $y=x^{2}$?

??? success "Solution"

    First, we would like to sketch the region in the question.

    ![](../../../assets/cemc/calculus-and-vectors/7e89f064-1-1.png)

    We draw a rough sketch of the line $y=x$ and the parabola $y=x^{2}$ and observe that these curves intersect at two points.

    The curves intersect when $x = x^{2}$ or, equivalently, when $x^{2} - x = x(x-1) = 0$. We find that the points of intersection occur at $x = 0$ and $x = 1$, and so the points of intersection are $(0,0)$ and $(1,1)$.

    From the picture, we see that there is only one region that is enclosed by these curves. We want to find the area of the shaded region, $R$.

    This region is bounded above by the curve $y=x$, below by the curve $y=x^{2}$, on the left by the vertical line $x=0$, and on the right by the vertical line $x=1$.

    Notice that the region, $R$, can be described as the region lying below the curve $y=x$, and above the curve $y=x^{2}$ over the interval $[0,1]$.

    We will calculate the area of the region $R$ as a difference of areas.

    First have a look at the following picture.

    ![A dotted representation of the function y = x squared inside the region bounded by y=x and x-axis.](../../../assets/cemc/calculus-and-vectors/192d76d9-1-2b.png)

    This is showing the area under the curve $y = x$ over the interval from $0$ to $1$. Here we see we get a shaded triangle. If we look at how this is decomposed, with the dotted line being of course our parabola $y = x^2$, we see that this triangle can be decomposed as the region $R$ lying above this dotted line and then this slightly smushed triangle lying below the dotted line.

    This second lower region is exactly the area lying below the curve $y = x$ squared and above the $x$-axis over the interval from $0$ to $1$.

    ![A shaded region bounded by y=x squared and x-axis from x=0 to x=1.](../../../assets/cemc/calculus-and-vectors/c9a870fb-1-3b.png)

    So we can calculate the area of the region $R$ by subtracting the area under the curve $y = x^2$ over $[0, 1]$ from the larger area under the curve $y = x$ over $[0, 1]$. We know how to calculate each of these two areas using definite integrals.

    $$
    \small{\begin{align*}&\text{Area of region } R \\ &= \left( \text{Area under the curve } y=x \text{ over } [0,1] \right) - \left( \text{Area under the curve } y=x^2 \text{ over } [0,1]\right) \end{align*}}
    $$

    We find that the area of the region $R$ is the difference of two definite integrals

    $$
    \begin{align*}&\left( \text{Area under the curve } y=x \text{ over } [0,1] \right) - \left( \text{Area under the curve } y=x^2 \text{ over } [0,1]\right)\\ &=\displaystyle \int_{0}^{1} x~dx - \int_{0}^{1} x^{2}~dx \end{align*}
    $$

    This is a difference of function so we can group them together using the difference rule

    $$
    \displaystyle \int_{0}^{1} x~dx - \int_{0}^{1} x^{2}~dx=\displaystyle \int_{0}^{1} \left(x-x^{2}\right)~dx
    $$

    Finding an antiderivative by inspection, we get

    $$
    \displaystyle \int_{0}^{1} \left(x-x^{2}\right)~dx=\left[\dfrac{x^{2}}{2} - \dfrac{x^{3}}{3} \right]_{0}^{1}
    $$

    Evaluating at the upper and lower limits and subtracting, we get

    $$
    \left[\dfrac{x^{2}}{2} - \dfrac{x^{3}}{3} \right]_{0}^{1}=\dfrac{1}{6}
    $$

    Putting it all together, we have

    $$
    \begin{align*} &\text{Area of region } R\\ &= \left( \text{Area under the curve } y=x \text{ over } [0,1] \right) - \left( \text{Area under the curve } y=x^2 \text{ over } [0,1]\right) \\ &=\displaystyle \int_{0}^{1} x~dx - \int_{0}^{1} x^{2}~dx\\ &=\displaystyle \int_{0}^{1} \left(x-x^{2}\right)~dx\\ &=\left[\dfrac{x^{2}}{2} - \dfrac{x^{3}}{3} \right]_{0}^{1}\\ &=\dfrac{1}{6} \end{align*}
    $$

    Now, the important thing to note here, that that final integral we evaluated is of a particular form. It's the integral of the top function minus the bottom function. And the limits of integration are $0$ and $1$, the two vertical lines that are containing the region.

#### Example 2

What is the area of the region $R$ that is bounded by the curves $y=e^{x}$, $y=2x$, and the two vertical lines $x=1$ and $x=2$?

??? success "Solution"

    Again, our first step is to sketch the region in question.

    We have that $e^{x} \gt 2x$ for all $x$ and so, in particular, the two curves do not intersect over our interval $[1,2]$. So there's no region enclosed by these two curves, so we require the vertical lines $x=1$ and $x=2$ to actually form a finite region.

    If we calculate, we see that the function $e^x$ ranges from $e^1$, which is approximately $2.7$, to $e^2$, which is approximately $7.4$. Our function $y = 2x$ ranges from $2$ to $4$ in the $y$ direction. We can draw the following sketch of the bounding curves and lines.

    ![](../../../assets/cemc/calculus-and-vectors/488d59a4-2-1d.png)

    We are looking for the area of the shaded region, $R$.

    We see that by including these two vertical lines, we indeed enclose a proper finite region in the plane. The region, $R$, can be described as the region lying below the curve $y=e^{x}$, but above the curve $y=2x$, and contained in between the two vertical lines $x=1$ and $x=2$.

    Again, we will calculate the area of the region, $R$, as a difference of areas. Consider the following two pictures.

    ![Two regions bounded horizontally by x=1 and x=2. The first region R is bounded vertically by y=2x to y=e to the x. The second region is vertically bounded by x-axis to y=2x.](../../../assets/cemc/calculus-and-vectors/bfee8b98-2_combined.png)

    We see that the area under the curve $y = e^x$ is made up of the sum of two areas. One area above $y = 2x$ is the region $R$ and the other area is, of course, the area lying below our other curve, $y = 2x$. So we can calculate the area of the region $R$ by subtracting the area under the curve $y = 2x$ over the interval from $x=1$ to $x=2$ from the area under the upper curve $y = e^x$ over the same interval from $x=1$ to $x=2$.

    $$
    \text{Area of region } R = \left(\text{ Area under the curve } y=e^x \text{ over } [1,2]\right) - \left(\text{ Area under the curve } y=2x \text{ over } [1,2] \right)
    $$

    Again, we can calculate both of these areas using definite integrals

    $$
    =\displaystyle\int_{1}^{2} e^{x}~dx - \int_{1}^{2} 2x~dx
    $$

    Again, we see a difference of functions so we combine them together using the difference rule to get

    $$
    \displaystyle =\int_{1}^{2} \left(e^{x}-2x\right)~dx
    $$

    By inspection, we find an antiderivative of our integrand

    $$
    =\left[e^{x} - x^{2} \right]_{1}^{2}
    $$

    Evaluating this between the lower limit and upper limit of $1$ and $2$, respectively, we get

    $$
    =e^{2}-e -3 \approx 1.67
    $$

    Putting it all together, we have

    $$
    \begin{align*}&\text{Area of region } R \\ &\small{= \left(\text{ Area under the curve } y=e^x \text{ over } [1,2]\right) - \left(\text{ Area under the curve } y=2x \text{ over } [1,2] \right)}\\ &=\displaystyle\int_{1}^{2} e^{x}~dx - \int_{1}^{2} 2x~dx\\ &=\displaystyle \int_{1}^{2} \left(e^{x}-2x\right)~dx\\ &=\left[e^{x} - x^{2} \right]_{1}^{2}\\ &=e^{2}-e -3 \approx 1.67\end{align*}
    $$

    Now observe that we get the same type of formula again. Here we have an integral of the top function e to the power of $x$ subtract the bottom function $2x$. And the limits of integration go from $1$ to $2$ because our region is contained between the vertical lines $x = 1$ and $x = 2$. It may not be a surprise that this relationship holds in general.

## Lesson Part 2

### In General

Let's write this idea down formally. Let $f(x)\geq 0$ and $g(x) \geq 0$ be continuous over the interval $[a,b]$ and satisfy $f(x) \geq g(x)$ for all $x$ in $[a,b]$.\
The area of the region, $R$, bounded by the curves $y=f(x)$ and $y=g(x)$ and the vertical lines $x=a$ and $x=b$ is given by the definite integral:

$$
\text{Area}(R)=\int_{a}^{b} \Bigr( f(x) - g(x) \Bigr)~dx
$$

We can draw a sketch of what this might look like in general.

![A region R bounded by two functions and two x-values.](../../../assets/cemc/calculus-and-vectors/26b96127-general.png)

Here, we see a sketch of two non-negative functions. In this case, they're actually positive, where $f(x)$ is the top function and $g(x)$ is the bottom function. We have our two vertical lines, $x = a$ and $x = b$. So the area of $R$ is equal to the area under the curve $y = f(x)$ over the interval from $a$ to $b$ subtract the area under the curve $y = g(x)$ over the interval from $a$ to $b$.

$$
\text{Area}(R) \displaystyle = \int_{a}^{b} f(x)~dx - \int_{a}^{b}g(x)~dx
$$

Using the difference rule, we can write this as

$$
\displaystyle = \int_{a}^{b} \Big(f(x) - g(x) \Big)~dx
$$

In fact, this formula holds even if $f$ or $g$ take on negative values over the interval $[a,b]$.

To prove the formula in this more general setting, we will consider Riemann sums. We will first use an example to exhibit this result.

### Examples

#### Example 3

Find the area of the region $R$ bounded by the curves $y=x^{2}-2x$ and $y=x$, and the vertical lines $x=0$ and $x=3$.

??? success "Solution"

    Notice that $y = x^{2} - 2x = x \left( x - 2 \right) \lt 0$ on the interval $(0,2)$. So these bounding curves don't satisfy the conditions of being non-negative that we just stated in the above formula.

    Let's see if we can calculate the area regardless.

    Setting $x^{2}-2x = x$, we solve $x^{2}-3x = x(x-3)=0$ and find that the two curves intersect at $x=0$ and $x=3$.

    The two $y$ values are $0$ and $3$, respectively.

    So we get the following sketch of the curves and the region $R$.

    ![](../../../assets/cemc/calculus-and-vectors/4a0982d7-3-1b.png)

    Here we see that the region $R$ is bounded above by the line $y = x$. It's bounded below by the parabola $y = x^2 - 2x$. It is contained within the vertical lines $x = 0$ and $x = 3$. How do we find the area of this shaded region?

    We will divide the area of the region $R$ into a sum of the areas of three regions.

    We're going to cut the region vertically at the line $x = 2$ and cut the region horizontally at the $x$-axis. Here, we see we get three different areas of the region.

    ![The region R is partitioned into 3 parts. Part A sub 1 is below the x-axis. Part A sub 2 is above the x-axis, to the left of x=2. Part A sub 3 is to the right of x=2.](../../../assets/cemc/calculus-and-vectors/3fbd9e88-3-2b.png)

    We can compute the area of $R$ by finding the sum of the three areas $a1$, $a2$, and $a3$, which are the areas of the regions drawn. All of these now I claim we know how to compute.

    $$
    \text{Area}(R) = A_{1} + A_{2} + A_{3}
    $$

    Using the net area interpretation of the definite integral, we have that $\displaystyle\int_{0}^{2} (x^{2} - 2x)~dx$ is equal to the net area between the curve $y=x^{2}-2x$ and the $x$-axis over $[0,2]$, which we will call $-A_{1}$. $A_2 = \displaystyle\int_{0}^{2} x~dx$ is the net area between the curve $y=x$ and the $x$-axis over $[0,2]$.

    Since both functions are non-negative over $[2,3]$, we have

    $$
    A_{3}= \displaystyle \int_{2}^{3} x~dx - \int_{2}^{3} (x^{2} - 2x)~dx
    $$

    as we have seen in previous examples.

    Therefore, the area of the region $R$ is equal to $a1 + a2 + a3$. Substituting all three values, we get the following expression for the area.

    $$
    \text{Area of the region } R =A_{1} + A_{2} + A_{3}
    $$

    So notice that the area of the region $R$ is composed of sums and differences of these four integrals.

    $$
    =\displaystyle- \int_{0}^{2} (x^{2} - 2x)~dx + \int_{0}^{2} x~dx + \left(\int_{2}^{3} x~dx - \int_{2}^{3} (x^{2} - 2x)~dx\right)
    $$

    If we arrange them in a clever way then we can write this as a sum of two differences of integrals.

    $$
    \displaystyle=\underbrace{\int_{0}^{2} x~dx- \int_{0}^{2} (x^{2} - 2x)~dx }_{\text{difference of functions}} + \underbrace{\int_{2}^{3} x~dx - \int_{2}^{3} (x^{2} - 2x)~dx}_{\text{difference of functions}}
    $$

    Grouping these two together using the difference of functions rule for definite integrals, we can reduce each of these differences to one definite integral.

    $$
    \displaystyle=\int_{0}^{2} \left( x - \left(x^{2}-2x\right)\right)~dx + \int_{2}^{3} \left( x - \left(x^{2}-2x\right)\right)~dx
    $$

    So here, we see that finding the area of the region again involves taking the top function and subtracting the bottom function, regardless of whether the functions are above the $x$-axis entirely or not. If we combine these two integrals using the additivity rule, then we reduce this expression to the following

    $$
    \displaystyle=\int_{0}^{3} \left( x - \left(x^{2}-2x\right)\right)~dx \text{ by additivity}
    $$

    Putting it all together, we have

    $$
    \begin{align*}\text{Area of } R &=A_{1} + A_{2} + A_{3}\\ \displaystyle&=- \int_{0}^{2} (x^{2} - 2x)~dx + \int_{0}^{2} x~dx + \left(\int_{2}^{3} x~dx - \int_{2}^{3} (x^{2} - 2x)~dx\right)\\ \displaystyle&=\underbrace{\int_{0}^{2} x~dx- \int_{0}^{2} (x^{2} - 2x)~dx }_{\text{difference of functions}} + \underbrace{\int_{2}^{3} x~dx - \int_{2}^{3} (x^{2} - 2x)~dx}_{\text{difference of functions}}\\ \displaystyle&=\int_{0}^{2} \left( x - \left(x^{2}-2x\right)\right)~dx + \int_{2}^{3} \left( x - \left(x^{2}-2x\right)\right)~dx\\ \displaystyle&=\int_{0}^{3} \left( x - \left(x^{2}-2x\right)\right)~dx \text{ by additivity} \end{align*}
    $$

    Calculating the value of this integral, we get $\displaystyle \int_{0}^{3} \Bigr(3x - x^{2}\Bigr)~dx = \left[ \frac{3}{2}x^{2} - \frac{1}{3} x^{3}\right]_{0}^{3} = \frac{27}{2} - \frac{27}{3} = \frac{9}{2}=4.5$.

    Now, what have we seen here? We saw that even though part of our bottom function lay below the $x$-axis, the way we computed the area of the region did not change. We still took the integral from the left endpoint to the right endpoint of the top function minus the bottom function.

### Check Your Understanding A

#### Question

Consider the shaded region in the graph.

![Area between two graphs, described in detail below.](../../../assets/cemc/calculus-and-vectors/e22cca0b-AIC-areas-between-curves-img-1.png)

**Image Description:** The area bounded by the line $y=x-2$ and curve $y=x^2-x-2$. The line $y=x-2$ intersects the curve $y=x^2-x-2$ at the points $(0, -2)$ and $(2, 0)$.

Which of the following definite integrals calculates the area of the region?

<!-- -->

a.  $\displaystyle\int_0^2\left(-x^2+2 x\right) d x$
b.  $\displaystyle\int_0^2\left(x^2-2 x\right) d x$
c.  $\displaystyle\int_{-1}^2\left(-x^2+2 x\right) d x$
d.  $\displaystyle\int_{-1}^2\left(x^2-2 x\right) d x$

??? success "Answer"

    a\) $\displaystyle\int_0^2\left(-x^2+2 x\right) d x$

    **Feedback**

    The curves intersect at $x=0$ and $x=2$ and the region is contained between these two vertical lines.

    Since $x-2 \geq x^2-x-2$ over $[0,2]$, the area of the region is given by the definite integral

    $$
    \int_0^2\left(x-2-\left(x^2-x-2\right)\right) d x=\int_0^2\left(-x^2+2 x\right) d x
    $$

    Evaluating this integral gives an area of $1.333$.

## Lesson Part 3

### General Formula for Area Between Curves

Let's try and convince ourselves with a proof that this method is going to work in general for any choice of $f$ and $g$ as long as $f(x)$ is greater than or equal to $g(x)$ for the entire interval.

Let $f(x)$ and $g(x)$ be continuous on $[a,b]$ and satisfy $f(x) \geq g(x)$ over $[a,b]$ .

The area of the region bounded by the curves $y=f(x)$ and $y=g(x)$ and the vertical lines $x=a$ and $x=b$ is given by the definite integral

$$
\int_{a}^{b} \big( f(x) - g(x) \big)~dx
$$

#### Proof (sketch)

Let's prove this. Let's consider the following sketch of a region enclosed by two curves $f(x)$ and $g(x)$ satisfying $f(x) \geq g(x)$ over the interval $[a,b]$ .

![The curves f and g intersect at x=a and x=b.](../../../assets/cemc/calculus-and-vectors/b0d6eb72-bound1.png)

**Image Description:**

The function $y = f(x)$ is a cubic function starting in quadrant $3$, moving through quadrant $2$, and ending in quadrant $1$. The function $y = g(x)$ is a cubic function starting in quadrant $3$, moving through quadrant $4$, and ending in quadrant $1$. The two functions intersect in quadrants $3$ and $1$.

Notice that there are sections of the interval on which

<!-- -->

-   $g(x) \leq f(x) \leq 0,$

    ![This is the region from x=a to where f of x intersects the x-axis.](../../../assets/cemc/calculus-and-vectors/13953aa2-bound2a.png)

-   $g(x) \lt 0\lt f(x),$, and the heights, as you can see in the picture, are going to vary.

    How do we compute the heights? Well, as usual, we fix a sample point, $c_{k}$, in each subinterval. The sample point $c_k$ in the $k^{th}$ interval will be used to find the height of the $k^{th}$ rectangle.

    Three sample points, $c_{1}$, $c_{2}$, and $c_{3}$ are shown. They're scattered throughout the interval.

    ![Each rectangle has a height h sub k. Only the rectangles associated with the points c sub 1, c sub 2, and c sub 3 are shown.](../../../assets/cemc/calculus-and-vectors/6943f0e2-bound4.png)

    What's important here is that

    <!-- -->

    -   The point $c_{1}$ satisfies $g(c_{1}) \leq f(c_{1}) \leq 0$.
    -   The point $c_{2}$ satisfies $g(c_{2}) \lt 0 \lt f(c_{2})$.
    -   The point $c_{3}$ satisfies $0 \leq g(c_{3}) \leq f(c_{3})$.

    If you include the cases where we have $f$ or $g$ equal to $0$, then all sample points will fall into one of these three categories.

    What are the heights, $h_{1},h_{2}$, and $h_{3}$ of the three approximating rectangles shown?

    Well, let's compute the first one. What is $h_1$? If we look at the picture, we see that

    $$
    h_{1} = (\text{distance from } x\text{-axis to } g(c_{1})) - (\text{distance from } x\text{-axis to } f(c_{1}))
    $$

    Well, both function values are less than or equal to $0$ in this picture, so

    $$
    h_1 = -g(c_{1}) - (-f(c_{1}))
    $$

    Doing some simplification, we get that

    $$
    h_1=f(c_{1}) - g(c_{1})
    $$

    What about height $h_2$? Well here, we have to add two distances.

    $$
    h_{2} = (\text{distance from } x\text{-axis to } f(c_{2})) + (\text{distance from } x\text{-axis to } g(c_{2}))
    $$

    Well, in this picture, $f$ is greater than or equal to $0$ and $g$ is less than or equal to $0$, so

    $$
    h_2 = f(c_{2}) + (-g(c_{2}))
    $$

    Again simplifying, we get that

    $$
    h_2=f(c_{2}) - g(c_{2})
    $$

    Finally, let's look at $h_3$.

    $$
    h_{3} = (\text{distance from } x\text{-axis to } f(c_{3})) - (\text{distance from } x\text{-axis to } f(g_{3}))
    $$

    Since both functions are greater than or equal to $0$ at $c_3$, we have that

    $$
    h_3=f(c_{3}) - g(c_{3})
    $$

    In general, the height of the $k^{th}$ rectangle is $f(c_{k}) - g(c_{k})$ and so the area of the $k^{th}$ rectangle is

    $$
    A_{k} =\big( f(c_{k}) - g(c_{k})\big)~\Delta x
    $$

    To approximate the area of the region, of course, we add up these $n$ many rectangles.

    It follows that

    $$
    \text{Area}(R) \approx \displaystyle \sum_{k=1}^{n} \big( f(c_{k}) - g(c_{k})\big)~\Delta x
    $$

    This is read as the sum from $k = 1$ to $n$ of $f(c_k)$ minus $g(c_k)$ times $\Delta x$ which is a Riemann sum of the function $f-g$!

    We have sample points, and we're adding rectangles with the same base. But this is a Riemann sum of which function? It's the function $f - g$. Of course, as we let $n$ go to infinity, the limit of Riemann sums, if $f - g$ is continuous, will be the definite integral. So as we let the number of rectangles approach infinity, we have

    $$
    \text{Area}(R) = \displaystyle \int_{a}^{b} \big( f(x) - g(x)\big)~dx
    $$

    which is the formula that we were hoping to prove.

    **Investigation**

    See the investigation in the side navigation.

    **Lesson Part 4**

    **Examples**

    **Example 4**

    Let's finish off with one final example. Find the area of the region enclosed by the curves $y=x^{2}$ and $y=x^{4}$, and the area of the region enclosed by the curves $y=x^{3}$ and $y=x$. So here we have two different regions, and we're going to compare and contrast these.

    **Solution**

    The curves $y=x^{2}$ and $y=x^{4}$ intersect when $x^{4} = x^{2}$ or, equivalently, when $x^{4}- x^{2} = x^{2}(x-1)(x+1) = 0$.

    Therefore, these curves intersect at three points: $x=-1, x=0,$ and $x=1$.

    ![graph of region bounded by y=x squared and y=x to the fourth](../../../assets/cemc/calculus-and-vectors/cf5dee9c-ex4_basic1.png)

    Similarly, we can find the points of intersection of the curves, $y = x^3$ and $y = x$. The curves $y=x^{3}$ and $y=x$ intersect when $x^{3} = x$ or, equivalently, when $x^{3}- x = x(x-1)(x+1) = 0$.

    Therefore, these curves also intersect at the same three points: $x=-1, x=0,$ and $x=1$.

    ![graph of region bounded by y=x and y=x cubed](../../../assets/cemc/calculus-and-vectors/f81f129e-ex4_basic2.png)

    Consider a sketch of each of these regions, both contained within the vertical lines $x=\pm1$:

    ![graph of region bounded by y=x squared and y=x to the fourth](../../../assets/cemc/calculus-and-vectors/47446d08-4-2.png)

    ![graph of region bounded by y=x and y=x cubed](../../../assets/cemc/calculus-and-vectors/607a8ced-4-1.png)

    Let's consider the case of $x^2$ and $x^4$ first. This region is naturally divided into two regions at the point $x=0$, but notice that $x^{2} \geq x^{4}$ over the entire interval $[-1,1]$. So the top function is always the same, even though the region naturally divides itself. Therefore, we can use our formula for finding the area of the given region and evaluate

    $$
    \int_{-1}^{1} \Big(x^{2} - x^{4}\Big)~dx = \frac{4}{15}
    $$

    Now let's look at our second diagram containing $x$ and $x^3$. This region is also naturally divided at $x=0$, but this time, the top and bottom function change positions at that midpoint. In particular, we have $x^{3}\geq x$ over the first half of the interval $[-1,0]$, but $x^{3} \leq x$ over the second half of the interval $[0,1]$. So we can't actually apply our formula here, because there's no consistent top function. To use our formula here, we need to divide the region in two and compute those areas separately. Let $A_1$ be the area over the interval $[-1,0]$, and let $A_2$ be the area over the interval $[0,1]$.

    $$
    \begin{align*}&A_1 + A_2\\ \displaystyle &=\int_{-1}^{0}\Big(x^{3} - x\Big)~dx +\int_{0}^{1} \Big(x- x^{3}\Big)~dx\\ &=\dfrac{1}{4} + \dfrac{1}{4}\\ &=\dfrac{1}{2}\end{align*}
    $$

    **Note:** By symmetry, the two disjoint regions have equal area. Therefore, we could have computed the area of one of the two regions and then doubled this area to get the final answer. Of course, this method also applies to the previous area calculation.

    **Summary**

    We have shown that the area of a region bounded by two curves $y=f(x)$ and $y=g(x)$ and contained within the vertical lines $x=a$ and $x=b$ is equal to the value of the definite integral

    $$
    \int_{a}^{b} \Big(f(x) - g(x)\Big)~dx
    $$

    provided that $f(x) \geq g(x)$ over the entire interval $[a,b]$.

    So we can evaluate the area of a region bounded by two curves using one integral as long as the upper curve and the lower curve are consistent. If the “upper curve” and the “lower curve” change at a point in $[a,b]$, for example at a point of intersection, then you will need to divide the region, at each of these points, in order to use the formula on each section separately.

    **Question Mapping**

    *This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

    | Lesson Question | Review Question |
    | --- | --- |
    | Lesson Part 2: Check Your Understanding A | Question 01 |

    **Review**

    **Question 01**

    Consider the shaded region in the graph.

    ![Area between two graphs, described in detail below.](../../../assets/cemc/calculus-and-vectors/e22cca0b-AIC-areas-between-curves-img-1.png)

    **Image Description:** The area bounded by the line $y=x-2$ and curve $y=x^2-x-2$. The line $y=x-2$ intersects the curve $y=x^2-x-2$ at the points $(0, -2)$ and $(2, 0)$.

    Which of the following definite integrals calculates the area of the region?

    <!-- -->

    a.  $\displaystyle\int_0^2\left(-x^2+2 x\right) d x$
    b.  $\displaystyle\int_0^2\left(x^2-2 x\right) d x$
    c.  $\displaystyle\int_{-1}^2\left(-x^2+2 x\right) d x$
    d.  $\displaystyle\int_{-1}^2\left(x^2-2 x\right) d x$

    **Answer**

    a\) $\displaystyle\int_0^2\left(-x^2+2 x\right) d x$

    **Feedback**

    The curves intersect at $x=0$ and $x=2$ and the region is contained between these two vertical lines.

    Since $x-2 \geq x^2-x-2$ over $[0,2]$, the area of the region is given by the definite integral

    $$
    \int_0^2\left(x-2-\left(x^2-x-2\right)\right) d x=\int_0^2\left(-x^2+2 x\right) d x
    $$

    Evaluating this integral gives an area of $1.333$.

## Exercises

1.  Find the area of the shaded region.

    <!-- -->

    a.  ![Region between y=3x-x^2 and y=x shaded, intersection at (0,0) and (2,2)](../../../assets/cemc/calculus-and-vectors/3db0a5fb-exercise1a.png)
    b.  ![Region between y=-2x+1 and y=x^2-2 shaded, intersection at (-3,7) and (1,-1)](../../../assets/cemc/calculus-and-vectors/eb14c0a6-exercise1b.png)

2.  Find the area of the shaded region.

    <!-- -->

    a.  ![Region between x=1, y=e^(-x) and y=e^x shaded](../../../assets/cemc/calculus-and-vectors/a043b82c-exercise2a.png)
    b.  ![Region between x=1,x=2,y=ln(x)-1 and y=1/x shaded](../../../assets/cemc/calculus-and-vectors/5ef42ca9-exercise2b.png)

3.  Find the area of the region enclosed by the given lines using the formula for areas between curves. Verify that your answer is correct using known area formulas.

    <!-- -->

    a.  $y = x$, $y = 0$, and $x = 1$
    b.  $y = 3 - x$, $y = -1$, and $x = -2$
    c.  $y = x - 2$, $y = 2 - x$, and $x = 4$
    d.  $y = 2x$, $y = -x$, and $y = 2$

4.  Sketch the region enclosed by the given curves and set up a definite integral representing the area of the region (do not evaluate the integral).

    <!-- -->

    a.  $y = -\sqrt{9 - x^2}$ and $y = 0$
    b.  $y = \sqrt{4 - x^2}$ and $y = 1$
    c.  $y = \sqrt{1 - x^2}$ and $y = -\cos\left( \frac{\pi}{2} x \right)$

5.  Sketch the region enclosed by the given curves and find the area of the region.

    <!-- -->

    a.  $y = x^2$ and $y = x^4$, between $x = 0$ and $x = 1$
    b.  $y = x^3$ and $y = -2x$, between $x = -2$ and $x = -1$
    c.  $y = -\sin(x)$ and $y = x$, between $x = 0$ and $x = \frac{\pi}{2}$
    d.  $y = \left\lvert x \right\rvert$ and $y = \sqrt{x}$

6.  Find the area enclosed by the curves $y = \sin(x)$, $y = \cos(x)$, and the two vertical lines $x = 0$ and $x = \frac{\pi}{2}$.

7.  Find the area of the region enclosed by the curves $y = x^3$ and $y = -x$ and the two vertical lines $x = -1$ and $x = 2$.

8.  Find the area of the region bounded by the curves $y^2 = 4x$ and $y = 2x - 4$ using the two integrals in terms of $x$.

For Questions $9$ to $12$, consider the following formula:

Suppose that $x = f(y)$ and $x = g(y)$ are continuous functions satisfying $f(y) \geq g(y)$ for $c \leq y \leq d$. Then the area of the region bounded on the right by $x = f(y)$, on the left by $x = g(y)$, below by $y = c$, and above by $y = d$ is given by the definite integral

$$
\int^{d}_{c} \big( f(y) - g(y) \big) ~ dy
$$

Here $x = f(y)$ is the *right-most* curve (instead of the *top* curve), and $x = g(y)$ is the *left-most* curve (instead of the *bottom* curve).

![Graph of x=g(y) and x=f(y) between y=c and y=d](../../../assets/cemc/calculus-and-vectors/bc9af88f-exercise9-12-01.png)

<!-- -->

9.  Find a single definite integral, in terms of $y$, that computes the area of the region from exercise 8. Evaluate the integral to verify your answer.
10. Determine the area of the region bounded by the curves $x = y^2 - 1$ and $y = \ln(x)$ and the horizontal lines $y = 0$ and $y = 1$.
11. Find the vertical line $x = a$ that bisects the area bounded by the curve $x = y^2$ and the line $x = 9$.
12. For what values of $b$ do the curves $x = (y - 1)^2 - 1$ and $x = by$ enclose a finite region? Find all values of $b$ for which the area enclosed by the two curves is equal to $36$.

??? success "Answers"

    1.  <!-- -->

        a.  $\displaystyle \int^{2}_{0} \left[ \left( 3x - x^2 \right) - x \right] ~ dx = \frac{4}{3}$
        b.  $\displaystyle \int^{1}_{-3} \left[ \left( -2x + 1 \right) - \left( x^2 - 2 \right) \right] ~ dx = \frac{32}{3}$

    2.  <!-- -->

        a.  $\displaystyle \int^{1}_{0} \left( e^{x} - e^{-x} \right) ~ dx = e + \frac{1}{e} - 2$
        b.  $\displaystyle \int^{2}_{1} \left[ \frac{1}{x} - \big( \ln(x) - 1 \big) \right] ~ dx = 2 - \ln(2)$

    3.  <!-- -->

        a.  $\dfrac{1}{2}$
        b.  $18$
        c.  $4$
        d.  $3$

    4.  <!-- -->

        a.  ![Semi-circle of radius 3 centered at the origin with y less than 0 all shaded](../../../assets/cemc/calculus-and-vectors/4e1e4740-answer-solution4a.png)

            $\displaystyle A = \int^{3}_{-3} \sqrt{9 - x^2} ~ dx$

        b.  ![Semi-circle of radius 2 centered at the origin with y positive shaded from y=1 to top of semi-circle](../../../assets/cemc/calculus-and-vectors/446aa992-answer-solution4b.png)

            $\displaystyle A = \int^{\sqrt{3}}_{-\sqrt{3}} \left( \sqrt{4 - x^2} - 1 \right) ~ dx$

        c.  ![Region between sqrt(1-x^2) (semi-circle of radius 1 with y positive) and y=-cos(Pix/2) shaded](../../../assets/cemc/calculus-and-vectors/7f7d9301-answer-solution4c.png)

            $\displaystyle A = \int^{1}_{-1} \left( \sqrt{1 - x^2} + \cos\left( \frac{\pi}{2} \right) \right) ~ dx$

    5.  <!-- -->

        a.  ![Banana-shaped region between y=x^2, y=x^4, x=0 and x=-1 shaded](../../../assets/cemc/calculus-and-vectors/6281b012-answer5a.png)

            $\displaystyle A = \dfrac{2}{15}$

        b.  ![Region between y=-2x, y=x^3, x=-2 and x=-1 shaded](../../../assets/cemc/calculus-and-vectors/9b320504-answer5b.png)

            $\displaystyle A = \dfrac{27}{4}$

        c.  ![Region between y=x, y=-sin(x), x=0 and x=pi/2 shaded](../../../assets/cemc/calculus-and-vectors/faffd04e-answer5c.png)

            $\displaystyle A = 1 + \dfrac{{\pi}^2}{8}$

        d.  ![Region between y=sqrt(x), y= abs(x) shaded; starts at x=0 for positive x](../../../assets/cemc/calculus-and-vectors/b061b438-answer5d.png)

            $\displaystyle A = \dfrac{1}{6}$

    6.  $2\sqrt{2} - 2$

    7.  $A = \dfrac{27}{4}$

    8.  $\displaystyle \int^{1}_{0} \Big( 2\sqrt{x} - \left( -2\sqrt{x} \right) \Big) ~ dx + \int^{4}_{1} \big( 2\sqrt{x} - \left( 2x - 4 \right) \big) ~ dx = \frac{27}{3}$

    9.  $\displaystyle \int^{4}_{-2} \left[ \left( \frac{1}{2} y + 2 \right) - \left( \frac{1}{4} y^2 \right) \right] ~ dy = \frac{27}{3}$\
        ![Region between x=y^2/4 and x=(y+4)/2 shaded; intersections at (1,-2),(4,4)](../../../assets/cemc/calculus-and-vectors/1f7808e7-answer9.png)

    10. $\displaystyle \int^{1}_{0} \Big( e^y - \left( y^2 - 1 \right)\Big) ~ dy = e - \frac{1}{3}$

    11. $a = \dfrac{9}{\sqrt[3]{4}}$

    12. The enclosed area is equal to $36$ when $b = 4$ or $b = -8$.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  &nbsp;

            $$
            \begin{align*} \int^{1}_{0} \left( e^x - e^{-x} \right) ~ dx &= \left[ e^x + e^{-x} \right]^{1}_{0} \\ &= \left( e + e^{-1} \right) - (1 + 1) \\ &= e + \frac{1}{e} - 2 \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \int^{2}_{1} \left[ \frac{1}{x} - \Big( \ln(x) - 1 \Big) \right] ~ dx &= \int^{2}_{1} \left[ \frac{1}{x} - \ln(x) + 1 \right] ~ dx \\ &= \int^{2}_{1} \frac{1}{x} ~ dx - \int^{2}_{1} \ln(x) ~ dx + \int^{2}_{1} ~ 1 ~ dx \end{align*}
            $$

            Evaluating each term separately,

            $$
            \int^{2}_{1} \frac{1}{x} ~ dx = \big[ \ln{\left\lvert x \right\rvert} \big]^{2}_{1} = \ln(2) - \ln(1) = \ln(2) \\ \int^{2}_{1} \ln(x) ~ dx = \big[ x \ln(x) - x \big]^{2}_{1} = \big( 2\ln(2) - 2 \big) - \big( \ln(1) - 1 \big) = 2\ln(2) - 1 \\ \int^{2}_{1} ~ 1 ~ dx = \left[ x \right]^{2}_{1} = 2 - 1 = 1 \\
            $$

            and therefore, $\displaystyle \int^{2}_{1} \frac{1}{x} ~ dx - \int^{2}_{1} \ln(x) ~ dx + \int^{2}_{1} 1 ~ dx = \ln(2) - \big( 2 \ln(2) - 1 \big) + 1 = 2 - \ln(2)$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The region is contained between $x = -3$ and $x = 3$. As $0 \geq -\sqrt{9 - x^2}$, the area between the curves $y = 0$ and $y = -\sqrt{9 - x^2}$ is given by

            $$
            A = \int^{3}_{-3} \left( 0 - \left( - \sqrt{9 - x^2} \right) \right) ~ dx = \int^{3}_{-3} \sqrt{9 - x^2} ~ dx
            $$

            ![Region between -sqrt(9-x^2) and y=0 shaded; Semi-circle of radius 3 centered at origin, y negative](../../../assets/cemc/calculus-and-vectors/4e1e4740-answer-solution4a.png)\
            Note that this integral also represents the area under the curve $y = \sqrt{9 - x^2}$ and above the $x$-axis over $[-3, 3]$. By symmetry, these two areas are the same (and equal to $\frac{9\pi}{2}$, the area of the semi-circle).

        b.  The two curves intersect when $1 = \sqrt{4 - x^2}$, or equivalently, when $x^2 = 3$, so the points of intersection are at $x = \pm \sqrt{3}$. As $\sqrt{4 - x^2} \geq 1$ over $[ -\sqrt{3}, \sqrt{3} ]$, the area of the region is given by

            $$
            A = \int^{\sqrt{3}}_{-\sqrt{3}} \left( \sqrt{4 - x^2} - 1 \right) ~ dx
            $$

            ![Semi-circle of radius 2 centered at the origin with y positive shaded from y=1 to top of semi-circle](../../../assets/cemc/calculus-and-vectors/446aa992-answer-solution4b.png)

        c.  Since $\cos(x) = 0$ at $x = \pm \frac{\pi}{2}$, $\cos\left( \frac{\pi}{2} x \right) = 0$ at $x = \pm 1$. The given region is contained between the vertical lines $x = \pm 1$ and the bounding curves satisfy $\sqrt{1 - x^2} \geq \cos{\left( \frac{\pi}{2} x \right)}$ on the interval $[-1, 1]$. Therefore, the area of the region is

            $$
            A = \int^{1}_{-1} ~ \Big( \sqrt{1 - x^2} - \cos{\left( \frac{-\pi}{2} \right)} \Big) ~ dx = \int^{1}_{-1} ~ \Big( \sqrt{1 - x^2} + \cos{\left( \frac{\pi}{2} \right)} \Big) ~ dx
            $$

            ![Region between sqrt(1-x^2) (semi-circle of radius 1 with y positive) and y=-cos(Pix/2) shaded](../../../assets/cemc/calculus-and-vectors/7f7d9301-answer-solution4c.png)

    5.  There is no solution provided for this question.

    6.  The points of intersection occur when $\cos(x) = \sin(x)$, which corresponds to $x = \frac{\pi}{4}$ for $0 \leq x \leq \frac{\pi}{2}$. Sketching the two curves shows that $\cos(x) \geq \sin(x)$ on the interval $\left[ 0, \frac{\pi}{4} \right]$, while $\sin(x) \geq \cos(x)$ on the interval $\left[ \frac{\pi}{4}, \frac{\pi}{2} \right]$.

        ![Graph of sin(x) and cos(x), shaded between the two curves and x = 0 and x = pi/2](../../../assets/cemc/calculus-and-vectors/4245dc06-solution6.png)

        In order to use the formula for calculating areas, split the shaded region into two smaller regions: one over $\left[ 0, \frac{\pi}{4} \right]$ and one over $\left[ \frac{\pi}{4}, \frac{\pi}{2} \right]$. The area of the region can be calculated as follows:

        $$
        \begin{align*} \text{Area} &= \int^{\frac{\pi}{4}}_{0} \big( \cos(x) - \sin(x) \big) ~ dx + \int^{\frac{\pi}{2}}_{\frac{\pi}{4}} \big( \sin(x) - \cos(x) \big) ~ dx \\ &= \Big[ \sin(x) + \cos(x) \Big]^{\frac{\pi}{4}}_{0} + \Big[ -\cos(x) - \sin(x) \Big]^{\frac{\pi}{2}}_{\frac{\pi}{4}} \\ &= \left( \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - (0 + 1) \right) + \left( -0 - 1 - \left( -\frac{1}{\sqrt{2}} - \frac{1}{\sqrt{2}} \right) \right) \\ &= \frac{2}{\sqrt{2}} - 1 - 1 + \frac{2}{\sqrt{2}} \\ &= \dfrac{4}{\sqrt{2}} - 2 \\ &= 2\sqrt{2} - 2 \\ \end{align*}
        $$

    7.  There is no solution provided for this question.

    8.  The first step is to graph the two curves and sketch the region. The curves intersect when $y^2 = 4x = (2x - 4)^2$. Solving,

        $$
        4x = 4x^2 - 16x + 16 \implies 4x^2 - 20x + 16 = 0 \implies x^2 - 5x + 4 = 0 \implies (x - 4)(x - 1) = 0
        $$

        so $x = 1$ or $x = 4$. Thus, the two points of intersection are $(1, -2)$ and $(4, 4)$.

        The curve $y^2 = 4x$ is a parabola opening to the right, with vertex at $(0, 0)$, giving the following graph.

        ![Region bounded between y=2x-4, y^2=4x; intersections at (1,-2),(4,4); x=1 indicated](../../../assets/cemc/calculus-and-vectors/0bb196d3-solution8.png)

        Note that we do not have functions $f(x)$ and $g(x)$ which satisfy $f(x) \geq g(x)$ for the entire interval $[a, b]$, so the region must be divided appropriately in order to apply the formula.

        The three functions are $y = 2x - 4$, $y = 2\sqrt{x}$ (top half of the parabola), and $y = -2\sqrt{x}$ (bottom half of the parabola). Using the line $x = 1$ to divide the region, as in the diagram

        <!-- -->

        -   over $[1, 4]$: the region is bounded above by the curve $y = 2\sqrt{x}$ and below by the curve $y = 2x - 4$, and
        -   over $[0, 1]$: the region is bounded above by the curve $y = 2\sqrt{x}$ and below by the curve $y = -2\sqrt{x}$.

        Therefore, the area can be computed as follows:

        $$
        \begin{align*} \text{Area} &= \int^{1}_{0} \Big( 2\sqrt{x} - \left( - 2\sqrt{x} \right) \Big) ~ dx + \int^{4}_{1} \big( 2\sqrt{x} - \left(2x - 4 \right) \big) ~ dx \\ &= \int^{1}_{0} 4\sqrt{x} ~ dx + \int^{4}_{1} \left( 2 \sqrt{x} - 2x + 4 \right) dx \\ &= 4 \left[ \frac{2}{3} x^{\frac{3}{2}} \right]^{1}_{0} + \left[ (2)\left( \frac{2}{3} \right) x^{\frac{3}{2}} - x^2 + 4x \right]^{4}_{1} \\ &= 4 \left[ \frac{2}{3} \right] + \left[ \left( \frac{4}{3} (4)^{\frac{3}{2}} - (4)^2 + 4(4) \right) - \left( \frac{4}{3} - 1 + 4 \right) \right] \\ &= \frac{8}{3} + \left[ \left( \frac{32}{3} \right) - \left( \frac{13}{3} \right) \right] \\ &= \frac{27}{3} \end{align*}
        $$

    9.  There is no solution provided for this question.

    10. First, make a graph of the bounding curves:

        ![Graph of x=y^2-1, x=e^y, y=1, y=0](../../../assets/cemc/calculus-and-vectors/0cc35c41-solution10.png)

        This region is bounded by the curves on the left and right, so use the formula for finding the area in terms of the variable $y$.

        Solving for $x$ in the second equation, the region is bounded on the left by $x = y^2 - 1$ and on the right by $x = e^y$, or $y = \ln(x)$. The region is bounded above and below by the lines $y = 1$ and $y = 0$ respectively, so the area of the region can be evaluated as follows:

        $$
        \begin{align*} \int^{1}_{0} \Big( e^y - \left(y^2 - 1 \right) \Big) ~ dy &= \left[ e^y - \frac{y^3}{3} + y \right]^{1}_{0} \\ &= \left( e^1 - \frac{1}{3} + 1 \right) - \left( e^0 - 0 + 0 \right) \\ &= e - \frac{1}{3} \end{align*}
        $$

    11. There is no solution provided for this question.

    12. First, make a graph of the curve $x = (y - 1)^2 - 1$ and the family of lines $x = by$ for various values of $b$:

        ![Graph of x=(y-1)^2 - 1 and x=by for b=-1,-2.5,0,2.5,1](../../../assets/cemc/calculus-and-vectors/a09bf087-solution12-1.png)

        In general, a line will intersect a parabola at zero, one, or two points. Observe that the given parabola passes through the origin, and that for any choice of $b$, the line $x = by$ will also pass through the origin. Therefore, the given line will intersect the parabola at either one or two points (including the point $(0, 0)$). The two curves will enclose a region if and only if the curves intersect at two points.

        Finding the points of intersection algebraically by equating the two expressions for $x$:

        $$
        \begin{align*} (y - 1)^2 - 1 &= by \\ \left( y^2 - 2y + 1 \right) - 1 &= by \\ y^2 - (b + 2)y &= 0 \\ y\big(y - (b + 2)\big) &= 0 \end{align*}
        $$

        Therefore, the curves intersect when $y = 0$ and $y = b + 2$. The first value corresponds to the known point of intersection, $(0, 0)$. Substituting $y = b + 2$ into the equation $x = by$, we obtain the (possible) second point of intersection, $\big( b(b + 2), b + 2 \big)$.

        If $b = -2$ then the second point is actually equal to $(0, 0)$, so there is only one point of intersection.

        If $b \neq -2$ then $\big( (b(b + 2), b + 2 \big) \neq (0, 0)$ and so there will be two points of intersection.

        Concluding, this means that the curves intersect at two points as long as $b \neq -2$. Therefore, the curves will enclose a region for all $b \neq -2$. The below diagram shows what happens when $b = -2$: ![Graph of x=(y-1)^2 - 1 and x=-2y which intersect at the point (0,0)](../../../assets/cemc/calculus-and-vectors/15f5ef16-solution12-2.png)\
        We see that the value $b = -2$ corresponds to a line that passes through the origin and is tangent to the parabola.

        For the remainder of the solution, assume $b \neq -2$ and that the curves intersect at the points $(0, 0)$ and $\big( b(b + 2), b + 2 \big)$. Below are the graphs of the regions corresponding to $b = -4$, $b = -\frac{1}{2}$, and $b = 1$.

        ![Graph of x=(y-1)^2-1 and x=-4y](../../../assets/cemc/calculus-and-vectors/54198f27-solution12-3-l.png)

        ![Graph of x=(y-1)^2-1 and x=-(1/2)y](../../../assets/cemc/calculus-and-vectors/2c60b4cc-solution12-3-m.png)

        ![Graph of x=(y-1)^2-1 and x=y](../../../assets/cemc/calculus-and-vectors/40a80dc2-solution12-3-r.png)

        The corresponding points of intersection (other than the origin) are:

        $$
        \begin{align*} b &= -4 &\implies y &= b + 2 = -2 & x &= b(b + 2) = 8 \\ b &= -\frac{1}{2} &\implies y &= b + 2 = \frac{3}{2} & x &= b(b + 2) = -\frac{3}{4} \\ b &= 1 &\implies y &= b + 2 = 3 & x &= b(b + 2) = 3 \\ \end{align*}
        $$

        The next step is to calculate the area of the region. In each case, the region is bounded on the left by the curve $x = (y - 1)^2 - 1$, and on the right by the line $x = by$. The region is always contained between $y = 0$ and $y = b + 2$ (the $y$-values of the two points of intersection), but whether $y = 0$ is lower bound for the region depends on the sign of $y = b + 2$. If $b \gt -2$ then the area is given by

        $$
        \int^{b + 2}_{0} \left( by - \left( (y - 1)^2 - 1 \right) \right) ~ dy
        $$

        and if $b \lt -2$, then the area is given by

        $$
        \int^{0}_{b + 2} \left( by - \left( (y - 1)^2 - 1 \right) \right) ~ dy = -\int^{b + 2}_{0} \left( by - \left( (y - 1)^2 - 1 \right) \right) ~ dy
        $$

        by the order of integration rule.

        Evaluating the first integral gives the following expression in terms of $b$:

        $$
        \begin{align*} \int^{b + 2}_{0} \big( by - (y - 1)^2 + 1 \big) ~ dy &= \left[ b \frac{y^2}{2} - \frac{(y - 1)^3}{3} + y \right]^{b + 2}_{0} \\ &= \left( \frac{b(b + 2)^2}{2} - \frac{(b + 1)^3}{3} + (b + 2) \right) - \left( 0 - \frac{(-1)^3}{3} + 0 \right) \\ &= \frac{1}{2} \left( b^3 + 4b^2 + 4b \right) - \frac{1}{3} \left(b^3 + 3b^2 + 3b + 1 \right) + b + 2 - \frac{1}{3} \\ &= \frac{1}{6}b^3 + b^2 + 2b + \frac{4}{3} \\ &= \frac{1}{6}\left( b^3 + 6b^2 + 12b^2 + 8 \right) \\ &= \frac{1}{6}(b + 2)^3 \end{align*}
        $$

        Thus, we need to determine all values of $b \neq -2$ such that $\frac{1}{6} \left( b + 2 \right)^3 = \pm 36$. Solving,

        $$
        \begin{align*} \frac{1}{6} (b + 2)^3 &= \pm 36 \\ (b + 2)^3 &= \pm \left( 6^3 \right) \\ b + 2 &= \pm 6 \\ b &= 4, -8 \end{align*}
        $$

        ![Graph of x=(y-1)^2-1 and x=4y](../../../assets/cemc/calculus-and-vectors/0d264541-solution12-4-l.png)

        ![Graph of x=(y-1)^2-1 and x=-8y](../../../assets/cemc/calculus-and-vectors/2420d53e-solution12-4-r.png)

        Therefore, the enclosed area is equal to $36$ when $b = 4$ or $b = -8$.
