---
title: "Diophantine equations"
source: "https://courseware.cemc.uwaterloo.ca/40/125/assignments/1059"
course: "Problem Solving and Mathematical Discovery"
---

# Diophantine equations

## Written solution — Problem 116

!!! info ""

    **Problem 116**

    Positive integers $a$, $b$, and $c$ satisfy the equation $\dfrac{31}{72} = \dfrac{a}{8} + \dfrac{b}{9} - c$. What is the smallest possible value of $b$?

??? success "Solution"

    Since $\dfrac{31}{72} = \dfrac{a}{8} + \dfrac{b}{9} - c$, then multiplying both sides by $72$ gives $31 = 9a + 8b - 72c$.

    Rearranging, we obtain $72c - 9a = 8b - 31$.

    Since $a$ and $c$ are positive integers, then $72c - 9a$ is an integer.

    Since $72c - 9a = 9(8c-a)$, then $72c-9a$ must be a multiple of $9$.

    Since $72c-9a$ is a multiple of $9$, then $8b - 31 = 72c-9a$ must also be a multiple of $9$.

    When $b=1,2,3,4$, we obtain $8b-31 = -23,-15,-7,1$, none of which is a multiple of $9$.

    When $b=5$, we obtain $8b - 31 = 9$, which is a multiple of $9$.

    Note further that if $b = 5$, then the positive integers $c = 1$ and $a = 7$ gives $72c - 9a = 9 = 8b - 31$.

    (There are other values of $c$ and $a$ that will give $72c-9a=9$, including $c=2$ and $a=15$.)

    Thus, when $b=1,2,3,4$, there are no solutions, and when $b=5$, there is at least one solution.

    Therefore, the smallest possible value of $b$ is $5$. $\square$

There are many times in mathematics when we need to find solutions to a given equation. Sometimes these are for artificial reasons. But often these are for very natural reasons: for example, counting discrete things in an application.

Equations for which integer solutions are required are called Diophantine equations, named after the Alexandrian Hellenistic mathematician Diophantus.

There is no one method that will work for all Diophantine equations. So, we'll look at a handful of different equations and try to solve them.

Some of you may have studied in the past or may study in the future a type of equation called a type of equation called a linear Diophantine equation which has a well-known and well-defined method of solution. We will discuss this briefly along the way.

!!! info ""

    **Problem 115**

    Determine all pairs $(a,b)$ of positive integers for which $a^3+2ab=2013$.

## Thinking through the problem

When working with integers, it is easier to “reverse-engineer” products than sums.

What do I mean by this? Given a product, it is easier to determine a reasonable set of possibilities than with a sum.

But there isn't a product here; it's a sum.

Can you factor? Factoring is the key to turning a sum into a product.

## Narrated solution

First, we factor the left side of the given equation to obtain

$$
a(a^2+2b) = 2013
$$

Next, we factor the integer $2013$.

$$
\begin{align*}2013 & = 3\times 671\\ & = 3 \times 11 \times 61\end{align*}
$$

This is a prime factorization since each of $3$, $11$, and $61$ is prime.

We can find the factors of $3$ and $11$ using tests for divisibility by $3$ and $11$ or by systematic trial and error. For example, the sum of the digits of the original integer is $6$, which is divisible by $3$. Then the alternating sum of the digits of $671$ is $0$, so $11$ must be a factor.

Now $a(a^2+2b)$ is $2013$. So $a$ and $a^2+2b$ must be divisors of $2013$. Let's list out these divisors.

Since $2013 = 3\times 11 \times 61$, then the positive divisors of $2013$ are

$$
1, 3, 11, 33, 61, 183, 671, 2013
$$

These divisors are combinations of $0$, $1$, $2$, or all $3$ of the prime divisors of $2013$. When you're combining the prime factors, you might not get the right ordering from smallest to largest of the divisors. But at least list out the divisors and then order them.

Since $a$ and $b$ are positive integers, then $a$ and $a^2+2b$ are both positive integers.

We could look at all eight possibilities for $a$ and the corresponding values of $a^2+2b$ to solve for $b$ which must be positive. It turns out though that we can reduce the checking by using some inequalities first.

Since $a$ and $b$ are positive integers, then $a^2 \geq a$ and $2b\gt 0$, so $a^2+2b\gt a$.

Since $a(a^2+2b) = 2013$, then $a$ and $a^2+2b$ must be a divisor pair of $2013$ (that is, a pair of positive integers whose product is $2013$) with $a \lt a^2+2b$.

This means that there are fewer possibilities that we list in the table below.

| $a$ | $a^2+2b$ | $2b$ | $b$ |
| --- | --- | --- | --- |
| $1$ | $2013$ | $2012$ | $1006$ |
| $3$ | $671$ | $662$ | $331$ |
| $11$ | $183$ | $62$ | $31$ |
| $33$ | $61$ | $-1028$ | N/A |

Note that the last case is not possible, since $b$ must be positive.

The work that we did above with inequalities to reduce the number of cases did not guarantee that all of the remaining cases would work, but tells us that none of the others would work: eliminating possibilities rather than guaranteeing possibilities.

Therefore, the three pairs of positive integers that satisfy the equation are $(1,1006)$, $(3,331)$, $(11,31)$. We can verify by substitution that each is a solution of the original equation. $\square$

!!! info ""

    **Problem 116**

    Positive integers $a$, $b$, and $c$ satisfy the equation $\dfrac{31}{72} = \dfrac{a}{8} + \dfrac{b}{9} - c$. What is the smallest possible value of $b$?

There's no obvious product here, and there are fractions. First step: clear the fractions and then take stock.

## Narrated solution

Since $\dfrac{31}{72} = \dfrac{a}{8} + \dfrac{b}{9} - c$, multiplying both sides by $72$ gives $31 = 9a + 8b - 72c$.

Let's evaluate before proceeding. We want the smallest possible value of $b$ which is a positive integer. One option would be to try $b=1$ and try to see if there is a solution. If there is, great. If not, move on to $b=2$ and try again.

Pro: this is a bit simpler. Con: it might take a long time to get to the answer, depending on what it is.

Can you see a shortcut? Take a minute and try.

Let's try rearranging in a way that will allow us to do some factoring.

Rearranging, we obtain $72c - 9a = 8b - 31$.

Since $a$ and $c$ are positive integers, then $72c - 9a$ is an integer.

Since $72c - 9a = 9(8c-a)$, then $72c-9a$ must be a multiple of $9$.

Since $72c-9a$ is a multiple of $9$, then $8b - 31 = 72c-9a$ must also be a multiple of $9$.

Now we can try small values of $b$ with a clearer and less complicated goal in mind.

When $b=1,2,3,4$, we obtain $8b-31 = -23,-15,-7,1$, none of which is a multiple of $9$. (We're eliminating possibilities. To find a minimum, remember, we have to show, somehow, that some values don't work and the next one does.)

When $b=5$, we obtain $8b - 31 = 9$, which is a multiple of $9$. This doesn't guarantee us that $b=5$ works. We still need to make sure that we can find an $a$ and a $c$.

Note further that if $b = 5$, then the positive integers $c = 1$ and $a = 7$ give $72c - 9a = 9 = 8b - 31$. There are, of course, other values of $c$ and $a$ that will give $72c-9a=9$, including $c=2$ and $a=15$.

Thus, when $b=1,2,3,4$, there are no solutions, and when $b=5$, there is at least one solution.

Therefore, the smallest possible value of $b$ is $5$. $\square$

This problem was a linear diophantine equation, but one in $3$ variables, and so more complicated.

## Written solution

See the side navigation for a formal written solution to Problem 116.

!!! info ""

    **Problem 117**

    A lattice point is a point $(x,y)$, with $x$ and $y$ both integers. For example, $(2,3)$ is a lattice point, but $(4, \frac{1}{3})$ is not. In the diagram, how many lattice points lie on the perimeter of the triangle?

    ![Diagram with triangle that has vertices at the points (2,1); (11, 19); and (26,9).](../../../assets/cemc/problem-solving/910afd43-problem117.svg)

Where is the equation here? We're talking about Diophantine equations, aren't we?

While there is no explicit equations, there are at least three implicit equations: the equations of the three lines.

Let's solve the problem without the equations and then see what connections we can make.

## Narrated solution

**To get from $(2,1)$ to $(11,19)$,** we go $9$ units to the right and $18$ units up, so we go $2$ up every time we go $1$ to the right.

This means that every time we move $1$ to the right, we arrive at a lattice point. So there are $10$ lattice points on this segment, which are

$$
(2,1), (3,3), (4,5), (5,7), (6,9), (7,11), (8,13), (9,15), (10,17), (11,19)
$$

There cannot be more lattice points in between as we have covered all of the possible $x$-coordinates.

**To get from $(2,1)$ to $(26,9)$,** we go $24$ units to the right and $8$ units up, so we go $3$ to the right every time we go $1$ up.

This means that every time we move $1$ up, we arrive at a lattice point. So there are $9$ lattice points on this segment as listed:

$$
(2,1), (5,2), (8,3), (11,4), (14,5), (17,6), (20,7), (23,8), (26,9)
$$

Similarly, there cannot be any more lattice points, because we have covered all possible $y$-coordinates along this line.

Things get more complicated along the third side.

**To get from $(11,19)$ to $(26,9)$,** we go $15$ units to the right and $10$ units down, so we go $3$ units to the right every time we go $2$ units down. On this segment, there are **at least** the following lattice points:

$$
(11,19), (14,17), (17,15), (20,13), (23,11), (26,9)
$$

Could there be any more lot of points on this line between the end points?

Turns out that the answer is no. Why are there no more lattice points along this line segment?

If there were such a point, it would have an even $y$-coordinate and so would be halfway between two of the lattice points listed above, which means that its $x$-coordinate would be $12.5$, $15.5$, $18.5$, $21.5$, or $24.5$, none of which is an integer.

This means that there are no more points.

In total, there are $10+9+6=25$ points on our three lists.

But three points (the vertices of the triangle) have each been counted twice, so there are in fact $25-3=22$ different points on our lists. This is an important counting principle that we'll come back to when we talk about counting.

Thus, there are $22$ lattice points on the perimeter of the triangle. $\square$

## Connection to Diophantine equations

Let's connect this, briefly, to linear Diophantine equations. Consider this last side of the triangle.

The equation of the line segment joining $(11,19)$ to $(26,9)$ is $y = -\frac{2}{3}x + \frac{79}{3}$, which we can rewrite as

$$
2x + 3y = 79
$$

Each of the lattice points we found on the third side of the triangle is a solution to this equation. We repeat them here.

$$
(11,19), (14,17), (17,15), (20,13), (23,11), (26,9)
$$

Let's start with $(x,y)=(11,19)$ as before.

Since the slope is $-\frac{2}{3}$, then moving $3$ units to the right and $2$ units down gets us to another lattice point.

This is equivalent to moving along the vector $(3,-2)$.

If we did this $n$ times, we'd still be on the line and would have moved along the vector $(3n,-2n)$ and so be at the point $(x,y)=(11+3n,19-2n)$.

It turns out that $\{(11+3n,19-2n)\mid n\in \mathbb{Z}\}$ is the complete set of solutions to the Diophantine equation $2x+3y=79$.

!!! info ""

    **Problem 118**

    A kennel has a rectangular array of cages. Each cage contains one cat, one dog, or is empty. There are exactly $14$ dogs in each row and exactly $10$ cats in each column. If exactly $3$ cages are empty, prove that there are at least $567$ cages in the kennel.

Again, no equation, but it's a word problem. Can we turn the information into an equation?

More importantly, how loud would the kennel be?

## Narrated solution

### Finding an equation

Suppose that the kennel with these properties has $r$ rows and $c$ columns of cages.

Then there are $rc$ cages in total. Each cage is empty, is occupied by a dog, or is occupied by a cat.

Since there are $14$ dogs in each row, then there are $14r$ dogs.

Since there are $10$ cats in each column, then there are $10c$ cats.

Since there are exactly $3$ empty cages, then the total number of cages can also be written as $14r+10c+3$.

Therefore,

$$
rc=14r+10c+3
$$

There we go, an equation.

The problem reads almost like an inequality problem, but it's actually a Diophantine equation problem.

Can we find positive integer solutions and then show that $rc$ has to be at least $567$?

We proceed to find all pairs of positive integers $r$ and $c$ that satisfy this equation.

Since there are $14$ dogs in each row, then there must be at least $14$ columns, i.e., $c \geq 14$.

Similarly, since there are $10$ cats in each column, then $r \geq 10$.

### Solving the equation

Let's try to factor this somehow remembering that products are better than sums.

We start with our equation

$$
rc = 14r+10c+3
$$

We pull all of the terms with variables to the left side.

$$
rc - 14r - 10c = 3
$$

We remove a common factor of r from the first two terms to obtain

$$
r(c-14) -10c = 3
$$

Now there's a trick. Pay close attention. We add or subtract the same thing from both sides to engineer a common factor on the left side. What do we need to do to get a common factor of $c-14$ on the left side? Take a minute to think about this.

If we add $140$ to both sides, we obtain

$$
r(c-14)-10(c-14) = 3 + 140
$$

Therefore,

$$
(r-10)(c-14) = 143
$$

How in the world would we know to do that? Well, you might now because you've seen it. This is a common trick when doing these kinds of problems.

Therefore, $r-10$ and $c-14$ form a factor pair of $143$ and so each is a divisor of $143$.

Since $c \geq 14$, then $c-14 \geq 0$, so $c-14$ is a positive divisor of $143$. Similarly, since $r \geq 10$, $r-10$ is a positive divisor of $143$.

Since $143 = 11 \times 13$, then its positive divisors are $1, 11, 13, 143$.

We make a table of the possible values of $c-14$ and $r-10$ along with the resulting values of $c$, $r$, and $rc$:

| $c-14$ | $r-10$ | $c$ | $r$ | $rc$ |
| --- | --- | --- | --- | --- |
| $1$ | $143$ | $15$ | $153$ | $2295$ |
| $11$ | $13$ | $25$ | $23$ | $575$ |
| $13$ | $11$ | $27$ | $21$ | $567$ |
| $143$ | $1$ | $157$ | $11$ | $1727$ |

Therefore, the four possible values for $rc$ are $567$, $575$, $1727$, and $2295$.

That is, the smallest possible number of cages in the kennel is $567$. $\square$

**Question:** Can you create a grid with $27$ columns and $21$ rows that has the required properties in terms of numbers of dogs and cats in the rows and columns and $3$ empty cages?

The work above doesn't guarantee that we can actually do this.

**Suggestion:** If you're going to try to do this, use stuffed animals instead of live animals.

!!! info ""

    **Problem 119**

    Suppose that $X$ and $Y$ are angles with $\tan X = \dfrac{1}{m}$ and $\tan Y = \dfrac{a}{n}$ for some positive integers $a$, $m$, and $n$.

    Determine the number of positive integers $a \leq 50$ for which there are exactly $6$ pairs of positive integers $(m,n)$ with $X + Y = 45^\circ$.

The use of positive integers in the problem suggests that there might be number theory involved, but the trigonometric aspect makes this seem less likely. Can we somehow connect $a$, $m$, and $n$ in an equation? If so, maybe we can use what we've been learning. How might you do this?

## Narrated solution

Since $X+Y = 45^\circ$, then $\tan(X+Y) = \tan 45^\circ = 1$.

But, there is the formula for the $\tan$ of $X+Y$.

$$
\begin{align*} \tan(X+Y) &= \dfrac{\tan X + \tan Y}{1 - \tan X \tan Y} \\ &= \dfrac{\dfrac{1}{m} + \dfrac{a}{n}}{1 - \dfrac{1}{m}\cdot \dfrac{a}{n}} &\text{substituting in terms of } a, m, \text{ and } n \\ &= \dfrac{mn\left(\dfrac{1}{m} + \dfrac{a}{n}\right)}{mn\left(1 - \dfrac{1}{m}\cdot \dfrac{a}{n}\right)} & \text{multiplying numerator and denominator by } mn\\ &= \dfrac{n + am}{mn - a} \end{align*}
$$

Since $\tan(X+Y) = 1$, we have $\dfrac{n+am}{mn-a} = 1$. This is an equation in terms of $m$, $n$, and $a$.

We want to determine the number of positive integers $a \leq 50$ for which this equation has exactly $6$ pairs of positive integers $(m,n)$ that are solutions.

We'll treat $a$ as a constant and try the same kind of goal of factoring as in the last problem.

We clear denominators, rearrange terms, and remove a common factor of $m$ from the right side to obtain

$$
\begin{align*} \dfrac{n+am}{mn-a} &= 1 \\ n+am &= mn - a \\ a &= mn - am - n\\ a &= m(n-a) - n \end{align*}
$$

What can we do to get a common factor of $n-a$ on the right side? What can we add or subtract?

If we add $a$ and then manipulate a bit more, we get

$$
\begin{align*} a+a &= mn - am - n + a\\ 2a &= m(n-a) - (n-a)\\ 2a &= (m-1)(n-a) \end{align*}
$$

So, we want to determine the number of positive integers $a \leq 50$ for which the equation $(m-1)(n-a) = 2a$ has exactly $6$ pairs of positive integers $(m,n)$ that are solutions.

Since $a \neq 0$, then $m-1 \neq 0$ and so $m \neq 1$.

Since $m$ is a positive integer and $m \neq 1$, then $m \geq 2$; in other words, $m-1 \gt 0$.

Since $m-1\gt 0$, $2a \gt 0$, and $2a = (m-1)(n-a)$, then $n-a \gt 0$ or $n\gt a$.

Now, the factorizations of $2a$ as a product of two positive integers correspond with the pairs $(m,n)$ of positive integers that are solutions to $(m-1)(n-a) = 2a$.

This is because a factorization $2a = r \cdot s$ gives a solution $m-1 = r$ (or $m=r+1$) and $n-a = s$ (or $n = s+a$) and vice-versa.

So the problem is equivalent to determining the number of positive integers $a$ with $a \leq 50$ for which $2a$ has three factorizations as a product of two positive integers, or equivalently for which $2a$ has $6$ positive divisors. But we know how to do this and saw this earlier.

Given an integer $d$ and its prime factorization $d = p_1^{c_1} p_2^{c_2} \cdots p_k^{c_k}$, where $p_1,p_2,\ldots,p_k$ are distinct prime numbers and $c_1,c_2,\ldots,c_k$ are positive integers, the number of positive divisors of $d$ is $(c_1+1)(c_2+1)\cdots(c_k+1)$.

In order for this product to equal $6$, $d$ must have the form $p^5$ for some prime number $p$ or $p^2 q$ for some prime numbers $p$ and $q$. This is because the only way for $6$ to be written as a product of two integers, each larger than $1$, is $2\times3$.

In other words, we want $2a$ to be the fifth power of a prime, or the square of a prime times another prime.

If $2a$ is of the form $p^5$, then $p=2$ since $2a$ is already divisible by $2$. Thus, $2a=2^5 = 32$ and so $a=16$.

If $2a$ is of the form $p^2 q$, then $p=2$ or $q=2$ since $2a$ is already divisible by $2$.

If $p=2$, then $2a = 4q$. Since $a \leq 50$, then $2a \leq 100$ or $q \leq 25$, and so $q$ can equal $3, 5, 7, 11,13,17,19,23$, giving corresponding values $a = 6, 10, 14, 22, 26, 34, 38, 46$. Note that $q$ can't be $2$ since $p$ is.

If $q = 2$, then $2a = 2p^2$. Since $2a \leq 100$, then $p^2 \leq 50$, and so the prime $p$ can equal $3, 5, 7$, giving corresponding values $a = 9, 25, 49$.

Therefore, in summary, there are $1+8+3=12$ such values of $a$. $\square$

This final problem really brings things together: some trigonometry, some algebra, some factoring, some divisor counting. That makes a good problem. This ends our lesson on Diophantine equations.
