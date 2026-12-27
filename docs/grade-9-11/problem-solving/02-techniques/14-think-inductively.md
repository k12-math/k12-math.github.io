---
title: "Think inductively"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1040"
course: "Problem Solving and Mathematical Discovery"
---

# Think inductively

## Written solution — Problem 63

!!! info ""

    **Problem 63**

    Anne and Brenda play a game which begins with a pile of $n$ toothpicks. They alternate turns with Anne going first. On each player's turn, she must remove $1$, $3$, or $4$ toothpicks from the pile. The player who removes the last toothpick wins the game. For which of the values of $n=31,32,33,34,35$ does Brenda have a winning strategy?

??? success "Solution"

    Let us consider some small values for $n$.

    If $n=1$, Anne wins by taking the first toothpick.

    If $n=2$, Anne must take $1$ toothpick (since she cannot take $3$ or $4$), so Brenda takes $1$ toothpick and wins.

    If $n=3$ or $n=4$, Anne can win by taking all of the toothpicks.

    When $n=5$, if Anne takes $3$ toothpicks to start, then Brenda is left with $2$ toothpicks, and so cannot win, since Anne could not win when starting with $2$ toothpicks. So Anne wins.

    When $n=6$, if Anne takes $4$ toothpicks to start, then Anne will win in the same way as in the $n=5$ case. So Anne wins.

    When $n=7$, if Anne takes $1$, $3$, or $4$ toothpicks, then $6$, $4$ or $3$ toothpicks will be left for Brenda. But choosing from $6$, $4$, or $3$ toothpicks is a winning position for the first person choosing (Brenda in this case). So $n=7$ is a losing position for Anne, since Brenda can use Anne's winning strategy in each case.

    In general, Brenda will have a winning strategy for $n$ if $n-1$, $n-3$ and $n-4$ all give Anne a winning strategy (since if Anne starts with $n$ toothpicks an chooses $1$, $3$, or $4$, then Brenda will start choosing from $n-1$, $n-3$, or $n-4$ toothpicks).

    Anne will have a winning strategy otherwise (since if Anne would lose starting with an initial position of $n-1$, $n-3$ or $n-4$, then Anne should win starting with an initial position of $n$ because she can leave Brenda with whichever of $n-1$, $n-3$ or $n-4$ is a losing position for the first person choosing).

    We construct lists of the winning positions for each, adding a new $n$ to Brenda's list if $n-1$, $n-3$ and $n-4$ are all in Anne's list, and to Anne's list otherwise:

    A's winning positions: $1$, $3$, $4$, $5$, $6$, $8$, $10$, $11$, $12$, $13$, $15$, $17$, $18$, $19$, $20$, $22$, $24$, $25$, $26$, $27$, $29$, $31$, $32$, $33$, $34$

    B's winning positions: $2$, $7$, $9$, $14$, $16$, $21$, $23$, $28$, $30$, $35$

    So of the given possibilities, Brenda has a winning strategy when $n=35$. $\square$

## Recall

!!! info ""

    **Problem 3**

    If $n \geq 1$, how many ways are there of tiling a $2\times n$ rectangle with $1\times2$ tiles?

In this problem, we determine the number of tilings of a $2 \times n$ rectangle using $1 \times 2$ tiles.

To solve this problem,

<!-- -->

-   we tried some small values of $n$ (try a simpler problem),
-   we created a chart to make a guess as to what was going on (find a pattern), then
-   we proved this pattern (think inductively).

In this last step, we connected the number of tilings in the $2 \times n$ case with the numbers of tilings in the $2 \times (n-1)$ and $2 \times (n-2)$ cases. This connection between one step or instance and the previous steps or instances is an example of thinking inductively.

In some problems, there is an explicit or implicit sequence or a need to consider a general case.

In a subset of these problems, there will be a connection between one term/case and one or more previous terms/cases.

Looking for, finding, and exploiting these connections is thinking inductively.

We are not going to explicitly do any proofs by induction in this lesson.

If you have seen proofs by induction before and remember how to do them, great. If you have seen proofs by induction before and don't remember how to do them, look them up.

If you don't think that you have seen proofs by induction before, this is a great opportunity to go off on a tangent to either learn or maybe re-learn something. Basically, a proof by induction is a method of proving that a sequence (usually infinite) of related statements is true by connecting each statement to one or more previous statements.

If this is new or less familiar, you'll get the hang of it as we go along. Let's try some problems that should clarify this

!!! info ""

    **Problem 62**

    Consider $n$ line segments, where each pair of line segments intersect at a different point and not at an endpoint of any of the $n$ line segments. Let $T(n)$ be the sum of the number of intersection points and the number of endpoints of the line segments. For example, $T(1) = 2$ and $T(2) = 5$. Diagram 1 illustrates that $T(3)=9$.

    ![The 3 line segments have 6 end points total, plus 3 intersection points (one for each pair of line segments).](../../../assets/cemc/problem-solving/97035937-problem62-1.svg)

    Diagram 1

    <!-- -->

    a.  What do $T(4)$ and $T(5)$ equal?
    b.  Express $T(n) -T(n-1)$ in terms of $n$.
    c.  Determine all possible values of $n$ such that $T(n) = 2015$.

This problem is set up in a great problem solving way.

Part a asks us for small cases (try a simpler problem).

Part b asks us to connect $T(n)$ and $T(n-1)$ (think inductively).

Part c asks us a more general question. It's probably a safe assumption that we can't solve this one by just drawing a bigger diagram.

Let's try part a. What are the values of $T(4)$ and $T(5)$?

### Narrated solution to parts a and b

Diagram 1 illustrates that $T(3)=9$.

To calculate $T(4)$, we could just draw a diagram with four lines, and count the points, but let's draw one with three lines, and add a fourth line to see if we can connect these. To determine $T(4)$, add one line segment to diagram 1 as shown in diagram 2.

![](../../../assets/cemc/problem-solving/bdfc4b40-problem62-2.svg)

Diagram 2 (4 lines)

We are told that this new fourth line segment must intersect each of the existing three line segments exactly once, creating three new points of intersection. We've labelled these 1, 2, and 3. This fourth line segment also adds two new endpoints, labelled 4 and 5, distinct from the previous three points. In addition, each of the points which exist in the illustration of $T(3)$ (diagram 1), continue to exist in the illustration of $T(4)$ (diagram 2) and are distinct from each of the new points which were added.

Therefore, $T(4) = T(3) + 3 + 2 = 9 + 3 + 2 = 14$. (We're thinking inductively even in the small cases.)

Similarly, we add the fifth line to get diagram 3.

![](../../../assets/cemc/problem-solving/a27e6967-problem62-3.svg)

Diagram 3 (5 lines)

The fifth line intersects the previous four lines (labelled 1, 2, 3, and 4), and adds two more endpoints (labelled 5 and 6). All of the previous points are still there, thus $T(5) = T(4)+4+2=14+4+2=20$.

Can we make a general argument now?

Consider finding $T(n)$ by connecting it to $T(n-1)$ for any integer $n\geq2$.

To determine $T(n)$, add one line segment to any illustration of $T(n-1)$. It shouldn't matter what the arrangement looks like as long as it obeys the rules.

This new ($n$th) line segment must intersect each of the existing $n-1$ line segments exactly once, creating $n-1$ new points of intersection.

This $n$th line segment also adds $2$ new endpoints (distinct from the previous $n-1$ points).

In addition, each of the points which exist in the illustration of $T(n-1)$ continue to exist in the illustration of $T(n)$ and are distinct from each of the new points which were added. (We're doing the same argument that we did in diagram two and three, just in a general setting.)

Therefore, we get

$$
\begin{align*}T(n) &=T(n-1)+(n-1)+2 \\ T(n) &=T(n-1)+n+1 \\ T(n)-T(n-1) &=n+1 \end{align*}
$$

for all $n\geq2$. $\square$

Let's use this work now to solve part c. Can you use part b to determine a general formula of some kind for $T(n)$?

### Narrated solution to part c

From part b, $T(n)-T(n-1)=n+1$ and so $T(n)=T(n-1)+n+1$.

For small values of $n$, we determine $T(n)$ in the table below.

| $n$ | $T(n)=T(n-1)+n+1, n\geq2$ |
| --- | --- |
| $2$ | $T(2)=T(1)+3=2+3$ |
| $3$ | $T(3)=T(2)+4=2+3+4$ |
| $4$ | $T(4)=T(3)+5=2+3+4+5$ |
| $5$ | $T(5)=T(4)+6=2+3+4+5+6$ |
| $6$ | $T(6)=T(5)+7=2+3+4+5+6+7$ |

What kinds of patterns do you notice in the table?

We may use these patterns to determine an expression for $T(n)$. What is the pattern?

Since the addition of an $n$th line segment increases $T(n-1)$ by $n+1$, then

$$
T(n)=T(n-1)+n+1
$$

and so

$$
T(n)=(2+3+4+\dots+n)+n+1
$$

We're not going to prove this by induction, but we could. Are you convinced?

Re-organizing this equation, we get

$$
T(n)=1+2+3+4+\cdots+n+n
$$

Since $1+2+3+4+\cdots+n= \frac{1}{2}n(n+1)$, then $T(n)=\frac{1}{2}n(n+1)+n$.

Now we've reduced the problem of part c to doing some algebra.

We want to solve $T(n)=2015$ by wubstituting the formula for $T(n)$, multiplying through by $2$ to clear denominators, collecting all of the terms on the left side of the equation, and factoring gives

$$
\begin{align*} \tfrac{1}{2}n(n+1)+n&=2015\\ n(n+1)+2n&=4030\\ n^2+3n-4030&=0\\ (n-62)(n+65)&=0 \end{align*}
$$

We get that $n=62$, since $m$ must be bigger than $0$. (We could use the quadratic formula if we didn't see how to factor the quadratic.)

Therefore, $n=62$ is the only value of $n$ for which $T(n)=2015$. $\square$

!!! info ""

    **Problem 63**

    Anne and Brenda play a game which begins with a pile of $n$ toothpicks. They alternate turns with Anne going first. On each player's turn, she must remove $1$, $3$, or $4$ toothpicks from the pile. The player who removes the last toothpick wins the game. For which of the values of $n=31,32,33,34,35$ does Brenda have a winning strategy?

We have looked at two game problems already, Problems 18 and 59. In each case, it made sense to start at the end and work backwards. Here's a game problem where starting at the beginning and thinking inductively helps.

### Rough work

Let's do some rough work and try a simpler problem, smaller values of $n$.

| $n$ | Winner | Explanation |
| --- | --- | --- |
| $1$ | Anne | Anne wins by taking the first toothpick. |
| $2$ | Brenda | Anne must take $1$ toothpick (since she can't take three or four), so Brenda takes $1$ toothpick and Brenda wins. |
| $3$ | Anne | Anne can win by taking all of the toothpicks all at once. |
| $4$ | Anne | Anne can win by taking all of the toothpicks all at once. |
| $5$ | Anne | If Anne takes $3$ toothpicks to start, then Brenda is left with $2$ toothpicks.<br> Brenda cannot win, since Anne could not win when starting with $2$ toothpicks.<br> So Anne wins. Stop and think about this one. There is some inductive thinking here.<br>*(When Anne takes three toothpicks and Brenda is picking from two, she is now the first player picking from $n=2$ and so must lose. We've related one case to a previous case.)* |
| $6$ | Anne | If Anne takes $4$ toothpicks to start, then Anne will win in the same way as in the $n=5$ case.<br>*(Do we have to consider the cases of Anne taking $1$ or $3$ toothpicks? No. Since Anne goes first, she is initially in control, so if taking $4$ toothpicks works for her, great.)* |
| $7$ | Brenda | If Anne takes $1$, $3$, or $4$ toothpicks, then $6$, $4$, or $3$ toothpicks will be left for Brenda.<br> But choosing from $6$, $4$, or $3$ toothpicks is a winning position for the first person choosing (Brenda, in this case). *(**Look back through the previous rows of the table when $n$ is $6$, $4$, and $3$. Who wins in those cases? Anne. But Anne is really just the first person here.)*<br> So $n=7$ is a losing position for Anne, since Brenda can use Anne's winning strategy in each of these three subcases. |

Let's stop here again. After Anne picks, Brenda is now the first player to pick, so if Brenda has to be picking from situations where the first player has a winning strategy, then she will win. Let's run with this.

### Narrated solution

From our rough work, Anne has a winning strategy when $n=1,3,4$ and Brenda has a winning strategy when $n=2$.

(If we were writing this up more formally, we might include some more details here.)

Suppose that $n$ is a positive integer with $n \geq 5$.

Starting with $n$ toothpicks, Anne removes $1$, $3$, or $4$ and so on Brenda's first turn, the pile has $n-1$, $n-3$, or $n-4$ toothpicks.

In general, Brenda will have a winning strategy for $n$ if $n-1$, $n-3$, and $n-4$ all give the **first** player a winning strategy (that is, if these are all winning starting positions for Anne).

Anne will have a winning strategy if any one of $n-1$, $n-3$, $n-4$ is a winning position for the second player to choose. Since if the first player would lose starting with an initial position of $n-1$, $n-3$, $n-4$ , then Anne should win, starting with an initial position of $n$ (because she can leave Brenda with whichever of of $n-1$, $n-3$, $n-4$ is a losing position for the first person choosing). That's a little bit confusing. Take a little bit of time and think through all of that.

Using this information, we construct lists of the winning positions for each, adding a new $n$ to Brenda's list if $n-1$, $n-3$, and $n-4$ are all in Anne's list, and to Anne's list otherwise.

We know that $1$, $3$, $4$, $5$, and $6$ are in Anne's list, and $2$ and $7$ are in Brenda's list. Try starting with $n=8,9,10,11,$ and $12$. Use this inductive thinking. And see if you agree which lists they go in.

Anne's winning positions: $1$, $3$, $4$, $5$, $6$, $8$, $10$, $11$, $12$, $13$, $15$, $17$, $18$, $19$, $20$, $22$, $24$, $25$, $26$, $27$, $29$, $31$, $32$, $33$, $34$

Brenda's winning positions: $2$, $7$, $9$, $14$, $16$, $21$, $23$, $28$, $30$, $35$

So, of the given possibilities, Brenda has a winning strategy when $n=35$. $\square$

We've used inductive thinking here but also actually have worked backwards a bit too. In this type of game, there are helpful connections forwards and backwards from one position.

### Written Solution

See the side navigation for a formal written solution to Problem 63.

!!! info ""

    **Problem 64**

    A new language uses only the letters A, B, C, D, and E. The letters A and E are called vowels, while the letters B, C, and D are called consonants. A sequence of letters is called a word if it does not include the same letter twice in a row, and it does not include two vowels in a row. How many words are there in this language that are $10$ letters long and that begin with a vowel?

We are not going to try to pronounce many of these words.

### Rough work

Definitely a time to do some fiddling. Try to make some words.

After you've tried to make some words, now try to write out all words of length $1$ and $2$.

Words that are $1$ letter long are A, B, C, D, and E.

Words that are $2$ letters long are AB, AC, AD, BA, BC, BD, BE, CA, CB, CD, CE, DA, DB, DC, DE, EB, EC, and ED.

With a bit more fiddling, you'll figure out quickly that there are likely quite a lot of words of $10$ letters that begin with a vowel.

Full disclosure. When this problem was initially asked, it was multiple choice and all of the choices were between $199\,000$ and $200\,000$. Writing all of these out is probably not a good option. If this weren't in a section on working inductively, it would be tempting to apply some counting principles. I'm not sure if this would work, and we **are** in a section on working inductively so let's try working inductively. Good idea.

Let $v_n$ be the number of words that are $n$ letters long and that begin with a vowel. Note that $v_1=2$ and $v_2=6$.

Let $c_n$ be the number of words that are $n$ letters long and that begin with a consonant. Note that $c_1=3$ and $c_2=12$.

Suppose now that $n \geq 2$.

Consider a word of length $n$ that begins with a vowel. (That is, that begins with A or E.) Eventually we'll want $n=10$, but let's set up the argument to connect any two consecutive steps.

If the first letter is A or E, what must the next letter be?

Since two vowels cannot occur in a row, the second letter of this word must be B, C or D. This means that every word of length $n$ that begins with a vowel can be transformed into a word of length $n-1$ that begins with a consonant by removing the first letter.

Also each word of length $n-1$ that begins with a consonant can form two different words of length $n$ that beginning with a vowel either by putting A or E on the front.

Therefore, $v_n = 2c_{n-1}$. (The number of words of length $n$ that begin with a vowel is twice the number of words of length $n$ that begin with a consonant.) That's great, but completely unhelpful because we don't know anything about the number of words of a given length that begin with a consonant.

Next, let's consider a word of length $n$ that begins with a consonant. (That is B, C, or D)

If it begins with a C, the next letter could be A, B, D or E. If it begins with a D, the next letter could be A, B, C or E.

Since the same letter can't occur twice in a row, then the second letter of this word is either a vowel or a different consonant than the first letter of the word.

Each word of length $n-1$ that begins with a vowel can form $3$ words of length $n$ that begin with a consonant (obtained by adding B, C, or D to the start of the word).

Each word of length $n-1$ that begins with a consonant can form $2$ words of length $n$ that begin with a consonant (obtained by adding each of the consonants other than the one with which the word of length $n-1$ starts).

Therefore, $c_n = 3v_{n-1} + 2c_{n-1}$.

This is good. We've now connected $v_n$ and $c_n$ to previous steps.

Now we need to calculate $v_{10}$.

**Working Backwards**

We know that $v_{10} = 2c_9$ $= 2(3v_8+2c_8)$ $= 6v_8+4c_8$ $= 6(2c_7) + 4(3v_7+2c_7)=\cdots$

We can continue this, but maybe it's better to start at the beginning.

**Working Forwards** (Hm, kind of inductive.)

Recall that $v_1 = 2$ and $c_1 = 3$.

The equations $v_2=2c_1$ and $c_2 = 3v_1+2c_1$ are consistent with the information that $v_2 = 6$ and $c_2 = 12$.

Since $v_2=6$ and $c_2=12$, then $v_3=2c_2 = 24$ and $c_3 = 3v_2 + 2c_2 = 3(6)+2(12)=42$.

We want to determine $v_{10}$. We continue these calculations and make a table.

$$
\begin{array}{c|c|c}n & v_n & c_n \\\hline1 & 2 & 3 \\2 & 6 & 12 \\3 & 24 & 42 \\4 & 84 & 156 \\5 & 312 & 564 \\6 & 1128 & 2064 \\7 & 4128 & 7512 \\8 & 15\,024 & 27\,408\\9 & 54\,816 & 99\,888\\10 & 199\,776 & 364\,224\end{array}
$$

Therefore, there are $199\,776$ words of length $10$ that begin with a vowel. $\square$

So this connecting of levels allowed us to solve this problem. I wonder if we could use this to come up with general formulas for $v_n$ and $c_n$ in terms of $n$ only.

!!! info ""

    **Problem 65**

    Let $F(n)$ represent the number of ways that a positive integer $n$ can be written as the sum of positive odd integers. For example, $F(5)=3$ since

    $$
    5 = 1 + 1 + 1 + 1 + 1 = 1 + 1 + 3 = 5
    $$

    and $F(6)=4$ since

    $$
    6 = 1 + 1 + 1 + 1 + 1 + 1 = 1 + 1 + 1 + 3 = 3 + 3 = 1 + 5
    $$

    <!-- -->

    a.  Find $F(8)$ and list all the ways that 8 can be written as the sum of positive odd integers.
    b.  Prove that $F(n+1) \gt F(n)$ for all integers $n\gt 3$.
    c.  Prove that $F(2n) \gt 2 F(n)$ for all integers $n\gt 3$.

Here's one final thinking inductively problem where we have to think more abstractly about the connection between steps.

### Narrated solution part a

Note that when the target integer $n$ is odd, we can have a sum consisting of only one integer, as in the case of $n=5$ shown. Let's get some practice with this concept by diving in to part a.

Well, $8$ can be written as eight $1$s, or five $1$s and a $3$, or two $1$s and two $3$s, or three $1$s and a $5$, or a $3$ and a $5$, or a $1$ and a $7$. This can be seen here:

$$
8 = \underbrace{1 + 1 + 1 + 1 + 1 + 1 + 1 + 1}_\text{sum 1} = \underbrace{1 + 1 + 1 + 1 + 1+3}_\text{sum 2} = \underbrace{1 + 1 + 3+3}_\text{sum 3} = \underbrace{1 + 1 +1+5}_\text{sum 4}=\underbrace{3+5}_\text{sum 5}=\underbrace{1+7}_\text{sum 6}
$$

Thus, $F(8)=6$.

Question, how can we do this systematically? How do we know that we have all possible partitions?

One way is to work by the number of ones that we use, and then by the smallest next number.

### Narrated solution part b

Let's look now at part b. In the solution that follows, I want you to pay attention to the idea of the solution. The details are a bit ugly. They're worth thinking about, but it's the idea that is most important.

We'll define a representation of $n$. This is one way that a positive integer $n$ can be written as the sum of positive odd integers.

So, there are $F(n)$ representations of $n$. This language will make a few things easier to say along the way.

Question: what is an easy way to turn a representation of $n$ into one for $n+1$?

To each representation of $n$, we can add a $1$ and this will create a new representation of $n+1$. For example, $3+3+1$ is a representation of $7$. Adding a $1$ gives $3+3+1+1$: a representation of $8$.

Are all of the representations that we obtain in this way different?

Since every representation of $n$ can be used to create a representation of $n+1$ in this way, then there are at least as many representations of $n+1$ as there are of $n$, so $F(n+1)\geq F(n)$. This makes sense from our earlier examples of $F(5)$ and $F(6)$.

Next, we will show that in fact $F(n+1)\geq F(n)+1$ by finding one additional representation of $n+1$ not described above.

We'll do this by considering cases: where $n+1$ is odd and where $n+1$ is even. Considering cases is probably not too surprising given the parity involved.

We want to try to find a representation of $n+1$ that is not included in the list of representations created by just adding a $1$ to those for $n$.

**Case 1:** $n+1$ is odd.

Can you come up with such a representation?

Since $n+1$ is odd, then $n+1$ is a representation of itself.

Since this representation of $n+1$ does not include a $1$ (because $n\gt 3$), then it must be a new representation not created by adding a $1$ to a representation of $n$ as described above.

Therefore, if $n+1$ is odd, then $F(n+1)\geq F(n)+1$ and so $F(n+1)\gt F(n)$.

**Case 2:** $n+1$ is even.

What can we do here?

One way to do this would be to note that $n + 1 = n - 2 + 3$. Let's figure out some details and make sure this works.

Since $n+1$ is even, then $n$ is odd. Since $n$ is odd and $n\gt 3$, then $n\geq 5$.

Since $n$ is odd and $n\geq 5$, then $n-2$ is odd and $n-2\geq 3$.

Since $n+1=(n-2)+3$ and $n-2\geq 3$, then $(n-2)+3$ is a representation of $n+1$ that does not include a $1$.

Since this representation of $n+1$ doesn't include a $1$, then it must be a new representation not created by adding a $1$ to a representation of $n$ as described above.

Therefore, if $n+1$ is even, then $F(n+1)\geq F(n)+1$ and so $F(n+1)\gt F(n)$.

Thus, for all integers $n\gt 3$, $F(n+1)\gt F(n)$. $\square$

I'm not going to work through a solution to part c here, but I will leave you with a question: How can you get representations of $2n$ from representations of $n$?

This ends our lesson on thinking inductively.
