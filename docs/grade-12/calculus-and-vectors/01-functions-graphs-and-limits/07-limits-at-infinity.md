---
title: "Limits at Infinity"
source: "https://courseware.cemc.uwaterloo.ca/11/19/assignments/64"
course: "Calculus and Vectors"
---

# Limits at Infinity

## Lesson Part 1

### Evaluating Limits of Convergent Sequences

A sequence is a function whose domain is the set of positive integers $n=1,2,3,\ldots$.

The values or individual terms of a sequence are generally denoted by a subscript of $n$ on $t$. In other words, we use $t_n$ rather than $f(n)$.

For example, the list of all positive odd numbers forms the sequence $1,3,5,7,\ldots$.

This sequence could be represented algebraically by two different formulas:

$$
t_n=t_{n-1}+2 \text{ where } t_1=1
$$

This recursive formula tells us that we just need to add $2$ to the previous term in order to get the term we are trying to calculate. For instance, if the first term is one, then to get term two, we take term one and add $2$. So to calculate the $n^{th}$ term, we take the $n - 1$ term, in other words, the term coming previous to the $n^{th}$ term and add $2$. Try this now for the list of positive odd numbers in the above sequence.

$$
\begin{align*} t_n&=1+2(n-1) \\ &=2n-1 \text{ for } n=1,2,3,\ldots \end{align*}
$$

We could also use an arithmetic formula to define the sequence. Here the $n^{th}$ term is calculated by taking $1$ and adding $2$ times the quantity of $n - 1$. Here again, $n$ is the term number of the sequence. So if we wanted the fourth term, we substitute $4$ in for the value of $n$, and simplify this expression.

If we continue this sequence of numbers, would this sequence approach a single value?

In other words, as $n$ becomes very, very large, meaning as $n \to +\infty$ does $t_n$ approach a limit? Remember, a limit is an approached value. As $n$ increases, we see that $t_n$ becomes arbitrarily large in value.

Therefore, as $n \rightarrow + \infty$, $t_n \rightarrow + \infty$. This means that as $n$ approaches positive infinity, the $n^{th}$ term approaches positive infinity.

We could use limits to write this as

$$
\lim_{n \to +\infty} (2n-1) \to +\infty
$$

The quantity $2n - 1$ is a simplified version of the arithmetic formula we saw above. Notice how we did not use an equal sign between the limit and positive infinity. Again, infinity is not a value we can equal, but is a value that we can approach.

<!-- -->

1.  Recursive Formula
2.  Arithmetic Formula

## Lesson Part 2

### Examples

#### Example 1—Part A

Consider the sequence defined by $t_n=\dfrac{1}{n^2+4}$.

List the first five terms of this sequence.

??? success "Solution"

    The first five terms of the sequence are

    <!-- -->

    -   $t_1=\dfrac{1}{1^2+4}=\dfrac{1}{5}$
    -   $t_2=\dfrac{1}{2^2+4}=\dfrac{1}{8}$
    -   $t_3=\dfrac{1}{3^2+4}=\dfrac{1}{13}$
    -   $t_4=\dfrac{1}{4^2+4}=\dfrac{1}{20}$
    -   $t_5=\dfrac{1}{5^2+4}=\dfrac{1}{29}$

    We were able to calculate these values by simply substituting $1$ in for $n$ to find term one, $2$ in for $n$ to find term two, etc.

#### Example 1—Part B

Consider the sequence defined by $t_n=\dfrac{1}{n^2+4}$.

Evaluate $t_{10}$, $t_{100}$, and $t_{1000}$. Express your answers as fractions and as decimals.

??? success "Solution"

    To find the $10^{th}$ term, we simply need to substitute $n = 10$ into our formula for the sequence and we get

    $$
    t_{10} = \dfrac{1}{10^2+4}=\dfrac{1}{104} \approx 0.0096
    $$

    When we evaluate the $100^{th}$ term, we see that we arrive at

    $$
    t_{100} = \dfrac{1}{100^2+4}=\dfrac{1}{10\ 004} \approx 0.00009996
    $$

    This $1000^{th}$ term looks similar to the $100^{th}$ and $10^{th}$ term. In this case, we have

    $$
    t_{1000} =\dfrac{1}{1000^2+4}=\dfrac{1}{1\ 000\ 004} \approx 0.000000999996
    $$

    What can you predict about the term value as $n$ gets larger and larger and larger?

#### Example 1—Part C

Using your answers from part b, predict the value of $\displaystyle\lim_{n \to \infty} \dfrac{1}{n^2+4}$.

??? success "Solution"

    In this example, we see that as $n \to \infty$, the sequence $t_n$ appears to approach the single value $0$.

    So if we were asked to evaluate the limit as $n$ approaches infinity, we can justify saying that $\displaystyle\lim_{n \to \infty}\dfrac{1}{n^2+4}=0$ by noting that we can make $\dfrac{1}{n^2+4}$ as near as we like to $0$ by making $n$ sufficiently large.

    I like to use this story in my class when I'm trying to explain this point. If you had a birthday party and you had one cake at your birthday party and we invited a very large crowd to come to your birthday, and every person at your party was given the same amount of cake, how much cake would each person get?

    Well, if an entire stadium of people showed up to your birthday party and you only had one cake, the guests at your party would essentially receive no cake. The amount they would receive would be very, very small. Your guests would probably say that they received no cake at your party.

    Sequences that approach a single finite value are called convergent. Because as $n$ grows very, very large, the term value of the sequence approaches a particular value. In this case, it's approaching $0$.

#### Example 2—Part A

Let's now try another example. I'll let you try this example on your own and then we'll take up its solution.

Consider the sequence defined by $t_n=\dfrac{n-3}{n}$.

List the first five terms of this sequence.

??? success "Solution"

    The first five terms of the sequence are

    <!-- -->

    -   $t_1=\dfrac{1-3}{1}=-2$
    -   $t_1=\dfrac{2-3}{2}=-\dfrac{1}{2}$
    -   $t_1=\dfrac{3-3}{3}=0$
    -   $t_1=\dfrac{4-3}{4}=\dfrac{1}{4}$
    -   $t_1=\dfrac{5-3}{5}=\dfrac{2}{5}$

    It is not obvious by looking at the first five terms of the sequence whether this sequence will be convergent or not.

#### Example 2—Part B

Consider the sequence defined by $t_n=\dfrac{n-3}{n}$.

Evaluate $t_{10}$, $t_{100}$ and $t_{1000}$. Express your answers as fractions and as decimals.

??? success "Solution"

    If we look at larger values, the $10^{th}$ term, the $100^{th}$ term, or the thousandth term, we start to see a pattern in the sequence.

    $$
    t_{10} = \dfrac{10-3}{10}=\dfrac{7}{10} = 0.7
    $$

    $$
    t_{100} = \dfrac{100-3}{100}=\dfrac{97}{100} = 0.97
    $$

    $$
    t_{1000}=\dfrac{1000-3}{1000}=\dfrac{997}{1000} = 0.997
    $$

#### Example 2—Part C

Using your answers from part b, predict the value of $\displaystyle\lim_{n \to \infty} \dfrac{n-3}{n}$.

??? success "Solution"

    Thus, it appears as though $\displaystyle\lim_{n \to \infty}\dfrac{n-3}{n}$ is approaching the value $1$.

    To understand why this occurs, let's rewrite the expression $\dfrac{n-3}{n}=1-\dfrac{3}{n}$. As $n$ grows in size and becomes larger and larger, $3$ divided by a very large number is roughly $0$. Since $\displaystyle\lim_{n \to \infty}\dfrac{3}{n}=0$, essentially, we have $1 - \displaystyle\lim_{n \to \infty}\dfrac{3}{n} = 1 - 0$, and so the sequence $t_n$ has limit $1$.

#### Example 3—Part A

Not all sequences are convergent. I'd like you to try the following example. Again, you're going to list the first five terms of the sequence. Then I would like you to graph these values.

Consider the sequence defined by $t_n=\left(\dfrac{1-n}{n}\right)^n$.

List the first five terms of this sequence.

??? success "Solution"

    The first five terms of the sequence are

    <!-- -->

    -   $t_1=\left(\dfrac{1-1}{1}\right)^1=0$
    -   $t_2=\left(\dfrac{1-2}{2}\right)^2=\dfrac{1}{4}$
    -   $t_3=\left(\dfrac{1-3}{3}\right)^3=-\dfrac{8}{27}$
    -   $t_4=\left(\dfrac{1-4}{4}\right)^4=\dfrac{81}{256}$
    -   $t_5=\left(\dfrac{1-5}{5}\right)^5=-\dfrac{1024}{3125}$

#### Example 3—Part B

Graph these values from part a.

??? success "Solution"

    ![A graph of the first nince values in the sequence tn. The values alternate between positive and negative.](../../../assets/cemc/calculus-and-vectors/0a390aca-example3.png)

    When we graph these nine values, we see two parts of the graph emerging. We see a part of the graph that has positive values of $y$, and we see a part of the graph with negative values of $y$. Each time we go up a term number, we switch from a positive term value to a negative term value. This continues to oscillate back and forth as $n$ becomes larger and larger. In this case, we are not approaching a single value.

#### Example 3—Part C

Using your answers from part b, predict the value of $\displaystyle\lim_{n \to \infty} \left(\dfrac{1-n}{n}\right)^n$.

??? success "Solution"

    As we see from the graph, the values of this sequence alternate between positive values and negative values.

    This sequence is not approaching a single finite value as $n \to \infty$.

    Since a single value is not approached, we say that the limit does not exist and that the sequence is divergent. So,

    $$
    \lim_{n \to \infty} \left(\frac{1-n}{n}\right)^n \text{ does not exist.}
    $$

## Lesson Part 3

### Connecting Limits at Infinity with Horizontal Asymptotes

Limits at infinity have very important real life applications, especially when we're talking about curve sketching.

Horizontal asymptotes affect the end behaviour of a graph.

The end behaviour can be studied by considering very large positive and negative values of $x$ and their corresponding value of $f(x)$.

As we consider larger and larger positive values of $x$, we say that $x$ approaches positive $\infty$, denoted as $x \to +\infty$.

As we consider larger and larger negative values of $x$, we say that $x$ approaches negative $\infty$, denoted as $x \to -\infty$.

#### Example 4

Let's consider the graph of the function $f(x)=\dfrac{4x^2-1}{x^2+1}$.

![This graph has a minimum at the point (0,-1) and approaches y = 4 from below as x approaches positive and negative infinity.](../../../assets/cemc/calculus-and-vectors/5ea09f82-example4.png)

We see that as $x \to +\infty$, and as $x \to -\infty$, $f(x) \to 4$. This is sort of similar to what we've seen in sequences.

How can we use the algebraic representation of the function to determine this horizontal asymptote?

??? success "Solution"

    Well, remember when we were talking about sequences and we had the value $1$ divided by a very large value of $n$? We notice that the value of this quotient approaches $0$.

    Consider $\displaystyle\lim_{x \to \infty}\dfrac{1}{x^n}$ for any positive number $n$.

    As $x \to \infty$, the denominator here gets very, very large so $\dfrac{1}{x^n} \to 0$.

    This is a very special limit, which we will use to determine horizontal asymptotes.

    To find the horizontal asymptote of $f(x)=\dfrac{4x^2-1}{x^2+1}$, if we were to simply think of directly substituting infinity into the numerator and denominator, we would have an expression involving infinity in both, which doesn't allow us to make many conclusions. Instead begin by identifying the highest power of $x$ within this function and divide each term by this power.

    Why are we going to do this? Well, once you divide each term in the numerator and each term in the denominator by that highest power of $x$ and then simplify each of those individual fractions, you will see the idea of a constant divided by a power of $x$, which we know the value is essentially $0$. We can then evaluate this expression.

    I'll show you what I mean by this by actually revealing to you the algebra. Ok, so we're asked to find the limit as $x$ approaches infinity for the expression $f(x)=\dfrac{4x^2-1}{x^2+1}$. Begin by identifying the highest power of $x$ you see in the rational function. In this case, it's $x^2$.

    Now, let's divide each term in the numerator and each term in the denominator by $x^2$.

    $$
    \lim_{x \to \infty}\frac{4x^2-1}{x^2+1}=\lim_{x \to \infty}\left ( \frac{4x^2-1}{x^2+1}\right ) \left ( \dfrac{\frac{1}{x^2}}{\frac{1}{x^2}} \right )=\lim_{x \to \infty}\frac{\frac{4x^2}{x^2}-\frac{1}{x^2}}{\frac{x^2}{x^2}+\frac{1}{x^2}}
    $$

    Now, simplify each term. Once we have simplified, we now have

    $$
    \lim_{x \to \infty}\frac{4-\frac{1}{x^2}}{1+\frac{1}{x^2}} (\text{for } x \neq 0)
    $$

    Well, in our explorations of limits, we know that $\dfrac{1}{x^2}$ is essentially $0$ when $x$ approaches infinity since $\displaystyle\lim_{x \to \infty}\dfrac{1}{x^n}=0$.

    Substitute $0$ for each of these terms and evaluate the limit.

    $$
    \lim_{x\to \infty} \dfrac{4-\frac{1}{x^2}}{1+\frac{1}{x^2}} = \frac{4-0}{1+0}=4
    $$

    This is a new method for finding the horizontal asymptote of a rational function. Note that since $f(x)=\dfrac{4x^2-1}{x^2+1}$ is an even function, the limit is the same whether $x \to +\infty$ or $x \to -\infty$, so $y=4$ is a horizontal asymptote in both cases. However, this is not always the case.

### Check Your Understanding A

#### Question

Find the horizontal asymptote for $f(x)=\dfrac{-2 x^2+1}{-3 x^5+2 x^3}$.

??? success "Answer"

    $y = 0$

    **Feedback**

    A function $f(x)$ has a horizontal asymptote if the limit of $f(x)$ as $x$ approaches positive or negative infinity is a finite value.

    So we consider the following limits:

    $\displaystyle \lim _{x \rightarrow \infty} f(x)$ and $\displaystyle \lim _{x \rightarrow-\infty} f(x)$

    To evaluate these limits, we start by identifying the highest power of $x$ appearing in the expression $\dfrac{-2 x^2+1}{-3 x^5+2 x^3}$, and then dividing each term by this power.

    The result is $\dfrac{-\dfrac{2}{x^3}+\dfrac{1}{x^5}}{-3+\dfrac{2}{x^2}}$.

    Since $\displaystyle \lim _{x \rightarrow \infty} \dfrac{1}{x^n}=0$ for any $n$, we can evaluate the limit as follows:

    $\begin{aligned} \displaystyle \lim_{x \rightarrow \infty} \dfrac{-2 x^2+1}{-3 x^5+2 x^3} &= \displaystyle \lim_{x \rightarrow \infty} \dfrac{-\dfrac{2}{x^3}+\dfrac{1}{x^5}}{-3+\dfrac{2}{x^2}} \\ &=\dfrac{0+0}{-3+0} \\ &=0 \end{aligned}$

    The computation for $x \rightarrow-\infty$ is similar.

    Therefore the horizontal asymptote is the line $y=0$.

#### Example 5

Consider the graph of the function $f(x)=2^{-x}+\dfrac{x-1}{x+2}$. A portion of its graph is shown. In this case, I'm not actually going to ask you to work through this example, we are just going to consider some of the properties of the function.

![](../../../assets/cemc/calculus-and-vectors/f709cf97-example5.png)

**Image Description:**

A graph of $f(x)=2^{-x}+\dfrac{x-1}{x+2}$ is shown. The graph contains a horizontal asymptote at $y = 1$, and a vertical asymptote at $x = -2$. As $x$ approaches positive infinity, $f$ of $x$ approaches the horizontal asymptote from below. As $x$ approaches negative infinity, $f$ of $x$ approaches positive infinity.

Now since we can only see a finite portion of the graph, we cannot be sure of the limits as $x$ approaches positive or negative infinity simply by looking at the graph. But it turns out that the end behavior of this function is exactly what is suggested in this graph. We note the following properties of the function $f(x)$ (that are suggested by the given graph and can be verified algebraically):

As $x\to \infty$, $f(x) \to 1$.

Therefore, $f(x)$ has a horizontal asymptote at $y = 1$. However, as $x \to -\infty$, $f(x) \to \infty$.

Therefore, $f(x)$ does not have a horizontal asymptote in the other direction.

It is not necessary that a function approach the same value as $x$ approaches positive infinity and as $x$ approaches negative infinity. Sometimes the limit as $x$ approaches positive infinity is not equal to the limit as $x$ approaches negative infinity. It depends on the function. In other words, a horizonal asymptote does not need to occur in both directions. That is, $f(x)$ does not necessarily approach a horizontal asympotote as $x\to +\infty$ **and** as $x\to -\infty$.

#### Challenge Problem

*Try this on your own and then click play to see the solution.*\
A rational function has a horizontal asymptote at $y=\dfrac{1}{2}$ and the degree of its numerator and denominator is greater than or equal to $1$. Determine a possible equation for this function.

??? success "Solution"

    In order for a rational function to have a non-zero horizontal asymptote, the degree of the numerator must be equal to the degree of the denominator.

    Then, the rational function will have a horizontal asymptote at $y=\dfrac{a}{b}$, where $a$ and $b$ are the coefficients of the highest degree term in the numerator and denominator, respectively.

    For the function to have a horizontal asymptote at $y=\dfrac{1}{2}$, the ratio of the leading coefficient of the numerator to the leading coefficient of the denominator must be $\dfrac{1}{2}$.

    One such function that satisfies these conditions is $y=\dfrac{x+1}{2x}$.

### Check Your Understanding B

#### Question

Evaluate the given limits at infinity. Enter exact answers or enter "DNE" if the limit does not exist (including if it approaches positive or negative infinity)

<!-- -->

a.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{x^2+4}{3 x^4-2 x^3}$
b.  $\displaystyle \lim_{x \rightarrow-\infty} \dfrac{x^2+4}{3 x^4-2 x^3}$

??? success "Answer"

    <!-- -->

    a.  $0$
    b.  $0$

    **Feedback**

    We start by identifying the highest power of $x$ appearing in the expression $\dfrac{x^2+4}{3 x^4-2 x^3}$, and then dividing each term by this power.

    The result is $\displaystyle \dfrac{\dfrac{1}{x^2}+\dfrac{4}{x^4}}{3-\dfrac{2}{x}}$.

    Since $\displaystyle \lim_{x \rightarrow \infty} \dfrac{1}{x^n} = 0$ for any $n \gt 0$, we can evaluate the limit as follows:

    $\begin{aligned} \lim _{x \rightarrow \infty} \dfrac{x^2+4}{3 x^4-2 x^3} &= \lim _{x \rightarrow \infty} \dfrac{\dfrac{1}{x^2} + \dfrac{4}{x^4}}{3-\dfrac{2}{x}} \\ &=\dfrac{0+0}{3+0} \\ &=0 \end{aligned}$

    The computation for $x \rightarrow -\infty$ is similar.

## Question Mapping

*This lesson also includes interactive questions located in the Review section of the lesson navigation. An alternative format for each question can be found in the Review section below. Note that some of the questions in the Review section also appear in the Lesson Parts as outlined in the following table.*

| Lesson Question | Review Question |
| --- | --- |
| Lesson Part 3: Check Your Understanding A | Question 05 |
| Lesson Part 3: Check Your Understanding B | Question 04—Version 1 |

## Review

### Question 01—Version 1

Consider the sequence $a_n = \dfrac{(-1)^{(n-1)}}{5^n}$.

Which of the following lists the first three terms of the given sequence?

<!-- -->

a.  $1$, $-\dfrac{2}{5}$, $-\dfrac{1}{25}$
b.  $\dfrac{1}{5}$, $-\dfrac{1}{25}$, $\dfrac{1}{125}$
c.  $1$, $\dfrac{5}{4}$, $\dfrac{15}{13}$
d.  $1$, $\dfrac{25}{17}$, $\dfrac{25}{13}$
e.  $\dfrac{5}{3}$, $-\dfrac{2}{5}$, $\dfrac{6}{7}$

#### Answer—Version 1

<!-- -->

b.  $\dfrac{1}{5}$, $-\dfrac{1}{25}$, $\dfrac{1}{125}$

#### Feedback—Version 1

To find the first three terms of the sequence, substitute $n = 1, 2, 3$ into the expression and simplify the fractions.

### Question 01—Version 2

Consider the sequence $a_n = 2\dfrac{n}{n^2+2}$.

Which of the following lists the first three terms of the given sequence?

<!-- -->

a.  $\dfrac{2}{3}$, $\dfrac{2}{3}$, $\dfrac{6}{11}$
b.  $\dfrac{1}{2}$, $-\dfrac{1}{4}$, $\dfrac{1}{8}$
c.  $\dfrac{2}{3}$, $\dfrac{4}{5}$, $\dfrac{8}{9}$
d.  $\dfrac{2}{3}$, $-1$, $\dfrac{6}{11}$
e.  $\dfrac{2}{3}$, $\dfrac{4}{5}$, $\dfrac{2}{3}$

#### Answer—Version 2

<!-- -->

a.  $\dfrac{2}{3}$, $\dfrac{2}{3}$, $\dfrac{6}{11}$

#### Feedback—Version 2

To find the first three terms of the sequence, substitute $n = 1, 2, 3$ into the expression and simplify the fractions.

### Question 02

Predict the limit of the given sequence.

$-2, 0, -1, -\dfrac{1}{2}, 0, -\dfrac{1}{4}, 0, -\dfrac{1}{8}, 0, -\dfrac{1}{16}, \dots$

??? success "Answer"

    The terms are approaching the value $0$.

    **Feedback**

    Consider the following plot of the values in this sequence.

    ![A graph with the points (2, 0), (3, negative 1), (4,0), (5, negative 0.5), (6,0), (7, negative 0.25), (8,0), (9, negative 0.125), (10,0), (11, negative 0.0625).](../../../assets/cemc/calculus-and-vectors/de365f7e-2-solution.png)

    We see that the terms are approaching the value $0$.

### Question 03—Version 1

Which of the following is a graph of the sequence $a_n = 1 + \left(-\dfrac{1}{3}\right)^n$?

<!-- -->

a.  ![The graph of the sequence a underscore n is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/87be2025-3a-question-option1.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 0.667\right)$, $\left(2, 1.167\right)$, $\left(3, 0.889\right)$, $\left(4, 1.167\right)$, $\left(5, 1.2\right)$, $\left(6, 1.3\right)$, $\left(7, 1.3\right)$, $\left(8, 1.2\right)$, $\left(9, 1.1\right)$, and $\left(10, 1\right)$.

<!-- -->

b.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/5c2fd514-3a-question-option2.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 0.667\right)$, $\left(2, 1.167\right)$, $\left(3, 0.889\right)$, $\left(4, 1.167\right)$, $\left(5, 1.2\right)$, $\left(6, 1.3\right)$, $\left(7, 1.4\right)$, $\left(8, 1.5\right)$, $\left(9, 1.6\right)$, and $\left(10, 1.7\right)$.

<!-- -->

c.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/03aeece2-3a-question-option3.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 1.167\right)$, $\left(2, 0.889\right)$, $\left(3, 1.063\right)$, $\left(4, 0.96\right)$, $\left(5, 1.028\right)$, $\left(6, 0.98\right)$, $\left(7, 1.016\right)$, $\left(8, 0.988\right)$, $\left(9, 1.01\right)$, and $\left(10, 0.992\right)$.

<!-- -->

d.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/15e0eae8-3a-question-option4.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 0.667\right)$, $\left(2, 1.167\right)$, $\left(3, 0.889\right)$, $\left(4, 1.0625\right)$, $\left(5, 0.96\right)$, $\left(6, 1.028\right)$, $\left(7, 0.98\right)$, $\left(8, 1.016\right)$, $\left(9, 0.988\right)$, and $\left(10, 1.01\right)$.

#### Answer—Version 1

<!-- -->

d.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/15e0eae8-3a-question-option4.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 0.667\right)$, $\left(2, 1.111\right)$, $\left(3, 0.963\right)$, $\left(4, 1.012\right)$, $\left(5, 0.996\right)$, $\left(6, 1.001\right)$, $\left(7, 1.000\right)$, $\left(8, 1.000\right)$, $\left(9, 1.000\right)$, and $\left(10, 1.000\right)$.

#### Feedback—Version 1

By substituting the values of $n = 1 \dots 10$ into $a_n$ we get the following approximate table of values.

| $a_1$ | $a_2$ | $a_3$ | $a_4$ | $a_5$ | $a_6$ | $a_7$ | $a_8$ | $a_9$ | $a_{10}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $0.667$ | $1.111$ | $0.963$ | $1.012$ | $0.996$ | $1.001$ | $1.000$ | $1.000$ | $1.000$ | $1.000$ |

This table of values matches graph d.

### Question 03—Version 2

Which of the following is a graph of the sequence $a_n = 2 + \dfrac{(-1)^n}{n}$?

<!-- -->

a.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/79256f6b-3b-question-option1.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 1\right)$, $\left(2, 2.5\right)$, $\left(3, 1.667\right)$, $\left(4, 2.25\right)$, $\left(5, 1.8\right)$, $\left(6, 2.167\right)$, $\left(7, 1.857\right)$, $\left(8, 2.125\right)$, $\left(9, 1.889\right)$, and $\left(10, 2.1\right)$.

<!-- -->

b.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/4538c25f-3b-question-option2.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 2.5\right)$, $\left(2, 1.667\right)$, $\left(3, 2.25\right)$, $\left(4, 1.8\right)$, $\left(5, 2.167\right)$, $\left(6, 1.857\right)$, $\left(7, 2.13\right)$, $\left(8, 1.889\right)$, $\left(9, 1.9\right)$, and $\left(10, 1.727\right)$.

<!-- -->

c.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/e3172e57-3b-question-option3.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 1\right)$, $\left(2, 2.5\right)$, $\left(3, 1.667\right)$, $\left(4, 2.45\right)$, $\left(5, 2.2\right)$, $\left(6, 3.8\right)$, $\left(7, 2.4\right)$, $\left(8, 2.6\right)$, $\left(9, 2.1\right)$, and $\left(10, 2.15\right)$.

<!-- -->

d.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/18ee13a3-3b-question-option4.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 1\right)$, $\left(2, 2.5\right)$, $\left(3, 1.667\right)$, $\left(4, 2.4\right)$, $\left(5, 2\right)$, $\left(6, 2.45\right)$, $\left(7, 2.25\right)$, $\left(8, 2.6\right)$, $\left(9, 2.5\right)$, and $\left(10, 2.8\right)$.

#### Answer—Version 2

<!-- -->

a.  ![The graph of the sequence mathan/mathmathan/math/mathmathan/math/math/mathmathan/math/math/math/mathmathan/math/math/math/math/mathmathan/math/math/math/math/math/mathmathan/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/mathmathan/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math/math is explained in the following image description.](../../../assets/cemc/calculus-and-vectors/79256f6b-3b-question-option1.png)

**Image Description:** A graph with $n$ on the $x$-axis and $a_n$ on the $y$-axis. The points shown are approximately $\left(1, 1\right)$, $\left(2, 2.5\right)$, $\left(3, 1.667\right)$, $\left(4, 2.25\right)$, $\left(5, 1.8\right)$, $\left(6, 2.167\right)$, $\left(7, 1.857\right)$, $\left(8, 2.125\right)$, $\left(9, 1.889\right)$, and $\left(10, 2.1\right)$.

#### Feedback—Version 2

By substituting the values of $n = 1 \dots 10$ into $a_n$ we get the following approximate table of values.

| $a_1$ | $a_2$ | $a_3$ | $a_4$ | $a_5$ | $a_6$ | $a_7$ | $a_8$ | $a_9$ | $a_{10}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1.000$ | $2.500$ | $1.667$ | $2.250$ | $1.800$ | $2.167$ | $1.857$ | $2.125$ | $1.889$ | $2.100$ |

This table of values matches graph a.

### Question 04—Version 1

Evaluate the given limits at infinity.

<!-- -->

a.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{x^2+4}{3 x^4-2 x^3}$
b.  $\displaystyle \lim_{x \rightarrow-\infty} \dfrac{x^2+4}{3 x^4-2 x^3}$

#### Answer—Version 1

<!-- -->

a.  $0$
b.  $0$

#### Feedback—Version 1

We start by identifying the highest power of $x$ appearing in the expression $\dfrac{x^2+4}{3 x^4-2 x^3}$, and then dividing each term by this power.

The result is $\displaystyle \dfrac{\dfrac{1}{x^2}+\dfrac{4}{x^4}}{3-\dfrac{2}{x}}$.

Since $\displaystyle \lim_{x \rightarrow \infty} \dfrac{1}{x^n} = 0$ for any $n \gt 0$, we can evaluate the limit as follows:

$\begin{aligned} \lim _{x \rightarrow \infty} \dfrac{x^2+4}{3 x^4-2 x^3} &= \lim _{x \rightarrow \infty} \dfrac{\dfrac{1}{x^2} + \dfrac{4}{x^4}}{3-\dfrac{2}{x}} \\ &=\dfrac{0+0}{3+0} \\ &=0 \end{aligned}$

The computation for $x \rightarrow -\infty$ is similar.

### Question 04—Version 2

Evaluate the given limits at infinity.

<!-- -->

a.  $\displaystyle \lim _{x \rightarrow \infty} \dfrac{3 x^3-x^2}{-x^3+3 x}$
b.  $\displaystyle \lim _{x \rightarrow-\infty} \dfrac{3 x^3-x^2}{-x^3+3 x}$

#### Answer—Version 2

<!-- -->

a.  $-3$
b.  $-3$

#### Feedback—Version 2

We start by identifying the highest power of $x$ appearing in the expression $\dfrac{3 x^3-x^2}{-x^3+3 x}$, and then dividing each term by this power.

The result is $\dfrac{3-\dfrac{1}{x}}{-1+\dfrac{3}{x^2}}$.

Since $\displaystyle \lim _{x \rightarrow \infty} \dfrac{1}{x^n}=0$ for any $n \gt 0$, we can evaluate the limit as follows:

$\begin{aligned} \displaystyle \lim _{x \rightarrow \infty} \dfrac{3 x^3-x^2}{-x^3+3 x} &= \lim _{x \rightarrow \infty} \dfrac{3-\dfrac{1}{x}}{-1+\dfrac{3}{x^2}} \\ &=\dfrac{3+0}{-1+0} \\ &=-3 \end{aligned}$

The computation for $x \rightarrow-\infty$ is similar.

### Question 05

Find the horizontal asymptote for $f(x)=\dfrac{-2 x^2+1}{-3 x^5+2 x^3}$.

??? success "Answer"

    $y = 0$

    **Feedback**

    A function $f(x)$ has a horizontal asymptote if the limit of $f(x)$ as $x$ approaches positive or negative infinity is a finite value.

    So we consider the following limits:

    $\displaystyle \lim _{x \rightarrow \infty} f(x)$ and $\displaystyle \lim _{x \rightarrow-\infty} f(x)$

    To evaluate these limits, we start by identifying the highest power of $x$ appearing in the expression $\dfrac{-2 x^2+1}{-3 x^5+2 x^3}$, and then dividing each term by this power.

    The result is $\dfrac{-\dfrac{2}{x^3}+\dfrac{1}{x^5}}{-3+\dfrac{2}{x^2}}$.

    Since $\displaystyle \lim _{x \rightarrow \infty} \dfrac{1}{x^n}=0$ for any $n$, we can evaluate the limit as follows:

    $\begin{aligned} \displaystyle \lim_{x \rightarrow \infty} \dfrac{-2 x^2+1}{-3 x^5+2 x^3} &= \displaystyle \lim_{x \rightarrow \infty} \dfrac{-\dfrac{2}{x^3}+\dfrac{1}{x^5}}{-3+\dfrac{2}{x^2}} \\ &=\dfrac{0+0}{-3+0} \\ &=0 \end{aligned}$

    The computation for $x \rightarrow-\infty$ is similar.

    Therefore the horizontal asymptote is the line $y=0$.

## Exercises

1.  Predict whether the following sequence converges or diverges. If it appears to converge, then find the limit.

    <!-- -->

    a.  $1,1,1,1,1,1,1,1,1 \ldots$
    b.  $2,-2,2,-2,2,-2,2,-2, \ldots$
    c.  $4.1, 4.01, 4.001, 4.0001, \dots$
    d.  $0, -\frac{1}{2}, 0, -\frac{1}{4}, 0, -\frac{1}{6}, 0, -\frac{1}{8}, \ldots$
    e.  $-2, -1.9, -2, -1.99, -2, -1.999, -2, -1.9999, \ldots$
    f.  $1, \frac{1}{2}, 1, \frac{3}{4}, 1, \frac{4}{5}, 1, \frac{5}{6}, 1, \frac{7}{8}, \ldots$

2.  Consider the sequence defined by the formula $t_{n} = \dfrac{3n}{n+1}$.

    <!-- -->

    a.  Calculate the first $5$ terms of the sequence.
    b.  Find the values of $t_{10}, t_{100}$, and $t_{1000}$.
    c.  Use (b) to predict the value of $\displaystyle \lim_{n \rightarrow \infty} t_{n}$ or explain why it does not exist.

3.  Consider the sequence defined by the formula $t_{n} = n^{2}-n$.

    <!-- -->

    a.  Calculate the first $5$ terms of the sequence.
    b.  Find the values of $t_{10}, t_{100}$, and $t_{1000}$.
    c.  Use part b) to predict the value of $\displaystyle \lim_{n \rightarrow \infty} t_{n}$ or explain why it does not exist.

4.  Consider the sequence defined by the formula $t_{n} = \dfrac{(-1)^{n}}{2^{n}}$.

    <!-- -->

    a.  Calculate the first $5$ terms of the sequence.
    b.  Find the values of $t_{10}, t_{15}, t_{20}$, and $t_{25}$.
    c.  Use part b) to predict the value of $\displaystyle \lim_{n \rightarrow \infty} t_{n}$ or explain why it does not exist.

5.  <!-- -->

    a.  Consider the following graph of a function $f(x)$.\
        ![Vertical asymptote at x=1, horizontal asymptote y=2, y=-2, negative for x1, positive for x1](../../../assets/cemc/calculus-and-vectors/cf8e919d-exercise5a.png)\
        Estimate the following limits (using an answer of $+\infty$ or $-\infty$ whenever appropriate) or explain why the limit does not exist.

        <!-- -->

        i.  $\displaystyle \lim_{x \rightarrow 1^{+}} f(x)$
        ii. $\displaystyle \lim_{x \rightarrow 1^{-}} f(x)$
        iii. $\displaystyle \lim_{x \rightarrow 1} f(x)$
        iv. $\displaystyle \lim_{x \rightarrow 0} f(x)$
        v.  $\displaystyle \lim_{x \rightarrow \infty} f(x)$
        vi. $\displaystyle \lim_{x \rightarrow -\infty} f(x)$

    b.  Consider the following graph of a function $g(x)$.\
        ![Vertical asymptotes at x=-1,2, horizontal asymptote y=0, negative for x-1, (1/2)x2; positive elsewhere](../../../assets/cemc/calculus-and-vectors/edd96f7f-exercise5b.png)\
        Estimate the following limits (using an answer of $+\infty$ or $-\infty$ whenever appropriate) or explain why the limit does not exist.

        <!-- -->

        i.  $\displaystyle \lim_{x \rightarrow \infty} g(x)$
        ii. $\displaystyle \lim_{x \rightarrow 2^{-}} g(x)$
        iii. $\displaystyle \lim_{x \rightarrow 3} g(x)$
        iv. $\displaystyle \lim_{x \rightarrow -1^{+}} g(x)$
        v.  $\displaystyle \lim_{x \rightarrow -1} g(x)$
        vi. $\displaystyle \lim_{x \rightarrow -\infty} g(x)$

6.  Evaluate the following limits, using an answer of $+\infty$ or $-\infty$ whenever appropriate.

    <!-- -->

    a.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{3x-2}{x+1}$
    b.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{x^{2} - 5}{5x^{2} +3}$
    c.  $\displaystyle \lim_{x \rightarrow -\infty} \dfrac{7x^{2}+2x -1}{x-4}$
    d.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{x- 4x^{5}}{2x^{5} + 2}$
    e.  $\displaystyle \lim_{x \rightarrow -\infty} \dfrac{x^{2} + x + 1}{4x^{3} - x^{2} + 1 }$
    f.  $\displaystyle \lim_{x \rightarrow \infty} \left(2x - \dfrac{x^{2}}{x+2}\right)$

7.  For each of the following functions, determine the equations of any horizontal asymptotes. Determine whether the function approaches each horizontal asymptote from above or below.

    <!-- -->

    a.  $f(x) = \dfrac{2x-4}{3x+1}$
    b.  $f(x) = \dfrac{10x + 3}{x^{2} + 2x-3}$
    c.  $f(x) = \dfrac{5x^{2} -7}{x^{2} +3}$
    d.  $f(x) = \dfrac{6x^{2} - 5x + 7}{1 + x - 3x^{2}}$

8.  For each function $f(x)$, determine the equations of any horizontal and vertical asymptotes, and determine how the function approaches each asymptote. Use this information (along with any $x$-intercepts) to draw a rough sketch of $f(x)$.

    <!-- -->

    a.  $f(x) = \dfrac{2x+1}{2-x}$
    b.  $f(x) = \dfrac{3x^{2}+ 5x-2}{x^{2}+2x-3}$
    c.  $f(x) = \dfrac{x^{2} -2x -3}{x^{3} + 2x^{2} - x - 2}$
    d.  $f(x) = \dfrac{x^{3} + x }{2+x-x^{2}}$

9.  <!-- -->

    a.  A car salesman sells an average of $C(x) = \dfrac{10x^{2}}{5x^{2}+3}$ cars per day after $x$ days on the job. Find the maximum number of cars that he can sell (on average) per day by calculating the value of $\displaystyle \lim_{x \rightarrow \infty} C(x)$.

    b.  A basin contains $4000~\text{L}$ of water. Brine, with a concentration of $20~\text{g/L}$, is added to the tank at a rate of $15~\text{L/h}$. Explain why the salt concentration after $t$ hours is given by the formula

        $$
        C(t) = \frac{ 300t}{4000+15t}
        $$

        Evaluate $\displaystyle \lim_{t \rightarrow \infty} C(t)$ and discuss the meaning of this value.

10. Consider the sequence defined by $t_{n} = \dfrac{n^{3} - 6n}{(2n-1)^{3}}$.

    <!-- -->

    a.  Find the values of $t_{10}$, $t_{100}$, and $t_{1000}$.

    b.  Find the value of the following limit

        $$
        \lim_{ x \rightarrow \infty} \frac{x^{3} - 6x}{(2x-1)^{3}}
        $$

    c.  Use the answers from part a) and part b) to predict the value of

        $$
        \lim_{n \rightarrow \infty} t_{n}
        $$

11. Determine all vertical and horizontal asymptotes of the following function:

    $$
    f(x) = \begin{cases} \dfrac{x+3}{x^{2}-4x} & \text{ if }x \lt 0\\ \cos(x) + 1 & \text{ if } 0 \leq x \lt 2 \\ \dfrac{x^{2}-1}{x^{2}-7x+10} & \text{ if } x \geq 2 \end{cases}
    $$

12. <!-- -->

    a.  For each $n \geq 1$, let

        $$
        t_{n} = \dfrac{1^{2} + 2^{2} + 3^{2} +\cdots + (n-1)^{2} + n^{2}}{n(n^{2}+3)}
        $$

        Determine whether this sequence converges or diverges and, if it converges, find the limit. *Hint. Consider the formula for the sum of the squares of the first $\textit{n}$ positive integers.*

    b.  Consider the sequence defined recursively, as follows:

        $$
        a_{1} = 2, \text{ and }~~a_{n+1} = \frac{1}{2}(a_{n}+8) \text{ for all }n \geq 1.
        $$

        This sequence converges to a number $L$. Find the value of $L$.

??? success "Answers"

    1.  Determine whether the following sequence converges or diverges. If it converges, find the limit.

        <!-- -->

        a.  Converges, limit is $1$
        b.  Diverges
        c.  Converges, limit is $4$
        d.  Converges, limit is $0$
        e.  Converges, $-2$
        f.  Converges, $1$

    2.  <!-- -->

        a.  $\begin{aligned} t_{1} &= 1.5 \\ t_{2} &= 2 \\ t_{3} &= 2.25 \\ t_{4} &= 2.4 \\ t_{5} &= 2.5 \end{aligned}$
        b.  $t_{10} = 2.7\overline{27} , t_{100} = 2.970 \ldots$, and $t_{1000} = 2.997 \ldots$
        c.  $3$.

    3.  <!-- -->

        a.  $0$, $2$, $6$, $12$, $20$
        b.  $t_{10} = 90, t_{100} = 9,900$, and $t_{1000}=999,000$.
        c.  Diverges to infinity

    4.  <!-- -->

        a.  $\begin{aligned} t_{1} &= -0.5\\ t_{2} &= 0.25\\ t_{3} &= -0.125\\ t_{4} &= 0.0625\\ t_{5} &= 0.03125 \end{aligned}$
        b.  $t_{10} \approx 0.00098, t_{15} \approx -0.000031, t_{20} \approx 0.00000095, t_{25} \approx -0.000000030$
        c.  $0$

    5.  <!-- -->

        a.  <!-- -->

            i.  $+\infty$
            ii. $-\infty$
            iii. Does not exist
            iv. $-1$
            v.  $2$
            vi. $-2$

        b.  <!-- -->

            i.  $+\infty$
            ii. $-\infty$
            iii. $0$
            iv. $+\infty$
            v.  Does not exist
            vi. $0$

    6.  <!-- -->

        a.  $3$
        b.  $\frac{1}{5}$
        c.  $-\infty$
        d.  $-2$
        e.  $0$
        f.  $+\infty$

    7.  <!-- -->

        a.  $y=\frac{2}{3}$: Approaches from below on $x \gt 0$; approaches from above on $x \lt 0$.
        b.  $y=0$: Approaches from above on $x \gt 0$; approaches from below on $x \lt 0$.
        c.  $y=5$: Approaches from below on $x \gt 0$; approaches from below on $x \lt 0$.
        d.  $y=-2$: Approaches from above on $x \gt 0$; approaches from below on $x \lt 0$.

    8.  <!-- -->

        a.  One vertical asymptote at $x=2$,

            $$
            \displaystyle \lim_{x \rightarrow 2^{-}} \frac{2x+1}{2-x} \rightarrow +\infty, \lim_{x \rightarrow 2^{+}} \rightarrow -\infty
            $$

            Horizontal asymptote at $y = -2$; approaches $y=-2$ from above on $x \lt 0$, approaches $y=-2$ from below on $x \gt 0$.\
            One $x$-intercept at $x = -\frac{1}{2}$.\
            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/96f81687-answer-solution8a.png)

        b.  Two vertical asymptotes at $x=-3$ and $x=1$,

            $$
            \displaystyle \lim_{x \rightarrow -3^{-}} \frac{(3x-1)(x+2)}{(x+3)(x-1)} \rightarrow +\infty, \lim_{x \rightarrow -3^{+}} \frac{(3x-1)(x+2)}{(x+3)(x-1)}\rightarrow -\infty
            $$

            $$
            \displaystyle \lim_{x \rightarrow 1^{-}} \frac{(3x-1)(x+2)}{(x+3)(x-1)} \rightarrow -\infty, \lim_{x \rightarrow 1^{+}} \frac{(3x-1)(x+2)}{(x+3)(x-1)} \rightarrow \infty
            $$

            Horizontal asymptote at $y = 3$; function approaches the horizontal asymptote from below on $x \gt 0$ and from above on $x \lt 0$.\
            Two $x$-intercepts at $x = \frac{1}{3}$ and $x = -2$.\
            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/396b3f1c-answer-solution8b.png)

        c.  Removable discontinuity at $x=1$ and two vertical asymptotes $x=1$ and $x=-2$,

            $$
            \displaystyle \lim_{x \rightarrow -2^{-}} \dfrac{(x-3)(x+1)}{(x+1)(x-1)(x+2)} \rightarrow -\infty, \lim_{x \rightarrow -2^{+}} \dfrac{(x-3)(x+1)}{(x+1)(x-1)(x+2)} \rightarrow +\infty
            $$

            Horizontal asymptote at $y=0$; function approaches the horizontal asymptote from above on $x \gt 0$ and from below on $x \lt 0$.\
            One $x$-intercept at $x = 3$.\
            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/46ec9a0e-answer-solution8c.png)

        d.  Two vertical asymptotes at $x=2$ and $x=-1$,

            $$
            \displaystyle \lim_{x \rightarrow -1^{-}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow +\infty, \lim_{x \rightarrow -1^{+}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow -\infty
            $$

            $$
            \displaystyle \lim_{x \rightarrow 2^{-}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow +\infty, \lim_{x \rightarrow 2^{+}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow -\infty
            $$

            No horizontal asymptote.\
            One $x$-intercept at $x = 0$.\
            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/25f930fa-answer-solution8d.png)

    9.  <!-- -->

        a.  $2$
        b.  $20$; as $t \rightarrow \infty$ the concentration in the basin approaches the concentration of the brine, $20~\text{g/L}$.

    10. <!-- -->

        a.  $\begin{aligned} t_{10} &\approx 0.137 \\ t_{100} &\approx 0.127 \\ t_{1000} &\approx 0.125 \end{aligned}$
        b.  $\displaystyle \lim_{ x \rightarrow \infty} \dfrac{x^{3} - 6x}{(2x-1)^{3}} = \frac{1}{8}$
        c.  $\displaystyle \lim_{n \rightarrow \infty} \dfrac{n^{3} - 6n}{(2n-1)^{3}} = \frac{1}{8} = 0.125$

    11. Vertical asymptotes at $x=2$ and $x = 5$. Left-sided vertical asymptote at $x=0$, i.e., $\displaystyle \lim_{x\to 0^-} f(x)\rightarrow \infty$. Horizontal asymptotes at $y=0$ (as $x \rightarrow -\infty$) and at $y=1$ (as $x \rightarrow \infty$).

    12. <!-- -->

        a.  $\frac{1}{3}$
        b.  $L = 8$

??? success "Solutions"

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  $\begin{aligned} t_{1} &= \frac{3(1)}{1+1} = \frac{3}{2} = 1.5\\ t_{2} &= \frac{3(2)}{2+1} = \frac{6}{3} = 2\\ t_{3} &= \frac{3(3)}{3+1} = \frac{9}{4} = 2.25\\ t_{4} &= \frac{3(4)}{4+1} = \frac{12}{5} = 3\\ t_{5} &= \frac{3(5)}{5+1} = \frac{15}{6} = 2.5\\ \end{aligned}$
        b.  $t_{10} = \dfrac{3(10)}{10+1} = \dfrac{30}{11} = 2.7\overline{27} , t_{100} = \dfrac{3(100)}{100+1} = \dfrac{300}{101} = 2.970...$, and $t_{1000} = \dfrac{3(1000)}{1000+1} = \dfrac{3000}{1001} = 2.997...$
        c.  It appears that the sequence is approaching the value $3$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\begin{aligned} t_{1} &= \frac{(-1)^{1}}{2^{1}} = \frac{-1}{2} = -0.5\\ t_{2} &= \frac{(-1)^{2}}{2^{2}} = \frac{+1}{4} = 0.25\\ t_{3} &= \frac{(-1)^{3}}{2^{3}}= \frac{-1}{8} = -0.125\\ t_{4} &= \frac{(-1)^{4}}{2^{4}} = \frac{+1}{16} = 0.0625\\ t_{5} &= \frac{(-1)^{5}}{2^{5}}= \frac{-1}{32} = -0.03125\\ \end{aligned}$
        b.  $t_{10} = \dfrac{(-1)^{10}}{2^{10}} = \dfrac{1}{1024} \approx 0.00098$, $t_{15} = \dfrac{(-1)^{15}}{2^{15}} = -\dfrac{1}{32768} \approx -0.000031$, $t_{20} = \dfrac{(-1)^{20}}{2^{20}} = \dfrac{1}{1,048,576} \approx 0.00000095$ and $t_{25} = \dfrac{(-1)^{25}}{2^{25}} = -\dfrac{1}{33,554,432} \approx -0.000000030$
        c.  The terms in the sequence are alternating between positive and negative values, but the values are decreasing rapidly in magnitude as $n$ gets larger. Therefore, we predict that the sequence converges to $0$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{3x-2}{x+1} =\lim_{x \rightarrow \infty} \frac{\frac{3x}{x} - \frac{2}{x}}{~~\frac{x}{x} + \frac{1}{x}~~} = \lim_{x \rightarrow \infty} \frac{3 - \frac{2}{x}}{1 + \frac{1}{x}} = \frac{3-0}{1+0} = 3$

        b.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{x^{2} - 5}{5x^{2} +3}= \lim_{x \rightarrow \infty} \frac{~~\frac{ x^{2}}{x^{2} } - \frac{5 }{x^{2} }}{~~\frac{5x^{2} }{x^{2} } + \frac{ 3}{x^{2} }~~} = \lim_{x \rightarrow \infty} \frac{1 - \frac{5}{x^{2}}}{5 + \frac{3}{x^{2}} } = \frac{1-0}{5+0} = \frac{1}{5}$

        c.  $\displaystyle \lim_{x \rightarrow -\infty} \dfrac{7x^{2}+2x -1}{x-4}=\lim_{x \rightarrow -\infty} \frac{~~\frac{ 7x^{2} }{x^{2} } + \frac{2x}{x^{2}}- \frac{1}{x^{2} }}{~~\frac{x}{x^{2} } -\frac{4}{x^{2} }~~} = \lim_{x \rightarrow \infty} \frac{7 + \frac{2}{x} - \frac{1}{x^{2}}}{\frac{1}{x} - \frac{4}{x^{2}}} \rightarrow -\infty$\
            Since the numerator approaches $7$ and the denominator approaches $0$ from below, the limit is $-\infty$. This is because the denominator $\frac{1}{x} - \frac{4}{x^2} \lt 0$ for all $x \lt 0$ and hence approaches $0$ from below.

        d.  $\displaystyle \lim_{x \rightarrow \infty} \dfrac{x- 4x^{5}}{2x^{5} + 2}=\lim_{x \rightarrow \infty} \frac{~~\frac{ x}{x^{5} } - \frac{4x^{5} }{x^{5} }}{~~\frac{ 2x^{5}}{x^{5} } + \frac{ 2}{ x^{5}}~~} = \lim_{x \rightarrow \infty} \frac{\frac{1}{x^{4}} - 4}{2+\frac{2}{x^{5}}} = \frac{0-4}{2+0} = -2$

        e.  $\displaystyle \lim_{x \rightarrow -\infty} \dfrac{x^{2} + x + 1}{4x^{3} - x^{2} + 1 }=\lim_{x \rightarrow -\infty} \frac{~~\frac{x^{2} }{x^{3} } + \frac{x }{x^{3} } + \frac{1}{x^{3}}}{~~\frac{ 4x^{3}}{ x^{3}} -\frac{x^{2}}{x^{3}}+ \frac{ 1}{x^{3} }~~} = \lim_{x \rightarrow \infty} \frac{\frac{1}{x} + \frac{1}{x^{2}} + \frac{1}{x^{3}}}{4 - \frac{1}{x} + \frac{1}{x^3}} = \frac{0+0+0}{4 - 0 +0} = \frac{0}{4} = 0$

        f.  As $\displaystyle \lim_{x \rightarrow \infty} 2x \rightarrow \infty$, we cannot use the difference law for limits. Instead, rewrite the function as a rational function:

            $$
            2x - \dfrac{x^{2}}{x+2} = \frac{2x(x+2)}{x+2} - \frac{x^{2}}{x+2} = \frac{2x^{2}+4x - x^{2}}{x+2} = \frac{x^{2} + 4x}{x+2}
            $$

            Then,

            $$
            \displaystyle \lim_{x \rightarrow \infty} \left(2x - \dfrac{x^{2}}{x+2}\right) = \lim_{x \rightarrow \infty} \frac{x^{2} + 4x}{x+2} =\lim_{x \rightarrow \infty}\frac{~~\frac{x^{2} }{x^{2} } - \frac{ 4x}{x^{2} }}{~~\frac{ x}{x^{2} } + \frac{ 2}{x^{2} }~~} = \lim_{x \rightarrow \infty} \frac{1 - \frac{4}{x}}{\frac{1}{x} + \frac{2}{x^{2}}} \rightarrow \infty
            $$

            Since the numerator approaches $1$ and the denominator approaches $0$ from above, the function approaches $+\infty$. This is because the denominator $\frac{1}{x} + \frac{2}{x^2} \gt 0$ for all $x \gt 0$ and hence approaches $0$ from above.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  $f(x) = \dfrac{2x+1}{2-x}$ has one vertical asymptote at $x=2$, and we have

            $$
            \lim_{x \rightarrow 2^{-}} \frac{2x+1}{2-x} \rightarrow \frac{(5)}{(0^{+})} \rightarrow +\infty ~~~ \lim_{x \rightarrow 2^{+}} \frac{2x+1}{2-x} \rightarrow \frac{(5)}{(0^{-})} \rightarrow -\infty
            $$

            To determine any horizontal asymptotes, divide each term in the numerator and denominator by $x$:

            $$
            \lim_{x \rightarrow \infty} \frac{2x+1}{2-x} = \lim_{x \rightarrow \infty} \frac{2 + \frac{1}{x}}{\frac{2}{x} - 1} =\frac{2+0}{0-1} = -2,~~~ \lim_{x \rightarrow -\infty} \frac{2x+1}{2-x} =-2.
            $$

            Therefore, $f(x)$ has a horizontal asymptote at $y = -2$. Since $f(1000) \approx -1.999$, the function approaches $y=-2$ from above on $x \gt 0$, and since $f(-1000) \approx -2.001$, the function approaches $y=-2$ from below on $x \lt 0$.

            Finally, $f(x)$ has an $x$-intercept when the numerator is zero, but the denominator is non-zero, so there is an $x$-intercept at $x = -\frac{1}{2}$.

            We have the following sketch of $f(x)$:

            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/96f81687-answer-solution8a.png)

        b.  To determine the vertical asymptotes of $f(x)$, first factor the numerator and the denominator. This gives

            $$
            f(x) = \dfrac{3x^{2} + 5x - 2}{x^{2} + 2x - 3} = \frac{(3x-1)(x+2)}{(x+3)(x-1)}
            $$

            and so $f(x)$ has two vertical asymptotes at $x=-3$ and $x=1$.

            $$
            \lim_{x \rightarrow -3^{-}} \frac{(3x-1)(x+2)}{(x+3)(x-1)} \rightarrow \frac{(-10)(-1)}{(0^{-})(-4)} \rightarrow +\infty, ~~~ \lim_{x \rightarrow -3^{+}} \frac{(3x-1)(x+2)}{(x+3)(x-1)} \rightarrow \frac{(-10)(-1)}{(0^{+})(-4)} \rightarrow -\infty
            $$

            $$
            \lim_{x \rightarrow 1^{-}} \frac{(3x-1)(x+2)}{(x+3)(x-1)} \rightarrow \frac{(2)(3)}{(4)(0^{-})} \rightarrow -\infty, ~~~ \lim_{x \rightarrow 1^{+}} \frac{(3x-1)(x+2)}{(x+3)(x-1)} \rightarrow \frac{(2)(3)}{(4)(0^{+})} \rightarrow \infty
            $$

            To determine any horizontal asymptotes, divide each term in the numerator and denominator by $x^{2}$:

            $$
            \lim_{x \rightarrow \infty} \frac{3x^{2} + 5x - 2}{x^{2} + 2x - 3} = \lim_{x \rightarrow \infty} \frac{3 + \frac{5}{x} - \frac{2}{x^{2}}}{1 + \frac{2}{x} - \frac{3}{x^{2}}} =\frac{3-0+0}{1+0-0} = 3,~~~ \lim_{x \rightarrow -\infty}\frac{3x^{2} + 5x - 2}{x^{2} + 2x - 3} = 3.
            $$

            Therefore, $f(x)$ has a horizontal asymptote at $y=3$. Since $f(1000) \approx 2.999$ and $f(-1000) \approx 3.001$, the function approaches the horizontal asymptote from below on $x \gt 0$ and from above on $x \lt 0$.

            $f(x)$ has an $x$-intercept when the numerator is zero, but the denominator is non-zero, and so $f(x)$ has two $x$-intercepts at $x = \frac{1}{3}$ and $x = -2$.

            We have the following sketch of $f(x)$:

            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/396b3f1c-answer-solution8b.png)

        c.  Factor the numerator and the denominator as follows: $f(x) = \dfrac{x^{2} -2x -3}{x^{3} + 2x^{2} - x - 2} = \dfrac{(x-3)(x+1)}{(x+1)(x-1)(x+2)}$. Therefore, $f(x)$ has a removable discontinuity at $x=1$ and two vertical asymptotes $x=1$ and $x=-2$.

            $$
            \lim_{x \rightarrow -2^{-}} \dfrac{(x-3)(x+1)}{(x+1)(x-1)(x+2)} =\lim_{x \rightarrow -2^{-}} \dfrac{(x-3)}{(x-1)(x+2)} \rightarrow \frac{(-5)}{(-3)(0^{-})} \rightarrow -\infty
            $$

            $$
            \lim_{x \rightarrow -2^{+}} \dfrac{(x-3)(x+1)}{(x+1)(x-1)(x+2)} =\lim_{x \rightarrow -2^{+}} \dfrac{(x-3)}{(x-1)(x+2)} \rightarrow \frac{(-5)}{(-3)(0^{+})} \rightarrow +\infty
            $$

            $$
            \lim_{x \rightarrow 1^{-}} \dfrac{(x-3)(x+1)}{(x+1)(x-1)(x+2)} =\lim_{x \rightarrow 1^{-}} \dfrac{(x-3)}{(x-1)(x+2)} \rightarrow \frac{(-2)}{(0^{-})(3)} \rightarrow +\infty
            $$

            $$
            \lim_{x \rightarrow 1^{+}} \dfrac{(x-3)(x+1)}{(x+1)(x-1)(x+2)} =\lim_{x \rightarrow 1^{+}} \dfrac{(x-3)}{(x-1)(x+2)} \rightarrow \frac{(-2)}{(0^{+})(3)} \rightarrow -\infty
            $$

            To determine any horizontal asymptotes, divide each term in the numerator and denominator by $x^{3}$:

            $$
            \lim_{x \rightarrow \infty} \dfrac{x^{2} -2x -3}{x^{3} + 2x^{2} - x - 2} = \lim_{x \rightarrow \infty} \frac{\frac{1}{x} - \frac{1}{x^{2}} - \frac{3}{x^{3}}}{1 + \frac{2}{x} - \frac{1}{x^{2}} - \frac{2}{x^{3}}} = \frac{0-0+0}{1+0-0-0} = 0, \text{ and }\lim_{x \rightarrow -\infty} \dfrac{x^{2} -2x -3}{x^{3} + 2x^{2} - x - 2}=0
            $$

            Therefore, $f(x)$ has a horizontal asymptote at $y=0$. Since $f(1000) \approx 0.001$ and $f(-1000) \approx -0.001$, the function approaches the horizontal asymptote from above on $x \gt 0$ and from below on $x \lt 0$.

            $f(x)$ has an $x$-intercept when the numerator is zero, but the denominator is non-zero, and so $f(x)$ has one $x$-intercept at $x = 3$.

            We have the following sketch of $f(x)$:

            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/46ec9a0e-answer-solution8c.png)

        d.  The function factors as follows: $f(x) = \dfrac{x^{3} + x }{2+x-x^{2}} = \dfrac{x(x^{2}+1)}{(2-x)(x+1)}$. Therefore, $f(x)$ has two vertical asymptotes at $x=2$ and $x=-1$.

            $$
            \lim_{x \rightarrow -1^{-}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow \frac{(-1)(2)}{(3)(0^{-})} \rightarrow +\infty,~~~ \lim_{x \rightarrow -1^{+}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow \frac{(-1)(2)}{(3)(0^{+})} \rightarrow -\infty
            $$

            $$
            \lim_{x \rightarrow 2^{-}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow \frac{(2)(5)}{(0^{+})(3)} \rightarrow +\infty,~~~ \lim_{x \rightarrow 2^{+}} \frac{x(x^{2}+1)}{(2-x)(x+1)} \rightarrow \frac{(2)(5)}{(0^{-})(3)} \rightarrow -\infty
            $$

            To determine any horizontal asymptotes, divide each term in the numerator and denominator by $x^{3}$:

            $$
            \lim_{x \rightarrow \infty} \frac{x^{3} + x }{2+x-x^{2}} = \lim_{x \rightarrow \infty} \frac{1 + \frac{1}{x^{2}}}{\frac{2}{x^{3}} - \frac{1}{x^{2}} - \frac{1}{x}}
            $$

            As $x \rightarrow \infty$, the numerator approaches $1$, and the denominator approaches $0$ and so this limit is infinite. It is not immediately clear whether the denominator approaches $0$ from above or below, so further analysis is required. A similar analysis will be needed for $x \rightarrow -\infty$.

            Evaluating $f(x)$ for larger values gives the following table:

            |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- |
            | $x$ | $10$ | $100$ | $1000$ | $-10$ | $-100$ | $-1000$ |
            | $f(x) \approx$ | $-12$ | $-101$ | $-1101$ | $9$ | $99$ | $999$ |

            Concluding, $\displaystyle \lim_{x \rightarrow \infty} ~ f(x) \rightarrow -\infty$ and $\displaystyle \lim_{x \rightarrow -\infty} ~ f(x) \rightarrow \infty$. In particular, $f(x)$ has no horizontal asymptote.

            Note that these two limits can be confirmed algebraically, by instead dividing through by the largest power of $x$ that appears in the *denominator*, not in the entire expression. This is the power $x^{2}$. Doing so gives the following:

            $$
            \lim_{x \rightarrow \infty} \frac{x^{3} + x }{2+x-x^{2}} = \lim_{x \rightarrow \infty} \frac{x + \frac{1}{x}}{\frac{2}{x^{2}} + \frac{1}{x} - 1}
            $$

            As $x \rightarrow +\infty$, the numerator approaches $+\infty$ and the denominator approaches $-1$. Therefore, the function approaches $-\infty$. If instead we consider the limit as $x \rightarrow - \infty$, we see that the numerator approaches $-\infty$ and the denominator again approaches $-1$. Therefore, the function approaches $+\infty$.

            Finally, observe that $f(x)$ has an $x$-intercept when the numerator is zero, but the denominator is non-zero, so it has one $x$-intercept at $x = 0$.

            We have the following sketch of $f(x)$:

            ![Graph of function described in solution](../../../assets/cemc/calculus-and-vectors/25f930fa-answer-solution8d.png)

    9.  There is no solution provided for this question.

    10. Consider the sequence with $n^{th}$ term defined by $t_{n} = \dfrac{n^{3} - 6n}{(2n-1)^{3}}$.

        <!-- -->

        a.  Using the given formula,

            $$
            \begin{aligned} t_{10} &= \frac{10^{3} - 6(10)}{(2(10)-1)^{3}} = \frac{940}{6859} \approx 0.137 \\ t_{100} &= \frac{100^{3} - 6(100)}{(2(100)-1)^{3}} = \frac{999,400}{7,880599} \approx 0.127 \\ t_{1000} &= \frac{1000^{3} - 6(1000)}{(2(1000)-1)^{3}} = \frac{999,994,000}{7,9888,005,999} \approx 0.125 \end{aligned}
            $$

        b.  $\displaystyle \lim_{ x \rightarrow \infty} \dfrac{x^{3} - 6x}{(2x-1)^{3}} = \lim_{x \rightarrow \infty} \dfrac{x^{3}-6x}{8x^{3} - 12x^{2} + 6x -1} = \lim_{x \rightarrow \infty} \frac{1 - \frac{6}{x^{2}}}{8 - \frac{12}{x} + \frac{6}{x^{2}} - \frac{1}{x^{3}}}= \frac{1}{8}$

        c.  $\displaystyle \lim_{n \rightarrow \infty} \dfrac{n^{3} - 6n}{(2n-1)^{3}} = \dfrac{1}{8} = 0.125$

    11. There is no solution provided for this question.

    12. <!-- -->

        a.  First examine this sequence numerically by calculating a few terms:

            $$
            \begin{aligned} t_{1} = \frac{1}{1(1+3)} &= \frac{1}{4} = 0.25\\ t_{2} = \frac{1+4}{2(4+3)} &= \frac{5}{14} \approx 0.357 \\ t_{3} = \frac{1+4+9}{3(9+3)} &= \frac{14}{36} \approx 0.389 \\ t_{4} = \frac{1+4+9+16}{4(16+3)} &= \frac{30}{76} \approx 0.394 \\ t_{5} = \frac{1+4+9+16+25}{5(25+3)} &= \frac{55}{140} \approx 0.393 \\ \end{aligned}
            $$

            The values in the sequence seem to be increasing to an approximate value of $0.39$ for the first few terms. However, $t_{5} \lt t_{4}$ and so the behaviour of this sequence is not quite so simple. There is no effective of calculating higher terms in the sequence with the formula given, but using the formula for calculating the sum of the squares of the first $n$ positive integers:

            $$
            1^{2} + 2^{2} + 3^{2} + \cdots + ( n-1)^{2} + n^{2} = \frac{1}{6}n(n+1)(2n+1)
            $$

            the sequence becomes

            $$
            t_{n} = \frac{1^{2} + 2^{2} + 3^{2} + \cdots + ( n-1)^{2} + n^{2} }{n(n^{2}+3)} = \frac{\frac{1}{6}n(n+1)(2n+1)}{n(n^{2}+3)} =\frac{(n+1)(2n+1)}{6(n^{2}+3)}
            $$

            Using this formula,

            $$
            t_{10} \approx 0.374
            $$

            $$
            t_{100} \approx 0.338
            $$

            $$
            t_{1000} \approx 0.334
            $$

            and so it appears that the sequence converges to a value of approximately $0.3$. Observe that the corresponding function $f(x) = \dfrac{(x+1)(2x+1)}{6(x^{2} + 3)}$ has the following end behaviour as $x \rightarrow \infty$:

            $$
            \lim_{x \rightarrow \infty} \frac{(x+1)(2x+1)}{6(x^{2} + 3)} = \lim_{x \rightarrow \infty}\frac{2x^{2} +3x + 1}{6n^{2}+18} = \frac{2}{6} = \frac{1}{3}.
            $$

            We would expect the same end behaviour for the sequence $t_{n}$ as $n \rightarrow \infty$, so we conclude that the sequence converges and that

            $$
            \lim_{n \rightarrow \infty} t_{n} = \frac{1}{3}
            $$

        b.  Suppose that $\displaystyle\lim_{n \rightarrow \infty} a_{n} = L$. Consider the new sequence $t_{n}$ defined as follows:

            $$
            t_{1} = a_{2}, \text{ and } t_{n} = a_{n+1} \text{ for all }n \geq 2
            $$

            We have the following two sequences:

            |   |   |   |   |   |
            | --- | --- | --- | --- | --- |
            | $a_{n}:$ | $a_{1}$ | $a_{2}$ | $a_{3}$ | $\ldots$ |
            | $t_{n}:$ | $t_{1} = a_{2}$ | $t_{2} = a_{3}$ | $t_{3} = a_{4}$ | $\ldots$ |

            We see that the sequence $t_{n}$ is the same sequence as $a_{n}$, but starting at $a_{2}$ instead of at $a_{1}$. Both sequences must have the same end behaviour, so

            $$
            \displaystyle \lim_{n \rightarrow \infty} t_{n} =\lim_{n \rightarrow \infty} a_{n}= L
            $$

            Since $a_{n+1} = \frac{1}{2}(a_{n} + 8)$, and $t_{n} = a_{n+1}$, it follows that $t_{n} = \frac{1}{2}(a_{n} + 8)$ for all $n \geq 1$. Taking the limit of both sides of this equation,

            $$
            \begin{aligned} \lim_{n \rightarrow \infty} t_{n} &= \lim_{n \rightarrow \infty} \frac{1}{2}(a_{n} + 8) \\ \lim_{n \rightarrow \infty} t_{n} &= \frac{1}{2}\Big( \lim_{n \rightarrow \infty} (a_{n}) + 8\Big) \\ L &= \frac{1}{2}(L + 8) \\ \end{aligned}
            $$

            Solving the equation gives $L=8$.
