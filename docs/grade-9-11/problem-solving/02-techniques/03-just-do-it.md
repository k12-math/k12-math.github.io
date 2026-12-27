---
title: "Just do it"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1041"
course: "Problem Solving and Mathematical Discovery"
---

# Just do it

## Written solution — Problem 11

!!! info ""

    **Problem 11**

    In the addition of the three-digit numbers shown, the letters $A$, $B$, $C$, $D$, and $E$ each represent a single digit.

    $$
    \begin{array}{c c c c} &A&B&E\\ &A&C&E\\ +&A&D&E\\ \hline 2&0&1&7\\[-1mm] \end{array}
    $$

    What is the value of $A+B+C+D+E$?

??? success "Solution"

    The sum of the units column is $E+E+E=3E$.

    Since $E$ is a single digit, and $3E$ ends in a $7$, then the only possibility is $E=9$.

    Then $3E=3\times 9=27$, and thus $2$ is carried to the tens column.

    The sum of the tens column becomes $2+B+C+D$.

    The sum of the hundreds column is $A+A+A=3A$ plus any carry from the tens column. Thus, $3A$ plus the carry from the tens column is equal to $20$.

    If there is no carry from the tens column, then $3A=20$.

    This is not possible since $A$ is a single digit positive integer.

    If the carry from the tens column is $1$, then $3A+1=20$ or $3A=19$.

    Again, this is not possible since $A$ is a single digit positive integer.

    If the carry from the tens column is $2$, then $3A+2=20$ or $3A=18$ and $A=6$.

    Since $B$, $C$, and $D$ are single digits (i.e., they are each less than or equal to $9$), then it is not possible for the carry from the tens column to be greater than $2$.

    Therefore, $A=6$ is the only possibility.

    Since the carry from the tens column is $2$, then the sum of the tens column, $2+B+C+D$, must equal $21$.

    Thus, $2+B+C+D=21$ or $B+C+D=19$.

    Since $A=6$ and $E=9$, then the sum $A+B+C+D+E=6+19+9=34$.

    Note that although we don't know $B$, $C$, and $D$, it is only necessary that their sum be $19$.

    Although there are many possibilities, the example with $B=2$, $C=8$, and $D=9$ is shown.

    $$
    \begin{array} {cccc} &6&2&9\\ &6&8&9\\ +&6&9&9\\ \hline 2&0&1&7 \end{array}
    $$

    $\square$

The next technique is called "just do it." In some problems, there are no really surprising steps and the plan of attack is not too tricky. (The definition of “no really surprising” steps will, of course, vary from person to person.)

<!-- -->

-   Here, use logic and facts that you know to proceed more or less in a straight line.
-   With practice, we will develop a sixth sense that allows us to intuit that there will be an answer at the end, even if we don't quite see how we will get there.

For example, our solution to Problem 2 was really a "just do it" solution. That was where we counted the number of tilings of a 2 by 6 rectangle with 1 by 2 tiles.

Let's look at three "just do it" problems. The second and third of these are not terribly easy, but really, they are "just do it" problems.

!!! info ""

    **Problem 10**

    In the diagram, point $P$ is inside quadrilateral $ABCD$.

    Also, $DA = DP = DC$ and $AP = AB$.

    If $\angle ADP = \angle CDP = 2x^\circ$, $\angle BAP = (x+5)^\circ$, and $\angle BPC = (10x-5)^\circ$, what is the value of $x$?

    ![](../../../assets/cemc/problem-solving/8f5a2383-problem10.svg)

This problem looks like a pretty standard angle chasing problem, but the variables in the given information make this a little bit different. Still, it's best just to go with it, and see what happens. Our strategy—add angles to the diagram until we can write down an equation. Perhaps this equation might come from the sum of the angles in a triangle, or along a straight line, or around a point.

## Narrated solution

Since $\triangle ADP$ is isosceles and $\angle ADP = 2x^\circ$,

$$
\begin{align*} \angle DAP = \angle DPA& = \tfrac{1}{2}(180^\circ-2x^\circ)\\ & = 90^\circ - x^\circ \end{align*}
$$

Similarly, since $\triangle CDP$ is isosceles and $\angle CDP = 2x^\circ$,

$$
\angle DCP = \angle DPC = 90^\circ - x^\circ
$$

![](../../../assets/cemc/problem-solving/49fa5fb8-problem10-3.svg)

Since $\triangle BAP$ is isosceles and $\angle BAP = (x+5)^\circ$, we use the same approach and see that

$$
\begin{align*} \angle BPA &= \tfrac{1}{2}(180^\circ-(x+5)^\circ) \\ & = \tfrac{1}{2}(175-x)^\circ \end{align*}
$$

![](../../../assets/cemc/problem-solving/655eb451-problem10-4.svg)

Now we have four angles around point $P$ that must add to $360^\circ$.

$$
\begin{align*} \angle DPC + \angle DPA + \angle BPA + \angle BPC &= 360^\circ \\ (90^\circ - x^\circ) + (90^\circ - x^\circ) + \tfrac{1}{2}(175-x)^\circ + (10x-5)^\circ &= 360^\circ\\ \end{align*}
$$

Removing degrees signs, multiplying the equation by $2$, collecting like terms, and then solving we get

$$
\begin{align*} (90 - x) + (90 - x) + \tfrac{1}{2}(175-x) + (10x-5) &= 360 \\ (180 - 2x) + (180 - 2x) + (175-x) + (20x-10) &= 720 \\ 15x+525 &= 720 \\ 15x &= 195 \\ x &= 13 \end{align*}
$$

Therefore, $x = 13$. $\square$

!!! info ""

    **Problem 11**

    In the addition of the three-digit numbers shown, the letters $A$, $B$, $C$, $D$, and $E$ each represent a single digit.

    $$
    \begin{array}{c c c c} &A&B&E\\ &A&C&E\\ +&A&D&E\\ \hline 2&0&1&7\\[-1mm] \end{array}
    $$

    What is the value of $A+B+C+D+E$?

Note: We're not necessarily going to say each of the digits have to be different.

With alphanumeric problems, usually starting from the far left or from the far right is the best thing to do. Try to deduce the value of one letter to start, and then see where this leads.

Can you solve this without trial and error? Try this.

## Narrated solution

Before we walk through a solution, I'll give you a hint.

!!! info ""

    **Hint:** Can you determine the value of $E$?

The sum in the units column is $E+E+E=3E$.

Since $E$ is a single digit, and $3E$ ends in a $7$—that's the units digit of the sum—then the only possibility is $E=9$. In fact, the units digit of $3E$ is different for every choice of $E$.

Then $3E=3\times 9=27$, and thus $2$ is carried to the tens column.

The sum in the tens column becomes $2+B+C+D$.

The sum in the hundreds column is $A+A+A=3A$ plus any carry from the tens column.

Thus, $3A$ plus the carry from the tens column is equal to $20$.

This means that the carry from the tens column must be actually equal to $2$.

Why is this? Well, $20$ is two more than a multiple of three, and the carry can't be any larger than $2$ when adding three single digits.

Since the carry is $2$, then $A=6$.

Since the carry from the tens column is $2$, then the sum of the tens column, $2+B+C+D$, must equal $21$. (The $2$ in $21$ is the carry to the hundreds column, and the $1$ is the tens digit of the total sum.)

$$
\begin{align*} 2+B+C+D&=21\\ B+C+D&=19 \end{align*}
$$

Since $A=6$ and $E=9$, then the sum of the five variables is

$$
\begin{align*} A+B+C+D+E&=6+19+9\\ &=34\qquad\qquad\square \end{align*}
$$

We don't actually know the values of $B$, $C$, and $D$, but we do know that their sum is $19$.

Although there are many possibilities, an example with $B=2$, $C=8$, and $D=9$ is shown.

$$
\begin{array} {c c c c} &6&2&9 \\ &6&8&9 \\ +&6&9&9 \\ \hline 2&0&1&7 \end{array}
$$

I wonder how many possibilities there are, actually. In this problem, we didn't need to know many special mathematical things. We used logic and a reasonable order of attack.

## Written solution

See the side navigation for a formal written solution to Problem 11.

!!! info ""

    **Problem 12**

    Determine all real values of $x$ such that

    $$
    \log_{5x+9} (x^2 + 6x + 9) + \log_{x+3} (5x^2 + 24x + 27) = 4
    $$

This problem is both standard and nonstandard. It's a problem that involves logs, pretty standard, but variables are used in the bases as well as in the arguments. So we need more knowledge here.

Short of running for the hills, there is really only one possible first step here—trying a change of base. Our strategy overall will be to use the log laws in a reasonable order to turn this equation into a form that is more standard, whatever this will be when we get there.

## Narrated solution

The following equations are equivalent:

From the first expression to the second expression, we use the change of base formula. This is really the only sensible thing to do.

$$
\log_{5x+9} (x^2 + 6x + 9) + \log_{x+3} (5x^2 + 24x + 27) = \dfrac{\log(x^2 + 6x + 9)}{\log(5x+9)} + \dfrac{\log(5x^2 + 24x + 27)}{\log(x+3)}
$$

In the next step, we factor the quadratic equation inside the arguments of the logs in the numerators. (Note $x^2 + 6x + 9 = (x+3)^2$and $5x^2 + 24x + 27 = (5x+9)(x+3)$.)

Factoring makes sense somehow to be able to make things work. It's not totally obvious that this is the best thing to do here. But once we do it, things start to unravel. We see $\log(x+3)$ and $\log(5x+9)$ everywhere. Besides, it's almost never a bad idea to factor a quadratic that can be factored, just in case.

$$
\frac{\log(x^2 + 6x + 9)}{\log(5x+9)} + \frac{\log(5x^2 + 24x + 27)}{\log(x+3)} = \frac{\log((x+3)^2)}{\log(5x+9)} + \frac{\log((5x+9)(x+3))}{\log(x+3)}
$$

In the next step, in the numerator of each fraction, we use a different log law. We use a log law involving exponents and the log of a product.

$$
\frac{\log((x+3)^2)}{\log(5x+9)} + \frac{\log((5x+9)(x+3))}{\log(x+3)} = \frac{2\log(x+3)}{\log(5x+9)} + \frac{\log(5x+9)+\log(x+3)}{\log(x+3)}
$$

Then we rearrange a bit and look to see what we have.

$$
\frac{2\log(x+3)}{\log(5x+9)} + \frac{\log(5x+9)+\log(x+3)}{\log(x+3)} = 2\left(\frac{\log(x+3)}{\log(5x+9)}\right) + \frac{\log(5x+9)}{\log(x+3)}+\dfrac{\log(x+3)}{\log(x+3)}
$$

Notice that in the last equation, the second fraction is the reciprocal of the first fraction and the final fraction is just $1$. And remember that all of that equals $4$.

At this point, making a substitution, while again not obvious, will clean things up a whole lot.

Making the substitution $t = \dfrac{\log(x+3)}{\log(5x+9)}$, we obtain

$$
2t + \dfrac{1}{t} + 1 = 4
$$

Multiplying through by $t$, rearranging, and then factoring, we obtain

$$
\begin{align*} 2t^2 + 1 + t &= 4t \\ 2t^2 - 3t + 1 &= 0 \\ (2t-1)(t-1) &= 0 \end{align*}
$$

Therefore, $t$, which was an expression in terms of $x$, equals $1$ or $\frac{1}{2}$.

So far, there are two tricky steps: the factoring and the substitution. Yes, the algebra is messy, but the actual steps themselves make a little bit of sense.

Let's now solve for $x$ by back-substituting.

If $\dfrac{\log(x+3)}{\log(5x+9)} = 1$,

$$
\begin{align*} \log(x+3) &=\log(5x+9) \\ x+3&=5x+9 \\ 4x&=-6 \\ x&=-\frac{3}{2} \end{align*}
$$

If $\dfrac{\log(x+3)}{\log(5x+9)} = \dfrac{1}{2}$,

$$
\begin{align*} 2\log(x+3) &=\log(5x+9) \\ \log((x+3)^2) &=\log(5x+9) & \text{reverse of exponent log law} \\ (x+3)^2&=5x+9 \\ x^2+6x+9 &= 5x+9 \\ x^2+x &= 0 \\ x(x+1) &= 0 \\ x=0 \qquad \text{or} &\qquad x=-1 \end{align*}
$$

Therefore, there appear to be three possible values for $x$: $x=0$, $x=-1$, and $x=-\frac{3}{2}$.

Of course, in any log question, we should always go back and substitute these into the original equation to make sure that they work.

When $x=0$ or $x=-1$this substitution is relatively straightforward and gives us the answer that we need:

<!-- -->

-   If $x=0$, the left side of the original equation is $\log_9 9+\log_3 27 = 1 + 3 = 4$.
-   If $x=-1$, the left side of the original equation is $\log_4 4+\log_2 8 = 1 + 3 = 4$.

When $x=-\frac{3}{2}$, this is a little bit trickier. Notice when $x=-\frac{3}{2}$, $x+3=\frac{3}{2}$ and $5x+9=\frac{3}{2}$ also. Therefore, the left side of the original equation becomes $\log_{3/2} (9/4) + \log_{3/2} (9/4)$. Since $\frac{9}{4}$ is $\left(\frac{3}{2}\right)^2$, then this is$= 2 + 2 = 4$. Here you really have to use the definition of the log and think this through properly.

So all three values of $x$ actually work. Therefore, the solutions are $x=0,-1,-\frac{3}{2}$. $\square$

Now, is this problem really a just-do-it problem? Well, sort of. You have to be clever, but these are really good techniques to know. And practice with log problems makes this not easy, but it does make it more accessible.
