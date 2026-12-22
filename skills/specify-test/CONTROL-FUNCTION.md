# Control function description

When the OuI is a controller, step 2 needs its control function: the inputs it reads, the outputs it sets, its parameters and its limitations. Two sources, read into one structure.

## Sources

- **SCM-O `scm:ControlFunction`** (JSON-LD or Turtle), the structured form of the ERIGrid2 Control Function template. Use it as given. If the test description's function node already has the control function's IRI as `id` (`grill-test-case`, `EXPORT.md`), it is the same function; otherwise ask which function node it describes.
- **ERIGrid2 Control Function template** (`Templates/ERIGrid2_Control_Function_Template.docx` or `.pdf` in https://github.com/ERIGrid2/holistic-test-description, form v1.0). Read the tables by their title cells: *Control Function Identification*, *Functional Description*, *Limitations*, *Control Function Input* (one table per input), *Control Function Output* (one per output), *Use Cases*, *Diagrams*, and the detailed description sections (*Deterministic*, *Stochastic*, *Algorithmic Functions*). Only cell contents count. Show the structure you read as the first table of step 2 and list every empty or ambiguous cell as a question.

Without either source, ask for one. If the user has neither, collect the inputs and outputs in step 2 as questions: name, unit, range, update rate, and where each is read or set.

## Structure

| Item | From | Used in |
|---|---|---|
| ID, name | Identification | function node of the test description |
| Objective | Functional Description, Methodology | step 4 (a KPI may follow the controller's own objective) and step 5 (baseline) |
| Inputs: name, type, unit, range, update rate, description | Control Function Input | step 2 binding; step 3 factors; temporal resolution |
| Outputs: the same | Control Function Output | step 2 binding; actuation in step 6 |
| Parameters (static inputs) | inputs with update rate "static" | fixed signals; Other parameters |
| Limitations | Limitations | Source of uncertainty; constraints in step 6; factor ranges that stay inside the valid domain |
| Use cases, alternative courses, exceptions | Use Cases | validation scenarios in step 5; stopping criteria |
| Diagrams, detailed description | Diagrams, function sections | internal signals; how outputs depend on inputs |

The **update rate** of every bound signal sets a bound on the temporal resolution (`STEPS.md` step 8). A signal whose update rate is unknown is a question.

## AI-based controllers

When the control function is learned (reinforcement learning, a neural network, a model trained on data), steps 3–5 add:

- **Operating envelope.** The range of conditions in its training data. Make scenarios both inside the envelope (in-distribution) and outside it (out-of-distribution) a factor, with levels named after the condition that leaves the envelope.
- **Nondeterminism.** If the controller is stochastic, or retraining changes it, repetitions per point go into the result quality of step 5. Also say whether the same seed is fixed or varied.
- **Model version.** A fixed parameter (Other parameters), with its identifier or hash.
- **Training-data separation.** Check that the test scenarios are not in the training data, and record how this was checked. If the user cannot tell, record it as an uncertainty source.

HTD-O has no terms for these yet: write them as text in the fields named above, and give the envelope factor provenance `assumed` unless the training data documentation states it.
