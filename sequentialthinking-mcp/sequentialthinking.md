# sequentialthinking

A detailed tool for dynamic and reflective problem-solving through thoughts.

## Description

This tool helps analyze problems through a flexible thinking process that can adapt and evolve. Each thought can build on, question, or revise previous insights as understanding deepens.

When to use this tool:
- Breaking down complex problems into steps
- Planning and design with room for revision
- Analysis that might need course correction
- Problems where the full scope might not be clear initially
- Problems that require a multi-step solution
- Tasks that need to maintain context over multiple steps
- Situations where irrelevant information needs to be filtered out

Key features:
- You can adjust total_thoughts up or down as you progress
- You can question or revise previous thoughts
- You can add more thoughts even after reaching what seemed like the end
- You can express uncertainty and explore alternative approaches
- Not every thought needs to build linearly - you can branch or backtrack
- Generates a solution hypothesis
- Verifies the hypothesis based on the Chain of Thought steps
- Repeats the process until satisfied
- Provides a correct answer

## Parameters

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `thought` | string | ✓ | Your current thinking step |
| `nextThoughtNeeded` | boolean | ✓ | Whether another thought step is needed |
| `thoughtNumber` | integer | ✓ | Current thought number |
| `totalThoughts` | integer | ✓ | Estimated total thoughts needed |
| `isRevision` | boolean |  | Whether this revises previous thinking |
| `revisesThought` | integer |  | Which thought is being reconsidered |
| `branchFromThought` | integer |  | Branching point thought number |
| `branchId` | string |  | Branch identifier |
| `needsMoreThoughts` | boolean |  | If more thoughts are needed |

## Example Usage

```json
{
  "thought": "I need to analyze the requirements first to understand what needs to be built",
  "nextThoughtNeeded": true,
  "thoughtNumber": 1,
  "totalThoughts": 5
}
```

```json
{
  "thought": "Actually, let me revise my earlier approach - I think there's a better way to handle the data processing",
  "nextThoughtNeeded": true,
  "thoughtNumber": 4,
  "totalThoughts": 6,
  "isRevision": true,
  "revisesThought": 2
}
```

## Return Schema

Returns a JSON object with the following properties:

- `thoughtNumber`: Current thought number
- `totalThoughts`: Current estimate of total thoughts needed
- `nextThoughtNeeded`: Whether another thought is needed
- `branches`: Array of active branch identifiers
- `thoughtHistoryLength`: Total number of thoughts processed

## Annotations

- **User Title**: Sequential thinking
- **Read-only**: false
- **Idempotent**: false
