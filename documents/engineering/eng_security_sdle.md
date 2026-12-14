# Secure SDLC Checklist

Security is integrated into design, implementation, review, and release. Product security partners embed with feature teams for high-risk changes.

## Reviews

All repos require **CODEOWNERS** and **branch protection** on default branch. Two approvals for production deploy paths. Threat modeling required for features touching PII, auth, or payments.

Architecture decision records (ADRs) document security-relevant tradeoffs. External pen test findings tracked in Jira Security project.

## Scanning

**SAST** runs on every pull request in CI. **SCA** blocks merge on critical CVEs without exception ticket. Container images scanned in registry; only signed images deploy to production Kubernetes.

Secrets scanning runs on push; leaked credentials trigger automatic rotation playbook for cloud keys.
