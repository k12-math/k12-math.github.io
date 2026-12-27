---
title: "Lesson 2: The General Term"
source: "https://courseware.cemc.uwaterloo.ca/27/69/assignments/531"
course: "Grade 7/8 Mathematics"
---

# Lesson 2: The General Term

## Try This

### Example 1

One reason we study patterns is because we are interested in what the first few terms of a sequence can tell us about later terms.

!!! info ""

    Consider the sequence

    $7,~48,~89,~130, \ldots$

    This sequence represents the number of friendship bracelets sold in the $1^{st}$, $2^{nd}$, $3^{rd}$, and $4^{th}$month of sales. If sales were to continue in this manner, how many bracelets can we anticipate selling in the $12^{th}$ month?

??? success "Solution"

    In order to find the sales in the $12^{th}$ month, we would need to identify the pattern rule and use it to extend the sequence.

    The pattern rule for this sequence is: Start at $7$ and add $41$ each time.

    Extending the sequence we have

    $7,~48,~89,~130,~171,~212,~253,~294,~335,~376,~417,~458, \ldots$

    So if the pattern represented by the sequence continued, we anticipate selling $458$ bracelets in the $12^{th}$ month.

    But why would we be interested in this information? For example, why would we care how many bracelets we might sell eight months from now?

    Predictions using patterning allows a business to

    <!-- -->

    -   order the correct amount of materials, and
    -   schedule enough staff to make and sell the bracelets.

### Limitations of Pattern Rules

But what if we want to go further? What if we need to find the $1000^{th}$ term in the same sequence?

$7,~48,~89,~130, \ldots$

Does the pattern rule provide us with an efficient method to find the $1000^{th}$ term?

We could eventually get there, but it would take us a significant amount of work.

To find the $1000^{th}$ term, we would need the $999^{th}$ term. But to find the $999^{th}$, we would need the $998^{th}$ term. Do you see where this is going to lead? We would actually have to find all $1000$ terms.

$1^{st} \text{ term},{\leftarrow} 2^{nd} \text{ term},{\leftarrow} 3^{rd} \text{ term} {\leftarrow}, \ldots ,{\leftarrow} 998^{th} \text{ term},{\leftarrow} 999^{th} \text{ term},{\leftarrow} 1000^{th} \text{ term}$

It seems like there must be a better method than that!

### Lesson Goals

<!-- -->

-   Define the general term of a sequence.
-   Explore the relationship between the term number and the term itself.
-   Extend sequences using their general terms.

### Try This!

Let's try this to get us started.

Consider the following sequence composed of pieces of wood.

[:material-image-outline: Figure: The first image contains 3 pieces of wood. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/PR1/02/P0/wood-planks_1.svg){ .figure-link }[:material-image-outline: Figure: The second image contains 4 pieces of wood. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/PR1/02/P0/wood-planks_2.svg){ .figure-link }[:material-image-outline: Figure: The third image contains 5 pieces of wood. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Gr78000/units/PR1/02/P0/wood-planks_3.svg){ .figure-link }

<small>Source: Wood - Kittisak\_Taramas/iStock/Getty Images Plus</small>

How many pieces of wood are required to make the $100^{th}$ image?

<small>Think about this problem, then move on to the next part of the lesson.</small>

## The General Term of a Sequence

### Example 2

!!! info ""

    $6,~ 7,~ 8, ~9, \ldots$ represents the number of triangles in each term of the following image sequence.

    ![Term 1 has 6 triangles, term 2 has 7 triangles and term 3 has 8 triangles.](../../../assets/cemc/grade-7-8-mathematics/78d79e1a-ex1-triangles.svg)

    What is the pattern rule for this sequence of numbers?

Take a moment and try this problem on your own.

??? success "Solution"

    Recall that sequences are helpful because they convey information about a pattern without explicitly writing it.

    This sequence has the following pattern rule: Start at $6$ and add $1$ each time.

    The pattern rule has its limitations:

    <!-- -->

    -   It is wordy and it takes some time to write it out and to explain it clearly.
    -   It is recursive:

    e.g., to find the $5^{th}$ term, you need to find the $4^{th}$ term, to find the $4^{th}$ term, you need to find the $3^{rd}$ term, and so on.

### The General Term

Instead of using the pattern rule, we can describe the relationship between the **term number** and the **term itself**.

This is another way to describe a pattern.

!!! info ""

    The **general term** describes any value in a sequence based on its position in the sequence.

### Finding the General Term

So let's look back to the sequence in our first example.

$6, ~7, ~8,~ 9, \ldots$

General Term: term number $+~5$

How did we come up with the general term of this sequence? Where did that come from? Let's take a look.

I started by putting information that I had into a table. For this example, I'm going to draw my table horizontally so that I have more space. I put my term numbers in the first row and then pair each of the term numbers with the corresponding number of triangles.

|   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ |   |   |   |   |   |   |
| Number of<br> Triangles | $6$ | $7$ | $8$ | $9$ |   |   |   |   |   |   |

When we come up with the pattern rule, we look strictly at the numbers in the second row. And the pattern rule explains how we get from one number to the next.

Pattern Rule: Start at $6$ and add $1$ each time.

$6,{\overset{+1}{\longrightarrow}} 7, {\overset{+1}{\longrightarrow}} 8,{\overset{+1}{\longrightarrow}} 9, \ldots$

The general term looks instead at the columns in the table and considers the relationship between the term number and the value in the sequence.\
Let's take a look at that first column with the Term Number being $1$ and the Number of Triangles being $6$. Notice that $6$ is $5$ more than $1$. \
In the second column, with the Term Number being $2$ and the Number of Triangles being $7$, $7$ is $5$ more than $2$. \
We can easily check that this observation is true for the other columns with Term Number $3$ and $4$ and their respective Number of Triangles being $8$ and $9$ in our table. Notice that $8$ is $5$ more than $3$, and $9$ is $5$ more than $4$.

|   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ |   |   |   |   |   |   |
| Number of<br> Triangles | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 6 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 7& \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 8 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 9 & \end{aligned}$ |   |   |   |   |   |   |

So let's see if we can use this to extend. If the term number is $10$, then maintaining the pattern means that the number of triangles is going to be $5$ more than $10$. $10$ plus $5$ is equal to $15$.

|   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ | $\cdots$ | $10$ |   |   |   |   |
| Number of<br> Triangles | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 6 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 7& \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 8 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 9 & \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 15 \end{aligned}$ |   |   |   |   |

If the term number is $17$, then the number of triangles would be $17$ plus $5$, which is equal to $22$. We've just found the $17^{th}$ number in the sequence without ever looking at the $16^{th}$ number.

|   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ | $\cdots$ | $10$ | $\cdots$ | $17$ |   |   |
| Number of<br> Triangles | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 6 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 7& \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 8 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 9 & \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 15 \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 22 \end{aligned}$ |   |   |

This is something that the pattern rule never allowed us to do. We can now generalize this for any term number. For any term number, we would add $5$ to determine the number of triangles. Therefore, the number of triangles would be the term number $+~5$.

|   |   |   |   |   |   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $4$ | $\cdots$ | $10$ | $\cdots$ | $17$ | $\cdots$ | term number |
| Number of<br> Triangles | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 6 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 7& \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 8 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 9 & \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 15 \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+5}} \\ 22 \end{aligned}$ | $\cdots$ | term number $+~5$ |

## Finding the General Term of a Sequence

### Example 3

Let's continue and take a look at another example.

!!! info ""

    $4,~5,~6,~7, \ldots$ represents the number of dots in each term of following image sequence.

    ![](../../../assets/cemc/grade-7-8-mathematics/b2a68338-ex2-dots.svg)

    What is the general term?

??? success "Solution"

    Our first step is to use a table to pair each number in the sequence with its term number. Again, I'm going to do this using a horizontal table so that I can fit everything nicely. Inputting the information that we have, term $1$ has $4$ dots, term $2$ has $5$ dots, term $3$ has $6$ dots, and term $4$ has $7$ dots.

    |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Term Number | $1$ | $2$ | $3$ | $4$ |   |   |   |   |   |   |
    | Number of Dots | $4$ | $5$ | $6$ | $7$ |   |   |   |   |   |   |

    Now to find the general term, we must consider the number of dots in relation to the term number. \
    Notice, in the first column, with Term Number $1$ and the Number of Dots being $4$, $1$ plus $3$ is equal to $4$. \
    In the second column, with Term Number $2$ and the Number of Dots being $5$, $2$ plus $3$ is equal to $5$.\
    In the third column, with Term Number $3$ and the Number of Dots being $6$, $3$ plus $3$ is equal to $6$.\
    And in the fourth column, with Term Number $4$ and the Number of Dots being $7$, $4$ plus $3$ is equal to $7$.

    |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Term Number | $1$ | $2$ | $3$ | $4$ |   |   |   |   |   |   |
    | Number of Dots | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 4 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 5 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 6 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 7 & \end{aligned}$ |   |   |   |   |   |   |

    If we were to continue this pattern, the $8^{th}$ term would have $8$ plus $3$, which is equal to $11$ dots. Another example is the $15^{th}$ term would have $15$ plus $3$, which is equal to $18$ dots.

    |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Term Number | $1$ | $2$ | $3$ | $4$ | $\cdots$ | $8$ | $\cdots$ | $15$ |   |   |
    | Number of Dots | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 4 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 5 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 6 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 7 & \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 11 \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}}\\ 18 \end{aligned}$ |   |   |

    So for any term number, the result, or the number of dots would be the term number $+~3$.

    |   |   |   |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
    | Term Number | $1$ | $2$ | $3$ | $4$ | $\cdots$ | $8$ | $\cdots$ | $15$ | $\cdots$ | term number |
    | Number of Dots | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 4 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 5 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 6 & \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 7 & \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}} \\ 11 \end{aligned}$ | $\cdots$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+3}}\\ 18 \end{aligned}$ | $\cdots$ | term number $+~3$ |

    Therefore, the general term is term number $+~3$

### Check Your Understanding 1

#### Question

Select the general term for the sequence to complete the following table.

|   |   |   |   |   |   |
| --- | --- | --- | --- | --- | --- |
| Term Number | $1$ | $2$ | $3$ | $\cdots$ | term number |
| Number of Dots | $12$ | $13$ | $14$ | $\cdots$ |   |

<!-- -->

a.  term number $+~12$
b.  term number $+~11$
c.  term number $+~10$
d.  term number $+~13$

??? success "Answer"

    <!-- -->

    b.  term number $+~11$

    **Feedback**

    Look at the table of values and think about how you can calculate each term value using its term number.

    We know $11$ is added to each term number to get its corresponding term value. That tells us the general term is "term number $+~11$."

### Example 4

!!! info ""

    Consider the sequence

    $12,~13,~14,~15, \ldots$

    What is the general term?

Take a moment and try this problem on your own.

??? success "Solution"

    Our first step is to use a table to pair each number in the sequence with its term number. This time, let's do our work in a vertical table to show that the process is exactly the same.

    In the first column, we put the term number. And since we are working with a sequence of numbers, we label the second column Term Value to describe the value of each term. \
    Term $1$ has a value of $12$. Term $2$ has a value of $13$. Term $3$ has a value of $14$. And term $4$ has a value of $15$.

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | $12$ |
    | $2$ | $13$ |
    | $3$ | $14$ |
    | $4$ | $15$ |

    To find the general term, we must consider the term value in relation to the term number.\
    Notice in the first row, with term $1$ and a term value of $12$, that $1$ plus $11$ is equal to $12$.\
    In the second row, with term $2$ and a term value of $13$, $2$ plus $11$ is equal to $13$.\
    In the third row, with term $3$ and a term value of $14$, $3$ plus $11$ is equal to $14$.\
    And in the fourth row, with term $4$ and a term value of $15$, $4$ plus $11$is equal to $15$.

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | ${\overset{+11}{\longrightarrow}} \quad 12$ |
    | $2$ | ${\overset{+11}{\longrightarrow}} \quad 13$ |
    | $3$ | ${\overset{+11}{\longrightarrow}} \quad 14$ |
    | $4$ | ${\overset{+11}{\longrightarrow}} \quad 15$ |

    Continuing this pattern, the $6^{th}$ term would have a value of $6$ plus $11$, which is equal to $17$.\
    And the $12^{th}$ term would have a value of $12$ plus $11$, which is equal to $23$.

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | ${\overset{+11}{\longrightarrow}} \quad 12$ |
    | $2$ | ${\overset{+11}{\longrightarrow}} \quad 13$ |
    | $3$ | ${\overset{+11}{\longrightarrow}} \quad 14$ |
    | $4$ | ${\overset{+11}{\longrightarrow}} \quad 15$ |
    | $\vdots$ | $\vdots$ |
    | $6$ | ${\overset{+11}{\longrightarrow}} \quad 17$ |
    | $\vdots$ | $\vdots$ |
    | $12$ | ${\overset{+11}{\longrightarrow}} \quad 23$ |

    So for any Term Number in the first column, the value in the second column would be the term number $+~11$.

    | Term Number | Term Value |
    | --- | --- |
    | $1$ | ${\overset{+11}{\longrightarrow}} \quad 12$ |
    | $2$ | ${\overset{+11}{\longrightarrow}} \quad 13$ |
    | $3$ | ${\overset{+11}{\longrightarrow}} \quad 14$ |
    | $4$ | ${\overset{+11}{\longrightarrow}} \quad 15$ |
    | $\vdots$ | $\vdots$ |
    | $6$ | ${\overset{+11}{\longrightarrow}} \quad 17$ |
    | $\vdots$ | $\vdots$ |
    | $12$ | ${\overset{+11}{\longrightarrow}} \quad 23$ |
    | $\vdots$ | $\vdots$ |
    | term number | term number $+~11$ |

    Therefore, the general term of the sequence is term number $+~11$

### Check Your Understanding 2

#### Question

Find the general term of the following sequence.

$5,~6,~7,~8, \ldots$

??? success "Answer"

    General Term: term number $+~4$

    **Feedback**

    Represent this sequence using a table and then consider the term value in relation to the term number.

    | **Term Number** | **Term Value** |
    | --- | --- |
    | $1$ | ${\xrightarrow{+4}} \quad 5$ |
    | $2$ | ${\xrightarrow{+4}} \quad 6$ |
    | $3$ | ${\xrightarrow{+4}} \quad 7$ |
    | $4$ | ${\xrightarrow{+4}} \quad 8$ |

    Notice, the term value is always equal to the term number $+~4$.

    Therefore, the general term of the sequence is term number $+~4$.

## Extending Sequences Using the General Term

### Example 5

!!! info ""

    $5,~6,~7,~8, \ldots$ represents the number of squares in each term of the following sequence.

    ![Term 1 has 5 squares, term 2 has 6 squares, term 3 has 7 squares and term 4 has 8 squares.](../../../assets/cemc/grade-7-8-mathematics/4672b434-ex4-squares.svg)

    <!-- -->

    a.  Find the general term.
    b.  How many squares are needed to make the $60^{th}$ term in the sequence.

??? success "Solution"

    <!-- -->

    a.  To find the general term, we take the same steps that we have previously done. First, we use a table to pair each number in the sequence with its term number.\
        Term $1$ has $5$ squares. Term $2$ has $6$ squares. Term $3$ has $7$ squares. And term $4$ has $8$ squares.

        |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- |
        | Term Number | $1$ | $2$ | $3$ | $4$ |   |   |
        | Number of Squares | $5$ | $6$ | $7$ | $8$ |   |   |

        To find the general term, we must consider the number of squares in relation to the term number.\
        Notice in the first column, with Term Number $1$ and the Number of Squares being $5$, that $1$ plus $4$ is equal to $5$.\
        And the second column, with Term Number $2$ and the Number of Squares being $6$, $2$ plus $4$ is equal to $6$.\
        In the third column, with Term Number $3$ and the Number of Squares being $7$, $3$ plus $4$ is equal to $7$.\
        And in the fourth column, with Term Number $4$ and the Number of Squares being $8$, $4$ plus $4$ is equal to $8$.

        |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- |
        | Term Number | $1$ | $2$ | $3$ | $4$ |   |   |
        | Number of Squares | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 5 \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 6 \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 7 \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 8 \end{aligned}$ |   |   |

        Continuing this pattern for any term number in the first row, the result in the second row would be the term number plus $4$. As a result, the general term of this sequence is the term number$+~4$.

        |   |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- | --- |
        | Term Number | $1$ | $2$ | $3$ | $4$ | $\cdots$ | term number |
        | Number of Squares | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 5 \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 6 \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 7 \end{aligned}$ | $\begin{aligned} {\large\downarrow} & {\scriptsize{+4}} \\ 8 \end{aligned}$ | $\cdots$ | term number $+~4$ |

    b.  Now comes the new part. We want to use our general term, "term number $+~4$," to figure out how many squares are needed to make the $60^{th}$ term. We are given that the term number is $60$, and we now know the general term. So to find how many squares are needed to make the $60^{th}$ term, we need to combine those two pieces of information.\
        Consider the general term with $60$ as the term number. When we do this,

        $\begin{aligned} \text{term number} + 4 & \;=60 + 4 \\ &\;= 64 \end{aligned}$

        Therefore, the $60^{th}$ term in the sequence has $64$ squares.

### Example 6

Let's try another example.

!!! info ""

    Consider the sequence

    $10,~11,~12,~13, \ldots$

    <!-- -->

    a.  Find the general term.
    b.  Use the general term to find the value of the $1000^{th}$ term in the sequence.

Take a moment and try this problem on your own.

??? success "Solution"

    <!-- -->

    a.  Our first step is to use a table to pair each term value with its term number.\
        Term $1$ has a value of $10$.\
        Term $2$ has a value of $11$.\
        Term $3$ has a value of $12$.\
        And term $4$ has a value of $13$.

        | Term Number | Term Value |
        | --- | --- |
        | $1$ | $10$ |
        | $2$ | $11$ |
        | $3$ | $12$ |
        | $4$ | $13$ |

        To find the general term, we must consider the term value in relation to the term number.\
        Look in the first row, with Term Number $1$ and a Term Value of $10$, notice that $1$ plus $9$ is equal to $10$.\
        In the second row, with Term Number $2$ and a Term Value of $11$, $2$ plus $9$ equal to $11$.\
        In the third row, with Term Number $3$ and a Term Value of $12$, $3$ plus $9$ is equal to $12$.\
        And in the fourth row, with Term Number $4$ and a Term Value of $13$, $4$ plus $9$ is equal to $13$.

        | Term Number | Term Value |
        | --- | --- |
        | $1$ | ${\overset{+9}{\longrightarrow}} \quad \ 10$ |
        | $2$ | ${\overset{+9}{\longrightarrow}} \quad \ 11$ |
        | $3$ | ${\overset{+9}{\longrightarrow}} \quad \ 12$ |
        | $4$ | ${\overset{+9}{\longrightarrow}} \quad \ 13$ |

        Continuing this pattern for any term number in the first column, the term value in the second column would be the term number plus $9$. Therefore, the general term is the term number $+~ 9$.

        | **Term Number** | Term Value |
        | --- | --- |
        | $1$ | ${\overset{+9}{\longrightarrow}} \quad \ 10$ |
        | $2$ | ${\overset{+9}{\longrightarrow}} \quad \ 11$ |
        | $3$ | ${\overset{+9}{\longrightarrow}} \quad \ 12$ |
        | $4$ | ${\overset{+9}{\longrightarrow}} \quad \ 13$ |
        | $\vdots$ | $\vdots$ |
        | term number | term number $+~9$ |

    b.  Now we want to find the value of the $1000^{th}$ term. We are given that the term number is $1000$, and we now know the general term is "term number $+~9$". So to find the value of the $1000^{th}$ term, we want to combine these two pieces of information. To do this, consider the general term with $1000$ as the term number.

        $\begin{aligned} \text{term number} + 9 &\;= 1000 + 9\\ &\;= 1009 \end{aligned}$

        Therefore, the $1000^{th}$ term in the sequence has a value of $1009$.

### Check Your Understanding 3

#### Question

Determine the general term and then use it find the value of the $27^{th}$ term in the following sequence.

$9,~10,~11,~12, \ldots$

??? success "Answer"

    $35$

    **Feedback**

    Represent this sequence using a table:

    |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- |
    | Term Number | $1$ | $2$ | $3$ | $4$ | $\cdots$ | term number |
    | Term Value | $9$ | $10$ | $11$ | $12$ | $\cdots$ | term number $+~8$ |

    Notice, the term value is always the term number $+~8$.

    Therefore, the general term of the sequence is term number $+~8$.

    To find the $27^{th}$ term in the sequence, we combine the term number $27$ and the general term.

    $\begin{aligned} \text{term number} + 9 &= 27 + 8 \\ &= 35 \end{aligned}$

    Thus, the $27^{th}$ term in the sequence has a value of $35$.

### Take It With You

$15,~14,~13, ~12, \ldots$ represents the number of stars in each term of the following image sequence.

![Term 1 has 15 stars, term 2 has 14 stars, term 3 has 13 stars and term 4 has 12 stars.](../../../assets/cemc/grade-7-8-mathematics/369a1f60-stars.svg)

Consider the following two questions.

<!-- -->

1.  What is the general term?
2.  Can this sequence continue forever?

## Exercises

1.  Jolie says, "The general term of a sequence is term number $+~20$." Does Jolie's statement contain enough information to describe the sequence? If so, what is the $8^{th}$ term in the sequence?

2.  Find the general term for each of the following sequences:

    <!-- -->

    a.  $31,~32,~33,~34, \ldots$
    b.  ![Term 1 has 3 hearts, term 2 has 4 hearts, term 3 has 5 hearts, and term 4 has 6 hearts.](../../../assets/cemc/grade-7-8-mathematics/e1544668-E-Q2.svg)

3.  Consider the following sequences:

    **Sequence 1**\
    $2,~3,~4,~5,~6,\ldots$

    **Sequence 2**\
    $10,~11,~12,~13,~14,\ldots$

    **Sequence 3**\
    $13,~14,~15,~16,~17,\ldots$

    <!-- -->

    a.  State the pattern rule and general term for each of the above sequences.
    b.  What do the three general terms have in common, and how do they differ?
    c.  Describe a procedure that will allow you to find the general term of any sequence that is similar to the three sequences given.

4.  A grandfather clock in Jodie's home chimes once at one o'clock, twice at two o'clock, and so on. If there are no chimes except for at the beginning of each hour, how many times does the clock chime during the $12$-hour period between 12:30 pm and 12:30 am?

5.  Alex is trying to fill his gold fish tank. After filling his tank for one hour it contained $5$ litres of water. The tank will gain $1$ litre of water each hour after that. That is, the tank will contain $6$ litres of water after two hours, $7$ litres of water after three hours, and so on.

    <!-- -->

    a.  Find the general term to describe how much water is in the tank after a certain "number of hours."
    b.  If the tank has a capacity of $20$ litres, how many hours will it take to fill the tank?

6.  A patient who is recovering from a heart attack is about to start a regular walking program. The patient is told to walk a distance of $3$ km in the first week, $4$ km in the second week, $5$ km in the third week, and so on, adding $1$ km every week.

    <!-- -->

    a.  Find the general term of the sequence representing the distance walked each week.
    b.  After the $10^{th}$ week, the patient is asked to maintain this distance for the remainder of the recovery. How far will the patient walk during the $10^{th}$ week, and every week thereafter?
    c.  What is the total distance that the patient will walk over the first $24$ weeks of the walking program?

7.  Consider the sequence that begins with the terms $-6,-5,-4,-3,\ldots$

    <!-- -->

    a.  What is a pattern rule for this sequence? Using this pattern rule, write the next four terms in the sequence.
    b.  Write the general term for this sequence. What is the $20^{th}$ term in this sequence?
    c.  What is the sum of the first $16$ terms in this sequence?

??? success "Answers and Solutions"

    1.  Jolie's description is sufficient. Using the general term she provided, we can use a table to find some term values in the sequence by assigning term numbers.

        |   |   |   |   |   |   |
        | --- | --- | --- | --- | --- | --- |
        | **Term Number** | $1$ | $2$ | $3$ | $4$ | $5$ |
        | **Term Value**<br> "$\text{term number} + 20$" | $\begin{aligned} &= 1 + 20 \\ &= 21 \end{aligned}$ | $\begin{aligned} &= 2 + 20 \\ &= 22 \end{aligned}$ | $\begin{aligned} &= 3 + 20 \\ &= 23 \end{aligned}$ | $\begin{aligned} &= 4 + 20 \\ &= 24 \end{aligned}$ | $\begin{aligned} &= 5 + 20 \\ &= 25 \end{aligned}$ |

        Therefore, Jolie is describing the sequence $21,~22,~23,~24,~25, \ldots$. The only thing we cannot know for sure is whether this sequence continues forever, or ends at a specific point.\
        To find the $8^{th}$ term in the sequence, we must substitute $\text{term number} = 8$ into the general term.

        $$
        \begin{align*} \text{term number} + 20 &= 8 + 20 & \text{since term number } =8 \\ &= 28 \end{align*}
        $$

        Therefore, the $8^{th}$ term in the sequence is $28$.

    2.  <!-- -->

        a.  Start by representing the sequence in a table. Then look for a relationship between the term number and the term value.

            | **Term Number** | **Term Value** |
            | --- | --- |
            | $1$ | $31$ |
            | $2$ | $32$ |
            | $3$ | $33$ |
            | $4$ | $34$ |
            | $\vdots$ | $\vdots$ |
            | $\text{term number}$ | $\text{term number} + 30$ |

            Therefore, the general term is $\text{term number} + 30$.

        b.  Start by representing the sequence in a table. Then look for a relationship between the term number and the number of hearts.

            | **Term Number** | **Term Value** |
            | --- | --- |
            | $1$ | $3$ |
            | $2$ | $4$ |
            | $3$ | $5$ |
            | $4$ | $6$ |
            | $\vdots$ | $\vdots$ |
            | $\text{term number}$ | $\text{term number} + 2$ |

            Therefore, the general term is $\text{term number} + 2$.

    3.  <!-- -->

        a.  &nbsp;

            | Sequence | Pattern Rule | General Term |
            | --- | --- | --- |
            | $2,~3,~4,~5,~6,\ldots$ | Start at $2$ and add $1$ each time. | $\text{term number} + 1$ |
            | $10,~11,~12,~13,~14,\ldots$ | Start at $10$ and add $1$ each time. | $\text{term number} + 9$ |
            | $13,~14,~15,~16,~17,\ldots$ | Start at $13$ and add $1$ each time. | $\text{term number} + 12$ |

        b.  All three general terms are written in the same format, meaning that they are all

            $$
            \text{term number} + \boxed{\phantom\square}
            $$

            The difference between the three general terms is the number that goes into the square, that is, the number that is being added to the term number.

        c.  <!-- -->

            i.  Use a table to write some terms of the sequence paired with their corresponding term numbers.
            ii. Determine $\boxed{\phantom\square}$, which is the difference between each term number and the corresponding term value.
            iii. Check the next few terms in the sequence to ensure the general term holds.
            iv. The general term is $\text{term number} + \boxed{\phantom\square}$.

    4.  A sequence can be used to represent the number of chimes that occur at the top of each hour and can be put in a table.

        | **Hour** | **Number of Chimes** |
        | --- | --- |
        | $1$ pm | $1$ |
        | $2$ pm | $2$ |
        | $3$ pm | $3$ |
        | $4$ pm | $4$ |
        | $5$ pm | $5$ |
        | $6$ pm | $6$ |
        | $7$ pm | $7$ |
        | $8$ pm | $8$ |
        | $9$ pm | $9$ |
        | $10$ pm | $10$ |
        | $11$ pm | $11$ |
        | $12$ am | $12$ |

        To find the total number of chimes, we must determine the sum of all the values in the second column.

        $$
        1+2+3+4+5+6+7+8+9+10+11+12=78
        $$

        Therefore, the grandfather clock will chime a total of $78$ times in the given $12$-hour period.

    5.  <!-- -->

        a.  Start by representing the sequence in a table. Then look for a relationship between the number of hours and the total litres of water.

            | Number of Hours | Total Litres of Water |
            | --- | --- |
            | $1$ | $5$ |
            | $2$ | $6$ |
            | $3$ | $7$ |
            | $\vdots$ | $\vdots$ |
            | $\text{hours}$ | $\text{hours} + 4$ |

            Therefore, the general term is $\text{hours} + 4$.

        b.  To determine the length of time it takes to fill the tank to capacity, we must determine when

            $$
            \text{hours} + 4 = 20
            $$

            Working backwards, we can show that when $\text{hours} = 16$,

            $$
            \begin{align*} \text{hours} + 4 &= 16 + 4 \\ &= 20 \end{align*}
            $$

            Therefore, it would take $16$ hours to fill the tank.

            As an alternative solution, the table can also be extended until a value of $20$ is reached in the second column.

    6.  <!-- -->

        a.  Start by representing the sequence in a table. Then look for a relationship between the week number and the distance walked.

            | **Week Number** | **Distance Walked** |
            | --- | --- |
            | $1$ | $3$ |
            | $2$ | $4$ |
            | $3$ | $5$ |
            | $\vdots$ | $\vdots$ |
            | $\text{week number}$ | $\text{week number} + 2$ |

            Therefore, the general term is $\text{week number} + 2$.

        b.  To determine the distance that that the patient walks in the $10^{th}$ week, we must substitute $10$ into the general term. We have,

            $$
            \begin{align*} \text{week number} + 2 &= 10 + 2 \\ &= 12 \end{align*}
            $$

            Therefore, the patient would be required to walk $12$ km during the $10^{th}$ week and every week thereafter.

        c.  The following table represents the distance the patient travels in each of the $24$ weeks.

            |   |   |   |   |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
            | **Week Number** | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ to $24$ |
            | **Distance Walked** | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |

            To find the total, we must determine the sum of all of these values. Make a note to be careful of the last column in the table because this represents $12$ km walked each week from Week $10$ to Week $24$ ($15$ weeks in total).

            $$
            3+4+5+6+7+8+9+10+11+(12 \times 15) = 243
            $$

            Therefore, the patient will have travelled a total of $243$ km during the first $24$ weeks of the walking program.

    7.  <!-- -->

        a.  Pattern Rule: Start at $-6$ and add $1$ each time.\
            Using the pattern rule, the next four terms in the sequence are $-2, -1,~0,~1$.

        b.  Start by representing the sequence in a table. Then look for a relationship between the term number and the term value.

            | **Term Number** | **Term Value** |
            | --- | --- |
            | $1$ | $-6$ |
            | $2$ | $-5$ |
            | $3$ | $-4$ |
            | $4$ | $-3$ |
            | $\vdots$ | $\vdots$ |
            | $\text{term number}$ | $\text{term number} - 7$ |

            Therefore, the general term is $\text{term number} - 7$.\
            To determine the $20^{th}$ term in the sequence, we must substitute $20$ into the general term. We have,

            $$
            \begin{align*} \text{term number} -7 &= 20-7 \\ &= 13 \end{align*}
            $$

            Therefore, the $20^{th}$ term in the sequence is $13$.

        c.  To determine the sum of the first $16$ terms in this sequence, we must add up the first $16$ term values. To do this, we must determine what the $16^{th}$ term value is.

            $$
            \begin{align*} \text{term number} -7 &= 16-7 & \text{since, term number = 16} \\ &= 9 \end{align*}
            $$

            Therefore, we calculate

            $$
            (-6) + (-5) + (-4) + (-3) + (-2) + (-1) + 0 + 1 +2+3+4+5+6+7+8 + 9
            $$

            Notice that this sum contains opposite integer pairs.

            $$
            \begin{align*} -1,1 \quad -2,2 \quad -3,3 \\ -4,4 \quad -5,5 \quad -6,6 \end{align*}
            $$

            Using this observation, we can simplify the sum.

            $$
            \begin{align*} & (-6) + (-5) + (-4) + (-3) + (-2) + (-1) + 0 + 1 +2+3+4+5+6+7+8 + 9 \\ =\;& 0+7+8+9 \\ =\;& 24 \\ \end{align*}
            $$

            Therefore, the sum of the first $16$ terms in this sequence is $24$.
