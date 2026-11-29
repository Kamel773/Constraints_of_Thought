from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.70588 units by 0.40809 units to serve as the base of the box.
result = cq.Workplane("XY").rect(0.70588, 0.40809)

# Step 2: Extrude the sketched rectangle to a height of 0.22059 units to create the box.
result = result.extrude(0.22059)

# Step 3: Apply a fillet with a radius of 0.08 units to the vertical edges of the box to round them.
result = result.fillet(0.08)

# Translate the box so that its base is centered at the origin
result = result.translate((-(0.70588/2), -(0.40809/2), 0))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")