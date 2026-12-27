---
title: "Lesson 10: Decreasing Sequences"
source: "https://courseware.cemc.uwaterloo.ca/27/69/assignments/535"
course: "Grade 7/8 Mathematics"
---

# Lesson 10: Decreasing Sequences

## Try This

### Which One Doesn't Belong?

Consider the following four sequences. Which sequence doesn't belong?

**Sequence 1**

$1,~2,~3,~5,~8,\ldots$

**Sequence 2**

$4,~8,~12,~16, \ldots$

**Sequence 3**

$-1,~3,~7,~11,~14, \ldots$

**Sequence 4**

$99,~98,~97,~96, \ldots$

Take a moment and try this problem on your own.

This is actually a bit of a misleading question, because you can argue that any of these four sequences don't belong.

For example, you can argue that Sequence 1, which is $1,~2,~3,~5,~8 \ldots$, doesn't belong because the difference between consecutive terms is not constant.

Alternatively, you may think that Sequence 2, which is $4,~8,~12,~16, \ldots$, doesn't belong because it's the only sequence containing even numbers.

Sequence 3, which is $-1,~3,~7,~11,~14,\ldots$, is the only sequence for which the first term is negative, so it could not belong for that reason.

Finally, you may argue that Sequence 4, which is $99,~98,~97,~96, \ldots$, doesn't belong because it's the only decreasing sequence in the group.

Sequences 2 and 3 represent the types of sequences that we have looked at in detail throughout our patterning unit. Sequence 1 is composed of the Fibonacci numbers, which we have also seen before today. But decreasing sequences like Sequence 4 are new to us. Specifically, how would we find the general term of a decreasing sequence? What we continue to see is that there are differences among sequences but that there are also many similarities.

### Lesson Goals

<!-- -->

-   Define a decreasing sequence.
-   Discuss bounds on decreasing sequences.
-   Solve problems involving decreasing sequences.

### Try This!

The sequence $20,~19,~18,~17, \ldots$ represents the number of squares in each term of the following image sequence.

![Term 1 has 20 squares, term 2 has 19 squares, term 3 has 18 squares and term 4 has 17 squares.](../../../assets/cemc/grade-7-8-mathematics/821b2bf9-trythis-squares.svg)

<!-- -->

1.  Write an equation to represent the relationship between the number of squares and the term number.
2.  Can this sequence continue forever?

<small>Think about this problem, then move on to the next part of the lesson.</small>

## Representing Decreasing Sequences

### Exploring Decreasing Sequences

To begin, let's take a closer look at a decreasing sequence. We know that they are new, so let's determine what makes them different.

To do this, consider the following sequence:

$99,~98,~97,~96, \ldots$

Our first step is to use a table to represent the sequence along with the corresponding term numbers. Remember that the first term in the sequence goes in the first row of the table. So we write $99$ in the first row, followed by $98$, $97$, $96$, and so on.

| Term Number | Term Value |
| --- | --- |
| $1$ | $99$ |
| $2$ | $98$ |
| $3$ | $97$ |
| $4$ | $96$ |

Looking at the table, we can see the pattern rule if we compare the entries $99$, $98$, $97$, and $96$ in the second column.

The pattern rule is start at $99$ and subtract $1$ each time.

Using the information in the table, we can also graph the ordered pairs obtained from pairing the terms in the sequence with their term numbers.

Graphing a decreasing sequence is very similar to graphing an increasing sequence.

![Graph with the Term Number from 1 to 5 along the horizontal axis, and the Term Values up to 100 along the vertical axis. Four points are plotted at (1,99), (2,98), (3,97), and (4,96).](../../../assets/cemc/grade-7-8-mathematics/46e81510-decreasing_1.svg)

Finally, we would also use the table to find a general term for the sequence. Examine the table and see if you can find the general term.

| Term Number | Term Value |
| --- | --- |
| $1$ | $99$ |
| $2$ | $98$ |
| $3$ | $97$ |
| $4$ | $96$ |

If you try all of our usual strategies for finding a general term, nothing really seems to work. Recall that when we're looking for the general term, we are looking for a relationship across the rows in the table, specifically between the term number and the term value. What do you notice when you look at the rows in the table?

One observation you might make is that the sum of the numbers in each row is equal to $100$, for example in the first row, term number $1$ plus term value $99$ equals $100$.

Instead, we're going to write the term values as

<!-- -->

-   $99$ is equal to $100$ subtract $1$, where $1$ is the term number,
-   $98$ is equal to $100$ subtract $2$, where $2$ is the term number,
-   $97$ is equal to $100$ subtract $3$ where $3$ is the term number, and
-   $96$ is equal to $100$ subtract $4$.

| Term Number | Term Value |
| --- | --- |
| $1$ | $99 = {100-1}$ |
| $2$ | $98 = {100-2}$ |
| $3$ | $97 = {100-3}$ |
| $4$ | $96 = {100-4}$ |
| $\vdots$ | $\vdots \qquad$ |
| $n$ | $100-n$ |

Therefore, if $n$ represents the term number, then the term value is equal to $100$ subtract $n$.

We can write the equation

$V=100-n$

to represent the relationship between the term number, $n$, and the term value, $V$.

Let's see what makes a decreasing sequence different from what we've learned so far.

<!-- -->

-   The table starts at a higher value and then decreases.

-   The graph, as we move right, the line decreases.

    ![Graph with the Term Number from 1 to 5 along the horizontal axis, and the Term Values up to 100 along the vertical axis. Four points are plotted at (1,99), (2,98), (3,97), and (4,96). A line is drawn through the four points.](../../../assets/cemc/grade-7-8-mathematics/c9c2016d-decreasing_2.svg)

-   In the general term, we usually see $n$ plus or minus a number. But now, this general term is a number subtract $n$.

It seems like finding the general term of a decreasing sequence is the most new to us. Let's practice finding the general term of decreasing sequences and writing relationships between the term number and the term value.

### Example 1

!!! info ""

    Consider the following sequence

    $65,~64,~63,~62, \ldots$

    Find an equation to represent the relationship between the term number and the term value.

??? success "Solution"

    First, we represent the sequence in a table. Since the question is asking us to find an equation, we are looking for the relationship between the term number and the term value.

    What do you notice when looking at the rows in the table?

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | $65$ |
    | $2$ | $64$ |
    | $3$ | $63$ |
    | $4$ | $62$ |
    | $\vdots$ | $\vdots$ |

    One observation you might make is that the sum of the numbers in each row is equal to $66$. This important observation helps us to find the relationship between the term number and the term value. So we have that

    <!-- -->

    -   in the first row, $1$ plus $65$ is equal to $66$,
    -   in the second row, $2$ plus $64$ is equal to $66$,
    -   in the third row, $3$ plus $63$ is equal to $66$, and
    -   in the fourth row, $4$ plus $62$ is equal to $66$.

    Now instead, we're going to write the term values as

    <!-- -->

    -   $65$ is equal to $66$ subtract $1$, where $1$ is the term number,
    -   $64$ is equal to $66$ subtract $2$, where $2$ is the term number,
    -   $63$ is equal to $66$ subtract $3$, and
    -   $62$ is equal to $66$ subtract $4$.

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | $65 {= 66-1}$ |
    | $2$ | $64 {= 66-2}$ |
    | $3$ | $63 {= 66-3}$ |
    | $4$ | $62 {= 66-4}$ |
    | $\vdots$ | $\vdots \quad$ |
    | $n$ | $66-n$ |

    Therefore, if $n$ represents the term number, then the term value is equal to $66-n$.

    We write the equation

    $V=66-n$

    to represent the relationship between the term number, $n$, and the term value, $V$.

    I'd like you to quickly notice that this equation is similar to the one from the previous example. They are both written as a number subtract $n$.

### Check Your Understanding 1

#### Question

Consider the following sequence:

$26,~25,~24,~23, \ldots$

Write an equation to represent the relationship between the term number, $n$, and the term value, $V$.

??? success "Answer"

    $V=27-n$

    **Feedback**

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | $26 {= 27-1}$ |
    | $2$ | $25 {= 27-2}$ |
    | $3$ | $24 {= 27-3}$ |
    | $4$ | $23 {= 27-4}$ |
    | $\vdots$ | $\vdots \quad$ |
    | $n$ | $27-n$ |

    Therefore, the equation

    $V=27-n$

    represents the relationship between the term number, $n$, and the term value, $V$.

## The General Term

### Example 2

!!! info ""

    Consider the following sequence

    $-2,-4,-6,-8, \ldots$

    Notice that again, this is a decreasing sequence because the terms are getting smaller.

    Find an equation to represent the relationship between the term number and the term value.

??? success "Solution"

    As always, we start by putting this information in a table.

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | $-2$ |
    | $2$ | $-4$ |
    | $3$ | $-6$ |
    | $4$ | $-8$ |

    What do you notice about the values $-2$, $-4$, $-6$, and $-8$, in the second column?

    The values are decreasing by $2$ each time. Or in other words, the difference between consecutive terms in this sequence is $-2$.

    As we've done before, let's use this fact and try multiplying the term numbers by $-2$.

    We have that

    <!-- -->

    -   in the first row, $1$ times $-2$ is equal to $-2$,
    -   in the second row, $2$ times $-2$ is equal to $-4$,
    -   in the third row, $3$ times$-2$ is equal to $-6$, and
    -   in the fourth row, $4$ times $-2$ is equal to $-8$.

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | ${\overset{\times (-2)}\longrightarrow} \quad -2$ |
    | $2$ | ${\overset{\times (-2)}\longrightarrow} \quad -4$ |
    | $3$ | ${\overset{\times (-2)}\longrightarrow} \quad -6$ |
    | $4$ | ${\overset{\times (-2)}\longrightarrow} \quad -8$ |
    | $\vdots$ | $\vdots$ |
    | $n$ | $(-2) n$ |

    Therefore, if $n$ represents the term number, then the term value is equal to $n$ times $-2$, or $(-2) n$.

    Furthermore, the equation

    $V=(-2)n$

    represents the relationship between the term number, $n$, and the term value, $V$.

### Example 3

!!! info ""

    Consider the following decreasing sequence

    $55,~52,~49,~46, \ldots$

    Find an equation to represent the relationship between the term number and the term value.

??? success "Solution"

    First, we represent this sequence in a table.

    | Term Number | Rough Work | Term Value |
    | --- | --- | --- |
    | $1$ |   | $55$ |
    | $2$ |   | $52$ |
    | $3$ |   | $49$ |
    | $4$ |   | $46$ |

    Once this sequence is represented in a table, we use the fact that the difference between the consecutive terms $55$, $52$, $49$, and $46$, is $-3$.

    Let's start by multiplying the values in the first column by $-3$ in our rough work.

    <!-- -->

    -   in the first row, $1$ times $-3$ is equal to $-3$,
    -   in the second row, $2$ times $-3$ is equal to $-6$,
    -   in the third row, $3$ times $-3$ is equal to $-9$, and
    -   in the fourth row, $4$ times $-3$ is equal to $-12$.

    | Term Number | Rough Work | Term Value |
    | --- | --- | --- |
    | $1$ | ${\overset{\times (-3)}\longrightarrow} \ -3 \ {\overset{+58}\longrightarrow}$ | $55$ |
    | $2$ | ${\overset{\times (-3)}\longrightarrow} \ -6 \ {\overset{+58}\longrightarrow}$ | $52$ |
    | $3$ | ${\overset{\times (-3)}\longrightarrow} \ -9 \ {\overset{+58}\longrightarrow}$ | $49$ |
    | $4$ | ${\overset{\times (-3)}\longrightarrow} \; -12 \ {\overset{+58}\longrightarrow}$ | $46$ |

    The next question we ask ourselves is what value must we add to each value in the rough work column to get the corresponding value in the term value column?

    To make this work, we must add $58$ each time.

    | Term Number | Rough Work | Term Value |
    | --- | --- | --- |
    | $1$ | ${\overset{\times (-3)}\longrightarrow} \ -3 \ {\overset{+58}\longrightarrow}$ | $55$ |
    | $2$ | ${\overset{\times (-3)}\longrightarrow} \ -6 \ {\overset{+58}\longrightarrow}$ | $52$ |
    | $3$ | ${\overset{\times (-3)}\longrightarrow} \ -9 \ {\overset{+58}\longrightarrow}$ | $49$ |
    | $4$ | ${\overset{\times (-3)}\longrightarrow} \; -12 \ {\overset{+58}\longrightarrow}$ | $46$ |
    | $\vdots$ | $\vdots$ | $\vdots$ |
    | $n$ | ${\overset{\times (-3)} \longrightarrow} (-3)n {\overset{+58}\longrightarrow}$ | $(- 3) n +58$ |

    Therefore, if $n$ represents the term number, then the term value is equal to $n \times -3 + 58$, or $(- 3) n +58$.

    Furthermore, the equation

    $V=(-3)n+58$

    represents the relationship between the term number, $n$, and the term value, $V$.

### Check Your Understanding 2

#### Question

Consider the following sequence

$9,~1,-7,-15,\ldots$

Write an equation to represent the relationship between the term number, $n$, and the term value, $V$.

??? success "Answer"

    $V=(-8)n+17$

    **Feedback**

    | Term Number | Rough Work | Term Value |
    | --- | --- | --- |
    | $1$ | ${\overset{\times (-8)}\longrightarrow} \; -8 \ {\overset{+17}\longrightarrow}$ | $9$ |
    | $2$ | ${\overset{\times (-8)}\longrightarrow} \; -16 \ {\overset{+17}\longrightarrow}$ | $1$ |
    | $3$ | ${\overset{\times (-8)}\longrightarrow} \; -24 \ {\overset{+17}\longrightarrow}$ | $-7$ |
    | $4$ | ${\overset{\times (-8)}\longrightarrow} \; -32 \ {\overset{+17}\longrightarrow}$ | $-15$ |
    | $\vdots$ | $\vdots$ | $\vdots$ |
    | $n$ | ${\overset{\times (-8)} \longrightarrow} (-8)n {\overset{+17}\longrightarrow}$ | $(- 8) n +17$ |

    Therefore, the equation

    $V=(-8)n+17$

    represents the relationship between the term number, $n$, and the term value, $V$.

## Finite Sequences

### Try This Problem Revisited

Let's now go back and revisit our Try This problem.

!!! info ""

    $20,~19,~18,~17, \ldots$ represents the number of squares in each term of the following image sequence.

    ![Term 1 has 20 squares, term 2 has 19 squares, term 3 has 18 squares, and term 4 has 17 squares.](../../../assets/cemc/grade-7-8-mathematics/bde47ca8-trythis-squares.svg)

    Write an equation to represent the relationship between the number of squares and the term number.

??? success "Solution"

    We're gonna start by putting this information into a table. This is a decreasing sequence, so we know that we're gonna have to approach the information slightly differently.

    | **Term Number** | **Term Value** |
    | --- | --- |
    | $1$ | $20$ |
    | $2$ | $19$ |
    | $3$ | $18$ |
    | $4$ | $17$ |

    What do you notice when looking at the rows in the table?

    One observation that you might make is that the sum of the numbers in each row is equal to $21$, for example in the first row term number $1$ plus term value $20$ equals $21$. Like in our earlier examples, we can use this important observation to help us find the relationship between the term number and the term value.

    So we can write that

    <!-- -->

    -   $20$ is equal to $21$ subtract $1$, where $1$ is the term number,
    -   $19$ is equal to $21$ subtract $2$, where $2$ is the term number,
    -   $18$ is equal to $21$ subtract $3$, and
    -   $17$ is equal to $21$ subtract $4$.

    | **Term Number** | **Term Value** |
    | --- | --- |
    | $1$ | $20 {=21-1}$ |
    | $2$ | $19 {=21-2}$ |
    | $3$ | $18 {=21-3}$ |
    | $4$ | $17 {=21-4}$ |
    | $\vdots$ | $\vdots$ |
    | $n$ | $21 - n$ |

    Therefore, if $n$ represents the term number, then the term value is equal to $21 - n$.

    Furthermore, the equation

    $V=21-n$

    represents the relationship between the term number, $n$, and the term value, $V$.

    There was also a part b) to this question. Can this sequence continue forever?

    The answer depends on whether we're talking about the number sequence or the image sequence.

    <!-- -->

    -   The number sequence generated by the general term $21 - n$ can continue forever. As $n$ gets larger, the value of $21 - n$ is gonna get smaller. It continues to decrease into the negative values.
    -   However, the image sequence cannot continue forever, because once all $20$ squares have been removed, the sequence ends.

### Finite Sequences

In the Try This problem, the image sequence represented a finite, decreasing sequence. But a finite sequence does not always have to be decreasing.

!!! info ""

    If something is **finite**, then it has a limit or a bound, meaning that it ends.

So far, all of the sequences that we have studied show a progression of numbers with a clear starting point, but that continue indefinitely.

We now want to focus on the fact that there are many sequences, such as try this image sequence, that also have a clear endpoint.

Examples of finite sequences:

<!-- -->

-   **The Divisors of $\bf 12$** are finite because there's only six divisors of $12$.

    $$
    1,~2,~3,~4,~6,~12
    $$

-   **$\bf{2}$-Digit Prime Numbers** are finite, because beyond $97$, the prime numbers have more than two digits.

    $$
    11,~13,~17,~19, \ldots, ~89, ~97
    $$

In our second sequence, $11,~13,~17,~19, \ldots, ~89, ~97$, I want to point out that the ellipsis tells us that the pattern exhibited in the first four terms will continue until the last two terms, $89$ and $97$. We know that $97$ is the last term because there is no ellipsis to indicate that the pattern continues beyond that term.

### Check Your Understanding 3

#### Question

Select all of the sequences given that are finite.

<!-- -->

a.  $50,~42,~,34~,26, \ldots$
b.  $57,~53,~49,~45$
c.  $51,~45,~39,\ldots, ~15$
d.  $66,~73,~80,~87, \ldots$

??? success "Answer"

    <!-- -->

    b.  $57,~53,~49,~45$
    c.  $51,~45,~39,\ldots, ~15$

    **Feedback**

    Recall that a finite sequence is a sequence that ends. These two sequences both end at a particular number, which means they are finite. The other sequences end with "$\ldots$" (an ellipsis), which indicates they continue on forever. That means they are not finite.

### Example 4

We looked at some finite decreasing sequences. If a sequence is finite, we can count the number of terms in it.

!!! info ""

    Consider the following sequence

    $48,~45,~42,~39, \ldots,12$

    How many terms are in this sequence?

Take a moment and try this problem on your own.

??? success "Solution"

    The final term in this sequence has a value of $12$.

    We need to determine the term number that has the same value. To do this, we can use an equation or a graph.

    Let's use an equation.

    You could use the strategies we learned earlier in the lesson to determine the following equation that represents the relationship between each term number, $n$, and term value, $V$.

    $\begin{aligned} V &= (-3)n+51 \\ 12 &=(-3)n + 51 \quad \text{substitute } V=12 \end{aligned}$

    Since the final term has a value of $12$, we substituted $V=12$ into the equation.

    Using trial and error, $n=13$ is the only solution to this equation.

    Let's think about this in terms of the original sequence. We have just shown that $12$ is the $13^{th}$ term in this sequence.

    $48,~45,~42,~39, \ldots,\underbrace{12}_{13^{th} \text{ term}}$

    Since $12$ is also the final term in this sequence, we can conclude that the sequence contains $13$ terms.

### Check Your Understanding 4

#### Question (Version 1)

Consider the following sequence

$-2,-8,-14, \ldots, -236$

How many terms are in this sequence?

#### Answer (Version 1)

$40$ terms

#### Feedback (Version 1)

First we need to find the general term of the sequence.

| Term Number | Rough Work | Term Value |
| --- | --- | --- |
| $1$ | ${\overset{\times (-6)}\longrightarrow} \; -6 \ {\overset{+4}\longrightarrow}$ | $-2$ |
| $2$ | ${\overset{\times (-6)}\longrightarrow} \; -12 \ {\overset{+4}\longrightarrow}$ | $-8$ |
| $3$ | ${\overset{\times (-8)}\longrightarrow} \; -18 \ {\overset{+17}\longrightarrow}$ | $-14$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $n$ | ${\overset{\times (-6)} \longrightarrow} (-6)n {\overset{+4}\longrightarrow}$ | $(- 6)n+4$ |

Therefore, the equation

$V= (-6)n+4$

represents the relationship between the term number, $n$, and the term value, $V$.

The final term in this sequence has a value of $-236$. We need to determine the term number that has the same value.

$\begin{aligned} V&=(-6)n+4 \\ -236 &= (-6)n + 4\\ -236 &= (-6)( {40}) + 4\end{aligned}$

Using trial and error, $n=40$.

Therefore, this sequence contains $40$ terms.

#### Question (Version 2)

Consider the following sequence

$25,~16,~7,\ldots, -344$

Find the $16^{th}$ term in this sequence.

#### Answer (Version 2)

$-110$

#### Feedback (Version 2)

First we need to find the general term of the sequence.

| Term Number | Rough Work | Term Value |
| --- | --- | --- |
| $1$ | ${\overset{\times (-9)}\longrightarrow} \; -9 \ {\overset{+34}\longrightarrow}$ | $25$ |
| $2$ | ${\overset{\times (-9)}\longrightarrow} \; -18 \ {\overset{+34}\longrightarrow}$ | $16$ |
| $3$ | ${\overset{\times (-9)}\longrightarrow} \; -27 \ {\overset{+34}\longrightarrow}$ | $7$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $n$ | ${\overset{\times (-9)} \longrightarrow} (-9)n {\overset{+34}\longrightarrow}$ | $(- 9)n+34$ |

Therefore, the equation

$V= (-9)n+34$

represents the relationship between the term number, $n$, and the term value, $V$.

We can substitute $n=16$ into the general term to find the value of the $16^{th}$ term.

$\begin{aligned} V&=(-6)n+34 \\ &=(-9)(19) + 34\\ &=144+34\\ &=-110 \end{aligned}$

Therefore, the $16^{th}$ term has a value of $-110$.

### Example 5

!!! info ""

    Consider the following image sequence of squares.

    ![Term 1 contains 28 squares, term 2 contains 22 squares and term 3 contains 16 squares.](../../../assets/cemc/grade-7-8-mathematics/973fea28-ex6-squares.svg)

    What is the maximum number of terms that this sequence could contain?

Take a moment and try this problem on your own.

??? success "Solution"

    We notice that this is a decreasing sequence because $6$ squares are being removed each time. But this is also a finite sequence because at some point, you will not be able to remove $6$ squares. Since it is a finite sequence, we know that there will be a final term.

    The sequence

    $28,~22,~16, \ldots$

    represents the number of squares in each term of the sequence.

    We need to determine the final term that is greater than zero.

    To do this, we can use an equation or a graph. Since I used an equation in the last example, let's use a graph this time. We have the first three terms of the sequence and we can graph them now.

    ![](../../../assets/cemc/grade-7-8-mathematics/771d8424-ex6-graph_1.svg)

    We can draw a line through the three points that we were given. Every term in the sequence will be on this line.

    ![](../../../assets/cemc/grade-7-8-mathematics/3ae01e12-ex6-graph_2.svg)

    Analyzing the graph, term $5$ has a value of $4$, and term $6$ would have a value of $-2$.

    ![](../../../assets/cemc/grade-7-8-mathematics/d348dad1-ex6-graph_3.svg)

    Since we cannot have $-2$ squares, the final term in this sequence contains $4$ squares.

    ![](../../../assets/cemc/grade-7-8-mathematics/e6ae9c0a-ex6-graph_4.svg)

    Therefore, this sequence can have a maximum of $5$ terms.

### Check Your Understanding 5

#### Question

Consider the following image sequence.

![Term 1 contains 26 triangles, term 2 contains 23 triangles, and term 3 contains 20 triangles.](../../../assets/cemc/grade-7-8-mathematics/a82a5617-CYU5.png)

What is the maximum number of terms that can be in this sequence?

??? success "Answer"

    This sequence can have a maximum of $9$ terms.

    **Feedback**

    The sequence $26,~23,~20, \ldots$ represents the number of triangles in each term of the image sequence. We need to determine the last term that is greater than zero. We can do this using either an equation or a graph.

    **Using an Equation**

    The equation $T=(-3)n+29$ represents the relationship between the term number, $n$ and the number of triangles, $T$. Using trial and errow, we can determine the last term that is greater than zero.

    $\begin{aligned} &\text{try } n={8}: &S&=(-3)({8}) + 29 \\ &&&=5 \\ &\text{try } n={9}: &S&=(-3)({9}) + 29 \\ &&&=2 \\ &\text{try } n={10}: &S&=(-3)({10}) + 29 \\ &&&=-1 \end{aligned}$

    The last term that is greater than zero happens when $n=9$.

    Therefore, this sequence can have a maxiumum of $9$ terms.

    **Using a Graph**

    Using the graph, we can see that the $9^{th}$ term has $2$ triangles. This is the last possible term in the sequence since the next term would results in a negative number of triangles

    ![](../../../assets/cemc/grade-7-8-mathematics/f61906f8-CYU5_1.png)

    Therefore, this sequence can have a maximum of $9$ terms.

## Solving Problems

### Example 6

!!! info ""

    Alma has saved $\$25$. She spends $\$3$ on her morning tea each day.

    How many days can Alma purchase her tea before she runs out of money?

Take a moment and try this problem on your own.

??? success "Solution"

    Using a table, we can start to establish a sequence that represents this problem.

    We see that

    <!-- -->

    -   after day $1$ of buying her tea, Alma has $\$22$ left,
    -   after day $2$, she has $\$19$, and
    -   after day $3$, she has $\$16$.

    | Day | Money $(\$)$ |
    | --- | --- |
    | $1$ | $22$ |
    | $2$ | $19$ |
    | $3$ | $16$ |
    | $\vdots$ | $\vdots$ |

    We need to determine the final term that is greater than or equal to zero.

    To do this, we could use a graph. We have the first three terms of the sequence and we can graph them now.

    ![](../../../assets/cemc/grade-7-8-mathematics/92861e29-ex7_1.svg)

    We can draw a line through the three points that we are given. Every term in the sequence will be on this line.

    ![](../../../assets/cemc/grade-7-8-mathematics/3a6cd728-ex7_2.svg)

    Analyzing the graph, term $8$ has a value of $\$1$ and term $9$ would have the value of negative $\$2$.

    This means that on day $8$, Alma bought her tea and had $\$1$ left over. If she were to try and buy a tea on day $9$ the negative value shows she would have not had enough money.

    ![](../../../assets/cemc/grade-7-8-mathematics/961f4242-ex7_3.svg)

    Therefore, Alma can buy tea for $8$ days before she is unable to purchase tea the next day.

    ![](../../../assets/cemc/grade-7-8-mathematics/0a44e407-ex7_4.svg)

### Example 7

Consider the following two sequences.

**Sequence 1**

$35,~32,~29, \ldots$

**Sequence 2**

$-10, -4,~2, \ldots$

Before I ask you a question about these sequences, I want to talk about some observations.

<!-- -->

1.  Sequence 1 starts off with larger terms than Sequence 2. For example, the first term in Sequence 1, $35$ is greater than the first term in Sequence 2, $-10$, and the second term in Sequence 1, $32$ is greater than the second term in Sequence 2, $-4$.
2.  Sequence 1 is decreasing by $3$ from one term to the next, and Sequence 2 increases by $6$ each term.

You might be able to see right away what these facts tell us about these two sequences, but a graph will make it very clear what's going to happen.

![](../../../assets/cemc/grade-7-8-mathematics/4e16f16d-ex8.svg)

The graph suggests that the values in these two sequences are going to get closer and closer together. This suggests that at some point the two lines will intersect, and which line is on top would switch. When this happens, this indicates that the terms in Sequence 2 have become larger than corresponding terms in Sequence 1.

!!! info ""

    So what I'd like you to do is determine the term number when the terms in Sequence 2 become larger than the corresponding terms in Sequence 1.

Take a moment and try this problem on your own.

Let's now solve this problem together. Since we are given the graph, we can use it.

![](../../../assets/cemc/grade-7-8-mathematics/860983a9-ex8_1.svg)

Extending both lines, we see that they intersect when the term number is $6$. Therefore, starting at term $7$, the terms in Sequence 2 are larger than the corresponding terms in Sequence 1.

![](../../../assets/cemc/grade-7-8-mathematics/876f6cba-ex8_2.svg)

But what if we weren't given the graph? How else could we have solved this problem?

Well, using a table, we can compare corresponding values from the two sequences.

The difference between:

<!-- -->

-   $35$ and $-10$ is $45$.
-   $32$ and $-4$ is $36$.
-   $29$ and $2$ is $27$.

| Sequence 1 | Sequence 2 | Difference<br> (Seq 1 - Seq 2) |
| --- | --- | --- |
| $35$ | $-10$ | $45$ |
| $32$ | $-4$ | $36$ |
| $29$ | $2$ | $27$ |
| $\vdots$ | $\vdots$ | $\vdots$ |

The sequence $45,~36,~27, \ldots$ represents the differences between term values in the two sequences. We recognize this as a decreasing sequence. It tells us that the difference between corresponding values is getting smaller.

As an exercise, consider how you can use the sequence\
$45,~36,~27, \ldots$ to show that the corresponding terms in each sequence are equal at Term $6$.

If you want to go further, show that starting at term $7$, the terms in Sequence 2 become larger than the corresponding terms in Sequence 1.

### Check Your Understanding 6

#### Question (Version 1)

Kash's aquarium is leaking water. At $2$ pm, there are $35$ litres of water in the tank. Each hour, $5$ litres of water leaks out.

How many litres will be in the tank at $7$ pm?

#### Answer (Version 1)

$10$ litres

#### Feedback (Version 1)

We can summarize the information from the question in the following table.

| Number of Hours | Litres of Water Left |
| --- | --- |
| $1$ | $30$ |
| $2$ | $25$ |
| $3$ | $20$ |

We need to determine the value of the $5^{th}$ term since $7$ pm - $2$ pm = $5$ hours. We can find this using an equation.

The equation $W=(-5)n+35$ represents the relationship betwen the number of hours, $n$, and the litres of water left, $W$. We will substitute $n={5}$ to find the value of the $5^{th}$ term.

$\begin{aligned} W&=(-5)({5}) + 35 \\ &= (-25) + 35 \\ &=10\end{aligned}$

Therefore, at $7$pm, there will be $10$ litres left in the tank.

#### Question (Version 2)

A baseball team has $\$100$ to pay for umpire services. Each game, the team contributes $\$12$ to pay the umpire.

What is the maximum number of games the team can pay an umpire for?

#### Answer (Version 2)

The team can pay the umpire for at most $8$ games.

#### Feedback (Version 2)

We can summarize the information from the question in the following table.

| Numer of Games | Money Left $\$$ |
| --- | --- |
| $1$ | $88$ |
| $2$ | $76$ |
| $3$ | $64$ |

We need to determine the last term that is greater than or equal to $0$. We can find this using either an equation or a graph.

**Using an Equation**

The equation $M=(-12)n+100$ represents the relationship between the number of games, $n$, and the money left, $M$. Using trial and error, we can determine the last term that is greater than or equal to $0$.

$\begin{aligned} &\text{try }n={7}: &M&=(-12)({7})+100 \\ &&&=16 \\ &\text{try }n={8}:&M&=(-12)({8})+100 \\ &&&=4 \\ &\text{try }n={9}:&M&=(-12)({9})+100 \\ &&&=-8\end{aligned}$

The last term that is greater than or equal to $0$ happens when $n=8$.

Therefore, the team can pay an umpire for at most $8$ games.

**Using a Graph**

The graph shows that after $8$ games, the team has $\$4$ left. This is not enough to pay another umpire.

![](../../../assets/cemc/grade-7-8-mathematics/e5cac157-CYU6.png)

Therefore, the team can pay an umpire for at most $8$ games.

### Take It With You

The following two sequences are called *alternating sequences* because the terms alternate in sign.

**Sequence 1**

$-1,~2, ~-2,~4,~ -3,~6,~ -4,~8, \ldots$

**Sequence 2**

$4,~ -7,~10, ~-13,~16,~ -19, \ldots$

<!-- -->

1.  Describe a pattern rule for each sequence.
2.  Determine the $50^{th}$ term in each sequence. Describe how you got the $50^{th}$ term using your pattern rule.

## Exercises

1.  The general term of a sequence is $(-3)n+85$. What are the first five terms of the sequence?

2.  Find the general term of each of the following sequences. Note that, in each of the sequences, the difference between consecutive terms is always the same.

    <!-- -->

    a.  $12, ~11, ~10, ~9, \ldots$
    b.  $19,~ 17, ~15, ~13, \ldots$
    c.  $8,~ 3,~ -2,~ -7, \ldots$

3.  In a sequence of numbers, the first term is $500$ and each new term is determined by dividing the previous term by $2$ and then adding $10$. For example, the second term in the sequence is $260$ because we divide $500$ by $2$ to get $250$ and then add $10$ to get $260$.

    <!-- -->

    a.  What is the $4^{th}$ term in this sequence?
    b.  What is the first odd number in the sequence?

4.  A finite sequence begins with $121,~ 117, ~113,~ 109, \ldots$ and continues by subtracting $4$ from the previous term. If the last term in the sequence is $5$, then how many terms are in the sequence?

5.  Water in a pool starts at a height of $200$ cm and is pumped out at a constant rate so that the height decreases by $5$ cm per minute.

    <!-- -->

    a.  Write a sequence to represent the height of the water in the pool over the first $5$ minutes.
    b.  If this pattern continues to the $50^{th}$ minute, then what is the $50^{th}$ term in this sequence? Explain what your answer means.
    c.  Suppose that the pump ran for $50$ minutes. Sketch a graph that could represents the water level in the pool over the $50$-minute period.

6.  A truck drivers dashboard displays the distance she can travel until the gas tank is empty. After $1$ hour on the road, the truck displays that she has $645$ km until the tank is empty. The following table shows various odometer readings at other times during her drive.

    | **Time on Road (hours)** | **Kilometres until Empty** |
    | --- | --- |
    | $1$ | $645$ |
    | $2$ | $570$ |
    | $4$ | $420$ |
    | $7$ | $195$ |

    <!-- -->

    a.  Write an expression that could represent the kilometres until empty after $h$ hours.
    b.  If the low fuel light comes on when there are $80$ km left until empty, then for how long can the truck driver travel? You can assume that her boss wants her to fill up as soon as the light comes on to be safe.

7.  A ball falls from a height of $16$ m and bounces straight up and down until it comes to rest. Each time it hits the ground, it bounces up to half the height from which it just fell. For example, the height of the first bounce will be $8$ m. What is the total distance that the ball has travelled at the moment it reaches the top of a bounce of height $1$ m?

8.  An *arithmetic sequence* is a sequence in which each term after the first is obtained from the previous term by adding a constant. For example, the sequence $13,~10,~7,~4,~1$ is an arithmetic sequence where the constant added is $(-3)$. Notice that the terms in the arithmetic sequence $13,~10,~7,~4,~1$ have a sum of $35$.

    <!-- -->

    a.  Find all arithmetic sequences with the following properties:

        <!-- -->

        -   There are five terms in the sequence.
        -   All of the terms are positive integers.
        -   The sum of the terms is $35$.

    b.  What other arithmetic sequences can you find in part a) if you are allowed to change the second property in part a) to be that all of the terms are integers (instead of only positive integers)?

??? success "Answers and Solutions"

    1.  To determine the first five terms in the sequence, we must substitute $n=1,~2,~3,~4,~5$ into the given expression for the general term. We display the calculations in the following table.

        | $n$ | $(-3)n+85$ |
        | --- | --- |
        | $1$ | $\begin{aligned} (-3)n+85 &= (-3)(1)+85 \\ &= 82 \end{aligned}$ |
        | $2$ | $\begin{aligned} (-3)n+85 &= (-3)(2)+85 \\ &= 79 \end{aligned}$ |
        | $3$ | $\begin{aligned} (-3)n+85 &= (-3)(3)+85 \\ &= 76 \end{aligned}$ |
        | $4$ | $\begin{aligned} (-3)n+85 &= (-3)(4)+85 \\ &= 73 \end{aligned}$ |
        | $5$ | $\begin{aligned} (-3)n+85 &= (-3)(5)+85 \\ &= 70 \end{aligned}$ |

        Therefore, the first five terms in the sequence are $82,~ 79,~ 76,~ 73, ~70$.

    2.  <!-- -->

        a.  First, we represent the sequence in a table. Then, we look for a relationship between the term values and their corresponding term numbers.

            | Term Number | Term Value |
            | --- | --- |
            | $1$ | $12$ |
            | $2$ | $11$ |
            | $3$ | $10$ |
            | $4$ | $9$ |
            | $\vdots$ | $\vdots$ |
            | $n$ | $13-n$ |

            Therefore, the general term of the sequence $12, ~11, ~10,~ 9, \ldots$ is $13-n$.

        b.  First, we represent the sequence in a table. Then, we look for a relationship between the term values and their corresponding term numbers.

            | Term Number | Term Value |
            | --- | --- |
            | $1$ | $19$ |
            | $2$ | $17$ |
            | $3$ | $15$ |
            | $4$ | $13$ |
            | $\vdots$ | $\vdots$ |
            | $n$ | $(-2)n+21$ |

            A possible general term of the sequence $19,~ 17, ~15, ~13, \ldots$ is $(-2)n+21$.

        c.  First, we represent the sequence in a table. Then, we look for a relationship between the term values and their corresponding term numbers.

            | Term Number | Term Value |
            | --- | --- |
            | $1$ | $8$ |
            | $2$ | $3$ |
            | $3$ | $-2$ |
            | $4$ | $-7$ |
            | $\vdots$ | $\vdots$ |
            | $n$ | $(-5)n+13$ |

            A possible general term of the sequence $8, ~3, ~-2,~ -7, \ldots$ is $(-5)n+13$.

    3.  <!-- -->

        a.  To determine the $4^{th}$ term in the sequence we use the pattern rule and extend the sequence.

            $$
            500, ~260, ~140,~ 80
            $$

            Therefore, the $4^{th}$ term is $80$.

        b.  To determine the first odd number in the sequence, we continue extending the sequence using the pattern rule.

            $$
            500,~ 260, ~140, ~80, ~50,~ 35
            $$

            We see that the first odd number in the sequence is $35$.

    4.  First, we use a table to find the general term of the sequence so that we can write an equation to represent the relationship between the term value and the term number in this sequence.

        | Term Number | Term Value |
        | --- | --- |
        | $1$ | $121$ |
        | $2$ | $117$ |
        | $3$ | $113$ |
        | $4$ | $109$ |
        | $\vdots$ | $\vdots$ |
        | $n$ | $(-4)n+125$ |

        Therefore, for any term value $V$, the equation

        $$
        V=(-4)n+125
        $$

        represents the relationship between the term value and the term number. We can use this equation to determine the term number of the last term in the sequence, $5$, by substituting in $V=5$.

        $$
        \begin{align*} V&=(-4)n+125 \\ 5&=(-4)n+125 & \text{since } V=5 \end{align*}
        $$

        Since $(-4)\times 30 + 125 = 5$, the term number is $n = 30$. Since this is the term number of the last number in the sequence, there must be $30$ terms in this sequence.

    5.  <!-- -->

        a.  $195, ~190, ~185,~ 180,~ 175, \ldots$

        b.  We can represent the sequence from part a) in a table and look for a relationship between the term numbers and the corresponding term values.

            | Minutes Passed | Height of Water (cm) |
            | --- | --- |
            | $1$ | $195$ |
            | $2$ | $190$ |
            | $3$ | $185$ |
            | $4$ | $180$ |
            | $5$ | $175$ |
            | $\vdots$ | $\vdots$ |
            | $m$ | $(-5)m+200$ |

            If $H$ represents the height of the water, then the equation

            $$
            H = (-5)m+200
            $$

            represents the relationship between the height of the water and the number of minutes that have passed.\
            If we were to extend this sequence to the $50^{th}$ term (or minute), then we would get the following term value for $m = 50$:

            $$
            \begin{align*} H &= (-5)m+200 \\ H&= (-5)(50) + 200 & \text{since } m=50 \\ H&= -250 + 200 \\ H&= -50 \end{align*}
            $$

            If this pattern continues to the $50^{th}$minute, the height of the water would be $-50$ cm. This answer does not make sense in the context of the original question. A negative height would mean that the height of the water is below the bottom of the pool.

        c.  In the following graph, we show that once the water level reaches $0$ cm it remains at $0$ cm. This is meant to show that even if the pump is left running, it cannot pump water out of the pool that is not there.

            ![](../../../assets/cemc/grade-7-8-mathematics/97b7cffc-AS-Q5c.svg)

    6.  <!-- -->

        a.  Notice that we do not have information for every hour. In particular, we are missing readings for $3$, $5$, and $6$ hours. If we leave empty slots for these readings, then we can think of the sequence as follows:

            $$
            645, ~570,~ \boxed{\phantom\square}, ~420, ~\boxed{\phantom\square},~\boxed{\phantom\square}, ~195, \ldots
            $$

            One way to create an expression for this sequence is to assume that the tank decreases by the same number of kilometres every hour. If we assume that the difference between consecutive terms in the sequence remains the same and given that $645-570=75$ and $570-420=150$, the third term in this sequence would be $570 - 75 = 495$. Using our previous strategies, an expression that represents the kilometres until empty is $(-75)h+720$ where $h$ is the number of hours on the road.\
            To be sure that this is valid, let's verify that when $h=7$, the expression gives $(-75)h+720=195$.

            $$
            \begin{align*} (-75)h+720 &= (-75)(7) + 720 & \text{since } h=7 \\ &= -525 + 720 \\ &=195 \end{align*}
            $$

        b.  We need to determine after how many hours the fuel light turns on. Since the fuel light comes on at $80$ km to empty, we are looking for the number of hours, $h$, that satisfies the equation

            $$
            (-75)h + 720 = 80
            $$

            Trial and error will show that

            $$
            \begin{align*} (-75)\times (8) + 720 &= 120\\ (-75)\times (9) +720 & = 45 \end{align*}
            $$

            This means that the fuel light will not be on after $8$ hours of driving, but will be on after $9$ hours of driving. This means that the driver will need to fill up after she has been driving for around $8.5$ hours.

    7.  The ball travels $16$ m down, then $8$ m up and $8$ m down, then $4$ m up and $4$ m down, and so on. Therefore, the distance that the ball travels in between each change in direction can be represented by the sequence

        $$
        16, ~8,~ 8,~ 4,~ 4,~ 2,~ 2,~ 1,~1,~ 0.5,~ 0.5, \ldots
        $$

        When the top of the ball's bounce is $1$ m from the floor, it has travelled a total distance of

        $$
        16 + 2(8) + 2(4) + 2(2) + 1 = 45
        $$

        Therefore, the ball has travelled a total of $45$ m.

    8.  <!-- -->

        a.  All arithmetic sequences that contain $5$ terms are of the form

            $$
            n,~ n+d, ~n+2d, ~n+3d, ~n+4d
            $$

            where $n$ represents the first number in the sequence and $d$ represents the constant difference between consecutive terms. If the sum of the terms in this sequence is $35$, then we must have

            $$
            n+(n+d)+(n+2d)+(n+3d)+(n+4d)=35
            $$

            We can simplify this equation to be

            $$
            5n + 10d = 35
            $$

            To make sure that all of the terms in the sequence are integers, we must choose $n$ and $d$ to be integers. The integer $n$ must be positive (since it represents a term in the sequence), but it is possible for $d$ to be negative. Through trial and error, we determine that the possible solutions that meet the conditions given are:

            | $n$ | $d$ | Generated Sequence |
            | --- | --- | --- |
            | $1$ | $3$ | $1, ~4,~ 7, ~10, ~13$ |
            | $3$ | $2$ | $3,~ 5,~ 7,~ 9,~ 11$ |
            | $5$ | $1$ | $5,~ 6,~ 7,~ 8,~ 9$ |
            | $7$ | $0$ | $7,~7,~7,~7,~7$ |
            | $9$ | $-1$ | $9,~8,~7,~6,~5$ |
            | $11$ | $-2$ | $11,~9,~7,~5,~3$ |
            | $13$ | $-3$ | $13,~10,~7,~4,~1$ |

        b.  If the terms in the sequence can be negative integers, then we would not have to limit ourselves to $n$ between $n=1$ and $n=13$ as we did in part a). In fact, if $n$ is any odd integer (positive or negative) then choosing $d=\dfrac{7-n}{2}$ will produce a sequence with the desired properties. For example, we can choose first term $n = -5$ and the constant $d$ to be

            $$
            d = \frac{7-n}{2} = \frac{7-(-5)}{2} = \frac{12}{2} = 6
            $$

            Then, we get the sequence $-5, ~1,~7,~13,~19$.\
            As a result, there are actually infinitely many sequences that meet the conditions if the values in the sequence can include negative integers.
