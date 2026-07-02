#INTRO TO PANDAS
"""
It is a python package providing the flexible,fast and expensive data structure
it works with the both "relational" and "labled" data
Pandas is reference to PANEL DATA and PYTHON DATA ANALYSIS 
Pandas was created by WES MCKINNEY IN 2008

"""
#they are easy in handeling the missing data

#creation of dataframes in Pandas

from collections import abc
import pandas as pd

# data={"Name":["John","Peter","Lisa"],
#       "Age":[25,28,21],
#       "Salary":[30000,25000,45000]}
# df=pd.DataFrame(data)
# print(df)
"""
    Name  Age  Salary
0   John   25   30000
1  Peter   28   25000
2   Lisa   21   45000
"""

#to read the csv file in pandas we use read_csv() function
# data=pd.read_csv(r"C:\Users\HP\OneDrive\anushka\OneDrive\Desktop\Data Analyst\python\PANDAS\hotel_booking.csv")
# print(data)

#to obtain the first 5 rows of the data we use head() function
# print(data.head())
"""          hotel  is_canceled  ...  phone-number       credit_card
0  Resort Hotel            0  ...  669-792-1661  ************4322
1  Resort Hotel            0  ...  858-637-6955  ************9157
2  Resort Hotel            0  ...  652-885-2745  ************3734
3  Resort Hotel            0  ...  364-656-8427  ************5677
4  Resort Hotel            0  ...  713-226-5883  ************5498

[5 rows x 36 columns]
"""
#to call the excel file we use read_excel() function
#in the command prompt:pip install openpyxl

data=pd.read_excel(r"C:\Users\HP\OneDrive\anushka\OneDrive\Desktop\Data Analyst\python\PANDAS\Book2.xlsx")
# print(data)
"""
               hotel  is_canceled  ...  room_status guest_type
0       Resort Hotel            0  ...      Desired    Couples
1       Resort Hotel            0  ...      Desired    Couples
2       Resort Hotel            0  ...    Undesired     Single
3       Resort Hotel            0  ...      Desired     Single
4       Resort Hotel            0  ...      Desired    Couples
...              ...          ...  ...          ...        ...
119385    City Hotel            0  ...      Desired    Couples
119386    City Hotel            0  ...      Desired     Family
119387    City Hotel            0  ...      Desired    Couples
119388    City Hotel            0  ...      Desired    Couples
119389    City Hotel            0  ...      Desired    Couples

[119390 rows x 14 columns]
"""
#exploring the data in pandas
#to get the information about the data we use info() function 
# data.info()
"""
<class 'pandas.core.frame.DataFrame'>
RangeIndex: 119390 entries, 0 to 119389
Data columns (total 14 columns):
 #   Column                   Non-Null Count   Dtype         
---  ------                   --------------   -----         
 0   hotel                    119390 non-null  object        
 1   is_canceled              119390 non-null  int64         
 2   arrival_date_year        119390 non-null  int64         
 3   arrival_date_month       119390 non-null  object        
 4   adults                   119390 non-null  int64         
 5   children                 119386 non-null  float64       
 6   babies                   119390 non-null  int64         
 7   country                  118902 non-null  object        
 8   reserved_room_type       119390 non-null  object        
 9   assigned_room_type       119390 non-null  object        
 10  reservation_status       119390 non-null  object        
 11  reservation_status_date  119390 non-null  datetime64[ns]
 12  room_status              119390 non-null  object        
 13  guest_type               119390 non-null  object        
dtypes: datetime64[ns](1), float64(1), int64(4), object(8)
memory usage: 12.8+ MB
"""

#to identify the duplicate value

# print(data.duplicated())
"""1          True
2         False
3         False
4         False
          ...  
119385     True
119386    False
119387    False
119388    False
119389    False
Length: 119390, dtype: bool
"""
# print(data.duplicated().sum())
#56576

#this is the example :...but whenever we need to drop the value that must be a primary  key
# print(data.drop_duplicates("hotel"))
"""              hotel  is_canceled  ...  room_status guest_type
0      Resort Hotel            0  ...      Desired    Couples
40060    City Hotel            0  ...      Desired     Single

[2 rows x 14 columns]
"""

#working with the missing data:like the NULL value or NaN(not a number value)/empty value
# print(data.isnull().sum())
"""
hotel                        0
is_canceled                  0
arrival_date_year            0
arrival_date_month           0
adults                       0
children                     4
babies                       0
country                    488
reserved_room_type           0
assigned_room_type           0
reservation_status           0
reservation_status_date      0
room_status                  0
guest_type                   0
dtype: int64
"""

#this is just for example..we cant drop anything 
# print(data.dropna())
"""  
             hotel    is_canceled  ...  room_status guest_type
0       Resort Hotel            0  ...      Desired    Couples
1       Resort Hotel            0  ...      Desired    Couples
2       Resort Hotel            0  ...    Undesired     Single
3       Resort Hotel            0  ...      Desired     Single
4       Resort Hotel            0  ...      Desired    Couples
...              ...          ...  ...          ...        ...
119385    City Hotel            0  ...      Desired    Couples
119386    City Hotel            0  ...      Desired     Family
119387    City Hotel            0  ...      Desired    Couples
119388    City Hotel            0  ...      Desired    Couples
119389    City Hotel            0  ...      Desired    Couples

[118898 rows x 14 columns]
"""
# import numpy as np
# print(data.replace(np.nan,True))
# data["salary"]=data["salary"].replace(np.nan,30000)
# print(data)

# print(data["is_canceled"].mean())
#0.37041628277075134

# print(data["is_canceled"].sum())#44224

#the value below will be filled above (bfill=backward to forward fill)
# print(data.fillna(method="bfill"))


#the value above will be filled below (ffill=forward value will be filled to backard)

# print(data.fillna("hi").head())

"""Creating data¶
There are two core objects in pandas: the DataFrame and the Series.

DataFrame
A DataFrame is a table. It contains an array of individual entries, each of which has a certain value. Each entry corresponds to a row (or record) and a column.

For example, consider the following simple DataFrame:"""

import pandas as pd
df = pd.DataFrame({
    'age': [30, 25, 35],
    'name': ['Alice', 'Bob', 'Charlie'],
    'score': [85.5, 92.0, 78.5]
})
print(df)

"""
output:-

   age     name  score
0   30    Alice   85.5
1   25      Bob   92.0
2   35  Charlie   78.5

"""

pd.DataFrame({'Yes':[50,21],'No':[20,25],'Maybe':[10,30]},index=['0','1'])

"""
   Yes  No  Maybe
0   50  20     10
1   21  25     30

"""
pd.DataFrame({'Bob': ['I liked it.', 'It was awful.'], 'Sue': ['Pretty good.', 'Bland.']})

"""
      Bob         Sue
0    I liked it.  Pretty good.
1  It was awful.  Bland.


"""
"""
We are using the pd.DataFrame() constructor to generate these DataFrame objects. The syntax for declaring a new one is a dictionary whose keys are the column names (Bob and Sue in this example), and whose values are a list of entries. This is the standard way of constructing a new DataFrame, and the one you are most likely to encounter.

The list of row labels used in a DataFrame is known as an Index.
"""

pd.DataFrame({'Bob': ['I liked it.', 'It was awful.'], 
              'Sue': ['Pretty good.', 'Bland.']},
             index=['Product A', 'Product B'])

"""
              Bob         Sue
Product A    I liked it.  Pretty good.
Product B  It was awful.        Bland.


"""

"""
Series
A Series, by contrast, is a sequence of data values. If a DataFrame is a table, a Series is a list. And in fact you can create one with nothing more than a list:
"""
pd.Series([1, 2, 3, 4, 5])
"""
0    1
1    2
2    3
3    4
4    5
dtype: int64

"""

"""A Series is, in essence, a single column of a DataFrame. So you can assign row labels to the Series the same way as before, using an index parameter. However, a Series does not have a column name, it only has one overall name:
"""
pd.Series([30, 35, 40], index=['2015 Sales', '2016 Sales', '2017 Sales'], name='Product A')

"""
2015 Sales    30
2016 Sales    35
2017 Sales    40
Name: Product A, dtype: int64"""

"""
Reading data files
Being able to create a DataFrame or Series by hand is handy. But, most of the time, we won't actually be creating our own data by hand. Instead, we'll be working with data that already exists.

Data can be stored in any of a number of different forms and formats. By far the most basic of these is the humble CSV file. When you open a CSV file you get something that looks like this:

Product A,Product B,Product C,
30,21,9,
35,34,1,
41,11,11
So a CSV file is a table of values separated by commas. Hence the name: "Comma-Separated Values", or CSV.
"""
wine_reviews = pd.read_csv("../input/wine-reviews/winemag-data-130k-v2.csv")
pd.set_option('display.max_rows', 5)

#We can use the shape attribute to check how large the resulting DataFrame is:
print(wine_reviews.shape)

"""
(129971, 14)
"""

#We can examine the contents of the resultant DataFrame using the head() command, which grabs the first five rows:
print(wine_reviews.head())

"""
	Unnamed: 0	country	description	designation	points	price	province	region_1	region_2	taster_name	taster_twitter_handle	title	variety	winery
0	0	Italy	Aromas include tropical fruit, broom, brimston...	Vulkà Bianco	87	NaN	Sicily & Sardinia	Etna	NaN	Kerin O’Keefe	@kerinokeefe	Nicosia 2013 Vulkà Bianco (Etna)	White Blend	Nicosia
1	1	Portugal	This is ripe and fruity, a wine that is smooth...	Avidagos	87	15.0	Douro	NaN	NaN	Roger Voss	@vossroger	Quinta dos Avidagos 2011 Avidagos Red (Douro)	Portuguese Red	Quinta dos Avidagos
2	2	US	Tart and snappy, the flavors of lime flesh and...	NaN	87	14.0	Oregon	Willamette Valley	Willamette Valley	Paul Gregutt	@paulgwine	Rainstorm 2013 Pinot Gris (Willamette Valley)	Pinot Gris	Rainstorm
3	3	US	Pineapple rind, lemon pith and orange blossom ...	Reserve Late Harvest	87	13.0	Michigan	Lake Michigan Shore	NaN	Alexander Peartree	NaN	St. Julian 2013 Reserve Late Harvest Riesling ...	Riesling	St. Julian
4	4	US	Much like the regular bottling from 2012, this...	Vintner's Reserve Wild Child Block	87	65.0	Oregon	Willamette Valley	Willamette Valley	Paul Gregutt	@paulgwine	Sweet Cheeks 2012 Vintner's Reserve Wild Child...	Pinot Noir	Sweet Cheeks
"""
"""
animals = pd.DataFrame({'Cows': [12, 20], 'Goats': [22, 19]}, index=['Year 1', 'Year 2'])
print(animals)
	Cows	Goats
Year 1	12	22
Year 2	20	19

In the cell below, write code to save this DataFrame to disk as a csv file with the name cows_and_goats.csv
animals.to_csv("cows_and_goats.csv")
"""

print(wine_reviews.country)


"""
0        Italy
1       Portugal
2             US
3             US
4             US
           ...
129966      France
129967      France
129968    Italy
129969    France
129970    France
Name: country, Length: 129971, dtype: object
"""

print(wine_reviews['country'])

"""
0        Italy
1       Portugal
2             US
3             US
4             US
           ...
129966      France
129967      France
129968    Italy
129969    France
129970    France
Name: country, Length: 129971, dtype: object
"""
print(wine_reviews['country'][0])
# 'Italy'



"""Indexing in pandas
The indexing operator and attribute selection are nice because they work just like they do in the rest of the Python ecosystem. As a novice, this makes them easy to pick up and use. However, pandas has its own accessor operators, loc and iloc. For more advanced operations, these are the ones you're supposed to be using.

Index-based selection
Pandas indexing works in one of two paradigms. The first is index-based selection: selecting data based on its numerical position in the data. iloc follows this paradigm.

To select the first row of data in a DataFrame, we may use the following:"""

print(wine_reviews.iloc[0])

wine_reviews.iloc[:, 0]
"""
0        Italy
1       Portugal
2             US
3             US
4             US
           ...
129966      France
129967      France
129968    Italy
129969    France
129970    France
Name: country, Length: 129971, dtype: object

"""
wine_reviews.iloc[:3, 0]
"""
0       Italy
1    Portugal
2          US
Name: country, dtype: object

"""
print(wine_reviews.iloc[[0,1,2], 0])










