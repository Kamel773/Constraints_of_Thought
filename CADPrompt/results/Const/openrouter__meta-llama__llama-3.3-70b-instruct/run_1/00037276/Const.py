from cadquery import cq

diameter_large = 0.485133
radius_large = diameter_large / 2

diameter_small = 0.157385
radius_small = diameter_small / 2

total_length = 0.993343
distance = total_length - (radius_large + radius_small)

# Create the two circles
center_large = (0, 0)
center_small = (distance, 0)

# Create the CadQuery sketch
sketch = cq.Sketch()

# Add the circles to the sketch
sketch.circle(center_large, radius_large)
sketch.circle(center_small, radius_small)

# Add the tangent lines to the sketch
sketch.line((radius_large, 0), (distance - radius_small, 0))

# Create a CadQuery workplane from the sketch
workplane = cq.Workplane("XY").add(sketch)

# Extrude the shape
extrusion_width = 0.243343
result = workplane.extrude(extrusion_width)

# Export the result as an STL file
result.val().exportStl("Const.stl")