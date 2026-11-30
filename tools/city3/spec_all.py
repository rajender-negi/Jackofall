# City 1, "all concepts": adds index tables 4 (cloud, databases, languages), 5 (models and agent ecosystem)
# and 6 (operate and govern) to the one city, each row with exactly one home. Floors are coloured by category.
import io, contextlib, sys, os
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'viz'))
_cwd = os.getcwd(); os.chdir(os.path.join(H, '..', 'viz'))
with contextlib.redirect_stdout(io.StringIO()):
    import t4, t5, t6
os.chdir(_cwd)

CAT = {'agentic': ('Agentic AI', '#A78BFA'), 'app': ('App system design', '#38BDF8'), 'cloud': ('Cloud services (AWS · Azure · Google Cloud)', '#2DD4BF'),
       'lang': ('Programming languages', '#FACC15'), 'model': ('Models and agent ecosystem', '#A3E635'), 'ops': ('Operate and govern', '#F472B6')}

def R(n, src, i, run, out, w, y, wo, idx, m=''):
    return dict(n=n, src=src, i=i, run=run, out=out, m=m, idx=list(idx), w=w, y=y, wo=wo)

CL = {r[0]: r for r in t4.CLOUD}; DB = {r[0]: r for r in t4.DBS}; LG = {r[0]: r for r in t4.LANGS}
T5 = {r[0]: r for r in t5.ROWS}; T6 = {r[0]: r for r in t6.OPS}
def eq(r): return f'{r[2]} (AWS) · {r[3]} (Azure) · {r[4]} (Google Cloud)'
CLOUD_WHY = 'The cloud provider runs and scales it for you.'; CLOUD_WO = 'You build, patch and scale it yourself.'
def cloudroom(name, i, run, out, extra_idx=()):
    r = CL[name]
    return R(f'{name}: {eq(r)}', 'AWS, Azure, Google Cloud service comparison (G2)', i, run, out, 'alt: a managed cloud service instead of running it yourself',
             CLOUD_WHY, CLOUD_WO, ['4·cloud·' + name] + list(extra_idx))
def cloudfloor(rooms): return dict(id='cloud', n='Cloud services', src='AWS, Azure, Google Cloud', rooms=rooms, idx=[], cat='cloud')

# building id -> floors to add at the bottom (cloud) or top (others)
CLOUD = {
 'B2': [cloudroom('CDN', 'A request for content', 'Served from the provider\'s edge network', 'The content'),
        cloudroom('Web application firewall', 'An incoming request', 'Checked against web attack rules', 'Allowed, or blocked')],
 'B3': [cloudroom('Load balancing', 'Traffic', 'Spread across healthy targets', 'A healthy target')],
 'B4': [cloudroom('API gateway', 'An API call', 'Routed, authenticated and limited', 'A routed request')],
 'B5': [cloudroom('Identity and access', 'A sign-in, or a call', 'Identity checked, roles applied', 'Allowed with least privilege'),
        cloudroom('Secrets and keys', 'A secret, or a key', 'Stored encrypted, read by permission', 'A secret, never in code')],
 'B6': [cloudroom('Serverless containers', 'A container image', 'Run on demand, scaled by the provider', 'A running service'),
        cloudroom('Functions', 'An event', 'A short function runs', 'A result'),
        cloudroom('Managed Kubernetes', 'Container workloads', 'Scheduled on a managed cluster', 'Running pods'),
        cloudroom('Workflow orchestration', 'A multi-step job', 'Steps run in order, with retries', 'A finished workflow')],
 'B7': [dict(cloudroom('Cache (Redis)', 'A read', 'Served from managed Redis', 'Data in milliseconds', extra_idx=['4·db·In-memory (Redis)']),
             m='Also the In-memory (Redis) database type: ' + f'{DB["In-memory (Redis)"][2]} (AWS) · {DB["In-memory (Redis)"][3]} (Azure) · {DB["In-memory (Redis)"][4]} (Google Cloud)')],
 'B8': [cloudroom('Queues and pub/sub', 'A message or event', 'Queued, or fanned out to subscribers', 'Delivered messages')],
 'B10': [cloudroom('Object storage', 'A file', 'Stored durably by the provider', 'An object with a key')],
 'B11': [R('Vector search: ' + f'{DB["Vector search"][2]} (AWS) · {DB["Vector search"][3]} (Azure) · {DB["Vector search"][4]} (Google Cloud)',
           'AWS (D2), Google Cloud (G2, G3), Anthropic (A3)', 'An embedding', 'Nearest vectors found', 'Similar items', 'alt: a managed vector store instead of running one yourself',
           'Search by meaning, managed for you.', 'You build, patch and scale it yourself.', ['4·db·Vector search'])],
 'B13': [cloudroom('Monitoring, logs, traces', 'Telemetry', 'Stored, queried and alerted on', 'Dashboards and alerts')],
 'aE': [cloudroom('Claude model hosting', 'A model call', 'The provider hosts the model', 'A response')],
 'OPS1': [cloudroom('CI/CD', 'A commit', 'Build, test and deploy pipeline runs', 'A release')],
}
# Database: the one combined "data model" room becomes the official database types (7 here; Vector lives in Search index, In-memory in Cache)
def dbcloud(name):
    r = DB[name]
    return R(f'{name.split(" (")[0].split(":")[0]}: {r[2]} (AWS) · {r[3]} (Azure) · {r[4]} (Google Cloud)', 'AWS (D2), Azure (Z4), Google Cloud (G3)', 'Data', 'Stored in the provider\'s managed database',
             'A managed database of this type', 'alt: a managed cloud service instead of running it yourself', CLOUD_WHY, CLOUD_WO, [])
def dbroom(name):
    r = DB[name]
    return R(name, 'AWS (D2), Azure (Z4), Google Cloud (G3)', 'Data and its queries',
             'Stored in this model', 'Queries that fit it', 'alt: choose the type that fits the data and its queries',
             'Each type fits a different shape of data and query.', 'The wrong type: slow queries, or the wrong guarantees.', ['4·db·' + name])
DBN = ('Relational (SQL): PostgreSQL, MySQL', 'Key-value', 'Document (MongoDB-style JSON)', 'Wide-column (Apache Cassandra)', 'Graph', 'Time-series')
DBTYPES = [dbroom(n) for n in DBN]
CLOUD['B9'] = [dbcloud(n) for n in DBN]
LANG_PTS = {
 'JavaScript on Node.js 22': ('alt: services that mostly wait on I/O (APIs, chat, agents, MCP servers)', 'Non-blocking I/O handles many waiting calls; the agent framework and MCP servers share one runtime.', 'CPU-heavy work blocks the single event loop.', 'Source code', 'Node runs it on one event loop'),
 'TypeScript': ('alt: the same Node runtime, when types matter', 'Types catch wrong tool arguments and state shapes before the code runs.', 'Plain JavaScript: type mistakes show up only in production.', 'Typed source code', 'Compiled to JavaScript, then run on Node'),
 'Python': ('alt: AI, data, eval and ingestion work', 'The largest AI ecosystem; LangGraph and the Anthropic SDK exist in Python.', 'Slow for CPU-bound hot loops, and a second runtime beside Node services.', 'Source code', 'The Python interpreter runs it'),
 'Go': ('alt: small, fast, concurrent services', 'Compiles to one small binary; goroutines handle many requests with little memory.', 'Fewer agent frameworks than Python or TypeScript.', 'Source code', 'Compiled to a native binary'),
 'Java or Kotlin': ('alt: large enterprise services on the JVM', 'Mature libraries, tooling and teams; the common enterprise standard.', 'Heavy for a small function or CLI agent: slower start, more memory.', 'Source code', 'Compiled to bytecode, run on the JVM'),
 'Rust': ('alt: performance-critical, memory-safe components', 'Speed close to C with memory safety checked at compile time.', 'Slower to write and change; iterating on prompts and tools takes longer.', 'Source code', 'Compiled to a native binary'),
}
LANGS = dict(id='lang', n='Code and languages', src='Common terms', cat='lang', idx=[], rooms=[
    R(n, 'Common term', LANG_PTS[n][3], LANG_PTS[n][4], 'A running service', LANG_PTS[n][0], LANG_PTS[n][1], LANG_PTS[n][2], ['4·lang·' + n],
      m='Index note: ' + LG[n][1]) for n in LG])
def t5room(name, i, run, out, w, wo, m=''):
    r = T5[name]
    return R(name, 'Index table 5 sources', i, run, out, w, r[1] + '.', wo, ['5·' + name], m)
MODELS = dict(id='models', n='Models', src='Anthropic, OpenAI, Google, xAI, Hugging Face', cat='model', idx=[], rooms=[
    t5room('Frontier models (API)', 'A prompt', 'A vendor\'s hosted model answers', 'A response', 'alt: hosted by the vendor', 'No model to call.'),
    t5room('Open-weight models', 'A prompt', 'A model you host answers (for example with Ollama)', 'A response', 'alt: hosted by you', 'Every call leaves your network.')])
ECO = dict(id='eco', n='Agent ecosystem', src='Index table 5 sources', cat='model', idx=[], rooms=[
    t5room('Agent frameworks and SDKs', 'Your agent design', 'The framework runs the loop, tools and state', 'A working agent', 'alt: a framework instead of a hand-written loop', 'You write the loop, tools and state yourself.'),
    t5room('Ready-made agents', 'A task', 'A vendor\'s finished agent does it', 'A result', 'alt: use an agent instead of building one', 'You build every agent yourself.',
           'Examples: ' + ' · '.join(o[0] for o in t5.OTHERS[:4])),
    t5room('Tool connectors (MCP servers)', 'A tool call', 'An MCP server reaches the system', 'Results', 'always', 'Custom integration code for every system.'),
    dict(t5room('Open-source agents', 'An incident', 'A community agent investigates', 'Findings', 'alt: adopt or study an open-source agent', 'No reference design to learn from.',
           'Examples: ' + ' · '.join(o[0] for o in t5.OTHERS[4:5])), n='Open-source agents (e.g. HolmesGPT, K8sGPT)')])
T6RUN = {
 '6·2': ('Each part gets only the rights it needs; privileged tokens are minimised and reviewed', 'Broad rights everywhere: one leak or one mistake reaches everything.'),
 '6·3': ('Unit, integration and system tests run on every change', 'Regressions reach users.'),
 '6·4': ('Capability and regression evals run before each release; a drop blocks it', 'Prompt or model changes ship untested and behaviour silently gets worse.'),
 '6·5': ('Model ids are pinned; replacements are tested before retirement', 'A retired or silently changed model breaks or changes answers.'),
 '6·6': ('Prompts and config are reviewed and versioned with the code', 'Unreviewed prompt edits with no history and no rollback.'),
 '6·7': ('Tokens, model and cost are recorded for every call', 'Cost is invisible until the bill arrives.'),
}
def t6room(key, n=None):
    r = T6[key]
    run, wo = T6RUN.get(key, (r[1], 'Not done: ' + r[5][0].lower() + r[5][1:] + '.'))
    return R(n or r[1], r[2], r[3], run, r[4], 'always', r[5] + '.', wo, [key])
DELIVERY = dict(id='OPS1', n='Delivery', col='#F472B6', pos=(1.4, -1.6), equip='AWS: AWS CodePipeline, AWS CodeBuild, AWS CodeDeploy, AWS CloudFormation, Amazon ECR, AWS AppConfig | Azure: Azure DevOps (Azure Pipelines), GitHub Enterprise, Bicep, Azure Container Registry | Google Cloud: Cloud Build, Cloud Deploy, Infrastructure Manager, Artifact Registry | Self-managed or other: GitHub Actions, GitLab CI/CD, Jenkins, Argo CD, Flux, Terraform, Pulumi, Docker, Docker Compose, Helm, SonarQube, Playwright, k6, Snyk, Trivy, GitHub Advanced Security, Wiz, LaunchDarkly, npm and PyPI', floors=[
    dict(id='brr', n='Build, release, run', src='Twelve-Factor', cat='ops', idx=[], rooms=[
        R('Build, release, run (V)', 'Twelve-Factor', 'Code', 'Build, then release with config, then run', 'A versioned release', 'always',
          'Every release is reproducible and can be rolled back.', 'Changes go live untracked.', ['2·16']),
        R('Config (III) · Dependencies (II)', 'Twelve-Factor', 'Settings and libraries', 'Config from the environment; dependencies declared and pinned', 'The same build in every environment',
          'always', 'One build runs anywhere; secrets stay out of code.', 'Hard-coded settings and surprise library changes.', ['2·15']),
        t5room('Code and supply chain', 'Packages and repositories', 'Pinned versions and a lockfile', 'A known set of code', 'always', 'Silent behaviour changes from unpinned dependencies.')]),
    dict(id='gitops', n='GitOps', src='OpenGitOps (CNCF)', cat='ops', idx=[], rooms=[
        R('GitOps: declarative · versioned and immutable · pulled automatically · continuously reconciled', 'OpenGitOps (CNCF)', 'A change merged to the Git repository', 'An agent (Argo CD or Flux) pulls the desired state and reconciles the cluster to it', 'The running system matches Git; drift is corrected', 'alt: pull-based deployment instead of a pipeline pushing to the cluster', 'Git is the single record of what runs; every change is reviewed and can be rolled back.', 'Manual or push-based changes drift from what was reviewed, with no audit trail.', [])]),
    dict(id='iac', n='Infrastructure as code', src='AWS, HashiCorp', cat='ops', idx=[], rooms=[
        R('Infrastructure as code: declarative templates, plan then apply', 'AWS Well-Architected, HashiCorp', 'Template files in Git (Terraform, CloudFormation, Bicep)', 'A plan shows the change, then apply creates or updates the resources', 'Cloud resources that match the code',
          'always', 'Every environment is built the same way, reviewed and repeatable.', 'Resources clicked by hand: drift, no review, no rebuild after a disaster.', [])]),
    dict(id='images', n='Container images and registries', src='Docker, Open Container Initiative (OCI), Helm', cat='ops', idx=[], rooms=[
        R('Build an image · push to a registry · deploy with a Helm chart', 'Docker, OCI, Helm', 'Code and a Dockerfile', 'An image is built, tagged, pushed to the registry and deployed by its chart', 'A versioned image running in the cluster',
          'if: the service runs in containers', 'The same image runs in every environment.', 'Works on one machine only; nobody knows which version runs.', [])]),
    dict(id='secscan', n='Security scanning', src='OWASP', cat='ops', idx=[], rooms=[
        R('Static application security testing (SAST) · Software composition analysis (SCA) · image scanning', 'OWASP', 'Code, dependencies and images', 'Scanned for flaws and known vulnerabilities (CVEs) in the pipeline', 'Pass, or the build is blocked',
          'always', 'Vulnerable code and libraries are found before release.', 'A known vulnerability ships to production.', [])]),
    dict(id='flags', n='Feature flags', src='AWS AppConfig, Pete Hodgson (Feature Toggles, martinfowler.com)', cat='ops', idx=[], rooms=[
        R('Feature toggles (feature flags) · gradual rollout', 'Pete Hodgson (martinfowler.com), AWS AppConfig', 'A new feature, deployed but off', 'Turned on for a few users, then more; turned off at once if it misbehaves', 'A safe release with a kill switch',
          'if: a risky change needs a gradual rollout', 'Release and deploy are separate: no redeploy to switch a feature off.', 'Every change reaches every user at once; rollback needs a redeploy.', [])]),
    dict(id='deploy', n='Deployment and least privilege', src='Kubernetes (K1), Twelve-Factor, AWS', cat='ops', idx=[], rooms=[t6room('6·2', 'Least privilege')]),
    dict(id='test', n='Testing', src='Google SRE', cat='ops', idx=[], rooms=[t6room('6·3', 'Unit · Integration · System tests')]),
    dict(id='evalgate', n='Evals as the release gate', src='Anthropic (A4), OpenAI (O1)', cat='ops', idx=[], rooms=[t6room('6·4', 'Capability and regression evals'),
        t5room('Datasets and eval assets', 'Real cases and benchmarks', 'Turned into eval tasks', 'An eval set', 'always', 'Nothing to measure an agent against.')]),
    dict(id='lifecycle', n='Model lifecycle', src='Anthropic (R6)', cat='ops', idx=[], rooms=[t6room('6·5', 'Pinned models · planned migration')]),
    dict(id='versioning', n='Prompt and config versioning', src='Twelve-Factor', cat='ops', idx=[], rooms=[t6room('6·6', 'Prompts versioned with the code')])])
COST = dict(id='cost', n='Cost per run', src='Anthropic (R7, A1)', cat='ops', idx=[], rooms=[t6room('6·7', 'Spend per run, logged per call')])
GOVERN_RULES = [dict(id='G1', n='AI regulation (EU AI Act: 4 levels of risk)', src='European Commission', applies='the whole system', idx=['6·8'], note=T6['6·8'][5]),
                dict(id='G2', n='AI management system (ISO/IEC 42001 · NIST AI RMF)', src='ISO/IEC, NIST', applies='the whole organisation', idx=['6·9'], note=T6['6·9'][5])]
INTEROP = dict(n='Agent interoperability: MCP (agent-to-tool) · Agent2Agent (A2A) protocol (agent-to-agent)', idx=['5·Agent interoperability'], src='MCP, Linux Foundation')
ALL_ROWS = (['4·cloud·' + n for n in CL] + ['4·db·' + n for n in DB] + ['4·lang·' + n for n in LG] + ['5·' + n for n in T5] + list(T6))

# ---- frontend frameworks and mobile (Client building), analytics storage (Data processing), IT service management (Observability) ----
def P(n, src, i, run, out, w, y, wo, m=''): return R(n, src, i, run, out, w, y, wo, [], m)
FRONT = dict(id='front', n='Web frameworks', src='Official framework docs', cat='lang', idx=[], rooms=[
    P('React', 'React (Meta)', 'Components and state', 'Renders the UI from components; updates only what changed', 'An interactive web UI', 'alt: the default choice for most web apps',
      'The largest ecosystem; a UI library you combine with your own choices for routing and data.', 'You must pick routing, data and build tools yourself.'),
    P('Angular', 'Angular (Google)', 'Components, services and modules', 'A full framework renders the UI with built-in routing, forms and HTTP', 'An interactive web UI', 'alt: large enterprise apps that want one opinionated framework',
      'Everything built in and TypeScript first: big teams follow one structure.', 'Heavier and slower to learn for a small app.'),
    P('Vue.js', 'Vue.js', 'Components and reactive state', 'Renders the UI; reactive data updates the view', 'An interactive web UI', 'alt: small to mid-size apps that want a gentle learning curve',
      'Easy to start, can grow from one page to a full app.', 'Smaller enterprise ecosystem than React or Angular.'),
    P('Next.js', 'Next.js (Vercel)', 'React pages and server code', 'Renders pages on the server or at build time, then hydrates React in the browser', 'Fast first load and search-friendly pages', 'alt: React apps that need server rendering or SEO',
      'Server rendering, routing and APIs on top of React in one framework.', 'Extra server to run; overkill for a small internal tool.')])
MOBILE = dict(id='mobile', n='Mobile', src='Apple, Google, Meta, Flutter', cat='lang', idx=[], rooms=[
    P('Native: Swift (iOS) · Kotlin (Android)', 'Apple, Google', 'App code for one platform', 'Built with the platform SDK', 'A native app', 'alt: best performance and full device access',
      'Full platform features and the best performance.', 'Two codebases and two teams.'),
    P('Cross-platform: React Native · Flutter', 'Meta, Google', 'One codebase', 'Built for iOS and Android from the same code', 'Two apps from one codebase', 'alt: one team for both platforms',
      'One codebase, faster delivery.', 'Some platform features need native code anyway.')])
ANALYTICS = dict(id='analytics', n='Analytics storage', src='AWS, Databricks', cat='app', idx=[], rooms=[
    P('Data warehouse', 'AWS', 'Cleaned, structured data', 'Loaded into tables built for analytic SQL', 'Fast reports and dashboards', 'alt: structured data for BI and reporting',
      'Fast SQL over large structured data.', 'Analysts query the production database and slow it down.'),
    P('Data lake', 'AWS', 'Raw data of any format', 'Stored cheaply in object storage, structure applied when read', 'All data kept for later analysis and ML', 'alt: raw, varied data kept cheaply',
      'Keeps everything, cheaply, in its original form.', 'Without governance it becomes a swamp nobody can trust.'),
    P('Lakehouse', 'Databricks', 'Data in open table formats on object storage', 'Warehouse features (transactions, schema, SQL) on top of the lake', 'One copy for BI and ML', 'alt: one platform for BI and ML',
      'One copy of the data serves reports and machine learning.', 'Two systems and copies drift apart.')])
ITSM = dict(id='itsm', n='IT service management (ITIL 4)', src='ITIL 4 (PeopleCert)', cat='ops', idx=[], rooms=[
    P('Incident management', 'ITIL 4', 'An alert', 'An incident is opened, assigned and worked to resolution', 'Service restored, with a record', 'always',
      'Every outage has an owner, a priority and a record.', 'Alerts are seen by nobody, or by everyone, and nothing is tracked.'),
    P('Change enablement', 'ITIL 4', 'A proposed change (a release or a high-risk action)', 'Assessed and authorised; risky changes need approval', 'An approved change, with a record', 'if: the change carries risk',
      'Risky changes are reviewed and can be traced.', 'Unreviewed changes cause most outages, with no trail.'),
    P('Service configuration management (CMDB)', 'ITIL 4', 'Services, their parts and how they connect', 'Recorded as configuration items and relationships', 'A trusted map of what depends on what', 'always',
      'Shows what an incident or a change will affect.', 'Impact is guessed during every incident.')])

# ---- Architecture practice: how an architect works (interview method and enterprise architecture) ----
ARCH = dict(id='OPS2', n='Architecture practice', col='#F9A8D4', pos=(0, -1.6),
  equip='Diagrams: Structurizr (C4), draw.io, Archi (ArchiMate) | Reviews: AWS Well-Architected Tool, Azure Well-Architected Review, Google Cloud Architecture Framework | Governance: AWS Control Tower, AWS Organizations (SCPs), Azure Policy, Google Cloud Organization Policy, Open Policy Agent | EA repositories: SAP LeanIX, Ardoq',
  floors=[
  dict(id='req', n='Requirements and estimation', src='ISO/IEC 25010, Google', cat='ops', idx=[], rooms=[
    P('Functional and non-functional requirements (quality characteristics, ISO/IEC 25010)', 'ISO/IEC 25010', 'A business problem', 'What the system must do, and how well: performance, reliability, security, maintainability', 'Requirements that drive the design',
      'always', 'The design answers the real need; quality targets are explicit.', 'A design that works but is too slow, unsafe or costly.'),
    P('Back-of-the-envelope capacity estimation', 'Jeff Dean (Google), "Numbers everyone should know"', 'Users, requests, data sizes', 'Rough arithmetic for requests per second, storage and bandwidth', 'The scale the design must handle',
      'always', 'You size the system before choosing parts.', 'Over-built or under-built systems.')]),
  dict(id='decide', n='Design and decisions', src='SEI, c4model.com, Michael Nygard, AWS, Azure', cat='ops', idx=[], rooms=[
    P('C4 model: context, containers, components, code', 'Simon Brown (c4model.com)', 'The design', 'Drawn at four zoom levels', 'Diagrams each audience can read',
      'always', 'Executives, architects and developers each get the right level.', 'One crowded diagram nobody reads.'),
    P('Architecture Tradeoff Analysis Method (ATAM)', 'SEI, Carnegie Mellon University', 'Quality attribute scenarios', 'The design is checked against them; trade-offs and risks are named', 'Known risks and trade-offs',
      'if: a significant design needs review', 'Trade-offs are made on purpose, not discovered in production.', 'Hidden trade-offs surface as outages.'),
    P('Architecture decision records (ADRs)', 'Michael Nygard; AWS Prescriptive Guidance; Azure Well-Architected', 'A significant decision', 'Context, decision and consequences written down', 'A decision log',
      'always', 'Later readers know why, not only what.', 'Decisions are re-argued and their reasons lost.'),
    P('Well-Architected review', 'AWS Well-Architected Tool, Azure Well-Architected Review', 'A workload', 'Checked against the framework pillars', 'Risks and an improvement plan',
      'if: before launch and at regular intervals', 'Gaps are found against a shared standard.', 'Each team judges quality its own way.')]),
  dict(id='ea', n='Enterprise architecture', src='The Open Group, AWS, Microsoft, Google Cloud', cat='ops', idx=[], rooms=[
    P('TOGAF Architecture Development Method (ADM)', 'The Open Group (TOGAF Standard)', 'Business goals and the current landscape', 'Phases from vision through business, data, application and technology architecture to migration planning', 'A target architecture and a roadmap',
      'if: change spans many systems or teams', 'Business and technology change move together.', 'Projects optimise locally and the landscape drifts.'),
    P('ArchiMate modelling language', 'The Open Group', 'Business, application and technology elements', 'Modelled with one notation and their relationships', 'Views that connect strategy to systems',
      'if: the enterprise landscape must be modelled', 'One shared language for the whole landscape.', 'Every team draws boxes differently.'),
    P('Cloud adoption framework: AWS CAF · Microsoft Cloud Adoption Framework · Google Cloud Adoption Framework', 'AWS, Microsoft, Google Cloud', 'An organisation moving to the cloud', 'Guidance across business, people, governance, platform, security and operations', 'A cloud adoption plan',
      'if: an organisation adopts or scales the cloud', 'Adoption covers people and governance, not only technology.', 'Technology moves; skills, governance and cost control lag.')]),
  dict(id='found', n='Cloud foundation and governance', src='AWS, Azure, Google Cloud, CNCF', cat='ops', idx=[], rooms=[
    P('Landing zone: AWS Control Tower · Azure landing zones · Google Cloud landing zones', 'AWS, Microsoft, Google Cloud', 'A new cloud estate', 'Accounts or subscriptions, networking, identity and logging set up to a standard', 'A governed starting point for every workload',
      'always', 'Every team starts secure and consistent.', 'Each team builds its own foundation, with gaps.'),
    P('Policy as code: Open Policy Agent · Azure Policy · AWS SCPs · Organization Policy', 'CNCF, Microsoft, AWS, Google Cloud', 'Rules for resources', 'Written as code and enforced automatically', 'Non-compliant resources blocked or flagged',
      'always', 'Rules are enforced the same way everywhere.', 'Rules live in documents nobody checks.')])])
