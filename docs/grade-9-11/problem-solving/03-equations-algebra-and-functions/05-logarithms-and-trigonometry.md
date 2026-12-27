---
title: "Logarithms and trigonometry"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1052"
course: "Problem Solving and Mathematical Discovery"
---

# Logarithms and trigonometry

## Written solution — Problem 83

!!! info ""

    **Problem 83**

    Determine all real numbers $x\gt 0$ for which $\log_4 x - \log_x 16 = \tfrac{7}{6}-\log_{x} 8$.

??? success "Solution"

    Note that $x \neq 1$ since $1$ cannot be the base of a logarithm. This tells us that $\log x \neq 0$.

    Using the fact that $\log_a b = \dfrac{\log b}{\log a}$ and then using other logarithm laws, we obtain the following equivalent equations:

    $$
    \begin{align*} \log_4 x - \log_x 16 & = \tfrac{7}{6} - \log_x 8 \\ \dfrac{\log x}{\log 4} - \dfrac{\log 16}{\log x} & = \dfrac{7}{6} - \dfrac{\log 8}{\log x} \qquad\text{(note that }x \neq 1\text{, so }\log x \neq 0)\\ \dfrac{\log x}{\log 4} & = \dfrac{7}{6} + \dfrac{\log 16 - \log 8}{\log x}\\ \dfrac{\log x}{\log(2^2)} & = \dfrac{7}{6} + \dfrac{\log(\frac{16}{8})}{\log x} \\ \dfrac{\log x}{2\log 2} & = \dfrac{7}{6} + \dfrac{\log 2}{\log x}\\ \dfrac{1}{2}\left(\dfrac{\log x}{\log 2}\right) & = \dfrac{7}{6} + \dfrac{\log 2}{\log x} \end{align*}
    $$

    Letting $t = \dfrac{\log x}{\log 2} = \log_2 x$ and noting that $t \neq 0$ since $x \neq 1$, we obtain the following equations equivalent to the previous ones:

    $$
    \begin{align*} \dfrac{t}{2} & = \dfrac{7}{6} + \dfrac{1}{t} \\ 3t^2 & = 7t + 6 \qquad(\text{multiplying both sides by }6t)\\ 3t^2 - 7t - 6 & = 0 \\ (3t+2)(t - 3) & = 0 \end{align*}
    $$

    Therefore, the original equation is equivalent to $t = -\frac{2}{3}$ or $t= 3$.

    Converting back to the variable $x$, we obtain $\log_2 x = -\frac{2}{3}$ or $\log_2 x = 3$, which gives $x = 2^{-2/3}$ or $x = 2^3 = 8$. $\square$

Algebraic problems involving logarithms and trigonometry can sometimes be tricky.

Before attempting more advanced problems of this type, it is important to have a good handle on standard properties of these functions.

!!! info ""

    **Problem 82**

    Determine all values of $x$ for which $\log_x(19x-30)=3$.

## Narrated solution

One of the most important things to first remember is what a logarithm actually means.

!!! info ""

    $\log_a b = c$ means that we need to raise $a$ to the exponent $c$ to get back $b$.

The original equation, $\log_x(19x-30)=3$, is thus equivalent to

$$
x^3 = 19x - 30
$$

(We're raising $x$ to the exponent $3$ to get $19x-30$.)

Rearranging, we get

$$
x^3-19x+30=0
$$

Our log problem has now been converted into solving a cubic equation.

What are the possible rational roots?

The Rational Roots Theorem tells us that these are integers that are divisors of $30$. A little bit of trial and error from this list tells us that $x=2$ is a root.

Since $x=2$ is a root, then we can factor out $x-2$ to get

$$
(x-2)(x^2+2x-15) =0
$$

Factoring again, we get

$$
(x-2)(x+5)(x-3) =0
$$

Thus, $x=2$, or $x=-5$, or $x=3$.

As with any problem involving logarithms, we need to go back and check all of these solutions in the original equation.

The base cannot be negative, so $x=-5$ is not a solution. (Good thing we went back and checked.)

When $x=2$, $\log_x(19x-30) = \log_2 8$ which does equal $3$.

When $x=3$, $\log_x(19x-30) = \log_3 27$ which does equal $3$.

Thus, $x=2$ or $x=3$. $\square$

!!! info ""

    **Problem 83**

    Determine all real numbers $x\gt 0$ for which $\log_4 x - \log_x 16 = \tfrac{7}{6}-\log_{x} 8$.

As we saw all the way back and Problem 12, when we have logarithms with variables in both the bases and arguments, using the change of base formula initially makes really good sense.

## Narrated solution

Note that $x \neq 1$ since $1$ cannot be the base of a logarithm. This tells us that $\log x \neq 0$.

Using logarithm laws, we obtain the following equivalent equations. First, we use the change of base formula:

$$
\begin{align*} \log_4 x - \log_x 16 &= \tfrac{7}{6} - \log_x 8 \\ \dfrac{\log x}{\log 4} - \dfrac{\log 16}{\log x} & = \dfrac{7}{6} - \dfrac{\log 8}{\log x} \end{align*}
$$

Then we rearrange and find a common denominator on the right side.

$$
\dfrac{\log x}{\log 4} = \dfrac{7}{6} + \dfrac{\log 16 - \log 8}{\log x}
$$

We use the fact that $4$ is $2^2$ and $\log16-\log8 = \log\left(\frac{16}{8}\right)$ to obtain

$$
\begin{align*} \dfrac{\log x}{\log(2^2)} & = \dfrac{7}{6} + \dfrac{\log\left(\frac{16}{8}\right)}{\log x}\\ \dfrac{\log x}{2\log 2} & = \dfrac{7}{6} + \dfrac{\log 2}{\log x} \end{align*}
$$

We could earlier have tried to clear denominators, but that would actually get pretty messy.

We can rewrite this last equation as

$$
\dfrac{1}{2}\left(\dfrac{\log x}{\log 2}\right) = \dfrac{7}{6} + \dfrac{\log 2}{\log x}
$$

Where to from here? Well, a substitution will actually clean things up.

Letting $t = \dfrac{\log x}{\log 2} = \log_2 x$ and noting that $t \neq 0$ since $x \neq 1$, we obtain the following equation equivalent to the previous one:

$$
\dfrac{t}{2} = \dfrac{7}{6} + \dfrac{1}{t}
$$

Multiplying through by $6t$, rearranging, and factoring, we obtain

$$
\begin{align*} 3t^2 &= 7t + 6\\ 3t^2 - 7t - 6 & = 0 \\ (3t+2)(t - 3) & = 0 \end{align*}
$$

We've now converted the problem from one involving logs to a polynomial equation. Converting problems to ones that are easier to solve is a great strategy.

Therefore, the original equation is equivalent to $t = -\frac{2}{3}$ or $t= 3$.

Converting back to the variable $x$,

$$
\begin{align*} \log_2 x & = -\frac{2}{3} \\ x & = 2^{-2/3} \end{align*}
$$

or

$$
\begin{align*} \log_2 x &= 3 \\ x &= 2^3 = 8 \quad\square \end{align*}
$$

One of the great features of this problem, in my opinion, is that one root is not too hard to find by trial and error, while another root would be almost impossible to find in this way.

## Written solution

See the side navigation for a formal written solution to Problem 83.

!!! info ""

    **Problem 84**

    Determine all real solutions to the system of equations

    $$
    \begin{array}{rcccl} x &+& \log_{10} x & = & y - 1\\ y &+& \log_{10}(y-1) & = & z-1 \\ z &+& \log_{10}(z-2) & = & x+2 \end{array}
    $$

    and prove that there are no more solutions.

Unfortunately, there does not seem to be a lot of symmetry here, but we can introduce some.

## Narrated solution

First, we rewrite the system as

$$
\begin{array}{ccccc} x & + & \log_{10} x & = & y - 1\\ (y-1) & + & \log_{10}(y-1) & = & z-2 \\ (z-2) & + & \log_{10}(z-2) & = & x \end{array}
$$

This allows us to make the substitution $a=x$, $b=y-1$, and $c=z-2$, allowing us to rewrite the system as

$$
\begin{align*} a + \log_{10}a & = b & (1)\\ b + \log_{10}b & = c & (2)\\ c + \log_{10}c & = a & (3) \end{align*}
$$

That's some nice symmetry that we've introduced.

At this point, we could add all three equations (we've seen that trick before) and eliminate and get the $\log_{10}abc=0$. This would give $abc=1$, but this doesn't immediately help. We have to analyze this with a little bit more subtlety.

To do this, we observe that $(a,b,c)=(1,1,1)$ is a solution, since $1+\log_{10}1 = 1+0 =1$.

Let's see what happens if $a$ is bigger than $1$ and if $a$ is less than $1$.

If $a\gt 1$, then $\log_{10}a\gt 0$.

From $(1)$,

$$
\begin{align*} b & =a+\log_{10}a \\ & \gt a+0 \\ & =a \gt 1 \end{align*}
$$

So, $\log_{10}b\gt 0$. Repeat.

From $(2)$,

$$
\begin{align*} c & =b+\log_{10}b \\ & \gt b+0 \\ & =b \\ & \gt a \gt 1 \end{align*}
$$

So, $\log_{10}c\gt 0$.

From $(3)$,

$$
\begin{align*} a & =c+\log_{10}c \\ & \gt c+0 \\ & =c\gt b\gt a\gt 1 \end{align*}
$$

But, $a\gt c\gt b\gt a$ is a contradiction.

Therefore, $a$ cannot be larger than $1$. Pause here and review this logic.

Lastly, if $0\lt a\lt 1$ (remember $a$ cannot be negative), in a similar way, we get $a\lt c\lt b\lt a$, which is another contradiction.

Therefore, $a$ cannot be smaller than $1$ either.

Thus, $a$ must equal $1$.

If $a=1$, then $b=a+\log_{10}a=1+\log_{10}1=1+0 =1$ from $(1)$, which will similarly give $c=1$ from $(2)$.

Thus, the only solution to the system is $(a,b,c)=(1,1,1)=(x,y-1,z-2)$ since $a$ cannot be either larger than or smaller than $1$, so $(x,y,z)=(1,2,3)$. $\square$

!!! info ""

    **Problem 85**

    If $\dfrac{1}{\cos x}-\tan x=3$, what is the numerical value of $\sin x$?

## Narrated solution

Since we're given an equation in terms of $\cos$ and $\tan$, it makes sense to convert $\tan$ to $\frac{\sin}{\cos}$, and then somehow, to change the cosines into sines, perhaps by squaring.

Beginning with the given equation, we have

$$
\dfrac{1}{\cos x} - \tan x = 3
$$

Substitute $\dfrac{\sin}{\cos}$ for $\tan$.

$$
\dfrac{1}{\cos x} - \dfrac{\sin x}{\cos x} = 3
$$

Multiply through by $\cos x$, noting that $\cos x$ cannot equal $0$.

$$
1- \sin x = 3\cos x
$$

Square both sides.

$$
(1-\sin x)^2 = 9\cos^2 x
$$

Substituting $\cos^2 x = 1 - \sin^2 x$, we get an equation in terms of $\sin x$ only, which will allow us to solve for $\sin x$.

$$
1-2\sin x + \sin^2 x = 9(1-\sin^2 x)
$$

Rearranging, dividing by $2$, and factoring gives

$$
\begin{align*} 10\sin^2 x - 2\sin x - 8 &= 0 \\ 5 \sin^2 x - \sin x - 4 &= 0 \\ (5\sin x + 4)(\sin x-1) &= 0 \end{align*}
$$

Therefore, $\sin x = -\frac{4}{5}$ or $\sin x = 1$.

If $\sin x = 1$, then $\cos x = 0$ and $\tan x$ is undefined, which is inadmissible in the original equation.

Therefore, $\sin x = -\frac{4}{5}$.

Like in the $\log$ questions, here we back substituted at the very end to check and found an inadmissible root.

Now we can check that if $\sin x = -\dfrac{4}{5}$, then $\cos x = \pm \dfrac{3}{5}$. And the possibility that $\cos x = \dfrac{3}{5}$ satisfies the original equation since in this case, $\dfrac{1}{\cos x} = \dfrac{5}{3}$, and $\tan x = -\dfrac{4}{3}$. And the difference between these fractions is $3$. $\square$

!!! info ""

    **Problem 86**

    Without using a calculator, determine positive integers $m$ and $n$ for which

    $$
    \sin^4 1^{\circ} + \sin^4 2^{\circ} + \sin^4 3^{\circ} + \cdots +\sin^4 87^{\circ} + \sin^4 88^{\circ} + \sin^4 89^{\circ} = \frac{m}{n}
    $$

Note that the sum on the left side of the equation consists of $89$ terms of the form $\sin$ to the exponent $4$ of $x$ degrees, where $x$ takes each positive integer value from $1$ to $89$.

This final problem in the set is quite a bit harder. To solve this, we need to be on our toes trigonometrically (is this really a word?), to make up a few true facts, to be persistent, and to be creative. Are you up to the challenge?

## Useful facts

Here are some facts that we will need, not necessarily in the right order.

<!-- -->

1.  $\sin(90^\circ - \theta) = \cos \theta$\
    (I like using the unit circle to visualize this.)
2.  $\sin^2 \theta + \cos^2 \theta = 1$\
    (Again, the unit circle is helpful.)
3.  $\sin 2\theta = 2\sin\theta \cos\theta$\
    (A standard double angle formula.)
4.  $x^4 + y^4 = (x^2+y^2)^2 - 2x^2y^2$\
    (This is a variation on $(a + b)^2 = a^2 + 2ab + b^2$. Can you guess how we'll use this?)

Take a few minutes to see if you can combine these four facts into a single identity that might help us.

**Helpful identity:**

Since the expression on the left side has fourth powers of sines, let's try to fit these together. Let's look at

$$
\sin^4 \theta + \sin^4 (90^\circ - \theta)
$$

Using the first fact,

$$
\sin^4 \theta + \sin^4 (90^\circ - \theta) = \sin^4 \theta + \cos^4 \theta
$$

Using the fourth fact,

$$
\sin^4 \theta + \cos^4 \theta = (\sin^2 \theta + \cos^2 \theta)^2 - 2\sin^2 \theta \cos^2 \theta
$$

Using the second fact,

$$
(\sin^2 \theta + \cos^2 \theta)^2 - 2\sin^2 \theta \cos^2 \theta = 1^2 - 2\sin^2 \theta \cos^2 \theta
$$

We rearrange a little bit to get

$$
\begin{align*} 1^2 - 2\sin^2 \theta \cos^2 \theta & = 1 - \frac{1}{2}(2\sin\theta \cos\theta)^2 \\ & = 1 - \frac{1}{2}\sin^2 2\theta \end{align*}
$$

With that magic trick in hand, we can now solve the original problem. Try to make it a few steps in using this fact.

## Narrated solution

Let $S$ be the expression on the left side in the problem, so $S = \sin^4 1^{\circ} + \sin^4 2^{\circ} + \sin^4 3^{\circ} + \cdots +\sin^4 87^{\circ} + \sin^4 88^{\circ} + \sin^4 89^{\circ}$.

First, we regroup the $4$th powers of $\sin$: $\sin^4 1^\circ$ with $\sin^4 89^\circ$, $\sin^4 2^\circ$ with $\sin^4 88^\circ$, and so on into the middle, until we get to $\sin^4 44^\circ + \sin^4 46^\circ$. This leaves us with $\sin^4 45^\circ$ left on its own.

Using our magic identity, we get

$$
\begin{align*} S\ & {= (\sin^4 1^\circ + \sin^4 89^\circ) + (\sin^4 2^\circ + \sin^4 88^\circ) + \cdots + (\sin^4 44^\circ + \sin^4 46^\circ) + \sin^4 45^\circ} \\ & = (1-\tfrac{1}{2}\sin^2 2^\circ) + (1-\tfrac{1}{2}\sin^2 4^\circ) + \cdots + (1-\tfrac{1}{2}\sin^2 88^\circ) + \left(\tfrac{1}{\sqrt{2}}\right)^4 \end{align*}
$$

Now, we do a bit of rearranging. There were $44$ pairs in the first expression, and so $44$ $1$s, together, gives $44$. We pull out a factor of $\frac{1}{2}$, and are left with the squares of a bunch of sines, and a plus $\frac{1}{4}$ on the end.

$$
44 - \tfrac{1}{2}(\sin^2 2^\circ + \sin^2 4^\circ + \cdots + \sin^2 86^\circ + \sin^2 88^\circ) + \tfrac{1}{4}
$$

Where do we go from here? Pause to think about it.

Well, first of all, I can stall a little bit by combining the $44$ and the $\frac{1}{4}$ to get $\frac{177}{4}$, leaving the sine stuff on it's own.

$$
\tfrac{177}{4} - \tfrac{1}{2}(\sin^2 2^\circ + \sin^2 4^\circ + \cdots + \sin^2 86^\circ + \sin^2 88^\circ)
$$

Now, you might have a sense of what to do. Try now rearranging the $\sin^2$s in a similar way to what we did in the first step.

Using the first bullet again, we'd pair the $\sin^2 2^\circ$ with $\sin^2 88^\circ$ and so on. This gives

$$
\begin{align*} \tfrac{177}{4} - \tfrac{1}{2}((\sin^2 2^\circ + \sin^2 88^\circ) + (\sin^2 4^\circ + \sin^2 86^\circ) + \cdots + (\sin^2 44^\circ + \sin^2 46^\circ) )\\ = \tfrac{177}{4} - \tfrac{1}{2}((\sin^2 2^\circ + \cos^2 2^\circ) + (\sin^2 4^\circ + \cos^2 4^\circ) + \cdots + (\sin^2 44^\circ + \cos^2 44^\circ) )\end{align*}
$$

We'll get $22$ sums of $\sin^2$s and $\cos^2$s, which equals $22$. So we have

$$
\begin{align*} \frac{177}{4} - \frac{1}{2}(22 \cdot 1) & = \frac{177}{4} - 11 \\[2mm] & = \frac{133}{4} \end{align*}
$$

Therefore, $m=133$ and $n=4$. $\square$

This is one possible pair that answers the question, and unique with the assumption that $m$ and $n$ have no common divisor larger than $1$.

This problem is hard. Period. But some preliminary work and some creativity, connected to earlier things that we've done, allow us to solve this in a way that looks easy. This is, of course, a big danger of problem solving and writing solutions.

A 10-line solution might very well be the culmination of days of work, and so hides all of the difficulty in getting there. It's also very easy, once you've solved the problem, to forget the hard work, and to forget how hard the problem really is.

This ends our lesson on logarithms and trigonometry.
