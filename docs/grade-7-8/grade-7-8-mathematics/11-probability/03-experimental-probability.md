---
title: "Lesson 3: Experimental Probability"
source: "https://courseware.cemc.uwaterloo.ca/27/96/assignments/934"
course: "Grade 7/8 Mathematics"
---

# Lesson 3: Experimental Probability

## Try This

### Performing Experiments

Previously, we learned how to calculate the theoretical probability of an event or of two independent events.

For example, the theoretical probability of tossing heads on a fair coin is $\dfrac{1}{2}$, which means that if we were to toss a coin $10$ times, then we would expect the coin to land heads up about $\dfrac{1}{2}$ the time, or $5$ times.

![A coin showing heads and tails.](../../../assets/cemc/grade-7-8-mathematics/0d49e41d-Intro-1.svg)

Probability of tossing a head is $\dfrac{1}{2}$

As another example, the theoretical probability of rolling a $3$ on a standard die is $\dfrac{1}{6}$. This means that if we were to roll the die $30$ times, then we would expect the die to land on the number $3$ about $\dfrac{1}{6}$ of the time, or $5$ times.

![The six sides of a die.](../../../assets/cemc/grade-7-8-mathematics/910ecfb1-Intro-2.svg)

Probability of rolling a $3$ is $\dfrac{1}{6}$

If you actually perform these experiments, then you will likely observe something different.

In $10$ coin tosses, you might only\
observe $4$ heads.

In $30$ rolls of a die, you might\
observe a roll of $3$ twelve times.

In an experiment, we are likely to observe results that differ from what the theoretical probability might predict. Theoretical probability describes what *should* happen and experimental probability describes what *actually* happened.

### Lesson Goals

<!-- -->

-   Calculate experimental probabilities by performing experiments and collecting data.

-   Compare experimental and theoretical probabilities of

    <!-- -->

    -   single events and
    -   two independent events.

### Try This!

Consider a typical paper cup.

[:material-image-outline: Figure: A paper cup being flipped through the air. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/DP3/03/P0/Cups-2.jpg){ .figure-link }

<small>Source: Paper Cups - koosen/iStock/Getty Images</small>

If you were to toss the cup in the air, what is the probability that it will land on its side?

Think about this problem, then move on to the next part of the lesson.

## Experimental Probability

### What Is an Experimental Probability?

If you toss a coin, there are $2$ possible outcomes, heads or tails. These outcomes are equally likely, and so the theoretical probability of tossing heads is $\dfrac{1}{2}$, or $50\%$. And similarly, for tails.

![A coin showing heads.](../../../assets/cemc/grade-7-8-mathematics/7278e83c-Coins-1.svg)

$\text{Probability}=\dfrac{1}{2}$

![A coin showing tails.](../../../assets/cemc/grade-7-8-mathematics/1efb92f4-Coins-2.svg)

$\text{Probability} = \dfrac{1}{2}$

If you were to flip a coin $10$ times, then in theory, we would expect heads to appear $5$ times, or half the time. However, what would happen if you actually tossed a coin $10$ times? I had two students actually do this, and I recorded the outcome of each toss in a table.

**Student 1's Experiment**

|   | Heads | Tails |
| --- | --- | --- |
| Tally | III | IIII II |
| Frequency | $3$ | $7$ |

**Student 2's Experiment**

|   | Heads | Tails |
| --- | --- | --- |
| Tally | IIII I | IIII |
| Frequency | $6$ | $4$ |

The first student actually tossed heads $3$ out of $10$ times. The second student actually tossed heads $6$ out of $10$ times. Neither student got the expected result. You should try this experiment on your own and see what you get.

Neither of these results mean that the theoretical probability is wrong. They simply reflect the fact that most experiments do not behave in practice exactly how we might expect them to in theory. Since we are studying random experiments, it seems like data collected while actually performing experiments should be at least as meaningful as our theoretical analysis. In fact, we can calculate probabilities associated with these experiments.

We use a similar idea as theoretical probability, and we compare favorable trials to the total number of trials. Since a head was observed $3$ out of a total of $10$ tosses, the first student calculates that the probability of tossing heads is

$\dfrac{\text{Number of Heads}}{\text{Number of Trials}} = \dfrac{3}{10}$ or $30\%$

On the other hand, the second student calculates that the probability of tossing heads is

$\dfrac{\text{Number of Heads}}{\text{Number of Trials}} = \dfrac{6}{10}$ or $60\%$

!!! info ""

    An **experimental probability** of an event is a calculation of the chances the event will happen based on experimental results.

More formally, we can write this as

$\text{Experimental Probability} { =\dfrac{\text{Number of Trials With a Favourable Outcome}}{\text{Total Number of Trials}}}$

### Example 1

!!! info ""

    A standard die is rolled $20$ times. The following table summarizes the frequency of each roll.

    |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- |
    | Number Rolled | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
    | Frequency | $4$ | $5$ | $4$ | $0$ | $3$ | $4$ |

    Based on the data, what is the experimental probability of

    <!-- -->

    a.  rolling a $4$?
    b.  rolling an odd number?

??? success "Solution"

    <!-- -->

    a.  Here, we are calculating an experimental probability. Since we rolled the die $20$ times, there were a total of $20$ trials. For a trial to be considered favorable, we must have seen a $4$ rolled. Using the data in the table, we see that $0$ trials resulted in a $4$ being rolled.

        **Number of Trials**: $20$

        **Number of Favourable Trials**: $0$

        Therefore, the experimental probability of rolling a $4$ is

        $\dfrac{0}{20}$ or $0\%$

        Although this may be unfamiliar notation, we're going to write this probability as $0\%$.

    b.  Now let's determine the probability of rolling an odd number. Again, since we rolled the die $20$ times there are a total of $20$ trials. For a trial to be favorable here it must be part of this event, which means an odd number appears. Using the data, we determined that $11$ trials had favorable outcomes.

        We obtain the number $11$ by adding $4+4 +3$ since those are the frequencies of the odd numbers added together.

        **Number of Trials**: $20$

        **Number of Favourable Trials**: $11$

        Therefore, the experimental probability of rolling an odd number is

        $\dfrac{11}{20}$ or $55\%$

    Now if you'd like, you can take a minute to compare those numbers to the theoretical probabilities of the same events. But we'll talk more about that later.

### Check Your Understanding 1

#### Question

A standard die is rolled $24$ times. The following table summarizes the results.

Based on the data, what is the probability of rolling a number that is not divisible by $3$?

| Value | Frequency |
| --- | --- |
| $1$ | $2$ |
| $2$ | $6$ |
| $3$ | $5$ |
| $4$ | $3$ |
| $5$ | $7$ |
| $6$ | $1$ |

??? success "Answer"

    $\dfrac{18}{24} = \dfrac{3}{4}$

    **Feedback**

    Observe the frequencies that correspond to values not divisible by $3$.

    | Value | Frequency |
    | --- | --- |
    | $1$ | $2$ |
    | $2$ | $6$ |
    | $3$ | $5$ |
    | $4$ | $3$ |
    | $5$ | $7$ |
    | $6$ | $1$ |

    There were $24$ trials.

    A number that is not divisible by $3$ was observed in $18$ trials. Thus, the experimental probability of rolling a number that is not divisible by $3$ is $\dfrac{18}{24}$ or $\dfrac{3}{4}$.

#### Online Version

[https://ggbm.at/YxwKCHVx](https://ggbm.at/YxwKCHVx)

### Try This Problem Setup

Now let's return briefly to our Try This problem. There are experiments for which it is very challenging or even impossible to determine the theoretical probability of an event.

Experimental probabilities can be used to study these experiments and make predictions.

!!! info ""

    If you were to toss a paper cup, what is the probability that it will land on its side?

If you toss any paper cup, then there are typically three ways that it can land: on its side, open end facing down, or open end facing up.

[:material-image-outline: Figure: Three paper cups showing the three possible arrangements, one its side, open up, and open down. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/DP3/03/P1/Cups-3.jpg){ .figure-link }

<small>Source: Paper Cup - Alter\_photo/iStock/Getty Images</small>

If these $3$ outcomes are equally likely, then the probability of each would be $\dfrac{1}{3}$.

But if you think about it, the mass and the shape of the cup should affect how it lands. And it's not clear exactly how to predict how these attributes will affect the likelihood of each outcome. I wouldn't even know where to start to try and reason my way to a theoretical probability here. I can, however, pretty easily run trials of this experiment and calculate some experimental probabilities.

So let's set up an experiment. Here, we'll toss a paper cup into the air and record how it lands. I'm willing to assume that there are only three possible outcomes.

Perform $25$ trials on your own, and use the following chart to record your results. I will do the same. And we will come back to this later in the lesson..

Make sure, though, that you toss the cup as randomly as possible. That means toss it high up in the air. Put some spin on it. Try not to land it in any particular way.

|   | On Side | Open End<br> Down | Open End<br> Up |
| --- | --- | --- | --- |
| Tally |   |   |   |
| Frequency |   |   |   |

## Comparing Experimental and Theoretical Probabilities

### Example 2

!!! info ""

    Elina has a bag containing $25$ jelly beans where there are

    <!-- -->

    -   $5$ red
    -   $5$ green
    -   $5$ orange
    -   $5$ purple
    -   $5$ yellow

    If you choose a jelly bean from the bag, what is the probability that it will be red?

??? success "Solution"

    We can now discuss the answer to this question in two different ways, depending on whether we go in a theoretical direction or an experimental direction.

    **THEORETICAL PROBABILITY**

    Analyze the experiment logically.

    Determine the probability that we choose a red jelly bean based on the parameters of the experiment.

    Since there are $25$ jellybeans in total, and $5$ of them are red, the theoretical probability is

    $\dfrac{5}{25}$ or $20\%$

    Next, let's calculate an experimental probability for the same event.

    **EXPERIMENTAL PROBABILITY**

    Here, we need to actually perform the experiment. This means performing the experiment many times and recording how often we actually choose red.\
    We perform $40$ trials and record the outcomes.

    On each trial, we choose one jelly bean from the bag, record its color, and then put it back into the bag. Now, it's important that when you repeat these trials, you put the chosen jelly bean back into the bag each time. Thinking back to our discussions on independent events, hopefully, you can think about why this is important.

    Now, during our trials, here is what we observed.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | Colour | red | green | orange | purple | yellow |
    | Frequency | $12$ | $6$ | $5$ | $9$ | $8$ |

    While we recorded all of our results, we're only really interested in the number of times we chose red. Since $12$ out of the $40$ trials resulted in a red jelly bean, based on this data, the experimental probability of choosing a red jelly bean is

    $\dfrac{12}{40}$ or $30\%$

    Notice that the theoretical and experimental probabilities are not the same. This does not mean that we've done something wrong in our theoretical calculation, nor in our experiment. It just reflects the fact that we have calculated probabilities in two different ways. In most experiments, an experimental probability calculated will not be equal to the reasoned theoretical probability. However, this could happen. In that case, what actually happened is exactly what we expected to happen.

### Check Your Understanding 2

#### Question — Part 1

A standard die is rolled. What is the theoretical probability of rolling a $5$?

#### Answer — Part 1

$\dfrac{1}{6}$

#### Feedback — Part 1

There are $6$ outcomes and $1$ of those outcomes is favourable.

Therefore, the theoretical probability of rolling a $5$ is $\dfrac{1}{6}$.

#### Question — Part 2

The table below summarizes the results of performing trials where a standard die is rolled. Use the data to find the experimental probability of **rolling a $5$**.

Total Number of Trials: $76$

| Value | Frequency |
| --- | --- |
| $1$ | $20$ |
| $2$ | $9$ |
| $3$ | $12$ |
| $4$ | $11$ |
| $5$ | $13$ |
| $6$ | $11$ |

#### Answer — Part 2

$\dfrac{13}{76}$

#### Feedback — Part 2

You performed $76$ trials. Count the number of trials that had favourable outcomes.

#### Online Version

[https://ggbm.at/gujfevfa](https://ggbm.at/gujfevfa)

### Theoretical vs. Experimental Probability

Now let's make one last comparison between theoretical and experimental probabilities.

**THEORETICAL PROBABILITY**

The theoretical probability of an event is always the same as long as the conditions do not change.

As long as we have a bag of $25$ jelly beans all equally likely to be chosen, and $5$ are red, then, in theory, the probability of drawing red is $\dfrac{5}{25}$ or $20\%$.

It is different for experimental probabilities.

**EXPERIMENTAL PROBABILITY**

Experimental probabilities depend on actually running the experiment. So experimental probabilities of events will vary and change depending on the particular data collected.

If we perform the same number of trials again, then we might get a completely different distribution of colors of jellybeans.

Alternatively, we might perform a different number of trials entirely. Previously, we performed $40$ trials and got the following results.

**Experiment 1**

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| Colour | red | green | orange | purple | yellow |
| Frequency | $12$ | $6$ | $5$ | $9$ | $8$ |

Based on the data, the probability is

$\dfrac{12}{40}$ or $30\%$

I repeated this experiment, this time, performing only $30$ trials. And here are the results.

**Experiment 2**

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| Colour | red | green | orange | purple | yellow |
| Frequency | $3$ | $6$ | $8$ | $4$ | $9$ |

Based on the data, the probability is

$\dfrac{3}{30}$ or $10\%$

This is significantly lower than the last number we calculated.

Both of these are experimental probabilities for the same event of the same random experiment.

They are different from each other and different from the theoretical probability. This is typical of experimental probabilities, as we'll see.

### Check Your Understanding 3

#### Question

The results of two experiments are shown below.

Find the experimental probability of **rolling a number that is divisible by $3$** in each case.

**Experiment 1**

A standard die is rolled $18$ times.

| Value | Frequency |
| --- | --- |
| $1$ | $1$ |
| $2$ | $8$ |
| $3$ | $1$ |
| $4$ | $4$ |
| $5$ | $3$ |
| $6$ | $1$ |

**Experiment 2**

A standard die is rolled $21$ times.

| Value | Frequency |
| --- | --- |
| $1$ | $3$ |
| $2$ | $6$ |
| $3$ | $4$ |
| $4$ | $2$ |
| $5$ | $5$ |
| $6$ | $0$ |

??? success "Answer"

    In Experiment 1, the probability is $\dfrac{1}{9}$.

    In Experiment 2, the probability is $\dfrac{4}{21}$.

    **Feedback**

    In Experiment 1, there were $18$ trials and $2$ favourable outcomes. The probability is $\dfrac{2}{18}$ or $\dfrac{1}{9}$.

    In Experiment 2, there were $21$ trials and $4$ favourable outcomes. The probability is $\dfrac{4}{21}$.

#### Online Version

[https://ggbm.at/DM4fPSjV](https://ggbm.at/DM4fPSjV)

## When Is Experimentation Necessary?

### Try This Problem Revisited

!!! info ""

    What is the probability that a paper cup lands on its side when tossed?

??? success "Solution"

    Our best bet here is to try and get an idea of what happens in this experiment by actually performing it. Previously, we discussed how to set up this Try This Problem so that we can calculate through experimentation the likelihood that the cup will land on its side.

    By now, hopefully, you've already performed $25$ trials or more on your own and completed the following table with your results. I will include my personal results here. So that we have something to work with. Remember that the data you collected is likely different than mine, so follow through with my solution as best you can using your own data to calculate each probability.

    Here are the results from $25$ trials.

    |   | On Side | Open End Down | Open End Up |
    | --- | --- | --- | --- |
    | Tally | IIII IIII IIII IIII II | III |   |
    | Frequency | $22$ | $3$ | $0$ |

    Using my data, we performed $25$ trials, and $22$ of those trials showed the cup landing on its side. So based on my data, the probability that the cup will land on its side is

    $\begin{aligned} \text{P(on side)} & \; {= \dfrac{22}{25}} \\ &\; {={ 88\%}} \end{aligned}$

    Now, I didn't ask you to, but you could go further and actually calculate the experimental probability of the other two possible outcomes. So let's go ahead and do that.

    $$
    \begin{align*} \text{P(open end down)} &\; {= \dfrac{3}{25}} \\ &\; {= {12\%} } \end{align*}
    $$

    $$
    \begin{align*} \text{P(open end up)} & \; {= \dfrac{0}{25}} \\ &\;{= {0\%}} \end{align*}
    $$

    So how do you feel about the numerical values we're looking at? Are these around what you would have predicted? I noticed that for my numbers, $88\% +12\% + 0\% = 100\%$. Now, this feels right. If these are the only possible outcomes, then these three numbers will make up the whole. Second, it seems right to me that the probability of the cup landing on its side is much higher than the other two outcomes.

    It seems that landing a cup open end up or open end down would be relatively difficult, even if you put some of into trying to land it in one of those ways. What might feel a little wrong here is that I've calculated a zero percent likelihood of the cup landing open end up. Recall that in our language of theoretical probabilities, a probability of zero indicates an impossible event.

### Rare Events

Let's talk a little bit about this probability of zero. The probability that the cup lands open end up being zero feels misleading.

In theory, it is possible for the cup to land in this way.

What conclusions can we draw from these calculations? I'm not really comfortable declaring that these numbers are a great representation of the experiment.

It makes sense to perform more trials and get a larger data set.

My reasoning is that if you only do a few trials, like $25$, then you might not get a chance to see some of the more rare events happen. I would consider landing open end up to be rare, but not impossible. So to prove to myself that landing a cup open end up is actually possible, I actually tossed a paper cup until I saw the cup land open end up.

Now it took me $119$ trials. And for completeness, let's display all of my results here in this table. My data now shows that none of these three events is impossible. The $1$ successful trial for the open end up case is a small number compared to the total number of trials, but it does confirm that it is possible to land the cup in this way.

|   | On Side | Open End Down | Open End Up |
| --- | --- | --- | --- |
| Frequency | $97$ | $21$ | $1$ |

The probabilities from this round of data with a larger number of trials are around $81\%$, $18\%$, and $1\%$.

$$
\begin{align*} \text{P(on side)} &= \dfrac{97}{119} \\ &\approx 81\% \end{align*}
$$

$$
\begin{align*} \text{P(open end down)} &= \dfrac{21}{119} \\ &\approx 18\% \end{align*}
$$

$$
\begin{align*} \text{P(open end up)} &= \dfrac{1}{119} \\ &\approx 1\% \end{align*}
$$

I'm inclined to trust this data a bit more than my last round, as I have more trials, and so more data to work with. By performing more trials, we have a better chance of seeing "rare events" occur and perhaps see a more reliable representation of the probabilities associated with this experiment.

## Independent Events

### Example 3

Sarah rolls a standard die and tosses a fair coin. The following is a list of all possible outcomes:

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

!!! info ""

    Perform Sarah's experiment $12$ times.

    Record your results in the following table.

    |   |   |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Outcome | $1$, H | $2$, H | $3$, H | $4$, H | $5$, H | $6$, H | $1$, T | $2$, T | $3$, T | $4$, T | $5$, T | $6$, T |
    | Frequency |   |   |   |   |   |   |   |   |   |   |   |   |

    Based on your experiment, what is the experimental probability of rolling a $2$ and flipping heads?

??? success "Solution"

    When I performed $12$ trials of the experiment I got the following data. Remember that since you performed your own experiment, your data will likely be different than mine, so follow along with the solution as best you can.

    |   |   |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Outcome | $1$, H | $2$, H | $3$, H | $4$, H | $5$, H | $6$, H | $1$, T | $2$, T | $3$, T | $4$, T | $5$, T | $6$, T |
    | Frequency | $1$ | $4$ | $1$ | $2$ | $0$ | $0$ | $0$ | $1$ | $2$ | $0$ | $1$ | $0$ |

    There were $12$ trials and $4$ of the trials had favourable outcomes. This means we saw a $2$ on the die and a head on the coin.

    Therefore, based on this data, the experimental probability of rolling a $2$ and flipping heads is

    $$
    \frac{4}{12} = \frac{1}{3}
    $$

    How do you feel about this result? This is much higher than I would have expected. Notice that this value is much larger than the theoretical probability of the same event which is $\dfrac{1}{12}$.

    Looking at the rest of the data, I know that outcomes, such as rolling a $5$ and flipping heads, are not impossible like my data might suggest.

    It seems like $12$ trials is not enough to really explore this experiment. So, on your own, perhaps you can complete more trials and see how this changes your experimental calculations.

### Example 4

!!! info ""

    A bag contains $1$ striped marble and $2$ solid marbles.

    Suppose you draw one marble, replace the marble in the bag, and then draw a second marble.

    Determine the probability that you draw the striped marble from the bag both times

    <!-- -->

    a.  experimentally.
    b.  theoretically.

#### Solution — Part A

To determine the experimental probability of choosing the striped marble both times, we need to actually perform this experiment. Assuming that we cannot tell the two solid marbles apart, there are four possible outcomes of this experiment:

<!-- -->

-   We could draw two striped marbles in a row.
-   We could draw one striped marble and then a solid marble.
-   We could draw a solid marble and then the striped marble.
-   We could draw two solid marbles in a row.

We can use a table to record the frequency of each outcome:

|   | Tally | Frequency |
| --- | --- | --- |
| Striped, Striped |   |   |
| Striped, Solid |   |   |
| Solid, Striped |   |   |
| Solid, Solid |   |   |

It may not be immediately obvious how likely each of these outcomes is. But it is doubtful that they are all equally likely to occur since there are twice as many solid marbles as striped marbles.

Next, let's perform the trials. On our first trial, we reach into the bag and draw a solid marble on the first draw. Then we place the marble back in the bag. After replacing the marble, we make our second draw. And this time, we draw a striped marble.

**Trial 1**

![](../../../assets/cemc/grade-7-8-mathematics/ff13cd57-IndivBalls-1.svg)![](../../../assets/cemc/grade-7-8-mathematics/de1d8afb-IndivBalls-2.svg)

We put a tally mark in the "Solid, Then Striped" column to reflect this outcome.

On our second trial, we draw a striped marble, and then place the marble back in the bag. After replacement, we draw another marble and draw another striped marble.

**Trial 2**

![](../../../assets/cemc/grade-7-8-mathematics/de1d8afb-IndivBalls-2.svg)![](../../../assets/cemc/grade-7-8-mathematics/de1d8afb-IndivBalls-2.svg)

To record this outcome, we put a tally mark in the "Striped, Then Striped" column.

I repeated this process $28$ more times. So I performed a total of $30$ trials. The full data I obtained is in the table.

|   | Tally | Frequency |
| --- | --- | --- |
| Striped, Striped | \|\| | $2$ |
| Striped, Solid | \|\|\|\| | $5$ |
| Solid, Striped | \|\|\|\| \|\| | $7$ |
| Solid, Solid | \|\|\|\| \|\|\|\| \|\|\|\| \| | $16$ |

There were $30$ trials and $2$ trials with a favourable outcome, which means we drew striped both times.

Therefore, the experimental probability is

$$
\dfrac{2}{30}= \dfrac{1}{15}\approx 6.7 \%
$$

Now have a look at the table as a whole, and notice that, according to our trials, it seems much more likely to draw two solid marbles than to draw two striped.

Now, this should make sense in theory since there are twice as many solid marbles as there are striped marbles in the bag. Now let's see how this compares to a calculation of the theoretical probability.

#### Solution — Part B

As we discussed, assuming that we cannot tell the solid marbles apart, there are $4$ possible outcomes of this experiment. Now, we need to analyze how often we would expect to see each outcome in theory.

Let's use a tree diagram as a tool to determine the likelihoods. On the first draw, we are choosing from $3$ marbles, $1$ striped and $2$ solid, and each choice is equally likely.

![](../../../assets/cemc/grade-7-8-mathematics/dd225def-Tree-1.svg)

Now, remember that since we're replacing the first marble, these $2$ draws are independent. So independent of the first draw, on the second draw, we have exactly the same equally likely choices.

![](../../../assets/cemc/grade-7-8-mathematics/640632c8-Tree-2.svg)

While in some sense, there are $4$ possible outcomes, our tree shows exactly $9$ paths. So really, we can think about this as $9$ equally likely outcomes, but some of them will look identical, because the $2$ solid marbles are identical. By how we built the tree, each of these $9$ paths or outcomes is equally likely.

There is exactly $1$ path that corresponds to drawing the striped marble both times.

![](../../../assets/cemc/grade-7-8-mathematics/8a8aad2e-Tree-3.svg)

Therefore, the theoretical probability is

$$
\dfrac{1}{9} \approx 11. 1 \%
$$

Recall that the data we collected gave an experimental probability for this same event of around $7\%$. That means our experimental probability is less than we would have predicted theoretically, but it is reasonably close.

### Check Your Understanding 4

#### Question

What happens when you roll a standard die and toss a fair coin?

The below table summarizes the results after running a number of trials. Use the collected data to find the experimental probability of rolling a $4$ and tossing tails.

Total number of trials: $87$

| Value | Frequency |
| --- | --- |
| $1$, heads | $9$ |
| $1$, tails | $11$ |
| $2$, heads | $7$ |
| $2$, tails | $6$ |
| $3$, heads | $6$ |
| $3$, tails | $9$ |
| $4$, heads | $10$ |
| $4$, tails | $7$ |
| $5$, heads | $5$ |
| $5$, tails | $6$ |
| $6$, heads | $4$ |
| $6$, tails | $7$ |

??? success "Answer"

    $\dfrac{7}{87}$

    **Feedback**

    You performed $87$ trials. Count the number of trials that had favourable outcomes.

#### Online Version

[https://ggbm.at/k4rGDsJG](https://ggbm.at/k4rGDsJG)

### Take It With You

A bag contains $1$ striped marble and $2$ solid marbles.

Suppose you draw one marble from the bag, **do not** **replace** this marble, then draw a second marble from the bag.

Perform trials of this experiment to help determine the probability of drawing

<!-- -->

1.  two marbles that have the same appearance.
2.  two marbles that have a different appearance.

Notice that the setup for this experiment is similar to the previous experiment we discussed. The difference is that we are no longer replacing the marble that we obtained on the first draw. To explore how this change affects the probabilities, set up and run your own trials of this experiment. The more trials you run, the more helpful your results will be.

## Exercises

1.  <!-- -->

    a.  Describe an event with theoretical probability $\dfrac{3}{8}$.
    b.  Describe a situation with an experimental probability of $\dfrac{3}{8}$.

2.  In a factory that manufactures cell phones, $1000$ cell phones were randomly checked. Forty of these phones were found to be defective. What is the experimental probability that a cell phone is defective? What is the experimental probability that a cell phone is not defective?

3.  In a survey, many students in a particular school were asked to name their favourite team in the semi-finals of a major world soccer tournament. The results are shown in the table.

    | Team | Frequency |
    | --- | --- |
    | Croatia | $16$ |
    | Belgium | $17$ |
    | England | $23$ |
    | France | $24$ |

    Based on this data, what is the probability that the favourite team of a randomly selected student from this school is

    <!-- -->

    a.  Croatia?
    b.  not France?
    c.  England or Belgium?

4.  At the grocery store, you randomly checked $23$ cartons of eggs and found that $4$ of these cartons had at least one cracked egg. Describe a random experiment you might be testing, including the possible outcomes. What experimental probabilities can you calculate based on your results?

5.  Students are going to draw a random letter from the word SCRUMPDILLYICIOUS to determine their prize in a game. Someone writes letters on $11$ slips of paper for the draw. Explain why they used $11$ cards but why this setup may not produce the desired experiment.

6.  In an experiment, $150$ thumbtacks were spilled on the floor and the number of tacks pointing up and down were recorded. This experiment was repeated $5$ times and the results are recorded in the following table.

    | Experiment | 1 | 2 | 3 | 4 | 5 |
    | --- | --- | --- | --- | --- | --- |
    | Total Thumbtacks | $150$ | $150$ | $150$ | $150$ | $150$ |
    | Total Thumbtacks pointing up | $84$ | $76$ | $80$ | $68$ | $75$ |

    <!-- -->

    a.  Calculate the experimental probability that a thumbtack lands pointing up for each of the five experiments.
    b.  Combine the results of the five experiments together to get one experimental probability that a thumbtack lands pointing down.

7.  At a two-day charity event, a four-section spinner is used to determine donation amounts.

    [:material-image-outline: Figure: A spinner with four equally spaced areas representing 1, 2, 5, and 10. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Gr78000/Public_Html/units/DP3/03/EAS/Q7.svg){ .figure-link }

    <!-- -->

    a.  Given that all four sections on the spinner are equal in size, what is the theoretical probability of giving a $\$2$ donation?

    b.  The actual donations on the first day of the event were tabulated.

        | Donation | $\$1$ | $\$ 2$ | $\$ 5$ | $\$ 10$ |
        | --- | --- | --- | --- | --- |
        | Number of People | $23$ | $12$ | $28$ | $34$ |

        What is the experimental probability of giving a $\$2$ donation?

    c.  Based on the data from part b), should the organizers switch the places of the $\$ 1$ and $\$ 2$ donations on the spinner? Explain.

    d.  The actual donations on the second day were tabulated.

        | Donation | $\$1$ | $\$ 2$ | $\$ 5$ | $\$ 10$ |
        | --- | --- | --- | --- | --- |
        | Number of People | $14$ | $18$ | $31$ | $40$ |

        Do you think that the spinner was changed for the second day? Explain.

8.  The following bar graph shows the results of rolling a dodecahedron die (labelled with the numbers $1$ – $12$).

    ![A bar graph displaying the results from the following table.](../../../assets/cemc/grade-7-8-mathematics/126d5538-Q8.svg)

    [:material-image-outline: Figure: An image of a 12 sided die. (view at CEMC)](https://courseware.cemc.uwaterloo.ca/web/Gr78000/Public_Html/units/DP3/03/EAS/Dodecahedron.jpg){ .figure-link }

    <small>Source: Die - Katrin\_Timoff/iStock/Getty Images</small>

    |   |   |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Roll | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
    | Frequency | $2$ | $3$ | $2$ | $1$ | $4$ | $3$ | $2$ | $3$ | $5$ | $6$ | $2$ | $3$ |

    <!-- -->

    a.  What is the theoretical probability of rolling a prime number?
    b.  What is the experimental probability of rolling a prime number?
    c.  Which outcome had an experimental probability closest to its theoretical probability?

9.  You and four other classmates conducted an experiment of tossing two coins. You each performed $50$ trials and recorded your results in the following table.\
    *Note: You can actually perform these experiments and use your own data instead of what is given.*

    |   | $2$ heads | $1$ head and $1$ tail | $2$ Tails |
    | --- | --- | --- | --- |
    | You | $13$ | $20$ | $17$ |
    | Classmate 1 | $8$ | $30$ | $12$ |
    | Classmate 2 | $18$ | $21$ | $11$ |
    | Classmate 3 | $16$ | $23$ | $11$ |
    | Classmate 4 | $9$ | $24$ | $17$ |

    <!-- -->

    a.  Whose experiment had results closest to what would be predicted by theoretical probabilities?
    b.  What is the experimental probability for each of the three events in the table, according to the combined results of all $250$ trials?

??? success "Answers and Solutions"

    1.  Answers will vary.

        <!-- -->

        a.  If there is a bag of $8$ marbles, exactly $3$ of which are red, then the theoretical probability of drawing a red marble from the bag is $\dfrac{3}{8}$.
        b.  If a coin is tossed $8$ times and a head is observed $3$ times, then the experimental probability of tossing heads is $\dfrac{3}{8}$.

    2.  The experimental probability that a cell phone is defective is $\dfrac{40}{1000}$ or $\dfrac{1}{25}$ or $4\%$.\
        \
        The experimental probability that a cell phone is not defective is $\dfrac{960}{1000}$ or $\dfrac{24}{25}$ or $96\%$.

    3.  Eighty students were polled in total. We can view this as an experiment with $80$ trials.

        <!-- -->

        a.  Since $16$ out of $80$ students say their favourite team is Croatia, the probability is $\dfrac{16}{80}$ or $\dfrac{1}{5}$.
        b.  Since $24$ students say that their favourite team is France, $56$ have a favourite team that is not France and so the probability is $\dfrac{56}{80}$ or $\dfrac{7}{10}$.
        c.  Since $23$ students say that their favourite team is England and $17$ students say that their favourite team is Belgium, $40$ students have a favourite team of either England or Belgium. Therefore, the probability is $\dfrac{40}{80}$ or $\dfrac{1}{2}$.

    4.  **Experiment**: Selecting a carton of eggs at random.\
        **Possible outcomes**: Carton has no cracked eggs, or carton has at least one cracked egg.\
        Based on the data, the probability that the carton will have at least one cracked egg is $\dfrac{4}{23}$ and the probability that the carton will have no cracked eggs is $\dfrac{19}{23}$.

    5.  There are $11$ different letters appearing in the given word, so each of these letters is written on one slip of paper. \
        However, the $11$ letters do not appear equally often in the word. To simulate randomly choosing a letter from the word, we should have $17$ slips of paper so that each letter is represented the correct number of times. For example, "M" should appear once, "S" should appear twice, and "I" should appear three times, and so on.

    6.  <!-- -->

        a.  <!-- -->

            -   **Experiment 1**: $\dfrac{84}{150} = 56\%$
            -   **Experiment 2**: $\dfrac{76}{150} \approx 51\%$
            -   **Experiment 3**: $\dfrac{80}{150}\approx 53\%$
            -   **Experiment 4**: $\dfrac{68}{150} \approx 45\%$
            -   **Experiment 5**: $\dfrac{75}{150} = 50\%$

        b.  There were $150 \times 5 = 750$ thumbtacks tossed in total. \
            There were $84+76+80+68+75 = 383$ thumbtacks that landed pointing up and so $750 - 383 = 367$ thumbtacks pointing down. \
            Therefore, the experimental probability of a thumbtack landing down is $\dfrac{367}{750} \approx 49\%$.

    7.  <!-- -->

        a.  The theoretical probability of giving a $\$ 2$ donation is $\dfrac{1}{4}$.
        b.  The experimental probability of giving a $\$ 2$ donation is $\dfrac{12}{97}$.
        c.  The data from the first day suggests that it is twice as likely to land on the $\$ 1$ dollar section than the $\$ 2$ section, but this result might have been due to random chance. In theory, these two outcomes are equally likely, so there may be very different results over the next day. It does not necessarily make sense to switch the places of the $\$ 1$ and $\$ 2$ donations on the spinner.
        d.  Even though we saw different results on the second day of the event, there is no way to know if this was because the spinner was changed, or was simply due to chance.

    8.  <!-- -->

        a.  Note that there are $5$ prime numbers on the faces of the die: $2$, $3$, $5$, $7$, and $11$.\
            Since there are $12$ equally likely outcomes (faces) and $5$ are favourable (prime numbered faces), the theoretical probability of rolling a prime number is $\dfrac{5}{12}$.
        b.  According to the graph, there were $36$ trials performed. We obtain this number by adding the twelve frequencies. Adding only the frequencies for the prime numbers, we see that $13$ trials had favourable outcomes. Therefore, the experimental probability of rolling a prime number is $\dfrac{13}{36}$.
        c.  The theoretical probability of each individual outcome is $\dfrac{1}{12}$, and so we are looking for the outcome with an experimental probability that is closest to $\dfrac{1}{12}$. Notice that $\dfrac{1}{12}$ is equivalent to $\dfrac{3}{36}$.\
            Looking at the table, the outcomes $2$, $6$, $8$, and $12$ each have experimental probabilities equal to their theoretical probabilities.

    9.  <!-- -->

        a.  We summarize the theoretical probabilities and the experimental probabilities in the following table.

            |   | $2$ heads | $1$ head and $1$ tail | $2$ tails |
            | --- | --- | --- | --- |
            | Theoretical | $\dfrac{1}{4}=0.25$ | $\dfrac{2}{4} = 0.5$ | $\dfrac{1}{4}=0.25$ |
            | You | $\dfrac{13}{50} = 0.26$ | $\dfrac{20}{50} = 0.4$ | $\dfrac{17}{50}=0.34$ |
            | Classmate 1 | $\dfrac{8}{50} = 0.16$ | $\dfrac{30}{50} = 0.6$ | $\dfrac{12}{50}=0.24$ |
            | Classmate 2 | $\dfrac{18}{50} = 0.36$ | $\dfrac{21}{50} = 0.42$ | $\dfrac{11}{50} = 0.22$ |
            | Classmate 3 | $\dfrac{16}{50} = 0.32$ | $\dfrac{23}{50} = 0.46$ | $\dfrac{11}{50} = 0.22$ |
            | Classmate 4 | $\dfrac{9}{50} = 0.18$ | $\dfrac{24}{50} =0.48$ | $\dfrac{17}{50} = 0.34$ |

            One way to measure whose results were closest to what would be predicted by theoretical probabilities is to calculate the *positive difference* between each individual experimental probability and the corresponding theoretical probability, and then add these three numbers.\
            We do this for Classmate 1 as an example:\
            The three positive differences are $0.25 - 0.16 = 0.09$, $0.6 - 0.5 = 0.1$ and $0.25 - 0.24 = 0.01$. Adding these together, we get $0.09 + 0.1 + 0.01 = 0.2$.\
            Doing this for each of the five experiments, we get the following numbers:

            |   |   |
            | --- | --- |
            | You | $0.2$ |
            | Classmate 1 | $0.2$ |
            | Classmate 2 | $0.22$ |
            | Classmate 3 | $0.14$ |
            | Classmate 4 | $0.18$ |

            Since Classmate 3 has the smallest number in the table, this might suggest that, overall, Classmate 3 had the experiment that was closest to the theoretical predictions.\
            Are there other ways to compare the experiments and get a different conclusion?

        b.  Combining all $250$ trials, we get the following data:

            | $2$ heads | $1$ head and $1$ tail | $2$ tails |
            | --- | --- | --- |
            | $64$ | $118$ | $68$ |

            Using this data, the experimental probability of tossing $2$ heads is $\dfrac{64}{250}= 25.6\%$, of tossing $1$ head and $1$ tail is $\dfrac{118}{250} = 47.2\%$, and of tossing $2$ tails is $\dfrac{68}{250} = 27.2\%$.\
            Notice here that $(0.256 - 0.25) + (0.5 - 0.472) + (0.272 - 0.25) = 0.056$, which is a fair bit smaller than the corresponding numbers for the experiments of each individual Classmate calculated in part a). This suggests that combining all trials produces in an experiment for which the results are much closer the theoretical predictions than any of the individual $50$ trial experiments.
