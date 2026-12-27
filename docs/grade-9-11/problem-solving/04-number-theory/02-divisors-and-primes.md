---
title: "Divisors and primes"
source: "https://courseware.cemc.uwaterloo.ca/40/125/assignments/1058"
course: "Problem Solving and Mathematical Discovery"
---

# Divisors and primes

## Written solution — Problem 107

!!! info ""

    **Problem 107**

    For a positive integer $n$, $f(n)$ is defined as the exponent of the largest power of $3$ that divides $n$.

    Let $N$ be the positive integer equal to $\dfrac{100!}{50!20!}$. Determine the value of $f(N)$.

??? success "Solution"

    First, we count the number of factors of $3$ included in $100!$.

    Every multiple of $3$ includes least $1$ factor of $3$.

    The product $100!$ includes $33$ multiples of $3$ (since $33\times3=99$).

    Counting one factor of $3$ from each of the multiples of $3$ (these are $3,6,9,12,15,18,\dots,93,96,99$), we see that $100!$ includes at least $33$ factors of $3$.

    However, each multiple of $3^2=9$ includes a second factor of $3$ (since $9=3^2, 18=3^2\times2$, etc.) which was not counted in the previous $33$ factors.

    The product $100!$ includes $11$ multiples of $9$ (since $11\times9=99$), and thus there are at least $11$ additional factors of $3$ in $100!$.

    Similarly, $100!$ includes $3$ multiples of $3^3=27$, each of which contribute an additional factor of $3$ (these are $27=3^3, 54=3^3\times2$, and $81=3^4$).

    Finally, there is one multiple of $3^4=81$ which contributes one more factor of $3$.

    Since $3^5\gt 100$, then $100!$ does not include any multiples of $3^5$ and so we have counted all possible factors of $3$.

    Thus, $100!$ includes exactly $33+11+3+1=48$ factors of $3$, and so $100!=3^{48}\times t$ for some positive integer $t$ that is not divisible by $3$.

    Counting in a similar way, the product $50!$ includes $16$ multiples of $3$, $5$ multiples of $9$, and $1$ multiple of $27$, and thus includes $16+5+1=22$ factors of $3$.

    Therefore, $50!=3^{22}\times r$ for some positive integer $r$ that is not divisible by $3$.

    Also, $20!$ includes $6+2=8$ factors of $3$, and thus $20!=3^{8}\times s$ for some positive integer $s$ that is not divisible by $3$.

    Therefore, $N=\dfrac{100!}{50!20!}=\dfrac{3^{48}\times t}{(3^{22}\times r)(3^{8}\times s)}=\dfrac{3^{48}\times t}{(3^{30}\times rs)}=\dfrac{3^{18}\times t}{rs}$.

    Since we are given that $N$ is equal to a positive integer, then $\dfrac{3^{18}\times t}{rs}$ is a positive integer.

    Since $r$ and $s$ contain no factors of $3$ and $3^{18}\times t$ is divisible by $rs$, then it must be the case that $t$ is divisible by $rs$.

    In other words, we can re-write $N = \dfrac{3^{18}\times t}{rs}$ as $N = 3^{18}\times \dfrac{t}{rs}$ where $\dfrac{t}{rs}$ is an integer.

    Since each of $r$, $s$ and $t$ does not include any factors of $3$, then the integer $\dfrac{t}{rs}$ is not divisible by $3$.

    Therefore, the largest power of $3$ which divides $\dfrac{100!}{50!20!}$ is $3^{18}$, and so $f(N)=18$. $\square$

## Written solution — Problem 114

!!! info ""

    **Problem 114**

    For each positive integer $n$, define $S(n)$ to be the smallest positive integer divisible by each of the positive integers $1,2,3,\ldots, n$. For example, $S(5)=60$. How many positive integers $n$ with $1\leq n\leq 100$ have $S(n)=S(n+4)$?

??? success "Solution"

    For each positive integer $n$, $S(n)$ is defined to be the smallest positive integer divisible by each of $1,2,3,\ldots,n$. In other words, $S(n)$ is the least common multiple (lcm) of $1,2,3,\ldots,n$.

    To calculate the lcm of a set of numbers, we

    <!-- -->

    -   determine the prime factorization of each number in the set,
    -   determine the list of prime numbers that occur in these prime factorizations,
    -   determine the highest power of each prime number from this list that occurs in the prime factorizations, and
    -   multiply these highest powers together.

    For example, to calculate $S(8)$, we determine the lcm of $1$, $2$, $3$, $4$, $5$, $6$, $7$, $8$.

    The prime factorizations of the numbers $2$, $3$, $4$, $5$, $6$, $7$, $8$ are $2, 3, 2^2, 5, 2\cdot 3, 7, 2^3$.

    The primes used in this list are $2$, $3$, $5$, $7$, with highest powers $2^3, 3^1, 5^1, 7^1$.

    Therefore, $S(8) = 2^3 \cdot 3^1 \cdot 5^1 \cdot 7^1$.

    Since $S(n)$ is the lcm of $1,2,3,\ldots,n$ and $S(n+4)$ is the lcm of $1,2,3,\ldots,n,n+1,n+2,n+3,n+4$, then $S(n) \neq S(n+4)$ if either (i) there are prime factors that occur in $n+1,n+2,n+3,n+4$ that don't occur in $1,2,3,\ldots,n$ or (ii) there is a higher power of a prime that occurs in the factorizations of one of $n+1,n+2,n+3,n+4$ that doesn't occur in any of $1,2,3,\ldots,n$.

    For (i) to occur, consider a prime number $p$ that is a divisor of one of $n+1,n+2,n+3,n+4$ and none of $1,2,3,\ldots,n$. This means that the smallest positive integer that has $p$ as a divisor is one of the integers $n+1,n+2,n+3,n+4$, which in fact means that this integer equals $p$. (The smallest multiple of a prime $p$ is $1\cdot p$, or $p$ itself.)

    Thus, for (i) to occur, one of $n+1,n+2,n+3,n+4$ is a prime number.

    For (ii) to occur, consider a prime power $p^k$ (with $k\gt 1$) that is a divisor of one of $n+1$, $n+2,n+3,n+4$ and none of $1,2,3,\ldots,n$. Using a similar argument to condition (i), one of $n+1,n+2,n+3,n+4$ must equal that prime power $p^k$.

    Therefore, $S(n) \neq S(n+4)$ whenever one of $n+1,n+2,n+3,n+4$ is a prime number or a prime power.

    In other words, $S(n) = S(n+4)$ whenever none of $n+1,n+2,n+3,n+4$ is a prime number or a prime power.

    Therefore, we want to determine the positive integers $n$ with $1 \leq n \leq 100$ for which none of $n+1,n+2,n+3,n+4$ is a prime number or a prime power.

    The prime numbers less than or equal to $104$ are

    $$
    2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103
    $$

    (We go up to $104$ since $n$ can be as large as $100$ so $n+4$ can be as large as $104$.)

    The prime powers (with exponent at least $2$) less than or equal to $100$ are

    $$
    4,8,16,32,64,9,27,81,25,49
    $$

    There are $5$ powers of $2$, $3$ powers of $3$, $1$ power of $5$, and $1$ power of $7$ in this list. No primes larger than $7$ have a power less than $100$.

    Therefore, we want to count the positive integers $n$ with $1 \leq n \leq 100$ for which none of $n+1,n+2,n+3,n+4$ appear in the list

    $$
    2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47,49,53,59,61,64,
    $$

    $$
    67,71,73,79,81,83,89,97,101,103
    $$

    For four consecutive integers not to occur in this list, we need a difference between adjacent numbers to be at least $5$.

    The values of $n$ that satisfy this condition are $n=32,53,54,73,74,83,84,89,90,91,92$.

    (For example, $54$ is a value of $n$ that works since none of $55,56,57,58$ appears in the list.)

    Therefore, there are $11$ values of $n$ with $1 \leq n \leq 100$ for which $S(n)=S(n+4)$. $\square$

There are lots of problems that involve divisors of integers: counting divisors, looking for particular divisors, and so on. Let's agree on some preliminary things.

**Preliminaries**

<!-- -->

-   An integer $p \gt 1$ is prime if its only positive divisors are $1$ and $p$.\
    Note that $1$ is **not** prime.

-   Every integer $n\gt 1$ can be written as a product of prime numbers. (There might, of course, be only one prime in this product.)

    This representation is unique up to the ordering of the primes in the product.

    This representation is called the prime factorization of $n$. (This uniqueness is one of the reasons why $1$ is not prime. Uniqueness would disappear if $1$ were allowed to appear in a prime factorization because it could appear an arbitrary number of times.)

**Example**

Consider $n = 924\,000$.

To find its prime factorization, we can construct a tree diagram.

First, we write $924\,000$ as $924 \times 1000$.

$1000$ is $10\times10\times10$, each of which is $2\times5$.

$924$ is $2 \times 462$, $462$ is $2 \times 231$, $231$ is $3 \times 77$, and $77$ is $7 \times 11$.

Putting this together into a tree diagram, we get the following.

![](../../../assets/cemc/problem-solving/71623b6a-primes-7.svg)

Therefore, $924\,000 = 2^5 \cdot 3 \cdot 5^3 \cdot 7 \cdot 11$.

Since each of these factors is prime, this is the prime factorization. Note that rearranging the primes doesn't change the prime factorization.

!!! info ""

    **Problem 106**

    For how many integers $n$ is $72\left(\frac{3}{2}\right)^n$ equal to an integer?

Take a few minutes to try to determine some integers that work.

## Narrated solution

We write

$$
\begin{align*} 72\left(\tfrac{3}{2}\right)^n & = 3^2 \cdot 2^3 \cdot 3^n \cdot 2^{-n} \\ & = 3^2 3^n 2^3 2^{-n} \\[1mm] & = 3^{2+n} 2^{3-n} \end{align*}
$$

For this product to be an integer, it must be the case that each of the factors in this final product, that is$3^{2+n}$ and $2^{3-n}$, is an integer. Why is this?

Each of $3^{2+n}$ and $2^{3-n}$ is either an integer or a fraction with numerator $1$ and denominator equal to a power of $2$ or $3$.

If each is a fraction, then their product is less than $1$ and so can't be an integer.

If one is an integer and the other is a fraction, then their product equals a power of $2$ divided by a power of $3$ or vice versa. Such a fraction cannot be an integer since powers of $3$ cannot be “divided out” of powers of $2$ and vice versa.

See if you can come up with a more formal argument as to why this is.

For $3^{2+n}$ and $2^{3-n}$ both to be integers, we need $2+n \geq 0$ (and so $n \geq -2$) and $3-n \geq 0$ (and so $n \leq 3$).

Therefore, $-2 \leq n \leq 3$.

We can check that for each such value of $n$, the value of the expression is an integer.

Therefore, there are $6$ integers $n$ that work: $-2$, $-1$, $0$, $1$, $2$, $3$

$6$ is $3-(-2)+1$. We've seen this kind of argument before. Can you come up with an intuitive argument as to why this list of integers is exactly the list that works? $\square$

!!! info ""

    **Problem 107**

    For a positive integer $n$, $f(n)$ is defined as the exponent of the largest power of $3$ that divides $n$.

    Let $N$ be the positive integer equal to $\dfrac{100!}{50!20!}$. Determine the value of $f(N)$.

Note: we saw this function previously in Problem 37.

Also, remember that $20!$, for example, is the product of the integers from $1$ to $20$.

## Narrated solution

Some of the factors of $3$ in $100!$ will be canceled out by those in $50!$ and $20!$.

Thus, the number of $3$s in $N$ will equal the number of $3$s in $100!$, minus the number of $3$s in $50!$ and the number of $3$s in $20!$.

**First, count the number of factors of $3$ in $100!$**.

Every multiple of $3$ includes at least one factor of $3$. The product $100!$ includes $33$ multiples of $3$ (since $33\times3=99$).

Counting one factor of $3$ from each of the multiples of $3$ (these are $3,6,9,12,15,18,\dots,93,96,99$), we see that there are at least **$33$ factors of $3$ in $100!$**.

However, each multiple of $9$ includes a second factor of $3$ (since $9=3^2$, $18=3^2\cdot2$, and so on) which was not counted in the previous $33$ factors.

The product $100!$ includes $11$ multiples of $9$ (since $11\times9=99$), and thus there are at least **$11$ additional factors of $3$ in $100!$**.

Similarly, $100!$ includes $3$ multiples of $3^3=27$, contributing a total of **$3$ additional factors of $3$** (these are $27=3^3$, $54=3^3\times2$, and $81=3^3\times3$).

Finally, there is one multiple of $3^4=81$, which contributes **$1$ more factor of 3.**

Since $3^5=243\gt 100$, then $100!$ does not include any multiples of $3^5$ and so we have counted all possible factors of $3$.

Take a moment to review this work as summarized in the table.

|   |   |
| --- | --- |
| multiples of $3$ in $100!$ | $33$ |
| multiples of $3^2=9$ in $100!$ | $11$ |
| multiples of $3^3=27$ in $100!$ | $3$ |
| multiples of $3^4=81$ in $100!$ | $1$ |
| factors of $3$ in $100!$ | $33+11+3+1=48$ |

Thus, $100!$ includes exactly $48$ factors of $3$, and so $100!=3^{48}\times t$ for some positive integer $t$ that is not divisible by $3$.

**Count the number of factors of $3$ in $50!$**

Counting in a similar way, we get the following table for factors of $3$ in $50$.

|   |   |
| --- | --- |
| multiples of $3$ in $50!$ | $16$ |
| multiples of $3^2=9$ in $50!$ | $5$ |
| multiples of $3^3=27$ in $50!$ | $1$ |
| factors of $3$ in $50!$ | $16+5+1=22$ |

Thus, $50!=3^{22}\times r$ for some positive integer $r$ that is not divisible by $3$.

**Count the number of factors of $3$ in $20!$**

Also, we get the following table for factors of $3$ in $20$.

|   |   |
| --- | --- |
| multiples of $3$ in $20!$ | $6$ |
| multiples of $3^2=9$ in $20!$ | $2$ |
| factors of $3$ in $20!$ | $6+2=8$ |

Thus, $20!=3^{8}\times s$ for some positive integer $s$ that is not divisible by $3$.

Since $100!$ includes $48$ factors of $3$, $50!$ includes $22$ factors of $3$, and $20!$ includes $8$ factors of $3$, then n includes exactly $48-22-8$, or $18$ factors of $3$.

Take a moment to read and understand the more formal argument shown below.

$$
N=\dfrac{100!}{50!20!}=\dfrac{3^{48}\times t}{(3^{22}\times r)(3^{8}\times s)}=\dfrac{3^{48}\times t}{(3^{30}\times rs)}=\dfrac{3^{18}\times t}{rs}
$$

Since we are given that $N$ is equal to a positive integer, then $\dfrac{3^{18}\times t}{rs}$ is a positive integer.

Since $r$ and $s$ contain no factors of $3$ and $3^{18}\times t$ is divisible by $rs$, then it must be the case that $t$ is divisible by $rs$.

In other words, we can rewrite $N = \dfrac{3^{18}\times t}{rs}$ as $N = 3^{18}\times \dfrac{t}{rs}$, where $\dfrac{t}{rs}$ is an integer.

Since each of $r$, $s$, and $t$ does not include any factors of $3$, then the integer $\dfrac{t}{rs}$ is not divisible by $3$.

Therefore, the largest power of $3$ which divides $\dfrac{100!}{50!20!}$ is $3^{18}$, and so $f(N)=18$. $\square$

## Written solution

See the side navigation for a formal written solution to Problem 107.

!!! info ""

    **Problem 108**

    Determine the number of positive divisors of the integer $14!$.

This is not something that we've tried yet, so let's follow our nose.

## Rough work

First, we find the prime factorization of $14!$.

$$
14! = 13 \cdot 11 \cdot 7^2 \cdot 5^2 \cdot 3^5 \cdot 2^{11}
$$

Why would we want to do this? Well, maybe it will help.

We could write out all of the divisors. This is probably not a good idea.

Suppose that $d$ is a divisor of $14!$.

Then $d$ must be of the form $d = 13^q \cdot 11^r \cdot 7^s \cdot 5^t \cdot 3^v \cdot 2^w$, where $q,r,s,t,v,w$ are non-negative integers.

Note that $d$, a divisor of $14!$ cannot have prime factors that are not in $14!$.

Also, $0 \leq q \leq 1$ and $0 \leq r \leq 1$ and $0 \leq s \leq 2$ and $0 \leq t \leq 2$ and $0 \leq v \leq 5$ and $0 \leq w \leq 11$, since $d$cannot have more copies of any given prime factor than $14!$ has.

Therefore, there are

<!-- -->

-   $2$ choices for $q$,
-   $2$ choices for $r$,
-   $3$ choices for $s$,
-   $3$ choices for $t$,
-   $6$ choices for $v$, and
-   $12$ choices for $w$.

All of these choices are independent, and so there are $2 \cdot 2 \cdot 3 \cdot 3 \cdot 6 \cdot 12 = 2592$ choices for $d$.

This means that $14!$ has $2592$ positive divisors. $\square$

This sure beats trying to list them out, that might take a long time in this case. This process works in general.

!!! info ""

    Important fact

    If $n = p_1^{a_1} \cdot p_2^{a_2} \cdot \cdots \cdot p_k^{a_k}$ for some prime numbers $p_1,p_2,\ldots,p_k$ and non-negative integers $a_1,a_2,\ldots,a_k$, then the number of positive divisors of $n$ is $(a_1+1)(a_2+1)\cdots(a_k+1)$.

In other words, to count the number of divisors we find the prime factorization, take the exponents, add $1$ to each of them, and multiply these resulting numbers together.

The justification of the general case follows our argument from the specific example of Problem 108.

!!! info ""

    **Problem 109**

    The product of all of the positive integer divisors of $6^{16}$ equals $6^k$ for some integer $k$. Determine the value of $k$.

In the last problem we learned or re-learned how to determine all of the positive integer divisors of an integer $n$.

In principle, we could do this in some way for the integer $6^{16}$ and then try to multiply out all of the divisors. Probably for $6^{16}$, this isn't a great idea. But try this. Try a simpler problem for $n=6^4$.

There is a more clever way though, which is to pair up divisors into so-called factor pairs.

## Narrated solution

We rewrite $6^{16}$ as $(2\cdot3)^{16}$, which equals $2^{16}3^{16}$.

From our previous work, there are $17\times 17 = 289$, ($17=16+1$), possible positive integer divisors $d$.

Since $6^{16}$ is a perfect square ($6^8 \times 6^8$), then every positive integer divisor other than its square root ($6^8$) can be paired with a different positive integer such that the product of the pair is $6^{16}$.

Think about this for an integer like $30$, for example: $1 \times 30$, $2 \times 15$, $3 \times 10$, $5 \times 6$.

For example, in this specific example, $2^4 3^{13}$ can be paired with $2^{12}3^3$ since $2^4 3^{13} \times 2^{12}3^3 = 2^{4+12}3^{13+3}=2^{16}3^{16}$.

Since there are $289$ positive integer divisors in total (and we're removing the square root), then there are $\frac{1}{2}(289-1)=144$ of these divisor pairs whose product is $6^{16}$.

To multiply all of the positive integer divisors together, we can multiply the product of the $144$ pairs with the remaining divisor ($6^8$).

Therefore, the product of all of the positive integer divisors is $(6^{16})^{144}\cdot 6^8 = 6^{16(144)+8} = 6^{2312}$.

Thus, $k=2312$. $\square$

A couple of notes. $6^{16}$ had one unpaired divisor, which is its square root. Every perfect square will have an odd number of positive divisors because it will have one unpaired divisor. While every non-perfect square doesn't have unpaired divisors, and so has an even number of positive divisors.

!!! info ""

    **Problem 110**

    A positive integer is called multiplicatively perfect if it is equal to the product of its proper divisors. For example, $10$ is multiplicatively perfect since its proper divisors are $1$, $2$, and $5$, and it is true that $1 \times 2 \times 5=10$. How many multiplicatively perfect integers are there between $2$ and $30$?

Perfect numbers, perhaps better called additively perfect numbers, are a common enrichment topic. There is a relatively straightforward way to characterize all even perfect numbers, though they are still somewhat difficult to find. Nobody knows if there are any odd perfect numbers. However, Problem 110 is about a different kind of special integer and follows nicely on the heels of the last problem.

## Thinking through the problem

**Question:** Which of the integers $11$, $12$, $13$, $14$, or $15$ are multiplicatively perfect? Try this.

**Answer:** $14$ and $15$

Let's think about factor pairs.

**Question:** How many factor pairs must an integer have to be multiplicatively perfect?

**Answer:** Only $1$.

**Question:** Can you use this to determine possible forms for such an integer?

## Narrated solution

Suppose that $n$ is a multiplicatively perfect positive integer.

If $n$ can be written as $n=a\cdot b$ with $a$ and $b$ different positive integers, neither equal to $1$, then $n$ cannot have any other proper divisors other than $1$, since $n=1 \cdot a \cdot b$, so any other proper divisors would make this product too large.

So $n$ can only have two proper divisors other than $1$. In other words, $n$ can only have one factor pair.

This tells us that $n$ cannot have more than two distinct prime divisors, otherwise, it would certainly have three proper divisors larger than $1$.

This means that $n$ could have two prime divisors, or only one.

**If $n$ has two distinct prime divisors, $p$ and $q$**, then neither can occur in the prime factorization of $n$ more than once, otherwise $p^2$ or $q^2$ would be another proper divisor of $n$.

So if $n$ has $2$ distinct prime divisors, then $n=pq$, which indeed has only three proper divisors: $1$, $p$, and $q$.

The integers between $2$ and $30$ of this form $n=pq$ are $6$, $10$, $14$, $15$, $21$, $22$, and $26$, or a total of seven integers.

**If $n$ has only one prime factor, $p$**, then $n=p^3$ in order to have exactly $3$ proper divisors (namely, $1$, $p$, and $p^2$).

Higher powers of $p$ will have more than three proper divisors, and lower powers of $p$ will have fewer than three proper divisors. For example, $p^2$ has two proper divisors, and $p^5$has five proper divisors.

The integers between $2$ and $30$ of this form $n=p^3$ are $8$ and $27$, or two integers in total.

Therefore, there are $9$ multiplicatively perfect numbers between $2$ and $30$. $\square$

It's interesting that we can characterize all multiplicative perfect numbers so easily, but regular perfect numbers are so hard.

!!! info ""

    **Problem 111**

    The integer $144 = 2^4 \cdot 3^2$ is a perfect square because it can be written in the form $(2^2\times 3)\times(2^2 \times 3)$.

    The prime factorization of $45$ is $3^2 \times 5$. The integer $45$ is not a perfect square, but $45\times 5$ is a perfect square,\
    because $45\times 5 =3^2 \times 5^2 = (3 \times 5)\times(3 \times 5)$.

    Suppose that the product $5632\times v$ is a perfect square. If $v$ is a positive integer, what is the smallest possible\
    value of $v$?

In Problem 109, we talked about the relationship between perfect squares and prime factorizations. Let's explore this further.

## Thinking through the problem

What must be true about the prime factorization of a perfect square?

It must be the case that all of the exponents on the prime factors are even. Why is this?

Because we have to be able to divide the prime factors evenly into two equal piles.

## Narrated solution

Step one, find the prime factorization.

The prime factorization of $5632$ is $2^9\times11$.

How would we get this? I would divide out factors of $2$ until I couldn't anymore, and then analyze what was left to see if there were additional prime factors that needed dividing out.

Every perfect square has each of its prime factors occurring an even number of times.

We are asked for the smallest value of the positive integer $v$ so that $5632\times v$, or $2^9\times 11 \times v$ is a perfect square.

The prime factor $2$ occurs an odd number of times ($9$ times) in the factorization of $5632$.

Thus, at least one additional factor of $2$ is needed to make $2^9\times11\times v$ a perfect square.

The prime factor $11$ occurs only once.

Thus, at least one additional factor of $11$ is needed for $2^9\times11\times v$ to be a perfect square.

This means that $v$ needs to include at least one factor of $2$ and one factor of $11$.

Therefore, the smallest positive integer $v$ that makes the product $5632\times v$ a perfect square, is $2\times11$ or $22$. Checking this, we see that

$$
5632\times 22=2^9\times11\times 2\times 11=2^{10}\times11^2=(2^5\times 11)\times(2^5\times 11)
$$

Why is this $v$ the smallest?

$v$ must include at least one factor of $2$ and one factor of $11$. In theory, $v$ could include more factors, however $v=2\times 11 \times 5632$ is a perfect square. So $22$ is the smallest possible value of $v$. $\square$

!!! info ""

    **Problem 112**

    Determine the largest positive integer $n$ with $n \lt 500$ for which $6048(28^n)$ is a perfect cube (that is, it is equal to $m^3$ for some positive integer $m$).

If prime factors in perfect squares occur an even number of times, what must be true in the prime factorizations of perfect cubes? Can you find a pattern?

In solving this problem, our strategy will be to find conditions on $n$, ignoring the restriction $n\lt 500$, that makes a product a perfect cube and then apply $n\lt 500$.

## Narrated solution

We start by finding the prime factorization of $6048(28^n)$.

First, we see that $6048 = 8(756) = 8(4)(189) = 8(4)(7)(27) = 2^3(2^2)(7^1)(3^3) = 2^5 3^3 7^1$.

Since $28 = 2^2(7)$, then $6048(28^n) = 2^5 3^3 7^1(2^{2n} 7^n) = 2^{2n+5} 3^3 7^{n+1}$.

This is a perfect cube exactly when the exponent of each of the prime factors is a multiple of $3$. (This is a parallel with perfect squares.)

Since the exponent on the prime $3$ is a multiple of $3$, the problem is equivalent to asking for the largest positive integer $n$ less than $500$ for which each of $2n+5$ and $n+1$ is a multiple of $3$.

We'll now try to find the largest one less than $500$ by starting at $499$ and working backwards until we find one that works. This is working systematically.

If we don't find a value of $n$ quickly, then we might resort to a more theoretical approach.

| $n$ | $2n+5$ | $2n+5$ divisible by $3$? | $n+1$ | $n+1$ divisible by $3$? |
| --- | --- | --- | --- | --- |
| $499$ | $1003$ | No | $500$ | No |
| $498$ | $1001$ | No | $499$ | No |
| $497$ | $999$ | Yes | $498$ | Yes |

Thus, $n=497$ is the largest positive integer less than $500$ for which $6048(28^n)$ is a perfect cube. $\square$

!!! info ""

    **Problem 113**

    What is the tens digit of the smallest six-digit positive integer that is divisible by each of $10$, $11$, $12$, $13$, $14$, and $15$?

Let's now look at an easier problem (and then a harder problem) about common multiples, which is an idea directly connected to divisors.

## Strategy

Do you think that using tests for divisibility to determine even one such integer is a good idea?

Probably not. If there were only two factors that we were looking for, it might work. But with six, and not six easy ones, this will be hard.

Let's try a simpler problem. Find an integer that works, ignoring the six-digit condition, and then work from there.

## Narrated solution

Among the list $10$, $11$, $12$, $13$, $14$, and $15$, the integers $11$ and $13$ are prime.

Also, $10 = 2 \times 5$, $12 = 2\times 2 \times 3$, $14 = 2\times 7$, and $15 = 3 \times 5$.

For an integer $N$ to be divisible by each of these six integers, $N$ must include at least two factors of $2$ and one factor each of $3$, $5$, $7$, $11$, and $13$.

Note that $2^2 \times 3 \times 5 \times 7 \times 11 \times 13 = 60\,060$. This is in fact the least common multiple of $10$, $11$, $12$, $13$, $14$, and $15$.

To find the smallest six-digit positive integer that is divisible by these six integers, we can find the smallest six-digit positive integer that is a multiple of $60\,060$.

Note that $1 \times 60\,060 = 60\,060$, and $2 \times 60\,060 = 120\,120$.

Therefore, the smallest six-digit positive integer that is divisible by each of $10$, $11$, $12$, $13$, $14$, and $15$ is $120\,120$.

The tens digit of this number is $2$. $\square$

**Question:** How would the answer to this problem change if we were to remove the $15$ from the original list?

**Answer:** It wouldn't. This is because the least common multiple of $10$, $11$, $12$, $13$, $14$ already includes a factor of $3$ and one of $5$ and so is a multiple of $15$.

Removing a $14$ or adding a $16$ to the list does make a difference though as the union of the lists of prime factors will change.

The idea of the least common multiple is very important in the next problem.

!!! info ""

    **Problem 114**

    For each positive integer $n$, define $S(n)$ to be the smallest positive integer divisible by each of the positive integers $1,2,3,\ldots, n$. For example, $S(5)=60$. How many positive integers $n$ with $1\leq n\leq 100$ have $S(n)=S(n+4)$?

Here $S(n)$ is the least common multiple (lcm) of $1$ through $n$. Let's look briefly at the lcm and agree on what we did in the previous problem.

## Least common multiples

To calculate the least common multiple of a set of numbers, we

<!-- -->

1.  determine the prime factorization of each number in the set,
2.  determine the list of prime factors that occur in these prime factorizations,
3.  determine the highest power of each prime number from this list that occurs in the prime factorizations, and
4.  multiply these highest powers together.

This is not the only way, and in some cases not the most efficient way, of calculating lcms. But for our purposes, this works.

For example, to calculate $S(8)$, we determine the lcm of $1, 2, 3, 4, 5, 6, 7, 8$.

<!-- -->

1.  The prime factorizations of the numbers $2, 3, 4, 5, 6, 7, 8$ are $2, 3, 2^2, 5, 2\cdot 3, 7, 2^3$.
2.  The primes used in this list are $2, 3, 5, 7$.
3.  The highest powers are $2^3, 3^1, 5^1, 7^1$.
4.  Therefore, $S(8) = 2^3 \cdot 3^1 \cdot 5^1 \cdot 7^1$.

## Narrated solution

Let's do the theoretical work first, and then the calculations next.

### Theoretical work

For each positive integer $n$, $S(n)$ is defined to be the smallest positive integer divisible by each of $1,2,3,\ldots,n$.

In other words, $S(n)$ is the lcm of these numbers.

From the definition, $S(n+4)$ is the lcm of $1,2,3,\ldots,n,n+1,n+2,n+3,n+4$.

What does it mean for $S(n)$ to not be equal to $S(n+4)$? What must be true about the integers $n+1$, $n+2$, $n+3$, $n+4$? Well, $S(n) \neq S(n+4)$ if either

<!-- -->

i.  there are prime factors that occur in $n+1,n+2,n+3,n+4$ that don't occur in $1,2,3,\ldots,n$, or
ii. there is a higher power of a prime that occurs in the factorizations of one of $n+1,n+2,n+3,n+4$ that doesn't occur in any of $1,2,3,\ldots,n$.

For (i) to occur, consider a prime number $p$ that is a divisor of one of $n+1,n+2,n+3,n+4$ and none of $1,2,3,\ldots,n$.

This means that the smallest positive integer that has $p$ as a divisor is one of the integers $n+1,n+2,n+3,n+4$, which in fact means that this integer equals $p$. (The smallest multiple of a prime $p$, is $1 \times p$, or $p$ itself.)

Thus, for condition (i) to occur, at least one of $n+1,n+2,n+3,n+4$ is a prime number.

For condition (ii) to occur, consider a prime power $p^k$ (with $k\gt 1$) that is a divisor of one of $n+1$, $n+2,n+3,n+4$ and none of $1,2,3,\ldots,n$.

Using a similar argument to condition (i), at least one of the numbers $n+1,n+2,n+3,n+4$ must equal that prime power $p^k$.

Therefore, $S(n) \neq S(n+4)$ whenever at least one of $n+1,n+2,n+3,n+4$ is a prime number or a prime power. We've said "one of" throughout so far, but this really means at least one of.

Reversing this, in other words, $S(n) = S(n+4)$ whenever none of $n+1,n+2,n+3,n+4$ is a prime number or a prime power.

This is the theoretical work. Now, we do some hands on calculations.

### Calculations

We want to determine the positive integers $n$ with $1 \leq n \leq 100$ for which none of $n+1,n+2,n+3,n+4$ is a prime number or a prime power.

First, we list the prime numbers less than or equal to $104$, which are

$$
2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103
$$

We go up to $104$ since $n$ can be as large as $100$, and so $n+4$ can be as large as $104$.

Next, we list the prime powers with exponent at least $2$ less than or equal to $104$ , which are

$$
4,8,16,32,64,9,27,81,25,49
$$

There are five powers of $2$, three powers of $3$, one power of $5$, and one power of $7$ in this list. No primes larger than $7$ have a power less than $105$.

Therefore, we want to count the positive integers $n$ with $1 \leq n \leq 100$ for which none of $n+1,n+2,n+3,n+4$ appear in the combined list of prime numbers and prime powers:

$$
2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47,49,\\53,59,61,64,67,71,73,79,81,83,89,97,101,103
$$

How would you do this? Is there a way of changing this condition to make it easier to check.

For four consecutive integers not to occur in this list, we need a difference between adjacent numbers to be at least $5$.

The values of $n$ that satisfy this condition are $32,53,54,73,74,83,84,89,90,91,92$.

(For example, $54$ is a value of $n$ that works since none of $55,56,57,58$ appears in the list.)

Therefore, there are $11$ values of $n$ with $1 \leq n \leq 100$ for which $S(n)=S(n+4)$. $\square$

This ends our lesson (our very long lesson) on divisors and primes.

## Written solution

See the side navigation for a formal written solution to Problem 114.
