---
title: "Introduction to Differential Equations"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/275"
course: "Calculus and Vectors"
---

# Introduction to Differential Equations

## Lesson Part 1

### In This Module

This module will be an introduction to the topic of differential equations.

<!-- -->

-   We will have an informal introduction to mathematical modelling using differential equations.
-   We will consider a formal definition of a differential equation and what it means for a function to be a solution to a differential equation.

### Introduction

At the start of this unit, we saw that calculus can help to predict the future position of a particle, given its current position and the velocity.

Many of the laws governing the behaviour of the physical world are statements involving the rates of change of quantities. Examples of this include population growth, radioactive decay, the cooling of a substance, Hooke's law for the motion of a spring, and even the appearances of Halley's comet every $76$ years.

More often than not, mathematical modelling of physical or social phenomena results in the study of a particular differential equation. These equations are so named because they'll involve rates of change or derivatives of a quantity.

### Modelling With Differential Equations

#### Population Growth

One model for the growth of a population, under ideal conditions, is based on the reasonable assumption that the growth rate of the population, $P$, at time $t$ is proportional to the size of the population at time $t$. Whether it is a population of people, rabbits, fish, or bacteria, the concept is the same.

The players in this model are, of course, the population size, $P$, the growth rate of the population with respect to time, which will be $\dfrac{dP}{dt}$, and some proportionality constant that depends on the individuals of the particular population. This assumption can be summarized using the equation

$$
\frac{dP}{dt} = k P
$$

where $k$ is some positive constant. This is stating that the rate of change of the population at time $t$ is equal to $k$ times the population at time $t$.

For example, consider a population $P$ of people, with a rate, $t$, measured in years and with $k = 0.5$.

The equation $\dfrac{dP}{dt} = k P$ says that if there are $2$ individuals in the population, $P = 2$, then

$$
\dfrac{dP}{dt} = \dfrac{1}{2}(2) = 1
$$

so the rate of the population is expected to change by $1$ individual per year.

If, instead, there happened to be $10$ individuals in the population, $P = 10$, then

$$
\dfrac{dP}{dt} = \dfrac{1}{2}(10) = 5
$$

so the population is expected to change by $5$ individuals per year.

This equation is called a differential equation since it involves an unknown function $P(t)$ and its derivative, $\dfrac{dP}{dt}$.

The idea here is we don't know of a possible formula for $P(t)$. But, using this modelling, we can assume that any such function satisfies this particular relationship. The hope is that writing down this relationship will help us to actually find a formula for $P(t)$.

That moves us to an important question. Can you find a solution to this differential equation? That is, can you find a population function, $P(t)$, whose derivative is a constant multiple of itself (as dictated in this differential equation)?

You might recall that one function with this property is the exponential function $P(t) = e^{kt}$.

In fact, we can check that every function in the family $P(t) = Ce^{kt}$, for any constant $C$, is a solution to this differential equation.

How do we check this? Well, we find the derivative, $\dfrac{dP}{dt}$, of this function and we substitute it into the formula and make sure that we get an equality.

$$
\begin{align*} \frac{dP}{dt} &= \frac{d}{dt}\left(Ce^{kt}\right)\\ &= C k e^{kt} &\text{by the chain rule}\\ &= k\left(Ce^{kt}\right) & \text{factoring out } k\\ &= k P &\text{since } P(t) = Ce^{kt} \end{align*}
$$

Factoring out the constant, $k$, we notice that we are left with our original function, $P(t)$. Hence, any function of this form satisfies the above differential equation.

Solutions to this differential equation suggest that natural population growth is exponential.

**Note:** Of course this model only works for a population under ideal conditions: unlimited space, unlimited food, no disease, no predators, etc. We will discuss a more realistic model for population growth at the end of this unit.

## Lesson Part 2

### Modelling With Differential Equations

#### Hooke's Law for the Motion of a Spring

Consider an object with mass $m$ that is attached to the end of a hanging spring. Let's assume that both the mass and the spring are very light and so the spring is essentially at its resting length as it hangs. In this configuration, we say that the mass is in the equilibrium position.

Next, we pull the mass down some distance $x$ from its equilibrium position (the equilibrium position is represented by $x=0$), thus stretching the spring, and then release the mass and observe its movement.

![](../../../assets/cemc/calculus-and-vectors/c001f2dc-spring.png)

If the spring is stretched by $x$ units from its resting length, then the spring exerts a force attempting to pull the mass back to the equilibrium position. Similarly, if the spring is compressed by $x$ units, then the spring exerts a force to push the mass back to the equilibrium position.

Hooke's law states that if the spring is stretched or compressed by $x$ units, then the force exerted by the spring is proportional to the distance, $x$.

If you've ever encountered a spring, you might have noticed that, roughly speaking, the more you compress a spring, the more it pushes back on you; the more you stretch a spring, the more it tries to pull itself back to equilibrium.

Let **down** be the positive direction.

If $x(t)$ is the position of the mass at time $t$, relative to the equilibrium position, then Hooke's law states the following:

$$
\text{restoring force of the spring} = -kx
$$

for some positive constant, $k$.

So we may ask: why is the negative sign there? If the spring is stretched, then $x$ is positive, and the restoring force should be in the opposite direction of that stretch. Similarly, if the spring is compressed, then $x$ is negative, and so the restoring force is positive, pushing the mass back downwards to the equilibrium position.

Assuming that the mass of the spring is negligible, then, by Newton's second law, we also have that

$$
\text{restoring force of the spring} = ma
$$

So the restoring force of the spring is equal to the mass, $m$, times the acceleration, which is the second derivative of the position function with respect to time.

$$
\text{restoring force of the spring}= m \frac{d^{2}x}{dt^{2}}
$$

Equating Newton's second law with Hooke's law, we get

$$
m \frac{d^{2}x}{dt^{2}} = -kx
$$

By dividing by $m$, we can rewrite this equation as follows:

$$
\frac{d^{2}x}{dt^{2}} = -\frac{k}{m}x
$$

This is called a differential equation as it involves an unknown function, $x(t)$, and a rate of change - in this case, its second derivative, $\dfrac{d^{2}x}{dt^{2}}$.

Again, we ask: can you find a solution to this differential equation? That is, can you find a position function, $x(t)$, whose second derivative is a constant multiple of itself but having opposite sign?

If we go back to our bank of known functions, we may recognize this as a property of the cosine and sine functions. With a bit of guess and test, we might come up with the function

$$
x(t) = \cos\left(\sqrt{\frac{k}{m} }t\right)
$$

Let's check that this function is indeed a solution to the differential equation.

First derivative of $x$ with respect to $t$:

$$
\frac{dx}{dt} = - \sqrt{\frac{k}{m} }\sin\left(\sqrt{\frac{k}{m} } t\right)
$$

Take the second derivative, and simplify the expression:

$$
\begin{align*} \frac{d^{2}x}{dt^{2}} &= - \sqrt{\frac{k}{m}} \sqrt{\frac{k}{m}} \cos\left(\sqrt{\frac{k}{m} }t\right)\\ &= -\frac{k}{m} \cos\left(\sqrt{\frac{k}{m} } t\right) \end{align*}
$$

We recognize that $x(t) = \cos\left(\sqrt{\dfrac{k}{m} }t\right)$ so

$$
\frac{d^{2}x}{dt^{2}} = -\frac{k}{m} x
$$

A similar result holds for the corresponding sine function.

These solutions to the differential equation suggest that the mass will oscillate about the equilibrium position just like the sine and cosine function oscillate. Think about whether or not this makes sense in our physical situation.

**Note:** This model only works under ideal conditions. It ignores other forces (gravity, air resistance, friction) and only works for relatively small displacements, $x$.

#### Air Resistance

Consider a car, with mass $m$, travelling on a flat road. If, at some point, we turn off the ignition, the car will eventually roll to a stop.

Let's assume that we have a scenario where the air resistance is the main force stopping the car and simplify the model by ignoring all other external forces, like friction. This may seem like a bit of a stretch, as friction may play a large role, even if the car is very light, or the roads are slippery. But, in order to make a nice model of this situation, we suspend these details for the time being.

Intuitively, the faster the car is moving, the more the forward movement of the car is resisted by the air through which it passes.

We assume that, under ideal conditions, the force of the air resistance is proportional to the velocity of the car.

If we take forward to be the positive direction, then by Newton's second law, we have the force is equal to the mass times the acceleration (which is equal to the derivative of the velocity function):

$$
\begin{align*} F &= ma\\ &= m \frac{dv}{dt} \end{align*}
$$

By our assumption, this force must be proportional to the velocity:

$$
m \frac{dv}{dt}= -kv
$$

or:

$$
\frac{dv}{dt} = -\frac{k}{m}v
$$

where $k$ is some positive constant.

We have a negative sign because the force due to air resistance is acting in the opposite direction of the movement of the car, and hence, in the opposite direction of the velocity.

Again, we ask: can we find a solution to this differential equation?

A solution to this differential equation is a velocity function $v(t)$ whose derivative is a constant multiple of itself, but having opposite sign.

We can check that any function in the family $v(t) = Ce^{-\frac{k}{m} t}$ is a solution to this differential equation for any constant $C$. Go ahead and check that for yourself.

These solutions suggest that the velocity decreases exponentially with respect to time.

**Note:** There are, of course, other forces at work in this physical scenario (friction, etc.), so this model is assuming ideal conditions.

Each of these equations is an example of a differential equation.

When modelling a particular physical quantity, more complicated relationships can arise involving a quantity $y$ and any number of its derivatives $y',y'' , y''',\ldots$ and it is often difficult, or even impossible, to find an explicit formula for the quantity, $y$.

Later in this module, we will define first-order differential equations and explore solutions to various equations.

## Lesson Part 3

### First-Order Differential Equations and Initial Value Problems

A differential equation is an equation involving one or more of the derivatives of an unknown function $y$.

For example,

$$
y' + x^{2} y'' = x \ln(x) + y
$$

is a differential equation involving $y$ and its first and second derivatives.

When we consider the above differential equation, it is understood that $y$ is some unknown function of $x$. So in a sense, $y$ is implicitly defined using its derivatives in this equation. Often, this is the best we can do when observing some quantity in nature.

Just like we did in the previous examples, the goal is to find functions that satisfy this relationship. For our discussion, we will be focussing on first-order differential equations in which only the first derivative, $y'$, appears.

For example,

$$
\frac{dy}{dx} = x + y
$$

is a first-order differential equation using Leibniz notation for the derivative. Here, the equation involves some unknown function, $y$, and its first derivative.

The **general question** we are asked when given a differential equation is to solve the differential equation

$$
\dfrac{dy}{dx}= x+y
$$

To solve the differential equation, we must find all functions $y = f(x)$ that satisfy the differential equation

$$
\dfrac{dy}{dx}= x+y
$$

We have already seen many examples of simple differential equations.

In particular, any time we were asked to find a family of antiderivatives (or an indefinite integral), we were solving a particular differential equation.

#### Example 1

Solve the differential equation $\dfrac{dy}{dx} = \sin(x)$.

Notice that $y$ does not appear on the right hand side of this equation, yet we still call it a differential equation (because its derivative appears).

??? success "Solution"

    This is now worded in the language of differential equations, but the question is asking for all functions $y= f(x)$ whose derivative is $\sin(x)$ and hence it is asking for all antiderivatives of $\sin(x)$.

    We know that this is the following family of functions:

    $$
    y = -\cos(x) + c
    $$

    where $c$ is any constant.

    In the language of differential equations, we say that the general solution to the differential equation $\dfrac{dy}{dx} = \sin(x)$ is given by

    $$
    y = -\cos(x)+c
    $$

    where $c$ is an arbitrary constant.

    This means that every function in this family is a solution to the equation and every solution to the equation is of this form (i.e., every solution to the equation is a member of this family).

    In many physical situations, we are asked to find a particular solution to a given differential equation, instead of the general solution.

    An initial value problem consists of a differential equation and an extra restriction called an initial condition $y(x_{0}) = y_{0}$.

    For example,

    $$
    \frac{dy}{dx} = x+y, \quad y(0)=1
    $$

    is an initial value problem.

    Again, the **general question** is to solve the initial value problem

    $$
    \dfrac{dy}{dx} = x+y, \quad y(0)=1
    $$

    To solve the initial value problem, we must find a function $y$ that satisfies the differential equation $\dfrac{dy}{dx} = x+y$ and whose graph passes through the point $(0,1)$.

    Can you think of such a function? This does not appear to be an easy task!

#### Example 2

Solve the initial value problem

$$
\dfrac{dy}{dx} = \sin(x), \quad y(0)=2
$$

??? success "Solution"

    We have seen that every solution to the above differential equation is of the form $y=-\cos(x) + c$ for some constant, $c$. Only one function in this family also passes through the point $(0,2)$.

    We need $y(0)=2$, which means

    $$
    \begin{align*} y(0) &= -\cos(0) + c\\ &= -1 + c\\ &= 2 \end{align*}
    $$

    so $c = 3$.

    Therefore, the solution to the initial value problem is

    $$
    y = -\cos(x) + 3
    $$

    Because this was the only constant that will work, we can say that this function is the only solution to the initial value problem.

#### Check Your Understanding A

##### Question—Version 1

Solve the initial value problem

$\dfrac{d y}{d x}=-3 x-4 \sin (x)$, $y(0)=-4$

##### Answer—Version 1

$y=-\dfrac{3}{2} x^2+4 \cos (x)-8$

##### Feedback—Version 1

The general solution to the differential equation is

$$
y=-\dfrac{3}{2} x^2+4 \cos (x)+c
$$

To satisfy $y(0)=-4$ we need

$$
y(0)=-\dfrac{3}{2}(0)^2+4 \cos (0)+c=4+c=-4
$$

and hence $c=-8$.

Therefore the solution is $y=-\dfrac{3}{2} x^2+4 \cos (x)-8$.

#### Question—Version 2

Solve the initial value problem

$\dfrac{d y}{d x} =-3 e^{5 x}+4 x^5$, $y(0)=-5$

##### Answer—Version 2

$y=\dfrac{2}{3} x^6-\dfrac{3}{5} e^{5 x}-\dfrac{22}{5}$

##### Feedback—Version 2

The general solution to the differential equation is

$$
y=\dfrac{2}{3} x^6-\dfrac{3}{5} e^{5 x}+c
$$

To satisfy $y(0)=-5$ we need

$$
y(0)=\dfrac{2}{3}(0)^6-\dfrac{3}{5} e^{5(0)}+c=-\dfrac{3}{5}+c=-5
$$

and hence $c=-\dfrac{22}{5}$.

Therefore the solution is $y=\dfrac{2}{3} x^6-\dfrac{3}{5} e^{5 x}-\dfrac{22}{5}$.

#### Question—Version 3

Solve the initial value problem$\dfrac{d y}{d x} =4 \cos (x)+2 e^{2 x}$, $y(0)=1$

##### Answer—Version 3

$y=4 \sin (x)+e^{2 x}$

##### Feedback—Version 3

The general solution to the differential equation is

$$
y=4 \sin (x)+e^{2 x}+c
$$

To satisfy $y(0)=1$ we need

$$
y(0)=4 \sin (0)+e^{2(0)}+c=1+c=1
$$

and hence $c=0$.

Therefore the solution is $y=4 \sin (x)+e^{2 x}$.

**Remark**

In general, solving a differential equation is not easy; as with integration, there is no systematic approach that allows us to solve all possible first-order differential equations. But, if we are given a function, $y$, (or a family of functions) we can always check if the function is a solution to a given differential equation. Recall that we did so in the physical examples at the start of this module.

## Lesson Part 4

### Examples

#### Example 3

Show that the function $y = \dfrac{\ln(x)}{x}$ is a solution to the differential equation

$$
x^{2} \frac{dy}{dx} + xy = 1
$$

??? success "Solution"

    To check if

    $$
    y = \dfrac{\ln(x)}{x}
    $$

    is a solution to the given differential equation, we need to find $\dfrac{dy}{dx}$ and check if $\dfrac{dy}{dx}$ and $y$ satisfy the above relationship (i.e., we need to substitute $y$ and its derivative into the left-hand side of the differential equation, and make sure that we get an answer of $1$).

    First, we find $\dfrac{dy}{dx}$ using the quotient rule (or you could use the product rule):

    $$
    \begin{align*} \frac{dy}{dx} &= \frac{d}{dx}\left(\frac{\ln(x)}{x}\right)\\ &= \frac{x\left(\frac{1}{x}\right) - \left(\ln(x)\right)(1)}{x^{2}} & \text{quotient rule}\\ &= \frac{1-\ln(x)}{x^{2}} & \text{simplifying} \end{align*}
    $$

    Substituting the expressions for $\dfrac{dy}{dx}$ and $y$ into the left-hand side of the equation, we get

    $$
    \begin{align*} x^{2} \dfrac{dy}{dx} + xy &= x^{2} \left(\dfrac{1-\ln(x)}{x^{2}} \right) + x \left(\dfrac{\ln(x)}{x}\right)\\ &= 1 - \ln(x) + \ln(x) & \text{simplifying}\\ &= 1 \end{align*}
    $$

    which equals the right-hand side of our differential equation.

    Therefore, $y = \dfrac{\ln(x)}{x}$ is a solution to $x^{2} \dfrac{dy}{dx} + xy = 1$.

#### Example 4

Solve the initial value problem

$$
\frac{dy}{dx} = x+y, \quad y(0)=1
$$

by first verifying that every member of the family of functions $y=-1 - x + Ce^{x}$ is a solution to the differential equation $\dfrac{dy}{dx} = x+y$.

??? success "Solution"

    Here, we're asked to solve an initial value problem, but we're given a family to work with. First, we verify the proposed solutions to the equation.

    For any constant $C$, we have

    $$
    \begin{align*} \dfrac{dy}{dx}&= \dfrac{d}{dx} \Big( -1 - x + Ce^{x} \Big)\\ &= -1 + Ce^{x} \end{align*}
    $$

    Now we check that this derivative is equal to $x+y$. Let's look at the right-hand side:

    $$
    \begin{align*} x + y &= x + (-1 - x + Ce^{x})\\ &= -1 + Ce^{x}\\ &= \frac{dy}{dx} \end{align*}
    $$

    Therefore, every function of the form

    $$
    y = -1 - x + Ce^{x}
    $$

    is a solution to the given differential equation.

    To solve the initial value problem, we need to find the constant, $C$, so that the particular function

    $$
    y = -1 - x + Ce^{x}
    $$

    passes through the point $(0,1)$.

    We need $y(0)=1$, or in other words,

    $$
    \begin{align*} y(0) &= -1 - 0 + Ce^{0}\\ &= -1 + C\\ &=1 \end{align*}
    $$

    so $C = 2$.

    We conclude that a solution to the initial value problem is

    $$
    y = -1 - x + 2e^{x}
    $$

#### Check Your Understanding B

##### Question

Which of the following are solutions to the differential equation $y^{\prime}+3 y=-4 e^x$? Select all that apply.

<!-- -->

a.  $-e^{-3 x}+e^x$
b.  $-e^x+e^{-3 x}$
c.  $e^x+e^{-3 x}$

??? success "Answer"

    b\) $y=-e^x+e^{-3 x}$

    **Feedback**

    $y$ is a solution to the given DE if $y$ and its first derivative, $y^{\prime}$, satisfy the equation

    $$
    y^{\prime}+3 y+4 e^x=0
    $$

    This is satisfied when

    $y=-e^x+e^{-3 x}$, with $y^{\prime}=-e^x-3 e^{-3 x}$

### Looking Forward

The remainder of this unit will be devoted to the study of first-order differential equations.

We will

<!-- -->

-   see what information a differential equation can provide about the behaviour of its solutions, without actually solving the equation,
-   investigate the various families of solutions associated with exponential growth and decay, and
-   learn a method for finding the general solution of a certain type of differential equation.

How to solve most differential equations will have to remain a mystery for now, but, you may learn other methods for solving other types of differential equations if you go on and take other courses in calculus in the future.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |
| Lesson Part 4: Check Your Understanding B | Question 02 |

## Review

### Question 01—Version 1

Solve the initial value problem

$\dfrac{d y}{d x}=-3 x-4 \sin (x)$, $y(0)=-4$

#### Answer—Version 1

$y=-\dfrac{3}{2} x^2+4 \cos (x)-8$

#### Feedback—Version 1

The general solution to the differential equation is

$$
y=-\dfrac{3}{2} x^2+4 \cos (x)+c
$$

To satisfy $y(0)=-4$ we need

$$
y(0)=-\dfrac{3}{2}(0)^2+4 \cos (0)+c=4+c=-4
$$

and hence $c=-8$.

Therefore the solution is $y=-\dfrac{3}{2} x^2+4 \cos (x)-8$.

### Question 01—Version 2

Solve the initial value problem

$\dfrac{d y}{d x} =-3 e^{5 x}+4 x^5$, $y(0)=-5$

#### Answer—Version 2

$y=\dfrac{2}{3} x^6-\dfrac{3}{5} e^{5 x}-\dfrac{22}{5}$

#### Feedback—Version 2

The general solution to the differential equation is

$$
y=\dfrac{2}{3} x^6-\dfrac{3}{5} e^{5 x}+c
$$

To satisfy $y(0)=-5$ we need

$$
y(0)=\dfrac{2}{3}(0)^6-\dfrac{3}{5} e^{5(0)}+c=-\dfrac{3}{5}+c=-5
$$

and hence $c=-\dfrac{22}{5}$.

Therefore the solution is $y=\dfrac{2}{3} x^6-\dfrac{3}{5} e^{5 x}-\dfrac{22}{5}$.

### Question 01—Version 3

Solve the initial value problem$\dfrac{d y}{d x} =4 \cos (x)+2 e^{2 x}$, $y(0)=1$

#### Answer—Version 3

$y=4 \sin (x)+e^{2 x}$

#### Feedback—Version 3

The general solution to the differential equation is

$$
y=4 \sin (x)+e^{2 x}+c
$$

To satisfy $y(0)=1$ we need

$$
y(0)=4 \sin (0)+e^{2(0)}+c=1+c=1
$$

and hence $c=0$.

Therefore the solution is $y=4 \sin (x)+e^{2 x}$.

### Question 02

Which of the following are solutions to the differential equation $y^{\prime}+3 y=-4 e^x$? Select all that apply.

<!-- -->

a.  $-e^{-3 x}+e^x$
b.  $-e^x+e^{-3 x}$
c.  $e^x+e^{-3 x}$

??? success "Answer"

    b\) $y=-e^x+e^{-3 x}$

    **Feedback**

    $y$ is a solution to the given DE if $y$ and its first derivative, $y^{\prime}$, satisfy the equation

    $$
    y^{\prime}+3 y+4 e^x=0
    $$

    This is satisfied when

    $y=-e^x+e^{-3 x}$, with $y^{\prime}=-e^x-3 e^{-3 x}$

## Exercises

1.  Solve the following initial value problems:

    <!-- -->

    a.  $\dfrac{dy}{dx} = \dfrac{1}{x}$, $(1, 0)$
    b.  $\dfrac{dy}{dx} = x + \cos(x - 2)$, $(2, 1)$
    c.  $\dfrac{dy}{dt} = \dfrac{1}{1 - t}$, $y(0) = 3$
    d.  $\dfrac{dy}{dt} = 3e^{-t}$, $(0, 5)$
    e.  $\dfrac{ds}{dt} = \dfrac{t}{\sqrt{t^2 + 3}}$, $s(1) = -2$

2.  The velocity of a particle at time $t$ is given by the function $v(t) = t^2 + 2t + 1$, and the particle's initial position is $s(0) = 0$. Set up an initial value problem in terms of $s$ and $t$, then find the position of the particle at $t = 3$.

3.  Suppose that the volume, $V(t)$, of water in a reservoir at time $t$ changes according to the differential equation

    $$
    \dfrac{dV}{dt} = -100 \sin(t)
    $$

    Find $V(t)$ if $V(0) = 450$.

4.  Show that $y = \frac{3}{2} + e^{-2x}$ and $y = \frac{3}{2} - e^{-2x}$ are solutions to the differential equation $\dfrac{dy}{dx} = 3 - 2y$.

5.  Which of the following functions are solutions to the differential equation $x\dfrac{dy}{dx} + y = \sqrt{x}$?

    <!-- -->

    a.  $y = \sqrt{x}$
    b.  $y = \dfrac{2}{3} \sqrt{x}$
    c.  $y = \dfrac{2}{3} \sqrt{x} - \dfrac{1}{x}$
    d.  $y = \dfrac{1}{x^2} + \dfrac{2}{3}\sqrt{x}$

6.  <!-- -->

    a.  Show that every function in the family $y = \frac{1}{2} + Ce^{-x^2}$ is a solution to the differential equation $\dfrac{dy}{dx} = x(1 - 2y)$.

    b.  Find all horizontal lines $y = c$ that are solutions to the above differential equation.

    c.  Using part a), find a solution to the following initial value problem:

        $$
        \dfrac{dy}{dx} = x(1 - 2y), (0, 1)
        $$

7.  For which values of $k$ is $y = 7 + 4e^{-kx}$ a solution to the differential equation $y' = 21 - 3y$?

8.  <!-- -->

    a.  Find all value(s) of $C$ and $n$ such that $y = Cx^n$ is a solution to the differential equation

        $$
        x \dfrac{dy}{dx} - 2y = 0
        $$

    b.  Find a solution to the following initial value problems:

        <!-- -->

        i.  $x \dfrac{dy}{dx} - 2y = 0, (1, 0)$
        ii. $x \dfrac{dy}{dx} - 2y = 0, (2, 5)$

??? success "Answers"

    1.  <!-- -->

        a.  $y = \ln\left\lvert x \right\rvert$
        b.  $y = \dfrac{x^2}{2} + \sin(x - 2) - 1$
        c.  $y = -\ln\left\lvert 1 - t \right\rvert + 3$
        d.  $y = -3e^{-t} + 8$
        e.  $y = \sqrt{t^2 + 3} - 6$

    2.  $s(3) = 21$

    3.  $V(t) = 100 \cos(t) + 350$

    4.  Proof.

    5.  <!-- -->

        a.  No
        b.  Yes
        c.  Yes
        d.  No

    6.  <!-- -->

        a.  Proof.
        b.  $y = \dfrac{1}{2}$
        c.  $y = \dfrac{1}{2} + \dfrac{1}{2}e^{-x}$

    7.  $k = 3$

    8.  <!-- -->

        a.  $n = 2$, or $C = 0$

        b.  <!-- -->

            i.  $y = 0$
            ii. $y = \dfrac{5}{4} x^2$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Since $v(t) = \dfrac{ds}{dt}$ and $s(0) = 0$, the initial value problem is

        $$
        \dfrac{ds}{dt} = t^2 + 2t + 1, ~ (0, 0)
        $$

        The general solution to the differential equation is $s(t) = \dfrac{t^3}{3} + t^2 + t + c$.

        If $s(0) = \dfrac{(0)^3}{3} + (0)^2 + 0 + c = 0$, then $c = 0$ and hence the solution to the initial value problem is $s(t) = \dfrac{t^3}{3} + t^2 + t$. It follows that $s(3) = \dfrac{27}{3} + 9 + 3 = 21$.

    3.  There is no solution provided for this question.

    4.  If $y = \dfrac{3}{2} + e^{-2x}$, then $\dfrac{dy}{dx} = -2e^{-2x}$, so

        $$
        3 - 2y = 3 - 2\left( \frac{3}{2} + e^{-2x} \right) = 3 - 3 - 2e^{-2x} = -2e^{-2x} = \dfrac{dy}{dx}
        $$

        Applying the same process to $y = \dfrac{3}{2} - e^{-2x}$ produces the same result.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Let $y = \dfrac{1}{2} + Ce^{-x^2}$ for some constant $C$. By the chain rule, $\dfrac{dy}{dx} = C(-2x)e^{-x^2} = -2Cxe^{-x^2}$. Then,

            $$
            1 - 2y = 1 - 2\left[ \frac{1}{2} + Ce^{-x^2} \right] = 1 - 1 - 2Ce^{-x^2} = -2Ce^{-x^2}
            $$

            so

            $$
            x(1 - 2y) = x\left( -2Ce^{-x^2} \right) = -2Cxe^{-x^2} = \dfrac{dy}{dx}
            $$

            as required.

        b.  Letting $C = 0$ in the family of functions obtained in part a) gives the solution $y = \dfrac{1}{2} + 0\left( e^{-x^2} \right) = \dfrac{1}{2}$. It remains to check whether this is the only solution that is a horizontal line.

            If $y = c$, then $\dfrac{dy}{dx} = 0$ and hence we need to find $y = c$ such that

            $$
            \dfrac{dy}{dx} = x(1 - 2y) = x(1 - 2c) = 0
            $$

            for all $x$. This equation holds if and only if $1 - 2c = 0$, so $c = \frac{1}{2}$ is the only solution. Therefore, the horizontal line $y = \frac{1}{2}$ is the only solution to the differential equation of the form $y = c$.

        c.  From the results obtained in part a), there are infinitely many solutions to the given differential equation. We need to find a solution that also passes through the point $(0, 1)$.

            If $(0, 1)$ lies on a curve of the form $y = \frac{1}{2} + Ce^{-x^2}$ for a constant $C$, then

            $$
            \frac{1}{2} + Ce^{-(0)^2} = 1 \implies \frac{1}{2} + C = 1 \implies C = \frac{1}{2}
            $$

            Therefore, a solution to the initial value problem is

            $$
            y = \frac{1}{2} + \frac{1}{2}e^{-2x}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Suppose that $y = Cx^n$ for some constants $C$ and $n$. Then, $\dfrac{dy}{dx} = Cnx^{n - 1}$ by the power rule.

            If $y$ is a solution to the given differential equation, then we must have the following equalities:

            $$
            \begin{align*} x \dfrac{dy}{dx} - 2 &= 0 \\ x \left( Cnx^{n - 1} \right) - 2 \left( Cx^n \right) &= 0 \\ Cnx^n - 2Cx^n &= 0 \\ (n - 2)Cx^n &= 0 \end{align*}
            $$

            For $y = Cx^n$ to be a solution to the differential equation we need $(n - 2)Cx^n = 0$ for all $x$. This happens when $n - 2 = 0$ and $C \in \mathbb{R}$, or when $C = 0$ and $n \in \mathbb{R}$.

            Therefore, $y = Cx^n$ is a solution if and only if $n = 2$ or $C = 0$. Note that if $C = 0$, we have the trivial case $y = 0 \left( x^n \right) = 0$.

        b.  From part a), any function of the form $y = Cx^2$ is a solution to the differential equation $x\dfrac{dy}{dx} - 2 = 0$, where a value of $C = 0$ corresponds to the zero function $y = 0$. We will attempt to find a function in this family that satisfies each of the given initial value problems.

            <!-- -->

            i.  $x \dfrac{dy}{dx} - 2y = 0, (1, 0)$: If $y = Cx^2$ passes through the point $(1, 0)$, then $C(1)^2 = C = 0$, so a solution to this initial value problem is the function $y = 0 \left( x^2 \right) = 0$.
            ii. $x \dfrac{dy}{dx} - 2y = 0, (2, 5)$: If $y = Cx^2$ passes through the point $(2, 5)$, then $C(2)^2 = 4C = 5$, and hence $C = \frac{5}{4}$. Then a solution to this initial value problem is the function $y = \frac{5}{4} x^2$.
