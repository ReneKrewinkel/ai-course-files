from retrieval_service import retrieve
from generation_service import generate_answer
from answer_question import answer_question
from question_validator import is_valid_question


def main():
    print("KNOWLEDGE ASSISTANT v0.2 — typ exit om af te sluiten")
    while True:
        try:
            question = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if question.lower() == "exit":
            break
        if not is_valid_question(question):
            print("Voer een geldige vraag in (maximaal 1000 tekens).")
            continue
        try:
            output = answer_question(question, retrieve, generate_answer)
            result, sources = output["result"], output["sources"]
            print("Status:", result["status"])
            print(result["answer"])
            for id in dict.fromkeys(result["sources"]):
                source = next(item for item in sources if item["reference"] == id)
                print("-", source["source"], f"(chunk {source['chunk']})")
            if output["tokens"] is not None:
                print("Generation tokens:", output["tokens"])
        except Exception:
            print("Vraag kon niet worden verwerkt. Controleer invoer en services.")


if __name__ == "__main__":
    main()
