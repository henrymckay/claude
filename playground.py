"""Entities (data contracts), steps (ports) and the pipeline that wires them.

    Step        From        To          What it does
    Load        Parameter   Source      Fetches provider data and conforms it to the interface
    Prepare     Source      Ensemble    Converts market language to model language across all scenarios
    Select      Ensemble    Scenario    Picks out one scenario
    Build       Scenario    Problem     Formulates the optimisation
    Solve       Problem     Solution    Runs the solver
    Interpret   Solution    Result      Translates solver output back into market language
    Aggregate   Result      Summary     Combines Results across scenarios

Grain:
    per run       Parameter, Source, Ensemble, Summary
    per scenario  Scenario, Problem, Solution, Result

The pipeline fans out at Select and back in at Aggregate.
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

# ---------------------------------------------------------------------------
# Entities: the data states between steps.
#
# Each entity is an interface. Its methods return tables, and those methods
# are the contract that step implementations rely on. An entity knows nothing
# about the steps that produce or consume it.
#
# Names are singular: each names the entity, and a table of it holds many.
#
# The table-returning methods are still to be defined. Only what the pipeline
# itself needs is declared here.
# ---------------------------------------------------------------------------

ScenarioId = str


# Parameter is split by the step that consumes it, so each step depends only
# on the slice it reads. Protocols are structural, so one concrete object can
# satisfy every slice: the pipeline takes the combined Parameter and each step
# sees its own view of it.
#
# A setting is a Parameter only if it changes the Result (as-of date, horizon,
# zones, dataset versions, solver tolerances and limits). Settings that do not
# (credentials, endpoints, retries, thread counts, licensing) are adapter
# configuration: they are given to the adapter when it is constructed and
# never pass through the pipeline.


class LoadParameter(Protocol):
    """Run-level settings read by Load: what to fetch."""


class PrepareParameter(Protocol):
    """Run-level settings read by Prepare: how scenarios are constructed."""


class SolveParameter(Protocol):
    """Run-level settings read by Solve: tolerances and limits."""


class Parameter(LoadParameter, PrepareParameter, SolveParameter, Protocol):
    """Everything a full run needs: the union of the per-step slices.

    Not to be confused with coefficients of the optimisation Problem.
    """


class Source(Protocol):
    """Provider data conformed to the standard interface, otherwise unmodified."""


class Ensemble(Protocol):
    """Model-ready data for the whole run, with a scenario dimension."""

    def scenario_ids(self) -> Sequence[ScenarioId]:
        """The scenarios this ensemble holds, in run order."""
        ...


class Scenario(Protocol):
    """One complete, self-contained input for a single solve."""


class Problem(Protocol):
    """The optimisation built from a Scenario: variables, constraints, objective."""


class Solution(Protocol):
    """Raw solver output: variable values, duals, status."""


class Result(Protocol):
    """One scenario's outcome in market language: prices, dispatch, flows, margins."""


class Summary(Protocol):
    """Statistics across many Results."""


# ---------------------------------------------------------------------------
# Steps: the ports between entities. Each has one method: entities in, entity out.
#
# Load and Solve are boundary ports (they touch providers and solvers, so they
# are where adapters live). Each step that needs settings takes only its own
# slice of Parameter. Prepare, Select, Build, Interpret and Aggregate are
# core steps and should be pure functions of their inputs.
# ---------------------------------------------------------------------------


class Load(Protocol):
    """Fetch provider data and conform it to the Source interface."""

    def __call__(self, parameter: LoadParameter) -> Source: ...


class Prepare(Protocol):
    """Convert market language to model language across all scenarios."""

    def __call__(self, source: Source, parameter: PrepareParameter) -> Ensemble: ...


class Select(Protocol):
    """Pick one scenario out of the ensemble."""

    def __call__(self, ensemble: Ensemble, scenario_id: ScenarioId) -> Scenario: ...


class Build(Protocol):
    """Formulate the optimisation for one scenario."""

    def __call__(self, scenario: Scenario) -> Problem: ...


class Solve(Protocol):
    """Run the solver."""

    def __call__(self, problem: Problem, parameter: SolveParameter) -> Solution: ...


class Interpret(Protocol):
    """Translate solver output back into market language.

    Takes the Problem as well, because solver output alone cannot be mapped
    back to units and periods.
    """

    def __call__(self, solution: Solution, problem: Problem) -> Result: ...


class Aggregate(Protocol):
    """Combine Results across scenarios."""

    def __call__(self, results: Sequence[Result]) -> Summary: ...


# ---------------------------------------------------------------------------
# Pipeline: the only place that knows the order of the steps.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Pipeline:
    load: Load
    prepare: Prepare
    select: Select
    build: Build
    solve: Solve
    interpret: Interpret
    aggregate: Aggregate

    def run(self, parameter: Parameter) -> Summary:
        source = self.load(parameter)
        ensemble = self.prepare(source, parameter)
        results = [
            self.run_scenario(ensemble, scenario_id, parameter)
            for scenario_id in ensemble.scenario_ids()
        ]
        return self.aggregate(results)

    def run_scenario(
        self, ensemble: Ensemble, scenario_id: ScenarioId, parameter: Parameter
    ) -> Result:
        scenario = self.select(ensemble, scenario_id)
        problem = self.build(scenario)
        solution = self.solve(problem, parameter)
        return self.interpret(solution, problem)
