# Assignment 1: Code Review First Impressions

**CS 397: Computer Science Seminar II — The Code Review Chronicles**

---

## Overview

Welcome to your first code review assignment! In this repo, you'll find `inventory_manager.py` — a Python script that manages product inventory for a fictional warehouse. Your job is to review the code, identify issues, and write constructive, actionable feedback.

This is **not** a debugging exercise. You're practicing the skill of **code review** — reading someone else's code critically and communicating your findings professionally.

---

## Getting Started

### 1. Clone the repository

```bash
git clone <repo-url>
cd assignment-1-code-review
```

### 2. Navigate to the open Pull Request

- In the GitHub repository, find the open PR titled **"Add inventory manager script"** (from branch `feature/inventory-manager` into `main`)
- This PR adds `inventory_manager.py` — the file you will be reviewing
- **Do not merge this PR** — it stays open for everyone to review

### 3. Submit your review on the PR

- Click the **"Files changed"** tab on the PR to see the diff
- Use GitHub's inline comment tools to add your review comments directly on the code
- When you're done, click **"Review changes"** and submit your review

### 4. Complete your self-reflection

- Write your reflection (250–400 words) answering the prompts listed under Requirements
- Submit your reflection as a PDF or document upload on Canvas

---

## Repository Structure

```
assignment-1-code-review/ (main branch)
└── README.md

assignment-1-code-review/ (feature/inventory-manager branch)
├── README.md
└── inventory_manager.py      # Added in the PR — this is what you review
```

---

## What to Look For

Your review should cover a range of issue types. Here are some categories to consider (not an exhaustive list):

- **Bugs** — Does the code behave correctly in all cases?
- **Error handling** — What happens when things go wrong?
- **Security** — Are there any obvious security concerns?
- **Code style** — Does the code follow Python conventions (PEP 8)?
- **Architecture** — Is the code organized well? Is it maintainable?
- **Edge cases** — What inputs might break the code?

---

## Requirements

### Part 1: Code Review (10 points)

- Open a PR with **at least 5 substantive review comments** on `inventory_manager.py`
- Each comment must:
  1. Identify a specific issue
  2. Explain **why** it's a problem
  3. Suggest a concrete improvement
  4. Use a professional, constructive tone

### Part 2: Self-Reflection (10 points)

- Complete `reflection.md` with a 250–400 word reflection answering:
  1. What was the hardest part of reviewing someone else's code?
  2. Which of the "5 Elements of an Effective Review" from lecture did you find easiest/hardest to apply?
  3. How would you feel receiving the feedback you wrote?

---

## Submission

1. Submit your review comments on the **"Add inventory manager script"** PR on GitHub
2. Upload your self-reflection to Canvas (PDF or document)
3. Submit the link to the review PR on Canvas as well

**Due:** End of Week 1

---

## Tips

- Re-read your comments before submitting — would **you** want to receive this feedback?
- Prioritize the **most impactful** issues, not just the easiest to spot
- It's okay to ask questions in your review (e.g., *"Could you explain why you chose this approach?"*)
- Use GitHub's **"Suggest changes"** feature when proposing specific code fixes
- Remember: the goal is to practice **constructive communication**, not to tear the code apart

---

## Academic Integrity

Your review comments and reflection must be your own work. You may reference course materials and lecture notes, but do not copy review comments from classmates or AI tools. The point of this assignment is to develop **your** critical eye and communication skills.
