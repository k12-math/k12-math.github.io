---
title: "Lesson 6: Descriptive Measures of Numerical Grouped Data"
source: "https://courseware.cemc.uwaterloo.ca/42/144/assignments/1301"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Lesson 6: Descriptive Measures of Numerical Grouped Data

## Let's Start Thinking

### Let's Start Thinking

In reality, we tend to gather huge amounts of data and then group the data in intervals or classes. The following table from Statistics Canada shows the birth weight of live births in Canada for the years 2020 to 2024. For example, in 2024 you can see that $321\, 307$ babies were born weighing between $2 500$ grams and $4 499$ grams. Statistics Canada reported the 2024 mean birth weight to be $3 287$ grams, and the 2024 median birth weight to be $3 319$ grams. With computers it is possible to enter all $351\, 878$ individual data points and use the statistics functions to determine the mean and the median. Could we determine these statistics from the values in the table?

|   | 2020 | 2021 | 2022 | 2023 | 2024 |
| --- | --- | --- | --- | --- | --- |
| Total | $372 \, 978$ | $360 \, 801$ | $370 \, 155$ | $351 \, 679$ | $351 \, 878$ |
| Birth weight, less than 500 grams | $435$ | $397$ | $388$ | $391$ | $375$ |
| Birth weight, 500 to 1499 grams | $3333$ | $3155$ | $3298$ | $3138$ | $3168$ |
| Birth weight, 1500 to 2499 grams | $21 \, 111$ | $20 \, 024$ | $20 \, 879$ | $21 \, 088$ | $21 \, 803$ |
| Birth weight, 2500 to 4499 grams | $342 \, 008$ | $332 \, 454$ | $340 \, 859$ | $320 \, 865$ | $321 \, 307$ |
| Birth weight, 4500 grams or more | $4644$ | $4681$ | $4634$ | $3951$ | $3738$ |
| Birth weight, not stated | $1447$ | $90$ | $97$ | $2246$ | $1487$ |

<small>Statistics Canada. [Table 13-10-0422-01 Live births, by birth weight](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1310042201)</small>

!!! abstract "Lesson goals"

    <!-- -->

    -   Determine descriptive measures for grouped data, including mean, median, mode, quartiles, percentiles, ranges, variance, and standard deviation.
    -   Indicate whether the descriptive measures are exact or approximate.

#### Try This

Consider the contest scores of $100$ participants as tabulated below.

| Score | Frequency |
| --- | --- |
| $70$-$79$ | $4$ |
| $80$-$89$ | $14$ |
| $90$-$99$ | $21$ |
| $100$-$109$ | $28$ |
| $110$-$119$ | $23$ |
| $120$-$129$ | $10$ |

How would you calculate the mean, median, mode, quartiles, percentiles, ranges, variance, and standard deviation? Could you get exact values, or would the values be approximations?

## Descriptive Measures of Numerical Grouped Data

### Descriptive Measures of Numerical Grouped Data

Often large quantities of data have been grouped into intervals, with the original data not available. If that is the case, only approximations of the measures of central tendency and spread can be made.

<!-- -->

-   The **mode** now focuses on the modal interval, which is defined as the interval with the highest frequency. The midpoint (known as the class mark) of that interval will be defined as the mode.
-   The **median** will now occur within an interval and can be approximated by the midpoint of the interval in which the middlemost datum occurs.
-   The **mean** will be approximated using the midpoint (the class mark) of the interval as the value of all elements in that interval.
-   The **variance** and the **standard deviation** are calculated as before, with each element in an interval taking on the value of the midpoint (the class mark) of the interval.

#### Try This Revisited

!!! info ""

    The contest scores of $100$ participants are tabulated below. Approximate the mode, median, and mean. Remember that those statistics might not be whole numbers.

    | Score | Frequency |
    | --- | --- |
    | $70$-$79$ | $4$ |
    | $80$-$89$ | $14$ |
    | $90$-$99$ | $21$ |
    | $100$-$109$ | $28$ |
    | $110$-$119$ | $23$ |
    | $120$-$129$ | $10$ |

??? success "Solution"

    It is often handy to make some preliminary calculations and to draw some graphs. We will begin by creating a frequency table.

    | Score | Frequency | Cumulative Frequency | Midpoint of Interval (or Class Mark) |
    | --- | --- | --- | --- |
    | $70$-$79$ | $4$ | $4$ | $(70+79)/2 = 74.5$ |
    | $80$-$89$ | $14$ | $14+4 = 18$ | $(80+89)/2 = 84.5$ |
    | $90$-$99$ | $21$ | $18+21 = 39$ | $(90+99)/2 = 94.5$ |
    | $100$-$109$ | $28$ | $39+28 = 67$ | $(100+109)/2 = 104.5$ |
    | $110$-$119$ | $23$ | $67+23 = 90$ | $(110+119)/2 = 114.5$ |
    | $120$-$129$ | $10$ | $90+10 = 100$ | $(120+129)/2 = 124.5$ |

    **Mean Approximation Determination**

    To approximate the mean, we will divide the sum of the product of each interval’s midpoint and frequency by the sum of all the frequencies.

    $$
    \begin{align*} \bar{X} &= \frac{4(74.5) + 14(84.5) + 21(94.5) + 28(104.5) + 23(114.5) + 10(124.5)}{100} \\ & = \frac{10270}{100} \\ &= 102.7 \end{align*}
    $$

    Therefore, the mean contest score is approximately $102.7$. We might round that to $103$.

    **Mode Approximation Determination**

    Looking at the frequency table you can see that the greatest number of data points occur in the interval $100$-$109$. This is the modal class. The midpoint of the modal class is $104.5$, so this is the approximation of the mode. Thus, the mode of the contest scores is $104.5$, perhaps rounded to $104$ or $105$.

    A frequency histogram can also be constructed and then used to approximate the mode. The tallest bar represents the interval with the greatest frequence. Thus, the modal class is $100$-$109$. The midpoint of that class is defined as the mode. Thus, the mode of the contest scores is $104.5$, perhaps rounded to $104$ or $105$.

    ![Frequency histogram with frequencies of 4, 14, 21, 28, 23, 10 across contest score ranges 70–79, 80–89, 90-99, 100–109, 109–119, 120–129.](../../../assets/cemc/linear-relations-and-analytic-geometry/bac4e87f-contest-scores.svg)

    **Median Approximation Determination**

    The median can be approximated in two ways.

    **Method 1 – Using Cumulative Frequencies**

    There are $100$ entries. Half of $100$ is $50$. Using the above frequency table, the $50$<sup>th</sup> entry is in the interval $100$ to $109$. Using the midpoint of the interval, we can approximate the median to be $104.5$. We might round to a median contest score of $104$ or $105$.

    **Method 2 – Using Cumulative Frequency Histograms and Cumulative Frequency Curves**

    Shown below is the cumulative frequency histogram.

    ![Cumulative Frequency histogram with frequencies of 4, 18, 39, 67, 90, 100 across contest score ranges 70–79, 80–89, 90-99, 100–109, 109–119, 120–129.](../../../assets/cemc/linear-relations-and-analytic-geometry/822de439-contest-scores-cumulative-frequency.svg)

    If the midpoints of each top bar of the histogram are connected with straight lines, a cumulative frequency polygon (also called an ogive) is created.

    ![Cumulative Frequency polygon that connects the midpoints of the contest scores. With frequencies of 4, 18, 39, 67, 90, 100 across score ranges 70–79, 80–89, 90-99, 100–109, 109–119, 120–129.](../../../assets/cemc/linear-relations-and-analytic-geometry/b6a9ae6e-contest-scores-cumulative-frequency-polygon.svg)

    From this graph, we can also approximate the median and the upper and lower quartiles. Since the total of the frequencies is $100$, we want the $25$<sup>th</sup> entry, the $50$<sup>th</sup> entry and the $75$<sup>th</sup> entry for the lower quartile, median, and upper quartile respectively.

    ![Cumulative Frequency polygon that connects the midpoints of the contest scores. It shows the lower quartile at frequency 25, median at frequency 50, and upper quartile at frequency 75.](../../../assets/cemc/linear-relations-and-analytic-geometry/d94a7139-contest-scores-cumulative-frequency-quartiles.svg)

    From the graph, we approximate the lower quartile to be $88$, the median to be $98$ and the upper quartile to be $108$. That would give an approximate interquartile range of $108 - 88$ or $20$ contest points.

    **Variance and Standard Deviation Calculations**

    Remember that the approximated mean was $\bar{X}=102.7$.

    | Column A:<br> Intervals of Contest Scores | Column B:<br> Frequency | Column C:<br> Interval Midpoint<br> (Class Mark) | Column D:<br> $\text{Column C} - \bar{X}$ | Column E:<br> $\text{(Column D)}^2$ | Column F:<br> Column B $\times$ Column E |
    | --- | --- | --- | --- | --- | --- |
    | $70$-$79$ | $4$ | $74.5$ | $-28.7$ | $823.69$ | $3294.76$ |
    | $80$-$89$ | $14$ | $84.5$ | $-18.2$ | $331.24$ | $4637.36$ |
    | $90$-$99$ | $21$ | $94.5$ | $-8.2$ | $67.24$ | $1412.04$ |
    | $100$-$109$ | $28$ | $104.5$ | $1.8$ | $3.24$ | $90.72$ |
    | $110$-$119$ | $23$ | $114.5$ | $11.8$ | $139.24$ | $3202.52$ |
    | $120$-$129$ | $10$ | $124.5$ | $21.8$ | $425.24$ | $4252.4$ |
    | **Sum** | $100$ |   |   |   | $16\,889.8$ |

    The variance $s^2=\dfrac{16 \, 889.8}{100-1}\approx170.6$ and the standard deviation $s\approx13.1$. This indicates a high degree of spread of the data.

    **Percentile Approximations**

    Let’s re-examine the contest data and the resulting frequency table.

    | Score | Frequency | Cumulative Frequency | Midpoint of Interval (or Class Mark) |
    | --- | --- | --- | --- |
    | $70$-$79$ | $4$ | $4$ | $74.5$ |
    | $80$-$89$ | $14$ | $18$ | $84.5$ |
    | $90$-$99$ | $21$ | $39$ | $94.5$ |
    | $100$-$109$ | $28$ | $67$ | $104.5$ |
    | $110$-$119$ | $23$ | $90$ | $114.5$ |
    | $120$-$129$ | $10$ | $100$ | $124.5$ |

    Using the cumulative frequency polygon (the ogive), percentiles, including quartiles can be approximated.

    ![Cumulative Frequency polygon that connects the midpoints of the contest scores. It shows the 20th percentile, 45th percentile, 70th percentile, and 85th percentile.](../../../assets/cemc/linear-relations-and-analytic-geometry/54006664-contest-scores-cumulative-frequency-percentiles.svg)

    From the ogive we have the following:

    <!-- -->

    -   The $20$<sup>th</sup> percentile is about $86$.
    -   The $45$<sup>th</sup> percentile is about $97$.
    -   The $70$<sup>th</sup> percentile is about $106$.
    -   The $85$<sup>th</sup> percentile is about $112$.

    So, if you scored $112$ on the contest, your score was higher than $85\%$ of the $100$ participants’ scores.

#### Example 1

The percentage of impurities found in $100$ samples of a particular compound were determined and then the results were tabulated in $7$ class intervals.

| Class Interval | Tally | Frequency | Cumulative Frequency | Midpoint<br> (Class Mark) |
| --- | --- | --- | --- | --- |
| $4.145$-$5.165$ | \|\|\|\| \|\|\|\| \|\|\|\| \| | $16$ | $16$ | $4.655$ |
| $5.165$-$6.185$ | \|\|\|\| \|\|\|\| \|\|\|\| \|\|\|\| \|\| | $22$ | $38$ | $5.675$ |
| $6.185$-$7.205$ | \|\|\|\| \|\|\|\| \|\|\|\| \|\|\| | $18$ | $56$ | $6.695$ |
| $7.205$-$8.225$ | \|\|\|\| \|\|\|\| \|\|\|\| \|\| | $16$ | $72$ | $7.715$ |
| $8.225$-$9.245$ | \|\|\|\| \|\|\|\| | $10$ | $82$ | $8.735$ |
| $9.245$-$10.265$ | \|\|\|\| \|\|\|I | $8$ | $90$ | $9.755$ |
| $10.265$-$11.285$ | \|\|\|\| \|\|\|\| | $10$ | $100$ | $10.775$ |

<!-- -->

a.  Use the information from the grouped data table to compute an approximation of the mean, median, mode, and standard deviation.

b.  Draw the frequency histogram and the frequency polygon (ogive).

c.  From the ogive estimate the lower quartile, median, and upper quartile.

d.  From the ogive estimate the $40$<sup>th</sup> percentile and the $95$<sup>th</sup> percentile.

e.  Shown below is the ungrouped data set in numerical order

    <!-- -->

    1.  $4.15$
    2.  $4.29$
    3.  $4.51$
    4.  $4.64$
    5.  $4.67$
    6.  $4.68$
    7.  $4.68$
    8.  $4.76$
    9.  $4.80$
    10. $4.83$
    11. $4.87$
    12. $4.97$
    13. $4.98$
    14. $5.03$
    15. $5.03$
    16. $5.05$
    17. $5.13$

    <!-- -->

    18. $5.23$
    19. $5.23$
    20. $5.28$
    21. $5.29$
    22. $5.31$
    23. $5.33$
    24. $5.39$
    25. $5.43$
    26. $5.46$
    27. $5.52$
    28. $5.79$
    29. $5.81$
    30. $5.84$
    31. $5.92$
    32. $6.00$
    33. $6.02$
    34. $6.13$

    <!-- -->

    35. $6.14$
    36. $6.17$
    37. $6.17$
    38. $6.23$
    39. $6.31$
    40. $6.34$
    41. $6.38$
    42. $6.42$
    43. $6.44$
    44. $6.48$
    45. $6.49$
    46. $6.53$
    47. $6.53$
    48. $6.54$
    49. $6.60$
    50. $6.68$
    51. $6.75$

    <!-- -->

    52. $6.76$
    53. $6.82$
    54. $6.84$
    55. $7.19$
    56. $7.19$
    57. $7.21$
    58. $7.24$
    59. $7.26$
    60. $7.28$
    61. $7.38$
    62. $7.41$
    63. $7.64$
    64. $7.72$
    65. $7.76$
    66. $7.78$
    67. $7.79$
    68. $7.82$

    <!-- -->

    69. $7.82$
    70. $7.92$
    71. $7.93$
    72. $7.96$
    73. $8.37$
    74. $8.38$
    75. $8.41$
    76. $8.42$
    77. $8.46$
    78. $8.50$
    79. $8.62$
    80. $8.62$
    81. $8.65$
    82. $8.83$
    83. $9.51$
    84. $9.54$

    <!-- -->

    85. $9.68$
    86. $9.71$
    87. $9.72$
    88. $9.74$
    89. $9.78$
    90. $9.81$
    91. $10.46$
    92. $10.54$
    93. $10.62$
    94. $10.62$
    95. $10.63$
    96. $10.72$
    97. $10.73$
    98. $10.82$
    99. $10.90$
    100. $11.28$

    The individual data points were entered in Excel, listed in order from smallest to largest, and the mean, median, mode, and standard deviation were calculated.

    <!-- -->

    -   Sum: $711.71$
    -   Mean: $7.1171$
    -   Standard Deviation (Sample): $1.8968045$
    -   Standard Deviation (Population): $1.8872966$
    -   Median: $6.715$
    -   Mode: $4.68$, $5.03$, $5.23$, $6.17$, $6.53$, $7.19$, $7.82$, $8.62$, $10.62$

    Note that the data is multimodal, showing quite weak modality, with no value appearing more than twice.

    The lower quartile (the $25$<sup>th</sup> percentile) is the average of the $25$<sup>th</sup> and $26$<sup>th</sup> data points, or $5.445$. The upper quartile (the $75$<sup>th</sup> percentile) is the average of the $75$<sup>th</sup> and $76$<sup>th</sup> data points or $8.415$. The $40$<sup>th</sup> percentile is the average of the $40$<sup>th</sup> and $41$<sup>st</sup> data points or $6.36$. The $95$<sup>th</sup> percentile is the average of the $95$<sup>th</sup> and $96$<sup>th</sup> data points or $10.675$.

    What discrepancies, if any, do you see between the estimates using the grouped data and the results from the ungrouped data? In what circumstances would the discrepancies be critical?

## Wrap-Up

### Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, for grouped data, we learned how to

    <!-- -->

    -   Determine approximate measures of central tendency (mean, median, and mode)
    -   Determine approximate measures of spread (also called measures of dispersion) such as variance and standard deviation.
    -   Use a cumulative frequency polygon and ogive to estimate percentiles

#### Take It With You

When huge amounts of data are collected, how is the number of classes (also called bins) determined? One rule that has been used is called the Sturges Rule or Sturges’s Rule, named after the statistician Herbert A. Sturges. He published his paper in 1926, and it was titled “The Choice of a Class Interval”. Research his rule, then determine if the intervals chosen for the grouped data for the math contest results studied earlier follow the rule.

| Score | Frequency |
| --- | --- |
| $70$-$79$ | $4$ |
| $80$-$89$ | $14$ |
| $90$-$99$ | $21$ |
| $100$-$109$ | $28$ |
| $110$-$119$ | $23$ |
| $120$-$129$ | $10$ |

Other rules for determining class intervals, such as Scott’s Rule, the Freedman-Diaconis Rule and Knuth’s Rule, exist.

## Exercises

1.  The following table represents the number of hours per day of screen time in a sample of $500$ grade nine students. All gave their answer in full hours, no fractions of an hour.

    |   |   |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- | --- | --- |
    | Time in hours | $0$ or $1$ | $2$ or $3$ | $4$ or $5$ | $6$ or $7$ | $8$ or $9$ | $10$ or $11$ | $12$ or $13$ |
    | Frequency | $64$ | $92$ | $141$ | $86$ | $71$ | $35$ | $11$ |

    <!-- -->

    a.  Construct a frequency table showing for each interval (class), the midpoint, the frequency and the cumulative frequency. Include a final column for the product of the midpoint and the frequency.
    b.  What is the mean number of screen time hours in this sample?
    c.  What is the modal interval? What does it represent?
    d.  What is the median number of screen time hours per day?
    e.  Shown below is the ogive. Use the graph to estimate the upper quartile screen time value and the lower quartile screen time value. ![](../../../assets/cemc/linear-relations-and-analytic-geometry/ac6c64ac-1e-cumulative-frequency-plot-question.svg)
    f.  Use the ogive to estimate the number of screen time hours that would be at the $90$<sup>th</sup> percentile.
    g.  Use an online platform to determine the variance and the standard deviation in the scores.

2.  The following table represents scores out of $100$ that students achieved on a contest. No one earned $100\%$.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | Mark interval | $0-19$ | $20-39$ | $40-59$ | $60-79$ | $80-99$ |
    | Number of students | $1$ | $2$ | $7$ | $23$ | $11$ |

    <!-- -->

    a.  Construct a frequency table showing the intervals, midpoint of the interval, frequency, and comulative frequency. Include a final column for the product of the midpoint and the frequency.

    b.  Use the frequency table to determine the modal interval. What would be considered to be the mode for the scores on the contest?

    c.  Use the frequency table to compute the mean and median contest scores.

    d.  Use an online platform to determine the variance and the standard deviation in the scores.

    e.  Use the frequency table to construct an ogive.

    f.  Use the ogive to estimate

        <!-- -->

        i.  the median,
        ii. the lower quartile,
        iii. the upper quartile

    g.  You were told that your score was at the $91$<sup>st</sup> percentile. Use the ogive to estimate your score.

??? success "Answers"

    1.  <!-- -->

        a.  &nbsp;

            | Interval | Midpoint | Frequency | Cumulative Frequency | Product of midpoint and frequency |
            | --- | --- | --- | --- | --- |
            | $0-1$ | $0.5$ | $64$ | $64$ | $32$ |
            | $2-3$ | $2.5$ | $92$ | $156$ | $230$ |
            | $4-5$ | $4.5$ | $141$ | $297$ | $634.5$ |
            | $6-7$ | $6.5$ | $86$ | $383$ | $559$ |
            | $8-9$ | $8.5$ | $71$ | $454$ | $603.5$ |
            | $10-11$ | $10.5$ | $35$ | $489$ | $367.5$ |
            | $12-13$ | $12.5$ | $11$ | $500$ | $137.5$ |

        b.  The mean number of screentime hours is $5$.

        c.  $4-5$ hours is the modal interval. A screentime of $4$ or $5$ hours would represent the mode.

        d.  The median is $4.5$.

        e.  The lower quartile is $2$ hours and the upper quartile is $6$ hours. ![](../../../assets/cemc/linear-relations-and-analytic-geometry/67a203e7-1e-cumulative-frequency-plot-solution.svg)

        f.  The $90$<sup>th</sup> percentile is $8$ hours.

        g.  The variance is $9.2962$ and the standard deviation is $3.049$.

    2.  <!-- -->

        a.  &nbsp;

            | Class | Midpoint | Frequency | Cumulative Frequency | Product of Midpoint and Frequency |
            | --- | --- | --- | --- | --- |
            | $0-19$ | $9.5$ | $1$ | $1$ | $9.5$ |
            | $20-39$ | $29.5$ | $2$ | $3$ | $59$ |
            | $40-59$ | $49.5$ | $7$ | $10$ | $346.5$ |
            | $60-79$ | $69.5$ | $23$ | $33$ | $1598.5$ |
            | $80-99$ | $89.5$ | $11$ | $44$ | $984.5$ |

        b.  The modal interval is $60-79$ and the mode is $69.5$.

        c.  The mean score is $68$ and the median is $69.5$.

        d.  The variance is $323.679$ and the standard deviation is $17.991$.

        e.  ![](../../../assets/cemc/linear-relations-and-analytic-geometry/3db7d60f-2s-cumulative-frequency-plot-solution.svg)

        f.  Answers will vary.

            <!-- -->

            i.  Median score is $60$.
            ii. Lower quartile score is $50$
            iii. Upper quartile score is $71$.

        g.  The estimated mark is $82$.

??? success "Solutions"

    1.  <!-- -->

        a.  &nbsp;

            | Interval | Midpoint | Frequency | Cumulative Frequency | Product of midpoint and frequency |
            | --- | --- | --- | --- | --- |
            | $0-1$ | $0.5$ | $64$ | $64$ | $0.5\times 64 = 32$ |
            | $2-3$ | $2.5$ | $92$ | $156$ | $2.5\times 92 = 230$ |
            | $4-5$ | $4.5$ | $141$ | $297$ | $4.5\times 141 = 634.5$ |
            | $6-7$ | $6.5$ | $86$ | $383$ | $6.5\times 86 = 559$ |
            | $8-9$ | $8.5$ | $71$ | $454$ | $8.5\times 71 = 603.5$ |
            | $10-11$ | $10.5$ | $35$ | $489$ | $10.5\times 35 = 367.5$ |
            | $12-13$ | $12.5$ | $11$ | $500$ | $12.5\times 11 = 137.5$ |
            |   |   | sum = $500$ |   | sum = $2564$ |

        b.  Mean $= \frac{2564}{500} = 5.128$. Therefore, the mean number of screentime hours is $5$.

        c.  $4-5$ hours is the modal interval since is has the highest frequency. A screentime of $4$ or $5$ hours would represent the mode.

        d.  $\frac{500}{2} = 250$. The $250$<sup>th</sup> entry would appear in the $3.5-5.5$ interval. Therefore the median is $4.5$.

        e.  The lower quartile is $2$ hours and the upper quartile is $6$ hours.\
            ![](../../../assets/cemc/linear-relations-and-analytic-geometry/67a203e7-1e-cumulative-frequency-plot-solution.svg)

        f.  The $90$<sup>th</sup> percentile is $8$ hours.

        g.  The variance is $9.2962$ and the standard deviation is $3.049$.

    2.  <!-- -->

        a.  To construct the frequency table, find the midpoint by averaging the upper and lower limits of each class (interval). Then find the cumulative frequency and finally determine their product.

            | Class | Lower | Upper | Midpoint | Frequency | Cumulative Frequency | Product of Midpoint and Frequency |
            | --- | --- | --- | --- | --- | --- | --- |
            | $0-19$ | $0$ | $19$ | $\frac{(0+19)}{2} = 9.5$ | $1$ | $1$ | $9.5\times 1=9.5$ |
            | $20-39$ | $20$ | $39$ | $\frac{(20+39)}{2} = 29.5$ | $2$ | $2 + 1 = 3$ | $29.5 \times 2 = 59$ |
            | $40-59$ | $40$ | $59$ | $\frac{(40+59)}{2} = 49.5$ | $7$ | $3 + 7 = 10$ | $49.5\times 7 = 346.5$ |
            | $60-79$ | $60$ | $69$ | $\frac{(60+79)}{2} = 69.5$ | $23$ | $10+23 = 33$ | $69.5\times 23 = 1598.5$ |
            | $80-99$ | $80$ | $99$ | $\frac{(80+99)}{2} = 89.5$ | $11$ | $33+11=44$ | $89.5\times 11=984.5$ |
            |   |   |   |   | sum = $44$ |   | sum = $2998$ |

        b.  The modal interval is $60-79$. We would say the mode is $69.5$.

        c.  Mean score $=\frac{2998}{44} \doteq 68$. If the scores are listed from highest to lowest, the median score would be around the $22$<sup>nd</sup> score. That would be in the $60-79$ class. We would say the median is $69.5$.

        d.  The variance is $323.679$ and the standard deviation is $17.991$.

        e.  ![](../../../assets/cemc/linear-relations-and-analytic-geometry/3db7d60f-2s-cumulative-frequency-plot-solution.svg)

        f.  Answers will vary.

            <!-- -->

            i.  Median score at $\frac{1}{2}\times 44 = 22$, corresponding to a score of $60$. Note that the median score is much lower using this method as opposted to using the class mark (midpoint) of the $60-79$ interval.
            ii. Lower quartile score at $\frac{1}{4}\times 44 = 22$, corresponding to a score of $50$.
            iii. Upper quartile score at $\frac{3}{4}\times 44 = 33$, corresponding to a score of 71.

        g.  $0.91\times 44 = 40.04$, so your score is about the $40$<sup>th</sup> highest. Looking at the ogive, the estimated mark is $82$.
