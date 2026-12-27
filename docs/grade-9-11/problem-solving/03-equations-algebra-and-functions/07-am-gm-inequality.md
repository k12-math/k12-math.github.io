---
title: "AM-GM inequality"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1054"
course: "Problem Solving and Mathematical Discovery"
---

# AM-GM inequality

Beyond the basic inequalities, one of the most useful inequalities is called the Arithmetic Mean-Geometric Mean Inequality, or AM-GM for short.

!!! info ""

    Arithmetic Mean-Geometric Mean (AM-GM) Inequality

    If $x,y \geq 0$, then $\dfrac{x+y}{2} \geq \sqrt{xy}$.

    Equality holds if and only if $x=y$.

Here $\dfrac{x+y}{2}$ is called the arithmetic mean of $x$ and $y$. This is more commonly known as the average.

Also, $\sqrt{xy}$ is called the geometric mean of $x$ and $y$. The geometric mean, for example, is the side length of a square whose area is equal to that of a rectangle with side lengths $x$ and $y$. It could be thought of as kind of an average rectangle with this area.

Here's the proof without any rough work in advance.

### Proof

Since $x,y \geq 0$, then

$$
(\sqrt{x}-\sqrt{y})^2 \geq 0
$$

(Note, $\sqrt{x}$ and $\sqrt{y}$ are defined because $x$ and $y$ are positive, and the square of something is non-negative.)

We expand, we pull a term over to the right side, and we divide by $2$ to obtain

$$
\begin{align*} x - 2\sqrt{x}\sqrt{y} + y & \geq 0 \\ x + y & \geq 2 \sqrt{xy} \\ \dfrac{x+y}{2} & \geq \sqrt{xy} \end{align*}
$$

as required.

For the last inequality to be an equality, each of the preceding inequalities must also be an equality.

This means that $\sqrt{x}-\sqrt{y}=0$ or $\sqrt{x}=\sqrt{y}$ and so $x=y$. $\square$

This proof is obviously not how we would discover this inequality but how we should write it up.

!!! info ""

    **Problem 92**

    Suppose that $c$ is a positive constant and $x$ is a positive real number.

    Determine the minimum possible value of $x + \dfrac{c}{x}$.

One possible approach would be to define a function $f(x)=x+\dfrac{c}{x}$ and to use calculus (the dreaded calculus) to find the minimum value. However, we're in a section on AM-GM so let's try that instead.

### Narrated solution

By the AM-GM Inequality,

$$
\dfrac{x+\dfrac{c}{x}}{2} \geq \sqrt{x \cdot \dfrac{c}{x}}
$$

A couple of notes.

How do we know how to apply the AM-GM?

Here we have a sum which looks like it could be related to the AM.

Also, using $x+\dfrac{c}{x}$ as the AM part of the AM-GM Inequality introduces a greater than or equal to sign, which gets us pointed in the right direction to produce an eventual minimum value.

The right side of this inequality simplifies to $\sqrt{c}$, and then multiplying both sides by $2$, we get

$$
\begin{align*} \dfrac{x+\dfrac{c}{x}}{2} &\geq \sqrt{c} \\ x + \dfrac{c}{x} &\geq 2 \sqrt{c} \end{align*}
$$

This means that $x + \dfrac{c}{x}$ cannot be less than $2\sqrt{c}$.

Can we actually achieve this lower bound?

Think back in the course to our discussion of finding maxima and minima and eliminating possibilities.

To determine the minimum possible value, we need to show that we can actually get this value. It turns out that yes we can.

If $x = \dfrac{c}{x}$ (which means that $x^2 = c$ or $x = \sqrt{c}$), then $x+\dfrac{c}{x} = \sqrt{c} + \dfrac{c}{\sqrt{c}} = 2\sqrt{c}$.

Thus, the minimum possible value of $x + \dfrac{c}{x}$ is $2\sqrt{c}$. $\square$

We've shown that any value of $x = \dfrac{c}{x}$ must be greater than or equal to $2\sqrt{c}$ and that $2\sqrt{c}$ is an actual possible value.

!!! info ""

    **Problem 93**

    If $a,b,c \gt 0$, prove that $\dfrac{b+c}{a}\cdot\dfrac{c+a}{b}\cdot\dfrac{a+b}{c} \geq 8$.

Here we have three variables. And so using AM-GM with two variables seems less likely. But this is in fact what we need. See if you can see how. Look at the direction of the inequality and see if this helps. Try this now.

Any luck?

It seems odd with the product on the left side. Maybe the left side is set up for the GM. But we've also got a greater than or equal to sign. Hmm...seems mysterious.

### Narrated solution

By AM-GM,

$$
\begin{align*}\dfrac{b+c}{2} & \geq \sqrt{bc} \\[1mm] b+c & \geq 2\sqrt{bc}\end{align*}
$$

Similarly, $c+a \geq 2 \sqrt{ac}$ and $a+b \geq 2\sqrt{ab}$.

We're going to use the fact that if $w\gt x\gt 0$ and $y\gt z\gt 0$, then $wy \gt xz \gt 0$. (Why is the greater than 0 part important in these inequalities?)

Thus,

$$
\dfrac{b+c}{a}\cdot\dfrac{c+a}{b}\cdot\dfrac{a+b}{c} \geq \dfrac{2\sqrt{bc}}{a}\cdot \dfrac{2\sqrt{ca}}{b}\cdot \dfrac{2\sqrt{ab}}{c}
$$

This is using the AM-GM results above and the fact that we can multiply positive inequalities.

Collecting like terms and simplifying gives us

$$
\begin{align*} \dfrac{b+c}{a}\cdot\dfrac{c+a}{b}\cdot\dfrac{a+b}{c} &\geq \dfrac{2\sqrt{bc}}{a}\cdot \dfrac{2\sqrt{ca}}{b}\cdot \dfrac{2\sqrt{ab}}{c}\\ & = 8\dfrac{\sqrt{a^2b^2c^2}}{abc} \\ & = 8\end{align*}
$$

as required. And so the given inequality is true. $\square$

## General form of the AM-GM Inequality

The AM-GM Inequality generalizes to as many variables as we would want, but we have to be careful how.

!!! info ""

    General form of the Arithmetic Mean-Geometric Mean (AM-GM) Inequality

    If $x_1,x_2,\ldots,x_n \geq 0$, then $\dfrac{x_1+x_2+\cdots +x_n}{n} \geq \sqrt[n]{x_1x_2\cdots x_n}$.

    Equality holds if and only if $x_1=x_2=\cdots=x_n$.

The left side of the equation remains the normal average of the $n$ numbers. The right side is now an $n$th root instead of a square root.

Can you interpret this geometrically? Perhaps think in three dimensions first.

I'd like to walk through a proof by induction of the inequality part of this result. I will leave the equality part for you to consider later. This proof might be the most formal that we'll get in this course, but the proof that I want to show you is unusual enough that it is worth pursuing this.

### Proof by induction

For $n \ge 2$, let $P(n)$ be the statement of the AM-GM Inequality:

If $x_1,x_2,\ldots,x_n \geq 0$, then $\dfrac{x_1+x_2+\cdots +x_n}{n} \geq \sqrt[n]{x_1x_2\cdots x_n}$.

We're going to prove this by induction on the variable $n$.

#### Steps of Proof

<!-- -->

0.  Prove that $P(2)$ is true. (We did this already. Check.)
1.  Prove that if $P(2^k)$ is true for some positive integer $k \geq 1$, then $P(2^{k+1})$ is true.\
    In other words, if the result is true for $2^k$ variables, then it is also true for $2^{k+1}$ variables; that is twice as many.
2.  Prove that if $P(m)$ is true for some positive integer $m \geq 4$, then $P(m-1)$ is true.\
    That is, if the result is true at one step, then it is true at the previous step.

This is pretty unorthodox. Take a couple of minutes and think about why this would actually work.

##### Why does this work?

From Step 0, the result is true for $2$ variables.

From Step 1 with $k=1$, the result will be true for $4$ variables.

From Step 2 with $m=4$, the result will be true for $3$ variables.

Now we go back to Step 1. From Step 1 with $k=2$, the result will be true for $8$ variables.

From Step 2 with $m=8,7,6$, the result will thus be true for $7,6,5$ variables.

So far, we would have proven that the result is true for $n=2$ all the way up to $8$.

Step 1 creates an infinite “ladder” of true results and Step 2 allows us to fill in the gaps.

Now that we've got this great approach, we actually have to prove Step 1 and Step 2.

##### Proof of Step 1

We know that AM-GM is true with $2$ variables.

Suppose that $P(2^k)$ is true for some positive integer $k$. That is, suppose that AM-GM works with $2^k$ variables.

Let $x_1,x_2,\ldots,x_{2^{k+1}}$ be positive real numbers. We want to show that AM-GM works with $2^{k+1}$ variables.

Consider the arithmetic mean of these $2^{k+1}$ variables.

$$
\dfrac{x_1+x_2+\cdots+x_{2^{k+1}}}{2^{k+1}}
$$

The first thing we do is we split the numerator into two sets of $2^k$ variables: the first $2^k$ and the second $2^k$. (Remember that $2^k+2^k=2^{k+1}$.)

$$
\dfrac{(x_1+\cdots+x_{2^k})+(x_{2^k+1}+\cdots+x_{2^{k+1}})}{2^{k+1}}
$$

Next, we do something clever. We distribute the denominator upwards into the numerator.

We split the denominator as $2^k\cdot2$ and pull $2^k$ up into the numerator to create two fractions. Each of these fractions is an arithmetic mean of $2^k$ variables.

$$
\dfrac{\dfrac{x_1+\cdots+x_{2^k}}{2^k}+\dfrac{x_{2^k+1}+\cdots+x_{2^{k+1}}}{2^k}}{2}
$$

So you'll notice, from one perspective, we've now got a two variable arithmetic mean with something plus something over $2$, where each of the somethings is a $2^k$ variable arithmetic mean. This clever step will allow us to use AM-GM with $2^k$ variables ( that's using our inductive hypothesis) and also with two variables.

So let's use the $2^k$ variable approach first. This big expression is **greater than or equal to**

$$
\dfrac{\sqrt[2^k]{x_1\cdots x_{2^k}}+\sqrt[2^k]{x_{2^k+1}\cdots x_{2^{k+1}}}}{2}
$$

Pause here and look at this again. We've used the AM-GM Inequality with $2^k$ variables.

Now, we have an arithmetic mean: something plus something over $2$. Let's use AM-GM again.

This is **greater than or equal to**

$$
\sqrt{{\sqrt[2^k]{x_1\cdots x_{2^k}}\ \sqrt[2^k]{x_{2^k+1}\cdots x_{2^{k+1}}}}}
$$

Then using exponents laws, rewriting the $2^k$th root as an exponent of $\dfrac{1}{2^k}$ and the square root as an exponent of $\dfrac{1}{2}$ and pulling things together gives us

$$
\begin{align*} \left((x_1\cdots x_{2^k})^{1/2^k}(x_{2^k+1}\cdots x_{2^{k+1}})^{1/2^k}\right)^{1/2} & = (x_1\cdots x_{2^k})^{1/2^{k+1}}(x_{2^k+1}\cdots x_{2^{k+1}})^{1/2^{k+1}} \\ & = \sqrt[2^{k+1}]{x_1\cdots x_{2^{k+1}}} \end{align*}
$$

Which is the geometric mean of these $2^{k+1}$ variables.

Summarizing this we see

$$
\begin{align*} \dfrac{x_1+x_2+\cdots+x_{2^{k+1}}}{2^{k+1}}\ & = \dfrac{(x_1+\cdots+x_{2^k})+(x_{2^k+1}+\cdots+x_{2^{k+1}})}{2^{k+1}} \\[2mm] & = \dfrac{\dfrac{x_1+\cdots+x_{2^k}}{2^k}+\dfrac{x_{2^k+1}+\cdots+x_{2^{k+1}}}{2^k}}{2} \\[2mm] & \geq \dfrac{\sqrt[2^k]{x_1\cdots x_{2^k}}+\sqrt[2^k]{x_{2^k+1}\cdots x_{2^{k+1}}}}{2} \\[2mm] & \geq \sqrt{{\sqrt[2^k]{x_1\cdots x_{2^k}}\ \sqrt[2^k]{x_{2^k+1}\cdots x_{2^{k+1}}}}} \\ & = \left((x_1\cdots x_{2^k})^{1/2^k}(x_{2^k+1}\cdots x_{2^{k+1}})^{1/2^k}\right)^{1/2} \\[1mm] & = (x_1\cdots x_{2^k})^{1/2^{k+1}}(x_{2^k+1}\cdots x_{2^{k+1}})^{1/2^{k+1}} \\[1mm] & = \sqrt[2^{k+1}]{x_1\cdots x_{2^{k+1}}} \end{align*}
$$

Therefore, based on our inductive hypothesis, $P(2^{k+1})$ is true, as required. $\square$

This, as I mentioned, is pretty intense. You might take a couple of minutes and read through this. Don't worry too, too much about all of the algebraic details, but try to understand the gist of what's going on.

##### Proof of Step 2

Assume that AM-GM is true with $m$ variables. That is, $\dfrac{x_1+x_2+\cdots+x_{m-1}+x_{m}}{m} \geq \sqrt[m]{x_1x_2\cdots x_{m-1}x_{m}}$.

We want to prove that AM-GM is true with $m-1$ variables. That is, the inequality $\dfrac{x_1+x_2+\cdots+x_{m-1}}{m-1} \geq \sqrt[m-1]{x_1x_2\cdots x_{m-1}}$ is true for all positive real numbers $x_1, x_2,x_3,\ldots,x_{m-1}$.

Let $X$ be the be the arithmetic mean of $x_1,\ldots,x_{m-1}$. That is, $X = \dfrac{x_1+x_2+\cdots+x_{m-1}}{m-1}$. Since $x_1,x_2,\ldots,x_{m-1} \gt 0$, then $X\gt 0$.

Let's use the AM-GM on $m$ variables where the $m$ variables are $x_1$ through $x_{m-1}$ and $X$.

By assumption, the AM-GM is true.

$$
\dfrac{x_1+x_2+\cdots+x_{m-1}+X}{m} \geq \sqrt[m]{x_1x_2\cdots x_{m-1}X}
$$

Now, we rewrite $X$ as the arithmetic mean of $x_1,\ldots,x_{m-1}$ in the numerator on the left side.

$$
\dfrac{x_1+x_2+\cdots+x_{m-1}+\frac{1}{m-1}(x_1+x_2+\cdots+x_{m-1})}{m} \geq \sqrt[m]{x_1x_2\cdots x_{m-1}X}
$$

Then we collect like terms in the numerator on the left side. Each variable will now have coefficient $\frac{m}{m-1}$, which is $1+\frac{1}{m-1}$.

$$
\dfrac{\frac{m}{m-1}x_1+\frac{m}{m-1}x_2+\cdots+\frac{m}{m-1}x_{m-1}}{m} \geq \sqrt[m]{x_1x_2\cdots x_{m-1}X}
$$

We can use the common factor of $\frac{m}{m-1}$ in the numerator and the denominator of $m$ to turn the denominator into $m-1$.

$$
\dfrac{x_1+x_2+\cdots+x_{m-1}}{m-1} \geq \sqrt[m]{x_1x_2\cdots x_{m-1}X}
$$

And look at that. We now have the arithmetic mean on the left side of $m-1$ variables. On the right side, we still have a geometric mean with $m$ variables: $x_1$ through $x_{m-1}$ and $X$.

The left side is capital $X$. We'll make that substitution and turn a root into exponents.

$$
X \geq x_1^{1/m}x_2^{1/m}\cdots x_{m-1}^{1/m}X^{1/m}
$$

We've got an $X^{1/m}$ at the far end of the right side. We can divide that out of both sides and get

$$
X^{(m-1)/m} \geq x_1^{1/m}x_2^{1/m}\cdots x_{m-1}^{1/m}
$$

Then finally, almost there, we raise both sides to the exponent $\frac{m}{m-1}$. I'll say that again. We raise both sides to the exponent $\frac{m}{m-1}$. And that gets us

$$
\begin{align*} X & \geq x_1^{1/(m-1)}x_2^{1/(m-1)}\cdots x_{m-1}^{1/(m-1)} \\ \dfrac{x_1+x_2+\cdots+x_{m-1}}{m-1} & \geq \sqrt[m-1]{x_1x_2\cdots x_{m-1}} \end{align*}
$$

as required.

So AM-GM is true with $m-1$ variables, assuming that it's true with $m$ variables. $\square$

As I said in Step 1, take a couple of minutes and try to sort through some of the details here. Don't get too hung up on all of them. Remember, and think about why, Steps 0, 1, and 2 together prove the generalized AM-GM.

Now, most importantly, we can apply this.

!!! info ""

    **Problem 94**

    If $a,b,c \geq 0$, prove that $a^3+b^3+c^3 \geq 3abc$.

Try using the AM-GM with three variables here somehow.

### Narrated Solution

Using the AM-GM with $x_1=a^3$, $x_2=b^3$, and $x_3=c^3$, we obtain

$$
\begin{align*} \dfrac{a^3+b^3+c^3}{3} & \geq \sqrt[3]{a^3b^3c^3} \\ a^3 + b^3 + c^3 & \geq 3 abc \end{align*}
$$

as required. $\square$

Notice here we weren't using the AM-GM on the three variables $a$, $b$, and $c$, but instead, more cleverly, on the three variables $a^3$, $b^3$, and $c^3$.

!!! info ""

    **Problem 95**

    If $x,y,z \gt 0$, determine the minimum possible value of $\dfrac{2yz}{x^2} + \dfrac{xz}{y^2} + \dfrac{xy}{2z^2}$.

### Strategy

Two steps:

<!-- -->

1.  Find lower bound using AM-GM.
2.  Show that the lower bound can be achieved.

Here is this eliminating possibilities strategy again.

Note the difference between the way this problem is phrased and proving that the given expression is greater than or equal to some constant, where the achieved part, the second step in our strategy, wouldn't be necessary.

### Narrated solution

We use the AM-GM with $\dfrac{2yz}{x^2}$, $\dfrac{xz}{y^2}$, and $\dfrac{xy}{2z^2}$ as the three variables.

By AM-GM, the sum of these three variables must be greater than or equal to $3$, since the product of these three expressions, conveniently, is $1$.

$$
\begin{align*} \dfrac{\dfrac{2yz}{x^2} + \dfrac{xz}{y^2} + \dfrac{xy}{2z^2}}{3} & \geq \sqrt[3]{\dfrac{2yz}{x^2} \cdot \dfrac{xz}{y^2}\cdot \dfrac{xy}{2z^2}} \\ \dfrac{2yz}{x^2} + \dfrac{xz}{y^2} + \dfrac{xy}{2z^2} & \geq 3\end{align*}
$$

So, the theoretical minimum is $3$. But this doesn't necessarily mean that we can achieve this.

Can we achieve this minimum?

From AM-GM, we know that equality holds exactly when $\dfrac{2yz}{x^2} = \dfrac{xz}{y^2}= \dfrac{xy}{2z^2}$. Look at this, a system of equations. We've looked at these before.

Really, this system has just two equations in three variables. So it seems likely that there will be one degree of freedom in our answer.

Equating the first and second expressions and simplifying gives

$$
\begin{align*} 2y^3 &= x^3 \\ x &= \sqrt[3]{2}y \end{align*}
$$

Equating the second and third expressions and simplifying gives,

$$
\begin{align*} 2z^3 & = y^3 \\ y & = \sqrt[3]{2}z \end{align*}
$$

Therefore, if $z=1$, $y = \sqrt[3]{2}$, and $x = \sqrt[3]{4} = (\sqrt[3]{2})^2$, equality will be achieved. Can you show this? Or can you explain why? This is not the only triple of real numbers that will solve the inequality, but is one representative of an infinite family.

Thus, the minimum value is $3$. $\square$

!!! info ""

    **Problem 96**

    For $0 \leq x \leq 4$, what value of $x$ produces the maximum value of $f(x) = x^3(4-x)\,$?

This seems like a calculus problem. Why is it in a section on inequalities?

The function $f$ is written as a product, and we're looking for a maximum, so using a less than or equal to sign and the GM-AM Inequality (in that order) might make sense.

### Rough work

Let's rewrite $f(x) = x \cdot x \cdot x \cdot (4-x)$.

This is the fourth power of the geometric mean of four numbers. Can we make this work somehow?

By AM-GM,

$$
x \cdot x \cdot x \cdot (4-x) \leq \left(\dfrac{x+x+x+(4-x)}{4}\right)^4 = \left(\dfrac{4+2x}{4}\right)^4
$$

This doesn't seem that useful. Strike one.

What if we re-write $f(x) = 27 \cdot \dfrac{1}{27} \cdot x \cdot x \cdot x \cdot (4-x)$? This seems odd, but does it help?

By AM-GM, leaving the coefficient of $27$ out front, this is less than or equal to $27$ times the fourth power of the sum of the four expressions over $4$.

$$
f(x) = 27 \cdot \dfrac{x}{3} \cdot \dfrac{x}{3} \cdot \dfrac{x}{3} \cdot (4-x) \leq 27 \left(\dfrac{\dfrac{x}{3} + \dfrac{x}{3} + \dfrac{x}{3} + (4-x)}{4}\right)^4
$$

And look at that, in the numerator, the $x$'s cancel, and so the expression inside the big brackets equals $1$. So we have

$$
27 \left( \frac{4}{4} \right)^4 =27
$$

So, the theoretical maximum is $27$.

This maximum is achieved when $\dfrac{x}{3} = \dfrac{x}{3} = \dfrac{x}{3} = 4-x$, which occurs when $x = 3$.

Therefore, the maximum value of this function is $27$ when $x = 3$. No calculus required. That's the good news. The bad news is how on earth would you know to do this?

Well, the mostly unsatisfying answer to this is you probably wouldn't initially, but now you might. Sometimes this happens in mathematics.

You'll note that I've called this rough work rather than a solution. I'll just point out that that's because we had one aborted attempt in the middle, which we wouldn't include in a regular solution.

!!! info ""

    **Problem 97**

    Determine the maximum possible value of $x^2 y^3 z$ given that $x,y,z \geq 0$ and $x+y+z=12$.

### Rough work

#### Attempt #1

Let's try using the AM-GM Inequality straight out.

$$
\sqrt[3]{x^2y^3z} \leq \dfrac{x^2+y^3+z}{3}
$$

This doesn't easily help because the right side can't easily be written in terms of what we have.

Well, so that didn't work. Let's try again.

#### Attempt #2

Rewrite $x^2y^3z = x \cdot x \cdot y \cdot y \cdot y \cdot z$. We now have six variables. Let's try using AM-GM here.

This gives

$$
\sqrt[6]{x \cdot x \cdot y \cdot y \cdot y \cdot z} \leq \dfrac{x+x+y+y+y+z}{6} = \dfrac{2x+3y+z}{6}
$$

This is admittedly closer, but not quite there.

Can we somehow manipulate this a little bit, like we did in the previous problem?

#### Attempt #3

Rewrite $x^2y^3z = \dfrac{x}{2} \cdot \dfrac{x}{2} \cdot \dfrac{y}{3} \cdot \dfrac{y}{3} \cdot \dfrac{y}{3} \cdot z \cdot 108$. Again, why? Let's see.

AM-GM gives

$$
\sqrt[6]{\dfrac{x}{2} \cdot \dfrac{x}{2} \cdot \dfrac{y}{3} \cdot \dfrac{y}{3} \cdot \dfrac{y}{3} \cdot z} \leq \dfrac{\dfrac{x}{2} + \dfrac{x}{2} + \dfrac{y}{3} + \dfrac{y}{3} + \dfrac{y}{3} + z}{6} = \dfrac{x+y+z}{6}
$$

Aha\. This right side now can be connected to the given information.

Therefore,

$$
\begin{align*} x^2y^3z &= 108 \cdot \left(\dfrac{x}{2} \cdot \dfrac{x}{2} \cdot \dfrac{y}{3} \cdot \dfrac{y}{3} \cdot \dfrac{y}{3} \cdot z\right) \\ &\leq 108 \cdot \left(\dfrac{x+y+z}{6}\right)^6 \\ &= 108 \cdot 2^6 &\text{since } x+y+z=12\\ &= 6912 \end{align*}
$$

Equality holds (and thus the maximum value of $6912$ is achieved) when $\dfrac{x}{2} = \dfrac{x}{2} = \dfrac{y}{3} = \dfrac{y}{3} = \dfrac{y}{3} = z$.

Since the sum of these six expressions is $12$, then each equals $2$ and so $x=4$, $y=6$, and $z=2$.

Therefore, the maximum possible value of $x^2y^3z$ is $6912$, and this is achieved when $x=4$, $y=6$, and $z=2$.

Now let's add some more means.
