# Operating method — 31/12/2026

## Sources checked
- [Agent Skills specification](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) and [evaluating skills](https://github.com/agentskills/agentskills/blob/main/docs/skill-creation/evaluating-skills.mdx): discover by metadata, load instructions and references only for the current task; compare with/without skill and verify mechanical assertions by script.
- [Anthropic advanced tool use](https://www.anthropic.com/research/advanced-tool-use) and [Cloudflare Code Mode](https://blog.cloudflare.com/code-mode-mcp): search tool catalog on demand; batch/filter intermediate outputs in code. Vendor benchmarks are not our quota.
- [MCP security](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) and [GitHub secure use](https://docs.github.com/en/actions/reference/security/secure-use): least privilege, validate external responses, pin workflow dependencies, do not execute untrusted data.
- [MarkItDown](https://github.com/microsoft/markitdown): candidate for locally extracting document text into Markdown, not authoritative extraction of money or tables; optional converters may access other resources. Test local synthetic PDF/docx, compare to original; do not call vision or remote APIs by default.

## Measured today
Actual catalog metadata sample: GitHub + Composio + automation tools = 106 descriptors, 199,860 serialized characters. Selected five read/task routing descriptors = 21,449 characters, 89.3% less serialized text. Measured in execution host using JSON.stringify(...).length; not a model token or account quota benchmark. This deliberately compares the full three catalogs with a small known-task subset; no promise that a client loads all descriptors or that five are sufficient for every task. Repomix and prior Playwright evidence remain in tool-stack-3112.md. Current tool availability can differ by environment.

## Apply in work
1. Each 30-minute revenue check: read only concise event changes, deduplicate, return silence if unchanged. Prioritize funded accepted work over scouting. No extra model calls to classify a known status.
2. For new buyer work select only relevant skills and tools; split independent research, production, QA into parallel lanes when useful. Use primary sources, deterministic extraction, source pointers, final review.
3. For repetitive page/inbox use read-only API, select minimal fields and summarize in code. A draft or actual live action is different: preserve scope and approvals. Never send test customer messages.
4. For code: exact changed files plus Repomix overview; read original source for edit. Run relevant test first then independent checks, output only result and failures. Reuse tested tools instead of installing alternatives without need.
5. Each day's AI research: max 3 candidates, each with one concrete bottleneck, license/official source, cost, test and stop condition. Add only the useful winner. Mark candidate as research, not installed or production-ready.
6. New application idea: sell verified website/data QA as paid result (mobile overflow, broken links, source-to-spreadsheet totals and evidence); reuse actual tested capabilities, validate buyer demand and payout before producing new assets or bid. Do not promise revenue.

No credentials, buyer data, live account changes, public posts, main changes or paid service are included. Compare test pass, latency and input/output sizes honestly; only account telemetry can measure quota.
