---
title: "QM-AM-GM-HM inequality"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1055"
course: "Problem Solving and Mathematical Discovery"
---

# QM-AM-GM-HM inequality

The AM-GM Inequality can be extended in many ways. We will extend it here by including two more useful means: the quadratic mean and the harmonic mean.

!!! info ""

    Quadratic Mean-Arithmetic Mean-Geometric Mean-Harmonic Mean (QM-AM-GM-HM) Inequality

    If $x,y \gt 0$, then $\sqrt{\dfrac{x^2+y^2}{2}} \geq \dfrac{x+y}{2} \geq \sqrt{xy} \geq \dfrac{2}{\dfrac{1}{x}+\dfrac{1}{y}}$.

    For each of the three inequalities, equality holds if and only if $x=y$.

Note that we have two new means here: $\sqrt{\dfrac{x^2+y^2}{2}}$ is called the quadratic mean; and $\dfrac{2}{\frac{1}{x}+\frac{1}{y}}$ is called the harmonic mean.

We've already proven the AM-GM part. This means that we need to prove the QM-AM part and the GM-HM part.

First, try to work backwards from the result to prove the QM-AM Inequality.

## Proof of QM-AM

I won't show the rough work here, but let's look at the proof. This isn't the way we would discover it but the way in which we should write it up.

Since $x,y \gt 0$,

$$
\begin{align*} (x-y)^2 & \geq 0 \\ x^2 - 2xy + y^2 & \geq 0 \\ x^2 + y^2 & \geq 2xy \\ 2x^2 + 2y^2 & \geq x^2 + 2xy + y^2 \\ \dfrac{x^2+y^2}{2} & \geq \dfrac{(x+y)^2}{4} \\ \sqrt{\dfrac{x^2+y^2}{2}} & \geq \dfrac{x+y}{2}\end{align*}
$$

We can take the square root of both sides and maintain the inequality, since both sides are positive.

Equality in the last inequality is equivalent to equality in the first inequality, which is when $x=y$. $\square$

## Proof of GM-HM

Now, let's prove GM-HM. We'll tackle this one differently.

The GM-HM Inequality, that is $\sqrt{xy} \geq \dfrac{2}{\dfrac{1}{x}+\dfrac{1}{y}}$, is true if and only if $\dfrac{1}{\sqrt{xy}} \leq \dfrac{\dfrac{1}{x}+\dfrac{1}{y}}{2}$ is true.

We rewrite the second inequalty as $\sqrt{\dfrac{1}{x} \cdot \dfrac{1}{y}} \leq \dfrac{\dfrac{1}{x}+\dfrac{1}{y}}{2}$. How does this help? Take a minute to think about it.

This is actually the AM-GM inequality comparing $\dfrac{1}{x}$ and $\dfrac{1}{y}$.

Since this is true for every pair of positive real numbers, then the original GM-HM is also true.

Moreover, equality must hold if and only if $\dfrac{1}{x}=\dfrac{1}{y}$ or equivalently $x=y$. $\square$

## General form of the QM-AM-GM-HM Inequality

Like AM-GM, the quadratic mean and the harmonic mean can be extended to an arbitrary number of variables. And the QM-AM-GM-HM inequality extends as you might expect. Take a couple of minutes and read this new inequality.

!!! info ""

    General form of the Quadratic Mean-Arithmetic Mean-Geometric Mean-Harmonic Mean (QM-AM-GM-HM) Inequality

    If $x_1,x_2,\ldots,x_n \gt 0$, then

    $$
    \sqrt{\dfrac{x_1^2+x_2^2+\cdots+x_n^2}{n}} \geq \dfrac{x_1+x_2+\cdots +x_n}{n} \geq \sqrt[n]{x_1x_2\cdots x_n} \geq \dfrac{n}{\dfrac{1}{x_1}+\dfrac{1}{x_2}+\cdots+\dfrac{1}{x_n}}
    $$

    Equality holds if and only if $x_1=x_2=\cdots=x_n$.

Note that the quadratic mean still has a square root and exponents of $2$ in it, not an $n$th root and exponents of $n$. That's something completely different.

We're not going to prove these generalized inequalities here. But you could prove the GM-HM part, just like we did for two variables.

Now, let's apply QM-AM-GM-HM.

!!! info ""

    **Problem 98**

    If $x,y,z \geq 0$, prove that $(x+y)^2 + (y+z)^2 + (z+x)^2 \leq 4(x^2+y^2+z^2)$.

Note the direction of the inequality and the components. Which portion of QM-AM-GM-HM seems like the best option here? Stop and think about this.

QM-AM seems like the best option, but using which form? Two variables? Three variables?

## Narrated solution

By QM-AM,

$$
\dfrac{x+y}{2} \leq \sqrt{\dfrac{x^2+y^2}{2}}
$$

Squaring both sides and multiplying by $4$ gives

$$
\begin{align*} \dfrac{(x+y)^2}{4} &\leq \dfrac{x^2+y^2}{2} \\ (x+y)^2 &\leq 2x^2+2y^2 \end{align*}
$$

Does this help?

Similarly, $(y+z)^2 \leq 2y^2+2z^2$ and $(z+x)^2 \leq 2z^2+2x^2$.

Adding these three inequalites and collecting like terms on the right-hand side, we obtain

$$
\begin{align*}(x+y)^2 + (y+z)^2 + (z+x)^2 & \leq 4x^2 + 4y^2 + 4z^2 \\ & =4(x^2+y^2+z^2) \end{align*}
$$

as required. $\square$

!!! info ""

    **Problem 99**

    If $a,b,c \gt 0$, prove that

    $$
    (a+b+c)\left(\dfrac{1}{a+b}+\dfrac{1}{b+c} + \dfrac{1}{c+a}\right) \geq \dfrac{9}{2}
    $$

The biggest question when dealing with this kind of problem is trying to figure out which inequalities to use where. The reciprocals suggest that the HM might be useful here. But the inequality seems to be going the wrong way to have the HM on the left side, since we don't have anything less than the HM.

However, we can use AM-HM, without the GM in the middle (hmm...), on the second bracket. Can you see how? Take a minute to look at it.

## Narrated solution

By AM-HM,

$$
\dfrac{\dfrac{1}{a+b}+\dfrac{1}{b+c} + \dfrac{1}{c+a}}{3}\ {\geq \dfrac{3}{\dfrac{1}{1/(a+b)} + \dfrac{1}{1/(b+c)} + \dfrac{1}{1/(c+a)}}}
$$

Why does this help?

The right side simplifies really nicely because the reciprocals of $\dfrac{1}{a+b}$, $\dfrac{1}{b+c}$, and $\dfrac{1}{c+a}$ are nicely $a+b$, $b+c$, and $c+a$. This gives

$$
\dfrac{3}{a+b+b+c+c+a} = \dfrac{3}{2a+2b+2c}
$$

Using the final result of this AM-HM work, multiplying both sides by $3$ to clear the fraction on the left side gives the numerator of $9$ on the right side.

$$
\left(\dfrac{1}{a+b}+\dfrac{1}{b+c} + \dfrac{1}{c+a}\right) \ge \dfrac{9}{2(a+b+c)}
$$

Then if we multiply both sides by $a+b+c$, we get

$$
\begin{align*} (a+b+c) \left(\dfrac{1}{a+b}+\dfrac{1}{b+c} + \dfrac{1}{c+a}\right) & \geq (a+b+c) \cdot \dfrac{9}{2(a+b+c)} \\ (a+b+c) \left(\dfrac{1}{a+b}+\dfrac{1}{b+c} + \dfrac{1}{c+a}\right) & \geq \dfrac{9}{2} \end{align*}
$$

as required. $\square$

!!! info ""

    **Problem 100**

    If $n$ is a positive integer, prove that

    $$
    1+\frac{1}{2}+\frac{1}{3}+\cdots+\frac{1}{n} \geq \dfrac{n^{(n-1)/n}}{\sqrt[n]{(n-1)!}}
    $$

Take a moment to do a victory lap. You've made it to Problem 100.

Which inequality or inequalities should we use? A sum of reciprocals suggests the harmonic mean of $1$ to $n$. The $n$th root that we see suggests a geometric mean of $n$ numbers, but the product underneath isn't of $1$ to $n$.

Let's try the GM-HM and see what happens.

## Narrated solution

Applying GM-HM to the list $1,2,3,\ldots,n$, we obtain

$$
\sqrt[n]{1\cdot 2 \cdot 3 \cdot \cdots \cdot (n-1)\cdot n} \geq \dfrac{n}{1+\frac{1}{2}+\frac{1}{3}+\cdots+\frac{1}{n}}
$$

Rearranging (and noticing that the product of $1$ through $n$ is $n!$), we obtain

$$
1+\frac{1}{2}+\frac{1}{3}+\cdots+\frac{1}{n} \geq \dfrac{n}{\sqrt[n]{n!}}
$$

Does this help?

Notice that

$$
\begin{align*} \dfrac{n}{\sqrt[n]{n!}} &= \dfrac{n}{\sqrt[n]{(n-1)! \cdot n}}\\ &= \dfrac{n}{\sqrt[n]{(n-1)!}\sqrt[n]{n}} \\ &= \dfrac{n \cdot n^{-1/n}}{\sqrt[n]{(n-1)!}}\\ &= \dfrac{n^{(n-1)/n}}{\sqrt[n]{(n-1)!}} \end{align*}
$$

This gives the required inequality:

$$
1+\frac{1}{2}+\frac{1}{3}+\cdots+\frac{1}{n} \geq \dfrac{n^{(n-1)/n}}{\sqrt[n]{(n-1)!}} \quad \square
$$

This ends our section on the QM-AM-GM-HM Inequality.
