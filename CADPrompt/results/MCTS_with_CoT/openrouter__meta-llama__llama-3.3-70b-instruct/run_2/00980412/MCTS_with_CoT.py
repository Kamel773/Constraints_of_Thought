import cadquery as cq
# Create a new workplane
workplane = cq.Workplane('XY')
# Define the base and height of the triangle
base_length = 0.037173
height = 0.759401
thickness = 0.015931
cutout_width = 0.005
num_cutouts = 10
cutout_spacing = base_length / (num_cutouts + 1)
# Create a hollow right-angled triangle sketch
triangle = workplane.triangle(base_length, height).extrude(thickness)
# Create a set of evenly spaced rectangular cutouts along the base of the triangular rack object
for i in range(num_cutouts):
    cutout_x = (i + 1) * cutout_spacing
    triangle = triangle.faces('>Z').rect(cutout_width, thickness).center((cutout_x, 0)).cutThruAll()
# Export the final solid
result = triangle.val()
result.exportStl("MCTS_with_CoT.stl")