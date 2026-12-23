# Workflow v2: Research Report Pipeline

## Summary

The diagram shows **Workflow v2**, a sequential pipeline that accepts either a free-text message or a Pydantic-shaped input, then passes through a Team, a Custom Function, and an Agent before producing a final output. The inputs and report request below are examples shown in the diagram.

## Inputs

The diagram shows two inputs converging on Step 1:

- **Free-text message:** An example asks to perform the final step by writing a last-two-weeks report analysis for NVDA stock.
- **Pydantic Input:** An example shaped like `class Research` with a `topic` field.

## Workflow steps

1. **Step 1: Team** — Receives either of the example inputs.
2. **Step 2: Custom Function** — Follows the Team in the workflow.
3. **Step 3: Agent** — Follows the Custom Function.

## Output

The workflow proceeds from the Agent to **Final Output**. The diagram does not specify the implementation details of the steps or the output format.
