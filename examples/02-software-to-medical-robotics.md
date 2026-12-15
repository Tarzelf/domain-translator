# Software engineer describes a medical-robotics idea

Real output. Produced on 2026-12-15 by piping the prompt from `dt` into the Codex CLI (`codex exec`, model gpt-6.1-terra, read-only sandbox). Not edited, apart from shifting headings down one level.

The model added two FDA links on its own. We could not open them from our test machine (HTTP 401), so treat them as unchecked.

## Command

```sh
bin/dt translate --from "software engineering (Agile, git)" --to "medical robotics" --run "codex exec --skip-git-repo-check -" < input.txt
```

## Input

> We want to start a new branch of the company for a surgical-assist robot. Each arm capability is a feature branch. We ship in two-week sprints, merge to main only after CI passes, and roll back fast if a release breaks something. New motion behaviors go behind feature flags and get turned on for a few hospitals first as a canary. The backlog is the list of procedures we want to support, and the MVP is suturing assist.

## Output

### Restate

You want to establish a surgical-robotics business that develops arm capabilities independently, integrates them through automated checks, and works in two-week iterations. You envision suturing assistance as the first release, then expanding to more procedures while introducing new motion behaviors gradually and reverting problematic releases quickly.

### Mapping table

| Source term | Target term | What carries over | Where it breaks |
|---|---|---|---|
| New company branch | **Medical-device business unit** — a team responsible for developing and supporting a device | A dedicated group owns the product. | It also needs clinical, quality, regulatory, manufacturing and support responsibilities. |
| Feature branch | **Subsystem development** — separate work on a defined part of the robot | Teams can develop arm capabilities in parallel. | Physical components and shared controls interact; an arm capability cannot be assessed in isolation. |
| Two-week sprint | **Development iteration** — a time-boxed cycle of engineering work | Frequent planning, prototypes and reviews remain useful. | A sprint boundary does not imply the device is ready for clinical use. |
| Merge to main | **Controlled design baseline** — an identified, reviewed version of the device design | Approved work joins a shared reference version. | Integration requires review of hardware, software, interfaces, documentation and risk, not just a code merge. |
| CI passes | **Verification** — evidence that the design meets specified requirements | Automated checks can catch regressions early. | Passing software checks alone does not establish physical performance or suitability for clinical use. FDA guidance discusses testing at unit, integration and full-system levels. [FDA guidance](https://www.fda.gov/media/194987/download) |
| Release | **Device release** — authorization of a specified configuration for a specified use | A known version is made available to users. | Release decisions include applicable regulatory status, manufacturing controls, training and hospital readiness. |
| Rollback | **Corrective action** — an action to address a detected problem and its cause | Teams need a prepared response to failures. | Reverting software cannot undo an injury or a motion already performed; an earlier configuration must also be appropriate for use. |
| Feature flag | **Controlled configuration** — a documented set of enabled device functions | Capabilities can be restricted to defined configurations. | Turning on a motion may change the device’s risks or authorized use; a switch alone does not establish that it is safe or permitted. |
| Canary at a few hospitals | **Clinical investigation** — a planned study of a device in people | Limited initial use can generate evidence under defined conditions. | Hospitals and patients cannot serve as an ordinary production experiment. Required oversight depends on the study and jurisdiction. [FDA overview](https://www.fda.gov/vaccines-blood-biologics/device-submissions-cber-regulated-products/investigational-device-exemptions-ides-cber-regulated-products) |
| Procedure backlog | **Intended-use roadmap** — a prioritized list of clinical uses being considered | Future procedures can be prioritized and developed incrementally. | Each procedure may involve different anatomy, instruments, risks and evidence; adding one is more than adding a software feature. |
| Suturing MVP | **Initial intended use** — the specific clinical task and conditions for the first device | Suturing assistance can focus the first development effort. | “Suturing assist” alone does not specify the procedure, users, setting, degree of automation or evidence needed. |

### No counterpart

**From software to robotics:** A fast rollback has no equivalent for reversing a physical action already taken during surgery. Likewise, a successful merge does not establish that the combined robot performs safely in contact with tissue.

**From robotics to software:** The source description does not account for these decisions:

- **Risk management** — identifying possible harm and reducing it throughout the device’s life. This includes unintended motion, loss of control and failures involving instruments or tissue.
- **Human factors** — how surgeons and staff understand and operate the device, including under pressure.
- **Clinical evidence** — information used to assess performance and safety in the intended clinical setting.
- **Regulatory authorization** — permission or clearance applicable to a device and use in a particular jurisdiction; the route depends on the device and its changes.
- **Sterility and reprocessing** — keeping patient-contact components appropriately clean and making reusable components safe for subsequent use.
- **Incident response and liability** — investigating harm or malfunction, fulfilling applicable reporting duties and determining responsibilities.

### Rewritten description

We plan to establish a medical-device business unit to develop a surgical-assist robot, with suturing assistance as its initial intended use. We will define the clinical task, intended users, operating setting and degree of surgeon control before fixing the initial device requirements.

Arm functions will be developed in parallel using two-week engineering iterations and integrated into controlled device configurations. Integration and release decisions will use documented requirements, risk assessment and verification across software, hardware and the complete system. New motion behaviors will be enabled only in configurations assessed for their intended use. Any initial use at selected hospitals will follow the applicable clinical and regulatory pathway. We will maintain a planned response to malfunctions, including safe stopping, investigation and corrective action. Future procedures will be prioritized as an intended-use roadmap, with their associated requirements and evidence assessed before use.

### Questions an expert would ask first

1. Which procedure, anatomy and surgical setting does “suturing assist” cover first?
2. What does the surgeon control directly, and what motions, if any, does the robot initiate or execute autonomously?
3. Who are the intended users, and how will they intervene or stop the robot during a malfunction?
4. Which countries are the initial development and clinical-use targets?
5. What evidence and performance criteria would establish that the initial configuration is ready for its intended use?

### Words to learn next

- **Design controls** — a structured way to define, review and document device development; they connect the intended use to the finished design.
- **Hazard analysis** — a systematic examination of situations that could cause harm; it helps determine which motion behaviors and failures need controls.
- **Validation** — evidence that the finished device meets user needs in its intended use; it helps distinguish a robot that meets specifications from one suited to the actual surgical task.
