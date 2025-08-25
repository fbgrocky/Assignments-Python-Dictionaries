
from typing import Dict, Optional
import re


service_tickets: Dict[str, Dict[str, str]] = {
    "Ticket001": {"Customer": "Alice", "Issue": "Login problem", "Status": "open"},
    "Ticket002": {"Customer": "Bob", "Issue": "Payment issue", "Status": "closed"},
    "Ticket003": {"Customer": "Dana", "Issue": "Checkout crash", "Status": "open"},
}


def _next_ticket_id(tickets: Dict[str, Dict[str, str]]) -> str:
    """Generate the next Ticket ID in the form TicketNNN based on existing keys."""
    max_num = 0
    for tid in tickets.keys():
        m = re.search(r"Ticket(\d+)$", tid)
        if m:
            max_num = max(max_num, int(m.group(1)))
    return f"Ticket{max_num + 1:03d}"

def open_ticket(tickets: Dict[str, Dict[str, str]], customer: str, issue: str) -> str:
    """Open a new service ticket with status 'open'. Returns the new ticket ID."""
    tid = _next_ticket_id(tickets)
    tickets[tid] = {"Customer": customer, "Issue": issue, "Status": "open"}
    return tid

def update_status(tickets: Dict[str, Dict[str, str]], ticket_id: str, status: str) -> bool:
    """
    Update status to 'open' or 'closed'. Returns True if updated, False if ticket not found.
    Raises ValueError for invalid status.
    """
    status = status.lower().strip()
    if status not in {"open", "closed"}:
        raise ValueError("Status must be 'open' or 'closed'.")
    if ticket_id in tickets:
        tickets[ticket_id]["Status"] = status
        return True
    return False

def display_tickets(tickets: Dict[str, Dict[str, str]], status: Optional[str] = None) -> None:
    """Print all tickets, or filter by status ('open' or 'closed')."""
    status_filter = status.lower().strip() if status else None
    if status_filter and status_filter not in {"open", "closed"}:
        raise ValueError("Filter status must be 'open' or 'closed' or None.")

    # Collect rows
    rows = []
    for tid, data in tickets.items():
        if status_filter and data["Status"].lower() != status_filter:
            continue
        rows.append((tid, data["Customer"], data["Issue"], data["Status"]))

    
    rows.sort(key=lambda r: r[0])

 
    if not rows:
        print("(no tickets to display)")
        return

    headers = ("Ticket ID", "Customer", "Issue", "Status")
    col_widths = [len(h) for h in headers]
    for r in rows:
        for i, cell in enumerate(r):
            col_widths[i] = max(col_widths[i], len(str(cell)))

    def fmt_row(cells):
        return " | ".join(str(c).ljust(col_widths[i]) for i, c in enumerate(cells))

    divider = "-+-".join("-" * w for w in col_widths)
    print(fmt_row(headers))
    print(divider)
    for r in rows:
        print(fmt_row(r))
    print()  


def main():
    print("\n=== Customer Service Ticket Tracker (Demo) ===\n")

    print("Initial tickets:")
    display_tickets(service_tickets)

    new_id = open_ticket(service_tickets, customer="Charlie", issue="Refund request")
    print(f"Opened new ticket: {new_id}\n")


    to_update = "Ticket003"
    updated = update_status(service_tickets, to_update, "closed")
    print(f"Update status for {to_update} -> closed: {'success' if updated else 'not found'}\n")

   
    more = [
        ("Evelyn", "Unable to reset password"),
        ("Frank", "Two-factor code not received"),
        ("Grace", "Order not found"),
    ]
    for cust, issue in more:
        tid = open_ticket(service_tickets, cust, issue)
       
        if cust == "Frank":
            update_status(service_tickets, tid, "closed")

    print("All tickets (after updates):")
    display_tickets(service_tickets)

    print("Only OPEN tickets:")
    display_tickets(service_tickets, status="open")

    print("Only CLOSED tickets:")
    display_tickets(service_tickets, status="closed")

    print("=== End of demo ===\n")

if __name__ == "__main__":
    main()
