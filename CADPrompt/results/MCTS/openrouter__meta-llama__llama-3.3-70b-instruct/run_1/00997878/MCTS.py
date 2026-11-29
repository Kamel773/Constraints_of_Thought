from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.448905 units and a width of 0.75 units
result = cq.Workplane("XY").rect(0.448905, 0.75)

# Step 2: Create two symmetrical rectangular holes within the rectangle
hole_length = 0.328467
hole_width = 0.229927
space_between_holes = 0.104015
hole1 = cq.Workplane("XY").rect(hole_length, hole_width).fillet(0.01).translate((-(hole_length/2 + space_between_holes/2),0, 0))
hole2 = cq.Workplane("XY").rect(hole_length, hole_width).fillet(0.01).translate(((hole_length/2 + space_between_holes/2), 0, 0))
result = result.cut(hole1.val()).cut(hole2.val())

# Step 3: Extrude the sketch with the holes to a depth of 0.136861 units
result = result.extrude(0.136861)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")