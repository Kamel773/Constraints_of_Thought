import cadquery as cq
# Define the key parameters
base_length = 0.676776
base_y = 0.0
base_width = 0.20312
extrude_depth = 0.75
translate_x = -0.349931
# Define the x positions of peaks and troughs along the base
# We'll place the base starting at x=0 for simplicity
# The sequence along x: left base, peak1, trough1, peak2, trough2, peak3, right base
# For the profile, let's define the coordinates step by step:
# Let's assume the following approximate arrangement, with distances between features such that all base points are connected over the total base length. We use the y-values as specified.
# The peaks/troughs and their base locations:
# Points: P0 (left base), P1 (peak 1), P2 (trough 1), P3 (peak 2), P4 (trough 2), P5 (peak 3), P6 (right base)
# The y-values are given, x-positions need to be determined so the total base is base_length
# We'll choose reasonable spacing for the mountain profile, maintaining the order and keeping the center triangle equilateral, and the sides as scalene.
# Assign x-positions so that the total base is base_length
# Let's try these assignments:
# Start at x=0 (left base)
# P0: (0.0, 0.0)
# P1: (a, 0.102138)
# P2: (b, 0.059507)
# P3: (c, 0.135891)
# P4: (d, 0.05773)
# P5: (e, 0.089704)
# P6: (base_length, 0.0)
# We'll set the distances as follows:
# From P0 to P1: dx1
# P1 to P2: dx2
# P2 to P3: dx3
# P3 to P4: dx4
# P4 to P5: dx5
# P5 to P6: dx6
# dx1 + dx2 + dx3 + dx4 + dx5 + dx6 = base_length
# To make the center triangle equilateral, the horizontal distance from P2 to P4 equals the base of the equilateral triangle. Let's set that to s.
# The height of the equilateral triangle is h = (sqrt(3)/2)*s
import math
# Center triangle height:
center_peak_y = 0.135891
center_trough_y = 0.059507
center_height = center_peak_y - center_trough_y
# h = (sqrt(3)/2) * s => s = 2*center_height/sqrt(3)
center_base = 2*center_height/math.sqrt(3)
# Choose x for P2 (left base of center triangle)
# Let's distribute the remaining base equally to the left and right triangles
side_base_total = base_length - center_base
left_side_base = side_base_total/2
# Now, assign positions:
# P0: (0.0, 0.0)
# P1: (left_side_base*0.45, 0.102138) -- peak 1 before the left trough
# P2: (left_side_base, 0.059507)      -- left base of center triangle (trough)
# P3: (left_side_base+center_base/2, 0.135891) -- peak of center triangle
# P4: (left_side_base+center_base, 0.05773)    -- right base of center triangle (trough)
# P5: (left_side_base+center_base+left_side_base*0.55, 0.089704) -- peak 3
# P6: (base_length, 0.0)
# Calculate positions
P0 = (0.0, 0.0)
P1 = (left_side_base*0.45, 0.102138)
P2 = (left_side_base, 0.059507)
P3 = (left_side_base+center_base/2, 0.135891)
P4 = (left_side_base+center_base, 0.05773)
P5 = (left_side_base+center_base+left_side_base*0.55, 0.089704)
P6 = (base_length, 0.0)
# Create the 2D profile
mountain_profile = [P0, P1, P2, P3, P4, P5, P6]
# Create 2D polyline and close the profile at the base
profile = cq.Workplane("XY").polyline(mountain_profile).close()
# Extrude to 3D
solid = profile.extrude(extrude_depth)
# Translate along x-axis
result = solid.translate((translate_x, 0, 0))
# Export STL
result.val().exportStl("MCTS_with_CoT.stl")