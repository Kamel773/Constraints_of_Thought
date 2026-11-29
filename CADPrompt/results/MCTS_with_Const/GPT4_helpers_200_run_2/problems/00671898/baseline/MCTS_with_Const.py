import cadquery as cq
# Parameters
base_length = 0.676776
base_y = 0.0
extrude_depth = 0.75
translate_x = -0.349931
# X positions along the base (Left to Right)
x0 = 0.0
x1 = 0.20312
x2 = 0.338388
x3 = 0.473656
x4 = base_length
# Heights at peaks and troughs
y0 = base_y
peak1 = 0.102138
trough1 = 0.059507
peak2 = 0.135891
trough2 = 0.05773
peak3 = 0.089704
y4 = base_y
# Construct profile points in order (left base, peak1, trough1, peak2, trough2, peak3, right base, and back to left base)
points = [
    (x0, base_y),             # Left base
    (x1, peak1),              # Peak of first (left) triangle
    (x1, base_y),             # Connect down to base
    (x2, trough1),            # Trough between 1st and 2nd
    (x2, base_y),             # Connect down to base
    (x2, trough1),            # Back to trough (to start center triangle)
    (x3, peak2),              # Peak of center equilateral triangle
    (x3, base_y),             # Connect down to base
    (x3, peak2),              # Back to peak2 (to start third triangle)
    (x4, trough2),            # Trough between 2nd and 3rd
    (x4, peak3),              # Peak of third (right) triangle
    (x4, base_y),             # Right base
    (x0, base_y)              # Close the profile
]
# Remove duplicate consecutive points
cleaned_points = [points[0]]
for pt in points[1:]:
    if pt != cleaned_points[-1]:
        cleaned_points.append(pt)
# Create the profile
profile = cq.Workplane("XY").polyline(cleaned_points).close()
# Extrude
result = profile.extrude(extrude_depth)
# Translate
result = result.translate((translate_x, 0, 0))
# Export to STL
result.val().exportStl("MCTS_with_Const.stl")