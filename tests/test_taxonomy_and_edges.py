from datetime import date

from claimback.deadlines import LIMITS, Step, _ics_text, ladder, to_ics
from claimback.letter import inr
from claimback.precedents import ALEI_CODES, RELATED
from claimback.rules import Case, insurer_own_health_check, run_rules
from claimback.taxonomy import GROUNDS


def test_grounds_have_labels():
    assert GROUNDS and all(k and v.strip() for k, v in GROUNDS.items())


def test_precedent_mappings_use_known_grounds():
    # G12 (cause_outside_cover) has no ClaimBack ground yet; everything else must map to the taxonomy.
    mapped = {v for v in ALEI_CODES.values() if v != "cause_outside_cover"}
    assert mapped <= set(GROUNDS)
    for k, vs in RELATED.items():
        assert k in GROUNDS and vs <= set(GROUNDS)


def test_insurer_own_health_check_rule():
    base = dict(policy_inception=date(2024, 1, 1), continuous_cover=True, admission=date(2025, 1, 1))
    hit = Case(rejection_ground="non_disclosure_proposal", pre_policy_check_normal=True, **base)
    assert insurer_own_health_check(hit).rule == "pre_policy_check"
    assert "pre_policy_check" in {g.rule for g in run_rules(hit)}
    # Only applies to proposal non-disclosure, and only when the check was normal.
    assert insurer_own_health_check(Case(rejection_ground="waiting_period", pre_policy_check_normal=True, **base)) is None
    assert insurer_own_health_check(Case(rejection_ground="non_disclosure_proposal", pre_policy_check_normal=False, **base)) is None
    assert insurer_own_health_check(Case(rejection_ground="non_disclosure_proposal", **base)) is None


def test_inr_small_and_boundary_values():
    assert [inr(x) for x in (0, 999, 1000, 99999, 100000)] == ["0", "999", "1,000", "99,999", "1,00,000"]


def test_ladder_ombudsman_limit_boundary():
    limit = LIMITS["ombudsman_max_claim_inr"]["value"]
    assert ladder(date(2026, 1, 1), limit)[-1].due is not None
    assert ladder(date(2026, 1, 1), limit + 1)[-1].due is None


def test_ladder_reply_due_crosses_month_and_year():
    steps = ladder(date(2026, 12, 25), 100000)
    assert steps[1].due == date(2027, 1, 8)


def test_ics_escapes_text_and_skips_undated_steps():
    assert _ics_text("a,b;c\\d\ne") == "a\\,b\\;c\\\\d\\ne"
    ics = to_ics([Step("Pay, now; ok", date(2026, 3, 5), "line1\nline2"), Step("undated", None, "x")])
    assert ics.count("BEGIN:VEVENT") == 1
    assert "DTSTART;VALUE=DATE:20260305" in ics
    assert "SUMMARY:ClaimBack: Pay\\, now\\; ok" in ics
    assert "DESCRIPTION:line1\\nline2" in ics
    assert ics.endswith("END:VCALENDAR\r\n")
