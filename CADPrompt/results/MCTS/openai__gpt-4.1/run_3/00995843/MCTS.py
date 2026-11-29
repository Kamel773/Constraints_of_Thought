import cadquery as cq

# Step 1: Sketch a circle with a diameter of 0.567213 units on the base plane.
base_diameter = 0.567213
base_radius = base_diameter / 2

main_cylinder_height = 0.5625

top_diameter = 0.266022
top_radius = top_diameter / 2
top_cylinder_height = 0.1875

# Create the main cylinder
result = (
    cq.Workplane("XY")
    .circle(base_radius)
    .extrude(main_cylinder_height)
)

# On the top face, sketch a smaller concentric circle and extrude
result = (
    result
    .faces(">Z")
    .workplane(centerOption="CenterOfBoundBox")
    .circle(top_radius)
    .extrude(top_cylinder_height)
)

# Export the result as STL
result.val().exportStl("MCTS.stl")