---
title: "Lesson 7: Solving Annuity Problems as Geometric Series"
source: "https://courseware.cemc.uwaterloo.ca/45/157/assignments/1214"
course: "Sequences, Series, and Financial Literacy"
---

# Lesson 7: Solving Annuity Problems as Geometric Series

## Let's Start Thinking

### Geometric Series

In a previous lesson, geometric series were introduced.

Recall that a geometric series is:

<!-- -->

-   The sum of the terms of a geometric sequence.
-   The sum of a list of terms in which the ratios of consecutive terms is constant.

E.g., $56+28+14+7+\cdots$ is a geometric series because

<!-- -->

-   it is a sum, and
-   the terms have a common ratio of $r=\dfrac12$.

In this lesson, we will look at a financial application of the geometric series formula.

!!! abstract "Lesson goals"

    <!-- -->

    -   Identify different types of annuities.
    -   Design spreadsheets, including amortization tables, to calculate the balance of an annuity.
    -   Solve for the future value and present value of an annuity using the geometric series formula.
    -   Derive formulas for the future value and present value of an ordinary simple annuity using the geometric series formula.
    -   Apply the formulas for the future value and present value of an ordinary simple annuity to solve annuity problems.

### Try This

At the end of every year, Ronin deposits $\$1500$ into an account that pays $4.8\%$ per year compounded annually. If the starting balance was zero, determine the balance in the account at the end of the $8$<sup>th</sup> year.

## What Is an Annuity?

### Some Scenarios

In this lesson, we will investigate financial applications of geometric series. We start by defining some terms by considering several scenarios:

<!-- -->

1.  Mavis invests $\$5000$ in an account that pays $3.2\%$ per year compounded monthly.
2.  Xander invests $\$80$ at the beginning of every month in an account that pays $6\%$ per year compounded monthly.
3.  Pierce will need to have $\$900$ in two years to pay for his first-year university books. He will make equal semi-annual deposits (starting six months from now) into an account that pays $4.8\%$ per year compounded semi-annually.
4.  Vivian plans to establish a scholarship fund. She would like the fund to pay $\$1000$ per year for the next $10$ years. The fund will pay interest at $8\%$ per year compounded quarterly.

We begin by comparing and contrasting these scenarios:

<!-- -->

-   **Equal Payments**

Notice that Scenarios 2-4 each have a series of equal payments or deposits, not just a single payment or deposit (as in Scenario 1). In Scenarios 2-4, equal amounts of money are being paid at equally-spaced time intervals.

Scenario 1 has only one deposit; as such, it is modelled as a single compound interest problem.

Scenarios 2-4 have equal payments made at equally-spaced time intervals; thus, they are modelled as a series of compound interest problems.

<!-- -->

-   **Starting and Ending Values**

Scenarios 2-4 can be further classified by considering their starting and ending values.

As we did in the lesson on compound interest, when solving problems involving a series of compound interest problems, we call the starting value the present value and we call the ending value the future value.

| Scenario | **Starting Value**<br>**(or Present Value)** | **Ending Value**<br>**(or Future Value)** | Regular Payment |
| --- | --- | --- | --- |
| 2 | $\$0$ | Unknown, but not $\$0$ | $\$80$ |
| 3 | $\$0$ | $\$900$ | Unknown |
| 4 | Unknown, but not $\$0$ | $\$0$ | $\$1000$ |

Later in this lesson, we will develop two formulas for situations that have equal payments made at equally-spaced time intervals: one for calculating the future value and one for calculating the present value.

### Definitions

!!! info ""

    An annuity is a series of equal payments made at equally-spaced time intervals. We call equal payments made at equally-spaced time intervals regular payments. The equally-spaced time interval is the payment period.

For example:

Scenario 1: Mavis invests $\$5000$ in an account that pays $3.2\%$ per year compounded monthly.

<!-- -->

-   This is not an annuity because there is only one payment ($\$5000$).

Scenario 2: Xander invests $\$80$ at the beginning of every month in an account that pays $6\%$ per year compounded monthly.

<!-- -->

-   This is an annuity because there are several equal payments (each of $\$80$) made at equally-spaced time intervals (monthly). We say that each month is a payment period.

!!! info ""

    An ordinary annuity is an annuity in which the regular payments are made at the end of each payment period.

    An annuity due is an annuity in which the regular payments are made at the beginning of each payment period.

For example:

Scenario 3: Pierce will need to have $\$900$ in two years to pay for his first-year university books. He will make equal semi-annual deposits (starting six months from now) into an account that pays $4.8\%$ per year compounded semi-annually.

<!-- -->

-   This is an annuity because there are regular payments (each of an unknown amount made semi-annually). It is an ordinary annuity because the payments are made at the end of each six-month payment period (Pierce makes his first deposit six months from now).

Scenario 2: Xander invests $\$80$ at the beginning of every month in an account that pays $6\%$ per year compounded monthly.

<!-- -->

-   As before, this is an annuity. It is an annuity due because the regular payments are made at the beginning of each payment period.

In this courseware, our main focus will be on ordinary annuities.

!!! info ""

    A simple annuity is an annuity in which the payment period is the same as the interest period (also known as the compounding period or conversion period). In other words, the payment frequency and compounding frequency are the same.

    A general annuity is an annuity in which the payment period is not the same as the interest period (or conversion period). In other words, the payment frequency and compounding frequency are different.

For example:

Scenario 3: Pierce will need to have $\$900$ in two years to pay for his first-year university books. He will make equal semi-annual deposits (starting six months from now) into an account that pays $4.8\%$ per year compounded semi-annually.

<!-- -->

-   As before, this is an annuity. It is a simple annuity because the payment periods and compounding periods are the same: Pierce deposits every six months and the interest is compounded semi-annually.

Scenario 4: Vivian plans to establish a scholarship fund. She would like the fund to pay $\$1000$ per year for the next $10$ years. The fund will pay interest at $8\%$ per year compounded quarterly.

<!-- -->

-   This is an annuity because there are regular payments (each of $\$1000$ made annually). It is a general annuity because the payment periods (annually) are different than the compounding periods (quarterly).

In this lesson, when we make calculations with annuities, our main focus will be on ordinary simple annuities.

### Example 1

!!! info ""

    Cho borrows $\$850$. The loan charges $8.4\%$ per year compounded semi-annually. Cho is required to pay off the loan in $2$ years by making equal semi-annual payments. Payments are due at the end of every six months.

    <!-- -->

    a.  Explain why this situation is an annuity.
    b.  Determine if this annuity is an ordinary annuity or an annuity due.
    c.  Determine if this annuity is a simple or general annuity.

??? success "Solution"

    <!-- -->

    a.  Cho is required to make equal semi-annual payments. Thus, since regular payments are being made, this is an annuity.
    b.  Since the regular payments are due at the end of each payment period, this is an ordinary annuity.
    c.  Since the payment period and compounding period are the same (they are both semi-annual), this is a simple annuity.

### Check Your Understanding 1

#### Question — Version 1

Calliope borrows $\$700$. She agrees to repay the loan in one year by paying $\$900$ to the lender. Determine the effective monthly compounding interest rate.

Select the description that best describes the scenario above:

<!-- -->

a.  Ordinary Simple Annuity
b.  Ordinary General Annuity
c.  Simple Annuity Due
d.  General Annuity Due
e.  Not an Annuity

#### Answer — Version 1

<!-- -->

e.  Not an Annuity

#### Feedback — Version 1

This is not an annuity; there are no regular payments.

#### Question — Version 2

Hetty has a mortgage of $\$280~000$ borrowed at $4.4\%$ per year compounded semi-annually. She makes regular monthly payments at the end of each month. Determine the amount of her regular payment if the mortgage is to be paid off in $20$ years.

Select the description that best describes the scenario above:

<!-- -->

a.  Ordinary Simple Annuity
b.  Ordinary General Annuity
c.  Simple Annuity Due
d.  General Annuity Due
e.  Not an Annuity

#### Answer — Version 2

<!-- -->

b.  Ordinary General Annuity

#### Feedback — Version 2

<!-- -->

-   This is an annuity because regular payments are made: Hetty makes monthly mortgage payments.
-   It is an ordinary annuity because the payments are made at the end of each month.
-   It is a general annuity because the payment period and compounding period differ. The payments are monthly but the interest is compounded semi-annually.

#### Question — Version 3

Ismael purchases a $\$500$ phone by financing the phone at $10\%$ oer year compounded monthly. He will make equal monthly payments for the next $24$ months. His first payment is due today. Determine the amount of each regular payment and the total interest paid.

Select the description that best describes the scenario above:

<!-- -->

a.  Ordinary Simple Annuity
b.  Ordinary General Annuity
c.  Simple Annuity Due
d.  General Annuity Due
e.  Not an Annuity

#### Answer — Version 3

<!-- -->

c.  Simple Annuity Due

#### Feedback — Version 3

<!-- -->

-   This is an annuity because regular payments are made: Ismael makes monthly financing payments.
-   It is an annuity due because the payments are made at the beginning of each month: Ismael's first payment is due immediately.
-   It is a simple annuity because the regular payments and the compounding are the same: they are both monthly.

## Annuities and Spreadsheets

### An Introduction to Spreadsheets

A spreadsheet is a computer application that is used to store, organize, and manipulate data.

A spreadsheet is organized as a grid of cells. These cells can be referred to by their column and row position, where columns are vertical and rows are horizontal.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 |   |   |   |   |   |
| 2 |   |   |   |   |   |
| 3 |   |   |   |   |   |
| 4 |   |   |   |   |   |
| 5 |   |   |   |   |   |
| 6 |   |   |   |   |   |

In this image, the top line consisting of letters A, B, C, $\ldots$ indicates the name of each column; the leftmost line of numbers 1, 2, 3, $\ldots$ indicates the name of each row. Therefore, the highlighted cell is referred to as C2, since it is in column C and row 2.

Spreadsheets have functions that allow the user to quickly manipulate the data within the spreadsheet. For instance, there are built-in commands that will calculate the sum of a list of numbers or graph a data set.

In this part of the lesson, we will use spreadsheets to make calculations involving annuities.

### Example 2

!!! info ""

    $\$3500$ is invested at the end of each year in an account that pays $5.2\%$ per year compounded annually. Determine the balances at the end of each of the first two years.

??? success "Solution"

    To determine the balance at the end of the first year, note the following.

    <!-- -->

    -   At the beginning of the first year, the balance is $\$0$.
    -   Since the first regular payment is not made until the end of the first year, there is no interest earned during the first year since the balance in the account is $\$0$ throughout the first year.
    -   At the end of the first year, $\$3500$ is deposited into the account. This is the only money in the account at this point.

    Therefore, the balance at the end of the first year is $\$3500$.

    To determine the balance at the end of the second year, note the following.

    <!-- -->

    -   At the beginning of the second year, the balance is $\$3500$.
    -   Since the second regular payment is not made until the end of the second year, the interest earned in the second year is $5.2\%$ of $\$3500$ or $0.052 \times \$3500$, so that the interest in the second year is $\$182$.
    -   At the end of the second year, $\$3500$ is deposited into the account. The total amount of money in the account is the sum of the balance at the beginning of the second year, the interest earned in the second year, and the regular payment in the second year: $\$3500 + \$182 + \$3500 = \$7182$.

    Therefore, the balance at the end of the second year is $\$7182$.

    If the situation in this example lasted for many years, the process used to solve the question would be the same but the work would be very tedious. We will next see how a spreadsheet can be used to quickly make these calculations for any number of years. In a spreadsheet, once a formula has been entered into one cell, it can quickly be applied to other cells too. For instance, a "fill down" command can be used to apply a formula entered in one cell to the cells immediately below.

    You are encouraged to use a spreadsheet program on your computer to create the spreadsheet in the following slideshow using the instructions given in the slideshow.

### Future Value of an Annuity

A spreadsheet is a helpful tool when analyzing annuities.

Let's build a spreadsheet now to calculate the future value of an annuity. We're going to use a specific future value problem to see how the spreadsheet can be built, but the scenario we're given doesn't really matter.

Sara invests $\$1250$ at the end of every year into an account that pays $3.8\%$ per year compounded annually. Determine the balance in the account after $5$ years.

Here's how we will set up the spreadsheet.

<!-- -->

-   Our first column will track which period each row is about. We could put the header of this column as "Year" in this case, but "Period" is more general. For instance, a different situation could have, say monthly payments.
-   We want this spreadsheet to track the balance in Sarah's account, so we need a column for the "Balance" at the beginning of the period.
-   In each period, there will be "Interest Earned," so that is our next column.
-   There is also a payment made in each period, so we need a "Payment'" column.
-   We will have the "Balance at the End of the Period" as the final column.
-   We require the balance at the end of five years. Therefore, the table will need to have five periods in it.

Here is the table so far.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Period | Balance at<br> Beginning of<br> the Period ($\$$) | Interest ($\$$) | Payment ($\$$) | Balance at<br> End of<br> the Period ($\$$) |
| 2 | 1 |   |   |   |   |
| 3 | 2 |   |   |   |   |
| 4 | 3 |   |   |   |   |
| 5 | 4 |   |   |   |   |
| 6 | 5 |   |   |   |   |

At the beginning of Year 1, the balance in the account is $0.00$. The interest earned in Year 1 is $3.8\%$ of the balance at the start of Year 1. We can write that with a cell reference formula as $=0.038*$B2. Since there is no starting balance, the interest in Year 1 is $0$. Then we have a payment. So the balance at the end of Year 1 is the sum of B2, C2, and D2 cells, or $1250.00$. This amount becomes the starting balance at the beginning of Year 2. As a cell reference, we have $=$E2.

We now have the following table.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Period | Balance at<br> Beginning of<br> the Period ($\$$) | Interest ($\$$) | Payment ($\$$) | Balance at<br> End of<br> the Period ($\$$) |
| 2 | 1 | 0.00 | =0.038\*B2 | 1250.00 | =B2+C2+D2 |
| 3 | 2 | =E2 |   |   |   |
| 4 | 3 |   |   |   |   |
| 5 | 4 |   |   |   |   |
| 6 | 5 |   |   |   |   |

Now that the spreadsheet has been setup with all of the proper cell references, we can use a fill down command in the spreadsheet to populate all of the entries in the table. These spreadsheet cells have been formatted to display two decimal places, for dollars and cents.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Period | Balance at<br> Beginning of<br> the Period ($\$$) | Interest ($\$$) | Payment ($\$$) | Balance at<br> End of<br> the Period ($\$$) |
| 2 | 1 | 0.00 | 0.00 | 1250.00 | 1250.00 |
| 3 | 2 | 1250.00 | 47.50 | 1250.00 | 2547.50 |
| 4 | 3 | 2547.50 | 96.81 | 1250.00 | 3894.31 |
| 5 | 4 | 3894.31 | 147.98 | 1250.00 | 5292.29 |
| 6 | 5 | 5292.29 | 201.11 | 1250.00 | 6743.40 |

Before you continue this video, use the cell reference formulas to convince yourself that these values are correct, other than perhaps some slight rounding error.

The balance in Sarah's account after five years is the value in cell E6, $6743.40$. Therefore, Sara has $\$6743.40$ in her account at the end of $5$ years.

We have investigated the future value of an annuity using a spreadsheet. Recall from a previous lesson that we use $FV$ to represent the future value of an account, where $FV$ is a single variable name (it is not $F\times V$).

Previously, we also defined the term "principal."

!!! info ""

    Recall

    The principal of an investment (or loan) is the original amount deposited into the investment (or the amount borrowed at the start of the loan).

In the next Explore This, you can investigate the graph of the future value of an annuity.

### Explore This 1

#### Description

Every month, Xiulan deposits an amount of money into an account that pays a set interest rate per year compounded monthly. The following graphs show the balance of Xiulan's ordinary simply annuity over the next $20$ years, with time along the $x$-axis and future value in dollars along the $y$-axis.

Different monthly payment amounts and annual interest rates are given to show how the future value is affected. What type of growth is taking place?

**Example 1**

![The values are various points are the graph are: (0,0), (5,19945), (10,48930), (15,91056), and (20,152276).](../../../assets/cemc/sequences-series-and-financial-literacy/7139458d-XT1_1.png)

<!-- -->

-   Monthly payment $=\$275$
-   Annual interest rate $=7.5\%$
-   Value in $20$ years $=\$152~276$

**Example 2**

![The values are various points are the graph are: (0,0), (5,12929), (10,27948), (15,45394), and (20,65660).](../../../assets/cemc/sequences-series-and-financial-literacy/e01e56c2-XT1_2.png)

<!-- -->

-   Monthly payment $=\$200$
-   Annual interest rate $=3\%$
-   Value in $20$ years $=\$65~660$

**Example 3**

![The values are various points are the graph are: (0,0), (5,33941), (10,87081), (15,170283), and (20,300549).](../../../assets/cemc/sequences-series-and-financial-literacy/56f5f195-XT1_3.png)

<!-- -->

-   Monthly payment $=\$450$
-   Annual interest rate $=9\%$
-   Value in $20$ years $=\$300~549$

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Interactive Version

[Ordinary Simple Annuity](https://ggbm.at/gmwkbdbu)

### Explore This 1 Summary

Perhaps you noticed in Explore This 1 that the future value of an ordinary simply annuity appears to follow an exponential relationship. Later in this lesson, we will see that this is indeed the case.

### Present Value of an Annuity

Earlier in this lesson, we developed a spreadsheet to calculate an annuity that was amassing a large sum of money in the future. It is also possible for an annuity to start with a large sum of money that gets reduced by the regular payment. A loan works in this way.

Consider this situation. Misha borrows $\$5000$ at an interest rate of $5\%$ per year compounded annually. Determine how long it will take to pay off the loan if he makes regular annual payments of $\$985$. His payments begin at the end of the first year.

Let's analyze this situation with a spreadsheet. We will set up our spreadsheet as follows.

<!-- -->

-   Our first column, "Payment Number," will track which payment the row is about. We don't know how many payments will be needed. So for now we will just list up to 2 payments.
-   Next, we will have a column for the "Payment."
-   Then the next two columns show how the payment is applied to the loan. Some of each payment goes to the "Interest Paid," and the remainder is the "Amount of Principal Paid."
-   Finally, we will have the "Outstanding Balance" of the loan as the last column.

Here is the table so far.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Payment <br> Number | Payment (\$) | Interest Paid (\$) | Principal Paid (\$) | Outstanding Balance (\$) |
| 2 | 0 |   |   |   |   |
| 3 | 1 |   |   |   |   |
| 4 | 2 |   |   |   |   |
| 5 |   |   |   |   |   |
| 6 |   |   |   |   |   |
| 7 |   |   |   |   |   |
| 8 |   |   |   |   |   |

Since the payments start at the end of the first year, we need a first row starting with payment $0.00$. The only other number we need in this row is the outstanding balance, which is $5000$. As before, we have formatted the table to display money values to two decimal places.

Suppose Misha borrowed the $\$5000$ on January 1. He doesn't make his first payment until the end of the year on December 31. So that means that interest has accrued during that first year, which Misha has to pay. The interest is $5\%$ of the outstanding balance, or $0.05*$E2, which works out to $\$250$.

So if Misha borrowed this money from the bank, then when the bank gets Misha's $\$985$, they first take the interest that Misha owes and puts that into their own account. Then the remainder, the payment minus the interest or B3$-$C3, is the amount that gets credited toward Misha's loan to pay off some of the principal. Thus $\$735$ is the principal paid by Misha's first payment.

So of the $\$985$ that Misha pays in Year 1, $\$250$ goes to the bank and $\$735$ reduces the amount that Misha owes. Therefore, the outstanding balance is the previous outstanding balance minus the principal paid, or E2$-$D3. Thus Misha still owes $\$4265$.

We now have the following table.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Payment <br> Number | Payment (\$) | Interest Paid (\$) | Principal Paid (\$) | Outstanding Balance (\$) |
| 2 | 0 |   |   |   | 5000.00 |
| 3 | 1 | 985.00 | =0.05\*E2 | =B3-C3 | =E2-D3 |
| 4 | 2 |   |   |   |   |
| 5 | 3 |   |   |   |   |
| 6 | 4 |   |   |   |   |
| 7 | 5 |   |   |   |   |
| 8 | 6 |   |   |   |   |

Next let's fill down the cell references and the regular payment amount to the next row.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Payment <br> Number | Payment (\$) | Interest Paid (\$) | Principal Paid (\$) | Outstanding Balance (\$) |
| 2 | 0 |   |   |   | 5000.00 |
| 3 | 1 | 985.00 | 250.00 | 735.00 | 4265.00 |
| 4 | 2 | 985.00 | =0.05\*E3 | =B4-C4 | =E3-D4 |
| 5 | 3 |   |   |   |   |
| 6 | 4 |   |   |   |   |
| 7 | 5 |   |   |   |   |
| 8 | 6 |   |   |   |   |

Take a moment to convince yourself that these formulas are doing what we expect them to do. Hopefully as you looked at the cell references, you noticed the following:

<!-- -->

-   The formula in C4, $=0.05*$E3, states that the interest is charged on the outstanding balance. When this formula is evaluated, we get $213.25$.
-   The formula in D4, $=$ B4$-$C4, states that the principal paid is the value of the full payment minus the interest charged. When this formula is evaluated, we get $771.75$.
-   The formula in E4, $=$ E3$-$D4, states that the outstanding balance is the previous balance minus the principal paid. When this formula is evaluated, we get $3493.25$.

Since the outstanding balance is not $0.00$, Misha still owes money on his loan. Thus, we need more rows in the table. When we fill down the cell references, here is the table.

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Payment <br> Number | Payment (\$) | Interest Paid (\$) | Principal Paid (\$) | Outstanding Balance (\$) |
| 2 | 0 |   |   |   | 5000.00 |
| 3 | 1 | 985.00 | =0.05\*E2250.00 | =B3-C3 735.00 | =E2-D3 4265.00 |
| 4 | 2 | 985.00 | =0.05\*E3 213.25 | =B4-C4 771.75 | =E3-D4 3493.25 |
| 5 | 3 | 985.00 | 174.66 | 810.34 | 2682.91 |
| 6 | 4 | 985.00 | 134.15 | 850.85 | 1832.06 |
| 7 | 5 | 985.00 | 91.60 | 893.40 | 938.66 |
| 8 | 6 | 985.00 | 46.93 | 938.07 | 0.59 |

Notice that Misha still has a remaining outstanding balance of $\$0.59$. You can do either of the following:

<!-- -->

-   Arrange to pay in the next payment period (plus interest) — this is known as a drop payment.
-   Arrange to increase his last payment by 59 cents — this is known as a balloon payment.

### Amortization Tables

Previously, we looked at someone paying a loan of $\$5000$. We worked with a spreadsheet that had these first few rows:

|   | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| 1 | Payment <br> Number | Payment (\$) | Interest<br> Paid (\$) | Principal<br> Paid (\$) | Outstanding<br> Balance (\$) |
| 2 | 0 |   |   |   | 5000.00 |
| 3 | 1 | 985.00 | 250.00 | 735.00 | 4265.00 |
| 4 | 2 | 985.00 | 213.25 | 771.75 | 3493.25 |
| 5 | 3 | 985.00 | 174.66 | 810.34 | 2682.91 |

Such a table is called an amortization table. Amortization refers to the process of paying off a debt; this word has its root from the French word for "to deaden" or "to kill." It gives the sense of the process of killing off a debt.

!!! info ""

    Amortization refers to the process of paying off a debt.

    An amortization table is a table that shows the interest paid, principal paid, and outstanding balance for each payment made toward a loan.

We have investigated the present value of an annuity describing a loan using a spreadsheet.

Explore the graph of the balance of a loan in the next Explore This.

### Explore This 2

#### Description

Juliette borrowed $\$750$ at a rate set interest rate per year compounded monthly. Every month, she pays back a certain amount of money. The following graphs shows the outstanding balance of Juliette's loan at the end of each month, with time in months along the $x$-axis and amount owed in dollars along the $y$-axis.

Consider the following:

<!-- -->

-   How does changing the amount of the monthly payment affect the time it takes Juliette to pay off her loan?
-   How does changing the interest rate on the loan affect the time it takes to pay it off?

**Example 1**

![The values are various points are the graph are: (0,750), (40,557.10), (80,292.55), and (0,114).](../../../assets/cemc/sequences-series-and-financial-literacy/e5526c28-XT2_1.png)

<!-- -->

-   Monthly payment $=\$10$
-   Annual interest rate $=9.4\%$
-   Juliette's loan will be paid off in $114$ months.

**Example 2**

![The values are various points are the graph are: (0,750), (20,587.75), (40,383.13), and (0,69).](../../../assets/cemc/sequences-series-and-financial-literacy/4debd7bf-XT2_2.png)

<!-- -->

-   Monthly payment $=\$16$
-   Annual interest rate $=14\%$
-   Juliette's loan will be paid off in $69$ months.

**Example 3**

![The values are various points are the graph are: (0,750), (40,614.84), (80,392.69), and (0,123).](../../../assets/cemc/sequences-series-and-financial-literacy/fbb70163-XT2_3.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

<!-- -->

-   Monthly payment $=\$12$
-   Annual interest rate $=15\%$
-   Juliette's loan will be paid off in $123$ months.

#### Interactive Version

[Repaying A Loan](https://ggbm.at/azbh9gt8)

### Explore This 2 Summary

Perhaps you noticed in Explore This 2 the following things:

<!-- -->

-   As the regular payment increases in value, the time to pay off the loan decreases.
-   As the interest rate increases, the time to pay off the loan increases.

## Future Value of an Annuity

Annuities are applications of both the compound interest formula and geometric series. Therefore, before we begin making calculations related to annuities without using a spreadsheet, we need a brief review of compound interest and geometric series.

### Compound Interest and Future Value

!!! info ""

    Recall

    An account bearing compound interest follows the relation

    $A=P(1+i)^n$

    where,

    <!-- -->

    -   $A$ is the accumulated amount (or the future value),
    -   $P$ is the principal (or the present value),
    -   $i$ is the interest rate per compounding period (or conversion period), and
    -   $n$ is the number of compounding periods (or conversion periods).

### Example 3

!!! info ""

    $\$2000$ is invested at $3.6\%$ per year compounded quarterly. Determine the accumulated amount after two years.

??? success "Solution"

    This is a compound interest problem with:

    <!-- -->

    -   $P=2000$,
    -   $i = \dfrac{0.036}{4}=0.009$, and
    -   $n=2 \times 4=8$.

    Recall that the annual interest rate, $3.6\%$, is divided by $4$ since the interest is calculated four times per year in a quarterly compounding account.

    Likewise, the number of years is multiplied by $4$ to determine the total number of compounding periods.

    Applying the formula:

    $\begin{aligned} A &= P(1+i)^n\\ &= 2000 (1+0.009)^8\\ &= 2000(1.009)^8\\ &= 2148.62 \end{aligned}$

    The final value is rounded to two decimal places since $A$ is measured in dollars and cents. Further, because $A$ is a value in dollars and cents, the "approximately equal to" symbol, $\approx$, has not been used.

    Therefore, the accumulated amount after two years is $\$2148.62$.

### Geometric Series

Recall the following facts about geometric sequences and series.

!!! info ""

    Recall

    A geometric sequence is a sequence in which each term after the first term is obtained by multiplying the previous term by a constant, $r$, called the common ratio.

    The general term of the geometric sequence with first term $a$ and common ratio $r$ is $t_n=ar^{n-1}$.

    A geometric series is the sum of the terms of a geometric sequence.

    The sum of the first $n$ terms of the geometric series with first term $a$ and common ratio $r$ is $S_n=\dfrac{a(r^n-1)}{r-1}$ for $r \ne 1$.

### Example 4

!!! info ""

    Determine the sum of the first $6$ terms of each geometric series.

    <!-- -->

    a.  $3+6+12+\cdots$
    b.  $750+750(1.06)+750(1.06)^2+\cdots$

#### Solution — Part A

Determine the sum of the first $6$ terms of $3+6+12+\ldots$.

The series $3+6+12+\cdots$ is geometric with $a=3$ and $r=2$. Therefore, the sum of the first $6$ terms is:

$\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\ S_6 &= \dfrac{3(2^6-1)}{2-1}\\ &= 3(63)\\ &= 189 \end{aligned}$

#### Solution — Part B

Determine the sum of the first $6$ terms of $750+750(1.06)+750(1.06)^2+\cdots$.

Notice that starting from the first term $a=750$, each term has one extra factor of $r=1.06$.

Therefore, the sum of the first $6$ terms of the series $750+750(1.06)+750(1.06)^2+\cdots$ is approximately:

$\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\[5px] S_6 &= \dfrac{750[(1.06)^6-1]}{1.06-1}\\[5px] &= \dfrac{750[(1.06)^6-1]}{0.06}\\[5px] &\approx 5231.49 \end{aligned}$

Let's now solve for the future value of an annuity using the geometric series formula. We'll do so by revisiting the Try This problem presented at the beginning of the lesson.

### Try This Revisited — Part 1

!!! info ""

    At the end of every year, Ronin deposits $\$1500$ into an account that pays $4.8\%$ per year compounded annually. If the starting balance was zero, determine the balance in the account at the end of the $8$<sup>th</sup> year.

#### Approach

Ronin makes eight deposits altogether. We'll treat each deposit as a separate investment and determine how much each individual deposit will be worth in $8$ years.

So we will solve $8$ future value compound interest problems and determine the sum of the future values of all $8$ deposits.

??? success "Solution"

    We can visualize the $8$ deposits using a timeline. The numbers $0$ to $8$ across the top of the timeline indicate which year is being described and the numbers underneath are the value of the regular deposits in each year, which is $1500$. For example, the first number in the timeline represents Ronin's first $\$1500$ deposit. The timeline shows that the first deposit is made at the end of the first year, as indicated in the Try This problem.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/8e04bf0f-try-this-revist-1.svg)

    Now we will determine the value of each of these $8$ deposits after $8$ years, at the end of the timeline, by solving 8 compound interest problems. We will start with the final deposit.

    Since Ronin deposits at the end of each year, this final deposit has no time to gain interest. It is deposited at the end of the $8$<sup>th</sup> year. The annuity lasts for $8$ years. Thus the accumulated amount of the $8$<sup>th</sup> deposit is $\$1500$.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/8de788c6-try-this-revist-2.svg)

    Next, let's consider the second last deposit, at year $7$.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/92894f56-try-this-revist-3.svg)

    The accumulated amount of the second last deposit is a compound interest problem with:

    <!-- -->

    -   $P=1500$,
    -   $i=0.048$, and
    -   $n=1$.

    $n=1$ because the second last deposit is made at the end of the $7$<sup>th</sup> year, so it gains interest for $1$ year.

    Then we write out the compound interest formula. We substitute our numbers and simplify. We get

    $\begin{aligned} A &= P(1+i)^n\\ &\;= 1500(1+0.048)^1\\ &\;= 1500(1.048) \end{aligned}$

    Let's not simplify any further than this. Stopping here will help us spot a pattern in the accumulated amounts of each deposit later on.

    Let's include this result in our timeline. We now know that the second last deposit grows to an accumulated amount at the end of year $8$ of $1500$ times $1.048$. Let's now take a look at the third last deposit, the one made in year $6$.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/e9619a8a-try-this-revist-4.svg)

    We again need to know its accumulated amount at the end of the annuity. So we have another compound interest question to solve. The third-last deposit is a compound interest situation with the following values:

    <!-- -->

    -   $P=1500$,
    -   $i=0.048$, and
    -   $n=2$.

    $n=2$ because this deposit is made at the end of the $6$<sup>th</sup> year, so it goes through $2$ compounding periods.

    The accumulated amount of the third last deposit is as follows. We write out the compound interest formula, substitute our numbers, and simplify.

    $\begin{aligned} A &= P(1+i)^n\\ &\;= 1500(1+0.048)^2\\ &\;= 1500(1.048)^2 \end{aligned}$

    As before, we'll stop here with our simplifying.

    Let's add this result to our timeline. We could continue this process for all eight deposits. But let's skip now, though, all the way back to the first deposit.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/545890cf-try-this-revist-6.svg)

    We can determine its accumulated amount using the compound interest formula. It would be the same as the last two we did, except $n$ would be $7$ now, since this deposit is in the account for $7$ years. Therefore, its accumulated value after eight years is $1500 \times 1.048)^7$.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/0e3ebf7f-try-this-revist-7.svg)

    We now have the accumulated amounts for each of the $8$ deposits that Ronin makes. To find the balance in the account at the end of the $8$<sup>th</sup> year we require the sum of all of the individual accumulated amounts.

    The balance at the end of the $8$<sup>th</sup> year (the future value, $FV$), is the following series.

    $FV=1500+1500(1.048)+1500(1.048)^2+\cdots+1500(1.048)^7$

    Notice that this is a geometric series with:

    <!-- -->

    -   $a=1500$,
    -   $r=1.048$, and
    -   $n=8$.

    We know there are $8$ terms in the series because Ronin makes $8$ deposits. But we could also look at the exponents on $(1.048)$. They start at $0$ and count up by ones up to $7$.

    So applying the geometric series formula, we first write out the formula and then substitute our known values. We get

    $\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\ FV&= \dfrac{1500[(1.048)^8-1]}{1.048-1} \end{aligned}$

    We can evaluate the term inside the square bracket. When you continue the calculation, be sure you either carry as many decimal places or use the memory feature of your calculator. Round-off error will be magnified when we multiply by a large number like $1500$ and also when we divide by a number less than $1$, like $0.048$. Finishing the calculation, we get the following amount.

    $\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\ FV&= \dfrac{1500[(1.048)^8-1]}{1.048-1}\\ &= \dfrac{1500(0.4550\ldots)}{0.048}\\ &= 14~221.60 \end{aligned}$

    Therefore, Ronin will have $\$14~221.60$ in his account at the end of the $8$<sup>th</sup> year.

### Example 5

!!! info ""

    Zhu is going to start saving for a car. Starting at the end of this month, she will deposit $\$125$ every month into an account that pays interest at $3.6\%$ per year compounded monthly. Determine how much she will have in her account three years from now.

??? success "Solution"

    This is an ordinary simple annuity.

    <!-- -->

    -   It is an annuity because there are regular payments (there are monthly deposits of $\$125$; each is considered a payment into Zhu's account).
    -   It is an ordinary annuity because the regular payments are made at the end of each payment period.
    -   It is a simple annuity because the payment period and the compounding period are the same (payments and compounding both happen monthly).

    We begin by drawing a timeline. Since Zhu will make a deposit every month for three years, there will be $3 \times 12=36$ deposits of $\$125$:

    ![It has 36 periods with payments of 125 at each period, starting at period 1.](../../../assets/cemc/sequences-series-and-financial-literacy/ba0f6957-Example4-1-01.svg)

    We will calculate the accumulated amount of each of these deposits.

    Starting with the $36$<sup>th</sup> deposit, notice that it is made at the end of the third year so it has no time to earn interest. Its accumulated amount is $\$125$:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/5ce80a2f-Example4-2-02.svg)

    Next, consider the $35$<sup>th</sup> deposit.

    We can determine its accumulated amount using the compound interest formula with:

    <!-- -->

    -   $P=125$,
    -   $i=\dfrac{0.036}{12}=0.003$, and
    -   $n=1$ (the $35$<sup>th</sup> deposit is invested for only one compounding period).

    Thus, the accumulated amount of the $35$<sup>th</sup> deposit is:

    $\begin{aligned} A &= P(1+i)^n\\ &= 125(1.003)^1\\ &= 125(1.003) \end{aligned}$

    We can add this to our timeline:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/3c8503df-Example4-3-03.svg)

    In the same way:

    <!-- -->

    -   the accumulated amount of the $34$<sup>th</sup> deposit is $125(1.003)^2$ since it is invested for $2$ compounding periods, and
    -   the accumulated amount of the $1$<sup>st</sup> deposit is $125(1.003)^{35}$ since it is invested for $35$ compounding periods (recall that the first deposit is made at the *end* of the first month).

    Thus, the timeline becomes:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/8aa24726-Example4-5-05.svg)

    The balance at the end of the third year (or $36$<sup>th</sup> month) is $FV$ given by:

    $FV=125+125(1.003)+125(1.003)^2+\cdots+125(1.003)^{35}$

    This is a geometric series with:

    <!-- -->

    -   $a=125$,
    -   $r=1.003$, and
    -   $n=36$.

    Applying the geometric series formula:

    $\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\ FV&= \dfrac{125[(1.003)^{36}-1]}{1.003-1}\\ &= \dfrac{125[(1.003)^{36}-1]}{0.003}\\ &= \dfrac{125(0.1138\ldots)}{0.003}\\ &= 4744.49 \end{aligned}$

    Therefore, Zhu will have $\$4744.49$ in three years for purchasing a car.

    **Note:**

    Zhu made $36$ deposits of $\$125$ for a total of $\$4500$. The extra money available to her is the interest earned.

### Check Your Understanding 2

#### Question

At the end of every $6$ month period $\$1100$ is deposited into an account that pays interest at $4.5\%$ per year compounded semi-annually. Determine the balance in the account at the end of $14$ years. Use a timeline and the geometric series formula to answer this question. Round your answer to the nearest cent.

??? success "Answer"

    The balance in the account after $14$ years will be $\$42~266.64$.

    **Feedback**

    Here are some key stages in this question.

    <!-- -->

    1.  Start by calculating the interest rate per $6$ month period, and the number of $6$ month periods in which deposits are made. In this case, deposits are made twice per year for $14$ years.

        Interest rate per $6$ month period $=\dfrac{0.045}{2} = 0.0225$\
        Number of $6$ month periods $=2 \times 4 = 28$

    2.  Draw a timeline to show $28$ deposits.\
        ![A timeline from 0 to 28 with a tick at every integer. The bottom of each tick is labelled 1100.](../../../assets/cemc/sequences-series-and-financial-literacy/b44f15cb-CYU2.png)

    3.  Determine the accumulated amount of each deposit. For example, the accumulated amount of the first deposit is $A=1100(1.0225)^{27}$.

    4.  The future value is the sum of the individual accumulated amounts.\
        $FV=1100+1100(1.0225)+1100(1.0225)^2+ \ldots +1100(1.0225)^{27}$

    5.  This series is geometric with $a=1100$, $r=1.0225$, and $n=28$. Thus,

        $$
        \begin{align*}S_n &= \dfrac{a(r^n-1)}{r-1} \\ FV &= \dfrac{1100[(1.0225)^{28}-1]}{1.0225-1} \\ &= \dfrac{1100[(1.0225)^{28}-1]}{0.0225} \\ &\approx \$42~266.64\end{align*}
        $$

    Therefore, after $14$ years, the balance in the account is approximately $\$42~266.64$.

### Future Value Formula of an Ordinary Simple Annuity

We can derive a formula for the future value of an ordinary simple annuity if we consider the following general situation.

!!! info ""

    Determine the future value of a series of regular payments of $R$ dollars made at the end of each compounding period. There are $n$ conversion periods and the compound interest rate per compounding period is $i\%$.

This is an ordinary simple annuity.

<!-- -->

-   It is an annuity because there are regular payments.
-   It is an ordinary annuity because the regular payments are made at the end of each payment period.
-   It is a simple annuity because the payment period and the compounding period are the same (one payment is made per compounding period).

We begin by drawing a timeline.

![It has n periods with payments of R at each period, starting at period 1.](../../../assets/cemc/sequences-series-and-financial-literacy/0b8e3470-simple-annuity-1.svg)

We will calculate the accumulated amount of each of these payments.

Starting with the $n$<sup>th</sup> payment, notice that it is made at the end of the $n$<sup>th</sup> compounding period so it has no time to earn interest. Its accumulated amount is $\$R$:

![](../../../assets/cemc/sequences-series-and-financial-literacy/d1de3971-simple-annuity-2.svg)

Next, consider the $(n-1)$<sup>st</sup> payment.

We can determine its accumulated amount using the compound interest formula with:

<!-- -->

-   $P=R$,
-   $i=i$, and
-   $n=1$ (the $(n-1)$<sup>st</sup> payment is invested for only one compounding period).

Thus, the accumulated amount of the $(n-1)$<sup>st</sup> payment is:

$\begin{aligned} A &= P(1+i)^n\\ &= R(1+i)^1\\ &= R(1+i) \end{aligned}$

We can add this to our timeline:

![](../../../assets/cemc/sequences-series-and-financial-literacy/11e1069c-simple-annuity-3.svg)

In the same way:

<!-- -->

-   the accumulated amount of the $(n-2)$<sup>nd</sup> payment is $R(1+i)^2$ since it is invested for $2$ compounding periods, and
-   the accumulated amount of the $1$<sup>st</sup> payment is $R(1+i)^{n-1}$ since it is invested for $n-1$ compounding periods (recall that the first payment is made at the *end* of the first conversion period).

Thus, the timeline becomes:

![](../../../assets/cemc/sequences-series-and-financial-literacy/4865322f-simple-annuity-5.svg)

The balance at the end of the $n$<sup>th</sup> conversion period is $FV$ given by:

$FV=R+R(1+i)+R(1+i)^2+\cdots+R(1+i)^{n-1}$

This is a geometric series with:

<!-- -->

-   $a=R$,
-   $r=1+i$, and
-   $n=n$.

Applying the geometric series formula:

$\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\ FV&= \dfrac{R[(1+i)^{n}-1]}{1+i-1}\\ &= \dfrac{R[(1+i)^{n}-1]}{i}\\ \end{aligned}$

This formula is normally written in a slightly different form:

$\begin{aligned} FV &= \dfrac{R[(1+i)^{n}-1]}{i}\\ &= R\times \dfrac{(1+i)^{n}-1}{i} \end{aligned}$

A helpful way to convince yourself that this algebraic manipulation is valid is to think of $R$ as $\dfrac{R}1$.

!!! info ""

    The future value of an ordinary simple annuity is given by

    $FV = R\times \dfrac{(1+i)^{n}-1}{i}$

    where,

    <!-- -->

    -   $FV$ is the future value (in dollars),
    -   $R$ is the regular payment (in dollars),
    -   $i$ is the interest rate per compounding period, and
    -   $n$ is the number of payments.

#### Notes

<!-- -->

1.  This formula only applies to ordinary simple annuities. That is, the regular payments must be made at the end of each conversion period.
2.  Since the formula applies only to simple annuities, $n$ is the number of payments or the number of compounding periods.
3.  For a given investment, the regular payment and the interest rate are constants. The independent variable is the number of payments (which is a measure of time) and the dependent variable is the future value. Therefore, the future value of an ordinary simple annuity grows exponentially with time.

!!! info ""

    An ordinary simple annuity grows exponentially with time.

Let's revisit the Try This problem presented at the beginning of this lesson once again. This time we will solve the Try This problem using the formula for the future value of an ordinary simple annuity.

### Try This Revisited — Part 2

!!! info ""

    At the end of every year, Ronin deposits $\$1500$ into an account that pays $4.8\%$ per year compounded annually. If the starting balance was zero, determine the balance in the account at the end of the $8$<sup>th</sup> year.

??? success "Solution"

    This is an ordinary simple annuity.

    <!-- -->

    -   It is an annuity because there are regular payments.
    -   It is an ordinary annuity because the regular payments are made at the end of each payment period.
    -   It is a simple annuity because the payment period and the compounding period are the same (payments and compounding both happen annually).

    We can determine the future value using the formula for the future value of an ordinary simple annuity with:

    <!-- -->

    -   $R=1500$,
    -   $i=\dfrac{0.048}{1}=0.048$, and
    -   $n=1\times 8=8$.

    Thus, the future value is:

    $\begin{aligned} FV &= R\times \dfrac{(1+i)^{n}-1}{i}\\ &= 1500 \times \dfrac{(1.048)^8-1}{0.048}\\ &= 1500 \times 9.4810\ldots\\ &= 14~221.60 \end{aligned}$

    Therefore, Ronin will have $\$14~221.60$ in his account at the end of the $8$<sup>th</sup> year.

### Check Your Understanding 3

#### Question

At the end of every quarter $\$800$ is deposited into an account that pays interest at $3.52\%$ per year compounded quarterly. Determine the balance in the account at the end of $10$ years. Use the formula for the future value of an ordinary simple annuity to answer this question. Round your answer to the nearest cent.

??? success "Answer"

    The balance in the account after $10$ years will be $\$38~156.44$.

    **Feedback**

    We can determine the future value using the formula for the future value of an ordinary simple annuity with:

    <!-- -->

    -   $R=800$,
    -   $i=\dfrac{0.0352}{4} = 0.0088$, and
    -   $n=4\times10=40$.

    Thus, the future value is:

    $$
    \begin{align*} FV &= R \times \dfrac{(1+i)^n - 1}{i} \\ & = 800 \times \dfrac{(1.0088)^{40} -1}{0.0088} \\ &= 800 \times 47.6955 \ldots \\ & \approx 38~156.44\end{align*}
    $$

    Therefore, the future value is approximately $\$38~156.44$.

## Present Value of an Annuity

We now move on to using geometric series to determine the present value of an annuity. As with the future value of an annuity, we will make significant use of the compound interest formula. Thus, we begin with a review of compound interest and present value.

### Compound Interest and Present Value

!!! info ""

    Recall

    An account bearing compound interest follows the relation

    $A=P(1+i)^n$

    where,

    <!-- -->

    -   $A$ is the accumulated amount (or future value),
    -   $P$ is the principal (or present value),
    -   $i$ is the interest rate per compounding period (or conversion period), and
    -   $n$ is the number of compounding periods (or conversion periods).

### Example 6

!!! info ""

    When he was born, Aldric's grandmother deposited a sum of money into an account that paid interest at $6.8\%$ per year compounded monthly. Aldric is now $18$ years old and the account holds $\$10~167.10$. Determine the amount that was initially invested.

??? success "Solution"

    This is a compound interest problem with:

    <!-- -->

    -   $A=10~167.1$,
    -   $i = \dfrac{0.068}{12}=0.005\bar{6}$, and
    -   $n=12 \times 18=216$.

    In this case, the value of $i$ is a non-terminating decimal. Round-off error can become very significant in compound interest and annuity problems.

    A good practice is to store the value of $i$ in your calculator memory and to use that stored value when applying the formula. You will need to refer to your calculator's owner's manual or manufacturer's website to determine how this is done.

    $\begin{aligned} A &= P(1+i)^n\\ 10~167.1 &= P (1+0.005\bar6)^{216}\\ 10~167.1 &= P(3.3890\ldots)\\ P &= 3000 \end{aligned}$

    Therefore, the principal was $\$3000$.

    Note that the principal is called the "present value" even though the deposit was made $18$ years ago. The terms "present value" and "future value" refer to the starting and ending values of an investment or loan.

    Let's try an example of solving for the present value of an annuity.

### Example 7

!!! info ""

    Nikolas is going to establish a scholarship fund for his local high school. The fund will pay $\$2000$ every year for the next $10$ years. The first scholarship will be awarded one year from now. How much does Nikolas need to invest today at $5\%$ per year compounded annually to achieve his goal?

#### Approach

Here is our approach. We will treat Nikolas' initial deposit as $10$ separate deposits, one for each scholarship that will be paid.

Then we will solve $10$ present value compound interest problems to see how much Nikolas has to invest for each individual scholarship. Finally, the sum of those $10$ separate deposits is the total that Nikolas has to invest.

As we did with the future value problems, we begin with a timeline.

![An empty timeline.](../../../assets/cemc/sequences-series-and-financial-literacy/3399cd16-example6-1.svg)

Since there are $10$ payments in this annuity, we have $10$ spots on the timeline.

![](../../../assets/cemc/sequences-series-and-financial-literacy/64825100-example6-2.svg)

We record underneath the timeline that each payment needs to be $\$2000$. So far, this is the same as with the future value problems. But to determine present value, we need to see how much needs to be deposited at the beginning of the annuity to make these scholarship payments possible. Thus, we need a present value column at the beginning of the timeline.

![](../../../assets/cemc/sequences-series-and-financial-literacy/6bdc7235-example6-4.svg)

We'll start by determining how much Nikolas has to invest now to pay the first scholarship one year from now. We draw an arrow from the future value of $\$2000$ back to the start of the annuity to an unknown present value.

![](../../../assets/cemc/sequences-series-and-financial-literacy/8a2d018f-example6-5.svg)

We can solve this using the compound interest formula. This is a compound interest problem with

<!-- -->

-   $A=2000$,
-   $i=\dfrac{0.05}{1}=0.05$, and
-   $n=1$.

$n=1$ because the first scholarship has $1$ year to earn interest. We first write the formula, then substitute the values we know.

$\begin{aligned} A &= P(1+i)^n\\ 2000 &\; = P(1.05)^1 \end{aligned}$

This time, we need to solve for $P$. So we divide both sides by $(1.05)^1$. Recall that we can write this instead using a negative exponent as

$\begin{aligned} A &= P(1+i)^n\\ 2000 &\; = P(1.05)^1\\ P &\; = \dfrac{2000}{(1.05)^1}\\ &\;=2000(1.05)^{-1} \end{aligned}$

Notice that we could have done these last two steps in just one step if, instead of dividing both sides by $(1.05)^1$, we had multiplied both sides by $(1.05)^{-1}$. As before, let's not simplify further so we can spot patterns later on. We include this result in our timeline.

![](../../../assets/cemc/sequences-series-and-financial-literacy/ee7b22a4-example6-6.svg)

Now let's move on to the second scholarship payment. As with the first payment, we need to know this scholarship's present value.

![](../../../assets/cemc/sequences-series-and-financial-literacy/8d2b08ed-example6-7.svg)

So we have another compound interest problem with

<!-- -->

-   $A=2000$,
-   $i=0.05$, and
-   $n=2$.

This time $n=2$ because the money used for the second scholarship goes through $2$ conversion periods.

Applying the formula as before, we write the formula and substitute values.

$\begin{aligned} A &= P(1+i)^n\\ 2000 &= P(1.05)^2 \end{aligned}$

This time, we will multiply both sides by $(1.05)^{-2}$. These two terms on the right side, they equal $1$ when multiplied since we would get $(1.05)^0$. Switching the two sides around, we get that

$\begin{aligned} A &= P(1+i)^n\\ 2000 &= P(1.05)^2\\ 2000 \times (1.05)^{-2} & \;= P (1.05)^{2} \times (1.05)^{-2}\\ P&\;=2000(1.05)^{-2} \end{aligned}$

We can include this amount in our timeline as well.

Next, the present value of the third scholarship payment would be calculated in the same way, except with $n=3$ since the money for this scholarship payment goes through $3$ conversion periods.

![](../../../assets/cemc/sequences-series-and-financial-literacy/88af4a14-example6-8.svg)\
Therefore, we get $2000(1.05)^{-3}$ as the present value for the third scholarship payment and we include it in the timeline as well.

![](../../../assets/cemc/sequences-series-and-financial-literacy/387c4541-example6-10.svg)

Likewise, the initial deposit needed for the $9$<sup>th</sup> and $10$<sup>th</sup> scholarship payments are $2000(1.05)^{-9}$ and $2000(1.05)^{-10}$ respectively. We can now add these 10 present values to determine the total amount Nicholas needs to invest. This is the present value of the annuity.

![](../../../assets/cemc/sequences-series-and-financial-literacy/1a916021-example6-11.svg)

So the balance required at the start of the annuity is the following sum:

$\begin{aligned} PV &=2000(1.05)^{-10}+2000(1.05)^{-9}+2000(1.05)^{-8}+\cdots+2000(1.05)^{-1} \end{aligned}$

It is a geometric series with

<!-- -->

-   $a=2000(1.05)^{-10}$,
-   $r=1.05$, and
-   $n=10$.

$n=10$, since there are 10 payments.

We apply the geometric series formula and substitute our values.

$\begin{aligned} S_n&=\dfrac{a(r^n-1)}{r-1}\\ PV&\;=\dfrac{2000(1.05)^{-10}[(1.05)^{10}-1]}{1.05-1} \end{aligned}$

Before we grab a calculator, let's multiply the $(1.05)^{-10}$ into the square bracket. We leave the $2000$ where it is. Then, $(1.05)^{-10}\times (1.05)^{10} = (1.05)^0 = 1$. We can simplify the numerator and denominator further, we get

$\begin{aligned} S_n&=\dfrac{a(r^n-1)}{r-1}\\ PV&\;=\dfrac{2000(1.05)^{-10}[(1.05)^{10}-1]}{1.05-1}\\ &\;=\dfrac{2000[1-(1.05)^{-10}]}{0.05} \end{aligned}$

Next, we can grab a calculator and evaluate.

$\begin{aligned} S_n&=\dfrac{a(r^n-1)}{r-1}\\ PV&\;=\dfrac{2000(1.05)^{-10}[(1.05)^{10}-1]}{1.05-1}\\ &\;=\dfrac{2000[1-(1.05)^{-10}]}{0.05}\\ &\;=\dfrac{2000(0.3860\ldots)}{0.05}\\ &\;= 15~443.47\\ \end{aligned}$

Therefore, Nikolas needs to invest $\$15~443.47$ now to achieve his goal.

#### Final Remarks

Let's end with some final remarks about this example. This situation is an ordinary simple annuity.

It is an annuity because there are regular payments. In this case, the regular payment is the $\$2000$ scholarships.

It is an ordinary annuity because the regular payments are made at the end of each payment period. The first scholarship is paid a year after Nicholas starts the annuity.

It is a simple annuity because the payment period and the conversion period are the same. In this case, the scholarship payments and the interest calculations are both made annually.

The approach we use needs to be modified if the annuity is either an annuity due, not an ordinary annuity, or a general annuity, not a simple annuity.

### Example 8

!!! info ""

    Duncan paid $\$3500$ toward a kitchen renovation and financed (borrowed) the rest of the cost at an interest rate of $9\%$ per year compounded quarterly. He has arranged to pay back the borrowed amount by making quarterly payments of $\$400$ for the next two years. The first payment is due in $3$ months. Determine how much Duncan borrowed to pay for his kitchen renovation.

??? success "Solution"

    This is an ordinary simple annuity.

    <!-- -->

    -   It is an annuity because there are regular payments.
    -   It is an ordinary annuity because the regular payments are made at the end of each payment period. We know this is the case because the first payment is due in $3$ months, which is the end of the first quarter (since a year is $12$ months, each quarter is $3$ months long).
    -   It is a simple annuity because the payment period and the compounding period are the same (payments and compounding both happen quarterly).

    To pay for his renovations, Duncan uses $\$3500$ of his own money and borrows the rest. Since the borrowed amount exists at the beginning of the annuity, it is the present value, $PV$, of the annuity. Therefore, we need to find the present value of the quarterly payments.

    We begin by drawing a timeline. Since Duncan pays every quarter for two years, there will be $2 \times 4=8$ payments of $\$400$:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/a5c24b8f-example7-1.svg)

    We will calculate the present value of each of these payments.

    Consider the first payment.

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/c7744cf9-example7-2.svg)

    We can determine its present value using the compound interest formula with:

    <!-- -->

    -   $A=400$,
    -   $i=\dfrac{0.09}{4}=0.0225$, and
    -   $n=1$ (the first payment is made after one compounding period).

    Thus, the present value of the first deposit is:

    $\begin{aligned} A &= P(1+i)^n\\ 400 &= P(1.0225)^1\\ P &= 400(1.0225)^{-1} \end{aligned}$

    We can add this to our timeline:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/46417e8b-example7-3.svg)

    A similar calculation can be made to determine the present value of the second payment. For the second payment, $n=2$ since it is paid after $2$ compounding periods:

    $\begin{aligned} A &= P(1+i)^n\\ 400 &= P(1.0225)^2\\ P &= 400(1.0225)^{-2} \end{aligned}$

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/23dd1843-example7-4.svg)

    In the same way:

    <!-- -->

    -   the present value of the third payment is $400(1.0225)^{-3}$,
    -   the present value of the seventh payment is $400(1.0225)^{-7}$, and
    -   the present value of the final payment is $400(1.0225)^{-8}$.

    Thus, the timeline becomes:

    ![](../../../assets/cemc/sequences-series-and-financial-literacy/322caa54-example7-6.svg)

    The amount borrowed, $PV$, is given by:

    $PV=400(1.0225)^{-1}+400(1.0225)^{-2}+400(1.0225)^{-3}+\cdots+400(1.0225)^{-8}$

    This is a geometric series with:

    <!-- -->

    -   $a=400(1.0225)^{-1}$,
    -   $r=(1.0225)^{-1}$, and
    -   $n=8$.

    We could apply the geometric series formula with these values, but it becomes easier if we instead reverse the terms of the series:

    $PV=400(1.0225)^{-8}+400(1.0225)^{-7}+400(1.0225)^{-6}+\cdots+400(1.0225)^{-1}$

    This is a geometric series with:

    <!-- -->

    -   $a=400(1.0225)^{-8}$,
    -   $r=1.0225$, and
    -   $n=8$.

    Notice that by reversing the order of the terms of the series, the value of $r$ is simpler. Since the denominator of the geometric series formula is $r-1$, the series with reversed terms is preferred.

    Applying the geometric series formula:

    $\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\ PV&= \dfrac{400(1.0225)^{-8}[(1.0225)^{8}-1]}{1.0225-1}\\ &= \dfrac{400[1-(1.0225)^{-8}]}{0.0225}\\ &= \dfrac{400(0.1630\ldots)}{0.0225}\\ &= 2898.87 \end{aligned}$

    !!! info ""

        Many calculators require the use of brackets when evaluating negative exponents. For example, to evaluate $1.0225^{-8}$, you may need to type something like $1.0225^(-8)$.

    Therefore, Duncan borrowed $\$2898.87$ for his kitchen renovation.

    Note that this is in addition to the $\$3500$ initial payment that he makes, so the total cost of the renovation, if paid when the work was done, would have been $\$3500+\$2898.87=\$6398.87$. As an extra exercise, you may want to see if you can determine the amount of interest that Duncan pays. Questions of that nature will be explored in a future lesson.

### Check Your Understanding 4

#### Question

A loan is repaid by making payments of $\$1000$ monthly. The loan charges interest at a rate of $6\%$ per year compounded monthly. The loan will be paid off in $11$ years. How much money was borrowed? Use a timeline and the geometric series formula to answer this question. Round your answer to the nearest cent.

??? success "Answer"

    The amount borrowed was $\$96~459.60$.

    **Feedback**

    Here are some key stages in this question.

    <!-- -->

    1.  Start by calculating the interest rate per month, and the number of months in which payments are made. In this case, payments are made $12$ times per year for $11$ years.

        Interest rate per month $=\dfrac{0.06}{12} = 0.0050$\
        Number ofmonth $=12 \times 11 = 132$

    2.  Draw a timeline to show the $132$ entries.\
        ![A timeline from 0 to 132 with a tick at every integer. The bottom of each tick is labelled 1000.](../../../assets/cemc/sequences-series-and-financial-literacy/5a1dafcd-CYU4.png)

    3.  Determine the present value of each payment. For example, the present value of the first payment is $P=1000(1.005)^{-1}$

    4.  The present value of the annuity is the sum of the individual present values:

        $$
        \begin{align*} PV=&1000(1.005)^{-1}+1000(1.005)^{-2}+ \ldots +1000(1.005)^{-130}\\ &+1000(1.005)^{-131}+1000(1.005)^{-132} \end{align*}
        $$

    5.  Consider this series written in reverse order:

        $$
        \begin{align*} PV=&1000(1.005)^{-132}+1000(1.005)^{-131}+1000(1.005)^{-130}+ \ldots \\ &+1000(1.005)^{-2}+1000(1.005)^{-1} \end{align*}
        $$

        This is geometric with $a=1000(1.005)^{-132}$, $r=1.005$, and $n=132$. Thus,

        $$
        \begin{align*} S_n &= \dfrac{a(r^n-1)}{r-1} \\ PV &= \dfrac{1000(1.005)^{-132}[(1.005)^{132}-1]}{1.005-1} \\ &= \dfrac{1000[1-(1.005)^{-132}}{0.0050} \\ &\approx 96~459.60 \end{align*}
        $$

    Therefore, approximately $\$96~459.60$ was borrowed.

### Present Value Formula of an Ordinary Simple Annuity

We can derive a formula for the present value of an ordinary simple annuity if we consider the following general situation.

!!! info ""

    Determine the present value of a series of regular payments of $R$ dollars made at the end of each compounding period. There are $n$ compounding periods and the compound interest rate per compounding period is $i\%$.

This is an ordinary simple annuity.

<!-- -->

-   It is an annuity because there are regular payments.
-   It is an ordinary annuity because the regular payments are made at the end of each payment period.
-   It is a simple annuity because the payment period and the compounding period are the same (one payment is made per compounding period).

We begin by drawing a timeline.

![It has n periods with payments of R at each period, starting a period 1.](../../../assets/cemc/sequences-series-and-financial-literacy/19477d16-PV-simple-1.svg)

We will calculate the present value of each of these payments.

Consider the first payment.

![](../../../assets/cemc/sequences-series-and-financial-literacy/767e6f37-PV-simple-2.svg)

We can determine its present value using the compound interest formula with:

<!-- -->

-   $A=R$,
-   $i=i$, and
-   $n=1$ (the first payment is made after one compounding period).

Thus, the present value of the first deposit is:

$\begin{aligned} A &= P(1+i)^n\\ R &= P(1+i)^1\\ P &= R(1+i)^{-1} \end{aligned}$

We can add this to our timeline:

![](../../../assets/cemc/sequences-series-and-financial-literacy/ce47675a-PV-simple-3.svg)

A similar calculation can be made to determine the present value of the second payment. For the second payment, $n=2$ since it is paid after $2$ compounding periods:

$\begin{aligned} A &= P(1+i)^n\\ R &= P(1+i)^2\\ P &= R(1+i)^{-2} \end{aligned}$

![](../../../assets/cemc/sequences-series-and-financial-literacy/52e98e16-PV-simple-4.svg)

In the same way:

<!-- -->

-   the present value of the third payment is $R(1+i)^{-3}$, and
-   the present value of the final payment is $R(1+i)^{-n}$.

Thus, the timeline becomes:

![](../../../assets/cemc/sequences-series-and-financial-literacy/6960dfe2-PV-simple-6.svg)

The present value, $PV$, is given by:

$PV=R(1+i)^{-1}+R(1+i)^{-2}+R(1+i)^{-3}+\cdots+R(1+i)^{-(n-1)}+R(1+i)^{-n}$

This is a geometric series with:

<!-- -->

-   $a=R(1+i)^{-1}$,
-   $r=(1+i)^{-1}$, and
-   $n=n$.

We could apply the geometric series formula with these values, but it becomes easier if we instead reverse the terms of the series.

Then:

$PV=R(1+i)^{-n}+R(1+i)^{-(n-1)}+\cdots+R(1+i)^{-3}+R(1+i)^{-2}+R(1+i)^{-1}$

This is a geometric series with:

<!-- -->

-   $a=R(1+i)^{-n}$,
-   $r=1+i$, and
-   $n=n$.

Applying the geometric series formula:

$\begin{aligned} S_n &= \dfrac{a(r^n-1)}{r-1}\\ PV&= \dfrac{R(1+i)^{-n}[(1+i)^{n}-1]}{1+i-1}\\ &= \dfrac{R[1-(1+i)^{-n}]}{i}\\ &= R\times \dfrac{1-(1+i)^{-n}}{i}\\ \end{aligned}$

!!! info ""

    The present value of an ordinary simple annuity is given by

    $\begin{aligned} PV= R\times \dfrac{1-(1+i)^{-n}}{i}\\ \end{aligned}$

    where,

    <!-- -->

    -   $PV$ is the present value (in dollars),
    -   $R$ is the regular payment (in dollars),
    -   $i$ is the interest rate per compounding period, and
    -   $n$ is the number of payments.

Notes

<!-- -->

1.  This formula only applies to ordinary simple annuities. That is, the regular payments must be made at the end of each compounding period and the payment period and compounding period must be the same.
2.  Since the formula applies only to simple annuities, $n$ is the number of payments or the number of compounding periods.

Let's revisit an example done earlier in this lesson, this time using the formula.

### Example 9

!!! info ""

    Duncan paid $\$3500$ toward a kitchen renovation and financed (borrowed) the rest of the cost at an interest rate of $9\%$ per year compounded quarterly. He has arranged to pay back the borrowed amount by making quarterly payments of $\$400$ for the next two years. The first payment is due in $3$ months. Determine how much Duncan borrowed to pay for his kitchen renovation.

??? success "Solution"

    This is an ordinary simple annuity.

    <!-- -->

    -   It is an annuity because there are regular payments.
    -   It is an ordinary annuity because the regular payments are made at the end of each payment period.
    -   It is a simple annuity because the payment period and the compounding period are the same (payments and compounding both happen quarterly).

    We can determine the present value using the formula for the present value of an ordinary simple annuity with:

    <!-- -->

    -   $R=400$,
    -   $i=\dfrac{0.09}{4}=0.0225$, and
    -   $n=4\times 2=8$.

    Thus, the present value is:

    $\begin{aligned} PV &= R\times \dfrac{1-(1+i)^{-n}}{i}\\ &= 400 \times \dfrac{1-(1.0225)^{-8}}{0.0225}\\ &= 400 \times 7.2471\ldots\\ &= 2898.87 \end{aligned}$

    Therefore, Duncan borrowed $\$2898.87$.

### Check Your Understanding 5

#### Question — Version 1

A loan is repaid by making payments of $\$1500$ semi-annually. The loan charges interest at a rate of $3\%$ per year compounded semi-annually. The loan will be paid off in $15$ years. How much money was borrowed? Use the formula for the present value of an ordinary simple annuity to answer this question. Round your answer to the nearest cent.

#### Answer — Version 1

The amount borrowed was $\$36~023.76$.

#### Feedback — Version 1

We can determine the present value using the formula for the present value of an ordinary simple annuity with:

<!-- -->

-   $R=1500$,
-   $i=\dfrac{0.03}{2} = 0.015$, and
-   $n=2\times15=30$.

Thus, the present value is:

$$
\begin{align*} PV &= R \times \dfrac{(1-1+i)^{-n}}{i} \\ & = 1500 \times \dfrac{1-(1.015)^{-30}}{0.015} \\ &= 1500 \times 24.015\ldots \\ &= 36~023.76 \end{align*}
$$

Therefore, the present value is $\$36~023.76$.

#### Question — Version 2

A loan is repaid by making payments of $\$700$ monthly. The loan charges interest at a rate of $4.92\%$ per year compounded monthly. The loan will be paid off in $15$ years. How much money was borrowed? Use the formula for the present value of an ordinary simple annuity to answer this question. Round your answer to the nearest cent.

#### Answer — Version 2

The amount borrowed was $\$88~986.91$.

#### Feedback — Version 2

We can determine the present value using the formula for the present value of an ordinary simple annuity with:

<!-- -->

-   $R=700$,
-   $i=\dfrac{0.0492}{12} = 0.0041$, and
-   $n=12\times15=180$.

Thus, the present value is:

$$
\begin{align*} PV &= R \times \dfrac{(1-1+i)^{-n}}{i} \\ & = 700 \times \dfrac{1-(1.0041)^{-180}}{0.0041} \\ &= 700 \times 127.124\ldots \\ &= 88~986.91 \end{align*}
$$

Therefore, the present value is $\$88~986.91$.

#### Question — Version 3

A loan is repaid by making payments of $\$1000$ yearly The loan charges interest at a rate of $3.6\%$ per year compounded yearly. The loan will be paid off in $13$ years. How much money was borrowed? Use the formula for the present value of an ordinary simple annuity to answer this question. Round your answer to the nearest cent.

#### Answer — Version 3

The amount borrowed was $\$10~238.14$.

#### Feedback — Version 3

We can determine the present value using the formula for the present value of an ordinary simple annuity with:

<!-- -->

-   $R=1000$,
-   $i=\dfrac{0.036}{1} = 0.036$, and
-   $n=1\times13=13$.

Thus, the present value is:

$$
\begin{align*} PV &= R \times \dfrac{(1-1+i)^{-n}}{i} \\ & = 1000 \times \dfrac{1-(1.036)^{-13}}{0.036} \\ &= 1000 \times 10.238\ldots \\ &= 10~238.14 \end{align*}
$$

Therefore, the present value is $\$10~238.14$.

## Solving Annuity Problems

In this part of the lesson, we will apply the formulas for the future value or present value of an ordinary simple annuity to solve several annuity problems.

### Example 10

!!! info ""

    Marcella borrows $\$7500$ at an interest rate of $8\%$ compounded monthly. She will pay back the loan over three years by making equal regular monthly payments of $R$ dollars starting at the end of the first month. Determine $R$.

??? success "Solution"

    Note:

    <!-- -->

    1.  This is an ordinary simple annuity since payments and compounding are both made monthly and the payments are made at the end of the month.
    2.  $\$7500$ is a present value since it exists at the beginning of the annuity.

    Therefore, we apply the present value formula with:

    <!-- -->

    -   $PV=7500$,
    -   $i=\dfrac{0.08}{12}=0.00\bar{6}$, and
    -   $n=3\times 12 = 36$.

    Applying the formula:

    $\begin{aligned} PV &= R\times \dfrac{1-(1+i)^{-n}}{i}\\ 7500&= R\times \dfrac{1-(1.00\bar{6})^{-36}}{0.00\bar{6}}\\ 7500 &= R \times 31.9118\ldots\\ R &= 235.02 \end{aligned}$

    Therefore, Marcella needs to pay $\$235.02$ per month.

#### Final Comments

<!-- -->

1.  If we check our answer by substituting $R=235.02$, $i=0.00\bar{6}$, and $n=36$ into $PV = R\times \dfrac{1-(1+i)^{-n}}{i}\\$, we get $7499.91$, not $7500$. This is due to round-off error and may be dealt with in practice by changing the final payment slightly.

2.  Marcella pays $\$235.02$ per month for $36$ months.

    Thus, she pays in total $36\times \$235.02 = \$8460.72$.

    But, she only owed $\$7500$.

    The extra that she paid is the interest.

### Example 11

!!! info ""

    Hiro is saving to go on a trip in two and a half years. He will make monthly deposits of $R$ dollars into an account that pays $4.8\%$ per year compounded monthly. He expects the trip will cost $\$3500$. Determine $R$ that will allow Hiro to save enough for his trip.

??? success "Solution"

    Note:

    <!-- -->

    1.  This is an ordinary simple annuity so one of the formulas developed previously applies.
    2.  The amount of $\$3500$ exists at the end of the annuity; therefore, $FV=3500$.

    We will use the formula for the future value of an ordinary simple annuity with:

    <!-- -->

    -   $FV=3500$,
    -   $i=\dfrac{0.048}{12} = 0.004$, and
    -   $n=12\times 2.5=30$.

    Applying the formula:

    $\begin{aligned} FV &= R \times \dfrac{(1+i)^n-1}{i}\\ 3500 &= R \times \dfrac{(1.004)^{30}-1}{0.004}\\ 3500 &= R \times 31.8067\ldots\\ R &= 110.04 \end{aligned}$

    Therefore, Hiro needs to make monthly payments of $\$110.04$.

### Check Your Understanding 6

#### Question — Version 1

Determine the regular payment $R$ in the following situation.

$\$3000$ will be needed $14$ years from now. Determine the regular payments that will be made yearly to achieve the goal if the interest rate is $6.48\%$ per year compounded yearly. Round your answer to the nearest cent.

#### Answer — Version 1

Regular yearly payments of $\$138.02$ would be required.

#### Feedback — Version 1

Note:

<!-- -->

1.  This is an ordinary simple annuity so one of the formulas developed previously applies.
2.  The amount of $\$3000$ exists at the end of the annuity; therefore, $FV=\$3000$.

We will use the formula for the future value of an ordinary simple annuity with:

<!-- -->

-   $FV=\$3000$,
-   $i=\dfrac{0.0648}{1} = 0.0648$, and
-   $n=1\times14=14$.

Applying the formula:

$$
\begin{align*} FV &= R \times \dfrac{(1+i)^{n}-1}{i} \\ 3000 & = R \times \dfrac{(1.0648)^{14}-1}{0.0648} \\ 3000 &= R \times 21.736\ldots \\ R&= 138.02 \end{align*}
$$

Therefore, regular yearly payments of $\$138.02$ invested at a rate of $6.48\%$ per year compounded yearly would accumulate to $\$3000$ in $14$ years.

If we check our answer by substituting $R=138.02$, $i=0.0648$, and $n=14$ into $FV = R \times \dfrac{(1+i)^{n}-1}{i}$, we get $\$3000.09$, not $\$3000$. This is due to round-off error and may be dealt with in practice by changing the final payment slightly.

#### Question — Version 2

Determine the regular payment $R$ in the following situation.

$\$4000$is borrowed at an interest rate of $4.56\%$ per year compounded quarterly. Determine the regular payment made quarterly that will cause the loan to be paid off in $5$ years. Round your answer to the nearest cent.

#### Answer — Version 2

Regular yearly payments of $\$224.80$ would be required.

#### Feedback — Version 2

Note:

<!-- -->

1.  This is an ordinary simple annuity so one of the formulas developed previously applies.
2.  The amount of $\$4000$ exists at the beginning of the annuity; therefore, $PV=\$4000$.

We will use the formula for the present value of an ordinary simple annuity with:

<!-- -->

-   $PV=\$4000$,
-   $i=\dfrac{0.0456}{4} = 0.0114$, and
-   $n=4\times5=20$.

Applying the formula:

$$
\begin{align*} PV &= R \times \dfrac{1-(1+i)^{-n}}{i} \\ 4000 & = R \times \dfrac{1-(1.0114)^{-20}}{0.0114} \\ 4000 &= R \times 17.793\ldots \\ R&= 224.80 \end{align*}
$$

Therefore, regular yearly payments of $\$224.80$ would be needed to pay off a $\$4000$ loan in $5$ years if interest of $4.56\%$ per year was compounded quarterly.

If we check our answer by substituting $R=224.80$, $i=0.0114$, and $n=20$ into $FV = R \times \dfrac{1-(1+i)^{-n}}{i}$, we get $\$4000.02$, not $\$4000$. This is due to round-off error and may be dealt with in practice by changing the final payment slightly.

### Example 12

!!! info ""

    Rosalie borrowed $\$9000$ from her bank at an interest rate of $7.4\%$ per year compounded semi-annually. She plans to pay back the loan over $8$ years by making equal monthly payments of $R$ dollars. Her first payment will be made at the end of the first month. Determine $R$.

??? success "Solution"

    Notice that this is an ordinary annuity since the payments are made at the end of each payment period, but it is a general annuity (not a simple annuity) because the conversion period and payment period are different — the interest is calculated semi-annually but the payments are made monthly.

    It may seem like we would solve this problem by calculating the semi-annual payment and then dividing that by $6$ to get the monthly payment. However, this would cause Rosalie to overpay. For instance, consider the first $6$ months of the loan: since Rosalie makes monthly payments, the interest does not accrue on the full principal for the entire first half-year but only the first month. The interest in the second month will be less than it would be with semi-annual payments since Rosalie pays toward the loan already after the first month. This is true for the third through sixth months too.

    So, instead, we proceed with the following two steps:

    <!-- -->

    1.  Determine an equivalent monthly-compounding interest rate.
    2.  Determine $R$.

    **Step 1: Determine an equivalent monthly-compounding interest rate**

    We cannot simply divide the given rate by $12$ to find a monthly rate. As with the incorrect assumption about Rosalie's payments described earlier, that would ignore the compounding effect.

    Instead, consider two interest rates:

    <!-- -->

    -   Rate A: $7.4\%$ per year compounded semi-annually.
    -   Rate B: $r\%$ per year compounded monthly.

    Let $i=\dfrac{r}{12}$ be the monthly interest rate for Rate B.

    It is possible to determine $i$ such that Rate A and Rate B are equivalent by equating the future values after $1$ year of $\$P$ invested at Rate A and at Rate B.

    The future value of $\$P$ invested at Rate A for $1$ year is determined by the compound interest formula with:

    <!-- -->

    -   $P=P$,
    -   $i=\dfrac{0.074}{2}=0.037$, and
    -   $n=1 \times 2$.

    Then:

    $\begin{aligned} A &= P (1+i)^n\\ \text{Future value of } \$P \text{ (at Rate A)} &= P(1.037)^2 \end{aligned}$

    The future value of $\$P$ invested at Rate B for $1$ year is determined by the compound interest formula with:

    <!-- -->

    -   $P=P$,
    -   $i=i$, and
    -   $n=1 \times 12$.

    Then:

    $\begin{aligned} A &= P (1+i)^n\\ \text{Future value of } \$P \text{ (at Rate B)} &= P(1+i)^{12} \end{aligned}$

    Equating these two future values:

    $\begin{aligned} \text{Future value of } \$P \text{ (at Rate B)} &= \text{Future value of } \$P \text{ (at Rate A)}\\ P(1+i)^{12}&= P(1.037)^2\\ \end{aligned}$

    Divide both sides by $P$:

    $\begin{aligned} (1+i)^{12} &= 1.037^2 \end{aligned}$

    Take the square root of both sides:

    $\begin{aligned} (1+i)^{6} &= 1.037 \end{aligned}$

    Take the sixth root of both sides and isolate for $i$:

    $\begin{aligned} 1+i &= \sqrt[6]{1.037}\\ i &= \sqrt[6]{1.037}-1\\ i &\approx 0.00607 \end{aligned}$

    But $i$ is the monthly interest rate (for Rate B).

    Therefore, the annual rate is $12i \approx 12 (0.00607) \approx 0.0729$ or $7.29\%$.

    Thus, $7.4\%$ per year compounded semi-annually is approximately equivalent to $7.29\%$ per year compounded monthly.

    The percentage is lower in the monthly compounding situation since the compounding of the interest starts earlier and is more frequent.

    **Step 2: Determine $R$**

    If we use the interest rate of $7.29\%$ per year compounded monthly, this is an ordinary simple annuity.

    We use the formula for the present value of an ordinary simple annuity with:

    <!-- -->

    -   $PV=9000$,
    -   $i = \sqrt[6]{1.037}-1$, and
    -   $n=8\times 12=96$.

    Applying the formula:

    $\begin{aligned} PV &= R \times \dfrac{1-(1+i)^{-n}}{i}\\ 9000 &= R \times \dfrac{1-(1+\sqrt[6]{1.037}-1)^{-96}}{\sqrt[6]{1.037}-1}\\ 9000 &= R \times\dfrac{1-(\sqrt[6]{1.037})^{-96}}{\sqrt[6]{1.037}-1}\\ 9000 &= R \times 72.5810\ldots\\ R &= 124.00 \end{aligned}$

    Therefore, Rosalie's monthly payments are $\$124$.

## Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, we began our study of annuities.

    We identified types of annuities, a financial situation that involves a series of regular payments, using the following terms:

    <!-- -->

    -   Ordinary annuity: an annuity in which the regular payments are made at the end of each payment period.
    -   Annuity due: an annuity in which the regular payments are made at the beginning of each payment period.
    -   Simple annuity: an annuity in which the payment period is the same as the conversion period.
    -   General annuity: an annuity in which the payment period is not the same as the conversion period.

    We solved for the future value or present value of annuities in three ways:

    <!-- -->

    -   Using spreadsheets, including amortization tables.
    -   Using timelines and the geometric series formula.
    -   Using formulas for the future value or present value of an ordinary simple annuity:

    $FV = R \times \dfrac{(1+i)^n-1}{i}$ or $PV = R \times \dfrac{1-(1+i)^{-n}}{i}$

    where

    <!-- -->

    -   $FV$ is the future value (in dollars),
    -   $PV$ is the present value (in dollars),
    -   $R$ is the regular payment (in dollars),
    -   $i$ is the interest rate per conversion period, and
    -   $n$ is the number of payments.

    We solved for the regular payment in an annuity using the formulas for the future value or present value of an ordinary simple annuity.

### Take It With You

For the past $20$ years, Willis has deposited $\$1200$ at the end of every year into an account that pays interest at $6.2\%$ per year compounded annually. In addition, Willis deposited an extra $\$1500$ at the end of every fifth year. Determine the balance in the account.

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* What is an Annuity?

## Explore This 1

### Explore This 1

#### This review item is taken from* Annuities and Spreadsheets.

<div class="applet" style="aspect-ratio: 798 / 507"><iframe src="https://www.geogebra.org/material/iframe/id/gmwkbdbu/width/798/height/507/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/gmwkbdbu)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/gmwkbdbu](https://ggbm.at/gmwkbdbu)</small>

## Explore This 2

### Explore This 2

#### This review item is taken from* Annuities and Spreadsheets.

<div class="applet" style="aspect-ratio: 840 / 520"><iframe src="https://www.geogebra.org/material/iframe/id/azbh9gt8/width/840/height/520/border/ffffff/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/azbh9gt8)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). [https://ggbm.at/azbh9gt8](https://ggbm.at/azbh9gt8)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Future Value of an Annuity.

## Check Your Understanding 3

### Check Your Understanding 3

#### This review item is taken from* Future Value of an Annuity.

## Check Your Understanding 4

### Check Your Understanding 4

#### This review item is taken from* Present Value of an Annuity.

## Check Your Understanding 5

### Check Your Understanding 5

#### This review item is taken from* Present Value of an Annuity.

## Check Your Understanding 6

### Check Your Understanding 6

#### This review item is taken from* Solving Annuity Problems.

## Exercises

1.  Jose invests $\$750$ into an account at the end of every month. Her account pays $3.6\%$ interest per year compounded monthly. Use this information to complete the second and third rows of the table.

    | Period | Balance at Beginning of the Period | Interest $(\$)$ | Payment | Balance at End of the Period |
    | --- | --- | --- | --- | --- |
    | $1$ | $0.00$ | $0.00$ | $750.00$ | $750.00$ |
    |   |   |   |   |   |
    |   |   |   |   |   |

2.  Write a scenario involving an ordinary simple annuity that would lead to each calculation shown below.

    <!-- -->

    a.  $PV=150\times\dfrac{1-(1+0.04)^{-6}}{0.04}$
    b.  $50~000=R\times\dfrac{(1+0.008)^{36}-1}{0.008}$

3.  As part of her retirement savings, Jonquil is planning to pay $\$1000$ at the end of each quarter into an annuity. The bank has promised her an interest rate of $4\%$ per year compounded quarterly.

    <!-- -->

    a.  After $10$ years, how much will she have in her retirement fund?
    b.  How much interest will she earn over the $10$ years?

4.  Ben is buying a car for $\$30~000$ and looking for financing. He has $\$12~000$ for a down payment and finances (borrows) the rest by paying $\$375$ per month for the next five years. His first payment is made at the end of the first month. Determine the monthly compounding interest rate that Ben pays on this financing.

5.  Rashma is saving for a travel adventure. She invested $\$675$ every three months into an account that pays $3.8\%$ per year, compounded quarterly. Her first payment was three months after she opened the account.

    <!-- -->

    a.  How much did she have in the account after $6$ years?
    b.  Rashma's grandfather invested $\$5000$ at the same time Rashma opened her account, into a $6$-year GIC that earned $4.2\%$ annual interest, compounded semi-annually. At the end of the $6$ years, he gave the money to Rashma. How much did she have in total from both investments?

6.  Karin is a biologist working in a rain forest which is regenerating after a clear cut. Her research shows that the biomass of the forest is increasing by $15\%$ per year, and the current biomass is $3000$ tons. Each year, $300$ tons is broken down by microbes. Explain why this situation can be approximately modelled as compound interest and an ordinary simple annuity and use that model to determine how much biomass will remain in the forest after $6$ years. Identify any assumptions that are made.

7.  Keisuke borrows $\$24~000$ from the bank to start a new business. He plans to pay back the money in $8$ years, with semi-annual payments. His first payment will be in $6$ months. The bank charges interest at an annual rate of $4.1\%$, compounded semi-annually.

    <!-- -->

    a.  How much is each payment?
    b.  How much interest will Keisuke have paid in total after he repays the loan?

8.  Harveer wants to borrow money from the bank so he can renovate his house. The best rate he can find from the bank is $3.5\%$ interest per year, compounded semi-annually. He wants to repay the loan in $10$ years by making monthly payments of up to $\$500$. What is the maximum amount of money he can afford to borrow for the renovation?

??? success "Answers"

    1.  &nbsp;

        | Period | Balance at Beginning of Period | Interest ($\$$) | Payment | Balance at End of the Period |
        | --- | --- | --- | --- | --- |
        | $1$ | $0.00$ | $0.00$ | $750.00$ | $750.00$ |
        | $2$ | $750.00$ | $2.25$ | $750.00$ | $1502.25$ |
        | $3$ | $1502.25$ | $4.51$ | $750.00$ | $2256.76$ |

    2.  <!-- -->

        a.  Answers may vary; one possible scenario is:

            Yuuvan borrowed some money to help pay for his new refrigerator. He is repaying the loan with yearly payments of $\$150$, at the end of each year, for $6$ years. He is being charged $4\%$ interest per year, compounded annually.

            We would be able to determine the amount borrowed, $PV$.

        b.  Answers may vary; one possible scenario is:

            Arian invested money every three months into an account earning $3.2\%$ interest per year, compounded quarterly, for $9$ years. His first payment was three months after he opened the account. At the end of $9$ years, his account balance was $\$50~000$.

            We would be able to determine the quarterly payment, $R$.

    3.  <!-- -->

        a.  $\$48~886.37$
        b.  $\$8886.37$

    4.  Approximately $9.2\%$ per year compounded monthly.

    5.  <!-- -->

        a.  $\$18~099.54$
        b.  $\$24~515.76$

    6.  The amount of biomass of the forest after $6$ years is approximately $4313$ tons. See the solutions for the explanation and assumption.

    7.  <!-- -->

        a.  $\$1774.61$
        b.  $\$4393.76$

    8.  $\$50~623.88$

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  <!-- -->

        a.  Since this calculation is of the form $PV = R \times \dfrac{1-(1+i)^{-n}}{i}$, the scenario would start with a large sum of money that decreases over time through regular payments. We can see from the calculation that:

            <!-- -->

            -   $R=150$,
            -   $i=0.04$, and
            -   $n=6$.

            We are told that this is modelling an ordinary simple annuity. So the following is one possible scenario:

            *Yuuvan borrowed some money to help pay for his new refrigerator. He repays the loan with yearly payments of $\$150$, at the end of each year, for $6$ years. He is charged $4\%$ interest per year, compounded annually.*

            We would be able to determine the amount borrowed, $PV$.

        b.  Since this calculation is of the form $FV = R \times \dfrac{(1+i)^{n}-1}{i}$, the account would start with no money, and then regular payments would be made to help the account grow. We can see from the calculation that:

            <!-- -->

            -   $FV=50~000$,
            -   $i=0.008$, and
            -   $n=36$.

            We notice that $0.008$ (or $0.8\%$) is quite a small interest rate, so likely it is not the annual interest rate. If interest was compounded quarterly, then the annual interest rate would be $0.008\times4=0.032$, or $3.2\%$. That seems like a more reasonable annual interest rate.

            If the interest is compounded quarterly, then payments must also be made quarterly (since this is a simple annuity). Since $36\div4=9$, then that means the money was invested for $9$ years. Here is a possible scenario with quarterly compounding and payments:

            *Arian invested money every three months into an account earning $3.2\%$ interest per year, compounded quarterly, for $9$ years. His first payment was three months after he opened the account. At the end of $9$ years, his account balance was $\$50~000$.*

            We would be able to determine the quarterly payment, $R$.

    3.  There is no solution provided for this question.

    4.  The amount that Ben finances is $\$30~000 - \$12~000 = \$18~000$.

        To determine $i$, we begin by manipulating the formula $PV = R \times \dfrac{1-(1+i)^{-n}}{i}$ with the values:

        <!-- -->

        -   $PV=18~000$,
        -   $R=375$, and
        -   $n=5\times 12=60$.

        Thus:

        $$
        \begin{align*} PV &= R \times \dfrac{1-(1+i)^{-n}}{i}\\ 18~000 &= 375 \times \dfrac{1-(1+i)^{-60}}{i}\\ 48 &= \dfrac{1-(1+i)^{-60}}{i}\\ \end{align*}
        $$

        There is no obvious way to attempt to isolate $i$ in this equation. We instead will determine a graphical solution by finding the point of intersection of the graphs of the horizontal line $y=48$ and the curve $y=\dfrac{1-(1+i)^{-60}}{i}$:

        ![The horizontal line and the curve intersect at (0.00763, 48).](../../../assets/cemc/sequences-series-and-financial-literacy/12a0f8e7-Q4.svg)

        From the graph, $i$ is approximately $0.00763$. Since the compounding is monthly, this represents an annual rate of approximately $12 \times 0.00763 \approx 0.092$.

        Therefore, Ben is paying interest at a rate of $9.2\%$ per year compounded monthly.

    5.  There is no solution provided for this question.

    6.  If there was no loss of biomass due to the microbes, this situation could be modelled like a compound interest situation: the forest increases exponentially since its biomass is increasing by $15\%$ per year.

        However, each year $300$ tons is lost so this situation is also like an annuity with a "regular payment" of negative $300$ tons. As with an annuity, this decrease will affect the compounding that is experienced each year by the biomass of the forest.

        For instance, after the first year the biomass of the forest has grown by $15\%$, to a total of $3000\times 1.15= 3450$ tons but has also reduced by $300$ tons so that at the end of the first year the biomass of the forest is $3150$ tons.

        In the same way, after the second year the biomass of the forest will be $3150 \times 1.15 -300=3322.5$ tons.

        Continuing these calculations for six years yields a final total of approximately $4313$ tons.

        This is equivalent to

        <!-- -->

        -   determining the "future value" of $3000$ tons, ignoring any loss of biomass, using the compound interest formula, $A=P(1+i)^n$, with $P=3000$ and $i=0.15$, and then

        -   subtracting the "future value" of the losses of biomass due to the microbes, using the future value of an ordinary simple annuity formula, $FV = R \times \dfrac{(1+i)^{n}-1}{i}$, with:

            <!-- -->

            -   $R=-300$,
            -   $i=0.15$, and
            -   $n=6$.

        Therefore, if $B$ is the total biomass of the forest after $6$ years, then:

        $$
        \begin{align*} B&= P(1+i)^n - R \times \dfrac{(1+i)^n-1}{i}\\ &= 3000(1.15)^6 - 300 \times\dfrac{(1.15)^6-1}{0.15}\\ &\approx 6939 - 2626\\ &= 4313 \end{align*}
        $$

        Therefore, the amount of biomass of the forest after $6$ years is approximately $4313$ tons.

        We have assumed that the annual loss due to microbes occurs entirely at the end of each year rather than throughout the year.

    7.  There is no solution provided for this question.

    8.  Notice that this is a general annuity since payments are made monthly, but interest is compounded semi-annually. So we need to first determine an equivalent monthly-compounding interest rate, and then determine the amount Harveer can borrow.

        **Step 1: Determine an equivalent monthly-compounding interest rate**

        Consider two interest rates applied for $1$ year:

        <!-- -->

        -   **Rate A:** $3.5\%$ per year compounded semi-annually

            So $i=\dfrac{0.035}{2}=0.0175$, and $n=1\times 2=2$.

        -   **Rate B:** $r\%$ per year compounded monthly

            So $i=\dfrac{r}{12}$, and $n=1\times12=12$.

        To find the equivalent monthly rate, we equate the future values of investments of $\$P$ invested for $1$ year at Rates A or B:

        $$
        \begin{align*} FV_{\text{Rate A}}&=FV_{\text{Rate B}}\\ P(1+i)^n&=P(1+i)^n\\ (1+0.0175)^{2}&=\left(1+\dfrac{r}{12}\right)^{12} &\text{ divide by } P\\ 1.0175&=\left(1+\dfrac{r}{12}\right)^6 &\text{ take the square root}\\ \sqrt[6]{1.0175}&=1+\dfrac{r}{12}&\text{ take the } 6 \text{th root}\\ 1.002895\ldots&=1+\dfrac{r}{12}\\ 0.002895\ldots&=\dfrac{r}{12}\\ r &= 0.03474\ldots \end{align*}
        $$

        So the equivalent monthly-compounding interest rate is approximately $3.47\%$.

        **Step 2: Determine the amount Harveer can borrow**

        We will use the formula for the present value of an ordinary simple annuity with:

        <!-- -->

        -   $R=500$,
        -   $i=\dfrac{0.0347\ldots}{12}=0.00289\ldots$, and
        -   $n=10\times12=120$.

        Applying the formula:

        $\begin{aligned} PV&=R\times\dfrac{1-(1+i)^{-n}}{i}\\ &=500\times\dfrac{1-(1+0.00289\ldots)^{-120}}{0.00289\ldots}\\ &=500\times101.2477\ldots\\ &=50~623.88 \end{aligned}$

        Therefore, Harveer can borrow up to $\$50~623.88$.
