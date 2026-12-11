from typing import TypeVar, TypeAlias
import pandas as pd
from datetime import date, datetime

"""
Shorthand for Optional (Universal Generic)
"""
type Opt[T] = T | None

"""
Shorthands T | None for common types. Mb = Maybe. 
"""
MbStr = str | None
MbInt = int | None
MbFloat = float | None

type MbList[T] = list[T] | None
type MbDict[K, V] = dict[K, V] | None
MbDf = pd.DataFrame | None
MbDate = date | None
MbDatetime = datetime | None


def df_join(dfs: list[pd.DataFrame], on: str) -> pd.DataFrame:
    df = dfs[0]
    for other in dfs[1:]:
        df = df.merge(other, on=on, how="outer")
    return df


