---
title: "Lesson 2: Independent Events"
source: "https://courseware.cemc.uwaterloo.ca/27/96/assignments/928"
course: "Grade 7/8 Mathematics"
---

# Lesson 2: Independent Events

## Try This

### "Best of Three" Coin Toss

Two friends, Deepak and Ty, are tossing a fair coin three times to play a best-of-three game. If the coin shows heads, then Deepak wins the toss, and if the coin shows tails, then Ty wins the toss.

**Best of Three**

Deepak and Ty are tossing a fair coin three times.

![One coin showing heads.](../../../assets/cemc/grade-7-8-mathematics/7bc2d6db-Coins-1.svg)

Deepak wins the toss

![One coin showing tails.](../../../assets/cemc/grade-7-8-mathematics/41f72af9-Coins-2.svg)

Ty wins the toss

What is the probability that Deepak wins the game after exactly two coin tosses?

This experiment is different from those we previously studied. Instead of studying the outcomes of a single coin toss, we instead need to study the outcomes of three consecutive coin tosses.

To do this, we must take into consideration that each time you toss the coin, the probability of tossing heads is not affected by the outcome of any previous toss.

> "Each individual coin toss is **independent** of the other two tosses."

### Lesson Goals

<!-- -->

-   Define and identify independent events.
-   Use a tree diagram to list all possible outcomes of an experiment.
-   Calculate the theoretical probability of two independent events.

### Try This!

Two friends, Deepak and Ty, are tossing a fair coin three times to play a "best of three" game.

![One coin showing heads.](../../../assets/cemc/grade-7-8-mathematics/7bc2d6db-Coins-1.svg)

Deepak wins the toss

![One coin showing tails.](../../../assets/cemc/grade-7-8-mathematics/41f72af9-Coins-2.svg)

Ty wins the toss

<!-- -->

1.  What is the probability that Deepak wins the "best of three" after two coin tosses?
2.  What is the probability that exactly $2$ of the $3$ tosses are heads?

Think about this problem, then move on to the next part of the lesson.

## Independent Events

### Independence

An experiment consists of rolling a standard die and tossing a fair coin.

One possible outcome of this experiment is to roll a $2$ on the die and toss a head with the coin.

![A die showing 2.](../../../assets/cemc/grade-7-8-mathematics/111aad10-IndepEvents-2.svg)![One coin showing heads.](../../../assets/cemc/grade-7-8-mathematics/5cc8b82f-IndepEvents-1.svg)

$2$, heads

If we think about these as two independent experiments, then we know that

<!-- -->

-   the probability of rolling a $2$ is $\dfrac{1}{6}$ and
-   the probability of tossing a head is $\dfrac{1}{2}$.

But how do we determine the probability of *both* events happening? Before we can answer this question, let's think about what we mean by independence.

We call these experiments independent if we can assume that one does not affect the other.

We can think of "Rolling a $2$" and "Tossing a head" as two independent events if we assume that the roll of the die does not affect the flip of the coin..

!!! info ""

    Two events are called **independent** if the occurrence of one event does not affect the probability of the other event.

In this example, independence means that rolling a $2$ does not make you any more or less likely to toss a head.

### Order of Events

Perhaps someone might try to argue that it is possible that the roll of a die could affect the toss of a coin or vise versa. In probability theory, we make reasonable assumptions about whether it's appropriate to consider two experiments to be independent of one another.

We assume that rolling a die and tossing a coin are independent, so, when calculating probabilities, order does not matter.

We can think of

<!-- -->

-   rolling a die and **then** tossing a coin, or
-   tossing a coin and **then** rolling a die, or
-   rolling a die **and** tossing a coin **at the same time.**

In all cases, the probability of rolling a $2$ **and** tossing a head will be the same.

You may find that it's helpful to choose one of the above situations when working with probabilities. As long as you can argue that each piece of an experiment is independent from the rest, then you can choose whichever one you would like.

### Independence vs. Dependence

To gain an even clearer picture of what makes two events independent, it is helpful to think about what would make two events not independent, or in other words, dependent.

Suppose an experiment is drawing $2$ balls, one after the other from a bag. In the bag, there is $1$ striped ball and $2$ solid balls.

**Experiment:** Draw two balls, one after the other, from a bag. ![](../../../assets/cemc/grade-7-8-mathematics/1c412c92-InVsDep-0.svg)

**Independent Events**

We have independence if one ball is drawn, then replaced,\
and then the second ball is drawn.

Notice that before we make the first draw, we have $3$ balls to choose from, $1$ striped and $2$ solid. Since we've replaced the first ball before making our second draw, the outcome of the first draw does not actually change the probability of choosing striped or solid on the second draw.

<table> <thead> <tr> <th> </th> <th rowspan="1" colspan="2">Independent</th> </tr> </thead> <tbody> <tr> <th>Before<br> Draw 1</th> <td colspan="2"><img alt="One red ball and two purple balls." src="../../../../assets/cemc/grade-7-8-mathematics/4cc71742-InVsDep-1.svg"></td> </tr> <tr> <th>Before<br> Draw 2</th> <td colspan="2"><img alt="One red ball and two purple balls." src="../../../../assets/cemc/grade-7-8-mathematics/4cc71742-InVsDep-1.svg"></td> </tr> </tbody> </table>

In comparison, we have dependents if $1$ ball is drawn and not replaced, and then the second ball is drawn.

**Dependent Events**

One ball is drawn, and **not** replaced,\
and then the second ball is drawn.

Notice again that before we make the first draw, we have $3$ balls to choose from, $1$ striped and $2$ solid. Since we are not replacing the first ball before making our second draw, the particular type of ball drawn affects the probability of choosing striped or solid on the second draw.

<!-- -->

-   If we choose a solid ball on the first draw, then on the second draw, we are choosing between $1$ striped and $1$ solid ball.
-   On the other hand, if the first ball chosen is striped, then on the second draw, we are choosing from $2$ solid balls.

|   | Dependent |
| --- | --- |
| Before<br> Draw 1 | ![One red ball and two purple balls.](../../../assets/cemc/grade-7-8-mathematics/4cc71742-InVsDep-1.svg) |
| Before<br> Draw 2 | ![One red ball and one purple ball.](../../../assets/cemc/grade-7-8-mathematics/22bc32dd-InVsDep-2.svg) or ![Two purple balls.](../../../assets/cemc/grade-7-8-mathematics/4241bfef-InVsDep-3.svg) |

Here, the outcome of the first draw does affect the probability of choosing striped or solid on the second draw.

### Check Your Understanding 1

#### Question — Part 1

An experiment consists of rolling a standard die and then tossing a fair coin. Bay is interested in the probability of rolling an even number and then tossing heads.

Indicate whether the events are independent or dependent.

#### Answer — Part 1

Independent

#### Feedback — Part 1

Rolling an even number does not have affect the probability of tossing heads.

Therefore, the events are independent events.

#### Question — Part 2

An experiment consists of drawing two cards, one after the other, from a deck of cards. One card is drawn, and not replaced, and then a second card is drawn. Jem is interested in the probability of drawing a King and then drawing a Jack.

Indicate whether the events are independent or dependent.

#### Answer — Part 2

Dependent

#### Solution — Part 2

Drawing a King on the first draw affects the probability of drawing a Jack on the second draw since the first card drawn was not replaced.

Therefore, the events are dependent events.

## Listing Possible Outcomes

### Example 1

!!! info ""

    Sarah rolls a standard die and tosses a fair coin. List all possible outcomes.

??? success "Solution"

    So here, we're not looking for probability, but just a way to list all of the outcomes. There are many possible outcomes of this experiment. One place to start might be to just start writing a few of them down.

    **Listing Outcomes**

    <!-- -->

    -   $1$, heads
    -   $2$, tails
    -   $5$, tails
    -   $\vdots$

    If we continue to list outcomes in this way, then we're going to have to be extra careful that our list is complete and that we have, in fact, listed all of the possible outcomes. Instead, to make sure that we have all possible outcomes in our list, it's a good idea to list the outcomes systematically. This means that we follow a particular order or plan.

    <!-- -->

    -   We can start by considering all outcomes where the die shows $1$. In this case, there are exactly two possibilities: either we have a $1$ and heads, or a $1$ and tails. And that's exhausting all possibilities where the die rolls a $1$.
    -   Now we can move on to a different number. Let's consider all outcomes were the die rolls a $2$. Similarly, the outcomes here are rolling a $2$ and tossing heads, as well as rolling a $2$ and tossing tails. Again, we've exhausted all possibilities where a $2$ is rolled.
    -   We can continue in this way, listing all possibilities for when the die rolls a $3$, a $4$, a $5$, or a $6$.

    **Listing Outcomes Systematically**

    <!-- -->

    -   $1$, heads
    -   $2$, heads
    -   $3$, heads
    -   $4$, heads
    -   $5$, heads
    -   $6$, heads
    -   $1$, tails
    -   $2$, tails
    -   $3$, tails
    -   $4$, tails
    -   $5$, tails
    -   $6$, tails

    The result is the following list of the $12$ possible outcomes. Take a look at the symmetry within the columns and the rows of our list. Because we followed a particular order and plan for listing and organized them to reflect this, we can be confident that the list of possible outcomes is complete.

### Example 2

!!! info ""

    In his suitcase, Jason has the following clothes:

    <!-- -->

    -   **Shirts**: $1$ white, $1$ green, and $1$ red
    -   **Pairs of pants**: $1$ black and $1$ brown

    List all possible outfits that Jason could make.

??? success "Solution"

    As in the previous example, let's systematically list all of the possible outfits. But we'll take a slightly different approach here and start by using a tree diagram keeping an eye on probabilities for later. We assume that choosing a shirt is independent from choosing a pair of pants.

    And so we will think about choosing a shirt first and then choosing a pair of pants to add to this shirt. We will use this order when we make our tree. We start by considering all possible choices for the shirt which are white, green, or red.

    To represent this using a tree, we draw three branches and indicate the color of each shirt at the end of each of the three branches.

    ![](../../../assets/cemc/grade-7-8-mathematics/a8df4e0e-Ex2-1.svg)

    For each choice of shirt, there are now two choices for the pants. So beside each choice of shirt we draw two branches and write the color of each possible pair of pants at the end of each of the branches.

    ![](../../../assets/cemc/grade-7-8-mathematics/daf3fe41-Ex2-2.svg)

    Now we have a completed tree. You can list the possible outcomes by following any path along the branches of the tree from left to right.

    For example, we can choose a white shirt paired with brown pants:

    ![](../../../assets/cemc/grade-7-8-mathematics/a23f7973-Ex2-3.svg)

    Or we can choose a red shirt paired with black pants:

    ![](../../../assets/cemc/grade-7-8-mathematics/dc14031a-Ex2-4.svg)

    Again, from the shape and symmetry within the tree we can be sure that we have all of the possible outfits that Jason could make.

    To confirm our answer another way we can think about the counting. There are $3$ shirts. And for each shirt we have $2$ choices for pants. So it makes sense that we would have $3\times 2 = 6$ outfits in total on our tree.

    **Outcomes (Outfits)**

    <!-- -->

    -   white shirt, black pants
    -   white shirt, brown pants
    -   green shirt, black pants
    -   green shirt, brown pants
    -   red shirt, black pants
    -   red shirt, brown pants

    Note that we could have chosen a different order for our tree. For example, we could have instead thought about choosing a pair of pants first and then adding a shirt. This would change the look of our tree and the look and order of the list of outcomes we write down. But convince yourself that both would represent the same complete list of outcomes in some order.

### Check Your Understanding 2

#### Question

The letters of the word **RAT** are cut apart and put into a bag. One letter is drawn and then a standard die is rolled.

How many possible outcomes are there?

??? success "Answer"

    $18$

    **Feedback**

    There are $18$ possible outcomes.

    <!-- -->

    -   R, 1
    -   R, 2
    -   R, 3
    -   R, 4
    -   R, 5
    -   R, 6
    -   A, 1
    -   A, 2
    -   A, 3
    -   A, 4
    -   A, 5
    -   A, 6
    -   T, 1
    -   T, 2
    -   T, 3
    -   T, 4
    -   T, 5
    -   T, 6

## Probability of Independent Events

### Example 3

!!! info ""

    Recall all possible outcomes when Sarah rolls a standard die and tosses a fair coin.

    <!-- -->

    -   $1$, heads
    -   $1$, tails
    -   $2$, heads
    -   $2$, tails
    -   $3$, heads
    -   $3$, tails
    -   $4$, heads
    -   $4$, tails
    -   $5$, heads
    -   $5$, tails
    -   $6$, heads
    -   $6$, tails

    What is the probability of rolling a $2$ and tossing heads?

??? success "Solution"

    Again, we assume that the roll and the toss are independent. Since both the die and the coin are fair, meaning that all outcomes of both are equally likely to occur, we know that all of the possible outcomes listed are also equally likely.

    There is exactly $1$ outcome where a $2$ is rolled *and* a head is tossed.

    There are $12$ possible outcomes.

    The probability of rolling a $2$ and tossing heads is $\dfrac{1}{12}$.

### Check Your Understanding 3

#### Question

A fair coin is tossed and a standard die is rolled.

What is the probability of tossing tails and rolling a $3$?

??? success "Answer"

    $\dfrac{1}{12}$

    **Feedback**

    There are $12$ possible outcomes.

    <!-- -->

    -   heads, $1$
    -   tails, $1$
    -   heads, $2$
    -   tails, $2$
    -   heads, $3$
    -   tails, $3$
    -   heads, $4$
    -   tails, $4$
    -   heads, $5$
    -   tails, $5$
    -   heads, $6$
    -   tails, $6$

    There is $1$ favourable outcome. It is tails, $3$.

    Therefore, the probability of tossing tails and rolling a $3$ is $\dfrac{1}{12}$.

### Example 4

!!! info ""

    A fair coin is tossed two times. What is the probability of tossing $2$ heads?

??? success "Solution"

    You may think there are three possible outcomes:

    <!-- -->

    -   Two heads
    -   A head and a tail
    -   Two tails

    This is definitely true. This might suggest that the probability of getting two heads is $\dfrac{1}{3}$ because there's $3$ possibilities, and $1$ of them is two heads. Unfortunately, this answer is incorrect because these three outcomes are not actually equally likely. So let's analyze this experiment.

    As usual, we will assume that these two tosses are independent of each other. Using a tree diagram, the possible outcomes for the first toss are heads or tails.

    ![](../../../assets/cemc/grade-7-8-mathematics/078a4315-Ex4-1.svg)

    And independent of the result of the first toss, we have two equally likely possibilities for the second toss, heads or tails.

    ![](../../../assets/cemc/grade-7-8-mathematics/28f92f7d-Ex4-2.svg)

    From this tree, we see that there are actually four possible outcomes. Now, since the tosses are independent and the likelihood of tossing heads or tails on each is 50/50, these $4$ outcomes are equally likely.

    By drawing this tree diagram, we are reminded that there are actually two ways that we can get one head and one tail. Either we toss ahead first and then a tail or we toss a tail first and then a head.

    Now for the probability calculation. We have $4$ equally likely outcomes.

    **Outcomes**

    <!-- -->

    -   HH
    -   HT
    -   TH
    -   TT

    Exactly one has the outcome in our event, which is two heads.

    ![](../../../assets/cemc/grade-7-8-mathematics/16d15528-Ex4-3.svg)

    As a result, the probability of tossing two heads must be $\dfrac{1}{4}$.

### Try This Problem Revisited

!!! info ""

    Two friends, Deepak and Ty, are tossing a fair coin three times to play a "best of three" game. If the coin shows heads, Deepak wins the toss, and if the coin shows tails, Ty wins the toss.

    <!-- -->

    a.  What is the probability that Deepak wins the "best of three" after just two coin tosses?
    b.  What is the probability that exactly two tosses are heads?

??? success "Solution"

    Let's start by creating a tree diagram to determine all of the possible outcomes. Here all three of the coin tosses are independent of one another. The first coin toss can be heads or tails as usual.

    ![](../../../assets/cemc/grade-7-8-mathematics/a00a4253-TTPR-1.svg)

    And independent of the result of the first toss, we have two equally likely possibilities for the second toss, heads or tails.

    ![](../../../assets/cemc/grade-7-8-mathematics/661d5ccd-TTPR-2.svg)

    Independent of the result of the first two tosses, we have the same two possibilities for the third toss. So, we get the following tree diagram.

    ![](../../../assets/cemc/grade-7-8-mathematics/f34fc082-TTPR-3.svg)

    We can list all of the possible outcomes by following each path along the branches of the tree from left to right. Here we see that there are $8$ different possibilities.

    **Outcomes**

    <!-- -->

    -   HHH
    -   HHT
    -   HTH
    -   HTT
    -   THH
    -   THT
    -   TTH
    -   TTT

    There are $8$ equally likely outcomes.

    Now, it may seem strange to toss the coin a third time after one player has already won with two tosses. But we will assume we'll toss all three no matter what. So these are really the true outcomes of the experiment.

    We can now use our list of possible outcomes to answer the probability questions. Note that since each toss has an equal chance of landing on heads or tails the $8$ outcomes must be equally likely.

    <!-- -->

    a.  For part a), we determine the probability that Deepak wins after just two coin tosses. Here we need to determine the probability that the first two tosses are heads.

        Out of the $8$ possible outcomes we have listed, there are exactly $2$ outcomes in which the two first tosses are heads.

        Therefore, the probability of Deepak winning after just two coin tosses is $\dfrac{2}{8} = \dfrac{1}{4}$.

    b.  In part b), we want to calculate the probability that exactly two heads are tossed in any order. What this means is that we are looking for outcomes that include two heads and one tail in any order.

        Out of the $8$ possible outcomes that we have listed there are $3$ outcomes in which exactly two heads and one tail occurs.

        Therefore the probability of getting exactly two heads is $\dfrac{3}{8}$.

### Check Your Understanding 4

#### Question — Step 1

A spinner divided into equal yellow, blue, and red sections is spun and a four-sided die is rolled.

Represent the outcomes of the experiment using a tree and determine the number of outcomes of the spinner and the die.

![The start of a tree with the first node placed and a place to draw the Spinner's outcomes.](../../../assets/cemc/grade-7-8-mathematics/6c4eb86c-DP3-02-CYU4-1.png)

#### Answer — Step 1

Number of outcomes of the spinner: $3$

Number of outcomes of the die: $4$

#### Feedback — Step 1

Notice that the number of branches corresponds to the number of outcomes at each level.

![From the starting node, there are three branches for the spinner and from each of those nodes, there are four branches for the die.](../../../assets/cemc/grade-7-8-mathematics/3d260d63-DP3-02-CYU4-2.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/typzegar](https://ggbm.at/typzegar)</small>

#### Question — Step 2

Using Step 1, identify the number of equally-likely outcomes.

#### Answer — Step 2

$12$

#### Feedback — Step 2

There are $12$ possible paths in the tree. Since the events are independent these $12$ outcomes are equally likely.

Therefore, there are $12$ equally-likely outcomes.

#### Online Version

[https://ggbm.at/typzegar](https://ggbm.at/typzegar)

### Take It With You

$5$ fair coins are tossed at the same time.

<!-- -->

1.  How many possible outcomes are there?
2.  Are all possible outcomes equally likely? Explain.
3.  What is the probability of tossing exactly $3$ heads?

So think about the tools we've learned in this lesson, things like systematic lists and tree diagrams and independence. For this question you might not want to use a tree diagram or a list to come up with all of the possible outcomes.

But can you use the examples from the lesson to come up with a strategy for solving larger scale problems like this one?

## Exercises

1.  Two standard six-sided dice are rolled. Using the table below, indicate which outcomes meet the criteria for a favourable outcome for each event described. Then determine the number of favourable outcomes.

    <table> <thead> <tr> <th rowspan="2" colspan="2"> </th> <th colspan="6">Second Die</th> </tr> <tr> <th>1</th> <th>2</th> <th>3</th> <th>4</th> <th>5</th> <th>6</th> </tr> </thead> <tbody> <tr> <th rowspan="6">First Die</th> <th>1</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>2</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>3</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>4</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>5</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>6</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> </tbody> </table>

    <!-- -->

    a.  The first die rolls a prime number and the second die rolls an even number.
    b.  The number on the first die is less than the number on the second die.
    c.  One die rolls an even number and one die rolls an odd number.
    d.  The sum of the numbers rolled is even and less than $10$.

2.  Explain how you can use a table to organize the outcomes of each experiment. Then calculate the probability in the question.

    <!-- -->

    a.  From your current position, you can choose to travel east, west, north, or south and you can choose to stop after travelling $1$, $5$, or $10$ kilometres. If you choose one direction and one distance randomly (and are equally likely to choose any of the directions and distances), then what is the probability that you will end up $5$ km east of your current location?
    b.  A coin is tossed four times in a row. What is the probability that you get $2$ heads and $2$ tails in any order?

3.  Edmund wants to make a sandwich from the available ingredients:

    <!-- -->

    -   **Bread**: white, whole wheat, cheese
    -   **Meat**: tuna, chicken
    -   **Veggie**: sprouts, lettuce

    If Edmund selects only one bread, one meat, and one veggie, then create a tree diagram to represent all possible sandwiches.

4.  Natasha chooses the number $248$ to play in a school raffle. The actual number drawn in the raffle was $249$. Natasha thinks it is best to choose a new number for the next raffle because the next draw is not likely to be so close to $248$. Is this a good strategy? Explain.

5.  Two drawers each have one red sock, one blue sock, and one orange sock. One sock is drawn randomly from each drawer to make a pair.

    <!-- -->

    a.  What is the probability that the two socks are both red?
    b.  What is the probability that the two socks are the same colour?
    c.  What is probability that the two socks are different colours?

6.  Alfredo has five coins including $2$ quarters, $1$ dime, $1$ nickel, and $1$ loonie. Ora has four coins including $1$ quarter, $2$ loonies, and $1$ nickel. Each person randomly draws one of their coins, and the winner is the person with the highest valued coin. If both coins have the same value then they tie.

    <!-- -->

    a.  Who is more likely to win this game?
    b.  What is the probability that they tie?

7.  Your personal identification number (PIN) is four digits with each digit between $0$ and $9$, inclusive. You can remember the first two digits in your PIN. If you guess the other two numbers at random, what is the probability that you guess your PIN correctly? If you know that both remaining numbers are odd, then how does this change the probability of guessing your PIN correctly?

8.  There are three multiple choice questions on a quiz. Each question has three possible answers: A, B, or C.

    <!-- -->

    a.  If you answer all three questions randomly, then what is the probability that you get all three answers correct?
    b.  If you knew the answers to two of the three questions, and guessed the answer to the last one randomly, then what is the probability that you get all three answers correct?

9.  The following two spinners are spun at the same time.

    **Spinner 1**

    ![Four equally spaced areas. 1 dotted red, 1 dashed yellow, 1 squiggle blue, and one green grid.](../../../assets/cemc/grade-7-8-mathematics/9b754874-Q9-1.svg)

    **Spinner 2**

    ![Four unequally spaced areas. one-eighth dotted red, one-half dashed yellow, one-quarter squiggle blue, and one-eighth green grid.](../../../assets/cemc/grade-7-8-mathematics/b2156f7b-Q9-2.svg)

    <!-- -->

    a.  List the possible outcomes and probabilities associated with the first spinner.
    b.  List the possible outcomes and probabilities associated with the second spinner.
    c.  What is the probability of landing on pink on the first spinner and green on the second spinner?

??? success "Answers and Solutions"

    1.  <!-- -->

        a.  &nbsp;

            <table> <thead> <tr> <th rowspan="2" colspan="2"> </th> <th colspan="6">Second Die</th> </tr> <tr> <th>1</th> <th>2</th> <th>3</th> <th>4</th> <th>5</th> <th>6</th> </tr> </thead> <tbody> <tr> <th rowspan="6">First Die</th> <th>1</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>2</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> </tr> <tr> <th>3</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> </tr> <tr> <th>4</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>5</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> </tr> <tr> <th>6</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> </tbody> </table>

            There are $9$ favourable outcomes.

        b.  &nbsp;

            <table> <thead> <tr> <th rowspan="2" colspan="2"> </th> <th colspan="6">Second Die</th> </tr> <tr> <th>1</th> <th>2</th> <th>3</th> <th>4</th> <th>5</th> <th>6</th> </tr> </thead> <tbody> <tr> <th rowspan="6">First Die</th> <th>1</th> <td> </td> <td>✔</td> <td>✔</td> <td>✔</td> <td>✔</td> <td>✔</td> </tr> <tr> <th>2</th> <td> </td> <td> </td> <td>✔</td> <td>✔</td> <td>✔</td> <td>✔</td> </tr> <tr> <th>3</th> <td> </td> <td> </td> <td> </td> <td>✔</td> <td>✔</td> <td>✔</td> </tr> <tr> <th>4</th> <td> </td> <td> </td> <td> </td> <td> </td> <td>✔</td> <td>✔</td> </tr> <tr> <th>5</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td>✔</td> </tr> <tr> <th>6</th> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> </tbody> </table>

            There are $15$ favourable outcomes.

        c.  &nbsp;

            <table> <thead> <tr> <th rowspan="2" colspan="2"> </th> <th colspan="6">Second Die</th> </tr> <tr> <th>1</th> <th>2</th> <th>3</th> <th>4</th> <th>5</th> <th>6</th> </tr> </thead> <tbody> <tr> <th rowspan="6">First Die</th> <th>1</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> </tr> <tr> <th>2</th> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> </tr> <tr> <th>3</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> </tr> <tr> <th>4</th> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> </tr> <tr> <th>5</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> </tr> <tr> <th>6</th> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> </tr> </tbody> </table>

            There are $18$ favourable outcomes.

        d.  &nbsp;

            <table> <thead> <tr> <th rowspan="2" colspan="2"> </th> <th colspan="6">Second Die</th> </tr> <tr> <th>1</th> <th>2</th> <th>3</th> <th>4</th> <th>5</th> <th>6</th> </tr> </thead> <tbody> <tr> <th rowspan="6">First Die</th> <th>1</th> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> </tr> <tr> <th>2</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> </tr> <tr> <th>3</th> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> </tr> <tr> <th>4</th> <td> </td> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td> </td> </tr> <tr> <th>5</th> <td>✔</td> <td> </td> <td>✔</td> <td> </td> <td> </td> <td> </td> </tr> <tr> <th>6</th> <td> </td> <td>✔</td> <td> </td> <td> </td> <td> </td> <td> </td> </tr> </tbody> </table>

            There are $14$ favourable outcomes.

    2.  <!-- -->

        a.  The columns can be used to indicate the choice of direction and the rows can be used to indicate the choice of distance.

            |   | East | West | North | South |
            | --- | --- | --- | --- | --- |
            | $1$ km | $1$, E | $1$, W | $1$, N | $1$, S |
            | $5$ km | $5$, E | $5$, W | $5$, N | $5$, S |
            | $10$ km | $10$, E | $10$, W | $10$, N | $10$, S |

            There are $12$ possible outcomes (one for each entry in the table). Assuming that the choice of direction is independent from the choice of distance, all $12$ outcomes are equally likely.\
            Exactly one outcome has you $5$ km east of your current location, so the probability is $\dfrac{1}{12}$.

        b.  We can think of this experiment as tossing two pairs of coins. There are four equally likely outcomes when a pair of coins are tossed: HH, HT, TH, TT. To represent tossing four coins, we can combine the outcomes of two pairs of coins.

            |   | HH | HT | TH | TT |
            | --- | --- | --- | --- | --- |
            | HH | HHHH | HHHT | HHTH | HHTT |
            | HT | HTHH | HTHT | HTTH | HTTT |
            | TH | THHH | THHT | THTH | THTT |
            | TT | TTHH | TTHT | TTTH | TTTT |

            This table shows that there are $16$ equally likely outcomes when tossing a coin four times.\
            There are exactly $6$ outcomes with $2$ heads and $2$ tails (in any order): HHTT, HTHT, HTTH, THHT, THTH, TTHH. Therefore, the probability is $\dfrac{6}{16}$ or $\dfrac{3}{8}$.

    3.  Answers may vary. One possible tree is given.\
        ![Level 1 on the tree has three options: white, wheat, and cheese. Level 2 has two options: chicken and tuna. Level 3 has two options: sprouts and lettuce.](../../../assets/cemc/grade-7-8-mathematics/1204e883-Q3.svg)

    4.  There is no need for Natasha to choose a new number for the next raffle, even though the number drawn last time was so close to her number. Different draws of raffle tickets are independent and so the number drawn in this raffle does not affect the probability of any particular number being drawn, or not drawn, next time.

    5.  Let's use a tree diagram to answer this question. \
        ![](../../../assets/cemc/grade-7-8-mathematics/96df02c4-Q5.svg)\
        There are $9$ equally likely outcomes shown on this tree.

        <!-- -->

        a.  From the tree, there is $1$ outcome that corresponds to drawing a red sock from both drawers. Therefore, the probability that the two socks are red is $\dfrac{1}{9}$.
        b.  From the tree, there are $3$ outcomes that correspond to drawing the same colour sock from each drawer. Therefore, the probability that the two socks are the same colour is $\dfrac{3}{9}$ or $\dfrac{1}{3}$.
        c.  The probability that the two socks are different colours is $\dfrac{6}{9}$ or $\dfrac{2}{3}$.

    6.  Let's use a table to answer this question. We order the coins from smallest value to largest value to make for easier comparisons, and we use a column or row for each coin.

        <table> <thead> <tr> <th rowspan="2" colspan="2"> </th> <th colspan="4">Alfredo</th> <th> </th> </tr> <tr> <th>Nickel</th> <th>Dime</th> <th>Quarter</th> <th>Quarter</th> <th>Loonie</th> </tr> </thead> <tbody> <tr> <th rowspan="4">Ora</th> <th>Nickel</th> <td>T</td> <td>A</td> <td>A</td> <td>A</td> <td>A</td> </tr> <tr> <th>Quarter</th> <td>O</td> <td>O</td> <td>T</td> <td>T</td> <td>A</td> </tr> <tr> <th>Loonie</th> <td>O</td> <td>O</td> <td>O</td> <td>O</td> <td>T</td> </tr> <tr> <th>Loonie</th> <td>O</td> <td>O</td> <td>O</td> <td>O</td> <td>T</td> </tr> </tbody> </table>

        In the table, we have indicated with "A" an outcome that results in Alfredo winning, an "O" an outcome that results in Ora winning, and a "T" where they tie.

        <!-- -->

        a.  Since Ora has more favourable outcomes than Alfredo, Ora is more likely to win the game.
        b.  The probability that they tie is $\dfrac{5}{20}$ or $25\%$.

    7.  There are $10$ choices for the third number (one of the digits $0$ through $9$) and $10$ choices for the fourth number and so you have $10 \times 10 = 100$ possible guesses for your PIN. Only one of these guesses will result in the correct PIN. Therefore, the probability of guessing correct is $\dfrac{1}{100}$ or $1\%$.\
        If you know that both remaining numbers are odd, then you would only have $5 \times 5 = 25$ possible guesses. This would increase the probability of guessing correctly to $\dfrac{1}{25}$ or $4 \%$.\
        *Note that you are $4$ times more likely to guess the number correctly if you know both digits are odd. Can you explain why this must be the case? Hint: You have only half as many possibilities for the third and fourth digits in this case.*

    8.  <!-- -->

        a.  Using a tree, we find that there are $27$ possible answer keys for the three questions:\
            ![A tree with three levels. All three levels have three options for each branch: A, B, and C.](../../../assets/cemc/grade-7-8-mathematics/cbdc9e1a-Q8.svg)\
            This means that you have $27$ different ways to fill out your answers. Since only one of these keys is correct, the probability that you get all three questions correct when guessing randomly is $\dfrac{1}{27}$.
        b.  The probability is $\dfrac{1}{3}$. This is equal to the probability of guessing the correct answer on exactly one of the questions, if you guess the answer at random.

    9.  <!-- -->

        a.  The possible outcomes for the first spinner are yellow, blue, pink, and green. The probability of landing on each colour is $\dfrac{1}{4}$.
        b.  The possible outcomes for the second spinner are yellow, blue, pink, and green. The probability of landing on yellow is $\dfrac{1}{2}$, the probability of landing on blue is $\dfrac{1}{4}$, the probability of landing on pink is $\dfrac{1}{8}$ and the probability of landing on green is $\dfrac{1}{8}$.
        c.  We can think of the first spinner as having $4$ equally-sized sections, each of a different colour, and the second spinner as having $8$ equally-sized sections, with $4$ marked with yellow, $2$ marked with blue and $1$ marked with each of pink and green. Since $4 \times 8 = 32$, we get $32$ equally likely outcomes of this experiment. Since there is exactly one pink section on the first spinner and one green section on the second spinner, only one of these outcomes is favourable. Therefore, the probability is $\dfrac{1}{32}$.
