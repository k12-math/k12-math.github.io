---
title: "Computing Areas"
source: "https://courseware.cemc.uwaterloo.ca/11/26/assignments/59"
course: "Calculus and Vectors"
---

# Computing Areas

## Lesson Part 1

### In This Module

We're going to start talking about one of the fundamental concepts of integral calculus.

<!-- -->

-   We will consider how to compute areas under curves.

### Motivating Example

So we're going to start with a little motivating example, talking about finding a distance traveled when velocity varies.

During the morning commute, a car drives on a highway at a steady speed of $90$ km/h from 7:30 AM to 9:00 AM. What is the total distance travelled by the car during that time?

??? success "Solution"

    It is well known that

    $$
    \text{Distance} = \text{Speed} \times \text{Time}
    $$

    as long as the speed is constant. So as long the speed is constant, we can use this formula and we easily find the answer.

    Thus, the answer is $90$ km/h $\times$ $1.5$ h $=$ $135$ km.

    One thing to notice is that the distance we just computed can be interpreted as the area of a particular rectangle. If we look at the picture, it's a rectangle under the velocity curve, $v(t)=90$, where the base is the time interval, $7.5$ to $9$ ($1.5$), and the height is $90$ kilometres per hour.

    ![Velocity curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/4708ee8e-ex0_1.png)

    So if we compute the area of this rectangle, we get exactly $135$ kilometres.

    So what do we do if the velocity is not constant, i.e., if the velocity curve isn't just a straight horizontal line?

    ![A graph where the velocity is not constant.](../../../assets/cemc/calculus-and-vectors/539e5e3a-ex0_2.png)

    How do we find the total distance travelled if the car's speed varies over the duration of the trip?

    Is it still the area under the curve, $v(t)$, over the given time interval?

### Examples

#### Example 1

Suppose a car is travelling with a varying velocity. The driver glances at the speedometer periodically and relays information about the velocity of the car at regular time intervals. Here is a summary of the data collected.

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Time (min) | $5$ | $10$ | $15$ | $20$ | $25$ | $30$ | $35$ |
| Velocity (km/h) | $50$ | $53$ | $32$ | $47$ | $51$ | $50$ | $55$ |

At every five minute interval, we're getting a reading of the kilometres per hour of the car at that time. For example, at time $5$, we're seeing velocity recorded was $50$ kilometres per hour. So we have a total of seven data points here.

Using this information, estimate the total distance travelled by the car in $35$ minutes.

##### Attempt 1

Clearly the car is not traveling at a constant velocity, so we can't assume that. Well, let's just take a wild stab and say, well, if we average the seven velocities, we get that the average is approximately $48$ km/h.

To estimate the distance, one option is to assume the car was travelling at a constant velocity of $48$ km/h for the whole trip. So how about we use that and try and estimate the distance?

So again we can use our simple formula, multiply the speed by the time, so our total time interval of $35$ minutes or, as a fraction of hours, it's $\dfrac{35}{60}$ hours. Thus, the estimated total distance is

$$
48 \text{ km/h } \times \dfrac{35}{60} \text{ h } = 28 \text{ km}
$$

Let's examine this estimation graphically. Let's plot our data points on a velocity versus time graph, along with a straight line at $48$ kilometres per hour, indicating our estimate of the average velocity of the trip.

![](../../../assets/cemc/calculus-and-vectors/e5337691-ex1_1.png)

If we assume that the car traveled at a constant velocity of $48$ kilometres per hour for the entire trip, then the straight line would represent the velocity curve, or velocity function, of the car.

Notice the estimated total distance travelled is exactly the area of the shaded rectangle whose base is the time interval $35$ minutes (or $\frac{35}{60}$ hours) and whose height is $48$ km/h, the estimated average velocity of the car. The product of these two numbers is the area of the shaded region shown and is also the value of our estimation of the distance.

![](../../../assets/cemc/calculus-and-vectors/4323ef21-ex1_2.png)

Let's pause here for a second and think about this computation.

**Remarks**

Recall,

$$
\text{average velocity} = \frac{\text{total distance}}{\text{duration}}
$$

Since we do not know the total distance travelled in this case, in fact that's what we're trying to estimate, we cannot calculate the average velocity exactly.

Let's refer to this exact value as the true average velocity. If the true average velocity of the trip was indeed $48$ kilometres per hour, then the computation we just performed would have given us the exact value of the distance traveled.

Since our estimatation of the average velocity of $48$ kilometres per hour was formed using only $7$ discrete points, we have no way of knowing how close our estimation is to the true average velocity.

Perhaps, just by chance, it's spot on, but the important thing to note here is that we have no way of actually knowing how good our estimation is. At this point, we have no way of determining the accuracy of our estimation of the average velocity and thus we have no way of knowing the accuracy of our estimation of the total distance travelled.

So let's now explore a different way of using our data points to estimate distance.

##### Attempt 2

For our second attempt, let's divide the trip into $5$ minute time intervals, and assume that the car was travelling at a close to constant velocity during each $5$ minute interval.

|   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Time (min) | $5$ | $10$ | $15$ | $20$ | $25$ | $30$ | $35$ |
| Velocity (km/h) | $50$ | $53$ | $32$ | $47$ | $51$ | $50$ | $55$ |

Let's look at the first time interval from $t = 0$ to $t = 5$. Since we only have one velocity reading from this interval, we don't have much choice but to take this reading as our estimate of the average velocity over this time interval: Assume that the car was travelling at a constant velocity of $v(5)=50$ for the entire time interval $[0,5]$. Perhaps it is reasonable to assume that the car maintained a velocity close to $50$ for the entire $5$ minute period, but the truth is, we really don't know, as we have no other readings during this period.

Therefore, the estimated total distance traveled from $t=0$ to $t=5$ is given by the product of this estimated velocity and the time. That's $50$ km/h $\times \frac{5}{60}$ h $\approx 4.17$ km.

Now we're going to repeat this process for the remaining $6$ time intervals.

We use the next reading: Assume a constant velocity of $v(10)=53$ on the entire interval $(5,10]$.

Now here we have a second reading for the interval from $5$ to $10$ (i.e., the velocity at $t=5$), but we used that in our first estimation so, in order to use all of our $7$ data points, we're going to pick the one from $t = 10$. Here again, we estimate the distance traveled over this second interval by multiplying the velocity, $53$, by the time period, $\frac{5}{60}$. Therefore, the car travels $53$ km/h $\times \frac{5}{60}$ h $\approx 4.42$ km.

We repeat this for this for the rest of the time intervals, so this is going to give us $7$ different intervals where we're going to travel a particular distance. You can see here the computation: Each one is going to be a product of two components, the velocity and time, and we add all of these components up and we get approximately $28.17$ kilometres.

$$
\begin{array}{rl}& \begin{gather*}\underbrace{\left(50 \tfrac{\text{km}}{\text{h}} \times \tfrac{5}{60}\text{ h}\right)}_{[0,5]}+\underbrace{\left(53 \tfrac{\text{km}}{\text{h}} \times \tfrac{5}{60}\text{ h}\right)}_{(5,10]}+\underbrace{\left(32 \tfrac{\text{km}}{\text{h}} \times \tfrac{5}{60}\text{ h}\right)}_{(10,15]}+\underbrace{\left(47 \tfrac{\text{km}}{\text{h}} \times \tfrac{5}{60}\text{ h}\right)}_{(15,20]} \\ +\underbrace{\left(51 \tfrac{\text{km}}{\text{h}} \times \tfrac{5}{60}\text{ h}\right)}_{(20,25]}+\underbrace{\left(50 \tfrac{\text{km}}{\text{h}} \times \tfrac{5}{60}\text{ h}\right)}_{(25,30]}+\underbrace{\left(55 \tfrac{\text{km}}{\text{h}} \times \tfrac{5}{60}\text{ h}\right)}_{(30,35]}\end{gather*}\\ = & \left(50 \tfrac{\text{km} }{\text{h}}+53\tfrac{\text{km} }{\text{h}}+32\tfrac{\text{km} }{\text{h}}+47\tfrac{\text{km} }{\text{h}}+51\tfrac{\text{km} }{\text{h}}+50\tfrac{\text{km} }{\text{h}}+55\tfrac{\text{km} }{\text{h}}\right) \times \tfrac{5}{60} \text{h} \\ \approx & 28.17 \text{ km} \end{array}
$$

So now our graphical interpretation here is a little bit different. Graphically, we think of velocity as constant over a $5$ minute interval.

![](../../../assets/cemc/calculus-and-vectors/c2b1f78d-ex1_3.png)

We're not computing the area of one rectangle. The total distance can be interpreted as the sum of the areas of $7$ rectangles. We can see this in the picture.

![](../../../assets/cemc/calculus-and-vectors/3f3fd6b8-ex1_4.png)

Each rectangle has base $\frac{5}{60}$, but they have varying heights, each equal to the velocity recorded during that time period.

##### Wrap Up

Now we have two different attempts at estimating the total distance. What do they have in common?

Both attempts involve estimations of average velocities over time intervals using our discrete data points.

How do they differ?

Well, the first attempt involved using all $7$ points together to estimate the average velocity over the entire trip, while the second attempt involved using each data point separately to estimate the $7$ average velocities over $7$ different $5$ minute intervals of the trip.

Attempt 1

![](../../../assets/cemc/calculus-and-vectors/b489e7f0-ex1_4a.png)

Attempt 2

![](../../../assets/cemc/calculus-and-vectors/1e99317a-ex1_4b.png)

So which one provides the best estimate for the distance? The short answer is we don't know which attempt provides the best estimate for the distance of the trip.

It seems like this discussion of areas is creating more questions than it is answers, which sometimes happens. Maybe you can think about this a little bit on your own.

Maybe attempt number two is somehow better in theory, since we're using only readings near the interval from $0$ to $5$ to estimate the car's behavior on that interval, whereas attempt number one puts all of the data together in one more general conclusion.

Well, at least one thing we can say at this point is the following. Certainly, if we take more and more readings, say $20$ or $50$ or $100$ instead of just $7$, then our estimations, using the same procedures, should become more and more accurate.

What if we told you that our $7$ data points actually lie on a continuous curve representing the function $v(t)$?

So as you can see in the picture, all of our $7$ points are plotted and we see a continuous curve going through all these points.

![](../../../assets/cemc/calculus-and-vectors/950af5dd-ex1_5.png)

We also see the $7$ shaded rectangles that we used in the previous approximation. Recall that our estimate of the total distance traveled by the car was the sum of the areas of these $7$ rectangles.

One way to interpret this picture is as follows. Each of the rectangles is an approximation of the area under the velocity curve over the corresponding $5$ minute interval at its base. Can you see that from the picture?

How well a particular rectangle approximates the actual area under the curve over that interval depends on how close that portion of the velocity curve is to a horizontal line. In other words, how steady the velocity remained over that interval.

To illustrate this further, let's look at a couple of examples.

First, if we look at the interval from $0$ to $5$, the velocity curve has a very steep slope, and so the rectangle is a bad approximation to the area in this case. If you look at the picture, it appears that the area of the rectangle is approximately double the area under the curve.

![](../../../assets/cemc/calculus-and-vectors/2ee011e8-ex1_5a.png)

But if we look at the interval from $25$ to $30$, the velocity curve over this interval is quite flat. This, of course, means the velocity was quite steady over that interval. In this case, we see that the rectangle is a good approximation for the area.

![](../../../assets/cemc/calculus-and-vectors/386fdb78-ex1_5b.png)

What would happen if, instead, we took many more readings and divided the time interval into many smaller sub-intervals? These approximating rectangles would become better approximations for the areas under small segments of the velocity curve. The next example will explore how this idea applies to our distance estimations.

## Lesson Part 2

Now we would like to change gears from discrete measurements, as in the first example, to more continuous velocity curves. Again, we suppose that we are measuring the velocity of a car at various times in order to estimate the total distance traveled by the car during the trip.

### Examples

#### Example 2

Suppose we know that the velocity of a car varies as a function of time. Find the total distance travelled.

??? success "Solution"

    Suppose that instead of taking only $7$ readings, as in example one, we take, say, $25$ or $50$ or $100$ readings.

    ![](../../../assets/cemc/calculus-and-vectors/ae69d080-ex2_seq1.png)

    7 readings

    ![](../../../assets/cemc/calculus-and-vectors/abfc5f3e-ex2_seq2.png)

    25 readings

    ![](../../../assets/cemc/calculus-and-vectors/3c2e4135-ex2_seq3.png)

    50 readings

    ![](../../../assets/cemc/calculus-and-vectors/40ac81e5-ex2_seq4.png)

    100 readings

    Observe that once we get up to $100$ readings, the points are so close together on our graph that we can imagine a continuous curve drawn through the points as shown.

    ![](../../../assets/cemc/calculus-and-vectors/1ff7a03f-ex2_seq5.png)

    So let us now use this continuous approximation of the velocity curve obtained from our discrete readings to estimate the total distance traveled by the car.

    How we're going to do this is similar to our first example. We're going to try and approximate the distance traveled over various intervals. So if you look at the curve, we want to be able to treat the velocity as constant over various subintervals.

    For example, we draw in vertical lines and crop out a small interval. We notice the curve is almost horizontal over that time interval.

    ![](../../../assets/cemc/calculus-and-vectors/2f5eab53-ex2_2.png)

    So how small do we have to make our subintervals here to ensure that we're going to have a pretty good approximation of the total distance? Now, that question is not too easy to answer, so we're just going to start with, say, $5$ subintervals of length $1$.

    Let's divide our time interval $[0,5]$ into $5$ equal subintervals of length $1$.

    ![](../../../assets/cemc/calculus-and-vectors/4a804701-ex2_b.png)

    We will assume the car travels at a constant velocity from $t=0$ to $t=1$, but what constant velocity do we choose? There's lots of choices.

    In the previous example, we would have chosen the velocity at the right endpoint. But we can pick the velocity at $0$ (the left endpoint), the velocity at $1$ (the right endpoint), maybe the velocity at the midpoint, or try and take some guess at the average velocity traveled. From the graph, since we don't have an equation, it's not so clear what the average velocity will be.

    Let's choose the function value $v(t)$ at the midpoint of the interval $t=0.5$. So the constant velocity we choose is $v\left(\frac{1}{2}\right)$, the velocity at the midpoint between $0$ and $1$.

    ![The velocity increases from approximately 35 km/h at t=0 to apporoximately 45 km/h at t=1.](../../../assets/cemc/calculus-and-vectors/5595716a-ex2_c.png)

    So reading off the graph, we see that that velocity is approximately $43$ kilometres per hour. So if we assume our car is traveling at $43$ kilometres per hour from $t = 0$ to $t=1$, we see that our total distance travelled will be $43$ kilometres, at least our estimation.

    We are going to do a similar computation for all of the $5$ time intervals, and we can see here that we're going to get an estimated distance for each of the $5$ intervals.

    | Interval | Midpoint of interval | Velocity at midpoint | Estimated distance |
    | --- | --- | --- | --- |
    | $[0,1]$ | $0.5$ h | $43$ km/h | $43 \text{ km/h }\times 1 \text { h} = 43 \text{ km}$ |
    | $[1,2]$ | $1.5$ h | $46$ km/h | $46 \text{ km/h }\times 1 \text { h} = 46 \text{ km}$ |
    | $[2,3]$ | $2.5$ h | $49$ km/h | $49 \text{ km/h }\times 1 \text { h} = 49 \text{ km}$ |
    | $[3,4]$ | $3.5$ h | $54$ km/h | $54 \text{ km/h }\times 1 \text { h} = 54 \text{ km}$ |
    | $[4,5]$ | $4.5$ h | $53$ km/h | $53 \text{ km/h }\times 1 \text { h} = 53 \text{ km}$ |

    Thus, over $5$ hours the car travelled approximately $43+46+49+54+53=245$ km.

    Again we're going to look at this graphically. This can be interpreted as the sum of the area of $5$ rectangles.

    ![A graph plotting the points from the table with 5 shaded rectangles.](../../../assets/cemc/calculus-and-vectors/302b9917-ex2_3.png)

    The base of each rectangle is $1$ (the length of each subinterval).

    The heights are varying and are given by $v(t)$, where $t$ is the midpoint of the subinterval.

    Intuitively, the smaller the subintervals we choose, the better our approximation to the area should be.

    It's unlikely a car will stay at a constant velocity for a long period of time, and clearly from the graph this is not the case in this example.

    However, it is more reasonable to assume a car will keep the same speed over a $1$ minute interval.

    Over even shorter intervals, say $0.1$ second intervals, it becomes even more likely the car has a constant velocity.

    So here we see a look graphically at what would happen if we did the same procedure using this midpoint, using $10$ subintervals of length $0.5$, using $20$ subintervals of length $0.25$, and using $50$ subintervals of length $0.1$. In each case, we add up the areas of all of these rectangles and we get the following estimations.

    |   |   |   |
    | --- | --- | --- |
    | Subintervals | Area | Graph |
    | With $5$ subintervals of length $1$ hrs: | $\text{Area}_{5}=245$ | ![](../../../assets/cemc/calculus-and-vectors/302b9917-ex2_3.png) |
    | With $10$ subintervals of length $0.5$ hrs: | $\text{Area}_{10}=244.22$ | ![](../../../assets/cemc/calculus-and-vectors/abe2141c-ex2_4.png) |
    | With $20$ subintervals of length $0.25$ hrs: | $\text{Area}_{20}=243.95$ | ![](../../../assets/cemc/calculus-and-vectors/34569bd6-ex2_5.png) |
    | With $50$ subintervals of length $0.1$ hrs: | $\text{Area}_{50}=243.87$ | ![](../../../assets/cemc/calculus-and-vectors/1373df99-ex2_6.png) |

    From the last picture, the area covered by the $50$ rectangles is essentially the same as the area under the velocity curve between $t = 0$ and $t = 5$.

    So how do we interpret this? Well, in the picture there's a well-defined region bounded above by the curve $v(t)$, below by the $t$-axis, on the left by the line $t = 0$, and on the right by the line $t = 5$.

    The area calculations are approximations of the area bounded by the velocity curve $v(t)$ and the $t$-axis from $t = 0$ to $t = 5$. From the picture it appears that the last area calculation, with $50$ subintervals or $50$ rectangles, is the best approximation of the area.

    What happens as we let the number of rectangles in our approximations increase?

    We would like to argue that if we let the number of rectangles in our approximation get larger and larger, then we can get as close to the actual area of this region as we'd like. If our approximating curve $v(t)$ was indeed an accurate representation of the true velocity curve, then these area calculations using rectangles should provide us with more and more accurate estimates of the total distance traveled.

    For the remainder of the lesson, we will see how this area question changes when we have an actual formula for the velocity curve $v(t)$ instead of just a continuous curve that's drawn through our discrete points. Using these approximation methods and considering limits, we can begin to calculate exact values of areas under curves and, hence, distances.

## Lesson Part 3

### The Area Problem

Many problems can be solved by finding the areas of particular regions in the plane.

In particular, the total distance travelled by a car can be calculated by finding the area beneath the velocity curve $y=v(t)$ over the time interval $[a,b]$. A formal proof of this fact will follow later in the unit.

We have a limited number of formulas for computing the areas of certain $2$-dimensional objects (i.e., rectangles, triangles, circles).

However, there is no guarantee that the region in question can be subdivided into recognizable shapes; maybe it has curved sides that we don't recognize.

So how are we going to do this in general? Well, here's our method.

We will approximate the region by rectangles and take the limit of the total area of the rectangles as we increase the number of rectangles in our approximation.

We'll illustrate this with an example.

### Examples

#### Example 3

Find the area under the graph of $f(x)=x^2+1$ and above the $x$-axis on the interval $[0,1]$.

So that was a bit of a mouthful. And all of those pieces of information are important.

![](../../../assets/cemc/calculus-and-vectors/62cc9b92-ex3_1.png)

??? success "Solution"

    Our region is bounded by

    <!-- -->

    -   the curve $x^2+1$,
    -   the $x$-axis, and
    -   the vertical lines $x=0$ and $x=1$.

    ![](../../../assets/cemc/calculus-and-vectors/2e769f42-ex3_1b.png)

    So you can have a look at what that area is, and observe that the area in question is not a regular shape that we recognize.

    ![](../../../assets/cemc/calculus-and-vectors/97a87f1b-ex3_1c.png)

    To estimate the area under this irregular region, we will use several rectangles.

    Let's begin with $5$ rectangles.

    First, we divide the interval $[0,1]$ into $5$ equal subintervals. This should start sounding familiar now.

    Since the interval has length $1-0=1$, each subinterval has length $\frac{1}{5}$.

    So the divisions of the interval occur at

    $$
    {\color{Mulberry}0}, \quad 0+\dfrac{1}{5}={\color{Mulberry} \dfrac{1}{5}}, \quad \dfrac{1}{5}+\dfrac{1}{5}={\color{Mulberry} \dfrac{2}{5}}, \quad \dfrac{2}{5}+\dfrac{1}{5}={\color{Mulberry} \dfrac{3}{5}}, \quad \dfrac{3}{5}+\dfrac{1}{5}={\color{Mulberry} \dfrac{4}{5}}, \text{ and } \dfrac{4}{5}+\dfrac{1}{5}={\color{Mulberry} 1}
    $$

    We're going to draw vertical lines at those six points from the $x$-axis all the way up to where we hit our function. And that's going to divide our region into five vertical strips.

    ![](../../../assets/cemc/calculus-and-vectors/e7598e32-ex3_2.png)

    We will approximate these $5$ irregular regions with rectangles, where we can actually compute the area of the rectangle. So we're going to actually provide you with three different approximation methods here.

##### Approximation 1: Left rectangular approximation using $5$ rectangles $(L_5)$

Note: In $(L_5)$, $L$ stands for left and $5$ is the five rectangles.

The width of each rectangle is the width of the vertical strip. They're all equal to $\frac{1}{5}$ (the length of the subintervals).

The height of each rectangle is the same as the left edge of the strip. We can see that in the picture.

![](../../../assets/cemc/calculus-and-vectors/02976906-ex3_3.png)

Thus, the heights of the rectangles are the function values at the $5$ left endpoints of the $5$ subintervals:

$$
f(0),~ f\left(\frac{1}{5}\right),~f\left(\frac{2}{5}\right),~f\left(\frac{3}{5}\right),~f\left(\frac{4}{5}\right)
$$

So, of course, we're leaving out $f(1)$ here, because $1$ isn't the left endpoint of any of the intervals. So we can see all of these five rectangles drawn in our picture.

So now to calculate this quantity $(L_5)$ our approximation, we're going to add up the areas of all $5$ rectangles. We take the base times the height for each rectangle, and we add them, as you see here.

$$
\begin{align*}L_5&= \overbrace{\tfrac{1}{5} f(0)}^{\text{Area }1}+\overbrace{\tfrac{1}{5} f\left (\tfrac{1}{5} \right)}^{\text{Area }2}+\overbrace{\tfrac{1}{5} f\left (\tfrac{2}{5} \right)}^{\text{Area }3}+\overbrace{\tfrac{1}{5} f\left (\tfrac{3}{5} \right)}^{\text{Area }4}+\overbrace{\tfrac{1}{5} f\left (\tfrac{4}{5} \right)}^{\text{Area }5} \end{align*}
$$

So the area of the first rectangle is the base, $\frac{1}{5}$, times the height, which is $f(0)$, and so on. So as we plug in our values, remember here that $f(x) = x^2 + 1$. We plug in all of our values into our function.

$$
\begin{align*}L_5 &= \tfrac{1}{5}((0)^2+1) +\tfrac{1}{5} \left (\left (\tfrac{1}{5} \right )^2+1\right)+\tfrac{1}{5} \left (\left (\tfrac{2}{5} \right )^2+1\right)+\tfrac{1}{5} \left (\left (\tfrac{3}{5} \right )^2+1\right)+\tfrac{1}{5} \left (\left (\tfrac{4}{5} \right )^2+1\right) \\ &= \tfrac{1}{5}(1)+\tfrac{1}{5}\left (\tfrac{26}{25}\right)+\tfrac{1}{5}\left (\tfrac{29}{25}\right)+\tfrac{1}{5}\left (\tfrac{34}{25}\right)+\tfrac{1}{5}\left (\tfrac{41}{25}\right) \\ &= \dfrac{155}{125} \\ &= 1.24 \end{align*}
$$

So this tells us that our first approximation using $5$ rectangles is $1.24$ units.

So we can see some things right away. If you look at the picture, it looks like our estimation is actually low.

![A graph of x^2+1 with 5 shaded rectangles using left endpoints.](../../../assets/cemc/calculus-and-vectors/02976906-ex3_3.png)

The area covered by our rectangles is smaller than the area of the region.

An area of $1.24$ is a lower bound for the area beneath the curve.

##### Approximation 2: Right rectangular approximation using $5$ rectangles $(R_5)$

Here, the $R$ stands for right. And again, the $5$ is telling us how many rectangles. So this process is similar, except for here to find the height of each rectangle, we're going to take the right side of the vertical strip for the height. In other words, the heights of the rectangles will be given by the function values at the right endpoints.

![A graph of x^2+1 with 5 shaded rectangles using right endpoints.](../../../assets/cemc/calculus-and-vectors/3ce26247-ex3_4.png)

So those right endpoints are as follows:

$$
\text{Right Endpoints } = \dfrac{1}{5},\dfrac{2}{5}, \dfrac{3}{5}, \dfrac{4}{5}, 1
$$

Now, note that $0$ is now excluded, because it's not the right endpoint of any interval.

Again, if we add up the areas of those $5$ rectangles, as you see here, we get

$\begin{aligned} R_5 &= \begin{aligned}[t]\dfrac{1}{5} f\left (\dfrac{1}{5} \right)+\dfrac{1}{5} f\left (\dfrac{2}{5} \right)+\dfrac{1}{5} f\left (\dfrac{3}{5} \right) +\dfrac{1}{5} f\left (\dfrac{4}{5} \right)+\dfrac{1}{5} f(1) \end{aligned} \\&= \dfrac{180}{125}\\&=1.44 \end{aligned}$

We get more information from this. It appears our estimation is too high.

The area covered by our rectangles is bigger than the area of the region.

An area of $1.44$ is an upper bound for the area beneath the curve.

So we're doing pretty well. We know at least that our region is trapped between $1.24$ and $1.44$.

##### Approximation 3: Midpoint rectangular approximation using $5$ rectangles $(M_5)$

So the last method we're going to look at for this is called the midpoint rectangular approximation, again, using $5$ rectangles. So now as you see in the picture, we're going to add an extra vertical line here at each midpoint of the subintervals.

![](../../../assets/cemc/calculus-and-vectors/6f752b33-ex3_5_verticallines.png)

$$
\text{Midpoints } = \dfrac{1}{10},\dfrac{3}{10}, \dfrac{5}{10}, \dfrac{7}{10}, \dfrac{9}{10}
$$

Now, we're going to let the height of the rectangles be determined by the function values at each of those midpoints of the subintervals. So here, again, in $(M_5)$, $M$ is telling us we're using midpoints. The $5$ is telling us we're using $5$ rectangles. And we're going to add up the areas of those rectangles.

$\begin{aligned} M_5 &= \begin{aligned}[t] \dfrac{1}{5} f \left (\dfrac{1}{10} \right) +\dfrac{1}{5} f \left (\dfrac{3}{10} \right) +\dfrac{1}{5} f \left (\dfrac{5}{10} \right) +\dfrac{1}{5} f \left (\dfrac{7}{10} \right) +\dfrac{1}{5} f \left (\dfrac{9}{10} \right) \end{aligned} \\ &=\dfrac{665}{500}\\&=1.33 \end{aligned}$

So this answer sits nicely in between $1.24$ and $1.44$—our left and right approximations, respectively.

The area covered by our rectangles is pretty close to the area of the region.

If you look at the picture, you may be able to convince yourself that the midpoint rectangular approximation is the best approximation of the three.

### Check Your Understanding A

#### Question—Version 1

Below is a rectangular approximation for the function $f(x)$ over $[-1,1]$.

![Approximating the area under a graph, described in detail below](../../../assets/cemc/calculus-and-vectors/05818a03-quiz-01-case-Rn.png)

**Image Description:** The rectangular approximation of the area under the curve $y=f(x)$ in the interval $[-1,1]$. The interval $[-1,1]$ is subdivided into four equal subintervals. For each of the four subintervals, a rectangle is constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the right endpoint of the subinterval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

Identify the rectangular approximation and the value of $n$:

<!-- -->

a.  $M_n$
b.  $L_n$
c.  $R_n$

??? success "Answer"

    The answer is c) $\mathrm{R}_n$ where $n=4$.

    **Feedback**

    The heights of the rectangles are determined by the function values at the right endpoints of the subintervals. Therefore we select $\mathrm{R}_n$.

    Since there are $4$ rectangles (or subintervals) in the approximation, we select $n=4$.

#### Question—Version 2

Below is a rectangular approximation for the function $f(x)$ over $[-1,1]$.

![Approximating the area under a graph, described in detail below](../../../assets/cemc/calculus-and-vectors/2ded554c-quiz-01-case-Mn.png)

**Image Description:** The rectangular approximation of the area under the curve $y=f(x)$ in the interval $[-1,1]$. The interval $[-1,1]$ is subdivided into six equal subintervals. For each of the four subintervals, a rectangle is constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the midpoint of the subinterval. The curve $y=f(x)$ passes through the midpoint of the top edge of each rectangle.

Identify the rectangular approximation and the value of $n$:

<!-- -->

a.  $M_n$
b.  $L_n$
c.  $R_n$

#### Answer—Version 2

The answer is a) $M_n$, where $n=6$.

#### Feedback—Version 2

The heights of the rectangles are determined by the function values at the midpoints of the subintervals. Therefore we select $\mathrm{M}_n$.

Since there are $6$ rectangles (or subintervals) in the approximation, we select $n=6$.

#### Question—Version 3

Below is a rectangular approximation for the function $f(x)$ over $[-1,1]$.

![Approximating the area under a graph, described in detail below](../../../assets/cemc/calculus-and-vectors/c2d65a08-quiz-01-case-Ln.png)

**Image Description:** The rectangular approximation of the area under the curve $y=f(x)$ in the interval $[-1,1]$. The interval $[-1,1]$ is subdivided into two equal subintervals. For each of the four subintervals, a rectangle is constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top left corner of each rectangle.

Identify the rectangular approximation and the value of $n$:

<!-- -->

a.  $L_n$
b.  $R_n$
c.  $M_n$

#### Answer—Version 3

The answer is a) $L_n$, where $n=2$

#### Feedback—Version 3

The heights of the rectangles are determined by the function values at the left endpoints of the subintervals. Therefore we select $\mathrm{L}_n$. Since there are 2 rectangles (or subintervals) in the approximation, we select $n=2$.

How accurate are these approximations?

Now we need to ask the following questions. First, how good are the approximations $L_5$, $R_5$, and $M_5$?

We can get some idea from the picture.

![A side by side comparaison of the left, right, and midpoint approximations with 5 subintervals.](../../../assets/cemc/calculus-and-vectors/1c41a2f6-ex3_5rec.png)

Second, how much better would the approximations be if we used $10$, $20$, or even $50$ rectangles instead of $5$?

In theory, we can calculate the left, right, and midpoint approximations for any number of rectangles. In practice, once the number of rectangles gets large, we'll probably need the help of technology to do the arithmetic.

So fix some number, say $n$. If we divide the interval $[0,1]$ into now $n$ equal subintervals, we can repeat the same process.

Well, our interval has length $1$. And we have $n$ equal subintervals. Divide the interval $[0,1]$ into $n$ equal subintervals of length $\dfrac{1-0}{n}=\dfrac{1}{n}$.

If we draw our vertical lines again at those divisions, this divides the region into $n$ vertical strips. Then approximate each strip by a rectangle.

Well, we can use our left approximation, or our right, or our midpoint. So here, if you look at the pictures, we're letting the computer do some work for us. And we can see exactly what those approximations look like. Here, we see $n = 10$. So $10$ subintervals of length $\frac{1}{10}$.

![](../../../assets/cemc/calculus-and-vectors/8bb09aa6-ex3_10rec.png)

Next, we see the left, right, and midpoint approximations for $n = 20$, each consisting of $20$ subintervals of length $\frac{1}{20}$.

![](../../../assets/cemc/calculus-and-vectors/44ce06d5-ex3_20rec.png)

Observe that as $n$ gets bigger, the approximation gets more accurate. What do we mean by that?

The difference between the area of the rectangles and the area under the curve is getting smaller and smaller as $n$ gets larger.

So this is some good evidence that well, if we want to get an exact value for the area, we want to look at these types of approximations, but let $n$ get bigger and bigger and go off to infinity. Thus, we might consider what happens as $n\to\infty$.

##### Table of values

So here's a little table of values, where we let the computer generate a bunch of other approximations for $L_n$, $R_n$, and $M_n$ for larger and larger $n$.

| $n$ | Length of Subinterval | $L_n$ | $R_n$ | $M_n$ |
| --- | --- | --- | --- | --- |
| $5$ | $0.2$ | $1.240000$ | $1.440000$ | $1.330000$ |
| $10$ | $0.1$ | $1.285000$ | $1.385000$ | $1.332500$ |
| $20$ | $0.05$ | $1.308750$ | $1.358750$ | $1.333125$ |
| $50$ | $0.02$ | $1.323400$ | $1.343400$ | $1.333300$ |
| $100$ | $0.1$ | $1.328350$ | $1.338350$ | $1.333325$ |
| $200$ | $0.005$ | $1.330838$ | $1.335838$ | $1.333331$ |
| $500$ | $0.002$ | $1.332334$ | $1.334334$ | $1.333333$ |
| $1000$ | $0.001$ | $1.332834$ | $1.333834$ | $1.333333$ |

So here, it looks like our left hand approximation starts at $1.24$, which we've seen, and goes to approximately $1.33$. Similarly, our right approximation started at $1.44$, and it looks like it's approaching, again, something around $1.33$. If we look at our midpoint approximation, it starts at $1.33$. And if we look down at $n = 1000$, it looks like it's converging to $1.3$ repeated.

So one thing to note just from this small amount of data is that all of our approximations seem to be approaching the same number.

A reason for this may be that as $n\to\infty$, the length of the subintervals $\to 0$.

Since the base of each rectangle is very small, we are adding up good approximations for the area under very small sections of the curve.

### Check Your Understanding B

#### Question—Version 1

When calculating $\mathrm{R}_3$ for $f(x)$ over $[1,8]$, what is the width of each rectangle in the approximation?

#### Answer—Version 1

The width is $\dfrac{7}{3}$.

#### Feedback—Version 1

We divide the interval $[1,8]$ into $3$ equal subintervals to find the width of each rectangle:

$$
\dfrac{(8-1)}{3}=\dfrac{7}{3}
$$

#### Question—Version 2

When calculating $M_3$ for $f(x)$ over the $[9,10]$, what is the width of each rectangle in the approximation?

#### Answer—Version 2

The width is $\dfrac{1}{3}$.

#### Feedback—Version 2

We divide the interval $[9,10]$ into $3$ equal subintervals to find the width of each rectangle:

$$
\dfrac{(10-9)}{3}=\dfrac{1}{3}
$$

#### Question—Version 3

When calculating $\mathrm{L}_4$ for $f(x)$ over $[3,7]$, what is the width of each rectangle in the approximation?

#### Answer—Version 3

The width is $1$.

#### Feedback—Version 3

We divide the interval $[3,7]$ into $4$ equal subintervals to find the width of each rectangle:

$$
\dfrac{(7-3)}{4}=1
$$

## Investigation

See the investigation in the side navigation.

## Lesson Part 4

### Recall

Recall from lesson part 3, where we were trying to find the area under the graph of $f(x)=x^2+1$ and above the $x$-axis on the interval $[0,1]$. We used left endpoint, right endpoint, and midpoint approximations. We obtained the following information:

| $n$ | Subinterval | $L_n$ | $R_n$ | $M_n$ |
| --- | --- | --- | --- | --- |
| $5$ | $0.2$ | $1.240000$ | $1.440000$ | $1.330000$ |
| $10$ | $0.1$ | $1.285000$ | $1.385000$ | $1.332500$ |
| $20$ | $0.05$ | $1.308750$ | $1.358750$ | $1.333125$ |
| $100$ | $0.1$ | $1.328350$ | $1.338350$ | $1.333325$ |
| $500$ | $0.002$ | $1.332334$ | $1.334334$ | $1.333333$ |
| $1000$ | $0.001$ | $1.332834$ | $1.333834$ | $1.333333$ |

![An animation showing each of the graph of x squared plus 1 with 5, 10, and 20 subintervals/rectangles comparing left, right, and midpoints.](../../../assets/cemc/calculus-and-vectors/305ecac4-5_10_20_rectangles_gif.gif)

So there's really two parts going on here. If we look at the graphs, as $n$ gets larger, it looks like the area covered by our approximating rectangles is getting closer and closer to the actual area under the curve. If we look at our numerical data, it's actually telling us what these rectangular approximations are, and it's hinting that the area under the curve is approximately 1.3 repeated. That is, it appears that our approximations for the area under the curve $f(x)=x^2+1$ over the interval $[0,1]$ are approaching $1.\overline{3}$.

So the last thing we want to do in this module is actually try and use formal limits to prove that the area under the curve is equal to $1.\overline{3}$, or $\frac{4}{3}$. Using limit calculations, we can determine the exact area under the curve.

### Examples

#### Example 4

For our final example, show that the rectangular approximation calculations for $f(x)=x^2+1$ on the interval $[0,1]$, using the right endpoints, converge to the value $\frac{4}{3}$.

??? success "Solution"

    We're just going to do it for one method. We're going to use the right endpoint method.

    Using our notation, this amounts to showing (for our $n$-th rectangular approximation)

    $$
    \lim_{n\to\infty} R_n = \dfrac{4}{3}
    $$

    It might not be clear how to even start this problem.

    First, we need a general formula for the $n^{th}$ approximation, $R_n$. So really we want this approximation written down as a function of $n$.

    So let's start our process. Begin by dividing the interval $[0,1]$ into $n$ equal subintervals of length $\frac{1-0}{n}=\frac{1}{n}$.

    We will label the important points on the $x$-axis as follows:

    Well, $x_0$ is our left endpoint, which is $0$. And $x_1$ is going to be $\frac{1}{n}$ to the right of $x_0$, so $x_1$ is equal to $\frac{1}{n}$. And so on, we get $x_2$ equal $\frac{2}{n}$, $x_k$ is equal to $\frac{k}{n}$, all the way down to $x_n$ which is the right endpoint, which is equal to $1$. This is shown as

    ![A generalized number line of the interval 0,1.](../../../assets/cemc/calculus-and-vectors/496d28b7-numberline.png)

    The $n$ intervals $[x_0,x_1],[x_1,x_2],\ldots,[x_{n-1},x_n]$ form the bases for the $n$ rectangles in the approximation.

    Thus, each rectangle has base $\frac{1}{n}$.

    The height of a particular rectangle is determined by the function value at the right endpoint of the interval.

    So for the area of the first rectangle, well, we use the right endpoint of the first interval, which is $x_1$. So the height is $f(x_1)$. And of course, the base is $\frac{1}{n}$. So you can see the area of the first rectangle is the product of these two values

    $$
    \text{Area of } 1^{st} \text{ rectangle}: \underbrace{f\left(x_1\right)}_{\text{height}} \times \underbrace{\left ( \dfrac{1}{n} \right)}_{\text{base}} = f \left (\dfrac{1}{n} \right ) \times \left ( \dfrac{1}{n}\right ) \\ \vdots
    $$

    For the $k$-th rectangle, we get the same formula but now we're using $x_k$, which is $\frac{k}{n}$.

    $$
    \text{Area of } k^{th} \text{ rectangle}: \underbrace{f\left(x_k\right)}_{\text{height}} \times \underbrace{\left ( \dfrac{1}{n} \right)}_{\text{base}} = f \left (\dfrac{k}{n} \right ) \times \left ( \dfrac{1}{n}\right ) \\ \vdots
    $$

    And for the $n$-th rectangle, we're now using $x_n$, which is $1$. This is summarized as follows:

    $$
    \text{Area of } n^{th} \text{ rectangle}: \underbrace{f\left(x_n\right)}_{\text{height}} \times \underbrace{\left ( \dfrac{1}{n} \right)}_{\text{base}} = f \left (1 \right ) \times \left ( \dfrac{1}{n}\right )
    $$

    So now that we have a formula for the areas of our rectangles, we can add up all the areas and get a formula for $R_n$. We're adding up these $n$ quantities we've already computed to get $R_n$. So our rectangular approximation is the following sum:

    $R_{n} = \dfrac{1}{n}~f\left(\dfrac{1}{n}\right) +\cdots + \dfrac{1}{n}~f\left(\dfrac{k}{n}\right) + \cdots + \dfrac{1}{n}~f\left(1\right)$

    So now the game is just simplification. Can we get this into a form that we recognize so that we can take a limit as $n$ goes to infinity?

    So each term has a common factor of $\frac{1}{n}$ so we pull it out.

    $\scriptsize{ \dfrac{1}{n}~f\left(\dfrac{1}{n}\right) +\cdots + \dfrac{1}{n}~f\left(\dfrac{k}{n}\right) + \cdots + \dfrac{1}{n}~f\left(1\right) = \dfrac{1}{n} \left[ f\left(\dfrac{1}{n}\right)+ \cdots + f\left(\dfrac{k}{n}\right) + \cdots +f\left(\dfrac{n}{n}\right)\right]}$

    And now we're left with $f$ applied to a bunch of numbers. Well, remember that our function $f$ is just $x^2 + 1$. So $f\left(\frac{1}{n}\right)$ is $\frac{1}{n}^2 + 1$, and so on down the line.

    $\scriptsize{ \dfrac{1}{n} \left[ f\left(\dfrac{1}{n}\right)+ \cdots + f\left(\dfrac{k}{n}\right) + \cdots +f\left(\dfrac{n}{n}\right)\right] = \dfrac{1}{n} \left[ \left(\left(\dfrac{1}{n}\right)^{2} + 1\right) + \cdots + \left(\left(\dfrac{k}{n}\right)^{2} +1\right) + \cdots + \left(\left(\dfrac{n}{n}\right)^{2} +1\right)\right]}$

    So now doing some simplification, we're grouping like terms here. We group the $n$ many $1$'s together and all of the squares together.

    $\scriptsize{\dfrac{1}{n} \left[ \left(\left(\dfrac{1}{n}\right)^{2} + 1\right) + \cdots + \left(\left(\dfrac{k}{n}\right)^{2} +1\right) + \cdots + \left(\left(\dfrac{n}{n}\right)^{2} +1\right)\right] = \dfrac{1}{n} \left[\dfrac{1^{2}}{n^{2}} + \cdots + \dfrac{n^{2}}{n^{2}} + \underbrace{(1+\cdots + 1)}_{n\text{ times}} \right]}$

    So we can put the terms $1^2$, $2^2$, all the way to $n^2$, over a common denominator of $n^2$.

    $\dfrac{1}{n} \left[\dfrac{1^{2}}{n^{2}} + \cdots + \dfrac{n^{2}}{n^{2}} + \underbrace{(1+\cdots + 1)}_{n\text{ times}} \right] = \dfrac{1}{n} \left[\dfrac{1^{2} + \cdots + n^{2}}{n^{2}} + n \right]$

    And finally, if we multiply through by the fraction $\dfrac{1}{n}$, we get the following result.

    $\dfrac{1}{n} \left[\dfrac{1^{2} + \cdots + n^{2}}{n^{2}} + n \right] = \dfrac{1^{2} + \cdots + n^{2}}{n^{3}} + 1$

    So we have $R_n= \dfrac{1^{2} + \cdots + n^{2}}{n^{3}} + 1$.

    So this was a pretty good start, but it's not clear what the limit of this expression is going to be. So to finish this off we actually need to use a numerical fact that you may or may not be familiar with.

    **Question:** What is the sum of the integers from $1$ to $n$?

    You may be familiar with the formula due to Gauss for adding the integers from $1$ to $n$. If we're trying to calculate $1 + 2$ all the way up to $n$, then we get

    $$
    1+2+\cdots+n=\dfrac{n(n+1)}{2}
    $$

    There is a similar formula for summing the squares of the integers (which is what's relevant to us in our expression):

    $$
    1^2+2^2+\cdots + n^2 = \dfrac{n(n+1)(2n+1)}{6}
    $$

    These formulas are worth remembering!

    $$
    1^2+2^2+\cdots + n^2 = \dfrac{n(n+1)(2n+1)}{6}
    $$

    If we plug this formula into our expression for $R_{n}$, we get some nice simplification. We see that the factor of $n$ in the numerator of this fraction cancels with one of the factors of $n$ in $n^3$ in the denominator of the fraction.

    $$
    \begin{align*}R_{n}&= \dfrac{1^{2} + \cdots + n^{2}}{n^{3}} + 1\\ &= \dfrac{1}{n^3} \left (\dfrac{n(n+1)(2n+1)}{6} \right)+1 \\ & = \dfrac{(n+1)(2n+1)}{6n^2}+1\\ & = \dfrac{2n^2+3n+1}{6n^2}+1\end{align*}
    $$

    So now we have a formula for rn and we can start talking about the limit. But before we do that, we can check our work.

    We already have a value for $R_5$ which we computed earlier on. So let's plug in $n = 5$ to this formula and see if we get our answer out.

    $R_5 = \dfrac{2(5)^2+3(5)+1}{6(5)^2}+1=\dfrac{66}{150}+1=1.44$

    You can see, if we plug in $n = 5$, we get $1.44$ out of our formula. And if you check back to our original approximation that we did by hand, we got exactly $1.44$.

    You can check another one if you plug in $n=10$.

    $R_{10} = \dfrac{2(10)^2+3(10)+1}{6(10)^2}+1=\dfrac{231}{600}+1=1.385$

    Now, the computer generated that for us. We didn't do it by hand. But notice that that matches the number we got for $R_{10}$. This is one way of checking that our formula makes sense.

    What happens to $R_n$ as $n$ goes to infinity? We need to take the limit of our function as $n$ goes to infinity.

    $$
    R_n=\dfrac{2n^2+3n+1}{6n^2}+1
    $$

    So if we tackle the fraction in $R_n$, we see that as $n$ gets large, the term $2n^2$ in the numerator will dominate the other two terms, and the term in the denominator, $6n^2$, is alone. So in the limit as $n$ goes to infinity, we get a ratio of $\dfrac{2}{6}$, or $\dfrac{1}{3}$.

    $\displaystyle\lim_{n\to\infty} \dfrac{2n^2+3n+1}{6n^2}$$= \dfrac{2}{6}=\dfrac{1}{3}$

    So finally we can take the limit as $n$ goes to infinity of $R_n$. Thus, we have

    $$
    \lim_{n\to\infty} R_n = \lim_{n\to\infty} \left [\dfrac{2n^2+3n+1}{6n^2}+1\right ]=\dfrac{1}{3}+1=\dfrac{4}{3}
    $$

    as required (our predicted value).

    **Exercise:** Using a similar argument, show that $\displaystyle \lim_{n\rightarrow\infty} L_{n} = \lim_{n\rightarrow\infty} M_n = \frac{4}{3}$ as well.

### Check Your Understanding C

#### Question—Version 1

Calculate $\mathrm{L}_2$ for $f(x)=2 x+8$ over $[-4,-3]$.

#### Answer—Version 1

$\mathrm{L}_2=0.5$

#### Feedback—Version 1

$\mathrm{L}_2$ is the rectangular approximation using $2$ rectangles, where the heights of the rectangles are determined by the function values at the left endpoints of the subintervals.

The lengths of the $2$ subintervals (or widths of the $2$ rectangles) are

$$
\dfrac{(-3)-(-4)}{2}=0.5
$$

Therefore the subintervals are

$$
[-4,-3.5],[-3.5,-3]
$$

The heights of the rectangles are

$$
\begin{align*} f(-4)&=2(-4)+8=0 \\ f(-3.5)&=2(-3.5)+8=1 \end{align*}
$$

Therefore

$$
\mathrm{L}_2=(0.5)(0)+(0.5)(1)=0.5
$$

![Calculating the area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/ed4e8af1-quiz-03-case-Ln.png)

**Image description:** The interval $[-4,-3]$ is subdivided into $3$ subintervals. For each subinterval, rectangles are constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top left corner of each rectangle.

#### Question—Version 2

Calculate $\mathrm{R}_4$ for $f(x)=2 x+10$ over $[-5,-3]$.

#### Answer—Version 2

$\mathrm{R}_4=5$

#### Feedback—Version 2

$\mathrm{R}_4$ is the rectangular approximation using 4 rectangles, where the heights of the rectangles are determined by the function values at the right endpoints of the subintervals.

The lengths of the 4 subintervals (or widths of the 4 rectangles) are

$$
\dfrac{(-3)-(-5)}{4}=0.5
$$

Therefore the subintervals are

$$
[-5,-4.5],[-4.5,-4],[-4,-3.5],[-3.5,-3]
$$

The heights of the rectangles are

$$
\begin{align*} f(-4.5) &=2(-4.5)+10=1 \\ f(-4) &=2(-4)+10=2 \\ f(-3.5) &=2(-3.5)+10=3 \\ f(-3) &=2(-3)+10=4 \end{align*}
$$

Therefore

$$
\mathrm{R}_4=(0.5)(1)+(0.5)(2)+(0.5)(3)+(0.5)(4)=5
$$

![Calculating the area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/7a77c9da-quiz-03-case-Rn.png)

**Image description:** The interval$[-5,-3]$ is subdivided into ‌$4$ subintervals. For each subinterval, rectangles are constructed with one side lying on the subinterval and height corresponding to the value of ‌$f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

### Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |
| Lesson Part 4: Check Your Understanding C | Question 03 |

## Review

### Question 01—Version 1

Below is a rectangular approximation for the function $f(x)$ over $[-1,1]$.

![Approximating the area under a graph, described in detail below](../../../assets/cemc/calculus-and-vectors/05818a03-quiz-01-case-Rn.png)

**Image Description:** The rectangular approximation of the area under the curve $y=f(x)$ in the interval $[-1,1]$. The interval $[-1,1]$ is subdivided into four equal subintervals. For each of the four subintervals, a rectangle is constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the right endpoint of the subinterval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

Identify the rectangular approximation and the value of $n$:

<!-- -->

a.  $M_n$
b.  $L_n$
c.  $R_n$

#### Answer—Version 1

The answer is c) $\mathrm{R}_n$ where $n=4$.

#### Feedback—Version 1

The heights of the rectangles are determined by the function values at the right endpoints of the subintervals. Therefore we select $\mathrm{R}_n$.

Since there are $4$ rectangles (or subintervals) in the approximation, we select $n=4$.

### Question 01—Version 2

Below is a rectangular approximation for the function $f(x)$ over $[-1,1]$.

![Approximating the area under a graph, described in detail below](../../../assets/cemc/calculus-and-vectors/2ded554c-quiz-01-case-Mn.png)

**Image Description:** The rectangular approximation of the area under the curve $y=f(x)$ in the interval $[-1,1]$. The interval $[-1,1]$ is subdivided into six equal subintervals. For each of the four subintervals, a rectangle is constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the midpoint of the subinterval. The curve $y=f(x)$ passes through the midpoint of the top edge of each rectangle.

Identify the rectangular approximation and the value of $n$:

<!-- -->

a.  $M_n$
b.  $L_n$
c.  $R_n$

#### Answer—Version 2

The answer is a) $M_n$, where $n=6$.

#### Feedback—Version 2

The heights of the rectangles are determined by the function values at the midpoints of the subintervals. Therefore we select $\mathrm{M}_n$.

Since there are $6$ rectangles (or subintervals) in the approximation, we select $n=6$.

### Question 01—Version 3

Below is a rectangular approximation for the function $f(x)$ over $[-1,1]$.

![Approximating the area under a graph, described in detail below](../../../assets/cemc/calculus-and-vectors/c2d65a08-quiz-01-case-Ln.png)

**Image Description:** The rectangular approximation of the area under the curve $y=f(x)$ in the interval $[-1,1]$. The interval $[-1,1]$ is subdivided into two equal subintervals. For each of the four subintervals, a rectangle is constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top left corner of each rectangle.

Identify the rectangular approximation and the value of $n$:

<!-- -->

a.  $L_n$
b.  $R_n$
c.  $M_n$

#### Answer—Version 3

The answer is a) $L_n$, where $n=2$

#### Feedback—Version 3

The heights of the rectangles are determined by the function values at the left endpoints of the subintervals. Therefore we select $\mathrm{L}_n$. Since there are 2 rectangles (or subintervals) in the approximation, we select $n=2$.

### Question 02—Version 1

When calculating $\mathrm{R}_3$ for $f(x)$ over $[1,8]$, what is the width of each rectangle in the approximation?

#### Answer—Version 1

The width is $\dfrac{7}{3}$.

#### Feedback—Version 1

We divide the interval $[1,8]$ into $3$ equal subintervals to find the width of each rectangle:

$$
\dfrac{(8-1)}{3}=\dfrac{7}{3}
$$

### Question 02—Version 2

When calculating $M_3$ for $f(x)$ over the $[9,10]$, what is the width of each rectangle in the approximation?

#### Answer—Version 2

The width is $\dfrac{1}{3}$.

#### Feedback—Version 2

We divide the interval $[9,10]$ into $3$ equal subintervals to find the width of each rectangle:

$$
\dfrac{(10-9)}{3}=\dfrac{1}{3}
$$

### Question 02—Version 3

When calculating $\mathrm{L}_4$ for $f(x)$ over $[3,7]$, what is the width of each rectangle in the approximation?

#### Answer—Version 3

The width is $1$.

#### Feedback—Version 3

We divide the interval $[3,7]$ into $4$ equal subintervals to find the width of each rectangle:

$$
\dfrac{(7-3)}{4}=1
$$

### Question 03—Version 1

Calculate $\mathrm{L}_2$ for $f(x)=2 x+8$ over $[-4,-3]$.

#### Answer—Version 1

$\mathrm{L}_2=0.5$

#### Feedback—Version 1

$\mathrm{L}_2$ is the rectangular approximation using $2$ rectangles, where the heights of the rectangles are determined by the function values at the left endpoints of the subintervals.

The lengths of the $2$ subintervals (or widths of the $2$ rectangles) are

$$
\dfrac{(-3)-(-4)}{2}=0.5
$$

Therefore the subintervals are

$$
[-4,-3.5],[-3.5,-3]
$$

The heights of the rectangles are

$$
\begin{align*} f(-4)&=2(-4)+8=0 \\ f(-3.5)&=2(-3.5)+8=1 \end{align*}
$$

Therefore

$$
\mathrm{L}_2=(0.5)(0)+(0.5)(1)=0.5
$$

![Calculating the area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/ed4e8af1-quiz-03-case-Ln.png)

**Image description:** The interval $[-4,-3]$ is subdivided into $3$ subintervals. For each subinterval, rectangles are constructed with one side lying on the subinterval and height corresponding to the value of $f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top left corner of each rectangle.

### Question 03—Version 2

Calculate $\mathrm{R}_4$ for $f(x)=2 x+10$ over $[-5,-3]$.

#### Answer—Version 2

$\mathrm{R}_4=5$

#### Feedback—Version 2

$\mathrm{R}_4$ is the rectangular approximation using 4 rectangles, where the heights of the rectangles are determined by the function values at the right endpoints of the subintervals.

The lengths of the 4 subintervals (or widths of the 4 rectangles) are

$$
\dfrac{(-3)-(-5)}{4}=0.5
$$

Therefore the subintervals are

$$
[-5,-4.5],[-4.5,-4],[-4,-3.5],[-3.5,-3]
$$

The heights of the rectangles are

$$
\begin{align*} f(-4.5) &=2(-4.5)+10=1 \\ f(-4) &=2(-4)+10=2 \\ f(-3.5) &=2(-3.5)+10=3 \\ f(-3) &=2(-3)+10=4 \end{align*}
$$

Therefore

$$
\mathrm{R}_4=(0.5)(1)+(0.5)(2)+(0.5)(3)+(0.5)(4)=5
$$

![Calculating the area under a curve, described in detail below.](../../../assets/cemc/calculus-and-vectors/7a77c9da-quiz-03-case-Rn.png)

**Image description:** The interval$[-5,-3]$ is subdivided into ‌$4$ subintervals. For each subinterval, rectangles are constructed with one side lying on the subinterval and height corresponding to the value of ‌$f(x)$ at the left endpoint of the subinterval. The curve $y=f(x)$ passes through the top right corner of each rectangle.

## Exercises

1.  <!-- -->

    a.  Calculate the rectangular approximations $R_1$, $R_2$, and $R_4$ for $f(x) = 2x - 1$ over the interval $[1, 5]$.
    b.  Calculate the exact value of the area under $f(x) = 2x - 1$ over the interval $[1, 5]$ by sketching the function. Compare this answer to your approximations from a).

2.  <!-- -->

    a.  Calculate the rectangular approximations $L_1$, $L_3$, and $L_6$ for $f(x) = 3x + 4$ over the interval $[-1, 2]$.
    b.  Calculate the exact value of the area under $f(x) = 3x + 4$ over the interval $[-1, 2]$ by sketching the function. Compare this answer to your approximations from a).

3.  Sketch the region below the function $f(x) = 1 - x^3$ over the interval $[0, 1]$. Sketch graphical interpretations of the rectangular approximations $L_5$, $R_5$, and $M_5$, and explain which approximation is a lower bound, which is an upper bound, and which is the best approximation of the area of the region.

4.  Calculate the following rectangular approximations and, using a sketch, determine whether it is an upper bound for the area, a lower bound for the area, or neither.

    <!-- -->

    a.  $R_4$ for $f(x) = x^2$ over $[0, 1]$
    b.  $M_4$ for $f(x) = 1 - x^2$ over $[0, 1]$

5.  Calculate the following rectangular approximations and, using a sketch, determine whether it is an upper bound for the area, a lower bound for the area, or neither.

    <!-- -->

    a.  $M_4$ for $f(x) = e^x$ over $[-1, 1]$
    b.  $L_6$ for $f(x) = e^{-x}$ over $[0, 1]$

6.  <!-- -->

    a.  Suppose that a cyclist is riding on a straight road and the velocity of the bike at various times is recorded in the following table:

        |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- |
        | $t$ (in hours) | $0$ | $0.4$ | $0.8$ | $1.2$ | $1.6$ | $2.0$ |
        | $v(t)$ (in km/h) | $20$ | $18$ | $15$ | $19$ | $18$ | $14$ |

        Calculate $L_5$ for $v(t)$ over $[0, 2]$ and explain its physical meaning.

    b.  A group takes a road trip from Kelowna to Radium Hot Springs, $451$ km away according to their map. To pass the time, the passengers note the speed of the car every few minutes using the odometer, and find that the velocity of the car, in km/h at time $t$, in hours, can be approximated by the following continuous curve: ![v(0)=95, v(.5)=86, v(1)=90, v(1.5)=94, v(2.5)=88, v(3.25)=84, v(4)=91, v(4.5)=97, v(5)=90) approx](../../../assets/cemc/calculus-and-vectors/a388c538-exercise6b.png)\
        Approximate $R_{10}$ and $L_{10}$ of $v(t)$ over $[0, 5]$ and interpret their meaning physically.

7.  Let $f(x) = x$ and consider the interval $[0, 1].$

    <!-- -->

    a.  Calculate $R_4$ for $f(x)$ over $[0, 1].$
    b.  Write $R_n$ as a function of $n$.
    c.  Find $\displaystyle \lim_{n \rightarrow \infty} R_n$.
    d.  Can you explain your answer from part c) using the formula for the area of a particular triangle?

8.  Let $f(x) = x^2$ and consider the interval $[0, 1].$

    <!-- -->

    a.  Calculate $L_5$ and $R_5$ for $f(x)$ over $[0, 1].$
    b.  Write $L_n$ and $R_n$ as a function of $n$.
    c.  Find $\displaystyle \lim_{n \rightarrow \infty} L_n$ and $\displaystyle \lim_{n \rightarrow \infty} R_n$.

??? success "Answers"

    1.  <!-- -->

        a.  $R_1 = 36$, $R_2 = 28$, and $R_4 = 24$
        b.  $20$; the approximations get more accurate as $n$ gets larger.

    2.  <!-- -->

        a.  Using $L_1$: the area is $3$\
            Using $L_3$: the area is $12$\
            Using $L_6$: the area is $14.25$
        b.  $16.5$; the approximations get more accurate as $n$ gets larger.

    3.  $L_5$ is an upper bound; $R_5$ is a lower bound; $M_5$ is the best approximation.

    4.  <!-- -->

        a.  $\dfrac{15}{32} = 0.46875$; upper bound.
        b.  $\dfrac{172}{256} = 0.671875$; it is not clear from a sketch whether it is an upper/lower bound.

    5.  <!-- -->

        a.  $\frac{1}{2}\left( e^{\frac{-3}{4}} + e^{\frac{-1}{4}} + e^{\frac{1}{4}} + e^{\frac{3}{4}} \right) \approx 2.326096385$; not clear from a sketch whether it is upper or lower bound.
        b.  $\dfrac{1}{6}\left( 1 + \dfrac{1}{e^{\frac{1}{6}}} + \dfrac{1}{e^{\frac{1}{3}}} + \dfrac{1}{e^{\frac{1}{2}}} + \dfrac{1}{e^{\frac{2}{3}}} + \dfrac{1}{e^{\frac{5}{6}}} \right) \approx 0.6862598371$; upper bound

    6.  <!-- -->

        a.  Approximately $36$ km.
        b.  $L_{10} \approx 452.75$, $R_{10} \approx 450.25$; these represent total distance travelled by the car over the trip.

    7.  <!-- -->

        a.  $\frac{10}{16} = 0.625$
        b.  $\dfrac{n + 1}{2n}$
        c.  $\displaystyle \lim_{n \rightarrow \infty} R_n = \frac{1}{2}$
        d.  $\frac{1}{2}bh = \frac{1}{2}(1)(1) = \frac{1}{2}$

    8.  <!-- -->

        a.  $R_5 = \frac{11}{25} = 0.44$ and $L_5 = \frac{6}{25} = 0.24$
        b.  $R_n = \dfrac{2n^2 + 3n + 1}{6n^2}$ and $L_n = \dfrac{2n^2 - 3n + 1}{6n^2}$
        c.  $\displaystyle \lim_{n \rightarrow \infty} R_n = \tfrac{1}{3}$ and $\displaystyle \lim_{n \rightarrow \infty} L_n = \tfrac{1}{3}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  **For $L_1$:** Since $n = 1$, we are using a single rectangle in our approximation, so there is one "subinterval" of length $\dfrac{2 - (-1)}{1} = 3$; that is, the interval $[-1, 2]$ itself. As $L_1$ is being computed, the height of the rectangle is determined by the function value at the left endpoint, $x = -1$. Calculating,

            $$
            L_1 = \left(3\right)\big(f \left( -1 \right)\big) = 3 \left[ 3(-1) + 4 \right] = 3(1) = 3
            $$

            **For $L_3$:** Since $n = 3$, we are using three rectangles in our approximation. We divide the interval $[-1, 2]$ into three equal subintervals of length $\dfrac{2 - (-1)}{3} = 1$; namely, the intervals $[-1, 0]$, $[0, 1]$, and $[1, 2]$. The heights of the rectangles are determined by the function values at the left endpoints, $x = -1$, $0$, and $1$. This gives

            $$
            L_3 = (1)\big(f \left( -1 \right)\big) + (1)\big(f \left( 0 \right)\big) + (1)\big(f \left( 1 \right)\big) = 1 + 4 + 7 = 12
            $$

            **For $L_6$:** Since $n = 6$, we are using six rectangles in our approximation. We divide the interval $[-1, 2]$ into six equal subintervals of length $\dfrac{2 - (-1)}{6} = \dfrac{1}{2}$; namely, the intervals $\left[ -1, -\frac{1}{2} \right]$, $\left[ -\frac{1}{2}, 0 \right]$, $\left[ 0, \frac{1}{2} \right]$, $\left[ \frac{1}{2}, 1 \right]$, $\left[ 1, \frac{3}{2} \right]$, and $\left[ \frac{3}{2}, 2 \right]$. The heights of the rectangles are determined by the function values at the left endpoints, $x = -1$, $-\frac{1}{2}$, $0$, $\frac{1}{2}$, $1$, and $\frac{3}{2}$. This gives

            $$
            \begin{align*} L_6 &= \begin{aligned}[t] \left(\dfrac{1}{2}\right)\big(f\left(-1\right)\big) + \left(\dfrac{1}{2}\right)\left(f\left(-\frac{1}{2}\right)\right) + \left(\dfrac{1}{2}\right)\big(f\left(0\right)\big) + \left(\dfrac{1}{2}\right)\left(f\left(\frac{1}{2}\right)\right) \\ + \left(\dfrac{1}{2}\right)\big(f\left(1\right)\big) + \left(\dfrac{1}{2}\right)\left(f\left(\frac{3}{2}\right)\right) \end{aligned} \\ &= \dfrac{1}{2} \left[ f\left(-1\right) + f\left(-\frac{1}{2}\right) + f\left(0\right) + f\left(\frac{1}{2}\right) + f\left(1\right) + f\left(\frac{3}{2}\right) \right] \\ &= \dfrac{1}{2} \left[ 1 + 2.5 + 4 + 5.5 + 7 + 8.5 \right] \\ &= \dfrac{1}{2} \left( 28.5 \right) \\ &= 14.25 \end{align*}
            $$

        b.  The exact value of the integral is $16.5$ so the approximations in part a) are becoming more and more accurate as $n$ gets larger.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $n=4$ we are dividing the interval $\left[0,1\right]$ into $4$ equal subintervals of length $\frac{1-0}{4} = \frac{1}{4}$. Therefore the subintervals are $\left[0,\frac{1}{4}\right],\left[\frac{1}{4}, \frac{1}{2}\right], \left[\frac{1}{2}, \frac{3}{4}\right]$ and $\left[\frac{3}{4}, 1\right]$.

            Since we are computing $R_{4}$, the heights of the $4$ rectangles will be determined by the function values at the right endpoints of the subintervals: $\frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$.

            $$
            \begin{align*} R_{4} &= \frac{1}{4} \cdot f\left(\frac{1}{4}\right)+\frac{1}{4} \cdot f\left(\frac{1}{2}\right)+\frac{1}{4} \cdot f\left(\frac{3}{4}\right)+\frac{1}{4} \cdot f\left(1\right) \\ & = \frac{1}{4} \left[ \left(\frac{1}{4}\right)^{2} +\left(\frac{1}{2}\right)^{2}+\left(\frac{3}{4}\right)^{2}+\left(1\right)^{2}\right] \\ & = \frac{1}{4} \left[ \frac{1}{16} + \frac{1}{4} + \frac{9}{16} + 1 \right] \\ &= \frac{1}{4}\left[\frac{30}{16}\right] \\ & = \frac{15}{32}= 0.46875 \end{align*}
            $$

            From a sketch, it is clear that each rectangle has a *larger* area than the vertical strip it is approximating, and so this is an upper bound for the area under the curve $f(x) = x^{2}$ over $\left[0,1\right]$.

        b.  Since $n=4$ we are dividing the interval $\left[0,1\right]$ into $4$ equal subintervals of length $\frac{1-0}{4} = \frac{1}{4}$. Therefore the subintervals are $\left[0,\frac{1}{4}\right],\left[\frac{1}{4}, \frac{1}{2}\right], \left[\frac{1}{2}, \frac{3}{4}\right]$ and $\left[\frac{3}{4}, 1\right]$.

            Since we are computing $M_{4}$, the heights of the $4$ rectangles will be determined by the function values at the midpoints of the subintervals: $\frac{1}{8}, \frac{3}{8}, \frac{5}{8}, \frac{7}{8}$.

            $$
            \begin{align*} M_{4} &= \frac{1}{4} \cdot f\left(\frac{1}{8}\right)+\frac{1}{4} \cdot f\left(\frac{3}{8}\right)+\frac{1}{4} \cdot f\left(\frac{5}{8}\right)+\frac{1}{4} \cdot f\left(\frac{7}{8}\right) \\ & = \frac{1}{4} \left[ 1-\left(\frac{1}{8}\right)^{2} +1-\left(\frac{3}{8}\right)^{2}+1-\left(\frac{5}{8}\right)^{2}+1-\left(\frac{7}{8}\right)^{2}\right] \\ & = \frac{1}{4} \left[ 4 - \frac{1+9+25+49}{64}\right] \\ &= \frac{1}{4}\left[\frac{172}{64}\right] = \frac{172}{256} = 0.671875 \end{align*}
            $$

            It is not clear from a sketch that this is an upper or lower bound for the area under $f(x)=1-x^{2}$ over $[0,1]$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The width of each rectangle in $L_5$ is $\frac{2 - 0}{5} = 0.4$. The heights of the $5$ rectangles are taken to be the velocities at the left endpoints of each of the $5$ time intervals: $[0, 0.4]$, $[0.4, 0.8]$, $[0.8, 1.2]$, $[1.2, 1.6]$, and $[1.6, 2.0]$. From the table of values, we calculate:

            $$
            \begin{align*} L_5 &= v(0) \cdot (0.4) + v(1) \cdot (0.4) + v(2) \cdot (0.4) + v(3) \cdot (0.4) + v(4) \cdot (0.4) \\ &= (0.4)(20 + 18 + 15 + 19 + 18) \\ &= (0.4)(90) \\ &= 36 \end{align*}
            $$

            This value approximates the total distance travelled by the cyclist over the two hour period. The approximation is $36$ km.

        b.  Since we are asked to compute $L_{10}$ and $R_{10}$, we will be using $10$ rectangles in our approximations, and subintervals of $\frac{5 - 0}{10} = 0.5$ hours. First, we will use the graph of $v(t)$ to estimate the velocities of the endpoints of these subintervals:

            |   |   |   |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            | $t$ (in hours) | $0$ | $0.5$ | $1$ | $1.5$ | $2$ | $2.5$ | $3$ | $3.5$ | $4$ | $4.5$ | $5$ |
            | $v(t)$ (in km/h) | $95$ | $86$ | $90$ | $94$ | $93$ | $89$ | $85$ | $85.5$ | $91$ | $97$ | $90$ |

            This gives the following approximations:

            $$
            \begin{align*} L_{10} &= 95(0.5) + 86(0.5) + 90(0.5) + \cdots + 91(0.5) + 97(0.5) \\ &= \left( 95 + 86 + 90 + \cdots + 91 + 97 \right)(0.5) \\ &= \left( 905.5 \right)(0.5) \\ &= 452.75 \end{align*}
            $$

            $$
            \begin{align*} R_{10} &= 86(0.5) + 90(0.5) + \cdots + 91(0.5) + 97(0.5) + 90(0.5) \\ &= \left( 86 + 90 + \cdots + 91 + 97 + 90 \right)(0.5) \\ &= \left( 900.5 \right)(0.5) \\ &= 450.25 \end{align*}
            $$

            Each of these quantities can be used to approximate the total distance travelled by the car during the $5$ hour trip. Note that each of these estimates are very close to the distance claimed on the map ($451$ km).

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Since $n=5$ we are dividing the interval $[0,1]$ into $4$ equal subintervals of length $\frac{1-0}{5} = \frac{1}{5}$: $\left[0,\frac{1}{5}\right]$, $\left[\frac{1}{5}, \frac{2}{5}\right]$, $\left[\frac{2}{5}, \frac{3}{5}\right]$, $\left[\frac{3}{5}, \frac{4}{5}\right]$, and $\left[\frac{4}{5}, 1\right]$. We have

            $$
            \begin{align*} R_{5} &= \frac{1}{5} \cdot f\left(\frac{1}{5}\right) + \frac{1}{5} \cdot f\left(\frac{2}{5}\right)+ \frac{1}{5} \cdot f\left(\frac{3}{5}\right)+ \frac{1}{5} \cdot f\left(\frac{4}{5}\right)+\frac{1}{5} \cdot f\left(1\right) \\ &= \frac{1}{5} \left[\left(\frac{1}{5}\right)^2 + \left(\frac{2}{5}\right)^2 + \left(\frac{3}{5}\right)^2 + \left(\frac{4}{5}\right)^2 + \left(1\right)^2 \right] \\ &= \frac{1}{5} \cdot \frac{55}{25} = \frac{11}{25} =0.44 \end{align*}
            $$

            and

            $$
            \begin{align*} L_{5} &= \frac{1}{5} \cdot f\left(0\right) + \frac{1}{5} \cdot f\left(\frac{1}{5}\right)+ \frac{1}{5} \cdot f\left(\frac{2}{5}\right)+ \frac{1}{5} \cdot f\left(\frac{3}{5}\right)+\frac{1}{5} \cdot f\left(\frac{4}{5}\right) \\ &= \frac{1}{5} \left[ \left(0\right)^2+ \left( \frac{1}{5} \right)^2 + \left( \frac{2}{5} \right)^2 + \left( \frac{3}{5} \right)^2 + \left( \frac{4}{5} \right)^2 \right] \\ &= \frac{1}{5} \cdot \frac{30}{25} = \frac{6}{25} = 0.24 \end{align*}
            $$

        b.  Divide the interval $\left[0,1\right]$ into $n$ equal subintervals of length $\frac{1-0}{n} = \frac{1}{n}$ so that the intervals are as follows: $\left[0,\frac{1}{n}\right], \left[\frac{1}{n},\frac{2}{n}\right], \left[\frac{2}{n},\frac{3}{n}\right],\ldots,\left[\frac{k-1}{n}, \frac{k}{n}\right], \ldots, \left[\frac{n-1}{n}, 1\right]$. Then,

            $$
            \begin{align*} R_{n} & = \frac{1}{n} \cdot f\left(\frac{1}{n}\right) + \frac{1}{n} \cdot f\left(\frac{2}{n}\right) + \cdots + \frac{1}{n} \cdot f\left(\frac{k}{n}\right) + \cdots + \frac{1}{n} \cdot f\left(1\right) \\ & = \frac{1}{n} \left[ \left(\frac{1}{n}\right)^{2} + \left(\frac{2}{n}\right)^{2}+ \cdots + \left(\frac{k}{n}\right)^{2}+ \cdots + \left(\frac{n}{n}\right)^{2}\right] \\ & = \frac{1}{n} \left[ \frac{1+2^{2} + \cdots + k^{2} + \cdots + n^{2}}{n^{2}}\right] \\ & = \frac{1}{n^{3}} \cdot \frac{n(n+1)(2n+1)}{6} \hspace{5mm} \text{ using the formula for the sum } 1^{2} + 2^{2} \cdots + n^{2} \\ & = \frac{2n^{2} + 3n + 1}{6n^{2}} \\ &\\ L_{n} & =\frac{1}{n} \cdot f\left(0\right)+ \frac{1}{n} \cdot f\left(\frac{1}{n}\right) + \frac{1}{n} \cdot f\left(\frac{2}{n}\right) + \cdots + \frac{1}{n} \cdot f\left(\frac{k-1}{n}\right) + \cdots + \frac{1}{n} \cdot f\left(\frac{n-1}{n}\right) \\ & = \frac{1}{n} \left[ (0)^{2} + \left(\frac{1}{n}\right)^{2} + \left(\frac{2}{n}\right)^{2}+ \cdots + \left(\frac{k-1}{n}\right)^{2}+ \cdots + \left(\frac{n-1}{n}\right)^{2}\right] \\ & = \frac{1}{n} \left[ \frac{1+2^{2} + \cdots + (k-1)^{2} + \cdots + (n-1)^{2}}{n^{2}}\right] \\ & = \frac{1}{n^{3}} \cdot \frac{(n-1)(n)\bigr(2(n-1)+1\bigr)}{6} \hspace{5mm} \text{ using the formula for the sum } 1^{2} + 2^{2} + \cdots + (n-1)^{2} \\ & = \frac{(n-1)(2n-1)}{6n^{2}} \\ & = \frac{2n^{2} - 3n + 1}{6n^{2}} \\ \end{align*}
            $$

        c.  From part b),

            $$
            \displaystyle \lim_{n \rightarrow \infty} R_{n} = \displaystyle \lim_{n \rightarrow \infty} \frac{2n^{2} + 3n + 1}{6n^{2}} = \frac{2}{6} = \frac{1}{3}
            $$

            and

            $$
            \displaystyle \lim_{n \rightarrow \infty} L_{n} = \displaystyle \lim_{n \rightarrow \infty} \frac{2n^{2} - 3n + 1}{6n^{2}} = \frac{2}{6} = \frac{1}{3}.
            $$

            So the left rectangular approximation and the right rectangular approximation have the same limit of $\frac{1}{3}$. This common limit is the exact area of the region bounded by the function $f(x)=x^{2}$, the $x$-axis, and the vertical line $x=1$.
