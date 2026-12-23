# Control function description

When the OuI is a controller, step 2 needs its control function: the inputs it reads, the outputs it sets, its parameters and its limitations. Read every source the user has into one structure (below). What counts is the information, not the form it comes in.

## Sources

Use each source the user gives, in this order of preference. Fill each item of the structure from the best source that has it.

1. **SCM-O `scm:ControlFunction`** (JSON-LD or Turtle), the structured form of the ERIGrid2 Control Function template. Use it as given. If the test description's function node already has the control function's IRI as `id` (`grill-test-case`, `EXPORT.md`), it is the same function. Otherwise, ask which function node it describes.
2. **ERIGrid2 Control Function template** (`Templates/ERIGrid2_Control_Function_Template.docx` or `.pdf` in https://github.com/ERIGrid2/holistic-test-description, form v1.0). Read the tables by their title cells: *Control Function Identification*, *Functional Description*, *Limitations*, *Control Function Input* (one table per input), *Control Function Output* (one per output), *Use Cases*, *Diagrams*, and the detailed description sections (*Deterministic*, *Stochastic*, *Algorithmic Functions*). Only cell contents count.
3. **Anything else that carries the same information**: a datasheet or manual (I/O lists, setpoint ranges, sample rates), a paper or report (the control law, its parameters, its validity domain), source code or configuration (inputs, outputs, parameter defaults, cycle time), an interface description (Modbus or IEC 61850 data points, an API), or the Test Case's own Narrative and FuI specification.

Record, for each item, where it came from (`source`: file and section, page or line). Mark a value you derived rather than read (a range inferred from a data type, an update rate from a cycle time) as `assumed`. Show the structure as the first table of step 2, and list every empty, conflicting or assumed item as a question. When the user has no source at all, collect the inputs and outputs in step 2 as questions: name, unit, range, update rate, and where each is read or set. To recommend values, use the public documentation of a comparable product: name it in `source`, mark the values `assumed`, and say that it is not taken to be the user's device.

## Check the description against itself

Control function documents often contradict themselves, and the test inherits the error. Before binding, check and turn every finding into a question or a stated correction:
- **Trace the algorithm** by hand for a few cases: nominal, just inside and just outside each threshold, both signs, and after a disturbance has passed. Does it do what the functional description says? Does the output return, or hold its last value?
- **Compare the parts**: text, pseudocode, diagrams, input and output tables. The same signal must have the same unit, range and sign in the forms of both controllers it connects.
- **List every parameter** the algorithm uses, and which have no value anywhere.
- **Compare the OuI with the baseline**: if the control law alone makes them differ most of the time (it idles at a minimum the baseline does not have), tell the user. That difference may dominate the results.

State the reading under test (which source wins where they disagree) in Other parameters, and known defects that are kept in Source of uncertainty.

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
