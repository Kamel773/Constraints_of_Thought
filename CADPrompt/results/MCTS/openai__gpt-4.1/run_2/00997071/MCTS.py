import cadquery as cq

# Dimensions
overall_length = 0.636792
overall_width = 0.56638
extrude_height = 0.099057

# Side tab dimensions
side_tab_length = overall_length + 0.113207*2  # 0.863206
side_tab_width = 0.141509

# Hole dimensions
hole_diameter = 0.318396

# Tab offset (distance from center to center of tab)
tab_offset_y = (overall_width / 2) + (side_tab_width / 2)

# Create base profile with two side tabs as a single 2D wire in one sketch
profile = (
    cq.Workplane("XY")
    .rect(overall_length, overall_width)
    .rect(side_tab_length, side_tab_width).translate((0, tab_offset_y, 0))
    .rect(side_tab_length, side_tab_width).translate((0, -tab_offset_y, 0))
)

# Fix: Use .combine() to merge wires before extrusion
full_profile = profile.combine()

# Extrude the 2D profile
solid = full_profile.extrude(extrude_height)

# Cut the central hole
result = solid.faces("<Z").workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Export as STL
result.val().exportStl("MCTS.stl")