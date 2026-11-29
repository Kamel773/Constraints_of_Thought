from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.08869 units in length and 0.870954 units in width.
rect = cq.Workplane("XY").rect(1.08869, 0.870954)

# Step 2: Apply a fillet of 0.217746 units to all edges of the sketched rectangle.
filleted_rect = rect.fillet(0.217746)

# However, the error is caused by trying to fillet a 2D object directly. We need to extrude it first.
# So we will extrude the rectangle, then fillet the edges of the resulting solid.
ext = rect.extrude(0.108869)
filleted_ext = ext.fillet(0.217746)

# Create a small circular cutout with a diameter of 0.195965 units, positioned at an offset of 0.228625 units from the left edge.
cutout = (cq.Workplane("XY")
           .moveTo(0.228625, 0.870954 - 0.217746 - 0.195965/2)
           .circle(0.195965/2)
           .extrude(-0.108869))

# Combine the extruded and filleted rectangle and the cutout.
result = filleted_ext - cutout

# Save the output as an STL file.
result.val().exportStl("MCTS.stl")