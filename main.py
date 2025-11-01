# This code is written in python
# The pandas library is used for data processing and to read data files
import pandas as pd 
#The matplotlib library is used to plot histograms and scatter plots
import matplotlib.pyplot as plt
# The GWCutilities has functions to help format data printed to the console
import GWCutilities as util


# Read a comma separated values (CSV) files into a variable
# as a pandas DataFrame
lwd=pd.read_csv("livwell135.csv")

# Print out the number of rows and columns
print(lwd.shape)

#  basic colors:
# 'blue', 'green', 'red', 'cyan', 'magenta', 'yellow', 'black', 'white'
print("Zimbabwe is a country in southern Africa that gained independence in 1980.")
print("While urban areas like Harare are connected to the grid, many rural communities still live without electricity.")
print("In these areas, sunset marks the end of the day, homes go dark and women rely on firewood and candles to continue managing their households")
input("\nPress enter to learn more\n")
print("This data represents women living in Zimbabwe, especially in rural areas where electricity is limited or unreliable.")
print("\nAccess to electricity affects every part of life. It is crucial for everything from cooking to studying.")
print("\nAccording to the World Bank, only 32% of rural Zimbabweans had electricity access in recent years. Energy access is a gender issue: women often spend hours gathering firewood and caring for families without modern tools.")
print("\nData Insights:\n The column ‘HS_electricity_p’ shows the percentage of women living in households with electricity over time.\n")
print("\nHere is a research question which can help further solve the issue:\nHow does limited access to electricity affect the daily lives and opportunities of women in Zimbabwe?")
# create a scatter plot
oneCountryBooleanList = lwd["country_name"]=="Zimbabwe"
oneCountryData = lwd.loc[oneCountryBooleanList]
# create a scatter plot
plt.scatter(oneCountryData["year"],oneCountryData["EI_women_elec_p"],color="red")

# add a title to the plot
plt.title("Percent of Women living in an household with electricity")

#Label the x-axis
plt.xlabel("Year")

# label the y-axis
plt.ylabel("Women living in an household with electricity(%)")

# set the range for the y-axis
plt.ylim(0,50)

# show the plot
plt.show()
