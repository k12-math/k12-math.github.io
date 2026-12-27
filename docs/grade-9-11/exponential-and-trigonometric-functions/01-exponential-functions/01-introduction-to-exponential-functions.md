---
title: "Lesson 1: Introduction to Exponential Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/164/assignments/1256"
course: "Exponential and Trigonometric Functions"
---

# Lesson 1: Introduction to Exponential Functions

## Let's Start Thinking

How is it that in the right environment, bacteria can spread so quickly?

[:material-image-outline: Figure: A petri dish with bacteria culture. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-01/ET1-01-P1/petri.jpg){ .figure-link }

<small>Source: Petri Dish - AndreasReh/E+/Getty Images</small>

What is the probability that a coin flipped several times will always come up heads?

[:material-image-outline: Figure: Flipping a coin. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-01/ET1-01-P1/coin-toss.jpg){ .figure-link }

<small>Source: Coin Toss - myhrcat/iStock/Getty Images</small>

These questions, like many more in nature, involve exponential processes.

In this lesson, we will introduce the exponential function. This will provide us with the means to describe and analyze real-world exponential processes.

!!! abstract "Lesson goals"

    <!-- -->

    -   Define exponential growth and exponential decay and determine a function describing these processes.
    -   Evaluate an exponential function with a particular input to determine the outcome of an exponential growth or decay process.

### Try This

Beginning with a shaded square, the following algorithm gives rise to what is known as a Sierpinski carpet:

<!-- -->

1.  Subdivide the square into $9$ congruent smaller squares.
2.  Remove the centre square.
3.  Repeat steps 1 and 2 for each remaining square.

This gives rise to the following pattern.

![Start with a shaded square. Follow steps 1 to 3 for one iteration. Repeat steps 1 to 3 for a second iteration. Continue repeating these steps for more iterations.](../../../assets/cemc/exponential-and-trigonometric-functions/22264ce4-try-this.svg)

<small>Source: Sierpinski Carpet - alejomiranda/iStock/Getty Images</small>

<!-- -->

a.  What fraction of the initial square is shaded after one iteration of this algorithm? What about after two iterations?
b.  Determine an expression for the fraction of the initial square that is shaded after $n$ iterations of this algorithm.

## Exponential Growth

### Folding a Piece of Paper

If you have ever tried to fold a sheet of paper in half repeatedly, you probably discovered that the more folds you make, the harder it is to make the next fold. In fact, after only six or seven folds, making another fold can seem impossible. Why is this?

Let's look at what happens with each fold.

<!-- -->

-   Before we begin folding, there is $1$ layer of paper.
-   After one fold, we will have laid one half of the paper over the other half, resulting in $2$ layers of paper.
-   On the second fold, each of these layers gets folded again, giving us $4$ layers.
-   This repeats for the third fold. Each of the four existing layers gets folded to give a total of $8$ layers.
-   This process continues.

Each time we make a fold, we double the number of layers. With a bit of work, we see that after seven folds, we would have a total of $128$ layers.

This is summarized in the following table.

| Number of Folds | Number of Layers |
| --- | --- |
| $0$ | $1$ |
| $1$ | $2$ |
| $2$ | $4$ |
| $3$ | $8$ |
| $4$ | $16$ |
| $5$ | $32$ |
| $6$ | $64$ |
| $7$ | $128$ |

A sheet of paper is pretty thin, typically only about $0.1$ mm thick. After seven folds, we would have $128$ layers making the stack over a centimetre thick! Such a thick stack is very difficult to fold. And at the same time, the area that we have to work with — that is, the area of each layer — decreases.

It's no wonder then that it can seem impossible to fold a piece of paper in half more than seven times.

Let's look at how the number of layers grows with each fold a bit more closely.

<!-- -->

-   After making the first fold, we have $2$ layers. We can write this as $2^1$.
-   After the second fold, we have $4$ layers. We can write this as $2^2$.
-   After the third fold, we have $8$ layers, or $2^3$.

Since each fold doubles the number of layers, the number of layers is equal to $2$ raised to an exponent equal to the number of folds. This even works for zero folds, because $2^0= 1$.

This is summarized in the following table.

| Number of Folds | Number of Layers |
| --- | --- |
| $0$ | $1=2^0$ |
| $1$ | $2=2^1$ |
| $2$ | $4=2^2$ |
| $3$ | $8=2^3$ |
| $4$ | $16=2^4$ |
| $5$ | $32=2^5$ |
| $6$ | $64=2^6$ |
| $7$ | $128=2^7$ |

If we denote the number of layers by $L$ and the number of folds by $f$, then we can capture this relation with the following equation:

$$
L(f) = 2^f
$$

Notice that we have written this using function notation. This is a function because each value of the independent variable, $f$, corresponds to a unique value of the dependent variable, $L$. That is, $L$ is a function.

!!! info ""

    Math in Action

    With this function, we can show that if you could fold a piece of paper in half $42$ times, the stacked layers would be over $400\,000$ km thick, reaching beyond the Moon's orbit!

### The Exponential Function

The function in the previous example had the form $f(x) = c^{x}$. This function belongs to a class of functions known as exponential functions.

!!! info ""

    The basic form of an exponential function is given by $f(x) = c^{x}$ where $c \gt 0$ and $c \neq 1$.

<!-- -->

-   Note that the base of an exponential function — that is, the constant $c$ — determines the rate of change of the exponential function.
-   As in the previous example where $c = 2$, when $c \gt 1$, the rate of change is positive. That is the value of the function is increasing as $x$ increases. For this reason, an exponential function with $c \gt 1$ describes a process known as exponential growth.

Note:

We require $c \gt 0$ so that the output of the exponential function is always a real number and, additionally, we exclude the case $c = 1$ because this gives rise to a constant function, specifically $f(x) = 1^x = 1$.

### Tracking the Spread of a Virus

Suppose the number of people infected with a particular strain of the flu virus triples each day. If there are initially $5$ people infected, how quickly does this virus spread?

At first, it seems like the virus does not spread particularly quickly.

<!-- -->

-   After one day, the number of infected people triples from $5$ to $15$.
-   After two days, it triples again to $45$.
-   After three days, there are $135$ people infected.

Relative to the population of a typical city, these numbers do not at first glance appear to be overly concerning.

However, by the time a week has elapsed, there will be over $10\ 000$ people infected. That is more than $1000$ times the number infected at onset.

This is summarized in the following table.

| Days Elapsed, $d$ | Number Infected, $N$ |
| --- | --- |
| $0$ | $5$ |
| $1$ | $15$ |
| $2$ | $45$ |
| $3$ | $135$ |
| $4$ | $405$ |
| $5$ | $1215$ |
| $6$ | $3645$ |
| $7$ | $10\,935$ |

If we plot the number infected in relation to the number of days elapsed, we see this dramatic increase in the number infected, but we also see that the rate at which the number infected is increasing is speeding up.

![Plot of the days elapsed versus the number infected. Values as in summary table.](../../../assets/cemc/exponential-and-trigonometric-functions/95ce6411-disease-spread.svg)

If this trend continues, how many would be infected after two weeks?

Working out each term in the sequence is not very efficient, and trying to extrapolate such values using the graph would not be practical. So what do we do?

Notice that this problem looks similar to the paper folding problem. That is, the number of people infected undergoes some form of exponential growth. But there are two important differences.

<!-- -->

-   First, observe that the number of people infected undergoes exponential growth and, at each step, the number infected triples (versus doubling in the paper folding problem).
-   Second, the initial number infected is equal to $5$ (versus $1$ in the paper folding problem).

### Quantifying the Spread of a Virus

So how can we describe the number of people infected after an arbitrary number of days have elapsed?

| Days Elapsed, $d$ | Number Infected, $N$ |
| --- | --- |
| $0$ | $5 = 5 \cdot 1 = 5 \cdot 3^0$ |
| $1$ | $15 = 5\cdot 3 = 5 \cdot 3 ^1$ |
| $2$ | $45 = 5\cdot 9 = 5 \cdot 3^2$ |
| $3$ | $135 = 5\cdot 27 = 5 \cdot 3^3$ |
| $4$ | $405 = 5\cdot 81 = 5 \cdot 3^4$ |
| $5$ | $1215 = 5\cdot 243 = 5 \cdot 3^5$ |
| $6$ | $3645 = 5\cdot 729 = 5 \cdot 3^6$ |
| $7$ | $10\,935 = 5\cdot 2187 = 5 \cdot 3^7$ |

With a bit of careful observation, we see that the number infected, $N$, after $d$ days is equal to the initial number infected multiplied by $d$ factors of $3$. We can capture this statement with the following function:

$$
N(d) = 5\cdot 3^d
$$

As expected, we have exponential growth, in this case, with $c = 3$. However, we needed to multiply the basic exponential form, $3^x$, by the initial number of people infected, $5$.

Here is a summary of this result for future reference.

!!! info ""

    Exponential growth of a quantity with an initial size $a$ is described by a function of the form $f(x) = a\cdot c^x$ with $c \gt 1$.

Returning to our question of how many people would be infected after two weeks, we can now quickly determine the number infected after two weeks by substituting $d=14$ into $N(d)$.

Substituting $d=14$ into $N(d)$, we find

$$
N(14) = 5\cdot 3^{14} = 23\,914\,845
$$

Therefore, after two weeks the number of people infected is approaching the population of Canada. This is indeed very fast growth.

Let's look at another example of exponential growth involving population.

### Example 1

!!! info ""

    The population of rabbits in a given region quadruples every year. If the initial population in that region is $30$, how many rabbits will there be after $8$ years?

??? success "Solution"

    Let's look at two methods for solving this problem.

    **Method 1: Compute the population for each year**

    Let the number of years passed be denoted by $t$ (for time) and the resulting population of rabbits by $P$.

    Since the population quadruples each year, we know that the population after one year will be $4$ times the initial population. The population after one year is given by

    $$
    \begin{align*} P(1) &= 4 \cdot P(0) \\&= 4 \cdot 30 \\&= 120 \end{align*}
    $$

    Multiplying by $4$ again, we find the population after two years. After two years, we have

    $$
    \begin{align*} P(2) &= 4 \cdot P(1)\\&= 4\cdot 120\\& = 480 \end{align*}
    $$

    Repeating this process six more times, we can generate the values in the table:

    | Year, $t$ | Population, $P$ |
    | --- | --- |
    | $0$ | $30$ |
    | $1$ | $120$ |
    | $2$ | $480$ |
    | $3$ | $1920$ |
    | $4$ | $7680$ |
    | $5$ | $30~720$ |
    | $6$ | $122~880$ |
    | $7$ | $491~520$ |
    | $8$ | $1~966~080$ |

    So, repeating this process six more times, we find $P(8) = 1\,966\,080$.

    Therefore, after $8$ years, the population of rabbits would be $1\,966\,080$.

    Keeping in mind that we started with only $30$ rabbits, that is some very fast growth.

    **Method 2: Find an equation for the population as a function of time, $P(t)$**

    We expect an equation for $P(t)$ to take the form $P(t) = a \cdot c^t$ where $a$ represents the initial population of $30$ and $c^t$ provides $t$ factors of $c$ to quantify the exponential growth. Since the population quadruples each year, these factors are equal to $4$.

    $$
    a = 30, \quad c = 4 \quad \implies \quad P(t) = 30 \cdot 4^t
    $$

    Using this equation, we can directly compute $P(8)$.

    $$
    P(8) = 30 \cdot 4^{8} = 1\,966\,080
    $$

    Again, we find that the population of rabbits after $8$ years will be $1\,996\,080$.\
    Observe that this method requires fewer computations than the first method and yields an expression for the function $P(t)$.

### Check Your Understanding 1

#### Question

The number of bacteria in a petri dish scales by a factor of $4$ every hour. Initially, there are $2000$ bacteria.

<!-- -->

a.  Determine an equation for the number of bacteria, $N$, as a function of the number of hours elapsed, $t$.
b.  Calculate the number of bacteria present after $5$ hours have elapsed.

??? success "Answer"

    <!-- -->

    a.  $N(t)=2000 \cdot 4^{t}$
    b.  $N(5)=2~048~000$

    **Feedback**

    <!-- -->

    a.  The equation for $N(t)$ will take the form $a \cdot c^{t}$ where $a$ is the initial number of bacteria and $c$ is the factor by which the population scales every hour.

        $$
        \begin{align*} a=2000,\quad & c=4 \quad \Longrightarrow \quad N(t)=2000 \cdot 4^{t} \end{align*}
        $$

        Therefore, $N(t)=2000 \cdot 4^{t}$.

    b.  We can use our equation from part a) to determine the number of bacteria present after $5$ hours have elapsed.

        $$
        \begin{align*} N(5)=2000 \cdot 4^{5}=2\ 048\ 000 \end{align*}
        $$

        Therefore, after $5$ hours, there will be $2\ 048\ 000$ bacteria in the petri dish.

## Exponential Decay

### The Height of a Bouncing Ball

Suppose you drop a bouncy ball from a height of $1$ metre. After one bounce, the ball bounces back up to only half of the height that you dropped it from. After the second bounce, the peak height is halved again. This process repeats with the peak height halving after each bounce.

The following table shows the number of bounces, $n$, and the resulting peak height of the ball, $h$, after each of the first four bounces.

| Number of bounces, $n$ | Peak height, $h$ (metres) |
| --- | --- |
| $0$ | $1$ |
| $1$ | $\dfrac{1}{2}$ |
| $2$ | $\dfrac{1}{4}$ |
| $3$ | $\dfrac{1}{8}$ |
| $4$ | $\dfrac{1}{16}$ |

If we plot these values, we see that the peak height is decreasing, but the rate at which it is decreasing is slowing down.

![Plot of the number of bounces versus the peak height. Values as in the given table.](../../../assets/cemc/exponential-and-trigonometric-functions/1cc57697-bouncing-ball.svg)

This is the opposite of what we saw with exponential growth, but it turns out the two phenomena are closely related.

To see why, let's find an equation to describe the peak height as a function of the number of bounces.

With each bounce, the peak height is halved. This means that each bounce changes the peak height by a factor of $\dfrac{1}{2}$. Therefore, the peak height is just $\dfrac{1}{2}$ raised to an exponent equal to the number of bounces.

| Number of bounces, $n$ | Peak height, $h$ (metres) |
| --- | --- |
| $0$ | $1 = \left( \dfrac{1}{2} \right)^0$ |
| $1$ | $\dfrac{1}{2} = \left( \dfrac{1}{2} \right)^1$ |
| $2$ | $\dfrac{1}{4} = \left( \dfrac{1}{2} \right)^2$ |
| $3$ | $\dfrac{1}{8} = \left( \dfrac{1}{2} \right)^3$ |
| $4$ | $\dfrac{1}{16} = \left( \dfrac{1}{2} \right)^4$ |

We can describe the peak height in terms of the number of bounces using the equation

$$
h(n) = \left(\frac{1}{2}\right)^n
$$

### Exponential Decay

!!! info ""

    Recall

    The basic form of an exponential function is given by $f(x) = c^{x}$ where $c \gt 0$ and $c \neq 1$.

<!-- -->

-   The function in the previous example describing the peak height of a bouncing ball is an exponential function with $c = \dfrac{1}{2}$. The key difference between this function and those earlier in the lesson is that in this example, $c \lt 1$.
-   When $0 \lt c \lt 1$, this function is always decreasing and as such, describes a process known as exponential decay.

In this example, the initial height was $1$, and so we were able to use the basic form of an exponential function directly. But we can extend what we found while studying exponential growth to conclude the following:

!!! info ""

    Exponential decay of a quantity with an initial size $a$ is described by a function of the form $f(x) = a\cdot c^x$ with $0 \lt c \lt 1$.

### Check Your Understanding 2

#### Question

Suppose you are given a standard six-sided die. The sides are numbered one through six, and each side has an equal probability of being rolled.

<!-- -->

a.  What is the probability, $P_{1}$, of rolling a one on a single roll?
b.  What is the probability, $P_{2}$, of rolling two ones in a row? (Note, for independent repeated trials, the probability of a set of events occurring is equal to the product of the probability of each individual event occuring.)
c.  Determine an equation for the probability, $P(n)$, of rolling $n$ ones in a row.

??? success "Answer"

    <!-- -->

    a.  $P_{1} = \dfrac{1}{6}$
    b.  $P_{2} = \dfrac{1}{36}$
    c.  $P_{n} = \left(\dfrac{1}{6}\right)^n$

    **Feedback**

    <!-- -->

    a.  The probability of rolling a one on a single roll is $\dfrac{1}{6}$.
    b.  The outcome of a given roll is independent of the outcome of any other roll. Therefore, the probability of rolling two ones in a row is equal to $\dfrac{1}{6} \cdot \dfrac{1}{6}=\dfrac{1}{36}$.
    c.  Each roll will come up as a one with probability $\dfrac{1}{6}$. As such, rolling $n$ ones in a row will occur with probability $\left(\dfrac{1}{6}\right)^{n}$ . Therefore, the exponential function $P(n)=\left(\dfrac{1}{6}\right)^{n}$ describes the probability of rolling $n$ consecutive ones.

### Check Your Understanding 3

#### Question

Suppose you are given a standard six-sided die. The sides are numbered one through six, and each side has an equal probability of being rolled.

<!-- -->

a.  Determine an equation for the probability, $P_{ \leq 5}(n)$, of rolling the die $n$ times and always rolling a number less than or equal to $5$.
b.  What is the probability of rolling a $5$ or less $3$ times in a row?

??? success "Answer"

    <!-- -->

    a.  $P_{ \leq 5}(n)=\left(\dfrac{5}{6}\right)^n$
    b.  $P_{ \leq 5}(3)=\dfrac{125}{216}$

    **Feedback**

    <!-- -->

    a.  The probability of rolling a number less than or equal to $5$ on a single roll is $\dfrac{5}{6}$.\
        The probablity that any additional roll will come up as $5$ or less is also $\dfrac{5}{6}$. Therefore, the desired probability is described by the exponential function $P_{ \leq 5}(n)=\left(\dfrac{5}{6}\right)^{n}$.
    b.  Using our result from part a), we find $P_{ \leq 5}(3)=\dfrac{125}{216}$.

### Example 2

!!! info ""

    The half-life of a particular radioactive isotope is one minute. This means that after one minute (i.e., one half-life), only half of an initial mass of the radioactive isotope would remain. If there is initially $800$ grams of the isotope present in a sample, how much will remain after eight minutes?

??? success "Solution"

    Let $m(t)$ be the mass of isotope present after $t$ minutes have elapsed.

    Since the mass of the isotope present halves each minute, we expect $m(t)$ to undergo exponential decay involving a function of the form $c^t$ where $0 \lt c \lt 1$. However, we must also take into account the fact that the initial mass of the radioactive isotope in our sample is not equal to one. We can do this by using a function of the form

    $$
    m(t) = a \cdot c^t
    $$

    In this function, we should let $a = 800$ so that our function gives the correct value for the initial mass (i.e., $m(0) = 800$), and we should let $c = \dfrac{1}{2}$ because the mass halves (i.e., is multiplied by a factor of one-half) for each step in $t$ (i.e., each minute). Therefore, we have the following expression for $m(t)$:

    $$
    m(t) = 800 \cdot \left( \frac{1}{2} \right)^t
    $$

    Substituting $t=8$ into this expression, we can determine the mass remaining after eight minutes.

    $$
    m(8) = 800 \cdot \left( \frac{1}{2} \right)^{8} = \frac{800}{256} = 3.125
    $$

    Therefore, there will be only $3.125$ grams of radioactive isotope remaining after eight minutes.

    !!! info ""

        Math in Action

        This example involved a process known as radioactive decay which occurs frequently in science. For example, radioactive decay is the underlying phenomenon for

        <!-- -->

        -   the production of nuclear energy,
        -   medical imaging,
        -   carbon dating of organic materials, and
        -   predicting the distribution of elements in our universe.

### Check Your Understanding 4

#### Question

A doctor administers a drug containing $60$ milligrams of a radioactive isotope with a half-life of one hour to a patient.

<!-- -->

a.  Determine an equation for the mass, $m(t)$, in milligrams of radioactive isotope remaining after $t$ hours.
b.  A scan is performed after $5$ hours. At the time of the scan, how much of the radioactive isotope is remaining? Answer to two decimal places of precision.

??? success "Answer"

    <!-- -->

    a.  $m(t)=60 \cdot\left(\dfrac{1}{2}\right)^{t}$
    b.  $m(5)=1.88$ mg

    **Feedback**

    <!-- -->

    a.  The mass of the radioactive isotope undergoes exponential decay and thus obeys an equation of the form

        $$
        \begin{align*} m(t)=a \cdot c^{t} \end{align*}
        $$

        The constant $a$ represents the initial mass of $60$ mg and $c$ is the factor of $\dfrac{1}{2}$ by which the mass changes each time step. Therefore, we have

        $$
        \begin{align*} m(t)=60 \cdot\left(\frac{1}{2}\right)^{t} \end{align*}
        $$

    b.  Substituting $t=5$ into $m(t)$ we find

        $$
        \begin{align*} m(5)=60 \cdot\left(\frac{1}{2}\right)^{5}=1.875 \end{align*}
        $$

        Therefore, after $5$ hours, there will be approximately $1.88$ mg of the radioactive isotope remaining.

### Try This Revisited

!!! info ""

    Beginning with a shaded square, the following algorithm gives rise to what is known as a Sierpinski carpet:

    <!-- -->

    1.  Subdivide the square into $9$ congruent smaller squares.
    2.  Remove the centre square.
    3.  Repeat steps 1 and 2 for each remaining square.

    This gives rise to the following pattern.

    ![Start with a shaded square. Follow steps 1 to 3 for one iteration. Repeat steps 1 to 3 for a second iteration. Continue repeating these steps for more iterations.](../../../assets/cemc/exponential-and-trigonometric-functions/22264ce4-try-this.svg)

    <!-- -->

    a.  What fraction of the initial square is shaded after one iteration of this algorithm? What about after two iterations?
    b.  Determine an expression for the fraction of the initial square that is shaded after $n$ iterations of this algorithm.

#### Solution — Part A

Let $A(n)$ denote the fraction of the initial area shaded after the $n$-th iteration of the algorithm. Note that, $A(0) = 1$ because the full area is shaded for zero iterations of the algorithm.

In the first iteration, we divide the square into $9$ congruent subsquares and remove one of them. In terms of area, this is equivalent to saying we divide the shaded area into $9$ equal parts and remove one.

This leaves us with $\dfrac{8}{9}$ of the initial shaded area after one iteration which we can write as $A(1) = \dfrac{8}{9}$.

![](../../../assets/cemc/exponential-and-trigonometric-functions/9e72e454-try-this-revisited-1.svg)

The remaining shaded area can be thought of as the $8$ shaded subsquares that we did *not* remove in the first iteration. Each of these subsquares contains $\dfrac{1}{9}$ of the initial area.

For the second iteration, we then subdivide each of the remaining subsquares into $9$ equal parts and remove one of those parts.

![](../../../assets/cemc/exponential-and-trigonometric-functions/aa807a18-try-this-revisited-2.svg)

This has the net effect of scaling the shaded area remaining after the first iteration by another factor of $\dfrac{8}{9}$. Thus, after two iterations of the algorithm, we have $A(2) = \dfrac{8}{9} \cdot A(1) = \left(\dfrac{8}{9}\right)^2$.

<small>Source: Sierpinski Carpet - alejomiranda/iStock/Getty Images</small>

#### Solution — Part B

This pattern continues with each iteration scaling the remaining shaded area by a factor of $\dfrac{8}{9}$.

Therefore, the fraction of the initial square that is shaded after $n$ iterations is given by the exponential function

$$
A(n) = \left( \frac{8}{9} \right)^n
$$

!!! info ""

    Did You Know?

    The Sierpinski carpet is an example of a fractal. Roughly speaking, a fractal is a geometrical object whose appearance repeats recursively as you inspect it at smaller and smaller scales. A few examples of places that fractals occur in nature include the following:

    **The root system of a plant**

    [:material-image-outline: Figure: Tree roots. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-01/ET1-01-P3/roots.jpg){ .figure-link }

    <small>Source: Roots - brainmaster/E+/Getty Images</small>

    **Our cardiovascular and nervous systems**

    [:material-image-outline: Figure: A representation of the circulatory systems that run through the human body. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-01/ET1-01-P3/circulatory.jpg){ .figure-link }

    <small>Source: Circulatory System - comotion\_design/E+/Getty Images</small>

    **The shape of a hurricane**

    [:material-image-outline: Figure: A top view of a hurricane. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-01/ET1-01-P3/hurricane.jpg){ .figure-link }

    <small>Source: Hurricane - Elen11/iStock/Getty Images</small>

    **The structure of a galaxy**

    [:material-image-outline: Figure: A spiralling galaxy. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-01/ET1-01-P3/galaxy.jpg){ .figure-link }

    <small>Source: Galaxy - alex-mit/iStock/Getty Images</small>

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   The basic form of an exponential function is given by $f(x) = c^x$ where $c \gt 0$ and $c \neq 1$.

    -   The base $c$ determines the rate of change of an exponential function.

        <!-- -->

        -   When $c \gt 1$, the exponential function is an increasing function and describes exponential growth.
        -   When $0 \lt c \lt 1$, the exponential function is a decreasing function and describes exponential decay.

    -   Exponential growth or decay of a quantity with an initial size $a$ is described by an exponential function of the form $f(x) = a \cdot c^x$.

### Take It With You

The population of a colony of fruit flies doubles every day. For an initial population of $800$ fruit flies, what will the population be after $30$ hours?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Exponential Growth.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Exponential Decay.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Exponential Decay.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Exponential Decay.

## Exercises

1.  The number of bacteria in a petri dish doubles every $6$ hours. If there are initially $1000$ bacteria, how many bacteria will there be after one day?

2.  The number of mosquitoes in an area triples every week.

    <!-- -->

    a.  If there are $50$ mosquitoes today, then how many mosquitoes will there by in three weeks?
    b.  In what week will the number of mosquitoes exceeds one million?

3.  A coin has equal probability of landing heads or tails.

    <!-- -->

    a.  Give a function which describes the probability of flipping $n$ heads in a row.
    b.  What is the probability of flipping $10$ heads in a row?

4.  A function takes the form $f(x) = a \cdot c^x$ with $c \gt 0$ and $c \neq 1$.

    <!-- -->

    a.  If $a \gt 0$, then for which values of $c$ will the function $f$ be increasing? For which values of $c$ will it be decreasing?
    b.  If $a \lt 0$, then for which values of $c$ will the function $f$ be increasing? For which values of $c$ will it be decreasing?

5.  Consider the following functions where $a$ and $b$ are positive constants.

    $$
    f(x) = a \cdot b^x \quad \text{and} \quad g(x) = (a \cdot b)^x
    $$

    <!-- -->

    a.  Explain the difference in how these two functions are evaluated.

    b.  Complete the following table of values with $a = 2$ and $b = 3$.

        | $x$ | $f(x)$ | $g(x)$ |
        | --- | --- | --- |
        | $0$ |   |   |
        | $1$ |   |   |
        | $2$ |   |   |
        | $3$ |   |   |
        | $4$ |   |   |
        | $5$ |   |   |

6.  You decide to start a food donation drive at school. On Monday, you bring one item and tell $n$ of your friends about your idea. Each of these friends brings an item on Tuesday and convinces $n$ of their friends to continue the process. Assume that there is no overlap in friends — that is, no one is told about the idea more than once. The plot shown displays the number of contributions in relation to the day of the week.

    ![On Monday there was 1 donation, on Tuesday there were 2 donations, on Wednesday there were 4 donations, on Thursday there were 8 donations, and on Friday there were 16 donations.](../../../assets/cemc/exponential-and-trigonometric-functions/9d9ac8ba-Q6.svg)

    <!-- -->

    a.  Determine the value of $n$, the number of new friends each person told.
    b.  Assuming no contributions are made over the weekend, how many new contibutions will there be the following next Monday if the trend continues?
    c.  Suppose $n$ was increased by one. How many contributions would there be on the following Monday?

7.  In our definition of the basic exponential function, $f(x) = c^x$, we imposed the restriction $c \gt 0$. If we allow $c \lt 0$, then there will be values of $x$ for which the values of $f(x)$ will not be a real value. For $c =-1$, determine such a value of $x$.

<small>The following important fact is required for questions 8 and 9.</small>

!!! info ""

    The sum of the first $n$ terms in a geometric sequence is given by

    $$
    S_n = \frac{a\left(r^n-1\right)}{r-1}
    $$

    where $a$ is the first term in the sequence and $r \neq 1$ is the ratio between pairs of consecutive terms.

<!-- -->

8.  A ball is dropped from a height of $2$ m and left to bounce up and down. After each bounce, the ball rebounds to half its previous height.

    <!-- -->

    a.  How high will the ball rebound after the tenth bounce? Give your answer to three decimal places.
    b.  What total distance will the ball travel between when it hits the ground for its first bounce and when it hits the ground for its eleventh bounce? Give your answer to three decimal places.

9.  Heath is recovering from a broken leg. For the $31$ days in July, he hires his teenage granddaughter, Reina, to cook his dinners. He offers to pay her $\$20$ per day for this service. Reina is excited to help out her grandfather but proposes a different payment plan. She suggests that he pay her $\$0.01$ on the first day and then double the payment each day thereafter.

    <!-- -->

    a.  How much would Heath pay for the entire month under his payment plan?
    b.  How much would Heath pay for the entire month under Reina's payment plan?

??? success "Answers"

    1.  $16~000$

    2.  <!-- -->

        a.  $1350$
        b.  Week $10$

    3.  <!-- -->

        a.  $P(n) = \left( \dfrac{1}{2}\right)^n$
        b.  $P(10) = \dfrac{1}{1024}$

    4.  <!-- -->

        a.  Increasing for $c \gt 1$, decreasing for $0 \lt c \lt 1$.
        b.  Increasing for $0 \lt c \lt 1$, decreasing for $c \gt 1$.

    5.  <!-- -->

        a.  For $f(x)$, $b$ is raised to the power of $x$ and the result is multiplied by $a$. For $g(x)$, $a$ and $b$ are first multiplied together and the result is raised to the power $x$.

        b.  &nbsp;

            | $x$ | $f(x)$ | $g(x)$ |
            | --- | --- | --- |
            | $0$ | $2$ | $1$ |
            | $1$ | $6$ | $6$ |
            | $2$ | $18$ | $36$ |
            | $3$ | $54$ | $216$ |
            | $4$ | $162$ | $1296$ |
            | $5$ | $486$ | $7776$ |

    6.  <!-- -->

        a.  $n=2$
        b.  $32$
        c.  $729$

    7.  Answers may vary. One possibility is to investigate $f\left(\dfrac{1}{2}\right)$ with $c = -1$. This gives $f\left(\dfrac{1}{2}\right) = \left(-1\right)^{\frac{1}{2}} = \sqrt{-1}$ which is not defined over the real numbers.

    8.  <!-- -->

        a.  $0.002$ metres
        b.  $3.996$ metres

    9.  <!-- -->

        a.  $\$ 620$
        b.  $\$ 21~474~836.47$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The number, $N$, of mosquitoes $w$ weeks from today can be described by the following exponential function.

            $$
            N(w) = 50\cdot (3)^w
            $$

            Note, the coefficient of $50$ corresponds to the initial population while the base is equal to $3$ since we are told that the number of mosquitoes triples each week.

            The number of mosquitoes after three weeks can be found by computing $N(3)$.

            $$
            N(3) = 50 \cdot (3)^3 = 1350
            $$

            Therefore, there will be $1350$ mosquitoes three weeks from today.

        b.  Using the function $N(w)$, we find $N(9) = 984~150$ and $N(10) = 2~952~450$. Therefore, the number of mosquitoes will pass one million in the tenth week.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  The basic form of an exponential function is given by $g(x) = c^x$, where $c \gt 0$ and $c \neq 1$. This function is increasing for $c \gt 1$ and decreasing for $0 \lt c \lt 1$. If an increasing function is multiplied by a positive constant, it remains an increasing function because this is equivalent to applying a vertical stretch. Similarly, a decreasing function multiplied by a positive constant remains a decreasing function. Therefore, $f(x) = a \cdot c^x$ is increasing for $c \gt 1$, and decreasing for $0 \lt c \lt 1$.
        b.  If an increasing function is multiplied by a negative constant, it becomes a decreasing function and vice versa since this is equivalent to applying a vertical stretch and reflecting in the $x$-axis. Therefore, $f(x) = a \cdot c^x$ is increasing for $0 \lt c \lt 1$, and decreasing for $c \gt 1$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  From the plot, we observe that the number of contributions doubles each day. This means that each person must tell $2$ new people.
        b.  If the trend continues and no contributions are made over the weekend, then the number of contributions would double from $16$ on Friday to $32$ on the Monday of the following week.
        c.  The number of contributions, $N$, on a given day is given by the exponential function $N(d) = n^{d-1}$ where $n$ is the number of new people told each day and $d$ is the number of school days that have elapsed with $d=1$ corresponding to the first Monday. If we increase $n$ by one, then we would have $n = 3$. Also, the following Monday would correspond to $d = 6$. Therefore, the number of contributions in this case would be $N(6) = 3^6 = 729$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  Let $h$ denote the peak height, $h$, attained by the ball after the $n$-th bounce. Since the peak height is initially equal to $2$ metres and halves with each bounce, $h(n)$ can be described by the following exponentially decaying function.

            $$
            h(n) = 2 \cdot \left(\frac{1}{2}\right)^n
            $$

            After the tenth bounce, the rebound height is given by $h(10)$.

            $$
            h(10) = 2 \cdot \left(\frac{1}{2}\right)^{10} = \frac{1}{512} \simeq 0.0020
            $$

            Therefore, the ball rebounds to roughly $0.002$ metres (or $2$ millimetres) after the tenth bounce.

        b.  Let $d_i$ denote the distance travelled by the ball between the $i$<sup>th</sup> and $(i+1)$<sup>th</sup> bounces. This distance will be equal to twice the peak height after the $i$<sup>th</sup> bounce because the ball will travel up to this peak height and then an equal distance back to the ground before making the $(i+1)$<sup>th</sup>bounce.

            $$
            d_i = 2\cdot h(i) = 4 \cdot \left(\frac{1}{2}\right)^i
            $$

            Note, we have used our equation for $h(n)$ from part a).

            Observe that the $d_i$ values form a geometric sequence with the first term equal to $2$ and a common ratio between consecutive pairs of terms equal to $\dfrac{1}{2}$.

            $$
            \{d_i\} = \left\{2, ~1, ~\frac{1}{2},~\frac{1}{4}, \dots \right\}
            $$

            Between the first and eleventh bounces, the ball makes ten trips up and down. In order to compute the total distance travelled in these ten trips, we use the formula for the sum of a geometric sequence with $10$ terms, first term equal to $2$, and common ratio of $\dfrac{1}{2}$.

            $$
            \begin{align*} d_{\text{total}} &= \frac{a\left(r^n - 1\right)}{r-1} \\ &= \frac{2\left(\left(\frac{1}{2}\right)^{10} - 1\right)}{\frac{1}{2}-1} \\ &= \frac{2\left(-\frac{1023}{1024}\right)}{-\frac{1}{2}} \\ &= \frac{1023}{256} \\ &\simeq 3.996 \end{align*}
            $$

            Therefore, the total distance travelled by the ball between the first and eleventh bounces is roughly $3.996$ metres. (If the ball were left to bounce infinitely many times, it can be shown that the total distance travelled after the first bounce would be *exactly* equal to $4$ metres!)

    9.  There is no solution provided for this question.
