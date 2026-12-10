import pandas as pd

# Load the original pilot dataset
df = pd.read_csv("datasets/support_tickets.csv")

# Additional fictional customer-support examples
new_tickets = [
    {
        "ticket_text": "My order is delayed and the tracking page has not changed.",
        "complexity": "Simple",
        "privacy_level": "Low",
        "expected_summary": "Customer reports a delayed order with no tracking update",
        "expected_action": "Check shipment tracking status"
    },
    {
        "ticket_text": "I received the wrong size and want to exchange the item.",
        "complexity": "Moderate",
        "privacy_level": "Low",
        "expected_summary": "Customer received the wrong size and requests an exchange",
        "expected_action": "Start the exchange process"
    },
    {
        "ticket_text": "I was charged twice for one order and need help checking the transactions.",
        "complexity": "Moderate",
        "privacy_level": "Medium",
        "expected_summary": "Customer reports a possible duplicate charge",
        "expected_action": "Verify payment transactions"
    },
    {
        "ticket_text": "I cannot access my account after changing my password.",
        "complexity": "Simple",
        "privacy_level": "Medium",
        "expected_summary": "Customer cannot access their account after a password change",
        "expected_action": "Guide the customer through account recovery"
    },
    {
        "ticket_text": "My replacement product is damaged too, and I have not received help with my earlier complaint.",
        "complexity": "Complex",
        "privacy_level": "Medium",
        "expected_summary": "Customer reports a damaged replacement and an unresolved earlier complaint",
        "expected_action": "Escalate the complaint for review"
    },
    {
        "ticket_text": "Please cancel my order because I no longer need it.",
        "complexity": "Simple",
        "privacy_level": "Low",
        "expected_summary": "Customer requests order cancellation",
        "expected_action": "Check cancellation eligibility"
    },
    {
        "ticket_text": "My membership includes free delivery, but I was charged a delivery fee.",
        "complexity": "Moderate",
        "privacy_level": "Medium",
        "expected_summary": "Customer disputes a delivery fee despite membership benefits",
        "expected_action": "Verify membership and delivery charges"
    },
    {
        "ticket_text": "I need to update my registered email address after verifying my identity.",
        "complexity": "Moderate",
        "privacy_level": "High",
        "expected_summary": "Customer requests an update to account contact information",
        "expected_action": "Follow secure account verification procedures"
    },
    {
        "ticket_text": "Someone may have accessed my account, changed my details, and placed an order I did not authorize.",
        "complexity": "Complex",
        "privacy_level": "High",
        "expected_summary": "Customer reports possible account compromise and an unauthorized order",
        "expected_action": "Escalate to the account security team"
    },
    {
        "ticket_text": "My approved refund has not appeared in my account.",
        "complexity": "Moderate",
        "privacy_level": "Medium",
        "expected_summary": "Customer reports a missing approved refund",
        "expected_action": "Check refund processing status"
    }
]

# Assign unique ticket IDs
start_number = len(df) + 1

for index, ticket in enumerate(new_tickets, start=start_number):
    ticket["ticket_id"] = f"T{index:03d}"

# Add new tickets to the original dataset
new_df = pd.DataFrame(new_tickets)
combined_df = pd.concat([df, new_df], ignore_index=True)

# Save the expanded dataset
combined_df.to_csv(
    "datasets/support_tickets_expanded.csv",
    index=False
)

print("Dataset expansion completed!")
print("Original tickets:", len(df))
print("New tickets added:", len(new_df))
print("Total tickets:", len(combined_df))