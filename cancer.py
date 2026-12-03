# -*- coding: utf-8 -*-
"""Interactive lung disease data explorer."""

from pathlib import Path

import gradio as gr
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


SCRIPT_DIR = Path(__file__).resolve().parent
CSV_PATH = SCRIPT_DIR / "lung_disease_data.csv"

if CSV_PATH.exists():
    df = pd.read_csv(CSV_PATH)
else:
    print("lung_disease_data.csv was not found. Creating sample data.")
    np.random.seed(42)
    df = pd.DataFrame(
        {
            "Age": np.random.randint(20, 90, size=500),
            "Gender": np.random.choice(["Male", "Female"], size=500),
            "Smoking Status": np.random.choice(["Yes", "No"], size=500),
            "Lung Capacity": np.round(np.random.uniform(1.0, 6.0, size=500), 2),
            "Disease Type": np.random.choice(
                ["COPD", "Bronchitis", "Asthma", "Lung Cancer", "Pneumonia"],
                size=500,
            ),
            "Treatment Type": np.random.choice(
                ["Therapy", "Surgery", "Medication"], size=500
            ),
            "Hospital Visits": np.random.randint(1, 15, size=500),
            "Recovered": np.random.choice(["Yes", "No"], size=500),
        }
    )

sns.set_theme(style="whitegrid")


def get_plots(plot_type):
    fig, ax = plt.subplots(figsize=(10, 6))

    if plot_type == "Age Distribution":
        sns.histplot(data=df, x="Age", kde=True, color="skyblue", ax=ax)
        ax.set_title("Age Distribution of Patients", fontsize=14)
        ax.set_xlabel("Age")
        ax.set_ylabel("Count")
    elif plot_type == "Disease Type Count":
        sns.countplot(
            data=df,
            x="Disease Type",
            palette="Set2",
            hue="Disease Type",
            legend=False,
            ax=ax,
        )
        ax.set_title("Number of Patients by Disease Type", fontsize=14)
        ax.set_xlabel("Disease Type")
        ax.set_ylabel("Count")
    elif plot_type == "Lung Capacity across Disease Types":
        sns.boxplot(
            data=df,
            x="Disease Type",
            y="Lung Capacity",
            palette="Pastel1",
            hue="Disease Type",
            legend=False,
            ax=ax,
        )
        ax.set_title("Lung Capacity across Disease Types", fontsize=14)
        ax.set_xlabel("Disease Type")
        ax.set_ylabel("Lung Capacity")
    elif plot_type == "Recovery Status by Smoking Habit":
        sns.countplot(
            data=df,
            x="Smoking Status",
            hue="Recovered",
            palette="Set1",
            ax=ax,
        )
        ax.set_title("Recovery Status by Smoking Habit", fontsize=14)
        ax.set_xlabel("Smoking Status")
        ax.set_ylabel("Count")

    fig.tight_layout()
    return fig


def preview_data(rows=5):
    return df.head(max(1, min(int(rows), len(df))))


with gr.Blocks() as demo:
    gr.Markdown("# Lung Disease Data Explorer")
    gr.Markdown(
        "Gradio ke zariye banaya gaya interactive interface jo lung disease "
        "data ko dikhaata hai."
    )

    with gr.Tab("Data Visualizations"):
        plot_selector = gr.Radio(
            choices=[
                "Age Distribution",
                "Disease Type Count",
                "Lung Capacity across Disease Types",
                "Recovery Status by Smoking Habit",
            ],
            label="Select Chart to Display",
            value="Age Distribution",
        )
        plot_output = gr.Plot(value=get_plots("Age Distribution"))
        plot_selector.change(
            fn=get_plots,
            inputs=plot_selector,
            outputs=plot_output,
        )

    with gr.Tab("Data Preview"):
        row_slider = gr.Slider(
            minimum=1,
            maximum=min(100, len(df)),
            step=1,
            value=min(5, len(df)),
            label="How many rows to display?",
        )
        table_output = gr.DataFrame(value=preview_data(min(5, len(df))))
        row_slider.change(
            fn=preview_data,
            inputs=row_slider,
            outputs=table_output,
        )


if __name__ == "__main__":
    demo.launch(
        share=False,
        debug=True,
        inbrowser=True,
        theme=gr.themes.Soft(),
    )
