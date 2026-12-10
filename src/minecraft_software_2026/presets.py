"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Coordinate Book': 'Coordinate Book for Minecraft.',
    'Fly Notes': 'Fly Notes for Minecraft.',
    'Seed Tools': 'Seed Tools for Minecraft.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# gmfg-1d65
