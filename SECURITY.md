# Security policy

## Reporting a vulnerability

If you believe you have found a security issue in `grant-assistant-oss`,
please **do not open a public issue**. Instead, contact the maintainers
privately at the address listed in the repository description.

You can expect:

- An acknowledgement within 3 working days.
- A first assessment within 10 working days.
- A coordinated disclosure window agreed with you before any public
  write-up.

We treat the following as in scope:

- Vulnerabilities in this project's code that could lead to data
  exfiltration from a user's local environment.
- Vulnerabilities in default LLM-provider configurations that could
  cause unintended data leakage to a provider.

Out of scope:

- Issues that depend on the user pasting confidential funder material
  into the tool against documented guidance. The README and
  `CONTRIBUTING.md` instruct contributors and pilots not to do this.
- Generic concerns about LLM hallucination. Output is a draft for
  human review by design.
