import pandas as pd

df = pd.read_csv("C:\\Users\\Dell\\Desktop\\coding\\pokemon_analyzer\\pokemon.csv")
group = df.groupby("Type 1")

def search_pokemon(name):
    return df[df["Name"].str.lower() == name.lower()]
def top_attackers(n=10):
    return df.sort_values("Attack", ascending=False).head(n)

def top_defenders(n=10):
    return df.sort_values("Defense", ascending=False).head(n)

def top_hp(n=10):
    return df.sort_values("HP", ascending=False).head(n)

def top_speed(n=10):
    return df.sort_values("Speed", ascending=False).head(n)

def bottom_speed(n=10):
    return df.sort_values("Speed", ascending=True).head(n)

def type_pokemon(gp):
    return group.get_group(gp)

def data_pokemon_mean(gp):
    x = group.get_group(gp)
    return x.mean(numeric_only=True)

def data_pokemon_std(gp):
    x = group.get_group(gp)
    return x.std(numeric_only=True)

def data_pokemon_median(gp):
    x = group.get_group(gp)
    return x.median(numeric_only=True)

def data_pokemon_min(gp):
    x = group.get_group(gp)
    return x.min(numeric_only=True)

def data_pokemon_max(gp):
    x = group.get_group(gp)
    return x.max(numeric_only=True)

def data_pokemon_legendary(gp):
    x = group.get_group(gp)
    x = x[x["Legendary"]]
    return x

def get_types():
    return sorted(df["Type 1"].unique())
def stats_by_type(selected_type, stat, operation):
    filtered = df[df["Type 1"] == selected_type]

    if operation == "Mean":
        return filtered[stat].mean()
    elif operation == "Median":
        return filtered[stat].median()
    elif operation == "Mode":
        return filtered[stat].mode().values
    elif operation == "Std":
        return filtered[stat].std()
    elif operation == "Max":
        return filtered[stat].max()
    elif operation == "Min":
        return filtered[stat].min()
    
