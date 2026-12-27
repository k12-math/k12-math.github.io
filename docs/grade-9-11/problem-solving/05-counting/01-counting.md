---
title: "Counting"
source: "https://courseware.cemc.uwaterloo.ca/40/126/assignments/1062"
course: "Problem Solving and Mathematical Discovery"
---

# Counting

## Written solution — Problem 121

!!! info ""

    **Problem 121**

    Six soccer teams are competing in a tournament in Waterloo. Every team is to play three games, each against a different team. (Note that not every pair of teams plays a game together.) Judene is in charge of pairing up the teams to create a schedule of games that will be played. Ignoring the order and times of the games, how many different schedules are possible?

??? success "Solution"

    Before we answer the given question, we determine the number of ways of choosing $3$ objects from $5$ objects and the number of ways of choosing $2$ objects from $5$ objects.

    Consider $5$ objects labelled B, C, D, E, F.

    The possible pairs are: BC, BD, BE, BF, CD, CE, CF, DE, DF, EF. There are $10$ such pairs.

    The possible triples are: DEF, CEF, CDF, CDE, BEF, BDF, BDE, BCF, BCE, BCD. There are $10$ such triples.

    (Can you see why there are the same number of pairs and triples?)

    Label the six teams A, B, C, D, E, F.

    We start by considering team A.

    Team A plays $3$ games, so we must choose $3$ of the remaining $5$ teams for A to play. As we saw above, there are $10$ ways to do this.

    Without loss of generality, we pick one of these sets of $3$ teams for A to play, say A plays B, C, and D.

    We keep track of everything by drawing diagrams, joining the teams that play each other with a line.

    Thus far, we have

    ![A is connected with a line to each of B, C, and D.](../../../assets/cemc/problem-solving/01365599-problem121-1.svg)

    There are two possible cases now — either none of B, C, and D play each other, or at least one pair of B, C, and D plays each other.

    **Case 1: None of the teams that play A play each other**

    In the configuration above, each of B, C, and D play two more games. They already play A and cannot play each other, so they must each play E and F.

    This gives

    ![We have lines AB, AC, AD, BE, BF, CE, CF, DE, and DF. That is, each team has 3 lines connected to it.](../../../assets/cemc/problem-solving/8de73421-problem121-2.svg)

    No further choices are possible.

    There are $10$ possible schedules in this type of configuration. These $10$ combinations come from choosing the $3$ teams that play A.

    **Case 2: Some of the teams that play A play each other**

    Here, at least one pair of the teams that play A play each other.

    Given the teams B, C, and D playing A, there are $3$ possible pairs (BC, BD, CD).

    We pick one of these pairs, say BC. (This gives $10 \times 3 = 30$ configurations so far.)

    ![We have lines AB, AC, and AD, as well as line BC.](../../../assets/cemc/problem-solving/f27a9237-problem121-3.svg)

    It is now not possible for B or C to also play D. If it was the case that C, say, played D, then we would have the configuration

    ![We now have lines AB, AC, and AD, as well as lines BC and CD.](../../../assets/cemc/problem-solving/b87d0440-problem121-6.svg)

    Here, A and C have each played $3$ games and B and D have each played $2$ games. Teams E and F are unaccounted for thus far. They cannot both play $3$ games in this configuration as the possible opponents for E are B, D and F, and the possible opponents for F are B, D and E, with the “B” and “D” possibilities only to be used once.

    A similar argument shows that B cannot play D.

    Thus, B or C cannot also play D. So we have the configuration

    ![We have lines AB, AC, and AD, as well as line BC.](../../../assets/cemc/problem-solving/f27a9237-problem121-3.svg)

    Here, A has played $3$ games, B and C have each played $2$ games, and D has played $1$ game.

    B and C must play $1$ more game and cannot play D or A.

    They must play E and F in some order. There are $2$ possible ways to assign these games (BE and CF, or BF and CE.) This gives $30 \times 2 = 60$ configurations so far.

    Suppose that B plays E and C plays F.

    ![We now have lines AB, AC, AD, BC, BE, and CF.](../../../assets/cemc/problem-solving/5162f1a8-problem121-4.svg)

    So far, A, B and C each play $3$ games and E, F, and D each play $1$ game.

    The only way to complete the configuration is to join D, E, and F.

    ![We know have lines AB, AC, AD, BC, BE, CF, DE, DF, and EF. So each team has 3 games.](../../../assets/cemc/problem-solving/3c034694-problem121-5.svg)

    Therefore, there are $60$ possible schedules in this case.

    In total, there are $10+60=70$ possible schedules. $\square$

Counting is the first mathematical thing that we learn to do. There are many interesting problems that are accessible at our level. There are many easy to state problems that are much, much harder, as well. People spend entire careers studying enumeration. (That's a fancy word for counting.)

We have already encountered more than a dozen problems in this course in which we had to count something. Let's review some of these problems and some highlights of the techniques that we used.

!!! info ""

    **Problem 2**

    How many “different-looking” $2\times6$ rectangles can be made from $1\times2$ rectangles?

We solved this by dividing the possible tilings into a reasonable number of non-overlapping cases.

Coming up with the right cases is not always easy.

**Strategy used:** Consider cases

!!! info ""

    **Problem 3**

    If $n \geq 1$, how many ways are there of tiling a $2\times n$ rectangle with $1\times2$ tiles?

We solved this by connecting tilings of a $2 \times n$ rectangle to tilings of $2 \times (n-1)$ and $2 \times (n-2)$ rectangles.

**Strategy used:** Think inductively

!!! info ""

    **Problem 15**

    Pascal High School organized three different trips. Fifty percent of the students went on the first trip, $80\%$ went on the second trip, and $90\%$ went on the third trip. A total of $160$ students went on all three trips, and all of the other students went on exactly two trips. How many students are at Pascal High School?

This is a slightly different kind of counting problem.

We used a good data collection tool (a Venn diagram) and introduced a variable for an unknown.

**Strategies used:** Draw a useful diagram, use algebra

!!! info ""

    **Problem 30**

    In the Fibonacci sequence, $1,1,2,3,5,\ldots$, each term after the second is the sum of the previous two terms. How many of the first $100$ terms of the Fibonacci sequence are odd?

We found that the parity of the terms went in a cycle. We exploited this to count without having to write the terms out.

**Strategy used:** Find a pattern

!!! info ""

    **Problem 34**

    Toothpicks are used to make rectangular grids, as shown. Note that a total of $31$ identical toothpicks are used in the $1\times10$ grid.

    $1\times10$

    ![The 1 by 10 grid has 1 row of 10 adjoining squares.](../../../assets/cemc/problem-solving/bc517869-problem34-1row.svg)

    $2\times10$

    ![Two adjoining rows of 10 adjoining squares each for a total of 20 squares made of 52 toothpicks.](../../../assets/cemc/problem-solving/33fdb259-problem34-2row.svg)

    $3\times10$

    ![Three adjoining rows of 10 adjoining squares each for a total of 30 squares made of 73 toothpicks.](../../../assets/cemc/problem-solving/6b7ce8c2-problem34-3row.svg)

    How many toothpicks are used in a $43\times10$ grid?

[Has anybody seen a couple of toothpicks? After I dropped my box while I was recording, I counted carefully twice. I had only 998 of the 1000 toothpicks that I originally had. If you see them, let me know.\]

In this problem, we had two approaches: we found a pattern and were able to count that way, but we were also able to find some structure that allowed us to count directly.

**Strategies used:** Find a pattern, just do it

!!! info ""

    **Problem 48**

    In any triangle, the length of the longest side is less than half of the perimeter. All triangles with perimeter $57$ and integer side lengths $x$, $y$, $z$, such that $x \lt y \lt z$ are constructed. How many such triangles are there?

We found the range of possible values for $z$, then worked systematically through these and counted the number of pairs $(x,y)$ that went with a given $z$.

**Strategies used:** Eliminate possibilities, work systematically

!!! info ""

    **Problem 51**

    A rectangular flag is divided into four triangles, labelled Left, Right, Top, and Bottom, as shown.

    ![Diagonals are drawn in the rectangle to create the four triangles. Left and Right both share an edge with Top and Bottom.](../../../assets/cemc/problem-solving/57bcb09c-flag.svg)

    Each triangle is to be coloured one of red, white, blue, green, and purple so that no two triangles that share an edge are the same colour. How many different flags can be made?

This is a more traditional counting problem. We did this by finding a good set of cases and counting within each case.

**Strategy used:** Consider cases

## Counting problems

We've used at least 8 of our problem solving strategies while doing counting problems to date.

The good news: there are lots of different strategies that can help with counting problems. The bad news-- there are lots of different strategies that can help with counting problems. How do we know which ones to choose?

!!! info ""

    Warning (more bad news)

    Not every problem that pretends to be a counting problem is actually a counting problem.

Consider the following problem:

!!! info ""

    Example problem

    The positive integers are arranged in rows and columns as shown below.

    |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | Row 1 | $1$ |   |   |   |   |   |   |
    | Row 2 | $2$ | $3$ |   |   |   |   |   |
    | Row 3 | $4$ | $5$ | $6$ |   |   |   |   |
    | Row 4 | $7$ | $8$ | $9$ | $10$ |   |   |   |
    | Row 5 | $11$ | $12$ | $13$ | $14$ | $15$ |   |   |
    | Row 6 | $16$ | $17$ | $18$ | $19$ | $20$ | $21$ |   |
    | $\quad\vdots$ | $\;\vdots$ | $\;\vdots$ | $\;\vdots$ | $\;\vdots$ | $\;\vdots$ | $\;\vdots$ | $\ddots$ |

    More rows continue to list the positive integers in order, with each new row containing one more integer than the previous row. How many integers less than $2000$ are in the **column** that contains the number $2000$?

The key phrase, how many, suggests that there might be counting involved. But this isn't really the case in this problem.

This problem is really a pattern and/or algebra problem with no real counting involved, unless you want to write out the first $2000$ integers in the table.

## Counting lessons

So where do we go from here?

We're going to look at counting from a few different perspectives:

<!-- -->

-   **Counting directly**\
    Where we don't have to do anything unusual but the counting might still be hard.
-   **Counting in geometry**\
    These problems come up from time to time.
-   **Combinatorial notation**\
    We'll remember this briefly but won't focus on this, as this is done a lot in other places
-   **Indirect counting**\
    Where we have to get what we want by going at it from a different perspective.
-   **Inclusion and exclusion**\
    Counting where we have to be careful about how to deal with overlap.
-   **Probability**\
    This has deep connections to counting.

I can't possibly teach you how to solve all counting problems here. But I'll try to give you some ideas. Let's go.

## Counting directly

In many problems requiring counting, we can just count.

Of course, it might not be obvious which strategies to use, or how to start. Is it just do it, consider cases, or eliminate possibilities, or another strategy? Often, we should just start and see what happens.

!!! info ""

    **Problem 120**

    Given $8$ dimes ($10$¢ coins) and $3$ quarters ($25$¢ coins), how many different amounts of money can be created using one or more of the $11$ coins?

This problem falls into the category of more straightforward. But with a twist.

This problem could work well with manipulatives.

### Rough work

It is tempting to try to be too clever and say there are $9$ possible numbers of dimes that could be used (0 through 8 inclusive).

There are $4$ possible numbers of quarters that could be used.

Since we can combine any number of dimes with any number of quarters it appears as though there are $9 \cdot 4 - 1= 35$ combinations. (We subtracted $1$ for the “$0$ and $0$” case).

What's wrong with this logic? Take a minute to think about this.

What's wrong is that there is overlap: $5$ dimes and $0$ quarters $=$ $0$ dimes and $2$ quarters. In this case, it doesn't hurt to just write them out.

### Narrated solution

We make a table that lists the value in cents of each possible combination.

Dimes

Quarters $\begin{array} {c||ccccccccc} & 0 & 1 & 2 & 3 & \!4 & 5 & 6 & 7 & 8\\ \hline\hline 0 & 0 & 10 & 20 & 30 & \!40 & \,50\, & \,60\, & \,70\, & \,80\, \\ 1 & 25 & 35 & 45 & 55 & \!65 & \,75\, & \,85\, & \,95\, & \,105\, \\ 2 & \,50\, & \,60\, & \,70\, & \,80\, & \!90 & 100 & 110 & 120 & 130 \\ 3 & \,75\, & \,85\, & \,95\, & \,105\, & \!115 & 125 & 135 & 145 & 155 \end{array}$

There are $8$ entries that appear twice in the table. The last four in the first row matched the first four in the third row. And the last four in the second row match the first four in the fourth row. Why is the overlap so regular? Think about this.

Therefore, there are $36 - 1 - 8 = 27$ different amounts of money that can be made. $\square$

Listing is a good, bonafide accounting method. But when are the lists too long? Everyone's tolerance is probably different for this kind of thing.

!!! info ""

    **Problem 121**

    Six soccer teams are competing in a tournament in Waterloo. Every team is to play three games, each against a different team. (Note that not every pair of teams plays a game together.) Judene is in charge of pairing up the teams to create a schedule of games that will be played. Ignoring the order and times of the games, how many different schedules are possible?

Thinking through the problem

This problem is significantly harder.

Try labelling the teams as A, B, C, D, E, and F, and see what you can do!

It can be really hard to know where to start. Let's try to simplify the problem just a bit.

Pick a team A.

It has to play three teams (call them B, C, and D).

Try drawing some pictures to see what is possible.

### Narrated solution

Before we answer the given question, let's determine the number of ways of choosing $2$ objects from $5$ objects and the number of ways of choosing $3$ objects from $5$ objects.

Consider $5$ objects labelled B, C, D, E, F.

The possible pairs are

BC, BD, BE, BF, CD, CE, CF, DE, DF, EF.

There are $10$ such pairs.

The possible triples are

DEF, CEF, CDF, CDE, BEF, BDF, BDE, BCF, BCE, BCD.

Again, there are $10$ such triples.

Can you see why there are the same number of pairs as triples?

We could have used binomial notation, $\dbinom{5}{2}$ and $\dbinom{5}{3}$ here, (read "$5$ choose $2$" and "$5$ choose $3$") if we knew that. But we don't have to, and maybe it overcomplicates things a bit. (If you haven't seen the "5 choose 2" notation before, stay tuned. We'll get there in a bit.)

Label the six teams A, B, C, D, E, and F.

Let's start by considering team A.

Team A plays $3$ games, so we must choose $3$ of the remaining $5$ teams for A to play.

There are $10$ ways to do this.

Without loss of generality, we pick one of these sets of $3$ teams for A to play; say A plays B, C, and D.

We'll keep track of everything by drawing diagrams, joining the teams that play each other with a line. Finding the right kind of visual representation can often really help in these kinds of problems: Draw a **useful** diagram.

Thus far, we have

![A is connected with a line to each of B, C, and D.](../../../assets/cemc/problem-solving/01365599-problem121-1.svg)

After we've drawn this initial diagram, it makes sense to introduce some cases, but how?

Look at B, C, and D.

There are two possible cases: either none of B, C, and D play each other, or at least one pair of B, C, and D plays each other.

#### Case 1: None of the teams that play A play each other

In the configuration, each of B, C, and D play two more games. They already play A and cannot play each other, so they must each play E and F. This gives a new configuration.

![We have lines AB, AC, AD, BE, BF, CE, CF, DE, and DF. That is, each team has 3 lines connected to it.](../../../assets/cemc/problem-solving/8de73421-problem121-2.svg)

No further choices are possible.

How many configurations are there in this case?

There are $10$ possible schedules in this type of configuration. These $10$ combinations come from choosing the $3$ teams that play A. After that, everything is fixed.

We have shown A playing B, C, and D. We could draw a similar diagram with A playing B, C, and E; with A playing B, C, and F; and so on.

#### Case 2: Some of the teams that play A play each other

Here, at least one pair of the teams that play A play each other.

Given the teams B, C, and D playing A, there are $3$ possible pairs: BC, BD, and CD.

We pick one of these pairs, say BC.

![We have lines AB, AC, and AD, as well as line BC.](../../../assets/cemc/problem-solving/f27a9237-problem121-3.svg)

This gives $10 \times 3 = 30$ configurations so far. ($10$ choices for the $3$ teams to play A, and $3$ choices for the pair of teams that play A that also play each other.)

It is now not possible for B or C to also play D. Try drawing out what would happen if C played D by introducing teams E and F and see who they could play and how many games are remaining. Take a mintue to do this now.

So far, A has played $3$ games, B and C have each played $2$ games, and D has played $1$ game.

B and C must play $1$ more game and cannot play D or A.

Thus, they must play E and F in some order.

There are $2$ possible ways to assign these games: BE and CF, or BF and CE.

This gives $30 \times 2 = 60$ configurations so far.

Suppose that B plays E and C plays F.

![We now have lines AB, AC, AD, BC, BE, and CF.](../../../assets/cemc/problem-solving/5162f1a8-problem121-4.svg)

So far, A, B, and C each play $3$ games and E, F, and D each play $1$ game.

The only way to complete the configuration is to join D, E, and F in pairs.

![We know have lines AB, AC, AD, BC, BE, CF, DE, DF, and EF. So each team has 3 games.](../../../assets/cemc/problem-solving/3c034694-problem121-5.svg)

Therefore, there are $60$ possible schedules in this case.

#### Putting it all together

In total, there are $10+60=70$ possible schedules. $\square$

What strategies did we use here? We considered cases, and we worked systematically.

In this problem, there is no really sophisticated mathematical content. But careful, careful thinking is paramount.

Before moving on, I want to make one further comment about the diagrams here. In many of the diagrams, we chose a possibility for the teams at play and used this specific instance to represent the general possibility.

### Written solution

See the side navigation for a formal written solution to Problem 121.

!!! info ""

    **Problem 122**

    In the diagram, determine the number of paths that follow the arrows and spell the word WATERLOO.

    ![1 W; 2 A's; 3 T's; 4 E's; 3 R's; 2 L's; 1 O laid out in a diamond with 2 arrows from each letter to the letters below (a SE arrow and a SW arrow) except for the outer E's, R's, and L's which each have a single arrow to the letter below; the O at the bottom of the diamond also has a single arrow to a final O.](../../../assets/cemc/problem-solving/79a6a121-problem122-1.svg)

Counting paths is a type of problem that comes up with some frequency.

### Rough work

In the diagram, every path that starts at the top and follows to the bottom spells the word WATERLOO. Therefore, we count the total number of paths from the top to the bottom.

There is one path leading from W to each of the A's.

The number of paths leading to a given letter below the A's is the sum of the numbers of paths leading to the two letters above the given letter which lead directly to the given letter.

![W, both A's, and the outer two T's each have a single path to them. The middle letter T has 2 paths, since you can get there from either A.](../../../assets/cemc/problem-solving/412a6af4-problem122-3-alt.svg)

This is a key fact and the key to answering many problems like this.

Why is this true?

It's true because every path leading to a given letter must go through exactly $1$ of the letters above, pointing to that given letter. For example, look at the second E from the left in the row of E's. Any path through that E must come from the leftmost T or the middle T above it. There is $1$ way to get the leftmost T and $2$ to get to the middle T. And so $1+2=3$ ways to get to that second E from the left.

We calculate the number of paths leading to each letter in the grid by proceeding downwards through the grid.

![W has 1 path; A's have 1 path each; outer T's have 1 and inner T has 2; outer E's have 1 and inner 2 E's have 3; outer R's have 4 and inner R has 6; both L's have 10; O has 20; second O has 20.](../../../assets/cemc/problem-solving/e1edc011-problem122-5.svg)

At the end, we see that there are $20$ paths that spell WATERLOO.

What mathematical object does this remind you of?

Pascal's Triangle hopefully. And there are a number of Pascal's Triangle entries in the grid too. Can you reframe Problem 122 as a different kind of counting problem?

We can look at each path as a sequence of $7$ arrows: $3$ of these arrows have to be southeast arrows, $3$ have to be southwest arrows, and the final arrow is a south arrow. The possible paths are formed by arranging the $3$ southeast and $3$ southwest arrows to form the first $6$ steps of the path.

This means that we can define a particular path by choosing $3$ of the first $6$ steps to be southeast arrows and filling in the rest of these $6$ steps with southwest arrows and putting the south arrow on the end. For those familiar with this language, this means that there are $\dbinom{6}{3}$ paths. Note that $\dbinom{6}{3}$ does indeed equal $20$.

!!! info ""

    **Problem 123**

    Lynne is tiling her long and narrow rectangular front hall. The hall is $2$ tiles wide and $13$ tiles long. She is going to use exactly $11$ black tiles and exactly $15$ white tiles. Determine the number of distinct ways of tiling the hall so that no two black tiles are adjacent (that is, share an edge).

Counting configurations with some specific rules is a common thing to have to do. One thing that I try to keep in mind is how to simplify a problem into one that is easier to write down or handle on paper.

### Converting the problem

We picture the floor as having $2$ rows and $13$ columns.

![](../../../assets/cemc/problem-solving/6994eb05-problem123-1.svg)

We solve the problem by determining the number of ways in which we can choose the $11$ tiles to be black and make the remaining tiles white. The answer is, unfortunately, not $\dbinom{26}{11}$, since there are restrictions. (And some of the $\dbinom{26}{11}$ configurations would also not be aesthetically pleasing.)

Since no $2$ black tiles are to be adjacent, then it cannot be the case that both tiles in any column are black.

![](../../../assets/cemc/problem-solving/5ede0d3c-problem123-2.svg)

Thus, each of the $13$ columns has $0$ black tiles or $1$ black tile.

Since there are to be $11$ black tiles, then $11$ columns will have $1$ black tile and $2$ columns will have no black tiles.

We denote each column with no black tiles with an E. If a column has $1$ black tile, it is either the top tile—we denote this kind of column T—or the bottom tile—denoted B—as shown.

![For example, the first column has no black, so is labelled E; the second column has black at the top: T; and the third column has black to the bottom: B.](../../../assets/cemc/problem-solving/86eeab36-problem123-4.svg)

Since no $2$ black tiles are adjacent, then there cannot be adjacent columns both having the top tile black or both having the bottom tile black.

![That is, we cannot have a configuration with TT or BB.](../../../assets/cemc/problem-solving/6069ba37-problem123-5.svg)

So, the given problem is equivalent to determining the number of strings, or sequences, of $13$ letters (one for each column), where each letter is E, T, or B, with exactly two E's (for the empty columns), and with the property that there are not two (or more) consecutive T's or two (or more) consecutive B's.

![For example, we could have the sequence E T B T B E T B T B T B T.](../../../assets/cemc/problem-solving/97e4769a-problem123-6.svg)

We count the number of such sequences by considering a number of cases.

Before considering these cases, we note that whenever there is a block of consecutive T's and B's, then there are exactly two possible configurations for this block. This is because the first letter, for which there are $2$ choices, determines the second letter (since there cannot be consecutive T's or B's) which determines the third letter, and so on. The blocks are either TBTB, and so on, or BTBT and so on.

It turns out that the number of these blocks is a key consideration. Try playing here a bit. I'm going to consider the positions of the E's and the resulting number of blocks.

### Narrated solution

#### Case 1: Two E's together; EE at one end of the sequence

There are $2$ possible locations for the EE, at either end of the sequence.

In either case, there is $1$ block of T's and B's.

There are $2$ possible configurations for single resulting block of T's and B's.

And so in this case, there are $2 \times 2 = 4$ sequences.

#### Case 2: Two E's together; EE not at the end of the sequence

There are $10$ possible locations for the EE in this case, starting in any column from the 2nd column to the 11th column.

In this case, there are $2$ blocks of T's and B's: one on each side of the EE.

There are $2$ possible configurations for each of these blocks, and so there are $10 \times 2 \times 2 = 40$ sequences.

#### Case 3: Two E's separate; one at each end of the sequence

Here, the position of the E's are fixed.

In this case, there is only $1$ block of T's and B's.

And so there are $2$ such sequences.

#### Case 4: Two E's separate; one at an end of the sequence, one not at an end

There are $2$ possible locations for the E that is at an end of the sequence.

There are then $10$ possible locations for the E that is not at an end: it can't be at either end, or next to the E that is at an end.

There are $2$ blocks of T's and B's, and $2$ possible configurations for each of these.

So, there are $2 \times 10 \times 2 \times 2 = 80$ such sequences.

#### Case 5: Two E's separate; neither at an end of the sequence

Here there are $45$ possible locations for the E's. Take a moment to try to convince yourself of this.

For each of these pairs of locations, there are $3$ blocks of T's and B's: to the left of the first E, between the two E's, and to the right of the second E.

There are $2$ possible configurations for each block.

In this case, there are $45 \times 2 \times 2 \times 2 = 360$ sequences.

#### Putting it all together

Combining all of the cases, we see that there are $4+40+2+80+360=486$ possible sequences, and so $486$ possible ways of tiling the floor. $\square$

What is important about this problem?

<!-- -->

1.  The idea of converting to strings of letters is actually a bit more concrete in my opinion.
2.  The analysis of the conditions on the strings.
3.  How to manage the various cases and how to count within each case.

As always, the actual final answer is somehow less important than the method we used to get there.
