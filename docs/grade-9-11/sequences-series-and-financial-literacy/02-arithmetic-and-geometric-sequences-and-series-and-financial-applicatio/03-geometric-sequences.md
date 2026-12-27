---
title: "Lesson 3: Geometric Sequences"
source: "https://courseware.cemc.uwaterloo.ca/45/157/assignments/1216"
course: "Sequences, Series, and Financial Literacy"
---

# Lesson 3: Geometric Sequences

## Let's Start Thinking

### Familiar Sequences

In this lesson, we're going to continue our discussion of sequences. You may already be familiar with some sequences, such as the Fibonacci sequence that begins with the numbers that appear here.

Fibonacci sequence:

$1,~1,~2,~3,~5,~8,~13,\dots$

This sequence is defined recursively. Each term after $t_1$ and $t_2$ is calculated by adding the two preceding terms.

Another type of sequence you may have seen is an arithmetic sequence. In an arithmetic sequence, the difference between consecutive terms is always the same.

This type of sequence could begin with the terms $-8,-1,~6,~13,~20,\ldots$. Each term can be calculated by adding $7$ to the previous term. We get

$-8,{\overset{+7}{\longrightarrow}}-1,{\overset{+7}{\longrightarrow}}~6,{\overset{+7}{\longrightarrow}}~13,{\overset{+7}{\longrightarrow}}~20,\dots$

Or an arithmetic sequence could begin with the terms $-4,-5,-6,-7,-8, \ldots$. Each term here can be calculated by adding $-1$ to the previous term or by subtracting $1$ from the previous term. We get

$-4,{\overset{-1}{\longrightarrow}}-5,{\overset{-1}{\longrightarrow}}-6,{\overset{-1}{\longrightarrow}}-7,{\overset{-1}{\longrightarrow}}-8,\dots$

In this lesson, we're going to discuss what happens when, instead of adding a constant number to the previous term, the terms in a sequence are obtained by multiplying the previous term by a constant value. This type of sequence is called a geometric sequence.

!!! abstract "Lesson goals"

    <!-- -->

    -   Identify a geometric sequence.
    -   Determine a recursion formula for a geometric sequence.
    -   Determine and apply the formula for the general term of a geometric sequence.
    -   Solve problems involving geometric sequences.

!!! info ""

    Math in Action

    A fractal is a geometric figure in which the same pattern appears at different scales — that is, the whole object is similar or approximately similar to parts of itself.

    Fractals appear often in nature, such as in the branching patterns of trees, lightning and rivers, the spiral patterns of a hurricane or seashells, and the shape of a snowflake.

    Two well-known geometric fractals are the **Sierpinski triangle** and the **Koch snowflake**. Both of these fractals are constructed by repeating the same process over and over, producing a series of figures that increase in complexity with each iteration.

### Try This

Here are the first four iterations of the Sierpinski triangle.

**![First triangle is completely dark, second triangle is divided into four triangles where the middle one is light, third triangle all the dark triangles from the second triangle are divided into four triangles again where the middle one is light, and so on with the fourth triangle.](../../../assets/cemc/sequences-series-and-financial-literacy/a5d803f0-sierpinski.svg)**

<small>Source: Sierpinski Triangle - alejomiranda/iStock/Getty Images</small>

The first iteration can be seen as an equilateral triangle that is $100 \%$ dark. In subsequent iterations, the large triangle is covered by smaller, white, equilateral triangles. The percentage of the large triangle that is dark decreases from iteration to iteration.

After the 11<sup>th</sup> iteration, what percentage of the Sierpinski triangle is dark?

## What is a Geometric Sequence?

### Geometric Sequences

In this lesson, we will be focusing on a type of sequence called a geometric sequence.

!!! info ""

    A geometric sequence is a sequence in which each term after the first term is obtained by multiplying the previous term by a constant, $r$, where $r \neq 0$. The value $r$ is known as the common ratio.

Here are some examples.

The sequence beginning with $-2,-8,-32,-128,\ldots$ is a geometric sequence with $r=4$. Each term is obtained by multiplying the previous term by $4$.

$-2,{\overset{\times 4}{\longrightarrow}}-8,{\overset{\times 4}{\longrightarrow}}-32,{\overset{\times 4}{\longrightarrow}}-128,\hspace{2px}\dots$ has $r=4$

The sequence alternating between $7$ and $-7$ is a geometric sequence with $r=-1$. $-7$ can be obtained by multiplying $7$ by $-1$, and vice versa.

$7,{\overset{\times -1}{\longrightarrow}}-7,{\overset{\times -1}{\longrightarrow}}~7,{\overset{\times -1}{\longrightarrow}}-7,\hspace{2px}\dots$ has $r=-1$

And the sequence beginning with $1000,~100,~10,~1, \ldots$ is a geometric sequence with $r=\dfrac1{10}$. Each term is obtained by dividing the previous term by $10$, which is equivalent to multiplying by $\dfrac{1}{10}$.

$1000,{\overset{\times \frac{1}{10}}{\longrightarrow}}~100,{\overset{\times \frac{1}{10}}{\longrightarrow}}~10,{\overset{\times \frac{1}{10}}{\longrightarrow}}~1,\hspace{2px}\dots$ has $r=\dfrac1{10}$

### Example 1

In this example, we will practice generating the terms of geometric sequence.

!!! info ""

    Generate the first four terms of a geometric sequence with:

    <!-- -->

    a.  Common ratio $r=-3$.
    b.  Common ratio $r=-3$ and $t_1= 1$.

#### Solution — Part A

In this sequence, each term will be equal to the previous term multiplied by $-3$. However, we're not given an initial term or $t_1$, so we can start the sequence with any number.

$t_1=?$

Here are some possible sequences.

If the first term is $2$, we get

$2,{\overset{\times -3}{\longrightarrow}}-6,{\overset{\times -3}{\longrightarrow}}~18,{\overset{\times -3}{\longrightarrow}}-54$

If the first term is $50$, we get

$-50,{\overset{\times -3}{\longrightarrow}}~150,{\overset{\times -3}{\longrightarrow}}-450,{\overset{\times -3}{\longrightarrow}}~1350$

And if the first term is $\dfrac{1}{4}$, we get

$\dfrac14,{\overset{\times -3}{\longrightarrow}}-\dfrac34,{\overset{\times -3}{\longrightarrow}}~\dfrac94,{\overset{\times -3}{\longrightarrow}}-\dfrac{27}4$

There are an infinite number of geometric sequences with $r=-3$.

To fully describe one particular sequence, in addition to the common ratio, we need to define the initial term, or $t_1.$

#### Solution — Part B

There is only one geometric sequence that meets these conditions.

The first term is $1$, and the next term is $-3 \times 1 = -3$. The next term is $-3 \times -3 = 9$. And the fourth term is $-3 \times 9 = -27$.

Therefore, the first four terms are $1,-3,~9,-27$.

### A Recursive Definition

Since each term, $t_n$, is the result of multiplying the previous term, $t_{n-1}$, by the common ratio $r$, it is possible to define a geometric sequence recursively.

!!! info ""

    A geometric sequence with common ratio $r$ is defined by the recursion formula $t_n=rt_{n-1}$ for $n \ge 2$. \
    As we saw in a previous example, this formula will generate infinitely many geometric sequences with the same ratio unless the initial term is also provided.

    Rearranging this formula to isolate $r$, we find that, in a geometric sequence, $\dfrac{t_n}{t_{n-1}}=r$, for all $n \geq 2$.

This indicates that the ratio between any pair of consecutive terms in a geometric sequence is constant with the value of $r$. We can use this algebraic expression to determine the common ratio from the terms in the sequence and to check if a sequence is geometric or not.

### Example 2

!!! info ""

    Consider the geometric sequence beginning with $54,~72,~96,\dots$

    <!-- -->

    a.  Find the next term in the sequence.
    b.  Write a recursion formula for the sequence.

#### Solution — Part A

Before we can find the next term, we need to determine the common ratio $r$.

**Step 1: Find the common ratio, $r$**

The common ratio is obtained by dividing a term by the previous term for any pair of consecutive terms in the sequence.

$r = \dfrac{t_n}{t_{n-1}}$

Let's use $t_1$ and $t_2$. We get

$\begin{aligned} r&= \dfrac{t_2}{t_1} \\ &= \dfrac{72}{54} \\ & = \dfrac{4}{3} \end{aligned}$

Note: Since this is a geometric sequence, if we check $t_3$ divided by $t_2$, we would obtain the same ratio as well. We have that

$\dfrac{t_3}{t_2} = \dfrac{96}{72} = \dfrac{4}{3}$

**Step 2: Use the common ratio to find the next term**

$t_4 = \dfrac43t_3$

Therefore,

$\begin{aligned} t_4&=\dfrac43(96)\\ &= 128\end{aligned}$

Therefore, the next term of the sequence is $128$.

#### Solution — Part B

Recall part b) Write a recursion formula for the sequence beginning with $54,~72,~96,\dots$.

Since we now know the common ratio, we can write the recursion formula quite quickly.

$r=\dfrac43$

Each term is $\dfrac{4}{3}$ times the previous term. And we need to include the initial term in order to specify this particular sequence.

So the recursion formula is $t_1=54$, $t_n=\dfrac43t_{n-1}$ for $n \ge 2$.

### Check Your Understanding 1

#### Question

A geometric sequence begins with the terms $-5,~15,-45, \ldots$. Determinte the next term. Leave your answer as a fraction if needed.

??? success "Answer"

    The next term in the sequence is $135$.

    **Feedback**

    $-5,~15,-45, \ldots$, each term is $-3$ times the previous term.

    This can be verified by calculating:

    $\begin{aligned} r &= \dfrac{t_2}{t_1} \\ &= \dfrac{15}{-5} \\ &= -3\end{aligned}$

    So the next term in the sequence, $t_4$, is $-45(-3) = 135$.

### Example 3

!!! info ""

    Identify whether or not each sequence is geometric. For the sequences that are geometric, state the common ratio $r$.

    <!-- -->

    a.  $2,~12,~72,~432,\dots$
    b.  $7,-14,~42,-168,\dots$
    c.  $48,-12,~3,-0.75,\dots$

Consider each pair of consecutive terms. If the sequence is geometric, the ratios of consecutive pairs of terms, $\dfrac{t_n}{t_{n-1}}$, will be constant.

#### Solution — Part A:

$2,~12,~72,~432,\dots$

<!-- -->

-   $\dfrac{t_2}{t_1}=\dfrac{12}2$, or $6$
-   $\dfrac{t_3}{t_2}=\dfrac{72}{12}$, or $6$
-   $\dfrac{t_4}{t_3}=\dfrac{432}{72}$, or $6$

Each pair of consecutive terms has the same ratio.

The sequence is geometric, with $r=6$.

#### Solution — Part B:

$7,-14,~42,-168,\dots$

<!-- -->

-   $\dfrac{t_2}{t_1}=\dfrac{14}{-7}$, or $-2$
-   $\dfrac{t_3}{t_2}=\dfrac{-42}{14}$, or $-3$

These pairs of terms do not have the same ratio.

The sequence is not geometric.

#### Solution — Part C:

$48,-12,~3,-0.75,\dots$

<!-- -->

-   $\dfrac{t_2}{t_1}=\dfrac{-12}{48}$, or $-\dfrac14$
-   $\dfrac{t_3}{t_2}=\dfrac{3}{-12}$, or $-\dfrac14$
-   $\dfrac{t_4}{t_3}=\dfrac{-0.75}{3}$, or $-\dfrac14$

Each pair of consecutive terms has the same ratio.

This sequence is geometric, with $r=-\dfrac14$, or $r=-0.25$.

### Example 4

!!! info ""

    Is the sequence $4,~6,~9,~13,\dots$arithmetic, geometric, or neither?

??? success "Solution"

    !!! info ""

        Recall

        An arithmetic sequence is a sequence in which the difference between consecutive terms is constant. This common difference is denoted by $d$.

    **Step 1: Check the difference between consecutive terms**

    $t_2-t_1=6-4$, or $2$

    $t_3-t_2=9-6$, or $3$

    Since the first two differences are not equal, there is no need to check the last pair of terms.

    There is not a common difference between consecutive terms and so this sequence is **not** arithmetic.

    **Step 2: Check the ratio between consecutive terms**

    $\dfrac{t_2}{t_1}=\dfrac64$, or $\dfrac32$

    $\dfrac{t_3}{t_2}=\dfrac96$, or $\dfrac32$

    $\dfrac{t_4}{t_3}=\dfrac{13}9$, which is not equal to $\dfrac32$

    There is no common ratio between consecutive terms and so this sequence is **not** geometric.

    Therefore, the sequence $4,~6,~9,~13,\dots$ is neither arithmetic nor geometric.

### Check Your Understanding 2

#### Question

Categorize the following sequences as either arithmetic, geometric, or neither.

<!-- -->

a.  $5,-10,~20,-40, \ldots$
b.  $-6,-4,-2,~1, \ldots$
c.  $0.1,-0.2,~0.3,-0.4,\ldots$
d.  $\dfrac{1}{2},~\dfrac{1}{3},~\dfrac{2}{9},~\dfrac{4}{27}, \ldots$
e.  $36,~24,~16,~12, \ldots$
f.  $320,-80,~20,-5, \ldots$
g.  $-0.4,-0.8,-1.2,-1.6, \ldots$

??? success "Answer"

    <!-- -->

    a.  Geometric
    b.  Neither
    c.  Neither
    d.  Geometric
    e.  Neither
    f.  Geometric
    g.  Arithmetic

    **Feedback**

    <!-- -->

    a.  $5,-10,~20,-40, \ldots$ has common ratio $r=-2$.
    b.  $-6,-4,-2,~1, \ldots$
    c.  $0.1,-0.2,~0.3,-0.4,\ldots$
    d.  $\dfrac{1}{2},~\dfrac{1}{3},~\dfrac{2}{9},~\dfrac{4}{27}, \ldots$ has common ratio $r=\dfrac{2}{3}$
    e.  $36,~24,~16,~12, \ldots$
    f.  $320,-80,~20,-5, \ldots$ has common ratio $r=-\dfrac{1}{4}$
    g.  $-0.4,-0.8,-1.2,-1.6, \ldots$ has common difference $d=-0.4$

#### Interactive Version

[Identify Arithmetic and Geometric Sequences](https://ggbm.at/nnry9amq)

## The General Term of a Geometric Sequence

### The General Term

In an earlier lesson, we developed the general term for an arithmetic sequence. Now we're going to do the same for a geometric sequence.

!!! info ""

    Recall

    The general term of a sequence is an expression that is used to calculate each term in the sequence, $t_n$, directly from its term number, $n$.

No recursion formula is needed. That is, it is a way to define the terms in the sequence that does not depend on any of the previous terms.

### Example 5

!!! info ""

    A computer virus infects two computers in its first iteration. In each subsequent iteration, the previously infected computers infect three more computers. Let the terms of the sequence $t_n$ represent the number of computers that are newly infected in the $n$<sup>th</sup> iteration of the virus.

    Determine the formula for the general term, $t_n$.

??? success "Solution"

    **Iteration 1**

    Since two computers are affected in the first iteration, term one is $2$.

    $t_1=2$

    [:material-image-outline: Figure: Two infected computers (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-03/SS2-03-P3/ComputerVirusInfect-1.svg){ .figure-link }

    **Iteration 2**

    In the next iteration, each of the two computers produces three more infected computers. So term two is $6$. But for now, let's write it as

    $t_2=2 \times 3$

    [:material-image-outline: Figure: Each of the two infected computers spreads the virus to 3 more computers. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-03/SS2-03-P3/ComputerVirusInfect-2.svg){ .figure-link }

    **Iteration 3**

    In the third iteration, each of the $6$ computers from iteration two produced three more infected computers. So term three is equal to $18$, which can be written as

    $\begin{aligned}t_3& =(2 \times 3) \times 3 \\ &= 2 \times 3^2\end{aligned}$

    [:material-image-outline: Figure: Each newly infected computer spreads the virus to three more computers. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-03/SS2-03-P3/ComputerVirusInfect-3.svg){ .figure-link }

    <small>Source: Computer Virus - bagotaj/iStock/Getty Images</small>

    We've already seen that in each iteration, because of how the computer virus spreads, three times as many computers are infected as in the previous iteration. So each term is $3$ times the previous term. This is a geometric sequence.

    We can use this observation to generate a few more terms.

    | Iteration Number | Term | Can be re-written as... |
    | --- | --- | --- |
    | $1$ | $t_1=2$ |   |
    | $2$ | $t_2=2 \times 3$ |   |
    | $3$ | $t_3=(2 \times 3)\times 3$ | $t_3=2 \times 3^2$ |
    | $4$ | $t_4=(2 \times 3^2) \times 3$ | $t_4=2 \times 3^3$ |
    | $5$ | $t_5=(2 \times 3^3) \times 3$ | $t_5=2 \times 3^4$ |

    We can also go back and rewrite the first two terms so that they appear similar to the rest.

    | Iteration Number | Term | Can be re-written as... |
    | --- | --- | --- |
    | $1$ | $t_1=2$ | $t_1=2 \times 3^0$ |
    | $2$ | $t_2=2 \times 3$ | $t_2=2 \times 3^1$ |
    | $3$ | $t_3=(2 \times 3)\times 3$ | $t_3=2 \times 3^2$ |
    | $4$ | $t_4=(2 \times 3^2) \times 3$ | $t_4=2 \times 3^3$ |
    | $5$ | $t_5=(2 \times 3^3) \times 3$ | $t_5=2 \times 3^4$ |

    Each term is $2$ multiplied by a power of $3$. And the exponent on the $3$ is always $1$ less than the term number. So the general term for the sequence, or for the number of computers infected in the $n$<sup>th</sup> iteration, is $t_n=2 \times 3^{n-1}$.

### Developing a General Term

We were able to develop the general term for one particular geometric sequence. Now let's see if we can come up with an even more general formula that works for any geometric sequence.

To do this, let $t_1=a$.

We'll also use the fact that the recursion formula for a geometric sequence is $t_n=rt_{n-1}$ for $n \ge 2$, where $r$ is the common ratio.

Next, let's develop some of the other terms. By the recursive definition,

$\begin{aligned} {t_2} & = rt_1 \\ & \;= ra \\ & \;= ar \end{aligned}$

$\begin{aligned} t_3&= rt_2 \\ &\;= r(ar) \\ &\;= ar^2 \end{aligned}$

$\begin{aligned} t_4&= rt_3 \\ &= r(ar^2) \\ &= ar^3 \end{aligned}$

At this point, you've probably noticed a pattern. Let's find one more term, and then we can try to generalize it.

$\begin{aligned} t_5&= rt_4 \\ &= r(ar^3) \\ & = ar^4 \end{aligned}$

We found that the terms of a geometric sequence with $t_1=a$ and common ratio $r$ are

$a,~ar,~ar^2,~ar^3,~ar^4,\dots$

Each term consists of $a$ times a power of $r$, and the exponent on $r$ is $1$ less than the term number. This gives us our general term.

!!! info ""

    The general term for a geometric sequence is $t_n=ar^{n-1}$, where $a$ is $t_1$ and $r$ is the common ratio.

Next, we will see more examples of geometric sequences, as well as another way to represent them.

### Special Cases

Recall that the definition of a geometric sequence states that $r \ne 0$.

$r$ is allowed to equal $1$, but it does produce a unique case.

If $r =1$:

<!-- -->

-   Each term is obtained by multiplying the previous term by $1$, which doesn't change anything. So, all of the terms in the sequence are equal to the first term.
-   General term: $t_n=a(1)^{n-1}$, or $t_n=a$. This makes sense since it means that every term in the sequence has a value of $a$.

Another special case involves $a$. If $a=0$:

<!-- -->

-   The next term will be $0$ no matter what the value of $r$ is. In fact, all of the terms in the sequence are $0$.
-   General term: $t_n=0(r^{n-1})$, so $t_n=0$. This is just another way of saying that every term in the sequence is $0$, as we noted before.

### Geometric Sequences and Exponential Functions

If we have the general term for a sequence, we can also write a sequence as a discrete function or a function with the domain restricted to the natural numbers. Simply replace $t_n$ with $f(x)$, and replace $n$ with $x$.

Since the **general term** of a geometric sequence is $t_n=ar^{n-1}$, the **d****iscrete function** representing a geometric sequence is $f(x)=ar^{x-1}$, with $x \in \mathbb{N}$.

Let's look at the graph of the sequence, $t_n=2 \times 3^{n-1}$, which can be thought of as the graph of the discrete function, $f(x)=2 \times 3^{x-1}$ with $x \in \mathbb{N}$.

Graph of $t_n=2 \times 3^{n-1}$ or $f(x)=2 \times 3^{x-1}$ with $x \in \mathbb{N}$:

![Four points are plotted at (1,2), (2,6), (3,18), and (4,54).](../../../assets/cemc/sequences-series-and-financial-literacy/d8853d70-geometric-seql-1.svg)

The independent variable is the term number, and the dependent variable represents the terms in the sequence. Notice that the points aren't joined since only positive whole numbers of $x$ are possible.

Let's compare this with the graph of the related function, $f(x)=2 \times 3^{x-1}$ with $x \in \mathbb{R}$.

Graph of $f(x)=2 \times 3^{x-1}$ with $x \in \mathbb{R}$:

![A line is drawn through the four points.](../../../assets/cemc/sequences-series-and-financial-literacy/1dba6251-geometric-seql-2.svg)

This graph forms a curve. However, you may notice that all of the points that are found in the graph of the discrete function lie on this graph as well. From its shape and equation, we can identify $f(x)$ is an exponential function. You may have learned about this type of function already.

### Discrete Exponential Functions

!!! info ""

    An exponential function is a function of the form $f(x)=ab^x$, where $a \ne 0$, $b \gt 0$, $b \ne 1$.

The key feature is that the argument, or input of the function $x$, is found as part of an exponent.

So, $f(x)=ar^{x-1}$, where $a \ne 0$, $r \gt 0$, $r \ne 1$ is a type of exponential function. And in fact, it is an exponential function that looks very much like the general term for a geometric sequence.

!!! info ""

    Discrete exponential functions, which are exponential functions where the domain is limited to the natural numbers, produce geometric sequences.

    The function $f(x)=ar^{x-1}$, where $x \in \mathbb{N}$ represents the geometric sequence with $t_1=a$ and common ratio $r$.

As you learn more about exponential functions, you will find that the function $f(x)=ar^{x-1}$, where $x \in \mathbb{R}$, can only be graphed if $r \gt 0$.

However, if the domain is restricted to $x \in \mathbb{N}$, $f(x)=ar^{x-1}$ can be graphed when $r \gt 0$ and $r \lt 0$.

Let's see an example of this.

### Example 6

!!! info ""

    Calculate and sketch a graph of the first four terms of the sequence $t_n=20\left(-\dfrac12\right)^{n-1}$ .

??? success "Solution"

    Since we have been given the general term, one way to find the first four terms is to simply substitute into the formula.

    **Method 1 — Substitute into the formula**

    Substitute $n=1$ for $t_1$. We get

    $\begin{aligned} t_1 &= 20\left(-\dfrac12 \right)^{1-1} \\ &=20\left(-\dfrac12 \right)^0 \\ &= 20 \end{aligned}$

    Similarly, substitute $n=2$ for $t_2$. We get

    $\begin{aligned} t_2 &= 20\left(-\dfrac12 \right)^{2-1} \\ &=20\left(-\dfrac12 \right) \\ &= -10 \end{aligned}$

    For $t_3$, substitute $n=3$. After simplifying and evaluating, we obtain the following:

    $\begin{aligned} t_3 &= 20\left(-\dfrac12 \right)^{3-1} \\ &=20\left(-\dfrac12 \right)^2 \\ &= 20 \left(\dfrac14\right) \\ &= 5 \end{aligned}$

    And finally, for $t_4$, substitute $n=4$. Again, simplify the exponent, evaluate the power, and multiply to obtain the following:

    $\begin{aligned} t_4 &= 20\left(-\dfrac12 \right)^{4-1} \\ &=20\left(-\dfrac12 \right)^3 \\ &= 20 \left(-\dfrac18\right) \\ &= -\dfrac{20}8 \\ &= -\dfrac52 \end{aligned}$

    Therefore, the first four terms of the sequence are $20$, $-10$, $5$, and $-\dfrac52$.

    Another way to find these four terms is to use the initial term in the common ratio.

    **Method 2 — Use the initial term and common ratio**

    Since the formula $t_n=20\left(-\dfrac12\right)^{n-1}$ is in the form $t_n=ar^{n-1}$, we know that the sequence is a geometric sequence with $a=20$, $r=-\dfrac12$.

    $t_1$ is just $a$, or

    $t_1=20\\[0.75em]$

    $t_2$ is $-\dfrac{1}{2}$ times $t_1$, which is

    $\begin{aligned} t_2 &= -\dfrac12t_1 \\[0.75em] &= -\dfrac12(20) \\[0.75em] &= -10 \end{aligned}$

    $t_3$ is $-\dfrac{1}{2}$ times $t_2$, which is

    $\begin{aligned} t_3 &= -\dfrac12t_2 \\[0.75em] &= -\dfrac12(-10) \\[0.75em] &= 5 \end{aligned}$

    And $t_4$ is $-\dfrac{1}{2}$ times $t_3$, which is

    $\begin{aligned} t_4 &= -\dfrac12t_3 \\[0.75em] &= -\dfrac12(5) \\[0.75em] &= - \dfrac52 \end{aligned}$

    Therefore, the first four terms of the sequence are $20$, $-10$, $5$, and $-\dfrac52$. These are the same four terms that we found earlier. Depending on the terms we are asked to find, this method may be quicker once we recognize that the sequence is geometric.

    The graph of the first four terms of the sequence consists of these four points: $t_1=20$, $t_2=-10$, $t_3=5$, and $t_4=-\dfrac52$.

    ![Graph with the points (1,20), (2,negative 10), (3,5), and (4,negative 2.5).](../../../assets/cemc/sequences-series-and-financial-literacy/d32f4ceb-Example6.svg)

    Note: It was possible to produce a graph of the sequence even though it wouldn't be possible to graph the related function, $f(x)=20\left(-\dfrac12\right)^{x-1}$where $x \in \mathbb{R}$.

### Check Your Understanding 3

#### Question

For the sequence $t_n=\dfrac{1}{8}(4)^{n-1}$, calculate term $8$.

??? success "Answer"

    The value of $t_8$ is $2048$.

    **Feedback**

    To find term $8$, substitute $n=8$ into the general term:

    $\begin{aligned} t_8 &= \dfrac{1}{8}(4)^{n-1} \\ &= \dfrac{1}{8}(4)^7 \\ &= 2048\end{aligned}$

    Therefore, $t_8$ is $2048$.

### Example 7

!!! info ""

    Which of the following general terms represent geometric sequences?

    <!-- -->

    a.  $t_n=5^{n-3}$
    b.  $t_n=8+2n$
    c.  $t_n=(n+2)(n-3)$
    d.  $t_n=10(-8)^{n-1}$
    e.  $t_n=-6\left(\dfrac13\right)^n$

**Solution — Part A**

$t_n=5^{n-3}$ represents a geometric sequence because the related discrete function $f(x)=5^{x-3}$ is an exponential function.

It is also possible to write the general term in the form $t_n=ar^{n-1}$ using exponent laws:

$\begin{aligned} t_n &= 5^{n-3}\\ &= 5^{n-1}(5)^{-2} \\ &= 5^{n-1}\left(\frac1{25}\right) \\ &= \dfrac1{25}(5)^{n-1} \end{aligned}$

This sequence is geometric with $a=\dfrac1{25}$, $r=5$.

**Solution — Part B**

$t_n=8+2n$ does **not** represent a geometric sequence because the related discrete function $f(x)=8+2x$ is linear.

(In fact, this sequence is arithmetic.)

**Solution — Part C**

$t_n=(n+2)(n-3)$ does **not** represent a geometric sequence because the related discrete function $f(x)=(x+2)(x-3)$ is quadratic.

**Solution — Part D**

$t_n=10(-8)^{n-1}$ represents a geometric sequence because its general term is written in the form $t_n=ar^{n-1}$\
($a=10$ and $r=-8$).

**Solution — Part E**

$t_n=-6\left(\dfrac13\right)^n$represents a geometric sequence because the related discrete function $f(x)=-6\left(\dfrac13\right)^x$ is an exponential function.

It is also possible to write the general term in the form $t_n=ar^{n-1}$ using exponent laws:

$\begin{aligned} t_n &= -6\left(\dfrac13\right)^n\\ &= -6 \left(\dfrac13\right)^1\left(\dfrac13\right)^{n-1}\\ &= -2\left(\dfrac13\right)^{n-1} \end{aligned}$

This sequence is geometric with $a=-2$ and $r=\dfrac13$.

Note that it is also possible to answer this question by generating some terms of the sequence, and checking if the ratio between consecutive terms is constant.

The next example will involve determining the general term for a geometric sequence.

### Example 8

!!! info ""

    Consider the geometric sequence $\dfrac2{25},~-\dfrac25,~2,~-10,\dots$ What is $t_{13}$?

??? success "Solution"

    It is possible to solve this by finding $t_5$, then $t_6$, and so on.

    However, it is more efficient to find a formula for the general term and use it to find $t_{13}$.

    **Step 1: Find the general term**

    Since the series is geometric, the general term will be of the form $t_n=ar^{n-1}$.

    $a=\dfrac2{25}$, since $t_1=\dfrac2{25}$

    $r$ is the common ratio between consecutive terms.

    It is possible to calculate $r$ by calculating one of the following: $\dfrac{t_2}{t_1}$, $\dfrac{t_3}{t_2}$, or $\dfrac{t_4}{t_3}$.

    Here, I've chosen the calculation that seems the most straightforward: $\begin{aligned} \dfrac{t_4}{t_3} &= \dfrac{-10}{2} \\ &= -5 \end{aligned}$

    So $r=-5$.

    Thus, the general term of the sequence is $t_n=\dfrac2{25}(-5)^{n-1}$.

    **Step 2: Find $t_{13}$**

    Substitute $n=13$ into the general term.

    $\begin{aligned} t_{13}&=\dfrac2{25}(-5)^{13-1} \\ &= \dfrac2{25}(-5)^{12}\\ &= \dfrac2{25}(244~140~625) \\ &= 19~531~250 \end{aligned}$

    Therefore, the geometric sequence $\dfrac2{25},~-\dfrac25,~2,~-10,\dots$ has $t_{13}=19~531~250$.

### Try This Revisited

Let's use what we've learned about geometric sequences to answer the Try This problem from the beginning of the lesson. The Sierpinski triangle is a type of fractal.

!!! info ""

    Here are the first four iterations of the Sierpinski triangle.

    ![First triangle is completely dark, second triangle is divided into four triangles where the middle one is light, third triangle all the dark triangles from the second triangle are divided into four triangles again where the middle one is light, and so on with the fourth triangle.](../../../assets/cemc/sequences-series-and-financial-literacy/bfedb4a9-sierpinski.svg)

    <small>Source: Sierpinski Triangle - alejomiranda/iStock/Getty Images</small>

    Each image can be created by altering the previous image in the same way. The first iteration can be seen as an equilateral triangle that is $100 \%$ dark. In subsequent iterations, the large triangle is covered by smaller, white, equilateral triangles. The percentage of the large triangle that is dark decreases from iteration to iteration.

    After the $11$<sup>th</sup> iteration, what percentage of the Sierpinski triangle is dark?

??? success "Solution"

    This question would be difficult to answer, even if we could see the $11$<sup>th</sup> iteration of the triangle. And producing the diagram of the $11$<sup>th</sup> iteration is extremely complex. So let's see if we can use the images we already have and identify some patterns.

    Let the sequence $t_n$ represent the percentage of the $n$<sup>th</sup> iteration of the Sierpinski triangle that is dark. If we can identify the general term for the sequence, we'll be able to find the $11$<sup>th</sup> term without having to draw any more triangles.

    **First Iteration**

    As mentioned earlier, the first iteration is $100 \%$ dark.

    **![First iteration of sierpinski triangle](../../../assets/cemc/sequences-series-and-financial-literacy/cff5c66d-sierpinski-iterations-1.svg)**

    So, we have that

    $t_1=100$

    **Second Iteration**

    The second iteration is created by dividing the triangle into $4$ smaller congruent equilateral triangles. $3$ of these $4$ triangles are dark.

    **![Second iteration of sierpinski triangle](../../../assets/cemc/sequences-series-and-financial-literacy/319d6227-sierpinski-iterations-2.svg)**

    So $\dfrac{3}{4}$ or $75\%$ of the triangle is dark. Thus, we have

    $t_2=75$ or $t_2=\dfrac34t_1$

    **Third Iteration**

    In the third iteration, each of the dark triangles from the second iteration is divided in the same way.

    ![Second iteration of sierpinski triangle where the top dark triangle is highlighted to show that it also appears in the third iteration.](../../../assets/cemc/sequences-series-and-financial-literacy/09e66d16-sierpinski-iterations-2b.svg)

    Each dark triangle is divided into $4$ smaller congruent equilateral triangles. And $3$ of them remain dark.

    **![Third iteration of sierpinski triangle](../../../assets/cemc/sequences-series-and-financial-literacy/17529ff6-sierpinski-iterations-3b.svg)**

    So $\dfrac{3}{4}$ of the existing dark triangles from the second iteration remain. We can express this by writing

    $t_3=\dfrac34t_2$

    **Fourth Iteration**

    Now let's compare the third and fourth iterations.

    **![Third iteration of sierpinski triangle where the top dark triangle is highlighted to show that it also appears in the fourth iteration.](../../../assets/cemc/sequences-series-and-financial-literacy/9c21a912-sierpinski-iterations-3c.svg)**

    $t_3=\dfrac34t_2$

    As before, $\dfrac{3}{4}$ of the dark triangles from the third iteration remain dark in the fourth iteration.

    ![Fourth iteration of sierpinski triangle](../../../assets/cemc/sequences-series-and-financial-literacy/d3cc7ad7-sierpinski-iterations-4c.svg)

    <small>Source: Sierpinski Triangle - alejomiranda/iStock/Getty Images</small>

    So we get that

    $t_4=\dfrac34t_3$

    Each term in the sequence is $\dfrac34$ multiplied by the preceding term, so $t_n$ represents a geometric sequence.

    This means that the general term will take the form $t_n=ar^{n-1}$.

    And fortunately, we already know the values of both $a$ and $r$.

    The first term of the sequence is $100$, so $a=100$. And the common ratio between the terms, $r= \dfrac34$.

    This means that the general term is $t_n=100\left(\dfrac34\right)^{n-1}$, or $t_n=100(0.75)^{n-1}$.

    We can substitute $n=11$ into the general term, $t_n=100(0.75)^{n-1}$, to find the $11$<sup>th</sup> term and answer the original question.

    $\begin{aligned} t_{11}&=100(0.75)^{11-1} \\ &= 100(0.75)^{10} \\ &\approx 5.6 \end{aligned}$

    Therefore, after the $11$<sup>th</sup> iteration, approximately $5.6 \%$ of the Sierpinski triangle is dark.

    **Graph of $t_n$**

    Here's a graph of the terms in the sequence representing the percentage of each triangle that is dark.

    ![Graph of tn equals 100 times 0.75 to the power of (n-1)](../../../assets/cemc/sequences-series-and-financial-literacy/0975d504-try-this-revisit.svg)

    We can see that it decreases from iteration to iteration. The points follow the pattern of an exponential function. So the terms will get closer and closer to $0$, but will not actually reach $0$.

### Check Your Understanding 4

#### Question

For the geometric sequence beginning with $8,~56,~392,~2744, \ldots$, complete the formula for the general term.

??? success "Answer"

    $t_n = 8(7)^{n-1}$

    **Feedback**

    The general term of a geometric sequence takes the form $t_n=ar^{n-1}$.

    $a=8$, since the first term in the sequence is $8$.

    Each term is $7$ times the previous term, so $r=7$.

    Note that $r$ can also be calculated by finding the ratio between consecutive terms. For example, $\dfrac{t_2}{t_1} = \dfrac{56}{8}$, which reduces to $7$.

    So, the general term of the sequence is $t_n = 8(7)^{n-1}$.

### Summary of Arithmetic and Geometric Sequences

Two of the most commonly used types of sequences are arithmetic and geometric sequences. You should now have seen many examples of both of these.

Here is a summary of some key features of each:

|   | Arithmetic Sequence | Geometric Sequence |
| --- | --- | --- |
| Description | A sequence in which each term (after the first) is obtained by adding a constant to the previous term. That is, the difference between consecutive terms is constant. | A sequence in which each term (after the first) is obtained by multiplying the previous term by a constant. That is, the ratio between consecutive terms is constant. |
| Recursion Formula | $t_1=a$, $t_n=t_{n-1}+d$ for $n \ge 2$ | $t_1=a$, $t_n=rt_{n-1}$ for $n \ge 2$ |
| General Term | $t_n=a+(n-1)d$ | $t_n=ar^{n-1}$ |

### Check Your Understanding 5

#### Question

Match each item from the following two lists that describe the same sequence. The sequences are either geometric or arithmetic and all begin with $t_1=60$.

<!-- -->

1.  $60,~30,~15,\ldots$
2.  $t_1=60$, $t_n=-2t_{n-1}$ for $n\geq2$
3.  $60,~180,~540, \ldots$
4.  Each term after the first is two times the preceding term.
5.  $60,~20,~\dfrac{20}{3}, \ldots$
6.  Each term after the first is two less than the preceding term.
7.  $60,~63,~66,~69, \ldots$
8.  $t_1=60$, $t_n=\dfrac{2}{3} t_{n-1}$ for $n \geq 2$

<!-- -->

a.  $t_n=60 \left( \dfrac{2}{3} \right)^{n-1}$
b.  $t_n=60(-2)^{n-1}$
c.  $t_n=60 \left( \dfrac{1}{2} \right)^{n-1}$
d.  $t_1 = 60$, $t_n=3t_{n-1}$ for $n \geq 2$
e.  $t_n=60(2)^{n-1}$
f.  $t_n=60 \left( \dfrac{1}{3} \right)^{n-1}$
g.  $t_n=60-2(n-1)$
h.  $t_1=60$, $t_n = t_{n-1} +3$ for $n \geq 2$

??? success "Answer"

    <!-- -->

    1.  $60,~30,~15,\ldots$ matches with option c) $t_n=60 \left( \dfrac{1}{2} \right)^{n-1}$
    2.  $t_1=60$, $t_n=-2t_{n-1}$ for $n\geq2$ matches with option b) $t_n=60(-2)^{n-1}$
    3.  $60,~180,~540, \ldots$ matches with option d) $t_1 = 60$, $t_n=3t_{n-1}$ for $n \geq 2$
    4.  Each term after the first is two times the preceding term matches with option e) $t_n=60(2)^{n-1}$
    5.  $60,~20,~\dfrac{20}{3}, \ldots$ matches with option f) $t_n=60 \left( \dfrac{1}{3} \right)^{n-1}$
    6.  Each term after the first is two less than the preceding term matches with option g) $t_n=60-2(n-1)$
    7.  $60,~63,~66,~69, \ldots$ matches with option h) $t_1=60$, $t_n = t_{n-1} +3$ for $n \geq 2$
    8.  $t_1=60$, $t_n=\dfrac{2}{3} t_{n-1}$ for $n \geq 2$ matches with option a) $t_n=60 \left( \dfrac{2}{3} \right)^{n-1}$

    **Feedback**

    The following hints are given for each item in both lists.

    <!-- -->

    1.  $60,~30,~15,\ldots$:\
        Each term in the sequence is half the previous term.
    2.  $t_1=60$, $t_n=-2t_{n-1}$ for $n\geq2$:\
        This describes the geometric sequence, $60,-120,~240, \ldots$.
    3.  $60,~180,~540, \ldots$:\
        This is geometric sequence with $r=3$.
    4.  Each term after the first is two times the preceding term:\
        This describes the sequence $60,~120,~240,\ldots$.
    5.  $60,~20,~\dfrac{20}{3}, \ldots$:\
        Each term in this sequence is one-third of the previous term.
    6.  Each term after the first is two less than the preceding term: \
        This describes the sequence $60,~58,~56,\ldots$.
    7.  $60,~63,~66,~69, \ldots$:\
        This is an arithmetic sequence with $d=3$.
    8.  $t_1=60$, $t_n=\dfrac{2}{3} t_{n-1}$ for $n \geq 2$:\
        This describes the geometric sequence $60,~40,~\dfrac{40}{3}, \ldots$.

    <!-- -->

    a.  $t_n=60 \left( \dfrac{2}{3} \right)^{n-1}$:\
        This is a geometric sequence with $r=\dfrac{2}{3}$.
    b.  $t_n=60(-2)^{n-1}$:\
        This is a geometric sequence with $r=-2$.
    c.  $t_n=60 \left( \dfrac{1}{2} \right)^{n-1}$:\
        This is a geometric sequence with $r=\dfrac{1}{2}$.
    d.  $t_1 = 60$, $t_n=3t_{n-1}$ for $n \geq 2$:\
        Each term in this sequence is $3$ times the previous term.
    e.  $t_n=60(2)^{n-1}$:\
        This is a geometric sequence with $r=2$.
    f.  $t_n=60 \left( \dfrac{1}{3} \right)^{n-1}$:\
        This is a geometric sequence with $r=\dfrac{1}{3}$.
    g.  $t_n=60-2(n-1)$:\
        This is an arithmetic sequence with $d=-2$.
    h.  $t_1=60$, $t_n = t_{n-1} +3$ for $n \geq 2$:\
        Each term in this sequenec is $3$ greater than the previous term.

#### Interactive Version

[Representing Sequences](https://ggbm.at/eu8nvdnu)

## Working With the General Term

In this section, we will be discussing more complicated examples involving geometric sequences and their general terms.

### Example 9

!!! info ""

    A scientist has a petri dish full of single-celled organisms. Every hour, these organisms split, so that there are twice as many of them. In hour $5$, there are $2400$ single-celled organisms in the dish.

    How many organisms were in the dish in hour $1$?

??? success "Solution"

    Consider the sequence, where $t_n$ represents the number of single-celled organisms in the dish in hour $n$.

    Each term in this sequence is two times the previous term, since every hour the number of organisms doubles.

    So the sequence is geometric, with $r=2$. We are also given that $t_5=2400$.

    To find the number of organisms in the dish in hour $1$, we need to find $t_1$, or $a$. To do this, substitute into the general term for a geometric sequence:

    $\begin{aligned}t_n &= ar^{n-1} \\ t_5 &= a(2)^{5-1} \\ 2400 &= a(2^4) \\ 2400 &= 16a \\ a &= 150\end{aligned}$

    Therefore, there were $150$ single-celled organisms in the petri dish in hour $1$.

### Example 10

!!! info ""

    Find $t_7$ in the geometric sequence that has $t_1=-4$ and $t_{10}=-7~812~500$.

??? success "Solution"

    If we find the general term, which is written in the form $t_n=ar^{n-1}$ for a geometric sequence, we can use it to calculate $t_7$. Use the two given terms to determine the values of both $a$ and $r$.

    In this sequence, $a=-4$ (since $t_1=-4$).

    We are also given that $t_{10}=-7~812~500$.

    In a geometric sequence, $t_{10}=ar^9$, and so in this particular sequence, $t_{10}=-4r^9$.

    This leads to the equation $-4r^9=-7~812~500$, which can be solved for $r$.

    Divide both sides of the equation by $-4$:

    $$
    r^9=1~953~125
    $$

    Take the $9$<sup>th</sup> root of both sides. Use the $n$<sup>th</sup> root button on your calculator.

    **[:material-image-outline: Figure: nth root button on a calculator (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-03/SS2-03-P4/Root.jpg){ .figure-link }**

    <small>Source: Calculator - elsen029/iStock/Getty Images</small>

    Since $9$ is odd, there will only be one (positive) answer:

    $$
    \begin{align*} r &=\sqrt[9]{1~953~125} \\ r&=5 \end{align*}
    $$

    The general term for a geometric sequence with $t_1=-4$ and $t_{10}=-7~812~500$ is $t_n=-4(5)^{n-1}$.

    Now that we know the general term, substitute $n=7$ to find $t_7$.

    $\begin{aligned} t_7&=-4(5)^{7-1} \\ &= -4(5)^6 \\ &= -4(15~625)\\ &=-62~500 \end{aligned}$

    Therefore, a geometric sequence with $t_1=-4$ and $t_{10}=-7~812~500$ has $t_7=-62~500$.

### Example 11

!!! info ""

    Find $t_4$ in the geometric sequence with $t_7=648$ and $t_{11}=128$.

For this sequence, we are not given the initial term. So we will start by trying to determine $r$.

**Step 1: Determine the value of $r$**

We know that, for any geometric sequence, $t_7=ar^6$ and $t_{11}=ar^{10}$.

The ratio of these two terms is $\dfrac{t_{11}}{t_7}=\dfrac{ar^{10}}{ar^6}$, which simplifies to:

$$
\dfrac{t_{11}}{t_7}=r^4 \tag{1}
$$

We are given the values $t_7=648$ and $t_{11}=128$, so we can also write that $\dfrac{t_{11}}{t_7}=\dfrac{128}{648}$, which simplifies to:

$$
\dfrac{t_{11}}{t_7}=\dfrac{16}{81} \tag{2}
$$

Since both equations $(1)$ and $(2)$ represent the same ratio, we can set them equal to each other:

$r^4=\dfrac{16}{81}$

Take the $4$<sup>th</sup> root of both sides of the equation to solve for $r$.\
Since $4$ is even, there will be two solutions (one positive and one negative):

$$
\begin{align*} r&=\pm \sqrt[4]{\dfrac{16}{81}} \\ r&=\pm \dfrac{\sqrt[4]{16}}{\sqrt[4]{81}} \\ r&=\pm \dfrac23 \end{align*}
$$

**Step 2: Use the possible values of $r$ to find $a$**

There are two cases to consider.

**Case 1:** $r$ is positive

$t_7=ar^6$, so $ar^6=648$. Substituting $r=\dfrac23$, we get:

$$
\begin{align*} a\left(\dfrac23\right)^6&=648 \\ a\left(\dfrac{64}{729}\right)&= 648 \\ a &= 648 \left(\dfrac{729}{64}\right) \\ a &= \dfrac{59~049}8 \end{align*}
$$

**Case 2:** $r$ is negative

Since the exponent $6$ is even, we will get the same solution for $a$ when we solve $a\left(-\dfrac23\right)^6=648$.

Therefore, the general term for the sequence is either:

$t_n=\dfrac{59~049}8\left(\dfrac23\right)^{n-1}$ or $t_n=\dfrac{59~049}8\left(-\dfrac23\right)^{n-1}$

**Step 3: Use the general term(s) to find** $t_4$

Since there are two possible general terms for the sequence, there may also be two different values of $t_4$.

For $t_n=\dfrac{59~049}8\left(\dfrac23\right)^{n-1}$:

$\begin{aligned} t_4&=\dfrac{59~049}8\left(\dfrac23\right)^{4-1} \\ &=\dfrac{59~049}8\left(\dfrac23\right)^{3}\\ &= \dfrac{59~049}8\left(\dfrac8{27} \right) \\ &= 2187 \end{aligned}$

For $t_n=\dfrac{59~049}8\left(-\dfrac23\right)^{n-1}$:

$\begin{aligned} t_4&=\dfrac{59~049}8\left(-\dfrac23\right)^{4-1} \\ &=\dfrac{59~049}8\left(-\dfrac23\right)^{3}\\ &= \dfrac{59~049}8\left(-\dfrac8{27} \right) \\ &= -2187 \end{aligned}$

Therefore, a geometric sequence with $t_7=648$ and $t_{11}=128$ has $t_4=2187$ or $t_4=-2187$.

!!! info ""

    **Note:**

    When $r$ is negative (i.e., $r \lt 0$), the sequence alternates between positive and negative terms. That is, all odd-numbered terms have one sign, while all even-numbered terms have the opposite sign.

    So if $r$ is negative and $t_7$ is positive, we can expect $t_4$ to be negative, (as seen in the previous example).

### Check Your Understanding 6

#### Question

Determine the value of $r$ for the geometric sequence with:

$t_4=-45$, $t_{11}=98~415$.

??? success "Answer"

    The value of $r$ is $-3$.

    **Feedback**

    For any geometric sequence, $t_4 = ar^3$ and $t_{11} = ar^{10}$.

    The ratio of these two terms is $\dfrac{t_{11}}{t_4} = \dfrac{ar^{10}}{ar^3}$, which simplifies to $\dfrac{t_{11}}{t_4} = r^7$.

    Since $t_4 = -45$ and $t_{11}=98~415$, we can also write that $\dfrac{t_{11}}{t_4} = \dfrac{98~415}{-45}$, which simplfies to $\dfrac{t_{11}}{t_4} = -2187$.

    This means that $r^7 = -2187$.

    Take the $7$<sup>th</sup> root of both sides of the equation to solve for $r$. There is only one solution since $7$ is odd.

    $\begin{aligned} r &= \sqrt[7]{-2187} \\ r&=-3\end{aligned}$

    Therefore, the value of $r$ is $-3$.

### Example 12

!!! info ""

    A finite sequence has a definite last term, and so the terms can be counted.

    Consider the finite geometric sequence:

    $\dfrac38,~\dfrac34,~\dots,~192$

    How many terms are in this sequence?

??? success "Solution"

    To answer this question, we need to know the term number for the last term, $192$. For this, we'll need the general term.

    **Step 1: Find the general term**

    $a=\dfrac38$, and $r=\dfrac{t_2}{t_1} = \dfrac{\dfrac34}{\dfrac38} = 2$

    Therefore, the general term for the sequence is $t_n=\dfrac38(2)^{n-1}$.

    **Step 2: Find the term number, $n$, for the last term**

    The last term is $t_n=192$, so we need to solve $\dfrac38(2)^{n-1}=192$.

    Multiply both sides by $8$:

    $3(2)^{n-1}=1536$

    Divide both sides by $3$:

    $2^{n-1}=512$

    Write $512$ as a power of $2$:

    $2^{n-1}=512=2^9$

    (If you can't see how to do this right away, try different exponents, i.e., $2^7=128$, $2^8=256$, $2^9=512$.)

    Set the exponents equal to each other:

    $\begin{aligned} n-1&=9 \\ n&=10 \end{aligned}$

    $192$ is the tenth term in the sequence. In other words, the sequence has $10$ terms.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A geometric sequence is a sequence in which each term after the first term is obtained by multiplying the previous term by a common ratio, $r$.

    -   A geometric sequence can be described recursively as $t_n=rt_{n-1}$.

        <!-- -->

        -   This means that $\dfrac{t_n}{t_{n-1}}=r$ for all $n\geq 2$ in a geometric sequence.
        -   To define a particular sequence, the initial term must also be provided.

    -   The general term for a geometric sequence with initial term $a$ and common ratio $r$ is $t_n=ar^{n-1}$.

        <!-- -->

        -   This formula allows us to calculate individual terms in the sequence directly from the term number, $n$.

### Take It With You

A sequence has $t_3=12~500$ and $t_8=128$. Find the general term for this sequence if it is:

<!-- -->

a.  arithmetic.
b.  geometric.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* What is a Geometric Sequence?

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* What is a Geometric Sequence?

<div class="applet" style="aspect-ratio: 805 / 660"><iframe src="https://www.geogebra.org/material/iframe/id/nnry9amq/width/805/height/660/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/nnry9amq)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/nnry9amq](https://ggbm.at/nnry9amq)</small>

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* The General Term of a Geometric Sequence.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* The General Term of a Geometric Sequence.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* The General Term of a Geometric Sequence.

<div class="applet" style="aspect-ratio: 830 / 700"><iframe src="https://www.geogebra.org/material/iframe/id/eu8nvdnu/width/830/height/700/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/eu8nvdnu)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/eu8nvdnu](https://ggbm.at/eu8nvdnu)</small>

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Working With the General Term.

## Exercises

1.  For each of the following geometric sequences, write a recursion formula, write the general term, and find $t_{11}$.

    <!-- -->

    a.  $\dfrac38,~ \dfrac32, ~6, ~24, \ldots$
    b.  $-40, ~20, -10, ~5, \ldots$

2.  For each of the following sequences, determine the general term and find $t_9$:

    <!-- -->

    a.  The geometric sequence with common ratio $r=-3$ and $t_5=27$.
    b.  The geometric sequence with $t_4=\dfrac23$ and $t_5=\dfrac12$.
    c.  The geometric sequence with $t_1=-3$ and $t_4=-375$.
    d.  The geometric sequence with $t_4=48$ and $t_{10}=3072$.

3.  The Koch snowflake is another example of a fractal. Look at the first four iterations of the Koch snowflake shown below. The first iteration has three sides. Each iteration after the first has more sides than the previous iteration, and the side lengths are smaller than in the previous one.

    **Iteration 1**

    ![An equilateral triangle.](../../../assets/cemc/sequences-series-and-financial-literacy/58dd82fe-Q3-1.svg)

    **Iteration 2**

    ![On each side of Iteration 1, a new equilateral triangle is drawn so that the base of the triangle takes up one-third of the side. The bases of the new equilateral triangles are not shown.](../../../assets/cemc/sequences-series-and-financial-literacy/775a0c3a-Q3-2.svg)

    **Iteration 3**

    ![On each side of Iteration 2, a new equilateral triangle is drawn so that the base of the triangle takes up one-third of the side. The bases of the new equilateral triangles are not shown.](../../../assets/cemc/sequences-series-and-financial-literacy/778e35ca-Q3-3.svg)

    **Iteration 4**

    <small>![On each side of Iteration 3, a new equilateral triangle is drawn so that the base of the triangle takes up one-third of the side. The bases of the new equilateral triangles are not shown.](../../../assets/cemc/sequences-series-and-financial-literacy/8fc314b4-Q3-4.svg)</small>

    <small>Wxs\. (2017, June 5). Koch snowflake. Retrieved from https://commons.wikimedia.org/w/index.php?title=File:KochFlake.svg&oldid=246663014 and licensed under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Simplified and split images and thickened lines.</small>

    Use a geometric sequence to answer each of the following questions:

    <!-- -->

    a.  How many side lengths will be in the $8$<sup>th</sup> iteration of the Koch snowflake?
    b.  If each of the sides in the first iteration of the Koch snowflake are $3000$ mm long, approximately how long will the sides be in the $8$<sup>th</sup> iteration? (Round your answer to two decimal places.)

4.  A biologist introduces some frogs into a large protected pond and checks the population at the end of the summer each year. The data are recorded in the table below:

    | Year | Population at the End of August |
    | --- | --- |
    | $2016$ | $64$ |
    | $2017$ | $96$ |
    | $2018$ | $144$ |

    <!-- -->

    a.  Explain why the population (based on the data we have so far) can be represented by a geometric sequence.
    b.  Assuming that the population continues to follow a geometric sequence, write an expression for $t_n$, the population $n$ years after $2015$ (i.e., where $t_1$ represents the population in $2016$).
    c.  How many frogs should the biologist expect in $2020$?
    d.  When will the population reach $729$ frogs?

5.  How many terms are in the following geometric sequence?

    $\dfrac5{64}, -\dfrac5{16}, ~\dfrac54,\ldots, -327~680$

6.  Consider a sequence with $t_2=9$ and $t_5=243$.

    <!-- -->

    a.  Find the general term for an arithmetic sequence with these two terms.
    b.  Find the general term for a geometric sequence with these two terms.
    c.  For which term numbers are the terms in the arithmetic sequence greater than the corresponding terms in the geometric sequence?

7.  A geometric sequence has common ratio $r=\dfrac12$ and $t_3+t_5=1000$. Find the general term of the sequence.

8.  A geometric sequence has $t_1=7$. Find $t_8$ in the sequence if:

    <!-- -->

    a.  $t_4$ is $196$ less than $t_1$
    b.  $t_3$ is $140$ greater than $t_2$

9.  Is it possible to have a geometric sequence with $t_6=200~000$ and $t_{10}=-12~500$. Why or why not?

10. Consider the sequence $2, -5, ~8, -11~, ~14, \ldots$.

    <!-- -->

    a.  Is the sequence arithmetic, geometric, or neither?
    b.  Find $t_{100}$.
    c.  Write the general term of the sequence.

??? success "Answers"

    1.  <!-- -->

        a.  $t_1=\dfrac38$, $t_n=4t_{n-1}$ for $n \ge 2$

            $t_n=\dfrac38(4)^{n-1}$

            $t_{11}=393~216$

        b.  $t_1=-40$, $t_n=-\dfrac12t_{n-1}$ for $n \ge 2$

            $t_n=-40\left(-\dfrac12\right)^{n-1}$

            $t_{11}=-\dfrac5{128}$

    2.  <!-- -->

        a.  $t_n=\dfrac13(-3)^{n-1}$, $t_9=2187$
        b.  $t_n=\dfrac{128}{81}\left(\dfrac34\right)^{n-1}$, $t_9=\dfrac{81}{512}$
        c.  $t_n=-3(5)^{n-1}$, $t_9=-1~171~875$
        d.  $t_n=6(2)^{n-1}$, $t_9=1536$ or $t_n=-6(-2)^{n-1}$, $t_9=-1536$

    3.  <!-- -->

        a.  $49~152$
        b.  Approximately $1.37$ mm long

    4.  <!-- -->

        a.  Both pairs of consecutive terms have the same ratio.
        b.  $t_n=64\left(\dfrac32\right)^{n-1}$
        c.  $324$
        d.  In $2022$

    5.  $12$

    6.  <!-- -->

        a.  $t_n=-69+78(n-1)$ (This can also be written as $t_n=78n-147$.)
        b.  $t_n=3(3)^{n-1}$ (This can also can be written as $t_n=3^n$.)
        c.  $t_3$ and $t_4$

    7.  $t_n=3200\left(\dfrac12\right)^{n-1}$

    8.  <!-- -->

        a.  $t_8=-15~309$
        b.  $t_8=-114~688$ or $t_8=546~875$

    9.  It is not possible, since we would need $r^4=-\dfrac1{16}$. There are no real numbers that satisfy this equation.

    10. <!-- -->

        a.  The sequence is neither arithmetic nor geometric.
        b.  $t_{100}=-299$
        c.  $t_n=(3n-1)(-1)^{n-1}$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  The general term will be of the form $t_n=a(-3)^{n-1}$ (since $r=-3$).

            Since $t_5=27$, we can solve

            $\begin{aligned} 27&=a(-3)^{5-1} \\ 27 &= a(-3)^4 \\ 27 &= 81a \\ a &= \dfrac13\end{aligned}$

            Thus, the general term is $t_n=\dfrac13(-3)^{n-1}$.

            Then,

            $\begin{aligned} t_9&=\dfrac13(-3)^{9-1} \\ &= \dfrac13(-3)^8 \\ &= \dfrac13(6561) \\ &=2187\end{aligned}$

        b.  $r$ is the ratio of consecutive terms, so

            $\begin{aligned} r &= \dfrac{t_5}{t_4} \\&= \dfrac{\frac12}{\frac23} \\ &= \dfrac34 \end{aligned}$

            The general term will be of the form $t_n=a\left(\dfrac34\right)^{n-1}$.

            Since $t_4=\dfrac23$, we can solve

            $\begin{aligned} \dfrac23&=a\left(\dfrac34\right)^{4-1} \\ \dfrac23 &= a \left(\dfrac34\right)^3 \\ \dfrac23 &= \dfrac{27}{64}a \\ a &= \dfrac{128}{81}\end{aligned}$

            Therefore, the general term is $t_n=\dfrac{128}{81}\left(\dfrac34\right)^{n-1}$.

            Then,

            $\begin{aligned} t_9&=\dfrac{128}{81}\left(\dfrac34\right)^{9-1} \\ &= \dfrac{128}{81}\left(\dfrac34\right)^8 \\ &= \dfrac{128}{81} \left(\dfrac{6561}{65~536} \right)\\ &= \dfrac{81}{512}\end{aligned}$

        c.  The general term will be of the form $t_n=-3r^{n-1}$ (since $t_1=a=-3$).

            Since $t_4=-375$, we can solve

            $\begin{aligned} -375 &=-3r^{4-1} \\ -375 &= -3r^3 \\ r^3 &= 125 \\ r &= 5\end{aligned}$

            Thus, the general term is $t_n=-3(5)^{n-1}$.

            Then,

            $\begin{aligned} t_9&=-3(5)^{9-1}\\ &= -3 (5)^8 \\ &= -3(390~625) \\ &= -1~171~875 \end{aligned}$

        d.  In a geometric sequence, $t_4=ar^3$. So in this case we have $ar^3=48$ (since $t_4=48$).

            In a geometric sequence, $t_{10}=ar^9$. So in this case we have $ar^9=3072$ (since $t_{10}=3072$).

            Then,

            $\begin{aligned} \dfrac{ar^9}{ar^3} &=\dfrac{3072}{48} \\ r^6 &= 64\end{aligned}$

            After taking the sixth root, we find that $r= \pm 2$.

            So there are two cases to consider.

            **Case 1: $r=2$**

            We can substitute into $ar^3=48$ or $ar^9=3072$ to solve for $a$.

            $\begin{aligned}a(2)^3&= 48 \\ 8a &= 48 \\ a &= 6\end{aligned}$

            Thus, the general term is $t_n=6(2)^{n-1}$.

            In this case,

            $\begin{aligned} t_9&=6(2)^{9-1} \\ &= 6(2)^8 \\ &= 6(256) \\ &= 1536\end{aligned}$

            **Case 2: $r=-2$**

            Again, substitute into $ar^3=48$ or $ar^9=3072$ to solve for $a$.

            $\begin{aligned} a(-2)^3&= 48 \\ -8a &= 48 \\ a &= -6 \end{aligned}$

            Thus, the general term is $t_n=-6(-2)^{n-1}$.

            In this case,

            $\begin{aligned} t_9&=-6(-2)^{9-1} \\ &= -6(-2)^8 \\ &= -6(256) \\ &= -1536 \end{aligned}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  $\dfrac{96}{64}=\dfrac32$ and $\dfrac{144}{96}=\dfrac32$.

            Since both pairs of consecutive populations have the same ratio, they can be represented using a geometric sequence.

        b.  $a=64$ and $r=\dfrac32$.

            So $t_n=64\left(\dfrac32\right)^{n-1}$.

        c.  $2020$ is $5$ years after $2015$, so we need to find $t_5$.

            $\begin{aligned} t_5&=64\left(\dfrac32\right)^{5-1}\\ &= 64\left(\dfrac32\right)^4 \\ &=64 \left(\dfrac{81}{16}\right) \\ &= 324\end{aligned}$

            (Alternatively, $t_5 = t_3 \times \dfrac32 \times \dfrac32$, so $t_5=144\left(\dfrac32\right)\left(\dfrac32\right)=324$.)

        d.  We need to find the value of $n$ for which $t_n=729$.

            $729=64\left(\dfrac32\right)^{n-1}$ or $\left(\dfrac32\right)^{n-1} =\dfrac{729}{64}$

            $\left(\dfrac32\right)^6 = \dfrac{729}{64}$, so $n-1=6$ or $n=7$.

            $2022$ is $7$ years after $2015$.

            Therefore, the population will reach $729$ in $2022$.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  In an arithmetic sequence, $t_2=a+d$ and $t_5=a+4d$.

            So $t_5-t_2=3d$, or $d=\dfrac{t_5-t_2}{3}$.

            For this sequence,

            $\begin{aligned} d&=\dfrac{243-9}3 \\ &= \dfrac{234}3 \\ &= 78\end{aligned}$

            Substitute $t_2=9$ into $t_2=a+d$ to find $a$:

            $9=a+78$, so $a=-69$.

            Therefore, the general term of an arithmetic sequence with $t_2=9$ and $t_5=243$ is $t_n=-69+78(n-1)$. (This can also be written as $t_n=78n-147$).

        b.  For a geometric sequence, $t_2=ar$ and $t_5=ar^4$.

            So in this case, $ar=9$ and $ar^4=243$.

            Then,

            $\begin{aligned} \dfrac{ar^4}{ar}&=\dfrac{243}{9} \\ r^3 &= 27 \\ r &= 3 \end{aligned}$

            Substitute into $ar=9$ to find $a$:

            $3a=9$, or $a=3$.

            Therefore, the general term of a geometric sequence with $t_2=9$ and $t_5=243$ is $t_n=3(3)^{n-1}$.

            (Using exponent laws to simplify, this can be written as $t_n=3^n$.)

        c.  To answer this question, we need to compare $t_n=78n-147$ and $t_n=3^n$.

            We can do this by graphing the related functions $f(x)=78x-147$ and $g(x)=3^x$.

            The term numbers for which the terms in the arithmetic sequence are greater than the corresponding terms in the geometric sequence will be the values of $x \in \mathbb{N}$ where $f(x) \gt g(x)$.

            ![The line f of x = 78x minus 147 and the curve g of x = 3 to the power x are plotted and intersect when x = 2 and x = 5.](../../../assets/cemc/sequences-series-and-financial-literacy/e249f43f-Q6.svg)

            On the graph, we can see that $f(x) \gt g(x)$ when $x$ is between (but not including) $2$ and $5$.

            This means that the values of $x \in \mathbb{N}$ where $f(x) \gt g(x)$ are $x=3$ or $x=4$.

            Therefore, two terms in the arithmetic sequence are greater than the corresponding terms in the geometric sequence: $t_3$ and $t_4$.

            We can check this by comparing the first few terms of each sequence.

            |   | $t_1$ | $t_2$ | $t_3$ | $t_4$ | $t_5$ | $t_6$ |
            | --- | --- | --- | --- | --- | --- | --- |
            | Arithmetic Sequence | $-69$ | $9$ | $87$ | $165$ | $243$ | $321$ |
            | Geometric Sequence | $3$ | $9$ | $27$ | $81$ | $243$ | $729$ |

            Note that, as expected, both sequences have the same $t_2$ and $t_5$, and both $t_3$ and $t_4$ are greater in the arithmetic sequence.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  In a geometric sequence, $t_1=a$ and $t_4=ar^3$. So in this sequence, $t_1=7$ and $t_4=7r^3$.

            We are also given that $t_4=t_1-196$.

            This means that we can solve

            $\begin{aligned} 7r^3&= 7-196 \\ 7r^3 &= -189 \\ r^3 &= -27 \\ r &= -3\end{aligned}$

            Thus, the general term of the sequence is $t_n=7(-3)^{n-1}$.

            Then,

            $\begin{aligned}t_8 &= 7(-3)^{8-1} \\ &= 7(-3)^7 \\ &= 7(-2187) \\ &= -15~309\end{aligned}$

        b.  In this geometric sequence, $t_2=7r$ and $t_3=7r^2$.

            We are also given that $t_3=t_2+140$, so $7r^2=7r+140$.

            Solving this equation:

            $\begin{aligned} 7r^2&=7r+140 \\ 7r^2 -7r -140 &= 0 \\ r^2 -r -20 &= 0 \\ (r+4)(r-5)&= 0 \end{aligned}$

            The sequence must have $r=-4$ or $r=5$.

            (Check: If $r=-4$, $t_2=-28$ and $t_3=112$. As required, $112-(-28) =140$.

            If $r=5$, $t_2=35$ and $t_3=175$. As required, $175-35=140$.)

            **Case 1: $r=-4$.**

            In this case, the general term of the sequence is $t_n=7(-4)^{n-1}$.

            Then,

            $\begin{aligned}t_8 &= 7(-4)^{8-1} \\ &= 7(-4)^7 \\ &= 7(-16~384) \\ &= -114~688 \end{aligned}$

            **Case 2: $r=5$**

            In this case, the general term of the sequence is $t_n=7(5)^{n-1}$.

            Then,

            $\begin{aligned} t_8 &= 7(5)^{8-1} \\ &= 7(5)^7 \\ &= 7(78~125) \\ &= 546~875 \end{aligned}$

    9.  There is no solution provided for this question.

    10. <!-- -->

        a.  $t_2-t_1=-5-2=-7$ and $t_3-t_2=8-(-5) = 13$.

            There is no common difference between consecutive terms, so the sequence is **not** arithmetic.

            $\dfrac{t_2}{t_1}=\dfrac{-5}2$ and $\dfrac{t_3}{t_2}=\dfrac{8}{-5}$

            These ratios are not equal, so the sequence is **not** geometric.

            Therefore, the sequence is neither arithmetic nor geometric.

        b.  The terms in the sequence are alternating between positive and negative terms. So $t_{100}$ will be negative.

            Although the sequence is not arithmetic, it is closely related to an arithmetic sequence:

            $2, ~5, ~8, ~11~, ~14, \ldots$

            This sequence has $a=2$ and $d=3$, so its general term is $t_n=2+3(n-1)$, or $t_n=3n-1$.

            The $100$<sup>th</sup> term in this related sequence is $t_{100}=3(100)-1=299$.

            We noted that in the original sequence, $2, -5, ~8, -11~, ~14,\ldots$, the $100$<sup>th</sup> term would be negative.

            So for the original sequence, $t_{100}=-299$.

        c.  We saw in part b) that the sequence $2, -5, ~8, -11~, ~14,\ldots$ is closely related to an arithmetic sequence with $t_n=3n-1$.

            In order for the general term to produce terms that alternate between positive and negative, we can multiply $t_n=3n-1$ by a power of $-1$. If the exponent on $-1$ is even, the term will be positive. If the exponent on $-1$ is odd, the term will be negative.

            In our sequence, we would like the odd numbered terms to be positive and the even numbered terms to be negative. So we can multiply $3n-1$ by $(-1)^{n-1}$.

            Therefore, the general term of the sequence $2, -5, ~8, -11~, ~14,\ldots$ is $t_n=(3n-1)(-1)^{n-1}$.

            (Notice that this combines features of the general term of an arithmetic sequence and the general term of a geometric sequence.)
