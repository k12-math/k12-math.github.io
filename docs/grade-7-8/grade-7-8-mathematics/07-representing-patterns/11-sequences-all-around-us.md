---
title: "Lesson 11: Sequences All Around Us"
source: "https://courseware.cemc.uwaterloo.ca/27/69/assignments/533"
course: "Grade 7/8 Mathematics"
---

# Lesson 11: Sequences All Around Us

## Try This

### Fibonacci Sequence

Let's recall that patterns show up not only in your math homework, but all over the place in the real world.

The music we listen to is often made up of repeating patterns of nodes and chords.

[:material-image-outline: Figure: Sheet music (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/PR1b/05/P0/music-notes.jpg){ .figure-link }

Nature is filled with organic patterns.

[:material-image-outline: Figure: Pinecone (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/PR1b/05/P0/pinecone.jpg){ .figure-link }

Geometric patterns can be found in magazines, on clothes, and when decorating your home.

[:material-image-outline: Figure: Decorative pillows with circles on a sofa. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/PR1b/05/P0/decor.jpg){ .figure-link }

<small>Sources: Sheet Music - masterSergeant/iStock/Getty Images; Pinecone - EdnaM/iStock/Getty Images; Sofa - AnikaSalsera/iStock/Getty Images</small>

Being able to recognize patterns is key to mathematical thinking.

One of the first patterns we looked at was represented by the Fibonacci Sequence.

Recall that the Fibonacci Sequence begins with the numbers:

$1,~1,~2,~3,~5,~8,~13,~21, \ldots$

Can you remember the rule for how these terms are generated?

After spending so much time studying a particular group of sequences and their general terms, the Fibonacci sequence reminds us that there are many different types of patterns that we haven't seen yet.

### Lesson Goals

<!-- -->

-   Look at different patterns that exist in the world around us.
-   Explore naturally occurring sequences.
-   Discuss how some sequences can be deceiving.

### Try This!

Pascal's Triangle is an arithmetic triangle you can use for some neat things in mathematics. The first $7$ rows of Pascal's Triangle are:

![](../../../assets/cemc/grade-7-8-mathematics/8ad5d683-pascals-triangle_1.svg)

**Image Description**

The following numbers are arranged in rows to form a triangle.

<!-- -->

-   The first row is: $1$
-   The second row is: $1$, $1$
-   The third row is: $1$, $2$, $1$
-   The fourth row is: $1$, $3$, $3$, $1$.
-   The fifth row is: $1$, $4$, $6$, $4$, $1$.
-   The sixth row is: $1$, $5$, $10$, $10$, $5$, $1$.
-   The seventh row is: $1$, $6$, $15$, $15$, $15$, $6$, $1$.

An interesting property of Pascal's Triangle is that the diagonals sum to the Fibonacci Sequence as shown in the diagram.

![](../../../assets/cemc/grade-7-8-mathematics/445a187e-pascals-triangle_2.svg)

**Image Description**

The diagonals and their sums make up the Fibonacci sequence as follows:

<!-- -->

-   $1$ in the first row is $1^{st}$ term.
-   $1$ in the second row is $2^{nd}$ term.
-   $1$ in the second row plus $1$ in the third row equals $2$, which is the $3^{rd}$ term.
-   $2$ in the third row plus $1$ in the fourth row equals $3$, which is the $4^{th}$ term.
-   $1$ in the third row plus $3$ in the fourth row plus $1$ in the fifth row equals $5$, which is the $5^{th}$ term.
-   $3$ in the fourth row plus $4$ in the fifth row plus $1$ in the sixth row equals $8$, which is the $6^{th}$ term.
-   $1$ in the fourth row plus $6$ in the fifth row plus $5$ in the sixth row plus $1$ in the seventh row equals $13$, which is the $7^{th}$ term.

<!-- -->

1.  Determine the next three rows in Pascal's Triangle.
2.  Show how to use Pascal's Triangle to calculate the next three terms in the Fibonacci Sequence.
3.  What other sequences or patterns can you find in Pascal's Triangle?

<small>Think about this problem, then move on to the next part of the lesson.</small>

## Tower of Hanoi

### Tower of Hanoi Puzzle

Each Tower of Hanoi puzzle contains three pegs and a certain number of rings. The puzzle currently shown contains $2$ rings, but we will also consider the puzzle with $3$ rings and $4$ rings. The rings are each different sizes, and each puzzle begins with all of the rings on the first peg stacked in order of their size with the largest on the bottom and the smallest on top.

![](../../../assets/cemc/grade-7-8-mathematics/9b0c0dd7-hanoi_1.svg)

The goal is:

<!-- -->

-   to move the rings so that they end up in the same configuration on another peg, and
-   to do so in the minimum number of moves.

The rules are:

<!-- -->

-   you can only move one ring at a time, and
-   you may never place a larger ring on top of a smaller one.

### Solving the 2-Ring Puzzle

Let's start by trying to solve the Tower of Hanoi puzzle containing $2$ rings.

![](../../../assets/cemc/grade-7-8-mathematics/9b0c0dd7-hanoi_1.svg)

First, move Ring 1 to one of the unused pegs. Let's pick Peg C. Notice that we are using Peg C as a spare peg. It is a place to put Ring 1 so that we can access Ring 2.

![](../../../assets/cemc/grade-7-8-mathematics/75a9ba68-hanoi_2.svg)

Next, move Ring 2 to Peg B. Note we cannot put Ring 2 on top of Ring 1 because of the rule that states we cannot place a larger ring on top of a smaller one.

![](../../../assets/cemc/grade-7-8-mathematics/1f73baa2-hanoi_3.svg)

Finally, we move Ring 1 from Peg C to Peg B. We now have the rings in the same configuration as they started but on a different peg.

![](../../../assets/cemc/grade-7-8-mathematics/b5944cf3-hanoi_4.svg)

We solved the $2$-ring Tower of Hanoi puzzle in $3$ moves.

Could you have done it in fewer moves?

### Explore This 1

#### Description

Let's add another ring to the puzzle, and try to solve the $3$-ring Tower of Hanoi puzzle. To do this, use the following investigative tool. As you work through the puzzle, I want you to try to determine the minimum number of moves required to solve the Tower of Hanoi puzzle that contains $3$ rings.

![Tower of Hanoi puzzle containing 3 pegs and 3 rings of different sizes. The 3 rings are stacked largest to smallest on the first peg.](../../../assets/cemc/grade-7-8-mathematics/da683811-ET1.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/unVxQVR7](https://ggbm.at/unVxQVR7)</small>

#### Online Version

[https://ggbm.at/unVxQVR7](https://ggbm.at/unVxQVR7)

### Recap the 3-Ring Puzzle

When solving the tower of Hanoi puzzle for $3$ rings, we need to expose the bottom ring, that's Ring 3. So that we can move it from Peg A to another peg, let's say Peg B.

![](../../../assets/cemc/grade-7-8-mathematics/c80b26dc-hanoi_5.svg)

In order to do this, Peg B must be empty, which means that Rings 1 and 2 must be stacked on the other spare peg. In our case, that is Peg C.

![](../../../assets/cemc/grade-7-8-mathematics/20d31368-hanoi_6.svg)

But we need to consider, how did we get Rings 1 and 2 onto Peg C?

In order to move Rings 1 and 2 onto Peg C, we had to solve the $2$-ring tower of Hanoi problem.

From our previous work, we know that we will need $3$ moves to move both of these rings onto Peg C, such that they maintain their configuration. Then, we move Ring 3 to Peg B, and once again, we have to solve the $2$ ring puzzle and use another $3$ moves in order to get Rings 1 and 2 on top of Ring 3, again maintaining their configuration.

In total, we would need $3 {+ 1} { + 3} {= 7}$ moves to solve the $3$-ring Tower of Hanoi puzzle.

If you want, you can go back and try the activity again using what we have discussed. Convince yourself that we are not able to solve this puzzle in less than $7$ moves.

### Explore This 2

#### Description

What if you now have $4$ rings and you have to solve the $4$-ring Tower of Hanoi puzzle? What is the minimum number of moves that you must make to solve the puzzle now? Use the following activity to try and determine the minimum number of moves you must make to solve the $4$-ring puzzle.

Keep in mind what we just discussed about the $3$-ring sub-problem because in order to solve the $4$-ring puzzle, you must be able to solve the $3$-ring puzzle in the process.

![Tower of Hanoi puzzle containing 3 pegs and 4 rings of different sizes. The 4 rings are stacked largest to smallest on the first peg.](../../../assets/cemc/grade-7-8-mathematics/8c10ed0b-ET2.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/chDVAdux](https://ggbm.at/chDVAdux)</small>

#### Online Version

[https://ggbm.at/chDVAdux](https://ggbm.at/chDVAdux)

### Solving the 4-Ring Puzzle

To move $4$ rings, the solution requires $7+1 +7=15$ moves.

![](../../../assets/cemc/grade-7-8-mathematics/aaeacf80-4-ring_1.png)

The first $7$ moves are to move the $3$ rings on top of Ring 4 onto a peg.

![](../../../assets/cemc/grade-7-8-mathematics/f344fd71-4-ring_2.png)

We then need $1$ move to move Ring 4 onto Peg B.

![](../../../assets/cemc/grade-7-8-mathematics/c7e0ea0d-4-ring_3.png)

And then, we need another $7$ moves to move the Rings 1, 2, and 3 on top of Ring 4.

![](../../../assets/cemc/grade-7-8-mathematics/64aed378-4-ring_4.png)

In total, we need $15$ moves to solve the $4$-ring Tower of Hanoi puzzle.

### Tower of Hanoi Summary

We can use a table to represent our findings so far. In our table, I've also added the somewhat silly $1$-ring case, which requires one move to relocate 1 ring to another peg.

| Number of Rings | Minimum Number of Moves |
| --- | --- |
| $1$ | $1$ |
| $2$ | $3$ |
| $3$ | $7$ |
| $4$ | $15$ |
| $\vdots$ | $\vdots$ |

The table represents the following sequence:

$1,~3,~7,~15,\ldots$

These numbers represent the minimum number of moves to solve the $1$, $2$, $3$, and $4$-ring Tower of Hanoi puzzle.

Using the table, can you determine the pattern rule or general term?

### The Pattern Rule

When looking for a pattern, you can either think about the sequence in terms of the puzzle, or think about just the numbers themselves.

Let's start by taking a look at the pattern rule.

| Number of Rings | Minimum Number of Moves |
| --- | --- |
| $1$ | $1$ |
| $2$ | $3$ |
| $3$ | $7$ |
| $4$ | $15$ |
| $\vdots$ | $\vdots$ |

Remember, that the $2$-ring Tower of Hanoi puzzle was an important part of solving the $3$-ring puzzle. We observed that we needed to solve the $2$-ring problem twice in the process of solving the $3$-ring problem. We concluded that the $3$-ring puzzle was solved in $3$ plus $1$ plus $3$, which is equal to $7$ moves. So just like the Fibonacci sequence, we can describe each term in our Tower of Hanoi sequence based on the term before it. If we summarize our above observations, we have that $2$ times $3$ plus $1$ is equal to $7$.

Checking out the other times in the sequence, we notice that

<!-- -->

-   for the $2$-ring puzzle, $1$ times $2$ plus $1$ is equal to $3$ moves, and
-   for the $4$-ring puzzle, $7$ times $2$ plus $1$ is equal to $15$ moves.

| Number of Rings | Minimum Number of Moves |
| --- | --- |
| $1$ | $1$ |
| $2$ | $3 {=1 \times 2 + 1}$ |
| $3$ | $7 {= 3 \times 2 + 1}$ |
| $4$ | $15 {{= 7 \times 2 + 1}}$ |
| $\vdots$ | $\vdots$ |

**Pattern Rule:** The first term in the sequence is $1$. Each additional term in the sequence is $2$ times the previous term plus $1$.

Consider the following:

<!-- -->

-   Would you want to use this pattern rule to determine the number of moves it would take to solve the $24$-ring Tower of Hanoi puzzle?
-   Does this pattern rule make a general term obvious?

Convince yourself that the answer to both of these questions is no. Since it is no, we have reason to consider this problem from another perspective.

### The General Term

To find the general term, we must consider the sequence $1,~3,~7,~15 \ldots$ along with the corresponding term numbers. This sequence is actually a very special sequence. But it may not be very easy to recognize.

| Number of Rings | Minimum Number of Moves |
| --- | --- |
| $1$ | $1$ |
| $2$ | $3$ |
| $3$ | $7$ |
| $4$ | $15$ |
| $\vdots$ | $\vdots$ |

Does it help if I put the sequence $2,~4,~8,~16, \ldots$ beside it?

The sequence $2,~4,~8,~16, \ldots$ represents the powers of $2$. The general term of the sequence is $2$ to the power of $n$, where $n$ represents the term number.

| Number of Rings | Minimum Number of Moves | Rough Work |
| --- | --- | --- |
| $1$ | $1$ | $2$ |
| $2$ | $3$ | $4$ |
| $3$ | $7$ | $8$ |
| $4$ | $15$ | $16$ |
|   |   | $\vdots$ |
|   |   | $2^n$ |

If we compare the sequence $1,~3,~7,~15 \ldots$ to the powers of $2$, $2,~4,~8,~16, \ldots$, we notice that each term in the Tower of Hanoi sequence is $1$ less than the corresponding term in the powers of $2$ sequence.

| Number of Rings | Minimum Number of Moves | Rough Work |
| --- | --- | --- |
| $1$ | $1$ | $2$ |
| $2$ | $3$ | $4$ |
| $3$ | $7$ | $8$ |
| $4$ | $15$ | $16$ |
| $\vdots$ | $\vdots$ | $\vdots$ |
| $n$ | $2^n-1$ | $2^n$ |

So the general term of the sequence $1,~3,~7,~15 \ldots$ is $2^n-1$, where $n$ represents the number of rings.

**Exercise:** Use both the pattern rule and the general term to predict the minimum number of moves required to solve the Tower of Hanoi puzzle containing $5$, $6$, and $7$-rings. As you do this, you should notice that you get the same value using both methods.

## Exploring Natural Patterns

In the previous part of this lesson, we looked at the Tower of Hanoi puzzle in detail. But the purpose of this lesson is to look at many different instances where sequences play an important role. So we're now going to switch gears and look at some other types of problems.

### Bacteria Growth Example

!!! info ""

    Bacteria can multiply at an alarming rate. Every hour, each bacterium cell splits into $2$ new cells, thus doubling the size of the colony. If we start with $2$ bacteria cells, how many bacteria will we have by the end of one day?

    [:material-image-outline: Figure (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/PR1b/05/P2/bacteria.jpg){ .figure-link }

<small>Source: Bacteria - frithyboy/iStock/Getty Images</small>

??? success "Solution"

    Our first step is to use a table to represent the size of the bacteria colony during the first few hours.

    Initially, we start with $2$ bacteria cells.

    <!-- -->

    -   Then, after $1$ hour, each bacterium cell splits into $2$ new cells, and so we double $2$ get $4$.
    -   After another hour, we double $4$ to get $8$.
    -   After $3$ hours, there would be $16$ bacteria cells.
    -   After $4$ hours, there would be $32$ bacteria cells.

    | **Time (in hours)** | **Number of Bacteria** |
    | --- | --- |
    | Start | $2 \phantom{ \; = 2^1}$ |
    | $1$ | $4 =2^2$ |
    | $2$ | $8 =2^3$ |
    | $3$ | $16 =2^4$ |
    | $4$ | $32 =2^5$ |

    To determine how many bacteria cells we have after one day, we need to determine the growth after $24$ hours.

    **Problem:** Extending a table to $24$ rows is not efficient.

    Instead, we notice that our second column, $2$, $4$, $8$, $16$, and $32$, contains the powers of $2$. So we can figure out how to use that observation.

    Since all numbers are powers of $2$, our first step is to rewrite the values $4$, $8$, $16$, and $32$ as powers with base $2$.

    We get that

    <!-- -->

    -   $4$ is equal to $2$ squared,
    -   $8$ is equal to $2$ cubed,
    -   $16$ is equal to $2$ to the power of $4$, and
    -   $32$ is equal to $2$ to the power of $5$.

    | **Time (in hours)** | **Number of Bacteria** |
    | --- | --- |
    | Start | $2 \phantom{ \; = 2^1}$ |
    | $1$ | $4 =2^2$ |
    | $2$ | $8 =2^3$ |
    | $3$ | $16 =2^4$ |
    | $4$ | $32 =2^5$ |

    Next, we compare the exponents with the times, $1$, $2$, $3$, and $4$, in the first column. Notice how the exponent of each power is the value in the first column plus $1$.

    | **Time (in hours)** | **Number of Bacteria** |
    | --- | --- |
    | Start | $2 \phantom{ \; = 2^1}$ |
    | ${1}$ | $4 =2^{2}$ |
    | ${2}$ | $8 =2^{3}$ |
    | ${3}$ | $16 =2^{4}$ |
    | ${4}$ | $32 =2^{5}$ |

    Therefore, if $h$ represents the time in hours passed, then the number of bacteria in the colony is $2$ all to the power of $h$ plus $1$.

    | **Time (in hours)** | **Number of Bacteria** |
    | --- | --- |
    | Start | $2 \phantom{ \; = 2^1}$ |
    | $1$ | $4 =2^2$ |
    | $2$ | $8 =2^3$ |
    | $3$ | $16 =2^4$ |
    | $4$ | $32 =2^5$ |
    | $\vdots$ | $\vdots$ |
    | $h$ | $2^{h+1}$ |

    Therefore, after $24$ hours, the number of bacteria in the colony is

    $\begin{aligned} 2^{24+1} &\;= 2^{25} \\ & \;=33~554~432 \end{aligned}$

    That's a lot of bacteria.

### Depreciation Example

Vehicles, equipment, machinery and other similar assets, all lose value over time as a result of usage and age. This loss in value is called depreciation.

!!! info ""

    A small business buys a photocopier for $\$ 12~000$. The photocopier depreciates in value at a rate of $10\%$ of the current cost each year. This means that each year it is worth $10\%$ less than the previous year's value. Once the photocopier is worth less than half of its original value, the company sells it and purchases a new one.

    In how many years will the company need to buy a new photocopier?

??? success "Solution"

    First, we use a table to represent the value of the photocopier as each year passes.

    <!-- -->

    -   Initially, we start with a value of $\$ 12~000$.
    -   Then, after $1$ year, the photocopier is worth $10\%$ less, or in other words, the photocopier is worth $90\%$ of its original value. $90\%$ of $\$ 12~000$ is equal to $\$ 10~800$.
    -   After yet another year, the photocopier depreciates another $10\%$ of its current value. This means that it is now worth $90\%$ of $\$ 10~800$, or in other words, it is worth $\$9720$.
    -   Continuing with these calculations, after $4$ years, the photocopier has a value of $\$7873$.

    | **Time** | **Value of Photocopier** |
    | --- | --- |
    | Start | $12~000$ |
    | $1$ | $12~000 \times 0.9 = 10~800$ |
    | $2$ | $10~800 \times 0.9 = 9720$ |
    | $3$ | $8748$ |
    | $4$ | $7873.20$ |

    To answer the question, we need to determine how long it takes for the photocopier to reach a value less than $\$6000$. Since we appear to be getting close to this value, it makes sense to extend the table to solve the problem.

    | **Time** | **Value of Photocopier** |
    | --- | --- |
    | Start | $12~000$ |
    | $1$ | $12~000 \times 0.9 = 10~800$ |
    | $2$ | $10~800 \times 0.9 = 9720$ |
    | $3$ | $8748$ |
    | $4$ | $7873.20$ |
    | $5$ | $7085.88$ |
    | $6$ | $6377.29$ |
    | $7$ | $5739.56$ |

    Doing so, we can determine that in $7$ years, the photocopier will be worth $\$5739.56$, which is less than half of the original purchase price.

    Therefore, in $7$ years the company will need to purchase a new photocopier.

    **Exercise:** How could you find a general term to represent the value of the photocopier after $n$ years.

### Check Your Understanding 1

#### Question

A new company is tracking the number of hits to its website on a weekly basis. They notice that each week the number of hits increases by $2\%$. If there are $2000$ hits this week, how many hits will there by in $6$ weeks, assuming the pattern continues?

Round your final answer to the nearest whole number.

??? success "Answer"

    There will be $2252$ hits in $6$ weeks.

    **Feedback**

    | **Number of Weeks** | **Number of Hits** |
    | --- | --- |
    | Start | $2000$ |
    | $1$ | $2040$ |
    | $2$ | $2080.8$ |
    | $3$ | $2122.416$ |
    | $4$ | $2164.86432$ |
    | $5$ | $2208.16161$ |
    | $6$ | $2252.32484$ |

    We can solve this problem by extending the table to the $6^{th}$ week.

    Therefore, there will be $2252$ hits in $6$ weeks.

### Polyominoes Example

!!! info ""

    A polyomino is a $2$D geometric figure formed by arranging identical squares edge to edge. They are classified according to the number of squares that are used to form the figure.

    For example, there is one polyomino composed of $1$ square. We call it a monomino.

    $1$ Square: Monomino\
    ![](../../../assets/cemc/grade-7-8-mathematics/bbfc2db5-polyominoes_1.svg)

    Using $2$ squares, we can form one polyomino, which we call a domino. Even though you might think that there are two dominoes, keep in mind that rotations are considered to be the same.

    $2$ Squares: Domino\
    ![](../../../assets/cemc/grade-7-8-mathematics/79c495ab-polyominoes_2.svg)

    If we consider polyominoes that are composed of $3$ squares, which are also known as trominoes, then we can find two different figures. One figure is obtained by adding a square to the end of the domino, and the other is obtained by adding a square to the sides of the domino. I want you to convince yourself that these are the only trominoes those that exist.

    $3$ Squares: Trominoes

    ![](../../../assets/cemc/grade-7-8-mathematics/16940adf-polyominoes_3.svg)

    We will consider rotational orientations and mirror images to be identical.

    <!-- -->

    a.  Draw all polyominoes that can be composed using $4$ squares, called tetrominoes.
    b.  Draw all polyominoes that can be composed using $5$ squares.
    c.  Can you predict how many polyominoes can be composed if you use $6$ squares?

Take a moment and try this problem on your own.

??? success "Solution"

    <!-- -->

    a.  There are $5$ polyominoes that can be formed by arranging $4$ identical squares.

        ![4 squares stacked on top of one another in a straight line.](../../../assets/cemc/grade-7-8-mathematics/69ac131f-5-polyominoes_1.svg)![3 squares stacked on top of one another, in a straight line. The fourth square is adjacent to the first square.](../../../assets/cemc/grade-7-8-mathematics/6dcaff36-5-polyominoes_2.svg)![3 squares stacked on top of one another, in a straight line. The fourth square is adjacent to the middle square in the line.](../../../assets/cemc/grade-7-8-mathematics/d8ca4003-5-polyominoes_3.svg)![4 squares arranged together to form 1 large square.](../../../assets/cemc/grade-7-8-mathematics/551f15d6-5-polyominoes_4.svg)![4 squares arranged with 2 squares on the top and 2 squares on the bottom off center.](../../../assets/cemc/grade-7-8-mathematics/969f11a0-5-polyominoes_5.svg)\
        Were you able to find them all?

        The popular arcade game "Tetris" challenges players to interlock tetrominoes while leaving as few holes as possible.

    b.  There are $12$ polyominoes that can be formed by arranging $5$ identical squares.

        ![](../../../assets/cemc/grade-7-8-mathematics/442c5438-6-polyominoes.svg)

        Note that as the number of squares increases, it gets more challenging to find all the polyominoes.\
        Take a close look at this group of polyominoes, which we call the pentominoes, and make sure that you have found them all.

    c.  Predicting how many polyominoes can be composed using $6$ squares is not something we can do just by looking at the sequence of numbers. \
        Mathematicians have been formally studying polyominoes for over 100 years and still no formula for the general term has been found. We do know some estimates, for example, we know that the number of polyominos grows and the difference between consecutive terms increases quickly.\
        The only way we could determine how many polyominoes can be composed using $6$ squares is to find them all. This would take quite a bit of time because there are $35$ different figures.\
        The polyominoes example is a great way to showcase that not all sequences behave in predictable ways.

## Deceiving Sequences

### Making Predictions

Some sequences can be tricky and even a little bit deceiving. When we use sequences to make predictions, it is important to know what the numbers in the sequence represent.

I want you to consider for a moment the first three terms of the following sequence:

$1,~2,~3,\ldots$

Even though the first few numbers of a sequence may appear to follow an obvious pattern, we cannot be sure of how to extend the sequence without knowing the intended pattern rule.

The sequence $1,~2,~3,$ could continue with the terms $4,~5,~6, \ldots$ or perhaps the terms $5,~8,~13 \ldots$. Or it could be some other terms.

Unless we know the intended pattern, we cannot be sure how to extend the sequence.

### Example 1

!!! info ""

    A sequence of images is represented by counting the maximum number of regions formed when $n$ points on the circumference of a circle are connected.

    ![1 point on the circumference of a circle forms 1 region.](../../../assets/cemc/grade-7-8-mathematics/73533e4b-ex2_1.svg)![2 points on the circumference of a circle forms 2 regions.](../../../assets/cemc/grade-7-8-mathematics/22b1ba05-ex2_2.svg)![3 points on the circumference of a circle forms 4 regions.](../../../assets/cemc/grade-7-8-mathematics/12de3d59-ex2_3.svg)![4 points on the circumference of a circle forms 8 regions.](../../../assets/cemc/grade-7-8-mathematics/7b19a831-ex2_4.svg)

    <!-- -->

    a.  Predict the maximum number of regions formed when $5$ points on the circumference of a circle are connected. Draw a circle diagram illustrating this value.
    b.  Determine the maximum number of regions formed when $6$ points on the circumference of a circle are connected.

Take a moment and try this problem on your own.

??? success "Solution"

    <!-- -->

    a.  Let's consider the first four images in this sequence.\
        If there is $1$ point on the circumference of the circle, then $1$ region is present. If $2$ points are on the circumference of the circle, then $2$ regions are present. $3$ points on the circumference of a circle produces $4$ regions, and $4$ points on the circumference of the circle produces $8$ regions.\
        The sequence $1,~2,~4, ~8, \ldots$ represents the number of regions formed when there are $1,~2,~3,$ and $4$ points on the circumference of a circle.\
        Based on these numbers, we predict that the $5^{th}$ term would contain $16$ regions.\
        In fact, you can draw a circle diagram with $16$ regions, and it would look something like this:

        ![](../../../assets/cemc/grade-7-8-mathematics/380b8a9e-ex2_5.svg)

        Can you convince yourself that no matter how else you draw this diagram, you will never be able to obtain more than $16$ regions in your circle?

    b.  Again, based on the sequence $1,~2,~4,~8,~16,\ldots$ that is emerging from our previous examples, we would naturally predict that the $6^{th}$ term would contain $32$ regions. Except this is where the pattern falls apart, because the maximum number of regions in the $6^{th}$ term is actually $31$.

        ![](../../../assets/cemc/grade-7-8-mathematics/d6859c26-ex2_6.svg)

        While the sequence of numbers $1,~2,~4,~8,~16,\ldots$ might have $32$ as the next term, we must remember that these numbers are describing the behavior of intersecting lines contained in a circle. These intersecting lines do not behave as perfectly as the first five numbers in the sequence might suggest.

### Take It With You

Consider the sequence of numbers with the general term $n^2-n+41$, where $n$ represents the term number.

We can substitute term numbers into the general term to determine the term values in the sequence.

For example,

$\begin{aligned} n^2-n+41 &= 1^2 - 1 + 41 & \text{ when } n=1 \\ &= 1 - 1 + 41 \\ &= 41 \\ \end{aligned}$

$\begin{aligned} n^2-n+41 &= 2^2 - 2 + 41 & \text{ when } n=2 \\ &= 4 - 2 + 41 \\ &= 43 \\ \end{aligned}$

In a similar, way we could substitute any term number into the general term to determine the corresponding term value.

The first four terms of this sequence are:

$41,~43,~47,~53, \ldots$

Is every term in this sequence prime?

## Exercises

1.  For each of the following sequences, determine a number that could be placed into the blank. State a possible pattern rule for that sequence.

    <!-- -->

    a.  $2,~6,~\boxed{\phantom\square},~54,~162,~486, \ldots$
    b.  $2048,~1024,~512,~\boxed{\phantom\square},~128,~64, \ldots$

2.  The table shows a sequence of numbers along with the prime factorizations for each term in the sequence.

    | Term Number | Term Value | Prime Factorization |
    | --- | --- | --- |
    | $1$ | $3$ | $3$ |
    | $2$ | $6$ | $2 \times 3$ |
    | $3$ | $12$ | $2^2 \times 3$ |
    | $4$ | $24$ | $2^3\times 3$ |

    Explain how the prime factorization is helpful when finding the general term of this sequence.

3.  On the first day of June, you deposit $\$1$ into a piggy bank. Each day after that, you deposit twice as much money as the previous day.

    <!-- -->

    a.  How much money do you deposit on the $10^{th}$ day of June?
    b.  Write an expression to represent the amount of money that is deposited on the $d^{th}$ day of June.
    c.  How much money do you deposit on the $30^{th}$ day of June?

4.  The math website at Euclid high school had $40$ visits during its first week online. During each week after the first, there were $3$ times more visits than the previous week. How many visits were there during the $12^{th}$ week?

5.  Jolie is excellent at catching fish. On her first fishing trip of the season, she caught $12$ kilograms of fish. On her second fishing trip, she caught $5\%$ more than on the first trip. If she continues to catch $5 \%$ more fish on her next trip than her previous trip, how many pounds of fish will Jolie catch on her $4^{th}$ fishing trip?

6.  In the summer before grade eight, Michael earned $\$1600$ tree planting. He wanted to save the money for college, so he researched two different savings accounts at his bank. Which of the following would be the better savings account for Michael to deposit his money into?

    <!-- -->

    -   Account A: Account balance increases by $\$50$ at the end of each year.
    -   Account B: Account balance increases by $3\%$ of its current balance at the end of each year.

7.  Each time a bar of soap is used, its volume decreases by $10\%$ of its current volume. What is the minimum number of times a new bar would have to be used so that less than $50\%$ of its volume remains?

8.  Using only the integers $1,~2,~3,~4,$ and $5,$ a sequence is created as follows: one $1$, two $2$s, three $3$s, four $4$s, five $5$s, six $1$s, seven $2$s, and so on following the same pattern. The beginning of the sequence is

    $$
    1,~2,~2,~3,~3,~3,~4,~4,~4,~4,~5,~5,~5,~5,~5,~1,~1,~1,~1,~1,~1,~2,~2,\ldots
    $$

    What is the $100^{th}$ term in the sequence?

9.  In a sequence of five terms, the first term is $1$, the second term is $x$, and each term after the second is the sum of the previous two terms. For example, if $x=1$, then the sequence would be

    $$
    1,~1,~2,~3,~5
    $$

    which is the first five terms of the Fibonacci Sequence. If $x=11$, then the sequence would be

    $$
    1,~11,~12,~23,~35
    $$

    For some values of $x$, the number $19$ appears in the sequence generated. If $x$ must be a positive integer, and $19$ appears in the sequence, then what are the possible values for $x$?

10. A sequence of numbers is generated in the following way: The first term in the sequence is $2$. Every term after the first is $2$ more than $3$ times the previous number. For example, the second term in the sequence is $3 \times 2 + 2 = 8$.

    <!-- -->

    a.  Calculate the next three terms in the sequence.
    b.  The numbers in this sequence follow a nice pattern. Can you find a possible general term for this sequence of numbers? How might you test your expression for the general term?

??? success "Answers and Solutions"

    1.  <!-- -->

        a.  Notice that each term after the first appears to be $3$ times the previous term. If the missing third term is to follow this pattern, then the missing term must be $18$.
        b.  Notice that each term after the first appears to be $\dfrac{1}{2}$ of the previous term (or in other words, the previous term divided by $2$). If the missing fourth term is to follow this pattern, then the missing term must be $256$.

    2.  The prime factorization allows us to see how the term values change as the term numbers increase. We can see that in the given sequence, each term is $2$ times greater than the previous term (in other words, it has one more factor of $2$). We also notice that the exponent of $2$ in the prime factorizations are all $1$ less than the term number. Using these observations, a general term of this sequence is:

        $$
        2^{\text{term number } - 1} \times 3 = 2^{n-1} \times 3
        $$

        where $n$ represents the term number.

    3.  <!-- -->

        a.  We can use a table to represent the deposits for the first $10$ days of June.

            | **Day of June** | **Deposit ($\$$)** |
            | --- | --- |
            | $1$ | $1$ |
            | $2$ | $2$ |
            | $3$ | $4$ |
            | $4$ | $8$ |
            | $5$ | $16$ |
            | $6$ | $32$ |
            | $7$ | $64$ |
            | $8$ | $128$ |
            | $9$ | $256$ |
            | $10$ | $512$ |

            Therefore, you would deposit $\$512$ on the $10^{th}$ day of June.

        b.  Following the idea from Question $2$, you might try to represent the information in the table using the prime factorization.

            | **Day of June** | **Deposit ($\$$)** | **Prime Factorization** |
            | --- | --- | --- |
            | $1$ | $1$ |   |
            | $2$ | $2$ | $2$ |
            | $3$ | $4$ | $2^2$ |
            | $4$ | $8$ | $2^3$ |
            | $5$ | $16$ | $2^4$ |
            | $6$ | $32$ | $2^5$ |
            | $7$ | $64$ | $2^6$ |
            | $8$ | $128$ | $2^7$ |
            | $9$ | $256$ | $2^8$ |
            | $10$ | $512$ | $2^9$ |

            Notice that the exponent of $2$ in the prime factorization is always $1$ less than the day of June. If we let $d$ represent the day of June, then

            $$
            2^{d-1}
            $$

            represents the amount of money deposited on the $d^{th}$ day of June.

        c.  To determine how much money would be deposited on the $30^{th}$ of June, we must substitute $d=30$ into the expression from part b).

            $$
            \begin{align*} 2^{d-1} &= 2^{30-1} & \text{since } d=30 \\ &= 2^{29} \\ &= 536~870~912 \end{align*}
            $$

            Therefore, you would deposit $\$536~870~912$ if you continued to follow the pattern. Did you expect the deposits to become this large?

    4.  We can use a table to determine the number of visits during the first few weeks. Then, we can look for a relationship between the week number and the number of visits. Remember, writing out the number of visits using multiplication may make the relationship easier to find.

        | **Week Number** | **Number of Visits** |
        | --- | --- |
        | $1$ | $40$ |
        | $2$ | $3 \times 40 = 3^1 \times 40$ |
        | $3$ | $3 \times 3 \times 40 = 3^2 \times 40$ |
        | $\vdots$ | $\vdots$ |
        | $n$ | $3^{n-1} \times 40$ |

        To determine the number of visits to the website in the $12^{th}$ week, we must substitute $n=12$ into the expression for the general term shown in the table.

        $$
        \begin{align*} 3^{n-1} \times 40 &= 3^{12-1} \times 40 & \text{since } n=12 \\ &= 3^{11} \times 40 \\ &= 177~147 \times 40 \\ &= 7~085~880 \\ \end{align*}
        $$

        During the $12^{th}$ week, there were $7~085~880$ visits to the website.

    5.  We can represent the fish Jolie catches in a table. An additional column is used to show rough work calculations.

        | **Day** | **Rough Work** | **Amount of Fish (kg)** |
        | --- | --- | --- |
        | $1$ |   | $12$ |
        | $2$ | $\begin{aligned} 12 + 5\% \text{ of } 12 &= 12 + 0.05 \times 12 \\ &= 12 + 0.6 \\ &= 12.6 \end{aligned}$ | $12.6$ |
        | $3$ | $\begin{aligned} 12.6 + 5\% \text{ of } 12.6 &= 12.6 + 0.05 \times 12.6 \\ &= 12.6 + 0.63 \\ &= 13.23 \end{aligned}$ | $13.23$ |
        | $4$ | $\begin{aligned} 13.23 + 5\% \text{ of } 13.23 &= 13.23 + 0.05 \times 13.23 \\ &= 13.23 + 0.6615 \\ &= 13.8915 \end{aligned}$ | $13.8915$ |

        On the $4^{th}$ fishing trip, Jolie caught $13.8915$ kg of fish.

    6.  If Michael deposits his earnings into an account the summer before his grade eight year, he will have approximately $5$ years to allow the money to accumulate. Let's consider the balance in each account during this time frame. Note that in each column, the balance is rounded to the nearest cent.

        | Years After Deposit | Account A<br> ($\$50$ per year) | Account B<br> ($3\%$ per year) |
        | --- | --- | --- |
        | $1$ | $1650$ | $1648$ |
        | $2$ | $1700$ | $1697.44$ |
        | $3$ | $1750$ | $1748.36$ |
        | $4$ | $1800$ | $1800.81$ |
        | $5$ | $1850$ | $1854.83$ |

        From the table, we see that starting $4$ years after the deposit is made, Account B is the better savings account. Since we estimate Michael will be saving for approximately $5$ years, it would be slightly better to choose Account B.

    7.  We can represent the current volume of soap in a table. An additional column is used to show rough work calculations. Let's assume that the bar of soap starts with a volume of $100$ cm$^3$.

        | **Times Used** | **Rough Work** | **Bar of Soap Volume $(cm^3)$** |
        | --- | --- | --- |
        | $1$ | $\begin{aligned} 100 - 10\% \text{ of } 100 &= 100 - 0.1 \times 100 \\ &= 100 - 10 \\ &= 90 \end{aligned}$ | $90$ |
        | $2$ | $\begin{aligned} 90 - 10\% \text{ of } 90 &= 90 - 0.1 \times 90 \\ &= 90 - 9 \\ &= 81 \end{aligned}$ | $81$ |
        | $3$ | $\begin{aligned} 81 - 10\% \text{ of } 81 &= 81 - 0.1 \times 81 \\ &= 81 - 8.1 \\ &= 72.9 \end{aligned}$ | $72.9$ |
        | $4$ | $\begin{aligned} 72.9- 10\% \text{ of } 72.9 &= 72.9 - 0.1 \times 72.9 \\ &= 72.9 - 7.29 \\ &= 65.61 \end{aligned}$ | $65.61$ |
        | $5$ | $\begin{aligned} 65.61 - 10\% \text{ of } 65.61 &= 65.61 - 0.1 \times 65.61 \\ &= 65.61 - 6.561 \\ &= 59.049 \end{aligned}$ | $59.049$ |
        | $6$ | $\begin{aligned} 59.049 - 10\% \text{ of } 59.049 &= 59.049 - 0.1 \times 59.049 \\ &= 59.049 - 5.9049 \\ &= 53.1441 \end{aligned}$ | $53.1441$ |
        | $7$ | $\begin{aligned} 53.1441 - 10\% \text{ of } 53.1441 &= 53.1441 - 0.1 \times 53.1441 \\ &= 53.1441 - 5.314~41 \\ &= 47.829~69 \end{aligned}$ | $47.829~69$ |

        Therefore, the bar of soap can be used $7$ times and then its volume is less than $50\%$ of the original volume.

    8.  Term $100$ will be one of the integers $1,~2,~3,~4,~5$ but we need to determine which one. Let's break down this sequence into the "blocks" of identical terms.

        $$
        \underbrace{1}_\text{Block 1}, \ \underbrace{2,~2}_\text{Block 2}, \ \underbrace{3,~3,~3}_\text{Block 3}, \ \underbrace{4,~4,~4,~4}_\text{Block 4}, \ \underbrace{5,~5,~5,~5,~5}_\text{Block 5}, \ \underbrace{1,~1,~1,~1,~1,~1}_\text{Block 6}, \ldots
        $$

        Notice that Block $1$ contains 1 integer, Block $2$ contains 2 integers and, in general, Block $n$ contains exactly $n$ identical integers. In which block will the $100^{th}$ term appear? Since the sum from $1$ to $13$ is $91$, there are $91$ terms contained within the first $13$ blocks. The $14^{th}$ block will contain $14$ integers and so the $100^{th}$ term will appear in the $14^{th}$ block. \
        All that is left is to determine which integer is found in the $14^{th}$ block. According to the pattern, the integer $1$ appears in blocks $1, 6,$ and $11$ and so the integer $4$ appears in blocks $4, 9,$ and $14$.\
        Therefore, the $100^{th}$ term in the sequence is $4$.

    9.  In a sequence with $5$ terms, where the first term is $1$, there are $4$ different positions into which we could attempt to place the number $19$, specifically in the $2^{nd}, 3^{rd}, 4^{th}$, or $5^{th}$ position.\
        If term $2$ is $19$, then $x$ must be equal to $19$ and the sequence is $1, ~19, ~20, ~39, ~59$.

        If term $3$ is $19$, then $x$ must be equal to $18$ and the sequence is $1, ~18, ~19, ~37, ~56$.\
        If term $4$ is $19$, then $x$ must be equal to $9$ and the sequence is $1, ~9, ~10, ~19, ~29$.\
        If term $5$ is $19$, then $x$ would have to be a non-integer value. As a result, there does not exist a sequence with the given conditions where the $5^{th}$ term is $19$.\
        Summarizing the results above, we see that the possible values for $x$ are $9,~18,$ and $19$.

    10. <!-- -->

        a.  A table can be used to determine the next three terms in the sequence.

            | **Term Number** | **Rough Work** | **Term Value** |
            | --- | --- | --- |
            | $1$ |   | $2$ |
            | $2$ | $3 \times 2 +2$ | $8$ |
            | $3$ | $3\times 8 + 2$ | $26$ |
            | $4$ | $3 \times 26 + 2$ | $80$ |
            | $5$ | $3 \times 80 + 2$ | $242$ |

            The next three terms in the sequence are $26,~80$, and $242$.

        b.  Recall that when finding the general term for the Tower of Hanoi puzzle, we recognized the sequence to be similar to the powers of $2$ sequence. Can we find a power sequence that is close to the one that we have here?\
            Consider the sequence representing the powers of $3$, which are $3, ~9, ~27, ~81, ~243,\ldots$. The general term of this sequence is $3^n$ where $n$ represents the term number. Notice that each term in the sequence we are given is $1$ less than the corresponding term in the powers of $3$ sequence. As a result, the general term of the given sequence could be $3^n-1$.\
            To test your expression for the general term, substitute $n=1,~2,~3,~4,~5$ into the expression and compare your results with the values you found in part a). It would also make sense to calculate a few extra terms using first the pattern rule from the question, and then the general term above, and verify that the two methods produce the same terms.
