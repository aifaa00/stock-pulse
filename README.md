# Stock Pulse

## Team Members
Aifaa Ibrahim Rasheed

## Problem Statement & Target User
Office teams (admin staff and team leads) struggle to track supplies, which leads to shortages and over-ordering.

## Proposed Solution
A web portal where teams track supplies, log incoming and outgoing items, and see low-stock alerts.

## Core Features (MVP)
1. Item list with quantity and minimum level
2. Add new items
3. Log stock IN and OUT with an activity log
4. Low-stock alert (shown as text, not only colour)
5. Input validation and error handling

## Tech Stack
HTML, CSS, Python, Flask, Render

## Automation Pipeline
* Trigger: Staff log a stock-out.
* Logic step: Code compares quantity with the minimum level (rule-based, no AI).
* Output: Item flagged "LOW STOCK".
* Human review: Staff decide whether to reorder.

## How to Use the App
1. Open the live site (link below). The first load can take up to a minute.
2. **Add an item:** under "Add a new item", type the item name, the quantity in stock and the minimum level, then click **Add item**.
3. **Log stock coming in:** in the table, type an amount next to the item and click **+ In**.
4. **Log stock going out:** type an amount and click **- Out**. You cannot take out more than what is in stock.
5. **Low-stock alert:** when an item's quantity falls to or below its minimum level, the row turns pink and shows **LOW STOCK**, and a warning appears at the top of the page. Staff then decide whether to reorder.
6. **Activity log:** the "Recent activity" section lists the latest stock in, stock out and new items.

## Run It on Your Own Computer
1. Install Python and run `py -m pip install flask`.
2. Download this repository and open the folder in a terminal.
3. Run `py app.py` and open `http://127.0.0.1:5000`.

## Live Site
https://stock-pulse-uszi.onrender.com 
