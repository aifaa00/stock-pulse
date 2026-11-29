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

## Live Site
(paste your Render link here later)# stock-pulse
