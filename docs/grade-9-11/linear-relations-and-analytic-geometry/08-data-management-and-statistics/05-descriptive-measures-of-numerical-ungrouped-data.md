---
title: "Lesson 5: Descriptive Measures of Numerical Ungrouped Data"
source: "https://courseware.cemc.uwaterloo.ca/42/144/assignments/1300"
course: "Linear Relations, Analytic Geometry, and Statistics"
---

# Lesson 5: Descriptive Measures of Numerical Ungrouped Data

## Let's Start Thinking

### Let's Start Thinking

Lots of data is collected in our society. Schools collect assessment data, sports teams collect individual and team data, designers and people working in marketing look at our preferences to create their products. The type of data collected could be put into one of two general categories – quantitative data or qualitative data. Quantitative data is number based, like marks on tests in school, height, etc. Qualitative data is interpretation based. Examples might be favourite colour, rating a restaurant on a scale of 1 to 5, etc. The statistics we use to interpret the collected data depends on the type of data that is being analyzed.

When working with most sets of numerical data (**data sets**), there is a tendency for the observed values to group themselves about some interior value. Some central value seems to be characteristic of the data. This is known as **central tendency**. The **measures of central tendency** we will consider are the **mean**, the **median**, and the **mode**. For sets of numerical data, this is only part of the discussion. Of equal importance is the amount of spread or dispersion among the values of the data points. The statistics that are used to describe this characteristic of a data set are called **measures of spread** or **measures of dispersion**. We will consider the **range**, and **introduce variance**, and **standard deviation**. We will summarize the introduced statistics with **The Five Number Summary** (**minimum**, **lower quartile**, **median**, **upper quartile**, and **maximum**) and draw the corresponding **box and whisker plot**. The **interquartile range** will also be determined.

!!! abstract "Lesson goals"

    <!-- -->

    -   Examine, calculate, and interpret measures of central tendency (mean, median, and mode) for ungrouped data, using technology as appropriate.
    -   Examine, calculate, and interpret measures of spread (range, variance, and standard deviation) for ungrouped data, using technology as appropriate.
    -   Examine, calculate, and interpret the lower quartile, the 2nd quartile (median), the upper quartile, and the interquartile range, and illustrate these quantities along with the minimum, and maximum on a box and whisker plot.
    -   Examine the meaning of the term percentile, understanding that quartiles are specific percentiles.

#### Try This

In one school, a math class is taught in a hybrid fashion with some students attending class remotely, and some attending in person. The results on their statistics test for a sample of fifteen students from each group are given below. Did the online students or the in-person students do better on the unit test? What criteria did you use to make your decision?

<!-- -->

-   Online sample marks (%): $73$, $74$, $92$, $97$, $100$, $72$, $74$, $85$, $76$, $94$, $89$, $73$, $76$, $74$, and $99$
-   In-person sample marks (%): $100$, $100$, $66$, $75$, $76$, $69$, $95$, $92$, $71$, $70$, $80$, $80$, $80$, $65$ and $69$

## Measures of Central Tendency

### Measures of Central Tendency

#### The Mean (symbol $\bar{x}$)

!!! info ""

    The mean (or more formally, the **arithmetic mean**) of a set of sample data (the data set) is calculated by dividing the sum of the individual values in the set (the data points) by the number of data points in the set.

    If $x_i$ represents the value of each data point and there are $n$ data points, then

    $$
    \bar{x} = \frac{x_1+x_2+x_3+\cdots+x_n}{n}
    $$

    The value of the mean does not need to be an element of the data set.

For the sample of the fifteen online students with the test result percentages $73$, $74$, $92$, $97$, $100$, $72$, $74$, $85$, $76$, $94$, $89$, $73$, $76$, $74$, and $99$, the mean is calculated as follows:

$$
\bar{x} = \frac{73+74+92+97+100+72+74+85+76+94+89+73+76+74+99}{15}=83.2
$$

For the sample of the fifteen in-person students with the test result percentages $100$, $100$, $66$, $75$, $76$, $69$, $95$, $92$, $71$, $70$, $80$, $80$, $80$, $65$ and $69$, the mean is calculated as follows:

$$
\bar{x} = \frac{100+100+66+75+76+69+95+92+71+70+80+80+80+65+69}{15}=79.2
$$

*When considering the mean, it appears that the online students did better than the in-person students. Is that true?*

The mean can be thought of as the centre of gravity. Consider the mean of the numbers $1, 1, 7, 8$. The mean is $\dfrac{1+1+7+8}{4}=4.25$.

![A simple lever labelled from 0 to 8. A one pound weight is on 7, another one pound weight on 8, and two pounds on 1. The triangle balancing the lever is located at 4.25.](../../../assets/cemc/linear-relations-and-analytic-geometry/0c6eef9a-centre-gravity-weights.svg)

You might be wondering why we are not calling the arithmetic mean the average. The word average is used in many different contexts in the English language, while the meaning of arithmetic mean is precise.

#### The Median

!!! info ""

    The median of a data set is a number such that half the observations are less than that number and half the observations are greater than that number. That is, the median divides an ordered set (listed from smallest to largest) of data points into a lower and an upper half.

<!-- -->

-   What if you have an odd number of data points?\
    Consider an example with three data points: $5 \qquad 8 \qquad 14$\
    The second entry is in the middle. Therefore, the median is $8$.
-   What if you have an even number of data points?\
    Consider an example with four data points: $5 \qquad 8 \qquad 11 \qquad 14$\
    The second and third entries are in the middle. To find the median, determine the mean of those two numbers: $\dfrac{8+11}{2}=9.5$. The median is $9.5$. Notice that the median does not need to be an element of the data set.

Consider the following list of 11 data points that have already been put into increasing order:

$$
1\quad 1 \quad 2 \quad 3 \quad 3 \quad \mathbf{7} \quad 12 \quad 15 \quad 19 \quad 19 \quad 20
$$

Since the number of entries is odd, there will be one middle value. We will count six from the top (right) **or** six from the bottom (left) to determine the median. The median is $7$.

Consider the following list of 10 data points that have already been put into increasing order.

$$
2 \quad 2 \quad 2 \quad 3 \quad \mathbf{6} \quad \mathbf{10} \quad 14 \quad 18 \quad 21 \quad 22
$$

Since the number of entries is even, there will be two middle values. We will count five from the top (right) **and** five from the bottom (left) to find the two middle values, and then find the mean of those two entries. This results in finding $\dfrac{6+10}{2}=8$. Therefore, the median is $8$.

#### Example 1

!!! info ""

    Determine the median mark

    <!-- -->

    a.  for the sample of the fifteen online students with the test result percentages

        $$
        73, 74, 92, 97, 100, 72, 74, 85, 76, 94, 89, 73, 76, 74, 99
        $$

    b.  for the sample of the fifteen in-person students with the test result percentages

        $$
        100, 100, 66, 75, 76, 69, 92, 95, 71, 70, 80, 80, 80, 65, 69
        $$

##### Solution Part A

Online student marks in order are $72$, $73$, $73$, $74$, $74$, $74$, $76$, $76$, $85$, $89$, $92$, $94$, $97$, $99$, and $100$. There are $15$ observations, an odd number. Therefore, we will count to the eighth entry from the top or the bottom. The median would be $76$ with seven entries below and seven entries above. The fact that there are two test results of $76\%$ does not affect the median.

##### Solution Part B

In-person student marks in order are $65$, $66$, $69$, $69$, $70$, $71$, $75$, $76$, $80$, $80$, $80$, $92$, $95$, $100$, and $100$. The median would be $76$ with seven entries below and seven entries above.

*Did the two groups do equally well since they had the same median?*

#### The Mode

!!! info ""

    The entry that occurs most frequently is the mode. Data sets can have no mode, one mode or more than one mode.

For example, the online class had test result percentages of

$$
72, 73, 73, 74, 74, 74, 76, 76, 85, 89, 92, 94, 97, 99, 100
$$

The mode is $74$, as it occurs three times, more frequently than any other mark.

For the in-person class the test result percentages are

$$
65, 66, 69, 69, 70, 71, 75, 76, 80, 80, 80, 92, 95, 100, 100
$$

The mode is $80$, as it occurs more often than any other mark.

*Using this measure of central tendency, can you conclude that the in-person class did better on the test than the online class?*

#### Example 2

!!! info ""

    During a fishing derby 50 fishermen reported their total catch numbers. Results are shown in the following table. For example, ten fishermen caught a total of 2 fish during the derby.

    |   |   |   |   |   |   |
    | --- | --- | --- | --- | --- | --- |
    | Number of Fish Caught | $0$ | $1$ | $2$ | $3$ | $4$ |
    | Frequency of the reported number of fish caught | $18$ | $13$ | $10$ | $5$ | $4$ |

    Which catch number is the mode?

??? success "Solution"

    More fishermen recorded a catch of $0$ than any other catch number. Therefore, the mode is $0$.

#### Example 3

!!! info ""

    The bar graph indicates the number of pets in 45 families. Which number of pets is the mode?

    ![bar graph showing 6 families have 1 pet, 10 families have 2 pets, 22 families have 3 pets, 4 families have 4 pets, 2 family have 5 pets, and 0 families have 6 pets.](../../../assets/cemc/linear-relations-and-analytic-geometry/0fe2e765-bar-graph-pets.svg)

??? success "Solution"

    Three pets was the most frequent response, so the mode is $3$.

#### Example 4

Descriptive data can also be said to have a mode. It would refer to the response given most frequently.

!!! info ""

    Each individual in a group of 20 people indicated their favourite colour. A bar graph was drawn showing the results. Which colour represents the mode?

    ![A bar graph showing 2 votes for red, 6 votes for blue, 1 vote for green, 3 votes for yellow, 5 votes for orange, and 3 votes for pink.](../../../assets/cemc/linear-relations-and-analytic-geometry/21d11a75-the-mode-favourite-colour.svg)

??? success "Solution"

    The colour selected most frequently is blue. Therefore, the colour blue represents the mode.

#### Example 5

!!! info ""

    In a survey, students were asked to select their level of agreement to the following statement.

    *"There should be no formal exams in secondary school."*

    <!-- -->

    -   Strongly agree
    -   Agree
    -   Somewhat agree
    -   Somewhat disagree
    -   Disagree
    -   Strongly disagree

    The results were as follows:

    |   |   |
    | --- | --- |
    | Strongly agree | $20$ |
    | Agree | $35$ |
    | Somewhat agree | $15$ |
    | Somewhat disagree | $5$ |
    | Disagree | $35$ |
    | Strongly disagree | $10$ |

    What response represents the mode?

??? success "Solution"

    There is a tie with $35$ respondents choosing “agree” and $35$ choosing “disagree”. So, which response represents the mode, agree or disagree? Graphically, modality describes the number of peaks in a dataset. Up to this point we have considered unimodal distributions, where there is one distinct peak. Distributions can also be uniform (no mode), bimodal (two modes), or multimodal (several modes).

    ![A bar graph showing 10 votes strongly disagree, 35 votes disagree, 5 votes somewhat disagree, 15 votes somewhat agree, 35 votes agree, and 20 votes strongly agree.](../../../assets/cemc/linear-relations-and-analytic-geometry/cf9c9e98-bar-graph-bimodal.svg)

    In this example the data is bimodal, with equal high frequencies for *disagree* and *agree*.

    For qualitative data, like the favourite colour example, or the opinion survey, the mode is the most appropriate statistic to use. Can you think of other examples where the mode is the best statistic to use?

#### Effects of Outliers

!!! info ""

    An **outlier** is an element of the data set that is significantly different from the rest of the data points.

Consider the online student marks $72$, $73$, $73$, $74$, $74$, $74$, $76$, $76$, $85$, $89$, $92$, $94$, $97$, $99$, and $100$, where the median was $76$, the mean was $83.2$, and the mode was $74$. How would the mean, median, and mode be affected if the person’s mark of $72$ had been incorrectly recorded and the actual mark was $27$?

$$
27, 73, 73, 74, 74, 74, \mathbf{76}, 76, 85, 89, 92, 94, 97, 99, 100
$$

The median is still $76$, the mode is still $74$, but the mean is now lower at $80.2$. The mark of $27$ is significantly different from the other observations. It is an outlier. Notice that the median and mode are resistant to outliers, whereas the mean is not. When there is a significant number of outliers, we can rely more on the median and the mode than the mean for an unbiased representation of the data set. Also, if the difference between the median and the mean is large, outliers are indicated.

## Measures of Spread

### Measures of Spread

**Measures of spread** are also called **measures of dispersion**. These statistical measures indicate the amount of variation or scatter among the observed values. **Range** is one example of a measure of spread. It is quick to calculate. Another measure is **standard deviation**. It is the most widely used measure of spread. However, it is quite time-consuming to calculate by hand. More frequently, spreadsheets and computer programs are used to perform the calculations.

#### The Range

!!! info ""

    The range is the difference between the largest and smallest values in a data set.

For the sample of the fifteen online students with marks

$$
72, 73, 73, 74, 74, 74, 76, 76, 85, 89, 92, 94, 97, 99, 100
$$

the highest mark is $100$ and the lowest mark is $72$. Therefore, the range is $100-72=28$.

For the sample of the fifteen in-person students with marks

$$
65, 66, 69, 69, 70, 71, 75, 76, 80, 80, 80, 92, 95, 100, 100
$$

the highest mark is $100$ and the lowest mark is $65$. Therefore, the range is $100-65=35$.

*Using this measure of spread, can you conclude that the online class did better on the test than the in-person class?*

Reconsider the on-line student marks where the lowest entry was $27$ not $72$.

$$
27, 73, 73, 74, 74, 74, 76, 76, 85, 89, 92, 94, 97, 99, 100
$$

The range would be $100 - 27$ or $73$. The outlier drastically affects the range.

In general, range is not resistant to outliers.

#### Variance and Standard Deviation

The symbols used depend on whether you are referring to the population variance ($\sigma^2$) and the standard deviation ($\sigma$), or the sample variance ($s^2$) and the standard deviation ($s$).

Regardless, these two measures of dispersion involve considering how far each observed value in the data set is from the mean. If in Data Set A the variance (and the standard deviation) is greater than for Data Set B, then the data is more spread out in Data Set A.

The formula for the sample variance is

$$
s^2 = \frac{1}{n-1}\sum\limits_{i = 1}^n {\left( {x_i - \bar x} \right)^2 }
$$

The standard deviation is the positive square root of the variance, so

$$
s = \sqrt{s^2}
$$

The standard deviation is the most widely used measure of the spread in data.

For the sample of the fifteen online students with marks $72$, $73$, $73$, $74$, $74$, $74$, $76$, $76$, $85$, $89$, $92$, $94$, $97$, $99$, and $100$, the standard deviation is $10.838$.

For the sample of the fifteen in-person students with marks $65, 66, 69, 69, 70, 71, 75, 76, 80, 80, 80, 92, 95, 100, 100$, the standard deviation is $12.058$.

The lower standard deviation for the online students’ marks indicates the marks tend to be closer to the mean, or less spread out. *Can you conclude that the online students did better than the in-person students?*

It can be quite tedious to perform all the steps to calculate the variance and the standard deviation manually, especially if there are many data points. As a result, most scientific calculators will have a key that will calculate variance and standard deviation for you. You can also use spreadsheets or online standard deviation and variance calculators.

For the marks of the 15 online students, we will use widely available online tools to calculate the standard deviation.

##### Application 1: Standard Deviation Calculators

![Screenshot of using an online calculator for the standard deviation calculation. The result is 10.837764661458](../../../assets/cemc/linear-relations-and-analytic-geometry/73623794-sd-calculator-online.png)

##### Application 2: Spreadsheet software (e.g., Excel)

![A screenshot of calculating the standard deviation in Excel. Each number is in it's own cell from A1 to A15 and the formula used is =STDEV.S(A1:A15)](../../../assets/cemc/linear-relations-and-analytic-geometry/91b27899-sd-calculation-excel.png)

##### Application 3: Online Mathematics Tools (e.g., GeoGebra or Desmos)

**GeoGebra**

![A screenshot of GeoGebra calculating the standard deviation. The answer is approximately 10.83776466146.](../../../assets/cemc/linear-relations-and-analytic-geometry/a0dffe48-sd-calculator-ggb.png)

**Desmos**

![A screenshot of Desmos calculating the standard deviation. The answer given is 10.8377646615.](../../../assets/cemc/linear-relations-and-analytic-geometry/de892ada-sd-calculator-desmos.png)

##### Optional Dive Deeper

Read the following section to find out how to calculate the standard deviation by hand. The formula for variance looks very complicated, but if you do one step at a time the arithmetic is very straight forward. The steps involved will be illustrated using the online student test marks.

| Marks<br> $X_i$ | Difference from the Mean<br> (Mean Deviations)<br> $X_i - \bar{X}$ | Square of the Differences from the Mean<br> (Mean Deviations squared)<br> $(X_i - \bar{X})^2$ |
| --- | --- | --- |
| $X_1 = 72$ | $72 - 83.2 = -11.2$ | $(-11.2)^2 = 125.44$ |
| $X_2 = 73$ | $73 - 83.2 = -10.2$ | $(-10.2)^2 = 104.04$ |
| $X_3 = 73$ | $73 - 83.2 = -10.2$ | $(-10.2)^2 = 104.04$ |
| $X_4 = 74$ | $74 - 83.2 = -9.2$ | $(-9.2)^2 = 84.64$ |
| $X_5 = 74$ | $74 - 83.2 = -9.2$ | $(-9.2)^2 = 84.64$ |
| $X_6 = 74$ | $74 - 83.2 = -9.2$ | $(-9.2)^2 = 84.64$ |
| $X_7 = 76$ | $76 - 83.2 = -7.2$ | $(-7.2)^2 = 51.84$ |
| $X_8 = 76$ | $76 - 83.2 = -7.2$ | $(-7.2)^2 = 51.84$ |
| $X_9 = 85$ | $85 - 83.2 = 1.8$ | $(1.8)^2 = 3.24$ |
| $X_{10} = 89$ | $89 - 83.2 = 5.8$ | $(5.8)^2 = 33.64$ |
| $X_{11} = 92$ | $92 - 83.2 = 8.8$ | $(8.8)^2 = 77.44$ |
| $X_{12} = 94$ | $94 - 83.2 = 10.8$ | $(10.8)^2 = 116.64$ |
| $X_{13} = 97$ | $97 - 83.2 = 13.8$ | $(13.8)^2 = 190.44$ |
| $X_{14} = 99$ | $99 - 83.2 = 15.8$ | $(15.8)^2 = 249.64$ |
| $X_{15} = 100$ | $100 - 83.2 = 16.8$ | $(16.8)^2 = 282.24$ |
| Sum of marks: $1248$ |   | Sum of squares: $1644.4$ |

Note: $\bar{X} = \dfrac{1248}{15} = 83.2$

For the online students, the variance is $s^2=\dfrac{1644.4}{15-1}\approx117.457$ and the standard deviation is $s\approx\sqrt{117.457}\approx 10.838$.

#### Check Your Understanding 1

Try determining the standard deviation for the marks of the 15 in-person students.

**Solution:**

| Marks<br> $X_i$ | Difference from the Mean<br> (Mean Deviations)<br> $X_i - \bar{X}$ | Square of the Differences from the Mean<br> (Mean Deviations squared)<br> $(X_i - \bar{X})^2$ |
| --- | --- | --- |
| $65$ | $65 - 79.2 = -14.2$ | $(-14.2)^2 = 201.64$ |
| $66$ | $66 - 79.2 = -13.2$ | $(-13.2)^2 = 174.24$ |
| $69$ | $69 - 79.2 = -10.2$ | $(-10.2)^2 = 104.04$ |
| $69$ | $69 - 79.2 = -10.2$ | $(-10.2)^2 = 104.04$ |
| $70$ | $70 - 79.2 = -9.2$ | $(-9.2)^2 = 84.64$ |
| $71$ | $71 - 79.2 = -8.2$ | $(-8.2)^2 = 67.24$ |
| $75$ | $75 - 79.2 = -4.2$ | $(-4.2)^2 = 17.64$ |
| $76$ | $76 - 79.2 = -3.2$ | $(-3.2)^2 = 10.24$ |
| $80$ | $80 - 79.2 = 0.8$ | $(0.8)^2 = 0.64$ |
| $80$ | $80 - 79.2 = 0.8$ | $(0.8)^2 = 0.64$ |
| $80$ | $80 - 79.2 = 0.8$ | $(0.8)^2 = 0.64$ |
| $92$ | $92 - 79.2 = 12.8$ | $(12.8)^2 = 163.84$ |
| $95$ | $95 - 79.2 = 15.8$ | $(15.8)^2 = 249.64$ |
| $100$ | $100 - 79.2 = 20.8$ | $(20.8)^2 = 432.64$ |
| $100$ | $100 - 79.2 = 20.8$ | $(20.8)^2 = 432.64$ |
| Sum of marks: $1188$ |   | Sum of squares: $2044.4$ |

Note: $\bar{X} = \dfrac{1188}{15} = 79.2$.

For the in-person students, the variance is $s^2=\dfrac{2044.4}{15-1}\approx 146.029$ and the standard deviation is $s \approx \sqrt{146.029} \approx 12.084$.

## The Five Number Summary and Box and Whisker Plots

### The Five Number Summary and Box and Whisker Plots

The Five Number Summary consists of the minimum data point, the lower quartile (Q1), the median (the second quartile Q2), the upper quartile (Q3) and the maximum data point.

Recall that the median of a data set is the number that divides an ordered set of data in half (i.e., $50\%$ of the data points are above the value and half (i.e., $50\%$) are below that value). The definition needs to be more precise to distinguish between the cases where the number of data points is odd or even.

The lower or first quartile (Q1) and upper or third quartile (Q3) are like the median, except they are the observations lying one-quarter of the way along, counting respectively from the bottom and top of the ordered data set. The lower quartile is the median of the lower half, and the upper quartile is the median of the upper half. Note that the median is NOT included as part of the lower or upper halves. As with the median, calculations with an even or odd number of observations needs to be distinguished. You can also think of the lower quartile as the number that divides an ordered data set such that $\frac{1}{4}$ (i.e., $25\%$) of the data points are below that value and $\frac{3}{4}$ (i.e., $75\%$) of the data points are above that value. Similarly, the upper quartile can be thought of as the number that divides an ordered data set such a way that $\frac{3}{4}$ (i.e., $75\%$) of the data points are below that value and $\frac{1}{4}$ (i.e., $25\%$) of the data points are above that value.

The interquartile range is defined as the difference between the upper quartile and the lower quartile (i.e., Q3-Q1).

The final two numbers in the Five Number Summary are the values of the minimum (smallest) data point and the maximum (largest) data point.

The range, as studied previously, is the difference between the values of the maximum and the minimum data points.

#### Example 6

!!! info ""

    Considering the data set $5, 9, 12, 17, 27, 32, 36, 37, 51, 53$, determine the

    <!-- -->

    a.  Median
    b.  Lower quartile
    c.  Upper quartile
    d.  Interquartile range
    e.  Minimum and maximum
    f.  Range

<!-- -->

a.  The median, Q2, will be $\dfrac{27+32}{2} = 29.5$.
b.  The lower quartile, Q1, is the median of the lower half of the data set, which is $12$.
c.  The upper quartile, Q3, is the median of the upper half of the data set, which is $37$.
d.  The interquartile range is $37-12 = 25$.
e.  The minimum is $5$ and the maximum is $53$.
f.  The range is $53-5 = 48$.

All values are summarized on the diagram below.

![The Five Number Summary labelled on a diagram with the numbers 5, 9, 12, 17, 27, 32, 36, 37, 51, 53](../../../assets/cemc/linear-relations-and-analytic-geometry/f543a6d6-five-num-summary.svg)

Thus, the five number summary in order from smallest to largest are Minimum → Lower Quartile (Q1) → Median (Q2) → Upper Quartile (Q3) → Maximum or $5$, $12$, $29.5$, $37$, and $53$.

#### Box and Whisker Plots

The values from the five number summary information can be illustrated on what is known as a box and whisker plot. Shown below is the general form of a box and whisker plot. Notice it has the five number summary values and a scaled number line.

![A box and whisker plot, the box spans from Q1 to Q3 with a vertical line at the median of the box (Q2). Whiskers are horizontal lines that extend from the sides of the box to the Min and Max values outside the box.](../../../assets/cemc/linear-relations-and-analytic-geometry/7701fd30-box-whisker-plot.svg)

We will draw the box and whisker plot for the data set analyzed above.

$$
5, 9, 12, 17, 27, 32, 36, 37, 51, 53
$$

To draw the box and whisker plot, a horizontal number line must be created that has values that extend at least from the minimum to the maximum data point. For this data set, a number line from $0$ to $55$ would satisfy that requirement. The values of Q1, Q2 and Q3 will be between $0$ and $55$.

To form the box above the number line, draw a rectangular shape with vertical segments at Q1, Q2 and Q3. Complete the box by drawing the two horizontal line segments.

To draw the whiskers, draw short vertical lines above the minimum value in the set, in this case $5$, and above the maximum value in the set, in this case $53$. Connect the centre of those short vertical lines to the box.

![A set of numbers 5, 9, 12, 17, 27, 32, 36, 37, 51, 53 with 12 and 37 circled. Below is a box and whisker plot with this data. The left whisker extends from 5 to 12, the box extends from 12 to 37 with a vertical line at 29.5. The right whisker extends from 37 to 53.](../../../assets/cemc/linear-relations-and-analytic-geometry/6d0a42cd-box-whisker-plot-with-data.svg)

#### Example with an odd number of data points

Consider as an example finding the upper and lower quartiles, the interquartile range and the median in the following data set with 11 data points.

$$
1 \quad 1 \quad 2 \quad 3 \quad 3 \quad 8 \quad 12 \quad 14 \quad 19 \quad 19 \quad 20
$$

There is an odd number of data points in the data set. The median will be the sixth number from the top or from the bottom or $8$.

$$
1 \quad 1 \quad 2 \quad 3 \quad 3 \quad {\mathbf{8}} \quad 12 \quad 14 \quad 19 \quad 19 \quad 20
$$

The lower quartile will be the median of the lower half of the data set. There are five data points in the lower half, so the median will be the third number from the bottom or the top of the lower half. The median of the lower half is $2$, so the lower quartile is $2$.

$$
\boxed{1 \quad 1 \quad {\mathbf{2}} \quad 3 \quad 3 \enspace } \enspace {\mathbf{8}} \quad 12 \quad 14 \quad 19 \quad 19 \quad 20
$$

The upper quartile will be the median of the upper half of the data set. There are five data points in the upper half, so the median will be the third number from the bottom or the top of the upper half. The median of the upper half is $19$ so the upper quartile is $19$.

$$
1 \quad 1 \quad \mathbf{2} \quad 3 \quad 3 \quad {\mathbf{8}} \enspace \boxed{ \enspace 12 \quad 14 {\mathbf{\quad 19}} \quad 19 \quad 20 \enspace}
$$

The interquartile range is $19-2 = 17$.

The Five Number Summary values are illustrated on the box and whisker plot shown below.

<!-- -->

-   Minimum: $1$
-   Lower quartile: $2$
-   Median: $8$
-   Upper quartile: $19$
-   Maximum: $20$

![Box and whisker plot, with minimum 1, lower quartile 2, median 8, upper quartile 19, and maximum 20.](../../../assets/cemc/linear-relations-and-analytic-geometry/ad616abb-box-whisker-plot-data-iqr.svg)

#### Example with an even number of data points

Consider as an example finding the upper and lower quartiles, the interquartile range and the median in the following data set with 12 data points.

$$
2 \quad 5 \quad 5 \quad 6 \quad 7 \quad 10 \quad 15 \quad 21 \quad 21 \quad 23 \quad 23 \quad 25
$$

There is an even number of elements in the data set. The median will be the mean of the sixth and seventh numbers in the data set The median is $\dfrac{10+15}{2}$ or $12.5$.

$$
2 \quad 5 \quad 5 \quad 6 \quad 7 \quad{\underbrace{\mathbf{ 10 \quad 15}}_{\Large 12.5}} \quad 21 \quad 21 \quad 23 \quad 23 \quad 25
$$

The lower quartile will be the median of the lower half of the data set. There are six data points in the lower half, so the median will be the mean of third number from the bottom and the top of the lower half. The median of the lower half is $\dfrac{5+6}{2}$ or $5.5$, so the lower quartile is $5.5$.

$$
\boxed{2 \quad 5 \quad {\underbrace{\mathbf{5 \quad 6}}_{{\Large 5.5}}} \quad 7 \quad \mathbf{10} \enspace} \enspace \mathbf{15} \quad 21 \quad 21 \quad 23 \quad 23 \quad 25
$$

The upper quartile will be the median of the upper half of the data set. There are six data points in the upper half, so the median will be the mean of third number from the bottom and the top of the upper half. The median of the upper half is $\dfrac{21+23}{2}$ or $22$, so the upper quartile is $22$.

$$
2 \quad 5 \quad \mathbf{5 \quad 6} \quad 7 \quad \mathbf{10} \enspace \boxed{ \enspace \mathbf{15} \quad 21 \quad {\underbrace{\mathbf{21 \quad 23}}_{{\Large 22}}} \quad 23 \quad 25 \enspace}
$$

The interquartile range is $22-5.5 = 16.5$.

The Five Number Summary values are illustrated on the box and whisker plot shown below.

<!-- -->

-   Minimum: $2$
-   Lower quartile: $5.5$
-   Median: $12.5$
-   Upper quartile: $22$
-   Maximum: $25$

![Box and whisker plot, with minimum 2, lower quartile 5.5, median 12.5, upper quartile 22, and maximum 25.](../../../assets/cemc/linear-relations-and-analytic-geometry/c4a19601-box-whisker-plot-data-iqr-2.svg)

#### Example 7

!!! info ""

    Determine the lower quartile, median, upper quartile and interquartile range

    <!-- -->

    a.  for the sample of the fifteen online students with the test result percentages

        $$
        72, 73, 73, 74, 74, 74, 76, 76, 85, 89, 92, 94, 97, 99, 100
        $$

        and draw the corresponding box and whisker plot.

    b.  for the sample of the fifteen in-person students with the test result percentages

        $$
        65, 66, 69, 69, 70, 71, 75, 76, 80, 80, 80, 92, 95, 100, 100
        $$

        and draw the corresponding box and whisker plot.

##### Solution – Part a

Once listed in order, the median is seen to be $76$, the lower quartile is $74$ and the upper quartile is $94$. The interquartile range is $94-74$, or $20$.

$$
72, 73, 73, \mathbf{74}, 74, 74, 76, \mathbf{76}, 85, 89, 92, \mathbf{94}, 97, 99, 100
$$

![Box and whisker plot, with minimum 72, lower quartile 74, median 76, upper quartile 94, and maximum 100.](../../../assets/cemc/linear-relations-and-analytic-geometry/c912fa78-box-whisker-plot-ex1.svg)

##### Solution – Part b

Once listed in order, the median is seen to be $76$, the lower quartile is $69$ and the upper quartile is $92$. The interquartile range is $92-69$, or $23$.

$$
65, 66, 69, \mathbf{69}, 70, 71, 75, \mathbf{76}, 80, 80, 80, \mathbf{92}, 95, 100, 100
$$

![Box and whisker plot, with minimum 65, lower quartile 69, median 76, upper quartile 92, and maximum 100.](../../../assets/cemc/linear-relations-and-analytic-geometry/bb710954-box-whisker-plot-ex1b.svg)

#### Example 8

!!! info ""

    Determine the lower quartile, median, upper quartile and interquartile range for the online student marks where the lowest entry was 27 not 72 and draw the corresponding box and whisker plot. Compare the resulting box and whisker plot with that obtained in Example 7 - Part a.

    $$
    27, 73, 73, 74, 74, 74, 76, 76, 85, 89, 92, 94, 97, 99, 100
    $$

??? success "Solution"

    The lower quartile is $74$, the median is $76$, the upper quartile is $94$, and the interquartile range is $20$.

    $$
    27, 73, 73, \mathbf{74}, 74, 74, 76, \mathbf{76}, 85, 89, 92, \mathbf{94}, 97, 99, 100
    $$

    ![Box and whisker plot, with minimum 27, lower quartile 74, median 76, upper quartile 94, and maximum 100.](../../../assets/cemc/linear-relations-and-analytic-geometry/2182d546-box-whisker-plot-ex2.svg)

    The box and whisker plot for the data with the mark of $72$ has a much shorter left whisker.

    $$
    72, 73, 73, \mathbf{74}, 74, 74, 76, \mathbf{76}, 85, 89, 92, \mathbf{94}, 97, 99, 100
    $$

    ![Box and whisker plot, with minimum 72, lower quartile 74, median 76, upper quartile 94, and maximum 100.](../../../assets/cemc/linear-relations-and-analytic-geometry/c912fa78-box-whisker-plot-ex1.svg)

    This distortion in the box and whisker plot is caused by the data point $27$, which is an outlier. To avoid this distortion, outliers are often indicated with dots, as shown.

    ![Box and whisker plot, with minimum 72, lower quartile 74, median 76, upper quartile 94, and maximum 100. An outlier dot is located at 27.](../../../assets/cemc/linear-relations-and-analytic-geometry/9edfde6c-box-whisker-plot-ex2b.svg)

#### Example 9

!!! info ""

    The box and whisker plots for 4 data sets are shown below.

    ![4 box and whisker plots. Plot A has min 5, LQ 6, Median 8, UQ 12, max 14. Plot B has min 7, LQ 8, Median 10, UQ 14, max 16. Plot C has min 8, LQ 9, Median 10, UQ 11, max 12. Plot D has min 2, LQ 4, Median 10, UQ 12, max 19.](../../../assets/cemc/linear-relations-and-analytic-geometry/5f10c2c3-box-whisker-plot-ex3.svg)

    <!-- -->

    a.  What would be the five number summary for data set C?
    b.  Which data set has the greatest range?
    c.  Which data set has the smallest interquartile range?
    d.  What is the median of data set D?
    e.  Which data sets have the same median?
    f.  Which data sets have the same upper quartile?
    g.  Determine the two data sets where the minimum of one is equal to the lower quartile of the other.
    h.  Determine the two data sets in which the lower quartile of one is equal to the median of the other.
    i.  Determine three pairs of data sets in which the upper quartile of one is equal to the maximum of the other.
    j.  In data set A the median is to the right of the centre of the “box”. Does that mean that there are more data points between $4$ and $10$ then between $10$ and $12$?
    k.  Which data set would have the smallest standard deviation?
    l.  In data set D the left whisker is shorter than the right whisker. Does this mean that there are more data points between $5$ and $6$, then between $12$ and $14$?
    m.  Which data set is most likely to have a large outlier?

??? success "Solution"

    <!-- -->

    a.  For data set C the minimum is $7$, the lower quartile is $8$, the median is $10$, the upper quartile is $14$ and the maximum is $16$.
    b.  Data set A
    c.  Data set B
    d.  $8$
    e.  A, B, and C
    f.  A and D
    g.  B and C
    h.  C and D
    i.  C and D, A and B, B and D
    j.  No
    k.  B
    l.  No
    m.  A

    In general, the statistics of mean, median, upper quartile, lower quartile, interquartile range, mode, range, variance and standard deviation are not calculated on data sets with so few data points. How many elements do you think would be appropriate for the statistics to be meaningful?

## Percentiles

### Percentiles

The lower quartile (Q1), median( Q2) and upper quartile (Q3) are special cases of more generally defined quantities known as percentiles.

!!! info ""

    If $p$ is a number between $0$ and $100$, the $p$<sup>th</sup> percentile is the value in the data set that exceeds about $p\%$ of the observations.

For example, imagine that your dog’s mass puts him in the $85$<sup>th</sup> percentile for mass for his breed. This would mean that $85\%$ of dogs of the same breed have a lower mass than your dog’s mass.

As another example, you and nineteen of your classmates line up from shortest to tallest. You are the fourth tallest. That is, there are $16$ people shorter than you.

![20 students lined up from shortest to tallest, left to right. The fourth tallest is labelled as you.](../../../assets/cemc/linear-relations-and-analytic-geometry/c38b6979-percentiles-people.svg)

Your height is the $80$<sup>th</sup> percentile, since $\dfrac{16}{20}=80\%$ of your classmates are shorter than you.

![20 students lined up from shortest to tallest, left to right. The fourth tallest is labelled as you. Students 1 to 16 are labelled as 80%.](../../../assets/cemc/linear-relations-and-analytic-geometry/24046077-percentiles-people-2.svg)

Remembering that Q1, Q2, and Q3 divide the data into four equal groupings, it follows that the lower quartile is the $25$<sup>th</sup> percentile, the median is the $50$<sup>th</sup> percentile, and the upper quartile is the $75$<sup>th</sup> percentile.

#### Example 10

!!! info ""

    On a Canada-wide math contest written by $25\ 711$ students, $1493$ students scored higher than you. All the remaining contestants scored lower than you. At what percentile is your score?

??? success "Solution"

    The number of contestants that scored lower than you is $25\ 711 - (1493+1) = 24 217$. (Note: the $+1$ represents you)\
    Now, $\dfrac{24\ 217}{25711}$ is approximately equal to $0.94$. Therefore, your score is at the 94<sup>th</sup> percentile.

## Wrap-Up

### Wrap-Up

!!! abstract "Lesson summary"

    In this lesson, for ungrouped numerical data, we learned how to

    <!-- -->

    -   Calculate and interpret measures of central tendency (mean, median, and mode)
    -   Calculate and interpret measures of spread, also called measures of dispersion (range, variance, and standard deviation), using technology as appropriate
    -   Calculate the statistics in the five number summary (minimum, lower quartile, median, upper quartile and maximum) and represent them on a box and whisker plot
    -   Calculate and interpret the interquartile range
    -   Calculate and interpret percentiles
    -   Link the lower quartile (Q1) to the 25th percentile, the median (Q2) to the 50th percentile and the upper quartile (Q3) to the 75th quartile.

#### Take It With You

The number of books taken out at a library per month from a sample of $15$ patrons is represented on the following box and whiskers plot. Determine a data set that would result in this box and whiskers plot.

![Box and whiskers plot with min 0, LQ is 2, Median is 9, UQ is 14, and maximum is 20.](../../../assets/cemc/linear-relations-and-analytic-geometry/3a322a32-box-whisker-books-signed-out.svg)

## Exercises

1.  If the mean of the numbers $8$, $12$, $13$, $14$, $x$, is $13$, determine the value of $x$.

2.  For each of the following sample sets of data, find the values requested in parts i - v (by hand unless otherwise stated).

    <!-- -->

    a.  $10, 12, 8, 9, 12, 14, 11, 15, 9, 12$

    b.  $1, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 4, 5$

    c.  $2.3, 4.1, 3.7, 3.2, 2.9, 3.6$

    d.  $15, 18, 16, 21, 18, 14, 12, 19, 11$

    e.  $9, 12, 7, 5, 18, 15, 5, 11$

        <!-- -->

        i.  mean, median and mode
        ii. minimum value, maximum value and the range
        iii. variance and standard deviation, using an online platform
        iv. lower quartile ($25$<sup>th</sup> percentile) and upper quartile ($75$<sup>th</sup> percentile)
        v.  interquartile range (IQR)

3.  Determine five numbers that have

    <!-- -->

    a.  a mean of $9$ and a median of $8$
    b.  a mean of $14$ and a median of $8$

4.  The mean of seven marks on a math test is $68$. However, the correction of an error in marking raises one student's mark by $14$. Calculate the new mean.

5.  In a set of data, the smallest number is increased by $5$ and the largest number is decreased by $5$. Of the measures mean, median, and mode, which will definitely not change because of the adjustments?

6.  On her first seven days on vacation, Katja recorded the high daily temperatures indicated in the following chart.

    | Day | Temperature (<sup>o</sup>C) |
    | --- | --- |
    | $1$ | $27$ |
    | $2$ | $29$ |
    | $3$ | $32$ |
    | $4$ | $29$ |
    | $5$ | $45$ |
    | $6$ | $29$ |
    | $7$ | $31$ |

    <!-- -->

    a.  Determine the mean, median and mode of the temperatures.
    b.  The temperature on the fifth day appears to be an outlier. If the high daily temperature that day was actually $35$<sup>o</sup>C, which measure of central tendency would be affected? By how much would it be affected?

7.  Amy and Ed have taken many of the same courses throughout their years in school. Each created a box and whiskers plot of their marks, given as percentages, for common courses.

    ![Amy has a box and whisker plot, with minimum 76, lower quartile 78, median 81, upper quartile 86, and maximum 89. Ed has a box and whisker plot, with minimum 70, lower quartile 76, median 80, upper quartile 88, and maximum 90.](../../../assets/cemc/linear-relations-and-analytic-geometry/567bdbe5-q7-box-and-whisker-plots.svg)

    <!-- -->

    a.  Who had the higher range of marks?
    b.  Who had the higher median mark?
    c.  Who had the highest mark?
    d.  Who had the lowest mark?
    e.  Who had the larger interquartile range of marks?
    f.  Who had the higher lower quartile mark?
    g.  For Amy, what percentage of her marks were over $86\%$?
    h.  For Ed, what percentage of his marks were over $76\%$

8.  A researcher performed an experiment in which two groups of students wrote the same mathematics quiz which was marked out of $20$. Group A was given notice of the quiz and was able to prepare for it. It was a surprise quiz for Group B. The results for each student in the groups are displayed in the following table.

    |   |   |
    | --- | --- |
    | Group A | $16, 17, 18, 20, 11, 18, 20, 19, 15, 20, 15, 15, 17, 12, 19, 8, 13, 16, 17, 14, 19, 14, 20, 12, 15$ |
    | Group B | $12, 11, 15, 18, 12, 6, 9, 11, 5, 11, 11, 14, 11, 16, 17, 12, 13, 9, 8, 19, 10, 10, 7, 11, 18$ |

    <!-- -->

    a.  For each group, determine the mean mark.
    b.  For each group, determine the quantities reported in the Five Number Summary.
    c.  Construct a box and whiskers plot for each group, displaying them together, as in question 7.
    d.  What conclusions would you expect the researcher would make from this data?

??? success "Answers"

    1.  $x=18$

    2.  <!-- -->

        a.  <!-- -->

            i.  The mean is $11.2$, the median is $11.5$, and the mode is $12$.
            ii. The minimum value is $8$, the maximum value is $15$, and the range is $7$.
            iii. The variance is about $5.1$ and the standard deviation is approximately $2.3$
            iv. The lower quartile is $9$ and the upper quartile is $12$.
            v.  The interquartile range is $3$.

        b.  <!-- -->

            i.  The mean is $3.3$, the median is $4$ and the mode is $4$.
            ii. The minimum value is $1$, the maximum value is $5$ and the range is $4$.
            iii. To one decimal place, the variance is $6.2$, and the standard deviation is $1.1$.
            iv. The lower quartile is $2.5$ and the upper quartile is $4$.
            v.  The interquartile range is $1.5$.

        c.  <!-- -->

            i.  The mean is $3.3$, the median is $3.4$ and there is no mode.
            ii. The minimum value is $2.3$, the maximum value is $4.1$ and the range is $1.8$.
            iii. To two decimal places, the variance is $0.41$ and the standard deviation is $0.64$.
            iv. The lower quartile is $2.9$ and the upper quartile is $3.7$.
            v.  The interquartile range is $0.8$.

        d.  <!-- -->

            i.  The mean is $16$, the median is $16$ and the mode is $18$.
            ii. The minimum value is $11$, the maximum value is $21$ and the range is $10$.
            iii. To one decimal place, the variance is $11$ and the standard deviation is $3.3$.
            iv. The lower quartile is $13$ and the upper quartile is $18.5$.
            v.  The interquartile range is $5.5$.

        e.  <!-- -->

            i.  The mean is $10.25$, the median is $10$ and the mode is $5$.
            ii. The minimum value is $5$, the maximum value is $18$ and the range is $13$.
            iii. To one decimal place, the variance is $21.9$ and the standard deviation is $4.7$.
            iv. The lower quartile is $6$ and the upper quartile is $13.5$.
            v.  The interquartile range is $7.5$.

    3.  Answers may vary.

        <!-- -->

        a.  $6, 7, 8, 11, 13$
        b.  $6, 7, 8, 24, 25$

    4.  The new mean will be $70$.

    5.  Mean

    6.  <!-- -->

        a.  The mean is approximately $31.7$, the mode is $29$ and the median is $29$.
        b.  The mean would change. It would decrease by $1.4$<sup>o</sup>C.

    7.  <!-- -->

        a.  Ed
        b.  Amy
        c.  Ed
        d.  Ed
        e.  Ed
        f.  Amy
        g.  $25\%$
        h.  $75\%$

    8.  <!-- -->

        a.  The mean for Group A is $16$ and the mean for Group B is $11.84$.
        b.  For Group A: the median mark is $16$, the lower quartile mark is $14$, the upper quartile mark is $19$, the interquartile range is $5$, the maximum mark is $20$, and the minimum mark is $8$. For Group B: the median mark is $11$, the lower quartile mark is $9.5$, the upper quartile mark is $14.5$, the interquartile range is $5$, the maximum mark is $19$, and the minimum mark is $5$.
        c.  ![Group A has a box and whisker plot, with minimum 8, lower quartile 14, median 16, upper quartile 19, and maximum 20. Group B has a box and whisker plot, with minimum 5, lower quartile 9.5, median 11, upper quartile 14.5, and maximum 19.](../../../assets/cemc/linear-relations-and-analytic-geometry/07c2bd29-a8-box-and-whisker-plots.svg)
        d.  Answers will vary.

??? success "Solutions"

    1.  $\begin{aligned} \frac{8+12+13+14+x}{5} &= 13 \\ 47 + x &= 13(5) \\ x &= 65-47 \\ x &= 18 \\ \end{aligned}$

    2.  <!-- -->

        a.  ![The five number summary has minimum 8, lower quartile 9, median 11.5, upper quartile 12, and maximum 15.](../../../assets/cemc/linear-relations-and-analytic-geometry/43891e32-s2a-five-num-summary.svg)

            <!-- -->

            i.  Mean = $\frac{8+9+9+10+11+12+12+12+14+15}{10} = 11.2$. The median is $11.5$ and the mode is $12$ since it occurs most frequently.
            ii. The minimum value is $8$ and the maximum value is $15$. The range is $15-8=7$.
            iii. The variance is approximately $5.1$ and the standard deviation is approximately $2.3$.
            iv. The lower quartile is $9$ and the upper quartile is $12$.
            v.  The interquartile range is $12-9=3$.

        b.  ![The five number summary has minimum 1, lower quartile 2.5, median 4, upper quartile 4, and maximum 5.](../../../assets/cemc/linear-relations-and-analytic-geometry/5149017d-s2b-five-num-summary.svg)

            <!-- -->

            i.  Mean $= \dfrac{1 + 2(2) + 3(3)+6(4)+5}{13} = 3.3$. The median is $4$ and the mode is $4$.
            ii. The minimum value is $1$ and the maximum value is $5$. The range is $5-1=4$.
            iii. To one decimal place, the variance is $6.2$ and the standard deviation is $1.1$.
            iv. The lower quartile is $2.5$ and the upper quartile is $4$.
            v.  The interquartile range is $4-2.5=1.5$.

        c.  ![The five number summary has minimum 2.3, lower quartile 2.9, median 3.4, upper quartile 3.7, and maximum 4.1.](../../../assets/cemc/linear-relations-and-analytic-geometry/9cd9ed78-s2c-five-num-summary.svg)

            <!-- -->

            i.  Mean $= \dfrac{2.3+2.9+3.2+3.6+3.7+4.1}{6} = 3.3$. The median is $3.4$ and there is no mode.
            ii. The minimum value is $2.3$ and the maximum value is $4.1$. The range is $4.1-2.3 = 1.8$.
            iii. To two decimal places, the variance is $0.41$ and the standard deviation is $0.64$.
            iv. The lower quartile is $2.9$ and the upper quartile is $3.7$.
            v.  The interquartile range is $3.7-2.9=0.8$.

        d.  ![The five number summary has minimum 11, lower quartile 13, median 16, upper quartile 18.5, and maximum 21.](../../../assets/cemc/linear-relations-and-analytic-geometry/a3d9310f-s2d-five-num-summary.svg)

            <!-- -->

            i.  Mean $= \dfrac{11+12+14+15+16+2(18)+19+21}{9} = 16$. The median is $16$ and the mode is $18$.
            ii. The minimum value is $11$ and the maximum value is $21$. The range is $21-11=10$.
            iii. To one decimal place, the variance is $11$ and the standard deviation is $3.3$.
            iv. The lower quartile is $13$ and the upper quartile is $18.5$.
            v.  The interquartile range is $18.5-13=5.5$.

        e.  ![The five number summary has minimum 5, lower quartile 6, median 10, upper quartile 13.5, and maximum 18.](../../../assets/cemc/linear-relations-and-analytic-geometry/0a547e5a-s2e-five-num-summary.svg)

            <!-- -->

            i.  Mean $= \frac{2(5)+7+9+11+12+15+18}{8} = 10.25$. The median is $10$ and the mode is $5$.

            ii. The minimum value is $5$ and the maximum value is $18$. The range is $18-5=13$.

            iii. To one decimal place, the variance is $21.9$ and the standard deviation is $4.7$.

            iv. The lower quartile is $6$ and the upper quartile is $13.5$.

            v.  The interquartile range is $13.5-6=7.5$.

                <table> <tbody> <tr> <th colspan="2">Age Distribution of Cars and Light Trucks in Canada</th> </tr> <tr> <th>Age of Vehicle (years)</th> <th>Number of Vehicles (millions)</th> </tr> <tr> <td>&#92;(0&#92;) – &#92;(5&#92;)</td> <td>&#92;(8.74&#92;)</td> </tr> <tr> <td>&#92;(6&#92;) – &#92;(10&#92;)</td> <td>&#92;(5.98&#92;)</td> </tr> <tr> <td>&#92;(11&#92;) – &#92;(15&#92;)</td> <td>&#92;(4.83&#92;)</td> </tr> <tr> <td>&#92;(16&#92;) – &#92;(20&#92;)</td> <td>&#92;(2.53&#92;)</td> </tr> <tr> <td>&#92;(21&#92;) – &#92;(25&#92;)</td> <td>&#92;(0.69&#92;)</td> </tr> <tr> <td>over </td> <td> </td> </tr> </tbody> </table>

    3.  Answers may vary.

        <!-- -->

        a.  6, 7, 8, 11, 13
        b.  6, 7, 8, 24, 25

    4.  The sum of the seven marks $\div 7 = 68$. So, the sum of the seven marks $= 68\times 7 = 476$. Therefore, the new mean is $\frac{476+14}{7} = 70$.

    5.  Mean

    6.  <!-- -->

        a.  Mean $= \dfrac{27+29+32+29+45+29+31}{7} \approx 31.7$. The median is $29$ and the mode is $29$.
        b.  The mean would change by $1.4$<sup>o</sup>C: mean $= \dfrac{27+29+32+29+35+29+31}{7} = 30.3$

    7.  <!-- -->

        a.  Ed
        b.  Amy
        c.  Ed
        d.  Ed
        e.  Ed
        f.  Amy
        g.  $25\%$
        h.  $75\%$

    8.  ![Both Group A and Group B results are put in an ordered list. Then the following values are highlighted: minimum value, lower quartile, median, upper quartile, and maximum value. In Group A these values are 8, 14, 16, 19, and 20. In Group B these values are 5, 9.5, 11, 14.5, and 19.](../../../assets/cemc/linear-relations-and-analytic-geometry/b9c99534-s8-ordered-list-of-groups-a-and-b.svg)

        <!-- -->

        a.  The mean for Group A is $\dfrac{400}{25} = 16$ and the mean for Group B is $\dfrac{296}{25} = 11.84$.
        b.  For Group A: the median mark is $16$, the lower quartile mark is $14$ and the upper quartile mark is $19$. The interquartile range is $19-14=5$, the maximum mark is $20$, and the minimum mark is $8$. For Group B: the median mark is $11$, the lower quartile mark is $9.5$ and the upper quartile mark is $14.5$. The interquartile range is $14.5-9.5=5$, the maximum mark is $19$, and the minimum mark is $5$.
        c.  ![Group A has a box and whisker plot, with minimum 8, lower quartile 14, median 16, upper quartile 19, and maximum 20. Group B has a box and whisker plot, with minimum 5, lower quartile 9.5, median 11, upper quartile 14.5, and maximum 19.](../../../assets/cemc/linear-relations-and-analytic-geometry/fc82e3e7-s8c-box-and-whisker-plots.svg)
        d.  Answers will vary. Perhaps the researched will conclude that preparation for the quiz significantly imrpoved results. All values were higher in Group A than Group B except the interquartile range, which was the same in both groups. The researched may have predicted a smaller IQR for Group A.
