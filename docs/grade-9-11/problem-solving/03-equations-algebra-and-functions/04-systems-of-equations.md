---
title: "Systems of equations"
source: "https://courseware.cemc.uwaterloo.ca/40/124/assignments/1051"
course: "Problem Solving and Mathematical Discovery"
---

# Systems of equations

We study systems of equations in the first half of secondary school, and learn a number of standard techniques for solving these, such as substitution and elimination. (Rarely do we discuss the chain saw method.)

Some problems directly involve solving a system of equations in a clever way. And some problems don't start with a system, but end up with a system.

We'll look at four problems involving systems of equations. We won't completely solve all of these, but will expand our tool kit that we might use to find the "in" into these problems.

!!! info ""

    **Problem 78**

    The functions $f$ and $g$ satisfy

    $$
    \begin{align*} f(x)+g(x)&=3x+5\\ f(x)-g(x)&=5x+7 \end{align*}
    $$

    for all values of $x$. Determine the value of $2f(2)g(2)$.

This problem is already slightly non-standard because the unknowns are functions and the right sides are not just constants.

## Narrated solutions

We have a couple of choices. Solve for $f$ and $g$ and then substitute $x=2$, or substitute $x=2$ and then solve for $f$ and $g$.

### Solution 1

When we add the given equations the $g(x)$'s are eliminated from the left side, we obtain

$$
\begin{align*}(f(x)+g(x))+(f(x)-g(x)) & =(3x+5)+(5x+7) \\ 2f(x) & =8x+12 \\ f(x) & =4x+6 \end{align*}
$$

Since $f(x)+g(x)=3x+5$, then

$$
\begin{align*}g(x) & =3x+5-f(x) \\ & =3x+5-(4x+6) \\ & =-x-1 \end{align*}
$$

We could also find $g(x)$ by subtracting the two given equations or by using the second of the given equations.

Since $f(x)=4x+6$, then $f(2)=14$.

Similarly, since $g(x)=-x-1$, then $g(2)=-3$.

Therefore,

$$
\begin{align*} 2f(2)g(2) & =2(14)(-3) \\ & =-84 \quad \square \end{align*}
$$

### Solution 2

Since the two given equations are true for all values of $x$, then we can substitute $x=2$ to obtain

$$
f(2) + g(2) = 11
$$

and

$$
f(2)-g(2) =17
$$

Adding these equations, we obtain

$$
\begin{align*}2f(2)& =28 \\ f(2) & =14 \end{align*}
$$

There are several different ways we could obtain $g(2)$. For example, since $f(2)+g(2)=11$, then

$$
\begin{align*}g(2) & =11-f(2) \\ & =11-14 \\ & =-3 \end{align*}
$$

Therefore,

$$
\begin{align*} 2f(2)g(2) & =2(14)(-3) \\ & =-84 \quad \square \end{align*}
$$

Do you see another way to get something that looks like $f(x)g(x)$ by combining the equations in a different way that doesn't involve solving for $f$ and $g$?

!!! info ""

    **Problem 79**

    Suppose that $a$, $b$, and $c$ are three numbers with

    $$
    \begin{align*} a + b & = 3 \\ ac + b & = 18 \\ bc+a & = 6 \end{align*}
    $$

    What is the value of $c$?

When we first study systems of equations, we start by solving systems of two equations and two unknowns and learn that, much of the time, such a system will have a unique solution. Extending this it seems reasonable that a system of three equations and three unknowns might have a unique solution. Because this problem asks us to find the value of $c$ and not all three values ($a$, $b$, $c$), we might guess that there is a way to do this without solving for all three variables.

## Narrated Solution 1

Here's one way based on a more standard substitution method.

From the first equation,

$$
b=3-a
$$

(We could have solved for $a$ in terms of $b$ instead.)

The second equation becomes

$$
\begin{align*}ac+(3-a)& =18 \\ ac-a & = 15 \end{align*}
$$

The third equation, after substitution and rearrangement, becomes

$$
\begin{align*} (3-a)c+a & = 6 \\ -ac+3c+a & = 6 \end{align*}
$$

Adding these two equations together, we get

$$
\begin{align*}3c & =15+6 \\ 3c & =21 \\ c & =7 \quad \square \end{align*}
$$

## Narrated Solution 2

Here's another method that is a bit more clever and that uses asymmetry (there's that word again) in the second and third equations.

Adding the second and third equations (why would we add two equations?), we get

$$
ac+b+bc+a = 18+6
$$

On the left side, there is a factor of $a+b$ that appears twice. We get

$$
c(a+b)+(a+b) = 24
$$

And so,

$$
(c+1)(a+b) =24
$$

From the first given equation, $a+b=3$ and so we get

$$
\begin{align*}(c+1)(3) & =24 \\ c+1 & =8 \\ c & =7 \quad \square \end{align*}
$$

Both of these solutions are clever and are worth rereading.

I want to highlight something that we did in the second solution. We combined the equations in a way that didn't eliminate a variable, but allowed us to make a good forwards move. Coming up with such a strategy is not always easy and might take a number of false starts. But seeing some examples like this and having this idea in mind is helpful.

!!! info ""

    **Problem 80**

    Suppose that

    $$
    \begin{align*} a + b + c - d & = 5\\ a + b - c + d & = 21\\ a - b + c + d & = 13\\ - a + b + c + d & = 15 \end{align*}
    $$

    Determine all possible solutions $(a,b,c,d)$.

Four equations and four unknowns. Seems nicely set up again for a solution. Elimination seems pretty feasible here, albeit somewhat painful.

But, there is a much simpler way that exploits the symmetry. See what you can find. Any ideas?

## Rough work

If we add the four equations together, we obtain

$$
\begin{align*} 2a+2b+2c+2d & = 54 \\ a+b+c+d & =27 \end{align*}
$$

So why would we want to add these equations?

The equation that we get should be symmetric in $a$, $b$, $c$, $d$, which means that the signs will all be the same, which should make it easier to solve for one variable at a time by combining the new equation with each of the original equations.

Try on your own: Combine the equation $a+b+c+d=27$ with each of the initial equations

What are the values of $d$, $c$, $b$, and $a$?

The values are $d=11$, $c=3$, $b=7$, and $a=6$.

!!! info ""

    **Problem 81**

    Determine all pairs $(x,y)$ for which

    $$
    \begin{align*} 3x^2-2xy & =33 \\ 2y^2-3xy & = 11 \end{align*}
    $$

Elimination doesn't seem like it will work. Substitution would probably be a disaster. In fact, elimination does work, but it's a very unusual kind of elimination: eliminate the constants.

## Rough work

Subtracting $3$ times the second equation from the first, we obtain

$$
\begin{align*} (3x^2-2xy) - 3(2y^2-3xy) & = 33 - 3(11) \\ 3x^2 + 7xy - 6y^2 & = 0 \\ (3x - 2y)(x + 3y) & = 0 \end{align*}
$$

Therefore,

$$
\begin{align*} 3x & = 2y & \text{or} && x & =-3y \\[1mm] x & = \tfrac{2}{3}y \end{align*}
$$

We can now back-substitute each of these relationships into one of the two original equations.

It will turn out that one of them will yield a solution, and the other will not. Follow this through to figure out which relationship works and which doesn't, and think about how this extraneous solution was introduced.
