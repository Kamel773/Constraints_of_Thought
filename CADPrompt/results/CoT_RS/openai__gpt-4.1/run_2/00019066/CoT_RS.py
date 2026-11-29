# CadQuery code for the described 3D object
import cadquery as cq

# Dimensions for the base rectangle
length = 0.345       # along X
width = 0.0024       # along Y
thickness = 0.003    # minimal extrusion for visibility (chosen small value)

# Dimensions for the rod
rod_length = 0.00375   # along X
rod_width = 0.0075     # along Y
rod_height = 0.75      # along Z (3x rectangle length)

# Create the base rectangle, extruded minimally
base = cq.Workplane("XY").rect(length, width).extrude(thickness)

# Place the rod at one corner (let's choose the corner at (length/2, width/2))
# The rod sits on the base, so its bottom Z = thickness
rod = (
    cq.Workplane("XY")
    .workplane(offset=thickness)
    .transformed(offset=(length/2 - rod_length/2, width/2 - rod_width/2, 0))
    .rect(rod_length, rod_width)
    .extrude(rod_height)
)

# Combine base and rod
result = base.union(rod)

# Export as STL
result.val().exportStl("CoT_RS.stl")
