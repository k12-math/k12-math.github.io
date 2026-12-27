---
title: "Lesson 1: Arithmetic Sequences"
source: "https://courseware.cemc.uwaterloo.ca/45/157/assignments/1207"
course: "Sequences, Series, and Financial Literacy"
---

# Lesson 1: Arithmetic Sequences

## Let's Start Thinking

### Sequences

As we continue our study of sequences, let's start with a review of some terminology.

!!! info ""

    Recall

    A sequence is an ordered list of numbers or objects.

    Each number or object in a sequence is called a term.

Perhaps you've heard of a DNA sequence.

[:material-image-outline: Figure: DNA sequence (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-01/SS2-01-P1/dna-sequence.jpg){ .figure-link }

<small>Source: DNA sequence - alanphillips/iStock/Getty Images</small>

A DNA molecule is made up of four chemical building blocks.

[:material-image-outline: Figure: DNA molecule (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-01/SS2-01-P1/DNA.jpg){ .figure-link }

<small>Source: DNA molecule - 4X-image/iStock/Getty Images</small>

The names of the four chemicals begin with the letters A, T, C, and G. So a DNA sequence describing a particular DNA segment is a sequence of As, Ts, Cs, and Gs. The sequence tells scientists what genetic information is carried in a particular DNA segment.

In this lesson, we will study one type of numerical sequence, known as arithmetic sequences.

!!! abstract "Lesson goals"

    <!-- -->

    -   Identify if a sequence is arithmetic.
    -   Determine a recursive formula for an arithmetic sequence.
    -   Determine the general term of an arithmetic sequence.
    -   Solve questions about arithmetic sequences using the general term.

### Try This

The first term in a sequence of real numbers is $a$. Each subsequent term is calculated by adding $d$ to the previous term. Write the first $4$ terms of this sequence and determine the general term.

## What is an Arithmetic Sequence?

### Sequences

Previously, we were introduced to sequences.

!!! info ""

    Recall

    We normally identify terms in a sequence using the letter $t$ with a subscript indicating the term number.

For example, in the sequence $J,~F,~M,~A,~M,~J,~J,~A,~S,~O,~N,~D$:

<!-- -->

-   $t_2=F$,
-   $t_{12}=D$, and
-   $t_n$ can be described as the first letter of the $n$<sup>th</sup> month of the year.

In this lesson, we will consider a class of numerical sequences called *arithmetic sequences.*

### Arithmetic Sequences

!!! info ""

    An arithmetic sequence is a sequence in which each term after the first term is obtained by adding a constant $d$ to the previous term. The constant $d$ is called the common difference.

Examples:

The sequence $6,~8, ~10, ~12, \ldots$ is arithmetic, because it has common difference $2$. To get from one term to the next, you add $2$.

$6,{\overset{+2}{\longrightarrow}}8,{\overset{+2}{\longrightarrow}}10,{\overset{+2}{\longrightarrow}}12, \ldots$ has $d=2$

The sequence that starts $7,~2, -3, -8, \ldots$ has $d=-5$, since the terms keep going down by $5$.

$7,{\overset{-5}{\longrightarrow}}2,{\overset{-5}{\longrightarrow}}-3,{\overset{-5}{\longrightarrow}}-8, \ldots$ has $d=-5$

Here is another sequence that is arithmetic, though this time it's not immediately obvious that this sequence is arithmetic.

$\dfrac25,{\overset{+\frac{1}{2}}{\longrightarrow}}\dfrac{9}{10},{\overset{+\frac{1}{2}}{\longrightarrow}}\dfrac75,{\overset{+\frac{1}{2}}{\longrightarrow}}\dfrac{19}{10}, \ldots$

Sometimes it helps to write such a sequence with a common denominator. In this case, we get

$\dfrac{4}{10},{\overset{+\frac{5}{10}}{\longrightarrow}}\dfrac{9}{10},{\overset{+\frac{5}{10}}{\longrightarrow}}\dfrac{14}{10},{\overset{+\frac{5}{10}}{\longrightarrow}}\dfrac{19}{10}, \ldots$

So we can see that this is arithmetic, since the sequence has $d=\dfrac{5}{10}$ or $d=\dfrac{1}{2}$.

Let's try an example.

### Example 1

!!! info ""

    An arithmetic sequence has first term $5$ and common difference, that is $d=-3$.\
    Determine the first four terms of the sequence.

??? success "Solution"

    Since the first term is $5$, we have that $t_1=5$

    Since $d=-3$ each term is $3$ less than the previous term. Note that the negative tells us that we go down by $3$ each time.\
    For instance:

    $\begin{aligned} t_2&=t_1-3\\ &= 5-3\\ &= 2 \end{aligned}$

    The same can be done for $t_3$ and $t_4$.

    Therefore, the first four terms of the sequence are $5,~2,-1,-4$.

### Check Your Understanding 1

#### Question

An arithmetic sequence has first term $3$ and common difference $-1$. Determine the first three terms of the sequence.

??? success "Answer"

    The first three terms are $3,~2,~1$.

    **Feedback**

    Since the common difference is $d=-1$, each term is $1$ less than the previous term.

    Therefore, the first three terms listed in order are $3,~2,~1$.

### A Recursive Definition

The previous example hinted at a way that we can define an arithmetic sequence recursively.

!!! info ""

    An arithmetic sequence with first term $a$ and common difference $d$ has recursive formula

    $t_1=a \\ t_n= t_{n-1}+d, ~~~\text {for }n \ge 2$

Notice that the recursion is the algebraic way of writing each term after the first term, $t_n$, is obtained by adding a constant $d$ to the previous term, $t_{n-1}$. Frequently, we can determine $d$ by inspection. At other times, we will need a formula for $d$.

The recursion $t_n= t_{n-1}+d$ leads to a way to calculate $d$:

!!! info ""

    For any arithmetic sequence, the common difference $d$ is given by

    $d=t_n-t_{n-1}$

    for $n \ge 2$.

Let's try an example using these two facts.

### Example 2

!!! info ""

    For the arithmetic sequence $\dfrac7{12},~\dfrac56,~\dfrac {13}{12},\ldots$ determine

    <!-- -->

    a.  The common difference, $d$.
    b.  A recursive formula for the sequence.

Notice that the sequence has a "$\ldots$" after the first three terms.

!!! info ""

    Did You Know?

    The symbol $\ldots$ is called an ellipsis. It indicates that the sequence continues following the same pattern.

In this example, the pattern is well-defined because we are told that the sequence is arithmetic.

#### Solution — Part A

Let's determine the common difference, $d$. Here's a case where it's unlikely that we can determine $d$ just by inspection.

So let's use the fact that the common difference is given by $d=t_n-t_{n-1}$ for any $n \ge 2$.

Using $n=2$:

$d=t_2 - t_1$

So if the formula for $d$ looked complicated before, hopefully this clarifies it for you. $d$ is just the difference between any pair of consecutive terms. The formula has an $n$ to indicate you can choose any term after the first term and subtract the previous term to calculate $d$. So

$\begin{aligned} d&=t_2 - t_1 \\ &= \dfrac{5}{6} - \dfrac{7}{12} \end{aligned}$

Note the common denominator is $12$. After subtracting and reducing to lowest terms, we have

$\begin{aligned} d&=t_2 - t_1 \\ &= \dfrac{5}{6} - \dfrac{7}{12} \\ &= \dfrac{10}{12} - \dfrac{7}{12} \\ &= \dfrac{3}{12} \\ &= \dfrac{1}{4} \end{aligned}$

Since we are told that this sequence is arithmetic, we really only need to calculate the difference once. However, let's calculate both possible differences and confirm that this sequence does indeed have a common difference.

Using $n=3$:

$\begin{aligned} d&=t_3 - t_2 \\ &= \dfrac{13}{12} - \dfrac{5}{6} \\ &= \dfrac{13}{12} - \dfrac{10}{12} \\ &= \dfrac{3}{12} \\ &= \dfrac{1}{4} \end{aligned}$

And we can note that we do indeed get the same value for $d$, confirming that this sequence is arithmetic.

#### Solution — Part B

Recall part b) Determine a recursive formula for the sequence $\dfrac7{12},~\dfrac56,~\dfrac {13}{12},\ldots$.

A recursive formula gives

<!-- -->

-   the starting point, and
-   a way to move from one term to the next.

Since the starting point is $t_1=\dfrac7{12}$ and since the common difference is $d=\dfrac14$, the recursive formula for this sequence is

$\begin{aligned} t_1 &=\dfrac{7}{12} \\ t_n & = t_{n-1} + \dfrac{1}{4}, \text{ for } n\geq 2 \end{aligned}$

### Check Your Understanding 2

#### Question — Version 1

The sequence $-4, -\dfrac{48}{11}, -\dfrac{52}{11}, -\dfrac{56}{11}, \ldots$ is arithmetic. Determine the common difference, $d$.

#### Answer — Version 1

The common difference is $-\dfrac{4}{11}$.

#### Feedback — Version 1

Since the sequence is arithmetic, the difference between consecutive terms is constant and is given by $d=t_n - t_{n-1}$ for any $n \geq 2$. In this sequence, $d$ can be calculated in any of the following ways:

<!-- -->

-   $d= t_2 - t_1 = -\dfrac{48}{11} - (-4) = -\dfrac{4}{11}$
-   $d= t_3 - t_2 = -\dfrac{52}{11} - (-\dfrac{48}{11}) = -\dfrac{4}{11}$
-   $d= t_4 - t_3 = -\dfrac{56}{11} - (-\dfrac{52}{11}) = -\dfrac{4}{11}$

#### Question — Version 2

The sequence $15,~21,~27,~33, \ldots$ is arithmetic. Determine the common difference, $d$.

#### Answer — Version 2

The common difference is $6$.

#### Feedback — Version 2

Since the sequence is arithmetic, the difference between consecutive terms is constant and is given by $d=t_n - t_{n-1}$ for any $n \geq 2$. In this sequence, $d$ can be calculated in any of the following ways:

<!-- -->

-   $d=t_2-t_1 = 21 - 15 = 6$
-   $d=t_3-t_2 = 27 - 21 = 6$
-   $d=t_4-t_3 = 33 - 27 = 6$

### Example 3

!!! info ""

    Identify whether or not each sequence is arithmetic. For the sequences that are arithmetic, determine the common ratio, $d$.

    <!-- -->

    a.  $1,~4,~9,~16$
    b.  $191,~195,~199,~203$
    c.  $\dfrac83,~2,~\dfrac43,~\dfrac23$

Consider each pair of consecutive terms. If the sequence is arithmetic, the differences of consecutive pairs of terms, $t_n-t_{n-1}$, will be constant.

#### Solution **— Part** **A

#### $1,~4,~9,~16$

The differences of consecutive pairs of terms are:

<!-- -->

-   $t_2-t_1=4-1=3$,
-   $t_3-t_2=9-4=5$,
-   $t_4-t_3=16-9=7$.

Since the differences are not all the same, the sequence does not have a common difference. Therefore, the sequence **$1,~4,~9,~16$** is not arithmetic.

#### Solution **— Part** **B

**$191,~195,~199,~203$**

The differences of consecutive pairs of terms are:

<!-- -->

-   $t_2-t_1=195-191=4$,
-   $t_3-t_2=199-195=4$,
-   $t_4-t_3=203-199=4$.

Since the differences are all the same, the sequence has a common difference. Therefore, the sequence **$191, 195, 199, 203$** is arithmetic with $d=4$.

#### Solution **— Part** **C

#### $\dfrac83,~2,~\dfrac43,~\dfrac23$

The differences of consecutive pairs of terms are:

<!-- -->

-   $t_2-t_1=2-\dfrac83=-\dfrac23$,
-   $t_3-t_2=\dfrac43-2=-\dfrac23$,
-   $t_4-t_3=\dfrac23-\dfrac43=-\dfrac23$.

Since the differences are all the same, the sequence has a common difference.\
Therefore, the sequence **$\dfrac83,~2,~\dfrac43,~\dfrac23$** is arithmetic with $d=-\dfrac23$.

### Check Your Understanding 3

#### Question

Identify whether the sequence $\dfrac{2}{3},~\dfrac{1}{2},~\dfrac{1}{3},~\dfrac{1}{6}$ is arithmetic. If it is, determine the common ratio, $d$. Select the correct answer:

<!-- -->

a.  The sequence is arithmetic and the common difference is $-\dfrac{1}{2}$.
b.  The sequence is arithmetic and the common difference is $-\dfrac{1}{3}$.
c.  The sequence is arithmetic and the common difference is $-\dfrac{1}{6}$.
d.  The sequence is not arithmetic.

??? success "Answer"

    <!-- -->

    c.  The sequence is arithmetic and the common difference is $-\dfrac{1}{6}$.

    **Feedback**

    The differences of consecutive pairs of terms are:

    <!-- -->

    -   $t_2 - t_1 = \dfrac{1}{2} - \dfrac{2}{3} = -\dfrac{1}{6}$,
    -   $t_3 - t_2 = \dfrac{1}{3} - \dfrac{1}{2} = -\dfrac{1}{6}$,
    -   $t_4 - t_3 = \dfrac{1}{6} - \dfrac{1}{3} = -\dfrac{1}{6}$.

    Since the differences are all the same, the sequence $\dfrac{2}{3},~\dfrac{1}{2},~\dfrac{1}{3},~\dfrac{1}{6}$ has a common difference. Therefore, the answer is option c) The sequence is arithmetic and the common difference is $-\dfrac{1}{6}$.

## The General Term of an Arithmetic Sequence

Previously, we defined arithmetic sequences using a recursive formula. Let's move on now to writing the general term of an arithmetic sequence. We'll do so by returning to the Try This presented near the beginning of this lesson.

### Try This Revisited

!!! info ""

    The first term in a sequence of real numbers is $a$. Each subsequent term is calculated by adding $d$ to the previous term. Write the first $4$ terms of this sequence and determine the general term.

We begin by writing the first four terms. Writing the first term is easy. We are told that the first term is $a$.

$a,$

The description of the sequence says that from a given term each subsequent term is calculated by adding $d$ to the previous term. Therefore,

$a, ~a+d, ~a+d+d, ~a+d+d+d$

We can simplify the third and fourth terms by collecting like terms. So we get

$a,~a+d,~a+2d,~a+3d$

Next, we need to determine an expression for the general term. Let's summarize what we have so far in a table.

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ |
| Term | $a$ | $a+d$ | $a+2d$ | $a+3d$ |

We've included the term numbers in our table, because the general term acts like a function that turns term numbers into terms. So let's extend our table until we can state a rule for the general term. For term $5$, we would add $d$ to term $4$. We get $a+4d$. For term $6$, we would add another $d$ and get $a+5d$. This gives

|   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| Term | $a$ | $a+d$ | $a+2d$ | $a+3d$ | $a+4d$ | $a+5d$ |

So now maybe you can see a formula that will turn $n$ values into term values. Notice that each term is always $a$ plus something times $d$. And the something is always $1$ less than the term number. For instance, term $4$ has $3d$, or term $6$ has $5d$. In general, the $n$<sup>th</sup> term is $a+(n-1)d$.

|   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $\ldots$ | $n$ |
| Term | $a$ | $a+d$ | $a+2d$ | $a+3d$ | $a+4d$ | $a+5d$ | $\ldots$ | $a+(n-1)d$ |

### The General Term of an Arithmetic Sequence

We will use this general term formula frequently throughout this lesson. Here it is in a concise statement.

!!! info ""

    The general term of the arithmetic sequence with first term $a$ and common difference $d$ is $t_n=a+(n-1)d$.

### Intuitive Understanding of $t_n=a+(n-1)d$

Formulas are best remembered when they make sense.

So let's see if we can get an intuitive understanding of this formula. We'll use the idea of stepping stones in a river to hopefully make some sense of how this formula works.

[:material-image-outline: Figure: 5 stepping stones in a pond (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-01/SS2-01-P3/stepping-stones-1.svg){ .figure-link }

So how is walking across stepping stones like $t_n=a+(n-1)d$? The stones will represent the terms of the sequence. Suppose you start on the first stepping stone. That is like our first term or $a$ in the formula.

[:material-image-outline: Figure: First stone is labelled a. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-01/SS2-01-P3/stepping-stones-2.svg){ .figure-link }

Then, for equally spaced stepping stones, to move from one stone to the next, you take steps of size $d$.

[:material-image-outline: Figure: First stone is labelled a, the distance between each stone is labelled d. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-01/SS2-01-P3/stepping-stones-3.svg){ .figure-link }

To reach, say, the $5$<sup>th</sup> stone, you only take $4$ steps of size $d$ since you start on the first stone.

[:material-image-outline: Figure: first stone is labelled a, with 4 arrows labelled d going from each stone, finishing with the last stone labelled a plus 4d (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS2/SS2-01/SS2-01-P3/stepping-stones-4.svg){ .figure-link }

<small>Source: Pond and Stones - grimgram/iStock/Getty Images</small>

With respect to the formula, that's why it has $(n-1)d$. You need $n - 1$ steps of size $d$ to reach the $n$<sup>th</sup> the term when you start at the first term $a$.

Let's try an example using the general term.

### Example 4

!!! info ""

    Determine and graph the first five terms of $t_n=-8+4(n-1)$.

??? success "Solution"

    There are at least two methods to solve this example.

    **Method 1: Recognize as an arithmetic sequence**

    We have determined that the general term of an arithmetic sequence is $t_n=a+(n-1)d$.

    Further, $t_n=-8+4(n-1)$ is equivalent to $t_n=-8+(n-1)(4)$ since the order in which we multiply $n -1$ and $4$ does not matter.

    Now our general term is written exactly like $t_n=a+(n-1)d$. Therefore, this sequence is arithmetic with

    <!-- -->

    -   first term $a=-8$, and
    -   common difference $d=4$.

    This tells us that the sequence starts at $-8$ and goes up by $4$. Thus, the first five terms of the sequence are $-8,-4,~0,~4,~8.$

    Before we graph this sequence, let's calculate the same first five terms using Method 2.

    **Method 2: Use the general term**

    To calculate the first term, first write out the general term. Then substitute $n=1$. Then evaluating, we get the following:

    First term:

    $\begin{aligned}t_n &= -8+4(n-1) \\ t_1 &= -8+4(1-1) \\ &=-8\end{aligned}$

    To calculate the second term, we again start by writing out the general term. This time we substitute in $n=2$, and evaluate, and we get

    Second term:

    $\begin{aligned} t_n &= -8+4(n-1) \\ t_2 &= -8+4(2-1) \\ &=-4 \end{aligned}$

    Take a moment to look over the calculations for $n=3,~4,$ and $5$.

    Third term:

    $\begin{aligned} t_n &= -8+4(n-1) \\ t_3 &= -8+4(3-1) \\ &=0 \end{aligned}$

    Fourth term:

    $\begin{aligned} t_n &= -8+4(n-1) \\ t_4 &= -8+4(4-1) \\ &=4 \end{aligned}$

    Fifth term:

    $\begin{aligned} t_n &= -8+4(n-1) \\ t_5 &= -8+4(5-1) \\ &=8 \end{aligned}$

    Thus, as before, the first five terms of the sequence are $-8,-4,~0,~4,~8.$

    Finally, we need to graph the sequence $-8,-4,~0,~4,~8.$ At first glance, it may look like we do not have enough information. We only have one set of numbers. And the intention is not to graph on a number line but on a plane.

    But remember that hidden within this list is a second set of numbers, the term numbers. So this sequence corresponds to this table of values where the independent variable is the term number and the dependent variable, the actual terms within the sequence.

    | Term Number | Term |
    | --- | --- |
    | $1$ | $-8$ |
    | $2$ | $-4$ |
    | $3$ | $0$ |
    | $4$ | $4$ |
    | $5$ | $8$ |

    Here is the graph. And notice that we do not connect the dots since the term numbers, $n$, are positive integers.

    ![A graph of the given table of values.](../../../assets/cemc/sequences-series-and-financial-literacy/e54917eb-Example5.svg)

### Arithmetic Sequences and Linear Functions

When we previously graphed the terms of an arithmetic sequence, the points were on a straight line. Let's see why that will always be the case for arithmetic sequences.\
The general term of an arithmetic sequence is

$t_n=a+(n-1)d$

We can rearrange this as follows. Write the general term. Then distribute $d$ into the $n-1$ bracket, giving

$\begin{aligned} t_n &=a+(n-1)d \\ &= a + dn- d \end{aligned}$

Or we can write the terms in this order instead.

$\begin{aligned} t_n &=a+(n-1)d \\ &= a + dn- d\\ &= dn+a-d \end{aligned}$

The independent variable is $n$. So written as a function with independent variable $x$, this general term becomes

$f(x)=dx+a-d$, where $x \in \mathbb{N}$

The unknowns, $a$ and $d$, are just constants. So this is of the form $f(x)=mx+b$. This is a linear function on the natural numbers with

<!-- -->

-   slope $d$, and
-   $y$-intercept $a-d$.

### Check Your Understanding 4

#### Question

For the general term $t_n=5-3(n-1)$, determinte $t_8$.

??? success "Answer"

    $t_8=-16$

    **Feedback**

    To evaluate $t_8$, substitute $n=8$ into the general term:

    $\begin{aligned} t_n&=5-3(n-1) \\ t_8 &= 5-3 (8-1) \\ &=-16 \end{aligned}$

    Therefore, the eighth term of the sequence is $-16$.

### Example 5

!!! info ""

    Determine if the given equation represents the general term of an arithmetic sequence. For those that are arithmetic sequences, determine the first term, $a$, and the common difference, $d$.

    <!-- -->

    a.  $t_n=n^2$
    b.  $t_n=7+3(n-1)$
    c.  $t_n=6n-2$
    d.  $t_n=\dfrac3n$
    e.  $t_n=-4$

??? success "Solution"

    Recall that an arithmetic sequence is equivalent to a linear function with its domain restricted to the natural numbers. Linear functions are given by equations that can be written in the form $y=mx+b$.

    <!-- -->

    a.  $t_n=n^2$ is quadratic, not linear, so it is not the general term of an arithmetic sequence.
    b.  $t_n=7+3(n-1)$ is linear so it is the general term of an arithmetic sequence. The general term of an arithmetic sequence can be written as $t_n=a+(n-1)d$; the general term we are given can be written as $t_n=7+(n-1)(3)$.\
        Therefore, the sequence has $a=7$ and $d=3$.
    c.  $t_n=6n-2$ is linear so it is the general term of an arithmetic sequence.\
        The sequence has $d=6$.\
        Substituting $n=1$ into the expression shows that $t_1=6(1)-2=4$ so that $a=4$.
    d.  $t_n=\dfrac3n$is not linear so it is not the general term of an arithmetic sequence.
    e.  $t_n=-4$ is linear so it is the general term of an arithmetic sequence.\
        The sequence has $a=-4$ and $d=0$; in other words, it is the sequence $-4,-4,-4,-4, \ldots$

### Example 6

!!! info ""

    Determine the $50$<sup>th</sup> term of the arithmetic sequence $-273,-260,-247,-234,\ldots$

??? success "Solution"

    The sequence is arithmetic with $a=-273$ and $d=13$ (by inspection, since, for instance, $-260-(-273)=13$).

    Thus, the general term is:

    $\begin{aligned} t_n &= a+(n-1)d\\ & = -273+(n-1)(13)\\ &= -273 +13(n-1)\\ &= -273+13n-13\\ &= 13n-286 \end{aligned}$

    Therefore, we can determine $t_{50}$:

    $\begin{aligned} t_n &= 13n-286\\ t_{50} &= 13 (50)-286\\ &= 364 \end{aligned}$

### Check Your Understanding 5

#### Question

Determine the simplified general term of the arithmetic sequence $-1,~4,~9,~14, \ldots$.

??? success "Answer"

    The simplified general term, $t_n= -6+5n$.

    **Feedback**

    The sequence is arithmetic with $a=-1$ and $d=5$ (by inspection, we see that the terms are increasing by $5$).

    Thus, the general term is

    $\begin{aligned} t+n &= a+(n-1)d \\ &= -1 + (n-1)(5) \\ &= -1 + 5(n-1) \\ &= -1+5n-5 \\ &= -6+5n \end{aligned}$

## Working With the General Term

In this lesson part, we will use the general term of an arithmetic sequence, $t_n=a+(n-1)d$, to solve a variety of questions about arithmetic sequences.

### Example 7

!!! info ""

    Determine the number of terms in the arithmetic sequence $-17,-12,-7,\ldots,~203$.

??? success "Solution"

    Notice that in this example there is a term written after the "$\ldots$". This indicates that this sequence stops at the last term, $203$.

    Recall that each term has an associated term number:

    <!-- -->

    -   term $1$ is $-17$ (i.e., $t_1=-17$),
    -   term $2$ is $-12$ (i.e., $t_2=-12$),
    -   term $3$ is $-7$ (i.e., $t_3=-7$), and
    -   term $n$ is $203$ (i.e., $t_n=203$), where the value of $n$ is the required answer, the number of terms in the sequence.

    In other words, we need to determine $n$ such that $t_n=203$.

    This is a two-step question:

    <!-- -->

    1.  Determine the general term, $t_n$.
    2.  Determine $n$ such that $t_n=203$.

    **Step 1: Determine the general term,** $t_n$

    The sequence is arithmetic with

    <!-- -->

    -   $a=-17$ (since the first term is $-17$), and
    -   $d=5$ (since the terms are increasing by $5$).

    Therefore,

    $\begin{aligned} t_n &= a+(n-1)d\\ &= -17+5(n-1)\\ &= -17+5n-5\\ &= 5n-22 \end{aligned}$

    **Step 2: Determine $n$ such that $t_n=203$**

    Using the general term found in Step 1:

    $\begin{aligned} t_n &= 5n-22\\ 203 &= 5n-22\\ 225 &= 5n\\ n &= 45 \end{aligned}$

    Therefore, the sequence $-17,-12,-7,\dots,203$ has $45$ terms.

### Check Your Understanding 6

#### Question

Determine the number of terms in the arithmetic sequence $201,~194,~187, \ldots, -268$.

??? success "Answer"

    The sequence has $68$ terms.

    **Feedback**

    **Step 1: Determine the general term, $t_n$**

    The sequence is arithmetic with $a=201$ and $d=-7$.

    Therefore,

    $\begin{aligned} t_n &= a+(n-1)d \\ &=201 -7(n-1) \\ &= 201 -7n+7 \\ &= 208 -7n\end{aligned}$

    **Step 2: Determine $n$ such that $t_n=-268$**

    Using the general term found in Step 1,

    $\begin{aligned} t_n &= 208 - 7n \\ -268 &= 208 - 7n \\ -476 &= -7n \\ n&=68 \end{aligned}$

    Therefore, the sequence $201,~194,~187, \ldots, -268$ has $68$ terms.

### Example 8

!!! info ""

    The first row of seats in an auditorium has $15$ seats. Each row has $2$ more seats than the previous row. Determine which row has $37$ seats.

??? success "Solution"

    The sequence $15,~17,~19,\ldots, ~37$ lists the number of seats in each row starting with the first row.

    Thus, we need to find $n$ such that $t_n=37$.

    This is a two-step question:

    <!-- -->

    1.  Determine the general term, $t_n$.
    2.  Determine $n$ such that $t_n=37$.

    **Step 1: Determine the general term,** $t_n$

    The sequence is arithmetic with $a=15$ and $d=2$.

    Therefore,

    $\begin{aligned} t_n &= a+(n-1)d\\ &= 15+2(n-1)\\ &= 15+2n-2\\ &= 2n+13 \end{aligned}$

    **Step 2: Determine $n$ such that $t_n=37$**

    Using the general term found in Step 1:

    $\begin{aligned} t_n &= 2n+13\\ 37 &= 2n+13\\ 24 &= 2n\\ n &= 12 \end{aligned}$

    Therefore, the twelfth row has $37$ seats.

### Example 9

!!! info ""

    Kamala began working as a computer analyst ten years ago. Her starting salary was $\$58~000$. In Kamala's tenth year with the company, her salary was $\$78~700$. If her salary increased by the same amount each year, determine the salary she can expect in her eleventh year, assuming her increases continue.

??? success "Solution"

    We are given the following details about the sequence of Kamala's salaries:

    <!-- -->

    -   The sequence is arithmetic.
    -   The first term is $a=58~000$.
    -   The tenth term is $t_{10}=78~700$.

    We can use this information to solve for $d$, the annual salary increase that Kamala receives:

    $\begin{aligned} t_n&=a+(n-1)d\\ t_{10}&=58~000+(10-1)d\\ 78~700 &= 58~000+9d\\ 9d &= 20~700\\ d &= 2300 \end{aligned}$

    Thus, Kamala receives an annual salary increase of $\$2300$.

    Therefore, since Kamala earned $\$78~700$ in year ten, she can expect a salary of $\$78~700+\$2300 = \$81~000$ in her eleventh year.

### Example 10

!!! info ""

    An arithmetic sequence has $t_8=-14$ and $t_{13}=15$. Determine $t_6$.

??? success "Solution"

    Using the general term, $t_n=a+(n-1)d$, and $t_8=-14$:

    $$
    \begin{align*} t_8 &= -14\\ a+(8-1)d &= -14\\ a+7d &= -14 \tag{1} \end{align*}
    $$

    Using the general term, $t_n=a+(n-1)d$, and $t_{13}=15$:

    $$
    \begin{align*} t_{13} &= 15\\ a+(13-1)d &= 15\\ a+12d &= 15 \tag{2} \end{align*}
    $$

    Equations $(1)$ and $(2)$ form a system of two linear equations in two unknowns. We can solve such a system using the method of elimination. Since the coefficients of $a$ are already the same in both equations, we subtract the two equations, $(2)-(1)$:

    $$
    \begin{align*} a+12d&=15 \tag{2}\\ a+7d&=-14 \tag{1} \\ \hline 5d&=29 \tag{2)-(1}\\ d&=\dfrac{29}{5} \tag{3} \end{align*}
    $$

    Substitute Equation $(3)$ into Equation $(1)$:

    $\begin{aligned} a+7d &= -14\\ a+7\left(\dfrac{29}5 \right) &= -14\\ a + \dfrac{203}5 &= -14\\ a &= -14 - \dfrac{203}5\\ a &= -\dfrac{273}5 \end{aligned}$

    Thus, the arithmetic sequence has first term $a=-\dfrac{273}5$ and common difference $d=\dfrac{29}5$.

    Using these facts, we can determine $t_6$:

    $\begin{aligned} t_n &= a+(n-1)d\\ t_6 &= -\dfrac{273}{5}+(6-1)\left(\dfrac{29}5\right)\\ t_6 &= -\dfrac{273}{5}+(5)\left(\dfrac{29}5\right)\\ t_6 &= -\dfrac{128}5\\ \end{aligned}$

    Therefore, $t_6=-\dfrac{128}5$.

    **Three Additional Comments**

    <!-- -->

    1.  Since an arithmetic sequence is a linear function on the natural numbers, this question is equivalent to one in which we are given two points on a linear function. Thus, we could have calculated the common difference, $d$, by calculating the slope of the line segment with endpoints $(8,-14)$ and $(13,15)$ (corresponding to $t_8=-14$ and $t_{13}=15$ respectively):

        $\begin{aligned} d&=\dfrac{\text{rise}}{\text{run}}\\ &= \dfrac{\Delta y}{\Delta x}\\ &= \dfrac{y_2-y_1}{x_2-x_1}\\ &= \dfrac{15+14}{13-8}\\ &= \dfrac{29}{5} \end{aligned}$

    2.  We used elimination to calculate $d$. Alternatively, returning to the stepping stones analogy discussed earlier, we could have realized that it takes $5$ steps each of size $d$ to move from $t_8=-14$ to $t_{13}=15$. Thus, $5d=15-(-14)=29$ so that $d=\dfrac{29}{5}$.

    3.  We used $t_n=a+(n-1)d$ to calculate $t_6$. Alternatively, since $t_6$ is two terms before $t_8$, we could have calculated $t_6$ as:

        $\begin{aligned} t_6&=t_8-2d\\ &= -14 - 2\left(\dfrac{29}5\right)\\ &= -14-\dfrac{58}{5}\\ &= -\dfrac{128}5\\ \end{aligned}$

### Example 11

!!! info ""

    Determine $x$ such that $6,~x-2,~3x+5$ are the first three terms in an arithmetic sequence.

??? success "Solution"

    For the sequence to be arithmetic, the difference between consecutive terms must be constant.

    We require $t_2-t_1=t_3-t_2$:

    $\begin{aligned} t_2-t_1 &= t_3-t_2\\ (x-2) - 6 &= (3x+5)-(x-2)\\ x-2-6 &= 3x+5-x+2\\ x-8 &= 2x+7\\ -8 &= x+7\\ x &= -15 \end{aligned}$

    Therefore, the sequence $6,~x-2,~3x+5$ is arithmetic when $x=-15$.

    In that case, the three terms are:

    <!-- -->

    -   $t_1=6$,
    -   $t_2=-15-2=-17$, and
    -   $t_3 = 3(-15)+5 =-40$.

    Notice that these three terms share a common difference of $d=-23$ so they do form an arithmetic sequence.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we were introduced to arithmetic sequences.\
    We saw that:

    <!-- -->

    -   An arithmetic sequence is a sequence in which each term after the first term is obtained by adding a constant $d$ to the previous term. The constant $d$ is called the common difference.
    -   An arithmetic sequence with first term $a$ and common difference $d$ has recursive formula

    $t_1=a \\ t_n=t_{n-1}+d, ~~\text{for } n \ge 2$

    <!-- -->

    -   An arithmetic sequence with first term $a$ and common difference $d$ has general term

    $t_n=a+(n-1)d$

    <!-- -->

    -   The general term can be used to solve a variety of questions, including:

        <!-- -->

        -   Determining the number of terms in an arithmetic sequence that has a last term.
        -   Determining any term in an arithmetic sequence given two terms in the sequence.

### Take It With You

An arithmetic sequence is a sequence in which each pair of consecutive terms has a common difference. Another type of sequence is one in which each pair of consecutive terms has a common ratio.

For example, the sequence $5, ~10, ~20, ~40$ has a common ratio since $\dfrac{40}{20}=\dfrac{20}{10}=\dfrac{10}{5}=2$.

If the first term of such a sequence is $a$ and the common ratio is $r$, see if you can determine an expression for the general term, $t_n$.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* What is an Arithmetic Sequence?

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* What is an Arithmetic Sequence?

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* What is an Arithmetic Sequence?

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* The General Term of an Arithmetic Sequence.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* The General Term of an Arithmetic Sequence.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Working With the General Term.

## Exercises

1.  The following information is taken from an arithmetic sequence. Determine the first term, $a$, of the sequence.

    <!-- -->

    a.  $t_5=27$, $d=-3$
    b.  $t_8=12$, $t_9=20$
    c.  $t_4 = \dfrac23$, $t_5=\dfrac12$

2.  The following information is taken from an arithmetic sequence with first term $a$. Determine the common difference and the simplified general term.

    <!-- -->

    a.  $t_3=20$, $a=-4$
    b.  $t_7=\dfrac{47}{10}$, $a=-\dfrac{1}{10}$

3.  An arithmetic sequence has general term $t_n=5n-\dfrac{14}{3}$. Determine the first term, $a$, and common difference, $d$.

4.  Which of the following sequences could be arithmetic? Explain your answer.

    <!-- -->

    a.  $459,~436,~413,~390,\ldots$
    b.  $x, ~2x+3, ~3x+6, ~4x+9, \ldots$
    c.  The sequence of $y$-values that satisfy $y=2x^2-3x+4$ for each term number, $x \in \mathbb{N}$.
    d.  The sequence of $y$-values that satisfy $4x+5y-17=0$ for each term number, $x \in \mathbb{N}$.

5.  Sheri is starting a running program. This week, she runs $3$ laps per day at her local track. Each subsequent week she plans to run $2$ laps more per day than the previous week.

    <!-- -->

    a.  How many laps will she run each day of the third week?
    b.  In which week will she run $11$ laps per day?

6.  The general term of an arithmetic sequence is $t_n=46+7n$. Is $472$ a term in this sequence? Explain your answer.

7.  The following information is taken from an arithmetic sequence. Determine the simplified general term.

    <!-- -->

    a.  $t_6=75$, $t_{10}=55$
    b.  $t_5=-\dfrac45$, $t_{20}=-\dfrac{34}{5}$

8.  Chen is planting trees in a clear-cut for the summer. As a beginner, he is only able to plant $500$ trees on his first day, but he improves at a steady rate with practice. The second day he plants $545$ trees, and the third day he plants $590$ trees. The number of trees he plants per day continues to grow arithmetically for the first three weeks that he works. Chen works $5$ days per week.

    <!-- -->

    a.  How many trees will he plant per day on the last day of his second week?
    b.  After how many days of work will he surpass planting $1000$ trees per day?

9.  The following two sequences are each arithmetic. For each sequence, Grey writes all the terms out until he first reaches a number larger than $100$. Of the two lists that Grey writes, which has fewer terms? Explain your answer.

    **Sequence 1**: $-4, ~4, ~12, \ldots$

    **Sequence 2**: $5, ~11, ~17, \ldots$

10. In an arithmetic sequence, $t_2=4x$, $t_3=5x-1$, and $t_5=8x$. Determine the value of $x$.

??? success "Answers"

    1.  <!-- -->

        a.  $a=39$
        b.  $a=-44$
        c.  $a=\dfrac76$

    2.  <!-- -->

        a.  The common difference is $d=12$ and the general term is $t_n=12n-16$.
        b.  The common difference is $d=\dfrac45$ and the general term is $t_n=\dfrac45n-\dfrac{9}{10}$.

    3.  The values are $a=\dfrac13$ and $d=5$.

    4.  <!-- -->

        a.  The sequence could be arithmetic.
        b.  The sequence could be arithmetic.
        c.  The sequence is not arithmetic.
        d.  The sequence is arithmetic.

    5.  <!-- -->

        a.  She runs $7$ laps.
        b.  In week $5$.

    6.  $472$ is not in the sequence.

    7.  <!-- -->

        a.  $t_n=-5n+105$
        b.  $t_n = -\dfrac25n+\dfrac65$

    8.  <!-- -->

        a.  He will plant $905$ trees on the last day of his second week.
        b.  Chen will first surpass planting $1000$ trees per day on his $13$<sup>th</sup> day of work.

    9.  The list corresponding to Sequence 1 has fewer terms: there are $15$ terms in the list corresponding to Sequence 1 and $17$ terms in the list corresponding to Sequence 2.

    10. $x=-3$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Applying the general term, $t_n=a+(n-1)d$, with $a=-4$ and $t_3=20$:

            $\begin{aligned} t_n &= a+(n-1)d\\ 20 &= -4 + (3-1)d\\ 20 &= -4+2d\\ 2d &= 24\\ d &= 12 \end{aligned}$

            Thus, the simplified general term is:

            $\begin{aligned} t_n &= a+(n-1)d\\ &= -4 + 12(n-1)\\ &= -4+12n-12\\ &= 12n-16\\ \end{aligned}$

            Therefore, the common difference is $d=12$ and the general term is $t_n=12n-16$.

        b.  Applying the general term, $t_n=a+(n-1)d$, with $a=-\dfrac{1}{10}$ and $t_7=\dfrac{47}{10}$:

            $\begin{aligned} t_n &= a+(n-1)d\\ \dfrac{47}{10} &= -\dfrac{1}{10} + (7-1)d\\ \dfrac{47}{10} &= -\dfrac{1}{10} + 6d\\ 6d &= \dfrac{48}{10} \\ d &= \dfrac{8}{10}\\ &= \dfrac{4}{5} \end{aligned}$

            Thus, the simplified general term is:

            $\begin{aligned} t_n &= a + (n-1)d\\ &= -\dfrac{1}{10} + \dfrac{4}{5}(n-1)\\ &= -\dfrac{1}{10} + \dfrac{4}{5}n- \dfrac{4}{5}\\ &= \dfrac{4}{5}n -\dfrac{9}{10}\\ \end{aligned}$

            Therefore, the common difference is $d=\dfrac45$ and the general term is $t_n=\dfrac45n-\dfrac{9}{10}$.

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  We can subtract consecutive terms to see if the sequence has a common difference.

            $t_2-t_1=436-459=-23\\ t_3-t_2=413-436=-23\\ t_4-t_3=390-413=-23$

            The differences are constant (the constant difference is $-23$); therefore, this sequence could be arithmetic. We have only claimed that this sequence "could be" arithmetic because there are multiple sequences (infinitely-many in fact) that could have these same first four terms.

        b.  We can subtract consecutive terms to see if the sequence has a common difference.

            $t_2-t_1=2x+3-x=x+3\\ t_3-t_2=3x+6-(2x+3)=x+3\\ t_4-t_3=4x+9-(3x+6)=x+3$

            The differences are constant (the constant difference is $x+3$); therefore, this sequence could be arithmetic.

        c.  Arithmetic sequences follow a linear pattern. Since the relation $y=2x^2-3x+4$ is quadratic, the related sequence of $y$-values is not arithmetic.

        d.  Arithmetic sequences follow a linear pattern. Since the relation $4x+5y-17=0$ is linear and since $x \in \mathbb{N}$, the related sequence of $y$-values is arithmetic.

    5.  There is no solution provided for this question.

    6.  If $472$ is in the sequence, there is a positive integer, $n$, such that $t_n=472$. Using the general term, we can solve for $n$:

        $\begin{aligned} t_n &= 46+7n\\ 472 &= 46 + 7n\\ 7n &= 426\\ n & \approx 60.9 \end{aligned}$

        Since the value of $n$ is not a positive integer, it is not a valid term number.

        Therefore, $472$ is not in the given sequence.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The sequence of the number of trees that Chen plants per day starting from his first day of work is $500,~545,~590,\ldots$

            Since Chen improves at a steady rate with practice, the common difference is $d=545-500=45$ (or $d=590-545=45$).

            Applying the general term, $t_n=a+(n-1)d$, with $a=500$ and $d=45$:

            $\begin{aligned} t_n &= a+(n-1)d\\ &= 500 + 45(n-1)\\ &= 500+45n-45\\ &= 45n+455\\ \end{aligned}$

            Since Chen works $5$ days per week, the last day of his second week corresponds to $n=10$:

            $\begin{aligned} t_n &= 45n+455\\ &= 45(10)+455\\ &= 905 \end{aligned}$

            Therefore, Chen will plant $905$ trees on the last day of his second week.

        b.  We require the smallest value of $n$ such that $t_n \gt 1000$. Since $t_n=45n+455$, we require:

            $\begin{aligned} 45n+455 & \gt 1000\\ 45n &\gt 545\\ n &\gt 12. \bar{1} \end{aligned}$

            Therefore, Chen will first surpass planting $1000$ trees per day on his $13$<sup>th</sup> day of work. We note that this day is within his first three weeks of work, the time period during which the sequence of the number of planted trees per day is arithmetic.

    9.  There is no solution provided for this question.

    10. Since the sequence is arithmetic, we know that there is a constant difference between each term.

        Note, though, that we are given terms $2$, $3$, and $5$, not three consecutive terms.

        The difference between terms $3$ and $5$ is twice as much as the difference between terms $2$ and $3$:

        $\begin{aligned} t_5-t_3 &= 2(t_3-t_2)\\ 8x-(5x-1) &= 2(5x-1-4x)\\ 8x-5x+1 &= 2(x-1)\\ 3x+1 &= 2x-2\\ x &= -3 \end{aligned}$

        Therefore, $x=-3$.
