from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 1.2 units in width as the base of the prism.
result = cq.Workplane("XY").rect(1.5, 1.2)

# Step 2: Extrude the base sketch to a height of 0.15 units to form the rectangular prism.
result = result.extrude(0.15)

# Step 3 & 4: Cut three circular holes from the prism
# Calculate the position of the smaller holes based on the given spacing and diameters
small_hole_diameter = 0.1968
large_hole_diameter = 0.675
spacing = 0.033
width = 1.2
length = 1.5
height = 0.15
small_hole_radius = small_hole_diameter / 2
large_hole_radius = large_hole_diameter / 2

# Position the smaller holes at the calculated coordinates
small_hole_x = width / 2 - large_hole_radius - spacing - small_hole_radius
small_hole_y = 0
small_hole_2_x = -small_hole_x
small_hole_2_y = 0

# Cut the circular holes
result = (result
     .faces("+Z").hole(large_hole_diameter / 2)
     .faces("+Z").hole(small_hole_diameter / 2).translate((small_hole_x, small_hole_y, 0))
     .faces("+Z").hole(small_hole_diameter / 2).translate((small_hole_2_x, small_hole_2_y, 0))
    )

# Save the output with .val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")