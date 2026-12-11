from enum import Enum, StrEnum


class Product(StrEnum):
    """
    A physical product, by the code the EIA files its series under.
    """
    CRUDE = "EPC0"
    DISTILLATE = "EPD0"
    JET = "EPJK"
    GASOLINE = "EPM0F"
    GASOLINE_BLENDING = "EPOBG"
    GASOLINE_TOTAL = "EPM0"


class BalanceComponent(Enum):
    """
    """
    FIELD_PRODUCTION = ("FPF", 1)
    PRODUCTION = ("YPR", 1)
    PLANT_PRODUCTION = ("YNP", 1)
    TRANSFERS = ("TVP", 1)
    IMPORTS = ("IM0", 1)
    NET_RECEIPTS = ("VNR")
    ADJUSTMENT = ("VUA")
    EXPORTS = ("EEX", -1)
    REFINERY_INPUT = ("YIR", -1)
    DEMAND = ("VPP", -1)
    STOCK_CHANGE = ("SCG", 0)
    STOCKS = ("SAE", 0)

    def __init__(self, code: str, contrib: int):
        self.code = code
        self.contrib = contrib



class Frequency(StrEnum):
    WEEKLY = "weekly"
    MONTHLY = "monthly"


class Unit(StrEnum):
    """
    The EIA gives most monthly flows twice, as a total for the month and as an average per day. Stocks only
    come as a total.
    """
    THOUSAND_BARRELS = "MBBL"
    THOUSAND_BARRELS_PER_DAY = "MBBL/D"

GAL_PER_BARREL = 42


class PADDs(Enum):
    """
    An EIA region, by the code the EIA files its series under.

    code                    region
    ----                    ------
    NUS                     United States
    R10 / R1X / R1Y / R1Z   PADD 1 / 1A / 1B / 1C
    R20 ... R50             PADD 2 ... PADD 5
    """
    PADD1A = ("PADD 1A", "R1X", "New England")
    PADD1B = ("PADD 1B", "R1Y", "Central Atlantic")
    PADD1C = ("PADD 1C", "R1Z", "Lower Atlantic")
    PADD1 = ("PADD 1", "R10", "East Coast", ["PADD1A", "PADD1B", "PADD1C"])
    PADD2 = ("PADD 2", "R20", "Midwest")
    PADD3 = ("PADD 3", "R30", "Gulf Coast")
    PADD4 = ("PADD 4", "R40", "Rocky Mountain")
    PADD5 = ("PADD 5", "R50", "West Coast")
    US = ("US", "NUS", "United States", ["PADD1", "PADD2", "PADD3", "PADD4", "PADD5"])

    def __init__(self, label: str, code: str, desc: str, children: list[str] | None = None):
        self.label = label
        self.code = code
        self.desc = desc
        self.child_names = tuple(children or ())

    @property
    def children(self) -> list["PADDs"]:
        return [PADDs[child] for child in self.child_names]
