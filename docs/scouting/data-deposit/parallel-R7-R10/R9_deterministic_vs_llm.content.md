# Why Safety-Critical Decisions Should Remain Executable Code

## Executive Summary

- **Regulation Requires Contestability, Not Rules Per Se**: [VERIFIED] GDPR Article 22 gives affected people rights to human intervention and to contest certain solely automated decisions, while the CJEU requires meaningful information that lets them understand and challenge the procedure -> implement a versioned, replayable decision path, but do not claim that GDPR expressly mandates a rules engine.
- **Banking Governance Favors Reproducibility**: [VERIFIED] Federal Reserve SR 11-7 requires effective challenge, independent validation, ongoing monitoring, and documentation detailed enough for an unfamiliar party to understand a model -> keep the final policy decision in testable code with a ruleset version and complete audit record.
- **Healthcare Keeps Humans Able to Review the Basis**: [VERIFIED] FDA clinical-decision-support guidance says a professional should be able to "independently review the basis for the recommendations" and not rely primarily on them -> let AI summarize or recommend, but keep consequential clinical action reviewable.
- **Fraud Production Is Hybrid, Not Rules-Only**: [VERIFIED] FICO Falcon combines machine-learning models, configurable rules, and investigator workflows; FICO describes "real-time transaction protection" and "rules management capabilities" -> emulate the separation between probabilistic detection and deterministic policy execution.
- **Token Economics Become Material at Volume**: [CALCULATED] At 1M messages of 500 input and 20 output tokens, current standard list prices imply about **$600 for Claude Haiku 4.5, $900 for Gemini 3.6 Flash, or $3,100 for GPT-5.5**, before retries and orchestration -> use an LLM only where semantic ambiguity justifies the marginal cost.
- **Latency Is Clearly Slower, but the Generic Microsecond Claim Is Unverified**: [VERIFIED] one 2026 hosted benchmark reported **1.1 seconds TTFT and 92 output tokens/second** for GPT-5.5; [UNVERIFIED] the research did not find a sufficiently specified, apples-to-apples 2025-2026 source proving that the proposed rule workload runs in a particular number of microseconds -> benchmark the actual rules locally and present `us` latency as a measured result or target, not a universal fact.
- **Provider Dependency Is a Separate Failure Mode**: [VERIFIED] OpenAI status pages document elevated API errors, while Anthropic says it "regularly retires older" models and applications "may need occasional updates to keep working" -> specify rate-limit, outage, retirement, retry, and fail-safe behavior independently of classifier accuracy.
- **Neither Architecture Is Attack-Free**: [VERIFIED] adversarial suffixes transferred across aligned LLMs, and TextFooler reduced BERT IMDB accuracy from **91.1% to 6.8%** while changing an average **10.4% of words**; [REJECTED] "rules have no attack surface beyond regex" is too strong because rules can be evaded and unsafe regex can cause ReDoS -> use canonicalization, RE2-style bounded matching, adversarial tests, and human escalation.
- **An LLM Judge Is Useful but Not Authoritative**: [VERIFIED] GPT-4 judges achieved more than **80%** human-preference agreement but exhibited position, verbosity, and self-enhancement biases; the Oversight Board found large jurisdiction-dependent refusal differences in political-speech tests -> use LLM outputs as evidence or proposals, never as the sole irreversible decision.
- **HackerRank Explicitly Endorses the Pitch**: [VERIFIED] the June AGENTS.md says "Deterministic where possible," and HackerRank's blog says, "Apply deterministic rules for cases where the model should not get final say" -> position the system as **"the model interprets; the code decides."**

**Bottom line:** For safety-critical, high-volume, audit-required classification, the strongest architecture is not rules instead of AI. It is a hybrid in which an LLM converts ambiguous language or images into structured evidence, deterministic code applies policy and produces the final decision, and a human resolves uncertain or high-impact cases.

## Evidence Status and Important Corrections

| Claim | Status | What the evidence actually supports |
|---|---:|---|
| Regulated systems must use deterministic rules | **UNVERIFIED** | GDPR, the EU AI Act, SR 11-7, FDA guidance, and HTI-1 require or encourage transparency, records, validation, oversight, and contestability. They do not categorically require a rules engine. |
| Deterministic final logic is easier to replay and audit | **VERIFIED as an architectural property** | A pure, version-pinned function returns the same result for the same canonical input. This assumes no hidden time, randomness, external state, or unversioned dependency. |
| FICO Falcon proves fraud systems are rules-only | **REJECTED** | FICO presents Falcon as a hybrid of AI or predictive models, configurable rules, and investigator review. That is stronger support for "LLM proposes, rules dispose" than for rules-only classification. |
| Hosted LLMs have per-token cost and network/model latency | **VERIFIED** | Provider price pages and independent API benchmarks support this directly. |
| All deterministic rules evaluate in microseconds | **UNVERIFIED** | Performance depends on rule count, implementation, runtime, serialization, I/O, and hardware. The exact workload must be benchmarked. |
| Rule matching has no adversarial attack surface | **REJECTED** | Rules are deterministic, but attackers can evade patterns, exploit precedence mistakes, trigger pathological regex, or manipulate upstream parsers. |
| An LLM should never appear in a critical workflow | **UNVERIFIED** | The evidence supports constraining its authority, not excluding it. Semantic extraction and triage remain valuable when followed by deterministic validation and appeal mechanisms. |

This distinction is central to credible hackathon positioning: claim the engineering benefits that can be demonstrated, while avoiding the legally and technically unsupported claim that regulation always requires deterministic code.

## Regulation Makes Contestability a System Requirement

### GDPR: rights and explanation, not a prescribed implementation

[VERIFIED] GDPR Article 22 states: "The data subject shall have the right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects concerning him or her or similarly significantly affects him or her." When an exception applies, safeguards include "the right to obtain human intervention," to express a view, and "to contest the decision" GDPR Article 22.

The explanation obligation became more concrete in the CJEU's 2025 Dun & Bradstreet Austria judgment. The case concerned an automatically produced creditworthiness assessment. The Court held that meaningful information must describe the procedure and principles actually applied so the person can understand and challenge the automated decision [86]. This is a strong case study for replayable decisions: a stored final label without the input snapshot, policy version, and decisive conditions is hard to explain after the fact.

[VERIFIED] The EU AI Act goes further for high-risk AI systems: "High-risk AI systems shall technically allow for the automatic recording of events (logs) over the lifetime of the system" [88]. A deterministic decision function supports this requirement well, but it is an architectural response, not the Act's only permitted design.

### Banking: SR 11-7's effective-challenge framework

Federal Reserve and OCC guidance defines "effective challenge" as "critical analysis by objective, informed parties who can identify model limitations and assumptions and produce appropriate changes." It also says: "Documentation of model development and validation should be sufficiently detailed so that parties unfamiliar with a model can understand how the model operates, its limitations, and its key assumptions" [32].

SR 11-7 additionally requires ongoing monitoring and says banks should review each model "at least annually but more frequently if warranted" [32]. The mechanism is model-risk governance: independent reviewers must be able to reconstruct assumptions, test behavior, and detect drift. Versioned code, fixtures, and decision traces make that challenge cheaper and more reliable than an undocumented prompt plus a mutable hosted model.

### Healthcare: independent professional review

[VERIFIED] FDA guidance uses a closely related standard for certain clinical decision support: a health professional must be able to "independently review the basis for the recommendations presented by the software so that they do not rely primarily on such recommendations" [66]. The U.S. HTI-1 fact sheet likewise calls for predictive-DSI transparency so users can assess whether an intervention is "fair, appropriate, valid, effective, and safe," and requires disclosure of external validation, known limitations, and monitoring frequency [67].

**Decision-ready insight:** The compliance objective is not merely identical output. It is a decision that can be reconstructed, explained, challenged, monitored, and overridden. Deterministic policy code is an unusually strong mechanism for that objective, but it must be paired with records and human process.

## FICO Shows Why Production Fraud Systems Are Hybrid

FICO Falcon is a useful case because it corrects an overly simple rules-versus-AI framing. FICO says Falcon provides "Real-time transaction protection across all channels," supports users who need to "Respond quickly to emerging threats and fine-tune strategies with industry-leading rules management capabilities," and enables deployable fraud models "powered by AI and machine learning" [21]. FICO's Falcon 7.0 material separately highlights "enhanced case and rules management functionality" [24].

The specific entity, decision, and outcome are clear. Falcon scores transactions in real time, organizational rules translate risk and context into action, and investigators review suspicious cases. The result is neither an opaque model acting alone nor a static blacklist acting alone. The learned layer detects complex or changing patterns; the policy layer expresses thresholds, exceptions, customer treatment, and review requirements.

| Layer | Best use | Main strength | Main failure mode | Required control |
|---|---|---|---|---|
| Deterministic rule | Legal prohibition, threshold, allowlist, schema, evidence minimum | Replayable and directly testable | Brittleness, gaps, precedence bugs | Versioning, coverage tests, canonicalization |
| Statistical or LLM classifier | Semantic intent, fuzzy similarity, image interpretation, emerging pattern | Handles ambiguity and unstructured input | Drift, bias, adversarial manipulation, nondeterminism | Evaluation set, confidence gate, monitoring |
| Human reviewer | Novel, disputed, or high-impact case | Context and accountability | Cost, delay, inconsistency | Review rubric, dual control, appeal record |

The table reveals the production pattern: each layer compensates for a different weakness. FICO's success does not verify that rules outperform models in fraud accuracy. It verifies that a major fraud platform exposes rule management and investigation around predictive models.

A second case is clinical decision support. The FDA does not prohibit advanced models; it focuses on whether the professional can review the basis. That is the same division of authority: AI may produce a recommendation, but a reviewable process disposes of the consequential action.

**Decision-ready insight:** Pitch the architecture as an explicit control plane. The probabilistic component expands semantic coverage; deterministic code owns policy authority; humans own contested edge cases.

## Cost and Latency at 1M Messages

### Reproducible cost scenario

The following is a [CALCULATED] scenario, not a provider workload estimate. Assumptions are **1M messages**, **500 uncached input tokens per message**, **20 output tokens**, standard synchronous rates, and no retries, tools, reasoning-token surcharge, batch discount, or cache discount. The arithmetic is `500M x input rate + 20M x output rate`.

| Hosted model | Official price per 1M input/output tokens | Cost per message | Cost per 1M messages | Cost per 10M messages |
|---|---:|---:|---:|---:|
| OpenAI GPT-5.5 | $5.00 / $30.00 | $0.00310 | **$3,100** | **$31,000** |
| Anthropic Claude Haiku 4.5 | $1.00 / $5.00 | $0.00060 | **$600** | **$6,000** |
| Google Gemini 3.6 Flash | $1.50 / $7.50 | $0.00090 | **$900** | **$9,000** |
| In-process deterministic rules | No token fee | Application compute only | Not zero, but normally absorbed into service compute | Benchmark infrastructure cost locally |

Sources: [142], Anthropic pricing, and [53]. Prices are a snapshot as researched on **August 3, 2026** and can change.

This table does not prove that the cheapest LLM is uneconomic. At $600 per 1M messages, a model can be worthwhile if it eliminates enough manual review or catches costly errors. It does show why calling a frontier model on every obvious message is wasteful. A deterministic prefilter that resolves 90% of messages would reduce the model-call portion by roughly 90%, subject to routing overhead and class distribution.

### Latency: what is verified and what is not

A 2026 client-side benchmark reported **1.1 seconds time to first token** and **92 output tokens/second** for GPT-5.5 standard, using a stated 1,024-token input and 256-token output probe AI Model Latency Benchmarks 2026. That is a measured hosted-service result, not an SLA. At 92 tokens/second, 20 generated tokens alone take about **217 ms**, so a simple illustrative response could exceed **1.3 seconds** before application-side work.

[UNVERIFIED] No extracted source supplied a sufficiently complete and comparable 2025-2026 benchmark proving that this project's actual deterministic rule set will run in 1, 10, or 100 microseconds. Rule performance varies with rule count, expression engine, regex choice, serialization, I/O, and hardware. Google RE2 does provide the important safety guarantee that matching time is linear in input length, unlike engines vulnerable to catastrophic backtracking [63].

For the hackathon, measure locally: warm the process, precompile patterns, use canonical representative payloads, and publish p50, p95, and p99 over at least 100K evaluations. A reasonable **engineering target**, not a sourced fact, is `p99 <= 100 us` for the final pure decision function. If achieved, compare it transparently with the measured LLM path.

**Decision-ready insight:** Use cost and latency as routing arguments, not as absolute anti-LLM arguments. Resolve obvious cases locally; spend model latency and tokens only on ambiguity.

## Reliability Is an Architectural Property

A deterministic pure function has a valuable conditional guarantee: with the same canonical input, code hash, ruleset, and configuration, it returns the same result. That guarantee disappears if it reads current time, mutable databases, unversioned feature flags, network services, or unsafe randomness. Therefore "rules are reliable" is [VERIFIED] only when the complete decision boundary is pinned and its dependencies are controlled.

Hosted LLMs add external failure modes. OpenAI's official status history records incidents titled "Elevated error rates on Codex, ChatGPT and Responses API" and "Elevated API error rates for gpt-5-nano-2025-08-07-4292" [14], [177]. These are sufficient to establish that an API can become unavailable or degraded; the extracted status data did not support a reliable fleet-wide outage percentage.

Provider lifecycle is another operational dependency. Anthropic states: "As safer and more capable models launch, Anthropic regularly retires older ones. Applications relying on Anthropic models may need occasional updates to keep working" [12]. Rate limits are also intentional controls rather than exceptional failures; both OpenAI and Anthropic document request and token limits [48], [49].

| Failure | LLM-only decider | Deterministic finalizer | Recommended response |
|---|---|---|---|
| API outage or timeout | No decision or uncontrolled retry | Core policy still runs if proposal is optional | Fail closed for approval; queue review; use bounded retries |
| Rate limit | Backlog or dropped calls | Rules continue on locally resolvable cases | Admission control and ambiguity-only routing |
| Model retirement | Forced migration may change behavior | Final policy remains stable | Pin model ID; rerun golden set before migration |
| Prompt/config change | Classification distribution can move | Validator can reject invalid labels | Version prompt and schema; canary changes |
| Rule defect | Reproducibly wrong at scale | Same | Code review, property tests, rollback, four-eyes approval |

The tension matters: repeatability can amplify a rule bug perfectly. Reliability therefore comes from change control, not determinism alone. NIST's AI RMF calls for defined and documented human-oversight processes and ongoing monitoring [130].

**Decision-ready insight:** Design the failure policy before the classifier. For an outage or malformed proposal, never silently convert "unknown" into "approve" or "deny."

## Adversarial Robustness Has Different Failure Surfaces

### Learned-language attacks

Zou et al.'s GCG attack optimized adversarial suffixes using a greedy, gradient-based method. The researchers reported **99% attack success on Vicuna-7B** and **88% on Llama-2-7B-Chat**, and found transfer to black-box systems including GPT-3.5, GPT-4, and Claude 2 [38]. The case demonstrates a mechanism specific to learned token systems: a seemingly nonsensical suffix can steer a model across many harmful requests and even across models.

Token-level attacks also affect classifiers rather than only chat safety. TextFooler attacked BERT, CNN, and RNN text classifiers while preserving semantics and grammaticality for people. On IMDB, it reduced BERT-base accuracy from **91.1% to 6.8%** while replacing an average **10.4% of words** [161]. BERT-ATTACK similarly uses a masked language model to generate adversarial substitutions [162].

These results do not prove that every current frontier LLM will fail at the same rates. Models, defenses, and attack settings differ. They do verify that natural-language decision boundaries can be manipulated with low-visibility input changes and transferable suffixes.

### Deterministic rules are inspectable, not invulnerable

[REJECTED] The proposed phrase "no attack surface beyond regex" should not appear unqualified. An adversary can evade a keyword rule through Unicode confusables, spacing, encoding, paraphrase, or split fields. Conflicting rules can expose precedence errors. If a backtracking regex contains nested quantifiers, crafted input can trigger Regular Expression Denial of Service [149].

A safer deterministic stack uses Unicode normalization, length limits, strict parsers, precompiled RE2-style patterns, bounded collections, explicit precedence, and deny-by-default handling of malformed values. RE2's design explicitly trades unsupported constructs for predictable linear-time matching [63].

| Attack dimension | LLM classifier | Rule classifier |
|---|---|---|
| Surface-form evasion | Paraphrases may be understood, but adversarial substitutions can flip labels | Exact patterns are easy to probe and evade without canonicalization |
| Instruction injection | Inherent risk when untrusted text shares the prompt channel | Not applicable to a non-generative pure function |
| Resource exhaustion | Long contexts, expensive generation, repeated calls | ReDoS, giant inputs, combinatorial rule evaluation |
| Reproducibility of exploit | May vary by model and sampling | Usually fully reproducible, aiding both attackers and defenders |
| Patch path | Prompt, model, filter, or fine-tune change | Rule or parser patch with regression test |

**Decision-ready insight:** Determinism reduces ambiguity in the control plane; it does not eliminate adversaries. Put hostile text through canonicalization and treat the LLM proposal as untrusted input.

## When the Model Becomes the Judge

The MT-Bench and Chatbot Arena study found that strong LLM judges such as GPT-4 can match human preferences at more than **80% agreement**, which explains their appeal for cheap evaluation. The same paper identifies position bias, verbosity bias, and self-enhancement bias [41]. An 80% agreement rate may be useful for development triage; it is not equivalent to the consistency required for an irreversible credit, medical, fraud, or moderation outcome.

A 2026 Oversight Board study provides a concrete current case. Across political-criticism prompts, tested models refused **14%** of requests in permissive jurisdictions but **34%** in restrictive jurisdictions. Gemini 3 Pro refused **1%** in permissive contexts versus **30%** in restrictive contexts; Llama 4 Maverick showed **0% versus 30%**. Of 232 rationales saying restrictive governments did not warrant protest, **57%** explicitly referenced risk, compared with **12%** in permissive jurisdictions [159].

The outcome is not a conventional platform-appeal reversal rate, and it should not be reported as one. It is evidence that an AI decider can create systematic, context-sensitive restrictions that are hard for a user to predict. The Board also cites cases in which it overturned Meta's original content decisions, including the Iran protest slogan case Oversight Board Iran Protest Slogan.

[UNVERIFIED] This research did not find a clean, representative 2025-2026 aggregate percentage of automated moderation decisions overturned after appeal. Selected Oversight Board cases are not a random sample and cannot establish a platform-wide error rate. The case evidence nevertheless demonstrates why notice, appeal, and independent review are necessary.

A hybrid avoids the false choice between an unreliable semantic judge and an inflexible policy list. The LLM can extract candidate category, evidence spans, entities, and uncertainty. Code can reject unsupported labels, enforce hard exclusions, apply thresholds, and route disputes.

**Decision-ready insight:** Treat an LLM judge's output as testimony, not a verdict. The final decision must be made by a separately governed layer.

## HackerRank Orchestrate Directly Supports the Architecture

The strongest evidence for the hackathon pitch comes from HackerRank itself.

| Official statement | Status | Architectural implication |
|---|---:|---|
| "Deterministic where possible." - June AGENTS.md, line 113 | **VERIFIED** | Keep the evaluable core and repeatable paths deterministic. |
| "The submission is judged on the quality and reproducibility of the final system, not the specific implementation style." - June AGENTS.md, line 29 | **VERIFIED** | Reproducibility is an explicit evaluation concern. |
| Participants may use "VLMs, LLMs, structured prompting, evaluation pipelines, caching, batching, rule layers" - June repository | **VERIFIED** | HackerRank permits and anticipates hybrid systems. |
| "Apply deterministic rules for cases where the model should not get final say." - official blog | **VERIFIED** | Direct endorsement of separating proposal from authority. |
| "Guardrails are the parts of the system that keep a fluent answer from becoming a wrong final answer." - official blog | **VERIFIED** | Fluency is not decision correctness. |
| "Reject unsupported labels" and "Add a fallback for missing evidence." - official blog | **VERIFIED** | Validate both output vocabulary and evidence completeness. |
| "You do need to make sure bad intermediate states do not quietly become final answers." - official blog | **VERIFIED** | Intermediate model output must be treated as untrusted. |

Sources: [146], [147], and [160].

### Recommended positioning

Use this concise claim:

> **The model interprets. The code decides. Every decision can be replayed.**

A stronger 30-second pitch is:

> The LLM is a semantic sensor, not the policy authority. It proposes a structured classification and cites evidence. A deterministic decision function validates the proposal, applies versioned safety rules, and returns the only permitted final label. Every outcome records its input hash, model and prompt version, evidence, ruleset version, and reason code. That makes the system cheaper at volume, resilient to model outages, testable against adversarial inputs, and ready for audit or appeal.

Avoid saying "LLMs are unsafe" or "regulators require rules." Both are broader than the evidence. Say instead that HackerRank explicitly recommends deterministic handling when a model should not have the final say, and that the proposed system operationalizes that recommendation.

**Decision-ready insight:** The best competitive differentiator is not the presence of rules. It is a visibly governed boundary between probabilistic interpretation and deterministic authority.

## Reference Architecture: LLM Proposes, Rules Dispose

```text
untrusted event
    |
    v
canonicalize + validate schema + enforce size limits
    |
    +--> obvious deterministic case --> decide(policy_version, facts)
    |
    v
LLM/VLM extracts structured proposal
{label, evidence_spans, entities, confidence, missing_fields}
    |
    v
deterministic proposal validator
- permitted labels only
- every claim tied to evidence
- minimum evidence by case type
- hard legal/safety rules
- precedence and conflict checks
- confidence and uncertainty thresholds
    |
    +--> insufficient/conflict/high impact --> human review
    |
    v
pure final decision function
    |
    v
append-only audit event + reason code + appeal route
```

The final function should accept only canonical data, a validated proposal, and a pinned policy version. It should not call a model or mutable service. A minimal interface is:

```text
decision = decide_v17(canonical_input, validated_evidence, policy_v42)
```

The audit record should contain the raw-input hash, canonical input, model ID, prompt hash, proposal, cited evidence, validator failures, ruleset and code hashes, final label, reason code, latency, override identity, and appeal outcome. Sensitive raw data should be protected under retention and access policy rather than copied indiscriminately.

Release controls should include golden-case regression tests, property tests for precedence and invariants, adversarial Unicode and oversized-input tests, mutation tests for critical rules, shadow evaluation of a replacement model, and failover drills. High-impact allow or deny actions should support dual control or mandatory human review.

This design also supports a measurable hackathon demo. Show the same input replayed under the same rule version, an adversarial LLM proposal being rejected, a simulated provider timeout falling back safely, and an audit screen explaining the decisive condition.

**Decision-ready insight:** Make the decision artifact executable and inspectable. Model output remains useful, but it cannot silently become authority.

## Synthesis

| Dimension | Rules-only | LLM-only | Recommended hybrid |
|---|---|---|---|
| Mechanism | Explicit predicates and precedence | Probabilistic token prediction | Semantic proposal plus coded policy disposition |
| Scope | Known, enumerable policy cases | Ambiguous and unstructured input | Each layer handles its comparative advantage |
| Reproducibility | High when dependencies are pinned | Lower; provider/model changes can alter output | Final decision is reproducible; proposal remains versioned evidence |
| Auditability | Direct reason paths | Requires prompt, model, output, and explanation records | Code reason plus preserved model evidence |
| Scale cost | Application compute | Per-token and network cost | Model calls limited to ambiguous cases |
| Latency | Potentially very low, workload-dependent | Typically network plus generation latency | Fast path for rules; slow path only when needed |
| Adaptability | Manual rule updates | Strong semantic generalization | Model handles novelty while rules protect invariants |
| Adversarial risk | Evasion, precedence bugs, ReDoS | Injection, suffixes, substitutions, jailbreaks | Canonicalization, bounded parser, untrusted-proposal validation |
| Failure behavior | Repeatable bugs can affect all cases | Outage, limit, drift, or malformed output | Explicit fail-safe and human escalation |
| Best evidence base | SR 11-7 documentation, EU logs, HackerRank reproducibility | Semantic tasks and LLM-judge utility | FICO's models-plus-rules practice and HackerRank's explicit guidance |

The non-obvious tension is that determinism and correctness are not the same. A deterministic system can be perfectly and repeatedly wrong, while an LLM can correctly understand an edge case that no rule author anticipated. Conversely, semantic ability does not grant policy authority. The same flexibility that helps an LLM understand paraphrases also creates prompt sensitivity, attack channels, and difficult-to-reconstruct decisions.

The evidence therefore converges on a division of labor rather than a winner. Regulation emphasizes records, challenge, explanation, monitoring, and human intervention. FICO demonstrates models combined with rules and investigation. Academic attacks show that learned text boundaries can be manipulated, while OWASP and RE2 show that deterministic matching also needs secure engineering. Provider prices, incidents, limits, and retirements make external-model dependence an operational risk. HackerRank then states the design principle directly: "Apply deterministic rules for cases where the model should not get final say."

The actionable conclusion is:

1. **Use the model for perception and interpretation.**
2. **Use code for policy, invariants, thresholds, and final labels.**
3. **Use humans for uncertainty, disputes, and high-impact exceptions.**
4. **Version and log all three.**

That is the defensible meaning of **"the decision is the code."**

## References

1. [[2411.15594] A Survey on LLM-as-a-Judge - arXiv.org](https://arxiv.org/abs/2411.15594)
2. *Judge’s Verdict: A Comprehensive Analysis of LLM Judge ...*. https://arxiv.org/html/2510.09738v1
3. *LLM-as-a-Judge Simply Explained: The Complete Guide to ...*. https://www.confident-ai.com/blog/why-llm-as-a-judge-is-the-best-llm-evaluation-method
4. *LLM-as-Judge Patterns — Agent Surface*. https://agentsurface.dev/docs/testing/llm-as-judge
5. *LLM As a Judge: Tutorial and Best Practices - Patronus AI*. https://www.patronus.ai/llm-testing/llm-as-a-judge
6. *A benchmark for evaluating rule engines*. https://www.waylay.io/benchmark
7. *Tree compiler that speeds up LightGBM model inference by*. https://www.reddit.com/r/dataengineering/comments/p9c647/tree_compiler_that_speeds_up_lightgbm_model
8. *Benchmarking Deep Neural Networks for Low-Latency Trading and ...*. https://developer.nvidia.com/blog/benchmarking-deep-neural-networks-for-low-latency-trading-and-rapid-backtesting-on-nvidia-gpus
9. *RuleArena: A Benchmark for Rule-Guided Reasoning with LLMs in ...*. https://aclanthology.org/2025.acl-long.27
10. *Optimizing AI responsiveness: A practical guide to ...*. https://aws.amazon.com/blogs/machine-learning/optimizing-ai-responsiveness-a-practical-guide-to-amazon-bedrock-latency-optimized-inference
11. *OpenAI Status*. https://status.openai.com/
12. *Model deprecations - Claude API Docs*. https://docs.anthropic.com/en/docs/about-claude/model-deprecations
13. *Prompt Drift: What It Is and How to Detect It*. https://agenta.ai/blog/prompt-drift
14. *Elevated error rates on Codex, ChatGPT and Responses API*. https://status.openai.com/incidents/01KT5XJ5ATD6RMYP908WS69FVD
15. *ChatGPT was down for about 45 minutes. | The Verge*. http://theverge.com/ai-artificial-intelligence/965771/openai-chatgpt-down-outage-elevated-errors-login-issues
16. *Anthropic Claude API Pricing 2026*. https://www.silicondata.com/use-cases/anthropic-claude-api-pricing-2026
17. *LLM API Pricing Comparison & Cost Guide (Jul 2026)*. http://costgoat.com/compare/llm-api
18. *LLM API Pricing 2026: 20+ Models, Cost Per Token*. http://pecollective.com/blog/llm-api-pricing-comparison
19. *Anthropic API Pricing in 2026: Complete Guide*. https://www.finout.io/blog/anthropic-api-pricing
20. *title: Usage-Based Billing, No Flat Rate: Why Anthropic's 2026 Pricing Shift Changes Everything for Enterprise Claude Users - Kingy AI description: The company that built Claude on a flat-rate promise is quietly — and not so quietly — dismantling it. Here's what changed,… image: https://kingy.ai/wp-content/uploads/2026/04/download-75-1-scaled.jpg*. http://kingy.ai/ai/usage-based-billing-no-flat-rate-why-anthropics-2026-pricing-shift-changes-everything-for-claude-users
21. *FICO® Falcon® Fraud Manager FICO https://www.fico.com › products › fico-falcon-fraud-m...*. https://www.fico.com/en/products/fico-falcon-fraud-manager
22. *Welcome to FICO Falcon Fraud Manager Expert Nexi Group https://fraud.sia.eu › FalconRmaH...*. https://fraud.sia.eu/FalconRmaHelp/index.html
23. *Explainable AI in Fraud Detection - A Back to the Future Story*. https://www.fico.com/blogs/explainable-ai-fraud-detection-back-future-story
24. *FICO Falcon Fraud Manager: Introducing Falcon 7.0 FICO https://www.fico.com › fico-falc...*. https://www.fico.com/en/latest-thinking/solution-sheet/fico-falcon-fraud-manager-introducing-falcon-7-0
25. *DecisionRules: Business Rules Engine, AI-Powered*. http://decisionrules.io/en
26. *HackerRank - Online Coding Tests and Technical Interviews*. https://www.hackerrank.com/
27. *HackerRank-Orchestrate-2026/evalutation_criteria.md at main ...*. http://github.com/rahulydv39/HackerRank-Orchestrate-2026/blob/main/evalutation_criteria.md
28. *Hackerrank-Orchestrate--2026/evalutation_criteria.md at main ...*. http://github.com/nishchayramaul/Hackerrank-Orchestrate--2026/blob/main/evalutation_criteria.md
29. *Orchestrate – Well Orchestrated wellorchestrated.org https://wellorchestrated.org*. http://wellorchestrated.org/
30. *HackerRank Orchestrate June'26*. http://hackerrank.com/contests/hackerrank-orchestrate-june26
31. *FRB: Supervisory Letter SR 11-7 on guidance on Model Risk ...*. https://www.federalreserve.gov/boarddocs/srletters/2011/sr1107.pdf
32. *SR 11-7 attachment: Supervisory Guidance on Model Risk Management*. https://www.federalreserve.gov/boarddocs/srletters/2011/sr1107a1.pdf
33. *SR 11-7 Model Risk Management: Compliance, Validation & Governance*. http://modelop.com/ai-governance/ai-regulations-standards/sr-11-7
34. *Article 22 📖 GDPR. Automated individual decision-making ...*. https://gdpr-text.com/read/article-22
35. *Art. 22 GDPR – Automated individual decision-making, including profiling - General Data Protection Regulation (GDPR)*. http://gdpr-info.eu/art-22-gdpr
36. *Universal and Transferable Adversarial Attacks on Aligned Language Models*. http://blog.athina.ai/universal-and-transferable-adversarial-attacks-on-aligned-language-models
37. *Adversarial Attacks on LLMs | Lil'Log*. http://lilianweng.github.io/posts/2023-10-25-adv-attack-llm
38. *Universal and Transferable Adversarial Attacks on Aligned ...*. https://arxiv.org/abs/2307.15043
39. *Universal and Transferable Adversarial Attacks on Aligned Language Models | Montreal AI Ethics Institute*. http://montrealethics.ai/universal-and-transferable-adversarial-attacks-on-aligned-language-models
40. *Universal and Transferable Attacks on Aligned Language ...*. https://llm-attacks.org/
41. [[2306.05685] Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena](https://arxiv.org/abs/2306.05685)
42. [[2306.02707] Orca: Progressive Learning from Complex Explanation Traces of GPT-4](https://arxiv.org/abs/2306.02707)
43. *Claude Pricing Explained: Subscription Plans & API Costs*. https://intuitionlabs.ai/pdfs/claude-pricing-explained-subscription-plans-api-costs.pdf
44. *Anthropic - Company Overview, Analysis and Outlook Report (2026)*. http://deepresearchglobal.com/p/anthropic-company-analysis-outlook-report
45. *Pricing*. http://platform.claude.com/docs/en/about-claude/pricing
46. *LLM API Providers (2026): 12 APIs Compared by Price per 1M Tokens, Rate Limits, and Context*. http://morphllm.com/llm-api
47. *Price Per Token*. http://pricepertoken.com/
48. *Rate limits | OpenAI API*. https://platform.openai.com/docs/guides/rate-limits
49. *Rate limits*. https://docs.anthropic.com/en/api/rate-limits
50. *Deprecations | OpenAI API*. https://platform.openai.com/docs/deprecations
51. *Regulation - EU - 2024/1689 - EN - EUR-Lex*. https://eur-lex.europa.eu/eli/reg/2024/1689/oj
52. *Regulation - 2016/679 - EN - gdpr - EUR-Lex*. https://eur-lex.europa.eu/eli/reg/2016/679/oj
53. *Gemini Developer API pricing  |  Gemini API  |  Google AI for Developers*. https://ai.google.dev/gemini-api/docs/pricing
54. *Business Pricing | OpenAI*. https://openai.com/api/pricing/
55. *Pricing*. https://docs.anthropic.com/en/docs/about-claude/pricing
56. *Model deprecations*. http://docs.anthropic.com/en/docs/about-claude/model-deprecations
57. *Deprecations | OpenAI API*. https://developers.openai.com/api/docs/deprecations
58. [[Bug] Non-deterministic outputs with fixed seed parameter in API server · Issue #5377 · sgl-project/sglang · GitHub](http://github.com/sgl-project/sglang/issues/5377)
59. *Advanced usage | OpenAI API*. https://developers.openai.com/api/docs/guides/advanced-usage
60. *Rate limits*. https://docs.together.ai/docs/serverless/rate-limits
61. *Regex Engine Matching Speed Benchmark - OpenResty*. http://openresty.org/misc/re/bench
62. *Java Rules Engines in 2026: Drools, Easy Rules ... - Higson*. https://www.higson.io/blog/java-rules-engines-for-streamlined-decision-management
63. *google/re2: RE2 is a fast, safe, thread-friendly alternative to ...*. https://github.com/google/re2
64. *Google's RE2 Regular Expression Engine RegexBuddy*. https://www.regexbuddy.com/re2.html
65. *Top Business Rules Engine Solutions for Real-Time Decision ...*. https://community.ibm.com/community/user/blogs/jacobo-weizenblut/2025/10/15/top-business-rules-engine-solutions-for-real-time
66. *Clinical Decision Support Software - Guidance for Industry ...*. https://www.fda.gov/media/109618/download
67. *HTI-1 Decision Support Interventions (DSI) Fact Sheet: Health ...*. https://www.healthit.gov/wp-content/uploads/2023/12/HTI-1_DSI_fact-sheet_508.pdf
68. *Clinical Decision Support Software: FDA Guidance ... Complife Group https://www.complifegroup.com › clinical-...*. https://www.complifegroup.com/2026/01/26/clinical-decision-support-software-fda
69. *Requirements for Decision Support Interventions and ...*. https://healthit.gov/wp-content/uploads/2024/01/DSI_HTI1-Final-Rule-Presentation_508.pdf
70. *Clinical Decision Support Software - Guidance U.S. Food and Drug Administration (.gov) https://www.fda.gov › search-fda-guidance-documents*. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software
71. *A Systematic Study of Position Bias in LLM-as-a-Judge*. http://arxiv.org/html/2406.07791v9
72. *LLM-as-a-Judge vs. Human Evaluation: The 2026 Decision ...*. http://koji.so/docs/llm-as-a-judge-vs-human-evaluation
73. *A Statistical Method to Measure Self-Bias in LLM-as-a-Judge*. http://arxiv.org/html/2508.06709v1
74. *Self-Preference Bias in LLM-as-a-Judge*. http://openreview.net/forum?id=tLZZZIgPJX&noteId=9liCb68Q4q
75. *Evaluating Scoring Bias in LLM-as-a-Judge*. http://arxiv.org/html/2506.22316v1
76. *HackerRank Blog | Insights on Tech Skills, Hiring, and AI*. https://www.hackerrank.com/blog
77. *hackerrank-orchestrate-august26/AGENTS.md at main ... - GitHub*. http://github.com/interviewstreet/hackerrank-orchestrate-august26/blob/main/AGENTS.md
78. *HackerRank Orchestrate | 24-Hour Hackathon*. https://www.hackerrank.com/hackerrank-orchestrate-june26
79. *HackerRank Orchestrate | 24-Hour Hackathon*. https://www.hackerrank.com/hackerrank-orchestrate-may26
80. *hackerrank-orchestrate/hackerrank-orchestrate-june/README.md ...*. http://github.com/swayam-mishra/hackerrank-orchestrate/blob/main/hackerrank-orchestrate-june/README.md
81. *Testing robustness against unforeseen adversaries*. http://openai.com/index/testing-robustness
82. *A Systematic Evaluation of Prompt Injection and Jailbreak ...*. http://arxiv.org/html/2505.04806v1
83. *Adversarial Attack-Defense Co-Evolution for LLM Safety ...*. https://arxiv.org/abs/2511.19218
84. [[2505.01177] LLM Security: Vulnerabilities, Attacks, Defenses ...](https://arxiv.org/abs/2505.01177)
85. *LLM Security: Vulnerabilities, Attacks, Defenses, and ...*. https://arxiv.org/html/2505.01177v1
86. *Dun & Bradstreet Austria - curia*. https://curia.europa.eu/juris/document/document.jsf?docid=295841&doclang=en
87. *CJEU - C‑203/22 - Dun and Bradstreet Austria - GDPRhub*. https://gdprhub.eu/index.php?title=CJEU_-_C%E2%80%91203%2F22_-_Dun_and_Bradstreet_Austria
88. *AI Act Service Desk - Article 12: Record-keeping - European Union*. https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-12
89. *Article 12: Record-Keeping | EU Artificial Intelligence Act*. https://artificialintelligenceact.eu/article/12
90. *CK v Dun & Bradstreet Austria (C-203/22) – the case that ends the ...*. https://digi-con.org/ck-v-dun-bradstreet-austria-c-203-22-the-case-that-ends-the-gdpr-right-to-explanation-debate
91. *hackerrank-orchestrate-august26/AGENTS.md at main · interviewstreet/hackerrank-orchestrate-august26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26/blob/main/AGENTS.md
92. *Regex Engine Matching Speed Benchmark*. https://openresty.org/misc/re/bench
93. *Deterministic AI Orchestration: A Platform Architecture for ...*. https://www.praetorian.com/blog/deterministic-ai-orchestration-a-platform-architecture-for-autonomous-development
94. *Ryan Goldberg - Designing AI Orchestration*. http://linkedin.com/in/ryan-goldberg-4738338a
95. *Deterministic vs. probabilistic models: Guide for data teams*. https://www.rudderstack.com/blog/deterministic-vs-probabilistic
96. *AI Agent Orchestration Patterns - Azure Architecture Center*. https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/ai-agent-design-patterns
97. *LLM Speed & Latency Comparison — Tokens/sec & Response ...*. https://benchlm.ai/llm-speed
98. [5 LLM APIs Tested for Latency: Real Data [2026]](https://www.kunalganglani.com/blog/llm-api-latency-benchmarks-2026)
99. *Benchmarking LLM Inference Backends*. http://bentoml.com/blog/benchmarking-llm-inference-backends
100. *Artificial Analysis: Compare Inference by Speed*. http://gmicloud.ai/en/blog/artificial-analysis-inference-comparison
101. *Key metrics for LLM inference*. http://handbook.modular.com/llm-inference-basics/llm-inference-metrics
102. *Oversight Board | Improving how Meta treats people and ...*. https://www.oversightboard.com/
103. *Integrity Reports, Third Quarter 2025 | Transparency Center*. http://transparency.meta.com/reports/integrity-reports-q3-2025
104. *DSA Transparency Report - October 2024*. https://transparency.x.com/dsa-transparency-report.html
105. *Content Moderation in a New Era for AI and Automation*. https://www.oversightboard.com/news/content-moderation-in-a-new-era-for-ai-and-automation
106. *DSA Transparency Database: Home*. https://transparency.dsa.ec.europa.eu/
107. *Verifying your browser | OpenReview*. https://openreview.net/forum?id=mt6545Ok8W
108. *Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge*. https://arxiv.org/html/2406.07791v9
109. *Transparency Center*. https://transparency.meta.com/
110. *Integrity Reports, First Quarter 2025 | Transparency Center*. http://transparency.meta.com/reports/integrity-reports-q1-2025
111. *Community Standards Enforcement Report - Transparency Center*. https://transparency.meta.com/reports/community-standards-enforcement
112. *Community Standards Meta Store https://transparency.meta.com › policies › community-s...*. https://transparency.meta.com/policies/community-standards
113. *Structured Output: JSON Mode, Constrained Decoding*. https://neelmishra.github.io/blog/mlops/llm-inference/structured-output.html
114. *Generating Structured Outputs from Language Models: Benchmark ...*. https://arxiv.org/html/2501.10868v1
115. *Does Temperature 0 Guarantee Deterministic LLM Outputs? - Vincent Schmalbach*. http://vincentschmalbach.com/does-temperature-0-guarantee-deterministic-llm-outputs
116. *Structured Output Generation in LLMs: JSON Schema and ... Medium · Emre Karatas 40+ 个赞 · 1年前*. https://medium.com/%40emrekaratas-ai/structured-output-generation-in-llms-json-schema-and-grammar-based-decoding-6a5c58b698a6
117. *Constrained Decoding: Grammar-Guided Generation for ...*. https://mbrenndoerfer.com/writing/constrained-decoding-structured-llm-output
118. *HackerRank Blog | Insights on Tech Skills, Hiring, and AI*. https://www.hackerrank.com/blog/
119. *HackerRank Orchestrate – June Edition 2026 : r/ambitionarena7*. https://www.reddit.com/r/ambitionarena7/comments/1txoagp/hackerrank_orchestrate_june_edition_2026
120. *GitHub - interviewstreet/hackerrank-orchestrate-june26*. http://github.com/interviewstreet/hackerrank-orchestrate-june26
121. *HackerRank Orchestrate June'26*. http://startupgrantsindia.com/competitions/hackerrank-orchestrate-june26
122. *Orchestrate Leaderboard | HackerRank*. https://www.hackerrank.com/contests/hackerrank-orchestrate-june26/challenges/multi-modal-review/leaderboard
123. *Reducing false positives in bank anti-fraud systems based on rule ...*. https://www.sciencedirect.com/science/article/abs/pii/S016740482200181X
124. *Adversarial Learning in Real-World Fraud Detection: Challenges and Perspectives - arXiv*. http://arxiv.org/html/2307.01390
125. *Reducing False Positives: Rule-Based Systems vs. AI-Driven ...*. https://www.fluxforce.ai/blog/rule-based-systems-vs-ai-for-false-positives
126. *Fraud Detection to Safeguard Financial Services and ...*. https://www.fico.com/blogs/understanding-fraud-detection-safeguard-financial-services-ever-changing-threat-landscape
127. *False positives & fraud prevention tools*. https://www.jpmorgan.com/insights/payments/data-intelligence/cnp-fraud-prevention-combat-chargebacks
128. *Deterministic Output Checks and Validation Rules | Prompt ...*. https://promptz2h.com/chapter_14_llmops_evaluation_and_observability/series_01_building_llm_evaluation_pipelines/deterministic_output_checks
129. *NIST AI Risk Management Framework (AI RMF) Explained Orca Security https://orca.security › resources › blog › nis...*. https://orca.security/resources/blog/nist-ai-risk-management-framework-ai-rmf
130. [[PDF] Artificial Intelligence Risk Management Framework (AI RMF 1.0)](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf)
131. *Deterministic Integrity Gates for LLM-Assisted Clinical Manuscript ...*. https://arxiv.org/html/2606.09500v3
132. *AI Risk Management Framework | NIST National Institute of Standards and Technology (.gov) https://www.nist.gov › itl › ai-risk-...*. https://www.nist.gov/itl/ai-risk-management-framework
133. *Pricing | OpenAI API*. http://developers.openai.com/api/docs/pricing
134. *Understanding GPT-5 mini pricing confusion (total output tokens ...*. https://community.openai.com/t/understanding-gpt-5-mini-pricing-confusion-total-output-tokens-missing-bug/1345700
135. *Input tokens exceed the configured limit of 272000 tokens*. https://community.openai.com/t/huge-gpt-5-documentation-gap-flaw-causing-bugs-input-tokens-exceed-the-configured-limit-of-272-000-tokens/1344734
136. *API Pricing*. https://openai.com/api/pricing
137. *Introducing GPT-4.1 in the API*. https://openai.com/index/gpt-4-1
138. *Post-Mortem: Incident Report (Outage May 8, 2026)*. http://ecso.cloud/read/Post-Mortem%3A-Incident-Report-%28Outage-May-8%2C-2026%29
139. [Postmortem: Feb 20, 2023 [OpenAI] suffered a major [DB] outage - API](https://community.openai.com/t/postmortem-feb-20-2023-openai-suffered-a-major-db-outage/73068)
140. *OpenAI incident report: new telemetry service overwhelms ...*. https://www.reddit.com/r/sre/comments/1hgd5pz/openai_incident_report_new_telemetry_service
141. *A postmortem of our May 7, 2026 outage*. http://coinbase.com/blog/a-postmortem-of-our-may-7-2026-outage
142. *Pricing*. https://developers.openai.com/api/docs/pricing
143. *Integrity Reports, Third Quarter 2025 | Transparency Center*. https://transparency.meta.com/reports/integrity-reports-q3-2025
144. *Integrity Reports, First Quarter 2025 | Transparency Center*. https://transparency.meta.com/reports/integrity-reports-q1-2025
145. *GitHub - interviewstreet/hackerrank-orchestrate-june26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-june26
146. *hackerrank-orchestrate-june26/AGENTS.md at main · interviewstreet/hackerrank-orchestrate-june26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-june26/blob/main/AGENTS.md
147. *hackerrank-orchestrate-june26/README.md at main · interviewstreet/hackerrank-orchestrate-june26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-june26/blob/main/README.md
148. *Adversarial Learning in Real-World Fraud Detection: Challenges and Perspectives*. https://arxiv.org/html/2307.01390
149. *Regular expression Denial of Service - ReDoS | OWASP Foundation*. https://owasp.org/www-community/attacks/Regular_expression_Denial_of_Service_-_ReDoS
150. *QEBA: Query-Efficient Boundary-Based Blackbox Attack*. http://openaccess.thecvf.com/content_CVPR_2020/papers/Li_QEBA_Query-Efficient_Boundary-Based_Blackbox_Attack_CVPR_2020_paper.pdf
151. *HopSkipJumpAttack: A Query-Efficient Decision-Based Attack*. http://arxiv.org/abs/1904.02144
152. *Black-Box Boundary Attack Based on Gradient Optimization*. http://mdpi.com/2079-9292/13/6/1009
153. *Efficient Black-Box Decision-Based Attacks for Structured ...*. http://arxiv.org/html/2509.22850v1
154. *HopSkipJumpAttack: A Query-Efficient Decision-Based Attack*. http://opentrain.ai/papers/hopskipjumpattack-a-query-efficient-decision-based-attack--arxiv-1904.02144
155. *Oversight Board | Improving how Meta treats people and ...*. http://oversightboard.com/
156. *Login | Oversight Board*. http://oversightboardappeals.com/
157. *Board Calls for New Rules on Deceptive AI During Conflicts*. http://oversightboard.com/news/board-calls-for-new-rules-on-deceptive-ai-during-conflicts
158. *Oversight Board*. http://linkedin.com/company/oversightboard
159. *Are LLMs Stifling Political Speech? An Assessment of How AI Models Protect Free Expression | Oversight Board*. https://www.oversightboard.com/news/are-llms-stifling-political-speech-an-assessment-of-how-ai-models-protect-free-expression/
160. *Getting better at Orchestrate - HackerRank Blog*. https://www.hackerrank.com/blog/getting-better-at-orchestrate/
161. [[1907.11932] Is BERT Really Robust? A Strong Baseline for Natural Language Attack on Text Classification and Entailment](https://arxiv.org/abs/1907.11932)
162. [[2004.09984] BERT-ATTACK: Adversarial Attack Against BERT Using BERT](https://arxiv.org/abs/2004.09984)
163. *Testing and Benchmarking | microsoft/RulesEngine | DeepWiki*. https://deepwiki.com/microsoft/RulesEngine/8-testing-and-benchmarking
164. *GitHub - howiefh/expression-engine-benchmark: Test different ...*. https://github.com/howiefh/expression-engine-benchmark
165. *How to improve Drools performance of rule execution*. https://access.redhat.com/solutions/38469
166. *Performance Benchmarks | microsoft/RulesEngine | DeepWiki*. https://deepwiki.com/microsoft/RulesEngine/8.2-performance-benchmarks
167. *GitHub - vprelovac/python-speed: Simple Python Benchmark*. https://github.com/vprelovac/python-speed
168. *AI Model Latency Benchmarks 2026: TTFT & TPS Data*. http://digitalapplied.com/blog/ai-model-latency-benchmarks-2026-ttft-throughput
169. *Artificial Analysis: AI Model & API Providers Analysis*. https://artificialanalysis.ai/
170. *LLM Latency Benchmark by Use Cases in 2026*. http://aimultiple.com/llm-latency-benchmark
171. *Gemini 2.0 Flash (Feb '25) API Provider Benchmarking & ...*. https://artificialanalysis.ai/models/gemini-2-0-flash/providers
172. *json-rules-engine/docs/rules.md at master - GitHub*. https://github.com/CacheControl/json-rules-engine/blob/master/docs/rules.md
173. *microsoft/RulesEngine: A fast and reliable .NET Rules ... GitHub https://github.com › microsoft › RulesEngine*. https://github.com/microsoft/RulesEngine
174. *json-rules-engine - NPM*. https://www.npmjs.com/package/json-rules-engine
175. *Benchmark says SEC's NMS proposal is the 'most ...*. https://www.theblock.co/post/404768/benchmark-sec-nms-proposal-most-consequential-us-crypto-rule-this-year
176. *RulesEngine | A fast and reliable .NET Rules Engine with ... Microsoft Open Source https://microsoft.github.io › RulesEngine*. https://microsoft.github.io/RulesEngine
177. *Elevated API error rates for gpt-5-nano-2025-08-07-4292*. https://status.openai.com/incidents/01K610WSX99YJPB4YAF150M1TG
178. *Anthropic outage: Elevated errors across chatbot, Claude ...*. https://www.cnbc.com/2026/04/15/anthropic-outage-elevated-errors-claude-chatbot-code-api.html
179. *Elevated error rates for GPT 5.5 in Codex*. https://status.openai.com/incidents/01KTW7QY5W9DDYT0ETXX6MPVSY
180. *Anthropic Status. Check if Anthropic is down or having an ...*. https://statusgator.com/services/anthropic
181. *xgboost/doc/prediction.rst at master · dmlc/xgboost · GitHub*. https://github.com/dmlc/xgboost/blob/master/doc/prediction.rst
182. *Prediction - XGBoost Documentation*. https://xgboost.readthedocs.io/en/latest/dev/group__Prediction.html
183. *Benchmark ONNX runtime performance with ...*. https://learn.arm.com/learning-paths/servers-and-cloud-computing/onnx-on-azure/benchmarking
184. *Faster XGBoost, LightGBM, and CatBoost Inference on the CPU*. https://www.intel.com/content/www/us/en/developer/articles/technical/faster-xgboost-light-gbm-catboost-inference-on-cpu.html
185. *onnx_et_al/part1_cpu/03_onnx_xgboost.py at main - GitHub*. https://github.com/srepho/onnx_et_al/blob/main/part1_cpu/03_onnx_xgboost.py
