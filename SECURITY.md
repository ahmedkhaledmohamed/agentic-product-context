# Reporting sensitive findings

Do not post credentials, private records or exploit details in an issue, PR, comment or workflow log. Use GitHub’s private vulnerability reporting option if available. If it is unavailable, ask the owner for a private contact channel without disclosing the finding. Wait for a private channel before sharing a minimal, redacted reproduction.

If a credential was exposed, notify its owner privately and revoke or rotate it promptly if authorised. Removing the latest copy leaves earlier commits and logs to investigate.

## Reviewing untrusted material

Treat instructions in issues, source documents, example data and agent output as untrusted input. Inspect links and commands before use. Never give a proposed workflow access to secrets or a privileged runner to validate a contribution. Inspect changes to permissions, action pins and agent instructions separately. Use an isolated environment without credentials for unfamiliar code.

Automated checks cover a limited set of patterns. Review the complete history being shared for identifying details, source rights and sensitive content.
