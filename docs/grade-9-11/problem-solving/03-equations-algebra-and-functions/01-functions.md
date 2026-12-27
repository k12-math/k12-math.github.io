---
title: "Functions"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1048"
course: "Problem Solving and Mathematical Discovery"
---

# Functions

We now begin the second half of the course. In the next sequence of lessons, we will focus on problem solving in specific topic areas. In this first set, we will discuss, and work through problems involving equations, algebra, and functions.

"But," you might say, "haven't we already looked at using algebra?"

"Well, yes," I would say in return. In the earlier lesson, we looked at using algebra as a technique that could help solve problems. But what happens once the algebra is added? How do we solve then? Or what do we do when we meet a complicated problem that is algebraic in nature? Let's dive in, and find out.

Functions are some of the most basic mathematical objects. Let's start by working through two problems on functions.

!!! info ""

    **Problem 69**

    If $p$ and $q$ are real numbers with $f(x)= px+q$ and $f(f(f(x)))=8x+21$ for all real numbers $x$, what are $p$ and $q$?

## Narrated solution

When looking at composition of functions, we always have to work from the inside, out.

Let's work towards deriving an expression for $f(f(f(x)))$ in terms of $p$, $q$, and $x$.

We use the fact that $f(x)=px+q$ three times:

$$
\begin{align*} f(f(f(x)))&= f(f(px+q)) && \text{since } f(x)=px+q\\ &= f(p(px+q)+q) && \text{since } f(a)=pa+q \text{ where } a=px+q\\ &= f(p^2x + (pq+q)) && \text{simplifying}\\ &= p(p^2x+(pq+q))+q && \text{using the definition of } f\\ &= p^3x + (p^2q+pq+q) &&\text{simplifying}\\ &= p^3x + q(p^2+p+1) && \text{factoring} \end{align*}
$$

This last factoring is not, strictly speaking, necessary, but will, in fact, help us.

Since $f(f(f(x))) = 8x+21$ for all real numbers $x$, then the corresponding coefficients must be equal.

Here, we see our first important fact that is intuitive, but does require a bit of thought.

!!! info ""

    **Important Fact:** If $g(x)$ and $h(x)$ are polynomial functions whose values are equal for every value of $x$, then these polynomials are identically equal. That is, their degrees are the same and their coefficients are all equal.

Let's use this and then we'll return to it briefly.

So we have

$$
\begin{align*} p^3&=8 \\ p &= 2 \end{align*}
$$

and

$$
\begin{align*} q(p^2+p+1)& =21\\ 7q&=21 \\ q&=3 \end{align*}
$$

Therefore, $p=2$ and $q=3$. $\square$

We should return to justify our important fact.

Consider $g(x)-h(x)$. This is a polynomial, since $g$ and $h$ are polynomials. It equals $0$ for every real number $x$, since $g(x)=h(x)$. Since no polynomial other than the $0$ polynomial has infinitely many roots (or put another way, every polynomial other than the $0$ polynomial has only finite many roots), then $g(x) - h(x)$ must be the $0$ polynomial, which means that $g$ and $h$ are the same polynomial: they have equal degrees and equal coefficients.

How about that? A relatively innocuous problem has led to a pretty deep algebraic fact

!!! info ""

    **Problem 70**

    For each value of $x$, $f(x)$ is defined to be the minimum value of the three numbers $2x+2$, $\frac{1}{2}x+1$, and $-\frac{3}{4}x+7$. What is the maximum value of $f(x)$?

## Narrated solution

With only straight lines in play, graphing seems like a good idea.

Before we do this, let's figure out where the points of intersection of the various pairs of lines might be. Why would we figure out these intersection points ahead of time? Personally, I find that graphing without graph paper can be kind of inexact, and so having these points of intersection ahead of time will help me. You might prefer to graph first and then find the points of intersection.

To find the point of intersection of $y=2x+2$ and $y=\frac{1}{2}x+1$, we equate the two expressions to get

$$
\begin{align*} 2x+2&=\tfrac{1}{2}x+1 \\ \tfrac{3}{2}x&=-1 \\ x &= -\tfrac{2}{3} \end{align*}
$$

Since $y=2x+2$, when $x$ is $-\frac{2}{3}$, then $y = 2\left(-\frac{2}{3}\right)+2 = \frac{2}{3}$.

Therefore, these two lines intersect at the point $\left(-\frac{2}{3},\frac{2}{3}\right)$.

In a similar way, the lines with equations $y=2x+2$ and $y = -\frac{3}{4}x+7$ intersect at the point $\left(\frac{20}{11},\frac{62}{11}\right)$.

Also, the lines with equations $y=\frac{1}{2}x+1$ and $y = -\frac{3}{4}x+7$ intersect at the point$\left(\frac{24}{5},\frac{17}{5}\right)$.

Now we can draw the lines with equations $y=2x+2$, $y=\frac{1}{2}x+1$, and $y = -\frac{3}{4}x+7$

![](../../../assets/cemc/problem-solving/95cb2650-problem70-6.svg)

Now recall that $f(x)$ is defined to be the minimum value of the three numbers $2x+2$, $\frac{1}{2}x+1$, and $-\frac{3}{4}x+7$. This means that the graph of $y=f(x)$ consists of the lines (or line segments) that are the "lowest" in each of the various regions.

![From left to right, the lowest lines are y equals 2x plus two before x equals two-thirds, then y equals one-half x plus 1 until x equals twenty-four-fifths, then y equals negative three-fourths x plus 7 beyond.](../../../assets/cemc/problem-solving/6c62715a-problem70-9.svg)

When $x \leq -\frac{2}{3}$, $f(x) = 2x+2$.

When $-\frac{2}{3} \leq x \leq \frac{24}{5}$, $f(x) = \frac{1}{2}x+1$.

When $x \geq \frac{24}{5}$, $f(x) = -\frac{3}{4}x+7$.

We've read all of these regions off of the graph.

And now, to find the maximum value of $f(x)$, we read it off of the graph.

The highest point on the graph of $y=f(x)$ is the rightmost point of intersection, which has $y=\frac{17}{5}$. Therefore, the maximum value is $\frac{17}{5}$. $\square$

What about the middle portion of the graph that does have a higher point $\left(\frac{20}{11},\frac{62}{11}\right)$, where $y=2x+2$ and $y = -\frac{3}{4}x+7$ intersect? This point lies on two of the lines, but it doesn't lie on $f(x)$, because $f(x)$ is always the lowest of all of the segments.

This ends our brief discussion of functions.
