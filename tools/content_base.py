"""Original teaching content and verified resource index. No external build packages."""
BOOK = {
    'title': 'Thesis From Zero to Hero', 'subtitle': 'A visual field guide for your first research journey',
    'edition': '1.0', 'date': '2026-12-29',
    'profile': {'degree': 'Bachelor\u2019s / S1', 'field': 'Informatics & Computer Engineering Education', 'timeline': '3\u20136 months', 'language': 'Simple English'},
    'phases': [], 'lessons': [], 'resources': [], 'glossary': [], 'templates': []
}
phase_data = [
 ('Start here', 'Understand research, your thesis, and your responsibilities.', 'A clear starting point', '01\u201304'),
 ('Think like a researcher', 'Build questions, evidence, reasoning, and integrity.', 'An evidence-first mindset', '05\u201308'),
 ('Choose a direction', 'Find a meaningful problem that fits your time and resources.', 'A feasible topic shortlist', '09\u201312'),
 ('Read the research', 'Search, read, evaluate, and organize the literature.', 'A searchable evidence library', '13\u201316'),
 ('Find the problem', 'Turn a broad interest into a justified, bounded investigation.', 'A defensible problem statement', '17\u201320'),
 ('Design your study', 'Connect questions, objectives, concepts, and claims.', 'An aligned research plan', '21\u201324'),
 ('Choose your methods', 'Match the design, sample, instruments, and ethics to the question.', 'A reviewable methods protocol', '25\u201328'),
 ('Build practical skills', 'Use files, code, safe laboratories, and version control.', 'A reproducible working environment', '29\u201332'),
 ('Prepare your proposal', 'Explain the plan, budget the work, and obtain the right approvals.', 'A proposal ready for supervisor review', '33\u201336'),
 ('Do the research', 'Pilot carefully, collect responsibly, and preserve the evidence.', 'A documented, usable dataset', '37\u201340'),
 ('Make sense of data', 'Learn statistics, uncertainty, qualitative analysis, and evaluation.', 'An honest analysis', '41\u201344'),
 ('Write the thesis', 'Build every chapter around the evidence you actually have.', 'A complete first draft', '45\u201348'),
 ('Write with clarity', 'Make arguments readable, cite correctly, and use AI responsibly.', 'A clear and traceable draft', '49\u201352'),
 ('Check the work', 'Audit the evidence, methods, numbers, and document.', 'A documented revision pass', '53\u201356'),
 ('Defend your thesis', 'Explain your decisions, answer questions, and handle revisions.', 'A practiced defense', '57\u201360'),
 ('Become independent', 'Publish responsibly, archive the work, and plan what comes next.', 'A sustainable research practice', '61\u201364')
]
for i, (title, desc, outcome, span) in enumerate(phase_data):
    BOOK['phases'].append(dict(id=i, title=title, description=desc, outcome=outcome, span=span))

def resource(id, title, publisher, url, use, level='Beginner', scope='Official HTML page checked; linked documents not automatically reviewed.'):
    BOOK['resources'].append(dict(id=id,title=title,publisher=publisher,url=url,use=use,level=level,checked='2026-12-29',scope=scope))
resource('R01','Approaches to Sociological Research','OpenStax / Rice University','https://openstax.org/books/introduction-sociology-3e/pages/2-1-approaches-to-sociological-research','Use the introductory discussion to compare evidence-based and interpretive inquiry. Examples are from sociology, not your university\u2019s thesis rules.')
resource('R02','Research Methods','OpenStax / Rice University','https://openstax.org/books/introduction-sociology-3e/pages/2-2-research-methods','Compare surveys, experiments, fieldwork, and secondary evidence. Read the method that fits your question first.')
resource('R03','Code of Practice for Research','UK Research Integrity Office','https://ukrio.org/ukrio-resources/publications/code-of-practice-for-research','A research-integrity reference. The publication landing page was checked; consult the current full code and local institutional rules.','Beginner to intermediate')
resource('R04','Ethical Guidelines for Educational Research, fifth edition (2024)','British Educational Research Association','https://www.bera.ac.uk/publication/ethical-guidelines-for-educational-research-fifth-edition-2024-online','Read participant responsibilities before designing a student study. This is professional guidance, not Indonesian law or your institution\u2019s approval.','Beginner to intermediate')
resource('R05','Guidance for generative AI in education and research','UNESCO','https://www.unesco.org/en/articles/guidance-generative-ai-education-and-research','Start with the human-centered overview. The guidance dates to 2023; the landing page reports a 2026 update. Check local AI policies separately.')
resource('R06','Writing a Literature Review','Purdue University Online Writing Lab','https://owl.purdue.edu/owl/research_and_citation/conducting_research/writing_a_literature_review.html','Read the synthesis advice when you start comparing papers rather than writing one summary after another.')
resource('R07','The Basics / Quick Start Guide','Zotero Documentation','https://www.zotero.org/support/quick_start_guide','Learn collections, source metadata, notes, and reference management. Check imported metadata against the publication.')
resource('R08','Looking up metadata and identifiers','Crossref Support','https://support.crossref.org/hc/en-us/articles/213420286-Looking-up-metadata-and-identifiers','Look up a publication title or DOI and check the metadata. A DOI identifies a work; it is not a quality certificate.')
resource('R09','PRISMA 2020 statement','PRISMA Executive','https://www.prisma-statement.org/prisma-2020','Use the reporting guidance for a suitable systematic review. PRISMA is not itself a complete review-conduct method.','Intermediate')
resource('R10','Exploratory Data Analysis','NIST / SEMATECH e-Handbook','https://www.itl.nist.gov/div898/handbook/eda/eda.htm','Explore the handbook after the beginner statistics lessons. Use plots to check distributions and unusual observations.','Intermediate')
resource('R11','Confidence Limits for the Mean','NIST / SEMATECH e-Handbook','https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm','Read the formula and long-run interpretation of a confidence interval. The lab uses a simpler known-standard-deviation model.','Intermediate')
resource('R12','The ASA Statement on p-Values: Context, Process, and Purpose','Ronald L. Wasserstein & Nicole A. Lazar / The American Statistician (2016)','https://www.tandfonline.com/doi/full/10.1080/00031305.2016.1154108','Check what a p-value does and does not mean. DOI: 10.1080/00031305.2016.1154108.','Intermediate','Publisher HTML search result and ASA announcement checked; do not treat this as a new local empirical study.')
resource('R13','Metrics and scoring: quantifying the quality of predictions','scikit-learn developers','https://scikit-learn.org/stable/modules/model_evaluation.html','Check classification metrics and definitions. This is a software reference, not evidence that a model works in your classroom.','Intermediate')
resource('R14','Common pitfalls and recommended practices','scikit-learn developers','https://scikit-learn.org/stable/common_pitfalls.html','Read the data-leakage guidance before any machine-learning experiment.','Intermediate')
resource('R15','The Python Tutorial','Python Software Foundation','https://docs.python.org/3/tutorial/','Use after the small programming introduction in this book. The official tutorial assumes basic programming knowledge.','Intermediate')
resource('R16','statistics: Mathematical statistics functions','Python Software Foundation','https://docs.python.org/3/library/statistics.html','Reference for mean, median, and sample standard deviation in the included practice script.','Beginner to intermediate')
resource('R17','Plagiarism','APA Style / American Psychological Association','https://apastyle.apa.org/style-grammar-guidelines/citations/plagiarism','Learn why ideas and adapted figures need attribution, not only copied sentences.')
resource('R18','Reference Examples','APA Style / American Psychological Association','https://apastyle.apa.org/style-grammar-guidelines/references/examples','Check the example for the actual source type when APA is required. Do not impose APA on a program that requires another style.')
resource('R19','Creating a GitHub Pages site','GitHub Docs','https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site','Publish the public learning website only. Do not publish confidential research data.')
resource('R20','Configuring a publishing source for your GitHub Pages site','GitHub Docs','https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site','Follow the branch deployment instructions: main branch, repository root. Account and organization restrictions may apply.')
resource('R21','Adding a file to a repository','GitHub Docs','https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository','Upload the extracted project files using the browser. The ZIP itself is not the website entry point.')
resource('R22','Window: localStorage property','MDN Web Docs','https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage','Understand browser-only saving. Behavior for local file URLs can vary; use the book\u2019s export backup.','Intermediate')
resource('R23','Web Accessibility Tutorials','W3C Web Accessibility Initiative','https://www.w3.org/WAI/tutorials/','Use semantic headings, labels, keyboard controls, and meaningful chart descriptions when developing learning media.','Beginner to intermediate')
resource('R24','Artifact Review and Badging, version 1.1','Association for Computing Machinery','https://prod-www.acm.bloomreach.cloud/publications/policies/artifact-review-and-badging-current','Compare documented research artifacts and validation claims. A repository does not automatically earn an ACM badge.','Intermediate')

# All prose, examples, templates, diagrams, and question banks below are newly written teaching material.
# Examples are fictional unless a resource is explicitly identified as a real publication.
def lesson(n, title, hook, goals, vocab, sections, example, steps, mistakes, practice, answer, quiz, flow, refs, summary, homework, lab=None):
    assert n == len(BOOK['lessons']) + 1, (n, len(BOOK['lessons']))
    BOOK['lessons'].append(dict(id=f'lesson-{n:02d}',n=n,phase=(n-1)//4,title=title,hook=hook,goals=goals,vocab=vocab,sections=[dict(title=t,text=p) for t,p in sections],example=example,steps=steps,mistakes=mistakes,practice=practice,answer=answer,quiz=[dict(q=q,options=opts,correct=c,why=w) for q,opts,c,w in quiz],flow=[dict(label=a,detail=b) for a,b in flow],refs=refs,summary=summary,homework=homework,lab=lab))

def ex(title,text,headers=None,rows=None,takeaway=''):
    return dict(title=title,text=text,headers=headers or [],rows=rows or [],takeaway=takeaway)
resource('R25','Doing reflexive thematic analysis','Braun, Clarke, Hayfield, Davey & Jenkinson (2023) / UWE Bristol repository','https://uwe-repository.worktribe.com/output/10395558/doing-reflexive-thematic-analysis','The repository record and abstract describe reflexive thematic analysis. Read the full method with your supervisor before claiming to use it.','Intermediate','Repository metadata and abstract checked; not a full-text chapter review.')
resource('R26','Toward good practice in thematic analysis: Avoiding common problems and be(com)ing a knowing researcher','Braun & Clarke / International Journal of Transgender Health','https://www.tandfonline.com/doi/abs/10.1080/26895269.2022.2129597','Compare different thematic-analysis approaches and avoid mixing incompatible quality criteria.','Intermediate','Publisher search content checked; verify full text for detailed methodological use.')
resource('R27','Descriptive Statistics: Chapter 2 introduction','OpenStax / Rice University','https://openstax.org/books/introductory-statistics-2e/pages/2-introduction','A free introductory statistics text. Begin with distributions and graphical summaries before moving to inference.')
