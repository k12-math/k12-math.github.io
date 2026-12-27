---
title: "Sums and Differences of Functions"
source: "https://courseware.cemc.uwaterloo.ca/8/38/assignments/93"
course: "Advanced Functions and Pre-Calculus"
---

# Sums and Differences of Functions

## Lesson Part 1

### Introduction

Within this course of study, we have examined the behaviour and discussed the properties of a variety of functions: absolute value and square root functions, polynomial functions, rational functions, exponential and logarithmic functions, and trigonometric functions.

#### In This Unit

<!-- -->

-   We will look at ways of combining these functions to produce new functions that model more complex relationships.

#### In This Module

<!-- -->

-   We will focus on functions formed by the addition or subtraction of functions. We will analyze these functions numerically, algebraically, and graphically.
-   We will investigate the behaviour of the graphs of these combined functions and discuss factors that affect their properties.
-   We will examine a real world application requiring a difference of two functions.

The sum and difference of two functions are defined as follows.

If $f$ and $g$ are two functions, the sum function, denoted by $f + g$, is defined by

$$
(f + g)(x) = f(x) + g(x)
$$

Similarly, the difference function, denoted by $f - g$, is defined by

$$
(f-g)(x) = f(x) - g(x)
$$

The sum or difference of two functions is a function whose domain is the set of all real numbers that are in the domain of both $f$ and $g$.

We will discuss the meaning of these statements numerically, algebraically, and graphically as we work through some examples.

## Lesson Part 2

### Examples

#### Example 1—Part A

Consider the two functions $f(x) = \dfrac{1}{2}x$ and $g(x) = \sqrt{x + 4}$.

Determine the algebraic representation of $( f + g )(x)$ and $( f - g )(x)$.

??? success "Solution"

    Since $( f + g )(x) = f(x) + g(x)$, then the sum function is defined by

    $$
    (f + g)(x) = \dfrac{1}{2}x + \sqrt{x+4}
    $$

    Similarly, $(f - g)(x) = f(x) - g(x)$. So,

    $$
    (f - g)(x) = \dfrac{1}{2}x - \sqrt{x+4}
    $$

    Finding the sum or difference of functions is much like finding the sum or difference of numbers or polynomials. The sum or difference of numbers is a number. The sum or difference of polynomials is a polynomial. The sum or difference of functions is a function.

#### Example 1—Part B

Consider the two functions $f(x) = \dfrac{1}{2}x$ and $g(x) = \sqrt{x + 4}$.

Find $f(12)$, $g(12)$, $(f+g)(12)$, and $(f-g)(12)$.

??? success "Solution"

    We can determine the value of these functions at a specific value of $x$. In this case, when $x = 12$.

    Using the equations for $f$ and $g$ and the results from Part A,

    $$
    \begin{align*} f(x) & =\frac{1}{2}x \\ f(12) &= \frac{1}{2}(12) \\ &= 6 \end{align*}
    $$

    $$
    \begin{align*} g(x) & =\sqrt{x+4} \\ g(12) &= \sqrt{12+4} \\ &= 4 \end{align*}
    $$

    Notice the value of $( f + g )(12)$ is simply the sum of the values of $f(12)$ and $g(12)$.

    $$
    \begin{align*}(f+g)(x) &= \dfrac{1}{2}x + \sqrt{x+4} \\ (f + g)(12) &= \dfrac{1}{2}(12) + \sqrt{12 + 4} \\ &=6 + 4 \\ &=10 \end{align*}
    $$

    This makes since $( f + g )(x)$ is equal to $f (x) + g(x)$.

    Similarly, the value of $(f- g)(12)$ is found by subtracting the value of $g(12)$ from $f(12)$:

    $$
    \begin{align*}(f-g)(x) &= \dfrac{1}{2}x - \sqrt{x+4} \\ (f-g)(12) &=\dfrac{1}{2}(12) - \sqrt{12 + 4} \\ &= 6 - 4 \\ &= 2 \end{align*}
    $$

    We will discuss later how this will assist us in graphing the sum and difference functions.

#### Check Your Understanding A

##### Question—Version 01

Given $f(x)=3\cos{\left(\dfrac{1}{2}\pi x\right)}$ and given $g(x)=-2\sin{\left(\dfrac{1}{2}\pi x\right)}$, evaluate $(f+g)(4)$.

##### Answer—Version 01

$(f+g)(4) = 3$

##### Feedback—Version 01

For $f(x)=3\cos{\left(\dfrac{1}{2}\pi x\right)}$ and $g(x)=-2\sin{\left(\dfrac{1}{2}\pi x\right)}$,

$f(x)= 3\cos{\left(\dfrac{1}{2}\pi x\right)} = 3$

$g(x) = -2\sin{\left(\dfrac{1}{2}\pi x\right)} = 0$

Thus, $(f+g)(4)=f(4)+g(4)=3+0=3$.

Alternatively, determine $(f+g)(x)$ first.

$\begin{aligned} (f+g)(x)&=f(x)+g(x) \\ &=3 \cos\left(\dfrac{1}{2}\pi x\right) + \left(-2 \sin\left(\dfrac{1}{2}\pi x\right)\right) \end{aligned}$

So,

$\begin{aligned} (f+g)(4)&= 3 \cos\left(\dfrac{1}{2}\pi (4)\right) + \left(-2 \sin\left(\dfrac{1}{2}\pi (4)\right)\right) \\ &= 3+0 \\ &= 3 \end{aligned}$

#### Example 1—Part C

Consider the two functions $f(x) = \dfrac{1}{2}x$ and $g(x) = \sqrt{x + 4}$.

In this part, we are asked to find $(f + g)(-6)$.

??? success "Solution"

    Since $(f + g)(x) = \dfrac{1}{2}x + \sqrt{x + 4}$, then

    $$
    \begin{align*} (f + g)(-6) &= \dfrac{1}{2}(-6) + \sqrt{-6 + 4} \\ &=-3 + \sqrt{-2} \end{align*}
    $$

    Notice we obtain $-3 + \sqrt{-2}$, a value which is not a real number. The value of $(f + g)(-6)$ is undefined in the real numbers.

    This is due to the fact that $g(x) = \sqrt{x + 4}$ is undefined when $x \lt -4$.

    The domain of $f(x) = \dfrac{1}{2}x$ is $\{ x \mid x \in \mathbb{R} \}$. The domain of $g(x) = \sqrt{x + 4}$ is $\{ x \mid x \geq -4,\ x\in \mathbb{R} \}$.

    As mentioned previously, the domain of $(f + g)(x)$ is the set of all real numbers that are in both the domain of $f(x)$ and $g(x)$. That is, $\{ x \mid x \in\mathbb{R} \} \cap \{ x \mid x \geq -4,\ x \in \mathbb{R} \}$. Thus, the domain of $(f + g)(x) = \dfrac{1}{2}x + \sqrt{x + 4}$ is $\{x \mid x \geq -4,\ x \in \mathbb{R} \}$ in set notation, or, using interval notation, $x \in \big[-4, \infty \big),\ x \in \mathbb{R}$.

    For the same reasons we've just discussed, the function $(f - g)(x) = \dfrac{1}{2}x - \sqrt{x + 4}$ has the same domain as the function $(f + g)(x)$.

#### Check Your Understanding B

##### Question—Version 01

Given $f(x)=-\sin(x)+3$ and $g(x) = \log_{2}(x+2)$, identify the domain of $f+g$.

<!-- -->

a.  $\{x|x\le -2, x \in \mathbb{R}\}$
b.  $\{x|x\ne k\pi, k \in \mathbb{Z}, x \in \mathbb{R}\}$
c.  $\{x|x\gt -2, x \in \mathbb{R}\}$
d.  $\{x|x\ge -2, x \in \mathbb{R}\}$
e.  $\{x|x\lt -2, x \in \mathbb{R}\}$
f.  $\{x|x\gt 0, x \in \mathbb{R}\}$
g.  $x \in \mathbb{R}$

##### Answer—Version 01

c\. $\{x|x\gt -2, x \in \mathbb{R}\}$

##### Feedback—Version 01

For the functions $f$ and $g$, the domain of the sum function, $f+g$, is the set of all real numbers that are in the domains of both $f$ and $g$.

<!-- -->

-   The domain of $f(x) = -\sin(x)+3$ is the set of all real numbers.
-   The domain of $g(x)= \log_{2} (x+2)$ is the set of all real numbers such that $x\gt -2$.
-   The domain of the sum of the two functions, $f(x)+g(x)$, is the intersection of those two domains.

Thus, the domain of $f(x)+g(x)$ is $\{x|x\gt -2, x \in \mathbb{R}\}$.

??? success "Solution"

    First, we graph $f(x)$ and $g(x)$ using a table of values. Although the table may not be necessary, as we are familiar with the graphs of these functions, we will use the table to demonstrate how the graphs of the sum and difference functions can be obtained from the graphs of $f(x)$ and $g(x)$.

    | $x$ | $f(x)$ | $g(x)$ | $(f+g)(x)$ |
    | --- | --- | --- | --- |
    | $-8$ | $-4$ | undefined | undefined |
    | $-6$ | $-3$ | undefined | undefined |
    | $-4$ | $-2$ | $0$ | $-2+0=-2$ |
    | $-3$ | $-1.5$ | $1$ | $-1.5+1=-0.5$ |
    | $-2$ | $-1$ | $\sqrt{2}$ | $-1+\sqrt{2}\approx 0.41$ |
    | $0$ | $0$ | $2$ | $0+2=2$ |
    | $2$ | $1$ | $\sqrt{6}$ | $1+\sqrt{6}\approx 3.45$ |
    | $4$ | $2$ | $\sqrt{8}$ | $2+\sqrt{8}\approx 4.83$ |
    | $5$ | $2.5$ | $3$ | $2.5+3=5.5$ |
    | $6$ | $3$ | $\sqrt{10}$ | $3+\sqrt{10}\approx 6.16$ |
    | $8$ | $4$ | $\sqrt{12}$ | $4+\sqrt{12}\approx 7.46$ |
    | $12$ | $6$ | $4$ | $6+4 = 10$ |

    For $f (x) = \dfrac{1}{2}x$, $x$ can be any real number, and $y$ is one half of $x$, so a table using even numbers for $x$ works nicely. The function $y=f(x)$ is a line through the origin with a slope of $\dfrac{1}{2}$.

    ![Graph of f of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/20896a2f-ex1_sum_1.png)

    To graph $g(x)=\sqrt{x+4}$, we must only work with values $x \geq -4$. We may also want to focus on those values of $x$ that will result in rational values for $g(x)$, to produce the graph more quickly. Such $x$ values are $-4, -3, 0, 5$, and $12$, which correspond to the points $(-4, 0), (-3, 1), (0, 2), (5, 3)$, and $(12, 4)$. Plotting these five points, we obtain the graph of $y=g(x)$.

    ![Graph of g of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/51cea776-ex1_sum_4.png)

    Since $(f+g)(x)=f(x)+g(x)$, the graph of the sum function $(f+g)(x)=\dfrac{1}{2}x+\sqrt{x+4}$ can be obtained by adding the corresponding $y$-coordinates for values of $x$ in the domain of both $f$ and $g$. Therefore, we work only with values $x\geq -4$. Let's again work with those points with rational coordinates. Working with these five points may provide enough information to determine the basic shape of the sum function.

    Without the table, we need only identify $y$ values of $f(x)=\dfrac{1}{2}$ and $g(x)=\sqrt{x+4}$, at specific values of $x$, and add these values to determine corresponding points on $(f+g)(x)$. For example, $f(5)=2.5$, and $g(5)=3$. We also have that $(f+g)(5)=2.5 + 3 = 5.5$. Thus, $(5,5.5)$ is a point on the sum function. Likewise, the points $(-4,-2)$, $(-3,-0.5)$, $(0,2)$, and $(12,10)$ are also on $(f+g)(x)=\dfrac{1}{2}x+\sqrt{x+4}$.

    ![Graph of f of x plus g of x as well as f of x and g of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/16926c9e-ex1_sum_11.png)

    Using the graphs of $f(x) = \dfrac{1}{2}x$ and $g(x) = \sqrt{x + 4}$, we were able to obtain a reasonable sketch of the graph of $(f + g)(x) = \dfrac{1}{2}x + \sqrt{x + 4}$.

    Knowing the behaviour of each component graph helps in predicting the behaviour of the sum function.

    Note that both $f$ and $g$ are increasing functions and $f + g$ is also an increasing function.

    Furthermore, the graph of the sum function has a shape similar to $g(x) = \sqrt{x+4}$, but its graph has also been influenced by the behaviour of $f(x) = \dfrac{1}{2}x$ since it increases more quickly than $g(x)$ as $x$ increases in value.

    Now, let's take a look at the difference function. The graph of $(f - g)(x) = \dfrac{1}{2}x - \sqrt{x + 4}$ can be obtained by subtracting the $y$-coordinate of $g$ from the corresponding $y$-coordinate of $f$ for values of $x$ in the domain of both $f$ and $g$.

    For example, $f(12)=6$ and $g(12)=4$. So, $f(12)-g(12)=6-4=2$, thus $(12, 2)$ is a point on the graph of $f-g$. The table shows more clearly the process that could be carried out using specific points on the graphs of $f$ and $g$ to obtain the graph of $f -g$.

    | $x$ | $f(x)$ | $g(x)$ | $(f-g)(x)$ |
    | --- | --- | --- | --- |
    | $-8$ | $-4$ | undefined | undefined |
    | $-6$ | $-3$ | undefined | undefined |
    | $-4$ | $-2$ | $0$ | $-2-0=-2$ |
    | $-3$ | $-1.5$ | $1$ | $-1.5-1=-2.5$ |
    | $-2$ | $-1$ | $\sqrt{2}$ | $-1-\sqrt{2}\approx -2.41$ |
    | $0$ | $0$ | $2$ | $0-2=-2$ |
    | $2$ | $1$ | $\sqrt{6}$ | $1-\sqrt{6}\approx -1.45$ |
    | $4$ | $2$ | $\sqrt{8}$ | $2-\sqrt{8}\approx -0.83$ |
    | $5$ | $2.5$ | $3$ | $2.5-3=-0.5$ |
    | $6$ | $3$ | $\sqrt{10}$ | $3-\sqrt{10}\approx -0.16$ |
    | $8$ | $4$ | $\sqrt{12}$ | $4-\sqrt{12}\approx -0.54$ |
    | $12$ | $6$ | $4$ | $6-4 = 2$ |

    We can see that the graph of $(f - g)(x) = \dfrac{1}{2}x - \sqrt{x + 4}$ has been influenced by the behaviour of the graphs of $f(x)=\dfrac{1}{2}x$ and $g(x)=\sqrt{x+4}$. The graph is, like the sum function, similar in shape to $g(x)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/e97b1898-ex1_diff_7.png)

    In the interval where $f(x) \lt g(x)$, where the graph of $f$ is below the graph of $g$, the difference function, $f - g$, is below the $x$-axis, since the difference is negative.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/77895623-ex1_diff_8.png)

    On the other hand, where $f(x) \gt g(x)$, where the graph of $f$ is above the graph of $g$, the difference function, $f - g$, is above the $x$-axis, as the difference is positive.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/6bae74ae-ex1_diff_9.png)

    Wherever $f(x)$ and $g(x)$ intersect, $f - g$ has an $x$-intercept.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/6684c052-ex1_diff_10.png)

    The component functions, $f$ and $g$, are both increasing functions. However, $f - g$ appears to decrease from $x= -4$ to approximately $x= -3$ and then begins to increase.

    Note: The points where the function changes from decreasing to increasing, or vice versa, may not always be easy to detect from a sketch of the graph. Graphing technology or calculus techniques may be needed to accurately determine when these changes occur.

#### Remarks

What influences these changes? It might not be easy to answer this question now (without knowledge of calculus), but it is worth thinking about.

The following are some other questions that could be asked.

<!-- -->

-   Is the graph of $(f + g)(x)$ the same as the graph of $(g + f)(x)$?
-   How does the graph of $(g - f)(x)$ compare to the graph of $(f - g)(x)$? Are they the same? If not, is there a relationship between them?
-   How does the symmetry of the functions, $f$ and $g$, influence the symmetry of $f + g$ or $f - g$?
-   What happens when one or both of the functions are sinusoidal?

Take some time now to investigate the behaviour of a variety of sum and difference functions using the Investigation in the side navigation. Consider the questions presented here. You may have your own questions that you wish to investigate. The more examples you consider, the better understanding you will have of these more complicated functions.

## Lesson Part 3

### Observations

Did you observe the following behaviours with the functions provided in the worksheet?

First and most apparent, the graph of $(f + g)(x)$ was the same as the graph of $(g + f)(x)$; that is, $(f + g)(x) = (g + f)(x)$. The addition of functions, like the addition of numbers, is commutative.

However, subtraction is not commutative: $(f - g)(x) \neq (g - f)(x)$ unless $g(x) = f(x)$.

The graph of $(g - f)(x)$ was the reflection of the graph of $(f - g)(x)$ in the $x$-axis.

![Graph of (f-g)(x), where f(x)=2^x and g(x)=log2(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/3741c66b-observations1a.png)

![Graph of (g-f)(x), where f(x)=2^x and g(x)=log2(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/c501a2bb-observations1b.png)

This can be shown algebraically:

$$
\begin{align*} (g-f)(x) & =g(x)-f(x) \\ &=-\left[f(x)-g(x)\right] \\ &=-\left[(f-g)(x)\right] \end{align*}
$$

Thus verifying that g minus f is the reflection of f minus g in the x-axis.

Before moving on, let's note in these two examples the domain of $f-g$ and $g-f$ is the set of all real values greater than or equal to $0$; those values of $x$ in both the domain of $f(x)=2^x$ and$g(x)=\log_2(x)$.

Considering symmetry, you may have observed the sum or difference of two even functions was an even function.

![Graph of f= x squared, g= absolute value of x, and f minus g= x squared minus absolute value of x.](../../../assets/cemc/advanced-functions-and-pre-calculus/9e2cf144-observations2a.png)

The sum or difference of two odd functions was an odd function.

![Graph of f= x plus 1 over x, g= 1 over x, and f plus g= x plus 1 over x.](../../../assets/cemc/advanced-functions-and-pre-calculus/154b5157-observations2b.png)

The sum or difference of an even and an odd function was neither even nor odd.

![Graph of f=x, g= cosine x, and f minus g= x minus cosine x.](../../../assets/cemc/advanced-functions-and-pre-calculus/42d80699-observations2c.png)

These statements hold true in general as long as $f$ and $g$ are non-zero functions and can be proven algebraically using the definitions of even and odd symmetry. This has been left as an exercise activity.

### Check Your Understanding C

#### Question—Version 01

Given $f(x)=2x$ and $g(x) = 1$, determine if $y= (f-g)(x)$ is an even function, an odd function or neither.

#### Answer—Version 01

$y= (f-g)(x)$ is neither an even or odd function.

#### Feedback—Version 01

For non-zero functions $f$ and $g$:

<!-- -->

-   The sum or difference of two even functions is an even function.
-   The sum or difference between two odd functions is an odd function.
-   The sum or difference of an even and odd function is a function that is neither even nor odd.

$f(x) = 2x$ is symmetric about the origin so $f(x)$ is an odd function. That is $f(-x)=-f(x)$.

$g(x)=1$ is symmetric about the $y$-axis so $g(x)$ is an even function. That is, $g(-x) = g(x)$.

Algabraically we can argue,

$(f-g)(-x)=f(-x)-g(-x)=-f(x)-g(x) \ne (f-g)(x) \text{ or } -(f-g)(x)$

Thus, $f-g$ is neither an even nor odd function.

### Observations Continued

What did you notice when one or both functions were sinusoidal? Remember, if a function can be expressed as a transformation of a sine function, it is a sinusoidal function. Thus a cosine function is sinusoidal.

When exactly one of $f$ or $g$ was a sinusoidal function, the sum and difference functions were not necessarily periodic (i.e., they did not repeat themselves over a specific interval), but the behaviour of their graphs might suggest that one of the component functions is periodic.

As you can see by these two examples shown here, it is possible for the sum or difference of two functions, only one of which is sinusoidal, to be periodic.

![Graph of f plus g, where f= absolute value of x and g=sin(x). f is non-periodic, g is periodic, and f plus g is non-periodic.](../../../assets/cemc/advanced-functions-and-pre-calculus/6da60ae1-observations3a.png)

![Graph of g minus g, where f=2 to the exponent x and g=cos(x). f is non-periodic, g is periodic, but f minus g is non-periodic.](../../../assets/cemc/advanced-functions-and-pre-calculus/acc93bb6-observations3b.png)

One example has a second function that is constant, such as $y = \sin{(x)} + 2$.

When both of the functions, $f$ and $g$, were sinusodial, the sum and difference functions appeared to be periodic. This is often, but not always, the case when working with sinusoidal functions. This concept is left to future research and studies.

![Graph of f plus g, where f=cos(x) and g=sin(x). f is periodic, g is periodic, and f plus g is periodic.](../../../assets/cemc/advanced-functions-and-pre-calculus/63f8bca7-observations4a.png)

![Graph of f minus g, where f=cos(x) and g=sin(x). f is periodic, g is periodic, and f minus g is periodic.](../../../assets/cemc/advanced-functions-and-pre-calculus/e4c3baa3-observations4b.png)

## Lesson Part 4

### Examples

In the next example, we will examine a real-world situation involving a sum or difference function. In solving this problem, we will have the opportunity to review concepts and skills learned previously involving quadratic functions. Take a moment now to become familiar with the details of this problem. You may even wish to try this problem on your own before proceeding.

#### Example 2

A culinary class at school runs an annual cake sale. In the past, they have sold an average of $30$ cakes at $\$ 12$ per cake. It is predicted that for every $\$ 1$ decrease in price, $5$ more cakes will be sold, and for every $\$ 1$ increase in price, $5$ fewer cakes will be sold. The cost of ingredients to make each cake is approximately $\$ 2$. To keep money collection simple, only full $\$ 1$ changes (increases or decreases) in the cake price will be considered.

Based on this information and given that $x$ represents the number of $\$ 1$ decreases in the selling price per cake, answer the following questions.

#### Example 2—Part A

**Facts:** In the past, $30$ cakes were sold for $\$ 12$ per cake. For every $\$ 1$ decrease in price, $5$ more cakes will be sold, and for every $\$ 1$ increase in price, $5$ fewer cakes will be sold. The number of $\$1$ dollar decreases in price will be represented by $x$. The cost to make a cake is $\$ 2$.

Determine a function $R$, in terms of $x$, to model the revenue that could be generated from the cake sale. Identify the domain of the function.

??? success "Solution"

    If $x$ represents the number of $\$1$ decreases in the selling price per cake, then we have the following:

    <!-- -->

    -   The selling price per cake in dollars is given by $12 - 1x$ (the original price of the cake minus the number of $\$1$ decreases in the price). Note: A negative $x$ value will imply an increase in the price of the cake.
    -   The number of cakes sold is given by $30 + 5x$ (the original number of cakes sold plus $5$ times the number of $\$1$ decreases in the price, since $5$ more cakes will be sold for each $\$1$ decrease in price).

    Now, revenue is money received from sales or services. So the revenue generated by the cake sale is found by multiplying the price per cake by the number of cakes sold:

    $$
    \text{Revenue} = \text{Price per Cake} \times \text{Number of Cakes Sold}
    $$

    Thus, the revenue $R$ generated from selling the cakes is given by

    $$
    \begin{align*} R(x) &= (12 - x)(30 + 5x) \\ &= -5x^2 + 30x + 360 \end{align*}
    $$

    To determine the domain of $R(x)$, we note that only full $\$ 1$ changes in the cake price will be allowed, so $x \in \mathbb{Z}$.

    Furthermore, both the selling price per cake and the number of cakes sold must be greater than or equal to zero.

    Price per cake:

    $$
    \begin{align*} 12-x& \geq 0\\ -x& \geq -12\\ x &\leq 12 \end{align*}
    $$

    The number sold:

    $$
    \begin{align*} 30+5x& \geq 0\\ 5x& \geq -30\\ x &\geq -6 \end{align*}
    $$

    Thus, the domain of $R(x)$ is $\{ x \mid -6 \leq x \leq 12,\ x \in \mathbb{Z} \}$.

#### Example 2—Part B

**Facts:** In the past, $30$ cakes were sold for $\$ 12$ per cake. For every $\$ 1$ decrease in price, $5$ more cakes will be sold, and for every $\$ 1$ increase in price, $5$ fewer cakes will be sold. The number of $\$1$ dollar decreases in price will be represented by $x$. The cost to make a cake is $\$ 2$.

Determine a function $C$, in terms of $x$, to model the cost of the cakes sold at the cake sale. Identify a domain for the function.

??? success "Solution"

    The cost to make each cake is $\$ 2$. So, the cost of the cakes sold, $C(x)$, is

    $$
    C(x) = 2(30 + 5x)
    $$

    or

    $$
    C(x) = 10x + 60
    $$

    Since $C(x) \geq 0$,

    $$
    \begin{align*} 10x + 60 &\geq 0 \\ 10x &\geq -60 \\ x &\geq -6 \end{align*}
    $$

    This also ensures that the number of cakes sold is greater than or equal to 0. Therefore, the domain of the cost function, defined by $C(x) = 10x + 60$, is $\{ x \mid x \geq -6,\ x \in \mathbb{Z} \}$.

#### Example 2—Part C

Graph $R=-5x^2 + 30x + 360$ and $C = 10x + 60$ on the same axes. Using these graphs, sketch a graph of a function that models the profit from the cake sale. Identify the domain of this new function.

??? success "Solution"

    Using a table of values where $x$ is in the domain of the function, we produce the graphs of $R=-5x^2 + 30x + 360$ and $C(x) = 10x + 60$. We have chosen multiples of $3$ between $-6$ and $12$ for $R(x)$. We can go beyond $12$ for $C(x)$, so we have included $15$. Since $x$ is an integer, the graphs of $R$ and $C$ consist of a set of non-connected points.

    | $x$ | ${\color{BrickRed} R(x)}$ | ${\color{NavyBlue} C(x)}$ | $(R-C)(x)$ |
    | --- | --- | --- | --- |
    | $-6$ | $90$ | $0$ | $0$ |
    | $-3$ | $225$ | $30$ | $195$ |
    | $0$ | $350$ | $60$ | $300$ |
    | $3$ | $405$ | $90$ | $315$ |
    | $6$ | $360$ | $120$ | $240$ |
    | $9$ | $225$ | $150$ | $75$ |
    | $12$ | $0$ | $180$ | $-180$ |
    | $15$ |   | $210$ |   |

    We will connect these points to help illustrate the relationship.

    ![Graph of R and C with connected data points.](../../../assets/cemc/advanced-functions-and-pre-calculus/904c10e3-revenue_cost_profit_3.png)

    Now, profit is monetary gain; it is the difference between revenue and cost. Thus, profit, $P(x)$, is given by $R(x) - C(x)$. To obtain the graph of $P(x)$, we subtract the $y$-values of $C (x)$ from the corresponding $y$-values of $R(x)$ for values of $x$ in the domain of both $R$ and $C$. We must therefore work with $x$ values between $-6$ and $12$.

    ![Graph of R minus C with connected data points.](../../../assets/cemc/advanced-functions-and-pre-calculus/62f6b868-revenue_cost_profit_5.png)

    The profit function is quadratic since it is the difference of the revenue function, which is quadratic, and the cost function, which is linear.

    To complete the graph, we should identify the zeros and the vertex. The zeros occur when $R(x) - C(x) = 0$. That is, when $R(x) = C(x)$. These points are called break-even points since the revenue generated from sales equals the cost (profit is zero). One zero occurs at $x = -6$ and the second occurs at $x = 10$, where $R(x)$ and $C(x)$ intersect again.

    This can be verified using the equations:

    $$
    \begin{align*} R(10) &= -5(10)^2 + 30(10) + 360 = 160 \\ C(10) &= 10(10) + 60 = 160 \\ R(10) - C(10) &= 0 \end{align*}
    $$

    $R(10)$ and $C(10)$ both equal $160$. Thus, $P(10) = 0$. We place this zero on the graph.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/a1d958ed-revenue_cost_profit_7.png)

    The vertex occurs along the axis of symmetry, midway between the two zeros. Thus, the vertex occurs at $x = \dfrac{-6 + 10}{2} = 2$. Substituting this value into the revenue and cost functions, we determine that the revenue is $\$400$ and the cost is $\$80$; so the profit (the difference between the revenue and cost) is $\$320$.

    $$
    \begin{align*} R(2) &= -5(2)^2 + 30(2) + 360 = 400 \\ C(2) &= 10(2) + 60 = 80 \\ R(2) - C(2) &= 320 \end{align*}
    $$

    Therefore, $P(2) = 320$, so the vertex is $(2, 320)$.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/d9f0e880-revenue_cost_profit_8.png)

    The profit function is increasing when $-6 \leq x \lt 2$ and decreasing when $2 \lt x \leq 12$.

    A maximum profit of $\$320$ can be achieved with two $\$1$ decreases in the selling price of the cake. That is, when the cakes are sold for $\$10$:

    $$
    \text{Selling Price per Cake} = 12 - x = 12 - 2 = 10
    $$

    Since $x$ is an integer, the graph of $P(x)$ consists of a set of non-connected points (as was the case for $R(x)$ and $C(x)$).

    ![Graph of P with additional data points.](../../../assets/cemc/advanced-functions-and-pre-calculus/6b2932ee-revenue_cost_profit_9.png)

    We will connect the points to provide a better visual.

    ![](../../../assets/cemc/advanced-functions-and-pre-calculus/975cb9c8-revenue_cost_profit_10.png)

    The domain of $P(x)$ is the set of all values in the domain of both $R(x)$ and $C(x)$. Therefore, the domain is given by

    $$
    \{x \mid -6 \leq x \leq 12,\ x \in \mathbb{Z} \}
    $$

#### Example 2—Part D

Determine the equation of the profit function. Use this equation to verify the graph of the profit function that was produced in part C.

??? success "Solution"

    Since $\text{Profit } = \text{ Revenue } - \text{ Cost}$, the equation of the profit function is given by $(R-C)(x)$.

    Thus,

    $$
    \begin{align*} P(x) &= (R - C)(x) \\ &= (-5x^2 + 30x + 360) - (10x + 60) \\ P(x) &= -5x^2 + 20x + 300 \end{align*}
    $$

    By setting $P(x) = 0$ and factoring, we can verify that the zeros of the function occur at $-6$ and $10$.

    $$
    \begin{align*} 0 &= -5x^2 + 20x + 300 \\ 0 &= -5(x^2 - 4x - 60) \\ 0 &= -5(x + 6)(x - 10) \\ \end{align*}
    $$

    Therefore, $x = -6$ or $x=10$.

    By completing the square of $P(x) = -5x^2 + 20x + 300$, we can show the vertex is a maximum at $(2, 320)$.

    Let's review the steps for completing the square. First, factor the coefficient of the $x^2$ term (i.e., $-5$), from the $x^2$ and $x$ terms in the expression:

    $$
    P(x)=-5(x^2-4x)+300
    $$

    To create a perfect square with the corresponding factor $x^2-4x$, we must add $4$. This value can be determined by taking half of the coefficient of $x$ (i.e., $-4$), and squaring. Half of $-4$ is $-2$, and $(-2)^2$ is $4$.

    $$
    P(x)=-5(x^2-4x+4)-4(-5)+300
    $$

    By adding $4$ to the expression in the bracket, we have actually added $4$ times $-5$ because of the coefficient $-5$ in front of the bracket. To balance, we must subtract $4$ times $-5$.

    Simplifying, we obtain the following:

    $$
    P(x)=-5(x-2)^2+320
    $$

    Using this form of the equation, we see that the graph of $P(x)$ can be obtained by

    <!-- -->

    -   reflecting the graph of $y = x^2$ in the $x$-axis,
    -   applying a vertical stretch about the $x$-axis by a factor of $5$, and
    -   translating the graph right $2$ units and up $320$ units.

    Thus confirming the graph of the profit function we obtained in part C using the graphs of the revenue and cost functions.

    ![Graph of P of x = negative 5 times x minus 2 to the exponent 2 plus 320.](../../../assets/cemc/advanced-functions-and-pre-calculus/7742db00-revenue_cost_profit_n.png)

### Summary

Two functions can be combined by addition or subtraction to create a new function. In this module, we have identified many relationships that exist between a sum or difference function and its component functions. Understanding the behaviour of the component functions helps us to identify the properties and sketch the graphs of these often more complex combined functions.

Take a moment now to review some of the key ideas presented in this module and summarised here. We will continue in this unit to increase our knowledge of functions by considering other ways functions can be combined.

<!-- -->

-   The sum of two functions $f$ and $g$ is a function defined by $(f + g)(x) = f(x) + g(x)$.

-   The difference of two functions $f$ and $g$ is a function defined by $(f - g)(x) = f(x) - g(x)$.

-   The domain of the sum or difference function is the set of all real numbers in the domain of both $f$ and $g$.

-   The graph of $f + g$ can be obtained from the graphs of $f$ and $g$ by adding corresponding $y$-coordinates for values of $x$ in the domain of both $f$ and $g$.

-   The graph of $f - g$ can be obtained from the graphs of $f$ and $g$ by subtracting the $y$-coordinates of $g$ from the corresponding $y$-coordinates of $f$ for values of $x$ in the domain of both $f$ and $g$.

-   The behaviour of the graph of each (non-zero) function $f$ and $g$ will, in some way, influence the behaviour of the graph of $f + g$ and $f - g$.

-   The graph of $f - g$ is the reflection of the graph of $g - f$ in the $x$-axis.

-   For non-zero functions, we have the following:

    <!-- -->

    -   The sum or difference of two even functions is an even function.
    -   The sum or difference of two odd functions is an odd function.
    -   The sum or difference of an even and odd function is a function that is neither even nor odd.

### Check Your Understanding D

#### Question—Version 01

Identify the component functions $f$ and $g$ from the graph of $(f-g)(x)$.

![A graph described in detail in the image description.](../../../assets/cemc/advanced-functions-and-pre-calculus/c37635a1-of-sadf-05a-question-graph.png)

**Image description:** The function $(f-g)(x)$ is a function that enters the graph at approximately the point $(0,5)$,

<!-- -->

1.  then decreases, where it starts to curve up at approximately $(1,-1.1)$,
2.  then increases, until it starts to curve down at approximately $(1.8, 0)$,
3.  then decreases, until it starts to curve up at approximately $(3.1,-2.5)$,
4.  then increases, until it starts to curve down at approximately $(4,-1)$,
5.  then decreases, until it starts to curve up at approximately $(5, -3.6)$,
6.  then increases, until it starts to curve down at approximately $(6, -1.6)$
7.  then the function decreases and leaves the graph at approximately $(7,-3.9)$.

<!-- -->

a.  $f(x)=\cos(\pi x)$
b.  $f(x)=\dfrac{1}{x}$
c.  $f(x)=x$
d.  $f(x)=\sqrt{x}$

<!-- -->

i.  $g(x)=\sin(\pi x)$
ii. $g(x)=x^{2}$
iii. $g(x)=2^{x}$
iv. $g(x)=\log_{2}(x)$
v.  $g(x)=|x|$

#### Answer—Version 01

a\. $f(x) = \cos(\pi x)$ and iv. $g(x)=\log_{2}(x)$

$(f-g)(x) = \cos(\pi x)-\log_{2}(x)$

#### Feedback—Version 01

The behaviour of each component function $f$ and $g$ will have some effect on the behaviour of the combined function $f-g$.

For any given value of $x$ in the domain of $f$ and $g$, the corresponding $y$-coordinate on the difference function, $f-g$, can be obtained by subtracting the corresponding $y$-coordinates of $f$ and $g$. With this in mind, identifying the range of $f-g$ will help to eliminate certain functions from the list of possible functions for $f$ and $g$.

The domain of the difference function, $f-g$, may provides a clue. Its domain is the intersection of the domains of $f$ and $g$.

The difference of two even functions is an even function. The difference of two odd functions is an odd function. The difference of an even and odd function is a function that is neither even nor odd (unless one the the functions is the zero function).

The component functions are $\cos (\pi x)$ and $\log_{2}(x)$. These will produce the given graph of the function $\cos(\pi x)-\log_{2}(x)$.

![A graph described in detail in the image description.](../../../assets/cemc/advanced-functions-and-pre-calculus/bdbafaf6-of-sadf-05a-feedback-graph.png)

**Image description:** The graph shows the function $(f-g)(x)$ in a solid blue line, described in the previous image description. The function $f(x) = \cos(\pi x)$ is depicted as a red dashed line on the graph. The function $g(x)= \log_{2}(x)$ depicted as a dotted purple line on the graph.

## Investigation

See the investigation in the side navigation.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 2: Check Your Understanding A | Question 02—Version 01 |
| Lesson Part 2: Check Your Understanding B | Question 03—Version 01 |
| Lesson Part 3: Check Your Understanding C | Question 04—Version 01 |
| Lesson Part 4: Check Your Understanding D | Question 05—Version 01 |

## Review

### Question 01—Version 01

Given $(-4,2)$ and $(-2,9)$ are two points of $f$ and $(-4,0)$ and $(-2,12)$ are two points on $g$, determine the coordinates of the corresponding points $f-g$.

#### Answer—Version 01

$(-4,2)$ and $(-2,-3)$

#### Feedback—Version 01

For any given value of $x$ in the domain of both $f$ and $g$, the corresponding $y$-coordinate on the difference function, $(f-g)(x)$, can be obtained by subtracting the corresponding $y$-coordinates of $f(x)$ and $g(x)$.

If $(-4,2)$ is on $f$ and $(-4,0)$ is on $g$, then $(-4,2-0)=(-4,2)$ is on $f-g$.

If $(-2,9)$ is on $f$ and $(-2,12)$ is on $g$, then $(-2,9-12)=(-2,-3)$ is on $f-g$.

Thus, the two corresponding points on $f-g$ are $(-4,2)$ and $(-2,-3)$.

### Question 01—Version 02

Given $(4,-1)$ and $(5,8)$ are two points of $f$ and $(4,-3)$ and $(5,-1)$ are two points on $g$, determine the coordinates of the corresponding points $f+g$.

#### Answer—Version 02

$(4,-4)$ and $(5,7)$

#### Feedback—Version 02

For any given value of $x$ in the domain of both $f$ and $g$, the corresponding $y$-coordinate on the sum function, $(f+g)(x)$, can be obtained by adding the corresponding $y$-coordinates of $f(x)$ and $g(x)$.

If $(4,-1)$ is on $f$ and $(4,-3)$ is on $g$, then $(4,-1+(-3))=(4,-4)$ is on $f+g$.

If $(5,8)$ is on $f$ and $(5,-1)$ is on $g$, then $(5, 8+(-1))=(5,7)$ is on $f+g$.

Thus, the two corresponding points on $f+g$ are $(4,-4)$ and $(5,7)$.

### Question 02—Version 01

Given $f(x)=3\cos{\left(\dfrac{1}{2}\pi x\right)}$ and given $g(x)=-2\sin{\left(\dfrac{1}{2}\pi x\right)}$, evaluate $(f+g)(4)$.

#### Answer—Version 01

$(f+g)(4) = 3$

#### Feedback—Version 01

For $f(x)=3\cos{\left(\dfrac{1}{2}\pi x\right)}$ and $g(x)=-2\sin{\left(\dfrac{1}{2}\pi x\right)}$,

$f(x)= 3\cos{\left(\dfrac{1}{2}\pi x\right)} = 3$

$g(x) = -2\sin{\left(\dfrac{1}{2}\pi x\right)} = 0$

Thus, $(f+g)(4)=f(4)+g(4)=3+0=3$.

Alternatively, determine $(f+g)(x)$ first.

$\begin{aligned} (f+g)(x)&=f(x)+g(x) \\ &=3 \cos\left(\dfrac{1}{2}\pi x\right) + \left(-2 \sin\left(\dfrac{1}{2}\pi x\right)\right) \end{aligned}$

So,

$\begin{aligned} (f+g)(4)&= 3 \cos\left(\dfrac{1}{2}\pi (4)\right) + \left(-2 \sin\left(\dfrac{1}{2}\pi (4)\right)\right) \\ &= 3+0 \\ &= 3 \end{aligned}$

### Question 02—Version 02

Given $f(x)=2\log_{2}(x-5)$ and given $g(x)=2|x+5|+1$, evaluate $(f-g)(7)$.

#### Answer—Version 02

$(f-g)(7) = -23$

#### Feedback—Version 02

For $f(x)=2\log_{2}(x-5)$ and $g(x)=2|x+5|+1$,

$f(7)=2\log_{2}((7)-5) = 2$

$g(7)=2|(7)+5|+1 = 25$

Thus, $(f-g)(7) = f(7) - g(7) = 2 - 25 = -23$.

Alternatively, determine $(f-g)(x)$ first.

$\begin{aligned} (f-g)(x)&=f(x)-g(x) \\ &=2\log_{2}(x-5)-(2|x+5|+1) \end{aligned}$

So,

$\begin{aligned} (f-g)(7)&= 2\log_{2}((7)-5)-(2|(7)+5|+1)\\ &= 2-25 \\ &= -23 \end{aligned}$

### Question 03—Version 01

Given $f(x)=-\sin(x)+3$ and $g(x) = \log_{2}(x+2)$, identify the domain of $f+g$.

<!-- -->

a.  $\{x|x\le -2, x \in \mathbb{R}\}$
b.  $\{x|x\ne k\pi, k \in \mathbb{Z}, x \in \mathbb{R}\}$
c.  $\{x|x\gt -2, x \in \mathbb{R}\}$
d.  $\{x|x\ge -2, x \in \mathbb{R}\}$
e.  $\{x|x\lt -2, x \in \mathbb{R}\}$
f.  $\{x|x\gt 0, x \in \mathbb{R}\}$
g.  $x \in \mathbb{R}$

#### Answer—Version 01

c\. $\{x|x\gt -2, x \in \mathbb{R}\}$

#### Feedback—Version 01

For the functions $f$ and $g$, the domain of the sum function, $f+g$, is the set of all real numbers that are in the domains of both $f$ and $g$.

<!-- -->

-   The domain of $f(x) = -\sin(x)+3$ is the set of all real numbers.
-   The domain of $g(x)= \log_{2} (x+2)$ is the set of all real numbers such that $x\gt -2$.
-   The domain of the sum of the two functions, $f(x)+g(x)$, is the intersection of those two domains.

Thus, the domain of $f(x)+g(x)$ is $\{x|x\gt -2, x \in \mathbb{R}\}$.

### Question 03—Version 02

Given $f(x)=-|x|-3$ and $g(x) = \cos(x)$, identify the domain of $f-g$.

<!-- -->

a.  $\{x|x\gt 0, x \in \mathbb{R}\}$
b.  $\{x|x\gt -3, x \in \mathbb{R}\}$
c.  $\{x|x\ne k\pi, k \in \mathbb{Z}, x \in \mathbb{R}\}$
d.  $\{x|x\ne -3, x \in \mathbb{R}\}$
e.  $\{x|x\ne 0, x \in \mathbb{R}\}$
f.  $\{x|x\ne \dfrac{1}{2}\pi + k\pi, k \in \mathbb{Z}, x \in \mathbb{R}\}$
g.  $x \in \mathbb{R}$

#### Answer—Version 02

g\. $x \in \mathbb{R}$

#### Feedback—Version 02

For the functions $f$ and $g$, the domain of the difference function, $f-g$, is the set of all real numbers that are in the domains of both $f$ and $g$.

<!-- -->

-   The domain of $f(x)=-|x|-3$ is the set of all real numbers.
-   The domain of $g(x) = \cos(x)$ is the set of all real numbers.
-   The domain of the difference of the two functions, $f(x)-g(x)$, is the intersection of those two domains.

Thus, the domain of $f(x)-g(x)$ is $x \in \mathbb{R}$.

### Question 03—Version 03

Given $f(x)=-2\sin(x)$ and $g(x) = \sqrt{x-3}$, identify the domain of $f+g$.

<!-- -->

a.  $\{x|x\gt 3, x \in \mathbb{R}\}$
b.  $\{x|x\gt 0, x \in \mathbb{R}\}$
c.  $\{x|x\lt 3, x \in \mathbb{R}\}$
d.  $\{x|x\ne k\pi, k \in \mathbb{Z}, x \in \mathbb{R}\}$
e.  $\{x|x\ge 3, x \in \mathbb{R}\}$
f.  $\{x|x\le 3, x \in \mathbb{R}\}$
g.  $x \in \mathbb{R}$

#### Answer—Version 03

e\. $\{x|x\ge 3, x \in \mathbb{R}\}$

#### Feedback—Version 03

For the functions $f$ and $g$, the domain of the difference function, $f-g$, is the set of all real numbers that are in the domains of both $f$ and $g$.

<!-- -->

-   The domain of $f(x)=-2\sin(x)$ is the set of all real numbers.
-   The domain of $g(x) = \sqrt{x-3}$ is the set of all real numbers such that $x\ge3$.
-   The domain of the difference of the two functions, $f(x)-g(x)$, is the intersection of those two domains.

Thus, the domain of $f(x)-g(x)$ is $\{x|x\ge 3, x \in \mathbb{R}\}$.

### Question 04—Version 01

Given $f(x)=2x$ and $g(x) = 1$, determine if $y= (f-g)(x)$ is an even function, an odd function or neither.

#### Answer—Version 01

$y= (f-g)(x)$ is neither an even or odd function.

#### Feedback—Version 01

For non-zero functions $f$ and $g$:

<!-- -->

-   The sum or difference of two even functions is an even function.
-   The sum or difference between two odd functions is an odd function.
-   The sum or difference of an even and odd function is a function that is neither even nor odd.

$f(x) = 2x$ is symmetric about the origin so $f(x)$ is an odd function. That is $f(-x)=-f(x)$.

$g(x)=1$ is symmetric about the $y$-axis so $g(x)$ is an even function. That is, $g(-x) = g(x)$.

Algebraically we can argue,

$(f-g)(-x)=f(-x)-g(-x)=-f(x)-g(x) \ne (f-g)(x) \text{ or } -(f-g)(x)$

Thus, $f-g$ is neither an even nor odd function.

### Question 04—Version 02

Given $f(x)=-2x^{3}+2x$ and $g(x) = -x^{3}$, determine if $y= (f+g)(x)$ is an even function, an odd function or neither.

#### Answer—Version 02

$y= (f+g)(x)$ is an odd function.

#### Feedback—Version 02

For non-zero functions $f$ and $g$:

<!-- -->

-   The sum or difference of two even functions is an even function.
-   The sum or difference between two odd functions is an odd function.
-   The sum or difference of an even and odd function is a function that is neither even nor odd.

$f(x)=-2x^{3}+2x$ is symmetric about the origin so $f(x)$ is an odd function. That is $f(-x)=-f(x)$.

$g(x) = -x^{3}$ is symmetric about the origin so $f(x)$ is an odd function. That is, $g(-x) = -g(x)$.

Algebraically we can argue,

$(f+g)(-x)=f(-x)+g(-x)=-f(x)-g(x) = -(f+g)(x)$

Thus, $f+g$ is an odd function.

### Question 04—Version 03

Given $f(x)=-2\csc(x)$ and $g(x) = 3x^{3}$, determine if $y= (f+g)(x)$ is an even function, an odd function or neither.

#### Answer—Version 03

$y= (f+g)(x)$ is an odd function.

#### Feedback—Version 03

For non-zero functions $f$ and $g$:

<!-- -->

-   The sum or difference of two even functions is an even function.
-   The sum or difference between two odd functions is an odd function.
-   The sum or difference of an even and odd function is a function that is neither even nor odd.

$f(x)=-2\csc(x)$ is symmetric about the origin so $f(x)$ is an odd function. That is $f(-x)=-f(x)$.

$g(x) = 3x^{3}$ is symmetric about the origin so $f(x)$ is an odd function. That is, $g(-x) = -g(x)$.

Algebraically we can argue,

$(f+g)(-x)=f(-x)+g(-x)=-f(x)-g(x) = -(f+g)(x)$

Thus, $f+g$ is an odd function.

### Question 04—Version 04

Given $f(x)=2|x|+1$ and $g(x) = 3\sec(x)$, determine if $y= (f-g)(x)$ is an even function, an odd function or neither.

#### Answer—Version 04

$y= (f-g)(x)$ is an even function.

#### Feedback—Version 04

For non-zero functions $f$ and $g$:

<!-- -->

-   The sum or difference of two even functions is an even function.
-   The sum or difference between two odd functions is an odd function.
-   The sum or difference of an even and odd function is a function that is neither even nor odd.

$f(x)=2|x|+1$ is symmetric about the $y$-axis so $g(x)$ is an even function. That is $f(-x)=f(x)$.

$g(x) = 3\sec(x)$ is symmetric about the $y$-axis so $g(x)$ is an even function. That is, $g(-x) = g(x)$.

Algebraically we can argue,

$(f-g)(-x)=f(-x)-g(-x)=f(x)-g(x) = (f-g)(x)$

Thus, $f-g$ is an even function.

### Question 05—Version 01

Identify the component functions $f$ and $g$ from the graph of $(f-g)(x)$.

![A graph described in detail in the image description.](../../../assets/cemc/advanced-functions-and-pre-calculus/c37635a1-of-sadf-05a-question-graph.png)

**Image description:** The function $(f-g)(x)$ is a function that enters the graph at approximately the point $(0,5)$,

<!-- -->

1.  then decreases, where it starts to curve up at approximately $(1,-1.1)$,
2.  then increases, until it starts to curve down at approximately $(1.8, 0)$,
3.  then decreases, until it starts to curve up at approximately $(3.1,-2.5)$,
4.  then increases, until it starts to curve down at approximately $(4,-1)$,
5.  then decreases, until it starts to curve up at approximately $(5, -3.6)$,
6.  then increases, until it starts to curve down at approximately $(6, -1.6)$
7.  then the function decreases and leaves the graph at approximately $(7,-3.9)$.

<!-- -->

a.  $f(x)=\cos(\pi x)$
b.  $f(x)=\dfrac{1}{x}$
c.  $f(x)=x$
d.  $f(x)=\sqrt{x}$

<!-- -->

i.  $g(x)=\sin(\pi x)$
ii. $g(x)=x^{2}$
iii. $g(x)=2^{x}$
iv. $g(x)=\log_{2}(x)$
v.  $g(x)=|x|$

#### Answer—Version 01

a\. $f(x) = \cos(\pi x)$ and iv. $g(x)=\log_{2}(x)$

$(f-g)(x) = \cos(\pi x)-\log_{2}(x)$

#### Feedback—Version 01

The behaviour of each component function $f$ and $g$ will have some effect on the behaviour of the combined function $f-g$.

For any given value of $x$ in the domain of $f$ and $g$, the corresponding $y$-coordinate on the difference function, $f-g$, can be obtained by subtracting the corresponding $y$-coordinates of $f$ and $g$. With this in mind, identifying the range of $f-g$ will help to eliminate certain functions from the list of possible functions for $f$ and $g$.

The domain of the difference function, $f-g$, may provides a clue. Its domain is the intersection of the domains of $f$ and $g$.

The difference of two even functions is an even function. The difference of two odd functions is an odd function. The difference of an even and odd function is a function that is neither even nor odd (unless one the the functions is the zero function).

The component functions are $\cos (\pi x)$ and $\log_{2}(x)$. These will produce the given graph of the function $\cos(\pi x)-\log_{2}(x)$.

![A graph described in detail in the image description.](../../../assets/cemc/advanced-functions-and-pre-calculus/bdbafaf6-of-sadf-05a-feedback-graph.png)

**Image description:** The graph shows the function $(f-g)(x)$ in a solid blue line, described in the previous image description. The function $f(x) = \cos(\pi x)$ is depicted as a red dashed line on the graph. The function $g(x)= \log_{2}(x)$ depicted as a dotted purple line on the graph.

### Question 05—Version 02

Identify the component functions $f$ and $g$ from the graph of $(f+g)(x)$.

![A graph described in detail in the image description.](../../../assets/cemc/advanced-functions-and-pre-calculus/d43f83c9-OF-SDF-05b-question-graph.png)

**Image description:** The function $(f+g)(x)$ is a function that enters the graph at approximately the point $(-4.75,-5)$,

<!-- -->

1.  then increases, where it starts to curve down at approximately $(-1,-2)$,
2.  then decreases, as it approaches the $y$-axis from the left,
3.  then leaves the graph at approximately $(-0.25, -5)$,
4.  then enters the graph from the right side of the $y$-axis at $(0.25, 5)$,
5.  then decreases, until it starts to curve up at approximately $(0.75,2)$,
6.  then the function increases and leaves the graph at approximately $(4.75, 5)$.

<!-- -->

a.  $f(x)=|x|$
b.  $f(x)=\cos(\pi x)$
c.  $f(x)=\sin(\pi x)$
d.  $f(x)=\dfrac{1}{x}$

<!-- -->

i.  $g(x)=2^{x}$
ii. $g(x)=\log_{2}(x)$
iii. $g(x)=\sqrt{x}$
iv. $g(x)=x$
v.  $g(x)=x^{2}$

#### Answer—Version 02

d\. $f(x)=\dfrac{1}{x}$ and iv. $g(x)=x$

$(f+g)(x) = \dfrac{1}{x}+x$

#### Feedback—Version 02

The behaviour of each component function $f$ and $g$ will have some effect on the behaviour of the combined function $f+g$.

For any given value of $x$ in the domain of $f$ and $g$, the corresponding $y$-coordinate on the sum function, $f+g$, can be obtained by adding the corresponding $y$-coordinates of $f$ and $g$. With this in mind, identifying the range of $f+g$ will help to eliminate certain functions from the list of possible functions for $f$ and $g$.

The domain of the sum function, $f+g$, may provides a clue. Its domain is the intersection of the domains of $f$ and $g$.

The sum of two even functions is an even function. The sum of two odd functions is an odd function. The sum of an even and odd function is a function that is neither even nor odd (unless one the the functions is the zero function).

The component functions are $\dfrac{1}{x}$ and $x$. These will produce the given graph of the function $\dfrac{1}{x}+x$.

![A graph described in detail in the image description.](../../../assets/cemc/advanced-functions-and-pre-calculus/a4072f77-OF-SDF-05b-feedback-graph.png)

**Image description:** The graph shows the function $(f+g)(x)$ in a solid blue line, described in the previous image description. The function $f(x)=\dfrac{1}{x}$ is depicted as a red dashed line on the graph. The function $g(x)=x$ depicted as a dotted purple line on the graph.

## 05.

<div class="applet" style="aspect-ratio: 800 / 500"><iframe src="https://www.geogebra.org/material/iframe/id/ftrefggr#/width/800/height/500/border/ffffff/sfsb/true/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/ftrefggr)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/ftrefggr#](https://ggbm.at/ftrefggr)</small>

## Exercises

1.  Given $f = \{ (-3, 40), (-2, 25), (-1, 14), (0, 7), (1, 4), (2, 5), (3, 7) \}$ and $g = \{ (-1, 4), (0, 5), (1, 6), (2, 1), (3, -16), (4, -51) \}$:

    <!-- -->

    a.  State the domain of $f$.
    b.  State the domain of $g$.
    c.  State the domain of $f + g$.
    d.  List the ordered pairs of $f - g$.

2.  Given the graphs of $y = f(x)$ and $y = g(x)$: ![f through (-4,1),(-1,1),(1,3),(3,3),(4,1),(6,1); g through (-4,2),(0,2),(3,-1),(6,-1); both piecewise linear](../../../assets/cemc/advanced-functions-and-pre-calculus/1bb30b3f-exercise2.png)

    <!-- -->

    a.  Draw the graph of $y = (f + g)(x)$. State the domain and range.
    b.  Draw the graph of $y = (g - f)(x)$. State the domain and range.
    c.  Identify the interval(s) in which $(f + g)(x)$ is increasing, and the interval(s) in which it is decreasing.
    d.  Identify the interval(s) in which $(g - f)(x)$ is increasing, and the interval(s) in which it is decreasing.

3.  Consider the functions $f(x) = \dfrac{1}{x - 3}$ and $g(x) = \frac{1}{2}x - 1$.

    <!-- -->

    a.  Graph both functions on the same axes. State the domain of each function.
    b.  Using the graphs of $f$ and $g$, sketch the graphs of $f + g$ and $f - g$. State the domain of each function.
    c.  Describe how the graph of each component function, $f$ and $g$, influences the graphs of $f + g$ and $f - g$.
    d.  State the equations of the asymptotes (vertical, horizontal, or oblique) of $f + g$ and $f - g$.
    e.  Determine the equations of the functions $f + g$ and $f - g$, in simplest form.

4.  Using the definitions of an even and an odd function, algebraically show that the following statements are true for any two non-zero functions $f(x)$ and $g(x)$.

    <!-- -->

    a.  If $f(x)$ and $g(x)$ are both even functions, then $(f + g)(x)$ and $(f - g)(x)$ are both even functions.
    b.  If $f(x)$ and $g(x)$ are both odd functions, then $(f + g)(x)$ and $(f - g)(x)$ are both odd functions.
    c.  If $f(x)$ is an even function and $g(x)$ is an odd function, then $(f + g)(x)$ and $(f - g)(x)$ are neither even nor odd.

5.  Given the following functions:

    $f(x) = \sqrt{16 - x^2}$

    $g(x) = 2^x$

    $h(x) = \frac{1}{3}x - 2$

    $j(x) = \dfrac{1}{x}$

    $k(x) = \log_2{(x + 5)}$

    $m(x) = 3\sin{(x)} + 2$

    $n(x) = \left\lvert x \right\rvert + 4$

    $p(x) = 2x^2 - 4$

    $q(x) = x^3 - 6x$

    $r(x) = x^3 + 1$

    $s(x) = \dfrac{2}{x - 5}$

    $t(x) = \dfrac{-3}{\sqrt{x - 2}}$

    <!-- -->

    a.  Identify all even functions.

    b.  Identify all odd functions.

    c.  Classify each of the following functions as even, odd, or neither.

        <!-- -->

        i.  $(q - j)(x)$
        ii. $(f + r)(x)$
        iii. $(n + p)(x)$

    d.  State the domain of each of the following functions.

        <!-- -->

        i.  $(h - f)(x)$
        ii. $(s + t)(x)$
        iii. $(k - j)(x)$

    e.  Find $(j + k)(3)$ and $(n - p)(-3)$.

    f.  Sketch the graph of $y = (f + h)(x)$. Verify your graph using graphing technology.

    g.  Sketch the graph of $y = (n - k)(x)$. Verify your graph using graphing technology.

6.  If $f(x) = ax^2 + ax - 1$, $g(x) = bx^2 + 3x - 5$ and $(f - g)(x) = 4x^2 - ax + c$, determine the values of $a$, $b$, and $c$.

7.  Given $f(x) = \sec{(x)}$, $g(x) = \csc{(x)}$, and $h(x) = f(x) + g(x)$

    <!-- -->

    a.  Identify the functions as even, odd, or neither.
    b.  Sketch the graphs of $y = f(x)$, $y = g(x)$, and $y = h(x)$ in the restricted domain $0 \leq x \leq 2\pi$. Identify any vertical asymptotes.

8.  Consider $f(x)$ and $g(x)$ each defined by one of the equations below.

    $y = \sin{(x)}$

    $y = \cos{(x)}$

    $y = x$

    $y = x^2$

    $y = x^3$

    $y = 2^x$

    $y = \log{(x)}$

    $y = \dfrac{1}{x}$

    $y = \left\lvert x \right\rvert$

    $y = \log{\left(x^2\right)}$

    $y = \sqrt{x}$

    $y = 2^{-x}$

    $y = \sqrt{144 - x^2}$

    Determine the sum function $\left( y = f(x) + g(x) \right)$ or difference function $\big( y = f(x) - g(x)$ or $y = g(x) - f(x) \big)$ that was used to graph each of the following. Give reasons for your answer. For the functions listed above, consider which functions are even, which are odd, the domains, and the end behaviours $(x \to \pm \infty)$ of the graphs of the functions.

    <!-- -->

    a.  ![Wavy line decreasing from top left to bottom right, passes through origin](../../../assets/cemc/advanced-functions-and-pre-calculus/6482519e-exercise8-a.png)
    b.  ![Vertical asymptote at x = 0; y to negative infinity as x goes to plus minus infinity; negative for x less than 0](../../../assets/cemc/advanced-functions-and-pre-calculus/75906789-exercise8-b.png)
    c.  ![y goes to infinity as x goes to negative infinity; resembles periodic function for x greater than 0](../../../assets/cemc/advanced-functions-and-pre-calculus/2514523b-exercise8-c.png)
    d.  ![Vertical asymptote at x=0, even, negative on all x, resembles quadratic as x goes to plus minus infinity](../../../assets/cemc/advanced-functions-and-pre-calculus/f12d7532-exercise8-d.png)
    e.  ![range from 1 to 13, domain -12 to 12, resembles arc with wavy lines](../../../assets/cemc/advanced-functions-and-pre-calculus/7e7b31b3-exercise8-e.png)

9.  Given that $f(x) = \left\lvert x + 2 \right\rvert$, $g(x) = \left\lvert x - 3 \right\rvert$, and $h(x) = (f + g)(x)$

    <!-- -->

    a.  Draw the graphs of $y = f(x)$, $y = g(x)$, and $y = h(x)$ on the same grid.

    b.  The function $f(x)$, written in piecewise form, is given by

        $$
        f(x) = \begin{cases} -x - 2 & x \lt - 2 \\ x + 2 & x \geq -2 \end{cases}
        $$

        Write $g(x)$ and $h(x)$ in piecewise form.

10. ![Periodic piecewise linear function through (-2,0),(-1,-2),(0,0),(1,2),(2,0), in order](../../../assets/cemc/advanced-functions-and-pre-calculus/8decba25-exercise10.png) The function $f(x)$ has period $4$. The graph of one period of $y = f(x)$ is shown. Sketch the graph of $y = \frac{1}{2} \left[ f(x - 1) + f(x + 3) \right]$ for $-2 \leq x \leq 2$.

??? success "Answers"

    1.  <!-- -->

        a.  $\{-3, -2, -1, 0, 1, 2, 3\}$
        b.  $\{-1, 0, 1, 2, 3, 4\}$
        c.  $\{-1, 0, 1, 2, 3\}$
        d.  $f-g = \{(-1,10), (0,2), (1,-2), (2,4), (3,23)\}$

    2.  <!-- -->

        a.  Domain: $\{ x \mid -3 \leq x \leq 6, x\in R\}$, Range: $\{ y \mid 0 \leq y \leq 4, y\in R\}$\
            ![Graph of f+g: (-3,3), (-2,3), (-1,3), (0,4), (1,4), (2,3), (3,2), (4,0), (5,0), (6,0)](../../../assets/cemc/advanced-functions-and-pre-calculus/e059386f-answer-solution2a.png)
        b.  Domain: $\{ x \mid -3 \leq x \leq 6, x\in R\}$, Range: $\{ y \mid -1 \leq y \leq 4, y\in R\}$\
            ![Graph of g-f: (-3,-1), (-2,-1), (-1,-1), (0,0), (1,2), (2,3), (3,4), (4,2), (5,2), (6,2)](../../../assets/cemc/advanced-functions-and-pre-calculus/f3e5050c-answer-solution2b.png)
        c.  Increasing:$-1 \lt x \lt 0$; Decreasing: $1 \lt x \lt 4$
        d.  Increasing:$-1 \lt x \lt 3$; Decreasing: $3 \lt x \lt 4$

    3.  <!-- -->

        a.  Domain of $f(x): \{ x \mid x \neq 3, x\in R\}$, Domain of $g(x):\{ x \mid x\in R\}$\
            ![Graph of f(x)=1/(x-3) and g(x)=1/2x-1](../../../assets/cemc/advanced-functions-and-pre-calculus/bd1a7146-answer3a.png)

        b.  Domain of $(f+g)(x)$ and $(f-g)(x)$: $\{ x \mid x \neq 3, x\in R\}$

            ![Graph of f, g and (f+g)(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/b2beb14c-answer3b-p.png)

            ![Graph of f, g and (f-g)(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/cd76c12a-answer3b-s.png)

        c.  Some influencing behaviours include: $f(x)$ has a vertical asymptote at $x=3$, $(f+g)(x)$ and $(f-g)(x)$ both have a vertical asymptote at $x=3$, and as $x \rightarrow \pm \infty$, $f(x) \rightarrow 0$, so $(f+g)(x) \rightarrow g(x)$ and $(f-g)(x) \rightarrow -g(x)$.

        d.  Asymptotes for$(f+g)(x)$: $x=3$, $y=\frac{1}{2}x-1$

            Asymptotes for$(f-g)(x)$: $x=3$, $y=-\frac{1}{2}x+1$

        e.  $(f+g)(x)=\dfrac{x^2-5x+8}{2x-6}$, $(f-g)(x)=\dfrac{-x^2+5x-4}{2x-6}$

    4.  See solutions.

    5.  <!-- -->

        a.  $f(x), n(x), p(x)$

        b.  $j(x), q(x), r(x)$

        c.  <!-- -->

            i.  odd
            ii. neither
            iii. even

        d.  <!-- -->

            i.  $\{ x \mid -4 \leq x \leq 4, x\in \mathbb{R} \}$
            ii. $\{ x \mid x \gt 2, x \neq 5, x\in \mathbb{R} \}$
            iii. $\{ x \mid x \gt -5, x \neq 0, x\in \mathbb{R} \}$

        e.  $(j+k)(3)=\frac{10}{3}, (n-p)(-3)=-7$

        f.  ![Graph of (f+h)(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/c2cba5e8-answer5f.png)

        g.  ![Graph of (f+h)(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/27691254-answer5g.png)

    6.  $a=\frac{3}{2}, b=-\frac{5}{2}, c=4$

    7.  <!-- -->

        a.  $f(x)$ even, $g(x)$ odd, $h(x)$ neither even nor odd.
        b.  Vertical asymptotes in the domain $0 \leq x \leq 2\pi$ are $x=0, x=\frac{\pi}{2}, x= \pi, x=\frac{3\pi}{2}, x=2\pi$.\
            ![Graph of (f+h)(x)](../../../assets/cemc/advanced-functions-and-pre-calculus/7da70c46-answer7b.png)

    8.  <!-- -->

        a.  $y=\sin(x)-x$
        b.  $y=\frac{1}{x}-\left\lvert x \right\rvert$
        c.  $y=2^{-x}+\cos(x)$
        d.  $y=\log (x^2) - x^2$
        e.  $y=\sqrt{144-x^2} + \cos(x)$

    9.  <!-- -->

        a.  ![Graph of f, g and h](../../../assets/cemc/advanced-functions-and-pre-calculus/4d5f29af-answer9a.png)

        b.  &nbsp;

            $$
            g(x) = \begin{cases} -x + 3 & x \lt 3 \\ x - 3 & x \geq 3 \end{cases}
            $$

            $$
            h(x) = \begin{cases} -2x + 1 & x \lt -2 \\ 5 & -2 \leq x \lt 3 \\ 2x -1 & x \geq 3 \end{cases}
            $$

    10. ![](../../../assets/cemc/advanced-functions-and-pre-calculus/60498ca2-answer-solution10.png)

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  ![Graph of f+g](../../../assets/cemc/advanced-functions-and-pre-calculus/e059386f-answer-solution2a.png) Points on $f + g$ can be obtained by adding the corresponding $y$-coordinates of $f$ and $g$ for values of $x$ in the domain of both $f$ and $g$.

            |   |   |   |   |
            | --- | --- | --- | --- |
            | $x$ | $f(x)$ | $g(x)$ | $(f + g)(x)$ |
            | $-4$ | $2$ | $-$ | $-$ |
            | $-3$ | $2$ | $1$ | $3$ |
            | $-2$ | $2$ | $1$ | $3$ |
            | $-1$ | $2$ | $1$ | $3$ |
            | $0$ | $2$ | $2$ | $4$ |
            | $1$ | $1$ | $3$ | $4$ |
            | $2$ | $0$ | $3$ | $3$ |
            | $3$ | $-1$ | $3$ | $2$ |
            | $4$ | $-1$ | $1$ | $0$ |
            | $5$ | $-1$ | $1$ | $0$ |
            | $6$ | $-1$ | $1$ | $0$ |

        b.  ![Graph of g-f](../../../assets/cemc/advanced-functions-and-pre-calculus/f3e5050c-answer-solution2b.png) Points on $g - f$ can be obtained by subtracting the $y$-coordinate of $f$ from the corresponding $y$-coordinate of $g$, for values of $x$ in the domain of both $f$ and $g$.

            |   |   |   |   |
            | --- | --- | --- | --- |
            | $x$ | $f(x)$ | $g(x)$ | $(g - f)(x)$ |
            | $-4$ | $2$ | $-$ | $-$ |
            | $-3$ | $2$ | $1$ | $-1$ |
            | $-2$ | $2$ | $1$ | $-1$ |
            | $-1$ | $2$ | $1$ | $-1$ |
            | $0$ | $2$ | $2$ | $0$ |
            | $1$ | $1$ | $3$ | $2$ |
            | $2$ | $0$ | $3$ | $3$ |
            | $3$ | $-1$ | $3$ | $4$ |
            | $4$ | $-1$ | $1$ | $2$ |
            | $5$ | $-1$ | $1$ | $2$ |
            | $6$ | $-1$ | $1$ | $2$ |

        c.  From the graph, we see that the intervals where $(f + g)(x)$ is increasing occur when the graph is moving up and to the right. This occurs over the interval $-1 \lt x \lt 0$.

            The intervals where $(f + g)(x)$ is decreasing occur when the graph is moving down and to the right. This occurs over the interval $1 \lt x \lt 4$.

        d.  From the graph, we see that the intervals where $(g - f)(x)$ is increasing occur when the graph is moving up and to the right. This occurs over the interval $-1 \lt x \lt 3$.

            The intervals where $(g - f)(x)$ is decreasing occur when the graph is moving down and to the right. This occurs over the interval $3 \lt x \lt 4$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  If both $f(x)$ and $g(x)$ are even functions, then $f(-x) = f(x)$ and $g(-x) = g(x)$. Now,

            $$
            \begin{align*} (f + g)(-x) &= f(-x) + g(-x) \\ &= f(x) + g(x) \\ &= (f + g)(x) \end{align*}
            $$

            and

            $$
            \begin{align*} (f - g)(-x) &= f(-x) - g(-x) \\ &= f(x) - g(x) \\ &= (f - g)(x) \end{align*}
            $$

            so both $f + g$ and $f - g$ are even functions.

        b.  If both $f(x)$ and $g(x)$ are odd functions, then $f(-x) = -f(x)$ and $g(-x) = -g(x)$. Now,

            $$
            \begin{align*} (f + g)(-x) &= f(-x) + g(-x) \\ &= -f(x) + \left(-g(x)\right) \\ &= -f(x) - g(x) \\ &= -\left[f(x) + g(x) \right] \\ &= -\left[ (f + g)(x) \right] \end{align*}
            $$

            and

            $$
            \begin{align*} (f - g)(-x) &= f(-x) - g(-x) \\ &= -f(x) - \left(-g(x)\right) \\ &= -f(x) + g(x) \\ &= -\left[f(x) - g(x) \right] \\ &= -\left[ (f - g)(x) \right] \end{align*}
            $$

            so both $f + g$ and $f - g$ are odd functions.

        c.  If $f(x)$ is even, then $f(-x) = f(x)$ and if $g(x)$ is odd, then $g(-x) = -g(x)$. Now,

            $$
            \begin{align*} (f + g)(-x) &= f(-x) + g(-x) \\ &= f(x) + \left(-g(x)\right) \\ &= f(x) - g(x) \end{align*}
            $$

            This does not equal $(f + g)(x) = f(x) + g(x)$ unless $-g(x) = g(x)$ for all $x$, which would mean $g(x) = 0$, a contradiction. This also does not equal $-(f + g)(x) = -f(x) - g(x)$ unless $-f(x) = f(x)$ for all $x$, which would mean $f(x) = 0$, a contradiction. Therefore, $(f + g)(x)$ is neither even nor odd.

            Similarly,

            $$
            \begin{align*} (f - g)(-x) &= f(-x) - g(-x) \\ &= f(x) - \left(-g(x)\right) \\ &= f(x) + g(x) \end{align*}
            $$

            This does not equal $(f - g)(x) = f(x) - g(x)$ unless $-g(x) = g(x)$ for all $x$, which would mean $g(x) = 0$, a contradiction. This also does not equal $-(f - g)(x) = -f(x) + g(x)$ unless $-f(x) = f(x)$ for all $x$, which would mean $f(x) = 0$, a contradiction. Therefore, $(f - g)(x)$ is neither even nor odd.

    5.  There is no solution provided for this question.

    6.  Since $(f - g)(x) = f(x) - g(x)$, then

        $$
        \begin{align*} 4x^2 - ax + c &= (ax^2 + ax - 1) - (bx^2 + 3x - 5) \\ 4x^2 - ax + c &= ax^2 + ax - 1 - bx^2 - 3x + 5 \\ 4x^2 - ax + c &= (a - b)x^2 + (a - 3)x + 4 \\ \end{align*}
        $$

        For this equation to be true for all real values of $x$ then

        $$
        \begin{align} 4 &= a - b \\ -a &= a - 3 \\ c &= 4 \end{align}
        $$

        From $(3)$, $c = 4$. From $(2)$, $-a = a - 3$ so $2a = 3$ and $a = \frac{3}{2}$. Substituting this result into $(1)$, $b = \frac{3}{2} - 4 = -\frac{5}{2}$.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The function is odd so it must be a combination of two odd functions from the set $\{ y=\sin{(x)}, y=x, y=x^3, y=\frac{1}{x} \}$.

            The domain of the function is $\{ x \mid x \in \mathbb{R} \}$ and it appears to be somewhat periodic, with $y \to -\infty$ as $x \to \infty$ and $y \to \infty$ as $x \to -\infty$.

            Putting these facts together we see that the function is $y = \sin{(x)} - x$.

        b.  The function has a vertical asymptote at $x = 0$.

            The end behaviour of the graph resembles that of $y = -\left\lvert x \right\rvert$.

            Putting these facts together we see that the function is $y = \frac{1}{x} - \left\lvert x \right\rvert$.

        c.  As $x \to \infty$ the graph acts like a periodic function; as $x \to -\infty$ the graph acts like $y = 2^{-x}$.

            The $y$-intercept is $2$; note that $2^0 = 1$ and $\cos{(0)} = 1$.

            Putting these facts together we see that the function is $y = 2^{-x} + \cos{(x)}$.

        d.  The function is even so it must be a combination of two even functions from the set $\{ y=\cos{(x)}, y=x^2, y=\left\lvert x \right\rvert, y=\log{\left( x^2 \right)}, y=\sqrt{144 - x^2} \}$.

            The end behaviour of the graph resembles that of $y = -x^2$.

            The function has a vertical asymptote at $x = 0$ like that of $y=\log{\left( x^2 \right)}$.

            Putting these facts together we see that the function is $y = \log{\left( x^2 \right)} - x^2$.

        e.  The function has a restricted domain of $-12 \leq x \leq 12$, so it must involve $y=\sqrt{144 - x^2}$.

            The function is even so it must be a combination of two even functions from the set $\{ y=\cos{(x)}, y=x^2, y=\left\lvert x \right\rvert, y=\log{\left( x^2 \right)}, y=\sqrt{144 - x^2} \}$.

            The function exhibits some periodic nature, so it will involve $y=\cos{\left( x \right)}$.

            Putting these facts together we see that the function is $y = \sqrt{144 - x^2} + \cos{\left( x \right)}$.

    9.  There is no solution provided for this question.

    10. **Solution 1**

        Using a table of values,

        |   |   |   |   |   |
        | --- | --- | --- | --- | --- |
        | $x$ | $f(x)$ | $f(x - 1)$ | $f(x + 3)$ | $\tfrac{1}{2} \left[ f(x - 1) + f(x + 3) \right]$ |
        | $-2$ | $0$ | $2$ | $2$ | $2$ |
        | $-1$ | $-2$ | $0$ | $0$ | $0$ |
        | $0$ | $0$ | $-2$ | $-2$ | $-2$ |
        | $1$ | $2$ | $0$ | $0$ | $0$ |
        | $2$ | $0$ | $2$ | $2$ | $2$ |

        **Solution 2**

        Alternatively, since $f(x)$ has period $4$, $f(x + 3) = f(x - 1 + 4) = f(x - 1)$. Thus,

        $$
        y = \tfrac{1}{2} \left[ f(x - 1) + f(x + 3) \right] = \tfrac{1}{2} \left[ f(x - 1) + f(x - 1) \right] = f(x - 1)
        $$

        Therefore, the required graph is that of $y = f(x - 1)$, which can be obtained by translating the given graph $1$ unit to the right.
