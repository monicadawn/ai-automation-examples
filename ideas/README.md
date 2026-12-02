# Automation ideas and project roadmap

This page collects ideas for practical business and IT automations. It is a planning guide: entries marked **Needs review** or **Idea** are not downloadable projects in this repository yet.

## Projects already available

- [Canadian weather report](../weather_report/README.md): Fetches forecasts and creates a PDF.
- [PubMed literature search](https://github.com/monicadawn/pubmed-literature-search): Searches research and clinical trial databases.

## Candidates from the supplied collection

| Project | What it could do | Status and preparation |
| --- | --- | --- |
| Inbox triage | Suggest labels such as action required, waiting on, and reference. | Needs review: remove account details, document scopes, and support a preview before applying labels. |
| Lead classification | Categorize businesses from supplied information to help prioritize a prospect list. | Needs review: document model costs, data sharing, and a human review step. |
| Video silence removal | Find pauses and produce a shorter edited video. | Needs review: remove account-specific service IDs and make external uploads optional. |
| Proposal preparation | Turn supplied business information into a draft proposal. | Needs review: use fictional sample data and explain which third-party services are required. |
| Client onboarding checklist | Create a structured checklist from onboarding information. | Needs review: make sending messages and launching campaigns explicit, separate actions. |
| Literature review | Gather research records to support an evidence review. | Needs review: clarify limitations, cite primary studies, and separate search from interpretation. |

## Additional ideas

| Project | What it could do | First version |
| --- | --- | --- |
| Email digest | Summarize a selected mailbox's messages into a daily review. | Read-only report with fictional example messages; no automatic sending. |
| Forms to approval | Route a submitted request to an approver and record the decision. | Document a Power Automate setup with sample forms and placeholders. |
| Invoice data extraction | Extract vendor, date, amount, and invoice number from documents for review. | Preview extracted fields before writing to a spreadsheet or accounting system. |
| Follow-up tracker | List records with a follow-up date approaching or overdue. | Generate a local report from sample CSV data; no automatic email. |
| Document organizer | Suggest categories for a folder of documents. | Show proposed moves first and leave source files unchanged until explicitly approved. |

Microsoft documents common [email and digest workflows](https://learn.microsoft.com/power-automate/email-top-scenarios) and [form-to-approval examples](https://learn.microsoft.com/en-us/power-automate/forms/popular-scenarios). n8n documents [invoice analysis with AWS Textract](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.awstextract/).

## Before publishing a project

Include a README stating what it does, prerequisites, setup, sample inputs, output, limitations, and whether it changes data or contacts people. Use fictional examples and environment variables for secrets. Review code, configuration, outputs, Git history, and sample media for confidential content before publishing. Test with sample data.
