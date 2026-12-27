---
title: "Find an invariant"
source: "https://courseware.cemc.uwaterloo.ca/40/123/assignments/1032"
course: "Problem Solving and Mathematical Discovery"
---

# Find an invariant

## Written solution — Problem 67

!!! info ""

    **Problem 67**

    The digits of the positive integer $n$ include no $9$s, exactly four $8$s, exactly three $7$s, exactly two $6$s, and some other digits. If the sum of the digits of $n$ is $104$ and the sum of the digits of $2n$ is $100$, how many times does the digit $5$ occur in $n$?

??? success "Solution"

    Let $S(n)$ represent the sum of the digits of $n$ and let $S(2n)$ represent the sum of the digits of $2n$.

    In the table below, we make a claim about how each digit of $n$ contributes to $S(2n)$. We use the data in the table to answer the question, following which we justify the data in the table:

    | Digit in $n$ | $2$ $\times$ Digit | Contribution to $S(2n)$ |
    | --- | --- | --- |
    | $0$ | $0$ | $0$ |
    | $1$ | $2$ | $2$ |
    | $2$ | $4$ | $4$ |
    | $3$ | $6$ | $6$ |
    | $4$ | $8$ | $8$ |
    | $5$ | $10$ | $1 + 0 = 1$ |
    | $6$ | $12$ | $1 + 2 = 3$ |
    | $7$ | $14$ | $1 + 4 = 5$ |
    | $8$ | $16$ | $1 + 6 = 7$ |
    | $9$ | $18$ | $1 + 8 = 9$ |

    We know that the digits of $n$ include no $9$s, exactly four $8$s, exactly three $7$s, and exactly two $6$s. These digits contribute $4\cdot 8 + 3 \cdot 7 + 2 \cdot 6 = 65$ to $S(n)$, leaving a sum of $104 - 65 = 39$ for the remaining digits.

    Suppose that $n$ includes $m$ $5$s.

    These $5$s contribute $5m$ to $S(n)$, so the remaining $39-5m$ come from the digits $0$ to $4$.

    Consider now the digits of $2n$.

    The table above shows that the $9$s, $8$s, $7$s and $6$s each contribute $9$, $7$, $5$, and $3$, respectively, to $S(2n)$. Since the digits of $n$ include no $9$s, four $8$s, three $7$s, and two $6$s, then these digits contribute $4\cdot 7 + 3 \cdot 5 + 2 \cdot 3 = 49$ to $S(2n)$.

    Each $5$ in $n$ contributes $1$ to $S(2n)$, so the $m$ $5$s in $n$ contribute $m \cdot 1 = m$ to $S(2n)$.

    The digits $0$ to $4$ each contribute twice as much to $S(2n)$ as they do to $S(n)$, so the sum of the their contributions to $S(2n)$ is twice the sum of their contributions to $S(n)$.

    Since the sum of their contributions to $S(n)$ is $39-5m$, then the sum of their contributions to $S(2n)$ is $2(39-5m)$.

    Since $S(2n)=100$, then $49 + m + 2(39-5m) = 100$.

    Therefore, $127 - 9m = 100$ and so $9m = 27$ or $m=3$.

    That is, the digits of $n$ include three $5$s.

    We must still justify the data in the table above.

    Suppose that $n$ ends with the digits $dcba$. That is, $n = \cdots dcba$.

    Then we can write $n = \cdots +1000d+ 100c + 10b + a$.

    Then $2n = \cdots + 1000(2d)+100(2c)+10(2b)+(2a)$. The difficulty in determining the digits of $2n$ is that each of $2d$, $2c$, $2b$ and $2a$ may not be a single digit.

    We use the notation $u(2a)$ and $t(2a)$ to represent the units digit and tens digit of $2a$, respectively.

    Note that $u(2a)$ is one of $0$, $2$, $4$, $6$, or $8$, and $t(2a)$ is $0$ or $1$.

    We define $u(2b), t(2b), u(2c), t(2c), u(2d), t(2d)$ similarly.

    Note that $2a=10\cdot t(2a)+u(2a)$ and $2b = 10\cdot t(2b)+u(2b)$ and $2c = 10\cdot t(2c)+u(2c)$ and $2d = 10\cdot t(2d)+u(2d)$.

    Thus,

    $$
    \begin{align*} 2n &=& \cdots +1000(10\cdot t(2d)+u(2d))+ 100(10\cdot t(2c)+u(2c))\\ &&\hspace{3cm} + 10(10\cdot t(2b)+u(2b)) + (10\cdot t(2a)+u(2a))\\ &=& \cdots + 1000(u(2d)+t(2c))+ 100(u(2c)+t(2b))+10(u(2b)+t(2a)) + u(2a) \end{align*}
    $$

    Since $u(2a),u(2b),u(2c),u(2d) \leq 8$ and $t(2a),t(2b),t(2c),t(2d) \leq 1$, then each of $u(2d)+t(2c)$ and $u(2c)+t(2b)$ and $u(2b)+t(2a)$ and $u(2a)$ is a single digit, so these are the thousands, hundreds, tens and units digits, respectively, of $2n$.

    Thus, the sum of the digits of $2n$ is

    $$
    \begin{align*} u(2a)+(u(2b)+t(2a)) + (u(2c)+t(2b)) + (u(2d)+t(2c))+\cdots &=& \\ &&\hspace{-7cm}(t(2a)+u(2a))+(t(2b)+u(2b))+(t(2c)+u(2c))+\cdots \end{align*}
    $$

    The above argument extends to the remaining digits of $n$.

    In other words, if $r$ is a digit in $n$, then its contribution to the sum of the digits of $2n$ is the sum of the tens and units digits of $2r$.

    Therefore, the digits of $n$ contribute to the sum of the digits of $2n$ as outlined in the table above. $\square$

We've previously talked about working backwards and about working forwards, both by finding a pattern and working inductively.

In some problems, there is something fundamental that does not change as other things vary. Often, identifying this invariant is a good way to work towards a solution.

For example, in Problem 58, we saw that the number of **line-ends** did not vary as the colours of the dots (and hence of the line segments) changed. This allowed us to find a relationships between the colours of the dots and the number of line segments of various colours.

In some problems, it will be more obvious than in others that finding an invariant is helpful. We won't spend much time on this particular technique, but I want you to be aware of this.

!!! info ""

    **Problem 66**

    Square $WXYZ$ has side length $6$ and is drawn, as shown, completely inside a larger square $EFGH$ with side length $10$, so that the squares do not touch and so that $WX$ is parallel to $EF$ and both are located at the top of their respective squares.

    ![Line segments EW, FX, GY, and HZ are also drawn creating 4 trapezoids between the two squares.](../../../assets/cemc/problem-solving/c099eca0-problem66.svg)

    Prove that the sum of the areas of trapezoid $EFXW$ and trapezoid $GHZY$ does not depend on the position of $WXYZ$ inside $EFGH$.

Problem 66 falls into the more obvious invariant category, partially because the problem tells us that there is an invariant.

Here, the problem text explicitly uses the key phrase, "does not depend," and tells us that the sum of the areas of the two trapezoids doesn't change. This, of course, means that the sum of these areas is an invariant. But it doesn't help us know how to show this, so we might need to find another invariant of these two trapezoids that will allow us to look at this area.

## Playing with the problem

Try moving the square $WXYZ$ around inside the square $EFGH$ by dragging the point $Z$ to move the inner square around.

Do you see a property of the trapezoids that is invariant? Certainly, the lengths of the bases is invariant (these are the side lengths of the two squares), but this doesn't get us all of the way there. Do you see something else?

<div class="applet" style="aspect-ratio: 470 / 368"><iframe src="https://www.geogebra.org/material/iframe/id/cFqVpSPb/width/470/height/368/border/888888/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/cFqVpSPb)

**Interaction description:** For example, square $WXYZ$ could be located so that trapezoid $EFXW$ has height $2.5$ and trapezoid $GHZY$ has height $1.5$; or square $WXYZ$ could be located so that trapezoid $EFXW$ has height $1$ and trapezoid $GHZY$ has height $3$; or square $WXYZ$ could be located so that trapezoid $EFXW$ has height $3.4$ and trapezoid $GHZY$ has height $0.6$; and so on.

## Narrated solution

Suppose that the parallel line segments $EF$ and $WX$ are a distance of $x$ apart. This means that the height of trapezoid $EFXW=h_1=x$.

![](../../../assets/cemc/problem-solving/71943654-problem66-s1.svg)

Since the side length of square $EFGH$ is $10$ and the side length of square $WXYZ$ is $6$, then the distance between parallel line segments $ZY$ and $HG$ (on the bottom) is $10-6-x =4-x$. This means that the height of trapezoid $GHZY=h_2=4-x$

![](../../../assets/cemc/problem-solving/6dc5f574-problem66-s2.svg)

This means that the sum of the heights of the two trapezoids is always $h_1+h_2 = x+(4-x)$, which is $4$.

How will this help? Recall that the area of a trapezoid equals $\frac{1}{2}$ $\times$ its height $\times$ the sum of the lengths of the parallel sides. Thus,

$$
\begin{align*} \text{Area of trapezoid }EFXW &=\frac{1}{2}x(EF+WX)\\ &=\frac{1}{2}x(10+6)\\ &=8x \end{align*}
$$

Also,

$$
\begin{align*} \text{Area of trapezoid }GHZY &=\frac{1}{2}(4-x)(HG+ZY)\\ &=\frac{1}{2}(4-x)(10+6)\\ &=32-8x \end{align*}
$$

Therefore, the sum of the areas of trapezoids $EFXW$ and $GHZY$ is $8x+(32-8x)=32$.

We could have also written this sum as $\frac{1}{2}(10+6)h_1 + \frac{1}{2}(10+6)h_2 = \frac{1}{2}(10+6)(h_1+h_2)=8(4)=32$.

Recall that $h_1+h_2=4$, always. This last calculation highlights the invariant really nicely.

This sum is a constant and does not depend on the position of the inner square within the outer square, as required. $\square$

!!! info ""

    **Problem 67**

    The digits of the positive integer $n$ include no $9$s, exactly four $8$s, exactly three $7$s, exactly two $6$s, and some other digits. If the sum of the digits of $n$ is $104$ and the sum of the digits of $2n$ is $100$, how many times does the digit $5$ occur in $n$?

In this problem, it is much less clear as to where, or how to find an invariant.

## Rough work

Because it's really not clear how to proceed, let's try a couple of examples to see if we can find a connection between the sum of the digits of $n$, and the sum of the digits of $2n$.

The examples that you see here aren't chosen to meet the criteria of the problem (to meet the hypotheses) but they will hopefully allow us to figure out a little bit about what goes on when we multiply an integer by $2$.

**Example 1:** $n = 24\,301$

$$
\begin{array}{cccccc} &2&4&3&0&1\\ \times&&&&&2 \\ \hline &4&8&6&0&2 \end{array}
$$

Thus, $2n=48\,602$.

**Example 2:** $n = 347\,065$

$$
\begin{array}{ccccccc} &3&4&7&0&6&5\\ \times&&&&&&2 \\ \hline &6&9&4&1&3&0 \end{array}
$$

Thus, $2n=694\,130$.

Let $S(n)$ be the sum of the digits of the integer $n$.

Then

$$
S(24\,301)=10
$$

and

$$
S(48\,602) = 20
$$

Also

$$
S(347\,065)=25
$$

and

$$
S(694\,130)=23
$$

The first example suggests that $S(2n)$ might be twice $S(n)$, but the second example doesn't uphold that theory.

There doesn't seem to be a great connection at the level of the whole integer.

Let's go down a level to look at the individual digits. What can we see here?

So let's look at the digits of $347\,065$, and the digits of double that number, $694\,130$.

Re-write $694\,130$ in a non-standard way: $6$ we'll leave as is, $9$ we'll write as $8+1$, $4$ we'll leave as is, $1$ we'll write as $0+1$, $3$ we'll write as $2+1$, and the $0$ we'll leave as is giving us

$$
6(8+1)4(0+1)(2+1)0
$$

Why do we do this? Well, if you read the digits from left to right in this new way of writing things, and kind of ignore the brackets in clever ways along the way, you could read these digits ("digits" perhaps in quotes) as $6, 8, 14, 0, 12, 10$. And those integers that I've just read off are double of the numbers $3, 4, 7, 0, 6, 5$. here, we can see:

$$
\begin{align*} 3 \times 2 &= 6 & 4 \times 2 & = 8 & 7 \times 2 & = 14 & 0 \times 2 &= 0 & 6 \times 2 & = 12 & 5 \times 2 & = 10 \end{align*}
$$

Take a minute to think about this.

We might guess, based on this, that $0,1,2,3,4$ in $n$ contribute $0,2,4,6,8$ to the sum of the digits in $2n$ and $5,6,7,8,9$ will contribute $1+0,1+2,1+4,1+6,1+8$ to the sum of the digits of $2n$.

Does the carrying ever get in the way? In other words, does the carry ever effect the next digit enough to change this pattern?

## Narrated solution

Let $S(n)$ represent the sum of the digits of $n$, and let $S(2n)$ represent the sum of the digits of $2n$.

In the table below, we make a claim about how each digit of **$n$** contributes to **$S(2n)$**. We use the data in the table to answer the question.

| Digit in $n$ | $2$ $\times$ Digit | Contribution to $S(2n)$ |
| --- | --- | --- |
| $0$ | $0$ | $0$ |
| $1$ | $2$ | $2$ |
| $2$ | $4$ | $4$ |
| $3$ | $6$ | $6$ |
| $4$ | $8$ | $8$ |
| $5$ | $10$ | $1 + 0 = 1$ |
| $6$ | $12$ | $1 + 2 = 3$ |
| $7$ | $14$ | $1 + 4 = 5$ |
| $8$ | $16$ | $1 + 6 = 7$ |
| $9$ | $18$ | $1 + 8 = 9$ |

The following information is our invariance.

We know that the digits of $n$ include no $9$s, exactly four $8$s, exactly three $7$s, exactly two $6$s. These digits contribute $4\cdot 8 + 3 \cdot 7 + 2 \cdot 6 = 65$ to the sum of the digits of $n$ ($S(n)$), leaving a sum of $104 - 65 = 39$ for the remaining digits.

Suppose that the integer $n$ includes $m$ 5s. These $5$s contribute $5m$ to $S(n)$, so the remaining $39-5m$ come from the digits $0$ to $4$. And we know that some of these digits occur in the number. What is special about these digits $0$ to $4$ as compared to the other digits?

Consider now the digits of $2n$. The table above shows that the $9$s, $8$s, $7$s, $6$s each contribute $9$, $7$, $5$, and $3$ respectively to $S(2n)$. Since the digits of $n$ include no $9$s, exactly four $8$s, exactly three $7$s, exactly two $6$s, then these digits contribute $4\cdot 7 + 3 \cdot 5 + 2 \cdot 3 = 49$ to $S(2n)$.

Each $5$ in $n$ contributes $1$ to $S(2n)$, so the $m$ $5$s in $n$ contribute $m$ to $S(2n)$.

The digits $0$ to $4$ each contribute twice as much to $S(2n)$ as they do to $S(n)$, so the sum of their contributions to $S(2n)$ is twice the sum of their contributions to $S(n)$. Since the sum of their contributions to $S(n)$ is $39-5m$, then the sum of their contributions to $S(2n)$ is $2(39-5m)$.

This information is summarized in the following table:

| Digits | Contribution to $S(n)$ | Contribution to $S(2n)$ |
| --- | --- | --- |
| no $9$s, four $8$s,<br> three $7$s, two $6$s | $4\cdot 8 + 3 \cdot 7 + 2 \cdot 6 = 65$ | $4\cdot 7 + 3 \cdot 5 + 2 \cdot 3 = 49$ |
| $m$ $5$s | $5m$ | $m$ |
| $0$s, $1$s, $2$s, $3$s, $4$s | $104 - 65 -5m = 39 -5m$ | $2(39-5m)$ |

Then,

$$
\begin{align*} S(2n) & = 100\\ 49 + m + 2(39-5m) & = 100\\ 127 - 9m & = 100 \\ m & = 3 \end{align*}
$$

Therefore, the digits of $n$ include three $5$s. $\square$

This is a problem where we seemed not to have enough information, but we do, in fact, have enough.

Here are two questions to think about before moving on.

<!-- -->

1.  Can you construct an example that satisfies these criteria to double check that what we've done is correct?
2.  Can you justify the data in the table more formally?

## Written solution

See the side navigation for a formal written solution to Problem 67.
