# Extension rooms: every index option that executes, plus the open gaps (networking, streaming, triggers,
# model API features, API design, data governance, testing, LLMOps, FinOps). Official names, source in brackets.
# Each room: (building, floor, name, source, in, runs, out, when, why, without, example, wrong example)
A, O, AWS, AZ = 'Anthropic', 'OpenAI', 'AWS', 'Azure'

AGENTIC = [
 # 1·3 Instructions (OpenAI, A practical guide to building agents)
 ('D', '1·3', 'Use existing documents', O, 'Help-centre articles, SOPs, policies', 'Turned into agent instructions', 'Instructions grounded in real procedures',
  'always', 'Real procedures already exist and already cover real cases.', 'Instructions invented from scratch miss real edge cases.',
  'The Billing playbook was written from the support team\'s real refund SOP.', 'Instructions written from guesses: the agent refunds in cases the SOP forbids.'),
 ('D', '1·3', 'Prompt agents to break down tasks', O, 'A dense procedure', 'Split into smaller, clear steps', 'Numbered steps the agent follows',
  'always', 'Small steps are followed more reliably than one long paragraph.', 'The agent skips steps buried in a long paragraph.',
  'Billing: 1. Find both charges. 2. Same order: the second is a duplicate. 3. Refund it. 4. Above the limit, ask Rita.', 'One long paragraph: the agent skips the "ask Rita" step.'),
 ('D', '1·3', 'Define clear actions', O, 'Each step', 'Names one action or one output', 'Steps the agent can act on',
  'always', 'The agent knows exactly which tool to call or what to say.', 'Vague steps: the agent guesses the tool.',
  'Step 1 says "call payments_list for this order".', '"Look into the payment": the agent guesses which tool to use.'),
 ('D', '1·3', 'Capture edge cases', O, 'Known unusual situations', 'Each gets its own branch in the instructions', 'Instructions that handle the unusual case',
  'always', 'Real cases are messy; the common exceptions are handled up front.', 'The agent stalls or improvises on the first unusual case.',
  '"If the order is older than 30 days" and "if the card has expired" each have a branch.', 'An expired card: the refund fails and the agent has no instruction.'),
 # 1·4 Context engineering (Anthropic, Effective context engineering for AI agents)
 ('D', '1·4', 'Structured note-taking', A, 'Progress on a long task', 'The agent writes notes outside the context window', 'Notes it reads back later',
  'if: a task spans many turns or sessions', 'Key facts survive compaction and long gaps.', 'After compaction the agent forgets what it already found.',
  'The Manager agent keeps a note: "charge 2 duplicate; refund waiting for Rita".', 'No notes: after compaction the agent asks Billing to check the charges again.'),
 ('D', '1·4', 'Sub-agent architectures', A, 'A task with separable parts', 'Specialized sub-agents work in clean context windows and return short summaries', 'Condensed results for the lead agent',
  'if: the task has separable parts', 'Each part gets a clean context; the lead agent sees only summaries.', 'One context holds every raw result and fills up.',
  'Orders, Billing and Policy each work in their own context and return a short result to the Manager agent.', 'One agent runs all three investigations: its context fills with raw orders, payments and policy pages.'),
 # 1·5 Selecting your models (OpenAI)
 ('D', '1·5', 'Set up evals to establish a performance baseline', O, 'Recorded cases', 'Run with the most capable model and scored', 'A baseline score',
  'always', 'You can tell if a smaller model is good enough.', 'Model swaps are guesses: nobody knows if quality dropped.',
  'The most capable model scores 95% on 200 recorded support cases: that is the baseline.', 'A smaller model goes live with no baseline; refund mistakes rise unnoticed.'),
 ('D', '1·5', 'Focus on meeting your accuracy target with the best models available', O, 'The baseline and the target', 'The best model is used until the target is met', 'A working agent, then cheaper steps',
  'always', 'Accuracy first, cost second.', 'Starting cheap: the target is never met and the cause is unclear.',
  'The Manager agent uses the most capable model until it meets 95%; only then do routing and screening move to smaller models.', 'Starting with the cheapest model everywhere: Billing misses duplicates and nobody knows why.'),
 # 1·6 Augmented LLM (Anthropic)
 ('E', '1·6', 'Optimizing single LLM calls with retrieval and in-context examples', A, 'A simple, well-defined question', 'One model call with the right retrieved text and examples', 'An answer, with no agent loop',
  'alt: one call is enough; no agent needed', 'The simplest solution that works: faster and cheaper than an agent.', 'An agent loop for a simple lookup: slower and costlier.',
  'The 30-day electronics returns question is answered by one call with the right policy page.', 'A full agent loop for a policy lookup: five turns where one call would do.'),
 # 1·8 Agents
 ('D', '1·8', 'The model returns a response without any tool calls', O, 'The model\'s turn', 'It replies with text and no tool call', 'The loop ends',
  'if: the agent is done and no typed output is needed', 'A natural exit when the answer is ready.', 'The loop keeps running after the answer is ready.',
  'The Policy agent replies in plain text with the 30-day policy: its loop ends.', 'The reply is treated as a failure and the loop runs again.'),
 ('D', '1·8', 'Autonomous agents, after extensive testing in sandboxed environments, along with the appropriate guardrails', A, 'An open-ended task', 'The agent plans and acts on its own over many turns', 'The task done, within limits',
  'if: tested in a sandbox, with guardrails and limits', 'Autonomy is earned by testing, not assumed.', 'An untested agent acting on its own causes real damage.',
  'After sandbox testing on recorded cases, refunds under the limit run without Rita.', 'Full autonomy from day one: an untested agent refunds the wrong charges.'),
 # 1·9 Tools (OpenAI tool types; Anthropic, Writing effective tools for agents)
 ('D', '1·9', 'Orchestration tools', O, 'A sub-task for another agent', 'That agent is called as a tool', 'The agent\'s result',
  'if: agents call other agents', 'One agent can use others with a clear contract.', 'Agents call each other ad hoc; results come back in any shape.',
  'The Manager agent calls the Orders, Billing and Policy agents as tools.', 'Agents message each other freely: the Manager gets three answers in three formats.'),
 ('D', '1·9', 'Choosing the right tools for agents', A, 'The real workflows', 'A few tools that match them, not every API', 'A small, clear tool set',
  'always', 'Fewer, well-chosen tools are used correctly.', 'Too many or overlapping tools: the agent picks the wrong one.',
  'One payments_list, not five overlapping payment tools.', 'Five payment tools that overlap: the agent reads the wrong one.'),
 ('D', '1·9', 'Namespacing your tools', A, 'Tools from several systems', 'Prefixed by system or resource', 'Clear tool names',
  'if: the agent has tools from several systems', 'The agent sees which system each tool belongs to.', 'Similar names across systems get mixed up.',
  'orders_get, payments_list, policy_search.', 'get, list, search with no prefix: the agent searches orders for a policy.'),
 ('D', '1·9', 'Returning meaningful context from your tools', A, 'A tool result', 'Names and readable ids, not internal codes', 'A result the model can use',
  'always', 'The model can reason about what it gets back.', 'Raw codes the model cannot interpret.',
  'payments_list returns "charge 2, ORD-123456, card ending 4242".', 'It returns raw UUIDs and status codes: the agent cannot tell the charges apart.'),
 ('D', '1·9', 'Prompt-engineering your tool descriptions', A, 'Each tool', 'Its description says what it does, when to use it, and gives an example input', 'Tools the agent calls correctly',
  'always', 'The description is the agent\'s only manual.', 'The agent calls the wrong tool or with wrong arguments.',
  'refund_issue says "use only for an approved duplicate charge; takes a charge id".', 'A one-word description: the agent calls refund_issue for a policy question.'),
 # 1·11 Memory (Anthropic)
 ('D', '1·11', 'Memory tool: across sessions', A, 'Facts worth keeping after the run', 'Stored with a memory tool in files outside the context; read in later sessions', 'Knowledge that survives across conversations',
  'if: the agent must remember across sessions', 'The agent builds on past work instead of starting over.', 'Every conversation starts from zero.',
  'Next month the agent recalls: "had a damaged item and a duplicate charge in November; prefers English".', 'The returning customer must explain the whole history again.'),
 # 1·12 Evaluator-optimizer (Anthropic, Reduce hallucinations)
 ('F', '1·12', 'Use direct quotes for factual grounding', A, 'Long source documents', 'Word-for-word quotes are extracted first, then the answer uses them', 'An answer grounded in quotes',
  'if: the answer comes from long documents', 'The answer rests on the exact words of the source.', 'Paraphrase drifts from what the source says.',
  'The Policy agent quotes "Electronics may be returned within 30 days" before answering.', 'It paraphrases from memory: "about a month".'),
 ('F', '1·12', 'Best-of-N verification', A, 'One prompt', 'Run several times; the outputs are compared', 'Inconsistent outputs flagged',
  'if: accuracy matters more than cost', 'Disagreement between runs exposes hallucinations.', 'A one-off wrong answer ships.',
  'Three runs all say charge 2 is the duplicate: consistent.', 'Runs disagree on which charge is the duplicate: flagged, not shipped.'),
 ('F', '1·12', 'Chain-of-thought verification', A, 'A draft answer', 'The model explains its reasoning step by step', 'Faulty reasoning exposed',
  'if: the answer depends on several steps of reasoning', 'Each step can be checked.', 'Wrong logic hidden behind a confident answer.',
  'The reasoning shows both charges share ORD-123456, so the second is a duplicate.', 'A jump from "two charges" to "bank error" with no step: caught and sent back.'),
 ('F', '1·12', 'Iterative refinement', A, 'A draft that failed a check', 'Fed back with the feedback and improved', 'A better draft',
  'if: the first draft fails', 'Each round fixes what the last check found.', 'The first draft ships with its errors.',
  'The draft is re-checked against the policy and corrected once.', 'Refining forever: stopped by the loop limit (X3).'),
 ('F', '1·12', 'External knowledge restriction', A, 'The task and the provided documents', 'The model is told to use only those documents', 'An answer from your sources only',
  'if: answers must come only from your sources', 'No mixing in general knowledge that may be wrong for you.', 'Rules from elsewhere leak into the answer.',
  'The Policy agent answers only from the retrieved policy.', 'It mixes in another retailer\'s 14-day rule from its training data.'),
 ('F', '1·12', 'Voting', A, 'An output to judge', 'Several model calls judge it; the majority decides', 'A more reliable verdict',
  'if: one judgment is not reliable enough', 'One wrong judgment is outvoted.', 'A single mistaken check decides.',
  'Three evaluator calls vote on whether the reply is supported: 3 of 3 yes.', 'One evaluator call wrongly passes an unsupported claim.'),
 # 1·13 Guardrails: output validation (Anthropic)
 ('B', '1·13', 'Continuous monitoring', A, 'Outputs in production', 'Regularly analysed for jailbreaks and unsafe output', 'Prompts and guardrails updated',
  'always', 'New attacks and failure patterns are found and fixed.', 'A new attack works for weeks unnoticed.',
  'A weekly review finds a new injection pattern in pasted emails; the safety screen is updated.', 'No monitoring: the same injection keeps working.'),
 ('B', '1·13', 'Chain safeguards', A, 'An output', 'Passes several layered checks', 'What one check misses, the next catches',
  'always', 'No single check is perfect.', 'One missed check means a failure reaches the user.',
  'Output validation, the PII filter and the Evaluator are layered.', 'Only one check: a full card number slips through.'),
 # 1·14 Human intervention (NIST AI 600-1)
 ('G', '1·14', 'Human-AI configuration (a NIST AI 600-1 risk)', 'NIST AI 600-1', 'An approval request', 'The person sees the evidence and the reasoning, not only a recommendation', 'An informed decision',
  'always', 'People approve on evidence, not blind trust (automation bias).', 'People rubber-stamp whatever the AI proposes.',
  'Rita sees both cited charges and why the agent proposes the refund.', 'Rita sees only "Approve refund?" and approves on trust.'),
 # T: triggers (AWS EventBridge terms)
 ('A', 'T', 'Event trigger (webhook or event)', 'AWS (Amazon EventBridge)', 'An event from another system', 'A rule matches it and starts a run', 'A run with an id',
  'if: work should start when something happens', 'The agent starts without anyone typing.', 'Someone must notice the event and start the run by hand.',
  'A payment dispute event from the payment provider starts a Billing run.', 'No trigger: disputes wait until a person sees them the next day.'),
 ('A', 'T', 'Scheduled trigger', 'AWS (Amazon EventBridge Scheduler)', 'A schedule', 'Starts a run at set times', 'A run with an id',
  'if: work should run at set times', 'Regular work runs on time, unattended.', 'Regular checks are forgotten.',
  'Every night a run checks for unresolved duplicate charges older than 2 days.', 'No schedule: stuck cases are found only when customers complain.'),
 # E: model API features (Anthropic)
 ('E', 'api', 'Prompt caching', A, 'A long, repeated prompt prefix (instructions, tools, policy)', 'The prefix is cached and reused across calls', 'Lower cost and faster responses',
  'if: many calls share a long prefix', 'Repeated instructions and tools are not paid for in full every call.', 'Every call pays for the same long prefix again.',
  'The Billing playbook and tool definitions are cached; each new case pays only for its own message.', 'No caching: every case re-sends thousands of identical tokens.'),
 ('E', 'api', 'Message Batches API', A, 'Many requests that need no instant answer', 'Processed together, asynchronously', 'Results later, at lower cost',
  'if: results are not needed in real time', 'Bulk work costs less.', 'Bulk work paid at real-time prices.',
  'Last month\'s 10,000 cases are re-scored with a new evaluator overnight in one batch.', 'Running them one by one in real time: slower and twice the cost.'),
 ('E', 'api', 'Structured outputs', A, 'A response schema', 'The model output follows the schema', 'Valid, typed output',
  'if: code reads the output', 'Output can be parsed and validated every time.', 'Broken JSON and missing fields.',
  'submit_resolution always returns {refund, replacement, answer} in the agreed schema.', 'Free text: the code cannot find the refund amount.'),
]

APP = [
 # B2 Edge
 ('B2', 'cdn', 'Static Content Hosting', AZ, 'Static files (HTML, scripts, images)', 'Served from object storage behind the CDN', 'Fast static content, no server',
  'always', 'No server work for files that never change per user.', 'App servers waste time serving static files.',
  'The chat widget\'s scripts load from object storage through the CDN.', 'The app servers serve every image and script: they slow down at peak.'),
 # B4 API gateway: API design (Microsoft Azure, Web API design best practices)
 ('B4', 'apidesign', 'Versioning', AZ, 'A change that breaks clients', 'Released as a new version; the old one keeps working', 'Clients upgrade when ready',
  'if: an API change would break existing clients', 'Old app versions keep working.', 'Every release breaks old clients.',
  '/v2/support adds the case id; old mobile apps keep using /v1.', 'The field is renamed in place: old apps crash.'),
 ('B4', 'apidesign', 'Pagination', AZ, 'A request for a large list', 'Returned in pages with a limit and a next link', 'Small, fast responses',
  'if: a list can be large', 'Responses stay small and fast.', 'One huge response times out.',
  'The order history returns 20 orders per page.', 'All 2,000 orders in one response: slow and times out on mobile.'),
 ('B4', 'apidesign', 'OpenAPI specification', 'OpenAPI Initiative', 'The API design', 'Written as a machine-readable contract', 'Docs, client code and tests from one file',
  'always', 'Everyone builds against the same contract.', 'Clients guess the API from examples.',
  'The support API is described in OpenAPI; the mobile client is generated from it.', 'No contract: the app sends "orderId", the API expects "order_id".'),
 ('B4', 'apidesign', 'Webhooks', 'Common term', 'An event in one system', 'An HTTP call is sent to a URL the other system registered', 'The other system reacts at once',
  'if: another system must react to your events', 'No polling: the other side hears at once.', 'Systems poll every minute and still react late.',
  'The payment provider calls the retailer\'s webhook when a refund settles.', 'Polling the payment provider every minute for refund status.'),
 # B6 Service
 ('B6', 'integ', 'Anti-Corruption Layer', AZ, 'Data from a system with its own model', 'Translated by an adapter into your own model', 'Clean data in your terms',
  'if: you integrate a system whose model differs from yours', 'Another system\'s quirks stay out of your code.', 'Another system\'s model leaks everywhere.',
  'An adapter turns the payment provider\'s charge format into the retailer\'s "charge" with order id and amount.', 'Provider-specific fields spread through every service.'),
 ('B6', 'integ', 'External Configuration Store', AZ, 'Settings shared by services', 'Kept in one central store, read at runtime', 'One place to change config',
  'if: several services share settings', 'Change config once, without redeploying.', 'Each service has its own copy; they drift apart.',
  'The refund auto-approval limit lives in AWS AppConfig or Azure App Configuration.', 'The limit is hard-coded in three services with three values.'),
 ('B6', 'integ', 'Streaming responses: Server-Sent Events (SSE) · WebSocket', 'Anthropic (streaming), IETF (WebSocket)', 'A long model response', 'Sent to the client token by token as it is generated', 'Text appears at once',
  'if: responses take seconds to generate', 'The user sees words in under a second (TTFT).', 'A blank screen until the whole reply is ready.',
  'The reply to the customer streams into the chat widget word by word.', 'A 9-second blank wait, then the full reply at once.'),
 ('B6', 'resil', 'Graceful degradation', AWS, 'A failed dependency', 'The service falls back to a reduced but useful answer', 'Partial service instead of an error',
  'if: a non-critical dependency fails', 'Users still get something useful.', 'One failed dependency fails the whole request.',
  'Policy search is down: the agent answers the refund and says the policy answer will follow.', 'Policy search is down: the whole chat returns an error.'),
 ('B6', 'scale', 'Deployment Stamps', AZ, 'Growth in customers or regions', 'Independent copies (stamps) of the whole stack serve groups of customers', 'Scale and isolation by stamp',
  'if: scale or isolation needs whole copies of the stack', 'One stamp\'s failure affects only its customers.', 'One giant deployment: every failure hits everyone.',
  'EU customers are served by an EU stamp, US customers by a US stamp.', 'One global deployment: a bad release takes down every region.'),
 ('B6', 'scale', 'Horizontal Pod Autoscaler', 'Kubernetes', 'Pod CPU or a custom metric', 'Kubernetes adds or removes pods', 'Pods match the load',
  'if: the service runs on Kubernetes', 'The cluster scales the service by itself.', 'Pods are fixed: peak traffic queues up.',
  'Support-service pods go from 4 to 12 at the evening peak (KEDA can scale on queue length).', 'Fixed 4 pods: evening requests time out.'),
 # B7 Cache
 ('B7', 'cstrat', 'Thundering herd guard: request coalescing · jittered TTL', AWS, 'Many misses for the same key at once', 'One request refills the cache; expiry times are spread', 'The database is protected',
  'if: popular keys expire', 'Avoids a stampede on the database.', 'Thousands of misses hit the database at the same moment.',
  'When the return-policy summary expires, one request refills it; the others wait for it.', 'Every chat reloads the policy at once and the database stalls.'),
 # B9 Database
 ('B9', 'repl', 'Synchronous replication · Asynchronous replication', AWS, 'A write', 'Confirmed after the replica has it (synchronous), or before (asynchronous)', 'No data loss, or lower latency',
  'alt: choose by how much data loss is acceptable', 'Synchronous: no lost writes. Asynchronous: faster writes.', 'The wrong choice: lost writes on failover, or slow writes.',
  'Payments replicate synchronously to the standby; analytics replicas are asynchronous.', 'Payments replicated asynchronously: a failover loses the last refund.'),
 ('B9', 'part', 'Consistent hashing with virtual nodes', 'Amazon (Dynamo paper)', 'A key', 'Placed on a hash ring; adding a node moves only a few keys', 'Even load, small rebalancing',
  'if: nodes are added or removed often', 'Scaling moves few keys.', 'Adding a node reshuffles almost every key.',
  'A new cache node takes only its share of order keys.', 'Modulo hashing: adding a node moves nearly every key and the cache empties.'),
 ('B9', 'dpat', 'CQRS', AZ, 'Reads and writes with different needs', 'Separate models (and stores) for commands and queries', 'Each side optimised for its job',
  'if: reads and writes differ a lot in shape or scale', 'Reads and writes scale and evolve separately.', 'One model compromised for both.',
  'Refund commands go to the payments store; the support screen reads a query model.', 'The support screen runs heavy joins on the payments write tables.'),
 ('B9', 'dpat', 'Event Sourcing', AZ, 'Every change', 'Stored as an append-only sequence of events', 'Full history; state can be rebuilt',
  'if: the full history matters (audit, replay)', 'Every change is recorded and can be replayed.', 'Only the latest state: how it got there is lost.',
  'The case stores events: opened, charge found, refund proposed, approved by Rita, refunded.', 'Only "refunded" is stored: nobody can show who approved it.'),
 ('B9', 'dpat', 'Materialized View', AZ, 'Data that is costly to query', 'A precomputed view is kept up to date', 'Fast reads',
  'if: the same expensive query runs often', 'Expensive queries become fast reads.', 'The same heavy query runs on every request.',
  'A view of "open cases with duplicate charges" is kept ready for Rita\'s queue.', 'Rita\'s queue runs a heavy join every time she refreshes.'),
 # B8 Messaging: Saga as its own room
 ('B8', 'dtx', 'Saga (compensating transactions)', AZ, 'A change across services', 'Each step has a compensating step if a later step fails', 'Consistent outcome without a distributed transaction',
  'if: one business change spans several services', 'A failed step is undone cleanly.', 'Half-done changes across services.',
  'Refund issued, then replacement fails: the saga cancels the replacement order cleanly.', 'The replacement fails and the refund stays half-recorded.'),
 # B12 Data processing: data governance
 ('B12', 'gov', 'Data catalog', 'AWS, Databricks, Microsoft, Google Cloud', 'Datasets', 'Registered with owners, schema and access rules', 'Data people can find and trust',
  'always', 'Data is findable, owned and governed.', 'Nobody knows which table is the right one.',
  'Case and payment tables are in AWS Glue Data Catalog, Unity Catalog, Microsoft Purview or Dataplex, each with an owner.', 'Three "refunds" tables, nobody knows which is correct.'),
 ('B12', 'gov', 'Change data capture (CDC)', 'Debezium, AWS DMS', 'Changes in a database', 'Captured from its log and streamed out', 'Other systems updated in near real time',
  'if: other systems need database changes quickly', 'No nightly copy; changes flow as they happen.', 'Reports and search are a day behind.',
  'Each new refund row streams to the warehouse and the search index within seconds.', 'A nightly export: today\'s refunds are invisible until tomorrow.'),
 ('B12', 'gov', 'Data residency', 'AWS, Azure, Google Cloud', 'Personal data', 'Stored and processed only in allowed regions', 'Compliance with local law (for example GDPR)',
  'if: law or contract limits where data may live', 'Customer data stays where the law allows.', 'Data copied to a region it may not be in.',
  'EU customers\' chats and cases stay in EU regions.', 'Logs with EU customer data are shipped to a US region.'),
 # B13 Observability
 ('B13', 'signals', 'OpenTelemetry GenAI semantic conventions (gen_ai.*)', 'OpenTelemetry', 'A model or agent call', 'Recorded with standard attributes: model, tokens, operation', 'LLM telemetry any tool can read',
  'if: the system calls models', 'Model calls are traced the same way in every tool.', 'Each team names LLM metrics differently.',
  'Each model call records gen_ai.request.model and gen_ai.usage.input_tokens.', 'Custom names per service: no cross-service token report.'),
 ('B13', 'targets', 'Golden signals: latency, traffic, errors, saturation', 'Google SRE', 'A service', 'Measured on the four signals', 'The first view of service health',
  'always', 'Four signals catch most problems.', 'Dozens of metrics, none of the right ones.',
  'The support service dashboard shows latency, traffic, errors and saturation.', 'Only CPU is watched: a rise in errors goes unnoticed.'),
]

# networking: a new app building (B14), plus dev/prod parity, testing, LLMOps and FinOps rooms in operate buildings
NET = [
 ('net', 'Virtual network (VPC · VNet · VPC network): public and private subnets', 'AWS, Azure, Google Cloud', 'Cloud resources', 'Placed in a private network; only the edge is public', 'Services not reachable from the internet',
  'always', 'Only what must be public is public.', 'Databases and services exposed to the internet.',
  'The payments database sits in a private subnet; only the load balancer is public.', 'The database has a public address and is scanned within hours.'),
 ('net', 'Private endpoints: AWS PrivateLink · Azure Private Link · Private Service Connect', 'AWS, Azure, Google Cloud', 'A call to a cloud service or model API', 'Travels over the provider\'s private network', 'Traffic never crosses the internet',
  'if: services call cloud APIs or model endpoints', 'Sensitive traffic stays private.', 'Calls to the model API go over the public internet.',
  'Model calls to Amazon Bedrock go through PrivateLink.', 'Customer messages travel over the public internet to the model API.'),
 ('net', 'Security groups · network security groups · Kubernetes network policies', 'AWS, Azure, Kubernetes', 'Traffic between parts', 'Allowed only on the ports and sources listed', 'Least-privilege network paths',
  'always', 'A breached part cannot reach everything.', 'Any service can call any other.',
  'Only the refund service may reach the payments database on port 5432.', 'A breached chat pod reaches the payments database.'),
 ('net', 'NAT gateway · egress allow-list (SSRF guard)', 'AWS, Azure, OWASP', 'Outbound calls', 'Leave through one gateway, only to allowed hosts', 'Controlled outbound traffic',
  'always', 'A tricked service cannot call arbitrary hosts.', 'Server-side request forgery reaches internal or attacker hosts.',
  'The agent may call only the payment provider and the model API.', 'A pasted link makes the agent fetch an internal metadata address.'),
 ('net', 'Hybrid connectivity: VPN · AWS Direct Connect · Azure ExpressRoute · Cloud Interconnect', 'AWS, Azure, Google Cloud', 'Traffic to on-premises systems', 'Over an encrypted tunnel or a private line', 'A private link to the data centre',
  'if: systems stay on-premises', 'Cloud and data centre talk privately.', 'On-premises systems exposed to the internet to be reachable.',
  'The legacy ERP in the data centre is reached over Direct Connect or ExpressRoute.', 'The ERP gets a public endpoint so the cloud can reach it.'),
]

def _room(src, i, run, out, w, y, wo, n):
    return dict(n=n, src=src, i=i, run=run, out=out, m='', idx=[], w=w, y=y, wo=wo)

FLOORS_NEW = {  # floors that do not exist yet: (building, floor id) -> (name, source)
 ('E', 'api'): ('Model API features', 'Anthropic'),
 ('B4', 'apidesign'): ('API design', 'Microsoft Azure (Web API design), OpenAPI Initiative'),
 ('B6', 'integ'): ('Integration and responses', 'Azure, Anthropic, IETF'),
 ('B9', 'dpat'): ('Data patterns', 'Azure'),
 ('B12', 'gov'): ('Data governance', 'AWS, Azure, Google Cloud, Databricks'),
}
EX = {}
def add(C, rows):
    B = {b['id']: b for b in C['buildings']}
    for b, f, n, src, i, run, out, w, y, wo, ex, exn in rows:
        if b not in B: continue
        fl = next((x for x in B[b]['floors'] if x['id'] == f), None)
        if fl is None:
            nm, s = FLOORS_NEW[(b, f)]
            fl = dict(id=f, n=nm, idx=None, src=s, rooms=[]); B[b]['floors'].append(fl)
        fl['rooms'].append(_room(src, i, run, out, w, y, wo, n)); EX[n] = (ex, exn)
for rows in (AGENTIC, APP):
    for r in rows: EX[r[2]] = (r[10], r[11])
for r in NET: EX[r[1]] = (r[9], r[10])

NETWORK = dict(id='B14', n='Network', col='#0891B2', pos=(2.2, 1.45), equip='AWS: Amazon VPC, AWS PrivateLink, NAT gateway, AWS Direct Connect | Azure: Azure Virtual Network, Azure Private Link, Azure ExpressRoute | Google Cloud: VPC network, Private Service Connect, Cloud NAT, Cloud Interconnect | Self-managed or other: Kubernetes network policies (Calico, Cilium), WireGuard',
               floors=[dict(id='net', n='Network isolation and connectivity', idx=None, src='AWS, Azure, Google Cloud', rooms=[_room(r[2], r[3], r[4], r[5], r[6], r[7], r[8], r[1]) for r in NET])])

# operate rooms (Delivery and Observability cost floor), with examples
OPS = {
 'brr': [('Dev/prod parity (X)', 'Twelve-Factor', 'Code, services and data in each environment', 'Kept as similar as possible from development to production', 'Fewer surprises in production',
          'always', 'What works in staging works in production.', 'Bugs appear only in production.',
          'Staging uses the same PostgreSQL and Redis versions as production, with test cards.', 'Staging uses SQLite; the refund query fails only in production.')],
 'test': [('Load testing', 'AWS, Grafana k6', 'Expected peak traffic', 'Simulated against a test environment', 'Known limits before customers find them',
           'if: before a launch or a peak', 'Capacity limits are found in a test, not in production.', 'The first real peak is the load test.',
           'k6 or Azure Load Testing simulates the evening peak of 2,000 chats.', 'Black Friday is the first time 2,000 chats arrive at once.'),
          ('Chaos engineering', 'AWS Fault Injection Service, Azure Chaos Studio', 'A hypothesis about a failure', 'A controlled fault is injected', 'Proof the system recovers',
           'if: the system must survive failures', 'Recovery is proven, not assumed.', 'Recovery paths fail when first needed.',
           'The payments database is failed over on purpose; the chat keeps working.', 'The first failover happens during a real outage and fails.'),
          ('End-to-end and API tests: Playwright · Jest · pytest · Postman', 'Official tool docs', 'User journeys and APIs', 'Run automatically in the pipeline', 'Regressions caught before release',
           'always', 'Real journeys are checked on every change.', 'Broken flows found by customers.',
           'Playwright opens the chat widget and checks a duplicate-charge case end to end.', 'A CSS change hides the send button; customers report it.')],
 'lifecycle': [('Fine-tuning', 'OpenAI, Amazon Bedrock, Google Cloud', 'Examples of the desired behaviour', 'A model is further trained on them', 'A model specialised for the task',
                'alt: only when prompting and retrieval are not enough', 'Specialised behaviour or a smaller, cheaper model.', 'Prompts grow huge to force a behaviour.',
                'A small model is fine-tuned on 5,000 labelled routing examples to replace an LLM classifier.', 'Fine-tuning to add policy facts that change monthly: it is out of date at once.'),
               ('Model serving: vLLM · KServe · managed endpoints', 'Official tool docs', 'An open-weight model', 'Served on GPUs behind an API', 'A self-hosted model endpoint',
                'if: you host open-weight models', 'Control over data, latency and cost.', 'No way to run your own model at scale.',
                'A fine-tuned routing model runs on vLLM in the retailer\'s cluster.', 'The model runs on one developer GPU with no autoscaling.')],
}
COSTX = [('Budgets and cost anomaly alerts', 'AWS Budgets, Azure Cost Management, Google Cloud Billing', 'Daily spend', 'Compared with a budget and normal patterns', 'An alert before the bill',
          'always', 'Overspend is caught in hours, not at month end.', 'A runaway job is found on the invoice.',
          'Model spend jumps 5x after a release: an anomaly alert fires the same day.', 'The month-end bill is the first sign.'),
         ('Cost allocation tags', 'AWS, Azure, Google Cloud (labels)', 'Every resource', 'Tagged with team, service and environment', 'Cost per team and service',
          'always', 'Each team sees and owns its cost.', 'One big bill nobody owns.',
          'Every resource is tagged team=support, service=refunds.', 'Untagged resources: nobody knows who runs the costly cluster.')]
for k, rows in OPS.items():
    for r in rows: EX[r[0]] = (r[8], r[9])
for r in COSTX: EX[r[0]] = (r[8], r[9])
