import cadquery as cq

# Main rectangle dimensions
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057

# Tab rectangle dimensions
extra = 0.113207

tab_length = main_length + extra * 2  # 0.636792 + 0.113207*2
# tab_length = 0.863206

tab_width = 0.141509

tab_offset = (main_width / 2) + (tab_width / 2)

# Create the main rectangle
result = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    # Add tab on +Y side
    .pushPoints([(0, tab_offset)])
    .rect(tab_length, tab_width)
    # Add tab on -Y side
    .pushPoints([(0, -tab_offset)])
    .rect(tab_length, tab_width)
    .consolidateWires()
    .extrude(extrude_height)
)

# Cut the center hole
hole_diameter = 0.318396
result = result.faces("<Z").workplane(centerOption="CenterOfMass").hole(hole_diameter)

# Export as STL
result.val().exportStl("ToT.stl")