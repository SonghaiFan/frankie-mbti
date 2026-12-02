"""Editorial MBTI introduction: one App visual, then the story of its claim graph."""
import hashlib, html, re, shutil
H=html.escape
REPO='https://github.com/SonghaiFan/frankie-mbti/blob/main/'

def cite(path,label):
 return f'<a href="{REPO+path}">{label}</a>'

COPY={
'en':{
 'title':'Four letters.\nMany perspectives.','intro':'Explore sixteen types, then follow the observations, contexts, and sources connected to them.','open':'Open MBTI',
 'nav':['The idea','The graph','Under the hood'], 'capture':'The real INFP stage in Frankie MBTI. The App is where the exploration happens.',
 'opening':'A type begins a conversation.\nThe context keeps it open.',
 'opening_body':'A four-letter code is a compact starting point. A description has more to say: who is it about, in which situation, and where did the observation come from? Those questions lead into the quieter part of Frankie MBTI: the way its collection is organised.',
 'one_title':'Begin with an observation.',
 'one_a':'A personality description often sounds complete when it stands alone. Place it beside its source and situation, and it becomes something you can examine. In this project, an individual statement is stored as a Claim. Its subject can be a type or a group; contexts, traits and cognitive-function references can be attached separately.',
 'one_b':'Consider the bundled record c004-01. It describes a way FJ types respond to other people’s feelings. The record names friendship and social situations, points to source #004, and connects to Fe with the annotation “contextual”. These are the collection’s own relationships, preserved around one authored perspective.',
 'one_cite':'Read the record and its schema:',
 'two_title':'Give the connections a place.',
 'two_a':'Neo4j is a graph database: it stores entities as nodes and named relationships between them. A relationship can carry properties of its own. Here, that vocabulary fits the material closely. One observation can point to a source, concern a group, belong to a context, and reference a function at the same time.',
 'two_cite':'Graph concepts:', 'two_b':'The migration script makes these connections explicit. The small map below selects four relationships from the actual c004-01 record: one observation, connected to its source, group, context and function.',
 'claim':'An observation about FJ','claim_kind':'Claim · c004-01','source':'Source #004','source_sub':'Catalogue number + title','group':'FJ','group_sub':'Group','context':'Friendship','context_sub':'Context','function':'Fe','function_sub':'Function · evidence: contextual',
 'map_caption':'Selected relationships from c004-01. Its “social” context and trait links are omitted here to keep the path readable.',
 'provenance':'Source #004 currently means an entry in the collection’s title registry. The stored source fields are a number and a title. Following that link helps locate a perspective within the collection; it does not establish its truth or supply a verified original publication.',
 'three_title':'Follow a path.\nKeep its scope.',
 'three_a':'A graph becomes useful when a question crosses those connections. While reading INFJ, the service looks for observations directly about INFJ. It can also reach observations about FJ through the type’s group membership. The response keeps that second route labelled as group-inherited content.',
 'query_caption':'A pattern from the real claims query. The server supplies the type code as a parameter.',
 'three_b':'Direct observations come first. Group-level observations follow, with more specific groups ranked ahead of broader ones. A group description reaches the page with its route still attached, leaving the reader room to ask how well it fits an individual.',
 'four_title':'Two layers, one collection.',
 'four_a':'The familiar type profiles, groups, function stacks and pair readings are bundled with the App. Those core screens read local data. The perspectives layer has a different route: the browser asks a Next.js endpoint, and a server-side service reads the claim graph in Neo4j.',
 'flow':['Browser','Next.js route','Claim service','Neo4j or bundled claims'],
 'four_b':'When database configuration is absent, a session fails, or no graph records are returned, that service uses the bundled claim seeds. Source titles are attached from the bundled catalogue. The loaded set is then filtered by context, kind, keyword or function. Core browsing and the graph-backed perspective layer remain separate responsibilities.',
 'ending':'Relationships preserve a way to ask better questions. A source gives a statement a place in a collection. A context gives it a situation. A type gives the reader an entry point. The person remains more complex than the description.',
 'boundary':'The material is a collection of perspectives for reflection and discussion. It is not an official MBTI assessment or a measurement of an individual’s abilities or relationships.',
 'references':'Keep reading', 'refs':['The actual graph migration','The claim reader and local fallback','Neo4j’s graph model','How Cypher matches paths'],
},
'zh':{
 'title':'四个字母。\n多种观察角度。','intro':'从十六种类型进入，再沿着观点，看看它连接的情境、出处与不同的人。','open':'打开 MBTI',
 'nav':['背后的想法','认识图数据库','技术如何承接'],'capture':'Frankie MBTI 中真实的 INFP 类型舞台。探索，留在 App 里进行。',
 'opening':'一个类型，让对话开始。\n具体情境，让对话继续。',
 'opening_body':'四个字母，是一个简洁的入口。一段描述还有更多值得追问的事：它在谈谁，在什么情境下，又来自哪里？这些问题，通向 Frankie MBTI 较少被看见的一面：这份资料如何被组织起来。',
 'one_title':'从一条观察开始。',
 'one_a':'一段人格描述，单独读来往往像一个完整结论。把出处与情境放回旁边，它就成为一条可以细读的观察。在这个项目中，一条独立陈述存为 Claim，也就是“观点”。它可以谈某个类型或组别；情境、特征与认知功能的联系，则分别保留。',
 'one_b':'例如内置记录 c004-01，描述 FJ 如何回应他人的情绪。它标注了“友情”和“社交”情境，指向出处 #004，并以 contextual（依据情境关联）的标记连到 Fe。这些都是资料本身记录的联系，围绕着一条作者观点保存下来。',
 'one_cite':'查看这条记录与数据结构：',
 'two_title':'让联系，也有自己的位置。',
 'two_a':'Neo4j 是一种图数据库：把事物存为节点，再用有名字的关系连接它们，关系本身也能带属性。放在这份资料中，这种表达很贴切。同一条观点，可以同时指向一个出处、讨论一个组别、属于一种情境，并关联某个认知功能。',
 'two_cite':'图数据库的基本概念：','two_b':'项目的迁移脚本，把这些联系写成明确的关系。下面这张小图，选自真实 c004-01 记录，展示一条观察如何同时连到来处、组别、情境与功能。',
 'claim':'一条关于 FJ 的观察','claim_kind':'Claim · c004-01','source':'出处 #004','source_sub':'目录编号与标题','group':'FJ','group_sub':'Group / 组别','context':'友情','context_sub':'Context / 情境','function':'Fe','function_sub':'Function / 功能 · contextual',
 'map_caption':'选自 c004-01 的关系。为便于阅读，省略了它的“社交”情境与特征联系。',
 'provenance':'出处 #004 目前对应资料标题目录中的一个条目。Source 保存的字段是编号与标题。沿着它，能找到一条观点在这份集合中的来处；这并不等于观点已经被验证，也不代表数据库提供了可核验的原始出版物链接。',
 'three_title':'沿着关系读，\n也保留它的适用范围。',
 'three_a':'当一个问题需要跨过这些联系时，图结构便有了具体用途。阅读 INFJ 时，服务先找直接讨论 INFJ 的观点，也能沿着它所属的 FJ 组别，找到讨论 FJ 的观点。返回资料时，后一条路径仍保留“经组别继承”的标记。',
 'query_caption':'实际观点查询中的一段模式。类型代码由服务端以参数传入。',
 'three_b':'直接讨论类型的观点排在前面，组别观点随后；较具体的小组，又排在较宽泛的组别之前。一段组别描述来到页面时，仍带着它经过的路径，让读者继续判断，它究竟在多大程度上适用于眼前这个人。',
 'four_title':'两层资料，共同承接阅读。',
 'four_a':'熟悉的类型档案、组别、认知功能栈与配对读法，随 App 一起提供，核心页面直接读取本地资料。“观点”层走另一条路径：浏览器请求 Next.js 接口，再由服务端的观点服务读取 Neo4j 图谱。',
 'flow':['浏览器','Next.js 接口','观点服务','Neo4j 或内置观点'],
 'four_b':'缺少数据库配置、会话出错，或图中没有返回记录时，服务会读取内置观点种子。出处标题由内置目录补齐，情境、观点类型、关键词与功能筛选再对已载入的集合执行。本地核心浏览与图谱观点层，各自承担清楚的职责。',
 'ending':'关系，为追问留下路径。出处，让陈述在集合中有来处；情境，让它发生在具体处境；类型，为阅读提供入口。而具体的人，始终比一段描述更复杂。',
 'boundary':'这些资料是自我观察与交流的观点集合，不是官方 MBTI 测评，也不是对一个人能力或关系适配程度的测量。',
 'references':'继续读下去','refs':['实际图谱迁移脚本','观点读取与本地回退','Neo4j 的图模型','Cypher 如何匹配路径'],
}}

def redesign(repo,out):
 for name in ['landing.css']:
  shutil.copy(repo/'site'/name,out/name)
 rev=hashlib.sha256((repo/'site/landing.css').read_bytes()).hexdigest()[:12]
 for path in [out/'index.html',out/'zh/index.html']:
  text=path.read_text();zh=path.parent.name=='zh';c=COPY['zh' if zh else 'en'];pre='../' if zh else './'
  m=re.search(r'<main\b[^>]*>.*?</main>',text,re.S)
  if not m:raise ValueError('Missing MBTI main')
  br=lambda s:H(s).replace(chr(10),'<br>')
  ref=lambda s:f'<p class="citation">{s}</p>'
  diagram=f'''<figure class="relationship-map" id="demo" aria-label="{'真实观点的关系示意' if zh else 'Relationships belonging to a real claim'}"><div class="claim-node"><span>{H(c['claim_kind'])}</span><strong>{H(c['claim'])}</strong></div><div class="graph-branches">'''+''.join(f'<div class="graph-branch"><span class="edge">{edge} <b aria-hidden="true">→</b></span><div class="related-node"><strong>{H(title)}</strong><span>{H(sub)}</span></div></div>' for edge,title,sub in [('FROM_SOURCE',c['source'],c['source_sub']),('ABOUT',c['group'],c['group_sub']),('IN_CONTEXT',c['context'],c['context_sub']),('GROUNDED_IN',c['function'],c['function_sub'])])+f'''</div><figcaption>{H(c['map_caption'])} {cite('src/data/claims/batch-001.json#L289','c004-01')} · {cite('scripts/graph/migrate.mts#L408','Cypher')}</figcaption></figure>'''
  query='MATCH (t:Type {code: $code})\nMATCH (c:Claim)-[:ABOUT]->(g:Group)\n      <-[:BELONGS_TO_GROUP]-(t)\nWHERE NOT (c)-[:ABOUT]->(t)'
  main=f'''<main id="main"><section class="opening shell"><div class="opening-copy"><h1>{br(c['title'])}</h1><div><p>{H(c['intro'])}</p><a class="primary-action" href="https://frank-mbti.vercel.app">{H(c['open'])}<span aria-hidden="true">↗</span></a></div></div><figure id="screens"><div class="app-visual"><img src="{pre}media/types-current.png" alt="{H(c['capture'])}" width="1468" height="1247" fetchpriority="high"></div><figcaption>{H(c['capture'])}</figcaption></figure></section><article class="essay"><div class="essay-opening" id="story"><h2>{br(c['opening'])}</h2><p>{H(c['opening_body'])}</p></div><section class="chapter" id="use"><h2>{H(c['one_title'])}</h2><p>{H(c['one_a'])}</p><p>{H(c['one_b'])}</p>{ref(H(c['one_cite'])+' '+cite('src/data/claims/batch-001.json#L289','c004-01')+' · '+cite('src/data/claims/index.ts','ClaimRecord'))}</section><section class="chapter" id="framework"><h2>{H(c['two_title'])}</h2><p>{H(c['two_a'])}</p>{ref(H(c['two_cite'])+' <a href="https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/">Neo4j</a>')}<p>{H(c['two_b'])}</p>{diagram}<p>{H(c['provenance'])}</p>{ref(cite('src/data/claims/sources.json','Source catalogue'))}</section><section class="chapter" id="functions"><h2>{br(c['three_title'])}</h2><p>{H(c['three_a'])}</p><figure class="query-pattern"><pre><code>{H(query)}</code></pre><figcaption>{H(c['query_caption'])}</figcaption></figure>{ref(cite('src/services/claims-service.ts#L81','App query')+' · <a href="https://neo4j.com/docs/cypher-manual/current/patterns/">Cypher patterns</a>')}<p>{H(c['three_b'])}</p></section><section class="chapter" id="start"><h2>{H(c['four_title'])}</h2><p>{H(c['four_a'])}</p><p class="request-path">{'<span aria-hidden="true">→</span>'.join('<b>'+H(s)+'</b>' for s in c['flow'])}</p><p>{H(c['four_b'])}</p>{ref(cite('README.md','Data layers')+' · '+cite('src/app/api/mbti/claims/route.ts','API route')+' · '+cite('src/services/claims-service.ts#L189','Fallback'))}</section><div class="closing"><p>{H(c['ending'])}</p><p class="boundary">{H(c['boundary'])}</p></div><aside class="further-reading"><h2>{H(c['references'])}</h2><ul>'''+''.join('<li><a href="'+url+'">'+H(label)+' ↗</a></li>' for label,url in zip(c['refs'],[REPO+'scripts/graph/migrate.mts',REPO+'src/services/claims-service.ts','https://neo4j.com/docs/getting-started/appendix/graphdb-concepts/','https://neo4j.com/docs/cypher-manual/current/patterns/']))+'''</ul></aside></article></main>'''
  text=text[:m.start()]+main+text[m.end():]
  text=text.replace('Frank <span>MBTI</span>',f'<img src="{pre}media/signature.svg" alt="Frankie" width="90" height="36"><span>MBTI</span>')
  nav=f'''<nav aria-label="{'页面导航' if zh else 'Page navigation'}"><a href="#story">{H(c['nav'][0])}</a><a href="#framework">{H(c['nav'][1])}</a><a href="#start">{H(c['nav'][2])}</a><a href="{pre}" lang="en" {'aria-current="page"' if not zh else ''}>EN</a><a href="{pre}zh/" lang="zh-CN" {'aria-current="page"' if zh else ''}>中文</a></nav>'''
  text=re.sub(r'<header class="shell">(.*?)<nav.*?</nav></header>',lambda mt:'<header class="shell">'+mt[1]+nav+'</header>',text,flags=re.S)
  text=re.sub(r'<link rel="stylesheet" href="[^\"]*style.css">','',text)
  text=re.sub(r'<script id="profile-data" type="application/json">.*?</script>','',text,flags=re.S)
  text=re.sub(r'<script src="[^\"]*demo.js" defer></script>','',text)
  text=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{H(c["intro"])}">',text)
  text=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{H(c["intro"])}">',text)
  text=text.replace('<body>','<body class="mbti-story">',1)
  text=text.replace('</head>',f'<link rel="stylesheet" href="{pre}landing.css?v={rev}"></head>')
  path.write_text(text)
