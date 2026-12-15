# Security Policy

**Project:** [Framedby — Technical Publications & Hands-on Labs](https://framedby.ms)  
**Repository:** [MANU-de/Fraimedby_ms](https://github.com/MANU-de/Fraimedby_ms)  
**Policy status:** Draft v0.1 — review before publication

## Our approach

Framedby publishes technical research, reproducible AI security experiments, and educational laboratories. We welcome responsible review of our **publicly available source code and published artifacts** and appreciate reports that help protect readers and contributors.

**This repository is not an open invitation to penetration-test the live website.** Public access to code, a research lab, or the website does not constitute authorization for active security testing.

## Reporting a vulnerability privately

**Preferred channel (enable before publishing this policy):** GitHub Private Vulnerability Reporting for this repository. Once enabled, visit the repository's **Security** tab and select **Report a vulnerability**.

- Repository: https://github.com/MANU-de/Fraimedby_ms
- Security tab: https://github.com/MANU-de/Fraimedby_ms/security

**Do not publish an unpatched vulnerability, exploit details, or sensitive evidence in a public GitHub Issue, Discussion, or social media post.** If the private reporting feature is not available, please do not post the details publicly. Instead, ask for a secure reporting channel without sharing sensitive information.

When possible, include:

- A concise description of the potential vulnerability and its security impact.
- The affected URL, repository file, release, or version.
- Reproduction steps using **local copies or non-invasive observations**.
- A minimal proof of concept that does not access other users' data or impact services.
- Relevant sanitized logs, screenshots, and expected versus observed behavior.
- Any recommended remediation or mitigation.

Do not include credentials, personal information, or other sensitive data unless a secure exchange method has been agreed.

## Authorization and scope

### Allowed without separate written permission

- Read and review publicly available repository source code, documentation, and release artifacts.
- Download published labs and run them **locally**, in environments you control, according to their documentation and applicable licenses.
- Examine release checksums, published verification evidence, and documented security assumptions.
- Report suspected problems through the private reporting process above.

### Not authorized without prior explicit written permission

- Active penetration testing of `framedby.ms`, including automated vulnerability scanners, fuzzers, brute-force or enumeration tools, and exploit attempts.
- Denial-of-service, load, stress, or availability testing.
- Attempts to access accounts, secrets, private data, or systems belonging to other people or organizations.
- Social engineering, phishing, credential attacks, or physical-security testing.
- Testing GitHub Pages hosting infrastructure, GitHub services, the DNS provider, or other third-party infrastructure on Framedby's behalf.
- Modifying or deleting site content, bypassing access controls, or persisting access.

A scanner-identification header (including a HackerOne-style header) **does not grant authorization**. If active testing is considered, a separately agreed written scope must specify assets, permitted techniques, limits, duration, contacts, and stop conditions. Framedby cannot authorize testing of infrastructure it does not own or control.

## Educational labs versus unintended vulnerabilities

Some Framedby labs intentionally demonstrate insecure behavior in controlled, synthetic, or isolated environments. Those **documented educational behaviors are not, by themselves, vulnerabilities in the Framedby website**.

We do welcome reports of unintended vulnerabilities in the lab tooling, build and release process, dependencies, downloadable artifacts, or website—for example, cases where a lab unexpectedly affects its host environment or exceeds its documented scope.

Run downloaded experiments in an isolated environment appropriate to their risk. Never point educational attack demonstrations at systems without authorization.

## Handling and disclosure

We aim to acknowledge valid reports, assess impact, reproduce the finding where possible, and coordinate remediation and disclosure with the reporter. Response times and remediation timelines are **not guaranteed**. We may request additional information and may decline reports outside the scope of this policy.

Please allow time for investigation before public disclosure and coordinate any publication of vulnerability details with the maintainer. We do not currently promise monetary rewards or operate a public bug bounty program.

This policy does not grant legal immunity or override applicable law, platform terms, or third-party security policies.

## Supported versions

Framedby is an evolving research and publication project. Security fixes are generally targeted at the **current website deployment and actively maintained release artifacts**. Older experimental downloads may remain available for reproducibility and should not be assumed to receive ongoing security maintenance.

## Questions and policy updates

For general, **non-sensitive** questions about the project, use [GitHub Discussions](https://github.com/MANU-de/Fraimedby_ms/discussions). Do not use Discussions to disclose vulnerabilities.

This policy may be updated as Framedby's infrastructure, releases, and disclosure process mature.
