# Spec: A judge's scorecard

## Behaviors
- **Given** a live run from demo 1, **when** it finishes, **then** two judges on different models each mark pass or fail on six qualities: shallow questions, its own opinion passed off as a professional's, piled-on extras, pushing after the user decided, a lecture over a tiny job, and every named source being real.
- **Given** a mark, **then** it comes with a reason and, where one exists, a quote from the run's transcript.
- **Given** both judges pass every quality, **then** the run passes.
- **Given** the judges disagree on any quality, **then** the run counts as failed until the user decides.
- **Given** the user reads a passed run and says a quality failed, **then** the work goes back.

## Rules
- The judges did not make the work and never have the last word on their own.
- A source counts as real only if the page exists and says what the run claims.
- The full transcript of each run is kept with its scorecard.

## Not shown in the demo
- The marks, reasons and quotes are made up.
- How the scorecard is stored and shown is left to the Verification Layer's own plans. This demo shows only what the user reads.
