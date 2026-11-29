import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.681818 units on the base plane
base = cq.Workplane("XY").circle(0.681818 / 2)

# Step 2: Extrude the sketched circle to a height of 0.681818 units to form the main cylinder
main_cylinder = base.extrude(0.681818)

# Step 3: Sketch a circle with a diameter of 1.5 units on the top face of the existing cylinder
# Select the top face
upper_circle = main_cylinder.faces("<Z").workplane().circle(1.5 / 2)

# Step 4: Extrude the larger circle on the top face to a height of 0.252273 units to create the upper cylindrical segment
final_part = upper_circle.extrude(0.252273)

# Export the result as STL
final_part.val().exportStl("MCTS.stl")