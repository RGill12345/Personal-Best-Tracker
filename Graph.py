import json
import matplotlib.pyplot as plt


def plot_from_json(json_data):
    """Create a bar chart from JSON data.

        Supported competition format:
            {"dates": ["12/3/2026", "30/4/2026"], "results": [4.1, 4.4]}
    Supported JSON formats:
      {"labels": ["A", "B"], "values": [1, 2]}
      {"data": [{"label": "A", "value": 1}, {"label": "B", "value": 2}]}
      [{"label": "A", "value": 1}, {"label": "B", "value": 2}]
    """
    data = json.loads(json_data) if isinstance(json_data, str) else json_data

    if isinstance(data, dict):
        if "dates" in data and "results" in data:
            labels = data["dates"]
            values = data["results"]
            title = "Personal Best by Competition"
            x_label = "Competition date"
            y_label = "Height (m)"
        elif "labels" in data and "values" in data:
            labels = data["labels"]
            values = data["values"]
            title = "JSON Data Graph"
            x_label = "Label"
            y_label = "Value"
        elif "data" in data and isinstance(data["data"], list):
            items = data["data"]
            labels = [item["label"] for item in items]
            values = [item["value"] for item in items]
            title = "JSON Data Graph"
            x_label = "Label"
            y_label = "Value"
        else:
            raise ValueError(
                "JSON must contain 'dates' and 'results', 'labels' and 'values', "
                "or a 'data' list."
            )
    elif isinstance(data, list):
        labels = [item["label"] for item in data]
        values = [item["value"] for item in data]
        title = "JSON Data Graph"
        x_label = "Label"
        y_label = "Value"
    else:
        raise ValueError("Unsupported JSON format.")

    fig, ax = plt.subplots()
    ax.bar(labels, values, color="steelblue")
    ax.set_title(title)
    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

    return fig, ax


if __name__ == "__main__":
    sample_json = '{"labels": ["Jan", "Feb", "Mar", "Apr"], "values": [10, 15, 12, 18]}'
    plot_from_json(sample_json)
