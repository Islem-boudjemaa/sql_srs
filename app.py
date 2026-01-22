# pylint: disable=missing-docstring

import duckdb
import streamlit as st

con = duckdb.connect(database="data/exercises_sql_tables.duckdb", read_only=False)



# solution_df = duckdb.sql(ANSWER_STR).df()  # Ceci est la solution_df attendue


# ENtre les deux hastags on a rajouté la barre
# On a rajouté le with afin de le mettre sur le coté et on l'indente avec un tab
with st.sidebar:
    theme = st.selectbox(
        "What would you like to review?",
        ("cross_joins", "GroupBy", "Windows functions"),
        index=None,
        placeholder="Select a theme",
    )
    st.write("You selected:", theme)

    exercise = con.execute(f"SELECT * FROM memory_state WHERE theme = '{theme}'  ").df() #NE jamais oublier le f de f string au début de la commande
    st.write(exercise)

st.header("Enter yout code")  # C'est juste une entete
query = st.text_area(
    label="Votre code sql ici", key="user_input"
)  # le text au dessus de l'input ainsi que la barre ou on écris
#
# if query:
#     result = duckdb.sql(query).df()
#     st.dataframe(result)
#
#     if len(result.columns) != len(
#         solution_df.columns  # On compare resultat. column à sokution.column
#     ):  # replace with try result = result[solution_df.columns]
#         st.write("Some columns are missing")
#
#     try:
#         result = result[
#             solution_df.columns
#         ]  # Elle permet de piocher dans result les colonne dans l'ordre des colonne de solution_df
#         # SAuf qu'il nous affiche une Key error
#         st.dataframe(
#             result.compare(solution_df)
#         )  # et on mettant ici l'erreur de ne s'affiche plus vid 22
#     except KeyError as a:
#         st.write("Some columns are missing")
#
#     n_lines_difference = result.shape[0] - solution_df.shape[0]
#     if n_lines_difference != 0:
#         st.write(
#             f"result has a {n_lines_difference} lines difference with the solution_df"
#         )
#
#         # 'TU verras on va lui changer de place et le mettre à
#         # la ligne 59
#         # 'st.dataframe(result.compare(solution_df))
#
# tab2, tab3 = st.tabs(["Tables", "Solution"])  # ceci est les onglets
#
#
# with tab2:
#     st.write(
#         "table: beverages"
#     )  # Nous permet d'avoir une entete au dessus de notre table
#     st.dataframe(beverages)  # AFfiche la table
#     st.write("table: food_items")
#     st.dataframe(food_items)
#     st.write("expected:")
#     st.dataframe(solution_df)
#
# with tab3:
#     st.write(ANSWER_STR)
