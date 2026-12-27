---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/41/135/assignments/1097"
course: "Number Sense and Algebraic Expressions"
---

# Enrichment

## Exercises

1.  *This is Problem 8 from the 2015 [Fermat Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    If $3^x5^y=225$, determine the value of $x+y$.

2.  Find the GCF and LCM of two numbers written as $m^3n^2pq$ and $mn^3qr$, where $m,n,p,q,r$ are prime.

3.  *This is Problem 20 from the 2017 [Fermat Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#fgh).*

    If $m$ and $n$ are positive integers with $n\gt1$ such that $m^n=2^{25}\times3^{40}$, determine the value of $m+n$.

4.  Find the value of positive integers $n$ and $y$ such that $4^{20}\times5^{30}=2^n\times10^y$.

5.  $7n$ is the square of a number and $784np$ is the cube of a number, where $n$ and $p$ are positive integers. What is the smallest value of $n+p$?

6.  Determine the smallest positive integer $k$ such that $2160k$ has both a square root and a cube root that are both integers.

7.  For every positive integer $n$, $n!$ (read "n factorial") represents the product of the first $n$ positive integers.

    For example,

    $\begin{aligned} 8!&=8\times7\times6\times5\times4\times3\times2\times1\\ &=(2\times2\times2)\times7\times(2\times3)\times5\times(2\times2)\times3\times2\times1\\ &=2^7\times3^2\times5\times7 \end{aligned}$

    Determine the value of $n$ for which $n!=2^{25}\times3^{13}\times5^6\times7^4\times11^2\times13^2\times17\times19\times23$.

??? success "Answers"

    1.  $x+y=4$

    2.  $\text{GCF}(m^3n^2pq,~mn^3qr)=mn^2q$

        $\text{LCM}(m^3n^2pq,~mn^3qr)=m^3n^3pqr$

    3.  $209~957$

    4.  $n=10$ and $y=30$

    5.  $n+p=11$

    6.  $k=2^2\times3^3\times5^5=337~500$

    7.  $n=28$

??? success "Solutions"

    1.  Since $15^2=225$ and $15=3\times5$, then $225=15^2=(3\times5)^2=3^2\times5^2$.

        Therefore, $x=2$ and $y=2$, so $x+y=4$.

    2.  Write $m^3n^2pq$ and $mn^3qr$ in expanded form:

        <!-- -->

        -   $m^3n^2pq=m\times m\times m\times n\times n\times p\times q$
        -   $mn^3qr=m\times n\times n\times n\times q\times r$

        Therefore,

        <!-- -->

        -   $\text{GCF}(m^3n^2pq,~mn^3qr)=m\times n\times n\times q=mn^2q$ and
        -   $\begin{aligned}\text{LCM}(m^3n^2pq,~mn^3qr)&=m\times m\times m\times n\times n\times n\times p\times q\times r \\ &=m^3n^3pqr \end{aligned}$.

    3.  Since $m$ and $n$ are positive integers with $n\gt1$ and $m^n=2^{25}\times3^{40}$, then $2$ and $3$ are prime factors of $m$ (since they are prime factors of $m^n$) and must be the only prime factors of $m$ (since if there were other prime factors of $m$, then there would be other prime factors of $m^n$ ).

        Therefore, $m=2^a\times3^b$ for some positive integers $a$ and $b$ and so $m^n=\big(2^a\times3^b\big)^n=2^{an}\times3^{bn}$.

        Since $m^n=2^{25}\times3^{40}$, then we must have $an=25$ and $bn=40$.

        Since $a$, $b$, and $n$ are positive integers, then $n$ is a common divisor of $25$ and $40$.

        Since $n\gt1$, then $n=5$, which means that $a=5$ and $b=8$.

        In this case, $m=2^5\times3^8=32\times6561=209~952$, which gives $m+n=209~952+5=209~957$.

    4.  Since $10=2\times5$, then $10^y=\big(2\times5\big)^y=2^y\times5^y$. The right side of the equation can be written as $2^n\times10^y=2^n\times2^y\times5^y=2^{n+y}\times5^y$.

        Since $4=2^2$, then $4^{20}=(2^2)^{20}=2^{40}$ and the original equation becomes $2^{40}\times5^{30}=2^{n+y}\times5^y$.

        We can see that $y=30$ and $n+y=40$, so $n=10$.

    5.  Since $7n$ is the square of a number, this means that the base of $7$ must have an exponent that is even (divisible by $2$). The smallest positive integer $n$ that makes this true is $n=7$, then $7\times7=7^2$.

        Since $784=2^4\times7^2$, we can write $784np$ as follows: $784np=2^4\times7^2\times7\times p=2^4\times7^3\times p$.

        We are told that $784np$ is the cube of a number, so the exponents of the base must be divisible by $3$.

        The base of $7$ has an exponent of $3$, which is divisible by $3$.

        The base of $2$ has an exponent of $4$, which is not divisible by $3$. The smallest positive integer $p$ that will make $784np$ the cube of a number occurs if $p=2^2$.

        Then $784np=2^4\times7^3\times 2^2=2^6\times7^3$, which is the cube of a number since both exponents are divisible by $3$.

        Therefore, $n=7$ and $p=4$, so $n+p=11$.

    6.  In order to have a square root, the exponents must be divisible by $2$ and to have a cube root the exponents must be divisible by $3$.

        To have both a square root and a cube root, the exponents must be divisible by both $2$ and $3$ so the exponents must be divisible by $6$.

        Begin by writing $2160k$ as a product of primes. $2160k=2^4\times3^3\times5\times k$. We can see that none of the exponents are divisible by $6$. The integer $k$ must contain $2^2$, $3^3$, and $5^5$ in order for the exponents to be divisible by $6$. Then $k=2^2\times3^3\times5^5$ and $2160k=2^4\times3^3\times5\times2^2\times3^3\times5^5=2^6\times3^6\times5^6$, which has both a square root and a cube root.

        Therefore, $k=2^2\times3^3\times5^5=337~500$.

    7.  In the example, we were given $8!=2^7\times3^2\times5\times7$. If we were given $n!=2^7\times3^2\times5\times7$, the largest prime factor in the expansion is $7$, which means that $n\ge7$. We can see from the example that $n=8$.

        Given $n!=2^{25}\times3^{13}\times5^6\times7^4\times11^2\times13^2\times17\times19\times23$, we can assume that $n\ge23$ and that $n$ will have

        <!-- -->

        -   $25$ factors of $2$,
        -   $13$ factors of $3$,
        -   $6$ factors of $5$, and so on.

        Because of the $7^4$, there must be four factors of $7$ in the factorial (which would occur in $7,~14,~21,~28$). So $n$ is at least $28$. And then since $29$ is prime, and not in the list of factors, the answer must be $n=28$.

        **Check**

        $\begin{aligned} 28!&=28\times27\times26\times25\times24\times\cdots\times3\times2\times1\\[5px] &=(2^2\times7)\times(3^3)\times(2\times13)\times(5^2)\times(2^3\times3)\times23\times(2\times11)\times\\[2px] & \hspace{60px} (3\times7)\times(2^2\times5)\times19 \times(2\times3^2)\times 17\times(2^4)\times(3\times5) \times\\[2px] &\hspace{60px} (2\times7)\times13\times(2^2\times3)\times11\times (2\times5)\times(3^2)\times(2^3)\times \\[2px] &\hspace{60px} 7 \times(2\times3)\times5\times(2^2)\times3\times2\times1\\[5px] &=2^{25}\times3^{13}\times5^6\times7^4\times11^2\times13^2\times17\times19\times23 \end{aligned}$
