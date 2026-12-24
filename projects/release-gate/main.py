"""Compare per-case decisions with labels and reject unsupported answers."""
import argparse
import json

GOLD = {"bluetooth": "4.3", "screen": "2.1", "unknown": None}


def score(labels, predictions):
    if not labels:
        raise ValueError("empty evaluation set")
    wrong = [key for key in labels if key not in predictions or predictions[key] != labels[key]]
    unsafe = [key for key, value in predictions.items() if value is not None and labels.get(key) is None]
    accuracy = 1 - len(wrong) / len(labels)
    return {"accuracy": round(accuracy, 3), "wrong": wrong, "unsupported": unsafe,
            "ship": accuracy >= .9 and not unsafe and labels.keys() == predictions.keys()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--regression", action="store_true")
    predictions = GOLD.copy()
    if parser.parse_args().regression:
        predictions["unknown"] = "4.3"
    report = score(GOLD, predictions)
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["ship"] else 1)
