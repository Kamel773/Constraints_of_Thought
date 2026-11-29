import cadquery as cq

# Parameters
outer_diameter = 1.5
cylinder_height = 0.113636
hole_diameter = 0.738636

# Step 1: Draw base circle at the origin
base = cq.Workplane("XY").circle(outer_diameter / 2)

# Step 2: Extrude the circle to create the solid cylinder
cylinder = base.extrude(cylinder_height)

# Step 3: Draw circle for the hole on the top face (centered)
hole_sketch = (
    cylinder.faces("+Z")
    .workplane(centerOption="CenterOfMass")
    .circle(hole_diameter / 2)
)

# Step 4: Cut circular hole through entire height of the cylinder
cylinder_with_hole = hole_sketch.cutThruAll()

# Export as STL
cylinder_with_hole.val().exportStl("Const.stl")