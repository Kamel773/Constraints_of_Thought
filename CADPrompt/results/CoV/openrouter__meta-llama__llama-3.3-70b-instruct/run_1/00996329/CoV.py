import cadquery as cq

# Create the first rectangle
result1 = cq.Workplane('XY').rect(0.333333, 0.083333).extrude(0.083333)

# Create the second rectangle and translate it
result2 = cq.Workplane('XY').rect(0.083333, 0.666667).translate((0, 0.083333, 0)).extrude(0.083333)

# Union the two results
result = result1.union(result2)

# Export the result to an STL file
result.val().exportStl('CoV.stl')