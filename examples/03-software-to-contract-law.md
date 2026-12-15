# Backend engineer describes a freelancer contract

Real output. Produced on 2026-12-15 by piping the prompt from `dt` into the Codex CLI (`codex exec`, model gpt-6.1-terra, read-only sandbox). Not edited, apart from shifting headings down one level.

The model added one link on its own (Cornell LII, liquidated damages). We opened it and it uses the term as described.

## Command

```sh
bin/dt translate --from "backend software engineering" --to "contract law" --run "codex exec --skip-git-repo-check -" < input.txt
```

## Input

> I want a contract with my freelancers that works like an API contract: a clear interface for what they deliver, versioned so we can change scope without rewriting everything, an SLA for response times, and a fallback if they break it.

## Output

### Restate

You want a freelancer agreement with an API-like specification: each engagement has defined outputs and response expectations. You also want a controlled way to change scope over time and a predictable response when a commitment is missed.

### Mapping table

The target terms below describe common contract structures. Their legal effect depends on the agreement and applicable law.

| Source term | Target term | What carries over | Where it breaks |
|---|---|---|---|
| API contract | **Services agreement** — the agreement setting the parties’ ongoing obligations | Defines what each side can expect. | A legal agreement also addresses payment, ownership and enforceability; it cannot automatically enforce itself. |
| Endpoint specification | **Statement of work** — a document describing the work for a particular engagement | Separates engagement-specific work from reusable terms. | A statement of work must be incorporated into the agreement and may need to address price and timing as well as outputs. |
| Response payload | **Deliverable** — an item or result the freelancer must provide | Identifies what comes back and in what form. | Creative or professional work may require judgment that a schema cannot fully capture. |
| Schema validation | **Acceptance criteria** — agreed standards for deciding whether a deliverable is satisfactory | Makes checking an output more predictable. | Passing a checklist may not resolve every quality dispute; the parties also need a review process. |
| Versioned configuration | **Amendment** — an agreed change to existing contract terms | Preserves a record of changes over time. | A new version number alone does not establish that both parties agreed to the change. |
| Change request | **Change order** — a documented, agreed change to the work, price or schedule | Defines a controlled path for changing scope. | The agreement should say who can approve it and what happens while approval is pending. |
| SLA | **Service-level commitment** — an agreed, measurable standard for a service, such as response time | Sets an expectation that can be checked. | A response is not necessarily a resolution; working hours, channels and exceptions affect measurement. |
| Breaking the contract | **Breach** — failure to perform an obligation required by the agreement | Identifies a departure from an agreed commitment. | Whether a failure is a breach, and what follows, can depend on the contract and applicable law. |
| Retry or fallback | **Cure period** — an agreed opportunity and time to correct a failure | Gives the freelancer a chance to fix a problem. | Some failures cannot be corrected, and a cure period is useful only if its trigger and duration are clear. |
| Error handling | **Remedy** — a contractual or legal response to a failure | Plans what happens after a missed commitment. | A remedy may require notice, proof or negotiation; it does not execute automatically. |

### No counterpart

- **Automatic deployment:** Updating a repository or sending a new specification does not by itself ensure an enforceable contract change. The parties need an agreed approval method.
- **Backward compatibility:** A previous scope can remain relevant to unfinished work, payment or disputes even after a new scope is agreed. The agreement should say which version governs which work.
- **Worker classification:** The legal distinction between an independent contractor and an employee has no direct API equivalent. It can depend on the actual working relationship and local law, not just the agreement’s label.
- **Legal remedies:** A monetary consequence is not simply an error code. For example, under the U.S. law discussed by Cornell’s Legal Information Institute, a preset payment for breach can be challenged if it is punitive; rules vary by jurisdiction. [Cornell LII: liquidated damages](https://www.law.cornell.edu/wex/liquidated_damages)

### Rewritten description

```text
Prepare a reusable freelancer services agreement with a separate statement of
work for each engagement. Each statement of work should specify the deliverables,
their format, delivery dates, acceptance criteria, review process, price and
payment terms.

Provide a change-order process so both parties can approve changes to scope,
price and schedule without rewriting the agreement. Identify the applicable
version of each statement of work and specify what happens to work already
underway when a change is approved.

Include measurable response-time commitments, specifying the communication
channels, working hours, when the response clock starts and any exceptions.

For missed commitments or unacceptable deliverables, specify notice, an
opportunity to correct the failure where appropriate, and the available remedies,
including when termination may be available. Tailor the agreement and remedies to
the applicable jurisdiction.
```

### Questions an expert would ask first

1. Which jurisdiction’s law should govern the agreement, and where are the freelancers located?
2. What kinds of work and deliverables are involved, and how will you decide whether each is acceptable?
3. What response times, channels and working hours do you need, and does a response need to resolve the issue?
4. Who can approve scope changes, and how should changes affect work already underway, price and deadlines?
5. If a freelancer misses a commitment, which outcomes do you want available: correction, a fee adjustment, termination or another remedy?

### Words to learn next

- **Incorporation by reference** — making another identified document part of an agreement; it matters when the reusable agreement refers to a statement of work.
- **Order of precedence** — a rule stating which document controls if terms conflict; it matters when an engagement’s scope differs from the reusable agreement.
- **Intellectual property assignment** — a transfer of ownership rights in work; it matters if you expect to own the freelancers’ deliverables.
