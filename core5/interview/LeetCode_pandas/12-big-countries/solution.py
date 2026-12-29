"""LeetCode 595: Big Countries"""
import pandas as pd


def big_countries(world: pd.DataFrame) -> pd.DataFrame:
    world = world.loc[(world["area"] >= 3000000) | (world["population"] >= 25000000)]
    return world[["name", "population", "area"]]


if __name__ == "__main__":
    world = pd.DataFrame({
        "name": ["Afghanistan", "Albania", "Algeria", "Andorra", "Brazil"],
        "area": [652230, 28748, 2381741, 468, 8515767],
        "population": [25500100, 2831741, 37100000, 78115, 203000000],
    })
    print(big_countries(world))
