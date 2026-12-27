---
title: "Applications of the Derivative to Motion"
source: "https://courseware.cemc.uwaterloo.ca/11/21/assignments/160"
course: "Calculus and Vectors"
---

# Applications of the Derivative to Motion

## Lesson Part 1

### In This Module

<!-- -->

-   Students will explore how the first and second derivatives are connected to calculations involving motion.

To begin, let's look at some definitions of key terms we will use throughout this module.

### Definitions

Position $s(t)$ is the location of an object at a value of time $t$.

Velocity $v(t)$ is the rate of change of position over time, so

$$
v(t) = s'(t)
$$

Acceleration $a(t)$ is the rate of change of velocity over time, so

$$
a(t) = v'(t)
$$

Also, we know that velocity is the rate of change of position. So acceleration is the rate of change of velocity, which is the rate of change of position, meaning that

$$
a(t) = v'(t)= s''(t)
$$

So looking at acceleration, the first derivative of velocity is equal to acceleration, and the second derivative of position is equal to acceleration. Now that we have these three very useful definitions of key terms for motion, let's put them to use in the following example.

### Application Example

#### Example 1—Part A

The height of a soccer ball above the ground at time $t$ after it is kicked into the air, is given by the formula

$$
h(t) = -4.9t^2 + 3.5t + 1
$$

where $h$ is the height in metres, $t$ is the time in seconds, and $t\geq0$.

Since before the ball is kicked the ball is sitting stationary on the ground, we must put a restriction on the value of $t$. Here we must say that $t$ is greater than or equal to zero, meaning that our function is only relevant at the point when the ball is kicked and thereafter.

Determine an equation that will calculate the instantaneous rate of change of the height of the ball with respect to time $t$.

??? success "Solution"

    In this example, the function $h(t)$ is used as the position function since the position of the ball is referring to the ball's height above the ground.

    We are asked to find the instantaneous rate of change of the height of the ball.

    When finding the instantaneous rate of change of the height of the ball, we take the position function, $h(t)= -4.9t^2 + 3.5t + 1$, and we differentiate. Applying the power rule and the sum rule to this function, we get

    $$
    h'(t) = -9.8t + 3.5
    $$

    Since we already defined velocity as being the instantaneous rate of change of position, this formula also represents the vertical velocity of the ball as it moves through the air.

#### Example 1—Part B

The height of a soccer ball above the ground at time $t$ after it is kicked into the air, is given by the formula

$$
h(t) = -4.9t^2 + 3.5t + 1
$$

where $h$ is the height in metres, $t$ is the time in seconds, and $t\geq0$.

Determine the vertical velocity of the ball $0.5$ seconds after it is kicked. At what other time will the ball have the same magnitude of vertical velocity (i.e., speed)?

??? success "Solution"

    Let's begin by answering the first part of this question. The function representing the vertical velocity of the ball at time $t$ is $h'(t) = -9.8t + 3.5$ m/s.

    Since we're looking for the vertical velocity of the ball half a second after it is kicked, we are going to substitute $t = 0.5$ into the derivative formula, $h'(t)$.

    Substituting $t = 0.5$ gives

    $$
    \begin{align*} h'(0.5) &= -9.8(0.5) + 3.5\\ & =-1.4 \text{ m/s}\end{align*}
    $$

    After substituting this value in, we see that the vertical velocity of the ball is $-1.4$ metres per second.

    The negative sign indicates that the height of the ball is decreasing, so the ball is falling.

    Therefore, the ball's vertical velocity $0.5$ s after it is kicked is $1.4$ m/s downwards.

    Now let's address the second part of this question, which was, at what other time will the ball have the same magnitude of velocity—in other words, speed. There is a bit of a clue in this question.

    ![A graph of the parabola h of t, which is concave down.](../../../assets/cemc/calculus-and-vectors/9964f4e0-ex1b_1.png)

    In this case, we are asked for the same magnitude of vertical velocity, so the ball could be travelling in a different direction. So rather than the ball falling downwards, there may be a time when the ball is rising and has the same speed.

    Thinking about the original height function, the degree of this height function is $2$, meaning that the height function is quadratic. That is, the function for the height of the ball is quadratic in time $t$, which means that there will be two different time points with the same height value (unless this time coincides with the vertex of the parabola).

    Let's begin by graphing the point on the parabola where $t=0.5$. In this case, I have labelled this point as point $B$.

    ![The same parabola h of t with point B plotted at (0.5, 1.525). It is on the right side of the parabola.](../../../assets/cemc/calculus-and-vectors/f900dbd1-ex1b_2.png)

    Drawing a horizontal line through this point, we see that the horizontal line also intersects the parabola at another point labelled point $A$.

    ![A horizontal line is drawn through point B.](../../../assets/cemc/calculus-and-vectors/a01e5155-ex1b_3.png)

    So both point $A$ and point $B$ have the same height value at different values of $t$.

    If we visualize these two points on the curve, the tangent lines to the points will be equal in steepness but opposite in direction (i.e., their slopes will be of opposite sign).

    ![Where the horizontal line touches the left side of the parabola is labelled as point A.](../../../assets/cemc/calculus-and-vectors/853debbd-ex1b_4.png)

    The tangent drawn to point $A$ has a positive slope whereas the tangent drawn to point $B$ has a negative slope. A positive slope tells us that the ball is rising, whereas a negative slope tells us the ball is falling.

    ![A tangent line is drawn for both point A and point B.](../../../assets/cemc/calculus-and-vectors/73fe4d29-ex1b_5.png)

    Since these lines are equal in steepness, the speed of the ball at each of these points is the same, although the velocity of the ball is not the same since in these two cases, the direction of travel of the ball is opposite.

    Intuitively, at these two points, the ball will have the same magnitude of vertical velocity (i.e., speed) while rising as it does when falling. $h'(0.5)=-1.4$ m/s. The negative sign implies that the ball is falling when $t=0.5$ s.

    So, to find the point where the ball has the same vertical speed while rising, substitute $h'(t) = +1.4$ m/s to solve for $t$.

    In other words, let's solve for when the vertical velocity is $0.4$ m/s upwards rather than downwards. Solving for $t$ after we substitute $1.4$ into the function $h'(t)$, we have

    $$
    \begin{align*} h'(t) &= -9.8t + 3.5 \\ 1.4 &= -9.8t + 3.5 \\ t &\approx 0.21 \text{ s} \end{align*}
    $$

    Therefore, when $t$ is approximately equal to $0.21$ s, the soccer ball would also have a vertical speed of $1.4$ m/s, but its vertical velocity would be positive (i.e., rising) rather than negative (i.e., falling).

#### Example 1—Part C

The height of a soccer ball above the ground at time $t$ after it is kicked into the air, is given by the formula

$$
h(t) = -4.9t^2 + 3.5t + 1
$$

where $h$ is the height in metres, $t$ is the time in seconds, and $t\geq0$.

At what point will the ball reach its maximum height? What is the maximum height reached by the ball?

??? success "Solution"

    Again, let's look at the graph of the height of the ball above the ground.

    ![A graph of the parabola h of t and its maximum point located at the vertex of the parabola where the tangent is horizontal.](../../../assets/cemc/calculus-and-vectors/f14653f1-ex1c.png)

    The ball reaches its maximum height when it transitions from rising to falling.

    At this point, the vertical height of the ball momentarily does not change. It's like the ball is suspended in mid air. Well if the vertical height of the ball is not changing, we know that the instantaneous rate of change of the height of the ball is equal to zero.

    So, the ball reaches its maximum height when the change in the vertical height is $0$. In other words, $h'(t) = 0$.

    Substituting $h'(t)=0$ and solving for its corresponding value of $t$, we get that

    $$
    \begin{align*}h'(t) &= -9.8t + 3.5 \\ 0 &= -9.8t + 3.5 \\ 9.8t & = 3.5 \\ t & = \dfrac{3.5}{9.8} \approx 0.357 \text{ s}\end{align*}
    $$

    Now that we know when the maximum height of the ball will occur, we can take this time value and substitute it into our function for height to determine the maximum height of the ball.

    Therefore, the maximum height reached by the ball is approximately,

    $$
    \begin{align*}h(t) & = -4.9t^2 + 3.5t + 1 \\ h(0.357) &= -4.9(0.357)^2 + 3.5(0.357) + 1 \\ h_{\text{ max}} & = 1.625 \text{ m}\end{align*}
    $$

    We can confirm this value by using the graph. Notice that at points where the graph is at a maximum (or minimum) the tangent line is horizontal and the derivative is equal to $0$. This will be a concept that we use quite often when we explore other applications of the derivative.

#### Example 1—Part D

The height of a soccer ball above the ground at time $t$ after it is kicked into the air, is given by the formula

$$
h(t) = -4.9t^2 + 3.5t + 1
$$

where $h$ is the height in metres, $t$ is the time in seconds, and $t\geq0$.

What is the instantaneous vertical velocity of the ball as it hits the ground?

??? success "Solution"

    The ball hits the ground when its height is $0$. In other words, $h(t) = 0$. So we now know a value that we can use to find an answer to this problem. Let's substitute $h(t)=0$ into our function for height.

    $$
    0 = -4.9t^2 + 3.5t + 1
    $$

    Solving for $t$ by using the quadratic formula, we have

    $$
    \begin{align*}t &= \dfrac{-3.5 \pm \sqrt{3.5^2 - 4(-4.9)(1)}}{2(-4.9)} \\ t & = \dfrac{-3.5 \pm \sqrt{31.85}}{-9.8} \\ t & \approx -0.219 \text{ s or } 0.933 \text{ s}\end{align*}
    $$

    We arrive at two values of $t$: $t\approx - 0.219$ s or $t\approx 0.933$ s.

    Since we originally defined $t \geq 0$, the ball hits the ground when $t \approx 0.933$ s.

    Now that we have this value of $t$, substitute $t = 0.933$ s into $h'(t)$ to find the vertical velocity of the ball when it hits the ground:

    $$
    h'(0.933) = -9.8(0.933) + 3.5 = -5.64 \text{ m/s}
    $$

    Therefore, the instantaneous vertical velocity of the ball upon impact with the ground is $-5.64$ m/s.

    We can see this velocity on the graph by examining the slope of the tangent to the second zero of the parabola.

    ![A graph of the parabola h of t and the tangent line at the point the ball hits the ground t equals 0.933.](../../../assets/cemc/calculus-and-vectors/c2eb2450-ex1d.png)

    This vertical velocity is shown geometrically by the slope of the tangent line in the diagram.

#### Check Your Understanding A

##### Question

A ball is thrown upwards and its height, in metres, above the ground after $t$ seconds is modelled by the function

$h(t)=4.8 t(5-t), t \geq 0$.

<!-- -->

a.  At what time $t \gt 0$ does the ball hit the ground?
b.  What is the vertical velocity of the ball at the instant it hits the ground?

??? success "Answer"

    <!-- -->

    a.  Time $=5$ seconds
    b.  Velocity $=-24$ metres per second

    **Feedback**

    <!-- -->

    a.  The ball will hit the ground when the height function $h(t)=4.8 t(5-t)$ equals zero. To find the time the ball hits the ground, we find the value of $t \gt 0$ satisfying $4.8 t(5-t)=0$. The solution is $t=5$ seconds.

    b.  The ball's height is given by the function $h(t)=4.8 t(5-t)$.\
        Therefore the ball's vertical velocity is given by $v(t)=h^{\prime}(t)=24.0-9.6 t$. To determine the velocity of the ball at the instant it hits the ground, we substitute $t=5$ into the velocity function:

        $\begin{aligned} v(5) &=24.0-9.6\{5\} \\ &=-24 \end{aligned}$

        Therefore, the ball's velocity at the instant it hits the ground is $-24$ metres per second.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson: Check Your Understanding A | Question 03 |

## Review

### Question 01

A child runs up and down a straight hallway. The child's position, $s(t)$, after $t$ seconds is modeled by the function

$s(t)=t^5-10 t^2+4 t$

<!-- -->

a.  Find the velocity and the acceleration of the child as a function of time.

b.  Which of the following statements is correct?

    <!-- -->

    -   The child is moving in the positive direction after 2 seconds.
    -   The child is moving in the negative direction after 2 seconds.
    -   The child is at rest after 2 seconds.

??? success "Answer"

    <!-- -->

    a.  $v(t)=5 t^4-20 t+4$ and $a(t)=20 t^3-20$
    b.  The child is moving in the positive direction after 2 seconds.

    **Feedback**

    Since the velocity of the child is positive at $t=2$, the child is moving in the positive direction after 2 seconds.

    <!-- -->

    a.  The child's position is given by the function $s(t)=t^5-10 t^2+4 t$.\
        Therefore the child's velocity is given by

        $v(t)=s^{\prime}(t)=5 t^4-20 t+4$,

        and the child's acceleration is given by

        $a(t)=v^{\prime}(t)=s^{\prime \prime}(t)=20 t^3-20$.

    b.  To determine how the child is moving after 2 seconds, we substitute $t=2$ into the velocity function:

        $v(2)=5\{2\}^4-20\{2\}+4=44$.

    **What does the sign of the velocity tell us about *how* an object is moving?**

    <!-- -->

    -   If the velocity is positive, then the object is moving in the positive direction. The positive direction will usually be "upwards", "forwards" or "to the right", but will depend on the context in the question.
    -   If the velocity is negative, then the object is moving in the negative direction. The negative direction will usually be "downwards", "backwards" or "to the left", but will depend on the context in the question.

### Question 02

The given position function describes the motion of a bird flying back and forth in a straight line looking for food:

$s(t)=t^3-9 t-\dfrac{2}{t+2}$.

<!-- -->

a.  Find the velocity of the bird at $t=2$.

b.  Find the acceleration of the bird at $t=2$.

c.  Which of the following statements is correct?

    <!-- -->

    -   The bird is speeding up at $t=2$.
    -   The bird is slowing down at $t=2$.
    -   The speed of the bird is constant at $t=2$.

??? success "Answer"

    <!-- -->

    a.  $v(2)=\dfrac{25}{8}$
    b.  $a(2)=\dfrac{191}{16}$
    c.  The bird is speeding up at $t=2$.

    **Feedback**

    The bird's position is given by the function $s(t)=t^3-9 t-\frac{2}{t+2}$.

    Therefore the bird's velocity is given by

    $v(t)=3 t^2-9+\dfrac{2}{(t+2)^2}$,

    and the bird's acceleration is given by

    $a(t)=6 t-\dfrac{4}{(t+2)^3}$.

    <!-- -->

    a.  To determine the velocity of the bird at $t=2$, we substitute $t=2$ into the velocity function:

        $v(2)=3\{2\}^2-9+\dfrac{2}{(\{2\}+2)^2}=\dfrac{25}{8}$.

    b.  To determine the acceleration of the bird at $t=2$, we substitute $t=2$ into the acceleration function:

        $a(2)=6\{2\}-\dfrac{4}{(\{2\}+2)^3}=\dfrac{191}{16}$.

    c.  Since the velocity and acceleration of the bird are in the same direction (that is, they have the same sign) at $t=2$, the bird is speeding up at $t=2$.

    **What does the sign of the acceleration tell us about *how* an object is moving?**

    It is tempting to believe that a positive acceleration means that the object is speeding up, and a negative acceleration means that the object is slowing down. Unfortunately, this may not be the case.

    To determine whether an object is speeding up or slowing down, we need to *compare* the signs of the velocity and the acceleration as follows:

    <!-- -->

    -   If the velocity and the acceleration are in the same direction (that is, they have the same sign - either both positive or negative) then the object is speeding up.
    -   If the velocity and the acceleration are in oppositive directions (that is, they have opposite sign - one positive and one negative) then the object is slowing down.

    Can you convince yourself of these facts by considering some examples?

### Question 03

A ball is thrown upwards and its height, in metres, above the ground after $t$ seconds is modelled by the function

$h(t)=4.8 t(5-t), t \geq 0$.

<!-- -->

a.  At what time $t \gt 0$ does the ball hit the ground?
b.  What is the vertical velocity of the ball at the instant it hits the ground?

??? success "Answer"

    <!-- -->

    a.  Time $=5$ seconds
    b.  Velocity $=-24$ metres per second

    **Feedback**

    <!-- -->

    a.  The ball will hit the ground when the height function $h(t)=4.8 t(5-t)$ equals zero. To find the time the ball hits the ground, we find the value of $t \gt 0$ satisfying $4.8 t(5-t)=0$. The solution is $t=5$ seconds.

    b.  The ball's height is given by the function $h(t)=4.8 t(5-t)$.\
        Therefore the ball's vertical velocity is given by $v(t)=h^{\prime}(t)=24.0-9.6 t$. To determine the velocity of the ball at the instant it hits the ground, we substitute $t=5$ into the velocity function:

        $\begin{aligned} v(5) &=24.0-9.6\{5\} \\ &=-24 \end{aligned}$

        Therefore, the ball's velocity at the instant it hits the ground is $-24$ metres per second.

## Exercises

1.  A freight train leaves a train station and travels due north on a straight track. After $t$ hours, the train is $s(t) = 18t^2 - 2t^3$ kilometres north of the train station (for $0 \leq t \leq 9$).

    <!-- -->

    a.  Find an expression for the velocity of the train at any time $0 \leq t \leq 9$.
    b.  Find the velocity of the train after $3$ hours, and after $7$ hours.
    c.  Find the acceleration of the train after $1$ hour.

2.  The position of a moving object at time $t$ is given by $s(t) = 2t^3 + 3t^2 - 12t, \ 0 \leq t \leq 10$.

    <!-- -->

    a.  Find the time interval(s) over which the object's velocity is positive.
    b.  Find the time interval(s) over which the object's acceleration is positive.

3.  Each of the graphs in the figure below shows the position of a p article moving along the $x$-axis as a function of time, $0 \leq t \leq 5$. During this time interval, which particle has

    <!-- -->

    a.  a constant velocity
    b.  the greatest initial velocity
    c.  the greatest average velocity
    d.  zero average velocity
    e.  zero acceleration
    f.  a negative acceleration for $0 \leq t \leq 5$

<!-- -->

i.  ![Graph of s(t)=0.5t-0.5, t between 0 and 5](../../../assets/cemc/calculus-and-vectors/d4ccd2c0-exercise3i.png)
ii. ![Graph of s(t)=(1/3)sqrt(t), t between 0 and 5](../../../assets/cemc/calculus-and-vectors/ba6b7a13-exercise3ii.png)
iii. ![Graph of cubic with positive leading coefficient and zeros at t=0,2.5,5, t between 0 and 5](../../../assets/cemc/calculus-and-vectors/bc0e10eb-exercise3iii.png)
iv. ![Graph of exponential function passing with x-intercept at x=3.5, y-intercept -1](../../../assets/cemc/calculus-and-vectors/72aff8cd-exercise3iv.png)

<!-- -->

4.  A particle is moving along a straight line and its position, in metres, ahead of a fixed point on the line after $t$ seconds, is given by the equation $s = 18t - 12t^2 + 2t^3$.

    <!-- -->

    a.  Find the velocity and the acceleration of the particle after $3$ seconds.
    b.  Find the position(s) of the particle when its velocity is zero.

5.  A sailboat that is coasting with its sails down has velocity $v(t) = \dfrac{100}{2t + 1}$ metres per second, at time $t$.

    <!-- -->

    a.  Give a formula for the acceleration of the sailboat as a function of time.
    b.  When is the sailboat decelerating at $0.5~\text{m/s}^2$?

6.  A softball is thrown upwards. Its height, in metres, above the ground, $t$ seconds after being released, is given by $h(t) = 15t - 5t^2, t \geq 0$.

    <!-- -->

    a.  Find a formula for the vertical acceleration of the softball at time $t$.
    b.  What is the initial vertical velocity of the softball?
    c.  What is the vertical velocity of the softball at the instant it hits the ground?

7.  A car is $80t + \dfrac{1}{10}t^5$ kilometres past a service station at time $t$ hours. Where is the car, relative to the service station, and how fast is it traveling, when its acceleration is $16~\text{km/h}^2$?

8.  The position function of a marble moving along a track is $s(t) = (3 - 2t^2)t^{3/2}$, at time $t$, in seconds.

    <!-- -->

    a.  Find the marble's velocity and acceleration at time $t$.
    b.  When does the marble return to its starting position, $s(0)$?
    c.  When is the marble at rest?

9.  A pumpkin is dropped from a dormitory window $15$ metres above the ground. If there were no air resistance, it would fall $s = 4.9t^2$ metres in $t$ seconds. What is the downward velocity and downward acceleration of the pumpkin, to one decimal place, when it is $5.2$ metres from the ground?

10. Most people expect elevator rides to be smooth, including when they start and stop. This will be the case if the acceleration function is continuous.

    <!-- -->

    a.  Show that the acceleration is continuous for all $t \geq 0$ for the position function $s(t) = \begin{cases} 0 & \text{if } t = 0 \\ \dfrac{t^3}{t^2 + 1} & \text{if } t \gt 0 \end{cases}$.
    b.  What happens to the velocity and acceleration for large values of $t$?

??? success "Answers"

    1.  <!-- -->

        a.  $v(t) = s'(t) = 36t - 6t^2$
        b.  $v(3) = 54~\text{km/h}, \ v(7) = -42~\text{km/h}$
        c.  $a(1) = 24~\text{km/h}^2$

    2.  <!-- -->

        a.  $1 \lt t \leq 10$
        b.  $0 \leq t \leq 10$

    3.  <!-- -->

        a.  i
        b.  iii
        c.  iv
        d.  iii
        e.  i
        f.  ii

    4.  <!-- -->

        a.  $v(3) = 0~\text{m/s}, a(3) = 12~\text{m/s}^2$
        b.  $8~\text{m}, 0~\text{m}$

    5.  <!-- -->

        a.  $a(t) = v'(t) = \dfrac{-200}{(2t + 1)^2}~\text{m/s}^2$
        b.  At $t = 9.5~\text{s}$ it is decelerating at $0.5~\text{m/s}^2$

    6.  <!-- -->

        a.  $-10~\text{m/s}^2$
        b.  $15~\text{m/s}$
        c.  $-15~\text{m/s}$

    7.  $163.2~\text{km}$ past the service station; traveling away from it at $88~\text{km/h}$

    8.  <!-- -->

        a.  $v(t) = \dfrac{9}{2}\sqrt{t} - 7t^{5/2}, a(t) = \dfrac{9}{4\sqrt{t}} - \dfrac{35}{2}t^{3/2}$
        b.  $t = \dfrac{\sqrt{6}}{2}$
        c.  $t = 0, \dfrac{3\sqrt{14}}{14}$

    9.  $v(t) = 13.9~\text{m/s}$ and $a(t) = 9.8~\text{m/s}^2$ when it is $5.2~\text{m}$ from the ground.

    10. <!-- -->

        a.  Proof; see solutions
        b.  $v(t) \to 1, a(t) \to 0$ as $t \to \infty$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Factoring $v(t)$ gives $v(t) = 6(t + 2)(t - 1)$. Setting $v(t) = 6(t + 2)(t - 1) \gt 0$, we need to solve $(t + 2)(t - 1) \gt 0$, or equivalently, when $(t + 2), (t - 1) \lt 0$ or when $(t + 2), (t - 1) \gt 0$.

            In the first case, $t + 2 \lt 0$ when $t \lt -2$ and $t - 1 \lt 0$ when $t \lt 1$. Combining these conditions, we have $t \lt -2$.

            In the second case, $t + 2 \gt 0$ when $t \gt -2$ and $t - 1 \gt 0$ when $t \gt 1$. Combining these conditions, we have $t \gt 1$.

            Since $0 \leq t \leq 10$, reject the first case. The second case has $t \gt 1$, so combining this with the restrictions, $v(t) \gt 0$ for $1 \lt t \leq 10$.

        b.  Taking the derivative of $v(t)$, $a(t) = 12t + 6$. $a(t) \gt 0$ when $12t + 6 \gt 0$; solving for $t$ gives $t \gt -\dfrac{1}{2}$. Therefore, combining this with the restrictions, $a(t) \gt 0$ for $0 \leq t \leq 10$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The velocity function is given by $v(t) = s'(t) = 18 - 24t + 6t^2$. Then the particle's velocity after $3$ seconds is given by $v(3) = 18 - 24(3) + 6(3)^2 = 0~\text{m/s}$. Similarly, the acceleration function is given by $a(t) = v'(t) = -24 + 12t$. Then the particle's acceleration is given by $a(3) = 12~\text{m/s}^2$.

        b.  To find the times when the velocity is zero, we set $0 = v(t)$ and solve:

            $$
            \begin{align*} 0 &= v(t) \\ &= 18 - 24 + 6t^2 \\ &= 6(t^2 - 4t + 3) \\ &= 6(t - 1)(t - 3) \\ t &= 1, 3 \end{align*}
            $$

            Substituting these values into $s(t)$, the particle has velocity $0$ when it is at $s(1) = 18(1) - 12(1)^2 + 2(1)^3 = 8~\text{m}$ and $s(3) = 18(3) - 12(3)^2 + 2(3)^3 = 0~\text{m}$ from its starting position.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  $h(t) = 15t - 5t^2$, so $h'(t) = 15 - 10t$ and $h''(t) = -10$, which is a constant. Therefore, the vertical acceleration of the ball at *any* time $t$ is $-10~\text{m/s}^2$.
        b.  Since $h'(t) = 15 - 10t$, the inital vertical velocity of the ball at time $t = 0$ is given by $v(0) = 15 - 0 = 15~\text{m/s}$.
        c.  The ball hits the ground when $h(t) = 15t - 5t^2 = 5t(3 - t) = 0$, or when $t = 0, 3$. Since it starts on the ground at $t = 0$, the ball will hit the ground at $t = 3$ seconds. The vertical velocity of the ball at $t = 3$ seconds is thus $v(3) = h'(3) = 15 - 10(3) = -15~\text{m/s}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Since $s(t) = (3 - 2t^2)t^{\frac{3}{2}} = 3t^{\frac{3}{2}} - 2t^{\frac{7}{2}}$, we have $v(t) = s'(t) = \dfrac{9}{2}\sqrt{t} - 7t^{\frac{5}{2}}$, and $a(t) = v'(t) = \dfrac{9}{2} \left( \dfrac{1}{2}t^{-\frac{1}{2}} \right) - 7\left( \dfrac{5}{2} t^{\frac{3}{2}} \right) = \dfrac{9}{4\sqrt{t}} - \dfrac{35}{2}t^{\frac{3}{2}}$.
        b.  The marble is at its starting position when $s(t) = 0$. Setting $s(t) = (3 - 2t^2)t^{\frac{3}{2}} = 0$, this occurs when $t = \pm \sqrt{\dfrac{3}{2}} = \dfrac{\sqrt{6}}{2}$ or $t = 0$. Since we are looking for when it returns to $s(0)$, we need $t \gt 0$, and thus the marble returns to its starting position at $t = \dfrac{\sqrt{6}}{2}$ seconds.
        c.  The marble is at rest when $v(t) = 0$. Setting $v(t) = \dfrac{9}{2}\sqrt{t} - 7 t^{\frac{5}{2}} = \sqrt{t} \left( \dfrac{9}{2} - 7t^2 \right) = 0$, we see that this occurs when $t = 0$ or $t = \pm \dfrac{3}{\sqrt{14}} = \pm \dfrac{3\sqrt{14}}{14}$. Since we need $t = 0$, the marble is at rest when $t = 0$ seconds and again when $t = \dfrac{3\sqrt{14}}{14}$ seconds.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Since $s(t) = \begin{cases} 0 & \text{if } t = 0 \\ \dfrac{t^2}{t^2 + 1} &\text{if } t \gt 0 \end{cases}$, we have $v(t) = 0$ for $t = 0$ and

            $$
            \begin{align*} v(t) &= \frac{d}{dt} \left( \frac{t^3}{t^2 + 1} \right) \\ &= \dfrac{(t^3 + 1)(3t^2) - t^3(2t)}{(t^2 + 1)^2} \\ &= \dfrac{3t^4 + 3t^2 - 2t^4}{(t^2 + 1)^2} \\ &= \dfrac{t^4 + 3t^2}{(t^2 + 1)^2} \end{align*}
            $$

            for $t \gt 0$. Then, $a(t) = 0$ for $t = 0$ and

            $$
            \begin{align*} a(t) &= \dfrac{d}{dt} \left( \dfrac{t^4 + 3t^2}{(t^2 + 1)^2} \right) \\ &= \dfrac{(t^2 + 1)^2(4t^3 + 6t) - 2(t^2 + 1)(2t)(t^4 + 3t^2)}{(t^2 + 1)^4} \\ &= \dfrac{(t^2 + 1)\left[ (t^2 + 1)(4t^3 + 6t) - 2(2t)(t^4 + 3t^2) \right]}{(t^2 + 1)^4} \\ &= \dfrac{(4t^5 + 10t^3 + 6t) - (4t^5 + 12t^3)}{(t^2 + 1)^3} \\ &= \dfrac{-2t^3 + 6t}{(t^2 + 1)^3} \end{align*}
            $$

            Therefore, $a(t) = \begin{cases} 0 & \text{if } t = 0 \\ \dfrac{-2t^3 + 6t}{(t^2 + 1)^3} & \text{if } t \gt 0 \end{cases}$. Since the denominator $(t^2 + 1)^3 \neq 0$ for all $t$, $a(t)$ is continuous for all $t \neq 0$. $a(t)$ is continuous at $t = 0$ if

            $$
            \lim_{t \to 0} ~ \dfrac{-2t^3 + 6t}{(t^2 + 1)^3} = a(0) = 0
            $$

            Evaluating the limit,

            $$
            \begin{align*} \lim_{t \to 0} ~ \dfrac{-2t^3 + 6t}{(t^2 + 1)^3} &= \frac{0}{1} \\ &= 0 \\&= a(0) \end{align*}
            $$

            so $a(t)$ is continuous.

        b.  Considering the limits of $v(t)$ and $a(t)$ as $t \to \infty$,

            $$
            \begin{align*} \lim_{t \to \infty} v(t) &= \lim_{t \to \infty} \dfrac{t^4 + 3t^2}{(t^2 + 1)^2} \\ &= \lim_{t \to \infty} \dfrac{t^4 + 3t^2}{t^4 + 2t^2 + 1} \\ &= \lim_{t \to \infty} \dfrac{1 + \tfrac{3}{t^2}}{1 + \tfrac{2}{t^2} + \tfrac{1}{t^4}} \\ &= 1 \end{align*}
            $$

            $$
            \begin{align*} \lim_{t \to \infty} a(t) &= \lim_{t \to \infty} \dfrac{-2t^3 + 6t}{(t^2 + 1)^3} \\ &= \lim_{t \to \infty} \dfrac{-2t^3 + 6t}{t^6 + 3t^4 + 3t^2 + 1} \\ &= \lim_{t \to \infty} \dfrac{-\tfrac{2}{t^3} + \tfrac{6}{t^5}}{1 + \tfrac{3}{t^2} + \tfrac{3}{t^4} + \tfrac{1}{t^6}} \\ &= 0 \end{align*}
            $$

            Therefore, as $t$ becomes large, the velocity $v(t)$ goes to $1$ and the acceleration $a(t)$ goes to $0$; the elevator changes speed until it reaches a constant velocity of $1$.
