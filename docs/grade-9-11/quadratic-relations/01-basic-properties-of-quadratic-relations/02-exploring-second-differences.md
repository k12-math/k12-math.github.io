---
title: "Lesson 2: Exploring Second Differences"
source: "https://courseware.cemc.uwaterloo.ca/43/145/assignments/1149"
course: "Quadratic Relations"
---

# Lesson 2: Exploring Second Differences

## Let's Start Thinking

In a previous lesson, we were introduced to relationships that are quadratic. We will explore these types of relationships in some more detail in this lesson.

To begin, try to solve the following puzzle.

### Try This

**Instructions:**

<!-- -->

-   There are $3$ adjacent right-facing red frogs, each on their own lily pad, followed by one empty lily pad. Then there are $3$ adjacent left-facing blue frogs each on their own lily pad.
-   A frog can **slide** onto an empty adjacent lily pad or **jump** over a single frog of the opposite colour to an empty lily pad.
-   Frogs of a given colour can only move in one direction.

**Goal:** interchange the red and blue frogs.

!!! info ""

    What is the relationship between the number of frogs per side and the number of moves required to complete the Leapfrog puzzle?

    How many moves would be required for $2$ frogs? $6$ frogs? $100$ frogs?

![There are 3 adjacent right-facing red frogs, each on their own lily pad, followed by one empty lily pad. Then there are three adjacent left-facing blue frogs each on their own lily pad.](../../../assets/cemc/quadratic-relations/8e25c62f-FrogsSetup-3x3.svg)

Example

We will demonstrate with a simple example.

Here we have a red frog on a lily pad followed by an empty lily pad followed by blue frog on a lily pad.

![](../../../assets/cemc/quadratic-relations/7d670599-FrogsSetup-1x1-demonstration-0.svg)

The red frog slides right, resulting in there being an empty lily pad followed by a red frog on a lily pad followed by a blue frog on a lily pad.

![](../../../assets/cemc/quadratic-relations/ecf52980-FrogsSetup-1x1-demonstration-1.svg)

The blue frog leaps left over the red frog, onto the empty lily pad. This results in a blue frog on a lily pad followed by a red frog on a lily pad followed by an empty lily pad.

![](../../../assets/cemc/quadratic-relations/6bc93e7e-FrogsSetup-1x1-demonstration-2.svg)

The blue frog has nowhere to go because it can only move left while the red frog can slide onto the empty lily pad because there is an empty lily pad to its right.

![](../../../assets/cemc/quadratic-relations/46f789da-FrogsSetup-1x1-demonstration-3.svg)

The red frog slides onto the empty lily pad to its right. This results in a blue frog on a lily pad followed by an empty lily pad followed by a red frog on a lily pad. This example is complete because we have interchanged the positions of the red and blue frogs while following the rules of the puzzle.

![](../../../assets/cemc/quadratic-relations/4558c947-FrogsSetup-1x1-demonstration-4.svg)

### Explore This 1

**Question:** Can you solve the Leapfrog puzzle? Reverse the positions of the frogs, ending with the blue frogs on the left, and the red frogs on the right.

![Red frog, red frog, red frog, empty lily pad, blue frog, blue frog, and blue frog.](../../../assets/cemc/quadratic-relations/d89d3b54-FrogsSetup-3x3-Stages-0.svg)

<small>Created with GeoGebra. Author: University of Waterloo. CC BY-NC-SA 4.0.</small>

**Instructions:**

Frogs only move in one direction, the direction they are facing. A frog can slide to an adjacent empty lily pad, or jump over one frog of the opposite colour to an empty lily pad.

<!-- -->

1.  How many moves does it take?
2.  How many slides does it take?
3.  How many jumps does it take?

#### Interactive Version

[Frog Puzzle](https://www.geogebra.org/m/wxkerwuh)

### Condition for Analysis

In this lesson, we will continue our study of quadratic relations, at times using the leap frog puzzle. Whether or not you were able to successfully complete the leap frog puzzle, you may wonder what the puzzle has to do with quadratic relationships.

Recall the leapfrog puzzle:

!!! info ""

    What is the relationship between the number of frogs per side and the number of moves required to complete the Leapfrog puzzle?

    How many moves would be required for $100$ frogs?

![Three right facing red frogs in a row, each on their own lily pad, followed by one empty lily pad. Then there are three left facing blue frogs each on their own lily pad.](../../../assets/cemc/quadratic-relations/8e25c62f-FrogsSetup-3x3.svg)

**Instructions:**

<!-- -->

-   A frog can **slide** onto an empty adjacent lily pad or **jump** over a single frog of the opposite colour to an empty lily pad.
-   Frogs of a given colour can only move in one direction.

**Goal:** interchange the red and blue frogs.

When we return to this puzzle later in this lesson, we will limit our analysis to the cases in which the number of frogs per side is equal. That is, the number of red frogs must equal the number of blue frogs.

!!! abstract "Lesson goals"

    <!-- -->

    -   Collect data that can be represented as a quadratic relation.
    -   Use first and second differences to determine unknown values in a table.
    -   Determine if an equation describes a linear or quadratic relation.
    -   Determine an equation by inspection given a table of values.

## Determining Unknown Values in a Table

Let's explore how many moves it takes to solve the puzzle for a varying number of frogs.

### Try This Revisited

!!! info ""

    **Conditions for Solving the Leapfrog puzzle**

    <!-- -->

    -   The number of frogs per side is equal.
    -   Therefore, number of red frogs $=$ number of blue frogs.

    Let $f$ be the number of frogs per side.

    Let $M$ be the total number of moves.

??? success "Solution"

    Let's explore how many moves it takes to solve the puzzle for a varying number of frogs. The two variables that we will relate are the number of frogs per side and the total number of moves. Here is one solution to the puzzle.

    We will solve the Leapfrog puzzle where $f = 3$, keeping track of the number of moves, $M$.

    ![Listing the frogs left to right, it is Red, Red, Empty, Red, Blue, Blue, Blue](../../../assets/cemc/quadratic-relations/d89d3b54-FrogsSetup-3x3-Stages-0.svg)

    $M=0$

    Start by sliding a red frog.

    ![Listing the frogs left to right, it is Red, Red, Empty, Red, Blue, Blue, Blue](../../../assets/cemc/quadratic-relations/cb1d6a2f-FrogsSetup-3x3-Stages-1.svg)

    $M=1$

    Notice that if we slide the next red frog, then there will be $2$ adjacent red frogs, and the blue frogs will have no way of passing those red frogs.

    ![Two frogs of the same colour cannot be jumped.](../../../assets/cemc/quadratic-relations/26f856f8-FrogsSetup-3x3-Stages-2-ERROR-2.svg)

    $M=2$

    So instead, we jump with a blue frog.

    ![Listing the frogs left to right, it is Red, Red, Empty, Red, Blue, Blue, Blue](../../../assets/cemc/quadratic-relations/cb1d6a2f-FrogsSetup-3x3-Stages-1.svg)

    $M=1$

    ![Listing the frogs left to right, it is Red, Red, Blue, Red, Empty, Blue, Blue](../../../assets/cemc/quadratic-relations/2516f1f6-FrogsSetup-3x3-Stages-2.svg)

    $M=2$

    We, again, have to choose. Slide with a red frog, or slide with a blue frog.

    If you slide with the red frog, notice that on your subsequent move you would either have $2$ adjacent red frogs or $2$ adjacent blue frogs.

    ![Listing the frogs left to right, it is Red, Red, Blue, Empty, Red, Blue, Blue](../../../assets/cemc/quadratic-relations/e1c43da8-FrogsSetup-3x3-Stages-3-ERROR.svg)

    $M=3$

    If that happens, the adjacent frogs of the same color will not be able to be passed by a frog of the opposite color.

    So we slide with the blue frog instead.

    ![Listing the frogs left to right, it is Back to Red, Red, Blue, Red, Empty, Blue, Blue](../../../assets/cemc/quadratic-relations/2516f1f6-FrogsSetup-3x3-Stages-2.svg)

    $M=2$

    ![Listing the frogs left to right, it is Red, Red, Blue, Red, Blue, Empty, Blue](../../../assets/cemc/quadratic-relations/21199c0f-FrogsSetup-3x3-Stages-3.svg)

    $M=3$

    Next, we have $2$ red jumps,

    ![Listing the frogs left to right, it is Red, Red, Blue, Empty, Blue, Red, Blue](../../../assets/cemc/quadratic-relations/d92eb607-FrogsSetup-3x3-Stages-4.svg)

    $M=4$

    ![Listing the frogs left to right, it is Red, Empty, Blue, Red, Blue, Red, Blue](../../../assets/cemc/quadratic-relations/10a624c3-FrogsSetup-3x3-Stages-5.svg)

    $M=5$

    followed by a red slide,

    ![Listing the frogs left to right, it is Empty, Red, Blue, Red, Blue, Red, Blue](../../../assets/cemc/quadratic-relations/1767b692-FrogsSetup-3x3-Stages-6.svg)

    $M=6$

    then $3$ blue jumps.

    ![Listing the frogs left to right, it is Blue, Red, Empty, Red, Blue, Red, Blue](../../../assets/cemc/quadratic-relations/37944908-FrogsSetup-3x3-Stages-7.svg)

    $M=7$

    ![Listing the frogs left to right, it is Blue, Red, Blue, Red, Empty, Red, Blue](../../../assets/cemc/quadratic-relations/c5a5602a-FrogsSetup-3x3-Stages-8.svg)

    $M=8$

    ![Listing the frogs left to right, it is Blue, Red, Blue, Red, Blue, Red, Empty](../../../assets/cemc/quadratic-relations/5aa5ca34-FrogsSetup-3x3-Stages-9.svg)

    $M=9$

    You can see we're almost there now.

    A red slide,

    ![Listing the frogs left to right, it is Blue, Red, Blue, Red, Blue, Empty, Red](../../../assets/cemc/quadratic-relations/522e55fc-FrogsSetup-3x3-Stages-10.svg)

    $M=10$

    followed by $2$ red jumps,

    ![Listing the frogs left to right, it is Blue, Red, Blue, Empty, Blue, Red, Red](../../../assets/cemc/quadratic-relations/e978ab77-FrogsSetup-3x3-Stages-11.svg)

    $M=11$

    ![Listing the frogs left to right, it is Blue, Empty, Blue, Red, Blue, Red, Red](../../../assets/cemc/quadratic-relations/964a3cdc-FrogsSetup-3x3-Stages-12.svg)

    $M=12$

    then a blue slide,

    ![Listing the frogs left to right, it is Blue, Blue, Empty, Red, Blue, Red, Red](../../../assets/cemc/quadratic-relations/6253baee-FrogsSetup-3x3-Stages-13.svg)

    $M=13$

    a blue jump,

    ![Listing the frogs left to right, it is Blue, Blue, Blue, Red, Empty, Red, Red.](../../../assets/cemc/quadratic-relations/75f7c94c-FrogsSetup-3x3-Stages-14.svg)

    $M=14$

    and one last slide to finish things off and a total of $15$ moves.

    ![Listing the frogs left to right, it is Blue, Blue, Blue, Empty, Red, Red, Red](../../../assets/cemc/quadratic-relations/4d67590c-FrogsSetup-3x3-Stages-15.svg)

    $M=15$

    So we see that $f = 3$ corresponds to $M = 15$.

    Next, let's try a simpler case where $f = 1$.

    !!! info ""

        When $f =1$, what is the total number of moves, $M$, to solve the Leapfrog puzzle?

#### Solution — $f = 1$

We can start with either colored frog.

![Listing the frogs left to right, it is Red, Empty, Blue](../../../assets/cemc/quadratic-relations/a9862174-FrogsSetup-1x1-Stages-0.svg)

$M=0$

Let's start with a blue slide this time.

![Listing the frogs left to right, it is Red, Blue, Empty](../../../assets/cemc/quadratic-relations/700f293e-FrogsSetup-1x1-Stages-1.svg)

$M=1$

Then red jumps,

![Listing the frogs left to right, it is Empty, Blue, Red](../../../assets/cemc/quadratic-relations/d7a4d3e6-FrogsSetup-1x1-Stages-2.svg)

$M=2$

and blue slides again.

![Listing the frogs left to right, it is Blue, Empty, Red](../../../assets/cemc/quadratic-relations/7e8f0731-FrogsSetup-1x1-Stages-3.svg)

$M=3$

This time we're done in just $3$ moves, the total number of moves is $3$.

Therefore, $M = 3$.

!!! info ""

    When $f =2$, what is the total number of moves, $M$, to solve the Leapfrog puzzle?

#### Solution — $f = 2$

At this point, we may want to make a conjecture about the number of moves required for the $f = 2$ case. Perhaps it'll take $9$ moves, $9$ being the average of $3$ and $15$.

So let's check.

Let's start with blue again, though we would arrive at the same total number of moves if we start with red.

![Listing the frogs left to right, it is Red, Red, Empty, Blue, Blue](../../../assets/cemc/quadratic-relations/bd160476-FrogsSetup-2x2-Stages-0.svg)

$M = 0$

A slide,

![Listing the frogs left to right, it is Red, Red, Blue, Empty, Blue](../../../assets/cemc/quadratic-relations/3438077e-FrogsSetup-2x2-Stages-1.svg)

$M = 1$

a jump,

![Listing the frogs left to right, it is Red, Empty, Blue, Red, Blue](../../../assets/cemc/quadratic-relations/09f53803-FrogsSetup-2x2-Stages-2.svg)

$M = 2$

a slide,

![Listing the frogs left to right, it is Empty, Red, Blue, Red, Blue](../../../assets/cemc/quadratic-relations/c0147a6e-FrogsSetup-2x2-Stages-3.svg)

$M = 3$

jump,

![Listing the frogs left to right, it is Blue, Red, Empty, Red, Blue](../../../assets/cemc/quadratic-relations/013e82e1-FrogsSetup-2x2-Stages-4.svg)

$M = 4$

jump,

![Listing the frogs left to right, it is Blue, Red, Blue, Red, Empty](../../../assets/cemc/quadratic-relations/f9a8541e-FrogsSetup-2x2-Stages-5.svg)

$M = 5$

slide,

![Listing the frogs left to right, it is Blue, Red, Blue, Empty, Red](../../../assets/cemc/quadratic-relations/4ad58e5e-FrogsSetup-2x2-Stages-6.svg)

$M = 6$

jump,

![Listing the frogs left to right, it is Blue, Empty, Blue, Red, Red](../../../assets/cemc/quadratic-relations/e58af3a6-FrogsSetup-2x2-Stages-7.svg)

$M = 7$

and slide.

![Listing the frogs left to right, it is Blue, Blue, Empty, Red, Red](../../../assets/cemc/quadratic-relations/f0860b62-FrogsSetup-2x2-Stages-8.svg)

$M = 8$

The total number of moves is $8$.

Therefore, $M = 8$.

#### Solution — Summary

Populating our table, we can notice that if the number of moves were to increase at a constant rate, then we would have required $9$ moves for two frogs per side.

| $f$ | $M$ |
| --- | --- |
| $1$ | $3$ |
| $2$ | $8$ |
| $3$ | $15$ |
| $4$ |   |
| $5$ |   |

That would be the case if the relationship between the number of frogs per side and the total number of moves was linear.

However, the relationship between the number of frogs per side, $f$, and the total number of moves, $M$, is a **non-linear** relationship.

As it turns out, the number of moves required for the $f = 4$ case is $24$ and when there are $5$ frogs per side, $M = 35$.

| $f$ | $M$ |
| --- | --- |
| $1$ | $3$ |
| $2$ | $8$ |
| $3$ | $15$ |
| $4$ | $24$ |
| $5$ | $35$ |

### First and Second Differences

Let's analyze this data using first and second differences.

<table>       <thead> <tr> <th>&#92;(f&#92;)</th> <th>&#92;(M&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(35&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

To determine the differences, we first confirm that the values of the independent variable, $f$, are increasing at a constant rate. In this case, they're all going up by $1$.

Then for adjacent $M$-values, we subtract the first $M$-value from the second as shown in the table.

<table>       <thead> <tr> <th>&#92;(f&#92;)</th> <th>&#92;(M&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(11&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(35&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

Notice that the first differences can be interpreted as how much you have to go up from an $M$-value to reach the next $M$-value.

For instance, if you look at the $f = 3$ row, the $M = 15$.

The first difference of $9$ says that the next $M = 15 + 9 = 24$.

Notice also that the first differences, $5$, $7$, $9$, $11$, are not all equal. This means that their relationship is not linear.

However, if we calculate the differences of the differences, the second differences, we see the second differences are all the same. In this case, each is equal to $2$.

<table>       <thead> <tr> <th>&#92;(f&#92;)</th> <th>&#92;(M&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(11&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(35&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

As seen previously, this means that the Leapfrog data we collected is quadratic.

Thus, when we graph, $M$, the number of moves required for $f$, frogs per side, we get a piece of a parabola, a shape we will investigate further in a future lesson.

![A graph plotting the points in the table of values, (1, 3), (2, 8), (3, 15), (4, 24), and (5, 35).](../../../assets/cemc/quadratic-relations/9be75012-QR1-02-P2a-FirstAndSecondDifferences.svg)

### Example 1

!!! info ""

    Determine the missing values in the table. The data is quadratic.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

??? success "Solution"

    Since the given data is quadratic, the second differences are constant. We fill them all in, in the table.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Next, we'll determine $y$ when $x = -1$. The difference moving from the $y$-value of $5$ to the subsequent $y$-value is $-3$. Thus, to get to the second $y$-value from the first, we must go down $3$. The second $y$-value then is $5 - 3$, or $2$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(5 - 3 = 2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p> </p> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    To be able to find the next $y$-values, we'll need to know the first differences. Since the second differences are each equal to $2$, we know that the first differences are all going up by $2$. So the first differences are $-3$, $-1$, $1$, and $3$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> <p>&#92;({-3+2=-1}&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p>&#92;({-1+2=1}&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p>&#92;({1+2=3}&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Now we can determine the remainder of the $y$-values. The first difference tells us that from $y = 2$, we go down $1$ to get to $y = 1$, then up $1$, and finally up $3$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> <p>&#92;(-1&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;({2-1 = 1}&#92;)</td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p>&#92;(1&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;({1+1 = 2}&#92;)</td> <td rowspan="2">&#92;({2}&#92;)</td> </tr> <tr> <td rowspan="2"> <p>&#92;(3&#92;)</p> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;({2+ 3 =5}&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the data is quadratic, the second differences are **constant**.

### Check Your Understanding 1

#### Question

Determine the missing values in the table. The data is quadratic.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-20&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

??? success "Answer"

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-20&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-15&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-7&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(11&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(14&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(18&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    **Feedback**

    <!-- -->

    -   Since the data is quadratic, the second differences are constant. Thus, each second difference is $3$.
    -   To determine the first missing first difference, start at $5$ and add $3$, the second difference.
    -   To determine the first missing $y$-value, start at $-20$ and add $5$, the first of the first differences.

    The correct table for this example is:

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-20&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-15&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-7&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(11&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(14&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(18&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

### Example 2

!!! info ""

    Determine the missing values in the table. The data is quadratic.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

??? success "Solution"

    Since the data is quadratic, the second differences are constant. Therefore, all of the second differences are equal to $-3$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since all of the second differences are $-3$, the first differences decrease by $3$. This means that the first missing entry in the first difference column must be $7$ since $7-3=4$. All other entries also decrease by $3$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Finally, the missing $y$-values can be determined using the first differences. For example, the first missing entry must be $1$ since $-6+7=1$. Applying this same reasoning for subsequent rows, yields the following completed table.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

### Check Your Understanding 2

#### Question

Determine the missing values in the table. The data is quadratic.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2"> </td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

??? success "Answer"

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(13&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(25&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    **Feedback**

    <!-- -->

    -   Since the data is quadratic, the second differences are constant. Each second difference is $4$.
    -   To calculate the first difference *below* the given first difference of $1$, start with $1$ and *add* $4$, the second difference.
    -   To calculate the first difference *above* the given first difference of $1$, start with $1$ and *subtract* $4$.
    -   Determine the $y$-values in the same way that the first differences are determined.

    The correct table for this example is:

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(13&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(11&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(16&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(25&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

### Example 3

!!! info ""

    Determine the missing values in the table. The data is quadratic.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

??? success "Solution"

    Since the data is quadratic, the second differences are all equal to $2$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Other numbers in the table cannot be immediately determined.

    From our previous examples we know:

    <!-- -->

    -   If only one of the first differences is known, then we can calculate all other entries in the table.

    With that in mind, let $a$ be the first unknown first difference.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(a&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    Since the second differences are all equal to $2$, the first differences increase by $2$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(a&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    This allows us to express each unknown $y$-value in terms of $a$.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(a&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(5+a&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(5+a+(a+2)&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2">&#92;(5+a+(a+2)+(a+4)&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> <td rowspan="2"> <p>&#92;(5+a+(a+2)+(a+4)+(a+6)&#92;)</p> <p>or</p> <p>&#92;(9&#92;)</p> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    The final row of the table yields an equation that we can solve for $a$.

    **$\begin{aligned} 5+a+(a+2)+(a+4)+(a+6) & = 9 & \\ 5+a+a+2+a+4+a+6 & = 9 & \text{redundant parentheses removed} \\ 4a+17 & = 9 \\ 4a &= -8\\ a &= -2 \end{aligned}$**

    Using $a=-2$ throughout the table completes the example.

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(20&#92;)</td> <td rowspan="2">&#92;(9&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

### Check Your Understanding 3

#### Question

Determine the value of $a$. The data is quadratic.

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-10&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(a&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(18&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

??? success "Answer"

    The value of $a$ is $-4$.

    **Feedback**

    <!-- -->

    -   Since the data is quadratic, the second differences are constant. Each second difference is $4$.
    -   To write the first missing first difference in terms of $a$, add $4$ (the second difference) to the variable $a$. Continue this for the remainder of the table.
    -   Write the $y$ values in terms of $a$ in the same way as was done with the first differences.

    In this example, this yields the table

    <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-10&#92;)</td> <td rowspan="2">&#92;(10&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(a&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> <td rowspan="2">&#92;(a+10&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(10+a+(a+4)&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+8&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(10+a+(a+4)+(a+8)&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(a+12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> <p>&#92;(10+a+(a+4)+(a+8)+(a+12)&#92;)</p> <p>or</p> <p>&#92;(18&#92;)</p> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    The final row of the table yields an equation we can solve for $a$.

    $\begin{aligned} 10+a+(a+4)+(a+8)+(a+12)&=18\\ 4a+34 &= 18\\ 4a &=-16 \\ a &= -4 \end{aligned}$

    Therefore, the value of $a$ is $-4$.

## Determining an Equation by Inspection

### Try This Revisited — Part 2

Previously in this lesson, we collected data related to a Leapfrog Puzzle. Recall that $f$ is the number of frogs per side and $M$ is the number of moves required to solve the puzzle.

| $f$ | $M$ |
| --- | --- |
| $1$ | $3$ |
| $2$ | $8$ |
| $3$ | $15$ |
| $4$ | $24$ |
| $5$ | $35$ |

Using first and second differences, and what we learned in a previous lesson, we can extend the table.

<table>       <thead> <tr> <th>&#92;(f&#92;)</th> <th>&#92;(M&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(3&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(15&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(9&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(24&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(11&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(35&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(13&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(48&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(15&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2">&#92;(63&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

!!! info ""

    **Key Question**

    How many moves would be required for $100$ frogs?

#### Strategies to Solve

<!-- -->

-   We could extend the table… but that would be a very long table!
-   Can we find a pattern that allows us to calculate the number of moves for any value of $f$ without knowing all previous values of $f$?
-   Click through the slideshow (no audio) to see a strategy of counting jumps and slides separately.

### Strategy to Solve: Counting Slides and Jumps for $f=1$

We can discover a pattern by counting slides and jumps separately.

Consider $f =1$

![](../../../assets/cemc/quadratic-relations/a9862174-FrogsSetup-1x1-Stages-0.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $0$ | $0$ | $0$ |

The blue frog slides left onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/700f293e-FrogsSetup-1x1-Stages-1.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $0$ | $1$ | $1$ |

The red frog jumps over the blue frog to the right, onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/d7a4d3e6-FrogsSetup-1x1-Stages-2.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $1$ | $1$ | $2$ |

The blue frog slides left completely the Leapfrog problem for $f = 1$.

![](../../../assets/cemc/quadratic-relations/7e8f0731-FrogsSetup-1x1-Stages-3.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $1$ | $2$ | $3$ |

Therefore, the number of jumps is $1$, and the number of slides is $2$.

### Strategy to Solve: Counting Slides and Jumps for $f=2$

We can discover a pattern by counting slides and jumps separately.

Consider $f =2$

![Red frog, red frog, empty lily pad, blue frog, blue frog.](../../../assets/cemc/quadratic-relations/bd160476-FrogsSetup-2x2-Stages-0.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $0$ | $0$ | $0$ |

The blue frog slides left onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/3438077e-FrogsSetup-2x2-Stages-1.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $0$ | $1$ | $1$ |

The red frog jumps over the blue frog to the right onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/09f53803-FrogsSetup-2x2-Stages-2.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $1$ | $1$ | $2$ |

The red frog slides right onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/c0147a6e-FrogsSetup-2x2-Stages-3.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $1$ | $2$ | $3$ |

The blue frog jump over the red frog to the left onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/013e82e1-FrogsSetup-2x2-Stages-4.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $2$ | $2$ | $4$ |

The blue frog jump over the red frog to the left onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/f9a8541e-FrogsSetup-2x2-Stages-5.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $3$ | $2$ | $5$ |

The red frog slides right onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/4ad58e5e-FrogsSetup-2x2-Stages-6.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $3$ | $3$ | $6$ |

The red frog jumps over the blue frog to the right onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/e58af3a6-FrogsSetup-2x2-Stages-7.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $4$ | $3$ | $7$ |

The blue frog slides left onto the empty lilypad.

![](../../../assets/cemc/quadratic-relations/f0860b62-FrogsSetup-2x2-Stages-8.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
| $4$ | $4$ | $8$ |

Therefore, the number of jumps is $4$, and the number of slides is $4$.

### Strategy to Solve: Counting Slides and Jumps for $f=3$

We can discover a pattern by counting slides and jumps separately.

![](../../../assets/cemc/quadratic-relations/d89d3b54-FrogsSetup-3x3-Stages-0.svg)

| Jumps | Slides | Total Moves |
| --- | --- | --- |
|   |   |   |

On your own, determine how many slides and jumps are required when $f=3$.

We can use this data to generate the following table for cases from $f=1$ to $f=6$ as shown:

| $f$ | Jumps | Slides | $M$ |
| --- | --- | --- | --- |
| $1$ | $1$ | $2$ | $3$ |
| $2$ | $4$ | $4$ | $8$ |
| $3$ | $9$ | $6$ | $15$ |
| $4$ | $16$ | $8$ | $24$ |
| $5$ | $25$ | $10$ | $35$ |
| $6$ | $36$ | $12$ | $48$ |

#### Pattern

<!-- -->

1.  The number of jumps is $f \times f$ or $f^2$.
2.  The number of slides is $2f$.
3.  The total number of moves is $M=f^2+2f$.

Lets use this information to solve the Try This question of how many moves would be required for $100$ frogs?

<!-- -->

1.  There are $100^2 = 10~000$ jumps for $100$ frogs per side.
2.  There are $2(100) = 200$ slides for $100$ frogs per side.
3.  There are $10~000+200=10~200$ total moves for the $f=100$ case.

### Two Other Leapfrog Equations

While analyzing the Leapfrog Puzzle, you may have discovered other equations that also model this situation.

| $f$ | $M$ |
| --- | --- |
| $1$ | $3$ |
| $2$ | $8$ |
| $3$ | $15$ |
| $4$ | $24$ |
| $5$ | $35$ |

Previously, we determined one such equation:

$$
M=f^2+2f \tag{1}
$$

We can determine two other equations by inspection.

#### Alternate Equation 1

We are trying to find one rule that applied to any $f$-value will generate the corresponding $M$-value.

Notice the following pattern:

| $f$ | $M$ |
| --- | --- |
| $1$ | ${1} \times 3 = 3$ |
| $2$ | ${2} \times 4 = 8$ |
| $3$ | ${3} \times 5 = 15$ |
| $4$ | ${4} \times 6 = 24$ |
| $5$ | ${5} \times 7 = 35$ |

Extending this pattern to say

<!-- -->

-   $f=100$,

    <!-- -->

    -   there would be $100 \times 102 = 10~200$ moves (as we calculated previously).

More generally, a second equation that models this situation is

$M=f \times (f+2)$

or

$$
M=f(f+2) \tag{2}
$$

#### Alternate Equation 2

The numbers of moves are

$3,~8,~15,~24,~35, \ldots$.

This set of numbers is not very recognizable, but if we add $1$ to each of these numbers we get a more familiar list of numbers, the perfect squares:

$4,~9,~16,~25,~36, \ldots$

Notice, though, that the list starts at the second perfect square, $2^2$, rather than $1^2$.

Accounting for this, and recognizing that each number of moves is one less than each perfect square, we arrive at a third equation that models the Leapfrog Puzzle:

$$
M=(f+1)^2-1 \tag{3}
$$

​

## Comparing Linear and Quadratic Relations

**Tables of Values**

In a linear relationship, the first differences are constant.

For example:

<table>      <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(7&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

This relationship is linear since the first differences are constant.

In a quadratic relationship, the second differences are constant (provided that the first differences were not constant).

For example:

<table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

This relationship is quadratic since the first differences are not constant but the second differences are.

**Graphs**

The graph of a linear relationship is a line.

![A line.](../../../assets/cemc/quadratic-relations/b8a04ec0-QR1-02-P4a1-graphs-1.svg)

Linear Relationship

The graph of a quadratic relationship is a parabola.

![A parabola that opens upwards.](../../../assets/cemc/quadratic-relations/8900120f-QR1-02-P4a1-graphs-2.svg)

Quadratic Relationship

**Equations**

Equations of linear relationships:

**written in the form**\
$y=mx+b$\
(or in the case of vertical lines, $x=a$)

Equations of quadratic relationships:

**written in the form**\
$y=ax^2+bx+c$, where $a \ne 0$

As with lines, a given quadratic relationship has multiple equations that model the relationship. For instance, the equations $M=f^2+2f$, $M=f(f+2)$ and $M=(f+1)^2-1$ all model the same relationship.

In future lessons, we will develop ways to change any given form to the form $y=ax^2+bx+c$.

### Check Your Understanding 4

#### Question

Determine if the following equations represents a linear or quadratic relation.

<!-- -->

a.  $y= -x - 8$
b.  $y=9x^2 - 13$
c.  $y=2$

??? success "Answer"

    <!-- -->

    a.  The equation $y= -x - 8$ represents a linear relation.
    b.  The equation $y=9x^2 - 13$ represents a quadratic relation.
    c.  The equation $y=2$ represents a linear relation.

    **Feedback**

    Equations of the form $y=mx+b$ are linear.

    Equations of the form $y=ax^2+bx+c$ where $a\ne 0$ are quadratic.

    Informally, quadratic relations have an $x^2$ term but nothing more complicated than that.

    <!-- -->

    a.  Since $y= -x - 8$ is of the form $y=mx+b$ with $m=-1$, it is a linear relation.
    b.  Since $y=9x^2 - 13$ is of the form $y=ax^2+bx+c$ with $a=9$, and $c = -13$, it is a quadratic relation.
    c.  Since $y=2$ is of the form $y=mx+b$ with $b=2$, it is a linear relation.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we learned to:

    <!-- -->

    -   Collect data about the Leapfrog Puzzle, data that forms a quadratic relation. It was reinforced that in quadratic relations second differences are constant. We also found that quadratic relations can be modelled by equations of different forms.
    -   Use first and second differences to extend tables of values and to find unknown values in a table by working backwards.

    We were also able to draw the following comparisons between linear and quadratic relations.

    |   | Linear | Quadratic |
    | --- | --- | --- |
    | Table of Values | Constant first differences | Constant second differences (and first differences are non-constant) |
    | Graph | ![](../../../assets/cemc/quadratic-relations/872deb7e-Line.svg) | ![](../../../assets/cemc/quadratic-relations/72db3261-Parabola.svg) |
    | Equation | Can be written in the form $y=mx+b$<br> or<br> $x=a$ | Can be written in the form $y=ax^2+bx+c$, where $a \ne 0$ |

### Take It With You

In this lesson, we limited our analysis of the Leapfrog Puzzle to an equal number of frogs per side.

Extend what you have learned by completing a table of values showing the number of moves, $M$, required when there are $r$ red frogs and $b$ blue frogs.

Then, determine an equation that relates $M$ to $r$ and $b$.

| $r$ | $b$ | $M$ |
| --- | --- | --- |
| $1$ | $1$ |   |
| $1$ | $2$ |   |
| $1$ | $3$ |   |
| $\vdots$ | $\vdots$ |   |
| $2$ | $1$ |   |
| $2$ | $2$ |   |
| $2$ | $3$ |   |
| $\vdots$ | $\vdots$ |   |

## Explore This 1

### Explore This 1

#### This review item is taken from* Let's Start Thinking

<div class="applet" style="aspect-ratio: 820 / 449"><iframe src="https://www.geogebra.org/material/iframe/id/wxkerwuh/width/820/height/449/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/wxkerwuh)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/wxkerwuh](https://ggbm.at/wxkerwuh)</small>

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Determining Unknown Values in a Table.

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Determining Unknown Values in a Table.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Determining Unknown Values in a Table.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Comparing Linear and Quadratic Relations.

## Exercises

1.  Determine the missing values in the tables below. The data is quadratic.

    <!-- -->

    a.  &nbsp;

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    b.  &nbsp;

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2"> </td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    c.  &nbsp;

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2"> </td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2"> </td> <td rowspan="2">&#92;(-2.5&#92;)</td> </tr> <tr> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(14&#92;)</td> <td rowspan="2"> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

2.  Determine the value of $a$. The data is quadratic.

    | $x$ | $y$ |
    | --- | --- |
    | $1$ | $a$ |
    | $2$ | $a+2$ |
    | $3$ | $7a$ |
    | $4$ | $13$ |

3.  Determine if the following equations represent linear or quadratic relations.

    <!-- -->

    a.  $y=2x^2-1$
    b.  $y=2x-1$
    c.  $y=2$
    d.  $x=4$
    e.  $y=2x^2-x+1$
    f.  $y=(x+1)^2$

4.  Callum began a one-week exercise routine. On the first day, he completed $20$ sit-ups. Each day after the first day, he increased the number of sit-ups by $3$.

    <!-- -->

    a.  Complete a chart for $7$ days showing the relationship between the day number and the number of sit-ups completed on that day.
    b.  What type of relationship is this? Why?

5.  Square tiles are joined together to create an associated number sequence whose values are recorded in the table.

    **Figure 1**

    ![Two squares in row 1.](../../../assets/cemc/quadratic-relations/64df7206-Q5-1.svg)

    **Figure 2**

    ![Three squares in row 1 and three squares in row 2.](../../../assets/cemc/quadratic-relations/7cbb3c1a-Q5-2.svg)

    **Figure 3**

    ![Four squares in row 1, four squares in row 2, and four squares in row 3.](../../../assets/cemc/quadratic-relations/31092545-Q5-3.svg)

    | Figure Number | Number of Tiles |
    | --- | --- |
    | $1$ | $2$ |
    | $2$ | $6$ |
    | $3$ | $12$ |
    | $4$ | $20$ |
    | $5$ |   |
    | $6$ |   |

    <!-- -->

    a.  Determine the missing entries in the table.
    b.  Draw a scatter plot of the data.
    c.  What type of relationship is this? State two reasons for your answer.

6.  The table below shows the total number of handshakes, $h$, between pairs of people in a group of $n$ people. The relation is quadratic.

    | $n$ | $h$ |
    | --- | --- |
    | $2$ | $1$ |
    | $3$ | $3$ |
    | $4$ | $6$ |
    | $5$ | $10$ |
    | $6$ | $15$ |

    <!-- -->

    a.  Determine the number of handshakes required in a group of $10$ people.
    b.  Determine a formula for the number of handshakes, $h$, in terms of the number of people, $n$.
    c.  Use your formula to determine the number of handshakes required in a group of $100$ people.

7.  <!-- -->

    a.  Create a table of values with at least five ordered pairs so that the second difference is $2$.
    b.  Create a table of values with at least five ordered pairs so that the second difference is $-4$.
    c.  When a constant second difference is positive, what can be said about the first differences?
    d.  When a constant second difference is negative, what can be said about the first differences?

??? success "Answers"

    1.  <!-- -->

        a.  &nbsp;

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(-3&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(-6&#92;)</td> <td rowspan="2">&#92;(-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(-11&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        b.  &nbsp;

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(20&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(-5.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> <td rowspan="2">&#92;(14.5&#92;)</td> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0&#92;)</td> <td rowspan="2">&#92;(10.5&#92;)</td> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-2.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(8&#92;)</td> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(-1&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2">&#92;(1.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(0.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(7.5&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        c.  &nbsp;

            <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(-2&#92;)</td> <td rowspan="2">&#92;(-15.5&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(19.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(-2.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(17&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(21&#92;)</td> <td rowspan="2">&#92;(-2.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(14.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(10&#92;)</td> <td rowspan="2">&#92;(35.5&#92;)</td> <td rowspan="2">&#92;(-2.5&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(12&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(14&#92;)</td> <td rowspan="2">&#92;(47.5&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

    2.  $a=1$

    3.  <!-- -->

        a.  quadratic
        b.  linear
        c.  linear
        d.  linear
        e.  quadratic
        f.  quadratic

    4.  <!-- -->

        a.  &nbsp;

            | Day | Number of Sit-ups |
            | --- | --- |
            | $1$ | $20$ |
            | $2$ | $23$ |
            | $3$ | $26$ |
            | $4$ | $29$ |
            | $5$ | $32$ |
            | $6$ | $35$ |
            | $7$ | $38$ |

        b.  Linear; the first differences are constant.

    5.  <!-- -->

        a.  The missing entries are $30$ and $42$.
        b.  ![A plot of the data. As the figure number increases the number of tiles increases more than linearly.](../../../assets/cemc/quadratic-relations/7b712792-Q5-A.svg)
        c.  The relation is quadratic. The second differences are constant and the graph is a parabola.

    6.  <!-- -->

        a.  $45$
        b.  Answers may vary. One formula is $h=\dfrac{n(n-1)}{2}$.
        c.  $4950$

    7.  <!-- -->

        a.  Answers may vary. One table of values is:

            | $x$ | $y=x^2-3$ |
            | --- | --- |
            | $-2$ | $1$ |
            | $-1$ | $-2$ |
            | $0$ | $-3$ |
            | $1$ | $-2$ |
            | $2$ | $1$ |

        b.  Answers may vary. One table of values is:

            | $x$ | $y=-2x^2$ |
            | --- | --- |
            | $-2$ | $-8$ |
            | $-1$ | $-2$ |
            | $0$ | $0$ |
            | $1$ | $-2$ |
            | $2$ | $-8$ |

        c.  When a constant second difference is positive, the first differences will be increasing linearly.

        d.  When a constant second difference is negative, the first differences will be decreasing linearly.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  &nbsp;

        <table>       <thead> <tr> <th>&#92;(x&#92;)</th> <th>&#92;(y&#92;)</th> <th>First Difference</th> <th>Second Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(a&#92;)</td> <td> </td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="2">&#92;(a+2-a &#92;&#92; =2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(a+2&#92;)</td> <td rowspan="2">&#92;(6a-2-2 &#92;&#92; =6a-4&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7a-(a+2) &#92;&#92; =6a-2&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(7a&#92;)</td> <td rowspan="2">&#92;(13-7a-(6a-2) &#92;&#92; =-13a+15&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(13-7a&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(13&#92;)</td> <td rowspan="2"> </td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

        Since the data is quadratic, the second differences are constant:

        $\begin{aligned} -13a+15 &= 6a-4 \\ 15 &= 19a-4 \\ 19a &= 19\\ a &= 1 \end{aligned}$

    3.  There is no solution provided for this question.

    4.  <!-- -->

        a.  &nbsp;

            | Day | Number of Sit-ups |
            | --- | --- |
            | $1$ | $20$ |
            | $2$ | $23$ |
            | $3$ | $26$ |
            | $4$ | $29$ |
            | $5$ | $32$ |
            | $6$ | $35$ |
            | $7$ | $38$ |

        b.  Consider the first differences:

            <table>      <thead> <tr> <th>Day</th> <th>Number of Sit-ups</th> <th>First Difference</th> </tr> </thead> <tbody> <tr> <td rowspan="2">&#92;(1&#92;)</td> <td rowspan="2">&#92;(20&#92;)</td> <td> </td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(2&#92;)</td> <td rowspan="2">&#92;(23&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> <td rowspan="2">&#92;(26&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(4&#92;)</td> <td rowspan="2">&#92;(29&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(5&#92;)</td> <td rowspan="2">&#92;(32&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(6&#92;)</td> <td rowspan="2">&#92;(35&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(3&#92;)</td> </tr> <tr> <td rowspan="2">&#92;(7&#92;)</td> <td rowspan="2">&#92;(38&#92;)</td> </tr> <tr> <td rowspan="1"> </td> </tr> </tbody> </table>

            Since the first differences are constant, the relationship is linear.

    5.  There is no solution provided for this question.

    6.  <!-- -->

        a.  Each time a new person joins the group of $n$ people (increasing the group size to $n+1$), there will be $n$ new handshakes. For example, if there are six people in a room and a person joins the group and shakes everyone's hand, the new person will shake six hands and the new group size is seven. Thus, we can extend the table as shown.

            | $n$ | $h$ |
            | --- | --- |
            | $2$ | $1$ |
            | $3$ | $3$ |
            | $4$ | $6$ |
            | $5$ | $10$ |
            | $6$ | $15$ |
            | $7$ | $21$ |
            | $8$ | $28$ |
            | $9$ | $36$ |
            | $10$ | $45$ |

        b.  If there are $n$ people, all of whom will shake each others' hands, a formula to calculate the number of handshakes can be determined as follows.

            Consider one member of the group. This person will shake $n-1$ hands: she will shake hands with everyone but herself. This is true for every member of the group so it appears that there are $n(n-1)$ handshakes.

            However, this counts every handshake twice since each handshake involves two people. Thus, a formula for the number of handshakes is $h=\dfrac{n(n-1)}{2}$.

        c.  When $n=100$:

            $\begin{aligned} h & =\dfrac{n(n-1)}{2}\\ h &= \dfrac{100(99)}{2} \\ h &= 4950 \end{aligned}$

            Therefore, if $100$ people all shake hands, the number of handshakes is $4950$.

    7.  There is no solution provided for this question.
