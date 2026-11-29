import cadquery as cq

# Step 1: Draw the outer circle and extrude to form the cylinder
cylinder = (
    cq.Workplane("XY")
    .circle(1.5 / 2)  # Outer diameter is 1.5 units
    .extrude(0.381001)  # Height is 0.381001 units
)

# Step 2: Draw the inner circle (hole) at the center and cut through the cylinder
cylinder_with_hole = (
    cylinder
    .faces('>Z').workplane(centerOption='CenterOfMass')
    .circle(0.060198 / 2)  # Hole diameter is 0.060198 units
    .cutThruAll()
)

# Export the final model as STL
cylinder_with_hole.val().exportStl("CoT.stl")