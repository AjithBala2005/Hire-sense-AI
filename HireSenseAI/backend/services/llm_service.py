import os
import json
from dotenv import load_dotenv


load_dotenv()


class OpenAIWrapper:
    """Light wrapper around the openai python package to provide a .invoke(prompt) method
    that mimics the expected LangChain-like interface used elsewhere in the code.
    """
    def __init__(self, api_key: str, model: str = "gpt-4o"):
        try:
            import openai
        except Exception as e:
            raise RuntimeError(f"openai package not available: {e}")
        self.openai = openai
        self.openai.api_key = api_key
        self.model = model

    def invoke(self, prompt: str):
        # Use chat completions interface
        resp = self.openai.ChatCompletion.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )
        # Return the assistant content string
        return resp["choices"][0]["message"]["content"]


GEMINI_MODELS = [
    os.getenv("GEMINI_MODEL", "gemini-3.5-flash"),
    "gemini-2.5-flash",
    "gemini-flash-latest",
]


def get_llm():
    """Returns the appropriate LLM based on available API keys."""
    openai_key = os.getenv("OPENAI_API_KEY")
    google_key = os.getenv("GOOGLE_API_KEY")

    if openai_key:
        try:
            # Prefer using the native openai package if available (no langchain required)
            try:
                return OpenAIWrapper(api_key=openai_key, model=os.getenv("OPENAI_MODEL", "gpt-4o"))
            except Exception:
                # Fall back to langchain OpenAI wrapper if the package is present
                from langchain_openai import ChatOpenAI
                return ChatOpenAI(temperature=0.2, model="gpt-4o", api_key=openai_key)
        except Exception as e:
            print(f"OpenAI init failed: {e}")

    if google_key:
        try:
            from langchain_google_genai import ChatGoogleGenerativeAI
            model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")
            return ChatGoogleGenerativeAI(model=model, temperature=0.2, google_api_key=google_key)
        except Exception as e:
            print(f"Gemini init failed: {e}")

    return None


def evaluate_candidate(candidate_text: str, jd_text: str) -> dict:
    """Uses LLM to evaluate a candidate against a job description."""
    llm = get_llm()
    if not llm:
        return {
            "summary": "No LLM configured. Please add OPENAI_API_KEY or GOOGLE_API_KEY to .env",
            "suitability_reason": "N/A — LLM not available.",
            "missing_skills": "N/A",
            "recommendation_badge": "Consider",
            "interview_questions": ["Tell me about yourself.", "What are your strengths?",
                                    "Describe a challenge you faced.", "Why do you want this role?",
                                    "Where do you see yourself in 5 years?"],
            "ranking_explanation": "Rule-based fallback — no LLM key provided."
        }

    prompt = f"""You are an expert technical recruiter.

Evaluate the following candidate against the job description below.

Job Description:
{jd_text[:3000]}

Candidate Resume:
{candidate_text[:3000]}

Respond ONLY with a valid JSON object (no markdown, no code fences) with these exact keys:
- "summary": 2-sentence summary of the candidate.
- "suitability_reason": Why this candidate is or isn't suitable.
- "missing_skills": Key skills from the JD missing from the resume.
- "recommendation_badge": Exactly one of: "Highly Recommended", "Recommended", "Consider", "Not Recommended".
- "interview_questions": A JSON array of 5 interview question strings.
- "ranking_explanation": 1-sentence overall fit explanation.
"""

    try:
        response = invoke_llm_with_fallbacks(llm, prompt)
        # Extract text content from AIMessage
        content = extract_response_text(response)

        # Strip markdown fences if present
        content = content.strip()
        if content.startswith("```"):
            content = content.split("```")[1]
            if content.startswith("json"):
                content = content[4:]
        content = content.strip().rstrip("```").strip()

        result = json.loads(content)

        # Ensure interview_questions is a list
        if isinstance(result.get("interview_questions"), str):
            try:
                result["interview_questions"] = json.loads(result["interview_questions"])
            except Exception:
                result["interview_questions"] = [result["interview_questions"]]

        if isinstance(result.get("missing_skills"), list):
            result["missing_skills"] = ", ".join(str(skill) for skill in result["missing_skills"])

        return result

    except Exception as e:
        print(f"LLM Evaluation error: {e}")
        return {
            "summary": "Evaluation failed.",
            "suitability_reason": str(e),
            "missing_skills": "Error during evaluation.",
            "recommendation_badge": "Consider",
            "interview_questions": [],
            "ranking_explanation": "Error during LLM generation."
        }


def invoke_llm_with_fallbacks(llm, prompt: str):
    """Invoke the selected LLM, retrying Gemini with current model names if needed."""
    try:
        return llm.invoke(prompt)
    except Exception as first_error:
        if not llm.__class__.__name__.lower().startswith("chatgoogle"):
            raise

        from langchain_google_genai import ChatGoogleGenerativeAI

        seen_models = set()
        last_error = first_error
        for model in GEMINI_MODELS:
            if not model or model in seen_models or model == getattr(llm, "model", None):
                continue
            seen_models.add(model)

            try:
                fallback_llm = ChatGoogleGenerativeAI(
                    model=model,
                    temperature=0.2,
                    google_api_key=os.getenv("GOOGLE_API_KEY"),
                )
                return fallback_llm.invoke(prompt)
            except Exception as e:
                last_error = e

        raise last_error


def extract_response_text(response) -> str:
    """Normalize LangChain message content into a JSON string."""
    content = response.content if hasattr(response, "content") else response

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        parts = []
        for item in content:
            if isinstance(item, str):
                parts.append(item)
            elif isinstance(item, dict):
                text = item.get("text") or item.get("content")
                if text:
                    parts.append(str(text))
            else:
                parts.append(str(item))
        return "".join(parts)

    return str(content)
