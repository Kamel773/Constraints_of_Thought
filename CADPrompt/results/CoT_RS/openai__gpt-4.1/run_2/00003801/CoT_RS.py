import cadquery as cq

# Parameters
d_outer = 1.5  # Outer diameter
h = 0.09494   # Height
d_hole = 0.93038  # Central hole diameter

# Step 1: Create solid cylinder
cylinder = cq.Workplane("XY").circle(d_outer / 2).extrude(h)

# Step 2: Cut central hole
cylinder_with_hole = cylinder.faces("<Z").workplane().hole(d_hole, h)

# Step 3: Export to STL
cylinder_with_hole.val().exportStl("CoT_RS.stl")
