import cadquery as cq

# Step 1: Create a cylinder with height 1.5 units and radius 0.014425 units
cylinder = cq.Workplane("XY").circle(0.014425).extrude(1.5)

# Step 2: Export the cylinder to an STL file named 'CoT.stl'
cylinder.val().exportStl("CoT.stl")