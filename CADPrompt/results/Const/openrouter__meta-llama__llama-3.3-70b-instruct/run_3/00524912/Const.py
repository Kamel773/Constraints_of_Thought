# Import necessary libraries
from cadquery import Assembly, cq

# Step 1: Create a larger rectangle for the door with specified dimensions.
larger_rectangle = (cq.Workplane("XY")
                   .rect(0.416808, 0.033235)
                   .extrude(0.75))

# Step 2: Position the larger rectangle in the X-Y plane.
larger_rectangle = larger_rectangle.translate((0, 0, 0.375))

# Step 3: Create a smaller rectangle for the hinge with specified dimensions.
smaller_rectangle = (cq.Workplane("XY")
                    .rect(0.211685, 0.065736)
                    .extrude(0.411987))

# Step 4: Rotate the smaller rectangle 90 degrees around the Z-axis.
smaller_rectangle = smaller_rectangle.rotate(cq.Vector(0, 0, 0), cq.Vector(0, 0, 1), 90)

# Step 5: Position the smaller rectangle in the Y-Z plane, centered at the same point as the larger rectangle.
smaller_rectangle = smaller_rectangle.translate((0, 0, 0.2059935))

# Step 6: Translate the smaller rectangle to connect at one edge to the larger rectangle with a specified padding.
smaller_rectangle = smaller_rectangle.translate((0.208402, 0.0065309, 0))

# Step 7: Combine the larger and smaller rectangles to form the final object.
result = larger_rectangle.union(smaller_rectangle)

# Export the result as an STL file
result.val().exportStl("Const.stl")