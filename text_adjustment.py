def adjust_prediction(base_prediction, text):

    text = text.lower()

    score = {"Solar":0, "Wind":0, "Hydro":0, "Biomass":0}

    # keywords
    if "coastal" in text or "wind" in text or "breeze" in text:
        score["Wind"] += 2

    if "river" in text or "dam" in text or "heavy rainfall" in text or "monsoon" in text:
        score["Hydro"] += 2

    if "sunny" in text or "hot" in text or "desert" in text:
        score["Solar"] += 2

    if "agriculture" in text or "crops" in text or "forest" in text:
        score["Biomass"] += 2

    # ML vote weight
    score[base_prediction] += 1

    return max(score, key=score.get)