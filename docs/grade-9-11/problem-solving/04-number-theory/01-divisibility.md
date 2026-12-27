---
title: "Divisibility"
source: "https://courseware.cemc.uwaterloo.ca/40/125/assignments/1057"
course: "Problem Solving and Mathematical Discovery"
---

# Divisibility

## Written solution — Problem 103

!!! info ""

    **Problem 103**

    The integer $5\,41G\,507\,2H6$ is divisible by $72$. If $G$ and $H$ each represent a single digit, what pairs of values of $G$ and $H$ are possible?

??? success "Solution"

    For $5\,41G\,507\,2H6$ to be divisible by $72$, it must be divisible by $8$ and by $9$.

    It is easier to check for divisibility by $8$ first, since this will allow us to determine a small number of possibilities for $H$.

    For $5\,41G\,507\,2H6$ to be divisible by $8$, we must have $2H6$ divisible by $8$.

    Going through the possibilities for $H$, we can find that $2H6$ is divisible by $8$ when $H=1,5,9$ (that is, $216$, $256$ and $296$ are divisible by $8$ while $206$, $226$, $236$, $246$, $266$, $276$, $286$ are not divisible by $8$).

    We must now use each possible value of $H$ to find the possible values of $G$ that make $5\,41G\,507\,2H6$ divisible by $9$.

    First, $H=1$. What value(s) of $G$ make $5\,41G\,507\,216$ divisible by $9$?

    In this case, we need $5+4+1+G+5+0+7+2+1+6=31+G$ divisible by $9$.

    Since $G$ is between $0$ and $9$, then $31+G$ is between $31$ and $40$, so must be equal to $36$ if it is divisible by $9$. Thus, $G=5$.

    Next, $H=5$. What value(s) of $G$ make $5\,41G\,507\,256$ divisible by $9$?

    In this case, we need $5+4+1+G+5+0+7+2+5+6=35+G$ divisible by $9$.

    Since $G$ is between $0$ and $9$, then $35+G$ is between $35$ and $44$, so must be equal to $36$ if it is divisible by $9$. Thus, $G=1$.

    Last, $H=9$. What value(s) of $G$ make $5\,41G\,507\,296$ divisible by $9$?

    In this case, we need $5+4+1+G+5+0+7+2+9+6=39+G$ divisible by $9$.

    Since $G$ is between $0$ and $9$, then $39+G$ is between $39$ and $48$, so must be equal to $45$ if it is divisible by $9$. Thus, $G=6$.

    Therefore, the possible pairs of values are $H=1$ and $G=5$, $H=5$ and $G=1$, and $H=9$ and $G=6$. $\square$

## Number theory

The next lessons will look at another area of mathematics: number theory. Number theory can be defined in an innocuous-sounding way: the study of integers.

From the simplest of our standard number systems comes a lifetime of learning, enjoyment, and discovery for many people. We obviously cannot do this entire topic justice, or even comprehensively look at problem-solving in this area in one section, but we'll do our best.

We'll start by talking about divisibility, which is one of the most basic parts of number theory.

So that we're on the same page, let's define the word divisible.

!!! info ""

    The integer $n$ is divisible by the integer $d$ if $n = qd$ for some integer $q$.

For example, $10$ is divisible by $2$ and by $-5$, but not by $3$ or by $0$. In this last instance, we note that there does not exist an integer $q$ for which $10=q\times0$.

Note that this definition is not equivalent to saying that the fraction $\dfrac{n}{d}$ is an integer, because $d=0$ is a problem when dealing with fractions.

#### Tests for divisibility

there are standard tests for divisibility for most of the small positive integers. Take a moment to review these standard tests. We won't prove any of these, but you can think about why the various tests are true. Some may be familiar. Some may be less familiar.

| $d$ | When is $n$ divisible by $d$? |
| --- | --- |
| $1$ | Every $n$ is divisible by $1$ |
| $2$ | Units digit of $n$ is even |
| $3$ | Sum of the digits of $n$ is a multiple of $3$ |
| $4$ | Last two digits of $n$ form an integer divisible by $4$ |
| $5$ | Units digit of $n$ is $0$ or $5$ |
| $6$ | $n$ is divisible by $2$ and by $3$ |
| $7$ | ??? |
| $8$ | Last three digits of $n$ form an integer divisible by $8$ |
| $9$ | Sum of the digits of $n$ is a multiple of $9$ |
| $10$ | Units digit of $n$ is $0$ |
| $11$ | Alternating sum of the digits is divisible by $11$ |
| $12$ | $n$ is divisible by $4$ and by $3$ |

Let's look at some examples, which will highlight a few of these tests.

!!! info ""

    **Problem 103**

    The integer $5\,41G\,507\,2H6$ is divisible by $72$. If $G$ and $H$ each represent a single digit, what pairs of values of $G$ and $H$ are possible?

### Narrated solution

For this $10$ digit integer to be divisible by $72$, it must be divisible by $8$ and by $9$. This is similar to the test for divisibility by $12$ that we looked at earlier.

Note that we can split $72$ into $8$ and $9$, because they have no common divisors larger than $1$. This wouldn't work, for example, with $6$ and $12$.

#### Check for divisibility by $8$

It's easier to check for divisibility by $8$ first, since this will allow us to determine a small number of possibilities for $H$.

Our integer, $5\,41G\,507\,2H6$, is divisible by $8$ whenever $2H6$ divisible by $8$.

We check the values of h from $0$ to $9$ inclusive by hand and summarize it in the following table.

|   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $H$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ |
| $2H6$ | $206$ | $216$ | $226$ | $236$ | $246$ | $256$ | $266$ | $276$ | $286$ | $296$ |
| Divisible by $8$ |   | ![Yes](../../../assets/cemc/problem-solving/46d605e9-checkmark.svg) |   |   |   | ![Yes](../../../assets/cemc/problem-solving/46d605e9-checkmark.svg) |   |   |   | ![Yes](../../../assets/cemc/problem-solving/46d605e9-checkmark.svg) |

We find that $2H6$ is divisible by $8$ only when $H$ is $1$, $5$, or $9$.

#### Check for divisibility by $9$

We must now use each possible value of $H$ to find the possible values of $G$ that make the $10$-digit integer divisible by $9$. We know already that the integer is divisible by $8$, because of the choices of $H$. Checking for divisibility by $9$ will give us divisibility by $72$.

##### Case: $H=1$

What values of $G$ make the integer divisible by $9$?

For the $10$-digit integer to be divisible by 9, we need the sum of the digits, or $5+4+1+G+5+0+7+2+1+6=31+G$, to be divisible by $9$.

Since $0 \leq G \leq 9$, then $31 \leq 31 + G \leq 40$, so $31+G=36$ if it is divisible by $9$.

Thus, $G=5$.

##### Case: $H=5$

We need $5+4+1+G+5+0+7+2+5+6=35+G$ to be divisible by $9$, which gives $G=1$.

##### Case: $H=9$

We need $5+4+1+G+5+0+7+2+9+6=39+G$ to be divisible by $9$, which gives $G=6$.

Therefore, the possible pairs of values are $H=1$ and $G=5$, $H=5$ and $G=1$, and $H=9$ and $G=6$.

Since we can, we should check these by substituting the digits into the original integer and dividing by $72$ to make sure that we get an integer quotient. $\square$

Before moving on, I'd like to point out the techniques that we used here: a combination of "just do it" and using cases.

### Written solution

See the side navigation for a formal written solution to Problem 103.

!!! info ""

    **Problem 104**

    Determine all pairs of digits $(A,B)$ for which the integer $A3\,640\,57B$ is divisible by $99$.

### Narrated solution

Since $99=11\times9$, and $11$ and $9$ have no common divisor larger than $1$, then divisibility by $99$ is equivalent to divisibility by $11$ and by $9$.

This means that we get to practice the tests for divisibility by $11$. That's exciting.

First, we **check for divisibility by $9$**.

An integer is divisible by $9$ whenever the sum of its digits is divisible by $9$.

In this case, $A3\,640\,57B$ is divisible by $9$ whenever $A+3+6+4+0+5+7+B$ is divisible by $9$, or whenever $A+B+25$ is divisible by $9$.

Since $0\leq A\leq 9$ and $0\leq B \leq 9$, then $0 \leq A+B\leq 18$, which means that $25 \leq A+B+25 \leq 43$.

The multiples of $9$ in this range are $27$ and $36$. So $A+B=2$ (from $A+B+25=27$) or $A+B=11$(from $A+B+25=36$).

Now, we need to **check for divisibility by $11$**.

Our integer, $A3\,640\,57B$, is divisible by $11$ whenever $A-3+6-4+0-5+7-B$, that is the alternating sum of the digits, is divisible by $11$. Or, whenever $A-B+1$ is divisible by $11$. This is an example of the alternating sum of the digits. We start from one end, add the first digit, subtract the second, add the third, and so on.

Since $0\leq A\leq 9$ and $0\leq B \leq 9$, then $-9 \leq A-B \leq 9$. The minimum is when $A$ is small and $B$ is big, and the maximum is when $A$ is big and $B$ is small. This means that $-8 \leq A-B+1 \leq 10$.

The only multiple of $11$ in this range is $0$ and so $A-B=-1$.

Therefore, $A-B=-1$ and either $A+B=2$ or $A+B=11$. A system of equations. (Well, in fact, two systems of equations.) We've seen these before.

In theory, we need to solve both systems. And there would be nothing wrong with actually doing this, but we can take a shortcut.

Since $A-B=-1$, then $A$ and $B$ cannot have the same parity. (Since odd minus odd is even, and even minus even is even.)

Therefore, $A+B$ must be odd and so $A+B=11$.

Now we solve the system $A-B=-1$ and $A+B=11$ to get $(A,B)=(5,6)$.

As in the last problem, we should go back and check that the integer $53\,640\,576$ is divisible by $99$, which it is.$\square$

A couple of highlights before we move on. First, we got to test out the test for divisibility by $11$. Second, we saved ourselves a small amount of work at the end with some analysis.

Both Problems 103 and 104 are good examples of "just do it" problems, and ones where trial and error will help a little bit, but not really all that much.

## Divisibility by $7$

So how about divisibility by $7$? The old joke is that the best way to tell if an integer is divisible by $7$ is to divide the integer by $7$ and check of the quotient is an integer. But, there is a different way, which sometimes might be a better way.

### Test for Divisibility by $7$

An integer is divisible by $7$ exactly when the integer formed by subtracting two times the units digit from the integer obtained by deleting the units digit is itself divisible by $7$.

Putting this another way, if $n=\underline{A}\,\underline{d}$ where $n$ is an integer, $A$ is an integer that is a block of digits with at least one digit, and $d$ is a digit, then $n$ is divisible by $7$ exactly when $A-2d$ is divisible by $7$.

#### Example

Is $64\,786$ divisible by $7$?

According to the test above, $64\,786$ is divisible by $7$ if and only if $6478-2\cdot 6 = 6466$ is divisible by $7$. How do we tell this?

Well, let's repeat. Think inductively. (There is one of those strategies.)

$6466$ is divisible by $7$ if and only if $646-2\cdot 6 = 634$ is divisible by $7$.

$634$ is divisible by $7$ if and only if $63-2\cdot 4 = 55$ is divisible by $7$.

Since $55$ is not divisible by $7$, then $634$ is not, and so $6466$ is not, and so the original integer, $64\,786$, is also not divisible by $7$.

How do we know how far to go? Personally, I tend to go until I get a two-digit integer, which I can check easily, or know already.

### Justification

So why does this work? Before justifying the test, I want to introduce an important number theory fact.

!!! info ""

    If the sum or difference of two integers is divisible by $d$, then either both of the integers are divisible by $d$ or neither of the integers is divisible by $d$.

Think about why this fact might be true. As you're thinking about it, you could try a simpler problem (another strategy).

This important fact is relatively easy to see when $d=2$ using a parity argument. Take a minute and see if you can then extend that argument.

#### Justification of Test for Divisibility by $7$

We write $n$ as a block of digits that we call $A$, followed by the digit $d$, or $n = \underline{A}\,\underline{d}$, which we can also write as $n=10A+d$. $A$ is shifted one digit to the left, equivalent to multiplying by $10$, and then $d$ is added.

Let $n' = A-2d$, which is the integer obtained by subtracting twice the unit's digit from the rest of the integer.

Consider now, out of the blue, $n-3n' = (10A+d)-3(A-2d) = 7A+7d = 7(A+d)$.

Therefore, $n-3n'$ is divisible by $7$ and so either $n$ and $3n'$ are both divisible by $7$ or neither is divisible by $7$ (using the important fact above.).

But $3n'$ is divisible by $7$ if and only if $n'$ is (because the factor of $3$ does not affect divisibility by $7$).

Therefore, $n$ is divisible by $7$ if and only if $n'$ is divisible by $7$, which is exactly what the test for divisibility by $7$ tells us.

!!! info ""

    **Problem 105**

    Create a test for divisibility by $13$ modelled on the test for divisibility by $7$ that we just discussed.

This is a pretty open-ended problem. What do I mean? Let's create an inductive-like test that involves removing the last digit and subtracting a multiple of it from the resulting integer. Let's do some rough work.

### Rough work

As in the test for divisibility by $7$, let $n = \underline{A}\,\underline{d}$, which we can write as $n=10A+d$.

We define $n' = A-rd$ where $r$ is a factor to be determined.

Modelling what we did earlier, we'd like to find an integer $s$ so that $n+sn'$ is a multiple of $13$, regardless of what $n$ actually is.

$$
n+sn' = (10A+d)+s(A-rd) = (10+s)A + (1-rs)d
$$

Take a moment to double check this algebra.

Let's try to make $10+s$ and $1-rs$ both multiples of $13$. This will make $n+sn'$ always a multiple of $13$. And we can thus invoke our important fact.

What's the easiest way to start here?

Try $s=3$, which would make $10+s$ a multiple of $13$, namely $13$ itself. Then, $n+3n' = 13A+(1-3r)d$. What could $r$ be to make $1-3r$ a multiple of $13$?

Try $r=9$. Then $n+3n' = 13A-26d =13(A-2d)$.

Therefore, $n$ is divisible by $13$ if and only if $3n'$ is divisible by $13$ which is true if and only if $n'$ is divisible by $13$.

Note here that $n'=A-9d$ and that $s=3$ creates the expression that allows us to conclude this.

### Divisibility by 13

So, our **test for Divisibility by $13$**:

An integer is divisible by $13$ exactly when the integer formed by subtracting nine times the units digit from the integer obtained by deleting the units digit is itself divisible by $13$.

#### Example

Is $30\,511$ divisible by $13$?

Using this test repeatedly, $30\,511$ becomes $3042$, which becomes $286$, which becomes $-26$. Since $-26$ is divisible by $13$, $30\,511$ is divisible by $13$.

This ends our lesson on divisibility.
