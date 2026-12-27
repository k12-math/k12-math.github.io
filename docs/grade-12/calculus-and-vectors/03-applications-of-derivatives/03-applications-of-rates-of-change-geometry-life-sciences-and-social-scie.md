---
title: "Applications of Rates of Change: Geometry, Life Sciences, and Social Sciences"
source: "https://courseware.cemc.uwaterloo.ca/11/21/assignments/157"
course: "Calculus and Vectors"
---

# Applications of Rates of Change: Geometry, Life Sciences, and Social Sciences

## Lesson Part 1

### Introduction

Calculus, specifically the derivative, is a crucial tool for understanding relationships involving change.

Calculus is used in physics, chemistry, biology, and economics, where rates of change are extensively studied.

Understanding rates of change enables experts to make reasonably accurate predictions about various phenomena.

Thus, the definition of a derivative as an instantaneous rate of change has many uses in real world applications.

Rates of change exist in many forms throughout the physical world:

<!-- -->

-   Physics (Speed)—change in distance with respect to time. In general, we look at rates of change in terms of motion.
-   Chemistry and Industry (Filling and Draining Rates)—change in volume with respect to time
-   Construction and Infrastructure—change in area with respect to time
-   Economics—changes in profit with respect to cost
-   Biology (Population Dynamics)—change in predator population with respect to a prey's population
-   Medicine (Oncology and Infectious Diseases)—change in tumour size over time; growth of epidemics

And, of course, there are many more.

### Example 1

At a winter fair, a cube of ice with $1$ metre side length melts in the daytime sun. Its volume, in cubic metres, at $t$ hours is given by $V(t)=-\frac{1}{540}t^3+1$ m$^3$.

Notice how here we've used $V$ to represent the volume of the ice and $t$ to represent the time as the volume of ice melts.

#### Example 1—Part A

Determine an equation that will calculate the instantaneous rate of change of the volume of the ice cube with respect to time, $t$.

??? success "Solution"

    We will use the derivative.

    The derivative of a function represents the instantaneous rate of change of the dependent variable with respect to the independent variable.

    So, the equation that calculates the instantaneous rate of change of the volume of the cube with respect to time is $V'(t)=-\frac{1}{180}t^2$ m$^3$/h.

    Now that we have a general equation which will calculate the instantaneous rate of change, we can do so for any particular time.

#### Example 1—Part B

How fast is the volume of the ice cube changing $3$ hours after it is placed outside?

??? success "Solution"

    Since we're looking at three hours after it is placed outside, we will substitute $t=3$ into the formula for the instantaneous rate of change: $V'(t)=-\frac{1}{180}~t^2$ m$^3$/h.

    $$
    \begin{align*}V'(3) & =-\frac{1}{180}(3)^2 \\ &=-\frac{1}{20} \text{ m}^3\text{/h}\end{align*}
    $$

    After we calculate this, we see that the volume of ice is changing at $\frac{1}{20}$ of a cubic meter per hour. Since there is a negative sign attached to this value, we know $V'(3)=-\frac{1}{20}$ m$^3$/h $\lt0$. This means that the volume of the cube is decreasing three hours after the ice is put into the sun.

#### Example 1—Part C

When will the ice cube have completely melted? How fast was the ice cube melting just before it melted completely?

??? success "Solution"

    To calculate when the ice cube will have completely melted, we want the volume to be equal to zero. That is, the ice cube will have completely melted when $V(t)=0$.

    Once we substitute $V=0$ into our equation, we can now solve for $t$ to find the time when the volume will be zero:

    $$
    \begin{align*}V(t)&=-\frac{1}{540}t^3+1 \\0 &=-\frac{1}{540}t^3+1 \\ t^3 &=540 \\ t &=\sqrt[3]{540}\approx 8.14 \text{ hours} \end{align*}
    $$

    In this case, solving for $t$ tells us that the ice will have melted completely at approximately $8.14$ hours after the cube of ice is placed in the sun.

    To determine how fast the ice cube was melting just before it vanished, substitute $t=8.14$ into the formula for the instantaneous rate of change, $V'(t)=-\frac{1}{180}t^2$, to determine how fast the ice cube was melting at that point.

    $$
    \begin{align*}V'(8.14) &=-\frac{1}{180}(8.14)^2 \\ &=-0.37 \text{ m}^3\text{/h}\end{align*}
    $$

    Thus, the ice cube will have completely melted approximately $8.14$ hours after being taken outside and it was melting at a rate of $0.37$ m$^3$/h just before it vanished.

### Check Your Understanding A

#### Question

Suppose that $t$ hours after a casserole is placed in an oven, the temperature of the casserole (in $^{\circ}F$) is given by the formula:

$T(t)=20+t-\dfrac{18}{(t+2)}$

<!-- -->

a.  What does the value of $T^\prime(1)$ represent?

    <!-- -->

    -   The average rate of change of the temperature of the casserole over the first hour.
    -   The instantaneous rate of change of the temperature of the casserole one hour after being placed in the oven.
    -   The temperature of the casserole one hour after being placed in the oven.
    -   The instantaneous rate of change of the temperature of the casserole at 1 p.m.

b.  What is the value of $T^\prime(1)$ in $^{\circ}F$ per hour? (Rounded to 1 decimal place)

??? success "Answer"

    <!-- -->

    a.  $T^\prime(1)$ represents the instantaneous rate of change of the temperature of the casserole one hour after being placed in the oven.
    b.  $T^\prime(1)=3.0^{\circ}F$ per hour.

    **Feedback**

    Since $T(t)=20+t-\dfrac{18}{(t+2)}$ represents the temperature of the casserole after $t$ hours, $T^\prime(t)$ represents the instantaneous rate of change of the temperature after $t$ hours.

    Differentiating the function $T(t)$ we get:

    $T^\prime(t)=1+\dfrac{18}{(t+2)^2}$

    and so, $T^\prime(1)=1+\dfrac{18}{9}=3.0^{\circ}F$ per hour.

## Lesson Part 2

### Example 2

In a town, the population, $P(t)$, of raccoons $t$ years after the beginning of the year 2000 is modelled by $P(t)=0.04t^3+0.7t^2-2t+35$.

For example, at the beginning of 2001, the population was approximately $P(1)=33.74$.

Now, notice here that we are modelling the population growth of raccoons using a polynomial function, which is continuous. Strictly speaking, this is not quite correct, because population growth cannot be continuous. Really, the population would jump up or down discretely whenever there is a birth or a death. So this function is a continuous approximation of the growth.

For example, the function value, $P(1)=33.75$, doesn't mean that there are $33$ and $\frac{3}{4}$ raccoons after one year. In other words, we're not saying that we're counting partial raccoons in the population. It means that there are approximately $34$ raccoons in the population at this time.

We use a continuous approximation in order to talk about instantaneous growth rates. In fact, we need a differentiable function in order to apply our calculus tools. So let's answer some questions about the growth of this population.

#### Example 2—Part A

Given $P(t)=0.04t^3+0.7t^2-2t+35$, how quickly was the population of raccoons changing at the start of 2010?

??? success "Solution"

    We are looking for the instantaneous growth rate of the raccoon population at the start of 2010.

    Since the model is continuous and differentiable, we can find the instantaneous rate of change of the raccoon population at time $t$ by differentiating $P(t)$. Differentiating with respect to time, we have

    $$
    P'(t)=0.12t^2+1.4t-2
    $$

    This is our formula for the instantaneous rate of change.

    Since the beginning of 2010 is $10$ years after the beginning of 2000, we can find $P'(10)$ to determine how the population was changing at the start of 2010. Substituting $t = 10$ into the expression for the derivative gives

    $$
    \begin{align*} P'(t) & =0.12t^2+1.4t-2 \text{ raccoons per year} \\ P'(10) & =0.12(10)^2+1.4(10)-2 \\ & =24 \text{ raccoons per year}\end{align*}
    $$

    Therefore, the instantaneous rate of change of the population at the start of 2010 was $24$ raccoons per year.

    So how do we interpret this numerical result? This does not mean that the population gained $24$ raccoons at the start of 2010. It means that, at this exact instant, the population was growing at a rate of approximately $24$ raccoons per year.

    Another way to think about that is, if the growth rate remained constant at this rate for the entire year, then the population would have $24$ more raccoons at the end of 2010. Again, since this is only an approximation, it is possible here to get a rate of change that's not even an integer. As before, a derivative value of, say, $P'(t)=5.25$, should be interpreted as increasing by approximately $5$ raccoons per year.

#### Example 2—Part B

Given $P(t)=0.04t^3+0.7t^2-2t+35$, when was the population of raccoons increasing by $10$ raccoons per year?

??? success "Solution"

    In this case, we know the rate of change of the raccoon population.

    Here, we must find when $P'(t)=10$.

    Substituting the value of $10$ into our derivative function, we can now rearrange and simplify this equation to receive the following quadratic equation:

    $$
    \begin{align*}P'(t) & =0.12t^2+1.4t-2 \\ 10 &=0.12t^2+1.4t-2 \\ 0 &=0.12t^2+1.4t-12 \\ 0 & =3t^2+35t-300 \end{align*}
    $$

    We simplified this by multiplying both sides by $25$.

    Now, this quadratic equation does not factor nicely, so let's use the quadratic formula to help us solve this quadratic equation:

    $$
    \begin{align*} t & =\dfrac{-35\pm \sqrt{35^2-4(3)(-300)}}{2(3)} \\ & =\dfrac{-35\pm \sqrt{4825}}{6} \\ & =\dfrac{-35\pm 5\sqrt{193}}{6}\end{align*}
    $$

    Within this expression, there are two values of $t$, there is a positive value and a negative value if we were to evaluate them.

    However, our model says $t\gt0$, so we only need to consider the positive value of $t$. Thus, we have $t=\dfrac{-35+ 5\sqrt{193}}{6} \approx 5.74$ years.

    Therefore, roughly, at $5\frac{3}{4}$ years after 2000, around the beginning of September in 2005, the population was increasing by $10$ raccoons per year.

#### Example 2—Part C

Recall $P(t)=0.04t^3+0.7t^2-2t+35$. During one year, food for the raccoons became scarce and the population was at a minimum. In what year did this occur?

??? success "Solution"

    In previous modules, we saw that a local minimum value occurs when the derivative is equal to $0$. So in this case, we are going to let $P'(t)=0$ and solve for the corresponding $t$.

    Substituting $0$ into the formula for the derivative and simplifying this, we again receive a quadratic equation:

    $$
    \begin{align*}P'(t) & =0.12t^2+1.4t-2 \\ 0 &=0.12t^2+1.4t-2 \\ 0 & =3t^2+35t-50 \end{align*}
    $$

    We simplified this by multiplying both sides by $25$.

    Once again, this quadratic equation cannot be factored nicely, so we'll use the quadratic formula to help us find the value of $t$.

    $$
    \begin{align*} t & =\dfrac{-35\pm \sqrt{35^2-4(3)(-50)}}{2(3)} \\ & =\dfrac{-35\pm \sqrt{1825}}{6} \\ & =\dfrac{-35\pm 5\sqrt{73}}{6} \\ \end{align*}
    $$

    Again, we know that $t\gt 0$, so we only need to consider the positive value of $t$ that the quadratic formula produces. Thus, the population must have been at a minimum when $t=\dfrac{-35+ 5\sqrt{73}}{6}\approx 1.29$ years.

    Therefore, during April 2001 the population of raccoons was at a minimum. Note that we can verify that this critical point is indeed a local minimum by using the first or second derivative test.

### Check Your Understanding B

#### Question

The population, $P$, of a rat colony after $t$ months can be modelled by the equation:

$P(t)=-10 t^3-105 t^2+540 t+90, t \geq 0$

<!-- -->

a.  What is the population after $t=1$ month?
b.  What is the growth rate after $t=1$ month?
c.  After how many months is the growth rate equal to zero?

??? success "Answer"

    <!-- -->

    a.  $515$ individuals
    b.  $300$ individuals per month
    c.  $t=2$ months

    **Feedback**

    <!-- -->

    a.  The population at $t=1$ is given by $P(1)=-10\left(1^3\right)-105\left(1^2\right)+540+90=515$
    b.  The growth rate of the population at $t=1$ is given by $P^{\prime}(1)$. Since $P^{\prime}(t)=-30 t^2-210 t+540$, we have $P^{\prime}(1)=-30\left(1^2\right)-210(1)+540=300$.
    c.  The growth rate of the population is equal to zero when $P^{\prime}(t)=0$:\
        We have $P^{\prime}(t)=-30 t^2-210 t+540=-30(t+9)(t-2)=0$ when $t=2$ (since we need $t \geq 0$).

## Lesson Part 3

### Examples

Now that we have looked at a few applications of the derivative, let's try a more challenging question.

#### Challenge Question

Consider the triangle formed between the coordinate axes and the tangent line to any point $(a,b)$ on the graph of $f(x)=\dfrac{1}{x}$, $x\ne0$. Prove that the area of this triangle will always be $2$.

Question taken from: Malinowski, R., Murray, D., Shifrin, J., Wilson, L. (2002). *Harcourt Mathematics 12: Advanced Functions and Introductory Calculus*. Toronto, ON: Harcourt Canada Limited.

Now, recall the graph of $f(x)=\dfrac{1}{x}$ has a vertical asymptote at $x= 0$, hence why we will consider the restriction $x \neq 0$.

??? success "Solution"

    Before tackling this problem, it's probably a good idea to make a sketch so that we can visualize what we are talking about.

    On the axes you will see the graph of $\dfrac{1}{x}$ drawn. Let's plot any point, $(a,b)$, on this graph and draw the tangent at this point.

    ![A point on the graph 1 over x, in the first quadrant, is labelled as (a,b).](../../../assets/cemc/calculus-and-vectors/1999f691-challenge_3.png)

    Notice how the tangent intersects the $x$- and $y$-axes at two other points. Now we have a triangle. The triangle vertices are the origin, point $B$, and point $C$.

    ![Point B is where the tangent line to the point (a,b) intersects the y-axis and point C is where the tangent line intersects the x-axis.](../../../assets/cemc/calculus-and-vectors/a28fa231-challenge_5.png)

    Since $x\ne0$, then we know that the $a$ coordinate of the point of tangency cannot be $0$. That is, $a\ne0$. This will help us as we move through the algebra of this question.

    Our first step in proving that the triangle formed has an area of $2$ will be to find an equation that represents the tangent line.

    To make the equation of the tangent line, we must first start at finding its slope. The slope of the tangent is equal to the derivative of our function.

    $$
    m_{\textrm{tangent}}=f'(x)
    $$

    Before we differentiate the function $\dfrac{1}{x}$, let's express it with a negative exponent to make the differentiation simpler.

    $$
    \begin{align*}m_{\textrm{tangent}} & =(x^{-1})' \\ & =-x^{-2} \\ & =-\dfrac{1}{x^2}\end{align*}
    $$

    after putting this back into its fractional form.

    Since the tangent line is drawn at the point $(a, b)$, we know that the value of $x$ in this case is equivalent to $a$. Let's substitute $a$ into our derivative function to get an expression for the slope of the tangent at point $(a, b)$.

    Thus,

    $$
    f'(a)=-\dfrac{1}{a^2}
    $$

    Now, when $x=a$, $f(a)=\dfrac{1}{a}$. Therefore, $b=\dfrac{1}{a}$, where $a\ne0$.

    So, rather than saying that the point of tangency is $(a, b)$, instead we could say that the point of tangency is $\left(a, \dfrac{1}{a}\right)$, where $a \neq 0$.

    We have a point that is on the tangent line and we know its slope. So, using the slope-point equation of the line, $m(x-x_1)=y-y_1$, with $x=a$, $y=\dfrac{1}{a}$, and $m=-\dfrac{1}{a^2}$, the tangent drawn to the point $\left(a,\dfrac{1}{a}\right)$ has equation

    $$
    \begin{align*} -\dfrac{1}{a^2}(x-a) & =y-\dfrac{1}{a} \\ x-a & =-a^2\left(y-\dfrac{1}{a}\right) \\ x-a & =-a^2y+a \\ x+a^2y-2a & =0 \end{align*}
    $$

    Rearranging the equation and simplifying, the equation of the tangent line at the point $(a,b)$ is $x+a^2y-2a=0$. This is the equation of the tangent line at any point along this curve.

    Now, let's consider the triangle again that's in our diagram.

    ![A graph of f(x), the tangent line to a point (a,b), and the triangle formed by the origin and the x and y-intercepts B and C](../../../assets/cemc/calculus-and-vectors/a28fa231-challenge_5.png)

    The base of the triangle is the value at which the tangent crosses the $x$-axis (point $C$) and the height is the value at which the tangent crosses the $y$-axis (point $C$).

    So, if we know the equation of the tangent line and we find its $x$- and $y$-intercept, we have the point where the tangent crosses these axes.

    The tangent line crosses the $x$-axis when $y=0$. Substituting $0$ into our equation of a line, we get

    $$
    \begin{align*}x+a^2(0)-2a &= 0 \\ x &= 2a \end{align*}
    $$

    The tangent line crosses the $y$-axis when $x=0$,

    $$
    \begin{align*} (0)+a^2y-2a &= 0 &\\ a^2y & =2a & \\ y & =\dfrac{2a}{a^2} & \text{ where } a\ne 0 \\ y & =\dfrac{2}{a} & \text{ because } a\ne0\end{align*}
    $$

    Summarizing:

    <!-- -->

    -   The tangent line crosses the $x$-axis when $x=2a$.
    -   The tangent line crosses the $y$-axis when $y=\dfrac{2}{a}$.

    So, we now know the base and height of the triangle. And so we can use these in the formula that calculates the area of the triangle.

    The area of the triangle formed by the tangent through any point $(a,b)$ on the curve $y=\dfrac{1}{x}$, and the coordinate axes is

    $$
    \begin{align*}A &= \dfrac{1}{2}\left(2a\right)\left(\dfrac{2}{a}\right) \\& = 2\end{align*}
    $$

    because $a\ne0$.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 1: Check Your Understanding A | Question 01 |
| Lesson Part 2: Check Your Understanding B | Question 03 |

## Review

### Question 01

Suppose that, $t$ hours after a casserole is placed in an oven, the temperature of the casserole (in $^{\circ}$F) is given by the formula $T(t)=20+t-\dfrac{18}{t+2}$.

<!-- -->

a.  What does the value of $T'(1)$ represent?

    <!-- -->

    -   The average rate of change of the temperature of the casserole over the first hour.
    -   The instaneous rate of change of the temperature of the casserole one hour after being placed in the oven.
    -   The temperature of the casserole one hour after being placed in the oven.
    -   The instaneous rate of change of the temperature of the casserole at $1$ p.m.

b.  How many $^{\circ}$F per hour is the value of $T'(1)$?

??? success "Answer"

    <!-- -->

    a.  $T'(1)$ represents the instaneous rate of change of the temperature of the casserole one hour after being placed in the oven.
    b.  $T'(1)=-1 \pm 0.05 ^{\circ}$F per hour.

    **Feedback**

    Since $T(t)=20+t-\dfrac{18}{t+2}$ represents the temperature of the casserole after $t$ hours, $T^{\prime}(t)=1-\dfrac{18}{(t+2)^2}$ represents the instantaneous rate of change of the temperature after $t$ hours.

    Differentiating the function $T(t)$ we get:

    $T^{\prime}(t)=1-\dfrac{18}{(t+2)^2}$

    and so, $T'(1)=-1 ^{\circ}$F per hour.

### Question 02

A reservoir tank is being drained so that the depth of the water in the tank, $h$ (measured in cm), at time $t$ (measured in hours), is given by:

$h(t)=30-\dfrac{1}{10} t+\dfrac{1}{160} t^2$.

Let $t=0$ correspond to 7:00 a.m.

<!-- -->

a.  What is the interpretation of $h(2)$?

    <!-- -->

    -   The depth of water in the tank at 7:02 a.m.
    -   The depth of water in the tank at 9:00 a.m.
    -   The rate of change of the water in the tank at 9:00 a.m.
    -   The depth of the water in the tank at 2:00 p.m.

b.  Which of the following formulas calculates the instaneous rate of change of the depth of the water at time $t$?

    <!-- -->

    -   $\dfrac{t}{80}-\dfrac{1}{10}$
    -   $\dfrac{1}{10}+\dfrac{t}{80}$
    -   $\dfrac{t}{80}-\dfrac{1}{5}$
    -   $\left(-\dfrac{1}{10}\right)+\dfrac{t}{160}$

c.  At what time is the instantaneous rate of change of water depth equal to zero?

    <!-- -->

    -   3:00 p.m.
    -   12:00 p.m.
    -   8:00 p.m.
    -   7:00 a.m.

??? success "Answer"

    <!-- -->

    a.  The interpretation of $h(2)$is the depth of water in the tank at 9:00 a.m.
    b.  $\dfrac{t}{80}-\dfrac{1}{10}$ calculates the instaneous rate of change of the depth of the water at time $t$.
    c.  The instantaneous rate of change of water depth equals to zero at 3:00 p.m.

    **Feedback**

    <!-- -->

    a.  The variable $t$ is measured in hours. Since $t=0$ corresponds to 7:00 a.m., $t=2$ corresponds to 9:00 a.m. ($2$ hours later). Therefore $h(2)$ is the depth of the water at 9:00 a.m.
    b.  The instantaneous rate of change of the depth of the water at time $t$ is given by the derivative of $h'(t)$: $h'(t)=\dfrac{t}{80}-\dfrac{1}{10}$
    c.  The instantaneous rate of change of water depth is equal to zero when $h'(t)$ is equal to zero: $h'(t)=\dfrac{t}{80}-\dfrac{1}{10}=0$ when $t = 8$ which corresponds to 3:00 p.m.

### Question 03

The population, $P$, of a rat colony after $t$ months can be modelled by the equation:

$P(t)=-10 t^3-105 t^2+540 t+90, t \geq 0$

<!-- -->

a.  What is the population after $t=1$ month?
b.  What is the growth rate after $t=1$ month?
c.  After how many months is the growth rate equal to zero?

??? success "Answer"

    <!-- -->

    a.  $515$ individuals
    b.  $300$ individuals per month
    c.  $t=2$ months

    **Feedback**

    <!-- -->

    a.  The population at $t=1$ is given by $P(1)=-10\left(1^3\right)-105\left(1^2\right)+540+90=515$
    b.  The growth rate of the population at $t=1$ is given by $P^{\prime}(1)$. Since $P^{\prime}(t)=-30 t^2-210 t+540$, we have $P^{\prime}(1)=-30\left(1^2\right)-210(1)+540=300$.
    c.  The growth rate of the population is equal to zero when $P^{\prime}(t)=0$:\
        We have $P^{\prime}(t)=-30 t^2-210 t+540=-30(t+9)(t-2)=0$ when $t=2$ (since we need $t \geq 0$).

## Exercises

1.  Consider a triangle with base $x$ and height $2x$. Find the instantaneous rate of change of the area of the triangle with respect to $x$ when $x = 5$.

2.  Suppose the price of a commodity is given by the quadratic function $P(t) = 3.78 + 0.25t + 0.2t^2$. What is the instantaneous rate of change in the price when $t = 5$?

3.  Suppose the cost $C(q)$ (in dollars) of producing a quantity, $q$, of a product is given by

    $$
    C(q) = 500 + 3q + \dfrac{1}{10}q^2
    $$

    The marginal cost, $M(q)$, equals the instantaneous rate of change of the cost with respect to the quantity. Find the marginal cost when a quantity of $25$ items is being produced.

4.  Let $R(t)$ be the number of centimetres of water that has fallen since midnight, where $t$ is measured in hours. Interpret the following.

    <!-- -->

    a.  $R(9) = 2.5$
    b.  $R'(9) = 0.2$

5.  If the cost, $C$ (in cents), of purifying a litre of water to a purity of $n$ percent is $C(n) = \dfrac{100}{100 - n}$ for $50 \leq n \lt 100$:

    <!-- -->

    a.  Find the instantaneous rate of change of the cost with respect to the purity, $n$.
    b.  Find $C'(92)$. Interpret your results.
    c.  Find $C'(97)$. Interpret your results.

6.  A company can produce widgets at a cost of $\$ 10$ each, plus a fixed cost of $\$ 75$. Therefore, the company's cost function is $C(x) = 10x + 75$, where $x$ is the number of widgets produced.

    <!-- -->

    a.  Find the average cost function.
    b.  Find the marginal average cost function.
    c.  Evaluate the marginal average cost function at $x = 20$. Interpret your result.

7.  The area of a rectangle is changing with respect to time. The width of the rectangle is given by $w(t) = 3t - 1$ and the height of the rectangle is given by $h(t) = \sqrt{t}$, where $t$ is measured in seconds and $w$ and $h$ are in centimetres. Find the rate of change of the area with respect to time when $t = 4$.

8.  The manager of an appliance manufacturing firm determines that when toasters are priced at $p$ dollars apiece, the number sold each month can be modeled by

    $$
    A(p) = \frac{300}{p}
    $$

    The manager estimates that $t$ months from now, the unit price of the toasters will be $p(t) = 0.04t^2 + 18.5$ dollars. At what rate will the monthly demand for toasters, $A(p)$, be changing two years from now? Will it be increasing or decreasing at this time?

9.  The radius of a right circular cylinder is given by $\sqrt{t + 7}$ and its height is $2\sqrt{t}$, where $t$ is measured in seconds and the dimensions are in metres. Find the rate of change of the volume when the height is $6~\text{m}$.

??? success "Answers"

    1.  $10$

    2.  $2.25$

    3.  $8$

    4.  <!-- -->

        a.  $2.5~\text{cm}$ of rain has fallen between midnight and $9~\text{AM}$
        b.  The rain is falling at a rate of $0.2~\text{cm/hr}$ at $9~\text{AM}$

    5.  <!-- -->

        a.  $C'(n) = \dfrac{100}{(100 - n)^2}$
        b.  $C'(92) =\dfrac{100}{64}= 1.5625$
        c.  $C'(97) = \dfrac{100}{9}= 11.\overline{1}$

    6.  <!-- -->

        a.  $\dfrac{10x + 75}{x}$
        b.  $-\dfrac{75}{x^2}$
        c.  Approximately $-0.19$

    7.  $8.75~\text{cm}^2/s$

    8.  $A'(p) \approx -0.33$ per month; demand for toasters decreasing

    9.  $\dfrac{34\pi}{3}~\text{m}^3\text{/s}$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  Taking the derivative to obtain $P'(t)$ and substituting $t = 5$,

        $$
        \begin{align*} P'(t) &= 0.25 + 2(0.2)t \\ P'(5) &= 0.25 + (0.4)(5) \\ &= 0.25 + 2 \\ &= 2.25 \end{align*}
        $$

        We see that the instantaneous rate of change in the price of the good when $t = 5$ is $2.25$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $9$ hours after midnight, or at $9~\text{AM}$, $2.5~\text{cm}$ of rain will have fallen in total.
        b.  The instantaneous rate at which rain falls at $9~\text{AM}$ is $0.2~\text{cm/hr}$. Specifically, if the rate remains unchanged, it means that an hour later, at $10~\text{AM}$, an extra $0.2~\text{cm}$ of rain will have fallen.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Average cost is given by $AC(x) = \dfrac{\text{Total Cost of Units Produced}}{\text{Number of Units Produced}} = \dfrac{10x + 75}{x} = 10 + \dfrac{75}{x}$

        b.  The marginal average cost function is the derivative of the average cost function,

            $$
            MAC(x) = AC'(x) = \dfrac{d}{dx} \left( 10 + \dfrac{75}{x} \right) = -\dfrac{75}{x^2}
            $$

        c.  Substituting $x = 20$ into $MAC(x)$ gives $MAC(20) = -\dfrac{75}{(20)^2} \approx -0.19$. This means that if the company were to produce $21$ widgets (instead of $20$), then the average cost would decrease by $19$ cents per unit.

    7.  There is no solution provided for this question.

    8.  By the chain rule, $\dfrac{dA}{dt} = \left (\dfrac{dA}{dp}\right)\left ( \dfrac{dp}{dt} \right )$. From $A(p) = \dfrac{300}{p}$, we obtain $\dfrac{dA}{dp} = -\dfrac{300}{p^2}$ and from $p(t) = 0.04t^2 + 18.5$, we obtain $\dfrac{dp}{dt} = 0.08t$.

        Thus,

        $$
        \dfrac{dA}{dt} = \left( -\dfrac{300}{p^2} \right) \left( 0.08t \right) = -\dfrac{300}{(0.04t^2 + 18.5)^2} (0.08t)
        $$

        Substituting $t = 24$,

        $$
        \dfrac{dA}{dt} = -\dfrac{300}{\Big(0.04(24)^2 + 18.5\Big)^2}(0.08)(24) = -0.33
        $$

        This means that two years from now, the demand for toasters will be decreasing, at a rate of approximately $0.33$ units less per month, or $4$ units per year.
