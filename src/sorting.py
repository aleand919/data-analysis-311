"""
Module responsible for sorting 311 cases and managing urgency rankings.
Combines sorting and urgency functions as they work together conceptually.
"""
import pandas as pd
from src.columns import REQUIRED_COLUMNS

class CaseSorter:
    """
    Class for sorting and ranking 311 cases.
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
            

        







    def sort_by_days_open(self,  ascending: bool = False, 
                          days_open_column: str = "days_open") -> pd.DataFrame:
        """
        Return dataset of 311 cases sorted by how long they were open.
        
        Args:
            ascending (bool): If True, sort from shortest to longest duration
            days_open_column (str): The column name for days open. Default: "days_open"
            
        Returns:
            pd.DataFrame: Sorted dataset
        """
    
        if days_open_column not in self.df.columns: 
            raise KeyError(f"Column '{days_open_column}' is not in dataset")
        
        sorted_df = self.df.sort_values(by = days_open_column, ascending = ascending)

        return sorted_df









    def create_urgency_ranking(self) -> dict[str, int]:
        """
        Determine appropriate urgency rankings for each 311 case category.
            
        Returns:
            dict[str, int]: Dictionary mapping categories to urgency scores 
                           (lower = less urgent, higher = more urgent)
        """
        
        urgency_ranking = { 

            "Encampments": 100, 
            "Street Defects": 95, 
            "Sewer": 90, 
            "Sewer Issues": 88, 
            "Sidewalk and Curb": 85, 
            "Sidewalk or Curb": 80, 
            "Damaged Property": 75, 
            "Street and Sidewalk Cleaning": 65, 
            "Litter Receptacles": 60, 
            "Graffiti": 50


        }


        return urgency_ranking
        
        







    def sort_by_urgency(self, urgency_ranking: dict[str, int], 
                        category_column: str = "Category") -> pd.DataFrame:
        """
        Return a filtered version of the dataset including only the categories 
        that have been ranked, sorted by urgency ranking, descending (so more urgent
        cases are earlier).
        
        Args:
            urgency_ranking (dict[str, int]): Dictionary mapping categories to urgency scores,
                where a higher urgency score is more urgent
            category_column (str): The column name for categories. Default: "Category".
            
        Returns:
            pd.DataFrame: Dataset sorted by urgency (most urgent first).
                Ties are broken using days_open, descending (so more days is more urgent).
            
        Raises:
            ValueError: If urgency_ranking is empty
            ValueError: If no categories in the dataset are found in urgency_ranking
            ValueError: If no categories in urgency_ranking are found in the dataset
        """
        
        if len(urgency_ranking) == 0: 
            raise ValueError("urgency_ranking is empty")
        
        if category_column not in self.df.columns: 
            raise ValueError(f"Column '{category_column}' is not in the dataset")
        
        filtered_df = self.df[self.df[category_column].isin(urgency_ranking)]

        if filtered_df.empty: 
            raise ValueError("No categories in urgency_ranking are in the dataset")
        
        filtered_df = filtered_df.copy()
        filtered_df["urgency"] = filtered_df[category_column].map(urgency_ranking)

        sorted_df = filtered_df.sort_values(by = ["urgency", "days_open"], 
                                            ascending = [False, False])


        return sorted_df

