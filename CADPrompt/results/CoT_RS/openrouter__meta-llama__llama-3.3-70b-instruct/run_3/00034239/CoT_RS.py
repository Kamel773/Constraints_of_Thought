from cadquery import cq

# Create a workplane to build the object
workplane = cq.Workplane("XY")

# Create a rectangular prism
rectangular_prism = workplane.rect(1.5, 1.2).extrude(0.15)

# Create a large circular hole in the center
large_hole = workplane.circle(0.3375).extrude(0.15)

# Create two smaller circular holes on the left and right sides
smaller_hole1 = workplane.move(-0.625, 0).circle(0.0984).extrude(0.15)
smaller_hole2 = workplane.move(0.625, 0).circle(0.0984).extrude(0.15)

# Subtract the holes from the rectangular prism
result = rectangular_prism.cut(large_hole).cut(smaller_hole1).cut(smaller_hole2)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")