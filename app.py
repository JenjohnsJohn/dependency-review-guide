def changes(before, after):
    result = []
    for package in sorted(before.keys() | after.keys()):
        if package not in before:
            result.append((package, "added"))
        elif package not in after:
            result.append((package, "removed"))
        elif before[package] != after[package]:
            result.append((package, "changed"))
    return result
