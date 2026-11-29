from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 0.016304).extrude(1.22283)

# Define the diameter and spacing of the holes
hole_diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378

# Calculate the positions of the holes
hole1_x = first_hole_offset
hole2_x = hole1_x + hole_spacing
hole3_x = hole2_x + hole_spacing

# Create the cylindrical holes
holes = (
    cq.Workplane("XY")
   .moveTo(hole1_x, 0.008152)
   .circle(hole_diameter / 2)
   .extrude(-1.22283)
   .union(
        cq.Workplane("XY")
       .moveTo(hole2_x, 0.008152)
       .circle(hole_diameter / 2)
       .extrude(-1.22283)
    )
   .union(
        cq.Workplane("XY")
       .moveTo(hole3_x, 0.008152)
       .circle(hole_diameter / 2)
       .extrude(-1.22283)
    )
)

# Subtract the holes from the main object
result = result.cut(holes)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")