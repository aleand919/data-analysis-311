"""
Module responsible for analyzing dataset of 311 cases.
"""

import pandas as pd
from src.columns import REQUIRED_COLUMNS

class Analyzer:
    """
    Class for analyzing 311 cases.
    """

    def __init__(self, df: pd.DataFrame, required_columns: list[str] = REQUIRED_COLUMNS) -> None:
        """
        Initialize with the 311 cases dataset.

        Args:
            df (pd.DataFrame): The 311 cases dataset
            required_columns (list[str]): List of required columns in the DataFrame
        
        Raises:
            KeyError: If the DataFrame is missing any of the required columns.
        """
      
        self.df = df

        if required_columns is None: 
            required_columns = REQUIRED_COLUMNS


        for column in required_columns: 
            if column not in self.df.columns: 
                raise KeyError("Missing required columns")
            


    def cases_per_neighborhood(self,  neighborhood_column: str = "Neighborhood") -> dict[str, int]:
        """
        Count the total number of cases per neighborhood.

        Args:
            neighborhood_column (str): The column name for neighborhoods. Default: "Neighborhood".

        Returns:
            dict[str, int]: A dictionary with neighborhoods as keys and case counts as values.
        """

        counts: dict[str, int] = {}

        for neighborhood in self.df[neighborhood_column]:
            if neighborhood in counts:
                counts[neighborhood] += 1
            else:
                counts[neighborhood] = 1

        return counts
        






    def average_days_open(self, days_open_column: str = "days_open") -> float:
        """
        Calculate the average number of days that a case stays open.

        Args:
            days_open_column (str): The column name for days open. Default: "days_open".

        Returns:
            float: The average number of days that cases stay open.
        """
        
        total = 0.0
        count = 0

        for i in self.df[days_open_column]:
            days = float(i)
            total += days
            count += 1

        avg = total / count 

        return avg






    def cases_above_average_per_neighborhood(self, 
                                             neighborhood_column: str = "Neighborhood", 
                                             days_open_column: str = "days_open") -> dict[str, int]:
        """
        Count the number of cases that stay open longer than average, for each neighborhood.

        Args:
            neighborhood_column (str): The column name for neighborhoods. Default: "Neighborhood".
            days_open_column (str): The column name for days open. Default: "days_open".

        Returns:
            dict[str, int]: A dictionary with neighborhoods as keys and counts of cases 
                above average as values.
        """


        avg = self.average_days_open(days_open_column)
        counts: dict[str, int] = {}
        
        for i in range(len(self.df)):
            neighborhood = self.df[neighborhood_column][i]
            days = self.df[days_open_column][i]

            if days > avg:
                if neighborhood in counts:
                    counts[neighborhood] += 1
                else:
                    counts[neighborhood] = 1
                
        return counts
        







    def percentage_above_average_per_neighborhood(self, 
             neighborhood_column: str = "Neighborhood", 
                days_open_column: str = "days_open") -> dict[str, float]:
        """
        Calculate the percentage of cases that stay open longer than average, for each neighborhood.

        Args:
            neighborhood_column (str): The column name for neighborhoods. Default: "Neighborhood".
            days_open_column (str): The column name for days open. Default: "days_open".

        Returns:
            dict[str, float]: A dictionary with neighborhoods as keys and percentages as values.
        """


        total = self.cases_per_neighborhood(neighborhood_column)
        
        above = self.cases_above_average_per_neighborhood(
        neighborhood_column,
        days_open_column)
        
        
        percentages = {}
        
        for neighborhood, total_count in total.items():
            above_count = above.get(neighborhood, 0)
            percentages[neighborhood] = (above_count / total_count) * 100

        return percentages
        
