import sys; sys.path.insert(0,'.')
from common import *
from generic import rca
N=True
SRC4 = [
 ("G2","Google Cloud, Compare AWS and Azure services to Google Cloud","https://docs.cloud.google.com/docs/get-started/aws-azure-gcp-service-comparison"),
 ("Z2","Microsoft, AWS to Azure services comparison","https://learn.microsoft.com/en-us/azure/architecture/aws-professional/services"),
 ("Z4","Microsoft, Relational and NoSQL databases on Azure and AWS","https://learn.microsoft.com/en-us/azure/architecture/aws-professional/databases"),
 ("Z3","Microsoft, Azure Cache for Redis retirement FAQ","https://learn.microsoft.com/en-us/azure/azure-cache-for-redis/retirement-faq"),
 ("D2","AWS, Databases (purpose-built database types)","https://aws.amazon.com/products/databases/"),
 ("G3","Google Cloud, Databases","https://cloud.google.com/products/databases"),
 ("G4","Google Cloud, Bigtable overview","https://docs.cloud.google.com/bigtable/docs/overview"),
 ("R5","Anthropic, Claude Code feature availability by model provider","https://code.claude.com/docs/en/feature-availability"),
 ("Z1","Azure Architecture Center, Cloud design patterns","https://learn.microsoft.com/en-us/azure/architecture/patterns/"),
 ("W2","AWS Well-Architected Framework","https://docs.aws.amazon.com/wellarchitected/latest/framework/the-pillars-of-the-framework.html"),
 ("F1","The Twelve-Factor App","https://12factor.net/"),
 ("D1","Dynatrace, Root cause analysis","https://docs.dynatrace.com/docs/dynatrace-intelligence/root-cause-analysis"),
 ("A3","Anthropic, Effective context engineering","https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"),
 ("T1","OpenTelemetry, GenAI semantic conventions","https://github.com/open-telemetry/semantic-conventions-genai"),
 ("DC","Our design choice, not from a source",""),
]
# (concept, link: table row + source of the names, AWS, Azure, Google Cloud, on, off)
CLOUD = [
 ("Claude model hosting","2·11 Backing services · names: R5","Amazon Bedrock; Claude Platform on AWS","Microsoft Foundry","Google Cloud's Agent Platform",
  [("Anthropic API direct","DC")],[("Claude through your cloud","same models under your cloud agreement","R5",N)]),
 ("Object storage","2·17 Reliability and recovery · G2","AWS Simple Storage Service (S3)","Azure Blob Storage","Cloud Storage",
  [("Local run folders","DC")],[("Object storage for run files","durable, shared audit trail","W2",N)]),
 ("Load balancing","2·2 Load balancing · G2","Elastic Load Balancing; AWS Application Load Balancer","Azure Load Balancer","Cloud Load Balancing",
  [("None: single instance","DC")],[("Managed load balancer","more than one instance","W2",N)]),
 ("API gateway","2·3 API gateway · G2, Z2","Amazon API Gateway","Azure API Management","API Gateway",
  [("None: local app","DC")],[("Managed gateway","TLS, auth, limits at the edge","Z1",N)]),
 ("Cache (Redis)","2·9 Caching · G2, Z4","Amazon ElastiCache","Azure Managed Redis (Z3, Z4)","Memorystore",
  [("None: evidence read live","DC")],[("Managed Redis","would serve stale telemetry as proof","Z1")]),
 ("Queues and pub/sub","2·8 Concurrency and messaging · G2","Amazon SQS (queue); Amazon Kinesis Data Streams, Amazon MQ (pub/sub)","Azure Service Bus; Azure Queue Storage","Cloud Tasks (queue); Pub/Sub",
  [("None: synchronous runs","DC")],[("Managed queue","absorb bursts of runs","Z1",N)]),
 ("Workflow orchestration","2·8 Concurrency and messaging · G2, Z2","AWS Step Functions","Azure Logic Apps","Workflows",
  [("LangGraph state machine in process","DC")],[("Managed workflow service","for long, multi-service flows","DC")]),
 ("Serverless containers","2·7 Stateless processes · G2","AWS App Runner; AWS Fargate","Azure Container Apps; Azure Container Instances","Cloud Run",
  [("Laptop or VM process","DC")],[("Serverless container per run","simplest hosting for a stateless run","F1",N)]),
 ("Managed Kubernetes","6·2 Deployment and least privilege · G2","Amazon Elastic Kubernetes Service (EKS)","Azure Kubernetes Service (AKS)","Google Kubernetes Engine (GKE)",
  [("None","DC")],[("Managed Kubernetes","once many services share a platform","DC")]),
 ("Functions","2·7 Stateless processes · G2","AWS Lambda","Azure Functions","Cloud Run functions",
  [("None","DC")],[("Functions","short calls; our runs hold MCP child processes","DC")]),
 ("Secrets and keys","2·15 Config and dependencies · G2","AWS Secrets Manager; AWS Key Management Service (KMS)","Azure Key Vault","Secret Manager; Cloud Key Management Service (Cloud KMS)",
  [("Environment file, git-ignored","F1")],[("Managed secrets store","rotation and access audit","W2",N)]),
 ("Identity and access","2·4 Identity and access management · G2, Z2","AWS IAM; IAM Identity Center","Microsoft Entra ID; Azure RBAC (Z2)","Identity and Access Management (IAM)",
  [("Scoped token per backing service","DC")],[("Single sign-on for users","shared use","Z1",N)]),
 ("Monitoring, logs, traces","2·14 Monitoring and SLOs · G2","Amazon CloudWatch; CloudWatch Logs; AWS Application Signals","Azure Monitor; Azure Monitor Logs; Application Insights","Cloud Monitoring; Cloud Logging; Cloud Trace",
  [("Run files with OTel names","T1")],[("OTLP export to Dynatrace","your existing observability platform","T1",N),("Cloud-native monitoring","a second tool to watch","DC")]),
 ("CI/CD","2·16 Build, release, run · G2","AWS CodePipeline; AWS CodeBuild; AWS CodeDeploy","Azure DevOps; GitHub Enterprise","Cloud Build",
  [("Tests and evals run by hand","DC")],[("Pipeline with test and eval gate","block bad releases","W2",N)]),
 ("CDN","2·1 Client · G2","Amazon CloudFront","Azure Front Door","Cloud CDN",
  [("None: no web UI","DC")],[("CDN","only with a public web UI","DC")]),
 ("Web application firewall","2·18 Security and AI risk management · G2","AWS WAF","Azure Web Application Firewall (WAF)","Google Cloud Armor",
  [("None: not internet-facing","DC")],[("WAF","if exposed to the internet","W2",N)]),
]
DBS = [
 ("Relational (SQL): PostgreSQL, MySQL","2·10 Data consistency: CAP theorem · D2, Z4, G3","Amazon RDS; Amazon Aurora","Azure SQL Database; Azure Database for PostgreSQL; Azure Database for MySQL","Cloud SQL; AlloyDB for PostgreSQL; Spanner",
  [("None: systems of record hold the data","DC")],[("PostgreSQL for a run index and decisions","ACID, SQL over runs once shared","D2",N)]),
 ("Key-value","D2, Z4, G2","Amazon DynamoDB","Azure Cosmos DB for NoSQL; Azure Table Storage","Bigtable",
  [("None","DC")],[("Key-value store","for high-traffic lookups we do not have","D2")]),
 ("Document (MongoDB-style JSON)","D2, Z4, G3","Amazon DocumentDB (with MongoDB compatibility)","Azure DocumentDB; Azure Cosmos DB for MongoDB","Firestore; Firestore with MongoDB compatibility",
  [("JSON files per run","DC")],[("Document database","flexible JSON at scale; not needed yet","D2")]),
 ("Wide-column (Apache Cassandra)","D2, Z4, G4","Amazon Keyspaces (for Apache Cassandra)","Azure Cosmos DB for Apache Cassandra; Azure Managed Instance for Apache Cassandra","Bigtable (sorted key-value map, thousands of columns)",
  [("None","DC")],[("Cassandra-style store","huge write-heavy data; we store none","D2")]),
 ("In-memory (Redis)","2·9 Caching · D2, Z4, G3","Amazon ElastiCache; Amazon MemoryDB","Azure Managed Redis (MemoryDB: no direct equivalent)","Memorystore",
  [("None","DC")],[("In-memory store","caching and sessions; evidence must be live","Z1")]),
 ("Graph","D2, Z4, G3","Amazon Neptune","Azure Cosmos DB for Apache Gremlin","Spanner Graph",
  [("None","DC")],[("Graph database","topology already lives in Dynatrace","D1")]),
 ("Time-series","D2","Amazon Timestream","—","—",
  [("None","DC")],[("Time-series database","metrics already live in Dynatrace","D1")]),
 ("Vector search","D2, G2, G3 · A3","Amazon Aurora (pgvector); Amazon DynamoDB; Amazon Neptune Analytics","Azure AI Search","AlloyDB AI; vector search in Cloud SQL, Memorystore, Bigtable, Firestore",
  [("None: live retrieval instead","A3")],[("Vector index","a copy of the proof that goes stale","A3")]),
]
LANGS = [
 ("JavaScript on Node.js 22","Non-blocking I/O for many waiting calls; LangGraph.js and the MCP TypeScript SDK run on Node",
  [("One runtime for agent and MCP servers","DC")],[]),
 ("TypeScript","Same runtime, with types for tool schemas and state",
  [],[("TypeScript","adds compile-time checks","DC",N)]),
 ("Python","Largest AI ecosystem; LangGraph and the Anthropic SDK exist in Python",
  [],[("Python","splits runtime from the Node MCP servers","DC")]),
 ("Go","GitHub's official MCP server is written in Go; strong for concurrent services",
  [],[("Go","fewer agent frameworks","DC")]),
 ("Java or Kotlin","Common enterprise standard",
  [],[("Java or Kotlin","heavy for a single CLI agent","DC")]),
 ("Rust","Speed and memory safety",
  [],[("Rust","slower to iterate on prompts and tools","DC")]),
]
W=2000; X0=40; widths=[240,270,290,290,330,440]; GAP=10
xs=[X0]
for w in widths[:-1]: xs.append(xs[-1]+w+GAP)
LH=18; PAD=13; o=[]; y=150
heads=[('Concept · table row · sources','#3C3489'),('AWS','#633806'),('Azure','#0C447C'),('Google Cloud','#27500A'),('Official options · when to use','#085041'),('Avoid: anti-patterns','#2C2C2A')]
for i,(h,c) in enumerate(heads): o.append(text(xs[i]+12,y-14,h,13.5,c,bold=True))
def cellrows(s,w): return wrap(s,w)
def gen4(r):
    name,link,aws,az,gcp,on,off=r
    items=[(x[0],x[1] if len(x)>2 else '',x[-2] if len(x)>2 else x[1]) for x in off]
    opts=[(n,tag) for n,tag in [(x[0],x[1]) for x in on] if not rca(n) and tag!='DC']+[(n+(': '+why if why and not rca(why) else ''),tag) for n,why,tag in [(x[0],x[1],x[2]) for x in off] if not rca(n)]
    return (name,link,aws,az,gcp,opts,[])
def row(name,link,aws,az,gcp,on,off):
    nm=wrap(name,widths[0],8.9); cells=[cellrows(a,widths[k+1]) for k,a in enumerate([aws,az,gcp])]
    onr=card_lines(on,[],widths[4]); offr=[x for x in card_lines([],off,widths[5]) if x[0]!='offhead']
    n=max(len(nm)+len(wrap(link,widths[0],6.6))*15//18+1,*[len(c) for c in cells],len(onr),len(offr) or 1); h=n*LH+PAD*2-2
    f,s,t,st=C['purple']; o.append(f'<rect x="{xs[0]}" y="{y}" width="{widths[0]}" height="{h}" rx="8" fill="{f}" stroke="{s}"/>')
    yy=y+PAD+11
    for l in nm: o.append(text(xs[0]+12,yy,l,13.5,t,bold=True)); yy+=18
    for l in wrap(link,widths[0],6.6): o.append(text(xs[0]+12,yy-2,l,11.5,MUTED)); yy+=15
    for k,cl in enumerate(cells):
        c=C[['amber','blue','green'][k]]; o.append(f'<rect x="{xs[k+1]}" y="{y}" width="{widths[k+1]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}"/>')
        for j,l in enumerate(cl): o.append(text(xs[k+1]+12,y+PAD+10+j*LH,l,12.5,c[2] if l!='—' else MUTED))
    c=C['teal']; o.append(f'<rect x="{xs[4]}" y="{y}" width="{widths[4]}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}" stroke-width="1.3"/>')
    for j,(k,b,tag,bo,nx) in enumerate(onr): o.append(tag_line(xs[4]+12,y+PAD+10+j*LH,b,tag,c[2]))
    o.append(f'<rect x="{xs[5]}" y="{y}" width="{widths[5]}" height="{h}" rx="8" fill="#F6F5F1" stroke="#888780" stroke-dasharray="5 4"/>')
    for j,(k,b,tag,bo,nx) in enumerate(offr): o.append(tag_line(xs[5]+12,y+PAD+10+j*LH,b,tag,'#4A4945',bold_prefix=bo,nxt=nx))
    return h
def group(t):
    global y
    o.append(text(X0,y+18,t,15.5,'#2C2C2A',bold=True)); o.append(f'<line x1="{X0}" y1="{y+28}" x2="{W-40}" y2="{y+28}" stroke="#B4B2A9"/>'); y+=40
group('Cloud services: the same concept on each cloud (names as on the official comparison pages)')
for r in CLOUD: y+=row(*gen4(r))+10
group('Databases: type, managed service per cloud (names from each cloud\'s own catalogue)')
for r in DBS: y+=row(*gen4(r))+10
group('Programming languages and runtime')
lw=widths[1]+widths[2]+widths[3]+2*GAP
for name,fit,on,off in LANGS:
    on,off=[],[]
    fl=wrap(fit,lw); onr=card_lines(on,[],widths[4]); offr=[x for x in card_lines([],off,widths[5]) if x[0]!='offhead']
    n=max(len(fl),len(onr) or 1,len(offr) or 1,1); h=n*LH+PAD*2-2
    f,s,t,st=C['purple']; o.append(f'<rect x="{xs[0]}" y="{y}" width="{widths[0]}" height="{h}" rx="8" fill="{f}" stroke="{s}"/>'); o.append(text(xs[0]+12,y+PAD+11,name,13.5,t,bold=True))
    c=C['gray']; o.append(f'<rect x="{xs[1]}" y="{y}" width="{lw}" height="{h}" rx="8" fill="{c[0]}" stroke="{c[1]}"/>')
    for j,l in enumerate(fl): o.append(text(xs[1]+12,y+PAD+10+j*LH,l,12.5,'#2C2C2A'))
    c=C['teal']; o.append(f'<rect x="{xs[4]}" y="{y}" width="{widths[4]}" height="{h}" rx="8" fill="{c[0] if on else "#FFFFFF"}" stroke="{c[1]}" stroke-width="1.3"/>')
    if not on: o.append(text(xs[4]+12,y+PAD+10,'When, why and when not: see the atlas room',12.5,MUTED,italic=True))
    for j,(k,b,tag,bo,nx) in enumerate(onr): o.append(tag_line(xs[4]+12,y+PAD+10+j*LH,b,tag,c[2]))
    o.append(f'<rect x="{xs[5]}" y="{y}" width="{widths[5]}" height="{h}" rx="8" fill="#F6F5F1" stroke="#888780" stroke-dasharray="5 4"/>')
    if not off: o.append(text(xs[5]+12,y+PAD+10,'None named',12.5,MUTED,italic=True))
    for j,(k,b,tag,bo,nx) in enumerate(offr): o.append(tag_line(xs[5]+12,y+PAD+10+j*LH,b,tag,'#4A4945',bold_prefix=bo,nxt=nx))
    y+=h+10
y+=14; o.append(text(X0,y,'Sources',14,'#2C2C2A',bold=True))
for i,(k,t,u) in enumerate(SRC4):
    o.append(f'<text x="{X0+(i%3)*640}" y="{y+22+(i//3)*20}" font-size="12.5"><tspan font-weight="bold" fill="#2C2C2A">{k}</tspan><tspan fill="#5F5E5A" dx="8">{e(t)}</tspan></text>')
y+=22+((len(SRC4)+2)//3)*20+6
o.append(text(X0,y,'"—" = not named on that cloud\'s official comparison or catalogue page. Comparison pages list comparable services, not exact equivalents [G2, Z4].',12.5,MUTED,italic=True))
H=y+30
hdr=(text(X0,40,'4 · Cloud, databases and languages: same concepts on AWS, Azure and Google Cloud',22,'#2C2C2A',bold=True)
     +text(X0,66,'Each system design concept from table 2 mapped to its managed service on each cloud, with the official options and when to use them. Generic: no use case.',13.5,'#5F5E5A')
     +text(X0,88,'Pick services for the next agentic app: same concept, the cloud you run on. "2·9" = table 2, row 9, same name; "6·2" = table 6.',13.5,'#5F5E5A')
     +f'<text x="{W-40}" y="112" font-size="12.5" text-anchor="end"><tspan fill="{NEXT}" font-weight="bold">next</tspan><tspan fill="#5F5E5A" dx="6">= worth adding later</tspan><tspan fill="{MUTED}" dx="16">[tag] = source</tspan></text>')
open('/home/claude/out/v2/4-cloud-db-languages.svg','w').write(svg_doc(W,H,hdr+''.join(o),defs=False)); print(H)
