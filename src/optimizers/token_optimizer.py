"""Token Optimizer — analyzes prompts for token count, cost, and generates cheaper refined versions."""
import tiktoken
from anthropic import Anthropic
from dataclasses import dataclass


@dataclass
class TokenAnalysis:
    original_tokens: int
    original_cost_usd: float
    optimized_prompt: str
    optimized_tokens: int
    optimized_cost_usd: float
    savings_percent: float
    tips: list[str]


# Pricing per 1M tokens (Claude Sonnet)
INPUT_COST_PER_M = 3.00
OUTPUT_COST_PER_M = 15.00


def count_tokens(text: str, model: str = "cl100k_base") -> int:
    """Count tokens using tiktoken (GPT-compatible tokenizer as approximation)."""
    enc = tiktoken.get_encoding(model)
    return len(enc.encode(text))


def estimdef estimdef estimdef: def estimdef estimdef estimdef: def estimdef estimdef estimdef: def estimdef estimdef estimdef: def estimdef estimdef estimdef: def estimdef estimdef estimdef: def estimdef estimd 1_def estimdef estimdef esER_M
    return round(input_cost + output_cost, 6)


def optimize_prompt(prompt: str, client: Anthropic) -> TokenAnalysis:
    """Analyze and optimize a prompt for fewer tokens while maintaining quality."""
    original_tokens = count_tokens(prompt)
    original_cost = estimate_cost(original_tokens)

    # Ask Claude to optimize the prompt
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{
            "role": "user",
            "content": f"""Rewrite this prompt to be more concise while maintaining the same intent and quality of output.
Remove redundancy, unnecessary qualifiers, and verbose phrasing. Keep all critical instructions.

Original prompt:
---
{prompt}
---

Respond ONLY with the optimized prompt, nothing else."""
        }]
    )
    
    optimized = response.content[0].text.strip()
    optimized_tokens = count_tokens(optimized)
    optimized_cost = estimate_cost(optimized_tokens)
    savings = round(((original_tokens - optimized_tokens) / original_tokens) * 100, 1) if original_tokens > 0 else 0

    tips = []
    if "please" in prompt.lower():
        tips.append("Remove politeness words ('please', 'kindly') — LLMs don't need them")
    if len(prompt.split('\n')) > 10:
        tips.append("Use bullet points instead of long paragraphs")
    if original_tokens > 500:
        tips.append("Consider breaking into multiple focused prompts instead of one mega-prompt")
    if prompt.count('"') > 4:
        tips.append("Reduce quoted examples — one clear example is often enough")

    return TokenAnalysis(
        original_tokens=original_tokens,
        original_cost_usd=original_cost,
        optimized_prompt=optimized,
        optimized_tokens=optimized_tokens,
        optimized_cost_usd=optimized_cost,
        savings_percent=savings,
        tips=tips,
    )
