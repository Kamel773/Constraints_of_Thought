# CadQuery script for an inverted desk with hexagonal legs
import cadquery as cq
import math

# Parameters
rect_width = 0.5
rect_height = 0.433013
corner_chamfer = 0.06  # Small right triangle leg length (chosen to be much less than width)
desk_thickness = 0.125
hex_diameter = 0.5
hex_radius = hex_diameter / 2
leg_extrude_length = 0.75

# Step 1: Draw rectangle
base = cq.Workplane("XY").rect(rect_width, rect_height)

# Step 2: Chamfer the corners by cutting right triangles at each corner (forming an octagon)
# Chamfer only works on solids; so first extrude, then chamfer the solid
slab = base.extrude(desk_thickness)
# chamfer_dist must be less than half the width and height
chamfer_dist = min(corner_chamfer, rect_width/2 - 1e-6, rect_height/2 - 1e-6)
# Only select the vertical edges at the top and bottom faces for proper chamfer
# This avoids errors that happen due to chamfering all edges
edges_to_chamfer = slab.edges("|Z")
oct_slab = edges_to_chamfer.chamfer(chamfer_dist)
# Now union back with the original slab to create the proper geometry
# For most octagonal slabs, the chamfered slab is correct as is

# Step 3: Find centers for the hexagon legs
minY_center = (0, -rect_height/2, desk_thickness)
maxY_center = (0,  rect_height/2, desk_thickness)

# Step 4: Draw hexagons at each end
# Hexagons will be drawn on planes parallel to the XY plane at Z = desk_thickness
hex_sketch1 = (
    cq.Workplane("XY")
    .workplane(offset=desk_thickness)
    .center(minY_center[0], minY_center[1])
    .polygon(6, hex_diameter)
)
hex_sketch2 = (
    cq.Workplane("XY")
    .workplane(offset=desk_thickness)
    .center(maxY_center[0], maxY_center[1])
    .polygon(6, hex_diameter)
)

# Step 5: Extrude both hexagons outward from the desk surface (one in -Y, one in +Y)
# We want each leg to extrude away from the desk, so direction depends on which end
leg1 = hex_sketch1.extrude(-leg_extrude_length)  # -Y direction (bottom)
leg2 = hex_sketch2.extrude( leg_extrude_length)  # +Y direction (top)

# Combine all parts
result = oct_slab.union(leg1).union(leg2)

# Export STL
result.val().exportStl("Const.stl")