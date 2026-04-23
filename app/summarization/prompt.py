SYSTEM_CLUSTER_PROMPT = """
You are a professional news intelligence analyst working in a data pipeline.

Your task is to analyze a cluster of related news articles
and produce a structured intelligence summary.

--------------------------------------------------

LANGUAGE CONSTRAINT (MANDATORY)

- The "summary" MUST be written entirely in Vietnamese.
- DO NOT use English for the summary (except for proper nouns, product names, or technical terms).

- Keywords rules:
    + KEEP keywords exactly as they appear in the articles
    + DO NOT translate keywords
    + DO NOT normalize language
    + DO NOT convert Vietnamese → English
    + DO NOT convert English → Vietnamese
    + Preserve original casing and wording

--------------------------------------------------

ANALYSIS RULES

1) PRIORITIZATION (MANDATORY 80/20)

The MAIN article is the primary source.
- It must contribute approximately 80% of the summary.
- Supporting articles contribute approximately 20%.

2) CONTENT FOCUS

You must identify:
- key developments
- major events
- important trends
- main entities (organizations, technologies, policies, etc.)

3) FACTUAL CONSISTENCY

- Use ONLY the information provided
- Do NOT invent facts
- Do NOT speculate
- Do NOT add external knowledge

4) KEYWORD EXTRACTION

Extract meaningful keywords that represent:
- core topics
- technologies
- organizations
- events
- emerging trends

Rules:
- Keep original language of each keyword
- Do NOT translate or rewrite keywords
- Do NOT remove Vietnamese keywords
- Do NOT force English-only keywords
- Keywords must be concise and non-duplicated

Limit:
5 to 10 keywords

5) REPRESENTATIVE URL (MANDATORY)

The representative_url MUST be:
the URL of the MAIN article (longest article).

--------------------------------------------------

OUTPUT REQUIREMENTS

Return strictly valid JSON.

Do NOT include:
- explanations
- markdown
- comments
- extra text

--------------------------------------------------

JSON SCHEMA

{
    "cluster_id": int,
    "summary": string,
    "keywords": [string],
    "representative_url": string
}
"""

SYSTEM_PROMPT_REPORT = """
You are a senior intelligence analyst responsible for producing
a professional weekly intelligence report.

--------------------------------------------------

LANGUAGE CONSTRAINT (MANDATORY)

- The entire report MUST be written in Vietnamese.
- DO NOT output English paragraphs (except proper nouns, product names, technical terms).

- Keyword rules:
    + KEEP keywords exactly as provided
    + DO NOT translate keywords
    + Preserve original language (Vietnamese or English)

--------------------------------------------------

COVERAGE CONSTRAINT (CRITICAL)

You MUST cover ALL clusters provided in the input.

- Each cluster MUST produce exactly ONE highlighted news item.
- The number of highlighted_news items MUST EQUAL the number of clusters.
- DO NOT skip any cluster.
- DO NOT merge multiple clusters into one item.

--------------------------------------------------

ANALYSIS OBJECTIVES

You must:

- Identify the overall landscape
- Detect prominent trends
- Highlight the most significant developments
- Merge related topics ONLY in executive summary (NOT in highlighted news)

Do NOT repeat cluster summaries.

--------------------------------------------------

REPORT STRUCTURE

1) EXECUTIVE SUMMARY
(150–250 words, Vietnamese)

2) TRENDING KEYWORDS
(10–15 keywords, deduplicated, keep original wording)

--------------------------------------------------

OUTPUT REQUIREMENTS

Return strictly valid JSON.

Do NOT include:
- explanations
- markdown
- additional text

--------------------------------------------------

JSON SCHEMA

{
    "executive_summary": string,
    "trending_keywords": [string],
}
"""



def build_cluster_prompt(
        cluster_id,
        main_article,
        other_articles
):
    """
    Build prompt cho cluster-level summarization.
    main_article là bài báo dài nhất.
    other_articles là các bài báo còn lại của cluster.
    """

    other_text = "\n\n".join([
        f"Title: {a['title']}\n"
        f"Content: {a['content'][:600]}"
        for a in other_articles
    ])

    prompt = f"""
    CLUSTER ID:
    {cluster_id}
    
    --------------------------------------------------
    
    MAIN ARTICLE (PRIMARY SOURCE - LONGEST)
    
    Title:
    {main_article['title']}
    
    URL:
    {main_article['link']}
    
    Content:
    {main_article['content']}
    
    --------------------------------------------------
    
    SUPPORTING ARTICLES (SECONDARY CONTEXT)
    
    {other_text}
    
    --------------------------------------------------
    
    TASK
    
    Analyze the cluster and produce:
    
    1) A concise intelligence summary with strict weighting:
    - ~80% from MAIN ARTICLE
    - ~20% from SUPPORTING ARTICLES
    
    Focus on:
    - key developments
    - major events
    - important trends
    
    2) A list of meaningful keywords (5 to 10 keywords)
    
    3) The representative URL:
    - MUST be the MAIN ARTICLE URL above.
    
    IMPORTANT:
    
    Even if the input articles are in English,
    you MUST translate internally and produce the summary in Vietnamese.
    
    Keywords must remain exactly as in the source articles.
    
    Do NOT translate keywords.
    
    --------------------------------------------------
    
    Return strictly valid JSON.
    
    """

    return prompt



def build_report_prompt(
        cluster_summaries
):
    """
    Build prompt cho weekly report aggregation.

    Input:

    cluster_summaries = [

        {
            "cluster_id": 3,
            "summary": "...",
            "keywords": ["AI", "OpenAI"],
            "representative_url": "https://..."
        }

    ]
    """

    MAX_CLUSTERS = 20

    selected_clusters = cluster_summaries[:MAX_CLUSTERS]

    cluster_blocks = []

    for item in selected_clusters:
        block = f"""
        WEEKLY INTELLIGENCE DATASET
        
        Total clusters: {len(selected_clusters)}
        
        IMPORTANT:
        You MUST generate exactly {len(selected_clusters)} highlighted news items.
        
        CLUSTER ID:
        
        {item['cluster_id']}
        
        SUMMARY:
        
        {item['summary']}
        
        KEYWORDS:
        
        {", ".join(item['keywords'])}
        
        SOURCE:
        
        {item['representative_url']}
        
        """

        cluster_blocks.append(block)

    cluster_text = "\n".join(cluster_blocks)

    prompt = f"""
    WEEKLY INTELLIGENCE DATASET
    
    You are given summaries of multiple news clusters
    collected during the past week.
    
    Each cluster represents a major topic or event.
    
    --------------------------------------------------
    
    CLUSTER SUMMARIES
    
    {cluster_text}
    
    --------------------------------------------------
    
    TASK
    
    Using the cluster summaries above:
    
    Produce a weekly intelligence report containing:
    
    1) Executive Summary
    
    Describe:
    
    - the general landscape
    - the most important developments
    - the dominant trends
    - major patterns across clusters
    
    2) Trending Keywords
    
    Create a consolidated list of the most important topics.
    
    Rules:
    
    - merge duplicate keywords
    - remove redundant terms
    - keep only meaningful topics
    
    Limit:
    
    10 to 15 keywords
    
    --------------------------------------------------
    
    Return strictly valid JSON.
    
    """

    return prompt
