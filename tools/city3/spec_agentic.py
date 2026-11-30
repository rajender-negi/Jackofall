# Generic agentic city. Building = a component that runs; floor = an official concept (index row);
# room = an official option that executes; inside = in -> runs -> out. Names official, source in brackets.
# City, building, floor, room, road, Environment, Data, Systems: our labels.
A, O, M = 'Anthropic', 'OpenAI', 'MCP'
def R(n, src, i, run, out, method=''):
    return dict(n=n, src=src, i=i, run=run, out=out, m=method)

CITY = dict(
 key='agentic', file='atlas-agentic.html', title='Agentic AI city',
 sub='Any business use case solved with agentic AI. Building = a part that runs. Floor = an official concept (index table 1). '
     'Room = an official option that executes; open it for in → runs → out. Press Play to walk one request through every room.',
 ground=dict(n='Runs on the app city', note='The Agent runs inside the Service building of the app city; its Environment is the app city\'s data buildings and external APIs.'),
 layout=dict(n='Orchestration', idx='1·7', src=f'{O}, {A}', note='The road layout. Our view shows one default; the others redraw the roads.',
  options=[('Single-agent systems', O, 'One Agent building runs the loop (default)'),
           ('Manager pattern', O, 'A manager agent calls other agents as tools'),
           ('Decentralized pattern', O, 'Agents hand off to each other'),
           ('Prompt chaining', A, 'A fixed sequence of LLM calls'),
           ('Parallelization: sectioning, voting', A, 'Independent or repeated calls at once'),
           ('Orchestrator-workers', A, 'A central LLM splits work at runtime')]),
 rules=[dict(id='X1', n='Evals', src=A, applies='every building', note='Tasks, trials, graders; capability and regression evals; pass@k and pass^k'),
        dict(id='X2', n='Writing effective tools for agents', src=A, applies='1·9 Tools', note='Build a prototype, run an evaluation, improve the tools'),
        dict(id='X3', n='Stopping conditions', src=f'{A}, {O}', applies='Agent building', note='Maximum number of iterations or turns'),
        dict(id='X4', n='OWASP Top 10 for Agentic Applications · MCP Security Best Practices', src='OWASP, MCP', applies='every building',
             note='Our mapping, not OWASP\'s: each ASI risk is enforced by a room: ASI01 → Tool safeguards and untrusted tool output; ASI02 → Poka-yoke your tools; ASI09 → Output validation; ASI10 → High-risk actions')],
 buildings=[
  dict(id='A', n='T · Trigger and interface', col='#F2A7C3', pos=(0, 0), floors=[
   dict(id='T', n='Trigger and interface', idx='T', src=f'Our label. Source wording: {A}', rooms=[
    R('A command from, or interactive discussion with, the human user', A, 'A user\'s request', 'The interface starts a run', 'A run with an id')])]),
  dict(id='B', n='Guardrails', col='#F5B942', pos=(1, 0), floors=[
   dict(id='1·1', n='Guardrails: input validation', idx='1·1', src=O, rooms=[
    R('Rules-based protections', O, 'The request', 'Blocklists, regex, input length limits', 'Pass, or refuse'),
    R('Safety classifier', O, 'The request', 'A model flags unsafe input such as jailbreaks or prompt injection', 'Pass, or refuse'),
    R('Relevance classifier', O, 'The request', 'A model checks the request is on-topic', 'Pass, or refuse'),
    R('Harmlessness screens', A, 'The request', 'A lightweight model pre-screens the input', 'Pass, or refuse'),
    R('Moderation', O, 'The request', 'A moderation model flags harmful content', 'Pass, or refuse')]),
   dict(id='1·13', n='Guardrails: output validation', idx='1·13', src=O, rooms=[
    R('Output validation', O, 'The accepted answer', 'Checked against policy and brand rules', 'Safe output'),
    R('PII filter', O, 'The safe output', 'Personal data is found and masked', 'Output safe to show')])]),
  dict(id='C', n='Routing', col='#7DD3FC', pos=(2, 0), floors=[
   dict(id='1·2', n='Routing', idx='1·2', src=A, rooms=[
    R('Classification by a more traditional classification model/algorithm', A, 'The screened request', 'Rules or a classifier pick the category', 'The request on a specialized path'),
    R('Classification by an LLM', A, 'A request the rules cannot place', 'An LLM picks the category', 'The request on a specialized path')])]),
  dict(id='D', n='Agent', col='#8B7CF6', pos=(3.6, 0), big=True, floors=[
   dict(id='1·3', n='Instructions', idx='1·3', src=O, rooms=[
    R('System prompt at the right altitude', A, 'The specialized path', 'The matching instructions are loaded', 'A system prompt for the step'),
    R('Few-shot prompting', A, 'The specialized path', 'Diverse, canonical examples are added', 'A prompt with examples')]),
   dict(id='1·4', n='Context engineering', idx='1·4', src=A, rooms=[
    R('The smallest possible set of high-signal tokens', A, 'Instructions, history, tool results', 'Curated for this turn', 'This turn\'s context'),
    R('Compaction', A, 'A long history near the limit', 'Summarised', 'A smaller context'),
    R('Tool result clearing', A, 'Old tool results', 'Dropped from the history', 'A smaller context')]),
   dict(id='1·5', n='Selecting your models', idx='1·5', src=O, rooms=[
    R('Optimize for cost and latency by replacing larger models with smaller ones where possible', O, 'The task type', 'A model is chosen for this step', 'A model call')]),
   dict(id='1·8', n='Agents', idx='1·8', src=f'{A}, {O}', rooms=[
    R('LLMs using tools based on environmental feedback in a loop', A, 'This turn\'s context', 'The LLM picks the next action', 'A tool call'),
    R('Gain "ground truth" from the environment at each step', A, 'A tool result', 'Added to the context', 'The next turn'),
    R('Errors, or reaching a maximum number of turns', O, 'Turns, calls, time', 'Counted against the limits', 'Continue, or stop'),
    R('A final-output tool', O, 'The agent is done', 'Returns a structured output', 'A draft answer')]),
   dict(id='1·9', n='Tools', idx='1·9', src=f'{O}, {A}', rooms=[
    R('Tool safeguards', O, 'A tool call', 'Its risk rating is checked', 'Allowed, or sent to Human for approval'),
    R('Poka-yoke your tools', A, 'The tool arguments', 'Validated', 'A valid call, or an actionable error'),
    R('Data tools', O, 'A valid read call', 'Reads from the Environment', 'Results'),
    R('Action tools', O, 'An approved action call', 'Changes a system in the Environment', 'A confirmation'),
    R('Optimizing tool responses for token efficiency', A, 'Results', 'Pagination, filtering, truncation', 'High-signal results')]),
   dict(id='1·10', n='Retrieval', idx='1·10', src=A, rooms=[
    R('Embedding-based pre-inference time retrieval (classic RAG)', A, 'The question', 'Embedded, matched against the vector index of chunks; the top chunks are put in the prompt before the model call', 'A prompt grounded in retrieved chunks'),
    R('Hybrid strategy', A, 'The task', 'Some data is retrieved up front; the agent explores the rest itself', 'Stable context up front, fresh data just in time'),
    R('Generating their own search queries (agentic search)', A, 'A query from the agent', 'Searches the Environment', 'Context loaded just in time'),
    R('"Just in time": lightweight identifiers (file paths, stored queries, web links)', A, 'A reference kept in context', 'Loaded with a tool only when the agent needs it', 'Only the data this turn needs'),
    R('Chunking: break the knowledge base into chunks of a few hundred tokens', 'Anthropic', 'Documents (at ingestion, before any request)', 'Split into chunks', 'Chunks ready to embed'),
    R('Contextual Retrieval: Contextual Embeddings and Contextual BM25, combined by rank fusion', 'Anthropic', 'A query', 'Meaning search (embeddings) and exact-word search (BM25) over chunks that carry their own context; results merged', 'Candidate chunks'),
    R('Reranking: score the top-N chunks, keep the top-K', 'Anthropic', 'Candidate chunks', 'A reranking model scores each chunk against the query', 'The top-K chunks into the context'),
    R('Retrieval evals: recall@20, top-20-chunk retrieval failure rate', 'Anthropic', 'Test queries with known answers', 'Measure how often the right chunk is in the top 20', 'A retrieval quality score')]),
   dict(id='1·11', n='Memory', idx='1·11', src=A, rooms=[
    R('Memory', A, 'Results, plans, decisions', 'Stored', 'State for the next step')])]),
  dict(id='E', n='Augmented LLM', col='#5EEAD4', pos=(3.6, -1.35), equip='AWS: Amazon Bedrock, Claude Platform on AWS | Azure: Microsoft Foundry | Google Cloud: Gemini Enterprise Agent Platform (Claude on Google Cloud) | Self-managed or other: Claude API (Anthropic), open-weight models (for example with Ollama)', floors=[
   dict(id='1·6', n='Augmented LLM', idx='1·6', src=A, rooms=[
    R('An LLM enhanced with augmentations such as retrieval, tools, and memory', A, 'A model call from Guardrails, Routing, Agent or Evaluator', 'The LLM reasons', 'A tool call, a query, or an answer')])]),
  dict(id='F', n='Evaluator', col='#C4B5FD', pos=(5.2, 0), floors=[
   dict(id='1·12', n='Evaluator-optimizer', idx='1·12', src=A, rooms=[
    R('One LLM call generates a response while another provides evaluation and feedback in a loop', A, 'The draft answer and its evidence', 'An evaluator LLM scores it', 'Accept, or feedback to the Agent'),
    R('Verify with citations', A, 'Each claim', 'Checked against its source', 'Kept, or retracted'),
    R('Allow Claude to say "I don\'t know"', A, 'An unsupported answer', 'Replaced with the gap', 'An honest answer')])]),
  dict(id='G', n='Human', col='#3DDC97', pos=(6.6, 0), floors=[
   dict(id='1·14', n='Human intervention', idx='1·14', src=f'{O}, {A}', rooms=[
    R('High-risk actions', O, 'A proposed action, or the final output', 'The run pauses', 'A person approves or rejects'),
    R('Pause for human feedback at checkpoints', A, 'Any step', 'The run pauses', 'It resumes where it stopped (Memory)'),
    R('Exceeding failure thresholds', O, 'Repeated failures', 'Handed over', 'A person takes over')])]),
  dict(id='H', n='Environment', col='#9CA3AF', pos=(3.6, 1.45), ours=True, floors=[
   dict(id='H1', n='Data the agent reads', idx=None, src='Our label for the environment (Anthropic)', rooms=[
    R('MCP server: Resources', M, 'A read request', 'The system returns data', 'Results')]),
   dict(id='H2', n='Systems the agent acts on', idx=None, src='Our label for the environment (Anthropic)', rooms=[
    R('MCP server: Tools', M, 'An action request', 'The system changes', 'A confirmation')])])],
 # roads: f/t are building ids; kind flow (main road), loop (back), call (to a shared building), approve
 roads=[dict(f='A', t='B', l='The request', k='flow', n=1), dict(f='B', t='C', l='Screened request', k='flow', n=2),
        dict(f='C', t='D', l='Request on a specialized path', k='flow', n=3), dict(f='D', t='E', l='Model call', k='call'),
        dict(f='B', t='E', l='Model call: safety and relevance screens', k='call'), dict(f='C', t='E', l='Model call: only when the rules cannot route', k='call'),
        dict(f='F', t='E', l='Model call: the evaluator', k='call'), dict(f='G', t='D', l='Approved: the action tool runs', k='approve'),
        dict(f='D', t='H', l='Tool call, ground truth back', k='call'), dict(f='D', t='G', l='Approve before an action', k='approve'),
        dict(f='D', t='F', l='Draft answer', k='flow', n=4), dict(f='F', t='D', l='Feedback for another loop', k='loop'),
        dict(f='F', t='B', l='Accepted answer to 1·13', k='flow', n=5), dict(f='B', t='G', l='Safe output and any proposed action', k='flow', n=6)],
 order_note='Output validation after the Evaluator, and Human last on the default road: our design choice. Human can also pause any step.',
)
# one request walked through every room: (building, floor, room prefix, what happens here)
W = [('A', 'T', 'A command'), ('B', '1·1', 'Rules-based'), ('B', '1·1', 'Safety'), ('B', '1·1', 'Relevance'), ('B', '1·1', 'Harmlessness'), ('B', '1·1', 'Moderation'),
     ('C', '1·2', 'Classification by a more'), ('C', '1·2', 'Classification by an LLM'), ('D', '1·3', 'System prompt'), ('D', '1·3', 'Few-shot'),
     ('D', '1·4', 'The smallest'), ('D', '1·5', 'Optimize'), ('E', '1·6', 'An LLM'), ('D', '1·8', 'LLMs using tools'), ('D', '1·9', 'Tool safeguards'), ('D', '1·9', 'Poka-yoke'),
     ('D', '1·9', 'Data tools'), ('H', 'H1', 'MCP server: Resources'), ('D', '1·9', 'Optimizing'), ('D', '1·8', 'Gain'), ('D', '1·11', 'Memory'), ('D', '1·10', 'Generating'),
     ('H', 'H1', 'MCP server: Resources'), ('D', '1·4', 'Tool result'), ('D', '1·4', 'Compaction'), ('E', '1·6', 'An LLM'), ('D', '1·9', 'Tool safeguards'), ('G', '1·14', 'High-risk'),
     ('D', '1·9', 'Action tools'), ('H', 'H2', 'MCP server: Tools'), ('D', '1·8', 'Errors'), ('D', '1·8', 'A final-output'), ('F', '1·12', 'One LLM'), ('F', '1·12', 'Verify'),
     ('F', '1·12', 'Allow'), ('B', '1·13', 'Output validation'), ('B', '1·13', 'PII'), ('G', '1·14', 'High-risk'), ('G', '1·14', 'Pause'), ('G', '1·14', 'Exceeding')]
CITY['walk'] = [dict(b=b, f=f, r=r) for b, f, r in W]
