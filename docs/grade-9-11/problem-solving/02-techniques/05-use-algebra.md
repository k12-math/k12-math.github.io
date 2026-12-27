---
title: "Use algebra"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1036"
course: "Problem Solving and Mathematical Discovery"
---

# Use algebra

## Written solution — Problem 20

!!! info ""

    **Problem 20**

    In the table, the numbers in each row form an arithmetic sequence when read from left to right. Similarly, the numbers in each column form an arithmetic sequence when read from top to bottom. What is the value of $x$?

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    |   |   |   |   | $18$ |
    |   | $43$ |   |   |   |
    |   |   | $40$ |   |   |
    |   |   |   |   |   |
    | $x$ |   |   | $26$ |   |

??? success "Solution"

    We begin by adding variables to some of the blanks in the grid to make it easier to refer to specific entries:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    |   |   |   |   | $18$ |
    |   | $43$ | $f$ | $g$ | $h$ |
    |   |   | $40$ |   | $j$ |
    |   |   | $k$ |   | $m$ |
    | $x$ | $n$ | $p$ | $26$ | $q$ |

    Since the numbers in each row form an arithmetic sequence and the numbers in each column form an arithmetic sequence, we will refer in several sequences to the common difference.

    Let the common difference between adjacent numbers as we move down column $3$ be $d$.

    Therefore, $k = 40+d$ and $p = k + d = 40+2d$.

    Also, $40 = f + d$, or $f = 40-d$.

    Moving from left to right along row $2$, the common difference between adjacent numbers must be\
    $(40-d)-43 = -3-d$.

    Therefore,

    $$
    \begin{align*} g &= f + (-3-d)=(40-d)+(-3-d)=37-2d\\ h &= g+(-3-d) = (37-2d)+(-3-d)=34-3d \end{align*}
    $$

    This gives:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    |   |   |   |   | $18$ |
    |   | $43$ | $40-d$ | $37-2d$ | $34-3d$ |
    |   |   | $40$ |   | $j$ |
    |   |   | $40+d$ |   | $m$ |
    | $x$ | $n$ | $40+2d$ | $26$ | $q$ |

    Moving from the top to the bottom of column $5$, the common difference between adjacent numbers can be found by subtracting $18$ from $34-3d$.

    That is, the common difference between adjacent numbers in column $5$ is $(34-3d)-18=16-3d$.

    Moving down column $5$, we can see that

    $$
    \begin{align*} j &= (34-3d)+(16-3d)=50-6d\\ m &= (50-6d)+(16-3d)=66-9d\\ q &= (66-9d)+(16-3d)=82-12d \end{align*}
    $$

    In each case, we have added the common difference to the previous number to obtain the next number.

    This gives the following updated grid:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    |   |   |   |   | $18$ |
    |   | $43$ | $40-d$ | $37-2d$ | $34-3d$ |
    |   |   | $40$ |   | $50-6d$ |
    |   |   | $40+d$ |   | $66-9d$ |
    | $x$ | $n$ | $40+2d$ | $26$ | $82-12d$ |

    In row $5$, the difference between the fourth and third entries must equal the difference between the fifth and fourth entries.

    In other words,

    $$
    \begin{align*} 26-(40+2d) & = (82-12d) - 26 \\ -14 -2d & = 56 - 12d \\ 10d & = 70 \\ d & = 7 \end{align*}
    $$

    We can then substitute $d=7$ into our grid to obtain:

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    |   |   |   |   | $18$ |
    |   | $43$ | $33$ | $23$ | $13$ |
    |   |   | $40$ |   | $8$ |
    |   |   | $47$ |   | $3$ |
    | $x$ | $n$ | $54$ | $26$ | $-2$ |

    This allows us to determine the value of $x$ by moving along row $5$.

    We note that $26-54 = -28$ so the common difference in row $5$ is $-28$.

    Therefore, $n + (-28) = 54$ or $n = 54+28=82$.

    Similarly, $x + (-28) = n = 82$ and so $x = 82+28=110$. $\square$

Let's start this lesson with a problem. Take a moment to read problem 18.

!!! info ""

    **Problem 18**

    Jillian drives along a straight road that goes directly from her house ($J$) to her grandfather's house ($G$). Some of this road is on flat ground and some is downhill or uphill. Her car travels downhill at $99$ km/h, on flat ground at $77$ km/h, and uphill at $63$ km/h. It takes Jillian $3$ hours and $40$ minutes to drive from $J$ to $G$. It takes her $4$ hours and $20$ minutes to drive from $G$ to $J$. What is the distance between $J$ and $G$?

## Thinking about the problem

Let's take stock. We are given some information about speed and time and need to find distances. We already know how to relate speed, distance and time. That's a good sign.

It seems likely that some algebra might be involved here. There seem to be a lot of unknowns, though. Distances on flat ground, uphill, and downhill, in both directions. Is that six unknowns? And does the combination, the order in which uphills and downhills and flats appear in the two directions of driving, does that combination matter?

Let's try drawing a diagram of one possible configuration. We know that drawing a diagram is often a good idea in distance-time problems.

![J to G is uphill, flat, then downhill; back is uphill, flat, then downhill with corresponding speeds.](../../../assets/cemc/problem-solving/b12180a7-problem18b.svg)

How does Gillian's route from $J$ to $G$ relate to her route back? “Uphills there” correspond to “downhills back,” and vice-versa.

So in fact, we appear to have three unknowns: the distances downhill, uphill, and on flat ground from $J$ to $G$.

How many equations do we think that we'll get out of the given information? Well, likely only two, because we only have two times. So it appears as if we have three unknowns and two equations. That doesn't sound promising, but let's give it a try and see what happens.

## Narrated solution

As Jillian drives from $J$ to $G$, suppose that she drives:

<!-- -->

-   $x$ km uphill
-   $y$ km on flat ground
-   $z$ km downhill

It turns out that the order or combination of where these various distances occur doesn't actually matter.

When she drives from $G$ to $J$, she will drive:

<!-- -->

-   $z$ km uphill (That was the downhill distance on the way there.)
-   $y$ km on flat ground (Flat is the same in either direction.)
-   $x$ km downhill

Since time equals distance divided by speed, then on her trip from $J$ to $G$,

<!-- -->

-   her time driving uphill is $\dfrac{x}{63}$ hours (because her speed uphill is $63$ km/h),
-   her time driving on flat ground is $\dfrac{y}{77}$ hours (because her speed driving on flat ground is $77$ km/h), and
-   time driving downhill is $\dfrac{z}{99}$ hours (because her speed driving down hill is $99$ km/h).

Since it takes her $3$ hours and $40$ minutes (which is $3\dfrac{2}{3}$ hours or $\dfrac{11}{3}$ hours), then

$$
\dfrac{x}{63}+\dfrac{y}{77} + \dfrac{z}{99} = \dfrac{11}{3}
$$

A similar analysis of the return trip gives

$$
\dfrac{x}{99}+\dfrac{y}{77} + \dfrac{z}{63} = \dfrac{13}{3}
$$

We are asked for the total distance from $J$ to $G$, which equals $x+y+z$ km.

Therefore, we need to determine $x+y+z$.

How might we do this? See if you can think about this. Do we have enough information? Our instinct says to determine $x+y+z$. We probably need to determine each of $x$, $y$, and $z$. But with only two equations, this might not work.

We add the two equations and then do some algebra. We start by collecting like terms, simplifying the coefficients using common denominators along the way, and after some algebra, we obtain the following:

$$
\begin{align*} \dfrac{x}{63}+\dfrac{x}{99} + \dfrac{y}{77}+\dfrac{y}{77} + \dfrac{z}{99}+\dfrac{z}{63} &= \dfrac{24}{3} \\ x\left(\dfrac{1}{63}+\dfrac{1}{99}\right) + y\left(\dfrac{1}{77}+\dfrac{1}{77}\right) + z\left(\dfrac{1}{99}+\dfrac{1}{63}\right) &= 8 \\ x\left(\dfrac{1}{7 \cdot 9}+\dfrac{1}{9 \cdot 11}\right) + \dfrac{2}{77}y + z\left(\dfrac{1}{9\cdot 11}+\dfrac{1}{7 \cdot 9}\right) &= 8 \\ x\left(\dfrac{11}{7 \cdot 9 \cdot 11}+\dfrac{7}{7 \cdot 9 \cdot 11}\right) + \dfrac{2}{77}y + z\left(\dfrac{7}{7 \cdot 9 \cdot 11}+\dfrac{11}{7 \cdot 9 \cdot 11}\right) &= 8 \\ x\left(\dfrac{18}{7 \cdot 9 \cdot 11}\right) + \dfrac{2}{77}y + z\left(\dfrac{18}{7 \cdot 9 \cdot 11}\right) &= 8 \\ x\left(\dfrac{2}{7 \cdot 11}\right) + \dfrac{2}{77}y + z\left(\dfrac{2}{7 \cdot 11}\right) &= 8 \\ \dfrac{2}{77}(x+y+z) &= 8 \\ x+y+z &=\dfrac{77}{2}\cdot 8 \\ &= 77\cdot 4 \\ &= 308\\ \end{align*}
$$

Therefore, the distance from $J$ to $G$ is $308$ km. $\square$

Wow, that's pretty amazing. We were able to figure out $x+y+z$ by adding the two equations together. We can't actually figure out any of , $y$, or $z$, but we're able to get their sum.

Like in many problems, introducing algebra was the key. We'll come back to this later in this lesson. But why did this work? Would this work with any 3 speeds or was there something special about these three particular speeds?

Well, if you go back and look at the algebra, the fact that $\dfrac{1}{63}+\dfrac{1}{99} = \dfrac{2}{77}$ was really important. There was some kind of special connection in these numbers.

This brings us to our next technique—use algebra.

Some problems have explicit algebraic components.

Other problems do not, but are well-suited to introducing algebra.

How do we know when to use algebra? Well, there might be relationships between various quantities given or quantities that we want to find appear to be less directly related to the information given. Using algebra can be a good approach to consider if you are someone who defaults to using trial and error.

Of course, there are dangers to this technique. We can introduce too many variables and over complicate the problem along the way. And sometimes by introducing algebra, we might miss a non-algebraic solution. Algebra is not a fix-all approach.

Let's take a look at some problems where this approach might be useful or sometimes might not be that useful.

!!! info ""

    **Problem 19**

    Exactly $120$ tickets were sold for a concert. The tickets cost $\$12$ each for adults, $\$10$ each for seniors, and $\$6$ each for children. The number of adult tickets sold was equal to the number of child tickets sold. The total revenue from the ticket sales was $\$1100$. What was the number of senior tickets sold?

This problem seems very well suited for an algebraic approach. There appear to be three unknowns—the numbers of tickets sold for each of adults, seniors, and children. There also appear to be three relationships—the total number sold, the total revenue, and the relationship between the number of adult and child tickets. Three unknowns and three equations might make some of us think of systems of equations.

## Rough work

Let $a$ be the number of adult tickets, $s$ be the number of senior tickets, and $c$ be the number of child tickets sold.

Then $a+s+c=120$ (from the total number of tickets sold).

Also, $a=c$. (We were told the relationship between adult and child tickets.)

Finally, $12a+10s+6c=1100$. (This is from the total revenue and the cost per person in each category.)

These three equations give a system of equation

$$
\begin{align*} a + s + c & = 120 \\ a & = c \\ 12a + 10s + 6c & = 1100 \end{align*}
$$

and we could solve this in a number of ways.

Now there is, of course, nothing at all wrong with this approach. It will yield the correct answer. There are two problems though. It is more complicated than it needs to be and it's less accessible to younger students.

We can solve this with just one variable. It might require a bit of planning but it's worth trying.

## Narrated solution

Let the number of adult tickets sold be $a$.

Introducing this variable here seems a bit counter-intuitive since we are looking for the number of senior tickets. Can you see why this particular start is going to help?

Since the number of child tickets sold is equal to the number of adult tickets sold, than the number of child tickets sold is also $a$.

Since the total number of tickets sold is $120$, then the number of senior tickets sold is $120-2a$.

Using these two relationships we've actually eliminated two of the three variables in our rough work.

Since the prices for adult, senior, and child tickets are $\$12$, $\$10$, and $\$6$, respectively, and the total revenue was $\$1100$, then

$$
12a + 10(120-2a) + 6a = 1100
$$

Simplifying and doing some algebra yields

$$
\begin{align*} 12a+1200-20a+6a & =1100 \\ 100 &= 2a \\ a &= 50 \end{align*}
$$

Therefore, there were $50$ adult tickets and $50$ child tickets sold, and so $20$ senior tickets were sold. $\square$

Now when we finish a problem like this when there is an opportunity to actually check the answer, we should do so.

**Check:**

$50$ adult tickets at $\$12$ per ticket gives revenue of $50 \cdot \$12 = \$600$.

$50$ child tickets at $\$6$ per ticket gives revenue of $50 \cdot \$6 = \$300$.

$20$ senior tickets at $\$10$ per ticket gives revenue of $20 \cdot \$10 = \$200$.

The total revenue is $\$1100$, as required.

!!! info ""

    **Problem 20**

    In the table, the numbers in each row form an arithmetic sequence when read from left to right. Similarly, the numbers in each column form an arithmetic sequence when read from top to bottom. What is the value of $x$?

    |   |   |   |   |   |
    | --- | --- | --- | --- | --- |
    |   |   |   |   | $18$ |
    |   | $43$ |   |   |   |
    |   |   | $40$ |   |   |
    |   |   |   |   |   |
    | $x$ |   |   | $26$ |   |

## Arithmetic sequence

In our problem solving approach we know that one of the first important things to do is to make sure that we understand all of the words or terms in a problem. Here there is one term that might need refreshing or learning.

!!! info ""

    An arithmetic sequence is a sequence in which each term after the first is obtained from the previous term by adding a constant.

For example, $3,5,7,9$ are the first four terms of an arithmetic sequence.

!!! info ""

    The constant that we add to move from one term to the next is called the common difference.

In this problem, there are five rows and five columns, which means that there are 10 separate arithmetic sequences in play.

Should we introduce 10 variables, one for the common difference in each row and column? Somehow this doesn't seem like a good idea, though you're welcome to try if you like.

How many really essential unknowns are there actually? In other words, can we figure out the minimum number of extra entries that we can make to the table that would allow us to determine all of the numbers in the grid? The answer is one. Well actually, this is mostly true, but not completely true.

Suppose that we knew a second number in the second column, say the number above the $43$. This would give us a common difference in this column, $43$ minus this new number, and allow us to complete this column.

Knowing the number next to the $40$ (in the second column) gives us a common difference in the third row, and so we can complete this row.

This process can continue starting with only that one additional number to entirely complete the grid. This suggests that knowing one more entry would allow us to finish the grid, and so suggests that one variable might do the trick.

How would we actually find the value of this variable? Likely by coming up with two expressions for a single entry in a specific cell that would give us an equation involving this unknown variable.

Let's work through some of this without writing up a formal solution.

## Rough work

Let the common difference between adjacent numbers as we move down column 3 be $d$.

Why would we pick this column? Well, this will allow us to get two adjacent entries in each of Row 2 and Row 5 and make the algebra a little bit easier.

This means that the entries in column 3 from top to bottom are $40-2d$, $40-d$, $40$, $40+d$, and $40+2d$.

In Row 2, the common difference is now $(40-d)-43 = -3-d$.

This means that the next entries in Row 2 are $40-d$ plus that common difference of $-3-d$, which is $37-2d$, and adding the common difference again, $34-3d$.

In Column 5, the common difference must now be the difference between the first two entries, which is $(34-3d)-18 = 16-3d$.

Adding $16-3d$ down this column gives us the next entries $50-6d$, $66-9d$, and $82-12d$.

Summarizing this back into our table, we have the following:

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
|   |   | $40-2d$ |   | $18$ |
|   | $43$ | $40-d$ | $37-2d$ | $34-3d$ |
|   |   | $40$ |   | $50-6d$ |
|   |   | $40+d$ |   | $66-9d$ |
| $x$ |   | $40+2d$ | $26$ | $82-12d$ |

Do we now have an equation?

Well, we do. Let's look at that bottom row. We have three consecutive entries, and the common difference between each pair must be the same. So $82-12d-26$ must equal $26 - (40+2d)$. Doing the algebra we ge

$$
\begin{align*} (82-12d)-26 &= 26-(40+2d) \\ 70 &= 10d \\ d &= 7 \end{align*}
$$

Using $d=7$, we can now calculate all of the values of each expression that we've written down so far.

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
|   |   | $26$ |   | $18$ |
|   | $43$ | $33$ | $23$ | $13$ |
|   |   | $40$ |   | $8$ |
|   |   | $47$ |   | $3$ |
| $x$ |   | $54$ | $26$ | $-2$ |

Because we have three entries in the bottom row, we can use these to calculate $x$ by moving to the left in Row 5, and we eventually obtain $x=110$.

Notice that the common difference in Row 5 is $-28$. So to get $110$, we actually have to add $28$ to $54$ twice.

## Written solution

See the side navigation for a formal written solution to Problem 20.

!!! info ""

    **Problem 21**

    Three distinct integers $a$, $b$, and $c$ satisfy the following three conditions:

    <!-- -->

    -   $abc=17\,955$;
    -   $a$, $b$, and $c$ form an arithmetic sequence in that order; and
    -   $(3a+b)$, $(3b+c)$, and $(3c+a)$ form a geometric sequence in that order.

    What is the value of $a+b+c$?

## Geometric sequence

Again, there is some terminology.

!!! info ""

    A geometric sequence is a sequence in which each term after the first is obtained from the previous term by multiplying it by a constant, called the common ratio.

For example, $3, 6, 12$ is a geometric sequence with three terms and common ratio $2$.

## Rough work

Let's do some rough work. With the information in Problem 21 presented it in this order, and knowing that $a$, $b$, and $c$ are integers, it is really tempting to find the prime factorization of $17\,955$.

We can first remove a factor of $5$, giving $5 \cdot 3591$. Then we can remove a factor of $9$ because the sum of the digits of the quotient ($3591$) is a multiple of $9$, giving $5 \cdot 9 \cdot 399$. We have another factor of 3 that we can remove, leaving us with a quotient of $133$. Which after banging our head against the wall we'll figure out is seven times $19$. (It's not actually prime.) So, in the end, we have $17\,955 = 5 \cdot 3^3 \cdot 7 \cdot 19$

Can you put these factors together into three integers that form an arithmetic sequence?

We see that $17\,955 = 19 \cdot 27 \cdot 35$ and $19,27,35$ is an arithmetic sequence with common difference $8$ (or $-8$ if we did the terms in the other order: $35,27,19$).

That's fabulous. No extra work required. Let's check the third condition just to be safe.

If $a=19$, $b=27$, and $c=35$,\
then $3a+b=84$, $3b+c=116$, and $3c+a=124$, which do not form a geometric sequence. So it must be the numbers in the other order.

If $a=35$, $b=27$, and $c=19$,\
then $3a+b=132$, $3b+c=100$, and $3c+a=92$, which do not form a geometric sequence either.

What went wrong?

Well, this trial and error solution doesn't work.

Can you find another combination of factors? None actually appears easily.

So it actually makes sense at this point to introduce another variable. By doing so, we'll actually eliminate two of the original variables.

What we'll do is we'll introduce a common difference between $a$, $b$, and $c$, in that arithmetic sequence because this allows us to easily express two of these in terms of a third and the common difference. We're going to reduce from three variables to two. In doing this we will write $a$ and $c$ in terms of $b$. This is often really helpful when we have an odd number of terms in an arithmetic sequence, and we'll undoubtedly see this later in this course.

## Narrated solution

Since $a$, $b$, and $c$ form an arithmetic sequence in that order, then $a=b-d$ and $c=b+d$ for some real number $d$.

We note that $d \neq 0$, since otherwise we would have $a=b=c$(which we can't have). To make matters worse, if $a=b=c$(which they're not allowed to be), we'd also get $b^3 = 17\,955$ and so $b = \sqrt[3]{17\,955}$, which is not an integer.

Writing the terms of the geometric sequence in terms of $b$ and $d$ only, we have

$$
\begin{align*} 3a+b & = & 3(b-d)+b & = & 4b-3d \\ 3b+c & = & 3b+(b+d) & = & 4b+d \\ 3c+a & = & 3(b+d)+(b-d) & = & 4b+2d \end{align*}
$$

Since $3a+b$, $3b+c$, and $3c+a$ must form a geometric sequence in that order, then

$$
\begin{align*} \dfrac{3b+c}{3a+b} &= \dfrac{3c+a}{3b+c} \\ \dfrac{4b+d}{4b-3d} &= \dfrac{4b+2d}{4b+d} & \text{substituting in terms of } b \text{ and } d \\ (4b+d)^2 &= (4b-3d)(4b+2d) & \text{cross multiplying} \\ 16b^2 + 8bd+d^2 &= 16b^2 - 4bd - 6d^2 & \text{expanding the factors}\\ 12bd &= -7d^2 & \text{rearranging} \\ 12b &= -7d & (\text{since }d \neq 0) \\ d &= -\frac{12}{7}b \end{align*}
$$

Therefore, $a=b-d = b - (-\dfrac{12}{7}b) = \dfrac{19}{7}b$ and $c = b+d = b+(-\dfrac{12}{7}b) = -\dfrac{5}{7}b$. So we're now, actually, down to one variable only.

Since $abc=17\,955$, substituting gives

$$
\begin{align*} \left(\frac{19}{7}b\right)(b)\left(-\frac{5}{7}b\right) &= 17\,955 \\ -\frac{95}{49}b^3 & = 17\,955\\ b^3 & = -9261\\ b & =-21 \end{align*}
$$

Thus, $a = \dfrac{19}{7}b = \dfrac{19}{7}(-21)=-57$ and $c = -\dfrac{5}{7}b=-\dfrac{5}{7}(-21)=15$.

**We can check that**

<!-- -->

-   $a=-57$, $b=-21$, and $c=15$ have a product of $17\,955$;
-   $-57,-21,15$ is indeed an arithmetic sequence (with common difference $36$); and
-   $3a+b=-192$, $3b+c=-48$, and $3c+a=-12$ form a geometric sequence (with common ratio $\tfrac{1}{4}$).

Therefore, $a+b+c=(-57)+(-21)+15=-63$. $\square$

So negatives were involved. Which is why we couldn't easily come up with $a$, $b$, and $c$ by trial and error.

We can note as well that since $a+b+c$ is actually equal to $3b$, then we didn’t need to calculate $a$ and $c$ to answer the question.

I really like this problem, because trial and error appears to work, and then fails pretty cataclysmically, and the answer is not easy to find without doing some algebra.

!!! info ""

    **Problem 22**

    A farmer has a rectangular field with width $45$ m. He divides the field into smaller rectangular animal enclosures in three different sizes, as shown.

    ![There are 6 A1 enclosures, 1 A2, and 1 A3. The total width is 3 A1 widths plus the width of A3, or the width of A2 plus A3. The total height is two A1 heights plus the height of A2, or the height of A3.](../../../assets/cemc/problem-solving/731ecdf8-problem22.svg)

    **Image Description:** There is a fence around the entire field and a fence between each enclosure. The rectangular field is divided into six enclosures labelled $A_1$, one labelled $A_2$, and one labelled $A_3$.The field width is divided into three widths of $A_1$ plus one the width of $A_3$ at the top. The field width is divided into one width of $A_2$ plus the width of $A_3$ at the bottom. The field length is divided into two lengths of $A_1$ plus the length of $A_2$ on the left. The field length is the length of $A_3$ on the right.

    Each enclosure labelled $A_1$ has the same dimensions. Also, the area of the enclosure labelled $A_2$ is $4$ times the area of $A_1$, and the area of the enclosure labelled $A_3$ is $5$ times the area of $A_1$. The lines in the diagram represent fences. The total length of all the fences is $360$ m. What is the area of $A_1$, in m<sup>2</sup>?

## Thinking through the problem

At first glance, there appear to be six unknowns here: the length and width of each of the three sizes of enclosure. How many relationships are given?

<!-- -->

-   The width is $45$ m,
-   the total length of the fences is $360$ m, and
-   $2$ ratios of areas.

This is four relationships. It feels like we should need six. Can you find two more relationships?

Well, how many variables would you introduce? We'll start by introducing two variables.

## Narrated solution

We'll refer to distances in the horizontal direction as widths and distances in the vertical direction as lengths.

Suppose that each of the six enclosures labelled $A_1$ has width $x$ m and length $y$ m. Then each of these has area $xy$ m<sup>2</sup>.

We'll start by determining the dimensions of the remaining enclosures in terms of these two variables.

Enclosure $A_2$ has width $x+x+x=3x$ m. That's one extra relationship above what we came up with initially.

Since the area of enclosure $A_2$ is $4$ times that of $A_1$, then its area is $4xy$ m<sup>2</sup>. Therefore, the length of the enclosure $A_2$ is its area divided by its width, which is $\dfrac{4xy}{3x}=\dfrac{4}{3}y$ metres.

We can add all of this information to our the diagram.

![](../../../assets/cemc/problem-solving/14797400-problem22-3.svg)

Thus, the length of enclosure $A_3$, the biggest enclosure, is $y+y+\frac{4}{3}y=\frac{10}{3}y$ metres. That's the second extra relationship that we needed.

We should now be pretty confident that we can actually solve this problem. Since the area of enclosure $A_3$ is $5xy$ m<sup>2</sup>, then its width is $\dfrac{5xy}{\frac{10}{3}y} = \dfrac{3}{2}x$ metres. (A little bit of tricky division to do there with fractions.)

Again, we add this to our diagram.

![](../../../assets/cemc/problem-solving/0b965f96-problem22-5.svg)

The total width of the field is $45$ m. This can also be expressed using the top fence as $x+x+x+\dfrac{3}{2}x=\dfrac{9}{2}x$.

Since we know the total width is $45$ metres,

$$
\begin{align*} \frac{9}{2}x & = 45 \\ x & = \frac{2}{9}(45) \\ x & = 10 \end{align*}
$$

Now we haven't yet actually used the total length of fence. Every other piece of information has been used so let's try to use this total length somehow.

In terms of $x$, the total length, in metres, of “horizontal” fencing is

$$
(x+x+x+\tfrac{3}{2}x)+3x+3x+(3x+\tfrac{3}{2}x)=15x
$$

which we calculate by going from left to right along each row from top to bottom. Doing this systematically and carefully is very important.

In terms of $y$, the total length, in metres, of “vertical” fencing is

$$
(y+y+\tfrac{4}{3}y)+(y+y)+(y+y)+\tfrac{10}{3}y+\tfrac{10}{3}y = 14y
$$

which we calculate by going from top to bottom along each column from left to right.

Since the total length of fencing is $360$ m, then $15x+14y=360$.

Since $x=10$, then $150+14y=360$ or $14y=210$ and so $y=15$.

Therefore, the area of enclosure $A_1$ is $xy = (10)(15)=150$ m<sup>2</sup>. $\square$

So we've seen here that introducing some algebra can be useful in this geometric context.

!!! info ""

    **Problem 23**

    On Saturday, Jimmy started his math homework between 9:00 AM and 10:00 AM. When he finished between 10:00 AM and 11:00 AM on the same morning, the hour hand was exactly where the minute hand had been when he started, and the minute hand was exactly where the hour hand had been when he started. Jimmy spent $t$ hours on his homework. Determine the value of $t$.

    ![](../../../assets/cemc/problem-solving/226673da-problem-time.png)

## Thinking about the problem

Ah, the lost art of reading an analog clock. In problems involving clocks we often need to know the rate at which the hands turn. Here's some questions.

**Question:** Through how many degrees does the minute hand on a clock turn in one hour?

**Answer:** 360 degrees

**Question:** Through how many degrees does the minute hand on a clock turn in one minute?

**Answer:** 6 degrees

**Question:** Through how many degrees does the hour hand on a clock turn in one hour?

**Answer:** 30 degrees

**Question:** Through how many degrees does the hour hand on a clock turn in one minute?

**Answer:** 1/2 degree

With this information under our belt we can proceed. This problem seems to involve some relationships but there doesn't appear to be a good direct way to get them. So introducing some algebra seems natural. There are a couple of different ways of doing this.

## Narrated solution 1

In the first solution, we'll introduce two variables for the unknown times in both cases and use these to determine where the hands are on each clock. Then set up two equations.

Suppose Jimmy starts $x$ hours after 9:00 AM and finishes $y$ hours after 10:00 AM, where $0 \lt x \lt 1$ and $0 \lt y \lt 1$.

Since $t$ is the amount of time in hours that he spends, then $t = (1-x)+y$ because he works for $1-x$ hours until 10:00 AM and then for $y$ hours until finishing.

The hour hand and minute hand both turn at constant rates. The minute hand turns $(360)^\circ$ in one hour and the hour hand turns $(30)^\circ$ degrees in one hour.

So, in $x$ hours, where $0 \lt x \lt 1$, the minute hand turns $(360x)^\circ$ and the hour hand turns $(30x)^\circ$.

In the before picture, the minute hand is $(360x)^\circ$ clockwise from the 12:00 position.

![](../../../assets/cemc/problem-solving/f6aaf575-problem23before-1.svg)

In the after picture, the minute hand is $(360y)^\circ$ clockwise from the 12:00 position.

![](../../../assets/cemc/problem-solving/301053e4-problem23after-1.svg)

Now on a clock, the 9 is $9 \times 30^\circ$, which is $270^\circ$, clockwise from the 12:00 position and the 10 is $300^\circ$ clockwise from the 12:00 position.

Therefore, in the before picture the hour hand is $270^\circ+30x^\circ$ clockwise from the 12:00 position.

![](../../../assets/cemc/problem-solving/c302355e-problem23before-3.svg)

And in the after picture, the hour hand is $300^\circ+30y^\circ$ clockwise from the 12:00 position.

![](../../../assets/cemc/problem-solving/7cfa29fb-problem23after-3.svg)

In each of these cases we're looking at the starting position at the beginning of the hour and then adding the angle through which the hand moves in the $x$ or $y$ portion of the hour. Because the hour and minute hands have switched places from the before to the after position, we can create two equations.

$$
\begin{align*} (360x)^\circ &=300^\circ + (30y)^\circ \\ 360x &=300+30y \end{align*}
$$

and

$$
\begin{align*} (360y)^\circ &=270^\circ + (30x)^\circ \\ 360y &=270+30x \end{align*}
$$

We have two equations and two unknowns. We divide both equations by $30$ giving $12x=10+y$ and $12y=9+x$. We then subtract the resulting second equation from the first and obtain

$$
\begin{align*} 12x-12y &= 10+y-9-x \\ -1 &= 13y-13x \\ y - x &=-\dfrac{1}{13}\end{align*}
$$

which is more or less what we wanted at the beginning.

Thus,

$$
\begin{align*}t &= (1-x)+y\\&= 1+y-x \\&= 1-\frac{1}{13}\\&=\frac{12}{13}\qquad\square\end{align*}
$$

Again, we didn't have to figure out $x$ and $y$, because we wanted $y-x$.

## Narrated solution 2

Here is a second solution. The second solution is easier. There's less to do. But it's harder to find, and in fact, just uses the ratio of the speeds of the two hands.

The variable will be the angle between the two hands. Introducing one variable here is actually okay, because of the predetermined relationship between the motion of the two hands.

The hour hand and minute hand both turn at constant rates.

Since the hour hand moves $\frac{1}{12}$ of the way around the clock in one hour,\
and the minute hand moves all of the way around the clock in one hour,\
then the minute hand turns $12$ times as quickly as the hour hand.

Suppose that the hour hand moves through an angle of $x^\circ$ between Before and After.

Therefore, the minute hand moves through an angle of $(360^\circ - x^\circ)$ between Before and After, since these two angles cover the complete circle of the clock.

Since the minute hand moves $12$ times as quickly as the hour hand,

$$
\begin{align*}\dfrac{360^\circ - x^\circ}{x^\circ}& = 12 \\[1mm] 360 - x &= 12x \\[1mm] 13x &= 360 \\[1mm] x &= \frac{360}{13}\end{align*}
$$

In one hour, the hour hand moves through $30^\circ$. Since the hour hand is moving for $t$ hours,

$$
\begin{align*} 30^\circ t &= \left(\frac{360}{13}\right)^\circ\\ t &= \frac{360}{30(13)}=\frac{12}{13}\quad\square \end{align*}
$$

This, thankfully, matches the answer from Solution 1.

!!! info ""

    **Problem 6**

    Connie has a number of gold bars, all of different masses. She gives the $24$ lightest bars, which represent $45\%$ of the total mass, to Brennan. She gives the $13$ heaviest bars, which represent $26\%$ of the total mass, to Maya. She gives the rest of the bars to Blair. How many bars did Blair receive?

I would like to return for a minute to Problem 6 that we discussed earlier in the course. When we saw Problem 6 the first time, we had a neat solution that involved average mass of the various kinds of bars. Here's a solution that shows what could happen if we introduced a bunch of algebra. Don't worry, there are only about 1,001 variables introduced in this solution. Have a read through this solution to see what you think.

??? success "Solution"

    Suppose that the total mass of all of the bars is $100a$ for some $a \gt 0$.

    Therefore, the bars given to Brennan have total mass $45a$ and the bars given to Maya have total mass $26a$.

    Suppose that Connie gives $n$ bars to Blair.

    These bars weigh $100a - 45a - 26a = 29a$.

    Let $b_1, b_2, \ldots, b_{24}$ be the weights of the $24$ bars given to Brennan.

    We may assume that $b_1 \lt b_2 \lt \cdots \lt b_{23} \lt b_{24}$, since the weights are all different.

    Let $m_1, m_2, \ldots, m_{13}$ be the weights of the $13$ bars given to Maya.

    We may assume that $m_1 \lt m_2 \lt \cdots \lt m_{12} \lt m_{13}$, since the weights are all different.

    Let $x_1, x_2, \ldots, x_n$ be the weights of the $n$ bars given to Blair.

    We may assume that $x_1 \lt x_2 \lt \cdots \lt x_{n-1} \lt x_{n}$, since the weights are all different.

    Note that

    $$
    b_1 \lt b_2 \lt \cdots \lt b_{23} \lt b_{24} \lt x_1 \lt x_2 \lt \cdots \lt x_{n-1} \lt x_{n} \lt m_1 \lt m_2 \lt \cdots \lt m_{12} \lt m_{13}
    $$

    since the lightest bars are given to Brennan and the heaviest to Maya.

    Also,

    $$
    \begin{align*} b_1 + b_2 + \cdots + b_{23} + b_{24} &= 45a \\ x_1 + x_2 + \cdots + x_{n-1}+ x_n & = 29a \\ m_1 + m_2 + \cdots + m_{12} + m_{13} &= 26a \end{align*}
    $$

    Now $b_{24}$ is the heaviest of the bars given to Brennan, so

    $$
    45a = b_1 + b_2 + \cdots + b_{23} + b_{24} \lt b_{24} + b_{24} + \cdots + b_{24} + b_{24} = 24b_{24}
    $$

    and so $b_{24} \gt \frac{45}{24}a = \frac{15}{8}a$.

    Also, $m_{1}$ is the lightest of the bars given to Maya, so

    $$
    26a = m_1 + m_2 + \cdots + m_{12} + m_{13} \gt m_1 + m_1 + \cdots + m_1 + m_1 = 13m_1
    $$

    and so $m_{1} \lt \frac{26}{13}a = 2a$.

    But each of the $n$ bars given to Blair is heavier than $b_{24}$ and each is lighter than $m_1$.

    Thus, $nb_{24} \lt x_1 + x_2 + \cdots + x_{n-1}+x_n \lt nm_1$ or $nb_{24} \lt 29a \lt nm_1$.

    Thus, $\frac{15}{8}an \lt nb_{24} \lt 29a \lt nm_1 \lt 2an$ and so $n \lt 29\left(\frac{8}{15}\right) = \frac{232}{15}=15\frac{7}{15}$ and $n \gt \frac{29}{2}=14\frac{1}{2}$.

    Since $n$ is an integer, then $n=15$, so Blair receives $15$ bars. $\square$

    Now there's absolutely nothing wrong with the solution, at least mathematically. However, it really overcomplicates things.

    My philosophy: other than in rare cases, correct mathematics is correct mathematics and should be marked as correct. However, it is always good to try to find less complicated ways of doing things.

    !!! info ""

        **Problem 24**

        ![Two right-angled triangles, CAB and MXB, are drawn with shared edge BMC and triangle MXB lying outside triangle CAB.](../../../assets/cemc/problem-solving/ebc003dc-problem24-1.svg)

        In the diagram, $AC$ has length $30$, $M$ is the midpoint of $BC$, $MX$ has length $7$, and $MC$ has length $25$. $\angle CAB$ and $\angle MXB$ are right angles. Determine the distance from $A$ to $X$

    Here's a problem with no algebra in it initially. But where algebra helped us to fix the problem as we were creating it. This problem was proposed for a full solution contest.

## Rough work

Let's see what we can do. First, let's mark the given information, the lengths and right angles in the diagram.

Since $M$ is the midpoint of $BC$, then $BM=MC=25$.

By the Pythagorean Theorem,

$AB = \sqrt{{BC}^2 - {AC}^2} = \sqrt{{50}^2 - {30}^2} = 40$ and

$BX = \sqrt{{BM}^2 - {XM}^2} = \sqrt{{25}^2 - {7}^2} = 24$.

We can find $AX$ by using the cosine law, if we know $BX$ ($24$), $BA$($40$), and the cosine of $\angle XBA$ (we created a phantom triangle here).

![Triangle ABX has phantom side AZ and angle XBA composed of XBM (alpha) and angle MBA (beta).](../../../assets/cemc/problem-solving/9fbf263e-problem24-3-1-3-alt.svg)

Now in fact, we know enough information about the pieces of angle $XBA$ to be able to figure out this cosine.

$$
\begin{align*} \cos(\angle XBA)&= \cos (\alpha + \beta)\\ &= \cos\alpha \cos\beta - \sin\alpha \sin\beta \\ &= \dfrac{BX}{BM} \cdot \dfrac{BA}{BC} - \dfrac{XM}{BM} \cdot \dfrac{AC}{BC} & \text{using the ratio of side lengths}\\ &= \dfrac{24}{25} \cdot \dfrac{40}{50} - \dfrac{7}{25} \cdot \dfrac{30}{50}\\ &= \dfrac{3}{5} \end{align*}
$$

Now we can use the Cosine Law.

$$
\begin{align*} AX^2 &= BX^2 +BA^2 - 2(BX)(BA)\cos(\angle XBA)\\ &= 24^2 + 40^2 - 2(24)(40)(\tfrac{3}{5}) \\ &= 1024\\ AX&=32 \end{align*}
$$

Well that seems all good. There was no real algebra that we did. And with a bit of thought, this problem fits into the just do it category. Well, maybe a little bit more than a little bit of thought to start the problem.

**Note:**

It turns out that if you look at the diagram, $MA = 25$. This is because triangle $ABC$ is right-angled and $M$ is the midpoint of its hypotenuse. This means that $BC$ is the diameter and $M$ is the centre of the circle that can be circumscribed around triangle $ABC$. This makes $MA$, $MB$, $MC$, all radii of the circle. And so $MA=MB=MC=25$.

Since $MA = 25$, then $XA = XM + MA=7+25=32$. And so $XMA$ is a straight line. Well, that's kind of neat. And I suppose it's either a bug or a feature. We decided at the time that this issue was a bug, as some students who tried the problem might guess or get $32$ without entirely understanding why and this might make life really hard for markers on a full solution contest. So we set about trying to change the problem. This is where the algebra came in.

## Modifying the problem

Let's remove the initial determination of side lengths for a moment, assuming that we can reconstruct this, backwards, later on. We'll remove the restriction that $M$ is the midpoint of $AC$ and keep the “shape” of each triangle, but make the two triangles variable in size. This gives a configuration, as you can see.

![](../../../assets/cemc/problem-solving/302df60b-problem24-4.svg)

**Image Description:** We have kept $\angle XBM = \alpha$ and $\angle MBA = \beta$. We also have the following side lengths: $AB=4n$, $AC = 3n$, $BC=5n$, $BM = 25m$, $BX = 24m$, and $MX = 7m$.

Because the angles haven't changed, the cosine law still works. And so after some substitution and simplification,

$$
\begin{align*} AX^2 &= (24m)^2 + (4n)^2 - 2(24m)(4n)\left(\frac{3}{5}\right) \\ &= 576m^2 - \frac{576}{5}mn + 16n^2 \end{align*}
$$

Now, we might want this result to be an integer and for $AX$ to not pass through $M$.

Making this an integer looks like it could be annoying, particularly with that fraction, $\frac{576}{5}$.

However, try flipping the left-hand triangle.

![M and X have switched spots, so X now sits on BC.](../../../assets/cemc/problem-solving/fe6853b7-problem24-5.svg)

When we do this, the angle at $B$ is preserved, and we now have a multiple of $5$, at least in the coefficient, for one of the sides of the triangle.

So now, using the cosine law, after substitution and simplification,

$$
\begin{align*} AM^2 &= (25m)^2 + (4n)^2 - 2(25m)(4n)\left(\frac{3}{5}\right) \\ &= 625m^2 - 120mn + 16n^2 \end{align*}
$$

Use Maple or Excel or another software package to determine the number of pairs of integers $(m,n)$ with $1 \leq m \leq 20$ and $1 \leq n \leq 20$ for which $AM$ is an integer.

What answer do you get?

Picking $m=3$ and $n=5$ and adding back in some of the initial work to find side lengths gives the following final version of this problem that, eventually, appeared on a contest.

!!! info ""

    **Problem 25**

    ![Two right-angled triangles, ACB and ADE, are drawn with shared edge AEC and triangle ADE lying outside triangle ACB.](../../../assets/cemc/problem-solving/9bba2c00-problem25.svg)

    In the diagram, $\angle ACB = \angle ADE = 90^\circ$. If $AB=75$, $BC=21$, $AD=20$, and $CE=47$, determine the exact length of $BD$.

Here, using algebra didn't really help us solve the problem but actually helped us to create the problem.
