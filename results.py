import requests

BASE = "http://localhost:3030/publications/sparql"

queries = {
    "Q1": """PREFIX : <http://aispire.example.org/publications/>
SELECT DISTINCT ?author WHERE { ?paper :publishedIn :NeurIPS ; :authoredBy ?author . }""",

    "Q2": """PREFIX : <http://aispire.example.org/publications/>
SELECT ?topic (COUNT(?paper) AS ?n) WHERE { ?paper :topic ?topic . } GROUP BY ?topic ORDER BY DESC(?n)""",

    "Q3_count": """PREFIX : <http://aispire.example.org/publications/>
SELECT (COUNT(*) AS ?n) WHERE { SELECT DISTINCT ?a ?b WHERE { ?paper :authoredBy ?a ; :authoredBy ?b . FILTER (str(?a) < str(?b)) } }""",

    "Q4_sample": """PREFIX : <http://aispire.example.org/publications/>
SELECT ?paper ?doi WHERE { ?paper a :Paper . OPTIONAL { ?paper :doi ?doi } } LIMIT 10""",

    "Q6_count": """PREFIX : <http://aispire.example.org/publications/>
SELECT (COUNT(*) AS ?n) WHERE { ?paper a :Paper ; :year 2023 ; :authoredBy ?author . }""",

    "Q7": """PREFIX : <http://aispire.example.org/publications/>
SELECT ?paper ?cc WHERE { ?paper :citationCount ?cc . } ORDER BY DESC(?cc) LIMIT 5""",

    "Q8": """PREFIX : <http://aispire.example.org/publications/>
PREFIX skos: <http://www.w3.org/2004/02/skos/core#>
SELECT ?author ?label WHERE { ?author ?label "Hinton" . FILTER (?label = skos:prefLabel || ?label = skos:altLabel) }""",
}

for name, q in queries.items():
    r = requests.get(BASE, params={"query": q}, headers={"Accept": "application/sparql-results+json"})
    bindings = r.json()["results"]["bindings"]
    print(f"\n--- {name} ({len(bindings)} rows) ---")
    for row in bindings[:6]:
        print({k: v["value"].split("/")[-1] for k, v in row.items()})