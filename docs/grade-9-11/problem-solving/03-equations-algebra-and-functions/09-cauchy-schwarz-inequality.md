---
title: "Cauchy-Schwarz inequality"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1056"
course: "Problem Solving and Mathematical Discovery"
---

# Cauchy-Schwarz inequality

## Cauchy-Schwarz Inequality ($2$-dimensional)

This is the last specific inequality that we will investigate.

!!! info ""

    Cauchy-Schwarz Inequality ($2$-dimensional)

    If $a_1,b_1,a_2,b_2$ are real numbers, then

    $$
    (a_1b_1+a_2b_2)^2 \leq (a_1^2+a_2^2)(b_1^2+b_2^2)
    $$

    Equality holds if and only if $a_1=a_2=0$ or $b_1=b_2=0$ or $(a_1,a_2)=\lambda(b_1,b_2)$ for some real number $\lambda$.

This inequality is also known as the Cauchy-Bunyakovsky-Schwartz Inequality, but is more commonly known as Cauchy-Schwartz.

This inequality admittedly seems pretty random, how would we come up with this?

### Motivation

The Cauchy-Schwarz Inequality is equivalent to $|a_1b_1+a_2b_2| \leq \sqrt{a_1^2+a_2^2}\sqrt{b_1^2+b_2^2}$. Why does this help?

If we define $\vec{a} = (a_1,a_2)$ and $\vec{b} = (b_1,b_2)$, then we can rewrite this as the absolute value of the dot product of the vectors $a$ and $b$ is less than or equal to the product of the lengths of the vectors $a$ and $b$, or, symbolically,$\Big|\,\vec{a} \cdot \vec{b}\,\Big| \leq \Big|\Big|\vec{a}\Big|\Big|\;\Big|\Big|\vec{b}\Big|\Big|$.

In $2$ dimensions, $\vec{a} \cdot \vec{b} = \Big|\Big|\vec{a}\Big|\Big|\;\Big|\Big|\vec{b}\Big|\Big|\, \cos \theta$, where $\theta$ is the angle between the two vectors.

So Cauchy-Schwarz is really equivalent to the statement $|\cos \theta| \leq 1$, which is definitely true.

That's motivation and a proof of one kind. Let's prove this directly.

### Proof

One way to prove an inequality is to prove that the appropriate difference is greater than or equal to $0$.

So let's consider the following, which we expand, simplify, rewrite suggestively, and then factor as a perfect square.

$$
\begin{align*} (a_1^2+a_2^2)(b_1^2+b_2^2) - (a_1b_1+a_2b_2)^2 & = a_1^2 b_1^2 + a_1^2 b_2^2 + a_2^2 b_1^2 + a_2^2 b_2^2 - (a_1^2 b_1^2 + 2a_1a_2b_1b_2 + b_1^2 b_2^2) \\ & = a_1^2 b_2^2 - 2a_1a_2b_1b_2 + a_2^2 b_1^2 \\ & = (a_1b_2)^2 - 2(a_1b_2)(a_2b_1) + (a_2b_1)^2 \\ & = (a_1b_2 - a_2b_1)^2 \\ & \geq 0 \end{align*}
$$

This is greater than or equal to $0$ since it's a square, so the Cauchy-Schwartz inequality must be true. $\square$

## Cauchy-Schwarz Inequality ($n$-dimensional)

The Cauchy-Schwarz Inequality also generalizes to $n$ dimensions.

!!! info ""

    Cauchy-Schwarz Inequality ($n$-dimensional)

    If $a_1,a_2,\ldots,a_n,b_1,b_2,\ldots,b_n$ are real numbers, then

    $$
    (a_1b_1+a_2b_2+\cdots +a_nb_n)^2 \leq (a_1^2+a_2^2+\cdots+a_n^2)(b_1^2+b_2^2+\cdots+b_n^2)
    $$

    Equality holds if and only if $a_1=a_2=\cdots=a_n=0$ or $b_1=b_2=\cdots=b_n=0$ or $(a_1,a_2,\ldots,a_n)=\lambda(b_1,b_2,\ldots,b_n)$ for some real number $\lambda$.

In more abstract settings, the Cauchy-Schwarz Inequality is useful in helping to prove the Triangle Inequality.

We will end our discussion of inequalities with two examples that use the Cauchy-Schwarz Inequality.

!!! info ""

    **Problem 101**

    Let $x$, $y$, and $z$ be real numbers. Determine the maximum value of $3x+y+2z$ given that $x^2+y^2+z^2=1$.

The word maximum does suggest an inequality.

The $x^2+y^2+z^2$ part suggests the quadratic mean somehow. However, we are talking about Cauchy-Schwartz, so let's try that. But to do Cauchy-Schwartz, we need a second set of three numbers. What could they be?

### Narrated solution

Let $(a_1,a_2,a_3)=(x,y,z)$ and let $(b_1,b_2,b_3)=(3,1,2)$. This seems unusual. (Hey, but it works.)

By the Cauchy-Schwartz Inequality,

$$
(3x+1y+2z)^2 \leq (x^2+y^2+z^2)(3^2+1^2+2^2)
$$

All of the right pieces are now in this one inequality.

Since $x^2+y^2+z^2=1$, then

$$
(3x+y+2z)^2 \leq 1\cdot 14 = 14
$$

and so $3x+y+2z \leq \sqrt{14}$.

I will make a very important mathematical note here, which is that $3^2+1^2+2^2=14$. When I did this problem originally, I thought it was equal to $13$. Luckily, I've got people who are a lot smarter than I am checking my work, and they found the error, and we've cleaned it up here.

Can equality happen?

It is important to check this. Remember, we've got the word maximum here.

Yes, when $(x,y,z) = \lambda (3,1,2)$; that is, when $x=3\lambda$, $y = \lambda$, and $z=2\lambda$ for some real number $\lambda$.

Since $x^2+y^2+z^2=1$, then $9\lambda^2+\lambda^2+4\lambda^2=1$ and so $\lambda = \pm\dfrac{1}{\sqrt{14}}$.

For $3x+y+2z=\sqrt{14}$, we take $\lambda = \dfrac{1}{\sqrt{14}}$(we take the plus sign) and so $(x,y,z) = \left(\dfrac{3}{\sqrt{14}},\dfrac{1}{\sqrt{14}},\dfrac{2}{\sqrt{14}}\right)$. $\square$

We found the maximum of value and shown that it can be achieved.

### Solution 2 setup

Here's a second approach that shows this can be solved using QM-AM.

How to start this is hard to find, though it's inspired by Problem 97 and, admittedly, by the answer we obtained above.

The main question is, can we split $3x+y+2z$ into pieces so that the sum of their squares add to $x^2+y^2+z^2$?

Take a moment to study the expressions here and see how this works.

$$
\dfrac{\left(\frac{1}{3}x+\frac{1}{3}x+\frac{1}{3}x+\frac{1}{3}x+\frac{1}{3}x+\frac{1}{3}x+\frac{1}{3}x+\frac{1}{3}x+\frac{1}{3}x\right) + y + \left(\frac{1}{2}z+\frac{1}{2}z+\frac{1}{2}z+\frac{1}{2}z\right)}{14} \\ \leq \sqrt{\dfrac{9\cdot \frac{1}{9}x^2 + y^2 + 4\cdot \frac{1}{4}z^2}{14}}
$$

!!! info ""

    **Problem 102**

    Suppose that $x_1,x_2,\ldots,x_n$ are positive real numbers. Prove that

    $$
    (x_1+x_2+x_3+\cdots+x_n)\left(\dfrac{1}{x_1}+\dfrac{1}{x_2}+\cdots+\dfrac{1}{x_n}\right) \geq n^2
    $$

I'm not sure about you, but my initial temptation is to expand the left side. This would give us $n^2$ terms (that's a good sign), $n$ of which are equal to $1$ (number times its reciprocal), but it would give us $n^2-n$ messy terms.

Take a moment here and see if you can determine how to apply Cauchy-Schwarz to get something useful.

Applying Cauchy-Schwarz here seems strange because one, there aren't two sets of unknowns (although there weren't in the previous problem either); and two, there aren't squares of anything other than the $n^2$.

### Narrated solution

Let $(a_1,a_2,\ldots,a_n) = (\sqrt{x_1},\sqrt{x_2},\ldots,\sqrt{x_n})$ and $(b_1,b_2,\ldots,b_n) = \left(\dfrac{1}{\sqrt{x_1}},\dfrac{1}{\sqrt{x_2}},\ldots,\dfrac{1}{\sqrt{x_n}}\right)$.

Can you see how to proceed from here? Take a minute to try.

By the Cauchy-Schwarz Inequality,

$$
\begin{gather*} \left(\sqrt{x_1} \cdot \dfrac{1}{\sqrt{x_1}} + \sqrt{x_2} \cdot \dfrac{1}{\sqrt{x_2}} + \cdots + \sqrt{x_n} \cdot \dfrac{1}{\sqrt{x_n}}\right)^2 \\ \leq \left((\sqrt{x_1})^2 + (\sqrt{x_2})^2 + \cdots + (\sqrt{x_n})^2\right)\left(\left(\dfrac{1}{\sqrt{x_1}}\right)^2 + \left(\dfrac{1}{\sqrt{x_2}}\right)^2 + \cdots + \left(\dfrac{1}{\sqrt{x_n}}\right)^2\right) \end{gather*}
$$

Magically, we can rewrite this as

$$
n^2 \leq (x_1+x_2+x_3+\cdots+x_n)\left(\dfrac{1}{x_1}+\dfrac{1}{x_2}+\cdots+\dfrac{1}{x_n}\right)
$$

as required. $\square$

This problem demonstrates that in some inequality problems, it's more a question of figuring out which inequality to apply and how, rather than having to do a ton of work after applying the inequality.

This ends our lessons on inequalities.
