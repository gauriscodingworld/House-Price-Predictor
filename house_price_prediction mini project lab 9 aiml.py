import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Step 1: Import necessary libraries (Done above)

def main():
    print("Step 1: Libraries Imported")

    # Step 2: Load dataset
    try:
        df = pd.read_csv('house_prices_india.csv')
        print("\nStep 2: Dataset Loaded Successfully")
    except FileNotFoundError:
        print("Error: 'house_prices_india.csv' not found. Please ensure the file exists.")
        return

    # Step 3: Explore data
    print("\nStep 3: Data Exploration")
    print("Shape:", df.shape)
    print("\nInfo:")
    print(df.info())
    print("\nDescription:")
    print(df.describe())

    # Step 4: Split dataset into features (X) and target (Y)
    # Preprocessing: Convert categorical variables to numeric using One-Hot Encoding
    df_encoded = pd.get_dummies(df, columns=['State', 'FamilyType'], drop_first=True)
    
    X = df_encoded.drop('Price', axis=1)
    Y = df_encoded['Price']
    
    print("\nStep 4: Features and Target Split")
    print("Features (X) head:\n", X.head())
    print("Target (Y) head:\n", Y.head())

    # Step 5: Split into training and testing sets
    X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=42)
    print("\nStep 5: Train-Test Split Done")
    print(f"Training set size: {X_train.shape[0]}")
    print(f"Testing set size: {X_test.shape[0]}")

    # Step 6: Initialize and train LinearRegression() model
    model = LinearRegression()
    model.fit(X_train, Y_train)
    print("\nStep 6: Model Trained")

    # Step 7: Predict on test set
    Y_pred = model.predict(X_test)
    print("\nStep 7: Prediction on Test Set Completed")

    # Step 8: Evaluate using Mean Squared Error, R² score
    mse = mean_squared_error(Y_test, Y_pred)
    r2 = r2_score(Y_test, Y_pred)
    print("\nStep 8: Model Evaluation")
    print(f"Mean Squared Error: {mse}")
    print(f"R² Score: {r2}")

    # Step 9: Visualize regression line vs actual data
    # Since we have multiple features, we can't plot a simple 2D line.
    # We will plot Actual vs Predicted prices.
    plt.figure(figsize=(10, 6))
    plt.scatter(Y_test, Y_pred, color='blue', alpha=0.5)
    plt.plot([Y_test.min(), Y_test.max()], [Y_test.min(), Y_test.max()], 'k--', lw=2)
    plt.xlabel('Actual Price')
    plt.ylabel('Predicted Price')
    plt.title('Actual vs Predicted House Prices')
    print("\nStep 9: Graph Generated (Check the popup window)")
    plt.show()

    # User Input Section
    print("\n" + "="*30)
    print("USER INPUT PREDICTION")
    print("="*30)
    
    while True:
        try:
            print("\nEnter details for house price prediction:")
            state = input("Enter State (Maharashtra, Karnataka, Delhi, Tamil Nadu, Uttar Pradesh): ").strip()
            rooms = int(input("Enter number of rooms: "))
            sqft = int(input("Enter Square Feet: "))
            family_type = input("Enter Family Type (Joint, Nuclear): ").strip()

            # Create a dataframe for user input
            input_data = pd.DataFrame({
                'State': [state],
                'Rooms': [rooms],
                'SquareFeet': [sqft],
                'FamilyType': [family_type]
            })

            # Preprocess user input to match training data
            # We need to perform get_dummies and then align columns
            input_encoded = pd.get_dummies(input_data, columns=['State', 'FamilyType'], drop_first=True)
            
            # Align columns with X (training features)
            # This ensures all columns from training exist in input, filling missing with 0
            input_encoded = input_encoded.reindex(columns=X.columns, fill_value=0)

            # Predict
            predicted_price = model.predict(input_encoded)[0]
            print(f"\nPredicted House Price: ₹{predicted_price:,.2f}")

        except ValueError:
            print("Invalid input. Please enter numeric values for Rooms and Square Feet.")
        except Exception as e:
            print(f"An error occurred: {e}")
        
        cont = input("\nDo you want to predict another house? (yes/no): ").lower()
        if cont != 'yes':
            break

if __name__ == "__main__":
    main()
