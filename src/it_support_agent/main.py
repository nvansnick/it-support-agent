import argparse

from src.it_support_agent.agents.anthropic_agent import run_it_agent
from src.it_support_agent.tools import fetch_recent_logs


def main():
    issues = [
        "The db-node-02 is reporting high CPU usage and slow response times.",
        "The payment-server-01 is extremely slow and timing out.",
        "Something is wrong with db-node-02",
        "Users are reporting login failures on auth-service-03.",
        "Search isn't working. Can you check search-index-09?",
        "Check frontend-node-04 just to be safe."
    ]
    issue = issues[0]  # Hardcoded for testing purposes
    run_it_agent(issue)


if __name__ == "__main__":
    main()
