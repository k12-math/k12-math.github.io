---
title: "Lesson 8: Revisiting Independent Events"
source: "https://courseware.cemc.uwaterloo.ca/27/96/assignments/1001"
course: "Grade 7/8 Mathematics"
---

# Lesson 8: Revisiting Independent Events

## Try This

### Independence

!!! info ""

    Suppose that six coins are tossed at the same time. How many possible outcomes are there?

There is more than one way to answer this question, depending on how you interpret it.

Do you consider the following two outcomes different?

![](../../../assets/cemc/grade-7-8-mathematics/7f77cb86-Indep1-1-1.svg)

![](../../../assets/cemc/grade-7-8-mathematics/23215b50-Indep1-2-1.svg)

If the coins land looking like the first picture, then we have five heads and one tail. If instead, the coins land looking like the second picture, then we still have five heads and one tail, but it is a different coin that came up heads.

![](../../../assets/cemc/grade-7-8-mathematics/2f9c0ccd-Indep1-1-2.svg)

![](../../../assets/cemc/grade-7-8-mathematics/9f538090-Indep1-2-2.svg)

How many outcomes you count might depend on whether you count this as one outcome or two different outcomes. Specifically, are you thinking that you can tell the coins apart?

If we want to distinguish the coins so that we know which coin comes up tails, then we can always number them in some way. We assume that each of the six coin tosses is **independent** of each other toss which means that the outcome of one toss does not affect any other toss.

If the tosses are independent, then we can instead toss a single coin six times in a row and record the outcomes, in order.

![](../../../assets/cemc/grade-7-8-mathematics/47342251-Indep2-1.svg)

![](../../../assets/cemc/grade-7-8-mathematics/534f1a6f-Indep2-2.svg)

Tossing one coin repeatedly will not change the probability that any particular toss will come up heads or tails.

### Lesson Goals

<!-- -->

-   Review how to calculate probabilities of independent events using lists, tables, and tree diagrams.

-   Explore how to count the number of

    <!-- -->

    -   outcomes, and
    -   favourable outcomes

    when a visual solution would be more difficult.

### Try This!

Six coins are tossed at the same time.

<!-- -->

1.  How many possible outcomes are there?
2.  Are all possible outcomes equally likely to occur?
3.  What is the probability that exactly three of the coins come up heads?

We discussed how there may be more than one way to answer the first question here. Perhaps think about how many different ways you could answer this question.

Think about this problem, then move on to the next part of the lesson.

## Counting Total Possible Outcomes

### Example 1

!!! info ""

    How many possible outcomes are there when a coin is tossed and a standard $6$-sided die is rolled?

??? success "Solution"

    Now this question may be very familiar at this point. There are many ways to create a visual aid to help answer this question. You can create a list of the outcomes. It is a good idea to do so in some particular order so that you can be sure that you don't miss any.

    **Create a List**

    <!-- -->

    -   $1$, H
    -   $2$, H
    -   $3$, H
    -   $4$, H
    -   $5$, H
    -   $6$, H
    -   $1$, T
    -   $2$, T
    -   $3$, T
    -   $4$, T
    -   $5$, T
    -   $6$, T

    Here we list the outcomes by writing down all outcomes that include rolling a $1$ and then all outcomes and include a $2$, and so on. We find that there are $12$ outcomes in total.

    Instead, we could make a table. We list all possible outcomes for the die in the leftmost column and all possible outcomes for the coin in the top-most row.

    **Create a Table**

    |   | H | T |
    | --- | --- | --- |
    | $1$ |   |   |
    | $2$ |   |   |
    | $3$ |   |   |
    | $4$ |   |   |
    | $5$ |   |   |
    | $6$ |   |   |

    Then we see that there are $12$ empty entries in this table, each of which corresponds to one of the outcomes.

    Yet another option would be to make a tree diagram. We can use the first level of the tree to indicate the 6 possible outcomes of the die and the second level to indicate the possible outcomes of the coin toss.

    **Create a Tree**

    ![A tree where the first level has the numbers one through 6 and from each of those on the second level has heads and tails.](../../../assets/cemc/grade-7-8-mathematics/eb5c0fba-Ex1.svg)

    These might seem like different approaches to counting the outcomes, but notice that they all provide us with a similar way to organize the outcomes.

    They all show the following:

    <!-- -->

    -   There are $6$ possible outcomes for the roll of the die.
    -   Independent of the outcome of the die, there are $2$ possible outcomes for the coin toss.
    -   Therefore, there are $6 \times 2$ or $12$ possible outcomes in total.

    If you think about it, we should be able to count how many outcomes there must be without actually creating one of these visual aids.

### Check Your Understanding 1

#### Question — Step 1

A spinner divided into equal, yellow, blue, and red sections is spun and a $4$-sided die is rolled.

<!-- -->

1.  Identify the number of outcomes of the spinner.
2.  Identify the number of outcomes of the die.
3.  Represent the outcomes of the experiment using a tree.

#### Answer — Step 1

<!-- -->

1.  $3$
2.  $4$
3.  ![From a starting point, there are three branches for the spinner and from each of those branches four branches for the die.](../../../assets/cemc/grade-7-8-mathematics/259c7478-DP3b-04-CYU1-1.png)

#### Feedback — Step 1

There are $3$ possible outcomes when the spinner is spun and $4$ possible outcomes when the die is rolled.

Notice in the tree that the number of branches corresponds to the number of outcomes at each level.

#### Question — Step 2

Identify the number of possible outcomes.

![The same tree where the spinner branches are labelled Y, B, and R and each of the die branches is labelled 1 through 4.](../../../assets/cemc/grade-7-8-mathematics/9e517004-DP3b-04-CYU1-2.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/bssyqwzg](https://ggbm.at/bssyqwzg)</small>

#### Answer — Step 2

$12$

#### Feedback — Step 2

Since there are $3$ possible outcomes for the spinner and $4$ possible outcomes for the die, the total number of possible outcomes is $3\times 4 = 12$.

#### Online Version

[https://ggbm.at/bssyqwzg](https://ggbm.at/bssyqwzg)

### Example 2

!!! info ""

    How many possible outcomes are there when the following two spinners are spun? Can you count these outcomes without actually listing all of them or representing them all in a table or a tree?

    ![A spinner split into 10 equally spaced areas with each area labelled from one to ten.](../../../assets/cemc/grade-7-8-mathematics/afe75c5a-Ex2-2.svg)

    ![A spinner with eight equally spaced areas each labelled with the letters A through J](../../../assets/cemc/grade-7-8-mathematics/e0d433cb-Ex2-1.svg)

??? success "Solution"

    If you tried to answer this question using a list, a table, or a tree diagram, then you may have discovered pretty quickly that this would be a larger list of outcomes than we normally work with.

    **Create a list?**

    <!-- -->

    -   $1$, A
    -   $2$, A
    -   $3$, A
    -   $\vdots$
    -   $1$, B
    -   $2$, B
    -   $3$, B
    -   $\vdots$
    -   $\ldots$
    -   $\ldots$
    -   $\ldots$
    -   $\ddots$

    **Create a table?**

    |   | A | B | $\ldots$ |
    | --- | --- | --- | --- |
    | $1$ |   |   |   |
    | $2$ |   |   |   |
    | $3$ |   |   |   |
    | $\vdots$ |   |   |   |

    **Create a tree?**

    ![A tree diagram showing the first 3 branches of the possible outcomes.](../../../assets/cemc/grade-7-8-mathematics/4dec0371-Ex2Tree-adjusted.svg)

    We can still use visual aids, as usual, but it might be more of than it's worth here. Let's focus on the incomplete list for a moment. We're not making one long list of outcomes, one after the other, but instead arranging them to look a lot like our table with rows and columns. Let's not finish listing all of the outcomes, but think about what it would look like if we did. If we finished the list according to this plan, then how many rows would we have in total?

    **Creating a list**

    <!-- -->

    -   $1$, A
    -   $2$, A
    -   $3$, A
    -   $\vdots$
    -   $1$, B
    -   $2$, B
    -   $3$, B
    -   $\vdots$
    -   $1$, C
    -   $2$, C
    -   $3$, C
    -   $\vdots$
    -   $\ldots$
    -   $\ldots$
    -   $\ldots$
    -   $\ddots$

    Well, the rows correspond to the numbers $1$, $2$, $3$, and so on. Since the first spinner has sections $1$ – $10$, we would have $10$ rows in total.

    If we finished the list according to this plan, then how many columns would we have in total?

    Well, the columns corresponding to the letters A, B, and so on. Since the second spinner has sections A – H, we would have $8$ columns in total.

    Of course, $10$ groups of $8$ means $10$ times $8$, or $80$ items in total. Therefore, there are $80$ possible outcomes in total.

#### Summary

Now let's summarize what we did to solve the last problem.

There are

<!-- -->

-   $10$ possible outcomes for the first spinner, and
-   $8$ possible outcomes for the second spinner.

The number of possible outcomes, in total, is

$$
10 \times 8 = 80
$$

As long as we are careful with our counting, we can use this multiplication trick to count the possible outcomes of an experiment without actually writing down a single outcome.

### Check Your Understanding 2

#### Question

A marble is drawn from a bag of $7$ different coloured marbles and a spinner, divided into $7$ sections is labelled $1$ to $7$, is spun.

Calculate the total number of possible outcomes of the experiment.

??? success "Answer"

    $49$

    **Feedback**

    Since there are

    <!-- -->

    -   $7$ possible outcomes for the bag of marbles, and
    -   $7$ possible outcomes for the spinner

    the number of possible outcomes is

    $$
    7 \times 7 = 49
    $$

## Counting Favourable Outcomes

### Example 3

!!! info ""

    A coin is tossed and a standard die is rolled.

    How many different ways can we toss a head and roll a prime number?

??? success "Solution"

    If we create a tree diagram which displays all possible outcomes, then we can answer the question using the information found in the tree. Since the roll and the toss are independent, we can think of performing them in any order that we would like. Since there are $6$ possible outcomes for the die roll, and for each of these, there are $2$ possible outcomes for the coin toss, the following tree displays all possible outcomes.

    ![A tree diagram with the first row showing the possible dice outcomes and second row showing the coin flip outcomes.](../../../assets/cemc/grade-7-8-mathematics/fd13986d-Ex3-1.svg)

    Now this shows every different thing that could happen.

    We need to count how many outcomes have

    <!-- -->

    -   the die rolling a prime number, and
    -   the coin tossing a head.

    Based on the order we chose for our tree, we will count the outcomes that first have the die rolling the prime number, and then how the coin tossing a head. Notice that there are three outcomes of this kind.

    ![From the 3 ways of rolling a prime number, there are 3 paths to tossing a head.](../../../assets/cemc/grade-7-8-mathematics/bc3a8789-Ex3-3.svg)

    Therefore, there are $3$ different ways to toss a head and roll a prime number.

    Now could you have determined this number without creating a tree or any other visual aid?

### Check Your Understanding 3

#### Question — Step 1

A spinner divided into equal yellow, blue, and red sections is spun and a fair coin is tossed.

How many different ways can you land on red and toss tails?

Start by answer the following three questions:

<!-- -->

1.  Identify the number of outcomes of the spinner.
2.  Identify the number of outcomes of the coin.
3.  Represent the outcomes of the experiment using a tree.

#### Answer — Step 1

<!-- -->

1.  $3$
2.  $2$
3.  ![From a starting point three branches are drawn for the spinner and from each of those points two branches are drawn for the coin.](../../../assets/cemc/grade-7-8-mathematics/712a1e9a-DP3b-04-CYU3-1.png)

#### Feedback — Step 1

There are $3$ possible outcomes when the spinner is spun and $2$ possible outcomes when the coin is tossed.

Notice that in the tree the number of branches corresponds to the number of outcomes at each level.

#### Question — Step 2

Select the favourable outcomes.

[:material-image-outline: Figure: The same tree but the spinner nodes are labelled Y, B, and R and each of the coin nodes is labelled T and H. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/DP3b/04/DTT/DP3b-04-CYU3-2.jpg){ .figure-link }

#### Answer — Step 2

![One path exists from the starting point through the node labelled R and then to the node labelled T.](../../../assets/cemc/grade-7-8-mathematics/4b8b9b83-DP3b-04-CYU3-3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/g7ds8cer](https://ggbm.at/g7ds8cer)</small>

#### Feedback — Step 2

In the first level of the tree, select the point that represents the spinner landing on red.

In the second level of the tree, extend the path from the first level of the tree by selecting the point that represents tossing tails.

#### Question — Step 3

Identify the number of favourable outcomes.

#### Answer— Step 3

$1$

#### Feedback— Step 3

Since there is $1$ way to land on red and $1$ way to toss tails, there is $1\times 1 =1$ way to land on red and toss tails.

#### Online Verison

[https://ggbm.at/g7ds8cer](https://ggbm.at/g7ds8cer)

### Example 4

!!! info ""

    The following two spinners are spun.

    ![A spinner split into 10 equally spaced areas with each area labelled from one to ten.](../../../assets/cemc/grade-7-8-mathematics/afe75c5a-Ex2-2.svg)

    ![A spinner with eight equally spaced areas each labelled with the letters A through J](../../../assets/cemc/grade-7-8-mathematics/e0d433cb-Ex2-1.svg)

    How many of the $80$ possible outcomes have the first spinner landing on an even number and the second spinner landing on a vowel?

??? success "Solution"

    Count the number of outcomes that have

    <!-- -->

    -   the first spinner landing on $2$, $4$, $6$, $8$, or $10$, and
    -   the second spinner landing on A or E.

    Although we cannot list all $80$ outcomes quickly, we can list the favorable outcomes without too much trouble. If the first spinner lands on $2$, then to get a favorable outcome, the second spinner can land on either A or E. The situation is the same if the first spinner lands on $4$, $6$, $8$, or $10$ as well. Listing all favorable outcomes, we get $10$ in total.

    <!-- -->

    -   $2$, A
    -   $2$, E
    -   $4$, A
    -   $4$, E
    -   $6$, A
    -   $6$, E
    -   $8$, A
    -   $8$, E
    -   $10$, A
    -   $10$, E

    Of course, we don't have to worry about any cases where the first spinner lands on an odd number, so we have them all.

    Therefore, $10$ of the $80$ possible outcomes have the first spinner landing on an even number and the second spinner landing on a vowel.

#### Summary

If you think about it, we did not actually have to write down these outcomes in order to count them.

<!-- -->

-   $2$, A
-   $2$, E
-   $4$, A
-   $4$, E
-   $6$, A
-   $6$, E
-   $8$, A
-   $8$, E
-   $10$, A
-   $10$, E

<!-- -->

-   There are $5$ ways to land on an even number.
-   There are $2$ ways to land on a vowel.

Thus, we get $5$ groups with $2$ outcomes in each.

Therefore, there must be $5 \times 2$ or $10$ favourable outcomes in total.

This multiplication strategy allows us to get the number $10$ without writing any outcomes down. As usual, this will be most helpful when there are too many outcomes to write down quickly.

### Check Your Understanding 4

#### Question

A ticket is drawn from a bag of $5$ tickets labelled $1$ to $5$ and a spinner, divided into $7$ sections labelled $1$ to $7$, is spun.

How many different ways can you draw an odd number from the bag of tickets and spin a number that is divisible by $4$ on the spinner?

??? success "Answer"

    $3$

    **Feedback**

    We need to count the number of ways to

    <!-- -->

    -   draw an odd number from the bag of tickets, and
    -   spin a number that is divisible by $4$ on the spinner.

    Since there are $3$ ways to draw an odd number and $1$ way to spin a number that is divisible by $4$, there are

    $3 \times 1 = 3$

    ways to draw an odd number and spin a number that is divisible by $4$.

## Probability of Independent Events

### Example 5

!!! info ""

    The following two spinners are spun.

    What is the probability that the first spinner lands on an even number and the second spinner lands on a vowel?

    ![A spinner split into 10 equally spaced areas with each area labelled from one to ten.](../../../assets/cemc/grade-7-8-mathematics/afe75c5a-Ex2-2.svg)

    ![A spinner with eight equally spaced areas each labelled with the letters A through J](../../../assets/cemc/grade-7-8-mathematics/e0d433cb-Ex2-1.svg)

??? success "Solution"

    Since we are now dealing with probabilities, we need to note that the first spinner is divided into $10$ sections that are equal in size, and the second spinner is divided into $8$ sections that are equal in size.

    For our solution, note that we've basically done all of the work for this problem already. First, we know how to count the total number of possible outcomes.

    **Total Number of Possible Outcomes**

    <!-- -->

    -   $10$ possible outcomes for the first spinner
    -   $8$ possible outcomes for the second spinner

    Therefore, the total number of possible outcomes is

    $$
    8 \times 10 = 80
    $$

    Note that all $80$ outcomes are equally likely to occur.

    Second, we also know how to count the number of favourable outcomes. Favourable here means landing on an even number and a vowel.

    **Number of Favourable Outcomes**

    <!-- -->

    -   $5$ ways to spin an even number
    -   $2$ ways to spin a vowel

    Therefore, the number of favourable outcomes is

    $$
    5 \times 2 = 10
    $$

    Therefore, the probability of landing on an even number and a vowel is $\dfrac{10}{80}$ or $\dfrac{1}{8}$.

    Using this counting technique, we can now calculate probabilities without writing down any outcomes.

### Check Your Understanding 5

#### Question — Part 1

A $6$-sided die with numbers $1$ to $6$ on its faces is rolled and a ticket is drawn from a bag of $9$ tickets labelled $1$ to $9$.

What is the probability of rolling a number that is divisible by $4$ and drawing a number that is divisible by $5$? We will answer this question over parts.

First, determine the following:

<!-- -->

a.  Number of possible outcomes for the die.
b.  Number of possible outcomes for the bag of tickets.
c.  The total number of possible outcomes.

#### Answer — Part 1

<!-- -->

a.  $6$
b.  $9$
c.  $54$

#### Feedback — Part 1

There are $6$ outcomes for the $6$-sided die and $9$ for the bag of $9$ tickets. Therefore, there are $6\times 9 = 54$ possible outcomes.

#### Question — Part 2

Determine the total number of favourable outcomes by determining the following:

<!-- -->

a.  Number of ways to roll a number that is divisible by $4$.
b.  Number of ways to draw a number that is divisible by $5$.
c.  The total number of favourable outcomes.

#### Answer — Part 2

<!-- -->

a.  $1$
b.  $1$
c.  $1$

#### Feedback — Part 2

There is $1$ way to roll a number that is divisible by $4$ and, $1$ way to draw a number that is divisible by $5$.

Therefore, there are $1\times 1 = 1$ favourable outcomes.

#### Question — Part 3

Using the prior parts, determine the probability of rolling a number that is divisible by $4$ and drawing a number that is divisible by $5$.

#### Answer — Part 3

$\dfrac{1}{54}$

#### Feedback — Part 3

The probability is $\dfrac{1}{54}$.

#### Online Version

[https://ggbm.at/usxcnuvu](https://ggbm.at/usxcnuvu)

### Example 6

!!! info ""

    There are $8$ marbles in a bag: $5$ red and $3$ green.

    One marble is drawn from the bag, and then replaced, and then a second marble is drawn.

    What is the probability of drawing a green marble and then a red marble?

??? success "Solution"

    This type of question may be familiar to you, but let's attempt to solve the problem just by counting outcomes. If the red marbles are all identical, and the green marbles are all identical, then there will appear to be $4$ possible outcomes. Since there are $2$ different colors for the first marble and $2$ different colors for the second marble drawn, we get four different-looking outcomes.

    <!-- -->

    -   Red, Red
    -   Red, Green
    -   Green, Red
    -   Green, Green

    However, if you think about it, these outcomes are not all equally likely to occur.

    So let's try and count in a way that will produce equally likely outcomes.

    **Total Number of Possible Outcomes**

    <!-- -->

    -   $8$ possible marbles on the first draw.
    -   $8$ possible marbles on the second draw.

    There are $64$ possible, equally likely, outcomes, some of which will look the same to us. How many of these $64$ outcomes are favorable, which means has us drawing green and then red?

    **Number of Favourable Outcomes**

    <!-- -->

    -   $3$ ways to draw green on the first draw.
    -   $5$ ways to draw red on the second draw since draw 2 has the exact same setup as draw 1.

    There are $15$ favourable outcomes.

    Therefore, the probability of drawing a green marble and then a red marble is $\dfrac{15}{64}$.

### Example 7

!!! info ""

    What is the probability of getting at least $3$ heads in $4$ tosses of a fair coin?

??? success "Solution"

    First, how many possible outcomes are there for 4 coin tosses? Let's try and count them. Well, if we divide the $4$ tosses into $2$ groups of $2$, we know that there are $4$ possible outcomes for the first $2$ tosses: heads heads, heads tails, tails heads, and tails tails.

    And there are the same $4$ possible outcomes for the last $2$ tosses.

    **Total Number of Possible Outcomes**

    <!-- -->

    -   $4$ possible outcomes for the first two tosses.
    -   $4$ possible outcomes for the last two tosses.

    There are $16$ possible outcomes for the four tosses.

    Note that since we have a fair chance of tossing heads or tails each time, all $16$ outcomes are equally likely to occur. If you're not convinced with this counting, then you can always have a look at this table, which shows how to combine the possibilities for the first $2$ tosses with the second $2$ tosses to get the different ways for $4$ tosses.

    |   | HH | HT | TH | TT |
    | --- | --- | --- | --- | --- |
    | HH | HH HH | HH HT | HH TH | HH TT |
    | HT | HT HH | HT HT | HT TH | HT TT |
    | TH | TH HH | TH HT | TH TH | TH TT |
    | TT | TT HH | TT HT | TT TH | TT TT |

    Now let's try and count the favorable outcomes. Actually, here, if you think about it, there are so few that we might as well just list them.

    **Total Number of Favourable Outcomes**

    To get at least $3$ heads, this means you either get

    <!-- -->

    -   $4$ heads: HHHH
    -   $3$ heads: THHH, HTHH, HHTH, HHHT

    There are $5$ favourable outcomes.

    Therefore, the probability of getting at least $3$ heads is $\dfrac{5}{16}$.

## Further Examples

### Try This Problem Set Up

!!! info ""

    Six fair coins are tossed at the same time.

    <!-- -->

    1.  How many possible outcomes are there?
    2.  Are all possible outcomes equally likely?
    3.  What is the probability that exactly three coins come up heads?

#### Strategy

If you think about it, you could come up with different answers for Question 1, and this will, of course, affect what happens in Question 2. Let's assume for a second that we can't tell the coins apart. Then how many different-looking outcomes could we see when we toss the $6$ coins?

<!-- -->

-   $6$ heads
-   $5$ heads
-   $4$ heads
-   $3$ heads
-   $2$ heads
-   $1$ head
-   $0$ heads

We see all the different possibilities for the number of heads. Now, if you think about it, this is an exhaustive list. $1$ of the $7$ things has to happen. But unfortunately, if we take these to be our $7$ outcomes, we'll find that these are not equally likely to occur. So this might make it tough to calculate the probabilities.

If instead, we think about being able to tell these coins apart, or even tossing $1$ coin $6$ times so that we have a nice order, then we can start listing equally-likely outcomes. There is exactly $1$ outcome that shows $6$ heads, but there are actually $6$ different outcomes that would show $5$ heads and $1$ tail.

<!-- -->

-   HHHHHH
-   HHHHHT, HHHHTH, HHHTHH, HHTHHH, HTHHHH, THHHHH
-   and so on

Now this list is already starting to get long, and you'll see it'll get much worse as you continue through this list. So let's take the approach of the equally-likely outcomes, but let's try and count them in a different way.

#### Solution — Using a Pattern

Now let's think about this Try This problem, not as a single problem, but more as a family of problems.

If we toss an even number of coins, then we can ask what is the probability that exactly half come up heads. In our specific example, we have $6$ coins, and we ask what the probability is that $3$ come up heads. The easiest case to consider is when we toss only $2$ coins. So what is the probability, in this case, of getting exactly $1$ head?

Well, we already know that there are $4$ equally-likely outcomes when we toss $2$ fair coins. And exactly $2$ of these outcomes have exactly $1$ head showing.

The second-easiest case to consider is when we toss $4$ coins. What is the probability of getting exactly $2$ heads? We have seen that there are $16$ equally likely outcomes when we toss $4$ fair coins, and it's not too hard to count how many of these outcomes have exactly $2$ heads. There are $6$ of them in total.

Now, have a look at the first two rows in this table. Do you notice any patterns forming in the columns? Take a minute to think about what might come next if we consider $6$ coins.

| Number of Coins | Total Number of Outcomes | Number of Favourable Outcomes | Probability |
| --- | --- | --- | --- |
| $2$ | $4$ (HH, HT, TH, TT) | $2$ (HT, TH) | $\frac{2}{4}$ |
| $4$ | $16$ (HHHH, HHHT, …) | $6$ (HHTT, HTHT, ...) | $\frac{6}{16}$ |

You may have determined that the correct number of outcomes for $6$ coin tosses is $64$.

| Number of Coins | Total Number of Outcomes | Number of Favourable Outcomes | Probability |
| --- | --- | --- | --- |
| $2$ | $4$ (HH, HT, TH, TT) | $2$ (HT, TH) | $\frac{2}{4}$ |
| $4$ | $16$ (HHHH, HHHT, …) | $6$ (HHTT, HTHT, ...) | $\frac{6}{16}$ |
| $6$ | ${16 \times 4 =} 64$ | $20$ | $\frac{20}{64}$ |

It turns out that there is a nice pattern here. To get from one row to the next, in this column, you just have to multiply by $4$. Now we don't want to just trust that this pattern would continue, so let's try and think about why this makes sense.

So for our particular example, we can split $6$ coin tosses into $4$ first tosses, followed by $2$ final tosses. We know that there are $16$ ways that the first $4$ coins can land, and we know that there are $4$ ways that the last $2$ coins can land. Multiplying these two numbers, we find there must be $16 \times 4 = 64$ ways for the $6$ coins to land. So each time we add $2$ more coins to the pot, we're essentially multiplying the number of outcomes by $4$ for this same reason.

Now, let's look at the favorable outcomes column. It might be unlikely that you managed to find the right answer for the number of favorable outcomes just using some patterning. It turns out that there are $20$ outcomes that have exactly $3$ tosses coming up heads. That is, exactly $20$ out of $64$ equally likely outcomes have exactly three tosses coming up heads.

Is that what you found? Perhaps now try and write them down to confirm.

### Example 8

!!! info ""

    There are $8$ marbles in a bag: $5$ red and $3$ green.

    One marble is drawn from the bag, and then replaced, and then a second marble is drawn.

    What is the probability of drawing a green marble and then a red marble?

??? success "Solution"

    <!-- -->

    -   There are $8\times 8$ or $64$ equally likely outcomes.
    -   There are $3 \times 5$ or $15$ favourable outcomes.

    This results in a probability of $\dfrac{3\times 5}{8 \times 8}$.

    Now I want to study this number a little bit. Perhaps there are too many equally-likely outcomes to nicely list them on a tree or in a table or list, but let's create a more manageable tree diagram in a slightly different way than usual.

    We know that there are $4$ different-looking outcomes to this experiment. We know that we can either pick a red marble or a green marble on the first draw. We indicate these two possibilities using branches at the first level of our tree, but we know that we do not have the same chance of drawing a red or a green marble, so we indicate this bias by placing the two different probabilities on the appropriate branches.

    ![On the tree, from the center point one line leads to red and has a probability of 5 over 8,. The other line leads to green and has probability 3 over 8.](../../../assets/cemc/grade-7-8-mathematics/fb14b4bf-Ex8-2.svg)

    We have a $\dfrac{5}{8}$ chance of drawing red on the first draw, and we have a $\dfrac{3}{8}$ chance of drawing green on the first draw.

    Now how do we complete the second level of the tree?

    These two draws are independent. And so the picture is the same for the second draw. Independent of what we drew on round 1, we will have a $\dfrac{5}{8}$ chance of drawing red on the second draw, and a $\dfrac{3}{8}$ chance of drawing green on the second draw.

    ![](../../../assets/cemc/grade-7-8-mathematics/e2ad1ca7-Ex8-5.svg)

    Now let us look at the completed tree. When we traveled down the path of the tree that corresponds to the event, drawing green, then red, then we pass the two probabilities, $\dfrac{3}{8}$ and $\dfrac{5}{8}$.

    ![](../../../assets/cemc/grade-7-8-mathematics/80cbc136-Ex8-6.svg)

    If we multiply these two fractions, then notice that we get the probability of the event.

    Probability of Green, Red $= \dfrac{3}{8} \times \dfrac{5}{8} {= \dfrac{3\times 5}{8 \times 8}}$

    If you wanted to find the probability of drawing first green, then green on the second draw, then what might you do?

    Well, if we travel down the path of the tree that corresponds to the event green, then green, then we pass the two probabilities,$\dfrac{3}{8}$ and $\dfrac{3}{8}$.

    ![](../../../assets/cemc/grade-7-8-mathematics/bc2c8e37-Ex8-7.svg)

    If we multiply these two fractions, we will again get the correct probability of this event.

    Probability of Green, Green $= \dfrac{3}{8} \times \dfrac{3}{8} {= \dfrac{3\times 3}{8 \times 8}}$

    Take some time to have a good look at this tree, and think about how to calculate the probabilities of the four different-looking outcomes that we have shown. See if these answers match what you would get if you counted the outcomes as we have throughout this lesson.

### Take It With You

Marbles of three different colours are placed in a bag.

One marble is drawn from the bag, and then **not** replaced, and then a second marble is drawn.

I drew the following tree diagram to represent the probabilities in this experiment.

![See following description.](../../../assets/cemc/grade-7-8-mathematics/2b71ab15-TIWY.svg)

From the starting node:

<!-- -->

-   Red $\dfrac{2}{6}$

    <!-- -->

    -   Red $\dfrac{1}{5}$
    -   Green $\dfrac{1}{5}$
    -   Blue $\dfrac{3}{5}$

-   Green $\dfrac{1}{6}$

    <!-- -->

    -   Red $\dfrac{2}{5}$
    -   Green $\dfrac{0}{5}$
    -   Blue $\dfrac{3}{5}$

-   Blue $\dfrac{3}{6}$

    <!-- -->

    -   Red $\dfrac{2}{5}$
    -   Green $\dfrac{1}{5}$
    -   Blue $\dfrac{2}{5}$

<!-- -->

1.  Can you explain how this tree diagram was created?
2.  Can you determine the probability of drawing a green marble and then a red marble?

## Exercises

1.  A standard six-sided die is rolled and the following spinner is spun.

    ![A six-sided die.](../../../assets/cemc/grade-7-8-mathematics/3f016c1e-Dice.svg)![A spinner split into four equally spaced regions labelled A, B, C, and D.](../../../assets/cemc/grade-7-8-mathematics/18462aaa-Q1.svg)

    <!-- -->

    a.  Without listing any particular outcomes

        <!-- -->

        i.  determine the number of possible outcomes of the experiment, and
        ii. determine how many ways there are to roll a multiple of $3$ and spin a consonant.

    b.  Make a complete list of all of the outcomes of the experiment and confirm your answers to part a).

2.  A box contains three red balls, five black balls, and seven white balls. To obtain a sample of two balls, you draw one ball at random, record its colour, replace the ball and then draw a second ball at random, and record its colour. Each ball is equally likely to be chosen on each draw.

    <!-- -->

    a.  What is the probability that you draw a red ball both times?
    b.  What is the probability that at least one of the two balls drawn is *not* black?

3.  A certain lottery is held in which participants select four integers, one at a time, from the numbers $1$ through $30$. To determine the prizewinners, if any, the organizers also select four integers, one at a time, from the same list of numbers. Participants win a Grand Prize if they hold a ticket with four numbers that match the prize-winning set selected by the organizers, in the same order.\
    *Note: The numbers may be duplicated and the order of the numbers matters.*

    <!-- -->

    a.  What is the probability of being a Grand Prize winner if you buy $1$ ticket?
    b.  How much larger is the probability from part a) if you instead buy $10$ different tickets?

4.  <!-- -->

    a.  Numbers are formed by choosing a units digit and then a tens digit at random from the ten possible digits $0$, $1$, $2$, $3$, $4$, $5$, $6$, $7$, $8$, and $9$. For example, if we choose $0$ and then $7$, then we obtain the number $70$, and if we choose $3$ and then $0$, then we obtain the number $03$ or just $3$.

        <!-- -->

        i.  How many different numbers can be formed in this way?
        ii. How many of the different numbers that can be formed are even?
        iii. How many of the different numbers that can be formed are divisible by $5$?
        iv. What is the probability that the number formed is a multiple of $10$?

    b.  Numbers are formed by first choosing a units digit at random from the ten possible digits $0$, $1$, $2$, $3$, $4$, $5$, $6$, $7$, $8$, and $9$, and then choosing a tens digit from the remaining nine digits. Answer the four questions from part a) for this new setup.

5.  The probability of tossing a head on a fair coin is $\dfrac{1}{2}$ and the probability of rolling a $1$ on a standard six-sided die is $\dfrac{1}{6}$. The probability of both events occurring is given by the product of these two probabilities:

    $$
    \left(\frac{1}{2}\right)\left(\frac{1}{6}\right) = \frac{1}{12}
    $$

    This is a specific application of a helpful fact about independent events: If the probability of Event A is $p$ and the probability of Event B is $q$, and the two events are independent, then the probability of both events occurring is given by $pq$. Use this property to answer the following questions involving tossing a fair coin and rolling a standard six-sided die.

    <!-- -->

    a.  What is the probability that the coin lands on heads and the die rolls an even number?
    b.  What is the probability that the coin lands on tails and the die rolls a multiple of $3$?
    c.  What is the probability that the die rolls a $4$ and that the coin lands on heads or tails?

6.  In the 17<sup>th</sup> century, the French nobleman Chevalier de Méré believed that the event of rolling at least one $6$ in four consecutive rolls of a standard die was more likely to occur than the event of rolling at least one pair of $6$s in twenty-four consecutive rolls of two standard dice. However, Chevalier de Méré lacked the necessary mathematical skills to show that his intuition was correct. Therefore, he asked the celebrated French mathematician Blaise Pascal to prove the result for him.

    <!-- -->

    a.  In this part, we will determine the probability of rolling at least one $6$ in four consecutive rolls of a standard die. Follow these steps to calculate the probability:

        <!-- -->

        i.  Determine the probability of *not* rolling a $6$ in one roll of a standard die.
        ii. Using the property from Question 5, determine the probability of *not* rolling a $6$ in either of two consecutive rolls of the die.
        iii. Using the property from Question 5, and your answer to part ii), determine the probability of *not* rolling a $6$ in any of four consecutive rolls of the die.
        iv. Using the complement rule, determine the probability of rolling at least one $6$ in four consecutive rolls of the die.

    b.  The probability of rolling at least one pair of $6$s in twenty-four consecutive rolls of two standard dice is approximately $49\%$. Was the intuition of Chevalier de Méré correct?

    c.  The exact value of the probability of rolling at least one pair of $6$s in twenty-four consecutive rolls of two standard dice is given by

        $$
        1 - \left(\frac{35}{36}\right)^{24} \approx 0.4914
        $$

        This may not be a probability that you can come up with on your own, but can you design an experiment that will allow you to estimate this probability?

7.  There are two different tests used to detect the presence of a particular gene. Neither test is perfectly accurate. The first test gives the correct result $90\%$ of the time and the second test gives the correct result $85\%$ of the time.

    <!-- -->

    a.  If a patient is given both tests, then what is the probability that both tests give an incorrect result?
    b.  If a patient is given both tests, then what is the probability that at least one of the tests gives the correct result?

8.  The following table shows what numbers are placed on the six faces of each of four balanced six-sided dice.

    | Die A | Die B | Die C | Die D |
    | --- | --- | --- | --- |
    | $4,~ 4,~ 4,~ 4,~ 0,~ 0$ | $3,~ 3,~ 3,~ 3,~ 3,~ 3$ | $6,~ 6,~ 2,~ 2, ~2, ~2$ | $5,~ 5,~ 5,~ 1,~ 1,~ 1$ |

    Dian and Micha play a game in which they each choose a different die and roll it once. The winner of the game is the player who rolls the highest number on their die.

    <!-- -->

    a.  Create these four dice and play this game with a partner. Based on the results of your games, is there a particular die that appears to produce a win most often for the player holding it?
    b.  Let's suppose that Dian is to choose a die first, and then Micha can choose any of the remaining three die. It might seem as though Dian has an advantage but, in fact, the advantage goes to Micha! Explain why the player who picks a die second has an advantage in this game. Can you quantify exactly what this advantage is?

??? success "Answers and Solutions"

    1.  <!-- -->

        a.  <!-- -->

            i.  Since there are $6$ possible outcomes for the roll of the die and $4$ possible outcomes for the spinner, there are $6\times 4$ or $24$ possible outcomes in total.
            ii. Since there are $2$ ways to roll a multiple of $3$ and $3$ ways to spin a consonant, there are $2\times 3$ or $6$ ways.

        b.  Here is a list of the outcomes with the favourable outcomes indicated.

            <!-- -->

            -   $1$, A
            -   $1$, B
            -   $1$, C
            -   $1$, D
            -   $2$, A
            -   $2$, B
            -   $2$, C
            -   $2$, D
            -   $3$, A
            -   **$3$, B**
            -   **$3$, C**
            -   **$3$, D**
            -   $4$, A
            -   $4$, B
            -   $4$, C
            -   $4$, D
            -   $5$, A
            -   $5$, B
            -   $5$, C
            -   $5$, D
            -   $6$, A
            -   **$6$, B**
            -   **$6$, C**
            -   **$6$, D**

    2.  <!-- -->

        a.  There are $15$ balls in the bag, in total. Since there are $15$ choices for the first draw and $15$ choices for the second draw, there are $15\times 15 = 225$ possible outcomes. (Note that some of these outcomes will look the same if all balls of the same colour are identical.) All of these outcomes are equally likely.\
            Since there are $3$ ways to draw red on the first draw and $3$ ways to draw red on the second draw, there are $3 \times 3 = 9$ favourable outcomes. Therefore, the probability of drawing red both times is

            $$
            \frac{3\times 3}{15\times 15}=\frac{9}{225} = \frac{1}{25}
            $$

        b.  Using similar reasoning as in part a), we find that the probability of drawing black both times is

            $$
            \frac{5 \times 5}{15 \times 15} = \frac{25}{225} = \frac{1}{9}
            $$

            Since drawing at least one ball that is not black is complementary to drawing black both times, the probability of drawing at least one ball that is not black is given by

            $$
            1 - \frac{1}{9} = \frac{8}{9}
            $$

    3.  <!-- -->

        a.  There are $30\times 30 \times 30 \times 30 = 810~000$ different tickets that can be formed. \
            If you buy $1$ ticket, then there is exactly one favourable outcome. Therefore, the probability that you will be a Grand Prize winner is $\dfrac{1}{810~000}$.

        b.  In this case, the probability would be $\dfrac{10}{810~000}$, which is larger than the value in part a).\
            If you compare the probabilities by calculating the difference between the probabilities, then we have

            $$
            \dfrac{10}{810~000}-\dfrac{1}{810~000} = \frac{9}{810~000} \approx \frac{1}{90~000} \approx 0.00001
            $$

            This suggests that buying $10$ tickets instead of $1$ does not improve your chances of winning by much.\
            If you compare the probabilities using multiplication, then we have

            $$
            \dfrac{10}{810~000} = 10 \times \dfrac{1}{810~000}
            $$

            This means that buying $10$ tickets instead of $1$ makes you $10$ times more likely to win.

    4.  <!-- -->

        a.  <!-- -->

            i.  You can form any number between $0$ and $99$ (inclusive) in this manner, and so $100$ different numbers can be formed in total. Alternatively, since there are $10$ different choices for the units digit and then $10$ different choices for the tens digit, there are $10 \times 10 = 100$ different numbers that can be formed.

            ii. The units digit must be an even number ($5$ possibilities) and then the tens digit can be any digit ($10$ possibilities). Therefore, there are $5 \times 10= 50$ even numbers that can be formed. You could also argue that any even number between $0$ and $98$ (inclusive) can be formed in this way and there are $50$ even numbers in this range.

            iii. The units digit must be either $0$ or $5$ ($2$ possibilities) and then the tens digit can be any digit ($10$ possibilities). Therefore, there are $2 \times 10 = 20$ numbers that are divisible by $5$ that can be formed.

            iv. The units digit must be $0$ ($1$ possibility) and then the tens digit can be any digit ($10$ possibilities). Therefore, there are $1 \times 10 = 10$ numbers that are divisible by $10$ that can be formed. Since there are $100$ numbers in total, the probability of forming a multiple of $10$ is

                $$
                \frac{10}{100} = \frac{1}{10}
                $$

        b.  <!-- -->

            i.  You can form any number between $0$ and $99$ (inclusive), except for the numbers with duplicate digits. There are $10$ numbers with duplicate digits ($0$, $11$, $22$, $33$, $44$, $55$, $66$, $77$, $88$, $99$), and so there are $100 - 10 = 90$ different numbers that can be formed.\
                Alternatively, since there are $10$ choices for the units digit and then $9$ remaining choices for the tens digit, there are $9 \times 10 = 90$ different numbers that can be formed.

            ii. Since there are $50$ even numbers in the range, and $5$ of them have duplicate digits ($0$, $22$, $44$, $66$, $88$), there are $50 - 5 = 45$ even numbers that can be formed in this way.\
                Alternatively, since there are $5$ choices for the units digit (any even digit) and then $9$ choices for the tens digit (any digit except for the units digit chosen), there are $5\times 9 = 45$ even numbers that can be formed.

            iii. Since there are $20$ multiples of $5$ in the range, and $2$ of them have duplicate digits ($0$, $55$), there are $20 - 2 = 18$ multiples of $5$ that can be formed in this way. Alternatively, since there are $2$ choices for the units digit ($0$ or $5$) and then $9$ choices for the tens digit (any digit except for the units digit chosen), there are $2 \times 9 = 18$ multiples of $5$ that can be formed.

            iv. Since there are $10$ multiples of $10$ in the range, and $1$ of them has duplicate digits (the number $0$), there are $10 - 1 = 9$ multiples of $10$ that can be formed. Alternatively, since there is $1$ choice for the units digit (the digit $0$) and then $9$ remaining choices for the tens digit, there are $1 \times 9 = 9$ multiples of $10$ that can be formed. Since there are $90$ numbers in total, the probability of forming a multiple of $10$ is

                $$
                \frac{9}{90} = \frac{1}{10}
                $$

    5.  <!-- -->

        a.  Since the probability of tossing a head is $\dfrac{1}{2}$ and the probability of rolling an even number is $\dfrac{3}{6}$, and these events are independent, the probability of both occurring is given by

            $$
            \left(\frac{1}{2}\right) \left(\frac{3}{6}\right) = \frac{3}{12} = \frac{1}{4}
            $$

        b.  Since the probability of tossing a tails is $\dfrac{1}{2}$ and the probability of rolling a multiple of $3$ is $\dfrac{2}{6}$, and these events are independent, the probability of both occurring is given by

            $$
            \left(\frac{1}{2}\right) \left(\frac{2}{6}\right) = \frac{2}{12} = \frac{1}{6}
            $$

        c.  Since the probability of rolling a $4$ is $\dfrac{1}{6}$ and the probability of tossing either a head or a tail is $1$, and these events are independent, the probability of both occurring is given by

            $$
            \left(\frac{1}{6}\right) \left(1\right) = \frac{1}{6}
            $$

    6.  <!-- -->

        a.  <!-- -->

            i.  The probability is $\dfrac{5}{6}$.
            ii. Since the first roll is independent of the second roll, the probability is $\left(\dfrac{5}{6}\right)\left(\dfrac{5}{6}\right) = \dfrac{25}{36}$.
            iii. Since the first two rolls are independent of the last two rolls, the probability is $\left(\dfrac{25}{36}\right)\left(\dfrac{25}{36}\right) = \dfrac{625}{1296}$.
            iv. Since rolling at least one $6$ is complementary to rolling no $6$s, the events in parts iii) and iv) are complementary. Therefore, the probability in question is $1 - \dfrac{625}{1296} = \dfrac{671}{1296} \approx 0.5177$.

        b.  Comparing the probabilities of around $52\%$ and $49\%$ it appears that his intuition was correct!

        c.  Answers may vary.\
            You can run an experiment where each trial consists of rolling a pair of dice $24$ different times. A favourable outcome occurs on a trial if a pair of $6$s is observed in at least one of the $24$ rolls. (In fact, you can stop as soon as you see one pair of $6$s and declare this a favourable trial.)\
            You may instead prefer to run a simulation of the above experiment. Can you describe a way to use an aid (for example, a random number table) to avoid actually rolling the dice?

    7.  <!-- -->

        a.  We will use the multiplicative property from Question 5 to find this answer.\
            The probability that the first test gives the wrong result is $10\%$, and the probability that the second test gives the wrong result is $15\%$. Assuming that these tests are independent, the probability that both tests give the wrong result is

            $$
            (10\%)( 15 \%) = (0.1) ( 0.15) = 0.015 = 1.5\%
            $$

        b.  We will use the complement rule to find this answer. \
            **Event:** At least one of the tests gives the correct result.\
            **Complement:** Neither test gives the correct result or, in other words, both tests give the wrong result.\
            From part a) we know that the probability of the complement is $1.5\%$. This means that the probability that at least one of the tests gives the correct result is

            $$
            100\% - 1.5\% = 98.5\%
            $$

    8.  <!-- -->

        a.  Answers will vary.
        b.  The player who picks a die second has an advantage in the game. More precisely, the player who picks a die second can always pick a die that wins with a probability of $\frac{2}{3}$. This means that if the second player analyses the game correctly, then they can guarantee themselves to be twice as likely to win each roll. Let's explore this idea:\
            \
            Suppose that **Dian chooses Die A.**\
            If Micha chooses Die B, then Micha will win with probability $\frac{1}{3}$. Micha will win whenever Dian rolls a $0$.\
            If Micha chooses Die C, then Micha will win with probability $\frac{5}{9}$. Micha will win whenever Micha rolls a $6$, or Micha rolls a $2$ *and* Dian rolls a $0$.\
            If Micha chooses Die D, then Micha will win with probability $\frac{2}{3}$. Micha will win whenever Micha rolls a $5$, or Micha rolls a $1$ and Dian rolls a $0$.\
            Therefore, if Dian chooses Die A, Micha can choose Die D in order to win the game with probability $\frac{2}{3}$.\
            \
            Similar analysis shows that if **Dian chooses Die B**, then Micha should choose Die A, if **Dian chooses Die C**, then Micha should choose Die B and, finally, if **Dian chooses Die D**, then Micha should choose Die C. In each possible case, Micha can always choose a die that results in a winning probability of $\frac{2}{3}$. It looks like the optimal strategy in this game is to be generous and always allow your opponent to choose a die first
