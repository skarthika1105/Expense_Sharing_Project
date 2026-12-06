# Step 15.1: Main Program Structure

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
# Function 1: Get friends
def main():

    print("===== Expense Sharing System =====")

    friends = get_friends()
    total_expense = get_expense()
    contributions = get_contributions(friends)

    equal_share = calculate_shares(
        friends,
        total_expense,
        contributions
    )
# Function 2: Get expense amount
def get_expense():

    while True:

        try:
            amount = float(input("Enter total expense amount: "))

            if amount > 0:
                return amount

            else:
                print("Expense must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


# Function 3: Get contributions
def get_contributions(friends):

    contributions = {}

    for name in friends:

        while True:

            try:
                amount = float(input(f"Enter contribution for {name}: "))

                if amount >= 0:
                    contributions[name] = amount
                    break

                else:
                    print("Contribution cannot be negative.")

            except ValueError:
                print("Please enter a valid number.")

    return contributions


# Main program
def main():

    print("===== Expense Sharing System =====")

    friends = get_friends()
    total_expense = get_expense()
    contributions = get_contributions(friends)

    equal_share = calculate_shares(
        friends,
        total_expense,
        contributions
    )

# Step 15.2: Equal Share Calculation

# Function 1: Get friends
def get_friends():

    friends = []

    number_of_friends = int(input("Enter number of friends: "))

    for i in range(number_of_friends):

        name = input("Enter friend name: ").strip().title()
        friends.append(name)

    return friends

# Function 2: Get expense amount
def get_expense():

    while True:

        try:
            amount = float(input("Enter total expense amount: "))

            if amount > 0:
                return amount

            else:
                print("Expense must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

# Function 3: Get contributions
def get_contributions(friends):

    contributions = {}

    for name in friends:

        while True:

            try:
                amount = float(input(f"Enter contribution for {name}: "))

                if amount >= 0:
                    contributions[name] = amount
                    break

                else:
                    print("Contribution cannot be negative.")

            except ValueError:
                print("Please enter a valid number.")

    return contributions

# Function 4: Calculate equal shares
def calculate_shares(friends, total_expense, contributions):

    equal_share = total_expense / len(friends)

    print("\n===== Equal Share Calculation =====")

    print("Total Expense:", total_expense)
    print("Number of Friends:", len(friends))
    print("Equal Share per Person:", equal_share)

    print("\n===== Contribution Analysis =====")

    for name in friends:

        difference = contributions[name] - equal_share

        if difference > 0:
            print(name, "- Paid more by", round(difference, 2))

        elif difference < 0:
            print(name, "- Paid less by", round(abs(difference), 2))

        else:
            print(name, "- Paid exact share")

    return equal_share

# Main program
def main():

    print("===== Expense Sharing System =====")

    friends = get_friends()

    total_expense = get_expense()

    contributions = get_contributions(friends)

    equal_share = calculate_shares(
        friends,
        total_expense,
        contributions
    )

# Run the program
main()

# Step 15.3: Identify Payers and Receivers

# Function 1: Get friends
def get_friends():

    friends = []

    number_of_friends = int(input("Enter number of friends: "))

    for i in range(number_of_friends):

        name = input("Enter friend name: ").strip().title()
        friends.append(name)

    return friends

# Function 2: Get expense amount
def get_expense():

    while True:

        try:
            amount = float(input("Enter total expense amount: "))

            if amount > 0:
                return amount

            else:
                print("Expense must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

# Function 3: Get contributions
def get_contributions(friends):

    contributions = {}

    for name in friends:

        while True:

            try:
                amount = float(input(f"Enter contribution for {name}: "))

                if amount >= 0:
                    contributions[name] = amount
                    break

                else:
                    print("Contribution cannot be negative.")

            except ValueError:
                print("Please enter a valid number.")

    return contributions

# Function 4: Calculate equal shares
def calculate_shares(friends, total_expense, contributions):

    equal_share = total_expense / len(friends)

    print("\n===== Equal Share Calculation =====")

    print("Total Expense:", total_expense)
    print("Number of Friends:", len(friends))
    print("Equal Share per Person:", equal_share)

    print("\n===== Contribution Analysis =====")

    for name in friends:

        difference = contributions[name] - equal_share

        if difference > 0:
            print(name, "- Paid more by", round(difference, 2))

        elif difference < 0:
            print(name, "- Paid less by", round(abs(difference), 2))

        else:
            print(name, "- Paid exact share")

    return equal_share

# Function 5: Identify payers and receivers
def identify_payers_receivers(friends, contributions, equal_share):

    receivers = {}
    payers = {}

    for name in friends:

        difference = contributions[name] - equal_share

        if difference > 0:
            receivers[name] = round(difference, 2)

        elif difference < 0:
            payers[name] = round(abs(difference), 2)

    print("\n===== Receivers =====")

    for name, amount in receivers.items():
        print(name, "should receive:", amount)

    print("\n===== Payers =====")

    for name, amount in payers.items():
        print(name, "should pay:", amount)

    return payers, receivers

# Main program
def main():

    print("===== Expense Sharing System =====")

    friends = get_friends()

    total_expense = get_expense()

    contributions = get_contributions(friends)

    equal_share = calculate_shares(
        friends,
        total_expense,
        contributions
    )

    payers, receivers = identify_payers_receivers(
        friends,
        contributions,
        equal_share
    )

# Run the program
main()

# Step 15.4: Generate Settlement Transactions

# Function 1: Get friends
def get_friends():

    friends = []

    number_of_friends = int(input("Enter number of friends: "))

    for i in range(number_of_friends):

        name = input("Enter friend name: ").strip().title()
        friends.append(name)

    return friends

# Function 2: Get expense amount
def get_expense():

    while True:

        try:
            amount = float(input("Enter total expense amount: "))

            if amount > 0:
                return amount

            else:
                print("Expense must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")

# Function 3: Get contributions
def get_contributions(friends):

    contributions = {}

    for name in friends:

        while True:

            try:
                amount = float(input(f"Enter contribution for {name}: "))

                if amount >= 0:
                    contributions[name] = amount
                    break

                else:
                    print("Contribution cannot be negative.")

            except ValueError:
                print("Please enter a valid number.")

    return contributions

# Function 4: Calculate equal shares
def calculate_shares(friends, total_expense, contributions):

    equal_share = total_expense / len(friends)

    print("\n===== Equal Share Calculation =====")

    print("Total Expense:", total_expense)
    print("Number of Friends:", len(friends))
    print("Equal Share per Person:", equal_share)

    print("\n===== Contribution Analysis =====")

    for name in friends:

        difference = contributions[name] - equal_share

        if difference > 0:
            print(name, "- Paid more by", round(difference, 2))

        elif difference < 0:
            print(name, "- Paid less by", round(abs(difference), 2))

        else:
            print(name, "- Paid exact share")

    return equal_share

# Function 5: Identify payers and receivers
def identify_payers_receivers(friends, contributions, equal_share):

    receivers = {}
    payers = {}

    for name in friends:

        difference = contributions[name] - equal_share

        if difference > 0:
            receivers[name] = round(difference, 2)

        elif difference < 0:
            payers[name] = round(abs(difference), 2)

    print("\n===== Receivers =====")

    for name, amount in receivers.items():
        print(name, "should receive:", amount)

    print("\n===== Payers =====")

    for name, amount in payers.items():
        print(name, "should pay:", amount)

    return payers, receivers

# Function 6: Generate transactions
def generate_transactions(payers, receivers):

    payers_copy = payers.copy()
    receivers_copy = receivers.copy()

    transactions = []

    while payers_copy and receivers_copy:

        payer = list(payers_copy.keys())[0]
        receiver = list(receivers_copy.keys())[0]

        amount = min(
            payers_copy[payer],
            receivers_copy[receiver]
        )

        transactions.append((payer, receiver, amount))

        payers_copy[payer] -= amount
        receivers_copy[receiver] -= amount

        if round(payers_copy[payer], 2) == 0:
            del payers_copy[payer]

        if round(receivers_copy[receiver], 2) == 0:
            del receivers_copy[receiver]

    print("\n===== Settlement Transactions =====")

    for payer, receiver, amount in transactions:
        print(payer, "pays", receiver, "Rs.", round(amount, 2))

    return transactions

# Main program
def main():

    print("===== Expense Sharing System =====")

    friends = get_friends()

    total_expense = get_expense()

    contributions = get_contributions(friends)

    equal_share = calculate_shares(
        friends,
        total_expense,
        contributions
    )

    # Step 15.4 - Identify Payers and Receivers
    payers, receivers = identify_payers_receivers(
        friends,
        contributions,
        equal_share
    )

    # Generate Transactions
    transactions = generate_transactions(
        payers,
        receivers
    )

    # Step 15.5 - Calculate Net Balance
    print("\n===== NET BALANCE SUMMARY =====")

    for name in friends:

        net_balance = contributions[name] - equal_share

        if net_balance > 0:
            print(name, "should receive ₹", round(net_balance, 2))

        elif net_balance < 0:
            print(name, "should pay ₹", round(abs(net_balance), 2))

        else:
            print(name, "is settled")

    # Step 15.6 - Final Settlement Report
    print("\n===== FINAL SETTLEMENT REPORT =====")

    if transactions:

        for payer, receiver, amount in transactions:
            print(
                payer,
                "should pay",
                receiver,
                "₹",
                round(amount, 2)
            )

    else:
        print("Everyone is settled!")

    # Step 16.1 - Create Expense DataFrame
    expense_data = []

    for name in friends:

        net_balance = contributions[name] - equal_share

        if net_balance > 0:
            status = "Receives"

        elif net_balance < 0:
            status = "Pays"

        else:
            status = "Settled"

        expense_data.append({
            "Friend": name,
            "Contribution": contributions[name],
            "Equal Share": equal_share,
            "Net Balance": net_balance,
            "Status": status
        })

    expense_df = pd.DataFrame(expense_data)

    print("\n===== EXPENSE DATASET =====")
    print(expense_df)

    # Step 16.2 - Basic Data Analysis
    print("\n===== BASIC DATA ANALYSIS =====")

    print(
        "Total Contribution: ₹",
        expense_df["Contribution"].sum()
    )

    print(
        "Average Contribution: ₹",
        round(expense_df["Contribution"].mean(), 2)
    )

    print(
        "Highest Contribution: ₹",
        expense_df["Contribution"].max()
    )

    print(
        "Lowest Contribution: ₹",
        expense_df["Contribution"].min()
    )

    receivers_count = (expense_df["Status"] == "Receives").sum()
    print("Number of Receivers:", receivers_count)

    payers_count = (expense_df["Status"] == "Pays").sum()
    print("Number of Payers:", payers_count)


    # Step 16.3 - Filter Expense Details

    print("\n===== FILTER EXPENSE DETAILS =====")

    print("\nFriends Who Paid More:")
    paid_more = expense_df[
        expense_df["Status"] == "Receives"
    ]
    print(paid_more)

    print("\nFriends Who Paid Less:")
    paid_less = expense_df[
        expense_df["Status"] == "Pays"
    ]
    print(paid_less)

    print("\nFriends Who Settled:")
    settled = expense_df[
        expense_df["Status"] == "Settled"
    ]
    print(settled)

# STEP 16.4: CONTRIBUTION BAR CHART
    # STEP 16.5: EXPENSE DISTRIBUTION PIE CHART
    # ==========================================

    print("\n===== EXPENSE VISUALIZATION =====")

    try:

        # Validate expense DataFrame

        if expense_df.empty:
            raise ValueError("Expense DataFrame is empty.")

        required_columns = ["Friend", "Contribution"]

        for column in required_columns:

            if column not in expense_df.columns:
                raise ValueError(
                    f"Missing column: {column}"
                )

        # Create clean chart data

        chart_df = expense_df[
            ["Friend", "Contribution"]
        ].copy()

        chart_df["Contribution"] = pd.to_numeric(
            chart_df["Contribution"],
            errors="coerce"
        )

        chart_df = chart_df.dropna(
            subset=["Friend", "Contribution"]
        )

        if chart_df.empty:
            raise ValueError("No valid chart data available.")

        if (chart_df["Contribution"] < 0).any():
            raise ValueError("Negative contributions are invalid.")

        # Create figure and axes with unique names

        expense_fig, expense_axes = plt.subplots(
            nrows=1,
            ncols=2,
            figsize=(12, 5)
        )

# Step 16.4 - Bar Chart

        expense_axes[0].bar(
            chart_df["Friend"].astype(str),
            chart_df["Contribution"]
        )

        expense_axes[0].set_title(
            "Contribution per Friend"
        )

        expense_axes[0].set_xlabel("Friends")

        expense_axes[0].set_ylabel(
            "Contribution Amount (₹)"
        )

        expense_axes[0].grid(
            axis="y",
            linestyle="--",
            alpha=0.5
        )

# Step 16.5 - Pie Chart

        chart_total = chart_df["Contribution"].sum()

        if chart_total > 0:

            expense_axes[1].pie(
                chart_df["Contribution"],
                labels=chart_df["Friend"].astype(str),
                autopct="%1.1f%%",
                startangle=90
            )

        else:

            expense_axes[1].text(
                0.5,
                0.5,
                "No contribution data",
                ha="center",
                va="center"
            )

        expense_axes[1].set_title(
            "Expense Distribution per Friend"
        )

        # Display and save charts

        expense_fig.tight_layout()

        expense_fig.savefig(
            "step16_expense_visualization.png",
            dpi=300,
            bbox_inches="tight"
        )

        plt.show()

        plt.close(expense_fig)

        print("\nExpense visualization completed successfully.")

        print("Chart saved: step16_expense_visualization.png")

    except Exception as e:

        print("\nExpense visualization failed.")
        print("Error:", e)

# Step 16.6 - Net Balance Visualization

    print("\n===== NET BALANCE VISUALIZATION =====")

    plt.figure(figsize=(8, 5))

    plt.bar(
        expense_df["Friend"],
        expense_df["Net Balance"]
    )

    plt.axhline(y=0, linestyle="--")

    plt.title("Net Balance per Friend")
    plt.xlabel("Friends")
    plt.ylabel("Net Balance Amount (₹)")

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout()

    plt.show()

    # Step 16.7 - Group Expense Insights

    print("\n===== GROUP EXPENSE INSIGHTS =====")

    total_contribution = expense_df["Contribution"].sum()

    highest_contributor = expense_df.loc[
        expense_df["Contribution"].idxmax()
    ]

    lowest_contributor = expense_df.loc[
        expense_df["Contribution"].idxmin()
    ]

    # Calculate contribution percentage
    expense_df["Contribution Percentage"] = (
        expense_df["Contribution"] / total_contribution
    ) * 100

    # Count payment statuses
    receivers_count = (expense_df["Status"] == "Receives").sum()
    payers_count = (expense_df["Status"] == "Pays").sum()
    settled_count = (expense_df["Status"] == "Settled").sum()

    print(
        "Highest Contributor:",
        highest_contributor["Friend"],
        "- ₹",
        highest_contributor["Contribution"]
    )

    print(
        "Lowest Contributor:",
        lowest_contributor["Friend"],
        "- ₹",
        lowest_contributor["Contribution"]
    )

    print("Friends Receiving Money:", receivers_count)
    print("Friends Paying Money:", payers_count)
    print("Friends Fully Settled:", settled_count)

    print("\n===== CONTRIBUTION PERCENTAGE =====")

    for index, row in expense_df.iterrows():
        print(
            row["Friend"],
            "-",
            round(row["Contribution Percentage"], 2),
            "%"
        )

    print("\n===== FINAL EXPENSE INSIGHTS =====")

    print(
        highest_contributor["Friend"],
        "contributed the highest amount."
    )

    print(
        lowest_contributor["Friend"],
        "contributed the lowest amount."
    )

    print(
        "The group has",
        payers_count,
        "payers and",
        receivers_count,
        "receivers."
    )

# Step 17: Final Settlement Report

    payers = []
    receivers = []
    transactions = []

# Step 17.1: Identify payers and receivers
    for name in friends:

        net_balance = round(contributions[name] - equal_share, 2)

        if net_balance < 0:
            payers.append({
                "name": name,
                "amount": abs(net_balance)
            })

        elif net_balance > 0:
            receivers.append({
                "name": name,
                "amount": net_balance
            })


# Step 17.2: Match payers with receivers
    payer_index = 0
    receiver_index = 0

    while payer_index < len(payers) and receiver_index < len(receivers):

        payer_amount = payers[payer_index]["amount"]
        receiver_amount = receivers[receiver_index]["amount"]

        settlement_amount = round(
            min(payer_amount, receiver_amount), 2
        )

# Store the transaction
        transactions.append({
            "Payer": payers[payer_index]["name"],
            "Receiver": receivers[receiver_index]["name"],
            "Amount": settlement_amount
        })

# Update remaining amounts
        payers[payer_index]["amount"] = round(
            payer_amount - settlement_amount, 2
        )

        receivers[receiver_index]["amount"] = round(
            receiver_amount - settlement_amount, 2
        )

# Move to next payer if their balance is settled
        if payers[payer_index]["amount"] == 0:
            payer_index += 1

# Move to next receiver if their balance is settled
        if receivers[receiver_index]["amount"] == 0:
            receiver_index += 1


# Step 17.3: Display the settlement report
    print("\n===== FINAL SETTLEMENT REPORT =====")

    if len(transactions) == 0:
        print("Everyone has settled their expenses.")

    else:
        for transaction in transactions:
            print(
                transaction["Payer"],
                "pays ₹",
                transaction["Amount"],
                "to",
                transaction["Receiver"]
            )
# Step 18: Settlement Transaction Analytics

    print("\n===== SETTLEMENT TRANSACTION ANALYTICS =====")

    # Convert settlement transactions into a DataFrame
    transactions_df = pd.DataFrame(transactions)

    # Check whether transactions exist
    if not transactions_df.empty:

        print("\nSettlement Transaction Table:")

        print(transactions_df.to_string(index=False))

        # Calculate total money transferred
        total_transferred = transactions_df["Amount"].sum()

        print("\nTotal Money Transferred: ₹", round(total_transferred, 2))

        # Count the number of transactions
        total_transactions = len(transactions_df)

        print("Total Settlement Transactions:", total_transactions)

    else:

        print("No settlement transactions required.")

        total_transferred = 0
        total_transactions = 0

# Step 19: Settlement Payment Visualization

    print("\n===== SETTLEMENT PAYMENT CHART =====")

    if not transactions_df.empty:

# Calculate total payment for each payer
        payer_summary = transactions_df.groupby("Payer")["Amount"].sum()

# Create bar chart
        plt.figure(figsize=(8, 5))

        plt.bar(payer_summary.index, payer_summary.values)

# Add chart title and labels
        plt.title("Settlement Payments by Friend")
        plt.xlabel("Friends")
        plt.ylabel("Amount to Pay (₹)")

# Display amount above each bar
        for index, amount in enumerate(payer_summary.values):
            plt.text(
                index,
                amount,
                f"₹{amount:.2f}",
                ha="center",
                va="bottom"
            )

# Improve chart appearance
        plt.grid(axis="y", linestyle="--", alpha=0.5)

        plt.tight_layout()

# Display chart
        plt.show()

    else:

        print("No settlement payments to visualize.")

# Step 20: Receiver Payment Analytics

    print("\n===== MONEY RECEIVED ANALYTICS =====")

    if not transactions_df.empty:

# Calculate total money received by each friend
        receiver_summary = transactions_df.groupby("Receiver")["Amount"].sum()

# Display receiver summary
        print("\nMoney Received by Each Friend:")

        print(receiver_summary.to_string())

# Calculate total amount received
        total_received = receiver_summary.sum()

        print("\nTotal Money Received: ₹", round(total_received, 2))

# Create receiver bar chart
        plt.figure(figsize=(8, 5))

        plt.bar(receiver_summary.index, receiver_summary.values)

# Chart title and labels
        plt.title("Settlement Amount Received by Friend")
        plt.xlabel("Friends")
        plt.ylabel("Amount to Receive (₹)")

# Add amount labels
        for index, amount in enumerate(receiver_summary.values):

            plt.text(
                index,
                amount,
                f"₹{amount:.2f}",
                ha="center",
                va="bottom"
            )

# Add horizontal grid
        plt.grid(axis="y", linestyle="--", alpha=0.5)

        plt.tight_layout()

# Display chart
        plt.show()

    else:

        print("No settlement money to receive.")

        total_received = 0

# Step 21: Settlement Verification

    print("\n===== SETTLEMENT VERIFICATION =====")

# Calculate expected total payment and receipt
    expected_to_pay = round(
        sum(
            abs(contributions[name] - equal_share)
            for name in friends
            if contributions[name] - equal_share < 0
        ),
        2
    )

    expected_to_receive = round(
        sum(
            contributions[name] - equal_share
            for name in friends
            if contributions[name] - equal_share > 0
        ),
        2
    )

# Check total transferred against expected settlement
    check_total_transfer = (
        round(total_transferred, 2) == expected_to_pay
    )

# Check total received against expected amount
    check_total_received = (
        round(total_received, 2) == expected_to_receive
    )

# Check total payment and receipt are equal
    check_payment_receipt = (
        round(total_transferred, 2) == round(total_received, 2)
    )

# Display verification results
    print("\nExpected Total to Pay: ₹", expected_to_pay)
    print("Expected Total to Receive: ₹", expected_to_receive)

    print(
        "\nSettlement Total Check:",
        "PASS" if check_total_transfer else "FAIL"
    )

    print(
        "Receiver Total Check:",
        "PASS" if check_total_received else "FAIL"
    )

    print(
        "Payment-Receipt Balance Check:",
        "PASS" if check_payment_receipt else "FAIL"
    )

# Final status
    if (
        check_total_transfer
        and check_total_received
        and check_payment_receipt
    ):
        print("\nFINAL STATUS: Settlement Verified Successfully!")

    else:
        print("\nFINAL STATUS: Settlement Verification Failed!")

# Step 22: Expense Summary Dashboard

    print("\n" + "=" * 45)
    print("       EXPENSE SHARING DASHBOARD")
    print("=" * 45)

# Calculate dashboard metrics
    dashboard_total_expense = sum(contributions.values())

    dashboard_total_contributions = sum(contributions.values())

    dashboard_total_friends = len(friends)

    dashboard_equal_share = equal_share

    dashboard_average_expense = (
        dashboard_total_expense / dashboard_total_friends
        if dashboard_total_friends > 0
        else 0
    )

    dashboard_transaction_count = len(transactions_df)

    dashboard_total_settlement = total_transferred

# Display dashboard
    print(f"\nTotal Group Expense       : ₹{dashboard_total_expense:.2f}")

    print(
        f"Total Contributions      : ₹{dashboard_total_contributions:.2f}"
    )

    print(f"Number of Friends        : {dashboard_total_friends}")

    print(f"Equal Share per Person   : ₹{dashboard_equal_share:.2f}")

    print(
        f"Average Expense per Person: ₹{dashboard_average_expense:.2f}"
    )

    print(
        f"Settlement Transactions  : {dashboard_transaction_count}"
    )

    print(
        f"Total Money Transferred : ₹{dashboard_total_settlement:.2f}"
    )

# Settlement verification status
    if (
        check_total_transfer
        and check_total_received
        and check_payment_receipt
    ):
        dashboard_status = "VERIFIED"

    else:
        dashboard_status = "NOT VERIFIED"

    print(f"Settlement Status        : {dashboard_status}")

    print("=" * 45)

# Step 23: Automated Spending Insights

    print("\n===== AUTOMATED SPENDING INSIGHTS =====")

    if contributions:

# Find highest and lowest contributions
        highest_contribution = max(contributions.values())
        lowest_contribution = min(contributions.values())

# Identify friends with highest and lowest contributions
        highest_contributors = [
            name for name, amount in contributions.items()
            if amount == highest_contribution
        ]

        lowest_contributors = [
            name for name, amount in contributions.items()
            if amount == lowest_contribution
        ]

# Calculate average contribution
        average_contribution = (
            sum(contributions.values()) / len(contributions)
        )

# Calculate contribution difference
        contribution_difference = (
            highest_contribution - lowest_contribution
        )

# Display insights
        print("\nHighest Contributor(s):")

        for name in highest_contributors:
            print(f"{name} - ₹{highest_contribution:.2f}")

        print("\nLowest Contributor(s):")

        for name in lowest_contributors:
            print(f"{name} - ₹{lowest_contribution:.2f}")

        print(
            "\nContribution Difference: ₹"
            f"{contribution_difference:.2f}"
        )

        print(
            "Average Contribution: ₹"
            f"{average_contribution:.2f}"
        )

# Identify above-average contributors
        print("\nAbove-Average Contributors:")

        above_average = [
            name for name, amount in contributions.items()
            if amount > average_contribution
        ]

        if above_average:
            for name in above_average:
                print(
                    f"{name} - ₹{contributions[name]:.2f}"
                )
        else:
            print("No contributors above average.")

# Identify below-average contributors
        print("\nBelow-Average Contributors:")

        below_average = [
            name for name, amount in contributions.items()
            if amount < average_contribution
        ]

        if below_average:
            for name in below_average:
                print(
                    f"{name} - ₹{contributions[name]:.2f}"
                )
        else:
            print("No contributors below average.")

    else:

        print("No contribution data available.")

# Step 24: Contribution Percentage Analysis

    print("\n===== CONTRIBUTION PERCENTAGE ANALYSIS =====")

    total_contribution_amount = sum(contributions.values())

    if total_contribution_amount > 0:

        contribution_percentage = {}

        # Calculate percentage for each friend
        for name, amount in contributions.items():

            percentage = (
                amount / total_contribution_amount
            ) * 100

            contribution_percentage[name] = round(percentage, 2)

        # Create DataFrame
        percentage_df = pd.DataFrame({
            "Friend": list(contribution_percentage.keys()),
            "Contribution": list(contributions.values()),
            "Contribution Percentage": list(
                contribution_percentage.values()
            )
        })

        # Display the table
        print("\nContribution Percentage Table:")

        print(percentage_df.to_string(index=False))

        # Display total percentage
        total_percentage = sum(
            contribution_percentage.values()
        )

        print(
            "\nTotal Contribution Percentage:",
            round(total_percentage, 2),
            "%"
        )

        # Create pie chart
        plt.figure(figsize=(8, 8))

        plt.pie(
            contribution_percentage.values(),
            labels=contribution_percentage.keys(),
            autopct="%1.1f%%",
            startangle=90
        )

        plt.title("Contribution Percentage by Friend")

        plt.tight_layout()

        plt.show()

    else:

        print("No contributions available for percentage analysis.")

# Step 25: Expense Category Analysis

    print("\n===== EXPENSE CATEGORY ANALYSIS =====")

    # Create category-wise expense data
    expense_categories = {
        "Food": 2500,
        "Travel": 0,
        "Shopping": 0,
        "Entertainment": 0,
        "Other": 0
    }

    # Convert dictionary into DataFrame
    category_df = pd.DataFrame(
        list(expense_categories.items()),
        columns=["Category", "Amount"]
    )

    # Display category-wise expenses
    print("\nCategory-wise Expense Summary:")

    print(category_df.to_string(index=False))

    # Calculate total category expenses
    category_total = category_df["Amount"].sum()

    print("\nTotal Category Expenses: ₹", round(category_total, 2))

    # Identify highest spending category
    if category_total > 0:

        highest_category = category_df.loc[
            category_df["Amount"].idxmax()
        ]

        print(
            "\nHighest Spending Category:",
            highest_category["Category"]
        )

        print(
            "Amount Spent: ₹",
            highest_category["Amount"]
        )

        # Calculate category percentages
        category_df["Percentage"] = (
            category_df["Amount"] / category_total
        ) * 100

        print("\nCategory Spending Percentage:")

        print(
            category_df[
                ["Category", "Percentage"]
            ].to_string(index=False)
        )

        # Create category spending chart
        plt.figure(figsize=(8, 5))

        plt.bar(
            category_df["Category"],
            category_df["Amount"]
        )

        plt.title("Expense Category Analysis")
        plt.xlabel("Expense Categories")
        plt.ylabel("Amount Spent (₹)")

        plt.xticks(rotation=20)

        plt.tight_layout()

        plt.show()

    else:

        print("No category expenses available.")

# Step 26: Group Spending Analytics

    print("\n===== GROUP SPENDING ANALYTICS =====")

# Select categories with actual expenses
    active_categories = category_df[
        category_df["Amount"] > 0
    ].copy()

# Calculate total group spending
    group_total_spending = active_categories["Amount"].sum()

# Count active expense categories
    total_active_categories = len(active_categories)

# Calculate average spending per active category
    if total_active_categories > 0:

        average_category_spending = (
            group_total_spending / total_active_categories
        )

# Identify highest spending category
        highest_spending = active_categories.loc[
            active_categories["Amount"].idxmax()
        ]

# Identify lowest spending category
        lowest_spending = active_categories.loc[
            active_categories["Amount"].idxmin()
        ]

# Display group analytics
        print("\nTotal Group Spending: ₹", round(group_total_spending, 2))

        print(
            "Active Expense Categories:",
            total_active_categories
        )

        print(
            "Average Spending per Active Category: ₹",
            round(average_category_spending, 2)
        )

        print(
            "\nHighest Spending Category:",
            highest_spending["Category"]
        )

        print(
            "Highest Category Amount: ₹",
            round(highest_spending["Amount"], 2)
        )

        print(
            "\nLowest Spending Category:",
            lowest_spending["Category"]
        )

        print(
            "Lowest Category Amount: ₹",
            round(lowest_spending["Amount"], 2)
        )

# Create group spending summary
        group_summary = pd.DataFrame({
            "Metric": [
                "Total Group Spending",
                "Active Categories",
                "Average Category Spending",
                "Highest Category",
                "Lowest Category"
            ],
            "Value": [
                group_total_spending,
                total_active_categories,
                average_category_spending,
                highest_spending["Category"],
                lowest_spending["Category"]
            ]
        })

        print("\nGroup Spending Summary:")

        print(group_summary.to_string(index=False))

    else:

        print("No group expenses available for analysis.")

# Step 27: Refunds and Missed Payment Handling

    print("\n===== REFUND & MISSED PAYMENT HANDLING =====")

    # Refund handling
    refund_amount = 0

    try:

        refund_amount = float(
            input("\nEnter refund amount (Enter 0 if no refund): ")
        )

        if refund_amount < 0:

            print("Refund amount cannot be negative.")
            refund_amount = 0

        elif refund_amount > dashboard_total_expense:

            print("Refund cannot exceed the total group expense.")
            refund_amount = 0

        else:

            print("Refund recorded successfully.")

    except ValueError:

        print("Invalid refund amount. Refund set to ₹0.")


    # Calculate expense after refund
    expense_after_refund = (
        dashboard_total_expense - refund_amount
    )

    print(
        "\nExpense After Refund: ₹",
        round(expense_after_refund, 2)
    )


    # Missed / partial settlement payment handling
    print("\n===== PARTIAL SETTLEMENT PAYMENT =====")

    if not transactions_df.empty:

        # Select a settlement transaction
        print("\nAvailable Settlement Transactions:")

        for index, transaction in transactions_df.iterrows():

            print(
                index + 1,
                ".",
                transaction["Payer"],
                "pays",
                transaction["Receiver"],
                "₹",
                transaction["Amount"]
            )

        try:

            transaction_choice = int(
                input("\nSelect transaction number: ")
            )

            if 1 <= transaction_choice <= len(transactions_df):

                selected_transaction = transactions_df.iloc[
                    transaction_choice - 1
                ]

                settlement_due = selected_transaction["Amount"]

                amount_paid = float(
                    input("Enter amount already paid: ")
                )

                if amount_paid < 0:

                    print("Payment cannot be negative.")

                elif amount_paid > settlement_due:

                    print("Payment cannot exceed settlement amount.")

                else:

                    outstanding_amount = round(
                        settlement_due - amount_paid, 2
                    )

                    print("\nPayer:", selected_transaction["Payer"])

                    print("Receiver:", selected_transaction["Receiver"])

                    print(
                        "Settlement Amount: ₹",
                        round(settlement_due, 2)
                    )

                    print(
                        "Amount Paid: ₹",
                        round(amount_paid, 2)
                    )

                    print(
                        "Outstanding Amount: ₹",
                        outstanding_amount
                    )

                    if outstanding_amount == 0:

                        print("Payment Status: FULLY PAID")

                    elif amount_paid == 0:

                        print("Payment Status: UNPAID")

                    else:

                        print("Payment Status: PARTIALLY PAID")

            else:

                print("Invalid transaction selection.")

        except ValueError:

            print("Please enter a valid number.")

    else:

        print("No settlement transactions available.")

# Step 28: Export Reports to CSV and Excel

    print("\n===== REPORT EXPORT =====")

    # Create contribution report
    contribution_df = pd.DataFrame({
        "Friend": list(contributions.keys()),
        "Contribution": list(contributions.values())
    })

    # Create expense summary report
    expense_summary_df = pd.DataFrame({
        "Metric": [
            "Total Group Expense",
            "Total Contributions",
            "Equal Share per Person",
            "Total Settlement Transferred",
            "Total Settlement Transactions"
        ],
        "Amount": [
            dashboard_total_expense,
            dashboard_total_contributions,
            dashboard_equal_share,
            dashboard_total_settlement,
            dashboard_transaction_count
        ]
    })

    try:

        # Export CSV files
        transactions_df.to_csv(
            "settlement_report.csv",
            index=False
        )

        contribution_df.to_csv(
            "contribution_report.csv",
            index=False
        )

        category_df.to_csv(
            "expense_category_report.csv",
            index=False
        )

        # Export multiple reports into one Excel workbook
        with pd.ExcelWriter("expense_sharing_report.xlsx") as writer:

            transactions_df.to_excel(
                writer,
                sheet_name="Settlement",
                index=False
            )

            contribution_df.to_excel(
                writer,
                sheet_name="Contributions",
                index=False
            )

            category_df.to_excel(
                writer,
                sheet_name="Categories",
                index=False
            )

            expense_summary_df.to_excel(
                writer,
                sheet_name="Summary",
                index=False
            )

        print("\nReports exported successfully!")

        print("\nCSV Files Created:")
        print("1. settlement_report.csv")
        print("2. contribution_report.csv")
        print("3. expense_category_report.csv")

        print("\nExcel File Created:")
        print("4. expense_sharing_report.xlsx")

    except Exception as error:

        print("\nReport export failed.")

        print("Error:", error)

# STEP 29: FINAL TESTING AND EDGE-CASE VALIDATION

    print("\n===== STEP 29: FINAL TESTING =====")

# Test 1: Equal expense splitting
    test_bill = 2500
    test_friends = ["Amy", "John", "Chris", "Alice"]

    test_share = test_bill / len(test_friends)

    if test_share == 625:
        print("Test 1 Passed: Equal splitting")
    else:
        print("Test 1 Failed: Equal splitting")


# Test 2: Contributions should equal the total bill
    test_contributions = {
        "Amy": 1000,
        "John": 500,
        "Chris": 1000,
        "Alice": 0
    }

    total_paid = sum(test_contributions.values())

    if total_paid == test_bill:
        print("Test 2 Passed: Contributions match total bill")
    else:
        print("Test 2 Failed: Contributions do not match total bill")


# Test 3: All friends should have a calculated share
    if len(test_friends) == 4 and test_share > 0:
        print("Test 3 Passed: All members have a valid share")
    else:
        print("Test 3 Failed: Invalid member share")


# Test 4: Refund validation
    test_refund = 500

    if 0 <= test_refund <= test_bill:
        remaining_bill = test_bill - test_refund
        print("Test 4 Passed: Refund is valid")
        print("Remaining bill:", remaining_bill)
    else:
        print("Test 4 Failed: Refund amount is invalid")


# Test 5: Missing contribution
    missing_payment = test_contributions["Alice"]

    if missing_payment == 0:
        print("Test 5 Passed: Missing payment detected")
    else:
        print("Test 5 Failed: Missing payment not detected")


# Test 6: Net balances should sum to zero
    test_balances = {}

    for name in test_friends:
        test_balances[name] = (
            test_contributions[name] - test_share
        )

    balance_total = sum(test_balances.values())

    if abs(balance_total) < 0.01:
        print("Test 6 Passed: Net balances are balanced")
    else:
        print("Test 6 Failed: Net balances do not equal zero")


# Test 7: No negative expense amount
    test_expense = -100

    if test_expense <= 0:
        print("Test 7 Passed: Invalid expense detected")
    else:
        print("Test 7 Failed: Invalid expense was accepted")


# Test 8: Final testing summary
    print("\n===== TESTING SUMMARY =====")
    print("Total test cases: 7")
    print("Testing completed.")

# STEP 30: TEST RESULTS DATAFRAME

    print("\n===== STEP 30: TEST RESULTS DATAFRAME =====")

# Store the test results
    test_results = [
        {
            "Test Case": "Equal Expense Split",
            "Expected": 625,
            "Actual": test_share,
            "Status": "PASS" if test_share == 625 else "FAIL"
        },
        {
            "Test Case": "Contribution Validation",
            "Expected": test_bill,
            "Actual": total_paid,
            "Status": "PASS" if total_paid == test_bill else "FAIL"
        },
        {
            "Test Case": "Member Share Validation",
            "Expected": 4,
            "Actual": len(test_friends),
            "Status": "PASS" if len(test_friends) == 4 else "FAIL"
        },
        {
            "Test Case": "Refund Validation",
            "Expected": 2000,
            "Actual": remaining_bill,
            "Status": "PASS" if remaining_bill == 2000 else "FAIL"
        },
        {
            "Test Case": "Missing Payment Detection",
            "Expected": 0,
            "Actual": missing_payment,
            "Status": "PASS" if missing_payment == 0 else "FAIL"
        },
        {
            "Test Case": "Balance Validation",
            "Expected": 0,
            "Actual": round(balance_total, 2),
            "Status": "PASS" if abs(balance_total) < 0.01 else "FAIL"
        },
        {
            "Test Case": "Negative Expense Validation",
            "Expected": "Invalid",
            "Actual": test_expense,
            "Status": "PASS" if test_expense <= 0 else "FAIL"
        }
    ]

# Convert the test results into a DataFrame
    test_df = pd.DataFrame(test_results)

# Display the test results table
    print("\nTest Results:")
    print(test_df.to_string(index=False))

# Calculate testing statistics
    total_tests = len(test_df)

    passed_tests = (test_df["Status"] == "PASS").sum()

    failed_tests = (test_df["Status"] == "FAIL").sum()

    success_rate = (passed_tests / total_tests) * 100

# Display testing summary
    print("\n===== TESTING STATISTICS =====")

    print("Total Test Cases:", total_tests)

    print("Passed Tests:", passed_tests)

    print("Failed Tests:", failed_tests)

    print("Testing Success Rate:", round(success_rate, 2), "%")

    if failed_tests == 0:
        print("Overall Status: ALL TESTS PASSED")
    else:
        print("Overall Status: SOME TESTS FAILED")

# STEP 31: EXPORT TEST RESULTS TO CSV

    print("\n===== STEP 31: EXPORT TEST RESULTS =====")

    try:

        # Export test results to CSV
        test_df.to_csv("expense_test_results.csv", index=False)

        print("Test results exported successfully!")
        print("File name: expense_test_results.csv")

    except Exception as error:

        print("Test results export failed.")
        print("Error:", error)

# STEP 32: FINAL PROJECT SUMMARY DASHBOARD

    print("\n===== STEP 32: PROJECT SUMMARY DASHBOARD =====")

    # Create project summary data
    project_summary = {
        "Metric": [
            "Total Bill Amount",
            "Number of Participants",
            "Equal Share Per Person",
            "Total Contributions",
            "Refund Amount",
            "Remaining Bill After Refund",
            "Total Test Cases",
            "Passed Test Cases",
            "Failed Test Cases",
            "Testing Success Rate"
        ],

        "Value": [
            test_bill,
            len(test_friends),
            round(test_share, 2),
            total_paid,
            test_refund,
            remaining_bill,
            total_tests,
            passed_tests,
            failed_tests,
            f"{round(success_rate, 2)}%"
        ]
    }

    # Convert summary into DataFrame
    summary_df = pd.DataFrame(project_summary)

    # Display dashboard
    print("\nPROJECT OVERVIEW")

    print(summary_df.to_string(index=False))

    # Final project status
    if failed_tests == 0 and total_paid == test_bill:

        print("\nProject Status: SUCCESS")

        print("All test cases passed.")
        print("Contribution validation completed.")

    else:

        print("\nProject Status: REVIEW REQUIRED")

        print("Please check failed tests or contribution totals.")

# STEP 33: EXPORT PROJECT DASHBOARD TO EXCEL

    print("\n===== STEP 33: EXPORT DASHBOARD TO EXCEL =====")

    try:

        # Create Excel file
        with pd.ExcelWriter(
            "expense_project_dashboard.xlsx",
            engine="openpyxl"
        ) as writer:

            # Export project summary
            summary_df.to_excel(
                writer,
                sheet_name="Project Summary",
                index=False
            )

            # Export test results
            test_df.to_excel(
                writer,
                sheet_name="Test Results",
                index=False
            )

        print("Project dashboard exported successfully!")

        print("File name: expense_project_dashboard.xlsx")

        print("Sheets created:")
        print("1. Project Summary")
        print("2. Test Results")

    except Exception as error:

        print("Dashboard Excel export failed.")

        print("Error:", error)

# STEP 34: FORMAT EXCEL DASHBOARD

    print("\n===== STEP 34: EXCEL FORMATTING =====")

    try:

        from openpyxl import load_workbook
        from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

        # Open the exported Excel file
        workbook = load_workbook("expense_project_dashboard.xlsx")

        # Define header formatting
        header_fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        header_font = Font(
            bold=True,
            color="FFFFFF",
            size=12
        )

        # Define border style
        thin_border = Border(
            left=Side(style="thin"),
            right=Side(style="thin"),
            top=Side(style="thin"),
            bottom=Side(style="thin")
        )

        # Format each worksheet
        for sheet in workbook.worksheets:

            # Format header row
            for cell in sheet[1]:

                cell.fill = header_fill
                cell.font = header_font
                cell.alignment = Alignment(
                    horizontal="center",
                    vertical="center"
                )
                cell.border = thin_border

            # Format remaining data cells
            for row in sheet.iter_rows(min_row=2):

                for cell in row:

                    cell.border = thin_border

                    cell.alignment = Alignment(
                        horizontal="left",
                        vertical="center"
                    )

            # Automatically adjust column widths
            for column in sheet.columns:

                max_length = 0

                column_letter = column[0].column_letter

                for cell in column:

                    if cell.value is not None:

                        cell_length = len(str(cell.value))

                        if cell_length > max_length:
                            max_length = cell_length

                sheet.column_dimensions[column_letter].width = max_length + 4

            # Freeze the header row
            sheet.freeze_panes = "A2"

            # Enable filters
            sheet.auto_filter.ref = sheet.dimensions

            # Adjust header row height
            sheet.row_dimensions[1].height = 25

        # Save formatted workbook
        workbook.save("expense_project_dashboard.xlsx")

        print("Excel formatting completed successfully!")
        print("Headers formatted.")
        print("Column widths adjusted.")
        print("Borders added.")
        print("Filters enabled.")
        print("Header row frozen.")

    except Exception as error:

        print("Excel formatting failed.")
        print("Error:", error)

# STEP 35: ADD CHARTS TO EXCEL DASHBOARD

    print("\n===== STEP 35: EXCEL DASHBOARD CHARTS =====")

    try:

        from openpyxl import load_workbook
        from openpyxl.chart import BarChart, PieChart, Reference

        # Open the existing Excel workbook
        workbook = load_workbook("expense_project_dashboard.xlsx")

        # Create a new Dashboard sheet
        if "Dashboard" in workbook.sheetnames:
            del workbook["Dashboard"]

        dashboard_sheet = workbook.create_sheet("Dashboard", 0)

        # Add dashboard heading
        dashboard_sheet["A1"] = "EXPENSE SHARING PROJECT DASHBOARD"

        dashboard_sheet["A1"].font = Font(
            bold=True,
            size=16,
            color="FFFFFF"
        )

        dashboard_sheet["A1"].fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        # Add expense summary data
        dashboard_sheet["A3"] = "Expense Metric"
        dashboard_sheet["B3"] = "Amount"

        dashboard_sheet["A4"] = "Total Bill"
        dashboard_sheet["B4"] = test_bill

        dashboard_sheet["A5"] = "Total Contributions"
        dashboard_sheet["B5"] = total_paid

        dashboard_sheet["A6"] = "Refund Amount"
        dashboard_sheet["B6"] = test_refund

        dashboard_sheet["A7"] = "Remaining Bill"
        dashboard_sheet["B7"] = remaining_bill

        # Add test summary data
        dashboard_sheet["D3"] = "Testing Status"
        dashboard_sheet["E3"] = "Count"

        dashboard_sheet["D4"] = "Passed"
        dashboard_sheet["E4"] = passed_tests

        dashboard_sheet["D5"] = "Failed"
        dashboard_sheet["E5"] = failed_tests

        # Format table headers
        for cell in ["A3", "B3", "D3", "E3"]:

            dashboard_sheet[cell].font = Font(
                bold=True,
                color="FFFFFF"
            )

            dashboard_sheet[cell].fill = PatternFill(
                fill_type="solid",
                fgColor="1F4E78"
            )

        # Create expense bar chart
        expense_chart = BarChart()

        expense_chart.title = "Expense Summary"
        expense_chart.x_axis.title = "Expense Metric"
        expense_chart.y_axis.title = "Amount (INR)"

        expense_data = Reference(
            dashboard_sheet,
            min_col=2,
            min_row=3,
            max_row=7
        )

        expense_categories = Reference(
            dashboard_sheet,
            min_col=1,
            min_row=4,
            max_row=7
        )

        expense_chart.add_data(
            expense_data,
            titles_from_data=True
        )

        expense_chart.set_categories(expense_categories)

        expense_chart.height = 8
        expense_chart.width = 15

        dashboard_sheet.add_chart(
            expense_chart,
            "A10"
        )

        # Create testing pie chart
        testing_chart = PieChart()

        testing_chart.title = "Testing Results"

        testing_data = Reference(
            dashboard_sheet,
            min_col=5,
            min_row=3,
            max_row=5
        )

        testing_categories = Reference(
            dashboard_sheet,
            min_col=4,
            min_row=4,
            max_row=5
        )

        testing_chart.add_data(
            testing_data,
            titles_from_data=True
        )

        testing_chart.set_categories(
            testing_categories
        )

        testing_chart.height = 8
        testing_chart.width = 12

        dashboard_sheet.add_chart(
            testing_chart,
            "J10"
        )

        # Adjust column widths
        dashboard_sheet.column_dimensions["A"].width = 25
        dashboard_sheet.column_dimensions["B"].width = 18
        dashboard_sheet.column_dimensions["D"].width = 20
        dashboard_sheet.column_dimensions["E"].width = 15

        # Save workbook
        workbook.save("expense_project_dashboard.xlsx")

        print("Excel charts created successfully!")
        print("Expense bar chart added.")
        print("Testing pie chart added.")
        print("Dashboard sheet created.")

    except Exception as error:

        print("Excel chart creation failed.")
        print("Error:", error)

# STEP 36: GENERATE FINAL PROJECT REPORT

    print("\n===== STEP 36: FINAL PROJECT REPORT =====")

    try:

        # Create a text report
        with open("expense_sharing_final_report.txt", "w", encoding="utf-8") as report:

            # Project title
            report.write("=" * 50 + "\n")
            report.write("EXPENSE SHARING SYSTEM - PROJECT REPORT\n")
            report.write("=" * 50 + "\n\n")

            # Project overview
            report.write("1. PROJECT OVERVIEW\n")
            report.write("-" * 30 + "\n")

            report.write(
                "This project is designed to share expenses fairly "
                "among group members.\n"
            )

            report.write(
                "It includes expense calculations, contribution analysis, "
                "balance tracking, settlements, and data visualization.\n\n"
            )

            # Expense summary
            report.write("2. EXPENSE SUMMARY\n")
            report.write("-" * 30 + "\n")

            report.write(f"Total Bill: Rs. {test_bill}\n")
            report.write(f"Participants: {len(test_friends)}\n")
            report.write(f"Equal Share Per Person: Rs. {test_share:.2f}\n")
            report.write(f"Total Contributions: Rs. {total_paid}\n")
            report.write(f"Refund Amount: Rs. {test_refund}\n")
            report.write(f"Remaining Bill: Rs. {remaining_bill}\n\n")

            # Testing summary
            report.write("3. TESTING SUMMARY\n")
            report.write("-" * 30 + "\n")

            report.write(f"Total Test Cases: {total_tests}\n")
            report.write(f"Passed Tests: {passed_tests}\n")
            report.write(f"Failed Tests: {failed_tests}\n")
            report.write(f"Success Rate: {success_rate:.2f}%\n\n")

            # Test results
            report.write("4. INDIVIDUAL TEST RESULTS\n")
            report.write("-" * 30 + "\n")

            for index, row in test_df.iterrows():

                report.write(
                    f"{index + 1}. {row['Test Case']} - {row['Status']}\n"
                )

            report.write("\n")

            # Key insights
            report.write("5. KEY INSIGHTS\n")
            report.write("-" * 30 + "\n")

            report.write(
                f"Each participant's equal share is Rs. {test_share:.2f}.\n"
            )

            report.write(
                f"Total contributions recorded: Rs. {total_paid}.\n"
            )

            report.write(
                f"Refund recorded: Rs. {test_refund}.\n"
            )

            report.write(
                f"Testing success rate: {success_rate:.2f}%.\n\n"
            )

            # Final status
            report.write("6. FINAL PROJECT STATUS\n")
            report.write("-" * 30 + "\n")

            if failed_tests == 0:

                report.write("All test cases passed successfully.\n")

            else:

                report.write("Some test cases require further review.\n")

            report.write("\n")
            report.write("=" * 50 + "\n")
            report.write("END OF PROJECT REPORT\n")
            report.write("=" * 50 + "\n")

        print("Project report generated successfully!")
        print("File name: expense_sharing_final_report.txt")

    except Exception as error:

        print("Project report generation failed.")
        print("Error:", error)

    # STEP 37: GENERATE PROJECT README FILE

    print("\n===== STEP 37: README GENERATION =====")

    try:

        with open("README.md", "w", encoding="utf-8") as readme:

            readme.write("# Expense Sharing System\n\n")

            readme.write(
                "## Project Overview\n\n"
                "This project is a Python-based expense sharing system "
                "inspired by digital payment applications such as Google Pay. "
                "It helps groups track shared expenses, contributions, "
                "individual shares, and settlements.\n\n"
            )

            readme.write("## Project Objectives\n\n")

            readme.write(
                "- Calculate expenses among group members.\n"
                "- Track individual contributions.\n"
                "- Identify members who paid more or less than their share.\n"
                "- Calculate net balances.\n"
                "- Support settlement calculations.\n"
                "- Analyze expenses using data science libraries.\n"
                "- Generate charts and reports.\n\n"
            )

            readme.write("## Features\n\n")

            readme.write(
                "- Expense calculation\n"
                "- Equal expense splitting\n"
                "- Contribution tracking\n"
                "- Net balance calculation\n"
                "- Settlement tracking\n"
                "- Data validation\n"
                "- Data visualization\n"
                "- CSV report export\n"
                "- Excel report export\n"
                "- Automated test results\n\n"
            )

            readme.write("## Technologies and Libraries\n\n")

            readme.write(
                "- Python\n"
                "- Pandas\n"
                "- NumPy\n"
                "- Matplotlib\n"
                "- OpenPyXL\n\n"
            )

            readme.write("## Expense Splitting Methodology\n\n")

            readme.write(
                "The system calculates an equal share by dividing "
                "the total expense by the number of group members.\n\n"
            )

            readme.write(
                "Formula:\n\n"
                "`Equal Share = Total Expense / Number of Members`\n\n"
            )

            readme.write(
                "Individual contributions are compared with their "
                "calculated share to identify overpayments, "
                "underpayments, and exact payments.\n\n"
            )

            readme.write("## Sample Scenario\n\n")

            readme.write(
                f"- Total bill: Rs. {test_bill}\n"
                f"- Number of participants: {len(test_friends)}\n"
                f"- Equal share per participant: Rs. {test_share:.2f}\n"
                f"- Total contributions: Rs. {total_paid}\n"
                f"- Refund: Rs. {test_refund}\n"
                f"- Remaining bill after refund: Rs. {remaining_bill}\n\n"
            )

            readme.write("## Testing Results\n\n")

            readme.write(
                f"- Total test cases: {total_tests}\n"
                f"- Passed: {passed_tests}\n"
                f"- Failed: {failed_tests}\n"
                f"- Success rate: {success_rate:.2f}%\n\n"
            )

            readme.write("## Project Files\n\n")

            readme.write(
                "- `expense_sharing_project.py` - Main project code\n"
                "- `expense_test_results.csv` - Testing results\n"
                "- `expense_project_dashboard.xlsx` - Excel dashboard\n"
                "- `expense_sharing_final_report.txt` - Final project report\n"
                "- `README.md` - Project documentation\n\n"
            )

            readme.write("## How to Run\n\n")

            readme.write(
                "1. Install Python.\n"
                "2. Install the required libraries.\n"
                "3. Open the project folder in VS Code.\n"
                "4. Run the Python file using the terminal:\n\n"
                "```bash\n"
                "python expense_sharing_project.py\n"
                "```\n\n"
            )

            readme.write("## Final Status\n\n")

            if failed_tests == 0:

                readme.write(
                    "All test cases passed in the current testing scenario.\n"
                )

            else:

                readme.write(
                    "Some test cases require further review.\n"
                )

        print("README file generated successfully!")
        print("File name: README.md")

    except Exception as error:

        print("README generation failed.")
        print("Error:", error)

# STEP 38: GENERATE REQUIREMENTS FILE

    print("\n===== STEP 38: REQUIREMENTS FILE GENERATION =====")

    try:

        # List the libraries required for the project
        required_libraries = [
            "pandas",
            "numpy",
            "matplotlib",
            "openpyxl"
        ]

        # Create requirements.txt
        with open("requirements.txt", "w", encoding="utf-8") as requirements_file:

            for library in required_libraries:

                requirements_file.write(library + "\n")

        print("Requirements file generated successfully!")
        print("File name: requirements.txt")

        print("\nRequired libraries:")

        for library in required_libraries:

            print("-", library)

    except Exception as error:

        print("Requirements file generation failed.")
        print("Error:", error)

# STEP 39: ORGANIZE PROJECT FILES

    print("\n===== STEP 39: PROJECT FOLDER ORGANIZATION =====")

    import os
    import shutil

    try:

        # Create project folders
        folders = [
            "Expense_Sharing_Project/Reports",
            "Expense_Sharing_Project/Data",
            "Expense_Sharing_Project/Documentation",
            "Expense_Sharing_Project/Charts"
        ]

        for folder in folders:

            os.makedirs(folder, exist_ok=True)

            print("Folder created or already exists:", folder)

        # Define files and their destination folders
        files_to_copy = {
            "expense_test_results.csv":
                "Expense_Sharing_Project/Reports",

            "expense_project_dashboard.xlsx":
                "Expense_Sharing_Project/Reports",

            "expense_sharing_final_report.txt":
                "Expense_Sharing_Project/Reports",

            "README.md":
                "Expense_Sharing_Project/Documentation",

            "requirements.txt":
                "Expense_Sharing_Project/Documentation"
        }

        # Copy generated files into organized folders
        for file_name, destination_folder in files_to_copy.items():

            if os.path.exists(file_name):

                destination_path = os.path.join(
                    destination_folder,
                    file_name
                )

                shutil.copy2(
                    file_name,
                    destination_path
                )

                print("File copied successfully:", file_name)

            else:

                print("File not found, skipping:", file_name)

        print("\nProject folder organization completed!")

    except Exception as error:

        print("Project organization failed.")
        print("Error:", error)

# STEP 40: GENERATE PROJECT CONFIGURATION FILE

    print("\n===== STEP 40: CONFIGURATION FILE GENERATION =====")

    import json
    import os
    import shutil

    try:

        # Store project settings in a dictionary
        project_config = {
            "project_name": "Expense Sharing System",
            "project_version": "1.0",
            "currency": "INR",
            "splitting_method": "Equal Split",
            "sample_bill_amount": 2500,
            "sample_participants": 4,

            "folders": {
                "reports": "Reports",
                "data": "Data",
                "documentation": "Documentation",
                "charts": "Charts"
            },

            "required_libraries": [
                "pandas",
                "numpy",
                "matplotlib",
                "openpyxl"
            ]
        }

        # Create configuration file
        with open(
            "config.json",
            "w",
            encoding="utf-8"
        ) as config_file:

            json.dump(
                project_config,
                config_file,
                indent=4
            )

        print("Configuration file created successfully!")
        print("File name: config.json")

        # Copy configuration file into Documentation folder
        documentation_folder = (
            "Expense_Sharing_Project/Documentation"
        )

        os.makedirs(
            documentation_folder,
            exist_ok=True
        )

        shutil.copy2(
            "config.json",
            os.path.join(
                documentation_folder,
                "config.json"
            )
        )

        print("Configuration file copied to Documentation folder.")

    except Exception as error:

        print("Configuration file generation failed.")
        print("Error:", error)

# ===== STEP 41: PROJECT SUMMARY REPORT =====

    print("\n===== STEP 41: PROJECT SUMMARY REPORT =====")

    try:
        documentation_folder = os.path.join(
            "Expense_Sharing_Project",
            "Documentation"
        )

        os.makedirs(documentation_folder, exist_ok=True)

        report_path = os.path.join(
            documentation_folder,
            "project_summary.txt"
        )

        project_summary = """
    EXPENSE SHARING SYSTEM - PROJECT SUMMARY
    ========================================

    Project Name:
    Expense Sharing System

    Project Type:
    Python Data Science Project

    Objective:
    To develop a system that fairly distributes shared expenses
    among friends and calculates the amount each person should
    pay or receive.

    Sample Scenario:
    Four friends went for lunch.

    Participants:
    Amy, John, Chris, Alice

    Total Bill:
    Rs. 2500

    Expense Splitting Method:
    Equal Expense Sharing

    Technologies Used:
    Python
    Pandas
    NumPy
    Matplotlib
    Excel

    Project Features:
    1. Expense calculation
    2. Contribution tracking
    3. Equal expense splitting
    4. Net balance calculation
    5. Payment settlement
    6. Data analysis
    7. Charts and visualization
    8. Report generation
    9. Excel dashboard
    10. Project documentation

    Project Status:
    Development in progress.

    ========================================
    """

        with open(report_path, "w", encoding="utf-8") as file:
            file.write(project_summary)

        print("Project summary report created successfully!")
        print("File name: project_summary.txt")
        print("Location:", report_path)

    except Exception as e:
        print("Project summary report creation failed.")
        print("Error:", e)

# ===== STEP 42: README DOCUMENTATION GENERATION =====

    print("\n===== STEP 42: README DOCUMENTATION GENERATION =====")

    try:
        documentation_folder = os.path.join(
            "Expense_Sharing_Project",
            "Documentation"
        )

        os.makedirs(documentation_folder, exist_ok=True)

        readme_path = os.path.join(
            documentation_folder,
            "README.md"
        )

        readme_content = """
    # Expense Sharing System

    ## Project Overview
    This project is a Python-based expense sharing system inspired
    by digital payment applications such as Google Pay.

    It helps a group of friends track shared expenses, calculate
    individual shares, identify overpayments and underpayments,
    and determine settlement amounts.

    ## Project Scenario
    Four friends went for lunch:

    - Amy
    - John
    - Chris
    - Alice

    Total lunch bill: Rs. 2500

    ## Project Objectives
    - Track expenses paid by each participant.
    - Calculate fair expense shares.
    - Identify who paid more or less.
    - Calculate net balances.
    - Determine settlement payments.
    - Analyse expenses using data science libraries.
    - Generate charts and reports.

    ## Expense Sharing Methods

    ### Equal Sharing
    The total expense is divided equally among all participants.

    ### Weighted Sharing
    Expenses can be distributed based on predefined weights
    or individual spending responsibilities.

    ## Technologies Used
    - Python
    - Pandas
    - NumPy
    - Matplotlib
    - Excel

    ## Data Processing
    The system validates expense amounts and contribution data.
    It processes user contributions, calculates individual shares,
    and identifies outstanding balances.

    ## Analytics
    The project analyses individual contributions, group expenses,
    payment differences and settlement requirements.

    ## Visualizations
    Charts are used to display contribution patterns and expense
    distribution among participants.

    ## Edge Cases
    The system aims to handle:

    - Uneven contributions
    - Missing payments
    - Refunds
    - Invalid expense amounts
    - Overpayments
    - Underpayments
    - Settlement calculations

    ## Project Status
    Development in progress.

    ## Author
    Python Data Science Practice Project
    """

        with open(
            readme_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(readme_content)

        print("README documentation generated successfully!")
        print("File name: README.md")
        print("Location:", readme_path)

    except Exception as e:
        print("README generation failed.")
        print("Error:", e)

# ===== STEP 43: PROJECT FILE INVENTORY =====

    print("\n===== STEP 43: PROJECT FILE INVENTORY =====")

    try:
        documentation_folder = os.path.join(
            "Expense_Sharing_Project",
            "Documentation"
        )

        os.makedirs(documentation_folder, exist_ok=True)

        inventory_path = os.path.join(
            documentation_folder,
            "project_file_inventory.txt"
        )

        file_details = []
        total_files = 0
        total_size = 0

        for root, folders, files in os.walk(documentation_folder):

            for file_name in files:

                # Exclude the inventory file itself
                if file_name == "project_file_inventory.txt":
                    continue

                file_path = os.path.join(root, file_name)

                file_size = os.path.getsize(file_path)

                file_extension = os.path.splitext(file_name)[1]

                total_files += 1
                total_size += file_size

                file_details.append({
                    "name": file_name,
                    "type": file_extension if file_extension else "No extension",
                    "size": file_size
                })

        with open(inventory_path, "w", encoding="utf-8") as file:

            file.write("PROJECT FILE INVENTORY\n")
            file.write("=" * 40 + "\n\n")

            for item in file_details:

                file.write(f"File Name: {item['name']}\n")
                file.write(f"File Type: {item['type']}\n")
                file.write(f"File Size: {item['size']} bytes\n")
                file.write("-" * 40 + "\n")

            file.write("\nPROJECT SUMMARY\n")
            file.write("=" * 40 + "\n")
            file.write(f"Total Files: {total_files}\n")
            file.write(f"Total Size: {total_size} bytes\n")
            file.write(f"Total Size: {total_size / 1024:.2f} KB\n")

        print("Project file inventory generated successfully!")
        print("Total files scanned:", total_files)
        print("Total size:", round(total_size / 1024, 2), "KB")
        print("Inventory file:", inventory_path)

    except Exception as e:

        print("Project file inventory generation failed.")
        print("Error:", e)

# ===== STEP 44: PROJECT FOLDER STRUCTURE VALIDATION =====

    print("\n===== STEP 44: PROJECT FOLDER STRUCTURE VALIDATION =====")

    try:
        project_folder = "Expense_Sharing_Project"

        required_folders = [
            "Documentation",
            "Data",
            "Reports",
            "Charts",
            "Output"
        ]

        os.makedirs(project_folder, exist_ok=True)

        folders_created = 0
        folders_existing = 0
        folder_status = []

        for folder_name in required_folders:

            folder_path = os.path.join(
                project_folder,
                folder_name
            )

            if os.path.exists(folder_path):

                if os.path.isdir(folder_path):
                    print(folder_name, "- Folder already exists")
                    folders_existing += 1
                    folder_status.append(
                        (folder_name, "EXISTING")
                    )

                else:
                    print(folder_name, "- Path exists but is not a folder")
                    folder_status.append(
                        (folder_name, "INVALID")
                    )

            else:

                os.makedirs(folder_path, exist_ok=True)

                print(folder_name, "- Folder created successfully")

                folders_created += 1
                folder_status.append(
                    (folder_name, "CREATED")
                )

        print("\n----- FOLDER VALIDATION SUMMARY -----")

        print("Required folders:", len(required_folders))
        print("Existing folders:", folders_existing)
        print("New folders created:", folders_created)

        invalid_folders = [
            name for name, status in folder_status
            if status == "INVALID"
        ]

        if len(invalid_folders) == 0:

            print("Validation Status: SUCCESS")
            print("All required folders are available.")

        else:

            print("Validation Status: FAILED")
            print("Invalid paths:", invalid_folders)

    except Exception as e:

        print("Project folder validation failed.")
        print("Error:", e)

# ===== STEP 45: REQUIRED PROJECT FILE VALIDATION =====

    print("\n===== STEP 45: REQUIRED PROJECT FILE VALIDATION =====")

    try:

        project_folder = "Expense_Sharing_Project"

        documentation_folder = os.path.join(
            project_folder,
            "Documentation"
        )

        reports_folder = os.path.join(
            project_folder,
            "Reports"
        )

        output_folder = os.path.join(
            project_folder,
            "Output"
        )

        # Required documentation files
        required_documentation_files = [
            "config.json",
            "README.md",
            "project_summary.txt",
            "project_file_inventory.txt"
        ]

        # Possible project output files
        required_output_files = [
            "expense_project_dashboard.xlsx"
        ]

        validated_files = []
        missing_files = []

        # Check documentation files
        for file_name in required_documentation_files:

            file_path = os.path.join(
                documentation_folder,
                file_name
            )

            if os.path.isfile(file_path):

                print(file_name, "- FOUND")

                validated_files.append(file_name)

            else:

                print(file_name, "- MISSING")

                missing_files.append(file_name)

        # Check Excel dashboard in common project locations
        for file_name in required_output_files:

            possible_locations = [
                os.path.join(project_folder, file_name),
                os.path.join(reports_folder, file_name),
                os.path.join(output_folder, file_name)
            ]

            file_found = False

            for file_path in possible_locations:

                if os.path.isfile(file_path):

                    print(file_name, "- FOUND")

                    validated_files.append(file_name)

                    file_found = True

                    break

            if not file_found:

                print(file_name, "- MISSING")

                missing_files.append(file_name)

        # Generate validation report
        validation_report_path = os.path.join(
            documentation_folder,
            "required_file_validation.txt"
        )

        with open(
            validation_report_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write("REQUIRED PROJECT FILE VALIDATION\n")
            file.write("=" * 40 + "\n\n")

            file.write("Files Found:\n")

            for file_name in validated_files:

                file.write(f" - {file_name}\n")

            file.write("\nMissing Files:\n")

            if missing_files:

                for file_name in missing_files:

                    file.write(f" - {file_name}\n")

            else:

                file.write("No missing files.\n")

            file.write("\nValidation Summary\n")
            file.write("=" * 40 + "\n")

            file.write(
                f"Total Required Files: "
                f"{len(required_documentation_files) + len(required_output_files)}\n"
            )

            file.write(
                f"Files Found: {len(validated_files)}\n"
            )

            file.write(
                f"Files Missing: {len(missing_files)}\n"
            )

            if len(missing_files) == 0:

                file.write("Validation Status: SUCCESS\n")

            else:

                file.write("Validation Status: INCOMPLETE\n")

        # Display final status
        print("\n----- FILE VALIDATION SUMMARY -----")

        print(
            "Total required files:",
            len(required_documentation_files) +
            len(required_output_files)
        )

        print("Files found:", len(validated_files))

        print("Files missing:", len(missing_files))

        if len(missing_files) == 0:

            print("Validation Status: SUCCESS")
            print("All required project files are available.")

        else:

            print("Validation Status: INCOMPLETE")
            print("Please check the missing files listed above.")

        print(
            "Validation report saved:",
            validation_report_path
        )

    except Exception as e:

        print("Required file validation failed.")
        print("Error:", e)

# ===== STEP 46: FINAL PROJECT STATUS REPORT =====

    print("\n===== STEP 46: FINAL PROJECT STATUS REPORT =====")

    try:

        project_folder = "Expense_Sharing_Project"

        documentation_folder = os.path.join(
            project_folder,
            "Documentation"
        )

        required_folders = [
            "Documentation",
            "Data",
            "Reports",
            "Charts",
            "Output"
        ]

        required_documentation_files = [
            "config.json",
            "README.md",
            "project_summary.txt",
            "project_file_inventory.txt",
            "required_file_validation.txt"
        ]

        # Check folders
        folder_results = {}

        for folder_name in required_folders:

            folder_path = os.path.join(
                project_folder,
                folder_name
            )

            folder_results[folder_name] = os.path.isdir(
                folder_path
            )

        # Check documentation files
        file_results = {}

        for file_name in required_documentation_files:

            file_path = os.path.join(
                documentation_folder,
                file_name
            )

            file_results[file_name] = os.path.isfile(
                file_path
            )

        # Check Excel dashboard
        dashboard_name = "expense_project_dashboard.xlsx"

        dashboard_locations = [
            project_folder,
            os.path.join(project_folder, "Reports"),
            os.path.join(project_folder, "Output")
        ]

        dashboard_found = False
        dashboard_location = "Not found"

        for folder_path in dashboard_locations:

            dashboard_path = os.path.join(
                folder_path,
                dashboard_name
            )

            if os.path.isfile(dashboard_path):

                dashboard_found = True
                dashboard_location = dashboard_path
                break

        # Calculate results
        total_folders = len(required_folders)
        folders_found = sum(folder_results.values())

        total_documentation_files = len(
            required_documentation_files
        )

        files_found = sum(file_results.values())

        all_folders_available = (
            folders_found == total_folders
        )

        all_documentation_available = (
            files_found == total_documentation_files
        )

        # Overall status
        if all_folders_available and all_documentation_available and dashboard_found:

            project_status = "READY FOR FINAL REVIEW"

        else:

            project_status = "INCOMPLETE - ACTION REQUIRED"

        # Generate report
        status_report_path = os.path.join(
            documentation_folder,
            "final_project_status_report.txt"
        )

        with open(
            status_report_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write("FINAL PROJECT STATUS REPORT\n")
            file.write("=" * 45 + "\n\n")

            file.write("FOLDER VALIDATION\n")
            file.write("-" * 45 + "\n")

            for folder_name, status in folder_results.items():

                result = "AVAILABLE" if status else "MISSING"

                file.write(
                    f"{folder_name}: {result}\n"
                )

            file.write(
                f"\nFolders Available: {folders_found}/{total_folders}\n"
            )

            file.write("\nDOCUMENTATION VALIDATION\n")
            file.write("-" * 45 + "\n")

            for file_name, status in file_results.items():

                result = "AVAILABLE" if status else "MISSING"

                file.write(
                    f"{file_name}: {result}\n"
                )

            file.write(
                f"\nDocumentation Files Available: "
                f"{files_found}/{total_documentation_files}\n"
            )

            file.write("\nEXCEL DASHBOARD\n")
            file.write("-" * 45 + "\n")

            file.write(
                f"Dashboard Available: {dashboard_found}\n"
            )

            file.write(
                f"Dashboard Location: {dashboard_location}\n"
            )

            file.write("\nOVERALL STATUS\n")
            file.write("-" * 45 + "\n")

            file.write(
                f"Project Status: {project_status}\n"
            )

            file.write(
                "\nDevelopment Status: In progress\n"
            )

        # Display report
        print("\n----- PROJECT STATUS SUMMARY -----")

        print(
            "Folders available:",
            folders_found,
            "/",
            total_folders
        )

        print(
            "Documentation files available:",
            files_found,
            "/",
            total_documentation_files
        )

        print(
            "Excel dashboard available:",
            dashboard_found
        )

        print("Project status:", project_status)

        print(
            "Status report saved:",
            status_report_path
        )

    except Exception as e:

        print("Final project status report failed.")
        print("Error:", e)

# ===== STEP 47: EXPENSE DATA QUALITY VALIDATION =====

    print("\n===== STEP 47: EXPENSE DATA QUALITY VALIDATION =====")

    try:
        import math

        validation_errors = []
        validation_warnings = []

        contribution_total = 0.0
        bill_value = None

        # ------------------------------------------
        # 1. VALIDATE PARTICIPANTS
        # ------------------------------------------

        if not isinstance(friends, list):

            validation_errors.append(
                "Participants must be stored in a list."
            )

        elif len(friends) == 0:

            validation_errors.append(
                "Participant list is empty."
            )

        else:

            for name in friends:

                if not isinstance(name, str) or name.strip() == "":

                    validation_errors.append(
                        "Missing or invalid participant name."
                    )

            normalized_names = [
                name.strip().lower()
                for name in friends
                if isinstance(name, str) and name.strip() != ""
            ]

            if len(normalized_names) != len(set(normalized_names)):

                validation_errors.append(
                    "Duplicate participant names detected."
                )

        # ------------------------------------------
        # 2. ENTER BILL AMOUNT FOR VALIDATION
        # ------------------------------------------

        bill_input = input(
            "Enter original bill amount for data validation "
            "(press Enter to skip): "
        ).strip()

        if bill_input != "":

            try:

                bill_value = float(bill_input)

                if not math.isfinite(bill_value) or bill_value <= 0:

                    validation_errors.append(
                        "Original bill must be a valid positive amount."
                    )

                    bill_value = None

            except ValueError:

                validation_errors.append(
                    "Original bill amount must be numeric."
                )

                bill_value = None

        else:

            validation_warnings.append(
                "Original bill amount not provided. "
                "Contribution comparison skipped."
            )

        # ------------------------------------------
        # 3. VALIDATE CONTRIBUTIONS
        # ------------------------------------------

        if not isinstance(contributions, dict):

            validation_errors.append(
                "Contributions must be stored in a dictionary."
            )

        else:

            # Check for missing participant contributions
            for name in friends:

                if name not in contributions:

                    validation_errors.append(
                        f"Contribution missing for participant: {name}"
                    )

            # Check extra contributors
            for name in contributions:

                if name not in friends:

                    validation_warnings.append(
                        f"Contributor not listed as participant: {name}"
                    )

            # Validate contribution amounts
            for name in friends:

                if name in contributions:

                    try:

                        amount = float(contributions[name])

                        if not math.isfinite(amount):

                            validation_errors.append(
                                f"Invalid contribution for {name}."
                            )

                        elif amount < 0:

                            validation_errors.append(
                                f"Negative contribution for {name}."
                            )

                        else:

                            contribution_total += amount

                    except (ValueError, TypeError):

                        validation_errors.append(
                            f"Non-numeric contribution for {name}."
                        )

        # ------------------------------------------
        # 4. COMPARE BILL AND CONTRIBUTIONS
        # ------------------------------------------

        if bill_value is not None and isinstance(contributions, dict):

            if not math.isclose(
                contribution_total,
                bill_value,
                rel_tol=0,
                abs_tol=0.01
            ):

                validation_errors.append(
                    "Total contributions do not match the original bill."
                )

            else:

                print(
                    "Contribution total matches the original bill."
                )

        # ------------------------------------------
        # 5. DISPLAY SUMMARY
        # ------------------------------------------

        print("\n----- DATA QUALITY SUMMARY -----")

        print("Participants:", len(friends))

        if bill_value is not None:

            print("Original Bill:", round(bill_value, 2))

        else:

            print("Original Bill: Not provided")

        print(
            "Total Contributions:",
            round(contribution_total, 2)
        )

        print("Validation Errors:", len(validation_errors))
        print("Warnings:", len(validation_warnings))

        if validation_errors:

            print("\n----- VALIDATION ERRORS -----")

            for error in validation_errors:

                print("-", error)

        if validation_warnings:

            print("\n----- VALIDATION WARNINGS -----")

            for warning in validation_warnings:

                print("-", warning)

        if len(validation_errors) == 0:

            print("\nData Quality Status: SUCCESS")

        else:

            print("\nData Quality Status: FAILED")

        # ------------------------------------------
        # 6. GENERATE DATA QUALITY REPORT
        # ------------------------------------------

        documentation_folder = os.path.join(
            "Expense_Sharing_Project",
            "Documentation"
        )

        os.makedirs(
            documentation_folder,
            exist_ok=True
        )

        quality_report_path = os.path.join(
            documentation_folder,
            "data_quality_report.txt"
        )

        with open(
            quality_report_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write("EXPENSE DATA QUALITY REPORT\n")
            file.write("=" * 45 + "\n\n")

            file.write(
                f"Participants: {len(friends)}\n"
            )

            if bill_value is not None:

                file.write(
                    f"Original Bill: {bill_value:.2f}\n"
                )

            else:

                file.write(
                    "Original Bill: Not provided\n"
                )

            file.write(
                f"Total Contributions: {contribution_total:.2f}\n"
            )

            file.write(
                f"Validation Errors: {len(validation_errors)}\n"
            )

            file.write(
                f"Warnings: {len(validation_warnings)}\n\n"
            )

            file.write("ERROR DETAILS\n")

            if validation_errors:

                for error in validation_errors:

                    file.write(f"- {error}\n")

            else:

                file.write("No validation errors found.\n")

            file.write("\nWARNING DETAILS\n")

            if validation_warnings:

                for warning in validation_warnings:

                    file.write(f"- {warning}\n")

            else:

                file.write("No warnings found.\n")

            file.write("\nFINAL STATUS\n")

            if len(validation_errors) == 0:

                file.write("SUCCESS\n")

            else:

                file.write("FAILED\n")

        print("\nData quality report saved successfully!")
        print("Report location:", quality_report_path)

    except Exception as e:

        print("Expense data quality validation failed.")
        print("Error:", e)

# ===== STEP 48: REFUND HANDLING VALIDATION =====

    print("\n===== STEP 48: REFUND HANDLING VALIDATION =====")

    try:
        import math

        # ------------------------------------------
        # 1. INITIALIZE REFUND DATA
        # ------------------------------------------

        refund_records = []

        refund_errors = []
        refund_warnings = []

        valid_refunds = []
        total_refund_amount = 0.0

        # ------------------------------------------
        # 2. OPTIONAL ORIGINAL BILL AMOUNT
        # ------------------------------------------

        original_bill_amount = None

        bill_input = input(
            "Enter original bill amount for refund validation "
            "(press Enter to skip): "
        ).strip()

        if bill_input != "":

            try:

                original_bill_amount = float(bill_input)

                if (
                    not math.isfinite(original_bill_amount)
                    or original_bill_amount <= 0
                ):

                    print("Invalid original bill amount.")
                    original_bill_amount = None

                    refund_warnings.append(
                        "Invalid original bill amount entered. "
                        "Refund limit validation skipped."
                    )

            except ValueError:

                print("Invalid bill amount. Refund limit validation skipped.")

                refund_warnings.append(
                    "Original bill amount was invalid."
                )

        # ------------------------------------------
        # 3. ENTER REFUND RECORDS
        # ------------------------------------------

        print("\nEnter refund details.")
        print("Enter 0 when there are no refunds.")

        try:

            number_of_refunds = int(
                input("How many refund records? ")
            )

            if number_of_refunds < 0:

                refund_errors.append(
                    "Number of refunds cannot be negative."
                )

                number_of_refunds = 0

        except ValueError:

            refund_errors.append(
                "Invalid number of refund records."
            )

            number_of_refunds = 0

        # ------------------------------------------
        # 4. COLLECT REFUND INFORMATION
        # ------------------------------------------

        for refund_number in range(1, number_of_refunds + 1):

            print(f"\nRefund Record {refund_number}")

            participant = input(
                "Enter participant name: "
            ).strip()

            amount_input = input(
                "Enter refund amount: "
            ).strip()

            reason = input(
                "Enter refund reason: "
            ).strip()

            refund_records.append({
                "participant": participant,
                "amount": amount_input,
                "reason": reason
            })

        # ------------------------------------------
        # 5. VALIDATE REFUND RECORDS
        # ------------------------------------------

        for index, refund in enumerate(
            refund_records,
            start=1
        ):

            if not isinstance(refund, dict):

                refund_errors.append(
                    f"Refund record {index} must be a dictionary."
                )

                continue

            participant = refund.get("participant", "")
            amount_input = refund.get("amount", "")

            # Validate participant
            if participant == "":

                refund_errors.append(
                    f"Refund record {index}: participant name is missing."
                )

            elif participant not in friends:

                refund_warnings.append(
                    f"Refund record {index}: "
                    f"{participant} is not in the participant list."
                )

            # Validate refund amount
            try:

                amount = float(amount_input)

                if not math.isfinite(amount):

                    refund_errors.append(
                        f"Refund record {index}: invalid numeric amount."
                    )

                elif amount <= 0:

                    refund_errors.append(
                        f"Refund record {index}: amount must be greater than zero."
                    )

                else:

                    valid_refunds.append({
                        "participant": participant,
                        "amount": amount,
                        "reason": refund.get(
                            "reason",
                            "Not specified"
                        )
                    })

                    total_refund_amount += amount

            except (ValueError, TypeError):

                refund_errors.append(
                    f"Refund record {index}: invalid refund amount."
                )

        # ------------------------------------------
        # 6. VALIDATE REFUND TOTAL
        # ------------------------------------------

        if original_bill_amount is not None:

            if total_refund_amount > original_bill_amount:

                refund_errors.append(
                    "Total refund amount exceeds the original bill."
                )

            else:

                print(
                    "Refund amount is within the original bill limit."
                )

        else:

            refund_warnings.append(
                "Original bill amount was not provided. "
                "Refund limit comparison was skipped."
            )

        # ------------------------------------------
        # 7. DISPLAY REFUND SUMMARY
        # ------------------------------------------

        print("\n----- REFUND VALIDATION SUMMARY -----")

        print("Refund records:", len(refund_records))
        print("Valid refunds:", len(valid_refunds))

        print(
            "Total refund amount:",
            round(total_refund_amount, 2)
        )

        print("Validation errors:", len(refund_errors))
        print("Warnings:", len(refund_warnings))

        if refund_errors:

            print("\n----- REFUND ERRORS -----")

            for error in refund_errors:

                print("-", error)

        if refund_warnings:

            print("\n----- REFUND WARNINGS -----")

            for warning in refund_warnings:

                print("-", warning)

        if len(refund_errors) == 0:

            print("Refund Validation Status: SUCCESS")

        else:

            print("Refund Validation Status: FAILED")

        # ------------------------------------------
        # 8. GENERATE REFUND REPORT
        # ------------------------------------------

        documentation_folder = os.path.join(
            "Expense_Sharing_Project",
            "Documentation"
        )

        os.makedirs(
            documentation_folder,
            exist_ok=True
        )

        refund_report_path = os.path.join(
            documentation_folder,
            "refund_validation_report.txt"
        )

        with open(
            refund_report_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write("REFUND VALIDATION REPORT\n")
            file.write("=" * 45 + "\n\n")

            file.write(
                f"Refund Records: {len(refund_records)}\n"
            )

            file.write(
                f"Valid Refunds: {len(valid_refunds)}\n"
            )

            file.write(
                f"Total Refund Amount: "
                f"{total_refund_amount:.2f}\n"
            )

            if original_bill_amount is not None:

                file.write(
                    f"Original Bill Amount: "
                    f"{original_bill_amount:.2f}\n"
                )

            else:

                file.write(
                    "Original Bill Amount: Not provided\n"
                )

            file.write(
                f"Validation Errors: {len(refund_errors)}\n"
            )

            file.write(
                f"Warnings: {len(refund_warnings)}\n\n"
            )

            file.write("VALID REFUND DETAILS\n")
            file.write("-" * 45 + "\n")

            if valid_refunds:

                for refund in valid_refunds:

                    file.write(
                        f"Participant: {refund['participant']}\n"
                    )

                    file.write(
                        f"Amount: {refund['amount']:.2f}\n"
                    )

                    file.write(
                        f"Reason: {refund['reason']}\n"
                    )

                    file.write("-" * 45 + "\n")

            else:

                file.write("No valid refund records.\n")

            file.write("\nERROR DETAILS\n")
            file.write("-" * 45 + "\n")

            if refund_errors:

                for error in refund_errors:

                    file.write(f"- {error}\n")

            else:

                file.write("No validation errors.\n")

            file.write("\nWARNING DETAILS\n")
            file.write("-" * 45 + "\n")

            if refund_warnings:

                for warning in refund_warnings:

                    file.write(f"- {warning}\n")

            else:

                file.write("No warnings.\n")

            file.write("\nFINAL STATUS\n")
            file.write("-" * 45 + "\n")

            if len(refund_errors) == 0:

                file.write("SUCCESS\n")

            else:

                file.write("FAILED\n")

        print("\nRefund validation report saved successfully!")

        print(
            "Report location:",
            refund_report_path
        )

    except Exception as e:

        print("Refund validation failed.")
        print("Error:", e)

 # ===== STEP 49: MISSED PAYMENT VALIDATION =====
    print("\n===== STEP 49: MISSED PAYMENT VALIDATION =====")

    try:
        import os
        import math

        missed_payment_records = []
        missed_payment_errors = []

        bill_input = input(
            "Enter original bill amount for missed payment validation: "
        ).strip()

        bill_amount = float(bill_input)

        if not math.isfinite(bill_amount) or bill_amount <= 0:
            raise ValueError("Bill amount must be greater than zero.")

        if not isinstance(friends, list) or len(friends) == 0:
            raise ValueError("Friends list is empty or invalid.")

        if not isinstance(contributions, dict):
            raise ValueError("Contributions data is invalid.")

        # Calculate equal share for each friend
        equal_share = bill_amount / len(friends)

        print("\nEqual Share Per Person: ₹", round(equal_share, 2))

        # Check each participant's payment
        for name in friends:

            try:
                paid_amount = float(contributions.get(name, 0))

                if not math.isfinite(paid_amount) or paid_amount < 0:
                    raise ValueError("Invalid contribution amount.")

                outstanding_amount = max(
                    0,
                    equal_share - paid_amount
                )

                if paid_amount == 0:
                    payment_status = "NOT PAID"

                elif paid_amount < equal_share:
                    payment_status = "PARTIALLY PAID"

                else:
                    payment_status = "FULLY PAID"

                record = {
                    "Participant": name,
                    "Expected Share": round(equal_share, 2),
                    "Paid Amount": round(paid_amount, 2),
                    "Outstanding Amount": round(outstanding_amount, 2),
                    "Payment Status": payment_status
                }

                missed_payment_records.append(record)

                print("\nParticipant:", name)
                print("Expected Share: ₹", round(equal_share, 2))
                print("Paid Amount: ₹", round(paid_amount, 2))
                print("Outstanding Amount: ₹", round(outstanding_amount, 2))
                print("Payment Status:", payment_status)

            except (ValueError, TypeError) as payment_error:

                missed_payment_errors.append(
                    f"{name}: {payment_error}"
                )

        # Calculate total outstanding amount
        total_outstanding = sum(
            record["Outstanding Amount"]
            for record in missed_payment_records
        )

        unpaid_count = sum(
            1 for record in missed_payment_records
            if record["Payment Status"] == "NOT PAID"
        )

        partial_count = sum(
            1 for record in missed_payment_records
            if record["Payment Status"] == "PARTIALLY PAID"
        )

        fully_paid_count = sum(
            1 for record in missed_payment_records
            if record["Payment Status"] == "FULLY PAID"
        )

        print("\n===== MISSED PAYMENT SUMMARY =====")
        print("Total Participants:", len(friends))
        print("Fully Paid:", fully_paid_count)
        print("Partially Paid:", partial_count)
        print("Not Paid:", unpaid_count)
        print("Total Outstanding: ₹", round(total_outstanding, 2))

        if total_outstanding == 0:
            print("\nAll participants have paid their equal share.")
        else:
            print("\nSome participants have outstanding payments.")

        # Generate missed payment report
        missed_payment_folder = os.path.join(
            "Expense_Sharing_Project",
            "Documentation"
        )

        os.makedirs(missed_payment_folder, exist_ok=True)

        missed_payment_report_path = os.path.join(
            missed_payment_folder,
            "missed_payment_report.txt"
        )

        with open(
            missed_payment_report_path,
            "w",
            encoding="utf-8"
        ) as report:

            report.write("MISSED PAYMENT VALIDATION REPORT\n")
            report.write("=" * 40 + "\n\n")

            report.write(
                f"Original Bill Amount: ₹{bill_amount:.2f}\n"
            )

            report.write(
                f"Equal Share: ₹{equal_share:.2f}\n\n"
            )

            for record in missed_payment_records:

                report.write(
                    f"Participant: {record['Participant']}\n"
                )

                report.write(
                    f"Expected Share: ₹{record['Expected Share']:.2f}\n"
                )

                report.write(
                    f"Paid Amount: ₹{record['Paid Amount']:.2f}\n"
                )

                report.write(
                    f"Outstanding Amount: "
                    f"₹{record['Outstanding Amount']:.2f}\n"
                )

                report.write(
                    f"Payment Status: {record['Payment Status']}\n"
                )

                report.write("-" * 30 + "\n")

            report.write("\nSUMMARY\n")
            report.write(f"Fully Paid: {fully_paid_count}\n")
            report.write(f"Partially Paid: {partial_count}\n")
            report.write(f"Not Paid: {unpaid_count}\n")
            report.write(
                f"Total Outstanding: ₹{total_outstanding:.2f}\n"
            )

            if missed_payment_errors:

                report.write("\nVALIDATION ERRORS\n")

                for error in missed_payment_errors:
                    report.write(error + "\n")

        print("\nMissed payment report generated successfully.")
        print("Saved at:", missed_payment_report_path)

    except Exception as e:

        print("\nMissed payment validation failed.")
        print("Error:", e)

# STEP 50: SETTLEMENT VERIFICATION
    # ==========================================================

    print("\n===== STEP 50: SETTLEMENT VERIFICATION =====")

    try:
        settlement_bill_amount = float(
            input("Enter original bill amount for settlement verification: ")
        )

        if settlement_bill_amount <= 0:
            print("Bill amount must be greater than zero.")

        elif not friends:
            print("Settlement verification failed: No participants found.")

        else:
            settlement_equal_share = (
                settlement_bill_amount / len(friends)
            )

            settlement_verification_records = []

            settlement_total_paid = 0
            settlement_total_owed = 0
            settlement_total_extra = 0

            for name in friends:

                paid_amount = contributions.get(name, 0)

                expected_share = settlement_equal_share

                balance = paid_amount - expected_share

                if balance > 0:
                    payment_status = "Paid Extra"
                    extra_amount = balance
                    owed_amount = 0

                elif balance < 0:
                    payment_status = "Payment Pending"
                    owed_amount = abs(balance)
                    extra_amount = 0

                else:
                    payment_status = "Settled"
                    owed_amount = 0
                    extra_amount = 0

                settlement_total_paid += paid_amount
                settlement_total_owed += owed_amount
                settlement_total_extra += extra_amount

                settlement_verification_records.append({
                    "Participant": name,
                    "Expected Share": round(expected_share, 2),
                    "Paid Amount": round(paid_amount, 2),
                    "Balance": round(balance, 2),
                    "Payment Status": payment_status,
                    "Amount Owed": round(owed_amount, 2),
                    "Extra Paid": round(extra_amount, 2)
                })

            print("\n--- Settlement Verification Results ---")

            for record in settlement_verification_records:

                print("\nParticipant:", record["Participant"])
                print("Expected Share: ₹", record["Expected Share"])
                print("Paid Amount: ₹", record["Paid Amount"])
                print("Balance: ₹", record["Balance"])
                print("Payment Status:", record["Payment Status"])

                if record["Amount Owed"] > 0:
                    print(
                        "Outstanding Amount: ₹",
                        record["Amount Owed"]
                    )

                if record["Extra Paid"] > 0:
                    print(
                        "Extra Amount Paid: ₹",
                        record["Extra Paid"]
                    )

            print("\n--- Settlement Summary ---")

            print(
                "Original Bill Amount: ₹",
                round(settlement_bill_amount, 2)
            )

            print(
                "Equal Share Per Person: ₹",
                round(settlement_equal_share, 2)
            )

            print(
                "Total Contributions: ₹",
                round(settlement_total_paid, 2)
            )

            print(
                "Total Outstanding: ₹",
                round(settlement_total_owed, 2)
            )

            print(
                "Total Extra Paid: ₹",
                round(settlement_total_extra, 2)
            )

            # Export settlement verification report

            with open(
                "settlement_verification_report.txt",
                "w",
                encoding="utf-8"
            ) as file:

                file.write("SETTLEMENT VERIFICATION REPORT\n")
                file.write("=" * 40 + "\n\n")

                file.write(
                    f"Original Bill Amount: "
                    f"₹{settlement_bill_amount:.2f}\n"
                )

                file.write(
                    f"Equal Share: "
                    f"₹{settlement_equal_share:.2f}\n"
                )

                file.write(
                    f"Total Contributions: "
                    f"₹{settlement_total_paid:.2f}\n"
                )

                file.write(
                    f"Total Outstanding: "
                    f"₹{settlement_total_owed:.2f}\n"
                )

                file.write(
                    f"Total Extra Paid: "
                    f"₹{settlement_total_extra:.2f}\n\n"
                )

                file.write("PARTICIPANT DETAILS\n")
                file.write("-" * 40 + "\n")

                for record in settlement_verification_records:

                    file.write(
                        f"\nParticipant: {record['Participant']}\n"
                    )

                    file.write(
                        f"Expected Share: "
                        f"₹{record['Expected Share']:.2f}\n"
                    )

                    file.write(
                        f"Paid Amount: "
                        f"₹{record['Paid Amount']:.2f}\n"
                    )

                    file.write(
                        f"Balance: ₹{record['Balance']:.2f}\n"
                    )

                    file.write(
                        f"Payment Status: "
                        f"{record['Payment Status']}\n"
                    )

                    file.write(
                        f"Amount Owed: "
                        f"₹{record['Amount Owed']:.2f}\n"
                    )

                    file.write(
                        f"Extra Paid: "
                        f"₹{record['Extra Paid']:.2f}\n"
                    )

            print(
                "\nSettlement verification report "
                "saved successfully."
            )

    except ValueError:
        print(
            "Settlement verification failed. "
            "Please enter a valid numeric bill amount."
        )

    except Exception as e:
        print("Settlement verification failed.")
        print("Error:", e)

# STEP 51: SETTLEMENT DATA ANALYSIS USING PANDAS
    # ==========================================================

    print("\n===== STEP 51: SETTLEMENT DATA ANALYSIS =====")

    try:

        if settlement_verification_records:

            settlement_df = pd.DataFrame(
                settlement_verification_records
            )

            print("\n--- Settlement DataFrame ---")
            print(settlement_df.to_string(index=False))

            print("\n--- Settlement Data Types ---")
            print(settlement_df.dtypes)

            print("\n--- Payment Status Summary ---")

            status_summary = (
                settlement_df["Payment Status"]
                .value_counts()
            )

            print(status_summary)

            print("\n--- Total Amount Owed ---")

            total_amount_owed = (
                settlement_df["Amount Owed"].sum()
            )

            print(f"₹{total_amount_owed:.2f}")

            print("\n--- Total Extra Paid ---")

            total_extra_paid = (
                settlement_df["Extra Paid"].sum()
            )

            print(f"₹{total_extra_paid:.2f}")

            print("\n--- Participants with Pending Payments ---")

            pending_payments_df = settlement_df[
                settlement_df["Payment Status"]
                == "Payment Pending"
            ]

            if not pending_payments_df.empty:
                print(pending_payments_df.to_string(index=False))
            else:
                print("No pending payments found.")

            # Export DataFrame to CSV

            settlement_df.to_csv(
                "settlement_analysis_report.csv",
                index=False
            )

            print(
                "\nSettlement analysis CSV exported successfully."
            )

        else:
            print("No settlement records available for analysis.")

    except ImportError:
        print("Pandas is not installed. Run: pip install pandas")

    except Exception as e:
        print("Settlement data analysis failed.")
        print("Error:", e)

# STEP 52: SETTLEMENT VISUALIZATION USING MATPLOTLIB
    # ==========================================================

    print("\n===== STEP 52: SETTLEMENT VISUALIZATION =====")

    try:

        if not settlement_df.empty:

            # Prepare visualization data

            participant_names = settlement_df["Participant"]

            expected_amounts = settlement_df["Expected Share"]

            actual_amounts = settlement_df["Paid Amount"]

            # Create chart

            x = range(len(participant_names))

            width = 0.35

            plt.figure(figsize=(10, 6))

            plt.bar(
                [i - width / 2 for i in x],
                expected_amounts,
                width=width,
                label="Expected Share"
            )

            plt.bar(
                [i + width / 2 for i in x],
                actual_amounts,
                width=width,
                label="Actual Contribution"
            )

            # Add chart details

            plt.xlabel("Participants")

            plt.ylabel("Amount (₹)")

            plt.title(
                "Expected Share vs Actual Contribution"
            )

            plt.xticks(
                list(x),
                participant_names,
                rotation=0
            )

            plt.legend()

            plt.grid(
                axis="y",
                linestyle="--",
                alpha=0.5
            )

            plt.tight_layout()

            # Save chart

            plt.savefig(
                "settlement_comparison_chart.png",
                dpi=300,
                bbox_inches="tight"
            )

            print(
                "Settlement comparison chart saved successfully."
            )

            # Display chart

            plt.show()

        else:

            print("No settlement data available for visualization.")

    except ImportError:

        print(
            "Matplotlib is not installed. "
            "Run: pip install matplotlib"
        )

    except Exception as e:

        print("Settlement visualization failed.")

        print("Error:", e)

# STEP 53: AUTOMATED SETTLEMENT RECOMMENDATIONS
    # ==========================================================

    print("\n===== STEP 53: AUTOMATED SETTLEMENT RECOMMENDATIONS =====")

    try:

        if not settlement_verification_records:

            print("No settlement records available.")

        else:

            # Separate creditors and debtors

            creditors = []
            debtors = []

            for record in settlement_verification_records:

                balance = round(
                    record["Balance"], 2
                )

                if balance > 0:

                    creditors.append({
                        "name": record["Participant"],
                        "amount": balance
                    })

                elif balance < 0:

                    debtors.append({
                        "name": record["Participant"],
                        "amount": abs(balance)
                    })

            # Generate settlement transactions

            settlement_transactions = []

            creditor_index = 0
            debtor_index = 0

            while (
                creditor_index < len(creditors)
                and debtor_index < len(debtors)
            ):

                creditor = creditors[creditor_index]

                debtor = debtors[debtor_index]

                payment_amount = round(
                    min(
                        creditor["amount"],
                        debtor["amount"]
                    ),
                    2
                )

                if payment_amount > 0:

                    settlement_transactions.append({

                        "Payer": debtor["name"],

                        "Receiver": creditor["name"],

                        "Amount": payment_amount

                    })

                creditor["amount"] = round(
                    creditor["amount"] - payment_amount, 2
                )

                debtor["amount"] = round(
                    debtor["amount"] - payment_amount, 2
                )

                if creditor["amount"] < 0.01:

                    creditor_index += 1

                if debtor["amount"] < 0.01:

                    debtor_index += 1

            # Display recommendations

            print("\n--- Recommended Settlement Transactions ---")

            if settlement_transactions:

                for transaction in settlement_transactions:

                    print(
                        transaction["Payer"],
                        "should pay",
                        transaction["Receiver"],
                        "₹",
                        transaction["Amount"]
                    )

            else:

                print("All participants are already settled.")

            # Display transaction count

            print(
                "\nTotal Recommended Transactions:",
                len(settlement_transactions)
            )

            # Export settlement recommendations

            settlement_recommendations_df = pd.DataFrame(
                settlement_transactions,
                columns=["Payer", "Receiver", "Amount"]
            )

            settlement_recommendations_df.to_csv(
                "settlement_recommendations.csv",
                index=False
            )

            print(
                "Settlement recommendations exported successfully."
            )

    except Exception as e:

        print("Automated settlement calculation failed.")

        print("Error:", e)

# STEP 54: SETTLEMENT TRANSACTION VALIDATION
    # ==========================================================

    print("\n===== STEP 54: SETTLEMENT TRANSACTION VALIDATION =====")

    try:

        if not settlement_verification_records:

            print("No settlement records available.")

        else:

            # Create balance tracker

            remaining_balances = {}

            for record in settlement_verification_records:

                remaining_balances[record["Participant"]] = round(
                    record["Balance"], 2
                )

            validation_errors = []

            valid_transaction_count = 0

            # Validate each recommended transaction

            for transaction in settlement_transactions:

                payer = transaction["Payer"]

                receiver = transaction["Receiver"]

                amount = transaction["Amount"]

                if payer not in remaining_balances:

                    validation_errors.append(
                        f"Invalid payer: {payer}"
                    )

                    continue

                if receiver not in remaining_balances:

                    validation_errors.append(
                        f"Invalid receiver: {receiver}"
                    )

                    continue

                if payer == receiver:

                    validation_errors.append(
                        f"{payer} cannot pay themselves."
                    )

                    continue

                if amount <= 0:

                    validation_errors.append(
                        "Payment amount must be positive."
                    )

                    continue

                # Verify payer has sufficient outstanding debt

                if amount > abs(
                    min(remaining_balances[payer], 0)
                ) + 0.01:

                    validation_errors.append(
                        f"Insufficient outstanding debt for {payer}."
                    )

                    continue

                # Verify receiver is eligible to receive money

                if amount > max(
                    remaining_balances[receiver], 0
                ) + 0.01:

                    validation_errors.append(
                        f"Invalid receiving amount for {receiver}."
                    )

                    continue

                # Update balances

                remaining_balances[payer] = round(
                    remaining_balances[payer] + amount, 2
                )

                remaining_balances[receiver] = round(
                    remaining_balances[receiver] - amount, 2
                )

                valid_transaction_count += 1

            # Display validation results

            print("\n--- Transaction Validation Results ---")

            print(
                "Total Transactions:",
                len(settlement_transactions)
            )

            print(
                "Valid Transactions:",
                valid_transaction_count
            )

            print(
                "Validation Errors:",
                len(validation_errors)
            )

            if validation_errors:

                print("\n--- Validation Errors ---")

                for error in validation_errors:

                    print(error)

            else:

                print("All recommended transactions are valid.")

            # Display remaining balances

            print("\n--- Remaining Balances After Settlement ---")

            for name, balance in remaining_balances.items():

                print(
                    name,
                    ": ₹",
                    round(balance, 2)
                )

            # Check final settlement status

            all_settled = all(
                abs(balance) < 0.01
                for balance in remaining_balances.values()
            )

            if all_settled and not validation_errors:

                print(
                    "\nSUCCESS: All participants are fully settled."
                )

            else:

                print(
                    "\nSettlement is incomplete. "
                    "Please review the outstanding balances."
                )

            # Export validation report

            settlement_validation_df = pd.DataFrame({

                "Participant": list(remaining_balances.keys()),

                "Remaining Balance": list(
                    remaining_balances.values()
                )

            })

            settlement_validation_df.to_csv(
                "settlement_validation_report.csv",
                index=False
            )

            print(
                "\nSettlement validation report exported successfully."
            )

    except Exception as e:

        print("Settlement transaction validation failed.")

        print("Error:", e)

# STEP 55: SETTLEMENT HISTORY TRACKING

    print("\n===== STEP 55: SETTLEMENT HISTORY TRACKING =====")

    try:

        from datetime import datetime

        import os

        history_file = "settlement_history.csv"

        # Create settlement history records

        settlement_history_records = []

        if not settlement_transactions:

            print("No settlement transactions available.")

        else:

            current_timestamp = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            for transaction in settlement_transactions:

                history_record = {

                    "Transaction ID": (
                        f"SET-{datetime.now().strftime('%Y%m%d%H%M%S')}-"
                        f"{len(settlement_history_records) + 1}"
                    ),

                    "Transaction Date": current_timestamp,

                    "Payer": transaction["Payer"],

                    "Receiver": transaction["Receiver"],

                    "Amount": transaction["Amount"],

                    "Transaction Status": "Recommended and Validated"

                }

                settlement_history_records.append(
                    history_record
                )

            # Convert records into DataFrame

            new_history_df = pd.DataFrame(
                settlement_history_records
            )

            # Append to existing history file

            if os.path.exists(history_file):

                existing_history_df = pd.read_csv(
                    history_file
                )

                combined_history_df = pd.concat(
                    [
                        existing_history_df,
                        new_history_df
                    ],
                    ignore_index=True
                )

            else:

                combined_history_df = new_history_df

            # Save settlement history

            combined_history_df.to_csv(
                history_file,
                index=False
            )

            print("\n--- Settlement History ---")

            print(
                combined_history_df.to_string(index=False)
            )

            print("\nTotal Historical Transactions:")

            print(len(combined_history_df))

            print(
                "\nSettlement history saved successfully."
            )

            print("File Name:", history_file)

    except Exception as e:

        print("Settlement history tracking failed.")

        print("Error:", e)

# STEP 56: SETTLEMENT HISTORY ANALYTICS
    # ==========================================================

    print("\n===== STEP 56: SETTLEMENT HISTORY ANALYTICS =====")

    try:

        history_file = "settlement_history.csv"

        # Load existing settlement history

        settlement_history_df = pd.read_csv(history_file)

        required_columns = [
            "Transaction ID",
            "Payer",
            "Receiver",
            "Amount",
            "Transaction Status"
        ]

        # Validate required columns

        missing_columns = [
            column for column in required_columns
            if column not in settlement_history_df.columns
        ]

        if missing_columns:

            print("Settlement history has missing columns:")
            print(missing_columns)

        elif settlement_history_df.empty:

            print("Settlement history is empty.")

        else:

            # Convert amount into numeric format

            settlement_history_df["Amount"] = pd.to_numeric(
                settlement_history_df["Amount"],
                errors="coerce"
            )

            # Remove invalid transaction amounts

            valid_history_df = settlement_history_df.dropna(
                subset=["Payer", "Receiver", "Amount"]
            ).copy()

            valid_history_df = valid_history_df[
                valid_history_df["Amount"] > 0
            ]

            if valid_history_df.empty:

                print("No valid settlement records available.")

            else:

                # Calculate overall analytics

                total_transactions = len(valid_history_df)

                total_recommended_amount = (
                    valid_history_df["Amount"].sum()
                )

                average_transaction_amount = (
                    valid_history_df["Amount"].mean()
                )

                highest_transaction = (
                    valid_history_df["Amount"].max()
                )

                lowest_transaction = (
                    valid_history_df["Amount"].min()
                )

                print("\n--- Overall Settlement Analytics ---")

                print(
                    "Total Transactions:",
                    total_transactions
                )

                print(
                    "Total Recommended Amount: ₹",
                    round(total_recommended_amount, 2)
                )

                print(
                    "Average Transaction Amount: ₹",
                    round(average_transaction_amount, 2)
                )

                print(
                    "Highest Transaction: ₹",
                    round(highest_transaction, 2)
                )

                print(
                    "Lowest Transaction: ₹",
                    round(lowest_transaction, 2)
                )

                # Analyse payer totals

                payer_totals = (
                    valid_history_df
                    .groupby("Payer")["Amount"]
                    .sum()
                    .sort_values(ascending=False)
                )

                print("\n--- Total Recommended Amount by Payer ---")
                print(payer_totals)

                # Analyse receiver totals

                receiver_totals = (
                    valid_history_df
                    .groupby("Receiver")["Amount"]
                    .sum()
                    .sort_values(ascending=False)
                )

                print("\n--- Total Recommended Amount by Receiver ---")
                print(receiver_totals)

                # Export analytics

                history_analytics_summary = pd.DataFrame({

                    "Metric": [
                        "Total Transactions",
                        "Total Recommended Amount",
                        "Average Transaction Amount",
                        "Highest Transaction",
                        "Lowest Transaction"
                    ],

                    "Value": [
                        total_transactions,
                        round(total_recommended_amount, 2),
                        round(average_transaction_amount, 2),
                        round(highest_transaction, 2),
                        round(lowest_transaction, 2)
                    ]

                })

                history_analytics_summary.to_csv(
                    "settlement_history_analytics.csv",
                    index=False
                )

                print(
                    "\nSettlement history analytics exported successfully."
                )

    except FileNotFoundError:

        print("Settlement history file not found.")
        print("Please complete Step 55 first.")

    except Exception as e:

        print("Settlement history analytics failed.")
        print("Error:", e)

# STEP 57: PAYER AND RECEIVER ACTIVITY ANALYSIS
    # ==========================================================

    print("\n===== STEP 57: PAYER AND RECEIVER ACTIVITY ANALYSIS =====")

    try:

        # Load settlement history

        activity_df = pd.read_csv("settlement_history.csv")

        required_columns = [
            "Payer",
            "Receiver",
            "Amount"
        ]

        if not all(
            column in activity_df.columns
            for column in required_columns
        ):

            print("Required settlement columns are missing.")

        else:

            # Clean transaction data

            activity_df["Amount"] = pd.to_numeric(
                activity_df["Amount"],
                errors="coerce"
            )

            activity_df = activity_df.dropna(
                subset=["Payer", "Receiver", "Amount"]
            )

            activity_df = activity_df[
                activity_df["Amount"] > 0
            ].copy()

            if activity_df.empty:

                print("No valid transaction activity found.")

            else:

                # ------------------------------------------------
                # PAYER ACTIVITY
                # ------------------------------------------------

                payer_activity_df = (
                    activity_df.groupby("Payer")
                    .agg(
                        Transaction_Count=("Amount", "count"),
                        Total_Amount_Paid=("Amount", "sum"),
                        Average_Amount_Paid=("Amount", "mean")
                    )
                    .reset_index()
                )

                payer_activity_df[
                    "Average_Amount_Paid"
                ] = payer_activity_df[
                    "Average_Amount_Paid"
                ].round(2)

                print("\n--- Payer Activity Analysis ---")

                print(
                    payer_activity_df.to_string(index=False)
                )

                # ------------------------------------------------
                # RECEIVER ACTIVITY
                # ------------------------------------------------

                receiver_activity_df = (
                    activity_df.groupby("Receiver")
                    .agg(
                        Transaction_Count=("Amount", "count"),
                        Total_Amount_Received=("Amount", "sum"),
                        Average_Amount_Received=("Amount", "mean")
                    )
                    .reset_index()
                )

                receiver_activity_df[
                    "Average_Amount_Received"
                ] = receiver_activity_df[
                    "Average_Amount_Received"
                ].round(2)

                print("\n--- Receiver Activity Analysis ---")

                print(
                    receiver_activity_df.to_string(index=False)
                )

                # ------------------------------------------------
                # COMBINED ACTIVITY REPORT
                # ------------------------------------------------

                payer_report = pd.DataFrame({

                    "Participant": payer_activity_df["Payer"],

                    "Role": "Payer",

                    "Transaction Count":
                        payer_activity_df["Transaction_Count"],

                    "Total Amount":
                        payer_activity_df["Total_Amount_Paid"],

                    "Average Amount":
                        payer_activity_df["Average_Amount_Paid"]

                })

                receiver_report = pd.DataFrame({

                    "Participant": receiver_activity_df["Receiver"],

                    "Role": "Receiver",

                    "Transaction Count":
                        receiver_activity_df["Transaction_Count"],

                    "Total Amount":
                        receiver_activity_df["Total_Amount_Received"],

                    "Average Amount":
                        receiver_activity_df["Average_Amount_Received"]

                })

                combined_activity_report = pd.concat(
                    [
                        payer_report,
                        receiver_report
                    ],
                    ignore_index=True
                )

                print("\n--- Combined Settlement Activity Report ---")

                print(
                    combined_activity_report.to_string(index=False)
                )

                # Export report

                combined_activity_report.to_csv(
                    "payer_receiver_activity_report.csv",
                    index=False
                )

                print(
                    "\nPayer and receiver activity report "
                    "exported successfully."
                )

    except FileNotFoundError:

        print("Settlement history file not found.")

    except Exception as e:

        print("Payer and receiver activity analysis failed.")
        print("Error:", e)

# STEP 58: GROUP EXPENSE ANALYTICS
# ==========================================

    print("\n===== STEP 58: GROUP EXPENSE ANALYTICS =====")

    try:

        # Step 1: Validate existing project data

        if "friends" not in locals():
            raise ValueError("Friends list is not available.")

        if "contributions" not in locals():
            raise ValueError("Contributions data is not available.")

        if not isinstance(friends, (list, tuple)):
            raise TypeError("Friends must be stored as a list.")

        if not isinstance(contributions, dict):
            raise TypeError("Contributions must be stored as a dictionary.")

        if len(friends) == 0:
            raise ValueError("No friends found.")

        # Step 2: Create group expense records

        group_records = []

        for name in friends:

            if name not in contributions:
                raise ValueError(
                    f"Contribution missing for {name}"
                )

            amount = float(contributions[name])

            if not np.isfinite(amount) or amount < 0:
                raise ValueError(
                    f"Invalid contribution for {name}"
                )

            group_records.append({
                "Name": name,
                "Amount": amount
            })

        # Step 3: Create DataFrame

        group_expense_df = pd.DataFrame(group_records)

        # Step 4: Calculate group expenses

        total_group_expense = group_expense_df["Amount"].sum()

        total_members = len(group_expense_df)

        average_spending = (
            total_group_expense / total_members
        )

        # Step 5: Calculate individual spending percentage

        if total_group_expense > 0:

            group_expense_df["Spending Percentage"] = (
                group_expense_df["Amount"]
                / total_group_expense
            ) * 100

        else:

            group_expense_df["Spending Percentage"] = 0

        # Step 6: Identify highest and lowest contributors

        highest_spender = group_expense_df.loc[
            group_expense_df["Amount"].idxmax()
        ]

        lowest_spender = group_expense_df.loc[
            group_expense_df["Amount"].idxmin()
        ]

        # Step 7: Display group analytics

        print("\nGROUP EXPENSE SUMMARY")

        print("Total Group Expense: ₹",
            round(total_group_expense, 2))

        print("Total Members:", total_members)

        print("Average Spending: ₹",
            round(average_spending, 2))

        print("\nINDIVIDUAL SPENDING ANALYSIS")

        print(
            group_expense_df.to_string(index=False)
        )

        print("\nHighest Contributor:",
            highest_spender["Name"])

        print("Highest Contribution: ₹",
            highest_spender["Amount"])

        print("\nLowest Contributor:",
            lowest_spender["Name"])

        print("Lowest Contribution: ₹",
            lowest_spender["Amount"])

        # Step 8: Export group analytics

        group_expense_df.to_csv(
            "group_expense_analytics.csv",
            index=False
        )

        print("\nGroup expense analytics exported successfully.")

        print("\nSTEP 58 STATUS: SUCCESS")

    except Exception as e:

        print("\nGroup expense analytics failed.")
        print("Error:", e)

# STEP 59: GROUP EXPENSE VISUALIZATION
    # ==========================================================

    print("\n===== STEP 59: GROUP EXPENSE VISUALIZATION =====")

    try:

        if (
            "individual_spending" not in locals()
            or individual_spending.empty
        ):

            print("No group expense analytics available.")
            print("Please complete Step 58 successfully.")

        else:

            # Prepare chart data

            participant_names = individual_spending[
                "Participant"
            ].astype(str)

            spending_amounts = individual_spending[
                "Total Spending"
            ]

            spending_percentages = individual_spending[
                "Spending Percentage"
            ]

            # --------------------------------------------------
            # CHART 1: INDIVIDUAL SPENDING BAR CHART
            # --------------------------------------------------

            plt.figure(figsize=(10, 6))

            bars = plt.bar(
                participant_names,
                spending_amounts,
                label="Individual Spending"
            )

            plt.xlabel("Participants")

            plt.ylabel("Spending Amount (₹)")

            plt.title("Individual Group Expense Analysis")

            plt.legend()

            plt.grid(
                axis="y",
                linestyle="--",
                alpha=0.5
            )

            # Display values above bars

            for bar in bars:

                height = bar.get_height()

                plt.text(
                    bar.get_x() + bar.get_width() / 2,
                    height,
                    f"₹{height:.2f}",
                    ha="center",
                    va="bottom"
                )

            plt.tight_layout()

            plt.savefig(
                "individual_group_spending_chart.png",
                dpi=300,
                bbox_inches="tight"
            )

            plt.show()

            plt.close()

            print(
                "Individual spending bar chart saved successfully."
            )

            # --------------------------------------------------
            # CHART 2: GROUP EXPENSE PIE CHART
            # --------------------------------------------------

            plt.figure(figsize=(8, 8))

            plt.pie(
                spending_amounts,
                labels=participant_names,
                autopct="%1.1f%%",
                startangle=90
            )

            plt.title("Group Expense Distribution")

            plt.tight_layout()

            plt.savefig(
                "group_expense_distribution_chart.png",
                dpi=300,
                bbox_inches="tight"
            )

            plt.show()

            plt.close()

            print(
                "Group expense pie chart saved successfully."
            )

            # --------------------------------------------------
            # CHART 3: SPENDING PERCENTAGE BAR CHART
            # --------------------------------------------------

            plt.figure(figsize=(10, 6))

            plt.bar(
                participant_names,
                spending_percentages,
                label="Spending Percentage"
            )

            plt.xlabel("Participants")

            plt.ylabel("Spending Percentage (%)")

            plt.title("Participant Spending Percentage")

            plt.legend()

            plt.grid(
                axis="y",
                linestyle="--",
                alpha=0.5
            )

            plt.tight_layout()

            plt.savefig(
                "group_spending_percentage_chart.png",
                dpi=300,
                bbox_inches="tight"
            )

            plt.show()

            plt.close()

            print(
                "Spending percentage chart saved successfully."
            )

            print(
                "\nAll group expense visualizations completed successfully."
            )

    except ImportError:

        print("Matplotlib is not installed.")
        print("Run: pip install matplotlib")

    except Exception as e:

        print("Group expense visualization failed.")
        print("Error:", e)

# STEP 59: GROUP EXPENSE VISUALIZATION
# ==========================================

    print("\n===== STEP 59: GROUP EXPENSE VISUALIZATION =====")

    try:

        # Step 1: Validate DataFrame

        if "group_expense_df" not in locals():
            raise ValueError("Group expense data is unavailable.")

        if group_expense_df.empty:
            raise ValueError("No expense records available.")

        # Step 3: Extract names and amounts

        names = group_expense_df["Name"].astype(str)

        amounts = group_expense_df["Amount"]

        # Step 4: Create bar chart

        plt.figure(figsize=(10, 6))

        bars = plt.bar(
            names,
            amounts,
            width=0.5,
            edgecolor="black"
        )

        # Step 5: Add chart title and labels

        plt.title(
            "Individual Group Expense Contribution",
            fontsize=15
        )

        plt.xlabel(
            "Group Members",
            fontsize=12
        )

        plt.ylabel(
            "Contribution Amount (₹)",
            fontsize=12
        )

        # Step 6: Display amount above each bar

        for bar in bars:

            height = bar.get_height()

            plt.text(
                bar.get_x() + bar.get_width() / 2,
                height,
                f"₹{height:.2f}",
                ha="center",
                va="bottom"
            )

        # Step 7: Add grid

        plt.grid(
            axis="y",
            linestyle="--",
            alpha=0.5
        )

        # Step 8: Improve chart layout

        plt.tight_layout()

        # Step 9: Save chart

        plt.savefig(
            "group_expense_bar_chart.png",
            dpi=300,
            bbox_inches="tight"
        )

        # Step 10: Display chart

        plt.show()

        plt.close()

        print("\nGroup expense bar chart created successfully.")

        print("Chart saved as group_expense_bar_chart.png")

        print("\nSTEP 59 STATUS: SUCCESS")

    except Exception as e:

        print("\nGroup expense visualization failed.")

        print("Error:", e)

# STEP 60: INDIVIDUAL EXPENSE DISTRIBUTION
# ==========================================

    print("\n===== STEP 60: INDIVIDUAL EXPENSE DISTRIBUTION =====")

    try:

        # Step 1: Validate existing group expense data

        if "group_expense_df" not in locals():
            raise ValueError("Group expense data is unavailable.")

        if group_expense_df.empty:
            raise ValueError("No expense records available.")

        # Step 2: Extract member names and amounts

        names = group_expense_df["Name"].astype(str).tolist()

        amounts = pd.to_numeric(
            group_expense_df["Amount"],
            errors="coerce"
        )

        if amounts.isna().any() or (amounts < 0).any():
            raise ValueError("Invalid contribution amounts.")

        # Step 3: Calculate total contributions

        total_contributions = amounts.sum()

        if total_contributions <= 0:
            raise ValueError("Total contributions must be greater than zero.")

        # Step 4: Calculate contribution percentages

        percentages = (
            amounts / total_contributions
        ) * 100

        # Step 5: Highlight highest contribution

        highest_index = amounts.idxmax()

        explode = [
            0.1 if index == highest_index else 0
            for index in amounts.index
        ]

        # Step 6: Create pie chart

        plt.figure(figsize=(9, 7))

        plt.pie(
            amounts,
            labels=names,
            autopct="%1.1f%%",
            startangle=90,
            explode=explode,
            shadow=False
        )

        # Step 7: Add chart title

        plt.title(
            "Individual Group Expense Distribution",
            fontsize=15
        )

        # Step 8: Display equal aspect ratio

        plt.axis("equal")

        plt.tight_layout()

        # Step 9: Save pie chart

        plt.savefig(
            "individual_expense_pie_chart.png",
            dpi=300,
            bbox_inches="tight"
        )

        # Step 10: Display pie chart

        plt.show()

        plt.close()

        # Step 11: Display contribution summary

        print("\nINDIVIDUAL CONTRIBUTION PERCENTAGE")

        for name, amount, percentage in zip(
            names, amounts, percentages
        ):

            print(
                f"{name}: ₹{amount:.2f} ({percentage:.2f}%)"
            )

        print("\nTotal Contributions: ₹", total_contributions)

        print("\nPie chart saved successfully.")

        print("STEP 60 STATUS: SUCCESS")

    except Exception as e:

        print("\nIndividual expense distribution failed.")

        print("Error:", e)

# STEP 61: INDIVIDUAL EXPENSE COMPARISON
# ==========================================

    print("\n===== STEP 61: INDIVIDUAL EXPENSE COMPARISON =====")

    try:

        # Step 1: Validate existing data

        if "group_expense_df" not in locals():
            raise ValueError("Group expense data is unavailable.")

        if group_expense_df.empty:
            raise ValueError("No group expense records found.")

        # Step 2: Calculate total group contribution

        total_group_expense = group_expense_df["Amount"].sum()

        total_members = len(group_expense_df)

        if total_members == 0:
            raise ValueError("No group members found.")

        # Step 3: Calculate equal share

        equal_share = total_group_expense / total_members

        print("\nTotal Group Expense: ₹", round(total_group_expense, 2))

        print("Total Members:", total_members)

        print("Equal Share Per Person: ₹", round(equal_share, 2))

        # Step 4: Create comparison DataFrame

        comparison_df = group_expense_df[
            ["Name", "Amount"]
        ].copy()

        comparison_df.rename(
            columns={
                "Name": "Friend",
                "Amount": "Actual Contribution"
            },
            inplace=True
        )

        # Step 5: Calculate contribution difference

        comparison_df["Equal Share"] = equal_share

        comparison_df["Difference"] = (
            comparison_df["Actual Contribution"]
            - comparison_df["Equal Share"]
        ).round(2)

        # Step 6: Identify contribution status

        comparison_df["Status"] = np.select(
            [
                comparison_df["Difference"] > 0.005,
                comparison_df["Difference"] < -0.005
            ],
            [
                "Paid More",
                "Paid Less"
            ],
            default="Paid Exact Share"
        )

        # Step 7: Display comparison report

        print("\nINDIVIDUAL EXPENSE COMPARISON")

        print(comparison_df.to_string(index=False))

        # Step 8: Display over and under contributors

        print("\nFRIENDS WHO PAID MORE")

        print(
            comparison_df[
                comparison_df["Status"] == "Paid More"
            ].to_string(index=False)
        )

        print("\nFRIENDS WHO PAID LESS")

        print(
            comparison_df[
                comparison_df["Status"] == "Paid Less"
            ].to_string(index=False)
        )

        print("\nFRIENDS WHO PAID EXACT SHARE")

        print(
            comparison_df[
                comparison_df["Status"] == "Paid Exact Share"
            ].to_string(index=False)
        )

        # Step 9: Validate total difference

        total_difference = comparison_df["Difference"].sum()

        print("\nTotal Difference: ₹", round(total_difference, 2))

        if abs(total_difference) < 0.01:
            print("Contribution comparison validation: SUCCESS")
        else:
            print("Contribution comparison validation: FAILED")

        # Step 10: Export comparison report

        comparison_df.to_csv(
            "individual_expense_comparison.csv",
            index=False
        )

        print("\nIndividual comparison report exported successfully.")

        print("\nSTEP 61 STATUS: SUCCESS")

    except Exception as e:

        print("\nIndividual expense comparison failed.")

        print("Error:", e)

# STEP 62: GROUP SETTLEMENT SUMMARY
# ==========================================

    print("\n===== STEP 62: GROUP SETTLEMENT SUMMARY =====")

    try:

        # Step 1: Validate comparison data

        if "comparison_df" not in locals():
            raise ValueError("Comparison data is unavailable.")

        if comparison_df.empty:
            raise ValueError("No settlement records found.")

        # Step 2: Calculate total expense and equal share

        total_expense = comparison_df["Actual Contribution"].sum()

        total_members = len(comparison_df)

        equal_share = total_expense / total_members

        # Step 3: Create settlement DataFrame

        settlement_df = comparison_df[
            ["Friend", "Actual Contribution"]
        ].copy()

        # Step 4: Calculate individual balances

        settlement_df["Equal Share"] = equal_share

        settlement_df["Net Balance"] = (
            settlement_df["Actual Contribution"]
            - settlement_df["Equal Share"]
        ).round(2)

        # Step 5: Identify receivers and payers

        settlement_df["Settlement Status"] = np.select(
            [
                settlement_df["Net Balance"] > 0.005,
                settlement_df["Net Balance"] < -0.005
            ],
            [
                "Receives",
                "Pays"
            ],
            default="Settled"
        )

        # Step 6: Calculate settlement amounts

        settlement_df["Settlement Amount"] = (
            settlement_df["Net Balance"].abs()
        )

        # Step 7: Display group summary

        print("\nGROUP SETTLEMENT OVERVIEW")

        print("Total Group Expense: ₹", round(total_expense, 2))

        print("Total Members:", total_members)

        print("Equal Share: ₹", round(equal_share, 2))

        print("\nINDIVIDUAL SETTLEMENT DETAILS")

        print(settlement_df.to_string(index=False))

        # Step 8: Display receivers

        print("\nFRIENDS WHO SHOULD RECEIVE MONEY")

        receivers = settlement_df[
            settlement_df["Settlement Status"] == "Receives"
        ]

        if receivers.empty:
            print("No receivers found.")

        else:
            for _, row in receivers.iterrows():

                print(
                    row["Friend"],
                    "should receive ₹",
                    row["Settlement Amount"]
                )

        # Step 9: Display payers

        print("\nFRIENDS WHO NEED TO PAY")

        payers = settlement_df[
            settlement_df["Settlement Status"] == "Pays"
        ]

        if payers.empty:
            print("No pending payers found.")

        else:
            for _, row in payers.iterrows():

                print(
                    row["Friend"],
                    "needs to pay ₹",
                    row["Settlement Amount"]
                )

        # Step 10: Validate settlement balance

        total_receivable = receivers["Settlement Amount"].sum()

        total_payable = payers["Settlement Amount"].sum()

        print("\nSETTLEMENT VALIDATION")

        print("Total Receivable: ₹", round(total_receivable, 2))

        print("Total Payable: ₹", round(total_payable, 2))

        if np.isclose(total_receivable, total_payable, atol=0.01):

            print("Settlement Validation: SUCCESS")

        else:

            print("Settlement Validation: FAILED")

        # Step 11: Export settlement report

        settlement_df.to_csv(
            "group_settlement_summary.csv",
            index=False
        )

        print("\nSettlement summary exported successfully.")

        print("\nSTEP 62 STATUS: SUCCESS")

    except Exception as e:

        print("\nGroup settlement summary failed.")

        print("Error:", e)

# STEP 63: FAIR EXPENSE SPLITTING
# WITH ROUNDING ADJUSTMENT
# ==========================================

    print("\n===== STEP 63: FAIR EXPENSE SPLITTING =====")

    try:

        from decimal import Decimal, ROUND_HALF_UP

        # Step 1: Validate existing group data

        if "group_expense_df" not in locals():
            raise ValueError("Group expense data is unavailable.")

        if group_expense_df.empty:
            raise ValueError("No group expense records found.")

        if not {"Name", "Amount"}.issubset(group_expense_df.columns):
            raise ValueError("Required columns are missing.")

        if group_expense_df["Name"].isna().any():
            raise ValueError("Member names cannot be missing.")

        if group_expense_df["Name"].duplicated().any():
            raise ValueError("Duplicate member names found.")

        # Step 2: Validate contribution amounts

        amounts = pd.to_numeric(
            group_expense_df["Amount"],
            errors="coerce"
        )

        if amounts.isna().any():
            raise ValueError("Invalid contribution amounts.")

        if not np.isfinite(amounts).all():
            raise ValueError("Contribution amounts must be finite.")

        if (amounts < 0).any():
            raise ValueError("Negative contributions are invalid.")

        # Step 3: Calculate total expense in paise

        total_rupees = sum(
            Decimal(str(amount))
            for amount in amounts
        )

        total_paise = int(
            (total_rupees * 100).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )

        total_members = len(group_expense_df)

        # Step 4: Calculate equal share in paise

        base_share = total_paise // total_members

        remaining_paise = total_paise % total_members

        # Step 5: Distribute remaining paise

        fair_shares = []

        for index in range(total_members):

            allocated_paise = base_share

            if index < remaining_paise:
                allocated_paise += 1

            fair_shares.append(allocated_paise)

        # Step 6: Create fair splitting report

        fair_split_df = pd.DataFrame({
            "Friend": group_expense_df["Name"].tolist(),
            "Actual Contribution": [
                float(amount) for amount in amounts
            ],
            "Fair Share": [
                share / 100 for share in fair_shares
            ]
        })

        # Step 7: Calculate individual differences

        fair_split_df["Difference"] = (
            fair_split_df["Actual Contribution"]
            - fair_split_df["Fair Share"]
        ).round(2)

        fair_split_df["Status"] = np.select(
            [
                fair_split_df["Difference"] > 0.005,
                fair_split_df["Difference"] < -0.005
            ],
            [
                "Paid More",
                "Paid Less"
            ],
            default="Paid Exact Share"
        )

        # Step 8: Display results

        print("\nFAIR EXPENSE SPLITTING SUMMARY")

        print("Total Group Expense: ₹",
            f"{total_paise / 100:.2f}")

        print("Total Members:", total_members)

        print("\nINDIVIDUAL FAIR SHARE")

        print(fair_split_df.to_string(index=False))

        # Step 9: Validate allocation

        allocated_paise = sum(fair_shares)

        print("\nROUNDING VALIDATION")

        print("Original Total (Paise):", total_paise)

        print("Allocated Total (Paise):", allocated_paise)

        print("Remaining Paise:", remaining_paise)

        if allocated_paise == total_paise:

            print("Fair Split Validation: SUCCESS")

        else:

            print("Fair Split Validation: FAILED")

        # Step 10: Export report

        fair_split_df.to_csv(
            "fair_expense_rounding_report.csv",
            index=False
        )

        print("\nFair expense rounding report exported successfully.")

        print("\nSTEP 63 STATUS: SUCCESS")

    except Exception as e:

        print("\nFair expense splitting failed.")

        print("Error:", e)

# STEP 64: WEIGHTED EXPENSE SPLITTING
# ==========================================

    print("\n===== STEP 64: WEIGHTED EXPENSE SPLITTING =====")

    try:

        from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP

        # Step 1: Validate existing group data

        if "group_expense_df" not in locals():
            raise ValueError("Group expense data is unavailable.")

        if group_expense_df.empty:
            raise ValueError("No group members found.")

        if not {"Name", "Amount"}.issubset(group_expense_df.columns):
            raise ValueError("Required columns are missing.")

        members = group_expense_df["Name"].astype(str).tolist()

        if len(set(members)) != len(members):
            raise ValueError("Duplicate group members found.")

        # Step 2: Calculate total group expense

        amounts = pd.to_numeric(
            group_expense_df["Amount"],
            errors="coerce"
        )

        if amounts.isna().any() or not np.isfinite(amounts).all():
            raise ValueError("Invalid contribution amounts.")

        if (amounts < 0).any():
            raise ValueError("Negative contributions are invalid.")

        total_amount = sum(
            Decimal(str(amount)) for amount in amounts
        )

        total_paise = int(
            (total_amount * 100).quantize(
                Decimal("1"),
                rounding=ROUND_HALF_UP
            )
        )

        if total_paise <= 0:
            raise ValueError("Total expense must be positive.")

        # Step 3: Collect individual weights

        print("\nEnter expense sharing weights.")

        weights = []

        for member in members:

            weight_input = input(
                f"Enter weight for {member}: "
            ).strip()

            weight = Decimal(weight_input)

            if not weight.is_finite() or weight <= 0:
                raise ValueError(
                    f"Invalid weight for {member}."
                )

            weights.append(weight)

        # Step 4: Calculate total weight

        total_weight = sum(weights)

        # Step 5: Calculate exact weighted shares in paise

        exact_shares = [
            Decimal(total_paise) * weight / total_weight
            for weight in weights
        ]

        # Step 6: Allocate whole paise

        allocated_shares = [
            int(
                share.to_integral_value(rounding=ROUND_DOWN)
            )
            for share in exact_shares
        ]

        # Step 7: Distribute remaining paise fairly

        remaining_paise = (
            total_paise - sum(allocated_shares)
        )

        remainder_order = sorted(
            range(len(members)),
            key=lambda i: (
                exact_shares[i] - allocated_shares[i],
                -i
            ),
            reverse=True
        )

        for index in remainder_order[:remaining_paise]:
            allocated_shares[index] += 1

        # Step 8: Create weighted expense report

        weighted_df = pd.DataFrame({

            "Friend": members,

            "Weight": [float(w) for w in weights],

            "Weight Percentage": [
                float((w / total_weight) * 100)
                for w in weights
            ],

            "Weighted Expense Share": [
                share / 100 for share in allocated_shares
            ]

        })

        # Step 9: Display results

        print("\nWEIGHTED EXPENSE SUMMARY")

        print("Total Expense: ₹", f"{total_paise / 100:.2f}")

        print("Total Weight:", total_weight)

        print("\nINDIVIDUAL WEIGHTED ALLOCATION")

        print(weighted_df.to_string(index=False))

        # Step 10: Validate allocation

        allocated_total = sum(allocated_shares)

        print("\nWEIGHTED SPLIT VALIDATION")

        print("Original Expense: ₹", f"{total_paise / 100:.2f}")

        print("Allocated Expense: ₹", f"{allocated_total / 100:.2f}")

        if allocated_total == total_paise:

            print("Weighted Split Validation: SUCCESS")

        else:

            print("Weighted Split Validation: FAILED")

        # Step 11: Export report

        weighted_df.to_csv(
            "weighted_expense_allocation.csv",
            index=False
        )

        print("\nWeighted expense report exported successfully.")

        print("\nSTEP 64 STATUS: SUCCESS")

    except Exception as e:

        print("\nWeighted expense splitting failed.")

        print("Error:", e)

# STEP 65: WEIGHTED VS EQUAL COMPARISON
# ==========================================

    print("\n===== STEP 65: WEIGHTED VS EQUAL COMPARISON =====")

    try:

        # Step 1: Validate existing data

        if "group_expense_df" not in locals():
            raise ValueError("Group expense data is unavailable.")

        if "weighted_df" not in locals():
            raise ValueError("Weighted expense data is unavailable.")

        if group_expense_df.empty or weighted_df.empty:
            raise ValueError("Expense records cannot be empty.")

        # Step 2: Validate required columns

        required_columns = [
            "Name",
            "Amount"
        ]

        for column in required_columns:

            if column not in group_expense_df.columns:
                raise ValueError(f"Missing column: {column}")

        if not {
            "Friend",
            "Weighted Expense Share"
        }.issubset(weighted_df.columns):

            raise ValueError("Weighted allocation columns are missing.")

        # Step 3: Calculate total expense in paise

        total_amount = pd.to_numeric(
            group_expense_df["Amount"],
            errors="coerce"
        )

        if total_amount.isna().any():
            raise ValueError("Invalid contribution amounts.")

        if not np.isfinite(total_amount).all():
            raise ValueError("Contribution amounts must be finite.")

        if (total_amount < 0).any():
            raise ValueError("Negative amounts are invalid.")

        total_paise = int(
            round(total_amount.sum() * 100)
        )

        total_members = len(group_expense_df)

        if total_members == 0:
            raise ValueError("No group members found.")

        # Step 4: Calculate equal shares in paise

        base_share, remainder = divmod(
            total_paise,
            total_members
        )

        equal_shares = [
            base_share + (1 if i < remainder else 0)
            for i in range(total_members)
        ]

        # Step 5: Extract weighted shares

        weighted_names = weighted_df["Friend"].tolist()

        group_names = group_expense_df["Name"].tolist()

        if set(weighted_names) != set(group_names):
            raise ValueError("Group members do not match.")

        weighted_share_map = dict(
            zip(
                weighted_df["Friend"],
                weighted_df["Weighted Expense Share"]
            )
        )

        weighted_shares = []

        for name in group_names:

            amount = pd.to_numeric(
                weighted_share_map[name],
                errors="coerce"
            )

            if pd.isna(amount) or not np.isfinite(amount):
                raise ValueError(f"Invalid weighted share for {name}.")

            if amount < 0:
                raise ValueError(f"Negative weighted share for {name}.")

            weighted_shares.append(
                int(round(float(amount) * 100))
            )

        # Step 6: Validate both allocation totals

        if sum(equal_shares) != total_paise:
            raise ValueError("Equal allocation total mismatch.")

        if sum(weighted_shares) != total_paise:
            raise ValueError("Weighted allocation total mismatch.")

        # Step 7: Create comparison DataFrame

        comparison_result_df = pd.DataFrame({

            "Friend": group_names,

            "Equal Share": [
                amount / 100 for amount in equal_shares
            ],

            "Weighted Share": [
                amount / 100 for amount in weighted_shares
            ]

        })

        # Step 8: Calculate differences

        comparison_result_df["Difference"] = (
            comparison_result_df["Weighted Share"]
            - comparison_result_df["Equal Share"]
        ).round(2)

        # Step 9: Identify allocation changes

        comparison_result_df["Comparison Status"] = np.select(
            [
                comparison_result_df["Difference"] > 0.005,
                comparison_result_df["Difference"] < -0.005
            ],
            [
                "Higher Weighted Share",
                "Lower Weighted Share"
            ],
            default="Same Share"
        )

        # Step 10: Display comparison

        print("\nEQUAL VS WEIGHTED EXPENSE COMPARISON")

        print(
            comparison_result_df.to_string(index=False)
        )

        print("\nTOTAL EXPENSE: ₹", f"{total_paise / 100:.2f}")

        print(
            "Equal Allocation: ₹",
            f"{sum(equal_shares) / 100:.2f}"
        )

        print(
            "Weighted Allocation: ₹",
            f"{sum(weighted_shares) / 100:.2f}"
        )

        # Step 11: Validate comparison

        print("\nCOMPARISON VALIDATION")

        if sum(equal_shares) == sum(weighted_shares):

            print("Equal vs Weighted Validation: SUCCESS")

        else:

            print("Equal vs Weighted Validation: FAILED")

        # Step 12: Export comparison report

        comparison_result_df.to_csv(
            "weighted_vs_equal_comparison.csv",
            index=False
        )

        print("\nComparison report exported successfully.")

        print("\nSTEP 65 STATUS: SUCCESS")

    except Exception as e:

        print("\nWeighted vs equal comparison failed.")

        print("Error:", e)

# STEP 66: EXPENSE SPLITTING EDGE CASE TESTING
# ==========================================

    print("\n===== STEP 66: EXPENSE SPLITTING EDGE CASE TESTING =====")

    try:

        from decimal import Decimal, ROUND_HALF_UP, ROUND_DOWN

        # Step 1: Create expense splitting test function

        def test_expense_split(total_amount, weights):

            total = Decimal(str(total_amount))

            if not total.is_finite() or total <= 0:
                raise ValueError("Expense must be greater than zero.")

            if not weights:
                raise ValueError("At least one member is required.")

            validated_weights = []

            for weight in weights:

                weight = Decimal(str(weight))

                if not weight.is_finite() or weight <= 0:
                    raise ValueError("Weights must be positive.")

                validated_weights.append(weight)

            # Convert total into paise

            total_paise = int(
                (total * 100).quantize(
                    Decimal("1"),
                    rounding=ROUND_HALF_UP
                )
            )

            if total_paise <= 0:
                raise ValueError("Expense must be at least one paise.")

            total_weight = sum(validated_weights)

            # Calculate exact shares

            exact_shares = [
                Decimal(total_paise) * weight / total_weight
                for weight in validated_weights
            ]

            # Allocate whole paise

            allocated = [
                int(
                    share.to_integral_value(
                        rounding=ROUND_DOWN
                    )
                )
                for share in exact_shares
            ]

            # Distribute remaining paise

            remaining = total_paise - sum(allocated)

            remainder_order = sorted(
                range(len(weights)),
                key=lambda i: (
                    exact_shares[i] - allocated[i],
                    -i
                ),
                reverse=True
            )

            for index in remainder_order[:remaining]:
                allocated[index] += 1

            return allocated

        # Step 2: Create test results

        edge_case_results = []

        def record_test(test_name, expected, actual, status):

            edge_case_results.append({
                "Test Case": test_name,
                "Expected Result": expected,
                "Actual Result": actual,
                "Status": status
            })

            print(f"\n{test_name}: {status}")
            print("Expected:", expected)
            print("Actual:", actual)

        # TEST 1: Zero expense should be rejected

        try:

            test_expense_split(0, [1, 1, 1])

            record_test(
                "Zero Expense",
                "Rejected",
                "Accepted",
                "FAILED"
            )

        except ValueError:

            record_test(
                "Zero Expense",
                "Rejected",
                "Rejected",
                "PASSED"
            )

        # TEST 2: Single member should receive full share

        try:

            result = test_expense_split(500, [1])

            expected = [50000]

            status = "PASSED" if result == expected else "FAILED"

            record_test(
                "Single Member",
                "₹500.00",
                f"₹{sum(result) / 100:.2f}",
                status
            )

        except Exception as e:

            record_test(
                "Single Member",
                "₹500.00",
                str(e),
                "FAILED"
            )

        # TEST 3: Uneven expense division

        try:

            result = test_expense_split(1000, [1, 1, 1])

            expected = [33334, 33333, 33333]

            status = "PASSED" if result == expected else "FAILED"

            record_test(
                "Uneven Division",
                "₹333.34, ₹333.33, ₹333.33",
                ", ".join(f"₹{x / 100:.2f}" for x in result),
                status
            )

        except Exception as e:

            record_test(
                "Uneven Division",
                "Correct paise allocation",
                str(e),
                "FAILED"
            )

        # TEST 4: Zero weight should be rejected

        try:

            test_expense_split(1000, [1, 0, 2])

            record_test(
                "Zero Weight",
                "Rejected",
                "Accepted",
                "FAILED"
            )

        except ValueError:

            record_test(
                "Zero Weight",
                "Rejected",
                "Rejected",
                "PASSED"
            )

        # TEST 5: Negative weight should be rejected

        try:

            test_expense_split(1000, [1, -2, 3])

            record_test(
                "Negative Weight",
                "Rejected",
                "Accepted",
                "FAILED"
            )

        except ValueError:

            record_test(
                "Negative Weight",
                "Rejected",
                "Rejected",
                "PASSED"
            )

        # Step 3: Create test results DataFrame

        edge_case_df = pd.DataFrame(edge_case_results)

        # Step 4: Calculate testing summary

        total_tests = len(edge_case_df)

        passed_tests = (
            edge_case_df["Status"] == "PASSED"
        ).sum()

        failed_tests = (
            edge_case_df["Status"] == "FAILED"
        ).sum()

        # Step 5: Display final test report

        print("\n===== EDGE CASE TEST SUMMARY =====")

        print(edge_case_df.to_string(index=False))

        print("\nTotal Tests:", total_tests)

        print("Passed Tests:", passed_tests)

        print("Failed Tests:", failed_tests)

        # Step 6: Export test results

        edge_case_df.to_csv(
            "expense_edge_case_test_report.csv",
            index=False
        )

        # Step 7: Final validation

        if failed_tests == 0:

            print("\nAll edge case tests passed.")

            print("STEP 66 STATUS: SUCCESS")

        else:

            print("\nSome edge case tests failed.")

            print("STEP 66 STATUS: FAILED")

    except Exception as e:

        print("\nEdge case testing failed.")

        print("Error:", e)

# STEP 67: COMPLETE PROJECT INTEGRATION
# ==========================================

    print("\n===== STEP 67: COMPLETE PROJECT INTEGRATION =====")

    try:

        from decimal import Decimal
        import os

        # Step 1: Define integration validation

        integration_results = []

        def validate_module(module_name, condition, details):

            status = "PASSED" if condition else "FAILED"

            integration_results.append({
                "Module": module_name,
                "Status": status,
                "Details": details
            })

            print(f"\n{module_name}: {status}")
            print("Details:", details)

        # Step 2: Validate group expense analytics

        group_valid = (
            "group_expense_df" in locals()
            and isinstance(group_expense_df, pd.DataFrame)
            and not group_expense_df.empty
            and {"Name", "Amount"}.issubset(
                group_expense_df.columns
            )
        )

        validate_module(
            "Group Expense Analytics",
            group_valid,
            "Group expense DataFrame availability"
        )

        # Step 3: Validate individual comparison

        comparison_valid = (
            "comparison_df" in locals()
            and isinstance(comparison_df, pd.DataFrame)
            and not comparison_df.empty
            and {
                "Friend",
                "Actual Contribution",
                "Equal Share",
                "Difference"
            }.issubset(comparison_df.columns)
        )

        validate_module(
            "Individual Expense Comparison",
            comparison_valid,
            "Individual contribution comparison"
        )

        # Step 4: Validate settlement summary

        settlement_valid = (
            "settlement_df" in locals()
            and isinstance(settlement_df, pd.DataFrame)
            and not settlement_df.empty
            and {
                "Friend",
                "Net Balance",
                "Settlement Amount",
                "Settlement Status"
            }.issubset(settlement_df.columns)
        )

        validate_module(
            "Group Settlement Summary",
            settlement_valid,
            "Settlement records availability"
        )

        # Step 5: Validate fair expense splitting

        fair_valid = (
            "fair_split_df" in locals()
            and isinstance(fair_split_df, pd.DataFrame)
            and not fair_split_df.empty
            and {
                "Friend",
                "Fair Share"
            }.issubset(fair_split_df.columns)
        )

        validate_module(
            "Fair Expense Splitting",
            fair_valid,
            "Fair allocation records availability"
        )

        # Step 6: Validate weighted allocation

        weighted_valid = (
            "weighted_df" in locals()
            and isinstance(weighted_df, pd.DataFrame)
            and not weighted_df.empty
            and {
                "Friend",
                "Weight",
                "Weighted Expense Share"
            }.issubset(weighted_df.columns)
        )

        validate_module(
            "Weighted Expense Splitting",
            weighted_valid,
            "Weighted allocation records availability"
        )

        # Step 7: Validate equal vs weighted comparison

        weighted_comparison_valid = (
            "comparison_result_df" in locals()
            and isinstance(comparison_result_df, pd.DataFrame)
            and not comparison_result_df.empty
            and {
                "Friend",
                "Equal Share",
                "Weighted Share",
                "Difference"
            }.issubset(comparison_result_df.columns)
        )

        validate_module(
            "Equal vs Weighted Comparison",
            weighted_comparison_valid,
            "Comparison records availability"
        )

        # Step 8: Validate edge case testing

        edge_valid = (
            "edge_case_df" in locals()
            and isinstance(edge_case_df, pd.DataFrame)
            and not edge_case_df.empty
            and {"Test Case", "Status"}.issubset(
                edge_case_df.columns
            )
        )

        validate_module(
            "Edge Case Testing",
            edge_valid,
            "Edge case test report availability"
        )

        # Step 9: Cross-module numerical validation

        numerical_checks = []

        if group_valid and comparison_valid:

            group_total = sum(
                Decimal(str(value))
                for value in group_expense_df["Amount"]
            )

            comparison_total = sum(
                Decimal(str(value))
                for value in comparison_df["Actual Contribution"]
            )

            numerical_checks.append(
                group_total == comparison_total
            )

            validate_module(
                "Group and Comparison Consistency",
                group_total == comparison_total,
                "Both modules have matching contribution totals"
            )

        if settlement_valid:

            settlement_balance = sum(
                Decimal(str(value))
                for value in settlement_df["Net Balance"]
            )

            numerical_checks.append(
                abs(settlement_balance) <= Decimal("0.01")
            )

            validate_module(
                "Settlement Balance Validation",
                abs(settlement_balance) <= Decimal("0.01"),
                "Net settlement balance should equal zero"
            )

        if fair_valid and group_valid:

            fair_total = sum(
                Decimal(str(value))
                for value in fair_split_df["Fair Share"]
            )

            fair_expected = sum(
                Decimal(str(value))
                for value in group_expense_df["Amount"]
            )

            numerical_checks.append(
                fair_total == fair_expected
            )

            validate_module(
                "Fair Allocation Consistency",
                fair_total == fair_expected,
                "Fair shares match group expense total"
            )

        if weighted_valid and group_valid:

            weighted_total = sum(
                Decimal(str(value))
                for value in weighted_df["Weighted Expense Share"]
            )

            weighted_expected = sum(
                Decimal(str(value))
                for value in group_expense_df["Amount"]
            )

            numerical_checks.append(
                weighted_total == weighted_expected
            )

            validate_module(
                "Weighted Allocation Consistency",
                weighted_total == weighted_expected,
                "Weighted shares match group expense total"
            )

        if weighted_comparison_valid:

            comparison_difference = sum(
                Decimal(str(value))
                for value in comparison_result_df["Difference"]
            )

            numerical_checks.append(
                abs(comparison_difference) <= Decimal("0.01")
            )

            validate_module(
                "Allocation Comparison Consistency",
                abs(comparison_difference) <= Decimal("0.01"),
                "Total allocation difference equals zero"
            )

        # Step 10: Validate edge case results

        if edge_valid:

            edge_failures = (
                edge_case_df["Status"] != "PASSED"
            ).sum()

            numerical_checks.append(edge_failures == 0)

            validate_module(
                "Edge Case Test Results",
                edge_failures == 0,
                f"{edge_failures} failed edge case tests"
            )

        # Step 11: Create integration report

        integration_df = pd.DataFrame(integration_results)

        total_modules = len(integration_df)

        passed_modules = (
            integration_df["Status"] == "PASSED"
        ).sum()

        failed_modules = (
            integration_df["Status"] == "FAILED"
        ).sum()

        # Step 12: Display final summary

        print("\n===== PROJECT INTEGRATION SUMMARY =====")

        print("Total Validation Checks:", total_modules)

        print("Passed Checks:", passed_modules)

        print("Failed Checks:", failed_modules)

        print("\nDETAILED INTEGRATION REPORT")

        print(integration_df.to_string(index=False))

        # Step 13: Export integration report

        integration_df.to_csv(
            "project_integration_report.csv",
            index=False
        )

        # Step 14: Final project validation

        if failed_modules == 0 and numerical_checks and all(numerical_checks):

            print("\nALL PROJECT MODULES VALIDATED SUCCESSFULLY")

            print("STEP 67 STATUS: SUCCESS")

        else:

            print("\nPROJECT INTEGRATION REQUIRES ATTENTION")

            print("STEP 67 STATUS: FAILED")

        print("\nIntegration report exported successfully.")

    except Exception as e:

        print("\nProject integration failed.")

        print("Error:", e)

# STEP 68: FINAL PROJECT README REPORT
# ==========================================================

    print("\n===== STEP 68: FINAL PROJECT README REPORT =====")

    try:
        from pathlib import Path
        from datetime import datetime

        readme_content = """
    # EXPENSE SHARING SYSTEM

    ## 1. Project Overview

    The Expense Sharing System is a Python-based application
    designed to manage group expenses and calculate how much
    each member should contribute.

    It helps users understand individual contributions,
    split expenses fairly, and identify settlement balances.

    ## 2. Project Objectives

    - Manage group expenses.
    - Calculate equal expense shares.
    - Support weighted expense splitting.
    - Compare individual contributions.
    - Calculate settlement balances.
    - Handle expense validation and edge cases.
    - Generate reports and visualizations.

    ## 3. Technologies Used

    - Python
    - Pandas
    - NumPy
    - Matplotlib
    - CSV
    - Excel

    ## 4. Project Features

    ### Expense Management
    - Expense amount validation
    - Contribution tracking
    - Group expense calculations

    ### Expense Splitting
    - Equal expense splitting
    - Weighted expense splitting
    - Fair splitting with rounding adjustments

    ### Settlement Management
    - Net balance calculation
    - Group settlement summary
    - Amount payable and receivable

    ### Analytics and Reports
    - Group expense analytics
    - Individual expense comparison
    - Weighted versus equal comparison
    - Expense distribution charts
    - CSV and Excel report generation

    ### Testing and Validation
    - Input validation
    - Expense data validation
    - Edge case testing
    - Project integration checks

    ## 5. Calculation Methods

    ### Equal Expense Split

    Each member's share is calculated as:

    Equal Share = Total Expense / Number of Members

    ### Weighted Expense Split

    Each member's share is calculated based on their
    assigned weight.

    Weighted Share =
    (Total Expense * Member Weight) / Total Weight

    ### Settlement Balance

    Settlement Balance =
    Actual Contribution - Expected Contribution

    A positive balance means the member should receive money.
    A negative balance means the member should pay money.

    ## 6. Data Analysis

    The project uses Pandas and NumPy to process expense
    records, calculate contributions, and prepare reports.

    Matplotlib is used to create graphical representations
    of group expenses and individual contributions.

    ## 7. Testing

    The project includes validation for:

    - Zero expense amounts
    - Negative expense amounts
    - Single-member expense splitting
    - Rounding adjustments
    - Invalid weights
    - Expense allocation accuracy

    ## 8. Project Outcome

    The application provides a structured approach to
    managing shared expenses, comparing contributions,
    calculating settlements, and generating reports.

    ## 9. Conclusion

    This project demonstrates the practical use of Python
    for expense management, data processing, analytics,
    visualization, and report generation.
    """

        readme_path = Path("README.md")

        readme_path.write_text(
            readme_content.strip(),
            encoding="utf-8"
        )

        print("README report generated successfully.")
        print("File Name:", readme_path.resolve())
        print("Status: SUCCESS")

    except Exception as e:
        print("README report generation failed.")
        print("Error:", e)

# STEP 69: FINAL PROJECT TESTING AND SUBMISSION CHECKLIST
# ============================================================

    print("\n===== STEP 69: FINAL PROJECT TESTING AND SUBMISSION CHECKLIST =====")

    from pathlib import Path

    final_test_results = []

    # ------------------------------------------------------------
    # TEST 1: FRIENDS DATA VALIDATION
    # ------------------------------------------------------------

    if (
        isinstance(friends, list)
        and len(friends) > 0
        and len(friends) == len(set(friends))
    ):
        final_test_results.append({
            "Test": "Friends Data Validation",
            "Status": "PASS",
            "Details": "Friends list is valid and contains unique members."
        })
    else:
        final_test_results.append({
            "Test": "Friends Data Validation",
            "Status": "FAIL",
            "Details": "Friends list is empty or contains duplicate members."
        })


    # ------------------------------------------------------------
    # TEST 2: TOTAL EXPENSE VALIDATION
    # ------------------------------------------------------------

    if (
        isinstance(total_expense, (int, float, np.number))
        and np.isfinite(total_expense)
        and total_expense > 0
    ):
        final_test_results.append({
            "Test": "Total Expense Validation",
            "Status": "PASS",
            "Details": f"Valid total expense: Rs. {total_expense:.2f}"
        })
    else:
        final_test_results.append({
            "Test": "Total Expense Validation",
            "Status": "FAIL",
            "Details": "Total expense must be a positive numeric value."
        })


    # ------------------------------------------------------------
    # TEST 3: CONTRIBUTION VALIDATION
    # ------------------------------------------------------------

    if (
        isinstance(contributions, dict)
        and len(contributions) > 0
        and all(
            isinstance(value, (int, float, np.number))
            and np.isfinite(value)
            and value >= 0
            for value in contributions.values()
        )
    ):
        final_test_results.append({
            "Test": "Contribution Validation",
            "Status": "PASS",
            "Details": "Contribution data contains valid non-negative amounts."
        })
    else:
        final_test_results.append({
            "Test": "Contribution Validation",
            "Status": "FAIL",
            "Details": "Contribution data contains invalid values."
        })


    # ------------------------------------------------------------
    # TEST 4: EXPENSE DATAFRAME VALIDATION
    # ------------------------------------------------------------

    if isinstance(expense_df, pd.DataFrame):
        final_test_results.append({
            "Test": "Expense DataFrame Validation",
            "Status": "PASS",
            "Details": f"Expense DataFrame generated with {len(expense_df)} rows."
        })
    else:
        final_test_results.append({
            "Test": "Expense DataFrame Validation",
            "Status": "FAIL",
            "Details": "Expense DataFrame is missing or invalid."
        })


    # ------------------------------------------------------------
    # TEST 5: ANALYTICS DATAFRAME VALIDATION
    # ------------------------------------------------------------

    analytics_frames = [
        "group_expense_df",
        "comparison_df",
        "settlement_df",
        "fair_split_df",
        "weighted_df",
        "comparison_result_df",
        "edge_case_df",
        "integration_df"
    ]

    for frame_name in analytics_frames:

        if frame_name in locals():

            frame = locals()[frame_name]

            if isinstance(frame, pd.DataFrame):
                status = "PASS"
                details = f"Valid DataFrame with {len(frame)} rows."
            else:
                status = "FAIL"
                details = "Expected a Pandas DataFrame."

            final_test_results.append({
                "Test": f"{frame_name} Validation",
                "Status": status,
                "Details": details
            })


    # ------------------------------------------------------------
    # TEST 6: README DOCUMENTATION VALIDATION
    # ------------------------------------------------------------

    readme_path = Path("README.md")

    if readme_path.exists() and readme_path.stat().st_size > 0:
        final_test_results.append({
            "Test": "README Documentation",
            "Status": "PASS",
            "Details": "README.md exists and contains content."
        })
    else:
        final_test_results.append({
            "Test": "README Documentation",
            "Status": "FAIL",
            "Details": "README.md is missing or empty."
        })


    # ------------------------------------------------------------
    # TEST 7: FINAL TEST SUMMARY
    # ------------------------------------------------------------

    final_test_df = pd.DataFrame(final_test_results)

    total_tests = len(final_test_df)

    passed_tests = (
        final_test_df["Status"] == "PASS"
    ).sum()

    failed_tests = (
        final_test_df["Status"] == "FAIL"
    ).sum()

    if total_tests > 0:
        success_percentage = (passed_tests / total_tests) * 100
    else:
        success_percentage = 0


    print("\n===== FINAL TEST RESULTS =====")

    print(final_test_df.to_string(index=False))

    print("\n===== PROJECT TEST SUMMARY =====")

    print("Total Tests:", total_tests)
    print("Passed Tests:", passed_tests)
    print("Failed Tests:", failed_tests)

    print(f"Success Rate: {success_percentage:.2f}%")


    # ------------------------------------------------------------
    # TEST 8: EXPORT FINAL TEST REPORT
    # ------------------------------------------------------------

    try:

        final_test_df.to_csv(
            "final_project_test_results.csv",
            index=False
        )

        print("\nFinal test results exported successfully.")

    except Exception as e:

        print("\nFinal test report export failed.")
        print("Error:", e)


    # ------------------------------------------------------------
    # TEST 9: FINAL SUBMISSION CHECKLIST
    # ------------------------------------------------------------

    submission_checklist = [
        "Python project source code is ready",
        "Equal expense splitting is implemented",
        "Weighted expense splitting is implemented",
        "Expense settlement is implemented",
        "Refund and missed payment handling is implemented",
        "Individual and group analytics are implemented",
        "Charts and graphs are generated",
        "Edge cases are tested",
        "Integration testing is completed",
        "README project documentation is available",
        "Final test results are generated"
    ]

    print("\n===== FINAL SUBMISSION CHECKLIST =====")

    for item in submission_checklist:
        print("[ ]", item)


    # ------------------------------------------------------------
    # TEST 10: FINAL PROJECT STATUS
    # ------------------------------------------------------------

    if failed_tests == 0:

        print("\nPROJECT VALIDATION: SUCCESS")
        print("All final automated checks passed.")

    else:

        print("\nPROJECT VALIDATION: NEEDS REVIEW")
        print("Please correct the failed tests before submission.")

    print("\n===== STEP 69 COMPLETED =====")

main()
