# pylint: disable=missing-docstring
import os #PErmet de liste ce qu'on a dans le repértoire (listdir)
import logging
import duckdb
import streamlit as st


if "data" not in os.listdir():
    print("CReating folder data")
    logging.error(os.listdir())
    logging.error("creating folder data")
    os.mkdir("data")

if "exercises_sql_tables.duckdb" not in os.listdir("data"):
    exec(open("init_db.py").read()) #PErmet d'executer cette string donc generer la bdd







con = duckdb.connect(database="data/exercises_sql_tables.duckdb", read_only=False)






# ENtre les deux hastags on a rajouté la barre
# On a rajouté le with afin de le mettre sur le coté et on l'indente avec un tab
with st.sidebar:
    theme = st.selectbox(
        "What would you like to review?",
        ("cross_joins", "GroupBy", "Windows_functions"),
        index=None,
        placeholder="Select a theme",
    )
    st.write("You selected:", theme)

    exercise = con.execute(f"SELECT * FROM memory_state WHERE theme = '{theme}'  ").df().sort_values("last_reviewed").reset_index() # NOus permet d'afficher la ligne avec indec 0, VOir loc
    st.write(exercise)


    exercise_name = exercise.loc[0, "exercise_name"]
    with open(f"answers/{exercise_name}.sql", "r") as f:
        answer = f.read()

    solution_df = con.execute(answer).df()

st.header("Enter yout code")  # C'est juste une entete
query = st.text_area(
    label="Votre code sql ici", key="user_input"
)  # le text au dessus de l'input ainsi que la barre ou on écris
#
if query:
    result = con.execute(query).df() #SI on ne mets pas con.execute il dira bdd introuvable
    st.dataframe(result)

    try:
        result = result[
            solution_df.columns
        ]  # Elle permet de piocher dans result les colonne dans l'ordre des colonne de solution_df
        # SAuf qu'il nous affiche une Key error
        st.dataframe(
            result.compare(solution_df)
        )  # et on mettant ici l'erreur de ne s'affiche plus vid 22
    except KeyError as a:
        st.write("Some columns are missing")

    n_lines_difference = result.shape[0] - solution_df.shape[0]
    if n_lines_difference != 0:
        st.write(
            f"result has a {n_lines_difference} lines difference with the solution_df"
        )

tab2, tab3 = st.tabs(["Tables", "Solution"])  # ceci est les onglets


with tab2:
    exercise_tables =exercise.loc[0, "tables"]
    for table in exercise_tables:
        st.write(f"table: {table}")  # Nous permet d'avoir une entete au dessus de notre table
        df_table = con.execute(f"SELECT * FROM {table} ").df()
        st.dataframe(df_table)  # AFfiche la table
with tab3:

     st.write(answer)
