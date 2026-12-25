name: Feature Request
description: Suggest a new feature or improvement for AI-Behavior
title: "[Feature] "
labels: ["enhancement", "triage"]
body:
  - type: markdown
    attributes:
      value: |
        Have an idea for Shadow? Tell us about it.

  - type: textarea
    id: problem
    attributes:
      label: Problem
      description: Is your feature request related to a problem? Please describe.
    validations:
      required: true

  - type: textarea
    id: solution
    attributes:
      label: Proposed solution
      description: Describe the behavior you'd like to see.
    validations:
      required: true

  - type: textarea
    id: alternatives
    attributes:
      label: Alternatives considered
      description: Describe any alternative solutions or features you've considered.

  - type: dropdown
    id: pillar
    attributes:
      label: Which core pillar does this touch?
      options:
        - Telemetry collection
        - Event processing
        - Risk scoring
        - Intelligence layer
        - Presentation layer (CLI + Avatar)
