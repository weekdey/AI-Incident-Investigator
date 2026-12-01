AI Incident Investigator - Validation Add-on

Copy the `validation` folder into the ROOT of your working AI-Incident-Investigator project.
The final path should be:

AI-Incident-Investigator/
  validation/
    __init__.py
    run_validation.py
    scenarios/
      ...20 log files...

Run from the project root with your .venv active:

    python3 -m validation.run_validation

IMPORTANT:
- This is a FULL validation run. It invokes the Knowledge Agent/RAG for 20 scenarios and therefore uses OpenAI API credits.
- Run it once for your final metrics unless you intentionally change the system.
- Results are saved to validation/validation_results.csv.
- All 20 cases are designed as unresolved/degraded incidents, so expected escalation is YES for each case.
- User satisfaction is not fabricated by code. Collect a 1-5 helpfulness/ease rating from 3-5 real testers separately.
