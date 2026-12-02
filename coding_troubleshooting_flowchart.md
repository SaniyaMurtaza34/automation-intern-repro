
# Coding Problem Troubleshooting Decision Tree

```mermaid
flowchart TD
    A([I have a coding problem]) --> B{Is the information sensitive?}

    B -->|Yes| C[Use approved internal resources]
    B -->|No| D{Is the problem urgent?}

    D -->|Yes| E[Ask a colleague or team lead]
    D -->|No| F{How complex is the problem?}

    F -->|Simple| G[Search Google or official documentation]
    F -->|Medium| H[Ask AI for help and explanations]
    F -->|Complex| I[Check documentation and ask a colleague]

    C --> J[Test the solution]
    E --> J
    G --> J
    H --> J
    I --> J

    J --> K{Is the problem fixed?}
    K -->|Yes| L([Document the solution])
    K -->|No| M[Try another resource]
    M --> J
```

Decision-making flowchart
This is the decision tree you can use to create your flowchart in Miro.

The main idea is simple: before choosing Google, AI, or a colleague, check whether the problem contains sensitive information and how urgent it is.
