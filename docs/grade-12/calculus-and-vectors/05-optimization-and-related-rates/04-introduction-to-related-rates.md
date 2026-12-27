---
title: "Introduction to Related Rates"
source: "https://courseware.cemc.uwaterloo.ca/11/23/assignments/177"
course: "Calculus and Vectors"
---

# Introduction to Related Rates

## Lesson Part 1

### Introduction

In our earlier discussions of rates of change, we only dealt with the rate of change of a single quantity at a time.

In many physical situations, examining the relationship between two quantities, each changing with respect to time, can aid in problem solving.

In a related rates problem, we attempt to find the rate of change of one quantity in terms of the rate of change of a second, related quantity that is, in some cases, easier to calculate.

### In This Module

<!-- -->

-   We will explore different related rates problems.

### Introducing Related Rates

Consider a circle whose radius is changing with respect to time.

As the radius changes, so does the area of the circle.

Let $r(t)$ be the radius of the circle at time $t$ and let $A(t)$ be the area of the circle at time $t$.

Of course, we know that these two quantities are not independent.

More precisely, they are connected by the formula for the area of a circle having radius $r$, namely $A = \pi r^{2}$.

Because of this, we can also derive a formula that relates their rates of change. We will illustrate this idea with an example.

### Examples

#### Example 1

If the radius of a circle is increasing at a constant rate of $2$ cm/s, at what rate is the area of the circle changing when the radius is $3$ cm?

??? success "Solution"

    So what's going on in this problem? We're told that the radius is increasing at a constant rate, and so the area of the circle is also increasing, but we don't know what this rate is.

    At a particular instant, the radius will reach exactly $3$ cm, and we're asked to find what is the rate of change of the area at that exact instant.

    Since we know the relationship between the quantities $A$ and $r$, we can find the relationship between the rates of change of these quantities with respect to time.

    We do so by differentiating both sides of the equation $A = \pi r^{2}$, implicitly, with respect to time.

    Remember that, although we do not explicitly include the variable $t$ in the equation, $A$ and $r$ are functions of time and $\pi$ is a constant.

    Let's consider the equation relating the radius of the circle to the area of the circle, $A=\pi r^2$. Since the radius $r$ is changing with respect to time, we can consider the derivative $\dfrac{dr}{dt}$, that is, how the radius is changing with respect to time.

    In fact, we are told of a question that $\dfrac{dr}{dt}$ is a constant. We are given that $\dfrac{dr}{dt}=2$ cm/s.

    Since the area $A$ is also changing with respect to time, we can also consider the derivative $\dfrac{dA}{dt}$. This is how the area is changing with respect to time. We are asked to determine the value of $\dfrac{dA}{dt}$.

    Note that we are given here no information about the derivative $\dfrac{dA}{dt}$ in the question. So we need to use the information about $\dfrac{dr}{dt}$ that we're given to get information about the desired derivative $\dfrac{dA}{dt}$, but how do we do this?

    Well, in this equation, we are given the relationship between the quantities $A$ and $r$. So by differentiating this equation with respect to time, we can obtain the desired formula relating the quantities $\dfrac{dA}{dt}$ and $\dfrac{dr}{dt}$. So let's differentiate each side of this equation with respect to time.

    Given $A=\pi r^2$, we have that $A$ is a function of time, so the left-hand side becomes the quantity $\dfrac{dA}{dt}$. On the right-hand side, we're differentiating the term $\pi r^2$, remembering that $r$ is a function of time. Thus, we have

    $$
    \dfrac{dA}{dt} =\dfrac{d}{dt}\Big(\pi r^{2}\Big)
    $$

    Since $\pi$ is a constant, we can pull it out front, and we have that

    $$
    \dfrac{dA}{dt} = \pi \dfrac{d}{dt}\Big( r^2 \Big)
    $$

    So what do we have here? Now we have a formula relating $\dfrac{dA}{dt}$ to the rate of change of the square of the radius. It's not quite what we want. We want the quantity $\dfrac{dr}{dt}$ to appear in our formula instead.

    We use the chain rule here to find the derivative on the right-hand side, $\pi \dfrac{d}{dt}\Big( r^2 \Big)$, in terms of $\dfrac{dr}{dt}$. Applying the power rule and then the chain rule, we have

    $$
    \begin{align*} \dfrac{dA}{dt} & = \pi (2r) \left ( \dfrac{dr}{dt}\right) \\ & =2\pi r \left(\dfrac{dr}{dt}\right)\end{align*}
    $$

    This is the equation relating the rates of change of $A$ and $r$.

    Right away we see that even though the radius is changing at a constant rate, the area is not.

    The rate of change of the area depends on both $\dfrac{dr}{dt}$ (which is constant) and $r$ (which is changing with respect to time).

    So if we look at this equation, the larger the radius, the faster the area will be changing.

    We want the rate of change of the area of the circle at the instant when the radius is $3$ cm.

    Therefore, we want to calculate $\dfrac{dA}{dt}$ when $r = 3$.

    Recall that $\dfrac{dr}{dt} = 2$ cm/s. Substituting $\dfrac{dr}{dt} = 2$ cm/s and $r = 3$ cm into the above equation, we get

    $$
    \dfrac{dA}{dt} = 2\pi r \left(\dfrac{dr}{dt}\right) = 2 \pi (3)(2) = 12 \pi
    $$

    Let's check our units for $\dfrac{dA}{dt}$. Notice $2 \pi$ is constant, so it has no units. $r$, the radius, is in cm. $\dfrac{dr}{ dt}$ is in cm/s. So as we'd expect, when we take this product, we get that $\dfrac{dA}{dt}$ has the units (cm)$\times$(cm/s)$=$cm$^2$/s as we would expect.

    Therefore, the area of the circle is **increasing** at a rate of $12 \pi$ cm$^2$/s when the radius is $3$ cm.

    It is important to note here that we didn't substitute the value $r = 3$ until after we had differentiated the expression. Generally, in a related rates problem, substituting values will be our very last step.

### Check Your Understanding A

#### Question

Suppose that the area, $A$, and the radius, $r$, of a circle are changing with respect to time and satisfy the equation $A=\pi r^2$.

If $\dfrac{d r}{d t}=4 \mathrm{~cm} / \mathrm{s}$, then find $\dfrac{d A}{d t}$ when $r=3 \mathrm{~cm}$. (Find the exact answer in terms of $\pi$.)

??? success "Answer"

    $\dfrac{d A}{d t}=24 \pi$

    **Feedback**

    First, we take the derivative of the equation $A=\pi r^2$ with respect to time, $t$, to get

    $$
    \dfrac{d A}{d t}=\pi(2 r) \dfrac{d r}{d t}=2 \pi r \dfrac{d r}{d t}
    $$

    Then we substitute the values $r=3$ and $\dfrac{d r}{d t}=4$ into the related rates equation to get $\dfrac{d A}{d t}=2 \pi(3)(4)=24 \pi$ $\mathrm{cm}^2 / \mathrm{s}$.

## Lesson Part 2

### Examples

#### Example 2

Suppose that a circular puddle is evaporating due to the sun and that the radius of the puddle is decreasing at a constant rate of $1$ mm/h. At what rate is the circumference of the puddle changing when the circumference is $50$ mm?

??? success "Solution"

    First, we need to identify the related quantities relevant to this question.

    The related quantities in this question are the radius, $r$, and circumference, $C$, of the circular puddle.

    Let's write down what we're given in the question and what we're asked to find.

    We're given that the radius of the puddle is decreasing at a rate of one millimeter per hour. In terms of rates, that is $\dfrac{dr}{dt} = -1$ mm/h. (There is a negative sign as the radius is decreasing.)

    We are asked define the rate that circumference is changing at the instant that $C$ is equal to $50$ mm. In other words, we want to find the value of $\dfrac{dC}{dt}$ when $C= 50$ mm.

    Next, we need to look for a relationship that the two related quantities satisfy.

    We know that the quantities $r$ and $C$ are related by the equation $C = 2\pi r$.

    With equation in hand relating $C$ and $r$, we can now derive the equation relating their rates of change.

    Now, we implicitly differentiate the equation for the circumference with respect to time remembering that $C$ and $r$ are both functions of time and that $2 \pi$ is a constant:

    $$
    \begin{align*} \dfrac{dC}{dt} & =\dfrac{d}{dt}\Big(2\pi r\Big ) & \\ & =\dfrac{d}{dr}\Big(2\pi r\Big) \left(\dfrac{dr}{dt}\right) & \text{ by the chain rule} \\ & =2\pi \left( \dfrac{dr}{dt}\right) & \end{align*}
    $$

    This situation was a little bit different from example 1.

    Here we see that $\dfrac{dC}{dt}$ depends only on the quantity $\dfrac{dr}{dt}$ which is constant, not on the quantity of $r$ itself. Hence, $\dfrac{dC}{dt}$ is also constant.

    Substituting the value of $\dfrac{dr}{dt} = -1$, and realizing we don't even need the quantity $C=50$, we get

    $$
    \dfrac{dC}{dt} = 2\pi (-1) = -2 \pi
    $$

    What do we conclude? Notice that we have a negative sign here for the rate. That means that the circumference is **decreasing** just like the radius. In particular, the circumference is decreasing at a rate of $2 \pi$ mm/h when $C = 50$ mm (and at any other time since the rate is constant).

    Again, it's a good idea to check your units.

##### Remarks

Most related rates problems involve changes in geometric or physical quantities (length, speed, distance, etc.).

We have seen one problem involving two related one-dimensional quantities (lengths specifically circumference and radius) and a problem involving the relationship between a one-dimensional quantity (length, specifically radius) and two-dimensional quantity (area).

The same process applies when dealing with three-dimensional quantities.

## Lesson Part 3

### Example 3

Suppose that a spherical balloon is being inflated at a rate of $5$ cm$^3$/s.

#### Part A

At what rate is the radius of the balloon changing when the radius is $9$ cm?

##### Part A—Solution

First we have to identify the related quantities in the given question.

The balloon is a sphere that is being inflated, so its volume is changing and, of course, the radius would need to change as well. The related quantities are $r$, the radius, and $V$, the volume, of the spherical balloon.

Let's answer the first part of the question. Let's figure out what we're given and what we're asked to find.

The balloon is being inflated at a rate of $5$ cm$^3$/s, so we're given that $\dfrac{dV}{dt} = 5$ cm$^3$/s.

We're asked to find the rate of change of the radius at the instant $r= 9$ cm, so we want to find $\dfrac{dr}{dt}$ when $r = 9$ cm.

What principal equation relates the volume and the radius of a sphere? Hopefully, we are familiar with this formula, $V = \dfrac{4}{3} \pi r^{3}$ (the volume of a sphere with radius $r$).

Now differentiating both sides of this equation with respect to time, we get the following.

$$
\begin{align*} \dfrac{dV}{dt} & =\dfrac{d}{dt} \Big( \dfrac{4}{3}\pi r^3\Big) & \\ & =\dfrac{4}{3} \pi \left(3r^{2}\right)\left( \dfrac{dr}{dt}\right) & \text{ by the chain rule} \\ & =4 \pi r^{2}\left(\dfrac{dr}{dt}\right) & \text{ simplifying} \end{align*}
$$

Here, the rate of change of the volume depends on both $r^2$ and $\dfrac{dr}{dt}$. So it will change as $r$ changes.

Substituting the known value of $\dfrac{dV}{dt} = 5$ and the radius of $r = 9$ into the related rates equation, we get

$$
5= 4 \pi (9)^{2} \left(\dfrac{dr}{dt}\right) = 324 \pi \left(\dfrac{dr}{dt}\right)
$$

To finish this problem, we need to solve for $\dfrac{dr}{dt}$. Rearranging the equation, we get

$$
\dfrac{dr}{dt} = \dfrac{5}{324\pi}
$$

Again, what are the units here? Since this is the rate of change of the radius, it must be centimetres per second, but you should be able to convince yourself based on the quantities you're multiplying that that must be the case.

Thus, the radius is **increasing** at a rate of $\dfrac{5}{324\pi}$ cm/s when the radius is $9$ cm.

#### Part B

At what rate is the radius of the balloon changing when the volume is $288 \pi$ cm$^3$?

##### Part B—Solution

To answer the second part of the question, we can use the same related rates equation:

$$
\dfrac{dV}{dt} = 4 \pi r^{2} \left(\dfrac{dr}{dt}\right)
$$

As before, we are given $\dfrac{dV}{dt} = 5$, but now we want to find $\dfrac{dr}{dt}$ when $V = 288 \pi$ cm$^3$. Now, our related rates formula does not involve $V$, so what do we do?

To do so, we need to find the radius of the balloon when the volume is $288 \pi$ cm$^3$. We can just use our formula for the volume of a sphere to solve for $r$.

$$
\begin{align*}V & = \dfrac{4}{3} \pi r^{3} = 288 \pi \\ r^{3} & =288\left(\dfrac{3}{4}\right) = 216 \\ r & =6 \end{align*}
$$

Now we're ready to finish the question. Substituting the values $\dfrac{dV}{dt} = 5$ and $r = 6$ into the related rates equation, we get

$$
5 = 4 \pi (6)^{2} \left(\dfrac{dr}{dt}\right) = 144 \pi \left(\dfrac{dr}{dt}\right)
$$

Solving for our rate, we get

$$
\dfrac{dr}{dt} = \dfrac{5}{144 \pi}
$$

Hence, the radius is **increasing** at a rate of $\dfrac{5}{144 \pi}$ cm/s when the volume is $288 \pi$ cm$^3$.

### Check Your Understanding B

#### Question

Suppose that the volume, $V$, and radius, $r$, of a sphere are changing with respect to time and satisfy the equation

$$
V=\dfrac{4}{3} \pi r^3
$$

If $\dfrac{d r}{d t}=4 \mathrm{~m} / \mathrm{min}$, then find the following:

<!-- -->

a.  $\dfrac{d V}{d t}$ when $r=3 \mathrm{~m}$
b.  $\dfrac{d V}{d t}$ when $V=\dfrac{500}{3} \pi \mathrm{~m}^3$

(Find the exact answer in terms of $\pi$.)

??? success "Answer"

    <!-- -->

    a.  $\dfrac{d V}{d t}=144 \pi \text{ m}^3 / \text{min}$
    b.  $\dfrac{d V}{d t}=400 \pi \text{ m}^3 / \mathrm{min}$

    **Feedback**

    We first take the derivative of the equation with respect to time, $t$, to get

    $$
    \dfrac{d V}{d t}=\dfrac{4}{3} \pi\left(3 r^2\right) \dfrac{d r}{d t}=4 \pi \mathrm{r}^2 \dfrac{d r}{d t}
    $$

    <!-- -->

    a.  Substitute the values $r=3$ and $\dfrac{d r}{d t}=4$ to get $\dfrac{d V}{d t}=4 \pi(3)^2(4)=144 \pi \text{ m}^3 / \mathrm{min}$.

    b.  Here we are given the volume $V=\dfrac{500}{3} \pi$, but we need the corresponding value of the radius. Solving for $r$ in the original formula gives:

        $$
        \begin{aligned} &\dfrac{500}{3} \pi=V=\dfrac{4}{3} \pi r^3 \\ &r=\sqrt[3]{\dfrac{3}{4 \pi} \dfrac{500 \pi}{3}}=5 \end{aligned}
        $$

        Now, substituting the values $r=5$ and $\dfrac{d r}{d t}=4$ into the related rate equation gives $\dfrac{d V}{d t}=4 \pi(5)^2(4)=400 \pi \text{ m}^3 / \mathrm{min}$.

## Lesson Part 4

### Examples

Now let's move on from circles and spheres to a slightly different example.

#### Example 4

A $4$ m ladder rests against the side of a building. The base of the ladder begins to slip at a constant rate of $0.3$ m/min. How fast is the top of the ladder sliding down the building when the base of the ladder is $2$ m from the building?

??? success "Solution"

    Take a second to try and visualize what's going on in this problem. What are the related quantities, and what's the relationship that they satisfy?

    First, we draw a diagram of the physical situation. We have the wall of a building, and we have the ground.

    Let $x$ represent the distance from the base of the ladder to the building (in metres).

    Let $y$ represent the distance from the top of the ladder to the ground (in metres).

    Then we see the $4$ m ladder resting against the building.

    ![A triangle is formed between the wall, ground, and the ladder (the hypotenuse of the triangle).](../../../assets/cemc/calculus-and-vectors/ffd58a39-ladder.png)

    The related quantities are $x$ and $y$, both changing as a function of time.

    When the ladder starts to slip, the quantity $x$ will be increasing as the ladder slides away from the wall. While the quantity $y$ will be decreasing as the top of the ladder slides down the wall.

    As usual, let's start by identifying what's given and what we're asked to find.

    The base of the ladder slips at a constant rate of $0.3$ m/min, which translates to $\dfrac{dx}{dt} = 0.3$ m/min. Of course, this is positive, as we just discussed.

    What are we asked to find? Well, we want to find how fast the top of the ladder is moving when $x$ is equal to $2$. In other words, we want to find $\dfrac{dy}{dt}$ when $x= 2$ m.

    The picture shows a right angle triangle, so the relationship satisfied between $x$ and $y$ is given by the Pythagorean theorem: $x^{2} + y^{2} = 4^{2}=16$.

    Now we're ready to differentiate to get the relationship between the two rates. This question is a little different because $x$ and $y$ are both functions of $t$, and $x$ and $y$ are defined with respect to each other implicitly as well. Here the process is the same. We're going to differentiate with respect to time using implicit differentiation. Keep in mind the derivative of a constant is $0$.

    $$
    \begin{align*}\dfrac{d}{dt}\Big(x^2+y^2\Big) & = \dfrac{d}{dt}\Big(16 \Big) & \\ \dfrac{d}{dt}\Big(x^2\Big) + \dfrac{d}{dt}\Big(y^2\Big) & = \dfrac{d}{dt}\Big(16 \Big) & \text{ by the sum rule for the derivative} \\ \dfrac{d}{dx}\Big(x^2\Big)\left(\dfrac{dx}{dt}\right) + \dfrac{d}{dy}\Big(y^2\Big)\left(\dfrac{dy}{dt}\right) & =0 & \text{ by the chain rule} \\ 2x \left(\dfrac{dx}{dt}\right) + 2y \left(\dfrac{dy}{dt}\right) & =0 & \end{align*}
    $$

    Solving for $\dfrac{dy}{dt}$ in this equation, we get

    $$
    \begin{align*} 2y \left(\dfrac{dy}{dt}\right) &= -2x \left(\dfrac{dx}{dt}\right) \\ \dfrac{dy}{dt} &= - \dfrac{x}{y} \left(\frac{dx}{dt}\right), \ \ y\neq 0\end{align*}
    $$

    Now, take a second to check if this makes sense, at least sign-wise.

    Since $x$ and $y$ are lengths, so they're both positive, if $\dfrac{dx}{dt}\gt 0$, then $\dfrac{dy}{dt}\lt 0$ and if $\dfrac{dx}{dt}\lt 0$, then $\dfrac{dy}{dt} \gt 0$. Why does this make sense in the physical situation?

    Therefore, to find the value of $\dfrac{dy}{dt}$, we need the quantities $x$, $y$, and $\dfrac{dx}{dt}$ at our particular instant, $x = 2$. But we're missing $y$.

    Using the Pythagorean theorem again when $x = 2$, we get $y^{2} = 16 - x^{2} = 16 - 2^{2} = 12$ and hence $y = \sqrt{12} = 2 \sqrt{3}$ as $y \gt 0$ since $y$ is a length and hence is positive.

    Substituting the values for $x$, $y$, and $\dfrac{dx}{dt}$ into our equation gives

    $$
    \dfrac{dy}{dt} = - \dfrac{x}{y} \left(\dfrac{dx}{dt}\right) = -\dfrac{2}{2\sqrt{3}}(0.3) =-\dfrac{0.3}{\sqrt{3}} \approx -0.17
    $$

    Again, here we should check that our units make sense.

    As we expect, $\dfrac{dy}{dt}$ is negative. This means that the ladder is sliding **down** the wall at a rate of approximately $0.17$ m/min when $x=2$.

    Now would be a good time to attempt the quiz questions for this module. These questions will test your understanding of related rates problems involving areas, volumes, surface areas, and distances, similar to the problems that we have just solved. After that, return for the remaining part of the lesson. These parts will introduce a more challenging related rates problem and finish with a helpful summary of the strategy of how to solve related rates problems in general.

## Check Your Understanding C

#### Question

Suppose that the distances $x$ and $y$ are changing with respect to time and satisfy the equation

$$
x^2+y^2=4
$$

If $\dfrac{d y}{d t}=-5 \mathrm{~m} / \mathrm{s}$, then find $\dfrac{d x}{d t}$ when $x=1$ and $y=\sqrt{3}$.

Find the exact answer.

??? success "Answer"

    $\dfrac{d x}{d t}=5 \sqrt{3} \mathrm{~m} / \mathrm{s}$

    **Feedback**

    We take the derivative of the equation with respect to time, $t$, to get

    $$
    2 x \dfrac{d x}{d t}+2 y \dfrac{d y}{d t}=0
    $$

    This simplifies to

    $$
    \dfrac{d x}{d t}=-\dfrac{y}{x} \cdot \dfrac{d y}{d t}
    $$

    since $x\gt 0$.

    We are given that $\dfrac{d y}{d t}=-5$, and substituting the values $x=1$ and $y=\sqrt{3}$ into the related rates equation gives:

    $$
    \dfrac{d x}{d t}=-\dfrac{\sqrt{3}}{1}(-5)=5 \sqrt{3} \mathrm{~m} / \mathrm{s}
    $$

## Lesson Part 5

### Examples

#### Challenge Question

A conical reservoir is filling with water at a constant rate of $3$ m$^3$/min. The reservoir is $3$ m deep and has a diameter of $8$ m at the opening. Determine the rate at which the depth of the water is increasing when the depth of the water is $2$ m.

??? success "Solution"

    Now it's a good idea to take a minute to visualize the problem for yourself. Before moving on, try and figure out the quantities in the question, and try and draw a sketch of the physical situation.

    What are the related quantities in this problem?

    The related quantities in this problem are the volume, $V$, of water in the reservoir (a cone) and the depth, $h$, of the water. These are both changing with respect to time, as the reservoir fills with water.

    First, we draw a diagram of the physical situation.

    We notice that the cone is upside down, so that water is actually able to fill the cone. Now we put in the dimensions of our cone. We're told that the diameter at the opening is $8$ m, and the total depth of the reservoir, so the height of the cone, is $3$ m.

    ![](../../../assets/cemc/calculus-and-vectors/ceef3eb3-cone1.png)

    Now as usual, we identify what's given and what we're trying to find.

    We're given that $\dfrac{dV}{dt} = 3$ m$^3$/min, and that it's positive since it's filling with water, not draining.

    And we're asked to find the change in the depth. So we want to find $\dfrac{dh}{dt}$ when $h = 2$ m.

    What is the relationship between $V$ and $h$?

    Recall that the volume of a cone is a function of both its depth or height, $h$, and its radius, $r$. Therefore, there is a third quantity, $r$, that is important in this problem (although not explicitly mentioned).

    Let's have a look at the cone straight on, and think about it as a two dimensional cross-section if we chopped the reservoir right down the middle.

    Let $r$ be the radius of the (circular) surface of the water, which also changes with respect to time. Since the diameter of the cone at the opening is $8$, the radius of the opening of the circular top is $4$.

    Again, the entire depth of the cone or the height of the reservoir is $3$. And if we look at the smaller cone, which is the water in the reservoir, we have a depth of $h$, and a radius of the circular surface of $r$.

    ![](../../../assets/cemc/calculus-and-vectors/fc99b974-cone1a.png)

    Now the volume of water in the reservoir can be calculated in terms of $h$ and $r$ as follows:

    Relationship: $V = \dfrac{1}{3} \pi r^{2} h$ (volume of a cone with radius $r$ and height $h$)

    Now notice that $V$, $r$, and $h$ are all functions of time.

    We could proceed, as usual, by differentiating the formula with respect to time, but since we have two quantities on the right hand side, both changing with respect to time, we would need to use the product rule.

    Also, we would introduce the term $\dfrac{dr}{dt}$ when differentiating, and we are given no information about this rate of change in the question.

    So instead we would like to eliminate one of the two variables on the right hand side first. Since our information is given in terms of $h$, the depth, the clear choice is to eliminate $r$. That is, in this case, there is a simple formula relating the quantities $h$ and $r$ and we will use this to eliminate the quantity $r$.

    Let's pull out the following two triangles from our diagram. Here we have $\triangle ABC$ and $\triangle DBE$. We know that the length of $AB$ is $3$, the length of $AC$ is $4$, the length of $DB$ is our quantity $h$, and the length of $DE$ is our quantity $r$.

    ![Point B is the bottom of the cone and points A and C are on the top of the cone. D](../../../assets/cemc/calculus-and-vectors/ec302f81-cone2.png)

    ![Height and radius of the cone form a right-angle triangle; height and radius of the water form a smaller right-angle triangle.](../../../assets/cemc/calculus-and-vectors/d7cec17b-similartriangles.png)

    Since $\angle A = 90^{\circ}= \angle D$ and $\angle B$ is common in each triangle, we have that $\Delta ABC$ is similar to $\Delta DBE$ by Angle-Angle (AA).

    Now recall that for similar triangles, corresponding sides are all in the same proportion or ratio. In particular, this means that the ratio of the length of $AB$ over the length of $DB$ must be equal to the ratio of the length of $AC$ and $DE$.

    It follows that $\dfrac{3}{h}= \dfrac{4}{r} \ \Longrightarrow \ r = \dfrac{4}{3} h$.

    Substituting $r = \dfrac{4}{3} h$ into our principal equation, we get

    $$
    \begin{align*} V &= \frac{1}{3} \pi r^{2}h \\ &= \frac{1}{3} \pi \left(\frac{4}{3}h\right)^{2} h \\ &= \frac{16}{27} \pi h^{3} \end{align*}
    $$

    Now our volume is only in terms of $h$.

    Differentiating the equation, implicitly, with respect to $t$ gives

    $$
    \begin{align*} \dfrac{dV}{dt} & =\dfrac{16}{27} \pi \Big(3h^2\Big) \left( \dfrac{dh}{dt}\right) & \text{ by the chain rule} \\ \dfrac{dV}{dt} & =\dfrac{16}{9}\pi h^{2} \left(\dfrac{dh}{dt}\right) & \text{ simplifying}\end{align*}
    $$

    Now that we've differentiated with respect to time we're ready to substitute our values, $\dfrac{dV}{dt} = 3$ and $h=2$.

    $$
    \begin{align*} 3 & =\dfrac{16}{9}\pi (2)^2\left(\dfrac{dh}{dt}\right) \\ \dfrac{dh}{dt} & =\dfrac{27}{64 \pi}\end{align*}
    $$

    Therefore, the depth of the water is increasing at a rate of $\dfrac{27}{64\pi}$ m/s when the depth is $2$ m.

## Lesson Part 6

### General Strategy for Related Rates Problems

<!-- -->

-   Determine the related quantities from the question $(V,\ A,\ C,\ h,\ r,\ldots)$ and identify the principal formula.

-   Once we've identified these we want to find the principal formula that relates the quantities.

    <!-- -->

    -   **Circle**: $C = 2\pi r, \quad A = \pi r^2$
    -   **Sphere**: $V = \dfrac{4}{3}\pi r^3, \quad \text{Surface Area } = 4\pi r^2$
    -   **Cone**: $V = \dfrac{1}{3} \pi r^2 h$
    -   **Cylinder**: $V = \pi r^2 h, \quad \text{Surface Area } = 2\pi r^2 + 2\pi r h$
    -   **Pythagorean Relationship**: $x^2 + y^2 = c^2$ as seen in the ladder example

-   Can you draw a diagram of the physical situation?

-   What are you given? $\dfrac{dV}{dt}, \dfrac{dr}{dt}, \dfrac{dh}{dt},\ldots$

-   What are you asked to find? This, again, will be some rate in the question at some instant. $\dfrac{dV}{dt}, \dfrac{dr}{dt}, \dfrac{dh}{dt},\ldots$

-   If there are more than two quantities (for example, $V$, $h$, and $r$ in the cone problem), then it may be necessary to express one of the variables in terms of another (using a method like similar triangles) and then substitute back into the primary equation, thus, eliminating one quantity.

-   **Never** substitute a value for a variable until **after** you have differentiated the principal formula.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 3: Check Your Understanding B | Question 02 |
| Lesson Part 4: Check Your Understanding C | Question 04 |

## Review

### Question 01

Suppose that the area, $A$, and the radius, $r$, of a circle are changing with respect to time and satisfy the equation $A=\pi r^2$.

If $\dfrac{d r}{d t}=4 \mathrm{~cm} / \mathrm{s}$, then find $\dfrac{d A}{d t}$ when $r=3 \mathrm{~cm}$. (Find the exact answer in terms of $\pi$.)

??? success "Answer"

    $\dfrac{d A}{d t}=24 \pi$

    **Feedback**

    First, we take the derivative of the equation $A=\pi r^2$ with respect to time, $t$, to get

    $$
    \dfrac{d A}{d t}=\pi(2 r) \dfrac{d r}{d t}=2 \pi r \dfrac{d r}{d t}
    $$

    Then we substitute the values $r=3$ and $\dfrac{d r}{d t}=4$ into the related rates equation to get $\dfrac{d A}{d t}=2 \pi(3)(4)=24 \pi$ $\mathrm{cm}^2 / \mathrm{s}$.

### Question 02

Suppose that the volume, $V$, and radius, $r$, of a sphere are changing with respect to time and satisfy the equation

$$
V=\dfrac{4}{3} \pi r^3
$$

If $\dfrac{d r}{d t}=4 \mathrm{~m} / \mathrm{min}$, then find the following:

<!-- -->

a.  $\dfrac{d V}{d t}$ when $r=3 \mathrm{~m}$
b.  $\dfrac{d V}{d t}$ when $V=\dfrac{500}{3} \pi \text{ m}^3$

(Find the exact answer in terms of $\pi$.)

??? success "Answer"

    <!-- -->

    a.  $\dfrac{d V}{d t}=144 \pi \text{ m}^3 / \mathrm{min}$
    b.  $\dfrac{d V}{d t}=400 \pi \text{ m}^3 / \mathrm{min}$

    **Feedback**

    We first take the derivative of the equation with respect to time, $t$, to get

    $$
    \dfrac{d V}{d t}=\dfrac{4}{3} \pi\left(3 r^2\right) \dfrac{d r}{d t}=4 \pi \mathrm{r}^2 \dfrac{d r}{d t}
    $$

    <!-- -->

    a.  Substitute the values $r=3$ and $\dfrac{d r}{d t}=4$ to get $\dfrac{d V}{d t}=4 \pi(3)^2(4)=144 \pi \text{ m}^3 / \mathrm{min}$.

    b.  Here we are given the volume $V=\dfrac{500}{3} \pi$, but we need the corresponding value of the radius. Solving for $r$ in the original formula gives:

        $$
        \begin{aligned} &\dfrac{500}{3} \pi=V=\dfrac{4}{3} \pi r^3 \\ &r=\sqrt[3]{\dfrac{3}{4 \pi} \dfrac{500 \pi}{3}}=5 \end{aligned}
        $$

        Now, substituting the values $r=5$ and $\dfrac{d r}{d t}=4$ into the related rate equation gives $\dfrac{d V}{d t}=4 \pi(5)^2(4)=400 \pi \text{ m}^3 / \mathrm{min}$.

### Question 03

Suppose that the surface area, $S$, and radius, $r$, of a sphere are changing with respect to time and satisfy the equation $S=4 \pi r^2$.

If $\dfrac{d S}{d t}=-\dfrac{3}{2} \mathrm{~mm}^2 / \mathrm{s}$, then find the following :

<!-- -->

a.  $\dfrac{d r}{d t}$ when $r=5 \mathrm{~mm}$
b.  $\dfrac{d r}{d t}$ when $S=64 \pi \text{ mm}^2$

(Find the exact answer in terms of $\pi$.)

??? success "Answer"

    <!-- -->

    a.  $\dfrac{d r}{d t}=-\dfrac{3}{80 \pi} \text{ mm} / \mathrm{s}$
    b.  $\dfrac{d r}{d t}=\dfrac{-3}{64 \pi} \text{ mm} / \mathrm{s}$

    **Feedback**

    We first take the derivative of the equation with respect to time, $t$, to get

    $$
    \dfrac{d S}{d t}=4 \pi(2 r) \dfrac{d r}{d t}=8 \pi r \dfrac{d r}{d t}
    $$

    <!-- -->

    a.  Substitute the values $r=5$ and $\dfrac{d S}{d t}=-\dfrac{3}{2}$ into the related rates equation to get:

        $$
        \begin{align*} -\dfrac{3}{2} &=8 \pi(5) \dfrac{d r}{d t} \\ \dfrac{d r}{d t} &=\dfrac{1}{8 \pi(5)}\left(-\dfrac{3}{2}\right)=-\dfrac{3}{80 \pi} \mathrm{~mm} / \mathrm{s} \end{align*}
        $$

    b.  Here we are given the surface area $S=64 \pi$, but we need the corresponding value of the radius. Solving for $r$ in the original formula gives

        $$
        \begin{align*} 64 \pi &=S=4 \pi r^2 \\ r &=\sqrt{\dfrac{64}{4}} \\ r &=4 \end{align*}
        $$

        We then use this new value of $r$ and $\dfrac{d S}{d t}=-\dfrac{3}{2}$ to solve for $\dfrac{d r}{d t}$ :

        $\dfrac{d S}{d t}=8 \pi r \dfrac{d r}{d t}$

        $-\dfrac{3}{2}=8 \pi(4) \dfrac{d r}{d t}$

        $\dfrac{d r}{d t}=\dfrac{-3}{8 \pi(4) 2}=\dfrac{-3}{64 \pi} \mathrm{~mm} / \mathrm{s}$

### Question 04

Suppose that the distances $x$ and $y$ are changing with respect to time and satisfy the equation

$$
x^2+y^2=4
$$

If $\dfrac{d y}{d t}=-5 \mathrm{~m} / \mathrm{s}$, then find $\dfrac{d x}{d t}$ when $x=1$ and $y=\sqrt{3}$.

Find the exact answer.

??? success "Answer"

    $\dfrac{d x}{d t}=5 \sqrt{3} \mathrm{~m} / \mathrm{s}$

    **Feedback**

    We take the derivative of the equation with respect to time, $t$, to get

    $$
    2 x \dfrac{d x}{d t}+2 y \dfrac{d y}{d t}=0
    $$

    This simplifies to

    $$
    \dfrac{d x}{d t}=-\dfrac{y}{x} \cdot \dfrac{d y}{d t}
    $$

    since $x\gt 0$.

    We are given that $\dfrac{d y}{d t}=-5$, and substituting the values $x=1$ and $y=\sqrt{3}$ into the related rates equation gives:

    $$
    \dfrac{d x}{d t}=-\dfrac{\sqrt{3}}{1}(-5)=5 \sqrt{3} \mathrm{~m} / \mathrm{s}
    $$

## Exercises

1.  If $y = x^{3} -4x$ and $\dfrac{dx}{dt} = 5$, then find $\dfrac{dy}{dt}$ when $x = 1$.

2.  If $y^{2} = x+3$ and $\dfrac{dx}{dt} = 2$, then find $\dfrac{dy}{dt}$ when $y = 3$.

3.  If $y^{3} = 4+ x^{2}$ and $\dfrac{dy}{dt} = -1$, then find $\dfrac{dx}{dt}$ when $(x,y) = (2, 2)$.

4.  If $x^{2} + 3y^{2} = 34$ and $\dfrac{dx}{dt} = 3$, then find $\dfrac{dy}{dt}$ when $x = 5$ and $y \gt0$.

5.  If $S = 4 \pi r^{2}$ and $\dfrac{dr}{dt} = \dfrac{1}{2}$, then find $\dfrac{dS}{dt}$ when $r = 7$.

6.  If $V = \dfrac{4}{3}\pi r^{3}$ and $\dfrac{dV}{dt} = -10$, then find $\dfrac{dr}{dt}$ when $V = \dfrac{32}{3} \pi$.

7.  The side length, $x$, of a square is increasing at a rate of $2$ m/s.

    <!-- -->

    a.  At what rate is the area of the square increasing when $x = 5$ m?
    b.  At what rate is the perimeter of the square increasing when $x = 7$ m?

8.  The radius of a circle is decreasing at a rate of $5$ mm/s. At what rate is the area of the circle decreasing when the radius is $10$ mm? At what rate is the area of the circle decreasing when the area is $36 \pi$ mm$^{2}$?

9.  A spherical balloon is being deflated at a rate of $8$ cm$^{3}$/s. At what rate is the radius of the balloon changing when the radius is $9$ cm? At what rate is the radius of the balloon changing when the volume is $2304 \pi$ cm$^{3}$?

10. Pancake batter is poured into a frying pan and the batter expands in a circular pattern. If the radius of the pancake is increasing at a rate of $2$ cm/s, then find the rate at which the circumference of the pancake is changing. About how long does it take for the circumference of the pancake to reach $30$ cm?

11. A $5$ m long piece of lumber is resting against the wall of a house. The bottom of the lumber begins to slide away from the house at a rate of $0.1$ m/s. How fast is the top of the lumber sliding down the wall when the bottom of the lumber is $3$ m from the wall?

12. A cylindrical gas tank, having height $0.6$ m and radius $0.2$ m, is being filled with gasoline at a rate of $30$ L/min. At what rate is the gas level in the tank rising? About how long will it take to fill the tank? (Note: $1$ L $= 0.001$ m$^{3}$.)

13. A water tank is shaped like an inverted circular cone. The height of the conical tank is exactly $3$ times the radius of the circular opening of the tank. If water is leaking out of the tank at a rate of $2$ m$^{3}$/min, at what rate is the water level decreasing when the water in the tank is $3$ m deep?

14. Anne and Brian plan to meet at school. Anne drives west at $50$ km/h and Brian drives south at $40$ km/h. At what rate is the distance between the cars decreasing when Anne is $2$ km from the school and Brian is $3$ km from the school?

15. The trunk of a tree is approximately cylindrical in shape. The radius of the trunk is increasing at a rate of $0.002$ m per year and the height is increasing at a rate of $0.3$ m per year. How fast is the volume of the trunk increasing when the diameter of the tree is $0.5$ m and the height of the tree is $10$ m?

16. A $1.6$ m tall woman walks away from a $10$ m high lamppost at a constant rate of $1$ m/s. How fast is the length of her shadow changing when she is $15$ m away from the lamppost?

??? success "Answers"

    1.  $\dfrac{dy}{dt} = -5$

    2.  $\dfrac{dy}{dt} = \dfrac{1}{3}$

    3.  $\dfrac{dx}{dt} = -3$

    4.  $\dfrac{dy}{dt} = - \dfrac{5}{\sqrt{3}}$

    5.  $\dfrac{dS}{dt} = 28 \pi$

    6.  $\dfrac{dr}{dt} = -\dfrac{10}{16 \pi} = -\dfrac{5}{8\pi}$

    7.  <!-- -->

        a.  $\dfrac{dA}{dt} = 20$ m$^{2}$/s
        b.  $\dfrac{dP}{dt} = 8$ m/s

    8.  The area is *decreasing* at a rate of $100 \pi$ mm$^{2}$/s when the radius is $10$ mm.

        The area is *decreasing* at a rate of $60 \pi$ mm$^{2}$/s when the area is $36 \pi$ mm$^{2}$.

    9.  The radius is *decreasing* at a rate of $\dfrac{2}{81\pi}$ cm/s when $r = 9$ cm.

        The radius is *decreasing* at a rate of $\dfrac{1}{72\pi}$ cm/s when $V = 2304 \pi$ cm$^{3}$.

    10. The pancake circumference changes at $4 \pi$ cm/s. It takes just under $2.4$ seconds for the circumference of the pancake to reach $30$ cm.

    11. The lumber is sliding *down* the wall at a rate of $0.075$ m/s when the bottom of the lumber is $3$ m from the wall.

    12. The gas level is rising at a rate of $\dfrac{3}{4\pi} \approx 0.239$ m/min. It takes approximately $2.51$ minutes, or $150.6$ seconds, to fill the tank.

    13. The water level is *decreasing* at a rate of $\dfrac{2}{\pi}$ m/min when the water is $3$ m deep.

    14. $\dfrac{220}{\sqrt{13}} \approx 61$ km/h

    15. The volume of the trunk is *increasing* at a rate of $\dfrac{69}{2400} \pi \approx 0.09$ m$^{3}$/year when the diameter is $0.5$ m and the height is $10$ m.

    16. It is increasing at a rate of $\dfrac{4}{21}$ m/s.

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Differentiating implicitly with respect to time we get $(2y)\dfrac{dy}{dt} = \dfrac{dx}{dt}$.

        Substituting $\dfrac{dx}{dt} = 2$ and $y = 3$ gives $2 (3) \dfrac{dy}{dt} = 2$, hence $\dfrac{dy}{dt} = \dfrac{1}{3}$.

    3.  There is no solution provided for this question.

    4.  Differentiating implicitly, with respect to time, we get

        $$
        (2x) \frac{dx}{dt} + 3(2y) \frac{dy}{dt}=0 \Longrightarrow x \frac{dx}{dt} + 3y \frac{dy}{dt} = 0
        $$

        We are given $\dfrac{dx}{dt}=3$ and $x=5$ so we need to find the corresponding value of $y$. Using the given equation we get

        $$
        3y^{2} = 34 - x^{2} = 34 - (5)^{2} = 34 - 25 = 9 \Longrightarrow y^{2} = 3 \Longrightarrow y = \pm \sqrt{3}
        $$

        As $y \gt 0$, we have $y = \sqrt{3}$. Substituting our values into the related rates equation we get

        $$
        (5)(3) + 3\left(\sqrt{3}\right) \frac{dy}{dt} = 0 \Longrightarrow 5 = - \sqrt{3}~\frac{dy}{dt}
        $$

        and hence $\dfrac{dy}{dt} = - \dfrac{5}{\sqrt{3}}$.

    5.  There is no solution provided for this question.

    6.  Differentiating implicitly with respect to time gives

        $$
        \frac{dV}{dt} = \frac{4}{3}\pi\left(3r^{2}\right) \frac{dr}{dt}= 4 \pi r^{2} \dfrac{dr}{dt}
        $$

        by the chain rule. Since the quantity $r$ appears in the related rates equation, we need to find the value of $r$ when $V=\dfrac{32}{3}\pi$. We solve for $r$ in the equation for $V$ as follows:

        $$
        V = \frac{32}{3}\pi = \frac{4}{3}\pi r^{3} \Longrightarrow 8 = r^{3}
        $$

        and so $r = 2$. Substituting $\dfrac{dV}{dt} = -10$ and $r = 2$, we obtain

        $$
        -10 = 4 \pi (2)^{2} \frac{dr}{dt} = 16 \pi \frac{dr}{dt}
        $$

        and solving the equation for the unknown rate gives $\dfrac{dr}{dt} = -\dfrac{10}{16 \pi} = -\dfrac{5}{8\pi}.$

    7.  There is no solution provided for this question.

    8.  The related quantities in this question are the radius of the circle, $r$, and the area of the circle, $A$. For the first question we have the following.

        Given: $\dfrac{dr}{dt} = -5$ mm/s $\qquad$ Find: $\dfrac{dA}{dt}$ when $r = 10$ mm

        The quantities are related by the equation of the area of a circle with radius $r$: $A = \pi r^{2}$.

        Differentiating this equation with respect to time gives

        $$
        \frac{dA}{dt} = \pi (2r) \frac{dr}{dt} = 2\pi r \frac{dr}{dt}
        $$

        Substituting the values of $\dfrac{dr}{dt} = -5$ and $r =10$ we obtain $\dfrac{dA}{dt} = 2\pi (10)(-5) = -100 \pi.$ (Checking the units for $\dfrac{dA}{dt}$, we have mm $\times$ mm/s $=$ mm$^{2}$/s.)

        We conclude that the area is *decreasing* at a rate of $100 \pi$ mm$^{2}$/s when the radius is $10$ mm.

        For the second part of the question, we have the following.

        Given: $\dfrac{dr}{dt} = -5$ mm/s $\qquad$ Find: $\dfrac{dA}{dt}$ when $A = 36 \pi$ mm$^2$

        Since the related rates equation contains the quantity $r$, we need to find the value of $r$ corresponding to an area of $36 \pi$. Since $A = 36 \pi = \pi r^{2}$, we have $r = 6$ as $r$ is a length and hence is positive. Therefore, we have

        $$
        \frac{dA}{dt} = 2 \pi (6) (-5) = -60 \pi
        $$

        We conclude that the area is *decreasing* at a rate of $60 \pi$ mm$^{2}$/s when the area is $36 \pi$ mm$^{2}$.

    9.  There is no solution provided for this question.

    10. The related quantities in this question are the radius, $r$, and the circumference, $C$, of a circular pancake.

        Given: $\dfrac{dr}{dt} = 2$ cm/s $\qquad$ Find: $\dfrac{dC}{dt}$

        The quantities are related by the equation for the circumference of a circle of radius $r$: $C = 2 \pi r$.

        Differentiating this equation with respect to time, we have

        $$
        \frac{dC}{dt} = 2\pi \frac{dr}{dt}
        $$

        and so, since the radius is changing at a constant rate, so is the circumference. Substituting the value of $\dfrac{dr}{dt} = 2$, we obtain $\dfrac{dC}{dt} = 2 \pi (2) = 4 \pi$ cm/s.

        Since the circumference is *increasing* at a constant rate of $4\pi$ cm/s, we can calculate the time it takes for the circumference to reach $30$ cm using the formula

        $$
        \text{Circumference}= \text{(rate of increase)} \times \text{(time)}
        $$

        Therefore, we have

        $$
        \text{time} = \frac{\text{Circumference (cm)}}{\text{rate of increase (cm/s)}} = \frac{30 \text{ cm}}{4 \pi \text{ cm/s}} \approx 2.387 \text{ s}
        $$

        and hence it takes just under $2.4$ seconds for the circumference of the pancake to reach $30$ cm.

    11. There is no solution provided for this question.

    12. The related quantities in this question are the water level, that we will denote by $h$, and the volume of gas, $V$, in the cylindrical tank.

        Given: $\dfrac{dV}{dt} = 30$ L/min $= 0.03$ m$^3$/min $\qquad$ Find: $\dfrac{dh}{dt}$

        The volume of water in the tank is given by the formula $V = \pi r^{2}h$, where $h$ is the water level and $r$ is the radius of the cylinder. The quantity $h$ is changing with respect to time, but the quantity $r$ is constant at $0.2$ m. If we differentiate this equation with respect to time, we get

        $$
        \frac{dV}{dt} = \pi r^{2} \frac{dh}{dt}
        $$

        as the term $\pi r^{2}$ is a constant. Substituting the values of $\dfrac{dV}{dt} = 0.03$ m$^{3}$/min and $r = 0.2$ m gives

        $$
        0.03 = \pi (0.2)^{2} \frac{dh}{dt} \Longrightarrow \frac{dh}{dt} = \frac{(0.03)}{\pi (0.2)^{2} }= \frac{3}{4 \pi} \approx 0.239
        $$

        Therefore, the gas level is rising at a rate of $\dfrac{3}{4\pi} \approx 0.239$ m/min.

        The tank will be full once the gas level reaches $h = 0.6$ m and that will take

        $$
        \text{time} = \frac{\text{height of the tank}}{\text{rate the level is increasing}} \approx \frac{0.6 \text{ m}}{0.239 \text{ m/min}} \approx 2.51 \text{ min}
        $$

        Therefore, it takes approximately $2.51$ minutes, or $150.6$ seconds, to fill the tank.

    13. There is no solution provided for this question.

    14. First we need to define the quantities in the question and sketch a diagram of the physical situation. ![Right triangle with hypotenuse length c and legs x and y as described in solution](../../../assets/cemc/calculus-and-vectors/66324667-solution14.png)

        Let $x$ represent Anne's distance from the school and let $y$ represent Brian's distance from the school.

        Let $c$ represent the distance between the cars.

        Then each of the three quantities, $x$, $y$, and $c$, are changing with respect to time. Consider the following diagram of the situation.

        Given: $\dfrac{dx}{dt} = -50$ km/h and $\dfrac{dy}{dt} = -40$ km/h $\qquad$ Find: $\dfrac{dy}{dt}$ when $x = 2$ km and $y = 3$ km

        By the Pythagorean theorem, the three distances are related by the formula $x^{2} + y^{2} = c^{2}$. Differentiating this equation with respect to time, we get

        $$
        2x \frac{dx}{dt} + 2y \frac{dy}{dt} = 2c \frac{dc}{dt}
        $$

        and so

        $$
        x \frac{dx}{dt} + y \frac{dy}{dt} = c \frac{dc}{dt}
        $$

        To find the value of $c$ when $x=2$ and $y=3$ we use the Pythagorean equation and get

        $$
        c^{2} = x^{2} + y^{2} = 2^{2} + 3^{2} = 4 + 9 = 13
        $$

        so $c = \sqrt{13}$ as $c \gt 0$.

        Substituting these values back into the related rates equation gives

        $$
        \begin{align*} (2) (-50) + (3)(-40) &= \sqrt{13} ~\frac{dc}{dt} \\ -220 &= \sqrt{13} ~\frac{dc}{dt} \\ \frac{dc}{dt} &= -\frac{220}{\sqrt{13}} \end{align*}
        $$

        Therefore, the distance between the cars is *decreasing* at a rate of $\dfrac{220}{\sqrt{13}} \approx 61$ km/h when Anne is $2$ km from school and Brian is $3$ km from school.

    15. There is no solution provided for this question.

    16. Let $x$ be the length of the woman's shadow and let $y$ be her distance from the lamppost. We have the following diagram of the situation.

        ![Right triangle with base x+y, height 10, smaller segment of height 1.6m perpendicular to base at distance x from right angle](../../../assets/cemc/calculus-and-vectors/c2bd8b2b-solution16-1.png)

        Given $\dfrac{dy}{dt} = 1$ m/s, we need to find $\dfrac{dx}{dt}$ when $y = 15$ m. To determine an algebraic relationship between the distance $y$ and the length $x$ we can use similar triangles.

        ![Previous diagram, with top vertex labelled C,right angle vertex A,remaining vertex C,bottom of 1.6m segment B, top of segment E](../../../assets/cemc/calculus-and-vectors/e519e660-solution16-2.png)

        Since $\angle A = 90^{\circ} = \angle D$ and $\angle B$ is common to both triangles, we have that $\Delta ABC$ is similar to $\Delta DBE$. Therefore, corresponding sides of the two triangles must be in the same proportion.

        $$
        \frac{AB}{AC} = \frac{DB}{DE} \Longrightarrow \frac{x+y}{10} = \frac{x}{1.6}
        $$

        Simplifying this equation gives

        $$
        \begin{align*} 1.6(x+y) &= 10x\\ 1.6 y & = 8.4 x \end{align*}
        $$

        Differentiating this equation with respect to time yields

        $$
        1.6 \frac{dy}{dt} = 8.4 \frac{dx}{dt}
        $$

        Substituting the value of $\dfrac{dy}{dt} = 1$ gives

        $$
        \frac{dx}{dt} = \frac{1.6}{8.4} \frac{dy}{dt} = \frac{1.6}{8.4} (1) =\frac{4}{21}
        $$

        Since the rate is positive, we conclude that the length of the woman's shadow is *increasing* at a rate of $\dfrac{4}{21}$ m/s. Note that the shadow is lengthening at a constant rate.
