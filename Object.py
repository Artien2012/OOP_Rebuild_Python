
VALID_ACCESS = {"public", "private", "protected", "readonly"}


def Construct(arr):
    obj = {}

    for name, value, access in arr:
        if access not in VALID_ACCESS:
            raise ValueError(f"Invalid access modifier: {access}")

        if name in obj:
            raise ValueError(f"Duplicate member: {name}")

        obj[name] = {
            "value": value,
            "type": access
        }

    return obj


def Returns(obj):
    return {
        name: data
        for name, data in obj.items()
        if data["type"] in ("public", "readonly")
    }


def Register(methods, this, parent=None):
    return {
        "vars": Returns(this),
        "methods": Returns(methods),
        "_this": this,
        "_methods": methods,
        "_parent": parent
    }


def Extend(parent, child):
    if not isinstance(parent, dict) or "_this" not in parent:
        raise TypeError("Invalid parent object")

    if not isinstance(child, dict) or "_this" not in child:
        raise TypeError("Invalid child object")

    # Inherit public and readonly properties
    for name, data in parent["vars"].items():
        if name not in child["vars"]:
            child["vars"][name] = data.copy()

    # Inherit public and readonly methods
    for name, data in parent["methods"].items():
        if name not in child["methods"]:
            child["methods"][name] = data.copy()

    child["_parent"] = parent

    return child


def _FindMember(owner, name, category):
    current = owner

    while current is not None:
        source = current["_this"] if category == "vars" else current["_methods"]

        if name in source:
            data = source[name]

            if data["type"] == "private":
                raise AttributeError(
                    f"Member '{name}' is private"
                )

            return data

        current = current["_parent"]

    raise AttributeError(f"Member '{name}' not found")


def GetMember(owner, name):
    return _FindMember(owner, name, "vars")["value"]


def SetMember(owner, name, value):
    prop = _FindMember(owner, name, "vars")

    if prop["type"] == "readonly":
        raise AttributeError(f"Property '{name}' is read-only")

    prop["value"] = value


def CallMember(owner, name, *args, **kwargs):
    method = _FindMember(owner, name, "methods")

    return method["value"](*args, **kwargs)


def Object(final):

    def getValue(name):
        if name not in final["vars"]:
            raise AttributeError(
                f"Property '{name}' is not accessible"
            )

        return final["vars"][name]["value"]

    def setValue(name, value):
        if name not in final["vars"]:
            raise AttributeError(
                f"Property '{name}' is not accessible"
            )

        prop = final["vars"][name]

        if prop["type"] == "readonly":
            raise AttributeError(
                f"Property '{name}' is read-only"
            )

        prop["value"] = value

    def callMethod(name, *args, **kwargs):
        if name not in final["methods"]:
            raise AttributeError(
                f"Method '{name}' is not accessible"
            )

        return final["methods"][name]["value"](*args, **kwargs)

    return {
        "get": getValue,
        "set": setValue,
        "call": callMethod
    }
