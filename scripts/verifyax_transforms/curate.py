"""The curated, intent-aligned operation set for the no-code surfaces.

A GPT Actions / Gemini function-calling surface works best when it's small and
covers a coherent workflow — not a flat map of every endpoint (ARCH-1). This
is the default set: enough to drive register → discover tags → generate → poll →
preview → simulate → poll → evaluate → fetch → track spend, and no more.

Deliberately excluded (SEC-3 / low value on a no-code surface): session-minting
(`createOneTimeLoginToken`), audit logs, per-call usage drill-down, job
retry/delete, scenario copy/artifact editing, and the JSON-validation schema
endpoints.

Also excluded as separate product areas rather than steps in this workflow:
gold standards, and NFR verification (`/v1/engine/verify/nfr/...`) — a parallel
pipeline with its own start/poll/activity/artifact lifecycle, plus a
pipeline-health endpoint the spec describes as being "for the run page".
The rest of the NFR surface follows the same rule: per-agent findings triage
(`/v1/agents/{agent_uuid}/nfr/...`), scheduled NFR runs
(`/v1/scheduled-nfr-runs`), and the assurance / framework-compliance views
(`/v1/agents/{agent_uuid}/assurance/...`, `/v1/assurance/portfolio`).
`searchScenarioTags` is left out too: it is the lower-level embedding search,
and `recommendScenarioTags` covers the same need better for an agent.

The full operation surface is still available as an explicit opt-in
(build with FULL=1).
"""

from __future__ import annotations

CURATED_OPERATION_IDS = frozenset(
    {
        # Tags — list the catalogue, or have the platform suggest tags for a
        # scenario. Recommendation matters on a no-code surface: an unknown tag
        # name makes the generation job fail asynchronously, so letting the
        # platform propose valid tags for a context prompt removes the main way
        # this workflow goes wrong.
        "listSkillTags",
        "recommendScenarioTags",
        # Agents — register (with connectivity probes), list, delete
        "testAgentCard",
        "testRestAgent",
        "testCopilotStudioAgent",
        "createAgent",
        "listAgents",
        "deleteAgent",
        # Scenarios — generate, list, delete, poll the creation job
        "generateScenario",
        "listScenarios",
        "deleteScenario",
        "getScenarioJob",
        # Jobs — generic async poll
        "getJob",
        # Engine — cost preview and run (the run triggers evaluation; the gateway
        # removed the standalone POST /engine/evaluate/trigger operation).
        "previewWorkspaceCredits",
        "simulateScenario",
        # Simulations — list, poll a run, fetch the evaluation
        "listSimulations",
        "getSimulation",
        "getSimulationEvaluation",
        # Spend
        "listUsageEvents",
    }
)


def unknown_curated_ids(all_operation_ids: set[str]) -> set[str]:
    """Curated ids not present in the spec — a typo or an upstream rename. The
    build treats a non-empty result as fatal so curation can't silently no-op."""
    return set(CURATED_OPERATION_IDS) - set(all_operation_ids)
