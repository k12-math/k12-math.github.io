---
title: "A journey through one problem"
source: "https://courseware.cemc.uwaterloo.ca/40/122/assignments/1031"
course: "Problem Solving and Mathematical Discovery"
---

# A journey through one problem

In this module, we'll begin with a single problem. From this problem, we will investigate several related problems and stumble across some problem solving techniques in the process.

Let's get started.

!!! info ""

    **Problem 1**

    How many “different-looking” $2\times2\times6$ solids can be made from $1\times1\times2$ blocks?

We'll walk through the problem solving process in a pretty informal way. See what you can notice about the techniques that we use. We'll come back and formalize these in later lessons.

### Try playing

Let's start by playing with the problem a bit. This is almost always a good first step.

In this course, there will be lots of times when I stop to let you play. Please take the time to do this. This will really help your learning and understanding.

In this problem, you might have something physical that you can use, or you could try by drawing some useful diagrams.

You'll notice here that my father-in-law has made some really nice blocks for me to play with this diagram. Maybe you have a relative who's handy as well.

![Photograph of three potential arrangements with large wooden blocks](../../../assets/cemc/problem-solving/e9488e25-fathers-blocks.png)

<small>© Ian VanderBurgh</small>

Take some time to play to see what kinds of arrangements you can make and perhaps to get a sense of how many arrangements are possible.

So what have you discovered? Do you have any questions about the problem?

Hopefully you've come up with at least a few different looking arrangements. There's also a really good chance that you have convinced yourself that there are quite a lot of different looking arrangements.

Different-looking?

Before we continue, we should ask an important question: what does different-looking mean?

This is pretty difficult to define rigorously. Let's think about this in an intuitive way.

Let's imagine that two solids are built on a flat surface, like a table, and we're looking at them towards one of the vertical edges so that we can see two of the lateral faces and the top face. You can see these in the diagram.

![](../../../assets/cemc/problem-solving/6b57d412-blocks1-5.png)

![](../../../assets/cemc/problem-solving/8fb0ea43-blocks1-6.png)

When we look at two such $2\times2\times6$ solids, if the corresponding vertical and lateral faces look different, we'll call the solids different-looking.

Let's just take a minute and look at these two solids. Do you think that from these diagrams, you could actually reconstruct the solids using blocks?

Hopefully you can see on the bottom layer in both solids there are two flat (horizontal) blocks. In the first diagram, they're pointing towards you. In the second diagram, they're facing side onwards.

![](../../../assets/cemc/problem-solving/1f7c1038-blocks1-12.png)

![](../../../assets/cemc/problem-solving/914bd6ae-blocks1-7.png)

In the second diagram, there are then three vertical blocks that you can see, and that means there must be a hidden vertical block behind that. That might take a bit of convincing.

![](../../../assets/cemc/problem-solving/0b9ac8d5-blocks1-8.png)

Above that, there's a layer of two horizontal blocks side on,\
![](../../../assets/cemc/problem-solving/eae47349-blocks1-9.png)\
then two horizontal blocks pointing at you,\
![](../../../assets/cemc/problem-solving/95b94a49-blocks1-10.png)\
and then two horizontal blocks facing side on, on the very top.\
![](../../../assets/cemc/problem-solving/5d76663c-blocks1-11.png)

Returning to the first diagram, it is a bit more complicated. As we said before, there are two horizontal blocks facing towards you in the bottom layer.

![](../../../assets/cemc/problem-solving/1f7c1038-blocks1-12.png)

Above that there's one horizontal block on the right face facing you, then we can see one vertical block on the left edge. This actually means that there will be a vertical block hidden behind that one in the back left corner. Can you convince yourself of that?

![](../../../assets/cemc/problem-solving/af0ef94a-blocks1-13.png)

Above those two vertical blocks is a horizontal one (facing you). Next to those on the right face are two vertical ones.

![](../../../assets/cemc/problem-solving/b62333cc-blocks1-14.png)

And then above, there are two layers of horizontal blocks.

![The first of horizontal blocks layer is side on, and the second layer is facing you.](../../../assets/cemc/problem-solving/8dec4f38-blocks1-15.png)

So you can see the mix of horizontal and vertical blocks that we can have in such a configuration.

So can we solve this problem? As we'll find out, this problem is actually very difficult. Let's try something simpler to get a sense of what we might actually do to try to solve such a problem.

!!! info ""

    **Problem 2**

    How many “different-looking” $2\times6$ rectangles can be made from $1\times2$ rectangles?

### Try playing

This problem is much easier to get a grasp on and much easier to draw pictures for.

**Question 0:** How many $1\times2$ rectangles will we need to fill the $2\times6$ rectangle?

**Answer:** $6$

Hopefully you can see this relatively quickly. Why? Well the area of a $2\times6$ rectangle is $2\cdot 6$, which is $12$, and the area of a $1\times2$ rectangle is $1\cdot2$, which is $2$. $12 \div 2 = 6$. That means $6$ rectangles are needed to fill that whole area.

**Question 1:** How can these rectangles be placed?

**Answer:** You can see from the two diagrams shown that some of the $1\times2$ rectangles can be horizontal and some can be vertical.

**Two possible arrangements**

![3 horizontal rectangles stacked, 2 vertical rectangles side by side, and 1 horizontal rectangle on top.](../../../assets/cemc/problem-solving/27685c08-blocks2-0-1.png)![2 vertical rectangles side by side, 2 stacked horizontally, and 2 vertically side by side on top.](../../../assets/cemc/problem-solving/6a07cca4-blocks2-0-2.png)

How many different-looking $2\times6$ rectangles can actually be made?

Try this. I'm throwing you in the deep end here. See what you can come up with, and then we'll actually work through this.

### Tiling

Before proceeding, we're going to introduce a bit of language here.

!!! info ""

    A tiling is one of these different-looking ways of making the large rectangle.

    We'll also call the $1\times2$ rectangles tiles.

### Analysis

Let's do some analysis and see if we can come up with an answer, and hopefully a reason for the answer, as well.

When trying to solve a counting problem (we'll see a lot of these later in the course), often the best approach is to find a way to divide up whatever it is we are counting into easy-to-handle **categories** or **cases**. Trying to figure out what those cases are is sometimes a little bit harder.

I'll give you a little bit of a nudge in this. And we'll come back to this later in the course.

**Question**: What are the possible numbers of horizontal tiles?

Think about this for a minute.

**Answer**: The number of horizontal tiles has to be even.

Maybe you figured this out by drawing some diagrams. Maybe you figured this out by reasoning through this.

**Why?** Take a minute to see if you can convince yourself of why.

As we'll see in this course, we will almost always want to ask why and figure these things out. Sometimes I won't ask why. And then you can be suspicious. So why?

Any vertical tiles must come in pairs since a horizontal tile cannot fit beside a vertical tile.

![A horizontal block placed beside a vertical block is wider than the intended rectangle.](../../../assets/cemc/problem-solving/b556574c-blocks2-1.png)

Therefore, the total height within the $2\times6$ rectangle accounted for by vertical tiles must be even. This is because the height of each pair is $2$. Since $6$ is even, the remaining height (which is made up of horizontal tiles) must be even. (Six minus an even number must be even.)

![Vertical tiles with a height of 2 leave a height of 4 to be filed with other tiles.](../../../assets/cemc/problem-solving/b7b51df6-blocks2-3.png)

Therefore, there are $0$, $2$, $4$, or $6$ horizontal tiles.

Let's treat each of these cases separately. And we'll count in each case.

If you didn't get the correct answer to Problem 2 when you tried it earlier, pause right now and try to count the total number of tilings in each of these four categories.

#### Case A: $0$ horizontal tiles

In this case, there are six vertical tiles. And there's only one way to arrange those.

![Six vertical blocks arranged 2 across by 3 tall to form a 2 by 6 rectangle.](../../../assets/cemc/problem-solving/83e215f0-blocks3-1.png)

!!! info ""

    **Conclusion:** $0$ horizontal tiles have $1$ tiling.

#### Case B: $6$ horizontal tiles

Here there are zero vertical tiles and so only one possible arrangement.

![6 horizontal blocks stacked one on top of another to form a 2 by 6 rectangle.](../../../assets/cemc/problem-solving/f105b062-blocks4-1.png)

!!! info ""

    **Conclusion:** $6$ horizontal tiles have $1$ tiling.

#### Case C: $4$ horizontal tiles

So why are we doing these cases in a funny order? Well, we're dealing with the easier cases first and often that's a little simpler. It gets the easy stuff out of the way and allows us to focus a little bit more on the complicated stuff. Of course, that's pretty easy for me to say because I've done this problem before and I know which cases are the easy ones. We'll have to develop some intuition for that throughout the course.

So in case C, there's one pair of vertical tiles and four individual horizontal tiles.

![One possible arrangement is 2 vertical tiles (side by side) with the 4 horizontal tiles stacked on top.](../../../assets/cemc/problem-solving/f3e4c564-blocks5-1-0.png)

Now it's important to note that the horizontal tiles do not need to be paired up. Therefore, the pair of vertical tiles can be above $0$ horizontal tiles, above $1$ horizontal tile, above $2$ horizontal tiles, above $3$ horizontal tiles, or above all $4$ horizontal tiles. That gives us $5$ different tilings.

!!! info ""

    **Conclusion:** $4$ horizontal tiles have $5$ tilings.

#### Case D: $2$ horizontal tiles

This is our last case, two horizontal tiles. This means four vertical tiles. This is actually the hardest case as well.

So we have two pairs of vertical tiles and two individual horizontal tiles. Notice that I said two individual horizontal tiles, so we remember that we don't have to pair them up.

![One possible arrangement is 2 pairs of vertical tiles, one on top of the other, with 2 horizontal tiles stacked on top.](../../../assets/cemc/problem-solving/1ead2ae5-blocks5-2-0.png)

One way to think about this (and there are several different ways) is to think about the two vertical pairs as being fixed. And let's arrange the horizontal tiles around them. Both horizontal tiles can be on top. They can both be in the middle; both on the bottom; one on the top, one in the middle; one on the top, one on the bottom; or one in the middle, one on the bottom. This gives six such tilings.

!!! info ""

    **Conclusion:** $2$ horizontal tiles have $6$ tilings.

### Conclusion

Therefore, the answer to Problem 2 is $1+1+5+6=13$ tilings (the sum of the answers from the individual cases).

I don't yet see how Problem 2 will help us with Problem 1, although it feels good to have actually solved something. Let's try changing this again, a little bit, and see where it can take us.

!!! info ""

    **Problem 3**

    If $n \geq 1$, how many ways are there of tiling a $2\times n$ rectangle with $1\times2$ tiles?

This is a generalization of Problem 2. As we will see, generalizing problem two will help to get a better understanding of what is going on in problem two. And give us insight, eventually, as to how we could approach Problem 1 and other related problems.

Well, out of the blue, this problem seems pretty hard. Let's start with some specific cases, some small values of $n \lt 6$, and see if that helps. We already know the answer for $n=6$. That was Problem 2 and the answer is $13$.

Let's try to solve this for $n = 1,2,3,4$. I would suggest that you keep a table, including $n=5$ and $n=6$, to see if you can guess what's happening as we go along. Patterns in mathematics are wonderful; dangerous, but wonderful.

### Cases: $n = 1,2,3,4$

!!! info ""

    $\boldsymbol{n=1}$: What is the number of ways of tiling a $2\times1$ rectangle using $1\times2$ tiles?

**Answer:** $1$

Just kind of put the tile on top of the rectangle.

![](../../../assets/cemc/problem-solving/05ef959f-blocks6-1.png)

!!! info ""

    $\boldsymbol{n=2}$: What is the number of ways of tiling a $2\times2$ rectangle using $1\times2$ tiles?

**Answer:** $2$

Both tiles are horizontal or both tiles are vertical.

![](../../../assets/cemc/problem-solving/42aacf56-blocks6-2.png)![](../../../assets/cemc/problem-solving/9dabe525-blocks6-3.png)

!!! info ""

    $\boldsymbol{n=3}$: What is the number of ways of tiling a $2\times3$ rectangle using $1\times2$ tiles?

Try this.

**Answer:** $3$

Here, we can have three horizontal tiles or two vertical tiles and one horizontal tile in two different ways, for a total of three.

![An arrangement of three horizontal tiles stacked on top of one another.](../../../assets/cemc/problem-solving/db26467f-blocks7-1.png)![An arrangement that has one horizontal tile with two vertical tiles on top, side by side.](../../../assets/cemc/problem-solving/7987ea80-blocks7-2.png)![An arrangement that has two vertical tiles side by side with one horizontal tile on top.](../../../assets/cemc/problem-solving/7ad7fbf9-blocks7-3.png)

!!! info ""

    $\boldsymbol{n=4}$: What is the number of ways of tiling a $2\times4$ rectangle using $1\times2$ tiles?

Try this as well.

**Answer:** $5$

Here, there are five arrangements. One with zero horizontal tiles, all vertical; three arrangements with two horizontal tiles; and one with four horizontal tiles.

![One way is with four vertical tiles stacked on top of one another in a 2 by 2 arrangement.](../../../assets/cemc/problem-solving/be3d12a7-blocks8-1.png)![An arrangement with two vertical tiles side by side and two horizontal tiles above that.](../../../assets/cemc/problem-solving/24df0c41-blocks8-2.png)![An arrangement with two vertical tiles side by side and one horizontal tiles above and one below.](../../../assets/cemc/problem-solving/31ea3bf3-blocks8-3.png)![An arrangement with two vertical tiles side by side and two horizontal tiles below that.](../../../assets/cemc/problem-solving/eeb33268-blocks8-4.png)![One way is with four horizontal tiles stacked on top of one another in a 1 by 4 arrangement.](../../../assets/cemc/problem-solving/b7562ed0-blocks8-5.png)

### Summary

Let's summarize what we've done to date in a chart. Can you make a guess about what's going on? What kind of a pattern do you see in the second column?

| Height ($n$) | Number of tilings |
| --- | --- |
| $1$ | $1$ |
| $2$ | $2$ |
| $3$ | $3$ |
| $4$ | $5$ |
| $5$ |   |
| $6$ | $13$ |

If you can't yet see this, definitely okay. What if I add the total for $n=5$? The total here is $8$. Does that help?

Probably a lot of you have now seen that we appear to have stumbled across the Fibonacci sequence. That's a bit surprising. Now recall that the Fibonacci sequence begins $1,1,2,3,5,8$. Each term after the second term is the sum of the previous two terms.

Now let's assume for a minute that the pattern continues. Can you fill in the table for $n=7,8,9,10$?

When $n=7$, the entry for the number of tilings, if the pattern continues, should be $13+8$, the sum of the numbers of tilings for $n=6$ and $5$: $13+8=21$. For $n=8$, we get $21+13=34$; for $n=9$, $34+21=55$; and for $n=10$, $55+34=89$. If you are feeling really bored, you could try drawing out the $89$ arrangements for $n=10$.

So are we done with Problem 3?

Well, define $f(n)$ to be the number of tilings of a $2 \times n$ rectangle.

We know, from the work we have done, that $f(1)=1$ and $f(2)=2$, and we guess that $f(n) = f(n-1)+f(n-2)$ for $n \geq 3$.

### Proving

Are we really done? We have found a pattern, but are we certain yet that the pattern continues? What if we checked a few more terms, would that help?

The answer to all of these questions is no. We need to **prove** that this pattern continues.

Would you want to drive across a bridge designed by somebody who assumed that this pattern continued? Probably not.

Here's a neat way to show why this pattern continues.

Let's imagine that we had a $2\times7$ rectangle.

What are the possibilities for what the bottom of any tiling of this rectangle could be? Either there's one horizontal tile or two vertical tiles across the bottom.

![](../../../assets/cemc/problem-solving/d0c07faf-blocks9-0-1.png) ![](../../../assets/cemc/problem-solving/19c67147-blocks9-0-2.png)

Is there any tiling of the $2\times7$ rectangle that could fit in both categories? No.

Does every tiling fit into one of these two categories? Yes.

Once we have placed these bottom tiles, what are the dimensions of the remaining rectangles?

With one horizontal tile on the bottom, the rectangle above it is now $2\times6$. With two vertical tiles on the bottom, the rectangle above that is $2\times5$.

![](../../../assets/cemc/problem-solving/6db513ae-blocks9-1.png) ![](../../../assets/cemc/problem-solving/93674c65-blocks9-2.png)

How does this help? Take a minute to think about this.

Well, in the first instance, the number of ways of tiling the entire $2\times7$ rectangle is exactly the number of ways of tiling a $2\times6$ rectangle, because that's what we have left to fill in, and that's $13$ ways. In the second instance, the number of ways of tiling the $2\times7$ rectangle is exactly the number of ways of tiling a $2\times 5$ rectangle, because that's what's left over.

Since we're counting each tiling exactly once, then the number of ways of tiling a $2\times7$ rectangle is the sum of the numbers of ways of tiling $2\times6$ and $2\times 5$ rectangles, or $13+8$, which is $21$. Take a second and see if you can reproduce that argument. Could you explain it to someone else?

Now can we do this in general? Let's imagine we had a $2\times n$ rectangle. Again, it must have one horizontal or two vertical tiles at the bottom. Every tiling fits into exactly one of these categories. This leaves a $2\times (n-1)$ rectangle left to be tiled in the first case, and a $2\times (n-2)$ rectangle left to be tiled in the second case.

![](../../../assets/cemc/problem-solving/5e005c6c-blocks9-3.png) ![](../../../assets/cemc/problem-solving/9426c3f1-blocks9-4.png)

The number of ways of filling these gaps are $f(n-1)$ (the number of tilings of a $2\times (n-1)$gap) and $f(n-2)$, respectively.

Therefore, $f(n)=f(n-1)+f(n-2)$, and this does work in general.

Now we can sleep well at night driving across that bridge designed using this pattern? Hmm, well, maybe not. But we have proven that this pattern does work.

So how does this connect back to Problem 1? Perhaps we can use this building up method to start with smaller towers and deduce answers for taller ones. Let's hold off for a bit and try two other related problems before coming back.

!!! info ""

    **Problem 4**

    If $n \geq 1$, how many ways are there of tiling a $3\times n$ rectangle with $1\times3$ tiles?

This looks reasonably familiar. Let's see how this works.

### Strategy

Think for a minute about how you might approach this, modeled on what we've done so far. See if you can come up with the strategy without actually doing any mathematics.

Here's one way you might approach this:

<!-- -->

-   Find the answer for some small values of $n$
-   Guess a pattern
-   Use a similar approach to that of Problem 3 to prove that this pattern is true

### Cases: $n=1,2,3,4$

See if you can figure this out for $n=1,2,3,4$. That is, can you determine the number of tilings for a $3\times 1$, $3\times 2$, $3\times 3$, and $3\times 4$ rectangle using $1 \times 3$ tiles?

!!! info ""

    $\boldsymbol{n=1}$: Tiling a $3\times 1$ rectangle

**Answer:** $1$

Again, tile on top of rectangle.

![](../../../assets/cemc/problem-solving/15e692b5-blocks10-0-1.png)

!!! info ""

    $\boldsymbol{n=2}$: Tiling a $3\times 2$ rectangle

**Answer:** $1$

There's still only one way because there is no room to put a vertical $1 \times 3$ tile: both $1 \times 3$ tiles must be horizontal.

![](../../../assets/cemc/problem-solving/0d6751a7-blocks10-0-2.png)

!!! info ""

    $\boldsymbol{n=3}$: Tiling a $3\times 3$ rectangle

**Answer:** $2$

There are two ways to do this: three horizontal tiles or three vertical tiles.

![](../../../assets/cemc/problem-solving/83239a98-blocks10-0-3.png)![](../../../assets/cemc/problem-solving/645a20f7-blocks10-0-4.png)

!!! info ""

    $\boldsymbol{n=4}$: Tiling a $3\times 4$ rectangle

**Answer:** $3$

Things start to get more interesting. We could have four horizontal tiles or three vertical tiles and one horizontal in two different ways, for a total of $3$ arrangements.

![One arrangement of 4 horizontal tiles.](../../../assets/cemc/problem-solving/89ecdd8e-blocks10-0-5.png)![An arrangement of 3 vertical tiles (side by side) with a horizontal tile on top.](../../../assets/cemc/problem-solving/a687b437-blocks10-0-6.png)![An arrangement of 3 vertical tiles (side by side) with a horizontal tile on the bottom.](../../../assets/cemc/problem-solving/c02af3d4-blocks10-0-7.png)

### Finding the pattern

Again, let's make a table and see what we can come up with.

| Height ($n$) | Number of tilings |
| --- | --- |
| 1 | 1 |
| 2 | 1 |
| 3 | 2 |
| 4 | 3 |

Well, we have a nice pattern coming in the second column: $1, 1, 2, 3$. This sure looks like the Fibonacci sequence again. It's kind of weird. But let's run with it. Try to prove this.

So did you have any success? What did you find out? Well, let's work through this in a similar way to what we did in Problem 3 and see what we can do. Let's define $g(n)$ to be the number of tilings of a $3\times n$ rectangle using $1\times3$ tiles. We already know that $g(1) = 1$, $g(2) = 1$, $g(3) = 2$, and $g(4) = 3$.

| Height ($n$) | Number of tilings |
| --- | --- |
| 1 | 1 |
| 2 | 1 |
| 3 | 2 |
| 4 | 2 + 1 = 3 |
| 5 | 3 + 1 = 4 |
| 6 | 4 + 2 = 6 |
| 7 | 6 + 3 = 9 |

In a $3\times n$ rectangle, what must the bottom of a tiling look like? Well, it must consist of either one horizontal or three vertical tiles. Every tiling, again, fits into exactly one of these categories. This leaves gaps above which are $3\times (n-1)$ in the first category, and $3 \times (n-3)$in the second category. The number of ways of filling these in is $g(n-1)$ and $g(n-3)$ respectively.

![](../../../assets/cemc/problem-solving/75199bed-blocks10-1-1.png) ![](../../../assets/cemc/problem-solving/df7c913c-blocks10-1-2.png)

Therefore, $g(n)=g(n-1)+g(n-3)$ for $n \geq 4$.

Wait a second. That's not Fibonacci. But the pattern is Fibonacci. Or is it? Which is right? This is a good moment to insert some self-contradictory advice: Looking for patterns in mathematics is really important, but beware of patterns. We'll talk more about patterns in future lessons.

So which pattern is right? Well, it has to be the one that we've proven, not the one that we saw. Let's try to extend the data using the pattern that we've proven.

If we go back and look at $g(4)$, we see that while it looked like $g(4)=g(3)+g(2)=2+1=3$, it is, in fact, the case that $g(4)=g(3)+g(1)$, which is unfortunately also $2+1=3$. So $3=2+1$, but we have to be careful which one we are using.

For $n=5$, $g(5)$ must be $g(4)+g(2)$. That's $3+1$, which is $4$. We would expect $5$ in the Fibonacci sequence, but $g(5)=4$.

Similarly, $g(6)=g(5)+g(3)=4+2=6$.

And $g(7)=g(6)+g(4)=6+3=9$.

So the pattern starts out looking Fibonacci, and lots of us would have really bet on this, but in fact, it isn't.

### Key take-away

Why is this problem useful?

We were able to use the **proof** to help us determine the **pattern**, rather than using it to convince ourselves of a pattern that we already knew.

!!! info ""

    **Problem 5**

    If $n \geq 1$, how many ways are there of tiling a $3\times n$ rectangle with $1\times 2$ tiles?

We're going to look at one more problem before going back to Problem 1.

Question: How would we guess which problems to try along the way? Well, this is something that's really hard and requires practice and intuition more than an algorithm. We'll talk about this as the course goes along.

You'll note the difference between Problem 5 and Problem 4. In Problem 4, we had $1\times 3$ tiles; in Problem 5, we have $1\times 2$ tiles.

As we'll see, this problem is in fact, a fair bit more complicated than Problem 4. It turns out, though, that this problem will be really helpful when we're going back to solve Problem 1.

Take a minute and think about what the complication might be for this problem. Try some cases, see what you can find.

### Observation when $n$ is odd

**Question:** Can you see any values of $n$ for which there are no tilings?

There are no tilings when $n$ is odd:

<!-- -->

-   the area of a $3\times n$ rectangle is odd, but
-   the area of each tile is even.

Thus, we can't put together $1\times 2$ pieces to make a $3\times n$ rectangle.

So let's try some small even values of $n$.

### Case: $n=2$

!!! info ""

    What is the number of ways of tiling a $3\times 2$ rectangle with $1\times 2$ tiles?

**Answer:** $3$

Three vertical tiles or two horizontal with one vertical arranged in one of two possible ways.

![One arrangement with three vertical tiles.](../../../assets/cemc/problem-solving/e65100d3-blocks11-1.png) ![One arrangement with one vertical tile on the right and two stacked horizontal tiles on the left.](../../../assets/cemc/problem-solving/5304d20a-blocks11-2.png) ![One arrangement with one vertical tile on the left and two stacked horizontal tiles on the right.](../../../assets/cemc/problem-solving/f5ac085c-blocks11-3.png)

Where have you seen this problem before? If you rotate your computer monitor by $90^\circ$, you'll see this is actually the $2\times 3$ case instead of a $3\times 2$ case tiling with $1\times 2$ tiles.

### Case: $n=4$

!!! info ""

    What is the number of ways of tiling a $3\times 4$ rectangle with $1\times 2$ tiles?

Let's look at two subclasses.

Every tiled $3\times 4$ rectangle can either be split into two tiled $3\times 2$ rectangles, as on the left side, or it can't, as on the right side.

![Left side has 3 vertical tiles on the bottom and two stacked horizontal tiles beside a vertical tile on top.](../../../assets/cemc/problem-solving/e7d68942-blocks12-0-1.png) ![Right side has 2 stacked vertical tiles on the right and 2 adjacent vertical tiles between 2 horizontal tiles on the left.](../../../assets/cemc/problem-solving/bd6a12cd-blocks12-0-2.png)

By this I mean, if we draw a horizontal line at height $2$, either it does not intersect the tile or a does.

![Left side: The line at height 2 divides the 3 vertical tiles on the bottom from the tiles on top.](../../../assets/cemc/problem-solving/ddb17f8d-blocks12-1.png) ![Right side: The line at height 2 divides the 2 stacked vertical tiles on the right, but cuts through the 2 vertical tiles on the left.](../../../assets/cemc/problem-solving/5fb89ac7-blocks12-2.png)

If it can be split, then each of the top half and the bottom half is $3\times 2$. And so it can be tiled in three ways. This gives $3 \cdot 3 = 9$ arrangements for the $3\times 4$ rectangle in this subcase.

Suppose now that the rectangle can't be split (as in the right side diagram). This means that at least one tile crosses this imaginary boundary at height $2$. Suppose that the tile is in the leftmost column. This leaves a gap of height $1$ above and below that must be filled with a horizontal tile each. Well, then the top-right corner and bottom-right corner have a little gap that must be filled with a vertical tile each. And that leaves only one central tile left to be placed. So placing the overlapping tile in the left most column actually determines the entire layout.

![](../../../assets/cemc/problem-solving/c6e4ee86-blocks15-1.png)

We can reflect this tiling from left to right to obtain another such tiling. This reflection shows that if we start with an overlapping tile in the rightmost column, then we'll get this reflected arrangement, using the same argument.

![](../../../assets/cemc/problem-solving/5f475f23-blocks16-1.png)

If we start with a tile in the centre column, then we must arrive at one of these two tilings. There aren't any others.

Try to play around and see if you can justify this to yourself.

Therefore, the answer in the $n=4$ case is $9+2=11$.

### General case

Now, let's try the general case.

Let $h(n)$ be the number of tilings of a $3\times n$ rectangle with $1\times 2$ tiles.

What do we know?

<!-- -->

-   $h(2)=3$
-   $h(4)=11$
-   $h(n)=0$ whenever $n$ is odd

Let $n$ be an even integer with $n \geq 6$.

Consider the set of tilings of a $3\times n$ rectangle using $1\times 2$ tiles. In some tilings, the height $2$ boundary is unbroken, like in the $n=4$ case.

This you can see in arrangement category 1. We have a $3\times 2$ rectangle in the bottom, and a $3 \times (n-2)$ rectangle on the top.

**Arrangement 1:**

![](../../../assets/cemc/problem-solving/cb4a67f0-blocks17-1.png)

In some arrangements, the height $2$ boundary is broken by $2$ tiles in the first and second columns (such as in arrangement category 2) or in the second and third columns (such as in arrangement category 3), just like we saw in the $n=4$ arrangement.

**Arrangement 2**

![](../../../assets/cemc/problem-solving/64bdd580-blocks18-1.png)

**Arrangement 3**

![](../../../assets/cemc/problem-solving/11154f51-blocks19-1.png)

So $h(n)$ is the sum of the number of tilings in each of these three arrangement categories. Let's look at each of the three cases.

#### Arrangement 1

![](../../../assets/cemc/problem-solving/cb4a67f0-blocks17-1.png)

In arrangement category 1, there are $h(n-2)$ possible tilings of the top $3 \times (n-2)$ section. That is, the top section is $3 \times (n-2)$, so by definition the number of tilings of that is $h(n-2)$. (We're trying to set up some kind of recursion here.)

Also, there are $3$ possible tilings of the bottom $3 \times 2$ rectangle.

In total, there are $3\cdot h(n-2)$ tilings in arrangement category 1.

#### Arrangement 2

Let's look next at arrangement category 2.

![A horizontal tile on the left with two side by side vertical tiles on top, and a vertical tile to the right. The line of height 2 cuts through the side by side vertical tiles.](../../../assets/cemc/problem-solving/64bdd580-blocks18-1.png)

In arrangement category 2, a vertical tile is needed in the right-hand column to fill the little gap.

![A vertical tile is added so that the right-hand column now contains 2 stacked vertical tiles.](../../../assets/cemc/problem-solving/c9a82eb5-blocks20-0.png)

This leaves a $1 \times 2$ horizontal gap directly to the left. This can be filled with one horizontal tile, which gives us arrangement category 2a:

![A horizontal tile is stacked on top of the two side by side vertical tiles on the left leaving a rectangle on top.](../../../assets/cemc/problem-solving/ab918973-blocks20-1.png)

Or it can be filled with two vertical tiles, which gives us arrangement category 2b.

![Two vertical tiles are stacked directly on top of the side by side vertical tiles on the left leaving a 1 by 1 gap directly on the right.](../../../assets/cemc/problem-solving/83a20ceb-blocks21-1.png)

In Arrangement 2a, there are $h(n-4)$ tilings, because we have removed a $3 \times 4$ rectangle from the bottom of the $3 \times n$ rectangle in one possible way only, and that leaves us a $3 \times (n-4)$ rectangle above to still tile.

We'll come back to arrangement category 2b in a minute.

#### Arrangement 3

Notice that arrangement cateogry 3 is just a left to right reflection of arrangement category 2.

![A horizontal tile on the right with two side by side vertical tiles on top, and a vertical tile to the left. The line of height 2 cuts through the side by side vertical tiles.](../../../assets/cemc/problem-solving/11154f51-blocks19-1.png)

So, again, we have to put a vertical tile in the left-most column, giving us two possibilities: arrangement category 3a, in which there are $h(n-4)$ tilings, or arrangement category 3b.

**Arrangement 3a**

![2 stacked vertical tiles on the left and 2 adjacent vertical tiles stacked between 2 horizontal tiles on the left.](../../../assets/cemc/problem-solving/96e3b10c-blocks20-2.png)

**Arrangement 3b**

![2 stacked vertical tiles on the left and a horizontal tile with 2 sets of adjacent vertical tiles stacked on top on the right.](../../../assets/cemc/problem-solving/290f5c23-blocks22-1.png)

#### General pattern

So to date, we $h(n)$ equals $3h(n-2)$ (that was from arrangement category 1 where the height $2$ boundary was unbroken) plus $2h(n-4)$ (that was from arrangement categories 2a and 3a) plus the two types of tilings from category 2b and 3b.

**Arrangement 2b**

![2 stacked vertical tiles on the right and a horizontal tile with 2 sets of adjacent vertical tiles stacked on top on the left leaving a 1 by 1 gap directly on the right.](../../../assets/cemc/problem-solving/83a20ceb-blocks21-1.png)

**Arrangement 3b**

![Arrangement 2b reflected left to right.](../../../assets/cemc/problem-solving/290f5c23-blocks22-1.png)

Well what happens with these last two categories? Well we can keep running with them, adding a vertical tile in each of the empty spaces and then deciding to put either a horizontal tile or two vertical tiles in its place.

Doing that would give us $2h(n-6)$(from the horizontal tile, like we had above) plus two new categories (from the two vertical tiles) with a bigger and bigger set of blocks already placed.

**Arrangement ?**

![3 stacked vertical tiles on the right and a horizontal tile with 3 sets of adjacent vertical tiles stacked on top on the left.](../../../assets/cemc/problem-solving/bbc2494e-blocks23-1.png)

**Arrangement ?**

![The first arrangement reflected left to right.](../../../assets/cemc/problem-solving/2277e49c-blocks24-1.png)

Because the height of the $3\times n$ rectangle is finite, this series will stop eventually.

**How will this stop?**

#### End of the pattern

Well, eventually we'll have either a $3\times 2$ rectangle on top in the pair of second-to-last arrangements,\
![](../../../assets/cemc/problem-solving/5a8cb8df-blocks24-2-1.png)![](../../../assets/cemc/problem-solving/6f485887-blocks24-2-2.png)\
or we'll have full $3\times n$ tilings with no horizontal breaks in them at all\
![](../../../assets/cemc/problem-solving/068c9da8-blocks24-2-3.png)![](../../../assets/cemc/problem-solving/4a46fb31-blocks24-2-4.png)

Try this perhaps for $n=10$ to see if you can work this out.

### General solution

So what does this give us?

This gives

$$
h(n) = 3h(n-2)+2h(n-4)+2h(n-6)+2h(n-8)+ \cdots + 2h(4)+2h(2)+2
$$

(Remember that $n$ is even, so this pattern does work out this way and the plus $2$ at the end is for the two arrangements that have no horizontal breaks in them at all.)

Now we have waved our hands a little bit here, but I hope you'll believe this based on what we've seen so far.

Using this recursion, this allows us to conclude, for example

$$
\begin{align*} h(6) & = 3h(4)+2h(2)+2 \\ & = 3(11)+2(3)+2 \\ & = 41 \end{align*}
$$

and

$$
\begin{align*} h(8) & = 3h(6)+2h(4)+2h(2)+2 \\ & = 3(41)+2(11)+2(3)+2 \\ & = 153 \end{align*}
$$

and so on.

In this way, we could continue to determine $h(n)$ for any even $n$. Somehow, though, this recurrence relation with the dot-dot-dot in it is not all that satisfying.

There is a neat way to simplify this.

### Improved solution

Let's write out the equations that we would get for $h(n)$ and for $h(n-2)$.

$$
\begin{align*} h(n) =&\ 3h(n-2) + &2h(n-4)+2h(n-6)+2h(n-8)+ \cdots + 2h(4)+2h(2)+2 \\ h(n-2) =& & 3h(n-4)+2h(n-6)+2h(n-8)+ \cdots + 2h(4)+2h(2)+2 \end{align*}
$$

What could we do to get rid of all of this extra dot-dot-dot business?

Well, let's subtract the second equation from the first, we obtain

$$
h(n) - h(n-2) = 3h(n-2) - h(n-4)
$$

On the left side we have $h(n) - h(n-2)$, and on the right side we obtain $3h(n-2)$ (from the first term in the top equation) minus $h(n-4)$ (that's the difference between the second term in the top equation and the first term in the bottom equation).

Rearranging we see

$$
\begin{align*}h(n) - h(n-2) &= 3h(n-2) - h(n-4) \\ h(n) &= 4h(n-2) - h(n-4) \end{align*}
$$

Well that certainly is much nicer, isn't it?

Therefore, the answer to Problem 5 is

$$
h(n) = \begin{cases} 0 & \text{when }n\text{ is odd}\\ 3 & \text{when }n=2\\ 11 & \text{when }n=4\\ 4h(n-2)-h(n-4) &\text{when }n\text{ is even and }n \geq 6 \end{cases}
$$

!!! info ""

    **Return to Problem 1**

    How many “different-looking” $2\times2\times6$ solids can be made from $1\times1\times2$ blocks?

Now finally, let's go back to Problem 1.

### Strategy

Well, hopefully we have a strategy by now.

Modelling what we have done earlier, we let $s(n)$ be the number of different-looking $2\times2\times n$ solids that can be made from $1\times 1 \times 2$ blocks.

We will proceed by

<!-- -->

-   calculating $s(1)$ and $s(2)$, and
-   trying to determine a useful recurrence relation for $s(n)$. (I've used this term a couple of times already.)

!!! info ""

    A recurrence relation is a formula that relates one term in a sequence to one or more previous terms.

### Case: $n=1$

Let's look first at $s(1)$.

We want to build a $2\times2\times1$ solid using $1\times1\times2$ blocks.

The volume of the solid is $2 \cdot 2 \cdot 1 = 4$ and the volume of each block is $1 \cdot 1 \cdot 2 = 2$, so we will need two blocks.

The two blocks must be lying side by side on the flat surface, either pointing towards us or lying across.

![](../../../assets/cemc/problem-solving/c8fc57fa-blocks25-1.png) ![](../../../assets/cemc/problem-solving/b2c79048-blocks25-2.png)

Thus, $s(1)=2$.

### Case: $n=2$

Well, let's look at the case of $n=2$.

One possibility is that the $2\times2\times2$ solid is made up of two $2\times2\times1$ layers. (Hey, we've seen that before in the previous case. )

There are $2$ possible configurations for each layer, and so $2 \cdot 2 = 4$ such solids.

If the $2\times2\times2$ solid cannot be split into layers, then there has to be at least one vertical block.

One possibility is four vertical blocks, and there is $1$ such solid.

![](../../../assets/cemc/problem-solving/2db63774-blocks26-2.png)

Suppose now that there is at least $1$ vertical block but fewer than $4$ vertical blocks.

Let's start by putting the one vertical block in the front left corner.

![](../../../assets/cemc/problem-solving/7f532313-blocks27-0-1.png)

There has to be at least one horizontal block, let's put this along the back face.

![](../../../assets/cemc/problem-solving/619a33c0-blocks27-0-2.png)

While above this block, there has to be another horizontal block.

![](../../../assets/cemc/problem-solving/d329796c-blocks27-0-3.png)

This leaves one vertical block left to fill in the front gap.

![](../../../assets/cemc/problem-solving/07f361f1-blocks27-1.png)

This solid can be rotated in four ways so that the two horizontal blocks go along each of the four side faces, so there are four such arrangements.

![The two horizontal blocks are on the back face.](../../../assets/cemc/problem-solving/07f361f1-blocks27-1.png)![The two horizontal blocks are on the right side face.](../../../assets/cemc/problem-solving/abb94df4-blocks27-2.png)![The two horizontal blocks are on the front face.](../../../assets/cemc/problem-solving/19fb715f-blocks27-3.png)![The two horizontal blocks are on the left side face.](../../../assets/cemc/problem-solving/6792dd5a-blocks27-4.png)\
There are no further possibilities because we have accounted for all possible numbers of vertical blocks, so $s(2)=4+1+4=9$.

### General case

Consider a general $2\times2\times n$ solid made up of $1\times1\times2$ blocks.

As in Problem 5, we're going to try to split this into categories. We consider the following categories:

<!-- -->

1.  We can remove a $2\times2\times1$ layer off of the bottom.
2.  We can remove a $2\times2\times2$ layer off of the bottom, but cannot remove a $2\times2\times1$ layer off of the bottom.
3.  We can remove a $2\times2\times3$ layer off of the bottom, but cannot remove a $2\times2\times2$ layer off of the bottom and cannot remove a $2\times2\times1$ layer off of the bottom.\
    $\vdots$

I think you can see where this is going. We're going to get a lot of cases: perhaps even $n$ cases. But this is going to start to take shape.

#### Considering Arrangements

So let's consider this an arrangement categories, just like we did in Problem 5. These categories don't line up one for one with the bullets in the previous list, but they do capture all of these cases. As we go along, think about why.

So $s(n)$ equals $2$ times the total in arrangement category 1 (here, arrangement category 1 is number of arrangements with a $2\times2\times1$ block pulled off the bottom) plus the number of arrangements in arrangement category 2 (this category has four vertical blocks pulled off the bottom, so this is the case where a $2\times2\times1$ can't be pulled off the bottom and we must have four vertical blocks forming the $2\times2\times2$ case on the bottom) plus $4$ times the total from arrangement category 3 (arrangement category 3 has two vertical blocks on the right face and one horizontal block on the left face).

**Arrangement 1**

![Arrangement 1 has a 2 by 2 by 1 block on the bottom which leaves a 2 by 2 by n-1 space to fill.](../../../assets/cemc/problem-solving/0e1a4069-blocks28-1.png)

**Arrangement 2**

![Arrangement 2 has 4 vertical 2 by 2 by 1 blocks on the bottom covering a 2 by 2 by 2 section.](../../../assets/cemc/problem-solving/c162d2f4-blocks29-1.png)

**Arrangement 3**

![Arrangement 3 has 2 vertical blocks on the right face and 1 horizontal block on the left face.](../../../assets/cemc/problem-solving/a9794f68-blocks30-1.png)

Two comments:

<!-- -->

1.  Why the $4$? Well, the multiplier of $4$ is here because the two vertical blocks could be along any one of the four lateral faces.
2.  Are there more cases? Well, in fact, no. Arrangement category 3 picks up all of the remaining cases. It picks up the cases where there are two vertical blocks and two horizontal blocks, making it $2\times2\times2$ solid on the bottom, and it picks up the cases where there isn't a $2\times2\times2$ solid on the bottom. Think about this for a few minutes.

In arrangement 1, there are $s(n-1)$ ways of completing the remaining solid. You'll notice the multiplier of $2$ out front because there are two ways of doing the $2\times2\times1$ solid on the bottom.

In arrangement 2, there are $s(n-2)$ ways of completing the remaining solid because the top portion has height $n-2$.

Now, let's look at arrangement category 3. Like in Problem 5, there are two possibilities for the gap on the left. Either the gap on the left is filled with one horizontal block, or it's filled with two vertical blocks, creating arrangement category 3a and arrangement category 3b.

**Arrangement 3**

![Arrangement 3 has 2 vertical blocks on the right face and 1 horizontal block on the left face.](../../../assets/cemc/problem-solving/a9794f68-blocks30-1.png)

**Arrangement 3a**

![Arrangement 3a has the gap on the left filled with 1 horizontal block creating a 2 by 2 by 2 block on the bottom.](../../../assets/cemc/problem-solving/46b2be96-blocks31-1.png)

**Arrangement 3b**

![Arrangement 3b has the gap on the left filled with 2 side by side vertical blocks leaving a gap on the right side.](../../../assets/cemc/problem-solving/4e24c821-blocks32-1.png)

In arrangement 3a, there are $s(n-2)$ ways of completing the remaining solid.

Therefore, $s(n)$ equals $2$ times $s(n-1)$ (that was arrangement category 1) plus $5$ times $s(n-2)$(that is adding arrangement category 2 and arrangement category 3a together, with the multiplier of 4 that comes into arrangement of category 3a) plus 4 times the arrangements leftover in arrangement category 3b. Putting this together we have

$$
s(n) = 2s(n-1)+5s(n-2)+4\ \cdot \text{ Arrangement 3b}
$$

But then arrangement category 3b either will get a horizontal block in the gap on the right side, or two vertical blocks.

![Arrangement 3b with a horizontal block on the right side creates a 2 by 2 by 3 block on the bottom.](../../../assets/cemc/problem-solving/161ccc1d-blocks33-1.png) ![Arrangement 3b with two vertical blocks in the right side gap leaving a gap on the left side.](../../../assets/cemc/problem-solving/ee45f61c-blocks33-2.png)

With a horizontal block, the remaining solid on top has height $n-3$, that gives us a contribution of $4s(n-3)$(remember the multiplier $4$ in front of this case) plus $4$ times what comes from the second case (with two vertical blocks in the gap).

Adding this to our equation we have

$$
s(n) = 2s(n-1)+5s(n-2) +4s(n-3) + 4 \cdot \text{second case}
$$

#### General Solution

Continuing in this way (just like we did in Problem 5), we will obtain

$$
s(n) = 2s(n-1)+5s(n-2)+4s(n-3)+4s(n-4)+\cdots + 4s(2)+4s(1)+4
$$

(The last plus 4 will be the possibilities that have no horizontal breaks in them at all.)

Again (as in Problem 5), we can simplify this ugly looking recurrence relation by writing out the recurrence for $s(n)$ and $s(n-1)$ and subtracting.

$$
\begin{align*} s(n) = &\ 2s(n-1) & +\ 5s(n-2)+4s(n-3)+4s(n-4)+ \cdots + 4s(2)+4s(1)+4 \\[1mm] s(n-1) = & & +\ 2s(n-2)+5s(n-3)+4s(n-4)+ \cdots + 4s(2)+4s(1)+4 \end{align*}
$$

Subtracting and simplifying, we obtain

$$
\begin{align*} s(n) - s(n-1) & = 2s(n-1) + 3s(n-2) - s(n-3) \\[1mm] s(n) &= 3s(n-1)+3s(n-2) - s(n-3)\end{align*}
$$

Whew! That was a lot of work to get to that point. But, if you weren't able to follow all of the details, don't worry too much about this.

What are the important parts? Starting with a small case; trying to find a pattern; trying to establish the recurrence relation. These are the themes that I really want you to take away from this.

### Recursion and Case $n=0$

Now you'll note in this recurrence relation (unlike in problem 5) each term relies on the three previous terms.

$$
s(n) = 3s(n-1)+3s(n-2) - s(n-3)
$$

So if we were to write out $s(4)$, it would rely on $s(3)$, $s(2)$, and $s(1)$, but we only have $s(2)$ and $s(1)$.

Do we have to calculate $s(3)$ in order to calculate $s(4)$ and beyond?

We could do this, or we could use the trick of noting that $s(0)=1$.

Well this seems a little odd, doesn't it?

If we have a $2\times 2\times 0$ solid, how many ways are there of making it with $1\times1\times2$ blocks?

Well I think you could argue that the answer might be $0$ or might be $1$. Often in these cases, mathematically, $1$ seems to be the best answer. And in fact, $1$ is the sensible answer—there's only one way of making nothing, that's to do nothing—and it does fit with the recurrence relation with the actual value of $s(4)$.

If you would prefer, try calculating $s(3)$ by yourself.

### Problem 1 Solution

To solve Problem 1, we need to calculate $s(6)$.

To do this, let's build up by calculating $s(3)$ using the recurrence relation with $s(2)$, $s(1)$, and $s(0)$.

$$
\begin{align*} s(3)=3s(2) + 3s(1) - s(0) & = 3(9)+3(2)-1 = 32 \\ s(4)=3s(3) + 3s(2) - s(1) & = 3(32)+3(9)-2 = 121 \\ s(5)=3s(4) + 3s(3) - s(2) & = 3(121)+3(32)-9 = 450 \\ s(6)=3s(5) + 3s(4) - s(3) & = 3(450)+3(121)-32 = 1681 \end{align*}
$$

Finally, we have the answer to Problem 1.

Therefore, there are $1681$ different-looking $2\times2\times6$ solids that can be made using $1\times1\times2$ blocks.

I guess I better get my father-in-law working on making more blocks for me.

## Conclusion

Some concluding thoughts

<!-- -->

-   We've solved a pretty hard problem.
-   We solved some less difficult, but progressively harder problems along the way.
-   We used these easier problems to put together a strategy to solve the original problem.
-   We accidentally discovered some problem solving techniques that we'll discuss in subsequent lessons.
