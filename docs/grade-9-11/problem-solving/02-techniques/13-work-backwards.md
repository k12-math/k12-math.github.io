---
title: "Work backwards"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1046"
course: "Problem Solving and Mathematical Discovery"
---

# Work backwards

## Written solutions — Problem 60

!!! info ""

    **Problem 60**

    Angie has a jar that contains 2 red marbles, 2 blue marbles, and no other marbles. She randomly draws 2 marbles from the jar. If the marbles are the same colour, she discards one and puts the other back into the jar. If the marbles are different colours, she discards the red marble and puts the blue marble back into the jar. She repeats this process a total of three times. What is the probability that the remaining marble is red?

### Solution 1

Let the letter $R$ represent a red marble, and the letter $B$ represent a blue marble.

On her first draw, Angie may draw $RR$, $RB$, or $BB$.

#### Case 1: Angie draws $RR$ or $RB$ on her first draw

If Angie draws $RR$ or $RB$ on her first draw, then she discards the $R$ and the three remaining marbles in the jar are $RBB$.

On her second draw, Angie may draw $RB$ or $BB$.

If she draws $RB$, then she discards the $R$ and the two remaining marbles in the jar are $BB$.

Since there are no red marbles remaining, it is not possible for the final marble to be red in this case.

If on her second draw Angie instead draws $BB$, then she discards a $B$ and the two remaining marbles in the jar are $RB$.

When these are both drawn on her third draw, the $R$ is discarded and the final marble is blue.

Again in this case it is not possible for the final marble to be red.

Thus, if Angie draws $RR$ or $RB$ on her first draw, the probability that the final marble is red is zero.

#### Case 2: Angie draws $BB$ on her first draw

If Angie draws $BB$ on her first draw, then she discards a $B$ and the three remaining marbles in the jar are $RRB$.

On her second draw, Angie may draw $RR$ or $RB$.

If she draws $RR$ or $RB$, then she discards one $R$ and the two remaining marbles in the jar are $RB$.

When these are both drawn on her third draw, the $R$ is discarded and the final marble is blue.

In this case it is not possible for the final marble to be red.

Thus, if Angie draws $BB$ on her first draw, the probability that the final marble is red is zero.

Therefore, under the given conditions of drawing and discarding marbles, the probability that Angie's last remaining marble is red is zero. $\square$

### Solution 2

Let the letter $R$ represent a red marble, and the letter $B$ represent a blue marble.

If the final remaining marble is $R$, then the last two marbles must include at least one $R$.

That is, the last two marbles must be $RB$ or $RR$.

If the last two marbles are $RB$, then when they are drawn from the jar, the $R$ is discarded and the $B$ would remain.

Thus it is not possible for the final marble to be $R$ if the final two marbles are $RB$.

So the final remaining marble is $R$ only if the final two marbles are $RR$.

If the final two marbles are $RR$, then the last three marbles are $BRR$ (since there are only two $R$s in the jar at the beginning).

However, if the final three marbles are $BRR$, then when Angie draws two of these marbles from the jar, at least one of the marbles must be $R$ and therefore one $R$ will be discarded leaving $BR$ as the final two marbles in the jar.

That is, it is not possible for the final two marbles in the jar to be $RR$.

The only possibility that the final remaining marble is $R$ occurs when the final two marbles are $RR$, but this is not possible.

Therefore, under the given conditions of drawing and discarding marbles, the probability that Angie's last remaining marble is red is zero. $\square$

We have three problem solving techniques remaining before we conclude this part of the course. These three techniques are very much connected to each other. Of course, we could always keep going deeper, and deeper, and deeper into problem solving techniques, but at a certain point, we have to draw the line, and keep moving on. As you can probably tell by now, I like problems that are easy to state, and easy to understand, that require some solid mathematical thinking, and that point us towards big ideas.

!!! info ""

    **Problem 58**

    A square array of dots with $10$ rows and $10$ columns is given. Each dot is coloured either blue or red. Whenever two dots of the same colour are adjacent in the same row or column, they are joined by a line segment of the same colour as the dots. If they are adjacent but of different colours, they are then joined by a green line segment. In total, there are $52$ red dots. There are $2$ red dots at corners, with an additional $16$ red dots on the edges of the array. The remainder of the red dots are inside the array. There are $98$ green line segments. How many blue line segments are there?

This problem, though not directly connected to the work backwards technique, is connected to this set of techniques.

One of my favorite things about this problem: there's lots of information about red things, and we're asked of blue things instead. Well, when we're not sure what to do, let's try something.

## Strategies

Drawing a diagram seems like a good idea, but drawing a $10 \times 10$ grid doesn't seem like such a good idea. So let's draw a $4 \times 4$ grid of dots, coloring each dot red or blue, as shown.

![Row 1: red, blue, red, red; row 2: blue, blue, blue, blue; row 3: red, blue, red, blue; row 4: blue, blue, blue, red.](../../../assets/cemc/problem-solving/bcd493ac-problem58-1.svg)

**Image Description:** The colours of the dots are as follows: **row 1**—red, blue, red, red; **row 2**—blue, blue, blue, red; **row 3**—red, blue, red, blue; **row 4**—blue, blue, blue, red.

Hey, we're trying a simpler problem here. Once we've drawn this grid of dots, then let's draw in the line segments.

![](../../../assets/cemc/problem-solving/c1ab3967-problem58-2.svg)

**Image Description:** The colours of the lines are as follows: **row 1**—green, green, red; **row 2**—blue, blue, green; **row 3**—green, green, green; **row 4**—blue, blue, green; **column 1**—green, green, green; **column 2**—blue, blue, blue; **column 3**—green, green, green; **column 4**—red, green, green.

Take some time to see if you can connect the positions, and numbers of red, and blue dots to the number of segments of various colors.

Let's walk through this.

**Question:** How many line segments did we draw? Can you extend this to the $10 \times 10$ grid?

**Answer:** We drew three line segments in each horizontal row, and there were four horizontal rows. We drew three line segments in each vertical column, and there were four vertical columns. So in total, we drew $3 (4)$ $+$ $3(4)$ $=$ $24$ line segments.

**Question:** How are the corner dots, edge dots, and interior dots different in terms of number of line segments?

**Answer:** There are $2$ line segments that meet at each corner dot, $3$ that meet at each edge dot, and $4$ that meet at each interior dot.

**Question:** How many red dots are at the corners, on the edges, and in the interior?

**Answer:** $3$, $3$, and $1$ respectively. Can you connect the dots (pun partially intended) between these pieces of information?

## Narrated solution

Now let's go back to the $10 \times 10$ grid.

There are $9$ line segments in each row and in each column.

**So the total number of line segments are** $9 (10) + 9 (10) = 180$ (since there are $10$ columns and $10$ rows of line segments).

Since each segment has two ends, the line segments have a total of $360$ **line-ends**.

Let $B$ be the number of blue segments and $R$ the number of red segments.

Since there are $98$ green line segments, $B + R + 98 = 180$ or $B+R=82$.

Coming out of a red dot, there can only be a green line segment or a red line segment.

We'll count the **total number** of **line-ends** at red dots. Notice that in this total, the green segments are counted once and the red segments twice, as the red segments have both ends at red dots and the green segments have only one end at red dots.

From each corner dot, there are $2$ line-ends; from an edge dot (that's not at a corner), there are $3$ line-ends; and from an interior dot, there are $4$ line-ends.

So the **total number of line-ends at red dots** is

$$
2 (2) + 3 (16) + 4 (34) = 188
$$

Now, where did all of this come from?

<!-- -->

-   $2 \times 2$: There are $2$ red corner dots and $2$ line segments coming out of each.
-   $3 \times 16$: There are $16$ edge red dots and $3$ line segments coming out of each
-   $4 \times 34$: There are $52$ red dots in total and we take off the two red corner dots and the $16$ edge dots. That leaves us with $34$ interior red dots and $4$ line segments coming out of each. That gives $188$. We're doing some accounting here.

Thus, since $98$ line-ends at red dots are accounted for by green segments (one red line-end per segment), the remaining $188 - 98 = 90$ line-ends at red dots are accounted for by red segments.

Since each red segment has two line ends, then there must be $45$ red line segments. So, $R=45$.

Since $B+R=82$,

$$
\begin{align*} B&=82-R \\ &=37 \qquad \Box \end{align*}
$$

## Follow-up questions

<!-- -->

1.  Can you reproduce this argument for the smaller simpler example that we tried?
2.  Can we actually draw a $10 \times 10$ grid with these properties?\
    It turns out that, yes, we can. Feel free to try this.
3.  Can you change this problem somewhat (different size, different numbers, three-dimensional maybe, hmm.)?

No matter how you change the distribution of dots in the problem, you'll note that there is a property that doesn't change as the distribution of dots changes. The number of lines ends doesn't change.

This is an example of a problem that contains an invariant. Finding an invariant is one of the final three techniques we'll look at in this part of the course. These final three techniques are somewhat connected: work backwards, think inductively, and find an invariant. I think about these a bit like back crawl, front crawl, and tread water.

Let's start with work backwards.

Working backwards can mean trying to “reverse engineer” a future scenario by starting with the scenario and trying to either

<!-- -->

-   logically deduce the steps that led to it, or
-   make an educated guess as to what steps could have led to it.

Sometimes the reverse process is not equivalent to the forwards process, and our solution has to be the reverse steps written in reverse order. Hmm. Reverse steps written in reverse order? That means forwards, I think.

We have seen at least one example of this already: Problem 18, where we came up with a winning strategy in a game question by starting with the final scenario and working backwards from this.

!!! info ""

    **Problem 59**

    Triangle $ABC$ begins with vertices $A(6,9)$, $B(0,0)$, and $C(10,0)$, as shown.

    ![](../../../assets/cemc/problem-solving/a2e6d10c-problem59.svg)

    Faisal and Geoff play a game using $\triangle ABC$. Faisal always goes first. On each turn, a player can move vertex $A$ one unit, either to the left or down. The $x$- and $y$-coordinates of $A$ cannot be made negative. The person who makes the area of $\triangle ABC$ equal to $25$ wins the game.

    There is a winning strategy for one of these players; that is, by following the rules in a certain way, he can win the game every time no matter how the other player plays.

    Which one of the two players has a winning strategy? Describe a winning strategy for this player.

Speaking of game problems. Game problems are often well-suited a to work-backwards approach because there is an end goal (i.e., a winning position) to aim for.

What is that winning position here? Well, an area of $25$. Can we somehow convert that kind of abstract idea into something more concrete? Let's explore.

## Explore the problem

What is the area of $\triangle ABC$ before the first move in the game is made?

We know that has horizontal base of length $10$ and height of length $5$, which makes its area $\frac{1}{2}(10)(9)=45$.

![](../../../assets/cemc/problem-solving/396e6dc4-problem59-2.svg)

What positions for point $A$ would make the area of $\triangle ABC$ equal to $25$?

Since the base always has length $10$, for the area to be $25$ the height has to be $5$.

Thus, any point with $y$-coordinate $5$ is a winning position.

![](../../../assets/cemc/problem-solving/6ba7420a-problem59-3.svg)

We can re-phrase the condition in the original problem as: “The person who makes the $y$-coordinate of $A$ equal to $5$ wins the game.” This new rephrased condition is, actually, much easier to handle.

## A simpler problem

Before trying to solve the full problem, let's try something simpler.

Suppose that $A$ is at $(2,7)$ and it is Faisal's turn.

How can Geoff win the game?

From the point $(2,7)$ it's not hard to work forwards and examine all of the scenarios. Let's work systematically.

### Rough work

Here is some rough work. Faizal can move the point $A$ down one unit, to the point $(2,6)$. Or, he can move the point $A$ left one unit, to the point $(1,7)$.

If Faizal moves the point $A$ to the point $(2,6)$, then on the next turn, Geoff can move the point $A$ down one more unit to the point $(2,5)$, and win the game, since the $y$-coordinate would be $5$.

If Faizal moves the point $A$ one unit left, to the point $(1,7)$, then on the next turn Geoff can move the point $A$ one more unit left, to the point $(0,7)$. From the point $(1,7)$, Geoff would not choose to move the point $A$ down one unit, to the point $(1,6)$, since then Faizal could win on his next move.

So once Geoff has moved the point $A$ to the point $(0,7)$ Faizal is forced to move the point $A$ down one unit, to the point $(0,6)$, since moving $A$ left would make the $x$-coordinate negative, which is not permitted.

This is important here. The $y$-axis is a barrier that prevents points from being moved to the left, forever. Somehow this is going to be important in the general situation.

On the next move then, Geoff can move the point $A$ down one more unit, to the point $(0,5)$, which has a $y$-coordinate of $5$, and win the game.

Through this analysis, we have shown that, for all possible moves that Faizal can make, Geoff can always win the game starting from the point $(2,7)$. This work should help us to get a sense of the problem.

Try now finding an unsuspecting friend, and playing the game a few times. A good way to figure out who has a winning strategy, is to start at the end and work backwards.

## Problem 59: Rough work

Here's some rough work to try to figure this out.

**Question:** Which player should have a winning strategy?

Let's call the players X and Y.

If X is the first to move to a point of the form $(a,6)$, then Y will move to the point $(a,5)$ and win.

That means that neither player wants to be the one to move to a point of the form $(a,6)$.

**Question:** How can a player be forced to move to $(a,6)$?

Well, let's work backwards.

X is forced to move to $(a,6)$ only if X cannot move left, so X must be moving from $(0,7)$, so Y must have moved to the point$(0,7)$.

Thinking about this forwards: If Y moves to $(0,7)$, this means that X must move to $(0,6)$ and so Y moves to $(0,5)$ (which has a $y$-coordinate of $5$) and wins.

So Y wants to move to $(0,7)$.

Now, one player has to be the first to move to a point of the form $(b,7)$ (a point with $y$-coordinate of $7$).

**Question:** Do they want to move to a point $(b,7)$ where $b$ is even or odd?

Y, in fact, wants to move to a point of the form $(\text{even},7)$ because

<!-- -->

1.  X won't move down to $(a,6)$(we've seen this already), and
2.  it will take an even number of moves to get to $(0,7)$ from a point of the form $(\text{even},7)$.

And if Y is the one who moved to $(\text{even},7)$, Y will be making the second, fourth, and/or sixth moves from this point, and that will get Y to the point $(0,7)$ on an even-numbered move. So if Y moves to a point $(\text{even},7)$, then Y has a winning strategy.

Let's run this forwards again to check. From $(\text{even},7)$, X won't move to $(\text{something}, 6)$, so will move left. Eventually, Y can end up at $(0,7)$.

**Question:** How many moves will it take to get from $(6,9)$, the original starting point, to a point of the form $(\text{even},7)$?

There must be an even number of left moves (the difference in the $x$-coordinates is even) and an even number of down moves (the difference in the $y$-coordinates is even), so an even number of moves in total.

This means that Y wants to be making the even-numbered moves, in order to get to the point $(\text{even},7)$, and so Y wants to be going second.

This means that the second player (Geoff) should have a winning strategy.

## Summary

If Geoff moves to a point of the form $(\text{even},7)$, then Geoff is guaranteed to win.

Starting from $(6,9)$, if Faisal moves to a point of the form $(c,8)$, then Geoff should move to $(c,7)$.

Since Faisal goes first, then by counting the number of moves, $c$ will have to be even.

If Faisal tries to avoid moving to $(c,8)$, he will move left.

By copying Faisal's moves, Geoff can move the point $A$ to $(0,9)$, at which point Faisal has to move down and Geoff can copy and eventually get to the point $(0,5)$.

Therefore, Geoff has a winning strategy. $\square$

This really takes some thinking through. Here, working backwards allowed us to figure out what happens.

What do you think about the following?

### Simpler Summary

Geoff wins by not moving to a point with $y$-coordinate $6$.

This is certainly true. Is it complete? Can Geoff be guaranteed to always be able to follow this strategy?

!!! info ""

    **Problem 60**

    Angie has a jar that contains two red marbles, two blue marbles, and no other marbles. She randomly draws two marbles from the jar. If the marbles are the same colour, she discards one and puts the other back into the jar. If the marbles are different colours, she discards the red marble and puts the blue marble back into the jar. She repeats this process a total of three times. What is the probability that the remaining marble is red?

## Narrated solution 1

A natural way to do this kind of problem is to draw, or talk through a tree diagram, and to work forwards.

Let R represent a red marble, and let B represent a blue marble.

The table, here, now summarizes the rules.

| Draws | Puts Back |
| --- | --- |
| RR | R |
| BB | B |
| RB | B |

### Case 1

**1st draw:** RR or RB

In this case, she discards the R, and the three remaining marbles in the jar, are R, B, B.

On her second draw, she must draw either R, B, or B, B.

If she draws R, B, then she discards the R, and the two remaining marbles in the jar are B, B. Since there are no red marbles remaining, it is not possible for the final marble to be red in this case.

If on her second draw, Angie instead draws B, B, then she discards a B, and the two remaining marbles in the jar are R, B. When these are both drawn on her third draw, the R is discarded, and the final marble is blue. Again, in this case, it is not possible for the final marble to be red.

Thus, if Angie draws R, R, or R, B on her first draw, the probability that the final marble is red is zero.

### Case 2

**1st draw:** BB

In this case, she discards a B, and the three remaining marbles in the jar are R, R, B.

On her second draw, Angie may draw R, R, or R, B.

If she draws one of these two, then she discards one R, and the remaining two marbles in the jar must be R, B no matter what.

When these are both drawn on her third draw the R is discarded, and the final marble is blue. In this case, it is again not possible for the final marble to be red.

Thus, if Angie draws B, B on her first draw, the probability that the final marble is red is zero.

Therefore, under the given conditions of drawing, and discarding marbles, Angie can never have a red marble left at the end.

Thus, the probability that the remaining marble is red is zero.

All of the information for the two cases can be summarized in the following tree diagram:

![](../../../assets/cemc/problem-solving/28653450-problem60-final.svg)

$\square$

You might notice that we haven't really addressed the probability part at all in this solution since the result could never happen, which means that the probability is 0.

## Narrated solution 2: Work backwards

Because we know the final position, there is an alternate solution. Let's work backwards.

Let R represent a red marble, and B represent a blue marble.

If the final remaining marble is R, then the last two marbles must have been RR, since this is the only way to be left with one red marble.

If the final two marbles are RR, then the last three marbles are BRR, since there were only two R's in the jar at the beginning.

However, if the final three marbles are BRR, then when Angie draws two of these marbles from the jar, at least one of the marbles must be R and therefore one R will be discarded, leaving BR as the remaining two marbles in the jar.

That is, it is not possible for the final two marbles in the jar to be RR.

The only possibility that the final remaining marble is R occurs when the final two marbles are RR, but this is not possible.

Therefore, under the given conditions of drawing and discarding marbles, the probability that Angie's last remaining marble is red is zero. $\square$

By working backwards here, we can make an argument rather than having to work systematically through possibilities.

## Written solutions

See the side navigation for more formal written solutions to Problem 60.

!!! info ""

    **Problem 61**

    In the country of Nohills, each pair of cities is connected by a straight (and flat) road. The chart shows the distances along the straight roads between some pairs of cities.

    |   | $P$ | $Q$ | $R$ | $S$ |
    | --- | --- | --- | --- | --- |
    | $P$ | $0$ | $25$ |   | $24$ |
    | $Q$ | $25$ | $0$ | $25$ | $7$ |
    | $R$ |   | $25$ | $0$ | $18$ |
    | $S$ | $24$ | $7$ | $18$ | $0$ |

    What is the distance along the straight road between city $P$ and city $R$?

Here is one last example of working backwards. Take a bit of time with this chart, and see if you can deduce anything about the locations of the various cities.

## Strategy

So how can we work backwards here? Scientists often talk about Occam's Razor. Paraphrasing, when there are multiple possible solutions, try the simplest one first.

Can we work backwards from the given data to figure out a possible (and hopefully the only possible) configuration of the points?

What would be the simplest kinds of configurations?

If you're not sure yet, take a minute to try looking at the points $Q$, $R$, and $S$.

Any progress?

Since $QR=QS+SR$( $25$ is indeed $7+18$), what must be true?

## Narrated solution

From the chart, we see that $QR=25$, $QS=7$, and $SR=18$.

Since $QR = QS+SR$ and $QR$ is the largest of these three lengths, then $S$ must be a point on line segment $QR$. (The points Q, S, and R lie in a straight line.) This gives the following configuration so far.

![Line segment QS of length 7 continues through line segment SR of length 18 to create line segment QR of length 25.](../../../assets/cemc/problem-solving/b07169f5-problem61-1.svg)

We have not yet used the fact that $PQ=25$, or that $PS=24$.

Note that $7^2 +24^2 = 49 + 576 = 625 = 25^2$, so $QS^2 +PS^2 = PQ^2$. How does this help? This is the converse of the Pythagorean Theorem. Yes, the Pythagorean Theorem does work in both directions.

Since these lengths satisfy the Pythagorean property, then the points $P$, $S$ and $Q$ form a triangle that is right-angled at $S$.

This gives an updated configuration.

![Line segments SP of length 24 and QP of length 25 are added to form right-angled triangle QSP.](../../../assets/cemc/problem-solving/a6e96dc4-problem61-2.svg)

We could have, in fact, drawn the point $P$ above $QR$, but we chose to draw it below $QR$.

Since $\angle PSQ = 90^\circ$, then $\angle PSR = 90^\circ$.

Therefore, $PR^2 = PS^2 + SR^2 = 24^2 + 18^2 = 576 + 324 = 900$.

Since $PR \gt 0$, then $PR = \sqrt{900}=30$.

Thus, the distance between cities $P$ and $R$ is $30$. $\square$

This ends our lesson on solving problems by working backwards.
