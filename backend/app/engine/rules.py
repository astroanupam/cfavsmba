"""Versioned, transparent CFA/MBA research rules. These are hypotheses, not classical sutras."""
RULESET_VERSION = "cfa-mba-research-v1.0"

WEIGHTS = {
    "cfa": {
        "mercury": 20, "jupiter": 15, "saturn": 15, "sun": 5,
        "mars": 5, "venus": 5, "house_8": 15,
        "strategic_houses": 10, "financial_gains": 10,
    },
    "mba": {
        "mercury": 10, "jupiter": 15, "saturn": 15, "sun": 20,
        "mars": 10, "venus": 10, "house_8": 5,
        "strategic_houses": 10, "financial_gains": 5,
    },
}

HOUSE_GROUPS = {
    "house_8": [8],
    "strategic_houses": [3, 6, 7, 9, 10],
    "financial_gains": [2, 5, 11, 12],
}

SIGNATURES = {
    "cfa": {
        "label": "CFA – Financial Research & Investment Intelligence",
        "houses": [2, 5, 8, 10, 11],
        "planetary_combinations": [
            ["mercury", "saturn"], ["mercury", "jupiter"],
            ["mercury", "rahu"], ["mercury", "ketu"], ["saturn", "jupiter"]
        ],
        "roles": ["Equity Research Analyst", "Investment Banking Analyst", "Portfolio Manager", "Risk Analyst", "Financial Controller"],
    },
    "mba": {
        "label": "MBA – Business Administration & Managerial Authority",
        "houses": [3, 6, 7, 9, 10, 11],
        "planetary_combinations": [
            ["sun", "mercury"], ["sun", "jupiter"], ["mercury", "venus"],
            ["mars", "sun"], ["saturn", "sun"], ["jupiter", "mercury"]
        ],
        "roles": ["Business Consultant", "Marketing Manager", "Operations Manager", "General Manager", "CEO / Managing Director"],
    }
}

PLANET_MEANINGS = {
    "mercury": "analysis, calculation, communication and commercial intelligence",
    "jupiter": "financial principles, strategy, advisory and judgement",
    "saturn": "systems, discipline, compliance, administration and risk",
    "sun": "authority, leadership and executive responsibility",
    "mars": "execution, initiative and operational drive",
    "venus": "commercial relationships, value, branding and client orientation",
    "moon": "sentiment, liquidity, public and consumer response",
    "rahu": "complex, unconventional, technology-led or international domains",
    "ketu": "specialised investigation and independent research",
}
