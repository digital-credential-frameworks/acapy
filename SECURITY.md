[//]: # (SPDX-License-Identifier: CC-BY-4.0)
# ACA-Py Security Policy

> **To report a vulnerability, [open a private GitHub security report](https://github.com/digital-credential-frameworks/acapy/security/advisories/new).**
> Please do not use public issues, pull requests or Discord.

## About this document

This document defines how security vulnerability reporting is handled in ACA-Py,
part of [Digital Credential Frameworks](https://github.com/digital-credential-frameworks) (DCF), an LF Decentralized Trust
(LFDT) project.
The approach aligns with the [LF Decentralized Trust Security Policy]. Please
review that document to understand the basis of the security reporting for ACA-Py.

[LF Decentralized Trust Security Policy]: https://lf-decentralized-trust.github.io/governance/governing-documents/security/

This vulnerability policy borrows heavily from the
recommendations of the OpenSSF Vulnerability Disclosure working group. For
up-to-date information on the latest recommendations related to vulnerability
disclosures, please visit the [GitHub of that working
group](https://github.com/ossf/wg-vulnerability-disclosures).

If you are already familiar with the security policies of ACA-Py, and
ready to report a vulnerability, please jump to [Report Intakes](#report-intakes).

## What Is a Vulnerability Disclosure Policy?

No piece of software is perfect. All software (at least, all software of a
certain size and complexity) has bugs. In open source development, members of
the community or the public find bugs and report them to the project. A
vulnerability disclosure policy explains how this process functions from the
perspective of the project.

This vulnerability disclosure policy explains the rules and guidelines for
ACA-Py. It is intended to act as both a reference for
outsiders–including both bug reporters and those looking for information on the
project’s security practices–as well as a set of rules that maintainers and
contributors have agreed to follow.

## Security Team

The current ACA-Py security team is:

| Name            | Email ID                   | Discord ID      | Area/Specialty     |
| --------------- | -------------------------- | --------------- | ------------------ |
| Stephen Curran  | swcurran@cloudcompass.ca   | swcurran        | Generalist         |
| Emiliano Sune   | emiliano.sune@quartech.com | esune           | Python             |
| Wade Barnes     | wade@neoterictech.ca       | wadebarnes      | GHA and Deployment |
| Mourits de Beer | mourits.debeer@didx.co.za  | friendlyfire137 | Python             |
| Jamie Hale      | jamie.hale@quartech.com    | jamshale        | Python             |

The security team for ACA-Py must include at least three project
Maintainers that agree to carry out the following duties and responsibilities.
Members are added and removed from the team via approved Pull Requests to this
repository. For additional background into the role of the security team, see
the [People Infrastructure] section of the LF Decentralized Trust Security Policy.

[People Infrastructure]: https://lf-decentralized-trust.github.io/governance/governing-documents/security/#people-infrastructure

**Responsibilities:**

1. Acknowledge the receipt of vulnerability reports to the reporter within 2
   business days.

2. Assess the issue. Engage with the reporter to ask any outstanding questions
about the report and how to reproduce it. If the report was received by email
and may be a security vulnerability, open a GitHub Security Advisory on the
repository to manage the report. If the report is not considered a
vulnerability, then the reporter should be informed and this process can be
halted. If the report is a regular bug (but not a security vulnerability), the
reporter should be informed (if necessary) of the regular process for reporting
issues.

3. Some issues may require more time and resources to correct. If a particular
report is complex, discuss an embargo period with the reporter during which
time the report will not be publicly disclosed. The embargo period should be
negotiated with the reporter and must not be longer than 90 days.

4. Create a patch for the issue (see [Private Patch Deployment
   Infrastructure](#private-patch-deployment-infrastructure)).

5. Request a CVE for the issue (see the [CNA/CVE Reporting](#cnacve-reporting)
   section).

6. Decide a date for the public release of the vulnerability report, the date
   the embargo period ends.

7. If applicable, notify members of the embargo list of the vulnerability,
upcoming patch and release, as described above.

8. Publish a new (software) release in which the vulnerability is addressed.

9. Publicly disclose the issue within 48 hours after the release via a
GitHub security advisory (see the [(GitHub) Security
Advisories](#github-security-advisories) section for details).

## Discussion Forums

Discussions about each reported vulnerability should be carried out in the
private GitHub security advisory about the vulnerability. If necessary, a private
channel specific to the issue may be created on the LF Decentralized Trust Discord server
with invited participants added to the discussion.

## Report Intakes

**Report vulnerabilities in ACA-Py by opening a [private GitHub security
report](https://github.com/digital-credential-frameworks/acapy/security/advisories/new).**
The report is private until it is published, and the security team handles the
discussion, fix, CVE and disclosure in it.
See GitHub's guide to [privately reporting a security vulnerability] for help.

Include a description of the issue, the steps to reproduce it, the affected
versions and, if known, any mitigations.

If you are unable to use GitHub, you may instead email the [LF Decentralized
Trust security list](mailto:security@lists.lfdecentralizedtrust.org), naming
this repository and including the same details. Email is slower to
handle, as the security team must open a GitHub report on your behalf.

[privately reporting a security vulnerability]: https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing/privately-reporting-a-security-vulnerability

## CNA/CVE Reporting

ACA-Py maintains a list of **Common Vulnerabilities and Exposures
(CVE)** and uses GitHub as its **CVE numbering authority (CNA)** for issuing
CVEs.

## Embargo List

ACA-Py maintains a private embargo list. If you wish to
be added to the embargo list, please email the [LF Decentralized Trust Foundation security
mailing list](mailto:security@lists.lfdecentralizedtrust.org), including the project name
(ACA-Py) and reason for being added to the embargo list. Requests
will be assessed by the ACA-Py security team in conjunction with the
appropriate LF Decentralized Trust Staff, and a decision will be made to accommodate or not
the request.

For more information about the embargo list, please see the [Embargo List
section of the LF Decentralized Trust Security
Policy](https://lf-decentralized-trust.github.io/governance/governing-documents/security/#embargo-list).

## (GitHub) Security Advisories

ACA-Py uses GitHub Security Advisories to manage the public
disclosure of security vulnerabilities.

## Private Patch Deployment Infrastructure

In creating patches and new releases that address security vulnerabilities,
ACA-Py uses the private development features of GitHub for security
vulnerabilities. GitHub has [extensive
documentation](https://docs.github.com/en/code-security/security-advisories/repository-security-advisories)
about these features.
