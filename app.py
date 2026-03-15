import streamlit as st
import analysis
import streamlit.components.v1 as components
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.title("Pokémon Analyzer Dashboard")

menu = st.sidebar.selectbox(
    "Choose Analysis",
    [
    "Search Pokémon", "Top Attackers",
    "Top Defenders","Fastest","Slowest",
    "Most health","Analysis by Type"
      ]
)
TYPE_COLOR = {
    "Normal": "#A8A878", "Fire": "#F08030", "Water": "#6890F0", "Electric": "#F8D030",
    "Grass": "#78C850", "Ice": "#98D8D8", "Fighting": "#C03028", "Poison": "#A040A0",
    "Ground": "#E0C068", "Flying": "#A890F0", "Psychic": "#F85888", "Bug": "#A8B820",
    "Rock": "#B8A038", "Ghost": "#705898", "Dragon": "#7038F8", "Dark": "#705848",
    "Steel": "#B8B8D0", "Fairy": "#EE99AC","Legendary": "#FFD700",
}
if menu == "Search Pokémon":
    name = st.text_input("Enter Pokémon Name")
    if name:
        result = analysis.search_pokemon(name)

        if not result.empty:
            pokemon = result.iloc[0]
            ptype = pokemon.get("Type 1", "")
            if not pokemon["Legendary"]:
                bg_color = TYPE_COLOR.get(ptype, "#F5F5F5")
            else:
                bg_color = TYPE_COLOR.get("Legendary", "#F5F5F5")

            st.subheader(f"#{int(pokemon['#'])} {pokemon['Name']}")
            st.markdown("---")
            col1 , col2 = st.columns([1,1])
            with col1:

                stats = {
                    "Name": pokemon["Name"],
                    "Type 1": pokemon["Type 1"],
                    "Type 2": pokemon["Type 2"],
                    "HP": pokemon["HP"],
                    "Attack": pokemon["Attack"],
                    "Defense": pokemon["Defense"],
                    "Sp. Atk": pokemon["Sp. Atk"],
                    "Sp. Def": pokemon["Sp. Def"],
                    "Speed": pokemon["Speed"],
                    "Generation": pokemon["Generation"],
                    "Legendary": pokemon["Legendary"],
                }

                for stat, value in stats.items():
                    st.write(f"**{stat}:** {value}")

            with col2:
                pokedex_number = (pokemon["#"])

                image_url = image_url = f"https://raw.githubusercontent.com/Purukitto/pokemon-data.json/refs/heads/master/images/pokedex/hires/{pokedex_number:03}.png"
                #st.image(image_url, use_container_width=True)


                html_template = f"""
                <div style="background:{bg_color}; padding:18px; border-radius:12px; display:flex; align-items:center; justify-content:center; height:360px;">
                <div style="display:flex; align-items:center; gap:20px; width:100%; max-width:900px;">
                    <!-- left spacer (empty) -->
                    <div style="flex:1;"></div>

                    <!-- animation column -->
                    <div style="width:260px; height:260px; position:relative; display:flex; align-items:center; justify-content:center;">
                    <!-- Pokemon image that will pop up -->
                    <img id="pokeimg" src="{image_url}" style="
                        width:160px;
                        transform: translateY(60%);
                        opacity:0;
                        transition: transform 0.9s cubic-bezier(.2,.8,.2,1), opacity 0.9s;
                        position:absolute;
                        z-index:1;
                        left:50%;
                        transform-origin:center;
                        transform: translate(-50%, 60%);
                    " />

                    <!-- Pokéball made with two halves -->
                    <div style="width:220px; height:220px; position:relative; z-index:2; overflow:visible;">
                        <!-- top half -->
                        <div id="top" style="
                            position:absolute;
                            width:220px;
                            height:110px;
                            left:0; top:0;
                            background:#F14A3B;
                            border-top-left-radius:110px;
                            border-top-right-radius:110px;
                            border:6px solid #222;
                            box-sizing:border-box;
                            transform-origin:center bottom;
                            transition: transform 1.8s cubic-bezier(.2,.8,.2,1);
                        "></div>

                        <!-- bottom half -->
                        <div id="bottom" style="
                            position:absolute;
                            width:220px;
                            height:110px;
                            left:0; top:110px;
                            background:white;
                            border-bottom-left-radius:110px;
                            border-bottom-right-radius:110px;
                            border:6px solid #222;
                            box-sizing:border-box;
                            transform-origin:center top;
                            transition: transform 1.8s cubic-bezier(.2,.8,.2,1);
                        "></div>
                        <!-- central button -->
                        <div id="button" style="
                            position:absolute; left:50%; top:50%; transform:translate(-50%,-50%);
                            width:64px; height:64px; border-radius:50%;
                            background:white; border:6px solid #222; z-index:3; box-shadow:0 2px 0 rgba(0,0,0,0.15);
                        "></div>

                    </div>
                    </div>

                    <!-- right spacer (empty) -->
                    <div style="flex:1;"></div>
                </div>
                </div>

                <script>
                // wait a tiny bit for page render then trigger animation
                setTimeout(function(){{
                    // open the pokeball halves
                    var top = document.getElementById('top');
                    var bottom = document.getElementById('bottom');
                    var button = document.getElementById('button');
                    top.style.transform = 'translateY(-120px) rotate(-20deg)';
                    bottom.style.transform = 'translateY(120px) rotate(10deg)';
                    
                    // reveal pokemon image
                    var img = document.getElementById('pokeimg');
                    setTimeout(function(){{
                        img.style.transform = 'translate(-50%, -10%) scale(1.02)';
                        button.style.opacity="0";
                        img.style.opacity = 1;
                    }}, 600);
                }}, 600);
                </script>
                """

                # render the HTML component
                components.html(html_template, height=415, scrolling=False)

        else:
            st.warning(f"{name} not found")

elif menu == "Top Attackers":
    n = st.slider("How many?", 1, 100, 10)
    st.dataframe(analysis.top_attackers(n))

elif menu == "Top Defenders":
    n = st.slider("How many?", 1, 100, 10)
    st.dataframe(analysis.top_defenders(n))

elif menu == "Fastest":
    n = st.slider("How many?", 1, 100, 10)
    st.dataframe(analysis.top_speed(n))

elif menu == "Slowest":
    n = st.slider("How many?", 1, 100, 10)
    st.dataframe(analysis.bottom_speed(n))

elif menu == "Most health":
    n = st.slider("How many?", 1, 100, 10)
    st.dataframe(analysis.top_hp(n))
elif menu == "Analysis by Type":
    st.header("Type-Based Statistical Analysis")

    types = analysis.get_types()
    selected_type = st.selectbox("Select Pokémon Type", ["-- Select Type --"] + types)

    if selected_type != "-- Select Type --":

        stat_columns = ["HP", "Attack", "Defense", "Sp. Atk", "Sp. Def", "Speed", "List All"]
        selected_stat = st.selectbox("Select Stat", ["-- Select Stat --"] + stat_columns)

        # If user chose "List All", simply show the table of all Pokémon of that type
        if selected_stat == "List All":
            result = analysis.type_pokemon(selected_type)  
            st.subheader(f"All Pokémon of type: {selected_type}")
            st.dataframe(result.reset_index(drop=True))

        elif selected_stat != "-- Select Stat --":
            df_type = analysis.df[analysis.df["Type 1"] == selected_type].copy()

            col = selected_stat
            df_type[col] = pd.to_numeric(df_type[col], errors="coerce")

            # drop NaNs in the chosen stat then sort ascending
            sorted_df = df_type.dropna(subset=[col]).sort_values(by=col, ascending=True)


            # checkbox to show some important lines
            show_mean_line = st.checkbox("Show mean line on graph", value=True)
            show_median_line = st.checkbox("Show median line on graph", value=True)

            # Plot: Pokémon (x) vs selected stat (y) in increasing order
            fig, ax = plt.subplots(figsize=(10, 4))
            names = sorted_df["Name"].astype(str).values
            values = sorted_df[col].values

            ax.bar(range(len(names)), values)
            ax.set_xticks(range(len(names)))
            ax.set_xticklabels(names, rotation=90, fontsize=9)
            ax.set_ylabel(col)
            ax.set_title(f"{col} for {selected_type} Pokémon (increasing order)")
            plt.tight_layout()

            if show_mean_line:
                mean_val = values.mean()
                ax.axhline(mean_val, color="red", linestyle="--", linewidth=2)
                ax.text(0.01, 0.95, f"mean    = {mean_val:.2f}", transform=ax.transAxes,
                        horizontalalignment="left", verticalalignment="top", color="red", fontsize=12)
            if show_median_line:
                median_val = np.median(values)
                ax.axhline(median_val, color="green", linestyle="--", linewidth=2)
                ax.text(0.01, 0.83, f"median = {median_val:.2f}", transform=ax.transAxes,
                        horizontalalignment="left", verticalalignment="top", color="green", fontsize=12)

            st.pyplot(fig)

            # After the graph: show the statistical operations (Mean, Median, Mode, Std, Max, Min)
            st.subheader("Statistical Analysis")
            operation = st.selectbox(
                "Select Operation",
                ["-- Select Operation --", "Mean", "Median", "Mode", "Std", "Max", "Min"]
            )

            if operation != "-- Select Operation --":
                res = analysis.stats_by_type(selected_type, col, operation)

                if operation == "Mode":
                    # mode may have multiple values so we have to show all of them
                    if hasattr(res, "__iter__"):
                        modes = list(res)
                        st.success(f"Mode(s) of {col} for {selected_type}: {', '.join(str(m) for m in modes)}")
                    else:
                        st.success(f"Mode of {col} for {selected_type}: {res}")

                elif operation == "Max":
                    max_val = res
                    rows = sorted_df[sorted_df[col] == max_val]
                    names_max = ", ".join(rows["Name"].astype(str).values)
                    st.success(f"Max {col} = {max_val}  — Pokémon: {names_max}")

                elif operation == "Min":
                    min_val = res
                    rows = sorted_df[sorted_df[col] == min_val]
                    names_min = ", ".join(rows["Name"].astype(str).values)
                    st.success(f"Min {col} = {min_val}  — Pokémon: {names_min}")

                else:
                    # Mean / Median / Std: numeric scalars
                    st.success(f"{operation} of {col} for {selected_type}: {float(res):.2f}")

