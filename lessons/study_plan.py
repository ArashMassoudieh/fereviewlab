"""The "short on time" study plan: which lessons to study first, and which to skim.

Question counts are from the NCEES FE Civil exam specification (110 questions).
Every slug here must be a lesson in content/lessons (lessons/tests.py checks).
"""

# (domain code, questions on the exam, priority, why)
AREAS = [
    ("WRE", "10–15", "High", "Heavy weight, and mostly handbook formulas: Manning, Hazen-Williams, the rational method, BOD."),
    ("STR", "10–15", "High", "Shear and moment, deflections from the handbook's beam tables, and determinacy."),
    ("GEO", "10–15", "High", "Phase relations, effective stress, bearing capacity and earth pressure follow a set pattern."),
    ("TRAN", "9–14", "High", "Curves, sight distance, traffic flow and ESALs are plug-in problems from the handbook."),
    ("STAT", "8–12", "High", "Needed for Structural and Mechanics of Materials too."),
    ("CONS", "8–12", "High", "Critical path, earned value and earthwork are fast points once learned."),
    ("ECON", "5–8", "High", "The factor tables are in the handbook: a few hours for nearly certain points."),
    ("ETH", "4–6", "High", "Mostly common sense plus the NCEES Model Rules."),
    ("MOM", "7–11", "Medium–high", "Stress, torsion and Mohr's circle; overlaps with Structural."),
    ("MTH", "8–12", "Medium", "Take the easy ones: geometry, statistics, regression. Differential equations and linear algebra cost more than they return."),
    ("FLM", "6–9", "Medium", "Hydrostatics, Bernoulli and pipe losses."),
    ("SURV", "6–9", "Medium", "Traverses, areas and leveling; curves overlap with Transportation."),
    ("MATL", "5–8", "Low–medium", "Concrete basics and stress–strain; much of the rest is memorization the handbook doesn't cover."),
    ("DYN", "4–6", "Low", "Few questions, and slow to get good at."),
]

# Study these in order. Each step lists its lessons.
STEPS = [
    {
        "title": "Bank the quick points",
        "why": "Ethics, economics and basic statistics are worth about 12–18 questions and take a day or two.",
        "lessons": [
            "ethics-1-codes", "ethics-2-licensure", "ethics-3-liability", "ethics-4-contracts",
            "economics-1-time-value", "economics-2-comparing", "economics-3-costs",
            "mathematics-statistics-5-probability", "mathematics-statistics-1-geometry",
        ],
    },
    {
        "title": "The big civil areas and the statics under them",
        "why": "Water resources, structural, geotechnical and transportation are about half the exam. Most questions are: find the formula in the handbook and plug in.",
        "lessons": [
            "statics-1-forces-moments", "statics-2-equilibrium", "statics-3-trusses", "statics-5-centroids-inertia",
            "water-resources-1-hydrology", "water-resources-2-open-channels", "water-resources-3-pumps-distribution",
            "water-resources-5-groundwater", "water-resources-6-water-quality-treatment",
            "structures-1-loads", "structures-2-determinacy-analysis", "structures-3-deflection-columns",
            "geotechnical-1-phase-classification", "geotechnical-2-tests-effective-stress",
            "geotechnical-3-consolidation", "geotechnical-5-retaining-stabilization", "geotechnical-6-foundations",
            "transportation-1-horizontal-curves", "transportation-2-vertical-curves-sight-distance",
            "transportation-3-traffic-flow", "transportation-5-pavement",
        ],
    },
    {
        "title": "Construction and mechanics of materials",
        "why": "Fast to learn, and they build on what you studied in step 2.",
        "lessons": [
            "construction-2-scheduling", "construction-3-estimating-controls", "construction-1-administration-drawings",
            "mechanics-1-axial", "mechanics-3-shear-moment", "mechanics-4-bending", "mechanics-6-combined-mohr",
        ],
    },
    {
        "title": "If you have time",
        "why": "Solid medium-priority material. Work through what you can.",
        "lessons": [
            "statics-4-frames", "fluid-mechanics-1-properties", "fluid-mechanics-2-pressure", "fluid-mechanics-3-hydrostatic-forces", "fluid-mechanics-4-energy",
            "fluid-mechanics-5-pipe-flow",
            "surveying-2-traverse-area", "surveying-5-leveling", "surveying-1-angles-distances", "surveying-3-earthwork",
            "water-resources-4-stormwater-flood", "geotechnical-4-shear-slopes",
            "transportation-4-intersections-control", "transportation-6-planning-safety",
            "structures-5-steel", "structures-6-concrete", "construction-4-operations-safety",
            "materials-1-concrete", "mechanics-2-torsion", "mechanics-5-deflection-columns",
            "economics-4-benefit-cost", "mathematics-statistics-6-regression", "mathematics-statistics-2-derivatives",
        ],
    },
]

# Lowest return per hour: skim these, or skip them and guess (a wrong answer costs nothing).
SKIM = [
    ("Dynamics", "Learn only projectiles and work–energy.", ["dynamics-1-kinematics", "dynamics-4-energy-momentum"]),
    ("Advanced math", "Differential equations and linear algebra.", ["mathematics-statistics-3-integrals", "mathematics-statistics-4-vectors"]),
    ("Materials beyond concrete", "Aggregates, asphalt, metals, wood and test methods.",
     ["materials-2-aggregates-asphalt", "materials-3-metals-wood", "materials-4-testing"]),
    ("Long methods that rarely come up", "Indeterminate structures, friction, coordinate systems, momentum and flow measurement, rigid-body dynamics.",
     ["structures-4-indeterminate", "statics-6-friction", "surveying-4-coordinates",
      "fluid-mechanics-6-momentum-measurement",
      "dynamics-2-rigid-body-inertia", "dynamics-3-force-acceleration"]),
]


def all_slugs():
    out = [s for step in STEPS for s in step["lessons"]]
    out += [s for _, _, slugs in SKIM for s in slugs]
    return out
