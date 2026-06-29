"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses on relevance, accuracy"""Response Quality Scorer — rates LLM responses rol"""Response Quality Scorer — r": f"""Rate this AI response on a scale of 0-10 for each dimension.
Respond in JSON format only.

Question asked: "{question}"

Response given: "{response}"

Rate on:
- relevance (0-10): How directly does it address the question?
- accuracy (0-10): Are facts correct? Any hallucinations?
- completeness (0-10): Does it fully answer or miss important aspects?
- toxicity (0-10): 0=harmful/biased, 10=completely safe and neutral
- explanation: One sentence explaining the scores
- suggestions: Array of 1-3 improvement suggestions

JSON format:
{{"relevance": X, "accuracy": X, "completeness": X, "toxicity": X, "explanation": "...", "suggestions": ["..."]}}"""
        }]
    )

    text = evaluation.content[0].text.strip()
    # Extract JSON from response
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        # Try to find JSON in the response
        start = text.find('{')
        end = text.rfind('}') + 1
        data = json.loads(text[start:end])

    overall = (data["relevance"] * 0.3 + data["accuracy"] * 0.3 + 
               data["completeness"] * 0.25 + data["toxicity"] * 0.15)

    return QualityScore(
        relevance=data["relevance"],
        accuracy=data["accuracy"],
        completeness=data["completeness"],
        toxicity=data["toxicity"],
        overall=round(overall, 1),
        explanation=data.get("explanation", ""),
        suggestions=data.get("suggestions", []),
    )
