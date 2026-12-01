# Submission files

Public repository: https://github.com/Donyeek/oaqjp-final-project-emb-ai

The code files and available evidence are in the public fork. The linked Watson service was unreachable during local verification, so these live items still need to be captured from an environment that can reach it:

- `2b_application_creation.txt`
- `3b_formatted_output_test.txt`
- `4b_packaging_test.txt`
- `5b_unit_testing_result.txt`
- `6b_deployment_test.png`

Run `python submission/collect_evidence.py` from the project directory after Watson access is available. The script runs the three interactive-shell examples and the five required unit tests, saving output only when the checks pass.

`7c_error_handling_interface.png` shows the blank-input message. `8b_static_code_analysis.txt` records the successful Pylint score. `local_behavior_checks.txt` records five offline checks using simulated upstream responses and is supplementary evidence, not a replacement for the live Watson tests.

