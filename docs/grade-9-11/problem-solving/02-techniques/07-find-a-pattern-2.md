---
title: "Find a pattern 2"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1042"
course: "Problem Solving and Mathematical Discovery"
---

# Find a pattern 2

## Written solution — Problem 34

!!! info ""

    **Problem 34**

    Toothpicks are used to make rectangular grids, as shown. Note that a total of $31$ identical toothpicks are used in the $1\times10$ grid.

    How many toothpicks are used in a $43\times10$ grid?

    ![The 1 by 10 grid has 1 row of 10 adjoining squares.](../../../assets/cemc/problem-solving/bc517869-problem34-1row.svg)

    $1\times10$

    ![Two adjoining rows of 10 adjoining squares each for a total of 20 squares made of 52 toothpicks.](../../../assets/cemc/problem-solving/33fdb259-problem34-2row.svg)

    $2\times10$

    ![Three adjoining rows of 10 adjoining squares each for a total of 30 squares made of 73 toothpicks.](../../../assets/cemc/problem-solving/6b7ce8c2-problem34-3row.svg)

    $3\times10$

??? success "Solution"

    In the diagram shown, the $31$ identical toothpicks used in the $1\times10$ grid are separated into $2$ sections.

    The top section, T, is made from $11$ vertical toothpicks and $10$ horizontal toothpicks, or $21$ toothpicks in total.

    The bottom section, B, is made of $10$ horizontal toothpicks.

    The $2\times10$ and $3\times10$ grids are similarly separated into top and bottom sections, as shown.

    We observe that the $1\times10$ grid consists of $1$ top section and $1$ bottom.

    The $2\times10$ grid consists of $2$ top sections and $1$ bottom.

    The $3\times10$ grid consists of $3$ top sections and $1$ bottom.

    Continuing in this way, a grid of size $n\times10$ will consist of $n$ top sections and $1$ bottom section, for any positive integer $n$.

    So then a grid of size $43\times10$ consists of $43$ top sections and $1$ bottom section.

    Each top section is made from $21$ toothpicks and each bottom section is made from $10$ toothpicks.

    Thus, the total number of toothpicks in a $43\times10$ grid is

    $(43\times21)+(1\times10)$ or $903+10$ or $913$. $\square$

    ![A top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)T

    ![A bottom section with 10 horizontal toothpicks.](../../../assets/cemc/problem-solving/691fd7ef-problem34-bottom.svg)B

    $1\times 10$

    ![A top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)T

    ![A second top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)T

    ![A bottom section with 10 horizontal toothpicks.](../../../assets/cemc/problem-solving/691fd7ef-problem34-bottom.svg)B

    $2\times 10$

    ![A top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)T

    ![A second top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)T

    ![A third top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)T

    ![A bottom section with 10 horizontal toothpicks.](../../../assets/cemc/problem-solving/691fd7ef-problem34-bottom.svg)B

    $3\times 10$

!!! info ""

    **Problem 32**

    The product of $N$ consecutive four-digit positive integers is divisible by $2010^2$. What is the least possible value of $N$?

Before returning to look at problems that involve finding a pattern, let's look at this problem that reminds us of the importance of taking care and not making implicit assumptions.

### Thinking about the problem

A couple of good first questions to ask are:

<!-- -->

1.  Can we actually do this? (Do such lists exist?)
2.  Can we find an easy way of doing this that uses a lot of 4-digit integers (rather than not too many)?

Turns out the answer to both is yes.

### Rough work

Let's look first at the list of positive integers from $2010$ to $4020$. Multiply these all together: $2010 \cdot 2011 \cdot 2012 \cdot \ldots \cdot 4019 \cdot 4020$. This product is divisible by $2010^2$.

Why is that? Because each of $2010$ and $4020$ is divisible by $2010$.

If there are $N$ integers in the above list, **what is the value of $N$?** Take a minute and see if you can figure this out.

This is a point where care is required. Here $N=2011$ because we are counting both end numbers in the list.

Now surely we can do this with a smaller $N$. How? Well, let's try breaking up $2010$ somehow.

#### Breaking up $2010$

Let's find the prime factorization of $2010$. Note that $2010 = 10 \cdot 201$(That's not a prime factorization but it's helpful to get there.) And that equals $2 \cdot 5 \cdot 3 \cdot 67$ and each of these factors is prime. Therefore, $2010^2 = 2^2 3^2 5^2 67^2$.

When we multiply the list of $N$ consecutive integers together, somehow we have to have two factors of $67$. So one possibility is that our list of integers includes two different multiple of $67$. In this case, $N \geq 68$ because consecutive multiples of $67$ differ by $67$.

The list ${2010},2011,\ldots,2076, {2077}$ satisfies the desired property. Note that $2010$ and $2077$ are both multiples of $67$ so we have two factors of $67$. Can you see why we have enough factors of $2$, $3$, and $5$ in this product?

Well that's okay. That's a shorter list than a list with $2011$ numbers in it, but can we do better?

Well, one way to think about doing better would be to include two factors of $67$ in the same integer. Can we do this?

Well, yes we can: $67^2 = 4489$, which has four digits.

So let's consider a list of $N$ consecutive integers, including $4489$. Take a moment and see how short a list you can come up with that includes $4489$ and whose product is divisible by $2010^2$.

Since the product of the integers in this list must have two factors of $5$ and no single integer close to $4489$ has a factor of $25$,

then it seems likely that the best option is to include two integers in the list that are multiples of $5$.

To minimize the number of integers in the list, we try including $4485$ and $4490$. This gives a candidate list to multiply together of $4485, 4486, 4487, 4488, 4489, 4490$.

Let's analyze the prime factors here.

The product of these integers includes

<!-- -->

-   two factors of $67$ (in $4489$),
-   two factors of $5$ (in $4485$ and $4490$),
-   two factors of $2$ (in $4486$ and $4488$, although there are a bunch of other factors of $2$ lying around), and
-   two factors of $3$ (in $4485$ and $4488$).(Why is that? Can you tell?)

Thus, the product of these six integers is divisible by $2010^2$, and this is the shortest list that includes $4489$ with this property.

Well that's great. We started with $2011$, we thought about a possibility where $N$ was $68$, and now we have $N=6$. That must be the smallest possible value. **Or is it?** Is there another way that we could do this?

##### A second possibility

Is there another four-digit integer that is a multiple of $67^2$?

Yes! $2 \cdot 67^2 = 8978$

So let's consider a list of consecutive integers that includes $8978$. There is a nearby integer containing two factors of $5$, namely $8975$. This means that the distance between two consecutive multiples of $5$ might not actually be the limiting factor in the length of the list of integers that we're multiplying together. You could actually think about this in terms of a chemistry kind of analysis, thinking about limiting reagents.

So, we start with the list

$$
8975, 8976, 8977, 8978
$$

and check to see if it has the required property.

The product of these integers includes

<!-- -->

-   two factors of $67$ (in $8978$),
-   two factors of $5$ (in $8975$), and
-   two factors of $2$ (in $8976$, which is a multiple of $4$).

However, the only integer in this list divisible by $3$ is $8976$, which has only one factor of $3$. (It's not actually divisible by $9$ as well.)

To include a second factor of $3$, we must include a second multiple of $3$ in the list.

Thus, we extend the list by one number to

$$
8975, 8976, 8977, 8978, 8979
$$

(If we tried to go in the other direction we'd have to extend by two numbers.)

Therefore, the product of the five numbers from $8975$ to $8979$ inclusive is a multiple of $2010^2$.

The length of this list is $5$, and this must be the shortest possible list whose product is a multiple of $2010^2$. Thus, the smallest possible value of $N$ is $5$.

Why is this the shortest?

Well, we've looked at all possible four digit numbers that are multiples of $67^2$.

I like this problem. In it, it's very easy to get distracted by the shininess of the $4489$ once we find that the first time and lose track of the fact that there might be another way to get two factors of $67$ in the same integer.

## Find a pattern

Let's return to problems where finding a pattern is an important component to the solution. Recall that we've looked at three different ways in which this might help. Finding a pattern can help us to

<!-- -->

-   solve a problem directly,
-   find the next step, or
-   make a guess as to what is happening.

In the previous lesson, we looked at several problems which involved looking at individual terms and sequences. Now let's move on to some more advanced problems.

!!! info ""

    **Problem 33**

    Daryl first writes the perfect squares as a sequence:

    $$
    1, 4, 9, 16, 25, 36, 49, 64, 81, 100, \dots
    $$

    After the number $1$, he then alternates by making two terms negative followed by leaving two terms positive.

    Daryl's new sequence is

    $$
    1,-4,-9,16, 25,-36,-49, 64, 81,-100,\dots
    $$

    What is the sum of the first $2018$ terms in this new sequence?

Take some time to play to see what kind of patterns you can find.

### Rough work

So what did you find? When looking for patterns, it makes good sense to try to take advantage of the structure of the pattern.

In Daryl's new sequence, the terms are grouped in groups of four, or at least that's one way to look at it. So let's look at the partial sums of these individual groups of four.

$$
\begin{align*} 1 - 4 - 9 + 16 &=4\\ 25 - 36 - 49 + 64&=4 \\ 81 - 100 - 121 + 144&=4 \end{align*}
$$

Hey, I think I have a pattern here. You'll notice in each of these groups of four the signs go plus, minus, minus, plus; plus, minus, minus, plus; and so on. So this raises two questions.

**Does this pattern continue? If the pattern does continue, what is the answer to the problem?**

Let's answer the first question first.

Suppose $n$ is a positive integer.

Consider a group of four consecutive integers beginning with $n$.

Add the squares of the first and fourth of these numbers and subtract the squares of the second and third of these numbers. In other words, let's calculate

$$
\begin{align*} n^2 - (n+1)^2 - (n+2)^2 + (n+3)^2 &=n^2 - (n^2 + 2n + 1) - (n^2 + 4n + 4) + (n^2 + 6n + 9)\\ &=4 \end{align*}
$$

So, that means in Daryl's sequence whenever you take a group of four terms in this kind of way, we'll always get an answer of $4$ as a partial sum. This means that the pattern does continue.

Now you might notice that we've actually ignored some of the structure in Daryl's sequence. In Daryl's sequence, $n+3$ is always a multiple of $4$, but here we haven't actually used that fact.

So the pattern continues.

Well, we know the pattern continues so let's try to answer the problem.

We want to look at the first $2018$ terms of Daryl's sequence.

The first $2016$ terms (notice $2016$ is a multiple of $4$) include $\tfrac{1}{4}\cdot 2016 = 504$ groups of four terms.

From the algebraic work, each of these groups has a net sum of $4$, and that means the total sum of the $2016$ terms is $504\times4$ for a total sum of $2016$.

The remaining two terms are $+2017^2 - 2018^2$ and that gives us a net of $-4035$.

Therefore, the sum of the first $2018$ terms in Daryl's sequence is $2016$ (that came from the first $2016$ terms) minus $4035$ (from the last two terms) for a total of $-2019$.

Now we haven't actually written up a formal solution here but we figured out an answer. Think about how you might write up the solution incorporating all the elements that we need in order to fully justify the answer.

!!! info ""

    **Problem 34**

    Toothpicks are used to make rectangular grids of adjoining squares, as shown. Note that a total of $31$ identical toothpicks are used in the $1\times10$ grid.

    $1\times10$

    ![The 1 by 10 grid has 1 row of 10 adjoining squares.](../../../assets/cemc/problem-solving/bc517869-problem34-1row.svg)

    $2\times10$

    ![Two adjoining rows of 10 adjoining squares each for a total of 20 squares made of 52 toothpicks.](../../../assets/cemc/problem-solving/33fdb259-problem34-2row.svg)

    $3\times10$

    ![Three adjoining rows of 10 adjoining squares each for a total of 30 squares made of 73 toothpicks.](../../../assets/cemc/problem-solving/6b7ce8c2-problem34-3row.svg)

    How many toothpicks are used in a $43\times10$ grid?

Problem 34 involves toothpicks. I'm going to get out my trusty bag of toothpicks that I brought along with me.

[RUSTLE\]

Oh\. Oh no. I dropped all of my toothpicks. I'll be back in a minute.

### Try playing

I'll leave half of you to build a $43\times10$ grid out of toothpicks, and then count the toothpicks. The other half of us will try to find a pattern here. Hopefully it's clear the drawing of $43\times10$ grid out is probably not the best approach. Finding a pattern does seem like a great approach. What kinds of patterns do you see? Let's try playing.

### Narrated solution 1

In the diagrams shown, the $31$ identical toothpicks, used in the $1\times10$ grid, are separated into two sections. The top section, labeled T, is made from $11$ vertical toothpicks and $10$ horizontal toothpicks, or $21$ toothpicks in total. The bottom section, B, is made up of $10$ horizontal toothpicks.

![](../../../assets/cemc/problem-solving/79678981-problem34-top.svg) **T** $\begin{cases} 11\text{ vertical}\\ 10\text{ horizontal} \end{cases}$

![](../../../assets/cemc/problem-solving/691fd7ef-problem34-bottom.svg)**B** $\begin{cases} 10\text{ horizontal} \end{cases}$

The $2 \times 10$ and $3\times10$ grids are also separated into top and bottom sections as shown.

![A top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)**T**

![A second top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)**T**

![A bottom section with 10 horizontal toothpicks.](../../../assets/cemc/problem-solving/691fd7ef-problem34-bottom.svg)**B**

$2 \times 10$

![A top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)**T**

![A second top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)**T**

![A third top section with 10 horizontal and 11 vertical toothpicks.](../../../assets/cemc/problem-solving/79678981-problem34-top.svg)**T**

![A bottom section with 10 horizontal toothpicks.](../../../assets/cemc/problem-solving/691fd7ef-problem34-bottom.svg)**B**

$3\times10$

Now we observe that the $1\times10$ grid consists of $1$ top section and $1$ bottom. The $2 \times 10$ grid consists of $2$ top sections and $1$ bottom. The $3\times10$ grid consists of $3$ top sections and $1$ bottom. Continuing in this way, a grid of size $n \times 10$ should consist of $n$ top sections and $1$ bottom section. There's $1$ top section for each row.

So then a grid of size $43\times10$ must consist of $43$ top sections and $1$ bottom section. Each top section is made from $21$ toothpicks and each bottom section is made from $10$ toothpicks.

Thus, the total number of toothpicks in a $43\times10$ grid is

$$
\begin{align*} (43\times21)+(1\times10) & = 903 + 10 \\ & =913\qquad\quad \square \end{align*}
$$

There's a nice solution.

### Narrated solution 2

In the second solution we can count the toothpicks a bit more directly by counting horizontal and vertical toothpicks separately.

In a $43 \times 10$ grid of toothpicks, there are $44$ rows of horizontal toothpicks. There's $1$ above the top row in the grid and $1$ below each of the $43$ rows below.

Each of these rows includes $10$ toothpicks because there are $10$ columns.

Also, there are $11$ columns of vertical toothpicks: $1$ to the left of the first column in the grid and $1$ to the right of each of the $10$ columns.

Each of these columns includes $43$ toothpicks.

In total, there are $44 \cdot 10 + 11 \cdot 43 = 440 + 473 = 913$ toothpicks. $\square$

### Written solution

See the side navigation for a formal written solution to Problem 34.

!!! info ""

    **Problem 35**

    Let $t_n$ equal the integer closest to $\sqrt{n}$.

    For example, $t_1 = t_2 = 1$ since $\sqrt{1} = 1$ and $\sqrt{2} \approx 1.41$, and $t_3 = 2$ since $\sqrt{3} \approx 1.73$.

    What is the value of the sum of the reciprocals of the first $2020$ terms in the sequence? That is, what is$\dfrac{1}{t_1} + \dfrac{1}{t_2} + \dfrac{1}{t_3} + \dfrac{1}{t_4} + \cdots + \dfrac{1}{t_{2018}}+ \dfrac{1}{t_{2019}}+ \dfrac{1}{t_{2020}}$?

Hang on, this one is a fair bit harder.

Actually calculating this sum term by term is almost certainly a bad idea. There are too many terms and the number is close to the current year, so that suggests there might be a pattern involved here. What's our strategy?

### Rough work

Well, let's try a few values of $n$ to see what kind of pattern we can find in the values of $t_n$. Then prove this pattern and use it to calculate the desired sum.

If we go back and think about the big headings that we're looking at under finding a pattern, this falls under the category of make a guess as to what's happening. Take a couple of minutes to calculate $\sqrt{n}$ and the value of $t_n$ for the first, let's say $20$ or so terms in the sequence.

Really\. Please do this. This will actually really help you try to figure out what's going on.

Calculate $\sqrt{n}$ and $t_n$ for the first $20$ or so terms in the sequence. Well, here's a table that shows $n$, $\sqrt{n}$, and $t_n$ for $n=1$ all the way up to $21$. In each case, you'll see that $\sqrt{n}$ row contains an approximation of the square root of $n$ to two decimal places. Note this is not actually $\sqrt{n}$ in any of these cases except for the perfect squares.

|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ | $13$ | $14$ | $15$ | $16$ | $17$ | $18$ | $19$ | $20$ | $21$ |
| $\sqrt{n}$ | $1$ | $1.41$ | $1.73$ | $2$ | $2.24$ | $2.45$ | $2.65$ | $2.83$ | $3$ | $3.16$ | $3.32$ | $3.46$ | $3.61$ | $3.74$ | $3.87$ | $4$ | $4.12$ | $4.24$ | $4.36$ | $4.47$ | $4.58$ |
| $t_n$ | $1$ | $1$ | $2$ | $2$ | $2$ | $2$ | $3$ | $3$ | $3$ | $3$ | $3$ | $3$ | $4$ | $4$ | $4$ | $4$ | $4$ | $4$ | $4$ | $4$ | $5$ |

What do you notice?

<!-- -->

-   $t_n=1$ for $2$ values of $n$,
-   $t_n=2$ for $4$ values of $n$,
-   $t_n=3$ for $6$ values of $n$,
-   $t_n=4$ for $8$ values of $n$.

What's our conjecture? Well it looks like $t_n=k$ for $2k$ values of $n$.

Isn't that nice? Wonder if that's going to help? And even if we can prove that, can I use it to calculate the sum?

Well let's see. Let's assume that this is true, calculate the sum if we can, and then prove this fact after we've calculated the whole sum. Why am I doing this in this order? This is kind of a personal preference.

In this problem, to me, I would rather go after the sum and not obscure it too much with trying to figure out exactly why this pattern is true. And then we'll come back and justify the pattern.

### Narrated solution part 1: Calculate the sum

Calculating the sum is still non-trivial. What's our strategy?

Well, a good strategy would be to find a good point in the cycle to stop and then deal with some leftover terms. This is kind of what we did in Daryl's problem earlier.

Note that $\sqrt{2020} \approx 44.94$ and so $t_{2020}=45$.

This means that before this point in the sequence, we have included all terms with $t_{n} \leq 44$.

According to our conjecture, how many terms should this be? Well, the number of terms with $t_n \leq 44$ should be

$$
\begin{align*} 2+4+6+\cdots + 86+88 & = 2(1+2+3+\cdots+43+44) \\ & = 2\left(\tfrac{1}{2}(44)(45)\right) \\ & = 44(45)\\ & =1980 \end{align*}
$$

Well, let's check this just to be really sure.

Note that $\sqrt{1980}\approx 44.497$ giving $t_{1980}=44$, and $\sqrt{1981} \approx 44.508$ giving $t_{1981} = 45$. So we have, in fact, found a break in the cycle here.

Since $t_{1981}=t_{2020}=45$, then each of the terms from $t_{1981}$ to $t_{2020}$ inclusive equals $45$.

Therefore, there are $40$ terms that equal $45$.

So, the required sum we can calculate by looking at the pattern part plus the tail. Thus, the required sum equals

$$
2\left(\frac{1}{1}\right)+4\left(\frac{1}{2} \right)+6\left(\frac{1}{3} \right)+\cdots + 86\left(\frac{1}{43} \right)+88\left(\frac{1}{44} \right)+40\left(\frac{1}{45} \right) = 2+2+2+\cdots + 2 + 2 + \frac{8}{9}
$$

where there are $44$ copies of $2$.

Therefore, the sum equals $88\frac{8}{9}$.

I should just reinforce, before we go on, that we're still making an assumption here. We still made an assumption about what these terms are and the pattern that generates them. Now we need to go back and we need to prove that pattern.

### Narrated solution part 2: Prove the conjecture

In particular, we need to prove that for each positive integer $k$, there are $2k$ terms $t_n$ that equal $k$.

In order to have $t_n=k$, we need $k - \frac{1}{2} \leq \sqrt{n} \lt k+\frac{1}{2}$. (In other words, $\sqrt{n}$ needs to round to $k$. Putting it another way, $\sqrt{n}$ has to be less than $k.5$, whatever that means, and bigger than or equal to $(k-1).5$.)

Since $n$ and $k$ are positive,

<!-- -->

-   $k-\frac{1}{2} \leq \sqrt{n}$ is equivalent to $(k-\frac{1}{2})^2 \leq n$(we can square both sides since both sides are positive), and
-   $\sqrt{n} \lt k+\frac{1}{2}$ is equivalent to $n \lt (k+\frac{1}{2})^2$.

Therefore, we need

$$
\begin{align*} \left(k-\frac{1}{2}\right)^2 & \leq n &\lt \left(k+\frac{1}{2}\right)^2 \\ k^2-k+\frac{1}{4} & \leq n &\lt k^2 + k + \frac{1}{4} \end{align*}
$$

Since $n$ is an integer (as is $k$), the first integer bigger than $k^2-k+\frac{1}{4}$(which isn't an integer) is $k^2-k+1$, and the first integer smaller than $k^2 + k + \frac{1}{4}$is $k^2+k$. So we get

$$
k^2-k+1 \leq n \leq k^2+k
$$

How many values of $n$ are there in this range?

There are $(k^2+k)-(k^2-k+1)+1=2k$ such values of $n$, as required. (Again, to count the endpoints properly in this interval we take the top number, subtract the bottom number, and add $1$.)$\square$

This concludes the second part of our lesson on finding a pattern.
