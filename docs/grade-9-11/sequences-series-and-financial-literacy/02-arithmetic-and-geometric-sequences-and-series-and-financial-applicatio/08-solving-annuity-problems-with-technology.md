---
title: "Lesson 8: Solving Annuity Problems With Technology"
source: "https://courseware.cemc.uwaterloo.ca/45/157/assignments/1215"
course: "Sequences, Series, and Financial Literacy"
---

# Lesson 8: Solving Annuity Problems With Technology

## Let's Start Thinking

### Some Financial Questions

As we go through life, we have to make a lot of important decisions. Some of these important decisions are financial decisions about money. When trying to make smart choices with our money, we might ask ourselves some of the following questions.

<!-- -->

-   If I save $\$100$ every month, how much will I have in 30 years?
-   What house price can I afford, if I can pay $\$400$ every other week in mortgage payments?
-   If I buy a less expensive house, how much does that reduce my mortgage payment?
-   How much money do I need to be able to retire at age 65?

Each of these questions involves an annuity. You may have seen some annuity formulas in another lesson, however, some of these questions are much more complicated to answer using the formula than others.

In this lesson, we’ll discuss how to use technology to calculate quantities such as this, and apply these calculations to answer financial questions.

!!! abstract "Lesson goals"

    <!-- -->

    -   Use technology such as a TVM solver to calculate the future value, present value, regular payment, number of payments or interest rate of an annuity.
    -   Use technology to compare annuities; in particular, the total amount of interest earned or charged under different conditions.
    -   Solve annuity problems involving multiple calculations.

### Try This

Pedro is already thinking about retirement. He is going to start saving now, in order to retire in 27 years. Pedro wants to save enough money so that, once he is retired, he can withdraw $\$3000$ per month from his account for up to 40 years. If his money is going to be invested in an account with an annual interest rate of $5\%$ per year, compounded monthly, for the whole time, how much money should he be saving every month from now until he retires?

## Using a TVM Solver for Annuities

### Review of Annuities

This lesson continues the discussion of annuities that began in the previous lesson.

!!! info ""

    Recall

    An annuity is a series of equal payments made at regular time intervals (called payment periods).

    If the regular payments are made at the **end** of the payment periods, it is called an ordinary annuity. If the regular payments are made at the **beginning** of the payment periods, it is called an annuity due.

    If the payment period is the **same** as the interest compounding period, it is called a simple annuity. If the payment period is **different** from the interest compounding period, it is called a general annuity.

In this lesson we still deal mainly with ordinary simple annuities. However, you will also have the opportunity to work with an annuity due, as well as general annuities.

### Annuity Formulae

There are two main formulae that can be used for **ordinary simple annuities**. In these formulae:

<!-- -->

-   $FV$ represents the future value
-   $PV$ represents the present value
-   $R$ represents the regular payment
-   $i$ is the interest rate for one compounding period
-   $n$ represents the number of payments (which is the **same** as the number of compounding periods for an ordinary simple annuity)

!!! info ""

    Recall

    The future value of an ordinary simple annuity is given by:

    $FV=\dfrac{R((1+i)^n-1)}{i}$

    The present value of an ordinary simple annuity is given by:

    $PV=\dfrac{R(1-(1+i)^{-n})}{i}$

These formulae **cannot** be applied for an annuity due, or for an annuity where the payment period and compounding periods differ. Different formulae are needed in these cases.

It is possible to use either formula to calculate the regular payment, $R$, in an ordinary simple annuity. The formulae can be used as is, or they can be re-arranged to obtain:

$R=\dfrac{iFV}{(1+i)^n-1}$ or $R=\dfrac{iPV}{1-(1+i)^{-n}}$

### Using a TVM Solver

You have likely just seen formulae that allow you to solve for the future value and present value of an ordinary simple annuity algebraically.

Another common way to calculate these quantities is by using a TVM Solver (Time-Value-of-Money solver). This type of solver is found on many graphing calculators, on financial calculators, and even online.

<!-- -->

-   $\texttt{N=0}$
-   $\texttt{I\%=0}$
-   $\texttt{PV=0}$
-   $\texttt{PMT=0}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=1}$
-   $\texttt{C/Y=1}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

A TVM Solver will calculate a quantity relating to an annuity if you're able to enter six of the seven following variables:

<!-- -->

-   $N$, the number of payments.
-   $I\%$, the annual interest rate. Note that it's in percent, so it's not entered as a decimal.
-   $PV$, the present value of the annuity.
-   $PMT$, the regular payment.
-   $FV$, the future value of the annuity.
-   $P/Y$, the number of payments per year.
-   $C/Y$, the number of compounding periods per year.

In many of our examples, we'll be looking at cases where $P/Y$ and $C/Y$ are the same. That is, the payment period and the compound period are the same. However, that won't always be the case.

On most TVM Solvers, you are also asked to select between two options, $PMT$: $END$ or $BEGIN$

This indicates whether the payments take place at the end of the payment periods, as for an ordinary annuity, or at the beginning of the payment periods, as for an annuity due.

For most of our examples in this lesson, we'll be dealing with ordinary annuities. So the TVM Solver should usually be set to $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$.

### Positive and Negative Values on the TVM Solver

One difference between using the formulas and using the TVM Solver is that on the solver, $PV$, $PMT$, and $FV$ are sometimes entered or displayed as negative values.

If you are being paid, the values are entered or displayed as positive.

<!-- -->

-   e.g., the bank issues you a loan, or you receive regular annuity payments.

If you are paying, the values are entered or displayed as negative.

<!-- -->

-   e.g., making investment payments, or payments on a loan.

Also, if there is a remaining balance on a loan, the future value will be negative.

This is one of the first things to check if you think that an answer given by the TVM Solver doesn't make sense.

### Example 1

!!! info ""

    Esther has taken out a loan at an annual interest rate of $6\%$ compounded monthly. The starting balance of the loan is $\$145~000$ and she makes monthly payments of $\$1000$. In five years, how much money will she still owe?

In this question, we're finding the future value, which is the value of the loan in five years. We'll solve this three different ways, algebraically, with a spreadsheet, and by using a TVM solver.

#### Solution — Algebraic

Since the payments are made at the end of each month, and the interest is compounded at the same frequency, this is an ordinary simple annuity.

It's possible to answer this question using the formula for the future value of this type of annuity, as well as the formula for compound interest.

We know the following:

<!-- -->

-   $PV=145~000$
-   Since interest is compounded monthly, we need the monthly interest rate, which is, $i=\dfrac{6\%}{12}=0.5\%$. So $i=0.005$.
-   $n=60$
-   $R=1000$

This calculation is a bit more complicated because we have to subtract two quantities, the future value of the loan without any repayments minus the future value of the payments.

The future value of the loan can be calculated using the compound interest formula. It is

$\begin{aligned} FV &= PV(1+i)^n \\ FV & = 145~000(1.005)^{60} \\ FV & = 195~583.27\end{aligned}$

The future value of the payments is calculated using the following formula.

$\begin{aligned} FV &= \dfrac{R((1+i)^n-1)}{i} \\ FV & = \dfrac{1000((1.005)^{60}-1)}{0.005} \\ FV & = 69~770.03 \end{aligned}$

The balance of the loan is the difference between these two values. We get

$\$195~583.27-\$69~770.03=\$125~813.24$

#### Solution — Spreadsheet

It's also possible to answer this question using a spreadsheet. We can build the spreadsheet by doing the following steps.

<!-- -->

-   Start by entering the starting balance of the loan in the first cell of a column. In this case, the starting balance is in cell A1.

    |   | A |
    | --- | --- |
    | 1 | 145000.00 |

-   Each row below this is going to represent the balance of the loan after one month or after one payment. To calculate this, we need the monthly interest rate, which we previously found to be $0.5\%$. At the end of each month, $0.5\%$ in interest is added to the existing balance. Then, a payment of $\$1000$ is made. So the balance at the end of a month is $1.005~ \times$ previous month's balance$-1000$.

-   We can enter this into the spreadsheet as a formula. Since the starting balance is in cell A1, then for the next row, the balance will be $=1.005*A1-1000$.

    |   | A |
    | --- | --- |
    | 1 | 145000.00 |
    | 2 | =1.005\*A1-1000 |

-   We can then use the fill Down feature on the spreadsheet to copy the formula into the cells below without copying the actual values.

    |   | A |
    | --- | --- |
    | 1 | 145000.00 |
    | 2 | 144725.00 |
    | 3 | 144448.63 |
    | 4 | 144170.87 |
    | 5 | 143891.72 |
    | 6 | 143611.18 |
    | 7 | 143329.24 |
    | 8 | 143045.88 |
    | 9 | 142761.11 |
    | 10 | 142474.92 |

Notice that I formatted my spreadsheet so that the values in the cells are rounded to two decimal places since we're dealing with money. However, if you're not sure how to do this, you'll still get the same final answer. It may be worthwhile to pause here and see if you can create this spreadsheet yourself.

We can continue to fill down the rows of the spreadsheet until we find the balance after the fifth year.

But where does this actually appear in the spreadsheet? Since the starting value, or principal, is found in Row 1, the balance after five years, or 60 months, is found in Row 61. Notice that this is 60 rows below Row 1, not Row 60 itself.

|   | A |
| --- | --- |
| 49 | 130123.10 |
| 50 | 129773.71 |
| 51 | 129422.58 |
| 52 | 129069.69 |
| 53 | 128715.04 |
| 54 | 128358.62 |
| 55 | 128000.41 |
| 56 | 127640.41 |
| 57 | 127278.61 |
| 58 | 126915.01 |
| 59 | 126549.58 |
| 60 | 126182.33 |
| 61 | 125813.24 |

Here we see the same answer that we found using the future value formula.

Therefore, in five years Esther will still owe ‌$\$125~813.24$.

#### Solution — TVM Solver

Finally, we can also answer this question using a TVM Solver. To find the future value we need to enter values for the other six quantities on the Solver. Let's do this now.

<!-- -->

-   Her loan payment is monthly. So there are $12$ payments per year. The total number of payments at five years is $12 \times 5$, or $60$. So enter $\texttt{N=60}$ into the calculator.
-   $\texttt{I}$ represents the yearly interest rate, which is $6$.
-   The $\texttt{PV}$ is the current balance of the loan, $145~000$. It's entered as a positive value, since the bank is loaning Esther that money.
-   The $\texttt{PMT}$ is $-1000$, since she is paying the bank.
-   The number of payments per year is $12$.
-   The number of compounding periods per year is also $12$, since interest is compounded monthly.
-   Loan payments typically take place at the end of the payment period. Make sure that the TVM Solver is set up for this.

<!-- -->

-   $\texttt{N=60}$
-   $\texttt{I\%=6}$
-   $\texttt{PV=145000}$
-   $\texttt{PMT=-1000}$
-   $\texttt{FV=}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=12}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

On most TVM Solvers, we now need to indicate that we want to solve for the future value and press Calculate or Solve or Enter. It will depend on the calculator or website.

<!-- -->

-   $\texttt{N=60}$
-   $\texttt{I\%=6}$
-   $\texttt{PV=145000}$
-   $\texttt{PMT=-1000}$
-   $\texttt{FV=-125813.24}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=12}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

The Solver generates a future value of, $FV=-125~813.24$.

Therefore, in five years, Esther will still owe $\$125~813.24$.

At this point, this answer is not a surprise. It's the same as the one we obtain algebraically and on the spreadsheet. Although all three methods clearly work, TVM Solver may have had the advantage in terms of efficiency. Even though the TVM Solver is more efficient, it's also important to understand how annuities work and how to use the formulas. This is why we started with other solution methods before using the TVM Solver as a tool.

In addition to calculating the future value ($FV$), a TVM solver can be used to calculate the present value ($PV$), the regular payment ($PMT$), the number of payments ($N$), and the annual interest rate ($I\%$). It can also calculate $C/Y$ and $P/Y$, but those values are typically known when an investment or loan is initiated. The next examples deal with each of the four cases.

### Example 2

!!! info ""

    Amari is planning to take four years off of work to travel. He expects that he will need $\$60~000$ each year, starting in one year's time. The interest rate on his bank account is $3\%$, compounded annually. How much money does he need to have in his bank account now, in order to afford this trip?

??? success "Solution"

    **Method 1:** **Using the TVM Solver**

    For this question, we need to find the present value ($PV$) of an annuity.

    Enter the other quantities into the TVM Solver as follows:

    <!-- -->

    -   $\texttt{N=4}$
    -   $\texttt{I\%=3}$
    -   $\texttt{PV=}$
    -   $\texttt{PMT=60000}$
    -   $\texttt{FV=0}$
    -   $\texttt{P/Y=1}$
    -   $\texttt{C/Y=1}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    **Notes:**

    <!-- -->

    -   The value for $PMT$ is positive, since Amari will be receiving money.
    -   $FV=0$, since if Amari has saved the perfect amount of money, he will have none left after the end of four years.
    -   The payments take place at the **end** of each year.

    After pressing "Enter" or "Solve" we see the following display:

    <!-- -->

    -   $\texttt{N=4}$
    -   $\texttt{I\%=3}$
    -   $\texttt{PV=-223025.9}$
    -   $\texttt{PMT=60000}$
    -   $\texttt{FV=0}$
    -   $\texttt{P/Y=1}$
    -   $\texttt{C/Y=1}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    **Note:**

    <!-- -->

    -   The value for $PV$ is negative, because it is the amount Amari needs to pay into his bank account.

    Therefore, there needs to be $\$223~025.90$ in Amari's bank account now, in order to afford this trip.

    **Method 2: Use the Formula**

    Since the payments take place at the end of each year, and interest is also compounded annually, this is an ordinary simple annuity.

    The formula for the present value of an ordinary simple annuity is: **$PV=\dfrac{R(1-(1+i)^{-n})}{i}$.**

    Substitute **$R=60~000$, $i=0.03$, $n=4$** into the formula:

    $\begin{aligned} PV &= \dfrac{60~000(1-(1.03)^{-4})}{0.03} \\ &= 223~025.904 \ldots \end{aligned}$

    As we found earlier, Amari needs to have $\$223~025.90$ in his bank account now.

### Example 3

!!! info ""

    Denise is hoping to purchase a new, high-end laptop for $\$5000$. In order to do this, she is depositing $\$100$ a month (at the end of the month) into a bank account with an annual interest rate of $2\%$, compounded monthly. How long will it take for Denise to save enough money to buy the laptop?

??? success "Solution"

    For this question, we need to calculate number of payments, $N$. This is challenging to calculate algebraically, so use the TVM Solver.

    Enter the known quantities into the TVM Solver:

    <!-- -->

    -   $\texttt{N=}$
    -   $\texttt{I\%=2}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-100}$
    -   $\texttt{FV=5000}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    **Note:**

    <!-- -->

    -   $PMT$ is negative, since Denise will be paying the bank

    After pressing "Enter" or "Solve" we see the following display:

    <!-- -->

    -   $\texttt{N=48.07}$
    -   $\texttt{I\%=2}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-100}$
    -   $\texttt{FV=5000}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    $N=48.07$ represents just over $48$ months, or just over $4$ years.

    This means that Denise will be able to buy her laptop in $4$ years, if she pays a little bit extra in the final month. Or, it will take her $4$ years and $1$ month, but in the last month her payment will be less than $\$100$.

### Example 4

!!! info ""

    Neville's parents are going to start saving for his university education. They have opened a bank account with a yearly interest rate of $2.4\%$, compounded monthly, and are hoping that they will have saved $\$8 0~000$ in $18$ years. How much money do they need to save at the end of each month to meet this goal?

??? success "Solution"

    **Method 1: Using the TVM Solver**

    This time we need to solve for the regular payment. Enter all of the other values into the TVM Solver, and then solve for $PMT$.

    <!-- -->

    -   $\texttt{N=216}$
    -   $\texttt{I\%=2.4}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-296.48}$
    -   $\texttt{FV=80000}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    **Notes:**

    <!-- -->

    -   There are 12 payments per year for 18 years, so the number of payments is $12(18)=216$.
    -   $PMT$ is negative, since Neville's parents will be paying the bank.

    Therefore, Neville's parents need to save $\$296.48$ at the end of each month in order to have a total of $\$80~000$ after $18$ years.

    **Method 2: Using the Formula**

    This is an ordinary simple annuity (since the payments take place at the end of each month, and interest is also compounded monthly).

    Since we are given the future value, we can use the formula $FV=\dfrac{R((1+i)^n-1)}{i}$ or the rearranged version, $R=\dfrac{iFV}{(1+i)^n-1}$.

    Substitute $i=0.002$ (the monthly interest rate), $n=216$ (the number of monthly payments), and $FV=80~000$:

    $\begin{aligned} R&=\dfrac{0.002(80~000)}{(1.002)^{216}-1} \\ &= 296.477 \ldots \end{aligned}$

    The payment is $\$296.48$, the same answer that we obtained using the TVM Solver.

### Example 5

!!! info ""

    Elena is considering purchasing a $\$20~000$ car. Instead of buying it outright, she decides to lease it for four years. The lease payment is $\$300$ at the end of each month, and when she returns the car to the dealership at the end of the four years it will have a value of $\$10~000$. What annual interest rate, compounded monthly, is the dealership charging Elena for the lease?

??? success "Solution"

    We need to find $I\%$. This is another calculation that is difficult to complete algebraically. Instead, use a TVM Solver.

    <!-- -->

    -   $\texttt{N=48}$
    -   $\texttt{I\%=7.17}$
    -   $\texttt{PV=20000}$
    -   $\texttt{PMT=-300}$
    -   $\texttt{FV=-10000}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    **Notes:**

    <!-- -->

    -   There are 12 payments a year for 4 years.
    -   $PV$ is positive, since the dealership is giving Elena the equivalent of a loan.
    -   $PMT$ is negative, since Elena is paying the dealership.
    -   $FV=-10~000$, since Elena is returning the car to the dealership (i.e., paying them back) while it still has some value.

    Therefore, the dealership is charging Elena an annual interest rate of $7.17\%$.

### Advantages of a TVM Solver

You may have already noticed that using a TVM solver or financial calculator can be faster than using the annuity formulas. Here are some other advantages to using a TVM solver:

<!-- -->

-   It allows us to calculate both $n$ and $i$, which are quite complicated to solve for algebraically. (In fact, the calculations for both require algebraic techniques that you likely have not seen yet.) For now, we will only be calculating these values using a TVM solver.
-   It allows us to consider cases where the compounding period is not the same as the payment period, which is quite common in real financial situations. We can take care of this on the TVM Solver by entering different values for $C/Y$ and $P/Y$. Otherwise, we would have to use a much more complicated version of the annuity formula. We will see this in later examples.
-   We can also specify on the TVM solver whether the payments are made at the beginning or the end of the payment period, while the formulae we have been using are exclusively for payments made at the end of the payment period (i.e. for ordinary annuities). We will also see this in later examples.

### Check Your Understanding 1

#### Question — Version 1

A client decides to take out a mortgage to purchase a home. They can afford to repay the loan with monthly payments of $\$1200$ for $15$ years, at an interest rate of $3.5\%$ compounded monthly. How much money can they borrow? Use a TVM solver.

![A sample TVM solver.](../../../assets/cemc/sequences-series-and-financial-literacy/5dc3f177-CYU1.png)

#### Answer — Version 1

They can borrow $\$167~859.74$.

#### Feedback — Version 1

These are the values inputed into the TVM Solver to solve this problem.

<!-- -->

-   $\texttt{N=180}$
-   $\texttt{I\%=3.5}$
-   $\texttt{PV=167859.74}$
-   $\texttt{PMT=-1200}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=12}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

#### Question — Version 2

You are investing $\$500$ at the end of each year, in an account that earns an annual interest rate of $4.5\%$, compounded semi-annually. How many years will it take to save $\$10~000$? Round your answer to the nearest tenth. Use a TVM solver.

![A sample TVM solver.](../../../assets/cemc/sequences-series-and-financial-literacy/5dc3f177-CYU1.png)

#### Answer — Version 2

It takes $14.6$ years.

#### Feedback — Version 2

These are the values inputed into the TVM Solver to solve this problem.

<!-- -->

-   $\texttt{N=14.6}$
-   $\texttt{I\%=4.5}$
-   $\texttt{PV=0}$
-   $\texttt{PMT=-500}$
-   $\texttt{FV=10000}$
-   $\texttt{P/Y=1}$
-   $\texttt{C/Y=1}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

#### Question — Version 3

You have deposited $\$10~000$ into your bank account. If you are able to withdraw $\$6000$ at the end of each year, for $20$ years, until you run out of money. What is the annual interest rate (compounded annually)? Round your answer to the nearest tenth of a percent. Use a TVM Solver.

![A sample TVM solver.](../../../assets/cemc/sequences-series-and-financial-literacy/5dc3f177-CYU1.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Answer — Version 3

The annual interest rate is $1.8\%$.

#### Feedback — Version 3

These are the values inputed into the TVM Solver to solve this problem.

<!-- -->

-   $\texttt{N=20}$
-   $\texttt{I\%=1.8}$
-   $\texttt{PV=-100000}$
-   $\texttt{PMT=6000}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=1}$
-   $\texttt{C/Y=1}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

#### Interactive Version

[Problems Using TVM Solver](https://ggbm.at/hmujq4vy)

## Comparing Annuities

### Calculating the Total Interest

Another important quantity: the total amount of interest earned over the course of an investment or charged over the course of a loan. We often consider this quantity when comparing annuities. This value is especially important when trying to decide where to invest or borrow money. If we're investing, a large amount of interest is a good thing. If we're borrowing, we want to pay as little interest as possible.

Here's how to calculate the total interest.

!!! info ""

    For an annuity whose balance starts at $\$0$ and grows, the total amount of interest is the future value minus the total payments ($FV-nR$, where $n$ is the number of payments and $R$ is the regular payment amount)

    For an annuity that starts with a positive balance and decreases to $\$0$, the total amount of interest is the total payments minus the present value ($nR-PV$).

Here's an example of calculating the total interest.

### Example 6

!!! info ""

    What is the total amount of interest you will earn over $10$ years, if you save $\$12~000$ at the end of each year in an account with an annual interest rate of $1.5\%$, compounded monthly?

??? success "Solution"

    Since this is an annuity that starts at $\$0$ and then grows, we need to find a difference between the future value and the total payments.

    Let's start by calculating the future value.

    We should note that this annuity is different from all of our other examples so far. The payment frequency is different from the compounding frequency!

    So this isn't a simple annuity, and we actually can't use the formula for future value, $FV=\dfrac{R((1+i)^n-1)}{i}$, that we used elsewhere in the lesson. However, we can use a TVM Solver since we can enter different values for payments per year and compounding periods per year.

    <!-- -->

    -   $\texttt{N=10}$
    -   $\texttt{I\%=1.5}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-12000}$
    -   $\texttt{FV=128493.25}$
    -   $\texttt{P/Y=1}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    Note that $\texttt{PMT=-12000}$ since we're paying into the investment.

    From these values, the TVM Solver returns a future value of $\$128~493.25$.

    We also need to calculate the total payments. We have that

    <!-- -->

    -   Future Value: $\$128~493.25$
    -   Total Payments: $10(12~000)$, or $\$120~000$

    To find the total interest, we subtract the future value minus the total payments. We get

    $\$128~493.25-\$120~000$

    Therefore, the total amount of interest earned after $10$ years is $\$8493.25$.

    The next few examples are about comparing annuities, especially the total amount of interest earned or charged.

### Example 7

!!! info ""

    Compare two savings plans in a bank account with an interest rate of $1.5\%$ per year, compounded monthly:

    <!-- -->

    -   Plan A, save $\$12~000$ at the end of each year for ten years.
    -   Plan B, save $\$1000$ at the end of each month for ten years.

    Compare the total payments made, the future values of the savings plans, and the total interest earned.

??? success "Solution"

    Calculate all three values for both.

    **Plan A**

    This is the same investment plan that was dealt with in the previous example.

    We found the following:

    <!-- -->

    -   Total payments made: $\$120~000$
    -   Future value: $\$128~493.25$
    -   Total interest: $\$8493.25$

    **Plan B**

    Total payments made: \
    There will be $120$ payments of $\$1000$ made, or $1000(120)$. In total, $\$120~000$ will be contributed.

    Future value: Use a TVM Solver.

    <!-- -->

    -   $\texttt{N=120}$
    -   $\texttt{I\%=1.5}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-1000}$
    -   $\texttt{FV=129380.33}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    The future value is $\$129~380.33$.

    The total amount of interest is the future value minus the total payments: $\$129~380.33-\$120~000$.

    Therefore, this plan makes $\$9380.33$ in interest.

    **Summary Table**

    | Savings Plan | Total Payments | Future Value | Total Interest |
    | --- | --- | --- | --- |
    | A, save $\$12000$ a year for ten years | $\$120~000$ | $\$128~493.25$ | $\$8493.25$ |
    | B, save $\$1000$ a month for ten years | $\$120~000$ | $\$129~380.33$ | $\$9380.33$ |

    Although both savings plans involve the same total payments, the plan with the monthly payments ends up with a higher future value and thus more interest earned in total.

### Example 8

!!! info ""

    Yuan has a $\$25~000$ student loan at an interest rate of $7.5\%$, compounded daily. Compare the monthly payment, total payments made and total interest paid if the loan is repaid over

    <!-- -->

    a.  $5$ years,
    b.  $10$ years or,
    c.  $15$ years.

#### Solution — Part A

**Repayment over 5 years**

Monthly payment: Use the TVM Solver to solve for $PMT$.

Note that $P/Y$ and $C/Y$ are different!

<!-- -->

-   $\texttt{N=60}$
-   $\texttt{I\%=7.5}$
-   $\texttt{PV=25000}$
-   $\texttt{PMT=-501.22}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=365}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

<!-- -->

-   The monthly payment is $\$501.22$.
-   Total payments made: $60(501.22)$, or $\$30~073.20$.
-   Total interest paid: $\$30~073.20-\$25~000$, or $\$5073.20$.

#### Solution — Part B

**Repayment over 10 years**

Monthly payment: Use the TVM Solver again to solve for $PMT$, with a different value of $N$.

<!-- -->

-   $\texttt{N=120}$
-   $\texttt{I\%=7.5}$
-   $\texttt{PV=25000}$
-   $\texttt{PMT=-297.05}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=365}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

<!-- -->

-   The monthly payment is $\$297.05$.
-   Total payments made: $120(297.05)$, or $\$35~646$.
-   Total interest: $\$35~646-\$25~000$, or $\$10~646$.

#### Solution — Part C

**Repayment over 15 years**

Monthly payment: Use the TVM Solver one more time with a different value of $N$.

<!-- -->

-   $\texttt{N=180}$
-   $\texttt{I\%=7.5}$
-   $\texttt{PV=25000}$
-   $\texttt{PMT=-232.08}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=365}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

<!-- -->

-   The monthly payment is $\$232.08$.
-   Total payments made: $180(232.08)$, or $\$41~774.40$.
-   Total interest: $\$41~774.40-\$25~000$, or $\$16~774.40$.

**Summary Table:**

| Repayment Schedule | Monthly Payment | Total Payments Made | Total Interest Paid |
| --- | --- | --- | --- |
| Over 5 years | $\$501.22$ | $\$30~073.20$ | $\$5073.20$ |
| Over 10 years | $\$297.05$ | $\$35~646.00$ | $\$10~646.00$ |
| Over 15 years | $\$232.08$ | $\$41~774.40$ | $\$16~774.40$ |

The longer it takes for Yuan to repay the loan, the lower his monthly payment is. However, the total payments and total interest increase quite significantly.

### Example 9

!!! info ""

    Jocelyn is taking out a mortgage of $\$200~000$ at an interest rate of $4.2\%$, compounded semi-annually. She is trying to decide whether to make payments of $\$1100$ a month or $\$550$ bi-weekly. Compare the two payment options, in terms of the length of time to pay off the mortgage, the total payments and total interest paid.

#### Solution — Plan A

**Payments of $\$1100$ per month**

<!-- -->

-   Length of time to pay off the mortgage: Use a TVM solver to calculate $N$.

<!-- -->

-   $\texttt{N=287.72}$
-   $\texttt{I\%=4.2}$
-   $\texttt{PV=200000}$
-   $\texttt{PMT=-1100}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=2}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

It takes almost 288 months (almost 24 years) to pay off the mortgage.

<!-- -->

-   Total payments: We can approximate this using $N=288$. Approximately $288(1100)$, or $\$316~800$.
-   Total interest: Approximately $\$316~800-\$200~000$, or $\$116~800$.

#### Solution — Plan B

**Payments of $\$550$ bi-weekly**

<!-- -->

-   Length of time to pay off the mortgage: Use a TVM solver, with different values of $PMT$ and $P/Y$ to calculate $N$.

<!-- -->

-   $\texttt{N=545.32}$
-   $\texttt{I\%=4.2}$
-   $\texttt{PV=200000}$
-   $\texttt{PMT=-550}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=26}$
-   $\texttt{C/Y=2}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

It takes a little over $545$ payments (every other week, which means almost 21 years) to pay off the mortgage.

<!-- -->

-   Total payments: Can be approximated using $N=546$ (which is exactly 21 years). Approximately $546(550)$, or $\$300~300$.
-   Total interest: Approximately $\$300~300-\$200~000$, or $\$100~300$.

**Summary Table:**

| Payment | Time to Pay Off Mortgage | Total Payments | Total Interest |
| --- | --- | --- | --- |
| $\$1100$ monthly | Almost 24 years | $\approx \$316~800$ | $\approx\$116~800$ |
| $\$550$ bi-weekly | Almost 21 years | $\approx \$300~300$ | $\approx \$100~300$ |

With more frequent payments, the mortgage is paid off about three years sooner with less interest.

Note that under the bi-weekly payments, Jocelyn pays back $\$1100$ more each year.

<!-- -->

-   One year of bi-weekly payments: $26$ payments of $\$550$ or $26(\$550)=\$14~300$
-   One year of monthly payments: $12$ payments of $\$1100$ or $12(\$1100)=\$13~200$

This, in addition to the higher frequency of the payments, helps to pay off the balance of the mortgage more quickly.

!!! info ""

    Did You Know?

    By law, all fixed-rate mortgages (i.e., mortgages with interest rates that do not change) in Canada are compounded semi-annually.

### Check Your Understanding 2

#### Question — Version 1

A loan of $\$20~000$ is paid off in $8$ years, with monthly payments. The yearly interest rate on the loan is $6\%$, compounded annually. How much interest was paid in total? Start by using a TVM solver to find the regular payment amount. Use this value to calculate the total interest.

![A sample TVM solver.](../../../assets/cemc/sequences-series-and-financial-literacy/5dc3f177-CYU1.png)

#### Answer — Version 1

The total interest paid is $\$5082.88$.

#### Feedback — Version 1

These are the values inputed into the TVM Solver to solve this problem.

<!-- -->

-   $\texttt{N=96}$
-   $\texttt{I\%=6}$
-   $\texttt{PV=20000}$
-   $\texttt{PMT=-261.28}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=1}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

The monthy payment is $\$261.28$.

So the total payments are $96(261.28)$, or $\$25~082.88$.

Therefore, the total interest is $\$25~082.88-\$20~000$, or $\$5082.88$.

#### Question — Version 2

At the end of each month, $\$100$ is deposited into a bank account that has a yearly interest rate of $1.8\%$, compounded monthly. How much interest is earned in total after $2$ years? Start by using the TVM solver to find the future value of the investment. Use this value to calculate the total interest.

![A sample TVM solver.](../../../assets/cemc/sequences-series-and-financial-literacy/5dc3f177-CYU1.png)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).</small>

#### Answer — Version 2

The total interest earned is $\$41.86$.

#### Feedback — Version 2

These are the values inputed into the TVM Solver to solve this problem.

<!-- -->

-   $\texttt{N=24}$
-   $\texttt{I\%=1.8}$
-   $\texttt{PV=0}$
-   $\texttt{PMT=-100}$
-   $\texttt{FV=2441.86}$
-   $\texttt{P/Y=12}$
-   $\texttt{C/Y=12}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

The future value is $\$2441.86$.

The total payments are $24(\$100)$, or $\$2400$.

Therefore, the interest is $\$2441.86 - \$2400$, or $\$41.86$.

#### Interactive Version

[Solve Problems with TVM Solver](https://ggbm.at/vhfpqen9)

## More Problems With Annuities

In this section, we will be looking at annuity problems that require more than one calculation (on the TVM solver or otherwise). We will also see some annuities where the payments are made at the beginning of the payment period, not the end.

### Example 10

!!! info ""

    $\$50~000$ is donated to a school to establish a scholarship fund. The school invests the money in a mutual fund that earns $5.5\%$ per year, compounded annually, and they hope to give out $\$4000$ in scholarships each year, starting in one year.

    <!-- -->

    a.  How long will the money last?
    b.  How much money can they give out in scholarships in the final year?

#### Solution — Part A

Here, we need to find the number of payments, $N$.

Use the TVM Solver. $PV$ is negative, because the school begins by investing $\$50~000$ in the scholarship fund.

<!-- -->

-   $\texttt{N=21.72}$
-   $\texttt{I\%=5.5}$
-   $\texttt{PV=-50000}$
-   $\texttt{PMT=4000}$
-   $\texttt{FV=0}$
-   $\texttt{P/Y=1}$
-   $\texttt{C/Y=1}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

Therefore, the money will last for approximately 21.72 years. This means that the school can give out scholarships for 22 years (although in the 22<sup>nd</sup> year, there won't be $\$4000$ left in the account).

#### Solution — Part B

To find the amount of money left for scholarships in the 22<sup>nd</sup> year, we need to find the future value of the account after 21 years.

Again, use the TVM Solver:

<!-- -->

-   $\texttt{N=21}$
-   $\texttt{I\%=5.5}$
-   $\texttt{PV=-50000}$
-   $\texttt{PMT=4000}$
-   $\texttt{FV=2767.41}$
-   $\texttt{P/Y=1}$
-   $\texttt{C/Y=1}$
-   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

After 21 years, there is still $\$2767.41$ left in the scholarship fund.

This balance will earn interest for one year: $2767.41(1.055)=2919.61755$.

Therefore, the school can give out $\$2919.62$ in scholarships in the final year (the 22<sup>nd</sup> year).

### Example 11

!!! info ""

    Dora decides to start saving for retirement on her 25<sup>th</sup> birthday. She is going to save $\$10~000$ each year in an account earning $3\%$ per year, compounded annually, until her 65<sup>th</sup> birthday when she will retire and begin withdrawing from the account. Frank also decides to retire on his 65<sup>th</sup> birthday and will begin using his retirement savings at that time, but he only starts saving on his 40<sup>th</sup> birthday. How much money does he need to contribute each year (into the same type of savings account) to have the same amount of money as Dora when he retires?

??? success "Solution"

    **Step 1:** How much will Dora have saved on her 65<sup>th</sup> birthday?

    This is a future value. Find $FV$.

    We can use the TVM Solver for this, although it is important to note that in this situation the payments are going to be made at the beginning of each year. Dora isn't waiting for a year before she starts saving, and she is going to use some of the money in the account on her 65<sup>th</sup> birthday as opposed to saving more.

    This is an annuity due: payments will take place at the **beginning** of the payment period. We need to change the setting on the TVM Solver to indicate that the payments are made at the beginning of the payment period instead of the end.

    This also means that we couldn't solve this problem algebraically with the formula that we've previously used for the future value. That formula only works for ordinary annuities.

    We will input the following values into the TVM solver.

    <!-- -->

    -   From her 25<sup>th</sup> to 65<sup>th</sup> birthday, Dora will make $40$ payments.
    -   The annual interest rate is $3\%$.
    -   She starts out with $PV=0$ in the account.
    -   Payment is entered as $-10000$, since she is making payments annually.
    -   There is only $1$ payment per year and $1$ compounding period per year.

    After entering all of these values, the TVM Solver can calculate the future value.

    <!-- -->

    -   $\texttt{N=40}$
    -   $\texttt{I\%=3}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-10000}$
    -   $\texttt{FV=776632.98}$
    -   $\texttt{P/Y=1}$
    -   $\texttt{C/Y=1}$
    -   $\texttt{PMT: }\texttt{END } {\texttt{BEGIN}}$

    After making these regular deposits, Dora will have $\$776~632.98$ on her 65<sup>th</sup> birthday.

    **Step 2:** How much does Frank need to contribute each year to have $\$776~632.98$?

    This time, we need to find the regular payment, $PMT$.

    We can use the TVM solver again with a couple of changes. Payments will still take place at the beginning of the payment period. However, this time, we know the future value, so we can enter it as a positive value.

    We will input the following values into the TVM solver.

    <!-- -->

    -   The number of payments will only be $25$ since Frank starts saving later, at the age of 40.
    -   The regular payment is unknown.
    -   The interest rate, present value, payment frequency, and compounding frequency are the same as for the previous calculation.

    After entering all of these values, the TVM Solver can calculate the regular payment.

    <!-- -->

    -   $\texttt{N=25}$
    -   $\texttt{I\%=3}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-20680.96}$
    -   $\texttt{FV=776632.98}$
    -   $\texttt{P/Y=1}$
    -   $\texttt{C/Y=1}$
    -   $\texttt{PMT: }\texttt{END } {\texttt{BEGIN}}$

    The payment computed by the calculator is negative once again, and we can see that Frank needs to save $\$20~680.96$ each year in order to have the same amount that Dora has when they both retire.

### Try This Revisited

!!! info ""

    Pedro is already thinking about retirement. He is going to start saving now, in order to retire in 27 years. Pedro wants to save enough money so that, once he is retired, he can withdraw $\$3000$ per month from his account for up to 40 years. If his money is going to be invested in an account with an annual interest rate of $5\%$ per year, compounded monthly, for the whole time, how much money should he be saving every month from now until he retires?

??? success "Solution"

    First, we need to determine how much money Pedro needs at the beginning of his retirement. Then, we can determine what his monthly contribution should be.

    **Part 1: How much money does Pedro need to retire?**

    This is a $PV$ calculation. Pedro is hoping to receive a total of 480 payments of $\$3000$ after he retires, and needs to know how much money should be in the account to start with.

    Note: This is another example of an annuity due, where the payments will be made at the **beginning** of the payment period, not the end. (When someone retires, they don't usually want to wait until the end of the month to get their first payment.)

    Use the TVM Solver to calculate $PV$.

    <!-- -->

    -   $\texttt{N=480}$
    -   $\texttt{I\%=5}$
    -   $\texttt{PV=624745.18}$
    -   $\texttt{PMT=-3000}$
    -   $\texttt{FV=0}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }\texttt{END } {\texttt{BEGIN}}$

    Therefore, Pedro needs to have saved $\$624~745.18$ by the time he retires.

    **Part 2: How much does Pedro need to contribute to his retirement savings each month?**

    This is a $PMT$ calculation. He has 27 years, or 324 months, to save a total of $\$624~745.18$.

    <!-- -->

    -   $\texttt{N=324}$
    -   $\texttt{I\%=5}$
    -   $\texttt{PV=0}$
    -   $\texttt{PMT=-910.66}$
    -   $\texttt{FV=624745.18}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=12}$
    -   $\texttt{PMT: }\texttt{END } {\texttt{BEGIN}}$

    Pedro needs to contribute $\$910.66$ each month until he retires in order to have enough saved for $\$3000$ a month for 40 years.

    The next example explores what happens when a lump sum is paid partway through an annuity.

    !!! info ""

        A lump sum is an additional, one-time payment.

### Example 12

!!! info ""

    Ephraim has borrowed a $\$70~000$ loan at an annual interest rate of $3.4\%$, compounded semi-annually. He originally intends to pay back the loan in 10 years, by making equal payments of $\$688.15$ at the end of each month. After two years, Ephraim decides that he is able to pay back a lump sum of $\$7000$ (in addition to his monthly payments) . Once he does this, he has two options:

    Option A — continue paying the same monthly payment as before, and pay off the loan more quickly.

    Option B — decrease his monthly payment, and pay off the loan when he originally intended to (after a total of five years).

    Both of these options save Ephraim interest, compared to not paying a lump sum at all. How much interest does each option save him?

??? success "Solution"

    Note: For this example, we are back to an ordinary annuity, where payments are made at the **end** of the payment period. Make sure you set your TVM Solver for this condition.

    **Calculate the total interest paid with no lump sum payment:**

    <!-- -->

    -   Ephraim ends up making 120 payments of $\$688.15$, for a total of $120(688.15)$, or $\$82~578$.
    -   The total interest he pays is $\$82~578-\$70~000$, or $\$12~578$.

    **Calculate the balance of the loan after two years:**

    To determine the effect of the lump sum payment, we need to find the balance of the loan when it takes place (after two years).

    The balance of the loan is the future value ($FV$) after two years.

    Use the TVM Solver:

    <!-- -->

    -   $\texttt{N=24}$
    -   $\texttt{I\%=3.4}$
    -   $\texttt{PV=70000}$
    -   $\texttt{PMT=-688.15}$
    -   $\texttt{FV=-57821.61}$
    -   $\texttt{P/Y=12}$
    -   $\texttt{C/Y=2}$
    -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

    The balance of the loan after 2 years is $\$57~821.61$.\
    After the lump sum payment of $\$7000$, that balance decreases to $\$50~821.61$.

    Now we need to calculate the total amount of interest paid under each option.

    **Option A — Continue Paying** $\$688.15$ **monthly, and pay off the loan faster:**

    <!-- -->

    -   To find the total amount of interest paid, we need to determine how many more payments will be made ($N$) after the lump sum payment, when the balance is $\$50~821.61$.

        <!-- -->

        -   $\texttt{N=82.64149536}$
        -   $\texttt{I\%=3.4}$
        -   $\texttt{PV=50821.61}$
        -   $\texttt{PMT=-688.15}$
        -   $\texttt{FV=0}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=2}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        Approximately 83 more payments of $\$688.15$ are needed after the lump sum payment. (To be exact, he would need to make 82 more payments of exactly $\$688.15$ and then the last payment would be a little bit less than $\$688.15$.)

    -   We could find an approximate answer using 83 payments of $\$688.15$, or we can find the amount needed for the last payment. To determine the size of this payment, determine the balance of the mortgage after 82 payments of $\$688.15$:

        <!-- -->

        -   $\texttt{N=82}$
        -   $\texttt{I\%=3.4}$
        -   $\texttt{PV=50821.61}$
        -   $\texttt{PMT=-688.15}$
        -   $\texttt{FV=-619.95 }$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=2}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        The last payment would be approximately $\$619.95$. (We say this is an approximate value, since some interest may need to be added to this amount.)

    -   Under this option, a total of 106 payments of $\$688.15$ are made (24 before the lump sum and 82 after), one payment of approximately $\$619.95$ is made, plus the lump sum of $\$7000$.\
        The total payments are approximately $106(688.15)+619.95+7000$, or $\$80~563.85$.

    -   The total interest paid is approximately $\$80~563.85-\$70~000$, or $\$10~563.85$.

    **Option B — Decrease the Monthly Payment and Pay Off the Loan when Originally Intended (in Ten Years):**

    <!-- -->

    -   We need to determine what the new monthly payment would be ($PMT$). There are eight more years (and 96 more payments left) to pay back the remaining balance of $\$50~821.61$.

        <!-- -->

        -   $\texttt{I\%=3.4}$
        -   $\texttt{PV=50821.61}$
        -   $\texttt{PMT=-604.84}$
        -   $\texttt{FV=0}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=2}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        The new monthly payment (for the remaining eight years) is $\$604.84$.

    -   Under this option, 24 payments of $\$688.15$ are made and 96 payments of $\$604.84$ are made, plus the lump sum of $\$7000$\
        The total payments are: $24(688.15)+96(604.84)+7000$, or $\$81~580.24$.

    -   The total interest paid is $\$81~580.24-\$70~000$, or $\$11~580.24$.

    **Summary Table**

    | Re-Payment Options | Total Interest Paid | Interest Saved<br> (compared to No Lump Sum) |
    | --- | --- | --- |
    | No Lump Sum | $\$12~578$ | $\$0$ |
    | Option A — Faster Repayment after Lump Sum | $\$10~563.85$ | $\$12~578-\$10~563.85$, or $\$2014.15$ |
    | Option B — Lower Monthly Payment after Lump Sum | $\$11~580.24$ | $\$12~578-\$11~580.24$, or $\$997.76$ |

    Therefore, in both cases, paying the lump sum saves money. Ephraim saves $\$2014.15$ in interest by paying the lump sum and then continuing the same monthly payments to pay off the loan earlier than intended. He saves $\$997.76$ in interest by paying the lump sum and then paying a decreased monthly payment for the remaining eight years.

    !!! info ""

        Did You Know?

        Here are a few ways to pay less interest on a mortgage:

        <!-- -->

        -   Make payments more frequently (e.g., weekly instead of monthly).
        -   Pay back the mortgage more quickly by making larger payments.
        -   Make a larger down payment.
        -   Negotiate a lower interest rate.
        -   Make extra, lump sum payments.

## Wrap-Up

!!! abstract "Lesson summary"

    <!-- -->

    -   A TVM Solver can be used to calculate the future value, present value, regular payment, number of payments or interest rate of an annuity.

    -   Annuities are often compared based on the total amount of interest earned or charged.

        <!-- -->

        -   Total interest is the difference between the total payments and either the future value or present value (depending on the context).

    -   A TVM Solver allows us to solve more complicated problems involving annuities, including:

        <!-- -->

        -   Problems involving multiple calculations.
        -   Situations where the payment period is not the same as the compounding period.
        -   Annuities where payments are made at the beginning of the payment period, not the end.

### Take It With You

Neve is saving for retirement, and decides that she needs to have enough money for 35 years. She figures that she will need to withdraw $\$5000$ from her retirement fund at the beginning of each month for the first 20 years of retirement, and that she will need to withdraw $\$3000$ at the beginning of each month in the last 15 years. How much does Neve need to have in her savings account at the beginning of her retirement, if the account has an annual interest rate of $2.8\%$, compounded monthly?

## Check Your Understanding 1

### Check Your Understanding 1

#### This review item is taken from* Using a TVM Solver for Annuities.

<div class="applet" style="aspect-ratio: 830 / 535"><iframe src="https://www.geogebra.org/material/iframe/id/hmujq4vy/width/830/height/535/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/hmujq4vy)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. Adapted from “Time Value of Money Solver” by David Radcliffe. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). [https://ggbm.at/hmujq4vy](https://ggbm.at/hmujq4vy)</small>

## Check Your Understanding 2

### Check Your Understanding 2

#### This review item is taken from* Comparing Annuities.

<div class="applet" style="aspect-ratio: 803 / 590"><iframe src="https://www.geogebra.org/material/iframe/id/vhfpqen9/width/803/height/590/border/FFFFFF/sfsb/false/smb/false/stb/false/stbh/false/ai/false/asb/false/sri/false/rc/false/ld/false/sdz/false/ctl/false" title="GeoGebra activity" loading="lazy" allowfullscreen></iframe></div>

[Open this activity in GeoGebra](https://www.geogebra.org/m/vhfpqen9)

<small>Created with [GeoGebra](https://www.geogebra.org). Author: University of Waterloo. Adapted from “Time Value of Money Solver” by David Radcliffe. [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). [https://ggbm.at/vhfpqen9](https://ggbm.at/vhfpqen9)</small>

## Exercises

1.  Kabira wants to be able to withdraw $\$3000$ at the end of each month from an investment that earns interest at an annual rate of $2.25\%$ compounded monthly. If she wants to be able to do this for $35$ years, how much money must she invest at the beginning?

2.  Pedro wants to save money for college. He has found a savings account that earns $3.2\%$ annual interest, compounded monthly. He can afford to set aside $\$1500$ per year and wants to start his college program in $4$ years. Would it be better to invest $\$1500$ at the end of each year, or to invest $\$125$ at the end of each month? Explain.

3.  Mikhail gets a $\$300~000$, $25$-year mortgage at an annual rate of $2.95\%$ compounded semi-annually, with monthly payments paid at the end of the month. How much will he pay in interest on this loan?

4.  For $20$ years Alisdair deposits $\$1000$ at the end of each month into an investment that earns interest at an annual rate of $2.1\%$ compounded monthly. At the end of the $20$ years, he stops depositing and starts withdrawing $\$1000$ at the end of each month. How long will he be able to do this before all the money is withdrawn?

5.  When she was born, Victoria's parents invested some money for her education in an account that earns $5.3\%$ interest per year, compounded quarterly. Once Victoria turned $10$, they began investing $\$5000$ at the end of each year until she turned $18$. When she turned $18$, the account balance was $\$60~054.28$.

    <!-- -->

    a.  What was the balance of the account when Victoria turned $10$?
    b.  How much money did Victoria's parents invest when she was born?

6.  Katharina wants to purchase a $\$4000$ piano. She has two options. The first option is to get a $5$-year loan at an annual rate of $3\%$ compounded monthly with monthly payments paid at the end of the month.

    The second option is to rent the piano for $\$50$ per month and, at the end of each month, deposit the money she would save into a bank account that will earn interest at an annual rate of $2.5\%$ compounded monthly. Then after one year she will purchase the piano for $\$4000$ using her savings and a $4$-year loan at an annual rate of $3\%$ compounded monthly with monthly payments paid at the end of the month. This option costs more than the first option.

    How much more than the first option does the second option cost?

7.  Frank bought a house and got a $\$350~000$ mortgage that charges $5.5\%$ interest per year, compounded semi-annually for $25$ years.

    <!-- -->

    a.  Calculate his monthly mortgage payments.
    b.  The bank gives the option of "Double-Up Payments" which means that Frank can pay double his monthly mortgage payment any month and thus pay off the mortgage faster. How much faster will he pay off his mortgage if he doubles up every payment?
    c.  How much money will he save in interest if he doubles up every payment?

8.  Alan and Arthur obtain a $25$-year mortgage at an interest rate of $3.5\%$ per year compounded semi-annually. The cost of their new home is $\$450~000$ on which they paid a $\$90~000$ down payment.

    <!-- -->

    a.  How much will their monthly payment be if they pay at the end of each month?
    b.  After $10$ years, they renegotiate their interest rate to be $3.25\%$ per year compounded semi-annually. They continue to pay the same monthly payment. How much will they save in interest? (Assume that, if a partial final payment needs to be made, it is done at the same time as the last full payment.)

9.  Ming is saving money to start a new business. She invests $\$350$ every month into an account that earns $2.9\%$ interest per year, compounded monthly. After $3$ years, she gets a raise at work so she can then afford to invest $\$475$ per month. How long does it take for Ming to save $\$55~000$?

10. Yolanda owes $\$2462.45$ on her credit card. Her credit card company charges $13.8\%$ annual interest, compounded daily. Yolanda makes a monthly payment of $\$30$ for $16$ months, and then makes a lump sum payment of $\$1000$. After that she goes back to paying $\$30$ per month until the balance is paid off. What percentage of her total payments goes towards paying off the interest on the balance? (Assume that, if a partial final payment needs to be made, it is done at the same time as the last full payment.)

??? success "Answers"

    1.  Kabira must invest $\$871~493.70$ at the beginning.

    2.  It is better for Pedro to invest $\$125$ at the end of each month (he would earn $\$93.21$ more) .

    3.  Mikhail will pay $\$123~615$ in interest.

    4.  Alisdair will be able to make $421$ withdrawals of $\$1000$ and one more final withdrawal that will be less than $\$1000$. (This is equivalent to $35$ years and $1$ month of $\$1000$ withdrawals, followed by one smaller withdrawal.)

    5.  a\. The balance of the account was $\$7618.63$ when Victoria turned $10$. b. Victoria's parents invested $\$4500$ when she was born.

    6.  The second option costs $\$833.15$ more than the first option.

    7.  <!-- -->

        a.  Frank's monthly mortgage payments are $\$2136.37$.
        b.  If he doubles up, it would take $103$ months (i.e., $8$ years and $7$ months) to pay off the mortgage (where the last payment is not a full payment). This is $16$ years and $5$ months faster.
        c.  Frank would save approximately $\$200~818.78$ by doubling up.

    8.  <!-- -->

        a.  Alan and Arthur's monthly payment will be $\$1797.37$.
        b.  They will save $\$6977.40$.

    9.  It will take Ming $9$ years and $4$ months to save $\$55~000$. (Note that in this case her last payment will not be a full payment).

    10. Approximately $31.3\%$ of Yolanda's payments went towards paying interest.

??? success "Solutions"

    Solutions are only provided for even-numbered questions.

    <!-- -->

    1.  There is no solution provided for this question.

    2.  $12(125)=1500$, so investing $\$125$ each month costs the same as investing $\$1500$ each year.

        However, investing each month means that money is deposited into the account sooner, and so it can earn more interest. We can verify this by calculating the future value of the investment under each option.

        **Option A:** Investing $\$1500$ at the end of each year

        Use the TVM solver:

        <!-- -->

        -   $\texttt{N=4}$
        -   $\texttt{I\%=3.2}$
        -   $\texttt{PV=0}$
        -   $\texttt{PMT=-1500}$
        -   $\texttt{FV=6298.64}$
        -   $\texttt{P/Y=1}$
        -   $\texttt{C/Y=12}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        Therefore, if Pedro invests $\$1500$ at the end of each year, there will be $\$6298.64$ in the account at the end of four years.

        **Option B:** Investing $\$125$ at the end of each month

        Use the TVM solver:

        <!-- -->

        -   $\texttt{N=48}$
        -   $\texttt{I\%=3.2}$
        -   $\texttt{PV=0}$
        -   $\texttt{PMT=-125}$
        -   $\texttt{FV=6391.85}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=12}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        Therefore, if Pedro invests $\$125$ at the end of each month, there will be $\$6391.85$ in the account at the end of four years.

        $6391.85-6298.64=93.21$, which means that Pedro would earn $\$93.21$ more by investing money monthly, rather than yearly.

    3.  There is no solution provided for this question.

    4.  First, we need to determine how much Alisdair's investment will be worth after $20$ years. Using a TVM solver, we determine how much will be in the account.

        <!-- -->

        -   $\texttt{N=240}$
        -   $\texttt{I\%=2.1}$
        -   $\texttt{PV=0}$
        -   $\texttt{PMT=-1000}$
        -   $\texttt{FV=297944.57}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=12}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        So at the end of $20$ years, Alisdair will have $\$297~944.57$ in his account.

        Next, we need to calculate how many monthly withdrawals he can make if he starts with $\$297~944.57$ in the account. Use a TVM solver (and note that we set the present value to negative, because it is as if Alisdair gave this amount of money to the bank).

        <!-- -->

        -   $\texttt{N=421.45}$
        -   $\texttt{I\%=2.1}$
        -   $\texttt{PV=-297944.57}$
        -   $\texttt{PMT=1000}$
        -   $\texttt{FV=0}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=12}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        Therefore, Alisdair will be able to make $421$ withdrawals of $\$1000$ and one more final withdrawal that will be less than $\$1000$. This is equivalent to $35$ years and $1$ month of $\$1000$ withdrawals, followed by one smaller withdrawal.

    5.  There is no solution provided for this question.

    6.  We determine the total cost of each of the two options.

        **Option 1:** A five year loan

        We need to determine the monthly payment. Use the TVM solver.

        <!-- -->

        -   $\texttt{N=60}$
        -   $\texttt{I\%=3}$
        -   $\texttt{PV=5000}$
        -   $\texttt{PMT=-71.87}$
        -   $\texttt{FV=0}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=12}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        Therefore, her monthly payment will be $\$71.87$ and over the course of the five years she will spend $60 \times \$71.87= \$4312.20$.

        **Option 2:** Rent and save for the first year

        If Katherina rents for $\$50$ a month, she will save $\$71.87-\$50=\$21.87$ each month. Use a TVM solver to find the future value of this investment.

        <!-- -->

        -   $\texttt{N=12}$
        -   $\texttt{I\%=2.5}$
        -   $\texttt{PV=0}$
        -   $\texttt{PMT=-21.87}$
        -   $\texttt{FV=265.47}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=12}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        So at the end of the first year, Katherina will have saved $\$265.47$ to put towards the piano. This means that she only needs to borrow $\$3734.53$.

        Use a TVM solver to determine the monthly payment for this four year loan.

        <!-- -->

        -   $\texttt{N=48}$
        -   $\texttt{I\%=3.1}$
        -   $\texttt{PV=3734.53}$
        -   $\texttt{PMT=-82.66}$
        -   $\texttt{FV=0}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=12}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        Therefore, under this option, her monthly loan payments are $\$82.66$. In total she would pay $12 \times \$50+ 48 \times \$82.66= \$4567.68$.

        $\$4567.68-\$3734.53=\$833.15$. The second option costs $\$833.15$ more than the first option.

    7.  There is no solution provided for this question.

    8.  <!-- -->

        a.  The amount of their loan is $\$450~000-\$90~000=\$360~000$. Use a TVM solver to determine their monthly payment.

            <!-- -->

            -   $\texttt{N=300}$
            -   $\texttt{I\%=3.5}$
            -   $\texttt{PV=360000}$
            -   $\texttt{PMT=-1797.37}$
            -   $\texttt{FV=0}$
            -   $\texttt{P/Y=12}$
            -   $\texttt{C/Y=2}$
            -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

            Therefore, their monthly payment is $\$1797.37$.

        b.  **Step 1:** Determine how much they would pay in interest **without** the renegotiation

            The total of their payments would be $300 \times \$1797.37= \$539~211$. Therefore, the total interest paid would be $\$539~211-\$360~000=\$179~211$.

            Next, we determine how much they would pay **with** the renegotiation.

            **Step 2:** Determine the balance of the loan after $10$ years

            <!-- -->

            -   $\texttt{N=120}$
            -   $\texttt{I\%=3.5}$
            -   $\texttt{PV=360000}$
            -   $\texttt{PMT=-1797.37}$
            -   $\texttt{FV=251859.27}$
            -   $\texttt{P/Y=12}$
            -   $\texttt{C/Y=2}$
            -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

            Therefore, after $10$ years they will still owe $\$251~859.27$.

            **Step 3:** Determine the number of payments at the new interest rate

            Now we need to determine the number of $\$1797.37$ payments needed to repay the rest of the loan at the new interest rate of $3.25\%$. Use a TVM solver:

            <!-- -->

            -   $\texttt{N=176.12}$
            -   $\texttt{I\%=3.25}$
            -   $\texttt{PV=251859.27}$
            -   $\texttt{PMT=-1797.37}$
            -   $\texttt{FV=0}$
            -   $\texttt{P/Y=12}$
            -   $\texttt{C/Y=2}$
            -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

            Therefore, it will take $176$ full payments of $\$1797.37$ and an additional small payment.

            **Step 4:** Determine the size of the partial payment

            Use the TVM solver to calculate the remaining balance after $176$ full payments.

            <!-- -->

            -   $\texttt{N=176}$
            -   $\texttt{I\%=3.25}$
            -   $\texttt{PV=251859.27}$
            -   $\texttt{PMT=-1797.37}$
            -   $\texttt{FV=-212.08}$
            -   $\texttt{P/Y=12}$
            -   $\texttt{C/Y=2}$
            -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

            Therefore, the amount of the small payment is $\$212.08$.

            **Step 5:** Determine the total interest with the renegotiated rate

            The total of all the payments is approximately $296 \times \$1797.37 + \$212.08 = \$532~233.60$. So the total interest paid with the renegotiation is approximately

            $$
            \$532~233.60-\$360~000= \$172~233.60
            $$

            Therefore, Alan and Arthur would save $\$179~211-\$172~233.60 = \$6977.40$ by renegotiating their mortgage.

    9.  There is no solution provided for this question.

    10. **Step 1:** Calculate the balance at the end of $16$ months

        Use a TVM solver to find the balance before the lump sum payment.

        <!-- -->

        -   $\texttt{N=16}$
        -   $\texttt{I\%=13.8}$
        -   $\texttt{PV=2462.45}$
        -   $\texttt{PMT=-30}$
        -   $\texttt{FV=-2435.84}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=365}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        So at the end of $16$ months, Yolanda still owes $\$2435.84$. After her $\$1000$ lump sum payment, she owes $\$1435.84$.

        **Step 2:** Calculate the number of $\$30$ payments to repay the remaining balance

        Use a TVM solver again:

        <!-- -->

        -   $\texttt{N=70.12}$
        -   $\texttt{I\%=13.8}$
        -   $\texttt{PV=2435.84}$
        -   $\texttt{PMT=-30}$
        -   $\texttt{FV=0}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=365}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        It would take her $70$ additional payments of $\$30$ and one partial payment to repay the balance.

        **Step 3:** Determine the amount of the partial payment

        We can find the amount of the partial payment by determine the balance owing after the $70$<sup>th</sup> payment.

        <!-- -->

        -   $\texttt{N=70}$
        -   $\texttt{I\%=13.8}$
        -   $\texttt{PV=2435.84}$
        -   $\texttt{PMT=-30}$
        -   $\texttt{FV=-3.67}$
        -   $\texttt{P/Y=12}$
        -   $\texttt{C/Y=365}$
        -   $\texttt{PMT: }{\texttt{END}} \texttt{ BEGIN}$

        So after her $70$<sup>th</sup> payment, she would still owe $\$3.67$.

        **Step 4:** Calculate the total amount Yolanda paid, and what percentage of this was interest

        In total, Yolanda made a lump sum payment of $\$1000$, $86$ payments of $\$30$, and one payment of $\$3.67$.

        $1000+86 \times 30 + 3.67 =3583.67$

        Since she originally owed $\$2462.45$, the amount of interest she paid was $\$3583.67-\$2462.45 = \$1121.22$.

        $\dfrac{1121.22}{3583.67}= 0.312869 \ldots \approx 31.3 \%$

        Therefore, approximately $31.3\%$ of Yolanda's payments went towards paying interest.
