---
title: "Wrap-up of problem solving techniques"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1047"
course: "Problem Solving and Mathematical Discovery"
---

# Wrap-up of problem solving techniques

So we have now seen roughly a dozen problem solving techniques or strategies. I would recommend that you summarize these somehow and keep a list handy for whenever you're stuck on solving a problem.

The Hungarian born mathematician George Polya was eventually a professor at Stanford University. Aside from being a strong researcher, he made important contributions to mathematics education and in particular, to the consideration of problem solving.

[:material-image-outline: Figure: Portrait of George Polya (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Problem001/6-Techniques5/polya.jpg){ .figure-link }

Biswas, S. (2014). *Portrait of George Polya*.\
Retrieved from https://subhankar-biswas.deviantart.com/

Most famously he wrote a book called *How* *to* *Solve* *It,* which details many ideas about heuristics for problem solving. In our work so far, we have captured what are, in my mind, the most important and most common strategies. Among the additional strategies that Polya discuss are things like:

<!-- -->

-   Can you check the result?\
    That is, is there an easy special case (aha, a simpler problem) that might help confirm that your answer looks reasonable.
-   Dimensional analysis\
    In a problem of a physical nature, are the units of your answer consistent with what they should be?
-   Symmetry\
    Is there some way to exploit symmetry, perhaps geometric or algebraic, to solve the problem?
-   Generalization\
    We talked about trying a simpler case to help find a solution. Sometimes taking a more general approach can help.

Polya's heuristics do point over and over again to what is one of the best implicit problem solving strategies: changing the current problem into a different but equivalent problem (and hopefully one that you have previously solved or that is easier to solve). This idea cannot be underestimated. The best problem solvers are the ones that can connect a new problem to an old one somehow and use techniques that previously worked.

It is worth reflecting on the following quote from Polya:

“Teaching to solve problems is education of the will. Solving problems which are not too easy..., the student learns to persevere through unsuccess, to appreciate small advances, to wait for the essential idea, to concentrate with all his \[or her\] might when it appears. If the student had no opportunity in school to familiarize himself \[or herself\] with the varying emotions of the struggle for the solution his \[or her\] mathematical education failed in the most vital point.”

<small>How To Solve It, First Paperback Printing 1971, Copyright 1957 G.Polya</small>

I do believe that it is important that all students, including the strongest ones, get the chance to struggle and learn to overcome their struggles. It is this perseverance that will be one of the most important lessons that we can teach in math class.

This concludes our section on problem solving techniques. In the next section of the course, we will talk about problem solving in specific areas of mathematics and look at some specific ideas and tools in each, which will, of course, mean that we need to bring our bag of problem solving techniques along with us. Before we move on though, I have good news and I have bad news.

The good news is that the techniques that we have discussed are really useful. The bad news, they are not really comprehensive. Sometimes we have to do something clever. We'll see that in the final example.

!!! info ""

    **Problem 68**

    Ten very small rubber balls begin equally spaced inside a $55$ m long tube with equal spaces before the first ball and after the last ball. They instantly begin to roll inside the tube at a constant velocity of $1$ m/s. When a ball reaches an end of the tube, it falls out of the tube. When two balls bump into each other, they both instantly reverse directions but continue to roll at $1$ m/s. Five configurations giving the initial direction of movement of each ball are shown. For which configuration will it take the least time for more than half of the balls to fall out of the tube?

    <!-- -->

    a.  ![From left to right, the balls are moving right, right, right, left, right, left, left, right, left, and right.](../../../assets/cemc/problem-solving/c409d180-problem68-a.svg)
    b.  ![From left to right, the balls are moving left, right, left, right, right, right, right, left, left, and left.](../../../assets/cemc/problem-solving/12014b6b-problem68-b.svg)
    c.  ![From left to right, the balls are moving right, left, left, right, right, left, left, right, left, and right.](../../../assets/cemc/problem-solving/f3c76e97-problem68-c.svg)
    d.  ![From left to right, the balls are moving left, right, right, left, right, left, left, left, left, and right.](../../../assets/cemc/problem-solving/7c4ad2a2-problem68-d.svg)
    e.  ![From left to right, the balls are moving right, left, right, left, right, left, left, right, left, and left.](../../../assets/cemc/problem-solving/6faa41eb-problem68-e.svg)

Do you have any intuition here?

Take a look at the various configurations. If you had to guess, which would you guess would take the least time?

In principle, we could analyze each of the five scenarios by running the clock slowly forward, calculating the time at which the first collisions take place, redrawing the diagram, calculating the time of the next collisions, and so on. In principle, this will take a really long time, and would be incredibly cumbersome. However, because the balls are really small, and the tube is really long, we can be a little bit clever.

## Narrated solution

Since the rubber balls are very small and the tube is very long (it's $55$ m long), we treat the balls as points with negligible width.

Since the $10$ balls begin equally spaced along the tube with equal spaces before the first ball and after the last ball, then the $10$ balls form $11$ spaces in the tube, each of which is $\frac{55}{11}=5$ m long. When two balls meet and collide, they instantly reverse directions.

**Before a collision**, suppose that ball $A$ is traveling to the right, and ball $B$ is traveling to the left.

![](../../../assets/cemc/problem-solving/94491d3a-problem68-s1.svg)

**After the collision**, ball $A$ is traveling to the left and ball $B$ is traveling to the right.

![](../../../assets/cemc/problem-solving/af9d6dac-problem68-s2.svg)

Because the balls have negligible size, we can instead pretend that balls $A$ and $B$ have passed through each other (there must be some kind of quantum principle in play here) and that now ball $A$ is still travelling to the right and ball $B$ is still travelling to the left, but ball $A$ is now to the right of ball $B$.

![](../../../assets/cemc/problem-solving/fca20fd2-problem68-s3.svg)

he negligible size of the balls is important here, as it means that we can ignore the fact that the balls will travel slightly further, by passing through each other, than they would by colliding. This is very much a real-world kind of simplification.

This means that we can effectively treat each of the $10$ balls as travelling in separate tubes and determine the amount of time each ball would take to fall out of the tube if it travelled in its original direction.

In configuration A,

<!-- -->

-   the first ball is $50$ m from the right end of the tube, so will take $50$ s to fall out (It travels at $1$ m/s),
-   the second ball is $45$ m from the right end of the tube, so will take $45$ s to fall out,
-   the third ball is $40$ m from the right end of the tube, so will take $40$ s to fall out,
-   the fourth ball is $20$ m from the left end of the tube, so will take $20$ s to fall out,
-   and so on.

For configuration A, we can follow the method above and label the amount of time each ball would take to fall out:

![From left to right, the balls are labelled 50, 45, 40, 20, 30, 30, 35, 15, 45, and 5.](../../../assets/cemc/problem-solving/d4a27b01-problem68-s4.svg)

This now turns a very complicated physical problem into one that is really an accounting problem.

We can then make a table that lists for each of the five configurations the amount of time in seconds that each ball, counted from left to right, will take to fall out.

Since there are $10$ balls, then more than half of the balls will have fallen out when $6$ balls have fallen out.

| Configuration | Ball #1 | Ball #2 | Ball #3 | Ball #4 | Ball #5 | Ball #6 | Ball #7 | Ball #8 | Ball #9 | Ball #10 | $6$ balls fallen out |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | $50$ | $45$ | $40$ | $20$ | $30$ | $30$ | $35$ | $15$ | $45$ | $5$ | $35$ |
| B | $5$ | $45$ | $15$ | $35$ | $30$ | $25$ | $20$ | $40$ | $45$ | $50$ | $35$ |
| C | $50$ | $10$ | $15$ | $35$ | $30$ | $30$ | $35$ | $15$ | $45$ | $5$ | $30$ |
| D | $5$ | $45$ | $40$ | $20$ | $30$ | $30$ | $35$ | $40$ | $45$ | $5$ | $35$ |
| E | $50$ | $10$ | $40$ | $20$ | $30$ | $30$ | $35$ | $15$ | $45$ | $50$ | $35$ |

In configuration A, the balls fall out after $5$, $15$, $20$, $30$, $30$, $35$, $40$, $45$, $45$, and $50$ seconds. So $6$ balls have fallen out after $35$ seconds.

By similar reasoning, for configurations B, C, D, and E, $6$ balls have fallen out after $35$, $30$, $35$, and $35$ seconds respectively. Therefore, the configuration for which it takes the least time for more than half of the balls to fall out is C. $\square$

Isn't that a fun problem? We are now ready to dive into problem solving by topic
