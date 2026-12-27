---
title: "Lesson 2: Pascal's Triangle and Binomial Expansions"
source: "https://courseware.cemc.uwaterloo.ca/45/156/assignments/1206"
course: "Sequences, Series, and Financial Literacy"
---

# Lesson 2: Pascal's Triangle and Binomial Expansions

## Let's Start Thinking

### Pascal's Triangle

In this lesson, we are going to study a pattern of numbers called Pascal's triangle. Here is Pascal's triangle. Later in this lesson, we will look at how the triangle is generated.

![](../../../assets/cemc/sequences-series-and-financial-literacy/946f5d45-PascalsTriangle.svg)

For now, let's consider its history.

### Pascal's Triangle History

Those who call this triangle Pascal's triangle, do so after the mathematician Blaise Pascal, who lived from 1623 to 1662. Pascal did write a thorough paper on the triangle in 1653, but he was not the first person to explore the patterns within the triangle.

Mathematicians from several different times and places have explored patterns within the triangle. In India, the mathematician Pingala — who lived sometime around the second century BC — wrote about the triangle. Later, commentaries were written about Pingala's work by two other mathematicians from India. One around 505, and another around 975. Both of these commentaries dealt, in part, with the triangle.

And Indian mathematicians were not the only ones to work with the triangle. Persian mathematicians, Al-Karaji and Omar Khayyam, wrote about the triangle around year 1000. And shortly after, some Chinese mathematicians developed results about the triangle.

And in Western Europe, there were several explorers before Pascal, including Tartaglia and Cardano. Because of this history there are several names used for the triangle. For instance, Pascal's triangle, Khayyam triangle, Yang Hui's triangle, and Tartaglia's triangle.

[:material-image-outline: Figure: Map of world with callouts to the areas of the world discussed. See adjacent alternative format. (view at CEMC)](https://content-cdn.mobius.cloud/cemc_prod_8941053c/Grades9004/SS1/SS1-02/SS1-02-P1/MAP-4.svg){ .figure-link }

<small>Source: Map - switchpipipi/iStock/Getty Images; History of Map; (2019, March 22) - Wikipedia, n.d.</small>

**West Europe**

<!-- -->

-   Tartaglia (1556)
-   Cardano (1570)

**Persia**

<!-- -->

-   Al-Karaji (1000)
-   Khayyam (1570)

**China**

<!-- -->

-   Xian (1050)
-   Hui (1275)

**India**

<!-- -->

-   Pingala (200 BCE)
-   Varahamihira (505)
-   Halayudha (975)

!!! abstract "Lesson goals"

    <!-- -->

    -   Generate Pascal’s triangle.
    -   Identify patterns in Pascal’s triangle.
    -   Expand powers of binomials, $(a+b)^n$.
    -   Determine specific terms in the expansion of $(a+b)^n$.

### Try This

A coin is placed on the grid as shown below. The coin can only move down or right. How many paths are possible to move the coin from the top-left square to the bottom-right square? The coin cannot pass through the square marked with an X.

![A 5 by 7 grid, start in the top-left cell and finish in the bottom-right. X marked in 3rd row and 4th column.](../../../assets/cemc/sequences-series-and-financial-literacy/7686b1a5-try-this-1.svg)

## Pascal's Triangle

### Pascal's Triangle

Let's begin our study of Pascal's triangle. The triangle is a list of numbers organized in the shape of a triangle that follow a certain pattern.

To generate Pascal's triangle:

<!-- -->

1.  Write a $1$ in the top row.

2.  Each subsequent row has one more entry than the previous row, where each entry is the sum of the two numbers directly above it, treating a blank as $0$.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/114f0175-sums-1.svg)

    So in the next row, the number down and to the left of this position is the sum of the two numbers directly above it.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/b7801a66-sums-2.svg)

    There is no above and to the left, so we consider that a $0$. And above and to the right, there is a $1$. So this entry is a sum of $0$ and $1$.

    ![A one is added below and to the left of the upper 1.](../../../assets/cemc/sequences-series-and-financial-literacy/7067fec1-sums-4.svg)

    That's also the case for the second number in this row.

    ![A one is added below and to the right of the upper 1.](../../../assets/cemc/sequences-series-and-financial-literacy/eae618b5-sums-5.svg)

    Let's move to the next row.

    Once again, the first entry is the sum of a blank or $0$ and $1$.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/0c38e226-sums-7.svg)

    The next entry is the sum of the two numbers above it. So it is a $2$.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/44e59d1e-sums-8.svg)

    And the last entry in this row is a $1$ again since it is the sum of a blank or $0$ and $1$.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/e4d48851-sums-9.svg)

    In the next row, the starting entry is again a $1$. And in fact, the starting entry in every row will always be the sum of a blank and a $1$. So all of the starting entries are $1$'s. And likewise, all of the ending entries are $1$'s.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}, {1, blank, blank, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/0db5ca71-sums-11.svg)

    Next, this to the right of the leading $1$ is the sum of a $1$ and a $2$. So it is a $3$.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}, {1, 3, blank, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/49839267-sums-12.svg)

    And the next entry is a sum of a $2$ and a $1$, so it is also $3$.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/e9913e42-sums-13.svg)

    In the next row, we have a $1$ and then a sum of $1$ and $3$, followed by the sum of $3$ and $3$, and the sum of $3$ and $1$, followed by a $1$.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}, {1, 4, 6, 4, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/ce36ee04-sums-14.svg)

    And so if we continue with the next row, we get $1$, $5$, $10$, $10$, $5$, and $1$.

    ![In the triangle, the rows are as follows: {1}, {1, 1}, {1, 2, 1}, {1, 3, 3, 1}, {1, 4, 6, 4, 1}, {1, 5, 10, 10, 5, 1}](../../../assets/cemc/sequences-series-and-financial-literacy/4ef75183-sums-18.svg)

    And this pattern can continue indefinitely.

### Pascal's Triangle's Rows and Columns

To make it easier to reference particular numbers in the triangle, let's define rows and columns for the triangle.

**Rows and Columns:**

<!-- -->

1.  The row number is given by $n$ where the first row is $n=0$.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/4cfac447-rows-columns-2.svg)

2.  The column number is given by $r$ where the first column is $r=0$.\
    Notice that columns are labelled diagonally.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/29cdb0de-rows-columns-3.svg)

Now when we need to refer to a particular number within Pascal's triangle, we can do so by referencing the row and column. For example, the entry in row $n =4$ and column $r =2$ is $6$.

![](../../../assets/cemc/sequences-series-and-financial-literacy/cf432ce8-rows-columns-4.svg)

And notice that the $n =4$ row is actually the fifth row in the triangle, since $n$ starts counting at $0$. And the same is true for the columns.

### Pascal's Triangle and the Number of Paths

While Pascal's triangle is generated in such a simple way, the patterns that emerge are plentiful and elegant. We will take a look at several patterns in this lesson. Here's the first one we will look at.

!!! info ""

    The entry in row $n$ and column $r$ of Pascal's triangle is equal to the number of unique paths that start at the top of the triangle and reach the entry in the $n$<sup>th</sup> row and $r$<sup>th</sup> column.

By paths, we mean only downward moves through the triangle.

And each step in the path is from one entry in the triangle to one of the two entries directly below it.

For example, consider this entry at the $n=4$ and $r=2$ position.

![The value 6 is highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/8d52ec87-Pascals-numberofpaths-0b.svg)

Since it is a $6$, the fact claims that there are $6$ unique paths from the top of the triangle to the $n=4$ and $r=2$ position. Let's list these paths:

**Path 1**

![Starting at the top, the path is 1, 1, 1, 3, 6.](../../../assets/cemc/sequences-series-and-financial-literacy/3382119a-Pascals-numberofpaths-3.svg)

**Path 2**

![Starting at the top, the path is 1, 1, 2, 3, 6.](../../../assets/cemc/sequences-series-and-financial-literacy/81fb483b-Pascals-numberofpaths-4.svg)

**Path 3**

![Starting at the top, the path is 1, 1, 2, 3, 6.](../../../assets/cemc/sequences-series-and-financial-literacy/fc8d5932-Pascals-numberofpaths-5.svg)

**Path 4**

![Starting at the top, the path is 1, 1, 1, 3, 6. Note this is a reflection of Path 1.](../../../assets/cemc/sequences-series-and-financial-literacy/61273835-Pascals-numberofpaths-6.svg)

**Path 5**

![Starting at the top, the path is 1, 1, 2, 3, 6. Note this is a reflection of Path 2.](../../../assets/cemc/sequences-series-and-financial-literacy/e4bf2615-Pascals-numberofpaths-7.svg)

**Path 6**

![Starting at the top, the path is 1, 1, 2, 3, 6. Note this is a reflection of Path 3.](../../../assets/cemc/sequences-series-and-financial-literacy/33d04e54-Pascals-numberofpaths-8.svg)

Thus, we see that there are, indeed, $6$ unique paths to get from the top of the triangle to the $n=4$ and $r=2$ position.

Why is each entry the number of paths to that entry?

What we present here is not a formal proof, though all the ideas of the formal proof are here.

We can first note that this fact is true for the $n =1$ row. To get to the first entry, there is only $1$ path.

![From the n = 1, r = 0 position, there is only one path to the n =0, r = 0 position.](../../../assets/cemc/sequences-series-and-financial-literacy/0576e691-Pascals-numberofpaths-1.svg)

Likewise, here is the only path that leads to the second entry in the $n =1$ row.

![From the n = 1, r = 1 position, there is only one path to the n =0, r = 0 position.](../../../assets/cemc/sequences-series-and-financial-literacy/00f8725a-Pascals-numberofpaths-2.svg)

So the fact is true for at least the $n =1$ row.

Next, consider any other entry in the triangle. For example, here the $n =5$, $r =3$ entry has been highlighted. Now, which paths reach this entry?

![The value 10 is highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/082a1bb9-Pascals-numberofpaths-9.svg)

The only way to get here is through either the $n =4$, $r =2$ position or the $n=4$, $r =3$ position.

![The two values, 6 and 4, directly above the 10 are highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/e5936cf2-Pascals-numberofpaths-11.svg)

So if these two entries are the number of paths that reach them respectively, then the sum of these two entries is the number of paths that reach the $n =5$, $r=3$ entry.

And in general, if we consider the entry in the $n$<sup>th</sup> row and $r$<sup>th</sup> column. Paths to this entry must pass through either:

<!-- -->

-   the entry in the $(n-1)$<sup>st</sup> row and\
    $(r-1)$<sup>st</sup> column, or
-   the entry in the $(n-1)$<sup>st</sup> row and $r$<sup>th</sup>column.

Thus, if the entries in the $(n-1)$<sup>st</sup> row contain the number of paths, then so do the entries in the $n$<sup>th</sup> row. And at the beginning, we showed that the $n =1$ row does contain the number of paths. Thus, from this last statement, the second row must contain the number of paths to each entry, which again, invoking the last statement, means that the third row must contain the number of paths, and so on.

### Pascal's Triangle Entry Notation

Up to this point, we have referred to entries in Pascal's triangle with phrasing like "the entry in the $n$<sup>th</sup> row and $r$<sup>th</sup> column". (You may have found it odd that we use $r$ to refer to the column rather than the row, but historically this is how the notation developed). Let's make referring to a particular entry more efficient. First, some background information is needed.

!!! info ""

    A combination is a collection of objects in which the order of the objects does not matter. The number of combinations of $r$ objects taken from a group of $n$ objects is given by $C(n,r)$. In other words, $C(n,r)$ is the number of ways to choose $r$ objects from a total of $n$ objects.

For example, consider choosing two objects from the set $\{$ketchup, relish, mustard, mayonnaise$\}$.

There are $6$ ways to choose $2$ objects:

<!-- -->

-   $\{$ketchup, relish$\}$,
-   $\{$ketchup, mustard$\}$,
-   $\{$ketchup, mayonnaise$\}$,
-   $\{$relish, mustard$\}$,
-   $\{$relish, mayonnaise$\}$, or
-   $\{$mustard, mayonnaise$\}$.

Notice that the order in which the chosen objects are listed is irrelevant.

Since the original set has $4$ elements from which $2$ are selected, we can write $C(4,2)=6$.

It turns out that the entry in row $n$ and column $r$ of Pascal's triangle is $C(n,r)$.

!!! info ""

    The entry in row $n$ and column $r$ of Pascal's triangle is $C(n,r)$.

For the purpose of this lesson, it is not necessary to know about the other (and plentiful!) applications of $C(n,r)$; this lesson can be understood by supposing that $C(n,r)$ is simply notation to represent entries in Pascal's triangle. For a little more about $C(n,r)$ and Pascal's triangle, see the Extension section of this lesson.

### Check Your Understanding 1

#### Question

What is the value of $C(5, 2)$ in Pascal's triangle?

![Pascal's triangle rows 0 to 7: {1},{1,2,1},{1,3,3,1},{1,4,6,4,1},{1,5,10,10,5,1},{1,6,15,20,15,6,1}](../../../assets/cemc/sequences-series-and-financial-literacy/e2be750a-SS1-02-CYU1.svg)

??? success "Answer"

    $C(5,2) = 10$

    **Feedback**

    $C(5,2)$ refers to the entry in row $n=5$ and column $r=2$.

    The value of this entry is $10$.

    ![Pascal's triangle with row 5, column 2 highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/d0897984-SS1-02-CYU1-FB5.svg)

### Pascal's Identity

Pascal's Identity is a way to describe how the elements of Pascal's triangle are related recursively.

Recall that each entry is the sum of the two entries directly above it.\
For example, here $15$ is the sum of $5$ and $10$:

![Pascal's Triangle with 15 highlighted in the 6th row and 2nd column, and the two numbers highlighted directly above in the fifth row.](../../../assets/cemc/sequences-series-and-financial-literacy/e261d1ed-pascals-identity.svg)

Since $15$ is in the $n=6$ row and $r=2$ column, we can write $C(6,2)=C(5,1)+C(5,2)$.

Or, in general, $C(n,r)=C(n-1,r-1)+C(n-1,r)$.

!!! info ""

    Pascal's Identity or Pascal's Rule states $C(n,r)=C(n-1,r-1)+C(n-1,r)$ for $n,r \in \mathbb{Z}$ with $1\le r\le n$.

### Try This Revisited

Let's return to the Try This presented at the beginning of this lesson.

!!! info ""

    A coin is placed on the grid as shown below. The coin can only move down or right. How many paths are possible to move the coin from the top-left square to the bottom-right square? The coin cannot pass through the square marked with an X.

![a 5 x 7 grid with the start labelled in the top right corner and an X in the third row and fourth column.](../../../assets/cemc/sequences-series-and-financial-literacy/7b5ac07e-try-this-1.svg)

Starting in the top-left corner, we list the number of paths to each square in the grid.\
For example, there is only one path to get to:

<!-- -->

-   the second grid square in the first row, or
-   the first grid square in the second row.

![a 5 x 7 grid with 1's filled in the first two cells of the first row, and first column. An X in the third row and fourth column.](../../../assets/cemc/sequences-series-and-financial-literacy/755d2ed9-try-this-2.svg)

Now consider the grid square in the second row and second column. All paths through that square can only come from the two highlighted squares. Thus, the number of paths to the second row and second column is $1+1=2$.

![a 5 x 7 grid with a 2 filled in the second row and second column. An X in the third row and fourth column](../../../assets/cemc/sequences-series-and-financial-literacy/e976fdc7-try-this-3.svg)

Similarly:

![a 5 x 7 grid with the numbers from pascals triangle filling in the grid starting at the top left until the fifth column. An X in the third row and fourth column.](../../../assets/cemc/sequences-series-and-financial-literacy/b6669675-try-this-4.svg)

Notice that all of the numbers up until this point are terms from Pascal's triangle. This is the case because each entry is the sum of the entry directly to the left and directly above.

To determine other entries:

<!-- -->

-   The square labelled $A$ can only be accessed by paths that pass through the square directly to the left of $A$, since no paths can pass through the square above $A$. Thus, there are $10$ paths to $A$.
-   The square labelled $B$ can only be accessed by paths that pass through the square directly to the left of $B$, or through square $A$. Thus, there are $15+10=25$ paths to $B$.
-   The square labelled $C$ can only be accessed by paths that pass through the square directly above $C$, since no paths can pass through the square to the left of $C$. Thus, there are $5$ paths to $C$.
-   The square labelled $D$ can only be accessed by paths that pass through $A$ or $C$. Thus, there are $10+5=15$ paths to $D$.

This table shows the number of pathways through each grid square:

![a 5 x 7 grid with the numbers from pascals triangle filling in the grid starting at the top left. An X in the third row and fourth column](../../../assets/cemc/sequences-series-and-financial-literacy/423485ed-try-this-5.svg)

Thus, there are $110$ unique paths from the top-left corner to the bottom-right corner.

## Patterns in Pascal's Triangle

### Explore This 1

#### Question — Version 1

Determine which cell of Pascal's triangle will complete the 'Hockey Stick' pattern. That is, determine a single cell that sums to the total of all the highlighted cells.

![Cells C(4, 4) = 1, C(5, 4) = 5, and C(6, 4) = 15 are highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/a50d7192-XT1-1.png)

#### Answer — Version 1

$C(7,5) = 21$ completes the pattern.

#### Feedback — Version 1

Do you notice a pattern made by the cells in your solution?

![Cell C(7, 5) = 21 is also highlighted. The highlighted cells resemble a hockey stick.](../../../assets/cemc/sequences-series-and-financial-literacy/2b31c4fd-XT1-2.png)

#### Question — Version 2

Determine which cells of Pascal's triangle will complete the 'Hockey Stick' pattern. That is, determine $6$ cells that sums to the total of $21$, the highlighted cell.

![Cell C(7, 2) = 21 is highlighted.](../../../assets/cemc/sequences-series-and-financial-literacy/dca9a0da-XT1-3.png)

#### Answer — Version 2

The six cells $C(6, 1) = 6$, $C(5, 1) = 5$, $C(4, 1) = 4$, $C(3,1) = 3$, $C(2,1) = 2$, and $C(1,1) = 1$ sum to $21$.

#### Feedback — Version 2

Do you notice a pattern made by the cells in your solution?

![When the mentioned cells are highlighted the patter resembles a hockey stick.](../../../assets/cemc/sequences-series-and-financial-literacy/1e823c30-XT1-4.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Pascal's Triangle Hockey Stick Pattern](http://ggbm.at/bzvdfqtk)

### Explore This 1 Summary

In Explore This 1, perhaps you were able to discover the Hockey Stick pattern. Here is one example of the Hockey Stick pattern (so named because the highlighting resembles a hockey stick):

![Pascals triangle up to row 8 and column 8, with the numbers 1, 3, 6, 10 highlighted forming a hockey stick pattern.](../../../assets/cemc/sequences-series-and-financial-literacy/d106c0aa-XT1-Summary-1.svg)

If you add the first four entries in column $r=2$ (recall that the column numbering starts at $r=0$), then the sum is equal to the value of the entry that completes the shape of a hockey stick. In this case $1+3+6+10=20$.

### The Hockey Stick Pattern

![Pascals triangle up to row 8 and column 8.](../../../assets/cemc/sequences-series-and-financial-literacy/decd491d-XT1-Summary-2.svg)

Previously, we have written the entries of Pascal's triangle as $C(n,r)$ where $n$ is the row number (beginning at $n=0$) and $r$ is the column number (beginning at $r=0$).

The Hockey Stick pattern states that for any non-negative integers $r$ and $n$ with $n \ge r$:

$C(r,r)+C(r+1,r)+C(r+2,r)+\cdots+C(n,r) = C(n+1,r+1)$

For example, with $r=2$ and $n=5$, we have:

$\begin{aligned} C(2,2)+C(3,2)+C(4,2)+C(5,2)&=C(6,3)\\[5px] 1+3+6+10&=20 \end{aligned}$

These terms appear in Pascal's triangle in a pattern resembling a hockey stick:

![Pascals triangle up to row 8 and column 8, with the numbers 1, 3, 6, 10 highlighted forming a hockey stick pattern.](../../../assets/cemc/sequences-series-and-financial-literacy/e232a740-XT1-Summary-3.svg)

### Explore This 2

#### Description

Observe each row of Pascal's triangle. Can you identify the "Row Sum" pattern in Pascal's triangle?

![](../../../assets/cemc/sequences-series-and-financial-literacy/327b6f8b-XT2-1.png)

<!-- -->

-   Row 0: sum $= 1$
-   Row 1: sum $= 2$
-   Row 2: sum $= 4$
-   Row 3: sum $= 8$
-   Row 4: sum $= 16$
-   Row 5: sum $= 32$
-   Row 6: sum $= 64$
-   Row 7: sum $= 128$

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Pascal Triangle Row Sum Pattern](http://ggbm.at//fzs9csh3)

### Explore This 2 Summary

Perhaps you noticed in Explore This 2 that the sum of the entries in any row of Pascal's triangle was a power of $2$. The table summarizes what you may have discovered in the exploration.

| Row Number, $n$ | Row Sum |
| --- | --- |
| $0$ | $1$ |
| $1$ | $2$ |
| $2$ | $4$ |
| $3$ | $8$ |
| $4$ | $16$ |
| $5$ | $32$ |
| $6$ | $64$ |
| $7$ | $128$ |

### Row Sum Pattern

When the entries of row $n$ of Pascal's triangle are added, the sum is always a power of $2$. In fact, the sum of the entries of row $n$ (where the first row is $n=0$) is $2^n$. We will return to a proof of this fact later in this lesson.

## Pascal's Triangle and Binomial Expansions

### Binomial Expansions

While not immediately obvious, it turns out that Pascal's triangle is useful in expanding powers of binomials.

!!! info ""

    Recall

    A binomial is the sum or difference of two monomials; it is a two-term polynomial.

    E.g., $x+2$ and $3xy^4-5x^3y$ are binomials.

In this lesson part, we will investigate a new way to expand powers of binomials. A power of a binomial is an expression of the form $(a+b)^n$; when we look at expanding and simplifying such expressions, we restrict $n$ to the non-negative integers.

### Expanding and Simplifying $(a+b)^n$

Before considering a new way to expand and simplify $(a+b)^n$, let's review expanding and simplifying in general.

!!! info ""

    Recall

    Expand and simplify requires that we write an algebraic expression without brackets with all like terms collected.

Consider $(a+b)^n$ for various values of $n$:

#### $n=0$:

Any number, other than $0$, raised to the exponent $0$ is $1$. Therefore, $(a+b)^0=1$ provided $a+b \ne 0$.

#### $n=1$:

An exponent of $1$ is assumed when no exponent is written. Therefore, $(a+b)^1=a+b$.

#### $n=2$:

We can expand and simplify $(a+b)^2$:

$\begin{aligned} (a+b)^2&=(a+b)(a+b)\\[5px] &= a^2+ab+ab+b^2\\[5px] &= a^2+2ab+b^2 \end{aligned}$

#### $n=3$:

We can expand and simplify $(a+b)^3$:

$\begin{aligned} (a+b)^3&=(a+b)(a+b)^2\\[5px] &= (a+b)(a^2+2ab+b^2)\\[5px] &= a^3+2a^2b+ab^2+a^2b+2ab^2+b^3\\[5px] &= a^3+3a^2b+3ab^2+b^3 \end{aligned}$

#### $n=4$:

We can expand and simplify $(a+b)^4$:

$\begin{aligned} (a+b)^4&=(a+b)(a+b)^3\\[5px] &= (a+b)(a^3+3a^2b+3ab^2+b^3)\\[5px] &= a^4+3a^3b+3a^2b^2+ab^3 + a^3b+3a^2b^2+3ab^3+b^4\\[5px] &= a^4+4a^3b+6a^2b^2+4ab^3 +b^4 \end{aligned}$

In the remainder of this lesson part, we will develop and apply a pattern that can be used to expand powers of binomials in a new way.

### Powers of Binomials: Looking for a Pattern

Previously in this lesson, we considered $(a+b)^n$ for some non-negative integer values of $n$. We found these results.

$n=0$:

$(a+b)^0 = 1$

$n=1$:

$(a+b)^1=a+b$

$n=2$:

$(a+b)^2=a^2+2ab+b^2$

$n=3$:

$(a+b)^3= a^3+3a^2b+3ab^2+b^3$

$n=4$:

$\begin{aligned} (a+b)^4 &= a^4+4a^3b+6a^2b^2+4ab^3 +b^4\\ \end{aligned}$

Let's take a look at some patterns. We'll describe the patterns for the $n=4$ case.

To see the patterns, consider each part of the terms separately, the coefficients, the exponents on $a$, and the exponents on $b$.

Now, we'll actually leave the coefficients for now and come back to them in a moment. So let's start by considering the exponents on a for each term.

Notice that the exponents on $a$ start at $4$ and reduce by $1$ for each term. And the pattern actually continues right to the very last term if we imagine it as $a^0b^4$.

And similarly, the exponents on $b$, they start at $0$ and increase by $1$ for each new term.

We summarize the patterns in the $n=4$ case:

<!-- -->

-   Coefficients: To be discussed.
-   Exponents on $a$: Start at $4$ and reduce by $1$ for each new term.
-   Exponents on $b$: Start at $0$ and increase by $1$ for each new term.

To see what's happening with the coefficients, let's write all of the expansions like this where we have included the coefficients of $1$ explicitly. And let's also take a look at Pascal's triangle.

Consider $(a+b)^n$ for non-negative integer values of $n$:

${1}$

${1}a+{1}b$

$1a^2+2ab+1b^2$

$1a^3+3a^2b+3ab^2+1b^3$

$1a^4+4a^3b+6a^2b^2+4ab^3 +1b^4\\$

![Pascals triangle up to row 4.](../../../assets/cemc/sequences-series-and-financial-literacy/1c63d8dd-Pascals-pattern.svg)

If we highlight all of the coefficients, we see that the coefficients for any given value of $n$ correspond to the entries in Pascal's triangle of that value of $n$. The coefficients in the expansion of $(a+b)^n$ are the numbers in the $n$<sup>th</sup> row of Pascal's Triangle.

So we can return to our list of patterns and state what is happening with the coefficients. In the expansion of $(a + b)^4= 1a^4+4a^3b+6a^2b^2+4ab^3 +1b^4$, the coefficients are the entries from the $n =4$ row of Pascal's triangle.

That is, the patterns in $n=4$ case include:

<!-- -->

-   Coefficients: The coefficients are the entries from the $n=4$ row of Pascal's triangle.
-   Exponents on $a$: Start at $4$ and reduce by $1$ for each new term.
-   Exponents on $b$: Start at $0$ and increase by $1$ for each new term.

### Powers of Binomials: The Pattern

!!! info ""

    In general, In the expansion of $(a+b)^n$ for non-negative integer values of $n$, we have the following patterns:

    <!-- -->

    -   Coefficients: The coefficients are the entries from row $n$ of Pascal's triangle.
    -   Exponents on $a$: Start at $n$ and reduce by $1$ for each new term.
    -   Exponents on $b$: Start at $0$ and increase by $1$ for each new term.

And we can combine these facts together into one mathematical expression.

!!! info ""

    Recall

    We have written the entries from the $n$<sup>th</sup> row of Pascal's triangle as $C(n,0),~C(n,1),~C(n,2),\ldots,~C(n,n)$​.

### Binomial Theorem

Our patterns are expressed mathematically in the Binomial Theorem stated as follows.

!!! info ""

    Binomial Theorem

    The expansion of $(a+b)^n$ for non-negative integer values of $n$ is given by

    $\begin{aligned} (a+b)^n = &C(n,0)a^n+C(n,1)a^{n-1}b+C(n,2)a^{n-2}b^2+\cdots\\[2px] &+C(n,r)a^{n-r}b^r+\cdots+C(n,n)b^n \end{aligned}$

This statement of the Binomial Theorem can look pretty intimidating. Continue to remember, though, the patterns we worked out previously. Take a moment now to compare the patterns to the statement of the Binomial Theorem, and see if you can see how they relate together.

**The Patterns**

In the expansion of $(a+b)^n$ for non-negative integer values of $n$:

<!-- -->

-   The coefficients are the entries from the $n$<sup>th</sup> row of Pascal's triangle.
-   The exponents on $a$ start at $n$ and reduce by $1$ for each new term.
-   The exponents on $b$ start at $0$ and increase by $1$ for each new term.

Here is an example that uses the binomial theorem.

### Example 1

!!! info ""

    Expand and simplify $(x+3)^4$.

We'll do this first with the Binomial Theorem. And then, we'll do the question using the patterns we established.

#### Solution — Using Binomial Theorem

For $a=x$, $b=3$, and $n=4$, the Binomial Theorem states:

$\begin{aligned} (x+3)^4 &= C(4,0)x^4+C(4,1)x^3(3)+C(4,2)x^2(3)^2 +C(4,3)x^1(3)^3+C(4,4)(3)^4 \end{aligned}$

Notice that we have taken the binomial theorem and substituted $a=x$, $b=3$, and $n=4$.​​​​

Now, all of coefficient values are entries from Pascal's triangle, specifically the entries in the $n=4$ row.

<!-- -->

-   $C(4, 0) = 1$,
-   $C(4, 1) = 4$,
-   $C(4, 2) = 6$,
-   $C(4, 3) = 4$, and
-   $C(4, 4) = 1$

![Pascal's triangle up to row 4 where row 4 has values 1, 4, 6, 4, and 1.](../../../assets/cemc/sequences-series-and-financial-literacy/1c63d8dd-Pascals-pattern.svg)

So we substitute those into our expression and simplify.

$\begin{aligned} (x+3)^{4} &=1 x^{4}+4 x^{3}(3)+6 x^{2}(3)^{2}+4 x^{1}(3)^{3}+1(3)^{4} \\[5px] &=x^{4}+12 x^{3}+54 x^{2}+108 x+81 \end{aligned}$

This expansion can also be done using the patterns we established previously.

#### Solution — Using the Patterns

In the expansion of $(x+3)^4$​​​​​, for the coefficients, the unsimplified coefficients are the entries from row $n$ of Pascal's triangle.

Coefficients:

<!-- -->

-   Thus, in this example, each term's unsimplified coefficient is $1$, $4$, $6$, $4$, and $1$ respectively.

Exponents on $a$: Start at $n$ and reduce by $1$ for each new term.

<!-- -->

-   Each term's power of $x$ is $x^4$, $x^3$, $x^2$, $x$, and $x^0$ respectively.

Exponents on $b$: Start at $0$ and increase by $1$ for each new term.

<!-- -->

-   Each term's power $3$ is $3^0$, $3$, $3^2$, $3^3$, and $3^4$ respectively.

Therefore,

$\begin{aligned} (x+3)^4 &= 1x^4(3)^0 + 4x^3(3) + 6x^2(3)^2 + 4x(3)^3 + 1x^0(3)^4\\[5px] &= x^4 + 12x^3 + 54x^2 + 108x + 81 \end{aligned}$

Note each bullet above contributes one factor to each term.

### Example 2

!!! info ""

    Expand and simplify $(2x-5)^5$.

??? success "Solution"

    We will complete this question with two methods: using the Binomial Theorem and using the patterns.

    !!! info ""

        Recall

        The Binomial Theorem states that the expansion of $(a+b)^n$ for non-negative integer values of $n$ is given by

        $\begin{aligned} (a+b)^n = C(n,0)a^n+C(n,1)a^{n-1}b+C(n,2)a^{n-2}b^2 +\\[5px] \cdots +C(n,r)a^{n-r}b^r+\cdots+C(n,n)b^n \end{aligned}$

        Remember that $C(n,r)$ is the Pascal's triangle entry in row $n$ and column $r$.

    **Method 1: Using Binomial Theorem**

    To expand $(2x-5)^5$, we apply the Binomial Theorem with $a=2x$, $b=-5$, and $n=5$:

    $\begin{aligned} (2x-5)^5 &= C(5,0)(2x)^5+C(5,1)(2x)^4(-5)+C(5,2)(2x)^3(-5)^2 \\[2px] &\hspace{60px}+ C(5,3)(2x)^2(-5)^3+C(5,4)(2x)(-5)^4+C(5,5)(-5)^5 \end{aligned}$

    The terms of the form $C(5,r)$ are taken from the $n=5$ row of Pascal's triangle:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/1d88d4e0-Example2.svg)

    Therefore, we can substitute for each $C(5,r)$ and then simplify each term:

    $\begin{aligned} (2x-5)^5 &= C(5,0)(2x)^5+C(5,1)(2x)^4(-5)+C(5,2)(2x)^3(-5)^2\\[2px] &\hspace{60px}+C(5,3)(2x)^2(-5)^3+C(5,4)(2x)(-5)^4+C(5,5)(-5)^5 \\[5px] &= 1(2x)^5+5(2x)^4(-5)+10(2x)^3(-5)^2 \\[2px] &\hspace{60px} +10(2x)^2(-5)^3 +5(2x)(-5)^4+1(-5)^5 \\[5px] &= 1(32)x^5+5(16)(-5)x^4+10(8)(25)x^3 \\[2px] &\hspace{60px}+10(4)(-125)x^2+5(2)(625)x+1(-3125) \\[5px] &= 32x^5-400x^4+2000x^3-5000x^2+6250x-3125 \end{aligned}$

    **Method 2: Using Patterns**

    In the expansion of $(2x-5)^5$:

    Coefficients: The unsimplified coefficients are the entries from row $n$ of Pascal's triangle.

    <!-- -->

    -   Each term's unsimplified coefficient is $1$, $5$, $10$, $10$, $5$, and $1$ respectively.

    Exponents on $a$: Start at $n$ and reduce by $1$ for each new term.

    <!-- -->

    -   Each term's power of $2x$ is $(2 x)^{5}$, $(2 x)^{4}$, $(2 x)^{3}$, $(2 x)^{2}$, $2 x$, and $(2x)^0$ respectively.

    Exponents on $b$: Start at $0$ and increase by $1$ for each new term.

    <!-- -->

    -   Each term's power of $-5$ is $(-5)^{0}$, $-5$, $(-5)^{2}$, $(-5)^{3}$, $(-5)^{4}$, and $(-5)^5$ respectively.

    Therefore,

    $\begin{aligned} (2x-5)^5 &= 1(2x)^5(-5)^0+5(2x)^4(-5)+10(2x)^3(-5)^2+10(2x)^2(-5)^3 \\[2px] &\hspace{60px}+5(2x)(-5)^4+1(2x)^0(-5)^5 \\[5px] &= 1(32)x^5+5(16)(-5)x^4+10(8)(25)x^3+10(4)(-125)x^2\\[2px] &\hspace{60px}+5(2)(625)x+1(-3125) \\[5px] &= 32x^5-400x^4+2000x^3-5000x^2+6250x-3125 \end{aligned}$

### Check Your Understanding 2

#### Question

Expand and simplify $(-3x+2)^4$.

??? success "Answer"

    $81x^4-216x^3+216x^2-96x+16$

    **Feedback**

    Apply Binomial Theorem or the patterns with $a=-3x$, $b=2$, and $n=4$.

    Be sure to these entries from Pascal's triangle: $1, ~4, ~6, ~4, ~1$.

    ![Pascal's triangle with row 4 highlighted. Highlighted entries are 1, 4, 6, 4, 1](../../../assets/cemc/sequences-series-and-financial-literacy/f1b8a570-SS1-02-CYU2-row4.svg)

    $\begin{aligned} (-3x+2)^4 &= 1(-3x)^4(2)^0+4(-3x)^3(2)^1+6(-3x)^2(2)^2+4(-3x)^1(2)^3+1(-3x)^0(2)^4\\[5px] &=1(81)x^4+4(-27)(2)x^3+6(9)(4)x^2+4(-3)(8)x+1(16)\\[5px] &=81x^4-216x^3+216x^2-96x+16 \end{aligned}$

### Example 3

!!! info ""

    Previously, we stated the Row Sum pattern of Pascal's triangle: the sum of the entries of row $n$ of Pascal's triangle is $2^n$. Prove the Row Sum pattern.

??? success "Solution"

    We can rewrite $2^n$ as $(1+1)^n$ and then apply the Binomial Theorem with $a=1$, $b=1$, and $n=n$:

    $\begin{aligned} 2^n &= (1+1)^n \\[5px] &= C(n,0)(1)^n+C(n,1)(1)^{n-1}(1)+C(n,2)(1)^{n-2}(1)^2+\\[2px] &\hspace{60px}\cdots+C(n,r)(1)^{n-r}(1)^r+\cdots+C(n,n)(1)^n\\[5px] &= C(n,0)+C(n,1)+C(n,2)+\\[2px] &\hspace{60px}\cdots +C(n,r)+\cdots+C(n,n) \end{aligned}$

    But, $C(n,0)+C(n,1)+C(n,2)+\cdots +C(n,r)+\cdots+C(n,n)$ is the sum of the entries of row $n$ of Pascal's triangle.

    Therefore, the sum of the entries of row $n$ of Pascal's triangle is $2^n$, as required.

### Exponent Rules

Before applying the Binomial Theorem to a more complicated binomial expression, let's review some exponent rules.

For $m, n, x, y \in \mathbb{R}$:

| Rule | General Statement | Example |
| --- | --- | --- |
| Product Rule | $(x)^m(x)^n=x^{m+n}$ | $(3)^4(3)^7 =3^{11}$ |
| Quotient Rule | $\dfrac{x^m}{x^n}=x^{m-n}$ | $\dfrac{5^9}{5^7}=5^2$ |
| Power of a Product Rule | $(xy)^n=x^ny^n$ | $(3x)^4=3^4x^4$ |
| Power of a Quotient Rule | $\left(\dfrac{x}{y} \right)^n = \dfrac{x^n}{y^n}$ | $\left(\dfrac{x}{7} \right)^4 = \dfrac{x^4}{7^4}$ |
| Power of a Power Rule | $(x^m)^n=x^{mn}$ | $(3^5)^4=3^{20}$ |
| Zero Exponent | $x^0=1$ for $x \ne 0$ | $5^0=1$ |
| Negative Exponent | $x^{-n}=\dfrac{1}{x^n}$ for $x \ne 0$ | $3^{-4}=\dfrac{1}{3^4}$ |
| Rational Exponents | $x^{m/n} = \left( \sqrt[n]{x}\right)^m=\sqrt[n]{x^m}$<br>where $n$ is a positive integer | $(27)^{4/3}=\left(\sqrt[3]{27}\right)^4=\sqrt[3]{27^4}$ |

### Example 4

!!! info ""

    Expand and simplify $\left(2x-\dfrac{3}{\sqrt{x}}\right)^4$.

??? success "Solution"

    We will complete this question with two methods: using Binomial Theorem and using the patterns.

    **Method 1: Using Binomial Theorem**

    To expand $\left(2x-\dfrac{3}{\sqrt{x}}\right)^4$, we apply the Binomial Theorem with $a=2x$, $b=-\dfrac{3}{\sqrt{x}}=-\dfrac{3}{x^{1/2}}=-3x^{-1/2}$, and $n=4$:

    $\begin{aligned} \left(2x-\dfrac{3}{\sqrt{x}}\right)^4 &= C(4,0)(2x)^4+C(4,1)(2x)^3(-3x^{-1/2}) +C(4,2)(2x)^2(-3x^{-1/2})^2 \\[2px] &\hspace{60px} +C(4,3)(2x)^1(-3x^{-1/2})^3+C(4,4)(-3x^{-1/2})^4 \\ \end{aligned}$

    The terms of the form $C(4,r)$ are taken from the $n=4$ row of Pascal's triangle:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/ffa09015-Example3.svg)

    Therefore, we can substitute for each $C(4,r)$:

    $\begin{aligned} \left(2x-\dfrac{3}{\sqrt{x}}\right)^4 &= C(4,0)(2x)^4+C(4,1)(2x)^3(-3x^{-1/2})+C(4,2)(2x)^2(-3x^{-1/2})^2\\[2px] &\hspace{60px}+C(4,3)(2x)^1(-3x^{-1/2})^3+C(4,4)(-3x^{-1/2})^4 \\[5px] &= 1(2x)^4+4(2x)^3(-3x^{-1/2})+6(2x)^2(-3x^{-1/2})^2\\[2px] &\hspace{60px}+4(2x)^1(-3x^{-1/2})^3+1(-3x^{-1/2})^4 \end{aligned}$

    We need to simplify each term. We first apply the Power of a Product Rule for each term:

    $\begin{aligned} \left(2x-\dfrac{3}{\sqrt{x}}\right)^4 &= (2)^4x^4+4(2)^3(x)^3(-3)(x)^{-1/2}+6(2)^2(x)^2(-3)^2(x^{-1/2})^2\\[2px] &\hspace{60px}+ 4(2)^1(x)^1(-3)^3(x^{-1/2})^3+(-3)^4(x^{-1/2})^4 \end{aligned}$

    For each term we apply, where possible, the Power of a Power Rule and write all of the coefficients first, followed by the powers of $x$:

    $\begin{aligned} \left(2x-\dfrac{3}{\sqrt{x}}\right)^4 &= (2)^4x^4+4(2)^3(-3)(x)^3(x)^{-1/2}+6(2)^2(-3)^2(x)^2(x)^{-1}\\ &\hspace{60px}+4(2)(-3)^3(x)(x)^{-3/2}+1(-3)^4(x)^{-2} \end{aligned}$

    For each term, we evaluate the coefficient and write $x$ as a single power using the Product Rule:

    $\begin{aligned} \left(2x-\dfrac{3}{\sqrt{x}}\right)^4 &= 16x^4-96x^{5/2}+216x-216x^{-1/2}+81x^{-2} \\ \end{aligned}$

    Finally, rewrite all exponents as positive integers:

    $\begin{aligned} \left(2x-\dfrac{3}{\sqrt{x}}\right)^4 &= 16x^4-96\sqrt{x^5}+216x-\dfrac{216}{\sqrt{x}}+\dfrac{81}{x^2} \\ \end{aligned}$

    **Method 2: Using Patterns**

    In the expansion of $\left(2x-\dfrac{3}{\sqrt{x}}\right)^4$:

    <!-- -->

    -   Coefficients: The unsimplified coefficients are the entries from row $n$ of Pascal's triangle.

        <!-- -->

        -   Each term's unsimplified coefficient is $1$, $4$, $6$, $4$, and $1$ respectively.

    -   Exponents on $a$: Start at $n$ and reduce by $1$ for each new term.

        <!-- -->

        -   Each term's power of $2x$ is $(2x)^4$, $(2x)^3$, $(2x)^2$, $(2x)$, and $(2x)^0$ respectively.

    -   Exponents on $b$: Start at $0$ and increase by $1$ for each new term.

        <!-- -->

        -   Each term's power of $-\dfrac{3}{\sqrt{x}}$ is $(-3x^{-1/2})^0$, $-3x^{-1/2}$, $(-3x^{-1/2})^2$, $(-3x^{-1/2})^3$, and $(-3x^{-1/2})^4$ respectively.

    Therefore, using the same simplification as in Method 1, we get:

    $\begin{aligned} \left(2x-\dfrac{3}{\sqrt{x}}\right)^4 &= 1(2x)^4(-3x^{-1/2})^0+4(2x)^3(-3x^{-1/2})+6(2x)^2(-3x^{-1/2})^2\\[2px] &\hspace{60px}+4(2x)^1(-3x^{-1/2})^3+1(2x)^0(-3x^{-1/2})^4 \\[5px] &= 1(2)^4x^4+4(2)^3(-3)(x)^3(x^{-1/2})+6(2)^2(-3)^2(x)^2(x^{-1/2})^2\\[2px] &\hspace{60px}+4(2)(-3)^3(x)(x^{-1/2})^3+1(-3)^4(x^{-1/2})^4 \\[5px] &= 16x^4-96x^{5/2}+216(x)^2(x)^{-1}-216(x)(x)^{-3/2}+81x^{-2} \\[5px] &= 16x^4-96x^{5/2}+216x-216x^{-1/2}+81x^{-2} \\[5px] &= 16x^4-96\sqrt{x^5}+216x-\dfrac{216}{\sqrt{x}}+\dfrac{81}{x^2} \end{aligned}$

## Determining Specific Terms in a Binomial Expansion

### The General Term of a Binomial Expansion

In this part of the lesson, we will develop an expression that will describe individual terms in the expansion of $(a+b)^n$. We will use the same term notation as for sequences, except that the variable for the term number can no longer be $n$, since in this case $n$ is a constant (it is the power of the expression to be expanded, $(a+b)^n$).

We have already seen that there is a connection between the entries in Pascal's triangle and the coefficients of the terms of a binomial expansion. In keeping with that, we will use $r$ to track which particular term in the expansion of $(a+b)^n$ we are interested in.

### The General Term of a Binomial Expansion

Previously in this lesson, we've expanded binomial powers. However, sometimes when expanding $(a+b)^n$, we are only interested in determining one specific term. Let's develop a method to do that by recalling the Binomial Theorem.

!!! info ""

    Recall

    The expansion of $(a+b)^n$ for non-negative integer values of $n$ is given by:

    $\begin{aligned} (a+b)^n = &C(n,0)a^n+C(n,1)a^{n-1}b+C(n,2)a^{n-2}b^2+\cdots\\[5px] &+C(n,r)a^{n-r}b^r+\cdots+C(n,n)b^n \end{aligned}$

    Recall that the values of $c$ and $r$ are taken from row $n$ of Pascal's triangle.

Notice the term $C(n,r)a^{n-r}b^r$ in the Binomial Theorem. It shows us, in general, what each term in the expansion looks like. So we call this the general term of a binomial expansion.

!!! info ""

    The general term of the expansion of $(a+b)^n$ is $t_{r+1}=C(n,r)a^{n-r}b^r$.

Notice: This general term expression gives the $(r+1)$<sup>st</sup> term, not the $r$<sup>th</sup> term. And that's because the expansion starts at $r=0$.

Let's try an example using the general term.

### Example 5

!!! info ""

    In the expansion of $(2x-3)^9$, determine:

    <!-- -->

    a.  the number of terms,
    b.  a simplified expression for the general term,
    c.  the $3$<sup>rd</sup> term, and
    d.  the term containing $x^2$.

#### Solution — Part A

Recall part a): In the expansion of $(2x-3)^9$, determine the number of terms.

Recall that if we were to expand $(2x-3)^9$, there would be three parts to each term: the coefficients, the powers of $2x$, and the powers of $-3$.

When we think about the powers of $-3$, they start with an exponent of $0$ and count up to ​​​​$9$, so there would be $10$ terms in total.

!!! info ""

    The expansion of $(a+b)^n$ consists of $n+1$ terms.

#### Solution — Part B

Recall part b): In the expansion of $(2x-3)^9$, determine a simplified expression for the general term.

The general term of the expansion of $(a+b)^n$ is $t_{r+1}=C(n,r)a^{n-r}b^r$.

Using $a=2x$, $b=-3$, and $n=9$, we first write out the general term expression and then make our substitutions:

$\begin{aligned} t_{r+1} &=C(n, r) a^{n-r} b^{r} \\[5px] &=C(9, r)(2 x)^{9-r}(-3)^{r} \\[5px] &=C(9, r)(2)^{9-r}(-3)^{r} x^{9-r} \end{aligned}$

#### Solution — Part C

Recall part c): In the expansion of $(2x-3)^9$, determine the $3$<sup>rd</sup> term.

Now we can use the expression we just got in part b) to determine specific terms. That is, we can use $\begin{aligned} t_{r+1} &=C(9,r)(2)^{9-r}(-3)^rx^{9-r}\\ \end{aligned}$ to determine specific terms.

To determine $t_3$, use $r=2$ since the general term is written with a subscript $r+1$. So we substitute $r=2$ into our simplified general term.

$\begin{aligned} t_{3} &=t_{2+1} \\ &=C(9,2)(2)^{9-2}(-3)^{2} x^{9-2} \end{aligned}$

And now we need to calculate $C(9,2)$. And we could write all of Pascal's triangle to row $n =9$.

!!! info ""

    Did You Know?

    Most scientific or graphing calculators have a button or a menu option for calculating $C(n,r)$.

You should take some time to check if your calculator has this feature.

Using either method, we would find that $C(9,2)$ is $36$. Finishing the calculation, we have

$\begin{aligned} t_{3} &=t_{2+1} \\[5px] &=C(9,2)(2)^{9-2}(-3)^{2} x^{9-2} \\[5px] &=36(2)^{7}(9) x^{7} \\[5px] &=41~472 x^{7} \end{aligned}$

#### Solution — Part D

Recall part d): In the expansion of $(2x-3)^9$, determine the term containing $x^2$.

We are again looking for one particular term. So then, once again, we can use

$\begin{aligned} t_{r+1} &=C(9,r)(2)^{9-r}(-3)^rx^{9-r}\\ \end{aligned}$

to determine specific terms.

Since we are looking for the $x^2$ term, we require $9-r=2$. We can solve for $r$ using an equation or by inspection:

$\begin{aligned} 9-r &= 2\\ r &= 7 \end{aligned}$

Therefore, ​​we write out are a simplified general term, substitute $r =7$, and simplify to get

$\begin{aligned} t_{r+1} &=C(9, r)(2)^{9-r}(-3)^{r} x^{9-r} \\[5px] t_{7+1} &=C(9,7)(2)^{9-7}(-3)^{7} x^{9-7} \\[5px] t_{8} &=(36)(4)(-2187) x^{2} \\[5px] &=-314~928 x^{2} \end{aligned}$

### Example 6

!!! info ""

    In the expansion of $\left(5x^3-\dfrac2x \right)^8$, determine the constant term.

??? success "Solution"

    We calculate the simplified general term using $a=5x^3$, $b=-\dfrac2x=-2x^{-1}$, and $n=8$:

    $\begin{aligned} t_{r+1} &= C(n,r)a^{n-r}b^r\\[5px] &= C(8,r)(5x^3)^{8-r}(-2x^{-1})^r\\[5px] &= C(8,r)(5)^{8-r}(-2)^r(x^3)^{8-r}(x^{-1})^r\\[5px] &= C(8,r)(5)^{8-r}(-2)^r(x)^{24-3r}(x)^{-r}\\[5px] &= C(8,r)(5)^{8-r}(-2)^r(x)^{24-4r} \end{aligned}$

    The constant term is the term independent of $x$; in other words, it is the term containing $x^0$. Thus, we require

    $\begin{aligned} 24-4r &= 0\\ 24 &= 4r\\ r &= 6 \end{aligned}$

    Using $r=6$ in the simplified general term:

    $\begin{aligned} t_{r+1} &= C(8,r)(5)^{8-r}(-2)^r(x)^{24-4r}\\[5px] t_{6+1} &= C(8,6)(5)^{8-6}(-2)^6(x)^{24-4(6)}\\[5px] t_7 &= (28)(25)(64)x^0\\[5px] &= 44~800 \end{aligned}$

    Therefore, the constant term is $44~800$.

### Check Your Understanding 3

#### Question — Version 1

In the expansion of $(2x-4)^{8}$, determine the term containing $x^{7}$.

#### Answer — Version 1

$-4096x^7$

#### Feedback — Version 1

The general term of the expansion of $(a+b)^n$ is $t_{r+1}=C(n,r)a^{n-r}b^r$.

Using $a=2x$, $b=-4$, and $n=8$:

$\begin{aligned} t_{r+1}&=C(n,r)a^{n-r}b^r\\[5px] &=C(8,r)(2 x)^{8-r}(-4)^r \\[5px] &=C(8,r)(2)^{8-r}(-4)^rx^{8-r} \end{aligned}$

For term containing $x^7$, we require $8-r=7$:

$\begin{aligned} 8-r &= 7\\ r &= 1 \end{aligned}$

Therefore,

$\begin{aligned} t_{r+1} &= C(8,r)(2)^{8-r}(-4)^rx^{8-r}\\[5px] t_{1+1} &= C(8,1)(2)^{8-1}(-4)^{1} x^{8-1}\\[5px] t_{2}&= (8)(128)(-4)x^7\\[5px] t_{2}&= -4096x^7 \end{aligned}$

Therefore, the term containing $x^{7}$ is $-4096x^7$.

#### Question — Version 2

In the expansion of $(2x-2)^{8}$, determine the value of $t_{4}$.

#### Answer — Version 2

$-14~366x^5$

#### Feedback — Version 2

The general term of the expansion of $(a+b)^n$ is $t_{r+1}=C(n,r)a^{n-r}b^r$.

Using $a=2x$, $b=-2$, and $n=8$:

$\begin{aligned} t_{r+1}&=C(n,r)a^{n-r}b^r\\[5px] &=C(8,r)(2 x)^{8-r}(-2)^r \\[5px] &=C(8,r)(2)^{8-r}(-2)^rx^{8-r} \end{aligned}$

To determine $t_{4}$, use $r=3$:

$\begin{aligned} t_{4} &= t_{3+1} \\[5px] &=C(8,3)(2)^{8-3}(-2)^3 x^{8-3}\\[5px] &= (56)(32)(-8)x^5 \\[5px] &= -14~336x^5 \end{aligned}$

Therefore, the value of $t_{4}$ is $-14~336x^5$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we investigated some patterns with Pascal's triangle. We considered:

    <!-- -->

    -   the recursive pattern used to generate the triangle,
    -   the Hockey Stick pattern, and
    -   the row sum pattern.

    We saw that there is a relationship between the elements of row $n$ of Pascal's triangle and the expansion of $(a+b)^n$. We used that relationship to:

    <!-- -->

    -   Expand $(a+b)^n$ using the Binomial Theorem.
    -   Expand $(a+b)^n$ using patterns we established.
    -   Determine specific terms in the expansion of $(a+b)^n$ using the Binomial Theorem's general term $t_{r+1}=C(n,r)a^{n-r}b^r$.

### Take It With You

There is an Extension section to this lesson. Take some time to delve a little deeper into this lesson using the material in the Extension section.

## Extension: $C(n,r)$ and Pascal's Triangle

In this lesson, the idea of combinations were very briefly introduced.

!!! info ""

    Recall

    A combination is a collection of objects in which the order of the objects does not matter. The number of combinations of $r$ objects taken from a group of $n$ objects is given by $C(n,r)$. In other words, $C(n,r)$ is the number of ways to choose $r$ objects from a total of $n$ objects.

We also noted two related facts:

<!-- -->

1.  The entry in row $n$ and column $r$ of Pascal's triangle is equal to the number of unique paths that start at the top of the triangle and reach the entry in the $n$<sup>th</sup> row and $r$<sup>th</sup> column. Paths only include downward moves through the triangle.
2.  The entry in row $n$ and column $r$ of Pascal's triangle is $C(n,r)$.

The latter of these two facts was stated without any justification. Let's see now why it is true.

### The Number of Paths in Pascal's Triangle

During the lesson, an explanation was given about why each entry in Pascal's triangle is equal to the number of unique paths that start at the top of the triangle and reach that entry, where paths only include downward moves through the triangle.

For example, we saw that there are $6$ unique paths from the top of the triangle through the entry in row $n=4$ and column $r=2$.

![Pascal's triangle with 7 rows.](../../../assets/cemc/sequences-series-and-financial-literacy/3951e60e-Pascals-numberofpaths-5.svg)

Let's devise a way to list the paths. Starting at the top of the triangle, the first move in the path is either "down and to the left" or "down and to the right." In fact, at each position these are the only two options for the next move in the path. Thus, we can describe any path as a sequence of $L$s (for "down and to the left") and $R$s (for "down and to the right"). We will call such a listing a "path sequence." For example, one path sequence that arrives at the entry with $n=4$ and $r=2$ is $LRRL$.

Each path in the triangle has a unique path sequence. Here are the $6$ paths that arrive at the $n=4$ and $r=2$ entry:

<!-- -->

1.  $LLRR$
2.  $LRLR$
3.  $LRRL$
4.  $RLLR$
5.  $RLRL$
6.  $RRLL$

For any position in the triangle, we can predict how many $L$s and $R$s are needed for a path sequence that describes a path that arrives at that position in the triangle:

<!-- -->

-   Since each incidence of either an $L$ or $R$ represents moving down one position, a path sequence of a path that ends in row $n$ must have length $n$.
-   Since each incidence of an $L$ keeps the path in the same column and each incidence of an $R$ changes the path to the subsequent column, a path sequence of a path that ends in column $r$ must contain $r$ $R$s.

Thus, the number of paths to row $n$ and column $r$ is equal to the number of arrangements of a total of $n$ $L$s and $R$s, where there are $r$ $R$s. This is equivalent to $C(n,r)$ for the following reason:

<!-- -->

-   Suppose you have $n$ boxes.

![n amount of boxes.](../../../assets/cemc/sequences-series-and-financial-literacy/48e72588-n-boxes.svg)

<!-- -->

-   You pick $r$ of these boxes in which you will write an $R$. Write an $L$ in the remainder of the boxes.
-   This can be done in $C(n,r)$ ways since $C(n,r)$ is the number of ways to choose $r$ objects from a total of $n$ objects.

Therefore, the number of paths to row $n$ and column $r$ in Pascal's triangle is $C(n,r)$.

#### Final Comment

We still have only begun to scratch the surface of the mathematics of $C(n,r)$ and combinations. An entire branch of mathematics, known as Combinatorics, is devoted to the study of combinations and related topics.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Pascal's Triangle.

## Explore This 1

### Explore This 1

#### This review item is taken from* Patterns in Pascal's Triangle.

<div class="applet" style="aspect-ratio: 823 / 434"><iframe src="https://www.geogebra.org/material/iframe/id/bzvdfqtk/width/823/height/434/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/bzvdfqtk)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/bzvdfqtk](https://ggbm.at/bzvdfqtk)</small>

## Explore This 2

### Explore This 2

#### This review item is taken from* Patterns in Pascal's Triangle.

<div class="applet" style="aspect-ratio: 748 / 456"><iframe src="https://www.geogebra.org/material/iframe/id/fzs9csh3/width/748/height/456/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/fzs9csh3)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/fzs9csh3](https://ggbm.at/fzs9csh3)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Pascal's Triangle and Binomial Expansions.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Determining Specific Terms in a Binomial Expansion.

## Exercises

1.  Recall the Try This problem presented in this lesson:

    A coin is placed on the grid as shown below. The coin can only move down or right. How many paths are possible to move the coin from the top-left square to the bottom-right square? The coin cannot pass through the square marked with an X.

    ![A grid with 5 rows and 7 columns where row 1, column 1 is the start, row 5, column 7 is the finish, and cell row 3, column 4 is marked with an X.](../../../assets/cemc/sequences-series-and-financial-literacy/7b5ac07e-try-this-1.svg)

    For this grid with the indicated blocked square, we found $110$ unique paths from the top-left corner to the bottom-right corner, as shown below.

    ![See adjacent alternative format for the numbers within each cell.](../../../assets/cemc/sequences-series-and-financial-literacy/423485ed-try-this-5.svg)

    |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- |
    | Start<br> 1 | 1 | 1 | 1 | 1 | 1 | 1 |
    | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
    | 1 | 3 | 6 | X | 5 | 11 | 18 |
    | 1 | 4 | 10 | 10 | 15 | 26 | 44 |
    | 1 | 5 | 15 | 25 | 40 | 66 | Finish<br> 110 |

    <!-- -->

    a.  Determine the number of unique paths from the top-left square to the bottom-right square for the same grid, but with the blocked square in the bottom row and middle column.

        ![](../../../assets/cemc/sequences-series-and-financial-literacy/6e0a46ee-Q1-1.svg)

    b.  Using the same grid, if you wanted to create the greatest number of unique paths, where should you place the X? Note that you may not place the X in either the top-left or bottom-right position.

    c.  Using the same grid, if you wanted to create the least number of unique paths, where should you place the X? Note that you may not place the X in either the top-left or bottom-right position.

2.  In this lesson you looked at Pascal's Identity, the Hockey Stick pattern, and the Row Sum pattern. Find and describe at least two more patterns.

3.  Notice that rows $0$, $1$, and $3$ of Pascal's triangle are the first three rows that contain only odd entries.

    ![Pascal's triangle with 6 rows. Row 0 contains 1. Row 1 contains 1, 1. Row 3 contains 1, 3, 3, 1.](../../../assets/cemc/sequences-series-and-financial-literacy/e9f69a45-Q3.svg)

    <!-- -->

    a.  Determine the row numbers of the next two rows that contain only odd entries.
    b.  Assuming the pattern in the row numbers continues, write a general term of the sequence of row numbers that contain only odd entries.

4.  Use the binomial theorem to expand and simplify $(3x-2)^4$.

5.  Determine the constant term in the expansion of $\left(3x^3+\dfrac{2}{x} \right)^4$.

6.  In the expansion of $(3x+q)^7$, the coefficient of $x^5$ is $81~648$. Determine the value(s) of $q$.

7.  In the expansion of $(px+1)^6$, the coefficient of $x^3$ is $160$. Determine the value(s) of $p$.

8.  Determine all expressions of the form $(a+b)^n$ that have binomial expansion

    $\begin{aligned} (a+b)^n &= 729x^6-7290x^5y+30~375x^4y^2-67~500x^3y^3 \\[2px] & \hspace{60px} +84~375x^2y^4-56~250xy^5+15~625y^6 \end{aligned}$

9.  Show that there is no constant term in the expansion of $\left(2x^3-\dfrac{5}{\sqrt{x}}\right)^6$ .

10. Determine all expressions of the form $(a+b)^7$ whose binomial expansions have $t_3=6048x^{10}$ and $t_5 = 22~680x^6$.

??? success "Answers"

    1.  <!-- -->

        a.  $175$ unique paths

            ![See adjacent alternative format for the numbers within each cell.](../../../assets/cemc/sequences-series-and-financial-literacy/fa3f36c1-Q1-2.svg)

            |   |   |   |   |   |   |   |
            | --- | --- | --- | --- | --- | --- | --- |
            | Start<br> 1 | 1 | 1 | 1 | 1 | 1 | 1 |
            | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
            | 1 | 3 | 6 | 10 | 15 | 21 | 28 |
            | 1 | 4 | 10 | 20 | 35 | 56 | 84 |
            | 1 | 5 | 15 | X | 35 | 91 | Finish<br> 175 |

        b.  Place the "X" in the bottom-left or top-right corner.

        c.  Place the "X" in the first row/second column or in the last row/second-last column.

    2.  There are many more patterns in Pascal’s triangle. See the Solutions for some of them.

    3.  <!-- -->

        a.  Rows $7$ and $15$
        b.  $t_k=2^{k-1}-1, ~k \in \mathbb{N}$

    4.  $81x^4-216x^3+216x^2 - 96x+16$

    5.  The constant term is $96$.

    6.  $q=\pm4$

    7.  $p=2$

    8.  $(3x-5y)^6$ or $(-3x+5y)^6$

    9.  The simplified general term is $t_{r+1}=C(6,r)(2)^{6-r}(-5)^rx^{18-\frac72r}$. Since $18-\dfrac72r \ne 0$ for a non-negative integer $r$ between $0$ and $6$ inclusive, the binomial expansion does not have a constant term.

    10. $(2x^2+3)^7$ or $(2x^2-3)^7$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  There are many more patterns in Pascal’s triangle. Here are some.

        The entries in the $r=1$ column form the sequence of the natural numbers.

        ![Pascal's triangle with the r=1 column highlighted which includes values 1, 2, 3, 4, 5, 6, and 7.](../../../assets/cemc/sequences-series-and-financial-literacy/6e01dfe8-Q2-1.svg)

        The entries in the $r=2$ column form the sequence of the triangular numbers. Each triangular number is the number of dots required to form an equilateral triangle with a base equal to the term number.

        ![Pascal's triangle with the r=2 column highlighted which includes values 1, 3, 6, 10, 15, and 21.](../../../assets/cemc/sequences-series-and-financial-literacy/66d4a933-Q2-2.svg)

        The entries in the $r=3$ column form the sequence of the tetrahedral numbers. Each tetrahedral number is the number of marbles required to create a tetrahedron with a height equal to the term number.

        ![Pascal's triangle with the r=3 column highlighted which includes values 1, 4, 10, 20, and 35.](../../../assets/cemc/sequences-series-and-financial-literacy/8a3bcc3a-Q2-3.svg)

        For all $n \ge 2$, $C(n,1)^2=C(n,2)+C(n+1,2)$. For example, for $n=5$,

        $C(5,1)^2=5^2=25=10+15=C(5,2)+C(6,2)$

        ![](../../../assets/cemc/sequences-series-and-financial-literacy/e63e6bb7-Q2-4.svg)

    3.  There is no solution provided for this question.

    4.  We will complete this question with two methods: using the Binomial Theorem and using the patterns.

        **Method 1: Using Binomial Theorem**

        To expand $(3x-2)^4$, we apply the Binomial Theorem with $a=3x$, $b=-2$, and $n=4$:

        $\begin{aligned} (3x-2)^4 &= C(4,0)(3x)^4+C(4,1)(3x)^3(-2)+C(4,2)(3x)^2(-2)^2 \\[2px] &\hspace{60px} + C(4,3)(3x)(-2)^3+C(4,4)(-2)^4 \end{aligned}$

        The terms of the form $C(4,r)$ are taken from the $n=4$ row of Pascal's triangle:

        ![Pascal's triangle where n = 4 has values 1, 4, 6, 4, 1.](../../../assets/cemc/sequences-series-and-financial-literacy/c50a22e7-Q4.svg)

        Therefore, we can substitute for each $C(4,r)$ and then simplify each term:

        $\begin{aligned} (3x-2)^4 &= C(4,0)(3x)^4+C(4,1)(3x)^3(-2)+C(4,2)(3x)^2(-2)^2 \\[2px] & \hspace{60px} + C(4,3)(3x)(-2)^3+C(4,4)(-2)^4\\[5px] & = (3x)^4+4(3x)^3(-2)+6(3x)^2(-2)^2 + 4(3x)(-2)^3+(-2)^4\\[5px] & = 81x^4+(4)(27)(-2)x^3+6(9)(4)x^2 + 4(3)(-8)x+16\\[5px] & = 81x^4-216x^3+216x^2 - 96x+16 \end{aligned}$

        **Method 2: Using Patterns**

        In the expansion of $(3x-2)^4$:

        Coefficients: The unsimplified coefficients are the entries from row $n=4$ of Pascal's triangle.

        <!-- -->

        -   Each term's unsimplified coefficient is $1$, $4$, $6$, $4$, and $1$ respectively.

        Exponents on $a$: Start at $n=4$ and reduce by $1$ for each new term.

        <!-- -->

        -   Each term's power of $3x$ is $(3x)^4$, $(3x)^3$, $(3x)^2$, $3x$, and $(3x)^0$ respectively.

        Exponents on $b$: Start at $0$ and increase by $1$ for each new term.

        <!-- -->

        -   Each term's power of $-2$ is $(-2)^0$, $-2$, $(-2)^2$, $(-2)^3$, and $(-2)^4$ respectively.

        Therefore,

        $\begin{aligned} (3x-2)^4 &= (1)(3x)^4(-2)^0+(4)(3x)^3(-2)+(6)(3x)^2(-2)^2 \\[2px] & \hspace{60px} + (4)(3x)(-2)^3+(1)(3x)^0(-2)^4\\[5px] & = (3x)^4+4(3x)^3(-2)+6(3x)^2(-2)^2 + 4(3x)(-2)^3+(-2)^4\\[5px] & = 81x^4+(4)(27)(-2)x^3+6(9)(4)x^2 + 4(3)(-8)x+16\\[5px] & = 81x^4-216x^3+216x^2 - 96x+16 \end{aligned}$

    5.  There is no solution provided for this question.

    6.  We calculate the simplified general term using $a=3x$, $b=q$, and $n=7$:

        $\begin{aligned} t_{r+1} &= C(n,r)a^{n-r}b^r\\ &= C(7,r)(3x)^{7-r}q^r\\ &= C(7,r)(3)^{7-r}q^rx^{7-r}\\ \end{aligned}$

        The $r$-value corresponding to the $x^5$ term is given by $7-r=5$ or $r=2$.

        Therefore, the term containing $x^5$ is of the form:

        $\begin{aligned} t_{r+1} &= C(7,r)(3)^{7-r}q^rx^{7-r}\\ t_{2+1}&= C(7,2)(3)^{7-2}q^2x^{7-2}\\ t_3&= C(7,2)(3)^{5}q^2x^5\\ \end{aligned}$

        We note the following:

        <!-- -->

        -   From Pascal's triangle, we know that $C(7,2)=21$.
        -   As given in the question, the coefficient of $x^5$ is $81~648$.

        Thus:

        $\begin{aligned} C(7,2)(3)^{5}q^2 &= 81~648\\ 21(3)^{5}q^2 &= 81~648\\ 5103q^2 &= 81~648\\ q^2 &= 16\\ q &= \pm 4 \end{aligned}$

        Therefore, the two possible values of $q$ are $q=\pm4$.

    7.  There is no solution provided for this question.

    8.  To determine an expression of the form $(a+b)^n$ that has binomial expansion

        $\begin{aligned}(a+b)^n&=729x^6-7290x^5y+30~375x^4y^2-67~500x^3y^3 \\[2px] &\hspace{60px} +84~375x^2y^4-56~250xy^5+15~625y^6 \end{aligned}$

        first recall that there are $n+1$ terms in the expansion of $(a+b)^n$. Since there are $7$ terms in this expansion, we have that $n=6$.

        Further, the first term in the expansion of $(a+b)^6$ is $a^6$. This gives:

        $\begin{aligned} a^6 &= 729x^6\\ a &= \pm \sqrt[6]{729x^6}\\ &= \pm 3x \end{aligned}$

        In addition, the last term in the expansion of $(a+b)^6$ is $b^6$. This gives:

        $\begin{aligned} b^6 &= 15~625y^6\\ b &= \pm \sqrt[6]{15~625y^6}\\ &= \pm 5y \end{aligned}$

        Notice that the terms in the given expansion alternate signs from positive to negative. Consider the signs of each of the possible expansions with $a=\pm3x$ and $b=\pm5y$:

        <!-- -->

        -   $(3x+5y)^6$ consists of only positive terms so its expansion also contains only positive terms.
        -   $(-3x-5y)^6$ has only positive terms in its expansion since $(-3x-5y)^6=[(-1)(3x+5y)]^6=(-1)^6(3x+5y)^6$.
        -   $(3x-5y)^6$ has alternating signs in its expansion. Note that the first term is positive since $(3x)^6$ is positive.
        -   $(-3x+5y)^6$ has alternating signs in its expansion. Note that the first term is positive since $(-3x)^6$ is positive.

        Therefore, there are two possible expressions of the form $(a+b)^n$ with the given expansion: $(3x-5y)^6$ or $(-3x+5y)^6$.

    9.  There is no solution provided for this question.

    10. Since $n=7$ and $t_3=6048x^{10}$, we have:

        $\begin{aligned} t_{r+1} &= C(n,r)a^{n-r}b^r\\ t_{2+1} &= C(7,2)a^{7-2}b^2\\ t_3 &= 21a^5b^2\\ 6048x^{10} &= 21a^5b^2\\ 288x^{10} &= a^5b^2\\ \end{aligned}$

        We can rearrange this equation to isolate for $b^2$:

        $$
        b^2 = \dfrac{288x^{10}}{a^5} \tag{1}
        $$

        Further, since $t_5 = 22~680x^6$, we have:

        $\begin{aligned} t_{r+1} &= C(n,r)a^{n-r}b^r\\ t_{4+1} &= C(7,4)a^{7-4}b^4\\ t_5 &= 35a^3b^4\\ 22~680^{6} &= 35a^3b^4\\ 648x^6 &= a^3b^4\\ 648x^6 &= a^3(b^2)^2\\ \end{aligned}$

        Substituting Equation $(1)$ into this result:

        $\begin{aligned} 648x^6 &= a^3(b^2)^2\\ 648x^6 &= a^3\left(\dfrac{288x^{10}}{a^5}\right)^2\\ 648x^6 &= a^3\left(\dfrac{82~944x^{20}}{a^{10}}\right)\\ 648x^6 &= \dfrac{82~944x^{20}}{a^7}\\ a^7 &= \dfrac{82~944x^{20}}{648x^6}\\ a^7 &= 128x^{14}\\ a &= \sqrt[7]{128x^{14}}\\ a &= 2x^2 \end{aligned}$

        Substituting this result into Equation $(1)$:

        $\begin{aligned} b^2 &= \dfrac{288x^{10}}{a^5}\\ b^2 &= \dfrac{288x^{10}}{(2x^2)^5}\\ b^2 &= \dfrac{288x^{10}}{32x^{10}}\\ b^2 &= 9\\ b &= \pm3 \end{aligned}$

        Therefore, there are two possible expressions of the form $(a+b)^7$ with the given expansion: $(2x^2+3)^7$ or $(2x^2-3)^7$.
