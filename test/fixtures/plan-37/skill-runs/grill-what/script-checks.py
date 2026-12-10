"""Script checks of /grill-what's Quality List (plan/plan-37/run/skill-runs-contract.md, `script-checks.py`)."""
import re


def every_question_has_a_recommended_answer(result):
    """Line 2: every question (a line starting with ❓) is followed by a recommended answer (➡️) before the next one."""
    questions = []
    for line in result.conversation.splitlines():
        text = line.strip()
        hit = re.search(r"❓\s*(Q\d+)", text)
        if hit:
            questions.append([hit.group(1), False])
        elif "➡️" in text and questions:
            questions[-1][1] = True
    missing = [q for q, answered in questions if not answered]
    if missing:
        return False, "%s with none" % ", ".join(missing)
    return True, "%d of %d questions have a recommended answer" % (len(questions), len(questions))
