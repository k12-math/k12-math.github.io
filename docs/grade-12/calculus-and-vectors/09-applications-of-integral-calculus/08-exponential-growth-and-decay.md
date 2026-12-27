---
title: "Exponential Growth and Decay"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/276"
course: "Calculus and Vectors"
---

# Exponential Growth and Decay

## Lesson Part 1

### Introduction

Many physical quantities increase or decrease at a rate proportional to the amount of the quantity that is present.

Examples:

<!-- -->

-   The natural law of population growth states that the rate at which a population grows is proportional to the size of the population.
-   A radioactive substance, such as carbon-$14$, decays at a rate proportional to the amount of the substance remaining.
-   Newton's law of cooling states that the rate at which the temperature of an object changes is proportional to the object's current temperature (relative to the constant surrounding temperature).

In this module, we will model each of these situations using a differential equation and examine the solutions.

### The Natural Law of Population Growth

The natural law of population growth is based on the assumption that the rate at which the number of individuals in a population, $P$, is growing at time $t$ is proportional to the size of the population at time $t$.

We have seen that this situation can be modelled by the following differential equation:

$$
\dfrac{dP}{dt} = kP
$$

where $k$ is some positive constant.

This differential equation is saying that if a population function, $P$, satisfies the natural law, then the rate of change of the population is equal to a constant times the population function itself. The constant, $k$, will depend on the particular individuals in the population. In particular, we're saying that the larger the population, the larger the growth. Now this makes intuitive sense because more individuals in a population should correspond to more offspring being produced.

To get a feel for what solutions to this differential equation look like, we will consider the direction field. Since this constant $k$ varies, in order to look at an exact direction field, we need to fix the value of $k$. Here is the direction field corresponding to $k = 0.2$, along with a sketch of a few solutions.

![](../../../assets/cemc/calculus-and-vectors/e7dab4cb-popcombined.png)

These solutions are, of course, curves or functions that satisfy $\dfrac{dP}{dt} = kP$. Now, if you look at the given solutions, you'll notice that if $P(0)$ is positive, then we get a curve growing in the positive direction. If $P(0)$ is negative, then we get a curve growing in the negative direction. And in the case where $P(0)=0$, in other words, the curve goes through the origin, we have the constant solution $y=0$.

Mathematically, each of these curves is a valid solution to $\dfrac{dP}{dt} = kP$, but we need to rule out some solutions based on the physical situation that is being modelled. In particular, we don't want to have negative population.

Recall that we verified that every function in the family

$$
P(t) = Ce^{kt}
$$

(where $C$ is any constant) is a solution to the given differential equation. (In the next module we will prove that these are the only solutions!) So the curves sketched in our direction field are particular functions from this given family. Since the exponential is always positive, the constant $c$ determines whether the population function is positive or negative.

Consider three cases:

<!-- -->

-   If $C \gt 0$, then $P(t) \gt 0$ for all $t$ (i.e., one of the curves that lies above the $t$-axis).
-   If $C = 0$, then we have the solution $P(t) = 0$ (i.e., the constant solution).
-   If $C \lt 0$, then $P(t) \lt 0$ for all $t$ (i.e., one of the curves that lies below the $t$-axis).

We ignore any solution for which the population is negative, so we restrict ourselves to the solutions where $C \geq 0$. The case of $c=0$ is a special case. It could represent a population function, but it's not a very interesting one. This is the population that starts with $0$ individuals and then, of course, remains at $0$ individuals forever.

Also, we will start with an initial time of $t = 0$ and only concern ourselves with the population at times greater than $t = 0$.

Here is a picture of a few members of the family of solutions $P(t) = Ce^{0.2t}$ for $C \geq 0$ and $t \geq 0$.

![4 solution curves intersecting the y axis above zero while increasing exponentially](../../../assets/cemc/calculus-and-vectors/e9884d0d-popnrestricted.png)

What are the physical meanings of the constants $C$ and $k$?

If we substitute $t = 0$ into the equation $P(t) = Ce^{kt}$, then we get

$$
\begin{align*} P(0) &= Ce^{k(0)}\\ &= Ce^0\\ &= C \end{align*}
$$

So $P(0)=C$. The physical interpretation here, of course, is that $C$ is the initial population.

To reflect this fact, we will *rename* this constant as $C = P_0$ (the initial population at time $t = 0$.)

The constant $k$ is the growth constant, and it will depend on the individuals of the particular population; the larger the $k$ value, the faster the population will grow.

## Investigation - Growth

See the investigation in the side navigation.

## Lesson Part 2

### Examples

Let's see an example of population growth.

#### Example 1

The population on planet earth was estimated to be $3.5$ billion in $1968$, and it had approximately doubled by $2012$. Assuming that the earth's population obeys the natural law of population growth, find a formula for $P(t)$ (in billions of people) where $t = 0$ (in years) corresponds to the year $1968$. What will the approximate population be in $2020$?

??? success "Solution"

    Since, by assumption, $P(t)$ satisfies the natural law of population growth, we have $P(t) = P_{0}e^{kt}$ where $P_0$ is the initial population (at $t = 0$) and $k$ is some (unknown) positive constant.

    We can use the information given in the question to find both $P_0$ and $k$.

    Well, first, we are given the initial population. In $1968 \ (t = 0)$, the population estimate was $3.5$ billion, so we have

    $$
    P(0) = 3.5 = P_0
    $$

    Therefore, our equation is $P(t) = 3.5e^{kt}$ for some $k \gt 0$.

    Now we need to find the value of $k$. To do so, we need to use the second piece of information that we were given. In particular, the fact that the population had approximately doubled by $2012$. In $2012$, $44$ years later, the population estimate was $2 \times 3.5 = 7$ billion, so we have $P(44) = 7$.

    We can use this data point to solve for $k$:

    Well, we substitute $t=44$ into our equation, and we get

    $$
    P(44) = 3.5\times e^{k(44)}
    $$

    We're told that this is equal to $7$, so:

    $$
    3.5\times e^{k(44)}=7
    $$

    Now, dividing this equation by $3.5$ we get:

    $$
    e^{44k}= \dfrac{7}{3.5} = 2
    $$

    To solve for $k$, the next step is to take the natural log of both sides:

    $$
    \ln\left( e^{44k} \right)=\ln(2)
    $$

    Dividing by $44$, we get a final answer for $k$

    $$
    k=\dfrac{\ln(2)}{44} \approx 0.016
    $$

    So $0.016$ is our population growth constant for the population of the earth.

    Therefore, the population function is

    $$
    P(t) = 3.5e^{\frac{\ln(2)}{44}t} \approx 3.5e^{0.016t}
    $$

    We can use this function to approximate the population at any time $t \gt 0$.

    The question's asking us to estimate the population on the earth in $2020$, so we need to find the value of $P(t)$ for $t$ corresponding to the year $2020$.

    Since $2020 - 1968 = 52$, we need to calculate $P(t)$ at $t=52$:

    $$
    P(52) = 3.5e^{\frac{\ln(2)}{44}(52)} \approx 7.94
    $$

    We predict that the population will be approximately $7.94$ billion in $2020$. So if you can remember this number until $2020$, you can actually check how good our approximation was—good luck with that!

    So one thing to note here is that we actually used the exact value of $k$ in the calculation in order to get the best approximation of $P(52)$. Generally, it's better to do this, if possible. Instead of using the approximate value of $0.016$, try and hold onto the exact value of $k$ until the last step.

    Observe that, in this question, the “doubling time” for the earth's population was $44$ years and $k = \dfrac{\ln(2)}{44}$. Well, $2$ is there because we're talking about a doubling time, and $44$ is there because it's the doubling time for the population. This is true in general. Given the doubling time of a particular population, whose growth obeys the natural law, we can calculate the growth constant by

    $$
    k = \dfrac{\ln(2)}{\text{doubling time}}
    $$

### Summary

**Remark:** Many other physical and social situations follow the natural law that the growth rate of a quantity is proportional to the amount present. You will see examples of this in the exercises.

Natural (or Exponential) Growth: If $y(t)$ satisfies the differential equation $\dfrac{dy}{dt} = ky$ for some positive constant $k$, then $y(t) = y_{0}e^{kt}$ where $y_0 = y(0)$.

## Lesson Part 3

### Radioactive Decay

When the nucleus of an unstable atom emits some of its mass as radiation, the remaining parts of the atom reform into an atom of some new element. This process is called radioactive decay. Scientific experiments have revealed that the rate at which a radioactive substance decays is proportional to the amount of the radioactive substance that remains in the sample. Again, we can model this situation using a differential equation.

If we let $m(t)$ be the mass of the radioactive substance at time $t$, then we want to express that the rate $\dfrac{dm}{dt}$ is proportional to the mass present. In other words, this situation can be modelled by the following differential equation:

$$
\dfrac{dm}{dt} = -\lambda m
$$

where $\lambda$ is a positive constant.

This equation is essentially the same as the model of population growth, but we have a negative sign because the quantity is *decreasing* instead of *increasing*.

Let's have a look at the direction field for $\lambda = 0.2$, along with a sketch of a few solutions. Do you see some similarities between the curves corresponding to radioactive decay and the curves corresponding to population growth?

![If m of 0 is positive, we have decaying curve in the positive direction. If m of 0 is negative, we have a decaying curve in the negative direction. If m of 0 is 0, we have a constant solution y=0.](../../../assets/cemc/calculus-and-vectors/29aa4a03-decaycombined.png)

As we might expect, the solutions to this differential equation for radioactive decay are related to the solutions for population growth. After all, the differential equations are almost the same, except for a negative sign.

More precisely, for $k = \lambda$ (here we have $k=\lambda=0.2$), if we reflect a solution to the equation for radioactive decay in the $y$-axis, then we get a solution to the equation for poplation growth.

Can you see why this must be the case, either by looking at the two differential equations, or looking at the formulas for the solutions?

![Direction fields for population growth and radioactive decay for lambda equals k equals 0.2](../../../assets/cemc/calculus-and-vectors/3385b1fe-popanddecay.png)

It is easy to check that every function in the family $m(t) = Ce^{-\lambda t}$, where $C$ is any constant, is a solution to the differential equation

$$
\dfrac{dm}{dt} = -\lambda m
$$

where $\lambda \gt 0$.

Again, since we have a real-world situation in mind, we restrict the family of solutions to reasonable solutions. For example, we don't want to talk about negative mass or negative time, so we will take $C \geq 0$ and $t \geq 0$.

Here is a picture of a few members of this restricted family of solutions.

![4 solution curves intersecting the y axis below zero while decreasing exponentially](../../../assets/cemc/calculus-and-vectors/fdde9d09-decayrestricted.png)

What is the physical interpretation of $C$ in this case? If we substitute $t=0$ into our equation, we get $m(0) = C$ (the initial mass of the radioactive substance). To reflect this, we will relabel the constant $C$ as $m_0$. In other words, $C = m(0) = m_0$.

What about the constant $\lambda$? The constant, $\lambda$, is called the decay constant and just like $k$ depended on the individuals in the population, $\lambda$ depends on the particular radioactive substance in the experiment (some substances decay faster than others).

Scientists often express the decay constant, $\lambda$, in terms of the half-life of the substance; that is, the time required for half of any given quantity to decay.

For example, the half-life of carbon-$14$ is $5730$ years, while the half-life of radium-$226$ is $1601$ years. So this means that if, for example, I started with $100$ milligrams of carbon-$14,$ then after $5730$ years, I would be left with half, i.e., $50$ milligrams of the sample. Whereas if I had a sample of radium-$226$ that weighed the same $100$ milligrams, then it would only take $1601$ years to be reduced to $50$ milligrams.

## Investigation - Decay

See the investigation in the side navigation.

## Lesson Part 4

### Carbon Dating

One remarkable application of the mathematical modelling of radioactive decay is the process of carbon dating. It is very likely that at some point, you've come across a story involving an archaeologist who unearths an ancient artifact, which scientists find to be thousands of years old. Perhaps they are able to say with some certainty that the artifact is $5000$ years old. How are they able to estimate the age of the object?

If the discovered artifact was made, at least in part, of living materials, such as bone, or wood, or plant fibers, then the age of the artifact can often be estimated by studying the current levels of carbon-$14$ in the artifact. Carbon dating allows scientists to estimate the age of many ancient artifacts of biological origin by studying the decay of carbon-$14$ atoms.

In the exercises, you will use this idea to estimate the age of a fossil and explore the error associated with such an estimate. For now, let's start with a straightforward example to study the radioactive decay of carbon atoms.

### Examples

Let's see an example of radioactive decay.

The radioactive isotope carbon-$14$ is present in small quantities in all life forms and it is constantly replenished until the organism dies. Scientists can measure the amount of carbon-$14$ in any living organism, and this amount stays relatively constant throughout its life. After death, however, the amount starts to decrease because it's not being replenished by the organism. So scientists can measure the time of death of an organism by measuring how much carbon-$14$ is left.

After lots of experiment, scientists know approximately how fast carbon-$14$ atoms decay. It is known that after death, the carbon-$14$ atoms in an organism decay into stable atoms at a rate proportional to the present amount of carbon-$14$. So this satisfies our differential equation from before.

#### Example 2—Part A

Given that the half-life of carbon-$14$ is $5730$ years, find the decay constant, $\lambda$.

??? success "Solution"

    Scientists often use a half-life to explain how fast an isotope will decay. But for our equation for radioactive decay, we need the constant $\lambda$. Recall that we have $m(t) = m_{0}e^{-\lambda t}$, where $m_{0} = m(0)$ (the initial mass of the substance) and where $\lambda$ is the decay constant for carbon-$14$.

    Since the half-life of carbon-$14$ is $5730$ years, we have that, after $5730$ years, half of the sample will have decayed. Unfortunately, we're not given the actual mass of the sample, so we have to work without it. Well, we know that the initial mass is $m_0$, and so

    $$
    m(5730) = \frac{1}{2}m_{0}
    $$

    We can use this data point to find $\lambda$. Substituting this into the equation for $m(t)=m_0 e^{-\lambda t}$, we get

    $$
    m(5730) = m_{0}e^{-\lambda (5730)} = \frac{1}{2}m_{0}
    $$

    Or we could write:

    $$
    \dfrac{1}{2}m_0 = m_0 e^{-\lambda (5730)}
    $$

    Notice that we have a common factor of $m_0$ on both sides, and so we can cancel it. This means that we don't actually need to know the value of $m_0$ to find lambda.

    $$
    \dfrac{1}{2} = e^{-5730\lambda}
    $$

    To solve for $\lambda$, first we take the natural log of both sides of the equation:

    $$
    \begin{align*} \ln\left(\dfrac{1}{2}\right)&=\ln\left(e^{-5730\lambda}\right)\\ -\ln(2)&=-5730\lambda \end{align*}
    $$

    Dividing through by this half-life, we get

    $$
    \lambda = \dfrac{\ln(2)}{5730} \approx 0.00012
    $$

    Again, we see the relationship between the constant lambda and the half-life, just like we did with the constant $k$ and the doubling time. This solution shows that the decay constant, $\lambda$, does not depend on the initial amount for carbon-$14$ in a given sample ($m_{0}$) and can be calculated by the equation

    $$
    \lambda = \dfrac{\ln(2)}{\text{half-life}}
    $$

#### Example 2—Part B

If a sample of carbon-$14$ had an initial mass of $100$ mg, then what was the mass of the sample after $1000$ years? At what time $t$ will there be $20$ mg remaining?

??? success "Solution"

    Let's start with the first question. From part a, we have the decay constant, $\lambda$ for our formula. It remains to find the constant $m_0$, but that's given to us in the question. The initial mass is $100$ mg, and so $m(0) = m_{0} = 100$. Therefore, the formula for the mass at any time $t \geq 0$, is

    $$
    m(t) = 100e^{-\lambda t}
    $$

    where $\lambda = \dfrac{\ln(2)}{5730}$.

    To find the mass after $1000$ years, we need to calculate $m(1000)$:

    $$
    \begin{align*} m(1000) & = 100e^{-\lambda (1000)}\\ & =100e^{\frac{\ln(2)}{5730}(1000)} & \text{substitute }\lambda=\frac{\ln(2)}{5730}\\ & \approx 100e^{-0.12}\\ & \approx 88.6 \text{ mg} \end{align*}
    $$

    So we conclude that after $1000$ years, there will be $88.6$ mg of our carbon-$14$ sample left.

    Now, let's do the second part of the question. We're asking for the time, $t$, at which there will be exactly $20$ mg remaining. So, instead of asking for the mass at a given time, $t$, we're asking to find a time with a given mass. So, we need to solve for $t$ in the equation

    $$
    m(t) = 100e^{-\lambda t} = 20
    $$

    Don't forget here that $\lambda$ is a known value.

    Solving, we get

    $$
    \begin{align*} e^{-\lambda t} & = \dfrac{20}{100}\\ e^{-\lambda t} & = \dfrac{1}{5}\\ -\lambda t & = \ln\left(\dfrac{1}{5}\right)\\ -\lambda t & = -\ln(5)\\ t & =\dfrac{\ln(5)}{\lambda}\\ & = \ln(5) \dfrac{5730}{\ln(2)} \approx 13~305 \text{ years} \end{align*}
    $$

    Therefore, the time at which there will be exactly $20$ mg remaining is approximately $13~305$ years.

### Summary

**Remark**: Many other physical and social situations follow the natural law that the rate of decay of a quantity is proportional to the amount remaining. You will see examples of this in the exercises.

Natural (or Exponential) Decay: If $y(t)$ satisfies the differential equation $\dfrac{dy}{dt} = -\lambda y$ for some positive constant $\lambda$, then $y(t) = y_{0}e^{-\lambda t},$ where $y_{0} = y(0)$.

## Lesson Part 5

We'll finish off this module with a discussion of what's called Newton's law of cooling.

### Newton's Law of Cooling

Coffee left in a cup will eventually cool to the temperature of the air in the surrounding room.

Newton's law of cooling states that the rate at which the temperature of an object changes is proportional to the difference between the object's temperature and the temperature of the surrounding medium.

Let $T(t)$ be the temperature of an object at time $t$ and let $T_{s}$ be the surrounding temperature—a constant.

Newton's law of cooling says that $T$ satisfies the following differential equation:

$$
\dfrac{dT}{dt} = -k(T - T_{s})
$$

for some positive constant, $k$.

So from this differential equation, it says that the rate at which the temperature $T$ is decreasing is proportional to the amount $T-T_s$, which is the current temperature minus the constant surrounding temperature.

Intuitively, this means that really hot coffee is going to cool very quickly. But when it's warm or lukewarm, it's going to cool slower. In other words, the farther the temperature is from the surrounding temperature, the faster the liquid or object will cool.

This equation is essentially in the same form as that for exponential decay. The only problem here is this extra factor of the surrounding temperature. In fact, we observe that

$$
\dfrac{d}{dt}(T) = \dfrac{d}{dt}(T-T_{s})
$$

since $T_{s}$ is a constant.

Then, substituting this last equation into our original equation, $\dfrac{dT}{dt} = -k(T - T_{s})$, we get

$$
\dfrac{dT}{dt} = \dfrac{d}{dt}\left( T - T_{s} \right) = -k\left( T - T_{s} \right)
$$

Therefore, the function $y(t) = T(t) - T_{s}$ satisfies the equation for exponential decay and hence

$$
y(t) = y_{0}e^{-kt}, \quad y_{0} = y(0)
$$

for some $k \gt 0$.

Now, we can unravel this equation to get a formula for our temperature.

Let $y(t) = T(t) - T_{s}$. Then

$$
y(t) = y_{0}e^{-kt}, \quad y_{0} = y(0)
$$

We have $y_{0} = y(0) = T(0) - T_{s}$, so letting $T_{0} = T(0)$, the initial temperature of the substance, this equation becomes

$$
\underbrace{T(t) - T_{s}}_{y(t)} = \underbrace{(T_{0} - T_{s})}_{\substack{\text{initial temp.} \\ \text{difference, }\ y_{0}}} e^{-kt}
$$

Adding $T_s$ to both sides, we get

$$
T(t) = T_{s} + (T_{0} - T_{s})e^{-kt}
$$

By Newton's law of cooling, the formula for the temperature of an object at time $t$ is given by

$$
T(t) = T_{s} + (T_{0} - T_{s})e^{-kt}
$$

where $T_{0}$ is the initial temperature of the object, $T_{s}$ is the (constant) surrounding temperature, and $k$ is a positive constant that depends on the particular object that is cooling.

## Lesson Part 6

### Examples

Let's finish off with an example applying Newton's law of cooling.

#### Example 3

At $8$:$00$ pm one winter night, there is a power failure at your house in Calgary, and your heat does not work without electricity. The evening weather report predicted that the outside temperature will be pretty steady at $-15^{\circ}C$ overnight. Before the outage, your programmable thermostat held the house at a constant $20^{\circ}C$. By midnight, the temperature has dropped to $16^{\circ}C$.

Assuming that the temperature in your home obeys Newton's law of cooling, estimate what the temperature will be when you get up at $8$:$00$ am, provided the power doesn't come back on.

??? success "Solution"

    Let's do a summary of what's going on here. Before $8$:$00$ pm, your thermostat was at $20^{\circ}C$. At $8$:$00$ pm, the power went out and the house started to cool. By midnight it had cooled from $20^{\circ}C$ to $16^{\circ}C$. We need to use this information to figure out what the temperature will be $12$ hours after the outage, at $8$:$00$ am.

    First, we need to pull all of the relevant information out of this word problem in such a way that we can put it into our formula. Let $t = 0$ be $8$:$00$ pm (the time of the power failure) since we're interested in what happens after that time. We will measure the time in hours. (For example, $12$:$00$ am will be $t = 4$ because it's $4$ hours after $8$:$00$ pm.)

    Now to use the equation for Newton's law, we need to figure out what all the constants are: $T_0$, $T_s$, and $k$.

    Constant surrounding temperature (temperature outside): $T_{s} = -15^{\circ}C$

    Initial temperature (temperature in the house at time of outage): $T_{0} = T(0) = 20^{\circ}C$

    Temperature in the house at $12$:$00$ am: $T(4) = 16^{\circ}C$

    Now let's substitute these known values into the equation for Newton's law of cooling. By Newton's law of cooling, the temperature at time $t$, $T(t)$, is given by the following formula:

    $$
    \begin{align*} T(t) & = T_{s} + (T_{0} - T_{s})e^{-kt} & \text{for some (unknown) }k \gt 0\\ & = -15 + (20 - (-15))e^{-kt} & \text{substituting } T_{s} = -15 \text{ and }T_{0} = 20\\ & = -15 + 35e^{-kt} \end{align*}
    $$

    Here, $k$ is still unknown. But don't forget we have one extra data point sitting here that will allow us to solve for $k$. We will use the data point $T(4) = 16$ to solve for the unknown constant $k$. So, let's substitute $t=4$ into the equation and see what we get.

    We have

    $$
    T(4) = -15 + 35e^{-k(4)} = -15 + 35e^{-4k} = 16
    $$

    So all we need to do is solve this exponential equation for $k$:

    $$
    \begin{align*} 31 & = 35e^{-4k} & \text{adding } 15 \text{ to both sides}\\ e^{-4k} & = \dfrac{31}{35} & \text{dividing by } 35\\ -4k & = \ln\left( \dfrac{31}{35} \right) & \text{taking the natural log}\\ k & = -\dfrac{1}{4} \ln \left( \dfrac{31}{35} \right) & \text{diving by } -4\\ & \approx 0.03 \end{align*}
    $$

    Now we have all the relevant constants in our function, so we can compute the temperature at any time $t \geq 0$.

    Since $t = 0$ is $8$:$00$ pm, the time $t = 12$ ($12$ hours later) corresponds to $8$:$00$ am and hence the temperature of the house at $8$:$00$ am is given by $T(12) = -15 + 35e^{-k(12)}$.

    Since

    $$
    e^{-k(12)} = e^{+\frac{1}{4} \ln\left(\frac{31}{35}\right)(12)} \approx 0.695
    $$

    we have

    $$
    T(12) \approx -15 + 35(0.695) \approx 9.3
    $$

    so the temperature when you get up at $8$:$00$ am, assuming that the heat does not come back on, will be around $9^{\circ}C$.

    Well, it looks like you don't have to worry about your pipes freezing overnight, but it might not be a very pleasant sleep!

## Exercises

1.  Suppose that a colony of bacteria grows according to the natural law of growth with a growth constant of $k = 1.4$. Suppose that the colony initially contains $100$ bacteria.

    <!-- -->

    a.  What is the formula for $P(t)$, the size of the colony at time $t$ (in hours)?
    b.  What is the doubling time of the colony (to the nearest minute)?
    c.  How many bacteria will the colony contain after $12$ hours (to the nearest million)?

2.  The half-life of uranium-232 is approximately $68.9$ years.

    <!-- -->

    a.  What is the decay constant, $\lambda$, of uranium-232 (to two decimal places of accuracy)?

    b.  <!-- -->

        i.  If a sample initially contains $200$ mg of uranium-232, then find the formula for $m(t)$, the amount of uranium-232 (in mg) present at time $t$ (in years).
        ii. How much uranium-232 is present in the sample after $100$ years (to the nearest mg)?

3.  A boiled egg with a temperature of $96^\circ$C is placed under running $15^\circ$C water. After $3$ minutes, the temperature of the egg is $42^\circ$C.

    <!-- -->

    a.  Assuming that the temperature of the egg obeys Newton's law of cooling, what is the formula for the temperature of the egg, $T(t)$, at time $t$, in minutes?
    b.  What will the temperature of the egg be after $10$ minutes (to one decimal place)?

4.  Often, the interest earned by a bank account is added to the account at discrete time intervals. If, instead, the interest is added continuously, at a rate proportional to the amount of money in the account, then the amount, $A(t)$, in the account at time $t$ (in years), satisfies the law of natural growth

    $$
    \dfrac{dA}{dt} = rA
    $$

    where $r$ is the continuous interest rate.

    <!-- -->

    a.  Solutions to this differential equation are of the form $A(t) = A_0 e^{rt}$ for some constant $A_0$. What is the meaning of the constant $A_0$?
    b.  If the continuous interest rate is $5\%$ (that is, $r = 0.05$), then how long (to the nearest year) will it take an amount to double?
    c.  If you open an account with $\$10~000$ and a rate of $3\%$, how much money will you have after $5$ years (to the nearest dollar)?

5.  Ibuprofen is a drug that can be used to reduce inflammation after an injury to the body. Once the drug is ingested, the quantity of the drug in the body decreases rapidly and satisfies the law of natural decay. Usually, half of the drug has been metabolized after approximately $2$ hours have passed since ingestion. Assuming that the injured person ingests $400$ mg of the drug, how many hours will it take to reduce the amount in the body to $50$ mg? Round your answer to the nearest hour.

6.  The isotope Polonium-210 is extremely toxic and has a half-life of approximately $138$ days.

    <!-- -->

    a.  Find the decay constant, $\lambda$, for Polonium-210.
    b.  How many days does it take for $10\%$ of a sample of Polonium-210 to decay?
    c.  One milligram of the isotope is enough to be lethal to a human being. For how many days will a sample initially containing $5$ mg of Polonium-210 be considered lethal?

7.  Suppose that the temperature of a cake is $300^\circ$F when removed from the oven and it cools to $200^\circ$F in $5$ minutes in a room whose temperature is $68^\circ$F. Icing can be applied to the cake (without melting) when the cake reaches a temperature of $75^\circ$F.

    <!-- -->

    a.  Assuming that the cooling of the cake obeys Newton's law of cooling, find the constant $k$ for the cake.
    b.  How long (to the nearest minute) do you need to wait before you ice the cake?
    c.  Suppose that, instead, you put the cake in the refrigerator to cool immediately after taking it out from the oven. If the temperature in the refrigerator is $36^\circ$F, how long (to the nearest minute) do you need to wait before you can ice the cake? Note that the value of $k$ remains the same, as it is instrinsic to the cake itself, not the ambient temperature.

8.  Experimental data shows that the rate of growth of a tumour is proportional to the size of the tumour. Suppose that a certain spherical-shaped tumour is detected with an initial diameter of $2$ mm. One year later, it grows to a diameter of $5$ mm. Assuming that the growth will start to affect the organism once it reaches a diameter of $1$ cm, how long after the initial detection will the effects of the tumour be felt?

9.  The rates of certain chemical reactions depend only on the current concentration of one of the reactants. This type of reaction is called a *first-order reaction*. For example, the change of hydrogen peroxide ($H_2 O_2$) into water $(H_2 O)$ and oxygen molecules $(O_2)$ satisfies the differential equation

    $$
    \dfrac{dA}{dt} = -0.023A
    $$

    where $A(t)$ is the amount of hydrogen peroxide at time $t$ (in hours).

    <!-- -->

    a.  Assuming that we start with $200$ g of hydrogen peroxide, how much of the chemical (to the nearest gram) will remain after $4$ hours?
    b.  After how many hours will there be only $10\%$ of the original hydrogen peroxide remaining?

10. In this exercise, you will examine the effect of a small error during the process of carbon dating. Recall that the isotope carbon-14 is present in all life forms, at a reasonably constant level, and begins to decay once the organism dies. The half-life of carbon-14 is approximately $5730$ years.

    <!-- -->

    a.  Suppose that a fossil found in 2010 CE is estimated to have $20\%$ of its original carbon-14 content. Estimate the year that the organism died.
    b.  Answer part a) again, assuming $19\%$ of the original carbon-14 content is present.
    c.  Answer part a) again, assuming $21\%$ of the original carbon-14 content is present.

11. A detective is called to a crime scene involving a suspicious death. She arrives at the scene at 9:35 PM and her first act is to check the temperature of the victim, obtaining a reading of $28.4^\circ$C. After examining the programmable thermostat in the room, the detective determines that the room has been kept at a constant temperature of $19^\circ$C for the past week. At 10:35 PM, she takes the temperature of the victim again, giving a measurement of $27.3^\circ$C, then she leaves the scene.

    Assuming that the body temperature prior to death was a normal $37^\circ$C, what did the detective conclude about the approximate time of death?

??? success "Answers"

    1.  <!-- -->

        a.  $P(t) = 100e^{1.4t}$
        b.  Approximately $0.5$ hours, or $30$ minutes
        c.  Approximately $198$ million bacteria

    2.  <!-- -->

        a.  Approximately $0.01$

        b.  <!-- -->

            i.  $m(t) = 200e^{\frac{\ln(2)}{68.9} t}$
            ii. Approximately $73$ mg

    3.  <!-- -->

        a.  $T(t) = 15 + 81e^{-0.37t}$
        b.  $17.2^\circ$C

    4.  <!-- -->

        a.  Initial amount in bank account
        b.  Approximately $14$ years for amount to double
        c.  Approximately $\$11~618$ after $5$ years

    5.  $6$ hours

    6.  <!-- -->

        a.  Approximately $0.005$
        b.  Takes approximately $21$ days for $10\%$ of sample to decay
        c.  Sample will be considered lethal for $321$ days

    7.  <!-- -->

        a.  $k = \frac{1}{5} \ln\left( \frac{33}{58} \right) \approx 0.113$
        b.  $31$ minutes
        c.  $17$ minutes

    8.  The effects of the tumour will be felt after approximately one year and $276$ days (approximately $21$ months).

    9.  <!-- -->

        a.  $182$ g
        b.  $4$ days and $4$ hours

    10. <!-- -->

        a.  Around 11 295 BCE
        b.  Around 11 719 BCE
        c.  Around 10 891 BCE

    11. 4:22 PM

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The decay constant is $\lambda = \dfrac{\ln(2)}{\text{half life}} = \dfrac{\ln(2)}{68.9} \approx 0.01$.

        b.  <!-- -->

            i.  Since $m(0) = m_0 = 200$, $m(t) = m_0e^{-\lambda t} = 200e^{-\frac{\ln(2)}{68.9} t} \approx 200 e^{-0.3t}$.
            ii. Substituting, $m(100) = 200e^{-\frac{\ln(2)}{68.9} (100)} \approx 73$ milligrams.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Since $A(0) = A_0e^{r(0)} = A_0$, $A_0$ must be the amount in the bank account at $t = 0$; that is, the initial amount deposited.

        b.  Since $A(t)$ gives the amount in the bank account at time $t$, setting it equal to twice the initial amount, $2A_0$, gives

            $$
            \begin{align*} A(t) &= 2A_0 \\ A_0e^{rt} &= 2A_0 \\ e^{rt} &= 2 \\ t &= \frac{\ln(2)}{r} \\ &= \frac{\ln(2)}{0.05} \\ &\approx 13.86 \end{align*}
            $$

            Therefore, it will take just under $14$ years for an amount to double.

        c.  If the initial amount, $A_0$, is $10~000$ and the rate is $3\%$, then $A(t) = A_0e^{rt} = 10~000e^{rt} = 10~000e^{0.03t}$, so after five years,

            $$
            A(5) = 10~000e^{(0.03)(5)} \approx 11~618.34
            $$

            Therefore, there will be approximately $\$11~618$ in the account after $5$ years.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  The decay constant is $\lambda = \dfrac{\ln(2)}{\text{half life}} = \dfrac{\ln(2)}{138} \approx 0.005$.

        b.  Even though the initial amount is not known, since only a ratio is required, that information is not needed. We want to find the time, $t$, at which $90\%$ of the original amount is left, which means finding $t$ such that $m(t) = 0.9m_0$. Solving,

            $$
            \begin{align*} m(t) &= m_0e^{-\lambda t} \\ m_0 e^{-\lambda t} &= 0.9m_0 \\ e^{-\lambda t} &= 0.9 \\ t = -\frac{1}{\lambda} \ln(0.9) \end{align*}
            $$

            Since $\lambda = \dfrac{\ln(2)}{138}$, then $t = \dfrac{138}{\ln(2)} \ln(0.9) \approx 20.976$. Therefore, it takes approximately $21$ days for $10\%$ of the sample to decay.

        c.  The sample is considered deadly if $m(t) \geq 1$. Now, since the initial amount is $5$ milligrams, $m(t) = 1$ when $5e^{-\lambda t} = 1$, or $t = -\dfrac{\ln\left( \frac{1}{5} \right)}{\lambda} = -\dfrac{138 \ln\left( \frac{1}{5} \right)}{\ln(2)} \approx 320.4$. Therefore, the sample will be considered lethal for $321$ days.

    7.  There is no solution provided for this question.

    8.  Let $S(t)$ be the size of the tumour at time $t$ in years. Since the growth of the tumour obeys the law of natural growth, $S(t) = S_0e^{kt}$, for some positive constant $k$ and $S(0) = S_0$ is the initial size of the tumour.

        When the tumour was first discovered, it was $2$ mm across, so $S_0 = 2$ (using mm as the base unit). One year later, it measured $5$ mm, so $S(1) = 5$. Using these two data points, $k$ can be solved for as follows:

        $$
        \begin{align*} S(1) &= S_0e^{k(1)} \\ 2e^k &= 5 \\ e^k &= \frac{5}{2} \\ k &= \ln\left( \frac{5}{2} \right) \\ &\approx 0.916 \end{align*}
        $$

        We need to find $t$ such that $S(t) = 10$ (since $1$ cm = $10$ mm and mm is our base unit). Solving,

        $$
        \begin{align*} S(t) &= 10 \\ 2e^{kt} &= 10 \\ e^{kt} &= 5 \\ t &= \frac{1}{k} \ln(5) \\ &= \frac{1}{\ln \left( \frac{5}{2} \right)} \ln(5) \\ &\approx 1.756 \end{align*}
        $$

        As $(0.756)(365) \approx 276$, the effects of the tumour will be felt after approximately one year and $276$ days.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Let $\lambda = \dfrac{\ln(2)}{5730}$, the decay constant for carbon-14. Let $t = 0$ be the year that the organism died and let $t = t_1$ correspond to the year 2010 CE. Then, at $t = t_1$, the fossil had $20\%$ of its original carbon-14 content and hence $t_1$ satisfies

            $$
            m(t_1) = m_0e^{-\lambda t_1} = 0.2m_0
            $$

            Thus,

            $$
            e^{-\lambda t_1} = 0.2 \implies t_1 = -\frac{1}{\lambda} \ln(0.2) = -\frac{5730}{\ln(2)} \ln(0.2) \approx 13~305
            $$

            It remains to interpret the result. As $t_1 = 13~305$ years, and corresponds to the year 2010 CE, the time $t = 0$ must correspond to the year 11 295 BCE. Therefore, we estimate that the organism died around 11 295 BCE.

        b.  Repeating the process from part a) with $19\%$ instead of $20\%$,

            $$
            t_1 = -\frac{5730}{\ln(2)} \ln{(0.19)} \approx 13~729
            $$

            giving an estimate for the year of the organism's death as being around $\left\lvert 2010 - 13~729 \right\rvert = 11~719$ BCE (a difference of almost $425$ years from the estimation in part a)).

        c.  Repeating the process from part a) with $21\%$ instead of $20\%$,

            $$
            t_1 = -\frac{5730}{\ln(2)} \ln{(0.21)} \approx 12~901
            $$

            giving an estimate for the year of the organism's death as being around $\left\lvert 2010 - 12~901 \right\rvert = 10~891$ BCE (a difference of almost $830$ years from the estimation in part b)).

    11. There is no solution provided for this question.
