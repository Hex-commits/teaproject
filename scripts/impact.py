"""The qualitative impact scale of every link: high or low, positive or negative, or none."""

HIGH_POSITIVE = "high positive"
LOW_POSITIVE = "low positive"
NONE = "none"
LOW_NEGATIVE = "low negative"
HIGH_NEGATIVE = "high negative"
SCALE = (HIGH_NEGATIVE, LOW_NEGATIVE, NONE, LOW_POSITIVE, HIGH_POSITIVE)
SYMBOL = {HIGH_POSITIVE: "↑↑", LOW_POSITIVE: "↑", NONE: "0", LOW_NEGATIVE: "↓", HIGH_NEGATIVE: "↓↓"}
RANK = {HIGH_NEGATIVE: -2, LOW_NEGATIVE: -1, NONE: 0, LOW_POSITIVE: 1, HIGH_POSITIVE: 2}
BY_RANK = {rank: impact for impact, rank in RANK.items()}


def valid(impact):
    """Return whether a text is one of the five impacts.

    Args:
        impact: the text from a data file.
    Returns:
        True for a value on the scale.
    """
    return impact in RANK


def sign(impact):
    """Return the direction of an impact.

    Args:
        impact: a value on the scale.
    Returns:
        1, -1 or 0.
    """
    return (RANK[impact] > 0) - (RANK[impact] < 0)


def high(impact):
    """Return whether an impact is high.

    Args:
        impact: a value on the scale.
    Returns:
        True for high positive or high negative.
    """
    return abs(RANK[impact]) == 2


def strength(impact):
    """Return the size class of an impact for ordering and drawing.

    Args:
        impact: a value on the scale.
    Returns:
        2 for high, 1 for low, 0 for none.
    """
    return abs(RANK[impact])


def make(direction, is_high):
    """Return the impact for a direction and a size class.

    Args:
        direction: 1, -1 or 0.
        is_high: whether the impact is high.
    Returns:
        A value on the scale.
    """
    return BY_RANK[direction * (2 if is_high else 1)] if direction else NONE


def flip(impact):
    """Return the impact with its direction reversed.

    Args:
        impact: a value on the scale.
    Returns:
        The mirrored value.
    """
    return BY_RANK[-RANK[impact]]


def symbol(impact, marker=""):
    """Return the arrow symbol of an impact, followed by its evidence marker.

    Args:
        impact: a value on the scale.
        marker: '', '~', '?' or '±'.
    Returns:
        Text such as '↑↑' or '↓~'.
    """
    return SYMBOL[impact] + marker


def path(link, weight):
    """Return the impact of a cause on an outcome through one compound.

    Args:
        link: impact of the cause on the compound.
        weight: impact of the compound on the outcome.
    Returns:
        A value on the scale, high only when both steps are high.
    """
    return make(sign(link) * sign(weight), high(link) and high(weight))


def combine(impacts):
    """Return the net impact of several routes and whether opposing routes offset each other.

    Args:
        impacts: values on the scale, one per route.
    Returns:
        (impact, offsetting). Routes in one direction keep the strongest size. With opposing routes the
        direction with the stronger route wins at low size; on equal strength the direction with more
        routes wins; a full tie cancels to none.
    """
    up = max((strength(i) for i in impacts if sign(i) > 0), default=0)
    down = max((strength(i) for i in impacts if sign(i) < 0), default=0)
    if up and down:
        if up != down:
            return make(1 if up > down else -1, False), True
        routes_up = sum(1 for i in impacts if sign(i) > 0)
        routes_down = sum(1 for i in impacts if sign(i) < 0)
        if routes_up == routes_down:
            return NONE, True
        return make(1 if routes_up > routes_down else -1, False), True
    if up:
        return make(1, up == 2), False
    if down:
        return make(-1, down == 2), False
    return NONE, False
