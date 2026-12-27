---
title: "Basic inequalities"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1053"
course: "Problem Solving and Mathematical Discovery"
---

# Basic inequalities

In mathematics, as in real life, we often want to compare things and in particular, to compare the size of things. Problems in which we want to prove that a particular inequality is true pop up every so often, more commonly in higher level contests. In this lesson, we will learn some techniques that can help when trying to solve this kind of problem.

We will start by remembering three basic inequalities.

!!! info ""

    If $0\lt a\lt b$, then $0 \lt \dfrac{1}{b} \lt \dfrac{1}{a}$.

In other words, taking reciprocals of positive numbers reverses their order.

!!! info ""

    If $x$ is a real number, then $x^2 \geq 0$ with $x^2 = 0$ exactly when $x=0$.

Squaring makes everything non-negative. You may soon be surprised or possibly dismayed at how deep this particular inequality can take us.

!!! info ""

    Triangle Inequality

    If $\triangle ABC$ has side lengths $BC=a$, $AC=b$, and $AB=c$, then $a+b\gt c$ and $a+c\gt b$ and $b+c\gt a$.

    ![](../../../assets/cemc/problem-solving/dc877fa0-triangle.svg)

This comes from the fact that the shortest path between two points is a straight line.

Consider, for example, the vertices $A$ and $B$. The shortest path between these two points in Euclidean space is the line segment $AB$, which has length $c$. Any other path between these two points is longer. In particular, the path from $B$ to $C$ to $A$, which has length $a+b$, is longer. Therefore, $a+b \gt c$.

In a similar way, we can show that $a+c \gt b$ and $b+c \gt a$.

We won't talk any more about the Triangle Inequality here. But I wanted to make sure that you remember this one.

!!! info ""

    **Problem 87**

    If $n$ is a positive integer with $n \geq 2$, prove that $\dfrac{1}{n+1}+\dfrac{1}{n+2} + \cdots + \dfrac{1}{2n} \gt \dfrac{1}{2}$.

The sum on the left side of this inequality looks as if there might be a formula that would allow us to add this up easily and then compare it to $\frac{1}{2}$. Fortunately, I'm not aware of any such formula. Since there are no squares apparently involved in this inequality, it seems as though the "comparing real numbers basic inequality" might be our best bet.

## Narrated solution

How many terms are there in the sum on the left side?

On the left side, there are $(2n)-(n+1)+1 = n$ terms. We've seen this counting idea before.

Each of the integers $n+1$, $n+2$, $\ldots$, $2n-1$ is less than $2n$.

This means that each of the fractions with these integers in the denominator, $\dfrac{1}{n+1}$, $\dfrac{1}{n+2}$, $\ldots$, $\dfrac{1}{2n-1}$, is greater than $\dfrac{1}{2n}$. This is from the basic inequality discussed earlier. There are $n-1$ such fractions.

Therefore,

$$
\dfrac{1}{n+1}+\dfrac{1}{n+2} + \cdots + \dfrac{1}{2n-2}+\dfrac{1}{2n-1} \gt \dfrac{1}{2n}+\dfrac{1}{2n} + \cdots + \dfrac{1}{2n}+\dfrac{1}{2n}
$$

where there are $n-1$ fractions on the right side. (Each term on the left is greater than the corresponding term in the right.)

We can now add $\dfrac{1}{2n}$ to both sides to get the original left-hand side

$$
\begin{align*} \dfrac{1}{n+1}+\dfrac{1}{n+2} + \cdots + \dfrac{1}{2n-2}+\dfrac{1}{2n-1} + \dfrac{1}{2n} & \gt (n-1)\cdot \dfrac{1}{2n} + \dfrac{1}{2n} \\ & = n \cdot \dfrac{1}{2n} \\ & = \dfrac{1}{2} \end{align*}
$$

as required. $\square$

This shows that the left side is indeed greater than $\frac{1}{2}$.

Let's stop and highlight a few things.

In this last chain of four expressions, the signs are $\gt$, $=$, $=$. This means that the first expression is greater than the fourth expression, because reading from left to right and then down, things get smaller, then stay the same, so the net result is smaller.

In such a chain of expressions, it is okay to mix $\gt$ and $=$, or $\lt$ and $=$, but it is not okay to mix $\gt$ and $\lt$. (Can you explain why?)

Next, if we have $a \gt b$, then we have $a+x\gt b+x$. In other words, adding the same thing to both sides does not change the inequality. We did this by adding $\frac{1}{2n}$ to both sides.

If we have $a \gt b$ and $c \gt d$, then $a+c \gt b + d$. In other words, we can add inequalities as long as the signs are all pointing in the same direction.

!!! info ""

    **Problem 88**

    Prove that the harmonic series $\dfrac{1}{1}+\dfrac{1}{2}+\dfrac{1}{3}+\dfrac{1}{4}+\dfrac{1}{5}+\dfrac{1}{6} + \cdots = \displaystyle\sum_{k=1}^\infty \dfrac{1}{k}$ diverges.

## Understanding the problem

First, what does it mean for an infinite sum of positive terms to diverge?

Informally, it means that the sum itself is infinite.

Put another way, it means that the sum is larger than every finite real number. Can you use the previous problem to help in this problem? Take a minute to think about this.

## Rough work

Let $m \geq 2$ be a positive integer.

Consider $\dfrac{1}{2^{m-1}+1} + \dfrac{1}{2^{m-1}+2} + \cdots + \dfrac{1}{2^{m}-1} + \dfrac{1}{2^{m}}$. What does Problem 87 tell us about this sum? Pause here and think about this.

Using Problem 87, with $n = 2^{m-1}$, then this sum lines up with the sum in Problem 87.

Therefore, $\dfrac{1}{2^{m-1}+1} + \dfrac{1}{2^{m-1}+2} + \cdots + \dfrac{1}{2^{m}-1} + \dfrac{1}{2^{m}} \gt \dfrac{1}{2}$.

How does this help? Let's use this repeatedly.

First,

$$
1+\frac{1}{2} + \frac{1}{3} + \frac{1}{4} \gt 1 + \frac{1}{2}+ \frac{1}{2}
$$

On the right side, we have the common first two terms from the left side, plus another $\frac{1}{2}$. This $\frac{1}{2}$ comes from from using the inequality above with $m=2$, which says that $\frac{1}{3}+\frac{1}{4} \gt \frac{1}{2}$. Of course, we can figure that out by hand, but let's go with the flow here.

When we use $m=3$, we get

$$
\dfrac{1}{5}+\dfrac{1}{6}+\dfrac{1}{7}+\dfrac{1}{8} \gt \dfrac{1}{2}
$$

When $m=4$, we get

$$
\dfrac{1}{9}+\dfrac{1}{10}+\dfrac{1}{11}+\dfrac{1}{12}+\dfrac{1}{13}+\dfrac{1}{14}+\dfrac{1}{15}+\dfrac{1}{16} \gt \dfrac{1}{2}
$$

Applying this for each group of terms up to each power of $2$, we see tha

$$
\begin{align*} \sum_{k=1}^{\infty}\frac{1}{k} & = \frac{1}{1} + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \cdots \\ &\gt 1 + \frac{1}{2} + \frac{1}{2} + \frac{1}{2} + \cdots \end{align*}
$$

That is, the harmonic series is greater than $1$ plus an infinite number of $\frac{1}{2}$s.

So, it must diverge. $\square$

!!! info ""

    **Problem 89**

    If $a$, $b$, and $c$ are real numbers, prove that $a^2 + b^2 + c^2 \geq ab+bc+ac$.

This problem seems more likely to use a square property. But how?

## Rough work

Let's start with what we want to prove, and work until we find a true fact.

$$
a^2 + b^2 + c^2 \geq ab+bc+ac
$$

**Please note** \*insert warning bells here\*: this isn't how we will write up a solution. This is rough work here.

How can we get squares in here? Let's start with the given inequality and double both sides. This is kind of an unorthodox, complete the square, moment. Once this doubling is done, can you see any squares here? Stop and look at it.

$$
2a^2 + 2b^2 + 2c^2 \geq 2ab+2bc+2ac
$$

We rearrange to get

$$
2a^2 + 2b^2 + 2c^2 -2ab - 2ac - 2bc \geq 0
$$

It doesn't seem like we made a lot of progress so far. But then, if we split apart the $2a^2$, the $2b^2$, and the $2c^2$, into $a^2+a^2$, $b^2+b^2$, and $c^2+c^2$, and rearrange suggestively, we now have squares of binomials.

$$
a^2 -2ab + b^2 + b^2 - 2bc + c^2 + c^2 - 2ac + a^2 \geq 0
$$

After factoring we get

$$
(a-b)^2+(b-c)^2 + (c-a)^2 \geq 0
$$

This is true since the sum of squares is always non-negative.

Now that we've figured out what's going on, let's write up a solution.

## Narrated solution

Since the square of any real number is non-negative, then

$$
(a-b)^2+(b-c)^2 + (c-a)^2 \geq 0
$$

Expanding, collecting like terms, pulling some things to the right side, and dividing by $2$ gives us the desired inequality

$$
\begin{align*} a^2 -2ab + b^2 + b^2 - 2bc + c^2 + c^2 - 2ac + a^2 & \geq 0 \\ 2a^2 + 2b^2 + 2c^2 & \geq 2ab + 2bc+2ac \\ a^2+b^2+c^2 & \geq ab + bc + ac \end{align*}
$$

as required. $\square$

**Question:** When does equality hold?

**Answer:** For equality to hold in the last inequality, it must hold in each of the inequalities in this sequence of inequalities.

This means that $(a-b)^2+(b-c)^2 + (c-a)^2=0$.

For the sum of three non-negative things to equal $0$, each must be $0$. So $(a-b)^2=(b-c)^2=(c-a)^2=0$, which means that $a=b=c$.

!!! info ""

    **Problem 90**

    If $x$, $y$, and $z$ are real numbers, prove that $x^2y^2+y^2z^2 + z^2x^2 \geq xyz(x+y+z)$.

Use approach from Problem 89 to try to prove this inequality.

## Rough work

Here's one working backwards approach that works. Again, we'll start with the given inequality and work until we get something that is true. To write this up formally, we would have to reverse all of these steps.

So let's start with the given inequality

$$
x^2y^2+y^2z^2 + z^2x^2 \geq xyz(x+y+z)
$$

And then double it, and rearrange, pulling all terms to the left side.

$$
2x^2y^2+2y^2z^2 + 2z^2x^2 - 2xyz(x+y+z) \geq 0
$$

We expand by distributing $2xyz$ into the product.

$$
2x^2y^2+2y^2z^2 + 2z^2x^2 - 2x^2yz - 2xy^2z - 2xyz^2 \geq 0
$$

Then we pull some terms apart and group suggestively.

$$
x^2y^2 - 2x^2yz + x^2z^2 + y^2x^2 - 2xy^2z + y^2z^2 + z^2y^2 - 2xyz^2 + z^2 x^2 \geq 0
$$

Now we're going to pull out some common factors out of each set of three terms. This is the second trick that we've used here.

$$
x^2(y^2 - 2yz + z^2) + y^2(x^2 - 2xz + z^2) + z^2(y^2 - 2xy+x^2) \geq 0
$$

Once we've done that, we can factor. And we get

$$
x^2(y-z)^2 + y^2(x-z)^2 + z^2(y-x)^2 \geq 0
$$

This is a sum of squares. So it must be non-negative.

Take a minute or two to go back through this algebra.

The approach to this problem is exactly the same to that in Problem 89. But finding the right steps to do in each case is not easy.

As I mentioned earlier, to write up a formal solution, now we would start with the last line, which seems a bit like a rabbit out of a hat, and work backwards towards the first line.

**Question:** When does equality hold here?

See if you can work through this on your own.

!!! info ""

    **Problem 91**

    If $x$ and $y$ are real numbers, prove that $x^4+4y^4+1 \geq 4xy$.

What would you do here? Take a minute to think about it.

Here's a hint: Can you rewrite this somehow as a sum of two squares by completing the square (Hmm, somehow). Pause here and try.

## Rough work

Let's try this.

We start with the original equation

$$
x^4+4y^4+1 \geq 4xy
$$

First, we'll rearrange and pull all of the terms to the left side.

$$
x^4 + 4y^4 - 4xy + 1 \geq 0
$$

Now, can you add and subtract the same thing from the left side to complete the square twice at the same time? Try this now.

Let's subtract and add $4x^2y^2$ from the left side. Does that help?

$$
x^4 - 4x^2y^2 + 4y^4 + 4x^2y^2 - 4xy + 1 \geq 0
$$

Well, maybe if we rewrite things suggestively as

$$
x^4 - 2x^2(2y^2) + (2y^2)^2 + (2xy)^2 - 2(2xy) + 1 \geq 0
$$

Now, we can factor as

$$
(x^2 - 2y^2)^2 + (2xy-1)^2 \geq 0
$$

This is a sum of squares, so it must be non-negative.

So our rough work approach works, and now we can write out a solution. Take a minute to read the written solution below.

??? success "Solution"

    If $x$ and $y$ are real numbers, then

    $$
    \begin{align*} (x^2 - 2y^2)^2 + (2xy-1)^2 & \geq 0 \\ x^4 - 4x^2y^2 + 4y^4 + 4x^2y^2 - 4xy + 1 & \geq 0 \\ x^4 + 4y^4 - 4xy + 1 & \geq 0 \\ x^4+4y^4+1 & \geq 4xy \end{align*}
    $$

    as required. $\square$
