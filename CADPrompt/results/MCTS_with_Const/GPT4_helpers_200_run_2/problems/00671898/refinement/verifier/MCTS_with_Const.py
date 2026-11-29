import cadquery as cq
# The previous code attempted to build the mountain profile using polyline segments that trace up and down to the base, which can create a non-simple (self-touching) wire, making the extrusion invalid. Instead, we'll define the outer profile as a single closed loop, connecting only the outline points of the mountain peaks and troughs, connecting the base at start and end, and extruding that. This will ensure we get a valid face and solid.

# Parameters
base_length = 0.676776
extrude_depth = 0.75
translate_x = -0.349931
# X positions along the base (Left to Right)
x0 = 0.0
x1 = 0.20312
x2 = 0.338388
x3 = 0.473656
x4 = base_length
# Heights at peaks and troughs
y_base = 0.0
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704

# The outer profile, starting at left base, up to peak1, down to trough1, up to peak2, down to trough2, up to peak3, down to right base, and closing along the base.
profile_points = [
    (x0, y_base),            # Left base
    (x1, peak1),            # Peak of first triangle
    (x2, trough1),          # Trough between 1st and 2nd
    (x3, peak2),            # Peak of center triangle
    (x4, trough2),          # Trough between 2nd and 3rd
    (x4, peak3),            # Peak of third triangle
    (x4, y_base),           # Right base
    (x0, y_base)            # Close to left base
]

# Make the 2D face
profile = cq.Workplane("XY").polyline(profile_points).close()
# Extrude
result = profile.extrude(extrude_depth)
# Translate
result = result.translate((translate_x, 0, 0))
# Export
result.val().exportStl("MCTS_with_Const.stl")
