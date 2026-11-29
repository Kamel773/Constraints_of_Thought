import cadquery as cq

# Create the first rectangle on the YZ plane and extrude it
wp = cq.Workplane('YZ').rect(0.083333, 0.666667).extrude(0.333333)

# Create the second rectangle on the YZ plane and extrude it
wp2 = cq.Workplane('YZ').rect(0.333333, 0.083333).extrude(0.333333)

# Union the two extruded solids
result = wp.union(wp2)

# Export the result to STL
result.val().exportStl('CoV.stl')