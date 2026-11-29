from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.70588 units by 0.40809 units to serve as the base of the box.
rect = cq.Workplane("XY").rect(0.70588, 0.40809)

# Step 2: Extrude the sketched rectangle to a height of 0.22059 units to create the box.
box = rect.extrude(0.22059)

# Step 3: Apply a fillet with a radius of 0.08 units to the vertical edges of the box.
filleted_box = box.fillet(0.08)

# Step 4: Translate the filleted box so that its base is centered at the origin.
final_box = filleted_box.translate((-(0.70588/2), -(0.40809/2), 0))

# Export the final box as an STL file
final_box.val().exportStl("MCTS.stl")