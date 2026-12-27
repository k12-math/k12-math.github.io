---
title: "Counting in geometry"
source: "https://courseware.cemc.uwaterloo.ca/40/126/assignments/1063"
course: "Problem Solving and Mathematical Discovery"
---

# Counting in geometry

There are many geometric problems that involve counting.

We saw this in the first sequence of problems in this course (Problems 1–5). Problem 123 was also geometric, but we removed the geometry from it in our solution.

The principles of counting in geometric problems are really not that different.

!!! info ""

    **Problem 124**

    From the figure shown, three of the nine squares are to be selected.

    ![A three by three grid of squares, with the bottom row shifted one square to the right.](../../../assets/cemc/problem-solving/f734c4ef-problem124.svg)

    Each of the three selected squares must share a side with at least one of the other two selected squares.\
    In how many ways can this be done?

Proceeding systematically is, of course, the way to go.

One way to do this is to find all configurations of three squares and count the number of occurrences of each. This is probably easier than going square by square, figuring out how many groups of three involve this square, and trying to remove overlap.

## Rough work

How many configurations for three squares are there? Take a minute to think about this.

There are six: ![Three horizontally adjacent squares.](../../../assets/cemc/problem-solving/27290c7a-problem124-1.svg)![Three vertically adjacent squares.](../../../assets/cemc/problem-solving/dd6c6daa-problem124-2.svg)![Two horizontally adjacent squares, with another adjacent square underneath the right-most square.](../../../assets/cemc/problem-solving/05f6120b-problem124-3.svg)![Two horizontally adjacent squares, with another adjacent square underneath the left-most square.](../../../assets/cemc/problem-solving/4f191a71-problem124-5.svg)![Two horizontally adjacent squares, with another adjacent square above the right-most square.](../../../assets/cemc/problem-solving/6973d969-problem124-4.svg)![Two horizontally adjacent squares, with another adjacent square above the left-most square.](../../../assets/cemc/problem-solving/9b563caf-problem124-6.svg)

To determine the number of ways that three squares can be selected from the original figure, we count the number of ways in which each of these six shapes can be chosen from the given figure.

|   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- |
| Shape | ![Three horizontally adjacent squares.](../../../assets/cemc/problem-solving/27290c7a-problem124-1.svg) | ![Three vertically adjacent squares.](../../../assets/cemc/problem-solving/dd6c6daa-problem124-2.svg) | ![Two horizontally adjacent squares, with another adjacent square underneath the right-most square.](../../../assets/cemc/problem-solving/05f6120b-problem124-3.svg) | ![Two horizontally adjacent squares, with another adjacent square underneath the left-most square.](../../../assets/cemc/problem-solving/4f191a71-problem124-5.svg) | ![Two horizontally adjacent squares, with another adjacent square above the right-most square.](../../../assets/cemc/problem-solving/6973d969-problem124-4.svg) | ![Two horizontally adjacent squares, with another adjacent square above the left-most square.](../../../assets/cemc/problem-solving/9b563caf-problem124-6.svg) |
| Number of each | $3$ | $2$ | $4$ | $3$ | $3$ | $4$ |

Thus, three of the nine squares can be selected as described in $3+2+4+3+3+4=19$ ways. $\square$

This is not that hard, but we do have to be pretty careful with rotations and so on.

!!! info ""

    **Problem 125**

    Ten circles are all the same size. Each circle overlaps each of the other circles, but no circle is exactly on top of another circle. What is the greatest possible total number of intersection points of these ten circles?

What do we do? Let's try a simpler problem.

## Rough work

Try this with three circles. Try moving the circles around to see how many points of intersection you can get. Then add a fourth circle and try again.

<div class="applet" style="aspect-ratio: 483 / 452"><iframe src="https://www.geogebra.org/material/iframe/id/NbMd7Apb/width/483/height/452/border/888888/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/NbMd7Apb)

With three circles, you should have seen that you can get up to $6$ points. When we add a fourth circle, we can get $2$ more points of intersection with each of the previous circles. So $12$ points in total.

What happens in general? Take a minute to think about this.

## Narrated solution

Any pair of circles intersect in $0$, $1$, or $2$ points.

With $10$ circles, there are $\displaystyle\binom{10}{2}=45$ pairs that can be chosen.

Each pair can intersect in at most $2$ points, so the $10$ circles give at most $2\cdot 45 = 90$ points of intersection.

Remember eliminate possibilities? We now know that the answer is, at most, $90$. Can we actually get $90$?

Yes\. Feel free to count the points on the diagram shown here.

![](../../../assets/cemc/problem-solving/92acb3ed-problem125.svg)

You might wonder why there is a seemingly random decagon in this diagram. Any ideas?

In fact, the centers of the $10$ circle shown lie at the vertices of this decagon. $\square$

We used some combinatorial notation here. We'll look at this briefly in the next section.
