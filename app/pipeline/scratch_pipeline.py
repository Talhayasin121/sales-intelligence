from app.agents.scratch_writer import ScratchWriterAgent
from app.agents.evaluator import EvaluatorAgent
from app.pipeline.base import run_agent, PipelineRunner


def run_scratch_pipeline(
    offer: str,
    audience: str,
    copy_type: str = "email",
    tone: str = "conversational",
    pain_points: str = "",
    desired_outcome: str = "",
    key_benefits: str = "",
    differentiation: str = "",
    price: str = "",
    personalization: bool = False,
    recipient_info: str = "",
    extra_context: str = "",
) -> dict:
    evaluator = EvaluatorAgent()
    runner = PipelineRunner(evaluator=evaluator)

    def generate(data: dict) -> dict:
        writer = ScratchWriterAgent()
        result = run_agent(writer, data)
        return {"rewrite": result}

    def evaluate(result: dict) -> dict:
        import json
        ev = EvaluatorAgent()
        return run_agent(ev, {
            "rewritten_text": json.dumps(result.get("rewrite", {})),
            "critique": {},
        })

    input_data = {
        "offer": offer,
        "audience": audience,
        "copy_type": copy_type,
        "tone": tone,
        "pain_points": pain_points,
        "desired_outcome": desired_outcome,
        "key_benefits": key_benefits,
        "differentiation": differentiation,
        "price": price,
        "personalization": personalization,
        "recipient_info": recipient_info,
        "extra_context": extra_context,
    }

    output = runner.run_with_quality_gate(generate, evaluate, input_data)
    return output
