---
title: "Draw a useful diagram"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1034"
course: "Problem Solving and Mathematical Discovery"
---

# Draw a useful diagram

## Written solution — Problem 16

!!! info ""

    **Problem 16**

    Determine all values of $k$ for which the points $A(1,2)$, $B(11,2)$, and $C(k,6)$ form a right-angled triangle.

### Solution 1

$\triangle ABC$ is right-angled exactly when one of the following statements is true:

<!-- -->

-   $AB$ is perpendicular to $BC$, or
-   $AB$ is perpendicular to $AC$, or
-   $AC$ is perpendicular to $BC$.

Since $A(1,2)$ and $B(11,2)$ share a $y$-coordinate, then $AB$ is horizontal.

For $AB$ and $BC$ to be perpendicular, $BC$ must be vertical.

Thus, $B(11,2)$ and $C(k,6)$ must have the same $x$-coordinate, and so $k=11$.

For $AB$ and $AC$ to be perpendicular, $AC$ must be vertical.

Thus, $A(1,2)$ and $C(k,6)$ must have the same $x$-coordinate, and so $k=1$.

For $AC$ to be perpendicular to $BC$, their slopes must have a product of $-1$.

The slope of $AC$ is $\dfrac{6-2}{k-1}$, which equals $\dfrac{4}{k-1}$.

The slope of $BC$ is $\dfrac{6-2}{k-11}$, which equals $\dfrac{4}{k-11}$.

Thus, $AC$ and $BC$ are perpendicular when $\dfrac{4}{k-1} \cdot \dfrac{4}{k-11} = -1$.

Assuming that $k \neq 1$ and $k \neq 11$, we manipulate to obtain $16 = -(k-1)(k-11)$ or $16 = -k^2 + 12k - 11$ or $k^2 - 12k + 27 = 0$.

Factoring, we obtain $(k-3)(k-9)=0$ and so $AC$ and $BC$ are perpendicular when $k=3$ or $k=9$.

In summary, $\triangle ABC$ is right-angled when $k$ equals one of $1,3,9,11$. $\square$

### Solution 2

$\triangle ABC$ is right-angled exactly when its three side lengths satisfy the Pythagorean Theorem in some orientation. That is, $\triangle ABC$ is right-angled exactly when $AB^2+BC^2 = AC^2$ or $AB^2 + AC^2 = BC^2$ or $AC^2+BC^2 = AB^2$.

Using $A(1,2)$ and $B(11,2)$, we obtain $AB^2 = (11-1)^2 + (2-2)^2 = 100$.

Using $A(1,2)$ and $C(k,6)$, we obtain $AC^2 = (k-1)^2 + (6-2)^2 = (k-1)^2 + 16$.

Using $B(11,2)$ and $C(k,6)$, we obtain $BC^2 = (k-11)^2 + (6-2)^2 = (k-11)^2 + 16$.

Using the Pythagorean relationships above, $\triangle ABC$ is right-angled when one of the following is true:

<!-- -->

i.  &nbsp;

    $$
    \begin{align*} 100 + ((k-11)^2 + 16) & = (k-1)^2 + 16 \\ 100 + k^2 - 22k + 121 + 16 & = k^2 - 2k + 1 + 16 \\ 220 & = 20k \\ k & = 11 \end{align*}
    $$

ii. &nbsp;

    $$
    \begin{align*} 100 + ((k-1)^2 + 16) & = (k-11)^2 + 16 \\ 100 + k^2 - 2k + 1 + 16 & = k^2 - 22k + 121 + 16 \\ 20k & = 20 \\ k & = 1 \end{align*}
    $$

iii. &nbsp;

    $$
    \begin{align*} ((k-1)^2 + 16) + ((k-11)^2 + 16) & = 100 \\ k^2 - 2k + 1 + 16 + k^2 - 22k + 121 + 16 & = 100 \\ 2k^2 - 24k + 54 & = 0 \\ k^2 - 12k + 27 & = 0 \\ (k-3)(k-9) & = 0\end{align*}
    $$

    and so $k=3$ or $k=9$.

In summary, $\triangle ABC$ is right-angled when $k$ equals one of $1,3,9,11$. $\square$

Draw a useful diagram. Having something useful and visual can be, well, useful. This applies to geometry problems, of course, but also to non-geometry.

A diagram might mean a visual representation of some kind.

When drawing a useful diagram, consider the following:

<!-- -->

-   **Make it big enough.**

    Err on the side of a larger diagram, rather than a smaller one. Yes, we want to be environmentally friendly, and not waste too much paper, but small diagrams are rarely very helpful.

-   **Put appropriate labels on it.**\
    Think before you do this. Put the labels in a good location, and with a reasonable size.

-   **Make it easy to draw.**\
    Don't make them too detailed.

Let's think back to Problem 2. When we were looking at tilings of 2 by 6 rectangles, drawing rectangles is, of course, fine.

![](../../../assets/cemc/problem-solving/2eb32329-draw-diagram-1.svg)

But drawing horizontal and vertical lines to replace the 1 by 2 rectangles also works, and is a bit more efficient.

![](../../../assets/cemc/problem-solving/b6edbbbf-draw-diagram-2.svg)

Through the first lesson, we used the draw a useful diagram method all the time to help solve problems, whether it was directly, as in Problem 2, to create a proof, as in Problem 4, or to build up a recursion, as in Problem 5.

!!! info ""

    **Problem 13**

    The eight vertices of a cube are labelled with the integers from $1$ to $8$ inclusive. Judith looks at the labels of the four vertices of one of the faces of the cube. She lists these four labels in increasing order. After doing this for all six faces, she gets the following six lists: $(1, 2, 5, 8)$, $(3, 4, 6, 7)$, $(2, 4, 5, 7)$, $(1, 3, 6, 8)$, $(2, 3, 7, 8)$, and $(1, 4, 5, 6)$. What is the label of the vertex of the cube that is farthest away from the vertex labelled $2$?

## Rough work and answer

Now I won't write out a full solution to this problem, but I'll guide you through some steps to solve it. Our strategy? Draw a picture to see if we get an idea.

Of course we could just try to label a cube, but maybe we can figure out something else from this approach.

Step 1, draw a picture of a cube. Label one vertex with $2$. Which vertex is farthest from $2$? We'll label this vertex $F$.

![Notice that F is the vertex that is located diagonally through the middle of the cube from vertex 2.](../../../assets/cemc/problem-solving/1f4e583c-problem13.svg)

**Question:** What do you notice about the vertex $F$ that differs from all of the other unlabelled vertices?

**Answer:** It does not share a face with $2$.

**Question:** What numbers do share a face with $2$?

**Answer:** $1,5,8,4,7,3$

**Question:** What number does not share a face with $2$?

**Answer:** $6$. And this is the only one, so $6$ must be the label at $F$.

Can you draw a possible configuration of the cube that satisfies all of these conditions?

Even if we didn't notice that this vertex labeled $F$ had a special property, drawing the diagram might help us label some vertices and arrive at a conclusion.

!!! info ""

    **Problem 14**

    Car X and Car Y are travelling in the same direction in two different lanes on a long straight highway. Car X is travelling at a constant speed of $90$ km/h and has a length of $5$ m. Car Y is travelling at a constant speed of $91$ km/h and has a length of $6$ m. Car Y starts behind Car X and eventually passes Car X. The length of time between the instant when the front of Car Y is lined up with the back of Car X and the instant when the back of Car Y is lined up with the front of Car X is $t$ seconds. What is the value of $t$?

The question does not tell us anything about how many children are in the back seat of the cars. We'll leave that to the imagination.

## Draw a diagram

Problems involving distance velocity and time can often benefit from a good diagram. Creating a good diagram from which we can get an equation is often the best thing to do.

Here's an example. Our strategy: identify important instants and relate the distance velocity and time somehow with these. Instant number 1 is when the front of car Y is at the back of car X. Instant number 2 is when the back of car Y is it the front of car X.

![Recall car X is 5 m and is travelling 90 km per hour and car Y is 6 m and travelling 91 km per hour.](../../../assets/cemc/problem-solving/778795e7-problem14-2.svg)

How can we relate distance, velocity and time here? Well, the difference in the distances traveled by the two cars between instant 1 and instant 2 is $11$ meters.

![The distance Y travels is equal to the distance X travels plus the length of X plus the length of Y.](../../../assets/cemc/problem-solving/599af324-problem14-3.svg)

Car Y travels $11$ more meters. So we can connect $t$ and the velocities to get the distances traveled by each and then subtract.

## Narrated solution

Often when we're starting this kind of problem, we need to make the units consistent. Since there are $60$ seconds in $1$ minute and $60$ minutes in $1$ hour, then $t$ seconds is equivalent to $\dfrac{t}{3600}$ hours.

Since the length of Car X is $5$ m and the length of Car Y is $6$ m, then during this interval of time,

Car Y travels $5 \text{ m}+6\text{ m}=11\text{ m}$ farther than Car X.

The front of car Y must travel all of the way along the length of car X and be $6$ meters ahead of the front of car X, so that the back of car Y is lined up with the front of car X, as in the diagram.

![](../../../assets/cemc/problem-solving/221df7f0-problem14small.svg)

Since there are $1000$ metres in $1$ km, then $11$ m is equivalent to $0.011$ km.

Since Car X travels at $90$ km/h, then in $\dfrac{t}{3600}$ hours, Car X travels $\text{velocity} \times \text{time} = \dfrac{90t}{3600}$ km.

Similarily, since Car Y travels at $91$ km/h, then in $\dfrac{t}{3600}$ hours, Car Y travels $\dfrac{91t}{3600}$ km.

The difference in these distances traveled is the information that we have. Therefore, $\dfrac{91t}{3600} - \dfrac{90t}{3600} = 0.011$, so $\dfrac{t}{3600} = 0.011$.

Thus, $t = 3600\times 0.011 = 36 \times 1.1 = 39.6$. $\square$

And that is the answer to the question.

!!! info ""

    **Problem 15**

    Pascal High School organized three different trips. Fifty percent of the students went on the first trip, $80\%$ went on the second trip, and $90\%$ went on the third trip. A total of $160$ students went on all three trips, and all of the other students went on exactly two trips. How many students are at Pascal High School?

## Narrated solution

In a problem where there are several possibilities and some things overlap, drawing a Venn diagram is often a good approach. Labeling the Venn diagram is important. So our strategy will be to draw the Venn diagram, add the known information, and then introduce some variables for unknown as need be.

Let $x$ be the total number of students at Pascal H.S.

Let $a$ be the total number of students who went on both the first trip and the second trip, *but did not go on the third trip*.

Let $b$ be the total number of students who went on both the first trip and the third trip, *but did not go on the second trip*.

Let $c$ be the total number of students who went on both the second trip and the third trip, *but did not go on the first trip*.

We note that no student went on one trip only, and that $160$ students went on all three trips.

Let's capture all of this information to-date in a Venn diagram.

![](../../../assets/cemc/problem-solving/8682db70-problem15.svg)

Since the total number of students at the school is $x$ and each region in the diagram is labelled separately, then

$$
x = a + b + c + 160
$$

From the given information:

<!-- -->

-   $50\%$ of the students in the school went on the first trip, so $0.5x = a+b+160$(looking at the appropriate regions in the Venn diagram)
-   $80\%$ of the students in the school went on the second trip, so $0.8x = a+c+160$
-   $90\%$ of the students in the school went on the third trip, so $0.9x = b+c+160$

Combining all of this information together, we obtain the following:

$$
\begin{align*} x &= a + b + c + 160 &\\ 2x &= 2a + 2b + 2c + 160+160 & \text{doubling both sides}\\ 2x &= (a+b+160)+(a+c+160)+(b+c) & \text{splitting things apart}\\ 2x &= 0.5x + 0.8x + (0.9x-160) & \text{substituting in with expressions in } x \\ 2x &= 2.2x - 160 \\ 160 &= 0.2x \\ x &= 800 \end{align*}
$$

Therefore, there are $800$ students at Pascal High School. $\square$

Could we have done this by introducing fewer variables?

!!! info ""

    **Problem 16**

    Determine all values of $k$ for which the points $A(1,2)$, $B(11,2)$, and $C(k,6)$ form a right-angled triangle.

## Drawing a diagram

We're not going to solve this problem here, but I want to use a diagram to help us determine how many values of $k$ exist.

First let's plot the points $A$ and $B$. Where does $C$ fit?

![](../../../assets/cemc/problem-solving/ea4561a3-problem16-1.png)

$C$ is on the line $y=6$. $C$ can slide back and forth along this line. Where could it be so that the triangle is right-angled?

![](../../../assets/cemc/problem-solving/13283be5-problem16-2.png)

There are three possibilities. The right angle could be at each of the three vertices.

When the right angle is at $A$ or $B$ there is a unique value of $k$.

![When the right angle is at A, C is located directly above A and on the line y equals 6.](../../../assets/cemc/problem-solving/edf306d6-problem16-3.png)

![When the right angle is at B, C is located directly above B and on the line y equals 6.](../../../assets/cemc/problem-solving/978212ee-problem16-4.png)

For the right angle to be at $C$, there are two possible values of $k$.

![When the right angle is at C, one location for C appears to be at (3, 6).](../../../assets/cemc/problem-solving/59f5429a-problem16-5.png)

![When the right angle is at C, one location for C appears to be at (9, 6).](../../../assets/cemc/problem-solving/c2f421b5-problem16-6.png)

The first two values of $k$ are not so hard to find (when the right angle is at $A$ or $B$). How do we find these last two values of $k$ (when the right angle is at $C$)?

**Question:** If we changed $A$ and $B$, are there configurations for which we might get fewer than four values of $k$? I'm not sure. We should play with this. Maybe another time.

## Written solutions

See the side navigation for more formal written solutions to Problem 16.

!!! info ""

    **Problem 17**

    Georg and Hannah play a game with days of the year. Georg goes first and calls out “January 1.”

    Hannah then calls out a date where either the month or day is the same as the month or day called out by Georg, and the other is higher. For example, Hannah could say “January 5” or “March 1,” but not “February 4.”

    Georg then calls out a date following the same rules as Hannah. The two players then alternate turns. The player who calls out “December 31” wins. Which player has a winning strategy?

The last problem in this lesson is a favorite chosen by a colleague from the CEMC. This problem involves a mathematical game. Why does my colleague like this problem? Well, games just work in the sense of engaging students. We can just play with them. Finding and justifying a winning strategy can be difficult. But many of us can get there with enough time and enough prodding.

Now, we'll ignore questions about February the 30th etc., and assume every month has 31 days. This means, of course, that the year will have 372 days. But we can imagine that each of the seven, or six, extra days will be statutory holidays.

Why are we making this assumption that every month has 31 days? It does smooth things out later. See if you can see how as we go along. It is not at all obvious that drawing a diagram will help here. We'll get there eventually. Don't adjust your set. Find a friend and try to play this game.

What does a winning strategy mean? A winning strategy is a method that one player can use to guarantee a win no matter what the other player does. What can you find out by playing?

After playing this game a few times, you might have determined that Hannah can always win. In other words, there is a strategy that Hannah can follow that will guarantee that she wins regardless of what Georg does.

Here's some rough work.

## Rough work

**Question:** Can we find a date that Hannah could call out at some point to guarantee that she can call out December 31 on her next turn?

**Answer:** If Hannah calls November 30, then Georg must call December 30 or November 31, which means that Hannah can call out December 31 on her next turn.

November 30 is called a winning position for Hannah.

**Question:** Can we find a date that Hannah could call out at some point to guarantee that she can call out either November 30 or December 31 on her next turn?

**Answer:** If Hannah calls October 29, then Georg must call November 29, December 29, October 30, or October 31, after which Hannah can call out November 30, December 31, November 30, or December 31, respectively, and so either wins or is in a winning position.

This means that October 29 is also a winning position.

**Question:** Can we extend this further backwards? Is there a date that Hannah can call out on her first turn that we can show is a winning position and that gives her a winning strategy?

## Narrated solution

Hannah has a winning strategy.

Suppose that Hannah calls out January 20 on her first turn.

No matter what Georg chooses on each of his next turns, Hannah can choose one of the following dates on each of her next turns: February 21, March 22, April 23, May 24, June 25, July 26, August 27, September 28, October 29, November 30, December 31.

This means that Hannah will be the one to call out December 31, and so must win.

Is this rigorous enough? Maybe not. Why is it guaranteed that Georg can't call out one of these dates and that Hannah can always win? Let's look at the following table. Here we've drawn a grid with 12 rows labeled with the months, and 31 columns labeled with the days. We've put an X in the cell that corresponds to each of the dates listed above— the hopeful winning positions. Notice that, starting with January 20, each subsequent X is located one square down and one square to the right of the previous X.

|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|   | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 |
| Jan |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |   |   |   |   |   |   |   |
| Feb |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |   |   |   |   |   |   |
| Mar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |   |   |   |   |   |
| Apr |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |   |   |   |   |
| May |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |   |   |   |
| Jun |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |   |   |
| Jul |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |   |
| Aug |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |   |
| Sep |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |   |
| Oct |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |   |
| Nov |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |   |
| Dec |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | X |

If Hannah calls out January 20 on her first turn, she moves to a cell that contains an X. Each turn by each player moves either horizontally or vertically on this diagram. A horizontal move would correspond to calling out a date in the same month. A vertical move would correspond to calling out a date with the same day of the month.

If Hannah has moved to a cell with an X in it, Georg must move away from an X. And so Hannah on her next turn can always move back to an X. This means that she can always end up at December 31.

What about this funny assumption that each month has 31 days? This assumption allows us to assume that from every cell in the grid that is not on the bottom row or in the last column, a player can move both vertically and horizontally. This makes the discussion a bit cleaner. You could try greying out the cells corresponding to dates that don't really exist and decide whether the argument changes substantially or not.

This concludes our lesson on drawing a useful diagram.
