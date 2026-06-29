#INTRO TO PANDAS
"""
It is a python package providing the flexible,fast and expensive data structure
it works with the both "relational" and "labled" data
Pandas is reference to PANEL DATA and PYTHON DATA ANALYSIS 
Pandas was created by WES MCKINNEY IN 2008

"""
#they are easy in handeling the missing data

#creation of dataframes in Pandas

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

#colomns transformation in pandas
