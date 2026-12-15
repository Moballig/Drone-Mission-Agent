from importlib import import_module

PACKAGES = [
    "api.routes",
    "agent.planner",
    "agent.reporter",
    "safety.validator",
    "safety.monitor",
    "control.executor",
    "perception.detector",
    "perception.ground_truth",
    "models.mission",
]


def test_all_modules_import():
    for name in PACKAGES:
        import_module(name)
