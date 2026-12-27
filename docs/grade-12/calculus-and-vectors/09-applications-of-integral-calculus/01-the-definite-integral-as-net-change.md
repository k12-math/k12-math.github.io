---
title: "The Definite Integral as Net Change"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/100"
course: "Calculus and Vectors"
---

# The Definite Integral as Net Change

## Lesson Part 1

### In This Unit

<!-- -->

-   We will explore some applications of integral calculus.
-   In particular, we will use definite integrals to calculate the net change of a quantity, volumes of three-dimensional solids, average values of functions, and lengths of curves.
-   The end of the unit will be devoted to the topic of differential equations including a discussion of direction fields, sketching solutions to differential equations, models for exponential growth and decay, and Newton's law of cooling.

### Introduction

In this first module, we will look at the definite integral as net change.

The fundamental theorem of calculus, part 2, states that if $f(x)$ is continuous on a closed interval $[a,b]$, then the integral from $a$ to $b$ of $f(x)$ with respect to $x$ is equal to the difference between the function capital $F$ evaluated at $b$ and the function capital $F$ evaluated at $a$, where the function $F$ is any antiderivative of $f$. This is shown as

$$
\int_{a}^{b} f(x) ~ dx = F(b) - F(a)
$$

Since $F' = f$, we can rewrite this equation as

$$
\int_{a}^{b} F'(x)~ dx = F(b) - F(a)
$$

From the definition of a derivative, the function $F'(x)$ denotes the rate of change of $y=F(x)$ with respect to the variable $x$.

The quantity $F(b) - F(a)$ is the change in $y=F(x)$ corresponding to the change in $x$ from $a$ to $b$.

Therefore, the above equality is asserting that the integral of a rate of change of a quantity is equal to the net change in the quantity.

It is important to note that the quantity $F(b)-F(a)$ represents the **net** change in $f(x)$.

The function $y=F(x)$ may not be increasing or decreasing over the entire interval $[a,b]$. In other words, this quantity doesn't take into account how $f(x)$ changes from $f(a)$ to $f(b)$.

For example, $y$ could increase, then decrease, then increase again.

![A monotonic function and an oscillatory function both showing the same net change.](../../../assets/cemc/calculus-and-vectors/7413e4f1-net_change.png)

$F(b)-F(a)$ does not take into account the movement in both directions, only the net change.

We can reformulate part 2 of the fundamental theorem of calculus, in the context of net change, as follows:

Net Change Theorem

The integral of a rate of change of a quantity is the net change of the quantity. More formally, the integral from $a$ to $b$ of capital $F'(x)$ with respect to $x$ is equal to capital $F$ evaluated at $b$ minus capital $F$ evaluated at $a$. This is shown as

$$
\int_{a}^{b} F'(x)~dx = F(b) - F(a)
$$

This module will be devoted to exploring this theorem. This idea of net change is perhaps best explained using the notion of the displacement of a particle.

## Lesson Part 2

### Distance Versus Displacement

Suppose that a particle moves in a straight line where its position at time $t$ is given by the function $s(t)$.

Then, as we know, the particle's velocity at time $t$ is given by the derivative of the position. In other words, $v(t) = s'(t)$.

By the net change theorem, we know that for any time interval $t=a$ to $t=b$, the position at $t=b$ minus the position at $t=a$ is equal to the integral from $a$ to $b$ of the derivative $s'(t)$ with respect to $t$. Of course, this derivative is simply the velocity function, so we can rewrite this as the integral from $a$ to $b$ of $v(t)$ with respect to $t$. This is shown as

$$
s(b) - s(a) = \int_{a}^{b} s'(t)~dt= \int_{a}^{b} v(t)~dt
$$

for any time interval $a\leq t\leq b$.

Now, recall the net area interpretation of an integral. This is stating that the net change in position from $t=a$ to $t=b$ is equal to the net area between the velocity curve and the $x$-axis over the interval $[a,b]$.

The net change in the position of the particle, that is the difference between the particle's initial position and final position, is called the displacement of the particle.

The displacement is a **vector quantity** as it has a magnitude and a direction (positive or negative sign). A positive sign signifies a positive change in position. Whereas a negative sign signifies a negative change in position.

What if we wanted to calculate the total distance travelled by the particle over $[a,b]$ as read by an odometer?

In this case, we are not looking for the net change in position, we are looking for the total ground covered by the particle, ignoring whether the movement was in the positive or in the negative direction.

Distance is a **scalar quantity**.

### Examples

#### Example 1

Let's look at a simple example just to make sure that we know the difference between these two quantities. Suppose you are standing on the real number line at the origin, the point $x=0$.

![](../../../assets/cemc/calculus-and-vectors/1f41a19f-example1b.png)

If you move $3$ units to the right and then change directions and move $1$ unit to the left, you are now standing at the point $x=2$.

What was your displacement over this trip? To find the displacement, we simply take the final position and subtract the initial position from it. In this case, the final position is $x=2$, whereas the initial position was $x=0$. Your displacement was $2 - 0 = +2$ units.

For the distance, we want the total ground covered, whether or not it was in the positive or the negative direction. The first leg of the trip we travel three units to the right. The second leg, we travel one unit to the left. The distance you travelled was $3 + 1 = 4$ units.

Let's try another similar example, let's start at the point $x=-1$.

![](../../../assets/cemc/calculus-and-vectors/5083f4f2-example1a.png)

If you move $3$ units to the left and then move $2$ units to the right, you are now standing at the point $x=-2$.

Again, to find the displacement, we take the final position minus the initial position. Here, your displacement was $-2 - (-1) = -1$ unit. The negative sign signifies that our displacement was one unit to the left.

Now, to find the total distance traveled, we consider those two legs of the trip separately. In the first leg, we traveled three units to the left. So we picked up a distance of three units. The second leg we traveled an additional two units now to the right. So we gain an additional two units of distance. The distance you travelled was $3 + 2 = 5$ units.

## Lesson Part 3

### Examples

#### Example 2

Now, let's try an example that's a little bit harder. A car drives on a straight highway with a varying velocity.

The velocity of the car (in km/h) at time $t \geq 0$ (in h) is given by the function $v(t) = 75+50t - 25t^{2}$.

Find the total distance travelled by the car over the first $3$ hours.

??? success "Solution"

    Now, this question is asking us to find a distance without knowing a formula for the position function $s(t)$, but we can do so using the net change theorem via the velocity function. First thing we need to do is figure out whether the car is traveling forward for the entire trip or changes direction at some point. Writing the polynomial, $v(t)$, in factored form, we get $v(t) = -25(t+1)(t-3)$ and so we see that $v(t) \geq 0$ for all $t$ in the interval $[0,3]$.

    This means that the car is moving forwards (positive direction) for the first $3$ hours.

    Now, since the car never changes directions during this trip, the total distance travelled is equal to the net change in position (or displacement) of the car over the time interval.

    By the net change theorem, the displacement, which is equal to the position at t equals 3 minus the position at t equals 0, is equal to the integral from 0 to 3 of the velocity function.

    $$
    \text{displacement} = s(3) - s(0) = \displaystyle \int_{0}^{3} v(t)~dt
    $$

    Substitute the quadratic as our integrand

    $$
    \displaystyle \int_{0}^{3} v(t)~dt = \displaystyle \int_{0}^{3} \left(75+50t - 25t^{2}\right)~dt
    $$

    By inspection we find that that one anti-derivative of our velocity function is

    $$
    \displaystyle \int_{0}^{3} \left(75+50t - 25t^{2}\right)~dt = \Big[ 75t + 25t^{2} - \frac{25}{3}t^{3} \Big]_{0}^{3}
    $$

    We can use the fundamental theorem of calculus to evaluate this integral. Substitute in the upper limit into our anti-derivative and subtracting off the anti-derivative evaluated at $0$.

    $$
    \begin{align*}\Big[ 75t + 25t^{2} - \frac{25}{3}t^{3} \Big]_{0}^{3} &= \left(75(3) + 25(3)^{2} - \frac{25}{3}(3)^{3} \right) - (0)\\ &= 225 + 225 - 225\\ &= 225 \text{ km} \end{align*}
    $$

    Putting it all together, we have

    $$
    \begin{align*}\text{displacement} &= s(3) - s(0) = \displaystyle \int_{0}^{3} v(t)~dt\\ &= \displaystyle \int_{0}^{3} \left(75+50t - 25t^{2}\right)~dt\\ &= \Big[ 75t + 25t^{2} - \frac{25}{3}t^{3} \Big]_{0}^{3}\\ &= \left(75(3) + 25(3)^{2} - \frac{25}{3}(3)^{3} \right) - (0)\\ &= 225 + 225 - 225\\ &= 225 \text{ km} \end{align*}
    $$

    Since the distance is equal to this displacement, we get that the distance travelled over the first $3$ hours is $\displaystyle \int_{0}^{3} v(t)~dt = 225$ km, which is the area under the $v(t)$ curve over $[0,3]$.

    ![](../../../assets/cemc/calculus-and-vectors/128164fc-example2.png)

##### Remark

Notice that we briefly mentioned a position function, $s(t)$, of the car in this last example. In order to define a position function for the car, we first need to decide on a point of reference relative to which the position of the car is measured.

Since we are only looking for the distance travelled here, we are only interested in the change in the car's position, which is independent of its position relative to any point of reference. So we don't need an explicit formula for $s(t)$.

## Lesson Part 4

### Examples

#### Example 3 — Part A

A particle moves along a line with velocity at time $t$ given by $v(t) = 18t-6t^{2}$ (measured in m/s). Find the displacement of the particle during the time interval $0 \leq t \leq 4$.

??? success "Solution"

    The displacement of a particle can be found using the net change theorem. By the net change theorem, the displacement from $t=0$ to $t=4$ is equal to the integral from 0 to 4 of our velocity function with respect to time.

    $$
    s(4) - s(0) = \displaystyle \int_{0}^{4} v(t)~dt
    $$

    Substituting our velocity function, we get the following definite integral

    $$
    \displaystyle \int_{0}^{4} v(t)~dt = \displaystyle \int_{0}^{4} \left(18t - 6t^{2}\right)~dt
    $$

    Using a couple of applications of the power rule, we find that one antiderivative for the velocity function is

    $$
    \displaystyle \int_{0}^{4} \left(18t - 6t^{2}\right)~dt = \Bigr[9t^{2} - 2t^{3}\Bigr]_{0}^{4}
    $$

    We evaluate this antiderivative at the upper and lower limits

    $$
    \begin{align*}\Bigr[9t^{2} - 2t^{3}\Bigr]_{0}^{4} &= \Bigr(9(4)^{2} - 2(4)^{3}\Bigr )- (0)\\ \ &= 16\end{align*}
    $$

    Putting it all together, we have

    $$
    \begin{align*} s(4) - s(0)&= \displaystyle \int_{0}^{4} v(t)~dt\\ &= \displaystyle \int_{0}^{4} \left(18t - 6t^{2}\right)~dt\\ &= \Bigr[9t^{2} - 2t^{3}\Bigr]_{0}^{4}\\ &= \Bigr(9(4)^{2} - 2(4)^{3}\Bigr )- (0)\\ &= 16 \end{align*}
    $$

    We conclude that the displacement is $16$ metres. Since this is a positive number, the displacement was in the positive direction.

#### Example 3 — Part B

A particle moves along a line with velocity at time $t$ given by $v(t) = 18t-6t^{2}$ (measured in m/s). Find the distance travelled by the particle over the same time period ($0 \leq t \leq 4$).

??? success "Solution"

    To determine the total distance traveled from $t=0$ to $t=4$, we first need to identify on which intervals is the particle moving in the positive direction, and which intervals is it moving in the negative direction. In other words, identify the intervals on which $v(t) \geq 0$ and $v(t) \leq 0$.

    Writing the velocity function in factored form, we get

    $$
    v(t) = -6t(t-3)
    $$

    Looking at the factored form, we see the following:

    <!-- -->

    -   $v(t) = 0$ when $t = 0$ and $t = 3$.

        This means that the particle is at rest at these two times.

    -   $v(t) \gt 0$ when $0 \lt t \lt 3$.

        When $t$ is between $0$ and $3$, the term $-6t$ is negative and the term $(t - 3)$ is also negative. That means $v(t)$ is positive.

    -   $v(t) \lt 0$ when $3 \lt t \leq 4$.

        In this case, the term $-6t$ is negative and the term $(t - 3)$ is now positive. That means $v(t)$ is negative.

    If we take right to be the positive direction, then the particle is at rest at $t = 0$, moves to the right from $t=0$ to $t=3$, stops and changes directions at $t=3$, and moves to the left from $t=3$ to $t=4$.

    To find the total ground covered by the particle while moving in the positive direction over the first three seconds and add that to the ground covered while moving in the negative direction for the last second of the trip.

    By the net change theorem, we have

    $$
    \begin{align*} s(3) - s(0)&= \displaystyle \int_{0}^{3} v(t)~dt\\ &= \displaystyle \int_{0}^{3} \left(18t - 6t^{2}\right)~dt\\ &= \Bigr[9t^{2} - 2t^{3}\Bigr]_{0}^{3}\\ &= \Bigr(9(3)^{2} - 2(3)^{3}\Bigr )- (0)\\ &= 27 \end{align*}
    $$

    So the particle travels $27$ m to the right from $t=0$ to $t=3$.

    Since the particle is traveling in the negative direction over the interval $3 \leq t \leq 4$, the displacement in this case will be negative. The total distance traveled, which is what we want, during that time is given by the absolute value of the displacement of the particle.

    By the net change theorem, we have

    $$
    \begin{align*} s(4)-s(3)&= \displaystyle \int_{3}^{4} v(t)~dt\\ &=\displaystyle \int_{3}^{4} \left(18t - 6t^{2}\right)~dt\\ &= \Bigr[9t^{2} - 2t^{3}\Bigr]_{3}^{4}\\ &= \Bigr(9(4)^{2} - 2(4)^{3}\Bigr )- \Bigr(9(3)^{2} - 2(3)^{3}\Bigr)\\ &= 16 - 27\\ &= -11 \end{align*}
    $$

    So the particle travels $11$ m to the left over $3 \leq t \leq 4$ and hence the distance covered over that time period is $\lvert -11 \rvert = 11$ m.

    To find the total distance, we simply add these two quantities, and we find the total distance traveled by the particle from $t=0$ to $t=4$ is $27$ m $+ 11$ m $= 38$ m.

##### Remark

We could have found this value of $-11$ m without integrating, we could have used the information from part a and the first integral from part b.

Since the particle only changes directions once, moves to the right $27$ m, and has a total displacement of $+16$ m, the particle must have moved $27-16=11$ m to the left.

If we sketch the velocity curve $v(t) = 18t - 6t^2$ over $[0,4]$, then we can interpret the answers to part a and part b in terms of areas.

![](../../../assets/cemc/calculus-and-vectors/2b43fd8d-example3_3.png)

We see in the picture that the velocity curve and the $t$-axis enclose two regions, one above the axis and one below. The area of the first region above the $x$-axis, $A_1$, is $27$ and is positive. The area of the second region below the $x$-axis, $A_2$, is $11$ and is negative.

The displacement of the particle is equal to the integral of the velocity function from $t=0$ to $t=4$, which of course, is the net area between the velocity curve and the $t$-axis over this same interval.

$\begin{aligned} \text{displacement} &= \int_{0}^{4} v(t)~dt \\& = \int_{0}^{3} v(t)~dt + \int_{3}^{4} v(t)~dt\\ &= A_{1} - A_{2} \end{aligned}$

Substituting the values for $A_1$ and $A_2$ we get $27 - 11$, which is equal to $16$.

The distance, on the other hand, is the sum of the two areas.

$\begin{aligned} \text{distance} & = \int_{0}^{3} v(t)~dt + \left| \int_{3}^{4} v(t)~dt \right| \\ &= A_{1} + A_{2} \end{aligned}$

Substituting our values for $A_1$ and $A_2$, we have $27 + 11$, which equals $38$

#### Check Your Understanding A

##### Question

The velocity of a particle at time $t$ is given by the following graph.

![A line graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/1d9989e9-AIC-Definite-Integral-as-Net-Change-CYUA-img-1.png)

**Image Description:** A line graphing showing time, $t$, on the $x$-axis and velocity, $v(t)$, on the $y$-axis. The line starts at the origin, $(0, 0)$ and passes through the coordinates $(2, 1)$, $(3, 0)$, $(4, 3)$, and $(5, 0)$.

<!-- -->

a.  Determine the displacement of the particle from $t=0$ to $t=5$.
b.  Determine the total distance traveled by the particle from $t=0$ to $t=5$.

??? success "Answer"

    <!-- -->

    a.  Displacement of the particle from $t=0$ to $t=5$ is $-1.5$.
    b.  Total distance traveled by the particle from $t=0$ to $t=5$ is $4.5$.

    **Feedback**

    ![A line graph and its area, described in detail below.](../../../assets/cemc/calculus-and-vectors/6e3fe3fa-AIC-Definite-Integral-as-Net-Change-CYUA-img-2.png)

    **Image Description:** A line graphing showing time, $t$, on the $x$-axis and velocity, $v(t)$, on the $y$-axis. The line starts at the origin, $(0, 0)$ and passes through the coordinates $(2, 1)$, $(3, 0)$, $(4, 3)$, and $(5, 0)$. The area bounded by this graph and the $x$-axis is subdivided into two parts: $A_1$ containing the area above the $x$-axis, bounded by the line graph passing through $(0,0),\,(2,1)$, and $(3,0)$; and $A_2$ containing the area below the $x$-axis, bounded by the line graph passing through $(3,0),\,(4,-3)$, and $(5,0)$.

    <!-- -->

    a.  First we note that the area above the $x$-axis from $t=0$ to $t=3$ is

        $$
        A_1=\dfrac{1}{2} \text { (1) (3) }=1.5
        $$

        and the area below the $x$-axis from $t=3$ to $t=5$ is

        $$
        A_2=\dfrac{1}{2}(3)(2)=3 .
        $$

        Therefore the displacement of the particle is given by

        $$
        s(5)-s(0)=\int_0^5 v(t) d t=A_1-A_2=1.5-3=-1.5
        $$

    b.  The total distance traveled is given by

        $$
        \begin{align*} \left|\int_0^3 v(t) d t\right|+\left|\int_3^5 v(t) d t\right| & =\left|A_1\right|+\left|-A_2\right| \\ & =A_1+A_2 \\ & =1.5+3 \\ & =4.5 \end{align*}
        $$

#### Example 3 — Part C

A particle moves along a line with velocity at time $t$ given by $v(t) = 18t-6t^{2}$ (measured in m/s). Suppose that we fix a point (a home base) along the line on which the particle is traveling and let $s(t)$ be the position of the particle at time $t$, relative to the home base. Given that the particle is $5$ metres to the left of home base at $t=0$ s, find the position of the particle relative to the home base at $t=2$ s.

??? success "Solution"

    Let $s(t)$ be the position function of the particle (in m), relative to home base.

    We're given that at $t = 0$, our particle is situated minus $5$ metres relative to our home base. In other words, we are given the velocity function $v(t)$ and the initial position $s(0) = -5$. We are asked to find is $s(2)$. We can do so just using the velocity function. So how would we find the position at $t = 2$? Well, the particle's position at $t = 2$ can be decomposed as follows.

    $s(2)$ is equal to the starting position $s(0)$ plus the displacement of the particle over the first two seconds. This is $s(2) - s(0)$. Once we've written this equation down, it's very clear that this is correct because, of course, $s(0)$ cancels with the negative $s(0)$, and we're just left with $s(2)$.

    $$
    s(2)=\underbrace{s(0)}_{\substack{ \text{starting} \\ \text{position}}} + \underbrace{s(2) - s(0)}_{\text{displacement}}
    $$

    Now, by the net change theorem, this displacement, $s(2) - s(0)$, is just the integral from $0$ to $2$ of the velocity function

    $$
    \underbrace{s(0)}_{\substack{ \text{starting} \\ \text{position}}} + \underbrace{s(2) - s(0)}_{\text{displacement}}= s(0)+ \displaystyle \int_{0}^{2} v(t)~dt
    $$

    Substituting the value of $-5$ for $s(0)$, and substituting our function for $v(t)$, we get the following expression

    $$
    s(0)+ \displaystyle \int_{0}^{2} v(t)~dt=-5 + \displaystyle \int_{0}^{2} \left(18t - 6t^{2}\right)~dt
    $$

    Again, using our favorite antiderivative, we evaluate it between $2$ and $0$, and we get $20$. Our final answer is the starting position minus $5$ plus the displacement of $20$, which is equal to $15$.

    $$
    \begin{align*}-5 + \displaystyle \int_{0}^{2} \left(18t - 6t^{2}\right)~dt &= -5 + \Bigr[9t^{2} -2t^{3}\Bigr]_{0}^{2}\\ &= -5 + 20 \\ &= 15\end{align*}
    $$

    Putting it all together, we have

    $$
    \begin{align*}s(2)&=\underbrace{s(0)}_{\substack{ \text{starting} \\ \text{position}}} + \underbrace{s(2) - s(0)}_{ \text{displacement}}\\ &= s(0)+ \displaystyle \int_{0}^{2} v(t)~dt &\text{by the net change theorem}\\ &=-5 + \displaystyle \int_{0}^{2} \left(18t - 6t^{2}\right)~dt \\ &= -5 + \Bigr[9t^{2} -2t^{3}\Bigr]_{0}^{2}\\ &= -5 + 20\\ &= 15\end{align*}
    $$

    Therefore, the particle is $15$ m to the right of the home base at $t=2$ s. So this net change theorem gave us a way predict a future position of the particle just given the initial position and the velocity function.

## Lesson Part 5

### Examples

#### Example 4

Let's finish off with one last related idea. Let's consider this same example, again. Suppose that the velocity of a particle is given by $v(t) = 18t - 6t^{2}$ and that its initial position relative to a home base is negative $5$ metres, in other words, $s(0) = -5$.

Find an explicit formula for the position of the particle, $s(t)$, relative to the home base, at any time $t$.

??? success "Solution"

    So in part c of the previous example, we were asked to predict what the future position would be at $t = 2$. This question is asking for a formula to be able to predict any future position of the particle at any $t \geq 0$. We know that the velocity function of a particle is the derivative of the corresponding position function, $s(t)$.

    Flipping this around in terms of integral calculus, $s(t)$ must be an antiderivative of

    $$
    v(t) = 18t - 6t^{2}
    $$

    but which one?

    The indefinite integral of $v(t)$ is a family of functions, not a single function. In particular,

    $$
    \int v(t)~dt = \int \left(18t - 6t^{2}\right)~dt = 9t^{2} - 2t^{3} + c
    $$

    so $s(t)$ is of the form $9t^{2} - 2t^{3} +c$ for some constant, $c$.

    This tells us that our position function $s(t)$ must be one of the functions in this family. To find the appropriate function, we need to find the appropriate constant $c$, we use the given information about the starting position.

    Only one function in this family satisfies $s(0) = -5$.

    To see this, suppose $s(t) = 9t^{2} - 2t^{3} + c$ and suppose that it satisfies $s(0)= -5$, then we have

    $$
    \begin{align*}-5 &= s(0) \\ &= 9(0)^{2} - 2(0)^{3} + c \\ &= 0+c \\ &= c\end{align*}
    $$

    so $c$ must be $-5$.

    We conclude that $s(t) = 9t^{2} - 2t^{3} - 5$.

    This function will allow us to predict any future positions that we would like of our particle. In particular, if we substitute $t=2$ into this equation we get $s(2) = 15$, just like we found in part c.

    $$
    \begin{align*}s(2) &= 9(2)^{2} - 2(2)^{3} - 5 \\ &= 20 - 5 \\ &= 15\end{align*}
    $$

    Now you might see a general pattern arising here. Given a velocity function and a starting position, we can find the position function. In general, given any initial position, $s(0)$, the particular position function satisfying the initial condition is

    $$
    s(t)= 9t^{2} - 2t^{3} + s(0)
    $$

    This idea will be covered much more later in the unit when we introduce differential equations.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 4: Check Your Understanding A | Question 01 |

## Review

### Question 01

The velocity of a particle at time $t$ is given by the following graph.

![A line graph, described in detail below.](../../../assets/cemc/calculus-and-vectors/1d9989e9-AIC-Definite-Integral-as-Net-Change-CYUA-img-1.png)

**Image Description:** A line graphing showing time, $t$, on the $x$-axis and velocity, $v(t)$, on the $y$-axis. The line starts at the origin, $(0, 0)$ and passes through the coordinates $(2, 1)$, $(3, 0)$, $(4, 3)$, and $(5, 0)$.

<!-- -->

a.  Determine the displacement of the particle from $t=0$ to $t=5$.
b.  Determine the total distance traveled by the particle from $t=0$ to $t=5$.

??? success "Answer"

    <!-- -->

    a.  Displacement of the particle from $t=0$ to $t=5$ is $-1.5$.
    b.  Total distance traveled by the particle from $t=0$ to $t=5$ is $4.5$.

    **Feedback**

    ![A line graph and its area, described in detail below.](../../../assets/cemc/calculus-and-vectors/6e3fe3fa-AIC-Definite-Integral-as-Net-Change-CYUA-img-2.png)

    **Image Description:** A line graphing showing time, $t$, on the $x$-axis and velocity, $v(t)$, on the $y$-axis. The line starts at the origin, $(0, 0)$ and passes through the coordinates $(2, 1)$, $(3, 0)$, $(4, 3)$, and $(5, 0)$. The area bounded by this graph and the $x$-axis is subdivided into two parts: $A_1$ containing the area above the $x$-axis, bounded by the line graph passing through $(0,0),\,(2,1)$, and $(3,0)$; and $A_2$ containing the area below the $x$-axis, bounded by the line graph passing through $(3,0),\,(4,-3)$, and $(5,0)$.

    <!-- -->

    a.  First we note that the area above the $x$-axis from $t=0$ to $t=3$ is

        $$
        A_1=\dfrac{1}{2} \text { (1) (3) }=1.5
        $$

        and the area below the $x$-axis from $t=3$ to $t=5$ is

        $$
        A_2=\dfrac{1}{2}(3)(2)=3 .
        $$

        Therefore the displacement of the particle is given by

        $$
        s(5)-s(0)=\int_0^5 v(t) d t=A_1-A_2=1.5-3=-1.5
        $$

    b.  The total distance traveled is given by

        $$
        \begin{align*} \left|\int_0^3 v(t) d t\right|+\left|\int_3^5 v(t) d t\right| & =\left|A_1\right|+\left|-A_2\right| \\ & =A_1+A_2 \\ & =1.5+3 \\ & =4.5 \end{align*}
        $$

## Exercises

1.  The velocity function (measured in metres per second) for a particle moving along a straight line is given. Find the displacement and the distance travelled over the time interval $0 \leq t \leq 4$.

    <!-- -->

    a.  $v(t) = 3 - t$
    b.  $v(t) = 2t - 9$
    c.  $v(t) = t^2 - 4$

2.  A car drives on a highway for a total of five hours with velocity at time $t$ (measured in hours) given by the function $v(t)$ (measured in kilometres per hour). Given the three velocity curves shown below, find both the distance travelled by the car and the displacement of the car during each trip.

    <!-- -->

    a.  ![Piecewise linear passing, from left to right, through (0,0),(1,20),(2,20),(3,30),(4,30),(5,0)](../../../assets/cemc/calculus-and-vectors/10ca593f-exercise2a.png)
    b.  ![Graph of v(t) = 30t - 5t^2 from x=0 to x=5](../../../assets/cemc/calculus-and-vectors/2f4cb46f-exercise2b.png)
    c.  ![Graph of v(t) = 6 + 4t - 2t^2 from x=0 to x=5](../../../assets/cemc/calculus-and-vectors/ee18147f-exercise2c.png)

3.  If $w'(t)$ is the rate of growth of a child in kilograms per year, then what does the quantity $\displaystyle \int^{5}_{2} w'(t) ~ dt$ represent?

4.  If a trout population starts with $25$ fish and grows at a rate of $N'(t)$ fish per week, then what does the quantity $\displaystyle 25 + \int^{10}_{0} N'(t) ~ dt$ represent?

5.  Suppose that the velocity of a moving particle is given by $v(t) = 30e^{-t}$, in kilometres per hour, for $t \geq 0$. What is the total distance travelled by the particle over the first hour (from $t = 0$ to $t = 1$)?

6.  Let $P(t)$ denote the number of bacteria present in a population at time $t$. Suppose that the rate at which the population of bacteria grows is given by $P'(t) = 100e^{2t}$ bacteria per hour. Approximately how many bacteria does the population *gain* over the first $3$ hours (from $t = 0$ to $t = 3$)?

7.  Suppose that a particle moves back and forth along a line where the velocity of the particle at time $t$, in metres per second, is given by $v(t) = \cos(\pi t)$ for $0 \leq t \leq 3$.

    <!-- -->

    a.  Draw a sketch of the velocity function $v(t)$ over $[0, 3]$.
    b.  Find the displacement of the particle from $t = 0$ to $t = 3$.
    c.  Find the distance travelled by the particle from $t = 0$ to $t = 3$.
    d.  Find all times $t_1 \gt 0$ such that the displacement of the particle from $t = 0$ to $t = t_1$ is zero.
    e.  Find all times $t_2 \gt 0$ such that the displacement of the particle from $t = 0.5$ to $t = t_2$ is zero.

8.  A marble moves along a straight track with velocity at time $t$ given by $v(t) = 2t^3 - 11t^2 + 14t$, measured in metres per second.

    <!-- -->

    a.  Find the displacement of the marble during the time period from $t = 0$ to $t = 4$.
    b.  Find the distance travelled over the same time period.
    c.  Find the time when the marble is the farthest from its starting point.
    d.  Suppose that the position of the marble is measured relative to a fixed point on the track (a "home base"). Given that the marble is initially (at $t = 0$) four metres to the left of the home base, find the position of the marble relative to the home base after $3$ seconds.

9.  Parisa is in charge of the paper route for one street in her neighbourhood. She delivers her first paper at the east end of the street at 6:00 AM and delivers her last paper at 6:10 AM at the west end of the street. The velocity of her bike at time $t$, in minutes, is given by the function $v(t) = 6t(t - 5)(t - 8)$, measured in metres per minute.

    <!-- -->

    a.  Taking west to be the positive direction, during which times was Parisa travelling westward? During which times was she travelling eastward?
    b.  How far did Parisa travel during the last two minutes of her trip?
    c.  What was the total distance Parisa rode on her paper route?
    d.  How long is the street on her paper route?

10. Water flows in and out of a storage tank at a rate that varies with respect to time. The rate the water is flowing at time $t$, in hours, is given by the function $V'(t) = 120(t^2 - 4)$ in litres per hour. Given that there are $700$ litres of water in the tank at time $t = 0$, answer the following questions:

    <!-- -->

    a.  Is water gained or lost over the first $3$ hours? How much is gained or lost?
    b.  What is the total volume of water that flowed in *or* out of the tank over the first $3$ hours?
    c.  Explain why the tank is never dry during the first $3$ hours. What is the minimal volume of water during that time period?
    d.  Find the time $( 0 \leq t \leq 3 )$ at which there is the most water in the tank. What is this maximal water volume?
    e.  Find a formula for the function $V(t)$, the volume of water in the reservoir at time $t$.

??? success "Answers"

    1.  <!-- -->

        a.  Displacement: $4$ m\
            Distance: $5$ m
        b.  Displacement: $-20$ m\
            Distance: $20$ m
        c.  Displacement: $\dfrac{16}{3}$ m\
            Distance: $16$ m

    2.  <!-- -->

        a.  Displacement: $100$ km\
            Distance: $100$ km
        b.  Displacement: $\dfrac{500}{3} \approx 166.7$ km\
            Distance: $\dfrac{500}{3} \approx 166.7$ km
        c.  Displacement: $-\dfrac{10}{3} \approx 3.33$ km\
            Distance: $\dfrac{118}{3} \approx 39.3$ km

    3.  The weight gained by the child (in kilograms) between the ages of $2$ and $5$.

    4.  The total number of trout after $10$ weeks.

    5.  Distance: $30 - \dfrac{30}{e} \approx 19$ km

    6.  The population of bacteria gains approximately $20~121$ individuals over the first three hours.

    7.  <!-- -->

        a.  ![Graph of cos(pit) for t between 0 and 3](../../../assets/cemc/calculus-and-vectors/bc04ab9a-answer7a.png)
        b.  $0$
        c.  $\dfrac{6}{\pi} \approx 1.9$
        d.  $t_1 = 1, 2, 3$
        e.  $t_2 = \dfrac{5}{2}$

    8.  <!-- -->

        a.  $\dfrac{16}{3}$ metres
        b.  $\dfrac{553}{48} \approx 11.6$ metres
        c.  $t = 2$ seconds
        d.  $0.5$ metres to the right of home base

    9.  <!-- -->

        a.  Parisa is travelling westward (positive direction) from 6:00 AM to 6:05 AM and from 6:08 AM to 6:10 AM; she travels eastward from 6:05 AM to 6:08 AM
        b.  $\displaystyle \int^{10}_{8} v(t) ~ dt = 488$ m
        c.  $\displaystyle \int^{5}_{0} v(t) ~ dt - \int^{8}_{5} v(t) ~ dt + \int^{10}_{8} v(t) ~ dt = 1351$ m
        d.  $\displaystyle \int^{10}_{0} v(t) ~ dt = 1000$ m

    10. <!-- -->

        a.  The tank loses $360$ litres of water over the first three hours.
        b.  A total of $920$ litres of water flowed in or out over the first three hours.
        c.  The minimal amount of water in the tank over the first three hours is $60$ litres, so it cannot be dry during that period.
        d.  The maximal amount of water in the tank is $700$ litres, and occurs at $t = 0$.
        e.  $V(t) = 40t^3 - 480t + 700$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The area under the velocity curve from $t = 0$ to $t = 5$ can be calculated by dividing the region bounded by the curve $v(t)$ and the $t$-axis into triangles, trapezoids, and rectangles. The total area is $A = 100$ square units. Since $v(t) \geq 0$ over the entire interval,

            distance = displacement = $100$ km

        b.  The displacement is given by

            $$
            \begin{align*} \int^{5}_{0} v(t) ~ dt &= \int^{5}_{0} \left( 30t - 5t^2 \right) ~ dt \\ &= \left[ 15t^2 - \frac{5}{3} t^3 \right]^{5}_{0} \\ &= 15(5)^2 - \frac{5}{3}(5)^3 \\ &= \frac{500}{3} \end{align*}
            $$

            Since $v(t) \geq 0$ over the entire interval,

            distance = displacement = $\dfrac{500}{3} \approx 166.7$ km

        c.  The displacement is given by

            $$
            \begin{align*} \int^{5}_{0} \left( 6 + 4t - 2t^2 \right) ~ dt &= \int^{5}_{0} \left[ 6t + 2t^2 - \frac{2}{3}t^3 \right]^{5}_{0} ~ dt \\ &= 6(5) + 2(5)^2 - \frac{2}{3}(5)^3 \\ &= -\frac{10}{3} \end{align*}
            $$

            From the graph, $v(t) \gt 0$ over the interval $(0, 3)$ and $v(t) \lt 0$ over the interval $(3, 5]$. Therefore, the total distance travelled during the trip is

            $$
            \int^{3}_{0} \left( 6 + 4t - 2t^2 \right) ~ dt + \left\lvert \int^{5}_{3} \left( 6 + 4t - 2t^2 \right) \right\rvert
            $$

            Evaluating,

            $$
            \begin{align*} \int^{3}_{0} \left( 6 + 4t - 2t^2 \right) ~ dt &= \left[ 6t + 2t^2 - \frac{2}{3} t^3 \right]^{3}_{0} \\ &= 6(3) + 2(3)^2 - \frac{2}{3}(3)^3 \\ &= 18 \end{align*}
            $$

            and since the total displacement is $-\dfrac{10}{3}$, we must have $\displaystyle \int^{5}_{3} \left( 6 + 4t - 2t^2 \right) ~ dt = -\frac{10}{3} - 18 = -\frac{64}{3}$. Therefore, the distance travelled is $18 + \dfrac{64}{3} = \dfrac{118}{3} \approx 39.3$ km.

    3.  There is no solution provided for this question.

    4.  By the net change theorem, since $N'(t)$ is the rate of change of the population at time $t$ (in fish per week), the quantity

        $$
        \int^{10}_{0} N'(t) ~ dt
        $$

        represents the net change in the trout population over the first $10$ weeks. Therefore, the quantity

        $$
        \displaystyle 25 + \int^{10}_{0} N'(t) ~ dt
        $$

        is the total number of trout after $10$ weeks.

    5.  There is no solution provided for this question.

    6.  By the net change theorem, the net change in the bacteria population over the first $3$ hours is given by

        $$
        \begin{align*} \int^{3}_{0} P'(t) ~ dt &= \int^{3}_{0} 100e^{2t} ~ dt \\ &= 100 \left[ \frac{1}{2} e^{2t} \right]^{3}_{0} \\ &= 100 \left( \frac{1}{2} e^6 - \frac{1}{2} e^0 \right) \\ &= 50 \left( e^6 - 1 \right) \\ & \approx 20 121 \end{align*}
        $$

        Therefore, the population of bacteria gains approximately $20~121$ individuals over the first three hours.

    7.  There is no solution provided for this question.

    8.  First, sketch the velocity curve $v(t)$ over the interval $[0, 4]$ in order to find the intervals on which $v$ is positive or negative. Factoring $v(t)$,

        $$
        v(t) = t(t - 2)(2t - 7)
        $$

        so the $x$-intercepts are $t = 0, 2,$ and $\frac{7}{2}$.

        Testing values, we see that $v(t)$ is positive on the intervals $(0, 2)$ and $(3.5, 5]$, and negative on $(2, 3.5)$. A sketch is shown below,\
        ![Graph of v(t) with area between curve and x-axis highlighted to show positive or negative area](../../../assets/cemc/calculus-and-vectors/56d296dc-solution8.png)\
        Letting right represent the positive direction, and left the negative direction, the particle is moving to the right from $t = 0$ to $t = 2$, to the left from $t = 2$ to $t = 3.5$, and to the right again from $t = 3.5$ to $t = 4$.

        <!-- -->

        a.  By the net change theorem, the displacement of the particle from $t = 0$ to $t = 4$ is given by

            $$
            \begin{align*} s(4) - s(0) &= \int^{4}_{0} v(t) ~ dt \\ &= \int^{4}_{0} \left( 2t^3 - 11t^2 + 14t \right) ~ dt \\ &= \left[ \frac{1}{2} t^4 - \frac{11}{3} t^3 + 7t^2 \right]^{4}_{0} \\ &= \left( \frac{1}{2}(4)^4 - \frac{11}{3}(4)^3 + 7(4)^2 \right) - (0) \\ &= 128 - \frac{704}{3} + 112 \\ &= \frac{16}{3} \end{align*}
            $$

            Using the sketch and the net area interpretation of the definite integral,

            displacement = $A_1 - A_2 + A_3 = \dfrac{16}{3}$ m

        b.  To find the total distance traveled from $t = 0$ to $t = 4$, divide the given time period into intervals where $v(t) \gt 0$ and intervals where $v(t) \lt 0$, and then find the values of the areas $A_1$, $A_2$, and $A_3$ using the sketch.

            $$
            \begin{align*} A_1 &= \int^{2}_{0} v(t) ~ dt = \int^{2}_{0} \left( 2t^3 - 11t^2 + 14t \right) ~ dt = \left[ \frac{1}{2} t^4 - \frac{11}{3} t^3 + 7t^2 \right]^{2}_{0} = \frac{20}{3} \\ A_2 &= \int^{3.5}_{2} v(t) ~ dt = \int^{3.5}_{2} \left( 2t^3 - 11t^2 + 14t \right) ~ dt = \left[ \frac{1}{2} t^4 - \frac{11}{3} t^3 + 7t^2 \right]^{3.5}_{2} = -\frac{99}{32} \\ A_3 &= \int^{4}_{3.5} v(t) ~ dt = \int^{4}_{3.5} \left( 2t^3 - 11t^2 + 14t \right) ~ dt = \left[ \frac{1}{2} t^4 - \frac{11}{3} t^3 + 7t^2 \right]^{4}_{3.5} = \frac{169}{96} \end{align*}
            $$

            Therefore, the total distance traveled from $t = 0$ to $t = 4$ is

            $$
            D = A_1 + A_2 + A_3 = \frac{20}{3} + \frac{99}{32} + \frac{169}{96} = \frac{553}{48} \approx 11.6 ~ \text{m}
            $$

        c.  Since we are letting right be the positive direction and left be the negative direction, then the marble moves approximately $6.7$ metres to the right from $t = 0$ to $t = 2$; $3.1$ metres to the left from $t = 2$ to $t = 3.5$; and $1.8$ m the right from $t = 3.5$ to $t = 4$. The following diagram summarizes this information:\
            ![Line segments illustrating motion of particle](../../../assets/cemc/calculus-and-vectors/9fa77bfa-solution8c.png)\
            From the diagram it is clear that the marble is the farthest away from its initial position at $t = 2$ seconds.

        d.  Let $s(t)$ denote the position of the marble relative to the home base. Then $s(0) = -4$, and we wish to find $s(3)$. We will approach this using two different (but equivalent) methods.

            **Method 1:** Use the fact that $s(3) = \left[ s(3) - s(0) \right] + s(0) = \int^{3}_{0} v(t) ~ dt + s(0)$.

            $$
            \begin{align*} \int^{3}_{0} v(t) ~ dt &= \int^{3}_{0} \left( 2t^3 - 11t^2 + 14t \right) ~ dt \\ &= \left[ \frac{1}{2} t^4 - \frac{11}{3} t^3 + 7t^2 \right]^{3}_{0} \\ &= \left( \frac{1}{2} (3)^4 - \frac{11}{3} (3)^3 + 7(3)^2 \right) - (0) \\ &= 4.5 ~ \text{m} \end{align*}
            $$

            so $s(3) = 4.5 + s(0) = 4.5 + (-4) = 0.5$. So the marble is $0.5$ metres to the right of home base after $3$ seconds.

            **Method 2:** Since $s'(t) = v(t)$ must be an antiderivative of $v(t)$, we can attempt to find an explicit equation for $s(t)$.

            Since $v(t) = 2t^3 - 11t^2 + 14t$, integrating term by term,

            $$
            \int v(t) ~ dt = \frac{1}{2}t^4 - \frac{11}{3} t^3 + 7t^2 + c
            $$

            where $c$ is any constant. Since $s(t)$ is an antiderivative of $v(t)$, it must be a function in the above family. We are given that $s(0) = -4$, so the correct antiderivative is the member $s(t) = \frac{1}{2}t^4 - \frac{11}{3}t^3 + 7t^2 + c$ that satisfies $s(0) = -4$. Substituting the known values,

            $$
            -4 = s(0) = \frac{1}{2}(0)^4 - \frac{11}{3}(0)^3 + 7(0)^2 + c = 0 + c = c
            $$

            so $c = -4$.

            Therefore, the position of the marble relative to the home base at any time $t$ is given by

            $$
            s(t) = \frac{1}{2} t^4 - \frac{11}{3} t^3 + 7t^2 - 4
            $$

            and in particular

            $$
            s(3) = \frac{1}{2} (3)^4 - \frac{11}{3} (3)^3 + 7(3)^2 - 4 = 4.5 - 4 = 0.5 ~ \text{m}
            $$

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  By the net change theorem, the net change in the quantity of water is given by

            $$
            \int^{3}_{0} V'(t) ~ dt = 120 \int^{3}_{0} \left( t^2 - 4 \right) ~ dt = 120 \left[ \frac{t^3}{3} - 4t \right]^{3}_{0} = 120(9 - 12) = -360
            $$

            so there are $360$ litres of water *lost* over the first $3$ hours.

        b.  When $v(t) \gt 0$, water flows into the tank; when $v(t) \lt 0$, water flows out of it; when $V'(t) = 0$, the water volume does not change.

            From $t = 0$ to $t = 2$, $v(t) \leq 0$; from $t = 2$ to $t = 3$, $v(t) \geq 0$.

            Volume flowing in: $\displaystyle \int^{3}_{2} V'(t) ~ dt = 120 \left[ \frac{t^3}{3} - 4t \right]^{3}_{2} = 280$

            Volume flowing out: $\displaystyle \int^{2}_{0} V'(t) ~ dt = 120 \left[ \frac{t^3}{3} - 4t \right]^{2}_{0} = -640$

            So a total of $280 + 640 = 920$ litres of water flowed in or out over the first three hours.

        c.  The tank starts with $700$ litres at $t = 0$, then $640$ litres flows out (over $2$ hours), leaving $60$ litres at $t = 2$. No more water flows out over the last hour, so therefore, the minimal amount of water in the tank is $60$ litres. That is, the tank is never dry/empty.

        d.  We see that $V'(t) = 0$ only for $t = 2$, so the minimum and maximum values of $V(t)$ occur at either $t = 2$ or at the end points $t = 0$ and $t = 3$.

            Recall that, from part c), the absolute minimum occurs at $t = 2$: thus, the maximum must occur at one of the two endpoints. Evaluating, $V(0) = 700$ litres and $V(3) = V(0) + \big( V(3) - V(0) \big) = 700 + (-360) = 340$ litres, so the maximum is $700$ litres, occurring at $t = 0$.

        e.  The function $V(t)$ is an antiderivative of $V'(t)$, so $V(t) = 120 \left( \frac{t^3}{3} - 4t \right) + c$ for some constant $c$. Knowing that $V(0) = 700$, we see that we need

            $$
            700 = V(0) = 120 \left( \frac{(0)^3}{3} - 4(0) \right) + c = c
            $$

            and thus $c = 700$. Therefore, $V(t) = 120 \left( \dfrac{t^3}{3} - 4t \right) + 700 = 40t^3 - 480t + 700$.
