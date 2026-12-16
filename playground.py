"""Entities (data contracts), steps (ports) and the pipeline that wires them.

    Step        Port          From        To          What it does
    load        Loader        Parameter   Source      Fetches provider data and conforms it to the interface
    prepare     Preparer      Source      Ensemble    Converts market language to model language across all scenarios
    select      Selector      Ensemble    Scenario    Picks out one scenario
    build       Builder       Scenario    Problem     Formulates the optimisation
    solve       Solver        Problem     Solution    Runs the solver
    interpret   Interpreter   Solution    Result      Translates solver output back into market language
    aggregate   Aggregator    Result      Summary     Combines Results across scenarios

Grain:
    per run       Parameter, Source, Ensemble, Summary
    per scenario  Scenario, Problem, Solution, Result

The pipeline fans out at select and back in at aggregate.

Layout of this file:
    1. Schema     how a table's contract is declared and checked
    2. Tables     one class per kind of data, each with its schema
    3. Entities   interfaces whose methods return tables
    4. Loaders    one port per kind of Source data, and their composition
    5. Steps      one port per step
    6. Pipeline   the order of the steps

Conventions for every table:
    - long format, one row per key
    - times are timezone-aware UTC; a period is the half-open interval
      [period_start, period_end)
    - power in MW, energy in MWh, efficiencies as fractions between 0 and 1
    - prices are as quoted: a number plus its currency (and unit where it varies)
"""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import ClassVar, Literal, Protocol

import pandas as pd

# ---------------------------------------------------------------------------
# 1. Schema: how a table's contract is declared and checked.
# ---------------------------------------------------------------------------


class ContractError(ValueError):
    """A table, or a set of tables, breaks its contract."""


Kind = Literal["text", "number", "time"]


@dataclass(frozen=True)
class Column:
    """One column of a table.

    kind      "text", "number" (any numeric type except bool) or "time"
              (timezone-aware UTC)
    minimum   inclusive lower bound, for number columns
    maximum   inclusive upper bound, for number columns
    """

    name: str
    kind: Kind
    description: str
    nullable: bool = False
    minimum: float | None = None
    maximum: float | None = None

    def validate(self, values: pd.Series, table: str) -> None:
        label = f"{table}.{self.name}"
        if not self._has_kind(values):
            raise ContractError(f"{label}: expected {self.kind}, got dtype {values.dtype}")
        if not self.nullable and values.isna().any():
            raise ContractError(f"{label}: contains nulls")
        present = values.dropna()
        if self.minimum is not None and (present < self.minimum).any():
            raise ContractError(f"{label}: values below {self.minimum}")
        if self.maximum is not None and (present > self.maximum).any():
            raise ContractError(f"{label}: values above {self.maximum}")

    def _has_kind(self, values: pd.Series) -> bool:
        if self.kind == "text":
            return bool(pd.api.types.is_string_dtype(values.dropna()))
        if self.kind == "number":
            numeric = pd.api.types.is_numeric_dtype(values)
            return bool(numeric and not pd.api.types.is_bool_dtype(values))
        dtype = values.dtype
        return isinstance(dtype, pd.DatetimeTZDtype) and str(dtype.tz) == "UTC"


@dataclass(frozen=True)
class Schema:
    """The contract of one table: its exact columns and its key.

    An empty key means the table is a single record: exactly one row.
    """

    columns: tuple[Column, ...]
    key: tuple[str, ...]

    def validate(self, frame: pd.DataFrame, table: str) -> None:
        expected = [column.name for column in self.columns]
        missing = [name for name in expected if name not in frame.columns]
        unexpected = [name for name in frame.columns if name not in expected]
        if missing or unexpected:
            raise ContractError(
                f"{table}: missing columns {missing}, unexpected columns {unexpected}"
            )
        for column in self.columns:
            column.validate(frame[column.name], table)
        if not self.key:
            if len(frame) != 1:
                raise ContractError(f"{table}: expected exactly one row, got {len(frame)}")
        elif frame.duplicated(list(self.key)).any():
            raise ContractError(f"{table}: duplicate rows for key {list(self.key)}")


class Table:
    """A DataFrame that has been checked against its schema.

    Each subclass is one kind of data. It is named for the entity (singular)
    and holds many rows of it. Construction validates, so an invalid table
    cannot exist: a function that receives a Demand can rely on its columns.
    """

    schema: ClassVar[Schema]

    def __init__(self, frame: pd.DataFrame) -> None:
        self.schema.validate(frame, type(self).__name__)
        self.frame = frame


# ---------------------------------------------------------------------------
# 2. Tables: one class per kind of data.
# ---------------------------------------------------------------------------

ZONE = Column("zone", "text", "Bidding zone")
PERIOD_START = Column("period_start", "time", "Start of the period (inclusive), UTC")
PERIOD_END = Column("period_end", "time", "End of the period (exclusive), UTC")
CURRENCY = Column("currency", "text", "ISO 4217 code of the quoted price")


# Parameter tables --------------------------------------------------------


class Horizon(Table):
    """The time span of the run. A single record."""

    schema = Schema(
        columns=(
            Column("as_of", "time", "The data is taken as known at this time, UTC"),
            Column("horizon_start", "time", "Start of the modelled span (inclusive), UTC"),
            Column("horizon_end", "time", "End of the modelled span (exclusive), UTC"),
        ),
        key=(),
    )


class Zone(Table):
    """The zones in scope of the run. Every zone named in Source must be listed here."""

    schema = Schema(columns=(ZONE,), key=("zone",))


# Source tables -----------------------------------------------------------


class Demand(Table):
    """Electricity demand by zone and period."""

    schema = Schema(
        columns=(
            ZONE,
            PERIOD_START,
            PERIOD_END,
            Column("demand_mw", "number", "Average demand over the period, MW", minimum=0.0),
        ),
        key=("zone", "period_start"),
    )


class FuelPrice(Table):
    """Fuel prices by delivery period, as quoted."""

    schema = Schema(
        columns=(
            Column("fuel", "text", "Fuel or fuel index, as named in Unit.fuel"),
            PERIOD_START,
            PERIOD_END,
            Column("price", "number", "Quoted price, in currency per unit"),
            CURRENCY,
            Column("unit", "text", "Quantity the price is quoted per, e.g. MWh, therm, t"),
        ),
        key=("fuel", "period_start"),
    )


class PowerPrice(Table):
    """Power prices by zone and delivery period, in currency per MWh."""

    schema = Schema(
        columns=(
            ZONE,
            PERIOD_START,
            PERIOD_END,
            Column("price", "number", "Quoted price, in currency per MWh"),
            CURRENCY,
        ),
        key=("zone", "period_start"),
    )


class Renewable(Table):
    """Renewable generation by zone, technology and period."""

    schema = Schema(
        columns=(
            ZONE,
            Column("technology", "text", "e.g. wind_onshore, wind_offshore, solar"),
            PERIOD_START,
            PERIOD_END,
            Column("generation_mw", "number", "Average generation over the period, MW", minimum=0.0),
        ),
        key=("zone", "technology", "period_start"),
    )


class Storage(Table):
    """Storage assets and their physical limits."""

    schema = Schema(
        columns=(
            Column("storage", "text", "Storage asset identifier"),
            ZONE,
            Column("charge_mw", "number", "Maximum charging power, MW", minimum=0.0),
            Column("discharge_mw", "number", "Maximum discharging power, MW", minimum=0.0),
            Column("energy_mwh", "number", "Usable energy capacity, MWh", minimum=0.0),
            Column("efficiency", "number", "Round-trip efficiency, fraction", minimum=0.0, maximum=1.0),
        ),
        key=("storage",),
    )


class Transmission(Table):
    """Transfer capacity between zones, by direction and period."""

    schema = Schema(
        columns=(
            Column("zone_from", "text", "Exporting zone"),
            Column("zone_to", "text", "Importing zone"),
            PERIOD_START,
            PERIOD_END,
            Column("capacity_mw", "number", "Capacity available in this direction, MW", minimum=0.0),
        ),
        key=("zone_from", "zone_to", "period_start"),
    )


class Unit(Table):
    """Dispatchable generating units."""

    schema = Schema(
        columns=(
            Column("unit", "text", "Unit identifier"),
            ZONE,
            Column("fuel", "text", "Fuel burned, as named in FuelPrice.fuel"),
            Column("capacity_mw", "number", "Maximum net output, MW", minimum=0.0),
            Column("efficiency", "number", "Net electrical efficiency, fraction", minimum=0.0, maximum=1.0),
        ),
        key=("unit",),
    )


# ---------------------------------------------------------------------------
# 3. Entities: the data states between steps.
#
# Each entity is an interface whose methods return tables. Those methods are
# the contract that step implementations rely on. An entity knows nothing
# about the steps that produce or consume it.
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
    """Run-level settings read by the loaders: what to fetch."""

    def horizon(self) -> Horizon: ...

    def zone(self) -> Zone: ...


class PrepareParameter(Protocol):
    """Run-level settings read by prepare: how scenarios are constructed.

    Methods still to be defined.
    """


class SolveParameter(Protocol):
    """Run-level settings read by solve: tolerances and limits.

    Methods still to be defined.
    """


class Parameter(LoadParameter, PrepareParameter, SolveParameter, Protocol):
    """Everything a full run needs: the union of the per-step slices.

    Not to be confused with coefficients of the optimisation Problem.
    """


class Source(Protocol):
    """Provider data conformed to the standard tables, otherwise unmodified."""

    def demand(self) -> Demand: ...

    def fuel_price(self) -> FuelPrice: ...

    def power_price(self) -> PowerPrice: ...

    def renewable(self) -> Renewable: ...

    def storage(self) -> Storage: ...

    def transmission(self) -> Transmission: ...

    def unit(self) -> Unit: ...


class Ensemble(Protocol):
    """Model-ready data for the whole run, with a scenario dimension.

    Table methods still to be defined.
    """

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
# 4. Loaders: one port per kind of Source data.
#
# Each method has its own name, so one provider adapter can implement several
# of these ports in a single class, and need implement only the kinds that
# provider supplies.
# ---------------------------------------------------------------------------


class DemandLoader(Protocol):
    def load_demand(self, parameter: LoadParameter) -> Demand: ...


class FuelPriceLoader(Protocol):
    def load_fuel_price(self, parameter: LoadParameter) -> FuelPrice: ...


class PowerPriceLoader(Protocol):
    def load_power_price(self, parameter: LoadParameter) -> PowerPrice: ...


class RenewableLoader(Protocol):
    def load_renewable(self, parameter: LoadParameter) -> Renewable: ...


class StorageLoader(Protocol):
    def load_storage(self, parameter: LoadParameter) -> Storage: ...


class TransmissionLoader(Protocol):
    def load_transmission(self, parameter: LoadParameter) -> Transmission: ...


class UnitLoader(Protocol):
    def load_unit(self, parameter: LoadParameter) -> Unit: ...


@dataclass(frozen=True)
class LoadedSource:
    """A Source held in memory: the seven tables, already validated."""

    _demand: Demand
    _fuel_price: FuelPrice
    _power_price: PowerPrice
    _renewable: Renewable
    _storage: Storage
    _transmission: Transmission
    _unit: Unit

    def demand(self) -> Demand:
        return self._demand

    def fuel_price(self) -> FuelPrice:
        return self._fuel_price

    def power_price(self) -> PowerPrice:
        return self._power_price

    def renewable(self) -> Renewable:
        return self._renewable

    def storage(self) -> Storage:
        return self._storage

    def transmission(self) -> Transmission:
        return self._transmission

    def unit(self) -> Unit:
        return self._unit


def check_references(source: Source, parameter: LoadParameter) -> None:
    """The rules that hold across tables, which no single schema can state."""
    zones = set(parameter.zone().frame["zone"])
    fuels = set(source.fuel_price().frame["fuel"])
    references = [
        ("Demand.zone", source.demand().frame["zone"], zones),
        ("PowerPrice.zone", source.power_price().frame["zone"], zones),
        ("Renewable.zone", source.renewable().frame["zone"], zones),
        ("Storage.zone", source.storage().frame["zone"], zones),
        ("Transmission.zone_from", source.transmission().frame["zone_from"], zones),
        ("Transmission.zone_to", source.transmission().frame["zone_to"], zones),
        ("Unit.zone", source.unit().frame["zone"], zones),
        ("Unit.fuel", source.unit().frame["fuel"], fuels),
    ]
    for label, values, allowed in references:
        unknown = sorted(set(values) - allowed)
        if unknown:
            raise ContractError(f"{label}: unknown values {unknown}")


@dataclass(frozen=True)
class SourceLoader:
    """The load step: one loader per kind, composed into a Source.

    Any provider can back any kind. The same adapter object may be passed for
    several kinds if it implements several of the loader ports.
    """

    demand: DemandLoader
    fuel_price: FuelPriceLoader
    power_price: PowerPriceLoader
    renewable: RenewableLoader
    storage: StorageLoader
    transmission: TransmissionLoader
    unit: UnitLoader

    def load(self, parameter: LoadParameter) -> Source:
        source = LoadedSource(
            self.demand.load_demand(parameter),
            self.fuel_price.load_fuel_price(parameter),
            self.power_price.load_power_price(parameter),
            self.renewable.load_renewable(parameter),
            self.storage.load_storage(parameter),
            self.transmission.load_transmission(parameter),
            self.unit.load_unit(parameter),
        )
        check_references(source, parameter)
        return source


# ---------------------------------------------------------------------------
# 5. Steps: the ports between entities. Each has one method: entities in,
# entity out. The port is named for the thing that does the step, and its
# method for the step itself.
#
# Loader and Solver are boundary ports (they touch providers and solvers, so
# they are where adapters live). The rest are core steps and should be pure
# functions of their inputs. Each step that needs settings takes only its own
# slice of Parameter.
# ---------------------------------------------------------------------------


class Loader(Protocol):
    """Fetch provider data and conform it to the Source tables."""

    def load(self, parameter: LoadParameter) -> Source: ...


class Preparer(Protocol):
    """Convert market language to model language across all scenarios."""

    def prepare(self, source: Source, parameter: PrepareParameter) -> Ensemble: ...


class Selector(Protocol):
    """Pick one scenario out of the ensemble."""

    def select(self, ensemble: Ensemble, scenario_id: ScenarioId) -> Scenario: ...


class Builder(Protocol):
    """Formulate the optimisation for one scenario."""

    def build(self, scenario: Scenario) -> Problem: ...


class Solver(Protocol):
    """Run the solver."""

    def solve(self, problem: Problem, parameter: SolveParameter) -> Solution: ...


class Interpreter(Protocol):
    """Translate solver output back into market language.

    Takes the Problem as well, because solver output alone cannot be mapped
    back to units and periods.
    """

    def interpret(self, solution: Solution, problem: Problem) -> Result: ...


class Aggregator(Protocol):
    """Combine Results across scenarios."""

    def aggregate(self, results: Sequence[Result]) -> Summary: ...


# ---------------------------------------------------------------------------
# 6. Pipeline: the only place that knows the order of the steps.
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Pipeline:
    loader: Loader
    preparer: Preparer
    selector: Selector
    builder: Builder
    solver: Solver
    interpreter: Interpreter
    aggregator: Aggregator

    def run(self, parameter: Parameter) -> Summary:
        source = self.loader.load(parameter)
        ensemble = self.preparer.prepare(source, parameter)
        results = [
            self.run_scenario(ensemble, scenario_id, parameter)
            for scenario_id in ensemble.scenario_ids()
        ]
        return self.aggregator.aggregate(results)

    def run_scenario(
        self, ensemble: Ensemble, scenario_id: ScenarioId, parameter: SolveParameter
    ) -> Result:
        scenario = self.selector.select(ensemble, scenario_id)
        problem = self.builder.build(scenario)
        solution = self.solver.solve(problem, parameter)
        return self.interpreter.interpret(solution, problem)
