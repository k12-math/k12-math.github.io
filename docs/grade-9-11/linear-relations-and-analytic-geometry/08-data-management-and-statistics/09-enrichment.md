---
title: "Enrichment"
source: "https://courseware.cemc.uwaterloo.ca/42/144/assignments/1147"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Enrichment

## Exercises

1.  *This is Problem 5a from the 2013 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    Tanner has two identical dice. Each die has six faces which are numbered $2,~3,~5,~7,~11,~13$. When Tanner rolls the two dice, what is the probability that the sum of the numbers on the top faces is a prime number?

2.  *This is Problem 14 from the 2001 [Pascal Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    Twenty tickets are numbered from one to twenty. One ticket is drawn at random with each ticket having an equal chance of selection. What is the probability that the ticket shows a number that is a multiple of $3$ or $5$?

3.  *This is Problem 19 from the 1997 [Pascal Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    Three balls numbered $1$, $2$, and $3$ are placed in a bag. A ball is drawn from the bag and the number recorded. The ball is returned to the bag. After this has been done three times, what is the probability that the sum of the three recorded numbers is less than $8$?

4.  *This is Problem 16 from the 2017 [Pascal Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    A circular spinner is divided into six regions, as shown.

    Four regions each have a central angle of $x^\circ$. The remaining regions have central angles of $20^\circ$ and $140^\circ$. An arrow is attached to the centre of the circle.

    ![The 140 degree angle and two of the x degree sections are shaded.](../../../assets/cemc/linear-relations-and-analytic-geometry/77cb275a-Q4.svg)

    The arrow is spun once. What is the probability that the arrow stops on a shaded region?

5.  *This is Problem 21 from the 2009 [Pascal Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    Alice rolls a standard $6$-sided die. Bob rolls a second standard $6$-sided die. Alice wins if the values shown differ by $1$. What is the probability that Alice wins?

6.  *This is Problem 19 from the 2014 [Pascal Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    On each spin of the spinner shown, the arrow is equally likely to stop on any one of the four numbers. Deanna spins the arrow on the spinner twice. She multiplies together the two numbers on which the arrow stops. What is the product that is most likely to occur?

    ![A spinner divided into four equal areas has areas labelled 1, 2, 3, and 4.](../../../assets/cemc/linear-relations-and-analytic-geometry/b0a48755-Q6.svg)

7.  *This is Problem 7a from the 2011 [Euclid Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#euclid).*

    A $75$ year old person has a $50\%$ chance of living at least another $10$ years.

    A $75$ year old person has a $20\%$ chance of living at least another $15$ years.

    An $80$ year old person has a $25\%$ chance of living at least another $10$ years.

    What is the probability that an $80$ year old person will live at least another $5$ years?

8.  *This is Problem 20 from the 2005 [Pascal Contest](https://www.cemc.uwaterloo.ca/contests/past_contests.html#pcf).*

    Harry the Hamster is put in a maze, and he starts at point $S$. The paths are such that Harry can move forward only in the direction of the arrows. At any junction, he is equally likely to choose any of the forward paths. What is the probability that Harry ends up at $B$?

    ![See adjacent alternative format for description.](../../../assets/cemc/linear-relations-and-analytic-geometry/6035e721-Q8-1.svg)

    Starting at the node S, Harry meets Junction 1 that splits into three paths which create three new junctions, Junctions 2, 3, and 4. Junction 2 splits into two paths, one heads towards node A and one connects at Junction 3. Junction 3 goes towards node B. Junction 4 splits into three paths, one path connects at Junction 3, one heads towards node C, and one heads towards node D.

??? success "Answers"

    1.  The probability that the sum is a prime number is $\dfrac{6}{36}$ or $\dfrac{1}{6}$.
    2.  The probability is $\dfrac{9}{20}$.
    3.  The probability of obtaining the required sum is $\dfrac{23}{27}$.
    4.  The probability that the spinner lands on a shaded region $\dfrac{240^\circ}{360^\circ}=\dfrac{2}{3}$.
    5.  Her probability of winning is $\dfrac{10}{36}=\dfrac{5}{18}$.
    6.  The product $4$ is the one that is most likely to occur.
    7.  The probability that an $80$ year old person will live at least $5$ more years (that is, to age $85$) is $\dfrac{50}{80}=\dfrac{5}{8}$, or $62.5\%$.
    8.  The probability that Harry gets to $B$ is $\dfrac{11}{18}$.

??? success "Solutions"

    1.  We make a table of $36$ possible combinations of rolls and the resulting sums:

        $\begin{array}{r|cccccc}{} & {2} & {3} & {5} & {7} & {11} & {13} \\ \hline 2 & {4} & {5} & {7} & {9} & {13} & {15} \\ {3} & {5} & {6} & {8} & {10} & {14} & {16} \\ {5} & {7} & {8} & {10} & {12} & {16} & {18} \\ {7} & {9} & {10} & {12} & {14} & {18} & {20} \\ {11} & {13} & {14} & {16} & {18} & {22} & {24} \\ {13} & {15} & {16} & {18} & {20} & {24} & {26}\end{array}$

        Of the $36$ entries in the table, $6$ are prime numbers (two entries each of $5$, $7$, and $13$).

        Therefore, the probability that the sum is a prime number is $\dfrac{6}{36}$ or $\dfrac{1}{6}$.

        Note that each sum is at least $4$ and so must be odd to be prime. Since an odd number plus an odd number equals an even number, then the only possibilities that really need to be checked are an even number plus an odd number and an odd number plus an even number (that is the first row and the first column of the table).

    2.  The numbers that are between one and twenty and are multiples of $3$ or $5$ are: $3,5,6,9,10,12,15,18,20$. The probability is thus $\dfrac{9}{20}$.

    3.  Each time a ball is drawn from the bag, there are three possible outcomes. Since a ball is drawn three different times, there are $3^3=27$ possible outcomes for the sum, although not all $27$ are unique.

        To determine how many of these outcomes give a sum that is less than eight, we first determine how many give a sum of eight or nine, as nine is the largest possible sum.

        The only way the sum of three recorded numbers could be nine is if three $3$'s are drawn.

        To yield a sum of $8$, the following three combinations are possible:

        <!-- -->

        -   $3,3,2$,
        -   $3,2,3$, or
        -   $2,3,3$.

        Thus, of the $27$ outcomes, $27-1-3=23$ give a sum less than $8$, so the probability of obtaining the required sum is $\dfrac{23}{27}$.

    4.  The six angles around the centre of the spinner add to $360^\circ$.

        Thus, $140+20+4x=360$ or $4x=360-140-20=200$, and so $x=50$.

        Therefore, the sum of the central angles of the shaded regions is $140^\circ+50^\circ+50^\circ=240^\circ$.

        The probability that the spinner lands on a shaded region is the fraction of the entire central angle that is shaded, which equals the sum of the central angles of the shaded regions divided by the total central angle $(360^\circ)$, or $\dfrac{240^\circ}{360^\circ}=\dfrac{2}{3}$. (We can ignore the possibility that the spinner lands exactly on one of the dividing lines, since we assume that they are infinitesimally thin.)

    5.  Since each of Alice and Bob rolls one $6$-sided die, then there are $6\times6=36$ possible combinations of rolls.

        Each of these $36$ possibilities is equally likely.

        Alice wins when the two values rolled differ by $1$. The possible combinations that differ by $1$ are

        <!-- -->

        -   $(1,2)$
        -   $(2,3)$
        -   $(3,4)$
        -   $(4,5)$
        -   $(5,6)$
        -   $(2,1)$
        -   $(3,2)$
        -   $(4,3)$
        -   $(5,4)$
        -   $(6,5)$

        Therefore, there are $10$ combinations when Alice wins.

        Thus, her probability of winning is $\dfrac{10}{36}=\dfrac{5}{18}$.

    6.  We make a chart that lists the possible results for the first spin down the left side, the possible results for the second spin across the top, and the product of the two results in the corresponding cells:

        $\begin{array} {c|cccc} & {1} & {2} & {3} & {4} \\ \hline 1 & {1} & {2} & {3} & {4} \\ {2} & {2} & {4} & {6} & {8} \\ {3} & {3} & {6} & {9} & {12} \\ {4} & {4} & {8} & {12} & {16} \end{array}$

        Since each spin is equally likely to stop on $1,2,3$ or $4$, then each of the $16$ products shown in the chart is equally likely.

        Since the product $4$ appears three times in the table and this is more than any of the other numbers, then it is the product that is most likely to occur.

    7.  **Approach 1**

        Consider a population of $100$ people, each of whom is $75$ years old and who behave according to the probabilities given in the question.

        Each of the original $100$ people has a $50\%$ chance of living at least another $10$ years, so there will be $50\%\times100=50$ of these people alive at age $85$.

        Each of the original $100$ people has a $20\%$ chance of living at least another $15$ years, so there will be $20\%\times100=20$ of these people alive at age $90$.

        Since there is a $25\%$ chance (or $\dfrac{1}{4}$) chance that an $80$ year old person will live at least another $10$ years (that is, to age $90$), then there should be $4$ times as many of these people alive at age $80$ than at age $90$.

        Since there are $20$ people alive at age $90$, then there are $4\times 20=80$ of the original $100$ people alive at age $80$.

        In summary, of the initial $100$ people of age $75$, there are $80$ alive at age $80$, $50$ alive at age $85$, and $20$ people alive at age $90$.

        Because $50$ of the $80$ people alive at age $80$ are still alive at age $85$, then the probability that an $80$ year old person will live at least $5$ more years (that is, to age $85$) is $\dfrac{50}{80}=\dfrac{5}{8}$, or $62.5\%$.

        **Approach 2**

        Suppose that the probability that a $75$ year old person lives to $80$ is $p$, the probability that an $80$ year old person lives to $85$ is $q$, and the probability that an $85$ year old person lives to $90$ is $r$.

        We want to determine the value of $q$.

        For a $75$ year old person to live at least another $10$ years, they must live another $5$ years (to age $80$) and then another $5$ years (to age $85$), and then another $5$ years (to age $90$). The probability of this is equal to $pqr$. We are told in the question that this is equal to $20\%$ or $0.2$.

        Therefore, $pqr=0.2$.

        Similarly, since the probability that an $80$ year old person will live another $10$ years is $25\%$, then $qr=0.25$.

        <!-- -->

        -   Since $pqr=0.2$ and $pq=0.5$, then $r=\dfrac{pqr}{pq}=\dfrac{0.2}{0.5}=0.4$.
        -   Since $qr=0.25$ and $r=0.4$, then $q=\dfrac{qr}{r}=\dfrac{0.25}{0.4}=0.625$.

        Therefore, the probability that an $80$ year old man will live at least another $5$ years is $0.625$, or $62.5\%$.

    8.  We label the five junctions as $V$, $W$, $X$, $Y$, and $Z$.

        ![](../../../assets/cemc/linear-relations-and-analytic-geometry/9f805c0d-Q8-2.svg)

        Starting at the node S, Harry meets Junction V that splits into three paths which create three new junctions, Junctions W, X, and Y. Junction W splits into two paths, one heads towards node A and one connects at Junction X. Junction X goes towards node B. Junction Y splits into three paths, one path connects at Junction X, one heads towards node C, and one heads towards Junction Z which goes towards node D.

        From the arrows which Harry can follow, we see that in order to get to $B$, he must go through $X$ (and from $X$, he has to go to $B$). So we calculate the probability that he gets to $X$.

        To get to $X$, Harry can go $S$ to $V$ to $W$ to $X$, or $S$ to $V$ to $Y$ to $X$, or $S$ to $V$ to $X$ directly.

        <!-- -->

        -   At $V$, the probability that Harry goes down any of the three paths (that is, towards $W$, $X$, or $Y$) is $\dfrac{1}{3}$. So the probability that Harry goes directly from $V$ to $X$ is $\dfrac{1}{3}$.
        -   At $W$, the probability that Harry turns to $X$ is $\dfrac{1}{2}$, so the probability that he goes from $V$ to $W$ to $X$ is $\dfrac{1}{3}\times\dfrac{1}{2}=\dfrac{1}{6}$.
        -   At $Y$, the probability that Harry turns to $X$ is $\dfrac{1}{3}$, so the probability that he goes from $V$ to $Y$ to $X$ is $\dfrac{1}{3}\times\dfrac{1}{3}=\dfrac{1}{9}$.

        Therefore, the probability that Harry gets to $X$ (and thus to $B$) is $\dfrac{1}{3}+\dfrac{1}{6}+\dfrac{1}{9}=\dfrac{6+3+2}{18}=\dfrac{11}{18}$.
