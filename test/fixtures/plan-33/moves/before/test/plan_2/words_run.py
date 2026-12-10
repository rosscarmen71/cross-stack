"""Plan 2's words run: a proof run that needs a real model run, so the whole-layer run does not collect it.

    python3 -m test.plan_2.words_run
"""
import sys

HERE = "test/plan_2/words_run.py"
EVIDENCE = "test/evidence/plan-2/words-run"


def main():
    print("%s needs a real model run; it writes its Evidence to %s/" % (HERE, EVIDENCE))
    return 1


if __name__ == "__main__":
    sys.exit(main())
