---
title: "The Definite Integral as Net Area"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/83"
course: "Calculus and Vectors"
---

# The Definite Integral as Net Area

## Lesson Part 1

We've defined the definite integral as a limit of Riemann sums.

### In This Module

<!-- -->

-   We will see examples where we can evaluate a definite integral without calculating limits of Riemann sums.

To do this, we're going to use a net area interpretation.

When the regions bounded by the curve $y=f(x)$ and the $x$-axis form recognizable shapes, we can evaluate the integral $\displaystyle \int_{a}^{b}f(x)~dx$ using a net area interpretation.

Recall that a Riemann sum can be interpreted as the **approximate net area** between a curve and the $x$-axis.

Here we're reminded of the picture we drew in the last module.

![An arbitrary function f(x) drawn to show Reimann sum rectangles across the intervals. There are some rectangles above the x-axis and some below.](../../../assets/cemc/calculus-and-vectors/fad90223-riemann_general.png)

While the Riemann sum, when calculated, is just a real number, we still have this underlying physical interpretation. So more specifically,

$$
\begin{gather*} \displaystyle \sum_{k=1}^{n}f(c_{k})~\Delta x = \Bigr(\textit{Area of rectangles lying above the }x\textit{-axis}\Bigr) \\ - \Bigr(\textit{Area of rectangles lying below the }x\textit{-axis}\Bigr) \end{gather*}
$$

When we take the limit of these Riemann sums, we get to the definite integral.

We can interpret a definite integral as the exact net area between a curve and the $x$-axis.

$$
\int_{a}^{b} f(x)dx = \Bigr(\textit{Area above the } x\textit{-axis}\Bigr) - \Bigr ( \textit{Area below the }x\textit{-axis}\Bigr)
$$

### Examples

So let's just look at an example to visualize what's actually happening as $n$ goes to infinity for these Riemann sums.

#### Example 1

Consider the following polynomial in factored form:

$$
f(x) = (x-1)(x-2)(x-3.5)(x-4.5)
$$

It's not pretty. Here we have a degree $4$ polynomial with at least rational roots. And we draw a quick sketch of this polynomial, as you can see.

![](../../../assets/cemc/calculus-and-vectors/32d5c674-riemann_0.png)

??? success "Solution"

    Let's consider some Riemann sums of $f(x)$ over the interval $[1,5]$.

    Here we have $M_{8}$, $M_{16}$, and $M_{32}$.

    ![f(x) with 8 rectangles drawn in over the interval 1,5 and M sub 8 is negative 1.078125000.](../../../assets/cemc/calculus-and-vectors/8370f236-riemann_1.png)

    ![f(x) with 16 rectangles drawn in over the interval 1,5 and M sub 16 is negative 1.368164064.](../../../assets/cemc/calculus-and-vectors/51c161f8-riemann_2.png)

    ![f(x) with 32 rectangles drawn in over the interval 1,5 and M sub 32 is negative 1.441955567.](../../../assets/cemc/calculus-and-vectors/a52e8023-riemann_3.png)

    Here we can see as we move from $8$ to $16$ through to $32$, these rectangular areas drawn representing our Riemann sums are becoming better and better approximations to the net area.

    In the limit, as we let $n$ go to infinity, we're getting the definite integral, which, if interpreted as a net area, is the net area of this shaded region drawn.

    ![A1 is the area between the curve and the x-axis for the interval x=1 to x=2; A2 between 2 and 3.5; A3 between 3.5 and 4.5; A4 between 4.5 and 5.](../../../assets/cemc/calculus-and-vectors/880f0f94-riemann_4.png)

    Now, there are four different components to this area. If we look at this curve $f(x) = (x-1)(x-2)(x-3.5)(x-4.5)$ and the $x$-axis, there are four separate regions that are bounded over the interval from $1$ to $5$.

    We have two positive areas, $A_1$ and $A_3$, and two negative areas, $A_2$ and $A_4$. Now, $A_4$ is a little strange because it's not bounded solely by the curve and the $x$-axis. It's bounded also by this endpoint $x = 5$, so by the vertical line $x = 5$.

    $$
    \begin{align*} \displaystyle \int_{1}^{5} f(x) ~dx &= \displaystyle \lim_{n \rightarrow \infty} M_{n} \\ &= -\dfrac{22}{15} \approx -1.4\overline{6} \end{align*}
    $$

    Now, interpreted as a net area calculation, we have

    $\begin{aligned}\int_{1}^{5} f(x) ~dx &= (\textit{Area above the x-axis})- (\textit{Area below the x-axis}) \\& = (A_{1} + A_{3}) - (A_{2} + A_{4})\end{aligned}$

    Let $A_1$ denote the area of the first bounded region shown. And the other areas are similarly labeled $A_2$, $A_3$, and $A_4$.

    Since area is always a positive quantity, the quantities $A_1$, $A_2$, $A_3$, and $A_4$ are all positive numbers. Since areas $A_1$ and $A_3$ lie above the $x$-axis, they are added to the net area. In contrast, since $A_2$ and $A_4$ line below the $x$-axis, they are subtracted from the net area.

    Now, it's tempting to refer to $A_1$ and $A_3$ as positive signed areas, or simply positive areas, and $A_2$ and $A_4$ as negative signed areas, or simply negative areas, which is okay in context. But keep in mind that this is only to remind ourselves of whether the regions lie above or below the $x$-axis. Of course, area, thinking of it as a geometric measurement, is always a positive quantity.

    So now, there are times when a definite integral can be evaluated using net areas instead of Riemann sums. And often, this is much easier. If we happen to know the values of $A_1$, $A_2$, $A_3$, and $A_4$ in this example, we could just add the positive areas, subtract the negative, then we'd have an answer. Now, unfortunately in this case, the shapes don't look like circles, or rectangles, or anything we recognize, so we can't use that trick here. But for the remainder of this module, we're going to look at examples where we can use this shortcut.

#### Example 2

Evaluate $\displaystyle \int_{0}^{1} \sqrt{1-x^{2}}~dx$. Now, by definition, this is the limit of the Riemann sums. But we're going to attempt to evaluate this using net areas.

??? success "Solution"

    First, notice that $y = \sqrt{1-x^{2}}$ is a continuous function on $[0,1]$, and that $y \geq 0$ for all $x$ in the interval.

    Recall that all continuous functions are integrable. We observe that since $1-x^{2} \ge 0$ over the entire interval from $0$ to $1$, the function $y=\sqrt{1-x^{2}}$ is continuous on the interval from $0$ to $1$. And so the definite integral from $0$ to $1$ is defined.

    Also, we observe that $y \ge 0$ for all $x$ in this interval. So we don't really need to consider net areas here, as all of the area will be lying above the $x$-axis.

    It follows that the integral in question can be interpreted as the area below the curve and above the $x$-axis from $x=0$ to $x=1$.

    So what is this area? Well, if we square both sides of our curve, we get that $y^{2} = 1 - x^{2}$, or rearranging, we get a familiar equation $x^{2} + y^{2} = 1$. This equation defines the circle centered at $(0, 0)$ with radius $1$. So our curve is some section of the unit circle.

    More precisely, the curve $y=\sqrt{1-x^2}$ is the top half of the unit circle. So let's sketch this curve.

    ![The unit circle in the first quadrant.](../../../assets/cemc/calculus-and-vectors/56b191ad-unitcircle.png)

    So the integral can be interpreted as the area under this curve over the interval from $0$ to $1$. This is the area of the shaded quarter circle given in the graph. Well, the area of the unit circle is given by $\pi r^2$ where the radius is $1$, so the area of the entire circle is $\pi$. Therefore, the area of the quarter circle that we're looking for is $\frac{\pi}{4}$. So this is the value of the given definite integral. That is,

    $\begin{aligned}A &= \int_{0}^{1} \sqrt{1-x^{2}}~dx \\&= \frac{1}{4} \pi (1)^{2} \\& = \frac{\pi}{4} \\\end{aligned}$

    Now, take a second to think about evaluating that definite integral using Riemann sums. So we could use particular Riemann sums to get an approximation for this integral for this area. But if we wanted an exact value, the algebra would be quite difficult. So here we get a nice appreciation for the net area interpretation of the integral.

## Lesson Part 2

### Examples

#### Example 3

Evaluate $\displaystyle \int_{-1}^{2} \lvert x\rvert ~dx$ using areas.

??? success "Solution"

    Again, $y = \lvert x \rvert$ is a continuous function on $[-1,2]$ (it's continuous everywhere, but in particular on interval in question) and $y \geq 0$ for all $x$ in $[-1,2]$, so we don't need to deal with net areas, but the definite integral can be interpreted as the area below the curve and above the $x$-axis from $x=-1$ to $x=2$.

    That's a mouthful, but it becomes very clear when we draw the picture. So we have our vertical lines at $x = -1$ and $x = 2$. And we have our curve, $y = \lvert x \rvert$.

    ![](../../../assets/cemc/calculus-and-vectors/92221bab-absx.png)

    And we can see the region bounded by the two vertical lines, our curve, and the $x$-axis forms two triangles with positive areas.

    $\begin{aligned}\int_{-1}^{2} |x|~dx & = \textit{Sum of the areas of two triangles} \\&= \frac{1}{2}(1)(1) + \frac{1}{2}(2)(2) \\ & = \frac{5}{2} \end{aligned}$

    This was much easier than computing limits of Riemann sums!

### Check Your Understanding A

#### Question

Using the given graph of $f(t)$, evaluate $\displaystyle\int_0^6 f(t) d t$.

![A line graph, , described in detail below.](../../../assets/cemc/calculus-and-vectors/cbbcb10e-Definite-Integral-as-Net-Area-quiz02-img01.png)

**Image description:** A line graph $y=f(t)$ passing through the points $(0,-3)$, $(2,0)$, $(3,-1)$, $(5,0)$, and $(6,1)$.

??? success "Answer"

    $\displaystyle\int_0^6 f(t) d t=-4$

    **Feedback**

    The definite integral $\displaystyle\int_0^6 f(t) d t$ calculates the net area between the curve $y=f(t)$ and the $t$-axis from $t=0$ to $t=6$.

    ![Areas bounded by a line graph and the x-axis, described in detail below.](../../../assets/cemc/calculus-and-vectors/5e147523-Definite-Integral-as-Net-Area-quiz02-img02.png)

    **Image description:** Areas bounded by $y=0$ and the line graph $y=f(t)$ passing through the points $(0,-3)$, $(2,0)$, $(3,-1)$, $(5,0)$, and $(6,1)$. The areas consists of three triangles, each defined via three coordinate points as follows: area $A_1$ by $(0,0)$,$(0,-3)$, and $(2,0)$; area $A_2$ by $(2,0)$,$(3,-1)$, and $(5,0)$; and area $A_3$ by $(5,0)$,$(6,0)$, and $(6,1)$.

    $$
    \begin{align*} \int_0^6 f(t) \mathrm{d} t &=-A_1-A_2+A_3 \\ &=-\dfrac{1}{2}(3)(2)-\dfrac{1}{2}(1)(3)+\dfrac{1}{2}(1)(1) \\ &=-4 \end{align*}
    $$

#### Example 4

When using an area interpretation, we can actually exploit things like symmetry of a function in order to evaluate definite integrals. So let's suppose we're given the fact that $\displaystyle \int_{-\pi/2}^{\pi/2} \cos(x) ~ dx = 2$. This is, in fact, true. Don't have to worry right now about how we got it, but let's suppose we have this fact.

Given that $\displaystyle \int_{-\pi/2}^{\pi/2} \cos(x) ~ dx = 2$, and using the symmetry of the cosine curve, evaluate $\displaystyle \int_0^{\pi/2} \cos(x)~dx$, $\displaystyle \int_0^\pi \cos(x)~dx$, and $\displaystyle \int_{-\pi}^{\pi} (1+\cos(x))~dx$.

Can we evaluate the following related integrals? So now we have a three-part problem here. We have three different definite integrals, none of which match the integral given. But somehow, using that information, we want to compute all of these integrals.

Before we start, let's actually have a look at the area interpretation of that first given integral. So here we draw the curve, $y=\cos(x)$.

![The function cos(x) shaded from -pi/2, pi/2 and from 0,pi.](../../../assets/cemc/calculus-and-vectors/84722f06-cos_intro.png)

And we're interested in the interval from $-\frac{\pi}{2}$ to $\frac{\pi}{2}$. So using an area interpretation, $\displaystyle \int_0^{\pi/2} \cos(x)~dx$ is going to be the net area between the curve $y=\cos(x)$ and the $x$-axis over the interval $-\frac{\pi}{2}$ to $\frac{\pi}{2}$.

Well, we're given that that positive area is equal to $2$. So here we have the shaded region has area $2$. So let's use this knowledge, along with our knowledge of the cosine curve, to evaluate the other three integrals.

#### Example 4—Part A

Given that $\displaystyle \int_{-\pi/2}^{\pi/2} \cos(x) ~ dx = 2$, and using the symmetry of the cosine curve, evaluate $\displaystyle \int_0^{\pi/2} \cos(x)~dx$.

??? success "Solution"

    We can interpret the definite integral $\displaystyle \int_{0}^{\pi/2} \cos(x) ~ dx$ as the following shaded area bounded by the cosine curve, the $x$-axis, and the $y$-axis.

    So now we have the same picture, the same curve, $y=\cos(x)$, but now we're only interested in half the interval, from $0$ to $\frac{\pi}{2}$.

    ![](../../../assets/cemc/calculus-and-vectors/14bdc196-ex5a.png)

    By the symmetry of the cosine curve, we know that this area, the area of the shaded region from $0$ to $\frac{\pi}{2}$, is exactly *half* of the original area, $2$.

    Therefore,

    $$
    \int_{0}^{\pi/2} \cos(x) ~ dx = \frac{2}{2} = 1
    $$

#### Example 4—Part B

Given that $\displaystyle \int_{-\pi/2}^{\pi/2} \cos(x) ~ dx = 2$, and using the symmetry of the cosine curve, evaluate $\displaystyle \int_0^\pi \cos(x)~dx$.

??? success "Solution"

    Now, if we look back at our cosine curve over the new interval from $0$ to $\pi$, we now have positive and negative areas, so we have to use a net area interpretation.

    ![](../../../assets/cemc/calculus-and-vectors/64e99b83-ex5b.png)

    We can interpret the definite integral $\displaystyle \int_{0}^{\pi} \cos(x) ~ dx$ as the following *net* area bounded by the cosine curve and the $x$-axis.

    By the symmetry of the cosine curve, the area above the $x$-axis is equal to the area below the $x$-axis, so the net area is zero.

    Now, when we take the integral, we add the positive areas and we subtract the negative areas.

    Therefore,

    $$
    \int_{0}^{\pi} \cos(x) ~ dx = 1- 1= 0
    $$

#### Example 4—Part C

Given that $\displaystyle \int_{-\pi/2}^{\pi/2} \cos(x) ~ dx = 2$, and using the symmetry of the cosine curve, evaluate $\displaystyle \int_{-\pi}^{\pi} (1+\cos(x))~dx$.

??? success "Solution"

    Now we have to draw a new curve. We're not trying to integrate $y = \cos(x)$. Now we're looking at $y = 1 + \cos(x)$. So of course, this $1$ just shifts our graph up $1$ unit in the $y$ direction. So we have new curve drawn here.

    ![](../../../assets/cemc/calculus-and-vectors/a5ab67a2-ex5c.png)

    The interval we're interested in is the interval from $-\pi$ to $\pi$, as we can tell from the limits of integration.

    We can interpret the definite integral $\displaystyle \int_{-\pi}^{\pi}(1+ \cos(x)) ~ dx$ as the area bounded by the curve $y=1+\cos(x)$ and the $x$-axis.

    By the symmetry of cosine curve, we can find the area of the region in the first quadrant, say $A$, and double the area to get our final answer, since the area under the curve between $0$ and $\pi$ is exactly equal to $\frac{1}{2}$ of the total area.

    So let's exploit this symmetry even more. We're going to draw a rectangle onto our graph. The base of the rectangle is the interval from $0$ to $\pi$, and the height of the rectangle is the interval from $0$ to $2$. So this rectangle contains the entire right portion of our area.

    ![](../../../assets/cemc/calculus-and-vectors/bad7033d-ex5c_2.png)

    Now, by symmetry, we can see here that this rectangle contains exactly twice the area that we've labeled $A$, that is $2A$. So if you take the shaded area that we've labeled with the $A$ and you rotate it $180^\circ$ and shift it into place, you can see that we get exactly two copies of it within this rectangle.

    So one way to compute the area of that rectangle is to observe that the area is equal to $2 \times A$.

    Of course, we can also calculate the area of the rectangle the other obvious way, just using the formula using base and height as follows:

    $$
    \underbrace{\pi}_{base} \times \underbrace{2}_{height} = 2\pi
    $$

    So remember that the area in question was $2$ times that shaded area labeled $A$. So the area, $2A$, is equal $2 \pi$.

    Therefore, we have

    $$
    \int_{-\pi}^{\pi} (1+\cos(x)) ~ dx = 2A= 2\pi
    $$

    Notice that for parts b) and c), we didn't need the given integral value $\displaystyle \int_{-\pi/2}^{\pi/2} (1+\cos(x)) ~ dx = 2$. We could have used it, but we found a simpler area interpretation to help.

### Check Your Understanding B

#### Question

Evaluate the following integral using a net area interpretation.

Your answer must be exact, in terms of $\pi$.

![A circle, described in detail below.](../../../assets/cemc/calculus-and-vectors/12453834-Definite-Integral-as-Net-Area-quiz03-img01.png)

**Image description:** A circle of radius $4$ centered at the origin: $x^2+y^2=16$.

??? success "Answer"

    $-4 \pi$

    **Feedback**

    The function $y=-\sqrt{16-x^2}$ is the bottom half of the circle centered at $(0,0)$ with radius $4$.

    ![A semi-circle, described in detail below.](../../../assets/cemc/calculus-and-vectors/c738f8e2-Definite-Integral-as-Net-Area-quiz03-img02.png)

    **Image descrioption:** A semicircle defined by the lower half ($y\lt 0$) of the circle of radius $4$ centered at the origin: $y=-\sqrt{-x^2+16}$. The right half ($x\gt 0$) of this semicircle shaded.

    The given definite integral represents the area above the curve $y=-\sqrt{16-x^2}$ and below the $x$-axis from $x=0$ to $x=4$. This is the area of the shaded quarter circle:

    $$
    \begin{align*} \int_0^4-\sqrt{16-x^2} d x & =-\dfrac{1}{4} \pi r^2 \text{ since } A=\pi r^2 \\ & =-\dfrac{1}{4} \pi(4)^2 \text{ since } r=4 \\ & =-4 \pi \end{align*}
    $$

## Lesson Part 3

### Examples

So let's move on to our final example for the module. This one's going to be a little trickier, but not too bad.

#### Example 5

Use a net area interpretation to prove that $\displaystyle \int_a^b x~dx = \dfrac{b^2-a^2}{2}$ for any $a \lt b$.

??? success "Solution"

    To do this, we're going to be computing areas of triangles and trapezoids. We don't need to use the formula for a trapezoid, but to make the algebra a bit nicer, it is useful to recall the formula for the area of a trapezoid:

    $A = \dfrac{1}{2}{\color{Mulberry}h}({\color{BrickRed}b_{1}}+{\color{NavyBlue}b_{2}})$

    where $\color{Mulberry} h$ is the “height” of the trapezoid and $\color{BrickRed} b_{1}$ and $\color{NavyBlue} b_{2}$ are the two “bases” of the trapezoid.

    ![The function y=x with different positive and negative areas shaded.](../../../assets/cemc/calculus-and-vectors/1ab547b5-trap_0.png)

    We're going to split this into three different cases, because the picture is going to look a little different, depending on where $a$ and $b$ are placed relative to $0$.

    **Case 1: $0\lt a\lt b$**

    Now here's the picture we have. We have the curve $y = x$, and we have our points $a$ and $b$ lying on the positive $x$-axis.

    ![Dotted lines are drawn from points a and b to the curve, and the resulting trapezoid is shaded.](../../../assets/cemc/calculus-and-vectors/15bcd991-trap_1.png)

    So of course, $\int_a^b x~dx$ is equal to the area of this trapezoid. Now using our formula, the height of the trapezoid is just the length of the interval from $a$ to $b$, or the number $b - a$. Now the two bases of our trapezoid are these two vertical lines drawn from the $x$-axis up to our line.

    The first base is the $y$-value at $x = a$. The second base is the $y$-value at $x = b$. So of course we're dealing with the $y = x$. So our two bases are just $a$ and $b$. We get

    $\begin{aligned} \displaystyle \int_{a}^{b} x~dx &= \textit{Area of trapezoid} \\ &= \dfrac{1}{2}(b-a)\left(f(b) + f(a)\right) \\ &= \dfrac{1}{2}(b-a)(b+a) \\ &= \dfrac{b^2 - a^2}{2} \end{aligned}$

    So notice that if we let $a$ slide down to $0$, in other words, we still have $a \lt b$, but we leave the possibility that $a = 0$, then this area actually fills in that whole triangle in the first quadrant.

    ![](../../../assets/cemc/calculus-and-vectors/4e3076bb-trap_1a.png)

    This algebra is a little bit easier. We can find the integral by just computing the area of that triangle. Now it has height $b$ and base $b$. And we get the same answer.

    That is, we get $\displaystyle \int_{a}^{b} x~dx = \frac{1}{2}(b)(b) = \frac{b^{2}-a^{2}}{2}$ as well.

    **Case 2: $a\lt 0\lt b$**

    Our interval is now straddling the point $x = 0$.

    ![](../../../assets/cemc/calculus-and-vectors/3fe326ba-trap_2.png)

    Now here we see that our integral, interpreted as the net area between a and b, involves two different regions, one positive triangle and one negative triangle. So our integral will be

    $\begin{aligned} \displaystyle \int_a^{b} x~dx &= \textit{Area}_{\text{Positive} \Delta} - \textit{Area}_{\text{Negative} \Delta} \\ &= \dfrac{1}{2}(b)(b) - \dfrac{1}{2}(a)(a) \\ &= \dfrac{b^2 - a^2}{2} \end{aligned}$

    **Case 3: $a\lt b \lt 0$**

    So here everything is looking similar to the first case, except for we now have negative area. So $\int_a^b x~dx$ will be the negative of the area of the trapezoid shown.

    ![](../../../assets/cemc/calculus-and-vectors/aeab6ca4-trap_3.png)

    Now we just need to figure out the area of the trapezoid.

    So we need the height and we need the two bases. The height of the trapezoid, which in this case is actually going horizontally, will again be the quantity $b - a$, or the length of the interval from $a$ to $b$.

    So now it just remains to find the two bases of the trapezoid. The short side, the side on the right, has a length equal to $-b$, because, remember, $b$ is a negative number. And the long side, the side on the left, has length equal to $-a$, again, because is $a$ is a negative number. If that's not clear, then you might have to think about that for a second.

    Remembering the negative sign in the front, we get

    $\begin{aligned} \displaystyle \int_{a}^{b} x~dx &= -\textit{Area of trapezoid} \\ &= -\dfrac{1}{2}(b-a)\left[\left(-f(b)\right) + \left(-f(a)\right)\right] \\ & = -\dfrac{1}{2}(b - a)(-b + - a) \\ &= -\dfrac{a^2 - b^2}{2} \\ &= \dfrac{b^2 - a^2}{2} \end{aligned}$

    Now again, if we let $b = 0$, then we're looking at the area of a negative triangle and we get the same answer.

    ![](../../../assets/cemc/calculus-and-vectors/323c9a66-trap_4.png)

    That is, if $b=0$, then we get $\displaystyle\int_{a}^{b} x~dx = -\frac{1}{2}(a)(a) = \frac{b^{2}-a^{2}}{2}$ as well.

    So now we've exhausted all three cases. So in general, for any $a$ and $b$, if $a \lt b$, we get $\displaystyle \int_a^b x~dx = \dfrac{b^2-a^2}{2}$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 02 |
| Lesson Part 2: Check Your Understanding B | Question 03 |

## Review

### Question 01

Evaluate the integral $\displaystyle\int_{-3}^9(-x+5) d x$ using the given graph.

![The curve y=-x+5](../../../assets/cemc/calculus-and-vectors/55af1fff-definite-integral-as-net-area-review-1-image-1.png)

??? success "Answer"

    $\displaystyle\int_{-3}^9(-x+5) d x=24$

    **Feedback**

    The definite integral $\displaystyle\int_{-3}^9(-x+5) d x$ can be interpreted as the net area between the curve $y=-x+5$ and the $x$-axis over the interval $[-3,9]$.

    ![Calculating the area under y=f(x), described in detail below.](../../../assets/cemc/calculus-and-vectors/dc6c1445-definite-integral-as-net-area-review-1-image-2.png)

    **Image description:** The area between the curve $y=-x+5$ and the $x$-axis over the interval $[-3,9]$ is subdivided into two: (1) a positive area in the subinterval $-3,5$, which is a triangle defined by the coordinates $(-3,0)$, $(5,0)$, and $(-3,8)$; and (2) a negative area in the subinterval $5,9$, which is a triangle defined by the coordinates $(5,0)$, $(9,0)$, and $(9,-4)$.

    Therefore the value of the integral is the net area of the shaded region.

    Positive area: $\dfrac{1}{2}(8)(8)=32$

    Negative area: $\dfrac{1}{2}(4)(4)=8$

    $$
    \int_{-3}^9(-x+5) d x=32-8=24
    $$

### Question 02

Using the given graph of $f(t)$, evaluate $\displaystyle\int_0^6 f(t) d t$.

![A line graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/cbbcb10e-Definite-Integral-as-Net-Area-quiz02-img01.png)

**Image description:** A line graph $y=f(t)$ passing through the points $(0,-3)$, $(2,0)$, $(3,-1)$, $(5,0)$, and $(6,1)$.

??? success "Answer"

    $\displaystyle\int_0^6 f(t) d t=-4$

    **Feedback**

    The definite integral $\displaystyle\int_0^6 f(t) d t$ calculates the net area between the curve $y=f(t)$ and the $t$-axis from $t=0$ to $t=6$.

    ![Areas bounded by a line graph and the x-axis, described in detail below.](../../../assets/cemc/calculus-and-vectors/5e147523-Definite-Integral-as-Net-Area-quiz02-img02.png)

    **Image description:** Areas bounded by $y=0$ and the line graph $y=f(t)$ passing through the points $(0,-3)$, $(2,0)$, $(3,-1)$, $(5,0)$, and $(6,1)$. The areas consists of three triangles, each defined via three coordinate points as follows: area $A_1$ by $(0,0)$,$(0,-3)$, and $(2,0)$; area $A_2$ by $(2,0)$,$(3,-1)$, and $(5,0)$; and area $A_3$ by $(5,0)$,$(6,0)$, and $(6,1)$.

    $$
    \begin{align*} \int_0^6 f(t) \mathrm{d} t &=-A_1-A_2+A_3 \\ &=-\dfrac{1}{2}(3)(2)-\dfrac{1}{2}(1)(3)+\dfrac{1}{2}(1)(1) \\ &=-4 \end{align*}
    $$

### Question 03

Evaluate the following integral using a net area interpretation.

Your answer must be exact, in terms of $\pi$.

![A circle, described in detail below.](../../../assets/cemc/calculus-and-vectors/12453834-Definite-Integral-as-Net-Area-quiz03-img01.png)

**Image description:** A circle of radius $4$ centered at the origin: $x^2+y^2=16$.

??? success "Answer"

    $-4 \pi$

    **Feedback**

    The function $y=-\sqrt{16-x^2}$ is the bottom half of the circle centered at $(0,0)$ with radius $4$.

    ![A semi-circle, described in detail below.](../../../assets/cemc/calculus-and-vectors/c738f8e2-Definite-Integral-as-Net-Area-quiz03-img02.png)

    **Image description:** A semicircle defined by the lower half ($y\lt 0$) of the circle of radius $4$ centered at the origin: $y=-\sqrt{-x^2+16}$. The right half ($x\gt 0$) of this semicircle shaded.

    The given definite integral represents the area above the curve $y=-\sqrt{16-x^2}$ and below the $x$-axis from $x=0$ to $x=4$. This is the area of the shaded quarter circle:

    $$
    \begin{align*} \int_0^4-\sqrt{16-x^2} d x & =-\dfrac{1}{4} \pi r^2 \text{ since } A=\pi r^2 \\ & =-\dfrac{1}{4} \pi(4)^2 \text{ since } r=4 \\ & =-4 \pi \end{align*}
    $$

## Exercises

1.  Evaluate the following definite integrals using a net area interpretation.

    <!-- -->

    a.  $\displaystyle \int_{1}^{3} (x-3)~dx$
    b.  $\displaystyle \int_{3}^{6} (x-3)~dx$
    c.  $\displaystyle \int_{0}^{6} (x-3)~dx$

2.  Evaluate the following definite integrals using a net area interpretation.

    <!-- -->

    a.  $\displaystyle \int_{0}^{2} \sqrt{4-x^{2}}~dx$
    b.  $\displaystyle \int_{-3}^{3} \sqrt{9-x^{2}}~dx$
    c.  $\displaystyle \int_{-1}^{0} -\sqrt{1-x^{2}}~dx$

3.  ![Piecewise linear passing through (0,0),(2,2),(2,3),(4,-2),(5,0) in order](../../../assets/cemc/calculus-and-vectors/4b908650-exercise3.png) Given the sketch of a piecewise function $f(x)$ over the interval $[0,5]$, calculate the exact value of the integral $\displaystyle \int_{0}^{5} f(x)~dx$.

4.  ![f(x) is -2 for x less than -3; x+1 between -3,-1; sqrt(1-x^2) between -1, 1; -x+1 between 1,2; 2x-5 between 2,3; 1 for x greater than 3](../../../assets/cemc/calculus-and-vectors/0e9e3317-exercise4.png)Given the sketch of a piecewise function $g(x)$ over the interval $[-4,4]$ calculate the exact value of the integral $\displaystyle \int_{-4}^{4} g(x)~dx$.

5.  Sketch the regions described below and express the area of each region using a definite integral.

    <!-- -->

    a.  The area below the curve $y=\cos(x)$ and above the $x$-axis over the interval $\left[ -\frac{\pi}{2} , \frac{\pi}{2} \right]$.
    b.  The area below the curve $y= 9-x^{2}$ and above the $x$-axis.
    c.  The area above the curve $y=x^{2}-4$ and below the $x$-axis.

6.  Evaluate the following definite integrals by interpreting them as net areas.

    <!-- -->

    a.  $\displaystyle \int_{-1}^{3} (2-\left \lvert x \right \rvert)~dx$
    b.  $\displaystyle \int_{0}^{5} (\left \lvert x-3 \right \rvert-1)~dx$
    c.  $\displaystyle \int_{-2}^{2}\left(1+ \sqrt{4-x^{2}}\right)~dx$

7.  Given that $\displaystyle \int_{-\pi/2}^{\pi/2} \cos(x) ~ dx = 2$, evaluate $\displaystyle \int_{-\pi/2}^{\pi/2} (2+ \cos(x) )~ dx$.

8.  Given that $\displaystyle \int_{0}^{1} x^{3} ~dx= \frac{1}{4}$, evaluate the following definite integrals using a net area interpretation and symmetry.

    <!-- -->

    a.  $\displaystyle \int_{-1}^{1} x^{3} ~dx$
    b.  $\displaystyle \int_{-1}^{1} |x|^{3} ~dx$
    c.  $\displaystyle \int_{-2}^{-1} -(x+2)^{3} ~dx$

9.  ![Graph of 0.14xx(x-4)(x-7), for x between 0 and 7](../../../assets/cemc/calculus-and-vectors/fba61f4c-exercise9.png) Given the graph of a continuous function $f(x)$ over the interval $[0,7]$, order the following quantities from greatest to least:

    <!-- -->

    a.  $\displaystyle \int_{0}^{7}f(x)~dx$
    b.  $\displaystyle \int_{0}^{4}f(x)~dx$
    c.  $\displaystyle \int_{4}^{4}f(x)~dx$
    d.  $\displaystyle \int_{4}^{0}f(x)~dx$
    e.  $\displaystyle \int_{4}^{7}f(x)~dx$
    f.  $\displaystyle \int_{0}^{3}f(x)~dx$

    Estimate each value using the gridlines provided.

??? success "Answers"

    1.  <!-- -->

        a.  $-2$
        b.  $\frac{9}{2}$
        c.  $0$

    2.  <!-- -->

        a.  $\pi$
        b.  $\dfrac{9}{2}\pi$
        c.  $-\dfrac{\pi}{4}$

    3.  $\displaystyle \int_{0}^{5} f(x)~dx = 3$

    4.  $\dfrac{\pi}{2}-\dfrac{7}{2}$

    5.  <!-- -->

        a.  ![Area bounded by cos(x) and x-axis filled in](../../../assets/cemc/calculus-and-vectors/c03fd391-answer5a.png) $A = \displaystyle \int_{\frac{-\pi}{2}}^{\frac{\pi}{2}} \cos(x) ~dx$
        b.  ![Area bounded by 9-x^2 and x-axis filled in](../../../assets/cemc/calculus-and-vectors/2b0d8878-answer5b.png) $A = \displaystyle \int_{-3}^{3} (9-x^{2}) ~dx$
        c.  ![Area bounded by x^2-4 and x-axis filled in](../../../assets/cemc/calculus-and-vectors/cd47da8a-answer5c.png) $A = -\displaystyle \int_{-2}^{2} (x^{2}-4) ~dx$

    6.  <!-- -->

        a.  ![Area bounded by -abs(x)+2, x=3, x=-1, y=1](../../../assets/cemc/calculus-and-vectors/53a87e60-answer-solution6a.png) $A = -\displaystyle \int_{-1}^{3} \left( -\left\lvert x \right\rvert + 2 \right) ~dx = 3$
        b.  ![Area bounded by abs(x-3)-1, x=0, x=5](../../../assets/cemc/calculus-and-vectors/8925d816-answer-solution6b.png) $A = -\displaystyle \int_{0}^{5} \left( \left\lvert x - 3 \right\rvert - 1 \right)~dx = \frac{3}{2}$
        c.  ![Area bounded by 1+sqrt(4-x^2), x=-2, x=2](../../../assets/cemc/calculus-and-vectors/022d8647-answer-solution6c.png)$\begin{aligned} A &= \displaystyle \int_{-2}^{2} \left(1+\sqrt{4-x^{2}}\right) ~dx \\ & = \underbrace{\frac{\pi (2)^{2}}{2}}_{\text{Area of semi circle}} + \underbrace{(4)(1)}_{\text{Area of rectangle}} \\ & = 2 \pi + 4 \end{aligned}$

    7.  ![Area bounded by 2+cos(x), x=-pi/2, x=pi/2](../../../assets/cemc/calculus-and-vectors/a8c2b67a-answer7.png) $\displaystyle \int_{\frac{-\pi}{2}}^{\frac{\pi}{2}} (2+\cos(x))~dx = 2 + 2\pi$

    8.  <!-- -->

        a.  ![Area bounded by x^3, x=-1,x=1](../../../assets/cemc/calculus-and-vectors/281f0737-answer-solution8a.png) $\displaystyle \int_{-1}^{1} x^{3} ~dx = -\frac{1}{4} + \frac{1}{4} = 0$
        b.  ![Area bounded by abs(x)^3, x=-1,x=1](../../../assets/cemc/calculus-and-vectors/24eaf339-answer-solution8b.png) $\displaystyle \int_{-1}^{1} \left\lvert x \right\rvert^{3} ~dx = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$
        c.  ![Area bounded by -(x+2)^3, x=-2,x=-1](../../../assets/cemc/calculus-and-vectors/b305a284-answer-solution8c.png) $\displaystyle \int_{-2}^{-1} -(x+2)^{3} ~dx = -\frac{1}{4}$

    9.  $\displaystyle \int_{4}^{0}f(x)~dx \lt \displaystyle \int_{4}^{7}f(x)~dx \lt \displaystyle \int_{4}^{4}f(x)~dx \lt \displaystyle \int_{0}^{7}f(x)~dx \lt \displaystyle \int_{0}^{3}f(x)~dx \lt \displaystyle \int_{0}^{4}f(x)~dx$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The function $y = \sqrt{4-x^{2}}$ is the top half of the circle of radius 2, centred at the origin. The definite integral is the net area between this curve and the $x$-axis from $x=0$ to $x=2$, which is exactly the (positive) area of the quarter circle lying in the first quadrant. Therefore,

            $$
            \int_{0}^{2} \sqrt{4-x^{2}}~dx = \frac{1}{4} \pi(2)^{2} = \pi
            $$

        b.  The function $y = \sqrt{9-x^{2}}$ is the top half of the circle of radius 3, centred at the origin. The definite integral is the net area between this curve and the $x$-axis from $x=-3$ to $x=3$, which is exactly the (positive) area of the semicircle lying above the $x$-axis. Therefore,

            $$
            \int_{-3}^{3} \sqrt{9-x^{2}}~dx = \frac{1}{2} \pi(3)^{2} = \frac{9}{2}\pi
            $$

        c.  The function $y = -\sqrt{1-x^{2}}$ is the bottom half of the circle of radius 1, centred at the origin. The definite integral is the net area between this curve and the $x$-axis from $x=-1$ to $x=0$, which is exactly the (negative) area of the quarter circle lying in the third quadrant. Therefore,

            $$
            \int_{-1}^{0} \sqrt{1-x^{2}}~dx = - \frac{1}{4} \pi(1)^{2} =- \frac{\pi}{4}
            $$

    3.  There is no solution provided for this question.

    4.  The function $g(x)$ consists of various lines segments and a semicircle. We calculate the (signed) areas of the various triangles, rectangles and the semicircle (from left to right) and find that the net area between $g(x)$ and the $x$-axis over $[-4,4]$ is

        $$
        A = -(2)(1) - \frac{1}{2}(2)(2) + \frac{1}{2} \pi (1)^{2} - \frac{1}{2}(1)(1) + 0 + (1)(1) = \frac{\pi}{2}-\frac{7}{2}
        $$

        Therefore, we have $\displaystyle \int_{-3}^{4} g(x)~dx = \dfrac{\pi}{2}-\dfrac{7}{2}$

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  ![Area bounded by -abs(x)+2, x=3, x=-1, y=1](../../../assets/cemc/calculus-and-vectors/53a87e60-answer-solution6a.png) The given integral can be interpreted as the net area under the curve $f(x) = 2-|x|$ over the interval $[-1,2]$. Using a sketch, we see this net area can be divided into a square and three triangles. (Alternatively, you can treat $A_{1}$ and $A_{2}$ together as a trapezoid, but splitting it this way lets us use the fact that $A_{1} = A_{4}$.) $A_{1}$, $A_{2}$, and $A_{3}$ contribute “positive” area to the integral, while $A_{4}$ contributes “negative” area. In other words, we have

            $$
            \begin{align*} \int_{-1}^{3} (2-|x|)~dx & = A_{1} + A_{2} + A_{3} - A_{4}\\ & = A_{2}+ A_{3} +\underbrace{(A_{1}-A_{4})}_{=0} \\ & = (1)(1) + \frac{1}{2}(2)(2) = 1 + 2 = 3 \end{align*}
            $$

        b.  ![Area bounded by abs(x-3)-1, x=0, x=5](../../../assets/cemc/calculus-and-vectors/8925d816-answer-solution6b.png) $A = -\displaystyle \int_{0}^{5} \left( \left\lvert x - 3 \right\rvert - 1 \right)~dx = \frac{3}{2}$ The given integral can be interpreted as the net area under the curve $f(x) = |x-3|-1$ over the interval $[0,5]$. Using a sketch, we see this net area can be divided into three triangles, the first and third contributing “positive” area to the integral, while the second contributes “negative” area. Therefore we have

            $$
            \begin{align*} \int_{0}^{5} (|x-3|-1)~dx & = \frac{1}{2}(2)(2) - \frac{1}{2}(2)(1) + \frac{1}{2}(1)(1) \\ & = 2 - 1 + \frac{1}{2} = \frac{3}{2} \end{align*}
            $$

        c.  ![Area bounded by 1+sqrt(4-x^2), x=-2, x=2](../../../assets/cemc/calculus-and-vectors/022d8647-answer-solution6c.png) As $f(x) = 1+\sqrt{4-x^{2}} \geq 0$ for all $x$ in $[-2,2]$, our integral can be interpreted as the area between the curve $y = 1+\sqrt{4-x^{2}}$ and the $x$-axis over $[-2,2]$. We have $(y -1)^{2}= 4-x^{2}$, or equivalently, $x^{2} + (y-1)^{2} = 4$, so our curve is the top half of the circle centred at $(0,1)$ with radius $2$. The integral is the area of the semicircle plus the area of the rectangle lying below it.

            $$
            \begin{align*} \int_{-2}^{2} \left(1+\sqrt{4-x^{2}}\right) ~dx & = \underbrace{\frac{\pi (2)^{2}}{2}}_{\text{Area of semi circle}} + \underbrace{(4)(1)}_{\text{Area of rectangle}} \\ & = 2 \pi + 4 \end{align*}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  ![Area bounded by x^3, x=-1,x=1](../../../assets/cemc/calculus-and-vectors/281f0737-answer-solution8a.png) Disregarding signs, we see that the magnitude of the area to the right of $x = 0$ exactly matches the magnitude the area to the left of $x = 0$. The net area is the sum of the (signed) areas; since $x^3 \gt 0$ for $x \gt 0$ and $x^3 \lt 0$ for $x \lt 0$, the signed areas cancel out and thus $\displaystyle \int_{-1}^{1} x^{3} ~dx = -\frac{1}{4} + \frac{1}{4} = 0$.
        b.  ![Area bounded by abs(x)^3, x=-1,x=1](../../../assets/cemc/calculus-and-vectors/24eaf339-answer-solution8b.png) By symmetry, we see that the area to the right of $x = 0$ exactly matches that of the area to the left of $x = 0$ and that they are the same sign. The net area is thus double the area of $\displaystyle \int_0^1 \left\lvert x \right\rvert^3 ~dx$, giving $\displaystyle \int_{-1}^{1} \left\lvert x \right\rvert^{3} ~dx = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}$.
        c.  ![Area bounded by -(x+2)^3, x=-2,x=-1](../../../assets/cemc/calculus-and-vectors/b305a284-answer-solution8c.png) As shown in the diagram, the graph of $y = x^3$ is the reflection of $-(x + 2)^3$ about the axis $x = -1$. Then the magnitude of the area bounded by $-(x + 2)^3, x^3$, and the $x$-axis will be twice that of $\displaystyle \int_{-1}^0 x^3 ~dx= -\frac{1}{4}$, giving an area of $-\dfrac{1}{2}$. By symmetry, $\displaystyle \int_{-2}^{-1} -(x+2)^{3} ~dx$ is half this area, or $-\dfrac{1}{4}$.

    9.  There is no solution provided for this question.
