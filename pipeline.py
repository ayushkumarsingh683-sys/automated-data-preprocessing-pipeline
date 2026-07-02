import json
import logging
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

# Set up logging to track the pipeline's execution steps in the terminal
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


class DataPipeline:

    def __init__(self, config_path):
        """Initializes the pipeline and loads the configuration settings."""
        with open(config_path, "r") as f:
            self.config = json.load(f)
        logging.info("Configuration loaded successfully.")

    def load_data(self, data_path):
        """Loads the raw enterprise dataset from a CSV file."""
        df = pd.read_csv(data_path)
        logging.info(f"Raw Data Loaded. Current Shape: {df.shape}")
        return df

    def clean_data(self, df):
        """Phase 1: Handles data cleaning, removes duplicates, drops columns,

        and handles missing values (imputation).
        """
        # 1. Remove duplicate rows if any exist
        initial_rows = df.shape[0]
        df = df.drop_duplicates()
        dropped_rows = initial_rows - df.shape[0]
        if dropped_rows > 0:
            logging.info(f"Removed {dropped_rows} duplicate row(s).")

        # 2. Drop unnecessary columns specified in the config file
        if self.config["drop_columns"]:
            df = df.drop(columns=self.config["drop_columns"])
            logging.info(f"Dropped columns: {self.config['drop_columns']}")

        # 3. Handle missing values (Imputation) for numerical columns
        strategy = self.config["impute_strategy"]
        for col in self.config["numerical_features"]:
            if col in df.columns and df[col].isnull().sum() > 0:
                missing_count = df[col].isnull().sum()

                # Calculate the fill value based on the chosen strategy (median/mean)
                if strategy == "median":
                    fill_value = df[col].median()
                else:
                    fill_value = df[col].mean()

                # Fill the missing values
                df[col] = df[col].fillna(fill_value)
                logging.info(
                    f"Imputed {missing_count} missing value(s) in '{col}' using {strategy} strategy."
                )

        return df

    def transform_features(self, df):
        """Phase 2: Handles feature scaling and categorical encoding to make

        the data AI-Ready.
        """
        # 1. Feature Scaling (Standardization: Mean=0, Variance=1)
        if (
            self.config["scaling_strategy"] == "standard"
            and self.config["numerical_features"]
        ):
            scaler = StandardScaler()
            num_cols = self.config["numerical_features"]
            df[num_cols] = scaler.fit_transform(df[num_cols])
            logging.info(f"Scaled numerical features using StandardScaler: {num_cols}")

        # 2. Feature Encoding (Convert text categories into dummy/indicator numbers)
        cat_cols = self.config["categorical_features"]
        if cat_cols:
            df = pd.get_dummies(df, columns=cat_cols, drop_first=True)
            logging.info(f"Encoded categorical features using One-Hot Encoding: {cat_cols}")

        return df

    def run_pipeline(self, input_path, output_path):
        """Main orchestrator function that runs the entire pipeline end-to-end

        and handles unexpected runtime errors.
        """
        try:
            # Step 1: Load
            raw_data = self.load_data(input_path)

            # Step 2: Clean
            cleaned_data = self.clean_data(raw_data)

            # Step 3: Transform
            final_data = self.transform_features(cleaned_data)

            # Step 4: Export the clean dataset to a new CSV file
            final_data.to_csv(output_path, index=False)
            logging.info(
                f"Pipeline executed successfully! AI-Ready data saved to -> {output_path}"
            )

            # Print a preview of the clean data in the terminal
            print("\n--- Final Processed Data Preview ---")
            print(final_data.head())
            return final_data

        except Exception as e:
            # Log the exact error if the automation script fails
            logging.error(f"Pipeline execution failed. Error details: {e}")
            raise e


# --- Pipeline Execution Block ---
if __name__ == "__main__":
    # Instantiate the pipeline class with your config file
    pipeline = DataPipeline("config.json")

    # Run the pipeline by passing the messy input dataset and specifying the output name
    pipeline.run_pipeline("dataset.csv", "clean_dataset.csv")