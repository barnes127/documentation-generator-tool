REQUIRED_FIELDS = [
    "name",
    "type",
    "summary",
    "purpose",
]

OPTIONAL_FIELDS = [
    "version",
    "features",
    "inputs",
    "outputs",
    "dependencies",
    "setup_steps",
    "usage_steps",
    "file_structure",
    "known_limitations",
    "future_improvements",
]

ALL_FIELDS = REQUIRED_FIELDS + OPTIONAL_FIELDS

REQUIRED_STRING_FIELDS = [
    "name",
    "type",
    "summary",
    "purpose",
]

OPTIONAL_LIST_FIELDS = [
    "features",
    "inputs",
    "outputs",
    "dependencies",
    "setup_steps",
    "usage_steps",
    "file_structure",
    "known_limitations",
    "future_improvements",
]
