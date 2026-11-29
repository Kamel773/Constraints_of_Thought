from cadquery import cq

# Define the base and height of the triangular rack
base_length = 0.037173
height = 0.759401

# Create a right-angled triangle sketch with the given base and height
triangle = cq.Sketch()
triangle.segment((0, 0), (base_length, 0))
triangle.segment((base_length, 0), (base_length, height))
triangle.segment((base_length, height), (0, 0))

# Close the sketch to create a wire
hollow_triangle = triangle.close()

# Extrude the hollow triangle sketch to a specified thickness
result = cq.Workplane().placeSketch(hollow_triangle).extrude(0.015931)

# Verify the height of the triangle is more than twice its base
assert height > 2 * base_length, "Height of the triangle is not more than twice its base"

# Save the result as an STL file
result.val().exportStl("Const.stl")