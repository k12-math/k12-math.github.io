---
title: "Applications with the Sine and Cosine Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/36/assignments/288"
course: "Advanced Functions and Pre-Calculus"
---

# Applications with the Sine and Cosine Functions

## Lesson Part 1

### Introduction

In this module we are going to take a look at applications which can be modelled using sinusoidal functions. Through earlier studies in mathematics, a variety of functions have been used to model specific applications.

For example, the relationship between a worker's pay and the number of hours worked could be modelled with a simple linear function.

![Amount earned vs. hours worked. A line approximately passing through the points (5,50), (12, 120), and (21, 210)](../../../assets/cemc/advanced-functions-and-pre-calculus/de162bb5-linear.png)

When a ball is thrown into the air, its height above the ground over time can be modelled using a quadratic function.

![A parabolic curve with starting at time 0 and height 10 m, going up to about 50 m at 4 seconds and ending at 9 seconds and 0 meters](../../../assets/cemc/advanced-functions-and-pre-calculus/e0ea6ab7-parabola.png)

Growth and decay situations can be modelled with exponential functions.

In this module, sine and cosine functions will be used to model various physical situations that are periodic.

### Examples

#### Example 1

The pendulum of an antique clock makes $30$ complete swings in one minute. A complete swing moves the pendulum from the extreme right point, $R$, to the extreme left point, $L$, and back to $R$ again. The horizontal distance between the two extreme points $R$ and $L$ is $36$ cm.

![The midpoint between R and L, when the pendulum is at it's lowest, is labelled M.](../../../assets/cemc/advanced-functions-and-pre-calculus/e0c52e70-simplependulum.gif)

#### Example 1 — Part A

**a.** Determine the period and amplitude of this motion.

??? success "Solution"

    Since there are $30$ complete swings in $60$ seconds (or $1$ minute), $1$ period is $60 \div 30 = 2$ seconds.

    The horizontal distance between the two extreme points is $36$ cm. That is, the maximum minus the minimum is $36$.

    The amplitude is half of this value, so the amplitude is $18$.

#### Example 1 — Part B

**b.**Draw a sketch to model the pendulum swing for the first $6$ seconds. Assume the pendulum starts at $R$.

??? success "Solution"

    Let $d$ represent the horizontal distance from $\color{Mulberry}M$, with positive distance to the right and negative distance to the left. When the pendulum is at $\color{NavyBlue}R$, $d=18$. When the pendulum is at $\color{BrickRed}L$, $d=-18$.

    ![Distance d is represented on the y axis with range from negative 18 to 18. Time t is represented on teh x axis with domain 0 to 6.](../../../assets/cemc/advanced-functions-and-pre-calculus/303c1633-pendulumlong_1.png)

    Since the period is $2$ seconds, the pendulum will be at $\color{NavyBlue}R$ (we'll consider that a maximum) at $0$, $2$, $4$, and $6$ seconds.

    ![Points (0, 18), (2, 18), (4, 18), and (6, 18) are plotted on the graph.](../../../assets/cemc/advanced-functions-and-pre-calculus/29c52c1b-pendulumlong_2.png)

    The minimum will occur at the halfway point of each period, so the pendulum will be at $\color{BrickRed} L$ at $1$, $3$, and $5$ seconds.

    ![Points (1, negative 18), (3, negative 18), and (5, negative 18) are plotted on the graph.](../../../assets/cemc/advanced-functions-and-pre-calculus/1c028095-pendulumlong_3.png)

    And halfway between the maximum and minimum, the pendulum will be at $\color{Mulberry}M$. The pendulum, therefore, will be at $\color{Mulberry}M$ at $0.5$, $1.5$, $2.5$, $3.5$, $4.5$, and $5.5$ seconds.

    A sketch is shown.

    ![Points (0.5, 0), (1.5, 0), (2.5, 0), (3.5,0), (4.5, 0), and (5.5, 0) are plotted and a sinusoidal function is drawn between them.](../../../assets/cemc/advanced-functions-and-pre-calculus/39a3bde8-pendulumlong_4.png)

#### Example 1 — Part C

**c.** Determine an equation to model the path of the pendulum.

??? success "Solution"

    ![Curve from before with points for one cycle including (0, 18), (0.5, 0), (negative 18, 1), (1.5, 0), (2, 18), etc.](../../../assets/cemc/advanced-functions-and-pre-calculus/39a3bde8-pendulumlong_4.png)

    By referring to the sketch, it would appear that the path of the pendulum can be modelled using a cosine function, whose general equation is

    $$
    d = a\cos[b(x-h)]+k
    $$

    Since a maximum point on the sketch is on the $y$-axis (or in this case, the $d$-axis), there is no horizontal translation and so $h=0$.

    The central horizontal axis is on the $x$-axis (or in this case, the $t$-axis) so there is no vertical translation and $k=0$.

    The amplitude is $18$ cm. Since a maximum point is on the positive $y$-axis, there has been no reflection about the $x$-axis and $a=18$.

    The period is $2$ seconds. Thus, $b = \dfrac{2\pi}{\text{period}} = \dfrac{2\pi}{2} = \pi$.

    Substituting for $a=18$, $b=\pi$, $h=0$, and $k=0$ into our general equation for the cosine function, $d=a\cos[b(x-h)]+k$, we obtain $d=18\cos(\pi x)$.

    If we use $t$ instead of $x$, an equation of the function graphed becomes $d=18\cos(\pi t)$, and again the restriction we've set is $0\leq t \leq 6$.

    <!-- -->

    -   When $d \lt 0$, the pendulum is closer to $\color{BrickRed}L$ than it is to $\color{NavyBlue}R$.
    -   When $d \gt 0$, the pendulum is closer to $\color{NavyBlue}R$ than it is to $\color{BrickRed}L$.
    -   When $d=0$, the pendulum is at $\color{Mulberry}M$.

    Once we have a model, we can use it to determine other things.

#### Example 1 — Part D

**d.** Using the model, determine the position of the pendulum at $4.75$ seconds.

??? success "Solution"

    Substitute $t=4.75$ into our equation $d=18\cos(\pi t)$:

    $$
    \begin{align*} d &= 18\cos(4.75\pi) \\ &= 18\cos \left ( \dfrac{19\pi}{4}\right) &&\text{converting to an equivalent fraction}\\ &= 18\cos\left(\dfrac{3\pi}{4}\right) &&\text{since }\dfrac{19\pi}{4} \text{ and }\dfrac{3\pi}{4} \text{ are coterminal angles} \\ &= 18\left ( \dfrac{-1}{\sqrt{2}}\right ) \\ &= 18 \left (\dfrac{-1}{\sqrt{2}}\right ) \times \left ( \dfrac{\sqrt{2}}{\sqrt{2}}\right ) \\ &= -9\sqrt{2} \end{align*}
    $$

    At $t=4.75$, the pendulum is located $9\sqrt{2}$ cm to the left of the middle position, closer to $L$ than to $R$.

    We can use the sketch to see that our calculation is reliable.

    ![At 4.75 seconds, the point on the graph appears to be at about -13.](../../../assets/cemc/advanced-functions-and-pre-calculus/e445206f-pendulumlong_5.png)

    And indeed it is.

    This is a good time to note that the motion of the pendulum is only approximately sinusoidal. The exact motion of the pendulum would be studied in university physics or applied mathematics courses.

#### Example 1 — Part E

**e.** At what times during the first $6$ seconds will the pendulum be horizontally $9$ cm to the right of its position at $M$?

??? success "Solution"

    Substitute $9$ for $d$ into our equation, $d=18\cos(\pi t)$:

    $$
    \begin{align*} 9 &= 18\cos(\pi t) \\ \tfrac{1}{2} &= \cos(\pi t) \end{align*}
    $$

    In an earlier module we made a substitution. And we'll do the same here. Let $\theta=\pi t$. We want $\cos(\theta)=\frac{1}{2}$.

    Well, we know from our work that The reference angle is $\frac{\pi}{3}$. And we also know that since $\cos(\theta)\gt 0$, $\theta$ is in quadrant 1 or in quadrant 4.

    In quadrant 1, $\theta = \frac{\pi}{3}$ and in quadrant 4, $\theta=2\pi - \frac{\pi}{3} = \frac{5\pi}{3}$. Those are the answers for $0\leq\theta\leq 2\pi$.

    Since $\theta = \pi t$, we can substitute back and solve for $t$ by dividing by $\pi$:

    $$
    \begin{align*} \pi t &= \frac{\pi}{3} \\ t &= \frac{1}{3} ~ \text{s} \end{align*}
    $$

    or

    $$
    \begin{align*} \pi t &= \frac{5\pi}{3} \\ t &= \frac{5}{3} = 1\frac{2}{3}~\text{s} \end{align*}
    $$

    These two possibilities for $t$ lie in the interval $0 \leq t \leq 2$.

    To get all times such that $0\leq t \leq 6$, add multiples of the period length. It follows that the pendulum will be horizontally $9$ cm to the right of its position at $M$ for $t=\frac{1}{3}, 1\frac{2}{3}, 2\frac{1}{3}, 3\frac{2}{3},4\frac{1}{3},5\frac{2}{3}$ seconds.

## Lesson Part 2

### The Ferris Wheel

As the module goes forward, we will consider the periodic nature of a ride on the ferris wheel.

![An animation of a Ferris wheel slowing rotating.](../../../assets/cemc/advanced-functions-and-pre-calculus/fb351816-ferriswheel.gif)

The Ferris wheel is a ride often found at exhibitions or fairs.

Riders enter and exit the ride at the same point. The circular ride takes its passengers through several revolutions at a constant speed. Our interest in this type of amusement ride is its periodic nature.

We can model this situation with a sinusoidal function which relates the rider's height above the ground to the length of time on the ride.

Use the worksheet to make connections between various elements of a Ferris wheel ride and features of sinusoidal functions such as period, amplitude, and phase shift.

## Investigation

See the investigation in the side navigation.

## Lesson Part 3

### Examples

#### Example 2

A Ferris wheel with a radius of $20$ m makes one complete revolution every $40$ s. The rider's initial position on the ride is at the bottom of the wheel, $2$ m above the ground.

#### Example 2 — Part A

**a.** Draw a graph showing a rider's height above the ground during the first two revolutions of the wheel.

??? success "Solution"

    Since one revolution takes $40$ s, the period length is $40$ s.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/f1b779e0-ferrissmall_1.png)

    The rider gets on at the lowest point so a minimum occurs at $(0,2)$. Minimums also occur at $(40,2)$ and $(80,2)$ since each complete revolution takes $40$ s.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/21ade826-ferrissmall_2.png)

    The rider gets on at a point $2$ m above the ground. The Ferris wheel has a radius of $20$ m or, in fact, a diameter of $40$ m. So, the maximum height above the ground is $2+40$ or $42$ m.

    Maximums occur half of a period after each minimum. Therefore, maximums occur at $(20,42)$ and $(60,42)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/0ef02223-ferrissmall_3.png)

    The centre of the wheel is at $2+20$ ($2$ m above the ground and $20$ m radius) or $22$ m above the ground. The rider is at this height at any time that is halfway between the times when adjacent maximum and minimum heights occur.

    Therefore, the rider is $22$ m above the ground at $10$ s, $30$ s, $50$ s, and $70$ s.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/bc210866-ferrissmall_4.png)

    A final sketch is shown.

    ![Sinusoidal curve drawn between all the points identified earlier.](../../../assets/cemc/advanced-functions-and-pre-calculus/98627aac-ferrissmall_5.png)

#### Example 2 — Part B

**b.** Determine an equation modelling the rider's height above the ground during the first two minutes of the ride.

??? success "Solution"

    Let's extend our sketch to $120$ seconds (or $2$ minutes).

    ![Sinusoidal curve with points at (0, 2), (10, 22), (20, 42), (30, 22), and (40, 2) (one cycle) continuing to 120 seconds.](../../../assets/cemc/advanced-functions-and-pre-calculus/2f1797e0-ferrislong_1.png)

    To keep things simpler, we will model with the negative cosine function since the phase shift will be $0$. If you look at the sketch, you can see five points are shown on the graph.

    Since the amplitude is $20$, let $a=-20$.

    The middle height is $22$ m so the central horizontal axis is at $y=22$ and it follows that $k=22$.

    The period is $40$ so $b=\dfrac{2\pi}{40} = \dfrac{\pi}{20}$.

    Therefore, an equation to model this situation is $y=-20\cos\left (\dfrac{\pi}{20}x\right)+22$.

    Using variables, which are more representative of the situation, we can write the equation as

    $$
    h=-20\cos\left(\dfrac{\pi}{20}t\right)+22
    $$

    for $0\leq t \leq 120$, where $h$ is the rider's height, in metres, above the ground at time $t$ seconds.

#### Check Your Understanding A

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

#### Example 2 — Part C

So now we have our model, or we have **a** model, and we'd like to answer the following question.

**c.** At what times during the first two minutes will the rider's height above the ground be $38$m or higher?

??? success "Solution"

    ![Looking at the graph, from about 15 seconds to 25 seconds, 55 to 65, and 95 to 105 the function intersects with or is above h equals 38.](../../../assets/cemc/advanced-functions-and-pre-calculus/98fd44bc-ferrislong_2.png)

    To help us visualize this, draw the horizontal line $\color{NavyBlue}h=38$ on the graph.

    We want to determine the times when the sinusoidal function intersects the line and when it is above the line.

    Let $A=\frac{\pi}{20}t$ and $h=38$. Then our equation becomes

    $$
    \begin{align*} 38 &=-20\cos(A)+22 \\ 16 &=-20\cos(A) \\ -\tfrac{4}{5} &= \cos(A) \end{align*}
    $$

    The reference angle, in radians, is $\cos^{-1}\left(-\frac{4}{5}\right) = \cos^{-1} (0.8) \approx 0.644$, rounded to three decimal places.

    Since $\cos(A)\lt 0$, $A$ is in quadrant 2 or quadrant 3.

    In quadrant 2, $A=\pi-\cos^{-1}\left ( \frac{4}{5}\right ) \approx 2.498$ and in quadrant 3, $A=\pi + \cos^{-1}\left ( \frac{4}{5}\right ) \approx 3.785$.

    But $A=\frac{\pi}{20}t$, so as we did earlier, we're going to solve two equations for the approximate values of $t$. So we have

    $$
    \begin{align*} \tfrac{\pi}{20}t &= 2.498 \\ t &= \tfrac{2.498\times 20}{\pi} \\ &\approx 15.9~\text{s} \end{align*}
    $$

    and

    $$
    \begin{align*} \tfrac{\pi}{20}t &= 3.785 \\ t &= \tfrac{3.785\times 20}{\pi} \\ &\approx 24.1~\text{s} \end{align*}
    $$

    So if you look at our sketch, the rider is $38$ m or higher above the ground for $15.9 \leq t \leq 24.1$.

    Looking back at the graph, this is the first section where the sinusoidal function is on or above the line $\color{NavyBlue} h=38$.

    To get the other two intervals, simply add multiples of the period, $40$ seconds, to each endpoint of the first interval.

    In the first $120$ seconds, the rider is $38$ m or higher above the ground from $15.9$ s to $24.1$ s, from $55.9$ s to $64.1$ s, and from $95.9$ s to $104.1$ s.

#### Check Your Understanding B

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

## Lesson Part 4

### Examples

In this next example, we're going to look at some data.

#### Example 3

Saint John, New Brunswick, Canada is located on the Bay of Fundy. The depth of the water above sea level is affected by the ocean tides. The following chart gives the depth of the water over a $24$-hour period in early December.

|   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Hours after Midnight | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| Water Depth (m) | $7.5$ | $7.6$ | $6.9$ | $5.7$ | $4.1$ | $2.5$ | $1.4$ | $1.2$ | $1.9$ | $3.2$ | $4.9$ | $6.6$ | $7.7$ |

|   |   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Hours after Midnight | $13$ | $14$ | $15$ | $16$ | $17$ | $18$ | $19$ | $20$ | $21$ | $22$ | $23$ | $24$ |
| Water Depth (m) | $8.0$ | $7.4$ | $6.2$ | $4.6$ | $2.9$ | $1.4$ | $0.8$ | $1.1$ | $2.2$ | $3.7$ | $5.4$ | $6.9$ |

<small>Fisheries and Oceans Canada (2014). Saint John (#65). Retrieved from http://tides.gc.ca/eng/station?sid=65 on December 8, 2014.</small>

#### Example 3 — Part A

**a.** Draw a graph showing the water depth versus time over the $24$-hour period.

??? success "Solution"

    Our sketch is shown.

    ![Points from the tables drawn on an axis with depth as the y-axis and time as the x-axis that looks sinusoidal](../../../assets/cemc/advanced-functions-and-pre-calculus/18f5fcfc-tides_1.png)

#### Example 3 — Part B

**b.** Estimate the maximum and minimum depths over the $24$-hour period. Use these values to estimate the mean (average) depth of the water and then approximate the values for the amplitude and vertical displacement to be used in a sinusoidal model.

??? success "Solution"

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/18f5fcfc-tides_1.png)

    From the data, the maximum depth of the water is $8.0$ m occurring $13$ hours after midnight.

    The minimum depth of the water is $0.8$ m occurring $19$ hours after midnight.

    Using these maximum and minimum depths, the mean depth of the water is the average of those two, $\dfrac{0.8+8.0}{2}=4.4$ m. This new information is now shown on our sketch.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/3bb164e2-tides_2.png)

    We can now approximate the amplitude and the vertical displacement.

    The amplitude is the maximum value subtract the minimum value divided by $2$, or $a=\dfrac{8.0-0.8}{2}=3.6$ and the vertical displacement is $k=4.4$.

#### Example 3 — Part C

**c.** From the graph, we see that the function appears to be periodic. Estimate the period length.

??? success "Solution"

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/3bb164e2-tides_2.png)

    There are many ways to arrive at an estimate for the period.

    Looking at the horizontal distance between the two maxima and the two minima, the period is close to $12$ hours.

    However, it is known that the period of the tides is between $12$ and $13$ hours. So, we will refine our estimate.

    One way to do this is to draw a line segment connecting the point corresponding to the depth of the water at 3 hours, $A~(3,5.7)$, to the point corresponding to the depth of the water at 4 hours, $B~(4,4.1)$. This line segment intersects the central horizontal axis.

    We could determine the intersection by finding the equation of the line passing through $A$ and $B$. Then, we would find the point where this line crosses the line $y=4.4$. This will be left as an exercise for you to pursue.

    This intersection point, labeled $C$ on the graph, is approximately $(3.81, 4.4)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/c631610f-tides_3.png)

    If we connect the points $D~(16,4.6)$ and $E~(17,2.9)$, this line segment intersects the central horizontal axis at approximately $F~(16.12,4.4)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/735e4d1b-tides_4.png)

    An estimate for the period is calculated as the difference between the $x$-coordinate of $F$ and the $x$-coordinate of $C$.

    The length of the period is $16.12-3.81=12.31$ hours or about $12$ hours and $19$ minutes.

#### Example 3 — Part D

**d.** Determine an equation to model the depth, $d$, of the water versus time, $t$, over the $24$-hour period.

??? success "Solution"

    From earlier work with this example, we found that the amplitude was approximately $3.6$ and the vertical displacement was $4.4$.

    Since the period length is $12.31$, $b=\dfrac{2\pi}{12.31}\approx 0.51$.

    If we use $C~(3.81,4.4)$ as the first point of a five-point sketch, then the phase shift is $3.81$ and so $h=3.81$. We will model with a sine function that has been reflected about the $t$-axis but not about the $d$-axis.

    It follows that $a=-3.6$ and $b=0.51$.

    Combining all of the information and substituting into the general equation for the sine function, $d=a\sin[b(t-h)]+k$, we obtain

    $$
    d=-3.6\sin[0.51(t-3.81)]+4.4, ~~0\leq t \leq 24
    $$

##### Check Your Understanding C

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

##### Solution Continued

Our model has been added to the plot of the points. We see that our model is reasonably close.

![The model goes directly through some of the points on our graph, approximately through some other points, and very close to others. Overall most points are touched by the model line.](../../../assets/cemc/advanced-functions-and-pre-calculus/0ccb1e6d-tides_5.png)

We could also have obtained an equation to model this $24$-hour period using the sinusoidal regression function available on most graphing calculators.

#### Example 3 — Part E

**e.** If a ship requires a minimum of $5$ m of water to safely enter the harbour, on this particular day, determine the times in the $24$-hour period when it is safe for the ship to enter.

??? success "Solution"

    We want the times when the curve is on or above the line $\color{NavyBlue} d=5$. The times can be estimated from the graph or determined algebraically.

    ![The line d=5 cuts through the graph just above the central horizontal axis intersecting with it at about 3.5, 10.5, 15.5, and 22.5.](../../../assets/cemc/advanced-functions-and-pre-calculus/01283cdc-tides_6.png)

    Looking at the graph, we estimate that the ship can come into the harbour from midnight to 3:30 AM, from 10:30 AM to 3:30 PM, and from 10:30 PM to midnight.

    Algebraically, let $d=5$ and let $\theta=0.51(t-3.81)$ in

    $$
    d=-3.6[0.51(t-3.81)]+4.4
    $$

    Now, solve the equation $5=-3.6\sin(\theta)+4.4$.

    Simplifying, $\sin(\theta) = - \dfrac{0.6}{3.6}=-\dfrac{1}{6}$.

    The reference angle is $\sin^{-1}\left (\dfrac{1}{6}\right) \approx 0.1674$ radians. Since $\sin(\theta)\lt 0$, $\theta$ is in quadrant 3 or quadrant 4.

    In quadrant 3, we know how to calculate $\theta$, $\theta = \pi+\sin^{-1} \left (\dfrac{1}{6}\right )\approx 3.3090$ and in quadrant 4, $\theta =2\pi-\sin^{-1}\left ( \dfrac{1}{6}\right ) \approx 6.1157$.

    Substituting $\theta = 0.51(t-3.81)$ in our equation again and solving for two possible answers for $t$ we have

    $$
    \begin{align*} 0.51(t-3.81) &=3.3090 \\ t &=\dfrac{3.3090}{0.51} + 3.81 \\ t &\approx 10.30 \text{h} \end{align*}
    $$

    or

    $$
    \begin{align*} 0.51(t-3.81) &= 6.1157 \\ t &=\dfrac{6.1157}{0.51} +3.81 \\ t &\approx 15.80 \text{h} \end{align*}
    $$

    We want all possible values for $t$ such that $0\leq t \leq 24$ so we need to determine all possible coterminal angles in this interval.

    The period is $12.31$, so other possible values for $t$ are $10.3+12.31=22.61$ and $15.80-12.31=3.49$. Adding or subtracting other multiples of the period will produce values outside the required domain.

    The depth of the water is $5$ m when $t=3.49$ h, $t=10.30$ h, $t=15.80$ h, or $t=22.61$ h. Converting these to more recognizable times, the depth is $5$ m at 3:29 AM, at 10:18 AM, at 3:48 PM, and at 10:37 PM.

    Using these times in combination with the graph, the ship can enter the harbour safely from midnight to 3:29 AM, from 10:18 AM to 3:48 PM, and from 10:37 PM to midnight.

### Check Your Understanding D

This question is not included in the Alternative Format, but can be accessed in the Review section of the side navigation.

### Summary

There are many real world applications which are periodic that can be modelled using the sine or cosine functions. In this module, we have attempted to illustrate a few of these examples and solve related problems.

**Motion of a Ferris Wheel**

![An animation of a Ferris wheel.](../../../assets/cemc/advanced-functions-and-pre-calculus/f4d1368c-ferriswheelsmall.gif)

**The Path of a Pendulum**

![An animation of a pendulum swinging between the leftmost point, L, and the rightmost point, R.](../../../assets/cemc/advanced-functions-and-pre-calculus/acfc336a-simplependulumsmall.gif)

**Changing Depths of Water Due to Tidal Influence**

![A sinusoidal graph of the depth of the water above sea level over time.](../../../assets/cemc/advanced-functions-and-pre-calculus/0ccb1e6d-tides_5.png)

## Exercises

1.  Ashley is riding a Ferris wheel that has a diameter of $40$ metres. The wheel revolves at a rate of $1.5$ revolutions per minute. Ashley's height above the ground, $h$, after $t$ minutes can be given be modelled by the equation

    $$
    h = 21 - 20\cos{(3\pi t)}
    $$

    <!-- -->

    a.  What is Ashley's maximum height above the ground while she is riding the Ferris wheel?
    b.  If Ashley gets on the ride at its lowest point, how high above the ground will she be to start the ride?
    c.  How many times does Ashley go around the Ferris wheel in four minutes?
    d.  Draw a sketch of the rider's height above the ground at any time during the first four minutes.
    e.  How long after she starts riding will her height be $31$ metres above the ground?
    f.  In the four minutes that she spends riding the Ferris wheel, what is the total amount of time that Ashley's height is above $31$ metres?

2.  The minimum depth, $d$ (in metres), of water in a harbour, $t$ hours after midnight, can be approximated by the function $d(t) = 5\cos{(0.5t)} + 12$, where $0 \leq t \leq 24$.

    <!-- -->

    a.  Determine the maximum and minimum depths of water in the harbour.
    b.  Determine the period of the depth function.
    c.  What is the depth of water, to the nearest tenth of a metre, at 2:00 AM?
    d.  A ship, which requires a minimum depth of $8.5$ metres, is docked at midnight. By what time, to the nearest minute, must it leave in order to prevent being grounded?
    e.  What is the next time, to the nearest minute, that the ship can return to the harbour?

3.  In Imani's town, the time of sunrise for any day can be found using the formula

    $$
    t = -1.79\sin{\left[ \tfrac{2\pi}{365}(d - 79) \right]} + 6.3
    $$

    where $t$ is the time in hours after midnight and $d$ is the number of the day in the year.

    <!-- -->

    a.  What are the earliest and latest sunrise times?
    b.  Determine, to the nearest minute, when the sun rose on Imani's birthday (May 17 or the 137<sup>th</sup> day of the year)?
    c.  Determine on which days of the year the sun rose at 7 AM, disregarding leap years.

4.  A weight attached to the end of a long spring hanging above the ground is bouncing up and down. As it bounces, its distance from the floor varies sinusoidally with time (assume no friction is present in the spring). A stopwatch is used to measure its height above the floor as a function of time. When the stopwatch reads $0.3$ s, the weight first reaches a high point $60$ cm above the floor. The next low point, at $40$ cm above the floor, occurs at $1.8$ s.

    <!-- -->

    a.  Draw a sketch to illustrate $d$, the spring's distance from the floor in centimetres, over the interval $0 \leq t \leq 6$, where $t$ is in seconds.
    b.  Determine a function, $d(t)$, that describes the spring's distance from the floor as a function of time.
    c.  What is the distance from the floor (to the nearest millimetre) when the stopwatch reads $8.1$ s?
    d.  At what time is the weight $45$ cm above the floor for the first time?

5.  The population of a certain species, $A$, has declined in number, from a maximum value of $200~000$ in $1965$, to $76~000$ in $2011$. Since then, the population has begun to rise again. Assume that the population follows a sinusoidal cycle affected by environmental conditions and predation, and that it will reach its maximum value once again.

    <!-- -->

    a.  Determine a possible sinusoidal function which relates the population, $P$, to the number of years $t$ after $1965$.
    b.  What will the population be in the year $2017$?
    c.  If $T$ is the period of the species' population change, for what percentage of $T$ will the population of the species be less than $100~000$?

??? success "Answers"

    1.  <!-- -->

        a.  $41$ m
        b.  $1$ m
        c.  $6$ times
        d.  ![Max value 41, min value 1, period is 2/3 minutes, 6 cycles over 4 minutes](../../../assets/cemc/advanced-functions-and-pre-calculus/99d4fffe-answer1a.png)
        e.  $\tfrac{2}{9}$ minutes
        f.  $80$ seconds

    2.  <!-- -->

        a.  Maximum depth is $17$ m, minimum depth is $7$ m
        b.  $12$ hours $34$ minutes ($\approx 12.566$ h)
        c.  Approximately $14.7$ m
        d.  Approximately 4:41 AM $(t \approx 4.6924$ h)
        e.  Approximately 7:53 AM $(t \approx 7.874$ h)

    3.  <!-- -->

        a.  Earliest time is approximately 4:31 AM; latest is approximately 8:05 AM
        b.  Approximately 4:48 AM
        c.  February 25 and October 12

    4.  <!-- -->

        a.  ![Sketch with max and min values given in question, 3 max values, 2 min values obtained for t between 0 and 6](../../../assets/cemc/advanced-functions-and-pre-calculus/40a85494-answer-solution4a.png)
        b.  $d(t) = 10\cos{\left[ \tfrac{2\pi}{3} (t - 0.3) \right]} + 50, t \geq 0$
        c.  Approximately $419$ mm
        d.  At approximately $1.3$ seconds

    5.  <!-- -->

        a.  Answers may vary; one possible function is $P(t) = 62\cos{\left( \tfrac{\pi}{46} t \right)} + 138$ (in thousands of individuals)
        b.  Approximately $81~133$
        c.  Approximately $29\%$ of the time

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The function is given by $d(t) = 5\cos{(0.5t)} + 12$, so the amplitude is $a = 5$ and the vertical translation is $k = 12$, so

            <!-- -->

            -   maximum depth is $k + \left\lvert a \right\rvert = 12 + 5 = 17$ metres; and
            -   minimum depth is $k - \left\lvert a \right\rvert = 12 - 5 = 7$ metres

        b.  Since $d(t) = 5\cos{(0.5t)} + 12$, $b = 0.5$, so the period is $\dfrac{2\pi}{\left\lvert b \right\rvert} = \dfrac{2\pi}{0.5} = 4\pi \approx 12.566$ hours, or $12$ hours and $34$ minutes.

        c.  At 2:00 AM, $t = 2$, so substituting $t = 2$ into $d(t)$,

            $$
            \begin{align*} d(2) &= 5\cos{(0.5(2))} + 12 \\ d(2) &= 5\cos{(1)} + 12 \\ d(2) &\approx 14.7 \end{align*}
            $$

            So at 2:00 AM the water is approximately $14.7$ m deep.

        d.  Let $d = 8.5$. Then,

            $$
            \begin{align*} 8.5 &= 5\cos{(0.5t)} + 12 \\ -3.5 &= 5\cos{(0.5t)} \\ -0.7 &= \cos{(0.5t)} \end{align*}
            $$

            Letting $\theta = 0.5t$, we have $\cos{(\theta)} = -0.7$, so the reference angle is $\theta_0 = \cos^{-1}{(0.7)} = 0.7954$. Since $\cos{(\theta)} \lt 0$, $\theta$ must lie in quadrant 2 or quadrant 3.

            In quadrant 2, $\theta = \pi - \theta_0 \approx 2.3462$. Since $\theta = 0.5t$, $t \approx 4.6924$, corresponding to a time of $4$ h, $41.544$ min after midnight, or a time between 4:41 AM and 4:42 AM.

            In quadrant 3, $\theta = \pi + \theta_0 \approx 3.9370$. Since $\theta = 0.5t$, $t \approx 7.8740$, corresponding to a time of $7$ h, $52$ min, $26$ seconds after midnight, or a time between 7:52 AM and 7:53 AM

            Since $\cos{(\theta)}$ becomes more negative as $\theta$ moves through quadrant 2, the water level will be below $8.5$ metres between the two times above. Therefore, to be safe, the ship should leave the harbour at or before 4:41 AM.

        e.  From part d), after 7:53 AM, the water level will be high enough for the ship to safely return.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  At ($0.3$ s, $6$ cm) , there is the first high point in the sinusoidal curve. At ($1.8$ s, $40$ cm), there is the first low point in the sinusoidal curve.

            The amplitude of the function is $a = \dfrac{60 - 40}{2} = 10$, and $k = \dfrac{60 + 40}{2} = 50$, so the central horizontal axis is located at $y = 50$.

            Adjacent maximums and minimums occur a half period apart, so the half period of the function is given by $1.8 - 0.3 = 1.5$ seconds. Therefore, one complete period is $3$ seconds. Thus, $b = \frac{2\pi}{3}$.

            Putting these all together, we have the following sketch: ![Sketch with max and min values given in question, 3 max values, 2 min values obtained for t between 0 and 6](../../../assets/cemc/advanced-functions-and-pre-calculus/bc6dca16-answer-solution4a.png)

        b.  From the sketch in part a), we see the first maximum occurs at $t = 0.3$, so we can use a cosine graph with a phase shift of $h = 0.3$ to model the situation. Using the values obtained for $a$, $b$, and $k$ from part a),

            $$
            d(t) = 10\cos{\left[ \tfrac{2\pi}{3} (t - 0.3) \right]} + 50, t \geq 0
            $$

            is a possible equation, where $d$ is the distance from the floor in centimetres and $t$ is the time in seconds.

        c.  Using the equation from part b), when $t = 8.1$ seconds,

            $$
            \begin{align*} d(8.1) &= 10\cos{\left[ \tfrac{2\pi}{3} (8.1 - 0.3) \right]} + 50 \\ d(8.1) &= 10\cos{\left[ \tfrac{2\pi}{3} (7.8) \right]} + 50 \\ d(8.1) &\approx 41.91~\text{cm} \end{align*}
            $$

            Therefore, the spring will be $41.91$ cm or $419$ mm above the floor at $t = 8.1$ seconds.

        d.  Let $d = 45$ and $\theta = \tfrac{2\pi}{3}(t - 0.3)$. Then,

            $$
            \begin{align*} d(t) &= 10\cos{\left[ \tfrac{2\pi}{3} (t - 0.3) \right]} + 50 \\ 45 &= 10\cos{\left( \theta \right)} + 50 \\ -5 &= 10\cos{\left( \theta \right)} \\ -\tfrac{1}{2} &= \cos{\left( \theta \right)} \\ \end{align*}
            $$

            The reference angle is $\theta_0 = \cos^{-1}{\left( \tfrac{1}{2} \right)} = \tfrac{\pi}{3}$. Note that $\cos{(\theta)}$ is negative in quadrants 2 and 3. Then,

            In quadrant $2$,

            $$
            \begin{align*} \theta &= \pi - \theta_0 \\ \theta &= \pi - \tfrac{\pi}{3} \\ \theta &= \tfrac{2\pi}{3} \\ \tfrac{2\pi}{3}(t - 0.3) &= \tfrac{2\pi}{3} \\ t - 0.3 &= 1 \\ t &= 1.3 \end{align*}
            $$

            In quadrant $3$,

            $$
            \begin{align*} \theta &= \pi + \theta_0 \\ \theta &= \pi + \tfrac{\pi}{3} \\ \theta &= \tfrac{4\pi}{3} \\ \tfrac{2\pi}{3}(t - 0.3) &= \tfrac{4\pi}{3} \\ t - 0.3 &= 2 \\ t &= 2.3 \end{align*}
            $$

            Therefore, at $t = 1.3$ seconds, the spring is $45$ centimetres above the ground for the first time.

    5.  There is no solution provided for this question.
