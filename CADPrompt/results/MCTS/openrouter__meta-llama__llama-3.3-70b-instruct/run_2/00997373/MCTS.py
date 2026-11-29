# Import the necessary module from cadquery
from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 1.5 units in length and 0.016304 units in width as the base of the 3D object.
result = cq.Workplane("XY").rect(1.5, 0.016304)

# Step 2: Extrude the sketched rectangle to a height of 1.22283 units to create the 3D rectangular object.
result = result.extrude(1.22283)

# Step 3 & 4: Create three cylindrical holes in the 3D rectangular object, each with a diameter of 0.130435 units, aligned along the height, and spaced 0.195652 units apart, starting 0.433378 units from the left edge and centered through the width.
holes = [
    cq.Workplane("XY").circle(0.130435/2).extrude(1.22283).translate([0.433378 + i*0.195652, 0, 0]) 
    for i in range(3)
]
# Use cq.union to combine the holes into a single shape that can be subtracted from the result.
combined_holes = cq.Workplane("XY").union(*holes)
result = result.cut(combined_holes)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")