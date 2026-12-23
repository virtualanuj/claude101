# /// script
# requires-python = ">=3.10"
# dependencies = ["anthropic>=1"]
# ///
"""Sort customer comments into categories with the Claude API. Example for Lesson 10.

Run:  uv run sort_comments.py

Needs a Claude Console account with credit. Each run costs a small amount.
Your API key is read from the ANTHROPIC_API_KEY environment variable.
Never type a key into this file.
"""
import csv
from typing import Literal

import anthropic
from pydantic import BaseModel


class SortedComment(BaseModel):
    id: int
    category: Literal["Delivery", "Product quality", "Price", "Praise"]


class Result(BaseModel):
    comments: list[SortedComment]


with open("comments.csv", newline="") as file:
    rows = list(csv.DictReader(file))

listing = "\n".join(f"{row['ID']}: {row['Comment']}" for row in rows)

client = anthropic.Anthropic()
response = client.messages.parse(
    model="claude-opus-5-6",
    max_tokens=16000,
    messages=[
        {
            "role": "user",
            "content": "Put each customer comment into one category. "
            "If a comment fits two, choose the problem the company should fix.\n\n" + listing,
        }
    ],
    output_format=Result,
)

if response.stop_reason != "end_turn":
    raise SystemExit(f"No usable answer: {response.stop_reason}")

answers = {item.id: item.category for item in response.parsed_output.comments}
for row in rows:
    print(f"{answers.get(int(row['ID']), 'NOT SORTED'):<16} {row['Comment']}")
