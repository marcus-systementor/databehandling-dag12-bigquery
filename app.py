import pandas as pd
import streamlit as st

from analytics import sales_metrics
from config import Settings, load_settings
from data_source import DataSourceError, LabStep, load_bigquery, load_local


@st.cache_data(ttl=300)
def cached_bigquery_sales(settings: Settings) -> pd.DataFrame:
    # Reuse the same result for five minutes for this table and configuration.
    return load_bigquery(settings)


def whole_number(value: int | float) -> str:
    return f"{value:,.0f}".replace(",", " ")


def sek(value: int | float) -> str:
    if value == int(value):
        return f"{whole_number(value)} SEK"
    amount = f"{value:,.2f}".replace(",", " ").replace(".", ",")
    return f"{amount} SEK"


def show_dashboard(frame: pd.DataFrame, totals: dict[str, int | float]) -> None:
    # TODO 4B: Display the three metrics.
    # TODO 4C: Group revenue by month and draw the first bar chart.
    # TODO 4D: Group revenue by category and draw the second bar chart.
    # TODO 4E: Display the month-category rows in a table.
    st.info("Försäljningsdata är inlästa. Slutför visualiseringarna i steg 4 i README.")


def main() -> None:
    st.set_page_config(page_title="Försäljningsdashboard", layout="wide")
    st.title("Försäljningsdashboard")
    st.caption("Webbshoppens försäljning per månad och produktkategori.")

    try:
        settings = load_settings()
    except ValueError as exc:
        st.error(str(exc))
        return

    if settings.data_source == "local":
        st.caption("Datakälla: Lokal JSON")
    else:
        st.caption("Datakälla: Google BigQuery (EU)")

    try:
        frame = load_local() if settings.data_source == "local" else cached_bigquery_sales(settings)
        totals = sales_metrics(frame)
    except LabStep as exc:
        st.info(str(exc))
        return
    except (DataSourceError, ValueError) as exc:
        st.error(str(exc))
        if settings.data_source == "bigquery":
            st.info("För att byta datakälla, sätt DATA_SOURCE=local i .env och starta om Streamlit.")
        return

    show_dashboard(frame, totals)


if __name__ == "__main__":
    main()
