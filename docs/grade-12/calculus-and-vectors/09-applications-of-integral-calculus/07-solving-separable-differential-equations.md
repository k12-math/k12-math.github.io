---
title: "Solving Separable Differential Equations"
source: "https://courseware.cemc.uwaterloo.ca/11/27/assignments/277"
course: "Calculus and Vectors"
---

# Solving Separable Differential Equations

## Lesson Part 1

### In This Module

<!-- -->

-   We will define separable differential equations.
-   We will find general solutions to separable differential equations using indefinite integration.

### Separable Equations

Recall the general differential equation for natural growth of a quantity $y(t)$:

$$
\dfrac{dy}{dt} = ky
$$

We have seen that every function of the form $y(t) = Ce^{kt}$, where $C$ is any constant, is a solution to this differential equation.

Remember that we found these solutions by observing that any exponential function satisfies the property that its derivative is a constant multiple of itself.

Once we had a family of *possible* solutions, we verified, using differentiation, that they were indeed solutions; in other words, that they satisfied the differential equation. Here you see a reminder of that computation.

$$
\dfrac{dy}{dt} = \dfrac{d}{dt}\left(Ce^{kt}\right) = C \dfrac{d}{dt}\left(e^{kt}\right) = C\left(ke^{kt}\right) = k\left(Ce^{kt}\right) = ky
$$

Now, we have this infinite family of solutions to the differential equation, but the natural thing to ask next is, are these the *only* solutions to the equation? (We haven't done anything to prove that there aren't any other more exotic solutions.) The answer is yes but, to see this, we first need a method for finding *all* solutions to the differential equation.

Using the same idea as when we introduced the method of substitution for determining integrals, we will treat the derivative $\dfrac{dy}{dt}$ as a true fraction, with numerator $dy$ and denominator $dt$.

We will proceed informally, without justifying every step.

We will rearrange the terms in our equation to isolate every occurrence of the variable $y$ on the left-hand side and every occurrence of the variable $t$ on the right-hand side:

$$
\dfrac{1}{y}dy = k\ dt, \quad y \neq 0
$$

So this may look a little strange and it should. Notice that every occurrence of $y$ is on the left and every occurrence of $t$ is on the right. When we do this, we say that we are *separating* the variables in our differential equation.

*Note that, to do so, we needed to divide by $y$ and hence we must put the restriction that $y \neq 0$ from now on*.

Next, we will integrate both sides of the equation separately, with respect to $y$ on the left and with respect to $t$ on the right, and then solve for $y$.

You should be asking yourself, why are we allowed to do this? Why are we allowed to split this fraction in this strange way? And why are we allowed to add these integral signs and start integrating? Now, of course, there's theory here that we're ignoring, but let's continue without justifying our steps.

Now, we're left with two integrals that we can determine:

$$
\int \dfrac{1}{y}\ dy = \int k\ dt
$$

On the left-hand side, we have $\displaystyle \int \dfrac{1}{y}\ dy$ and we're integrating with respect to $y$. So an anti-derivative of that function is, of course, $\ln\lvert y \rvert$. On the right-hand side, we have $\displaystyle \int k\ dt$, and we're integrating with respect to $t$. So one anti-derivative of $k$ is $k t$. Since we're integrating, of course, we have to add a constant of integration after we integrate:

$$
\ln{\mid y \mid} = kt + c
$$

Now, let's try and solve for $y$. Taking the exponential of both sides gives:

$$
e^{\ln{\mid y \mid}} = e^{kt+c}
$$

Using rules for exponentials gives:

$$
\lvert y \rvert = e^{kt}e^{c}
$$

Therefore,

$$
y = \pm e^{c}e^{kt}
$$

In summary,

$$
\begin{align*} \int \dfrac{1}{y}\ dy & = \int k\ dt\\ \ln{\mid y \mid} & = kt + c & \text{integrating both sides}\\ e^{\ln{\mid y \mid}} & = e^{kt+c}\\ \lvert y \rvert & = e^{kt}e^{c} & \text{by the rules for exponentials}\\ y & = \pm e^{c}e^{kt} \end{align*}
$$

So what are we claiming that this work tells us?

This work tells us that every non-zero solution to the given differential equation (remember $y$ was non-zero here) is of the form $y = \pm e^{c}e^{kt}$ for some constant, $c$.

We can easily check that the excluded function $y = 0$ is also a solution to $\dfrac{dy}{dt}=ky$; if $y=0$, $\dfrac{dy}{dt} = 0$ and $ky = 0$.

So, the full set of solutions to this differential equation is

$$
y = \pm e^{c}e^{kt}
$$

where $c$ is any constant, and $y = 0$.

Can we find a *better* way of writing this set of solutions?

Well, indeed we can. As $c$ ranges over all of $\mathbb{R}, e^{c}$ ranges over all *positive* real numbers and $-e^{c}$ ranges over all *negative* real numbers. Therefore, in the above family of solutions, the constant in front of the exponential can be *any* real number except for $0$. To be consistent with our notation, we can rewrite the solution $y = 0$ as $y = 0 \cdot e^{kt}$, and so we can include the real number $0$ as a constant as well.

Thus, the *general solution* to this differential equation can be written as follows:

$$
y(t) = Ce^{kt}
$$

where $C$ is any constant.

Recall that we've verified that each function in this family is a solution to the natural growth equation, but now we are asserting that these are the **only** solutions.

**Remark:** We did not fully justify the method used.

Now, let's discuss for a second the idea of verifying the correctness of this method we just used. Sure enough, the method we used produced exactly the solution set that we were expecting, but why is this allowed? Why can we be sure that the process we just went through is going to produce all possible solutions to the differential equation?

Let's examine some of the things that we didn't justify. During the procedure, we made an assumption that we could separate the variables $t$ and $y$ in the equation $\dfrac{dy}{dt} = ky$ and integrate both sides.

What we are really claiming here is that the solutions to the differential equation, $\dfrac{dy}{dt} = ky$, are exactly the functions $y(t)$ satisfying the equation $\displaystyle \int \dfrac{1}{y}\ dy = \int k\ dt$ (*except for possibly $y = 0$*). So that's what we're claiming here is true.

It is important to note that this claim is indeed true, although we omit the proof of this fact in this course. If you go on to other courses in differential equations, you will likely see a proof of this fact. So, now, let's write down this method in general.

**Fact:** In general, if a differential equation can be written in the form

$$
\dfrac{dy}{dx} = g(x)f(y)
$$

then the solutions to the given differential equation are exactly the curves, $y$, satisfying

$$
\displaystyle \int \dfrac{1}{f(y)}\ dy = \int g(x)\ dx, \quad f(y) \neq 0
$$

and perhaps the curves satisfying $f(y) = 0$.

Notice that this is indeed a generalization of the procedure we used for the exponential growth equation. In that particular example, we had the equation $\dfrac{dy}{dt} = ky$ where $g(t) = k$ and $f(y) = y$. This general fact gives us a way to solve for all solutions of a differential equation of this form.

One quick note about the cases where $f(y)=0$ or $f(y)\neq 0$. Notice that when we separate the variables we need to divide by $f(y)$. So, we introduce a restriction that $f(y) \neq 0$. When we solve the integral equation given, we will miss any solution that satisfies $f(y) = 0$. Remember to check separately whether the curves satisfying $f(y) = 0$ are solutions to the differential equation as well.

## Lesson Part 2

### Examples

#### Example 1

Find the full set of solutions to the differential equation $y' = xy^2$.

??? success "Solution"

    So here's a differential equation. And sure enough, it's going to be separable. In other words, we can separate the variables and isolate them on to one side or the other.

    First, we rewrite the equation using Leibniz notation and notice that this equation is separable:

    $$
    \dfrac{dy}{dx} = xy^2 = g(x)f(y)
    $$

    with $g(x) = x$ and $f(y) = y^2$.

    The previous fact tells us that to get the solutions to this differential equation we simply need to separate the variables and integrate as given in the fact. To separate the variables, we need to divide by $f(y)$ and we need to move $dx$ to the right-hand side. So we're left with:

    $$
    \dfrac{1}{y^2}\ dy = x\ dx
    $$

    Here, we're introducing the restriction that $y^2 \neq 0$, or equivalently $y \neq 0$. If this restriction is true, then we can separate the variables.

    Now we integrate both sides,

    $$
    \int \dfrac{1}{y^2}\ dy = \int x\ dx
    $$

    As previously discussed, the non-zero solutions to the differential equation are exactly the solutions to this equation.

    The remaining part of this problem is just an integration problem. Integrating both sides of the equation separately, we get the following:

    $$
    \begin{align*} \int \dfrac{1}{y^2}\ dy & = \displaystyle \int x\ dx\\ -\dfrac{1}{y} & = \dfrac{x^2}{2} + c \end{align*}
    $$

    Now that the integration is done, all that remains is to solve for y.

    $$
    \begin{align*} -\dfrac{1}{y} & = \dfrac{x^2+2c}{2} & \text{finding a common denominator}\\ -y & = \dfrac{2}{x^2+2c} & \text{taking reciprocals}\\ y & = -\dfrac{2}{x^2+2c} & \text{multiplying by } -1\\ y & = \dfrac{2}{-2c - x^2} & \text{absorbing } -1 \text{ in the denominator}\\ y & =\dfrac{2}{C-x^2} & \text{letting } C = -2c \end{align*}
    $$

    Therefore, every non-zero solution to the differential equation is of the form $y = \dfrac{2}{C-x^2}$ for some constant $C$.

    This computation tells us nothing about the zero function, $y = 0$, so we need to check if $y = 0$ is a solution separately.

    If $y = 0$, then $y' = 0$ and hence $y' = 0 = x(0)^2 = xy^2 \Rightarrow y = 0$ is also a solution.

    Therefore, we conclude that the *full set of solutions* is

    $$
    y = \dfrac{2}{C - x^2}
    $$

    where $C$ is any constant and $y = 0$.

    **Recall:** We verified in a previous module that every one of these functions is a solution to the differential equation $y' = xy^2$. We have now shown that these are the **only** solutions.

## Lesson Part 3

### Examples

#### Example 2—Part A

Determine if the following differential equation is separable and, if so, solve the equation.

$$
\dfrac{dy}{dx} = x^2
$$

??? success "Solution"

    Is this equation separable? Well, we need to find two functions, $g$ and $f$, such that $\dfrac{dy}{dx} = g(x)f(y)$. Well, in this case, we can take $g(x) = x^2$ and $f(y) = 1$. Then of course $g(x)f(y)=x^2$. So this differential equation is separable.

    To solve the differential equation, we will separate the variables and then integrate both sides separately.

    $$
    \begin{align*} \dfrac{dy}{dx} & = x^2\\ dy & = x^2\ dx & \text{since } f(y) = 1 \text{ and } g(x) = x^2\\ \int dy & = \int x^2~dx & \text{integrating both sides}\\ y & = \dfrac{x^3}{3} + c \end{align*}
    $$

    Notice here that we did not divide by anything, and so we didn't have to introduce any restrictions on the function $y$. So we conclude that the general family of solutions for this differential equation are the functions of the following form:

    $$
    y = \dfrac{x^3}{3} + c
    $$

#### Example 2—Part B

Determine if the following differential equation is separable and, if so, solve the equation.

$$
\dfrac{dP}{dt} = t^2 + tP
$$

??? success "Solution"

    Can we write this as a product of two functions, $g(t)f(P)$? In this case, it is actually impossible to do so. Can you convince yourself that this is the case?

    Since no such product exists, we say that $\dfrac{dP}{dt} = t^2 + tP = t(t+P)$ is not separable. What this means is that we can't use our current tools to explicitly solve this differential equation. Now, this differential equation can be solved using other tools, but these are outside the realm of this course. In case you are curious, a differential equation like the one seen here is an example of what we call a *linear differential equation.*

#### Example 2—Part C

Determine if the following differential equation is separable and, if so, solve the equation.

$$
\dfrac{dy}{dt} = t + ty
$$

??? success "Solution"

    Can we write the right-hand side as a product of two functions, one which is a function of only $t$ and the other which is a function of only $y$?

    Well, we see if we take the factor of $t$ out, we can rewrite the right-hand side:

    $$
    \dfrac{dy}{dt} = t + ty = t(1+y)
    $$

    So this is indeed separable. We take $g(t) = t$, and $f(y) = 1 + y$.

    Now to solve this differential equation, it'll take a little bit more work.

    Remember:

    $$
    \dfrac{dy}{dt} = t + ty = t(1+y)
    $$

    Separate the variables:

    $$
    \dfrac{1}{1+y}\ dy = t\ dt, \quad (y \neq -1)
    $$

    Since $f(y) = 1 + y$, and we're dividing by $f(y)$, we introduce the restriction $y \neq -1$.

    Integrate both sides:

    $$
    \begin{align*} \int \dfrac{1}{1+y}\ dy & = \int t\ dt\\ \ln{\lvert y+1 \rvert} & = \dfrac{t^2}{2}+c \end{align*}
    $$

    Now it remains to solve for $y$ in this last equation.

    $$
    \begin{align*} \ln{\lvert y+ 1 \rvert} & = \dfrac{t^2}{2}+c\\ e^{\ln{\lvert y+1 \rvert}} & = e^{\frac{t^2}{2}}+c & \text{taking the exponential of both sides}\\ \lvert y+1 \rvert & = e^{\frac{t^2}{2}}e^{c} & \text{simplifying and using exponent rules}\\ y+1 & = \pm e^{c}e^{\frac{t^2}{2}} & \text{getting rid of the absolute value}\\ y & = -1 \pm e^{c}e^{\frac{t^2}{2}} \end{align*}
    $$

    Thus, every solution to the differential equation, except for possibly $y = -1$, is of this form for some constant $c$.

    We need check $y = -1$ separately.

    If $y = -1$, then since $y$ is a constant $\dfrac{dy}{dt} = 0$ so the left-hand side is equal to $0$.

    What about the right-hand side? Well, this is $t + ty = t + t(-1) = 0$. Since $y = -1$ satisfies the differential equation, $y = -1$ is also a solution.

    As is often the case, we can find a better way to write this set of solutions: $y = -1 \pm e^{c}e^{\frac{t^2}{2}}$, and $y = -1$.

    As $c$ ranges over $\mathbb{R}$, we have that $\pm e^{c}$ ranges over all real numbers except for $0$. To be consistent, we rewrite the solution $y = -1$ as

    $$
    y = -1 + 0 = -1 + (0) e^{\frac{t^2}{2}}
    $$

    Well, this looks like a silly way to write the constant function $y = -1$, but we're trying to put it in the same form as our infinite family of functions from before. So now we can include the real number $0$ as a constant in our family as well.

    We write the full set of solutions to this differential equation as

    $$
    y = -1 + Ce^{\frac{t^2}{2}}
    $$

    where $C$ is *any* constant

### Check Your Understanding A

#### Question—Version 1

Consider the following differential equations and select all equations that are separable.

<!-- -->

a.  $y^4 \dfrac{d y}{d x}=\dfrac{\cos (y)}{e^x}+\dfrac{y}{e^x}$
b.  $\dfrac{d y}{d x}=e^x+1$
c.  $\dfrac{d y}{d x}=x^3-y$

#### Answer—Version 1

a\) $y^4 \dfrac{d y}{d x}=\dfrac{\cos (y)}{e^x}+\dfrac{y}{e^x}$

b\) $\dfrac{d y}{d x}=e^x+1$

#### Feedback—Version 1

Since $y^4 \dfrac{d y}{d x}=\dfrac{\cos (y)}{e^x}+\dfrac{y}{e^x}$ can be rewritten as $\dfrac{d y}{d x}=e^{-x}\left(\dfrac{\cos (y)+y}{y^4}\right)$ we have $\dfrac{d y}{d x}=g(x) f(y)$ where $g(x)=e^{-x}$ and $f(y)=\dfrac{\cos (y)+y}{y^4}$. Therefore the equation is separable.

Since $\dfrac{d y}{d x}=e^x+1=g(x) f(y)$ for $g(x)=e^x+1$ and $f(y)=1$, this equation is separable.

There is no way to factor the equation $\dfrac{d y}{d x}=x^3-y$ into a product of a function of $x$ and a function of $y$. Therefore the equation is not separable.

#### Question—Version 2

Consider the following differential equations and select all equations that are separable.

<!-- -->

a.  $x^2 \dfrac{d y}{d x}=y^2 \sin (x)+y^2 x$
b.  $\dfrac{d y}{d x}=-2 y^3+2 x$
c.  $\dfrac{d y}{d x}=e^x-5$

#### Answer—Version 2

a\) $x^2 \dfrac{d y}{d x}=y^2 \sin (x)+y^2 x$

c\) $\dfrac{d y}{d x}=e^x-5$

#### Feedback—Version 2

Since $x^2 \dfrac{d y}{d x}=y^2 \sin (x)+y^2 x$ can be rewritten as $\dfrac{d y}{d x}=\left(\dfrac{\sin (x)+x}{x^2}\right) y^2$ we have $\dfrac{d y}{d x}=g(x) f(y)$ where $g(x)=$ $\dfrac{\sin (x)+x}{x^2}$ and $f(y)=y^2$. Therefore the equation is separable.

There is no way to factor the equation $\dfrac{d y}{d x}=-2 y^3+2 x$ into a product of a function of $x$ and a function of $y$. Therefore the equation is not separable.

Since $\dfrac{d y}{d x}=e^x-5=g(x) f(y)$ for $g(x)=e^x-5$ and $f(y)=1$, this equation is separable.

#### Question—Version 3

Consider the following differential equations and select all equations that are separable.

<!-- -->

a.  $x^5 \dfrac{d y}{d x}=\dfrac{x^2}{e^y}+\dfrac{2}{e^y}$
b.  $\dfrac{d y}{d x}=\sin (x)+3$
c.  $\dfrac{d y}{d x}=x+y$

#### Answer—Version 3

a\) $x^5 \dfrac{d y}{d x}=\dfrac{x^2}{e^y}+\dfrac{2}{e^y}$

b\) $\dfrac{d y}{d x}=\sin (x)+3$

#### Feedback—Version 3

Since $x^5 \dfrac{d y}{d x}=\dfrac{x^2}{e^y}+\dfrac{2}{e^y}$ can be rewritten as $\dfrac{d y}{d x}=\left(\dfrac{x^2+2}{x^5}\right) e^{-y}$ we have $\dfrac{d y}{d x}=g(x) f(y)$ where $g(x)=\dfrac{x^2+2}{x^5}$ and $f(y)=e^{-y}$. Therefore the equation is separable.

Since $\dfrac{d y}{d x}=\sin (x)+3=g(x) f(y)$ for $g(x)=\sin (x)+3$ and $f(y)=1$, this equation is separable.

There is no way to factor the equation $\dfrac{d y}{d x}=x+y$ into a product of a function of $x$ and a function of $y$. Therefore the equation is not separable.

## Lesson Part 4

### Examples

#### Example 3

Solve the initial value problem

$$
\dfrac{dP}{dt} = P(1-P),\quad P(0) = 2
$$

??? success "Solution"

    First of all, we notice this differential equation is separable. We can write the function on the right-hand side of the equation in terms of a product of two functions, one of which is a function of only $t$, and the other is a function of only $P$. In this case, $t$ isn't even mentioned, so $g(t) = 1$ and $f(P) = P(1 - P)$.

    We proceed by separating the variables and integrating:

    $$
    \begin{align*} \dfrac{dP}{dt} & = P(1- P) \\ \dfrac{1}{P(1-P)}~dP & = dt \\ \int \dfrac{1}{P(1-P)}~dP & = \int dt \quad (P \neq 0,1) \end{align*}
    $$

    Notice here that since we divided by the factor $P(1-P)$, we've introduced the restrictions $P \neq 0,1$.

    Now we proceed by integrating. The right-hand side is easy to integrate, but how do we deal with the integral on the left-hand side?

    *Try some substitutions or integration by parts if you'd like. You will likely not have much success*.

    Here we're going to introduce a new method to integrate this function that you haven't seen before. The crucial fact of this method is to recognize that we can split up this fraction into a sum of two simpler fractions:

    $$
    \dfrac{1}{P(1-P)} = \dfrac{1}{P} + \dfrac{1}{1-P}
    $$

    Notice that we can integrate both terms on the right separately. So while it seems that we're making the integrand more difficult by creating two terms instead of one, we're actually simplifying the method.

    But, how do we *find* this helpful decomposition of the fraction $\dfrac{1}{P(1-P)}$?

    Maybe you can see this identity by inspection, but let's give a quick method for how one would systematically find this decomposition from scratch. We will essentially “reverse” the process of finding a common denominator.

    So we can think of the function $\dfrac{1}{P(1-P)}$ as what has resulted once we took a fraction of the form $\dfrac{a}{P}$ and added it to a fraction of the form $\dfrac{b}{1-P}$.

    So let's suppose that we want to find constants $a$ and $b$ such that

    $$
    \dfrac{1}{P(1-P)} = \dfrac{a}{P} + \dfrac{b}{1-P}
    $$

    for some unknown constants, $a$ and $b$.

    Using algebra, we can find the values of the constants $a$ and $b$. We can think of the fraction $\dfrac{1}{P(1-P)}$ as being obtained by putting $\dfrac{a}{P}$ and $\dfrac{b}{1-P}$ over the common denominator $P(1-P)$.

    Multiply to get a common denomiator:

    $$
    \dfrac{a}{P} + \dfrac{b}{1-P}= \dfrac{a}{P}\left( \dfrac{1-P}{1-P} \right) + \dfrac{b}{1-P} \left(\dfrac{P}{P}\right)
    $$

    Expand:

    $$
    \dfrac{a}{P} + \dfrac{b}{1-P} = \dfrac{a(1-P) + b(P)}{P(1-P)}
    $$

    Since

    $$
    \dfrac{1}{P(1-P)} = \dfrac{a}{P} + \dfrac{b}{1-P} = \dfrac{a(1-P) + b(P)}{P(1-P)}
    $$

    we must have $a(1-P) + bP = 1$ (i.e., the numerator must be $1$ to match the denominator $P(1-P)$) and hence $a - aP + bP = P(b-a) + a = 1$.

    So what values of $a$ and $b$ satisfy this equation? Well, no factor of $P$ appears; we just have the constant $1$. So, we must have that $b - a = 0$ and we need the constant $a$ to be equal to $1$. Therefore, the only solution is $b = a = 1$ and so we have

    $$
    \dfrac{1}{P(1-P)} = \dfrac{a}{P} + \dfrac{b}{1-P} = \dfrac{1}{P} + \dfrac{1}{1-P}
    $$

    With this decomposition in hand, we proceed with the integration step.

    $$
    \begin{align*} \int \dfrac{1}{P(1-P)}\ dP & = \int \left( \dfrac{1}{P} + \dfrac{1}{1-P} \right)\ dP \\ & = \int \dfrac{1}{P}\ dP + \int \dfrac{1}{1 - P}\ dP & \text{using the sum rule} \\ & = \ln{\mid P \mid} - \ln{\lvert 1 - P \rvert} + c & \text{by inspection or substitution} \\ & = \ln{\left \lvert \dfrac{P}{1-P} \right \rvert}+c & \text{using logarithm rule} \end{align*}
    $$

    Since the function $\ln{\left \lvert \dfrac{P}{1-P} \right \rvert}$ is an antiderivative of $\dfrac{1}{P(1-P)}$, we get

    $$
    \begin{align*}\int \dfrac{1}{P(1-P)} & = \int dt \\ \ln{\left \lvert \dfrac{P}{1-P} \right \rvert} & = t + C \end{align*}
    $$

    Remember that we have the built-in restrictions that $P \neq 0,1$.

    It remains to solve for the function, $P$. To make things simpler, we're going to introduce a negative factor here in order to flip the numerator and denominator within the $\ln$ function. This is actually going to make our algebra simpler in the end.

    $$
    \begin{align*} \ln{\left \lvert \dfrac{P}{1-P} \right \rvert} & = t + C \\ -\ln{\left \lvert \dfrac{1 - P}{P} \right \rvert} & = t+C \\ \ln{\left \lvert \dfrac{1-P}{P} \right \rvert} & = -t - C \\ \left \lvert \dfrac{1-P}{P} \right \rvert & = e^{-t-C} & \text{taking the exponential of both sides}\\ \left \lvert \dfrac{1-P}{P} \right \rvert & = \pm e^{-C}e^{-t} & \text{removing the absolute value signs} \end{align*}
    $$

    Again, we can replace the constant $\pm e^{-C}$ with a new constant, $A$, that ranges over all real numbers except for $0$ and so we get

    $$
    \dfrac{1-P}{P} = Ae^{-t}, \quad A \neq 0
    $$

    Solving for $P$ in this last equation, we get

    $$
    \begin{align*} \dfrac{1}{P} - 1 & = Ae^{-t} \\ \dfrac{1}{P} & =1+Ae^{-t} \\ P & = \dfrac{1}{1+Ae^{-t}} \end{align*}
    $$

    *We can check separately that $P = 0$ and $P = 1$ are also solutions to the differential equation*.

    Well, if you can remember this far back after that long solution, the question asked us to solve not a general differential equation, but we want to find a particular solution to the initial value problem (i.e., we need to find a solution to the differential equation that passes through the point $(0,2)$). So we have this infinite family of solutions involving the exponentials and we have the solutions $P = 0$ and $P = 1$.

    First we note that the solutions $P = 0$ and $P = 1$ definitely do not go through the point $(0,2)$, since they're constant functions at $P = 0$ or at the height of $P = 1$. So any solution passing through this point must be from our infinite family involving the exponentials. Well, let's try and solve for $A$.

    $$
    P(0) = \dfrac{1}{1+Ae^{-0}} = \dfrac{1}{1+A} = 2
    $$

    In other words,

    $$
    \begin{align*} A+1 & = \dfrac{1}{2} \\ A & = -\dfrac{1}{2} \end{align*}
    $$

    Therefore, the solution that goes through $(0,2)$ is given by the following equation:

    $$
    P(t) = \dfrac{1}{1 - \dfrac{1}{2} e^{-t}}
    $$

### Summary

Let's just review, quickly, the method for solving separable equations.

**Fact:** In general, if a differential equation can be written in the form

$$
\dfrac{dy}{dx} = g(x)f(y)
$$

then the solutions to the given differential equation are exactly the curves $y$ satisfying $\displaystyle \int \dfrac{1}{f(y)}~ dy = \int g(x)~ dx$ and $f(y) \neq 0$ and perhaps the curves satisfying $f(y) = 0$. In other words, if we can split our differential equation into a product of two functions (a function of only $x$ and another function of only $y$), then we can solve the equation by separating the variables and integrating.

**Step 1:** Separate the variables: $\dfrac{1}{f(y)}~ dy = g(x)~ dx$, $f(y) \neq 0$.

**Step 2:** Integrate both sides: $\displaystyle \int \dfrac{1}{f(y)}~ dy = \int g(x)~ dx$, $f(y) \neq 0$. (Don't forget the integration constant $c$).

**Step 3:** If necessary, solve for $y$ to find a family of solutions.

**Step 4:** Check any possible restricted solutions satisfying $f(y) = 0$.

**Step 5:** If dealing with an initial value problem, then find the particular solution passing through the point $(x_{0}, y_{0})$.

## Lesson Part 5

### The Logistic Model

I'd like to finish this module with a discussion of a more general idea of population growth. This is called the logistic model. The differential equation that we dealt with in example 3 is known as the logistic equation for population growth.

Let $P$ denote the number of individuals in a given population.

The general equation is given by

$$
\dfrac{dP}{dt} = kP\left( 1 - \dfrac{P}{M} \right)
$$

where $k$ is the growth constant and the constant $M$ is what is called the carrying capacity. If we let $M = 1$ and $k = 1$, this formula reduces to the differential equation from example 3.

What is the use of this equation? Well, the law of natural growth that we saw in the previous module is appropriate for modelling a population under ideal conditions, but the logistic equation reflects the fact that, in reality, an environment has limited space and resources.

The constant $M$ represents the maximum population that the environment can sustain, long term. The logistic model assumes that the population obeys the law of natural growth if the population, $P$, is small compared to $M$, that is,

$$
\dfrac{dP}{dt} \approx kP
$$

if $P$ is small compared to $M$. This reduces to the usual equation for exponential growth if $P$ is small.

Can we see this in the actual logistic equation? Well, if $P$ is small then we have the following:

$$
\dfrac{P}{M} \approx 0
$$

So:

$$
1 - \dfrac{P}{M} \approx 1
$$

Thus:

$$
\begin{align*} \dfrac{dP}{dt} & \approx kP \times 1 \\ & \approx kP \end{align*}
$$

But the logistic equation also contains information about what happens to the population as it grows and approaches the carrying capacity. In particular, the population levels off when $P$ approaches $M$ and *decreases* if $P$ ever exceeds $M$.

How do we see this in the actual logistic equation?

<!-- -->

-   If $P \rightarrow M$, then $\dfrac{P}{M} \rightarrow 1$, so $1 - \dfrac{P}{M}\rightarrow 0$. Thus $\dfrac{dP}{dt} \rightarrow 0$.

    In other words, the population isn't changing much. So this corresponds to the population leveling off as $P$ approaches $M$.

-   If $P \gt M$, then $\dfrac{P}{M} \gt 1$, so $1 - \dfrac{P}{M} \lt 0$. Therefore $\dfrac{dP}{dt} \lt 0$.

    This means that the population will decrease.

We can solve the logistic equation using a similar method as in example 3, and you will do so in the exercises.

For now, we will have a look at the direction field (for $k = 0.2$ and $M = 200$):

![](../../../assets/cemc/calculus-and-vectors/b2c9d1c3-logistic_combined.png)

Here you see the direction field drawn and a sketch of a few solutions through the direction field. Observe that our assumptions are reflected in the various solutions sketched on the direction field.

<!-- -->

-   If the initial population, $P(0) = P_{0}$, is small compared to $M$, then the population curve starts out growing exponentially. (For example, the bottom curve starts out growing exponentially.)
-   As $P$ approaches the carrying capacity (which is $M = 200$), we see that the population curve starts to level off and approach $M$.
-   If $P_{0} \gt M$, then the population decreases gradually to $M$.
-   If $P_{0} = M$, then the population stays steady at $M$, and if $P_{0} = 0$ then the population remains at $0$ at any later time.

### In the Module Exercises

<!-- -->

-   You will get a chance to study the various models and differential equations that we have introduced in more detail. In particular, you will have a look at the logistic equation as it applies to population growth.
-   You will get a chance to explore some more complicated models and complicated differential equations and how they apply to physical situations, as most of the models we discussed are very restrictive and assume ideal conditions.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 01 |

## Review

### Question 01—Version 1

Consider the following differential equations and select all equations that are separable.

<!-- -->

a.  $y^4 \dfrac{d y}{d x}=\dfrac{\cos (y)}{e^x}+\dfrac{y}{e^x}$
b.  $\dfrac{d y}{d x}=e^x+1$
c.  $\dfrac{d y}{d x}=x^3-y$

#### Answer—Version 1

a\) $y^4 \dfrac{d y}{d x}=\dfrac{\cos (y)}{e^x}+\dfrac{y}{e^x}$

b\) $\dfrac{d y}{d x}=e^x+1$

#### Feedback—Version 1

Since $y^4 \dfrac{d y}{d x}=\dfrac{\cos (y)}{e^x}+\dfrac{y}{e^x}$ can be rewritten as $\dfrac{d y}{d x}=e^{-x}\left(\dfrac{\cos (y)+y}{y^4}\right)$ we have $\dfrac{d y}{d x}=g(x) f(y)$ where $g(x)=e^{-x}$ and $f(y)=\dfrac{\cos (y)+y}{y^4}$. Therefore the equation is separable.

Since $\dfrac{d y}{d x}=e^x+1=g(x) f(y)$ for $g(x)=e^x+1$ and $f(y)=1$, this equation is separable.

There is no way to factor the equation $\dfrac{d y}{d x}=x^3-y$ into a product of a function of $x$ and a function of $y$. Therefore the equation is not separable.

### Question 01—Version 2

Consider the following differential equations and select all equations that are separable.

<!-- -->

a.  $x^2 \dfrac{d y}{d x}=y^2 \sin (x)+y^2 x$
b.  $\dfrac{d y}{d x}=-2 y^3+2 x$
c.  $\dfrac{d y}{d x}=e^x-5$

#### Answer—Version 2

a\) $x^2 \dfrac{d y}{d x}=y^2 \sin (x)+y^2 x$

c\) $\dfrac{d y}{d x}=e^x-5$

#### Feedback—Version 2

Since $x^2 \dfrac{d y}{d x}=y^2 \sin (x)+y^2 x$ can be rewritten as $\dfrac{d y}{d x}=\left(\dfrac{\sin (x)+x}{x^2}\right) y^2$ we have $\dfrac{d y}{d x}=g(x) f(y)$ where $g(x)=$ $\dfrac{\sin (x)+x}{x^2}$ and $f(y)=y^2$. Therefore the equation is separable.

There is no way to factor the equation $\dfrac{d y}{d x}=-2 y^3+2 x$ into a product of a function of $x$ and a function of $y$. Therefore the equation is not separable.

Since $\dfrac{d y}{d x}=e^x-5=g(x) f(y)$ for $g(x)=e^x-5$ and $f(y)=1$, this equation is separable.

### Question 01—Version 3

Consider the following differential equations and select all equations that are separable.

<!-- -->

a.  $x^5 \dfrac{d y}{d x}=\dfrac{x^2}{e^y}+\dfrac{2}{e^y}$
b.  $\dfrac{d y}{d x}=\sin (x)+3$
c.  $\dfrac{d y}{d x}=x+y$

#### Answer—Version 3

a\) $x^5 \dfrac{d y}{d x}=\dfrac{x^2}{e^y}+\dfrac{2}{e^y}$

b\) $\dfrac{d y}{d x}=\sin (x)+3$

#### Feedback—Version 3

Since $x^5 \dfrac{d y}{d x}=\dfrac{x^2}{e^y}+\dfrac{2}{e^y}$ can be rewritten as $\dfrac{d y}{d x}=\left(\dfrac{x^2+2}{x^5}\right) e^{-y}$ we have $\dfrac{d y}{d x}=g(x) f(y)$ where $g(x)=\dfrac{x^2+2}{x^5}$ and $f(y)=e^{-y}$. Therefore the equation is separable.

Since $\dfrac{d y}{d x}=\sin (x)+3=g(x) f(y)$ for $g(x)=\sin (x)+3$ and $f(y)=1$, this equation is separable.

There is no way to factor the equation $\dfrac{d y}{d x}=x+y$ into a product of a function of $x$ and a function of $y$. Therefore the equation is not separable.

## Exercises

1.  Separate the variables and integrate to find an expression for $y$, defined *implicitly* in terms of $x$.

    <!-- -->

    a.  $\dfrac{dy}{dx} = 2x^3$
    b.  $\dfrac{dy}{dx} = y + 2$
    c.  $\dfrac{dy}{dx} = \dfrac{x^2}{y}$
    d.  $3xy^2\dfrac{dy}{dx} = x + 1$

2.  Solve the separable differential equation.

    <!-- -->

    a.  $y' = -\dfrac{1}{x}$
    b.  $\dfrac{dy}{dt} = y^2$
    c.  $\dfrac{ds}{dt} = \dfrac{2t}{3s^2}$
    d.  $y' = y^3 x^3$

3.  Solve the initial value problem.

    <!-- -->

    a.  $t \dfrac{ds}{dt} = 2, s(1) = 5$
    b.  $\dfrac{dy}{dx} = 3 - y, y(-1) = e + 3$
    c.  $\dfrac{dy}{dt} = \dfrac{t + 2\sec^2(t)}{y}, y(0) = 3$

4.  Find the general solution to the given differential equation, then solve the initial value problem.

    <!-- -->

    a.  $y' = \dfrac{x}{y}, y(0) = 2$
    b.  $y' = 2x(y - 1), y(0) = 0$
    c.  $y' = t^2y + y - 2t^2 - 2, y(0) = 2$

5.  Find an equation of the curve that passes through the point $\left( 1, \frac{1}{4} \right)$ and whose derivative satisfies the equation

    $$
    \dfrac{dy}{dx} = 3x^2y^2
    $$

6.  Solve the following initial value problems

    <!-- -->

    a.  $y' = \dfrac{x\sin(x)}{2y}, y(0) = \sqrt{2}$
    b.  $y' = (y + 1)\cos\left( \frac{\pi}{2} x \right), y(2) = 2$

7.  A free-falling skydiver is acted upon by two forces: the force of gravity (acting downwards), and air resistance (acting upwards). The force of gravity is constant and equal to $mg$, where $m$ is the mass of the skydiver and $g$ is the acceleration due to gravity. Assuming that the force due to air resistance is proportional to the velocity of the falling body, by Newton's second law of motion, the velocity of a skydiver satisfies the differential equation

    $$
    mg - kv = m \dfrac{dv}{dt}
    $$

    for some positive constant $k$.

    <!-- -->

    a.  Let $g = 10$ m/s<sup>2</sup> and $k = 0.2$, and suppose that the mass of the skydiver is $m = 70$ kg. Solve this differential equation by separating the variables $v$ and $t$.
    b.  Assuming that the skydiver starts from rest ($v(0) = 0$), find an equation for the velocity function $v(t)$, using the values from part a). What is the limit of $v(t)$ as $t$ approaches infinity?
    c.  Draw a rough sketch of $v(t)$ for $t \geq 0$.

8.  Suppose that the population of trout in a lake, after $t$ days, satisfies the logistic equation

    $$
    \dfrac{dP}{dt} = kP \left( 1 - \frac{P}{150} \right)
    $$

    for some positive constant $k$.

    <!-- -->

    a.  Solve this differential equation, in terms of $k$, using the method outlined in the example 3 of the lessons.

    b.  Given that $k = 0.02$ and $P(0) = 25$, find the equation for $P(t)$ and answer the following questions:

        <!-- -->

        i.  How many trout will be in the lake after $20$ days?
        ii. After how many days will there be $110$ trout in the lake?
        iii. Find the size of the trout population in the long run. That is, find $\displaystyle \lim_{t \to \infty} P(t)$.

9.  In a chemical reaction, $2$ g of reactant $A$ combines with $1$ g of reactant $B$ to produce $3$ g of a substance $C$. Let $A(t)$, $B(t)$, and $C(t)$ denote the amounts of substances $A$, $B$, and $C$ respectively, at time $t$. Suppose that the rate at which the amount $C(t)$ is changing satisfies the differential equation

    $$
    \dfrac{dC}{dt} = \frac{3}{2} AB
    $$

    for all $t \geq 0$.

    <!-- -->

    a.  If there are $C(t)$ grams of substance $C$ at time $t \geq 0$, then what fraction of $C(t)$ will have come from reactant $A$? What fraction will have come from reactant $B$?

    b.  If there are $6$ grams of reactant $A$ and $2$ grams of reactant $B$ at $t = 0$, then find expressions for $A(t)$ and $B(t)$ in terms of $C(t)$. Hence, show that the given differential equation can be rewritten as

        $$
        3 \dfrac{dC}{dt} = (9 - C)(6 - C)
        $$

    c.  Plot a direction field for the differential equation from part b) for $0 \leq C \leq 9$, and $0 \leq t \leq 4$. If $C(0) = 0$, then what does the direction field predict as the outcome of the reaction as time passes?

    d.  Verify your prediction from part c) by solving the differential equation for $C(t)$ with $C(0) = 0$, and examining the limit as $t \to \infty$.

10. Many differential equations are not separable, but some may still be solved using other techniques. In this problem, you will solve a first-order differential equation that is not separable, but is what is called a *linear differential equation*. Consider the differential equation

    $$
    y' + \frac{1}{x}y = x
    $$

    This equation can be solved by using what is called an *integrating factor*.

    <!-- -->

    a.  Multiply both sides of the equation by the factor $x$ (this is the *integrating factor* of the DE). Express the left-hand side of the new equation as a derivative of the form $\dfrac{d}{dx} \Big( g(x) f(y) \Big)$ for some function $f$ and $g$.
    b.  Integrate both sides of the differential equation from part b), with respect to $x$, and solve for the function $y$. Verify that the family of functions obtained in the solution are in fact solutions to the original differential equation.
    c.  Solve the initial value problem $y' + \dfrac{1}{x} y = x, y(2) = 1$.

??? success "Answers"

    1.  <!-- -->

        a.  $y = \dfrac{1}{2}x^4 + c$
        b.  $\ln\left\lvert y + 2 \right\rvert = x + c$
        c.  $\dfrac{y^2}{2} = \dfrac{x^3}{3} + c$
        d.  $y^3 = x + \ln\left\lvert x \right\rvert + c$

    2.  <!-- -->

        a.  $y = -\ln\left\lvert x \right\rvert + c$
        b.  $y = -\dfrac{1}{x + c}$ and $y = 0$
        c.  $s = \sqrt[3]{t^2 + c}$
        d.  $y = \pm \sqrt{\dfrac{2}{C - x^4}}$ and $y = 0$

    3.  <!-- -->

        a.  $s = 2 \ln\left\lvert t \right\rvert + 5$
        b.  $y = 3 + e^{-x}$
        c.  $y = -\sqrt{t^2 + 4\tan(t) + 9}$

    4.  <!-- -->

        a.  $y = \sqrt{x^2 + 4}$
        b.  $y = 1 - e^{x^2}$
        c.  $y = 2$

    5.  $y = \dfrac{1}{5 - x^3}$

    6.  <!-- -->

        a.  $y = \sqrt{\sin(x) - x \cos(x) + 2}$
        b.  $y = -1 + 3e^{\frac{2}{\pi} \sin\left( \frac{\pi}{2} x \right)}$

    7.  <!-- -->

        a.  $v(t) = \dfrac{mg}{k} + Ce^{-\frac{k}{m} t} = \dfrac{(70)(10)}{(0.2)} + Ce^{-\frac{0.2}{70} t} = 3500 + Ce^{-\frac{1}{350} t}$
        b.  $v(t) = 3500 - 3500e^{-\frac{1}{350} t} = 3500 \left( 1 - e^{-\frac{1}{350}t} \right)$ and $\displaystyle \lim_{t \to \infty} v(t) = 3500$.
        c.  ![Graph of 3500(1 - e^(-t/350))](../../../assets/cemc/calculus-and-vectors/3fe7cade-answer7c.png)

    8.  <!-- -->

        a.  $P = \dfrac{150}{1 + Ae^{-kt}}$, where $A$ is any non-zero constant, or $P = 0$, or $P = 150$ are all solutions.

        b.  <!-- -->

            i.  Approximately $34$ trout
            ii. Approximately $131$ days
            iii. $150$

    9.  <!-- -->

        a.  $\frac{2}{3}$ from $A$ and $\frac{1}{3}$ from $B$
        b.  $A(t) = 6 - \frac{2}{3} C(t)$ and $B(t) = 2 - \frac{1}{3} C(t)$
        c.  The rate of the reaction approaches zero and the amount of substance $C$ approaches $6$ grams. ![Direction field with slope of 0 at y=6 and y=9 negative slope above y=6 and positive slope below](../../../assets/cemc/calculus-and-vectors/7d6b22b5-answer9c.png)
        d.  $C(t) = \dfrac{18\left( e^t - 1 \right)}{3e^t - 2}$, $\displaystyle \lim_{t \to \infty} ~ C(t) = 6$

    10. <!-- -->

        a.  $\dfrac{d}{dx} (xy) = x^2$
        b.  $y = \dfrac{x^2}{3} + \dfrac{c}{x}$, for an arbitrary constant $c$
        c.  $y = \dfrac{x^2}{3} - \dfrac{2}{3x}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\displaystyle \int ~ dy = \int -\dfrac{1}{x} ~ dx \implies y = -\ln\left\lvert x \right\rvert + c$

        b.  If $y \neq 0$, then

            $$
            \int \dfrac{1}{y^2} ~ dy = \int ~ dx \implies -\dfrac{1}{y} = x + c \implies y = \dfrac{1}{-x - c} = -\dfrac{1}{x + c}
            $$

            It is easy to verify that $y = 0$ is also a solution to the differential equation.

        c.  $\displaystyle \int 3s^2 ~ ds = \int 2t dt \implies s^3 = t^2 + c \implies s = \sqrt[3]{t^2 + c}$

        d.  If $y \neq 0$, then

            $$
            \int \dfrac{1}{y^3} ~ dy = \int x^3 ~ dx \implies -\dfrac{1}{2y^2} = \dfrac{x^4}{4} + c
            $$

            Solving for $y$,

            $$
            \begin{align*} -\dfrac{1}{2y^2} &= \dfrac{x^4 + 4c}{4} \\ 2y^2 &= -\dfrac{4}{x^4 + 4c} \\ y^2 &= -\dfrac{2}{x^4 + 4c} \\ y^2 &= \dfrac{2}{-4c - x^4} \\ y^2 &= \dfrac{2}{C - x^4} \end{align*}
            $$

            letting $C = -4c$. It is easy to verify that $y = 0$ is also a solution to the differential equation, so the full set of solutions is

            $$
            y = \pm \sqrt{\dfrac{2}{C - x^4}} \text{ and } y = 0
            $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  Separating the variables, we get

            $$
            \int y ~ dy = \int x ~ dx \implies \frac{1}{2}y^2 = \frac{1}{2}x^2 + c \implies y^2 = x^2 + 2c
            $$

            Thus, every solution to the differential equation is a function of the form

            $$
            y = \pm \sqrt{x^2 + 2c}
            $$

            for some constant $c$. To find the function $y$ that passes through the point $(0, 2)$, substitute and solve

            $$
            2 = y(0) = \sqrt{0^2 + 2c} = \sqrt{2} c
            $$

            so $c = 2$. Therefore, the solution to the initial value problem is $y = \sqrt{x^2 + 4}$.

        b.  If $y \neq 1$, then $\displaystyle \int \dfrac{1}{y - 1} ~ dy = \int 2x ~ dx \implies \ln\left\lvert y - 1 \right\rvert = x^2 + c$. Solving for $y$ in this equation gives the following:

            $$
            \begin{align*} \ln\left\lvert y - 1 \right\rvert &= x^2 + c \\ \left\lvert y - 1 \right\rvert &= e^{x^2 + c} \\ y - 1 &= \pm e^{x^2}e^{c} \\ y &= 1 \pm e^{x^2} e^{c} \end{align*}
            $$

            It is easy to verify that $y = 1$ is also a solution to the differential equation, so the general solution is

            $$
            y = 1 + Ce^{x^2}, C \in \mathbb{R}
            $$

            To solve the initial value problem, we need to find which function passes through the point $(0, 0)$, so we solve

            $$
            0 = 1 + C e^{0^2} = 1 + c
            $$

            and get $C = -1$. Therefore, the solution to the initial value problem is $y = 1 - e^{x^2}$.

        c.  We can factor the differential equation as

            $$
            y' = y \left( t^2 + 1 \right) - 2 \left( t^2 + 1 \right) = \left( t^2 + 1 \right) \left( y - 2 \right)
            $$

            making the equation separable. Separating the variables and integrating,

            $$
            \begin{align*} \dfrac{dy}{dt} &= \left( t^2 + 1 \right) \left( y - 2 \right) \\ \int \dfrac{1}{y - 2} ~ dy &= \int \left( t^2 + 1 \right) ~ dt, y \neq 2 \\ \ln\left\lvert y - 2 \right\rvert &= \dfrac{t^3}{3} + t + c \\ \left\lvert y - 2 \right\rvert &= e^{\mathord{\tfrac{t^3}{3}} + t + c} \\ y - 2 &= \pm e^{c} e^{\mathord{\tfrac{t^3}{3}} + t} \end{align*}
            $$

            It is easy to verify that $y = 2$ is also a solution to the differential equation, so the general solution can be written as

            $$
            y = 2 + Ce^{\mathord{\tfrac{t^3}{3}} + t}, C \in \mathbb{R}
            $$

            To solve the initial value problem, we need to find the function which passes through the point $(0, 2)$. Substituting and solving,

            $$
            2 = y(0) = 2 + Ce^{\mathord{\tfrac{0^2}{3}} + 0} = 2 + C e^0 = 2 + C
            $$

            so $C = 0$. Therefore, the solution to the initial value problem is the constant function $y = 2$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  We have $\displaystyle \int 2y ~ dy = \int x\sin(x) ~ dx$, so $y^2 = \sin(x) - x\cos(x) + c$, using integration by parts. Thus, $y = \pm \sqrt{ \sin(x) - x \cos(x) + c}$. Using the initial conditions, $\sqrt{\sin(0) - 0\cos(0) + c} = \sqrt{c} = \sqrt{2}$, so $c = 2$. Therefore, the solution is

            $$
            y = \sqrt{\sin(x) - x\cos(x) + 2}
            $$

        b.  Separating the variables,

            $$
            \begin{align*} \int \dfrac{1}{y + 1} ~ dy &= \int \cos\left( \frac{\pi}{2} x \right) ~ dx \\ \ln\left\lvert y + 1 \right\rvert &= \frac{2}{\pi} \sin\left( \frac{\pi}{2} x \right) + c \\ \left\lvert y + 1 \right\rvert &= e^{\mathord{\tfrac{2}{\pi} \sin\left( \tfrac{\pi}{2} x \right)} + c} \\ y + 1 &= \pm e^c e^{\mathord{\tfrac{2}{\pi} \sin\left( \tfrac{\pi}{2} \right)}} \end{align*}
            $$

            It is easy to verify that $y = -1$ is also a solution, so the general solution is

            $$
            y = -1 + Ce^{\mathord{\tfrac{2}{\pi} \sin\left( \tfrac{\pi}{2} x \right)}}
            $$

            where $C$ is any constant. Substituting the point $(2, 2)$,

            $$
            2 = y(2) = -1 + Ce^{\mathord{\tfrac{2}{\pi} \sin\left( \tfrac{\pi}{2} (2) \right)}} = -1 + Ce^{\mathord{\tfrac{2}{\pi} \sin(\pi)}} = -1 + Ce^{0} = -1 + C
            $$

            so $C = 3$. Therefore, the solution to the initial value problem is the function

            $$
            y = -1 + 3e^{\mathord{\tfrac{2}{\pi} \sin\left( \tfrac{\pi}{2} x \right)}}
            $$

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Separating the variables and integrating,

            $$
            \int \dfrac{1}{P\left( 1 - \tfrac{P}{150} \right)} ~ dP = \int k ~ dt
            $$

            Rewrite the integrand on the left hand side,

            $$
            \dfrac{1}{P \left( 1 - \tfrac{P}{150} \right)} = \dfrac{150}{P(150 - P)}
            $$

            and then attempt to write it as a fraction of the form

            $$
            \dfrac{150}{P(150 - P)} = \dfrac{a}{P} + \dfrac{b}{150 - P}
            $$

            for some constants $a$ and $b$. Putting these two fractions over a common denominator,

            $$
            \dfrac{a}{P} + \dfrac{b}{150 - P} = \dfrac{a(150 - P) + bP}{P(150 - P)}
            $$

            and hence $150a - aP + bP = P(b - a) + 150a = 150$, giving $a = b = 1$. Then,

            $$
            \begin{align*} \int \dfrac{1}{P \left( 1 - \tfrac{P}{150} \right)} ~ dP &= \int k ~ dt, P \neq 0, 150 \\ \int \left( \dfrac{1}{P} + \dfrac{1}{150 - P} \right) ~ dP &= \int k ~ dt \\ \ln\left\lvert P \right\rvert - \ln\left\lvert 150 - P \right\rvert &= kt + c \\ \ln\left\lvert \dfrac{P}{150 - P} \right\rvert &= kt + c \\ -\ln\left\lvert \dfrac{150 - P}{P} \right\rvert &= kt + c \\ \ln\left\lvert \dfrac{150 - P}{P} \right\rvert &= -kt - c \\ \left\lvert \dfrac{150 - P}{P} \right\rvert = e^{-kt - c} \\ \dfrac{150 - P}{P} &= \pm e^{-c} e^{-kt} \\ \dfrac{150}{P} - 1 &= Ae^{-kt} \\ P &= \dfrac{150}{1 + Ae^{-kt}} \end{align*}
            $$

            where $A$ is any non-zero constant.

            It is easy to verify that $P = 0$ and $P = 150$ are also solutions to the differential equation, so the general solution is

            $$
            P = \dfrac{150}{1 + Ae^{-kt}}
            $$

            where $A$ is any constant (including $0$), or the special case of $P = 0$.

        b.  Note that $P(t) = \dfrac{150}{1 + Ae^{-kt}} = \dfrac{150}{1 + Ae^{-0.02t}}$ and $P(0) = 25 \implies \dfrac{150}{1 + A} = 25 \implies 1 + A = 6 \implies A = 5$. Thus, $P(t) = \dfrac{150}{1 + 5e^{-0.02t}}$.

            <!-- -->

            i.  $P(20) = \dfrac{150}{1 + 5e^{-0.02(20)}} = \dfrac{150}{1 + 5e^{-0.4}} \approx 34.47$, so there will be approximately $34$ trout in the lake after $20$ days.

            ii. We want $t$ such that $P(t) = \dfrac{150}{1 + 5e^{-0.02t}} = 110$. Solving,

                $$
                \begin{align*} \dfrac{150}{110} &= 1 + 5e^{-0.02t} \\ \frac{1}{5} \left( \frac{15}{11} - 1 \right) &= e^{-0.02t} \\ -0.02t &= \ln\left( \frac{1}{5} \left( \frac{15}{11} - 1 \right) \right) \\ &\approx -2.62 \\ t &\approx 131 \end{align*}
                $$

                Therefore, there will be $110$ trout in the lake after approximately $131$ days.

            iii. Evaluating, $\displaystyle \lim_{t \to \infty} P(t) = \lim_{t \to \infty} \dfrac{150}{1 + 5e^{-0.02t}} = \dfrac{150}{1 + 0} = 150$.

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  Multiplying the equation using an integrating factor of $x$ gives

            $$
            \dfrac{dy}{dx} + \dfrac{1}{x}y = x \implies x \dfrac{dy}{dx} + y = x^2
            $$

            Observe that, by the product rule,

            $$
            \dfrac{d}{dx} (xy) = x\dfrac{dy}{dx} + y\dfrac{d}{dx}(x) = x\dfrac{dy}{dx} + y
            $$

            which matches the expression on the right hand side of the first equation. Therefore, the differential equation can be rewritten as

            $$
            \dfrac{d}{dx}(xy) = x^2
            $$

            In this case, $g(x) = x$ and $f(y) = y$.

        b.  Integrating both sides of the differential equation from part a) gives

            $$
            \int \dfrac{d}{dx}(xy) ~ dx = \int x^2 ~ dx \implies xy = \dfrac{x^3}{3} + c
            $$

            since an antiderivative of $\dfrac{d}{dx} (xy)$ is $xy$. Solving for $y$, the general solution is

            $$
            y = \dfrac{x^2}{3} + \dfrac{c}{x}
            $$

            where $c$ is any constant.

        c.  Since we want $y(2) = 1$, we need to find $c$ such that

            $$
            y(2) = \dfrac{(2)^2}{3} + \dfrac{c}{2} = 1
            $$

            using the family of solutions from part b). This implies that $c = -\frac{2}{3}$ and, therefore, the solution to the initial value problem is

            $$
            y = \dfrac{x^2}{3} - \dfrac{2}{3x}
            $$
