---
title: "Probability"
source: "https://courseware.cemc.uwaterloo.ca/40/126/assignments/1061"
course: "Problem Solving and Mathematical Discovery"
---

# Probability

## Written solution — Problem 135

!!! info ""

    **Problem 135**

    Nylah has her living room lights on a timer. Each evening, the timer switches the lights on randomly at exactly 7:00 p.m., 7:30 p.m., 8:00 p.m., 8:30 p.m., or 9:00 p.m. Later in the evening, the timer switches the lights off at any random time between 11 p.m. and 1 a.m. For example, the lights could be switched on at exactly 7:30 p.m. and off at any one of the infinite number of possible times between 11 p.m. and 1 a.m. On a given night, Nylah's lights are on for $t$ hours. What is the probability that $4 \lt t \lt 5$?

??? success "Solution"

    Nylah's lights come on randomly at one of the times 7:00 p.m., 7:30 p.m., 8:00 p.m., 8:30 p.m., or 9:00 p.m., each with probability $\frac{1}{5}$.

    What is the probability that the lights come on at 7:00 p.m. and are on for $t$ hours with $4\lt t\lt 5$?

    If the lights come on at 7:00 p.m. and are on for between $4$ and $5$ hours, then they go off between 11:00 p.m. and 12:00 a.m.

    Since the length of this interval is $1$ hour and the length of the total interval of time in which the lights randomly go off is $2$ hours (11:00 p.m. to 1:00 a.m.), then the probability that they go off between 11:00 p.m. and 12:00 a.m. is $\frac{1}{2}$.

    Therefore, the probability that the lights come on at 7:00 p.m. and are on for $t$ hours with $4\lt t\lt 5$ is $\frac{1}{5}\cdot\frac{1}{2}=\frac{1}{10}$.

    Similarly, if the lights come on at 7:30 p.m., they can go off between 11:30 p.m. and 12:30 a.m., and the probability of this combination of events is also $\frac{1}{5}\cdot\frac{1}{2}=\frac{1}{10}$.

    Similarly again, the probability of the lights coming on at 8:00 p.m. and going off between 12:00 a.m. and 1:00 a.m. is also $\frac{1}{10}$.

    If the lights come on at 8:30 p.m., then to be on for between $4$ and $5$ hours, they must go off between 12:30 a.m. and 1:00 a.m. (They cannot stay on past 1:00 a.m.)

    The probability of this combination is $\frac{1}{5}\cdot\frac{1/2}{2}=\frac{1}{5}\cdot\frac{1}{4}=\frac{1}{20}$.

    If the lights come on at 9:00 p.m., they cannot be on for more than $4$ hours, since the latest that they can go off is 1:00 a.m.

    Therefore, the probability that the lights are on for between $4$ and $5$ hours is $3\cdot \frac{1}{10}+\frac{1}{20}=\frac{7}{20}$.

    (We note that we can safely ignore the question of whether the lights coming on at 7:30 p.m. and going off at exactly 11:30 p.m., for example, affects the probability calculation, because 11:30 p.m. is a single point in an interval containing an infinite number of points, and so does not affect the probability.) $\square$

To conclude our discussion of counting, we will look at four problems involving probability.

Counting and probability are very much linked.

Many probability problems involving counting twice.

<!-- -->

-   Once to count all possibilities in some “universe.”
-   Then to count all of these possibilities that satisfy some specific condition.

We'll look at four problems that require different approaches.

!!! info ""

    **Problem 133**

    Box 1 contains one gold marble and one black marble. Box 2 contains one gold marble and two black marbles. Box 3 contains one gold marble and three black marbles. Whenever a marble is chosen randomly from one of the boxes, each marble in that box is equally likely to be chosen. A marble is randomly chosen from Box 1 and placed in Box 2. Then a marble is randomly chosen from Box 2 and placed in Box 3. Finally, a marble is randomly chosen from Box 3. What is the probability that the marble chosen from Box 3 is gold?

Because the number of possible outcomes is small and there are only three iterations, this problem is well set up to follow this through carefully step by step. Here, we'll work systematically and we'll just do it.

## Narrated solution

When a marble is chosen from Box 1, the probability is $\frac{1}{2}$ that it will be gold and the probability is $\frac{1}{2}$ that it will be black. Thus, after this choice is made, there is a probability of $\frac{1}{2}$ that Box 2 contains $2$ gold marbles and $2$ black marbles, and there is a probability of $\frac{1}{2}$ that Box 2 contains $1$ gold marble and $3$ black marbles.

In the first case, which occurs with probability $\frac{1}{2}$, the probability that a gold marble is chosen from Box 2 is $\frac{2}{4}$, or $\frac{1}{2}$. And the probability that a black marble is chosen from Box 2 is $\frac{2}{4}$ as well, which is $\frac{1}{2}$.

In the second case, which occurs with probability $\frac{1}{2}$, the probability that a gold marble is chosen from Box 2 is $\frac{1}{4}$, and the probability that a black marble is chosen from Box 2 is $\frac{3}{4}$.

Putting this altogether into a tree diagram, we get the following.

![](../../../assets/cemc/problem-solving/f0b1c6ac-problem133-4.svg)

The probability that a gold marble is chosen from Box 2 is

$$
\frac{1}{2}\cdot \frac{1}{2}+\frac{1}{2}\cdot \frac{1}{4} = \frac{3}{8}
$$

The probability that a black marble is chosen from Box 2 is

$$
\frac{1}{2}\cdot \frac{1}{2}+\frac{1}{2}\cdot \frac{3}{4} = \frac{5}{8}
$$

Thus, after this choice is made, there is a probability of $\frac{3}{8}$ that Box 3 contains $2$ gold marbles and $3$ black marbles, and a probability of $\frac{5}{8}$ that Box 3 contains $1$ gold marble and $4$ black marbles.

The probability that a gold marble is chosen from Box 3 equals the probability that Box 3 contains $2$ gold marbles and $3$ black marbles times the probability of choosing a gold marble in this situation (that is, $\frac{3}{8}\cdot\frac{2}{5}$) plus the probability that Box 3 contains $1$ gold marble and $4$ black marbles times the probability of choosing a gold marble in this situation. In other words, the probability that a gold marble is chosen from Box 3 is

$$
\frac{3}{8}\cdot \frac{2}{5} + \frac{5}{8}\cdot \frac{1}{5} = \frac{11}{40}\qquad \square
$$

Tree diagrams and this kind of systematic approach won't work or will be too cumbersome when the problem gets too involved. But this idea works well here.

!!! info ""

    **Problem 134**

    One bag contains $2$ red marbles and $2$ blue marbles. A second bag contains $2$ red marbles, $2$ blue marbles, and $g$ green marbles, with $g\gt 0$. For each bag, Maria calculates the probability of randomly drawing two marbles of the same colour in two draws from that bag, without replacement. (Drawing two marbles **without replacement** means drawing two marbles, one after the other, without putting the first marble back into the bag.) If these two probabilities are equal, what is the value of $g$?

## Thinking through the problem

My instinct when reading this problem is to treat it as a counting problem, using counting principles to determine numerators and denominators for both bags. When approaching this as a counting problem, we have two choices:

<!-- -->

-   imagine we are taking the marbles out one after another, or
-   imagine we are taking out two at the same time.

In the first case, the number of ways of drawing $2$ balls out of the first bag is $4 \times 3$.

In the second case, we would end up using combinatorial notation and get $\displaystyle \binom{4}{2}$. Notice that $4 \times 3$ and $\displaystyle \binom{4}{2}$ are different numbers, and so would propagate differently through the solution, hopefully giving us the same answer at the end.

The first method feels more natural for me here, and avoids the complications that the notation can bring sometimes.

## Narrated solution

First, we consider the first bag, which contains a total of $4$ marbles. There are $4$ possible marbles that can be drawn first, leaving $3$ possible marbles that can be drawn second. So there are $12$ ways of drawing $2$ marbles from the first bag.

For both marbles to be red, there are $2$ possible marbles, either red marble, that can be drawn first, and $1$ marble that must be drawn second, the remaining red marble. So there are $2$ ways of drawing $2$ red marbles. Similarly, there are $2$ ways of drawing $2$ blue marbles.

Therefore, the probability of drawing $2$ marbles of the same color from the first bag is the total number of ways of drawing $2$ marbles of the same color, $4$, divided by the total number of ways of drawing two marbles, $12$, or $\frac{4}{12}$, which equals $\frac{1}{3}$.

The second bag contains $g+4$ marbles. There are $g+4$ possible marbles that can be drawn first, leaving $g+3$ possible marbles that can be drawn second. This gives $(g+4)(g+3)$ of drawing $2$ marbles.

As with the first bag, there are $2$ ways of drawing $2$ red marbles and $2$ ways of drawing $2$ blue marbles. For both marbles to be green, however, there are $g$ possible marbles that can be drawn first and $g-1$ possible marbles that must be drawn second. So there are $g(g-1)$ ways of drawing $2$ green marbles.

Therefore, the probability of drawing $2$ marbles of the same color from the second bag is the total number of ways of drawing $2$ marbles of the same color divided by the total number of ways are drawing $2$ marbles. That is, $\dfrac{g^2 - g + 4}{(g+4)(g+3)}$.

This can be summarized in the following table:

| Bag | # of ways to draw two marbles | # of ways to draw two marbles of same colour | Probability |
| --- | --- | --- | --- |
| First | $4 \times 3 = 12$ | $2 \times 1 {+ 2 \times 1 = 4}$ | $\dfrac{4}{12}{=\dfrac{1}{3}}$ |
| Second | $(g+4)(g+3)$ | $2 \times 1 + 2 \times 1 {+ g(g-1)}$ | $\dfrac{g^2 - g + 4}{(g+4)(g+3)}$ |

Since the two probabilities that we have calculated are to be equal and $g \neq 0$, then

$$
\begin{align*} \dfrac{1}{3} & = \dfrac{g^2-g+4}{(g+4)(g+3)} \\ (g+4)(g+3) & = 3g^2 - 3g+12 \\ g^2 + 7g + 12 &= 3g^2 - 3g + 12 \\ 10g &= 2g^2 \\ g &= 5 & \text{(since }g \neq 0) \end{align*}
$$

Therefore, $g=5$. $\square$

Because we can, in problems like this, it's worth going back and checking to make sure that our answer makes sense.

If $g=5$, the second bag will contain $9$ marbles, which means that there are $(5+4)(5+3)=72$ ways of choosing $2$ marbles. Therefore, the number of ways of choosing $2$ marbles of the same color is $2 \times 1 + 2 \times 1 + 5(5-1) = 24$. And so the probability is, in fact, $\dfrac{24}{72}=\dfrac{1}{3}$, as required.

!!! info ""

    **Problem 135**

    Nylah has her living room lights on a timer. Each evening, the timer switches the lights on randomly at exactly 7:00 p.m., 7:30 p.m., 8:00 p.m., 8:30 p.m., or 9:00 p.m. Later in the evening, the timer switches the lights off at any random time between 11 p.m. and 1 a.m. For example, the lights could be switched on at exactly 7:30 p.m. and off at any one of the infinite number of possible times between 11 p.m. and 1 a.m. On a given night, Nylah's lights are on for $t$ hours. What is the probability that $4 \lt t \lt 5$?

The first thing that I get from this problem is that Nylah must be a statistician.

There's something unusual about the mathematics in this problem. Can you see what it is?

This problem mixes the discrete, the $5$ times at which Nylah's lights can come on, with the continuous, the infinite number of instances at which Nylah's lights can go off. The first is much more familiar to deal with.

Let's see what happens.

## Narrated solution

Nylah's lights come on randomly at one of the times 7:00 p.m., 7:30 p.m., 8:00 p.m., 8:30 p.m., or 9:00 p.m., each with probability $\frac{1}{5}$. What is the probability that the lights come on at 7:00 p.m. and are on for $t$ hours with $4 \lt t \lt 5$?

If the lights come **on at 7:00** and are on for between $4$ and $5$ hours, then they go **off between 11:00 p.m. and 12:00 a.m.**

Since the length of the interval is $1$ hour and the length of the total interval of time in which the lights randomly go off is $2$ hours (11:00 p.m. to 1:00 a.m.), then the probability that they go off between 11:00 p.m. and 12:00 a.m. is $\dfrac{1}{2}$. Important principle here is that the probability equals the length of the good interval divided by the total length of possible time. By doing this, we are not focusing on any specific instance of time, but instead on this interval of time. Does this make sense?

Therefore, the probability that the lights come on at 7:00 p.m. and are on for $t$ hours with $4\lt t\lt 5$ is $\dfrac{1}{5}\cdot\dfrac{1}{2}=\dfrac{1}{10}$.

What happens when the lights come **on at 7:30 p.m.**? Here, they must go off between **11:30 p.m. and 12:30 a.m.**

The probability of this combination of events is also $\dfrac{1}{5}\cdot\dfrac{1}{2}=\dfrac{1}{10}$.

If the lights come **on at 8:00 p.m.** and go **off between 12:00 a.m. and 1:00 a.m.**

Again, the probability of this combination is $\dfrac{1}{10}$.

If the lights come **on at 8:30 p.m.**, they must go **off between 12:30 a.m. and 1:00 a.m.** They can't stay on until 1:30 a.m.

The probability of this combination is $\dfrac{1}{5}\cdot\dfrac{1/2}{2}$ (the length of the good interval is half an hour and the length of the whole interval is $2$ hours). This probability is $\dfrac{1}{5}\cdot\dfrac{1}{4}=\dfrac{1}{20}$.

If the lights come **on at 9:00 p.m**., they cannot be on for more than $4$ hours, since the latest that they can go off is 1:00 a.m.

So, the probability is $0$.

Therefore, the probability that the lights are on for between $4$ and $5$ hours is $3\cdot \dfrac{1}{10}+\dfrac{1}{20}=\dfrac{7}{20}$. $\square$

We note that we can safely ignore the question of whether the lights coming on at 7:30 p.m. and going off at exactly 11:30 p.m., for example, affects the probability calculation, because 11:30 p.m. is a single point in an interval containing an infinite number of points, and so does not affect the probability.

## Written solution

See the side navigation for a formal written solution to Problem 135.

!!! info ""

    **Problem 136**

    A $75$-year-old person has a $50\%$ chance of living at least another $10$ years.

    A $75$-year-old person has a $20\%$ chance of living at least another $15$ years.

    An $80$-year-old person has a $25\%$ chance of living at least another $10$ years.

    What is the probability that an $80$-year-old person will live at least another $5$ years?

This problem is a favorite of mine and one that is somewhat unusual.

The solution can be gotten by assigning variables to unknown probabilities. For example, we could assign these in five-year intervals.

Suppose that the probability that a $75$-year-old person lives to $80$ is $p$, the probability that an $80$-year-old person lives to $85$ is $q$, and the probability that an $85$-year-old person lives to $90$ is $r$.

However, there is another much more concrete way of solving this problem by focusing on a specific population of people.

## Narrated solution

Consider a population of $100$ people, each of whom is $75$ years old and who behave according to the probabilities given in the question.

Each of the original $100$ people has a $50\%$ chance of living at least another $10$ years. So there will be $50\% \times 100 = 50$ of these people alive at age $85$.

Each of the original $100$ people has a $20\%$ chance of living at least another $15$ years. So there will be $20\% \times 100 = 20$ of these people alive at age $90$.

Since there is a $25\%$ (or $\frac{1}{4}$) chance that an $80$-year-old person will live to age $90$, then there should be $4$ times as many of these people alive at age $80$ than at age $90$.

Since there are $20$ people alive at age $90$, then there are $4 \times 20 = 80$ of the original $100$ people alive at age $80$.

In summary, of the initial $100$ people of age $75$, there are

<!-- -->

-   $80$ people alive at age $80$,
-   $50$ people alive at age $85$, and
-   $20$ people alive at age $90$.

Because $50$ of the $80$ people alive at age $80$ are still alive at age $85$, then the probability that an $80$-year-old person will live at least $5$ more years (that is, to age $85$) is $\dfrac{50}{80}=\dfrac{5}{8}$, or $62.5\%$. $\square$

This ends our lessons on counting.
