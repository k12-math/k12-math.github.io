---
title: "Lesson 3: Identifying Exponential Functions"
source: "https://courseware.cemc.uwaterloo.ca/47/164/assignments/1257"
course: "Exponential and Trigonometric Functions"
---

# Lesson 3: Identifying Exponential Functions

## Let's Start Thinking

In mathematics and other fields, we are often interested in finding a function to accurately describe a set of data. In other words, to find a function whose inputs and corresponding outputs match those of the given data set.

When we know what type of function we should be looking for, for example, exponential because the data set is known to be the result of an exponential process, then finding an appropriate function to describe the data amounts to solving a system of equations.

[:material-image-outline: Figure: A growing crowd of people. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-03/ET1-03-P1/population.png){ .figure-link }

<small>Source: Population Growth - Nosyrevy/iStock/Getty Images</small>

[:material-image-outline: Figure: Monarch butterflies. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9006/ET1/ET1-03/ET1-03-P1/monarch.jpg){ .figure-link }

<small>Source: Monarch Butterflies - GomezDavid/E+/Getty Images</small>

However, if we don't know what type of function would be appropriate, then we need to do some additional work to determine the function type.

In this lesson, we look at how to accurately describe a set of data using an exponential function and, furthermore, how to justify that a set of data is, in fact, representative of an exponential process.

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine the equation of an exponential function given

        <!-- -->

        -   a table of values, or
        -   a graph.

    -   Use finite differences to determine if a data set is representative of an exponential process.

### Try This

A doctor administers a dose of a drug containing a radioactive isotope to a patient. The doctor knows the following information:

<!-- -->

-   At the $2$ hour mark, $50$ milligrams of the isotope remains in the patient's system.
-   At the $3$ hour mark, $25$ milligrams of the isotope remains in the patient's system.

Find an exponential function describing the quantity of drug in the patient's system as a function of time after the dose was administered.

## Finding an Equation to Describe an Exponential Process

### Describing a Data Set with an Exponential Function

Suppose we have a set of data representing a quantity that undergoes exponential growth or decay. This means that we should be able to describe the data by an exponential function of the form

$$
f(x) = a \cdot c^x
$$

where $a \gt 0$, $c \gt 0$, and $c\neq 1$.

How would we use the data set to determine the values of $a$ and $c$?

**The multiplicative constant $a$**

The constant $a$ is called the initial value of the exponential function, because this is the value that the function takes when the independent variable is equal to $0$. That is,

$$
f(0) = a
$$

If our data set includes the value of the function when the independent variable is equal to zero, then we already have the value of $a$. If our data set does not include this point, then we must solve for it.

In this case, it is often simpler to first find the base.

**The base $c$**

The base, $c$, determines the rate at which an exponential function changes. As such, we must compare the value of the function for two different inputs to determine the base.

Let's revisit our Try This problem to see an example of how to determine these two constants in practice.

### Try This Revisited

!!! info ""

    A doctor administers a dose of a drug containing a radioactive isotope to a patient. The doctor knows the following information:

    <!-- -->

    -   At the $2$ hour mark, $50$ milligrams of the isotope remains in the patient's system.
    -   At the $3$ hour mark, $25$ milligrams of the isotope remains in the patient's system.

    Find an exponential function describing the quantity of isotope in the patient's system as a function of time after the dose was administered.

??? success "Solution"

    Let $m(t)$ denote the mass (measured in milligrams) of radioactive isotope remaining in the patient's system $t$ hours after the dose was administered.

    Given that the amount of drug is decreasing with time, we expect that $m(t)$ will be an exponential function of the form

    $$
    m(t) = a \cdot c^t
    $$

    where $0 \lt c \lt 1$ so that this function describes exponential decay.

    Since we do not know the value of the function when $t = 0$, let's first solve for the base.

    **Step 1: Solve for the base**

    In the question, we are given that $m(2) = 50$ and $m(3) = 25$. For a function of the form $m(t) = a \cdot c^t$, this gives the following system of equations.

    $$
    a \cdot c^2 = 50
    $$

    $$
    a \cdot c^3 = 25
    $$

    Observe that both equations have one factor of the constant $a$. Therefore, if we take a ratio of these two equations, we will get an expression in which the $a$'s cancel out, which we can in turn solve for $c$.

    Let's do this by taking the second equation and dividing it by the first equation. After simplifying, this gives

    $$
    \frac{a \cdot c^3}{a \cdot c^2} = \frac{25}{50} \quad \implies \quad \frac{c^3}{c^2} = \frac{1}{2}
    $$

    Recalling the quotient rule for exponents, we can further simplify this statement. In particular, using the fact that $\dfrac{c^3}{c^2} = c$, we have

    $$
    c = \frac{1}{2}
    $$

    Therefore, the base of our exponential function is equal to $\dfrac{1}{2}$.

    This makes sense since the quantity of isotope halves exactly from $50$ mg to $25$ mg in the one-hour interval between our two data points.

    Next, we must determine the constant $a$. Remember, we refer to this constant as the initial value because it is the value that our function would take at time $t = 0$. That is, when the dose is initially administered.

    **Step 2: Solve for the initial value**

    Now that we have the base, we know that $m(t)$ will be an exponentially decaying function of the form

    $$
    m(t) = a \cdot \left( \frac{1}{2} \right)^t
    $$

    Substituting $t=2$ into our expression for $m(t)$ and recalling that $m(2) =50$, we have

    $$
    a \cdot \left( \frac{1}{2} \right)^2 = 50 \quad \implies \quad \frac{a}{4} = 50
    $$

    Multiplying both sides by $4$ yields the value $a$.

    $$
    \begin{align*}a &= 4 \cdot 50 \\&= 200\end{align*}
    $$

    Therefore, $200$ mg of the isotope was administered to the patient initially.

    Now that we know the initial value and base of our exponential function, the function is fully determined. In particular, the mass of radioactive isotope in the patient's system as a function of time is given by

    $$
    m(t) = 200\cdot \left( \dfrac{1}{2} \right)^t
    $$

    where $t \geq 0$.

    Note that this is only applicable for $t \geq 0$ because the drug was not administered until $t = 0$.

### Check Your Understanding 1

#### Question — Version 1

An exponential function of the form $f(x)=a \cdot c^{x}$ with $a\gt 0$, $c \gt 0$, and $c \neq 1$ satisfies the following two conditions:

<!-- -->

-   $f(4)=6400$
-   $f(5)=25\ 600$

Determine an equation for $f(x)$.

#### Answer — Version 1

$f(x)=25 \cdot 4^{x}$

#### Feedback — Version 1

The given conditions yield the following system of equations:

$$
a \cdot c^{4}=6400
$$

$$
a \cdot c^{5}=25\ 600
$$

Dividing the second equation by the first equation and using the quotient rule for exponents gives

$$
\frac{a \cdot c^{5}}{a \cdot c^{4}}=\frac{25~600}{6400} \quad \Longrightarrow \quad c=4
$$

Now that we have the base, we can use either condition to determine the initial value $a$.

$$
a \cdot 4^{4}=6400 \quad \Longrightarrow \quad 256 \cdot a=6400
$$

Dividing both sides by $256$, we find

$$
a=\frac{6400}{256}=25
$$

Therefore, the desired exponential function is given by $f(x)=25 \cdot 4^{x}$.

#### Question — Version 2

An exponential function of the form $f(x)=a \cdot c^{x}$ with $a\gt 0$, $c \gt 0$, and $c \neq 1$ satisfies the following two conditions:

<!-- -->

-   $f(2)=160$
-   $f(4)=2560$

Determine an equation for $f(x)$.

#### Answer — Version 2

$f(x)=10 \cdot 4^{x}$

#### Feedback — Version 2

The given conditions yield the following system of equations:

$$
a \cdot c^{2}=160
$$

$$
a \cdot c^{4}=2560
$$

Dividing the second equation by the first equation and using the quotient rule for exponents gives

$$
\frac{a \cdot c^{4}}{a \cdot c^{2}}=\frac{2560}{160} \quad \Longrightarrow \quad c^2=16
$$

From here, we can show that $c=4$ (since $c \gt 0$).

Now that we have the base, we can use either condition to determine the initial value $a$.

$$
a \cdot 4^{2}=160 \quad \Longrightarrow \quad 16 \cdot a=160
$$

Dividing both sides by $16$, we find

$$
a=\frac{160}{16}=10
$$

Therefore, the desired exponential function is given by $f(x)=10 \cdot 4^{x}$.

### Finding the Equation of an Exponential Function from its Graph

The same methods used above can be applied when the data set is in the form of a graph by reading the coordinates of two points off of the graph.

Any two points can be used, but if it is possible to read off the $y$-intercept, then we should choose this as one of our two points. This is because the $y$-intercept of the graph of a function $y = f(x)$ corresponds to the value of the function when the independent variable, $x$, is equal to $0$ — that is, the initial value. For an exponential function of the form $f(x) = a \cdot c^x$, the initial value is just the constant $a$.

!!! info ""

    For an exponential function of the form $f(x) = a \cdot c^x$, the constant $a$ is given by the $y$-intercept of the graph $y = f(x)$.

### Example 1

!!! info ""

    The spread of a rumour can be described using an exponential function because as more people learn about a rumour, more people are able to spread the rumour. The following graph depicts the number of people, $N$, aware of a rumour as a function of time, $t$, measured in days.

    ![See adjacent alternative format for graph description](../../../assets/cemc/exponential-and-trigonometric-functions/e480318e-ex1-rumour.svg)

    The $y$-axis is represented by the number of people, $N(t)$, and the $x$-axis is represented by time, $t$. The function contains the following points:

    <!-- -->

    -   $(0,10)$
    -   $(1, 30)$
    -   $(2,90)$
    -   $(3,270)$

    Determine an equation for an exponential function $N(t)$ fitting the points on the graph.

??? success "Solution"

    We expect the function $N(t)$ to take the form

    $$
    N(t) = a \cdot c^t
    $$

    Our goal is to find values for the constants $a$ and $c$ so that the graph of $N(t)$ matches up with the graph provided to us in the question.

    **Step 1: Use $N$-intercept to fix initial value**

    In principle, we can select any two points from the graph and form a system of equations that will fix $a$ and $c$. However, since we can read off the value of the $N$-intercept from the graph and we know that this will be equal to the constant $a$, then without doing any calculations we have

    $$
    a = N(0) = 10
    $$

    **Step 2: Determine the base**

    We now know that our exponential function must take the form

    $$
    N(t) = 10 \cdot c^t
    $$

    It remains now to determine the base $c$. To do so, we will need to read one more point off of the given graph. This can be any point except $(0,10)$ since we have effectively already used this point to determine the initial value of the function. Let's use the point $(1, 30)$. This corresponds to the following condition on our function.

    $$
    f(1) = 30
    $$

    This gives us the following equation.

    $$
    10 \cdot c^1 = 30
    $$

    Dividing both sides by $10$ gives

    $$
    c = 3
    $$

    Therefore, the desired exponential function is given by $N(t) = 10 \cdot 3^t$.

    **Step 3: Check remaining points for consistency**

    We can readily read the points $(2,90)$ and $(3,270)$ off of the graph but have not used them in our calculation. It is good practice to check that our expression for $N(t)$ would yield these points if graphed.

    At $t = 2$, our function gives

    $$
    \begin{align*} N(2) &= 10 \cdot 3^2 \\& = 10 \cdot 9 \\ &= 90 \end{align*}
    $$

    and at $t=3$, our function gives

    $$
    \begin{align*}N(3) &= 10 \cdot 3^3 \\ &= 10 \cdot 27 \\ &= 270 \end{align*}
    $$

    Therefore, in both cases, our function gives the expected results.

### Check Your Understanding 2

#### Question

Consider the following graph of $y=f(x),$ which passes through the points $A\left(-2, \dfrac{15}{16}\right)$, $B\left(-1, \dfrac{15}{4}\right)$, $C(0,15)$, and $D(1,60)$:

![Points A, B, C, and D have been plotted on a graph with the y equals f of x passing through them.](../../../assets/cemc/exponential-and-trigonometric-functions/5a90960c-ET1-03-CYU2.png)

Determine an equation for $f(x)$ assuming that it is an exponential function.

??? success "Answer"

    $f(x)=15 \cdot(4)^{x}$

    **Feedback**

    We expect the function $f(x)$ to take the form

    $$
    f(x)=a \cdot c^{x}
    $$

    Observe from the graph that the $y$-intercept is equal to $15 .$ It follows that

    $$
    a=15
    $$

    To determine the base, we also note that the graph passes through the point $(1,60)$. This means that $f(x)$ must satisfy

    $$
    f(1)=60
    $$

    This gives us the following equation:

    $$
    15 \cdot c^{1}=60
    $$

    Dividing both sides by $15$, we find

    $$
    c=4
    $$

    Therefore, the desired function is given by

    $$
    f(x)=15 \cdot(4)^{x}
    $$

## Using Finite Differences to Identify Exponential Functions

### Why Use an Exponential Function?

Consider again the graph depicting the number of people, $N$, aware of a rumour after $t$ days have passed.

In the previous section, we used the points $(0, 10)$ and $(1, 30)$ on this graph to show that $N(t)$ must be given by the exponential function

$$
N(t) = 10 \cdot 3^t
$$

![The graph of 10 times the quantity 3 to the exponent t.](../../../assets/cemc/exponential-and-trigonometric-functions/487518e7-rumour.svg)

This argument assumed that the function, $N(t)$, would be an exponential function.

Why is this a valid assumption? Could we not have used some other function — a quadratic function, for example — to describe $N(t)$ instead?

To see why an exponential function was a good choice, we will need finite differences.

### Finite Differences for a Linear Function

Consider the following table of values for some function $f(x)$ for integer values of $x$ from $0$ to $5$. The first differences are computed in the third column.

<table>      <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(13&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Observe that the first differences are constant. This tells us that this data can be described by a linear function; that is, a function of the form $a x + b$ for some constants $a$ and $b$.

!!! info ""

    Recall

    A linear function has constant first differences.

In this case, a bit of work reveals that the linear function describing the data is $f(x) = 3x+1$.

### Finite Differences for a Quadratic Function

Consider the following table of values for a different function $f(x)$ with first differences computed.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(17&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(26&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The first differences are not constant, which means that the function cannot be linear. However, the second differences are constant. This tells us that the data can be described by a quadratic function; that is, a function of the form $a x^2 + b x + c$.

!!! info ""

    Recall

    A quadratic function has constant second differences.

In this case, the quadratic function describing the data is $f(x) = x^2 +1$.

### Finite Differences for an Exponential Function

Now, consider the following table of values for the exponential function $f(x) = 3^x$ with first and second differences computed.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(18&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(27&#92;)</td> <td rowspan="2">&#92;(36&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(54&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(81&#92;)</td> <td rowspan="2">&#92;(108&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(162&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(243&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Neither the first or second differences are constant. And in fact, if we computed the third, fourth, fifth, or any set of finite differences, we would never find them to be constant.

This result is true for every exponential function.

So we won't find constant finite differences, but there is another pattern hiding among the finite differences here.

Can you see a different pattern in the finite differences?

Observe that each first difference after the first one is $3$ times the previous first difference.

For example, we see the following:

<!-- -->

-   The first two first differences are $2$ and $6$. And $2 \times 3 = 6$.
-   The second and third first differences are $6$ and $18$. And $6 \times 3 = 18$.

Checking the remaining consecutive first differences, we see they continue to increase by a factor of $3$ (that is, $18 \times 3 = 54$ and $3 \times 54 = 162$).

This is also true of the second differences. And in fact, it would be true of the third, fourth, fifth, and every other set of finite differences.

So each finite difference is equal to $3$ times the previous finite difference.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2=2&#92;times1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(4=4&#92;times1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6=2&#92;times3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2">&#92;(12=4&#92;times3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(18=6&#92;times3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(27&#92;)</td> <td rowspan="2">&#92;(36=12&#92;times3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(54=18&#92;times3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(81&#92;)</td> <td rowspan="2">&#92;(108=36&#92;times3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(162=54&#92;times3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(243&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Is $3$ a special number here?

Yes, it is the base of the exponential function. And that is not a coincidence.

!!! info ""

    Finite differences increase by a factor equal to the base of the exponential function.

Let's take a moment and explore the robustness of this result.

### Explore This 1

#### Description

For an exponential function of the form $f(x)=a \cdot c^{x}$, what is the ratio of consecutive first and second differences?

Observe the following funtions and their second diference tables.

$a=1$, $c=2$; $f(x) = 2^x$

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Notice:

<!-- -->

-   The first differences increase by a factor of $2$.
-   The second differences increase by a factor of $2$.

![The graph of f(x) = 2 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/1ed97c7a-ET1-03-XT1-1.png)

$a=2$, $c=3$; $f(x) = 2 \times 3^x$

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(18&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(36&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(54&#92;)</td> <td rowspan="2">&#92;(72&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(108&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(162&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Notice:

<!-- -->

-   The first differences increase by a factor of $3$.
-   The second differences increase by a factor of $3$.

![The graph of f(x) = 2 times the quantity 3 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/e99aaa20-ET1-03-XT1-2.png)

$a=4$, $c=3$; $f(x) = 4 \times 3^x$

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(12&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(24&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(36&#92;)</td> <td rowspan="2">&#92;(48&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(72&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(108&#92;)</td> <td rowspan="2">&#92;(144&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(216&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(324&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Notice:

<!-- -->

-   The first differences increase by a factor of $3$.
-   The second differences increase by a factor of $3$.

![The graph of f(x) = 4 times the quantity 3 to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/b367dbb5-ET1-03-XT1-3.png)

$a=8$, $c=\dfrac{1}{2}$; $f(x) = 8 \times \left(\dfrac{1}{2}\right)^x$

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-&#92;dfrac{1}{2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Notice:

<!-- -->

-   The first differences decrease by a factor of $\dfrac{1}{2}$.
-   The second differences decrease by a factor of $\dfrac{1}{2}$.

![The graph of f(x) = 8 times the quantity one half to the exponent x.](../../../assets/cemc/exponential-and-trigonometric-functions/f9916990-ET1-03-XT1-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Exponential Functions](https://ggbm.at/hy2uynpg)

### Explore This 1 Summary

In this activity, you may have noticed the following for an exponential function of the form $f(x) = a \cdot c^x$:

<!-- -->

-   The first and second differences scale in proportion to the value of the constant $a$. For example, if we were to double the value of the constant $a$, then every finite difference would also double.
-   As a consequence of this first observation, we could say that the ratios of consecutive first or second differences are unaffected when the constant $a$ is changed.

This factor of increase/decrease is called a **ratio of consecutive first and second differences**. We will refer to it by this name for the remainder of this lesson.

<!-- -->

-   Our final observation from the activity is that the ratios of consecutive first or second differences are constant and equal to the base of the exponential function, $c$.

For example, if $c = 2$, then the ratio of consecutive first and second differences is $2$.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x) = 8 &#92;cdot {2}^x&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;({2} &#92;times 8 =16&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(32&#92;)</td> <td rowspan="2">&#92;({2} &#92;times 8 = 16&#92;)</td> </tr> <tr> <td rowspan="2">&#92;({2} &#92;times 16 = 32&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(64&#92;)</td> <td rowspan="2">&#92;({2} &#92;times 16 = 32&#92;)</td> </tr> <tr> <td rowspan="2">&#92;({2} &#92;times 32 = 64&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(128&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

Similarly, if $c = 3$, then the ratio of consecutive first and second differences is $3$.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x) = 8 &#92;cdot {3}^x&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(16&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> <td rowspan="2">&#92;(32&#92;)</td> </tr> <tr> <td rowspan="2">&#92;({3} &#92;times 16 = 48&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(72&#92;)</td> <td rowspan="2">&#92;({3} &#92;times 32 = 96&#92;)</td> </tr> <tr> <td rowspan="2">&#92;({3} &#92;times 48 = 144&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(216&#92;)</td> <td rowspan="2">&#92;({3} &#92;times 96 = 288&#92;)</td> </tr> <tr> <td rowspan="2">&#92;({3} &#92;times 144 = 432&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(684&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

In fact, one can show that if the ratios of consecutive first differences are constant (and not equal to one), then the ratios of consecutive second differences will be equal to the same constant. In other words, we can test if it makes sense to describe a data set using an exponential function by only checking the ratios of consecutive first differences.

!!! info ""

    A set of data can be described accurately by an exponential function if the ratios of consecutive first differences are constant, positive, and not equal to one.

### Why Use an Exponential Function Revisited

Why was it valid to describe the spread of a rumour with an exponential function? The observations made above in the **Explore This 1 Summary** are the key to answering this question.

Let's put the data describing the spread of a rumour in a table and compute the first differences.

<table>      <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(30&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(60&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(90&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(180&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(270&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

The first differences are clearly not constant and if we computed the second differences we would find that those are also not constant. This means that ‌$N(t)$ must not be a linear or quadratic function.

On the other hand, close inspection reveals that the ratio of consecutive first differences is equal to $3$. In particular, $\dfrac{60}{20} = 3$ and $\dfrac{180}{60} = 3$.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Ratio</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(30&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{60}{20} = 3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(60&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(90&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{180}{60} = 3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(180&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(270&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

This tells us that the given data set would be accurately described using an exponential function — more specifically, an exponential function with base equal to ‌$3$ just as we found in the previous section.

### Example 2

!!! info ""

    Consider the following table of values.

    | $x$ | $f(x)$ |
    | --- | --- |
    | $0$ | $4$ |
    | $1$ | $2$ |
    | $2$ | $1$ |
    | $3$ | $\dfrac{1}{2}$ |
    | $4$ | $\dfrac{1}{4}$ |

    <!-- -->

    a.  Compute the first and second differences for the table of values.
    b.  Can the data be described accurately by an exponential function? Justify your answer and if the answer is yes, then find an equation for $f(x)$.

#### Solution — Part A

Let's construct a table to compute the first and second differences for the given data.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-&#92;dfrac{1}{2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{4}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-&#92;dfrac{1}{4}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{4}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

#### Solution — Part B

Observe that consecutive first differences are in ratios of $\dfrac{1}{2}$ without any exceptions.

$\dfrac{(-1)}{(-2)} = \dfrac{1}{2}$

$\dfrac{\left(-\frac{1}{2}\right)}{(-1)} = \dfrac{1}{2}$

$\dfrac{\left(-\frac{1}{4}\right)}{\left(-\frac{1}{2}\right)} = \dfrac{1}{2}$

The same is true for the second differences.

$\dfrac{\left(\frac{1}{2}\right)}{(1)}=\dfrac{1}{2}$

$\dfrac{\left(\frac{1}{4}\right)}{\left(\frac{1}{2}\right)} = \dfrac{1}{2}$

This means that the data can be described by an exponential function with base equal to $\dfrac{1}{2}$.

Given that the initial value of the function is equal to $4$, this suggests that if the exponential function is of the form $f(x) = a \cdot c^x$, then it must be

$$
f(x) = 4 \cdot \left(\frac{1}{2} \right )^x
$$

Indeed, a few quick checks reveals that this function generates the given data.

### Example 3

!!! info ""

    Consider the following table of values.

    | $x$ | $f(x)$ |
    | --- | --- |
    | $0$ | $2$ |
    | $1$ | $4$ |
    | $2$ | $8$ |
    | $3$ | $14$ |
    | $4$ | $22$ |

    <!-- -->

    a.  Compute the first and second differences for the table of values.
    b.  Can the data be described accurately by an exponential function? Justify your answer and if the answer is yes, then find an equation for $f(x)$.

#### Solution — Part A

Let's construct a table to compute the first and second differences for the given data.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(14&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(22&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> </tbody> </table>

#### Solution — Part B

Observe that consecutive first differences are not in the same ratio.

$\dfrac{4}{2}=2$

$\dfrac{6}{4} = \dfrac{3}{2}$

$\dfrac{8}{6} = \dfrac{4}{3}$

Therefore, the data cannot be accurately described by an exponential function.

Note, the constant second differences tell us that we should instead use a quadratic function and with a bit of work, we can show that this quadratic function is $f(x) = x^2 + x + 2$.

### Check Your Understanding 3

#### Question — Version 1

In the table below, compute and fill in the first and second differences. State whether the data can be described by an exponential function, a quadratic function, or neither.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-23&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(12&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

#### Answer — Version 1

The data can be described by neither an exponential nor a quadratic function.

#### Feedback — Version 1

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-23&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(19&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2">&#92;(-12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(12&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Observe that the ratios of consecutive finite differences are not constant. Therefore, the data cannot be described by an exponential function.\
Moreover, the second differences are not constant. Therefore, the data cannot be described by a quadratic function either.

#### Question — Version 2

In the table below, compute and fill in the first and second differences. State whether the data can be described by an exponential function, a quadratic function, or neither.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(18&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(54&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(162&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(486&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

#### Answer — Version 2

The data can be described by an exponential function.

#### Feedback — Version 2

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(18&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(36&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(54&#92;)</td> <td rowspan="2">&#92;(72&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(108&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(162&#92;)</td> <td rowspan="2">&#92;(216&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(324&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(486&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Observe that the ratios of consecutive finite differences are equal to a constant positive value other than $1$.\
Therefore, the data can be described by an exponential function.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned the following:

    <!-- -->

    -   For an exponential function, the ratios of all consecutive finite differences are constant and positive (but not equal to one).

    -   In order to identify if a data set can be described accurately by an exponential function, one only needs to check that the ratios of consecutive first differences are constant and positive (but not equal to one).

    -   Given a set of data that can be described by an exponential function of the form $f(x) = a \cdot c^x$, the function can be determined in the following ways:

        <!-- -->

        -   If $f(0)$ is known, then it is equal to the initial value, $a$. The base can then be determined by solving an equation constructed using any data point with $x \neq 0$.
        -   Alternatively, using any two data points, a system of equations can be constructed to solve for the initial value $a$ and base $c$.

### Take It With You

In this lesson, we made the following claim:

If consecutive first differences of a function are in a constant ratio, then consecutive second differences must be in the same constant ratio.

Prove this statement.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Finding an Equation to Describe an Exponential Process.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Finding an Equation to Describe an Exponential Process.

## Explore This 1

### Explore This 1

#### This review item is taken from* Using Finite Differences to Identify Exponential Functions.

<div class="applet" style="aspect-ratio: 800 / 550"><iframe src="https://www.geogebra.org/material/iframe/id/hy2uynpg/width/800/height/550/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/hy2uynpg)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/hy2uynpg](https://ggbm.at/hy2uynpg)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Using Finite Differences to Identify Exponential Functions.

## Exercises

1.  In each part, two points belonging to an exponential function of the form $f(x) = a\cdot c^x$ with $a,c\gt 0$ are given. Determine an equation for $f(x)$.

    <!-- -->

    a.  $(0,1)$ and$(1,4)$
    b.  $(0,2)$ and $\left(1,\dfrac{2}{3}\right)$
    c.  $(1,6)$ and $(2,12)$
    d.  $(-2,1)$ and $(-1,3)$

2.  A population of bacteria is observed to grow exponentially in number. After two hours, the number of bacteria is $500$. After five hours, the number of bacteria is $4000$. Determine an exponential function to describe the number of bacteria, $N$, in relation to the number of hours, $t$, that have passed.

3.  An exponential curve, $y=f(x)$, has the following properties:

    <!-- -->

    -   The domain is $\{x \in \mathbb{R}\}$
    -   The range is $\{y \in \mathbb{R} \mid y \gt 0\}$
    -   The $y$-intercept is $3$.
    -   The function, $f(x)$, is increasing.

    <!-- -->

    a.  Sketch the graph of an exponential curve with the above properties.
    b.  Determine equations of three different exponential curves with these properties.

4.  Consider the linear function $f(x) = 2x$, the quadratic function $q(x) = x^2$, and the exponential function $p(x) = 2^x$.

    <!-- -->

    a.  Create a table including the values of each function for integer values of $x$ such that $-3 \leq x \leq 3$.
    b.  Sketch the graphs of these functions on a single plot.
    c.  Construct a table of values for each function including first and second differences. In each case, do the finite differences behave as expected? Explain.

5.  Complete the following finite difference tables and determine an equation for a function to describe the data.

    <!-- -->

    a.  &nbsp;

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{8}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{32}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{128}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    b.  &nbsp;

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(17&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(14&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    c.  &nbsp;

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(64&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(256&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(1024&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

6.  The population, $P$, of an ant colony can be described by an exponential function of the form $P(t) = a \cdot c^t$ where $t$ is the number of years from the present. Moreover, it is known that $P(5) = 19~683$ and $P(7) = 177~147$. Determine each of the following quantities (rounding to the nearest integer as needed) and explain their significance in terms of the ant population.

    <!-- -->

    a.  $c$
    b.  $P(0)$
    c.  $P(4)$
    d.  $P(-1)$
    e.  $P\left(\dfrac{1}{4}\right)$

7.  A sample containing the radioactive isotope bismuth-210 was found to contain $48$ mg of the isotope $10$ days ago and only $12$ mg of the isotope today.

    <!-- -->

    a.  Determine the half-life of bismuth-210.
    b.  How much bismuth-210 will be left in the sample $10$ days from today?

8.  The number of units of a particular brand of smartphone sold per year (in millions) are shown in the graph. Sales approximately follow a trend of exponential growth.

    ![In 2010, 1.8 millions units are sold. In 2011, 3.9 million units are sold. IN 2012, 8.5 million units are sold. In 2013, 18.7 million units are sold. In 2014, 35.1 million units are sold.](../../../assets/cemc/exponential-and-trigonometric-functions/ca11a862-Q8.svg)

    <!-- -->

    a.  Let $S(t)$ be the number of units sold in the year $t$ years after 2010 (e.g., $S(1) = 3.9$). Explain why any exponential function of the form $a \cdot c^t$ would, at best, only approximate $S(t)$.
    b.  Use any two points on the graph to determine an approximate equation for $S(t)$ assuming that it takes the form $S(t) = a \cdot c^t$.
    c.  Assuming that sales continue to grow according to the trend that you found in part b), estimate the number of sales in the year 2020.

??? success "Answers"

    1.  <!-- -->

        a.  $4^x$
        b.  $2\cdot \left(\dfrac{1}{3}\right)^x$
        c.  $3\cdot 2^x$
        d.  $9 \cdot 3^x$

    2.  $N(t) = 125 \cdot 2^t$

    3.  <!-- -->

        a.  Answers may vary but all curves should have the basic shape shown below with a horizontal asymptote at $y = 0$ and a $y$-intercept at $y = 3$.

            ![An exponential curve passes through the point (0, 3) and approaches y = 0 as x decreases.](../../../assets/cemc/exponential-and-trigonometric-functions/7cece8fc-Q3a.svg)

        b.  Answers may vary but should be of the form $y = 3 \cdot c^x$ with $c \gt 1$. For example, $y = 3 \cdot 2^x$, $y = 3 \cdot 3^x$, and $y = 3 \cdot 4^x$ are all curves which satisfy the given conditions.

    4.  Please see solutions.

    5.  <!-- -->

        a.  &nbsp;

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-&#92;dfrac{3}{2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{9}{8}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-&#92;dfrac{3}{8}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{8}&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{9}{32}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-&#92;dfrac{3}{32}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{32}&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{9}{128}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-&#92;dfrac{3}{128}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{128}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            This data set can be described by the exponential function $f(x) = 2 \cdot \left(\dfrac{1}{4}\right)^x$.

        b.  &nbsp;

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(17&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(14&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            This data set can be described by the linear function $f(x) = -3x+17$.

        c.  &nbsp;

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> <td rowspan="2">&#92;(36&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(48&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(64&#92;)</td> <td rowspan="2">&#92;(144&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(192&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(256&#92;)</td> <td rowspan="2">&#92;(576&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(768&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(1024&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            This data set can be described by the exponential function $f(x) = 4 \cdot 2^x$.

    6.  <!-- -->

        a.  $c=3$; this tells us that the ant population triples each year.
        b.  $P(0)=81$; this represents the initial ant population.
        c.  $P(4)=6561$; this represents the ant population after $4$ years.
        d.  $P(-1) = 27$; this represents what the ant population would have been $1$ year before we started watching the ant colony (if it had existed).
        e.  $P\left(\dfrac{1}{4}\right) \simeq 107$; this represents the approximate ant population after one-quarter of a year.

    7.  <!-- -->

        a.  $5$ days
        b.  $3$ mg

    8.  <!-- -->

        a.  Please see solution.
        b.  Answers will vary depending on which points are used. Using the points $(0,1.8)$ and $(1,3.9)$, we find $S(t) = 1.8 \cdot \left(\dfrac{3.9}{1.8}\right)^t$.
        c.  Using the example equation for $S(t)$ given above, we find that roughly $4.1$ billion units would be sold in the year 2020.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  We should be able to describe the number of bacteria, $N$, with an exponential function of the form $N(t) = a \cdot c^t$ where $t$ is the number of hours that have elapsed.

        In the question, we are given that $N(2) = 500$ and $N(5) = 4000$. This allows us to construct the following system of equations.

        $$
        \begin{align*} a \cdot c^2 &= 500 \\ a \cdot c^5 &= 4000 \end{align*}
        $$

        Taking the second equation and dividing it by the first equation, we get

        $$
        \frac{\cancel{a} \cdot c^5}{\cancel{a} \cdot c^2} = \frac{4000}{500} \quad \implies \quad c^3 = 8
        $$

        Taking the cube root, we get

        $$
        c = 2
        $$

        Now, let's plug this value of $c$ into the first equation above to solve for $a$.

        $$
        a \cdot (2)^2 = 500 \quad \implies \quad a = 125
        $$

        Therefore, the number of bacteria can be described by the exponential function

        $$
        N(t) = 125 \cdot 2^t
        $$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            | $x$ | $f(x)=2x$ | $q(x)=x^2$ | $p(x)=2^x$ |
            | --- | --- | --- | --- |
            | $-3$ | $-6$ | $9$ | $\frac{1}{8}$ |
            | $-2$ | $-4$ | $4$ | $\frac{1}{4}$ |
            | $-1$ | $-2$ | $1$ | $\frac{1}{2}$ |
            | $0$ | $0$ | $0$ | $1$ |
            | $1$ | $2$ | $1$ | $2$ |
            | $2$ | $4$ | $4$ | $4$ |
            | $3$ | $6$ | $9$ | $8$ |

        b.  ![The graphs of y = 2x, a linear function, y = x squared, a parabola, and y = 2 to the power x, an exponential function, are plotted.](../../../assets/cemc/exponential-and-trigonometric-functions/c3761c8b-Q4b.svg)

        c.  &nbsp;

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(f(x)=2x&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-4&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(q(x)=x^2&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(p(x)=2^x&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{8}&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(&#92;dfrac{1}{8}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{4}&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{8}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(&#92;dfrac{1}{4}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{4}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(&#92;dfrac{1}{2}&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            In each case, the finite differences behave as expected. In particular:

            <!-- -->

            -   For the linear function, we observe constant first differences.
            -   For the quadratic function, we observe constant second differences.
            -   For the exponential function, the ratio of consecutive pairs of finite differences is always equal to the base of the exponential function.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Using the two data points given in the question, we can construct the following system of equations for $a$ and $c$.

            $$
            \begin{align*} a \cdot c^5 &= 19~683 \\ a \cdot c^7 &= 177~147 \end{align*}
            $$

            Dividing the second equation by the first equation gives

            $$
            c^2 = \frac{177~147}{19~683} = 9
            $$

            Since $c$ must be positive, it must be the case that $c = 3$. This is the base of the exponential function so it tells us that the ant population triples each year.

        b.  Now that we have the base, $c$, from part a), we can plug it into the first equation (or the second equation) in the system of equations above, to solve for $a$.

            $$
            \begin{align*} a \cdot (3)^5 = 19~683 \quad \implies \quad a = \frac{19~683}{243} = 81 \end{align*}
            $$

            We have now fully determined the function $P(t)$.

            $$
            P(t) = 81\cdot(3)^t
            $$

            We can now quickly compute $P(0) = 81$. This represents the initial ant population.

        c.  Using the equation for $P(t)$ that we found in part b), we compute $P(4)$.

            $$
            P(4) = 81\cdot(3)^4 = 6561
            $$

            This represents the ant population after $4$ years.

        d.  Using the equation for $P(t)$ that we found in part b), we compute $P(-1)$.

            $$
            P(-1) = 81\cdot(3)^{-1} = \frac{81}{3} = 27
            $$

            This represents what the ant population would have been $1$ year before we started watching the ant colony if it had existed at that time.

        e.  Using the equation for $P(t)$ that we found in part b), we compute $P\left(\frac{1}{4}\right)$.

            $$
            P\left(\frac{1}{4}\right) = 81\cdot(3)^{\frac{1}{4}} \simeq 107
            $$

            This approximates the ant population after one-quarter of a year (or about three months).

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  An exponential function of the form $a \cdot c^t$ has two parameters, $a$ and $c$. Using any two points on the graph, we can uniquely fix these parameters. However, since the sales are only approximately exponential, the exponential function given by these parameter values would not be expected to pass exactly through the other three points on the graph.

        b.  Solutions will vary depending on which points are used to determine $a$ and $c$. One possible solution is as follows.

            Using the point $(0,1.8)$, we can fix the value of the initial value $a$.

            $$
            S(0) = a = 1.8
            $$

            Next, we use the point $(1,3.9)$ to determine the base, $c$.

            $$
            S(1) = 1.8 \cdot c = 3.9 \quad \implies \quad c = \frac{3.9}{1.8}
            $$

            Therefore, using the first two points on the graph, we have

            $$
            S(t) = 1.8 \cdot \left(\dfrac{3.9}{1.8}\right)^t
            $$

        c.  Using the function that we found in part b), we compute $S(10)$ since $t = 10$ would correspond to the year 2020.

            $$
            S(10) = 1.8 \cdot \left(\dfrac{3.9}{1.8}\right)^{10} \simeq 4103.9
            $$

            Therefore, roughly $4100$ million or, equivalently, $4.1$ billion units would be sold in the year 2020.
