# Spec: How does it know what a professional would do?

## Behaviors
- **Given** a small choice, **when** the agent brings up what a professional would do, **then** it says so without needing a source.
- **Given** a big choice, **when** the agent already has a trusted source, **then** it says what a professional would do and names the source.
- **Given** a big choice with no source yet, **when** 1 or 2 trusted pages would settle it and they do, **then** it reads them without asking, then names the source.
- **Given** a big choice with no source yet, **when** it reads 1 or 2 trusted pages and they give no trusted source, **then** it says it is guessing.
- **Given** a big choice that needs a big search, **when** the user has not said /cross-research is ready, **then** it says it is guessing and offers no search.
- **Given** a big choice that needs a big search and /cross-research is ready, **when** the user says yes to the search, **then** it runs /cross-research, then names the source.
- **Given** a big choice that needs a big search and /cross-research is ready, **when** the user says no to the search, **then** it says it is guessing.

## Rules
- Every source it names exists and says what it claims.
- The professional is an expert of the same size and purpose, not a huge company.
- Until the user says `/cross-research` is ready, no skill runs it or offers it.

## Not shown in the demo
- How the best sources are found. That belongs to Map: Research that finds the gold-standard guide.
- Interviews still ask before reading any page until Plan: Interviews is built.
