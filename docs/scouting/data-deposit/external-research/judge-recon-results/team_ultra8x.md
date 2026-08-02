# JUDGE RECON — team (ultra8x pass)

run_id: trun_9df96a28dcd145fdbed26c91a67e02b0

# Inside HackerRank's Orchestrate AI Judge Team

## Executive Summary

- **Direct Engineering Owner**: VERIFIED - HackerRank Engineering Director **Ankur Kakroo** says he leads a "0 to 1 product - AI Interviewer" and an AI Platform that standardizes LLM access and model evaluation. This is the strongest public evidence of operational ownership, but it does not explicitly say he designed Orchestrate's contest judge -> treat Kakroo as the likely engineering lead for the underlying interviewer, not as a confirmed author of every Orchestrate rubric. [99]

- **Executive Sponsor and Public Voice**: VERIFIED - CEO **Vivek Ravisankar** wrote HackerRank's Orchestrate retrospective, described developers as orchestrators of agents, and publicly launched Chakra. He is the clearest executive sponsor and "person who tweets about it" -> use his statements for strategy, not proof of implementation authorship. [11] [120]

- **No Confirmed Single Product Owner**: CORROBORATED - **Darshan Suresh** leads HackerRank product management, while **Vignesh Piramanayagam** says he builds "AI-first solutions" and **Prashansa Verma** owns Test Integrity. No public source ties any of them specifically to Orchestrate's live-defense judge -> do not name a contest product owner without further first-party confirmation. [71] [106] Prashansa Verma on LinkedIn

- **Direct Builder Cluster**: VERIFIED - Public profiles identify **Fabrizio Colasanto** as Staff Product Designer for the AI Team, **Steve Aldrin** as a voice-agent engineer, and **Akarsh Jain** as a builder of HackerRank Community's AI voice-based mock interview -> these are credible product-team members, although none publicly claims to have authored Orchestrate's scoring rubric. [116] [85] Akarsh Jain on LinkedIn

- **Contest Repository Owner**: VERIFIED - **Shloka Shah**, HackerRank Lead Engineer, is the sole contributor returned by the August repository's contributor API and authored its README and AGENTS history -> credit her with the public challenge package, not with the proprietary AI judge. [74] [55]

- **Stack Is Visible Through Hiring**: VERIFIED - Current postings call for LLM evaluation pipelines, RAG, fine-tuning, RLHF, Constitutional AI, preference-based fine-tuning, audio/NLP/vision, Anthropic and OpenAI APIs, MCP, LangChain, CrewAI, Claude Agent SDK, vector databases, Langfuse, and OpenTelemetry -> the stack is broad, but only the Chakra and Evaluation roles are direct judge-team evidence. [51] [52] [54]

- **Judge Design Is Public, Implementation Is Not**: VERIFIED - HackerRank documents autonomous voice/video interviewing, dynamic follow-ups, rubric-based scoring, transcript-backed reports, integrity signals, and human-review rights. UNVERIFIED - no public source proves that Orchestrate, Chakra, Mock Interview, Advanced Evaluation, and AI Fluency use one identical code path -> describe them as a related HackerRank AI evaluation stack, not a confirmed single implementation. [130] [45]

- **CEO X Evidence Is Incomplete**: VERIFIED - Ravisankar's profile exposes a complete visible Chakra post. UNVERIFIED - the body, date, engagement, replies, and follow-ups for the X article titled "Reinventing competitive programming" were not retrievable from X, syndication, public mirrors, or search -> report the title and the access gap, not a reconstructed quote or the prompt's approximate like count. [38] [33]

- **External Scrutiny Is Thin**: CORROBORATED - targeted TechCrunch, VentureBeat, podcast, AMA, and criticism searches found no substantive independent technical review of Chakra or the Orchestrate judge -> rely on first-party evidence while treating fairness, reliability, and model-performance claims as unvalidated externally.

## Attribution Standard: Builder, Owner, or Proximity

**VERIFIED:** Public evidence supports four different kinds of attribution. A person may own the underlying AI Interviewer, design an AI-team experience, build voice-agent components, or maintain a contest repository without necessarily designing Orchestrate's scoring rubric. The strongest direct evidence is Kakroo's statement that he leads the AI Interviewer, followed by product-specific statements from Colasanto, Aldrin, and Jain. [99] [116] [85] Akarsh Jain on LinkedIn

**CORROBORATED:** Ravisankar is the strategic sponsor because he authored the Orchestrate retrospective and launched Chakra publicly. Suresh is an organization-level product leader because he says he leads product managers, engineers, and designers. Neither fact alone proves hands-on rubric authorship. [11] [71]

**INFERRED:** The most defensible team model is therefore: Ravisankar as executive sponsor; Kakroo as direct AI Interviewer engineering owner; Colasanto as AI product-design lead; Aldrin and Jain as voice/mock-interview builders; Suresh and Piramanayagam as broader product leadership; Verma as integrity/evaluation adjacency; and Shah as the August contest-repository maintainer. This is an evidence-based organizational map, not a published HackerRank org chart.

**UNVERIFIED:** No public artifact names one person as "Head of Orchestrate," identifies the authors of the live-interview prompt or rubric, discloses the production model, or establishes that the contest judge invokes the same backend as commercial Chakra. No public info found for a confirmed identity behind the Discord handle **shreesh_dev**.

## Team Table: People Behind the Public Evidence

| Confidence | Person | Public role and link | Background | AI-judge or Orchestrate evidence |
|---|---|---|---|---|
| VERIFIED | Vivek Ravisankar | Co-founder and CEO, [94], [38] | Previously an Amazon software engineer; co-founded Interviewstreet/HackerRank. | Bylined Orchestrate retrospective; public Chakra launch; strongest executive sponsor, not a confirmed implementation author. [11] |
| VERIFIED | Ankur Kakroo | Director of Engineering, [99], [100] | Previously Zeta Suite, Publicis Sapient, and AKS Software. | Says he is "Leading a 0 to 1 product - AI Interviewer" and leads an AI Platform for LLM access and model evaluation. |
| CORROBORATED | Darshan Suresh | Director of Product Management, [71] | Earlier HackerRank Group PM and Solutions Engineer; previously Cisco and Penn State. | Leads HackerRank product managers, engineers, and designers, but no public info found tying him specifically to Orchestrate or Chakra. |
| VERIFIED | Fabrizio Colasanto | Staff Product Designer, AI Team, [116] | Previously Vendr, Wonolo, Lunte Studio, and Mercado Libre. | Says he leads design for HackerRank's AI and Self-serve team; no public claim of rubric authorship. |
| VERIFIED | Steve Aldrin | Software Engineer, [85] | Previously Recruitr AI, where he says he built an AI interviewer that screened 500+ candidates. | Says he is "Building Voice Agents" at HackerRank; strong direct engineering signal. |
| VERIFIED | Akarsh Jain | Software Engineer Intern, LinkedIn | Previously Segwise; BTech education listed on profile. | Says he is shipping a "new AI voice-based mock interview experience with preparation kits" and working on AI-agent features. |
| VERIFIED | Shloka Shah | Lead Engineer, [55], GitHub | Progressed through HackerRank engineering roles from Software Development Engineer to Lead Engineer. | Sole contributor returned by the August repo contributor API; authored README/AGENTS changes. [74] |
| VERIFIED, ADJACENT | Prashansa Verma | Principal Product Manager, LinkedIn | More than nine years at Amazon, including Alexa Generative AI and NLU product roles. | Leads Test Integrity, including LLM-based fraud detection, golden evaluation data, benchmarking, prompt optimization, and model fine-tuning. This is adjacent to judge integrity, not public proof of Orchestrate ownership. |
| VERIFIED, ADJACENT | Vignesh Piramanayagam | Principal Product Manager, [106] | Previously BrowserStack and Deloitte India. | Says he builds "AI-first solutions for the modern developer workforce"; no named connection to Orchestrate, Chakra, or Advanced Evaluation was found. |
| VERIFIED, LIMITED | Ayan Raha | Machine Learning Engineer, LinkedIn | No public background details found beyond the current title in the retrieved profile. | ML-team proximity only; no public product, model, paper, or judge statement found. |
| UNVERIFIED | Adyasha Mohanty | Senior Software Engineer, [111] | HackerRank engineer since 2022; previously uncopied.art. | A profile search produced a Chakra-related signal, but no sufficiently specific public statement was recovered to attribute judge work. |
| UNVERIFIED | shreesh_dev | Discord handle only | No public info found. | No reliable public mapping to a HackerRank employee, GitHub account, or LinkedIn profile was found. |

**INFERRED:** The compact core supported by direct product language is Kakroo, Colasanto, Aldrin, and Jain. Ravisankar is the sponsor and spokesperson; Shah owns the public contest package. The remaining names should be kept in adjacent or unverified categories unless HackerRank publishes a team list.

## Product Leadership and Public Statements

**VERIFIED:** Ravisankar's Orchestrate retrospective supplies the clearest strategic rationale: "The role of a developer has become an orchestrator of agents." It says the event is intended to "connect AI-fluent developers with the companies looking to hire them." The same post reports that the first edition drew **12,885 registrations from 48 countries** and publishes the contest's four-part scoring design. [11]

**VERIFIED:** The complete Chakra post visible on Ravisankar's X profile reads: "This is the rebirth of the AI Interviewer. Meet Chakra by HackerRank. The problem with AI Interviewers today: they're glitchy, candidates hate them, and they follow a checklist instead of actually interviewing. Chakra fixes this. [Thread]" X displays "Jan 30" on the retrieved profile, but the extracted page does not expose a year, status URL, complete thread, or engagement totals. [38]

**UNVERIFIED:** The requested X article is publicly indexed only by the title **"Reinventing competitive programming."** Its body, publication date, approximately 114 likes, replies, and follow-ups were not recoverable from the primary X page, X's syndication endpoint, a public rendering mirror, or exact-title searches. No public info found for the full text or replies. [33]

**VERIFIED:** Launch YC identifies Ravisankar by name and describes Chakra as an AI interviewer "trained to evaluate AI-first skills across roles with integrity built-in." The launch copy says it runs structured voice/video screening interviews from an employer's rubric and produces decision-ready reports. [120]

**CORROBORATED:** Official Orchestrate pages and release material name Ravisankar through the retrospective byline, but no other individual product or engineering owner was named in the May, June, or August contest pages reviewed. No public launch post was found that names Kakroo, Colasanto, Aldrin, Jain, or Shah as an Orchestrate judge designer. [44] [10] [9]

## Case Study: Ankur Kakroo's AI Interviewer Platform

**VERIFIED:** Kakroo provides the strongest direct ownership statement. His profile says he leads a "0 to 1 product - AI Interviewer" that uses AI to run first-round technical interviews, give hiring teams deeper insights, and improve candidate experience. It also says he owns a cross-functional company OKR spanning Product, Engineering, Design, and Go-to-Market. [99]

**VERIFIED:** The same profile says his Platform remit includes an **AI Platform** that standardizes access to large language models and evaluates AI models. This links the interviewer to reusable model infrastructure rather than a one-off prompt. Kakroo's earlier work at Zeta Suite and Publicis Sapient adds platform and engineering-management experience, but no public paper on AI interviewing or LLM evaluation was found. [99] [98]

**INFERRED:** The mechanism is organizational as much as technical: a shared LLM platform can centralize model access and evaluation while the AI Interviewer supplies a product surface. That makes Kakroo the best candidate for engineering leadership behind the judge family. The trade-off is attribution: his statement covers the AI Interviewer broadly and does not mention Orchestrate, its four score components, or the live-defense rubric.

**UNVERIFIED:** No public info found showing previous employment by OpenAI, Anthropic, or Google for Kakroo or the directly identified builder cluster. Anthropic and OpenAI appear in HackerRank's **job requirements**, not as documented prior employers of the named team.

## Judge Design, Optimization Targets, and Limits

| Confidence | Component | Publicly documented mechanism | Limitation or safeguard |
|---|---|---|---|
| VERIFIED | Orchestrate live defense | A submission-aware, **30-minute voice-based technical interview** that probes architecture, decisions, trade-offs, problem framing, failure modes, and code-level detail. [9] | No public model, system prompt, validation set, or judge code found. |
| VERIFIED | Chakra | Autonomous voice/video interview, technical setup checks, dynamic follow-ups based on answers, and an inline editor for technical interviews. [130] | Requires webcam, microphone, screen-sharing permissions, and full-screen mode. |
| VERIFIED | Chakra scoring | Hiring-team rubric defines skills, topics, seniority expectations, and criteria; reports provide transcript-backed rationale, audio timestamps, and 5-point scores. [129] [6] | Chakra supplies signals and recommendations; HackerRank says hiring decisions remain with the employer. |
| VERIFIED | AI Fluency | Reviews IDE activity and conversation history for context quality, critical thinking, and collaboration; distinguishes strategic use from overreliance and assigns A/B/C grades. [29] | Candidates with too little AI interaction may receive no grade. |
| VERIFIED | Code Quality | Uses a time-debt concept: compare the time required to fix a mistake with the time required to write the code; larger repair debt indicates poorer quality. [125] | The public page does not disclose a formula, thresholds, calibration data, or error analysis. |
| VERIFIED | Candidate safeguards | AI may autonomously interview, follow up, score responses, and analyze webcam/integrity signals. Candidates may request human review of decisions substantially assisted by AI. [45] | HackerRank's notice says data may be retained until its purpose is satisfied or up to three years after the last interaction. |

**VERIFIED:** Orchestrate's published final-score formula is **10% chat transcript, 30% AI interview, 30% output CSV, and 30% code ZIP**. The live interview itself is scored on technical depth and ownership (40%), problem understanding and judgment (25%), communication clarity (20%), and honesty and self-awareness (15%). [11]

**CORROBORATED:** Chakra and the Orchestrate judge share observable design principles: dynamic probing, rubric-based evaluation, evidence-backed reporting, and integrity controls. The commercial product's documented purpose is consistent assessment at scale, while Orchestrate uses the interview to test ownership and expose weak understanding that artifact scoring alone may miss. [129] [11]

**UNVERIFIED:** No public info found for the production foundation model, speech-to-text model, temperature, prompt, retrieval architecture, bias audit, inter-rater reliability, false-positive rate, accessibility evaluation, or independent validation of scoring accuracy. No public evidence proves that Advanced Evaluation, AI Fluency, Community Mock Interview, Chakra, and the Orchestrate judge are a single deployed system rather than related products sharing infrastructure or design patterns.

## Four Live Jobs Reveal the AI Stack

| Confidence | Current posting | Exact evidence and named stack | Relevance to the judge |
|---|---|---|---|
| VERIFIED | [40] | Build "LLM-powered evaluation pipelines," own evaluation methodology, design RAG pipelines, and work with fine-tuning. [51] | Direct evidence for the team measuring skill in an agentic-development setting. |
| VERIFIED | [41] | "Architect and develop Chakra end to end," build RLHF workflows, and use experience with agentic AI, Constitutional AI, or preference-based fine-tuning. [52] | Strongest direct technical evidence for the autonomous interviewer. |
| VERIFIED | [42] | Works across Chakra, Integrity, and Evaluation; asks for Python plus vision, NLP, audio, and RLHF experience. [53] | Shows the interviewer spans multimodal ML, integrity, and evaluation rather than text prompting alone. |
| VERIFIED, ADJACENT | [43] | Build internal AI agents and MCP connectors using Anthropic, OpenAI, LangChain, CrewAI, Claude Agent SDK, RAG, vector databases, Langfuse, and OpenTelemetry. [54] | Valuable company-wide stack evidence, but the remit is internal GTM, Finance, and Product automation, not Chakra. |

**VERIFIED:** The public APIs date the Evaluation and Chakra postings to April 9, 2026; the Senior ML role to May 8; and Applied AI to May 27. The roles were still present on HackerRank's public board during this research. HackerRank job board

**INFERRED:** The technical architecture suggested by the roles is a multimodal interviewer above a shared LLM platform, with separate evaluation, integrity, and observability workstreams. RLHF and preference-based fine-tuning can align interviewer behavior; RAG can ground evaluation; Langfuse and OpenTelemetry can trace production behavior. The postings establish desired capabilities, not that every named technology is already in production.

**UNVERIFIED:** No public job description names the exact production model used for Orchestrate or Chakra. The Applied AI role's Anthropic and OpenAI references do not prove that the live judge uses either provider.

## GitHub Forensics: Shloka Shah Owns the Public Package

**VERIFIED:** The official repository is [48], created on July 2, 2026. Its purpose is a WhatsApp-style message notification router that classifies text, image-derived information, and voice-note data. [133] Current README

**VERIFIED:** GitHub's contributor endpoint returns only **shlokashah**, and fetched commits identify Shloka Shah as author. File-specific history contains four README revisions and two AGENTS revisions, all attributed to her. Representative messages include "feat: add the AGENTS.md & README," "feat: update problem statement," and dataset/timeline updates. [74] [131] [132]

**VERIFIED:** The earliest README called the task **"Priority Inbox"** and included a `warn` action. Later versions renamed it **"Message Notification Router,"** made WhatsApp explicit, removed `warn`, and clarified multimodal routing across text, image posters/screenshots, and voice notes. The earliest and later AGENTS files list compatibility with Claude Code, OpenAI Codex, Gemini CLI, Cursor, Windsurf, Aider, GitHub Copilot, Devin, and other AGENTS-aware tools. [138] [139] [140] [141]

**CORROBORATED:** Public issue records were dominated by participant pull requests, not staff discussions of judge implementation. No public issue, discussion, README revision, or AGENTS revision named the AI-judge team, production model, interview prompt, or evaluation harness. [76]

**VERIFIED:** Related official repositories include hackerrank-orchestrate-may26, hackerrank-orchestrate-june26, and hiring-agent. The last describes itself as an "AI agent to evaluate and score resumes," but it is a resume-scoring project, not evidence of the proprietary Orchestrate interview judge. [145]

**UNVERIFIED:** No public core Chakra or Orchestrate judge implementation, system prompt, model adapter, scoring service, or evaluation harness was found in the `interviewstreet` organization.

## Public Coverage, Talks, Research, and Missing Evidence

**VERIFIED:** HackerRank's official material is substantially richer than independent reporting. The first-party corpus includes the Orchestrate retrospective, Chakra product and candidate pages, Candidate AI Notice, April 2026 release, Advanced Evaluation documentation, Code Quality documentation, and AI Fluency documentation. [11] [129] [124]

**CORROBORATED:** One external article found during the press pass was American Bazaar Online's February 12, 2026 interview, "HackerRank CEO Vivek Ravisankar 'bullish' on India." It provides CEO context but not technical detail about the judge. [96]

**UNVERIFIED:** No public info found for a TechCrunch or VentureBeat technical review of Chakra or Orchestrate. No substantive HackerRank engineering podcast, technical conference talk, or AMA explaining model selection, calibration, fairness testing, failure rates, or acknowledged production incidents was found. Launch YC is useful launch evidence but is not independent technical validation. [120]

**UNVERIFIED:** No public papers on AI interviewing or LLM evaluation were found for Kakroo, Colasanto, Aldrin, Jain, Shah, Raha, or Mohanty. Suresh's public background includes older networking research and a load-balancing patent, but no public AI-interview research was found. No evidence was found that a named team member previously worked at OpenAI, Anthropic, or Google.

## Synthesis

| Entity or cluster | Mechanism | Scope | Trade-off | Evidence base | Time horizon |
|---|---|---|---|---|---|
| Vivek Ravisankar | Strategy, public narrative, product launch | Orchestrate and HackerRank AI direction | Strong visibility, weak implementation attribution | Bylined blog, X profile, YC launch | Company strategy and launch cycle |
| Ankur Kakroo | AI Interviewer ownership plus shared LLM platform | First-round interviewing and model evaluation infrastructure | Strong direct ownership, no Orchestrate-specific statement | Detailed current-role statement | Current 0-to-1 product build |
| Colasanto, Aldrin, Jain | Product design, voice agents, mock-interview implementation | Candidate interaction and Community preparation experience | Direct component evidence, no published rubric ownership | Individual current-role statements | Current product delivery |
| Suresh and Piramanayagam | Broader product leadership | HackerRank platform and AI-first workforce products | Organizational proximity can be mistaken for specific ownership | Current titles and broad remit statements | Portfolio-level product strategy |
| Verma | LLM-driven Test Integrity and evaluation datasets | Fraud, impersonation, and assessment integrity | Highly relevant methods, different product objective | Detailed integrity-role statement | Current adversarial evaluation work |
| Shah | Repository creation and challenge packaging | Public August starter, datasets, README, AGENTS | Strong contest evidence, no proprietary judge evidence | GitHub author and contributor APIs | July-August 2026 release cycle |
| Chakra and Advanced Evaluation docs | Rubric-driven follow-ups, scoring, reports, integrity controls | Commercial interviews and assessment evaluation | Detailed behavior, opaque model and validation | First-party product, support, and legal pages | Current product behavior |

**INFERRED:** The non-obvious division is between the **interview engine** and the **contest package**. Kakroo's team appears to own the former; Shah demonstrably owns the latter. Ravisankar connects them strategically by framing agent orchestration as the next developer skill. This explains why the public contest repository contains extensive task data but no judge code.

**INFERRED:** A second tension separates **capability** from **validation**. HackerRank exposes sophisticated mechanisms - dynamic follow-ups, RLHF hiring requirements, transcript-backed rationales, time-debt scoring, and LLM evaluation pipelines - while withholding the model, calibration data, reliability metrics, and bias audit. The correct recon conclusion is therefore high confidence about organizational roles and product intent, but lower confidence about actual scoring validity.

**CORROBORATED:** The most defensible answer to "who designed the AI judge?" is not a single name. Public evidence points to **Vivek Ravisankar** as sponsor and spokesperson, **Ankur Kakroo** as the direct AI Interviewer engineering owner, **Fabrizio Colasanto** as AI-team design leadership, **Steve Aldrin** and **Akarsh Jain** as voice/mock-interview builders, and **Shloka Shah** as the August contest-package maintainer. Darshan Suresh, Vignesh Piramanayagam, Prashansa Verma, Ayan Raha, and Adyasha Mohanty should remain adjacent or unverified rather than being promoted to confirmed Orchestrate designers.

**UNVERIFIED:** The exact authors of the Orchestrate interview prompt, rubric, and model configuration remain undisclosed. The full "Reinventing competitive programming" X article and replies remain unavailable. The identity of `shreesh_dev` remains no public info found.

## References

1. [Private entity search](parallel://private-entity-search)
2. *HackerRank - Online Coding Tests and Technical Interviews*. http://hackerrank.com/
3. *HackerRank - Online Coding Tests and Technical Interviews*. https://www.support.hackerrank.com/
4. *AI-Powered Mock Interviews | Practice Real Tech Rounds*. https://www.hackerrank.com/mock-interviews
5. *Interviews by AI | AI-powered Interview Preparation*. https://interviewsby.ai/
6. *HackerRank Release April 2026*. https://www.hackerrank.com/release/apr-2026
7. *HackerRank - Online Coding Tests and Technical Interviews*. https://www.hackerrank.com/
8. *hackerrank-orchestrate-august26/AGENTS.md at main ... - GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26/blob/main/AGENTS.md
9. *HackerRank Orchestrate | 24-Hour Hackathon*. https://www.hackerrank.com/hackerrank-orchestrate-august26
10. *HackerRank Orchestrate | 24-Hour Hackathon*. https://www.hackerrank.com/hackerrank-orchestrate-june26
11. *Behind the Scenes of HackerRank Orchestrate*. https://www.hackerrank.com/blog/behind-the-scenes-of-hackerrank-orchestrate
12. *HackerRank · GitHub*. http://github.com/interviewstreet
13. *GitHub - interviewstreet/hackerrank-orchestrate-august26 · GitHub*. http://github.com/interviewstreet/hackerrank-orchestrate-august26/tree/main
14. *HackerRank-Orchestrate-2026/evalutation_criteria.md at main ...*. https://github.com/rahulydv39/HackerRank-Orchestrate-2026/blob/main/evalutation_criteria.md
15. *hackerrank-orchestrate-august26/README.md at main ... - GitHub*. http://github.com/interviewstreet/hackerrank-orchestrate-august26/blob/main/README.md
16. *GitHub - rahulydv39/HackerRank-Orchestrate-2026: Developed a ...*. http://github.com/rahulydv39/HackerRank-Orchestrate-2026
17. *Introduction to Mock Interview*. https://help.hackerrank.com/articles/8988753946-introduction-to-mock-interview
18. *Leveraging AI-Assisted IDEs and Mock Interviews*. https://www.hackerrank.com/writing/2025-hackerrank-technical-assessment-interview-prep-ai-assisted-ides-mock-interviews
19. *Press, Author at HackerRank Blog*. https://www.hackerrank.com/blog/author/press
20. *HackerRank News and Press Releases*. http://prnewswire.com/news/hackerrank
21. *HackerRank | Company Overview & News*. https://www.forbes.com/companies/hackerrank
22. *HackerRank Blog | Insights on Tech Skills, Hiring, and AI*. https://www.hackerrank.com/blog
23. *The AI interview tool that got me through HackerRank ...*. https://www.reddit.com/r/InterviewCoderPro/comments/1t003kw/the_ai_interview_tool_that_got_me_through
24. *Jobs at HackerRank Careers*. http://job-boards.greenhouse.io/hackerrank
25. *Job Application for Machine Learning Engineer, Evaluation ...*. http://job-boards.greenhouse.io/hackerrank/jobs/7793413
26. *HackerRank Careers*. https://www.hackerrank.com/careers/home
27. *Job Application for AI Data Operations Manager at HackerRank Careers*. http://job-boards.greenhouse.io/hackerrank/jobs/7959598
28. *Structured Data Results (2 entities)*. http://linkedin.com/in/grvniyal
29. *AI Fluency Evaluation*. https://support.hackerrank.com/articles/1773201418-ai-usage-summary
30. *Candidate AI Notice | HackerRank*. http://hackerrank.com/about-us/ai-notice
31. *LLM Engineer Interview Questions: RAG, Prompting, and Evaluation*. https://huru.ai/llm-engineer-interview-questions-rag-prompting-evaluation
32. *The AI Engineer Interview Playbook - DEV Community*. https://dev.to/truongpx396/the-ai-engineer-interview-playbook-45pb
33. *Reinventing competitive programming X https://x.com › @rvivek*. https://x.com/rvivek/article/2058750639556173918
34. *HackerRank*. https://x.com/hackerrank/status/2019421551419121830
35. *Ten years of Competitive Programming*. https://codeforces.com/blog/entry/107465
36. *HackerRank (@hackerrank) / Posts / X*. https://x.com/hackerrank
37. *HackerRank*. https://x.com/hackerrank/status/1925573669667185144
38. *rvivek (@rvivek) / X*. https://x.com/rvivek
39. *Vivek Ravisankar - HackerRank | LinkedIn*. https://www.linkedin.com/in/vivekravisankar/
40. *Job Application for Machine Learning Engineer, Evaluation at HackerRank Careers*. https://job-boards.greenhouse.io/hackerrank/jobs/7793413
41. *Job Application for Machine Learning Engineer, Chakra at HackerRank Careers*. https://job-boards.greenhouse.io/hackerrank/jobs/7793417
42. *Job Application for Senior Machine Learning Engineer  at HackerRank Careers*. https://job-boards.greenhouse.io/hackerrank/jobs/7907962
43. *Job Application for Applied AI Engineer  at HackerRank Careers*. https://job-boards.greenhouse.io/hackerrank/jobs/7959585
44. *HackerRank Orchestrate | 24-Hour Hackathon*. https://www.hackerrank.com/hackerrank-orchestrate-may26
45. *Candidate AI Notice | HackerRank*. https://www.hackerrank.com/about-us/ai-notice
46. *Issues · interviewstreet/hackerrank-orchestrate-august26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26/issues
47. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits
48. *GitHub - interviewstreet/hackerrank-orchestrate-august26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26
49. *Commits · interviewstreet/hackerrank-orchestrate-august26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26/commits/main/
50. *Contributors to interviewstreet/hackerrank-orchestrate-august26 · GitHub*. https://github.com/interviewstreet/hackerrank-orchestrate-august26/graphs/contributors
51. *Fetched web page*. https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7793413?content=true
52. *Fetched web page*. https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7793417?content=true
53. *Fetched web page*. https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7907962?content=true
54. *Fetched web page*. https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7959585?content=true
55. *Shloka Shah - Lead Engineer at HackerRank | Blogger*. https://in.linkedin.com/in/shloka-shah-98625015a
56. *hackerrank-orchestrate-august26/dataset at main ... - GitHub*. http://github.com/interviewstreet/hackerrank-orchestrate-august26/tree/main/dataset
57. *Evaluation & Insights Machine Learning Engineer - Jobs*. https://jobs.apple.com/en-us/details/200649810-3337/evaluation-insights-machine-learning-engineer
58. *HackerRank assessment for HackerRank Company for ML ...*. https://www.reddit.com/r/leetcode/comments/1t5lrgj/hackerrank_assessment_for_hackerrank_company_for
59. *Why Every Company Suddenly Wants AI Engineers*. https://www.hackerrank.com/blog/ai-engineers
60. *Chakra: AI interviewer that finally works*. http://ycombinator.com/launches/PQb-chakra-ai-interviewer-that-finally-works
61. *The HackerRank Interview Preparation Kit*. https://www.hackerrank.com/interview/interview-preparation-kit
62. *hackerrank-problem-solutions*. https://github.com/topics/hackerrank-problem-solutions
63. *hackerrank solutions for java | hackerrank video tutorial*. https://github.com/Java-aid/Hackerrank-Solutions
64. *HackerRank Coding Interviews - Code Live With Candidates*. https://www.hackerrank.com/products/interview
65. *hackerrank-certification*. https://github.com/topics/hackerrank-certification
66. *Vivek Ravisankar*. http://www.rvivek.com/
67. *Competitive Intelligence AI Agent — Auto Monitor Competitors*. https://marketplace.relevanceai.com/agents/competitive-intelligence-ai-agent
68. *Vivek Ravisankar, Author at HackerRank Blog*. https://www.hackerrank.com/blog/author/vivek
69. *Breaking Down HackerRank's Survey of 40,000 Developers with ...*. https://www.ycombinator.com/blog/breaking-down-hackerranks-survey-of-40000-developers-with-vivek-ravisankar
70. *Darshan S - LinkedIn, Twitter*. http://me.sh/profile/darshan-s
71. *Darshan Suresh - Director of Product Management ...*. https://www.linkedin.com/in/darshan-suresh
72. *HackerRank Orchestrate | 24-Hour Hackathon*. http://hackerrank.com/hackerrank-orchestrate-may26
73. *HackerRank*. https://www.linkedin.com/company/hackerrank
74. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/contributors
75. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits?per_page=100
76. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/issues?state=all&per_page=100
77. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/pulls?state=all&per_page=100
78. *Darshan Patel - NGTD*. https://in.linkedin.com/in/darshan-patel-02b5a133a
79. *Darshan Patel | Experienced Software Developer & Senior ...*. https://darsh9292.github.io/
80. *Akarsh Mohan Sahay - All things Product, Growth & SaaS*. https://in.linkedin.com/in/akarsh7
81. *Akarsh akarsh1995*. https://github.com/akarsh1995
82. *Akarsh Seggemu akarsh*. https://github.com/akarsh
83. *Akarsh Sharma - Founders' Office at Ethera | Ex- Uber*. https://in.linkedin.com/in/akarsh29
84. *Akarsh Hegde Akarshhegde99*. https://github.com/Akarshhegde99
85. *Steve Aldrin - Hacking around*. https://in.linkedin.com/in/stevealdrin
86. *Aldrin O. - Founder / CIO at C-POLAR Technologies*. https://hk.linkedin.com/in/aldrin-o-71aa7628
87. *Aldrin Clement - Founder & CEO | YCS20 | Ex-Deloitte Digital*. https://www.linkedin.com/in/aldrin-clement
88. *Aldrin - Crunchbase Company Profile & Funding*. https://www.crunchbase.com/organization/aldrin
89. *Prashansa Srivastava - Senior Business Analytics Analyst ... LinkedIn · Prashansa Srivastava 900+ followers*. https://in.linkedin.com/in/prashansa-srivastava-265167141
90. *Prashansa Srivastava - Partner Led Sales for Smart ... LinkedIn · Prashansa Srivastava 1.9K+ followers*. https://in.linkedin.com/in/prashansa-srivastava
91. *Prashansa Thapa - Senior Designer at Little, Brown Books ... LinkedIn · Prashansa Thapa 320+ followers*. https://www.linkedin.com/in/prashansa-thapa
92. *Prashansa Sharma - Actor/ Writer*. https://in.linkedin.com/in/prashansa-sharma-36b70ba3
93. *HackerRank Leaked Their Own AI Rejection System - YouTube*. https://www.youtube.com/watch?v=Nb5XbaB0WTA
94. *Vivek Ravisankar - Skills over pedigree - LinkedIn*. https://www.linkedin.com/in/thervivek
95. *HackerRank AI Day*. https://www.hackerrank.com/resources/ai-day
96. *HackerRank CEO Vivek Ravisankar 'bullish' on India*. http://americanbazaaronline.com/2026/02/12/hackerrank-ceo-vivek-ravisankar-bullish-on-india-475019
97. *HackerRank Engage | Build Your Own Coding Agent*. https://www.hackerrank.com/event/hackerrank-ai-coding-challenge-august-2025
98. *About - Ankur Kakroo*. https://www.ankurkakroo.in/about
99. *Ankur Kakroo - HackerRank | LinkedIn*. https://in.linkedin.com/in/akakro
100. *Ankur Kakroo - Director of Engineering*. https://www.ankurkakroo.in/
101. *GitHub · Change is constant. GitHub keeps you ahead.*. https://github.com/
102. *Ayan Raha - Sr. Data scientist*. https://in.linkedin.com/in/arlsb
103. *Ayan Biswas - Ayar Labs*. https://www.linkedin.com/in/ayan-biswas-873600145
104. *Ayan Kumar Mahato - Software Engineer*. https://in.linkedin.com/in/ayan-kumar-mahato-akm999
105. *Vignesh A - Software & Security Engineer*. https://in.linkedin.com/in/vignesh-a-0x21
106. *Vignesh Piramanayagam - Principal PM @ HackerRank*. https://in.linkedin.com/in/vigneshnayagam
107. *Vignesh P - Digital Product Manager*. https://www.linkedin.com/in/vignesh-p-84432137
108. *Shloka Shah | Engineer & Writer*. https://shlokashah.com/
109. *Shloka Shah - Student at George Washington University ...*. https://www.linkedin.com/in/shlokakekinshah
110. *Shloka Solutions*. https://in.linkedin.com/company/shlokasolutions
111. *Adyasha Mohanty - Engineering @HackerRank*. https://in.linkedin.com/in/adyasha-mohanty
112. *Adyasha Panda - Senior Software Engineer LinkedIn · Adyasha Panda 420+ followers*. https://www.linkedin.com/in/adyashapanda
113. *Adyasha Adishree - IIM Jammu, MBA '26*. https://in.linkedin.com/in/adyasha-adishree
114. *Adyasha Sahu - Product @ Avalara | Ex- Infoedge LinkedIn · Adyasha Sahu 1.2K+ followers*. https://in.linkedin.com/in/adyasha-sahu
115. *ADYASHA MOHANTY*. https://scholar.google.com/citations?hl=en&user=83jl5AwAAAAJ
116. *Fabrizio Colasanto - Staff Product Designer @Hackerrank | MBA ...*. https://ar.linkedin.com/in/fabriziocolasanto
117. *Solve Artificial Intelligence | HackerRank*. https://www.hackerrank.com/domains/ai
118. *Fabrizio Colasanto Email & Phone Number | HackerRank Staff ...*. https://rocketreach.co/fabrizio-colasanto-email_596245978
119. *Designing AI-Integrated Coding Assessments That ... - HackerRank*. https://www.hackerrank.com/writing/designing-ai-integrated-coding-assessments-real-world-work-2025-guide
120. *Launch YC: Chakra: AI interviewer that finally works | Y Combinator*. https://www.ycombinator.com/launches/PQb-chakra-ai-interviewer-that-finally-works
121. *HackerRank*. https://github.com/interviewstreet
122. *HackerRank*. https://www.facebook.com/hackerrank
123. *HackerRank is about to change tech interviewing...*. https://www.youtube.com/watch?v=zChlqErI8M0
124. *Advanced Evaluation - HackerRank*. https://support.hackerrank.com/articles/7098008997-advanced-evaluation
125. *Code Quality Evaluation - HackerRank*. https://support.hackerrank.com/articles/9625818007-code-quality-evaluation
126. *AI Fluency Mock Interview - help.hackerrank.com*. https://help.hackerrank.com/articles/3796809491-ai-fluency-mock-interview
127. *9625818007-code-quality-evaluation.md - GitHub*. https://github.com/RitikaMohan/hackerrank-orchestrate-may26/blob/main/data/hackerrank/screen/test-reports/9625818007-code-quality-evaluation.md
128. *HackerRank's AI Features*. https://support.hackerrank.com/articles/9416207922-hackerrank%27s-ai-features
129. *Chakra | AI Interviewer*. https://www.chakra.sh/
130. *Interview with Chakra - candidatesupport.hackerrank.com*. http://candidatesupport.hackerrank.com/articles/4278399240-interview-with-chakra
131. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits?path=README.md&per_page=100
132. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits?path=AGENTS.md&per_page=100
133. *Fetched web page*. https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26
134. *Fetched web page*. https://api.github.com/orgs/interviewstreet/repos?per_page=100&page=1
135. *Fetched web page*. https://api.github.com/orgs/interviewstreet/repos?per_page=100&page=2
136. *Fetched web page*. https://api.github.com/orgs/interviewstreet/repos?per_page=100&page=3
137. *Fetched web page*. https://cdn.syndication.twimg.com/tweet-result?id=2058750639556173918&lang=en
138. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/80ab7576836dc4efd90adef8aecacddb7fa8bcf5/README.md
139. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/b57f5af1edaf5e28bce3c4c9f654776897bcf4b9/README.md
140. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/80ab7576836dc4efd90adef8aecacddb7fa8bcf5/AGENTS.md
141. *Fetched web page*. https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/3a465d93f146525195b4143b3940cb2fe04f0c5e/AGENTS.md
142. *AI Fluency - Explore AI in your language. - Training*. http://learn.microsoft.com/en-us/training/paths/ai-fluency
143. *Behind the Scenes of HackerRank Orchestrate*. http://hackerrank.com/blog/behind-the-scenes-of-hackerrank-orchestrate
144. *AI-Assisted Interviews - HackerRank*. https://support.hackerrank.com/articles/5821380141-ai-assisted-interviews
145. *Fetched web page*. https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20AI&per_page=100
146. *Fetched web page*. https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20agent&per_page=100
147. *Fetched web page*. https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20evaluation&per_page=100
148. *Fetched web page*. https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20orchestrate&per_page=100



## BASIS (1 fields)

[
 {
  "field": "answer",
  "citations": [
   {
    "title": "Private entity search",
    "url": "parallel://private-entity-search",
    "excerpts": [
     "{'experience_text': 'HackerRank  2024-01-01   Engineering Manager HackerRank Bengaluru, Karnataka, India 2022-02-01 2024-01-01  Lead Engineer HackerRank Bengaluru, Karnataka, India 2020-01-01 2022-02-01  Senior Software Engineer HackerRank Bengaluru, Karnataka, India 2018-04-01 2020-01-01  Software Development Engineer II Freshworks Inc. (formerly Freshdesk) Chennai, Tamil Nadu, India 2015-09-01 2018-04-01 Member of Reports and Analytics team\\n -  Developed complex reporting modules and analytic"
    ]
   },
   {
    "title": "HackerRank - Online Coding Tests and Technical Interviews",
    "url": "http://hackerrank.com/",
    "excerpts": [
     "An AI Mock Interviewer can help you prepare, while our QuickApply agent puts your job search on autopilot. Our Al Tutor helps developers learn as\nAn AI Mock Interviewer can help you prepare, while our QuickApply agent puts your job search on autopilot.\nChoose from a library of thousands of challenges across many roles designed by experts and validated by Industrial Psychologists for fairness.\nHire the next generation developer We help thousands of companies hire and upskill the next generation of developers, and millions of developers to become one. [Start a free trial](https://www.hackerrank.com/get-started/hire-now) [For developers](https://www.hackerrank.com/auth/signup) Airbnb Stripe Linkedin Atlassian IBM Snap Inc.\nOver 26 million developers have joined the HackerRank community to certify their skills, practice interviewing, and discover relevant jobs.\nTake-home assessments that ensure fairness and integrity Identify strong developers by administering a take-home assessment in a secure environment."
    ]
   },
   {
    "title": "HackerRank - Online Coding Tests and Technical Interviews",
    "url": "https://www.support.hackerrank.com/",
    "excerpts": [
     "Review code, fix bugs, build a feature, and see the result, all within an interview setting using pre-set repos or one of your own. Empower developers to showcase their skills, earn certifications, and gain recognition - while helping you strengthen your organization."
    ]
   },
   {
    "title": "AI-Powered Mock Interviews | Practice Real Tech Rounds",
    "url": "https://www.hackerrank.com/mock-interviews",
    "excerpts": [
     "AI-Powered Mock Interviews | Practice Real Tech Rounds\nAce your next tech interview with HackerRank's AI mock interviews. Simulate real coding, system design, and frontend rounds. Get feedback. Improve."
    ]
   },
   {
    "title": "Interviews by AI | AI-powered Interview Preparation",
    "url": "https://interviewsby.ai/",
    "excerpts": [
     "Interviews by AI | AI-powered Interview Preparation\nPractice job interview questions tailored to your job description . Get instant AI feedback and suggestions to improve your answers."
    ]
   },
   {
    "title": "HackerRank Release April 2026",
    "url": "https://www.hackerrank.com/release/apr-2026",
    "excerpts": [
     "HackerRank Release April 2026\nHackerRank's April 2026 release: new tools to assess AI fluency across technical roles and stronger integrity signals for every assessment."
    ]
   },
   {
    "title": "HackerRank - Online Coding Tests and Technical Interviews",
    "url": "https://www.hackerrank.com/",
    "excerpts": [
     "HackerRank - Online Coding Tests and Technical Interviews\nHackerRank is the market-leading coding test and interview solution for hiring developers. Start hiring at the pace of innovation!"
    ]
   },
   {
    "title": "hackerrank-orchestrate-august26/AGENTS.md at main ... - GitHub",
    "url": "https://github.com/interviewstreet/hackerrank-orchestrate-august26/blob/main/AGENTS.md",
    "excerpts": [
     "hackerrank-orchestrate-august26/AGENTS.md at main ... - GitHub\nHackerRank Orchestrate (August 2026) \u2014 Message Notification Router This file is the single source of truth for any AI coding agent working in this repo: Claude Code, OpenAI Codex CLI / Codex Cloud, Gemini CLI, Cursor, Windsurf, opencode, Aider, goose, Factory, RooCode, JetBrains Junie, GitHub Copilot, Devin, or any other AGENTS.md-aware tool. Read this file in full before taking any action"
    ]
   },
   {
    "title": "HackerRank Orchestrate | 24-Hour Hackathon",
    "url": "https://www.hackerrank.com/hackerrank-orchestrate-august26",
    "excerpts": [
     "HackerRank Orchestrate | 24-Hour Hackathon\nHackerRank Orchestrate wasn't a typing-speed contest. It graded four things end-to-end: the agent you built, the tickets it actually handled, the way you directed your coding tools, and a 30-minute live defence in front of an AI judge. That last one mattered."
    ]
   },
   {
    "title": "HackerRank Orchestrate | 24-Hour Hackathon",
    "url": "https://www.hackerrank.com/hackerrank-orchestrate-june26",
    "excerpts": [
     "HackerRank Orchestrate | 24-Hour Hackathon\nResults announced. June 29, 2026. Registration closes. Jun 18, 2026, 7:30 AM PDT. Challenge starts \u2022 24 hours. Jun 18, 2026, 10:30 PM PDT. AI judge interview."
    ]
   },
   {
    "title": "Behind the Scenes of HackerRank Orchestrate",
    "url": "https://www.hackerrank.com/blog/behind-the-scenes-of-hackerrank-orchestrate",
    "excerpts": [
     "Behind the Scenes of HackerRank Orchestrate\nThe first version of Orchestrate was held on May 1, during which we saw 12,885 people register from 48 countries. The registrant pool was skewed towards early-career professionals, which drove the maximum participation."
    ]
   },
   {
    "title": "HackerRank \u00b7 GitHub",
    "url": "http://github.com/interviewstreet",
    "excerpts": [
     "HackerRank \u00b7 GitHub\nhackerrank-orchestrate-august26 Public 66 383 0 8 Updated yesterday hiring-agent Public AI agent to evaluate and score resumes."
    ]
   },
   {
    "title": "GitHub - interviewstreet/hackerrank-orchestrate-august26 \u00b7 GitHub",
    "url": "http://github.com/interviewstreet/hackerrank-orchestrate-august26/tree/main",
    "excerpts": [
     "Starter repository for the HackerRank Orchestrate 24-hour hackathon. Build an AI-powered system for WhatsApp that decides which messages deserve immediate attention, which should wait, and which should be muted.\nepository for the HackerRank Orchestrate 24-hour hackathon</strong>. Build an AI-powered system for WhatsApp that decides which messages deserve immediate attention, which should wait, and which should be muted.\nStarter repository for the HackerRank Orchestrate 24-hour hackathon. Build an AI-powered system for WhatsApp that decides which messages deserve immediate attention, which should wait, and which should be muted."
    ]
   },
   {
    "title": "HackerRank-Orchestrate-2026/evalutation_criteria.md at main ...",
    "url": "https://github.com/rahulydv39/HackerRank-Orchestrate-2026/blob/main/evalutation_criteria.md",
    "excerpts": [
     "HackerRank-Orchestrate-2026/evalutation_criteria.md at main ...\nEvaluation Criteria Your submission for HackerRank Orchestrate is evaluated across these dimensions. Each dimension is scored independently and then combined into your final score. Results will be announced on May 15, 2026."
    ]
   },
   {
    "title": "hackerrank-orchestrate-august26/README.md at main ... - GitHub",
    "url": "http://github.com/interviewstreet/hackerrank-orchestrate-august26/blob/main/README.md",
    "excerpts": [
     "hackerrank-orchestrate-august26/README.md at main ... - GitHub\nContribute to interviewstreet/hackerrank-orchestrate-august26 development by creating an account on GitHub."
    ]
   },
   {
    "title": "GitHub - rahulydv39/HackerRank-Orchestrate-2026: Developed a ...",
    "url": "http://github.com/rahulydv39/HackerRank-Orchestrate-2026",
    "excerpts": [
     "GitHub - rahulydv39/HackerRank-Orchestrate-2026: Developed a ...\nGitHub - rahulydv39/HackerRank-Orchestrate-2026: Developed a supervised RAG pipeline to automate support triage for Visa, Claude & HackerRank.The system utilizes a Worker-Supervisor architecture to prevent LLM hallucinations, ensuring 100% grounded responses. Engineered using Gemini , LangChain, and local ChromaDB embeddings.the HackerRank Orchestrate 2026 Challenge (Top 35% Global Finisher"
    ]
   },
   {
    "title": "Introduction to Mock Interview",
    "url": "https://help.hackerrank.com/articles/8988753946-introduction-to-mock-interview",
    "excerpts": [
     "Introduction to Mock Interview\nApr 22, 2026 \u2014 HackerRank Community offers AI-powered mock interviews that simulate real-world technical job interviews and provide immediate feedback on your performance."
    ]
   },
   {
    "title": "Leveraging AI-Assisted IDEs and Mock Interviews",
    "url": "https://www.hackerrank.com/writing/2025-hackerrank-technical-assessment-interview-prep-ai-assisted-ides-mock-interviews",
    "excerpts": [
     "Leveraging AI-Assisted IDEs and Mock Interviews\nKey 2025 Platform Updates. HackerRank's April 2025 product release includes significant enhancements that candidates should be aware of: \u2022 AI Interviewer"
    ]
   },
   {
    "title": "Press, Author at HackerRank Blog",
    "url": "https://www.hackerrank.com/blog/author/press",
    "excerpts": [
     "Press, Author at HackerRank Blog\nHuffington Post: The Story Behind HackerRank And Its Mission To Help Programmers Across The Globe ... Software engineers are highly sought by almost every company"
    ]
   },
   {
    "title": "HackerRank News and Press Releases",
    "url": "http://prnewswire.com/news/hackerrank",
    "excerpts": [
     "Empowering Future-Ready Teams: HackerRank's AI-Driven Solutions Modernize Tech Talent Strategies Jul 09, 2025, 07:00 ET."
    ]
   },
   {
    "title": "HackerRank | Company Overview & News",
    "url": "https://www.forbes.com/companies/hackerrank",
    "excerpts": [
     "HackerRank | Company Overview & News\n$1 Trillion In AI Revenue 2026 Forbes 30. HackerRank, a fast-growing tech recruiting company has raised $7.5 million from a major Japanese company, Recruit"
    ]
   },
   {
    "title": "HackerRank Blog | Insights on Tech Skills, Hiring, and AI",
    "url": "https://www.hackerrank.com/blog",
    "excerpts": [
     "HackerRank Blog | Insights on Tech Skills, Hiring, and AI\nHackerRank is the market-leading skills-based coding test and interview solution for hiring developers. Adapt your hiring strategy for an AI-powered future."
    ]
   },
   {
    "title": "The AI interview tool that got me through HackerRank ...",
    "url": "https://www.reddit.com/r/InterviewCoderPro/comments/1t003kw/the_ai_interview_tool_that_got_me_through",
    "excerpts": [
     "The AI interview tool that got me through HackerRank ...\nAI-assisted interviews on HackerRank. HackerRank coding interview platform features Top programming languages to learn in 2024 30+ interviews."
    ]
   },
   {
    "title": "Jobs at HackerRank Careers",
    "url": "http://job-boards.greenhouse.io/hackerrank",
    "excerpts": [
     "Applied AI Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7959585) | | [Engineering Manager Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7582707) | | [Engineering Manager - Data Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7601341) | | [Lead Data Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7959595) | | [Machine Learning Engineer, Chakra Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7793417) | | [Machine Learning Engineer, Evaluation Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7793413) | | [Senior Backend Engineer Hybrid in Santa Clara, CA](https://job-boards.greenhouse.io/hackerrank/jobs/7729208) | | [Senior Machine Learning Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7907962) | | [Software Development Engineer in Test II Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7771695) | | [Staff Engineer\nDevRel Engineer II Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/8009429) | | [Senior DevRel Engineer\nForward Deployed Engineer Hybrid in Bengaluru, India](https://job-boards.greenhouse.io/hackerrank/jobs/7461142) | | [Forward Deployed Engineer Hybrid in London, UK](https://job-boards.greenhouse.io/hackerrank/jobs/7921607) | | [Forward Deployed Engineer Hybrid in New York City, NY\nWeb Experience Engineer, Framer Hybrid in New York, NY or Santa Clara, CA\nCurrent openings at Search 30 jobs Engineering | Job | | [Applied AI Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7959585) | | [DevRel Engineer II Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/8009429) | | [Engineering Manager Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7582707) | | [Engineering Manager - Data Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7601341) | | [Lead Data Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7959595) | | [Machine Learning Engineer, Chakra Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7793417) | | [Machine Learning Engineer, Evaluation Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7793413) | | [Senior Backend Engineer Hybrid in Santa Clara, CA](https://job-boards.greenhouse.io/hackerrank/jobs/7729208) | | [Senior DevRel Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7907492) | | [Senior Machine Learning Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7907962) | | [Software Development Engineer in Test II Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7771695) | | [Staff Engineer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/8045786) | ... Go To Market | Job | | [Account Executive - Strategic Remote in San Francisco Bay Area, Los Angeles, San Diego, Seattle](https://job-boards.greenhouse.io/hackerrank/jobs/7567121) | | [Campus Crew Ambassador (Student Program) Remote Globally](https://job-boards.greenhouse.io/hackerrank/jobs/7405039) | | [Customer Account Manager - SMB Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/8050690) | | [Customer Account Manager - Strategic - West New Remote in San Francisco Bay Area, Los Angeles, San Diego, Seattle, New York](https://job-boards.greenhouse.io/hackerrank/jobs/8078029) | | [Forward Deployed Engineer Hybrid in Bengaluru, India](https://job-boards.greenhouse.io/hackerrank/jobs/7461142) | | [Forward Deployed Engineer Hybrid in London, UK](https://job-boards.greenhouse.io/hackerrank/jobs/7921607) | | [Forward Deployed Engineer Hybrid in New York City, NY](https://job-boards.greenhouse.io/hackerrank/jobs/7482137) | ... People Operations | Job | | [Senior Talent Acquisition Partner- GTM Hybrid in Santa Clara, CA](https://job-boards.greenhouse.io/hackerrank/jobs/7527218) | Product | Job | | [AI Data Operations Manager Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7959598) | | [Senior Product Manager Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7988284) | Product Design | Job | | [Senior Product Designer Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/8018143) | | [Web Experience Engineer, Framer\n| [Forward Deployed Engineer Hybrid in London, UK](https://job-boards.greenhouse.io/hackerrank/jobs/7921607) | | [Forward Deployed Engineer Hybrid in New York City, NY](https://job-boards.greenhouse.io/hackerrank/jobs/7482137) | ... People Operations | Job | | [Senior Talent Acquisition Partner- GTM Hybrid in Santa Clara, CA](https://job-boards.greenhouse.io/hackerrank/jobs/7527218) | Product | Job | | [AI Data Operations Manager Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7959598) | | [Senior Product Manager Hybrid in Bangalore, India](https://job-boards.greenhouse.io/hackerrank/jobs/7988284) | Product Design | Job | | [Senior Product Designer"
    ]
   },
   {
    "title": "Job Application for Machine Learning Engineer, Evaluation ...",
    "url": "http://job-boards.greenhouse.io/hackerrank/jobs/7793413",
    "excerpts": [
     "Job Application for Machine Learning Engineer, Evaluation ...\nJob Application for Machine Learning Engineer, Evaluation at HackerRank Careers. Resume/CV* * Website Submit application Powered by Greenhouse"
    ]
   },
   {
    "title": "HackerRank Careers",
    "url": "https://www.hackerrank.com/careers/home",
    "excerpts": [
     "HackerRank Careers\nJoin HackerRank and help shape the future of technical hiring. Explore open roles, grow your career, and work with a global, mission-driven team."
    ]
   },
   {
    "title": "Job Application for AI Data Operations Manager at HackerRank Careers",
    "url": "http://job-boards.greenhouse.io/hackerrank/jobs/7959598",
    "excerpts": [
     "Apply for this job * indicates a required field First Name * Last Name * Preferred First Name Email * Phone Country * Phone * Resume/CV * Attach Attach Google Drive Enter manually Enter manually Accepted file types: pdf, doc, docx, txt, rtf Have you personally built or designed an AI agent or agentic workflow (not just used an AI tool)? * Select..."
    ]
   },
   {
    "title": "Structured Data Results (2 entities)",
    "url": "http://linkedin.com/in/grvniyal",
    "excerpts": [
     "professional profiles: 1 results; public records: 1 results ## Results from professional profiles (1 found) | Name | URL | About | | Gaurav Uniyal | https://www.linkedin.com/in/grvniyal/ | Through 10+ years of experience in Talent Acquisition. AI first approach, Leveraging and\u2026 | Results from public records (1 found) | Name | Company Name | URL | Position | | Gaurav Uniyal | HackerRank | https://linkedin.com/in/grvniyal | {'company_name': 'HackerRank', 'start_date_year': 2025, 'start_date': '2025-03-01', 'f_summary': 'YC |\n{\"awards\":null,\"certifications\":[{\"company_id\":null,\"company_name\":\"LinkedIn\",\"credential_id\":null,\"date\":\"2021-01-01\",\"summary\":null,\"title\":\"Mastering LinkedIn Recruiter Assessment\",\"verify_url\":null},{\"company_id\":null,\"company_name\":\"Artech L.L.C.\",\"credential_id\":null,\"date\":\"2019-03-01\",\"summary\":null,\"title\":\"Certifed Mentor - Mentor Learning Program Artech\",\"verify_url\":null}],\"connections\":7197,\"country\":\"India\",\"courses\":null,\"current_experience\":[{\"company\":\"Zomato\",\"company_domain\":\"zomato.com\",\"company_id\":null,\"end_date\":null,\"is_current\":true,\"locality\":null,\"location_type\":null,\"org_id\":422813,\"start_date\":\"2026-04-01\",\"summary\":\"Nugget is Zomato's B2B AI-native platform \u2014 a no-code customer support solution delivering voice, chat, and email agents for enterprise clients. \\n\\n- Owning full-cycle TA for Nugget's GTM and Engineering functions as the company scales its B2B SaaS product\",\"title\":\"Building Nugget\",\"url\":\"https://www.linkedin.com/company/zomato\",\"yearly_revenue_range\":\"1B-10B\"},{\"company\":\"Recruitment Route\",\"company_domain\":null,\"company_id\":null,\"end_date\":null,\"is_current\":true,\"locality\":null,\"location_type\":null,\"org_id\":78469052,\"start_date\":\"2023-08-01\",\"summary\":\"Recruitment Route is a global community for talent leaders to solve one of the biggest mysteries of the world - Recruitment!\",\"title\":\"Community Builder\",\"url\":\"https://www.linkedin.com/company/recruitment-route\",\"yearly_revenue_range\":\"5M-10M\"},{\"company\":\"The Shape of Work\",\"company_domain\":\"springworks.in\",\"company_id\":null,\"end_date\":null,\"is_current\":true,\"locality\":null,\"location_type\":null,\"org_id\":89829934,\"start_date\":\"2023-08-01\",\"summary\":null,\"title\":\"Community Member\",\"url\":\"https://www.linkedin.com/company/the-shape-of-work\",\"yearly_revenue_range\":\"25M-75M\"}],\"dob\":null,\"education\":[{\"activities\":null,\"degree\":\"Master of Business Administration - MBA\",\"end_date\":null,\"field_of_study\":\"Information Technology & Operations\",\"grade\":null,\"school_name\":\"Subharti University\",\"start_date\":null}],\"experience\":[{\"company\":\"Zomato\",\"company_domain\":\"zomato.com\",\"company_id\":null,\"end_date\":null,\"is_current\":true,\"locality\":null,\"location_type\":null,\"org_id\":422813,\"start_date\":\"2026-04-01\",\"summary\":\"Nugget is Zomato's B2B AI-native platform \u2014 a no-code customer support solution delivering voice, chat, and email agents for enterprise clients. \\n\\n- Owning full-cycle TA for Nugget's GTM and Engineering functions as the company scales its B2B SaaS product\",\"title\":\"Building Nugget\",\"url\":\"https://www.linkedin.com/company/zomato\",\"yearly_revenue_range\":\"1B-10B\"},{\"company\":\"Recruitment Route\",\"company_domain\":null,\"company_id\":null,\"end_date\":null,\"is_current\":true,\"locality\":null,\"location_type\":null,\"org_id\":78469052,\"start_date\":\"2023-08-01\",\"summary\":\"Recruitment Route is a global community for talent leaders to solve one of the biggest mysteries of the world - Recruitment!\",\"title\":\"Community Builder\",\"url\":\"https://www.linkedin.com/company/recruitment-route\",\"yearly_revenue_range\":\"5M-10M\"},{\"company\":\"The Shape of Work\",\"company_domain\":\"springworks.in\",\"company_id\":null,\"end_date\":null,\"is_current\":true,\"locality\":null,\"location_type\":null,\"org_id\":89829934,\"start_date\":\"2023-08-01\",\"summary\":null,\"title\":\"Community Member\",\"url\":\"https://www.linkedin.com/company/the-shape-of-work\",\"yearly_revenue_range\":\"25M-75M\"},{\"company\":\"HackerRank\",\"company_domain\":\"hackerrank.com\",\"company_id\":null,\"end_date\":\"2026-05-01\",\"is_current\":false,\"locality\":\"Bengaluru, Karnataka, India\",\"location_type\":null,\"org_id\":435210,\"start_date\":\"2025-03-01\",\"summary\":\"YC S11 | Global developer skills & AI-powered technical hiring platform\\nPartner directly with executive team (Co-Founder, VPs) to define and execute hiring strategies for business-critical Product, Engineering, Design, and GTM roles across India, US, and UK markets, managing 12\u201315 active requisitions simultaneously across both technical and non-technical functions. \\n\u2022 Led end-to-end GTM hiring across three geographies (India, US, UK) \u2014 sourcing and closing Account Executives (Enterprise & Mid-Market), Customer Account Managers (Mid-Market & Enterprise), and Demand Generation Managers responsible for LinkedIn lead generation, paid media budgets, and new business pipeline for HackerRank's global revenue function. \\n\u2022 Built and managed multi-location GTM talent pipelines \u2014 simultaneously running sourcing campaigns across India, US, and UK markets, navigating distinct compensation bands, talent availability, and stakeholder expectations in each geography. \\n\u2022 Led AI-first transformation of full talent acquisition lifecycle \u2014 embedding Make.com automation, Clay sourcing intelligence, and LLM-based screening agents across sourcing, outreach, and pipeline reporting, accelerating hiring velocity by 40%. \\n\u2022 Designed backward-calculation hiring frameworks translating headcount targets into required funnel volumes, screening throughput, and weekly interview cadences \u2014 enabling data-backed stakeholder alignment and accurate forecasting. \\n\u2022 Built AI-powered hiring analytics dashboards tracking real-time funnel conversion (sourced \u2192 screened \u2192 interviewed \u2192 offered \u2192 accepted), providing hiring managers and leadership with actionable pipeline intelligence. \\n\u2022 Applied advanced prompt engineering to optimise AI-driven candidate evaluation rubrics, personalised outreach campaigns, JD generation, and predictive workforce planning \u2014 reducing manual screening effort by 35%.\",\"title\":\"Senior Talent Partner\",\"url\":\"https://www.linkedin.com/company/hackerrank\",\"yearly_revenue_range\":\"500M-1B\"},{\"company\":\"RDash\",\"company_domain\":\"rdash.ai\",\"company_id\":null,\"end_date\":\"2025-03-01\",\"is_current\":false,\"locality\":\"Gurugram, Haryana, India\",\"location_type\":\"On-site\",\"org_id\":90958626,\"start_date\":\"2023-10-01\",\"summary\":\"YC - W22 | B2B SaaS \\n\\nOwned end-to-end TA strategy for a YC W22 B2B SaaS PropTech startup, partnering with founders (CEO, CFO, CPO) and CTO to align aggressive hiring with Series A scaling objectives across 12\u201315 concurrent open roles spanning technical and non-technical functions. \\n\u2022 Led full GTM function hiring \u2014 sourcing and closing SDRs, Account Executives, Customer Account Managers, Marketing Head, Marketing Specialists, Content Writers, Content Creators, and Video Editors \u2014 building RDash's entire revenue and marketing team from scratch. \\n\u2022 Partnered with Sales and Marketing leadership to define GTM role profiles, competency frameworks, and compensation structures \u2014 ensuring GTM hires were aligned with RDash's B2B SaaS go-to-market motion and growth stage. \\n\u2022 Led leadership and executive hiring as senior IC \u2014 sourcing and closing C-suite, VP, and Director-level Product/Engineering roles pivotal to market expansion, reducing average time-to-hire by 30% (from \u223c45 to \u223c32 days). \\n\u2022 Managed and mentored a team of 5 recruiters, implementing performance KPIs, weekly pipeline reviews, and accountability frameworks that consistently exceeded quarterly hiring targets. \\n\u2022 Implemented Reczee ATS end-to-end \u2014 configuring hiring stages, automated candidate communications, offer workflows, and real-time recruitment dashboards that improved stakeholder visibility and reduced process bottlenecks.\\n\u2022 Executed employer branding strategy including Glassdoor reputation management, Crunchbase profile optimisation, and scalable candidate engagement templates \u2014 strengthening talent attraction in a competitive market.\",\"title\":\"Talent Acquisition Manager\",\"url\":\"https://www.linkedin.com/company/r-dash\",\"yearly_revenue_range\":\"5M-10M\"},{\"company\":\"Quince\",\"company_domain\":\"quince.com\",\"company_id\":null,\"end_date\":\"2023-10-01\",\"is_current\":false,\"locality\":\"Bengaluru, Karnataka, India\",\"location_type\":\"Hybrid\",\"org_id\":18967427,\"start_date\":\"2022-02-01\",\"summary\":\"Joined as part of founding TA team, worked with Co-Founder/CTO and COO (India) to scale Tech talent at Quince. \\n\\n\\n\u2022 Drove high-velocity hiring at scale for a fast-growing Series E, D2C e-commerce brand \u2014 consistently managing 12\u201315 open roles simultaneously, rolling out 5\u201310 offers per week at peak, and scheduling 10+ interviews weekly to maintain a healthy top-of-funnel. \\n\u2022 Collaborated directly with CXO to build teams from 0 to 1, hiring across Engineering, Data Science, Product Management, Information Security, and business functions for US-based operations \u2014 demonstrating cross-geography and cross-functional hiring breadth. \\n\u2022 Configured and automated Lever ATS workflows end-to-end \u2014 implementing offer templates, post-interview candidate surveys, and recruitment analytics that improved funnel conversion visibility and reduced time-in-stage. \\n\u2022 Managed 8 recruitment agencies simultaneously as primary POC across Instahyre, Lever, Hirehunch, and Barraiser platforms; negotiated vendor contracts achieving 25% cost savings while maintaining quality-of-hire standards. \\n\u2022 Led complex strategic hiring including Head of Logistics (US-based search), Engineering Manager Storefront, and InfoSec Lead \u2014 applying targeted market intelligence, compensation benchmarking, and candidate advisory to close niche roles. \\n\u2022 Managed Glassdoor employer brand \u2014 improving ratings by 0.8 points through structured feedback loops, leadership coaching on candidate experience, and proactive review response strategies.\",\"title\":\"Talent Partner - Founding\",\"url\":\"https://www.linkedin.com/company/onequince\",\"yearly_revenue_range\":\"200M-500M\"},{\"company\":\"American Express\",\"company_domain\":\"americanexpress.com\",\"company_id\":null,\"end_date\":\"2022-02-01\",\"is_current\":false,\"locality\":\"Gurugram, Haryana, India\",\"location_type\":null,\"org_id\":1277,\"start_date\":\"2020-06-01\",\"summary\":\"\u2022 Delivered full-cycle recruitment for Information Security, GRC, Engineering, Cybersecurity, and Digital Analytics functions at a Fortune 500 global financial services firm \u2014 managing 12\u201315 concurrent requisitions across mid-to-senior levels. \\n\u2022 Hired extensively for American Express's customer-facing operations \u2014 sourcing and closing Call Centre Executives and Concierge Services professionals at volume, directly parallel to CEG-style Customer Experience Specialist hiring. \\nManaged high-throughput pipelines with fast time-to-fill requirements and shift-readiness criteria. \\n\u2022 Navigated multilingual and diverse candidate requirements for customer operations roles \u2014 sourcing candidates across communication profiles, language competencies, and service aptitude benchmarks to meet AmEx's global service standards. \\n\u2022 Maintained offer acceptance rate of \u223c85% through proactive candidate engagement, compensation benchmarking, and structured pre-close conversations \u2014 consistently meeting the team's quality and velocity SLAs. \\n\u2022 Leveraged Eightfold AI recruiting platform for intelligent candidate matching and pipeline management \u2014 an early adopter of AI-assisted TA tooling at enterprise scale. \\n\u2022 Championed diversity hiring by representing American Express at premier tech diversity events including Grace Hopper Celebration (GHC), SWE, NSBE, Afrotech, and SHPE \u2014 expanding diverse candidate pipelines across technical and operational functions.\",\"title\":\"Talent Acquisition Advisor - Global Talent Acquisition\",\"url\":\"https://www.linkedin.com/company/american-express\",\"yearly_revenue_range\":\"10B-100B\"},{\"company\":\"Artech L.L.C.\",\"company_domain\":\"artech.com\",\"company_id\":null,\"end_date\":\"2020-02-01\",\"is_current\":false,\"locality\":null,\"location_type\":null,\"org_id\":162528,\"start_date\":\"2018-10-01\",\"summary\":\"Projects: Accenture & Boeing\",\"title\":\"Team Lead - Talent Acquisition\",\"url\":\"https://www.linkedin.com/company/artechllc\",\"yearly_revenue_range\":\"1B-10B\"},{\"company\":\"Artech L.L.C.\",\"company_domain\":\"artech.com\",\"company_id\":null,\"end_date\":\"2018-10-01\",\"is_current\":false,\"locality\":null,\"location_type\":null,\"org_id\":162528,\"start_date\":\"2017-10-01\",\"summary\":null,\"title\":\"Senior Talent Acquisition Specialist\",\"url\":\"https://www.linkedin.com/company/artechllc\",\"yearly_revenue_range\":\"1B-10B\"},{\"company\":\"Artech L.L.C.\",\"company_domain\":\"artech.com\",\"company_id\":null,\"end_date\":\"2017-10-01\",\"is_current\":false,\"locality\":null,\"location_type\":null,\"org_id\":162528,\"start_date\":\"2016-10-01\",\"summary\":null,\"title\":\"Technical Recruiter\",\"url\":\"https://www.linkedin.com/company/artechllc\",\"yearly_revenue_range\":\"1B-10B\"},{\"company\":\"Artech L.L.C.\",\"company_domain\":\"artech.com\",\"company_id\":null,\"end_date\":\"2016-10-01\",\"is_current\":false,\"locality\":null,\"location_type\":null,\"org_id\":162528,\"start_date\":\"2015-11-01\",\"summary\":\"- Led end-to-end recruitment for high-volume IT mandates across client accounts, managing full lifecycle from sourcing through onboarding while meeting strict SLAs.\\n\\n- Built proactive talent pools using LinkedIn Recruiter and maintained MIS dashboards tracking pipeline progress and recruitment metrics for executive visibility.\\n\\n- Lead a Team of 4 Recruiter\",\"title\":\"Associate Recruiter\",\"url\":\"https://www.linkedin.com/company/artechllc\",\"yearly_revenue_range\":\"1B-10B\"}],\"first_name\":\"Gaurav\",\"headline\":\"Talent Partner @ Zomato | Talent Acquisition | GTM & Tech Hiring | AI-First Recruiting | SaaS Startups | Gurugram, India\",\"jobs_count\":11,\"languages\":[{\"language\":\"English\",\"proficiency\":\"Full professional proficiency\"}],\"last_name\":\"Uniyal\",\"last_refresh\":\"2026-07-27 21:44:25.662\",\"latest_experience\":{\"company\":\"Zomato\",\"company_domain\":\"zomato.com\",\"company_id\":null,\"end_date\":null,\"is_current\":true,\"locality\":null,\"location_type\":null,\"org_id\":422813,\"start_date\":\"2026-04-01\",\"summary\":\"Nugget is Zomato's B2B AI-native platform \u2014 a no-code customer support solution delivering voice, chat, and email agents for enterprise clients. \\n\\n- Owning full-cycle TA for Nugget's GTM and Engineering functions as the company scales its B2B SaaS product\",\"title\":\"Building Nugget\",\"url\":\"https://www.linkedin.com/company/zomato\",\"yearly_revenue_range\":\"1B-10B\"},\"location_name\":\"Gurugram, Haryana, India\",\"structured_location\":{\"city\":null,\"state\":null,\"country\":\"India\",\"country_iso\":null,\"region\":null},\"name\":\"Gaurav Uniyal\",\"num_followers\":9553,\"org\":\"Zomato\",\"others_named\":null,\"patents\":null,\"people_also_viewed\":null,\"person_id\":null,\"picture_url_copy\":\"https://media.licdn.com/dms/image/v2/D5603AQE89h4eluBSZA/profile-displayphoto-crop_800_800/B56Z3iVoEyH4Ak-/0/1777618817181?e=1786579200&v=beta&t=XcRd4UlqiazocJrRrLuUnB3PawEe7jRgqP_XuSXE5P8\",\"picture_url_orig\":\"https://media.licdn.com/dms/image/v2/D5603AQE89h4eluBSZA/profile-displayphoto-crop_800_800/B56Z3iVoEyH4Ak-/0/1777618817181?e=1786579200&v=beta&t=XcRd4UlqiazocJrRrLuUnB3PawEe7jRgqP_XuSXE5P8\",\"profile_id\":305926624,\"projects\":null,\"publications\":null,\"slug\":\"grvniyal\",\"summary\":\"11 years in Talent Acquisition. YC startups to Fortune 500. \\nI hire GTM teams, scale engineering orgs, and build AI recruiting \\nsystems that actually work.\\nCurrently Talent Partner at Zomato's Nugget \u2014 a B2B AI-native platform \\npowering enterprise customer support via voice, chat, and email agents.\\nPreviously: HackerRank (YC S11) \u00b7 RDash (YC W22) \u00b7 Quince (Series E) \u00b7 \\nAmerican Express (Fortune 500).\\n\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\\nWHAT I HIRE FOR\\n\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\\n\u2192 GTM \u2014 AEs (Enterprise & Mid-Market), CSMs, SDRs, Demand Gen, \\n Pre-Sales, Solutions Engineers\\n\u2192 Tech \u2014 Product, Engineering, Data Science, InfoSec, DevOps, Design\\n\u2192 Ops & Non-Tech \u2014 Call Centre, Concierge, Customer Operations \\n (volume + quality, incl. multilingual profiles)\\n\u2192 Leadership \u2014 C-suite, VP, Director-level searches\\n\u2192 Scale \u2014 15\u201325 concurrent reqs \u00b7 5\u201310 offers/week at peak \u00b7 \\n India \u00b7 US \u00b7 UK simultaneously\\n\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\\nAI & AUTOMATION EDGE\\n\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\\nI don't just use AI tools \u2014 I've built the stack:\\n- Make.com + Clay + LLM agents \u2192 end-to-end sourcing, outreach & \\n pipeline reporting automation\\n- Eightfold AI \u2192 enterprise-scale intelligent candidate matching (AmEx)\\n- Prompt engineering \u2192 JD generation, candidate scoring rubrics, \\n predictive funnel modelling\\n- Real-time dashboards \u2192 sourced \u2192 screened \u2192 offered \u2192 accepted, \\n with backward-calculation hiring plans\\nThis is live, in production, at a company building AI agents \\nfor enterprise customers.\\n\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\\nINDUSTRIES & TOOLS\\n\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\u2500\\nIndustries: B2B SaaS \u00b7 AI \u00b7 Fintech \u00b7 D2C E-commerce \u00b7 \\nStaffing/RPO \u00b7 Fortune 500\\nATS: Greenhouse \u00b7 Lever \u00b7 Eightfold AI \u00b7 Reczee\\nSourcing: LinkedIn Recruiter (Certified) \u00b7 Instahyre \u00b7 \\nHirehunch \u00b7 Barraiser \u00b7 Clay\\nOpen to senior TA / Talent Partner roles at high-growth \\nSaaS or AI companies.\\n grvniyal@gmail.com"
    ]
   },
   {
    "title": "AI Fluency Evaluation",
    "url": "https://support.hackerrank.com/articles/1773201418-ai-usage-summary",
    "excerpts": [
     "AI Fluency Evaluation\nFeb 11, 2026 \u2014 AI Fluency Evaluation. Last updated: February 11, 2026. This feature is part of the AI Add-on. For more information, see Advanced Evaluation."
    ]
   },
   {
    "title": "Candidate AI Notice | HackerRank",
    "url": "http://hackerrank.com/about-us/ai-notice",
    "excerpts": [
     "Conduct autonomous evaluation tasks: AI Features may conduct autonomous interviews, ask follow-up questions, and evaluate your responses using scoring criteria."
    ]
   },
   {
    "title": "LLM Engineer Interview Questions: RAG, Prompting, and Evaluation",
    "url": "https://huru.ai/llm-engineer-interview-questions-rag-prompting-evaluation",
    "excerpts": [
     "LLM Engineer Interview Questions: RAG, Prompting, and Evaluation\nMaster your LLM engineer interview in 2025 with the latest RAG, prompt engineering, and LLM evaluation questions. Expert answers, detailed strategies, and actionable insights to ace your generative AI interview."
    ]
   },
   {
    "title": "The AI Engineer Interview Playbook - DEV Community",
    "url": "https://dev.to/truongpx396/the-ai-engineer-interview-playbook-45pb",
    "excerpts": [
     "The AI Engineer Interview Playbook - DEV Community\n3 days ago \u00b7 Interviews test six things: ML/LLM fundamentals, applied ML, LLM/RAG engineering, coding, AI system design, and behavioral. If you remember"
    ]
   },
   {
    "title": "Reinventing competitive programming X https://x.com \u203a @rvivek",
    "url": "https://x.com/rvivek/article/2058750639556173918",
    "excerpts": [
     "Reinventing competitive programming"
    ]
   },
   {
    "title": "HackerRank",
    "url": "https://x.com/hackerrank/status/2019421551419121830",
    "excerpts": [
     "HackerRank\nHackerRank (@hackerrank). 11 likes. We analyzed 6800+ commits, 28000+ issues, and 235+ features across Claude Code, Codex, and Gemini CLI."
    ]
   },
   {
    "title": "Ten years of Competitive Programming",
    "url": "https://codeforces.com/blog/entry/107465",
    "excerpts": [
     "Ten years of Competitive Programming\nThe story is about a 16-year competitive programmer, who left his family and migrated to another city alone to follow competitive programming. After seven years"
    ]
   },
   {
    "title": "HackerRank (@hackerrank) / Posts / X",
    "url": "https://x.com/hackerrank",
    "excerpts": [
     "HackerRank (@hackerrank) / Posts / X\nReady to test your own AI-building skills? HackerRank Orchestrate returns on June 19. Register now: hackerrank.com/hackerrank-orc"
    ]
   },
   {
    "title": "HackerRank",
    "url": "https://x.com/hackerrank/status/1925573669667185144",
    "excerpts": [
     "HackerRank\nWe're the leading skills authority in software development. We're now using that expertise to help train and evaluate AI models."
    ]
   },
   {
    "title": "rvivek (@rvivek) / X",
    "url": "https://x.com/rvivek",
    "excerpts": []
   },
   {
    "title": "Vivek Ravisankar - HackerRank | LinkedIn",
    "url": "https://www.linkedin.com/in/vivekravisankar/",
    "excerpts": []
   },
   {
    "title": "Job Application for Machine Learning Engineer, Evaluation at HackerRank Careers",
    "url": "https://job-boards.greenhouse.io/hackerrank/jobs/7793413",
    "excerpts": []
   },
   {
    "title": "Job Application for Machine Learning Engineer, Chakra at HackerRank Careers",
    "url": "https://job-boards.greenhouse.io/hackerrank/jobs/7793417",
    "excerpts": []
   },
   {
    "title": "Job Application for Senior Machine Learning Engineer  at HackerRank Careers",
    "url": "https://job-boards.greenhouse.io/hackerrank/jobs/7907962",
    "excerpts": []
   },
   {
    "title": "Job Application for Applied AI Engineer  at HackerRank Careers",
    "url": "https://job-boards.greenhouse.io/hackerrank/jobs/7959585",
    "excerpts": []
   },
   {
    "title": "HackerRank Orchestrate | 24-Hour Hackathon",
    "url": "https://www.hackerrank.com/hackerrank-orchestrate-may26",
    "excerpts": []
   },
   {
    "title": "Candidate AI Notice | HackerRank",
    "url": "https://www.hackerrank.com/about-us/ai-notice",
    "excerpts": []
   },
   {
    "title": "Issues \u00b7 interviewstreet/hackerrank-orchestrate-august26 \u00b7 GitHub",
    "url": "https://github.com/interviewstreet/hackerrank-orchestrate-august26/issues",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits",
    "excerpts": []
   },
   {
    "title": "GitHub - interviewstreet/hackerrank-orchestrate-august26 \u00b7 GitHub",
    "url": "https://github.com/interviewstreet/hackerrank-orchestrate-august26",
    "excerpts": []
   },
   {
    "title": "Commits \u00b7 interviewstreet/hackerrank-orchestrate-august26 \u00b7 GitHub",
    "url": "https://github.com/interviewstreet/hackerrank-orchestrate-august26/commits/main/",
    "excerpts": []
   },
   {
    "title": "Contributors to interviewstreet/hackerrank-orchestrate-august26 \u00b7 GitHub",
    "url": "https://github.com/interviewstreet/hackerrank-orchestrate-august26/graphs/contributors",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7793413?content=true",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7793417?content=true",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7907962?content=true",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://boards-api.greenhouse.io/v1/boards/hackerrank/jobs/7959585?content=true",
    "excerpts": []
   },
   {
    "title": "Shloka Shah - Lead Engineer at HackerRank | Blogger",
    "url": "https://in.linkedin.com/in/shloka-shah-98625015a",
    "excerpts": [
     "Shloka Shah - Lead Engineer at HackerRank | Blogger\nLead Engineer at HackerRank | Blogger | Speaker \u00b7 Experience: HackerRank \u00b7 Education: Bhartiya Vidya Bhavans Sardar Patel Institute of Technology Munshi"
    ]
   },
   {
    "title": "hackerrank-orchestrate-august26/dataset at main ... - GitHub",
    "url": "http://github.com/interviewstreet/hackerrank-orchestrate-august26/tree/main/dataset",
    "excerpts": [
     "hackerrank-orchestrate-august26/dataset at main ... - GitHub\nContribute to interviewstreet/hackerrank-orchestrate-august26 development by creating an account on GitHub."
    ]
   },
   {
    "title": "Evaluation & Insights Machine Learning Engineer - Jobs",
    "url": "https://jobs.apple.com/en-us/details/200649810-3337/evaluation-insights-machine-learning-engineer",
    "excerpts": [
     "Evaluation & Insights Machine Learning Engineer - Jobs\nIn this role, you will analyze AI outputs, develop evaluation frameworks, design qualitative, and translate findings into actionable"
    ]
   },
   {
    "title": "HackerRank assessment for HackerRank Company for ML ...",
    "url": "https://www.reddit.com/r/leetcode/comments/1t5lrgj/hackerrank_assessment_for_hackerrank_company_for",
    "excerpts": [
     "HackerRank assessment for HackerRank Company for ML ...\nI got hacker rank assessment for ML role and it was about 105 minutes and has 2 questions, first question is problem solving and has 15 test"
    ]
   },
   {
    "title": "Why Every Company Suddenly Wants AI Engineers",
    "url": "https://www.hackerrank.com/blog/ai-engineers",
    "excerpts": [
     "Why Every Company Suddenly Wants AI Engineers\nOct 3, 2025 \u2014 Get started with HackerRank. Over 2,500 companies and 40% of developers worldwide use HackerRank to hire tech talent and sharpen their skills."
    ]
   },
   {
    "title": "Chakra: AI interviewer that finally works",
    "url": "http://ycombinator.com/launches/PQb-chakra-ai-interviewer-that-finally-works",
    "excerpts": [
     "Feb 11, 2026 \u2014 Chakra is an AI Interviewer by HackerRank that runs structured, voice/video screening interviews based on your rubric and delivers decision-"
    ]
   },
   {
    "title": "The HackerRank Interview Preparation Kit",
    "url": "https://www.hackerrank.com/interview/interview-preparation-kit",
    "excerpts": [
     "The HackerRank Interview Preparation Kit\nPrepare for you upcoming programming interview with HackerRank's Ultimate Interview Preparation Kit."
    ]
   },
   {
    "title": "hackerrank-problem-solutions",
    "url": "https://github.com/topics/hackerrank-problem-solutions",
    "excerpts": [
     "hackerrank-problem-solutions\nHackerRank solutions for Python, Java, SQL, C, C++, Algorithms, Data Structures. 500+ coding interview solutions, HackerRank problems, system design patterns."
    ]
   },
   {
    "title": "hackerrank solutions for java | hackerrank video tutorial",
    "url": "https://github.com/Java-aid/Hackerrank-Solutions",
    "excerpts": [
     "hackerrank solutions for java | hackerrank video tutorial\nComprehensive collection of efficient HackerRank solutions with video tutorials for 30 Days of Code, Algorithms, Data Structures, and Interview Preparation."
    ]
   },
   {
    "title": "HackerRank Coding Interviews - Code Live With Candidates",
    "url": "https://www.hackerrank.com/products/interview",
    "excerpts": [
     "HackerRank Coding Interviews - Code Live With Candidates\nHackerRank is a great tool for interviewing folks consistently, evaluating code live, and collaborating effectively with candidates during the process."
    ]
   },
   {
    "title": "hackerrank-certification",
    "url": "https://github.com/topics/hackerrank-certification",
    "excerpts": [
     "hackerrank-certification\nA collection of solutions to competitive programming exercises on HackerRank. Contains solved queries for the Hackerrank SQL (Basic) Hackerrank Problem Solving"
    ]
   },
   {
    "title": "Vivek Ravisankar",
    "url": "http://www.rvivek.com/",
    "excerpts": []
   },
   {
    "title": "Competitive Intelligence AI Agent \u2014 Auto Monitor Competitors",
    "url": "https://marketplace.relevanceai.com/agents/competitive-intelligence-ai-agent",
    "excerpts": [
     "Competitive Intelligence AI Agent \u2014 Auto Monitor Competitors\nAn AI agent for competitive intelligence that monitors competitor pricing, features, and positioning. Builds battlecards and surfaces market shifts."
    ]
   },
   {
    "title": "Vivek Ravisankar, Author at HackerRank Blog",
    "url": "https://www.hackerrank.com/blog/author/vivek",
    "excerpts": [
     "Vivek Ravisankar, Author at HackerRank Blog\nThe Best New Tech Talent May Not Be Where You Think: A Guide to Hiring from Universities in 2021 ... By Vivek Ravisankar, CEO and co-founder, HackerRank"
    ]
   },
   {
    "title": "Breaking Down HackerRank's Survey of 40,000 Developers with ...",
    "url": "https://www.ycombinator.com/blog/breaking-down-hackerranks-survey-of-40000-developers-with-vivek-ravisankar",
    "excerpts": [
     "Breaking Down HackerRank's Survey of 40,000 Developers with ...\nMar 29, 2018 \u00b7 Vivek Ravisankar is the CEO and cofounder of HackerRank, which was in the Summer 2011 batch. They surveyed 40,000 developers on things"
    ]
   },
   {
    "title": "Darshan S - LinkedIn, Twitter",
    "url": "http://me.sh/profile/darshan-s",
    "excerpts": [
     "Darshan Suresh is the Director of Product Management at HackerRank, He leads a team of product managers and has over 12 years of experience in the technology"
    ]
   },
   {
    "title": "Darshan Suresh - Director of Product Management ...",
    "url": "https://www.linkedin.com/in/darshan-suresh",
    "excerpts": [
     "Darshan Suresh - Director of Product Management ...\nAs the Director of Product Management at HackerRank, I lead a team of product managers, engineers, and designers to create innovative solutions that help"
    ]
   },
   {
    "title": "HackerRank Orchestrate | 24-Hour Hackathon",
    "url": "http://hackerrank.com/hackerrank-orchestrate-may26",
    "excerpts": [
     "HackerRank Orchestrate is a 24-hour hackathon to design, build, and ship ... Apr 30, 2026, 7:30 AM PDT. Registration Closes. Apr 30, 2026, 10:30 PM PDT.\nHackerRank Orchestrate | 24-Hour Hackathon\nNo prior AI experience required! If you can code, you can build an agent. This challenge is about creative problem-solving and engineering, not ML expertise."
    ]
   },
   {
    "title": "HackerRank",
    "url": "https://www.linkedin.com/company/hackerrank",
    "excerpts": [
     "HackerRank\nHackerRank is a technology hiring platform that is the standard for assessing developer skills for 2500+ companies around the world."
    ]
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/contributors",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits?per_page=100",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/issues?state=all&per_page=100",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/pulls?state=all&per_page=100",
    "excerpts": []
   },
   {
    "title": "Darshan Patel - NGTD",
    "url": "https://in.linkedin.com/in/darshan-patel-02b5a133a",
    "excerpts": [
     "Darshan Patel - NGTD\nExperience: NGTD \u00b7 Location: 500009. View Darshan Patel's profile on LinkedIn, a professional community of 1 billion members."
    ]
   },
   {
    "title": "Darshan Patel | Experienced Software Developer & Senior ...",
    "url": "https://darsh9292.github.io/",
    "excerpts": [
     "Darshan Patel | Experienced Software Developer & Senior ...\nI am <b>Darshan Patel</b>, an experienced Software Developer. Write to me at darshanpatel47@gmail.com 12.5+ years of experience of designing large scale"
    ]
   },
   {
    "title": "Akarsh Mohan Sahay - All things Product, Growth & SaaS",
    "url": "https://in.linkedin.com/in/akarsh7",
    "excerpts": [
     "Akarsh Mohan Sahay - All things Product, Growth & SaaS\nI'm a Product Manager passionate about building, scaling, and leading innovative SaaS products and 0\u21921 startups. With hands-on experience at high-growth"
    ]
   },
   {
    "title": "Akarsh akarsh1995",
    "url": "https://github.com/akarsh1995",
    "excerpts": [
     "Akarsh akarsh1995\nSoftware Engineer @ DEFX | \u2764 Rust . akarsh1995 has 51 repositories available. Follow their code on GitHub."
    ]
   },
   {
    "title": "Akarsh Seggemu akarsh",
    "url": "https://github.com/akarsh",
    "excerpts": [
     "Akarsh Seggemu akarsh\nHi , I'm Akarsh Seggemu. Sponsor. Leading teams in commercial software engineering with a strong commitment to open source innovation."
    ]
   },
   {
    "title": "Akarsh Sharma - Founders' Office at Ethera | Ex- Uber",
    "url": "https://in.linkedin.com/in/akarsh29",
    "excerpts": [
     "Akarsh Sharma - Founders' Office at Ethera | Ex- Uber\nWith over 4 years of experience in strategy, technology, product and business operations, I have worked with cross-functional teams and global stakeholders"
    ]
   },
   {
    "title": "Akarsh Hegde Akarshhegde99",
    "url": "https://github.com/Akarshhegde99",
    "excerpts": [
     "Akarsh Hegde Akarshhegde99\nCurrently focusing on Backend Development using Spring Boot \u00b7 \u2615 Learning to build scalable REST APIs & microservices \u00b7 Exploring AI + Backend integration \u00b7"
    ]
   },
   {
    "title": "Steve Aldrin - Hacking around",
    "url": "https://in.linkedin.com/in/stevealdrin",
    "excerpts": [
     "Steve Aldrin - Hacking around\n500+ connections on LinkedIn. Built an AI Interviewer, Screened 500+ candidates, onboarded companies from US, India and Canada. Co-Founder Recruitr AI"
    ]
   },
   {
    "title": "Aldrin O. - Founder / CIO at C-POLAR Technologies",
    "url": "https://hk.linkedin.com/in/aldrin-o-71aa7628",
    "excerpts": [
     "Aldrin O. - Founder / CIO at C-POLAR Technologies\nExperience \u00b7 Founder and Chief Innovation Officer. C-POLAR Technologies Inc. Feb 2020 - Present 6 years 6 months \u00b7 Founder. Print-Easy \u00b7 Assistant Consultant."
    ]
   },
   {
    "title": "Aldrin Clement - Founder & CEO | YCS20 | Ex-Deloitte Digital",
    "url": "https://www.linkedin.com/in/aldrin-clement",
    "excerpts": [
     "Aldrin Clement - Founder & CEO | YCS20 | Ex-Deloitte Digital\nFounder & CEO | YCS20 | Ex-Deloitte Digital \u00b7 Currently building financial tools to help international founders start and grow an online business."
    ]
   },
   {
    "title": "Aldrin - Crunchbase Company Profile & Funding",
    "url": "https://www.crunchbase.com/organization/aldrin",
    "excerpts": [
     "Aldrin - Crunchbase Company Profile & Funding\nAldrin develops powerful tools and an ultimate crypto trading platform that helps all levels of traders succeed."
    ]
   },
   {
    "title": "Prashansa Srivastava - Senior Business Analytics Analyst ... LinkedIn\u00a0\u00b7\u00a0Prashansa Srivastava 900+ followers",
    "url": "https://in.linkedin.com/in/prashansa-srivastava-265167141",
    "excerpts": []
   },
   {
    "title": "Prashansa Srivastava - Partner Led Sales for Smart ... LinkedIn\u00a0\u00b7\u00a0Prashansa Srivastava 1.9K+ followers",
    "url": "https://in.linkedin.com/in/prashansa-srivastava",
    "excerpts": [
     "Prashansa Srivastava - Partner Led Sales for Smart"
    ]
   },
   {
    "title": "Prashansa Thapa - Senior Designer at Little, Brown Books ... LinkedIn\u00a0\u00b7\u00a0Prashansa Thapa 320+ followers",
    "url": "https://www.linkedin.com/in/prashansa-thapa",
    "excerpts": []
   },
   {
    "title": "Prashansa Sharma - Actor/ Writer",
    "url": "https://in.linkedin.com/in/prashansa-sharma-36b70ba3",
    "excerpts": [
     "Prashansa Sharma - Actor/ Writer\nActor/ Writer \u00b7 Education: The Prague Film School, Prague, Czech Republic \u00b7 Location: Mumbai \u00b7 271 connections on LinkedIn. View Prashansa Sharma's profile"
    ]
   },
   {
    "title": "HackerRank Leaked Their Own AI Rejection System - YouTube",
    "url": "https://www.youtube.com/watch?v=Nb5XbaB0WTA",
    "excerpts": [
     "HackerRank Leaked Their Own AI Rejection System - YouTube\n9 hours ago \u00b7 Want help with interviews? - https://www.skool.com/raymond/about My LinkedIn - https://www.linkedin.com/in/therealraymondjones/ HackerRank just open-sourced"
    ]
   },
   {
    "title": "Vivek Ravisankar - Skills over pedigree - LinkedIn",
    "url": "https://www.linkedin.com/in/thervivek",
    "excerpts": [
     "Vivek Ravisankar - Skills over pedigree - LinkedIn\nSkills over pedigree \u00b7 Co-founder & CEO of HackerRank. \u00b7 Experience: HackerRank \u00b7 Education: National Institute of Technology, Tiruchirappalli \u00b7 Location:"
    ]
   },
   {
    "title": "HackerRank AI Day",
    "url": "https://www.hackerrank.com/resources/ai-day",
    "excerpts": [
     "HackerRank AI Day\nKeynote by Vivek Ravisankar, HackerRank's Co-founder & CEO. Discover the future of tech with Vivek Ravisankar as he explores AI's role in coding and"
    ]
   },
   {
    "title": "HackerRank CEO Vivek Ravisankar 'bullish' on India",
    "url": "http://americanbazaaronline.com/2026/02/12/hackerrank-ceo-vivek-ravisankar-bullish-on-india-475019",
    "excerpts": [
     "Feb 12, 2026 \u2014 Vivek Ravisankar is the co-founder and CEO of HackerRank, a technology company focused on technical skills assessment and developer hiring"
    ]
   },
   {
    "title": "HackerRank Engage | Build Your Own Coding Agent",
    "url": "https://www.hackerrank.com/event/hackerrank-ai-coding-challenge-august-2025",
    "excerpts": [
     "HackerRank Engage | Build Your Own Coding Agent\nAug 25, 2025 \u2014 Build your coding agent using your preferred AI tools/IDE or on the HackerRank online IDE. Push your you're just curious about AI, you're"
    ]
   },
   {
    "title": "About - Ankur Kakroo",
    "url": "https://www.ankurkakroo.in/about",
    "excerpts": [
     "About - Ankur Kakroo\nAnkur Kakroo is a Director of Engineering with expertise in platform engineering, product development, and team building. Over a decade of experience building scalable systems and leading high-performing teams."
    ]
   },
   {
    "title": "Ankur Kakroo - HackerRank | LinkedIn",
    "url": "https://in.linkedin.com/in/akakro",
    "excerpts": [
     "Ankur Kakroo - HackerRank | LinkedIn\n\u201cAnkur is one in a million Experience Technology Engineer/Architect. His passion for technology, attention to detail for solutions and drive to achieve perfection for user experiences is"
    ]
   },
   {
    "title": "Ankur Kakroo - Director of Engineering",
    "url": "https://www.ankurkakroo.in/",
    "excerpts": [
     "Ankur Kakroo - Director of Engineering\nDirector of Engineering with expertise in platform engineering, product development, and team building. Building scalable systems and leading high-performing teams."
    ]
   },
   {
    "title": "GitHub \u00b7 Change is constant. GitHub keeps you ahead.",
    "url": "https://github.com/",
    "excerpts": [
     "Whether you\u2019re scaling your development process or just learning how to code, GitHub is where you belong. Join the world\u2019s most widely adopted developer platform to build the technologies that shape what\u2019s next."
    ]
   },
   {
    "title": "Ayan Raha - Sr. Data scientist",
    "url": "https://in.linkedin.com/in/arlsb",
    "excerpts": [
     "Ayan Raha - Sr. Data scientist\nI'm a Machine Learning Scientist with 4+ years of experience solving high-impact problems at scale\u2014ranging from real-time fraud detection to building"
    ]
   },
   {
    "title": "Ayan Biswas - Ayar Labs",
    "url": "https://www.linkedin.com/in/ayan-biswas-873600145",
    "excerpts": [
     "Ayan Biswas - Ayar Labs\nExperience: Ayar Labs \u00b7 Education: UC Berkeley Electrical Engineering & Computer Sciences (EECS) \u00b7 Location: Santa Clara \u00b7 372 connections on LinkedIn. View"
    ]
   },
   {
    "title": "Ayan Kumar Mahato - Software Engineer",
    "url": "https://in.linkedin.com/in/ayan-kumar-mahato-akm999",
    "excerpts": [
     "Ayan Kumar Mahato - Software Engineer\nI have contributed to impactful projects at organizations including Mica AI, Epam Systems, Heptre Techworks, and Tata Steel, where I worked on intelligent"
    ]
   },
   {
    "title": "Vignesh A - Software & Security Engineer",
    "url": "https://in.linkedin.com/in/vignesh-a-0x21",
    "excerpts": [
     "Vignesh A - Software & Security Engineer\nI specialize in Linux, DevOps, AI-powered automations, and cybersecurity constantly blending code and infrastructure to build smarter, safer systems. My journey"
    ]
   },
   {
    "title": "Vignesh Piramanayagam - Principal PM @ HackerRank",
    "url": "https://in.linkedin.com/in/vigneshnayagam",
    "excerpts": [
     "Vignesh Piramanayagam - Principal PM @ HackerRank\nI'm a Product Manager with 7+ years of experience spanning product management, go to market, strategy and software dev. I have a deep passion for developer"
    ]
   },
   {
    "title": "Vignesh P - Digital Product Manager",
    "url": "https://www.linkedin.com/in/vignesh-p-84432137",
    "excerpts": [
     "Vignesh P - Digital Product Manager\nMy main areas of focus includes Business & Systems Analysis, Consulting & Product Management. Driven professional with the ability to deliver complex"
    ]
   },
   {
    "title": "Shloka Shah | Engineer & Writer",
    "url": "https://shlokashah.com/",
    "excerpts": [
     "Shloka Shah | Engineer & Writer\nI work at the intersection of engineering depth, human behavior, and system design - through reflection and storytelling. I build and scale AI-powered backend"
    ]
   },
   {
    "title": "Shloka Shah - Student at George Washington University ...",
    "url": "https://www.linkedin.com/in/shlokakekinshah",
    "excerpts": [
     "Shloka Shah - Student at George Washington University ...\nI'm a Junior at The George Washington University, majoring in International Business with a concentration in finance. experience in wealth management,"
    ]
   },
   {
    "title": "Shloka Solutions",
    "url": "https://in.linkedin.com/company/shlokasolutions",
    "excerpts": [
     "Shloka Solutions\nAs a digital marketing and software development powerhouse, we deliver technology and strategies that guarantee real ROI. Our mission? To elevate your business"
    ]
   },
   {
    "title": "Adyasha Mohanty - Engineering @HackerRank",
    "url": "https://in.linkedin.com/in/adyasha-mohanty",
    "excerpts": [
     "Adyasha Mohanty - Engineering @HackerRank\nHey, I'm Adyasha Mohanty, a self-taught developer extraordinaire from India. I love creating everything from scratch, from building beautiful user interfaces to"
    ]
   },
   {
    "title": "Adyasha Panda - Senior Software Engineer LinkedIn\u00a0\u00b7\u00a0Adyasha Panda 420+ followers",
    "url": "https://www.linkedin.com/in/adyashapanda",
    "excerpts": []
   },
   {
    "title": "Adyasha Adishree - IIM Jammu, MBA '26",
    "url": "https://in.linkedin.com/in/adyasha-adishree",
    "excerpts": [
     "Adyasha Adishree - IIM Jammu, MBA '26\nPlacement Coordinator | IIM Jammu, A business management student with interest in Marketing and Human Resources. Adaptable and driven Student"
    ]
   },
   {
    "title": "Adyasha Sahu - Product @ Avalara | Ex- Infoedge LinkedIn\u00a0\u00b7\u00a0Adyasha Sahu 1.2K+ followers",
    "url": "https://in.linkedin.com/in/adyasha-sahu",
    "excerpts": [
     "Adyasha Sahu - Product @ Avalara | Ex- Infoedge"
    ]
   },
   {
    "title": "ADYASHA MOHANTY",
    "url": "https://scholar.google.com/citations?hl=en&user=83jl5AwAAAAJ",
    "excerpts": [
     "ADYASHA MOHANTY\nAssistant Professor, Harvey Mudd College - \u202a\u202aCited by 230\u202c\u202c - \u202aspace robotics\u202c - \u202amachine learning\u202c - \u202aGNSS\u202c - \u202asensor fusion\u202c - \u202aautonomous systems\u202c"
    ]
   },
   {
    "title": "Fabrizio Colasanto - Staff Product Designer @Hackerrank | MBA ...",
    "url": "https://ar.linkedin.com/in/fabriziocolasanto",
    "excerpts": [
     "\u00b7 Experiencia: HackerRank \u00b7 Educaci\u00f3n: Escuela de Negocios de San Andr\u00e9s \u00b7 Ubicaci\u00f3n: Argentina \u00b7 M\u00e1s de 500 contactos en LinkedIn. Mira el perfil de Fabrizio Colasanto en LinkedIn, una red"
    ]
   },
   {
    "title": "Solve Artificial Intelligence | HackerRank",
    "url": "https://www.hackerrank.com/domains/ai",
    "excerpts": [
     "Join over 28 million developers in solving code challenges on HackerRank, one of the best ways to prepare for programming interviews."
    ]
   },
   {
    "title": "Fabrizio Colasanto Email & Phone Number | HackerRank Staff ...",
    "url": "https://rocketreach.co/fabrizio-colasanto-email_596245978",
    "excerpts": [
     "Fabrizio Colasanto, based in C\u00f3rdoba, AR, is currently a Staff Product Designer at HackerRank. Fabrizio Colasanto brings experience from previous roles at Vendr, Wonolo, Lunte Studio and Mercado Libre."
    ]
   },
   {
    "title": "Designing AI-Integrated Coding Assessments That ... - HackerRank",
    "url": "https://www.hackerrank.com/writing/designing-ai-integrated-coding-assessments-real-world-work-2025-guide",
    "excerpts": [
     "HackerRank's AI features include advanced plagiarism detection, intelligent proctoring tools, and the ability to create assessments that incorporate AI collaboration where appropriate."
    ]
   },
   {
    "title": "Launch YC: Chakra: AI interviewer that finally works | Y Combinator",
    "url": "https://www.ycombinator.com/launches/PQb-chakra-ai-interviewer-that-finally-works",
    "excerpts": []
   },
   {
    "title": "HackerRank",
    "url": "https://github.com/interviewstreet",
    "excerpts": [
     "HackerRank\nChange the world to value skills over pedigree. HackerRank has 159 repositories available. Follow their code on GitHub."
    ]
   },
   {
    "title": "HackerRank",
    "url": "https://www.facebook.com/hackerrank",
    "excerpts": [
     "HackerRank\nHackerRank. 158072 likes \u00b7 8 talking about this. Our mission is to accelerate the world's innovation."
    ]
   },
   {
    "title": "HackerRank is about to change tech interviewing...",
    "url": "https://www.youtube.com/watch?v=zChlqErI8M0",
    "excerpts": [
     "HackerRank is about to change tech interviewing...\nHackerRank's CEO breaks down the job market &middot; Coding Interviews in 2026 &middot; My journey learning C++, part 54: Standard Template Library (STL for"
    ]
   },
   {
    "title": "Advanced Evaluation - HackerRank",
    "url": "https://support.hackerrank.com/articles/7098008997-advanced-evaluation",
    "excerpts": [
     "Advanced Evaluation - HackerRank\nThe following evaluation signals are available: Code Quality: Evaluate how clean, maintainable, and well-structured a candidate\u2019s code is. For more information, see \ud83d\udcc4 Code Quality Evaluation. Optimality: Evaluate how efficient a candidate\u2019s solution is in terms of time and space complexity. For more information, see \ud83d\udcc4 Optimality ."
    ]
   },
   {
    "title": "Code Quality Evaluation - HackerRank",
    "url": "https://support.hackerrank.com/articles/9625818007-code-quality-evaluation",
    "excerpts": [
     "Code Quality Evaluation - HackerRank\nBased on this feedback, the system uses a straightforward method to evaluate code quality. HackerRank uses the time-debt method to create a grading system for code quality. This evaluates how long it takes to fix a mistake compared to how long it took to write the code. If fixing the mistake takes much longer, the code quality is considered poor."
    ]
   },
   {
    "title": "AI Fluency Mock Interview - help.hackerrank.com",
    "url": "https://help.hackerrank.com/articles/3796809491-ai-fluency-mock-interview",
    "excerpts": [
     "AI Fluency Mock Interview - help.hackerrank.com\nLocate the AI Fluency card under the AI-powered Mock Interviews section. Click Take Interview. Click Start Interview. Note: Check the banner to confirm available mock interview attempts. If needed, purchase additional credits. For more information, refer to the \ud83d\udcc4 Purchase Mock Interview Credits."
    ]
   },
   {
    "title": "9625818007-code-quality-evaluation.md - GitHub",
    "url": "https://github.com/RitikaMohan/hackerrank-orchestrate-may26/blob/main/data/hackerrank/screen/test-reports/9625818007-code-quality-evaluation.md",
    "excerpts": [
     "9625818007-code-quality-evaluation.md - GitHub\nHackerRank uses the time-debt method to create a grading system for code quality. This evaluates how long it takes to fix a mistake compared to how long it took to write the code."
    ]
   },
   {
    "title": "HackerRank's AI Features",
    "url": "https://support.hackerrank.com/articles/9416207922-hackerrank%27s-ai-features",
    "excerpts": [
     "HackerRank's AI Features\nMar 11, 2026 \u2014 Provides an AI-assisted IDE featuring chat, agent mode, and inline code completions powered by multiple models, enabling deep insights into how effectively a"
    ]
   },
   {
    "title": "Chakra | AI Interviewer",
    "url": "https://www.chakra.sh/",
    "excerpts": [
     "Chakra | AI Interviewer\nFinally, an AI Interviewer that actually works. Chakra is an AI interviewer from HackerRank that runs interviews like your best interviewers, adapting in real time, probing for depth, flagging suspicious behavior, and delivering evidence-backed reports you can trust."
    ]
   },
   {
    "title": "Interview with Chakra - candidatesupport.hackerrank.com",
    "url": "http://candidatesupport.hackerrank.com/articles/4278399240-interview-with-chakra",
    "excerpts": [
     "Interview with Chakra - candidatesupport.hackerrank.com\nChakra is an AI-powered interviewer that delivers a fully autonomous interview experience for technical and non-technical roles. The interview mirrors the structure and rigor of real-world interviews, providing a fair and consistent experience."
    ]
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits?path=README.md&per_page=100",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26/commits?path=AGENTS.md&per_page=100",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/repos/interviewstreet/hackerrank-orchestrate-august26",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/orgs/interviewstreet/repos?per_page=100&page=1",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/orgs/interviewstreet/repos?per_page=100&page=2",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/orgs/interviewstreet/repos?per_page=100&page=3",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://cdn.syndication.twimg.com/tweet-result?id=2058750639556173918&lang=en",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/80ab7576836dc4efd90adef8aecacddb7fa8bcf5/README.md",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/b57f5af1edaf5e28bce3c4c9f654776897bcf4b9/README.md",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/80ab7576836dc4efd90adef8aecacddb7fa8bcf5/AGENTS.md",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://raw.githubusercontent.com/interviewstreet/hackerrank-orchestrate-august26/3a465d93f146525195b4143b3940cb2fe04f0c5e/AGENTS.md",
    "excerpts": []
   },
   {
    "title": "AI Fluency - Explore AI in your language. - Training",
    "url": "http://learn.microsoft.com/en-us/training/paths/ai-fluency",
    "excerpts": [
     "AI Fluency - Explore AI in your language. - Training\nThis learning path is designed to provide a comprehensive understanding of AI. It includes modules that cover various aspects of AI."
    ]
   },
   {
    "title": "Behind the Scenes of HackerRank Orchestrate",
    "url": "http://hackerrank.com/blog/behind-the-scenes-of-hackerrank-orchestrate",
    "excerpts": [
     "Jun 8, 2026 \u2014 Orchestrate is a 24-hour hackathon in which participants build an AI agent. Participants built a terminal-based support triage agent that\nBehind the Scenes of HackerRank Orchestrate\nJun 8, 2026 \u2014 Orchestrate is a 24-hour hackathon in which participants build an AI agent. Participants built a terminal-based support triage agent that"
    ]
   },
   {
    "title": "AI-Assisted Interviews - HackerRank",
    "url": "https://support.hackerrank.com/articles/5821380141-ai-assisted-interviews",
    "excerpts": [
     "AI-Assisted Interviews - HackerRank\nAI-Assisted Interviews allow interviewers to observe how candidates interact with an AI assistant in real time. This provides deeper insights into the candidate\u2019s coding behavior, technical thinking, and ability to work with AI tools."
    ]
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20AI&per_page=100",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20agent&per_page=100",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20evaluation&per_page=100",
    "excerpts": []
   },
   {
    "title": "Fetched web page",
    "url": "https://api.github.com/search/repositories?q=org%3Ainterviewstreet%20orchestrate&per_page=100",
    "excerpts": []
   }
  ],
  "reasoning": "Assessment notes:\n- The field_answer is a comprehensive, multi-part report aiming to identify and profile the team behind HackerRank's Orchestrate AI judge, including leadership, engineering contributors, public statements, GitHub evidence, and documentation.\n- Completeness hinges on whether all aspects requested by the field description are covered: executive leadership, public statements, engineering team, public statements about the judge, GitHub evidence, job postings stack, confidence labeling, and explicit notes on targets with no public info.\n- The field_answer provides: executive summary, identified individuals with roles and links, quotes and sources, evidence tables for leadership, design, and stack, GitHub forensics, public statements, synthesis with confidence labels (VERIFIED/CORROBORATED/INFERRED/UNVERIFIED), and explicit note of missing/public-info gaps. It also includes a delivery structure (team table, quotes, job postings, confidence labeling). This aligns with deliverables listed (though formatted as prose rather than a strict markdown table). \n- Gaps to consider for completeness: exact full quotes and URLs for every claim are not embedded, but the text includes citations like [11], [38], etc., and excerpts contain the supporting URLs. The user-provided excerpts include repo pages, AGENTS.md, README histories, and press items that correspond to many claims. The answer does not fabricate identities beyond what is evidenced in the excerpts. Overall, the field_answer appears to address all required dimensions and marks uncertainties where appropriate.\n- Therefore, I judge completeness as true and supportability as true based on the provided excerpts.\n",
  "confidence": "high"
 }
]
