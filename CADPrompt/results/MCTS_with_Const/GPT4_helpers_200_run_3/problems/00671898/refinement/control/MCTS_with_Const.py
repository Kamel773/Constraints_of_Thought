import cadquery as cq
# This code corrects the extrusion direction: the profile is drawn in XY, extruded along Z by 0.75 units (depth)
# The profile is built so the base runs from (0,0) to (base_length,0), with all mountain peaks/troughs at their given x positions.
# The translation is applied after extrusion, along the x-axis by -0.349931 units.

base_length = 0.676776
extrude_depth = 0.75  # extrusion along Z axis
translate_x = -0.349931

# Heights at key points (from left to right)
peak1 = 0.102138     # first triangle peak
trough1 = 0.059507   # trough between 1st and center
peak2 = 0.135891     # center equilateral peak
trough2 = 0.05773    # trough between center and 3rd
peak3 = 0.089704     # rightmost triangle peak

# To match the base width and peaks/troughs, define the profile points explicitly along the base
# x locations of points:
# 0: left base
# x1: position of peak1
# x2: position of trough1
# x3: position of peak2 (center)
# x4: position of trough2
# x5: position of peak3
# base_length: right base

# We'll distribute the x positions so that the base is 0.676776 units wide, and the triangles have their peaks/troughs at reasonable (spread) positions.
# Let's choose fractions to place peaks/troughs in order along the base.
# For the center equilateral triangle, its peak is at the center of the base.
x0 = 0
x6 = base_length
x3 = base_length / 2  # center

# Place troughs between peaks at roughly 1/3 and 2/3 of the base
# Place left peak about 1/6 in, right peak about 5/6 in
x1 = base_length/6
x2 = base_length/3
x4 = 2*base_length/3
x5 = 5*base_length/6

profile_pts = [
    (x0, 0),          # left base
    (x1, peak1),      # left peak
    (x2, trough1),    # first trough
    (x3, peak2),      # center peak (equilateral)
    (x4, trough2),    # second trough
    (x5, peak3),      # right peak
    (x6, 0)           # right base
]

# Create the profile in XY
wp = cq.Workplane("XY")
mountain_profile = wp.polyline(profile_pts).close()
solid = mountain_profile.extrude(extrude_depth)
# Translate along x-axis by -0.349931 units
solid = solid.translate((translate_x, 0, 0))

result = solid
result.val().exportStl("MCTS_with_Const.stl")
