---
title: "Find a pattern 1"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1037"
course: "Problem Solving and Mathematical Discovery"
---

# Find a pattern 1

## Written solution — Problem 30

!!! info ""

    **Problem 30**

    In the Fibonacci sequence, $1,1,2,3,5,\ldots$, each term after the second is the sum of the previous two terms. How many of the first $100$ terms of the Fibonacci sequence are odd?

??? success "Solution"

    The parity of an integer is whether it is even or odd.

    Since the Fibonacci sequence begins $1, 1, 2, 3, 5, 8, 13, 21, \ldots$, then the parities of the first eight terms are Odd, Odd, Even, Odd, Odd, Even, Odd, Odd.

    In the sequence, if $x$ and $y$ are consecutive terms, then the next term is $x+y$.

    In general, suppose that $x$ and $y$ are integers.

    If $x$ is even and $y$ is even, then $x+y$ is even. If $x$ is even and $y$ is odd, then $x+y$ is odd.

    If $x$ is odd and $y$ is even, then $x+y$ is odd. If $x$ is odd and $y$ is odd, then $x+y$ is even.

    Therefore, the parities of two consecutive terms $x$ and $y$ in the Fibonacci sequence determine the parity of the following term $x+y$.

    Also, once there are two consecutive terms whose parities match the parities of two earlier consecutive terms in the sequence, then the parities will repeat in a cycle.

    In particular, the parities of the fourth and fifth terms (Odd, Odd) are the same as the parities of the first and second terms (Odd, Odd).

    Therefore, the parities in the sequence repeat the cycle Odd, Odd, Even.

    This cycle has length $3$.

    Therefore, the $99$th term in the Fibonacci sequence ends one of these cycles, since $99$ is a multiple of $3$.

    In particular, the $99$th term ends the $33$rd cycle.

    Each cycle contains two odd terms.

    Therefore, the first $99$ terms in the sequence include $2\times 33 = 66$ odd terms.

    Finally, the $100$th term in the sequence begins a new cycle, so is odd.

    Therefore, the first $100$ terms include $66+1=67$ odd terms. $\square$

## Find a pattern

The next technique that we'll look at is finding a pattern.

Early in our mathematical education, algebra is often presented as a way to capture a pattern. Finding patterns is an important mathematical task, but not one without dangers. Finding patterns is also an important problem solving technique.

Finding a pattern can help us to

<!-- -->

-   solve a problem directly (sometimes the pattern is the problem),
-   find the next step in our solution (sometimes finding a pattern helps us to figure out what the next piece in the puzzle is), or
-   make a guess as to what is happening (which we subsequently might have to justify).

We saw the power of finding patterns in Problem 3, where we found the Fibonacci pattern and proved it, and in Problem 4, where we found the Fibonacci pattern and then actually proved that it wasn't a Fibonacci pattern and figured out what was going on at the same time.

The following problem is similar to many that we have all seen.

!!! info ""

    **Problem 26**

    What are the next three terms in the sequence $1,2,3,4,\ldots$?

### Narrated solution

Obviously, the next three terms are $5$, $6$, and $5047$. $\square$

Why isn't the answer $5,6,7$?

Because in this sequence, clearly the $n$th term is $n(n-1)(n-2)(n-3)(n-4)(n-5)(n-6)+n$.

That's pretty obvious isn't it, when you look at it initially? You'll notice that this is a bit of a trick here because for the first six terms a big expression equals zero and so the term is just equal to $n$.

Could the answer have been $5,6,7$? That seems more likely.

Maybe it would be $1,2,3$ again. The pattern could repeat indefinitely: $1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, \ldots$

Without further information, the sequence is undetermined and we cannot definitively say what the next terms are. Finding a pattern can only get us so far without more information or justification.

!!! info ""

    **Problem 27**

    Is $n^2-n+41$ a prime number for every positive integer?

### Thinking about the problem

Well, this sure looks good after the first few terms:

| $n$ | $n^2-n+41$ |
| --- | --- |
| $1$ | $41$ |
| $2$ | $43$ |
| $3$ | $47$ |
| $4$ | $53$ |
| $5$ | $61$ |
| $6$ | $71$ |
| $\vdots$ | $\vdots$ |

Will this always be prime? No, sorry.

Can you see a positive integer $n$ for which we can be certain that the value of the expression is not prime without having to do much additional work?

If $n=41$,

$$
\begin{align*} & n^2 - n + 41 \\ &\quad = 41^2 - 41 + 41 \\ &\quad = 41^2 \end{align*}
$$

which is not prime.

It turns out that $n=41$ is the smallest positive integer for which the expression is not prime. Surprisingly, it is prime for $n=1$ to $n=40$ inclusive. So just because the first $40$ terms are prime, it is not necessarily the case that all of the next terms will be prime too.

!!! info ""

    **Problem 28**

    What is the units digit of $3^{2018}$?

### Thinking about the problem

In problems with a seemingly impossible calculation or one that involves the current year or a recent year, finding a pattern is often a great approach.

Let's make a table to see what happens.

| $n$ | $3^n$ | Units digit of $3^n$ |
| --- | --- | --- |
| $1$ | $3$ | $3$ |
| $2$ | $9$ | $9$ |
| $3$ | $27$ | $7$ |
| $4$ | $81$ | $1$ |
| $5$ | $243$ | $3$ |
| $6$ | $729$ | $9$ |
| $7$ | $2187$ | $7$ |
| $8$ | $6561$ | $1$ |
| $9$ | $19\,683$ | $3$ |
| $\vdots$ | $\vdots$ | $\vdots$ |

Do you see a pattern? Well, it appears as if the units digit cycles using the pattern $3,9,7,1,3,9,7,1$ and so on.

Now, assuming that this is the case, what should the units digit of $3^{2018}$ be?

Since $2016$ is a multiple of $4$, then $3^{2016}$ should end in a $1$ (it's at the end of one of these cycles of length four), which means that $3^{2018}$ is two more terms along and so ends in a $9$.

Well, that's great. But why does this pattern continue? Trust me, it does.

How can we be sure? If you were writing up a solution to this problem you would have to include a solid explanation of why this pattern continues.

!!! info ""

    **Problem 29**

    What are the tens and units digits of $33^{2017}$?

Large number of calculations to do directly? Check.\
Recent year involved? Check.

Another good place to look for a pattern.

### Find a pattern

Even calculating just a few powers of $33$ is hard because the numbers get really big really quickly.

Here's a fact that will help.

!!! info ""

    Fact

    To determine the last two digits of a product $m \cdot n$, we can take the last two digits of $m$ and of $n$, multiply these, and take the last two digits of the product.

Why does this work? Think about this.

If you've learned congruences or modular arithmetic, this might help you justify this. You could also use some more simple algebra.

While using this fact, we can calculate the final two digits of successive powers of $33$ and we obtain the following results.

$$
\begin{align*} &33, 89, 37, 21, 93, 69, 77, 41, 53, 49,\\[1mm] &17, 61, 13, 29, 57, 81, 73, 09, 97, 01,\\[1mm] &33, 89, \ldots \end{align*}
$$

We do this in each case by multiplying the previous number by $33$ and taking the last two digits.

Does there appear to be a pattern?\
Yes, a cycle of length $20$. (Well, you have to be pretty patient to get that.)

Assuming that this is true, then the tens and units digits of $33^{2017}$ should be the $17$<sup>th</sup> term in the cycle because the cycle will end after $2000$ terms ($2000$ is a multiple of $20$) and the $17$<sup>th</sup> term in the cycle is $73$.

Again, why is this necessarily true?

!!! info ""

    **Problem 30**

    In the Fibonacci sequence, $1,1,2,3,5,\ldots$, each term after the second is the sum of the previous two terms. How many of the first $100$ terms of the Fibonacci sequence are odd?

### Narrated solution

An integer's parity is either even or odd. That is, the parity of an integer is its property of being either even or odd.

Since the Fibonacci sequence begins $1,1,2,3,5,8, 13, 21, \ldots$, then the parities of the first eight terms are odd, odd, even, odd odd, even, odd, odd.

In the sequence, if $x$ and $y$ are consecutive terms, then the next term is $x+y$. With a little bit of thinking, we can figure out relationships between the parities of $x$, $y$, and $x+y$.

| $x$ | $y$ | $x+y$ |
| --- | --- | --- |
| Even | Even | Even |
| Odd | Odd | Even |
| Even | Odd | Odd |
| Odd | Even | Odd |

This tells us that the parities of two consecutive terms, $x$ and $y$, in the Fibonacci sequence determine the parity of the following term, $x+y$.

Once there are two consecutive terms whose parities match the parities of two earlier consecutive terms in the sequence, then the parities will repeat in a cycle.

This is the key to the justification, and it comes from the fact that each pair of terms determines the next one. So if we get pairs that match, paritywise, then the term that comes after each of those pairs must have the same parity.

In particular, the parities of the fourth and fifth terms (odd, odd) are the same as the parities of the first and second terms (odd, odd).

Therefore, the parities in the sequence repeat the cycle odd, odd, even. This cycle has length $3$.

Therefore, the $99$th term in the Fibonacci sequence ends one of these cycles, since $99$ is a multiple of $3$. In particular, the $99$th term ends the $33$rd cycle.

Therefore, the first $99$ terms in the sequence include $2\times 33 = 66$ odd terms, because each cycle of three contains two odd turns.

Therefore, the first $100$ terms include $66+1=67$ odd terms, because the $100$<sup>th</sup> term must be odd. $\square$

We were able to determine the parities of the terms of the Fibonacci sequence up to the $100$<sup>th</sup> term without determining the actual values of the terms themselves. Which are indeed quite large.

### Written solution

See the side navigation for a formal written solution to Problem 30.

!!! info ""

    **Problem 31**

    As part of a race, you foolishly try to take a shortcut across a railway bridge over a river full of hungry crocodiles. You make it $3/8$ of the way across the bridge when you notice a train travelling $40$ km/h approaching the bridge from behind you. If you run as fast as you can back towards the train, you will make it to the end of the bridge just as the train arrives there. If you run as fast as you can in the other direction, you will make it to the other end of the bridge just as the train arrives there. In both cases a very fast leap will get you out of the way of the train. How fast can you run?

Finally, we present another in a series of favorite problems from my CEMC colleagues. This problem doesn't involve patterns but is worthwhile thinking about nonetheless.

My colleague really loves this problem because at first it seems like there isn't enough information to solve the problem. When doing this with students, most students will find a solution by introducing different variables and then solving a system of two equations and two unknowns.

### Rough work

Here's a way you can do this. Let's start by drawing a diagram.

![](../../../assets/cemc/problem-solving/8cb5c3a8-problem31.svg)

There are some unknowns. So let's introduce some algebra.

What is unknown?

<!-- -->

-   The speed of runner. Call this $v$ km/h.
-   The length of bridge. Call this $b$ km.
-   The distance of train from bridge. Call this $d$ km.

The runner runs $\frac{3}{8}$ of the length of bridge in the same time as the train travels to the bridge. We can set up an equation

$$
\dfrac{\frac{3}{8}b}{v} = \dfrac{d}{40}
$$

The runner runs $\frac{5}{8}$ of the length of bridge in the same time as the train travels to and over the bridge. Therefore

$$
\dfrac{\frac{5}{8}b}{v} = \dfrac{d+b}{40}
$$

Take a minute to make sure that you understand where these equations come from.

What do we want? We want to solve for $v$.

Rearranging the first equation, we get

$$
\begin{align*} \dfrac{40\left(\frac{3}{8}\right)}{v} & = \dfrac{d}{b} \\[2mm] \dfrac{15}{v} & = \dfrac{d}{b} \end{align*}
$$

And the second equation gives

$$
\begin{align*} \dfrac{40\left(\frac{5}{8}\right)}{v} & = \dfrac{d+b}{b} \\[2mm] \dfrac{25}{v} & = \dfrac{d}{b}+1 \end{align*}
$$

Can you see how to combine these two equations in three unknowns to solve for $v$?

Finishing off the algebra here, we get $\dfrac{25}{v} = \dfrac{15}{v}+1$, which gives $v = 10$, so the runner runs at $10$ km/h.

Again, this is correct mathematics, and that's great. But, here's a nicer way to do this.

### Narrated solution

Suppose the runner runs $\frac{3}{8}$ of the way across the bridge, but away from the train.

The runner will then be $\frac{3}{8}+\frac{3}{8}=\frac{3}{4}$ of the way across the bridge and the train will just have arrived at the back of the bridge.

From the second piece of information that we have, the runner and the train will get to the end of the bridge at the same instant.

![](../../../assets/cemc/problem-solving/ed351ef0-problem31b.svg)

The runner has $\frac{1}{4}$ of the bridge left to cross and the train crosses the full bridge.

Thus, the ratio of their speeds must be $1:4$, so the runner runs at $10$ km/h, because the train travels at $10$ km/h. $\square$

My colleague loves showing students how if we consider the location of the runner when the train reaches the bridge, in the case when the runner runs away from the train, then this leads us to a very simple solution. This simple solution that doesn't involve any algebra, but involves thinking about the problem a little bit differently, almost always gets a gasp from the audience when they figure out how simple it can be.
