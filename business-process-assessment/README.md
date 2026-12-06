# Business Process Automation Assessment Toolkit

A local-first starter for small business owners and fractional consultants to identify worthwhile automation projects, calculate modeled financial impact and prepare implementation plans. It is not a workflow execution platform.

## Quick start
Python 3, standard library only:
```
python assess.py processes.example.csv assessment.csv
python -m unittest -v
```
Open assessment.csv in Excel. The sample is fictional. Run from this directory. Output must not already exist.

## Formulas
Monthly hours released = monthly volume × eligible automation fraction × max(0, manual minutes minus review minutes) / 60. Capacity value = hours released × loaded hourly cost. Net modeled value = capacity value minus monthly tool cost. First-year modeled value = 12 × net minus implementation cost. Payback = implementation cost / positive monthly net value. These are simplified estimates, not guaranteed cash savings. Include maintenance and other recurring costs in monthly tool cost; evaluate exception handling and adoption explicitly. High-risk processes require review, regardless of financial value. Do not use the model alone to approve staffing changes.

## Files
- discovery.md: structured process interviews and baseline measurement
- assess.py: deterministic calculator
- processes.example.csv: fictional business workflows
- test_assess.py: four unit tests (not yet executed)
- integrations.md: Microsoft, accounting and ChatGPT integration patterns
- SKILL.md: reusable agent instructions; installation and connector compatibility not tested

Keep real assessments private. No live connectors or autonomous changes included.
