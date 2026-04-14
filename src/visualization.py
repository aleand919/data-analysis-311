"""
Module responsible for visualizing dataset of 311 cases.
"""

import pandas as pd
import matplotlib.pyplot as plt
from src.columns import REQUIRED_COLUMNS
from src.analysis import Analyzer

class Visualizer:
    """
    Class for visualizing 311 cases.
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

        self.required_columns = (required_columns if required_columns 
                                 is not None else REQUIRED_COLUMNS)

        for column in self.required_columns:
            if column not in self.df.columns:
                raise KeyError(f"Missing required column: {column}")


    def plot_percentage_above_average_per_neighborhood(self, 
        neighborhood_column: str = "Neighborhood") -> None:
        """
        Display a bar graph that shows, for each neighborhood, the percentage of cases that stay 
        open longer than the overall average case.

        Args:
            neighborhood_column (str): The column name for neighborhoods. Default: "Neighborhood".
        """

        analyzer = Analyzer(self.df, required_columns=self.required_columns)
        percentages = analyzer.percentage_above_average_per_neighborhood(
            neighborhood_column=neighborhood_column
        )

        labels = sorted(percentages.keys())
        heights = [percentages[n] for n in labels]

        plt.figure()
        plt.bar(range(len(labels)), heights)

        plt.xlabel(neighborhood_column)
        plt.ylabel("Percentage of cases open longer than overall average")
        plt.title("Percent of Cases Open Longer Than Overall Average")

        plt.xticks(range(len(labels)), labels, rotation=45, ha="right")
        plt.tight_layout()
        plt.show()




        






    def plot_cases_by_location(self, 
                               latitude_column: str = "Latitude",
                               longitude_column: str = "Longitude") -> None:
        """
        Display a scatterplot of cases, with longitude on the horizontal axis and latitude on 
        the vertical axis.

        Args:
            latitude_column (str): The column name for latitude. Default: "Latitude".
            longitude_column (str): The column name for longitude. Default: "Longitude".
        """

        
        plt.figure()
        plt.scatter(self.df[longitude_column], self.df[latitude_column])

        plt.xlabel(longitude_column)
        plt.ylabel(latitude_column)
        plt.title("311 Cases by Location (Longitude vs Latitude)")

        plt.show()
