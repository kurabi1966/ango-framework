
from importlib import import_module
from importlib.metadata import version

checks = {
    "agno.agent": ["Agent"],
    "agno.db.sqlite": ["SqliteDb"],
    "agno.models.openai": ["OpenAIResponses"],
    "agno.models.google": ["Gemini"],
    "agno.tools.file": ["FileGenerationTools"],
    "agno.context.web": ["ParallelMCPBackend"],
    "agno.context.wiki": [
        "FileSystemBackend",
        "GitBackend",
        "NotionDatabaseBackend",
        "WikiContextProvider",
    ],
    "agno.context.workspace": ["WorkspaceContextProvider"],
    "agno.os": ["AgentOS"],
    "agno.eval": ["AgentAsJudgeEval", "ReliabilityEval"],
    "agno.media": ["Audio", "Image"],
    "agno.run.agent": ["RunOutput"],
    "agno.utils.log": ["log_info"],
}

passed = 0
failed = 0

print(f"Agno version: {version('agno')}")
print("-" * 60)

for module_name, classes in checks.items():
    for class_name in classes:
        try:
            module = import_module(module_name)
            getattr(module, class_name)

            print(f"[PASS] {module_name}.{class_name}")
            passed += 1

        except Exception as error:
            print(f"[FAIL] {module_name}.{class_name}")
            print(f"       {error}")
            failed += 1

print("-" * 60)
print(f"Passed: {passed}")
print(f"Failed: {failed}")
