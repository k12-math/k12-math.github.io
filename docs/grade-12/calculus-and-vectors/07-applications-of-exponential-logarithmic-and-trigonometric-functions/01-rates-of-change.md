---
title: "Rates of Change"
source: "https://courseware.cemc.uwaterloo.ca/11/25/assignments/99"
course: "Calculus and Vectors"
---

# Rates of Change

## Lesson Part 1

### In This Unit

<!-- -->

-   We will explore some applications of the derivatives of exponential, logarithmic, and trigonometric functions.
-   We will revisit familiar topics including rates of change, curve sketching, optimization, and related rates. This time, we will have a larger repertoire of functions to work with.

We will start our discussion with the topic of rates of change.

### In This Module

We have already seen how calculus, more specifically the derivative, can be used in the sciences to study rates of change of physical quantities.

<!-- -->

-   We will explore such applications, where the modelling equations involve exponential, logarithmic, and trigonometric functions.

### Examples

#### Example 1—Part A

A population of algae in a small pond grows as the organisms reproduce. The population of algae after $t$ hours is modelled by the equation $P(t) = 150e^{2t}$.

What is the initial population of algae (at $t=0$)?

??? success "Solution"

    We must find $P(0)$. Substituting $0$ into our equation for the population, we get

    $$
    \begin{align*}P(0) & = 150 e^{2(0)} \\ & = 150 e^{0} \\ & = 150(1) \\ & = 150 \end{align*}
    $$

    Therefore, the initial population of algae is $150$.

#### Example 1—Part B

A population of algae in a small pond grows as the organisms reproduce. The population of algae after $t$ hours is modelled by the equation $P(t) = 150e^{2t}$.

At what rate is the population changing after $30$ mins?

??? success "Solution"

    Here, we're asked to find the instantaneous rate of change of the function $P(t)$ at the time $t = 30$ mins.

    The instantaneous rate of change of the population is found by differentiating the population function, $P(t)$, with respect to time.

    $P(t) = 150e^{2t}$ is a composite function with inner function $u = 2t$ and outer function $P(u) = 150e^{u}$.

    To differentiate, we must use the known derivative of the exponential function along with the chain rule.

    By the chain rule,

    $$
    \dfrac{dP}{dt}=\left(\dfrac{dP}{du}\right)\left(\dfrac{du}{dt}\right)
    $$

    Next, we substitute the function $P$ in terms of $u$ and the function $u$ in terms of $t$ into our expression.

    $$
    \dfrac{dP}{dt}=\dfrac{d}{du}\Big(\textcolor{NavyBlue}{150 e^{u}}\Big)\dfrac{d}{dt}\Big(\textcolor{BrickRed}{2t}\Big)
    $$

    Since $\dfrac{d}{du}e^u=e^u$, the first derivative is just $150 e^u$. The second derivative with respect to $t$ is $2$.

    $$
    \begin{align*}\dfrac{dP}{dt}&=150 e^{u} (2)\\ &=300 e^{2t}\end{align*}
    $$

    Therefore, we get a final answer of $300 e^{2t}$ once we substitute $u=2t$ at the end. So this gives us an expression for the instantaneous rate of change of the population at any time $t$.

    We want the rate of change after $30$ mins, or $0.5$ hours, and so we calculate the rate of change at $t=0.5$.

    $$
    P'(0.5) = 300e^{2(0.5)} = 300 e^{1} = 300 e \approx 815.48
    $$

    Therefore, the population is growing at a rate of approximately $815$ organisms per hour at $t = 30$ mins.

#### Example 1—Part C

A population of algae in a small pond grows as the organisms reproduce. The population of algae after $t$ hours is modelled by the equation $P(t) = 150e^{2t}$.

When was the population of algae increasing at a rate of $600$ organisms per hour? Answer to the nearest minute.

??? success "Solution"

    Here, we must find the value of $t$ such that $P'(t) = 600$.

    So starting with the formula of the derivative, we substitute our value of $600$ for the derivative on the left hand side and solve for $t$.

    $$
    \begin{align*} P'(t) & = 300 e^{2t} \\ 600 & = 300 e^{2t} \\ 2 & = e^{2t} \\ \ln(2) & = \ln\left(e^{2t}\right) & \text{taking the natural }\log\text{ of both sides} \\ \ln(2) & = 2t & \text{since }\ln(e^{x}) = x \\ t & = \dfrac{\ln(2)}{2} \end{align*}
    $$

    Now the question is asking us to answer to the nearest minute. Since $t$ is given an hours, we're going to need to convert to minutes.

    As $t= \dfrac{\ln(2)}{2} \approx 0.347$ h, the population is growing at a rate of $600$ organisms per hour when $t \approx (0.347)(60) \approx 21$ mins.

## Lesson Part 2

### Examples

#### Example 2—Part A

The mass, $m$, in milligrams, that remains of a radioactive substance after $t$ years is given by the equation $m(t) = 15a^{-\frac{t}{10}}$ for some positive constant $a$. After $10$ years, exactly half of the initial sample remains.

What is the value of the constant $a$?

??? success "Solution"

    We need to use the information given in the question to solve for this number $a$.

    We are given the equation $m(t) = 15 a^{-\frac{t}{10}}$, which represents the mass of the substance at time $t$. We are also given that at $t=10$, exactly half of the sample remains.

    If we compute the mass at time $0$, we can find the mass of the initial substance.

    Substituting $0$ into our expression for $m(t)$, we get $m(0) = 15 a^{0} = 15$. Therefore, the sample started out with a mass of exactly $15$ mg. At $t = 10$, exactly half of the mass remained, and so the sample's mass was $\frac{1}{2}15$ mg.

    Using this data point, we can get the following equation:

    $$
    m(10) = 15 a^{-\frac{10}{10}} = \frac{1}{2}(15)
    $$

    Solving for $a$, we first note that $a^{-\frac{10}{10}} = a^{-1}$.

    $$
    15a^{-1}=\dfrac{1}{2}(15)
    $$

    Dividing through by $15$ gives us

    $$
    a^{-1}= \dfrac{1}{2}
    $$

    $\frac{1}{2}$ is just $2^{-1}$.

    $$
    a^{-1}=2^{-1}
    $$

    $$
    a=2
    $$

    And so we see that $a = 2$.

#### Example 2—Part B

The mass, $m$, in milligrams, that remains of a radioactive substance after $t$ years is given by the equation $m(t) = 15a^{-\frac{t}{10}}$ for some positive constant $a$. After $10$ years, exactly half of the initial sample remains.

At what rate is the sample decaying after $35$ years?

??? success "Solution"

    So this question is asking about the instantaneous rate of change of the mass of the substance. So this tells us that we need to first compute the derivative of the function $M(t)$.

    From part a, we have $m(t) = 15(2)^{-\frac{t}{10}}$ and so, we can find this derivative using the chain rule and the derivative for the exponential function of base $2$.

    $$
    m'(t) = 15 [\ln(2)] ~(2)^{-\frac{t}{10}} \dfrac{d}{dt} \left(-\dfrac{t}{10} \right)
    $$

    Well, the constant 15 is left unchanged. The derivative of the exponential of base $2$ is equal to the exponential times $\ln(2)$. And by the chain rule, we need to multiply by the derivative of the inner function, $-\frac{t}{10}$, which is the fraction $-\frac{1}{10}$.

    $$
    \begin{align*}m'(t) & = 15 [\ln(2)] ~(2)^{-\frac{t}{10}} \left(-\dfrac{1}{10} \right)\\ & = -\dfrac{3 \ln(2)}{2} ~(2)^{-\frac{t}{10}}\end{align*}
    $$

    The question is asking for the rate of change when $t=35$ years. So we calculate the derivative at $t=35$.

    $$
    \begin{align*} m'(35)&= -\dfrac{3 \ln(2)}{2} ~(2)^{-\frac{35}{10}} \\ &= -\dfrac{3 \ln(2)}{2} ~(2)^{-3.5} \end{align*}
    $$

    Since we have a power of $2$ in the numerator and the denominator, we'll combine it using the exponential rule for a quotient.

    $$
    \begin{align*} m'(35) & = -3 \left [\ln(2) \right ] (2)^{-3.5 - 1} \\ & = -3 \left [ \ln(2) \right ] (2)^{-4.5}\end{align*}
    $$

    When we evaluate this expression and round to three decimal places, we get

    $$
    m'(35) \approx -0.092
    $$

    Now, the negative in the derivative signifies the sample is decaying. In other words, it is losing mass.

    Therefore, the sample is decaying at a rate of approximately $0.092$ mg per year at $t = 35$ years.

#### Example 2—Part C

The mass, $m$, in milligrams, that remains of a radioactive substance after $t$ years is given by the equation $m(t) = 15a^{-\frac{t}{10}}$ for some positive constant $a$. After $10$ years, exactly half of the initial sample remains.

At what time $t \geq 0$ is the sample decaying at the fastest rate? What is this rate?

??? success "Solution"

    If we look at the derivative that we found in part b, we see that we have an exponential function times a negative constant. Since an exponential function is always positive, $m'(t)\lt 0$ for all $t$.

    $$
    m'(t)= -\dfrac{3 \ln(2)}{2} ~(2)^{-\frac{t}{10}}
    $$

    We're looking for when the sample is decaying at the fastest rate. In other words, when we have the steepest negative slope. So we are looking for the minimum value of $m'(t)$ on $t \geq 0$. We will find this minimum value by looking at the shape of the function $m'(t)$. Recall the shapes of the graphs $y = 2^{-t}$ and $y = -2^{-t}$.

    ![](../../../assets/cemc/calculus-and-vectors/dd797b02-exponentialdecay_2.png)

    **Image description:** $y = 2^{-t}$ is always positive, but continuously slopes downward, approaching $0$ as $t$ grows larger. $y = -2^{-t}$ is always negative, but continuously slopes upward, approaching $0$ as $t$ grows larger.

    $y = 2^{-t}$ is the decaying exponential function. So of course, the function $y = -2^{-t}$ is this function reflected in the $x$-axis.

    Observe that, on the interval $t \geq 0$, the function $y = -2^{-t}$ attains its extreme value at $t=0$.

    Since $m'(t) = -c(2)^{-kt}$, for $c$, $k \gt 0$, the graph of $m'(t)$ has the same shape, but it is scaled in the horizontal and vertical direction.

    It follows that $m'(t)$ also attains its extreme value at $t=0$.

    Therefore, the sample is decaying at the fastest rate when $t=0$ and this rate is

    $$
    m'(0) = -\dfrac{3 \ln(2)}{2} ~(2)^{0} = -\dfrac{3 \ln(2)}{2} \approx -1.04 \text{mg per year}
    $$

    Again, the negative sign in the derivative signifies that mass is being lost.

## Lesson Part 3

### Examples

#### Example 3—Part A

After a plane takes off, its altitude, measured in feet, is given by the equation

$$
A(t) = 1000 \ln(t+1)
$$

where $t$ is measured in minutes.

Sketch the graph of the altitude function for $t \geq 0$.

??? success "Solution"

    ![Graphs of y equals 1000 ln of t plus 1, with points (1,0) and (e, 1000)](../../../assets/cemc/calculus-and-vectors/7d1c28ce-altitude_2.png)

    First we draw a rough sketch of the function, $1000 \ln(t)$. This has $x$-intercept $t = 1$, because $\ln(1) = 0$. And we also find that $1000 \ln (e) = 1000$, and so we can plot a second point.

    ![Graph of A(t)=1000ln(t+1), a 1-unit shift to the left from y=1000ln(t), with point (e-1,1000)](../../../assets/cemc/calculus-and-vectors/436345fe-altitude_3.png)

    Our function, $A(t)$, is just the previous function shifted one unit to the left. So we get the function $A(t)$ on the interval, $t \geq 0$. This picture is reasonable for the physical situation, because we have a steep climb at the start of the trip that levels off as time goes on.

#### Example 3—Part B

After a plane takes off, its altitude, measured in feet, is given by the equation

$$
A(t) = 1000 \ln(t+1)
$$

where $t$ is measured in minutes.

At what rate is the plane climbing after $4$ minutes?

??? success "Solution"

    Here we need the instantaneous rate of change of the function $A(t)$ at $t = 4$. So first we need to compute the derivative.

    Since $\dfrac{d}{du}\Big(\ln{(u)}\Big) = \dfrac{1}{u}$, we have

    $$
    \begin{align*} A'(t) & = 1000 \left (\dfrac{1}{t+1} \right )\dfrac{d}{dt}\Big(t+1\Big) & \text{by the chain rule} \\ & = 1000 \left (\dfrac{1}{t+1} \right )(1) \\ & = \dfrac{1000}{t+1} \end{align*}
    $$

    To find the rate of climb after $4$ minutes, we calculate $A'(4)$:

    $$
    A'(4) = \dfrac{1000}{4+1} = \dfrac{1000}{5} = 200 \text{ feet per minute}
    $$

#### Example 3—Part C

After a plane takes off, its altitude, measured in feet, is given by the equation

$$
A(t) = 1000 \ln(t+1)
$$

where $t$ is measured in minutes.

When is the plane climbing at a rate of less than $8$ feet per minute?

??? success "Solution"

    Recall that $A'(t)=\dfrac{1000}{t+1}$ is a decreasing function.

    So if at some time $t_1$ we reach a value of $A'(t_1) = 8$, then we must have $A'(t) \leq 8$ for all $t \geq t_{1}$.

    To find this bound, we will solve the equation $A'(t) = 8$.

    $$
    \begin{align*} A'(t) = \dfrac{1000}{t+1} & = 8 \\ 1000 & = 8(t+1) \\ 125 & = t+1 \\ t & = 124 \end{align*}
    $$

    Since $A'(t) = \dfrac{1000}{t+1}$ is a decreasing function and $A'(124) = 8$, we have $A'(t) \leq 8$ for all $t \geq 124$, so we let $t_{1} = 124$ minutes.

## Lesson Part 4

### Examples

#### Example 4—Part A

Water is flowing in and out of a reservoir tank. The volume of water, in litres, in the tank at time $t$, in hours, is modelled by the equation $V(t) = 100 \cos(\pi t) + 150$.

Find an expression for the instantaneous rate of change of the volume of water in the tank at time $t$.

??? success "Solution"

    Since we know the cosine function oscillates, the volume of water in this reservoir tank will also oscillate.

    The volume function $V(t)$ is a composite function and so we use the chain rule to find $V'(t)$.

    The inner function is $u=\pi t$ and the outer function is $V(u) = 100 \cos(u) + 150$. Recall that $\dfrac{d}{du}(\cos(u))=-\sin(u)$, so we have

    $$
    \begin{align*} V'(t) & = \left[100 (-\sin(\pi t)) \right] \left(\frac{d}{dt}\Big(\pi t\Big)\right), &\text{by the chain rule}\\ & = \left[100 (-\sin(\pi t)) \right] (\pi) \\ & = -100\pi \sin(\pi t) \end{align*}
    $$

    This gives us an expression for the instantaneous rate of change at any time $t$.

#### Example 4—Part B

Water is flowing in and out of a reservoir tank. The volume of water, in litres, in the tank at time $t$, in hours, is modelled by the equation $V(t) = 100 \cos(\pi t) + 150$.

At what rate is the volume of water changing after $10$ minutes?

??? success "Solution"

    We want the value of $V'(t)$ when $t = 10$ mins or, equivalently, when $t = \frac{1}{6}$ h.

    $$
    V'\left(\frac{1}{6}\right) = -100\pi \sin\left(\frac{\pi}{6}\right)
    $$

    So to find the value, we first need to figure out what $\sin\left(\dfrac{\pi}{6}\right)$ is.

    ![The right-angled triangle with legs 1 and square root 3 and hypotenuse 2 has angle pi by 6 opposite the side with length 1.](../../../assets/cemc/calculus-and-vectors/7711cc9f-spectri.png)

    From the $1 \text{-} 2 \text{-} \sqrt{3}$ or $\dfrac{\pi}{6} \text{-} \dfrac{\pi}{3} \text{-} \dfrac{\pi}{2}$ triangle, we have $\sin\left(\dfrac{\pi}{6}\right) =\dfrac{1}{2}$, so

    $$
    V'\left(\frac{1}{6}\right) = -100 \pi \left(\frac{1}{2}\right) = -50 \pi
    $$

    Again, this negative sign means the water is flowing out of the tank at $t = \dfrac{1}{6}$.

    Therefore, the tank is *losing* water at a rate of $50 \pi$ litres per hour at $t = 10$ minutes.

#### Example 4—Part C

Water is flowing in and out of a reservoir tank. The volume of water, in litres, in the tank at time $t$, in hours, is modelled by the equation $V(t) = 100 \cos(\pi t) + 150$.

At what times $t \geq 0$ is the instantaneous rate of change of the volume of water equal to $0$? In other words, at what time is there no water flowing either out or in?

??? success "Solution"

    We want $t \geq 0$ such that $V'(t) = 0$.

    Using our expression for the derivative, this amounts to solving the equation $-100\pi \sin(\pi t) = 0$.

    We know that $\sin(x)=0$ when $x = 0, \pi, 2\pi, 3\pi, \ldots$ or $\sin(x)=0$ when $x=k\pi$, $k\in\mathbb{Z}$.

    This occurs exactly when $\sin(\pi t) = 0$, and we know that $\sin(\pi t) = 0$ when $\pi t = k \pi , k \in \mathbb{Z}$, so it occurs when $t$ is a non-negative integer.

    This implies $\sin(\pi t) = 0$ exactly when $t$ is a non-negative integer.

    So we conclude that the instantaneous rate of change is equal to $0$ when $t$ is any non-negative integer.

#### Example 4—Part D

Water is flowing in and out of a reservoir tank. The volume of water, in litres, in the tank at time $t$, in hours, is modelled by the equation $V(t) = 100 \cos(\pi t) + 150$.

At what times $t$, satisfying $1 \leq t \leq 2$, does the rate of change of the volume of water have a *magnitude* of $\left(50 \sqrt{2} \right)\pi$ litres per hour?

??? success "Solution"

    This question is asking for a magnitude, and so the rate could be positive or negative.

    Here we need to find $t$ such that $1 \leq t \leq 2$ and $\lvert V'(t) \rvert = \left(50 \sqrt{2} \right)\pi$. We have

    $$
    \lvert V'(t)\rvert = \lvert -100\pi \sin(\pi t)\rvert = 100 \pi~ \lvert \sin(\pi t) \rvert
    $$

    and so $\lvert V'(t)\rvert = \left(50 \sqrt{2} \right)\pi$ if

    $$
    \left(50 \sqrt{2} \right)\pi = 100 \pi~ \lvert \sin(\pi t)\rvert
    $$

    or

    $$
    \lvert \sin(\pi t)\rvert = \frac{50 \sqrt{2} \pi}{100 \pi} = \frac{\sqrt{2}}{2}
    $$

    From the $1 \text{-} 1 \text{-} \sqrt{2}$ or $\dfrac{\pi}{4} \text{-} \dfrac{\pi}{4} \text{-} \dfrac{\pi}{2}$ special triangle, we have $\sin\left(\dfrac{\pi}{4}\right) = \dfrac{1}{\sqrt{2}} = \dfrac{\sqrt{2}}{2}$.

    So, the reference angle is $\dfrac{\pi}{4}$.

    We want $t$ such that $\lvert \sin(\pi t)\rvert = \frac{\sqrt{2}}{2}$, so we want to find $t$ such that $\sin(\pi t) = \pm \dfrac{\sqrt{2}}{2}$. This occurs when

    $$
    t = \dfrac{1}{4}, \ \dfrac{3}{4}, \ \dfrac{5}{4}, \ \dfrac{7}{4},\ \dfrac{9}{4}, \ldots
    $$

    Since we are restricted to the interval $1 \leq t \leq 2$, we have only $2$ times that work: $t = \dfrac{5}{4}$ and $t = \dfrac{7}{4}$.

    So, we conclude that the rate of change has a magnitude of $\left(50 \sqrt{2} \right)\pi$ L per hour at $t = 1.25$ hours and $t = 1.75$ hours.

## Lesson Part 5

### Examples

#### Example 5

Consider the graph of $y = e^{-x}$ for $x \geq 0$.

There are infinitely many rectangles having vertices arranged as follows: one vertex is at the origin, one vertex is on the positive $y$-axis, one vertex is on the positive $x$-axis, and one vertex lies on the curve $y=e^{-x}$.

Find the largest possible area of such a rectangle.

??? success "Solution"

    This question involves optimization. So in particular, we're going to be looking for extreme values of a function. This corresponds to when the derivative of the function is $0$ or does not exist. Here is a possible solution:

    ![](../../../assets/cemc/calculus-and-vectors/44edec42-rec_7.png)

    Any rectangle of this form has a vertex at the point $(0,0)$ and a vertex on the positive $x$-axis, say at $(x,0)$, for some $x\gt 0$. Once we've fixed these two vertices, the other two vertices are decided. To form a rectangle, another vertex must lie above the point $(x,0)$ on the graph $y=e^{-x}$; this point must be $(x,e^{-x})$. Similarly, the final vertex must lie above the origin at $(0,e^{-x})$. We see that the rectangle has width $x$ and height $e^{-x}$.

    If we let A(x) denote the area of this particular rectangle, the area of this rectangle is given by the formula

    $$
    A(x) = \underbrace{\quad x\quad}_{\text{width}} \underbrace{\quad e^{-x}\quad}_{\text{height}}
    $$

    This function allows us to compute the area of any of these rectangles given the $x$-value of the point lying on the $x$-axis.

    We're asked to find the largest possible area of such a rectangle. So we need to find the maximum value of the area function $A(x)= xe^{-x}$ for $x \geq 0$. To do so, we need to consider rates of change.

    Consider the derivative of the area function, $A'(x)$.

    Using the product rule and the chain rule, we find

    $$
    \begin{align*} A'(x) & = x \dfrac{d}{dx}\Big(e^{-x}\Big) + e^{-x}\dfrac{d}{dx}\Big(x\Big), & \text{using the product rule} \\ & = x ~(-e^{-x}) +e^{-x}~(1), & \text{using the chain rule on }\dfrac{d}{dx}\Big(e^{-x}\Big)\\ & = e^{-x} - x e^{-x} \\ & = e^{-x}(1-x) \end{align*}
    $$

    Since $e^{-x} \gt 0$ for all $x$ (since $e^{-x}$ is an exponential), we have $A'(x)=0$ if and only if $1-x=0$, so $x=1$.

    Therefore we have a local extreme at $x=1$. Our hope is that this is indeed a maximum.

    Since $A'(x) \gt 0$ for $x\lt 1$ and $A'(x) \lt 0$ for $x \gt 1$, $A(x)$ has a local *maximum* at $x=1$.

    (In fact, the absolute maximum of $A(x)$ occurs at $x=1$.)

    Calculating the area of the rectangle corresponding to $x=1$, we get

    $$
    A(1) = (1)e^{-1} = \dfrac{1}{e} \approx 0.368
    $$

    Therefore, the largest area that can be achieved is $\dfrac{1}{e} \approx 0.368$ units squared.

    Note: No matter how large we make the width of the rectangle, we cannot obtain an area larger than the area acheived with a width of $1$. Does this make sense? How would this question change if, instead, we were asked to maximize the perimeter of the rectangle?

## Exercises

1.  The number of cells in a culture at time $t$, in hours, is modelled by the equation

    $$
    N(t) = 500 e^{\frac{t}{20}}, t \geq 0
    $$

    <!-- -->

    a.  What is the initial number of cells in the culture at $t=0$?
    b.  Determine the rate of change in the number of cells at any time $t$.
    c.  How fast was the number of cells changing when $t=10$ and $t = 40$?

2.  The position of a toy car $t$ seconds after being released is modelled by $s(t) = 110(1 - 0.75^{t})$ where $s$ is measured in centimetres and $0 \leq t \leq 20$.

    <!-- -->

    a.  Determine the velocity of the car at time $t$.
    b.  Determine the velocity and the acceleration of the car after $10$ seconds. Round your answers to one decimal place.

3.  The concentration of a medication in the bloodstream, $t$ hours after ingestion, is modelled by the function

    $$
    C(t) = e^{-0.06t} - e^{-0.44t}
    $$

    <!-- -->

    a.  Find the rate at which the concentration is changing after $2$ hours. Round your answer to two decimal places.
    b.  At what time $t$ does the concentration begin to decrease? Round your answer to two decimal places.

4.  A new species of fish is introduced into a pond where there will be competition for space and food. The number of fish in the pond $t$ years after the initial introduction is modelled by the equation

    $$
    P(t) = \frac{48}{2+ 10e^{-t}}
    $$

    <!-- -->

    a.  Find the rate of change of the population at time $t$.
    b.  Determine what happens to the rate of change of the population over time by evaluating $\displaystyle \lim_{t\rightarrow \infty} P'(t)$.

5.  The charge, in Coulombs, in an electrical circuit at time $t$, in seconds, is modelled by the function $Q(t) = e^{-t}\Big(\sin(t) - 3\cos(t)\Big)$. The current in the circuit, measured in Coulombs per second (or Amperes), is the derivative of the charge with respect to time, $\dfrac{dQ}{dt}$.

    <!-- -->

    a.  Find a formula for the current in the circuit at any time $t$.
    b.  Find the current in the circuit at $t = 1$ seconds, and $t = 3$ seconds. Round your answers to two decimal places.
    c.  At what time $t \in [0,3]$ is the current equal to zero? Round your answer to two decimal places.

6.  The position of a particle, with respect to an initial point, after $t$ seconds is given by the function $s(t) = t^{2}-2t + \ln(t+1)$ where $s$ is measured in meters.

    <!-- -->

    a.  What is the velocity of the particle after $2$ seconds?
    b.  After how many seconds has the acceleration of the particle reached $1.96$ m/s<sup>2</sup>?

7.  The number of daylight hours in Vancouver on the $d^{th}$ day of the year can be modelled by the function

    $$
    L(d) = 12.5 + 4\cos\left[\frac{2\pi}{365}\left(d-173\right)\right]
    $$

    Assume that February has $28$ days.

    <!-- -->

    a.  Approximately how many daylight hours can be expected on March $1^{st}$ and December $1^{st}$? Round to the nearest hour.
    b.  Are the number of daylight hours increasing or decreasing on March $1^{st}$? At what rate are they changing? Round your answer to two decimal places.
    c.  Are the number of daylight hours increasing or decreasing on December $1^{st}$? At what rate are they changing? Round your answer to two decimal places.

8.  A spring is hung on a hook and a mass is hung on the lower end of the spring. When the mass is pulled downward and then released, it oscillates up and down. As time goes on, the amplitude of the oscillations decreases and the vertical position of the mass can be modelled by the function

    $$
    s(t) = 5 e^{-t} \sin(2\pi t)
    $$

    where $t \geq 0$ is measured in seconds and $s$ is measured in centimetres. Observe that $s(0) = 0$.

    <!-- -->

    a.  When is the vertical velocity of the mass equal to zero? What is the vertical position of the mass at the first three instants when the vertical velocity is zero? Answer to the nearest millimetre.
    b.  What is the minimum positive integer $n$ with the property that the mass no longer oscillates more than $2.5$ millimetres from its initial position $s(0)=0$ after time $t=n$. Justify your answer.

??? success "Answers"

    1.  <!-- -->

        a.  $500$ cells
        b.  $25 e^{\frac{t}{20}}$ cells per hour
        c.  $25\sqrt{e} \approx 41$ cells per hour; $25e^{2} \approx 185$ cells per hour

    2.  <!-- -->

        a.  $v(t) = -110(0.75)^{t}\ln(0.75)$
        b.  $v(10) \approx 1.8 \text{ cm}/\text{s}$; $a(10) \approx -0.5 \text{ cm}/\text{s}^{2}$

    3.  <!-- -->

        a.  $0.13$
        b.  $5.24$ hours

    4.  <!-- -->

        a.  $P'(t) = \dfrac{480e^{-t}}{(2+10e^{-t})^{2}}$
        b.  The rate of change approaches zero as $t \rightarrow \infty$

    5.  <!-- -->

        a.  $\dfrac{dQ}{dt} = 2e^{-t}\Big(\sin(t) + 2\cos(t)\Big)$
        b.  $1.41$ Amperes; $-0.18$ Amperes
        c.  $t \approx 2.03$ seconds

    6.  <!-- -->

        a.  $\dfrac{7}{3}$ m/s
        b.  After $4$ seconds

    7.  <!-- -->

        a.  $11$ hours; $9$ hours
        b.  Increasing at a rate of $0.06$ hours per day
        c.  Decreasing at a rate of $0.02$ hours per day

    8.  <!-- -->

        a.  $t = \dfrac{1}{2\pi} \Big( \tan^{-1}(2\pi) \Big) + \dfrac{k}{2}, k \in \mathbb{Z}$; $39$ mm; $-24$ mm; $15$ mm
        b.  $n=3$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $v(t) = s'(t) = 110[-(0.75)^{t} \ln(0.75) ]= -110 (0.75)^{t} \ln(0.75)$

        b.  $v(10) = -110 (0.75)^{10}\ln(0.75) \approx 1.8$ cm/s

            $a(t) = v'(t) = -110 (0.75)^{t} (\ln(0.75))^{2}$

            $a(10) = -110 (0.75)^{10} (\ln(0.75))^{2} \approx -0.5$ cm/s<sup>2</sup>

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $P(t) = \dfrac{48}{2+ 10e^{-t}}= 48(2 + 10e^{-t})^{-1}$, we diferentiate using the power rule and the chain rule:

            $$
            \begin{align*} P'(t) &= 48(-1)(2 + 10e^{-t})^{-2} (10e^{-t})(-1) \\ &= \frac{480e^{-t}}{(2+10e^{-t})^{2}} \end{align*}
            $$

        b.  &nbsp;

            $$
            \begin{align*} \displaystyle \lim_{t \rightarrow \infty} P'(t) &= \lim_{t \rightarrow \infty} \frac{480e^{-t}}{(2+10e^{-t})^{2}}\\ &= 480 \lim_{t \rightarrow \infty} \frac{e^{-t}}{(2+10e^{-t})^{2}} \\ &= 480 \left[ \frac{0}{\Big(2+10(0)\Big)^{2}}\right] & \text{since } \displaystyle \lim_{t\rightarrow \infty} e^{-t} = 0 \\ &= 480 \left(\frac{0}{4}\right)\\ &= 0 \end{align*}
            $$

            Therefore, the rate of change approaches zero and hence the number of fish in the pond levels off over time.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  We have $v(t) = s'(t) = 2t - 2 + \dfrac{1}{t+1}$ and so $v(2) = 2(2) - 2 + \dfrac{1}{2+1} = \dfrac{7}{3}$ m/s.

        b.  Differentiating, we get $a(t) = v'(t) = 2 - \dfrac{1}{(t+2)^{2}}$. We need to find $t$ for which $a(t) = 1.96$. Solving this equation gives:

            $$
            \begin{align*} a(t) &= 2 - \frac{1}{(t+1)^{2}} = 1.96 \\ 0.04 &= \frac{1}{(t+1)^{2}} \\ (t+1)^{2} &= 25 \\ t+1 &= \pm 5\\ t &= -6, 4 \end{align*}
            $$

            Since we want $t \geq 0$, we have $t = 4$ seconds. Therefore, the acceleration of the particle reaches $1.96$ m/s<sup>2</sup> after $4$ seconds.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The vertical velocity is the derivative of the vertical position function with respect to time. Using the product rule, we differentiate to get:

            $$
            \begin{align*} v(t) = s'(t) &= 5 e^{-t}\left[\cos(2\pi t) (2\pi)\right] + (-5e^{-t})\sin(2\pi t) \\ &= 5 e^{-t}\Big(2\pi \cos(2\pi t) - \sin(2\pi t)\Big) \end{align*}
            $$

            Since $5e^{-t} \neq 0$, we have $v(t) = 0$ if and only if

            $$
            \begin{align*} 2\pi \cos(2\pi t) - \sin(2\pi t) &= 0 \\ 2\pi \cos(2\pi t) &= \sin(2\pi t)\\ \tan(2\pi t) &= 2 \pi \\ 2 \pi t &= \tan^{-1}(2\pi) + k \pi, k \in \mathbb{Z}\\ t &= \frac{1}{2\pi} \Big( \tan^{-1}(2\pi) \Big) + \frac{k\pi}{2\pi}, k \in \mathbb{Z}\\ t &= \frac{1}{2\pi} \Big( \tan^{-1}(2\pi) \Big) + \frac{k}{2}, k \in \mathbb{Z} \end{align*}
            $$

            The first three times $t \geq 0$ for which $v(t) =0$ are the following:

            $$
            \begin{align*} t_{1} &= \frac{1}{2\pi} \tan^{-1}(2\pi) \approx 0.22 \text{ seconds}\\ t_{2} &= \frac{1}{2\pi} \tan^{-1}(2\pi) + \frac{1}{2} \approx 0.72 \text{ seconds}\\ t_{3} &= \frac{1}{2\pi} \tan^{-1}(2\pi) + 1 \approx 1.22\text{ seconds} \end{align*}
            $$

            and the vertical positions of the mass at these times are

            $$
            \begin{align*} s(t_{1}) &= s(0.22) \approx 3.94 \text{ cm} = 39 \text{ mm}\\ s(t_{2}) &= s(0.72) \approx -2.39 \text{ cm}= -24 \text{ mm}\\ s(t_{3}) &= s(1.22) \approx 1.45 \text{ cm}= 15 \text{ mm} \end{align*}
            $$

        b.  Every time $t\geq 0$ from part a) for which $v(t)=0$ corresponds to a local extreme of the position function $s(t)$. We can verify that the first local extreme, occurring at $t_{1} \approx 0.22$ seconds, is a local maximum, the second, occurring at $t_{2} \approx 0.72$ seconds, is a local minimum, and these continue to alternate as time goes on. Calculating a few more minimum and maximum values, occurring at the critical points found in part a), we get the following:

            | Critical Point | Position |
            | --- | --- |
            | $x \approx 0.22$ | $s(0.22) \approx 39$ |
            | $x \approx 0.72$ | $s(0.72) \approx -24$ |
            | $x \approx 1.22$ | $s(1.22) \approx 15$ |
            | $x \approx 1.72$ | $s(1.72) \approx -9$ |
            | $x \approx 2.22$ | $s(2.22) \approx 5$ |
            | $x \approx 2.72$ | $s(2.72) \approx -3$ |
            | $x \approx 3.22$ | $s(3.22) \approx 2$ |

            Using these values, we make the following sketch of the position function $s(t), t\geq 0$: ![sinusoidal curve passing through points given in table; major features described in solution](../../../assets/cemc/calculus-and-vectors/1226a973-solution8b.png)

            We see that there are values of $t \lt 3$ for which $\left\lvert s(t) \right\rvert \gt 2.5$ mm. Since the oscillating function $\sin(2\pi t)$ in the position function $s(t)$ is multiplied by the decreasing function $e^{-t}$, the magnitude of the local extremes will continue to decrease as time increases. We conclude that we will have $\left\lvert s(t) \right\rvert \leq \left\lvert s(3.22) \right\rvert \approx 2$ mm for all $t \geq 3.22$. In fact, from the graph we see that $s(t) \leq \left\lvert s(3.22) \right\rvert$ for all $t \geq 3$.

            Therefore, the integer we are looking for is $n = 3$.
