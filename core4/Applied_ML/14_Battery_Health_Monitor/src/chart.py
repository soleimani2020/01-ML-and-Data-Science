import base64
from io import BytesIO

from matplotlib.figure import Figure


def make_chart(curve):
    figure = Figure(figsize=(6, 3.5))
    axis = figure.subplots()

    axis.plot(curve["time"] / 60, curve["voltage"], color="teal")
    axis.set_xlabel("Time (minutes)")
    axis.set_ylabel("Voltage (V)")
    axis.set_title("Charging curve")
    figure.tight_layout()

    picture = BytesIO()
    figure.savefig(picture, format="png", dpi=150)
    return base64.b64encode(picture.getvalue()).decode()
