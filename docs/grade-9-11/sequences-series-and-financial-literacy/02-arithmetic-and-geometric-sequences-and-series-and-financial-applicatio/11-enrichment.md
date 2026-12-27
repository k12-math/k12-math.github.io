---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/45/157/assignments/1212"
course: "Sequences, Series, and Financial Literacy"
---

# Enrichment

## Exercises

1.  *This is Problem 4b from the 2017 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In an arithmetic sequence with $5$ terms, the sum of the squares of the first $3$ terms equals the sum of the squares of the last $2$ terms. If the first term is $5$, determine all possible values of the fifth term.

2.  *This is Problem 4b from the 1998 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The $n$<sup>th</sup> term of an arithmetic sequence is given by $t_n=555-7n$. If $S_n = t_1+t_2+\cdots + t_n$, determine the smallest value of $n$ for which $S_n \lt 0$.

3.  *This is Problem 5a from the 2003 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    In the series of odd numbers $1+3+5-7-9-11+13+15+17-19-21-23 \cdots$ the signs alternate every three terms, as shown. What is the sum of the first $300$ terms of the series?

4.  *This is Problem 5b from the 2010 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    A geometric sequence has $20$ terms. The sum of its first two terms is $40$. The sum of its first three terms is $76$. The sum of its first four terms is $130$. Determine how many of the terms in the sequence are integers.

5.  *This is Problem 6b from the 2016 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Determine all possible values for the area of a right-angled triangle with one side length equal to $60$ and with the property that its side lengths form an arithmetic sequence.

6.  *This is Problem 6b from the 2014 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The geometric sequence with $n$ terms $t_1, ~t_2, \ldots, ~t_{n-1}, ~t_n$has $t_1t_n=3$. Also, the product of all $n$ terms equals $59~049$ (that is, $t_1t_2t_3\cdot\cdot\cdot t_{n-1}t_n=59~049$). Determine the value of $n$.

7.  *This is Problem 6b from the 2008 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The numbers $a$, $b$, and $c$, in that order, form a three term arithmetic sequence and $a+b+c=60$.

    The numbers $a-2$, $b$, and $c+3$, in that order, form a three term geometric sequence.

    Determine all possible values of $a$, $b$, and $c$.

8.  *This is Problem 7b from the 2006 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Suppose that $a$, $b$, and $c$ are three consecutive terms in an arithmetic sequence. Prove that $a^2-bc$, $b^2-ac$, and $c^2-ab$ are also three consecutive terms in an arithmetic sequence.

9.  *This is Problem 8 from the 2011 [Euclid Contest](https://cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The Sieve of Sundaram uses the following infinite table of positive integers:

    $\begin{array} {ccccc} 4 & 7 & 10 & 13 & \cdots \\ 7 & 12 & 17 & 22 & \cdots \\ 10 & 17 & 24 & 31 & \cdots \\ 13 & 22 & 31 & 40 & \cdots \\ \vdots & \vdots & \vdots & \vdots & \ddots \end{array}$

    The numbers in each row in the table form an arithmetic sequence. The numbers in each column in the table form an arithmetic sequence. The first four entries in each of the first four rows and columns are shown.

    <!-- -->

    a.  Determine the number in the $50$<sup>th</sup> row and $40$<sup>th</sup> column.
    b.  Determine a formula for the number in the $R$<sup>th</sup> row and $C$<sup>th</sup> column.
    c.  Prove that if $N$ is an entry in the table, then $2N+1$ is composite.

??? success "Answers"

    1.  The fifth term is $-5$ or $7$.

    2.  The smallest value of $n$ is $158$.

    3.  The sum is $-900$.

    4.  There are $5$ integer terms.

    5.  The possible values are $2400$, $1350$, and $864$.

    6.  The value of $n$ is $20$.

    7.  The values are $a=27$, $b=20$, and $c=13$ or $a=18$, $b=20$, and $c=22$.

    8.  See the solutions for the proof.

    9.  <!-- -->

        a.  The number in the $50$<sup>th</sup> row and the $40$<sup>th</sup> column is $4090$.
        b.  The number in the $R$<sup>th</sup> row and the $C$<sup>th</sup> column $2RC+R+C$.
        c.  See the solutions for the proof.

??? success "Solutions"

    1.  Let the common difference in this arithmetic sequence be $d$.

        Since the first term in the sequence is $5$, then the $5$ terms are $5,~5+d,~5+2d,~5+3d,~5+4d$.

        From the given information,

        $5^2+(5+d)^2+(5+2d)^2=(5+3d)^2+(5+4d)^2$

        Manipulating, we obtain the following equivalent equations:

        $$
        \begin{align*} 5^2 + (5+d)^2 + (5+2d)^2 & = (5+3d)^2 + (5+4d)^2 \\[5px] 25 + (25+10d+d^2) + (25+20d+4d^2) & = (25+30d+9d^2) + (25+40d+16d^2) \\[5px] 75+30d+5d^2 & = 50 + 70d + 25d^2 \\[5px] 0 & = 20d^2 + 40d - 25 \\[5px] 0 & = 4d^2 + 8d - 5 \\[5px] 0 & = (2d+5)(2d-1) \end{align*}
        $$

        Therefore, $d=-\dfrac52$ or $d=\dfrac12$.

        These give possible fifth terms of $5+4d=5+4 \left(-\dfrac52 \right)= -5$ and $5+4d=5+4 \left(\dfrac12 \right)= 7$.

        We note that, for these two values of $d$, the sequences are

        <!-- -->

        -   $5,~\dfrac52,~0,-\dfrac52,~-5$ and
        -   $5,~\dfrac{11}{2},~6,~\dfrac{13}{2},~7$.

    2.  **Approach 1**

        This is an arithmetic sequence in which $a=548$ and $d=-7$.

        Therefore,

        $S_n=\dfrac{n}{2} [2(548)+(n-1)(-7)]=\dfrac{n}{2}[-7n+1103]$

        We now want $\dfrac{n}{2}(-7n+1103) \lt 0$.

        Since $n \gt 0$, then $\dfrac{n}{2}(-7n+1103) \lt 0$ has the same solution as $-7n+1103 \lt 0$, so that $n \gt \dfrac{1103}{7}$ or $n \gt 157 \dfrac47$.

        Therefore, the smallest value of $n$ is $158$.

        **Approach 2**

        For this series, we want

        $t_1+t_2+t_3+\cdots+t_n \lt 0$ (or: $\displaystyle\sum\limits_{k=1}^n t_k \lt 0$)

        Since the general term is $t_n=555-7n$, then we want

        $(555-7(1))+(555-7(2)) + (555-7(3)) + \cdots + (555-7n) \lt 0$ (or: $\displaystyle\sum\limits_{k=1}^n (555-7k) \lt 0$)

        We can solve this inequality:

        $$
        \begin{align*} (555-7(1))+(555-7(2)) + (555-7(3)) + \cdots + (555-7n) & \lt 0\\[5px] 555n -7(1+2+3+\cdots+n) & \lt 0\\[5px] 555n -7\left(\dfrac{n(n+1)}{2}\right) & \lt 0\\[5px] 1110n-7n^2-7n & \lt 0\\[5px] 7n^2-1103n &\gt 0\\[5px] n (7n-1103) & \gt 0 \end{align*}
        $$

        Since $n \gt 0$, then $7n-1103 \gt 0$ so that $n \gt \dfrac{1103}{7}$.

        The smallest value of $n$ is $158$.

        **Approach 3**

        We generate the series as the sum of the terms of the sequence of terms up to and including the term that is $-551$:

        $548,~541,~534,\ldots,~2,-5,\ldots,-544,-551$

        We can determine the number of terms:

        $$
        \begin{align*} t_n &= 548 + (n-1) (-7)\\ -551 &= 548 -7(n-1)\\ -1099 &= -7(n-1)\\ n-1 &= 157\\ n &= 158 \end{align*}
        $$

        If we pair the terms from front to back, the sum of each pair is $-3$.

        Including all the pairs $548-551, ~541-544$, and so on, there would be $\dfrac{158}{2}=79$ pairs which give a sum of $79(-3)=-237$.

        If the last term, $-551$, were omitted we would have a positive sum.

        Therefore, we need all $79$ pairs or $158$ terms.

    3.  Since the signs alternate every three terms, it makes sense to look at the terms in groups of $6$.

        The sum of the first $6$ terms is $1+3+5-7-9-11=-18$.

        The sum of the next $6$ terms is $13+15+17-19-21-23=-18$.

        In fact, the sum of each group of $6$ terms will be the same, since in each group, $12$ has been added to the numerical value of each term when compared to the previous group of $6$, so overall $12$ has been added three times and subtracted three times.

        Since we are looking for the sum of the first $300$ terms, then we are looking at $50$ groups of $6$ terms, so the sum must be $50(-18)=-900$.

    4.  **Approach 1**

        Since the sum of the first two terms is $40$ and the sum of the first three terms is $76$, then the third term is $76-40=36$.

        Since the sum of the first three terms is $76$ and the sum of the first four terms is $130$, then the fourth term is $130-76=54$.

        Since the third term is $36$ and the fourth term is $54$, then the common ratio in the geometric sequence is $\dfrac{54}{36} = \dfrac{3}{2}$.

        Therefore, the fifth term is $54\cdot\dfrac{3}{2}=81$ and the sixth term is $81\cdot\dfrac{3}{2}=\dfrac{243}{2}$.

        Also, the second term is $36 \div \dfrac{3}{2} = 36\cdot\dfrac{2}{3}=24$ and the first term is $24\div\dfrac{3}{2} = 24 \cdot\dfrac{2}{3}=16$.

        Thus, the first six terms of the sequence are $16$, $24$, $36$, $54$, $81$, $\dfrac{243}{2}$.

        Since the first term equals $2^4$ and the common ratio is $\dfrac{3}{2}$, then the $n$<sup>th</sup> term in the sequence is

        $2^4\left(\dfrac{3}{2}\right)^{n-1} = \dfrac{3^{n-1}}{2^{n-5}}$

        When $n \geq 6$, this is a fraction whose numerator is odd and whose denominator is even, and so, when $n \geq 6$, the $n$<sup>th</sup> term is not an integer. (An odd integer is never divisible by an even integer.)

        Therefore, there will be $5$ integers in the sequence.

        **Approach 2**

        Suppose that $a$ is the first term and $r$ is the common ratio between consecutive terms (so that $ar$ is the second term, $ar^2$ is the third term, and so on).

        From the given information,

        <!-- -->

        -   $a + ar = 40$,
        -   $a+ar+ar^2 = 76$, and
        -   $a+ar+ar^2+ar^3 = 130$.

        Subtracting the first equation from the second, we obtain $ar^2 = 36$.

        Subtracting the second equation from the third, we obtain $ar^3 = 54$.

        Since $ar^3=54$ and $ar^2=36$, then $r = \dfrac{ar^3}{ar^2}=\dfrac{54}{36}=\dfrac{3}{2}$.

        Since $ar^2 = 36$ and $r = \dfrac{3}{2}$, then $a\left(\dfrac{3}{2}\right)^2 = 36$ or $\dfrac{9}{4}a = 36$ or $a = \dfrac{4}{9} \cdot 36 = 16$.

        Since $a = 16$ and $r = \dfrac{3}{2}$, then the first six terms of the sequence are $16$, $24$, $36$, $54$, $81$, $\dfrac{243}{2}$.

        Since the first term equals $2^4$ and the common ratio is $\dfrac{3}{2}$, then the $n$<sup>th</sup> term in the sequence is

        $2^4\left(\dfrac{3}{2}\right)^{n-1} = \dfrac{3^{n-1}}{2^{n-5}}$

        When $n \geq 6$, this is a fraction whose numerator is odd and whose denominator is even, and so, when $n \geq 6$, the $n$<sup>th</sup> term is not an integer. (An odd integer is never divisible by an even integer.)

        Therefore, there will be $5$ integers in the sequence.

    5.  **Approach 1**

        Since the three side lengths of a right-angled triangle form an arithmetic sequence and must include $60$, then the three side lengths are

        <!-- -->

        -   $60,~ 60+d,~ 60+2d$ or
        -   $60-d,~60,~60+d$ or
        -   $60-2d,~60-d,~60$,

        for some $d \geq 0$.

        For a triangle with sides of length $60, ~60+d,~ 60+2d$ to be right-angled, by the Pythagorean Theorem, the following equivalent equations must be true:

        $$
        \begin{align*} 60^2 + (60+d)^2 & = (60+2d)^2 \\ 3600 + 3600 + 120d + d^2 & = 3600 + 240d + 4d^2 \\ 0 & = 3d^2 + 120d - 3600 \\ 0 & = d^2 + 40d - 1200 \\ 0 & = (d+60)(d-20) \end{align*}
        $$

        (Note that, since $d \geq 0$, then $60+2d$ must be the hypotenuse of the triangle.)

        Since $d\geq0$, then $d=20$, which gives the triangle with side lengths $60,80,100$.

        The longest side length is the hypotenuse and the shorter two sides meet at right angles, giving an area of $\dfrac{1}{2}(60)(80)=2400$.

        For a triangle with sides of length $60-d, 60, 60+d$ to be right-angled, by the Pythagorean Theorem, the following equivalent equations must be true:

        $$
        \begin{align*} (60-d)^2 + 60^2 & = (60+d)^2 \\ 3600 -120d + d^2 + 3600 & = 3600 + 120d + d^2 \\ 3600 & = 240d \\ d & = 15 \end{align*}
        $$

        Since $d\geq0$, then $d=15$ is admissible, which gives the triangle with side lengths $45,60,75$.

        Using a similar analysis, the area of this triangle is $\dfrac{1}{2}(45)(60)=1350$.

        For a triangle with sides of length $60-2d, 60-d, 60$ to be right-angled, by the Pythagorean Theorem, the following equivalent equations must be true:

        $$
        \begin{align*} (60-2d)^2 + (60-d)^2 & = 60^2 \\ 3600 -240d + 4d^2 + 3600 - 120d + d^2 & = 3600 \\ 5d^2 - 360d + 3600 & = 0 \\ d^2 - 72d + 720 & = 0\\ (d-60)(d-12) & = 0 \end{align*}
        $$

        Since $d\geq0$, then $d=60$ or $d=12$, which give possible side lengths of $-60,0,60$ (which do not form a triangle) and $36,48,60$ (which do form a triangle).

        Using a similar analysis, the area of this triangle is $\dfrac{1}{2}(36)(48) = 864$.

        Therefore, the possible values for the area of such a triangle are $2400$, $1350$, and $864$.

        **Approach 2**

        Suppose that a triangle has side lengths in arithmetic sequence.

        Then the side lengths can be written as $a-d, a, a+d$ for some $a\gt 0$ and $d \geq 0$.

        Note that $a-d \leq a \leq a+d$.

        For such a triangle to be right-angled, by the Pythagorean Theorem, the following equivalent equations are true:

        $$
        \begin{align*} (a-d)^2 + a^2 & = (a+d)^2 \\ a^2 - 2ad + d^2 + a^2 & = a^2 + 2ad + d^2 \\ a^2 & = 4ad \end{align*}
        $$

        Since $a\gt0$, then $a=4d$, and so the side lengths of the triangle are $a-d=3d$, $a=4d$, and $a+d=5d$ for some $d \geq 0$.

        (Note that such triangles are all similar to the $3$-$4$-$5$ triangle.)

        If such a triangle has $60$ as a side length, then there are three possibilities:

        <!-- -->

        i.  $3d=60$: This gives $d=20$ and side lengths $60,80,100$.

            Since the triangle is right-angled and its hypotenuse has length $100$, then its area will equal $\dfrac{1}{2}(60)(80) = 2400$.

        ii. $4d=60$: This gives $d=15$ and side lengths $45,60,75$.

            In a similar way to case i), its area will equal $\dfrac{1}{2}(45)(60) = 1350$.

        iii. $5d=60$: This gives $d=12$ and side lengths $36,48,60$.

            In a similar way to case i), its area will equal $\dfrac{1}{2}(36)(48) = 864$.

        Therefore, the possible values for the area of such a triangle are $2400$, $1350$, and $864$.

    6.  Suppose that the first term in the geometric sequence is $t_1 = a$ and the common ratio in the sequence is $r$.

        Then the sequence, which has $n$ terms, is $a, ~ar, ~ar^2, ~ar^3, \ldots, ~ar^{n-1}$.

        In general, the $k$<sup>th</sup> term is $t_k = ar^{k-1}$; in particular, the $n$<sup>th</sup> term is $t_n = ar^{n-1}$.

        Since $t_1t_n = 3$, then $a \cdot ar^{n-1} = 3$ or $a^2 r^{n-1} = 3$.

        Since $t_1t_2t_3\cdots t_{n-1}t_n = 59~049$, then

        $$
        \begin{align*} (a)(ar)\cdots (ar^{n-2})(ar^{n-1}) & = 59~049 \\[5px] a^n r r^2 \cdots r^{n-2} r^{n-1} & = 59~049 & \text{(since there are } n \text{ factors of } a \text{ on the left side)} \\[5px] a^n r^{1+2+\cdots+(n-2)+(n-1)} & = 59~049 \\[5px] a^n r^{\frac{1}{2}(n-1)(n)} & = 59~049 \end{align*}
        $$

        since $1+2+\cdots+(n-2)+(n-1) = \dfrac{1}{2}(n-1)(n)$.

        Since $a^2 r^{n-1} = 3$, then $(a^2 r^{n-1})^n = 3^n$ or $a^{2n} r^{(n-1)(n)} = 3^n$.

        Since $a^n r^{\frac{1}{2}(n-1)(n)} = 59~049$, then $\left(a^n r^{\frac{1}{2}(n-1)(n)}\right)^2 = 59~049^2$ or $a^{2n} r^{(n-1)(n)} = 59~049^2$.

        Since the left sides of these equations are the same, then $3^n = 59~049^2$.

        Now

        $$
        59~049 = 3(19~683) = 3^2(6561) = 3^3(2187) = 3^4(729) = 3^5(243) = 3^6(81) = 3^6 3^4 = 3^{10}
        $$

        Since $59~049 = 3^{10}$, then $59~049^2 = 3^{20}$ and so $3^n = 3^{20}$, which gives $n=20$.

    7.  **Approach 1**

        Since $a$, $b$, $c$ form an arithmetic sequence, then we can write $a=b-d$ and $c=b+d$ for some real number $d$.

        Since $a+b+c=60$, then $(b-d)+b+(b+d)=60$ or $3b=60$ or $b=20$.

        Therefore, we can write $a,~b,~c$ as $20-d, ~20, ~20+d$.

        (We could have written $a,~b,~c$ instead as $a,~a+d,~a+2d$ and arrived at the same result.)

        Thus, $a-2=20-d-2=18-d$ and $c+3=20+d+3=23+d$, so we can write $a-2,~b,~c+3$ as $18-d,~20,~23+d$.

        Since these three numbers form a geometric sequence, then

        $$
        \begin{align*} \frac{20}{18-d} & = \frac{23+d}{20} \\ 20^2 & = (23+d)(18-d) \\ 400 & = -d^2-5d+414 \\ d^2 + 5d - 14 & = 0 \\ (d+7)(d-2) & = 0 \end{align*}
        $$

        Therefore, $d=-7$ or $d=2$.

        <!-- -->

        -   If $d=-7$, then $a=27$, $b=20$, and $c=13$.
        -   If $d=2$, then $a=18$, $b=20$, and $c=22$.

        (We can check that, in each case, $a-2, ~b, ~c+3$ is a geometric sequence.)

        **Approach 2**

        Since $a$, $b$, $c$ form an arithmetic sequence, then $c-b=b-a$ or $a+c=2b$.

        Since $a+b+c=60$, then $2b+b=60$ or $3b=60$ or $b=20$.

        Thus, $a+c=40$, so $a=40-c$.

        Therefore, we can write $a,~b,~c$ as $40-c, ~20, ~c$.

        Also, $a-2=40-c-2=38-c$, so we can write $a-2,~b,~c+3$ as $38-c,~20,~c+3$.

        Since these three numbers form a geometric sequence, then

        $$
        \begin{align*} \dfrac{20}{38-c} & = \dfrac{c+3}{20} \\ 20^2 & = (38-c)(c+3) \\ 400 & = -c^2+35c+114 \\ c^2 - 35d + 286 & = 0 \\ (c-13)(c-22) & = 0 \end{align*}
        $$

        Therefore, $c=13$ or $c=22$.

        <!-- -->

        -   If $c=13$, then $a=27$, so $a=27$, $b=20$, and $c=13$.
        -   If $c=22$, then $a=18$, so $a=18$, $b=20$, and $c=22$.

        (We can check that, in each case, $a-2, ~b, ~c+3$ is a geometric sequence.)

    8.  **Approach 1**

        Since $a$, $b$, and $c$ are consecutive terms in an arithmetic sequence, then $b=a+d$ and $c=a+2d$ for some number $d$.

        Therefore,

        $$
        \begin{align*} a^2-bc & = a^2 - (a+d)(a+2d)=a^2-a^2-3ad-2d^2 = -3ad-2d^2 \\[5px] b^2-ac & = (a+d)^2 - a(a+2d)=a^2+2ad+d^2-a^2-2ad = d^2\\[5px] c^2-ab & = (a+2d)^2 - a(a+d)=a^2+4ad+4d^2-a^2-ad = 3ad+4d^2 \end{align*}
        $$

        Thus,

        $$
        (b^2-ac)-(a^2-bc)=d^2-(-3ad-2d^2)=3d^2+3ad
        $$

        and

        $(c^2-ab)-(b^2-ac) = (3ad+4d^2)-d^2 = 3d^2 + 3ad$

        Therefore, $(b^2-ac)-(a^2-bc) = (c^2-ab)-(b^2-ac)$, so the sequence $a^2-bc, ~b^2-ac, ~c^2-ab$ is arithmetic.

        **Approach 2**

        Since $a$, $b$. and $c$ are consecutive terms in an arithmetic sequence, then $a=b-d$ and $c=b+d$ for some number $d$.

        Therefore,

        $$
        \begin{align*} a^2-bc & = (b-d)^2 - b(b+d)=b^2-2bd+d^2-b^2-bd = -3bd+d^2 \\[5px] b^2-ac & = b^2 - (b-d)(b+d)=b^2-b^2+d^2 = d^2\\[5px] c^2-ab & = (b+d)^2 - (b-d)b=b^2+2bd+d^2-b^2+bd = 3bd+d^2 \end{align*}
        $$

        Thus,

        $$
        (b^2-ac)-(a^2-bc)=d^2 - (-3bd+d^2)=3bd
        $$

        and

        $(c^2-ab)-(b^2-ac) = (3bd+d^2)-d^2 = 3bd$

        Therefore, $(b^2-ac)-(a^2-bc) = (c^2-ab)-(b^2-ac)$, so the sequence $a^2-bc, ~b^2-ac, ~c^2-ab$ is arithmetic.

        **Approach 3**

        To show that $a^2-bc$, $b^2-ac$ and $c^2-ab$ form an arithmetic sequence, we can show that

        $(c^2-ab)+(a^2-bc) = 2(b^2-ac)$

        Since $a$, $b$, and $c$ form an arithmetic sequence, then $a+c=2b$.

        Now

        $$
        \begin{align*} (c^2-ab)+(a^2-bc) & = c^2+a^2-b(a+c)\\ & = c^2+a^2+2ac-b(a+c)-2ac\\ & = (c+a)^2-b(a+c)-2ac\\ & = (c+a)(a+c-b)-2ac\\ & = 2b(2b-b)-2ac\\ & = 2b^2-2ac\\ & = 2(b^2-ac) \end{align*}
        $$

        as required.

    9.  <!-- -->

        a.  First, we determine the first entry in the $50$<sup>th</sup> row.

            Since the first column is an arithmetic sequence with common difference $3$, then the $50$<sup>th</sup> entry in the first column (the first entry in the $50$<sup>th</sup> row) is $4+49(3)=4+147=151$.

            Second, we determine the common difference in the $50$<sup>th</sup> row by determining the second entry in the $50$<sup>th</sup> row.

            Since the second column is an arithmetic sequence with common difference $5$, then the $50$<sup>th</sup> entry in the second column (that is, the second entry in the $50$<sup>th</sup> row) is $7+49(5)$ or $7+245=252$.

            Therefore, the common difference in the $50$<sup>th</sup> row must be $252-151=101$.

            Thus, the $40$<sup>th</sup> entry in the $50$<sup>th</sup> row (that is, the number in the $50$<sup>th</sup> row and the $40$<sup>th</sup> column) is $151+39(101)=151+3939=4090$.

        b.  We follow the same procedure as in part a).

            First, we determine the first entry in the $R$<sup>th</sup> row.

            Since the first column is an arithmetic sequence with common difference $3$, then the $R$<sup>th</sup> entry in the first column (that is, the first entry in the $R$<sup>th</sup> row) is $4+(R-1)(3)$ or $4+3R-3=3R+1$.

            Second, we determine the common difference in the $R$<sup>th</sup> row by determining the second entry in the $R$<sup>th</sup> row.

            Since the second column is an arithmetic sequence with common difference $5$, then the $R$<sup>th</sup> entry in the second column (that is, the second entry in the $R$<sup>th</sup> row) is $7+(R-1)(5)$ or $7+5R-5=5R+2$.

            Therefore, the common difference in the $R$<sup>th</sup> row must be $(5R+2)-(3R+1)=2R+1$.

            Thus, the $C$<sup>th</sup> entry in the $R$<sup>th</sup> row (that is, the number in the $R$<sup>th</sup> row and the $C$<sup>th</sup> column) is

            $$
            3R+1 + (C-1)(2R+1) = 3R+1 + 2RC+C-2R-1 = 2RC + R + C
            $$

        c.  Suppose that $N$ is an entry in the table, say in the $R$<sup>th</sup> row and $C$<sup>th</sup> column.

            From part b), then $N=2RC+R+C$ and so $2N+1 = 4RC+2R+2C+1$.

            Now $4RC+2R+2C+1 = 2R(2C+1)+2C+1 = (2R+1)(2C+1)$.

            Since $R$ and $C$ are integers with $R \geq 1$ and $C \geq 1$, then $2R+1$ and $2C+1$ are each integers that are at least $3$.

            Therefore, $2N+1=(2R+1)(2C+1)$ must be composite, since it is the product of two integers that are each greater than $1$.
