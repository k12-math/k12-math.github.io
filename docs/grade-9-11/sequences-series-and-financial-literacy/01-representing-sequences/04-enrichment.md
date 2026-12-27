---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/45/156/assignments/1204"
course: "Sequences, Series, and Financial Literacy"
---

# Enrichment

## Exercises

1.  *This is Problem 3a from the 2007 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The first term of a sequence is $2007$*.* Each term, starting with the second, is the sum of the cubes of the digits of the previous term. What is the $2007$<sup>th</sup> term?

2.  Consider the type of sequence known as a **Hailstone sequence**.

    The first term in the sequence, $t_1$, can be any positive whole number.

    The rest of the terms in the sequence are generated as follows (based on the preceding term):

    <!-- -->

    -   If $t_n=1$, the sequence ends.
    -   If $t_n$ is even, the next term in the sequence is $t_{n+1}=\dfrac {t_n}2$.
    -   If $t_n$ is odd, the next term in the sequence is $t_{n+1}=3t_n+1$.

    <!-- -->

    a.  Generate the Hailstone sequence that begins with $t_1=12$.
    b.  Generate the Hailstone sequence that begins with $t_1=113$.
    c.  Generate the shortest Hailstone sequence that begins with an odd number (other than $1$).

3.  *This is Problem B2 from the 2011 [Canadian Intermediate Mathematics Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    A pattern of figures is shown below. Figure 1 is a regular pentagon with side length $1$. Figure 2 is a regular pentagon of side length $2$ drawn around Figure 1 so that the two shapes share the top vertex, $T$, and the sides on either side of $T$ overlap.

    **Figure 1 — Ink length: 5**

    ![At the top of the pentagon, the point T is labelled.](../../../assets/cemc/sequences-series-and-financial-literacy/ff9480cc-Q3-1.svg)

    **Figure 2 — Ink length: 13**

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/99b7cadf-Q3-2.svg)

    **Figure 3 — Ink length: 24**

    ![Following the pattern, a third larger pentagon is added to Figure 2 so that the top meets at the vertex T.](../../../assets/cemc/sequences-series-and-financial-literacy/f708f2fa-Q3-3.svg)

    The pattern continues so that for each $n \gt 1$, Figure $n$ is a regular pentagon of side length $n$ drawn around the previous figure so that the two shapes share the top vertex, $T$, and the sides on either side $T$ overlap.

    The *ink length* of each figure is the sum of the lengths of all of the line segments in the figure.

    <!-- -->

    a.  Determine the ink length of Figure 4.
    b.  Determine the difference between the ink length of Figure 9 and the ink length of Figure 8.
    c.  Determine the ink length of Figure 100.

4.  *This is Problem B2 from the 2016 [Canadian Intermediate Mathematics Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    In the list of positive integers $1,~3,~9,~4,~11$, the positive differences between each pair of adjacent integers in the list are $3-1=2$, $9-3=6$, $9-4=5$, and $11-4=7$. In this example, the smallest positive difference between any two adjacent integers in the list is $2$.

    <!-- -->

    a.  Arrange the integers $1,~2,~3,~4,~5$ so that the smallest positive difference between any two adjacent integers is $2$.

    b.  Suppose that the twenty integers $1,~2,~3,\ldots,18,~19,~20$ are arranged so that the smallest positive difference between any two adjacent integers is $N$.

        <!-- -->

        i.  Explain why $N$ cannot be $11$ or larger.
        ii. Find an arrangement with $N=10$. Note: Parts i) and ii) together prove that the maximum possible value of $N$ is $10$.

    c.  Suppose that the twenty-seven integers $1,~2,~3,\ldots,25,~26,~27$ are arranged so that the smallest positive difference between any two adjacent integers is $N$. What is the maximum possible value of $N$? Prove that your answer is correct.

5.  *This is Problem A5 from the 2014 [Canadian Intermediate Mathematics Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#csimc).*

    Scott stacks golf balls to make a pyramid. The first layer, or base, of the pyramid is a square of golf balls and rests on a flat table. Each golf ball, above the first layer, rests in a pocket formed by four golf balls in the layer below (as shown in Figure 1). Each layer, including the first layer, is completely filled. For example, golf balls can be stacked into a pyramid with $3$ levels, as shown in Figure 2. The four triangular faces of the pyramid in Figure 2 include a total of exactly $13$ different golf balls. Scott makes a pyramid in which the four triangular faces include a total of exactly $145$ different golf balls. How many layers does this pyramid have?

    **Figure 1**

    ![4 balls on the bottom first layer and 1 ball on the second layer.](../../../assets/cemc/sequences-series-and-financial-literacy/ec212c13-Q5-1.png)

    **Figure 2**

    ![9 balls on the bottom first layer, 4 balls on the second layer, and 1 ball on the third layer.](../../../assets/cemc/sequences-series-and-financial-literacy/44a85b4b-Q5-2.png)

6.  *This is Problem 7a from the 2006 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    The sequence $2, ~5, ~10, ~50, ~500, \ldots$ is formed so that each term after the second is the product of the two previous terms. The $15$<sup>th</sup> term ends with exactly $k$ zeros. What is the value of $k$?

??? success "Answers"

    1.  $153$

    2.  <!-- -->

        a.  $12,~6,~3,~10,~5,~16,~8,~4,~2,~1$
        b.  $113, ~340, ~170, ~85, ~256, ~128, ~64, ~32, ~16, ~8, ~4, ~2, ~1$
        c.  $5, ~16, ~8, ~4, ~2, ~1$

    3.  <!-- -->

        a.  $38$
        b.  $29$
        c.  $15~350$

    4.  <!-- -->

        a.  Answers may vary; for instance, one way of arranging these integers is $1,~3,~5,~2,~4$.

        b.  <!-- -->

            i.  See the solutions for the explanation.
            ii. $10,~ 20,~ 9,~ 19,~ 8,~ 18,~ 7, ~17, ~6, ~16,~ 5, ~15,~ 4, ~14, ~3, ~13,~2, ~12,~ 1,~ 11$

        c.  The maximum possible value of $N$ is $13$; see the solutions for the proof.

    5.  $9$

    6.  $233$

??? success "Solutions"

    1.  From the given information, the first term in the sequence is $2007$ and each term starting with the second can be determined from the previous term.

        <!-- -->

        -   The second term is $2^3 + 0^3 + 0^3 + 7^3 = 8 + 0 + 0 + 343 = 351$.
        -   The third term is $3^3 + 5^3 + 1^3 = 27 + 125 + 1 = 153$.
        -   The fourth term is $1^3 + 5^3 + 3^3 = 1 + 125 + 27 = 153$.

        Since two consecutive terms are equal, then every term thereafter will be equal, because each term depends only on the previous term and a term of $153$ always makes the next term $153$.

        Thus, the $2007$<sup>th</sup> term will be $153$.

    2.  <!-- -->

        a.  $t_1=12$.

            <!-- -->

            -   Since $t_1$ is even, $t_2=\dfrac{t_1}2$, or $t_2=\dfrac{12}2=6$.
            -   Since $t_2$ is even, $t_3=\dfrac{t_2}2$, or $t_3=\dfrac62=3$.
            -   Since $t_3$ is odd, $t_4=3t_3+1$ or $t_4=3(3)+1=10$.

            We can continue in this way to find $t_5=5$, $t_6=16$, $t_7=8$, $t_8=4$, $t_9=2$, and $t_{10}=1$. Since $t_{10}=1$, this is where the sequence stops.

            Therefore, the Hailstone sequence beginning with $t_1=12$ is

            $12,~6,~3,~10,~5,~16,~8,~4,~2,~1$

        b.  $t_1=113$.

            <!-- -->

            -   Since $t_1$ is odd, $t_2=3t_1+1$ or $t_2=3(113)+1=340$.
            -   Since $t_2$ is even, $t_3=\dfrac{t_2}2$, or $t_3=\dfrac{340}2=170$.

            We can continue in this way to find the rest of the terms of the Hailstone sequence.

            Therefore, the Hailstone sequence beginning with $t_1=113$ is

            $113, ~340, ~170, ~85, ~256, ~128, ~64, ~32, ~16, ~8, ~4, ~2, ~1$

        c.  You may have noticed in parts a) and b) that both sequences ended with a sequence of powers of $2$:

            $16, ~8, ~4, ~2, ~1$ and $256, ~128, ~64, ~32, ~16, ~8, ~4, ~2, ~1$

            In fact, this is how all Hailstone sequences end. So we need to find an odd number that leads directly to a sequence of powers of $2$ (and preferably one that is as short as possible).

            Let's work backwards and consider the shortest possible sequences:

            <!-- -->

            -   Consider an odd $t_1$ such that it produces a sequence of only two terms: $t_1, ~1$. Based on how the terms in the sequence are generated, $3t_1+1=1$. But then $t_1=0$, which is neither odd nor positive. So this sequence is not possible.
            -   Consider an odd $t_1$ that produces a sequence of only three terms: $t_1, ~2, ~1$. This would mean that $3t_1+1=2$, or $3t_1=1$. This does not have a whole number solution, so such a sequence is not possible either.
            -   Consider an odd $t_1$ that produces a sequence of four terms: $t_1, ~4, ~2, ~1$. This would mean that $3t_1+1=4$, or $t_1=1$. However, our sequence is not meant to begin with $1$ (and in fact, the sequence would not continue if it began with $1$). This sequence is not possible either.
            -   Consider an odd $t_1$ that produces a sequence of five terms: $t_1, ~8, ~4, ~2, ~1$. This would mean that $3t_1+1=8$, or $3t_1=7$. This does not have a whole number solution, so such a sequence is not possible either.
            -   Consider an odd $t_1$ that produces a sequence of six terms: $t_1, ~16, ~8, ~4, ~2, ~1$. This would mean that $3t_1+1=16$, or $t_1=5$. This is an odd number (other than $1$)!

            Therefore, the shortest Hailstone sequence that begins with an odd number (other than $1$) is

            $5, ~16, ~8, ~4, ~2, ~1$

    3.  <!-- -->

        a.  Figure 4 is shown below. Its ink length can be found in a number of ways, including by labelling the various segment lengths as shown:

            ![As before, we add a new pentagon that has side lengths one unit longer and that shares vertex T with the other pentagons. The side lengths of all pentagons are labelled.](../../../assets/cemc/sequences-series-and-financial-literacy/bffd5d75-Q3-4.svg)

            The total ink length is thus $11\cdot 1 + 3\cdot 2 + 3 \cdot 3 + 3 \cdot 4 = 38$.

        b.  We calculate the difference between these ink lengths by mentally starting with Figure 8 and determining what needs to be added to Figure 8 to produce Figure 9.

            Figure 9 is a copy of Figure 8 with a regular pentagon of side length $9$ added and overlapping segments removed.

            A regular pentagon with side length $9$ has an ink length of $5 \cdot 9 = 45$.

            The overlapping segments that must be removed are the two edges coming out of $T$ in Figure 8, which each have length $8$.

            Therefore, the difference in ink length is $5\cdot 9 - 2\cdot 8 = 45 - 16 = 29$.

        c.  **Approach 1**

            Figure 100 consists of $100$ regular pentagons of side lengths $1$ to $100$, inclusive, each sharing a common vertex at $T$ and with edges on either side of $T$ overlapping.

            Figure 100 can be constructed using the bottom three edges of each of these pentagons and the top two edges of the pentagon of side length $100$.

            Its ink length is thus

            $$
            \begin{align*} &3(1)+ 3(2) + \cdots + 3(99)+3(100)+2(100) \\[5px] &= 3(1+2+\cdots+99+100) + 2(100) \\[5px] & = 3\left(\dfrac{1}{2}(100)(101)\right) + 200 \\[5px] & = 150(101) + 200\\[5px] & = 15~150+200 \\[5px] & = 15~350 \end{align*}
            $$

            Therefore, the ink length of Figure 100 is $15~350$.

            **Approach 2**

            The ink length of Figure 100 can be calculated by starting with Figure 99 and determining how much ink length needs to be added.

            Similarly, the ink length of Figure 99 can be calculated by starting with Figure 98 and determining how much ink length needs to be added.

            In general, the ink length of Figure $k$ can be calculated by starting with Figure $(k-1)$ and determining how much ink length needs to be added.

            Using this process, we can start with Figure 1, add to this to get Figure 2, add to this to get Figure 3, and so on, all of the way up to Figure 100.

            To obtain the difference in ink length between Figure $k$ and Figure $(k-1)$, we can model what we did in part b):

            We calculate the difference between these ink lengths by mentally starting with Figure $(k-1)$ and determining what needs to be added to Figure $(k-1)$ to produce Figure $k$.

            Figure $k$ is a copy of Figure $(k-1)$ with a regular pentagon of side length $k$ added and overlapping segments removed.

            A regular pentagon with side length $k$ has an ink length of $5k$.

            The overlap segments that must be removed are the two edges coming out of $T$ in Figure $(k-1)$, which each have length $(k-1)$.

            Therefore, the difference in ink length is $5k - 2(k-1) = 3k+2$.

            Therefore, to get from the ink length of Figure 1 (which is $5$) to the ink length of Figure 100 we need to add each of the differences $3k+2$ (calculated above) from $k=2$ to $k=100$.

            Therefore, the ink length of Figure 100 is

            $$
            \begin{align*} &5+(3(2)+2)+(3(3)+2)+\cdots+(3(99)+2)+(3(100)+2) \\[5px]& = (3(1)+2)+(3(2)+2)+(3(3)+2)+\cdots+(3(99)+2)+(3(100)+2)\\[5px] & = 3(1+2+3+\cdots+99+100) + 100(2) \\[5px] & = 3\left(\dfrac{1}{2}(100)(101)\right) + 200 \\[5px] & = 150(101) + 200\\[5px] & = 15~150+200 \\[5px] & = 15~350 \end{align*}
            $$

            Therefore, the ink length of Figure 100 is $15~350$.

    4.  <!-- -->

        a.  One way of arranging these integers is $1,~3,~5,~2,~4$.

            The positive differences between the pairs of adjacent integers are $2,~2,~3,~2$.

            There are many other ways of arranging these integers so that the desired property is true.

            (We note that this property is equivalent to arranging the five integers so that no two consecutive integers are adjacent.)

        b.  <!-- -->

            i.  In any arrangement, the integer $10$ must be placed next to at least one other integer.

                From the list $1,~2,~3,\ldots,20$, the integers "furthest away" from $10$ are $1$ and $20$.

                The positive differences between $10$ and these integers are $9$ and $10$.

                In other words, the positive difference between $10$ and every other integer in the list is less than or equal to $10$.

                Therefore, in any arrangement, there must be a positive difference that is at most $10$, and so $N$ (the smallest of these differences) is less than or equal to $10$, which means that $N$ cannot be $11$ or larger.

            ii. Consider the following arrangement:

                $$
                10, ~20,~ 9,~ 19,~ 8,~ 18,~ 7,~ 17,~ 6,~ 16,~ 5,~ 15,~ 4,~ 14,~ 3,~ 13,~2,~ 12, ~1, ~11
                $$

                The positive differences between the pairs of adjacent integers are

                $$
                10,~ 11,~ 10,~ 11,~ 10,~ 11,~ 10,~ 11,~ 10,~ 11,~10,~ 11,~ 10,~ 11, ~10,~ 11,~ 10, ~11,~ 10
                $$

                The smallest of these positive differences is $10$.

        c.  Consider the integer $14$, which is the middle integer in the list $1,~2,~3,\ldots,25,~26,~27$.

            The maximum possible positive difference between $14$ and another number from this list is $13$.

            Therefore, in any arrangement, there must be a positive difference that is no larger than $13$.

            This tells us that $N$, the smallest of the positive differences, is less than or equal to $13$.

            To show that the maximum possible value of $N$ is $13$, we need to show that there actually exists an arrangement with $N=13$, since it is possible that, for some other reason, we could not make a list with $N=13$.

            Here is such an arrangement:

            $$
            14,~27,~13,~26,~12,~25,~11,~24,~10,~23,~9,~22,\\ \hspace{60px}~8,~21,~7,~20,~6,~19,~5,~18,~4,~17,~3,~16,~2,~15,~1
            $$

            The positive differences between the pairs of adjacent integers are

            $$
            13, ~14, ~13, ~14, ~13, ~14, ~13, ~14, ~13, ~14, ~13, ~14, ~13,\\ \hspace{60px}~14, ~13, ~14, ~13, ~14, ~13, ~14, ~13, ~14, ~13, ~14, ~13, ~14
            $$

            Therefore, the maximum possible value of $N$ is $13$.

    5.  **Approach 1**

        Suppose that the pyramid has $n$ layers.

        At each layer, the golf balls that form part of the triangular faces of the pyramid are the golf balls that are part of the perimeter of the layer.

        At each layer, the golf balls that are not part of the perimeter are not part of the triangular faces.

        <!-- -->

        -   The top layer is $1 \times 1$ and this $1$ golf ball is a part of the triangular faces.
        -   The next layer is $2 \times 2$ and all $4$ of these golf balls form part of the triangular faces.
        -   The next layer is $3 \times 3$. There is $1$ golf ball in the middle of this layer that is not part of the triangular faces.
        -   The next layer is $4 \times 4$. There is a $2 \times 2$ square of golf balls in the middle of this layer, each of which is not part of the triangular faces.

        For the layer which is $k \times k$ (with $k \gt 2$), there is a $(k-2) \times (k-2)$ square of golf balls in the middle of this layer, each of which is not part of the triangular faces.

        ![A top-down view of the situation where each corner of the k by k square shows four golf balls arranged 2 by 2 with ellipses along each side length. A smaller square is placed inside so that three of the circles in each corner lie outside of the new square and one circle lies inside.](../../../assets/cemc/sequences-series-and-financial-literacy/7fdad2a7-Q5.svg)

        If the entire pyramid has $n$ layers, then the total number of golf balls in the pyramid is

        $$
        1^2 + 2^2 + 3^2 + 4^2 \cdots + (n-2)^2 + (n-1)^2 + n^2
        $$

        From above, the total number of golf balls that do not form a part of the triangular faces is

        $$
        0 + 0 + 1^2 + 2^2 + \cdots + (n-4)^2 + (n-3)^2 + (n-2)^2
        $$

        The total number of golf balls that do form a part of the triangular faces is the difference between these two totals, which equals

        $$
        (1^2 + 2^2 + 3^2 + 4^2 +\cdots + (n-2)^2 + (n-1)^2 + n^2) - \\ \hspace{60px}(0 + 0 + 1^2 + 2^2 + \cdots + (n-4)^2 + (n-3)^2 + (n-2)^2)
        $$

        which equals $(n-1)^2 + n^2$ since all other terms are added and then subtracted.

        We want to determine the value of $n$ for which the pyramid with $n$ layers has $145$ golf balls on its triangular faces.

        In other words, we want to determine the value of $n$ for which $(n-1)^2+n^2=145$.

        We could expand, simplify and subsequently solve this equation (see Approach 2); or we can observe that when $n = 9$, we obtain $(n-1)^2 + n^2 = 8^2 + 9^2 = 64+81=145$. (Note that when $n \gt 2$ and as $n$ increases, each of $(n-1)^2$ and $n^2$ increases, so $(n-1)^2+n^2$ increases, and so there is only one $n$ that works.)

        Therefore, the pyramid has $9$ layers.

        **Approach 2**

        Suppose that the pyramid has $n$ layers.

        Each of the four triangular faces consists of $n$ rows of golf balls. There is $1$ golf ball in the top row, $2$ golf balls in the next row, and so on, with $n$ golf balls in the bottom row.

        Thus, each of the four triangular faces includes $1 + 2 + 3 + \cdots + n = \dfrac{1}{2}n(n+1)$ golf balls.

        The very top golf ball is included in each of the four faces.

        Each of the other golf balls along the edges of each triangular face is included in two faces. There are $n-1$ golf balls in each such edge.

        To determine the total number of golf balls included in the four triangular faces in terms of $n$, we

        <!-- -->

        -   begin with $4$ times the number of golf balls in one face,
        -   subtract $3$, to account for the fact that the very top golf ball is included $4$ times, thus is counted $3$ extra times, and
        -   subtract $4\times (n-1)$, to account for the fact that each golf ball below the top, along each of the $4$ edges, is included twice in the total instead of once.

        Thus, the total number of golf balls included in the four triangular faces is

        $$
        \begin{align*} 4\left(\dfrac{1}{2}n(n+1)\right) - 3 - 4(n-1) &= 2n(n+1)-3-4n+4 \\ &= 2n^2 + 2n - 3 - 4n + 4\\ &= 2n^2 - 2n + 1 \end{align*}
        $$

        For the total number of golf balls included in the four triangular faces to be $145$, we have

        $$
        \begin{align*} 2n^2 - 2n + 1 & = 145 \\ 2n^2 - 2n - 144 & = 0 \\ n^2 - n - 72 & = 0 \\ (n-9)(n+8) & = 0 \end{align*}
        $$

        Therefore, $n=9$ or $n=-8$.

        Since $n\gt0$, then $n=9$, so there are $9$ layers.

        **Approach 3**

        We count the number of golf balls, by level, that are included in the four triangular faces.

        <!-- -->

        -   The top level consists of $1 \times 1 = 1$ golf ball. This golf ball is included in the triangular faces.
        -   The next level consists of $2 \times 2 = 4$ golf balls. All $4$ golf balls are included in the triangular faces.
        -   The next level consists of $3 \times 3 = 9$ golf balls. Only the middle golf ball of this level is not included in the triangular faces, so $8$ golf balls are included in the triangular faces.

        In general, for a level that is $k \times k$ with $k \gt 2$, how many of the golf balls are included in the triangular faces?

        ![A top-down view of the situation where each corner of the k by k square shows four golf balls arranged 2 by 2 with ellipses along each side length. A smaller square is placed inside so that three of the circles in each corner lie outside of the new square and one circle lies inside.](../../../assets/cemc/sequences-series-and-financial-literacy/7fdad2a7-Q5.svg)

        The golf balls on the perimeter of this square are included in the triangular faces. How many such balls are there?

        We start by counting each of the balls on two opposite edges. This gives $k+k =2k$ golf balls.

        On the two remaining edges, the balls at each end are already included, leaving $k-2$ golf balls on each of these edges to be counted.

        In total, this gives $k+k+(k-2)+(k-2)=4k-4$ golf balls from this level that are included in the four triangular faces.

        We make a table of the level number, the number of golf balls included in the four triangular faces at this level, and the running total of such golf balls. We stop when we get to a total of $145$:

        | Level | Exterior Golf Balls | Running Total |
        | --- | --- | --- |
        | $1$ | $1$ | $1$ |
        | $2$ | $4$ | $5$ |
        | $3$ | $8$ | $13$ |
        | $4$ | $12$ | $25$ |
        | $5$ | $16$ | $41$ |
        | $6$ | $20$ | $61$ |
        | $7$ | $24$ | $85$ |
        | $8$ | $28$ | $113$ |
        | $9$ | $32$ | $145$ |

        Therefore, $9$ layers are needed to obtain a total of $145$ golf balls included in the four triangular faces.

    6.  **Approach 1**

        We calculate the first $15$ terms, writing each as an integer times a power of $10$:

        $$
        2,~5,~10,~5 \times 10,~5 \times 10^2, ~ 5^2 \times 10^3, ~ 5^3 \times 10^5, ~ 5^5 \times 10^8, ~ 5^8 \times 10^{13}, ~ 5^{13} \times 10^{21}, ~ 5^{21} \times 10^{34},\\ 5^{34} \times 10^{55}, ~ 5^{55} \times 10^{89}, ~ 5^{89} \times 10^{144}, ~ 5^{144} \times 10^{233}
        $$

        Since the $15$<sup>th</sup> term equals an odd integer times $10^{233}$, then the $15$<sup>th</sup> term ends with $233$ zeros.

        **Approach 2**

        To obtain the $6$<sup>th</sup> term, we calculate $50 \times 500 = 25 \times 1000$.

        Each of the $4$<sup>th</sup> and $5$<sup>th</sup> terms equals an odd integer followed by a number of zeroes, so the $6$<sup>th</sup> term also equals an odd integer followed by a number of zeros, where the number of zeros is the sum of the numbers of zeroes at the ends of the $4$<sup>th</sup> and $5$<sup>th</sup> terms.

        This pattern will continue. Thus, starting with the $6$<sup>th</sup> term, the number of zeros at the end of the term will be the sum of the number of zeros at the ends of the two previous terms.

        This tells us that, starting with the $4$<sup>th</sup> term, the number of zeros at the ends of the terms is

        $$
        1,~ 2,~ 3,~ 5,~ 8,~ 13,~ 21,~ 34,~ 55,~ 89,~ 144,~ 233
        $$

        Therefore, the $15$<sup>th</sup> term ends with $233$ zeros.
