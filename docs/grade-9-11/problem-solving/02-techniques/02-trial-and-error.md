---
title: "Trial and error"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1039"
course: "Problem Solving and Mathematical Discovery"
---

# Trial and error

## Written solutions — Problem 7

!!! info ""

    **Problem 7**

    Three pumpkins are weighed two at a time in all possible ways. The masses of the pairs of pumpkins are $12$ kg, $13$ kg, and $15$ kg. What is the mass of the lightest pumpkin?

??? success "Solution"

    In kilograms, let the masses of the $3$ pumpkins in increasing order be $A$, $B$, and $C$.

    The lightest combined mass, $12$ kg, must come from weighing the two lightest pumpkins.

    That is, $A+B=12$.

    The heaviest combined mass, $15$ kg, must come from weighing the two heaviest pumpkins.

    That is, $B+C=15$.

    Then the third given mass, $13$ kg, is the combined mass of the lightest and heaviest pumpkins.

    That is, $A+C=13$.

    Since $A+B=12$ and $A+C=13$, then $C$ is one more than $B$.

    Since $B+C=15$ and $C$ is one more than $B$, then $B=7$ and $C=8$.

    Since $A+B=12$, then $A+7=12$ or $A=5$.

    When $A=5$, $B=7$, and $C=8$, the masses of the pairs of pumpkins are $12$ kg, $13$ kg, and $15$ kg, as was given.

    Therefore, the mass of the lightest pumpkin is $5$ kg. $\square$

The first approach that we will look at is trial and error. Trial and error is sometimes a good place to start, but rarely a good place to end. Sometimes it will give us a sense of what's going on, but it has major limitations.

Trial and error can be more useful in multiple-choice rather than full solution problems. It might get us to an answer but won't normally get us to a solution.

Trial and error works when we're asked to find an answer but rarely when we're asked to find all answers. Now when you see the phrase “find all” or “determine all,” this always implies “and justify why there are no more.” Trial and error rarely can do this for us.

Trial and error is rarely helpful when the answers are not small integers. We're unlikely to try $4 + \sqrt[3]{2}$ by trial and error.

Trial and error requires thinking and adjusting. I like the expression trial and error better than the expression guess and check, which to me implies no course correction along the way.

For some people, trial and error is their default problem-solving strategy, and they don't have a lot of other tools. Hopefully, over the next several lessons, we'll develop some more of those tools for ourselves.

!!! info ""

    **Problem 7**

    Three pumpkins are weighed two at a time in all possible ways. The masses of the pairs of pumpkins are $12$ kg, $13$ kg, and $15$ kg. What is the mass of the lightest pumpkin?

## Try playing

Take some time to try this problem by trial and error.

Then, take some time to try to solve the problem in a non trial and error way.

Is there more than one solution?

## Rough work

There are good and bad ways to do this by trial and error.

### Bad way

Could the masses of the three pumpkins be $4$ kg, $6$ kg, and $10$ kg?\
**No.** The pairwise sums are $10$ kg, $14$ kg, and $16$ kg. We don't get any of the three desired totals.

Could the masses of the three pumpkins be $1$ kg, $7$ kg, and $14$ kg?\
**No.** We only get one of the three totals.

### Better way

If we keep iterating like this without thinking, it's unlikely to help. One way to try to cut down our trial and error a little bit is to try to think about the least number of open variables as possible.

What if the mass of the lightest pumpkin was $2$ kg?

<!-- -->

-   Another pumpkin could have mass $10$ kg to give us a total of $12$ kg.
-   Another could have mass $11$ kg to give a total of $13$ kg.
-   But $10$ kg and $11$ kg don't give us $15$ kg together.

Here, we chose one mass, and that allowed us to think a little bit to determine two others.

Well, how should we adjust? If we make the $2$ kg pumpkins smaller, then the other two masses get larger, and that makes their total even larger. So let's try making the $2$ kilograms larger.

Let's try $4$ kg.

<!-- -->

-   This gives $8$ kg and $9$ kg for the second and third pumpkins.
-   The sum of these masses is $17$ kg, which is still too big, but not by too much.

So, try $5$ kg.

<!-- -->

-   The second and third pumpkins have masses $7$ kg and $8$ kg, whose combined mass is $15$ kg.

Therefore, the mass of the lightest pumpkin could be $5$ kg.

### Questions

Is this the only answer?

We don't really know. This method doesn't tell us.

Would our method work if the answers were uglier?

No, that wouldn't work either. So let's try to do this systematically.

## Narrated solution

### Solution 1

In kilograms, let the masses of the three pumpkins in increasing order be $A$, $B$, and $C$.

Can you reason through which pumpkins give which combined masses? Can you also reason through why all of the masses must be different?

The lightest combined mass, $12$ kg, must come from weighing the two lightest pumpkins.

That is, $A+B=12$.

The heaviest combined mass, $15$ kg, must come from weighing the two heaviest pumpkins.

That is, $B+C=15$.

Then the third given mass, the one in between, $13$ kg, is the combined mass of the lightest and heaviest pumpkins.

That is, $A+C=13$.

Think about this reasoning here. This idea of using inequalities is very important.

Since $A+B=12$ and $A+C=13$, then $C$ must be one more than $B$. Look at these two equations and compare them.

Since $B+C=15$ and $C$ is one more than $B$, then $B=7$ and $C=8$. Here we're solving a system of equations without resorting to elimination or substitution.

Since $A+B=12$, then $A+7=12$, or $A=5$.

When $A=5$, $B=7$, and $C=8$, the masses of the pairs of pumpkins are $12$ kg, $13$ kg, and $15$ kg as we were given.

Therefore, the mass of the lightest pumpkin is $5$ kg.

Aside from giving us the answer to the question, this analysis also shows that this is the only possible answer.

## Illustrated solution

### Solution 2

Here's a second solution that doesn't explicitly use algebra.

Imagine that we had two copies of each of the pumpkins.

We know that one light pumpkin and one medium pumpkin have a combined mass of $12$ kilograms.

We know that one light pumpkin and one heavy pumpkin have a combined mass of $13$ kilograms.

(I'm beginning to feel like this must have something to do with *Goldilocks* *and* *the* *Three* *Bears.)*

![](../../../assets/cemc/problem-solving/3c5d11c9-pumpkins-03.svg)

Combining these on one scale, we get two light pumpkins, one medium pumpkin, and one heavy pumpkin having a total mass of $12 \text{ kg} + 13 \text{ kg} = 25 \text{ kg}$.

![](../../../assets/cemc/problem-solving/3a4c3683-pumpkins-04.svg)

But one medium and one heavy pumpkin have a combined mass of $15$ kilograms.

If we remove these from the scale, we're left with two light pumpkins, and they have a combined total mass of $25 \text{ kg} -15 \text{ kg}$, which is $10$ kilograms.

![](../../../assets/cemc/problem-solving/c614f306-pumpkins-06.svg)

And so one light pumpkin has a mass of $5$ kg.

## Written solutions

See the side navigation for more formal written solutions to Problem 7.

!!! info ""

    **Problem 8**

    Determine a pair of positive integers $(x,y)$ with $x \leq 5$ for which $x^2 - 2y^2 = 1$.

## Rough work and solution

Let's do some rough work, and then write up a solution. We could start by trying individual pairs, but this would end up being a little bit more guess and check.

### Rough work

Let's try to be a bit more systematic by trying values for $x$ or for $y$, and trying to solve for the other variable given a fixed first variable.

If $x=1$, then

$$
\begin{align*} 1-2y^2 &= 1\\ 2y^2 &= 0 \end{align*}
$$

which does not give any positive integer solutions. Remember, $0$ is not a positive integer.

If $x=2$,

$$
\begin{align*} 4-2y^2 &= 1\\ 2y^2 &= 3 \end{align*}
$$

which does not give any positive integer solutions either.

If $x=3$,

$$
\begin{align*} 9-2y^2 &= 1\\ 2y^2 &= 8 \end{align*}
$$

which has $y=2$ as a solution.

We could actually stop here since we were asked to find one pair. However, we are curious people, and so we'll keep going.

If $x=4$,

$$
\begin{align*} 16-2y^2 &= 1\\ 2y^2 &= 15 \end{align*}
$$

which does not give any positive integer solutions.

If $x=5$,

$$
\begin{align*} 25-2y^2 &= 1\\ 2y^2 &= 24 \end{align*}
$$

which does not give any positive integer solutions.

We've actually now done this exhaustively. It's even a little bit better than trial and error in some ways. Now, let's write up what a solution would look like.

??? success "Solution"

    If $(x,y)=(3,2)$,

    $$
    \begin{align*} x^2 - 2y^2 &=3^2-2(2^2)\\ &= 9-8 \\ &=1 \end{align*}
    $$

    $\square$

    That was a short solution. Notice that our solution doesn't say how we got the pair, $(x, y)$, because we weren't asked to say that. It does look a little bit like we've pulled a rabbit out of a hat, but it does what we need to.

    We also showed, in our rough work above, that this is the only solution that obeys the given restrictions, but we didn't need this either, and so we didn't include this part in our write-up. Now, this worked reasonably well because we were asked to find one solution only, and the numbers were quite small. Thus, trial and error did work.

## Variations on Problem 8

The following two variations would be more problematic for trial and error.

!!! info ""

    Problem 8′

    Determine a pair of positive integers $(x,y)$ with $x \geq 100$ for which $x^2 - 2y^2 = 1$.

!!! info ""

    Problem 8′′

    Determine a pair of positive integers $(x,y)$ for which $x^2 - 13y^2 = 1$.

In Problem 8′, the **first** such solution, the one with the smallest $x$, has $x=577$.

If you started with $x=100$ and worked from there by hand, it probably is not going to be a great method. Now, a little bit of full disclosure—I was slightly mean here, since $x=99$ is actually a solution. So I asked you to start at $100$, just for fun.

One way to come up with this solution would be to use a spreadsheet, or such a tool, to create a table like the following:

| $x$ | $\sqrt{\dfrac{x^2-1}{2}}$ |
| --- | --- |
| $100$ |   |
| $101$ |   |
| $102$ |   |
| $\vdots$ |   |

We could create a table, starting with $x = 100, 101, 102, \ldots$ in the first column, and then calculate the corresponding values of$\displaystyle \sqrt{\frac{x^2-1}{2}}$ to try to find integers. In Excel, or something like that, we create a formula, fill it down, and look for integer values in the second column.

In Problem 8′′, the **first** solution, the one with the smallest value of $x$, is $(x,y)=(649,180)$. Again, we'd be pretty unlikely to get this by trial and error. Luckily, this kind of problem has neat ways of solving them—we won't look at these here, but there are neat ways to do this.

!!! info ""

    **Problem 9**

    Find all real solutions $(x,y)$ to $5x^2 - 2xy + 2y^2 - 2x - 2y + 1 = 0$.

Here's one more example where trial and error is a tempting but not very helpful approach. Among other things, it might be a tempting approach since it's not obvious what else we could try.

Here the key phrase find all suggests a trial and error won't give us a full solution. Also, real solutions could be problematic. The solutions might, of course, be integers. But we can't just argue that there are no more integer solutions and be done with the problem. That being said, let's try a bit and see what happens.

## Rough work

Again, trying pairs is probably a bad idea. Let's try some small values of $x$ and see if the resulting equation in $y$, the $x$'s will be gone, has a real solution.

If $x=0$, the equation becomes

$$
2y^2 - 2y + 1 = 0
$$

The discriminant of this quadratic equation is

$$
\begin{align*} \Delta & = (-2)^2 - 4(2)(1) \\ & = -4 \\ & \lt 0 \end{align*}
$$

and so this quadratic equation has no real roots. Since $x=0$doesn't work, this means that there is no pair $(x,y)$ that is a solution with $x=0$.

If $x=1$, the equation becomes

$$
2y^2 - 4y + 4 = 0
$$

The discriminant here is

$$
\begin{align*} \Delta & = (-4)^2 - 4(2)(4) \\ & = -16 \\ & \lt 0 \end{align*}
$$

and so this quadratic equation has no real roots. Again, no solutions.

The same thing happens when $x=-1$, $x=2$, and $x=-2$. In each case, the resulting quadratic equation has a negative discriminant.

Specifically,

<!-- -->

-   If $x=-1$, the equation becomes

    $$
    2y^2 + 8 = 0
    $$

    which has no real solutions.

-   If $x=2$, the equation becomes

    $$
    2y^2 -6y + 17 = 0
    $$

    and the discriminant is again negative.

-   If $x=-2$, the equation becomes

    $$
    2y^2 +2y + 25 = 0
    $$

    which has no real solutions.

So trial and error isn't really leading anywhere. Does this mean that there are no solutions to the problem?

## Narrated solution

Rather than taking away all of your fun, let me try giving you a couple of hints, one at a time.

!!! info ""

    **Hint 1:** Try writing as a quadratic equation in $x$. Some or all of the coefficients will be in terms of $y$.

Does this help? Try it. If you get this, think about how you might proceed once you've done this.

!!! info ""

    **Hint 2:** Try solving for $x$ in terms of $y$ using the quadratic formula.

No, really, I do want you to try this.

Here is a solution.

We write the equation as $5x^2 - x(2y+2) + (2y^2-2y+1) = 0$. Note that the coefficient of $x$ is $-2y-2$ and the constant term in this quadratic in $x$ is $2y^2-2y+1$.

Using the quadratic formula, we can solve for $x$ in terms of $y$.

Is solving for $x$ in terms of $y$ using the quadratic formula actually legitimate? Yes, it is. We can justify this by starting with this quadratic equation in $x$ and completing the square.

$$
\begin{align*} x &= \frac{(2y+2) \pm \sqrt{(2y+2)^2 - 4(5)(2y^2-2y+1)}}{2(5)} \\ &= \frac{2y+2 \pm \sqrt{4y^2+8y+4-40y^2+40y-20}}{10} \\ &= \frac{2y+2 \pm \sqrt{-36y^2 + 48y - 16}}{10} \\ &= \frac{y+1 \pm \sqrt{-(9y^2 -12y +4)}}{5} \\ &= \frac{y+1 \pm \sqrt{-(3y-2)^2}}{5} \end{align*}
$$

For $x$ to be real, we need the discriminant, the part under the square root, to be greater than or equal to zero, or $-(3y-2)^2 \geq 0$. But, from algebraic laws, $-(3y-2)^2 \leq 0$ because it's the negative of a square of a real number.

For this quantity to be both greater than or equal to zero and less than or equal to zero, it must equal zero. This means that $3y-2=0$, or $y = \dfrac{2}{3}$. Substituting back into the formula for $x$, we obtain $x = \dfrac{\frac{2}{3}+1\pm 0}{5} = \dfrac{1}{3}$.

Thus, $(x,y) = \left(\frac{1}{3},\frac{2}{3}\right)$ is the only solution.

Ha, you might say, I was just about to try $x = \frac{1}{3}$. I would have gotten it by trial and error. You might also say, well, I found it by trial and error, and there is only one solution, so I'd be done. Well, you would have found the solution, but would you have shown that there were no more solutions? Definitely not.
